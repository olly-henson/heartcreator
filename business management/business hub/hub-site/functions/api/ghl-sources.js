// Cloudflare Pages Function — where opt-ins and applicants came from, pulled
// live from GHL.
//
// Route: /api/ghl-sources   (GET, from the "Pull from GHL" button on the Sales tab)
// Secret: env.GHL_TOKEN — a GHL Private Integration key ("Business Hub",
//         View Contacts + View Custom Fields). Set in the Pages project's
//         Settings → Variables and Secrets. Never put it in a file: the repo
//         is public.
//
// Reads every contact tagged "emotional resonance training" (opt-ins) or
// "heart attractor applicant" (applications), reads their UTM Source /
// Medium / Campaign / Content custom fields (applications: the HA UTM fields)
// and returns COUNTS ONLY, grouped by month added + source. No names or emails leave this function.
//
// Auth: behind Cloudflare Access like the rest of the zone.

const API = "https://services.leadconnectorhq.com";
const LOCATION_ID = "LRqVZmxns8f3xcJLHzBK";
const TAG_OPTIN = "emotional resonance training";
const TAG_OPTIN2 = "scientifically attract training";   // training v2 opt-in, same /training page (2026-11-03); counted as opt-ins too
const TAG_SCALE = "emotional scale check";
const TAG_FEELING = "feeling finder";   // The Feeling Finder (2026-10-28)
const TAG_LOOM = "loom video sent";
const TAG_CANCELLED = "cancelled heart attractor program";   // added by Olly when a member leaves (2026-10-27)   // added by Olly when he sends an applicant a Loom (2026-10-27)   // The Love Scale sign-ups (2026-10-26)
const TAG_APPLIED = "heart attractor applicant";
const TAG_JOINED = "joined heart attractor program";
const TAG_PLAN = "plan request";   // free plan of action request from the Instagram DM form (2026-11-13: counted on the Overview)
// The daily email list. Olly's plan called it "daily email"; the opt-in
// workflow actually applies "daily email list" — count either.
const TAGS_EMAIL = ["daily email list", "daily email"];

function json(body, status) {
  return new Response(JSON.stringify(body), {
    status: status || 200,
    headers: { "content-type": "application/json; charset=utf-8", "cache-control": "no-store" },
  });
}

async function ghl(env, path, init) {
  const res = await fetch(API + path, {
    ...init,
    headers: {
      Authorization: "Bearer " + env.GHL_TOKEN,
      Version: "2021-07-28",
      Accept: "application/json",
      "Content-Type": "application/json",
    },
  });
  const text = await res.text();
  if (!res.ok) throw new Error("GHL " + res.status + " on " + path.split("?")[0] + ": " + text.slice(0, 200));
  return JSON.parse(text);
}

// UTM custom field ids, matched by name ("UTM Source") or key ("contact.utm_source").
// Two sets (Olly, 2026-10-26): the plain UTM fields hold where someone OPTED IN from; the "HA UTM" fields
// (written only by the applications workflow) hold what made them APPLY, so an application from an email
// no longer overwrites the Instagram opt-in.
async function utmFieldIds(env) {
  const data = await ghl(env, "/locations/" + LOCATION_ID + "/customFields?model=contact");
  const ids = {}, ha = {};
  (data.customFields || []).forEach(function (f) {
    const name = String(f.name || "").toLowerCase().trim();
    const key = String(f.fieldKey || "").toLowerCase();
    const isHa = name.indexOf("ha utm ") === 0 || key.indexOf("ha_utm_") !== -1;
    ["source", "medium", "campaign", "content"].forEach(function (k) {
      if (isHa) { if (name === "ha utm " + k || key.endsWith("ha_utm_" + k)) ha[k] = ha[k] || f.id; }
      else if (name === "utm " + k || key.endsWith("utm_" + k)) ids[k] = ids[k] || f.id;
    });
  });
  // the two date fields the "Loom sent date" / "Joined date" workflows fill in
  const dates = {};
  (data.customFields || []).forEach(function (f) {
    const name = String(f.name || "").toLowerCase().trim();
    if (name === "loom sent date") dates.loom = f.id;
    if (name === "joined date") dates.joined = f.id;
    if (name === "cancelled date") dates.cancelled = f.id;
    if (name === "ha plan") dates.plan = f.id;
  });
  return { ids, ha, dates };
}

// GHL's dateAdded is UTC; the Hub's days are Cape Town days (page views use the SAST day too). Sign-ups between
// midnight and 02:00 Cape Town were landing on the day before (Olly, 2026-11-09: "only 2 opt-ins" when GHL had 5).
function capeDay(iso) {
  const d = new Date(iso);
  if (!iso || isNaN(d)) return String(iso || "").slice(0, 10);
  return new Intl.DateTimeFormat("en-CA", { timeZone: "Africa/Johannesburg", year: "numeric", month: "2-digit", day: "2-digit" }).format(d);
}
// a date custom field can come back as epoch ms or as text; returns YYYY-MM-DD or ""
function dateValue(c, id) {
  if (!id) return "";
  const f = (c.customFields || c.customField || []).find(function (x) { return x.id === id; });
  const v = f ? (f.value != null ? f.value : f.field_value) : null;
  if (v == null || v === "") return "";
  if (/^[0-9]{10,13}$/.test(String(v))) return new Date(Number(v) < 1e12 ? Number(v) * 1000 : Number(v)).toISOString().slice(0, 10);
  const d = new Date(v);
  return isNaN(d) ? String(v).slice(0, 10) : d.toISOString().slice(0, 10);
}

// All contacts carrying one tag. Uses the search endpoint; if GHL rejects
// the tag filter, falls back to paging through every contact and filtering here.
async function contactsWithTag(env, tag) {
  const out = [];
  try {
    for (let page = 1; page <= 100; page++) {
      const data = await ghl(env, "/contacts/search", {
        method: "POST",
        body: JSON.stringify({
          locationId: LOCATION_ID,
          page,
          pageLimit: 100,
          filters: [{ field: "tags", operator: "eq", value: tag }],
        }),
      });
      const batch = data.contacts || [];
      out.push(...batch);
      if (batch.length < 100) break;
    }
    // tag "removed - not a fit" = left out of every count (Olly's rule)
    return out.filter(function (c) { return !hasTag(c, "removed - not a fit"); });
  } catch (e) {
    return (await allContacts(env)).filter(function (c) { return hasTag(c, tag) && !hasTag(c, "removed - not a fit"); });
  }
}

let allCache = null;
async function allContacts(env) {
  if (allCache) return allCache;
  const out = [];
  let after = "";
  for (let i = 0; i < 100; i++) {
    const data = await ghl(env, "/contacts/?locationId=" + LOCATION_ID + "&limit=100" + after);
    const batch = data.contacts || [];
    out.push(...batch);
    const meta = data.meta || {};
    if (batch.length < 100 || !meta.startAfterId) break;
    after = "&startAfterId=" + encodeURIComponent(meta.startAfterId) + "&startAfter=" + encodeURIComponent(meta.startAfter);
  }
  allCache = out;
  return out;
}

function hasTag(c, tag) {
  return (c.tags || []).some(function (t) { return String(t).toLowerCase().trim() === tag; });
}

function subscribed(c) {
  if (c.dnd === true || hasTag(c, "unsubscribed")) return false;
  const e = c.dndSettings && c.dndSettings.Email;
  return !(e && e.status === "active");
}

function fieldValue(c, id) {
  if (!id) return "";
  const f = (c.customFields || c.customField || []).find(function (x) { return x.id === id; });
  if (!f) return "";
  const v = f.value != null ? f.value : f.field_value;
  return String(v == null ? "" : v).trim().toLowerCase();
}

export async function onRequestGet({ env }) {
  if (!env.GHL_TOKEN) return json({ ok: false, error: "GHL_TOKEN secret is missing in Cloudflare" }, 500);
  allCache = null;
  try {
    const { ids, ha, dates } = await utmFieldIds(env);
    const [plans, optins1, optins2, applied, scale, feeling, loom, joined] = await Promise.all([contactsWithTag(env, TAG_PLAN), contactsWithTag(env, TAG_OPTIN), contactsWithTag(env, TAG_OPTIN2), contactsWithTag(env, TAG_APPLIED), contactsWithTag(env, TAG_SCALE), contactsWithTag(env, TAG_FEELING), contactsWithTag(env, TAG_LOOM), contactsWithTag(env, TAG_JOINED).then(function (j) { return contactsWithTag(env, TAG_CANCELLED).then(function (c) { const seen = {}; return j.concat(c).filter(function (x) { if (seen[x.id]) return false; seen[x.id] = 1; return true; }); }); })]);   // leavers lose the joined tag (2026-12-04): still sales

    const optins = optins1.concat(optins2);
    const byId = {};
    optins.concat(applied, scale, feeling, loom, joined, plans).forEach(function (c) { byId[c.id] = c; });

    const groups = {};
    function bump(c, set, what, when) {
      const d = when || capeDay(c.dateAdded);
      const row = {
        month: d.slice(0, 7),
        day: d,
        source: fieldValue(c, set.source),
        medium: fieldValue(c, set.medium),
        campaign: fieldValue(c, set.campaign),
        content: fieldValue(c, set.content),
      };
      const k = [row.day, row.source, row.medium, row.campaign, row.content].join("|");
      if (!groups[k]) groups[k] = Object.assign(row, { optins: 0, applied: 0, joined: 0, scale: 0, feeling: 0, loom: 0, plans: 0, planLeads: 0 });
      groups[k][what]++;
    }
    Object.values(byId).forEach(function (c) {
      if (hasTag(c, TAG_OPTIN) || hasTag(c, TAG_OPTIN2)) bump(c, ids, "optins");
      if (hasTag(c, TAG_SCALE)) bump(c, ids, "scale");
      if (hasTag(c, TAG_FEELING)) bump(c, ids, "feeling");
      // plan requests (2026-11-13): counted where they asked (the form fills the HA fields); a NEW lead only if no freebie brought them in first
      if (hasTag(c, TAG_PLAN) && !hasTag(c, TAG_APPLIED)) {
        const planSet = (ha.source && fieldValue(c, ha.source)) ? ha : ids;
        bump(c, planSet, "plans");
        if (!hasTag(c, TAG_OPTIN) && !hasTag(c, TAG_OPTIN2) && !hasTag(c, TAG_SCALE) && !hasTag(c, TAG_FEELING)) bump(c, planSet, "planLeads");
      }
      if (hasTag(c, TAG_APPLIED)) {
        // applications count where the application came from; older applicants (before the HA fields) fall back to the opt-in UTMs
        const appliedSet = (ha.source && fieldValue(c, ha.source)) ? ha : ids;
        bump(c, appliedSet, "applied");
      }
      // Loom videos and sales: credited to where they applied from (HA fields), else where they opted in;
      // dated by the Loom Sent Date / Joined Date fields when the workflows have filled them in
      const saleSet = (ha.source && fieldValue(c, ha.source)) ? ha : ids;
      if (hasTag(c, TAG_LOOM)) bump(c, saleSet, "loom", dateValue(c, dates.loom));
      // free clients (HA Plan "Free (testimonial)", 2026-10-27) aren't sales
      const isFree = fieldValue(c, dates.plan).indexOf("free") !== -1;
      if ((hasTag(c, TAG_JOINED) || hasTag(c, TAG_CANCELLED)) && !isFree) bump(c, saleSet, "joined", dateValue(c, dates.joined));
    });

    // Members, anonymised: plan + dates + where they applied from. The Hub works out cash, MRR and churn from these.
    const members = joined.map(function (c) {
      const set = (ha.source && fieldValue(c, ha.source)) ? ha : ids;
      const plan = fieldValue(c, dates.plan);
      return {
        plan: plan.indexOf("free") !== -1 ? "free" : plan.indexOf("annual") !== -1 ? "annual" : plan.indexOf("monthly") !== -1 ? "monthly" : "",
        joined: dateValue(c, dates.joined) || capeDay(c.dateAdded),
        cancelled: hasTag(c, TAG_CANCELLED) ? (dateValue(c, dates.cancelled) || new Date().toISOString().slice(0, 10)) : "",
        source: fieldValue(c, set.source), medium: fieldValue(c, set.medium), content: fieldValue(c, set.content),
        // the journey (Olly, 2026-11-10): where they first became a lead (opt-in UTMs), then where they applied from (HA UTMs)
        lead: { source: fieldValue(c, ids.source), medium: fieldValue(c, ids.medium), content: fieldValue(c, ids.content) },
        app: ha.source ? { source: fieldValue(c, ha.source), medium: fieldValue(c, ha.medium), content: fieldValue(c, ha.content) } : null,
      };
    });

    // Meta ads, first touch (Ads tab, 2026-12-07): everyone who FIRST came from a Meta ad (opt-in UTM source "meta",
    // or the permanent "meta ad" tag), however they applied or joined later. One anonymous row each: sign-up day,
    // which ad (utm_content), and how far they got. No names or emails.
    const ads = Object.values(byId).filter(function (c) {
      return String(fieldValue(c, ids.source)).toLowerCase() === "meta" || hasTag(c, "meta ad");
    }).map(function (c) {
      const plan = fieldValue(c, dates.plan), joinedNow = hasTag(c, TAG_JOINED) || hasTag(c, TAG_CANCELLED);
      return {
        day: capeDay(c.dateAdded),
        content: fieldValue(c, ids.content),
        lead: hasTag(c, TAG_FEELING) || hasTag(c, TAG_OPTIN) || hasTag(c, TAG_OPTIN2),
        applied: hasTag(c, TAG_APPLIED),
        video: hasTag(c, TAG_LOOM),
        joined: joinedNow && plan.indexOf("free") === -1,
        plan: plan.indexOf("annual") !== -1 ? "annual" : plan.indexOf("monthly") !== -1 ? "monthly" : "",
        joinedDay: joinedNow ? (dateValue(c, dates.joined) || "") : "",
        cancelled: hasTag(c, TAG_CANCELLED) ? (dateValue(c, dates.cancelled) || new Date().toISOString().slice(0, 10)) : "",
      };
    });

    // Email list size: everyone on the daily list who hasn't unsubscribed.
    const lists = await Promise.all(TAGS_EMAIL.map(function (t) { return contactsWithTag(env, t); }));
    const subs = {};
    lists.forEach(function (l) { l.forEach(function (c) { if (subscribed(c)) subs[c.id] = c; }); });

    return json({
      ok: true,
      fetchedAt: new Date().toISOString(),
      utmFieldsFound: Object.keys(ids),
      haUtmFieldsFound: Object.keys(ha),
      dateFieldsFound: Object.keys(dates),
      rows: Object.values(groups),
      members: members,
      ads: ads,
      emailList: Object.keys(subs).length,
    });
  } catch (e) {
    return json({ ok: false, error: String(e && e.message || e) }, 502);
  }
}
