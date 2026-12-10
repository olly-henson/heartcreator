// Cloudflare Pages Function: send Olly's due reminders to his phone and his inbox (2026-11-21).
//
// Route: /api/track/reminders   (GET or POST; under /api/track so the cron Worker gets past Cloudflare Access)
// Called every 10 minutes by the `hub-reminders-cron` Worker (business hub/reminders-cron/).
// Reminders live in the Hub record: state.reminders = [{ id, cid, name, tab, at (ISO), text, done }],
// added on a Sales or Delivery card. A reminder goes out once, when its time has come (and it isn't done):
//   1. a push notification to every device he turned notifications on for, and
//   2. (OFF since 2026-12-10, see EMAIL_REMINDERS) an email to olly@ollyhenson.com, sent through GHL to his own contact.
//      Needs env.GHL_WRITE_TOKEN with the conversations/message.write scope.
// Which ones already went out is kept in its own KV key `remind:sent`, so the record is never written from here.
// Anyone calling this can only make Olly's own due reminders arrive once each; it returns counts only.

import { pushAll } from "../../../lib/webpush.js";
import { membersWithEngagement } from "../../../lib/members.js";

const OLLY_CONTACT = "zhqYccezHlN50cCBBezk";   // Olly's own GHL contact (an id, not personal data)
const HUB = "https://hub.ollyhenson.com";
const EMAIL_REMINDERS = false;   // 2026-12-10: Olly turned the Gmail copies off; push + Hub banner only

function json(body, status) {
  return new Response(JSON.stringify(body), { status: status || 200, headers: { "content-type": "application/json; charset=utf-8", "cache-control": "no-store" } });
}
function esc(t) { return String(t == null ? "" : t).replace(/[&<>"]/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c])); }

async function emailOlly(env, r, link) {
  if (!env.GHL_WRITE_TOKEN) return "no GHL_WRITE_TOKEN";
  const when = new Date(r.at).toLocaleString("en-GB", { timeZone: "Africa/Johannesburg", weekday: "short", day: "numeric", month: "short", hour: "2-digit", minute: "2-digit" });
  const html = '<div style="font-family:Arial,sans-serif;font-size:16px;line-height:1.5;color:#1d1527">' +
    "<p><b>" + esc(r.name || "Reminder") + "</b></p><p>" + esc(r.text) + '</p><p style="color:#6b5f7d;font-size:14px">Set for ' + esc(when) + "</p>" +
    '<p><a href="' + link + '" style="display:inline-block;background:#6b21a8;color:#ffffff;text-decoration:none;font-weight:bold;padding:12px 18px;border-radius:8px">' + (link.indexOf("#targets") > -1 ? "Open Targets in the Hub" : link.indexOf("#finance") > -1 ? "Open Finance in the Hub" : r.cid ? "Open their card in the Hub" : "Open Sales in the Hub") + '</a></p></div>';
  const res = await fetch("https://services.leadconnectorhq.com/conversations/messages", {
    method: "POST",
    headers: { Authorization: "Bearer " + env.GHL_WRITE_TOKEN, Version: "2021-07-28", Accept: "application/json", "Content-Type": "application/json" },
    body: JSON.stringify({ type: "Email", contactId: OLLY_CONTACT, subject: "🔔 Reminder: " + (r.name || "Hub") + " · " + String(r.text || "").slice(0, 60), html, emailFrom: "Olly Henson <olly@ollyhenson.com>" }),
  });
  return res.ok ? "" : "GHL " + res.status + " " + (await res.text()).slice(0, 120);
}

async function run(env) {
  const rec = (await env.HUB_KV.get("record", "json")) || {};
  const all = (rec.state && rec.state.reminders) || [];
  const list = all.filter((r) => r && r.id && r.at && !r.done);
  const sent = (await env.HUB_KV.get("remind:sent", "json")) || {};
  const now = Date.now(), WEEK = 7 * 864e5;
  // Weekly hot-leads follow-up (Olly, 2026-11-29): every Wednesday 09:00 Cape Town (07:00 UTC; was Tuesday until 2026-12-01), even if the Hub wasn't opened.
  // The Hub adds the same reminder (same id) to its banner; ticking it Done there stops this one too.
  const sa = new Date(now + 2 * 3600e3);
  if (sa.getUTCDay() === 3) {
    const ymd = sa.toISOString().slice(0, 10), wid = "wk-hot-" + ymd;
    if (!all.some((r) => r && r.id === wid)) list.push({ id: wid, cid: "", name: "Hot leads", tab: "looms", at: ymd + "T07:00:00.000Z", text: "Weekly follow-up: send your hot leads a Reel or a message to keep in touch" });
  }
  const due = list.filter((r) => {
    const t = Date.parse(r.at);
    return t <= now && t > now - 3 * 864e5 && !sent[r.id];   // older than 3 days = missed, it stays on the Hub banner only
  });
  let devices = 0, emailed = 0;
  const emailErrors = [];
  for (const r of due) {
    const tab = r.tab === "delivery" ? "delivery" : r.tab === "targets" ? "targets" : r.tab === "finance" ? "finance" : "looms";   // targets = ad budget levels (2026-11-28)
    const hash = "#" + tab + (r.cid && tab !== "targets" && tab !== "finance" ? "=" + String(r.cid).replace(/[^A-Za-z0-9_-]/g, "") : "");
    const res = await pushAll(env, { title: "🔔 " + (r.name ? r.name : "Reminder"), body: String(r.text || "Reminder").slice(0, 180), url: "/" + hash, tag: "rm-" + r.id });
    devices = res.devices || devices;
    // Email copies switched OFF (Olly 2026-12-10: "I see them in the hub anyway, and I have that app on my phone").
    // To turn back on, set EMAIL_REMINDERS = true at the top of this file.
    if (EMAIL_REMINDERS) {
      let err = "";
      try { err = await emailOlly(env, r, HUB + "/" + hash); } catch (e) { err = String(e.message || e); }
      if (err) emailErrors.push(err); else emailed++;
    }
    sent[r.id] = now;
  }
  let pruned = false;
  Object.keys(sent).forEach((k) => { if (sent[k] < now - 5 * WEEK) { delete sent[k]; pruned = true; } });
  if (due.length || pruned) await env.HUB_KV.put("remind:sent", JSON.stringify(sent));
  // Quiet members (Olly 2026-12-04): once a day from 09:00 Cape Town, a push for each member who has done nothing
  // in the Daily Practice app for QUIET_DAYS (or never practised since joining). One alert per quiet spell:
  // quiet:sent remembers each member's last active day at the time of the alert. 2 KV writes a day.
  let quiet = 0;
  try { quiet = await quietCheck(env, now); } catch (e) {}
  return json({ ok: true, sent: due.length, devices, emailed, emailErrors, quiet });
}

async function quietCheck(env, now) {
  if (!env.DP_KV || !env.GHL_TOKEN) return 0;
  const cape = new Date(now + 2 * 3600e3), ymd = cape.toISOString().slice(0, 10);
  if (cape.getUTCHours() < 9 || (await env.HUB_KV.get("quiet:day")) === ymd) return 0;
  await env.HUB_KV.put("quiet:day", ymd);
  const { members } = await membersWithEngagement(env);
  const was = (await env.HUB_KV.get("quiet:sent", "json")) || {}, next = {};
  let n = 0;
  for (const m of members) {
    if (!m.isQuiet) continue;
    const mark = m.last || "never";
    next[m.id] = mark;
    if (was[m.id] === mark) continue;
    const body = !m.signedIn ? m.first + " hasn't opened the Daily Practice app yet (joined " + m.quiet + " days ago)"
      : !m.last ? m.first + " signed in to the app but hasn't practised yet"
      : m.first + " hasn't practised for " + m.quiet + " days";
    await pushAll(env, { title: "💤 Quiet member", body, url: "/#delivery=" + m.id, tag: "quiet-" + m.id });
    n++;
  }
  await env.HUB_KV.put("quiet:sent", JSON.stringify(next));
  return n;
}

export async function onRequestGet({ env }) { return run(env); }
export async function onRequestPost({ env }) { return run(env); }
