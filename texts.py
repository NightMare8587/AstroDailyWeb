"""The home page and the policy pages (English and Hindi)."""
T = {
 "en": {
  "lang": "en", "dir": "", "other": "hi", "other_label": "हिन्दी",
  "nav": [("", "Home"), ("privacy.html", "Privacy"), ("terms.html", "Terms"), ("support.html", "Support")],
  "name": "AstroDaily",
  "home_title": "AstroDaily: your daily Vedic astrology guide",
  "home_desc": "A calm daily guide from Vedic astrology: your horoscope, birth chart, planet cards, Muhurta, an AI guide and calming sounds. English and Hindi.",
  "h1": "Your calm daily guide, from <span class='glow'>Vedic astrology</span>",
  "lead": "A score for your day, a card for every planet, your birth chart, the better days and times for what matters, and sounds to sleep or focus. In English and Hindi.",
  "soon": "Get the app", "soon2": "on Google Play",
  "feat_h": "What you get",
  "feats": [
   ("Today", "A score for your day across career, money, relationships, health and learning, with a written horoscope."),
   ("Planet cards", "A short card for each planet, in plain words, and what it means for you today."),
   ("Birth chart", "Your Kundli with the meaning of every planet, sign and house, in simple language."),
   ("Calendar and Muhurta", "Festivals, tithi, and the better days and times for travel, a new start, a housewarming and more."),
   ("Ask the guide", "Ask questions about your chart and your day. The guide is an AI, not a person."),
   ("Sounds", "Rain, ocean, forest and more, with a sleep and focus timer. They keep playing with the screen off."),
  ],
  "prem_h": "Free to start, Premium to go further",
  "prem_p": "The chart, your day's score and the opening of your horoscope are free. Premium opens the full written horoscope, every planet card, the calendar beyond tomorrow, Muhurta, more chat messages and the full sound library.",
  "note": "AstroDaily is for guidance and reflection. It is not medical, legal, financial or mental-health advice, and the AI guide can make mistakes.",
  "foot_note": "AstroDaily is made in India.",
  "links": "Links",
 },
 "hi": {
  "lang": "hi", "dir": "", "other": "en", "other_label": "English",
  "nav": [("", "होम"), ("privacy.html", "गोपनीयता"), ("terms.html", "शर्तें"), ("support.html", "सहायता")],
  "name": "AstroDaily",
  "home_title": "AstroDaily: आपका दैनिक वैदिक ज्योतिष साथी",
  "home_desc": "वैदिक ज्योतिष से आपका शांत दैनिक मार्गदर्शन: राशिफल, जन्म कुंडली, ग्रह कार्ड, मुहूर्त, AI गाइड और शांत ध्वनियाँ। हिन्दी और अंग्रेज़ी में।",
  "h1": "आपका शांत दैनिक साथी, <span class='glow'>वैदिक ज्योतिष</span> से",
  "lead": "आपके दिन का स्कोर, हर ग्रह का कार्ड, आपकी जन्म कुंडली, ज़रूरी कामों के लिए बेहतर दिन और समय, और सोने या ध्यान लगाने के लिए ध्वनियाँ। हिन्दी और अंग्रेज़ी में।",
  "soon": "ऐप पाएँ", "soon2": "Google Play पर",
  "feat_h": "आपको क्या मिलता है",
  "feats": [
   ("आज", "करियर, धन, रिश्ते, स्वास्थ्य और पढ़ाई में आपके दिन का स्कोर, और लिखा हुआ राशिफल।"),
   ("ग्रह कार्ड", "हर ग्रह के लिए सरल शब्दों में एक छोटा कार्ड, और आज आपके लिए उसका अर्थ।"),
   ("जन्म कुंडली", "आपकी कुंडली और हर ग्रह, राशि और भाव का मतलब, आसान भाषा में।"),
   ("कैलेंडर और मुहूर्त", "त्योहार, तिथि, और यात्रा, नई शुरुआत, गृह प्रवेश जैसे कामों के लिए बेहतर दिन और समय।"),
   ("गाइड से पूछें", "अपनी कुंडली और दिन के बारे में सवाल पूछें। गाइड एक AI है, कोई व्यक्ति नहीं।"),
   ("ध्वनियाँ", "बारिश, समुद्र, जंगल और भी बहुत कुछ, स्लीप और फ़ोकस टाइमर के साथ। स्क्रीन बंद होने पर भी बजती रहती हैं।"),
  ],
  "prem_h": "मुफ़्त में शुरू करें, प्रीमियम से और आगे बढ़ें",
  "prem_p": "कुंडली, आपके दिन का स्कोर और राशिफल की शुरुआत मुफ़्त है। प्रीमियम में पूरा लिखा राशिफल, हर ग्रह का कार्ड, कल के बाद का कैलेंडर, मुहूर्त, ज़्यादा चैट संदेश और पूरी ध्वनि लाइब्रेरी खुल जाती है।",
  "note": "AstroDaily मार्गदर्शन और चिंतन के लिए है। यह चिकित्सा, कानूनी, वित्तीय या मानसिक स्वास्थ्य की सलाह नहीं है, और AI गाइड से गलतियाँ हो सकती हैं।",
  "foot_note": "AstroDaily भारत में बना है।",
  "links": "लिंक",
 },
}

DOCS = {
 "en": {
  "privacy": ("Privacy Policy", """
<h2>What we keep</h2>
<ul>
<li><b>Sign-in:</b> your Google account id, email, name and picture link.</li>
<li><b>About you:</b> first name, last name, date of birth, gender (optional), language, and your home city.</li>
<li><b>Birth profiles:</b> the birth date, time and place (with its coordinates) that you enter for yourself or family, up to 5.</li>
<li><b>Chat:</b> the messages you send Dhruv and its replies, so a conversation can continue.</li>
<li><b>Chat photos (coming feature):</b> if you attach a photo, it is sent to Google Gemini with your message to write the answer. We do not save the photo itself; the chat keeps only a "[photo]" marker and your text. Do not send photos of documents or people you do not have permission to share.</li>
<li>On Android, you can ask Dhruv from a notification, and the question and reply are saved in your chat.</li>
<li><b>Feedback:</b> thumbs up or down on a day's card, and whether it felt accurate.</li>
<li><b>Reminders:</b> once you allow notifications on your phone, the daily reminder, planet alerts and a few extra tips (birthday, Moon days, a Sunday week preview, a bedtime sound reminder and an evening look at tomorrow, at most one a day) are on by default, and a weekday worship reminder is there if you turn it on, and you can switch them off in the Me tab. The latest messages we sent you are kept for up to 30 days so the bell in the app can show one you missed. We keep your reminder time and your phone's notification token.</li>
<li><b>Subscription:</b> your plan, when it ends, whether it renews, and the store's purchase token. Google Play takes the payment; we never see or hold your card details.</li>
<li><b>Offers:</b> We keep when you last opened the Premium page and use that and your Dhruv usage to decide when to send occasional Premium offers. You can turn them off with the Offers switch in Me.</li>
<li><b>Consent:</b> which version of these terms you agreed to, and when.</li>
<li><b>Usage and crashes:</b> which screens and features you use (for example opening a tab or playing a sound), your language, whether you have Premium, and crash reports with your phone model and Android version. This never includes your name, birth details or chat messages, and it is collected only after you sign in and agree to these terms. It also records whether the app was installed or opened after one of our ads, together with your phone's advertising ID, which goes to Meta (see below) so we can tell whether our ads work.</li>
</ul>
<p>We do not store your IP address (it is used briefly in memory to limit abuse).</p>

<h2>Why</h2>
<p>To sign you in, work out your Moon sign and chart, write your daily card, send the reminders you allow, answer your chat questions, give you the Premium features you paid for, find and fix crashes, see which features are used, and improve the rules and wording.</p>

<h2>Who else sees it</h2>
<ul>
<li><b>Nobody else sees your birth details.</b> We do not sell your data and we show no ads inside the app.</li>
<li><b>Google</b> handles sign-in and payments (Google Play). It also runs the AI model (Gemini) that writes Dhruv's answers. Your chat message and the recent conversation go to Gemini, together with a short summary of your day and chart (Moon sign, birth star, ascendant, current period, today's score and times, and your city), and, when you ask about compatibility or name a saved person, the names you gave your saved people with their Moon signs, birth stars and compatibility scores. If you attach a photo, the photo is sent to Gemini with that message to answer it; we do not store the photo. We do <b>not</b> send your name, email, birth date, birth time or coordinates.</li>
<li><b>Google (Firebase)</b> delivers push notifications once you allow them on your phone.</li>
<li><b>Google (Firebase Analytics and Crashlytics)</b> receives that usage and crash information.</li>
<li><b>Meta (Facebook SDK)</b> receives whether the app was installed or opened and your phone's advertising ID, so we can measure our own ads on Facebook and Instagram. It is switched on only after you sign in and agree, and off when you sign out.</li>
<li><b>Railway</b> hosts our servers and database. Data may be stored outside India.</li>
<li><b>GitHub</b> hosts the sound files. When a sound loads, GitHub can see your device's IP address, as with any web file.</li>
<li>Messages about self-harm are never sent to the model. They get a fixed reply with the Tele-MANAS helpline.</li>
</ul>

<h2>How long we keep it</h2>
<p>Until you delete it. You can delete a birth profile, a chat, or your whole account at any time from the app. Deleting the account removes everything above, with no recovery. We do not yet delete inactive accounts automatically. See <a href="delete-account.html">how to delete your account</a>.</p>

<h2>Your choices</h2>
<ul>
<li>See everything we hold about you: the export option in your account.</li>
<li>Change your name, date of birth, gender, language and city in the app.</li>
<li>Turn reminders off, delete a chat or profile, or delete your account.</li>
</ul>

<h2>Security</h2>
<p>Sessions use short-lived tokens, and the app stores them in your phone's secure storage. Traffic to our servers is encrypted. No system is perfectly secure.</p>

<h2>Children</h2>
<p>AstroDaily is not designed for children.</p>

<h2>Questions or complaints</h2>
<p>Write to <a href="mailto:{email}">{email}</a>.</p>
"""),
  "terms": ("Terms and Conditions", """
<h2>What AstroDaily is</h2>
<p>AstroDaily gives you a daily Vedic horoscope, good and avoid times for the day, a birth chart, a 3D solar system, calming sounds, and Dhruv, an AI astrologer you can ask questions. It is made for reflection and interest.</p>

<h2>It is not advice</h2>
<ul>
<li>Nothing in the app is medical, legal, financial or mental-health advice. Do not use it to decide those things.</li>
<li>Horoscope text, scores and times come from rules that are still being checked by a Jyotish reviewer. They can be wrong.</li>
<li>Dhruv is an AI, not a person or an astrologer. It can make mistakes. Check anything important yourself.</li>
<li>If you feel unsafe or are thinking of harming yourself, please call Tele-MANAS on 14416, or 112 in an emergency.</li>
</ul>

<h2>Your account</h2>
<ul>
<li>You sign in with Google. Keep your Google account secure; you are responsible for what happens through your account.</li>
<li>Give us your own details, or those of someone who has agreed. Do not use the app to harass, deceive or harm anyone, or to try to break or overload it.</li>
<li>You can delete your account at any time from the Me tab. This removes your account and everything in it, with no recovery.</li>
</ul>

<h2>Premium</h2>
<ul>
<li>Premium is a subscription sold through Google Play, monthly or yearly. The price you see in Google Play is the price you pay.</li>
<li>It renews until you cancel it in Google Play. Cancelling stops the next renewal and keeps your access until the end of the period you paid for.</li>
<li>Refunds follow Google Play's rules.</li>
</ul>

<h2>Your content</h2>
<p>The details and messages you enter remain yours. We use them only to run the app for you, as described in the <a href="privacy.html">Privacy Policy</a>.</p>

<h2>Sounds</h2>
<p>Some recordings in the sound library are shared by their authors under Creative Commons licences. The credit for each one is shown in the app next to the sound.</p>

<h2>The service</h2>
<p>We try to keep AstroDaily available and accurate, but we do not promise it will always work or be error free. We may change or stop features. We may suspend an account that breaks these terms.</p>

<h2>Changes</h2>
<p>If these terms change in a way that matters, the app will tell you and ask you to agree again.</p>

<h2>Questions or complaints</h2>
<p>Write to <a href="mailto:{email}">{email}</a>.</p>
"""),
  "delete-account": ("Delete your AstroDaily account", """
<h2>In the app</h2>
<ol>
<li>Open AstroDaily and sign in.</li>
<li>Go to the <b>Me</b> tab.</li>
<li>Tap <b>Delete my account</b> and confirm.</li>
</ol>
<p>This removes your account, sign-in sessions, birth profiles, chats, feedback, settings and subscription records from our servers. It cannot be undone.</p>

<h2>Without the app</h2>
<p>If you cannot open the app, write to <a href="mailto:{email}">{email}</a> from the email address you signed in with, with the subject "Delete my account". We will delete the account and reply to confirm.</p>

<h2>What is not deleted by us</h2>
<p>Google Play keeps its own purchase records for any subscription you bought. To stop a subscription, cancel it in Google Play. Deleting your AstroDaily account does not cancel it by itself.</p>

<h2>Questions</h2>
<p>See the <a href="privacy.html">Privacy Policy</a>, or write to <a href="mailto:{email}">{email}</a>.</p>
"""),
  "support": ("Support", """
<h2>Contact us</h2>
<p>For questions, problems, feedback or privacy requests, write to <a href="mailto:{email}">{email}</a>.</p>

<h2>Common questions</h2>
<ul>
<li><b>I want to delete my account.</b> See <a href="delete-account.html">how to delete your account</a>.</li>
<li><b>How do I cancel Premium?</b> Open Google Play, go to Payments and subscriptions, then Subscriptions, choose AstroDaily and tap Cancel. You keep Premium until the period you paid for ends.</li>
<li><b>The horoscope or a time looks wrong.</b> The rules are still being checked by a Jyotish reviewer. Tell us the date and what looked wrong.</li>
<li><b>Is Dhruv a real astrologer?</b> No, Dhruv is an AI and can make mistakes.</li>
</ul>
"""),
 },
 "hi": {
  "privacy": ("गोपनीयता नीति", """
<h2>हम क्या रखते हैं</h2>
<ul>
<li><b>साइन-इन:</b> आपके Google खाते की आईडी, ईमेल, नाम और तस्वीर का लिंक।</li>
<li><b>आपके बारे में:</b> पहला नाम, अंतिम नाम, जन्म तिथि, लिंग (वैकल्पिक), भाषा और आपका गृह शहर।</li>
<li><b>जन्म प्रोफ़ाइल:</b> जो जन्म तिथि, समय और स्थान (निर्देशांक सहित) आप अपने या परिवार के लिए डालते हैं, अधिकतम 5।</li>
<li><b>चैट:</b> Dhruv को भेजे आपके संदेश और उसके जवाब, ताकि बातचीत आगे जारी रह सके।</li>
<li><b>चैट फ़ोटो (आने वाली सुविधा):</b> यदि आप कोई फ़ोटो जोड़ते हैं, तो वह जवाब लिखने के लिए आपके संदेश के साथ Google Gemini को भेजी जाती है। हम फ़ोटो अपने पास नहीं रखते; चैट में केवल "[photo]" का निशान और आपका टेक्स्ट रहता है। दस्तावेज़ों या ऐसे लोगों की फ़ोटो न भेजें जिन्हें साझा करने की अनुमति आपके पास नहीं है।</li>
<li>Android पर, आप नोटिफ़िकेशन से Dhruv से पूछ सकते हैं, और सवाल व जवाब आपकी चैट में सहेजे जाते हैं।</li>
<li><b>प्रतिक्रिया:</b> किसी दिन के कार्ड पर पसंद या नापसंद, और वह सटीक लगा या नहीं।</li>
<li><b>रिमाइंडर:</b> जब आप अपने फ़ोन पर नोटिफ़िकेशन की अनुमति देते हैं, तो दैनिक रिमाइंडर और ग्रह अलर्ट डिफ़ॉल्ट रूप से चालू रहते हैं, और आप उन्हें Me टैब में बंद कर सकते हैं। हम आपका रिमाइंडर समय और आपके फ़ोन का नोटिफ़िकेशन टोकन रखते हैं।</li>
<li><b>सदस्यता:</b> आपकी योजना, वह कब समाप्त होती है, क्या वह नवीनीकृत होती है, और स्टोर का खरीद टोकन। भुगतान Google Play लेता है; हम आपके कार्ड का विवरण न देखते हैं, न रखते हैं।</li>
<li><b>ऑफ़र:</b> हम रखते हैं कि आपने प्रीमियम पेज आख़िरी बार कब खोला, और उसी तथा अपने Dhruv उपयोग के आधार पर तय करते हैं कि कभी-कभार प्रीमियम ऑफ़र कब भेजने हैं। आप उन्हें Me में ऑफ़र स्विच से बंद कर सकते हैं।</li>
<li><b>सहमति:</b> आपने इन शर्तों के किस संस्करण पर सहमति दी, और कब।</li>
<li><b>उपयोग और क्रैश:</b> आप कौन-सी स्क्रीन और सुविधाएँ इस्तेमाल करते हैं (जैसे कोई टैब खोलना या ध्वनि बजाना), आपकी भाषा, क्या आपके पास प्रीमियम है, और आपके फ़ोन के मॉडल व Android संस्करण के साथ क्रैश रिपोर्ट। इसमें आपका नाम, जन्म जानकारी या चैट संदेश कभी शामिल नहीं होते, और यह केवल साइन-इन करने और इन शर्तों पर सहमति देने के बाद इकट्ठा होता है। इसमें यह भी दर्ज होता है कि हमारा कोई विज्ञापन देखने के बाद ऐप इंस्टॉल या खोला गया या नहीं, और आपके फ़ोन की विज्ञापन आईडी, जो Meta को जाती है (नीचे देखें), ताकि हम जान सकें कि हमारे विज्ञापन काम करते हैं या नहीं।</li>
</ul>
<p>हम आपका IP पता संग्रहीत नहीं करते (दुरुपयोग रोकने के लिए उसे केवल थोड़ी देर मेमोरी में इस्तेमाल किया जाता है)।</p>

<h2>क्यों</h2>
<p>आपको साइन-इन कराने, आपकी चंद्र राशि और कुंडली निकालने, आपका दैनिक कार्ड लिखने, आपकी अनुमति से रिमाइंडर भेजने, आपके चैट सवालों का जवाब देने, आपके खरीदे प्रीमियम फ़ीचर देने, क्रैश ढूँढकर ठीक करने, यह देखने कि कौन-सी सुविधाएँ इस्तेमाल होती हैं, और नियमों व शब्दों को बेहतर बनाने के लिए।</p>

<h2>और कौन देखता है</h2>
<ul>
<li><b>आपकी जन्म जानकारी कोई और नहीं देखता।</b> हम आपका डेटा बेचते नहीं और ऐप के अंदर कोई विज्ञापन नहीं दिखाते।</li>
<li><b>Google</b> साइन-इन और भुगतान (Google Play) संभालता है। वही AI मॉडल (Gemini) भी चलाता है जो Dhruv के जवाब लिखता है। आपका चैट संदेश और हाल की बातचीत, आपके दिन और कुंडली के एक छोटे सार (चंद्र राशि, जन्म नक्षत्र, लग्न, वर्तमान दशा, आज का स्कोर और समय, और आपका शहर) के साथ Gemini को जाते हैं, और जब आप अनुकूलता पूछते हैं या किसी सहेजे व्यक्ति का नाम लेते हैं, तो आपके सहेजे लोगों के नाम उनकी चंद्र राशि, जन्म नक्षत्र और अनुकूलता स्कोर के साथ। यदि आप कोई फ़ोटो जोड़ते हैं, तो वह फ़ोटो उस संदेश के साथ जवाब देने के लिए Gemini को भेजी जाती है; हम फ़ोटो नहीं रखते। हम आपका नाम, ईमेल, जन्म तिथि, जन्म समय या निर्देशांक <b>नहीं</b> भेजते।</li>
<li><b>Google (Firebase)</b> आपके फ़ोन पर अनुमति देने के बाद पुश नोटिफ़िकेशन पहुँचाता है।</li>
<li><b>Google (Firebase Analytics और Crashlytics)</b> को यह उपयोग और क्रैश जानकारी मिलती है।</li>
<li><b>Meta (Facebook SDK)</b> को यह जानकारी मिलती है कि ऐप इंस्टॉल या खोला गया या नहीं, और आपके फ़ोन की विज्ञापन आईडी, ताकि हम Facebook और Instagram पर अपने विज्ञापनों को माप सकें। यह साइन-इन और सहमति के बाद ही चालू होता है, और साइन-आउट पर बंद हो जाता है।</li>
<li><b>Railway</b> हमारे सर्वर और डेटाबेस होस्ट करता है। डेटा भारत के बाहर भी संग्रहीत हो सकता है।</li>
<li><b>GitHub</b> ध्वनि फ़ाइलें होस्ट करता है। कोई ध्वनि लोड होने पर, किसी भी वेब फ़ाइल की तरह, GitHub आपके डिवाइस का IP पता देख सकता है।</li>
<li>खुद को नुकसान पहुँचाने से जुड़े संदेश कभी मॉडल को नहीं भेजे जाते। उन्हें Tele-MANAS हेल्पलाइन के साथ एक तय जवाब मिलता है।</li>
</ul>

<h2>हम इसे कितने समय रखते हैं</h2>
<p>जब तक आप इसे हटा न दें। आप ऐप से कभी भी जन्म प्रोफ़ाइल, चैट या पूरा खाता हटा सकते हैं। खाता हटाने पर ऊपर की सब जानकारी हट जाती है, वापसी संभव नहीं। हम अभी निष्क्रिय खाते अपने आप नहीं हटाते। देखें <a href="delete-account.html">खाता कैसे हटाएँ</a>।</p>

<h2>आपके विकल्प</h2>
<ul>
<li>हमारे पास आपकी जो भी जानकारी है, देखें: आपके खाते में एक्सपोर्ट का विकल्प।</li>
<li>ऐप में अपना नाम, जन्म तिथि, लिंग, भाषा और शहर बदलें।</li>
<li>रिमाइंडर बंद करें, चैट या प्रोफ़ाइल हटाएँ, या अपना खाता हटाएँ।</li>
</ul>

<h2>सुरक्षा</h2>
<p>सत्र छोटी अवधि के टोकन इस्तेमाल करते हैं, और ऐप उन्हें आपके फ़ोन के सुरक्षित भंडार में रखता है। हमारे सर्वरों तक ट्रैफ़िक एन्क्रिप्टेड है। कोई भी प्रणाली पूरी तरह सुरक्षित नहीं होती।</p>

<h2>बच्चे</h2>
<p>AstroDaily बच्चों के लिए नहीं बना है।</p>

<h2>सवाल या शिकायतें</h2>
<p><a href="mailto:{email}">{email}</a> पर लिखें।</p>
"""),
  "terms": ("नियम और शर्तें", """
<h2>AstroDaily क्या है</h2>
<p>AstroDaily आपको रोज़ का वैदिक राशिफल, दिन के अच्छे और टालने वाले समय, जन्म कुंडली, एक 3D सौरमंडल, शांत ध्वनियाँ, और Dhruv नाम का एक AI ज्योतिषी देता है जिससे आप सवाल पूछ सकते हैं। यह चिंतन और रुचि के लिए बना है।</p>

<h2>यह सलाह नहीं है</h2>
<ul>
<li>ऐप में कुछ भी चिकित्सा, कानूनी, वित्तीय या मानसिक स्वास्थ्य की सलाह नहीं है। इनके फ़ैसलों के लिए इसका इस्तेमाल न करें।</li>
<li>राशिफल का लिखा हुआ, स्कोर और समय उन नियमों से आते हैं जिनकी जाँच अभी एक ज्योतिष समीक्षक कर रहे हैं। वे गलत हो सकते हैं।</li>
<li>Dhruv एक AI है, कोई व्यक्ति या ज्योतिषी नहीं। उससे गलतियाँ हो सकती हैं। ज़रूरी बातें खुद जाँच लें।</li>
<li>यदि आप असुरक्षित महसूस करते हैं या खुद को नुकसान पहुँचाने की सोच रहे हैं, तो कृपया Tele-MANAS 14416 पर, या आपात स्थिति में 112 पर कॉल करें।</li>
</ul>

<h2>आपका खाता</h2>
<ul>
<li>आप Google से साइन-इन करते हैं। अपना Google खाता सुरक्षित रखें; आपके खाते से जो होता है उसकी ज़िम्मेदारी आपकी है।</li>
<li>हमें अपनी जानकारी दें, या उस व्यक्ति की जिसने सहमति दी हो। ऐप का इस्तेमाल किसी को परेशान करने, धोखा देने या नुकसान पहुँचाने, या उसे तोड़ने या ओवरलोड करने के लिए न करें।</li>
<li>आप Me टैब से कभी भी अपना खाता हटा सकते हैं। इससे आपका खाता और उसमें सब कुछ हट जाता है, वापसी संभव नहीं।</li>
</ul>

<h2>प्रीमियम</h2>
<ul>
<li>प्रीमियम Google Play से बिकने वाली सदस्यता है, मासिक या वार्षिक। Google Play में जो कीमत आप देखते हैं, वही आप चुकाते हैं।</li>
<li>यह तब तक नवीनीकृत होती रहती है जब तक आप Google Play में इसे रद्द नहीं करते। रद्द करने से अगला नवीनीकरण रुक जाता है और आपकी चुकाई अवधि के अंत तक पहुँच बनी रहती है।</li>
<li>रिफ़ंड Google Play के नियमों के अनुसार होते हैं।</li>
</ul>

<h2>आपकी सामग्री</h2>
<p>आपके डाले विवरण और संदेश आपके ही रहते हैं। हम उन्हें केवल आपके लिए ऐप चलाने में इस्तेमाल करते हैं, जैसा <a href="privacy.html">गोपनीयता नीति</a> में बताया है।</p>

<h2>ध्वनियाँ</h2>
<p>ध्वनि लाइब्रेरी की कुछ रिकॉर्डिंग उनके रचनाकारों ने Creative Commons लाइसेंस के तहत साझा की हैं। हर एक का श्रेय ऐप में उस ध्वनि के पास दिखाया जाता है।</p>

<h2>सेवा</h2>
<p>हम AstroDaily को उपलब्ध और सटीक रखने की कोशिश करते हैं, पर यह वादा नहीं करते कि यह हमेशा चलेगा या त्रुटि-रहित होगा। हम फ़ीचर बदल या बंद कर सकते हैं। जो खाता इन शर्तों को तोड़ता है, उसे हम निलंबित कर सकते हैं।</p>

<h2>बदलाव</h2>
<p>यदि इन शर्तों में कोई महत्वपूर्ण बदलाव होगा, तो ऐप आपको बताएगा और दोबारा सहमति माँगेगा।</p>

<h2>सवाल या शिकायतें</h2>
<p><a href="mailto:{email}">{email}</a> पर लिखें।</p>
"""),
  "delete-account": ("अपना AstroDaily खाता हटाएँ", """
<h2>ऐप में</h2>
<ol>
<li>AstroDaily खोलें और साइन-इन करें।</li>
<li><b>Me</b> टैब पर जाएँ।</li>
<li><b>Delete my account</b> (मेरा खाता हटाएँ) पर टैप करें और पुष्टि करें।</li>
</ol>
<p>इससे आपका खाता, साइन-इन सत्र, जन्म प्रोफ़ाइल, चैट, प्रतिक्रिया, सेटिंग और सदस्यता रिकॉर्ड हमारे सर्वरों से हट जाते हैं। इसे वापस नहीं किया जा सकता।</p>

<h2>ऐप के बिना</h2>
<p>यदि आप ऐप नहीं खोल सकते, तो जिस ईमेल से आपने साइन-इन किया था उससे <a href="mailto:{email}">{email}</a> पर "Delete my account" विषय के साथ लिखें। हम खाता हटाकर पुष्टि का जवाब देंगे।</p>

<h2>जो हमारी ओर से नहीं हटता</h2>
<p>आपकी खरीदी किसी भी सदस्यता का रिकॉर्ड Google Play अपने पास रखता है। सदस्यता रोकने के लिए उसे Google Play में रद्द करें। AstroDaily खाता हटाने से वह अपने आप रद्द नहीं होती।</p>

<h2>सवाल</h2>
<p><a href="privacy.html">गोपनीयता नीति</a> देखें, या <a href="mailto:{email}">{email}</a> पर लिखें।</p>
"""),
  "support": ("सहायता", """
<h2>हमसे संपर्क करें</h2>
<p>सवाल, समस्या, सुझाव या गोपनीयता अनुरोध के लिए <a href="mailto:{email}">{email}</a> पर लिखें।</p>

<h2>आम सवाल</h2>
<ul>
<li><b>मैं अपना खाता हटाना चाहता हूँ।</b> देखें <a href="delete-account.html">खाता कैसे हटाएँ</a>।</li>
<li><b>प्रीमियम कैसे रद्द करूँ?</b> Google Play खोलें, भुगतान और सदस्यताएँ में जाकर सदस्यताएँ चुनें, AstroDaily चुनें और रद्द करें पर टैप करें। आपने जितनी अवधि चुकाई है उसके अंत तक प्रीमियम बना रहता है।</li>
<li><b>राशिफल या कोई समय गलत लग रहा है।</b> नियमों की जाँच अभी एक ज्योतिष समीक्षक कर रहे हैं। हमें तारीख और जो गलत लगा वह बताएँ।</li>
<li><b>क्या Dhruv असली ज्योतिषी है?</b> नहीं, Dhruv एक AI है और उससे गलतियाँ हो सकती हैं।</li>
</ul>
"""),
 },
}
