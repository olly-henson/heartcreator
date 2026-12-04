// Shared helpers for the Daily Practice app functions.
// Who is a member: a GHL contact with the tag "joined heart attractor program" and WITHOUT
// "cancelled heart attractor program" (Olly adds that tag when someone leaves).
// Extra people (Olly, testers) can be let in by hand: KV key allow:<email> = "1".
// Secret: env.GHL_TOKEN (GHL Private Integration key: contacts read + conversations/message write).
// Never put the key or any member emails in this repo: it is public.

const API = 'https://services.leadconnectorhq.com';
export const LOCATION_ID = 'LRqVZmxns8f3xcJLHzBK';
const TAG_JOINED = 'joined heart attractor program';
const TAG_CANCELLED = 'cancelled heart attractor program';
const RECHECK_MS = 6 * 3600 * 1000; // how often a signed-in member's status is checked again

export const json = (o, status = 200) => new Response(JSON.stringify(o), { status, headers: { 'content-type': 'application/json', 'cache-control': 'no-store' } });
export const cleanEmail = e => String(e || '').trim().toLowerCase();
export const okEmail = e => /^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(e) && e.length <= 200;

export async function ghl(env, path, init) {
  const res = await fetch(API + path, {
    ...init,
    headers: { Authorization: 'Bearer ' + env.GHL_TOKEN, Version: '2021-07-28', Accept: 'application/json', 'Content-Type': 'application/json' },
  });
  const text = await res.text();
  if (!res.ok) throw new Error('GHL ' + res.status + ' ' + path.split('?')[0] + ': ' + text.slice(0, 200));
  return JSON.parse(text);
}

// The GHL contact for this email (null if none). Prefers a member contact if there are duplicates.
export async function findContact(env, email) {
  const r = await ghl(env, '/contacts/search', { method: 'POST', body: JSON.stringify({ locationId: LOCATION_ID, pageLimit: 20, filters: [{ field: 'email', operator: 'eq', value: email }] }) });
  const list = (r.contacts || []).filter(c => cleanEmail(c.email) === email);
  return list.find(c => status(c) === 'member') || list[0] || null;
}
const tags = c => (c.tags || []).map(t => String(t).toLowerCase());
function status(c) {
  if (!c) return 'none';
  const t = tags(c);
  if (t.includes(TAG_CANCELLED)) return 'ended';
  return t.includes(TAG_JOINED) ? 'member' : 'none';
}

// 'member' | 'ended' | 'none', plus the contact. Fresh check against GHL (throws if GHL is down).
export async function checkMember(env, email) {
  const contact = await findContact(env, email);
  let s = status(contact);
  if (s !== 'member' && await env.DP_KV.get('allow:' + email)) s = 'member';
  // first name from GHL for the app's greeting (2026-12-04): first word only, capitalised
  const f = String((contact && contact.firstName) || '').trim().split(/\s+/)[0] || '';
  const first = f ? f.charAt(0).toUpperCase() + f.slice(1).toLowerCase() : '';
  await env.DP_KV.put('mem:' + email, JSON.stringify({ s, at: Date.now(), first }));
  return { s, contact, first };
}

// The signed-in person: token from "Authorization: Bearer" or ?t= (audio). Returns
// { email } | { ended: true } | null. Re-checks membership every few hours; if GHL is down they stay in.
export async function who(request, env) {
  let t = (request.headers.get('authorization') || '').replace(/^Bearer\s+/i, '');
  if (!t) t = new URL(request.url).searchParams.get('t') || '';
  if (!t || t.length > 100) return null;
  const email = await env.DP_KV.get('tok:' + t);
  if (!email) return null;
  const m = await env.DP_KV.get('mem:' + email, 'json');
  let s = m ? m.s : 'member', first = (m && m.first) || '';
  if (!m || !('first' in m) || Date.now() - m.at > RECHECK_MS) {  // no 'first' = saved before the greeting existed
    try { const c = await checkMember(env, email); s = c.s; first = c.first; } catch (e) { /* GHL down: keep the last known status */ }
  }
  if (s === 'member') return { email, first };
  return { ended: true };
}

export async function sha(s) {
  const b = await crypto.subtle.digest('SHA-256', new TextEncoder().encode(s));
  return [...new Uint8Array(b)].map(x => x.toString(16).padStart(2, '0')).join('');
}

// Simple counter limit in KV: false once `max` is reached inside the window.
export async function limit(env, k, max, seconds) {
  const n = +(await env.DP_KV.get('rl:' + k)) || 0;
  if (n >= max) return false;
  await env.DP_KV.put('rl:' + k, String(n + 1), { expirationTtl: seconds });
  return true;
}
