"""Text of every service page, in English and Arabic. Edit here, then run: python3 tools/build.py"""
W = {  # client reels already shown on the homepage: image, name, English note, Arabic note
 'harkous': ('/harkous.jpg','Harkous Shops','Supermarket offer reels','ريلز عروض سوبرماركت'),
 'doha': ('/doha.jpg','Doha Plaza Hotel','Hotel and room-tour reels','ريلز فندق وجولات غرف'),
 'jazz': ('/jazz.jpg','Jazz Resto','Creator-led food reels','ريلز طعام مع صانعة محتوى'),
 'sift': ('/sift.jpg','Sift Bakery','POV-style bakery reels','ريلز مخبز بأسلوب POV'),
 'saleh': ('/abousaleh.jpg','Abou Saleh Beauty Lounge','Treatment close-ups','لقطات قريبة للعلاجات'),
 'khalifeh': ('/khalifeh.jpg','Khalifeh Restaurant','Plating shots cut to music','لقطات أطباق على الموسيقى'),
 'lana': ('/lana.jpg','Lana Zone of Beauty','Expert talking to camera','خبيرة تتحدث للكاميرا'),
 'heaven': ('/heaven.jpg','Heaven Venue','Wedding venue teasers','تيزر لقاعة أعراس'),
 'mb': ('/mbconstruction.jpg','MB Construction','Engineer-led reels','ريلز يقدّمها مهندس'),
 'bilal': ('/media/abou-bilal-1.jpg','Abou Bilal, Damour','Street interviews and kitchen reels','مقابلات بالشارع وريلز من المطبخ'),
 'abc': ('/media/advanced-body-care-1.jpg','Advanced Body Care','Calm, cinematic treatment reels','ريلز علاجات بطابع سينمائي'),
 'g_crois': ('/grids/croissant-corner.jpg','Croissant Corner','Full Instagram grid','شبكة إنستغرام كاملة'),
 'g_heaven': ('/grids/heaven-venue.jpg','Heaven Venue','Full Instagram grid','شبكة إنستغرام كاملة'),
 'g_pain': ('/grids/pain-parfait.jpg','Pain Parfait','Full Instagram grid','شبكة إنستغرام كاملة'),
 'g_bilal': ('/grids/abou-bilal.jpg','Abou Bilal Restaurant','Full Instagram grid','شبكة إنستغرام كاملة'),
 'g_caves': ('/grids/caves.jpg','Caves Restaurant & Café','Full Instagram grid','شبكة إنستغرام كاملة'),
 'g_fig': ('/grids/fig-and-olives.jpg','Fig & Olives','Full Instagram grid','شبكة إنستغرام كاملة'),
}
BUDGET_EN = ("Is the ad budget included in your price?","No. What you pay to Meta or TikTok is separate from our management fee. We suggest a budget that fits your goals on the strategy call.")
BUDGET_AR = ("هل ميزانية الإعلانات مشمولة بالسعر؟","لا. المبلغ الذي تدفعه لميتا أو تيك توك منفصل عن أتعاب الإدارة. نقترح ميزانية تناسب أهدافك في المكالمة الاستراتيجية.")
LONG_EN = ("Do I need to sign a long contract?","No long lock-ins. Most clients start with a 3-month plan, so there is enough time to test, learn and show results.")
LONG_AR = ("هل أحتاج إلى عقد طويل؟","لا التزامات طويلة. يبدأ معظم العملاء بخطة 3 أشهر لنختبر ونتعلّم ونُظهر النتائج.")

PAGES = [
{'slug':'social-media-management-lebanon','work':['g_crois','g_heaven','g_pain'],'rel':['meta-tiktok-ads-lebanon','video-production-beirut','restaurant-marketing-lebanon'],
 'en':{'nav':'Social Media Management','title':'Social Media Management in Lebanon | Qarar',
  'desc':'Monthly content calendar, design, Arabic and English captions, posting, replies and a clear report. Social media management in Lebanon by one bilingual team.',
  'h1':'Social media management in Lebanon','lead':'We plan, design, write, post and reply for you, in Arabic and English. You approve everything before it goes live, and you get one clear report each month.',
  'inc':[('Content calendar','A monthly plan of posts, reels and stories, built around your offers and seasons.'),('Design','Posts and stories that share one visual line, so your feed looks like a brand.'),('Captions in two languages','Lebanese Arabic, Modern Standard Arabic or English, depending on your audience.'),('Reels','Face-led videos in Lebanese Arabic, shot and edited by our own team.'),('Community replies','We answer comments and messages, so customers are not left waiting.'),('Monthly report','What worked, what did not, and what we will do next, in plain language.')],
  'ph':'What does it cost?','price':'Our Starter plan covers 12 posts and reels a month, and Growth covers 16 with a shoot day and ads management. Monthly plans are quoted for your needs, within 24 hours of your strategy call. For a limited time, New Year packages are $799 and $899.','plink':('See packages','#packages'),
  'faq':[("Which platforms do you manage?","Mainly Instagram, Facebook and TikTok, plus Google Maps and Search. Ask us if you need LinkedIn or others."),("Do I approve content before it is posted?","Yes. You review and approve the content before it goes live."),("Do I keep ownership of my accounts?","Always. Your accounts, pages and content stay yours. We ask for partner or admin access, not your password."),LONG_EN]},
 'ar':{'nav':'إدارة السوشيال ميديا','title':'إدارة السوشيال ميديا في لبنان | قرار',
  'desc':'خطة محتوى شهرية، تصميم، كابشن بالعربي والإنكليزي، نشر، ردود وتقرير واضح. إدارة حسابات السوشيال ميديا في لبنان مع فريق واحد بلغتين.',
  'h1':'إدارة السوشيال ميديا في لبنان','lead':'نخطّط ونصمّم ونكتب وننشر ونرد عنك، بالعربي والإنكليزي. توافق على كل شيء قبل نشره، وتستلم تقريراً واضحاً كل شهر.',
  'inc':[('روزنامة محتوى','خطة شهرية للمنشورات والريلز والستوريز، مبنية على عروضك ومواسمك.'),('تصميم','منشورات وستوريز بخط بصري واحد، كي تبدو صفحتك علامة حقيقية.'),('كابشن بلغتين','باللهجة اللبنانية أو الفصحى أو الإنكليزية، حسب جمهورك.'),('ريلز','فيديوهات بوجوه حقيقية وباللهجة اللبنانية، من تصوير فريقنا ومونتاجه.'),('ردود على الجمهور','نرد على التعليقات والرسائل كي لا ينتظر زبائنك.'),('تقرير شهري','ما نجح وما لم ينجح وما سنفعله لاحقاً، بلغة بسيطة.')],
  'ph':'كم التكلفة؟','price':'خطة Starter تشمل 12 منشوراً وريلز شهرياً، وخطة Growth تشمل 16 مع يوم تصوير وإدارة الإعلانات. نرسل لك عرضاً شهرياً حسب حاجتك خلال 24 ساعة من المكالمة. ولفترة محدودة، باقات السنة الجديدة بسعر 799$ و899$.','plink':('شاهد الباقات','#packages'),
  'faq':[("ما المنصات التي تديرونها؟","بشكل أساسي إنستغرام وفيسبوك وتيك توك، مع خرائط Google والبحث. اسألنا إذا كنت تحتاج لينكدإن أو غيره."),("هل أوافق على المحتوى قبل نشره؟","نعم. تراجع المحتوى وتوافق عليه قبل النشر."),("هل تبقى الحسابات ملكي؟","دائماً. حساباتك وصفحاتك ومحتواك لك. نطلب صلاحية شريك أو أدمن، لا كلمة السر."),LONG_AR]}},

{'slug':'meta-tiktok-ads-lebanon','work':['harkous','jazz','lana'],'rel':['social-media-management-lebanon','video-production-beirut','web-design-seo-lebanon'],
 'en':{'nav':'Meta & TikTok Ads','title':'Facebook, Instagram & TikTok Ads Agency in Lebanon | Qarar',
  'desc':'Facebook, Instagram and TikTok ads managed in Lebanon: tracking, campaigns, creative testing and reports on messages, leads and sales.',
  'h1':'Facebook, Instagram and TikTok ads in Lebanon','lead':'We build campaigns that aim for messages, leads and sales. We set up the tracking, make the creatives and improve the ads as results come in.',
  'inc':[('Tracking setup','Pixel and lead tracking, so you can see which ads bring customers.'),('Campaign build','Campaigns set up for one goal: WhatsApp messages, leads, bookings or sales.'),('Ad creatives','Reels and designs made by the same team that runs the ads.'),('A/B testing','We test hooks, visuals and offers against each other and keep the winners.'),('Regular optimization','We move budget to what works and stop what does not.'),('Clear reports','Messages, leads and sales, not just reach.')],
  'ph':'What does it cost?','price':'Ads management for Meta and TikTok is part of our Growth plan, and Full Agency adds Google. Your ad budget goes to the platforms and is separate from our fee.','plink':('See packages','#packages'),
  'faq':[BUDGET_EN,("Is this different from boosting a post?","Yes. A boost promotes one post with few options. A campaign lets us choose the goal, test several ads, track results and adjust the budget."),("Do you guarantee results?","No honest agency can guarantee exact numbers. We track everything, report clearly and keep improving what works."),LONG_EN]},
 'ar':{'nav':'إعلانات ميتا وتيك توك','title':'وكالة إعلانات فيسبوك وإنستغرام وتيك توك في لبنان | قرار',
  'desc':'إدارة إعلانات فيسبوك وإنستغرام وتيك توك في لبنان: تتبّع، حملات، اختبار تصاميم وتقارير عن الرسائل والزبائن والمبيعات.',
  'h1':'إعلانات فيسبوك وإنستغرام وتيك توك في لبنان','lead':'نبني حملات هدفها الرسائل والزبائن والمبيعات. نجهّز التتبّع، نصنع التصاميم، ونحسّن الإعلانات مع ظهور النتائج.',
  'inc':[('إعداد التتبّع','تركيب البيكسل وتتبّع الزبائن لتعرف أي إعلان يجلب لك زبائن.'),('بناء الحملات','حملات بهدف واحد: رسائل واتساب أو زبائن محتملون أو حجوزات أو مبيعات.'),('تصاميم وفيديوهات','ريلز وتصاميم من الفريق نفسه الذي يدير الإعلانات.'),('اختبار A/B','نقارن البدايات والصور والعروض ونكمل مع الأفضل.'),('تحسين مستمر','ننقل الميزانية إلى ما ينجح ونوقف ما لا ينجح.'),('تقارير واضحة','رسائل وزبائن ومبيعات، لا الوصول فقط.')],
  'ph':'كم التكلفة؟','price':'إدارة إعلانات ميتا وتيك توك جزء من خطة Growth، وخطة الوكالة الكاملة تضيف Google. ميزانية الإعلانات تُدفع للمنصات وهي منفصلة عن أتعابنا.','plink':('شاهد الباقات','#packages'),
  'faq':[BUDGET_AR,("ما الفرق بينها وبين Boost؟","الـBoost يروّج منشوراً واحداً بخيارات قليلة. أما الحملة فتسمح لنا باختيار الهدف واختبار عدة إعلانات وتتبّع النتائج وتعديل الميزانية."),("هل تضمنون النتائج؟","لا توجد وكالة صادقة تضمن أرقاماً محددة. نتتبّع كل شيء ونقدّم تقارير واضحة ونحسّن ما ينجح."),LONG_AR]}},

{'slug':'video-production-beirut','work':['doha','bilal','mb'],'rel':['white-label-video-editing','social-media-management-lebanon','restaurant-marketing-lebanon'],
 'en':{'nav':'Content & Video Production','title':'Video Production in Beirut: Reels & Content | Qarar',
  'desc':'Reels, product photography and short-form video in Beirut and across Lebanon. Face-led content in Lebanese Arabic, shot and edited by one team.',
  'h1':'Video and reels production in Beirut','lead':'We write, shoot and edit short videos that stop the scroll: real faces, Lebanese Arabic and a clear call to action at the end.',
  'inc':[('Ideas and scripts','Hooks and scripts written for your business before the shoot day.'),('Shoot days','Our videographer comes to your place and films several reels in one day.'),('Face-led reels','You, your team or a presenter, talking the way your customers talk.'),('Product photography','Clean photos for your feed, menu, store or ads.'),('Editing','Cuts, subtitles in Arabic and English, motion text and music.'),('Ready to post','Final files delivered in the right size for reels, TikTok and stories.')],
  'ph':'What does it cost?','price':'Shoot days come with our monthly plans: one in Growth, two in New Year Starter ($799) and three in New Year Pro ($899). Already have footage? Editing alone starts at $15 per video.','plink':('See packages','#new-year-packages'),
  'faq':[("Can you provide people to appear in the videos?","Yes. Tell us what you need on WhatsApp and we will arrange the right face for your brand."),("Do you add subtitles?","Yes, in Arabic, English or both, plus motion text."),("Can I ask for changes?","Of course. We review the content with you before it is posted and adjust it to your feedback."),("Do you only film in Beirut?","No. Our team is based in Lebanon and we also have a presence in Saudi Arabia and Syria. Send us your location and we will confirm.")]},
 'ar':{'nav':'إنتاج المحتوى والفيديو','title':'إنتاج فيديو وريلز في بيروت | قرار',
  'desc':'ريلز وتصوير منتجات وفيديوهات قصيرة في بيروت وكل لبنان. محتوى بوجوه حقيقية وباللهجة اللبنانية، تصوير ومونتاج فريق واحد.',
  'h1':'إنتاج فيديو وريلز في بيروت','lead':'نكتب ونصوّر ونمنتج فيديوهات قصيرة توقف التمرير: وجوه حقيقية، لهجة لبنانية ودعوة واضحة للتواصل في النهاية.',
  'inc':[('أفكار ونصوص','بدايات جاذبة ونصوص مكتوبة لعملك قبل يوم التصوير.'),('أيام تصوير','يأتي مصوّرنا إلى مكانك ويصوّر عدة ريلز في يوم واحد.'),('ريلز بوجوه حقيقية','أنت أو فريقك أو مقدّم، بالطريقة التي يتكلم بها زبائنك.'),('تصوير منتجات','صور نظيفة لصفحتك أو قائمتك أو متجرك أو إعلاناتك.'),('مونتاج','قص وترجمة بالعربي والإنكليزي ونصوص متحركة وموسيقى.'),('جاهز للنشر','ملفات نهائية بالقياس المناسب للريلز وتيك توك والستوريز.')],
  'ph':'كم التكلفة؟','price':'أيام التصوير مشمولة في خططنا الشهرية: يوم في Growth، ويومان في باقة السنة الجديدة الأساسية (799$)، وثلاثة في المتقدمة (899$). لديك لقطات جاهزة؟ المونتاج وحده يبدأ من 15$ للفيديو.','plink':('شاهد الباقات','#new-year-packages'),
  'faq':[("هل تؤمّنون أشخاصاً للظهور في الفيديو؟","نعم. أخبرنا بما تحتاجه على واتساب ونؤمّن الوجه المناسب لعلامتك."),("هل تضيفون ترجمة؟","نعم، بالعربي أو الإنكليزي أو الاثنين، مع نصوص متحركة."),("هل يمكنني طلب تعديلات؟","أكيد. نراجع المحتوى معك قبل النشر ونعدّله حسب ملاحظاتك."),("هل تصوّرون في بيروت فقط؟","لا. فريقنا في لبنان ولدينا حضور في السعودية وسوريا أيضاً. أرسل لنا موقعك ونؤكّد لك.")]}},

{'slug':'white-label-video-editing','work':['bilal','abc','sift'],'rel':['video-production-beirut','social-media-management-lebanon','branding-design-lebanon'],
 'en':{'nav':'White-label Video Editing','title':'White-Label Video Editing for Agencies, from $15 | Qarar',
  'desc':'Send raw footage, get ready-to-post reels under your own brand. Arabic and English subtitles, motion text and music, from $15 per video.',
  'h1':'White-label video editing for agencies','lead':'Your footage, our editors, your logo. We deliver ready-to-post reels that you can send to your clients as your own work.',
  'inc':[('Hooks and pacing','The strongest moment first, and no dead seconds.'),('Arabic and English subtitles','Added by a team that works in both languages.'),('Motion text','Titles and highlights in your brand fonts and colors.'),('Music and sound','Sound that fits the cut and the platform.'),('Your branding','Your logo and end card. Our name never appears.'),('One contact on WhatsApp','Send footage, give feedback and receive files in one place.')],
  'ph':'Prices per bundle','price':None,'plink':('Order on WhatsApp','wa'),
  'faq':[("How long does editing take?","It depends on the number of videos and their length. Send your footage on WhatsApp and we confirm a delivery date before we start."),("How do I send footage?","Message us on WhatsApp and we will agree on the easiest way to share your files."),("Will my client know you edited the video?","No. White-label means the work is delivered under your brand."),("Do you work with agencies outside Lebanon?","Yes. We already work remotely with clients abroad, including US companies.")]},
 'ar':{'nav':'مونتاج فيديو للوكالات','title':'مونتاج فيديو للوكالات (White-Label) من 15$ | قرار',
  'desc':'أرسل اللقطات الخام واستلم ريلز جاهزة للنشر باسم وكالتك. ترجمة بالعربي والإنكليزي ونصوص متحركة وموسيقى، من 15$ للفيديو.',
  'h1':'مونتاج فيديو للوكالات باسم علامتك','lead':'لقطاتك، مونتيرينا، وشعارك. نسلّمك ريلز جاهزة للنشر تقدّمها لعملائك كأنها من عملك.',
  'inc':[('بداية جاذبة وإيقاع','أقوى لحظة أولاً، وبلا ثوانٍ ضائعة.'),('ترجمة بالعربي والإنكليزي','من فريق يعمل باللغتين.'),('نصوص متحركة','عناوين بخطوط علامتك وألوانها.'),('موسيقى وصوت','صوت يناسب الإيقاع والمنصة.'),('علامتك أنت','شعارك وخاتمتك. لا يظهر اسمنا أبداً.'),('تواصل واحد على واتساب','ترسل اللقطات والملاحظات وتستلم الملفات في مكان واحد.')],
  'ph':'أسعار الباقات','price':None,'plink':('اطلب على واتساب','wa'),
  'faq':[("كم يستغرق المونتاج؟","حسب عدد الفيديوهات وطولها. أرسل اللقطات على واتساب ونؤكّد موعد التسليم قبل أن نبدأ."),("كيف أرسل اللقطات؟","راسلنا على واتساب ونتفق على أسهل طريقة لمشاركة الملفات."),("هل سيعرف عميلي أنكم من عمل المونتاج؟","لا. White-label يعني أن العمل يُسلَّم باسم علامتك."),("هل تعملون مع وكالات خارج لبنان؟","نعم. نعمل عن بُعد مع عملاء في الخارج، منهم شركات أميركية.")]}},

{'slug':'branding-design-lebanon','work':['g_caves','g_fig','g_pain'],'rel':['social-media-management-lebanon','web-design-seo-lebanon','restaurant-marketing-lebanon'],
 'en':{'nav':'Branding & Design','title':'Branding & Logo Design in Lebanon | Qarar',
  'desc':'Logo design, visual identity, brand guidelines, packaging and print in Lebanon, designed in Arabic and English by one team.',
  'h1':'Branding and logo design in Lebanon','lead':'We design a brand that looks the same on your sign, your menu, your packaging and your Instagram, in Arabic and in English.',
  'inc':[('Logo design','A logo that works small, large, in color and in one color.'),('Visual identity','Colors, fonts, patterns and photo style.'),('Brand guidelines','A clear document so anyone can use your brand correctly.'),('Packaging','Boxes, bags, labels and stickers.'),('Print','Menus, business cards, flyers and banners.'),('Social media roll-out','The new look applied to your feed, stories and covers.')],
  'ph':'What does it cost?','price':'Branding is quoted per project, because a logo alone and a full identity are very different jobs. It is also part of our Full Agency plan. Tell us what you need and we will send a clear price in USD.','plink':('Ask for a quote','wa'),
  'faq':[("Can you rebrand an existing business?","Yes. We redesign the logo and identity and roll out the new look across your social media."),("Do you design in Arabic?","Yes. We design in Arabic and English, so both versions feel like one brand."),("Do you handle printing?","We design the print materials. Ask us on WhatsApp about printing for your order."),("Can I see your design work?","Yes. We have 15 full Instagram grids on our homepage and in our WhatsApp catalog.")]},
 'ar':{'nav':'الهوية والتصميم','title':'تصميم شعار وهوية بصرية في لبنان | قرار',
  'desc':'تصميم شعارات وهوية بصرية ودليل علامة وتغليف ومطبوعات في لبنان، بالعربي والإنكليزي مع فريق واحد.',
  'h1':'تصميم الشعار والهوية البصرية في لبنان','lead':'نصمّم علامة تبدو نفسها على اللافتة والقائمة والتغليف وإنستغرام، بالعربي والإنكليزي.',
  'inc':[('تصميم الشعار','شعار يعمل صغيراً وكبيراً، بالألوان وبلون واحد.'),('الهوية البصرية','ألوان وخطوط ونقوش وأسلوب صور.'),('دليل العلامة','ملف واضح ليستخدم الجميع علامتك بشكل صحيح.'),('التغليف','علب وأكياس وملصقات.'),('المطبوعات','قوائم طعام وبطاقات وفلايرز وبانرات.'),('التطبيق على السوشيال ميديا','الشكل الجديد على صفحتك والستوريز والأغلفة.')],
  'ph':'كم التكلفة؟','price':'نسعّر الهوية حسب المشروع، لأن الشعار وحده يختلف كثيراً عن هوية كاملة. وهي أيضاً جزء من خطة الوكالة الكاملة. أخبرنا بما تحتاجه ونرسل لك سعراً واضحاً بالدولار.','plink':('اطلب عرض سعر','wa'),
  'faq':[("هل تجدّدون هوية عمل قائم؟","نعم. نعيد تصميم الشعار والهوية ونطبّق الشكل الجديد على السوشيال ميديا."),("هل تصمّمون بالعربي؟","نعم. نصمّم بالعربي والإنكليزي كي تبدو النسختان علامة واحدة."),("هل تتولّون الطباعة؟","نصمّم المطبوعات. اسألنا على واتساب عن الطباعة لطلبك."),("هل يمكنني رؤية أعمالكم؟","نعم. لدينا 15 شبكة إنستغرام كاملة على الصفحة الرئيسية وفي كتالوغ واتساب.")]}},

{'slug':'web-design-seo-lebanon','work':[],'rel':['meta-tiktok-ads-lebanon','branding-design-lebanon','social-media-management-lebanon'],
 'en':{'nav':'Websites, Apps & SEO','title':'Web Design & SEO in Lebanon | Qarar',
  'desc':'Fast websites in Arabic and English, online stores, landing pages and SEO in Lebanon, connected to WhatsApp and your ads.',
  'h1':'Web design and SEO in Lebanon','lead':'We build fast websites in Arabic and English that Google can read and customers can use, connected to WhatsApp and your ads.',
  'inc':[('Business websites','A clear site that says what you do, where, and how to reach you.'),('Online stores','Products, orders and payments set up for how your customers buy.'),('Landing pages','One page for one offer, built for your ad campaigns.'),('SEO','Keyword research, page titles, structure and speed.'),('Google Maps','Your business listed and completed, so people nearby can find you.'),('Tracking','See how many visitors message you, call you or buy.')],
  'ph':'What does it cost?','price':'Websites are quoted per project, depending on pages, languages and features. A website or landing pages are included in our Full Agency plan, and New Year Pro ($899) includes a free Google Maps listing.','plink':('Ask for a quote','wa'),
  'faq':[("How long does SEO take?","Usually a few months for a new page to rank. Google Maps and your business name often move faster than competitive searches."),("Do you build sites in Arabic and English?","Yes. Each language gets its own pages, so both can appear on Google."),("Can you improve my current website?","Yes. Send us the link on WhatsApp and we will tell you what we would fix first."),("Can you put my business on Google Maps?","Yes. We create or complete your listing with your photos, hours and services.")]},
 'ar':{'nav':'مواقع وتطبيقات وSEO','title':'تصميم مواقع وSEO في لبنان | قرار',
  'desc':'مواقع سريعة بالعربي والإنكليزي، متاجر إلكترونية، صفحات هبوط وSEO في لبنان، مربوطة بالواتساب وإعلاناتك.',
  'h1':'تصميم مواقع وتحسين محركات البحث في لبنان','lead':'نبني مواقع سريعة بالعربي والإنكليزي يفهمها غوغل ويستخدمها زبائنك بسهولة، مربوطة بالواتساب وإعلاناتك.',
  'inc':[('مواقع للأعمال','موقع واضح يقول ماذا تقدّم وأين وكيف يصلون إليك.'),('متاجر إلكترونية','منتجات وطلبات ودفع بالطريقة التي يشتري بها زبائنك.'),('صفحات هبوط','صفحة واحدة لعرض واحد، مبنية لحملاتك الإعلانية.'),('SEO','بحث الكلمات المفتاحية وعناوين الصفحات والبنية والسرعة.'),('خرائط Google','تسجيل عملك وإكمال معلوماته ليجدك من هم بقربك.'),('تتبّع','اعرف كم زائراً راسلك أو اتصل بك أو اشترى.')],
  'ph':'كم التكلفة؟','price':'نسعّر المواقع حسب المشروع: عدد الصفحات واللغات والمزايا. الموقع أو صفحات الهبوط مشمولة في خطة الوكالة الكاملة، وباقة السنة الجديدة المتقدمة (899$) تشمل تسجيلاً مجانياً على خرائط Google.','plink':('اطلب عرض سعر','wa'),
  'faq':[("كم يستغرق الـSEO؟","عادةً بضعة أشهر لتظهر صفحة جديدة في مراتب جيدة. خرائط Google واسم عملك يتحركان غالباً أسرع من الكلمات التنافسية."),("هل تبنون مواقع بالعربي والإنكليزي؟","نعم. لكل لغة صفحاتها الخاصة كي تظهر الاثنتان على غوغل."),("هل يمكنكم تحسين موقعي الحالي؟","نعم. أرسل الرابط على واتساب ونخبرك بأول ما سنصلحه."),("هل تسجّلون عملي على خرائط Google؟","نعم. ننشئ صفحتك أو نكملها بالصور والدوام والخدمات.")]}},

{'slug':'restaurant-marketing-lebanon','work':['jazz','khalifeh','bilal'],'rel':['video-production-beirut','social-media-management-lebanon','meta-tiktok-ads-lebanon'],
 'en':{'nav':'Restaurant Marketing','title':'Restaurant Marketing in Lebanon | Qarar',
  'desc':'Food reels, Instagram management, menus and ads for restaurants, cafés and bakeries in Lebanon. 26 food brands have worked with Qarar.',
  'h1':'Restaurant marketing in Lebanon','lead':'Food is our biggest category: 26 restaurants, cafés and bakeries have worked with us. We film the food, run the page and bring people to your tables.',
  'inc':[('Food reels','Close-ups, plating and kitchen moments, cut to music.'),('Face-led videos','The chef, the owner or a creator, in Lebanese Arabic.'),('Instagram and TikTok management','Posts, stories, captions and replies, every week.'),('Menu and offer design','Menus, flyers, delivery offers and seasonal posts.'),('Ads for your area','Campaigns aimed at people close enough to order or visit.'),('Google Maps','Photos, menu and hours, for people searching where to eat.')],
  'ph':'What does it cost?','price':'New Year Starter is a simple way to begin: 10 reels, 10 stories and 2 shooting days for $799. Bigger plans add ads, more shoot days and design. Tell us about your place and we will suggest one.','plink':('See packages','#new-year-packages'),
  'faq':[("Which restaurants have you worked with?","Khalifeh Restaurant, Jazz Resto, Sift Bakery, Caves, Abou Bilal in Damour and many more. See them all in the Clients section of our homepage."),("Can you help with an opening?","Yes. We plan the launch content, shoot, design and run ads, so your opening reaches the right people."),("Do you film at the restaurant?","Yes. Our videographer comes to you and films several reels in one day."),BUDGET_EN]},
 'ar':{'nav':'تسويق المطاعم','title':'تسويق المطاعم في لبنان | قرار',
  'desc':'ريلز طعام وإدارة إنستغرام وتصميم قوائم وإعلانات للمطاعم والمقاهي والمخابز في لبنان. 26 علامة طعام عملت مع قرار.',
  'h1':'تسويق المطاعم في لبنان','lead':'الطعام أكبر فئة لدينا: 26 مطعماً ومقهى ومخبزاً عملوا معنا. نصوّر الأطباق وندير الصفحة ونجلب الناس إلى طاولاتك.',
  'inc':[('ريلز طعام','لقطات قريبة وتقديم ولحظات من المطبخ على الموسيقى.'),('فيديوهات بوجوه حقيقية','الشيف أو صاحب المطعم أو صانع محتوى، باللهجة اللبنانية.'),('إدارة إنستغرام وتيك توك','منشورات وستوريز وكابشن وردود كل أسبوع.'),('تصميم القوائم والعروض','قوائم وفلايرز وعروض توصيل ومنشورات موسمية.'),('إعلانات لمنطقتك','حملات للناس القريبين القادرين على الطلب أو الزيارة.'),('خرائط Google','صور وقائمة ودوام لمن يبحث أين يأكل.')],
  'ph':'كم التكلفة؟','price':'باقة السنة الجديدة الأساسية بداية سهلة: 10 ريلز و10 ستوريز ويوما تصوير بـ799$. الخطط الأكبر تضيف إعلانات وأيام تصوير وتصاميم. أخبرنا عن مطعمك ونقترح لك الأنسب.','plink':('شاهد الباقات','#new-year-packages'),
  'faq':[("مع أي مطاعم عملتم؟","مطعم خليفة، جاز ريستو، سيفت بيكري، كيفز، أبو بلال في الدامور وغيرهم. شاهدهم جميعاً في قسم العملاء على الصفحة الرئيسية."),("هل تساعدون في الافتتاح؟","نعم. نخطّط محتوى الإطلاق ونصوّر ونصمّم وندير الإعلانات ليصل افتتاحك إلى الناس المناسبين."),("هل تصوّرون في المطعم؟","نعم. يأتي مصوّرنا إليك ويصوّر عدة ريلز في يوم واحد."),BUDGET_AR]}},
]

ARTICLE = {'slug':'blog/social-media-management-cost-lebanon','date':'2026-12-28',
 'en':{'nav':'Pricing guide','title':'How Much Does Social Media Management Cost in Lebanon? | Qarar','desc':'What changes the price of social media management in Lebanon, real prices from our own packages, and what to ask an agency before you sign.',
  'h1':'How much does social media management cost in Lebanon?','lead':'The honest answer is that it depends on how much content you need and who makes it. Here is what moves the price, with our own prices as an example.',
  'body':'''<h2>Our prices, as an example</h2>
<table><tr><th>What you get</th><th>Price</th></tr>
<tr><td>New Year Starter: 10 reels, 10 stories, 2 shooting days, account management, editing, design</td><td>$799</td></tr>
<tr><td>New Year Pro: 15 reels, 15 stories, 3 shooting days, all of the above and a Google Maps listing</td><td>$899</td></tr>
<tr><td>Video editing only, from your own footage</td><td>from $15 per video</td></tr>
<tr><td>Starter, Growth and Full Agency monthly plans</td><td>quoted for your business</td></tr></table>
<p>The New Year prices are a limited-time offer. The regular prices are $1,000 and $1,200.</p>
<h2>What makes the price go up or down</h2>
<ul><li><b>Number of reels.</b> A reel needs an idea, a shoot and an edit, so it takes far more work than a static post.</li>
<li><b>Shoot days.</b> Sending your own footage is cheaper than having a videographer come to you.</li>
<li><b>Languages.</b> Writing in Arabic and English is more work than writing in one.</li>
<li><b>Ads management.</b> Building, testing and improving campaigns is a separate job from posting.</li>
<li><b>Community replies.</b> Answering comments and messages takes time every day.</li></ul>
<h2>The cost people forget: the ad budget</h2>
<p>What you pay to Meta or TikTok is separate from the agency fee. Ask for both numbers before you compare two offers, because one quote may include ads management and the other may not.</p>
<h2>Seven questions to ask before you sign</h2>
<ol><li>How many reels, posts and stories will I get each month?</li><li>How many shoot days are included?</li><li>Do I approve the content before it is posted?</li><li>Is ads management included, and what ad budget do you suggest?</li><li>Do my accounts stay in my name?</li><li>What will the monthly report show me?</li><li>How long is the contract, and how do I stop?</li></ol>
<h2>Which option fits you?</h2>
<p>If you can film yourself, start with editing only. If you need someone to run the whole page, take a monthly plan and give it about three months, so there is time to test and learn. If you want customers quickly, add ads.</p>'''},
 'ar':{'nav':'دليل الأسعار','title':'كم تكلفة إدارة السوشيال ميديا في لبنان؟ | قرار','desc':'ما الذي يغيّر سعر إدارة السوشيال ميديا في لبنان، مع أسعار حقيقية من باقاتنا، وأسئلة تطرحها على الوكالة قبل التوقيع.',
  'h1':'كم تكلفة إدارة السوشيال ميديا في لبنان؟','lead':'الجواب الصادق: يعتمد على كمية المحتوى التي تحتاجها ومن يصنعه. إليك ما يغيّر السعر، مع أسعارنا كمثال.',
  'body':'''<h2>أسعارنا كمثال</h2>
<table><tr><th>ماذا تحصل عليه</th><th>السعر</th></tr>
<tr><td>باقة السنة الجديدة الأساسية: 10 ريلز، 10 ستوريز، يوما تصوير، إدارة الحسابات، مونتاج وتصميم</td><td>799$</td></tr>
<tr><td>باقة السنة الجديدة المتقدمة: 15 ريلز، 15 ستوريز، 3 أيام تصوير، كل ما سبق وتسجيل على خرائط Google</td><td>899$</td></tr>
<tr><td>مونتاج فقط، من لقطاتك</td><td>من 15$ للفيديو</td></tr>
<tr><td>خطط Starter وGrowth والوكالة الكاملة الشهرية</td><td>حسب عملك</td></tr></table>
<p>أسعار السنة الجديدة عرض لفترة محدودة. الأسعار العادية 1,000$ و1,200$.</p>
<h2>ما الذي يرفع السعر أو يخفّضه؟</h2>
<ul><li><b>عدد الريلز.</b> الريل يحتاج فكرة وتصويراً ومونتاجاً، فهو يتطلب عملاً أكثر بكثير من منشور ثابت.</li>
<li><b>أيام التصوير.</b> إرسال لقطاتك أوفر من حضور مصوّر إليك.</li>
<li><b>اللغات.</b> الكتابة بالعربي والإنكليزي عمل أكثر من لغة واحدة.</li>
<li><b>إدارة الإعلانات.</b> بناء الحملات واختبارها وتحسينها عمل منفصل عن النشر.</li>
<li><b>الردود.</b> الإجابة عن التعليقات والرسائل تأخذ وقتاً كل يوم.</li></ul>
<h2>التكلفة التي ينساها كثيرون: ميزانية الإعلانات</h2>
<p>ما تدفعه لميتا أو تيك توك منفصل عن أتعاب الوكالة. اطلب الرقمين قبل أن تقارن بين عرضين، فقد يشمل أحدهما إدارة الإعلانات والآخر لا.</p>
<h2>سبعة أسئلة قبل أن توقّع</h2>
<ol><li>كم ريلز ومنشوراً وستوري سأحصل عليها شهرياً؟</li><li>كم يوم تصوير مشمول؟</li><li>هل أوافق على المحتوى قبل نشره؟</li><li>هل إدارة الإعلانات مشمولة، وما الميزانية التي تقترحونها؟</li><li>هل تبقى الحسابات باسمي؟</li><li>ماذا سيُظهر التقرير الشهري؟</li><li>ما مدة العقد وكيف أوقفه؟</li></ol>
<h2>أي خيار يناسبك؟</h2>
<p>إذا كنت تستطيع التصوير بنفسك، ابدأ بالمونتاج فقط. إذا كنت تحتاج من يدير الصفحة كاملة، خذ خطة شهرية وأعطها نحو ثلاثة أشهر ليكون هناك وقت للاختبار والتعلّم. وإذا أردت زبائن بسرعة، أضف الإعلانات.</p>'''}}

# Case studies. Numbers come from Meta Business Suite. Publish only with the client's OK.
CASES = [{'slug':'work/dar-essa','rel':['restaurant-marketing-lebanon','social-media-management-lebanon','meta-tiktok-ads-lebanon'],
 'en':{'nav':'Dar Essa Lebanon','title':'Dar Essa Lebanon: 516K Instagram Views in 30 Days | Qarar','desc':'How a Lebanese food brand reached 516K Instagram views and 1.4K new followers in 30 days with Qarar. Real numbers from Meta Business Suite.',
  'h1':'Dar Essa: 516K Instagram views in 30 days','lead':'Dar Essa Lebanon is a food brand that works with Qarar. This is what happened on its Instagram between 27 November and 26 December 2026.',
  'nums':[('516K','views'),('57.4K','accounts reached'),('1.4K','new followers'),('18.2K','interactions')],
  'body':'''<h2>Compared with the 30 days before</h2>
<table><tr><th>Instagram</th><th>Change</th></tr><tr><td>Views</td><td>about 18 times as many</td></tr><tr><td>New followers</td><td>about 13 times as many</td></tr><tr><td>Accounts reached</td><td>almost 3 times as many</td></tr></table>
<h2>New people, not the same followers</h2><p>92% of the views came from people who did not follow the page yet. For a food brand, that matters most: every new viewer is a possible new customer.</p>
<h2>One big day, then steady growth</h2><p>8 December alone brought 182,626 views and 608 new followers. The page kept growing afterwards, with new followers every day until the end of the period.</p>
<h2>From views to messages</h2><p>People started 37 conversations with the page, and its response rate was 97%.</p>
<p class="by">Source: Meta Business Suite, Instagram, 27 November to 26 December 2026. The numbers include paid ads that ran during this period.</p>'''},
 'ar':{'nav':'دار عيسى لبنان','title':'دار عيسى: 516 ألف مشاهدة على إنستغرام في 30 يوماً | قرار','desc':'كيف وصلت علامة طعام لبنانية إلى 516 ألف مشاهدة و1.4 ألف متابع جديد على إنستغرام خلال 30 يوماً مع قرار. أرقام حقيقية من Meta Business Suite.',
  'h1':'دار عيسى: 516 ألف مشاهدة في 30 يوماً','lead':'دار عيسى لبنان علامة طعام تعمل مع قرار. هذا ما حدث على صفحتها على إنستغرام بين 27 تشرين الثاني و26 كانون الأول 2026.',
  'nums':[('516K','مشاهدة'),('57.4K','حساب وصلنا إليه'),('1.4K','متابع جديد'),('18.2K','تفاعل')],
  'body':'''<h2>مقارنة بالـ30 يوماً السابقة</h2>
<table><tr><th>إنستغرام</th><th>التغيّر</th></tr><tr><td>المشاهدات</td><td>نحو 18 ضعفاً</td></tr><tr><td>المتابعون الجدد</td><td>نحو 13 ضعفاً</td></tr><tr><td>الحسابات التي وصلنا إليها</td><td>نحو 3 أضعاف</td></tr></table>
<h2>أشخاص جدد، لا المتابعون أنفسهم</h2><p>92% من المشاهدات جاءت من أشخاص لا يتابعون الصفحة بعد. وهذا هو الأهم لعلامة طعام: كل مشاهد جديد قد يصبح زبوناً جديداً.</p>
<h2>يوم كبير ثم نمو مستمر</h2><p>يوم 8 كانون الأول وحده جلب 182,626 مشاهدة و608 متابعين جدد. واستمر نمو الصفحة بعده، مع متابعين جدد كل يوم حتى نهاية الفترة.</p>
<h2>من المشاهدات إلى الرسائل</h2><p>بدأ الناس 37 محادثة مع الصفحة، وبلغ معدل الرد 97%.</p>
<p class="by">المصدر: Meta Business Suite، إنستغرام، 27 تشرين الثاني حتى 26 كانون الأول 2026. تشمل الأرقام إعلانات مدفوعة خلال هذه الفترة.</p>'''}},
 {'slug':'work/harkous-shops','rel':['meta-tiktok-ads-lebanon','video-production-beirut','social-media-management-lebanon'],
 'en':{'nav':'Harkous Shops','title':'Harkous Shops: 1.1M Views in 30 Days | Qarar','desc':'Harkous Shops, a supermarket in Lebanon, got 1.1 million views and reached 169K Instagram accounts in 30 days with Qarar. Numbers from Meta Business Suite.',
  'h1':'Harkous Shops: 1.1 million views in 30 days','lead':'Harkous Shops is a supermarket that works with Qarar on offer reels in Lebanese Arabic. These are its results between 27 November and 26 December 2026.',
  'nums':[('1.1M','views'),('169K','Instagram accounts reached'),('596','new followers'),('6.1K','interactions')],
  'body':'''<h2>Offers people stop to watch</h2><p>Weekly offer reels, with bold Arabic captions and products shown right on the shelf. The content was watched 597,429 times on Instagram and 502,066 times on Facebook.</p>
<h2>Seen outside the page</h2><p>More than half of the views came from people who did not follow the page. The best day was 22 December, just before Christmas, with 84,003 views.</p>
<h2>An ad that started 279 conversations</h2><p>One video ad ran for five days and started 279 conversations with customers. That is what we look for in an ad: people who write to the shop, not just people who scroll past.</p>
<p class="by">Source: Meta Business Suite, Instagram overview, 27 November to 26 December 2026. The numbers include paid ads that ran during this period.</p>'''},
 'ar':{'nav':'Harkous Shops','title':'Harkous Shops: 1.1 مليون مشاهدة في 30 يوماً | قرار','desc':'سوبرماركت Harkous Shops في لبنان حقق 1.1 مليون مشاهدة ووصل إلى 169 ألف حساب على إنستغرام خلال 30 يوماً مع قرار. أرقام من Meta Business Suite.',
  'h1':'Harkous Shops: 1.1 مليون مشاهدة في 30 يوماً','lead':'Harkous Shops سوبرماركت يعمل مع قرار على ريلز عروض باللهجة اللبنانية. هذه نتائجه بين 27 تشرين الثاني و26 كانون الأول 2026.',
  'nums':[('1.1M','مشاهدة'),('169K','حساب وصلنا إليه على إنستغرام'),('596','متابع جديد'),('6.1K','تفاعل')],
  'body':'''<h2>عروض توقف التمرير</h2><p>ريلز عروض أسبوعية بكابشن عربي واضح ومنتجات مصوّرة على الرف. شوهد المحتوى 597,429 مرة على إنستغرام و502,066 مرة على فيسبوك.</p>
<h2>وصول إلى خارج الصفحة</h2><p>أكثر من نصف المشاهدات جاءت من أشخاص لا يتابعون الصفحة. وأفضل يوم كان 22 كانون الأول، قبل الميلاد مباشرة، مع 84,003 مشاهدات.</p>
<h2>إعلان بدأ 279 محادثة</h2><p>إعلان فيديو واحد استمر خمسة أيام وبدأ 279 محادثة مع الزبائن. هذا ما نبحث عنه في الإعلان: أشخاص يراسلون المتجر، لا أشخاص يمرّون فقط.</p>
<p class="by">المصدر: Meta Business Suite، نظرة عامة على إنستغرام، 27 تشرين الثاني حتى 26 كانون الأول 2026. تشمل الأرقام إعلانات مدفوعة خلال هذه الفترة.</p>'''}},
 {'slug':'work/khalifeh-restaurant','rel':['restaurant-marketing-lebanon','video-production-beirut','social-media-management-lebanon'],
 'en':{'nav':'Khalifeh Restaurant','title':'Khalifeh Restaurant: Views Up 63% on Facebook | Qarar','desc':'Khalifeh Restaurant grew its Facebook views by 63% and its Instagram views by 34% in 30 days with Qarar. Numbers from Meta Business Suite.',
  'h1':'Khalifeh Restaurant: more views, more followers','lead':'Khalifeh is a bakery, butchery and grill restaurant that works with Qarar on food reels and stories. This is how it grew between 27 November and 26 December 2026.',
  'nums':[('94.6K','Facebook views'),('+63%','compared with the month before'),('52.8K','Instagram views'),('+34%','compared with the month before')],
  'body':'''<h2>Growth on both platforms</h2>
<table><tr><th>30 days</th><th>Result</th></tr><tr><td>Facebook viewers</td><td>50,400 (+77%)</td></tr><tr><td>New Facebook followers</td><td>159 (+87%)</td></tr><tr><td>Instagram accounts reached</td><td>20.2K (+38%)</td></tr><tr><td>New Instagram followers</td><td>136 (+42%)</td></tr></table>
<h2>New people discovering the food</h2><p>90% of Facebook views and 84% of Instagram views came from people who did not follow the restaurant yet.</p>
<h2>What we make</h2><p>Food reels and stories with close-up plating shots, cut to music.</p>
<p class="by">Source: Meta Business Suite, 27 November to 26 December 2026, compared with the previous 30 days. The numbers include paid ads that ran during this period.</p>'''},
 'ar':{'nav':'مطعم خليفة','title':'مطعم خليفة: زيادة 63% في مشاهدات فيسبوك | قرار','desc':'زاد مطعم خليفة مشاهداته 63% على فيسبوك و34% على إنستغرام خلال 30 يوماً مع قرار. أرقام من Meta Business Suite.',
  'h1':'مطعم خليفة: مشاهدات أكثر ومتابعون أكثر','lead':'خليفة فرن وملحمة ومشاوي يعمل مع قرار على ريلز وستوريز الطعام. هكذا نما بين 27 تشرين الثاني و26 كانون الأول 2026.',
  'nums':[('94.6K','مشاهدة على فيسبوك'),('+63%','مقارنة بالشهر السابق'),('52.8K','مشاهدة على إنستغرام'),('+34%','مقارنة بالشهر السابق')],
  'body':'''<h2>نمو على المنصتين</h2>
<table><tr><th>30 يوماً</th><th>النتيجة</th></tr><tr><td>مشاهدون على فيسبوك</td><td>50,400 (+77%)</td></tr><tr><td>متابعون جدد على فيسبوك</td><td>159 (+87%)</td></tr><tr><td>حسابات وصلنا إليها على إنستغرام</td><td>20.2 ألف (+38%)</td></tr><tr><td>متابعون جدد على إنستغرام</td><td>136 (+42%)</td></tr></table>
<h2>أشخاص جدد يكتشفون الطعام</h2><p>90% من مشاهدات فيسبوك و84% من مشاهدات إنستغرام جاءت من أشخاص لا يتابعون المطعم بعد.</p>
<h2>ماذا نصنع</h2><p>ريلز وستوريز طعام بلقطات قريبة للأطباق على الموسيقى.</p>
<p class="by">المصدر: Meta Business Suite، 27 تشرين الثاني حتى 26 كانون الأول 2026، مقارنة بالـ30 يوماً السابقة. تشمل الأرقام إعلانات مدفوعة خلال هذه الفترة.</p>'''}}]
