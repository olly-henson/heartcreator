// POST {email, code} -> {token, data} | {error: 'wrong code' | 'expired' | 'too many'}
// Checks the 6-digit code from /api/send-code. 5 wrong tries and the code stops working.
import { json, cleanEmail, okEmail, limit } from '../../lib/member.js';

export async function onRequestPost({ request, env }) {
  let body = {};
  try { body = await request.json(); } catch (e) {}
  const email = cleanEmail(body.email);
  const code = String(body.code || '').trim();
  if (!okEmail(email) || !/^\d{6}$/.test(code)) return json({ error: 'wrong code' }, 400);

  const ip = request.headers.get('cf-connecting-ip') || 'x';
  if (!await limit(env, 'si:' + ip, 40, 3600)) return json({ error: 'too many' }, 429);
  const rec = await env.DP_KV.get('code:' + email, 'json');
  if (!rec || Date.now() > rec.exp) return json({ error: 'expired' }, 400);
  if (rec.tries >= 5) return json({ error: 'too many' }, 429);
  if (code !== rec.code) {
    rec.tries++;
    const left = Math.max(60, Math.ceil((rec.exp - Date.now()) / 1000));
    await env.DP_KV.put('code:' + email, JSON.stringify(rec), { expirationTtl: left });
    return json({ error: rec.tries >= 5 ? 'too many' : 'wrong code' }, 400);
  }
  await env.DP_KV.delete('code:' + email);
  const token = crypto.randomUUID() + crypto.randomUUID().replace(/-/g, '');
  await env.DP_KV.put('tok:' + token, email);
  const data = await env.DP_KV.get('p:' + email, 'json');
  const m = await env.DP_KV.get('mem:' + email, 'json');  // send-code just wrote it, with their GHL first name
  return json({ token, data, first: (m && m.first) || '' });
}
