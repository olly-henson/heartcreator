---
name: daily-practice-app
description: The members' Daily Practice phone app (PWA on Cloudflare Pages + KV) and how it ties into the Skool classroom: wording, practice rules, layout, install links, auto-save, deploy and preview workflow
---

# Daily Practice App Skill

## Scope
Anything touching the members' daily checklist app: `delivery/daily-practice-app/` (single-file app `public/index.html`, `public/sw.js`, `public/manifest.webmanifest`, icons, `functions/api/signin.js` + `progress.js`, `wrangler.toml`), its preview artifacts, and the Skool classroom pages that point members to it. Read before changing copy, screens, practices, icons, install steps or saving.

Status (2026-12-04): TEST version only, at `https://hap-daily-practice-preview.pages.dev` (Cloudflare Pages project `hap-daily-practice-preview`). Sign-in lets any email in; meditation audio is a pretend timer. Olly shows members first; the real app (app.ollyhenson.com, email code via GHL, member list from the Hub Delivery board, real audio and videos) is built only if they want it.

## Rules and Constraints

**Practices and wording**
- Core practices: **The Emotional Resonance Meditation** (once a day, any time), **Embody your symbol** (on the go, to bring the feeling back), **Deep Subconscious Release (DSR)** (in the moment, when an old belief comes up). Use these exact names in the app. (Not "The Attraction Formula Meditation", which Olly renamed for the app.)
- **The meditation is the only finish line.** A day counts as practised when the meditation is done. Symbol and DSR are open-ended counters ("All through the day, as often as you need") with a small message after each tap ("That's 3 times today you brought the feeling back."). Why: Olly said they're done continuously, so "tap once, finished" was wrong.
- **Count days practised in total, never streaks.** A missed day must never reset anything.
- **Never say when to practise.** No morning, evening or time-of-day wording anywhere. Why: members get anxious when it doesn't fit their routine.
- **Keep the app neutral.** It's called "Daily Practice", with a purple heart icon and no program name in the copy ("Sign in with the email you joined with"). Why: other programs (e.g. Conscious Creator) may use it later.
- **Every counter has an obvious undo:** a "− Remove 1" button beside the main "+" button, greyed out at 0. Why: Olly found "Tapped by mistake? Take one off" text confusing.
- **Button labels fit on one line at phone width** ("I did it", "Released"). Shorten the label rather than let it wrap.
- **"Watch how" in the app is its own short, to-the-point video plus a few bullet points**, one each for the meditation, the symbol and DSR. It doesn't link out to the Skool trainings; those are the in-depth versions. **The bullet points come from Olly.** Never write method steps for him: leave a placeholder and ask.
- **Deeper practices** (full symbol session, full DSR session, Talk to the Heart, walking meditation later) live in the app's "Go deeper" tab and in Skool's Bonus Materials.

**Ease of use (an 8–10-year-old should manage it)**
- One main action per screen; secondary actions are text links ("Already done it? Tick it off").
- Words under every tab icon. Big buttons.
- Install steps use pictures of the real Safari and Chrome bars, not just text.
- Light and dark mode: "Match phone" by default, with Light and Dark in the Appearance card on Go deeper. Icons use `currentColor`; feature panels marked `.hero` stay dark in both themes.

**Install links**
- Separate setup links for the classroom: `?device=iphone` and `?device=android` open that phone's steps. The install screen also has a "Got an Android/iPhone?" switch link, and desktop shows both buttons.

**Saving and cost**
- Auto-save like the Hub: localStorage first, then a PUT to `/api/progress` about 0.7s later. It pulls when the app comes back on screen and pushes when back online. A status line under Today says Saving / Saved / offline.
- Estimate KV writes before adding anything that saves more often. 100 users ≈ 45k writes a month, which fits Workers Paid ($5, 1M writes). The free plan allows only 1,000 writes a day. Never tell Olly something is free unless certain; it's still to be confirmed that he's on Workers Paid.

**Skool classroom (final, 2026-12-03)**
1. **Get Started**: short platform video (support, finding trainings).
2. **The Emotional Resonance Method**: the Welcome module on its own, then three folders:
   - **Core Trainings**: find / feel your emotional resonance, how to do the meditation
   - **Additional Exercises**: full trainings for the symbol and DSR
   - **Daily Practice**: app setup video plus the iPhone and Android links, tracking progress, staying consistent
3. **Bonus Materials**: full-length extras, workshops, Talk to the Heart.
4. **Conscious Creator Program**: unlocked only at Olly's discretion.

**Proposed, not yet approved or built:** gamified unlock of Conscious Creator.
- It unlocks after 30 days of the meditation **in total** (not in a row).
- Only full listens count (about 90% actually played, measured with the audio's `played` ranges so skipping ahead doesn't count). Hand ticks still count for the day but not towards the unlock.
- Wording: "Practise on 30 days to unlock…", never "30 days to results".
- Olly does the actual unlock in Skool, flagged on the Hub Delivery board.

## Never
- **Never** use morning, evening or any time of day for a practice.
- **Never** add streaks, "0 of 3" bars or anything that makes a missed practice look like failure.
- **Never** give the symbol or DSR a finish line.
- **Never** put a program name (Heart Attractor, etc.) in the app's copy, title, manifest or icon.
- **Never** explain an action in a sentence when a labelled button does it ("− Remove 1", not "Tapped by mistake? Take one off").
- **Never** write the steps of Olly's method (Watch how bullets, DSR content) myself.
- **Never** change the live app when Olly asks for an "alternative version" to look at; build it as a preview and leave the app alone until he says to build it in.
- **Never** use a hard-coded white (`#fff`) for icons or text that sits on the page background; it disappears in light mode.
- **Never** deploy without bumping the `CACHE` name in `public/sw.js`. Otherwise installed phones keep the old version.
- **Never** leave test KV keys behind after a sync test.
- **Never** commit member emails or progress data. The repo is public.

## Process / Steps
1. Edit `public/index.html` with a patch script in the scratchpad that uses `rep(old, new)` and asserts each `old` occurs exactly once. Don't rely on long Python heredocs: escaped `\'` inside the app's JS breaks them. Use a variable for the quote or a curly apostrophe (’) in copy.
2. Screenshot the changed screens at phone size (390×844) in **both** light and dark mode, using Puppeteer from `funnel/node_modules` with Edge and a local static server. Check that labels don't wrap and that icons are visible.
3. Bump `CACHE` in `public/sw.js` (dp-vN).
4. Deploy it myself: `wrangler pages deploy public --project-name hap-daily-practice-preview` from `delivery/daily-practice-app/`.
5. `curl` the live site and grep for the new wording to prove it's live.
6. Tell Olly what changed in plain words, then: "Close the app fully and reopen it to see it."
7. When Olly wants to compare designs: publish a now-vs-new artifact built from real screenshots (one section per change, the reason it was changed plus the research behind it). Build it into the live app only after he picks one.
8. Update the memory note `project_daily_checklist.md` with any decision (names, layout, rules).

## Examples
- Good tap message: "That's 3 times today you brought the feeling back." / "That's 2 blocks released today."
- Good finish card: "Today's meditation is done. Keep coming back to the feeling all day." followed by chips (Meditation ✓ · Symbol ×N · Released ×N).
- Good week headline: "You meditated on 4 days this week and brought the feeling back 15 times."
- Exercise screen buttons: `[− Remove 1] [+ I did it]` (symbol), `[− Remove 1] [+ Released]` (DSR).

## Changelog
<!--
2026-12-04 — Created from the 2026-12-03 build session (no skill existed for the app). Lessons logged:
- Meditation = only finish line; symbol/DSR = endless counters. Why: Olly said they're continuous.
- No time-of-day and no streaks. Why: angst when it doesn't fit their routine.
- Neutral name/icon (Daily Practice, purple heart). Why: other programs may use the app; replaced the R-symbol icon.
- "− Remove 1" button instead of undo text. Why: Olly found the text confusing.
- Short one-line button labels; light/dark with currentColor icons. Why: wrapped labels; invisible white icons in light mode.
- Separate ?device=iphone / ?device=android links. Why: Olly asked for one link per phone for the classroom.
- Watch how = own short video + Olly's bullets, not Skool links. Why: Olly's split between quick reminder and in-depth training.
- Final Skool classroom layout; "Additional Exercises" folder name (Olly chose it over "bonus"/"explained").
- Alternative versions go in a preview artifact first. Why: Olly asked not to change the app until he'd compared.
- Gamified unlock logged as proposed only.
- Removed: nothing (new file). Superseded classroom layouts v1–v3 kept only in memory.
-->
