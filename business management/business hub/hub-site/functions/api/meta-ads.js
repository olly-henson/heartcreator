// Cloudflare Pages Function — live Meta ad numbers for the Ads tab (Olly, 2026-12-09: "pull that data live into the
// dashboard rather than me having to manually add it").
// Route: /api/meta-ads (GET, behind Cloudflare Access). Reads the Marketing API with a READ-ONLY system user key
// (secret META_ADS_TOKEN, permission ads_read only, system user "hub-ads-reader" in business portfolio "Olly").
// Returns { ok, fetchedAt, visits:{ <ad short name>: n }, ads:[{ id, name, campaign, status, spend, impr, reach, clicks, links, hook, lpv, leads }] }, lifetime
// totals per ad. hook = 3-second video plays (action video_view), lpv = landing page views, leads = Meta's Lead events
// (these include view-through, so GHL stays the number to trust for sign-ups). Cached 15 min; ?fresh=1 skips the cache.
// clicks = ALL clicks (profile, caption, button...), links = link clicks (the Sign up button).
// visits = the Feeling Finder's OWN visit counter (KV pvx:feeling / pvx:feelingb, source meta|paid|button-<code> or comment-<code>)
// since the first ad day. Meta's landing page views undercount on iPhone (in-app browser, ATT), so the Hub uses these.
// Errors return 502 so lib/cache.js never keeps them.
import { cached } from "../../lib/cache.js";

const ACCOUNT = "act_1570517604481321";   // ad account "Heart Creator" (USD)
const API = "https://graph.facebook.com/v21.0/";

function json(body, status) {
  return new Response(JSON.stringify(body), { status: status || 200,
    headers: { "content-type": "application/json; charset=utf-8", "cache-control": "no-store" } });
}
// Last Meta reply saved to KV "debug:meta-ads" (2026-12-11) so Claude can read errors without opening the Hub (Access-gated).
async function note(env, o) {
  try { await env.HUB_KV.put("debug:meta-ads", JSON.stringify(Object.assign({ at: new Date().toISOString() }, o))); } catch (e) {}
}
function act(list, types) {
  let n = 0;
  (list || []).forEach(function (a) { if (types.indexOf(a.action_type) !== -1) n = Math.max(n, +a.value || 0); });
  return n;
}

export async function onRequestGet({ env, request }) {
  if (!env.META_ADS_TOKEN) return json({ ok: false, error: "META_ADS_TOKEN is not set in Cloudflare" });
  return cached(request, 900, async function () {
    const tok = "access_token=" + encodeURIComponent(env.META_ADS_TOKEN);
    try {
      const ins = await (await fetch(API + ACCOUNT + "/insights?level=ad&date_preset=maximum&limit=200" +
        "&fields=ad_id,ad_name,campaign_name,date_start,spend,impressions,reach,clicks,inline_link_clicks,actions&" + tok)).json();
      if (ins.error) { await note(env, { ok: false, step: "insights", error: ins.error }); return json({ ok: false, error: ins.error.message || "Meta error" }, 502); }
      const st = await (await fetch(API + ACCOUNT + "/ads?limit=200&fields=id,name,effective_status&" + tok)).json();
      const status = {};
      (st.data || []).forEach(function (a) { status[a.id] = a.effective_status || ""; });
      const ads = (ins.data || []).map(function (r) {
        return {
          id: r.ad_id, name: r.ad_name || "", campaign: r.campaign_name || "", status: status[r.ad_id] || "",
          spend: +r.spend || 0, impr: +r.impressions || 0, reach: +r.reach || 0, clicks: +r.clicks || 0, links: +r.inline_link_clicks || 0,
          hook: act(r.actions, ["video_view"]),
          lpv: act(r.actions, ["landing_page_view", "omni_landing_page_view"]),
          leads: act(r.actions, ["lead", "offsite_conversion.fb_pixel_lead", "onsite_web_lead"]),
        };
      });
      // the page's own visit counts from the first ad day (South Africa days, as /api/track writes them)
      const visits = {};
      const first = (ins.data || []).reduce(function (m, r) { return r.date_start && (!m || r.date_start < m) ? r.date_start : m; }, "");
      if (first) {
        const today = new Date(Date.now() + 2 * 3600 * 1000).toISOString().slice(0, 10);
        const keys = [];
        for (let d = new Date(first + "T12:00:00Z"), i = 0; i < 120; i++, d.setUTCDate(d.getUTCDate() + 1)) {
          const day = d.toISOString().slice(0, 10); if (day > today) break;
          keys.push("pvx:feeling:" + day, "pvx:feelingb:" + day);
        }
        const recs = await Promise.all(keys.map(function (k) { return env.HUB_KV.get(k).catch(function () { return null; }); }));
        recs.forEach(function (txt) {
          let rec = null; try { rec = JSON.parse(txt || "null"); } catch (e) { rec = null; }
          Object.entries((rec && rec.s) || {}).forEach(function (kv) {
            const p = kv[0].split("|");
            if (p[0] !== "meta") return;
            const code = String(p[2] || "").replace(/^(comment|button)-/, "") || "(unknown)";
            visits[code] = (visits[code] || 0) + (+kv[1] || 0);
          });
        });
      }
      await note(env, { ok: true, ads: ads.length, adsListError: st.error || null, names: ads.map(function (a) { return a.name + " | " + a.status + " | $" + a.spend; }).slice(0, 30) });
      return json({ ok: true, fetchedAt: new Date().toISOString(), visits, ads });
    } catch (e) {
      await note(env, { ok: false, step: "exception", error: String(e) });
      return json({ ok: false, error: String(e) }, 502);
    }
  });
}
