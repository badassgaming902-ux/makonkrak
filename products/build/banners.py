"""Whop product banners (1920x1080) and business banner (3000x1000)."""
from kit import CSS, fig_crack, fig_desk
import base64
def img(p): return 'data:image/png;base64,' + base64.b64encode(open(p, 'rb').read()).decode()
BASE = CSS.replace('@page{size:1080px 1350px;margin:0}', '') + """
.b{position:relative;overflow:hidden;background:radial-gradient(ellipse 60% 70% at 70% 60%,rgba(255,255,255,.08),transparent 70%),#050505;color:#f2f2f2}
.cov{position:absolute;border-radius:14px;box-shadow:0 0 60px rgba(255,255,255,.18),0 30px 80px rgba(0,0,0,.8);border:2px solid #2a2a2a}
.tag{display:inline-block;border:2px solid #e9e9e9;border-radius:999px;padding:10px 26px;font-weight:700;font-size:28px;letter-spacing:.14em;box-shadow:0 0 30px rgba(255,255,255,.2)}
"""
def page(w, h, body): return f'<!doctype html><html><head><meta charset="utf-8"><style>{BASE}</style></head><body><div class="b" style="width:{w}px;height:{h}px">{body}</div></body></html>'

sysb = page(1920, 1080, f"""<div style="position:absolute;left:120px;top:150px;width:900px">
<div class="kick" style="font-size:30px">Makonkrak</div>
<h1 style="font-size:150px;margin-top:30px">The Krak<br>System.</h1>
<div class="big" style="font-size:54px;margin-top:40px">Build a side business in<br>20 minutes a day.</div>
<div style="margin-top:56px"><span class="tag">$12 · + 25 AI PROMPTS BONUS</span></div></div>
<img class="cov" src="{img('../Krak-System-cover-1080x1350.png')}" style="left:1080px;top:130px;width:520px;transform:rotate(-3deg)">
<img class="cov" src="{img('shots/krak-prompts-bonus-01.png')}" style="left:1470px;top:400px;width:340px;transform:rotate(5deg)">""")

stb = page(1920, 1080, f"""<div style="position:absolute;left:120px;top:170px;width:900px">
<div class="kick" style="font-size:30px">Free · Makonkrak</div>
<h1 style="font-size:160px;margin-top:30px">Krak<br>Starter.</h1>
<div class="big" style="font-size:54px;margin-top:40px">5 AI prompts to start a<br>side business in 20 min a day.</div>
<div style="margin-top:56px"><span class="tag">FREE PDF</span></div></div>
<img class="cov" src="{img('../Krak-Starter-cover-1080x1350.png')}" style="left:1200px;top:140px;width:580px;transform:rotate(3deg)">""")

biz = page(3000, 1000, f"""<div style="position:absolute;left:0;right:0;top:250px;text-align:center">
<h1 style="font-size:240px;letter-spacing:-.04em">MAKONKRAK</h1>
<div class="big" style="font-size:64px;margin-top:40px;color:#bdbdbd">Side business systems for people with a 9-to-5.<br>Stay cracked.</div></div>
<div style="position:absolute;left:120px;top:250px">{fig_crack(400, 477)}</div>
<div style="position:absolute;right:90px;top:500px">{fig_desk(460, 372)}</div>""")

logo = page(1024, 1024, f"""<div style="position:absolute;left:0;top:0;width:1024px;height:1024px;display:flex;align-items:center;justify-content:center">
<svg width="760" height="760" viewBox="0 0 520 620" style="overflow:visible">{fig_crack(520,620)[fig_crack(520,620).index('>')+1:-6]}</svg></div>""")

for name, html in [('banner-krak-system', sysb), ('banner-krak-starter', stb), ('banner-business', biz), ('logo', logo)]:
    open(name + '.html', 'w').write(html)
