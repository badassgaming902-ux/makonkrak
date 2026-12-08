"""Krak Starter: the free 5-prompt sampler. The full 25 come with The Krak System. Writes krak-starter.html."""
import ast, re
from kit import *

# Reuse the exact prompt text from pack.py (S list) without running pack.py.
src = open('pack.py').read()
S = ast.literal_eval(re.search(r'^S = (\[.*?^\])', src, re.S | re.M).group(1))
allp = [p for _, _, ps in S for p in ps]
PICK = [1, 2, 6, 11, 23]  # numbers in the full pack

T = 'KRAK STARTER'
P = []
n = [0]


def pg(body, part=''):
    n[0] += 1
    P.append(page(body, top_r=part, foot_l=T, foot_r=f'{n[0]:02d}' if n[0] > 1 else ''))


pg(f"""<div style="margin-top:120px" class="kick">Free · from Makonkrak</div>
<h1 style="font-size:150px;margin-top:26px">Krak<br>Starter.</h1>
<div class="big" style="font-size:46px;max-width:760px">5 copy-paste AI prompts to start a side business in 20 minutes a day.</div>
<div class="art" style="right:30px;bottom:80px">{fig_desk(500, 404)}</div>""")

pg("""<div class="kick">Start here</div><h2>How to use this.</h2>
<ol class="steps"><li><b>Copy a prompt</b> into any AI chat: ChatGPT, Claude, Gemini, whichever you already use. The prompt cards are real, selectable text.</li>
<li><b>Fill in the [brackets].</b> The more specific you are, the better the answer. "Nurses on night shift" beats "busy people".</li>
<li><b>Check what comes back.</b> AI drafts; you decide. Cut anything that doesn't sound like you, and never post a statistic you can't check.</li></ol>
<div class="card glow"><div class="lab">Run them in order</div><p style="color:#fff">Find your 20 minutes → clear your plate → pick your lane → write your first post → review the week. That's the whole loop, in five prompts.</p></div>
<p class="muted">The numbers on each card match the full 25-prompt Krak Prompt Pack.</p>""")

cards = [prompt(f'#{i:02d} · {allp[i-1][0].upper()}', allp[i-1][1]) for i in PICK]
pg('<div class="kick">The prompts</div>' + ''.join(cards[:3]), 'PROMPTS')
pg('<div class="kick">The prompts · continued</div>' + ''.join(cards[3:]), 'PROMPTS')

pg(f"""<div style="margin-top:70px" class="kick">That's 5 of 25</div><h1 style="font-size:110px">The other 20<br>come with<br>the system.</h1>
<p style="max-width:700px"><b>The Krak System</b> tells you what to draft, on which day, and what to do with the numbers after. The full <b>Krak Prompt Pack</b> comes with it as a bonus.</p>
<div class="card glow" style="max-width:700px"><div class="lab">The Krak System · $12</div><p style="color:#fff">29-page guide · day-by-day 30-day plan · screenshot-ready templates · + all 25 prompts as a bonus.</p></div>
<p class="muted" style="max-width:640px">Link in bio. Stay cracked.</p>
<div class="art" style="right:40px;bottom:90px">{fig_crack(300, 358)}</div>""")

open('krak-starter.html', 'w').write(doc('Krak Starter by Makonkrak', P))
print('pages', len(P), [allp[i-1][0] for i in PICK])
