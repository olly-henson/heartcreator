"""v5 (Olly 2026-12-07): first training = mirror + why they kept falling off + attitude to things going wrong + what to do every day. Brief: mirror-training-v5-brief.html.
v4 (Olly 2026-12-06): PURE Reality Transurfing mirror concept only, nothing about relationships or the program.
Builds training/the-mirror-of-reality.html: member training "The Mirror: Why Results Show Up After You Change".
v3 rebuilt from scratch 2026-12-06 (Olly): the mirror reflects the deep subconscious belief; beliefs = thoughts + feelings
repeated over time; switching/stopping builds no momentum; path = the same image every day. No timeframes.
Same Google Vids frame + helpers as build_bonus_trainings.py (needs the-emotional-resonance-method.html).
Run: python training/build_reality_mirror.py"""
import os, re

HERE = os.path.dirname(os.path.abspath(__file__))
src = open(os.path.join(HERE, 'the-emotional-resonance-method.html'), encoding='utf-8').read()
head = src[:src.index('<div class="stage" id="stage">')]
tail = src[src.index('<button class="fsbtn"'):]
head = head.replace('</style>', '''
/* the mirror of reality (2026-11-29) */
.full { height:100%; border-radius:22px; background:var(--tint); overflow:hidden; }
.full svg { width:100%; height:100%; display:block; }
.full text { font-family:var(--body); }
.draw { stroke-dasharray:1600; stroke-dashoffset:1600; animation:draw 3.2s ease-out .3s forwards; }
@keyframes draw { to { stroke-dashoffset:0; } }
.later { opacity:0; animation:fadein .6s ease-out 2.6s forwards; }
@keyframes fadein { to { opacity:1; } }
.head .sub { text-wrap:balance; max-width:800px; }
.sn { position:absolute; right:40px; bottom:10px; font:700 18px var(--body); color:#9a8fab; }
</style>''', 1)


def slide(eyebrow, title, sub, board, note=''):
    s = '  <!-- %s -->\n  <section class="slide">\n    <div class="cam">Webcam</div>\n    <div class="head">\n' % (note or re.sub('<[^>]+>', '', title))
    s += '      <div class="eyebrow">%s</div>\n      <h1>%s</h1>\n' % (eyebrow, title)
    if sub: s += '      <p class="sub">%s</p>\n' % sub
    return s + '    </div>\n    <div class="board">%s</div>\n  </section>\n' % board


def statement(p, small=''):
    return '<div class="statement"><p>%s</p>%s</div>' % (p, '<small>%s</small>' % small if small else '')


def rows(items):
    return '<div class="rows">%s</div>' % ''.join('<div><i>%d</i><span>%s</span></div>' % (i + 1, t) for i, t in enumerate(items))


def compare(prob, sol):
    def side(cls, pill, strong, text, wave):
        return '<div class="side %s"><span class="pill">%s</span><strong>%s</strong><span>%s</span><span class="wave">%s</span></div>' % (cls, pill, strong, text, wave)
    return '<div class="compare">%s%s</div>' % (side('prob', *prob), side('sol', *sol))


def full(svg, label):
    return '<div class="full"><svg viewBox="0 0 1200 390" role="img" aria-label="%s">%s</svg></div>' % (label, svg)


def t(x, y, text, size=22, fill='var(--ink)', weight=700, anchor='middle', cls=''):
    return '<text x="%d" y="%d" text-anchor="%s" font-size="%d" font-weight="%d" fill="%s"%s>%s</text>' % (
        x, y, anchor, size, weight, fill, ' class="%s"' % cls if cls else '', text)


HEART = 'M0 -6 c0-11-17-15-17-3c0 9 17 18 17 22c0-4 17-13 17-22c0-12-17-8-17 3z'


def person(cx, top=70, scale=1.0, op=1, heart=True, frown=False):
    """simple standing stick figure, head centre at (cx, top)"""
    k = scale
    g = '<g opacity="%s" transform="translate(%d %d) scale(%s)">' % (op, cx, top, k)
    g += '<circle class="fig" cx="0" cy="0" r="30" fill="#fff"/>'
    g += '<circle cx="-10" cy="-4" r="4" fill="var(--ink)"/><circle cx="10" cy="-4" r="4" fill="var(--ink)"/>'
    g += '<path d="%s"' % ('M-9 18 q9 -8 18 0' if frown else 'M-9 12 q9 7 18 0') + ' fill="none" stroke="var(--ink)" stroke-width="4" stroke-linecap="round"/>'
    g += '<path class="fig" d="M0 30 V140 M0 140 L-26 226 M0 140 L26 226 M0 66 L-48 120 M0 66 L48 120"/>'
    if heart:
        g += ('<circle cx="0" cy="84" r="24" fill="var(--violet)" fill-opacity=".25" class="wallglow"/>'
              '<path d="%s" transform="translate(0 84) scale(.8)" fill="#ec4899"/>' % HEART)
    return g + '</g>'


def axes(xl='Time', yl='Results'):
    return ('<path d="M110 40 V330 H1150" fill="none" stroke="var(--soft)" stroke-width="3" stroke-linecap="round"/>'
            + t(1150, 384, xl, 20, 'var(--soft)', 700, 'end')
            + '<text x="70" y="185" text-anchor="middle" font-size="20" font-weight="700" fill="var(--soft)" transform="rotate(-90 70 185)">%s</text>' % yl)


def cycle(nodes, color, bg, line, label):
    """three cards in a row, arrows between them and a loop back underneath"""
    s = ''
    xs = [70, 450, 830]
    for i, (title, text) in enumerate(nodes):
        x = xs[i]
        s += '<rect x="%d" y="40" width="300" height="190" rx="22" fill="%s" stroke="%s" stroke-width="3"/>' % (x, bg, line)
        s += t(x + 34, 88, str(i + 1), 26, color, 800, 'start')
        s += t(x + 150, 88, title, 30, 'var(--ink)', 800)
        for j, ln in enumerate(text):
            s += t(x + 150, 135 + j * 32, ln, 21, 'var(--soft)', 500)
    for x in (378, 758):
        s += '<path d="M%d 135 h56 m-14 -12 l14 12 l-14 12" fill="none" stroke="%s" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/>' % (x, color)
    s += ('<path d="M980 232 V300 Q980 330 950 330 H250 Q220 330 220 300 V246" fill="none" stroke="%s" stroke-width="5" '
          'stroke-dasharray="14 12" stroke-linecap="round"/><path d="M206 260 l14 -16 l14 16" fill="none" stroke="%s" stroke-width="5" '
          'stroke-linecap="round" stroke-linejoin="round"/>') % (color, color)
    s += '<rect x="440" y="312" width="320" height="38" rx="19" fill="#fff"/>' + t(600, 339, label, 20, color, 800)
    return s


# ---- v4: only Vadim Zeland's mirror principle. No relationships, no program, no timeframes.


def mirror(x, y, w, h, inner=''):
    return ('<rect x="%d" y="%d" width="%d" height="%d" rx="%d" fill="#fff" stroke="var(--violet)" stroke-width="6"/>' % (x, y, w, h, w // 2)
            + '<path d="M%d %d l%d -%d M%d %d l%d -%d" stroke="#c4a8e8" stroke-width="5" stroke-linecap="round"/>'
            % (x + w // 6, y + h // 4, w // 6, w // 6, x + w // 6, y + h // 4 + 40, w // 3, w // 3) * (w >= 150)
            + inner)


def clock(cx, cy):
    return ('<g transform="translate(%d %d)"><circle r="26" fill="#fff" stroke="var(--violet)" stroke-width="4"/>'
            '<path d="M0 -14 V0 L10 8" fill="none" stroke="var(--violet)" stroke-width="4" stroke-linecap="round"/></g>' % (cx, cy))


def me(cx, top, scale=1.0, op=1, frown=False):
    return person(cx, top, scale, op, heart=False, frown=frown)


S = []


def bcard(x, w, label, lines, solid=False):
    s = '<rect x="%d" y="70" width="%d" height="230" rx="20" fill="%s" stroke="%s" stroke-width="3"/>' % (
        x, w, 'var(--purple)' if solid else '#fff', 'var(--purple)' if solid else 'var(--line)')
    s += '<text x="%d" y="128" text-anchor="middle" font-size="18" font-weight="800" letter-spacing="3" fill="%s">%s</text>' % (
        x + w // 2, '#e9dcfb' if solid else 'var(--purple)', label)
    return s + ''.join(t(x + w // 2, 185 + i * 34, ln, 24, '#fff' if solid else 'var(--ink)', 700) for i, ln in enumerate(lines))


def couple(cx, top, k=.8):
    """two figures side by side with a heart above them"""
    return (me(cx - 45, top, k) + me(cx + 45, top, k)
            + '<path d="%s" transform="translate(%d %d) scale(1.6)" fill="#ec4899"/>' % (HEART, cx, top - 40))


def bubble(cx, cy, rx, text, color):
    return ('<ellipse cx="%d" cy="%d" rx="%d" ry="32" fill="#fff" stroke="%s" stroke-width="3"/>' % (cx, cy, rx, color)
            + t(cx, cy + 8, text, 21, color, 800))


def arrow(x1, x2, y, label=''):
    return ('<path d="M%d %d H%d m-16 -14 l16 14 l-16 14" fill="none" stroke="var(--violet)" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/>' % (x1, y, x2)
            + (t((x1 + x2) // 2, y - 22, label, 20, 'var(--violet)', 800) if label else ''))


# 1 cover: the formula for finding your person
gc = (me(260, 110, .85, 1, True) + t(260, 352, 'You now', 26, 'var(--ink)', 800)
      + '<path class="draw" d="M360 230 C520 120 700 320 860 210" fill="none" stroke="var(--violet)" stroke-width="5" stroke-dasharray="10 12" stroke-linecap="round"/>'
      + t(610, 150, 'The formula', 28, 'var(--purple)', 800)
      + '<g class="later">' + couple(960, 110) + '</g>' + t(960, 352, 'You and your person', 26, 'var(--ink)', 800))
S.append(slide('Start Here', 'The Formula For <em>Finding Your Person</em>', 'What you need to do, and why it works.',
               full(gc, 'You now, alone, follow the formula and end up with your person'), 'Cover'))

# 2 the formula: change the belief, meet your person
gf = (bubble(170, 42, 150, '&ldquo;It can&rsquo;t happen for me&rdquo;', 'var(--red)') + me(170, 112, .8, 1, True)
      + t(170, 340, 'Now', 26, 'var(--ink)', 800) + t(170, 370, 'The old belief', 18, 'var(--soft)', 600)
      + arrow(340, 450, 200)
      + bubble(600, 42, 150, '&ldquo;It can happen for me&rdquo;', 'var(--green)') + person(600, 112, .8)
      + t(600, 340, '1. Change the belief', 26, 'var(--purple)', 800) + t(600, 370, 'The subconscious belief', 18, 'var(--soft)', 600)
      + arrow(760, 870, 200)
      + '<g class="later">' + couple(1020, 112) + '</g>'
      + t(1020, 340, '2. Meet your person', 26, 'var(--purple)', 800) + t(1020, 370, 'Reality catches up', 18, 'var(--soft)', 600))
S.append(slide('The Formula', 'Change The Belief, <em>Meet Your Person</em>', 'That&rsquo;s the formula. Here&rsquo;s why it works, and how.',
               full(gf, 'Now: the belief it can&rsquo;t happen. Step 1: change the subconscious belief to it can happen. Step 2: meet your person')))

# 3 why it works: reality is a mirror
g1 = (me(300, 90) + t(300, 358, 'You', 26, 'var(--purple)', 800)
      + '<path class="sight" d="M370 175 H500"/>' + clock(435, 130)
      + mirror(510, 15, 200, 315, '<g class="later">' + me(610, 110, .75) + '</g>')
      + t(610, 358, 'Reality', 26, 'var(--purple)', 800)
      + t(790, 140, 'Reality is a mirror.', 32, 'var(--ink)', 800, 'start')
      + t(790, 190, 'It reflects back', 26, 'var(--soft)', 600, 'start')
      + t(790, 224, 'what you believe,', 26, 'var(--soft)', 600, 'start')
      + t(790, 274, 'with a delay.', 30, 'var(--purple)', 800, 'start'))
S.append(slide('Why It Works', 'Because Reality <em>Is A Mirror</em>', 'Vadim Zeland&rsquo;s idea, explained simply.',
               full(g1, 'A person stands in front of a mirror and their reflection appears after a delay')))

# the belief = what you think + what you feel = the image
g2 = (bcard(60, 300, 'WHAT YOU THINK', ['Your thoughts about', 'love, again and again']) + t(410, 200, '+', 50, 'var(--violet)', 800)
      + bcard(460, 300, 'WHAT YOU FEEL', ['The feeling in your', 'body, again and again']) + t(810, 200, '=', 50, 'var(--violet)', 800)
      + bcard(860, 300, 'THE BELIEF', ['The image the', 'mirror reflects'], True))
S.append(slide('The Image', 'The Belief Is <em>The Image</em>', 'What you think and what you feel create the belief. That&rsquo;s what the mirror reflects.',
               full(g2, 'What you think plus what you feel equals the belief, which is the image the mirror reflects')))

# 3 it reflects later
g3 = (t(40, 100, 'A normal mirror', 24, 'var(--ink)', 800, 'start')
      + me(340, 55, .5) + '<path class="sight" d="M380 95 H460"/>'
      + mirror(470, 15, 100, 160, me(520, 60, .4)) + t(620, 104, 'Straight away', 24, 'var(--green)', 800, 'start')
      + '<path d="M40 192 H1160" stroke="var(--line)" stroke-width="3"/>'
      + t(40, 290, 'The mirror of reality', 24, 'var(--ink)', 800, 'start')
      + me(340, 245, .5) + '<path class="sight" d="M380 285 H840"/>' + clock(610, 285)
      + mirror(850, 205, 100, 160, '<g class="later">' + me(900, 250, .4) + '</g>')
      + t(1000, 294, 'Later', 24, 'var(--violet)', 800, 'start'))
S.append(slide('The Delay', 'It Reflects <em>Later</em>', 'So what you see today is the reflection of an old image.',
               full(g3, 'A normal mirror reflects you straight away. The mirror of reality reflects you later')))

# 4a react to it: buy into the old feeling, the mirror sends it back
evs = [(300, 'No text back'), (525, 'Doubts creep in'), (750, 'Date goes nowhere'), (975, 'Engagement post')]
import math
TOP, BOT = 100, 262
def rise(x0, y0, x1, y1, f=.5):
    ang = math.degrees(math.atan2(y1 - y0, x1 - x0))
    return ('<path d="M%d %d L%d %d" stroke="var(--violet)" stroke-width="6" stroke-linecap="round"/>' % (x0, y0, x1, y1)
            + '<text transform="translate(%.1f %.1f) rotate(%.1f)" x="0" y="-12" text-anchor="middle" font-size="16" font-weight="800" fill="var(--violet)">Believe it can happen</text>'
            % (x0 + (x1 - x0) * f, y0 + (y1 - y0) * f, ang))
xs = [x for x, _ in evs]
def mirrorscene(x):
    return (me(x - 92, 304, .27, 1, True)
            + '<rect x="%d" y="290" width="32" height="76" rx="16" fill="#fff" stroke="var(--violet)" stroke-width="3"/>' % (x - 72)
            + me(x - 56, 306, .17, 1, True)
            + '<rect x="%d" y="294" width="142" height="62" rx="14" fill="#fff" stroke="var(--red)" stroke-width="2.5"/>' % (x - 34)
            + '<path d="M%d 318 l-9 6 l9 5" fill="#fff" stroke="var(--red)" stroke-width="2.5" stroke-linejoin="round"/>' % (x - 34)
            + t(x + 37, 320, '&ldquo;See, I knew it', 16, 'var(--red)', 800) + t(x + 37, 342, 'couldn&rsquo;t happen&rdquo;', 16, 'var(--red)', 800))
gr = ('<path d="M110 30 V%d" stroke="var(--soft)" stroke-width="3" stroke-linecap="round"/>' % BOT
      + '<text x="70" y="150" text-anchor="middle" font-size="20" font-weight="700" fill="var(--soft)" transform="rotate(-90 70 150)">Belief</text>'
      + '<path d="M110 %d H1150" fill="none" stroke="var(--soft)" stroke-width="3" stroke-dasharray="6 8" opacity=".6"/>' % BOT
      + t(1150, 284, 'The old belief', 17, 'var(--soft)', 800, 'end')
      + ''.join(rise(x0, BOT, x1, TOP) for x0, x1 in zip([110] + xs[:-1], xs))
      + rise(xs[-1], BOT, 1150, 170, .58)
      + ''.join('<rect x="%d" y="12" width="204" height="46" rx="14" fill="#fff8f7" stroke="var(--red)" stroke-width="3"/>' % (x - 102)
                + t(x, 42, lb, 19, 'var(--red)', 800)
                + '<path d="M%d 60 V88 m-10 -12 l10 12 l10 -12" fill="none" stroke="var(--red)" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/>' % x
                + '<rect x="%d" y="%d" width="24" height="%d" rx="12" fill="var(--red)"/>' % (x - 12, TOP - 6, BOT - TOP + 12)
                + '<text transform="translate(%d %d) rotate(90)" x="0" y="4.5" text-anchor="middle" font-size="12.5" font-weight="800" fill="#fff">Believe it can&rsquo;t happen</text>' % (x, (TOP + BOT) // 2)
                + mirrorscene(x)
                for x, lb in evs))
S.append(slide('Option 1: React To It', 'Your Current <em>Situation</em>', 'You meet someone and it feels like it&rsquo;s happening. Then it fizzles, you&rsquo;re back to &ldquo;it can&rsquo;t happen&rdquo; and you start again.',
               full(gr, 'Line graph: the belief builds, a knock resets it to the old belief, again and again')))

# 4b the mirror: same belief, same love life (top = belief loop, bottom = love life loop, a little later)
def tilt(x0, y0, x1, y1, text, color, size=15, f=.5):
    ang = math.degrees(math.atan2(y1 - y0, x1 - x0))
    return ('<text transform="translate(%.1f %.1f) rotate(%.1f)" x="0" y="%d" text-anchor="middle" font-size="%d" font-weight="800" fill="%s">%s</text>'
            % (x0 + (x1 - x0) * f, y0 + (y1 - y0) * f, ang, -max(10, int(size * .8)), size, color, text))
D = 70
TB, TT, LB, LT = 160, 52, 330, 232
gm = ('<path d="M20 190 H1180" stroke="var(--line)" stroke-width="3"/>'
      + t(30, 28, 'Your belief', 20, 'var(--violet)', 800, 'start')
      + t(30, 214, 'Your love life', 20, '#db2777', 800, 'start'))
prev = 130
for x, _ in evs:
    gm += '<path d="M%d %d L%d %d" stroke="var(--violet)" stroke-width="5" stroke-linecap="round"/>' % (prev, TB, x, TT)
    gm += tilt(prev, TB, x, TT, 'Can happen', 'var(--violet)', 14)
    gm += '<path d="M%d %d V%d" stroke="var(--red)" stroke-width="6" stroke-linecap="round"/>' % (x, TT, TB)
    prev = x
gm += '<path d="M%d %d L1150 100" stroke="var(--violet)" stroke-width="5" stroke-linecap="round"/>' % (prev, TB)
prev = 130 + D
gm += '<path d="M130 %d H%d" stroke="#db2777" stroke-width="5" stroke-linecap="round"/>' % (LB, prev)
for i, (x, _) in enumerate(evs):
    xb = x + D
    gm += '<path d="M%d %d L%d %d" stroke="#db2777" stroke-width="5" stroke-linecap="round"/>' % (prev, LB, xb, LT)
    gm += tilt(prev, LB, xb, LT, 'A few good dates', '#db2777', 14)
    gm += '<path d="M%d %d V%d" stroke="var(--red)" stroke-width="6" stroke-linecap="round"/>' % (xb, LT, LB)
    gm += t(xb - 10, 296, 'It fizzles', 15, 'var(--red)', 800, 'end')
    gm += '<path class="flowdash" d="M%d %d L%d %d" stroke="var(--soft)" stroke-width="2.5" opacity=".7"/>' % (x + 4, TB + 2, xb - 2, LT - 6)
    prev = xb
gm += '<path d="M%d %d L1150 270" stroke="#db2777" stroke-width="5" stroke-linecap="round"/>' % (prev, LB)
gm += t(600, 376, 'The mirror reflects the old belief back to you, again and again.', 20, 'var(--ink)', 800)
# (Same Belief, Same Love Life slide removed by Olly 2026-12-07; drawing gm kept above, unused)

# 4 reality catches up
def yl(x):
    return 296 - (x - 110) * 0.205
g4 = (axes('Time', 'Belief')
      + '<path d="M110 296 H1150" fill="none" stroke="var(--soft)" stroke-width="3" stroke-dasharray="6 8" opacity=".6"/>'
      + t(122, 320, 'The old belief', 18, 'var(--soft)', 800, 'start')
      + '<path class="draw" d="M110 %d L1030 %d" fill="none" stroke="var(--violet)" stroke-width="6" stroke-linecap="round"/>' % (yl(110), yl(1030))
      + ''.join(tilt(x0, yl(x0), x1, yl(x1), 'Believe it can happen', 'var(--violet)', 15)
                for x0, x1 in zip([110] + [x for x, _ in evs][:-1], [x for x, _ in evs]))
      + ''.join('<rect x="%d" y="22" width="204" height="50" rx="14" fill="#fff8f7" stroke="var(--red)" stroke-width="3"/>' % (x - 102)
                + t(x, 54, lb, 19, 'var(--red)', 800)
                + '<path d="M%d 74 V%d m-10 -12 l10 12 l10 -12" fill="none" stroke="var(--red)" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/>' % (x, yl(x) - 10)
                + '<circle cx="%d" cy="%d" r="8" fill="var(--green)"/>' % (x, yl(x))
                + t(x, yl(x) + 34, 'Let it pass', 17, 'var(--green)', 800)
                for x, lb in evs)
      + '<g class="later">' + me(1098, 150, .42) + me(1142, 150, .42) + '<path d="%s" transform="translate(1120 118) scale(.9)" fill="#ec4899"/>' % HEART + t(1120, 266, 'You meet', 19, 'var(--green)', 800) + t(1120, 290, 'your person', 19, 'var(--green)', 800) + '</g>'
      + t(620, 362, 'Let each knock pass, keep the belief, and reality catches up.', 21, 'var(--green)', 800))
S.append(slide('Option 2: Hold The Image', 'Hold It, <em>Reality Catches Up</em>', 'The same things crop up. You feel them, let them pass and keep the image. Hold it long enough and reality reflects the new one.',
               full(g4, 'Line graph: the same knocks hit, each is let pass, the belief keeps climbing without dropping, and you meet your person')))

# the program holds this line
gp = ('<path class="draw" d="M110 %d L1030 %d" fill="none" stroke="var(--violet)" stroke-width="8" stroke-linecap="round"/>' % (yl(110), yl(1030))
      + tilt(110, yl(110), 1030, yl(1030), 'The belief you maintain', 'var(--violet)', 26))
S.append(slide('The Heart Attractor Program', 'Built To Help You <em>Hold This Line</em>', 'This program is here to help you and support you to maintain this belief, every day.',
               full(gp, 'One line: the belief you maintain, climbing steadily')))

# ALTERNATIVE (2026-12-07, from a Zeland "dual mirror" video, own wording): fast side vs slow side
gd = (t(245, 40, 'THE FAST SIDE', 17, 'var(--purple)', 800) + t(245, 72, 'Your belief', 28, 'var(--ink)', 800)
      + person(170, 132, .75)
      + '<rect x="250" y="130" width="190" height="54" rx="27" fill="#fff" stroke="var(--green)" stroke-width="3"/>'
      + t(345, 164, '&ldquo;It can happen&rdquo;', 19, 'var(--green)', 800)
      + t(345, 224, 'Shifts the moment you', 18, 'var(--soft)', 700) + t(345, 248, 'begin to believe', 18, 'var(--soft)', 700)
      + '<rect x="492" y="24" width="86" height="316" rx="16" fill="#3b2457"/>'
      + '<path d="M510 60 l20 -20 M510 100 l46 -46" stroke="#6d4f93" stroke-width="5" stroke-linecap="round"/>'
      + '<path class="sight" d="M440 300 H640"/>' + clock(535, 300)
      + t(535, 372, 'The delay', 20, 'var(--purple)', 800)
      + t(890, 40, 'THE SLOW SIDE', 17, 'var(--purple)', 800) + t(890, 72, 'Your love life', 28, 'var(--ink)', 800)
      + me(720, 132, .75)
      + person(810, 132, .75, .25, False) + t(810, 98, 'On the way', 15, 'var(--soft)', 800)
      + '<rect x="930" y="112" width="96" height="160" rx="16" fill="#fff" stroke="var(--ink)" stroke-width="4"/>'
      + '<rect x="944" y="140" width="68" height="34" rx="10" fill="var(--tint)"/>' + t(978, 162, 'No reply', 14, 'var(--soft)', 800)
      + t(1100, 168, 'Checking', 17, 'var(--red)', 800, 'middle') + t(1100, 190, 'for proof', 17, 'var(--red)', 800, 'middle')
      + t(1100, 212, '= digging up', 17, 'var(--red)', 800, 'middle') + t(1100, 234, 'the seed', 17, 'var(--red)', 800, 'middle')
      + t(890, 336, 'Texts, dates, the empty side of the bed.', 18, 'var(--soft)', 700)
      + t(890, 360, 'The heaviest part, so it moves last.', 18, 'var(--soft)', 700))
ALT = [slide('Why It Takes Time', 'The Mirror Has <em>Two Sides</em>', 'Your belief changes the moment you decide. Your love life moves last. Inside the program, you hold the belief steady every day while it catches up.',
               full(gd, 'Fast side: your belief changes instantly. A thick mirror and a delay. Slow side: your love life, your person on the way, checking your phone for proof is digging up the seed'))]

# 5 why you kept falling off: the stop-start loop
nodes = [('Start', ['A new plan,', 'full of hope.']), ('Look', ['Check the mirror', 'for proof.']),
         ('Nothing yet', ['The reflection', 'hasn&rsquo;t changed.']), ('Old feeling', ['&ldquo;It&rsquo;s not', 'working for me.&rdquo;']),
         ('Stop', ['Drop the image.', 'Find the next one.'])]
g5 = ''
for i, (title, lines) in enumerate(nodes):
    x = 20 + 240 * i
    g5 += '<rect x="%d" y="40" width="200" height="190" rx="22" fill="#fff8f7" stroke="var(--redline)" stroke-width="3"/>' % x
    g5 += t(x + 100, 92, title, 26, 'var(--ink)', 800)
    g5 += ''.join(t(x + 100, 140 + j * 30, ln, 19, 'var(--soft)', 500) for j, ln in enumerate(lines))
    if i < 4:
        g5 += '<path d="M%d 135 h28 m-12 -10 l12 10 l-12 10" fill="none" stroke="var(--red)" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/>' % (x + 204)
g5 += ('<path d="M1120 232 V300 Q1120 330 1090 330 H150 Q120 330 120 300 V246" fill="none" stroke="var(--red)" stroke-width="5" stroke-dasharray="14 12" stroke-linecap="round"/>'
       '<path d="M106 260 l14 -16 l14 16" fill="none" stroke="var(--red)" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/>'
       '<rect x="420" y="312" width="360" height="38" rx="19" fill="#fff"/>' + t(600, 339, 'Start again, from zero', 20, 'var(--red)', 800))
S.append(slide('The Old Loop', 'Why You Kept <em>Falling Off</em>', 'You kept checking the mirror for proof, so you kept starting again.',
               full(g5, 'The stop-start loop: start a new plan, look for proof, nothing yet, the old feeling, stop, start again from zero')))

# 6 every restart proves the old belief
saw = 'M110 300'
for x0 in (110, 460, 810):
    saw += ' L%d 90 C%d 110 %d 200 %d 260 V312' % (x0 + 50, x0 + 120, x0 + 220, x0 + 290)
    if x0 != 810: saw += ' L%d 300' % (x0 + 350)
g6 = (axes('Time', 'Strength') + '<path d="%s" fill="none" stroke="var(--violet)" stroke-width="5" stroke-dasharray="14 12" stroke-linecap="round" stroke-linejoin="round"/>' % saw
      + t(160, 72, 'Plan 1', 20, 'var(--violet)', 800) + t(510, 72, 'Plan 2', 20, 'var(--violet)', 800) + t(860, 72, 'Plan 3', 20, 'var(--violet)', 800)
      + '<path class="draw" d="M110 318 L1150 220" fill="none" stroke="var(--red)" stroke-width="6" stroke-linecap="round"/>'
      + ''.join('<circle cx="%d" cy="%d" r="9" fill="var(--red)"/>' % (x, 318 - 98 * (x - 110) // 1040) + t(x + 16, 318 - 98 * (x - 110) // 1040 - 14, '+ proof', 18, 'var(--red)', 800, 'start') for x in (400, 750, 1100))
      + t(130, 362, '- - Each new plan', 20, 'var(--violet)', 800, 'start')
      + t(400, 362, '&#8212; The belief &ldquo;it can&rsquo;t happen for me&rdquo;', 20, 'var(--red)', 800, 'start'))
S.append(slide('The Old Loop', 'Every Restart Proves <em>The Old Belief</em>', 'Each new plan starts the delay again, and the old belief gets stronger.',
               full(g6, 'Line graph: three plans start and fade, and each time the belief it can&rsquo;t happen gets stronger')))

# 7 the mirror never smiles first
g7 = (me(260, 80, 1, 1, True) + t(260, 352, 'You frown', 26, 'var(--red)', 800)
      + '<path class="sight" d="M330 170 H500"/>'
      + mirror(510, 25, 180, 300, me(600, 105, .8, 1, True)) + t(600, 352, 'It frowns back', 26, 'var(--red)', 800)
      + t(790, 150, 'Waiting for the mirror', 28, 'var(--ink)', 700, 'start')
      + t(790, 188, 'to smile first?', 28, 'var(--ink)', 700, 'start')
      + t(790, 246, 'It never will.', 32, 'var(--purple)', 800, 'start'))
S.append(slide('The Rule', 'The Mirror <em>Never Smiles First</em>', 'You change the image first. Then the reflection changes.',
               full(g7, 'A person frowns at the mirror and the mirror frowns back. It will never smile first')))

# 8 when things go wrong: the fork
g8 = ('<rect x="30" y="125" width="250" height="140" rx="22" fill="#fff" stroke="var(--violet)" stroke-width="4"/>'
      + t(155, 188, 'Something', 28, 'var(--ink)', 800) + t(155, 222, 'goes wrong', 28, 'var(--ink)', 800)
      + '<path d="M282 195 C330 195 340 95 388 95" fill="none" stroke="var(--red)" stroke-width="5" stroke-linecap="round"/>'
      + '<path d="M282 195 C330 195 340 295 388 295" fill="none" stroke="var(--green)" stroke-width="5" stroke-linecap="round"/>'
      + '<rect x="390" y="30" width="420" height="130" rx="22" fill="#fff8f7" stroke="var(--redline)" stroke-width="3"/>'
      + t(414, 76, 'Collapse into it', 28, 'var(--red)', 800, 'start')
      + t(414, 112, 'It becomes proof.', 21, 'var(--soft)', 600, 'start') + t(414, 140, 'You send the old image again.', 21, 'var(--soft)', 600, 'start')
      + '<rect x="390" y="230" width="420" height="130" rx="22" fill="#f6fcf8" stroke="var(--greenline)" stroke-width="3"/>'
      + t(414, 276, 'Let it pass', 28, 'var(--green)', 800, 'start')
      + t(414, 312, 'Feel it, don&rsquo;t feed it.', 21, 'var(--soft)', 600, 'start') + t(414, 340, 'Go back to the image.', 21, 'var(--soft)', 600, 'start')
      + '<path d="M820 95 h50 m-14 -12 l14 12 l-14 12" fill="none" stroke="var(--red)" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/>'
      + '<path d="M820 295 h50 m-14 -12 l14 12 l-14 12" fill="none" stroke="var(--green)" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/>'
      + '<g class="later">' + t(890, 104, 'More of the same', 28, 'var(--red)', 800, 'start')
      + t(890, 304, 'Reality catches up', 28, 'var(--green)', 800, 'start') + '</g>')
S.append(slide('The Turning Point', 'When Things <em>Go Wrong</em>', 'How you meet it decides if you break the loop.',
               full(g8, 'Something goes wrong. Collapse into it and get more of the same, or let it pass and reality catches up')))

# 9 feel it, don't feed it
S.append(slide('Importance', 'Feel It, <em>Don&rsquo;t Feed It</em>', 'Zeland: the more importance you give it, the more of it the mirror sends back.',
               compare(('Feed it', 'The Story', '&ldquo;This always happens to me. It&rsquo;s never going to happen.&rdquo; You go over it again and again.', 'Importance goes up'),
                       ('Feel it', 'The Body', 'Notice where it sits in your body. Stay with it until it lets go on its own. That&rsquo;s DSR.', 'It passes through'))))

# 10 hold the image when reality says otherwise
gh = (axes('Time', 'Reality') + '<path d="M110 90 H1150" fill="none" stroke="var(--violet)" stroke-width="5" stroke-dasharray="14 12" stroke-linecap="round"/>'
      + t(130, 76, 'The belief you maintain', 20, 'var(--violet)', 800, 'start')
      + '<rect x="400" y="110" width="270" height="220" fill="var(--red)" fill-opacity=".07"/>'
      + t(535, 140, 'Someone you liked', 20, 'var(--red)', 800) + t(535, 166, 'says it&rsquo;s not for them', 20, 'var(--red)', 800)
      + '<path d="M110 290 C250 286 350 280 420 290 C500 304 560 318 640 312" fill="none" stroke="var(--green)" stroke-width="6" stroke-linecap="round"/>'
      + '<path class="draw" d="M640 312 C780 300 880 130 1150 100" fill="none" stroke="var(--green)" stroke-width="6" stroke-linecap="round"/>'
      + '<path d="M640 312 C800 314 950 318 1150 316" fill="none" stroke="var(--red)" stroke-width="4" stroke-dasharray="8 10" stroke-linecap="round" opacity=".7"/>'
      + '<g class="later">' + t(1150, 230, 'Hold the image:', 20, 'var(--green)', 800, 'end') + t(1150, 256, 'reality catches up', 20, 'var(--green)', 800, 'end')
      + t(1150, 286, 'Drop it, &ldquo;it never works for me&rdquo;:', 19, 'var(--red)', 800, 'end') + t(1150, 308, 'back where you were', 19, 'var(--red)', 800, 'end') + '</g>')
S.append(slide('The Hardest Part', 'Hold The Image <em>When Reality Says Otherwise</em>', 'This is when holding it matters most.',
               full(gh, 'Line graph: reality dips when someone you liked says it is not for them. Hold the image and reality catches up. Drop it and you get more of the same')))

# real life: day / week / life
def life(i, label, ev, quote):
    x = 20 + 390 * i; cx = x + 185
    return ('<text x="%d" y="48" text-anchor="middle" font-size="18" font-weight="800" letter-spacing="3" fill="var(--purple)">%s</text>' % (cx, label)
            + '<rect x="%d" y="66" width="370" height="114" rx="18" fill="#fff" stroke="var(--line)" stroke-width="3"/>' % x
            + t(cx, 114, ev[0], 24, 'var(--ink)', 800) + t(cx, 146, ev[1], 24, 'var(--ink)', 800)
            + '<rect x="%d" y="194" width="370" height="84" rx="18" fill="#fff8f7" stroke="var(--redline)" stroke-width="3"/>' % x
            + t(cx, 228, quote, 21, 'var(--red)', 800) + t(cx, 258, 'Back where you were', 18, 'var(--soft)', 600)
            + '<rect x="%d" y="290" width="370" height="84" rx="18" fill="#f6fcf8" stroke="var(--greenline)" stroke-width="3"/>' % x
            + t(cx, 324, 'Feel it, let it pass', 21, 'var(--green)', 800) + t(cx, 354, 'Back to the image', 18, 'var(--soft)', 600))
grl = (life(0, 'IN YOUR DAY', ['They don&rsquo;t text', 'you back.'], '&ldquo;Here we go again.&rdquo;')
       + life(1, 'IN YOUR WEEK', ['A date you were excited', 'about goes nowhere.'], '&ldquo;It never works for me.&rdquo;')
       + life(2, 'IN YOUR LIFE', ['Someone you really liked', 'says it&rsquo;s not for them.'], '&ldquo;It can&rsquo;t happen for me.&rdquo;'))
S.append(slide('Real Life', 'What This Looks Like <em>In Real Life</em>', 'Each one is a moment to drop the image, or hold it.',
               full(grl, 'Three examples, a day, a week and a life: buy into the old belief and go back where you were, or feel it, let it pass and go back to the image')))

# 11 what you do every day
def card(n, title, text):
    return '<div class="card"><div class="n">%d</div><strong>%s</strong><span>%s</span></div>' % (n, title, text)
S.append(slide('Every Day', 'What You Do <em>Every Day</em>', 'This is how you change the belief. Any time of day that fits you.',
               '<div class="cards c3">%s%s%s</div>' % (
                   card(1, 'The Meditation', 'Once a day. Put the image and the feeling in.'),
                   card(2, 'Embody Your Symbol', 'Through the day. Bring the feeling back when it slips.'),
                   card(3, 'DSR', 'Whenever an old feeling comes up. Feel it and let it pass.'))))

# 12 this is how you live now
S.append(slide('From Here', 'This Is <em>How You Live Now</em>', '',
               statement('The people who meet their person don&rsquo;t try the hardest. <em>They keep sending the same image when nothing seems to change.</em>',
                         'This isn&rsquo;t a plan you try. It&rsquo;s how you live now.')))

body = '<div class="stage" id="stage">\n\n' + '\n'.join(S) + '\n</div>\n'
page = head.replace('<title>The Emotional Resonance Method</title>', '<title>The Formula For Finding Your Person</title>') + body + tail
n = [0]
def num(m):
    n[0] += 1; return '<section class="slide" data-n="%d"><div class="sn">%d</div>' % (n[0], n[0])
page = re.sub(r'<section class="slide"(?: data-n="\d+")?>', num, page)
open(os.path.join(HERE, 'reality-is-a-mirror-v5.html'), 'w', encoding='utf-8').write(page)
print('reality-is-a-mirror-v5.html: %d slides' % n[0])

# ---- THE GAP: full alternative slideshow (Olly 2026-12-07), from a Zeland dual-mirror video, applied to love + the program. Own wording, no timeframes.
ARROW = '<svg class="arrow" viewBox="0 0 44 44"><path d="M6 22h30m-10-10l10 10-10 10" fill="none" stroke="currentColor" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/></svg>'
def box(small, strong, span, end=False):
    return '<div class="box%s"><small>%s</small><strong>%s</strong><span>%s</span></div>' % (' end' if end else '', small, strong, span)
def card3(n, title, text):
    return '<div class="card"><div class="n">%d</div><strong>%s</strong><span>%s</span></div>' % (n, title, text)
A = []

# 1 cover
g = (me(200, 100, .85, 1, True) + t(200, 350, 'You now', 26, 'var(--ink)', 800)
     + '<rect x="330" y="60" width="540" height="250" rx="22" fill="var(--violet)" fill-opacity=".06" stroke="var(--violet)" stroke-width="3" stroke-dasharray="10 10"/>'
     + t(600, 175, 'The gap', 40, 'var(--purple)', 800) + t(600, 215, 'Where most people give up', 21, 'var(--soft)', 700)
     + '<g opacity=".45">' + couple(1000, 112) + '</g>' + t(1000, 350, 'You and your person', 26, 'var(--ink)', 800))
A.append(slide('The Gap', 'Why It Hasn&rsquo;t <em>Happened Yet</em>', 'And what to do while you wait for your person.', full(g, 'You now, the gap, then you and your person'), 'Cover'))

# 2 the change starts before you see it
A.append(slide('Believe', 'The Change Starts <em>Before You See It</em>', 'The moment you begin to believe, it lands inside you. Your love life is the last thing to move, not the first.',
               '<div class="chain">' + box('Instant', 'You begin to believe', '&ldquo;It can happen for me.&rdquo;') + ARROW
               + box('Instant', 'Your belief shifts', 'Inside, it&rsquo;s already changed.') + ARROW
               + box('Last to move', 'Your love life', 'Texts, dates, your person.', True) + '</div>'))

# 3 two sides
A.append(slide('Why It Takes Time', 'The Mirror Has <em>Two Sides</em>', 'Inside, it shifts the moment you begin to believe. Your love life is the heavy side, so it moves last.',
               full(gd, 'Fast side: your belief. A thick mirror and a delay. Slow side: your love life')))

# 4 the gap timeline
g = ('<path d="M100 200 H1110" stroke="var(--soft)" stroke-width="4" stroke-linecap="round"/><path d="M1096 188 l14 12 l-14 12" fill="none" stroke="var(--soft)" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/>'
     + '<rect x="200" y="90" width="740" height="210" rx="18" fill="var(--soft)" fill-opacity=".07"/>'
     + t(570, 135, 'The gap', 32, 'var(--purple)', 800) + t(570, 168, 'Your love life still looks the same', 20, 'var(--soft)', 700)
     + '<circle cx="200" cy="200" r="16" fill="var(--violet)"/>' + t(200, 250, 'You begin to believe', 22, 'var(--violet)', 800) + t(200, 278, '&ldquo;It can happen&rdquo;', 19, 'var(--soft)', 700)
     + '<circle cx="860" cy="200" r="12" fill="var(--red)"/>' + t(860, 250, 'Most people quit here,', 20, 'var(--red)', 800) + t(860, 276, 'often close to the end', 20, 'var(--red)', 800)
     + '<circle cx="1000" cy="200" r="16" fill="var(--green)"/>' + t(1020, 150, 'Your person', 22, 'var(--green)', 800)
     + t(600, 360, 'The gap is normal. It doesn&rsquo;t mean it isn&rsquo;t coming.', 24, 'var(--ink)', 800))
A.append(slide('The Gap', 'Most People Quit <em>In The Gap</em>', 'Not at the start. In the middle, when nothing outside has changed yet.', full(g, 'Timeline: you begin to believe, the gap, your person. Most people quit in the gap, close to the end')))

# 5 delay is not a no
A.append(slide('The Delay', 'The Delay Is <em>Not A No</em>', 'A ship turns slower than a bike. Heavy things take longer to move.',
               compare(('How it feels', '&ldquo;It&rsquo;s Not Working&rdquo;', 'Nothing has changed, so you believe nothing will.', 'You take it as a verdict'),
                       ('What it is', 'It&rsquo;s Moving', 'The delay means you&rsquo;re moving something real and heavy: your love life.', 'You take it as a receipt'))))

# 6 image + reflection = reality
g = (bcard(30, 330, 'YOUR IMAGE', ['The belief', 'you hold']) + t(415, 200, '+', 50, 'var(--violet)', 800)
     + bcard(440, 330, 'THE REFLECTION', ['What&rsquo;s showing', 'up right now']) + t(805, 200, '=', 50, 'var(--violet)', 800)
     + bcard(830, 340, 'YOUR REALITY', ['Both of them,', 'together'], True))
A.append(slide('The Formula', 'The Reflection Is <em>Only Half Of It</em>', 'Today&rsquo;s reflection is never the whole story. What you hold inside is the other half.',
               full(g, 'Your image plus the reflection equals your reality')))

# 7 checking loop
A.append(slide('The Loop', 'Checking Keeps You <em>In The Loop</em>', 'You look at the reflection, feel it, and hand the mirror the same picture again.',
               full(cycle([('Check', ['Your phone, the apps,', 'their socials.']),
                           ('Feel', ['&ldquo;Nothing. It&rsquo;s', 'never going to happen.&rdquo;']),
                           ('Send', ['That feeling becomes', 'the image again.'])],
                          'var(--red)', '#fff8f7', 'var(--redline)', 'More of the same'),
                    'Check, feel, send the same image again, more of the same')))

# 8 old evidence
g = ('<path d="M100 200 H1110" stroke="var(--soft)" stroke-width="4" stroke-linecap="round"/><path d="M1096 188 l14 12 l-14 12" fill="none" stroke="var(--soft)" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/>'
     + '<circle cx="260" cy="200" r="16" fill="var(--red)"/>' + t(260, 250, 'Before', 24, 'var(--red)', 800) + t(260, 280, 'The old belief', 20, 'var(--soft)', 700)
     + '<path class="draw" d="M260 180 C400 40 820 40 940 180" fill="none" stroke="var(--red)" stroke-width="4" stroke-dasharray="8 10"/>'
     + clock(600, 76) + t(600, 130, 'the delay', 20, 'var(--red)', 800)
     + '<circle cx="940" cy="200" r="16" fill="var(--violet)"/>' + t(940, 250, 'Now', 24, 'var(--violet)', 800) + t(940, 280, 'What you see today', 20, 'var(--soft)', 700)
     + t(600, 350, 'You&rsquo;re judging your new belief with evidence from the old one.', 25, 'var(--ink)', 800))
A.append(slide('Old News', 'Today Is <em>Old Evidence</em>', 'The love life you see today was made by the belief you held before you changed anything.',
               full(g, 'Timeline: the old belief, the delay, what you see today')))

# 9 tar
A.append(slide('Forcing', 'Forcing Makes It <em>Harder</em>', 'Tar goes hard when you hit it and soft when you press it slowly. Love works the same way.',
               compare(('Forcing', 'Punch The Tar', 'Chasing, overanalysing every text, checking, pushing for answers.', 'It goes hard'),
                       ('Steady', 'Press Slowly', 'Calm, certain, the same practice every day. No rush, no grip.', 'It gives way'))))

# 10 the seed
SOIL = '#d9c7b0'
g = ('<rect x="40" y="220" width="500" height="150" rx="16" fill="%s"/>' % SOIL
     + '<ellipse cx="290" cy="290" rx="22" ry="14" fill="#8a6a45"/>'
     + '<path d="M280 300 q-20 30 -40 40 M295 302 q5 30 -5 50 M305 298 q25 25 45 30" stroke="#8a6a45" stroke-width="4" fill="none" stroke-linecap="round"/>'
     + '<path d="M290 276 V150" stroke="var(--green)" stroke-width="7" stroke-linecap="round"/>'
     + '<path d="M290 190 q-50 -10 -60 -50 q45 0 60 50 M290 170 q45 -15 55 -55 q-45 5 -55 55" fill="var(--green)"/>'
     + t(290, 70, 'Leave it', 30, 'var(--green)', 800) + t(290, 104, 'It grows', 22, 'var(--soft)', 700)
     + '<rect x="660" y="220" width="500" height="150" rx="16" fill="%s"/>' % SOIL
     + '<path d="M860 220 q50 60 100 0" fill="#b59a7c"/>'
     + '<ellipse cx="930" cy="190" rx="22" ry="14" fill="#8a6a45"/>'
     + '<path d="M920 200 q-10 12 -6 22" stroke="#8a6a45" stroke-width="4" fill="none" stroke-linecap="round"/>'
     + '<rect x="980" y="120" width="30" height="80" rx="8" fill="#9b86b8" transform="rotate(30 995 160)"/>'
     + '<path d="M960 196 l30 -26 l20 22 z" fill="#6d4f93"/>'
     + t(910, 70, 'Dig it up to check', 30, 'var(--red)', 800) + t(910, 104, 'It can&rsquo;t grow', 22, 'var(--soft)', 700)
     + t(910, 320, 'Checking for proof', 22, '#5c4630', 800))
A.append(slide('Leave It', 'Don&rsquo;t Dig Up <em>The Seed</em>', 'Every time you check for proof, you dig it up. Plant it, then leave it to grow.',
               full(g, 'Left: a seed left in the soil grows. Right: a seed dug up to check cannot grow')))

# 11 the half-second
A.append(slide('The Practice', 'Catch <em>The Half-Second</em>', 'The practice isn&rsquo;t the checking. It&rsquo;s the moment straight after.',
               '<div class="chain">' + box('1', 'You check', 'No reply. No one new.') + ARROW
               + box('2', 'The moment after', 'Frustration starts turning into a story.') + ARROW
               + box('3', 'Catch it', 'Feel it, let it pass. Don&rsquo;t make it the image.', True) + '</div>'))

# 12 inside the program
A.append(slide('The Heart Attractor Program', 'What We Do <em>Inside The Program</em>', 'Everything is built to help you hold the belief while your love life catches up.',
               '<div class="cards c3">%s%s%s</div>' % (
                   card3(1, 'The Meditation', 'Once a day. Hold the image, calm and steady.'),
                   card3(2, 'Embody Your Symbol', 'Through the day. The slow, warm pressure.'),
                   card3(3, 'DSR', 'In the half-second. Feel it in your body and let it pass.'))))

# 13 one line
A.append(slide('In The Moment', 'One Line <em>For The Gap</em>', '',
               statement('When you check and it isn&rsquo;t there yet, say: <em>&ldquo;It&rsquo;s still catching up.&rdquo;</em>',
                         'You&rsquo;re not pretending it&rsquo;s fine. You&rsquo;re just not turning what you see into what you believe.')))

# 14 close
A.append(slide('Right Now', 'If You&rsquo;re <em>In The Gap</em>', '',
               statement('Nothing has gone wrong. <em>It&rsquo;s on its way.</em>', 'Hold the belief. Let your love life catch up.')))

ALT = A

# separate preview for the alternative slide (Olly 2026-12-07)
alt_body = '<div class="stage" id="stage">' + chr(10) + chr(10).join(ALT) + chr(10) + '</div>' + chr(10)
alt = head.replace('<title>The Emotional Resonance Method</title>', '<title>Why It Hasn&rsquo;t Happened Yet</title>') + alt_body + tail
m = [0]
def num2(_):
    m[0] += 1; return '<section class="slide" data-n="%d"><div class="sn">%d</div>' % (m[0], m[0])
alt = re.sub(r'<section class="slide"(?: data-n="\d+")?>', num2, alt)
open(os.path.join(HERE, 'mirror-two-sides-alt.html'), 'w', encoding='utf-8').write(alt)
print('mirror-two-sides-alt.html: %d slides' % m[0])

# ---- HOLD THE BELIEF: new separate slideshow, built slide by slide (Olly 2026-12-07). No timeframes.
H = []
H.append(slide('The Plan', 'The Plan To Meet <em>Your Person</em>', 'Change the belief, and your love life follows.',
               full(gf, 'Now: alone, believing it can&rsquo;t happen. Step 1: change the belief to it can happen. Step 2: meet your person')))
dots = ''.join('<circle cx="%d" cy="110" r="6" fill="#fff" stroke="var(--violet)" stroke-width="3"/>' % x for x in range(170, 1100, 90))
g = ('<path d="M110 110 H1150" stroke="var(--violet)" stroke-width="8" stroke-linecap="round"/>' + dots
     + t(110, 76, 'Your belief: &ldquo;It can happen&rdquo;', 22, 'var(--violet)', 800, 'start')
     + t(1150, 76, 'Held, day after day', 18, 'var(--soft)', 700, 'end')
     + '<path d="M110 300 H230 l20 26 l20 -26 H430 l20 26 l20 -26 H630 l20 26 l20 -26 H850" fill="none" stroke="var(--red)" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/>'
     + t(110, 278, 'What you see', 22, 'var(--red)', 800, 'start')
     + t(250, 360, 'No reply', 18, 'var(--red)', 800) + t(450, 360, 'It fizzles', 18, 'var(--red)', 800) + t(650, 360, 'Another wedding', 18, 'var(--red)', 800)
     + '<path d="M480 130 V280 M470 140 l10 -12 l10 12 M470 270 l10 12 l10 -12" fill="none" stroke="var(--soft)" stroke-width="3" stroke-linecap="round" stroke-linejoin="round" opacity=".7"/>'
     + t(500, 212, 'The gap', 22, 'var(--soft)', 800, 'start')
     + '<g class="later">' + t(1100, 250, 'Reality', 22, 'var(--green)', 800, 'end') + t(1100, 276, 'catches up', 22, 'var(--green)', 800, 'end') + '</g>'
     + '<path class="draw" d="M850 300 C960 300 1030 150 1150 118" fill="none" stroke="var(--green)" stroke-width="6" stroke-linecap="round"/>')
# slide 2 picture: assured figure, distractions bounce off
CX, CY, R = 600, 196, 150
fig = ('<g transform="translate(600 96)"><circle class="fig" cx="0" cy="0" r="30" fill="#fff"/>'
       '<circle cx="-10" cy="-5" r="4" fill="var(--ink)"/><circle cx="10" cy="-5" r="4" fill="var(--ink)"/>'
       '<path d="M-11 10 q11 10 22 0" fill="none" stroke="var(--ink)" stroke-width="4" stroke-linecap="round"/>'
       '<path class="fig" d="M0 30 V140 M0 140 L-32 222 M0 140 L32 222 M0 66 L-44 98 L-16 126 M0 66 L44 98 L16 126"/>'
       '<circle cx="0" cy="84" r="24" fill="var(--violet)" fill-opacity=".25" class="wallglow"/>'
       '<path d="%s" transform="translate(0 84) scale(.8)" fill="#ec4899"/></g>' % HEART)
ga = ('<circle cx="%d" cy="%d" r="%d" fill="var(--violet)" fill-opacity=".07" stroke="var(--violet)" stroke-width="3" stroke-dasharray="4 10" class="breathe"/>' % (CX, CY, R)
      + fig
      + '<rect x="440" y="4" width="320" height="44" rx="22" fill="#fff" stroke="var(--green)" stroke-width="3"/>'
      + t(600, 33, '&ldquo;I&rsquo;m going to meet my person.&rdquo;', 18, 'var(--green)', 800))
INK = 'var(--ink)'
def ic_phone(x, y):
    return ('<rect x="%d" y="%d" width="44" height="76" rx="9" fill="#fff" stroke="%s" stroke-width="3"/>' % (x - 22, y - 38, INK)
            + '<rect x="%d" y="%d" width="30" height="16" rx="7" fill="var(--violet)"/>' % (x - 13, y - 26)
            + t(x + 15, y - 1, 'Seen', 10, 'var(--soft)', 800, 'end')
            + '<path d="M%d %d h12" stroke="%s" stroke-width="3" stroke-linecap="round"/>' % (x - 6, y + 30, INK))
def ic_doubt(x, y):
    return (me(x - 18, y - 6, .24, 1, True)
            + '<circle cx="%d" cy="%d" r="3.5" fill="#d9cfe6"/><circle cx="%d" cy="%d" r="5" fill="#d9cfe6"/>' % (x - 4, y - 16, x + 4, y - 25)
            + '<ellipse cx="%d" cy="%d" rx="22" ry="15" fill="#d9cfe6"/>' % (x + 16, y - 38) + t(x + 16, y - 31, '?', 22, 'var(--red)', 900))
def ic_invite(x, y):
    return ('<rect x="%d" y="%d" width="64" height="46" rx="4" fill="#fff" stroke="%s" stroke-width="3"/>' % (x - 32, y - 23, INK)
            + '<path d="M%d %d L%d %d L%d %d" fill="none" stroke="%s" stroke-width="3" stroke-linejoin="round"/>' % (x - 32, y - 23, x, y + 2, x + 32, y - 23, INK)
            + '<path d="%s" transform="translate(%d %d) scale(.55)" fill="#ec4899"/>' % (HEART, x, y + 12))
def ic_cal(x, y):
    return ('<rect x="%d" y="%d" width="58" height="58" rx="7" fill="#fff" stroke="%s" stroke-width="3"/>' % (x - 29, y - 29, INK)
            + '<rect x="%d" y="%d" width="58" height="15" rx="6" fill="var(--red)"/>' % (x - 29, y - 29)
            + '<path d="M%d %d l30 30 M%d %d l-30 30" stroke="var(--red)" stroke-width="4" stroke-linecap="round"/>' % (x - 15, y - 10, x + 15, y - 10))
def ic_couples(x, y):
    o = ''
    for cx in (x - 18, x + 20):
        o += me(cx - 8, y - 12, .2) + me(cx + 8, y - 12, .2)
        o += '<path d="%s" transform="translate(%d %d) scale(.4)" fill="#ec4899"/>' % (HEART, cx, y - 32)
    return o
def ic_picky(x, y):
    o = ('<rect x="%d" y="%d" width="50" height="64" rx="6" fill="#fff" stroke="%s" stroke-width="3"/>' % (x - 25, y - 32, INK)
         + '<rect x="%d" y="%d" width="20" height="9" rx="3" fill="%s"/>' % (x - 10, y - 37, INK))
    for k in range(3):
        yy = y - 16 + k * 16
        o += '<path d="M%d %d l8 8 M%d %d l-8 8" stroke="var(--red)" stroke-width="3" stroke-linecap="round"/>' % (x - 17, yy - 4, x - 9, yy - 4)
        o += '<path d="M%d %d h22" stroke="#bbb" stroke-width="3" stroke-linecap="round"/>' % (x - 3, yy)
    return o
noise = [(30, 70, ic_phone, 'No reply.', 'Seen, nothing.'), (30, 196, ic_doubt, 'What if it', 'never happens?'), (30, 322, ic_invite, 'Another', 'wedding invite'),
         (870, 70, ic_cal, 'Date', 'cancelled'), (870, 196, ic_couples, 'Everyone else', 'is settled'), (870, 322, ic_picky, 'Maybe I&rsquo;m', 'too picky')]
import math as _m
for x0, by, icon, l1, l2 in noise:
    left = x0 < CX
    ga += '<rect x="%d" y="%d" width="300" height="108" rx="18" fill="#fff8f7" stroke="var(--redline)" stroke-width="3"/>' % (x0, by - 54)
    ga += icon(x0 + 62, by + 4)
    ga += t(x0 + 122, by - 2, l1, 19, 'var(--red)', 800, 'start') + t(x0 + 122, by + 24, l2, 19, 'var(--red)', 800, 'start')
    ex = x0 + 306 if left else x0 - 6
    a_ = _m.atan2(by - CY, ex - CX)
    px, py = CX + (R + 6) * _m.cos(a_), CY + (R + 6) * _m.sin(a_)
    ga += '<path d="M%d %d L%.0f %.0f" stroke="var(--red)" stroke-width="3" stroke-dasharray="5 7" opacity=".6"/>' % (ex, by, px, py)
    ga += ''.join('<path d="M%.0f %.0f l%.0f %.0f" stroke="var(--red)" stroke-width="3" stroke-linecap="round" opacity=".7"/>'
                  % (px, py, 12 * _m.cos(a_ + d), 12 * _m.sin(a_ + d)) for d in (-.7, 0, .7))
ga += t(600, 378, 'Steady. Sure. Nothing shakes it.', 22, 'var(--purple)', 800)
H.append(slide('Your Goal In The Program', 'Believe It Long Enough <em>For It To Happen</em>',
               'Your goal is to maintain the belief that it can happen for you, for long enough that it actually does.',
               full(ga, 'A calm, sure figure with a glowing heart says I am going to meet my person. Distractions around them, no reply, doubts, weddings, bounce off')))

# 3 real life: people decide, believe, then stop too soon
def ic_scale(x, y):
    return (me(x, y - 36, .23, 1, True)
            + '<rect x="%d" y="%d" width="64" height="18" rx="6" fill="#fff" stroke="var(--ink)" stroke-width="3"/>' % (x - 32, y + 16)
            + '<rect x="%d" y="%d" width="22" height="10" rx="2" fill="var(--redbg)" stroke="var(--red)" stroke-width="1.5"/>' % (x - 11, y + 20)
            + t(x, y + 46, 'No change', 13, 'var(--red)', 800))
def ic_sales(x, y):
    return ('<rect x="%d" y="%d" width="64" height="44" rx="5" fill="#fff" stroke="var(--ink)" stroke-width="3"/>' % (x - 32, y - 30)
            + '<path d="M%d %d h-10 l-4 8 h28 l-4 -8 z" fill="var(--ink)"/>' % (x + 5, y + 14)
            + '<path d="M%d %d H%d" stroke="var(--red)" stroke-width="3" stroke-linecap="round"/>' % (x - 24, y + 4, x + 24)
            + t(x, y - 6, '0 sales', 12, 'var(--red)', 800)
            + t(x, y + 42, 'Nothing yet', 13, 'var(--red)', 800))
def ic_fizzle(x, y):
    return ('<path d="%s" transform="translate(%d %d) scale(1.6)" fill="#ec4899"/>' % (HEART, x, y - 2)
            + '<path d="M%d %d l-6 10 l8 8 l-6 12" fill="none" stroke="#fff" stroke-width="4" stroke-linejoin="round"/>' % (x, y - 12)
            + t(x, y + 42, 'It fizzles', 13, 'var(--red)', 800))
rows3 = [('&ldquo;I&rsquo;m ready to', 'lose weight.&rdquo;', 'The scale doesn&rsquo;t move'),
         ('&ldquo;I&rsquo;m ready to', 'build my business.&rdquo;', 'No sales yet'),
         ('&ldquo;I&rsquo;m ready to', 'meet my person.&rdquo;', 'Another date fizzles')]
g = ''
for i, (q1, q2, knock) in enumerate(rows3):
    y = 8 + i * 128
    last = i == 2
    g += '<rect x="16" y="%d" width="300" height="104" rx="16" fill="#fff" stroke="%s" stroke-width="3"/>' % (y + 4, 'var(--violet)' if last else 'var(--line)')
    g += [ic_scale, ic_sales, ic_fizzle][i](66, y + 56)
    g += t(118, y + 50, q1, 19, 'var(--ink)', 800, 'start') + t(118, y + 76, q2, 19, 'var(--ink)', 800, 'start')
    g += '<path d="M350 %d H640" stroke="var(--violet)" stroke-width="6" stroke-linecap="round"/>' % (y + 36)
    g += t(360, y + 24, 'Believes it', 15, 'var(--violet)', 800, 'start')
    g += '<path d="M640 %d V%d" stroke="var(--red)" stroke-width="6" stroke-linecap="round"/>' % (y + 36, y + 96)
    g += t(630, y + 24, knock, 15, 'var(--red)', 800, 'end')
    g += '<path d="M640 %d H1150" stroke="var(--soft)" stroke-width="4" stroke-linecap="round" opacity=".55"/>' % (y + 96)
    g += t(660, y + 86, 'Stops believing. Life stays the same.', 15, 'var(--red)', 800, 'start')
    g += '<path d="M650 %d H1126" stroke="var(--green)" stroke-width="3" stroke-dasharray="6 9" stroke-linecap="round" opacity=".55"/>' % (y + 36)
    g += '<circle cx="1138" cy="%d" r="11" fill="none" stroke="var(--green)" stroke-width="3" stroke-dasharray="4 4"/>' % (y + 36)
    g += t(1150, y + 64, 'Where it would have changed', 15, 'var(--green)', 800, 'end')
H.append(slide('Real Life', 'Most People Stop <em>Too Soon</em>', 'They decide, they believe it and they start. The outside doesn&rsquo;t change fast enough, the belief drops and nothing changes.',
               full(g, 'Three examples: ready to lose weight, build a business, meet my person. Each believes it, hits a knock, stops believing, and life stays the same before the point where it would have changed')))

# what is a belief? (before the mirror)
def bcard2(x, w, label, lines, ex, solid=False):
    c = bcard(x, w, label, lines, solid)
    return c + t(x + w // 2, 268, ex, 18, '#f3e8ff' if solid else 'var(--red)', 800)
gb = (bcard2(25, 250, 'THOUGHTS', ['What you keep', 'telling yourself'], '&ldquo;It never works for me&rdquo;')
      + t(300, 200, '+', 46, 'var(--violet)', 800)
      + bcard2(325, 250, 'FEELINGS', ['What you keep', 'feeling inside'], 'That sinking feeling')
      + t(600, 200, '+', 46, 'var(--violet)', 800)
      + bcard2(625, 250, 'REPEATED', ['Again and again', 'and again'], 'Until it&rsquo;s automatic')
      + t(900, 200, '=', 46, 'var(--violet)', 800)
      + bcard2(925, 250, 'YOUR BELIEF', ['Running quietly', 'underneath'], 'At the subconscious level', True))
PARKED_B = []  # What Is A Belief?: removed by Olly for now (2026-12-07)
PARKED_B.append(slide('The Subconscious', 'What Is <em>A Belief?</em>',
               'The thoughts and feelings you keep having, again and again, until they run underneath without you noticing.',
               full(gb, 'Thoughts plus feelings, repeated again and again, equal your belief, running at the subconscious level')))

# 4 reality is a mirror, with a delay (Reality Transurfing)
gm4 = (me(300, 90) + t(300, 358, 'You', 26, 'var(--purple)', 800)
       + '<path class="sight" d="M370 175 H500"/>' + clock(435, 130)
       + mirror(510, 15, 200, 315, '<g class="later">' + me(610, 110, .75) + '</g>')
       + t(610, 358, 'Your love life', 26, 'var(--purple)', 800)
       + t(780, 110, 'Reality is a mirror.', 32, 'var(--ink)', 800, 'start')
       + t(780, 158, 'It reflects back', 26, 'var(--soft)', 600, 'start')
       + t(780, 192, 'what you believe,', 26, 'var(--soft)', 600, 'start')
       + t(780, 240, 'with a delay.', 30, 'var(--purple)', 800, 'start')
       + '<path d="M780 290 H1150" stroke="var(--line)" stroke-width="3"/>'
       + t(780, 324, 'From Reality Transurfing by Vadim Zeland,', 17, 'var(--soft)', 700, 'start')
       + t(780, 348, 'a Russian author and former quantum physicist.', 17, 'var(--soft)', 700, 'start'))
H.append(slide('Reality Transurfing', 'Reality Is A Mirror, <em>With A Delay</em>', 'Not knowing this is what&rsquo;s kept your love life stuck in the same place for so long.',
               full(gm4, 'You look into the mirror of reality and your love life reflects back what you believe, with a delay')))

# 5 the mirror reflects the subconscious belief (iceberg)
WATER, ICE, ICEL = '#e4eef9', '#ffffff', '#9bb7d4'
g5 = ('<rect x="0" y="120" width="1200" height="270" fill="%s"/>' % WATER
      + '<path d="M0 120 H1200" stroke="%s" stroke-width="3"/>' % ICEL
      + '<polygon points="255,120 335,46 415,120" fill="%s" stroke="%s" stroke-width="3"/>' % (ICE, ICEL)
      + '<polygon points="150,120 520,120 575,250 470,372 200,372 105,240" fill="%s" stroke="%s" stroke-width="3"/>' % (ICE, ICEL)
      + t(30, 108, 'CONSCIOUS', 14, 'var(--soft)', 800, 'start') + t(30, 146, 'SUBCONSCIOUS', 14, 'var(--soft)', 800, 'start')
      + t(430, 64, 'What you say:', 17, 'var(--soft)', 700, 'start') + t(430, 92, '&ldquo;It can happen.&rdquo;', 22, 'var(--green)', 800, 'start')
      + t(340, 214, 'What you believe underneath:', 18, 'var(--soft)', 700)
      + t(340, 252, '&ldquo;It can&rsquo;t happen', 28, 'var(--red)', 800) + t(340, 288, 'for me.&rdquo;', 28, 'var(--red)', 800)
      + '<path class="sight" d="M585 250 H770"/>' + t(678, 236, 'What it reflects', 16, 'var(--purple)', 800)
      + mirror(780, 20, 180, 300, me(870, 110, .8, 1, True))
      + t(870, 356, 'Your love life', 24, 'var(--purple)', 800)
      + t(985, 160, 'The old belief,', 20, 'var(--red)', 800, 'start') + t(985, 186, 'reflected back', 20, 'var(--red)', 800, 'start'))
PARKED = []  # iceberg + sinks-in: parked until Olly asks for them (2026-12-07)
PARKED.append(slide('The Subconscious', 'The Mirror Reflects What You <em>Believe Underneath</em>',
               'You can say it can happen. The mirror reflects what you believe underneath, which is why deciding hasn&rsquo;t been enough.',
               full(g5, 'An iceberg: above the water you say it can happen, below the water you believe it can&rsquo;t. The mirror reflects the part below')))

# 6 hold it until it sinks in
g6 = (axes('Time', 'Belief')
      + '<path d="M110 300 L150 92 H1150" fill="none" stroke="var(--violet)" stroke-width="4" stroke-dasharray="12 10" stroke-linecap="round" stroke-linejoin="round"/>'
      + t(170, 76, 'What you say you believe', 19, 'var(--violet)', 800, 'start')
      + '<path class="draw" d="M110 302 C420 298 720 220 1000 104 L1150 96" fill="none" stroke="var(--purple)" stroke-width="7" stroke-linecap="round"/>'
      + t(250, 286, 'What you believe underneath', 19, 'var(--purple)', 800, 'start')
      + '<g class="later"><circle cx="1000" cy="104" r="11" fill="var(--green)"/>'
      + t(985, 150, 'It sinks in. Now the mirror', 19, 'var(--green)', 800, 'end') + t(985, 174, 'reflects it.', 19, 'var(--green)', 800, 'end') + '</g>'
      + t(130, 366, 'Every day: the meditation  &#183;  embody your symbol  &#183;  DSR', 18, 'var(--purple)', 800, 'start'))
PARKED.append(slide('Why It Takes Time', 'Hold It Until It <em>Sinks In</em>',
               'At first the new belief is only in your head. Feel it every day and it sinks in. Then the mirror reflects it.',
               full(g6, 'Graph: what you say you believe jumps up straight away; what you believe underneath rises slowly with daily practice until it sinks in and the mirror reflects it')))

# timeline: realistic ups and downs, belief held all the way through
pts = [(40,190),(130,150),(200,240),(320,140),(440,244),(560,138),(680,240),(800,146),(900,240),(985,160),(1060,54)]
def cr(pts):
    d = 'M%d %d' % pts[0]
    for i in range(len(pts) - 1):
        p0 = pts[max(i - 1, 0)]; p1 = pts[i]; p2 = pts[i + 1]; p3 = pts[min(i + 2, len(pts) - 1)]
        c1 = (p1[0] + (p2[0] - p0[0]) / 6, p1[1] + (p2[1] - p0[1]) / 6)
        c2 = (p2[0] - (p3[0] - p1[0]) / 6, p2[1] - (p3[1] - p1[1]) / 6)
        d += ' C%.0f %.0f %.0f %.0f %d %d' % (c1 + c2 + p2)
    return d
gtl = ('<path class="draw" d="M40 50 H1060" stroke="var(--violet)" stroke-width="7" stroke-linecap="round"/>'
       + t(40, 30, 'Your belief: &ldquo;It can happen for me&rdquo;. Held all the way through.', 19, 'var(--violet)', 800, 'start')
       + '<path d="%s" fill="none" stroke="#9a8fab" stroke-width="4" stroke-linecap="round"/>' % cr(pts)
       + t(40, 222, 'Your days', 15, 'var(--soft)', 800, 'start')
       + '<circle cx="1060" cy="52" r="10" fill="var(--green)"/>' + t(1058, 146, 'Reality catches up', 15, 'var(--green)', 700, 'start')
       + '<g class="later">' + me(1124, 64, .22) + me(1160, 64, .22) + '<path d="%s" transform="translate(1142 48) scale(.6)" fill="#ec4899"/>' % HEART
       + t(1130, 186, 'You meet', 19, 'var(--green)', 800) + t(1130, 208, 'your person', 19, 'var(--green)', 800) + '</g>')
for ux, uy, txt in [(320, 140, 'A good day'), (560, 138, 'A lovely date'), (800, 146, 'You feel it')]:
    gtl += '<circle cx="%d" cy="%d" r="7" fill="var(--green)"/>' % (ux, uy) + t(ux, uy - 16, txt, 16, 'var(--green)', 800)
for dx, dy, icon, l1, l2 in [(200, 240, ic_phone, 'No reply.', 'Seen, nothing.'), (440, 244, ic_doubt, 'Doubts flood', 'back in'),
                             (680, 240, ic_invite, 'Another', 'wedding invite'), (900, 240, ic_cal, 'Date', 'cancelled')]:
    gtl += '<circle cx="%d" cy="50" r="8" fill="var(--violet)"/>' % dx + t(dx, 80, 'Still believe it', 15, 'var(--violet)', 800)
    gtl += '<circle cx="%d" cy="%d" r="7" fill="var(--red)"/>' % (dx, dy)
    x0 = dx - 105
    gtl += '<rect x="%d" y="268" width="210" height="110" rx="16" fill="#fff8f7" stroke="var(--redline)" stroke-width="3"/>' % x0
    gtl += icon(x0 + 44, 326)
    gtl += t(x0 + 90, 318, l1, 16, 'var(--red)', 800, 'start') + t(x0 + 90, 340, l2, 16, 'var(--red)', 800, 'start')
H.append(slide('Along The Way', 'What It <em>Might</em> Look Like',
               'Some of these might come up. Someone might not text back, or old doubts might return. If they do, you keep believing it.',
               full(gtl, 'Timeline: your days go up and down with no replies, doubts, wedding invites and cancelled dates, but the belief line stays steady all the way through until you meet your person')))

# 5 everything in the program helps you hold it
def tl_med(x, y):
    return (me(x, y - 34, .26, 1, False) + '<circle cx="%d" cy="%d" r="30" fill="none" stroke="var(--violet)" stroke-width="3" stroke-dasharray="3 7"/>' % (x, y - 10))
def tl_sym(x, y):
    return ('<circle cx="%d" cy="%d" r="28" fill="#f3e8ff" stroke="var(--violet)" stroke-width="3"/>' % (x, y - 10)
            + '<path d="%s" transform="translate(%d %d) scale(1.1)" fill="#ec4899"/>' % (HEART, x, y - 10))
def tl_dsr(x, y):
    return ''.join('<path d="M%d %d q12 -14 24 0 t24 0 t24 0" fill="none" stroke="%s" stroke-width="4" stroke-linecap="round"/>' % (x - 36, y - 26 + k * 16, c)
                   for k, c in enumerate(('var(--redline)', 'var(--violet)', 'var(--green)')))
def tl_check(x, y):
    o = '<rect x="%d" y="%d" width="50" height="62" rx="6" fill="#fff" stroke="var(--ink)" stroke-width="3"/>' % (x - 25, y - 42)
    for k in range(3):
        yy = y - 26 + k * 16
        o += '<path d="M%d %d l5 5 l9 -10" fill="none" stroke="var(--green)" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/>' % (x - 17, yy)
        o += '<path d="M%d %d h18" stroke="#bbb" stroke-width="3" stroke-linecap="round"/>' % (x, yy)
    return o
def tl_com(x, y):
    return me(x - 26, y - 40, .19) + me(x, y - 46, .21) + me(x + 26, y - 40, .19)
g5t = ('<path class="draw" d="M40 96 H1180" stroke="var(--violet)" stroke-width="7" stroke-linecap="round"/>'
       + t(40, 74, 'The belief: &ldquo;It can happen for me&rdquo;', 20, 'var(--violet)', 800, 'start')
       + '<g class="later">' + me(1132, 26, .22) + me(1168, 26, .22) + '<path d="%s" transform="translate(1150 22) scale(.6)" fill="#ec4899"/>' % HEART
       + t(1108, 74, 'Your love life catches up', 19, 'var(--green)', 800, 'end') + '</g>')
def tl_live(x, y):
    return ('<rect x="%d" y="%d" width="66" height="46" rx="6" fill="#fff" stroke="var(--ink)" stroke-width="3"/>' % (x - 33, y - 40)
            + me(x, y - 34, .15) + '<circle cx="%d" cy="%d" r="5" fill="var(--red)"/>' % (x + 22, y - 31)
            + '<path d="M%d %d h22" stroke="var(--ink)" stroke-width="3" stroke-linecap="round"/>' % (x - 11, y + 14))
# core: the daily meditation
g5t += '<path d="M220 100 V130" stroke="var(--violet)" stroke-width="7"/>'
g5t += '<rect x="20" y="130" width="400" height="250" rx="20" fill="#f3e8ff" stroke="var(--violet)" stroke-width="5"/>'
g5t += '<rect x="110" y="144" width="220" height="32" rx="16" fill="var(--purple)"/>' + t(220, 166, 'THE CORE &#183; EVERY DAY', 15, '#fff', 800)
g5t += tl_med(220, 236)
g5t += t(220, 286, 'The Emotional Resonance', 23, 'var(--purple)', 800) + t(220, 314, 'Meditation', 23, 'var(--purple)', 800)
g5t += t(220, 344, 'Teaches your subconscious you&rsquo;re already', 16, 'var(--ink)', 600) + t(220, 366, 'in your perfect relationship', 16, 'var(--ink)', 600)
extras = [(tl_sym, 'Supportive Exercises', ['Release old blocks and keep', 'the feeling through the day']),
          (tl_dsr, 'Deeper Practices', ['Hold the belief and let old', 'parts of yourself go']),
          (tl_com, 'DM + Community Support', ['Help whenever you need it,', 'people holding it with you']),
          (tl_live, 'Live Workshops', ['Practice the meditation and', 'go into deeper teachings'])]
for k, (ic, name, ls) in enumerate(extras):
    x, y = 440 + (k % 2) * 374, 130 + (k // 2) * 130
    if k < 2:
        g5t += '<path d="M%d 100 V130" stroke="var(--violet)" stroke-width="3" stroke-dasharray="5 6"/>' % (x + 181)
    g5t += '<rect x="%d" y="%d" width="362" height="120" rx="16" fill="#fff" stroke="var(--line)" stroke-width="3"/>' % (x, y)
    g5t += ic(x + 54, y + 72)
    g5t += t(x + 108, y + 44, name, 19, 'var(--purple)', 800, 'start')
    g5t += t(x + 108, y + 74, ls[0], 16, 'var(--soft)', 600, 'start') + t(x + 108, y + 96, ls[1], 16, 'var(--soft)', 600, 'start')
H.append(slide('Inside The Program', 'Everything Here Is Built <em>To Help You Hold It</em>',
               'The daily meditation is the core: do it every day. Everything else helps you hold the feeling in between.',
               full(g5t, 'The belief line held steady by the core daily meditation, plus supportive exercises, deeper practices, DM and community support and live workshops')))

# 7 next steps: Emotional Resonance Setup
def ic_couple_s(x, y):
    return me(x - 18, y - 36, .22) + me(x + 18, y - 36, .22) + '<path d="%s" transform="translate(%d %d) scale(.6)" fill="#ec4899"/>' % (HEART, x, y - 40)
def ic_res(x, y):
    return ('<circle cx="%d" cy="%d" r="30" fill="var(--violet)" fill-opacity=".18"/>' % (x, y - 2) + me(x, y - 40, .24)
            + '<path d="%s" transform="translate(%d %d) scale(.5)" fill="#ec4899"/>' % (HEART, x, y - 16))
gn = ''
done = [('Welcome video', False), ('This training', True)]
for k, (lbl, here) in enumerate(done):
    y = 20 + k * 104
    gn += '<rect x="10" y="%d" width="250" height="84" rx="16" fill="#fff" stroke="var(--line)" stroke-width="3"/>' % y
    gn += '<circle cx="48" cy="%d" r="17" fill="var(--green)"/><path d="M40 %d l6 6 l11 -12" fill="none" stroke="#fff" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/>' % (y + 42, y + 42)
    gn += t(78, y + 49 - (10 if here else 0), lbl, 19, 'var(--ink)', 800, 'start')
    if here: gn += t(78, y + 64, 'You are here', 15, 'var(--green)', 800, 'start')
gn += '<rect x="10" y="228" width="250" height="140" rx="16" fill="var(--purple)"/>'
gn += t(135, 270, 'NEXT', 15, '#e9d5ff', 800) + t(135, 304, 'Emotional', 21, '#fff', 800) + t(135, 332, 'Resonance Setup', 21, '#fff', 800)
gn += '<path d="M262 298 H284" stroke="var(--violet)" stroke-width="5" stroke-linecap="round"/><path d="M276 288 l10 10 l-10 10" fill="none" stroke="var(--violet)" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/>'
gn += '<rect x="292" y="6" width="896" height="378" rx="20" fill="#fff" stroke="var(--violet)" stroke-width="4"/>'
gn += '<path d="M318 30 h18 l6 6 h22 v24 h-46 z" fill="#f3e8ff" stroke="var(--purple)" stroke-width="3" stroke-linejoin="round"/>'
gn += t(378, 54, 'EMOTIONAL RESONANCE SETUP', 19, 'var(--purple)', 800, 'start')
steps = [(ic_couple_s, ['Get clear on the', 'relationship you', 'want to be in']),
         (tl_sym, ['Get clear on the', 'emotions you', 'want to feel']),
         (ic_res, ['Learn to feel', 'emotional resonance', 'and access your', 'subconscious']),
         (tl_med, ['Learn the', 'meditation'])]
for k, (ic, ls) in enumerate(steps):
    x = 308 + k * 216
    last = k == 3
    gn += '<rect x="%d" y="76" width="204" height="294" rx="16" fill="%s" stroke="%s" stroke-width="%d"/>' % (x, '#f3e8ff' if last else '#faf7fd', 'var(--violet)' if last else 'var(--line)', 4 if last else 2)
    cx = x + 102
    gn += '<circle cx="%d" cy="106" r="18" fill="var(--purple)"/>' % cx + t(cx, 113, str(k + 1), 19, '#fff', 800)
    gn += ic(cx, 196)
    for j, ln in enumerate(ls):
        gn += t(cx, 256 + j * 24, ln, 18, 'var(--ink)', 700)
    if last:
        gn += '<rect x="%d" y="320" width="184" height="34" rx="17" fill="var(--purple)"/>' % (cx - 92) + t(cx, 343, 'YOUR DAILY PRACTICE', 14, '#fff', 800)
H.append(slide('Next In The Classroom', 'What You&rsquo;ll Do <em>Next</em>',
               'Open the Emotional Resonance Setup folder in the classroom. This is what you&rsquo;ll go through, in order.',
               full(gn, 'Classroom path: welcome video done, this training done, next the Emotional Resonance Setup folder with four steps: the relationship you want, the emotions you want to feel, feeling emotional resonance, and the meditation')))

hold_body = '<div class="stage" id="stage">' + chr(10) + chr(10).join(H) + chr(10) + '</div>' + chr(10)
hold = head.replace('<title>The Emotional Resonance Method</title>', '<title>Hold The Belief</title>') + hold_body + tail
k = [0]
def num3(_):
    k[0] += 1; return '<section class="slide" data-n="%d"><div class="sn">%d</div>' % (k[0], k[0])
hold = re.sub(r'<section class="slide"(?: data-n="\d+")?>', num3, hold)
open(os.path.join(HERE, 'hold-the-belief.html'), 'w', encoding='utf-8').write(hold)
print('hold-the-belief.html: %d slides' % k[0])
