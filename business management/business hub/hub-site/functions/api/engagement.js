// Cloudflare Pages Function: each current member's Daily Practice app engagement (2026-12-04).
// Route: /api/engagement (GET, behind Cloudflare Access like the rest of the Hub; returns member names + emails,
// same exception as /api/applicants). Read-only: no KV writes. Edge-cached 2 minutes; ?fresh=1 skips the cache.
import { membersWithEngagement } from "../../lib/members.js";
import { cached } from "../../lib/cache.js";

function json(body, status) {
  return new Response(JSON.stringify(body), { status: status || 200, headers: { "content-type": "application/json; charset=utf-8", "cache-control": "private, max-age=0" } });
}

export async function onRequestGet({ request, env }) {
  if (!env.GHL_TOKEN) return json({ ok: false, error: "GHL_TOKEN secret is missing in Cloudflare" }, 500);
  if (!env.DP_KV) return json({ ok: false, error: "The Daily Practice app store (DP_KV) isn't connected" }, 500);
  return cached(request, 120, async () => {
    try { return json(Object.assign({ ok: true }, await membersWithEngagement(env))); }
    catch (e) { return json({ ok: false, error: String(e.message || e) }, 502); }
  });
}
