// Locked desk app: serves the page and forwards /api calls to plug-review-api with the UI key.
// Who is signed in comes from Embarko's X-Embarko-User-* headers (trusted only because the app is locked).
const http = require('http'), fs = require('fs'), path = require('path');
const API = process.env.REVIEW_API_URL || 'https://plug-review-api.embarko.app';
const PAGE = fs.readFileSync(path.join(__dirname, 'public', 'index.html'));

function me(req) {
  if (req.headers['x-embarko-visitor'] !== 'member') return null;
  let name = '';
  try { name = decodeURIComponent(req.headers['x-embarko-user-name'] || ''); } catch { name = ''; }
  return { email: String(req.headers['x-embarko-user-email'] || ''), name };
}
function send(res, code, body, type = 'application/json') {
  res.writeHead(code, { 'Content-Type': type, 'Cache-Control': 'no-store' });
  res.end(type === 'application/json' ? JSON.stringify(body) : body);
}
function readBody(req) {
  return new Promise((ok, bad) => {
    let size = 0, chunks = [];
    req.on('data', c => { size += c.length; if (size > 100_000) { bad(new Error('too_large')); req.destroy(); } else chunks.push(c); });
    req.on('end', () => { try { ok(chunks.length ? JSON.parse(Buffer.concat(chunks).toString('utf8')) : {}); } catch { bad(new Error('bad_json')); } });
    req.on('error', bad);
  });
}
async function forward(res, method, p, body) {
  try {
    const r = await fetch(API + p, {
      method,
      headers: { Authorization: 'Bearer ' + (process.env.UI_KEY || ''), 'Content-Type': 'application/json' },
      body: body ? JSON.stringify(body) : undefined,
    });
    const text = await r.text();
    res.writeHead(r.status, { 'Content-Type': 'application/json', 'Cache-Control': 'no-store' });
    res.end(text);
  } catch {
    send(res, 502, { error: 'data_service_unreachable', message: 'The review data service did not answer. Try again in a minute.' });
  }
}

http.createServer(async (req, res) => {
  const url = new URL(req.url, 'http://x'), p = url.pathname, m = req.method;
  try {
    if (p === '/api/me' && m === 'GET') return send(res, 200, { user: me(req) });
    if (p === '/api/reviews' && m === 'GET') return forward(res, 'GET', '/api/reviews');
    if (p === '/api/requests' && m === 'GET') return forward(res, 'GET', '/api/requests');
    if (p === '/api/requests' && m === 'POST') {
      const user = me(req); if (!user) return send(res, 403, { error: 'sign_in_required' });
      const b = await readBody(req);
      return forward(res, 'POST', '/api/requests', { app: b.app, link: b.link, note: b.note, by: user });
    }
    const mm = p.match(/^\/api\/requests\/([\w-]{8,64})\/cancel$/);
    if (mm && m === 'POST') {
      const user = me(req); if (!user) return send(res, 403, { error: 'sign_in_required' });
      return forward(res, 'POST', p, { by: user });
    }
    if (p.startsWith('/api/')) return send(res, 404, { error: 'not_found' });
    if (m === 'GET') return send(res, 200, PAGE, 'text/html; charset=utf-8');
    return send(res, 405, { error: 'method_not_allowed' });
  } catch (e) {
    return send(res, e.message === 'too_large' ? 413 : 400, { error: e.message });
  }
}).listen(Number(process.env.PORT) || 8080, '0.0.0.0', () => console.log('plug-review-desk up'));
