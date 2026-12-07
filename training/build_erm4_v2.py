"""erm-4 v2 (2026-12-07, Olly): replace the Part 4 course-map divider with an intro slide (3 stages of the meditation)."""
import re, runpy, io, contextlib
with contextlib.redirect_stdout(io.StringIO()):
    ns = runpy.run_path('build_reality_mirror_v5.py')
slide, full, t, me, person, couple, bubble, arrow, HEART = (ns[k] for k in ('slide', 'full', 't', 'me', 'person', 'couple', 'bubble', 'arrow', 'HEART'))
SRC = 'erm-4-how-to-do-the-emotional-resonance-meditation.html'
src = open(SRC, encoding='utf-8').read()
e2 = open('erm-2-confirm-your-emotional-resonance.html', encoding='utf-8').read()
_i = e2.index('<div class="sym big"><svg viewBox="0 0 200 200" fill="none">'); _j = e2.index('</svg>', _i)
SYM = e2[_i:_j].split('fill="none">', 1)[1]
g = (bubble(180, 40, 130, 'Slow down', 'var(--violet)')
     + '<circle cx="180" cy="190" r="86" fill="none" stroke="var(--violet)" stroke-width="3" stroke-dasharray="3 9" class="breathe"/>'
     + person(180, 120, .66, 1, False)
     + t(180, 330, '1. Slow down', 26, 'var(--purple)', 800) + t(180, 362, 'Quiet the busy mind', 18, 'var(--soft)', 600)
     + arrow(320, 420, 200)
     + bubble(595, 40, 170, 'Focus on your intentions', 'var(--violet)')
     + me(540, 120, .66)
     + '<rect x="590" y="118" width="120" height="150" rx="8" fill="#fff" stroke="var(--line)" stroke-width="3" transform="rotate(4 650 193)"/>'
     + '<svg x="600" y="138" width="100" height="100" viewBox="0 0 200 200" fill="none" transform="rotate(4 650 193)">' + SYM + '</svg>'
     + t(595, 330, '2. Focus', 26, 'var(--purple)', 800) + t(595, 362, 'Your symbol and intentions', 18, 'var(--soft)', 600)
     + arrow(770, 870, 200)
     + bubble(1010, 40, 160, 'It&rsquo;s real right now', 'var(--green)')
     + '<circle cx="1010" cy="196" r="46" fill="var(--violet)" fill-opacity=".18" class="wallglow"/>' + person(1010, 112, .8)
     + t(1010, 330, '3. Feel it now', 26, 'var(--purple)', 800) + t(1010, 362, 'Your emotional resonance', 18, 'var(--soft)', 600))
s1 = slide('Emotional Resonance Setup', 'How To Do The <em>Emotional Resonance Meditation</em>',
           'Here&rsquo;s what the meditation involves, step by step, so you know what&rsquo;s coming.',
           full(g, 'Step 1: slow down and quiet the busy mind. Step 2: focus on your symbol and intentions. Step 3: feel your emotional resonance as if it is real right now'),
           'Title')
a = src.index('  <!-- Part 4 divider -->'); b = src.index('  <!-- 10 Minutes A Day, Three Parts -->')
out = src[:a] + s1 + '\n' + src[b:]
n = iter(range(1, 999))
out = re.sub(r'<section class="slide"(?: data-n="\d+")?>', lambda m: '<section class="slide" data-n="%d">' % next(n), out)
out = out.replace('</style>', '.later { opacity:0; animation:fadein .6s ease-out 1.2s forwards; }\n@keyframes fadein { to { opacity:1; } }\n'
                  '.head .sub { text-wrap:balance; max-width:800px; }\n'
                  '.full { height:100%; border-radius:22px; background:var(--tint); overflow:hidden; }\n'
                  '.full svg { width:100%; height:100%; display:block; }\n.full text { font-family:var(--body); }\n</style>', 1)
open(SRC.replace('.html', '-v2.html'), 'w', encoding='utf-8').write(out)
print(SRC.replace('.html', '-v2.html'), 'slides:', out.count('<section class="slide"'))
