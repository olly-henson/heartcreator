// Cloudflare Pages Function: the laptop Reel editor talks to the Hub calendar (2026-11-04).
//
// Route: /api/track/reels?key=<REELS_KEY>   (under /api/track so it bypasses Cloudflare Access: the laptop can't log in)
// The key is env.REELS_KEY, a Pages secret; the laptop keeps its copy in reels\.hubkey (git-ignored, the repo is public).
//
// GET  -> { ok, reels:[{title, date, offer, recorded, stage}], captions:{video|scale|attract:{instagram,facebook,tiktok,youtube}} }
//         Calendar Reels not yet published, dated from 21 days ago to 14 days ahead.
// POST { title, stage, date?, rid? }  stage = "edited" | "scheduled" | "posted" | ""   ("" clears it)
//      date = the Reel's calendar date (cal from GET), rid = its id: the stage is stored for that one Reel (see statusKey)
//
// Stages live in their own KV key "reelstatus" ({ "<title lower>": {stage, at} }), NOT in the Hub record, so the
// laptop never bumps the record's rev (that would pop "changed on another device" on Olly's phone). The Hub reads the
// map through /api/reelstatus and shows it on the calendar. Captions come from "reelcaptions", which the Hub mirrors
// from its built-in Perfect Reel caption templates (VIDEO TITLE GOES HERE = the hook).

function json(body, status) {
  return new Response(JSON.stringify(body), { status: status || 200, headers: { "content-type": "application/json; charset=utf-8", "cache-control": "no-store" } });
}
async function getJSON(env, key, fallback) {
  try { const raw = await env.HUB_KV.get(key); return raw ? JSON.parse(raw) : fallback; } catch (e) { return fallback; }
}
function iso(d) { return d.toISOString().slice(0, 10); }
export function reelKey(title) { return String(title || "").trim().toLowerCase().replace(/\s+/g, " "); }
// 2026-12-07 (Olly: a re-used hook showed as Posted / got moved): a stage belongs to ONE calendar Reel. Keys:
//   "id:<rid>"            the Reel's own id (idea.rid, given by the Hub page)
//   "td:<hook>|<date>"    hook + calendar date (idea.calDate || idea.date) when the Reel had no id yet
//   "<hook>"              old entries from before this change: only count if no other Reel with that hook is posted
// Same lookup as reelEntry() in public/index.html.
export function statusKey(title, date, rid) {
  const k = reelKey(title);
  return rid ? "id:" + rid : date ? "td:" + k + "|" + date : k;
}
export function reelEntry(status, idea, ideas) {
  const k = reelKey(idea.title);
  if (!k) return {};
  if (idea.rid && status["id:" + idea.rid]) return status["id:" + idea.rid];
  const td = status["td:" + k + "|" + (idea.calDate || idea.date)];
  if (td) return td;
  const old = status[k];
  if (!old) return {};
  return (ideas || []).some(x => x && x !== idea && x.posted && reelKey(x.title) === k) ? {} : old;
}

function authed(request, env) {
  const key = new URL(request.url).searchParams.get("key") || "";
  return !!env.REELS_KEY && key === env.REELS_KEY;
}

export async function onRequestGet({ request, env }) {
  if (!authed(request, env)) return json({ ok: false }, 401);
  const rec = await getJSON(env, "record", {});
  const status = await getJSON(env, "reelstatus", {});
  const captions = await getJSON(env, "reelcaptions", null);
  const now = Date.now(), from = iso(new Date(now - 21 * 864e5)), to = iso(new Date(now + 14 * 864e5));
  const ideas = (rec.state && rec.state.content && rec.state.content.ideas) || [];
  const reels = ideas
    .filter(i => i && i.title && i.date && !i.posted && !i.skipped && i.date >= from && i.date <= to)
    .map(i => ({ title: i.title, date: i.date, cal: i.calDate || i.date, rid: i.rid || "", offer: i.offer || "video", recorded: !!i.recorded, stage: reelEntry(status, i, ideas).stage || "" }))
    .sort((a, b) => (a.date < b.date ? -1 : a.date > b.date ? 1 : 0));
  // per-day Reel numbers Olly sets in the day panel (unset = 4); the laptop tops up days below their number
  const targets = (rec.state && rec.state.reelDayTarget) || {};
  return json({ ok: true, reels, captions, targets, defaultTarget: 6 });
}

export async function onRequestPost({ request, env }) {
  if (!authed(request, env)) return json({ ok: false }, 401);
  let b = {};
  try { b = await request.json(); } catch (e) { b = {}; }
  // transcripts (2026-12-02): { transcripts: { "<GHL media url>": "what he says" } } merged into KV "reeltexts" for Reel search
  if (b.transcripts && typeof b.transcripts === "object") {
    const t = await getJSON(env, "reeltexts", {});
    for (const [m, x] of Object.entries(b.transcripts)) if (/^https:\/\//.test(m) && typeof x === "string") t[m] = x.slice(0, 5000);
    await env.HUB_KV.put("reeltexts", JSON.stringify(t));
    return json({ ok: true, n: Object.keys(t).length });
  }
  // cover thumbnails (2026-12-02, Olly: "see a preview thumbnail of each reel"): { thumbs: { "<media url>": {id, b64} } }
  // -> KV "img:reel-<id>" (served by /api/image/reel-<id>) + map "reelthumbs" {media url: "reel-<id>"}
  if (b.thumbs && typeof b.thumbs === "object") {
    const map = await getJSON(env, "reelthumbs", {});
    for (const [m, x] of Object.entries(b.thumbs)) {
      if (!/^https:\/\//.test(m) || !x || !/^[a-z0-9]{6,32}$/.test(x.id || "") || typeof x.b64 !== "string") continue;
      const bin = Uint8Array.from(atob(x.b64), (c) => c.charCodeAt(0));
      if (bin.length > 400000) continue;
      await env.HUB_KV.put("img:reel-" + x.id, bin, { metadata: { type: "image/jpeg" } });
      map[m] = "reel-" + x.id;
    }
    await env.HUB_KV.put("reelthumbs", JSON.stringify(map));
    return json({ ok: true, n: Object.keys(map).length });
  }
  const k = reelKey(b.title);
  const rid = typeof b.rid === "string" && /^[a-z0-9]{4,40}$/i.test(b.rid) ? b.rid : "";
  const date = typeof b.date === "string" && /^\d{4}-\d\d-\d\d$/.test(b.date) ? b.date : "";
  const stage = ["edited", "scheduled", "posted", ""].includes(b.stage) ? b.stage : null;
  if (!k || stage === null) return json({ ok: false, error: "title and stage needed" }, 400);
  const status = await getJSON(env, "reelstatus", {});
  // slot (2026-11-05): the GHL posting time (UTC ISO), so the calendar can show the day the Reel really goes out
  const slot = typeof b.slot === "string" && /^\d{4}-\d\d-\d\dT\d\d:\d\d/.test(b.slot) ? b.slot : "";
  const sk = statusKey(b.title, date, rid);
  // a hook+date entry moves onto the id once the Reel has one; a new-style entry retires the old hook-only one
  if (rid && date) delete status["td:" + k + "|" + date];
  if (sk !== k) delete status[k];
  if (stage) status[sk] = slot ? { stage, at: new Date().toISOString(), slot } : { stage, at: new Date().toISOString() }; else delete status[sk];
  await env.HUB_KV.put("reelstatus", JSON.stringify(status));
  return json({ ok: true });
}
