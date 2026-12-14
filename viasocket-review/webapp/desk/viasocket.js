// viaSocket apps API, ported from https://viasocket.com/docs/apps-api.md with Node's own crypto (no packages).
// Keys come from Embarko Integrations: INTEGRATIONS_ORG_ID, INTEGRATIONS_PROJECT_ID, INTEGRATIONS_SECRET. Server only.
const crypto = require('crypto');
const API = 'https://flow-api.viasocket.com';
const RUN = 'https://flow.sokt.io';
const SERVICES = '/embed/services';

const configured = () => !!(process.env.INTEGRATIONS_ORG_ID && process.env.INTEGRATIONS_PROJECT_ID && process.env.INTEGRATIONS_SECRET);

function embedToken(userId, { expiresIn } = {}) { // expiresIn in seconds; a browser gets one hour
  const now = Math.floor(Date.now() / 1000);
  const payload = { org_id: process.env.INTEGRATIONS_ORG_ID, project_id: process.env.INTEGRATIONS_PROJECT_ID, unique_identifier: String(userId), iat: now, ...(expiresIn ? { exp: now + expiresIn } : {}) };
  const h = Buffer.from(JSON.stringify({ alg: 'HS256', typ: 'JWT' })).toString('base64url');
  const p = Buffer.from(JSON.stringify(payload)).toString('base64url');
  const s = crypto.createHmac('sha256', process.env.INTEGRATIONS_SECRET || '').update(h + '.' + p).digest('base64url');
  return `${h}.${p}.${s}`;
}

async function apiCall(userId, method, path, body) {
  const r = await fetch(API + path, { method, headers: { 'Content-Type': 'application/json', authorization: embedToken(userId) }, body: body === undefined ? undefined : JSON.stringify(body) });
  const text = await r.text();
  let payload; try { payload = JSON.parse(text); } catch { payload = text; }
  if (!r.ok || payload?.success === false) {
    const shown = path.replace(/\/(enable|revoke|updatestatus|updateflowembed|update-subscribed-event)\/[^/?]+/, '/$1/<id>');
    throw Object.assign(new Error(payload?.message || `viaSocket ${shown}: ${r.status}`), { status: r.status });
  }
  return payload.data;
}
async function postJson(url, body) {
  const shown = url.split('?')[0].replace(/\/func\/.*/, '/func/<id>');
  const r = await fetch(url, { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify(body) });
  const text = await r.text();
  let parsed; try { parsed = JSON.parse(text); } catch { throw new Error(`${shown}: ${r.status} ${text.slice(0, 200)}`); }
  if (!r.ok || parsed?.success === false) throw Object.assign(new Error(parsed?.errorMsg?.message || parsed?.message || `${shown}: ${r.status}`), { status: r.status });
  if (parsed?.message === 'Flow Queued' && typeof parsed?.flowHitId === 'string' && !('success' in parsed)) throw new Error('no flow has this script_id (unknown or deleted)');
  return parsed;
}

const listings = new Map();
async function listActions(userId, slug) {
  const c = listings.get(slug);
  if (c && Date.now() - c.at < 600000) return c.body;
  const body = await apiCall(userId, 'GET', `${SERVICES}/${encodeURIComponent(slug)}/actions`);
  listings.set(slug, { at: Date.now(), body });
  return body;
}
const serviceIdFor = async (userId, slug) => (await listActions(userId, slug)).service_id;
const listConnections = userId => apiCall(userId, 'GET', '/embed/authentications');
const listFlows = async userId => (await apiCall(userId, 'GET', `/projects/${process.env.INTEGRATIONS_PROJECT_ID}/integrations`))?.flows || [];
async function findEnabledApp(userId, slug, authId) {
  const sid = await serviceIdFor(userId, slug);
  return (await listFlows(userId)).find(f => f.service_id === sid && (!authId || f.auth_id === authId) && (f.status === 'active' || f.status === 'paused'))?.id || null;
}
const enableApp = async (userId, slug, authId) => (await apiCall(userId, 'POST', `${SERVICES}/${encodeURIComponent(slug)}/enable/${authId}`)).script_id;
async function runAction(scriptId, actionKey, inputData, { version } = {}) {
  const payload = await postJson(`${RUN}/func/${scriptId}`, { action: actionKey, ...(version ? { version } : {}), inputData });
  return typeof payload?.success === 'boolean' && 'data' in payload ? payload.data : payload;
}

module.exports = { configured, embedToken, serviceIdFor, listConnections, findEnabledApp, enableApp, runAction };
