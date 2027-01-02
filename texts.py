"""Titles and small labels of the site, and the policy pages (English and Hindi). The home page's words are in home.py."""
T = {
 "en": {
  "other": "hi", "other_label": "हिन्दी", "get": "Get the app",
  "home_title": "AstroDaily: ask Dhruv, your AI Vedic astrologer",
  "home_desc": "Ask Dhruv, an AI Vedic astrologer, about your day and your Kundli. See today's good times, Rahu Kaal and the planets in 3D. In English and Hindi.",
  "foot_note": "AstroDaily is made in India.",
 },
 "hi": {
  "other": "en", "other_label": "English", "get": "ऐप पाएँ",
  "home_title": "AstroDaily: ध्रुव से पूछें, आपका AI वैदिक ज्योतिषी",
  "home_desc": "AI वैदिक ज्योतिषी ध्रुव से अपने दिन और कुंडली के बारे में पूछें। आज के शुभ समय, राहु काल और ग्रहों को 3D में देखें। हिन्दी और अंग्रेज़ी में।",
  "foot_note": "AstroDaily भारत में बना है।",
 },
}

DOCS = {
 "en": {
  "privacy": ("Privacy Policy", """
<h2>What we keep</h2>
<ul>
<li><b>Sign-in:</b> your Google account id, email, name and picture link.</li>
<li><b>About you:</b> first name, last name, date of birth, gender (optional), language, and your home city.</li>
<li><b>Birth profiles:</b> the birth date, time and place (with its coordinates) that you enter for yourself, family or friends, and how each person is related to you if you say, up to 10 people including you.</li>
<li><b>Chat:</b> the messages you send Dhruv and its replies, so a conversation can continue.</li>
<li><b>Chat photos:</b> if you attach a photo, it is sent to Google Gemini with your message to write the answer. We do not save the photo itself; the chat keeps only a "[photo]" marker and your text. Do not send photos of documents or people you do not have permission to share.</li>
<li>On Android, you can ask Dhruv from a notification, and the question and reply are saved in your chat.</li>
<li><b>Feedback:</b> thumbs up or down on a day's card, and whether it felt accurate.</li>
<li><b>Reminders:</b> once you allow notifications on your phone, the daily reminder, planet alerts and a few extra tips (birthday, Moon days, a Sunday week preview, a bedtime sound reminder and an evening look at tomorrow, at most one a day in older app versions) are on by default, and a weekday worship reminder is there if you turn it on, and you can switch them off in the Me tab. In newer app versions these are part of up to six notifications a day, which also bring ideas from the app and the sky; in the Me tab you can choose All, Fewer or Off, and with Off, reminders you asked for (such as worship and fasts) and the trial-ending reminder still come. The latest messages we sent you are kept for up to 30 days so the bell in the app can show one you missed. We keep your reminder time and your phone's notification token.</li>
<li><b>Notification activity:</b> when you last opened the app, and when you had last opened it on an earlier day; the last time you opened each feature that a notification can be about; and, for each such notification we sent you, which message it was, when you tapped it and when the screen it points to opened. We use this to choose what to send you and how often.</li>
<li><b>Subscription:</b> your plan, when it ends, whether it renews, and the store's purchase or subscription id. Google Play takes the payment; we never see or hold your card or bank details.</li>
<li><b>Offers:</b> We keep when you last opened the Premium page and use that and your Dhruv usage to decide when to send occasional Premium offers. You can turn them off with the Offers switch in Me.</li>
<li><b>Consent:</b> which version of these terms you agreed to, and when.</li>
<li><b>Usage and crashes:</b> which screens and features you use (for example opening a tab or playing a sound), your language, whether you have Premium, and crash reports with your phone model and Android version. This never includes your name, birth details or chat messages, and it is collected only after you sign in and agree to these terms. Installs, opens, free-trial starts and your phone's advertising ID also go to Meta (see below) so we can tell whether our ads work.</li>
</ul>
<p>We do not store your IP address (it is used briefly in memory to limit abuse).</p>

<h2>Why</h2>
<p>To sign you in, work out your Moon sign and chart, write your daily card, send the reminders you allow, answer your chat questions, give you the Premium features you paid for, find and fix crashes, see which features are used, and improve the rules and wording.</p>

<h2>Who else sees it</h2>
<ul>
<li><b>Nobody else sees your birth details.</b> We do not sell your data and we show no ads inside the app.</li>
<li><b>Google</b> handles sign-in and payments (Google Play). It also runs the AI model (Gemini) that writes Dhruv's answers. Your chat message and the recent conversation go to Gemini, together with a short summary of your day and chart (Moon sign, birth star, ascendant, current period, today's score and times, and your city), and, when you ask about compatibility or name a saved person, the names you gave your saved people with their Moon signs, birth stars and compatibility scores. If you attach a photo, the photo is sent to Gemini with that message to answer it; we do not store the photo. If you write your own question under "Something else" when you start, that text is sent to Gemini to work out its topic; we do not save it. We do <b>not</b> send your name, email, birth date, birth time or coordinates.</li>
<li>If you paid through <b>Razorpay</b> in the past, it received your email address and the payment details you entered in its checkout.</li>
<li><b>Google (Firebase)</b> delivers push notifications once you allow them on your phone.</li>
<li><b>Google (Firebase Analytics and Crashlytics)</b> receives that usage and crash information.</li>
<li><b>Meta (Facebook SDK)</b> receives app installs and opens, that a free trial started and its price, your phone's advertising ID, and an identifier the SDK makes for the app, so we can measure our own ads on Facebook and Instagram. It is switched on only after you sign in and agree, and off when you sign out. You can delete or reset the advertising ID in your Android settings.</li>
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
<li>Horoscope text, scores and times are for guidance. They are based on traditional rules and are not a guarantee.</li>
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
<li>Premium is a subscription, monthly or yearly, bought in the app through Google Play. The price shown before you pay is the price you pay. See <a href="pricing.html">Pricing</a>.</li>
<li>The monthly plan has a 3-day free trial for people Google Play says are eligible. The monthly price is charged when the trial ends unless you cancel before that.</li>
<li>It renews until you cancel it in Google Play, under Payments and subscriptions. Cancelling stops the next renewal and keeps your access until the end of the period you paid for, or of your trial.</li>
<li>Refunds are explained in <a href="refunds.html">Cancellation and refunds</a>.</li>
<li>If you paid through Razorpay in the past and need help with that payment or its auto-pay, write to <a href="mailto:{email}">{email}</a>.</li>
</ul>

<h2>Your content</h2>
<p>The details and messages you enter remain yours. We use them only to run the app for you, as described in the <a href="privacy.html">Privacy Policy</a>.</p>

<h2>Sounds</h2>
<p>Some recordings in the sound library are shared by their authors under Creative Commons licences. The credit for each one is shown in the app next to the sound.</p>

<h2>The service</h2>
<p>We try to keep AstroDaily available and working well, but we do not promise it will always work or be error free. We may change or stop features. We may suspend an account that breaks these terms.</p>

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
<p>Google Play keeps its own records of payments you made. Deleting your AstroDaily account does not cancel a Google Play subscription: cancel it in Google Play, under Payments and subscriptions.</p>

<h2>Questions</h2>
<p>See the <a href="privacy.html">Privacy Policy</a>, or write to <a href="mailto:{email}">{email}</a>.</p>
"""),
  "support": ("Support", """
<h2>Contact us</h2>
<p>For questions, problems, feedback or privacy requests, write to <a href="mailto:{email}">{email}</a>.</p>

<h2>Common questions</h2>
<ul>
<li><b>I want to delete my account.</b> See <a href="delete-account.html">how to delete your account</a>.</li>
<li><b>How do I cancel Premium?</b> In Google Play, open Payments and subscriptions, then Subscriptions, choose AstroDaily and cancel. Deleting the app does not cancel it. You keep Premium until the end of the period you paid for, or of your trial. See <a href="refunds.html">cancellation and refunds</a>.</li>
<li><b>I paid through Razorpay earlier.</b> Write to us and we will help.</li>
<li><b>The horoscope or a time looks wrong.</b> They are for guidance, based on traditional rules, and are not a guarantee. Tell us the date and what looked wrong.</li>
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
<li><b>जन्म प्रोफ़ाइल:</b> जो जन्म तिथि, समय और स्थान (निर्देशांक सहित) आप अपने, परिवार या दोस्तों के लिए डालते हैं, और अगर आप बताएँ तो हर व्यक्ति से आपका रिश्ता, आपको मिलाकर अधिकतम 10 लोग।</li>
<li><b>चैट:</b> ध्रुव को भेजे आपके संदेश और उसके जवाब, ताकि बातचीत आगे जारी रह सके।</li>
<li><b>चैट फ़ोटो:</b> यदि आप कोई फ़ोटो जोड़ते हैं, तो वह जवाब लिखने के लिए आपके संदेश के साथ Google Gemini को भेजी जाती है। हम फ़ोटो अपने पास नहीं रखते; चैट में केवल "[photo]" का निशान और आपका टेक्स्ट रहता है। दस्तावेज़ों या ऐसे लोगों की फ़ोटो न भेजें जिन्हें साझा करने की अनुमति आपके पास नहीं है।</li>
<li>Android पर, आप नोटिफ़िकेशन से ध्रुव से पूछ सकते हैं, और सवाल व जवाब आपकी चैट में सहेजे जाते हैं।</li>
<li><b>प्रतिक्रिया:</b> किसी दिन के कार्ड पर पसंद या नापसंद, और वह सटीक लगा या नहीं।</li>
<li><b>रिमाइंडर:</b> जब आप अपने फ़ोन पर नोटिफ़िकेशन की अनुमति देते हैं, तो दैनिक रिमाइंडर, ग्रह अलर्ट और कुछ अतिरिक्त सुझाव (जन्मदिन, चंद्रमा के खास दिन, रविवार को आने वाले हफ़्ते की झलक, सोते समय ध्वनि की याद और शाम को कल पर एक नज़र, पुराने ऐप वर्शन में दिन में अधिकतम एक) डिफ़ॉल्ट रूप से चालू रहते हैं। हफ़्ते के दिन के हिसाब से उपासना का रिमाइंडर भी है, जो आपके चालू करने पर ही आता है। आप इन्हें Me टैब में बंद कर सकते हैं। नए ऐप वर्शन में ये दिन के अधिकतम छह नोटिफ़िकेशन का हिस्सा होते हैं, जिनमें ऐप और आकाश से जुड़े सुझाव भी आते हैं; Me टैब में आप सभी, कम या बंद चुन सकते हैं, और बंद चुनने पर भी आपके माँगे हुए रिमाइंडर (जैसे उपासना और व्रत) और ट्रायल ख़त्म होने का रिमाइंडर आते हैं। हमने आपको जो हाल के संदेश भेजे हैं, वे अधिकतम 30 दिन तक रखे जाते हैं, ताकि कोई संदेश छूट जाए तो ऐप की घंटी में दिख सके। हम आपका रिमाइंडर समय और आपके फ़ोन का नोटिफ़िकेशन टोकन रखते हैं।</li>
<li><b>नोटिफ़िकेशन से जुड़ी गतिविधि:</b> आपने ऐप आख़िरी बार कब खोला, और उससे पहले के किसी दिन आख़िरी बार कब खोला था; जिन सुविधाओं के बारे में नोटिफ़िकेशन आ सकता है, उनमें से हर एक आपने आख़िरी बार कब खोली; और हमारे भेजे ऐसे हर नोटिफ़िकेशन के लिए वह कौन-सा संदेश था, आपने उसे कब टैप किया और उससे जुड़ी स्क्रीन कब खुली। इससे हम तय करते हैं कि आपको क्या भेजें और कितनी बार।</li>
<li><b>सदस्यता:</b> आपकी योजना, वह कब समाप्त होती है, क्या वह नवीनीकृत होती है, और स्टोर की खरीद या सदस्यता आईडी। भुगतान Google Play लेता है; हम आपके कार्ड या बैंक का विवरण न देखते हैं, न रखते हैं।</li>
<li><b>ऑफ़र:</b> हम रखते हैं कि आपने प्रीमियम पेज आख़िरी बार कब खोला, और उसी तथा अपने ध्रुव उपयोग के आधार पर तय करते हैं कि कभी-कभार प्रीमियम ऑफ़र कब भेजने हैं। आप उन्हें Me में ऑफ़र स्विच से बंद कर सकते हैं।</li>
<li><b>सहमति:</b> आपने इन शर्तों के किस संस्करण पर सहमति दी, और कब।</li>
<li><b>उपयोग और क्रैश:</b> आप कौन-सी स्क्रीन और सुविधाएँ इस्तेमाल करते हैं (जैसे कोई टैब खोलना या ध्वनि बजाना), आपकी भाषा, क्या आपके पास प्रीमियम है, और आपके फ़ोन के मॉडल व Android संस्करण के साथ क्रैश रिपोर्ट। इसमें आपका नाम, जन्म जानकारी या चैट संदेश कभी शामिल नहीं होते, और यह केवल साइन-इन करने और इन शर्तों पर सहमति देने के बाद इकट्ठा होता है। ऐप इंस्टॉल होने, खुलने और मुफ़्त ट्रायल शुरू होने की जानकारी और आपके फ़ोन की विज्ञापन आईडी Meta को भी जाती है (नीचे देखें), ताकि हम जान सकें कि हमारे विज्ञापन काम करते हैं या नहीं।</li>
</ul>
<p>हम आपका IP पता संग्रहीत नहीं करते (दुरुपयोग रोकने के लिए उसे केवल थोड़ी देर मेमोरी में इस्तेमाल किया जाता है)।</p>

<h2>क्यों</h2>
<p>आपको साइन-इन कराने, आपकी चंद्र राशि और कुंडली निकालने, आपका दैनिक कार्ड लिखने, आपकी अनुमति से रिमाइंडर भेजने, आपके चैट सवालों का जवाब देने, आपके खरीदे प्रीमियम फ़ीचर देने, क्रैश ढूँढकर ठीक करने, यह देखने कि कौन-सी सुविधाएँ इस्तेमाल होती हैं, और नियमों व शब्दों को बेहतर बनाने के लिए।</p>

<h2>और कौन देखता है</h2>
<ul>
<li><b>आपकी जन्म जानकारी कोई और नहीं देखता।</b> हम आपका डेटा बेचते नहीं और ऐप के अंदर कोई विज्ञापन नहीं दिखाते।</li>
<li><b>Google</b> साइन-इन और भुगतान (Google Play) संभालता है। वही AI मॉडल (Gemini) भी चलाता है जो ध्रुव के जवाब लिखता है। आपका चैट संदेश और हाल की बातचीत, आपके दिन और कुंडली के एक छोटे सार (चंद्र राशि, जन्म नक्षत्र, लग्न, वर्तमान दशा, आज का स्कोर और समय, और आपका शहर) के साथ Gemini को जाते हैं, और जब आप अनुकूलता पूछते हैं या किसी सहेजे व्यक्ति का नाम लेते हैं, तो आपके सहेजे लोगों के नाम उनकी चंद्र राशि, जन्म नक्षत्र और अनुकूलता स्कोर के साथ। यदि आप कोई फ़ोटो जोड़ते हैं, तो वह फ़ोटो उस संदेश के साथ जवाब देने के लिए Gemini को भेजी जाती है; हम फ़ोटो नहीं रखते। अगर आप शुरुआत में "कुछ और" के तहत अपना सवाल लिखते हैं, तो वह लिखा हुआ सवाल उसका विषय समझने के लिए Gemini को भेजा जाता है; हम उसे सहेजते नहीं। हम आपका नाम, ईमेल, जन्म तिथि, जन्म समय या निर्देशांक <b>नहीं</b> भेजते।</li>
<li>अगर आपने पहले <b>Razorpay</b> से भुगतान किया था, तो उसे आपका ईमेल पता और उसके भुगतान पेज पर डाली गई जानकारी मिली थी।</li>
<li><b>Google (Firebase)</b> आपके फ़ोन पर अनुमति देने के बाद पुश नोटिफ़िकेशन पहुँचाता है।</li>
<li><b>Google (Firebase Analytics और Crashlytics)</b> को यह उपयोग और क्रैश जानकारी मिलती है।</li>
<li><b>Meta (Facebook SDK)</b> को यह जानकारी मिलती है कि ऐप इंस्टॉल हुआ और खोला गया, मुफ़्त ट्रायल शुरू हुआ और उसकी कीमत, आपके फ़ोन की विज्ञापन आईडी, और SDK का ऐप के लिए बनाया गया एक पहचान-कोड, ताकि हम Facebook और Instagram पर अपने विज्ञापनों को माप सकें। यह साइन-इन और सहमति के बाद ही चालू होता है, और साइन-आउट पर बंद हो जाता है। आप अपने Android की सेटिंग में विज्ञापन आईडी हटा या रीसेट कर सकते हैं।</li>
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
<p>AstroDaily आपको रोज़ का वैदिक राशिफल, दिन के अच्छे और टालने वाले समय, जन्म कुंडली, एक 3D सौरमंडल, शांत ध्वनियाँ, और ध्रुव नाम का एक AI ज्योतिषी देता है जिससे आप सवाल पूछ सकते हैं। यह चिंतन और रुचि के लिए बना है।</p>

<h2>यह सलाह नहीं है</h2>
<ul>
<li>ऐप में कुछ भी चिकित्सा, कानूनी, वित्तीय या मानसिक स्वास्थ्य की सलाह नहीं है। इनके फ़ैसलों के लिए इसका इस्तेमाल न करें।</li>
<li>राशिफल का लिखा पाठ, स्कोर और समय मार्गदर्शन के लिए हैं। ये पारंपरिक नियमों पर आधारित हैं और कोई गारंटी नहीं हैं।</li>
<li>ध्रुव एक AI है, कोई व्यक्ति या ज्योतिषी नहीं। उससे गलतियाँ हो सकती हैं। ज़रूरी बातें खुद जाँच लें।</li>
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
<li>प्रीमियम मासिक या वार्षिक सदस्यता है, जो ऐप में Google Play के ज़रिए ख़रीदी जाती है। भुगतान से पहले जो कीमत दिखती है, वही आप चुकाते हैं। <a href="pricing.html">कीमत</a> देखें।</li>
<li>मासिक प्लान में 3 दिन का मुफ़्त ट्रायल है, उन लोगों के लिए जिन्हें Google Play योग्य मानता है। ट्रायल ख़त्म होने पर मासिक कीमत ली जाती है, अगर आपने उससे पहले रद्द न किया हो।</li>
<li>सदस्यता तब तक जारी रहती है जब तक आप उसे Google Play में "पेमेंट और सदस्यताएं" (Payments and subscriptions) में जाकर रद्द न करें। रद्द करने से अगला भुगतान रुक जाता है, और चुकाई अवधि या ट्रायल के अंत तक पहुँच बनी रहती है।</li>
<li>रिफ़ंड की जानकारी <a href="refunds.html">रद्द करना और रिफ़ंड</a> पेज पर है।</li>
<li>अगर आपने पहले Razorpay से भुगतान किया था और उस भुगतान या उसके ऑटो-पे में मदद चाहिए, तो <a href="mailto:{email}">{email}</a> पर लिखें।</li>
</ul>

<h2>आपकी सामग्री</h2>
<p>आपके डाले विवरण और संदेश आपके ही रहते हैं। हम उन्हें केवल आपके लिए ऐप चलाने में इस्तेमाल करते हैं, जैसा <a href="privacy.html">गोपनीयता नीति</a> में बताया है।</p>

<h2>ध्वनियाँ</h2>
<p>ध्वनि लाइब्रेरी की कुछ रिकॉर्डिंग उनके रचनाकारों ने Creative Commons लाइसेंस के तहत साझा की हैं। हर एक का श्रेय ऐप में उस ध्वनि के पास दिखाया जाता है।</p>

<h2>सेवा</h2>
<p>हम AstroDaily को उपलब्ध और ठीक से चलता रखने की कोशिश करते हैं, पर यह वादा नहीं करते कि यह हमेशा चलेगा या त्रुटि-रहित होगा। हम फ़ीचर बदल या बंद कर सकते हैं। जो खाता इन शर्तों को तोड़ता है, उसे हम निलंबित कर सकते हैं।</p>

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
<p>आपके किए भुगतानों का रिकॉर्ड Google Play अपने पास रखता है। AstroDaily खाता हटाने से Google Play की सदस्यता रद्द नहीं होती: उसे Google Play में "पेमेंट और सदस्यताएं" (Payments and subscriptions) में रद्द करें।</p>

<h2>सवाल</h2>
<p><a href="privacy.html">गोपनीयता नीति</a> देखें, या <a href="mailto:{email}">{email}</a> पर लिखें।</p>
"""),
  "support": ("सहायता", """
<h2>हमसे संपर्क करें</h2>
<p>सवाल, समस्या, सुझाव या गोपनीयता अनुरोध के लिए <a href="mailto:{email}">{email}</a> पर लिखें।</p>

<h2>आम सवाल</h2>
<ul>
<li><b>मैं अपना खाता हटाना चाहता हूँ।</b> देखें <a href="delete-account.html">खाता कैसे हटाएँ</a>।</li>
<li><b>प्रीमियम कैसे रद्द करूँ?</b> Google Play में "पेमेंट और सदस्यताएं" (Payments and subscriptions) खोलें, फिर "सदस्यताएं" में AstroDaily चुनकर रद्द करें। ऐप हटाने से सदस्यता रद्द नहीं होती। चुकाई अवधि या ट्रायल के अंत तक प्रीमियम बना रहता है। <a href="refunds.html">रद्द करना और रिफ़ंड</a> देखें।</li>
<li><b>मैंने पहले Razorpay से भुगतान किया था।</b> हमें लिखें, हम मदद करेंगे।</li>
<li><b>राशिफल या कोई समय गलत लग रहा है।</b> ये मार्गदर्शन के लिए हैं, पारंपरिक नियमों पर आधारित हैं और कोई गारंटी नहीं हैं। हमें तारीख और जो गलत लगा वह बताएँ।</li>
<li><b>क्या ध्रुव असली ज्योतिषी है?</b> नहीं, ध्रुव एक AI है और उससे गलतियाँ हो सकती हैं।</li>
</ul>
"""),
 },
}
