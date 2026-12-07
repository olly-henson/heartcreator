"""erm-3 v2 (2026-12-07, Olly): new title slide + 'turn down the analytical mind' slide, then straight into the exercises."""
import re, runpy, io, contextlib
with contextlib.redirect_stdout(io.StringIO()):
    ns = runpy.run_path('build_reality_mirror_v5.py')
slide, full, t, me, person, couple, bubble, arrow, HEART = (ns[k] for k in ('slide', 'full', 't', 'me', 'person', 'couple', 'bubble', 'arrow', 'HEART'))
src = open('erm-3-how-to-feel-your-emotional-resonance.html', encoding='utf-8').read()

# 1 title: quiet the mind -> feel it -> ready for the meditation
med = ('<circle cx="1010" cy="196" r="70" fill="none" stroke="var(--violet)" stroke-width="3" stroke-dasharray="3 9" class="breathe"/>'
       + person(1010, 130, .62))
g1 = (bubble(180, 40, 150, 'Quieter mind', 'var(--violet)') + me(180, 112, .8)
      + '<circle cx="180" cy="112" r="44" fill="none" stroke="var(--violet)" stroke-width="3" stroke-dasharray="4 8"/>'
      + t(180, 330, '1. The exercises', 26, 'var(--purple)', 800) + t(180, 362, 'Turn down the analytical mind', 18, 'var(--soft)', 600)
      + arrow(345, 430, 200)
      + bubble(595, 40, 150, 'I can feel it', 'var(--violet)') + person(595, 112, .8)
      + '<circle cx="595" cy="190" r="40" fill="var(--violet)" fill-opacity=".18" class="wallglow"/>'
      + t(595, 330, '2. Feel it in your body', 26, 'var(--purple)', 800) + t(595, 362, 'Your emotional resonance', 18, 'var(--soft)', 600)
      + arrow(760, 845, 200)
      + bubble(1010, 40, 170, 'Ready for the meditation', 'var(--green)') + med
      + t(1010, 330, '3. The meditation', 26, 'var(--purple)', 800) + t(1010, 362, 'Comes next', 18, 'var(--soft)', 600))
s1 = slide('Emotional Resonance Setup', 'How To Feel Your <em>Emotional Resonance</em>',
           'Simple exercises to quiet the analytical mind, so you can feel it in your body.',
           full(g1, 'Step 1: the exercises turn down the analytical mind. Step 2: you feel your emotional resonance in your body. Step 3: the meditation comes next'),
           'Title')

# 2 why: analytical mind loud vs quiet
def chips(x, ys, items, col, bg, line, hx, hy):
    o = ''
    for y, txt in zip(ys, items):
        plain = re.sub('&[a-z]+;', "'", txt)
        w = int(len(plain) * 9.2) + 36
        o += '<path d="M%d %d L%d %d" stroke="%s" stroke-width="2.5" stroke-dasharray="4 6" opacity=".6"/>' % (x, y, hx, hy, col)
        o += '<rect x="%d" y="%d" width="%d" height="40" rx="20" fill="%s" stroke="%s" stroke-width="2.5"/>' % (x, y - 20, w, bg, line)
        o += t(x + w // 2, y + 6, txt, 17, col, 800)
    return o
g2 = ('<rect x="10" y="6" width="540" height="300" rx="20" fill="#fff8f7" stroke="var(--redline)" stroke-width="3"/>'
      + t(40, 46, 'ANALYTICAL MIND LOUD', 16, 'var(--red)', 800, 'start')
      + me(120, 108, .64, 1, True)
      + chips(230, [92, 146, 200], ['Am I doing it right?', 'Is this even working?', 'This feels silly'], 'var(--red)', '#fff', 'var(--redline)', 165, 104)
      + t(350, 268, 'Exhausting. Resistance.', 21, 'var(--red)', 800) + t(350, 292, 'You can&rsquo;t feel your future.', 17, 'var(--soft)', 700)
      + '<path d="M566 156 H636 m-16 -14 l16 14 l-16 14" fill="none" stroke="var(--violet)" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/>'
      + t(600, 126, 'The', 16, 'var(--violet)', 800)       + t(600, 200, 'exercises', 16, 'var(--violet)', 800)
      + '<rect x="650" y="6" width="540" height="300" rx="20" fill="#f3fbf5" stroke="var(--greenline)" stroke-width="3"/>'
      + t(680, 46, 'ANALYTICAL MIND QUIET', 16, 'var(--green)', 800, 'start')
      + '<circle cx="760" cy="176" r="38" fill="var(--violet)" fill-opacity=".16" class="wallglow"/>' + person(760, 108, .64)
      + chips(870, [92, 146, 200], ['Calm and present', 'Feel it in your body', 'Subconscious open'], 'var(--green)', '#fff', 'var(--greenline)', 805, 104)
      + t(990, 268, 'It comes naturally.', 21, 'var(--green)', 800) + t(990, 292, 'You feel the emotions of your future.', 17, 'var(--soft)', 700)
      + '<rect x="10" y="322" width="1180" height="60" rx="16" fill="var(--purple)"/>'
      + t(600, 360, 'Get good at these exercises first. Then move on to the meditation.', 21, '#fff', 800))
s2 = slide('Before The Meditation', 'Turn Down <em>Your Analytical Mind</em>',
           'To feel your emotional resonance and reach your subconscious, you need to get past the analytical mind.',
           full(g2, 'Analytical mind loud: doubts, exhausting, resistance. After the exercises, analytical mind quiet: calm, feel it in your body, subconscious open. Get good at the exercises before the meditation'),
           'Why The Exercises')

a = src.index('  <!-- Part 3 divider -->'); b = src.index('  <!-- 2 · Exercise 1 step 1')
out = src[:a] + s1 + '\n' + s2 + '\n' + src[b:]
n = iter(range(1, 999))
out = re.sub(r'<section class="slide"(?: data-n="\d+")?>', lambda m: '<section class="slide" data-n="%d">' % next(n), out)
out = out.replace('</style>', '.later { opacity:0; animation:fadein .6s ease-out 1.2s forwards; }\n@keyframes fadein { to { opacity:1; } }\n'
                  '.head .sub { text-wrap:balance; max-width:800px; }\n'
                  '.full { height:100%; border-radius:22px; background:var(--tint); overflow:hidden; }\n'
                  '.full svg { width:100%; height:100%; display:block; }\n.full text { font-family:var(--body); }\n</style>', 1)
open('erm-3-how-to-feel-your-emotional-resonance-v2.html', 'w', encoding='utf-8').write(out)
print('slides:', out.count('<section class="slide"'))
