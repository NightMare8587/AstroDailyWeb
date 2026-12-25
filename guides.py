"""Guide pages. Each guide: slug, short name, title, meta description, intro, sections [(h2, html)], faq [(q, a)]; every text {"en","hi"}."""
from content import bi

DISC = bi("AstroDaily is for guidance and reflection. Astrology is a tradition, not a science, and nothing here is medical, legal, financial or mental-health advice.",
          "AstroDaily मार्गदर्शन और चिंतन के लिए है। ज्योतिष एक परंपरा है, विज्ञान नहीं, और यहाँ कुछ भी चिकित्सा, कानूनी, वित्तीय या मानसिक स्वास्थ्य की सलाह नहीं है।")

GUIDES = [
 dict(slug="daily-horoscope", name=bi("Daily horoscope", "दैनिक राशिफल"),
  title=bi("Daily Vedic horoscope: your Moon sign, score and planet cards", "दैनिक वैदिक राशिफल: आपकी चंद्र राशि, स्कोर और ग्रह कार्ड"),
  desc=bi("How AstroDaily's daily horoscope works: a score out of 5 for career, money, relationships, health and learning, a written horoscope and a card for each planet.",
          "AstroDaily का दैनिक राशिफल कैसे काम करता है: करियर, धन, रिश्ते, स्वास्थ्य और पढ़ाई का 5 में से स्कोर, लिखा हुआ राशिफल और हर ग्रह का कार्ड।"),
  intro=bi("The Today screen gives you one calm page for your day, worked out from the Moon's position and your own chart.",
           "आज की स्क्रीन आपके दिन के लिए एक शांत पन्ना देती है, जो चंद्र की स्थिति और आपकी अपनी कुंडली से निकाला जाता है।"),
  sections=[
   (bi("What is on the Today screen", "आज की स्क्रीन पर क्या है"), bi(
     "<ul><li><b>A score out of 5</b> for the day, and one for each of five areas: career, money, relationships, health and energy, and mind and learning.</li><li><b>A written horoscope</b> in plain words, in English or Hindi. It is written from facts the app has worked out about your chart and the day; the AI writes only the wording.</li><li><b>A card for each planet</b> that matters today, with what it may mean for you.</li><li><b>Better and easier times</b> of the day for your city.</li><li><b>Tomorrow</b> is one tap away.</li></ul>",
     "<ul><li><b>दिन का 5 में से स्कोर</b>, और पाँच क्षेत्रों में से हर एक का: करियर, धन, रिश्ते, स्वास्थ्य और ऊर्जा, तथा मन और पढ़ाई।</li><li><b>लिखा हुआ राशिफल</b> सरल शब्दों में, हिन्दी या अंग्रेज़ी में। यह उन तथ्यों से लिखा जाता है जो ऐप ने आपकी कुंडली और दिन के बारे में निकाले हैं; AI केवल शब्द लिखता है।</li><li><b>हर उस ग्रह का कार्ड</b> जो आज मायने रखता है, कि वह आपके लिए क्या अर्थ रख सकता है।</li><li><b>दिन के बेहतर और आसान समय</b> आपके शहर के लिए।</li><li><b>कल</b> एक टैप दूर है।</li></ul>")),
   (bi("Moon sign or full chart", "चंद्र राशि या पूरी कुंडली"), bi(
     "<p>If you only give a Moon sign, the day is worked out from the Moon and that sign. If you add your birth date, time and place, the app builds your full chart and the day becomes personal: your Lagna, your houses and your running period (dasha) all come into it.</p>",
     "<p>यदि आप केवल चंद्र राशि बताते हैं, तो दिन चंद्र और उसी राशि से निकाला जाता है। यदि आप जन्म तिथि, समय और स्थान जोड़ते हैं, तो ऐप आपकी पूरी कुंडली बनाता है और दिन व्यक्तिगत हो जाता है: आपका लग्न, आपके भाव और आपकी चल रही दशा सब इसमें आते हैं।</p>")),
   (bi("Free and Premium", "मुफ़्त और प्रीमियम"), bi(
     "<p>The score, the area bars and the opening of the written horoscope are free, along with one planet card. Premium opens the whole written horoscope, every planet card, the better and easier times, and the calendar beyond tomorrow.</p>",
     "<p>स्कोर, क्षेत्रों की पट्टियाँ और लिखे राशिफल की शुरुआत मुफ़्त हैं, साथ में एक ग्रह कार्ड। प्रीमियम में पूरा लिखा राशिफल, हर ग्रह कार्ड, बेहतर और आसान समय, और कल के बाद का कैलेंडर खुलता है।</p>")),
  ],
  faq=[(bi("Is the daily horoscope based on my Sun sign?", "क्या दैनिक राशिफल मेरी सूर्य राशि पर आधारित है?"),
        bi("No. Vedic astrology uses your Moon sign (Rashi), taken from where the Moon was at your birth, and the AstroDaily horoscope follows that.", "नहीं। वैदिक ज्योतिष आपकी चंद्र राशि का उपयोग करता है, जो आपके जन्म के समय चंद्र की स्थिति से तय होती है, और AstroDaily का राशिफल उसी का अनुसरण करता है।")),
       (bi("Is it available in Hindi?", "क्या यह हिन्दी में उपलब्ध है?"),
        bi("Yes. The whole app, including the written horoscope and planet cards, works in English and Hindi.", "हाँ। पूरा ऐप, लिखे राशिफल और ग्रह कार्ड सहित, हिन्दी और अंग्रेज़ी में काम करता है।")),
       (bi("Can the horoscope be wrong?", "क्या राशिफल गलत हो सकता है?"),
        bi("Yes. It is guidance based on tradition, and the rules are still being checked by a Jyotish reviewer. Use it to reflect, not to decide big things.", "हाँ। यह परंपरा पर आधारित मार्गदर्शन है, और नियमों की जाँच अभी एक ज्योतिष समीक्षक कर रहे हैं। इसे सोचने के लिए इस्तेमाल करें, बड़े फ़ैसलों के लिए नहीं।"))]),

 dict(slug="birth-chart", name=bi("Birth chart (Kundli)", "जन्म कुंडली"),
  title=bi("Birth chart (Kundli): houses, Lagna, dasha and divisional charts", "जन्म कुंडली: भाव, लग्न, दशा और विभागीय कुंडलियाँ"),
  desc=bi("What a Vedic birth chart (Kundli) shows: Lagna, the 12 houses, planets in signs, the Vimshottari dasha and the Moon, Navamsa, Saptamsa and Dashamsa charts.",
          "वैदिक जन्म कुंडली क्या दिखाती है: लग्न, 12 भाव, राशियों में ग्रह, विंशोत्तरी दशा और चंद्र, नवांश, सप्तांश व दशांश कुंडलियाँ।"),
  intro=bi("A Kundli is a map of the sky at the moment and place you were born. AstroDaily works it out from your birth date, time and place and explains it in plain language.",
           "कुंडली आपके जन्म के क्षण और स्थान पर आकाश का नक्शा है। AstroDaily इसे आपकी जन्म तिथि, समय और स्थान से निकालता है और सरल भाषा में समझाता है।"),
  sections=[
   (bi("What you see in your chart", "आपकी कुंडली में क्या दिखता है"), bi(
     "<ul><li><b>Lagna (ascendant):</b> the sign rising on the eastern horizon at birth. It becomes the 1st house.</li><li><b>Rashi (Moon sign):</b> the sign the Moon was in.</li><li><b>Planets:</b> the nine planets (Sun to Ketu), each in a sign and a house, with a short meaning for that position.</li><li><b>Strength and aspects:</b> a simple guide to how strongly placed each planet is, and which houses it looks at.</li><li><b>Yogas and doshas:</b> combinations found in the chart (see <a href=\"{L}/yogas-doshas.html\">yogas and doshas</a>).</li><li><b>Dasha:</b> your running main period and sub-period, with a line on what each is like.</li></ul>",
     "<ul><li><b>लग्न:</b> जन्म के समय पूर्वी क्षितिज पर उदित राशि। यह पहला भाव बनती है।</li><li><b>राशि (चंद्र राशि):</b> जिस राशि में चंद्र था।</li><li><b>ग्रह:</b> नौ ग्रह (सूर्य से केतु तक), हर एक किसी राशि और भाव में, उस स्थिति का छोटा अर्थ साथ में।</li><li><b>बल और दृष्टि:</b> हर ग्रह कितनी मज़बूती से बैठा है और कौन-से भावों को देखता है, इसका सरल संकेत।</li><li><b>योग और दोष:</b> कुंडली में मिलने वाले संयोजन (देखें <a href=\"{L}/yogas-doshas.html\">योग और दोष</a>)।</li><li><b>दशा:</b> आपकी चल रही महादशा और अंतर्दशा, हर एक का एक वाक्य के साथ।</li></ul>")),
   (bi("The 12 houses", "12 भाव"), "HOUSES"),
   (bi("Other charts", "अन्य कुंडलियाँ"), bi(
     "<ul><li><b>Rashi chart (D1):</b> the main birth chart.</li><li><b>Moon chart:</b> the same planets, counted from the Moon sign as the 1st house.</li><li><b>Navamsa (D9):</b> a finer division used for marriage and the deeper nature of planets.</li><li><b>Saptamsa (D7):</b> read for children.</li><li><b>Dashamsa (D10):</b> read for career.</li></ul><p>These need an exact birth time.</p>",
     "<ul><li><b>राशि कुंडली (D1):</b> मुख्य जन्म कुंडली।</li><li><b>चंद्र कुंडली:</b> वही ग्रह, पर चंद्र राशि को पहला भाव मानकर गिने हुए।</li><li><b>नवांश (D9):</b> एक बारीक विभाजन, जिसे विवाह और ग्रहों के गहरे स्वभाव के लिए देखा जाता है।</li><li><b>सप्तांश (D7):</b> संतान के लिए देखी जाती है।</li><li><b>दशांश (D10):</b> करियर के लिए देखी जाती है।</li></ul><p>इनके लिए सटीक जन्म समय चाहिए।</p>")),
   (bi("The Vimshottari dasha", "विंशोत्तरी दशा"), bi(
     "<p>The most used timing system is the 120-year Vimshottari cycle. Each planet gets a main period: Ketu 7 years, Venus 20, Sun 6, Moon 10, Mars 7, Rahu 18, Jupiter 16, Saturn 19 and Mercury 17. Where you start in the cycle depends on the birth star of your Moon.</p>",
     "<p>सबसे ज़्यादा प्रयोग होने वाली समय-प्रणाली 120 वर्ष का विंशोत्तरी चक्र है। हर ग्रह को एक महादशा मिलती है: केतु 7 वर्ष, शुक्र 20, सूर्य 6, चंद्र 10, मंगल 7, राहु 18, गुरु 16, शनि 19 और बुध 17। चक्र में आप कहाँ से शुरू होते हैं, यह आपके चंद्र के जन्म नक्षत्र पर निर्भर है।</p>")),
  ],
  faq=[(bi("Do I need my birth time?", "क्या मुझे जन्म समय चाहिए?"), bi("For the Lagna, the houses and most charts, yes. Without it AstroDaily can still work from your Moon sign, but a few things (like the Lagna) need the time.", "लग्न, भाव और ज़्यादातर कुंडलियों के लिए हाँ। इसके बिना AstroDaily आपकी चंद्र राशि से काम कर सकता है, पर कुछ चीज़ों (जैसे लग्न) के लिए समय चाहिए।")),
       (bi("Which zodiac does AstroDaily use?", "AstroDaily कौन-सी राशिचक्र प्रणाली प्रयोग करता है?"), bi("The sidereal zodiac used in Vedic astrology, not the tropical one used in Western horoscopes. That is why your sign here can differ from a Western Sun sign.", "वैदिक ज्योतिष में प्रयुक्त निरयन राशिचक्र, न कि पश्चिमी राशिफलों वाला सायन। इसीलिए यहाँ आपकी राशि पश्चिमी सूर्य राशि से अलग हो सकती है।")),
       (bi("Can I keep charts for family?", "क्या मैं परिवार की कुंडलियाँ रख सकता हूँ?"), bi("Yes, up to five birth profiles, so you can keep charts for family members too.", "हाँ, अधिकतम पाँच जन्म प्रोफ़ाइल तक, ताकि आप परिवार के सदस्यों की कुंडलियाँ भी रख सकें।"))]),

 dict(slug="yogas-doshas", name=bi("Yogas and doshas", "योग और दोष"),
  title=bi("Yogas and doshas: Mangal Dosha, Kaal Sarp, Gajakesari, Sade Sati", "योग और दोष: मंगल दोष, कालसर्प, गजकेसरी, साढ़ेसाती"),
  desc=bi("Plain-language explanations of the yogas and doshas AstroDaily looks for in a chart: Mangal Dosha, Kaal Sarp Dosha, Gajakesari, Budhaditya, Chandra-Mangal, the five Mahapurusha yogas and Sade Sati.",
          "AstroDaily कुंडली में जिन योगों और दोषों को देखता है उनकी सरल व्याख्या: मंगल दोष, कालसर्प दोष, गजकेसरी, बुधादित्य, चंद्र-मंगल, पाँच महापुरुष योग और साढ़ेसाती।"),
  intro=bi("A yoga is a combination of planets that is read as a particular tendency; a dosha is one read as a point of strain. Neither is a verdict, and traditions disagree about the details.",
           "योग ग्रहों का वह संयोजन है जिसे किसी विशेष प्रवृत्ति के रूप में पढ़ा जाता है; दोष वह है जिसे तनाव के बिंदु के रूप में पढ़ा जाता है। कोई भी निर्णय नहीं है, और ब्योरों पर परंपराओं में मतभेद हैं।"),
  sections=[
   (bi("What AstroDaily looks for", "AstroDaily क्या देखता है"), bi(
     "<ul><li><b>Mangal Dosha:</b> Mars in certain houses counted from the Lagna. It is looked at in marriage matching. Sources differ on which houses count, and many charts have cancelling factors, so AstroDaily explains it gently.</li><li><b>Kaal Sarp Dosha:</b> all the planets lie on one side of the Rahu-Ketu axis.</li><li><b>Gajakesari Yoga:</b> Jupiter in a kendra (1st, 4th, 7th or 10th house) from the Moon. Read as wisdom and good standing.</li><li><b>Budhaditya Yoga:</b> the Sun and Mercury in the same sign. Read as a sharp mind.</li><li><b>Chandra-Mangal Yoga:</b> the Moon and Mars together. Read as drive for earning.</li><li><b>The five Mahapurusha yogas:</b> a planet in its own or exalted sign in a kendra from the Lagna. Ruchaka (Mars), Bhadra (Mercury), Hamsa (Jupiter), Malavya (Venus) and Shasha (Saturn).</li><li><b>Sade Sati:</b> Saturn passing through the sign before, the sign of, and the sign after your Moon sign, about seven and a half years in all.</li></ul>",
     "<ul><li><b>मंगल दोष:</b> लग्न से गिनने पर कुछ भावों में मंगल। इसे विवाह मिलान में देखा जाता है। किन भावों को गिनें, इस पर स्रोत अलग-अलग हैं, और कई कुंडलियों में परिहार होता है, इसलिए AstroDaily इसे कोमलता से समझाता है।</li><li><b>कालसर्प दोष:</b> सभी ग्रह राहु-केतु की धुरी के एक ओर हों।</li><li><b>गजकेसरी योग:</b> चंद्र से केंद्र (1, 4, 7 या 10वें भाव) में गुरु। ज्ञान और अच्छी प्रतिष्ठा के रूप में पढ़ा जाता है।</li><li><b>बुधादित्य योग:</b> सूर्य और बुध एक ही राशि में। तीक्ष्ण बुद्धि के रूप में पढ़ा जाता है।</li><li><b>चंद्र-मंगल योग:</b> चंद्र और मंगल साथ। कमाने की लगन के रूप में पढ़ा जाता है।</li><li><b>पाँच महापुरुष योग:</b> लग्न से केंद्र में अपनी या उच्च राशि में कोई ग्रह। रुचक (मंगल), भद्र (बुध), हंस (गुरु), मालव्य (शुक्र) और शश (शनि)।</li><li><b>साढ़ेसाती:</b> शनि का आपकी चंद्र राशि से पहली, उसी और अगली राशि से गुज़रना, कुल लगभग साढ़े सात वर्ष।</li></ul>")),
   (bi("How to read them", "इन्हें कैसे पढ़ें"), bi(
     "<p>AstroDaily describes these as tendencies and never as a fixed fate. A dosha is not a reason to be afraid, and no yoga guarantees an outcome. If something here worries you, talk it over with someone you trust.</p>",
     "<p>AstroDaily इन्हें प्रवृत्तियों के रूप में बताता है, कभी अटल भाग्य के रूप में नहीं। दोष डरने का कारण नहीं है, और कोई योग परिणाम की गारंटी नहीं देता। यदि यहाँ कुछ आपको चिंतित करे, तो किसी भरोसेमंद व्यक्ति से बात करें।</p>")),
  ],
  faq=[(bi("What is Sade Sati?", "साढ़ेसाती क्या है?"), bi("It is the roughly seven-and-a-half-year period when Saturn passes through the three signs around your Moon sign. It is traditionally described as a time of testing, patience and growth.", "यह लगभग साढ़े सात वर्ष की अवधि है जब शनि आपकी चंद्र राशि के आसपास की तीन राशियों से गुज़रता है। परंपरागत रूप से इसे परीक्षा, धैर्य और विकास का समय कहा जाता है।")),
       (bi("Does Mangal Dosha mean I should not marry?", "क्या मंगल दोष का मतलब है कि मुझे विवाह नहीं करना चाहिए?"), bi("No. AstroDaily never tells anyone not to marry. It is one factor traditionally looked at, and many charts have cancelling conditions.", "नहीं। AstroDaily कभी किसी से विवाह न करने को नहीं कहता। यह परंपरा से देखा जाने वाला एक कारक है, और कई कुंडलियों में परिहार होता है।")),
       (bi("Where do these rules come from?", "ये नियम कहाँ से आते हैं?"), bi("From common published convention. They have not yet been reviewed by a Jyotish expert, and sources disagree in places.", "प्रचलित प्रकाशित परंपरा से। इनकी अभी किसी ज्योतिष विशेषज्ञ ने समीक्षा नहीं की है, और कुछ जगह स्रोतों में मतभेद है।"))]),

 dict(slug="love-compatibility", name=bi("Love and compatibility", "प्रेम और अनुकूलता"),
  title=bi("Kundli matching (Ashtakoot) and love reading: 36 gunas explained", "कुंडली मिलान (अष्टकूट) और प्रेम पठन: 36 गुण समझें"),
  desc=bi("How Ashtakoot Kundli matching works (Varna, Vashya, Tara, Yoni, Graha Maitri, Gana, Bhakoot, Nadi, 36 points) and what AstroDaily's love and partnership reading looks at.",
          "अष्टकूट कुंडली मिलान कैसे काम करता है (वर्ण, वश्य, तारा, योनि, ग्रह मैत्री, गण, भकूट, नाड़ी, 36 अंक) और AstroDaily का प्रेम व साझेदारी पठन क्या देखता है।"),
  intro=bi("Two tools for relationships: a match between two charts, and a reading about how you tend to love.",
           "रिश्तों के लिए दो साधन: दो कुंडलियों का मिलान, और इस बारे में एक पठन कि आप कैसे प्रेम करते हैं।"),
  sections=[
   (bi("Ashtakoot matching: the eight parts", "अष्टकूट मिलान: आठ भाग"), "KOOTA"),
   (bi("How the score is read", "अंकों को कैसे पढ़ें"), bi(
     "<p>The eight parts add up to 36 points. AstroDaily gives a gentle band: 33 or more is <b>great</b>, 25 or more <b>good</b>, 18 or more <b>fair</b>, and below that <b>low</b>. No band ever tells anyone to marry or not to marry. It shows where two people are naturally in step and what is worth talking through. The match is worked out from the two Moon positions, and it needs the birth time of both people.</p>",
     "<p>आठों भाग मिलाकर 36 अंक होते हैं। AstroDaily एक कोमल श्रेणी देता है: 33 या अधिक <b>बहुत अच्छा</b>, 25 या अधिक <b>अच्छा</b>, 18 या अधिक <b>ठीक</b>, और उससे कम <b>कम</b>। कोई भी श्रेणी कभी किसी को विवाह करने या न करने को नहीं कहती। यह दिखाती है कि दो लोग स्वाभाविक रूप से कहाँ तालमेल में हैं और किन बातों पर बात करना ठीक रहेगा। मिलान दोनों के चंद्र की स्थिति से निकाला जाता है, और इसके लिए दोनों का जन्म समय चाहिए।</p>")),
   (bi("The love and partnership reading", "प्रेम और साझेदारी पठन"), bi(
     "<p>A short written reading about how you tend to love and what you look for in a partner. It looks at your Lagna, your 7th house and its lord, any planets in the 7th, Venus, the planet that signifies your partner (the Darakaraka) and your Navamsa chart. It never predicts when or whether you will marry, never describes a partner and never says anyone is or is not a soulmate.</p>",
     "<p>एक छोटा लिखा पठन कि आप कैसे प्रेम करते हैं और साथी में क्या ढूँढते हैं। यह आपका लग्न, सातवाँ भाव और उसका स्वामी, सातवें में कोई ग्रह, शुक्र, साथी का कारक ग्रह (दाराकारक) और आपकी नवांश कुंडली देखता है। यह कभी नहीं बताता कि आपका विवाह कब या होगा या नहीं, कभी साथी का वर्णन नहीं करता और कभी नहीं कहता कि कोई जीवनसाथी है या नहीं।</p>")),
  ],
  faq=[(bi("Is 18 out of 36 enough?", "क्या 36 में से 18 काफ़ी हैं?"), bi("Traditionally 18 is taken as the lowest score considered acceptable. AstroDaily calls that band fair, and treats every score as a conversation, not a ruling.", "परंपरा से 18 को स्वीकार्य न्यूनतम अंक माना जाता है। AstroDaily उस श्रेणी को ठीक कहता है, और हर अंक को बातचीत मानता है, फ़ैसला नहीं।")),
       (bi("Does it use names or Sun signs?", "क्या यह नाम या सूर्य राशि का प्रयोग करता है?"), bi("No. Ashtakoot uses the Moon sign and birth star of each person. The written summary is made from those numbers only, with no names or birth details.", "नहीं। अष्टकूट हर व्यक्ति की चंद्र राशि और जन्म नक्षत्र का प्रयोग करता है। लिखा सार केवल उन्हीं संख्याओं से बनता है, नाम या जन्म विवरण के बिना।")),
       (bi("Can I match with someone who has no AstroDaily account?", "क्या मैं ऐसे व्यक्ति से मिलान कर सकता हूँ जिसका AstroDaily खाता नहीं है?"), bi("Yes. You save their birth details as a profile in your own account and match against that.", "हाँ। आप उनकी जन्म जानकारी को अपने खाते में एक प्रोफ़ाइल के रूप में सहेजते हैं और उसी से मिलान करते हैं।"))]),

 dict(slug="muhurta", name=bi("Muhurta", "मुहूर्त"),
  title=bi("Muhurta: better days and times for travel, business, vehicle and housewarming", "मुहूर्त: यात्रा, व्यापार, वाहन और गृह प्रवेश के लिए बेहतर दिन और समय"),
  desc=bi("How AstroDaily finds better days and times (Muhurta) using tithi, nakshatra, weekday and Choghadiya, with the Abhijit Muhurta and the 15 daytime muhurtas.",
          "AstroDaily तिथि, नक्षत्र, वार और चौघड़िया से बेहतर दिन और समय (मुहूर्त) कैसे खोजता है, अभिजित मुहूर्त और दिन के 15 मुहूर्तों के साथ।"),
  intro=bi("A muhurta is a chosen moment. Tradition holds that some days and hours suit a task better than others. AstroDaily works through the panchang rules for you and shows the better windows.",
           "मुहूर्त चुना हुआ क्षण है। परंपरा मानती है कि कुछ दिन और घड़ियाँ किसी काम के लिए दूसरों से बेहतर होती हैं। AstroDaily आपके लिए पंचांग के नियम देखकर बेहतर समय दिखाता है।"),
  sections=[
   (bi("What you can plan", "आप क्या तय कर सकते हैं"), bi(
     "<ul><li>Travel (with the direction you will go)</li><li>Starting a business</li><li>Buying a vehicle</li><li>A housewarming (Griha Pravesh)</li><li>Buying property</li></ul><p>For each, the app scores the days ahead, shows the best and the ones to avoid, and for a chosen day shows the exact start and end times of the better windows.</p>",
     "<ul><li>यात्रा (जिस दिशा में जाना है, उसके साथ)</li><li>व्यापार शुरू करना</li><li>वाहन खरीदना</li><li>गृह प्रवेश</li><li>संपत्ति खरीदना</li></ul><p>हर एक के लिए ऐप आगे के दिनों को अंक देता है, सबसे अच्छे और टालने वाले दिन दिखाता है, और चुने दिन के लिए बेहतर समयों का ठीक आरंभ और अंत बताता है।</p>")),
   (bi("What the rules look at", "नियम क्या देखते हैं"), bi(
     "<ul><li><b>Tithi and nakshatra:</b> some are favoured for a task, and the empty (Rikta) tithis and the new moon are avoided.</li><li><b>Weekday:</b> each task has weekdays that suit it better.</li><li><b>Choghadiya:</b> the day divided into eight parts, each good, neutral or poor.</li><li><b>Abhijit Muhurta:</b> a short, widely used favourable window around midday (not counted on Wednesdays).</li><li><b>The 15 daytime muhurtas:</b> sunrise to sunset divided into fifteen, each marked auspicious or not.</li><li><b>Periods to avoid:</b> the extra month (Adhika), Pitru Paksha, Chaturmas, Kharmas and the times Jupiter or Venus are combust (asta), for the tasks where tradition avoids them.</li><li><b>Travel direction and your birth star:</b> for travel, the Disha Shool for the weekday, and the Tara Bala of your birth star when your birth time is known.</li></ul>",
     "<ul><li><b>तिथि और नक्षत्र:</b> कुछ किसी काम के लिए शुभ माने जाते हैं, और रिक्ता तिथियाँ तथा अमावस्या टाली जाती हैं।</li><li><b>वार:</b> हर काम के लिए कुछ वार बेहतर माने जाते हैं।</li><li><b>चौघड़िया:</b> दिन के आठ भाग, हर एक शुभ, सामान्य या अशुभ।</li><li><b>अभिजित मुहूर्त:</b> मध्याह्न के आसपास एक छोटा, व्यापक रूप से माना जाने वाला शुभ समय (बुधवार को नहीं गिना जाता)।</li><li><b>दिन के 15 मुहूर्त:</b> सूर्योदय से सूर्यास्त को पंद्रह भागों में बाँटकर, हर एक शुभ या अशुभ चिह्नित।</li><li><b>टालने वाले समय:</b> अधिक मास, पितृ पक्ष, चातुर्मास, खरमास और गुरु या शुक्र के अस्त होने का समय, उन कामों के लिए जहाँ परंपरा इन्हें टालती है।</li><li><b>यात्रा की दिशा और आपका जन्म नक्षत्र:</b> यात्रा के लिए वार का दिशा शूल, और जन्म समय पता होने पर आपके जन्म नक्षत्र का तारा बल।</li></ul>")),
   (bi("A guide, not a promise", "मार्गदर्शन है, वादा नहीं"), bi(
     "<p>Muhurta rules differ between regions and texts. AstroDaily keeps only what several sources agree on and says so. Treat the result as an indication, and follow your family's or priest's advice where it differs.</p>",
     "<p>मुहूर्त के नियम क्षेत्रों और ग्रंथों में अलग-अलग होते हैं। AstroDaily केवल वही रखता है जिस पर कई स्रोत सहमत हैं, और यह बताता भी है। परिणाम को संकेत मानें, और जहाँ भिन्न हो वहाँ अपने परिवार या पुरोहित की सलाह मानें।</p>")),
  ],
  faq=[(bi("Is Muhurta free?", "क्या मुहूर्त मुफ़्त है?"), bi("Muhurta is part of Premium.", "मुहूर्त प्रीमियम का हिस्सा है।")),
       (bi("Which place is used for the timings?", "समय के लिए कौन-सा स्थान लिया जाता है?"), bi("Your home city by default, or the place where the event will happen, which you can choose.", "डिफ़ॉल्ट रूप से आपका गृह शहर, या वह स्थान जहाँ आयोजन होगा, जिसे आप चुन सकते हैं।")),
       (bi("What is Choghadiya?", "चौघड़िया क्या है?"), bi("A traditional way of dividing the daytime and night into eight parts each, with a ruling planet and a quality: good, neutral or poor.", "दिन और रात को आठ-आठ भागों में बाँटने की परंपरागत विधि, जिसमें हर भाग का एक स्वामी ग्रह और एक गुण होता है: शुभ, सामान्य या अशुभ।"))]),

 dict(slug="panchang", name=bi("Panchang, tithi and nakshatra", "पंचांग, तिथि और नक्षत्र"),
  title=bi("Panchang explained: tithi, nakshatra, yoga, karana and the 27 nakshatras", "पंचांग समझें: तिथि, नक्षत्र, योग, करण और 27 नक्षत्र"),
  desc=bi("The five limbs of the Hindu panchang (tithi, vara, nakshatra, yoga, karana), the 15 tithis and a table of all 27 nakshatras with their ruling planets.",
          "हिन्दू पंचांग के पाँच अंग (तिथि, वार, नक्षत्र, योग, करण), 15 तिथियाँ और सभी 27 नक्षत्रों की उनके स्वामी ग्रहों के साथ तालिका।"),
  intro=bi("The panchang is the Hindu almanac. Its name means five limbs, and it is the base of festival dates and muhurta.",
           "पंचांग हिन्दू पंचांग-पत्र है। इसके नाम का अर्थ पाँच अंग है, और यह त्योहारों की तिथियों और मुहूर्त का आधार है।"),
  sections=[
   (bi("The five limbs", "पाँच अंग"), bi(
     "<ul><li><b>Tithi:</b> the lunar day, from the angle between the Moon and the Sun. There are 30 in a lunar month, in two halves (pakshas).</li><li><b>Vara:</b> the weekday.</li><li><b>Nakshatra:</b> the lunar star the Moon is in. There are 27.</li><li><b>Yoga:</b> one of 27 periods from the combined movement of the Sun and Moon.</li><li><b>Karana:</b> half a tithi. There are 11 kinds.</li></ul>",
     "<ul><li><b>तिथि:</b> चंद्र दिवस, चंद्र और सूर्य के बीच के कोण से। एक चंद्र मास में 30, दो पक्षों में।</li><li><b>वार:</b> सप्ताह का दिन।</li><li><b>नक्षत्र:</b> चंद्र जिस तारा-समूह में है। कुल 27।</li><li><b>योग:</b> सूर्य और चंद्र की संयुक्त गति से बनी 27 अवधियों में से एक।</li><li><b>करण:</b> आधी तिथि। कुल 11 प्रकार।</li></ul>")),
   (bi("The 15 tithis", "15 तिथियाँ"), "TITHI"),
   (bi("Festivals and special days", "त्योहार और विशेष दिन"), bi(
     "<p>AstroDaily's calendar shows the tithi each day and marks the major festivals and special days, such as Ekadashi, Pradosh, Sankashti Chaturthi and Purnima, worked out from the Sun and Moon for your city. Festival dates were checked against a published panchang for several years.</p>",
     "<p>AstroDaily का कैलेंडर हर दिन की तिथि दिखाता है और प्रमुख त्योहारों व विशेष दिनों को चिह्नित करता है, जैसे एकादशी, प्रदोष, संकष्टी चतुर्थी और पूर्णिमा, जो आपके शहर के लिए सूर्य और चंद्र से निकाले जाते हैं। त्योहारों की तिथियाँ कई वर्षों के लिए एक प्रकाशित पंचांग से मिलाकर जाँची गईं।</p>")),
   (bi("The 27 nakshatras", "27 नक्षत्र"), "NAK"),
  ],
  faq=[(bi("What is my nakshatra?", "मेरा नक्षत्र कौन-सा है?"), bi("It is the star the Moon was in when you were born. AstroDaily works it out from your birth date, time and place.", "यह वह तारा है जिसमें आपके जन्म के समय चंद्र था। AstroDaily इसे आपकी जन्म तिथि, समय और स्थान से निकालता है।")),
       (bi("Why do festival dates differ between calendars?", "अलग-अलग कैलेंडरों में त्योहारों की तिथि अलग क्यों होती है?"), bi("Regions count months differently and apply different rules when a tithi spans two days. AstroDaily follows one clear method and notes where traditions differ.", "क्षेत्र मासों को अलग ढंग से गिनते हैं और जब कोई तिथि दो दिनों में फैली हो तो अलग नियम लगाते हैं। AstroDaily एक स्पष्ट पद्धति अपनाता है और जहाँ परंपराएँ अलग हैं वहाँ बताता है।")),
       (bi("Is the panchang the same everywhere?", "क्या पंचांग हर जगह एक जैसा है?"), bi("Tithi and nakshatra change at the same moment everywhere, but sunrise and local time differ by city, which moves the day a tithi is counted on.", "तिथि और नक्षत्र हर जगह एक ही क्षण पर बदलते हैं, पर सूर्योदय और स्थानीय समय शहर के अनुसार अलग होते हैं, जिससे तिथि किस दिन गिनी जाएगी वह बदल सकता है।"))]),

 dict(slug="ask-ai-astrologer", name=bi("Ask Dhruv", "Dhruv से पूछें"),
  title=bi("Ask Dhruv, the AI astrologer, about your chart and your day", "अपनी कुंडली और दिन के बारे में Dhruv, AI ज्योतिषी से पूछें"),
  desc=bi("Chat with Dhruv, AstroDaily's AI astrologer, in English or Hindi. Dhruv answers from your chart and today's planetary facts, and is an AI, not a person.",
          "AstroDaily के AI ज्योतिषी Dhruv से हिन्दी या अंग्रेज़ी में चैट करें। Dhruv आपकी कुंडली और आज के ग्रह-तथ्यों से जवाब देता है, और वह एक AI है, कोई व्यक्ति नहीं।"),
  intro=bi("The Dhruv tab is a chat where you can put a question about your chart or your day and get a calm, plain answer.",
           "Dhruv टैब एक चैट है जिसमें आप अपनी कुंडली या दिन के बारे में सवाल पूछ सकते हैं और शांत, सरल जवाब पा सकते हैं।"),
  sections=[
   (bi("How Dhruv answers", "Dhruv कैसे जवाब देता है"), bi(
     "<p>The app first works out the facts about your chart and the day: your Moon sign, birth star, Lagna, running period, today's score and times. Dhruv, an AI, then writes an answer from those facts. It is told to be gentle, to avoid frightening words, and never to predict a death, illness, or a fixed outcome.</p>",
     "<p>ऐप पहले आपकी कुंडली और दिन के तथ्य निकालता है: आपकी चंद्र राशि, जन्म नक्षत्र, लग्न, चल रही दशा, आज का स्कोर और समय। फिर AI, Dhruv, उन्हीं तथ्यों से जवाब लिखता है। उसे कोमल रहने, डरावने शब्दों से बचने, और कभी मृत्यु, बीमारी या तय परिणाम की भविष्यवाणी न करने को कहा गया है।</p>")),
   (bi("What Dhruv can and cannot do", "Dhruv क्या कर सकता है और क्या नहीं"), bi(
     "<ul><li>Dhruv can explain a planet, a house or a period in your chart, and what today may feel like.</li><li>Dhruv can answer in English or Hindi, and keeps a conversation going.</li><li>Dhruv is an AI. It can make mistakes, and is not a replacement for a person.</li><li>Dhruv gives no medical, legal or financial advice.</li><li>If you write about harming yourself, the message is not sent to the AI. You get a fixed reply with the Tele-MANAS helpline, 14416.</li></ul>",
     "<ul><li>Dhruv आपकी कुंडली के किसी ग्रह, भाव या दशा को समझा सकता है, और बता सकता है कि आज कैसा लग सकता है।</li><li>Dhruv हिन्दी या अंग्रेज़ी में जवाब दे सकता है, और बातचीत जारी रखता है।</li><li>Dhruv एक AI है। इससे गलतियाँ हो सकती हैं, और यह किसी व्यक्ति का विकल्प नहीं है।</li><li>Dhruv कोई चिकित्सा, कानूनी या वित्तीय सलाह नहीं देता।</li><li>यदि आप खुद को नुकसान पहुँचाने के बारे में लिखते हैं, तो वह संदेश AI को नहीं भेजा जाता। आपको Tele-MANAS हेल्पलाइन, 14416, के साथ एक तय जवाब मिलता है।</li></ul>")),
   (bi("Your privacy in chat", "चैट में आपकी गोपनीयता"), bi(
     "<p>Your message and the recent conversation go to Google's Gemini model, with a short summary of your day and chart. Your name, email, birth date, birth time and coordinates are not sent. You can delete a conversation at any time. See the <a href=\"{L}/privacy.html\">Privacy Policy</a>.</p>",
     "<p>आपका संदेश और हाल की बातचीत, आपके दिन और कुंडली के एक छोटे सार के साथ, Google के Gemini मॉडल को जाती है। आपका नाम, ईमेल, जन्म तिथि, जन्म समय और निर्देशांक नहीं भेजे जाते। आप कभी भी कोई बातचीत हटा सकते हैं। देखें <a href=\"{L}/privacy.html\">गोपनीयता नीति</a>।</p>")),
  ],
  faq=[(bi("Is Dhruv a real astrologer?", "क्या Dhruv असली ज्योतिषी है?"), bi("No. Dhruv is an AI that explains your chart in plain words.", "नहीं। Dhruv एक AI है जो आपकी कुंडली सरल शब्दों में समझाता है।")),
       (bi("How many messages can I send?", "मैं कितने संदेश भेज सकता हूँ?"), bi("There is a daily message limit. It is higher with Premium.", "रोज़ के संदेशों की एक सीमा है। प्रीमियम के साथ यह ज़्यादा है।")),
       (bi("Can I ask about someone else?", "क्या मैं किसी और के बारे में पूछ सकता हूँ?"), bi("Yes, if you have saved their birth details as a profile, you can start a chat about that profile.", "हाँ, यदि आपने उनकी जन्म जानकारी को प्रोफ़ाइल के रूप में सहेजा है, तो आप उस प्रोफ़ाइल के बारे में चैट शुरू कर सकते हैं।"))]),

 dict(slug="solar-system", name=bi("3D solar system", "3D सौरमंडल"),
  title=bi("3D solar system: see the planets around the Sun", "3D सौरमंडल: सूर्य के चारों ओर ग्रहों को देखें"),
  desc=bi("AstroDaily's 3D solar system shows the planets around the Sun as they are today, free, and for any date with Premium.",
          "AstroDaily का 3D सौरमंडल सूर्य के चारों ओर ग्रहों को आज की स्थिति में मुफ़्त दिखाता है, और प्रीमियम में किसी भी तारीख़ पर।"),
  intro=bi("A 3D view of the solar system, with the planets where they are and how they look in the sky.",
           "सौरमंडल का 3D दृश्य, जिसमें ग्रह जहाँ हैं और आकाश में जैसे दिखते हैं।"),
  sections=[
   (bi("What you see", "आपको क्या दिखता है"), bi(
     "<p>The Solar system screen shows a Sun-centred view of the planets, not to scale, with their names and distances from the Sun suggested by their orbits. Tap a planet to read its sign and house for today and what it signifies. A switch at the top toggles between the Solar view and an Astrology view of the same positions.</p>",
     "<p>सौरमंडल स्क्रीन सूर्य को केंद्र मानकर ग्रहों का दृश्य दिखाती है, पैमाने पर नहीं, उनके नाम और कक्षाओं से सूर्य से उनकी दूरी का संकेत। किसी ग्रह पर टैप करें और आज के लिए उसकी राशि व भाव तथा उसका अर्थ पढ़ें। ऊपर एक स्विच उन्हीं स्थितियों के Solar दृश्य और Astrology दृश्य के बीच बदलता है।</p>")),
   (bi("Today and any date", "आज और कोई भी तारीख़"), bi(
     "<p>Today's positions are free. With Premium you can pick any date, such as your birthday, and move the planets along a timeline from 1950 to 2050.</p>",
     "<p>आज की स्थिति मुफ़्त है। प्रीमियम के साथ आप कोई भी तारीख़ चुन सकते हैं, जैसे अपना जन्मदिन, और 1950 से 2050 तक की समयरेखा पर ग्रहों को आगे-पीछे कर सकते हैं।</p>")),
   (bi("Planet textures", "ग्रहों की बनावट"), bi(
     "<p>Planet textures are from <a href='https://www.solarsystemscope.com/' rel='noopener'>Solar System Scope</a>, used under CC BY 4.0.</p>",
     "<p>ग्रहों की बनावट <a href='https://www.solarsystemscope.com/' rel='noopener'>Solar System Scope</a> से है, CC BY 4.0 के तहत प्रयुक्त।</p>")),
  ],
  faq=[(bi("Is the solar system free?", "क्या सौरमंडल मुफ़्त है?"), bi("Today's view is free. Any date, the timeline and playback are part of Premium.", "आज का दृश्य मुफ़्त है। कोई भी तारीख़, समयरेखा और प्लेबैक प्रीमियम का हिस्सा हैं।")),
       (bi("Is it drawn to scale?", "क्या यह पैमाने पर बना है?"), bi("No. Planet sizes and distances are shortened so all the planets can be seen on a phone screen.", "नहीं। ग्रहों के आकार और दूरियाँ छोटी की गई हैं ताकि सभी ग्रह फ़ोन की स्क्रीन पर दिख सकें।")),
       (bi("Can I see where the planets were on my birthday?", "क्या मैं अपने जन्मदिन पर ग्रहों की स्थिति देख सकता हूँ?"), bi("Yes, with Premium you can pick any date from 1950 to 2050.", "हाँ, प्रीमियम के साथ आप 1950 से 2050 तक कोई भी तारीख़ चुन सकते हैं।"))]),

 dict(slug="sounds", name=bi("Sleep and focus sounds", "नींद और फ़ोकस ध्वनियाँ"),
  title=bi("Sleep, focus and calm sounds: white, pink and brown noise, rain and ocean", "नींद, फ़ोकस और शांति की ध्वनियाँ: सफ़ेद, गुलाबी और भूरा शोर, बारिश और समुद्र"),
  desc=bi("AstroDaily's Sounds tab: Sleep, Focus and Calm scenes with a breathing ring and timer, plus a growing library of rain, ocean and forest sounds that keep playing with the screen off.",
          "AstroDaily का ध्वनि टैब: साँस के घेरे और टाइमर के साथ नींद, फ़ोकस और शांति के दृश्य, और बारिश, समुद्र व जंगल की बढ़ती लाइब्रेरी जो स्क्रीन बंद होने पर भी बजती रहती है।"),
  intro=bi("Calm sounds to sleep, work or slow down, in the same night-sky look as the rest of the app.",
           "सोने, काम करने या धीमे होने के लिए शांत ध्वनियाँ, ऐप के बाकी हिस्से जैसे ही रात के आकाश के रूप में।"),
  sections=[
   (bi("Three scenes", "तीन दृश्य"), bi(
     "<ul><li><b>Sleep:</b> deep brown noise, with a sleep timer of 15, 30 or 60 minutes, or none.</li><li><b>Focus:</b> pink noise with a 25, 45 or 60 minute timer for work.</li><li><b>Calm:</b> soft white noise to settle the day.</li></ul><p>Each opens a full-screen player with a slow breathing ring and a countdown. The noises are made inside the app, so they play with no connection.</p>",
     "<ul><li><b>नींद:</b> गहरा भूरा शोर, 15, 30 या 60 मिनट के स्लीप टाइमर के साथ, या बिना टाइमर।</li><li><b>फ़ोकस:</b> काम के लिए 25, 45 या 60 मिनट के टाइमर के साथ गुलाबी शोर।</li><li><b>शांति:</b> दिन को शांत करने के लिए कोमल सफ़ेद शोर।</li></ul><p>हर एक पूरी स्क्रीन का प्लेयर खोलता है, धीमे साँस के घेरे और उलटी गिनती के साथ। शोर ऐप के भीतर ही बनते हैं, इसलिए बिना कनेक्शन के चलते हैं।</p>")),
   (bi("The sound library", "ध्वनि लाइब्रेरी"), bi(
     "<p>Beside the scenes there are recordings of nature: rain is free, and ocean, forest and nature ambience are part of Premium. More are added over time. Each recording is credited to its author where its licence asks for it.</p>",
     "<p>दृश्यों के साथ प्रकृति की रिकॉर्डिंग भी हैं: बारिश मुफ़्त है, और समुद्र, जंगल और प्रकृति की ध्वनि प्रीमियम का हिस्सा हैं। समय के साथ और जुड़ती हैं। जहाँ लाइसेंस माँगता है, वहाँ हर रिकॉर्डिंग का श्रेय उसके रचनाकार को दिया जाता है।</p>")),
   (bi("Plays with the screen off", "स्क्रीन बंद होने पर भी चलती है"), bi(
     "<p>Sounds keep playing when the screen turns off or you switch apps, with a notification you can use to stop them.</p>",
     "<p>स्क्रीन बंद होने या दूसरे ऐप में जाने पर भी ध्वनियाँ बजती रहती हैं, एक नोटिफ़िकेशन के साथ जिससे आप उन्हें रोक सकते हैं।</p>")),
  ],
  faq=[(bi("What is brown noise?", "भूरा शोर क्या है?"), bi("A deep, low-pitched hum, like a distant waterfall. Many people find it settling for sleep.", "एक गहरी, धीमे सुर की गुंजन, दूर के झरने जैसी। कई लोगों को यह नींद के लिए सुकून देने वाली लगती है।")),
       (bi("Do the sounds need the internet?", "क्या ध्वनियों के लिए इंटरनेट चाहिए?"), bi("The three scene noises do not. Library recordings are streamed, so they need a connection.", "तीन दृश्यों के शोर के लिए नहीं। लाइब्रेरी की रिकॉर्डिंग स्ट्रीम होती हैं, इसलिए उनके लिए कनेक्शन चाहिए।")),
       (bi("Is it free?", "क्या यह मुफ़्त है?"), bi("The three scenes and the rain recording are free. The rest of the library is part of Premium.", "तीन दृश्य और बारिश की रिकॉर्डिंग मुफ़्त हैं। लाइब्रेरी का बाकी हिस्सा प्रीमियम का है।"))]),

 dict(slug="what-is-retrograde", name=bi("What is a retrograde planet?", "वक्री ग्रह क्या है?"),
  title=bi("What is a retrograde (vakri) planet? A simple explanation", "वक्री ग्रह क्या है? एक सरल व्याख्या"),
  desc=bi("What retrograde means, why Mercury, Jupiter and other planets seem to move backwards, how often it happens and how Vedic astrology reads a vakri planet.",
          "वक्री का अर्थ क्या है, बुध, गुरु और अन्य ग्रह पीछे क्यों चलते दिखते हैं, ऐसा कितनी बार होता है और वैदिक ज्योतिष वक्री ग्रह को कैसे देखता है।"),
  intro=bi("Sometimes a planet seems to stop in the sky, slide backwards for a few weeks, and then move forward again. That is called retrograde, or vakri in Sanskrit.",
           "कभी-कभी कोई ग्रह आकाश में रुकता दिखता है, कुछ हफ़्तों तक पीछे खिसकता है और फिर आगे बढ़ने लगता है। इसे वक्री कहते हैं।"),
  sections=[
   (bi("What retrograde really means", "वक्री का असली अर्थ"), bi(
     "<p>A planet does not actually turn around. Seen from the Earth, which is also moving round the Sun, a planet can look as if it is going backwards for a while, like a slower car that seems to slip back when you overtake it. The astronomy is simple; the pause, the slide back and the restart are all part of one smooth motion.</p><p>When the planet seems to move backwards it is <b>vakri</b> (retrograde). When it goes back to its normal forward motion it is <b>margi</b> (direct). The days when it changes are called its stations, and in AstroDaily they appear on the Sky page as \"turns retrograde\" and \"turns direct\".</p>",
     "<p>ग्रह वास्तव में उलटा नहीं मुड़ता। पृथ्वी से देखने पर, जो खुद भी सूर्य का चक्कर लगा रही है, कोई ग्रह कुछ समय के लिए पीछे जाता दिख सकता है, जैसे ओवरटेक करने पर धीमी गाड़ी पीछे खिसकती लगती है। खगोल सरल है; रुकना, पीछे खिसकना और फिर चलना, सब एक ही सहज गति का हिस्सा हैं।</p><p>जब ग्रह पीछे चलता दिखता है तो वह <b>वक्री</b> होता है। जब वह फिर सामान्य आगे की गति में आता है तो <b>मार्गी</b> कहलाता है। बदलाव के दिनों को उसकी स्थिति-परिवर्तन के दिन कहते हैं, और AstroDaily में वे आकाश पेज पर \"वक्री होता है\" और \"मार्गी होता है\" के रूप में दिखते हैं।</p>")),
   (bi("Which planets go retrograde, and how often", "कौन-से ग्रह वक्री होते हैं और कितनी बार"), bi(
     "<ul><li><b>Mercury:</b> about three times a year, for roughly three weeks each time.</li><li><b>Venus:</b> about once in 18 months, for roughly six weeks.</li><li><b>Mars:</b> about once in two years, for roughly two months.</li><li><b>Jupiter:</b> once a year, for roughly four months.</li><li><b>Saturn:</b> once a year, for roughly four and a half months.</li><li><b>The Sun and the Moon</b> never go retrograde.</li><li><b>Rahu and Ketu</b> always move backwards. See <a href=\"{L}/rahu-and-ketu.html\">Rahu and Ketu</a>.</li></ul><p>These are rounded figures; the exact dates change each year.</p>",
     "<ul><li><b>बुध:</b> साल में लगभग तीन बार, हर बार करीब तीन हफ़्ते।</li><li><b>शुक्र:</b> लगभग 18 महीने में एक बार, करीब छह हफ़्ते।</li><li><b>मंगल:</b> लगभग दो साल में एक बार, करीब दो महीने।</li><li><b>गुरु:</b> साल में एक बार, करीब चार महीने।</li><li><b>शनि:</b> साल में एक बार, करीब साढ़े चार महीने।</li><li><b>सूर्य और चंद्र</b> कभी वक्री नहीं होते।</li><li><b>राहु और केतु</b> हमेशा पीछे की ओर चलते हैं। देखें <a href=\"{L}/rahu-and-ketu.html\">राहु और केतु</a>।</li></ul><p>ये मोटे आँकड़े हैं; सही तारीख़ें हर साल बदलती हैं।</p>")),
   (bi("How Vedic astrology reads a vakri planet", "वैदिक ज्योतिष वक्री ग्रह को कैसे देखता है"), bi(
     "<p>Traditions differ, and astrologers do not all agree. A common reading is that a retrograde planet turns its themes inward: things connected with that planet come back for review, repair or a second look. Classical texts also say a vakri planet gains \"motional strength\" (cheshta bala), so it is not simply \"bad\".</p><p>Mercury retrograde is the best known. Mercury is linked with talking, travel, contracts and technology, so the popular advice is to double-check messages and plans, and to avoid rushing into new commitments.</p>",
     "<p>परंपराएँ अलग-अलग हैं और सभी ज्योतिषी एकमत नहीं हैं। एक आम समझ यह है कि वक्री ग्रह अपने विषयों को भीतर की ओर मोड़ता है: उस ग्रह से जुड़ी बातें समीक्षा, सुधार या दूसरी नज़र के लिए लौटती हैं। शास्त्रीय ग्रंथ यह भी कहते हैं कि वक्री ग्रह को \"चेष्टा बल\" मिलता है, इसलिए वह केवल \"बुरा\" नहीं माना जाता।</p><p>बुध का वक्री होना सबसे प्रसिद्ध है। बुध का संबंध बातचीत, यात्रा, अनुबंध और तकनीक से माना जाता है, इसलिए आम सलाह है कि संदेश और योजनाएँ दोबारा जाँचें और नई प्रतिबद्धताओं में जल्दबाज़ी न करें।</p>")),
   (bi("How to use it in daily life", "रोज़ के जीवन में इसका उपयोग"), bi(
     "<ul><li>Use it as a prompt to <b>review, finish and tidy</b> rather than to start big new things.</li><li>Check details twice: dates, names, numbers.</li><li>Do not fear it. Millions of people go through every retrograde without trouble.</li><li>Remember that a house matters too: a retrograde planet affects the part of life in the house where it sits in your chart. AstroDaily shows that house on the Sky page.</li></ul>",
     "<ul><li>इसे नई बड़ी चीज़ें शुरू करने के बजाय <b>समीक्षा करने, पूरा करने और सँवारने</b> के संकेत की तरह लें।</li><li>ब्योरे दो बार जाँचें: तारीख़ें, नाम, संख्याएँ।</li><li>इससे डरें नहीं। हर वक्री दौर से करोड़ों लोग बिना परेशानी के गुज़रते हैं।</li><li>याद रखें कि भाव भी मायने रखता है: वक्री ग्रह आपकी कुंडली में जिस भाव में है, उसी क्षेत्र पर असर माना जाता है। AstroDaily आकाश पेज पर वह भाव दिखाता है।</li></ul>")),
  ],
  faq=[(bi("Is a retrograde planet bad?", "क्या वक्री ग्रह बुरा होता है?"),
        bi("Not by itself. Tradition says a retrograde planet turns inward and gains motional strength. It is more about slowing down and reviewing than about bad luck.", "अपने आप में नहीं। परंपरा कहती है कि वक्री ग्रह भीतर की ओर मुड़ता है और उसे चेष्टा बल मिलता है। यह दुर्भाग्य से ज़्यादा धीमे होने और समीक्षा करने की बात है।")),
       (bi("Does the planet really go backwards?", "क्या ग्रह सच में पीछे चलता है?"),
        bi("No. It only looks that way from the Earth, because the Earth and the planet move at different speeds.", "नहीं। यह केवल पृथ्वी से ऐसा दिखता है, क्योंकि पृथ्वी और ग्रह की गति अलग-अलग है।")),
       (bi("How often is Mercury retrograde?", "बुध कितनी बार वक्री होता है?"),
        bi("About three times a year, each for roughly three weeks.", "साल में लगभग तीन बार, हर बार करीब तीन हफ़्ते।")),
       (bi("Where can I see the next retrograde dates?", "अगली वक्री तारीख़ें कहाँ देख सकता हूँ?"),
        bi("In the Sky page of the AstroDaily app, which lists the next 60 days of sign changes, retrogrades and new and full moons, with the house each one falls in for you.", "AstroDaily ऐप के आकाश पेज में, जो अगले 60 दिनों के राशि परिवर्तन, वक्री और अमावस्या-पूर्णिमा की सूची देता है, साथ में यह भी कि हर एक आपके लिए किस भाव में पड़ता है।"))]),

 dict(slug="rahu-and-ketu", name=bi("Rahu and Ketu", "राहु और केतु"),
  title=bi("Rahu and Ketu explained: the lunar nodes in Vedic astrology", "राहु और केतु: वैदिक ज्योतिष में चंद्र नोड्स की सरल व्याख्या"),
  desc=bi("What Rahu and Ketu are, why they are called shadow planets, how long they stay in each sign, their link to eclipses and what each means in a birth chart.",
          "राहु और केतु क्या हैं, उन्हें छाया ग्रह क्यों कहते हैं, वे हर राशि में कितना रहते हैं, ग्रहण से उनका संबंध और जन्म कुंडली में हर एक का अर्थ।"),
  intro=bi("Rahu and Ketu are not stars or planets you can see. They are two points in the sky, always opposite each other, and they matter a great deal in Vedic astrology.",
           "राहु और केतु ऐसे तारे या ग्रह नहीं हैं जिन्हें आप देख सकें। वे आकाश के दो बिंदु हैं, जो हमेशा एक-दूसरे के सामने रहते हैं, और वैदिक ज्योतिष में उनका बहुत महत्व है।"),
  sections=[
   (bi("What they are", "वे क्या हैं"), bi(
     "<p>The Moon's path round the Earth is tilted a little compared with the Earth's path round the Sun. The two paths cross at two points. The place where the Moon crosses going north is <b>Rahu</b> (the north node) and the opposite point, where it crosses going south, is <b>Ketu</b> (the south node).</p><p>Because they are points and not bodies, they are called <b>chhaya grahas</b>, \"shadow planets\". Ketu is always exactly opposite Rahu.</p>",
     "<p>चंद्र का पृथ्वी के चारों ओर का पथ पृथ्वी के सूर्य के चारों ओर के पथ से थोड़ा झुका हुआ है। दोनों पथ दो बिंदुओं पर कटते हैं। जहाँ चंद्र उत्तर की ओर जाते हुए पथ को काटता है वह <b>राहु</b> (उत्तरी नोड) है, और उसके ठीक सामने का बिंदु, जहाँ चंद्र दक्षिण की ओर जाते हुए काटता है, <b>केतु</b> (दक्षिणी नोड) है।</p><p>चूँकि वे पिंड नहीं बल्कि बिंदु हैं, उन्हें <b>छाया ग्रह</b> कहा जाता है। केतु हमेशा राहु के ठीक सामने रहता है।</p>")),
   (bi("How they move", "वे कैसे चलते हैं"), bi(
     "<ul><li>They always move <b>backwards</b> through the signs.</li><li>Each stays in a sign for about <b>18 months</b>.</li><li>A full trip round all 12 signs takes about <b>18.6 years</b>.</li></ul><p>You can see the next change of sign in the Sky page of AstroDaily.</p>",
     "<ul><li>वे राशियों में हमेशा <b>पीछे की ओर</b> चलते हैं।</li><li>हर एक किसी राशि में लगभग <b>18 महीने</b> रहता है।</li><li>सभी 12 राशियों का पूरा चक्कर लगभग <b>18.6 साल</b> में होता है।</li></ul><p>अगली राशि बदलने की तारीख़ आप AstroDaily के आकाश पेज में देख सकते हैं।</p>")),
   (bi("Rahu, Ketu and eclipses", "राहु, केतु और ग्रहण"), bi(
     "<p>A solar eclipse happens at a New Moon, and a lunar eclipse at a Full Moon, only when the Moon is close to Rahu or Ketu. That is why, in the old stories, Rahu and Ketu \"swallow\" the Sun and the Moon.</p>",
     "<p>सूर्य ग्रहण अमावस्या पर और चंद्र ग्रहण पूर्णिमा पर तभी होता है जब चंद्र राहु या केतु के पास हो। इसीलिए पुरानी कथाओं में राहु और केतु सूर्य और चंद्र को \"निगलते\" हैं।</p>")),
   (bi("What each stands for in a chart", "कुंडली में हर एक का प्रतीक"), bi(
     "<ul><li><b>Rahu:</b> hunger, ambition, the new and the unusual, foreign things, technology and sudden change.</li><li><b>Ketu:</b> detachment, letting go, inner life and patterns carried from the past.</li></ul><p>In your chart each one sits in a sign and a house, and that house shows where its themes are strongest for you. Both also have a period in the Vimshottari dasha system: Rahu's lasts 18 years and Ketu's 7. A difficult-sounding period is not a verdict; it is a theme to work with. See also <a href=\"{L}/planets/rahu.html\">Rahu</a>, <a href=\"{L}/planets/ketu.html\">Ketu</a> and <a href=\"{L}/yogas-doshas.html\">yogas and doshas</a>.</p>",
     "<ul><li><b>राहु:</b> भूख, महत्वाकांक्षा, नया और अनोखा, विदेशी चीज़ें, तकनीक और अचानक बदलाव।</li><li><b>केतु:</b> वैराग्य, छोड़ना, भीतर का जीवन और अतीत से चले आ रहे पैटर्न।</li></ul><p>आपकी कुंडली में हर एक किसी राशि और भाव में बैठा है, और वह भाव बताता है कि उसके विषय आपके लिए कहाँ सबसे प्रबल हैं। दोनों की विंशोत्तरी दशा भी होती है: राहु की 18 साल और केतु की 7 साल। कठिन सुनाई देने वाली दशा फ़ैसला नहीं है; वह एक विषय है जिस पर काम किया जा सकता है। देखें <a href=\"{L}/planets/rahu.html\">राहु</a>, <a href=\"{L}/planets/ketu.html\">केतु</a> और <a href=\"{L}/yogas-doshas.html\">योग और दोष</a>।</p>")),
  ],
  faq=[(bi("Are Rahu and Ketu real planets?", "क्या राहु और केतु असली ग्रह हैं?"),
        bi("No. They are mathematical points where the Moon's path crosses the Sun's path. Astrology treats them as planets because of their effects.", "नहीं। वे वे गणितीय बिंदु हैं जहाँ चंद्र का पथ सूर्य के पथ को काटता है। ज्योतिष उनके प्रभाव के कारण उन्हें ग्रह मानता है।")),
       (bi("How long does Rahu stay in a sign?", "राहु एक राशि में कितना रहता है?"),
        bi("About 18 months, moving backwards through the zodiac.", "लगभग 18 महीने, राशिचक्र में पीछे की ओर चलते हुए।")),
       (bi("Is Rahu dasha bad?", "क्या राहु की दशा बुरी होती है?"),
        bi("Not necessarily. It lasts 18 years and is described as a time of ambition, change and learning, which can bring both gains and restlessness. The details depend on your whole chart.", "ज़रूरी नहीं। यह 18 साल चलती है और इसे महत्वाकांक्षा, बदलाव और सीख का समय बताया जाता है, जिसमें लाभ और बेचैनी दोनों हो सकते हैं। ब्योरे आपकी पूरी कुंडली पर निर्भर हैं।"))]),

 dict(slug="how-to-read-your-kundli", name=bi("How to read your Kundli", "अपनी कुंडली कैसे पढ़ें"),
  title=bi("How to read your Kundli: a step-by-step guide for beginners", "अपनी कुंडली कैसे पढ़ें: शुरुआती लोगों के लिए चरण-दर-चरण गाइड"),
  desc=bi("A beginner's guide to reading a Vedic birth chart: Lagna, the 12 houses, Moon sign, planets, dasha and yogas, with North and South Indian chart styles.",
          "वैदिक जन्म कुंडली पढ़ने की शुरुआती गाइड: लग्न, 12 भाव, चंद्र राशि, ग्रह, दशा और योग, उत्तर और दक्षिण भारतीय शैली के साथ।"),
  intro=bi("A Kundli looks like a puzzle at first. Read it in this order and it becomes a story: who you are, where each part of life sits, and what period you are in.",
           "कुंडली पहली नज़र में पहेली लगती है। इसे इस क्रम में पढ़ें तो यह एक कहानी बन जाती है: आप कौन हैं, जीवन का हर हिस्सा कहाँ है और आप किस दौर में हैं।"),
  sections=[
   (bi("Step 1: Find your Lagna", "चरण 1: अपना लग्न खोजें"), bi(
     "<p>The Lagna (ascendant) is the sign rising on the eastern horizon at the moment and place you were born. It is the first house and the starting point of the whole chart. It changes about every two hours, which is why an exact birth time matters.</p>",
     "<p>लग्न वह राशि है जो आपके जन्म के क्षण और स्थान पर पूर्वी क्षितिज पर उदित थी। यह पहला भाव है और पूरी कुंडली की शुरुआत। यह लगभग हर दो घंटे में बदलता है, इसलिए जन्म का सही समय मायने रखता है।</p>")),
   (bi("Step 2: Learn the 12 houses", "चरण 2: 12 भाव समझें"), "HOUSES"),
   (bi("Step 3: Note your Moon sign and nakshatra", "चरण 3: अपनी चंद्र राशि और नक्षत्र देखें"), bi(
     "<p>Your Moon sign (Rashi) and birth star (nakshatra) describe your mind and feelings. Daily horoscopes in the Vedic style follow your Moon sign. If you only know your date of birth and not the time, the Moon sign is usually still right, except on days when the Moon changes sign.</p>",
     "<p>आपकी चंद्र राशि और जन्म नक्षत्र आपके मन और भावनाओं को बताते हैं। वैदिक शैली का दैनिक राशिफल आपकी चंद्र राशि का अनुसरण करता है। यदि आपको केवल जन्म तिथि पता है, समय नहीं, तो चंद्र राशि आमतौर पर फिर भी सही रहती है, सिवाय उन दिनों के जब चंद्र राशि बदलता है।</p>")),
   (bi("Step 4: Place the planets", "चरण 4: ग्रहों को रखें"), bi(
     "<p>For each of the nine planets, ask two things: <b>which sign</b> is it in (its style and strength) and <b>which house</b> (the part of life it works on). A planet in its own sign or its sign of exaltation is described as strong; in its sign of debilitation as having to work harder.</p>",
     "<p>नौ ग्रहों में से हर एक के लिए दो बातें पूछें: वह <b>किस राशि</b> में है (उसकी शैली और बल) और <b>किस भाव</b> में (जीवन का वह हिस्सा जिस पर वह काम करता है)। अपनी राशि या उच्च राशि में बैठा ग्रह मज़बूत बताया जाता है; नीच राशि में उसे ज़्यादा मेहनत करनी पड़ती है।</p>")),
   (bi("Step 5: Check your dasha", "चरण 5: अपनी दशा देखें"), bi(
     "<p>The Vimshottari dasha is a calendar of planetary periods based on your Moon's nakshatra. The planet ruling your current main period (mahadasha) and sub-period (antardasha) colours the themes of this phase of life.</p>",
     "<p>विंशोत्तरी दशा आपके चंद्र नक्षत्र पर आधारित ग्रहों के कालखंडों का कैलेंडर है। आपकी वर्तमान महादशा और अंतर्दशा का स्वामी ग्रह जीवन के इस दौर के विषयों को रंग देता है।</p>")),
   (bi("Step 6: Look for yogas, then divisional charts", "चरण 6: योग देखें, फिर विभागीय कुंडलियाँ"), bi(
     "<p>Yogas are combinations of planets that traditions describe in detail (see <a href=\"{L}/yogas-doshas.html\">yogas and doshas</a>). Divisional charts such as the Navamsa (D9) look at one area, like partnership, more closely. Beginners can leave these until steps 1 to 5 feel natural.</p>",
     "<p>योग ग्रहों के वे संयोजन हैं जिनका परंपराओं में विस्तार से वर्णन है (देखें <a href=\"{L}/yogas-doshas.html\">योग और दोष</a>)। नवांश (D9) जैसी विभागीय कुंडलियाँ किसी एक क्षेत्र, जैसे साझेदारी, को ज़्यादा बारीकी से देखती हैं। शुरुआती लोग इन्हें तब तक छोड़ सकते हैं जब तक चरण 1 से 5 सहज न लगें।</p>")),
   (bi("North and South Indian chart styles", "उत्तर और दक्षिण भारतीय कुंडली शैली"), bi(
     "<ul><li><b>North Indian:</b> a diamond. The houses stay in fixed places and the signs move round. The top middle box is always the first house.</li><li><b>South Indian:</b> a grid. The signs stay in fixed boxes and the Lagna is marked.</li></ul><p>They show the same chart. AstroDaily lets you choose the style you prefer.</p>",
     "<ul><li><b>उत्तर भारतीय:</b> हीरे की आकृति। भाव निश्चित जगह पर रहते हैं और राशियाँ घूमती हैं। ऊपर के बीच का खाना हमेशा पहला भाव होता है।</li><li><b>दक्षिण भारतीय:</b> ग्रिड। राशियाँ निश्चित खानों में रहती हैं और लग्न पर निशान लगा होता है।</li></ul><p>दोनों एक ही कुंडली दिखाती हैं। AstroDaily में आप अपनी पसंद की शैली चुन सकते हैं।</p>")),
  ],
  faq=[(bi("Do I need my exact birth time?", "क्या मुझे जन्म का सही समय चाहिए?"),
        bi("For the Lagna, the houses and the divisional charts, yes. Without it AstroDaily can still show your Moon sign and a Moon-based day.", "लग्न, भाव और विभागीय कुंडलियों के लिए हाँ। इसके बिना भी AstroDaily आपकी चंद्र राशि और चंद्र-आधारित दिन दिखा सकता है।")),
       (bi("Which chart style should I use?", "मुझे कौन-सी शैली चुननी चाहिए?"),
        bi("Use the one you grew up with. Both show the same information.", "वह जिसके साथ आप बड़े हुए हैं। दोनों में एक ही जानकारी है।")),
       (bi("Can I read my own chart without an astrologer?", "क्या मैं ज्योतिषी के बिना अपनी कुंडली पढ़ सकता हूँ?"),
        bi("You can learn the basics and use it for reflection. For big life decisions, do not rely on any chart alone.", "आप मूल बातें सीखकर इसे चिंतन के लिए उपयोग कर सकते हैं। जीवन के बड़े फ़ैसलों के लिए किसी भी कुंडली पर अकेले भरोसा न करें।"))]),
]
