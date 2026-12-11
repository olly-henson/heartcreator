# ⚠️ READ FIRST: Olly's real voice (2026-12-01, from every email he sent in November 2026)

Olly: "I want the generator to now start creating almost near on perfect matches to how I write and what I'm consistently writing about." He wrote most November emails himself; the older rules below "didn't really sound like me". Where anything further down disagrees with this section, this section wins.

- **Source:** all 33 GHL emails sent 1-30 Nov (30 daily + 3 pitch), bodies + open rates + Hub calendar type: `marketing/email-voice/2026-11-sent-emails.md` (kept out of git: member quotes). Rebuild for a new month: `node tools/ghl-email-stats.mjs <scratch>/em.json`, Hub state (`npx wrangler kv key get --namespace-id f6ae5047d04c492d9409f74cdb3bb920 record --remote`) to `<scratch>/state.json`, then `node marketing/email-voice/pull_month.mjs <scratch>` (edit the November filter).
- **In the generator:** `EMAIL_VOICE` (topics, build, sentence habits, 4 real example emails, pitch-email pattern) feeds `emailPrompt()`; the type rules in `POST_TYPES` "Email · ..." follow his real shapes; `EMAIL_SUBJECT_DATA` = Nov open rates. v264.
- **What he writes about:** one story from new doors: intellectualization (overthinking, worrying, doubting, trying to "fix" yourself) → Emotional Resonance (feel the emotions of the relationship you want ahead of time, every day). Proof = friends who settled down doing far less and "just knew", and Olly meeting Jules. The 3 steps in Free value emails.
- **Mix he actually sent:** Belief breaking 14, Free value 6, Personal story 3, Invitation (pitch) 3, Results share 2, Science 1, The vision 1, Ask them to reply 1.
- **Open rates (same list size, 430-477):** best "i'm sorry" 56% (reply type, honest real-life reason), "bit random" 46% (about me). Middle 31-36%: "how to [outcome]" and "the moment" subjects. Worst: "motivation to find love in this email" 23%, "she did it" 25%, method words / slogans / single abstract words ~30%. Pitch-day dailies go to the cold half only (26 Nov 13%): never compare them (generator drops Thursdays from the live stats).
- **Pitch emails** = that day's value email word for word + a 2-4 line close ("If you're ready to put this into action..." → apply [here] → "I'll be in touch with the next steps"). Warm list opens 73-92%.
- **His " - " pause is IN (Olly 2026-12-01: "write them the way that I do"):** emails use a spaced hyphen mid-sentence, 1 to 4 per email, never an em dash. Emails only; other channels keep the no-hyphen rule.
- **Pitch day option (v267, 2026-12-01):** email type "Pitch day" writes one value email + a separate `close`; the card shows a Pitch close box + Copy pitch / Copy daily (pitch day) buttons; `pitchEmail()` puts the close where "Talk soon," was, before "Olly". Add to calendar sends `pitch:true, pitchBody`; the Hub (`placePendingEmail`) fills the next pitch day whose pitch entry is empty and whose daily is missing or empty (never overwrites text).
- **Live stats:** the Hub endpoint (functions/api/track/email-stats.js) leaves out "Daily email (pitch day)" campaigns since 2026-12-01 (deployed); the generator's Thursday filter was removed.

---

# Skill — Email Creation

## Metadata

- **Skill name:** Email Creation
- **Owner:** Olly Henson — Olly Henson Coaching
- **Department:** Marketing / Email
- **Version:** 3.0 — merged from skills_email-marketing.md, skills_email-player-secrets.md and memory/meditation-nurture-sequence-LIVE.md
- **Date:** 2026-07-03

This is the single skill file for all Heart Creator email work — the nurture sequence, broadcast campaigns, subject line and hook technique, and the live sequence content itself. Read this file in full before writing any email.

**Maintenance rule:** do not split this file back into separate skill files without explicit instruction from Olly. It was deliberately merged from three separate files (rules, live content, hook technique) because relying on cross-references between them wasn't a strong enough guarantee that all three would actually get read together before drafting an email. Keep new email-related content inside this file's existing sections rather than spinning up a new standalone file.

---

## 1. Purpose

Two email streams:

1. **Meditation download nurture sequence** — an every-other-day campaign sent to contacts tagged "Meditation Download" in GoHighLevel. Contacts enter after downloading the free Heart Activation Meditation. The single goal of every email: move the prospect one step closer to believing that shifting out of survival mode and into creative mode (via The Creation Formula Meditation) is the missing piece that will finally allow them to create the change they've been working toward — and wanting to join the Heart Creator Community on Skool.
2. **Broadcast campaigns** — one-off sends to the wider list: old clients, old leads, people who downloaded the meditation but didn't join, people who finished the nurture sequence but haven't joined. See Section 6.

---

## 2. Nurture Sequence — Campaign Overview

- **Platform:** GoHighLevel
- **Tag:** Meditation Download
- **Frequency:** Every other day
- **Entry point:** Free Heart Activation Meditation download (via `https://ollyhenson.com/meditation` or Instagram ManyChat)
- **End goal:** Prospect joins the Heart Creator Community on Skool at `https://www.skool.com/heartcreator` (7-Day Free Trial, $30/mo or $300/yr)
- **Sequence length:** 9 emails + delivery email (see Section 7 for full live content)

### Sequence Arc

| Phase | Emails | Goal |
|-------|--------|------|
| Trust & Validation | 1–3 | Make them feel seen. Build trust. No ask yet. |
| Mechanism | 4–6 | Introduce and deepen the cause and the solution |
| Conviction | 7–9 | Framework, objection handling, personal story |
| Invitation | 9 | Forward-pace the vision. Soft invite to join. |

### Email Content Mix

Vary the type across the sequence — never run the same type twice in a row.

| Type | Purpose | Frequency |
|------|---------|-----------|
| **Empathy / connection** | Pure emotional validation — no solution, no CTA — makes them feel heard and not alone | Every 5–6 emails |
| **Belief shift** | Change how they see why they're stuck — remove self-blame, introduce the actual cause | Most common |
| **Personal story** | Olly's own experience — chronic illness journey, the $13k month — builds trust and proves the mechanism | Every 4–5 emails |
| **Education** | The nervous system, fight/flight, Heart Coherence, brainwaves, subconscious — deepen understanding | Regular |
| **Framework** | A simple numbered or staged structure that makes the path to change feel achievable | Occasional |
| **Objection handling** | Address "I've tried everything", "I can't make it work for me", "is this different?" | As needed |
| **Client proof** | Mini-wins from real clients (Isabell, Anas — use only real results) | As available |
| **Mission** | Why Olly does this work — connection and authority without bragging | Every 8–10 emails |

---

## 3. Process

### ⭐ THE WEEKLY EMAIL PROCESS (every Tuesday, from 2026-12-08). Use this, never one email at a time
Why: the week of 1 Dec took Olly ~1h40 for 7 emails (general drafts he rewrote, then each added and sent to GHL by hand). Olly 2026-12-08: "make it more efficient than last week ... next Tuesday we go with this and continue to make it more efficient".
1. **Write (content generator, Email tab):** type **My week (my templates)** (the default) → check the boxes first: **An applicant's words** feeds all 7 emails (Clear it unless he wants that), **My stories** holds his real moments for the personal story email → **Write my week (7 emails)**. It writes 7 emails from today, one per day (see "Weekly templates" below). How many ideas is ignored (hidden).
2. **Check + edit** each card, **Save email**. Wrong mix → **🔀 Shuffle this week** → write again. A day missing → **✍️ Write the missing day** (top of the cards). If the cards were already removed: type **Template: <name>**, How many = 1, **Add to calendar** = next free day.
3. **Add the whole week to calendar** → the Hub puts each email on its own date (Thursday fills the Pitch + Daily email (pitch day) entries; a busy day moves to the next free day; nothing with text is overwritten).
4. **Hub → Email calendar → ☑️ Select days to send to GHL** → tap the days → **📨 Send N selected days to GHL** (makes/updates the GHL templates; unchanged ones are skipped). Or **📨 Send all drafts to GHL**.
5. **Claude makes the GHL draft campaigns via the API** (see "GHL campaign API" in section 6): one per email, content from its template, subject, From **Olly Henson / olly@ollyhenson.com**. Test-send the first one to olly@ollyhenson.com and wait for "looks good".
6. **Olly opens each draft in GHL** (Marketing → Emails → Campaigns), picks the smart list + time from the table Claude gives him (date, list, time, subject, campaign name), schedules. Lists: Daily email on normal days; Thursday = Pitch → **Pitch**, Daily email (pitch day) → **Daily email (pitch day)**. Times = the Hub's send-time slots (10am / 3pm New York = 17:00 / 22:00 Cape Town, alternating).
7. **Claude checks + closes:** `node tools/ghl-email-schedule.mjs 12` (all scheduled, right times, no gap or double day), then marks the week's Hub emails `scheduled` in KV and copies over any subject Olly changed in GHL (re-stamp `ghlTpl.sig` so the Hub doesn't say "changed since GHL"). Tell him to refresh the Hub.
- **Next to make it faster:** a Hub button that makes the GHL drafts itself (step 5 without Claude), and a score tag so the Pitch lists can be targeted by the API, so the button can also schedule (step 6).

### Weekly templates (generator "My week", 2026-12-08). The backbone, but never the same week twice
- Templates = Olly's own emails from 30 Nov-7 Dec, word for word as the model in each prompt (`EMAIL_TEMPLATES` in the generator): **Monday motivation** (stays on Monday), **Emotion check**, **You don't need to** (open loop into the pitch day only when it's the day before), **Pitch day** (Thursday), **Name it** (Intellectualization → subconscious → Emotional Resonance), **One-line question** (Saturday), **Doubts + my story**, **Personal story** (from his My stories box).
- **Variety rule (Olly: "they're just the same emails every week ... I still need some form of variation"):** each week = 3 of his templates + 2 wildcards from his best November shapes (i'm sorry reply email, 5 year plan belief breaker, bit random, I'm so happy for you, the vision), shuffled across days; every template steps through its own 7-angle bank (no angle repeats for 7 weeks); the pitch-day shape rotates (3 steps / what not to do vs what to do / problem and solution / why it hasn't happened yet). Every other week one wildcard becomes the **Personal story**.
- **Personal story (Olly: "a personal story every now and then that makes it more relatable ... in a similar style"):** only his real moments from the My stories box + his approved facts (UK, Welsh heritage, Cape Town, Jules, the overthinker, the daily emotional state, they both just knew). Never invent people, places, dialogue or events; thin story = short story or [placeholders].
- Refresh the templates from his latest sent week (GHL `downloadUrl` of each schedule + `tools/ghl-email-stats.mjs`) when his shapes change.

### Step 1 — Load the foundation files
Before writing, read:
- `memory/argument_sheet.md` — the email must connect to at least one stage of the argument
- `memory/avatar-catrin.md` — the reader is Catrin (real member, primary avatar; Rachel/Amy and prospect_avatars.md are superseded)
- **The outcome, in the best applicants' words (2026-11-13):** she wants a life partner, "someone I can marry, have children with and build a life with". When an email names what she wants, use this (all three parts, no comma before "and"), not "a relationship" or "the one".
- `memory/prospect_intel.md` — check for recent real prospect language to weave in
- Section 7 of this file (live nurture sequence) — for nurture emails, confirm you're not duplicating an existing email's angle
- Section 8 of this file (Email Player Secrets) — for subject line technique and content-type variety, always, not just when asked

- **Their feelings, from the Feeling Finder (2026-12-01, 38 best applicants: joined, rated Good or will invest $1k+):** the survival emotion they're in now = **Hopelessness** (18%), **Loneliness** (13%), **Anxiety** (11%); the emotion they want with their person = **Belonging** (24%), **Love** (18%), **Safety** (16%). Everyone else leads with Anxiety (22%): hopelessness is what marks the best ones. Strongest before/after: from alone to belonging. Doubt is a thought, not an emotion: never list it as one.
- **Olly's own sent emails come first (2026-12-01):** read the top section of this file and `marketing/email-voice/<month>-sent-emails.md` before writing. Why: the general style rules alone "didn't really sound like me".

### Step 2 — Choose the email type
Decide which type this email is and what single belief, emotion, or idea it will land. One email, one job.

### Step 3 — Write the email
Follow the voice and structure rules in Section 4. Draft the full email including the subject line. No preview text (Olly, 2026-11-03).

### Step 4 — Choose the CTA (or no CTA)
Select the appropriate CTA from Section 5. Not every email needs one.

### Step 5 — Quality check
Before finalising, ask:
- Does this feel like Olly wrote it — human, direct, never corporate?
- Does every line earn its place?
- Would the primary avatar feel seen and understood reading this?
- Does it connect to the argument?
- If there's a CTA, is it soft and conversational — never pushy?
- Have I used a subject line technique from Section 8, and not repeated the same technique or content type as the last email?
- Put it next to one of his real emails (top of this file): same openers, colon line + term on its own line, single-quoted key word, " - " pauses, his sign-off? If a line could be in anyone's newsletter, rewrite it in his words.

### Step 6 — Judging which emails worked (2026-12-01)
- Compare open rates only between emails sent to a similar list size (the list grew 27 to 477 in November; early tiny sends run high).
- Never compare a "Daily email (pitch day)" send with normal days: it goes to part of the list only. The Hub stats endpoint leaves them out.
- Pitch emails go to the warmest people (73-92% opens): judge them against each other and by clicks/applications, not against daily emails.
- Replies count only for emails of type Ask them to reply (Olly: "only if the email asked for the reply"). Daily clicks are ~0 because most have no link: opens are the measure.
- Use the Hub email calendar's `type` for each email (Belief breaking, Free value...) when grouping results.

---

## 4. Voice and Structure Rules

### The writing style — non-negotiable

- **Short lines.** Single sentences as their own paragraph. Creates pace and pulls the reader down.
- **Ellipsis (...)** used deliberately to create forward momentum and open loops. Not overused.
- **Plain language throughout.** No clinical terms, no wellness jargon, no corporate language.
- **British English** — spelling, grammar, phrasing throughout.
- **First person, conversational** — sounds like a message from someone who has been through it.
- **Never preachy.** Never "you deserve this." Never aspirational wellness-influencer tone.
- **Personal story is the primary credibility anchor** — not credentials.
- **Rhetorical questions** used to maintain momentum.
- **Reframe blame before offering solution** — "it's not your fault" and "it's not an information problem" remove self-blame and open the prospect to the real cause.
- **Manage expectations honestly** — "it is going to take learning and consistent practice" builds credibility.
- **Specific losses and specific life events** outperform vague statements — name the wedding, the sport, the business.
- **Write like you talk** — casual, personality-driven, imperfect beats polished and corporate (see Section 8).
- **His " - " pause is welcome in emails (Olly 2026-12-01: "write them the way that I do")**: a spaced hyphen mid-sentence before the payoff, 1-4 per email ("What I'm going to take you through today - is the solution to this."). Emails only: other channels keep the no-hyphen rule. Never an em dash.
- **His recurring moves** (full list at the top of this file): the reader's thought in quotes on its own line; "I hear this a lot"; friends who settled down and "just knew"; a colon line then the term alone ("The technical term for this is:" / "Intellectualization."); single quotes on the key word ('feel', 'fix'); groups of three; "Talk soon,".

### Subject lines
- Two styles, from November's real open rates (2026-12-01, overrides the old "one to four words" and "how-to loses" rules): (1) the personal text, his standouts at 46-56% ("i'm sorry", "bit random", "tired", "the 5 year plan?"); (2) the outcome or the moment, his dependable 31-36% ("how to meet your person (and settle down)", "giving up on dating", "what did your married friends actually do?"). Pitch emails: the "how to [outcome]" line wins (73-78%).
- **Real open rates decide, not taste (Olly, 2026-11-10: "it's quite clear that there's a pattern here").** November daily emails: "tired" 53%, "You know more about love than your married friends" 48%, "the day I met my wife" 43%, "why love isn't working" 40% vs "do you do this?" 20%, "she did it" 22%, "How to attract real love" 27%, "How to know if you'll find love" 27%.
  - Win: a feeling, a piece of Olly's own life, or a surprising claim about the reader.
  - Lose: subjects about the email itself ("motivation to find love in this email" 23%), method words ("How to actually get into emotional resonance" 30%), slogans/equations ("This = marriage + children + love"), single abstract words ("believe"), vague ones ("she did it" 25%).
- Plain language. No clickbait, no false urgency, never promise what the email doesn't pay off.
- Always use one of the techniques in Section 8. Rotate, never the same technique twice in a row.
- Examples (real winners): *"i'm sorry"* 56% / *"bit random"* 46% / *"the 5 year plan?"* 46% / *"tired"* / *"how to meet your person (and settle down)"* (36% daily, 78% pitch)

### Preview text: none
- Olly doesn't use preview text (2026-11-03): subject, then straight into the email. Never write one.

### One call to action
- One CTA per email. If the email has a link, NO P.S. (two CTAs confuse). A P.S. only in an email with no link (2026-11-03).

### Length
- **180–350 words** for most daily emails (his real November range); personal stories up to ~450; reply emails ~120
- Every line earns its place
- Ben Settle's sweet spot is 200–300 words, ideal around 250 — lean toward the shorter end for broadcast emails specifically

### Emoji usage
- Minimal and purposeful — 0 to 2 per email
- 👉 to open a key statement
- ✅ for Promised Land / positive outcomes only
- ➡️ or ⏩ for symptom or problem lists
- 1️⃣2️⃣3️⃣ for numbered frameworks only
- His own emoji (2026-12-01): 😎 playful win, 😂 laughing at himself, 😩 / 🫣 honest moment, ❌ for "what not to do" lists. (💚 never appeared in his emails: dropped.)
- Never decorative

### Lists
- ✅ checkmarks — Promised Land, positive outcomes
- ➡️ arrows — symptoms, problems, what they're experiencing
- 1️⃣2️⃣3️⃣ — sequential frameworks only
- 4–6 items maximum

---

## 5. CTA Options

Choose one per email — or use no CTA for empathy and open-loop emails.

| CTA Type | When to use | Example |
|----------|------------|---------|
| **Join Community link** | Conviction and invitation emails (late nurture sequence) | "If you'd like some help putting this into practice — you can join the Heart Creator Community here: [link]" |
| **Open loop** | When the concept needs to land and sit | End on the idea. Let it breathe. No link. |
| **Reply invite** | Empathy and connection emails, or survey-style emails | "Drop me a reply if any of this resonates — I read every one." |
| **No CTA** | Pure empathy and personal story emails | End on a personal commitment or reassurance. No ask. |

**Join Community link:** `https://www.skool.com/heartcreator`

**CTA tone rules:**
- Always soft and conversational — never urgent, never pushy
- Never "click here" or "sign up now"
- Frame it as an offer, not an instruction
- "If you'd like some help with this" is a proven soft lead-in

### CTA Format — Non-Negotiable

CTAs are always inline hyperlinked text, never a plain URL and never `===> HERE`:

Approved:
```
If you'd like some help putting this into practice, you can join the Heart Creator Community here.
[here links to: https://www.skool.com/heartcreator?utm_source=email&utm_medium=broadcast&utm_campaign=community]
```

Rejected:
```
You can join the Heart Creator Community ===> HERE
```
Why rejected: `===> HERE` reads as over the top — hyperlink the natural word in the sentence instead.

**CTA frequency (broadcast):** the majority of broadcast emails carry no CTA. Use the Heart Creator Community CTA roughly every 7th email — check recent sends in Notion before adding one so it doesn't feel like a constant pitch.

### UTM Links — Email vs Other Channels

Every channel gets its own UTM. Never copy an Instagram UTM into an email.

| Channel | utm_source | utm_medium |
|---------|-----------|-----------|
| Email Broadcast | email | broadcast |
| Instagram Reels | instagram | reels |
| Instagram Stories | instagram | stories |

---

## 6. Broadcast Campaigns

### Which GHL smart list gets which email (names renamed by Olly 2026-11-04: ALWAYS use these names)
- **Daily email** = all subscribers who opened/clicked in the last 14 days (tag `engaged recently`). Normal days: the daily email goes here.
- **Pitch** = Daily email people with score 6+, not applied, not members, **and FF Current Emotion is not empty** (did the Feeling Finder; decided 2026-12-11, GHL filter still to add with Olly before the 17 Dec pitch). Pitch days (every Thursday from 12 Nov 2026, or the Hub's PITCH entries): the personal pitch goes here.
- **Daily email (pitch day)** = the other Daily email people, applicants included (filters fixed 2026-12-01, see Process 5 below), **plus a 4th box for anyone whose FF Current Emotion is empty** (warm, high score, but no Feeling Finder: they get the normal daily email, not a pitch and not nothing; to add with the Pitch filter). Check: Daily email = Pitch + Daily email (pitch day) + engaged members (486 = 165 + 320 + 1). Pitch days: the normal email goes here. The generator's **Email · Pitch day** type writes both versions; Add to calendar fills both Hub entries.
- **Weekly email** = subscribers with no opens/clicks for 14+ days. Sundays: the week's best email goes here. Nothing else.
- **All subscribers** = everyone with tag `daily email list`. Never send to it; it's only the total.
- **Applicants**, **Members**, **Old Clients**: not part of the daily system. Never pitch Applicants.
- **Personal pitch (Olly 2026-12-11, first one Thu 17 Dec):** the pitch is built from their own Feeling Finder answers, because the automatic results email (about them) brought 5 applications while 5 general pitches (12 Nov-10 Dec: 616 delivered, 411 opens, 7 clicks, 1 application) brought 1. Merge fields: `{{contact.ff_current_emotion}}` (one capitalised word, e.g. Hopelessness; use it at the start of a line or subject), `{{contact.ff_intentions}}` (their 4 wishes in their own words joined by " · "; put it on its own line, never mid-sentence), `{{contact.ff_resonance}}` (e.g. Peace). Shape: how you feel now -> the partner you want -> the feeling you want -> what changes when you feel it (no method) -> apply [here]. Subject can carry the emotion: `{{contact.ff_current_emotion}} around love? try this`. One link, no P.S. Always test-send to Olly to see the fields fill. 432 of 451 Daily email people have the fields (11 Dec), so it could spread to daily emails later, but only after the pitch shows it lifts clicks/applications.
- The first pitch waits 14 days from the list start (29 Oct) so scores can build; only pitch if the **Pitch** list has 15+, else move it a week.
- **Measuring a pitch:** count applications from people who were on the Pitch list in the 2–3 days after (they've already seen the results page, so an application = the email worked). New-lead applications in the same days = the results page; report them separately. First pitch 12 Nov 2026 went to 39; estimate given 1–3. Pitch size = `engaged recently` + Engagement Score (custom field) 6+ minus applicants/members/DND; count it by API when asked.
- **Weekly email = a rotating set, never one email repeated** (Olly asked 2026-11-04 about repeating the same one): ~11 evergreen best emails (no dates, no "this week") in a 'Weekly email' workflow, Sundays, exits on the first open (goal: `engaged recently` added), week 12 = "still want these?", no open in 7 days -> remove `daily email list`. Why: the same subject every week reads as spam and hurts delivery.

### How the list setup works in GHL (built 2026-10-29 + 2026-11-04)
- `engaged recently` = opened/clicked in the last 14 days. 'Email engagement' workflow (open +1, click +3, Last Engaged = today) removes + re-adds the contact to 'Engaged recently timer' (add tag, wait 14 days, remove tag). 'Start engaged timer for new subscribers' starts the timer when `daily email list` is added (skips `attract with olly`).
- **Unsubscribes (2026-11-12):** 'Unsubscribed → clean up lists' workflow (LIVE). Triggers: Email DND enabled OR tag `unsubscribed` added. Removes `daily email list` + `engaged recently` and removes them from Engaged recently timer / Weekly email / Email engagement. Why: the smart lists never checked DND, and clicking the unsubscribe link counts as a click (+3 score, `engaged recently` re-added), so unsubscribers sat on Pitch and inflated the count. 22 old ones cleaned by API the same day.
- Claude agent key (marketing\.env) has contacts.write + workflows.readonly since 2026-11-04, so Claude adds/removes tags itself. New scopes take ~1 minute to work.

### Scheduling the daily email + checking what's scheduled (2026-11-07)
- **GHL campaign API (v3, GHL added it 2026-11-13; the marketing/.env PIT already has `emails/campaigns` read + write; header `Version: v3`):**
  - Create draft: `POST /emails/locations/{loc}/campaigns/emails` `{name, editorType:"html", templateId, timeZone:"Africa/Johannesburg", userId}` (userId = Olly's GHL user, as in hub-site/functions/api/email-template.js). `templateId` copies the template's full HTML, unsubscribe footer included.
  - Subject + sender: `PATCH .../campaigns/emails/{id}` `{subject, fromName:"Olly Henson", fromEmail:"olly@ollyhenson.com"}`. Sending domain = mail.ollyhenson.com (verified).
  - Test: `POST .../{id}/test` `{emails:["olly@ollyhenson.com"], subject, fromName, fromEmail, userId}` (merge fields get sample data).
  - Schedule: `POST .../{id}/schedule` `{scheduleType:"scheduled", timeZone, userId, emailMeta:{subject, fromName, fromEmail}, recipients:{...}, scheduleConfig:{sendAt:"YYYY-MM-DD hh:mm A"}}`. A draft can't hold a send time: the time only goes in with the schedule (and its list).
  - **Smart lists are invisible to the API** (they're saved per user; the key has no user): every one of Olly's returns `SMART_LIST_NOT_FOUND`. Tags work: `recipients:{type:"custom_segment", conditions:[{kind:"tag", values:[tagId], negate:false, join:"and"}, ...]}`; check with `POST .../campaigns/recipients/estimate` (count only). Daily email = tags `daily email list` + `engaged recently` (474 on 8 Dec; ~455-490 delivered after GHL skips unsubscribers). Pitch / Daily email (pitch day) use the score, so they can't be targeted until a score tag exists.
- **One daily email a day, in the evening Cape Town time.** No day empty, no two on the same day.
- **GHL account timezone = Africa/Harare (CAT, GMT+2, = Cape Town all year)** since 2026-11-07 (Settings → Business Profile → Time Zone). It was Europe/London, so the date picker said one day and the campaign page showed another (10 PM picked = midnight Cape Town = next day). If dates look off again, check this setting first. Never pick Africa/Cairo: Egypt has summer time, so it drifts an hour.
- **To check:** `node tools/ghl-email-schedule.mjs` lists the last sent and next scheduled campaigns in Cape Town time (subject, time, how many it went to).
- **Which emails worked (2026-11-10):** `node tools/ghl-email-stats.mjs out.json` pulls every campaign with delivered / opened / clicked (`GET /emails/schedule?showStats=true`; the per-campaign `/stats` endpoints are 401). Rank daily emails by open rate, delivered 50+ each, and say which ones went to a tiny early list. Opens include Apple Mail auto-opens: compare emails with each other, never with industry rates. Don't use per-contact conversation status for broadcasts: GHL doesn't log most bulk sends there. Use this for the send-time test below too.
- **When Olly asks "is it scheduled right?", answer exactly what he wants to check:** last email sent + next ones scheduled, Cape Town time, one line each. Then flag any gap or double day. Explanations of why come after, short.

### Process for any change to lists, tags or workflows
1. Read the record of what's already built (this section + NEXT.md) and check live tag counts through the API BEFORE proposing anything. State back what exists first.
2. Recency = a tag + a timer workflow. GHL smart-list date filters only offer is / is not / empty: never plan "within the last N days".
3. Every workflow = one copy-ready AI builder prompt FIRST (never click-by-click), then a short check list, then Draft -> Publish + Save.
4. Smart lists: one action per message ("step by step"), filters joined by AND go in ONE box (Add nested filter); separate boxes = OR.
5. **Smart list filters as fixed 2026-12-01** (Olly: "I just want the numbers to work out"): Daily email = `daily email list` + `engaged recently`. Pitch = those + score 6+ + not applicant + not joined. Daily email (pitch day) = box 1: daily email list + not joined + score < 6 + engaged recently, OR box 2: daily email list + applicant + not joined + engaged recently, OR box 3: daily email list + engaged recently + not joined + Engagement Score is empty (new subscribers with no opens yet: GHL's 'less than 6' skips blanks, so 93 people were on NEITHER pitch-day list). A third box (daily email list + NOT engaged recently) was removed: quiet subscribers only get the Weekly email workflow. Check: 486 = 165 + 320 + 1 joined member.
6. Count check after every list change: the lists must add up (e.g. Daily email = Pitch + Daily email (pitch day) + engaged members). Leave out Email DND / `unsubscribed` / `removed - not a fit` contacts when counting. Why: 2026-11-12 the Pitch smart list held 22 unsubscribers and looked bigger than it was.
6. **After a bulk tag change, verify on the live contact records** (GET /contacts/{id}), not the search. Why: 2026-11-12 /contacts/search still showed removed tags minutes later.
7. **Someone with `unsubscribed` but Email DND OFF = Olly turned them back on** (they got back in touch). Ask before touching their list tags. To finish a restore: DND off + remove `unsubscribed` (else they read as an unsubscriber in stats). Why: 2026-11-12 an applicant was restored this way and I nearly took them off the lists.

### Weekly email (dormant) workflow (LIVE 2026-11-05)
- Trigger: `engaged recently` removed (filter: has `daily email list`, not joined). Wait until Sunday 09:00, then 12 emails a week apart (11 evergreen + week 12 "should I stop emailing you?"), then if still not engaged remove `daily email list`. Goal: `engaged recently` added = exit back to the daily email. 75 contacts bulk-added via **Trigger automation**, all at once.
- Emails: `marketing/email-sequences/weekly-email-final/` (Olly's approved versions), copy/review page artifact TdT8tTRC5mcoF5ZfevVBhh (editable, Yes/No per email, saved in its db).
- **How emails get into GHL (the rule):** the AI builder attaches a template by name but leaves the text empty. So build one GHL template per email WITH the text inside first (`make_weekly_templates.py`: Daily Email Template shell = Arial 18px, line-height 1.5, purple footer with magenta unsubscribe; POST /emails/builder then /emails/builder/data), then the builder prompt names each step's template and sets From "Olly Henson" / olly@ollyhenson.com / reply-to on every step. Check one preview + one step's From before publishing.

### What Olly kept and cut in the weekly emails (2026-11-05)
- **Kept:** friends-comparison emails (the baggage test, tired, you know more than your married friends), intellectualization -> emotional resonance mechanism emails, his own story, Catrin's result, reply questions (worst dating advice, an ordinary Sunday, when did you feel like this?).
- **Cut:** metaphor and scenario emails (the radio manual, the 7pm text, "it'll happen when you stop looking"). Prefer direct mechanism + his Reel wording over clever analogies.
- **He removed every link** from the evergreen emails: pure value, no ask, except week 12's stay-on-the-list link.
- **Belief:** never say "you don't need to believe it first". Belief is essential AND it's built through emotional resonance (feeling like you're already with them). Source: his Reel "How to believe that you'll find love".
- **Write new emails from his recent Reel transcripts** (`reels\inbox\*.words.json`): same 3 steps (clear intentions, the emotions, embody daily), same phrases ("under the level of intellect", "we just felt it", "the psychiatrist's term").
- **Founder story = only** "I worked on my emotional state every day, then met Jules and we both just knew". Never the old 7-year relationship / breakup / teachers story.

### Checking the weekly (cold) workflow and pitch tracking (2026-11-18)
- Weekly workflow sent? Pull contacts on `daily email list` without `engaged recently`, read their conversations: outbound EMAIL messages with source `workflow` and the weekly subjects (weekly-email-final/wNN.json). Came back = got a weekly email AND has `engaged recently` (an open counts; GHL gives no per-message open status).
- Pitch link check: campaign `downloadUrl`/`templateDataDownloadUrl` from /emails/schedule; the link must be /apply with utm_content = the email slug; curl the link.kourse.com tracking URL and confirm the 302 keeps the UTMs.
- Applications by email = HA UTM Source `email` (Medium `daily_email` + utm_content slug, or `feeling_finder_result`). Contact dateAdded is when they FIRST joined, not when they applied: never date an application by it (an applicant looked like 30 Oct but came from the 12 Nov pitch).

### Never (lists)
- Never tell Olly something can't be done in GHL from memory. Why: 2026-12-08 I said campaigns can't be scheduled by API; GHL had added the APIs on 13 Nov. Check the current docs (marketplace.gohighlevel.com/docs/ghl/emails/) first.
- Never schedule real sends through the API without Olly's explicit yes for that exact set (days, list, count, times) and a test to olly@ollyhenson.com first. Drafts are fine to make; they send nothing.
- Never target `daily email list` alone as a stand-in for the Daily email smart list: it's 748 people (everyone, including the unengaged) vs 474.
- Never filter on a number field alone ("Engagement Score less than 6"): GHL skips blank values, so new subscribers with no opens fell through BOTH pitch-day lists (93 people, 2026-12-01). Pair it with an "is empty" box.
- Never ask Olly to choose list design he hasn't asked about. When the documented intent is clear, fix to it (2026-12-01: asking "quiet subscribers or engaged only?" confused him: "I just want the numbers to work out"). Walk GHL fixes one click per message and say what count to expect after each step.
- Never use the old list names (Engaged / Warm List / Cold List / Dormant / Daily Email List). Olly: "Use the new names please from now on."
- Never remove a condition from an OR box by deleting only its filter: what's left can match everyone (2026-11-04: the leftover "daily email list + not joined" box would have sent pitch-day email to the whole list). Delete the WHOLE box (Remove Filter), then re-check every remaining box.
- Never send to All subscribers.
- Never let a warm person get nothing on pitch day. Why: 2026-12-11 I proposed that Pitch people without the Feeling Finder "skip pitch day"; Olly: "I don't want to send them an email on a pitch day when they're really warm and then just not send them the application". Every list change must leave Daily email = Pitch + Daily email (pitch day) + engaged members.
- Never add campaigns or list variants for an untested idea. Why: 2026-12-11 Olly turned down a third pitch-day email (general pitch for the 16 without the Feeling Finder): "I don't want this going to be too complicated ... we don't know we're going to drive any clicks and applications". Test the smallest version first; split further only once it shows results.
- Never split a personalised send on the `feeling finder` tag alone: split on the field the email uses (FF Current Emotion empty / not empty). One tagged contact skipped the emotion question and would have got a blank subject line.
- Never assume a smart list leaves out unsubscribers. GHL won't email DND contacts but still counts them, and clicking the unsubscribe link counts as a click (+3 score, `engaged recently` re-added). The 'Unsubscribed → clean up lists' workflow now strips the list tags.
- Never say the emails caused applications without checking. Until 2026-11-12 every application came from the Feeling Finder results page invite, which only reaches NEW leads (it tells them a program exists so a later pitch isn't out of the blue).
- Resend winning emails every **90 days** with a new subject line, body unchanged (Olly 2026-11-04: "definitely with emails for sure especially every 90 days").

Separate from the nurture sequence. Broadcast emails are one-off sends to a wider list — old clients, old leads, people who downloaded the meditation but did not join, people who finished the nurture sequence but haven't joined the Community. Written fresh for email, not repurposed from another channel. Stored in the **Email Broadcast Campaigns** Notion database (`36e30e58-6a0d-811c-b455-ce8fe3da15be`).

Before writing, check Section 7 (live nurture sequence) to confirm the content angle isn't duplicating what prospects in the active nurture sequence are already receiving. Also always apply Section 8 (Email Player Secrets) for subject line and content-type variety.

### Database Fields

| Field | Notes |
|-------|-------|
| Subject Line | Short and personal, see Section 4 "Subject lines" |
| Preview | Leave empty: Olly doesn't use preview text (2026-11-03) |
| Email Content | The full body copy |
| CTA Yes/No | Whether this email carries a CTA |
| Type of Email | Select (Personal Story, Belief-Changing, etc.) |
| Status | Draft → Ready → Scheduled → Sent |
| Date | Send date |

---

## 7. Live Nurture Sequence (as in GHL)

> Version 4, updated 2026-07-29 — replaces v3 (2026-07-07). Read before writing any new nurture email, and before writing any Instagram Reels, Stories or broadcast content, to avoid duplicating an angle.
>
> Sequence: 10 emails (0-9), every other day, triggered by "Meditation Download" tag. Email 0 now asks the contact to reply "YES" to keep receiving the series — this is a deliverability/engagement play (improves open rate and inbox placement for the rest of the sequence and future broadcasts), not a hard gate that blocks anything downstream.
> Mechanism language shifted from "open your heart" / Heart Coherence (every email) to **survival mode → creative mode** as the primary state-shift framing — see `memory/argument_sheet.md` for the full updated argument. The heart is still where the feeling lands ("feel your future as real in your heart") but is no longer the headline mechanism name.
> Product name: **The Creation Formula Meditation** (renamed from "Heart Creator Program" 2026-07-29, then "The Creation Formula" → "The Creation Formula Meditation" 2026-07-30 — matches the About Page update; the literal email copy below still says "The Creation Formula" since it was dictated before the 07-30 rename — don't retroactively edit sent/historical email content, but use the Meditation-suffixed name for any new email work).
> New Email 9 transitions contacts from the nurture sequence into the regular broadcast list — explicit, sets expectations (paid offers will appear, no pressure, unsubscribe with no hard feelings).
> CTA destination: `https://www.skool.com/heartcreator/about` (Heart Creator no longer offers 1-2-1 coaching, only the Skool Community).
> Source file: `email-sequences/Email Nurture Sequence - v4_.md`

### Avatar & Rationale for This Sequence

**Core Argument:** It's not the technique — it's the state. A body and nervous system stuck in survival mode (not creative mode) blocks the ability to feel — and maintain feeling — the future as real.

**Avatar — Rachel:** High-paid tech professional with a side hustle, busy but spiritual, single, late 30s, US-based. Deeply into personal development. Driven, positive, always talking about her vision for her life, but wants it to come more naturally. Wants a long-term relationship, to start her own business, time and financial freedom, to look and feel a little younger. Believes she can do it but her efforts (visualising, feeling, affirming) aren't working and it's getting frustrating. Has read Dispenza, Neville Goddard, Reality Transurfing. Watches a lot of YouTube but doesn't feel heard. Constantly doubts herself and feels the need to control/force the outcome even though she knows that's not right. Getting bored of content that doesn't address the elephant in the room.

**What Rachel needs to understand:**
1. Her efforts aren't producing results because her body/nervous system is stuck in survival mode, not creative mode
2. Shifting into creative mode is what gives her access to her subconscious mind and lets her feel — and maintain — elevated emotions like joy, gratitude and freedom
3. Techniques she's already using (Dispenza, Neville Goddard, visualising, affirming) only work once she's in creative mode — they were never the problem
4. Shifting into creative mode is Step 1, non-negotiable and must come before holding an intention (Step 2)

**Why nothing is working (the sequence's core logic):** it's not a mindset problem, a consistency problem, or a question of capability — it's a state problem. Survival mode blocks access to the subconscious mind and to elevated emotions. Once the body shifts into creative mode, the techniques the prospect has already been using start to actually work.

**What this sequence must do:**
1. Recognise where they are and reframe it as a state problem, not a personal failing
2. Show them they're close — the techniques they've tried do work, but only from creative mode
3. Name what's actually blocking them (mind/body not calm, brainwaves not slowed, heart not open) and why it compounds over months/years if unaddressed
4. Prove the mechanism with Olly's personal story (364.12% income increase, late 2018, via Heart Coherence)
5. Explain why most manifestation techniques and teachers don't address this
6. Give the two-step framework: Step 1 – Shift Out of Survival Mode and Into Creative Mode, Step 2 – Think About & Feel Your Future
7. Sum everything up and pitch The Creation Formula Meditation inside the Heart Creator Community
8. Transition them cleanly into the broadcast list, setting expectations for what's next

---

### Email 0 (Delivery)
**Action Name:** Heart Activation Meditation - Delivery and expectations for upcoming content
**Subject:** Your heart meditation is inside

Hi {{contact.first_name}},

Your Heart Activation Meditation is ready for you.

You can listen and begin to use it ===> here

Also a heads up...

In the coming days, I'm going to take you through what you need to do if you're trying to consciously create something new in your life but nothing is happening.

If you know what you need to do but you really struggle to 'feel' your reality as real and maintain the belief that it's already happened...

The emails over the next few days will help you with this.

If you'd like to receive these, just reply "YES" to this email.

Talk to you soon,

Olly Henson

P.S If you're looking for desperate results to get an ex-back or win money quickly, this probably isn't going to be for you so feel free to unsubscribe.

---

### Email 1
**Action Name:** Recognition of where they are - I know it's frustrating
**Subject:** I know it's frustrating

So {{contact.first_name}}...

If you've read the books...

Watched a lot of manifestation content...

And you've tried many different ways to create something new in your life...

But nothing's really happening...

I'm about to tell you why that is.

Because I'm guessing you know that you need to be clear on what you want and that you need to 'feel' it as real.

But right now, no matter how hard you try or what technique you use - you just can't maintain the feeling and the belief that it will happen.

What's going on here is that you don't yet know how to truly 'feel' your future as real in your heart.

When you can feel your future as real in your heart, no matter what happens, that's when things will start to change for you.

And you'll get to leave behind the exhaustion and frustration of nothing happening.

It's actually much more practical than you think.

In the next couple of emails, I'll take you through how to start opening your heart so that you can truly 'feel' your future as real.

Stay tuned.

Olly

---

### Email 2
**Action Name:** Let them know they are so close and just need to get into creative mode
**Subject:** Why you can't 'feel' your future as real

So I want you to know…

You're actually very close to manifesting what you want.

There's just one small 'switch' that you need to make that will allow all of your efforts to pay off.

If the techniques that you are using right now feel like they don't really work for long enough…

Or you never truly 'feel' like you're already living in your new life...

And you keep doubting yourself and if creating what you want is even possible for you...

All this is - is that your body and nervous system and are in stress mode - not creative mode.

And it's completely normal.

I experienced the same frustration for many years.

This is why, no matter what technique you try, you just can't 'feel' it as real.

It doesn't matter how many affirmations we do, how many times we visualize or how many times we try and force ourselves to be positive...

Things just won't change if our body isn't in creative mode.

So getting our nervous system out of survival mode and putting ourselves into creative mode is essential to creating what we want.

I'll dive into this a little deeper in the next email.

Talk soon,

Olly

---

### Email 3
**Action Name:** Explain what's blocking their manifestation
**Subject:** this is blocking your manifestation

So {{contact.first_name}}...

When we want to create something consciously, here's what has to happen:

✅ Our mind needs to be calm

✅ Our body needs to be relaxed

✅ Our brainwaves need to slow down so we can access our subconscious mind

✅ And our heart needs to be open so that we can 'feel' our new reality

Many people simply skip this step or they just don't know how to do it.

So they try and force visualizing and 'feeling' their new reality but nothing changes.

This can go on for months or even years.

Eventually people get tired and in most cases, their life can feel like it's actually getting worse.

This is because trying to create something new consciously when your body and nervous system are in survival mode...

Is like driving your car around with your foot on the gas and the brake at the same time.

You end up going nowhere whilst burning yourself out.

I'll take you through the formula for getting into creative mode in the next few emails so stay tuned.

Olly

---

### Email 4
**Action Name:** Show personal proof
**Subject:** A little secret story about me

I don't know if I ever told you this?

But in November and December 2018, I managed to increase my income by 364.12%...

Through a random experiment.

So in late 2018, my life was in somewhat of a crisis.

I'd just come back from travelling Europe whilst running my remote personal training business.

And a few things happened.

1. I had to move back in with my parents, which at 28, wasn't ideal - (I needed my own space!)
2. I suffered a serious head injury in September which was significantly affecting my ability to work

But I needed to raise some cash so that I could move into my own place, buy a car and have some freedom.

So I ran an experiment.

Using a heart-tracking device and the affirmation:

"I have so much money and so much freedom."

Well in just two months, I'd made $17,914.16 more than the previous year, which for me at the time - was absolutely huge.

The Experiment

So I'd heard that you could access your subconscious mind, if you were able to get yourself into what's called:

'Heart Coherence'

Heart Coherence is a practice backed with 30 years of scientific research at the HeartMath Institute, California.

And it's a practice that helps you balance your nervous system and put you into creative mode.

In fact, in the image below, you can see the difference before and after using it and how it positively balances your nervous system: My theory was...

If I could shift myself into creative mode, could I 'feel' the emotions of my future?

Again, I had nothing to lose.

But by the middle of the third day of my experiment, something dramatically shifted in me.

During my practice and for the first time ever...

I could truly 'FEEL' what it was like to be financially free.

In my heart.

And just a few hours after this practice, I had an idea to offer my current clients a no-brainer offer.

And I was driven to put it into action immediately.

This offer would save my clients a lot of money making sure they got even better results the next year.

The result of that, was that I was able to move into my own two-bed apartment and purchased my Vauxhall Astra SRI 2.0. (It was pretty old but I felt cool in it!)

(You can see below the first photo in my new flat, the car and the difference in money in British pounds from 2017 to 2018)But something bigger took place that day.

From that day on, I realised how important it was to be out of stress mode and in creative mode if you ever wanted to create anything new in your life

So the next few years I went all in on turning this into a formula that anyone could use to create what they wanted.

I'll take you through this in the next email.

Talk soon,

Olly

---

### Email 5
**Action Name:** They need to know most techniques and teachers don't help people 'feel'
**Subject:** This actually annoys me

So {{contact.first_name}},

I must admit...

For a long time, I became quite disillusioned with the manifestation and reality creation world.

There seemed to always be an abundance of new techniques and people insisting that I needed to 'feel my future as real'.

But no matter how hard I tried - I just couldn't feel it.

For a long time, no matter how much I visualized...

Affirmed...

or even scripted...

Nothing changed.

I never truly believed that I was living in my new life.

I might be able to feel it for a few minutes but I could never maintain the feeling.

There always seemed to be something 'missing'.

Well that missing piece...

Was actually getting myself into the creative mode.

Man I wish I knew this earlier.

Because do you know what used to really annoy me?

It was the insistence that manifestation was easy and that you could change your reality over night.

But there was never any deep substance or proper coaching available to help you uncover what was actually going wrong.

I'll talk more in the next email about how you can practically get into creative mode and actually create what you want.

A heads up, if you're looking for overnight fixes and changing things out of desperation, this isn't going to be for you.

But if you're looking for a step-by-step formula for creating what you want - this will be really helpful.

Chat soon,

Olly

---

### Email 6
**Action Name:** Clarity on steps for creating what they want
**Subject:** The no bs way of creating what you want

So below...

Are the exact steps to follow...

If you are wanting to manifest and create something new in your life.

Whether that's health, wealth, a relationship or anything in between…

It doesn't matter.

1️⃣ Step 1 - Shift Out Of Survival Mode And Into Creative Mode

Your nervous system has to come out of survival mode in order for you to be able to 'feel' your new reality as real.

This is the non-negotiable foundation and it's why most people cannot consciously create change in their life.

2️⃣ Step 2 - Think About & Feel Your Future

Once you're in creative mode...

It's time to create.

From this place...

You can think about what you want as if it's already happened.

When creative mode is switched on you can now truly 'feel' like you are living in your new future.

This is what a successful manifestation practice looks like.

It won't happen overnight but in just a few days of doing this, you'll start seeing everything working your favour.

Talk soon,

Olly

---

### Email 7
**Action Name:** Summing everything up
**Subject:** ready?

So {{contact.first_name}},

We've covered a lot in the last few days…

But here's the summary of what you need to do in order to manifest the change you want in your life:

👉 Shift your body and nervous system out of survival mode and into creative mode.

This is going to allow you to think about what you want as if it's already happened and actually 'feel' as if it's already happened.

You'll know you're in creative mode and that things will actually change when:

✅ Your heart feels full as you think about your chosen future

✅ You can carry the feeling with you all day - no matter what happens

✅ When done right, you'll also feel more alive, like your soul has begun to come back online.

There's a vitality, calmness and excitement for life again.

That's when life gets good.

One final email tomorrow and then we're done with this short series.

Talk to you soon,

Olly

---

### Email 8
**Action Name:** Pitch to use The Creation Formula inside the Heart Creator Community
**Subject:** hey

Hey {{contact.first_name}}...

I hope the content that I've sent you over the last week or so has helped you realize why things aren't changing.

Thank you for taking the time to work through it and understand it.

The good news is that I have solution for you that will help you get unstuck.

That will help you shift yourself out of survival mode and into creative mode so that you can actually create what you want in your life.

So you can experience the joy of the new job or business...

The freedom of the financial abundance...

The gratitude for the amazing relationship...

Or the peace from your healing.

That solution is 'The Creation Formula'.

This is my step-by-step system inside my private community that will have you feeling your future as real - so that it actually happens.

You can even try it out for seven days for free here

Olly

---

### Email 9
**Action Name:** Brief for Broadcast
**Subject:** Heads up

Hey {{contact.first_name}},

Just a heads up about what's next.

So we've completed the email series where we've been through the basics of what you need to do in order to create what you want.

And I've told you about the solution which is 'The Creation Formula'.

And just so we're both clear, here's what's going to happen now.

You're now going to be added to my daily (well almost daily😉) newsletter.

A few times a week I'll be sending you emails all designed to help you really and truly create your life consciously.

In these emails, there'll be links to paid offerings that I have.

If you're not in a position financially to join right now and still want to receive the emails - awesome.

Just take them with a pinch of salt and if your circumstances change obviously come jump in.

If you also need a bit more time to get to know me and what I do, that's all good too.

Either way, the content is going to resonate with you if you're looking for deeper transformation.

Not click baity over-the-top promise type stuff.

If that's you, it's my absolute pleasure to have you on board and I'll see you in the next email 😎

Olly

P.S If this isn't for you, please unsubscribe - no hard feelings.

---

## 8. Email Player Secrets (Ben Settle)

> Source: "The Email Player's Playbook" by Ben Settle (Copyright 2010-2016, www.BenSettle.com), extracted from screenshots Olly provided 2026-07-03. **Not gospel** — a toolbox to make hooks, subject lines and content ideas sharper. Always adapt through Heart Creator's brand voice; never copy Ben Settle's raw tone or crude language. **This section applies by default to every email drafted, not only when asked** — confirmed as standing instruction 2026-07-03.

### 8.1 The Core Philosophy

**"Infotainment," not hard teaching.** An email should be about 90% entertainment, 10% information. Soft teaching (tell them WHAT to do and why, not HOW) beats hard teaching (a full how-to) almost every time — hard teaching satisfies people so they don't buy; soft teaching gets them curious enough to want the full answer.

- **Don't hard teach.** Give a real insight, but leave the "how" for the product/offer. Analogy: "a hotdog that nourishes you like broccoli" — looks fun, still nourishes.
- **Bait the hook, don't feed the whole fish.** Give enough to get their interest, not the whole meal.
- **Write like you talk.** Casual, personality-driven, imperfect. "Un-okay" people are more persuasive than polished ones. This already matches Olly's brand voice rule of sounding human, not corporate.
- **Boredom is the real enemy**, not being disliked. Mix and match formats so no single type gets stale (Ben's Star Trek Borg analogy — don't overuse even your best trick).

Heart Creator's brand voice already bans hard-sell hype and corporate tone, so infotainment fits naturally. The adaptation is to keep every technique inside British English, no em-dashes, no crude language, and soft/conversational CTAs — Ben's own style is much more brash and "always be closing" than Olly's; borrow the mechanics, not the mouth.

### 8.2 Email Content Types (rotate for variety)

These map onto our existing Type of Email options (Belief-Changing, Personal Story, Personal Mission, Case Study, Engagement, Personal Update) — use these angles to vary the *within-type* approach so the list never gets bored of the format:

| Type | What it is | Heart Creator angle |
|---|---|---|
| **Story** | A real event, twisted into a reason to buy/act. Doesn't have to be dramatic — a flat tire, a haircut, dropping the kids off. "Nothing bad ever happens to an email marketer — it's all material." | Mine smaller everyday moments too, not just the two big stories (chronic illness, $13k month) |
| **Q&A** | Answer a real (or plausible) question from a subscriber/prospect. Builds dialogue, never hard-teaches the full answer. | Answer a real objection from `prospect_intel.md` in Q&A form |
| **Checklist** | "X ways to..." or "X mistakes people make with...". Easy to write when low on energy, still valuable. | "5 things keeping you stuck in your head instead of your heart" etc. |
| **Inspirational** | Challenge the reader to act, be their real self, stop making excuses. Inspiration sells without looking like a pitch. | Fits Personal Mission emails well |
| **Controversial** | Challenge a popular belief in the niche and give your real opinion. Gets attention; people who disagree still stick around. | E.g. challenge a popular manifestation dogma (visualisation alone, "just raise your vibration") — always land it back on the heart mechanism |
| **Challenge existing dogma** | Similar to controversial but aimed at "everyone does X, here's why that's wrong." | "Why most manifestation content skips the one thing that actually works" |
| **Bizarre/weird** | Off-the-wall angle that stands out purely by being unusual. Use sparingly — it's a spice, not a staple. | Use rarely; must still tie back to the argument, not just be weird for its own sake |
| **Current events** | Comment on something happening now (news, a holiday, a season) and tie it to the argument. | Seasonal tie-ins (New Year "predictions," a holiday) work well |
| **Charitable** | Tie a give-back moment into an email — genuinely good for goodwill and credibility. | Occasional, not a format to overuse |
| **Survey** | Ask the list a direct question ("reply and tell me...") — generates real language for future emails and shows what people actually want. | Good low-effort email when ideas are dry; also feeds `prospect_intel.md` |
| **"What it's not"** | List out what something ISN'T before revealing what it is — pure curiosity engine. | "It's not more visualising. It's not another meditation app. It's not..." |

**Never do:** Engagement-type emails don't map to this list — Engagement content doesn't adapt to email format.

### 8.3 The 13 Subject Line Techniques

Adapt every example — never copy Ben's wording or crude examples directly. Keep British English, no em-dashes, no clickbait beyond what actually pays off in the body.

1. **Shock effect** — a subject line that makes them go "whoa." Must be paid off immediately in the body copy, every time, no exceptions. Use sparingly. *Heart Creator angle: keep tasteful, no crude language, but a jarring reframe works.*
2. **Curiosity** — the single most powerful lever. People will pay just to satisfy curiosity. "My uncensored opinion on X," "The [X] I didn't expect," a glimpse into something personal.
3. **Straight benefit** — no cleverness, just the plain benefit. "How to feel your future as real," "Writer's block cured" style directness.
4. **Bizarre** — off-the-wall, tabloid-style oddity that still ties into the body. Use rarely, it's a spice not a staple.
5. **Play on popular quotes/phrases** — twist a known saying. Use phrases our audience would know (self-help/manifestation-world sayings, common idioms).
6. **Contrast** — put two words/ideas together that don't normally belong. "How to nab more results by doing less" style contradiction that makes the brain stop.
7. **Play on book/movie titles** — borrow a title people already recognise and twist a word. Use titles Rachel would know (self-help, spiritual, mainstream pop culture) rather than internet-marketing-world references.
8. **TV/movie characters** — reference a broadly known character. Must be very well known or it falls flat.
9. **Challenge existing dogma** — say the opposite of what "everyone knows." Must be genuinely defensible, not contrarian for its own sake.
10. **Numbers** — "5 ways," "7 signs," "3 things." People click on numbered promises almost reflexively.
11. **Authority and proof** — attach a credible name/source. For us: HeartMath Institute, real client names (with permission), genuine stats already in `model-for-health.md`.
12. **Seasonal** — tie to a real calendar moment (New Year, a season, a holiday). Gives a natural excuse to write and a natural reason for the reader to open.
13. **Mix and match** — combine two or more of the above in one subject line. The more that's mixed in, the more it stands out.

**Always pay off the subject line honestly in the body.** Never use shock/bizarre/curiosity that isn't actually addressed — that breaks trust fast.

### 8.4 Practical Mechanics

- **Length:** 200–300 words ideal, around 250 as the sweet spot — see Section 4.
- **Full URL vs hyperlinked text:** a plain full URL can outperform "click here" with older/less web-native audiences because it visually stands out. **This conflicts with our standing rule** (Section 5) that CTAs must always be inline hyperlinked text, never a plain URL. Our rule stays as-is — Olly confirmed this format previously — noted here only as a known alternative if we ever want to test it.
- **Variety over repetition** — never send the same content type or subject line technique twice in a row.
- **Idea sourcing — "everything is an email."** Anything that happens in daily life is a potential story or angle: a delivery running late, a mundane errand, a conversation. Nothing wasted ever happens to someone who writes regularly — it's all material once twisted toward the argument.
- **Frequency:** Ben mails daily and argues frequency builds a "must-read" reputation. Our cadence stays as-is per existing rules — this is a mechanic to know, not an instruction to increase send frequency without Olly's say-so.

### 8.5 What NOT to Import From This Source

- **No crude/raunchy language** — Ben's own examples get explicit at times. None of that belongs in Heart Creator's voice.
- **No "always be closing" aggression** — Ben's system leans hard-sell/urgency in places. Heart Creator's CTA tone rule (soft, conversational, never pushy, never "click here now") overrides this completely.
- **No unverified claims or fabricated authority** — any "proof" or "authority" subject line must use real Heart Creator facts (HeartMath research, real client names with permission) — never invent credibility.
- **No name-calling or mocking competitors** — Heart Creator's rule stands: never be dismissive of tools/teachers the audience has already tried — they worked partially, the point is what's missing, not that they or their teachers are wrong/stupid.

---

## 9. Proven Phrases — Use When They Fit Naturally

These come from real prospects or top-performing content. They outperform paraphrases.

**Bonus email Olly rewrote himself (2026-11-13, "Plan request: bonus training"): use as the model for bonus/welcome emails.** What he changed: the ➡️ lines name what the training explains in the reader's own outcome (settle down, marry, have children), not the method; one line on what it does for them ("make it really clear about what's been going wrong and how you can begin to change things, quickly"); then the link.
> I know I've been putting together your personal plan of action… It's my free training: How To Attract Your Person, Scientifically. In it I show you:
> ➡️ why more inner work hasn't helped you find someone to settle down with
> ➡️ why changing your emotional state is the key to finding someone you can marry and have children with
> This training will make it really clear about what's been going wrong and how you can begin to change things, quickly. You can watch it ===> here

- "I just want to enjoy life again and not endure it" — Elizabeth
- "I know the old happy me is still inside me somewhere" — Elizabeth
- "I cannot make it work for me" — Isabell
- "A chicken and an egg relentless loop"
- "Constantly being knocked back"
- "Even when you're resting"
- "I don't know how to get my life back again"
- "Something called Heart Coherence" — always use this framing when introducing it
- "I went all in"
- "Another week. And nothing's changed."
- "Not an information problem. An implementation problem."
- "Transformation and creation are not a head game. They are an experience game."
- "You have to feel it before it happens."
- "The programme can be rewritten."

---

## 10. What Never to Write

- Never fabricate client results or testimonials — only use real proof from Isabell and Anas (and any future clients)
- Never use banned words from `CLAUDE.md`: game changer, deep dive, synergy, leverage, hustle, grind, unlock, skyrocket, supercharge
- Never sound like a press release or marketing email
- Never open with "I'm excited to share" or "I'm thrilled to announce"
- Never make cure claims or imply medication should be stopped
- Never be dismissive of techniques the audience has tried — they worked partially. The problem is the missing foundation.
- Never run the same email type twice in a row
- Never overpromise — always pair hope with honest expectation management
- Never use a comma before 'and' or 'or'
- Never write "perfect partner" or "perfect relationship" as the outcome. Say life partner, or the applicants' own words: "someone you can marry, have children with and build a life with" (2026-11-13: the best applicants all say this; "perfect" is the old wording still sitting in the Feeling Finder emails)
- Never use em-dashes as clause separators
- Never use crude language, aggressive urgency, or dismiss named competitors/teachers (see Section 8.5)
- Never repeat the same subject line technique from Section 8.3 twice in a row across a batch — pick a different one each time even if a technique performed well last time
- Never assume a sequence Olly is dictating one email at a time is complete just because a pitch/closing-sounding email arrived — track the actual email numbers received and flag any gap in the numbering immediately (lesson from 2026-07-29: Email 4 was skipped and only caught by explicitly noting the 3→5 jump; Email 8 sounded like a natural close but Email 9 followed). Explicitly confirm total count/completion with Olly before treating a sequence as final.
- Never treat a missing destination URL in dictated email copy (e.g. "===> here" or "try it out ... here" with no link) as an error to flag or fix — Olly's source copy (GHL) has the real links; only ask if genuinely unsure whether a link was meant to be included at all, don't assume it's broken.
- Never update mechanism/offer naming (e.g. "Heart Coherence," "Heart Creator Program") in this file in isolation — when Olly renames something, check `CLAUDE.md`'s "Always Read Before Executing Any Task" list and update every file on it that references the old name in the same pass, not just this one.

---

## 11. GHL Technical Notes

- **Merge tag for first name:** `{{contact.first_name}}`
- **Unsubscribe link:** `{{contact.unsubscribe_link}}` — include in email body (GHL suppresses on test sends but shows on real sends)
- Build emails in the GHL Code Editor for full formatting control
- Always use `{{contact.*}}` tags in emails — not `{{inboundWebhookRequest.*}}`

---

## 12. Belief Shift Email Technique

Use this structure for "Belief shift" type emails.

```
HOOK - THE BELIEF
State the belief directly in Rachel's own words, in quotation marks.
Name a specific technique she's tried - visualise, meditate, affirm - not "do the work" generically.
Good: "I just need to visualise better and be more consistent."
Note: Rachel may not be able to visualise at all - lead with effort and willpower, not visualisation.

IDENTIFIER
Acknowledge you hear this a lot. Name the context in 1-2 lines so she feels seen before the reframe.

VALIDATE
Meet her inside it. "If you've spent years trying things that haven't lasted, of course you'd feel that way."
Never make her feel foolish for holding the belief.

REFRAME - use questions, not declarations
"But what if..." questions introduce the reframe so she arrives at it herself.
Good: "But what if it's nothing to do with the technique? What if it's the STATE you're doing it in?"
Never state the reframe as a flat declaration.

The reframe itself should land as one clean logical sentence, not a science lecture:
"Your subconscious mind only responds to feeling."
Not: "Your nervous system is in high beta and blocking access to your subconscious mind."

SURVIVAL MODE - soften it
"It's just because you're still mainly operating from a survival-based state." Never clinical or blaming.

HEART LANGUAGE - not "Heart Coherence" at this stage
Use "opening your heart" / "getting into your heart" - warm, felt, accessible.

CLOSE - plant the seed
A forward-looking line rather than a hard CTA in early belief-shift emails.
"Getting out of your head and into your heart is where this all starts."
```

**Reframe pattern - the learning loop:** name the loop she's already stuck in - "So you end up having to go and learn more, to still not be able to really feel it. This pattern can go on for years." Works when the belief is about being stuck despite effort and knowledge.

**Promised land - be specific, not generic:**
Approved: "Your imagination feels like a creative tool rather than something you have to force."
Rejected: "You'll finally be able to create the life you want."

## 13. Personal Story Arc

Use for "Personal story" type emails (chronic illness thread or $13k conscious creation thread, or smaller everyday moments per Section 8.2).

```
HOOK - proof-first, not vague
Approved: "In November and December 2018... My income grew by 364%."
Rejected: "Back in 2018... Something shifted."

SETUP - 2-4 lines, concrete specifics
Ground it in real circumstances: housing, finances, a recent event (travel, injury, job loss).
"I was back living with my parents at 28. I'd just returned from travelling Europe.
I'd taken a serious head injury in September that was affecting my ability to work."

SYMPTOMS / WHAT IT LOOKED LIKE
5-8 specific, recognisable experiences - exhaustion, brain fog, the inspired state that
always crashes, the gap between knowing and feeling it. Don't lead with the diagnosis label.

TURNING POINT
"What I realised was..." / "Things only changed when..."

THE MECHANISM
Introduce Heart Coherence naturally, not as a pitch. Always "something called Heart Coherence" on first mention.

THE RESULT
Specific and grounded, not vague wellness promises.

CLOSE
CTA, soft sign-off, or open loop - see Section 5.
```

---

## 14. Reference Files

- `memory/argument_sheet.md` — the strategic argument
- `memory/avatar-rachel.md` / `memory/prospect_avatars.md` — audience avatars
- `memory/prospect_intel.md` — real prospect language and performance data
- `CLAUDE.md` — brand voice, banned words, tone profile

---

## Changelog

**2026-11-12 — Unsubscribers on Pitch + measuring a pitch**
Olly spotted an unsubscriber on Pitch. Lesson: lists never checked DND and the unsubscribe click re-adds `engaged recently`. Added: Process steps 5–7 (count without DND, verify live records, `unsubscribed` + DND off = restored, ask first), two Never (lists) rules (unsubscribers in smart lists; don't credit emails for applications), and a 'Measuring a pitch' rule. Olly's corrections behind them: the restored applicant ("we turned his back on"), applications come from the results page, and the results page only reaches new leads. Nothing overridden.

**2026-07-29 — Nurture sequence replaced with v4; two process lessons added**
Section 7 fully replaced with the v4 sequence (10 emails, 0-9, no gaps) — primary mechanism language moved from "closed-off heart"/Heart Coherence to "survival mode → creative mode," product renamed Heart Creator Program → The Creation Formula, new Email 9 transitions contacts to the broadcast list, Email 0 adds a reply-YES deliverability mechanic. Avatar & Rationale section rewritten to match. Full detail in `project_email_sequence_v4_rewrite` memory.

Two process lessons added to Section 10 (What Never to Write) from how this session actually went:
1. **Sequence-completeness tracking:** Olly sent this sequence one email at a time across the session; Email 4 was skipped and only caught because the email numbers were tracked explicitly and the 3→5 jump was flagged rather than assumed intentional. Added a standing rule to always track received numbers and flag gaps immediately, and to confirm total count/completion explicitly rather than assuming a sequence is done when a pitch-sounding email arrives (Email 8 read like a natural close; Email 9 followed).
2. **Missing links aren't errors:** Email 0 and Email 8 were dictated with no URL behind their link text ("===> here"). Olly confirmed these are populated in his GHL system and don't need fixing or flagging as broken — added a rule against treating this pattern as an error by default.

Also added a rule to always check `CLAUDE.md`'s required-reading list for other files referencing an old mechanism/offer name whenever one changes, rather than updating this file in isolation — this session required syncing `argument_sheet.md`, `CLAUDE.md`, `skills_instagram-reels.md`, `skills_instagram-stories.md`, `avatar-rachel.md`, `brand-voice.md` and `funnel-overview.md` in the same pass, which should be the default expectation for any future rename, not a one-off cleanup.

No prior rules removed — the "closed-off heart" framing from the 2026-07-07 entry below is superseded by the above, not deleted (kept in that entry's history for context).

**2026-07-07 — Nurture sequence replaced with v3 (07/07/2026)**
Section 7 replaced with the new live sequence from `email-sequences/Email Nurture Sequence - v3_.md` — now 8 emails + delivery (was 9), core reframe changed from "state problem" to "closed-off heart" problem, CTA link updated to `/heartcreator/about`, and Email 8 now references the 28-day Heart Activation Program introductory offer. `skills_content-strategy.md`'s Email Nurture Series content-angle table updated to match — use this version for Instagram Reels, Stories and email broadcast content ideas going forward.

**2026-07-03 — Self-review: maintenance rule and subject-line repetition rule added**
Reviewed the reasoning behind merging three files into one (the core structural decision of this session) and converted it into an explicit maintenance rule at the top of the file so it survives future editing sessions rather than living only in this changelog. Also added a rule against repeating the same Section 8.3 subject line technique twice in a row, generalising the variety principle that was already implicit in Sections 8.2 and 8.4 into an explicit Never-list entry.

**2026-07-03 — Merged into single Email Creation skill file (v3.0)**
Merged `skills_email-marketing.md`, `skills_email-player-secrets.md` and `memory/meditation-nurture-sequence-LIVE.md` into this one file at Olly's request, so all three sources are guaranteed to be read together for any email task rather than relying on cross-references between separate files. Old three files retired — this file is now the single source for email creation.

**2026-07-03 — Standalone-ified after YouTube retirement (v2.2, from skills_email-marketing.md)**
- Heart Creator Program ($2,500 1-2-1, `coaching-application` link) fully retired — replaced throughout with the Heart Creator Community on Skool as the single end goal and CTA
- Broadcast campaigns rewritten to remove the YouTube Community Post repurposing workflow — broadcast emails are now written fresh for email, not synced from another channel
- Belief Shift Email Technique and Personal Story Arc folded in from the retired YouTube skills

**2026-07-03 — Email Player Secrets created**
Extracted from ~40 pages of screenshots of "The Email Player's Playbook" by Ben Settle. Confirmed as a standing default for all email subject lines, preview text and content ideas — not just applied when asked.

**2026-11-04 — Pitch days + resends.** Added who-gets-what on pitch days, the 14-day wait before the first pitch, and the 90-day resend rule (Olly). Why: pitch routing was only in NEXT.md and Olly had to ask how long to wait before pitching.

**2026-11-04 (late) — List tiers + names.** Lessons: Olly renamed the smart lists ("use the new names") -> names table + Never rule (overrides Warm/Cold/Engaged wording above). "You've missed a lot of what you've done before" -> Process step 1 (read the build + check live tags first) after I proposed a new tag + timer that already existed. Date filters can't do "last N days" -> recency tags. "Give me the AI prompt ... this is how we build these" -> prompt first. "Step by step" -> one action per message for list edits too. Leftover OR box nearly matched everyone -> delete whole boxes. Weekly email = rotating evergreen set, not one repeated email.

<!-- 2026-11-05 skill review: added the Weekly email (dormant) workflow record, the "templates with text first" rule (the AI builder leaves bodies empty) and From name/email on every step, plus what Olly kept vs cut in his review (cut metaphors/scenarios, removed all links, belief must be built not skipped, write from his Reel transcripts, new founder story only). -->

<!-- 2026-11-07 skill review: added "Scheduling the daily email" (GHL timezone was Europe/London -> now Africa/Harare, never Cairo; tools/ghl-email-schedule.mjs; answer last sent + next scheduled in Cape Town time first). Why: Olly's picked dates didn't match the campaign page and my first answer explained instead of giving the times he asked for ("that's what I want to check"). -->

**2026-11-09 — Send-time test (US audience).** From 9 Nov the Hub's Email calendar alternates 10am New York (17:00 Cape Town now) and 3pm New York (22:00, the old slot). Compare GHL open rates after 4–5 sends each; then use the winner for every daily email.

<!-- 2026-11-10 skill review: Olly asked which daily emails performed best and said the pattern was clear. Subject lines rule rewritten
from "5-9 words" (overridden by his 2026-10-26 short-lowercase style) to the real open-rate pattern, with the winners as examples;
Database "Preview" field corrected to empty (overridden 2026-11-03); added how to pull opens/clicks (tools/ghl-email-stats.mjs).
Why: subjects should follow what his list actually opens, and the old examples contradicted his current style. -->

<!-- 2026-11-15 skill review (session 2026-11-13): Never list + "perfect partner/relationship" (life-partner positioning); §9 adds Olly's own rewrite of the plan request bonus email as the model, with why it works. The Catrin avatar pointer + outcome line were already updated that day. -->

<!-- 2026-11-18 skill review: added how to verify the weekly workflow (first 2 Sundays sent; 16 of 68 re-engaged), how to check a pitch email's tracked link, and that dateAdded is not the application date (Olly corrected an applicant's source). -->

<!-- 2026-12-01 skill review: learnt Olly's real voice from all 33 November sent emails (top section; old style rules 'didn't really sound like me'). Subject rules rewritten from real open rates (old 'one to four words' + 'how-to loses' overridden: personal-text subjects win, how-to = dependable, best for pitch). Length 150-300 -> 180-350; his emoji set; ' - ' pause allowed in emails only (Olly: 'write them the way that I do'). Process: Step 6 judging results (same list size, no pitch-day dailies, replies only for reply emails, Hub types); Feeling Finder best-applicant emotions (hopelessness/loneliness -> belonging; doubt isn't an emotion). Lists: pitch-day smart list fixed (quiet-subscriber box removed, engaged rule added, blank-score box) + two Never rules (number filters skip blanks; don't make Olly choose list design). Why: emails must sound like him and the lists must add up. -->

<!-- 2026-12-08 skill review: Olly's edits this session -> rules. (1) "more efficient than last week" -> the WEEKLY EMAIL PROCESS at the top of section 3 (generator My week -> whole week to the Hub -> select days to GHL -> Claude makes GHL drafts via API + test -> Olly picks list + time -> Claude checks + marks scheduled). (2) "same emails every week" -> variety rule (angles, wildcards, rotating pitch shape). (3) personal story request -> My stories box, real moments only. (4) "Are you sure there's no way you can schedule" -> I'd answered from memory; GHL campaign API facts + Never rule (check the docs). (5) Smart lists not reachable by the API -> tags for Daily email, score tag needed for the Pitch lists; drafts-only this week at Olly's choice. (6) "it comes from olly@ollyhenson.com" -> sender fixed in every API step. -->

<!-- 2026-12-11 skill review (pitch emails review): stats pulled (5 pitches = 7 clicks, 1 application; results email = 5). Olly chose a personal pitch from Feeling Finder fields -> Pitch list + Personal pitch rules added (merge fields, shape, subject). His corrections -> Never rules: no warm person gets nothing on pitch day (he rejected 'skip pitch day'), no extra campaigns for an untested idea (he cut the general-pitch third email as too complicated), split on the field the email uses, not the tag. Pitch-day definition updated with the FF filter + 4th Daily email (pitch day) box (to build with Olly before 17 Dec). -->
