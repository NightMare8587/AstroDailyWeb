"""Reference pages: planets, signs, houses, nakshatras. Each text is {"en": ..., "hi": ...}.
General Vedic astrology knowledge written as tendencies, not predictions. The app's own reviewed readings are not copied here."""

def bi(en, hi):
    return {"en": en, "hi": hi}

WEEKDAY = {
    "sun": bi("Sunday", "रविवार"), "moon": bi("Monday", "सोमवार"), "mars": bi("Tuesday", "मंगलवार"),
    "mercury": bi("Wednesday", "बुधवार"), "jupiter": bi("Thursday", "गुरुवार"), "venus": bi("Friday", "शुक्रवार"),
    "saturn": bi("Saturday", "शनिवार"),
}

# key, English name, Vedic name, Hindi name, signs it rules (keys), exalted, debilitated, dasha years,
# what it signifies, a short description
PLANETS = [
 dict(key="sun", en="Sun", ved="Surya", hi="सूर्य", rules=["leo"], exalt="aries", debil="libra", dasha=6,
      sig=bi("the self, the soul, vitality, confidence, authority, leadership and the father", "स्वयं, आत्मा, जीवन-शक्ति, आत्मविश्वास, अधिकार, नेतृत्व और पिता"),
      text=bi("The Sun is the centre of the chart and the planet of identity. A strong Sun is read as clear purpose and steady confidence; a troubled one as a need to prove oneself or to find one's own direction.",
              "सूर्य कुंडली का केंद्र और पहचान का ग्रह है। मज़बूत सूर्य को स्पष्ट उद्देश्य और स्थिर आत्मविश्वास के रूप में पढ़ा जाता है; पीड़ित सूर्य को खुद को साबित करने की ज़रूरत या अपनी दिशा खोजने के रूप में।")),
 dict(key="moon", en="Moon", ved="Chandra", hi="चंद्र", rules=["cancer"], exalt="taurus", debil="scorpio", dasha=10,
      sig=bi("the mind, emotions, comfort, habits, the mother and the way you respond to people", "मन, भावनाएँ, सुख-सुविधा, आदतें, माता और लोगों के प्रति आपकी प्रतिक्रिया"),
      text=bi("The Moon is the most important planet in daily Vedic astrology. Your Moon sign (Rashi) and birth star (Nakshatra) are taken from where the Moon stood at birth, and the Moon's movement through the sky changes the tone of each day.",
              "दैनिक वैदिक ज्योतिष में चंद्र सबसे महत्वपूर्ण ग्रह है। आपकी चंद्र राशि और जन्म नक्षत्र जन्म के समय चंद्र की स्थिति से तय होते हैं, और आकाश में चंद्र की चाल हर दिन का स्वर बदलती है।")),
 dict(key="mars", en="Mars", ved="Mangala", hi="मंगल", rules=["aries", "scorpio"], exalt="capricorn", debil="cancer", dasha=7,
      sig=bi("energy, courage, drive, action, competition, siblings and property", "ऊर्जा, साहस, उत्साह, कर्म, प्रतिस्पर्धा, भाई-बहन और संपत्ति"),
      text=bi("Mars is the planet of effort and action. It gives the push to start and finish things; when it is strained, the same energy is read as impatience or conflict. Mars is also the planet behind Mangal Dosha, a chart factor that is looked at in matching.",
              "मंगल प्रयास और कर्म का ग्रह है। यह काम शुरू करने और पूरा करने का बल देता है; तनाव में होने पर वही ऊर्जा अधीरता या टकराव के रूप में पढ़ी जाती है। मंगल ही मंगल दोष वाला ग्रह है, जिसे मिलान में देखा जाता है।")),
 dict(key="mercury", en="Mercury", ved="Budha", hi="बुध", rules=["gemini", "virgo"], exalt="virgo", debil="pisces", dasha=17,
      sig=bi("intellect, speech, learning, trade, humour and everyday skills", "बुद्धि, वाणी, सीखना, व्यापार, हास्य और रोज़मर्रा के कौशल"),
      text=bi("Mercury is the planet of thinking and talking. It shows how you learn, explain, count and trade. Mercury is never far from the Sun in the sky, which is why the Sun-Mercury pairing (Budhaditya Yoga) is common.",
              "बुध सोचने और बोलने का ग्रह है। यह दिखाता है कि आप कैसे सीखते, समझाते, गिनते और व्यापार करते हैं। बुध आकाश में सूर्य से कभी दूर नहीं जाता, इसीलिए सूर्य-बुध का साथ (बुधादित्य योग) आम है।")),
 dict(key="jupiter", en="Jupiter", ved="Guru (Brihaspati)", hi="गुरु (बृहस्पति)", rules=["sagittarius", "pisces"], exalt="cancer", debil="capricorn", dasha=16,
      sig=bi("wisdom, teaching, growth, good fortune, faith, children and guidance", "ज्ञान, शिक्षा, वृद्धि, सौभाग्य, श्रद्धा, संतान और मार्गदर्शन"),
      text=bi("Jupiter is the great benefic, the planet of growth and good counsel. Where it sits in a chart is read as an area where help and learning tend to come more easily. Jupiter's pairing with the Moon forms Gajakesari Yoga.",
              "गुरु महान शुभ ग्रह है, वृद्धि और सुमति का ग्रह। कुंडली में जहाँ यह बैठता है उसे ऐसे क्षेत्र के रूप में पढ़ा जाता है जहाँ मदद और सीख अपेक्षाकृत आसानी से मिलती है। गुरु और चंद्र का संबंध गजकेसरी योग बनाता है।")),
 dict(key="venus", en="Venus", ved="Shukra", hi="शुक्र", rules=["taurus", "libra"], exalt="pisces", debil="virgo", dasha=20,
      sig=bi("love, relationships, beauty, art, comfort, pleasure and harmony", "प्रेम, रिश्ते, सौंदर्य, कला, सुख, आनंद और सामंजस्य"),
      text=bi("Venus is the planet of affection and enjoyment. In a chart it is read for how a person loves and what they find beautiful. In the love reading, Venus and the 7th house are the first things looked at.",
              "शुक्र स्नेह और आनंद का ग्रह है। कुंडली में इसे इस आधार पर पढ़ा जाता है कि व्यक्ति कैसे प्रेम करता है और उसे क्या सुंदर लगता है। प्रेम पठन में सबसे पहले शुक्र और सातवाँ भाव देखे जाते हैं।")),
 dict(key="saturn", en="Saturn", ved="Shani", hi="शनि", rules=["capricorn", "aquarius"], exalt="libra", debil="aries", dasha=19,
      sig=bi("discipline, responsibility, patience, hard work, delay and endurance", "अनुशासन, ज़िम्मेदारी, धैर्य, कड़ी मेहनत, देरी और सहनशीलता"),
      text=bi("Saturn is the planet of time and effort. It is read as slow, steady results that come from patience and discipline. Saturn's passage over the Moon sign is called Sade Sati, a phase of about seven and a half years that is often described as a time of testing and growing up.",
              "शनि समय और परिश्रम का ग्रह है। इसे धैर्य और अनुशासन से मिलने वाले धीमे, स्थिर परिणामों के रूप में पढ़ा जाता है। शनि का चंद्र राशि के ऊपर से गुज़रना साढ़ेसाती कहलाता है, लगभग साढ़े सात साल का चरण जिसे अक्सर परीक्षा और परिपक्वता का समय कहा जाता है।")),
 dict(key="rahu", en="Rahu", ved="Rahu", hi="राहु", rules=[], exalt=None, debil=None, dasha=18, shadow=True,
      sig=bi("ambition, desire, the unusual, foreign things, technology and sudden change", "महत्वाकांक्षा, इच्छा, असामान्य, विदेशी बातें, तकनीक और अचानक बदलाव"),
      text=bi("Rahu is the Moon's north node, a shadow planet: a point in the sky, not a body. It is read as hunger for more, for the new and the unfamiliar. Traditions differ on its sign of exaltation, so AstroDaily does not make a claim about it.",
              "राहु चंद्र का उत्तरी पात है, एक छाया ग्रह: आकाश का एक बिंदु, कोई पिंड नहीं। इसे और अधिक, नए और अपरिचित की भूख के रूप में पढ़ा जाता है। इसकी उच्च राशि पर परंपराओं में मतभेद है, इसलिए AstroDaily इस बारे में कोई दावा नहीं करता।")),
 dict(key="ketu", en="Ketu", ved="Ketu", hi="केतु", rules=[], exalt=None, debil=None, dasha=7, shadow=True,
      sig=bi("detachment, spirituality, insight, letting go and habits carried from the past", "वैराग्य, आध्यात्मिकता, अंतर्दृष्टि, छोड़ना और अतीत से चली आती आदतें"),
      text=bi("Ketu is the Moon's south node, always exactly opposite Rahu. It is read as the area where a person feels detached or already experienced. Together, the Rahu-Ketu axis is what Kaal Sarp Dosha is based on.",
              "केतु चंद्र का दक्षिणी पात है, हमेशा राहु के ठीक सामने। इसे उस क्षेत्र के रूप में पढ़ा जाता है जहाँ व्यक्ति विरक्त या पहले से अनुभवी महसूस करता है। राहु-केतु की धुरी पर ही कालसर्प दोष आधारित है।")),
]

# key, English, Vedic, Hindi, ruler (planet key), element, quality, symbol, Sun enters about, description
ELEMENT = {"fire": bi("fire", "अग्नि"), "earth": bi("earth", "पृथ्वी"), "air": bi("air", "वायु"), "water": bi("water", "जल")}
QUALITY = {"movable": bi("movable", "चर"), "fixed": bi("fixed", "स्थिर"), "dual": bi("dual", "द्विस्वभाव")}

SIGNS = [
 dict(key="aries", n=1, en="Aries", ved="Mesha", hi="मेष", ruler="mars", el="fire", q="movable", sym=bi("the ram", "मेढ़ा"), sun="about 14 April", sun_hi="लगभग 14 अप्रैल",
      text=bi("Direct, energetic and quick to start. People with an Aries Moon are described as learning by doing, with a need to watch impatience.",
              "सीधे, ऊर्जावान और जल्दी शुरू करने वाले। मेष चंद्र वालों को करके सीखने वाला बताया जाता है, जिन्हें अधीरता पर नज़र रखनी होती है।")),
 dict(key="taurus", n=2, en="Taurus", ved="Vrishabha", hi="वृषभ", ruler="venus", el="earth", q="fixed", sym=bi("the bull", "बैल"), sun="about 15 May", sun_hi="लगभग 15 मई",
      text=bi("Steady, patient and fond of comfort and beauty. Slow to change, and sometimes stubborn once the mind is made up.",
              "स्थिर, धैर्यवान और सुख-सुविधा व सौंदर्य के प्रेमी। बदलने में धीमे, और मन बन जाने पर कभी-कभी ज़िद्दी।")),
 dict(key="gemini", n=3, en="Gemini", ved="Mithuna", hi="मिथुन", ruler="mercury", el="air", q="dual", sym=bi("the twins", "जुड़वाँ"), sun="about 15 June", sun_hi="लगभग 15 जून",
      text=bi("Curious, talkative and quick to learn. Adaptable and good with words, with a tendency to spread attention thin.",
              "जिज्ञासु, बातूनी और जल्दी सीखने वाले। अनुकूलनशील और शब्दों में कुशल, पर ध्यान बिखेर देने की प्रवृत्ति।")),
 dict(key="cancer", n=4, en="Cancer", ved="Karka", hi="कर्क", ruler="moon", el="water", q="movable", sym=bi("the crab", "केकड़ा"), sun="about 16 July", sun_hi="लगभग 16 जुलाई",
      text=bi("Caring, protective and deeply attached to home and family. Feelings run strong and moods can shift with the Moon.",
              "देखभाल करने वाले, रक्षक और घर-परिवार से गहरे जुड़े। भावनाएँ प्रबल होती हैं और मन चंद्र के साथ बदल सकता है।")),
 dict(key="leo", n=5, en="Leo", ved="Simha", hi="सिंह", ruler="sun", el="fire", q="fixed", sym=bi("the lion", "सिंह"), sun="about 17 August", sun_hi="लगभग 17 अगस्त",
      text=bi("Warm, proud and generous. Likes to lead and to be recognised, and does best when appreciated.",
              "गर्मजोशी वाले, गर्वीले और उदार। नेतृत्व करना और पहचाना जाना पसंद करते हैं, और सराहना मिलने पर सबसे अच्छा करते हैं।")),
 dict(key="virgo", n=6, en="Virgo", ved="Kanya", hi="कन्या", ruler="mercury", el="earth", q="dual", sym=bi("the maiden", "कन्या"), sun="about 17 September", sun_hi="लगभग 17 सितंबर",
      text=bi("Careful, practical and service-minded, with an eye for detail. Can be hard on themselves and others.",
              "सावधान, व्यावहारिक और सेवा-भाव वाले, बारीकियों पर नज़र रखने वाले। खुद पर और दूसरों पर सख़्त हो सकते हैं।")),
 dict(key="libra", n=7, en="Libra", ved="Tula", hi="तुला", ruler="venus", el="air", q="movable", sym=bi("the scales", "तराज़ू"), sun="about 17 October", sun_hi="लगभग 17 अक्टूबर",
      text=bi("Fair-minded, sociable and drawn to balance and harmony. Weighs things up, and can hesitate before deciding.",
              "न्यायप्रिय, मिलनसार और संतुलन व सामंजस्य की ओर खिंचे हुए। हर बात तौलते हैं, और निर्णय से पहले हिचक सकते हैं।")),
 dict(key="scorpio", n=8, en="Scorpio", ved="Vrishchika", hi="वृश्चिक", ruler="mars", el="water", q="fixed", sym=bi("the scorpion", "बिच्छू"), sun="about 16 November", sun_hi="लगभग 16 नवंबर",
      text=bi("Intense, private and determined. Feels deeply and can hold on to hurts, with great staying power.",
              "तीव्र, निजी और दृढ़ निश्चयी। गहराई से महसूस करते हैं और चोटों को पकड़े रह सकते हैं, पर टिके रहने की ताक़त बहुत होती है।")),
 dict(key="sagittarius", n=9, en="Sagittarius", ved="Dhanu", hi="धनु", ruler="jupiter", el="fire", q="dual", sym=bi("the archer", "धनुर्धर"), sun="about 16 December", sun_hi="लगभग 16 दिसंबर",
      text=bi("Optimistic, philosophical and fond of freedom and learning. Honest to the point of bluntness.",
              "आशावादी, दार्शनिक और स्वतंत्रता व सीखने के प्रेमी। इतने ईमानदार कि कभी-कभी रूखे लग सकते हैं।")),
 dict(key="capricorn", n=10, en="Capricorn", ved="Makara", hi="मकर", ruler="saturn", el="earth", q="movable", sym=bi("the sea-goat", "मकर (समुद्री बकरी)"), sun="about 14 January", sun_hi="लगभग 14 जनवरी",
      text=bi("Disciplined, ambitious and patient, a steady builder. Can be too serious and slow to relax.",
              "अनुशासित, महत्वाकांक्षी और धैर्यवान, स्थिर निर्माता। ज़्यादा गंभीर हो सकते हैं और आराम करने में धीमे।")),
 dict(key="aquarius", n=11, en="Aquarius", ved="Kumbha", hi="कुंभ", ruler="saturn", el="air", q="fixed", sym=bi("the water-bearer", "घड़ा लिए पुरुष"), sun="about 13 February", sun_hi="लगभग 13 फ़रवरी",
      text=bi("Independent, inventive and community-minded. Thinks differently, and can seem detached.",
              "स्वतंत्र, आविष्कारशील और समाज के बारे में सोचने वाले। अलग ढंग से सोचते हैं, और कभी अलग-थलग लग सकते हैं।")),
 dict(key="pisces", n=12, en="Pisces", ved="Meena", hi="मीन", ruler="jupiter", el="water", q="dual", sym=bi("the fish", "मछलियाँ"), sun="about 14 March", sun_hi="लगभग 14 मार्च",
      text=bi("Gentle, intuitive and imaginative. Compassionate, and can drift into dreams when the world feels too sharp.",
              "कोमल, सहज-बोध वाले और कल्पनाशील। करुणामय, और दुनिया बहुत तीखी लगने पर सपनों में खो सकते हैं।")),
]

HOUSES = [
 (1, bi("Self, body, personality and the start of everything (the Lagna).", "स्वयं, शरीर, व्यक्तित्व और हर चीज़ की शुरुआत (लग्न)।")),
 (2, bi("Money you hold, family, speech and food.", "आपके पास का धन, परिवार, वाणी और भोजन।")),
 (3, bi("Courage, effort, siblings, short journeys and communication.", "साहस, प्रयास, भाई-बहन, छोटी यात्राएँ और संवाद।")),
 (4, bi("Home, mother, inner peace, property and vehicles.", "घर, माता, मन की शांति, संपत्ति और वाहन।")),
 (5, bi("Children, creativity, education, romance and past good deeds.", "संतान, रचनात्मकता, शिक्षा, प्रेम और पूर्व पुण्य।")),
 (6, bi("Daily work, service, health routines, debts and obstacles.", "रोज़ का काम, सेवा, स्वास्थ्य की दिनचर्या, कर्ज़ और बाधाएँ।")),
 (7, bi("Marriage, partnerships and one-to-one relationships.", "विवाह, साझेदारी और आमने-सामने के रिश्ते।")),
 (8, bi("Change, the hidden, shared resources and sudden events.", "परिवर्तन, गुप्त बातें, साझा संसाधन और अचानक घटनाएँ।")),
 (9, bi("Fortune, higher learning, belief, teachers and the father.", "भाग्य, उच्च शिक्षा, आस्था, गुरु और पिता।")),
 (10, bi("Career, status, public life and responsibility.", "करियर, प्रतिष्ठा, सार्वजनिक जीवन और ज़िम्मेदारी।")),
 (11, bi("Gains, friends, networks and the fulfilment of wishes.", "लाभ, मित्र, संपर्क और इच्छाओं की पूर्ति।")),
 (12, bi("Rest, expenses, distant places, solitude and letting go.", "विश्राम, खर्च, दूर के स्थान, एकांत और छोड़ना।")),
]

NAKSHATRAS = [  # English, Hindi, lord (planet key)
 ("Ashwini", "अश्विनी", "ketu"), ("Bharani", "भरणी", "venus"), ("Krittika", "कृत्तिका", "sun"), ("Rohini", "रोहिणी", "moon"),
 ("Mrigashira", "मृगशिरा", "mars"), ("Ardra", "आर्द्रा", "rahu"), ("Punarvasu", "पुनर्वसु", "jupiter"), ("Pushya", "पुष्य", "saturn"),
 ("Ashlesha", "आश्लेषा", "mercury"), ("Magha", "मघा", "ketu"), ("Purva Phalguni", "पूर्वा फाल्गुनी", "venus"), ("Uttara Phalguni", "उत्तरा फाल्गुनी", "sun"),
 ("Hasta", "हस्त", "moon"), ("Chitra", "चित्रा", "mars"), ("Swati", "स्वाति", "rahu"), ("Vishakha", "विशाखा", "jupiter"),
 ("Anuradha", "अनुराधा", "saturn"), ("Jyeshtha", "ज्येष्ठा", "mercury"), ("Mula", "मूल", "ketu"), ("Purva Ashadha", "पूर्वाषाढ़ा", "venus"),
 ("Uttara Ashadha", "उत्तराषाढ़ा", "sun"), ("Shravana", "श्रवण", "moon"), ("Dhanishta", "धनिष्ठा", "mars"), ("Shatabhisha", "शतभिषा", "rahu"),
 ("Purva Bhadrapada", "पूर्वाभाद्रपद", "jupiter"), ("Uttara Bhadrapada", "उत्तराभाद्रपद", "saturn"), ("Revati", "रेवती", "mercury"),
]

TITHIS = [("Pratipada", "प्रतिपदा"), ("Dwitiya", "द्वितीया"), ("Tritiya", "तृतीया"), ("Chaturthi", "चतुर्थी"), ("Panchami", "पंचमी"), ("Shashthi", "षष्ठी"),
          ("Saptami", "सप्तमी"), ("Ashtami", "अष्टमी"), ("Navami", "नवमी"), ("Dashami", "दशमी"), ("Ekadashi", "एकादशी"), ("Dwadashi", "द्वादशी"),
          ("Trayodashi", "त्रयोदशी"), ("Chaturdashi", "चतुर्दशी"), ("Purnima (full moon) or Amavasya (new moon)", "पूर्णिमा या अमावस्या")]
