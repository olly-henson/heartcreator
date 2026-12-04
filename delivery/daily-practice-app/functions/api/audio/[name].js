// GET /api/audio/<name>.mp3|.mp4?t=<token>  -> the audio or video, members only, with Range support (iPhones need it).
// Audio lives in KV as audio:<name> (put with wrangler kv key put --path). Only the names below are served.
import { who } from '../../../lib/member.js';

// Videos: the app's "Watch how" videos (2026-12-04), 720p and under KV's 25 MB value limit.
const FILES = { 'meditation.mp3': 'audio:meditation', 'symbol.mp4': 'video:symbol', 'dsr.mp4': 'video:dsr' };

export async function onRequestGet({ request, env, params }) {
  const k = FILES[params.name];
  if (!k) return new Response('Not found', { status: 404 });
  const w = await who(request, env);
  if (!w || w.ended) return new Response('Sign in first', { status: 401 });
  const buf = await env.DP_KV.get(k, 'arrayBuffer');
  if (!buf) return new Response('Not found', { status: 404 });
  const size = buf.byteLength;
  const base = { 'content-type': params.name.endsWith('.mp4') ? 'video/mp4' : 'audio/mpeg', 'accept-ranges': 'bytes', 'cache-control': 'private, max-age=86400' };
  const m = /^bytes=(\d*)-(\d*)$/.exec(request.headers.get('range') || '');
  if (m && (m[1] || m[2])) {
    let start = m[1] ? +m[1] : size - +m[2];
    let end = m[1] && m[2] ? Math.min(+m[2], size - 1) : size - 1;
    if (start < 0) start = 0;
    if (start >= size || start > end) return new Response(null, { status: 416, headers: { 'content-range': 'bytes */' + size } });
    return new Response(buf.slice(start, end + 1), { status: 206, headers: { ...base, 'content-range': 'bytes ' + start + '-' + end + '/' + size, 'content-length': String(end - start + 1) } });
  }
  return new Response(buf, { headers: { ...base, 'content-length': String(size) } });
}
