# Skill: Add a new lead magnet (entry point into the email list)

Use this whenever Olly wants a new way for people to join the list: a quiz/tool, cheat sheet, guide, video, challenge, etc.
Built from the "How Close Are You To Love?" scale check (2026-10-26), which went from idea to live in one session.
Goal: Olly approves the idea and the preview, then pastes 2-3 things into GHL. Everything else is done here.

---

## 0. The ecosystem rules (never break these)

| Rule | Why |
|---|---|
| Every way in adds its **own source tag** (e.g. `emotional resonance training`, `emotional scale check`). Tags are only ever added, never swapped or removed (except `daily email list` on joining). | One contact can come in through several lead magnets; the tags just build up and show the history. |
| The daily email tag is **`daily email list`** (NOT `daily email`). Daily broadcasts go to it. | A wrong tag silently splits the list. Confirmed by Olly 2026-10-26. |
| **New people get their welcome emails first; `daily email list` is only added after them (day 2).** | Nobody gets two emails a day. |
| People **already on `daily email list`** get only the thing they asked for, then the workflow ends. | No duplicate emails; they've already had the other lead magnets. |
| **Members** (`joined heart attractor program`) never get `daily email list` back. | Joining removes it; a lead magnet must not re-add it. |
| Each new lead magnet's welcome sequence cross-promotes the **other** lead magnets (day 1), and the other workflows get a branch that offers the new one. | The "ecosystem": whichever lead magnet people find first, they're offered the rest. |
| Olly started a fresh list (2026-10): everyone on `daily email list` has been through a current lead magnet. | So "already on list" = "has already been offered the others". |

Current lead magnets (keep this table updated):

| Lead magnet | Page | Source tag | Webhook (GHL workflow) | Next step on the page |
|---|---|---|---|---|
| Free video training (Emotional Resonance) | ollyhenson.com/training (`sections/emotional-resonance-optin.html`) | `emotional resonance training` | `.../webhook-trigger/aaa6a82e-9714-4f85-9e07-e1ddb13f77a2` ("Emotional Resonance Training Opt-in") | Redirects to the YouTube video |
| Free video training v2 "How To Attract Your Person Scientifically" (2026-11-03, alongside the old one) | ollyhenson.com/attract (`sections/scientifically-attract-optin.html`) | `scientifically attract training` | `.../webhook-trigger/mUGZ0Ey3v3Vbq2vLX9Am` ("Scientifically Attract Training Opt-in") | Redirects to the YouTube video youtu.be/PPiqFhUhypo |
| **The Feeling Finder** (main lead magnet from 2026-10-28, keyword FEELING; A/B variant B = `sections/feeling-finder-image-variant.html`) | ollyhenson.com/feeling (`sections/feeling-finder.html`) | `feeling finder` | `.../webhook-trigger/27fecd84-c766-4400-81f4-d420327376ad` ("Feeling Finder") | Result page → Find Out More (apply) |
| The Love Scale (RETIRED 2026-10-28: page stays live, not promoted, not in content) | ollyhenson.com/scale (`sections/emotional-scale-check.html`) | `emotional scale check` | `.../webhook-trigger/d2d567ec-81e9-4b28-9e5a-151273a0c42a` ("Emotional Scale Check") | Result page → Apply button |
| Free personal plan of action (DM only, 2026-11-12; not a public lead magnet) | ollyhenson.com/plan-dm → /plan (`sections/plan-request.html`) | `plan request` | `.../webhook-trigger/jDxQnt2NA8MypgWQ1wgT` ("Plan Of Action Requests") | Hub Sales card; If/Else Member / On list / Did Feeling Finder → end, None → 1 day → "Plan request: bonus training" → 1 day → `daily email list` |

| The Belief Finder (2026-12-10, quiet applicants only for now) | ollyhenson.com/belief (`sections/belief-finder.html`) | none (no email step, no webhook) | none | Result ends on one quiet sign-off line; per-person tracking via `?p=<name>` → Hub beacons `belief` / `beliefdone`, Overview card |

Webhook base: `https://services.leadconnectorhq.com/hooks/LRqVZmxns8f3xcJLHzBK/webhook-trigger/`

**Pick the bonus email by where they came from** (Olly 2026-11-13): the bonus should be the freebie they most likely haven't had. Plan requesters mostly come in from FEELING, so their bonus is the video training, not the Feeling Finder, and anyone who did the Feeling Finder skips it (that workflow already sends its bonus).

---

## 1. Decide (ask Olly only what's genuinely open)

- **What it is** and the one-line promise. Research-backed default: short, specific and *usable* beats long (quizzes/assessments, checklists, cheat sheets, templates >> ebooks/PDF summaries). PDFs are unreadable on phones: build a mobile web page instead (offer a download only if asked).
- **Who it's for / where traffic comes from** (YouTube viewers have usually seen the training; Instagram people often haven't). This decides the page's next step (apply vs watch the training).
- **Page path** (short, sayable out loud: `/scale`, `/guide`). Confirm before making UTM links.
- **Source tag** name (lowercase, words: `emotional scale check`).
- **Any data to save** on the contact (e.g. a quiz result) → GHL custom fields.
- **Ideas stage = a short brain dump (Olly 2026-12-09: "way too much for me to read").** When he asks for ideas: 5-8 ideas, one line each (name + what it does), then "My pick: #N" with one sentence why, then one question. No long analysis, no data dumps, no section headings. The full detail comes only once he's chosen one.
- **Build the options from ALL the applications, not only the best leads** (Olly 2026-12-09: "so everyone can spot their belief and they're like, ah, yeah, that's me"). Pull every applicant's HA fields from GHL (tag `heart attractor applicant`, skip `removed - not a fit`; HA Not Happening + HA Feelings About Love are the richest), cluster the answers into 6-8 themes and write each option in their kind of words. Pull into the scratchpad only (the repo is public: themes, never names or identifying quotes).
- **Lead magnets for leads who've gone quiet (applied, didn't join):** the CTA is "reply to my message with your result and I'll send you a voice note", never apply/price/video, so they ask (DM framework v3) and it fits the no-chasing rule. Send it with a personal line from their own application.

## 2. Build the page (preview first, always)

- File: `funnel/sections/<name>.html`. Copy the look of `emotional-scale-check.html` / the live opt-in: dark purple, Poppins 400-800, lilac→pink gradient, `ohc_` ids.
- **GHL rules** (from `funnel/CLAUDE.md` Known Quirks, all mandatory):
  - one Custom HTML block; no `<form>` tag (use a div + `type="button"` + click handler); inputs not named `first_name`/`email` (use `ohc_first`, `ohc_last`, `ohc_mail`)
  - `html, body{ background:#0A0510 !important; margin:0; padding:0 }`; also paint GHL wrappers dark (`.hl_page-preview--content .c-section/.c-row/.c-column`) and `min-height:100vh` on `.ohc-page`, or a white strip shows under short screens
  - full-width escape on `.ohc-page` (`width:100vw; left:50%; transform:translateX(-50%)`)
  - always collect **first name, last name and email**
- **Olly's layout preferences:**
  - Landing/start screens centred, **inverted pyramid**: headline lines each narrower than the one above, the headline's first line wider than the subheading's first line; subheading hand-set into lines (desktop and phone versions), widths measured in Poppins with a canvas, phone font tied to `100vw` so the shape holds.
  - Quiz/step screens: one question per screen, **never auto-advance**, small "← Back" text bottom-left next to Next (from screen 2) and on the email step.
  - Short copy. Olly cuts anything that feels like "too much text". No em dashes, no comma before and/or, "program" not "programme".
  - **Result pages stay lean.** Olly removed the practice paragraphs and the "biggest gap" section from The Love Scale result: group, headline, the visual, what it means, next step up (chips), ONE call to action. Don't pad results with advice.
  - **One next step, matched to where the traffic comes from.** YouTube viewers have seen the training, so The Love Scale result goes straight to Apply (no training button).
  - **Every line must say what to do, plainly.** "So it's the best place to practise first" confused Olly; spell out the action ("In your 10 minutes a day, picture it going differently: …").
  - **Buttons use the product's name** ("Use The Love Scale", not "Start The Check"); the subheading leads with it too ("Use The Love Scale to find out how close you are to attracting your perfect partner").
  - **Name the tool** with a short, catchy name that matches the keyword (The Love Scale / SCALE). Rename everything people see; keep tags, workflow names and UTM campaigns unchanged so nothing breaks.
  - **Fewest steps, one choice each** (The Feeling Finder, 2026-10-28). Olly cut 2-3 emotions down to one, dropped the Sunday step and swapped the who-you-want picker for 4 typed intentions with one italic example ("For example: someone who's emotionally available and ready to commit"). Start with the fewest steps; let people type their own words.
  - **"Where you are now" options are only the painful ones, plus a type-your-own box.** Every option must be a feeling they might honestly have right now; elevated words typed in are mapped up (`TYPED_UP`).
  - **The result plays their own words back, spoken to them:** "Your emotion is X / This is the emotion you will feel with your perfect partner", scale labels "You're here" / "Where you need to be" (never "Where you want to be").
  - **The email gate sells the result and the plan:** "Ready to see the feeling you need to attract your perfect relationship and the plan of action to make it happen?", button "Show My Results".
  - **Images on the page: show the whole thing, small** (the whole phone, 150px phones / 170px desktop, between the subtext and the button). A cropped phone was rejected.
  - **Previews contain only what the live page has.** A preview-only shortcut confused Olly; test helpers go in the test script, not the page.
  - **Give SEO copy every time a page is published or retitled**: page title (`<Name>: <hook> | Olly Henson`), meta description under 155 characters, keywords.
- **Never teach the method in a lead magnet** (the meditation, emotional resonance steps, any practice to do at home). Olly 2026-12-09: leads are in their heads, they'll do it wrong, decide "this didn't work for me" and he's lost them. A free tool names the problem (belief, emotion, pattern), shows how it shows up and what changes when it changes; HOW to change it is the program (or Olly's voice note). Naming the fix in one line, as the Feeling Finder result does, is fine; steps, audio or exercises are not.
- **Webhook payload:** `first_name, last_name, email`, any result fields, and `utm_source/medium/campaign/content` read from the page URL.
- **Result copy follows the core argument (v7, 2026-12-04, Olly's edits to The Feeling Finder):** the root cause is the deep subconscious belief that it can't happen, and the outcome is a life partner, not just "meeting someone". Use these lines:
  - Under "below the line": "This is reflecting the deep subconscious belief you have right now that meeting someone to build your life with is not possible."
  - The fix: "When you choose to embody the emotions of the relationship that you want to be in every day (for you, this is X)...". Never "your highest emotional state" (abstract; the emotion belongs to the relationship they want).
  - The result: "You build the deep subconscious belief you need to meet someone special and build an amazing life together." Never "confidence, energy and belief" or "have it unfold naturally" (vague, says nothing about belief or a life together).
- **The apply sentence (Olly reverted it 2026-12-05: "I prefer this"):** "If you'd like to put **Emotional Resonance** into practice and get things moving, you can do that by applying for The Heart Attractor Program." Keep the belief/life-partner argument in the lines above it (the gap and How To Change This); the apply box stays a light, plain invitation. The 2026-12-04 version ("use Emotional Resonance to build the belief you need to meet your perfect partner and build a life together, apply...") is retired, and so is the old "never 'get things moving'" rule.
- **Never repeat what's already on the next line.** "♥️ It's how I met my wife." sits under the apply sentence, so the sentence ends at "Program." with no heart or wife line of its own (Olly removed both, 2026-12-04).
- **Every copy change goes into both split-test files** (`feeling-finder.html` + `feeling-finder-image-variant.html`), then the result email (section 4). Olly pastes each file into its own GHL page; nothing changes in the workflow.
- **Before-vs-now comparisons (2026-12-05):** when Olly wants to see an older version, build TWO separate result previews (BEFORE <date> / NOW), each opening on the same sample answers, and open them in their own tabs so he can flick between them. git may not hold the old copy (edits sit uncommitted for weeks): check the old preview Artifacts (`list_artifacts` query "feeling", the one last updated before the change) for the exact wording, then rebuild the old copy from today's file with only those lines swapped back.
- **Copy review preview = a test result, not a form to fill in:** a scratchpad copy with a script appended that answers with sample answers (e.g. Anxiety / 4 intentions / Peace / Emma) and opens straight on the result, wrapped with `tools/preview_wrap.py` (desktop + phone). Each copy edit goes into that preview first and is republished; the real files only change once Olly says it's right.
- **Preview:** publish a scratchpad copy with `WEBHOOK_URL = ""` as an Artifact. Never republish the real file (it has the live webhook) and never let Olly paste the preview into GHL. Republish the preview after every change (Olly expects it), and note it resets the page for anyone viewing it.
- **Show the preview before Olly copies anything**, and after any copy change. He asks "show me the preview first"; republish the preview copy (webhook blank) each time.
- Check phone fit with puppeteer (`funnel/node_modules/puppeteer`, Edge), 375/390/430 wide; a screenshot catches layout bugs the numbers miss.

## 3. GHL setup, one step at a time (Olly works through these in order)

Olly prefers to paste prompts into **GHL's workflow AI** rather than click through. Always tell it what NOT to touch, and afterwards **check the webhook URL didn't change** (the AI has regenerated triggers before).

1. **Workflow + trigger:** Automation → Workflows → Create → name it → trigger **Inbound Webhook** → Olly sends the URL. Put it in the page, then send one test POST with curl (all payload fields, `email: scaletest@example.com`). If GHL shows no sample: "Fetch Sample Requests" / refresh, pick it as Mapping Reference, Save Trigger.
2. **Custom fields** (only if saving data): Settings → Custom Fields → Single line, Contact folder. Keys become `{{contact.<snake_case_name>}}`.
3. **Create/Update Contact:** map each field by *typing* `{{inboundWebhookRequest.<key>}}` (picked chips sometimes save blank). Map First Name, Last Name, Email, custom fields, and the plain UTM Source/Medium/Campaign/Content fields. "All selected fields must have a value" = an empty row.
4. **Tag:** Add Contact Tag `<source tag>`.
5. **Delivery / result email** (day 0, everyone).
6. **If/Else routing** (paste to the AI; adapt names):

```
In the "<WORKFLOW NAME>" workflow, do NOT change, delete or recreate the Inbound Webhook trigger, the Create/Update Contact step, the "<source tag>" tag step or the "<delivery email>" step.

After the "<delivery email>" step, add an If/Else with branches in this order:
1. "Member": Contact Tags includes "joined heart attractor program" → no actions (end).
2. "Already on list": Contact Tags includes "daily email list" → no actions (end).
3. "None" (new people):
   a. Wait: 1 day
   b. Send Email "<cross-promo email name>" (details below)
   c. Wait: 1 day
   d. Add Contact Tag "daily email list" (existing tag, don't create a new one)

Email "<cross-promo email name>":
Subject: <short lowercase subject>
Body (each line its own short paragraph, blank line between):
<body>
Make the word "here" a link to: <tracked link>
```

   If someone may have taken another lead magnet in the last day or two (not yet on the list), add a branch before "None": Contact Tags includes "<other source tag>" → Wait 1 day → Add Contact Tag "daily email list".
6b. **The bonus email mirrors the other lead magnet's bonus.** Training people get "a bonus for you: The Love Scale"; Love Scale people get "a bonus for you: the full training". Olly rejected a plain invite ("this is for people who've watched the training and the bonus is the scale").
7. **Templates:** picking Olly's email template in GHL can REPLACE the body (once it pasted the results email into the bonus step). Pick the template first, then paste the body, then check it.
8. **Cross-promote from the existing workflows:** in each other lead magnet's workflow, the "None" branch's day-1 email should offer the new lead magnet (or add a second offer on a later day). Give the AI the same do-not-touch preamble.
9. **Publish**, then **test end to end on Olly's phone** with `?utm_source=test&utm_medium=test` and a real inbox: contact fields, both tags (source + no `daily email list` until day 2 for a new contact), UTM Source = test, the email arrives with merge fields filled. Then delete the test contact.

10. **Social image (link preview) in the GHL page settings: a JPG under ~300 KB, about 800–1200 px, no transparency.** WhatsApp and iMessage skip a heavy image (the Belief Finder's 1.19 MB PNG) and show the favicon instead; transparent corners show black. Check with `curl -sL <page> | grep og:image` then `curl -sI <image>` for Content-Length. Make the JPG with PIL (white background) and save it in `funnel/brand/`. A preview already sent keeps its old picture; new links (each `?p=` is new) pick up the change.

### Per-content tracking through ManyChat (tested 2026-10-29)
- ManyChat can't tell which post a comment came from: `{{last_request.source_request.media.id}}` came back empty in a live test, and ManyChat staff confirm there's no post ID for comment triggers. Per-Reel tracking needs its own automation per post ("next post or reel" trigger, its own utm_content). Use it only for the Reels being tested, not all 35 a week.
- Give each content type its own keyword when it needs separate tracking: Reels FEELING (feeling_keyword), carousels EMOTION (emotion_keyword). For DM keywords that are everyday words, set the DM trigger to "message is" (exact), not "contains".
- Keyword DMs aren't linked to a Reel, so comments undercount leads on Reels that offer "or DM me".

### Webhook payload checks (2026-10-29)
- Never put a `//` comment on the same line as the payload object. The A/B note on the Feeling Finder payload line commented out current_emotion and all_feelings for two days without any error. Comments go on their own line above.
- After any change to a page that sends a webhook (A/B variant, new field, copy edit near the script), do one real test submission and check every mapped field is filled on the contact in GHL, not just that the contact was created.

## 4. Emails

- **No preview text and one call to action per email (no P.S. when the email has a link)** (Olly, 2026-11-03).
- Olly's broadcast style: short lowercase subjects (1-4 words), one line per paragraph, blank lines between, "===> here" linked, sign-off "Speak soon, / Olly". ➡️ for bullet lists. No em dashes.
- Olly pastes emails into GHL formatted as **Arial, 18px, 1.5 line spacing**. Give him a copy page (Artifact) with a "Copy email" button that writes `text/html` (inline styles, linked "here") plus subject/preview copy buttons. Example: `marketing/email-sequences/scale-check-emails-copy.html`.
- Never claim results that aren't known ("most people are surprised…").
- **The result email mirrors the results page.** Any copy change on the page gets the same change in the result email (`marketing/email-sequences/make_ff_result.py` for The Feeling Finder), shown first as a now-vs-new preview with the changed lines highlighted.
- **Updating an email in a live workflow (2026-12-04, worked):** change the text in the template script and run it (it saves over the same-named template through the API). The Send Email step keeps its own copy, so Olly then re-picks the template in that step's Templates dropdown and saves (he saw the old email until he did). Then check the workflow still shows Published. Never ask him to edit or paste the email by hand.

## 5. Tracking

- **Links on the page:** apply buttons use `https://ollyhenson.com/apply?utm_source=<lead magnet slug>&utm_medium=result&utm_campaign=heart_attractor` (applications record it in the HA UTM fields).
- **Email links:** `utm_source=email&utm_medium=<email name slug>&utm_campaign=<lead magnet campaign>`.
- **Traffic links to the new page**, one per placement: `https://ollyhenson.com/<path>?utm_source=<youtube|instagram|tiktok|facebook>&utm_medium=<description|shorts|bio|story|dm>&utm_campaign=<lead magnet campaign>`. Log every link in `marketing/memory/utm-link-log.md` (newest at top).
- **Short redirects: I make them myself** with `tools/ghl-redirect.sh` (GHL API, 2026-11-03; Olly: making them by hand "takes me forever"). Never hand Olly a list of redirects to make.
- **Manual DMs:** short GHL redirects (Sites → Settings → URL Redirects, e.g. `/scale-tt` → the long UTM link). Once he confirms they work (UTMs survive the redirect), put copy buttons for them in the Hub Overview ("Application links to send" box pattern).
- **Short links for anything typed or sent by hand** ("if I send someone a massive long UTM link, they'll be confused and won't click"). One redirect = one tracked link: check a path isn't already used for another medium (/lovescale = description, so Shorts got /love).
- **One full table of short links, every placement, in one go** (Olly: "create a full table… everywhere"): Instagram, DM, Facebook, TikTok, YouTube description, Shorts, community posts (`/<path>-yc`) and a sayable one (`/feel`). Typed or spoken places (Shorts captions, community posts) always get the short address, never a UTM link.
- **Once Olly says the redirects work, put them in the Hub** (Links tab, and the community-post row in the YouTube calendar), one copy button per link ("can't copy… put them separate").
- Hub page-view beacon (not optional any more, 2026-10-26: every lead magnet page sends it, page name added to `PAGES` in `functions/api/track.js` and the tag counted in `functions/api/ghl-sources.js`, so the Overview shows its visits and sign-ups): `navigator.sendBeacon('https://hub.ollyhenson.com/api/track', '<page>|<source>|<medium>|<content>')` on the live domain only, like the opt-in and application pages.

## 6. After it's live

- Add a row to the lead magnet table at the top of this file.
- Add a changelog entry to `funnel/CLAUDE.md` (page, webhook, payload, workflow steps, preview link).
- Add the CTA to the content tools (Content Idea Generator / Story generator) per platform: Instagram = ManyChat keyword ("Reply <WORD>"), TikTok = "DM me <WORD>" and Olly sends the short link by hand, YouTube = description line 2 + Shorts say the short address.
- **A/B test a page change instead of guessing** (2026-10-28, phone image vs none): variant B in its own file, payload `variant` ("plain" / "phone") mapped to a GHL field (FF Variant), its own beacon page name (`feelingb`) added to `PAGES`. GHL split tests give variation pages their own URLs; that's normal, but only ever share the main path. Read the result after ~100 visits each: sign-ups per variant ÷ Hub visits per variant.
- **Replacing a lead magnet:** the old page stays live but unpromoted, its tags and workflow stay, every visible mention is renamed (content generator, Hub captions with a one-time migration, emails, ManyChat keyword, redirects such as /scale), and its row in the table above is marked retired.
- YouTube description line 2 format: `💜 <hook question>? Take the free 2-minute check: <tracked link>`.

## Examples

- **Good (approved 2026-12-09): The Belief Finder** (`sections/belief-finder.html`, preview https://claude.ai/artifact/PpfVRRzc7PzRJNtCJAq2He). For quiet applicants. 3 questions (what's happening / how love feels / "Deep down, part of me thinks…"), 8 beliefs clustered from all 121 applications ("It's not going to happen for me", "It's too late for me", "There's no one good out there", "Nobody stays", "I only attract the wrong people", "I'm invisible to the people I want", "I have to fix myself first", "Love isn't safe for me"). Result: the belief, how it shows up, why it doesn't feel like a belief, why you can't think your way out, what changes; no method. CTA: reply with your belief → voice note, plus a "Copy my belief" button.
- **Rejected (2026-12-09): "The Relationship Rehearsal"**, a guided 5-minute rehearsal + daily check-in. It taught the method, so a failed try at home would prove "it doesn't work for me".

## Changelog
- **2026-10-28 skill review:** From The Feeling Finder build. Page rules: fewest steps one choice each, painful-only "now" options with type-your-own, result in their own words spoken to them, gate headline sells result + plan, whole image small, previews only contain what the live page has. Tracking: one full short-link table for every placement, typed/spoken places get short addresses, redirects go into the Hub with separate copy buttons. New: A/B test pattern and how to retire a lead magnet; The Love Scale marked retired. Why: each came from a correction or request from Olly during the build.
- **2026-10-28:** The Feeling Finder built and live (3 steps: main emotion now from 16 painful options + type your own, 4 intentions typed in, one emotion they'd feel with their person; result = their emotion, traffic-light scale You're here vs Where you need to be, intentions, embody it, The Attraction Formula box). Lessons: the payload key for intentions is `person` (map FF Intentions to `{{inboundWebhookRequest.person}}`); refresh Fetch Sample Requests after the payload changes or new keys don't show in the mapping menu (typing them works anyway); the email template replaced the AI-written body again; GHL can't add a tag condition until the tag exists (create it in Settings → Tags first). The Love Scale is being phased out: training workflow bonus now offers The Feeling Finder; /scale → /feeling redirect after go-live.
- **2026-10-26 skill review:** Added page rules from The Love Scale build (lean result pages, one next step per traffic source, plain instructions, product-name buttons, catchy tool name with internal names kept, SEO copy), preview-before-copy, mirrored bonus emails, short links with one-redirect-per-medium, and made the Hub beacon + track/ghl-sources update a required step. Why: each came from a correction or request from Olly while building The Love Scale.
- **2026-10-29: Skill review.** Added "Webhook payload checks": no inline comments on payload lines; test-submit and check every field after any page change. Why: the Feeling Finder stopped sending current emotion after the A/B edit and Olly spotted it in GHL a day later.
- **2026-10-30: Skill review.** Added "Per-content tracking through ManyChat": no post ID (tested), per-post automations only for tested Reels, a keyword per content type with exact-match DMs, DM leads aren't tied to a Reel. Why: the carousel EMOTION setup and the post-ID test.

- **2026-11-15: Skill review.** Added the DM plan request to the lead magnet table (own tag, joins the ecosystem like the others) and the rule to pick the bonus by where they came from. Why: Olly: "make sure these people are on the right lists and segmented the same way", and he chose the video training as their bonus because they've usually done the Feeling Finder.
- **2026-12-04: Skill review.** Feeling Finder result copy edits. Added: result copy lines from the v7 core argument (subconscious belief, emotions of the relationship you want, life together), with the old lines on the never list; apply sentence kept to about 30 words; no repeating the line below; every change in both split-test files; copy preview = auto-answered test result. Emails: result email mirrors the page; updating a live workflow email = script saves template, Olly re-picks it in the step. Why: Olly rewrote 4 lines to match the subconscious-belief argument, shortened the CTA, removed a duplicate wife line and heart, and the workflow step kept the old email until the template was re-picked. Nothing removed: no older rule contradicted these.
- **2026-12-05: Skill review.** Olly reverted the apply sentence to the 16 Nov wording ("put Emotional Resonance into practice and get things moving...") on both split pages and in the result email, after seeing before/now side by side. Replaced the apply-sentence rule and dropped its "never 'get things moving'" line (overridden). Added the before-vs-now comparison process (two tabs, old wording from the preview Artifacts when git lacks it).
- **2026-12-09: Skill review.** From the quiet-leads lead magnet (The Belief Finder). Added: never teach the method in a free tool (Olly rejected a guided rehearsal: they'd do it wrong and decide it can't work for them); ideas = short brain dump with one pick (a long write-up was "way too much for me to read"); build options from all applications so everyone recognises themselves; quiet-lead CTA = reply for a voice note; new Examples section (Belief Finder good, Relationship Rehearsal rejected). Nothing removed: no older rule contradicted these. Open for the build: the "always collect first name, last name and email" rule vs the page's "No email needed" line (quiet applicants are already contacts): ask Olly.
- **2026-12-11: Skill review.** Olly: the Belief Finder link showed the favicon, not the GHL image. Cause: the social image was a 1.19 MB transparent PNG, too heavy for WhatsApp/iMessage. Added GHL step 10 (social image = light JPG, how to check it). Fixed with `funnel/brand/belief-finder-share.jpg` (52 KB), swapped in by Olly.
