import json, os, html, datetime, sys
sys.path.insert(0, os.path.dirname(__file__))
from guides import GUIDES
from guides_en import GUIDES_EN
import help as helpdata
import directory
import papeles
import re, glob

SITE = "https://bantay.dunong.org"
OUT = os.path.join(os.path.dirname(__file__), "..")
TODAY = datetime.date.today().isoformat()
VER = "9"
# Pages with the wider laptop/tablet layout (style.css .wide); phones look the same.
WIDE = {"index", "en/index", "na-scam-ako", "saan-magreport", "en/scammed", "en/report"}

# Iisang header para sa lahat ng pages (Taglish at English).
NAV = {
    "fil": dict(home="/", guides="/gabay/", report="/saan-magreport", help="/na-scam-ako",
                guides_lbl="Gabay", report_lbl="Mag-report", help_lbl="Na-scam?",
                tag="Gabay laban sa scam", menu="Pangunahing menu", lang_full="English", lang_short="EN", lang_code="en"),
    "en": dict(home="/en/", guides="/en/guides/", report="/en/report", help="/en/scammed",
               guides_lbl="Guides", report_lbl="Report", help_lbl="Scammed?",
               tag="Guides against scams", menu="Main menu", lang_full="Tagalog", lang_short="TL", lang_code="fil"),
}

def header(lang, active, alt_href, self_href="/"):
    n = dict(NAV[lang], self=self_href)
    cur = lambda k: ' aria-current="page"' if k == active else ''
    here = "en" if lang == "en" else "tl"
    en_href = alt_href if lang == "fil" else n["self"]
    tl_href = alt_href if lang == "en" else n["self"]
    on = lambda k: ' aria-current="true"' if k == here else ''
    return (f'<header class="bh"><div class="bh-in">'
            f'<a class="bh-logo" href="{n["home"]}"><img src="/favicon.svg?v=dl" alt="" width="30" height="30">'
            f'<span><span class="bh-d">Dunong </span>Bantay<small>{html.escape(n["tag"])}</small></span></a>'
            f'<nav class="bh-nav" aria-label="{n["menu"]}">'
            f'<a href="{n["guides"]}"{cur("guides")}>{n["guides_lbl"]}</a>'
            f'<a class="bh-sos" href="{n["help"]}"{cur("help")}><span class="bh-x" aria-hidden="true">🆘 </span>{n["help_lbl"]}</a>'
            f'<a href="{n["report"]}"{cur("report")}>{n["report_lbl"]}</a>'
            f'</nav>'
            f'<div class="bh-lang" role="group" aria-label="Language / Wika">'
            f'<a href="{tl_href}" hreflang="fil" lang="fil" data-bl="tl"{on("tl")}><span class="bh-langfull">Tagalog</span><span class="bh-langshort">TL</span></a>'
            f'<a href="{en_href}" hreflang="en" lang="en" data-bl="en"{on("en")}><span class="bh-langfull">English</span><span class="bh-langshort">EN</span></a>'
            f'</div></div></header>')

FOOT = {
    "fil": dict(tagline="libreng gabay laban sa scam para sa bawat Pilipino.",
                links='<a href="/gabay/">Lahat ng gabay</a> · <a href="/na-scam-ako">Na-scam ako, ano\'ng gagawin?</a> · <a href="/saan-magreport">Saan magre-report</a> · <a href="/tungkol">Tungkol at Privacy</a> · <a href="/en/">English</a>',
                note="Kapag may duda, huwag magbayad at huwag magbigay ng OTP. Tumawag sa 1326."),
    "en": dict(tagline="free guides against scams for every Filipino.",
               links='<a href="/en/guides/">All guides</a> · <a href="/en/scammed">I got scammed, what now?</a> · <a href="/en/report">Where to report</a> · <a href="/en/about">About and privacy</a> · <a href="/">Tagalog</a>',
               note="When in doubt, don't pay and don't share your OTP. Call 1326."),
}

# "Bahagi ng Dunong" strip, the same on every Dunong site (source: balitang-panalo/scripts/dunong_family.py)
FAMILY = '<!-- dunong-family --><nav class="dfam" aria-label="Dunong sites"><style>.dfam{border-top:1px solid rgba(127,140,150,.28);padding:22px max(5vw,16px) 26px;font:14px/1.45 system-ui,sans-serif;color:inherit}.dfam-in{max-width:980px;margin:0 auto}.dfam-h{margin:0 0 10px;font-size:13px;letter-spacing:.04em;text-transform:uppercase;opacity:.72}.dfam-h a{color:inherit;font-weight:700}.dfam ul{list-style:none;margin:0;padding:0;display:grid;grid-template-columns:repeat(auto-fit,minmax(220px,1fr));gap:10px}.dfam li>*{display:block;height:100%;box-sizing:border-box;padding:10px 12px;border:1px solid rgba(127,140,150,.28);border-left:4px solid var(--dfc);border-radius:10px;color:inherit;text-decoration:none}.dfam a.dfam-c:hover,.dfam a.dfam-c:focus-visible{background:rgba(127,140,150,.10)}.dfam b{display:block;font-size:15px}.dfam span{display:block;opacity:.75}.dfam em{font-style:normal;font-size:12px;opacity:.7}@media print{.dfam{display:none!important}}</style><div class="dfam-in"><p class="dfam-h">Bahagi ng <a href="https://dunong.org/">Dunong</a></p><ul><li style="--dfc:#ffb733"><a class="dfam-c" href="https://balita.dunong.org/"><b>☀️ Balitang Panalo</b><span>Good news para sa bawat Pilipino, araw-araw</span></a></li><li style="--dfc:#63cccb"><a class="dfam-c" href="https://basa.dunong.org/"><b>📖 Dunong Basa</b><span>Bible-based reading practice para sa mga bata</span></a></li><li style="--dfc:#e3c786"><a class="dfam-c" href="https://agapay.dunong.org/"><b>⭐ Dunong Agapay</b><span>Libreng tools para sa church, school at iba pang organization</span></a></li><li style="--dfc:#d9842f"><a class="dfam-c" href="https://damayan.dunong.org/"><b><img src="https://dunong.org/assets/strands/damayan-128.png" alt="" width="20" height="20">Dunong Damayan</b><span>Tulong-tulong sa oras ng pangangailangan: Akay burol at abuloy page, at mga gabay</span></a></li><li style="--dfc:#2f7fd0"><a class="dfam-c" href="https://presyo.dunong.org/"><b><img src="https://dunong.org/assets/strands/presyo-128.png" alt="" width="20" height="20">Dunong Presyo</b><span>Libreng tools sa presyo: gas, ₱20 na bigas, padala at papeles</span></a></li><li style="--dfc:#8fcf6a"><a class="dfam-c" href="https://laro.dunong.org/"><b>🎮 Dunong Laro</b><span>Libreng Bible games para sa mga bata at kabataan</span></a></li><li style="--dfc:#d9684f"><a class="dfam-c" href="https://bantay.dunong.org/"><b>🛡️ Dunong Bantay</b><span>Libreng gabay laban sa scam para sa bawat Pilipino</span><em>Nandito ka · Home ›</em></a></li><li style="--dfc:#1b6b3a"><a class="dfam-c" href="https://asenso.dunong.org/"><b>🌱 Dunong Asenso</b><span>Libreng tools para sa negosyo, ipon at pera</span></a></li></ul></div></nav><!-- /dunong-family -->'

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
<link rel="icon" href="/favicon.svg?v=dl" type="image/svg+xml">
<link rel="apple-touch-icon" href="/icon-192.png?v=dl">
<link rel="manifest" href="/manifest.json">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Outfit:wght@500;600;700;800&display=swap">
<link rel="stylesheet" href="/header.css?v={VER}">
<link rel="stylesheet" href="/style.css?v={VER}">
<script>/* Iisang English / Tagalog na pili sa buong Dunong Bantay */(function(){{var K='bantay-lang',v;try{{v=localStorage.getItem(K)}}catch(e){{}}var h=document.documentElement.lang==='en'?'en':'tl';if((v==='en'||v==='tl')&&v!==h){{var a=document.querySelector('link[rel=alternate][hreflang='+(v==='en'?'en':'fil')+']');if(a)location.replace(new URL(a.href).pathname+location.hash)}}}})()</script>
{extra_head}{ld}
</head>
<body{' class="wide"' if path in WIDE else ''}>
{header(lang, active, alt or ('/en/' if lang == 'fil' else '/'), url_of(path))}
<main class="wrap">
{body}
</main>
<footer class="site"><div class="wrap">
  <strong>Dunong Bantay</strong> — {f['tagline']}
  {f['links']}
  <p style="margin:12px 0 0">{f['note']}</p>
</div></footer>
{FAMILY}
<script>document.querySelectorAll('[data-bl]').forEach(function(a){{a.addEventListener('click',function(e){{try{{localStorage.setItem('bantay-lang',a.dataset.bl)}}catch(x){{}}if(a.hasAttribute('aria-current')){{e.preventDefault();return}}e.preventDefault();location.href=a.href+location.hash}})}})</script>
<script>if('serviceWorker' in navigator&&location.protocol==='https:')navigator.serviceWorker.register('/sw.js').catch(function(){{}})</script>
<!-- Cloudflare Web Analytics --><script type='module' src='https://static.cloudflareinsights.com/beacon.min.js' data-cf-beacon='{{"token": "1165dacf41e048e7ae121510588b7a25"}}'></script><!-- End Cloudflare Web Analytics -->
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
<a class="sos" href="/na-scam-ako"><strong>🆘 Na-scam ka? Alamin ang gagawin ngayon</strong><span>Piliin ang nangyari at sundin ang mga hakbang, isa-isa →</span></a>
""" + papeles.promo("fil") + guide_cards() + """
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
  <p><strong>Nabiktima, o may natanggap kang ganito?</strong> Alamin ang gagawin at kung saan magre-report.</p>
  <a class="btn" href="/na-scam-ako">🆘 Na-scam ako, ano'ng gagawin?</a> <a class="btn" href="/saan-magreport">🚨 Saan magre-report</a>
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
""" + papeles.promo("fil") + guide_cards() + """
<div class="cta-box"><p><strong>Nabiktima ng scam?</strong></p><a class="btn" href="/saan-magreport">🚨 Saan magre-report</a></div>
"""
page("gabay/index", "Gabay Laban sa Scam sa Pilipinas | Dunong Bantay",
     "Mga gabay sa Taglish tungkol sa OTP scam, task scam, parcel scam, loan app, investment scam, love scam, pekeng ayuda at iba pa.", gi,
     alt="/en/guides/", active="guides")

# ---------- Where to report ----------
rep = directory.build("fil")
page("saan-magreport", "Saan Magre-report ng Scam sa Pilipinas (1326 at iba pa) | Dunong Bantay",
     "Lahat ng official na hotline para mag-report ng scam sa Pilipinas: CICC 1326, GCash, Maya, bangko, BSP, PNP Anti-Cybercrime Group, NBI, SEC, NPC, DTI, at text spam ng Globe at Smart.",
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
<a class="sos" href="/en/scammed"><strong>🆘 Got scammed? See what to do now</strong><span>Pick what happened and follow the steps, one at a time →</span></a>
""" + papeles.promo("en") + guide_cards(lang="en") + """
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
  <p><strong>Scammed, or got a message like this?</strong> See what to do and where to report it.</p>
  <a class="btn" href="/en/scammed">🆘 I got scammed, what now?</a> <a class="btn" href="/en/report">🚨 Where to report</a>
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
""" + papeles.promo("en") + guide_cards(lang="en") + """
<div class="cta-box"><p><strong>Been scammed?</strong></p><a class="btn" href="/en/report">🚨 Where to report</a></div>
"""
page("en/guides/index", "Guides Against Scams in the Philippines | Dunong Bantay",
     "Guides on OTP scams, task scams, parcel scams, loan apps, investment scams, romance scams, fake aid and more.", gi_en,
     lang="en", alt="/gabay/", active="guides")

# ---------- Where to report (English) ----------
rep_en = directory.build("en")
page("en/report", "Where to Report a Scam in the Philippines (1326 and More) | Dunong Bantay",
     "Every official hotline for reporting a scam in the Philippines: CICC 1326, GCash, Maya, banks, BSP, PNP Anti-Cybercrime Group, NBI, SEC, NPC, DTI, and Globe and Smart text spam reporting.",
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


# ---------- "Na-scam ako" step-by-step help (both languages) ----------
def help_body(lang):
    T = helpdata.TEXT[lang]
    sits = helpdata.SITUATIONS
    def steps(items, sid, part):
        return '<ol class="steps">' + "".join(
            f'<li><input type="checkbox" class="chk" id="c-{sid}-{part}{i}" data-k="{sid}-{part}{i}" aria-label="{T["now_h"] if part == "n" else T["today_h"]} {i+1}"><div>{x}</div></li>'
            for i, x in enumerate(items)) + '</ol>'
    chips = "".join(f'<button type="button" class="chip" data-id="{x["id"]}" aria-pressed="false"><span aria-hidden="true">{x["icon"]}</span> {html.escape(x[lang]["label"])}</button>' for x in sits)
    secs = "".join(
        f'<section class="sit" id="{x["id"]}"><h2><span aria-hidden="true">{x["icon"]}</span> {html.escape(x[lang]["label"])}</h2>'
        f'<p class="note">{html.escape(x[lang]["hint"])}</p>'
        f'<h3 class="now">⏱️ {T["now_h"]}</h3>{steps(x[lang]["now"], x["id"], "n")}'
        f'<h3>📅 {T["today_h"]}</h3>{steps(x[lang]["today"], x["id"], "t")}</section>'
        for x in sits)
    first = "".join(f"<li>{x}</li>" for x in T["first"])
    evid = "".join(f"<li>{x}</li>" for x in T["evid"])
    home = "/" if lang == "fil" else "/en/"
    return f"""
<div class="crumbs"><a href="{home}">Dunong Bantay</a> › {T['crumb']}</div>
<article class="helpme">
<h1>{T['h1']}</h1>
<p class="lead">{T['lead']}</p>
<div class="first"><h2>✋ {T['first_h']}</h2><ol>{first}</ol></div>
<div class="hotline small"><div style="font-size:1.6rem">☎️</div><div><a class="num" href="tel:1326">1326</a> <span class="note">CICC · 24/7</span></div></div>
<h2 id="pili" class="pick">{T['pick']}</h2>
<div class="chips" role="group" aria-labelledby="pili">{chips}<button type="button" class="chip all" id="showAll">{T['showall']}</button></div>
<noscript><p class="note">{T['noscript']}</p></noscript>
<div id="sits">{secs}</div>
<div class="toolbar" id="toolbar" hidden><span id="prog" aria-live="polite"></span><span class="tb-btns"><button type="button" class="btn ghost small" id="resetBtn">{T['reset']}</button><button type="button" class="btn ghost small" id="printBtn">{T['print']}</button></span></div>
<p class="honest">{T['honest']}</p>
<h2>📂 {T['evid_h']}</h2>
<ul>{evid}</ul>
<h2>⚠️ {T['recov_h']}</h2>
<p>{T['recov']}</p>
<h2>🤝 {T['family_h']}</h2>
<p>{T['family']}</p>
<p class="note">{T['updated']}</p>
</article>
<div class="cta-box"><p><strong>{T['dir_cta']}</strong></p><a class="btn" href="{T['report']}">🚨 {T['dir_cta']}</a></div>
<script>
(function(){{
  var PROG={json.dumps(T['progress'])}, KEY='bantay-help-v1', store={{}};
  try{{store=JSON.parse(localStorage.getItem(KEY)||'{{}}')||{{}}}}catch(e){{store={{}}}}
  function save(){{try{{localStorage.setItem(KEY,JSON.stringify(store))}}catch(e){{}}}}
  var chips=[].slice.call(document.querySelectorAll('.chip[data-id]')),
      secs=[].slice.call(document.querySelectorAll('.sit')),
      tb=document.getElementById('toolbar'), prog=document.getElementById('prog'),
      sel={{}}, all=false;
  function render(){{
    var any=all||Object.keys(sel).length>0;
    secs.forEach(function(s){{s.hidden=!(all||sel[s.id])}});
    chips.forEach(function(c){{c.setAttribute('aria-pressed',sel[c.dataset.id]?'true':'false')}});
    document.getElementById('showAll').setAttribute('aria-pressed',all?'true':'false');
    tb.hidden=!any; count();
  }}
  function count(){{
    var b=[].slice.call(document.querySelectorAll('.sit:not([hidden]) .chk')), d=b.filter(function(x){{return x.checked}}).length;
    prog.textContent=PROG.replace('{{d}}',d).replace('{{t}}',b.length);
  }}
  function pick(id,scroll){{
    all=false; sel[id]=true; render();
    if(scroll){{var el=document.getElementById(id); if(el) el.scrollIntoView({{behavior:'smooth',block:'start'}})}}
  }}
  chips.forEach(function(c){{c.addEventListener('click',function(){{
    var id=c.dataset.id; all=false;
    if(sel[id]){{delete sel[id]; render()}} else pick(id,true);
  }})}});
  document.getElementById('showAll').addEventListener('click',function(){{all=!all; sel={{}}; render()}});
  document.querySelectorAll('a[data-go]').forEach(function(a){{a.addEventListener('click',function(e){{e.preventDefault(); pick(a.dataset.go,true)}})}});
  document.querySelectorAll('.chk').forEach(function(b){{
    b.checked=!!store[b.dataset.k];
    b.closest('li').classList.toggle('done',b.checked);
    b.addEventListener('change',function(){{
      if(b.checked) store[b.dataset.k]=1; else delete store[b.dataset.k];
      b.closest('li').classList.toggle('done',b.checked); save(); count();
    }});
  }});
  document.getElementById('resetBtn').addEventListener('click',function(){{
    store={{}}; save(); document.querySelectorAll('.chk').forEach(function(b){{b.checked=false; b.closest('li').classList.remove('done')}}); count();
  }});
  document.getElementById('printBtn').addEventListener('click',function(){{window.print()}});
  var h=location.hash.slice(1);
  if(h&&document.getElementById(h)&&document.getElementById(h).classList.contains('sit')) pick(h,true); else render();
}})();
</script>
"""

for _lang in ("fil", "en"):
    _T = helpdata.TEXT[_lang]
    _faq = {"@context": "https://schema.org", "@type": "HowTo", "name": _T["h1"], "description": _T["desc"],
            "inLanguage": _lang,
            "step": [{"@type": "HowToStep", "name": x[_lang]["label"],
                      "text": re.sub(r"<[^>]+>", "", " ".join(x[_lang]["now"]))} for x in helpdata.SITUATIONS]}
    page(_T["path"], _T["title"], _T["desc"], help_body(_lang), schema=_faq, lang=_lang, alt=_T["alt"], active="help")

# ---------- Papeles nang walang fixer (both languages) ----------
papeles.build(page, SITE)

# ---------- 404 ----------
page("404", "Hindi makita ang page | Dunong Bantay", "Hindi makita ang page.",
     '<section class="hero"><h1>Hindi makita ang page</h1><p>Baka mali ang link. <a href="/">Bumalik sa home</a> o <a href="/gabay/">tingnan ang mga gabay</a>.</p>'
     '<p lang="en" style="margin-top:14px"><strong>Page not found.</strong> The link may be wrong. <a href="/en/">Go to the home page</a> or <a href="/en/guides/">see the guides</a>.</p></section>')

# ---------- sitemap, robots, CNAME, manifest, service worker ----------
urls = ["/", "/gabay/", "/na-scam-ako", "/saan-magreport", "/tungkol"] + [f"/gabay/{g['slug']}" for g in GUIDES]
urls += ["/en/", "/en/guides/", "/en/scammed", "/en/report", "/en/about"] + [f"/en/guides/{g['slug']}" for g in GUIDES]
urls += papeles.URLS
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
  "icons": [{"src": "/icon-192.png", "sizes": "192x192", "type": "image/png", "purpose": "any"},
            {"src": "/icon-512.png", "sizes": "512x512", "type": "image/png", "purpose": "any"},
            {"src": "/icon-maskable-512.png", "sizes": "512x512", "type": "image/png", "purpose": "maskable"}]
}
open(os.path.join(OUT, "manifest.json"), "w").write(json.dumps(manifest, ensure_ascii=False, indent=2))
pages = ["/", "/header.css?v=" + VER, "/style.css?v=" + VER, "/favicon.svg", "/na-scam-ako", "/saan-magreport", "/en/scammed", "/en/report", "/gabay/"] + papeles.ASSETS + papeles.URLS
sw = f"""const CACHE='bantay-v{VER}-papeles1';
const CORE={json.dumps(pages)};
self.addEventListener('install',e=>{{e.waitUntil(caches.open(CACHE).then(c=>c.addAll(CORE)).then(()=>self.skipWaiting()))}});
self.addEventListener('activate',e=>{{e.waitUntil(caches.keys().then(ks=>Promise.all(ks.filter(k=>k!==CACHE).map(k=>caches.delete(k)))).then(()=>self.clients.claim()))}});
self.addEventListener('fetch',e=>{{
  const u=new URL(e.request.url);
  if(e.request.method!=='GET'||u.origin!==location.origin)return;
  e.respondWith(fetch(e.request).then(r=>{{if(r.ok){{const c=r.clone();caches.open(CACHE).then(x=>x.put(e.request,c))}}return r}})
    .catch(()=>caches.match(e.request,{{ignoreSearch:!/\\.(css|js)$/.test(u.pathname)}}).then(r=>r||caches.match('/'))));
}});
"""
open(os.path.join(OUT, "sw.js"), "w").write(sw)

# Dunong bar (lamp + strand name) at the top of every page with the Dunong strip
import dunong_bar
dunong_bar.apply_all(OUT, "bantay")
print("built", len(urls), "pages")
