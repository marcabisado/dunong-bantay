import json, os, html, datetime, sys
sys.path.insert(0, os.path.dirname(__file__))
from guides import GUIDES
from guides_en import GUIDES_EN
import re, glob

SITE = "https://bantay.dunong.org"
OUT = os.path.join(os.path.dirname(__file__), "..")
TODAY = datetime.date.today().isoformat()
VER = "3"

# Iisang header para sa lahat ng pages (Taglish at English).
NAV = {
    "fil": dict(home="/", guides="/gabay/", report="/saan-magreport",
                guides_lbl="Gabay", report_lbl="Mag-report",
                tag="Gabay laban sa scam", menu="Pangunahing menu", lang_full="English", lang_short="EN", lang_code="en"),
    "en": dict(home="/en/", guides="/en/guides/", report="/en/report",
               guides_lbl="Guides", report_lbl="Report",
               tag="Guides against scams", menu="Main menu", lang_full="Taglish", lang_short="TL", lang_code="fil"),
}

def header(lang, active, alt_href):
    n = NAV[lang]
    cur = lambda k: ' aria-current="page"' if k == active else ''
    return (f'<header class="bh"><div class="bh-in">'
            f'<a class="bh-logo" href="{n["home"]}"><img src="/favicon.svg" alt="" width="30" height="30">'
            f'<span><span class="bh-d">Dunong </span>Bantay<small>{html.escape(n["tag"])}</small></span></a>'
            f'<nav class="bh-nav" aria-label="{n["menu"]}">'
            f'<a href="{n["guides"]}"{cur("guides")}>{n["guides_lbl"]}</a>'
            f'<a href="{n["report"]}"{cur("report")}>{n["report_lbl"]}</a>'
            f'<a class="bh-lang" id="langSwitch" href="{alt_href}" hreflang="{n["lang_code"]}" lang="{n["lang_code"]}">🌐 '
            f'<span class="bh-langfull">{n["lang_full"]}</span><span class="bh-langshort">{n["lang_short"]}</span></a>'
            f'</nav></div></header>')

FOOT = {
    "fil": dict(tagline="libreng gabay laban sa scam para sa bawat Pilipino.",
                links='<a href="/gabay/">Lahat ng gabay</a> · <a href="/saan-magreport">Saan magre-report</a> · <a href="/tungkol">Tungkol at Privacy</a> · <a href="/en/">English</a>',
                note="Kapag may duda, huwag magbayad at huwag magbigay ng OTP. Tumawag sa 1326."),
    "en": dict(tagline="free guides against scams for every Filipino.",
               links='<a href="/en/guides/">All guides</a> · <a href="/en/report">Where to report</a> · <a href="/en/about">About and privacy</a> · <a href="/">Taglish</a>',
               note="When in doubt, don't pay and don't share your OTP. Call 1326."),
}

def page(path, title, desc, body, schema=None, extra_head="", lang="fil", alt=None, active=None):
    """path: file path without .html (e.g. 'gabay/love-scam', 'en/guides/love-scam').
       alt: URL path of the same page in the other language (e.g. '/en/guides/love-scam')."""
    def url_of(pth):
        if pth == "index": return "/"
        if pth.endswith("/index"): return "/" + pth[:-5]
        return "/" + pth
    canon = SITE + url_of(path)
    ld = f'<script type="application/ld+json">{json.dumps(schema, ensure_ascii=False)}</script>' if schema else ""
    hl = ""
    if alt:
        fil_u, en_u = (url_of(path), alt) if lang == "fil" else (alt, url_of(path))
        hl = (f'<link rel="alternate" hreflang="fil" href="{SITE}{fil_u}">\n'
              f'<link rel="alternate" hreflang="en" href="{SITE}{en_u}">\n'
              f'<link rel="alternate" hreflang="x-default" href="{SITE}{fil_u}">\n')
    f = FOOT[lang]
    doc = f"""<!DOCTYPE html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(title)}</title>
<meta name="description" content="{html.escape(desc)}">
<link rel="canonical" href="{canon}">
{hl}<meta property="og:type" content="website">
<meta property="og:site_name" content="Dunong Bantay">
<meta property="og:title" content="{html.escape(title)}">
<meta property="og:description" content="{html.escape(desc)}">
<meta property="og:url" content="{canon}">
<meta property="og:image" content="{SITE}/og.png">
<meta property="og:locale" content="{'en_PH' if lang == 'en' else 'fil_PH'}">
<meta name="theme-color" content="#d9684f">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="apple-touch-icon" href="/icon-192.png">
<link rel="manifest" href="/manifest.json">
<link rel="stylesheet" href="/header.css?v={VER}">
<link rel="stylesheet" href="/style.css?v={VER}">
{extra_head}{ld}
</head>
<body>
{header(lang, active, alt or ('/en/' if lang == 'fil' else '/'))}
<main class="wrap">
{body}
</main>
<footer class="site"><div class="wrap">
  <strong>Dunong Bantay</strong> — {f['tagline']}
  <div class="strands">
    <a href="https://dunong.org">Dunong</a>
    <a href="https://basa.dunong.org">Dunong Basa</a>
    <a href="https://agapay.dunong.org/">Dunong Agapay</a>
    <a href="https://laro.dunong.org/">Dunong Laro</a>
    <a href="https://balita.dunong.org">Balitang Panalo</a>
  </div>
  {f['links']}
  <p style="margin:12px 0 0">{f['note']}</p>
</div></footer>
</body>
</html>
"""
    fp = os.path.join(OUT, path + ".html")
    os.makedirs(os.path.dirname(fp), exist_ok=True)
    open(fp, "w", encoding="utf-8").write(doc)

def guide_cards(exclude=None, limit=None, lang="fil"):
    items = [g for g in GUIDES if g["slug"] != exclude][:limit]
    if lang == "en":
        return '<div class="grid">' + "".join(
            f'<a class="gcard" href="/en/guides/{g["slug"]}"><strong>{html.escape(GUIDES_EN[g["slug"]]["title"].split(":")[0])}</strong><span>{html.escape(GUIDES_EN[g["slug"]]["short"])}</span></a>'
            for g in items) + "</div>"
    return '<div class="grid">' + "".join(
        f'<a class="gcard" href="/gabay/{g["slug"]}"><strong>{html.escape(g["title"].split(":")[0])}</strong><span>{html.escape(g["short"])}</span></a>'
        for g in items) + "</div>"

# ---------- Home (guides hub) ----------
home_body = """
<section class="hero">
  <span class="pill">Libre · Walang sign-up</span>
  <h1>Kilalanin ang scam bago ka maloko.</h1>
  <p>Simpleng gabay sa mga karaniwang scam sa Pilipinas: paano ito gumagana, paano makikilala, at ano ang gagawin.</p>
</section>
""" + guide_cards() + """
<div class="hotline">
  <div style="font-size:2rem">☎️</div>
  <div><a class="num" href="tel:1326">1326</a><br><span class="note">Anti-scam hotline ng gobyerno (CICC). Libre, 24/7, kasama ang holidays.</span></div>
</div>
<p><a href="/saan-magreport">Saan at paano magre-report ng scam →</a></p>
"""
page("index", "Dunong Bantay — Gabay Laban sa Scam sa Pilipinas",
     "Libreng gabay sa Taglish tungkol sa OTP scam, task scam, parcel scam, loan app, investment scam, love scam, pekeng ayuda at iba pa, at kung saan magre-report.",
     home_body, alt="/en/", active="guides")

# ---------- Guide pages ----------
for g in GUIDES:
    body = f"""
<div class="crumbs"><a href="/">Dunong Bantay</a> › <a href="/gabay/">Gabay</a></div>
<article>
<h1>{html.escape(g['title'])}</h1>
<p class="note">Ganito ang itsura:</p>
<div class="example-msg">{html.escape(g['example'])}</div>
{g['body']}
</article>
<div class="cta-box">
  <p><strong>Nabiktima, o may natanggap kang ganito?</strong> Alamin kung saan magre-report.</p>
  <a class="btn" href="/saan-magreport">🚨 Saan magre-report</a>
</div>
<h2>Iba pang gabay</h2>
{guide_cards(exclude=g['slug'], limit=4)}
"""
    schema = {"@context": "https://schema.org", "@type": "Article", "headline": g["title"],
              "description": g["desc"], "inLanguage": "fil", "datePublished": TODAY, "dateModified": TODAY,
              "author": {"@type": "Organization", "name": "Dunong"},
              "publisher": {"@type": "Organization", "name": "Dunong", "url": "https://dunong.org"},
              "mainEntityOfPage": f"{SITE}/gabay/{g['slug']}"}
    page("gabay/" + g["slug"], g["title"] + " | Dunong Bantay", g["desc"], body, schema=schema,
         alt="/en/guides/" + g["slug"], active="guides")

# ---------- Guide index ----------
gi = """
<section class="hero"><h1>Gabay laban sa scam</h1>
<p>Simpleng paliwanag ng mga karaniwang scam sa Pilipinas — paano ito gumagana, paano makikilala, at ano ang gagawin.</p></section>
""" + guide_cards() + """
<div class="cta-box"><p><strong>Nabiktima ng scam?</strong></p><a class="btn" href="/saan-magreport">🚨 Saan magre-report</a></div>
"""
page("gabay/index", "Gabay Laban sa Scam sa Pilipinas | Dunong Bantay",
     "Mga gabay sa Taglish tungkol sa OTP scam, task scam, parcel scam, loan app, investment scam, love scam, pekeng ayuda at iba pa.", gi,
     alt="/en/guides/", active="guides")

# ---------- Where to report ----------
rep = """
<div class="crumbs"><a href="/">Dunong Bantay</a> › Saan magre-report</div>
<article>
<h1>Saan Magre-report ng Scam sa Pilipinas</h1>
<p class="lead">Mas mabilis kumilos, mas malaki ang tsansang mapigilan ang pinsala. Narito ang official na mga paraan para mag-report.</p>

<div class="hotline">
  <div style="font-size:2rem">☎️</div>
  <div><a class="num" href="tel:1326">1326</a><br><strong>CICC Inter-Agency Response Center</strong><br>
  <span class="note">Ang national anti-scam hotline. Toll-free, 24/7, kasama ang weekends at holidays. Para sa text scam, phishing, investment scam, love scam, hacked account, online selling, at iba pa.</span></div>
</div>

<h2>1. Kung nawalan ka ng pera o nakuha ang account mo</h2>
<ul>
<li><strong>Bangko o e-wallet muna.</strong> Buksan ang Help Center ng GCash, Maya, o app ng bangko mo, o tawagan ang hotline na nakalista sa likod ng card o sa official website nila. Ipa-lock ang account at i-report ang transaksyon.</li>
<li><strong>Tumawag sa 1326</strong> para ma-coordinate sa bangko, e-wallet, at law enforcement.</li>
</ul>

<h2>2. Iba pang official na paraan</h2>
<ul>
<li><strong>eGovPH app</strong> — may e-Report feature para mag-submit ng scam report at screenshots.</li>
<li><strong>NBI Cybercrime Division</strong> — Taft Avenue, Manila. Email: <a href="mailto:ccd@nbi.gov.ph">ccd@nbi.gov.ph</a>. Hotline ng NBI: (02) 8523-8231.</li>
<li><strong>PNP Anti-Cybercrime Group</strong> — Camp Crame, Quezon City, o sa regional at local na police station ninyo. Tingnan ang official website nila sa <em>acg.pnp.gov.ph</em> at ang verified Facebook page nila.</li>
<li><strong>SEC</strong> — para sa investment scam at abusadong lending o loan app.</li>
</ul>

<h2>3. Ihanda ang ebidensya</h2>
<ul>
<li>Screenshots ng text o chat, kasama ang number o account ng nagpadala.</li>
<li>Reference numbers at screenshots ng bawat bayad o transfer.</li>
<li>Link ng website o profile ng scammer.</li>
<li>Petsa at oras ng mga nangyari.</li>
</ul>

<h2>Mag-ingat sa "recovery scam"</h2>
<p>Pagkatapos maloko, may mga account na mag-aalok na "ibabalik ang pera mo" kapalit ng bayad, o magpapanggap na taga-CICC, NBI, o PNP. <strong>Walang bayad ang pag-report sa gobyerno.</strong> Ang anumang humihingi ng bayad para "ma-recover" ang pera mo ay scam din.</p>
<p class="note">Huling na-update: Disyembre 2026. Kung may nagbago sa contact details, sundin ang nasa official website ng ahensya.</p>
</article>
<div class="cta-box"><p><strong>Gusto mong makilala ang iba pang scam?</strong></p><a class="btn" href="/gabay/">📖 Basahin ang mga gabay</a></div>
"""
page("saan-magreport", "Saan Magre-report ng Scam sa Pilipinas (1326 at iba pa) | Dunong Bantay",
     "Saan at paano magre-report ng online scam sa Pilipinas: CICC hotline 1326, eGovPH e-Report, NBI Cybercrime, PNP Anti-Cybercrime Group, SEC, at ang bangko o e-wallet mo.",
     rep, alt="/en/report", active="report")

# ---------- About + privacy ----------
about = """
<article>
<h1>Tungkol sa Dunong Bantay</h1>
<p class="lead">Ang Dunong Bantay ay libreng koleksyon ng gabay para matulungan ang bawat Pilipino, lalo na ang mga lolo, lola, magulang, at bagong gumagamit ng internet, na makilala ang scam bago pa sila maloko.</p>
<p>Bahagi ito ng <a href="https://dunong.org">Dunong</a>, kasama ang Dunong Basa (reading fluency), Dunong Agapay (libreng tools para sa simbahan at organisasyon), at Balitang Panalo (magandang balita).</p>

<h2>Privacy</h2>
<ul>
<li><strong>Walang sign-up at walang account.</strong></li>
<li>Puwedeng gumamit ang site ng Google AdSense o analytics na gumagamit ng cookies para magpakita ng ads at sukatin ang bisita. Puwede mong i-manage ang personalized ads sa Google Ad Settings.</li>
</ul>

<h2>Limitasyon</h2>
<p>Pangkalahatang gabay ang mga ito. Nagbabago ang paraan ng scammers, kaya kapag may duda, i-verify sa official app o website, o tumawag sa 1326.</p>

<h2>Makipag-ugnayan</h2>
<p>May bagong scam na nakita mo, o may mali sa gabay? Ipaalam sa amin sa pamamagitan ng Dunong page.</p>
</article>
"""
page("tungkol", "Tungkol at Privacy | Dunong Bantay",
     "Tungkol sa Dunong Bantay, ang libreng gabay laban sa scam ng Dunong. Walang sign-up.", about,
     alt="/en/about")

# ====================== ENGLISH PAGES (/en/) ======================
# ---------- Home (English) ----------
home_body_en = """
<section class="hero">
  <span class="pill">Free · No sign-up</span>
  <h1>Know the scam before it fools you.</h1>
  <p>Simple guides to common scams in the Philippines: how they work, how to recognize them, and what to do.</p>
</section>
""" + guide_cards(lang="en") + """
<div class="hotline">
  <div style="font-size:2rem">☎️</div>
  <div><a class="num" href="tel:1326">1326</a><br><span class="note">The government's anti-scam hotline (CICC). Free, 24/7, holidays included.</span></div>
</div>
<p><a href="/en/report">Where and how to report a scam →</a></p>
"""
page("en/index", "Dunong Bantay — Guides Against Scams in the Philippines",
     "Free guides on OTP scams, task scams, parcel scams, loan apps, investment scams, romance scams, fake aid and more, and where to report them.",
     home_body_en, lang="en", alt="/", active="guides")

# ---------- Guide pages (English) ----------
for g in GUIDES:
    e = GUIDES_EN[g["slug"]]
    body = f"""
<div class="crumbs"><a href="/en/">Dunong Bantay</a> › <a href="/en/guides/">Guides</a></div>
<article>
<h1>{html.escape(e['title'])}</h1>
<p class="note">What it looks like:</p>
<div class="example-msg">{html.escape(g['example'])}</div>
{e['body']}
</article>
<div class="cta-box">
  <p><strong>Scammed, or got a message like this?</strong> See where to report it.</p>
  <a class="btn" href="/en/report">🚨 Where to report</a>
</div>
<h2>More guides</h2>
{guide_cards(exclude=g['slug'], limit=4, lang="en")}
"""
    schema = {"@context": "https://schema.org", "@type": "Article", "headline": e["title"],
              "description": e["desc"], "inLanguage": "en", "datePublished": TODAY, "dateModified": TODAY,
              "author": {"@type": "Organization", "name": "Dunong"},
              "publisher": {"@type": "Organization", "name": "Dunong", "url": "https://dunong.org"},
              "mainEntityOfPage": f"{SITE}/en/guides/{g['slug']}"}
    page("en/guides/" + g["slug"], e["title"] + " | Dunong Bantay", e["desc"], body, schema=schema,
         lang="en", alt="/gabay/" + g["slug"], active="guides")

# ---------- Guide index (English) ----------
gi_en = """
<section class="hero"><h1>Guides against scams</h1>
<p>Simple explanations of common scams in the Philippines — how they work, how to recognize them, and what to do.</p></section>
""" + guide_cards(lang="en") + """
<div class="cta-box"><p><strong>Been scammed?</strong></p><a class="btn" href="/en/report">🚨 Where to report</a></div>
"""
page("en/guides/index", "Guides Against Scams in the Philippines | Dunong Bantay",
     "Guides on OTP scams, task scams, parcel scams, loan apps, investment scams, romance scams, fake aid and more.", gi_en,
     lang="en", alt="/gabay/", active="guides")

# ---------- Where to report (English) ----------
rep_en = """
<div class="crumbs"><a href="/en/">Dunong Bantay</a> › Where to report</div>
<article>
<h1>Where to Report a Scam in the Philippines</h1>
<p class="lead">The faster you act, the better the chance of limiting the damage. Here are the official ways to report.</p>

<div class="hotline">
  <div style="font-size:2rem">☎️</div>
  <div><a class="num" href="tel:1326">1326</a><br><strong>CICC Inter-Agency Response Center</strong><br>
  <span class="note">The national anti-scam hotline. Toll-free, 24/7, weekends and holidays included. For text scams, phishing, investment scams, romance scams, hacked accounts, online selling and more.</span></div>
</div>

<h2>1. If you lost money or your account was taken</h2>
<ul>
<li><strong>Your bank or e-wallet first.</strong> Open the Help Center in GCash, Maya or your bank's app, or call the hotline printed on the back of your card or on their official website. Have the account locked and report the transaction.</li>
<li><strong>Call 1326</strong> so they can coordinate with the bank, e-wallet and law enforcement.</li>
</ul>

<h2>2. Other official ways</h2>
<ul>
<li><strong>eGovPH app</strong> — has an e-Report feature for submitting scam reports and screenshots.</li>
<li><strong>NBI Cybercrime Division</strong> — Taft Avenue, Manila. Email: <a href="mailto:ccd@nbi.gov.ph">ccd@nbi.gov.ph</a>. NBI hotline: (02) 8523-8231.</li>
<li><strong>PNP Anti-Cybercrime Group</strong> — Camp Crame, Quezon City, or your regional and local police station. See their official website at <em>acg.pnp.gov.ph</em> and their verified Facebook page.</li>
<li><strong>SEC</strong> — for investment scams and abusive lending or loan apps.</li>
</ul>

<h2>3. Prepare your evidence</h2>
<ul>
<li>Screenshots of the texts or chats, including the sender's number or account.</li>
<li>Reference numbers and screenshots of every payment or transfer.</li>
<li>The link to the scammer's website or profile.</li>
<li>The dates and times of what happened.</li>
</ul>

<h2>Beware of "recovery scams"</h2>
<p>After you've been scammed, some accounts will offer to "get your money back" for a fee, or pretend to be from the CICC, NBI or PNP. <strong>Reporting to the government is free.</strong> Anyone asking for payment to "recover" your money is also a scammer.</p>
<p class="note">Last updated: December 2026. If contact details change, follow what is on the agency's official website.</p>
</article>
<div class="cta-box"><p><strong>Want to recognize other scams?</strong></p><a class="btn" href="/en/guides/">📖 Read the guides</a></div>
"""
page("en/report", "Where to Report a Scam in the Philippines (1326 and More) | Dunong Bantay",
     "Where and how to report an online scam in the Philippines: CICC hotline 1326, eGovPH e-Report, NBI Cybercrime, PNP Anti-Cybercrime Group, SEC, and your bank or e-wallet.",
     rep_en, lang="en", alt="/saan-magreport", active="report")

# ---------- About + privacy (English) ----------
about_en = """
<article>
<h1>About Dunong Bantay</h1>
<p class="lead">Dunong Bantay is a free collection of guides to help every Filipino, especially grandparents, parents and people new to the internet, recognize scams before they get fooled.</p>
<p>It is part of <a href="https://dunong.org">Dunong</a>, together with Dunong Basa (reading fluency), Dunong Agapay (free tools for churches and organizations) and Balitang Panalo (good news).</p>

<h2>Privacy</h2>
<ul>
<li><strong>No sign-up and no account.</strong></li>
<li>The site may use Google AdSense or analytics, which use cookies to show ads and measure visits. You can manage personalized ads in Google Ad Settings.</li>
</ul>

<h2>Limits</h2>
<p>These are general guides. Scammers keep changing their methods, so when in doubt, verify through the official app or website, or call 1326.</p>

<h2>Contact</h2>
<p>Found a new scam, or a mistake in a guide? Let us know through the Dunong page.</p>
</article>
"""
page("en/about", "About and Privacy | Dunong Bantay",
     "About Dunong Bantay, Dunong's free guides against scams. No sign-up.", about_en,
     lang="en", alt="/tungkol")

# ---------- 404 ----------
page("404", "Hindi makita ang page | Dunong Bantay", "Hindi makita ang page.",
     '<section class="hero"><h1>Hindi makita ang page</h1><p>Baka mali ang link. <a href="/">Bumalik sa home</a> o <a href="/gabay/">tingnan ang mga gabay</a>.</p>'
     '<p lang="en" style="margin-top:14px"><strong>Page not found.</strong> The link may be wrong. <a href="/en/">Go to the home page</a> or <a href="/en/guides/">see the guides</a>.</p></section>')

# ---------- sitemap, robots, CNAME, manifest, service worker ----------
urls = ["/", "/gabay/", "/saan-magreport", "/tungkol"] + [f"/gabay/{g['slug']}" for g in GUIDES]
urls += ["/en/", "/en/guides/", "/en/report", "/en/about"] + [f"/en/guides/{g['slug']}" for g in GUIDES]
sm = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + \
     "".join(f"  <url><loc>{SITE}{u}</loc><lastmod>{TODAY}</lastmod></url>\n" for u in urls) + "</urlset>\n"
open(os.path.join(OUT, "sitemap.xml"), "w").write(sm)
open(os.path.join(OUT, "robots.txt"), "w").write(f"User-agent: *\nAllow: /\nSitemap: {SITE}/sitemap.xml\n")
open(os.path.join(OUT, "CNAME"), "w").write("bantay.dunong.org\n")
manifest = {
  "name": "Dunong Bantay — Gabay Laban sa Scam", "short_name": "Bantay", "lang": "fil",
  "start_url": "/", "scope": "/", "display": "standalone",
  "background_color": "#fbf7f2", "theme_color": "#d9684f",
  "description": "Libreng gabay laban sa scam para sa Pilipino.",
  "icons": [{"src": "/icon-192.png", "sizes": "192x192", "type": "image/png"},
            {"src": "/icon-512.png", "sizes": "512x512", "type": "image/png", "purpose": "any maskable"}]
}
open(os.path.join(OUT, "manifest.json"), "w").write(json.dumps(manifest, ensure_ascii=False, indent=2))
pages = ["/", "/header.css?v=" + VER, "/style.css?v=" + VER, "/favicon.svg", "/saan-magreport", "/gabay/"]
sw = f"""const CACHE='bantay-v{VER}';
const CORE={json.dumps(pages)};
self.addEventListener('install',e=>{{e.waitUntil(caches.open(CACHE).then(c=>c.addAll(CORE)).then(()=>self.skipWaiting()))}});
self.addEventListener('activate',e=>{{e.waitUntil(caches.keys().then(ks=>Promise.all(ks.filter(k=>k!==CACHE).map(k=>caches.delete(k)))).then(()=>self.clients.claim()))}});
self.addEventListener('fetch',e=>{{
  const u=new URL(e.request.url);
  if(e.request.method!=='GET'||u.origin!==location.origin)return;
  e.respondWith(fetch(e.request).then(r=>{{const c=r.clone();caches.open(CACHE).then(x=>x.put(e.request,c));return r}})
    .catch(()=>caches.match(e.request,{{ignoreSearch:u.pathname==='/'}}).then(r=>r||caches.match('/'))));
}});
"""
open(os.path.join(OUT, "sw.js"), "w").write(sw)

print("built", len(urls), "pages")
