---
name: daily-practice-app
description: The members' Daily Practice phone app (PWA on Cloudflare Pages + KV) and how it ties into the Skool classroom: wording, practice rules, layout, install links, auto-save, deploy and preview workflow
---

# Daily Practice App Skill

## Scope
Anything touching the members' daily checklist app: `delivery/daily-practice-app/` (single-file app `public/index.html`, `public/sw.js`, `public/manifest.webmanifest`, icons, `functions/api/signin.js` + `progress.js`, `wrangler.toml`), its preview artifacts, and the Skool classroom pages that point members to it. Read before changing copy, screens, practices, icons, install steps or saving.

Status (2026-12-04): LIVE at `https://hap-daily-practice.pages.dev` (Pages project `hap-daily-practice`, own KV `492c630661a8484e9713ddc0529812b3`, secret `GHL_TOKEN`); live at https://app.ollyhenson.com (custom domain added 2026-12-04). Real sign-in: `/api/send-code` emails a 6-digit code through GHL (15 min; a resend reuses the code because KV takes up to 60s to show new values everywhere), `/api/signin` checks it (5 tries). Member = GHL tag `joined heart attractor program` without `cancelled heart attractor program` (`lib/member.js`, re-checked every 6h; KV `allow:<email>` lets extras in, Olly is in). The Hub writes `mem:<email>` when Olly marks someone as left, so the app closes at once. Meditation audio = `audio/meditation.mp3` (128k, gitignored) in KV `audio:meditation`, served members-only with Range at `/api/audio/meditation.mp3?t=<token>`. The old preview project `hap-daily-practice-preview` is frozen; deploy step 4 below now means `--project-name hap-daily-practice`.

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

**Today screen (Olly, 2026-12-04)**
- It opens with a note from Olly: his round photo, then a speech bubble headed "Olly". Why: members should feel coached by him, not left alone with a robotic process.
  - The photo is the one on the Heart Attractor application page (GHL media `6adf0c24736386d0dcdb1108.png`, saved as `public/olly.jpg`). It has no ring, and its top lines up with the top of the bubble.
  - The note starts with their first name from GHL (`firstName`, first word only, capitalised; stored on `mem:<email>.first`, returned by /api/signin and /api/progress). With no name it starts "Here's…".
- There is no summary box of chips (Meditation to do · Symbol ×N · Released ×N) on Today, not even inside the "meditation is done" card. Olly removed it.
- "How this works" step 2: "Use the other exercises as and when you need them. Simply tap each time you use them".
- Wording in Olly's voice (the note, steps, greetings): show him a preview of the exact words first, with my one recommended version. Put it live only after he says go.

**Ease of use (an 8–10-year-old should manage it)**
- One main action per screen; secondary actions are text links ("Already done it? Tick it off").
- Words under every tab icon. Big buttons.
- Install steps use pictures of the real Safari and Chrome bars, not just text.
- Light and dark mode: "Match phone" by default, with Light and Dark in the Appearance card on Go deeper. Icons use `currentColor`; feature panels marked `.hero` stay dark in both themes.

**Install links**
- The app is NOT in the App Store or Google Play. It's added to the home screen from a web link. When Olly asks for "store links", give the two setup links below and say that plainly.
- Posts and messages should say "Open the link in Safari (iPhone) or Chrome (Android)". Why: Skool's in-app browser has no Add to Home Screen.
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
- **Never** commit the meditation audio (`audio/` is gitignored): it's the paid program.
- **Never** test sign-in by reading a code before sending one: KV caches a 'not found' for up to 60s and the real code then looks expired.
- **Never** pick a photo of Olly by its filename. When he names where it's used (e.g. "the one on the application page"), take it from that page's own source (the GHL media URL in `funnel/sections/...`). Why: I first used `olly-headshot-application.jpg`, which wasn't the application page photo.
- **Never** put a ring or frame around Olly's photo, and never bottom-align it with the bubble.
- **Never** bring back the chips summary box on Today.
- **Never** call the app an App Store / Google Play app or invent store links.
- **Never** store a KV value over 25 MiB: videos are re-encoded to ~23 MB first.
- **Never** suggest Reset Keyboard Dictionary or anything that wipes all his saved words/settings to hide one item: he wants only that item gone, and turning things off temporarily is fine if they go back on after.
- **Never** send him to Predictive Text for a popped-up email: the "home"/"work" label means contact card, not keyboard (wasted a step 2026-12-06).
- **Never** ship a how-to video without captions from his very first word (`--no-hook` captions everything; the Reel hook would otherwise swallow the first sentence).

## Process / Steps
1. Edit `public/index.html` with a patch script in the scratchpad that uses `rep(old, new)` and asserts each `old` occurs exactly once. Don't rely on long Python heredocs: escaped `\'` inside the app's JS breaks them. Use a variable for the quote or a curly apostrophe (’) in copy.
2. Screenshot the changed screens at phone size (390×844) in **both** light and dark mode, using Puppeteer from `funnel/node_modules` with Edge and a local static server. Check that labels don't wrap and that icons are visible.
3. Bump `CACHE` in `public/sw.js` (dp-vN).
4. Deploy it myself: `node <cached wrangler.js> pages deploy public --project-name hap-daily-practice --branch main --commit-dirty=true` from `delivery/daily-practice-app/`.
5. `curl` the live site and grep for the new wording to prove it's live.
6. Tell Olly what changed in plain words, then: "Close the app fully and reopen it to see it."
7. When Olly wants to compare designs: publish a now-vs-new artifact built from real screenshots (one section per change, the reason it was changed plus the research behind it). Build it into the live app only after he picks one.
8. Update the memory note `project_daily_checklist.md` with any decision (names, layout, rules).
9. **Adding a "Watch how" video:** Olly drops the raw clips in `delivery/daily-practice-app/how-to-videos/` (gitignored; open the folder for him). Run `python reels/reel_editor.py RAW "<name> - edited.mp4" --no-hook` (trim start/end + captions, no hook, no cover, nothing posted). Check frame 0.3s has a caption. Send him the edited files to watch. After his OK: 2-pass x264 720x1280 to ~23 MB into `video/` (gitignored), `wrangler kv key put video:<name> --path video/<name>.mp4 --namespace-id 492c630661a8484e9713ddc0529812b3 --remote`, add it to `FILES` in `functions/api/audio/[name].js` and `file:` on the EX entry. Then test with a temporary `tok:` key: 401 without a token, 206 with a Range. Delete the key.
10. **Resetting Olly for a demo video:** run `tools/dp-reset-demo.sh <his email>` (deletes `p:`, `code:`, `rl:send:` and every `tok:` whose value is his email; keeps `allow:` and `mem:`). He may need it more than once per recording session (a take goes wrong): just rerun it, then redo the iPhone steps. On his iPhone, one step per message: (a) press and hold the app icon → Remove App → Delete App; (b) Settings → Apps → Safari → Advanced → Website Data; (c) search "ollyhenson", swipe left → Delete. Start the recording from Safari at `?device=iphone`.
11. **A private email pops up under the email box** (labelled "home", "work" etc.): it comes from his own contact card, which iOS offers on any email box even with Safari's Use Contact Info off. Check order, one per message: (a) Settings → Apps → Safari → AutoFill → Use Contact Info off; (b) Settings → Contacts → My Info shows which contact is "me"; (c) Contacts app → that contact → Edit → note the email, remove it for the recording, add it back after. Not yet confirmed to clear it (2026-12-06, he was mid-step). Passwords is a Settings section on older iOS (Settings → Passwords), not an app.

## Examples
- Good tap message: "That's 3 times today you brought the feeling back." / "That's 2 blocks released today."
- Good finish card: "Today's meditation is done. Keep coming back to the feeling all day." (no chips row since 2026-12-04).
- Approved coach note (Olly, 2026-12-04): "Luva, here's your practice for today. Do the Emotional Resonance Meditation whenever suits you best today." After the meditation: "Lovely work today. See you back here tomorrow." (my wording, not yet changed by him).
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
<!--
2026-12-04 (2nd review, videos + coach note session). Lessons from Olly's edits:
- "Use the one from the Heart Attractor application page": I'd guessed by filename -> Never rule + where the photo comes from.
- "That frame of the photo needs to go ... top in line with the text box": no ring, top-aligned -> Today rules + Never.
- "Remove the box which shows meditation to do, symbol, released" -> Never; the Examples finish card lost its chips (old example OVERRIDDEN and rewritten).
- "Pick up their first name": GHL firstName on the note -> Today rules.
- "Give me a preview of what you think" for the note -> preview-first rule for wording in his voice; approved line added to Examples.
- How-to videos: first sentence had no captions (Reel hook logic) -> fixed in reel_editor, Never rule + Process step 9 (replaces the loose 'Videos + coach photo' notes section).
- Demo reset (account + iPhone) -> Process step 10.
- "Links for Google Play and the iPhone store": not a store app -> Install links rule + Never.
- Removed: the 'Videos + coach photo (2026-12-04)' loose section (merged into Rules/Process).
-->
<!--
2026-12-06/07 review (demo reset for the official classroom intro video). Lessons:
- Reset was needed twice (a take failed) and a leftover rl:send: rate-limit key could block the new code -> tools/dp-reset-demo.sh + step 10 rewritten (rl:send:, exact token match, rerun freely).
- "I don't want to remove all the words... just this email" -> Never: no wipe-everything fixes for one item.
- Predictive Text off didn't help; email labelled "home" = contact card (My Info = his own card) -> new step 11 + Never.
- "It's not in the apps" (Passwords) -> step 11 notes Passwords lives in Settings on older iOS.
- Removed: "If his private email pops up... turn off Use Contact Info" from step 10 (overridden: not enough on its own).
-->
