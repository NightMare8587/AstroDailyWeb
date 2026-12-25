"""Look of the site: CSS and the artwork drawn in code (zodiac wheel, constellations, stars, icons)."""
import math
import random
from urllib.parse import quote

GLYPHS = "♈♉♊♋♌♍♎♏♐♑♒♓"
VS = "︎"  # ask for the text (not emoji) form of each glyph


def stars_tile(seed, n, size=700, big=1.7):
    rnd = random.Random(seed)
    dots = "".join(
        f"<circle cx='{rnd.uniform(0, size):.0f}' cy='{rnd.uniform(0, size):.0f}' r='{rnd.uniform(.35, big):.2f}' fill='white' opacity='{rnd.uniform(.25, .95):.2f}'/>"
        for _ in range(n))
    svg = f"<svg xmlns='http://www.w3.org/2000/svg' width='{size}' height='{size}'>{dots}</svg>"
    return "url(\"data:image/svg+xml," + quote(svg, safe="/:=' ") .replace(" ", "%20") + "\")"


def wheel_svg(cls="wheel"):
    cx = cy = 300
    out = [f'<svg class="{cls}" viewBox="0 0 600 600" aria-hidden="true" focusable="false">',
           '<g fill="none" stroke="rgba(160,195,255,.8)" stroke-width="1.5">',
           '<circle cx="300" cy="300" r="292"/><circle cx="300" cy="300" r="284" stroke-dasharray="2 7"/>',
           '<circle cx="300" cy="300" r="252"/><circle cx="300" cy="300" r="186"/><circle cx="300" cy="300" r="124" stroke="rgba(150,185,255,.35)"/>']
    for k in range(12):
        a = math.radians(k * 30)
        out.append(f'<line x1="{cx + 186 * math.sin(a):.1f}" y1="{cy - 186 * math.cos(a):.1f}" x2="{cx + 252 * math.sin(a):.1f}" y2="{cy - 252 * math.cos(a):.1f}"/>')
        out.append(f'<line x1="{cx + 124 * math.sin(a):.1f}" y1="{cy - 124 * math.cos(a):.1f}" x2="{cx + 186 * math.sin(a):.1f}" y2="{cy - 186 * math.cos(a):.1f}" stroke="rgba(150,185,255,.25)"/>')
    for k in range(72):  # fine ticks on the outer ring
        a = math.radians(k * 5)
        r1, r2 = 252, 252 + (9 if k % 6 == 0 else 5)
        out.append(f'<line x1="{cx + r1 * math.sin(a):.1f}" y1="{cy - r1 * math.cos(a):.1f}" x2="{cx + r2 * math.sin(a):.1f}" y2="{cy - r2 * math.cos(a):.1f}" stroke="rgba(150,185,255,.4)"/>')
    out.append("</g>")
    out.append('<g fill="rgba(170,200,255,.9)" font-size="30" text-anchor="middle" dominant-baseline="central" font-family="\'Noto Sans Symbols\',\'Apple Symbols\',\'Segoe UI Symbol\',\'DejaVu Sans\',sans-serif">')
    for k, g in enumerate(GLYPHS):
        a = math.radians(k * 30 + 15)
        out.append(f'<text x="{cx + 219 * math.sin(a):.1f}" y="{cy - 219 * math.cos(a):.1f}">{g}{VS}</text>')
    out.append("</g>")
    out.append('<g stroke="rgba(120,160,255,.9)" stroke-width="2" fill="none"><circle cx="300" cy="300" r="30" fill="rgba(90,130,255,.35)"/>')
    for k in range(16):
        a = math.radians(k * 22.5)
        r1, r2 = 40, 62 if k % 2 == 0 else 52
        out.append(f'<line x1="{cx + r1 * math.sin(a):.1f}" y1="{cy - r1 * math.cos(a):.1f}" x2="{cx + r2 * math.sin(a):.1f}" y2="{cy - r2 * math.cos(a):.1f}"/>')
    out.append("</g></svg>")
    return "".join(out)


CONSTELLATIONS = [
    ([(8, 70), (24, 52), (38, 58), (52, 36), (70, 44), (88, 18)], [(0, 1), (1, 2), (2, 3), (3, 4), (4, 5)]),
    ([(10, 20), (30, 12), (46, 30), (30, 48), (10, 40)], [(0, 1), (1, 2), (2, 3), (3, 4), (4, 0), (1, 3)]),
    ([(6, 50), (28, 30), (50, 44), (72, 20), (92, 38), (60, 74)], [(0, 1), (1, 2), (2, 3), (3, 4), (2, 5)]),
]


def constellation(i, cls=""):
    pts, edges = CONSTELLATIONS[i % len(CONSTELLATIONS)]
    lines = "".join(f'<line x1="{pts[a][0]}" y1="{pts[a][1]}" x2="{pts[b][0]}" y2="{pts[b][1]}"/>' for a, b in edges)
    dots = "".join(f'<circle cx="{x}" cy="{y}" r="{1.7 if k % 2 else 1.2}"/>' for k, (x, y) in enumerate(pts))
    return f'<svg class="const {cls}" viewBox="0 0 100 90" aria-hidden="true" focusable="false"><g stroke="rgba(255,255,255,.55)" stroke-width=".5" fill="none">{lines}</g><g fill="#fff">{dots}</g></svg>'


ICONS = {
 "today": '<path d="M12 3v2M12 19v2M4.2 4.2l1.4 1.4M18.4 18.4l1.4 1.4M3 12h2M19 12h2M4.2 19.8l1.4-1.4M18.4 5.6l1.4-1.4"/><circle cx="12" cy="12" r="4"/>',
 "planet": '<circle cx="12" cy="12" r="5"/><ellipse cx="12" cy="12" rx="10" ry="3.4" transform="rotate(-20 12 12)"/>',
 "chart": '<circle cx="12" cy="12" r="9"/><path d="M12 3v18M3 12h18M5.6 5.6l12.8 12.8M18.4 5.6L5.6 18.4"/>',
 "calendar": '<rect x="3.5" y="5" width="17" height="15" rx="3"/><path d="M8 3v4M16 3v4M3.5 10h17"/><circle cx="12" cy="15" r="1.4"/>',
 "chat": '<path d="M5 5h14a2 2 0 0 1 2 2v8a2 2 0 0 1-2 2h-6l-5 4v-4H5a2 2 0 0 1-2-2V7a2 2 0 0 1 2-2z"/><path d="M8 10h8M8 13h5"/>',
 "sound": '<path d="M4 15v-3a8 8 0 0 1 16 0v3"/><rect x="3" y="14" width="4.5" height="6" rx="2"/><rect x="16.5" y="14" width="4.5" height="6" rx="2"/>',
 "heart": '<path d="M12 20s-7-4.4-7-10a4 4 0 0 1 7-2.4A4 4 0 0 1 19 10c0 5.6-7 10-7 10z"/>',
 "menu": '<path d="M4 7h16M4 12h16M4 17h16"/>',
}


def icon(name, size=26):
    return f'<svg class="ico" width="{size}" height="{size}" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{ICONS[name]}</svg>'


ELEMENT_HUES = {"fire": ("#FF8A5B", "#C43CB8"), "earth": ("#3CC1A0", "#2F62B8"), "air": ("#62CCF5", "#6C5CE7"), "water": ("#5B8DFF", "#8B3FD0")}
PLANET_ORBS = {  # css background per planet
 "sun": "radial-gradient(circle at 35% 30%,#fff3b0,#ffb43a 55%,#e0641e)",
 "moon": "radial-gradient(circle at 35% 30%,#ffffff,#c9d1e8 55%,#7f8bb0)",
 "mars": "radial-gradient(circle at 35% 30%,#ff9a7a,#d2442c 55%,#6e1a12)",
 "mercury": "radial-gradient(circle at 35% 30%,#e8f4e8,#8fb7a3 55%,#44665a)",
 "jupiter": "repeating-linear-gradient(8deg,#f1c595 0 9px,#d99a66 9px 17px,#f6dcc0 17px 24px)",
 "venus": "radial-gradient(circle at 35% 30%,#fff0f6,#f4a6c8 55%,#b34d86)",
 "saturn": "radial-gradient(circle at 35% 30%,#ffe9a8,#d9b266 55%,#7e5f2a)",
 "rahu": "radial-gradient(circle at 35% 30%,#7d7d9c,#3c3a63 55%,#14122b)",
 "ketu": "radial-gradient(circle at 35% 30%,#a78a7b,#5c4338 55%,#1d1410)",
}

STARS_A = stars_tile(7, 70)
STARS_B = stars_tile(21, 40, size=520, big=1.1)

CSS = """
@font-face{font-family:'Cormorant Garamond';font-style:normal;font-weight:500 700;font-display:swap;src:url(fonts/CormorantGaramond-600-latin.woff2) format('woff2')}
@font-face{font-family:'Tiro Devanagari Hindi';font-style:normal;font-weight:400;font-display:swap;src:url(fonts/TiroDevanagariHindi-400-devanagari.woff2) format('woff2');unicode-range:U+0900-097F,U+1CD0-1CF9,U+200C-200D,U+20A8,U+20B9,U+25CC,U+A830-A839,U+A8E0-A8FF}
:root{color-scheme:dark;--bg:#07031a;--ink:#F6F3FF;--muted:#B3AEDB;--line:rgba(255,255,255,.12);--violet:#8B5CF6;--pink:#F0328C;--blue:#4C8DFF;--gold:#F6C873;
--serif:'Cormorant Garamond','Tiro Devanagari Hindi',Georgia,'Times New Roman',serif}
*{box-sizing:border-box}html{scroll-behavior:smooth;-webkit-text-size-adjust:100%}html,body{overflow-x:hidden}
body{margin:0;background:var(--bg);color:var(--ink);font:16px/1.65 system-ui,-apple-system,"Segoe UI",Roboto,"Noto Sans","Noto Sans Devanagari",sans-serif;position:relative}
body::before{content:"";position:fixed;inset:0;z-index:-2;background:
 radial-gradient(900px 600px at 78% -120px,rgba(122,60,255,.55),transparent 70%),
 radial-gradient(700px 520px at -10% 25%,rgba(40,100,255,.28),transparent 70%),
 radial-gradient(800px 600px at 50% 110%,rgba(210,60,200,.25),transparent 70%),
 linear-gradient(180deg,#10042a 0%,#0a0420 45%,#070319 100%)}
body::after{content:"";position:fixed;inset:0;z-index:-1;pointer-events:none;background-image:__STARS_A__,__STARS_B__;background-size:700px 700px,520px 520px;background-position:0 0,230px 140px;opacity:.9}
img,svg{max-width:100%}a{color:#9CC0FF}a:hover{color:#fff}
.wrap{max-width:1140px;margin:0 auto;padding:0 22px}
h1,h2,h3,.serif{font-family:var(--serif);font-weight:700;letter-spacing:.005em}
:lang(hi) h1,:lang(hi) h2,:lang(hi) h3{font-weight:400}
/* header */
header.top{position:sticky;top:0;z-index:20;backdrop-filter:blur(14px);-webkit-backdrop-filter:blur(14px);background:rgba(10,4,32,.55);border-bottom:1px solid var(--line)}
header.top .in{display:flex;align-items:center;justify-content:space-between;gap:14px;height:66px}
.brand{display:flex;align-items:center;gap:10px;color:var(--ink);text-decoration:none;font-family:var(--serif);font-weight:700;font-size:26px;letter-spacing:.01em}
.brand img{width:34px;height:34px;border-radius:10px}
nav.menu{display:flex;align-items:center;gap:6px 26px;font-size:15px}
nav.menu a{color:#CFCBF0;text-decoration:none;padding:6px 0;border-bottom:2px solid transparent}
nav.menu a:hover{color:#fff}nav.menu a[aria-current]{color:#fff;border-bottom-color:var(--violet)}
nav.menu a.lang{border:1px solid var(--line);border-radius:99px;padding:5px 14px;font-size:14px}
.burger{display:none;cursor:pointer;color:var(--ink);padding:8px;margin-right:-8px}
#nav-toggle{position:absolute;opacity:0;pointer-events:none}
/* buttons */
.btn{display:inline-flex;align-items:center;gap:10px;padding:14px 26px;border-radius:99px;font-weight:700;text-decoration:none;color:#fff;border:1px solid transparent;font-size:16px}
.btn.primary{background:linear-gradient(90deg,#6B4DF5,#E04BC5);box-shadow:0 10px 36px rgba(160,70,230,.45)}
.btn.primary:hover{box-shadow:0 12px 44px rgba(190,80,240,.65)}
.btn.ghost{border-color:rgba(255,255,255,.28);background:rgba(255,255,255,.05)}.btn.ghost:hover{background:rgba(255,255,255,.12)}
.btn small{display:block;font-weight:500;opacity:.8;font-size:12px;line-height:1.1}
.cta-row{display:flex;flex-wrap:wrap;gap:14px;margin-top:28px}
/* hero */
.hero{position:relative;display:grid;grid-template-columns:1fr 1fr;gap:20px;align-items:center;min-height:640px;padding-top:34px;padding-bottom:20px}
.eyebrow{letter-spacing:.28em;text-transform:uppercase;font-size:12.5px;color:#C9B8FF;margin:0 0 18px}
.hero h1{font-size:clamp(44px,6.6vw,84px);line-height:1.02;margin:0 0 20px}
.hero h1 .glow{background:linear-gradient(90deg,#69D6FF,#9B7BFF 50%,#FF5FB4);-webkit-background-clip:text;background-clip:text;color:transparent}
.hero .lead{font-size:18px;color:#DAD6F5;max-width:31em;margin:0}
.chips{display:flex;flex-wrap:wrap;gap:8px 10px;margin-top:22px}.chip{font-size:13px;color:#D9D2FF;border:1px solid var(--line);background:rgba(255,255,255,.05);border-radius:99px;padding:5px 13px}
.art{position:relative;height:620px}
.art .wheelbox{position:absolute;left:50%;top:50%;width:min(700px,128%);aspect-ratio:1;transform:translate(-50%,-50%)}
.art .wheel{width:100%;height:100%;opacity:1;animation:spin 240s linear infinite;transform-origin:50% 50%;filter:drop-shadow(0 0 8px rgba(110,150,255,.7))}
@keyframes spin{to{transform:rotate(360deg)}}
.art .const{position:absolute;width:150px;opacity:.85}.art .c1{left:-30px;top:10px}.art .c2{right:6px;bottom:10px;width:170px}.art .c3{left:20px;bottom:40px;width:130px}
.orb{position:absolute;border-radius:50%;box-shadow:inset -10px -12px 26px rgba(0,0,0,.45),0 0 40px rgba(130,110,255,.35)}
.orb.b1{width:120px;height:120px;left:-36px;top:-24px;background:radial-gradient(circle at 32% 28%,#8fe0ff,#2f63e6 52%,#0a1a64)}
.orb.b2{width:66px;height:66px;right:10px;top:30px;background:radial-gradient(circle at 32% 28%,#ffb89a,#e0583c 55%,#5a1410)}
.orb.b3{width:54px;height:54px;left:46%;top:-6px;background:radial-gradient(circle at 32% 28%,#b9a4ff,#6b49d6 55%,#271052)}
.phone{position:absolute;border-radius:30px;overflow:hidden;border:5px solid #15112f;outline:1px solid rgba(255,255,255,.22);box-shadow:0 30px 80px rgba(100,60,230,.5),0 0 0 1px rgba(255,255,255,.08);background:#000}
.phone img{display:block;width:100%;height:auto}
.phone.p1{width:236px;left:6%;top:70px;transform:rotate(-5deg);z-index:2}.phone.p2{width:236px;right:3%;top:20px;transform:rotate(5deg);z-index:1}
.cloud{position:absolute;border-radius:50%;background:radial-gradient(closest-side,rgba(255,255,255,.92),rgba(190,170,255,.55) 62%,transparent);filter:blur(7px);z-index:3}
.cloud.k1{width:260px;height:110px;left:0;bottom:30px}.cloud.k2{width:300px;height:120px;right:-20px;bottom:-4px}.cloud.k3{width:200px;height:90px;left:34%;bottom:-18px}
/* sections */
section{padding:58px 0;position:relative}
.sec-head{text-align:center;margin:0 auto 34px;max-width:40em}
.sec-head h2{font-size:clamp(34px,4.6vw,52px);margin:0 0 10px;line-height:1.1}.sec-head p{color:var(--muted);margin:0;font-size:17px}
.band{background:linear-gradient(180deg,rgba(7,3,26,0),rgba(140,110,230,.55) 30%,rgba(86,70,200,.55) 62%,rgba(7,3,26,0));padding:70px 0}
.signs{display:grid;grid-template-columns:repeat(4,1fr);gap:22px}
.sign{position:relative;display:flex;flex-direction:column;align-items:center;text-align:center;padding:22px 16px 20px;border-radius:30px;text-decoration:none;color:#fff;overflow:hidden;
background:linear-gradient(170deg,var(--c1),var(--c2));box-shadow:0 18px 44px rgba(20,10,80,.45);border:1px solid rgba(255,255,255,.18);transition:transform .25s}
.sign:hover{transform:translateY(-6px)}
.sign .const{position:absolute;inset:auto -10px -6px auto;width:150px;opacity:.35}
.sign .nm{font-family:var(--serif);font-size:30px;line-height:1.1;margin:0}
.sign .glyph{display:grid;place-items:center;width:104px;height:104px;margin:14px 0;border-radius:50%;font-size:56px;border:1px solid rgba(255,255,255,.5);background:radial-gradient(circle at 35% 30%,rgba(255,255,255,.28),rgba(255,255,255,.05));font-family:'Noto Sans Symbols','Apple Symbols','Segoe UI Symbol','DejaVu Sans',sans-serif;line-height:1}
.sign .meta{font-size:14px;position:relative;text-shadow:0 1px 8px rgba(10,0,50,.55);font-weight:600}.sign .more{margin-top:10px;font-size:14px;font-weight:700;position:relative;text-shadow:0 1px 8px rgba(10,0,50,.55)}.sign .nm{text-shadow:0 1px 10px rgba(10,0,50,.35)}
.feats{display:grid;grid-template-columns:repeat(3,1fr);gap:20px}
.fcard{padding:26px;border-radius:26px;background:linear-gradient(160deg,rgba(255,255,255,.09),rgba(255,255,255,.03));border:1px solid var(--line);backdrop-filter:blur(8px)}
.fcard .ibox{display:grid;place-items:center;width:52px;height:52px;border-radius:16px;margin-bottom:14px;color:#fff;background:linear-gradient(135deg,#6B4DF5,#E04BC5);box-shadow:0 8px 24px rgba(150,70,230,.4)}
.fcard h3{font-size:25px;margin:0 0 6px}.fcard p{margin:0;color:#D2CEF0;font-size:15.5px}
.orbs{display:grid;grid-template-columns:repeat(9,1fr);gap:14px}
.po{display:flex;flex-direction:column;align-items:center;gap:10px;text-decoration:none;color:var(--ink);font-family:var(--serif);font-size:22px}
.po .o{width:min(84px,100%);aspect-ratio:1;border-radius:50%;box-shadow:inset -8px -10px 18px rgba(0,0,0,.45),0 0 30px rgba(130,110,255,.35);position:relative;transition:transform .25s}
.po:hover .o{transform:scale(1.08)}
.po .o.ring::after{content:"";position:absolute;left:-26%;right:-26%;top:42%;height:16%;border-radius:50%;border:3px solid rgba(240,214,150,.85);transform:rotate(-16deg)}
.tiles{display:grid;grid-template-columns:repeat(auto-fill,minmax(230px,1fr));gap:16px}
.tile{display:block;border-radius:22px;padding:20px 22px;text-decoration:none;color:var(--ink);background:linear-gradient(160deg,rgba(255,255,255,.09),rgba(255,255,255,.03));border:1px solid var(--line);transition:transform .2s,border-color .2s}
.tile:hover{transform:translateY(-3px);border-color:var(--violet)}.tile b{display:block;font-family:var(--serif);font-size:23px;line-height:1.2;margin-bottom:4px}.tile span{color:var(--muted);font-size:14px}
.panel{border-radius:30px;padding:38px;text-align:center;background:linear-gradient(135deg,rgba(107,77,245,.5),rgba(224,75,197,.4));border:1px solid rgba(255,255,255,.2);box-shadow:0 20px 60px rgba(110,60,220,.35)}
.panel h2{font-size:clamp(32px,4.4vw,48px);margin:0 0 12px}.panel p{max-width:42em;margin:0 auto 12px;color:#EEE9FF}
.note{background:rgba(255,255,255,.07);border:1px solid var(--line);border-radius:16px;padding:14px 18px;color:#D6CBFF;font-size:14.5px;margin:18px auto 0;max-width:46em}
/* inner pages */
.pagehero{position:relative;padding-top:34px;padding-bottom:16px;display:grid;grid-template-columns:1fr auto;gap:24px;align-items:center}
.pagehero h1{font-size:clamp(36px,5.2vw,62px);line-height:1.06;margin:0 0 8px}.pagehero .sub{color:var(--muted);font-size:17.5px;margin:0;max-width:36em}
.pagehero .badge{width:150px;height:150px;border-radius:50%;display:grid;place-items:center;position:relative}
.pagehero .badge.glyph{font-size:76px;border:1px solid rgba(255,255,255,.4);background:radial-gradient(circle at 35% 30%,rgba(255,255,255,.3),rgba(255,255,255,.04));box-shadow:0 0 60px rgba(150,110,255,.5);font-family:'Noto Sans Symbols','Apple Symbols','Segoe UI Symbol','DejaVu Sans',sans-serif}
.pagehero .badge.pl{box-shadow:inset -14px -16px 34px rgba(0,0,0,.5),0 0 60px rgba(150,110,255,.45)}
.pagehero .badge.ring::after{content:"";position:absolute;left:-28%;right:-28%;top:42%;height:16%;border-radius:50%;border:4px solid rgba(240,214,150,.85);transform:rotate(-16deg)}
.crumbs{font-size:13.5px;color:var(--muted);padding-top:16px}.crumbs a{color:var(--muted)}
main.doc{max-width:944px;margin:10px auto 0;padding:0 22px 20px}.pagehero{max-width:944px}
.card-body{background:linear-gradient(160deg,rgba(255,255,255,.07),rgba(255,255,255,.025));border:1px solid var(--line);border-radius:28px;padding:34px 36px;margin-top:10px}
.card-body h1{font-size:clamp(32px,4.4vw,46px);margin:0 0 8px;line-height:1.08}.card-body h2{font-size:30px;margin:34px 0 8px}.card-body h3{font-size:22px}
.card-body p,.card-body li{color:#DDD9F4}.card-body ul,.card-body ol{padding-left:22px}.card-body li{margin:5px 0}
.card-body .lead{font-size:18px;color:#ECE8FF}
.meta{color:var(--muted);font-size:13.5px;margin:0 0 8px}.draft{margin:14px 0 0;padding:10px 14px;border-radius:12px;background:rgba(255,255,255,.07);color:#D6CBFF;font-size:13.5px}
.facts{display:grid;grid-template-columns:max-content 1fr;gap:10px 26px;background:rgba(255,255,255,.05);border:1px solid var(--line);border-radius:20px;padding:20px 24px;margin:18px 0}
.facts dt{color:var(--muted);font-size:14px}.facts dd{margin:0}
table.t{width:100%;border-collapse:collapse;margin:14px 0;font-size:15px}table.t th,table.t td{text-align:left;padding:9px 10px;border-bottom:1px solid var(--line);vertical-align:top}table.t th{color:var(--muted);font-weight:600;font-size:13.5px}
.faq h3{margin:22px 0 4px}.faq p{margin:0}
.related{display:flex;flex-wrap:wrap;gap:8px 10px;margin-top:10px}.related a{border:1px solid var(--line);border-radius:99px;padding:5px 14px;text-decoration:none;font-size:14.5px;background:rgba(255,255,255,.05)}.related a:hover{background:rgba(255,255,255,.14)}
/* footer */
footer{margin-top:60px;border-top:1px solid var(--line);padding:38px 0 50px;color:var(--muted);font-size:14.5px;background:linear-gradient(180deg,transparent,rgba(5,2,18,.7))}
.fcols{display:grid;grid-template-columns:repeat(4,1fr);gap:22px;margin-bottom:22px}.fcols b{display:block;color:var(--ink);margin-bottom:8px;font-family:var(--serif);font-size:20px}.fcols a{display:block;margin:4px 0;color:var(--muted);text-decoration:none}.fcols a:hover{color:#fff}
footer .mail a{color:#C9B8FF}
@media(max-width:980px){.hero{grid-template-columns:1fr;min-height:0;padding-top:20px}.art{height:520px;margin-top:10px}.signs{grid-template-columns:repeat(3,1fr)}.feats{grid-template-columns:1fr 1fr}.orbs{grid-template-columns:repeat(5,1fr);row-gap:20px}}
@media(max-width:760px){
 .burger{display:block}
 nav.menu{position:absolute;left:0;right:0;top:66px;flex-direction:column;align-items:stretch;gap:0;background:rgba(10,4,32,.97);border-bottom:1px solid var(--line);padding:6px 22px 14px;display:none}
 nav.menu a{padding:13px 0;border-bottom:1px solid var(--line)}nav.menu a.lang{border:1px solid var(--line);margin-top:12px;text-align:center}
 #nav-toggle:checked~nav.menu{display:flex}
 .signs{display:flex;overflow-x:auto;scroll-snap-type:x mandatory;gap:16px;margin:0 -22px;padding:6px 22px 20px;-webkit-overflow-scrolling:touch}.sign{flex:0 0 220px;scroll-snap-align:center}
 .feats{grid-template-columns:1fr}.orbs{grid-template-columns:repeat(3,1fr)}
 .pagehero{grid-template-columns:1fr}.pagehero .badge{width:110px;height:110px;order:-1;margin-left:34px}.pagehero .badge.glyph{font-size:54px}
 .card-body{padding:24px 20px;border-radius:24px}.panel{padding:28px 20px}.fcols{grid-template-columns:1fr 1fr}
 section{padding:42px 0}.facts{grid-template-columns:1fr;gap:2px}.facts dt{margin-top:10px}
}
@media(max-width:560px){
 .hero h1{font-size:46px}.art{height:440px}.art .wheelbox{width:150%}
 .phone{border-width:4px;border-radius:24px}.phone.p1{width:168px;left:2%;top:60px}.phone.p2{width:168px;right:2%;top:14px}
 .cloud.k1{width:180px;height:80px}.cloud.k2{width:210px;height:90px}.cloud.k3{display:none}.orb.b1{width:84px;height:84px;left:-24px}.art .c2,.art .c3{display:none}
 .btn{width:100%;justify-content:center}.cta-row{flex-direction:column}.brand{font-size:23px}
}
@media(prefers-reduced-motion:reduce){.art .wheel{animation:none}html{scroll-behavior:auto}.sign,.tile,.po .o{transition:none}}
""".replace("__STARS_A__", STARS_A).replace("__STARS_B__", STARS_B)
