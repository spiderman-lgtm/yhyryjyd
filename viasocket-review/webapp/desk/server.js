// Plug review team desk: its own sign-in (email + password + a 6-digit code sent by email), invited people only.
// Serves the page, and forwards /api calls to plug-review-api with the UI key. Login codes go out through the
// Gmail account an admin connects (viaSocket, through Embarko Integrations).
const http = require('http'), fs = require('fs'), path = require('path'), crypto = require('crypto');
const vs = require('./viasocket');

const API = process.env.REVIEW_API_URL || 'https://plug-review-api.embarko.app';
const DATA_DIR = process.env.DATA_DIR || path.join(__dirname, '.data');
const STORE = path.join(DATA_DIR, 'auth.json');
const PAGE = fs.readFileSync(path.join(__dirname, 'public', 'index.html'));
const LOGIN = fs.readFileSync(path.join(__dirname, 'public', 'login.html'));
const COMPANY = 'plug-review-company';           // the viaSocket user that holds the team's shared Gmail connection
const MAIL_APP = 'gmail', MAIL_ACTION = 'Send_Email', MAIL_VERSION = 'v57', MAIL_ACTION_ID = 'rowogelpy0h6';
const SESSION_DAYS = 7, CODE_MIN = 10, MAX_TRIES = 5;
const DEV_MAIL_FILE = process.env.DEV_MAIL_FILE || ''; // local tests only: codes are written here instead of emailed

// ---------- store
fs.mkdirSync(DATA_DIR, { recursive: true });
let db = { users: {}, sessions: {}, mail: null };
try { db = { ...db, ...JSON.parse(fs.readFileSync(STORE, 'utf8')) }; } catch {}
function save() { const t = STORE + '.tmp'; fs.writeFileSync(t, JSON.stringify(db)); fs.renameSync(t, STORE); }

// ---------- helpers
const sha = s => crypto.createHash('sha256').update(String(s)).digest('hex');
const same = (a, b) => { const x = Buffer.from(String(a)), y = Buffer.from(String(b)); return x.length === y.length && crypto.timingSafeEqual(x, y); };
const normEmail = e => String(e || '').trim().toLowerCase();
const validEmail = e => /^[^\s@]{1,64}@[^\s@]{1,190}\.[a-z]{2,}$/i.test(e) && e.length <= 254;
const cleanName = n => String(n || '').replace(/[\u0000-\u001f<>]/g, '').trim().slice(0, 80);
const mask = e => { const [u, d] = e.split('@'); return (u.length <= 2 ? u[0] + '*' : u.slice(0, 2) + '***') + '@' + d; };
function hashPass(pw, salt = crypto.randomBytes(16).toString('hex')) { return { salt, hash: crypto.scryptSync(pw, salt, 64, { N: 16384, r: 8, p: 1 }).toString('hex') }; }
const DUMMY = hashPass('dummy-password-for-timing');
function checkPass(user, pw) { const rec = user?.pass || DUMMY; const ok = same(hashPass(pw, rec.salt).hash, rec.hash); return !!user?.pass && ok; }
const passProblem = pw => typeof pw !== 'string' || pw.length < 10 ? 'Use at least 10 characters for the password.' : pw.length > 200 ? 'That password is too long.' : null;

function send(res, code, body, type = 'application/json', extra = {}) {
  res.writeHead(code, { 'Content-Type': type, 'Cache-Control': 'no-store', 'X-Content-Type-Options': 'nosniff', 'Referrer-Policy': 'same-origin', 'X-Frame-Options': 'DENY', ...extra });
  res.end(type === 'application/json' ? JSON.stringify(body) : body);
}
const fail = (res, code, error, message) => send(res, code, { error, message });
function readBody(req) {
  return new Promise((ok, bad) => {
    let size = 0; const chunks = [];
    req.on('data', c => { size += c.length; if (size > 100_000) { bad(new Error('too_large')); req.destroy(); } else chunks.push(c); });
    req.on('end', () => { try { ok(chunks.length ? JSON.parse(Buffer.concat(chunks).toString('utf8')) : {}); } catch { bad(new Error('bad_json')); } });
    req.on('error', bad);
  });
}
const cookies = req => Object.fromEntries(String(req.headers.cookie || '').split(';').map(c => c.trim().split('=')).filter(p => p[0]).map(([k, ...v]) => [k, v.join('=')]));
const secure = req => req.headers['x-forwarded-proto'] === 'https' || process.env.COOKIE_SECURE === '1';
const sidCookie = (req, v, age) => `sid=${v}; Path=/; HttpOnly; SameSite=Lax; Max-Age=${age}${secure(req) ? '; Secure' : ''}`;

// ---------- rate limits (in memory)
const hits = new Map();
function limited(key, max, windowMs) {
  const now = Date.now(), list = (hits.get(key) || []).filter(t => now - t < windowMs);
  list.push(now); hits.set(key, list);
  return list.length > max;
}
setInterval(() => { const now = Date.now(); for (const [k, l] of hits) if (!l.some(t => now - t < 3600_000)) hits.delete(k); for (const [k, t] of tickets) if (t.exp < now) tickets.delete(k); }, 600_000).unref();
const ip = req => String(req.headers['x-forwarded-for'] || req.socket.remoteAddress || '').split(',')[0].trim();

// ---------- sessions
function currentUser(req) {
  const sid = cookies(req).sid; if (!sid) return null;
  const s = db.sessions[sha(sid)]; if (!s || s.exp < Date.now()) return null;
  const u = db.users[s.email]; if (!u || !u.pass) return null;
  return { email: u.email, name: u.name || '', role: u.role };
}
function startSession(req, res, email, body) {
  const sid = crypto.randomBytes(32).toString('base64url');
  for (const [k, s] of Object.entries(db.sessions)) if (s.exp < Date.now()) delete db.sessions[k];
  db.sessions[sha(sid)] = { email, exp: Date.now() + SESSION_DAYS * 864e5 };
  db.users[email].lastLogin = new Date().toISOString(); save();
  send(res, 200, body || { ok: true }, 'application/json', { 'Set-Cookie': sidCookie(req, sid, SESSION_DAYS * 86400) });
}

// ---------- codes
const tickets = new Map(); // ticket -> { email, purpose, codeHash, method, exp, tries, sentAt, real }
const mailReady = () => !!(db.mail && db.mail.scriptId && (vs.configured() || DEV_MAIL_FILE));
async function sendMail(to, subject, text) {
  if (DEV_MAIL_FILE) { fs.appendFileSync(DEV_MAIL_FILE, JSON.stringify({ to, subject, text }) + '\n'); return; }
  await vs.runAction(db.mail.scriptId, MAIL_ACTION, { to, subject, messageBody: text, fromName: 'Plug review desk' }, { version: MAIL_VERSION });
}
async function sendCode(ticketId, t) {
  const code = String(crypto.randomInt(0, 1e6)).padStart(6, '0');
  t.codeHash = sha(ticketId + ':' + code); t.exp = Date.now() + CODE_MIN * 60_000; t.tries = 0; t.sentAt = Date.now();
  if (!t.real) return; // unknown email: answer the same way, send nothing
  const why = t.purpose === 'login' ? 'sign in to' : 'set your password for';
  await sendMail(t.email, `${code} is your Plug review desk code`, `Your code to ${why} the Plug review desk is ${code}.\n\nIt works for ${CODE_MIN} minutes. If you did not ask for it, ignore this email: nobody can sign in without the code.`);
}
function newTicket(email, purpose, method, real) {
  const id = crypto.randomBytes(24).toString('base64url');
  const t = { email, purpose, method, real, exp: Date.now() + CODE_MIN * 60_000, tries: 0, sentAt: 0 };
  tickets.set(id, t); return [id, t];
}
function checkTicket(id, code) {
  const t = tickets.get(String(id || ''));
  if (!t || t.exp < Date.now()) return [null, 'expired', 'That code has expired. Start again.'];
  if (t.tries >= MAX_TRIES) { tickets.delete(id); return [null, 'too_many_tries', 'Too many wrong codes. Start again.']; }
  t.tries++;
  const c = String(code || '').trim();
  const ok = t.method === 'setup_code' ? !!process.env.SETUP_CODE && same(c, process.env.SETUP_CODE) : /^\d{6}$/.test(c) && same(sha(id + ':' + c), t.codeHash || '');
  if (!ok || !t.real) return [null, 'wrong_code', `That code is not right. ${MAX_TRIES - t.tries} tries left.`];
  tickets.delete(id); return [t];
}

// ---------- data service
async function forward(res, method, p, body) {
  try {
    const r = await fetch(API + p, { method, headers: { Authorization: 'Bearer ' + (process.env.UI_KEY || ''), 'Content-Type': 'application/json' }, body: body ? JSON.stringify(body) : undefined });
    const text = await r.text();
    res.writeHead(r.status, { 'Content-Type': 'application/json', 'Cache-Control': 'no-store' }); res.end(text);
  } catch { fail(res, 502, 'data_service_unreachable', 'The review data service did not answer. Try again in a minute.'); }
}

// ---------- routes
async function authRoutes(req, res, p) {
  const b = await readBody(req);
  if (p === '/auth/state') return send(res, 200, { needsSetup: !Object.keys(db.users).length, mailReady: mailReady() });

  if (p === '/auth/setup') { // first admin: the first account made becomes the admin, then setup closes
    if (Object.keys(db.users).length) return fail(res, 409, 'already_set_up', 'The desk is already set up. Sign in instead.');
    if (limited('setup:' + ip(req), 5, 3600_000)) return fail(res, 429, 'slow_down', 'Too many tries. Wait an hour.');
    const email = normEmail(b.email), name = cleanName(b.name), bad = passProblem(b.password);
    if (!validEmail(email)) return fail(res, 400, 'bad_email', 'Enter a valid email.');
    if (bad) return fail(res, 400, 'weak_password', bad);
    db.users[email] = { email, name, role: 'admin', pass: hashPass(b.password), invitedBy: 'setup', invitedAt: new Date().toISOString() };
    return startSession(req, res, email);
  }

  if (p === '/auth/login') {
    const email = normEmail(b.email);
    if (limited('login:' + email, 10, 900_000) || limited('loginip:' + ip(req), 30, 900_000)) return fail(res, 429, 'slow_down', 'Too many tries. Wait 15 minutes.');
    const u = db.users[email];
    const pw = String(b.password || '');
    if (!checkPass(u, pw) && !(pw.trim() !== pw && checkPass(u, pw.trim()))) return fail(res, 401, 'bad_login', 'Email or password is wrong.'); // spaces copied along with the password are forgiven
    if (!mailReady()) {
      if (u.role !== 'admin') return fail(res, 503, 'mail_not_ready', 'Sign-in codes cannot be emailed yet. Ask an admin to connect the email sender.');
      return startSession(req, res, email, { ok: true, next: 'done' }); // user request: admins sign in with email + password while no email sender is connected
    }
    const [id, t] = newTicket(email, 'login', 'email', true);
    try { await sendCode(id, t); } catch (e) {
      console.error('mail send failed:', e.message);
      if (u.role === 'admin') { tickets.delete(id); return startSession(req, res, email, { ok: true, next: 'done' }); } // admin: the code email failed, password alone (user request)
      tickets.delete(id); return fail(res, 502, 'mail_failed', 'The code email could not be sent. Ask an admin to check the email sender.');
    }
    return send(res, 200, { next: 'code', ticket: id, method: 'email', sentTo: mask(email) });
  }

  if (p === '/auth/start') { // first time, or forgot password: a code to the invited email
    const email = normEmail(b.email);
    if (!validEmail(email)) return fail(res, 400, 'bad_email', 'Enter a valid email.');
    if (!mailReady()) return fail(res, 503, 'mail_not_ready', 'Codes cannot be emailed yet. If you already have a password, sign in with it here. New reviewers: ask an admin to connect the email sender first.');
    if (limited('start:' + email, 5, 3600_000) || limited('startip:' + ip(req), 20, 3600_000)) return fail(res, 429, 'slow_down', 'Too many codes asked. Wait an hour.');
    const [id, t] = newTicket(email, 'set', 'email', !!db.users[email]);
    try { await sendCode(id, t); } catch (e) { console.error('mail send failed:', e.message); return fail(res, 502, 'mail_failed', 'The code email could not be sent. Try again later.'); }
    return send(res, 200, { next: 'code', ticket: id, method: 'email', sentTo: mask(email), message: 'If this email was invited, a code is on its way.' });
  }

  if (p === '/auth/resend') {
    const t = tickets.get(String(b.ticket || ''));
    if (!t || t.method !== 'email' || t.exp < Date.now()) return fail(res, 410, 'expired', 'Start again.');
    if (Date.now() - t.sentAt < 60_000) return fail(res, 429, 'slow_down', 'Wait a minute before asking for a new code.');
    if (limited('resend:' + t.email, 5, 3600_000)) return fail(res, 429, 'slow_down', 'Too many codes asked. Wait an hour.');
    try { await sendCode(String(b.ticket), t); } catch { return fail(res, 502, 'mail_failed', 'The code email could not be sent.'); }
    return send(res, 200, { ok: true });
  }

  if (p === '/auth/verify') {
    const id = String(b.ticket || ''), pending = tickets.get(id);
    if (pending && pending.purpose === 'set') { const bad = passProblem(b.password); if (bad) return fail(res, 400, 'weak_password', bad); }
    const [t, err, msg] = checkTicket(id, b.code);
    if (!t) return fail(res, 401, err, msg);
    const u = db.users[t.email];
    if (!u) return fail(res, 401, 'expired', 'Start again.');
    if (t.purpose === 'set') {
      u.pass = hashPass(b.password); if (b.name) u.name = cleanName(b.name);
      for (const [k, s] of Object.entries(db.sessions)) if (s.email === t.email) delete db.sessions[k]; // a new password signs out other devices
    }
    return startSession(req, res, t.email);
  }

  if (p === '/auth/logout') {
    const sid = cookies(req).sid; if (sid) { delete db.sessions[sha(sid)]; save(); }
    return send(res, 200, { ok: true }, 'application/json', { 'Set-Cookie': sidCookie(req, '', 0) });
  }
  return fail(res, 404, 'not_found');
}

async function adminRoutes(req, res, p, me) {
  if (me.role !== 'admin') return fail(res, 403, 'admins_only', 'Only admins can do this.');
  if (p === '/api/admin' && req.method === 'GET')
    return send(res, 200, {
      users: Object.values(db.users).map(u => ({ email: u.email, name: u.name || '', role: u.role, active: !!u.pass, invitedAt: u.invitedAt, lastLogin: u.lastLogin || null })),
      mail: db.mail ? { connected: true, label: db.mail.label, at: db.mail.at, by: db.mail.by } : { connected: false },
      integrations: vs.configured(),
    });
  if (p === '/api/admin/mail-token' && req.method === 'GET') {
    if (!vs.configured()) return fail(res, 503, 'integrations_off', 'Connecting apps is not switched on for this app.');
    try { return send(res, 200, { token: vs.embedToken(COMPANY, { expiresIn: 3600 }), serviceId: await vs.serviceIdFor(COMPANY, MAIL_APP), actionId: MAIL_ACTION_ID }); }
    catch (e) { return fail(res, 502, 'viasocket', 'Could not start the Gmail connection: ' + e.message); }
  }
  const b = req.method === 'POST' ? await readBody(req) : {};
  if (p === '/api/admin/invite' && req.method === 'POST') {
    const email = normEmail(b.email), role = b.role === 'admin' ? 'admin' : 'member';
    if (!validEmail(email)) return fail(res, 400, 'bad_email', 'Enter a valid email.');
    if (db.users[email]) return fail(res, 409, 'exists', 'This person is already on the team.');
    db.users[email] = { email, name: cleanName(b.name), role, pass: null, invitedBy: me.email, invitedAt: new Date().toISOString() }; save();
    let mailed = false;
    if (mailReady()) {
      const host = req.headers['x-forwarded-host'] || req.headers.host;
      try { await sendMail(email, 'You are invited to the Plug review desk', `${me.name || me.email} invited you to the Plug review desk, where the team reviews viaSocket app integrations.\n\nOpen https://${host}/ and choose "First time here? Set your password". You will get a 6-digit code at this email.`); mailed = true; } catch (e) { console.error('invite mail failed:', e.message); }
    }
    return send(res, 200, { ok: true, mailed });
  }
  if (p === '/api/admin/remove' && req.method === 'POST') {
    const email = normEmail(b.email);
    if (email === me.email) return fail(res, 400, 'self', 'You cannot remove yourself.');
    if (!db.users[email]) return fail(res, 404, 'not_found', 'Not on the team.');
    delete db.users[email];
    for (const [k, s] of Object.entries(db.sessions)) if (s.email === email) delete db.sessions[k];
    save(); return send(res, 200, { ok: true });
  }
  if (p === '/api/admin/role' && req.method === 'POST') {
    const email = normEmail(b.email), u = db.users[email];
    if (!u) return fail(res, 404, 'not_found', 'Not on the team.');
    if (email === me.email) return fail(res, 400, 'self', 'Ask another admin to change your own role.');
    u.role = b.role === 'admin' ? 'admin' : 'member'; save(); return send(res, 200, { ok: true });
  }
  if (p === '/api/admin/mail' && req.method === 'POST') { // save the Gmail connection made in the Connect popup
    const authId = String(b.authId || '');
    if (!/^[\w-]{4,80}$/.test(authId)) return fail(res, 400, 'bad_auth', 'That connection id is not valid.');
    try {
      const sid = await vs.serviceIdFor(COMPANY, MAIL_APP);
      const conn = (await vs.listConnections(COMPANY)).find(c => c.id === authId);
      if (!conn || conn.service_id !== sid) return fail(res, 400, 'not_ours', 'That Gmail connection was not made from this page.');
      const scriptId = (await vs.findEnabledApp(COMPANY, MAIL_APP, authId)) || (await vs.enableApp(COMPANY, MAIL_APP, authId));
      let label = 'Gmail'; try { const l = JSON.parse(conn.connection_label || '{}'); label = Object.values(l)[0] || label; } catch {}
      db.mail = { authId, scriptId, label: String(label).slice(0, 120), by: me.email, at: new Date().toISOString() }; save();
      await sendMail(me.email, 'Plug review desk: email sender works', 'This test shows the desk can email sign-in codes. Nothing else to do.');
      return send(res, 200, { ok: true, label: db.mail.label, tested: true });
    } catch (e) { return fail(res, 502, 'viasocket', 'Saving or testing the Gmail connection failed: ' + e.message); }
  }
  if (p === '/api/admin/mail-test' && req.method === 'POST') {
    if (!mailReady()) return fail(res, 409, 'mail_not_ready', 'Connect Gmail first.');
    try { await sendMail(me.email, 'Plug review desk: test email', 'The desk can email sign-in codes.'); return send(res, 200, { ok: true }); }
    catch (e) { return fail(res, 502, 'mail_failed', 'The test email failed: ' + e.message); }
  }
  if (p === '/api/admin/mail-remove' && req.method === 'POST') { db.mail = null; save(); return send(res, 200, { ok: true }); }
  return fail(res, 404, 'not_found');
}

http.createServer(async (req, res) => {
  const url = new URL(req.url, 'http://x'), p = url.pathname, m = req.method;
  try {
    if (p === '/health') return send(res, 200, { ok: true });
    if (m === 'POST') { // CSRF: JSON only, and from this site
      if (!String(req.headers['content-type'] || '').startsWith('application/json')) return fail(res, 415, 'json_only');
      const o = req.headers.origin, hosts = [req.headers.host, req.headers['x-forwarded-host']].filter(Boolean);
      if (o) { let oh = ''; try { oh = new URL(o).host; } catch {} if (!hosts.includes(oh)) return fail(res, 403, 'bad_origin'); }
    }
    if (p.startsWith('/auth/')) { if (m !== 'POST') return fail(res, 405, 'method_not_allowed'); return await authRoutes(req, res, p); }
    const me = currentUser(req);
    if (p.startsWith('/api/')) {
      if (!me) return fail(res, 401, 'sign_in_required', 'Sign in again.');
      if (p === '/api/me' && m === 'GET') return send(res, 200, { user: me, mailReady: mailReady() });
      if (p.startsWith('/api/admin')) return await adminRoutes(req, res, p, me);
      if (p === '/api/reviews' && m === 'GET') return forward(res, 'GET', '/api/reviews');
      if (p === '/api/requests' && m === 'GET') return forward(res, 'GET', '/api/requests');
      if (p === '/api/requests' && m === 'POST') {
        const b = await readBody(req);
        if (b.kind === 'fix' && me.role !== 'admin') return fail(res, 403, 'admins_only', 'Only admins can ask for fixes.');
        return forward(res, 'POST', '/api/requests', { kind: b.kind === 'fix' ? 'fix' : 'review', fixes: b.fixes, appId: b.appId, app: b.app, link: b.link, note: b.note, by: { email: me.email, name: me.name } });
      }
      const mm = p.match(/^\/api\/requests\/([\w-]{8,64})\/cancel$/);
      if (mm && m === 'POST') return forward(res, 'POST', p, { by: { email: me.email, name: me.name } });
      return fail(res, 404, 'not_found');
    }
    if (m !== 'GET') return fail(res, 405, 'method_not_allowed');
    return send(res, 200, me ? PAGE : LOGIN, 'text/html; charset=utf-8');
  } catch (e) {
    if (!res.headersSent) return fail(res, e.message === 'too_large' ? 413 : 400, e.message === 'bad_json' ? 'bad_json' : 'bad_request');
  }
}).listen(Number(process.env.PORT) || 8080, '0.0.0.0', () => console.log('plug-review-team up'));
