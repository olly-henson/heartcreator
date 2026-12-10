# Training Pages — Skill

Standalone HTML pages used two ways: (1) Olly records Loom videos while scrolling/reading through them, and (2) some are repurposed as content for the Heart Creator Skool Community About Page. All live in `C:\Users\Olly\AI OS\heartattractor\training\` as single self-contained `.html` files (no build step, no external JS framework — open directly in a browser).

**Read this file in full before building or editing any training page.** It captures the exact CSS/JS patterns already proven across the existing trainings — don't reinvent them from scratch, and don't guess at colors/fonts/sizes that are already defined here.

---

## Existing Trainings (reference these directly, don't re-derive)

| File | Format | Content |
|------|--------|---------|
| `creation-model-training.html` | One-step-per-screen scroll | **The Creation Formula** (renamed from "The Model for Creation" 2026-07-24), 6 steps (Activate → Synchronise → Create → Feel → Attract → Experience) |
| `creation-model-overview.html` | Single static slide | All 6 Creation Formula steps in one row with connecting arrows — captions here must match the training page's body text verbatim (see Process Checklist) |
| `how-to-do-the-meditation.html` | One-step-per-screen scroll | The 7-step meditation walkthrough (Close Eyes → Give Thanks), includes a combined two-image "cycle" slide for steps 5/6 (Intention & Feel) — pre-pivot Creation Formula meditation, superseded for new leads by `how-to-do-the-heart-activation-meditation.html` but left in place, not deleted |
| `how-to-do-the-heart-activation-meditation.html` | One-step-per-screen scroll | **Built 2026-08-14 for the Heart Attractor pivot.** The new 5-step Heart Activation breath meditation (Heart Awareness → Inhale → Pause → Exhale → Settle), plus a 6th "Remember" step (ties the practice to Heart Coherence) and a personal "Hey! I'm Olly" intro slide. Companion to the rewritten `/meditation-access` funnel page — same 5 steps, same wording, kept in sync. Two-tier hero title sizing on the intro slide (see Gotchas) |
| `create-your-outcome.html` | One-step-per-screen scroll + "worksheet" (A4 paper) pattern | Create Your Outcome worksheet (renamed from "Choose Your Creation" 2026-08-06, pure rename — per-step wording still Choose → Symbolize → Conditions → Feel): Choose → Symbolize → Conditions → Feel, plus 5 worked examples, each showing a progressively-filled-in paper mockup |
| `how-to-maintain-the-belief.html` | One-step-per-screen scroll | Calling up your symbol in daily life situations (Working, Gym, Walking, Reading, Restaurant, Before Bed) |
| `program-vs-alone.html` | One-step-per-screen scroll | "Trying Alone" vs "Inside Heart Creator" tick/cross comparison, followed by the 6 Creation Formula step slides |
| `energetic-centres-explained.html` | One-step-per-screen scroll | The 8 energetic centres (Root → Beyond/quantum field bridge), same standard image+text layout, no special variant |
| `before-vs-after.html` | Fixed-size screenshot canvas (see new variant below) | Before/After Heart Creator comparison, for a Skool video thumbnail — went through several rounds (6 bullets/side → 2 → 1 combined sentence → single word per side) before landing on one huge word ("Struggling"/"Creating") per side over a photo, with absolute-px positioning |
| `identity-shift.html` | One-step-per-screen scroll + worksheet variant ("back of page" single identity-line layout) | Optional extra step, recommended for people feeling heavy internal resistance to their new reality — has them turn their existing Create Your Outcome worksheet over and add ONE line at the identity level that best links to their outcome ("I am someone who…"). Deliberately scaled back 2026-08-06 from an earlier full Fred-Dodson-4-stage build (Define/Characteristics/Visualize/Act As If/Reinforce) — Olly wants to start minimal, just the one identity line, nothing else, for now. 5 worked examples (Financial Abundance, New Relationship, Healing, Purposeful Career, Successful Business). See changelog for the fuller build this was cut down from, and the `pdfs/characteristics-ideas-list-source.md` companion doc, currently unused by this training but kept in case the fuller version comes back |
| `about-page-video.html` | **New format 2026-08-17: Full-Screen VSL / Talking-Head Slide** (see new variant below) | Skool About Page VSL script — webcam box (left) + image/badge/headline/body stack (right) on every slide. 7 slides: hero → Who This Is For → Who Am I? → The Real Problem (Internal Working Models) → The Attraction Formula (mechanism) → Getting To The Root Cause → What's Inside → Start Free Trial CTA. Built for/with real reference photos pasted directly in chat (not dropped in after the fact) — see the new variant's "live image embedding" note |
| `the-attraction-formula.html` | Full-Screen VSL / Talking-Head Slide (same format, second training) | Breaks down the four-step Attraction Formula mechanism in depth. 18 slides: hero → hook/anchor (4 slides) → the four relationship models (Secure, Anxious-Preoccupied, Dismissive-Avoidant, Fearful-Avoidant — each using the belief-breakdown 3-row structure with Self-Image/View Of Others/Relationship Dynamic labels) → actual-cause-vs-promised-land (3 slides) → mechanism intro + 4 steps → CTA. Built by copying the finalized CSS/JS straight from `about-page-video.html` (once a layout is proven, copy it verbatim into the next training in the same format rather than re-deriving) — the dev-only console verification loggers (gutter/safe-zone/overflow checks, see Variant section) were deliberately left out of this second file since they were a build-time debugging aid for working out the layout, not something a from-a-proven-template build needs |
| `start-here.html` | Full-Screen VSL / Talking-Head Slide (same format) | **Built 2026-08-19.** Skool Classroom orientation module. 6 slides: intro → "Hey, I'm Olly" founder story → "I Built The Attraction Formula" (proof) → "The Four R's" overview (4-row belief-breakdown, one line per R) → "How To Move Through This" → CTA into Regulate. Images folder: `start here images/` |
| `regulate.html` | Full-Screen VSL / Talking-Head Slide (same format) | **Built 2026-08-19.** Classroom module "1. Regulate." 6 slides: intro → "Not The Problem" (regulation is the access route to the real work, not the fix itself) → "Heart Coherence" (the tool) → "Why This Is Different" (answers Amy's manifestation-fatigue objection) → "How This Shows Up For You" → CTA into Rewrite. Images folder: `regulate images/` |
| `rewrite.html` | Full-Screen VSL / Talking-Head Slide (same format) | **Built 2026-08-19.** Classroom module "2. Rewrite." 6 slides: intro → "Internal Working Models" → "The Core Five" (all 5 core IWMs + secure counterparts in one compact 5-row belief-breakdown — see new `.belief-breakdown--compact` CSS variant below) → "Installing, Not Fighting" → "How This Shows Up For You" → CTA into Remember. Images folder: `rewrite images/` |
| `remember.html` | Full-Screen VSL / Talking-Head Slide (same format) | **Built 2026-08-19.** Classroom module "3. Remember." 6 slides: intro → "Not A Person, A Pattern" (imprinting qualities/dynamic, not a specific face — uses "partner" terminology per the branded-asset rule) → "What You're Imprinting" → "Why This Matters" → "How This Shows Up For You" → CTA into Relive. Images folder: `remember images/` |
| `relive.html` | Full-Screen VSL / Talking-Head Slide (same format) | **Built 2026-08-19.** Classroom module "4. Relive" — replaces the "Being updated... Ready on 20.08.2026" Skool placeholder. 6 slides: intro → "The Felt Experience" → "Why Feeling, Not Just Believing" → "From Chasing To Already Having" → "How This Shows Up For You" → closing CTA pointing to the Meditation module and Where To Get Support (both explicitly out of scope for this build). Images folder: `relive images/` |
| `choose-your-relationship.html` | One-step-per-screen scroll + worksheet (A4 paper) pattern, **purple Heart Attractor palette** | **Built 2026-10-05.** Relationship-only rebuild of `create-your-outcome.html` (that file left untouched as the pre-pivot original). 7 slides: intro (eyebrow "The Attraction Formula") → 1 Symbolize "Choose Your Symbol" ('R') → 2 Intention "What Is Your Intention?" → 3 Emotions "What Emotions Will You Feel?" → Example 1 / 2 / 3 (written for Analytical Amy). Fixed webcam placeholder top-right for screen recording. Preview artifact: https://claude.ai/artifact/LJDmdCqFEeVJXTGi7CX1At. See "Heart Attractor relationship worksheet" under the Worksheet variant for the approved copy |
| `how-to-attract-a-committed-relationship.html` | Text slides, purple, reverse-pyramid h1 | **2026-10-19, classroom lesson 1 (v6).** The problem only (state around love), with no solution slide. Includes the emotional scale image (`Emotional Scale.jpg`, 9:16, spiral headed HIGH-QUALITY / LOW-QUALITY PARTNERS, replaced the Map of Consciousness 2026-10-21) and a Wife photo frame. Crack slide is "Think About Your Friends & Family". What To Expect ticks (2026-10-21): "Big improvement in how you feel mentally, emotionally and physically." / "Higher-quality people coming into your world." / "Lower-quality people not even visible." Preview TdYeFxpWjyTd8tkXKfWgRU. Its full-size images make a base64 copy ~25MB (over the 16MB limit), so edit a copy of the live artifact's HTML instead (see Gotchas) |
| `find-your-emotional-resonance.html` | Worksheet, purple | **2026-10-19, lesson 2**, "How To Find The Emotional Resonance Of Your Perfect Relationship". Intentions have no I/me/my/we, and they circle ONE emotion. Emotion tags cut to exactly 11 on 2026-10-21 (Love, Joy, Gratitude, Appreciation, Compassion, Care, Kindness, Peace, Bliss, Awe, Wonder). Title lines set by hand with `data-lines` (the script shrinks the font to fit the 820px column). Examples 1-3 use `.step-inner--example`: title on top, worksheet centred below at `zoom:1.5`, top-aligned (not vertically centred). Preview 2mKk9Ps9a6rGEzGeGXhP5j |
| `the-attraction-formula-meditation-steps.html` | Image+text steps, purple | **2026-10-19, lesson 3; rebuilt 2026-10-21.** Three parts: 1 Slow Down ("Turn down the overthinking mind and regather your attention."), 2 Focus ("Recall and focus on your intentions. Get into them."), 3 Feel ("Feel your emotional state to make it real right now."). 7 steps: Close Your Eyes, Relax Your Body, Sense The Space Around You / Recall Your Symbol, Your Intentions / Feel Your Emotion, Give Thanks. Images in `how to do the attraction formula meditation images/` (1024x1024; new: `Sensing Space.jpg`, `Feeling The Emotion In Your Heart.png`). Preview JXWWHoTRJwk87fjau1mQsr |
| `how-to-anchor-your-state.html` | Image+text steps, purple | **2026-10-19, lesson 5.** 2 steps: Recall Your Symbol, then Feel Your Emotion ("Feel your intention and the emotion.", 2026-10-21). Images `anchoring your state images/Step 1.jpg`, `Step 2.jpg` (1024x1024). Preview Qh3j15gLyKaw6RLn4Coops |
| `how-to-use-emotional-resonance.html` | Text slides, purple (copy of training 1's format) | **2026-10-23, free lead-magnet video training "How To Attract A Genuine And Committed Long-Term Relationship Using Emotional Resonance"** (title changed late 2026-10-23; the filename kept the old wording). Ending reworked: the how-to steps were removed, Sunday "picture this" moment, See Love Through This Lens, Inside The Heart Attractor Program, The Attraction Formula (Find It / Embody It), Small Shifts Every Day, final slide "find out more in the description" (no button). Photo frames scale with `vh`; images in `how to use emotional resonance images/` keep Olly's own file names. for The Heart Attractor Program, recorded for YouTube. 21 slides: the problem (from training 1, plus "they're not flawless" and "They Just Felt A Connection"), What Is Emotional Resonance, the science line, Wife photo, Find Your Resonance 1-3 (Sunday, 11 emotion tags, Peace picked), How To Use It (Slow Down / Focus / Feel), Bring It Back All Day, What To Expect, Doubt Is Normal, The Hard Part, Book A Free Call (CTA link `#ctaLink` still `#`). Reuses `how to attract a committed relationship images/`. Long title uses `data-lines` (hand-set pyramid lines, font shrunk to fit) inside `buildTitlePyramid()`. Preview Q4A6r8xPK7sGso3pfZ2UWS (base64 copy, images shrunk to 720-768px) |
| `how-to-control-your-mental-attention.html` | **Teaching Slides for Google Vids** (square webcam top right, full-width board) | **2026-11-10, first member training in the new layout.** Exercise 1 (slides 2-8): stick-figure SVG steps, spot → whole wall → left → right → ceiling → space around you → eyes closed; then why attention matters, Intellectualization vs Emotional Resonance, Notice / Name / Bring It Back, Saturday-night walkthrough, practice. Still being edited slide by slide. Preview GLBY4zyN4gCBNrBJTDz8tj. `training-slides-template.html` = the earlier VSL-style template (superseded for teaching) |
| `the-mirror-of-reality.html` | Teaching Slides for Google Vids, concept deck (no exercise), built by `build_reality_mirror.py` | **v5 2026-12-06, "Reality Is A Mirror" (Olly: "I like that").** ONLY Vadim Zeland's mirror principle, nothing about relationships or the program yet (that comes as a section at the end, later). 13 slides: cover (you → clock → mirror) / the mirror reflects your beliefs (thoughts + feelings + attitude = beliefs) / image, mirror, reflection / normal mirror vs the mirror of reality (straight away vs later) / today is an old reflection / reality catches up graph / staring at the reflection loop (red) / the mirror never smiles first / doesn't hear "not" / keep changing the image graph / hold the image when reality says otherwise (trials graph, hold vs drop) / look at the image, not the reflection (green loop) / It's That Simple. Slideshow `the-mirror-of-reality-slideshow.html` → GBJEsetyBJcmVjjJ86yEfG. Classroom lesson 2 of the Emotional Resonance Method (title to settle: "The Mirror: Why Results Show Up After You Change" vs "Reality Is A Mirror"). |
| `deep-subconscious-release.html` | Teaching Slides for Google Vids, body-release exercise deck, built by `build_deep_subconscious_release.py` | **2026-12-03, member training "Deep Subconscious Release (DSR)"** (approved, recorded 2026-12-04). 20 slides: 1-10 the idea (body = subconscious, absorbed over a lifetime, feel/store/believe/repeat, the car moment, body map, emotional memory, think-it-away loop, mind vs body, what DSR does), 11-19 Olly's exercise (cue, notice where, stay with the tension, don't fix it, full attention, release graph, what it feels like, what the breath means, summary), 20 use it throughout your day. Slideshow NNtVtYFqipqjXbmSMMoECU |

| `hold-the-belief.html` | Teaching Slides for Google Vids, belief-holding deck built slide by slide by `build_reality_mirror_v5.py` (H list) | **2026-12-07, PRIORITY training.** 7 slides: The Plan To Meet Your Person → Believe It Long Enough For It To Happen (approved) → Most People Stop Too Soon → Reality Is A Mirror, With A Delay → What It Might Look Like → Everything Here Is Built To Help You Hold It → What You'll Do Next. Artifact 8AEPrKo3822gXrDHAE95Hk |
| `erm-2/3/4-*-v2.html` | Teaching Slides, lesson refresh by `build_erm2_v2.py` / `build_erm3_v2.py` / `build_erm4_v2.py` | **2026-12-07.** Old "Part N Of 6" course-map dividers replaced by a three-stage intro slide; erm-3 adds "Turn Down Your Analytical Mind". Originals kept |
| `deep-subconscious-release-bonus.html` | Bonus exercise format (same as Embody Your Symbol), built in `build_bonus_trainings.py` | **2026-12-07.** DSR in 9 slides + one-page sheet (`build_worksheets.py dsr`). Artifact KdpNUawKXksaQCCDJVJVAF. The 20-slide DSR deck is kept |
| `live-meditation-workshop.html` | Live workshop deck (Skool Live), built by `build_live_meditation_workshop.py` (reuses the v5 helpers via runpy) | **2026-12-10, approved.** 12 slides for the live call on Tue 15 Dec: title (thinking → sensing → feeling) → plan → Why Meditation Doesn't Work For Most People → The Analytical Mind Is A Guard → Your Attention Gets You Past It → Your Brainwaves Slow Down (table) → Let's Sense The Space Around Us → How Did That Feel? → Get Ready For The Meditation → Let's Meditate Together (7-step overview) → How Did It Go? → Ask Me Anything. Slideshow JUteJxoaTseZALjWSJvDoJ |
When asked for "another training like the others," these are the pattern to copy — don't design from a blank page.

---

## File & Folder Conventions

- New training: `heartattractor/training/<kebab-case-name>.html`
- Every training that uses photos gets its own **sibling images folder** next to the HTML file, named descriptively, e.g.:
  - `meditation steps images/`
  - `self-regulating images/`
  - `program-vs-alone images/`
- Images are referenced with **relative paths including the space in the folder name** — this works fine in a browser, e.g. `src="meditation steps images/Step 1.png"`
- Olly drops images in himself after the page is built. Always wire up the `<img>` src to the *expected* final filename (e.g. `Step 1.png`, `Step 2.png`) even before the file exists — see the placeholder pattern below.
- **Never guess file contents** — if Olly says an image is already in a folder, use `Read` on the actual PNG to check it before assuming what it shows (learned the hard way: a photo turned out to still have a client's placeholder watermark badge on it).

### Image placeholder pattern (always use this, it's not optional)

```html
<div class="step-imgwrap">
  <img src="images/Step 1.png" alt="Activate" onerror="this.style.display='none'; this.nextElementSibling.style.display='flex'">
  <div class="placeholder" style="display:none;">Image: Step 1.png</div>
</div>
```

The `onerror` swap means the page never shows a broken-image icon — it shows a clean text label until the real file is dropped in with that exact name.

---

## Palette & Fonts

Two font pairings are in use depending on the page's visual register:

**1. Standard training pages** (step-by-step, comparisons, self-regulation) — Poppins:
> **Pre-pivot palette.** The navy/orange tokens below are the original Heart Creator look and stay on the older pages. **Any new or rebuilt Heart Attractor training uses the purple palette (3. below)** — Olly's explicit direction 2026-10-05 ("the new purple branding… the ad generator and the other image generators").

```css
:root{
  --navy:#6B1E4D;
  --navy-deep:#3D0F2C;
  --ink:#2A1420;
  --orange:#E8672C;
  --cream:#FBF3F0;
  --paper:#FFFFFF;
  --line:#E9DCE3;
}
```
```html
<link href="https://fonts.googleapis.com/css2?family=Poppins:ital,wght@0,400;0,500;0,600;0,700;0,800;1,500&display=swap" rel="stylesheet">
```
Background per slide: `radial-gradient(120% 100% at 20% 0%, #58193F 0%, var(--navy-deep) 55%, #240A19 100%)`, alternating with a mirrored gradient on odd/even slides for subtle variation (see Slide Background Alternation below).

**2. "Worksheet" / handwritten paper pages** (create-your-outcome.html) — adds EB Garamond italic for anything meant to look hand-written on the paper itself:
```html
<link href="https://fonts.googleapis.com/css2?family=EB+Garamond:ital,wght@1,500;1,600;1,700&display=swap" rel="stylesheet">
```
Handwritten text on the paper is always **black** (`#000`), never navy/orange — that distinction was deliberately corrected during build (see Gotchas).

Struggle/create comparison colors (used in `program-vs-alone.html` and originally sourced from `meditation-explained-standalone.html`):
```css
--struggle:#B33F3F;
--create:#3E7A5D;
```

**3. Heart Attractor purple palette** (default for all new Heart Attractor trainings; source of truth = `heartattractor\marketing\cover photo generator\CLAUDE.md` + `relationship-ad-generator.html`). Keep the existing variable *names* so copied CSS still works, just remap the values:
```css
:root{
  --navy:#4B1466;
  --navy-deep:#150818;
  --ink:#150818;
  --orange:#d946ef;   /* magenta: dots, tag borders */
  --lilac:#E1A6FF;    /* eyebrows, tag text */
  --cream:#f8f4ff;    /* worksheet paper */
  --line:#E1D3F0;
}
body{ background:#0A0510; }
```
- Slide background: `radial-gradient(120% 100% at 20% 0%, #4B1466 0%, var(--navy-deep) 55%, #0A0510 100%)`, mirrored (`at 80% 100%`) on odd slides.
- Big step numbers: lilac→magenta gradient text (`background:linear-gradient(135deg, var(--lilac), var(--orange)); -webkit-background-clip:text; background-clip:text; color:transparent;`), the same gradient as the ad generator's "FIND OUT MORE" pill.
- Body text `#E6DCF2` (cool lilac-white, not the old pinkish `#EBD9E2`). Tag pills: `color:var(--lilac); border:1px solid rgba(217,70,239,.45); background:rgba(217,70,239,.12);`.
- No orange anywhere. Eyebrow brand label = **"The Attraction Formula"** (not "Heart Creator", not "Heart Attractor").

---

## Core Pattern: One-Step-Per-Screen Scroll

This is the default format for any "walk through N steps" training. Full-height sections, scroll-snap, side dot nav, progress label, keyboard arrows.

```css
*{box-sizing:border-box; margin:0; padding:0;}
html{scroll-behavior:smooth;}
body{ font-family:'Poppins', sans-serif; overflow-x:hidden; }

.steps{ height:100vh; overflow-y:scroll; scroll-snap-type:y mandatory; }
.step{
  height:100vh;
  scroll-snap-align:start;
  display:flex; align-items:center; justify-content:center;
  position:relative;
  padding:40px 32px;
  background:radial-gradient(120% 100% at 20% 0%, #58193F 0%, var(--navy-deep) 55%, #240A19 100%);
}
.step:nth-child(odd){
  background:radial-gradient(120% 100% at 80% 100%, #3D0F2C 0%, var(--navy-deep) 55%, #240A19 100%);
}

.dots{ position:fixed; right:26px; top:50%; transform:translateY(-50%); display:flex; flex-direction:column; gap:14px; z-index:10; }
.dot{ width:11px; height:11px; border-radius:50%; background:rgba(255,255,255,.25); cursor:pointer; border:none; transition:background .2s; }
.dot.active{ background:var(--orange); }

.progress-label{ position:fixed; top:24px; left:32px; color:rgba(255,255,255,.55); font-size:13px; letter-spacing:.1em; text-transform:uppercase; font-weight:600; z-index:10; }
```

```html
<div class="progress-label" id="progressLabel">Step 1 / N</div>
<div class="dots" id="dots"></div>
<div class="steps" id="steps">
  <section class="step" data-title="...">...</section>
  <!-- one section per step -->
</div>
```

```js
const stepsEl = document.getElementById('steps');
const steps = document.querySelectorAll('.step');
const dotsEl = document.getElementById('dots');
const progressLabel = document.getElementById('progressLabel');

steps.forEach((s, i) => {
  const dot = document.createElement('button');
  dot.className = 'dot' + (i === 0 ? ' active' : '');
  dot.addEventListener('click', () => steps[i].scrollIntoView({behavior:'smooth'}));
  dotsEl.appendChild(dot);
});
const dots = document.querySelectorAll('.dot');

const observer = new IntersectionObserver((entries) => {
  entries.forEach(entry => {
    if (entry.isIntersecting) {
      const idx = Array.from(steps).indexOf(entry.target);
      dots.forEach(d => d.classList.remove('active'));
      dots[idx].classList.add('active');
      progressLabel.textContent = `Step ${idx + 1} / ${steps.length}`;
    }
  });
}, { root: stepsEl, threshold: 0.6 });
steps.forEach(s => observer.observe(s));

document.addEventListener('keydown', (e) => {
  const active = document.querySelector('.dot.active');
  const idx = Array.from(dots).indexOf(active);
  if (e.key === 'ArrowDown' || e.key === 'ArrowRight') { if (steps[idx + 1]) steps[idx + 1].scrollIntoView({behavior:'smooth'}); }
  else if (e.key === 'ArrowUp' || e.key === 'ArrowLeft') { if (steps[idx - 1]) steps[idx - 1].scrollIntoView({behavior:'smooth'}); }
});
```

**This dots/progress JS counts `.step` elements dynamically (`steps.length`)** — adding or removing a slide never requires updating the progress label logic, only the hardcoded initial text `Step 1 / N` in the HTML (cosmetic only, corrects itself on first scroll observer fire).

### Standard image+text step layout (used inside each `.step`)

```html
<div class="step-inner">
  <div class="step-imgwrap">
    <img src="images/Step 1.png" alt="..." onerror="...">
    <div class="placeholder" style="display:none;">Image: Step 1.png</div>
  </div>
  <div class="step-text">
    <div class="step-number-row">
      <div class="step-number">1</div>
      <div class="step-word">Activate</div>
    </div>
    <div class="step-title">...</div>
    <div class="step-body">...</div>
  </div>
</div>
```

```css
.step-inner{
  max-width:1100px; width:100%; color:#fff;
  display:grid;
  grid-template-columns:minmax(220px, 380px) 1fr;
  align-items:center; gap:60px; text-align:left;
}
.step-number-row{ display:flex; align-items:center; gap:18px; margin-bottom:14px; }
.step-number{ font-size:clamp(50px,6vw,80px); font-weight:800; color:var(--orange); line-height:1; }
.step-word{ font-size:clamp(24px,2.6vw,36px); font-weight:800; color:#fff; letter-spacing:.02em; line-height:1; white-space:nowrap; }
.step-imgwrap{ width:100%; aspect-ratio:1/1; border-radius:24px; overflow:hidden; border:3px solid rgba(255,255,255,.15); box-shadow:0 20px 50px rgba(0,0,0,.45); background:rgba(255,255,255,.06); display:flex; align-items:center; justify-content:center; }
.step-imgwrap img{ width:100%; height:100%; object-fit:cover; display:block; }
.step-title{ font-size:clamp(22px,2.6vw,30px); font-weight:700; margin-bottom:18px; color:#fff; }
.step-body{ font-size:clamp(16px,1.6vw,19px); line-height:1.6; color:#EBD9E2; text-wrap:balance; }

@media (max-width:820px){
  .step-inner{ grid-template-columns:1fr; text-align:center; gap:28px; }
  .step-imgwrap{ max-width:280px; margin:0 auto; }
}
```

`white-space:nowrap` on `.step-word` is deliberate — it's what let a long label like "Heart-Focused Breathing" or "Relax & Ground Your Body" render on one line without wrapping. Always keep it.

---

## Variant: Two-photo "cycle" slide (steps that repeat back and forth)

Used in `how-to-do-the-meditation.html` for the Intention/Feel steps that the user cycles between. Two `.mini-step` blocks side by side inside one `.step-inner--double`, connected by hand-drawn-style arcing arrows that are **measured and drawn by JavaScript from the real rendered image positions** — never hand-guess SVG coordinates for this, it took several iterations to get right and JS measurement is the only approach that reliably lands the arrowhead exactly on the image border without overlapping it.

```js
function drawCycleArrowsForTrack(track){
  const svg = track.querySelector('.cycle-arrows');
  const imgs = track.querySelectorAll('.step-imgwrap--mini');
  const img1 = imgs[0], img2 = imgs[1];
  const trackRect = track.getBoundingClientRect();
  const r1 = img1.getBoundingClientRect();
  const r2 = img2.getBoundingClientRect();
  svg.setAttribute('viewBox', `0 0 ${trackRect.width} ${trackRect.height}`);
  svg.setAttribute('preserveAspectRatio', 'none');
  // x/y computed relative to trackRect, with a small edgeGap (~6px) so the
  // arrowhead stops just outside the border, not on top of / inside it
}
document.querySelectorAll('.cycle-track').forEach(drawCycleArrowsForTrack);
window.addEventListener('resize', () => document.querySelectorAll('.cycle-track').forEach(drawCycleArrowsForTrack));
```

See full working version in `how-to-do-the-meditation.html` (search `drawCycleArrowsForTrack`) — copy it verbatim rather than re-deriving, including the `setTimeout(..., 300)` re-measure call for web-font settle time.

**Critical gotcha:** the SVG must have `z-index` **higher** than the image elements, or the arrowhead tip renders invisibly underneath the opaque image card. This cost several rounds of debugging — always set `.cycle-arrows{ z-index:2; }` above `.mini-step{ z-index:1; }`.

---

## Variant: Single static overview slide (row of N steps + arrows)

Used in `creation-model-overview.html` — no scrolling, all N steps visible in one row with simple connecting arrows (`→` character, hidden on smaller screens where it wraps to a grid).

```css
.model-row{ display:grid; grid-template-columns:repeat(6, 1fr); align-items:start; column-gap:8px; }
.model-step{ position:relative; }
.model-step:not(:first-child)::before{
  content:'\2192'; position:absolute; left:-12px; top:52px; color:rgba(255,255,255,.3); font-size:22px;
}
@media (max-width:1100px){
  .model-row{ grid-template-columns:repeat(3, 1fr); row-gap:36px; }
  .model-step:not(:first-child)::before{ display:none; }
}
```

Reuse this exact pattern (renamed classes are fine, e.g. `.formula-row`/`.formula-step` in `program-vs-alone.html`) whenever a training needs a compact "whole model at a glance" slide.

---

## Variant: "Worksheet" A4 paper pattern

Used throughout `create-your-outcome.html`. Represents a physical piece of paper the user is meant to write on, shown progressively filling in across slides.

```css
.worksheet{
  width:300px;
  background:var(--cream);
  border-radius:6px;
  padding:22px 16px;
  box-shadow:0 30px 70px rgba(0,0,0,.45);
  transform:rotate(-1deg);
  color:#000;
  font-family:'EB Garamond', serif;
  aspect-ratio:210/297;         /* true A4 portrait ratio */
  display:flex; flex-direction:column; justify-content:flex-start; /* content pins to top, not centered */
}
```

Key structure inside the worksheet:
- `.ws-intention-line` — small italic line at the very top ("Outcome: **Financial Abundance**")
- `.ws-diagram` — 3-column grid (`1fr auto 1fr`): left list column / center symbol circle / right list column
- `.ws-list` — numbered list using CSS counters, not `<ol>` markers, so number styling is controllable:
  ```css
  .ws-list{ list-style:none; counter-reset:ws-counter; }
  .ws-list li{ counter-increment:ws-counter; position:relative; padding-left:22px; }
  .ws-list li::before{ content:counter(ws-counter) "."; position:absolute; left:0; font-weight:700; }
  ```
- The center symbol: a capital letter inside **two concentric wavy (squiggly) rings**, not a dashed circle — a true sine-wave path, not `stroke-dasharray`. Generate it once with this approach and reuse the exact path coordinates already in the file (don't regenerate per training unless the size changes):
  ```python
  import math
  cx, cy, R, amp, freq, N = 100, 100, 58, 4, 22, 120
  pts = []
  for i in range(N):
      theta = 2*math.pi*i/N
      r = R + amp*math.sin(freq*theta)
      pts.append((cx + r*math.cos(theta), cy + r*math.sin(theta)))
  # then Catmull-Rom → cubic bezier through pts, closed loop
  ```
  Two rings at R=58 and R=50 (slightly different radius/amplitude) give the double-wavy-line look from the reference Joe Dispenza worksheet image. Copy the exact `<path d="...">` strings already in `create-your-outcome.html` rather than regenerating — they're proven to render correctly.

**All progressive builds (worksheet fills in more across slides) are done by literally duplicating the whole `.worksheet` block per slide with more content added** — not by JS/CSS reveal animation. Simpler, and matches how every other training in this folder works (nothing here uses reveal-on-scroll animation).

**Gotchas specific to this pattern:**
- Handwritten content = **black**, never colored — was explicitly corrected mid-build.
- The worksheet card must `justify-content:flex-start` (not `center`) or content floats in the vertical middle of the tall A4 card instead of pinning to the top like a real page.
- Numbered list columns: number goes on the **left** for both columns (not mirrored/right-aligned on the second column) — was explicitly corrected.

### Heart Attractor relationship worksheet (`choose-your-relationship.html`, approved 2026-10-05)

Heart Attractor is **relationship-only**, so the generic "choose what you want to create" structure is gone. Rules learned from Olly's edits:

- **No "Choose your creation" step and no `.ws-intention-line` ("Creation: …")**: the choice is already made, so both were deleted. Step 1 is the symbol.
- **Default symbol = capital 'R'** (in quotes in the copy). Approved copy: *"Use the capital letter 'R' for your relationship. If you prefer another symbol, choose that."* / *"You'll use this as your reference during the meditation and day to day."*
- **Column headings: "Intention" and "Emotions"**. Not "Elevated Emotion", and no "(Thoughts)" / "(Feelings)" sub-labels.
- **Each column opens with a sentence starter (`.ws-prompt`), and every list item finishes that sentence in the present tense:**
  - Intention: **"My intention is that…"** → "I am with an emotionally available partner", "I am loved exactly as I am"…
  - Emotions: **"The emotions I would feel are…"** → Love, Joy, Gratitude, Excitement.
  ```css
  .ws-prompt{ margin-bottom:6px; font-style:italic; font-size:10.5px; line-height:1.3; color:#000; }
  .ws-col-right .ws-col-heading{ margin-bottom:8px; } /* breathing room above the first emotion */
  ```
- **Emotions must be actual emotions.** The approved list of 24, from 2026-10-19 in `find-your-emotional-resonance.html`, is the elevated emotions HeartMath, Dispenza and Braden use (Love, Joy, Gratitude, Appreciation, Compassion, Care, Kindness, Peace, Bliss, Awe, Wonder, Inspiration, Enthusiasm, Excitement, Passion, Happiness, Contentment, Delight) plus relationship ones (Affection, Tenderness, Warmth, Adoration, Devotion, Playfulness). Never states/outcomes like Secure, Free, Empowered, Unlimited, Abundant, Relieved.
- **Progressive reveal:** the Intention slide shows no Emotions heading. Keep an **empty** `.ws-col-right` div there so the 3-column grid holds and the symbol stays in the same spot on every slide.
- **Approved step copy:** 2 Intention: *"Write down your intention in the left-hand column. Write out all the conditions of your intention."* 3 Emotions: *"In the column on the right-hand side, write the emotions you will feel when ALL of this happens."*
- **Example slides:** title "Example 1 / 2 / 3", eyebrow "Example", **no subtitle paragraph**. Write every example for Analytical Amy (`marketing/memory/avatar-amy.md`), each targeting a different part of her profile. Use "partner", never "soulmate"/"the One". Approved set: Example 1 (being chosen, emotionally available: her chasing pattern), Example 2 (consistent, safe, not having to earn love: anxious attachment), Example 3 (commitment, family, supports her career: the future she wants).

---

## Variant: Tick/Cross comparison page

Used in `program-vs-alone.html`. Two columns side by side, each with a label, an image, and a list of tick or cross points.

```css
.compare-row{ display:grid; grid-template-columns:1fr auto 1fr; align-items:start; gap:40px; }
.compare-mark{ width:20px; height:20px; border-radius:50%; display:flex; align-items:center; justify-content:center; font-size:11px; font-weight:700; color:#fff; }
.mark-cross{ background:var(--struggle); }  /* #B33F3F */
.mark-tick{ background:var(--create); }     /* #3E7A5D */
```

- Cross mark: `&#10005;` (✕) — Tick mark: `&#10003;` (✓)
- A center "V" (versus) badge sits between the two columns:
  ```css
  .versus{ width:64px; height:64px; border-radius:50%; background:rgba(255,255,255,.08); border:2px solid rgba(255,255,255,.25); color:var(--orange); font-size:26px; font-weight:800; display:flex; align-items:center; justify-content:center; }
  ```
- Give the label (`.compare-label`) a fixed `min-height` and use `align-items:start` (not `center`) on the row's grid — otherwise columns with different text lengths cause the images to sit at different heights instead of lining up. This was corrected explicitly during build.
- **Don't** try to force tick/cross rows into a shared grid so they align row-by-row unless specifically asked — it was tried, then explicitly reverted back to two independent flex-column lists per side. Independent lists is the default; only build the paired-row grid version if asked again.

---

## Variant: Benefits / hook slide ("If you join X you will...")

Added to `creation-model-training.html` as a lead-in slide, placed above the intro. Image on one side, a full-width centered headline above the whole block, and a benefits list of icon + short description rows (no titles, no long sentences) on the other — modelled directly on a real landing-page reference (Calm app's "What do you get?" section) rather than a generic checklist.

```css
.pros-slide{ max-width:900px; width:100%; margin:0 auto; }
.pros-label{
  font-size:clamp(16px,2.4vw,28px); font-weight:700; color:#fff;
  line-height:1.2; text-align:center; white-space:nowrap; margin:0 auto 40px;
}
.pros-slide .step-inner{ grid-template-columns:minmax(240px, 340px) 1fr; }
.pros-list{ display:flex; flex-direction:column; gap:22px; max-width:56ch; }
.pros-point{ display:flex; align-items:flex-start; gap:16px; }
.pros-desc{ font-size:16.5px; line-height:1.5; color:#EBD9E2; }
.pros-mark{
  flex:0 0 39px; width:39px; height:39px; border-radius:50%;
  background:var(--create); display:flex; align-items:center; justify-content:center;
  font-size:16px; font-weight:700; color:#fff;
}
```

```html
<div class="pros-slide">
  <div class="pros-label">If You Join The Heart Creator Community You Will</div>
  <div class="step-inner">
    <div class="step-imgwrap">...</div>
    <div class="step-text">
      <div class="pros-list">
        <div class="pros-point">
          <span class="pros-mark">&#10003;</span>
          <div class="pros-desc">Know exactly how to create what you want.</div>
        </div>
        <!-- one .pros-point per benefit -->
      </div>
    </div>
  </div>
</div>
```

**How this design was reached (read before rebuilding one from scratch):**
- The headline (`.pros-label`) goes **above the entire image+list block, centered, full width** — not nested inside the text column next to the list. It was built inside the text column first and had to be moved out.
- The headline is a hook-in sentence, not a short label — force it onto **one line** with `white-space:nowrap` and a conservative `clamp()` max size (don't guess a big display-title size and assume it'll fit; it won't, and centering + `text-wrap:balance` were both tried and rejected in favour of a plain single line).
- Each benefit is **icon + one short description line only** — an earlier version added a bold title above each description ("Clarity", "Visualization", etc.); Olly explicitly asked for the titles to be removed, keeping just the tick + sentence. Don't add a title layer to a benefits list unless asked.
- **When asked to resize this slide ("make it bigger", "too big", "keep the ratio"), scale every related dimension together in one pass** — the outer `.pros-slide` max-width, the image column's `minmax()`, the description font-size, and the tick-circle size all moved in the same proportion at the same time. Adjusting only one of these (e.g. just the image) throws off the balance and produces another round of correction.

---

## Variant: Fixed-size Screenshot Canvas (video-thumbnail slide)

Used in `before-vs-after.html`. Unlike every other training in this folder, this isn't a scrolling multi-slide page — it's a **single fixed-size box** (e.g. 1400×790px, matching a specific external crop like a Skool video thumbnail) meant to be screenshotted, not scrolled through in a browser.

```css
.canvas{
  width:1400px;
  height:790px;
  position:relative;
  overflow:hidden;   /* clips anything that runs past the edge instead of silently reflowing the page */
  border-radius:12px;
}
```
No `.steps`/`.dots`/`.progress-label` scroll-snap machinery — those are irrelevant for a single static export and were removed entirely rather than left inert.

**Screenshot instructions belong in a CSS comment at the top of the file**, not just told to Olly in chat — e.g. "capture the `.canvas` node at exactly 1400×790, not the grey page background around it." Future edits (or a future session) need this context without re-deriving it.

**Safe zones for an embedded video player overlay**: if the exported image becomes a video thumbnail, the player chrome (a centred play button, a corner "⋯" menu) will sit on top of it and must not obscure key text/content.
- The play button sits at the **true centre** of the canvas — on mobile it renders noticeably bigger than on desktop, so build more clearance than looks necessary when only checking a desktop preview.
- The "⋯" menu sits in the **top-right corner** — keep headline text away from that corner specifically, not just "near the top."
- **Only shift the specific element that collides, not its whole parent group.** An early attempt shifted an entire title+image+text column outward to clear the centre play button — which also dragged the title further into the top-right ellipsis corner. The fix was decoupling: wrap just the colliding sub-block and shift only that, leaving titles/headers in their original safe position.

**For pixel-critical alignment ("centre this exactly between the divider and the left edge"), don't trust nested flex/grid centering — compute and use absolute px coordinates instead.** This session hit a real bug where a single-row CSS Grid auto-sized its row to content height instead of stretching to fill its flex parent (`align-items:stretch` has nothing to stretch into without `grid-template-rows:1fr` on the container), and even after fixing that, nested flex-within-flex-within-grid centering kept landing a few pixels off from what the arithmetic said it should be. After repeated "no, it's still not centred" feedback, the reliable fix was abandoning nested layout centering for the co-ordinate-critical elements and positioning them with `position:absolute; left:<computed-midpoint>px; transform:translateX(-50%)` directly against the canvas, with the midpoint arithmetic spelled out in a comment (e.g. `(0 + 700) / 2 = 350`). When a request names two exact reference points ("the middle of the dividing line and the left border"), take it completely literally and compute from those two points — a 20px gap was the actual, valid complaint, not user pickiness.

**Two labels of different lengths that must "look the same size"**: scale font-size proportionally to character count (e.g. an 8-letter word at the same font-size as a 10-letter word will render ~20% narrower — shrink the shorter side's font-size by that ratio to equalise visual width), then **align them on a shared vertical centre-line, not a shared top**. Different font-sizes with `line-height:1` don't top-align their glyphs at the same pixel even with an identical `top` value — use `top:<shared-y>px; transform:translate(-50%,-50%)` on both so they share a true centreline regardless of size difference.

**Preview workflow when the canvas uses local sibling images**: Claude's Artifact preview can't reach a local `C:\...` file path, so a straight `Artifact` publish of the real training file shows broken image placeholders even though the file is correctly wired. Fix: build a **throwaway copy** in the scratchpad directory with the images inlined as base64 `data:` URIs (`base64 -w 0 image.png`, `sed` the `src=` paths), publish *that* for preview purposes, and re-generate/republish it after every edit. **Never change the real training file's own `<img src>` away from the standard relative-path convention** — that file is what Olly actually opens locally, and inlining it would break the "Olly drops images in himself" workflow this whole skill is built around.

## Variant: Full-Screen VSL / Talking-Head Slide (webcam + text split)

Used in `about-page-video.html` and `the-attraction-formula.html`. A distinct format from every other variant in this file — every slide is a fixed webcam-recording frame with a talking-head box on one side and a title-carrying image + headline + body stack on the other, not a photo-illustration + caption layout. Reached its final form only after several rounds of real, measured correction — read this before rebuilding one from scratch.

**Token system** (put these on `:root`, don't hand-tune per-element):
```css
--space-1:4px; --space-2:8px; --space-3:16px; --space-4:24px; --space-5:32px; --space-6:48px; --space-7:64px;
--nav-rail-width:var(--space-7);   /* reserved strip for the dot nav, excluded from content centering */
--face-col-width:min(720px, 50vw); /* webcam column — content-sized, not 1fr */
--text-measure:min(840px, 56vw);   /* text column — content-sized, not 1fr */
--gap-image-badge:clamp(16px, 3vh, 32px);
--gap-badge-headline:clamp(8px, 1.5vh, 16px);
--gap-headline-body:clamp(10px, 1.8vh, 20px);
--safe-zone-y:10vh;                /* top+bottom clearance, 10% each per title-safe convention */
--media-radius:20px;               /* shared by BOTH the webcam box and the image placeholder — must match exactly */
--image-width:80%;                 /* fixed, deliberate proportion of the text column */
```

**Layout: content-sized grid columns, explicitly centered — never rely on padding to center.** The two columns (`grid-template-columns:var(--face-col-width) var(--text-measure)`) are both content-sized on purpose (fixed webcam box + readability-capped text measure), not `1fr 1fr`. **Content-sized grid/flex items do not center themselves** — this was the single most expensive bug in this variant's history, costing three separate rounds of "the gutters are still off by 100+px" before the actual fix landed:
```css
.slide-split{
  display:grid;
  grid-template-columns:var(--face-col-width) var(--text-measure);
  justify-content:center;   /* centers the WHOLE (webcam+gap+text) block as a unit */
  align-items:center;
  column-gap:var(--column-gap);
}
```
`justify-content:center` on the grid container is the fix — it centers the combined block within the available width so leftover space splits evenly left/right. A one-sided `padding-left` (or any asymmetric padding meant to "nudge it into place") is **never** the right tool here — it looks plausible until measured and is what caused the repeated 100+px-off complaints. Available width is `.step`'s content box, which excludes the nav rail via `padding-right:var(--nav-rail-width)` on `.step` — so this centers within `(viewport − nav rail)`, not the full viewport, without any extra math.

**Stack order and rhythm inside the text column: image → badge → headline → body, each gap sized differently on purpose** (not one uniform gap between every element) — badge functions as a label *for* the headline, so it sits close (16px); the image is a separate media block, so it gets more breathing room (32px):
```html
<div class="step-image">...</div>
<div class="intro-eyebrow">...</div>  <!-- badge, intro slide only -->
<div class="step-number-row">...</div> <!-- OR intro-title — the headline unit -->
<div class="step-body">...</div>
```

**Image sizing: width drives height via `aspect-ratio`, never clamp both independently.** `.step-image{ width:var(--image-width); aspect-ratio:16/9; }` — do not also add a `max-height` alongside this. Setting both an explicit width *and* an independent height/max-height on an `aspect-ratio` box makes the browser derive width *from* the (wrongly small) clamped height instead of the reverse, which is exactly how an image box collapsed to its own placeholder-text size (197×107px) in this session — it wasn't sizing off the column at all, it was sizing off a tiny clamped height. Pick one dimension to drive the box and let `aspect-ratio` derive the other; never constrain both.

**`object-position` Y-axis direction — this got reversed multiple times in this session, costing several rounds of "nope, wrong direction":** `object-position:center 0%` shows the **top** of the source image (crops from the bottom). `object-position:center 100%` shows the **bottom** of the source image (crops from the top). If a photo's subject is cropped at the top and you need more headroom removed, you move the value **up** toward 100%, not down toward 0%. Before adjusting, say out loud which edge of the *source* image you want visible, not which edge of the box looks empty — that's what kept getting confused.

**Legibility of a dense screenshot (not a designed graphic) is a function of display SIZE, not crop mode.** `object-fit:contain` only stops cropping — it does not make small text bigger. If Olly says a UI screenshot is unreadable, the first lever is a bigger box, not switching `cover`→`contain`. Conflating the two ("it should be clearer now, I made it uncropped") was an explicit, corrected mistake this session.

**NEVER put `overflow:hidden` on any container that holds real body copy, especially paired with a fixed or min-height.** This is the most severe bug class in this variant's history — a `min-height` + `overflow:hidden` combination on `.content-panel`, added to force the webcam and text columns to end at the same bottom edge, silently truncated real sentence text mid-word ("...finally make it" with "happen." cut off entirely, never logged or flagged by any visual check). The fix: `overflow:hidden` is fine on an image/media crop box (`.step-image`, `.face-frame` — cropping a photo is the point), but a text stack must always be allowed to grow (`min-height`, not `height`, and no `overflow:hidden`) — losing words is a worse failure than an imperfect bottom-edge alignment, every time.

**Don't chase image sizing back and forth by solving one narrow constraint at a time.** This variant's image size swung from 65%→100%→45%→55%→70%→80% of the column across a single session because each change was solving a different isolated problem (overflow budget, then bottom-edge matching against the webcam) by using the image's size as the release valve, instead of making one deliberate proportion decision and holding it. If a real technical constraint (overflow, alignment) conflicts with a chosen size, fix the constraint on its own terms — don't let it silently override a design decision that was supposed to be settled.

**After any slide reorder/insert/delete, check for duplicate/stale `data-title` attributes too, not just `step-number` values (Process Checklist rule 10 already covers step-number, this extends it).** Two sections both ended up with `data-title="CTA"` after a mid-session reorder, and both times an edit meant for the correct slide landed on the wrong one because a `grep`/`find` by `data-title` matched the first occurrence. Keep every `data-title` unique and current, and when locating a slide programmatically, verify you've got the right one by checking its actual content/step-number, not just the first title match.

**"Slide N" from Olly can mean the on-screen `step-number` label (excludes the intro slide) or the file's raw section order (includes it) — these diverge as soon as an intro slide exists, and got confused twice this session.** When it's not obvious which, confirm by content/description before editing rather than guessing — a wrong-slide edit that then has to be silently reverted wastes a full round-trip.

**Live image embedding for VSL trainings, as reference photos arrive mid-conversation — different from the "throwaway preview copy" rule below.** For this variant specifically, Olly pastes real reference images directly in chat as the build progresses (not dropped into a sibling folder afterward), and wants to see them in the live published Artifact immediately. For this specific workflow: check the source file's size first (`ls -la`); if it's already a small, correctly-cropped file (e.g. exported at exactly 1920×1080, under ~500KB), embed it as a base64 `data:` URI directly into the real training file's `<img src>` — no separate preview copy needed, since Olly is iterating on this exact file live. If the source is large (a raw phone photo, 5MB+), resize it first (Pillow, longest edge ~1400–1600px, JPEG quality ~80–82) before embedding — the whole published Artifact has a **16MB total cap including all embedded images combined**, and this session hit that ceiling more than once as images accumulated across slides. This is a deliberate departure from the "never inline images into the real training file" rule in the Screenshot Canvas variant below, which still applies to the older multi-image classroom-style trainings where Olly drops files into a sibling folder after the page is built — the two workflows are different enough to need different handling, not a contradiction to resolve.

**New minor variant (2026-08-19): `.belief-breakdown--compact` for a 5-row list on one slide.** `rewrite.html`'s "The Core Five" slide needed all 5 Internal Working Models (with their secure counterparts) on a single slide rather than one belief per slide — the standard `.belief-breakdown`/`.belief-row` sizing (used for 3-row slides in `the-attraction-formula.html`) was too large to fit 5 rows without overflow. Fix: an additive modifier class, not a new component — `.belief-breakdown--compact{ gap:var(--space-3); }` plus `.belief-breakdown--compact .belief-row{ font-size:clamp(15px,1.5vw,18px); line-height:1.4; }`, applied alongside the base class (`class="belief-breakdown belief-breakdown--compact"`). Reuse this modifier directly any time a slide needs 4+ belief-rows; don't invent a new one-off sizing per file.

**Dev-only verification console loggers are a build-time debugging aid, not a permanent feature.** `about-page-video.html` accumulated three `console.log`-based checks while working out this layout's bugs (gutter symmetry, safe-zone/legibility, per-container overflow/clipping) — genuinely useful for diagnosing the issues above without a live browser to hand. Once the layout pattern is proven and copied into a second training (`the-attraction-formula.html`), these were deliberately left out of the copy — they did their job once, don't carry them forward as boilerplate into every new file of this format unless actively debugging a similar issue again.

**Default `object-position` for a photographed person to `center 30%`, not `center top`, when building a new `.step-image` slide.** `top` (0%) frequently crops the subject's body out entirely if the source photo has headroom above them — this took several rounds of "too high"/"too low" correction on `regulate.html` before landing on `center 30%` as the value that reliably keeps a centred subject in frame across different source photos. Start new VSL slides at this value rather than the box's original `center top` default, and only fine-tune from there.

**Never combine a `display:block` line-per-span technique with a trailing `<br>` after each span — pick one line-break mechanism, not both.** On `regulate.html`'s mobile reverse-pyramid headline, each line was made `display:block` (so `white-space:nowrap` would hold per-line) *and* followed by a `<br>`. Both force a new line, so the gap between lines was silently doubled — and because the bug was structural, not a spacing value, repeated `margin`/`line-height` adjustments had no visible effect, reading as "the gap isn't responding." If lines are already `display:block`, delete the `<br>` tags between them; they're redundant.

**Heading elements (`<h1>` etc.) keep the browser's default `margin-top` unless explicitly reset — and that silently wins CSS margin-collapsing against a sibling's `margin-bottom` above it.** Adjacent block margins collapse to the *larger* of the two, not the sum. If an `<h1>` sits below a badge/eyebrow and its own `margin-top` was never zeroed, tuning the badge's `margin-bottom` can appear to do nothing once the badge's value drops below the h1's unset default. Always add an explicit `margin-top:0` (or a real intentional value) to any heading you're spacing precisely, before touching the sibling above it.

**Never glue a multi-word phrase together with `&nbsp;` to force it onto a single line across every breakpoint.** Doing this on `regulate.html`'s hero headline (to keep "Which Belief Is Blocking" on one desktop line) turned the phrase into one unbreakable run — on mobile, with no natural word-boundary left to wrap at, the browser broke it **mid-word** instead ("Bloc"/"king"). If desktop and mobile need different line groupings, build genuinely separate desktop/mobile markup toggled by media query (see the "Full-Screen VSL" pyramid pattern below), never one `&nbsp;`-forced string meant to serve both.

**For a true reverse-pyramid across several lines of real body copy (not a short headline), measure real text width at runtime instead of hand-counting characters.** Hand-picked character-count breakpoints are exactly the fragile approach that caused the mid-word-break bug above — font metrics don't map cleanly to character counts, especially with mixed bold/italic runs. The reliable pattern (built for `belief-quiz-optin.html`'s subhead): create a hidden `<canvas>` context, measure each word's real pixel width at the element's actual computed font/weight/style, then pack words into a line greedily up to a target budget; set the **next** line's budget to the *previous line's actual achieved width minus a few px*, guaranteeing each line is strictly narrower than the one above it by construction, not by estimate. Re-run on `load` and `resize`.

**A block element with a `max-width` narrower than its container does not center itself just because an ancestor has `text-align:center`.** `text-align` only centers *inline content*, not a block box's own position — a `display:block` element with an explicit (CSS or JS-set) `max-width` will default to flush against the start edge of its container unless it also has `margin-left:auto; margin-right:auto` (or `margin:0 auto`). Missed this once on a JS-width-capped subhead and it silently rendered left-aligned instead of centred; always pair a narrowed block with explicit auto margins.

**New sub-variant: running worksheet page carried across multiple linked modules.** Built for `rewrite.html`'s "Worked Example" slide, where the same physical "page" needs to visually continue into the not-yet-built Remember and Relive modules. Structure: the `.worksheet` card uses `display:flex; flex-direction:column` (no `justify-content:space-evenly`) with each module's `.ws-section{ flex:1; display:flex; flex-direction:column; justify-content:flex-start; }` — giving each module an equal-height band with its own title anchored to the *top* of that band, not vertically centred in it (matches the "anchor headings near the top of their own margin" pattern requested mid-build). Sections for modules already covered render in solid black ink; sections not yet reached use `.ws-section--pending` (dimmed title) with a `.ws-section-line--blank` "..." placeholder line, so the single page visibly documents progress across the whole mechanism rather than being redrawn per module.

**New sub-variant: static "product tile" export for a Skool About Page (`about-page-tiles.html`), distinct from a scrolling training.** Each section is a single flat image export (headline + one large framed screenshot) rather than a multi-slide walkthrough — closer in spirit to the Fixed-size Screenshot Canvas variant above than to the scroll pattern, but for real product screenshots (the tool itself, the Skool classroom, the community feed) rather than a designed graphic. Two framing components, chosen by source type: `.apt-hero-frame`/`.apt-hero-chrome` (dark browser-window mockup with traffic-light dots + URL bar) for screenshots of the custom-built tool, and `.apt-skool-page-frame`/`.apt-skool-card` (light, pixel-matched to the real Skool course-card UI — white bg, black title, grey desc, progress bar) for screenshots of Skool's own product. **Purple spotlight glow is the default styling baked into both base frame classes** — Olly's explicit instruction after seeing it on the first section ("make that the default for all about page images") — don't ask per-section, only omit it if a section is deliberately kept plain for reference (e.g. the older 3-card grid sections retained in this file were left without it on purpose, not by oversight).

**Skool-crop-avoidance default: shrink the inner content wrapper, not the outer canvas, before flat-exporting any About Page tile.** Uploading a flat image to Skool crops unpredictably at the edges (confirmed by testing — a section built to exactly fill its frame lost content at the top). Fix, now the default for every new `.apt-page` section: apply `transform:scale(0.81)` to the inner `.apt-wrap` (not the `.apt-page` section itself), which shrinks the content and adds a real margin buffer on all sides without changing the export canvas size. Scale down further (e.g. `0.68`) only for a section whose real content is unusually wide (the community-feed screenshot needed this). Don't solve this by adding `padding` to the frame instead — that changes the frame's own proportions rather than buffering the content inside it.

**"I want it to look exactly like what's in the community/product, for transparency" means use a real, native-resolution screenshot — not a redesigned mockup, however close.** A section built from an upscaled ~330×206px reference image (stretched 4x to fill a 1400×790 canvas) read as visibly blurry, and Olly's complaint ("is there a reason it looks stretched?") led to the real lesson: he wanted the actual product UI shown accurately, not a good-looking approximation of it. Fixed by re-cropping a fresh, real screenshot at native resolution instead of scaling up the smaller reference. When a request emphasizes accuracy/transparency about what a feature actually looks like, source a real full-resolution screenshot before building anything, rather than starting from a rough placeholder and refining it.

**Playwright (Chromium) is the reliable way to generate a real screenshot of a training/tool page itself for reuse elsewhere** (e.g. the About Page tile showing the meditation-builder tool's own intro screen). Install once per session in the scratchpad folder (`npm install playwright --no-save` + `npx playwright install chromium`), then a small Node script opens the target `.html` file with a fixed viewport and screenshots the specific section/state needed — far more reliable than trying to hand-recreate a UI screenshot from CSS.

**The safe-export canvas for an About Page tile is each section's own natural full height, never a fixed clip like 1400×790.** Force-clipping a `page.screenshot({clip:{...height:790}})` cut a taller section off mid-card with only 6px of bottom margin left — confirmed by measuring the exported PNG's actual content bounding box in Python/PIL and finding it nearly touching the canvas edge. The real working budget across this file's five shipped tiles is each section's own natural `boundingBox().height`, which lands in a ~915–950px band once a section is properly composed (not a fixed number — verify against a proven-good section, not a fixed target). Take the screenshot via `elementHandle.screenshot()` (captures the true natural height) rather than a hard-coded `clip`.

**When asked to enlarge a headline "as big as" one already-finished section while keeping the image in the same safe zone, the image must shrink to make room — verify with the actual measured height, not by eye.** Matching a longer/bigger headline's font-size to a shorter reference headline can add 2–3x more line-height (more words wrap to more lines at the same size), consuming budget the image needs. The reliable loop: set the new headline size, measure the section's natural height via Playwright `boundingBox()`, and if it's over the proven band, narrow the image frame's `max-width` (not the headline) until height lands back in range — repeat in ~50-100px steps rather than guessing one value. A near-square or portrait source image (aspect ratio near 1:1, e.g. 549×570) blows the height budget far faster than a landscape one (e.g. 1440×836) at the same frame width, because width increases translate almost 1:1 into height increases.

**Verify "even margins" by measuring the actual content bounding box in the exported PNG, not by eye in a screenshot.** A card that looked centered still had a 6px bottom margin against ~140px on the other three sides in one case, and 368px left/right against a much wider gutter in another (caused by a card's own `max-width` sitting narrower than its frame's padded content box, double-centering it). Both were only caught by scripting a bounding-box scan in Python/PIL for near-white pixels and comparing left/right/top/bottom margins numerically — do this any time "make it bigger"/"resize" work is done on one of these tiles, not just once at the end.

**A card whose own `max-width` is narrower than its frame's padded content box gets double-centered, producing uneven margins (wider on left/right than top/bottom, or vice versa).** Fix: set the card to `max-width:none; width:100%;` so it fills the frame's content box exactly, and let the *frame's own padding* (currently 32px in `.apt-skool-page-frame`) be the only source of margin — don't let two nested elements each contribute their own centering gap.

**When Olly provides a real screenshot of the *entire* card (photo + white text panel baked into one image, not just a photo crop), replace the whole `.apt-skool-card` content with a single `<img>` sized to the source's real aspect ratio (`object-fit:cover`), not the source photo dropped into the old separate photo-slot + live-text-body structure.** Keeping the old structure while swapping only the photo slot's `src` would render the real screenshot's own baked-in text *and* the separately-built live text underneath it — a visible duplicate. This is a deliberate trade: the title/description/progress-bar text on that tile is no longer independently editable via markup once this swap is made, only by editing the source PNG — confirm that trade is wanted before doing it (asked and confirmed 2026-08-30).

**To force one specific manual line-break in a headline that's otherwise auto-packed by the reverse-pyramid `packHeadline()` script, opt that one `<h2>` out rather than fighting the packer.** Add a `data-manual-break` attribute to the element and change the packer's query to `.apt-h2:not([data-manual-break])`, then hand-place `<br>` tags at the exact desired breaks. Don't use `&nbsp;`-gluing for this (see the mid-word-break bug documented above) and don't try to nudge the packer's width budget to coincidentally land a break where you want it — that's fragile and breaks again on the next resize/edit.

**The Artifact preview sandbox blocks the page from *triggering* a file download, but a plain `<img>` element with a data-URI `src` still supports the browser's native right-click "Save image as..." — use this to hand over a real exportable PNG.** Publish a minimal page (title, one instruction line, one `<img>`) with the target PNG base64-embedded; there is no working `<a download>` or script-driven save in this sandbox, so don't attempt one. Rebuild and republish this tiny wrapper page every time the underlying export PNG changes, using the same file path so the link stays stable.

---

## Variant: Teaching Slides for Google Vids (landscape webcam), member trainings from 2026-11-10

**Use this for every new member training recorded in Google Vids.** Reference file: `training/how-to-control-your-mental-attention.html` (copy its CSS/JS verbatim). Preview: artifact GLBY4zyN4gCBNrBJTDz8tj.

### Layout (one fixed frame, 1280x720, scaled to the screen)
- **Webcam:** LANDSCAPE 16:9 top right, x916 y94, 320x180 (25% of the width, square corners), measured 2026-11-12 from the real Google Vids recordings (`marketing/assets/sales-video/recordings/*.mp4`, ffmpeg frame grab). The old square 220x220 guess was wrong. Olly sets it once; never move it, never put anything in that corner. `?cam` draws a dashed guide. Why: Olly, "take into account previous screen recordings where you'll better see the size and shape of the webcam".
- **Head:** eyebrow + Title Case h1 (54px Playfair, purple `<em>` highlight) beside the webcam (x40 y40, 840 wide so it never runs under the webcam).
- **Board:** the whole lower slide (x40 y290, 1200x390) for the teaching: diagrams, step cards, compare boxes, examples, checklists.
- White slide, dark text, purple accents, problem = red pill, solution = green pill (same look as the VSL and plan of action).
- Keys: arrows/space/click = next, F = full screen, `?all` = every slide, `?s=N` = start on slide N.

### Process
1. **A template first, if Olly asks for one.** He stopped the first build ("can you just build a template first") before content. Template = the frame + one example of each slide type with placeholder words.
2. **Teaching ≠ sales.** The VSL frame (640px photo box left, words right) was "a good start" but "needs to be different in terms of layout and for teaching". Use the head + full-width board above.
3. **Exercises are drawn, not photographed.** Olly asked for "almost like a stick figure sat down in 2D at a desk". Inline SVG, line-drawn figure, soft purple scene panel (`.scene`, 620px) beside a "How" panel (`.note` + `.ex-rows`).
4. **One exercise step = one slide.** Olly adds steps one at a time ("next is…"). Add each as a new slide straight after the last exercise slide, label it "Exercise N · Step M", renumber `data-n`, and preview only the slides being worked on (`tools/vsl_preview.py` on a scratchpad copy filtered to those slides; rename the phone title + button to the training's title / "Mark As Complete").
5. **Pick the view that can show the thing.** Side view for front-facing targets (a spot, the whole wall). Behind view (one-point perspective room: front wall, left/right walls, ceiling) for left, right, ceiling and the space around them. Say so when switching views.
6. **When a step repeats earlier steps** (e.g. eyes closed), make one recap slide listing them, not a copy of every slide.
7. **Check every edit with a screenshot before publishing** (`node tools/shot.js "training/<file>.html?s=N" OUT 1280`: relative path; a file:// or absolute path with the space in "AI OS" fails) (bold text inside a flex row split into columns once; wrap row text in `<span>` when it has inline tags).

### Rules (with why)
- **Exercise wording is Olly's words, trimmed only to fit 1-2 lines.** "Feel like you're touching it with your mind. Keep your touch on it." When he gives replacement wording, use it exactly ("Sense the space around you"), even if it runs to 3 lines. Put it only on the slide whose target it names ("the whole wall" = the whole-wall slide), then list the other slides that share the old line and ask whether they change too. Why: 2026-11-12 the old line sat on 5 slides; "whole wall" fitted one.
- **No timings in the steps.** Olly removed "for 1 minute" from every step. Don't add durations unless he gives one.
- **Head still, facing forward** is step 1 on every step where attention moves without the eyes (left, right, ceiling, space around). Why: Olly, "they need to keep their head in the same space".
- **The touch is soft and steady, not forced** on EVERY exercise step ("Keep the touch soft and steady, not forced", bold purple). Why: Olly, "it's not hardcore focus but it's not too light either". This replaced "Keep your focus light" (too light) and "Keep your touch on it" (too forced).
- **The space-around-you visual = a soft breathing field:** blurred radial glow whose outline slowly morphs (SVG `<animate d>`) and breathes, a faint inner outline, gentle waves flowing out across the floor. No rings, columns, hard edges or rising dots. Why: Olly said the column was "a little too rigid" and asked for "more fluid", then removed the rising dots.
- Steps stay short: 4-5 rows max in the How panel (`.ex-rows` 22px; `.tight` 21px for a 6-item recap).
- Copy rules still apply: Title Case titles, "practice" with a C, no comma before and/or, science limited to intellectualization (high beta) and Emotional Resonance (alpha).

### Example (approved 2026-11-10): Exercise 1 in "How To Control Your Mental Attention"
Step 1 Focus On A Spot On The Wall (side view, dotted line to a pulsing spot) → Step 2 The Whole Wall (cone to the whole glowing wall) → Step 3 The Wall To Your Left → Step 4 The Wall To Your Right → Step 5 The Ceiling Above You (behind view, head still) → Step 6 The Space Around You (aura column, "Keep your focus light as you sense it") → Step 7 Now Do It With Your Eyes Closed (closed-eye figure, recap list of the 6).

Steps 9-11 (added 2026-11-12, after the eyes-closed recap): Sense The Space Completely Relaxed (behind view, slow purple field) → Sense The Space In Your Perfect Relationship (pink field + rising hearts) → Breathe It In And Out Of Your Heart (front view, eyes closed, glowing heart that breathes, dotted in/out lines). Pink `#ec4899`/`#f472b6` only on the relationship and heart steps. Steps after the eyes-closed slide start with "Keep your eyes closed" (my default; Olly hasn't confirmed).

### Never (teaching slides)
- Never use the VSL photo-left layout for a teaching slide.
- Never put durations ("for 1 minute") in exercise steps unless Olly gives them.
- Never cover or move the webcam corner.
- Never show left/right/ceiling attention in a side view (it can't be seen).
- Never draw attention fields as rigid rings/columns or add rising dots; keep them soft and fluid.
- Never put the breathing in/out arrows anywhere but straight through the centre of the heart, side view, one in and one out (Olly).
- Never lay out a recorded deck from a guessed webcam size: measure a frame of the latest recording.

### Course decks built by a script: The Emotional Resonance Method (2026-11-23)
`training/build_emotional_resonance_method.py` builds the full deck plus the split `erm-1..6-*.html` files (one per Skool lesson). Slideshow artifact URLs are in NEXT.md.

**Process**
1. **Make every rename, removal and copy change in the builder, then rebuild.** Never hand-edit an `erm-N` file. Titles live in `PARTS`. Slides borrowed from another training are removed with the `DROP` title filter, not deleted from the source file. Why: the split files are overwritten on every rebuild, and the source training is still used on its own.
2. **Rename a lesson everywhere in one pass**: the `PARTS` entry, the split file name (delete the old file), the slideshow copy and artifact, the classroom thumbnail (section D of `skills_cover-photo-generator.md`) and NEXT.md.
3. **Review one lesson at a time.** Send one link, apply his edits, republish, and wait for "next".
4. **Exercise sheet = one downloadable PDF per how-to lesson**, linked under the lesson in Skool. Use `python training/build_worksheets.py N` after the deck build. It outputs `training/pdfs/<slug>-exercise-sheet.pdf`.
   - Pages are phone portrait, 1080x1920 (`@page`). The first try at 1080x1350 overflowed.
   - Use the slide design: the CSS and SVG drawings are pulled from the built deck, so sheets stay in step with the slides.
   - Use as few pages as possible: a step-by-step summary of what to do, not the whole lesson.
   - Screenshot every page. Nothing may run into the footer, and no page may end with a big empty bottom: scale the content up instead.
   - Skip sheets for the welcome lesson and the meditation itself.
   - Open the PDF for Olly when it is done.
5. **When Olly asks for "examples through the day"**, draw them as stick-figure scenes (inline SVG, 240x150, same line style). Put them in both the sheet and a slide in the lesson. Use everyday moments: coffee, walking to work, desk, queue, before a room, bed.

**Rules (with why)**
- **Condensed bullets on a slide run down columns, not across.** Use `grid-auto-flow:column`, max 840px wide so they clear the webcam, and one line each: shorten any bullet that wraps. Why: the first version spanned 1180px under the webcam and read left to right.
- **When Olly replaces a set of steps, use his steps in his order.** Trim only to fit one line. A condition that applies to every step ("eyes open or closed") goes in the slide sub line, and his brackets stay as brackets.
- **Recording links:** give a condensed numbered list with each lesson title, slide count and URL. Skip the lessons he makes himself (Training 5, the meditation). Add "F for full screen".

**Never**
- Never add "It's me, not AI" or any other AI disclaimer to a slide. Olly removed it from the last slide.
- Never leave an exercise sheet as a long multi-page document when it can be fitted onto one or two phone pages.

### Bonus exercise trainings built by a script: Talk To The Heart, Embody Your Symbol (approved 2026-11-27)
`training/build_bonus_trainings.py` builds `talk-to-the-heart.html` (11 slides) and `embody-your-symbol.html` (8 slides), using the frame from the-emotional-resonance-method.html. Each training ships as a launch kit: the deck, a one-page exercise sheet (`python training/build_worksheets.py tth eys`), two Skool post images (`training/build_bonus_thumbnails.py` then `node tools/export_carousel.js training/bonus-thumbnails.html "training/bonus thumbnails"`) and the member announcement post.

**Process**
1. **Olly's steps, in his order, become one slide each.** Before them come one "why" slide and one compare slide ("When They Don't Agree"). After them come a "What You Might Say" or "Use It Through Your Day" slide, then "It's That Simple" as the last slide.
2. **Show a spot on the body with a torso crop, not a full stick figure.** Use `torso()` and `anatomy()`: a crop from mid-neck to just above the belly button, in a white crew-neck t-shirt, with the symbol tight on the breastbone. Why: Olly, "we need to see more of a human anatomy… so they can see the centre of the chest". Then: "have it with a t-shirt on as well, rather than pure anatomy".
3. **Draw everyday scenes the way the viewer would be sitting.** A sofa is drawn front-on, with the person sat facing you. Why: the side-on sofa was rejected ("make a better picture… almost like a front-on view").
4. **Put a line Olly adds later on the step it belongs to, in bold.** "Keep your attention on your heart as you do it" went on Step 3 (Talk To Your Heart), the step he called "the fourth step". Read his step numbers against what he is describing, not against the slide numbers.
5. **Exercise sheet = exactly one phone page.** When it runs into the footer, cut the longest list first and make the pictures bigger, rather than adding a page. The Talk To The Heart 4-phrase list was cut. The Embody Your Symbol worksheet picture was dropped and the card titles shortened.
6. **Skool post images: 1600x900.** Use the tag "New Bonus Exercise", the title with a purple `<em>`, one short sub line, the numbered steps on the left and the key drawing from the deck on the right, cropped with a tighter viewBox. The thumbnail page has to override the deck's `.slide` positioning (`position:relative; left:auto; top:auto; transform:none`), or the picture comes out offset. Shorten any sub line that leaves an orphan word.

- **Bonus format for an existing exercise (DSR, 2026-12-07):** "the exact same format" as Embody Your Symbol = add it to `build_bonus_trainings.py` (cover statement → what it is → compare → one torso slide per step → Use It Through Your Day scenes → It's That Simple) and a sheet in `build_worksheets.py` modelled on `sheet_eys`. Four steps on a sheet = 2x2 cards (`.steps.c2 .pic { height:200px }`).
- **A head on the torso must be human-sized** (about a third of the shoulder width). Scale the torso down (`translate(105 120) scale(.7)`) to fit a 100x116 head above it. Why: Olly, "it's absolutely tiny".
- **The chest/heart marker sits on the breastbone, at the Embody R's spot (`SX, SY`),** so the trainings match. Lower spots (solar plexus, gut) sit clearly below it, and the forehead is shown whenever the body list includes it.

**Rules (with why)**
- **"Imprint your subconscious" is allowed.** Olly: "That's not manifestation, that's reality." The science-not-manifestation rule bans manifestation language, not the subconscious.
- **The symbol is felt, not seen.** Write "Feel it right in the centre of your chest", never "See it". Why: Olly corrected the slide.
- **No breathing instruction unless Olly gives one.** Talk To The Heart says "no special breathing", because he said "no need to breathe in or out in any way".
- **Bonus trainings end on "It's That Simple".** There is no "Message Me Any Time" closing slide: Olly removed it from both decks.
- **Announcement post (Skool, to current members): keep his words and sell the benefit.** Keep his opening and his emojis (1️⃣ 2️⃣) word for word. For each exercise, name what members struggled with before they joined, then say what the exercise changes. Don't explain how to do it, because the training does that. Keep it plain and to the point, not over the top. Leave the links and the classroom folder as placeholders, since he adds the hyperlinks. Why: the first draft explained the steps, and Olly said "It's the benefit of the exercise and how it's going to help them… Just not over the top".

**Example (approved post section, 2026-11-27)**
> 2️⃣ Embody Your Symbol
> You know that feeling you get in the meditation? Calm, open, already with your person?
> The hard part has always been keeping it. Work gets busy, someone says something, you scroll on your phone and the old feelings creep back in.
> This exercise lets you bring that feeling back in seconds, wherever you are. …
> 👉 Watch Embody Your Symbol here

**Never**
- Never write "see" or "visualize" for the symbol in the chest.
- Never draw bare anatomy for a body-location step. Always use the t-shirt torso.
- Never put a step-by-step how-to in the announcement post.
- Never let a body line, the shirt fill or a glow cover the symbol. The symbol always sits on its white disc, drawn last.
- Never add a closing "message me" slide to a bonus training.

### Classroom order: The Emotional Resonance Method (Olly, 2026-12-06)
Welcome: Start Here → The Mirror → folder **Emotional Resonance Setup** (Olly's name 2026-12-07, was "Emotional Resonance Trainings"; steps: the relationship you want → the emotions you want to feel → feel emotional resonance → the meditation) (Confirm Your Emotional Resonance → How To Feel Your Emotional Resonance (managing attention) → How To Maintain Your Emotional Resonance (Embody Your Symbol + Deep Subconscious Release) → How To Do The Emotional Resonance Meditation) → folder **Daily Practice Setup** (how to set up and use the app). Bonus exercises live in a SEPARATE classroom; long meditations go in the Daily Practice app. Mock Skool preview: `delivery/classroom-preview/er-method-classroom.html` → artifact 2zAjjigW3nEG1ynFQhFGnQ (`tools/preview_wrap.py`, desktop + phone). The Welcome video's list of steps follows this order.
- **Structure changes go into the SAME preview artifact.** Olly: "in the current artifact, don't open another one, just adjust the current one."
- **Use his lesson names and order exactly,** and say what that drops (his list started at Confirm, so "How To Find" came out, and the meditation is "The Emotional Resonance Meditation" here).

### Concept trainings built by a script: The Mirror Of Reality (2026-11-29, rebuilt 2026-12-06)
`training/build_reality_mirror.py` builds `the-mirror-of-reality.html` (13 slides) with the same frame and helpers as `build_bonus_trainings.py` (`slide`, `statement`, `rows`, `compare`), plus `full()` (a 1200x390 SVG board), `axes()`, `cycle()` (three cards and a loop-back arrow) and `person()` (standing stick figure). Use it as the pattern for any training that teaches an idea rather than an exercise.

**Process**
1. **Teach the outside idea ON ITS OWN first. Nothing about relationships or the program until Olly asks for it.** Olly brought a YouTube transcript (an online-business video) and asked for "the principle that's rooted in this video", not the superficial business stuff. Keep the principle and its source (book and author, named on a slide), drop the creator's story, clients and offers. Then build the pure concept: v3 (2026-12-06) mixed the mirror, beliefs, dating attempts, other life areas and the 3 core practices into 14 slides and Olly said "it's kind of a bit all over the place… just create a training that purely explains Vadim Zeland's concept… Don't add anything in related to relationships or what I do." The application to relationships is a separate section added at the END, when he asks ("we'll apply it to relationships at the end").
2. **One idea per slide, and every slide carries a picture that teaches that idea on its own.** Write for someone hearing the concept for the first time: what it is, how it works, the traps, the way out, summary. Why: Olly, "do a better job with showcasing this through an image… I need to see it… if I was new to this concept… I needed it to be simple to understand." The cover picture shows the whole concept at a glance (you → clock → mirror → reflection fading in).
3. **When the program application is added (at the end, later): the key term of the outside idea = the program's own mechanism, said once in one big statement.** The "image you present to the mirror" became "Your image is your Emotional Resonance. You consistently show the mirror that you're already in this relationship." Why: Olly replaced a 4-point list with exactly that line.
4. **Graphs: draw them in SVG on the full board.** Dashed violet = what you present, solid green = reality, red shaded zone = resistance. Label lines directly (no legend). Screenshot every graph slide, because labels collided with lines twice (fix by moving the label, e.g. under the axis or `anchor end` beside a drop).
5. **Cover = a copy hook, not a description.** See the Example below.
6. **Before publishing, screenshot EVERY slide and check them as 2x2 contact sheets.** Puppeteer opens the slideshow at 1280x720, presses ArrowRight between shots and waits ~3.6s so `.later` fades have finished; PIL pastes four slides per sheet at 640x360. Fix label/line collisions and re-shoot just those slides. Put the shots in `training/_shots/` and delete the folder afterwards.
7. **A renamed training: reword the cover and summary to the new title, rename the artifact (`title`) and keep the classroom lesson title in step,** then say where the two titles still differ.
8. **When Olly gives several edits at once, apply only the ones he confirms.** He asked for fewer slides, then stopped the cut and said "just keep the number of slides". Copy edits first, structural cuts only once he confirms them.

**Rules (with why)**
- **No timeframes in anything about holding a state or waiting for results.** No "30 days", "two or three weeks", "first couple of weeks", no dates on graph axes (just "Time"). Use "at first", "for a while", "not straight away". Why: Olly, "people will latch onto that and think, if I just hold this image for 30 days I'm going to get what I want… if it doesn't work out, they'll fall by the wayside."
- **Manifestation-style wording is allowed only when Olly says so for that training.** For this one he said "I don't care if it's slightly manifestation-y". The default science-first rule still applies everywhere else.
- **Two problems shown side by side are both red.** `compare()` makes the right side green, so for "The Two Mistakes" swap it with `.replace('side sol', 'side prob')`. Green only ever means the fix.
- No orphan words on the cover: shorten the sub line until it fits on one line.
- **The mirror reflects your BELIEFS = your thoughts, feelings and attitude together.** Keep "the image" as the word for what you send, but always tie it to beliefs (its own Thoughts + Feelings + Attitude = Your Beliefs slide). Why: Olly, "it reflects your beliefs, which is a combination of your thoughts, feelings and attitudes."
- **Always include holding the image when reality doesn't reflect it** (the trials, when everything feels against you). Show it as a graph: the belief stays steady, reality dips in a red zone, then splits: hold = reality catches up (green), drop = more of the same (red dashed). Why: Olly, "it's so important in that moment to maintain the image… internally."
- **Zeland points that explain the mirror simply** (approved 2026-12-06): the delay (a normal mirror reflects straight away, reality later), today is an old reflection, staring at the reflection and reacting sends the same image back, the mirror never smiles first, the mirror doesn't hear "not" (content, not direction), changing the image constantly means nothing forms, look at the image not the reflection.
- **A pure concept deck has no hearts and no couples:** `person(..., heart=False)`; `frown=True` draws a frown for the mirror-frowns-back slides.

**Example (approved cover, 2026-12-06, Olly: "I like that")**
> Eyebrow: Reality Transurfing
> Title: Reality Is **A Mirror**
> Sub: Vadim Zeland's idea, explained simply.
> Board: You (stick figure) → clock → mirror where your reflection fades in, then "Reality is a mirror. It reflects back what you believe, **with a delay.**"
Replaced the 2026-11-29 cover "Why Your Person Hasn't Shown Up Yet" and its text-only statement board, which Olly asked to show "through an image". (Keep the 2026-11-29 lesson: a copy hook beats a description, e.g. "How To Hold The Feeling Until Reality Catches Up" was "not exactly enticing".)

**Never**
- Never put a number of days, weeks or months on a slide or graph about the delay before results.
- Never cut slides in the same pass as copy edits unless Olly has confirmed the cut.
- Never keep the source video's creator, his story or his business examples in a member training.
- Never mix the program, relationships or the core practices into a concept deck before Olly asks for that section.
- Never leave a concept slide as text only when a picture can show it.
- Never draw glare lines on a small mirror (under 150px wide): they cover the reflection's face. `mirror()` skips them.
- Never write slideshow builds or screenshots to the system temp/scratchpad: keep them in `training/` (stay inside AI OS).

### Body-release exercise trainings built by a script: Deep Subconscious Release (2026-12-03)
`training/build_deep_subconscious_release.py` builds `deep-subconscious-release.html` (20 slides) with the mirror deck's helpers. `person()` now also takes `face='closed'` (eyes shut, calm mouth), knots (red dots on `ZONES`: forehead, throat, chest, plexus, gut) and `glow`. Use it as the pattern for any exercise that works through a feeling in the body.

**Process**
1. **Idea first, then the exercise.** Olly explains the idea in his first message. Build those slides from his own examples (the car moment, the body areas), then the exercise. Slides 1-6 were approved on the first pass.
2. **If he hasn't given the steps yet, don't guess quietly.** Build the how-to slides as placeholders, mark them DRAFT in the build-script comments and in the reply, and ask for his real steps. Why: Olly gave the real exercise next, and it replaced every guessed step (my "breathe into that spot" was the opposite of his method).
3. **When his steps arrive, rebuild everything after the approved slides around them.** Don't patch the guessed slides. Order that worked: the cue (when to do it) → Step 1 where → Step 2 the action → what NOT to do (red/green compare) → the conditions (full attention, drawn as a scene) → how you know it's working (SVG graph) → what it feels like → what it means → summary.
4. **The step where the person does the thing is a drawing of them doing it, not a text statement.** Stay With The Tension = a stick figure with eyes closed, a violet glow, pulsing rings and four focus brackets around the red knot on the chest, plus three short lines beside it. Why: Olly asked for it ("show them that person placing their attention… a focus around it with their eyes closed… I think that will help") and approved it ("that looks really good").
5. **End with daily use when Olly asks for it.** Here the last slide after the summary is "Use This Throughout Your Day" (his words: whenever an old emotional state or old part of you comes up, release it and let it go).
6. Screenshot every SVG slide before publishing (see the `?all` gotcha), then crop to the slides you changed.

**Rules (with why)**
- **Use Olly's exact verbs for the exercise and keep every other slide consistent with them.** DSR is "stay with the tension". The mind-vs-body slide first said "Feel It And Let It Go" and was changed to "Feel It And Stay With It", because he said "you don't try and … let it go or get angry at it".
- **No effort added to a release:** no breathing technique, no "let it go", no pushing it out, unless Olly says so. The release happens on its own and shows as the parasympathetic breath (one or two breaths in, then a release out).
- **How long a release takes is OK to say in Olly's own words** ("sometimes a couple of seconds, sometimes a few minutes, it's different every time"). The no-timeframes rule is about holding a state or waiting for results, not about one release.
- **Keep the body areas to his list:** forehead, throat, centre of the chest, solar plexus, gut, and "sometimes somewhere else too".

**Example (approved slide 13, 2026-12-03)**
> Eyebrow: Step 2 / Title: Stay With **The Tension** / Sub: Bring your attention to that spot and feel the tension.
> Board: eyes-closed stick figure, focus rings + brackets on the chest knot, dashed line to: "Eyes closed." / **"Attention on the tension."** / "Just stay with it."
Replaced a text-only statement ("Then just stay with it.").

**Never**
- Never invent the steps of one of Olly's exercises and present them as finished.
- Never show the main action step as text only when it can be drawn as the stick figure doing it.
- Never add breathing or "letting go" instructions to DSR.

### Belief-holding trainings built slide by slide: Hold The Belief (PRIORITY, 2026-12-07)
`training/build_reality_mirror_v5.py` builds three decks: `hold-the-belief.html` (H list, the PRIORITY one, artifact 8AEPrKo3822gXrDHAE95Hk), plus two earlier attempts it superseded and kept: "The Formula For Finding Your Person" (S list) and "Why It Hasn't Happened Yet" (ALT list). Slideshows via `python -I tools/slides_artifact.py IN OUT`. The same helpers (`slide`, `full`, `t`, `me`, `person`, `couple`, `bubble`, `arrow`, `mirror`, `clock`) are reused by the `build_ermN_v2.py` lesson refreshes through `runpy.run_path`.

**Process**
1. **Olly tries whole alternative decks until one clicks** ("I'm just going to keep doing this until we find the right one"). Each attempt is a new list in the builder and its own artifact, opened once. Every later update republishes the SAME artifact with no new tab. Why: "opening loads of different tabs… it's quite confusing. Make that a rule."
2. **Slide by slide: build only the slide he describes, publish, then wait.** Never build ahead. Why: "I'm going to introduce a slide about the nature of reality… which I don't want to get into yet, but just build that next slide first."
3. **Lesson intro = the stick-figure plan layout.** Three stages left to right, a bubble above each figure, arrows between them, and under each a numbered title plus one short line ("1. Get clear / On the relationship you want"). It replaced every "Part N Of 6" course-map divider (erm-2/3/4 v2). Why: Olly, "in the same layout as… the plan to meet your person".
4. **Removed slides are parked, never deleted.** Move them to a `PARKED` list in the builder. A refreshed lesson goes to a `-v2.html` file and the original stays. Say what was parked so it can come back.
5. **After a stopped or rejected call, check the next build's slide count.** The iceberg and "sinks in" slides had already been written before Olly stopped the call (the build showed 7, not 5), so they had to be parked.
6. **Last slide = what's next in the classroom:** done lessons ticked with "You are here", the next folder as a purple card, then its numbered steps, with the daily practice highlighted.
7. Screenshot every slide you touch before publishing; stack the slide headers into one image when checking titles or subtitles across a deck.

**Rules (with why)**
- **A graph shows one idea.** When Olly says a graph is "too complicated to explain", strip it to the single pattern (belief knocked down, then reset). Make cause and effect explicit: each knock is a labelled red box with an arrow to its drop. Label the lines themselves ("Believes it can happen" / "Believes it can't happen"), not a legend.
- **A feeling is shown with a picture, not a graph.** The goal slide went from a two-line graph to a calm, sure stick figure in a soft circle, with the distractions' arrows stopping at its edge. Olly: "absolutely awesome. I love that slide."
- **Every example, knock or distraction gets its own small picture** that people instantly relate to: a phone left on "Seen", a figure with a doubt cloud, an envelope with a heart, a crossed-out calendar, couples with hearts, a list with every name crossed off, a figure on scales, a "0 sales" screen, a broken heart. Why: text-only red bubbles were not relatable ("make them more specific so someone can more relate to them").
- **Setbacks are possibilities, not predictions.** Write "might" ("Some of these might come up"), never "there will be" or "what it will really look like". Why: Olly, "I don't want to… create the prediction that this will happen for them."
- **Tie an outside idea to the program's mechanism.** Members bought into changing their subconscious belief, so the mirror reflects the subconscious belief and holding it long enough is what makes it sink in.
- **Program slide: the daily meditation is THE core.** It gets the biggest card, a "THE CORE · EVERY DAY" pill and a thick connector; supporting pieces are smaller cards. Use the offer items Olly names on the slide (supportive exercises, deeper practices, DM + community support, live workshops) and flag in the reply anything that clashes with memory (e.g. live calls), rather than silently dropping it.
- **Less manifesty wording:** "your love life catches up", not "reality reflects it in your physical world".
- **Credit sources carefully:** "From Reality Transurfing by Vadim Zeland, a Russian author and former quantum physicist." His physics background comes from his own bio, so say "former".
- **Two-line titles: the top line is wider than the second.** Reword to fix it ("Everything Here / Helps You Hold It" became "Everything Here Is Built / To Help You Hold It").
- **Subtitles are balanced and clear of the webcam:** `.head .sub { text-wrap:balance; max-width:800px; }` in every deck (Olly: the preferred look). If a subtitle still wraps to three lines, shorten the words.

**Example (approved slide 2, 2026-12-07)**
> Eyebrow: Your Goal In The Program / Title: Believe It Long Enough **For It To Happen**
> Sub: Your goal is to maintain the belief that it can happen for you, for long enough that it actually does.
> Board: assured stick figure (hands on hips, glowing heart) in a breathing circle, green bubble "I'm going to meet my person." Six pale red cards around it, each with its own picture: No reply. Seen, nothing. / What if it never happens? / Another wedding invite / Date cancelled / Everyone else is settled / Maybe I'm too picky. Dashed arrows stop at the circle. "Steady. Sure. Nothing shakes it."
Replaced a graph (steady belief line over a dipping reality line).

**Never**
- Never say setbacks "will" happen.
- Never leave a list of real-life moments as text-only bubbles.
- Never open a new browser tab for an update to a preview that's already open.
- Never build the next section before Olly asks for it.
- Never give a title a short top line and a long second line.

### Live workshop decks shown on a Skool Live call: Live Meditation Workshop (approved 2026-12-10)
`training/build_live_meditation_workshop.py` builds `live-meditation-workshop.html` from the `build_reality_mirror_v5.py` helpers (`runpy`). Slideshow by `tools/slides_artifact.py`, artifact JUteJxoaTseZALjWSJvDoJ. Unlike a recorded training, Olly talks over these live and guides every exercise and the meditation himself.

**Process**
1. **Slides frame the practice; they never run it.** Teach the why (analytical mind, attention, brainwaves), then one slide that starts each practice ("Let's Sense The Space Around Us / Sit comfortably. Close your eyes."), then a feedback slide after it. Why: Olly, "they're going to have eyes closed… you can take them out" (exercise step slides) and "remove the steps… I'll do that on the live call" (meditation step slides).
2. **One overview slide of the meditation is fine** (7 short steps in a row) so people know the shape before they close their eyes. No slide per step.
3. **End with two open slides:** "How Did It Go?" (share it in the chat) then "Ask Me Anything" (type it in the chat or unmute).
4. **The webcam position on Skool Live is undocumented** (the help page only covers screen share and recording). Keep the usual layout with the top right clear, and tell Olly to run a test call before the live one.
5. **Promotion kit for a live workshop** (all approved this session): pick the slot for an international audience in his 7-10 PM Windhoek window (9 PM Windhoek = 7 PM UK, 8 PM CET incl. Scandinavia, 2 PM New York, 11 AM LA, 6 AM Sydney next day); an announcement post preview artifact (desktop + phone, Copy buttons) listing start times by place with the day, the Calendar tab, the replay and "Comment "I'm in" below"; a 1460x752 cover (section D of `skills_cover-photo-generator.md`); a Skool event description under 300 characters by Skool's count (a line break counts as 2).

**Rules (with why)**
- **The get-ready slide removes pressure first.** Its first card is "No expectations / Just enjoy it" and the sub is "No pressure. There's no right way to feel." Why: Olly, "get ready for the meditation… might cause a bit of angst… remove all expectation."
- **Feedback slides stay generic.** "How was it for you? / Whatever came up is fine." No listed experiences (symbol, warmth, tears). Why: Olly, "people will get tied to them." The "How Did That Feel?" cards after the short sensing practice were kept by Olly, with "Still busy? / Totally normal" as the last card.
- **Brainwave table:** high beta 20-30 Hz → beta 13-20 → alpha 8-12 → theta 4-8, drawn as slowing sine waves with a "Sensing the space" arrow. Keep the theta "subconscious" claim light (popular, not proven); the alpha link comes from Les Fehmi's Open Focus research.
- Use the name Olly gives the event exactly ("Live Meditation Workshop"), not the topic of a deck worked on earlier in the session.

**Never**
- Never put exercise or meditation step slides in a live deck Olly guides by voice.
- Never list what people "should" feel or notice on a feedback slide.
- Never open with "get ready" pressure; no expectations comes first.

## Variant: Stick-Figure Explainer Deck (no webcam) — "the master explanation", 2026-11-12

**Use this to explain what we do** (the argument as a story). Approved file: `training/meet-your-person-simple.html`, built by `tools/build_simple_explainer.py` (which reuses all drawing helpers from `tools/build_argument_explainer.py`). Edit the builder, re-run, then publish the HTML (slideshow artifact SN4cagEnMgnHisy1yNrEyu) and `python tools/training_preview.py <html> <out>` (desktop+phone preview 7Y6ghuPPZHWDzLsRK2QjJR). Olly: "this will be like the template now of explaining everything that we do".

### Flow (the best client's journey; each slide answers the question the last one raised)
1. Outcome title (couple holding hands) → 2. Does This Sound Like You? (5 real pains) → 3. You've Tried Everything (her own list) → 4. Your Friends Didn't Need Any Of This (the crack) → 5. It's Not What You Know. It's What You Believe. (the reveal) → 6. That's Why Learning Hasn't Helped (intellectualization loop) → 7. Your Belief Shapes What Happens (notice/think/do loop) → 8. Where You Lost Your Belief (red equation) → 9. When You Act From The Negative Belief (side-on date) → 10. How To Reverse It (green equation) → 11. When You Act From The Positive Belief (same date) → 12. Then Things Start To Unfold Naturally → 13. Nothing To Fix (couple walks in and holds hands) → 14. Meet Emotional Resonance LAST (the solution is revealed at the end). Next planned: a CTA slide (Feeling Finder, comment EMOTION).

### Process
1. **Source every pain line** in Olly's order: best client (primary avatar file, her own quoted words, not the file's summaries) > core argument v6 > good applicants > other applicants / Feeling Finder. If it isn't in a source, don't write it. Say where each line came from when asked.
2. **Show, then explain.** Name the problem before the term; give the term one plain sentence. Every slide has one idea.
3. **Beliefs as equations** (Thought + Feeling + Repetition = Belief) in red for the old belief and green for the new; the result card is identity-based ("I'm someone who can't find love" / "I'm someone who finds love"). The thought is an *early* observation ("I never seem to meet the right person"), not the belief itself.
4. **Loops are circular** (3 cards in a triangle, centred text, numbered circles on the card edge, arrows edge to edge, figure + "Round and round" in the middle).
5. **Practical examples = same scene twice** (side-on first date, two chairs facing each other, thought bubbles above the person we follow only).
6. **No webcam** in decks Olly won't record over: header sizes to its text, board fills the rest (`FILL` CSS in the builder), bigger type. Check a full contact sheet of every slide after layout changes.
7. Slideshow controls: arrows, dots, swipe, F for full screen (`CAROUSEL` block in the builder).

### Rules (with why)
- Titles state the point plainly: "When You Act From The Negative Belief" beat "When You Act From Doubt" (Olly: "easier to make it obvious").
- Don't restate the obvious ("Belief is built the same way" was cut: "of course it is").
- Psychiatrists' definition stays accurate; how it applies to our people goes in its own sentence.
- Keep bubbles/pills inside the frame: equal-width pills in even columns.
- v6 limits: "the right people start showing up" is the safe promise. Olly chose firmer lines on slides 13-14; flag it once, don't keep re-raising.

### Never
- Never invent a pain point (the "overthink every text" line came from the old invented avatar and spread through the messaging).
- Never name the best client in anything committed to the public repo (use "the best client").
- Never leave webcam space in a deck that won't be recorded over.

### Instagram carousel from an explainer deck (2026-11-12, "How to meet someone you can settle down with", POSTED)
Builder: `tools/build_ig_carousel.py` (execs the explainer builder, keeps every slide's wording, redraws the boards). Export: `node tools/export_carousel.js <page>.html <outdir>` (PNGs + `contact-sheet.png` + overflow report). Output: `marketing/carousels/meet-your-person/` (01–15.png, caption.txt). The same builder makes the PDF guide (`guide-pdf.html` → `tools/export_pdf.js`), see skills_applicant-looms.md "Step-by-step guide follow-up".

**Process**
1. 1080x1350 (4:5) portrait. **Redraw each board for portrait** (stacked equations, bigger loops, bigger bubbles beside the person); never shrink the landscape slide. Why: Olly asked for it redesigned to read on a phone.
2. Slide 1 = the hook (outcome title + grid picture). Footer on every slide: `@attractwitholly · n / 15 →`.
3. Last slide = the CTA slide (not in the deck): eyebrow "Your Next Step", one question headline, one sentence on the free tool, then the button.
4. Contact sheet of every slide FIRST, check the overflow report, then export and give the folder path.
5. Caption follows the slides in order and ends on the **same CTA as the last slide**, hashtags under it (`caption.txt`).
6. Add it to the Hub carousel calendar (status, type, caption, images). Replacing an image = upload under a NEW image id and delete the old key (image GETs are cached forever).
7. Wording changes to a slide: preview the changed slide first, wait for approval, then re-export and replace it in the calendar.

**Rules (with why)**
- CTA wording, final (overrides "Comment EMOTION below"): button "Comment or DM me **EMOTION** below" + "and I'll send it to you". Why: Olly wants DMs as well as comments, and both trigger the ManyChat flow.
- Approved CTA slide copy: "Want To Build Your Belief Using *Emotional Resonance?*" / "Use my free tool, **The Feeling Finder**, to find the emotion that builds the belief you need to attract the relationship you want." Olly gave a rough line and asked for it "a little bit better": tighten his words, keep his meaning and order.
- The button text must sit optically centred: one font (Inter) for every part, flex-centred, keyword in its own pill. Why: mixed fonts made it look "skewed slightly".
- Freeze animations for export, and force on anything whose base state is `opacity:0` (`.floatup` hearts vanished).
- Random drawings (scribbles) are matched by regex when re-used, never regenerated (they change every run).
- "Is it landscape?" — check the real page size before answering (every page was 4:5; a desktop PDF viewer made it look wide).

**Never**
- Never add a CTA slide wording that only says "comment" (DMs count too).
- Never post a changed slide without updating the calendar image and caption to match.

## Fixed webcam placeholder (scroll pages recorded with a webcam overlay)

When Olly wants a webcam box that stays put while he scrolls between slides, put it **outside `.steps`** with `position:fixed`. Never put it inside each `<section>` (it would scroll away and sit differently per slide). Approved values from `choose-your-relationship.html`:
```css
.webcam{
  position:fixed; top:24px; right:54px;
  width:clamp(228px, 20.9vw, 361px); aspect-ratio:16/9;
  border-radius:20px; border:2px dashed rgba(225,166,255,.55);
  background:rgba(10,5,16,.55); color:rgba(225,166,255,.75);
  display:flex; align-items:center; justify-content:center;
  font-size:13px; font-weight:600; letter-spacing:.14em; text-transform:uppercase;
  z-index:20; pointer-events:none;
}
```
```html
<div class="webcam" aria-hidden="true">Webcam</div>   <!-- just before .progress-label -->
```
A bigger `right` value moves it further **left**. (The old `translateX(9%)` shift on worksheet slides was removed 2026-10-21; all content now sits in the 820px centre column, see Recording Safe Area.)

---

## Recording Safe Area (all Heart Attractor trainings, 2026-10-21)

> **Scope (2026-11-10):** this 820px column is for the scroll-page trainings recorded with a cropped webcam overlay. Google Vids teaching slides use their own fixed 1280x720 frame (see "Teaching Slides for Google Vids").

Olly crops his screen recordings to the centre of the slide. **Every slide's content must sit inside one 820px-wide centre column**, the same as `how-to-attract-a-committed-relationship.html` (`.step-inner{ max-width:820px }`). That includes the title slide, worksheet slides, example slides and path slide. Nothing wider: no 1000/1100/1280px containers, no inline `style="max-width:..."` overrides, no `translateX` shifts.

Proven overrides, added at the end of the `<style>` block and scoped to desktop so the existing mobile single-column rules still win:
```css
/* image+text step pages (meditation steps, anchoring) */
@media (min-width:821px){ .step-inner{ max-width:820px; grid-template-columns:300px 1fr; gap:44px; } }
.step-word{ white-space:normal; }   /* long titles like "Sense The Space Around You" wrap instead of overflowing */
/* worksheet pages */
@media (min-width:901px){ .step-inner--worksheet{ max-width:820px; grid-template-columns:280px 1fr; gap:44px; transform:none; } }
.worksheet{ width:280px; }
```
Square step images are 1024x1024 and show at 300px. Tall slide images (the emotional scale) are 9:16, ideally 1080x1920.

**Narrowing a column adds rows.** After narrowing, check every slide for vertical overflow too (the 24 emotion tags wrapped onto extra rows and fell off the bottom).

**Prompting an image generator: read `marketing\skills\skills_image-generator-prompts.md` first** (full rules: one copy-ready prompt per image, no text or symbols, file names, sizes per slot, checking results). Summary for a slide image: (Olly uses Gemini and attaches a reference): give the exact size and ratio, the slide palette hexes (background gradient #4B1466 -> #150818 -> #0A0510, text #FFFFFF / #E6DCF2, accents #E1A6FF -> #D946EF), a Poppins-style bold sans-serif, and "leave a margin on every side so no word touches the edge". When he uploads the previous output as the reference, the prompt only lists the changes plus "keep everything else the same". Check the result for words touching the edges before swapping it in.

---

## Process Checklist for a New Training

1. Confirm the **content** first (steps, wording, images available) — don't start building blind. If images aren't ready yet, use the placeholder pattern and tell Olly the expected filenames/folder.
2. Pick the **format**: one-step-per-screen scroll (default for "walk through N things"), single static slide (for an "at a glance" summary or About Page section), worksheet A4 pages (for anything representing a physical page to write on), or tick/cross comparison (for "this vs that").
3. Copy the relevant CSS/JS blocks from this file or directly from the nearest existing `.html` file — don't hand-roll new scroll-snap or arrow-drawing logic from scratch.
4. Create the sibling images folder (`<name> images/`) even before photos exist, and wire up `<img src>` to the expected final filenames with the placeholder fallback.
5. Build all slides, then do a pass for wording/casing consistency (see Gotchas — mixed casing and inconsistent phrasing between slides has come up repeatedly and should be checked proactively, not just when flagged).
6. Tell Olly the exact file path so he can open/refresh it, and the exact image folder + expected filenames so he knows what to drop in.
7. **If the content being edited is shared across multiple files, propagate the change to all of them, not just the one Olly is looking at.** The Creation Formula's step titles/body copy live in three places — `creation-model-training.html` (detailed per-step slides), `creation-model-overview.html` (one-row summary), and `program-vs-alone.html` (embeds the same 6 step slides) — plus the training's own name ("The Model for Creation" → "The Creation Formula", 2026-07-24). When wording or naming changes in one, check the other two before calling the edit done, rather than waiting to be asked separately for each file.
8. **A summary/overview slide's captions must match the detailed training page's body text verbatim, not a shorter paraphrase.** Corrected 2026-07-24: `creation-model-overview.html`'s captions had drifted into their own shorter wording; Olly asked for them to "better match the points from" the training page, and the fix was copying the exact body-copy sentences across rather than re-summarizing them.
9. **When Olly renames a training ("this file is now called X"), do all three of these, not just the visible text:** (a) rename the actual `.html` file, (b) update the `<title>` tag and any `<h1>`/intro heading text, (c) grep the whole `training/` folder for the old filename and update every cross-reference (this skill file has needed it three times so far — `choose-your-intention.html` → `choose-your-creation.html`, `meditation-steps.html` → `how-to-do-the-meditation.html`, `self-regulation.html` → `how-to-maintain-the-belief.html`). Renaming only the title and leaving the filename stale breaks the file link you give Olly.
10. **Before acting on any "move/delete/swap step N" instruction, re-grep the current `step-number` values first — never rely on numbering from earlier in the conversation.** Steps get inserted, deleted, and swapped constantly in a single editing session, so "step 3" can refer to a different section than it did two edits ago. Pattern that worked reliably throughout this session: `grep -n 'data-title\|step-number">' file.html` immediately before every renumber/reorder/delete request, then edit off what's actually in the file, then renumber everything after the change point and fix the `progress-label` count.
11. **Before enlarging any font size, compute the height/width budget by hand first — don't enlarge and wait to be told it overflowed.** This was the single most repeated correction across the `before-vs-after.html` build (six-plus rounds of "too small" → enlarge → "now it's overflowing" → shrink). The reliable pattern: total up (label height + margins) + (image height + margins) + (line-height × line-count for the text) + (any trailing element), compare against the actual available canvas/section height, and only then pick a font-size — leave a visible buffer (~15–20% spare), not an exact fit.
12. **When a request is for mobile/thumbnail legibility, default to fewer and bigger, not more and smaller.** This session moved from a 6-bullet list per side → 2 bullets → 1 combined sentence → a single word, and each cut made the page more legible, not less informative in the ways that mattered for a video thumbnail. If Olly says text is "too small to read on mobile," the fix is usually to cut content, not just shrink-to-fit the existing content.
13. **A JS "auto-fit" script that measures text and computes a font-size at runtime feels safer than it is — prefer a fixed, hand-computed size with the arithmetic left in a comment.** An auto-fit pass (canvas `measureText`) was built and used successfully once, then abandoned a few edits later in favour of plain fixed px values, because every subsequent wording change silently changed the computed size in ways that were hard to predict or debug. Fixed sizes with a documented budget are easier to reason about and re-verify by hand.
14. **For "make X the same visual size as Y" between two different-length labels, scale font-size by character-count ratio, then align on a shared centre-line (`transform:translate(-50%,-50%)`), not a shared `top`.** See the new Fixed-size Screenshot Canvas variant above for the full worked example.
15. **When a spacing/size change is negotiated across many turns as a relative delta ("5px more", "10% bigger", "knock it down 10px"), always compute the new absolute value from the value currently in the file, not from the original or from memory.** Re-read the live rule before each new delta — this was done reliably throughout the `belief-quiz-optin.html` mobile-polish session by grepping the current value immediately before every edit, the same discipline as rule 10's step-number re-grep.
16. **"Npx padding/gap from X" and "move it Npx" are relative to where it is now, not an absolute value.** Corrected 2026-10-05: "have 10px padding from the RHS" was set as `right:10px`, which moved the webcam box *right*. Olly meant 10px *more* space (`24px → 34px`). For `position:fixed`, a bigger `right` moves the element left. If the direction is unclear, say which way it will move before editing.
17. **Olly dictates by voice, so read garbled words against what's on screen and say how you read them.** "remove the So we're at the top of every page" = the "Creation:" line, "recognize that title" = capitalise it, "shorts in brackets" = "(Thoughts)". Make the most likely edit and name the interpretation in the reply. Only ask first when two readings produce clearly different output (e.g. "write all the answers in the present tense" = add an instruction vs rewrite the examples; asking was right there).
18. **Do the single literal edit asked for, then flag related leftovers rather than silently changing them.** This worked well on 2026-10-05: each reply listed the stale bits still on the page (old money examples, "conditions" wording, mismatched example lists) and Olly picked them off one by one. Don't bundle unrequested copy rewrites into the edit.
19. **Never run the file edit and the Artifact publish as parallel tool calls**, because the publish can read the file before the edit lands. Edit first, then publish in the next call. (Olly's standing rule: once a preview link exists, republish after every edit without asking.) Safe exception: a publish carrying its own `edits` on the scratchpad preview copy, sent alongside a `sed` on the real file, since they touch different files.
20. **A layout fix requested for "the trainings" means every slide of every training, with no exceptions left for later.** On 2026-10-21 the 820px fix skipped training 2's title slide (inline `max-width:1000px`) "in case the long title broke", and Olly had to come back: "I thought you did that already." Before saying it's done, grep each file for `max-width:` values above 820, inline `style=` overrides and `translateX`. If one slide can't comply as-is, fix it a safer way (e.g. let the title script shrink the font) rather than leaving it wide.
21. **Use Olly's dictated copy word for word.** Only tidy punctuation (a dash separator becomes a comma, add a closing full stop) and say what was tidied. "For step 1 / step 2" right after a parts list means that part's line on the Three Parts slide, not step slide 1.
22. **When content is too tall for the slide, make it smaller; don't vertically centre it.** Centring an overflowing block clips it at the top and the bottom (Olly: "that's cut them off more", reverted). Top-aligned with less zoom is the fix.
23. **When Olly asks for links, list every training in order with its full title, slide count and URL.** Skip the ones he records himself (the meditation, 2026-11-23). He works through them while recording.
24. **Lead-magnet (free) trainings give away the *what* and the *why*, never the *how*.** On 2026-10-23 Olly cut the how-to steps (find-your-resonance worksheet, Slow Down / Focus / Feel, anchoring) from the free training: "I don't want to give away the farm." End with a "picture this" moment you talk them through while the video keeps playing (no pausing, no worksheet), then a gentle pitch of the program, not more steps.
25. **Recorded slides never get clickable buttons.** Viewers can't click a video. The last slide says "Find out more in the description ↓" as plain text (no pill or button styling), and Olly talks over it.
26. **Every title is an inverted pyramid, including `h2` slide titles, and never ends on a lone word.** "Inside The Heart Attractor / Program" was rejected ("one word on the second line"). Fixes, in order: put it on one line (the `data-lines` script shrinks it to fit), or hand-set `data-lines="widest line|narrower|narrowest"` (works on `h2` too), or reword. A one-line subheading under a title must be narrower than the title (smaller font + nowrap).
27. **Photo frames must scale with the screen height** (`width:min(clamp(...), 26vh)`, wide frames `56vh`). Test every framed slide at a 640px slide height in headless Edge; on short laptop screens the frame plus title spilled into the slide above.
28. **When Olly says "write it better", rewrite it shorter and plainer, keep his meaning and confirm placement.** His long line became title "See Love Through This Lens" + one short line. When he dictates exact copy, use it word for word (rule 21) and only tidy dashes/punctuation, saying what you tidied.
29. **Garbled dictation: make the most likely edit and say how you read it** ("in attract the relationship" → "to attract the relationship"), as in rule 17.

---

## Gotchas Log (read before repeating any of these)

- **`.furn` has `fill:none`, so a `fill=` attribute on a furniture shape is ignored.** Use `style="fill:#efe6fa"`. This is why the sofa came out see-through.
- **A glow drawn before an opaque shape disappears under it.** The "melt" spread glow vanished under the white t-shirt fill. Draw glows inside the same layer, after the fill and before the symbol (`torso(chest)` adds `chest` last).
- **`tools/shot.js` writing to `$TEMP` silently produced nothing.** Write screenshots with forward slashes to `training/_shots/` (2026-12-06 rule: stay inside AI OS; this replaces the old "scratchpad path" advice).
- **Arrow/SVG z-index**: any arrow or connector SVG drawn over photos must have a higher `z-index` than the photo card, or its tip renders invisibly underneath. Always check this first if an arrowhead "disappears."
- **Don't hand-guess curve/arrow coordinates** — measure real element positions with `getBoundingClientRect()` in JS instead. Every hand-guessed attempt needed multiple rounds of correction; the JS-measured version worked first time.
- **Worksheet content is black**, not brand colors — colored handwriting looked wrong once actually rendered.
- **`justify-content:flex-start` on tall aspect-ratio cards** — anything using `aspect-ratio` to force a fixed shape (like the A4 worksheet) will vertically center its content by default if you leave `justify-content:center`; pin to `flex-start` for anything meant to read top-down like a page.
- **Casing/phrasing consistency across slides** — check title casing (sentence case vs Title Case) and phrasing patterns (e.g. "At the Gym" vs "Gym") are consistent across all slides in one training before considering it done, don't wait to be asked.
- **`onerror` placeholder swap is mandatory** on every `<img>` in these pages — never ship an `<img>` tag without it, since images are routinely added after the page is built.
- **Read the actual image file before trusting its content** — a photo Olly said was "the right one" for a slide still had an unrelated watermark badge baked in from a previous asset; always `Read` the PNG directly if there's any doubt.
- **Ragged/unbalanced line wraps in body copy** — a two-line sentence that breaks into one long line + one short trailing line reads as visually unbalanced. Fix with `text-wrap:balance` on `.step-body` (now the default in the Standard image+text step layout above) rather than manually inserting `<br>` tags or fiddling with `max-width`.
- **Shared content lives in more than one file** — the Creation Formula's wording exists in `creation-model-training.html`, `creation-model-overview.html`, and embedded again in `program-vs-alone.html`. A rename or wording correction made in one place is not "done" until checked against the other two — see Process Checklist step 7.
- **Images arrive with arbitrary filenames, not the `Step N.png` convention** — Olly has dropped in files named things like `New Step.png`, `Top Slide Image.png`, and `Meditation Steps Images (8).png`. Don't rename his files to fit the convention; just point the `<img src>` at whatever the actual filename is. Always confirm the exact name (`ls`/`Read` the folder) rather than assuming it matches the pattern used elsewhere in the same page.
- **Renumbering after an insert/delete/reorder has three parts, not one** — (1) the individual `step-number` div values for every section after the change point, (2) the total slide count text in `progress-label` (e.g. `Step 1 / 7`), (3) any `step-word`/label that referenced a since-removed sibling slide (e.g. "Intention 1" needed to revert to plain "Intention" once "Intention 2" was deleted). Missing any one of the three leaves the page in a half-updated state that looks fine until Olly scrolls further.
- **A single-row CSS Grid does not stretch to fill its container by default** — `align-items:stretch` (the default) has nothing to stretch *into* unless the grid's row track is sized to fill the space, e.g. `grid-template-rows:1fr`. Without it, the row silently auto-sizes to content height, and anything relying on the row being "full height" (vertical centering, `flex:1` children) quietly does nothing. Check this first if vertical centering "isn't working" inside a grid.
- **Shifting a whole title+content group to dodge one hazard zone can create a collision in a different zone** — moving an entire column outward to clear the centre play button also pushed its title further into the top-right corner menu. Only shift the specific colliding sub-element, never the whole parent.
- **Mobile embed overlays (play button, "⋯" menu) render bigger than their desktop preview equivalents** — build extra safe-zone clearance beyond what looks necessary when only checking on a desktop browser; confirm on an actual mobile screenshot before calling clearance "done."
- **Pure/neon primary colors (`#FF0000`, `#00FF00`) read as alarm/highlighter colors, not "vivid brand color"** — when asked for a color that "pops," land on a softened-but-saturated version (e.g. `#F03A47`, `#2ECC71`) as the default, and only push toward the pure primary if explicitly asked for "the reddest/most alarm-style red there is."
- **Artifact previews can't load local `C:\...` image paths** — a training page with local sibling images will show broken placeholders when published as-is for preview. For classroom-style multi-image trainings (photos dropped in after the fact), build a throwaway base64-inlined copy in the scratchpad folder for previewing, and never inline images into the real training file itself. **This does NOT apply to the Full-Screen VSL variant** — see that variant's own "live image embedding" note for the different, deliberate workflow used there.
- **NEVER put `overflow:hidden` on a container holding real body text, especially combined with a fixed/min-height** — this silently truncated a real sentence mid-word in `about-page-video.html` with no visual warning. Fine on image/media crop boxes; never on a text stack. See the Full-Screen VSL variant for the full incident.
- **`object-position` Y-axis direction is easy to get backwards** — `0%` shows the top of the *source* image (crops the bottom); `100%` shows the bottom of the source (crops the top). Confused multiple times in one session; always state which edge of the source should be visible before picking a direction to nudge.
- **A box using `aspect-ratio` to derive one dimension must never also have that same dimension independently clamped** (e.g. `width` + `aspect-ratio` + a separate `max-height`) — the browser will derive the *other* dimension from whichever constraint is smaller, silently shrinking the box to something that doesn't match either intended size. Let one dimension drive, never both.
- **A dense screenshot's legibility is a display-SIZE problem, not a crop-mode problem** — switching `object-fit:cover`→`contain` stops cropping but doesn't make small text bigger. If told a screenshot is unreadable, resize the box first.
- **`display:block` per-line spans + a trailing `<br>` after each = doubled gap, and margin/line-height tweaks won't visibly fix it** — the bug is structural duplication, not a spacing value; delete the redundant `<br>`s instead of chasing it with more spacing changes.
- **A heading's unset default `margin-top` silently wins CSS margin-collapsing against a sibling's `margin-bottom` above it** — collapsed margins take the larger value, not the sum. Zero out `margin-top` explicitly on any heading before tuning the spacing above it.
- **`&nbsp;`-gluing a multi-word phrase into one unbreakable run to force a single line will break mid-word instead of wrapping, the moment it doesn't fit a narrower viewport.** Build separate desktop/mobile markup for different line groupings; never one forced-nowrap string meant to serve both.
- **A block element with `max-width` set narrower than its container does not centre itself from an ancestor's `text-align:center` alone** — `text-align` only centres inline content. Pair any narrowed block with explicit `margin-left:auto; margin-right:auto`.
- **Hand-counted character-count line-break budgets are fragile for real body copy** — measure actual rendered word widths with a canvas at runtime and pack lines by a strictly-decreasing width budget instead of estimating from character counts.
- **Never export an About Page tile with a hard-coded clip height (e.g. 1400×790)** — the safe canvas is each section's own natural `boundingBox().height`; a fixed clip silently cut a card off with 6px of bottom margin left. Screenshot the element directly and measure against a proven-good section instead.
- **"Even margins" must be verified with an actual pixel bounding-box measurement (Python/PIL near-white scan), not eyeballed from a screenshot** — a double-centered card (its own `max-width` narrower than its frame's padded content box) produced visibly uneven left/right vs top/bottom margins that looked "close enough" until measured.
- **A card narrower than its frame's content box double-centers** — set the card to `max-width:none; width:100%;` so only the frame's own padding creates the margin, not two nested centering gaps.
- **Title Case every slide title, even when Olly types it in lower case.** "Choose your symbol", "What is your intention?" and "What emotions will you feel?" all became "Choose Your Symbol", "What Is Your Intention?", "What Emotions Will You Feel?" (every word capitalised, including "To"/"It"). He had to ask once on 2026-10-05. Apply it automatically and update the matching `data-title` too.
- **Rebuilding an old training for Heart Attractor: grep for every pre-pivot leftover before handing it over.** Check for the old brand name ("Heart Creator"), money/business/job/healing examples, "Creation:" lines, "Elevated Emotion" and orange colours. Each of these surfaced one at a time in the 2026-10-05 session.
- **First-slide titles always use the reverse pyramid** (Olly, 2026-10-19: "that inverse pyramid rule that we always have"): the top line is the widest and each line below is narrower. Use the canvas-packing `buildTitlePyramid()` in `how-to-attract-a-committed-relationship.html` (it targets `h1.step-title`), and copy it verbatim into new trainings.
- **A base64 preview copy can blow the 16MB Artifact limit.** Training 1's full-size images inlined to ~25MB. When that happens, `read` the live artifact (it already holds compressed images), copy the saved HTML, strip the service's wrapper first line (`<!doctype html><html><head><meta charset=utf8>...`) and trailing `</body></html>`, apply the edit to that copy and publish it. Make the same edit to the real file, keeping relative image paths.
- **When Olly overwrites an image under the same file name, the preview still holds the old base64.** Rebuild the preview copy and republish. When his new file has a different name or extension (`Step 2.png` -> `Step 2.jpg`, `Sensing Space.jpg` instead of the suggested name), point the `src` and placeholder text at the real name; don't ask him to rename it.
- **Generated images: follow `marketing\skills\skills_image-generator-prompts.md`.** Olly names files himself; keep his names and point the `src` at them. Check every image for stray text (Gemini added "NO NEW MESSAGES" to a phone screen and readable book titles).
- **A frame that holds a wide image (graphs, split scenes) uses `.photo-frame--wide` (16:9)**; portrait photos use the 3:4 `.photo-frame`.
- **Python `%` string formatting breaks on CSS containing `%`** (`50%`, `100%`). Build HTML with concatenation or f-strings and doubled braces (2026-11-23, build_worksheets.py).
- **Republishing a slideshow to an artifact made in an earlier conversation is refused until it has been read.** A refused publish counts as the read. Diff the live version against yours, then resend the same file (2026-11-23: two resends were needed).
- **"Text is cut off" may be browser zoom.** The 2026-10-05 report turned out to be Olly zoomed in. Ask whether the page is zoomed (Ctrl+0 resets it) before changing layout for a clipping report.

- **2026-12-03: `shot.js PAGE?all` fails on a local file** (path.resolve turns the query into part of the path). Make a copy with `<script>window.VSL_Q="?all"</script>` after `<head>` in the scratchpad and shoot that with `FULL=1`, then crop the tall PNG to the slides you need.
- **2026-12-07: a CSS animation on an element overrides its `transform` attribute.** The DSR tension knot (`class="tense"` + `transform="translate(...)"`) drew in the top-left corner. Put the position on an outer `<g transform>` and the animated class on an inner `<g>`.
- **2026-12-07: exercise sheets switch animations off,** so anything that animates away on the slide (the `.loosen` knot) shows in the PDF. Hide it in the sheet's CSS (`.page .loosen { display:none; }`).
- **2026-12-07: new artifacts get a default base style** (a "live page had a base style" warning). The deck's own CSS overrides it; mention it and leave it.
---

- **2026-11-29: a rejected Bash call still ran.** Olly rejected a python edit that cut 5 slides from the builder, but the file had already been rewritten (the rebuild showed 10 slides). After any rejected or interrupted edit, check the file (rebuild and count slides) before carrying on, and put back anything it removed.

## Changelog

**2026-08-30 — Post-session feedback review (about-page-tiles.html — headline/image resize + real-screenshot swaps across all 5 tiles)**
- New Variant section additions (static product tile export): documented the correct export-height rule (natural `boundingBox().height`, never a fixed clip — a fixed 790px clip cut a card off with 6px of bottom margin left, caught only after measuring the exported PNG's actual content bounding box in Python/PIL); the headline-vs-image tradeoff when matching one section's headline size to another (a longer headline eats more of the shared height budget, so the image frame must narrow to compensate — verified iteratively via `boundingBox()` measurement, not guessed); the double-centering bug (`.apt-skool-card`'s own `max-width` narrower than its frame's padded content box produces uneven margins) and its fix (`max-width:none; width:100%`); the correct approach for swapping in a real "whole card" screenshot (photo+text baked into one image) — replace the entire card's content with a single `<img>`, not just the photo slot's `src`, or the live-built text renders duplicated underneath; the `data-manual-break` attribute pattern for opting one headline out of the auto-packer to hand-place a specific line break; and the right-click-save-image workaround for handing over a real downloadable PNG through the Artifact sandbox (data-URI `<img>`, no `<a download>` or script-driven save).
- Gotchas Log: added four entries condensing the fixed-clip-height bug, the measure-don't-eyeball-margins rule, and the double-centering card fix into scannable form.
- No rules removed — all additions this round extend the existing static-tile-export variant (added 2026-08-28) with lessons from actually resizing and re-exporting all 5 shipped tiles this session, none of which contradicted the prior entry.

**2026-08-28 — Post-session feedback review (about-page-tiles.html; scope note re: this session's other files)**
- New Variant added: **static "product tile" export for a Skool About Page** (`about-page-tiles.html`) — a single flat headline+screenshot image per section, using two new framing components: `.apt-hero-frame` (dark browser-window mockup) for the custom tool's own screenshots, and `.apt-skool-page-frame`/`.apt-skool-card` (light, pixel-matched to real Skool card UI) for screenshots of Skool's own product.
- Documented the purple spotlight glow as the **default** styling on both new frame classes — Olly's explicit instruction ("make that the default for all about page images") after seeing it once, not a per-section ask.
- Documented the Skool-crop-avoidance default: `transform:scale(0.81)` on the inner `.apt-wrap` (not the outer canvas or frame padding) before any flat export, scaling down further for unusually wide source content — found after a section built to exactly fill its frame lost content at the top on actual Skool upload.
- Documented the native-resolution-vs-upscale-blur lesson: "make it look exactly like the real thing, for transparency" meant source a real full-resolution screenshot, not refine an upscaled mockup — a section built from a 4x-upscaled reference read as visibly blurry and was rebuilt from a fresh real screenshot.
- Documented the Playwright/Chromium screenshot workflow (scratchpad install, fixed-viewport script) as the reliable method for capturing a real screenshot of the tool/training page itself for reuse in another asset.
- **Scope note**: most of this session's other corrections (reverse-pyramid packing bugs on `belief-quiz.html`, Cloudflare Worker secret-naming debug, the full `build-your-meditation.html` interactive-tool build) happened on files outside `training/` — those lessons were judged not to belong in this file's scope (standalone training/VSL pages specifically) and were left undocumented here; flag to Olly if a dedicated skill file for `website/sections/` and `funnel/sections/` general page-building patterns would be useful, since several of this session's bugs (double-run text measurement, `offsetWidth` vs `getBoundingClientRect()` under `transform`) would recur there too.
- No rules removed — all additions this round.

**2026-08-25 — Post-session feedback review (regulate.html, rewrite.html, running-worksheet pattern)**
- New Variant section: added a "running worksheet page across linked modules" sub-variant (Rewrite → Remember → Relive continuity), documenting the `flex:1`/top-anchored-band structure and the filled-vs-`.ws-section--pending` styling.
- New Variant section: added the `object-position:center 30%` default for photographed people (was `center top`, which repeatedly cropped subjects out).
- New Variant section: documented two real structural bugs found this session that looked like "spacing isn't responding" but weren't spacing problems at all — (1) `display:block` line spans plus a redundant trailing `<br>` doubling the gap, and (2) an `<h1>`'s unset default `margin-top` winning CSS margin-collapsing against a sibling's `margin-bottom`. Both cost multiple rounds of "still not moving" before the actual structural cause was found; documented explicitly so margin/line-height values aren't re-tuned against a structural bug again.
- New Variant section: documented the `&nbsp;`-gluing mid-word-break bug (forcing a phrase onto one line for desktop broke it mid-word on mobile with no natural wrap point) and its fix — separate desktop/mobile markup, never one forced-nowrap string for both.
- New Variant section: documented the canvas-text-measurement reverse-pyramid technique (pack real-measured words into lines with each line's budget set to the previous line's actual achieved width) as the reliable replacement for hand-counted character breakpoints, which is what caused the mid-word-break bug in the first place.
- New Variant section: documented that a JS/CSS-narrowed block element needs explicit `margin:auto` to actually centre — an ancestor's `text-align:center` alone doesn't center a block box, only inline content.
- Process Checklist: added rule 15 — compute relative spacing/size deltas ("5px more", "10% bigger") from the value currently in the file, re-read fresh each time, same discipline as rule 10.
- Gotchas Log: added five entries condensing the structural bugs above into scannable form.
- No rules removed — all additions this round; none of this session's corrections overrode standing guidance, they extended it with previously-undocumented failure modes.

**2026-08-17/18 — New Variant: Full-Screen VSL / Talking-Head Slide; two new trainings built (about-page-video.html, the-attraction-formula.html)**
- Existing Trainings table: added both files, noting the new format and that `the-attraction-formula.html` was built by copying the finalized CSS/JS from `about-page-video.html` verbatim rather than re-deriving.
- New Variant added: **Full-Screen VSL / Talking-Head Slide** — a webcam-box + image/badge/headline/body-stack split, built for Skool About Page video scripts. This was the most-corrected build in this file's history; the variant documents six repeated, real mistakes so they aren't relearned:
  1. **Content-sized grid columns don't center themselves** — `justify-content:center` on the grid container (not padding) is required to center a content-sized (non-`1fr`) two-column block; a one-sided padding "nudge" caused three separate rounds of "gutters still off by 100+px" before this was found.
  2. **A box must not have both an `aspect-ratio`-derived dimension AND an independent clamp on that same dimension** — caused an image box to collapse to 197×107px (sizing off a tiny clamped height instead of the column).
  3. **`object-position` Y-axis direction was repeatedly reversed** — 0%=top-of-source-visible/crop-bottom, 100%=bottom-of-source-visible/crop-top. Documented explicitly after several "wrong direction" corrections in a row.
  4. **`overflow:hidden` on a text container is a severe, silent bug class** — real body copy got clipped mid-word with no warning when combined with a fixed/min-height meant to align two columns' bottom edges. New hard rule: never `overflow:hidden` a text stack, only image/media crop boxes.
  5. **Legibility of a dense screenshot is a size problem, not a crop-mode problem** — `object-fit:contain` alone doesn't fix a screenshot's small text; the box needs to be bigger.
  6. **Don't chase image sizing back and forth solving one narrow constraint at a time** — this session's image width swung 65%→100%→45%→55%→70%→80% because each round solved a different isolated problem (overflow, then alignment) by using size as the release valve instead of picking one deliberate proportion.
- Also documented: `data-title` duplication after a slide reorder (two sections both ended up `data-title="CTA"`, causing edits to land on the wrong slide twice) — extends Process Checklist rule 10's step-number-regrep guidance to cover `data-title` too; the "slide N" ambiguity between on-screen step-number and raw file order; and a **deliberate, documented exception** to the existing "never inline images into the real training file" rule — for this VSL variant specifically, where Olly pastes real reference photos directly in chat mid-build and wants them live in the same published Artifact immediately, base64-embedding into the real file (resizing/compressing first if the source is large, given the Artifact's 16MB total cap) is the correct workflow, not a violation of the older rule, which still stands for classroom-style trainings with photos dropped in after the fact.
- Gotchas Log: added five entries condensing the above into scannable "never do this" form, plus a note that the existing Artifact-can't-load-local-images gotcha does NOT apply to the new VSL variant's live-embedding workflow.
- No rules removed — the base64-embedding change is an explicit, scoped exception for one variant, not an override of the existing rule for the other trainings in this folder.

**2026-08-14 — New training: how-to-do-the-heart-activation-meditation.html**
- Existing Trainings table: added this file, noted it supersedes `how-to-do-the-meditation.html` for new leads without deleting the old one (that page is part of the pre-pivot Creation Formula path, left as-is).
- Built for the Heart Attractor pivot as a companion to the rewritten `/meditation-access` funnel page (`funnel/sections/meditation-access.html`) — 5 numbered steps (Heart Awareness, Inhale, Pause, Exhale, Settle) match that page's copy exactly, plus a 6th "Remember" step and an intro slide with the outcome statement.
- **Hero title on the intro slide needed independent per-line font-sizing, not a single shared clamp.** First pass gave both lines one `.intro-title` clamp sized for the *shorter* line ("How To Do It"), then forced `white-space:nowrap` on the longer line ("Heart Activation Meditation") without shrinking it — this overflowed the viewport badly (see screenshot feedback: "what's going on here?"). Fix: two separate span classes (`.intro-title-line1`, `.intro-title-line2`), each with `white-space:nowrap` and its own `clamp()`, hand-computed against the intro slide's actual container width so the longer line's max font-size is capped low enough to always fit on one line. When two lines need to end up visually matched in size (Olly's later ask — "both those two lines need to be the same font size"), set both spans' clamp to the *same* values, still capped to the longer line's fit-budget — don't just reuse the shorter line's larger budget for both, it will overflow again.
- **Personal intro slide ("Hey! I'm Olly") uses the numbered-step image+text layout, not the centered intro-slide pattern**, once an image was added — Olly first asked for the slide with just text (built centered, matching the main intro slide), then asked to add the "Hey" image, which meant switching to `.step-inner`/`.step-imgwrap`/`.step-text` (no step-number) rather than trying to fit an image into the centered pattern. If a text-only "personal greeting" slide is asked for again before an image exists, build it centered first — the image request converts it to the standard image+text layout.
- Numbered-step body text alignment: first attempt nested title+body in a flex column (`.step-heading-body`) to fix body text sitting flush under the number instead of under the title — this changed the title's own position too, which Olly hadn't asked for ("you changed the alignment of the title... It's the body text that needed better spacing"). Reverted to the original flex row (number + title inline, `white-space:nowrap` on title) with `step-body` as a plain sibling below, unindented — this matches the older `how-to-do-the-meditation.html` layout exactly and is the one Olly confirmed correct by screenshot. **Don't indent step-body under the title as a "fix" unless explicitly asked** — the flush-left-under-the-number layout is the established pattern across this folder's trainings.
- Iterative copy trims on this training's step bodies (e.g. cutting "This is the space you'll be breathing into.", cutting/re-adding the "one thousand and..." counting phrase, "Repeat the cycle for as long as feels good." → "Repeat the cycle.") were all small one-line edits — no new pattern here, just noting the step bodies on this page went through several rounds and are considered final as of this entry.
- New sibling images folder: `how to do the heart activation meditation images/` (note: at time of writing this contains `HAM Default.png` used for steps 1/3/5, `HAM Inhale.jpg`/`HAM Exhale.jpg` for steps 2/4, `Remember.png` for step 6, `Hey.JPG` for the personal intro slide — filenames don't follow the `Step N.png` convention, confirmed actual names via `ls` before wiring rather than assuming).

**2026-08-06 — identity-shift.html scaled back to a single identity line ("for now")**
- Olly's own words: "for now, I want to go with just getting them to add the line at the identity level that best links to their outcome." Confirmed via clarifying question that this meant dropping Characteristics entirely and the Visualize/Act As If/Reinforce steps too, not just trimming the worksheet content — the whole training is now 4 slides: intro, one instruction slide (write "I am someone who…" on the back of the worksheet, tied back to the front-page outcome), and 2 worked examples showing just that one line.
- Removed from the HTML: `.ws-characteristics-heading`, `.ws-word-tags`, `.download-card`/`.download-icon`/`.download-text`, and `.example-tags` CSS (all now-dead, no longer referenced in markup) — don't re-add speculatively; re-add only if Olly asks to bring Characteristics back.
- `.worksheet--back` changed from `justify-content:flex-start` to `center`, and `.ws-identity-statement` lost its dashed bottom-border (that border existed to separate it from the Characteristics section below, which no longer exists) and got a bigger font-size (12.5px → 15px) since it's now the only thing on the card.
- **This is explicitly a "for now" scope cut, not a rejection of the fuller model** — the Fred Dodson research (his 4-stage Identity Shift Method: Define → Visualize → Act As If → Reinforce) and the fuller build are preserved in the changelog entries directly below this one, and `pdfs/characteristics-ideas-list-source.md` is left in place unused. If Olly asks to "add the rest back" or "bring back Characteristics," that's what he means — restore from the entries below rather than rebuilding from scratch.

**2026-08-06 — New training: identity-shift.html**
- Existing Trainings table: added `identity-shift.html`.
- New optional/extra-step training, additional to the core Classroom path (Create Your Outcome → How To Do The Meditation → How To Maintain The Belief) — recommended for people finding a lot of internal resistance to their new reality. Built from the "benefits/hook slide" pattern (intro explaining who this is for) plus a new worksheet variant: `.worksheet--back` represents the **physical back of the same Create Your Outcome page** (Olly's explicit direction — "add it to the back of the worksheet," not a new page), so it's a full separate `.worksheet` card with no intention/emotion diagram at all, just a small "(Creation) — back of page" label, a centered "Characteristics" heading, and a word-tag list filling the card. Don't reuse the earlier footer-strip approach (`.ws-characteristics` as a bottom addition to the existing front-of-page card) — that was tried first and explicitly replaced.
- **Characteristics = single words/short labels, not sentences.** Corrected 2026-08-06 after the first build used full descriptive sentences per item (e.g. "Makes decisions from confidence, not fear") — Olly's actual model is short identity-trait words/labels (Confident, Wealthy, Entrepreneur, Good With People). These break into three flavors that all count: **trait adjectives** (Confident, Calm, Magnetic), **skill/capability labels** (Good With People, Great With Money), and **identity/role or state labels** (Entrepreneur, Wealthy, Financially Free) — don't over-narrow "characteristics" to personality traits only. Implemented with a new `.ws-word-tags` pill-tag layout (reusing the `.example-tags` pill pattern already used elsewhere for hint chips) instead of the numbered `.ws-list` sentence format. 2 worked examples included (Financial Abundance, New Relationship), both using this word/label style.
- **Restructured around one Identity Statement, not just a characteristics list.** Olly flagged that a flat list of trait words without an anchor felt confusing — likely to confuse clients too. Researched Fred Dodson's Identity Shift Method (WebSearch, not prior knowledge — see sources cited in-conversation) for a second opinion: Dodson's actual model is a single identity sentence ("I am a runner," not a long adjective list) reinforced by Act As If behavior, not a big characteristics worksheet. Landed on a middle ground: worksheet back-of-page now leads with one **Identity Statement** sentence ("I am someone who…", new `.ws-identity-statement` element, dashed-border-bottom above the Characteristics heading) with the word-tag Characteristics list underneath it as supporting evidence for that sentence, not the main event.
- **Embodiment sequence reordered: visualize before you act, not the other way round.** Explicit correction from Olly — the original single "Embody It Daily" slide only covered meditation. Split into two slides in this order: (2) **Visualize** — feel the identity during the daily meditation, before trying to change any daytime behavior; (3) **Act As If** — carry it into small daytime moments/decisions only after the meditation step. Don't collapse these back into one slide or reverse the order — the sequencing itself was the correction, not just the content.
- **Full rebuild to explicitly follow Fred Dodson's 4-stage Identity Shift Method, numbered 1–4.** Olly asked for "the full step by step approach following Fred Dodson's approach... taking into account what they have now in terms of their creation." Final structure: **Step 1 Define** (identity statement + characteristics, now explicitly framed as continuing from the front-of-page Create Your Outcome worksheet — added an eyebrow badge "Continuing From Create Your Outcome" and a step-body line referencing the front page directly, so the training doesn't read as a disconnected new exercise), **Step 2 Visualize**, **Step 3 Act As If**, **Step 4 Reinforce** (new slide — the 4th Dodson pillar was missing before this pass; explains that repeated aligned action is what closes the resistance gap, and frames the whole thing as a repeating loop, not a one-off exercise). 7 slides total now (intro + 4 numbered steps + 2 examples).
- New companion asset: `pdfs/characteristics-ideas-list-source.md` — categorized prompt list (Mindset & Self-Talk, How They Carry Themselves, How They Speak, How They Treat Others, Daily Habits, Emotional Patterns, Identity Statements fill-in-the-blank) for Olly to design into a downloadable PDF referenced by the training's download-callout card. Follows the same "source content written by Claude, final design/export done by Olly" pattern as other PDF assets in this folder.
- No existing files' content changed — this was a net-new training, not a rename/rework.

**2026-08-06 — choose-your-creation.html renamed to create-your-outcome.html**
- Pure rename per rule 9: file renamed, `<title>` tag and intro `h1`/eyebrow slide updated to "Create Your Outcome". Per-step wording (Choose → Symbolize → Conditions → Feel, worked examples) deliberately left unchanged — Olly confirmed rename-only, no content rework.
- Cross-references fixed: this skill file's Existing Trainings table, the two prose mentions in the Worksheet variant section, and the copied-CSS comment in `how-to-do-the-meditation.html`. Historical changelog entries below that still say `choose-your-creation.html` were left as-is (they're a point-in-time record, same convention as prior renames).

**2026-08-01 — Post-session feedback review (before-vs-after.html build)**
- Existing Trainings table: added `before-vs-after.html`.
- New Variant added: **Fixed-size Screenshot Canvas (video-thumbnail slide)** — the first training page in this folder built as a single static export rather than a scrolling multi-slide page. Documents: fixed-px canvas with `overflow:hidden` instead of the scroll-snap machinery; screenshot instructions living in a CSS comment; safe zones for an embedded video player's play button (centre) and "⋯" menu (top-right corner), including the specific bug where shifting a whole title+content group to dodge the centre collision caused a new corner collision; the decision to abandon nested flex/grid centering for pixel-critical alignment requests in favour of absolute `position:absolute` + computed midpoint coordinates, after repeated "no, still not centred" corrections; the character-count-ratio + shared-centreline technique for making two different-length labels "look the same size"; and the base64-inlined-preview-copy workflow for local sibling images that Artifact can't reach.
- Process Checklist: added rules 11–14 — compute the font-size height/width budget by hand before enlarging (this was corrected 6+ times in one session before the rule was written down); default to fewer/bigger content over more/smaller when the goal is mobile legibility (list went from 6 bullets/side to a single word/side over the course of the build); prefer fixed hand-computed sizes over a JS auto-fit script once one was tried and found unpredictable across edits; the character-count-ratio + centreline technique cross-referenced from the new variant.
- Gotchas Log: added five entries — the single-row CSS Grid `align-items:stretch`-has-nothing-to-stretch-into bug; shifting a whole group to dodge one hazard zone creating a new collision elsewhere; mobile embed overlays rendering bigger than their desktop preview equivalent; pure/neon primary colors reading as alarm colors rather than "vivid brand color" (landed on `#F03A47`/`#2ECC71` as the tasteful-but-vivid default, reserving pure `#FF0000`/`#00FF00` for an explicit "give me the most alarm-style version" ask); and the Artifact-can't-reach-local-image-paths preview limitation.
- No rules removed — this session's corrections were all additions to patterns not previously covered (the fixed-canvas/screenshot format, mobile-overlay safe zones, and absolute-positioning-for-precision-alignment didn't exist in this file before), not overrides of prior scrolling-slide guidance.

**2026-07-26 — Post-session feedback review**
- Existing Trainings table: added `energetic-centres-explained.html` (built this session, standard image+text layout, no new variant needed).
- Existing Trainings table: three filenames corrected to their renamed versions — `meditation-steps.html` → `how-to-do-the-meditation.html`, `choose-your-intention.html` → `choose-your-creation.html`, `self-regulation.html` → `how-to-maintain-the-belief.html`. These were stale after Olly renamed the files and their on-page titles mid-session; this update also fixed the cross-references inside this skill file's own prose (previously still pointing at the old names in several places).
- Process Checklist: added rule 9 (renaming a training = rename the file + update title/heading + grep this skill file for stale cross-references, all three, not just the visible text) and rule 10 (re-grep current `step-number` values before acting on any "move/delete/swap step N" instruction — numbering shifted multiple times per training this session and edits were only reliable when grepped fresh each time rather than trusted from memory).
- New Variant added: **Benefits/hook slide** ("If you join X you will..."), built for `creation-model-training.html`. Documented the final proven CSS plus the three corrections it took to get there (headline must sit above the whole block, not in the text column; force it to one line rather than assuming a big display size fits; benefits are icon+description only, no title layer — a title layer was added then explicitly removed). Also captured the "scale every dimension together" resizing rule from this build.
- Gotchas Log: added two entries — images arriving with arbitrary filenames (`New Step.png`, `Top Slide Image.png`) rather than the `Step N.png` convention, and the three-part renumbering checklist (step-number values, progress-label count, and any label text that referenced a since-deleted sibling slide like "Intention 1"/"Intention 2").
- No rules removed — all additions/corrections this round, no prior guidance was overridden.

**2026-07-24 — Post-session feedback review**
- Training rename: "The Model for Creation" → "The Creation Formula" across `creation-model-training.html` and `creation-model-overview.html`. Existing Trainings table updated to match, with a note that the same step content is also embedded in `program-vs-alone.html`.
- Process Checklist: added rule 7 (propagate shared-content changes to every file that embeds that content, not just the one being looked at) and rule 8 (overview/summary captions must match the detailed page's body text verbatim, not a paraphrase) — both written after Olly had to separately ask for the overview page's captions to be brought back in line with the training page's wording, which should have been done proactively as part of the same edit.
- Standard image+text step layout CSS: added `text-wrap:balance` to `.step-body` by default, after a ragged one-long-line/one-short-line wrap was flagged as poorly aligned on `choose-your-creation.html`. Added to the Gotchas Log as the default fix for this instead of manual `<br>`/`max-width` tweaks.
- No rules removed — these are additions/sharpenings of the existing Process Checklist and Gotchas Log, not overrides of prior guidance.

**2026-10-05 — Post-session feedback review (choose-your-relationship.html, purple relationship rebuild of create-your-outcome.html)**
- Existing Trainings table: added `choose-your-relationship.html`. File & Folder Conventions: fixed stale `heartcreator/training/` path to `heartattractor/training/`.
- Palette & Fonts: added the **Heart Attractor purple palette** as the default for new/rebuilt trainings (Olly asked for the ad-generator branding). Marked navy/orange as pre-pivot (kept for the older pages, not removed).
- Worksheet variant: added the "Heart Attractor relationship worksheet" section. It covers relationship-only scope (no Choose step, no "Creation:" line), the default 'R' symbol, "Intention"/"Emotions" headings without (Thoughts)/(Feelings), the "My intention is that…" and "The emotions I would feel are…" sentence starters with present-tense items, actual emotions only, the empty right column on the Intention slide, "Example N" titles with no subtitle, and Amy-targeted examples using "partner". Each came from a specific edit Olly made this session.
- New section: fixed webcam placeholder pattern (`position:fixed` outside `.steps`, approved size/position).
- Process Checklist: added rules 16–19. They cover relative px deltas (the `right:10px` vs 10px-more mistake), reading voice-dictated instructions against the page, doing the literal edit and flagging leftovers, and never publishing in parallel with an edit.
- Gotchas Log: added auto-Title-Case for slide titles, grepping for pre-pivot leftovers when rebuilding, and checking browser zoom before fixing a "cut off" report.
- Removed: nothing outright. The old `.ws-intention-line` guidance and navy/orange palette are now scoped to the pre-pivot pages instead of being the default, since Olly's purple, relationship-only direction overrides them for new Heart Attractor work.

**2026-10-21 — Post-session feedback review (classroom trainings 1-4: recording fit, lesson 3 rebuild, image swaps)**
- New section **Recording Safe Area**: every slide inside the 820px centre column, with the proven CSS overrides, image sizes, the narrowing-adds-rows check and an image-generator prompt pattern. Why: Olly was "massively cropping" recordings because trainings 2-4 used 1000-1280px layouts.
- Process Checklist: added rules 20 (a layout fix covers every slide, no deferred exceptions; Olly had to re-ask about training 2's title), 21 (dictated copy verbatim; "step N" after a parts list = that part's line), 22 (shrink, don't vertically centre, overflowing content; the centring was reverted) and 23 (list all four training links in order). Clarified rule 19 with the safe parallel case.
- Gotchas: added the 16MB base64-preview limit with the edit-the-live-copy workaround, and same-name / different-name image replacement handling.
- Existing Trainings table: updated lessons 1-4 to their 2026-10-21 state (emotional scale image, Friends & Family, new What To Expect ticks; 11 emotion tags and enlarged examples; Slow Down / Focus / Feel rebuild; new anchoring images and copy).
- Removed: the webcam note about worksheet content being shifted `translateX(9%)`; that shift was removed this session in favour of the centre column.

### 2026-10-23 — Free lead-magnet training (`how-to-use-emotional-resonance.html`) skill review
- Process rules 24-29: free trainings give the what/why not the how; no buttons on recorded slides; inverted pyramid on every title with no lone last word (hand-set `data-lines` works on `h2`); photo frames scale with `vh` and are tested at 640px; "write it better" means shorter and plainer; garbled dictation read and stated.
- Gotchas: generated images (keep Olly's file names, check for stray text); wide vs portrait frames.
- `data-lines` support extended: selector now `h1.step-title, .step-title[data-lines]`, plus `data-grad-last="1"` to put the last line in the gradient.
- Nothing overridden.

### 2026-11-03 — Free training v2 (`how-to-scientifically-attract-your-person.html`)
- "How To Scientifically Attract Your Person (Without Having To Fix Yourself)": 33 slides in THE PERFECT REEL order (hook, who it's for, her symptom, intellectualization, emotional resonance, the 3 steps, proof, call to action), same CSS/JS and images as v1 (`how-to-use-emotional-resonance.html`, kept until v2 is recorded). Weaves in the 3 Nov Feeling Finder/application data (tired, "still hope?", tried everything, safety first).
- The 3 steps are the *what* (as in the Reels); the meditation's how stays inside the program (rule 24).
- Checked with a per-slide script at 1280x640 and 1440x900: fits the slide, inside 820px, titles inverted pyramids. A title that can't split as a pyramid without a lone word goes on one line (slide 25, nowrap + smaller clamp).
- Olly 2026-11-03: emotion lists on slides use emotions only (Love, Joy, Peace, Gratitude, Excitement, Appreciation), never feelings like "safe" or "wanted". Removed the "Step 3 Is Where Most People Get Stuck" slide (35 slides now).

### 2026-11-10/11 — Teaching slides for Google Vids (`how-to-control-your-mental-attention.html`) skill review
- New variant section **Teaching Slides for Google Vids**: fixed frame (webcam top right, head beside it, full-width board), process (template first when asked; teaching layout not the VSL layout; drawn stick-figure exercises; one step per slide; side vs behind view; recap slide for repeats; screenshot every edit), rules with Olly's reasons (his wording, no timings, head still, "keep your focus light", game-style aura just above the head and thick), the approved Exercise 1 sequence as the example, and a Never list.
- Existing Trainings table: added the new training (and noted the VSL-style `training-slides-template.html` is superseded for teaching).
- Recording Safe Area: scoped to scroll pages, since Google Vids slides use their own frame.
- Overridden: using the VSL slide layout for member trainings (Olly: "needs to be different in terms of layout and for teaching"); "for 1 minute" timings in exercise steps (Olly removed them).

### 2026-11-12 — Wording change + steps 9-11 (`how-to-control-your-mental-attention.html`)
- Rules: Olly's replacement wording goes in exactly even at 3 lines, only on the slide it names; ask about the other slides that share the old line.
- Process 7: the working shot.js command (relative path + ?s=N).
- Example: steps 9-11 moved from Rules to the Example section (it's a description, not a rule).
- No corrections from Olly on the slides this session; nothing overridden.

### 2026-11-12 — Mental attention training + the stick-figure explainer decks (skill review)
- Teaching slides: webcam corrected to landscape 16:9 (x916 y94, 320x180) measured from recordings; head narrowed to 840. Overridden: the square 220x220 webcam.
- Teaching rules: "soft and steady, not forced" on every step (overrides "Keep your focus light" and "Keep your touch on it"); space-around-you = soft breathing field (overrides the game-style aura/column); breathe arrows straight through the heart, side view.
- New variant **Stick-Figure Explainer Deck (no webcam)**: approved 14-slide flow, process (source order, equations, circular loops, same-scene examples, fill layout), rules and Never list from Olly's edits.
- Why: Olly's corrections this session ("too rigid", "make it obvious", "of course it is", invented pain line, webcam shape, no webcam needed).

<!-- 2026-11-12 skill review: added "Instagram carousel from an explainer deck" under the Stick-Figure variant (portrait
redraw not shrink, hook slide 1, CTA slide, contact sheet first, caption ends on the slide's CTA, calendar image swap = new
id). CTA wording now "Comment or DM me EMOTION below / and I'll send it to you" (overrides "Comment EMOTION below"); button
text one font and flex-centred after Olly saw it skewed; check page size before answering "is it landscape?". -->

<!-- 2026-11-24 skill review (Emotional Resonance Method, 2026-11-23): added "Course decks built by a script" under the
teaching-slides variant. All edits go through the builder (PARTS, DROP), exercise-sheet PDFs (1080x1920 phone pages,
slide design, fewest pages, fill the page), stick-figure day examples, bullets down columns within 840px, his
replacement steps in his order, no AI disclaimer. Rule 23 updated: recording links now include slide counts and skip the
lessons he makes himself (overrides "1-4"). Two gotchas: Python % with CSS, artifact republish refused until read. -->

### 2026-11-27 — Bonus trainings (Talk To The Heart, Embody Your Symbol)
- Built by `training/build_bonus_trainings.py` (frame taken from the-emotional-resonance-method.html). Exercise wording = Olly's words: "Feel it" in the centre of your chest, never "See it".
- The symbol/heart sits small and tight on the breastbone (Olly: "more focused into the centre of the chest"), on a white disc so the body line never runs through the R.
- Gotcha: `.wallglow` animates `opacity` and overrides an `opacity` attribute (the glow turned solid and hid the R). Use `fill-opacity` on glows that sit under something.

### 2026-11-28: Skill review of the bonus trainings session
- Added the "Bonus exercise trainings built by a script" subsection under Teaching Slides. It covers:
  - Process: steps as slides, the t-shirt torso crop for a spot on the body, front-on everyday scenes, late additions in bold on the right step, a one-page sheet cut down to fit, and the 1600x900 Skool post images.
  - Rules: "imprint your subconscious" is OK (Olly: "that's reality"), "feel" not "see", no breathing instruction, no closing "message me" slide, and benefit-led announcement posts that keep his opening and emojis.
  - Never list and an approved post example.
- Gotchas: `.furn` fill needs `style=`, glows get hidden under the shirt fill, and shot.js output goes to the scratchpad.
- Overridden in this session (not left as rules): bare anatomy (replaced by the t-shirt), the side-on sofa (replaced by front-on), the explaining-the-steps post draft (replaced by benefit-led).

### 2026-11-29: Skill review of "Why Your Person Hasn't Shown Up Yet" (the-mirror-of-reality.html)
- New subsection "Concept trainings built by a script" under Teaching Slides: process (principle not the video's business story, outside term = Emotional Resonance in one statement, SVG graphs with direct labels, copy-hook cover, apply only confirmed edits), rules (no timeframes, manifestation wording only when Olly says so, two problems both red), approved cover example, Never list.
- Added the training to the Existing Trainings table and a gotcha (a rejected edit had still run).
- Overridden in this session (not left as rules): the descriptive "How To Hold The Feeling…" cover title, the 4-point "What You Show The Mirror" list, and the request to cut slides (Olly kept all 15).

### 2026-12-04: Skill review of "Deep Subconscious Release (DSR)" (deep-subconscious-release.html)
- New subsection "Body-release exercise trainings built by a script": process (idea first from Olly's examples, guessed steps marked DRAFT and replaced, rebuild after the approved slides in the cue → where → action → don't → conditions → how you know → feels like → means → summary order, the action step drawn as the figure doing it, daily-use closing slide), rules (Olly's exact verbs everywhere, no effort added to a release, release duration in his words is OK, his body-area list), approved slide 13 example, Never list.
- Added the training to the Existing Trainings table and a gotcha (`?all` with shot.js on a local file).
- Overridden in this session (not left as rules): my guessed how-to steps and "what you might notice" chips, "Feel It And Let It Go", the text-only Stay With The Tension slide.

### 2026-12-06: Skill review of the Mirror rebuild + classroom order (the-mirror-of-reality.html v3-v5)
- New "Classroom order: The Emotional Resonance Method" subsection: Olly's lesson order and folders, bonus in a separate classroom, same-artifact edits, his names used exactly.
- Concept trainings: the pure concept first and the program application later at the end (v3 was "all over the place"), one idea + one picture per slide, screenshot every slide as contact sheets, renames kept in step with the classroom. New rules: mirror = beliefs (thoughts + feelings + attitude), always hold the image through the trials, the approved Zeland points, no hearts or couples in a pure concept deck. New Never items: mixing in the program early, text-only concept slides, glare on small mirrors, builds in the temp folder.
- Table row updated to v5 (13 slides, "Reality Is A Mirror").
- Overridden (not left as rules): "teach the outside idea, then land it on the program" in the same deck (now: the pure concept first); the 2026-11-29 cover example (replaced by the picture cover); v3's 14-slide mixed deck.

### 2026-12-07: Skill review of Hold The Belief + lesson refreshes + DSR bonus format
- New subsection "Belief-holding trainings built slide by slide: Hold The Belief": whole alternative decks, one artifact each and updates to the same tab, build only the slide described, the stick-figure plan layout as every lesson intro, parked slides and -v2 files, a check after stopped calls, and a "what's next in the classroom" last slide. Rules: one-idea graphs with explicit cause → effect, a picture over a graph for a feeling, a small picture per example, "might" not "will", the mirror tied to the subconscious belief, the meditation as THE core on the program slide, less manifesty wording, careful source credits, a wider top title line, balanced subtitles (max 800px). Approved example: slide 2. Never list added.
- Bonus section: DSR in the Embody format (builder + `sheet_dsr`), a human-sized head on the torso, the chest marker on the breastbone (Embody's R spot), the forehead shown.
- Gotchas: an animation class overrides the transform attribute; sheets turn animations off, so hide vanishing elements; the default base-style warning on new artifacts.
- Table rows added for hold-the-belief, the erm-2/3/4 v2 refreshes and deep-subconscious-release-bonus.
- Overridden: the shot.js gotcha that said to write screenshots to the scratchpad (the 2026-12-06 rule is to keep them in training/_shots/); the classroom folder name "Emotional Resonance Trainings" (now "Emotional Resonance Setup"); the "Part N Of 6" course-map dividers as lesson openers.

### 2026-12-10: Skill review of the Live Meditation Workshop (live-meditation-workshop.html)
- New subsection "Live workshop decks shown on a Skool Live call": slides frame the practice and never run it, one meditation overview slide, two open closing slides, Skool Live webcam unknown (test call), and the promotion kit (slot, post preview, cover, event text under 300 by Skool's count). Rules: no-expectations card first, generic feedback slides, the brainwave table with the theta claim kept light, the event name used exactly. Never list added.
- Table row added for live-meditation-workshop.html.
- Overridden in this session (not left as rules): the exercise step slides and the 7 meditation step slides (Olly guides them live), and the specific feedback cards on "How Did It Go?". The recorded-training rule "one exercise step = one slide" still applies to recorded trainings only.
