"""THE FIRST CRACK: the free product. 7 days, 20 minutes a day. Writes first-crack.html."""
import ast, re
from kit_dark import *

src = open('pack.py').read()
S = ast.literal_eval(re.search(r'^S = (\[.*?^\])', src, re.S | re.M).group(1))
allp = [p for _, _, ps in S for p in ps]

T = 'THE FIRST CRACK'
P = []
n = [0]


def pg(body, part=''):
    n[0] += 1
    P.append(page(body, top_r=part, foot_l=T, foot_r=f'{n[0]:02d}' if n[0] > 1 else ''))


pg(f"""{crack(1350, 980)}<div style="margin-top:96px" class="kick">Free · from Makonkrak</div>
<h1 style="font-size:150px;margin-top:20px">The first<br><em>crack.</em></h1>
<div class="big" style="max-width:640px">Find the hours your 9-to-5 doesn't own.</div>
<p style="max-width:560px">7 days. 20 minutes a day. One page at a time.</p>
<div class="art" style="right:20px;bottom:70px">{fig_crack(440, 700)}</div>""")

pg("""<div class="kick">Read this first</div><h2>Your 9-to-5 is a system.<br>It was built to keep you <em>there.</em></h2>
<p>Not by villains. By design. A salary that covers the month and not much more. A schedule that leaves you too tired to build anything after it. A ladder that rewards waiting.</p>
<p>A system that tight still has <b>cracks</b>: small pockets of time it doesn't own. This guide finds yours, then proves for 7 days that you can use one.</p>
<div class="card"><div class="lab">What this is not</div><p>A plan to quit your job, or a promise of money. Nobody can promise you income from a PDF. This gives you hours, and a way to use them.</p></div>
<div class="card glow"><div class="lab">The deal</div><p style="color:#fff">One page a day. Do the box at the bottom. Day 7, you'll know if you're ready for the protocol.</p></div>""", 'DAY 0')

pg("""<div class="kick">Day 1 · Expose</div><h2>The week they <em>sold</em> you.</h2>
<p>A week has 168 hours. Here's a typical 9-to-5 week, with the parts nobody puts in the job description:</p>
<table><tr><th>Where it goes</th><th>Math</th><th>Hours</th></tr>
<tr><td>Sleep</td><td>8 × 7</td><td>56</td></tr>
<tr><td>The job</td><td>8 × 5</td><td>40</td></tr>
<tr><td>Getting ready + commute</td><td>2 × 5</td><td>10</td></tr>
<tr><td>Unpaid lunch</td><td>0.5 × 5</td><td>2.5</td></tr>
<tr><td><b>Left over</b></td><td>168 − 108.5</td><td><b class="r" style="font-size:36px">59.5</b></td></tr></table>
<p>That's almost <b>60 hours a week</b> the job doesn't pay for and doesn't own. So where do they go? Mostly into recovering from the other 108.</p>
""" + do('Redo this table with <b>your</b> numbers. Write the leftover number big, somewhere you\'ll see it.'), 'DAY 1')

pg("""<div class="kick">Day 2 · The audit</div><h2>Where your 60 hours <em>actually</em> go.</h2>
<p>Tonight, write down roughly how you spent your free hours today. Don't judge it. Just count.</p>
<table><tr><th>Activity</th><th style="width:200px">Hours today</th><th style="width:220px">× 7 = week</th></tr>""" +
   ''.join(f'<tr class="blank"><td class="muted">{a}</td><td></td><td></td></tr>' for a in ['Scrolling', 'TV / streaming', 'Chores + errands', 'People (family, friends)', 'Recovering (doing nothing)', 'Other']) + """</table>
""" + do('Fill it in before bed. Circle the biggest number that isn\'t people or rest. That\'s where your crack is hiding.'), 'DAY 2')

pg("""<div class="kick">Day 3 · The cracks</div><h2>Five cracks most 9-to-5s have.</h2>
<ol class="steps"><li><b>The first scroll.</b> The 20 minutes between waking up and getting up.</li>
<li><b>The commute.</b> If you're not driving, it's already yours.</li>
<li><b>The lunch they don't pay for.</b> Eat in 10, keep 20.</li>
<li><b>After dinner, before the couch.</b> The couch wins every time it gets a head start.</li>
<li><b>The weekend morning.</b> One slot before the day fills up.</li></ol>
<div class="row" style="margin-top:20px;align-items:flex-end"><div><div class="num r">20</div><p class="muted" style="margin-top:4px">minutes a day</p></div>
<div><div class="num">121</div><p class="muted" style="margin-top:4px">hours a year (20 × 365 ÷ 60)</p></div></div>
""" + do('Pick <b>one</b> crack. Name it out loud: "12:40 to 1:00, in the car, phone on airplane mode."'), 'DAY 3')

pg(f"""<div class="kick">Day 4 · Protect it</div><h2>A crack you don't protect <em>closes.</em></h2>
<ol class="steps"><li><b>Same time, same place.</b> Your brain stops negotiating when the answer is always the same.</li>
<li><b>Name it.</b> A repeating calendar event called <b>KRAK</b>. Nobody asks what it is.</li>
<li><b>Airplane mode.</b> The system's favourite tool is the notification.</li>
<li><b>Lower the bar.</b> Missed it? Do 5 minutes. 5 still counts. Zero breaks the chain.</li></ol>
{prompt(f'#01 · {allp[0][0].upper()}', allp[0][1])}
{do('Create the KRAK event for the next 7 days. Use the prompt if you can\'t find a slot.')}""", 'DAY 4')

pg(f"""<div class="kick">Day 5 · Use it</div><h2>What to put in the crack.</h2>
<p>Not a business plan. One question: <b>what could you help someone with?</b> Run this in your crack today:</p>
{prompt(f'#06 · {allp[5][0].upper()}', allp[5][1])}
<p class="muted">Paste it into any AI chat (ChatGPT, Claude, Gemini). Fill in the [brackets]. Keep the line that sounds most like you.</p>
{do('Write your one line. It doesn\'t need to be good. It needs to exist.')}""", 'DAY 5')

pg(f"""<div class="kick">Day 6 · Say it out loud</div><h2>One post. <em>Not</em> a brand.</h2>
<p>Today's crack: turn your one line into one post. It's not a launch. It's proof you can make something in 20 minutes.</p>
{prompt(f'#11 · {allp[10][0].upper()}', allp[10][1])}
{do('Post it, or save it as a draft. Both count. The point is it exists outside your head.')}""", 'DAY 6')

pg("""<div class="kick">Day 7 · The test</div><h2>Did the crack <em>hold?</em></h2>
<table><tr><th>Day</th><th>Used the crack?</th><th>Minutes</th></tr>""" + ''.join(f'<tr><td><b>{d}</b></td><td></td><td></td></tr>' for d in range(1, 8)) + """</table>
<div class="row"><div class="card"><div class="lab">5 or more days</div><p>The crack is real. You're ready for the protocol.</p></div>
<div class="card"><div class="lab">Fewer than 5</div><p>Move the crack, not the goal. Pick another slot. Run the 7 days again.</p></div></div>""", 'DAY 7')

pg(f"""{crack(1350, 60)}<div style="margin-top:60px" class="kick">You found one crack</div><h1 style="font-size:104px">Now build<br>something <em>in it.</em></h1>
<p style="max-width:610px">A crack is time. <b>The Crack Protocol</b> is what to do with it: 30 days, 20 minutes a day, from one line to a first offer live.</p>
<div class="card glow" style="max-width:620px"><div class="lab">The Crack Protocol · $19</div><p style="color:#fff">29-page protocol · day-by-day 30-day plan · the 6-part post · the offer ladder · the 4-number tracker · + The Krak Prompts: all 25.</p></div>
<p class="muted" style="max-width:600px;font-size:24px">Link in bio @itsmakonkrak. No income promised or implied. Stay cracked.</p>
<div class="art" style="right:0;bottom:70px">{fig_red(380, 600)}</div>""")

open('first-crack.html', 'w').write(doc('The First Crack by Makonkrak', P))
print('pages', len(P), [allp[i][0] for i in (0, 5, 10)])
