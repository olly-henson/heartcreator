"""Reel editor: raw iPhone clip -> finished Reel in Olly's style.

What it does (and nothing else; the middle of the video is never cut):
  1. Trims the start (just before the first word) and the end (just after the last word).
  2. Hook = the first spoken sentence, as a 2-line white box with a red heart, while he says it.
  3. Captions: white rounded box, bold black text, a few words at a time, ~y=289 on 1080x1920.
  4. Highlights in green (#10D05D): "intellectualization" / "emotional resonance" on their own
     caption when the term is named ("called X") or said as its own sentence; "feeling" after DM/comment (up to 5 words before it).

Usage:  py reel_editor.py <raw video> [<output.mp4>]
Needs:  ffmpeg on PATH, pip faster-whisper pillow numpy
"""
import json, os, re, subprocess, sys, tempfile, wave
import numpy as np
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
FONT = os.path.join(HERE, "fonts", "Figtree.ttf")       # captions (= Edits auto-captions)
HOOK_FONT = os.path.join(HERE, "fonts", "Inter.ttf")    # hooks (= Edits "Classic" text, Apple's system font; Inter is its free twin)
EMOJI = "C:/Windows/Fonts/seguiemj.ttf"
W, H = 1080, 1920
BOX_TOP = 289          # caption box top (px)
BOX_H = 120            # single-line caption box height
PAD_X = 24             # text inset from box edge
RADIUS = 18
STRIP_Y, STRIP_H = 60, 640    # hook + captions only ever sit in this band (60..700, they move with his head since 2026-11-16); overlay just this strip
FONT_PX = 66
WEIGHT = 740          # Olly 2026-11-11: measured off his Edits Reel (sample/Final.mp4); was 850 = too bold
HOOK_PX = 61.5        # Inter at this size = the Edits hook letter height + line width (measured 2026-11-11)
HOOK_WEIGHT = 740
GREEN = (16, 208, 93)
MAX_CHARS = 22         # caption chunk length
PAUSE_SPLIT = 0.35     # a pause this long starts a new caption
HIDE_GAP = 0.6         # a pause this long hides the caption
TERMS = ["intellectualization", "emotional resonance"]
CTA_WORDS = {"feeling", "emotion", "video", "attract", "scale"}  # keywords: green when comment / DM / message is up to 3 words before


def _font_at(px, hook, weight):
    f = ImageFont.truetype(HOOK_FONT if hook else FONT, px)
    vals = []
    for a in f.get_variation_axes():
        n = str(a["name"]).lower()
        vals.append(min(max(weight, a["minimum"]), a["maximum"]) if "eight" in n else
                    min(max(px, a["minimum"]), a["maximum"]) if "optic" in n or "opsz" in n else a["default"])
    f.set_variation_by_axes(vals)
    return f


def font(px, hook=False):
    """Captions: Figtree. hook=True: Inter (display cut). f.base = the full size, for emoji + stroke scaling."""
    wt = HOOK_WEIGHT if hook else WEIGHT
    f = _font_at(px, hook, wt)
    f.base, f.hook, f.weight = (HOOK_PX if hook else FONT_PX), hook, wt
    return f


F = font(FONT_PX)
FH = font(HOOK_PX, hook=True)
FE = ImageFont.truetype(EMOJI, 109)  # Segoe emoji only renders at 109px; scaled down after


# ---------- audio + transcript ----------
def run(cmd):
    # no console window pops up for ffmpeg when the upload server runs hidden
    subprocess.run(cmd, check=True, stdout=subprocess.DEVNULL, stderr=subprocess.PIPE,
                   creationflags=getattr(subprocess, "CREATE_NO_WINDOW", 0))


def load_wav(p):
    w = wave.open(p)
    return np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(np.float32) / 32768


def transcribe(audio):
    from faster_whisper import WhisperModel
    m = WhisperModel("small.en", device="cpu", compute_type="int8")
    def run_once(**kw):
        segs, _ = m.transcribe(audio, word_timestamps=True, **kw)
        return [{"w": w.word.strip(), "s": float(w.start), "e": float(w.end)} for s in segs for w in s.words]
    words = run_once()
    # small.en sometimes returns lowercase text with no punctuation, which breaks hook + caption splitting.
    # A punctuated prompt reliably brings the punctuation back, so retry once with it.
    if words and sum(bool(re.search(r"[.!?]$", w["w"])) for w in words) < max(1, len(words) // 60):
        words = run_once(initial_prompt="Hello. You don't need a plan to find your person. Here's what you need instead.")
    return words


def speech_onset(audio, sr, near):
    """First moment of real voice near whisper's first word, measured against THIS clip's background noise.
    (2026-11-04: outdoors the wind/traffic sat above the old fixed level, so 1s of noise was kept before the hook.
    Olly: the hook must be heard the instant the video starts.) Needs 60ms above the level, so a click or gust
    isn't taken for speech; starts 50ms before it so the first consonant isn't clipped."""
    hop = int(sr * 0.01)
    # 2026-11-11: whisper can put the first word 0.7s+ BEFORE he speaks; a +0.6s window then found nothing and the
    # fallback kept ~0.7s of silence at the start (Olly: "it needs to start as soon as the person speaks"). Look to +2.5s.
    a, b = max(0, int((near - 1.5) * sr)), int((near + 2.5) * sr)
    seg = audio[a:b]
    rms = np.sqrt(np.convolve(seg ** 2, np.ones(hop) / hop, "same"))[::hop]
    noise, peak = np.percentile(rms, 20), rms.max()
    thr = max(0.02, noise * 3, noise + (peak - noise) * 0.25)
    above = rms > thr
    k = 0
    while k < len(above) - 6:
        if above[k:k + 6].all():
            # 2026-12-01: a rustle/tap just before he speaks (404f5fda4234: noise 2.8-3.4s, voice 4.28s) was taken
            # for speech, leaving ~1s of silence before the hook (Olly: "it needs to be the first word, literally as
            # the video starts"). A burst that goes quiet for 0.35s+ within its first 0.7s, with sound after, is noise.
            win = above[k:k + 70]
            quiet, gap_end = 0, None
            for j, v in enumerate(win):
                quiet = 0 if v else quiet + 1
                if quiet >= 35:
                    gap_end = j
                    break
            if gap_end is not None and above[k + gap_end:].any():
                k += gap_end
                continue
            return max(0.0, a / sr + k * 0.01 - 0.05)
        k += 1
    return max(0.0, near - 0.1)


# ---------- caption plan ----------
def clean(t):
    return re.sub(r"[.!?]+$", "", t)


# Words the transcriber mishears in Olly's voice (2026-11-06: "feeding" for the FEELING keyword, so the CTA wasn't green
# and the caption read wrong). Fixed in the cached .words.json too, so upload_server's keyword check sees "feeling".
WORD_FIXES = {"feeding": "feeling", "feedings": "feelings"}


def fix_words(words):
    fixed = False
    out = []
    for w in words:
        t = w["w"]
        m = re.match(r"^(\W*)([A-Za-z]+)(\W*)$", t)
        if m and m.group(2).lower() in WORD_FIXES:
            core = WORD_FIXES[m.group(2).lower()]
            if m.group(2)[0].isupper():
                core = core.upper() if m.group(2).isupper() else core.capitalize()
            w = dict(w, w=m.group(1) + core + m.group(3))
            fixed = True
        out.append(w)
    # 2026-11-11: the CTA gets misheard too ("hear me / dare me the word feeling" for "DM me", "comment, feel below"
    # for "comment feeling"), so its FEELING wasn't green. Fixed only next to a CTA cue, so normal speech is untouched.
    core = lambda k: re.sub(r"[^a-z]", "", out[k]["w"].lower()) if 0 <= k < len(out) else ""
    cue = lambda k: any(core(m) in ("comment", "word", "dm", "feeling") for m in range(k - 8, k + 9) if m != k)
    for k in range(len(out)):
        c = core(k)
        if c in DM_MISHEARD and core(k + 1) == "me" and cue(k):
            out[k] = dict(out[k], w=re.sub(r"[A-Za-z]+", "DM", out[k]["w"], count=1))
            fixed = True
        elif c in ("feel", "feelin", "feelings") and (core(k - 1) in ("comment", "word") or core(k - 2) == "comment"):
            out[k] = dict(out[k], w=re.sub(r"[A-Za-z]+", "feeling", out[k]["w"], count=1))
            fixed = True
    return out, fixed


DM_MISHEARD = {"hear", "dare", "dear", "deem", "diem", "team", "deeam", "beam", "de", "d", "dee", "dean"}


def plan(words, with_hook=True):
    """Returns hook (text, start, end) and a list of captions [{'parts':[(text,green)], 's','e'}]."""
    # hook = first sentence
    i = 0
    while i < len(words) and not re.search(r"[.!?]$", words[i]["w"]):
        i += 1
    i = min(i, len(words) - 1)
    if i > 13:  # no sentence end found early (missing punctuation): cut at the longest pause in words 4-14
        i = max(range(3, min(14, len(words) - 1)), key=lambda k: words[k + 1]["s"] - words[k]["e"])
    hook_words = words[: i + 1]
    hook_words[0] = dict(hook_words[0], w=hook_words[0]["w"][:1].upper() + hook_words[0]["w"][1:])
    hook = (" ".join(clean(w["w"]).rstrip(",;:") if k == len(hook_words) - 1 else w["w"] for k, w in enumerate(hook_words)),
            0.0, words[i + 1]["s"] if i + 1 < len(words) else words[i]["e"])
    rest = words[i + 1:]
    if not with_hook:  # --no-hook: every word is captioned from the start
        rest = words

    # mark terms that get their own green caption
    low = [re.sub(r"[^a-z]", "", w["w"].lower()) for w in rest]
    solo = {}  # start index -> length
    terms_at = {}  # start index -> the term in Olly's spelling (US z: "intellectualization")
    zs = lambda ws: [x.replace("z", "s") for x in ws]  # whisper writes "intellectualisation" too (2026-11-04)
    for term in TERMS:
        tw = term.split()
        for j in range(len(rest) - len(tw) + 1):
            if zs(low[j:j + len(tw)]) != zs(tw):
                continue
            terms_at[j] = term
            prev = rest[j - 1]["w"] if j else "."
            named = low[j - 1] == "called" if j else False
            own_sentence = re.search(r"[.!?]$", prev) and re.search(r"[.!?]$", rest[j + len(tw) - 1]["w"])
            if named or own_sentence:
                solo[j] = len(tw)

    caps, cur = [], []

    def flush():
        if cur:
            caps.append(list(cur))
            cur.clear()

    j = 0
    while j < len(rest):
        if j in solo:
            flush()
            caps.append([(terms_at[j], rest[j:j + solo[j]])])
            j += solo[j]
            continue
        w = rest[j]
        text = " ".join(x["w"] for x in cur + [w])
        if cur and (len(text) > MAX_CHARS or w["s"] - cur[-1]["e"] > PAUSE_SPLIT):
            flush()
        cur.append(w)
        if re.search(r"[.!?]$", w["w"]):
            flush()
        j += 1
    flush()

    # Keyword CTA words go green when "comment" / "DM" / "message" came up to 3 words before, across caption boxes
    # (2026-11-04: "just comment | feeling" split over two boxes, and "DM me feeling" has a word between, so neither went green)
    green = set()
    for j, x in enumerate(rest):
        # 5 words back (Olly 2026-11-05): "send me a DM with the word feeling" has DM 4 words before the keyword, so the
        # DM keyword wasn't green while the comment one was. Both must always be highlighted.
        # 12 words back + "the word X" (Olly 2026-11-11: "send me a DM if you want to keep it private with the word
        # feeling" has DM 11 words before it, so FEELING wasn't green on 3 Reels). The keyword must ALWAYS be green.
        if low[j] in CTA_WORDS and any(low[k] in ("dm", "dms", "comment", "message", "word") for k in range(max(0, j - 12), j)):
            green.add(id(x))
    # SAFETY NET (Olly 2026-11-11: "I can't go through every single video checking ... these need to always be that way"):
    # every comment / DM cue in the closing CTA must be followed by a green keyword; if the transcript mangled it, the
    # nearest "feel…" word after the cue becomes FEELING in green. Logged so a miss shows in the edit log.
    for k in range(max(0, len(rest) - 80), len(rest)):
        if low[k] not in ("comment", "dm", "dms", "message"):
            continue
        after = range(k + 1, min(len(rest), k + 13))
        if any(id(rest[m]) in green for m in after):
            continue
        m = next((m for m in after if low[m].startswith("feel")), None)
        if m is not None:
            rest[m] = dict(rest[m], w=re.sub(r"[A-Za-z]+", "feeling", rest[m]["w"], count=1))
            for c in caps:
                for n, x in enumerate(c if not isinstance(c[0], tuple) else []):
                    if x is not rest[m] and x["s"] == rest[m]["s"] and x["e"] == rest[m]["e"]:
                        c[n] = rest[m]
            green.add(id(rest[m]))
            print("green safety net: forced", rest[m]["w"], "after", rest[k]["w"])
        else:
            print("WARNING green safety net: no keyword after", rest[k]["w"], "at", round(rest[k]["s"], 1))
    # Every mention of a TERM is green too (Olly 2026-11-04: "always highlighted even if mentioned more than once"):
    # "something called X" / its own sentence gets its own caption box (solo, above); any other mention is green in line
    for j, term in terms_at.items():
        for x in rest[j:j + len(term.split())]:
            green.add(id(x))

    out = []
    for c in caps:
        if isinstance(c[0], tuple):
            ws = c[0][1]
            parts = [(c[0][0], True)]   # the term in Olly's spelling, not whisper's
        else:
            ws = c
            parts = []
            for k, x in enumerate(ws):
                t = clean(x["w"]) if k == len(ws) - 1 else x["w"]
                g = id(x) in green
                if g:
                    t = t.rstrip(",")
                    t = re.sub(r"(?i)intellectualisation", lambda m: m.group(0).replace("s", "z").replace("S", "Z"), t)  # Olly's US spelling
                if g and parts:
                    parts[-1] = (parts[-1][0].rstrip(","), parts[-1][1])
                parts.append((t, g))
        out.append({"parts": parts, "s": ws[0]["s"], "e": ws[-1]["e"]})
    return hook, out


# ---------- drawing ----------
def text_w(t):
    return F.getlength(t)


def emoji_img(ch, size):
    im = Image.new("RGBA", (140, 140), (0, 0, 0, 0))
    ImageDraw.Draw(im).text((0, 0), ch, font=FE, embedded_color=True)
    im = im.crop(im.getbbox())
    r = size / im.height
    return im.resize((int(im.width * r), size), Image.LANCZOS)


def _stem(f):
    """Ink width of a lower-case 'l' = the stroke thickness of this font."""
    im = Image.new("L", (int(f.size * 2), int(f.size * 2)))
    ImageDraw.Draw(im).text((int(f.size // 2), int(f.size // 4)), "l", font=f, fill=255)
    rows = [r for r in (im.crop((0, y, im.width, y + 1)).getdata() for y in range(im.height)) if max(r) > 127]
    return sum(v > 127 for v in rows[len(rows) // 2])


SS = 4                       # supersample factor for shrunk text
_BIG = {}


def draw_text(canvas, d, x, y, t, f, fill):
    """Full-size text draws as normal. Shrunk hook text (Olly 2026-11-11: long hooks looked "thinner" than his Edits
    Reels) keeps the SAME stroke thickness as the 66px text: drawn 4x bigger with an outline that tops the stem back
    up to the 66px stem, then scaled down smoothly. Letter shapes and spacing stay as they were."""
    if f.size >= f.base:
        d.text((x, y), t, font=f, fill=fill)
        return
    big = _BIG.get((f.hook, f.size)) or _BIG.setdefault((f.hook, f.size), _font_at(f.size * SS, f.hook, getattr(f, "weight", WEIGHT)))  # same weight as the measured text
    target = _BIG.get(("stem", f.hook)) or _BIG.setdefault(("stem", f.hook), _stem(font(f.base * SS, f.hook)))  # full-size stem, at 4x
    # top up to the 66px stem, but never more than ~0.5px a side at 1x: more fills the gaps between small letters
    stroke = max(0, min(SS // 4, round((target - _stem(big)) / 2)))   # max 0.25px a side (0.5 was "too bold")
    pad = stroke + 8 * SS
    asc, desc = big.getmetrics()
    lw, lh = int(big.getlength(t)) + pad * 2, asc + desc + pad * 2
    layer = Image.new("RGBA", (lw, lh), (0, 0, 0, 0))
    ImageDraw.Draw(layer).text((pad, pad), t, font=big, fill=fill, stroke_width=stroke, stroke_fill=fill)
    small = layer.resize((round(lw / SS), round(lh / SS)), Image.LANCZOS)
    canvas.alpha_composite(small, (round(x - pad / SS), round(y - pad / SS)))


def egap(f):
    """Gap before the end emoji: a space, but never tighter than on the Edits Reels (Inter's space is narrow)."""
    return max(f.getlength(" "), 0.27 * f.size, 16)   # 0.27 = the 21px gap measured on his Edits Reel at full size


def draw_line(canvas, y, parts, heart=False, box=True, text=True, f=None):
    """One caption line centred at y (box top). parts = [(text, green)]. f = a smaller font for a long hook."""
    f = f or F
    tw_ = lambda t: f.getlength(t)
    d = ImageDraw.Draw(canvas)
    sp = tw_(" ")
    tw = sum(tw_(t) for t, _ in parts) + sp * (len(parts) - 1)
    hw = 0
    if heart:
        heart_im = emoji_img(heart if isinstance(heart, str) else "\u2764\ufe0f", round(46 * f.size / f.base))
        hw = egap(f) + heart_im.width
    bw = tw + hw + PAD_X * 2
    x0 = (W - bw) / 2
    if box:
        d.rounded_rectangle([x0, y, x0 + bw, y + BOX_H], RADIUS, fill="white")
    if not text:
        return x0, bw
    asc, desc = f.getmetrics()
    ty = y + BOX_H / 2 - (asc + desc) / 2 + 4
    x = x0 + PAD_X
    for t, g in parts:
        draw_text(canvas, d, x, ty, t, f, GREEN if g else "black")
        x += tw_(t) + sp
    if heart:
        canvas.alpha_composite(heart_im, (int(x - sp + egap(f)), int(y + BOX_H / 2 - heart_im.height / 2 + 2)))
    return x0, bw


TPL_HOOK_GAP, TPL_CAP_GAP = -1.6, 66.9   # head top minus hook bottom / caption bottom on the best Reel (see place()); hook from its first 5 s
SAFE = 45   # (25 -> 45 2026-11-16: two long hooks still sat on his hair)
# the head-top estimate (from the face box) can be ~20px off on a clip; this keeps the hook clear of his hair (Olly 2026-11-16)


def place(hook_text, head, head_hook=None):
    """(hook_top, caption_top) in px. Olly 2026-11-16: "a nice even symmetrical space between my head and the [top of
    the] reel", for the hook AND for the (one-line, thinner) captions, each centred on its own between the top of the
    video and the top of his head. No head found: the old fixed place."""
    if not head:
        return BOX_TOP - 4, BOX_TOP
    own = END_EMOJI.search(hook_text)
    words = hook_words(hook_text[:own.start()] if own else hook_text)
    n = len(hook_fit(words)[0]) if words else 1
    # Olly 2026-11-16 (final rule, overrides the centring): the SAME distance from the top of his head to the bottom of
    # the hook, and to the bottom of the captions, as on his best Reel "How to stop doubting that you'll meet someone"
    # (8f3a3969693b, measured over the whole clip: head 475.9px, hook bottom 480, caption bottom 409). Space above: free.
    hook_top = (head_hook or head) - TPL_HOOK_GAP - SAFE - (75 * (n - 1) + BOX_H)
    cap_top = head - TPL_CAP_GAP - SAFE - BOX_H
    return int(round(max(STRIP_Y, hook_top))), int(round(max(STRIP_Y, cap_top)))


def caption_png(parts, path, top=None):
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    draw_line(im, BOX_TOP if top is None else top, parts)
    im.crop((0, STRIP_Y, W, STRIP_Y + STRIP_H)).save(path)


MAX_LEN = 179.0     # every Reel fits YouTube Shorts + Instagram Reels (3:00) with a second spare (Olly 2026-11-04)
KEEP_PAUSE = 0.25   # a shortened pause keeps this much silence


def fit_length(words, length):
    """Over MAX_LEN: shorten the longest pauses (never words; not in the first 4s = the hook, nor the last 8s = the CTA)
    down to KEEP_PAUSE, longest first, only until it fits. Still over: a tiny even speed-up. Returns (keep segments, speed)
    or (None, 1.0) when it already fits. Olly: "always make sure it's cut within the time limit ... even a 'tiny' cut"."""
    if length <= MAX_LEN:
        return None, 1.0
    need = length - MAX_LEN + 0.05
    gaps = sorted(((words[i + 1]["s"] - words[i]["e"], i) for i in range(len(words) - 1)
                   if words[i]["e"] > 4.0 and words[i + 1]["s"] < length - 8), reverse=True)
    cuts = []
    for g, i in gaps:
        if need <= 0 or g <= KEEP_PAUSE + 0.05:
            break
        rem = min(g - KEEP_PAUSE, need)
        a = words[i]["e"] + KEEP_PAUSE / 2
        cuts.append((a, a + rem))
        need -= rem
    keep, t = [], 0.0
    for a, b in sorted(cuts):
        keep.append((t, a))
        t = b
    keep.append((t, length))
    return keep, max(1.0, sum(b - a for a, b in keep) / MAX_LEN)


def remap(t, keep, speed):
    """A time on the original timeline -> the shortened one (a time inside a cut snaps to the cut)."""
    out = 0.0
    for a, b in keep:
        if t < a:
            return out / speed
        if t <= b:
            return (out + t - a) / speed
        out += b - a
    return out / speed


def brackets(words, cal):
    """2026-12-02: calendar "(and you still want love)", he said "but": the spoken "but" replaced "(and" and the hook
    showed "...find love)" with no opening bracket. A calendar bracket at either end of a swapped run carries over."""
    words = list(words)
    if words and cal:
        if cal[0].startswith("(") and not words[0].startswith("("):
            words[0] = "(" + words[0]
        if cal[-1].rstrip(",.;:!?").endswith(")") and ")" not in words[-1]:
            words[-1] = words[-1] + ")"
    return words


def merge_hook(spoken, calendar):
    """On-screen hook = the words he actually said (he sometimes skips or adds a word), but each word the transcript
    heard slightly differently ("While" for "Why") takes the calendar's spelling, and the calendar's end emoji is kept.
    Olly 2026-11-04: "the hook always needs to default to what's said in the video ... sometimes I miss a word"."""
    import difflib
    own = END_EMOJI.search(calendar)
    emo = own.group(1) if own else ""
    cal_text = calendar[:own.start()].rstrip() if own else calendar.strip()
    # 2026-11-11: a fast "how to" comes out as "have a"/"how a"/"how do" — word ratios can't catch it, so fix it here
    spoken = re.sub(r"^(?:have|how|half) (?:a|to|do)\b", "How to", spoken.strip(), flags=re.I) if re.match(r"how to\b", cal_text, re.I) else spoken
    sw, cw = spoken.split(), cal_text.split()
    key =lambda w: re.sub(r"[^a-z0-9]", "", w.lower().replace("’", "'"))
    out, cal_end = [], 0   # cal_end = length of out when the last calendar word was placed
    # Olly 2026-12-08: "Here's The science..." / "If you Think all the consistent ones...": when he says words before
    # the calendar's first word, that word is no longer first, so it loses its capital (not "I", "I'm" or an acronym)
    if cw and cw[0][:1].isupper() and cw[0][1:2].islower() and not re.match(r"I(?:['’]|$)", cw[0]):
        lead = cw[0][:1].lower() + cw[0][1:]
    else:
        lead = None
    for op, i1, i2, j1, j2 in difflib.SequenceMatcher(None, [key(w) for w in sw], [key(w) for w in cw], autojunk=False).get_opcodes():
        if lead and j1 == 0 and j2 > 0 and out and op in ("equal", "replace"):
            cw[0] = lead
        if op in ("equal", "replace"):
            cal_end = -1   # set after this op's words are added (below)
        if op == "equal":
            out += cw[j1:j2]
        elif op == "replace" and i2 - i1 == j2 - j1:
            out += brackets([c if difflib.SequenceMatcher(None, key(s), key(c)).ratio() >= 0.5 else s for s, c in zip(sw[i1:i2], cw[j1:j2])], cw[j1:j2])
        elif op == "replace":
            out += brackets(sw[i1:i2], cw[j1:j2])
        elif op == "delete":
            out += sw[i1:i2]   # extra words he said stay (only in the spoken words)
        # "insert" = calendar words he didn't say: left out
        if cal_end == -1:
            cal_end = len(out)
    # Olly 2026-12-07: "that shouldn't be in the hook. It was never put in the content calendar." He runs straight on
    # from the hook into the body ("...is coming to you if you really want to settle down"). After the calendar's last
    # word keep at most 2 of his words, and stop before a word that starts a new clause.
    tail = []
    for w in out[cal_end:]:
        if len(tail) >= 2 or key(w) in HOOK_CLAUSE_START or re.search(r"[.?!]$", tail[-1] if tail else ""):
            break
        tail.append(w)
    out = out[:cal_end] + tail
    text = " ".join(out).strip().rstrip(",;:.-–— ")
    if text.count("(") != text.count(")"):   # never leave a lone bracket on screen
        text = text.replace("(", "").replace(")", "")
    # a filler he says straight after the hook ("...won't work, okay") is not part of it (2026-11-16)
    text = re.sub(r"(?:[\s,]+(?:okay|ok|so|right|um|uh|yeah|alright))+$", "", text, flags=re.I).rstrip(",;:.-–— ")
    text = num_range(text)
    text = text[:1].upper() + text[1:]
    return text + (" " + emo if emo else "")


HOOK_CLAUSE_START = set("if and but so because when then which that who while or as since until unless i im youre".split())


NUMW = {w: str(i) for i, w in enumerate("zero one two three four five six seven eight nine ten eleven twelve".split())}


def num_range(t):
    """Olly 2026-11-28: "two to three months" crowds the hook. A number range shows as digits with a space either
    side of the hyphen: "2 - 3 months" (also "2-3" / "2 to 3" from the calendar)."""
    n = r"(\d+|" + "|".join(NUMW) + r")"
    d = lambda w: NUMW.get(w.lower(), w)
    return re.sub(r"\b" + n + r"\s*(?:to|-|–)\s*" + n + r"\b", lambda m: d(m.group(1)) + " - " + d(m.group(2)), t, flags=re.I)


END_EMOJI = re.compile(r"\s*((?:[☀-➿\U0001F000-\U0001FAFF][️‍]?)+)\s*$")


def tidy_hook(t):
    """Olly 2026-11-19: the cover read "self -development". A hyphen with a space on one side only joins the words."""
    return re.sub(r"(\w) +-(?=\w)|(\w)- +(?=\w)", lambda m: (m.group(1) or m.group(2)) + "-", t)


def hook_words(t):
    """Hook text -> layout words. A number range ("2 - 3", Olly 2026-11-28) is one word, so a line never breaks inside it."""
    t = re.sub(r"(\d+) - (\d+)", "\\1\x00-\x00\\2", tidy_hook(t).replace("'", "\u2019"))
    return [w.replace("\x00", " ") for w in t.split()]


def hook_png(text, path, top=None):
    # a calendar hook can carry its own end emoji (Olly 2026-11-04: the emoji drives the first-3-second click):
    # use it as the box's end emoji instead of the default rule below
    own = END_EMOJI.search(text)
    if own:
        text = text[:own.start()].rstrip()
    words = hook_words(text)
    lines, f = hook_fit(words)
    # end emoji, as on Olly's posted Reels: test tube when the hook says "scientifically"/"science", else red heart
    emo = own.group(1) if own else "🧪" if re.search(r"scien", text, re.I) else "❤️"
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    step = 75
    for box, text in ((True, False), (False, True)):
        for n, ln in enumerate(lines):
            draw_line(im, (BOX_TOP - 4 if top is None else top) + step * n, [(ln, False)], heart=emo if n == len(lines) - 1 else False, box=box, text=text, f=f)
    im.crop((0, STRIP_Y, W, STRIP_Y + STRIP_H)).save(path)


HOOK_MAX = 780   # widest hook line incl. the end emoji. Instagram/TikTok crop ~100px off each side on tall phones
                 # (Olly 2026-11-04: 940 sat "right tight on the edge"), so the box keeps ~125px clear of each edge
HOOK_MIN_PX = 54 * HOOK_PX / FONT_PX  # a long hook's text may shrink to this (from 66) to stay two lines inside the safe width
TWO_LINE_MIN_PX = 58 * HOOK_PX / FONT_PX  # two lines only this close to full size (Olly 2026-11-16: smaller looked "too small")
TWO_LINE_NEAR_PX = 56 * HOOK_PX / FONT_PX  # a two-line pyramid this size beats 3-4 stacked uneven lines (Olly 2026-12-08)
PYRAMID_MIN_PX = 48 * HOOK_PX / FONT_PX  # shrink only SLIGHTLY for the pyramid (Olly 2026-11-06: 40px was "too small"); a hook too long for that keeps 54px+ and the most even split


def hook_sizes(lo):
    """Full hook size, then 2px-ish steps down (same steps as the old 66 -> 48 range, scaled to HOOK_PX)."""
    out, px = [], HOOK_PX
    while px >= lo - 0.01:
        out.append(px); px = round(px - 2 * HOOK_PX / FONT_PX, 2)
    return out


def hook_lines(words, f=None):
    """ALWAYS two lines (Olly 2026-11-04: three starts covering his head). Returns (lines, is_pyramid, fits).
    Inverted pyramid where it fits: top line at least as wide as the bottom one (which counts its end emoji), both
    within HOOK_MAX, most balanced split wins. Else the fitting split with the least extra width at the bottom."""
    f = f or FH
    ew = egap(f) + 46 * f.size / f.base   # the end emoji
    wd = lambda ws, last: f.getlength(" ".join(ws)) + (ew if last else 0)
    if len(words) < 2:
        return [" ".join(words)], True, wd(words, True) <= HOOK_MAX
    best, near = None, None
    for k in range(1, len(words)):
        a, b = wd(words[:k], False), wd(words[k:], True)
        if a > HOOK_MAX or b > HOOK_MAX:
            continue
        if a >= b and (best is None or a - b < best[0]):
            best = (a - b, k)
        if near is None or b - a < near[0]:
            near = (b - a, k)
    k = (best or near or (0, len(words) // 2))[1]
    return [" ".join(words[:k]), " ".join(words[k:])], best is not None, (best or near) is not None


def hook_fit(words):
    """Full size if a two-line pyramid fits; otherwise shrink the text a step at a time (to HOOK_MIN_PX) until one does.
    No pyramid at any size: the largest size where two lines fit at all (same idea as Olly squeezing it by hand)."""
    fallback = None
    # RULE (Olly 2026-11-06): the top line is ALWAYS wider than the bottom.
    # Olly 2026-11-16: long hooks were shrinking to fit two lines and came out "too small" next to "How to find someone
    # to build your life with" / "How to make yourself believe that you can find love" (both near full size). So two
    # lines only down to TWO_LINE_MIN_PX; a longer hook goes to THREE full-size lines first, and only if that can't be
    # a pyramid either does it shrink back to two lines.
    for px in hook_sizes(TWO_LINE_MIN_PX):
        f = FH if px == HOOK_PX else font(px, hook=True)
        lines, pyramid, fits = hook_lines(words, f)
        if pyramid:
            return lines, f
        if fits and fallback is None:  # the largest size where two lines fit at all
            fallback = (lines, f)
    # Olly 2026-11-25: a long hook must stay the SAME SIZE as the other hooks ("How to scientifically attract someone
    # that you can marry and have children with" shrank to 44.8px; a heavier weight to make up for it looked worse).
    # So three, then four full-size lines (still an inverted pyramid) before any shrinking.
    for n in (3, 4):
        full = hook_pyramid_n(words, n, FH)
        if full:
            return full, FH
    three = hook_three(words)
    if three:
        return three
    # Olly 2026-11-19: the inverted pyramid ALWAYS wins over size ("you always have inverted pyramid as the rule").
    # A three-line layout with a narrower top line (tried the same day) is never used; hook_three_even is kept unused.
    two = None
    for px in hook_sizes(PYRAMID_MIN_PX):
        f = FH if px == HOOK_PX else font(px, hook=True)
        lines, pyramid, fits = hook_lines(words, f)
        if pyramid:
            two = (lines, f)
            break
        if fits and fallback is None:
            fallback = (lines, f)
    # 2026-11-19: a three-line pyramid at the same small sizes, when it comes out bigger than the two-line one
    # ("Why do people with great careers struggle to get married and have children": 48.5px three lines vs 44.8px)
    three = hook_three(words, PYRAMID_MIN_PX)
    if three and (two is None or three[1].size > two[1].size):
        best = three
    else:
        best = two or fallback or (lines, f)
    # Olly 2026-11-25: a hook shrunk well below full size looks wrong next to the others ("the text needs to be the same
    # size as the other hooks"). When the pyramid would need that, keep FULL size over 3-4 lines, as close to a
    # pyramid as the words allow (e.g. "scientifically" alone is too wide for a full-size pyramid).
    if best[1].size < TWO_LINE_MIN_PX:
        # Olly 2026-12-08: "Here's the science of attracting a committed relationship" came out as 4 stacked, uneven
        # lines ("not naturally aligned ... needs to be wider"). A clean two-line pyramid just one step under
        # TWO_LINE_MIN_PX (52px) beats a 3-4 line near-pyramid.
        if two and best is two and two[1].size >= TWO_LINE_NEAR_PX - 0.01 and len(two[0]) == 2:
            return two
        near = hook_near_pyramid(words, FH)
        if near:
            return near, FH
        print("WARNING: hook can't be a full-size pyramid; shrunk to %.1fpx. Shorten it (inbox/<id>.mov.hook.txt)" % best[1].size)
    return best


def hook_pyramid_n(words, n, f):
    """n lines at font f, each at least as wide as the one below (bottom counts its end emoji), all inside HOOK_MAX;
    the most even split (smallest top-minus-bottom). None if no split works."""
    from itertools import combinations
    if len(words) < n:
        return None
    ew = egap(f) + 46 * f.size / f.base
    best = None
    for cuts in combinations(range(1, len(words)), n - 1):
        idx = (0,) + cuts + (len(words),)
        ls = [" ".join(words[idx[k]:idx[k + 1]]) for k in range(n)]
        ws = [f.getlength(x) for x in ls]
        ws[-1] += ew
        if max(ws) <= HOOK_MAX and all(ws[k] >= ws[k + 1] for k in range(n - 1)) and (best is None or ws[0] - ws[-1] < best[0]):
            best = (ws[0] - ws[-1], ls)
    return best[1] if best else None


def hook_near_pyramid(words, f):
    """3 or 4 full-size lines inside HOOK_MAX, the TOP line always the widest: the least "wider than the line above"
    below it (bottom counts its end emoji),
    then fewest lines, then the most even widths. None if the words don't fit in 4 lines."""
    from itertools import combinations
    ew = egap(f) + 46 * f.size / f.base
    best = None
    for n in (3, 4):
        if len(words) < n:
            continue
        for cuts in combinations(range(1, len(words)), n - 1):
            idx = (0,) + cuts + (len(words),)
            ls = [" ".join(words[idx[k]:idx[k + 1]]) for k in range(n)]
            ws = [f.getlength(x) for x in ls]
            ws[-1] += ew
            if max(ws) > HOOK_MAX or ws[0] < max(ws):   # top line never narrower (Olly 2026-11-19 rejected that)
                continue
            key = (round(sum(max(0, ws[k + 1] - ws[k]) for k in range(n - 1)) / 20), n, max(ws) - min(ws))
            if best is None or key < best[0]:
                best = (key, ls)
    return best[1] if best else None


def hook_three(words, lo=None):
    """Three-line inverted pyramid at the biggest size that fits (from full size down to HOOK_MIN_PX), else None."""
    if len(words) < 3:
        return None
    # Too long for a two-line pyramid at a readable size: THREE lines, still a pyramid (each line at least as wide as
    # the one below it, the bottom counting its end emoji), at the biggest size that fits. Olly chose this 2026-11-06
    # for "You don't need another plan to attract a committed relationship" over smaller text or a wider top line below.
    for px in hook_sizes(lo or HOOK_MIN_PX):
        f = FH if px == HOOK_PX else font(px, hook=True)
        ew = egap(f) + 46 * f.size / f.base
        best = None
        for i in range(1, len(words) - 1):
            for j in range(i + 1, len(words)):
                a = f.getlength(" ".join(words[:i])); b = f.getlength(" ".join(words[i:j])); c = f.getlength(" ".join(words[j:])) + ew
                if max(a, b, c) <= HOOK_MAX and a >= b >= c and (best is None or a - c < best[0]):
                    best = (a - c, i, j)
        if best:
            i, j = best[1], best[2]
            return [" ".join(words[:i]), " ".join(words[i:j]), " ".join(words[j:])], f
    return None


def hook_three_even(words):
    """Three lines at the biggest size from full down to TWO_LINE_MIN_PX, each inside HOOK_MAX. Prefers a bottom line
    (with its end emoji) no wider than the middle, then the smallest gap between widest and narrowest line."""
    if len(words) < 3:
        return None
    for px in hook_sizes(TWO_LINE_MIN_PX):
        f = FH if px == HOOK_PX else font(px, hook=True)
        ew = egap(f) + 46 * f.size / f.base
        best = None
        for i in range(1, len(words) - 1):
            for j in range(i + 1, len(words)):
                a = f.getlength(" ".join(words[:i])); b = f.getlength(" ".join(words[i:j])); c = f.getlength(" ".join(words[j:])) + ew
                if max(a, b, c) > HOOK_MAX:
                    continue
                key = (0 if c <= b else 1, max(a, b, c) - min(a, b, c))
                if best is None or key < best[0]:
                    best = (key, i, j)
        if best:
            i, j = best[1], best[2]
            return [" ".join(words[:i]), " ".join(words[i:j]), " ".join(words[j:])], f
    return None


# ---------- main ----------
def encoder():
    """Intel Quick Sync if this PC has it, else software x264."""
    try:
        run(["ffmpeg", "-f", "lavfi", "-i", "color=c=black:s=256x256:d=0.2", "-c:v", "h264_qsv", "-f", "null", "-"])
        return ["-c:v", "h264_qsv", "-global_quality", "20", "-preset", "medium"]
    except subprocess.CalledProcessError:
        return ["-c:v", "libx264", "-preset", "veryfast", "-crf", "18"]


def main(src, out, hook_text=None, words_only=False, no_hook=False):
    ENC = encoder()
    tmp = tempfile.mkdtemp(prefix="reel_")
    wav = os.path.join(tmp, "a.wav")
    run(["ffmpeg", "-y", "-i", src, "-vn", "-ac", "1", "-ar", "16000", wav])
    audio = load_wav(wav)
    dur = len(audio) / 16000
    cache = os.path.splitext(src)[0] + ".words.json"
    if os.path.exists(cache):
        words = json.load(open(cache))
    else:
        words = transcribe(audio)
    words, fixed = fix_words(words)
    if fixed or not os.path.exists(cache):
        json.dump(words, open(cache, "w"))
    if not words:
        sys.exit("No speech found")
    if words_only:  # upload_server.py matches the video to a Hub calendar hook from its opening words
        print("FIRSTWORDS " + json.dumps(" ".join(w["w"] for w in words[:30])))
        return
    t0 = speech_onset(audio, 16000, words[0]["s"])
    t1 = min(dur, words[-1]["e"] + 0.35)
    for w in words:
        w["s"] -= t0; w["e"] -= t0
    for w in words:
        w["s"] = max(0.0, w["s"])
    length = t1 - t0
    src_len = length
    keep, speed = fit_length(words, length)
    if keep:  # over the limit: words move to the shortened timeline so captions stay in sync
        for w in words:
            w["s"], w["e"] = remap(w["s"], keep, speed), remap(w["e"], keep, speed)
        length = sum(b - a for a, b in keep) / speed
        print(f"fit to {MAX_LEN}s: {src_len:.2f}s -> {length:.2f}s ({len(keep) - 1} pauses shortened, speed x{speed:.3f})")
    hook, caps = plan(words, not no_hook)
    if hook_text:  # what he SAID, spelled like the calendar where it's the same word (Olly 2026-11-04), + calendar emoji
        # 2026-11-16: a pause mid-hook cut it to "How to find a ♥️". If the spoken hook is much shorter than the calendar's,
        # take his words up to the end of that first sentence (at most the calendar's length + 5 words).
        cal_n = len(END_EMOJI.sub("", hook_text).split())
        if len(hook[0].split()) < 0.7 * cal_n:
            k = 0
            while k < min(len(words), cal_n + 5):
                k += 1
                if re.search(r"[.?!]$", words[k - 1]["w"].strip()):
                    break
            hook = (" ".join(w["w"].strip() for w in words[:k]).strip(), hook[1], max(hook[2], words[k - 1]["e"]))
        hook = (tidy_hook(merge_hook(hook[0], hook_text)), hook[1], hook[2])
    # Olly's exact wording for one Reel (2026-11-19): <raw>.hook.txt beside the raw video wins over what he said
    exact = src + ".hook.txt"
    if os.path.isfile(exact):
        hook = (open(exact, encoding="utf-8").read().strip(), hook[1], hook[2])
    json.dump({"trim": [t0, t1], "length": length, "speed": speed, "hook": hook, "captions": caps}, open(out + ".plan.json", "w"), indent=1)

    # Cover still (Olly 2026-11-10): best frame of him + the hook, drawn into frame 0 in this same encode (no second pass).
    # It also finds where his head is, which places the hook and the captions (2026-11-16).
    cover, cover_info = None, None
    try:
        sys.path.insert(0, HERE)
        import cover_pick
        cover, cover_info = cover_pick.make_cover(src, t0, t1, hook[0])
    except Exception as e:
        print(f"cover: skipped ({e})")
    if no_hook:  # how-to videos for the Daily Practice app (2026-12-04): captions only, no hook, no cover frame; head position still places the captions
        cover = None
    hook_top, cap_top = place(hook[0], (cover_info or {}).get("head_med"), (cover_info or {}).get("head_hook"))
    print(f"placed: hook top {hook_top}px, captions top {cap_top}px (head {(cover_info or {}).get('head_med')})")
    blank = os.path.join(tmp, "blank.png")
    Image.new("RGBA", (W, STRIP_H), (0, 0, 0, 0)).save(blank)
    hp = os.path.join(tmp, "hook.png")
    hook_png(hook[0], hp, hook_top)
    timeline = [] if no_hook else [(hp, 0.0, hook[2])]
    for k, c in enumerate(caps):
        nxt = caps[k + 1]["s"] if k + 1 < len(caps) else length
        end = nxt if nxt - c["e"] < HIDE_GAP else c["e"] + 0.2
        p = os.path.join(tmp, f"c{k:04d}.png")
        caption_png(c["parts"], p, cap_top)
        timeline.append((p, max(c["s"], timeline[-1][2] if timeline else 0), min(end, length)))

    lines, t = ["ffconcat version 1.0"], 0.0
    for p, s, e in timeline:
        if s > t + 0.01:
            lines += [f"file '{blank}'", f"duration {s - t:.3f}"]
            t = s
        if e > t:
            lines += [f"file '{p}'", f"duration {e - t:.3f}"]
            t = e
    lines += [f"file '{blank}'", f"duration {max(0.1, length - t):.3f}", f"file '{blank}'"]
    lst = os.path.join(tmp, "caps.ffconcat")
    open(lst, "w").write("\n".join(l.replace("\\", "/") for l in lines))

    pre, vin, ain = "", "[0:v]", "0:a"
    if keep:  # keep-segments joined back together (+ a tiny speed-up only if the pauses weren't enough)
        for i, (a, b) in enumerate(keep):
            pre += (f"[0:v]trim=start={a:.3f}:end={b:.3f},setpts=PTS-STARTPTS[v{i}];"
                    f"[0:a]atrim=start={a:.3f}:end={b:.3f},asetpts=PTS-STARTPTS[a{i}];")
        pre += "".join(f"[v{i}][a{i}]" for i in range(len(keep))) + f"concat=n={len(keep)}:v=1:a=1[vk][ak];"
        if speed > 1.0005:
            pre += f"[vk]setpts=PTS/{speed:.5f}[vs];[ak]atempo={speed:.5f}[as];"
            vin, ain = "[vs]", "[as]"
        else:
            vin, ain = "[vk]", "[ak]"
    run(["ffmpeg", "-y", "-ss", f"{t0:.3f}", "-t", f"{src_len:.3f}", "-i", src,
         "-f", "concat", "-safe", "0", "-i", lst,
         *(["-i", cover] if cover else []),
         "-filter_complex", pre + f"{vin}scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H},fps=30[v];"
                            f"[1:v]fps=30,format=rgba[c];[v][c]overlay=0:{STRIP_Y}:shortest=0:eof_action=pass"
                            + (",format=yuv420p[o1];[o1][2:v]overlay=0:0:enable='lt(t,0.03)',format=nv12[o]" if cover else ",format=nv12[o]"),
         "-map", "[o]", "-map", ain, "-t", f"{length:.3f}",
         *ENC, "-c:a", "aac", "-b:a", "192k",
         "-movflags", "+faststart", out])
    print(f"done: {out}  trim {t0:.2f}s -> {t1:.2f}s  hook '{hook[0]}'  {len(caps)} captions")
    if cover_info:  # recorded in the plan (recover_ready.py skips Reels that have one)
        pj = json.load(open(out + ".plan.json", encoding="utf-8")); pj["cover"] = cover_info
        json.dump(pj, open(out + ".plan.json", "w"), indent=1)


if __name__ == "__main__":
    for _s in (sys.stdout, sys.stderr):  # emoji in calendar hooks: Windows' cp1252 console encoding crashed the final print
        try:
            _s.reconfigure(encoding="utf-8", errors="replace")
        except Exception:
            pass
    # reel_editor.py RAW [OUT] [--hook "calendar hook"] [--words-only] [--no-hook]
    # --no-hook = captions only (app how-to videos). Run by hand like this, nothing is posted: only upload_server.py posts.
    args, hook_text, words_only, no_hook = [], None, False, False
    a = sys.argv[1:]
    while a:
        x = a.pop(0)
        if x == "--hook":
            hook_text = a.pop(0)
        elif x == "--words-only":
            words_only = True
        elif x == "--no-hook":
            no_hook = True
        else:
            args.append(x)
    src = args[0]
    out = args[1] if len(args) > 1 else os.path.splitext(src)[0] + " - edited.mp4"
    main(src, out, hook_text, words_only, no_hook)
