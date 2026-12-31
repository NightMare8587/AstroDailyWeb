"""The pages about the business itself: who makes AstroDaily, what it costs, refunds, contact. {email} and {play} are filled in by build.py."""
BUSINESS = {
 "en": {
  "about": ("About us", """
<p>AstroDaily is a Vedic astrology app for Android, in English and Hindi. It is made by <b>Pulkit Loya</b>, an app developer in India.</p>
<h2>What we make</h2>
<p>The app works out your birth chart from your date, time and place of birth, and shows how each day looks for you: the good hours, the planets and the festivals. You can ask Dhruv, our AI astrologer, about your day or your chart in plain words.</p>
<h2>How we earn</h2>
<p>Through Premium, a paid subscription inside the app. There are no ads. See <a href="pricing.html">what it costs</a>.</p>
<h2>The name on your payment</h2>
<p>When you pay by UPI, your UPI app may show the name <b>Pulkit Loya</b> instead of AstroDaily. That is us.</p>
<p>Questions? <a href="contact.html">Contact us</a>.</p>
"""),
  "pricing": ("Pricing", """
<p>AstroDaily is free to download. Premium opens everything in the app. You buy it inside the <a href="{play}" rel="noopener">Android app</a>; nothing is sold on this website.</p>
<dl class="facts"><dt>Trial</dt><dd><b>₹1</b> for 1 day, once per person</dd><dt>Monthly</dt><dd><b>₹299</b> a month</dd><dt>Yearly</dt><dd><b>₹1,299</b> a year</dd></dl>
<h2>How payment works</h2>
<ul>
<li>You pay in the app with UPI or a card, through Razorpay. Prices are in Indian rupees.</li>
<li>If you start with the trial, you pay ₹1 and approve auto-pay. After 1 day the price of your plan is charged, unless you cancel before that.</li>
<li>Your plan then renews every month or every year until you cancel. Auto-pay also ends by itself after 12 monthly or 2 yearly payments, and you can subscribe again.</li>
<li>Premium opens in the app as soon as the payment goes through. Nothing is shipped.</li>
</ul>
<p>The app always shows the price before you pay. See also <a href="refunds.html">cancellation and refunds</a>.</p>
"""),
  "refunds": ("Cancellation and refunds", """
<h2>Cancel any time</h2>
<ul>
<li><b>In the app:</b> open the <b>Me</b> tab, then Premium, and tap <b>Cancel auto-pay</b>.</li>
<li><b>In your UPI app:</b> open the auto-pay section and cancel it there.</li>
<li><b>Bought through Google Play:</b> cancel it in Google Play, under Subscriptions.</li>
</ul>
<p>Cancelling stops the next payment. You keep Premium until the end of the time you have paid for. To pay only ₹1, cancel before the 1-day trial ends.</p>
<h2>Refunds</h2>
<ul>
<li><b>Charged twice, or charged by mistake:</b> we refund that payment in full.</li>
<li><b>Any other plan payment:</b> write to us within 7 days of the payment and tell us what went wrong. We look at each request and answer by email.</li>
<li><b>The ₹1 trial</b> is not refunded, unless it was charged twice or by mistake.</li>
<li><b>Google Play purchases</b> follow Google Play's refund rules.</li>
</ul>
<h2>How to ask</h2>
<p>Write to <a href="mailto:{email}">{email}</a> from the email address you use in the app, with the date and amount of the payment. An approved refund goes back to the account or card you paid with. Banks usually take 5 to 7 working days to show it.</p>
"""),
  "contact": ("Contact us", """
<p>For questions about the app, a payment, a refund or your data, write to us. You can write in English or Hindi.</p>
<dl class="facts"><dt>Email</dt><dd><a href="mailto:{email}">{email}</a></dd><dt>Made by</dt><dd>Pulkit Loya, India</dd><dt>App</dt><dd><a href="{play}" rel="noopener">AstroDaily on Google Play</a></dd></dl>
<h2>So we can help faster</h2>
<ul>
<li>Write from the email address you use in the app.</li>
<li>For a payment, tell us the date and the amount. Never send your UPI PIN, card number or a one-time code.</li>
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
<h2>भुगतान में दिखने वाला नाम</h2>
<p>UPI से भुगतान करते समय आपके UPI ऐप में AstroDaily की जगह <b>Pulkit Loya</b> नाम दिख सकता है। यह हम ही हैं।</p>
<p>कोई सवाल है? <a href="contact.html">हमसे संपर्क करें</a>।</p>
"""),
  "pricing": ("कीमत", """
<p>AstroDaily डाउनलोड करना मुफ़्त है। प्रीमियम से ऐप की हर चीज़ खुल जाती है। इसे <a href="{play}" rel="noopener">Android ऐप</a> के अंदर ख़रीदा जाता है; इस वेबसाइट पर कुछ नहीं बिकता।</p>
<dl class="facts"><dt>ट्रायल</dt><dd>1 दिन के लिए <b>₹1</b>, हर व्यक्ति को एक बार</dd><dt>मासिक</dt><dd><b>₹299</b> हर महीने</dd><dt>वार्षिक</dt><dd><b>₹1,299</b> हर साल</dd></dl>
<h2>भुगतान कैसे होता है</h2>
<ul>
<li>आप ऐप में Razorpay के ज़रिए UPI या कार्ड से भुगतान करते हैं। कीमतें भारतीय रुपये में हैं।</li>
<li>ट्रायल से शुरू करने पर आप ₹1 देते हैं और ऑटो-पे की मंज़ूरी देते हैं। 1 दिन बाद आपके प्लान की कीमत ली जाती है, अगर आपने उससे पहले रद्द न किया हो।</li>
<li>इसके बाद प्लान हर महीने या हर साल अपने आप जारी रहता है, जब तक आप रद्द न करें। 12 मासिक या 2 वार्षिक भुगतान के बाद ऑटो-पे अपने आप ख़त्म हो जाता है, और आप फिर से सदस्यता ले सकते हैं।</li>
<li>भुगतान होते ही ऐप में प्रीमियम खुल जाता है। कोई सामान नहीं भेजा जाता।</li>
</ul>
<p>भुगतान से पहले ऐप हमेशा कीमत दिखाता है। <a href="refunds.html">रद्द करना और रिफ़ंड</a> भी देखें।</p>
"""),
  "refunds": ("रद्द करना और रिफ़ंड", """
<h2>जब चाहें रद्द करें</h2>
<ul>
<li><b>ऐप में:</b> <b>मैं (Me)</b> टैब खोलें, प्रीमियम पर जाएँ और <b>ऑटो-पे रद्द करें</b> पर टैप करें।</li>
<li><b>अपने UPI ऐप में:</b> ऑटो-पे वाला हिस्सा खोलें और वहाँ रद्द करें।</li>
<li><b>Google Play से ख़रीदा है:</b> Google Play की सदस्यताओं में जाकर रद्द करें।</li>
</ul>
<p>रद्द करने से अगला भुगतान रुक जाता है। जितने समय का भुगतान हो चुका है, उसके अंत तक प्रीमियम चलता रहता है। सिर्फ़ ₹1 देना हो, तो 1 दिन का ट्रायल ख़त्म होने से पहले रद्द करें।</p>
<h2>रिफ़ंड</h2>
<ul>
<li><b>दो बार या ग़लती से पैसे कटे:</b> हम वह पूरा भुगतान लौटाते हैं।</li>
<li><b>प्लान का कोई और भुगतान:</b> भुगतान के 7 दिन के अंदर हमें लिखें और बताएँ कि क्या दिक़्क़त हुई। हम हर अनुरोध देखते हैं और ईमेल से जवाब देते हैं।</li>
<li><b>₹1 का ट्रायल</b> लौटाया नहीं जाता, जब तक वह दो बार या ग़लती से न कटा हो।</li>
<li><b>Google Play की ख़रीदारी</b> पर Google Play के रिफ़ंड नियम लागू होते हैं।</li>
</ul>
<h2>कैसे माँगें</h2>
<p>ऐप में इस्तेमाल होने वाले ईमेल से <a href="mailto:{email}">{email}</a> पर लिखें, और भुगतान की तारीख और रकम बताएँ। मंज़ूर हुआ रिफ़ंड उसी खाते या कार्ड में जाता है जिससे आपने भुगतान किया था। बैंक में दिखने में आम तौर पर 5 से 7 कामकाजी दिन लगते हैं।</p>
"""),
  "contact": ("संपर्क करें", """
<p>ऐप, भुगतान, रिफ़ंड या अपने डेटा के बारे में कोई भी सवाल हो, हमें लिखें। आप हिंदी या अंग्रेज़ी में लिख सकते हैं।</p>
<dl class="facts"><dt>ईमेल</dt><dd><a href="mailto:{email}">{email}</a></dd><dt>बनाने वाले</dt><dd>Pulkit Loya, भारत</dd><dt>ऐप</dt><dd><a href="{play}" rel="noopener">Google Play पर AstroDaily</a></dd></dl>
<h2>ताकि हम जल्दी मदद कर सकें</h2>
<ul>
<li>उसी ईमेल से लिखें जो आप ऐप में इस्तेमाल करते हैं।</li>
<li>भुगतान के लिए तारीख और रकम बताएँ। अपना UPI PIN, कार्ड नंबर या OTP कभी न भेजें।</li>
<li>ऐप में कोई दिक़्क़त हो, तो फ़ोन का मॉडल और जो दिखा वह बताएँ।</li>
</ul>
<p>आम सवालों के जवाब <a href="support.html">सहायता</a> पेज पर हैं।</p>
"""),
 },
}
