"""The Krak Prompt Pack (free lead magnet). Writes krak-prompts.html."""
from kit import *
import sys
BONUS = 'bonus' in sys.argv

T = 'KRAK PROMPT PACK'
P = []
n = [0]


def pg(body, part=''):
    n[0] += 1
    P.append(page(body, top_r=part, foot_l=T, foot_r=f'{n[0]:02d}' if n[0] > 1 else ''))


S = [
 ('Time & tasks', 'Find the 20 minutes before you find the idea.', [
  ('Find my 20 minutes', 'Here is my normal weekday, hour by hour: [paste your day]. Find 3 slots where I could protect 20 minutes for a side business. For each, give the time, what I\'d probably have to give up, and one risk that could kill it. Then recommend the single best one.'),
  ('Needs me vs doesn\'t need me', 'Here is everything on my plate this week: [list]. Sort it into two columns: NEEDS ME (only I can do it) and DOESN\'T NEED ME (can be delegated, automated, batched or dropped). For every item in the second column, say exactly how to get it off my plate.'),
  ('Shrink the task', 'I keep putting off [task]. Break it into steps that each take under 20 minutes. The first step must be so small it feels almost stupid. Number them.'),
  ('The excuse audit', 'My reasons for not starting are: [list your excuses]. For each one, say whether it\'s a real constraint or a feeling. For the real ones, give a workaround that fits in 20 minutes a day. Be blunt, not motivational.'),
  ('Plan my week', 'My side business is [one-line lane]. I have 20 minutes a day, Monday to Saturday. Plan my week: one job per day covering ideas, writing, posting, building my offer and a review. Make it a simple table.'),
 ]),
 ('Finding your lane', 'One audience. One problem. One platform.', [
  ('My one-line lane', 'Help me write one sentence in this shape: "I help [who] [get what] without [the pain they hate]." About me: my job is [job], people ask me about [topics], I learned [hard-won skill] the hard way. Give me 5 versions, from broad to very specific, and tell me which one is easiest to make content about.'),
  ('Who exactly?', 'My lane is: [one-line lane]. Describe 3 specific people who\'d need this: their job, their typical day, the exact words they\'d use to describe their problem, and where they scroll. Don\'t invent statistics.'),
  ('Pressure-test the lane', 'Here is my side business idea: [idea]. Argue against it like a skeptical friend: who already does this, why people might not pay, what\'s hard about it with only 20 minutes a day. Then tell me the one change that would make it stronger.'),
  ('The 3-people message', 'Write a short, casual DM I can send to people who fit [lane], describing [product idea] at [price]. It should ask if they\'d want it, without being pushy and without promising results. Under 60 words.'),
 ]),
 ('Content', 'Never start from a blank page again.', [
  ('Fill the Idea Bank', 'My lane is [one-line lane]. Give me 25 post ideas, 5 each tagged PAIN (a problem they feel), MYTH (advice that\'s wrong), HOW (a step-by-step), NUMBERS (simple math they haven\'t done) and STORY (a relatable moment). One line each. No invented statistics.'),
  ('The 6-part post', 'Write a post about [idea] for [audience] using this structure: 1. Hook (blunt, specific, one line). 2. Tension (the problem they feel). 3. Data (a real number, ideally simple arithmetic they can check, never a made-up statistic). 4. Shift (what to believe instead). 5. Do this (one action for today). 6. CTA: [your call to action]. Keep it plain and short.'),
  ('1 idea → 5 posts', 'Turn this post into 5 formats: [paste post]. 1) A 20-second reel script with on-screen text for each beat. 2) A 6-slide carousel, one line per slide. 3) A caption. 4) A 5-post thread. 5) A story with a yes/no poll. Keep the same idea in all five.'),
  ('8 hooks, one idea', 'Write 8 hooks for a post about [idea], one for each pattern: call-out, myth, math, red flag, POV, mistake, list, swap. Each under 12 words. No clickbait: the hook must be true to what the post delivers.'),
  ('Make it sound like me', 'Here are 3 things I\'ve written: [paste]. Describe my voice in 5 short rules. Then rewrite this draft so it sounds like me, not like an AI: [paste draft]. Cut every word I wouldn\'t say out loud.'),
  ('Reel script', 'Write a 20-second vertical video script about [idea]. Give it as a table: second, what\'s on screen, on-screen text (max 6 words). The first second must show the hook as text. End with [CTA].'),
  ('Comment → next post', 'Here are comments and DMs I got this week: [paste]. Group them into themes. For each theme, give one post idea that answers it, and its hook.'),
  ('Caption polish', 'Tighten this caption: [paste]. Keep my meaning and voice, cut it by a third, make the first line stronger, add one clear call to action at the end, and suggest 5 relevant hashtags.'),
 ]),
 ('Offer & sales', 'A free thing, a small thing, and an honest way to sell them.', [
  ('Free thing ideas', 'My lane is [lane]. Suggest 5 free lead magnets I could build in one weekend (a checklist, template, one-page guide or prompt pack). Each must deliver one quick, specific win and lead naturally to a paid product about [topic].'),
  ('Outline the paid product', 'Outline a $[price] digital product for [audience] that solves [problem]. Give the title, the promised result in one line, the sections, and what I can cut to ship it in 2 weeks of 20-minute sessions.'),
  ('Honest sales page', 'Write a short sales page for [product] at $[price] for [audience]. Sections: the problem, what\'s inside, who it\'s for, who it\'s NOT for, the price, and [refund policy]. No income claims, no fake scarcity, no countdown timers.'),
  ('Answer the objections', 'People who are interested in [product] hesitate because: [objections, or "you guess"]. Write a calm, honest one-to-two sentence answer to each. Never pressure, never overpromise.'),
  ('Bio in 3 lines', 'Write 5 options for my social bio in 3 short lines: what I do ([lane]), who it\'s for, and "Free [thing] ↓". Under 150 characters total.'),
 ]),
 ('Weekly review', '15 minutes on Saturday. Keep, kill or double.', [
  ('Keep, kill, double', 'Here are this week\'s posts with views, shares, follows and link clicks: [paste]. Calculate shares per 1,000 views for each. Label every post KEEP, KILL or DOUBLE and explain why in one line. Then suggest 2 posts for next week based on the DOUBLE.'),
  ('What\'s actually working?', 'Here are my last 4 weeks of numbers: [paste tracker]. What changed? What should I do more of and stop doing? Base it only on my numbers, and tell me if there isn\'t enough data yet to judge.'),
  ('Guru check', 'Someone is selling me this: [paste the offer or sales page]. Check it for red flags: unverifiable income claims, fake scarcity, pressure to decide fast, a course that mainly teaches selling the course. Give me 3 questions to ask before I pay anything.'),
 ]),
]

# ---------- cover ----------
pg(f"""<div style="margin-top:120px" class="kick">{"Bonus · with The Krak System" if BONUS else "Free · from Makonkrak"}</div>
<h1 style="font-size:140px;margin-top:26px">The Krak<br>Prompt<br>Pack.</h1>
<div class="big" style="font-size:46px;max-width:760px">25 copy-paste AI prompts for building a side business in 20 minutes a day.</div>
<div class="art" style="right:30px;bottom:80px">{fig_desk(500, 404)}</div>""")

# ---------- how to use ----------
pg(f"""<div class="kick">Start here</div><h2>How to use this.</h2>
<ol class="steps"><li><b>Copy a prompt</b> into any AI chat: ChatGPT, Claude, Gemini, whichever you already use. Every prompt card is real, selectable text.</li>
<li><b>Fill in the [brackets].</b> The more specific you are, the better the answer. "Nurses on night shift" beats "busy people".</li>
<li><b>Check what comes back.</b> AI drafts; you decide. Cut anything that doesn't sound like you, and never post a statistic you can't check.</li></ol>
<table style="margin-top:40px"><tr><th>Section</th><th>Prompts</th></tr>""" + ''.join(f'<tr><td><b>{t}</b></td><td>{len(ps)}</td></tr>' for t, _, ps in S) + """</table>
<p class="muted">Each prompt is numbered. The Krak System guide points to them by number.</p>""")

# ---------- prompts: flow onto pages by measured height ----------
import json, os
allp = [p for _, _, ps in S for p in ps]
heads = [f'<div class="kick">{t}</div><h2 style="font-size:52px;margin-top:8px">{sub}</h2>' for t, sub, _ in S]
if not os.path.exists('heights.json') or os.environ.get('REMEASURE'):
    open('measure.html', 'w').write(doc('m', [page(''.join(f'<div class="hd">{h}</div>' for h in heads) +
        ''.join(prompt(f'#00 · {l.upper()}', t) for l, t in allp))]))
    os.system('node measure.js')
H = json.load(open('heights.json'))
BUDGET = 1350 - 110 - 140  # top padding to above footer
k = 0
cur, used, curtitle = '', 0, ''
def flush():
    global cur, used
    if cur: pg(cur, curtitle.upper())
    cur, used = '', 0
for si, (title, sub, ps) in enumerate(S):
    hh = H['heads'][si] + (40 if used else 0)
    if used and used + hh + H['cards'][k] > BUDGET: flush(); hh = H['heads'][si]
    if not cur: curtitle = title
    cur += f'<div style="margin-top:{hh - H["heads"][si]}px">{heads[si]}</div>'; used += hh
    for lab, tx in ps:
        h = H['cards'][k]
        if used + h > BUDGET:
            flush(); curtitle = title
            cur = f'<div class="kick">{title} · continued</div>'; used = 40
        k += 1
        cur += prompt(f'#{k:02d} · {lab.upper()}', tx); used += h
flush()

# ---------- closing page ----------
if BONUS:
    pg(f"""<div style="margin-top:70px" class="kick">You have both halves</div><h1 style="font-size:110px">Prompts draft.<br>The system ships.</h1>
<p style="max-width:700px">Use these alongside <b>The Krak System</b>. Every page of the guide that says "prompt #" points to a card in this pack.</p>
<div class="card glow" style="max-width:700px"><div class="lab">Start here</div><p style="color:#fff">Day 1 of the 30-day plan (guide page 23). Prompt #01 finds your 20 minutes.</p></div>
<p class="muted" style="max-width:640px">Stay cracked.</p>
<div class="art" style="right:40px;bottom:90px">{fig_crack(300, 358)}</div>""")
else:
    pg(f"""<div style="margin-top:70px" class="kick">Want the whole system?</div><h1 style="font-size:110px">Prompts draft.<br>Systems ship.</h1>
<p style="max-width:700px">These prompts do the first draft. <b>The Krak System</b> tells you what to draft, on which day, and what to do with the numbers after.</p>
<div class="card glow" style="max-width:700px"><div class="lab">The Krak System · $12</div><p style="color:#fff">29 pages · the one-lane method · the 6-part post · 1 idea → 5 posts · the offer ladder · the 4-number tracker · a day-by-day 30-day plan · screenshot-ready templates.</p></div>
<p class="muted" style="max-width:640px">Link in bio. Stay cracked.</p>
<div class="art" style="right:40px;bottom:90px">{fig_crack(300, 358)}</div>""")

open('krak-prompts-bonus.html' if BONUS else 'krak-prompts.html', 'w').write(doc('The Krak Prompt Pack by Makonkrak', P))
print('pages', len(P), 'prompts', k)
