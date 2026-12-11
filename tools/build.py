import json, os, html, datetime, sys
sys.path.insert(0, os.path.dirname(__file__))
from guides import GUIDES
from guides_en import GUIDES_EN
import re, glob

SITE = "https://bantay.dunong.org"
OUT = os.path.join(os.path.dirname(__file__), "..")
TODAY = datetime.date.today().isoformat()
VER = "2"

# Iisang header para sa lahat ng pages (Scam Checker at AI Video Checker, Taglish at English).
# Ginagamit din ito para palitan ang header ng /ai-video/ pages (tingnan ang sync_ai_video sa ibaba).
NAV = {
    "fil": dict(home="/", ai="/ai-video/", guides="/gabay/", report="/saan-magreport",
                scam=("Scam", " Checker"), ai_lbl="AI Video", guides_lbl="Gabay", report_lbl="Mag-report",
                tag="Totoo ba 'to?", menu="Pangunahing menu", lang_full="English", lang_short="EN", lang_code="en"),
    "en": dict(home="/en/", ai="/ai-video/en/", guides="/en/guides/", report="/en/report",
               scam=("Scam", " Checker"), ai_lbl="AI Video", guides_lbl="Guides", report_lbl="Report",
               tag="Is this real?", menu="Main menu", lang_full="Taglish", lang_short="TL", lang_code="fil"),
}

def header(lang, active, alt_href):
    n = NAV[lang]
    cur = lambda k: ' aria-current="page"' if k == active else ''
    return (f'<header class="bh"><div class="bh-in">'
            f'<a class="bh-logo" href="{n["home"]}"><img src="/favicon.svg" alt="" width="30" height="30">'
            f'<span><span class="bh-d">Dunong </span>Bantay<small>{html.escape(n["tag"])}</small></span></a>'
            f'<nav class="bh-nav" aria-label="{n["menu"]}">'
            f'<a href="{n["home"]}"{cur("scam")}>{n["scam"][0]}<span class="bh-lg">{n["scam"][1]}</span></a>'
            f'<a class="bh-ai" href="{n["ai"]}"{cur("ai")}>{n["ai_lbl"]}</a>'
            f'<a class="bh-gb" href="{n["guides"]}"{cur("guides")}>{n["guides_lbl"]}</a>'
            f'<a class="bh-rep" href="{n["report"]}"{cur("report")}>{n["report_lbl"]}</a>'
            f'<a class="bh-lang" id="langSwitch" href="{alt_href}" hreflang="{n["lang_code"]}" lang="{n["lang_code"]}">🌐 '
            f'<span class="bh-langfull">{n["lang_full"]}</span><span class="bh-langshort">{n["lang_short"]}</span></a>'
            f'</nav></div></header>')

FOOT = {
    "fil": dict(tagline="libreng scam checker para sa bawat Pilipino. Walang sign-up, walang account.",
                links='<a href="/gabay/">Lahat ng gabay</a> · <a href="/saan-magreport">Saan magre-report</a> · <a href="/tungkol">Tungkol at Privacy</a> · <a href="/en/">English</a>',
                note="Ang resulta ng checker ay gabay lang, hindi garantiya. Kapag may duda, tumawag sa 1326."),
    "en": dict(tagline="a free scam checker for every Filipino. No sign-up, no account.",
               links='<a href="/en/guides/">All guides</a> · <a href="/en/report">Where to report</a> · <a href="/en/about">About and privacy</a> · <a href="/">Taglish</a>',
               note="The checker's result is a guide, not a guarantee. When in doubt, call 1326."),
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

# AI Video Checker guides (pages live in /ai-video/, made separately)
AI_GUIDES = {
    "fil": [("/ai-video/gabay/paano-malaman-kung-ai-ang-video/", "Paano malaman kung AI ang video", "10 senyales na makikita mo mismo sa video, at 3 tanong bago mag-share."),
            ("/ai-video/gabay/ai-label-sa-youtube-tiktok-facebook/", "Saan makikita ang AI label", "YouTube, TikTok at Facebook, at bakit hindi lahat ng AI video ay may label."),
            ("/ai-video/gabay/ai-video-scam-at-hoax-sa-pilipinas/", "AI video scams at hoaxes", "Deepfake na endorsement, pekeng ayuda, voice clone at iba pa.")],
    "en": [("/ai-video/en/guides/how-to-tell-if-a-video-is-ai/", "How to tell if a video is AI", "10 signs you can spot in the video itself, and 3 questions before sharing."),
           ("/ai-video/en/guides/ai-labels-on-youtube-tiktok-facebook/", "Where to find AI labels", "YouTube, TikTok and Facebook, and why many AI videos have no label."),
           ("/ai-video/en/guides/ai-video-scams-and-hoaxes-philippines/", "AI video scams and hoaxes", "Deepfake endorsements, fake aid, voice clones and more.")],
}
def ai_cards(lang):
    return '<div class="grid">' + "".join(
        f'<a class="gcard" href="{u}"><strong>🎥 {html.escape(t)}</strong><span>{html.escape(d)}</span></a>' for u, t, d in AI_GUIDES[lang]) + "</div>"

# ---------- Home / checker ----------
home_body = """
<section class="hero">
  <span class="pill">Libre · Walang sign-up</span>
  <h1>Totoo ba 'to? Suriin muna bago maniwala.</h1>
  <p>I-paste ang kahina-hinalang text, chat, o link. Sasabihin namin kung mukhang scam, bakit, at ano ang dapat gawin.</p>
</section>

<div class="card">
  <label class="big" for="msg">Ang mensahe o link</label>
  <textarea id="msg" placeholder="Halimbawa: GCash: Your account will be suspended. Verify now at…"></textarea>
  <div class="row">
    <button class="btn primary" id="checkBtn">🔍 Suriin</button>
  </div>
  <div class="row">
    <button class="btn ghost small" id="pasteBtn" type="button">📋 I-paste</button>
    <label class="btn ghost small" for="imgInput" style="cursor:pointer">🖼️ Screenshot</label>
    <input type="file" id="imgInput" accept="image/*" class="hidden">
  </div>
  <div id="ocrStatus"></div>
  <div class="examples" id="examples">Subukan ang halimbawa: </div>
  <p class="privacy">🔒 <span>Sa phone mo lang sinusuri ang mensahe. Wala kaming sine-save o ipinapadala kahit saan.</span></p>
</div>

<section class="card result" id="result" aria-live="polite"></section>

<div class="hotline">
  <div style="font-size:2rem">☎️</div>
  <div><a class="num" href="tel:1326">1326</a><br><span class="note">Anti-scam hotline ng gobyerno (CICC). Libre, 24/7, kasama ang holidays.</span></div>
</div>

<a class="ai-promo" href="/ai-video/">
  <span class="ai-emo">🎥</span>
  <span><strong>Bago: AI ba 'to? AI Video Checker</strong><span>I-paste ang link ng video mula TikTok, YouTube o Facebook at alamin kung AI o totoo. May English version din.</span></span>
  <span class="ai-go">Suriin ang video ›</span>
</a>

<h2 style="margin-top:30px">Kilalanin ang karaniwang scam</h2>
""" + guide_cards(limit=6) + """
<p><a href="/gabay/">Tingnan lahat ng gabay →</a></p>

<h2 style="margin-top:30px">Paano gumagana ang checker?</h2>
<p>Hinahanap ng Dunong Bantay ang mga palatandaang madalas makita sa scam sa Pilipinas: paghingi ng OTP o MPIN, pagmamadali, pekeng website na gumagaya sa GCash, bangko o gobyerno, "nanalo ka" na promo, task scam, parcel scam, at iba pa. Tinitingnan din nito ang links — kung naka-shorten, kung ginagaya ang totoong brand, o kung kakaiba ang dulo ng website.</p>
<p class="note">Walang checker na perpekto. Kahit "Walang nakitang palatandaan" ang resulta, huwag pa ring ibigay ang OTP mo kaninuman.</p>

<script src="/rules.js?v=""" + VER + """"></script>
<script src="/app.js?v=""" + VER + """"></script>
"""
page("index", "Dunong Bantay — Scam Checker: Totoo ba 'to?",
     "Libreng scam checker para sa Pilipino. I-paste ang kahina-hinalang text, chat o link at alamin kung scam ito, bakit, at ano ang gagawin. Walang sign-up.",
     home_body,
     schema={"@context": "https://schema.org", "@type": "WebApplication", "name": "Dunong Bantay",
             "url": SITE + "/", "applicationCategory": "SecurityApplication", "operatingSystem": "Any",
             "inLanguage": "fil", "offers": {"@type": "Offer", "price": "0", "priceCurrency": "PHP"},
             "description": "Libreng scam checker para sa Pilipino."},
     alt="/en/", active="scam")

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
  <p><strong>May natanggap kang ganito?</strong> I-paste sa Dunong Bantay para malaman kung scam.</p>
  <a class="btn" href="/">🔍 Suriin ang mensahe</a>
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
<h2 style="margin-top:30px">Gabay tungkol sa AI videos at deepfakes</h2>
""" + ai_cards("fil") + """
<div class="cta-box"><p><strong>May kahina-hinalang mensahe?</strong></p><a class="btn" href="/">🔍 Suriin ngayon</a></div>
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
<div class="cta-box"><p><strong>Hindi sigurado kung scam?</strong></p><a class="btn" href="/">🔍 Suriin ang mensahe</a></div>
"""
page("saan-magreport", "Saan Magre-report ng Scam sa Pilipinas (1326 at iba pa) | Dunong Bantay",
     "Saan at paano magre-report ng online scam sa Pilipinas: CICC hotline 1326, eGovPH e-Report, NBI Cybercrime, PNP Anti-Cybercrime Group, SEC, at ang bangko o e-wallet mo.",
     rep, alt="/en/report", active="report")

# ---------- About + privacy ----------
about = """
<article>
<h1>Tungkol sa Dunong Bantay</h1>
<p class="lead">Ang Dunong Bantay ay libreng tool para matulungan ang bawat Pilipino — lalo na ang mga lolo, lola, magulang, at bagong gumagamit ng internet — na makilala ang scam bago pa sila maloko.</p>
<p>Bahagi ito ng <a href="https://dunong.org">Dunong</a>, kasama ang Dunong Basa (reading fluency), Dunong Agapay (libreng tools para sa simbahan at organisasyon), at Balitang Panalo (magandang balita).</p>

<h2>Privacy</h2>
<ul>
<li><strong>Walang sign-up at walang account.</strong></li>
<li><strong>Sa device mo lang sinusuri</strong> ang mensaheng ipini-paste mo. Hindi namin ito sine-save at hindi ipinapadala sa server namin.</li>
<li>Kapag gumamit ka ng screenshot, binabasa rin ito sa phone mo. Ang dina-download lang mula sa internet ay ang text reader (Tesseract.js) — hindi ina-upload ang litrato mo.</li>
<li>Puwedeng gumamit ang site ng Google AdSense o analytics na gumagamit ng cookies para magpakita ng ads at sukatin ang bisita. Puwede mong i-manage ang personalized ads sa Google Ad Settings.</li>
</ul>

<h2>Limitasyon</h2>
<p>Gabay lang ang resulta, hindi garantiya. Puwedeng may scam na hindi namin mahuli, at puwedeng may totoong mensahe na ma-flag. Kapag may duda, i-verify sa official app o website, o tumawag sa 1326.</p>

<h2>Makipag-ugnayan</h2>
<p>May bagong scam na nakita mo, o mali sa resulta? Ipaalam sa amin sa pamamagitan ng Dunong page.</p>
</article>
"""
page("tungkol", "Tungkol at Privacy | Dunong Bantay",
     "Tungkol sa Dunong Bantay, ang libreng scam checker ng Dunong. Walang sign-up at sa device mo lang sinusuri ang mensahe.", about,
     alt="/en/about")

# ====================== ENGLISH PAGES (/en/) ======================
# ---------- Home / checker (English) ----------
home_body_en = """
<section class="hero">
  <span class="pill">Free · No sign-up</span>
  <h1>Is this real? Check before you believe.</h1>
  <p>Paste a suspicious text, chat or link. We'll tell you if it looks like a scam, why, and what to do.</p>
</section>

<div class="card">
  <label class="big" for="msg">The message or link</label>
  <textarea id="msg" placeholder="Example: GCash: Your account will be suspended. Verify now at…"></textarea>
  <div class="row">
    <button class="btn primary" id="checkBtn">🔍 Check</button>
  </div>
  <div class="row">
    <button class="btn ghost small" id="pasteBtn" type="button">📋 Paste</button>
    <label class="btn ghost small" for="imgInput" style="cursor:pointer">🖼️ Screenshot</label>
    <input type="file" id="imgInput" accept="image/*" class="hidden">
  </div>
  <div id="ocrStatus"></div>
  <div class="examples" id="examples">Try an example: </div>
  <p class="privacy">🔒 <span>The message is checked on your phone only. We don't save it or send it anywhere.</span></p>
</div>

<section class="card result" id="result" aria-live="polite"></section>

<div class="hotline">
  <div style="font-size:2rem">☎️</div>
  <div><a class="num" href="tel:1326">1326</a><br><span class="note">The government's anti-scam hotline (CICC). Free, 24/7, holidays included.</span></div>
</div>

<a class="ai-promo" href="/ai-video/en/">
  <span class="ai-emo">🎥</span>
  <span><strong>New: Is this AI? AI Video Checker</strong><span>Paste a TikTok, YouTube or Facebook video link and find out if it's AI or real. Also in Taglish.</span></span>
  <span class="ai-go">Check a video ›</span>
</a>

<h2 style="margin-top:30px">Know the common scams</h2>
""" + guide_cards(limit=6, lang="en") + """
<p><a href="/en/guides/">See all guides →</a></p>

<h2 style="margin-top:30px">How does the checker work?</h2>
<p>Dunong Bantay looks for the signs often found in scams in the Philippines: requests for your OTP or MPIN, pressure to hurry, fake websites imitating GCash, banks or the government, "you won" promos, task scams, parcel scams and more. It also checks links — whether they're shortened, imitate a real brand, or have an unusual ending.</p>
<p class="note">No checker is perfect. Even if the result says "No common warning signs found," never give your OTP to anyone.</p>

<script src="/rules.js?v=""" + VER + """"></script>
<script src="/app.js?v=""" + VER + """"></script>
"""
page("en/index", "Dunong Bantay — Scam Checker: Is This Real?",
     "A free scam checker for Filipinos. Paste a suspicious text, chat or link to find out if it's a scam, why, and what to do. No sign-up.",
     home_body_en,
     schema={"@context": "https://schema.org", "@type": "WebApplication", "name": "Dunong Bantay",
             "url": SITE + "/en/", "applicationCategory": "SecurityApplication", "operatingSystem": "Any",
             "inLanguage": "en", "offers": {"@type": "Offer", "price": "0", "priceCurrency": "PHP"},
             "description": "A free scam checker for Filipinos."},
     lang="en", alt="/", active="scam")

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
  <p><strong>Got a message like this?</strong> Paste it into Dunong Bantay to find out if it's a scam.</p>
  <a class="btn" href="/en/">🔍 Check the message</a>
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
<h2 style="margin-top:30px">Guides on AI videos and deepfakes</h2>
""" + ai_cards("en") + """
<div class="cta-box"><p><strong>Got a suspicious message?</strong></p><a class="btn" href="/en/">🔍 Check it now</a></div>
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
<div class="cta-box"><p><strong>Not sure if it's a scam?</strong></p><a class="btn" href="/en/">🔍 Check the message</a></div>
"""
page("en/report", "Where to Report a Scam in the Philippines (1326 and More) | Dunong Bantay",
     "Where and how to report an online scam in the Philippines: CICC hotline 1326, eGovPH e-Report, NBI Cybercrime, PNP Anti-Cybercrime Group, SEC, and your bank or e-wallet.",
     rep_en, lang="en", alt="/saan-magreport", active="report")

# ---------- About + privacy (English) ----------
about_en = """
<article>
<h1>About Dunong Bantay</h1>
<p class="lead">Dunong Bantay is a free tool to help every Filipino — especially grandparents, parents and people new to the internet — recognize scams before they get fooled.</p>
<p>It is part of <a href="https://dunong.org">Dunong</a>, together with Dunong Basa (reading fluency), Dunong Agapay (free tools for churches and organizations) and Balitang Panalo (good news).</p>

<h2>Privacy</h2>
<ul>
<li><strong>No sign-up and no account.</strong></li>
<li><strong>Messages are checked only on your device.</strong> We don't save what you paste and don't send it to our server.</li>
<li>If you use a screenshot, it is also read on your phone. The only thing downloaded from the internet is the text reader (Tesseract.js) — your photo is not uploaded.</li>
<li>The site may use Google AdSense or analytics, which use cookies to show ads and measure visits. You can manage personalized ads in Google Ad Settings.</li>
</ul>

<h2>Limits</h2>
<p>The result is a guide, not a guarantee. Some scams may slip through, and some real messages may be flagged. When in doubt, verify through the official app or website, or call 1326.</p>

<h2>Contact</h2>
<p>Found a new scam, or a wrong result? Let us know through the Dunong page.</p>
</article>
"""
page("en/about", "About and Privacy | Dunong Bantay",
     "About Dunong Bantay, Dunong's free scam checker. No sign-up, and messages are checked only on your device.", about_en,
     lang="en", alt="/tungkol")

# ---------- 404 ----------
page("404", "Hindi makita ang page | Dunong Bantay", "Hindi makita ang page.",
     '<section class="hero"><h1>Hindi makita ang page</h1><p>Baka mali ang link. <a href="/">Bumalik sa checker</a> o <a href="/gabay/">tingnan ang mga gabay</a>.</p>'
     '<p lang="en" style="margin-top:14px"><strong>Page not found.</strong> The link may be wrong. <a href="/en/">Go to the checker</a> or <a href="/en/guides/">see the guides</a>.</p></section>')

# ---------- sitemap, robots, CNAME, manifest, service worker ----------
urls = ["/", "/gabay/", "/saan-magreport", "/tungkol"] + [f"/gabay/{g['slug']}" for g in GUIDES]
urls += ["/en/", "/en/guides/", "/en/report", "/en/about"] + [f"/en/guides/{g['slug']}" for g in GUIDES]
# AI Video Checker (sariling folder at theme sa /ai-video/)
urls += ["/ai-video/", "/ai-video/gabay/", "/ai-video/gabay/paano-malaman-kung-ai-ang-video/",
         "/ai-video/gabay/ai-label-sa-youtube-tiktok-facebook/", "/ai-video/gabay/ai-video-scam-at-hoax-sa-pilipinas/",
         "/ai-video/en/", "/ai-video/en/guides/", "/ai-video/en/guides/how-to-tell-if-a-video-is-ai/",
         "/ai-video/en/guides/ai-labels-on-youtube-tiktok-facebook/", "/ai-video/en/guides/ai-video-scams-and-hoaxes-philippines/"]
sm = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + \
     "".join(f"  <url><loc>{SITE}{u}</loc><lastmod>{TODAY}</lastmod></url>\n" for u in urls) + "</urlset>\n"
open(os.path.join(OUT, "sitemap.xml"), "w").write(sm)
open(os.path.join(OUT, "robots.txt"), "w").write(f"User-agent: *\nAllow: /\nSitemap: {SITE}/sitemap.xml\n")
open(os.path.join(OUT, "CNAME"), "w").write("bantay.dunong.org\n")
manifest = {
  "name": "Dunong Bantay — Scam Checker", "short_name": "Bantay", "lang": "fil",
  "start_url": "/", "scope": "/", "display": "standalone",
  "background_color": "#fbf7f2", "theme_color": "#d9684f",
  "description": "Totoo ba 'to? Libreng scam checker para sa Pilipino.",
  "icons": [{"src": "/icon-192.png", "sizes": "192x192", "type": "image/png"},
            {"src": "/icon-512.png", "sizes": "512x512", "type": "image/png", "purpose": "any maskable"}],
  "share_target": {"action": "/", "method": "GET", "params": {"title": "title", "text": "text", "url": "url"}}
}
open(os.path.join(OUT, "manifest.json"), "w").write(json.dumps(manifest, ensure_ascii=False, indent=2))
pages = ["/", "/header.css?v=" + VER, "/style.css?v=" + VER, "/rules.js?v=" + VER, "/app.js?v=" + VER, "/favicon.svg", "/saan-magreport", "/gabay/"]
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

def sync_ai_video():
    """Ilagay ang iisang header sa lahat ng /ai-video/ pages (may sariling navy theme ang laman nila)."""
    root = os.path.join(OUT, "ai-video")
    n = 0
    for fp in glob.glob(os.path.join(root, "**", "*.html"), recursive=True):
        doc = open(fp, encoding="utf-8").read()
        lang = "en" if re.search(r'<html lang="en"', doc) else "fil"
        other = "fil" if lang == "en" else "en"
        m = re.search(r'<link rel="alternate" hreflang="%s" href="https://bantay\.dunong\.org([^"]*)"' % other, doc)
        alt = m.group(1) if m else ("/ai-video/" if lang == "en" else "/ai-video/en/")
        rel = os.path.relpath(fp, root).replace(os.sep, "/")
        active = "ai"  # buong /ai-video/ section
        hdr = header(lang, active, alt)
        doc, k = re.subn(r'<header class="(?:top|bh)".*?</header>', lambda _m: hdr, doc, count=1, flags=re.S)
        assert k == 1, fp
        doc = re.sub(r'<link rel="stylesheet" href="/header\.css[^"]*">\n?', "", doc)
        doc = re.sub(r'(<link rel="stylesheet" href="[^"]*style\.css">)', '<link rel="stylesheet" href="/header.css?v=' + VER + '">\n\\1', doc, count=1)
        open(fp, "w", encoding="utf-8").write(doc)
        n += 1
    return n

print("built", len(urls), "pages; synced header in", sync_ai_video(), "ai-video pages")
