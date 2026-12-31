"""Look of the site: the stylesheet, icons and planet colours. Values: lilac page, one violet, Manrope."""

GLYPHS = "♈♉♊♋♌♍♎♏♐♑♒♓"
VS = "︎"  # ask for the text (not emoji) form of each glyph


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

CSS = r"""
@font-face{font-family:Manrope;font-weight:400;font-display:swap;src:url(fonts/Manrope-Regular.ttf)}
@font-face{font-family:Manrope;font-weight:600;font-display:swap;src:url(fonts/Manrope-SemiBold.ttf)}
@font-face{font-family:Manrope;font-weight:800;font-display:swap;src:url(fonts/Manrope-ExtraBold.ttf)}
:root{color-scheme:light;--bg:#f4f0fb;--ink:#1e1838;--quiet:#5a5276;--line:#ddd4f0;--violet:#5b35c9;--violet-dark:#4727a6;--night:#0f1022;--deep:#27214b;
--title:clamp(38px,4.45vw,72px);--heading:clamp(29px,2.8vw,46px);--lead:clamp(18px,1.4vw,22px)}
*{box-sizing:border-box}html{scroll-behavior:smooth;-webkit-text-size-adjust:100%}
body{margin:0;background:var(--bg);color:var(--ink);font:400 16px/1.55 Manrope,"Noto Sans Devanagari","Kohinoor Devanagari","Nirmala UI",system-ui,sans-serif;-webkit-font-smoothing:antialiased}
img,svg{max-width:100%}a{color:var(--violet)}a:hover{color:var(--violet-dark)}
:focus-visible{outline:3px solid var(--violet);outline-offset:3px;border-radius:6px}
.wrap{max-width:1248px;margin:0 auto;padding:0 24px}
h1,h2,h3{font-weight:800;letter-spacing:-.025em;text-wrap:balance}:lang(hi) :is(h1,h2,h3){letter-spacing:0;line-height:1.28!important}
/* header */
header.top{position:sticky;top:0;z-index:20;background:var(--bg)}
header.top .in{display:flex;align-items:center;gap:28px;height:72px}
.brand{display:flex;align-items:center;gap:10px;margin-right:auto;color:var(--ink)!important;text-decoration:none;font-weight:800;font-size:20px;letter-spacing:-.01em}
nav.menu{display:flex;align-items:center;gap:28px;font-size:15px}
nav.menu a{color:var(--quiet);text-decoration:none;padding:10px 0}nav.menu a:hover,nav.menu a[aria-current]{color:var(--ink)}nav.menu a[aria-current]{font-weight:600}
.get{color:var(--ink)!important;text-decoration:none;font-weight:600;font-size:15px;border:1.5px solid var(--ink);border-radius:14px;padding:10px 18px;white-space:nowrap}.get:hover{background:#fff}
.burger{display:none;cursor:pointer;padding:8px;margin:0 -8px}.burger svg{display:block}
#nav-toggle{position:absolute;opacity:0;pointer-events:none}
.btn{display:inline-flex;align-items:center;justify-content:center;min-height:56px;padding:12px 28px;border:0;border-radius:14px;background:var(--violet);color:#fff!important;font:600 16px/1.3 Manrope,"Noto Sans Devanagari","Kohinoor Devanagari","Nirmala UI",system-ui,sans-serif;text-decoration:none;cursor:pointer}
.btn:hover{background:var(--violet-dark)}.btn.light{background:#fff;color:var(--ink)!important}.btn.light:hover{background:#ece5fb}.btn[aria-busy]{opacity:.7;cursor:wait}
/* home */
.home section{padding:96px 0}.home h2{font-size:var(--heading);line-height:1.1;margin:0}
.intro{font-size:18px;line-height:1.5;color:var(--quiet);margin:16px 0 0;max-width:34em}
.sm{font-size:14px;color:var(--quiet);margin:14px 0 0}
.home .hero{padding:16px 0 72px}.hero .wrap{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,600px);gap:40px;align-items:center}
.hero h1{font-size:var(--title);line-height:1.04;letter-spacing:-.03em;margin:0 0 24px -.045em}.lead{font-size:var(--lead);line-height:1.42;color:var(--quiet);margin:0 0 32px;max-width:26em}
.proof{position:relative;height:clamp(480px,min(41vw,100svh - 112px),640px)}.arch{position:absolute;inset:0 0 0 60px;border-radius:270px 270px 32px 32px;background:var(--deep);overflow:hidden}
.arch img{position:absolute;left:50%;bottom:0;height:100%;width:auto;min-width:100%;max-width:none;object-fit:contain;object-position:bottom;transform:translateX(-50%)}
.bub{position:absolute;margin:0;padding:14px 20px;border-radius:22px;font-size:17px;line-height:1.4;box-shadow:0 10px 28px rgb(40 25 90/.2)}
.bub small{display:block;font-size:13px;color:var(--quiet)}.bub.q{right:-12px;top:71%;background:var(--violet);color:#fff;border-bottom-right-radius:6px}.bub.a{left:0;bottom:-24px;width:350px;background:#fff;border-bottom-left-radius:6px}
.ask{background:#fff}.ask .wrap{display:grid;grid-template-columns:minmax(0,440px) minmax(0,1fr);gap:88px;align-items:center}
.tabs{display:grid;gap:12px;margin-top:32px}.tabs button{min-height:60px;padding:14px 20px;text-align:left;border:1.5px solid var(--line);border-radius:16px;background:#fff;color:var(--ink);font:600 17px/1.35 Manrope,"Noto Sans Devanagari","Kohinoor Devanagari","Nirmala UI",system-ui,sans-serif;cursor:pointer}
.tabs button:hover{border-color:var(--violet)}.tabs button[aria-pressed=true]{background:#efe8fd;border-color:var(--violet)}
.chat{display:flex;flex-direction:column;min-height:500px;padding:28px;border-radius:28px;background:#0b0822;color:#f3f0ff}
.who{display:flex;gap:14px;align-items:center;padding-bottom:20px}.who img{border-radius:50%}.who span{font-size:14px;line-height:1.35;color:#b9b3d9}.who b{display:block;font-size:18px;color:#fff}
.js .turn:not(.on){display:none}html:not(.js) .tabs{display:none}.turn+.turn{margin-top:28px}.js .turn+.turn{margin-top:0}.turn{display:flex;flex-direction:column;gap:14px}.turn p{margin:0;padding:14px 20px;border-radius:20px;font-size:17px;line-height:1.5}
.turn .me{align-self:flex-end;max-width:85%;background:#5b35c9;border-bottom-right-radius:6px}.turn .dh{align-self:flex-start;max-width:90%;background:#1a1638;border:1px solid #332c5c;border-bottom-left-radius:6px}
.eg{margin:auto 0 0;padding-top:20px;font-size:13px;color:#a7a0cc}
.day{background:linear-gradient(100deg,#fdeed9,#fbd9b4 38%,#eeb29a 66%,#a681b5 88%,#6a4d8f)}.day .intro{color:#4b3a4d}
.sunpath{position:relative;margin-top:12px}.path{display:block;width:100%}.path path{fill:none;stroke-width:16;stroke-linecap:round}.path .base{stroke:#fff;stroke-width:4}.path .ok{stroke:#0f766e}.path .no{stroke:#b42318}.tick{fill:#fff}.sun{fill:#f59e0b}
.hours{list-style:none;margin:0;padding:0}.hours li{position:absolute;padding:12px 18px;border-radius:16px;background:#fff;box-shadow:0 8px 24px rgb(70 35 20/.14);line-height:1.35;transform:translate(-50%,0)}
.hours b{display:block;white-space:nowrap;font-size:18px;font-weight:800;color:#0f665f}.hours span{font-size:15px;color:#4b4358}.hours .h2 b{color:#a81f15}.h1{left:17%;top:66%}.h2{left:67%;top:33%}.h3{left:84%;top:66%}
.ends{display:flex;justify-content:space-between;gap:16px;margin-top:8px;font-size:15px;font-weight:600}.ends .mid{font-weight:400;color:#3f2f45}.ends span:last-child{color:#fff}
.sky{background:var(--night);color:#fff}.sky .intro{color:#bdb8dc}.stage{position:relative;margin-top:40px;height:min(640px,72vh);min-height:460px;border-radius:28px;overflow:hidden;background:#090b16}
.stage img{width:100%;height:100%;object-fit:cover;display:block}.stage .btn{position:absolute;left:32px;bottom:32px;white-space:nowrap}.stage iframe{position:absolute;inset:0;width:100%;height:100%;border:0;opacity:0}.stage.on iframe{opacity:1}.stage.on .btn,.stage.on img{visibility:hidden}
.credit{font-size:13px;color:#a7a2c8;margin:14px 0 0}.credit a{color:inherit}
.kundli .wrap{display:grid;grid-template-columns:minmax(0,440px) minmax(0,1fr);gap:96px;align-items:center;max-width:1120px}
.shot{height:620px;border-radius:32px;overflow:hidden;border:8px solid #17122e;background:#0a0620}.shot img{width:100%;height:auto;display:block}
.points{list-style:none;margin:36px 0 0;padding:0;display:grid;gap:24px}.points b{display:block;font-size:19px}.points span{color:var(--quiet);font-size:17px}
.qa{background:#fff}.qa .wrap{display:grid;grid-template-columns:minmax(0,340px) minmax(0,1fr);gap:64px}
details{border-bottom:1px solid var(--line)}details:first-child{border-top:1px solid var(--line)}summary{display:flex;justify-content:space-between;gap:16px;padding:20px 0;font-weight:600;font-size:18px;cursor:pointer;list-style:none}summary::-webkit-details-marker{display:none}summary::after{content:"+";font-size:24px;line-height:1;color:var(--violet)}details[open] summary::after{content:"\2212"}
details p{margin:0;padding:0 40px 22px 0;color:var(--quiet);font-size:17px}
.end{text-align:center}.end img{border-radius:50%;display:block;margin:0 auto 24px}.end h2{margin-bottom:28px!important}
/* planets, signs and guides */
.crumbs{font-size:14px;color:var(--quiet);max-width:992px;padding-top:20px}.crumbs a{color:var(--quiet)}
.pagehero{max-width:992px;padding-top:24px;padding-bottom:24px;display:grid;grid-template-columns:1fr auto;gap:32px;align-items:center}
.pagehero h1{font-size:clamp(32px,4vw,52px);line-height:1.1;margin:0 0 12px}.pagehero .sub{color:var(--quiet);font-size:18px;margin:0;max-width:36em}
.badge{width:140px;height:140px;border-radius:50%;display:grid;place-items:center;position:relative}
.badge.glyph,.sign .glyph{color:#fff;font-family:'Noto Sans Symbols','Apple Symbols','Segoe UI Symbol','DejaVu Sans',sans-serif;line-height:1}.badge.glyph{font-size:72px}
.badge.ring::after{content:"";position:absolute;left:-24%;right:-24%;top:42%;height:16%;border-radius:50%;border:4px solid #b98a3c;transform:rotate(-16deg)}
main.doc{max-width:992px;margin:0 auto;padding:0 24px 24px}.card-body{background:#fff;border-radius:28px;padding:36px 40px 40px}
.card-body h1{font-size:clamp(30px,4vw,44px);margin:0 0 8px;line-height:1.1}.card-body h2{font-size:26px;line-height:1.2;margin:40px 0 10px}.card-body h3{font-size:19px;letter-spacing:-.01em}
.card-body p,.card-body li{max-width:44em}.card-body ul,.card-body ol{padding-left:22px}.card-body li{margin:6px 0}.card-body .lead{color:var(--ink);font-size:19px;margin:0 0 20px}.card-body>:first-child{margin-top:0}
.meta{color:var(--quiet);font-size:14px;margin:0 0 8px}.draft,.note{margin:20px 0 0;padding:14px 18px;border-radius:14px;background:var(--bg);color:var(--quiet);font-size:15px}
.note{max-width:none!important}.cta{margin:24px 0 0}
.facts{display:grid;grid-template-columns:max-content 1fr;gap:12px 28px;background:var(--bg);border-radius:20px;padding:22px 26px;margin:20px 0}.facts dt{color:var(--quiet);font-size:15px}.facts dd{margin:0}
table.t{width:100%;border-collapse:collapse;margin:16px 0;font-size:16px}table.t th,table.t td{text-align:left;padding:10px;border-bottom:1px solid var(--line);vertical-align:top}table.t th{color:var(--quiet);font-weight:600;font-size:14px}
.faq h3{margin:24px 0 4px}.faq p{margin:0}
.related{display:flex;flex-wrap:wrap;gap:10px;margin-top:12px}.related a{border:1.5px solid var(--line);border-radius:12px;padding:9px 14px;text-decoration:none;font-size:15px}.related a:hover{border-color:var(--violet)}
.tiles{display:grid;grid-template-columns:repeat(auto-fill,minmax(230px,1fr));gap:14px}.tile{display:block;border:1.5px solid var(--line);border-radius:18px;padding:18px 20px;text-decoration:none;color:var(--ink)}.tile:hover{border-color:var(--violet)}.tile b{display:block;font-size:18px;line-height:1.3;margin-bottom:4px}.tile span{color:var(--quiet);font-size:15px}
.signs{gap:14px}.sign{display:grid;grid-template-columns:auto 1fr;column-gap:14px;align-items:center;padding:16px;border:1.5px solid var(--line);border-radius:18px;text-decoration:none;color:var(--ink)}.sign:hover{border-color:var(--violet)}
.sign .glyph{grid-row:1/3;grid-column:1;display:grid;place-items:center;width:56px;height:56px;border-radius:50%;font-size:30px;background:linear-gradient(160deg,var(--c1),var(--c2))}.sign .nm{grid-column:2;margin:0;font-size:18px;align-self:end}.sign .meta{grid-column:2;margin:0;align-self:start}.sign .more{display:none}
/* footer */
footer{background:#fff;border-top:1px solid var(--line);padding:48px 0 56px;color:var(--quiet);font-size:15px}main.doc+footer{margin-top:56px}
.fcols{display:grid;grid-template-columns:repeat(4,1fr);gap:24px;margin-bottom:28px}.fcols b{display:block;color:var(--ink);margin-bottom:8px}.fcols a{display:block;padding:5px 0;color:var(--quiet);text-decoration:none}.fcols a:hover{color:var(--ink)}
@media(max-width:1100px){.ask .wrap,.kundli .wrap{gap:48px}.hero .wrap{grid-template-columns:minmax(0,1fr) minmax(0,460px)}.bub{font-size:15px;padding:12px 16px}.bub.a{width:290px}.arch{left:30px}}
@media(max-width:860px){
 .home section{padding:64px 0}.home .hero{padding:12px 0 48px}.hero .wrap,.ask .wrap,.kundli .wrap,.qa .wrap{grid-template-columns:minmax(0,1fr);gap:32px}
 .hero h1{margin-bottom:16px}.lead{margin-bottom:24px}.proof{height:500px;max-width:380px;width:100%;margin:0 auto}.arch{inset:0 0 110px;border-radius:200px 200px 28px 28px}.bub.q{right:0;top:auto;bottom:120px;max-width:300px}.bub.a{left:0;bottom:0;width:min(300px,calc(100% - 40px))}
 .shot{height:520px;max-width:400px;width:100%;margin:0 auto}.kundli .wrap>div:last-child{order:-1}
 .day{background:linear-gradient(180deg,#fdeed9,#fbd3ad 55%,#eeb29a)}.sunpath{margin-top:32px}.path{display:none}.hours{display:grid;gap:12px;border-left:4px solid #fff;padding-left:20px}.hours li{position:relative;transform:none;left:auto;top:auto}.hours li::before{content:"";position:absolute;left:-29px;top:50%;width:14px;height:44px;margin-top:-22px;border-radius:8px;background:#0f766e}.hours .h2::before{background:#b42318}
 .ends{flex-wrap:wrap;margin-top:20px}.ends .mid{order:3;width:100%}.ends span:last-child{color:var(--ink)}
}
@media(min-width:761px){#nav-toggle{display:none}}
@media(max-width:760px){
 header.top .in{gap:12px;height:68px}.burger{display:block;order:3}.get{order:2;padding:9px 14px}
 nav.menu{position:absolute;left:0;right:0;top:68px;flex-direction:column;align-items:stretch;gap:0;background:#fff;border-bottom:1px solid var(--line);padding:6px 24px 14px;display:none}nav.menu a{padding:14px 0;border-bottom:1px solid var(--line)}nav.menu a:last-child{border:0}
 #nav-toggle:checked~nav.menu{display:flex}#nav-toggle:focus-visible+.burger{outline:3px solid var(--violet);border-radius:6px}
 .hero .btn,.end .btn{width:100%}.chat{padding:20px;min-height:440px;border-radius:24px}.stage{height:500px;border-radius:20px}.stage img{height:calc(100% - 96px)}.stage .btn{left:20px;right:20px;bottom:20px}
 .pagehero{grid-template-columns:1fr;gap:20px}.badge{width:96px;height:96px;order:-1}.badge.ring{margin-left:24px}.badge.glyph{font-size:50px}
 .card-body{padding:24px 20px 28px;border-radius:22px}.fcols{grid-template-columns:1fr 1fr}.facts{grid-template-columns:1fr;gap:2px}.facts dt{margin-top:10px}
}
@media(prefers-reduced-motion:reduce){html{scroll-behavior:auto}}
"""
