#!/usr/bin/env python3
"""Builds the Arabic homepage, the service pages, the article and sitemap.xml.
Run after editing index.html or tools/pages.py:   python3 tools/build.py   (needs Node for the Arabic texts)"""
import html, json, os, re, subprocess, sys, datetime
from urllib.parse import quote
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, R + '/tools')
from pages import PAGES, ARTICLE, CASES, W
B = 'https://qararmarketing.com'; e = lambda t: html.escape(t, quote=True)
src = open(R + '/index.html', encoding='utf8').read()
SLUGS = [p['slug'] for p in PAGES] + [ARTICLE['slug']] + [c['slug'] for c in CASES]; NAV = {p['slug']: p for p in PAGES}

def write(path, text):
    os.makedirs(os.path.dirname(f'{R}/{path}') or R, exist_ok=True); open(f'{R}/{path}', 'w', encoding='utf8').write(text)
def alts(path):
    return ''.join(f'<link rel="alternate" hreflang="{l}" href="{B}{u}{path}">\n' for l, u in (('en', '/'), ('ar', '/ar/'), ('x-default', '/')))

# ---------- Arabic homepage ----------
ar_js = re.search(r'const AR = (\{.*?\n\});', src, re.S).group(1)
AR = json.loads(subprocess.run(['node', '-e', f'console.log(JSON.stringify({ar_js}))'], capture_output=True, text=True, check=True).stdout)
FAQ = json.load(open(R + '/tools/faq_ar.json', encoding='utf8'))
missing = set()
def tr(m):
    k = m.group(4)
    if k not in AR: missing.add(k); return m.group(0)
    return m.group(1) + (AR[k] if m.group(3) else html.escape(AR[k], quote=False)) + f'</{m.group(2)}>'
a = re.sub(r'(<(\w+)\b[^<>]*?\bdata-i18n(-html)?="(\w+)"[^<>]*>)(.*?)</\2>', tr, src, flags=re.S)
a = re.sub(r'(<div class="reveal" id="faqList">\n).*?(    </div>)', lambda m: m.group(1) + ''.join(f'      <details><summary>{e(q)}</summary><p>{e(x)}</p></details>\n' for q, x in FAQ) + m.group(2), a, flags=re.S)
def sub(old, new):
    global a; assert old in a, old; a = a.replace(old, new)
T, D = 'وكالة تسويق في لبنان: سوشيال ميديا وإعلانات وفيديو | قرار', 'قرار شركة تسويق في لبنان: سوشيال ميديا، إعلانات ميتا وتيك توك، محتوى وفيديو ومواقع، بالعربي والإنكليزي. احجز مكالمة استراتيجية مجانية.'
sub('<html lang="en" dir="ltr">', '<html lang="ar" dir="rtl">')
a = re.sub(r'<title>.*?</title>', f'<title>{T}</title>', a, count=1)
for k, v in (('name="description"', D), ('property="og:title"', T), ('property="og:description"', D), ('property="og:url"', B + '/ar/')): a = re.sub(rf'(<meta {k} content=")[^"]*', lambda m: m.group(1) + v, a)
sub(f'<link rel="canonical" href="{B}/">', f'<link rel="canonical" href="{B}/ar/">')
sub('href="/ar/" hreflang="ar" lang="ar">عربي</a>', 'href="/" hreflang="en" lang="en">English</a>')
sub('placeholder="Search a brand"', 'placeholder="ابحث عن علامة"')
for s in SLUGS: a = a.replace(f'href="/{s}/"', f'href="/ar/{s}/"')
write('ar/index.html', a)
if missing: print('No Arabic text for:', sorted(missing))

# ---------- service pages + article ----------
U = {'en': dict(home='Home', book='Book a free strategy call', wa='WhatsApp us', inc='What you get', how='How it works', work='Recent work', faq='Questions', rel='Related services', services='Services', work2='Work', packages='Packages', ready='Ready to take your Qarar?', readyp='A free 30-minute call about your business, your customers and your goals.', other='عربي', guide='Pricing guide', by='By the Qarar team', about='A Lebanese marketing & social media agency. Khaldeh highway, Khalde, Lebanon.', review='Review us on Google', vid='videos', vid1='video', menu='Main',
   steps=[('Strategy call','A free 30-minute call about your business and goals.'),('Plan','A clear plan with content, budget and timeline.'),('Create & launch','We shoot, design, write and launch.'),('Report & grow','A report in plain language, then more of what works.')]),
 'ar': dict(home='الرئيسية', book='احجز استشارة مجانية', wa='راسلنا واتساب', inc='ماذا تحصل عليه', how='كيف نعمل', work='من أعمالنا', faq='أسئلة', rel='خدمات ذات صلة', services='خدماتنا', work2='أعمالنا', packages='الباقات', ready='جاهز تاخد القرار؟', readyp='مكالمة مجانية لمدة 30 دقيقة عن عملك وزبائنك وأهدافك.', other='English', guide='دليل الأسعار', by='فريق قرار', about='وكالة تسويق وسوشيال ميديا لبنانية. أوتوستراد خلدة، خلدة، لبنان.', review='قيّمنا على Google', vid='فيديو', vid1='فيديو', menu='القائمة',
   steps=[('استشارة','اتصال مجاني لمدة 30 دقيقة عن عملك وأهدافك.'),('خطة','خطة واضحة فيها المحتوى والميزانية والجدول.'),('إنتاج وإطلاق','نصوّر ونصمّم ونكتب ونطلق.'),('تقرير ونمو','تقرير بلغة بسيطة، ثم نضاعف ما ينجح.')])}
PRICES = [(1,15),(2,28),(4,54),(6,78),(8,100),(10,120),(12,138),(14,154),(15,160),(30,300)]

def page(slug, lang, c, main, ld):
    u, p = U[lang], '/' if lang == 'en' else '/ar/'; url = f'{B}{p}{slug}/'; other = ('/ar/' if lang == 'en' else '/') + slug + '/'
    wa = 'https://wa.me/96171774100?text=' + quote(('Hi Qarar, I have a question about: ' if lang == 'en' else 'مرحباً قرار، عندي سؤال عن: ') + c['nav'])
    crumbs = {"@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":1,"name":u['home'],"item":B+p},{"@type":"ListItem","position":2,"name":c['nav'],"item":url}]}
    foot = ''.join(f'<li><a href="{p}{x["slug"]}/">{e(x[lang]["nav"])}</a></li>' for x in PAGES)
    write(f'{p[1:]}{slug}/index.html', f'''<!DOCTYPE html>
<html lang="{lang}" dir="{'ltr' if lang == 'en' else 'rtl'}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(c['title'])}</title>
<meta name="description" content="{e(c['desc'])}">
<link rel="canonical" href="{url}">
{alts(slug + '/')}<link rel="icon" type="image/png" sizes="32x32" href="/favicon-32.png">
<link rel="apple-touch-icon" href="/apple-touch-icon.png">
<meta name="theme-color" content="#0E0A0B">
<meta property="og:type" content="{'article' if slug.startswith(('blog', 'work')) else 'website'}">
<meta property="og:site_name" content="Qarar Marketing Agency">
<meta property="og:title" content="{e(c['title'])}">
<meta property="og:description" content="{e(c['desc'])}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{B}/og-cover.jpg">
<meta name="twitter:card" content="summary_large_image">
<script type="application/ld+json">{json.dumps({"@context":"https://schema.org","@graph":[ld | {"url":url}, crumbs]}, ensure_ascii=False)}</script>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=League+Spartan:wght@700;800;900&family=Poppins:wght@400;500;600&family=Cairo:wght@400;600;800&display=swap" rel="stylesheet">
<link rel="stylesheet" href="/pages.css">
</head>
<body>
<header><div class="wrap nav">
  <a class="logo" href="{p}" aria-label="Qarar, {e(u['home'])}"><img src="/logo.png" alt="Qarar Social Media &amp; Marketing" width="57" height="46"></a>
  <nav aria-label="{u['menu']}"><a href="{p}#services">{u['services']}</a><a href="{p}#work">{u['work2']}</a><a href="{p}#packages">{u['packages']}</a></nav>
  <div class="end"><a class="lang" href="{other}" hreflang="{'ar' if lang == 'en' else 'en'}">{u['other']}</a><a class="btn wine" href="{p}#contact">{u['book']}</a></div>
</div></header>
<main>
<section class="hero"><div class="wrap">
  <p class="crumb"><a href="{p}">{u['home']}</a> / {e(c['nav'])}</p>
  <h1>{e(c['h1'])}</h1>
  <p class="lead">{e(c['lead'])}</p>
  <div class="cta"><a class="btn wine" href="{p}#contact">{u['book']}</a><a class="btn line" href="{wa}" target="_blank" rel="noopener">{u['wa']}</a></div>
</div></section>
{main.replace('@WA@', wa)}
<section class="ready"><div class="wrap"><h2>{u['ready']}</h2><p>{u['readyp']}</p><div class="cta"><a class="btn white" href="{p}#contact">{u['book']}</a><a class="btn line" href="{wa}" target="_blank" rel="noopener">{u['wa']}</a></div></div></section>
</main>
<footer><div class="wrap">
  <div><b>Qarar Marketing Agency</b><p>{e(u['about'])}</p><p><a href="tel:+96171774100" dir="ltr">+961 71 774 100</a></p></div>
  <ul>{foot}</ul>
  <ul><li><a href="{p}{ARTICLE['slug']}/">{u['guide']}</a></li><li><a href="https://maps.app.goo.gl/vMzFjWESv7i8Hizm7" target="_blank" rel="noopener">{u['review']}</a></li><li><a href="https://www.instagram.com/qararmarketing/">Instagram</a></li><li><a href="https://www.tiktok.com/@qarar.marketing">TikTok</a></li><li><a href="https://www.facebook.com/qararmarketing">Facebook</a></li><li><a href="https://www.linkedin.com/company/qarar-marketing-and-social-media">LinkedIn</a></li></ul>
</div></footer>
<script src="/analytics.js" defer></script>
</body>
</html>
''')

ORG = {"@type":"ProfessionalService","@id":B+"/#business","name":"Qarar Marketing Agency","url":B+"/","telephone":"+96171774100","image":B+"/og-cover.jpg","address":{"@type":"PostalAddress","streetAddress":"Khaldeh highway","addressLocality":"Khalde","addressCountry":"LB"}}
def related(rel, lang):
    p = '/' if lang == 'en' else '/ar/'
    return f'<section><div class="wrap"><h2>{U[lang]["rel"]}</h2><div class="rel">' + ''.join(f'<a href="{p}{s}/"><b>{e(NAV[s][lang]["nav"])}</b><span>{e(NAV[s][lang]["desc"])}</span></a>' for s in rel) + '</div></div></section>'
for pg in PAGES:
    for lang in ('en', 'ar'):
        c, u, p = pg[lang], U[lang], '/' if lang == 'en' else '/ar/'; i = lang == 'ar'
        m = f'<section><div class="wrap"><h2>{u["inc"]}</h2><div class="grid">' + ''.join(f'<div class="card"><h3>{e(t)}</h3><p>{e(d)}</p></div>' for t, d in c['inc']) + '</div></div></section>\n'
        if pg['work']:
            m += f'<section class="soft"><div class="wrap"><h2>{u["work"]}</h2><div class="work{" sq" if pg["work"][0].startswith("g_") else ""}">' + ''.join(f'<figure><img src="{W[k][0]}" alt="{e(W[k][1])}: {e(W[k][2+i])}" loading="lazy"><figcaption><b>{e(W[k][1])}</b>{e(W[k][2+i])}</figcaption></figure>' for k in pg['work']) + '</div></div></section>\n'
        m += f'<section><div class="wrap"><h2>{u["how"]}</h2><ol class="steps">' + ''.join(f'<li><b>{e(t)}</b>{e(d)}</li>' for t, d in u['steps']) + '</ol></div></section>\n'
        lt, lh = c['plink']; href = '@WA@' if lh == 'wa' else p + lh; ext = ' target="_blank" rel="noopener"' if lh == 'wa' else ''
        body = f'<p>{e(c["price"])}</p>' if c['price'] else '<ul class="prices">' + ''.join(f'<li><span>{n} {u["vid1"] if n == 1 else u["vid"]}</span><b dir="ltr">${v}</b></li>' for n, v in PRICES) + '</ul>'
        m += f'<section class="soft"><div class="wrap narrow"><h2>{e(c["ph"])}</h2>{body}<a class="btn wine" href="{href}"{ext}>{e(lt)}</a></div></section>\n'
        m += f'<section><div class="wrap narrow"><h2>{u["faq"]}</h2>' + ''.join(f'<details><summary>{e(q)}</summary><p>{e(x)}</p></details>' for q, x in c['faq']) + '</div></section>\n'
        if pg['slug'] == 'restaurant-marketing-lebanon':
            m += ''.join(f'<section class="soft"><div class="wrap narrow"><h2>{e(k[lang]["h1"])}</h2><p>{e(k[lang]["lead"])}</p><a class="btn wine" href="{p}{k["slug"]}/">{"Read the case study" if lang == "en" else "اقرأ دراسة الحالة"}</a></div></section>\n' for k in CASES if 'restaurant-marketing-lebanon' in k['rel'])
        m += related(pg['rel'], lang)
        page(pg['slug'], lang, c, m, {"@type":"Service","name":c['h1'],"description":c['desc'],"serviceType":pg['en']['nav'],"areaServed":{"@type":"Country","name":"Lebanon"},"provider":ORG})
for lang in ('en', 'ar'):
    c = ARTICLE[lang]
    page(ARTICLE['slug'], lang, c, f'<article><div class="wrap narrow"><p class="by">{U[lang]["by"]} · <time datetime="{ARTICLE["date"]}">{ARTICLE["date"]}</time></p>{c["body"]}</div></article>\n' + related(['social-media-management-lebanon','white-label-video-editing','meta-tiktok-ads-lebanon'], lang),
         {"@type":"Article","headline":c['h1'],"description":c['desc'],"inLanguage":lang,"datePublished":ARTICLE['date'],"image":B+"/og-cover.jpg","author":{"@type":"Organization","name":"Qarar Marketing Agency","url":B+"/"},"publisher":ORG})

for k in CASES:
    for lang in ('en', 'ar'):
        c = k[lang]; nums = ''.join(f'<li><b dir="ltr">{e(n)}</b>{e(t)}</li>' for n, t in c['nums'])
        page(k['slug'], lang, c, f'<section class="nums"><div class="wrap"><ul>{nums}</ul></div></section>\n<article><div class="wrap narrow">{c["body"]}</div></article>\n' + related(k['rel'], lang),
             {"@type":"Article","headline":c['h1'],"description":c['desc'],"inLanguage":lang,"datePublished":"2026-12-28","image":B+"/og-cover.jpg","author":{"@type":"Organization","name":"Qarar Marketing Agency","url":B+"/"},"publisher":ORG})

# ---------- sitemap ----------
today = datetime.date.today().isoformat(); x = ''
for path in [''] + [s + '/' for s in SLUGS]:
    al = ''.join(f'<xhtml:link rel="alternate" hreflang="{l}" href="{B}{u}{path}"/>' for l, u in (('en', '/'), ('ar', '/ar/'), ('x-default', '/')))
    for u in ('/', '/ar/'): x += f'  <url><loc>{B}{u}{path}</loc><lastmod>{today}</lastmod>{al}</url>\n'
write('sitemap.xml', f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">\n{x}</urlset>\n')
print('Built', 1 + 2 * len(SLUGS), 'pages')
