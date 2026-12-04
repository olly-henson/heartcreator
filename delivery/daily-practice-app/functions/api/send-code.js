// POST {email} -> {ok} | {error: 'not member' | 'ended' | 'wait' | 'bad email' | 'try again'}
// Members get a 6-digit code by email (sent through GHL from Olly). The code lasts 15 minutes.
import { json, cleanEmail, okEmail, checkMember, ghl, limit } from '../../lib/member.js';

const FROM = 'Olly Henson <olly@ollyhenson.com>';

export async function onRequestPost({ request, env }) {
  let body = {};
  try { body = await request.json(); } catch (e) {}
  const email = cleanEmail(body.email);
  if (!okEmail(email)) return json({ error: 'bad email' }, 400);
  const ip = request.headers.get('cf-connecting-ip') || 'x';
  if (!await limit(env, 'ip:' + ip, 30, 3600) || !await limit(env, 'send:' + email, 5, 3600)) return json({ error: 'wait' }, 429);

  let m;
  try { m = await checkMember(env, email); } catch (e) { return json({ error: 'try again' }, 502); }
  if (m.s === 'ended') return json({ error: 'ended' }, 403);
  if (m.s !== 'member' || !m.contact) return json({ error: 'not member' }, 404);

  // A resend sends the SAME code while it still has 5+ minutes left: KV can take up to a minute to
  // show a new value everywhere, so a fresh code could look wrong on the next screen.
  const old = await env.DP_KV.get('code:' + email, 'json');
  let code;
  if (old && old.code && old.tries < 5 && old.exp - Date.now() > 5 * 60000) code = old.code;
  else {
    code = String(crypto.getRandomValues(new Uint32Array(1))[0] % 1000000).padStart(6, '0');
    await env.DP_KV.put('code:' + email, JSON.stringify({ code, tries: 0, exp: Date.now() + 15 * 60000 }), { expirationTtl: 15 * 60 });
  }

  const name = String(m.contact.firstName || '').trim();
  const html = '<div style="font-family:Arial,Helvetica,sans-serif;font-size:16px;line-height:1.6;color:#222">'
    + '<p>Hi' + (name ? ' ' + escHtml(name) : '') + ',</p>'
    + '<p>Here’s your code for the Daily Practice app:</p>'
    + '<p style="font-size:32px;font-weight:bold;letter-spacing:6px;margin:16px 0">' + code + '</p>'
    + '<p>Type it into the app to sign in. It works for 15 minutes.</p>'
    + '<p>If you didn’t ask for this, you can ignore this email.</p>'
    + '<p>Olly Henson</p></div>';
  try {
    await ghl(env, '/conversations/messages', { method: 'POST', body: JSON.stringify({ type: 'Email', contactId: m.contact.id, emailFrom: FROM, subject: 'Your Daily Practice code: ' + code, html }) });
  } catch (e) { return json({ error: 'try again' }, 502); }
  return json({ ok: true });
}

const escHtml = s => s.replace(/[&<>"']/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));
