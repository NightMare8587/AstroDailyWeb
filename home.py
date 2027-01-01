"""The home page: its words (English and Hindi) and its sections. Dhruv first, then the day, the sky and the Kundli."""
from html import escape
from math import cos, pi, sin

# The times are one real December day in Delhi: daylight 7:10 to 17:30, split into eight equal parts (Choghadiya).
W = {
 "en": dict(
  h1="Ask Dhruv<br>about your day.", lead="Dhruv is an AI astrologer who reads your Kundli and answers in plain English or Hindi.",
  cta="Get your first answer free", sm="For Android, on Google Play. No ads.",
  q="Is today a good day to start something new?",
  a="Good times today are <b>7:10 to 8:28</b> and <b>4:12 to 5:30</b>. Go easy from 1:37 to 2:55, that’s Rahu Kaal.",
  ask_h="Ask the way you’d ask a friend", ask_p="Tap a question to see the kind of answer you get.", ask_label="Questions you can ask", role="AI astrologer", ex="Example", more="Read the privacy policy", eg="Example answers from the app",
  chats=[("Is today a good muhurat for me?", "Your day score is 3 out of 5, a balanced day. It suits steady, practical work more than a big new project.<br><br>If you need to plan something, use 7:10 to 8:28 or 4:12 to 5:30, and go easy during Rahu Kaal, 1:37 to 2:55."),
         ("What is Shani doing in my chart?", "When you were born, Shani was in Taurus, in your seventh house, the place of partnership and close relationships. It is a steady placement, and Sade Sati is not running for you.<br><br>This can bring steadiness and patience to your relationships and shared work."),
         ("What should I go easy on today?", "The Sun is in the part of your chart about home, family and peace of mind. Go slowly there and plan before you act.<br><br>The Moon helps your work and your name today, so give that your best hours.")],
  day_h="Know which hours to use,<br>and which to skip", day_p="Vedic astrology splits daylight into eight parts. AstroDaily works them out for your city, every day.",
  good="Good time", easy="Rahu Kaal, go easy", rise="Sunrise", set="Sunset", day_eg="Example: a December day in Delhi",
  hours=["7:10 to 8:28", "1:37 to 2:55", "4:12 to 5:30"],
  sky_h="See where the planets are right now", sky_p="Turn the sky in 3D and tap a planet. In the app, Dhruv tells you what it means in your chart.", sky_b="Open the 3D sky", sky_t="3D view of the planets today", sky_alt="The planets around the Sun, as shown in AstroDaily",
  credit="Planet textures", credit2="resized",
  chart_h="Your Kundli, in words you understand", chart_alt="The birth chart screen of AstroDaily, with the Lagna and the planets explained",
  chart_l=[("What each planet means for you", "Its sign, its house and the part of life it touches."), ("Which period you are in", "Your current dasha, and what it tends to feel like."), ("No birth time? Start anyway", "Add it later to open the full chart.")],
  faq_h="Questions", end_h="What would you ask Dhruv?",
  faq=[("Is Dhruv a real person?", "No. Dhruv is an AI astrologer. The app works out your chart first, then Dhruv explains it in plain words."),
       ("Is it free?", "The app is free to download and use. Free, you get the first good date for your question, and you can ask Dhruv 3 questions on the first day and then 1 a day. Premium opens more. You see the price before you pay, and you can cancel any time."),
       ("Can I ask in Hindi?", "Yes. The whole app works in Hindi and English, and Dhruv answers in both."),
       ("What happens to my birth details?", "They are used to work out your chart. To write an answer, your messages go to Google’s Gemini with a short summary of your chart, your day and your city, and the names you gave any people you saved. Your own name, email, birth date and birth time are not added. You can delete your account at any time."),
       ("Is there an iPhone app?", "Not yet. AstroDaily is on Android.")]),
 "hi": dict(
  h1="अपने दिन के बारे में<br>ध्रुव से पूछें।", lead="ध्रुव एक AI ज्योतिषी है, जो आपकी कुंडली देखकर आसान हिन्दी या अंग्रेज़ी में जवाब देता है।",
  cta="पहला जवाब मुफ़्त पाएँ", sm="Android के लिए, Google Play पर। कोई विज्ञापन नहीं।",
  q="क्या आज कुछ नया शुरू करना ठीक है?",
  a="आज के शुभ समय हैं <b>7:10 से 8:28</b> और <b>4:12 से 5:30</b>। 1:37 से 2:55 तक राहु काल है, तब थोड़ा रुकें।",
  ask_h="वैसे पूछें, जैसे किसी दोस्त से पूछते हैं", ask_p="किसी सवाल पर टैप करें और देखें कि जवाब कैसा होता है।", ask_label="आप ये सवाल पूछ सकते हैं", role="AI ज्योतिषी", ex="उदाहरण", more="गोपनीयता नीति पढ़ें", eg="ऐप के जवाबों के उदाहरण",
  chats=[("क्या आज मेरे लिए अच्छा मुहूर्त है?", "आपके दिन का स्कोर 5 में से 3 है, यानी संतुलित दिन। आज कोई बड़ा नया काम शुरू करने से बेहतर है रोज़ के काम टिककर करना।<br><br>कुछ तय करना हो तो 7:10 से 8:28 या 4:12 से 5:30 का समय लें। 1:37 से 2:55 तक राहु काल है, तब थोड़ा रुकें।"),
         ("शनि का मुझ पर क्या असर है?", "आपके जन्म के समय शनि वृषभ राशि में, आपके सातवें घर में था। यह साझेदारी और रिश्तों का स्थान है। यह एक स्थिर स्थिति है, और आप पर साढ़े साती नहीं चल रही।<br><br>यह रिश्तों और साझे कामों में स्थिरता और धैर्य की ओर ले जाती है।"),
         ("आज किस बात में संभलकर चलूँ?", "सूर्य आपकी कुंडली में घर, परिवार और मन की शांति वाले हिस्से में है। वहाँ धीरे चलें और सोचकर कदम उठाएँ।<br><br>चंद्र आज आपके काम और नाम का साथ दे रहा है, इसलिए अपना सबसे अच्छा समय उसी को दें।")],
  day_h="कौन-सा समय अच्छा है,<br>और कब रुकना है", day_p="वैदिक ज्योतिष दिन के उजाले को आठ हिस्सों में बाँटता है। AstroDaily हर दिन आपके शहर के लिए इन्हें निकालता है।",
  good="शुभ समय", easy="राहु काल, थोड़ा रुकें", rise="सूर्योदय", set="सूर्यास्त", day_eg="उदाहरण: दिसंबर का एक दिन, दिल्ली",
  hours=["7:10 से 8:28", "1:37 से 2:55", "4:12 से 5:30"],
  sky_h="देखें, ग्रह अभी कहाँ हैं", sky_p="आकाश को 3D में घुमाएँ और किसी ग्रह पर टैप करें। ऐप में ध्रुव बताता है कि आपकी कुंडली में उसका क्या मतलब है।", sky_b="3D आकाश खोलें", sky_t="आज के ग्रहों का 3D दृश्य", sky_alt="सूर्य के चारों ओर ग्रह, जैसे AstroDaily में दिखते हैं",
  credit="ग्रहों के चित्र", credit2="आकार छोटा किया गया",
  chart_h="आपकी कुंडली, आसान शब्दों में", chart_alt="AstroDaily की जन्म कुंडली स्क्रीन, लग्न और ग्रहों के अर्थ के साथ",
  chart_l=[("हर ग्रह का आपके लिए मतलब", "उसकी राशि, उसका भाव और जीवन का वह हिस्सा जिसे वह छूता है।"), ("आपकी अभी की दशा", "कौन-सी दशा चल रही है, और वह कैसी महसूस हो सकती है।"), ("जन्म समय नहीं पता? फिर भी शुरू करें", "पूरी कुंडली खोलने के लिए बाद में जोड़ दें।")],
  faq_h="सवाल", end_h="आप ध्रुव से क्या पूछेंगे?",
  faq=[("क्या ध्रुव असली व्यक्ति है?", "नहीं। ध्रुव एक AI ज्योतिषी है। ऐप पहले आपकी कुंडली निकालता है, फिर ध्रुव उसे आसान शब्दों में समझाता है।"),
       ("क्या यह मुफ़्त है?", "ऐप डाउनलोड और इस्तेमाल करना मुफ़्त है। मुफ़्त में आपके सवाल की पहली अच्छी तारीख मिलती है, और ध्रुव से पहले दिन 3 सवाल, फिर रोज़ 1 सवाल पूछ सकते हैं। प्रीमियम से और भी खुलता है। भुगतान से पहले कीमत दिखती है, और आप कभी भी रद्द कर सकते हैं।"),
       ("क्या मैं हिन्दी में पूछ सकता/सकती हूँ?", "हाँ। पूरा ऐप हिन्दी और अंग्रेज़ी में चलता है, और ध्रुव दोनों में जवाब देता है।"),
       ("मेरी जन्म जानकारी का क्या होता है?", "उससे आपकी कुंडली निकाली जाती है। जवाब लिखने के लिए आपके संदेश Google के Gemini को जाते हैं, साथ में आपकी कुंडली, दिन और शहर का छोटा सार, और सहेजे गए लोगों के वे नाम जो आपने रखे हैं। आपका अपना नाम, ईमेल, जन्म तिथि और जन्म समय इसमें नहीं जोड़े जाते। आप कभी भी अपना खाता हटा सकते हैं।"),
       ("क्या iPhone ऐप है?", "अभी नहीं। AstroDaily Android पर है।")]),
}


def home_faq(lang):
    return W[lang]["faq"]


def _pt(t):  # a place on the Sun's path, 0 = sunrise, 1 = sunset
    return 600 - 560 * cos(pi * t), 360 - 320 * sin(pi * t)


def _seg(a, b, cls):
    (x1, y1), (x2, y2) = _pt(a), _pt(b)
    return f'<path class="{cls}" d="M{x1:.1f} {y1:.1f}A560 320 0 0 1 {x2:.1f} {y2:.1f}"/>'


def _day(w):
    ticks = "".join('<circle class="tick" cx="{:.1f}" cy="{:.1f}" r="5"/>'.format(*_pt(k / 8)) for k in range(9))
    sx, sy = _pt(.375)
    svg = (f'<svg class="path" viewBox="0 0 1200 380" aria-hidden="true">{_seg(0, 1, "base")}{ticks}{_seg(0, .125, "ok")}{_seg(.625, .75, "no")}{_seg(.875, 1, "ok")}'
           f'<circle class="sun" cx="{sx:.1f}" cy="{sy:.1f}" r="30"/></svg>')
    names = [w["good"], w["easy"], w["good"]]
    items = "".join(f'<li class="h{i}"><b>{h}</b><span>{n}</span></li>' for i, (h, n) in enumerate(zip(w["hours"], names), 1))
    return f'<div class="sunpath">{svg}<ul class="hours">{items}</ul></div>'


def home_body(lang, play):
    w = W[lang]
    cta = lambda: f'<a class="btn" href="{play}" rel="noopener">{w["cta"]}</a>'
    tabs = "".join(f'<button type="button" data-chat="{i}" aria-pressed="{"true" if i == 0 else "false"}">{q}</button>' for i, (q, _) in enumerate(w["chats"]))
    chats = "".join(f'<div class="turn{"" if i else " on"}"><p class="me">{q}</p><p class="dh">{a}</p></div>' for i, (q, a) in enumerate(w["chats"]))
    points = "".join(f"<li><b>{a}</b><span>{b}</span></li>" for a, b in w["chart_l"])
    privacy = f' <a href="{"/hi" if lang == "hi" else ""}/privacy.html">{w["more"]}</a>'
    faq = "".join(f"<details{' open' if i == 0 else ''}><summary>{escape(q)}</summary><p>{escape(a)}{privacy if i == 3 else ''}</p></details>" for i, (q, a) in enumerate(w["faq"]))
    return f"""<script>document.documentElement.className='js'</script><main class="home">
<section class="hero"><div class="wrap"><div class="say"><h1>{w['h1']}</h1><p class="lead">{w['lead']}</p>{cta()}<p class="sm">{w['sm']}</p></div>
<div class="proof"><div class="arch"><img src="/assets/dhruv.svg" alt="" width="620" height="620"></div><p class="bub q">{w['q']}</p><p class="bub a"><small>{w['ex']}</small>{w['a']}</p></div></div></section>
<section class="ask"><div class="wrap"><div><h2>{w['ask_h']}</h2><p class="intro">{w['ask_p']}</p><div class="tabs" role="group" aria-label="{w['ask_label']}">{tabs}</div></div>
<div class="chat"><div class="who"><img src="/assets/dhruv.svg" alt="" width="48" height="48"><span><b>{'ध्रुव' if lang == 'hi' else 'Dhruv'}</b>{w['role']}</span></div><div class="turns" aria-live="polite">{chats}</div><p class="eg">{w['eg']}</p></div></div></section>
<section class="day"><div class="wrap"><h2>{w['day_h']}</h2><p class="intro">{w['day_p']}</p>{_day(w)}<div class="ends"><span>{w['rise']} 7:10</span><span class="mid">{w['day_eg']}</span><span>{w['set']} 5:30</span></div></div></section>
<section class="sky"><div class="wrap"><h2>{w['sky_h']}</h2><p class="intro">{w['sky_p']}</p>
<div class="stage" data-title="{w['sky_t']}"><img src="/assets/sky.jpg" alt="{w['sky_alt']}" width="1200" height="640" loading="lazy"><a class="btn light" href="/sky/view.html">{w['sky_b']}</a></div>
<p class="credit">{w['credit']}: <a href="https://www.solarsystemscope.com/textures/" rel="noopener">Solar System Scope</a>, <a href="https://creativecommons.org/licenses/by/4.0/" rel="noopener">CC BY 4.0</a> ({w['credit2']}).</p></div></section>
<section class="kundli"><div class="wrap"><div class="shot"><img src="/assets/chart.jpg" alt="{w['chart_alt']}" width="720" height="1297" loading="lazy"></div><div><h2>{w['chart_h']}</h2><ul class="points">{points}</ul></div></div></section>
<section class="qa"><div class="wrap"><h2>{w['faq_h']}</h2><div class="list">{faq}</div></div></section>
<section class="end" id="get"><div class="wrap"><img src="/assets/dhruv.svg" alt="" width="120" height="120" loading="lazy"><h2>{w['end_h']}</h2>{cta()}<p class="sm">{w['sm']}</p></div></section>
</main>
<script>(function(){{
var tabs=[].slice.call(document.querySelectorAll('[data-chat]')),turns=document.querySelectorAll('.turn');
tabs.forEach(function(b,i){{b.onclick=function(){{tabs.forEach(function(x,j){{x.setAttribute('aria-pressed',String(i===j));turns[j].classList.toggle('on',i===j)}})}}}});
var st=document.querySelector('.stage'),go=st.querySelector('.btn');
go.onclick=function(e){{e.preventDefault();if(st.querySelector('iframe'))return;var f=document.createElement('iframe');f.title=st.dataset.title;f.src=go.href;
f.onload=function(){{try{{var v=f.contentWindow;v.SolarBridge={{postMessage:function(m){{var t=JSON.parse(m).type;if(t==='ask'||t==='premium')document.getElementById('get').scrollIntoView()}}}};v.solarApp.configure({{language:'{lang}',premium:false}})}}catch(e){{}}st.classList.add('on');f.focus()}};
go.setAttribute('aria-busy','true');st.appendChild(f)}};
}})();</script>
"""
