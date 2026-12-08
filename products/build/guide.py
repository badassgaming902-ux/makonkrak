"""The Krak System: the $12 guide. Writes krak-system.html."""
from kit import *

T = 'THE KRAK SYSTEM'
P = []
n = [0]


def pg(body, part=''):
    n[0] += 1
    P.append(page(body, top_r=part, foot_l=T, foot_r=f'{n[0]:02d}' if n[0] > 1 else ''))


# ---------- cover ----------
pg(f"""<div style="margin-top:120px" class="kick">Makonkrak presents</div>
<h1 style="font-size:150px;margin-top:26px">The Krak<br>System.</h1>
<div class="big" style="font-size:50px;max-width:820px">Build a side business in 20 minutes a day.</div>
<p style="max-width:640px">For people with a 9-to-5. No gurus, no 5 AM routine, no $2,000 course. One system, one page at a time.</p>
<div class="card glow" style="max-width:560px;padding:22px 28px"><div class="lab">+ Bonus included</div><p style="color:#fff;font-size:28px">The Krak Prompt Pack: 25 copy-paste AI prompts</p></div>
<div class="art" style="right:40px;bottom:90px">{fig_crack(440, 525)}</div>""")

# ---------- how to use ----------
pg(f"""<div class="kick">Start here</div><h2>This isn't a course.<br>It's a system.</h2>
<p>You won't watch twelve modules. You'll read one page, then do the one thing at the bottom of it. Most pages take under 20 minutes to act on.</p>
<ol class="steps"><li><b>Read it once, fast.</b> Twenty minutes, start to end, so you see the whole machine.</li>
<li><b>Then run the 30-day plan</b> (page 23). It tells you which page to use on which day.</li>
<li><b>Screenshot the templates</b> at the back. They're sized for your phone.</li></ol>
<div class="card"><div class="lab">The rule</div><p>Every page ends with a <b>DO THIS</b> box. If you only read the boxes, you still get most of the value.</p></div>
<div class="card"><div class="lab">What this won't do</div><p>Promise you money. Anyone who promises income from a PDF is selling the PDF, not the result. This gives you a system; the reps are yours.</p></div>""")

# ---------- contents ----------
pg("""<div class="kick">Contents</div><h2>Six parts.</h2>
<table><tr><th>Part</th><th>What you get</th><th>Page</th></tr>
<tr><td><b>1. The math</b></td><td>Find 20 minutes. Plan a 9-to-5 week.</td><td>04</td></tr>
<tr><td><b>2. One lane</b></td><td>Pick one audience, one problem, one platform.</td><td>06</td></tr>
<tr><td><b>3. The content engine</b></td><td>Idea Bank, the 6-part post, hooks, 1 idea → 5 posts.</td><td>09</td></tr>
<tr><td><b>4. The offer</b></td><td>A free thing, a $10–30 thing, and where to sell them.</td><td>14</td></tr>
<tr><td><b>5. Run it</b></td><td>Answer once, track 4 numbers, the weekly review, red flags.</td><td>18</td></tr>
<tr><td><b>6. 30 days</b></td><td>Day by day, plus the templates.</td><td>23</td></tr></table>
<p class="muted">Every number in this guide is arithmetic you can check yourself. No borrowed statistics, no screenshots of someone else's dashboard.</p>""")

# ---------- PART 1 ----------
pg(f"""<div class="kick">Part 1 · The math</div><h2>20 minutes a day is a part-time job.</h2>
<div class="row" style="margin-top:40px;align-items:flex-end"><div><div class="num">20</div><p class="muted" style="margin-top:6px">minutes a day</p></div>
<div><div class="num">121</div><p class="muted" style="margin-top:6px">hours a year (20 × 365 ÷ 60)</p></div></div>
<p>That's about three full 40-hour work weeks, without quitting anything. You don't need a free weekend. You need the same 20 minutes, every day, in the same place.</p>
<p><b>Where 20 minutes usually hides:</b> the first scroll after you wake up, your lunch break, the commute if you're not driving, the 20 minutes after dinner before the couch wins.</p>
{do('Pick <b>one</b> 20-minute slot and name it out loud: "7:40 to 8:00, at the kitchen table." Put it in your phone calendar as a repeating event called <b>KRAK</b>.')}""", 'PART 1')

pg(f"""<div class="kick">Part 1 · The math</div><h2>The 9-to-5 week.</h2>
<p>Every day has one job. You never sit down and wonder what to do.</p>
<table><tr><th>Day</th><th>Job (20 min)</th></tr>
<tr><td><b>Mon</b></td><td>Ideas: add 5 to the Idea Bank. Pick this week's one idea.</td></tr>
<tr><td><b>Tue</b></td><td>Make: write the main post with the 6-part structure.</td></tr>
<tr><td><b>Wed</b></td><td>Make: cut it into the other formats (1 → 5).</td></tr>
<tr><td><b>Thu</b></td><td>Ship: post. Reply to every comment in the first hour.</td></tr>
<tr><td><b>Fri</b></td><td>Build: 20 minutes on your offer (Part 4).</td></tr>
<tr><td><b>Sat</b></td><td>Review: the 4 numbers (page 19). Keep, kill or double.</td></tr>
<tr><td><b>Sun</b></td><td><b>Off.</b> Rest is part of the system, not a reward for it.</td></tr></table>
{do('Screenshot this table and set it as your lock screen for the first two weeks.')}""", 'PART 1')

# ---------- PART 2 ----------
pg(f"""<div class="kick">Part 2 · One lane</div><h2>One audience. One problem. One platform.</h2>
<p>Most side hustles die from too many lanes: a TikTok, a newsletter, a dropshipping store and a course idea, all at 10%. Twenty minutes a day can carry <b>one</b> lane to 100%. It can't carry four to 25%.</p>
<div class="card glow"><div class="lab">Your one-line lane</div><p style="font-size:34px;color:#fff">I help <b>[who]</b> <b>[get what]</b> without <b>[the pain they hate]</b>.</p></div>
<p>Example: <i>"I help nurses on night shift meal-prep for the week without spending their day off cooking."</i> Specific enough that the right person thinks "that's me".</p>
{do('Write your one line. Don\'t perfect it; you\'ll sharpen it after 10 posts. Use prompt #06 in your bonus Prompt Pack if you\'re stuck.')}""", 'PART 2')

pg(f"""<div class="kick">Part 2 · One lane</div><h2>Finding your lane: 3 questions.</h2>
<ol class="steps"><li><b>What do people already ask you about?</b> At work, in the group chat, at family dinners. That's proof someone values it.</li>
<li><b>What did you learn the hard way in the last 2 years?</b> People one or two steps behind you are your easiest audience. You don't need to be an expert, just ahead.</li>
<li><b>What would you happily do on a slow Saturday?</b> Twenty minutes a day for a year only works on something you don't hate.</li></ol>
<p>Your lane sits where at least two answers overlap.</p>
<div class="card"><div class="lab">Platform</div><p>Pick the one you already open every day. You'll learn its rhythm faster because you already scroll it. Add a second platform only after 30 posts on the first.</p></div>
{do('Answer the 3 questions in your notes app, 3 bullets each. Circle the overlap.')}""", 'PART 2')

pg(f"""<div class="kick">Part 2 · One lane</div><h2>The 3-people test.</h2>
<p>Before you build anything you'd sell, find out if anyone wants it. It takes a week, and it saves you three months.</p>
<ol class="steps"><li><b>Describe the thing in one message:</b> what it is, who it's for, the price.</li>
<li><b>Send it to 10 people who fit your lane.</b> Not friends being nice; people with the actual problem.</li>
<li><b>Count the "I'd pay for that, send it when it's ready".</b> Polite "sounds cool" doesn't count.</li></ol>
<div class="card glow"><div class="lab">The rule</div><p style="color:#fff">3 real yeses: build it. Fewer: change the problem or the audience, not the font.</p></div>
{do('Write the one-message description now, even if the product doesn\'t exist. You\'ll send it in week 3 of the plan.')}""", 'PART 2')

# ---------- PART 3 ----------
pg(f"""<div class="kick">Part 3 · The content engine</div><h2>The Idea Bank.</h2>
<p>You never "think of something to post". You open the bank and pick. Ideas show up in the shower, at work, mid-scroll. If they have no home, they're gone in an hour.</p>
<p><b>One home only:</b> a single note pinned to the top of your notes app. Every idea gets one line and one tag:</p>
<table><tr><th>Tag</th><th>Means</th><th>Example line</th></tr>
<tr><td><b>PAIN</b></td><td>a problem they feel</td><td>answering the same DM 40 times</td></tr>
<tr><td><b>MYTH</b></td><td>advice that's wrong</td><td>"just be consistent"</td></tr>
<tr><td><b>HOW</b></td><td>a step-by-step</td><td>pricing a first product</td></tr>
<tr><td><b>NUMBERS</b></td><td>math they haven't done</td><td>20 min/day = 121 hrs/yr</td></tr>
<tr><td><b>STORY</b></td><td>something that happened</td><td>family thought it was a scam</td></tr></table>
{do('Create the note. Title it <b>IDEA BANK</b>, pin it, and add 10 ideas today, two of each tag.')}""", 'PART 3')

pg(f"""<div class="kick">Part 3 · The content engine</div><h2>The 6-part post.</h2>
<p>Every post runs the same skeleton, so you're never starting from a blank page.</p>
<ol class="steps"><li><b>Hook.</b> The line that stops the scroll. Blunt and specific.</li>
<li><b>Tension.</b> Name the problem they feel but haven't said out loud.</li>
<li><b>Data.</b> A real number, ideally arithmetic they can check.</li>
<li><b>Shift.</b> What to believe instead, in one or two lines.</li>
<li><b>Do this.</b> One action, small enough to happen today.</li>
<li><b>CTA.</b> Where to go next. One ask, never three.</li></ol>
<div class="card"><div class="lab">Example</div><p><b>Hook:</b> You don't have no time. You have no system. <b>Tension:</b> You get home at 6, you're fried, you scroll. <b>Data:</b> 20 min a day = 121 hours a year. <b>Shift:</b> You need a slot, not a free weekend. <b>Do this:</b> Pick tomorrow's 20 minutes now. <b>CTA:</b> Free system, link in bio.</p></div>""", 'PART 3')

pg(f"""<div class="kick">Part 3 · The content engine</div><h2>8 hooks that don't lie.</h2>
<p>A hook earns the next three seconds. It never promises what the post doesn't deliver.</p>
<table><tr><th>Pattern</th><th>Shape</th></tr>
<tr><td><b>Call-out</b></td><td>"If you have a 9-to-5 and a notes app full of ideas…"</td></tr>
<tr><td><b>Myth</b></td><td>"'Just be consistent' is not advice."</td></tr>
<tr><td><b>Math</b></td><td>"20 minutes a day is 121 hours a year."</td></tr>
<tr><td><b>Red flag</b></td><td>"3 signs your mentor is farming you."</td></tr>
<tr><td><b>POV</b></td><td>"POV: you told your family you're starting a business."</td></tr>
<tr><td><b>Mistake</b></td><td>"I wasted 6 months on this. Skip it."</td></tr>
<tr><td><b>List</b></td><td>"5 stages of every side hustle."</td></tr>
<tr><td><b>Swap</b></td><td>"Stop doing X. Do Y instead."</td></tr></table>
{do('Write the same idea with 3 different hook patterns. Post the one you\'d stop scrolling for.')}""", 'PART 3')

pg(f"""<div class="kick">Part 3 · The content engine</div><h2>1 idea → 5 posts.</h2>
<p>You don't need more ideas. You need to use each one five times.</p>
<table><tr><th>Format</th><th>How to cut it</th></tr>
<tr><td><b>1. Reel / short</b></td><td>Hook on screen in the first second, one point, 15–25 s.</td></tr>
<tr><td><b>2. Carousel</b></td><td>One slide per part of the 6-part structure.</td></tr>
<tr><td><b>3. Caption / text post</b></td><td>The full 6 parts, written out.</td></tr>
<tr><td><b>4. Thread</b></td><td>Hook as post 1, one line of reasoning per reply.</td></tr>
<tr><td><b>5. Story</b></td><td>Just the "Do this", with a poll: "Did it?" yes/no.</td></tr></table>
<p>Spread them over the week. Most of your audience misses most of your posts, so repeating an idea in a new format isn't spam; it's reach.</p>
{do('Take your best Idea Bank line and draft all 5 formats in one sitting. Prompt #12 in your bonus Prompt Pack does the first draft for you.')}""", 'PART 3')

pg(f"""<div class="kick">Part 3 · The content engine</div><h2>How often to post.</h2>
<div class="row" style="margin-top:34px"><div class="card glow"><div class="lab">Minimum</div><p style="font-size:44px;color:#fff;font-family:IT">3 a week</p></div>
<div class="card"><div class="lab">Good</div><p style="font-size:44px;color:#fff;font-family:IT">5 a week</p></div></div>
<p>Three posts a week for a year beats daily for three weeks and then nothing. The 9-to-5 week (page 05) gives you one main post plus its cuts, which is 3–5 posts from one 20-minute idea.</p>
<p><b>Same time of day, every time.</b> Your audience learns when you show up. So do you.</p>
<p><b>Reply to every comment in the first hour.</b> It's the cheapest reach there is, and it tells you what people actually want.</p>
{do('Pick your posting days and time, and add them to the KRAK calendar event.')}""", 'PART 3')

# ---------- PART 4 ----------
pg(f"""<div class="kick">Part 4 · The offer</div><h2>The ladder.</h2>
<p>Don't start with a $500 product. Start with a ladder people can climb one step at a time.</p>
<table><tr><th>Step</th><th>Price</th><th>Job</th></tr>
<tr><td><b>Free thing</b></td><td>$0</td><td>One quick win. Turns a viewer into someone on your list.</td></tr>
<tr><td><b>Small thing</b></td><td>$10–30</td><td>The full system for one problem. An easy yes.</td></tr>
<tr><td><b>Big thing</b></td><td>later</td><td>Coaching, a service, a bigger product, once buyers ask for more.</td></tr></table>
<p>The free thing is a <b>piece</b> of the small thing, not a different topic. Someone who liked the free win already knows what the paid one feels like.</p>
{do('Write one line for each step. The big thing can be "don\'t know yet". That\'s fine.')}""", 'PART 4')

pg(f"""<div class="kick">Part 4 · The offer</div><h2>Build the free thing in one weekend.</h2>
<ol class="steps"><li><b>One problem, one win.</b> A checklist, a template, a one-page guide or a prompt pack.</li>
<li><b>Short.</b> 1–5 pages. Longer than 10 minutes to use? That's the paid product.</li>
<li><b>Looks like your content.</b> Same colours, same voice. People should recognise it instantly.</li>
<li><b>Ends with one line about the paid product.</b> One. Not a sales page.</li>
<li><b>Delivered automatically.</b> They enter an email, they get the file. You never send it by hand.</li></ol>
<div class="card"><div class="lab">Easiest formats</div><p>A Canva or Google Docs PDF, a public Notion page, or a prompt list. Pick what you can finish this weekend.</p></div>
{do('Decide the format and the one win. Build it in two 20-minute slots.')}""", 'PART 4')

pg(f"""<div class="kick">Part 4 · The offer</div><h2>Price it like an impulse buy.</h2>
<p>Your first paid product isn't about profit. It's about getting your first 10 buyers and learning what they actually wanted.</p>
<ul><li><b>$10–30 for the first product.</b> Low enough that nobody needs to think about it.</li>
<li><b>Sell a result, not a page count:</b> "finally post 3 times a week", not "40 pages".</li>
<li><b>Raise the price once you have real reviews</b>, and tell people that's the plan. It's honest urgency.</li>
<li><b>Refunds:</b> decide your policy before launch and write it down. Never promise one you won't honour.</li></ul>
<div class="card glow"><div class="lab">Never</div><p style="color:#fff">Fake countdown timers. "Only 3 spots left" on a PDF. Income screenshots you can't back up. That's the guru playbook you're building against.</p></div>""", 'PART 4')

pg(f"""<div class="kick">Part 4 · The offer</div><h2>Where to sell it.</h2>
<p>You need one link in your bio that does three jobs: shows the products, takes payment, and delivers the file automatically.</p>
<p>Whop, Gumroad, Stan and Payhip all do this, and most charge a cut of each sale instead of a monthly fee. Pick the one you can set up tonight. You can move later.</p>
<div class="card"><div class="lab">Your bio, in 3 lines</div><p style="color:#fff">What you do (your one-line lane).<br>Who it's for.<br>Free [thing] ↓</p></div>
<p>Then <b>test it with a second email</b>: claim the free thing yourself and check the file arrives. Do this before you ever say "link in bio".</p>
{do('Set up the store, upload the free thing, test it with a second email, and put the link in your bio.')}""", 'PART 4')

# ---------- PART 5 ----------
pg(f"""<div class="kick">Part 5 · Run it</div><h2>Answer once, not 40 times.</h2>
<p>If the same 5 questions eat your evening, that's a system problem, not a time problem.</p>
<ol class="steps"><li><b>List the 5 questions</b> you get most in DMs and comments.</li>
<li><b>Write each answer once</b>, plainly, in your own voice.</li>
<li><b>Save them as quick replies</b> (Instagram and most apps support this) or turn each into a post you can link.</li></ol>
<p>Your 20 minutes are for building. Typing the same answer for the 41st time is not building.</p>
{do('Write your top 3 answers now, even if you only have 3 followers. Future you will copy-paste them.')}""", 'PART 5')

pg(f"""<div class="kick">Part 5 · Run it</div><h2>Track 4 numbers. Ignore the rest.</h2>
<table><tr><th>Number</th><th>Why it matters</th></tr>
<tr><td><b>Shares per 1,000 views</b></td><td>The clearest sign a post is genuinely useful. Make more of whatever wins.</td></tr>
<tr><td><b>Follows per post</b></td><td>Did the post make people want the next one?</td></tr>
<tr><td><b>Link clicks</b></td><td>Is your content pointing anywhere?</td></tr>
<tr><td><b>Sign-ups and sales</b></td><td>The only number that pays you.</td></tr></table>
<p><b>Ignore likes.</b> They feel good and predict almost nothing. A post with 30 likes and 12 shares beat a post with 300 likes and 1 share.</p>
{do('Copy the tracker template (page 27) and fill in last week, even if every number is zero. Zero is a starting line, not a verdict.')}""", 'PART 5')

pg(f"""<div class="kick">Part 5 · Run it</div><h2>The Saturday review: 15 minutes.</h2>
<p>Look at the week's posts next to the 4 numbers. Every post gets one word:</p>
<div class="row" style="margin-top:30px"><div class="card"><div class="lab">Keep</div><p>Did fine. Use the format again.</p></div>
<div class="card"><div class="lab">Kill</div><p>Lowest shares. Don't repeat that angle.</p></div>
<div class="card glow"><div class="lab">Double</div><p style="color:#fff">Best shares. Make 2 more like it next week.</p></div></div>
<p>Then ask one question: <b>what did people comment or DM about?</b> Those words are next week's hooks, and often your next product.</p>
{do('Put a 15-minute "REVIEW" event on Saturdays, right after your KRAK slot.')}""", 'PART 5')

pg(f"""<div class="kick">Part 5 · Run it</div><h2>Guru red flags.</h2>
<p>You'll be sold to constantly while you build. Run any course, mentor or "opportunity" through this list. Two or more ticks: walk away.</p>
<table><tr><th style="width:70px"></th><th>Red flag</th></tr>
<tr><td>☐</td><td>The car is in the thumbnail. The profit-and-loss statement isn't.</td></tr>
<tr><td>☐</td><td>"Only 3 spots left," every single week.</td></tr>
<tr><td>☐</td><td>The course mainly teaches you to sell the course.</td></tr>
<tr><td>☐</td><td>Income claims with no way to check them.</td></tr>
<tr><td>☐</td><td>Pressure to decide today, or on a call.</td></tr>
<tr><td>☐</td><td>"Passive income" with no mention of the work before the passive part.</td></tr>
<tr><td>☐</td><td>You can't find one buyer who isn't also selling it.</td></tr></table>
{do('Next time you\'re tempted to buy, run the list and ask for the numbers. Watch how quiet it gets.')}""", 'PART 5')

pg(f"""<div class="kick">Part 5 · Run it</div><h2>When it's not working.</h2>
<p>Most side hustles don't fail. They get quietly abandoned at week 3, when the numbers are still small. Small is normal. Use rules, not moods:</p>
<ul><li><b>Before 30 posts:</b> change nothing big. You don't have enough data, only feelings.</li>
<li><b>At 30 posts:</b> if no post did clearly better than the others (say 3× your usual views or shares), change the <b>angle</b>, not the whole lane.</li>
<li><b>At 60 posts:</b> if the lane still gets no traction, rerun the 3-people test (page 08) with a new problem.</li>
<li><b>Never</b> judge a week by its worst day.</li></ul>
<div class="card glow"><div class="lab">The point</div><p style="color:#fff">You aren't trying to win this week. You're trying to still be here in month six, when the people who quit at week three are gone.</p></div>""", 'PART 5')

# ---------- PART 6 ----------
plan = [
 ('Days 1–10 · Set up', [
  ('1', 'Pick your 20-minute slot. Calendar event: KRAK (page 04).'), ('2', 'Answer the 3 lane questions (page 07).'),
  ('3', 'Write your one-line lane (page 06).'), ('4', 'Create the Idea Bank. Add 10 ideas (page 09).'),
  ('5', 'Read the 6-part post. Write one, don\'t post it (page 10).'), ('6', 'Review: reread your lane. Sharpen it.'),
  ('7', 'Off.'), ('8', 'Write 3 hooks for one idea (page 11). Post your first one.'),
  ('9', 'Cut that idea into the other 4 formats (page 12).'), ('10', 'Post format 2. Reply to every comment.')]),
 ('Days 11–20 · Ship', [
  ('11', 'Pick your posting days and time (page 13).'), ('12', 'Write your top 3 DM answers (page 18).'),
  ('13', 'Saturday review: keep, kill, double (page 20).'), ('14', 'Off.'),
  ('15', 'New idea. Write the main post.'), ('16', 'Cut it into 5. Post.'),
  ('17', 'Write the 3-people-test message (page 08).'), ('18', 'Send it to 10 people in your lane.'),
  ('19', 'Post. Write the ladder: free, small, big (page 14).'), ('20', 'Saturday review. Count the yeses.')]),
 ('Days 21–30 · Offer', [
  ('21', 'Off.'), ('22', 'Pick the free thing\'s format and its one win (page 15).'),
  ('23', 'Build the free thing, slot 1.'), ('24', 'Build the free thing, slot 2.'),
  ('25', 'Set up your store. Upload it. Test with a second email (page 17).'), ('26', 'Link in bio. Post: "free [thing], link in bio".'),
  ('27', 'Saturday review. Clicks and sign-ups now count.'), ('28', 'Off.'),
  ('29', 'If you got 3 yeses: outline the paid product.'), ('30', 'Look back at day 1. Then start the next 30.')]),
]
for i, (title, rows) in enumerate(plan):
    tb = ''.join(f'<tr><td style="width:130px;white-space:nowrap"><b>Day {d}</b></td><td>{t}</td></tr>' for d, t in rows)
    intro = '<p>Each day is one 20-minute slot. Missed a day? Do that day\'s task tomorrow. Don\'t do two.</p>' if i == 0 else ''
    pg(f"""<div class="kick">Part 6 · 30 days</div><h2>{title}</h2>{intro}<table>{tb}</table>""", 'PART 6')

# ---------- templates ----------
pg("""<div class="kick">Template · screenshot me</div><h2>Idea Bank</h2>
<table><tr><th style="width:190px">Tag</th><th>Idea (one line)</th></tr>""" + ''.join(f'<tr class="blank"><td><b>{t}</b></td><td></td></tr>' for t in ['PAIN', 'PAIN', 'MYTH', 'MYTH', 'HOW', 'HOW', 'NUMBERS', 'NUMBERS', 'STORY', 'STORY']) + "</table>", 'TEMPLATES')

pg("""<div class="kick">Template · screenshot me</div><h2>Results tracker</h2>
<table><tr><th>Week</th><th>Posts</th><th>Shares /1k</th><th>Follows</th><th>Clicks</th><th>Sign-ups / sales</th></tr>""" + ''.join(f'<tr class="blank"><td><b>{w}</b></td><td></td><td></td><td></td><td></td><td></td></tr>' for w in range(1, 9)) + """</table>
<p class="muted">Shares per 1,000 views = shares ÷ views × 1,000. Example: 12 shares on 2,000 views = 6 per 1,000.</p>""", 'TEMPLATES')

pg("""<div class="kick">Template · screenshot me</div><h2>One post, 6 parts</h2>""" + ''.join(f'<div class="card" style="margin-top:16px;padding:18px 30px"><div class="lab">{k}</div><p class="muted" style="font-size:26px">{v}</p><div style="height:30px"></div></div>' for k, v in [('1 · Hook', 'The line that stops the scroll'), ('2 · Tension', 'The problem they feel'), ('3 · Data', 'A real number'), ('4 · Shift', 'What to believe instead'), ('5 · Do this', 'One action, today'), ('6 · CTA', 'One ask')]), 'TEMPLATES')

# ---------- close ----------
pg(f"""<div style="margin-top:90px" class="kick">That's the system</div><h1 style="font-size:120px">Stay<br>cracked.</h1>
<p style="max-width:620px">You don't need permission, a free weekend or a mentor with a car in the thumbnail. You need 20 minutes and the next page.</p>
<div class="card glow" style="max-width:640px"><div class="lab">Your bonus</div><p style="color:#fff">The Krak Prompt Pack is in the same download: 25 copy-paste AI prompts that do the first draft of almost every page in this guide.</p></div>
<p class="muted" style="max-width:640px;font-size:24px">Not financial advice. No income is promised or implied. Results depend on your work, your market and time.</p>
<div class="art" style="right:40px;bottom:90px">{fig_walk(300, 430)}</div>""")

open('krak-system.html', 'w').write(doc('The Krak System by Makonkrak', P))
print('pages', len(P))
