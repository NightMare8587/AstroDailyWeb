"""Look of the site: CSS and the small artwork drawn in code (constellations, icons)."""

GLYPHS = "♈♉♊♋♌♍♎♏♐♑♒♓"
VS = "︎"  # ask for the text (not emoji) form of each glyph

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

CSS = """
@font-face{font-family:'Cormorant Garamond';font-style:normal;font-weight:500 700;font-display:swap;src:url(fonts/CormorantGaramond-600-latin.woff2) format('woff2')}
@font-face{font-family:'Tiro Devanagari Hindi';font-style:normal;font-weight:400;font-display:swap;src:url(fonts/TiroDevanagariHindi-400-devanagari.woff2) format('woff2');unicode-range:U+0900-097F,U+1CD0-1CF9,U+200C-200D,U+20A8,U+20B9,U+25CC,U+A830-A839,U+A8E0-A8FF}
:root{color-scheme:dark;--bg:#07061A;--panel:#0E0C26;--ink:#F5F4FF;--muted:#A9A6C9;--line:rgba(255,255,255,.11);--violet:#8B7CF6;
--serif:'Cormorant Garamond','Tiro Devanagari Hindi',Georgia,'Times New Roman',serif}
*{box-sizing:border-box}html{scroll-behavior:smooth;-webkit-text-size-adjust:100%}html,body{overflow-x:hidden}
body{margin:0;background:var(--bg);color:var(--ink);font:16px/1.65 system-ui,-apple-system,"Segoe UI",Roboto,"Noto Sans","Noto Sans Devanagari",sans-serif}
img,svg{max-width:100%}a{color:#A8C4FF}a:hover{color:#fff}
.wrap{max-width:960px;margin:0 auto;padding:0 22px}
h1,h2,h3,.serif{font-family:var(--serif);font-weight:700;letter-spacing:.005em}
:lang(hi) h1,:lang(hi) h2,:lang(hi) h3{font-weight:400}
/* header */
header.top{position:sticky;top:0;z-index:20;backdrop-filter:blur(12px);-webkit-backdrop-filter:blur(12px);background:rgba(7,6,26,.86);border-bottom:1px solid var(--line)}
header.top .in{display:flex;align-items:center;justify-content:space-between;gap:14px;height:60px}
.brand{display:flex;align-items:center;gap:10px;color:var(--ink);text-decoration:none;font-family:var(--serif);font-weight:700;font-size:24px;letter-spacing:.01em}
.brand img{width:32px;height:32px;border-radius:9px}
nav.menu{display:flex;align-items:center;gap:6px 24px;font-size:15px}
nav.menu a{color:#CFCBE8;text-decoration:none;padding:6px 0;border-bottom:2px solid transparent}
nav.menu a:hover{color:#fff}nav.menu a[aria-current]{color:#fff;border-bottom-color:var(--violet)}
nav.menu a.lang{border:1px solid var(--line);border-radius:99px;padding:5px 14px;font-size:14px}
.burger{display:none;cursor:pointer;color:var(--ink);padding:8px;margin-right:-8px}
#nav-toggle{position:absolute;opacity:0;pointer-events:none}
/* buttons */
.btn{display:inline-flex;align-items:center;justify-content:center;gap:10px;padding:14px 24px;border-radius:14px;font-weight:600;text-decoration:none;border:1px solid transparent;font-size:16px;line-height:1.2}
.btn.primary{background:var(--ink);color:#0B0A20}.btn.primary:hover{background:#fff;color:#0B0A20}
/* home */
.hero{display:grid;grid-template-columns:1.15fr .85fr;gap:36px;align-items:center;padding-top:56px;padding-bottom:28px}
.hero h1{font-size:clamp(36px,5.4vw,56px);line-height:1.08;margin:0 0 14px}
.hero .lead{font-size:18px;color:#CFCCE6;max-width:30em;margin:0 0 26px}
.hero-art{display:flex;justify-content:center}
.shot{display:block;width:min(260px,72vw);height:auto;border-radius:24px;border:1px solid var(--line);background:#000}
.features{padding-top:14px;padding-bottom:6px}
.features h2{font-family:inherit;font-size:12.5px;font-weight:600;letter-spacing:.16em;text-transform:uppercase;color:var(--muted);margin:0 0 14px}
.feat-list{display:grid;gap:14px}
.feat{display:grid;grid-template-columns:1fr 132px;gap:20px;align-items:center;padding:18px 22px;border:1px solid var(--line);border-radius:20px;background:var(--panel)}
.feat h3{font-size:25px;line-height:1.2;margin:0 0 6px}
.feat p{margin:0;color:#C9C6E0;font-size:15.5px}
.feat img{display:block;width:132px;height:auto;border-radius:14px;border:1px solid var(--line);background:#000}
.feat img.tall{width:118px;margin:0 auto}
.home-line{text-align:center;color:var(--muted);font-size:15px;margin:28px 0 0;padding:0 22px}
.home-foot{margin-top:30px;border-top:1px solid var(--line);padding:24px 0 34px;text-align:center;color:var(--muted);font-size:14px}
.home-foot nav{display:flex;flex-wrap:wrap;justify-content:center;gap:8px 20px;margin-bottom:12px}
.home-foot a{color:var(--muted);text-decoration:none}.home-foot a:hover{color:#fff}
/* inner pages */
.pagehero{position:relative;padding-top:34px;padding-bottom:16px;display:grid;grid-template-columns:1fr auto;gap:24px;align-items:center;max-width:900px}
.pagehero h1{font-size:clamp(34px,5vw,54px);line-height:1.08;margin:0 0 8px}.pagehero .sub{color:var(--muted);font-size:17px;margin:0;max-width:36em}
.pagehero .badge{width:130px;height:130px;border-radius:50%;display:grid;place-items:center;position:relative}
.pagehero .badge.glyph{font-size:66px;border:1px solid rgba(255,255,255,.3);background:var(--panel);font-family:'Noto Sans Symbols','Apple Symbols','Segoe UI Symbol','DejaVu Sans',sans-serif}
.pagehero .badge.pl{box-shadow:inset -14px -16px 34px rgba(0,0,0,.5)}
.pagehero .badge.ring::after{content:"";position:absolute;left:-28%;right:-28%;top:42%;height:16%;border-radius:50%;border:4px solid rgba(240,214,150,.8);transform:rotate(-16deg)}
.crumbs{font-size:13.5px;color:var(--muted);padding-top:14px}.crumbs a{color:var(--muted)}
main.doc{max-width:900px;margin:10px auto 0;padding:0 22px 20px}
.card-body{background:var(--panel);border:1px solid var(--line);border-radius:20px;padding:30px 32px;margin-top:10px}
.card-body h1{font-size:clamp(30px,4.2vw,44px);margin:0 0 8px;line-height:1.1}.card-body h2{font-size:27px;margin:30px 0 8px}.card-body h3{font-size:21px}
.card-body p,.card-body li{color:#D9D6EE}.card-body ul,.card-body ol{padding-left:22px}.card-body li{margin:5px 0}
.card-body .lead{font-size:18px;color:#ECE9FF}
.note{background:var(--panel);border:1px solid var(--line);border-radius:14px;padding:13px 16px;color:#C9C2F0;font-size:14.5px;margin:20px auto 0;max-width:46em}
.meta{color:var(--muted);font-size:13.5px;margin:0 0 8px}.draft{margin:14px 0 0;padding:10px 14px;border-radius:12px;background:rgba(255,255,255,.05);color:#C9C2F0;font-size:13.5px}
.facts{display:grid;grid-template-columns:max-content 1fr;gap:10px 26px;background:rgba(255,255,255,.04);border:1px solid var(--line);border-radius:16px;padding:18px 22px;margin:18px 0}
.facts dt{color:var(--muted);font-size:14px}.facts dd{margin:0}
table.t{width:100%;border-collapse:collapse;margin:14px 0;font-size:15px}table.t th,table.t td{text-align:left;padding:9px 10px;border-bottom:1px solid var(--line);vertical-align:top}table.t th{color:var(--muted);font-weight:600;font-size:13.5px}
.faq h3{margin:22px 0 4px}.faq p{margin:0}
.related{display:flex;flex-wrap:wrap;gap:8px 10px;margin-top:10px}.related a{border:1px solid var(--line);border-radius:99px;padding:5px 14px;text-decoration:none;font-size:14.5px;background:rgba(255,255,255,.04)}.related a:hover{background:rgba(255,255,255,.1)}
.tiles{display:grid;grid-template-columns:repeat(auto-fill,minmax(230px,1fr));gap:14px}
.tile{display:block;border-radius:16px;padding:18px 20px;text-decoration:none;color:var(--ink);background:var(--panel);border:1px solid var(--line);transition:border-color .2s}
.tile:hover{border-color:var(--violet)}.tile b{display:block;font-family:var(--serif);font-size:22px;line-height:1.2;margin-bottom:4px}.tile span{color:var(--muted);font-size:14px}
.signs{display:grid;grid-template-columns:repeat(4,1fr);gap:18px}
.sign{position:relative;display:flex;flex-direction:column;align-items:center;text-align:center;padding:20px 14px 18px;border-radius:20px;text-decoration:none;color:#fff;overflow:hidden;
background:linear-gradient(170deg,var(--c1),var(--c2));border:1px solid rgba(255,255,255,.15);transition:transform .2s}
.sign:hover{transform:translateY(-4px)}
.sign .const{position:absolute;inset:auto -10px -6px auto;width:140px;opacity:.3}
.sign .nm{font-family:var(--serif);font-size:28px;line-height:1.1;margin:0;text-shadow:0 1px 10px rgba(10,0,50,.35)}
.sign .glyph{display:grid;place-items:center;width:92px;height:92px;margin:12px 0;border-radius:50%;font-size:50px;border:1px solid rgba(255,255,255,.4);background:radial-gradient(circle at 35% 30%,rgba(255,255,255,.22),rgba(255,255,255,.04));font-family:'Noto Sans Symbols','Apple Symbols','Segoe UI Symbol','DejaVu Sans',sans-serif;line-height:1}
.sign .meta{font-size:14px;position:relative;text-shadow:0 1px 8px rgba(10,0,50,.55);font-weight:600}.sign .more{margin-top:8px;font-size:14px;font-weight:700;position:relative;text-shadow:0 1px 8px rgba(10,0,50,.55)}
/* footer */
footer{margin-top:56px;border-top:1px solid var(--line);padding:34px 0 44px;color:var(--muted);font-size:14.5px}
.fcols{display:grid;grid-template-columns:repeat(4,1fr);gap:22px;margin-bottom:22px}.fcols b{display:block;color:var(--ink);margin-bottom:8px;font-family:var(--serif);font-size:19px}.fcols a{display:block;margin:4px 0;color:var(--muted);text-decoration:none}.fcols a:hover{color:#fff}
footer .mail a{color:#C9B8FF}
@media(max-width:860px){.hero{grid-template-columns:1fr;gap:24px;padding-top:36px}.hero-art{justify-content:flex-start}.signs{grid-template-columns:repeat(3,1fr)}}
@media(max-width:760px){
 .burger{display:block}
 nav.menu{position:absolute;left:0;right:0;top:60px;flex-direction:column;align-items:stretch;gap:0;background:#0A0820;border-bottom:1px solid var(--line);padding:6px 22px 14px;display:none}
 nav.menu a{padding:13px 0;border-bottom:1px solid var(--line)}nav.menu a.lang{border:1px solid var(--line);margin-top:12px;text-align:center}
 #nav-toggle:checked~nav.menu{display:flex}
 .signs{display:flex;overflow-x:auto;scroll-snap-type:x mandatory;gap:14px;margin:0 -22px;padding:6px 22px 18px;-webkit-overflow-scrolling:touch}.sign{flex:0 0 200px;scroll-snap-align:center}
 .pagehero{grid-template-columns:1fr}.pagehero .badge{width:96px;height:96px;order:-1;margin-left:28px}.pagehero .badge.glyph{font-size:48px}
 .card-body{padding:22px 18px;border-radius:18px}.fcols{grid-template-columns:1fr 1fr}
 .facts{grid-template-columns:1fr;gap:2px}.facts dt{margin-top:10px}
}
@media(max-width:560px){
 .hero h1{font-size:40px}.btn{width:100%}
 .feat{grid-template-columns:1fr 104px;padding:16px 16px;gap:14px}
 .feat h3{font-size:22px}.feat img{width:104px}.feat img.tall{width:94px}
 .brand{font-size:21px}
}
@media(prefers-reduced-motion:reduce){html{scroll-behavior:auto}.sign,.tile{transition:none}}
"""
