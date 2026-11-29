"""Builds the static site (English at /, Hindi at /hi/) next to this file: python3 build.py.
Edit the text in texts.py (home, policies), content.py (planets, signs, houses, nakshatras) and guides.py, not the HTML."""
import json
import os
import re
from html import escape
from pathlib import Path

from content import bi, ELEMENT, HOUSES, NAKSHATRAS, PLANETS, QUALITY, SIGNS, TITHIS, WEEKDAY
from guides import DISC, GUIDES
from texts import DOCS, T

OUT = Path(__file__).resolve().parent
SITE = "https://astrodaily.co.in"
EMAIL = "support@astrodaily.co.in"
UPDATED = {"en": "29 November 2026", "hi": "29 नवंबर 2026"}

CSS = """:root{color-scheme:dark;--bg:#07061A;--surface:#17152F;--raised:#211F40;--text:#F5F4FF;--muted:#9B98C2;--line:rgba(255,255,255,.09);--violet:#8B5CF6;--blue:#2F8CFF;--pink:#F0328C;--teal:#2DD4BF;--gold:#F6B94A}
*{box-sizing:border-box}html{scroll-behavior:smooth}html,body{overflow-x:hidden}img{max-width:100%}.hero>*,.grid>*{min-width:0}
body{margin:0;background:var(--bg);color:var(--text);font:16px/1.65 system-ui,-apple-system,"Segoe UI",Roboto,"Noto Sans","Noto Sans Devanagari",sans-serif;
background-image:radial-gradient(700px 420px at 80% -80px,#3A2B93,transparent 70%),radial-gradient(500px 360px at -10% 30%,rgba(47,140,255,.12),transparent 70%);background-repeat:no-repeat}
a{color:#8FB4FF}a:hover{color:#fff}
.wrap{max-width:1040px;margin:0 auto;padding:0 20px}
header.top{display:flex;align-items:center;justify-content:space-between;gap:16px;padding:18px 0}
.brand{display:flex;align-items:center;gap:10px;color:var(--text);text-decoration:none;font-weight:800;font-size:19px}
.brand img{width:36px;height:36px;border-radius:10px}
nav.menu{display:flex;flex-wrap:wrap;gap:6px 18px;font-size:14.5px}
nav.menu a{color:var(--muted);text-decoration:none}nav.menu a:hover,nav.menu a[aria-current]{color:var(--text)}
.hero{display:grid;grid-template-columns:1.1fr .9fr;gap:36px;align-items:center;padding:36px 0 56px}
h1{font-size:clamp(32px,5vw,52px);line-height:1.12;letter-spacing:-.02em;margin:0 0 16px}
h1 .glow{background:linear-gradient(90deg,#5BD6FF,#8B5CF6,#F0328C);-webkit-background-clip:text;background-clip:text;color:transparent}
.lead{font-size:18px;color:#D9D7F2;margin:0 0 24px;max-width:34em}
.badge{display:inline-flex;align-items:center;gap:8px;padding:12px 20px;border-radius:14px;background:var(--raised);border:1px solid var(--line);color:var(--text);font-weight:700}
.badge small{display:block;font-weight:500;color:var(--muted);font-size:12px}
.phones{display:flex;gap:16px;justify-content:center;align-items:flex-start;min-width:0}
.phone{flex:0 1 46%;min-width:0;max-width:240px;border-radius:26px;border:1px solid var(--line);box-shadow:0 20px 60px rgba(60,40,160,.35);overflow:hidden;background:#000}
.phone img{display:block;width:100%;height:auto}.phone+.phone{margin-top:44px}
section{padding:36px 0}
h2{font-size:26px;margin:0 0 20px;letter-spacing:-.01em}
.grid{display:grid;grid-template-columns:repeat(3,1fr);gap:16px}
.card{background:var(--surface);border:1px solid var(--line);border-radius:20px;padding:20px}
.card h3{margin:0 0 6px;font-size:17px}.card p{margin:0;color:#CFCDEA;font-size:15px}
.note{background:var(--raised);border-radius:16px;padding:16px 18px;color:#CDBFFF;font-size:14.5px}
footer{border-top:1px solid var(--line);margin-top:40px;padding:28px 0 48px;color:var(--muted);font-size:14px}
footer .row{display:flex;flex-wrap:wrap;gap:8px 22px;margin-bottom:10px}footer a{color:var(--muted)}footer a:hover{color:var(--text)}
main.doc{max-width:720px;margin:0 auto;padding:16px 20px 24px}
main.doc h1{font-size:clamp(28px,4vw,38px)}main.doc h2{font-size:19px;margin:32px 0 8px}
main.doc p,main.doc li{color:#D9D7F2}main.doc ul,main.doc ol{padding-left:22px}main.doc li{margin:5px 0}
.meta{color:var(--muted);font-size:13.5px;margin:0 0 8px}
.draft{margin:16px 0 0;padding:10px 14px;border-radius:12px;background:var(--raised);color:#CDBFFF;font-size:13.5px}
@media(max-width:820px){.hero{grid-template-columns:1fr;padding-top:12px}.grid{grid-template-columns:1fr 1fr}.phones{order:-1}}
@media(max-width:520px){.grid{grid-template-columns:1fr}header.top{flex-direction:column;align-items:flex-start}}
.crumbs{font-size:13.5px;color:var(--muted);margin:6px 0 2px}.crumbs a{color:var(--muted)}
.facts{display:grid;grid-template-columns:max-content 1fr;gap:8px 22px;background:var(--surface);border:1px solid var(--line);border-radius:18px;padding:18px 22px;margin:18px 0}
.facts dt{color:var(--muted);font-size:14px}.facts dd{margin:0;color:var(--text)}
.tiles{display:grid;grid-template-columns:repeat(auto-fill,minmax(190px,1fr));gap:14px;margin:18px 0}
.tile{display:block;background:var(--surface);border:1px solid var(--line);border-radius:18px;padding:16px 18px;text-decoration:none;color:var(--text)}
.tile:hover{border-color:var(--violet)}.tile b{display:block;font-size:17px}.tile span{color:var(--muted);font-size:13.5px}
table.t{width:100%;border-collapse:collapse;margin:14px 0;font-size:15px}table.t th,table.t td{text-align:left;padding:9px 10px;border-bottom:1px solid var(--line);vertical-align:top}
table.t th{color:var(--muted);font-weight:600;font-size:13.5px}
.faq h3{font-size:16.5px;margin:20px 0 4px}.faq p{margin:0}
.related{display:flex;flex-wrap:wrap;gap:8px 16px;margin-top:8px}
.fcols{display:grid;grid-template-columns:repeat(4,1fr);gap:18px;margin-bottom:20px}.fcols b{display:block;color:var(--text);margin-bottom:6px}.fcols a{display:block;margin:3px 0}
@media(max-width:820px){.fcols{grid-template-columns:1fr 1fr}}
main.doc.wide{max-width:860px}
@media(max-width:520px){.facts{grid-template-columns:1fr}.facts dt{margin-top:6px}}
"""

LAB = {  # small labels used on the reference pages
 "en": dict(home="Home", planets="Planets", signs="Signs", guides="Guides", support="Support", delete="Delete account", privacy="Privacy", terms="Terms",
            planets_h="The nine planets (Navagraha)", planets_p="In Vedic astrology the nine Grahas are the Sun, Moon, Mars, Mercury, Jupiter, Venus, Saturn, Rahu and Ketu. Rahu and Ketu are the Moon's nodes, points in the sky rather than bodies. Each planet has its own themes, its own signs, and its own period (dasha) in your life.",
            signs_h="The twelve signs (Rashi)", signs_p="Vedic astrology uses the sidereal zodiac, which sits about 24 degrees behind the tropical zodiac used in Western horoscopes. Your Rashi is the sign the Moon was in at your birth, so it often differs from your Western Sun sign.",
            guides_h="Guides", guides_p="Plain-language guides to what AstroDaily shows and how it works.",
            vedic="Vedic name", day="Day", rules="Rules", exalted="Exalted in", debil="Debilitated in", dasha="Dasha (main period)", years="years",
            signifies="Signifies", none="none classically", ruler="Ruled by", element="Element", quality="Quality", symbol="Symbol", sun_in="The Sun enters it",
            moon_here="If the Moon was in this sign when you were born, this is your Rashi.", in_app="In AstroDaily", all_planets="All planets", all_signs="All signs",
            nak_name="Nakshatra", nak_lord="Ruled by", house="House", means="What it stands for", tithi="Tithi", koota="Part", pts="Points", looks="What it looks at",
            related="Related", faq="Questions", prev="Previous", next="Next", cta="Get your own chart in the AstroDaily app. Coming soon to Google Play."),
 "hi": dict(home="होम", planets="ग्रह", signs="राशियाँ", guides="गाइड", support="सहायता", delete="खाता हटाएँ", privacy="गोपनीयता", terms="शर्तें",
            planets_h="नौ ग्रह (नवग्रह)", planets_p="वैदिक ज्योतिष में नौ ग्रह हैं: सूर्य, चंद्र, मंगल, बुध, गुरु, शुक्र, शनि, राहु और केतु। राहु और केतु चंद्र के पात हैं, आकाश के बिंदु, कोई पिंड नहीं। हर ग्रह के अपने विषय, अपनी राशियाँ, और आपके जीवन में अपनी दशा होती है।",
            signs_h="बारह राशियाँ", signs_p="वैदिक ज्योतिष निरयन राशिचक्र का प्रयोग करता है, जो पश्चिमी राशिफलों के सायन राशिचक्र से लगभग 24 अंश पीछे है। आपकी राशि वह है जिसमें जन्म के समय चंद्र था, इसलिए यह अक्सर आपकी पश्चिमी सूर्य राशि से अलग होती है।",
            guides_h="गाइड", guides_p="AstroDaily क्या दिखाता है और कैसे काम करता है, इसकी सरल भाषा में गाइड।",
            vedic="वैदिक नाम", day="वार", rules="स्वामी", exalted="उच्च राशि", debil="नीच राशि", dasha="दशा (महादशा)", years="वर्ष",
            signifies="कारकत्व", none="शास्त्रीय रूप से नहीं", ruler="स्वामी", element="तत्व", quality="स्वभाव", symbol="प्रतीक", sun_in="सूर्य इसमें प्रवेश करता है",
            moon_here="यदि आपके जन्म के समय चंद्र इस राशि में था, तो यही आपकी राशि है।", in_app="AstroDaily में", all_planets="सभी ग्रह", all_signs="सभी राशियाँ",
            nak_name="नक्षत्र", nak_lord="स्वामी", house="भाव", means="क्या दर्शाता है", tithi="तिथि", koota="भाग", pts="अंक", looks="क्या देखता है",
            related="संबंधित", faq="सवाल", prev="पिछली", next="अगली", cta="अपनी कुंडली AstroDaily ऐप में पाएँ। जल्द ही Google Play पर।"),
}

KOOTA = [
 ("Varna", "वर्ण", 1, bi("Spiritual and ego compatibility.", "आध्यात्मिक और अहं की अनुकूलता।")),
 ("Vashya", "वश्य", 2, bi("Mutual attraction and influence.", "आपसी आकर्षण और प्रभाव।")),
 ("Tara", "तारा", 3, bi("Harmony between the two birth stars.", "दोनों जन्म नक्षत्रों के बीच सामंजस्य।")),
 ("Yoni", "योनि", 4, bi("Instinctive and physical compatibility.", "सहज और शारीरिक अनुकूलता।")),
 ("Graha Maitri", "ग्रह मैत्री", 5, bi("Friendship between the Moon-sign lords: mental rapport.", "चंद्र राशियों के स्वामियों की मित्रता: मानसिक तालमेल।")),
 ("Gana", "गण", 6, bi("Temperament: Deva, Manushya or Rakshasa.", "स्वभाव: देव, मनुष्य या राक्षस।")),
 ("Bhakoot", "भकूट", 7, bi("The relation between the two Moon signs: emotional and family harmony.", "दोनों चंद्र राशियों का आपसी संबंध: भावनात्मक और पारिवारिक सामंजस्य।")),
 ("Nadi", "नाड़ी", 8, bi("Constitution and the basis for shared wellbeing.", "प्रकृति और साझा कल्याण का आधार।")),
]

PNAME = {p["key"]: bi(p["en"], p["hi"]) for p in PLANETS}
SNAME = {s["key"]: bi(s["en"], s["hi"]) for s in SIGNS}


def L(lang):
    return "/hi" if lang == "hi" else ""


def url(lang, path):  # path: "" (home), "planets/", "planets/sun.html"
    return f"{SITE}{L(lang)}/{path}"


def head(lang, path, title, desc, noindex=False, jsonld=None, crumbs=None):
    t = T[lang]; o = t["other"]; lab = LAB[lang]
    robots = '<meta name="robots" content="noindex">' if noindex else ""
    nav = [("", lab["home"]), ("planets/", lab["planets"]), ("rashis/", lab["signs"]), ("guides/", lab["guides"]), ("support.html", lab["support"])]
    menu = "".join(f'<a href="{L(lang)}/{h}"{" aria-current=page" if h and path.startswith(h) or (h == "" and path == "") else ""}>{l}</a>' for h, l in nav)
    ld = "".join(f'<script type="application/ld+json">{json.dumps(j, ensure_ascii=False)}</script>' for j in (jsonld or []))
    cr = ""
    if crumbs:
        cr = '<nav class="crumbs">' + " / ".join(f'<a href="{L(lang)}/{h}">{escape(l)}</a>' for h, l in crumbs) + "</nav>"
    return f"""<!doctype html>
<html lang="{lang}"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{escape(title)}</title>
<meta name="description" content="{escape(desc)}">
<meta name="theme-color" content="#07061A">{robots}
<link rel="canonical" href="{url(lang, path)}">
<link rel="alternate" hreflang="en" href="{url('en', path)}">
<link rel="alternate" hreflang="hi" href="{url('hi', path)}">
<link rel="alternate" hreflang="x-default" href="{url('en', path)}">
<link rel="icon" href="/assets/logo.svg" type="image/svg+xml">
<link rel="stylesheet" href="/assets/style.css">
<meta property="og:title" content="{escape(title)}"><meta property="og:description" content="{escape(desc)}">
<meta property="og:type" content="website"><meta property="og:url" content="{url(lang, path)}">
<meta property="og:image" content="{SITE}/assets/today.jpg"><meta property="og:locale" content="{'hi_IN' if lang == 'hi' else 'en_IN'}">
{ld}</head><body>
<div class="wrap">
<header class="top"><a class="brand" href="{L(lang)}/"><img src="/assets/logo.svg" alt="" width="36" height="36">AstroDaily</a>
<nav class="menu">{menu}<a href="{L(o)}/{path}" hreflang="{o}" lang="{o}">{t['other_label']}</a></nav></header>
{cr}
"""


def foot(lang):
    lab = LAB[lang]; l = L(lang)
    def col(title, links):
        return f'<div><b>{title}</b>' + "".join(f'<a href="{l}/{h}">{n}</a>' for h, n in links) + "</div>"
    cols = (col(lab["planets"], [(f"planets/{p['key']}.html", p[lang]) for p in PLANETS]) +
            col(lab["signs"], [(f"rashis/{s['key']}.html", s[lang]) for s in SIGNS]) +
            col(lab["guides"], [(f"{g['slug']}.html", g["name"][lang]) for g in GUIDES]) +
            col("AstroDaily", [("privacy.html", lab["privacy"]), ("terms.html", lab["terms"]), ("support.html", lab["support"]), ("delete-account.html", lab["delete"])]))
    return f"""</div>
<footer><div class="wrap"><div class="fcols">{cols}</div>
<div class="row"><a href="mailto:{EMAIL}">{EMAIL}</a></div>
<div>© 2026 AstroDaily · {T[lang]['foot_note']}</div></div></footer></body></html>
"""


def cta(lang):
    return f'<p class="note">{LAB[lang]["cta"]}</p>'


def page(lang, path, title, desc, body, crumbs=None, jsonld=None, wide=False):
    return head(lang, path, title, desc, jsonld=jsonld, crumbs=crumbs) + f'<main class="doc{" wide" if wide else ""}">{body}</main>\n' + foot(lang)


def facts(rows):
    return '<dl class="facts">' + "".join(f"<dt>{escape(k)}</dt><dd>{v}</dd>" for k, v in rows if v) + "</dl>"


def home(lang):
    t = T[lang]
    feats = "".join(f'<div class="card"><h3>{escape(a)}</h3><p>{escape(b)}</p></div>' for a, b in t["feats"])
    alt = {"en": ("Today screen of the AstroDaily app", "Sound scenes of the AstroDaily app"), "hi": ("AstroDaily ऐप की आज की स्क्रीन", "AstroDaily ऐप की ध्वनि स्क्रीन")}[lang]
    lab = LAB[lang]; l = L(lang)
    explore = "".join(f'<a class="tile" href="{l}/{h}"><b>{n}</b><span>{d}</span></a>' for h, n, d in [
        ("planets/", lab["planets_h"], {"en": "Sun to Ketu, what each stands for", "hi": "सूर्य से केतु तक, हर एक क्या दर्शाता है"}[lang]),
        ("rashis/", lab["signs_h"], {"en": "Aries to Pisces, in Vedic names too", "hi": "मेष से मीन तक"}[lang]),
        ("guides/", lab["guides_h"], {"en": "Birth chart, matching, Muhurta and more", "hi": "कुंडली, मिलान, मुहूर्त और बहुत कुछ"}[lang])])
    ld = [{"@context": "https://schema.org", "@type": "WebSite", "name": "AstroDaily", "url": SITE + "/", "inLanguage": lang},
          {"@context": "https://schema.org", "@type": "Organization", "name": "AstroDaily", "url": SITE + "/", "email": EMAIL}]
    return head(lang, "", t["home_title"], t["home_desc"], jsonld=ld) + f"""
<div class="hero"><div><h1>{t['h1']}</h1><p class="lead">{t['lead']}</p>
<span class="badge"><span>{t['soon']}<small>{t['soon2']}</small></span></span></div>
<div class="phones"><div class="phone"><img src="/assets/today.jpg" alt="{alt[0]}" width="450" height="900"></div>
<div class="phone"><img src="/assets/sounds2.jpg" alt="{alt[1]}" width="450" height="900"></div></div></div>
<section><h2>{t['feat_h']}</h2><div class="grid">{feats}</div></section>
<section><h2>{lab['guides_h']}</h2><div class="tiles">{explore}</div></section>
<section><h2>{t['prem_h']}</h2><p class="lead">{t['prem_p']}</p><p class="note">{t['note']}</p></section>
""" + foot(lang)


def doc(lang, slug):
    title, body = DOCS[lang][slug]
    label = {"en": ("Last updated", "This is a plain-language draft. It describes what the app does today and may change before launch."),
             "hi": ("अंतिम अपडेट", "यह सरल भाषा का मसौदा है। यह बताता है कि ऐप आज क्या करता है, और लॉन्च से पहले बदल सकता है।")}[lang]
    show_draft = slug in ("privacy", "terms")
    l = L(lang)
    body = body.replace('href="privacy.html"', f'href="{l}/privacy.html"').replace('href="delete-account.html"', f'href="{l}/delete-account.html"').replace("{email}", EMAIL)
    inner = f'<h1>{escape(title)}</h1><p class="meta">{label[0]} {UPDATED[lang]}</p>{f"<p class=draft>{label[1]}</p>" if show_draft else ""}{body}'
    return page(lang, f"{slug}.html", f"{title} · AstroDaily", title, inner)


def planet_page(lang, p):
    lab = LAB[lang]; l = L(lang); k = p["key"]
    link = lambda s: f'<a href="{l}/rashis/{s}.html">{SNAME[s][lang]}</a>'
    rows = [(lab["vedic"], escape(p["ved"] if lang == "en" else p["hi"])),
            (lab["day"], WEEKDAY[k][lang] if k in WEEKDAY else ""),
            (lab["rules"], ", ".join(link(s) for s in p["rules"]) if p["rules"] else lab["none"]),
            (lab["exalted"], link(p["exalt"]) if p["exalt"] else ""),
            (lab["debil"], link(p["debil"]) if p["debil"] else ""),
            (lab["dasha"], f"{p['dasha']} {lab['years']}"),
            (lab["signifies"], escape(p["sig"][lang]))]
    name = p[lang] if lang == "hi" else f"{p['en']} ({p['ved']})" if p["ved"] != p["en"] else p["en"]
    app = {"en": f"Your birth chart in AstroDaily shows where {p['en']} stood when you were born: its sign, its house and how strongly it is placed. When the {p['en']} dasha runs in your life ({p['dasha']} years), the app describes what that period tends to feel like.",
           "hi": f"AstroDaily में आपकी जन्म कुंडली दिखाती है कि आपके जन्म के समय {p['hi']} कहाँ था: उसकी राशि, उसका भाव और वह कितनी मज़बूती से बैठा है। जब आपके जीवन में {p['hi']} की दशा चलती है ({p['dasha']} वर्ष), तो ऐप बताता है कि वह अवधि कैसी महसूस हो सकती है।"}[lang]
    other = [q for q in PLANETS if q["key"] != k]
    rel = "".join(f'<a href="{l}/planets/{q["key"]}.html">{q[lang]}</a>' for q in other)
    title = {"en": f"{p['en']} in Vedic astrology: meaning, signs and dasha", "hi": f"वैदिक ज्योतिष में {p['hi']}: अर्थ, राशियाँ और दशा"}[lang]
    h1 = {"en": f"{p['en']} ({p['ved']}) in Vedic astrology" if p["ved"] != p["en"] else f"{p['en']} in Vedic astrology", "hi": f"वैदिक ज्योतिष में {p['hi']}"}[lang]
    body = f"<h1>{h1}</h1><p>{p['text'][lang]}</p>{facts(rows)}<h2>{lab['in_app']}</h2><p>{app}</p>{cta(lang)}<h2>{lab['related']}</h2><div class=related>{rel}</div><p class=note>{DISC[lang]}</p>"
    return page(lang, f"planets/{k}.html", title + " · AstroDaily", p["text"][lang][:155], body,
                crumbs=[("", lab["home"]), ("planets/", lab["planets"])])


def planets_index(lang):
    lab = LAB[lang]; l = L(lang)
    tiles = "".join(f'<a class="tile" href="{l}/planets/{p["key"]}.html"><b>{p[lang]}</b><span>{escape(p["sig"][lang].split(",")[0])}</span></a>' for p in PLANETS)
    body = f"<h1>{lab['planets_h']}</h1><p>{lab['planets_p']}</p><div class=tiles>{tiles}</div>{cta(lang)}<p class=note>{DISC[lang]}</p>"
    return page(lang, "planets/", lab["planets_h"] + " · AstroDaily", lab["planets_p"][:155], body, crumbs=[("", lab["home"])])


def sign_page(lang, s):
    lab = LAB[lang]; l = L(lang)
    ruler = f'<a href="{l}/planets/{s["ruler"]}.html">{PNAME[s["ruler"]][lang]}</a>'
    rows = [(lab["vedic"], escape(s["ved"] if lang == "en" else s["hi"])), (lab["ruler"], ruler), (lab["element"], ELEMENT[s["el"]][lang]),
            (lab["quality"], QUALITY[s["q"]][lang]), (lab["symbol"], s["sym"][lang]), (lab["sun_in"], s["sun" if lang == "en" else "sun_hi"])]
    i = SIGNS.index(s); prev, nxt = SIGNS[i - 1], SIGNS[(i + 1) % 12]
    title = {"en": f"{s['en']} ({s['ved']}) rashi in Vedic astrology: traits and ruler", "hi": f"वैदिक ज्योतिष में {s['hi']} राशि: स्वभाव और स्वामी"}[lang]
    h1 = {"en": f"{s['en']} ({s['ved']}) in Vedic astrology", "hi": f"वैदिक ज्योतिष में {s['hi']} राशि"}[lang]
    nav = f'<p class=related><a href="{l}/rashis/{prev["key"]}.html">← {lab["prev"]}: {prev[lang]}</a><a href="{l}/rashis/{nxt["key"]}.html">{lab["next"]}: {nxt[lang]} →</a></p>'
    body = f"<h1>{h1}</h1><p>{s['text'][lang]}</p><p>{lab['moon_here']}</p>{facts(rows)}{cta(lang)}{nav}<p class=note>{DISC[lang]}</p>"
    return page(lang, f"rashis/{s['key']}.html", title + " · AstroDaily", s["text"][lang][:155], body, crumbs=[("", lab["home"]), ("rashis/", lab["signs"])])


def signs_index(lang):
    lab = LAB[lang]; l = L(lang)
    tiles = "".join(f'<a class="tile" href="{l}/rashis/{s["key"]}.html"><b>{s["n"]}. {s[lang]}</b><span>{PNAME[s["ruler"]][lang]} · {ELEMENT[s["el"]][lang]}</span></a>' for s in SIGNS)
    body = f"<h1>{lab['signs_h']}</h1><p>{lab['signs_p']}</p><div class=tiles>{tiles}</div>{cta(lang)}<p class=note>{DISC[lang]}</p>"
    return page(lang, "rashis/", lab["signs_h"] + " · AstroDaily", lab["signs_p"][:155], body, crumbs=[("", lab["home"])])


def houses_table(lang):
    lab = LAB[lang]
    return f'<table class=t><tr><th>{lab["house"]}</th><th>{lab["means"]}</th></tr>' + "".join(f"<tr><td>{n}</td><td>{d[lang]}</td></tr>" for n, d in HOUSES) + "</table>"


def koota_table(lang):
    lab = LAB[lang]
    return (f'<table class=t><tr><th>{lab["koota"]}</th><th>{lab["pts"]}</th><th>{lab["looks"]}</th></tr>' +
            "".join(f"<tr><td>{(e if lang == 'en' else h)}</td><td>{n}</td><td>{d[lang]}</td></tr>" for e, h, n, d in KOOTA) +
            f'<tr><td><b>{"Total" if lang == "en" else "कुल"}</b></td><td><b>36</b></td><td></td></tr></table>')


def tithi_table(lang):
    lab = LAB[lang]
    return f'<table class=t><tr><th>#</th><th>{lab["tithi"]}</th></tr>' + "".join(f"<tr><td>{i}</td><td>{e if lang == 'en' else h}</td></tr>" for i, (e, h) in enumerate(TITHIS, 1)) + "</table>"


def nak_table(lang):
    lab = LAB[lang]
    return (f'<table class=t><tr><th>#</th><th>{lab["nak_name"]}</th><th>{lab["nak_lord"]}</th></tr>' +
            "".join(f"<tr><td>{i}</td><td>{e if lang == 'en' else h}</td><td>{PNAME[k][lang]}</td></tr>" for i, (e, h, k) in enumerate(NAKSHATRAS, 1)) + "</table>")


def guide_page(lang, g):
    lab = LAB[lang]; l = L(lang)
    out = [f"<h1>{g['title'][lang]}</h1><p class=lead>{g['intro'][lang]}</p>"]
    for h, b in g["sections"]:
        if b == "HOUSES": b = houses_table(lang)
        elif b == "KOOTA": b = koota_table(lang)
        elif b == "TITHI": b = tithi_table(lang)
        elif b == "NAK": b = nak_table(lang)
        else: b = b[lang]
        out.append(f"<h2>{h[lang]}</h2>{b.replace('{L}', l)}")
    out.append(f'<div class=faq><h2>{lab["faq"]}</h2>' + "".join(f"<h3>{q[lang]}</h3><p>{a[lang]}</p>" for q, a in g["faq"]) + "</div>")
    rel = "".join(f'<a href="{l}/{o["slug"]}.html">{o["name"][lang]}</a>' for o in GUIDES if o["slug"] != g["slug"])
    out.append(f"{cta(lang)}<h2>{lab['related']}</h2><div class=related>{rel}</div><p class=note>{DISC[lang]}</p>")
    ld = [{"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q[lang], "acceptedAnswer": {"@type": "Answer", "text": a[lang]}} for q, a in g["faq"]]}]
    return page(lang, f"{g['slug']}.html", g["title"][lang] + " · AstroDaily", g["desc"][lang], "".join(out), jsonld=ld,
                crumbs=[("", lab["home"]), ("guides/", lab["guides"])], wide=True)


def guides_index(lang):
    lab = LAB[lang]; l = L(lang)
    tiles = "".join(f'<a class="tile" href="{l}/{g["slug"]}.html"><b>{g["name"][lang]}</b><span>{escape(g["desc"][lang][:90])}…</span></a>' for g in GUIDES)
    body = f"<h1>{lab['guides_h']}</h1><p>{lab['guides_p']}</p><div class=tiles>{tiles}</div><p class=note>{DISC[lang]}</p>"
    return page(lang, "guides/", lab["guides_h"] + " · AstroDaily", lab["guides_p"], body, crumbs=[("", lab["home"])])


def relativize(path, text):
    """Make every site link relative to the page, so the pages also work opened as files or from a sub-folder.
    (404.html is left alone: a host serves it at any depth.)"""
    base = (OUT / path).parent

    def fix(m):
        target = m.group(2)
        fs = OUT / target.lstrip("/")
        if target.endswith("/"):
            fs = fs / "index.html"
        rel = os.path.relpath(fs, base).replace(os.sep, "/")
        return f'{m.group(1)}="{rel}"'

    return re.sub(r'\b(href|src)="(/[^"#?]*)"', fix, text)


def write(path, text):
    p = OUT / path
    p.parent.mkdir(parents=True, exist_ok=True)
    if path.endswith(".html") and path != "404.html":
        text = relativize(path, text)
    p.write_text(text, encoding="utf-8")


def main():
    write("assets/style.css", CSS)
    urls = []
    def emit(lang, path, text):
        write(f"{'hi/' if lang == 'hi' else ''}{path or ''}{'index.html' if path == '' or path.endswith('/') else ''}", text)
        urls.append(url(lang, path))
    for lang in ("en", "hi"):
        emit(lang, "", home(lang))
        for slug in ("privacy", "terms", "delete-account", "support"):
            emit(lang, f"{slug}.html", doc(lang, slug))
        emit(lang, "planets/", planets_index(lang))
        for p in PLANETS:
            emit(lang, f"planets/{p['key']}.html", planet_page(lang, p))
        emit(lang, "rashis/", signs_index(lang))
        for s in SIGNS:
            emit(lang, f"rashis/{s['key']}.html", sign_page(lang, s))
        emit(lang, "guides/", guides_index(lang))
        for g in GUIDES:
            emit(lang, f"{g['slug']}.html", guide_page(lang, g))
    nf = head("en", "404.html", "Page not found · AstroDaily", "Page not found", noindex=True) + '<main class="doc"><h1>Page not found</h1><p>That page does not exist. <a href="/">Go to the home page</a>.</p></main>' + foot("en")
    write("404.html", nf.replace("/hi/404.html", "/hi/"))
    write("robots.txt", f"User-agent: *\nAllow: /\nSitemap: {SITE}/sitemap.xml\n")
    write("sitemap.xml", '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + "".join(f"<url><loc>{u}</loc></url>\n" for u in urls) + "</urlset>\n")
    write("_headers", "/*\n  X-Content-Type-Options: nosniff\n  Referrer-Policy: strict-origin-when-cross-origin\n/assets/*\n  Cache-Control: public, max-age=86400\n")
    print(len(urls), "pages")


main()
