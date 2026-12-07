"""erm-2 v2 (2026-12-07, Olly): drop Part 2 divider + 'Your Emotional Resonance', open with a summary slide
in the same layout as 'The Plan To Meet Your Person', then keep Choose Your Symbol onwards."""
import re, runpy, io, contextlib
with contextlib.redirect_stdout(io.StringIO()):
    ns = runpy.run_path('build_reality_mirror_v5.py')
slide, full, t, me, person, couple, bubble, arrow, HEART = (ns[k] for k in ('slide', 'full', 't', 'me', 'person', 'couple', 'bubble', 'arrow', 'HEART'))
src = open('erm-2-confirm-your-emotional-resonance.html', encoding='utf-8').read()

_i = src.index('<div class="sym big"><svg viewBox="0 0 200 200" fill="none">')
_j = src.index('</svg>', _i)
_inner = src[_i:_j].split('fill="none">', 1)[1]
R_SYM = ('<circle cx="1010" cy="196" r="84" fill="#fff" class="breathe"/>'
         '<svg x="920" y="106" width="180" height="180" viewBox="0 0 200 200" fill="none">' + _inner + '</svg>')
g = (bubble(180, 40, 160, 'The relationship I want', 'var(--violet)') + '<g class="later" style="animation-delay:.2s">' + couple(180, 150, .62) + '</g>'
     + t(180, 330, '1. Get clear', 26, 'var(--purple)', 800) + t(180, 362, 'On the relationship you want', 18, 'var(--soft)', 600)
     + arrow(345, 430, 200)
     + bubble(595, 40, 150, 'How I want to feel', 'var(--violet)') + person(595, 112, .8)
     + t(595, 330, '2. Define the emotions', 26, 'var(--purple)', 800) + t(595, 362, 'The ones you want to feel', 18, 'var(--soft)', 600)
     + arrow(760, 845, 200)
     + bubble(1010, 40, 170, 'Ready for the meditation', 'var(--green)') + R_SYM
     + t(1010, 330, '3. Choose your resonance', 26, 'var(--purple)', 800) + t(1010, 362, 'Your emotional resonance', 18, 'var(--soft)', 600))
new = slide('In This Training', 'Get Clear On What <em>You Want To Feel</em>',
            'Get clear on the relationship you want, define the emotions and choose your emotional resonance, ready for the meditation.',
            full(g, 'Step 1: get clear on the relationship you want. Step 2: define the emotions you want to feel. Step 3: choose your emotional resonance, ready for the meditation'),
            'In This Training')

a = src.index('  <!-- Part 2 divider -->'); b = src.index('  <!-- Choose Your Symbol -->')
out = src[:a] + new + '\n' + src[b:]
n = iter(range(1, 999))
out = re.sub(r'<section class="slide"(?: data-n="\d+")?>', lambda m: '<section class="slide" data-n="%d">' % next(n), out)
out = out.replace('</style>', '.later { opacity:0; animation:fadein .6s ease-out 1.2s forwards; }\n@keyframes fadein { to { opacity:1; } }\n'
                  '.head .sub { text-wrap:balance; max-width:800px; }\n'
                  '.full { height:100%; border-radius:22px; background:var(--tint); overflow:hidden; }\n'
                  '.full svg { width:100%; height:100%; display:block; }\n.full text { font-family:var(--body); }\n</style>', 1)
open('erm-2-confirm-your-emotional-resonance-v2.html', 'w', encoding='utf-8').write(out)
print('slides:', out.count('<section class="slide"'))
