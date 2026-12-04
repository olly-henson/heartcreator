"""Builds training/deep-subconscious-release.html (Olly, 2026-12-03): member training for the new exercise
Deep Subconscious Release (DSR). Point: the body is the subconscious; every emotional experience is felt and
stored in the body, becomes part of the belief system and keeps old loops running. Suppressing or thinking it
through doesn't clear it. DSR = consciously letting that stuck energy release, making space in the subconscious.
Same Google Vids frame + helpers as build_reality_mirror.py (needs the-emotional-resonance-method.html).
Run: python training/build_deep_subconscious_release.py"""
import os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
src = open(os.path.join(HERE, 'the-emotional-resonance-method.html'), encoding='utf-8').read()
head = src[:src.index('<div class="stage" id="stage">')]
tail = src[src.index('<button class="fsbtn"'):]
head = head.replace('</style>', '''
/* deep subconscious release (2026-12-03) */
.full { height:100%; border-radius:22px; background:var(--tint); overflow:hidden; }
.full svg { width:100%; height:100%; display:block; }
.full text { font-family:var(--body); }
.later { opacity:0; animation:fadein .6s ease-out 1.6s forwards; }
.later2 { opacity:0; animation:fadein .6s ease-out 2.6s forwards; }
@keyframes fadein { to { opacity:1; } }
.pulse { transform-box:fill-box; transform-origin:center; animation:pulse 1.8s ease-in-out infinite; }
@keyframes pulse { 0%,100% { transform:scale(.8); opacity:.55; } 50% { transform:scale(1.25); opacity:.95; } }
.out { animation:outward 2.4s ease-out infinite; }
@keyframes outward { from { opacity:.9; transform:translate(0,0); } to { opacity:0; transform:translate(var(--dx),var(--dy)); } }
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


RED = '#c0392b'
# where emotion is felt, in the stick figure's own coordinates (head centre = 0,0)
ZONES = {'forehead': (0, -16), 'throat': (0, 40), 'chest': (0, 80), 'plexus': (0, 108), 'gut': (0, 132)}


def person(cx, top, k=1.0, face='smile', knots=(), glow=False):
    """standing stick figure, head centre at (cx, top); knots = zone names holding stored emotion"""
    g = '<g transform="translate(%d %d) scale(%s)">' % (cx, top, k)
    if glow:
        g += '<circle cx="0" cy="90" r="80" fill="var(--violet)" fill-opacity=".16" class="wallglow"/>'
    g += '<circle class="fig" cx="0" cy="0" r="30" fill="#fff"/>'
    if face == 'closed':
        g += '<path d="M-16 -4 q6 5 12 0 M4 -4 q6 5 12 0" fill="none" stroke="var(--ink)" stroke-width="3.5" stroke-linecap="round"/>'
    else:
        g += '<circle cx="-10" cy="-4" r="4" fill="var(--ink)"/><circle cx="10" cy="-4" r="4" fill="var(--ink)"/>'
    mouth = {'smile': 'M-9 12 q9 7 18 0', 'flat': 'M-8 14 h16', 'sad': 'M-9 17 q9 -7 18 0', 'closed': 'M-7 13 q7 3 14 0'}[face]
    g += '<path d="%s" fill="none" stroke="var(--ink)" stroke-width="4" stroke-linecap="round"/>' % mouth
    g += '<path class="fig" d="M0 30 V140 M0 140 L-26 226 M0 140 L26 226 M0 66 L-48 120 M0 66 L48 120"/>'
    for z in knots:
        x, y = ZONES[z]
        g += '<circle cx="%d" cy="%d" r="16" fill="%s" fill-opacity=".18"/><circle cx="%d" cy="%d" r="8" fill="%s"/>' % (x, y, RED, x, y, RED)
    return g + '</g>'


def feet_top(k, ground=330):
    return ground - int(226 * k)


S = []

# 1 cover
S.append(slide('Member Training', 'Deep Subconscious <em>Release</em>',
               'DSR: letting go of the old emotional memories that have been running you.',
               statement('Your body is your subconscious. <em>It stores everything you&rsquo;ve ever felt.</em>',
                         'This exercise lets the stuck energy out, so there&rsquo;s space for something new.'),
               'Cover'))

# 2 the body is the subconscious
S.append(slide('The Big Idea', 'Your Body Is <em>Your Subconscious</em>', '',
               statement('Every emotion you&rsquo;ve ever had, <em>you felt in your body.</em>',
                         'Not in your thoughts. In your chest, your throat, your stomach. That&rsquo;s where it was felt and that&rsquo;s where it was kept.')))

# 3 absorbed over a lifetime
life = ''
for i, (k, label, exp, knots) in enumerate([(.55, 'Growing up', 'Felt left out', ('chest',)),
                                            (.7, 'Teens', 'First heartbreak', ('chest', 'throat')),
                                            (.85, 'Now', 'Let down again', ('chest', 'throat', 'gut', 'plexus'))]):
    x = 230 + i * 370
    life += person(x, feet_top(k, 310), k, 'flat' if i else 'smile', knots)
    bub_y = feet_top(k, 310) - int(30 * k) - 38
    life += '<rect x="%d" y="%d" width="210" height="44" rx="22" fill="#fff" stroke="var(--redline)" stroke-width="2"/>' % (x - 105, bub_y - 30)
    life += t(x, bub_y - 1, exp, 20, RED, 800)
    life += t(x, 345, label, 22, 'var(--purple)', 800)
life += ('<path d="M140 372 H1060" stroke="var(--soft)" stroke-width="3" stroke-linecap="round"/>'
         '<path d="M1046 362 l14 10 l-14 10" fill="none" stroke="var(--soft)" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/>'
         + t(1080, 379, 'Your life', 18, 'var(--soft)', 700, 'start'))
S.append(slide('How It Builds Up', 'We Absorb It <em>As We Go</em>', 'Every hard emotional experience gets taken on and kept in the body.',
               full(life, 'A child, a teenager and an adult. Each hard experience leaves a knot in the body and the knots add up')))

# 4 stored -> belief -> pattern
chain = ''
steps = [('Feel it', ['Something hurts', 'emotionally']), ('Store it', ['It stays in', 'your body']),
         ('Believe it', ['It becomes part', 'of what you believe']), ('Repeat it', ['Same loops,', 'same patterns'])]
for i, (h, ls) in enumerate(steps):
    x = 40 + i * 290
    last = i == 3
    chain += '<rect x="%d" y="70" width="250" height="210" rx="22" fill="%s" stroke="%s" stroke-width="3"/>' % (
        x, 'var(--purple)' if last else '#fff', 'var(--purple)' if last else '#e2d4f4')
    chain += t(x + 125, 130, h, 32, '#fff' if last else 'var(--ink)', 800)
    for j, ln in enumerate(ls):
        chain += t(x + 125, 180 + j * 32, ln, 21, '#f1e8fd' if last else 'var(--soft)', 500)
    if i < 3:
        chain += '<path d="M%d 175 h26 m-11 -10 l11 10 l-11 10" fill="none" stroke="var(--violet)" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/>' % (x + 256)
chain += t(600, 340, 'This is how an old experience keeps running your love life today', 22, 'var(--purple)', 800)
S.append(slide('Why It Matters', 'It Becomes <em>What You Believe</em>', '',
               full(chain, 'Feel it, store it, believe it, repeat it')))

# 5 the car moment
car = ('<path d="M60 330 H1140" stroke="var(--soft)" stroke-width="3" stroke-dasharray="26 18" stroke-linecap="round"/>'
       '<path d="M300 300 V230 Q300 205 325 205 H400 L470 140 H660 L740 205 H820 Q850 205 850 235 V300 Z" fill="#fff" stroke="var(--ink)" stroke-width="5" stroke-linejoin="round"/>'
       '<path d="M488 196 L530 156 H595 V196 Z M612 196 V156 H652 L692 196 Z" fill="var(--tint)" stroke="var(--ink)" stroke-width="4" stroke-linejoin="round"/>'
       '<circle cx="400" cy="302" r="34" fill="var(--ink)"/><circle cx="400" cy="302" r="13" fill="#fff"/>'
       '<circle cx="750" cy="302" r="34" fill="var(--ink)"/><circle cx="750" cy="302" r="13" fill="#fff"/>'
       '<circle class="fig" cx="560" cy="172" r="20" fill="#fff"/>'
       '<circle cx="553" cy="169" r="3" fill="var(--ink)"/><circle cx="567" cy="169" r="3" fill="var(--ink)"/>'
       '<path d="M553 178 q7 5 14 0" fill="none" stroke="var(--ink)" stroke-width="3" stroke-linecap="round"/>'
       + t(180, 120, 'Good mood', 24, 'var(--green)', 800) + t(180, 150, 'Music on', 20, 'var(--soft)', 600)
       + '<g class="later"><circle cx="640" cy="118" r="7" fill="#fff" stroke="var(--violet)" stroke-width="3"/>'
       '<circle cx="672" cy="92" r="11" fill="#fff" stroke="var(--violet)" stroke-width="3"/>'
       '<ellipse cx="840" cy="70" rx="150" ry="48" fill="#fff" stroke="var(--violet)" stroke-width="3"/>'
       + t(840, 64, 'Out of nowhere:', 18, 'var(--soft)', 700) + t(840, 92, 'your ex', 26, 'var(--purple)', 800) + '</g>'
       + '<g class="later2"><circle cx="560" cy="172" r="40" fill="%s" fill-opacity=".25" class="pulse"/>' % RED
       + t(1010, 190, 'Your body', 24, RED, 800) + t(1010, 220, 'reacts', 24, RED, 800) + '</g>')
S.append(slide('Have You Ever&hellip;', 'Been Driving <em>In A Good Mood&hellip;</em>', '&hellip;then a thought about an ex pops up out of nowhere?',
               full(car, 'A happy driver in a car. A thought about an ex pops up and their body reacts')))

# 6 where you feel it
k = 1.25
top = 62
body = person(600, top, k, 'sad', ('forehead', 'throat', 'chest', 'plexus', 'gut'))
for z in ZONES:
    x, y = ZONES[z]
    body += '<circle cx="600" cy="%d" r="18" fill="%s" fill-opacity=".35" class="pulse" style="animation-delay:%.1fs"/>' % (top + y * k, RED, list(ZONES).index(z) * .3)
labels = [('forehead', 'Forehead', 'left'), ('throat', 'Tight throat', 'right'), ('chest', 'Centre of the chest', 'left'),
          ('plexus', 'Solar plexus', 'right'), ('gut', 'The gut', 'left')]
for z, name, side in labels:
    y = top + ZONES[z][1] * k
    if side == 'left':
        body += '<path d="M570 %d H330" stroke="var(--redline)" stroke-width="3" stroke-dasharray="6 7"/>' % y + t(310, y + 8, name, 24, RED, 800, 'end')
    else:
        body += '<path d="M630 %d H870" stroke="var(--redline)" stroke-width="3" stroke-dasharray="6 7"/>' % y + t(890, y + 8, name, 24, RED, 800, 'start')
body += '<path d="M665 212 L870 290" stroke="var(--redline)" stroke-width="3" stroke-dasharray="6 7"/>' + t(890, 298, 'Sweating', 24, RED, 800, 'start')
S.append(slide('Where You Feel It', 'Your Body <em>Remembers</em>', 'Sweating, or a tightness somewhere in you.',
               full(body, 'A stick figure with the places emotion is felt: forehead, throat, centre of the chest, solar plexus, gut and sweating')))

# 7 emotional memory
S.append(slide('What That Is', 'That&rsquo;s An <em>Emotional Memory</em>', '',
               statement('It isn&rsquo;t just a thought. <em>It&rsquo;s stored in your body,</em> which is literally your subconscious.',
                         'That&rsquo;s why it can change your whole mood in a second, even on a good day.')))

# 8 what most people do (the loop)
loop = ''
nodes = [('Triggered', ['The feeling', 'comes up']), ('Push it down', ['Suppress it or', 'think it through']),
         ('Still stored', ['It never left', 'the body'])]
for i, (h, ls) in enumerate(nodes):
    x = [70, 450, 830][i]
    loop += '<rect x="%d" y="40" width="300" height="190" rx="22" fill="#fff8f7" stroke="var(--redline)" stroke-width="3"/>' % x
    loop += t(x + 34, 88, str(i + 1), 26, 'var(--red)', 800, 'start') + t(x + 150, 88, h, 30, 'var(--ink)', 800)
    for j, ln in enumerate(ls):
        loop += t(x + 150, 135 + j * 32, ln, 21, 'var(--soft)', 500)
for x in (378, 758):
    loop += '<path d="M%d 135 h56 m-14 -12 l14 12 l-14 12" fill="none" stroke="var(--red)" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/>' % x
loop += ('<path d="M980 232 V300 Q980 330 950 330 H250 Q220 330 220 300 V246" fill="none" stroke="var(--red)" stroke-width="5" '
         'stroke-dasharray="14 12" stroke-linecap="round"/><path d="M206 260 l14 -16 l14 16" fill="none" stroke="var(--red)" stroke-width="5" '
         'stroke-linecap="round" stroke-linejoin="round"/>'
         '<rect x="420" y="312" width="360" height="38" rx="19" fill="#fff"/>' + t(600, 339, 'Same loop, same pattern', 20, 'var(--red)', 800))
S.append(slide('What Most People Do', 'They Try To <em>Think It Away</em>', '',
               full(loop, 'Triggered, push it down, still stored, looping back to triggered')))

# 9 why the mind can't fix it
S.append(slide('Why That Doesn&rsquo;t Work', 'You Can&rsquo;t Think Your Way <em>Out Of Your Body</em>', '',
               compare(('Using your mind', 'Suppress Or Analyse', 'You push it down or go over it again and again. The energy stays stuck where it was stored.', 'Still running you'),
                       ('Using your body', 'Feel It And Stay With It', 'You give the energy that never got to express itself your full attention, so it can finally release.', 'Space in your subconscious'))))

# 10 what DSR does
dsr = (person(270, 92, 1.0, 'sad', ('throat', 'chest', 'plexus', 'gut'))
       + t(270, 360, 'Holding it in', 24, RED, 800)
       + '<path d="M450 190 H730 m-18 -16 l18 16 l-18 16" fill="none" stroke="var(--violet)" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/>'
       + t(590, 168, 'DSR', 36, 'var(--purple)', 900)
       + person(930, 92, 1.0, 'smile', (), glow=True))
for i, (dx, dy) in enumerate([(-90, -30), (90, -30), (-100, 30), (100, 30), (-70, 80), (70, 80)]):
    dsr += '<circle cx="930" cy="%d" r="7" fill="%s" class="out" style="--dx:%dpx;--dy:%dpx;animation-delay:%.1fs"/>' % (92 + 95, RED, dx, dy, i * .35)
dsr += t(930, 360, 'Letting it go', 24, 'var(--green)', 800)
S.append(slide('What DSR Does', 'Let The Stuck Energy <em>Release</em>', 'Consciously letting out what never got to express itself.',
               full(dsr, 'Left: a figure holding knots in the throat, chest and gut. Right: after DSR the knots move out and the figure glows')))

# 11 when
S.append(slide('When To Do It', 'The Moment Something <em>Feels Uncomfortable</em>', '',
               statement('An uncomfortable feeling isn&rsquo;t a problem. <em>It&rsquo;s your cue.</em>',
                         'It&rsquo;s an old emotional memory coming up to be released.')))

# 12 step 1 notice where
k1, top1 = 1.15, 70
b1 = person(600, top1, k1, 'flat', ('forehead', 'throat', 'chest', 'plexus', 'gut'))
for idx, (z, name, side) in enumerate([('forehead', 'Forehead', 'left'), ('throat', 'Throat', 'right'), ('chest', 'Centre of the chest', 'left'),
                                       ('plexus', 'Solar plexus', 'right'), ('gut', 'Gut', 'left')]):
    y = top1 + ZONES[z][1] * k1
    b1 += '<circle cx="600" cy="%d" r="18" fill="%s" fill-opacity=".35" class="pulse" style="animation-delay:%.1fs"/>' % (y, RED, idx * .3)
    if side == 'left':
        b1 += '<path d="M570 %d H340" stroke="var(--redline)" stroke-width="3" stroke-dasharray="6 7"/>' % y + t(320, y + 8, name, 24, RED, 800, 'end')
    else:
        b1 += '<path d="M630 %d H860" stroke="var(--redline)" stroke-width="3" stroke-dasharray="6 7"/>' % y + t(880, y + 8, name, 24, RED, 800, 'start')
b1 += t(880, 330, 'Sometimes somewhere else too', 20, 'var(--soft)', 700, 'start')
S.append(slide('Step 1', 'Notice Where <em>You Feel It</em>', 'It&rsquo;s usually in one of these places.',
               full(b1, 'A stick figure with the usual places: forehead, throat, centre of the chest, solar plexus and gut')))

# 13 step 2 stay
k2, top2, cx2 = 1.2, 66, 330
cy2 = top2 + int(80 * k2)   # centre of the chest
st = '<circle cx="%d" cy="%d" r="120" fill="var(--violet)" fill-opacity=".10" class="wallglow"/>' % (cx2, cy2)
st += person(cx2, top2, k2, 'closed', ('chest',))
for i in range(3):
    st += '<circle cx="%d" cy="%d" r="30" fill="none" stroke="var(--violet)" stroke-width="3" class="ripple" style="animation-delay:%.1fs"/>' % (cx2, cy2, i * .85)
for dx, dy in ((-1, -1), (1, -1), (-1, 1), (1, 1)):   # focus brackets around the tension
    x, y = cx2 + dx * 58, cy2 + dy * 58
    st += '<path d="M%d %d v%d M%d %d h%d" stroke="var(--purple)" stroke-width="5" stroke-linecap="round"/>' % (x, y, -dy * 22, x, y, -dx * 22)
st += ('<path d="M%d %d C%d %d %d %d %d %d" fill="none" stroke="var(--purple)" stroke-width="3" stroke-dasharray="6 8" stroke-linecap="round"/>'
       % (cx2 + 88, cy2, cx2 + 160, cy2, cx2 + 190, cy2, cx2 + 250, cy2))
st += t(cx2 + 270, cy2 - 30, 'Eyes closed.', 26, 'var(--soft)', 700, 'start')
st += t(cx2 + 270, cy2 + 14, 'Attention on the tension.', 34, 'var(--purple)', 900, 'start')
st += t(cx2 + 270, cy2 + 58, 'Just stay with it.', 34, 'var(--ink)', 900, 'start')
S.append(slide('Step 2', 'Stay With <em>The Tension</em>', 'Bring your attention to that spot and feel the tension.',
               full(st, 'A stick figure with eyes closed, focus rings and brackets around the tension in the chest: attention on the tension, just stay with it')))

# 14 don't fix it
S.append(slide('Staying Means', 'You Don&rsquo;t Try <em>To Do Anything</em>', '',
               compare(('Don&rsquo;t', 'Try To Fix It', 'Breathe a special way, try to let it go, get angry at it or push it away.', 'Keeps it stuck'),
                       ('Do', 'Just Stay', 'Feel the tension and keep your attention on it. Nothing else.', 'Lets it release'))))

# 15 full attention
fa = (person(300, 100, .95, 'flat')
      + '<g transform="translate(300 100) scale(.95)"><rect x="38" y="96" width="26" height="44" rx="5" fill="var(--ink)"/><rect x="42" y="101" width="18" height="32" rx="2" fill="#8fd3ff"/></g>'
      + '<rect x="40" y="70" width="140" height="96" rx="8" fill="var(--ink)"/><rect x="48" y="78" width="124" height="80" rx="4" fill="#8fd3ff"/>'
      + '<path d="M90 166 L80 190 M130 166 L140 190" stroke="var(--ink)" stroke-width="5" stroke-linecap="round"/>'
      + t(300, 360, 'Half on your phone or the TV', 24, RED, 800)
      + person(900, 100, .95, 'smile', ('chest',), glow=True)
      + t(900, 360, 'A few seconds just with it', 24, 'var(--green)', 800))
S.append(slide('Give It Your Full Attention', 'Just You <em>And The Feeling</em>', 'Not half on your phone, half watching TV or talking to a friend.',
               full(fa, 'Left: a distracted figure with a phone and a TV. Right: a figure sitting with the feeling, glowing')))

# 16 how you know (tension graph)
g = ('<path d="M110 40 V330 H1150" fill="none" stroke="var(--soft)" stroke-width="3" stroke-linecap="round"/>'
     + t(1150, 384, 'You stay with it', 20, 'var(--soft)', 700, 'end')
     + '<text x="70" y="185" text-anchor="middle" font-size="20" font-weight="700" fill="var(--soft)" transform="rotate(-90 70 185)">Tension</text>'
     + '<path d="M110 90 C300 80 500 100 680 95 C760 92 790 280 860 300 S1050 312 1150 312" fill="none" stroke="%s" stroke-width="6" stroke-linecap="round"/>' % RED
     + t(380, 70, 'Stay with the tension', 22, RED, 800)
     + '<g class="later"><circle cx="790" cy="200" r="26" fill="var(--green)" fill-opacity=".2" class="pulse"/>'
     + t(830, 190, 'Release', 26, 'var(--green)', 800, 'start') + t(830, 218, 'The parasympathetic breath', 20, 'var(--green)', 700, 'start') + '</g>'
     + t(1000, 290, 'Relaxed', 22, 'var(--green)', 800))
S.append(slide('How You Know It&rsquo;s Working', 'It <em>Releases</em> On Its Own', 'Sometimes a couple of seconds, sometimes a few minutes. It&rsquo;s different every time.',
               full(g, 'Line graph: tension stays high while you stay with it, then drops at the release into relaxed')))

# 17 the release
S.append(slide('The Release', 'What It <em>Feels Like</em>', '',
               rows(['Your body relaxes',
                     'A bit of a liberation of energy',
                     'A parasympathetic breath: one or two breaths in&hellip;',
                     '<b class="p">&hellip;then a release out</b>'])))

# 18 what it means
S.append(slide('What That Breath Means', 'Something Old <em>Just Left</em>', '',
               statement('That breath tells you <em>you&rsquo;re releasing an old subconscious emotional state</em> from your past.',
                         'Every time, you make a little more space in your subconscious.')))

# 19 close
S.append(slide('The Whole Exercise', 'Deep Subconscious <em>Release</em>', '',
               rows(['Notice the uncomfortable feeling',
                     'Find where you feel it in your body',
                     'Bring your attention there and stay with the tension',
                     'Don&rsquo;t try to fix it, just stay',
                     '<b class="p">Wait for the release and the breath</b>'])))

# 20 use it through your day
S.append(slide('Use It Every Day', 'Use This <em>Throughout Your Day</em>', '',
               statement('Whenever an old emotional state or an old part of you comes up, <em>release it and let it go.</em>',
                         'Notice where you feel it, stay with the tension and let your body release it.')))

body_html = '<div class="stage" id="stage">\n\n' + '\n'.join(S) + '\n</div>\n'
page = head.replace('<title>The Emotional Resonance Method</title>', '<title>Deep Subconscious Release (DSR)</title>') + body_html + tail
n = [0]
def num(m):
    n[0] += 1; return '<section class="slide" data-n="%d">' % n[0]
page = re.sub(r'<section class="slide"(?: data-n="\d+")?>', num, page)
open(os.path.join(HERE, 'deep-subconscious-release.html'), 'w', encoding='utf-8').write(page)
print('deep-subconscious-release.html: %d slides' % n[0])
