import { rememberOwner } from "../../lib/owner.js";
import { HUB_BUILD } from "../../lib/build.js";
// Cloudflare Pages Function — GET/PUT the single shared Business Hub record.
//
// Route: /api/state   (this file's path under functions/ is the route)
// Binding: env.HUB_KV  — a Workers KV namespace (set in the Pages project's
//          Settings → Functions → KV namespace bindings, or in wrangler.toml)
//
// Record shape stored in KV under key "record":
//   { rev: <int>, updatedAt: <ISO string>, state: <the app's state object> }
//
// Concurrency: the client sends the `rev` it last saw. If it no longer
// matches, we return 409 with the current record so the client can ask the
// user before overwriting. A `force: true` body skips that check.
//
// Auth: the whole hub.ollyhenson.com zone sits behind Cloudflare Access, so
// only an authenticated session reaches this function at all — no extra
// check needed here. (If Access is ever removed, add one.)

const KEY = "record";

function json(body, status) {
  return new Response(JSON.stringify(body), {
    status: status || 200,
    headers: {
      "content-type": "application/json; charset=utf-8",
      "cache-control": "no-store",
    },
  });
}

async function readRecord(env) {
  const raw = await env.HUB_KV.get(KEY);
  if (!raw) return { rev: 0, updatedAt: null, state: null };
  try {
    return JSON.parse(raw);
  } catch {
    return { rev: 0, updatedAt: null, state: null };
  }
}

export async function onRequestGet({ env, request, waitUntil }) {
  if (!env.HUB_KV) return json({ error: "HUB_KV binding missing" }, 500);
  // remember Olly's internet address so his own funnel visits aren't counted (lib/owner.js, 2026-11-10)
  waitUntil(rememberOwner(env, request).catch(function () {}));
  return json(await readRecord(env));
}

export async function onRequestPut({ request, env }) {
  if (!env.HUB_KV) return json({ error: "HUB_KV binding missing" }, 500);

  let body;
  try {
    body = await request.json();
  } catch {
    return json({ ok: false, error: "invalid JSON body" }, 400);
  }
  if (!body || typeof body !== "object" || typeof body.state !== "object" || body.state === null) {
    return json({ ok: false, error: "body.state must be an object" }, 400);
  }

  // An old open tab (page from an earlier deploy) runs old logic: refuse its save, the page reloads to the new code.
  // Its unsaved edits stay on that device and save from the new code after the reload. (2026-12-07)
  if (HUB_BUILD !== "dev" && body.build !== HUB_BUILD) {
    return json({ ok: false, stale: true, build: HUB_BUILD }, 426);
  }
  const incomingRev = Number(body.rev) || 0;
  const force = body.force === true;
  const current = await readRecord(env);

  if (!force && incomingRev !== current.rev) {
    return json(
      { ok: false, conflict: true, rev: current.rev, updatedAt: current.updatedAt, state: current.state },
      409
    );
  }

  const next = {
    rev: current.rev + 1,
    updatedAt: new Date().toISOString(),
    state: body.state,
  };
  // KV allows about one write a second to the same key: two saves landing together made the second one fail.
  // Tell the Hub to retry (2026-11-06, with autosave) instead of throwing a bare 500.
  try { await env.HUB_KV.put(KEY, JSON.stringify(next)); }
  catch (e) { return json({ ok: false, busy: true, error: String((e && e.message) || e) }, 503); }
  return json({ ok: true, rev: next.rev, updatedAt: next.updatedAt });
}
