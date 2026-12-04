// GET  -> {data}  (the signed-in member's saved progress)
// PUT  {days, deeper} -> {ok, updated}
// 401 = not signed in, 403 {error:'ended'} = membership has finished.
import { json, who } from '../../lib/member.js';

async function auth(request, env) {
  const w = await who(request, env);
  if (!w) return [null, json({ error: 'signed out' }, 401)];
  if (w.ended) return [null, json({ error: 'ended' }, 403)];
  return [w.email, null, w.first];
}
export async function onRequestGet({ request, env }) {
  const [email, no, first] = await auth(request, env); if (!email) return no;
  return json({ first: first || '', data: await env.DP_KV.get('p:' + email, 'json') });
}
export async function onRequestPut({ request, env }) {
  const [email, no] = await auth(request, env); if (!email) return no;
  const text = await request.text();
  if (text.length > 200000) return json({ error: 'too big' }, 413);
  let b; try { b = JSON.parse(text); } catch (e) { return json({ error: 'bad data' }, 400); }
  if (!b || typeof b.days !== 'object' || typeof b.deeper !== 'object') return json({ error: 'bad data' }, 400);
  const updated = new Date().toISOString();
  await env.DP_KV.put('p:' + email, JSON.stringify({ days: b.days, deeper: b.deeper, updated }));
  return json({ ok: true, updated });
}
