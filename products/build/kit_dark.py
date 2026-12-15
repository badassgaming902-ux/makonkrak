"""Dark page shell for the new Makonkrak PDFs: charcoal paper, white handwriting, one red marker. Same API as kit.py."""
import html, base64

def _b64(p):
    return base64.b64encode(open(p, 'rb').read()).decode()

CSS = """
@font-face{font-family:IT;src:url(inter-tight-latin-800-normal.woff2);font-weight:800}
@font-face{font-family:IN;src:url(inter-600-normal.woff2);font-weight:600}
@font-face{font-family:IN;src:url(inter-700-normal.woff2);font-weight:700}
@font-face{font-family:Hand;src:url(arch.woff2)}
@font-face{font-family:Marker;src:url(marker.woff2)}
@page{size:1080px 1350px;margin:0}
*{box-sizing:border-box}
html,body{margin:0;background:#0b0b0c;color:#ecebe8;font-family:IN;font-weight:600;-webkit-print-color-adjust:exact;print-color-adjust:exact}
.pg{width:1080px;height:1350px;position:relative;overflow:hidden;page-break-after:always;padding:118px 96px 120px;
  background:radial-gradient(ellipse 75% 60% at 50% 45%,#1b1b1c,#080808 78%)}
.pg:before{content:"";position:absolute;inset:0;pointer-events:none;opacity:.5;
  background-image:url("data:image/svg+xml;utf8,<svg xmlns='http://www.w3.org/2000/svg' width='220' height='220'><filter id='n'><feTurbulence type='fractalNoise' baseFrequency='.9' numOctaves='2'/><feColorMatrix values='0 0 0 0 1  0 0 0 0 1  0 0 0 0 1  0 0 0 .07 0'/></filter><rect width='220' height='220' filter='url(%23n)'/></svg>")}
.pg:last-child{page-break-after:auto}
.top{position:absolute;left:96px;right:96px;top:56px;display:flex;justify-content:space-between;font-family:Hand;font-size:24px;letter-spacing:.2em;color:#77767a}
.foot{position:absolute;left:96px;right:96px;bottom:52px;display:flex;justify-content:space-between;font-family:Hand;font-size:22px;letter-spacing:.16em;color:#636266}
.kick{font-family:Hand;font-size:28px;letter-spacing:.16em;color:#9b9a9e;text-transform:uppercase}
h1{font-family:Hand;font-weight:400;font-size:104px;line-height:1;letter-spacing:-.01em;margin:22px 0 0;text-transform:uppercase}
h2{font-family:Hand;font-weight:400;font-size:62px;line-height:1.06;margin:16px 0 0;text-transform:uppercase}
h3{font-family:Hand;font-weight:400;font-size:38px;margin:0}
.r,h1 em,h2 em{font-family:Marker;font-style:normal;color:#e3142a;text-transform:none}
p,li{font-size:29px;line-height:1.44;color:#c6c5c2}
p{margin:24px 0 0}
b,strong{color:#fff;font-weight:700}
i{color:#e2e1dd}
ul,ol{margin:22px 0 0;padding-left:40px}
li{margin:10px 0}
.big{font-family:Hand;font-size:46px;line-height:1.18;color:#fff;margin-top:34px;text-transform:uppercase}
.card{border:2px solid #343336;background:rgba(18,18,19,.85);border-radius:6px;padding:28px 32px;margin-top:30px;transform:rotate(-.25deg)}
.card.glow{border-color:#e3142a;box-shadow:0 0 0 1px rgba(227,20,42,.35),0 0 40px rgba(227,20,42,.12)}
.card .lab{font-family:Hand;font-size:24px;letter-spacing:.16em;color:#8f8e92;text-transform:uppercase;margin-bottom:10px}
.card.glow .lab{color:#e3142a}
.card p{margin:0;font-size:29px}
.prompt{background:#e9e7e1;color:#111;border-radius:4px;padding:26px 30px;margin-top:22px;transform:rotate(.2deg)}
.prompt .lab{font-family:Hand;font-size:22px;letter-spacing:.14em;color:#8a1020;margin-bottom:10px}
.prompt .tx{font-size:28px;line-height:1.42;color:#111;white-space:pre-wrap}
.do{border-left:6px solid #e3142a;padding:6px 0 6px 28px;margin-top:36px}
.do .lab{font-family:Marker;font-size:30px;color:#e3142a}
.do p{margin-top:6px;color:#e6e5e1}
.row{display:flex;gap:22px}
.row>*{flex:1}
.num{font-family:Marker;font-size:150px;line-height:.95;color:#fff}
.num.r{color:#e3142a}
table{width:100%;border-collapse:collapse;margin-top:28px}
td,th{border:2px solid #2f2e31;padding:15px 18px;font-size:26px;color:#d2d1cd;text-align:left;vertical-align:top}
th{color:#fff;font-family:Hand;font-weight:400;font-size:26px;letter-spacing:.06em;background:#141415;text-transform:uppercase}
.blank td{height:74px}
.steps{counter-reset:s;list-style:none;padding:0}
.steps li{counter-increment:s;position:relative;padding-left:82px;margin:22px 0}
.steps li:before{content:counter(s,decimal-leading-zero);position:absolute;left:0;top:-6px;font-family:Marker;font-size:42px;color:#e3142a}
.art{position:absolute}
.art img{display:block;-webkit-mask-image:radial-gradient(ellipse 50% 50% at 50% 50%,#000 55%,transparent 100%);mask-image:radial-gradient(ellipse 50% 50% at 50% 50%,#000 55%,transparent 100%)}
.muted{color:#86858a}
.crackline{position:absolute;pointer-events:none}
"""

FULL = 'data:image/jpeg;base64,' + _b64('krak-full.jpg')
RED = 'data:image/jpeg;base64,' + _b64('krak-red.jpg')


def _img(src, w, h, crop='center'):
    return f'<img src="{src}" style="width:{w}px;height:{h}px;object-fit:cover;object-position:{crop}">'


def fig_crack(w=520, h=620):
    """THE KRAK, full figure."""
    return _img(FULL, w, h, '50% 40%')


def fig_red(w=520, h=620):
    """THE KRAK close-up, red eyes: used only next to the product."""
    return _img(RED, w, h, '50% 40%')


fig_desk = fig_crack
fig_walk = fig_crack


def crack(h=1350, x=0):
    """A red hairline crack running down a page."""
    import random
    random.seed(x + h)
    pts, y, px = [], 0, 40
    while y < h:
        pts.append(f'{px:.0f},{y:.0f}'); y += 30 + random.random() * 40; px = max(8, min(72, px + (random.random() - .5) * 36))
    return f'<svg class="crackline" style="left:{x}px;top:0" width="80" height="{h}"><polyline points="{" ".join(pts)}" fill="none" stroke="#e3142a" stroke-width="2.4" stroke-linejoin="round" opacity=".85"/></svg>'


def esc(s):
    return html.escape(s)


def page(body, top_l='MAKONKRAK', top_r='', foot_l='', foot_r='', cls=''):
    return f"""<section class="pg {cls}"><div class="top"><span>{top_l}</span><span>{top_r}</span></div>{body}
<div class="foot"><span>{foot_l}</span><span>{foot_r}</span></div></section>"""


def doc(title, pages):
    return f"""<!doctype html><html><head><meta charset="utf-8"><title>{esc(title)}</title><style>{CSS}</style></head><body>{''.join(pages)}</body></html>"""


def prompt(label, text):
    return f'<div class="prompt"><div class="lab">{esc(label)}</div><div class="tx">{esc(text)}</div></div>'


def do(text):
    return f'<div class="do"><div class="lab">Do this.</div><p>{text}</p></div>'
