// Data service for the plug review desk: review queue + review results.
// Callers: the desk app (UI_KEY) and the review agent (agent key, set once through /api/agent/claim).
const http = require('http'), fs = require('fs'), path = require('path'), crypto = require('crypto');
const DIR = process.env.DATA_DIR || path.join(__dirname, 'data');
fs.mkdirSync(DIR, { recursive: true });
const FILE = path.join(DIR, 'store.json');

function load() {
  if (!fs.existsSync(FILE)) {
    const seed = JSON.parse(fs.readFileSync(path.join(__dirname, 'seed-reviews.json'), 'utf8'));
    fs.writeFileSync(FILE, JSON.stringify({ reviews: seed, requests: [], agentKeyHash: null }));
  }
  return JSON.parse(fs.readFileSync(FILE, 'utf8'));
}
let db = load();
// When the shipped seed changes, refresh seeded reviews, but never overwrite a review the agent wrote.
(function mergeSeed() {
  const raw = fs.readFileSync(path.join(__dirname, 'seed-reviews.json'), 'utf8');
  const h = crypto.createHash('sha256').update(raw).digest('hex');
  if (db.seedHash === h) return;
  for (const r of JSON.parse(raw)) {
    const i = db.reviews.findIndex(x => x.id === r.id);
    if (i < 0) db.reviews.push(r);
    else if (db.reviews[i].source !== 'agent') db.reviews[i] = r;
  }
  db.seedHash = h;
  const tmp = FILE + '.tmp'; fs.writeFileSync(tmp, JSON.stringify(db)); fs.renameSync(tmp, FILE);
})();
function save() { const tmp = FILE + '.tmp'; fs.writeFileSync(tmp, JSON.stringify(db)); fs.renameSync(tmp, FILE); }

const sha = s => crypto.createHash('sha256').update(String(s)).digest('hex');
function same(a, b) {
  if (!a || !b) return false;
  const x = Buffer.from(String(a)), y = Buffer.from(String(b));
  return x.length === y.length && crypto.timingSafeEqual(x, y);
}
function bearer(req) { return (req.headers['authorization'] || '').replace(/^Bearer\s+/i, '').trim(); }
function role(req) {
  const k = bearer(req);
  if (k && db.agentKeyHash && same(sha(k), db.agentKeyHash)) return 'agent';
  if (k && same(k, process.env.UI_KEY)) return 'ui';
  return null;
}
function send(res, code, body) {
  res.writeHead(code, { 'Content-Type': 'application/json', 'Cache-Control': 'no-store' });
  res.end(JSON.stringify(body));
}
function readBody(req) {
  return new Promise((ok, bad) => {
    let size = 0, chunks = [];
    req.on('data', c => { size += c.length; if (size > 1_000_000) { bad(new Error('too_large')); req.destroy(); } else chunks.push(c); });
    req.on('end', () => { try { ok(chunks.length ? JSON.parse(Buffer.concat(chunks).toString('utf8')) : {}); } catch { bad(new Error('bad_json')); } });
    req.on('error', bad);
  });
}
const clean = (v, max) => String(v ?? '').replace(/[\u0000-\u001f]/g, ' ').trim().slice(0, max);
const FIXES = ['publish_app', 'publish_items', 'fix_p0', 'fix_p1', 'fix_p2', 'fix_dropdowns', 'update_api_version', 'add_missing'];
const STATUSES = ['waiting', 'in_review', 'done', 'failed', 'cancelled'];

http.createServer(async (req, res) => {
  try {
    const url = new URL(req.url, 'http://x'), p = url.pathname, m = req.method;
    if (p === '/' || p === '/health') return send(res, 200, { ok: true, service: 'plug-review-api' });

    // One-time: store the agent key's hash. Needs the CLAIM_CODE env var, so only the owner can do it.
    if (p === '/api/agent/claim' && m === 'POST') {
      if (db.agentKeyHash) return send(res, 409, { error: 'already_claimed' });
      if (!process.env.CLAIM_CODE || !same(req.headers['x-claim-code'], process.env.CLAIM_CODE)) return send(res, 403, { error: 'bad_claim_code' });
      const k = bearer(req);
      if (k.length < 16) return send(res, 400, { error: 'key_too_short', message: 'Use a key of at least 16 characters.' });
      db.agentKeyHash = sha(k); save();
      return send(res, 200, { ok: true });
    }

    const who = role(req);
    if (!who) return send(res, 401, { error: 'unauthorized' });

    if (p === '/api/whoami' && m === 'GET') return send(res, 200, { role: who });
    if (p === '/api/reviews' && m === 'GET') return send(res, 200, db.reviews);
    if (p === '/api/requests' && m === 'GET') return send(res, 200, [...db.requests].sort((a, b) => b.at.localeCompare(a.at)));

    if (p === '/api/requests' && m === 'POST' && who === 'ui') {
      const b = await readBody(req);
      const app = clean(b.app, 80), note = clean(b.note, 500), link = clean(b.link, 200);
      const kind = b.kind === 'fix' ? 'fix' : 'review';
      const fixes = kind === 'fix' && Array.isArray(b.fixes) ? [...new Set(b.fixes.filter(f => FIXES.includes(f)))] : [];
      if (app.length < 2) return send(res, 400, { error: 'app_required', message: 'Enter an app name.' });
      if (kind === 'fix' && !fixes.length) return send(res, 400, { error: 'fixes_required', message: 'Choose at least one fix.' });
      const open = db.requests.find(r => (r.kind || 'review') === kind && r.app.toLowerCase() === app.toLowerCase() && (r.status === 'waiting' || r.status === 'in_review'));
      if (open) return send(res, 409, { error: 'already_queued', message: kind === 'fix' ? `A fix request for ${open.app} is already in the queue.` : `${open.app} is already in the queue.`, request: open });
      const now = new Date().toISOString();
      const r = { id: crypto.randomUUID(), kind, app, link, note, fixes, appId: kind === 'fix' ? clean(b.appId, 60) : '', by: { email: clean(b.by?.email, 200), name: clean(b.by?.name, 120) }, at: now, updatedAt: now, status: 'waiting', statusNote: '', reviewId: '' };
      db.requests.push(r); save();
      return send(res, 201, r);
    }

    let mm = p.match(/^\/api\/requests\/([\w-]{8,64})\/cancel$/);
    if (mm && m === 'POST' && who === 'ui') {
      const b = await readBody(req), r = db.requests.find(x => x.id === mm[1]);
      if (!r) return send(res, 404, { error: 'not_found' });
      if (r.status !== 'waiting') return send(res, 409, { error: 'not_waiting', message: 'Only a request that is still waiting can be cancelled.' });
      if ((r.by.email || '').toLowerCase() !== clean(b.by?.email, 200).toLowerCase()) return send(res, 403, { error: 'not_yours', message: 'Only the person who asked can cancel it.' });
      r.status = 'cancelled'; r.updatedAt = new Date().toISOString(); save();
      return send(res, 200, r);
    }

    mm = p.match(/^\/api\/requests\/([\w-]{8,64})$/);
    if (mm && m === 'PATCH' && who === 'agent') {
      const b = await readBody(req), r = db.requests.find(x => x.id === mm[1]);
      if (!r) return send(res, 404, { error: 'not_found' });
      if (b.status && !STATUSES.includes(b.status)) return send(res, 400, { error: 'bad_status' });
      if (b.status) r.status = b.status;
      if (b.statusNote !== undefined) r.statusNote = clean(b.statusNote, 500);
      if (b.reviewId !== undefined) r.reviewId = clean(b.reviewId, 60);
      r.updatedAt = new Date().toISOString(); save();
      return send(res, 200, r);
    }

    mm = p.match(/^\/api\/reviews\/([a-z0-9-]{2,60})$/);
    if (mm && m === 'PUT' && who === 'agent') {
      const b = await readBody(req);
      if (b.id !== mm[1] || !b.name || !Array.isArray(b.bugs) || !b.counts || !b.dry) return send(res, 400, { error: 'bad_review', message: 'Need id (same as the URL), name, counts, dry and bugs[].' });
      b.source = 'agent';
      const i = db.reviews.findIndex(x => x.id === b.id);
      if (i >= 0) db.reviews[i] = b; else db.reviews.unshift(b);
      save();
      return send(res, 200, { ok: true, id: b.id, total: db.reviews.length });
    }

    return send(res, 404, { error: 'not_found' });
  } catch (e) {
    return send(res, e.message === 'too_large' ? 413 : e.message === 'bad_json' ? 400 : 500, { error: e.message === 'too_large' || e.message === 'bad_json' ? e.message : 'server_error' });
  }
}).listen(Number(process.env.PORT) || 8080, '0.0.0.0', () => console.log('plug-review-api up'));
