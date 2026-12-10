"""Live Meditation Workshop deck (Olly 2026-12-10, Skool Live, Tue 15 Dec 9 PM Windhoek).
Flow: why meditation doesn't work for most people (the analytical mind) -> attention practice (reused from erm-3 v2)
-> check-in -> the full Emotional Resonance Meditation together, step by step -> Q&A -> do it once a day.
Same frame + helpers as build_reality_mirror_v5.py. Skool Live webcam placement is unknown, so content keeps the
usual layout (top right clear, 820px-friendly centre) and the webcam box stays hidden.
Run (from training/): python build_live_meditation_workshop.py  -> live-meditation-workshop.html"""
import re, runpy, io, contextlib
with contextlib.redirect_stdout(io.StringIO()):
    ns = runpy.run_path('build_reality_mirror_v5.py')
slide, full, t, me, person, bubble, arrow, bcard, rows, statement, head, tail, HEART = (ns[k] for k in (
    'slide', 'full', 't', 'me', 'person', 'bubble', 'arrow', 'bcard', 'rows', 'statement', 'head', 'tail', 'HEART'))

RED = '#d94848'
e2 = open('erm-2-confirm-your-emotional-resonance.html', encoding='utf-8').read()
_i = e2.index('<div class="sym big"><svg viewBox="0 0 200 200" fill="none">'); _j = e2.index('</svg>', _i)
SYM = e2[_i:_j].split('fill="none">', 1)[1]
erm3 = re.findall(r'<section class="slide".*?</section>', open('erm-3-how-to-feel-your-emotional-resonance-v2.html', encoding='utf-8').read(), re.S)

S = []

# 1 title
g = (bubble(230, 44, 120, 'Busy mind', RED)
     + me(230, 110, .72, 1, True) + t(230, 345, 'Thinking', 26, 'var(--ink)', 800)
     + arrow(360, 470, 200)
     + '<circle cx="600" cy="190" r="110" fill="none" stroke="var(--violet)" stroke-width="3" stroke-dasharray="3 9" class="breathe"/>'
     + person(600, 110, .72, 1, False) + t(600, 345, 'Sensing', 26, 'var(--ink)', 800)
     + arrow(730, 840, 200)
     + bubble(970, 44, 150, 'It&rsquo;s real right now', 'var(--green)')
     + '<circle cx="970" cy="200" r="50" fill="var(--violet)" fill-opacity=".18" class="wallglow"/>' + person(970, 110, .72)
     + t(970, 345, 'Feeling', 26, 'var(--ink)', 800))
S.append(slide('Live Workshop', 'Live <em>Meditation</em> Workshop',
               'Get past the busy mind and feel the meditation working.',
               full(g, 'From a busy thinking mind, to sensing the space, to feeling it as real right now'), 'Title'))

# 2 the plan
S.append(slide('The Plan', 'Here&rsquo;s What <em>We&rsquo;ll Do</em>', '',
               rows(['Why meditation doesn&rsquo;t work for most people',
                     'Quiet the analytical mind together',
                     'Check in: how did it feel?',
                     'The full meditation, live, step by step',
                     'Your questions']), 'Plan'))

# 3 why it doesn't work
g = (me(600, 104, .8, 1, True)
     + bubble(290, 80, 175, 'Am I doing this right?', RED) + bubble(910, 80, 165, 'Is it working yet?', RED)
     + bubble(290, 250, 175, 'I should feel something', RED) + bubble(910, 250, 165, 'This isn&rsquo;t for me', RED)
     + t(600, 370, 'The analytical mind keeps checking', 22, 'var(--soft)', 700))
S.append(slide('Why It Hasn&rsquo;t Worked', 'Why Meditation <em>Doesn&rsquo;t Work</em> For Most People',
               'We try to think our way into a feeling.',
               full(g, 'A person surrounded by doubting thoughts: am I doing this right, is it working yet, I should feel something, this is not for me'),
               'Why it does not work'))

# 4 the guard
g = (bcard(50, 300, 'NEW BELIEF', ['I will meet', 'my person'])
     + arrow(365, 445, 185)
     + bcard(460, 280, 'ANALYTICAL MIND', ['&ldquo;Prove it', 'first&rdquo;'], True)
     + arrow(755, 835, 185)
     + '<path d="M780 160 l30 30 m0 -30 l-30 30" stroke="%s" stroke-width="7" stroke-linecap="round"/>' % RED
     + bcard(850, 300, 'SUBCONSCIOUS', ['Nothing', 'gets in'])
     + t(600, 360, 'Thinking about it keeps you stuck at the guard', 22, 'var(--soft)', 700))
S.append(slide('Why It Hasn&rsquo;t Worked', 'The Analytical Mind <em>Is A Guard</em>',
               'It checks every new thought, so the new belief can&rsquo;t sink in.',
               full(g, 'New belief, I will meet my person, is stopped by the analytical mind saying prove it first, so nothing reaches the subconscious'),
               'The guard'))

# 5 attention gets you past it
g = (bubble(300, 44, 110, 'Thinking', RED) + me(300, 110, .72, 1, True)
     + t(300, 345, 'Narrow and busy', 26, 'var(--ink)', 800)
     + arrow(470, 730, 200, 'Shift your attention')
     + '<ellipse cx="900" cy="200" rx="120" ry="114" fill="var(--violet)" fill-opacity=".08" stroke="var(--violet)" stroke-width="3" stroke-dasharray="3 9" class="breathe"/>'
     + bubble(900, 44, 110, 'Sensing', 'var(--green)') + person(900, 110, .72, 1, False)
     + t(900, 345, 'Wide and calm', 26, 'var(--ink)', 800))
S.append(slide('The Way Past It', 'Your Attention <em>Gets You Past It</em>',
               'Sense the space around you and the thinking quietens on its own.',
               full(g, 'Narrow busy thinking shifts to wide calm sensing when you move your attention to the space around you'),
               'Attention'))

# 5b brainwaves (Olly 2026-12-10): something concrete for the sensing exercises
import math
def wave(x0, w, cy, cycles, amp, color):
    pts = ' '.join('%.1f %.1f' % (x0 + i, cy - amp * math.sin(2 * math.pi * cycles * i / w)) for i in range(0, w + 1, 2))
    return '<path d="M%s" fill="none" stroke="%s" stroke-width="3.5" stroke-linecap="round" stroke-linejoin="round"/>' % (pts.replace(' ', ' ', 1), color)
BW = [('High beta', '20&ndash;30 Hz', 'Overthinking, anxious, on guard', 22, 11, RED, False),
      ('Beta', '13&ndash;20 Hz', 'Busy, alert, problem solving', 13, 15, '#d9822b', False),
      ('Alpha', '8&ndash;12 Hz', 'Calm, relaxed, present', 7, 21, 'var(--violet)', True),
      ('Theta', '4&ndash;8 Hz', 'Deep meditation, dreamy, open', 4, 26, 'var(--purple)', True)]
g = ''
for i, (name, hz, feel, cyc, amp, col, goal) in enumerate(BW):
    y = 14 + i * 90; cy = y + 39
    g += '<rect x="30" y="%d" width="1010" height="78" rx="16" fill="#fff" stroke="%s" stroke-width="%d"/>' % (y, 'var(--green)' if goal else 'var(--line)', 4 if goal else 3)
    g += t(60, cy - 4, name, 25, col, 800, 'start') + t(60, cy + 24, hz, 18, 'var(--soft)', 600, 'start')
    g += wave(250, 360, cy, cyc, amp, col)
    g += t(650, cy + 8, feel, 22, 'var(--ink)', 700, 'start')
g += ('<path d="M1110 40 V330 m-16 -18 l16 18 l16 -18" fill="none" stroke="var(--violet)" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/>'
      '<text x="1150" y="185" text-anchor="middle" font-size="20" font-weight="800" fill="var(--violet)" transform="rotate(90 1150 185)">Sensing the space</text>')
S.append(slide('What Happens In Your Brain', 'Your Brainwaves <em>Slow Down</em>',
               'As you sense the space, you move from busy beta into calm alpha and theta.',
               full(g, 'Brainwave table: high beta 20 to 30 hertz, overthinking; beta 13 to 20 hertz, busy; alpha 8 to 12 hertz, calm and relaxed; theta 4 to 8 hertz, deep meditation. Sensing the space moves you down from beta to alpha and theta'),
               'Brainwaves'))

# 6 practice 1 intro
S.append(slide('Practice 1', 'Let&rsquo;s Sense <em>The Space Around Us</em>', '',
               statement('Sit comfortably. <em>Close your eyes.</em>', 'Follow my voice. Keep the touch soft and steady, not forced.'),
               'Practice 1'))

# 7-15 attention exercise slides removed (Olly 2026-12-10): he guides it by voice, eyes closed

# 16 check-in
def card(cx, icon, a, b):
    return ('<rect x="%d" y="30" width="260" height="310" rx="22" fill="#fff" stroke="var(--line)" stroke-width="3"/>' % (cx - 130)
            + icon + t(cx, 262, a, 25, 'var(--ink)', 800) + t(cx, 298, b, 19, 'var(--soft)', 600))
breath = lambda cx: '<path d="M%d 140 q17 -34 35 0 t35 0 t35 0 t35 0" fill="none" stroke="var(--violet)" stroke-width="6" stroke-linecap="round"/>' % (cx - 70)
mind = lambda cx: ('<circle cx="%d" cy="140" r="44" fill="#fff" stroke="var(--violet)" stroke-width="4"/>' % cx
                   + ''.join('<circle cx="%d" cy="140" r="6" fill="var(--violet)" fill-opacity="%s"/>' % (cx - 18 + i * 18, op) for i, op in enumerate(('1', '.5', '.2'))))
g = (card(150, breath(150), 'Breathing slowed', 'Slower and deeper')
     + card(450, person(450, 78, .42, 1, True), 'Body softened', 'Shoulders dropped')
     + card(750, mind(750), 'Mind went quieter', 'Fewer thoughts')
     + card(1050, bubble(1050, 140, 95, 'Still busy?', RED), 'Totally normal', 'It gets easier'))
S.append(slide('Check In', 'How <em>Did That Feel?</em>', 'Type what you noticed in the chat.',
               full(g, 'Four things you might notice: breathing slowed, body softened, mind went quieter, or still busy which is totally normal'),
               'Check in'))

# 17 get ready (Olly 2026-12-10: step 1 = drop all expectations, so it doesn't cause angst)
smile = lambda cx: ('<circle cx="%d" cy="140" r="46" fill="#fff" stroke="var(--violet)" stroke-width="4"/>' % cx
                    + '<path d="M%d 132 q8 6 16 0 M%d 132 q8 6 16 0" fill="none" stroke="var(--ink)" stroke-width="4" stroke-linecap="round"/>' % (cx - 24, cx + 8)
                    + '<path d="M%d 154 q16 14 32 0" fill="none" stroke="var(--ink)" stroke-width="4" stroke-linecap="round"/>' % (cx - 16))
sym = lambda cx: '<svg x="%d" y="80" width="120" height="120" viewBox="0 0 200 200" fill="none">%s</svg>' % (cx - 60, SYM)
pagei = lambda cx: ('<rect x="%d" y="88" width="80" height="104" rx="8" fill="#fff" stroke="var(--violet)" stroke-width="4"/>' % (cx - 40)
                    + ''.join('<path d="M%d %d h48" stroke="var(--violet)" stroke-width="4" stroke-linecap="round"/>' % (cx - 24, y) for y in (114, 134, 154, 174)))
heart = lambda cx: ('<circle cx="%d" cy="140" r="54" fill="var(--violet)" fill-opacity=".18" class="wallglow"/>' % cx
                    + '<path d="%s" transform="translate(%d 140) scale(2.3)" fill="#ec4899"/>' % (HEART, cx))
g = (card(150, smile(150), 'No expectations', 'Just enjoy it')
     + card(450, sym(450), 'Your symbol', 'Ready to bring to mind')
     + card(750, pagei(750), 'Your intentions', 'Your page close by')
     + card(1050, heart(1050), 'Your feeling', 'Your Emotional Resonance'))
S.append(slide('Practice 2', 'Get Ready <em>For The Meditation</em>', 'No pressure. There&rsquo;s no right way to feel.',
               full(g, 'Drop all expectations and just enjoy it, then have your symbol, your page of intentions and your Emotional Resonance ready'), 'Get ready'))

# 18 the steps
STEPS = [('Slow', 'down'), ('Sense', 'the space'), ('Become', 'the space'), ('Your', 'symbol'), ('Your', 'intentions'), ('Feel', 'it now'), ('Let', 'it go')]
g = '<path d="M120 170 H1080" stroke="var(--line)" stroke-width="6" stroke-linecap="round"/>'
for i, (a, b) in enumerate(STEPS):
    x = 120 + i * 160
    last = i == len(STEPS) - 1
    g += '<circle cx="%d" cy="170" r="40" fill="%s" stroke="var(--purple)" stroke-width="4"/>' % (x, 'var(--purple)' if i == 5 else '#fff')
    g += t(x, 181, str(i + 1), 30, '#fff' if i == 5 else 'var(--purple)', 800)
    g += t(x, 262, a, 23, 'var(--ink)', 800) + t(x, 292, b, 21, 'var(--soft)', 600)
S.append(slide('Practice 2', 'Let&rsquo;s <em>Meditate Together</em>', 'Here&rsquo;s what we&rsquo;ll go through, step by step.',
             full(g, 'Seven steps: slow down, sense the space, become the space, your symbol, your intentions, feel it now, let it go'),
             'Steps'))

# 19 feedback (Olly 2026-12-10: generic question only, no specific outcomes people get tied to)
S.append(slide('Your Feedback', 'How <em>Did It Go?</em>', '',
               statement('How was it <em>for you?</em>', 'Whatever came up is fine. Share it in the chat.'), 'Feedback'))
# 20 Q&A
S.append(slide('Your Questions', 'Ask Me <em>Anything</em>', '',
               statement('Any questions? <em>Ask me anything.</em>', 'Type it in the chat or unmute and ask.'), 'Q&A'))

body = '<div class="stage" id="stage">\n\n' + '\n'.join(S) + '\n</div>\n'
out = head.replace('<title>The Emotional Resonance Method</title>', '<title>Live Meditation Workshop</title>') + body + tail
k = iter(range(1, 999))
out = re.sub(r'<section class="slide"(?: data-n="\d+")?>', lambda m: '<section class="slide" data-n="%d">' % next(k), out)
open('live-meditation-workshop.html', 'w', encoding='utf-8').write(out)
print('live-meditation-workshop.html slides:', out.count('<section class="slide"'))
