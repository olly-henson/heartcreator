"""v4 (Olly 2026-12-06): PURE Reality Transurfing mirror concept only, nothing about relationships or the program.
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

# 1 cover
g1 = (me(300, 90) + t(300, 358, 'You', 26, 'var(--purple)', 800)
      + '<path class="sight" d="M370 175 H500"/>' + clock(435, 130)
      + mirror(510, 15, 200, 315, '<g class="later">' + me(610, 110, .75) + '</g>')
      + t(610, 358, 'Reality', 26, 'var(--purple)', 800)
      + t(790, 140, 'Reality is a mirror.', 32, 'var(--ink)', 800, 'start')
      + t(790, 190, 'It reflects back', 26, 'var(--soft)', 600, 'start')
      + t(790, 224, 'what you believe,', 26, 'var(--soft)', 600, 'start')
      + t(790, 274, 'with a delay.', 30, 'var(--purple)', 800, 'start'))
S.append(slide('Reality Transurfing', 'Reality Is <em>A Mirror</em>', 'Vadim Zeland&rsquo;s idea, explained simply.',
               full(g1, 'A person stands in front of a mirror and their reflection appears after a delay'), 'Cover'))

# 2 image, mirror, reflection
g2 = (me(200, 80) + t(200, 352, 'The image', 26, 'var(--purple)', 800) + t(200, 378, 'Your beliefs', 18, 'var(--soft)', 600)
      + '<path class="sight" d="M270 170 H500"/>'
      + mirror(510, 25, 180, 300) + t(600, 352, 'The mirror', 26, 'var(--purple)', 800) + t(600, 378, 'Reality', 18, 'var(--soft)', 600)
      + '<path class="sight" d="M700 170 H900"/>'
      + '<g class="later">' + me(1000, 80) + '</g>'
      + t(1000, 352, 'The reflection', 26, 'var(--purple)', 800) + t(1000, 378, 'Your life', 18, 'var(--soft)', 600))
S.append(slide('How It Works', 'Image, Mirror, <em>Reflection</em>', 'Your beliefs are the image. Reality reflects them back as your life.',
               full(g2, 'The image, your thoughts feelings and attitude, goes into the mirror of reality and comes back as the reflection, your life')))

# 3 what a belief is
def bcard(x, w, label, lines, solid=False):
    s = '<rect x="%d" y="70" width="%d" height="230" rx="20" fill="%s" stroke="%s" stroke-width="3"/>' % (
        x, w, 'var(--purple)' if solid else '#fff', 'var(--purple)' if solid else 'var(--line)')
    s += '<text x="%d" y="128" text-anchor="middle" font-size="18" font-weight="800" letter-spacing="3" fill="%s">%s</text>' % (
        x + w // 2, '#e9dcfb' if solid else 'var(--purple)', label)
    return s + ''.join(t(x + w // 2, 185 + i * 34, ln, 24, '#fff' if solid else 'var(--ink)', 700) for i, ln in enumerate(lines))
g2b = (bcard(30, 230, 'THOUGHTS', ['What you keep', 'telling yourself']) + t(290, 200, '+', 50, 'var(--violet)', 800)
       + bcard(320, 230, 'FEELINGS', ['What you keep', 'feeling']) + t(580, 200, '+', 50, 'var(--violet)', 800)
       + bcard(610, 230, 'ATTITUDE', ['How you meet', 'what happens']) + t(895, 200, '=', 50, 'var(--violet)', 800)
       + bcard(930, 240, 'YOUR BELIEFS', ['What the mirror', 'reflects'], True))
S.append(slide('The Image', 'The Mirror Reflects <em>Your Beliefs</em>', 'Your beliefs are your thoughts, feelings and attitude, together.',
               full(g2b, 'Thoughts plus feelings plus attitude equal your beliefs, which is what the mirror reflects')))

# 3 normal mirror vs the mirror of reality
g3 = (t(40, 100, 'A normal mirror', 24, 'var(--ink)', 800, 'start')
      + me(340, 55, .5) + '<path class="sight" d="M380 95 H460"/>'
      + mirror(470, 15, 100, 160, me(520, 60, .4)) + t(620, 104, 'Straight away', 24, 'var(--green)', 800, 'start')
      + '<path d="M40 192 H1160" stroke="var(--line)" stroke-width="3"/>'
      + t(40, 290, 'The mirror of reality', 24, 'var(--ink)', 800, 'start')
      + me(340, 245, .5) + '<path class="sight" d="M380 285 H840"/>' + clock(610, 285)
      + mirror(850, 205, 100, 160, '<g class="later">' + me(900, 250, .4) + '</g>')
      + t(1000, 294, 'Later', 24, 'var(--violet)', 800, 'start'))
S.append(slide('The Delay', 'It Reflects, <em>But Not Straight Away</em>', 'That one difference changes everything.',
               full(g3, 'A normal mirror reflects you straight away. The mirror of reality reflects you later')))

# 4 today = an old image
g4 = ('<path d="M100 200 H1110" stroke="var(--soft)" stroke-width="4" stroke-linecap="round"/><path d="M1096 188 l14 12 l-14 12" fill="none" stroke="var(--soft)" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/>'
      + t(1110, 236, 'Time', 18, 'var(--soft)', 700, 'end')
      + '<circle cx="260" cy="200" r="16" fill="var(--violet)"/>' + t(260, 250, 'Before', 24, 'var(--violet)', 800) + t(260, 280, 'The image you sent', 20, 'var(--soft)', 600)
      + '<path class="draw" d="M260 180 C400 40 820 40 940 180" fill="none" stroke="var(--violet)" stroke-width="4" stroke-dasharray="8 10"/>'
      + clock(600, 76) + t(600, 130, 'the delay', 20, 'var(--violet)', 800)
      + '<circle cx="940" cy="200" r="16" fill="var(--green)"/>' + t(940, 250, 'Now', 24, 'var(--green)', 800) + t(940, 280, 'What you see today', 20, 'var(--soft)', 600)
      + t(600, 350, 'What you see today is the reflection of an old image.', 26, 'var(--ink)', 800))
S.append(slide('What You See Now', 'Today Is <em>An Old Reflection</em>', '',
               full(g4, 'A timeline: the image you sent before arrives, after a delay, as what you see today')))

# 5 the delay graph
g5 = (axes('Time', 'Reality') + '<rect x="110" y="40" width="580" height="290" fill="var(--violet)" fill-opacity=".06"/>'
      + '<path d="M110 90 H1150" fill="none" stroke="var(--violet)" stroke-width="5" stroke-dasharray="14 12" stroke-linecap="round"/>'
      + t(130, 76, 'The image you hold', 20, 'var(--violet)', 800, 'start')
      + '<path class="draw" d="M110 318 L620 312 C760 306 860 120 1150 96" fill="none" stroke="var(--green)" stroke-width="6" stroke-linecap="round"/>'
      + t(130, 304, 'The reflection', 20, 'var(--green)', 800, 'start')
      + t(400, 200, 'The delay', 30, 'var(--purple)', 800)
      + '<g class="later">' + t(980, 250, 'Reality catches up', 22, 'var(--green)', 800) + '</g>')
S.append(slide('Hold The Image', 'Reality <em>Catches Up</em>', 'Keep the same image and the reflection rises to meet it.',
               full(g5, 'Line graph: the image stays steady, reality stays flat for a while, then rises to meet it')))

# 6 staring at the reflection
S.append(slide('The Trap', 'Staring At <em>The Reflection</em>', 'Most people react to what they see, so they send the same image back.',
               full(cycle([('See', ['Look at what', 'reality shows you.']),
                           ('React', ['&ldquo;This is bad.', 'Nothing changes.&rdquo;']),
                           ('Send', ['That reaction becomes', 'the new image.'])],
                          'var(--red)', '#fff8f7', 'var(--redline)', 'More of the same'),
                    'See the reflection, react to it, and the reaction becomes the image, looping back to more of the same')))

# 7 the mirror never smiles first
g7 = (me(260, 80, 1, 1, True) + t(260, 352, 'You frown', 26, 'var(--red)', 800)
      + '<path class="sight" d="M330 170 H500"/>'
      + mirror(510, 25, 180, 300, me(600, 105, .8, 1, True)) + t(600, 352, 'It frowns back', 26, 'var(--red)', 800)
      + t(790, 150, 'Waiting for the mirror', 28, 'var(--ink)', 700, 'start')
      + t(790, 188, 'to smile first?', 28, 'var(--ink)', 700, 'start')
      + t(790, 246, 'It never will.', 32, 'var(--purple)', 800, 'start'))
S.append(slide('The Rule', 'The Mirror <em>Never Smiles First</em>', 'You have to change the image before the reflection changes.',
               full(g7, 'A person frowns at the mirror and the mirror frowns back. It will never smile first')))

# 8 the mirror doesn't hear "not"
g8 = ('<ellipse cx="290" cy="90" rx="250" ry="48" fill="#fff" stroke="#d9cdea" stroke-width="3"/>'
      + t(290, 99, '&ldquo;I don&rsquo;t want to be stressed&rdquo;', 26, 'var(--ink)', 700)
      + '<path d="M290 150 V200 m-12 -14 l12 14 l12 -14" fill="none" stroke="var(--soft)" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/>'
      + t(150, 262, 'What the mirror hears:', 20, 'var(--soft)', 700, 'start')
      + '<rect x="150" y="280" width="280" height="70" rx="18" fill="#fff" stroke="var(--violet)" stroke-width="3"/>'
      + t(290, 326, '&ldquo;stressed&rdquo;', 32, 'var(--purple)', 800)
      + '<path class="sight" d="M440 315 H640"/>'
      + mirror(650, 25, 160, 300, me(730, 105, .7, 1, True)) + t(730, 360, 'More stress', 24, 'var(--red)', 800)
      + t(860, 150, 'It reflects what', 26, 'var(--ink)', 700, 'start')
      + t(860, 186, 'you focus on.', 26, 'var(--ink)', 700, 'start')
      + t(860, 244, 'It doesn&rsquo;t hear', 28, 'var(--purple)', 800, 'start')
      + t(860, 280, '&ldquo;not&rdquo;.', 28, 'var(--purple)', 800, 'start'))
S.append(slide('What It Reflects', 'The Mirror <em>Doesn&rsquo;t Hear &ldquo;Not&rdquo;</em>', 'It reflects the content of your image, not the direction.',
               full(g8, 'I don&rsquo;t want to be stressed reaches the mirror as stressed, so it reflects more stress')))

# 9 changing the image constantly
saw = 'M110 300'
for x0 in (110, 460, 810):
    saw += ' L%d 90 C%d 110 %d 200 %d 260 V312' % (x0 + 50, x0 + 120, x0 + 220, x0 + 290)
    if x0 != 810: saw += ' L%d 300' % (x0 + 350)
g9 = (axes('Time', 'Reality') + '<path d="%s" fill="none" stroke="var(--violet)" stroke-width="5" stroke-dasharray="14 12" stroke-linecap="round" stroke-linejoin="round"/>' % saw
      + '<path d="M110 320 C300 316 500 322 700 318 S1000 320 1150 316" fill="none" stroke="var(--green)" stroke-width="6" stroke-linecap="round"/>'
      + t(180, 72, 'New image', 20, 'var(--violet)', 800) + t(530, 72, 'Change it', 20, 'var(--violet)', 800) + t(880, 72, 'Change it again', 20, 'var(--violet)', 800)
      + t(130, 362, 'The reflection never forms', 20, 'var(--green)', 800, 'start'))
S.append(slide('The Other Trap', 'Keep Changing The Image, <em>Nothing Forms</em>', 'Every new image starts the delay again.',
               full(g9, 'Line graph: a new image starts, fades and changes three times while the reflection stays flat')))

# hold the image when reality says otherwise
gh = (axes('Time', 'Reality') + '<path d="M110 90 H1150" fill="none" stroke="var(--violet)" stroke-width="5" stroke-dasharray="14 12" stroke-linecap="round"/>'
      + t(130, 76, 'The belief you hold', 20, 'var(--violet)', 800, 'start')
      + '<rect x="400" y="110" width="270" height="220" fill="var(--red)" fill-opacity=".07"/>'
      + t(535, 140, 'When everything', 20, 'var(--red)', 800) + t(535, 166, 'feels against you', 20, 'var(--red)', 800)
      + '<path d="M110 290 C250 286 350 280 420 290 C500 304 560 318 640 312" fill="none" stroke="var(--green)" stroke-width="6" stroke-linecap="round"/>'
      + '<path class="draw" d="M640 312 C780 300 880 130 1150 100" fill="none" stroke="var(--green)" stroke-width="6" stroke-linecap="round"/>'
      + '<path d="M640 312 C800 314 950 318 1150 316" fill="none" stroke="var(--red)" stroke-width="4" stroke-dasharray="8 10" stroke-linecap="round" opacity=".7"/>'
      + '<g class="later">' + t(1150, 230, 'Hold the image:', 20, 'var(--green)', 800, 'end') + t(1150, 256, 'reality catches up', 20, 'var(--green)', 800, 'end')
      + t(1150, 296, 'Drop it: more of the same', 20, 'var(--red)', 800, 'end') + '</g>')
S.append(slide('The Hardest Part', 'Hold The Image <em>When Reality Says Otherwise</em>', 'The trials are when holding it matters most.',
               full(gh, 'Line graph: reality dips when everything feels against you. Hold the belief and reality catches up. Drop it and you get more of the same')))

# 10 the way out
S.append(slide('The Way Out', 'Look At The Image, <em>Not The Reflection</em>', 'Decide what you send, then keep sending it.',
               full(cycle([('Image', ['Decide what', 'you send.']),
                           ('Hold', ['Keep sending it,', 'whatever you see.']),
                           ('Reflection', ['Reality catches', 'up with it.'])],
                          'var(--green)', 'var(--greenbg)', 'var(--greenline)', 'The image gets stronger'),
                    'Decide the image, hold it whatever you see, and reality catches up, looping back to a stronger image')))

# 11 close
S.append(slide('The Whole Idea', 'It&rsquo;s <em>That Simple</em>', '',
               rows(['Reality is a mirror of your beliefs: your thoughts, feelings and attitude',
                     'It reflects with a delay, so today is an old image',
                     'Reacting to the reflection sends the same image back',
                     'Hold the image, especially when reality says otherwise'])))

body = '<div class="stage" id="stage">\n\n' + '\n'.join(S) + '\n</div>\n'
page = head.replace('<title>The Emotional Resonance Method</title>', '<title>Reality Is A Mirror</title>') + body + tail
n = [0]
def num(m):
    n[0] += 1; return '<section class="slide" data-n="%d">' % n[0]
page = re.sub(r'<section class="slide"(?: data-n="\d+")?>', num, page)
open(os.path.join(HERE, 'the-mirror-of-reality.html'), 'w', encoding='utf-8').write(page)
print('the-mirror-of-reality.html: %d slides' % n[0])
