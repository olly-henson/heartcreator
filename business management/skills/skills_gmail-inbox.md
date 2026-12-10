# Skill: Gmail Inbox Management

## Purpose

Keep Olly's Gmail inbox down to what he actually needs to see. This covers three operations:
1. **Sorting**: moving everything else into the right label and out of the inbox
2. **Filtering**: routing future emails automatically (only when Olly asks for a filter)
3. **Bulk deleting**: removing junk from labels

Last full sort: 2026-12-10 (inbox 41 → 15). Before that 2026-12-09 (several hundred → ~33).

---

## Labels in use

| Label | Gmail ID | What goes here |
|---|---|---|
| Clients | Label_1 | Skool DMs and client messages |
| Business | Label_2 | Service notices: Stripe, Cloudflare, Meta account notices, Calendly, Google accounts/Cloud, Kourse, HostGator, Atlassian, Instagram security |
| Newsletters | Label_3 | Marketing and creator emails: David Boland, other people's Skool groups, Runway, vidIQ, Zapier, HeartMath, Howler promos |
| Client Program | Label_4 | Client progress reports and check-in emails |
| Expenses | Label_5 | Receipts and invoices: Meta ad receipts, Cloudflare, Canva, Stripe tax invoices, Anthropic receipts, payment failures (created 2026-12-09; filters 8 + 8b file new ones automatically) |
| Applications | Label_6083342795714502079 | Old application notifications (new ones stay in the inbox, see Rules) |
| Community | Label_4891073848573469279 | Emails from Olly's OWN Skool groups (Heart Attractor, Attraction Formula) |
| Hub Reminders | Label_6 | UNUSED. Made 2026-12-10 for read Hub reminder emails, then Olly switched those emails off the same day. Empty; offered to delete it (no answer yet). |
| Regulate for Relief Progress | Label_6091067909769489717 | "X has started The Regulate Meditation/Program" notifications |

---

## Rules and Constraints

- **Use the Gmail connector (`mcp__claude_ai_Gmail__*`); it works without the Chrome extension.** Don't ask Olly to reconnect Chrome for inbox work. Why: 2026-12-09 he asked "do you need me to add [the Chrome extension]?" and the connector did the whole job.
- **Hub reminder EMAILS were switched off on 2026-12-10** (Olly: "I see them in the hub anyway, and I have that app on my phone"). `EMAIL_REMINDERS = false` in `hub-site/functions/api/track/reminders.js`; push notifications + the Hub banner still work. All old "🔔 Reminder:" emails were trashed. If one ever shows up again, the flag was turned back on: ask before trashing.
- **What stays in the inbox:**
  - Anything starred (Olly stars things he wants to find). Add `-is:starred` to every bulk query.
  - Real people's conversations (applicants replying, refunds, support threads with a person).
  - NEW applications. Olly: "from now on, obviously, the applications still come into the inbox, but current applications that are in there, just filter them into a folder for now."
- **"Filter them into a folder" means label + archive the ones there now, NOT a Gmail filter.** Only create a filter when Olly says the word filter AND says future emails should skip the inbox.
- **When Olly wants to find an important email, star it** and give him the exact subject line. Why: "I need to star it, S-T-A-R, so I can see where it is in the inbox".
- **Before acting on an account email (Meta, Google, Stripe), check WHICH account it is about** (name + ID in the email vs the current business account) and say so first. Why: the 2026-12-09 Meta "Ads will pause" email was for the old "Olly Rees" ad account, not Heart Creator; Olly spotted it ("this is probably from the other ad account").
- **Self-sent emails (from me to me: broadcast tests, GHL test sends, links he mailed himself) → archive, no label.** They stay searchable with `from:me to:me`. Exception: Regulate start notifications get their label.
- **Login / verification codes → trash** (Skool, Daily Practice, Microsoft reset codes). They are useless after 30 minutes.
- Receipt vs notice: anything with an amount paid or due = Expenses; anything about an account or service with no amount = Business.
- Trash with `trash_thread`, not by adding a TRASH label.

- **When Olly asks to "go through" the inbox and deal with everything (2026-12-10), starred items are included:** past Calendly bookings → Business, old starred applications → Applications, promos → Newsletters, self-sent notes → archive. Archiving keeps the star, so they still show under Starred. Still keep: ticket/booking confirmations for upcoming events, refunds and applicant conversations.
- **"The inbox" means everything in `in:inbox`, starred included.** Count and report the full number. Why: 2026-12-10 I said the inbox was "nearly clear" because my query left out starred + reminders; Olly: "I've still got 41 emails in my inbox that need filtering".
- **Social notifications (TikTok, Facebook, Skool digests): noise → trash or archive with a filter; anything about the account itself stays in the inbox.** Olly 2026-12-10: follower notifications "to the trash… skip the inbox unless it's something really important about TikTok". Important = security/login alerts, ad account, billing. Split by sender address, never filter a whole domain.
- **Filters match on the SUBJECT, not body words, when a sender mixes receipts and notices.** Body words ("payment", "billed") caught Meta "verify your business location" and Cloudflare/Stripe pricing notices. Always run the filter's search through the connector first and check every match before saving.
- **The Gmail connector hides some senders' content (Anthropic):** summaries and `get_thread` come back empty. `THREAD_VIEW_IDS_ONLY` with subject words still works, so narrow down with searches (e.g. `from:anthropic.com subject:receipt`). Say what couldn't be read rather than guessing.

### Never
- Never move a starred thread in a routine sort Olly didn't ask for. Only when he asks to go through / deal with the whole inbox (see Rules).
- Never report the inbox as "clear" from a query that leaves anything out (`-is:starred`, `-subject:`). Give the real `in:inbox` count.
- Never click "Create filter" a second time because the panel is still showing: the first click usually worked. Check Settings → Filters first (2026-12-10 the second click opened an email instead).
- Never create a Gmail filter that sends new applications past the inbox. Filter 3 below is overridden.
- Never send Olly to a styled page alone when he asks to "see" an email: make the page AND tell him where the real email is (subject line, starred).

---

## Process: a full inbox sort (Gmail connector)

1. `search_threads(query: "in:inbox", view: THREAD_VIEW_SUMMARY, pageSize: 50)` to see EVERYTHING there (starred included), grouped by sender.
2. For each group, collect IDs with `THREAD_VIEW_IDS_ONLY` and an `OR`ed `from:` query (e.g. `from:runwayml.com OR from:loom.com`).
3. `label_thread(labelIds:[<label>])` for every ID, then `unlabel_thread(labelIds:["INBOX"])`. Run each batch of ~40 calls in parallel.
4. Order that worked: Expenses → codes to trash → Applications → Community → Newsletters → Business → self-sent → whatever is left.
5. Finish with `in:inbox` and report: the before → after count, a table of counts per label, and what's left grouped by why it stays (conversation waiting on a reply, upcoming ticket, money issue). End with at most one question.

### Example: a good end-of-sort report (2026-12-09)
| Label | Count | What |
|---|---|---|
| Applications | 101 | old applications (new ones still arrive in the inbox, no filter) |
| Newsletters | ~133 | David Boland, other Skool groups, Runway… |
| Expenses | 14 | Meta receipts, Cloudflare/Canva/Stripe invoices |

…then "Left in the inbox: Hub reminders, starred, real conversations" and one closing question about the 11 starred applications.

### Example: a good "go through everything" report (2026-12-10, inbox 41 → 15)
| What | Count | Where |
|---|---|---|
| Old starred applications | 11 | Applications |
| Past Calendly bookings | 6 | Business |
| Old Skool support threads | 2 | Business |
| Promo emails | 2 | Newsletters |

…then "Still in your inbox" in groups: reminders, the upcoming concert ticket, the Meta notice (with which account it's about), the refund threads, applicant conversations waiting on them. Starred items keep their star.

---

## Part 1: Clearing the inbox (older Chrome methods, fallback only)

### Bulk archive via Chrome MCP

This archives everything in one action. Use when the inbox has more than a handful of threads.

1. Navigate to Gmail inbox: `mcp__Claude_in_Chrome__navigate` → `https://mail.google.com`
2. Take a screenshot to confirm inbox is open and how many threads there are
3. Run this JavaScript to select all and archive:

```javascript
// Step 1: Click the select-all checkbox
document.querySelector('div[gh="tm"] .T-Jo').click();

// Step 2: Click "Select all X conversations in Inbox" link (appears after step 1)
// Wait ~500ms then click the link that appears
document.querySelector('.ya .ya').click();

// Step 3: Click the Archive button
// Gmail blocks synthetic JS clicks on the archive button — use computer tool instead
```

4. After the "Select all X conversations" link is clicked, take a screenshot to confirm the banner appears
5. Use `computer` tool (real mouse click) to click the Archive button — **do not use JS `.click()` on it, Gmail blocks synthetic events**
6. A confirmation dialog may appear — use `computer` tool to click OK
7. Take a final screenshot to confirm "No new emails!" is showing

**Note:** The archive button selector is `div[act="7"]` but click it with the computer tool, not JavaScript.

### Slower method: archive via Gmail MCP (one thread at a time)

Use only for small inboxes or targeted cleanup.

```
mcp__7d957388-e67d-4624-a384-026aa05d562a__unlabel_thread(
  threadId: "<thread_id>",
  labelIds: ["INBOX"]
)
```

Pagination pattern:
```
search_threads(query: "in:inbox", pageSize: 50)
→ archive each thread ID
→ use nextPageToken to fetch next page
→ repeat until no nextPageToken returned
```

If a thread fails with "Stream closed", retry immediately — it usually succeeds on the second attempt.

---

## Part 2 — Gmail filters (all live as of 2026-06-30)

These filters auto-route incoming emails and skip the inbox. They were created via Chrome MCP (Settings → Filters and Blocked Addresses → Create a new filter). The Gmail MCP does not support filter creation.

### Filter creation steps (Chrome MCP)

0. **Check the search first with the Gmail connector** (`search_threads` with the exact from/subject query) and read every match. Only real targets may match.
1. **Fastest:** navigate to `https://mail.google.com/mail/u/0/#create-filter/from=<url-encoded>&subject=<url-encoded>` (e.g. `from=anthropic.com&subject=receipt+OR+invoice`). The form opens pre-filled. If it shows search results instead, click the search icon, then "Advanced search options" (it opens with the fields filled). Fallback: `#settings/filters` → "Create a new filter" (in a short window it sits below the filter list; use `find`).
2. (old route) Scroll to the bottom and click "Create a new filter"
3. Fill in the From and/or Subject fields
4. Click "Create filter" (not Search)
5. On the action panel: check the relevant actions, select label if needed, check "Also apply filter to X matching conversations"
6. Click "Create filter"

**Key gotcha:** After setting actions, scroll down to check "Also apply filter to matching conversations" before clicking Create filter — it's easy to miss.

**Another gotcha:** Gmail blocks JavaScript `.click()` on certain buttons. If a click does nothing, switch to the `computer` tool and click at screen coordinates instead.

**Verify after saving:** run the filter's search again with the connector (labels added / gone from the inbox / in trash). "Delete it" filters empty the search, which is the proof they ran.

### The filters (1-10)

#### 1. Newsletters
**From:** `info@email.manychat.com OR info@heartmath.org OR hi@garethlamb.com OR news@send.zapier.com OR Mail@email.banahwinn.com OR recommendations@inspire.pinterest.com OR recommendations@discover.pinterest.com`
**Action:** Apply label: Newsletters, Skip inbox

#### 2. Clients (Skool DMs)
**From:** `noreply@skool.com`
**Subject contains:** `sent you a message`
**Action:** Apply label: Clients, Skip inbox

#### 3. Applications (OVERRIDDEN 2026-12-09)
~~**Subject contains:** `New Application OR Application received` → Apply label: Applications, Skip inbox~~
Olly wants new applications in the inbox. If this filter still exists and catches "New Heart Attractor Application", ask Olly before deleting it; never recreate it.

#### 4. Client Program
**Subject contains:** `progress report OR monthly report`
**Action:** Apply label: Client Program, Skip inbox

#### 5. Business
**From:** `no-reply@canva.com OR no-reply@revolut.com OR workspace-noreply@google.com OR alerts@mail.zapier.com OR payments-noreply@google.com`
**Action:** Apply label: Business, Skip inbox

#### 6. Archive — Facebook notifications
**From:** `friendupdates@facebookmail.com OR notification@facebookmail.com OR mentions@facebookmail.com OR security@facebookmail.com`
**Action:** Skip inbox, Mark as read

#### 7. Archive — Skool digests and events
**From:** `noreply@skool.com`
**Subject contains:** `event happening OR Weekly digest OR posted`
**Action:** Skip inbox, Mark as read

#### 8. Expenses (created 2026-12-10)
**From:** `noreply@business-updates.facebook.com OR noreply@notify.cloudflare.com OR notifications@stripe.com OR no-reply@account.canva.com`
**Subject contains:** `receipt OR invoice OR "Purchase confirmed"`
**Action:** Apply label: Expenses, Skip inbox (applied to the 21 existing matches)
Match on the SUBJECT, not body words: body words like "payment"/"billed" also caught Meta "verify your business location" and Cloudflare/Stripe pricing notices. New receipt senders → add them to this filter's From.

#### 8b. Anthropic receipts → Expenses (created 2026-12-10)
**From:** `anthropic.com` (receipts come from `invoice+statements@mail.anthropic.com`, "Your receipt from Anthropic, PBC #…")
**Subject contains:** `receipt OR invoice`
**Action:** Apply label: Expenses, Skip inbox (applied to the 8 existing; 2 also had Business, removed)
Note: the Gmail connector hides Anthropic email content (search with THREAD_VIEW_IDS_ONLY works; summaries come back empty).

#### 9. TikTok notifications → trash (created 2026-12-10)
**From:** `notification@service.tiktok.com` (new followers, likes, follower milestones, weekly analytics)
**Action:** Delete it (applied to the 29 existing). Olly: "useless tiktok notifications about followers to the trash".

#### 10. TikTok For Business promos (created 2026-12-10)
**From:** `no-reply@notifications.tiktok.com` (ad feature marketing)
**Action:** Apply label: Newsletters, Skip inbox

**TikTok emails with NO filter on purpose (still reach the inbox, "unless it's something really important"):** `noreply@account.tiktok.com` (security / new login alerts for @attractwitholly) and `no-reply@ads-service.tiktok.com` (ad account, billing, verification). Verification codes from these get trashed by hand.

**Note on filter 7:** `noreply@skool.com` sends both client DMs (kept by filter 2) and community noise (caught by filter 7). The split is by subject line.

---

## Part 3 — Bulk deleting junk from labels

Use this periodically to clear out accumulated junk in the Newsletters and Business labels.

### How to identify candidates

Search by label and review by sender:

```
search_threads(query: "label:Newsletters", pageSize: 50)
search_threads(query: "label:Business", pageSize: 50)
```

Look for:
- Nurture sequences from products Olly no longer uses (trial ended, unsubscribed)
- Repeated "payment failed" emails for resolved issues
- Old product newsletters (Zapier updates, ManyChat marketing)
- Purchase confirmations no longer needed

### What was deleted on 2026-06-30

The following categories were trashed. Use as a reference for what is safe to delete in future:

- **Canva "payment failed for Rees Family"** — recurring billing failures for a Canva Teams account (now cancelled). ~22 emails spanning April–June 2026.
- **Bana Hwinn Golden Ratio nurture sequence** — trial sign-up emails from March 2026. Trial ended, no longer relevant. ~11 emails.
- **ManyChat marketing emails** — "Inspiring stories", "Don't miss your moment" etc. Pure promotional content. ~6 emails.
- **Zapier product newsletters** — feature update emails (Dec 2025–Mar 2026). ~4 emails.
- **Revolut eSIM purchase confirmations** — purchase receipts no longer needed. ~4 emails.

### What to keep in Business label

- Google Workspace invoices (financial records)
- Google Workspace payment declined notices (until resolved)
- Google Workspace admin/security alerts (worth acting on)
- Revolut account change notifications

### How to trash threads

```
mcp__claude_ai_Gmail__trash_thread(threadId: "<thread_id>")
```

This moves to trash (recoverable for 30 days). Do not permanently delete — that is prohibited.

---

## Notes

- ManyChat Pro trial ended 2026-07-01
- Skool `noreply@skool.com` handles both DMs (labelled Clients) and digests (archived) — filters 2 and 7 handle the split
- After any sort, run `search_threads(query: "in:inbox")` and report the full count (inbox zero is not the goal; what's left should each have a reason to stay)
- Google Workspace storage was at 88% as of 2026-06-29 — worth monitoring

<!-- Changelog 2026-12-09 (inbox sort + Meta email): Olly asked to sort the inbox into folders and to file receipts under a new Expenses label. Lessons added: Gmail connector works without Chrome (moved Chrome methods to fallback); Hub reminders, starred threads, real conversations and NEW applications stay in the inbox; "filter into a folder" = label + archive, not a Gmail filter; star an email he wants to find; check which account an account email is about (old Olly Rees Meta account mix-up); self-sent tests archived unlabelled; codes trashed; full-sort process + report example; label table updated (Expenses, Community, Regulate). Overridden: filter 3 (applications skip inbox), the inbox-zero goal and the label_thread TRASH method. -->

<!-- Changelog 2026-12-10 (skill review: Expenses + TikTok + Anthropic filters, full inbox pass, Hub reminder emails off): Added rules: "the inbox" = all of in:inbox incl. starred, report the real count (I said "nearly clear" with 41 left); social noise trashed by filter, account/security emails stay; filters match subject not body words, test the search first; connector hides Anthropic content (use IDS_ONLY searches); "go through everything" includes starred. Process: step 1/5 use the full inbox and a before → after report; new 41 → 15 example. Filter steps: pre-filled #create-filter URL, Advanced search options fallback, verify after saving, don't double-click Create filter. Filters 8, 8b, 9, 10 documented. Removed (overridden): "never archive a Hub Reminder" and "Hub reminders stay in the inbox" (Olly switched reminder emails off), "never move starred in a bulk pass" narrowed to routine sorts. Hub Reminders label marked unused. -->
