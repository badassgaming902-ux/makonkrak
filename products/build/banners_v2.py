"""Dark Whop assets: product banners 1920x1080, business banner 3000x1000, logo. Writes v2-*.html."""
from kit_dark import CSS, crack, FULL, RED
import base64
def img(p, t='png'): return f'data:image/{t};base64,' + base64.b64encode(open(p, 'rb').read()).decode()
BASE = CSS.replace('@page{size:1080px 1350px;margin:0}', '') + """
.b{position:relative;overflow:hidden;background:radial-gradient(ellipse 60% 70% at 65% 55%,#1c1c1d,#070707 75%);color:#ecebe8}
.cov{position:absolute;border-radius:4px;box-shadow:0 30px 80px rgba(0,0,0,.85),0 0 0 2px #2a2a2c}
.tag{display:inline-block;border:3px solid #e3142a;padding:10px 26px;font-family:Hand;font-size:34px;letter-spacing:.1em;color:#fff;transform:rotate(-1deg)}
"""
def page(w, h, body): return f'<!doctype html><html><head><meta charset="utf-8"><style>{BASE}</style></head><body><div class="b" style="width:{w}px;height:{h}px">{body}</div></body></html>'
PFP = img('pfp.png')
prot = page(1920, 1080, f"""{crack(1080, 1000)}<div style="position:absolute;left:120px;top:150px;width:900px">
<div class="kick" style="font-size:32px">Makonkrak</div>
<h1 style="font-size:150px;margin-top:26px">The crack<br><em>protocol.</em></h1>
<div class="big" style="font-size:52px;margin-top:36px">Build your own system<br>in the cracks of theirs.</div>
<div style="margin-top:52px"><span class="tag">$19 · 30 DAYS · + 25 AI PROMPTS</span></div></div>
<img class="cov" src="{img('shots2/crack-protocol-01.png')}" style="left:1130px;top:120px;width:520px;transform:rotate(-3deg)">
<img class="cov" src="{img('shots2/krak-prompts-dark-01.png')}" style="left:1500px;top:420px;width:330px;transform:rotate(5deg)">""")
free = page(1920, 1080, f"""{crack(1080, 1040)}<div style="position:absolute;left:120px;top:170px;width:900px">
<div class="kick" style="font-size:32px">Free · Makonkrak</div>
<h1 style="font-size:160px;margin-top:26px">The first<br><em>crack.</em></h1>
<div class="big" style="font-size:52px;margin-top:36px">Find the hours your<br>9-to-5 doesn't own.</div>
<div style="margin-top:52px"><span class="tag">FREE · 7 DAYS · 20 MIN A DAY</span></div></div>
<img class="cov" src="{img('shots2/first-crack-01.png')}" style="left:1200px;top:130px;width:580px;transform:rotate(3deg)">""")
biz = page(3000, 1000, f"""{crack(1000, 2200)}<div style="position:absolute;left:880px;right:120px;top:250px;text-align:center">
<h1 style="font-size:210px">MAKON<em>KRAK</em></h1>
<div class="big" style="font-size:54px;margin-top:30px;color:#c9c8c4">Your 9-to-5 is a system. Build your own in the cracks.</div></div>
<img src="{PFP}" style="position:absolute;left:110px;top:140px;width:720px;height:720px;-webkit-mask-image:radial-gradient(circle,#000 50%,transparent 70%)">""")
for name, html in [('v2-banner-crack-protocol', prot), ('v2-banner-first-crack', free), ('v2-banner-business', biz)]:
    open(name + '.html', 'w').write(html)
