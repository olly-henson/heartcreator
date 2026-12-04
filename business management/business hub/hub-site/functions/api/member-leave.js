// Cloudflare Pages Function: a member leaves (or the leave is undone) from their Delivery card (Olly, 2026-12-04).
// Route: /api/member-leave  POST { id: GHL contact id, undo?: true, date?: "YYYY-MM-DD" }  (behind Cloudflare Access)
// Leave: GHL tags  - "joined heart attractor program"  + "cancelled heart attractor program"  + "old clients",
//        Cancelled Date field = date (if the field exists), and the Daily Practice app closes for them at once
//        (DP_KV mem:<email> = ended; the app's own check would otherwise take up to 6 hours).
// Undo:  the reverse (joined back, cancelled + old clients off, date cleared, app open again).
// They are NOT put back on the daily emails (Olly: they'd only get promotion for the thing they just left).
// Needs a GHL key that can edit contacts: env.GHL_CONTACTS_TOKEN (falls back to GHL_TOKEN).
import { ghl, LOCATION_ID, TAG_JOINED, TAG_CANCELLED, TAG_OLD_CLIENTS, cleanEmail, capeDay } from "../../lib/members.js";

function json(body, status) {
  return new Response(JSON.stringify(body), { status: status || 200, headers: { "content-type": "application/json; charset=utf-8", "cache-control": "no-store" } });
}

export async function onRequestPost({ request, env }) {
  let b = {};
  try { b = await request.json(); } catch (e) {}
  const id = String(b.id || "");
  if (!/^[A-Za-z0-9]{8,40}$/.test(id)) return json({ ok: false, error: "bad contact id" }, 400);
  const undo = !!b.undo;
  const date = /^\d{4}-\d{2}-\d{2}$/.test(b.date || "") ? b.date : capeDay();
  const steps = [];
  try {
    const c = ((await ghl(env, "/contacts/" + id)) || {}).contact || {};
    const add = undo ? [TAG_JOINED] : [TAG_CANCELLED, TAG_OLD_CLIENTS];
    const remove = undo ? [TAG_CANCELLED, TAG_OLD_CLIENTS] : [TAG_JOINED];
    await ghl(env, "/contacts/" + id + "/tags", { method: "POST", body: JSON.stringify({ tags: add }) }, true);
    steps.push("added " + add.join(", "));
    await ghl(env, "/contacts/" + id + "/tags", { method: "DELETE", body: JSON.stringify({ tags: remove }) }, true);
    steps.push("removed " + remove.join(", "));
    // Cancelled Date custom field (the Hub's revenue history reads it)
    try {
      const cf = await ghl(env, "/locations/" + LOCATION_ID + "/customFields?model=contact");
      const f = (cf.customFields || []).find((x) => String(x.name || "").toLowerCase().trim() === "cancelled date");
      if (f) { await ghl(env, "/contacts/" + id, { method: "PUT", body: JSON.stringify({ customFields: [{ id: f.id, field_value: undo ? "" : date, value: undo ? "" : date }] }) }, true); steps.push("cancelled date " + (undo ? "cleared" : date)); }
    } catch (e) { steps.push("cancelled date not set (" + String(e.message || e).slice(0, 80) + ")"); }
    // App access: their GHL email plus any app email Olly linked on the card
    const rec = (await env.HUB_KV.get("record", "json")) || {}, st = rec.state || {};
    const lg = (st.legacyMembers || []).find((x) => x && x.id === id) || {};
    const emails = [cleanEmail(c.email), cleanEmail(((st.looms || {})[id] || {}).appEmail), cleanEmail(lg.appEmail)].filter((e, i, a) => e && a.indexOf(e) === i);
    if (env.DP_KV) for (const e of emails) await env.DP_KV.put("mem:" + e, JSON.stringify({ s: undo ? "member" : "ended", at: Date.now() }));
    steps.push(undo ? "app opened again" : "app closed");
    return json({ ok: true, steps });
  } catch (e) {
    return json({ ok: false, error: String(e.message || e), steps }, 502);
  }
}
