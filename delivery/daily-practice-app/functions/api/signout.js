// POST -> {ok}. Forgets this phone's sign-in.
import { json } from '../../lib/member.js';

export async function onRequestPost({ request, env }) {
  const t = (request.headers.get('authorization') || '').replace(/^Bearer\s+/i, '');
  if (t && t.length <= 100) await env.DP_KV.delete('tok:' + t);
  return json({ ok: true });
}
