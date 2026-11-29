"""Builds training/the-mirror-of-reality.html (Olly, 2026-11-29): member training on the mirror principle
(Reality Transurfing, Vadim Zeland): reality reflects the image you present, with a delay. Keep presenting the
feeling of already being in the relationship long enough for reality to catch up. Recording week of 2026-11-30.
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


def person(cx, top=70, scale=1.0, op=1, heart=True):
    """simple standing stick figure, head centre at (cx, top)"""
    k = scale
    g = '<g opacity="%s" transform="translate(%d %d) scale(%s)">' % (op, cx, top, k)
    g += '<circle class="fig" cx="0" cy="0" r="30" fill="#fff"/>'
    g += '<circle cx="-10" cy="-4" r="4" fill="var(--ink)"/><circle cx="10" cy="-4" r="4" fill="var(--ink)"/>'
    g += '<path d="M-9 12 q9 7 18 0" fill="none" stroke="var(--ink)" stroke-width="4" stroke-linecap="round"/>'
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


S = []

# 1 cover
S.append(slide('Member Training', 'Why Your Person Hasn&rsquo;t <em>Shown Up Yet</em>',
               'The hidden reason most people quit right before love arrives.',
               statement('Reality is a mirror. <em>It shows you what you give it, with a delay.</em>',
                         'Why it feels easy at first, why resistance shows up and why that&rsquo;s the moment to keep going.'),
               'Cover'))

# 2 the source
S.append(slide('Where This Comes From', 'Reality <em>Transurfing</em>', 'A book by the Russian quantum physicist Vadim Zeland.',
               statement('He calls it <em>the mirror principle.</em>',
                         'Reality reflects the attitude you present to it. It rings true for me and for so many of the people I work with.')))

# 3 the mirror
mirror = (person(230, 80) + t(230, 352, 'The image', 26, 'var(--purple)', 800) + t(230, 378, 'How you feel and what you believe', 18, 'var(--soft)', 600)
          + '<rect x="560" y="30" width="80" height="300" rx="40" fill="#fff" stroke="var(--violet)" stroke-width="5"/>'
          '<path d="M584 70 L604 50 M584 110 L616 78" stroke="#c4a8e8" stroke-width="5" stroke-linecap="round"/>'
          + t(600, 352, 'The mirror', 26, 'var(--purple)', 800) + t(600, 378, 'Reality', 18, 'var(--soft)', 600)
          + '<path class="sight" d="M300 170 H540"/><path class="sight" d="M660 170 H880"/>'
          + '<g transform="translate(770 120)"><circle r="26" fill="#fff" stroke="var(--violet)" stroke-width="4"/>'
          '<path d="M0 -14 V0 L10 8" fill="none" stroke="var(--violet)" stroke-width="4" stroke-linecap="round"/></g>'
          + t(770, 220, 'with a delay', 20, 'var(--violet)', 800)
          + person(930, 80, 1, .55) + person(1040, 80, 1, .55, heart=False)
          + t(985, 352, 'The reflection', 26, 'var(--purple)', 800) + t(985, 378, 'Your life, a little later', 18, 'var(--soft)', 600))
S.append(slide('The Mirror Principle', 'Reality Is <em>A Mirror</em>', 'You present an image. Reality reflects it back, but not straight away.',
               full(mirror, 'A person with a glowing heart presents an image to a mirror and the reflection, a couple, appears later')))

# 4 now = past
S.append(slide('What You See Right Now', 'Your Life Now Is <em>An Old Reflection</em>', '',
               statement('What you see today is the reflection of <em>how you felt before.</em>',
                         'So if you use your life right now to decide how to feel, you keep sending the mirror the same old image.')))

# 5 the old loop
S.append(slide('What Most People Do', 'They Start By <em>Looking At Their Life</em>', '',
               full(cycle([('Observe', ['&ldquo;Still single. No one', 'good is out there.&rdquo;']),
                           ('Image', ['&ldquo;This is just how', 'love goes for me.&rdquo;']),
                           ('Reflection', ['More of the same,', 'so more proof.'])],
                          'var(--red)', '#fff8f7', 'var(--redline)', 'The loop repeats'),
                    'Observe, then image, then reflection, looping back to observe')))

# 6 the new loop
S.append(slide('What You&rsquo;ll Do Instead', 'Start With <em>The Image</em>', '',
               full(cycle([('Image', ['Feel like you&rsquo;re already', 'with your person.']),
                           ('Reflection', ['Small signs start', 'to show up.']),
                           ('Confirm', ['Notice what matches.', 'Let the rest go.'])],
                          'var(--green)', 'var(--greenbg)', 'var(--greenline)', 'The image gets stronger'),
                    'Image, then reflection, then confirm, looping back to a stronger image')))

# 7 the delay graph
g7 = (axes() + '<rect x="110" y="40" width="580" height="290" fill="var(--violet)" fill-opacity=".06"/>'
      + '<path d="M110 90 H1150" fill="none" stroke="var(--violet)" stroke-width="5" stroke-dasharray="14 12" stroke-linecap="round"/>'
      + t(130, 76, 'The feeling you present', 20, 'var(--violet)', 800, 'start')
      + '<path class="draw" d="M110 318 L620 312 C760 306 860 120 1150 96" fill="none" stroke="var(--green)" stroke-width="6" stroke-linecap="round"/>'
      + t(130, 304, 'Your reality', 20, 'var(--green)', 800, 'start')
      + t(400, 200, 'The delay', 30, 'var(--purple)', 800)
      + '<g class="later"><line x1="830" y1="200" x2="830" y2="330" stroke="var(--green)" stroke-width="3" stroke-dasharray="6 8"/>'
      + t(980, 250, 'Reality catches up', 22, 'var(--green)', 800) + '</g>')
S.append(slide('The Delay', 'Reality Takes Time <em>To Catch Up</em>', 'Keep presenting the same feeling and reality rises to meet it.',
               full(g7, 'Line graph: the feeling stays high and steady, reality stays flat for a while then rises to meet it')))

# 8 the give-up graph
g8 = (axes() + '<rect x="420" y="40" width="240" height="290" fill="var(--red)" fill-opacity=".06"/>'
      + t(540, 70, 'Resistance', 22, 'var(--red)', 800)
      + '<path d="M110 300 L170 80 C300 90 460 180 600 250 V326" fill="none" stroke="var(--violet)" stroke-width="5" stroke-dasharray="14 12" stroke-linecap="round"/>'
      + t(190, 64, 'Excited', 20, 'var(--violet)', 800, 'start')
      + t(590, 302, 'You give up', 20, 'var(--red)', 800, 'end')
      + '<path d="M110 318 L600 314" fill="none" stroke="var(--green)" stroke-width="6" stroke-linecap="round"/>'
      + '<path class="draw" d="M600 314 C760 308 860 130 1150 100" fill="none" stroke="var(--green)" stroke-width="5" stroke-dasharray="4 12" stroke-linecap="round" opacity=".7"/>'
      + '<g class="later">' + t(1000, 210, 'Reality was', 22, 'var(--green)', 800) + t(1000, 238, 'about to catch up', 22, 'var(--green)', 800) + '</g>')
S.append(slide('Why Most People Give Up', 'They Stop <em>Just Before It Shows Up</em>', 'It feels exciting at first. Then nothing seems to change.',
               full(g8, 'Line graph: excitement rises then falls into resistance and the person gives up just before reality would have risen')))

# 9 ups and downs
saw = 'M110 300'
for x0 in (110, 460, 810):
    saw += ' L%d 90 C%d 110 %d 200 %d 260 V312' % (x0 + 50, x0 + 120, x0 + 220, x0 + 290)
    if x0 != 810: saw += ' L%d 300' % (x0 + 350)
g9 = (axes() + '<path d="%s" fill="none" stroke="var(--violet)" stroke-width="5" stroke-dasharray="14 12" stroke-linecap="round" stroke-linejoin="round"/>' % saw
      + '<path d="M110 320 C300 316 500 322 700 318 S1000 320 1150 316" fill="none" stroke="var(--green)" stroke-width="6" stroke-linecap="round"/>'
      + t(180, 72, 'Start', 20, 'var(--violet)', 800) + t(530, 72, 'Start again', 20, 'var(--violet)', 800) + t(880, 72, 'Start again', 20, 'var(--violet)', 800)
      + ''.join(t(x0 + 275, 292, 'Give up', 20, 'var(--red)', 800, 'end') for x0 in (110, 460, 810))
      + t(130, 362, 'Reality never moves', 20, 'var(--green)', 800, 'start'))
S.append(slide('The Ups And Downs', 'Starting Over <em>Again And Again</em>', 'Each restart begins the delay from zero.',
               full(g9, 'Line graph: the feeling starts, fades and stops three times while reality stays flat')))

# 10 attention spans
S.append(slide('Why It&rsquo;s Harder Now', 'We&rsquo;ve Been Trained <em>To Expect It Now</em>', '',
               statement('Short videos, instant replies and swipes have <em>shrunk our attention spans.</em>',
                         'So when the mirror doesn&rsquo;t reflect straight away, it feels like it isn&rsquo;t working. It is. It&rsquo;s just the delay.')))

# 11 your image
S.append(slide('Your Image', 'What You Show <em>The Mirror</em>', '',
               statement('Your image is <em>your Emotional Resonance.</em>',
                         'You consistently show the mirror that you&rsquo;re already in this relationship.')))

# 12 the two mistakes
S.append(slide('The Two Mistakes', 'Why The Reflection <em>Never Shows Up</em>', '',
               compare(('Mistake 1', 'Not Consistent', 'You feel it in the meditation, then spend the rest of the day in doubt and worry. The mirror gets a mixed image.', 'A blurry reflection'),
                       ('Mistake 2', 'Not Long Enough', 'You hold it for a while, then stop because nothing has changed yet. You quit inside the delay.', 'No reflection yet')).replace('side sol', 'side prob')))

# 13 resistance
S.append(slide('When Resistance Shows Up', 'This Is The Delay, <em>Not A Sign To Stop</em>', '',
               rows(['Notice the doubt is a feeling, not a fact',
                     'Feel it in your body instead of following the thoughts',
                     'Ask &ldquo;How could this be part of my story?&rdquo;',
                     '<b class="p">Then go back to your image</b>'])))

# 14 confirm don't observe
S.append(slide('Every Day', 'Confirm, <em>Don&rsquo;t Observe</em>', '',
               compare(('Observe', 'Another Weekend Alone', '&ldquo;Nothing&rsquo;s changing. Maybe this doesn&rsquo;t work for me.&rdquo; The mirror gets the old image again.', 'Back to the start'),
                       ('Confirm', 'I Felt It All Week', '&ldquo;I felt calm and loved most of this week. It&rsquo;s starting to feel normal.&rdquo; The image gets stronger.', 'Reality catching up'))))

# 15 close
S.append(slide('The Whole Training', 'It&rsquo;s <em>That Simple</em>', '',
               rows(['Reality is a mirror and it reflects with a delay',
                     'Start with the image, not with your life right now',
                     'Feel like you&rsquo;re already with your person, every day',
                     'When resistance shows up, that&rsquo;s the delay, so keep going'])))

body = '<div class="stage" id="stage">\n\n' + '\n'.join(S) + '\n</div>\n'
page = head.replace('<title>The Emotional Resonance Method</title>', '<title>Why Your Person Hasn&rsquo;t Shown Up Yet</title>') + body + tail
n = [0]
def num(m):
    n[0] += 1; return '<section class="slide" data-n="%d">' % n[0]
page = re.sub(r'<section class="slide"(?: data-n="\d+")?>', num, page)
open(os.path.join(HERE, 'the-mirror-of-reality.html'), 'w', encoding='utf-8').write(page)
print('the-mirror-of-reality.html: %d slides' % n[0])
