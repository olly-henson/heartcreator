// Members + their Daily Practice app engagement (2026-12-04).
// Members = GHL contacts tagged "joined heart attractor program" (the same rule the app uses to let them in).
// Their practice is read from the app's KV (binding DP_KV): p:<email> = { days: { "YYYY-MM-DD": { med, sym, dsr } }, deeper, updated }.
// Olly can link a member to a different app email on their Delivery card: state.looms[id].appEmail (or legacyMembers[].appEmail).

const API = "https://services.leadconnectorhq.com";
export const LOCATION_ID = "LRqVZmxns8f3xcJLHzBK";
export const TAG_JOINED = "joined heart attractor program";
export const TAG_CANCELLED = "cancelled heart attractor program";
export const TAG_OLD_CLIENTS = "old clients";
export const QUIET_DAYS = 5;   // Olly 2026-12-04: alert after 5 days with no practice
export const APP_LAUNCH = "2026-12-04";   // the app went live: nobody counts as quiet for days before it existed

export async function ghl(env, path, init, write) {
  const token = write ? (env.GHL_CONTACTS_TOKEN || env.GHL_TOKEN) : env.GHL_TOKEN;
  const res = await fetch(API + path, {
    ...init,
    headers: { Authorization: "Bearer " + token, Version: "2021-07-28", Accept: "application/json", "Content-Type": "application/json" },
  });
  const text = await res.text();
  if (!res.ok) throw new Error("GHL " + res.status + " " + path.split("?")[0] + ": " + text.slice(0, 160));
  return text ? JSON.parse(text) : {};
}

export async function contactsWithTag(env, tag) {
  const out = [];
  let page = 1;
  for (let i = 0; i < 20; i++) {
    const r = await ghl(env, "/contacts/search", { method: "POST", body: JSON.stringify({ locationId: LOCATION_ID, page, pageLimit: 100, filters: [{ field: "tags", operator: "contains", value: tag }] }) });
    const b = r.contacts || [];
    out.push(...b);
    if (b.length < 100) break;
    page++;
  }
  return out;
}

const tagsOf = (c) => (c.tags || []).map((t) => String(t).toLowerCase());
export const cleanEmail = (e) => String(e || "").trim().toLowerCase();

// Cape Town calendar day, YYYY-MM-DD
export function capeDay(ms) { return new Date((ms || Date.now()) + 2 * 3600e3).toISOString().slice(0, 10); }
function addDays(ymd, n) { const d = new Date(ymd + "T12:00:00Z"); d.setUTCDate(d.getUTCDate() + n); return d.toISOString().slice(0, 10); }
function daysBetween(a, b) { return Math.round((Date.parse(b + "T12:00:00Z") - Date.parse(a + "T12:00:00Z")) / 864e5); }

// Numbers for one member from their saved app progress (null = never signed in).
export function engagement(p, today, joinedAt) {
  const days = (p && p.days) || {};
  const active = (x) => !!(x && (x.med || x.sym > 0 || x.dsr > 0));
  let last = "", total = 0;
  Object.keys(days).forEach((k) => {
    if (!/^\d{4}-\d{2}-\d{2}$/.test(k) || k > today) return;
    if (days[k] && days[k].med) total++;
    if (active(days[k]) && k > last) last = k;
  });
  const dow = (new Date(today + "T12:00:00Z").getUTCDay() + 6) % 7, mon = addDays(today, -dow);
  const week = { med: 0, sym: 0, dsr: 0 };
  for (let i = 0; i <= dow; i++) { const x = days[addDays(mon, i)]; if (x) { week.med += x.med ? 1 : 0; week.sym += +x.sym || 0; week.dsr += +x.dsr || 0; } }
  const d14 = [];
  for (let i = 13; i >= 0; i--) { const k = addDays(today, -i), x = days[k] || {}; d14.push({ d: k, med: !!x.med, n: (+x.sym || 0) + (+x.dsr || 0) }); }
  // Quiet = days since they last did anything; never practised = days since they joined (if we know it)
  let since = last || (joinedAt && /^\d{4}-\d{2}-\d{2}$/.test(joinedAt) ? joinedAt : "");
  if (!last && (!since || since < APP_LAUNCH)) since = APP_LAUNCH;
  const quiet = since ? Math.max(0, daysBetween(since, today)) : null;
  return { signedIn: !!p, synced: (p && p.updated) || "", last, total, week, d14, quiet, isQuiet: quiet !== null && quiet >= QUIET_DAYS };
}

// Every current member with their engagement. Hub record gives churn flags, joined dates and app-email links.
export async function membersWithEngagement(env) {
  const rec = (await env.HUB_KV.get("record", "json")) || {};
  const st = rec.state || {}, looms = st.looms || {}, legacy = {};
  (st.legacyMembers || []).forEach((x) => { if (x && x.id) legacy[x.id] = x; });
  const today = capeDay();
  const list = await contactsWithTag(env, TAG_JOINED);
  const out = [];
  for (const c of list) {
    if (tagsOf(c).includes(TAG_CANCELLED) || tagsOf(c).includes("removed - not a fit")) continue;
    const s = looms[c.id] || {}, lg = legacy[c.id];
    if (s.churned || s.archived || (lg && lg.churned && lg.churned <= today)) continue;
    const email = cleanEmail((s.appEmail || (lg && lg.appEmail) || c.email));
    const p = email && env.DP_KV ? await env.DP_KV.get("p:" + email, "json") : null;
    const name = ((c.firstName || "") + " " + (c.lastName || "")).trim() || (lg && lg.name) || c.email || "Member";
    out.push(Object.assign({ id: c.id, name, first: c.firstName || name.split(" ")[0], email, legacy: !!lg }, engagement(p, today, s.joinedAt || (lg && lg.renew) || "")));
  }
  return { today, members: out };
}
