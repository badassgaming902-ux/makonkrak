"""Shared page shell, styles and glowing-figure art for the Makonkrak PDFs (greyscale, like the reels)."""
import html

CSS = """
@font-face{font-family:IT;src:url(inter-tight-latin-800-normal.woff2);font-weight:800}
@font-face{font-family:IN;src:url(inter-600-normal.woff2);font-weight:600}
@font-face{font-family:IN;src:url(inter-700-normal.woff2);font-weight:700}
@page{size:1080px 1350px;margin:0}
*{box-sizing:border-box}
html,body{margin:0;background:#050505;color:#f2f2f2;font-family:IN;font-weight:600;-webkit-print-color-adjust:exact;print-color-adjust:exact}
.pg{width:1080px;height:1350px;position:relative;overflow:hidden;page-break-after:always;padding:110px 96px 120px;
  background:radial-gradient(ellipse 70% 55% at 50% 78%,rgba(255,255,255,.07),transparent 70%),#050505}
.pg:last-child{page-break-after:auto}
.top{position:absolute;left:96px;right:96px;top:56px;display:flex;justify-content:space-between;font-weight:700;font-size:20px;letter-spacing:.24em;color:#7d7d7d}
.foot{position:absolute;left:96px;right:96px;bottom:52px;display:flex;justify-content:space-between;font-weight:700;font-size:20px;letter-spacing:.2em;color:#6a6a6a}
.kick{font-weight:700;font-size:24px;letter-spacing:.26em;color:#9a9a9a;text-transform:uppercase}
h1{font-family:IT;font-weight:800;font-size:96px;line-height:.98;letter-spacing:-.035em;margin:22px 0 0;text-shadow:0 0 28px rgba(255,255,255,.25)}
h2{font-family:IT;font-weight:800;font-size:64px;line-height:1.02;letter-spacing:-.03em;margin:18px 0 0}
h3{font-family:IT;font-weight:800;font-size:36px;letter-spacing:-.01em;margin:0}
p,li{font-size:31px;line-height:1.45;color:#c9c9c9}
p{margin:24px 0 0}
b,strong{color:#fff;font-weight:700}
ul,ol{margin:22px 0 0;padding-left:40px}
li{margin:10px 0}
.big{font-family:IT;font-weight:800;font-size:44px;line-height:1.15;color:#fff;margin-top:34px}
.card{border:2px solid #3a3a3a;background:#111;border-radius:18px;padding:30px 34px;margin-top:30px}
.card.glow{border-color:#e9e9e9;box-shadow:0 0 34px rgba(255,255,255,.18)}
.card .lab{font-weight:700;font-size:20px;letter-spacing:.24em;color:#8a8a8a;text-transform:uppercase;margin-bottom:12px}
.card p{margin:0;font-size:29px}
.prompt{background:#f1f1f1;color:#111;border-radius:16px;padding:28px 32px;margin-top:22px;box-shadow:0 0 30px rgba(255,255,255,.22)}
.prompt .lab{font-weight:700;font-size:18px;letter-spacing:.24em;color:#6a6a6a;margin-bottom:10px}
.prompt .tx{font-size:29px;line-height:1.42;color:#111;white-space:pre-wrap}
.do{border-left:6px solid #fff;padding:6px 0 6px 28px;margin-top:36px}
.do .lab{font-weight:700;font-size:22px;letter-spacing:.24em;color:#fff}
.do p{margin-top:8px;color:#e6e6e6}
.row{display:flex;gap:22px}
.row>*{flex:1}
.num{font-family:IT;font-weight:800;font-size:150px;line-height:.9;letter-spacing:-.04em;text-shadow:0 0 40px rgba(255,255,255,.35)}
table{width:100%;border-collapse:collapse;margin-top:28px}
td,th{border:2px solid #333;padding:16px 18px;font-size:26px;color:#d6d6d6;text-align:left;vertical-align:top}
th{color:#fff;font-weight:700;background:#151515}
.blank td{height:74px}
.steps{counter-reset:s;list-style:none;padding:0}
.steps li{counter-increment:s;position:relative;padding-left:78px;margin:22px 0}
.steps li:before{content:counter(s,decimal-leading-zero);position:absolute;left:0;top:-4px;font-family:IT;font-weight:800;font-size:40px;color:#fff}
.art{position:absolute}
.muted{color:#8a8a8a}
"""

GLOW = """<defs><filter id="glow" x="-60%" y="-60%" width="220%" height="220%"><feGaussianBlur stdDeviation="8" result="b"/>
<feMerge><feMergeNode in="b"/><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter></defs>"""
ST = 'stroke="#fff" stroke-width="12" stroke-linecap="round" stroke-linejoin="round" fill="none" filter="url(#glow)"'


def fig_crack(w=520, h=620):
    """A figure prying open a glowing crack: the brand's core image."""
    return f"""<svg width="{w}" height="{h}" viewBox="0 0 520 620">{GLOW}
<path d="M300 20 L278 130 L318 210 L270 320 L312 420 L284 600" stroke="#fff" stroke-width="10" fill="none" filter="url(#glow)" stroke-linejoin="round"/>
<g {ST}><circle cx="160" cy="250" r="44"/><line x1="160" y1="294" x2="160" y2="430"/>
<line x1="160" y1="320" x2="262" y2="300"/><line x1="160" y1="330" x2="255" y2="360"/>
<line x1="160" y1="430" x2="118" y2="590"/><line x1="160" y1="430" x2="206" y2="590"/></g></svg>"""


def fig_desk(w=520, h=420):
    """Figure at a laptop: the side-hustle-after-work image."""
    return f"""<svg width="{w}" height="{h}" viewBox="0 0 520 420">{GLOW}
<g stroke="#4a4a4a" stroke-width="10" stroke-linecap="round" fill="none"><line x1="250" y1="250" x2="470" y2="250"/><line x1="440" y1="250" x2="440" y2="400"/>
<line x1="70" y1="300" x2="190" y2="300"/><line x1="90" y1="300" x2="90" y2="400"/><line x1="175" y1="300" x2="175" y2="400"/>
<path d="M330 248 L360 170 M330 248 L400 248"/></g>
<g {ST}><circle cx="150" cy="120" r="40"/><line x1="150" y1="160" x2="140" y2="290"/>
<line x1="146" y1="200" x2="300" y2="232"/><line x1="140" y1="290" x2="250" y2="292"/><line x1="250" y1="292" x2="242" y2="396"/></g></svg>"""


def fig_walk(w=360, h=520):
    return f"""<svg width="{w}" height="{h}" viewBox="0 0 360 520">{GLOW}
<g {ST}><circle cx="180" cy="80" r="44"/><line x1="180" y1="124" x2="178" y2="300"/>
<line x1="180" y1="170" x2="120" y2="260"/><line x1="180" y1="170" x2="246" y2="250"/>
<line x1="178" y1="300" x2="118" y2="480"/><line x1="178" y1="300" x2="250" y2="470"/></g></svg>"""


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
    return f'<div class="do"><div class="lab">DO THIS</div><p>{text}</p></div>'
