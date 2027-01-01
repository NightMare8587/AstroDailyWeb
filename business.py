"""The pages about the business itself: who makes AstroDaily, what it costs, refunds, contact. {email} and {play} are filled in by build.py."""
BUSINESS = {
 "en": {
  "about": ("About us", """
<p>AstroDaily is a Vedic astrology app for Android, in English and Hindi. It is made by <b>Pulkit Loya</b>, an app developer in India.</p>
<h2>What we make</h2>
<p>The app works out your birth chart from your date, time and place of birth, and shows how each day looks for you: the good hours, the planets and the festivals. You can ask Dhruv, our AI astrologer, about your day or your chart in plain words.</p>
<h2>How we earn</h2>
<p>Through Premium, a paid subscription inside the app. There are no ads. See <a href="pricing.html">what it costs</a>.</p>
<p>Questions? <a href="contact.html">Contact us</a>.</p>
"""),
  "pricing": ("Pricing", """
<p>AstroDaily is free to download and use. Free, you get the first good date for your question, and you can ask Dhruv 3 questions on the first day and then 1 a day. Premium opens more, with unlimited Dhruv questions. You buy it inside the <a href="{play}" rel="noopener">Android app</a>, through Google Play; nothing is sold on this website.</p>
<dl class="facts"><dt>Free trial</dt><dd><b>3 days</b>, on the monthly plan only, if Google Play says you are eligible</dd><dt>Monthly</dt><dd><b>₹299</b> a month</dd><dt>Yearly</dt><dd><b>₹1,299</b> a year</dd></dl>
<h2>How payment works</h2>
<ul>
<li>You pay through Google Play, with a payment method in your Google account. The prices above are for India, in rupees. Google Play shows your price before you pay.</li>
<li>With the free trial, you pay nothing for 3 days. Then ₹299 is charged for the first month, unless you cancel before the trial ends.</li>
<li>Your plan renews every month or every year until you cancel.</li>
<li>Premium opens in the app once Google Play confirms your purchase. Nothing is shipped.</li>
</ul>
<p>You can cancel in Google Play, under Payments and subscriptions. See <a href="refunds.html">cancellation and refunds</a>.</p>
"""),
  "refunds": ("Cancellation and refunds", """
<h2>Cancel any time</h2>
<ol>
<li>Open Google Play and tap your profile picture.</li>
<li>Tap <b>Payments and subscriptions</b>, then <b>Subscriptions</b>.</li>
<li>Choose AstroDaily and cancel.</li>
</ol>
<p>Cancelling stops the next payment. You keep Premium until the end of the time you have paid for. To pay nothing, cancel before the 3-day free trial ends. Deleting the app or your AstroDaily account does not cancel the subscription.</p>
<h2>Refunds</h2>
<p>Payments for Premium are made through Google Play, so refund requests go through Google Play and follow its refund policy. See <a href="https://support.google.com/googleplay/answer/2479637?hl=en" rel="noopener">Google Play's refund help</a>.</p>
<p>If you need help, write to <a href="mailto:{email}">{email}</a> from the email address you use in the app, with the date, the amount and the order number from your Google Play receipt. If you paid through Razorpay in the past, write to us.</p>
"""),
  "contact": ("Contact us", """
<p>For questions about the app, a payment, a refund or your data, write to us. You can write in English or Hindi.</p>
<dl class="facts"><dt>Email</dt><dd><a href="mailto:{email}">{email}</a></dd><dt>Made by</dt><dd>Pulkit Loya, India</dd><dt>App</dt><dd><a href="{play}" rel="noopener">AstroDaily on Google Play</a></dd></dl>
<h2>So we can help faster</h2>
<ul>
<li>Write from the email address you use in the app.</li>
<li>For a payment, tell us the date, the amount and the Google Play order number. Never send your UPI PIN, card number or a one-time code.</li>
<li>For a problem in the app, tell us your phone model and what you saw.</li>
</ul>
<p>Common questions are answered on the <a href="support.html">Support</a> page.</p>
"""),
 },
 "hi": {
  "about": ("हमारे बारे में", """
<p>AstroDaily, Android के लिए वैदिक ज्योतिष का ऐप है, हिंदी और अंग्रेज़ी में। इसे भारत के ऐप डेवलपर <b>Pulkit Loya</b> ने बनाया है।</p>
<h2>हम क्या बनाते हैं</h2>
<p>ऐप आपकी जन्म तारीख, समय और जगह से आपकी कुंडली बनाता है और बताता है कि हर दिन आपके लिए कैसा है: अच्छे समय, ग्रह और त्योहार। आप हमारे AI ज्योतिषी ध्रुव से अपने दिन या कुंडली के बारे में आसान शब्दों में पूछ सकते हैं।</p>
<h2>हमारी कमाई</h2>
<p>ऐप के अंदर मिलने वाली सदस्यता, प्रीमियम से। ऐप में कोई विज्ञापन नहीं है। <a href="pricing.html">कीमत देखें</a>।</p>
<p>कोई सवाल है? <a href="contact.html">हमसे संपर्क करें</a>।</p>
"""),
  "pricing": ("कीमत", """
<p>AstroDaily डाउनलोड और इस्तेमाल करना मुफ़्त है। मुफ़्त में आपके सवाल की पहली अच्छी तारीख मिलती है, और ध्रुव से पहले दिन 3 सवाल, फिर रोज़ 1 सवाल पूछ सकते हैं। प्रीमियम से और भी खुलता है, और ध्रुव से जितने चाहें उतने सवाल पूछे जा सकते हैं। इसे <a href="{play}" rel="noopener">Android ऐप</a> के अंदर Google Play के ज़रिए ख़रीदा जाता है; इस वेबसाइट पर कुछ नहीं बिकता।</p>
<dl class="facts"><dt>मुफ़्त ट्रायल</dt><dd><b>3 दिन</b>, सिर्फ़ मासिक प्लान पर, अगर Google Play आपको योग्य मानता है</dd><dt>मासिक</dt><dd><b>₹299</b> हर महीने</dd><dt>वार्षिक</dt><dd><b>₹1,299</b> हर साल</dd></dl>
<h2>भुगतान कैसे होता है</h2>
<ul>
<li>आप Google Play के ज़रिए, अपने Google खाते के किसी भुगतान तरीके से भुगतान करते हैं। ऊपर की कीमतें भारत के लिए हैं, रुपये में। भुगतान से पहले Google Play आपको आपकी कीमत दिखाता है।</li>
<li>मुफ़्त ट्रायल में 3 दिन तक कुछ नहीं देना होता। उसके बाद पहले महीने के ₹299 लिए जाते हैं, अगर आपने ट्रायल ख़त्म होने से पहले रद्द न किया हो।</li>
<li>प्लान हर महीने या हर साल अपने आप जारी रहता है, जब तक आप रद्द न करें।</li>
<li>Google Play से ख़रीदारी पक्की होते ही ऐप में प्रीमियम खुल जाता है। कोई सामान नहीं भेजा जाता।</li>
</ul>
<p>रद्द करने के लिए Google Play में "पेमेंट और सदस्यताएं" (Payments and subscriptions) में जाएँ। <a href="refunds.html">रद्द करना और रिफ़ंड</a> देखें।</p>
"""),
  "refunds": ("रद्द करना और रिफ़ंड", """
<h2>जब चाहें रद्द करें</h2>
<ol>
<li>Google Play खोलें और अपनी प्रोफ़ाइल तस्वीर पर टैप करें।</li>
<li><b>पेमेंट और सदस्यताएं</b> (Payments and subscriptions), फिर <b>सदस्यताएं</b> (Subscriptions) पर टैप करें।</li>
<li>AstroDaily चुनें और रद्द करें।</li>
</ol>
<p>रद्द करने से अगला भुगतान रुक जाता है। जितने समय का भुगतान हो चुका है, उसके अंत तक प्रीमियम चलता रहता है। अगर कुछ नहीं चुकाना चाहते, तो 3 दिन का मुफ़्त ट्रायल ख़त्म होने से पहले रद्द करें। ऐप या अपना AstroDaily खाता हटाने से सदस्यता रद्द नहीं होती।</p>
<h2>रिफ़ंड</h2>
<p>प्रीमियम का भुगतान Google Play से होता है, इसलिए रिफ़ंड का अनुरोध Google Play के ज़रिए होता है और उस पर Google Play की रिफ़ंड नीति लागू होती है। <a href="https://support.google.com/googleplay/answer/2479637?hl=hi" rel="noopener">Google Play की रिफ़ंड सहायता</a> देखें।</p>
<p>मदद चाहिए, तो ऐप में इस्तेमाल होने वाले ईमेल से <a href="mailto:{email}">{email}</a> पर लिखें, और तारीख, रकम और Google Play की रसीद वाला ऑर्डर नंबर बताएँ। अगर आपने पहले Razorpay से भुगतान किया था, तो हमें लिखें।</p>
"""),
  "contact": ("संपर्क करें", """
<p>ऐप, भुगतान, रिफ़ंड या अपने डेटा के बारे में कोई भी सवाल हो, हमें लिखें। आप हिंदी या अंग्रेज़ी में लिख सकते हैं।</p>
<dl class="facts"><dt>ईमेल</dt><dd><a href="mailto:{email}">{email}</a></dd><dt>बनाने वाले</dt><dd>Pulkit Loya, भारत</dd><dt>ऐप</dt><dd><a href="{play}" rel="noopener">Google Play पर AstroDaily</a></dd></dl>
<h2>ताकि हम जल्दी मदद कर सकें</h2>
<ul>
<li>उसी ईमेल से लिखें जो आप ऐप में इस्तेमाल करते हैं।</li>
<li>भुगतान के लिए तारीख, रकम और Google Play का ऑर्डर नंबर बताएँ। अपना UPI PIN, कार्ड नंबर या OTP कभी न भेजें।</li>
<li>ऐप में कोई दिक़्क़त हो, तो फ़ोन का मॉडल और जो दिखा वह बताएँ।</li>
</ul>
<p>आम सवालों के जवाब <a href="support.html">सहायता</a> पेज पर हैं।</p>
"""),
 },
}
