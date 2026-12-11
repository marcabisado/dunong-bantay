import json, os, html, datetime, sys
sys.path.insert(0, os.path.dirname(__file__))
from guides import GUIDES

SITE = "https://bantay.dunong.org"
OUT = os.path.join(os.path.dirname(__file__), "..")
TODAY = datetime.date.today().isoformat()
VER = "2"

def page(path, title, desc, body, schema=None, extra_head=""):
    canon = SITE + ("/" if path == "index" else "/" + path)
    ld = f'<script type="application/ld+json">{json.dumps(schema, ensure_ascii=False)}</script>' if schema else ""
    doc = f"""<!DOCTYPE html>
<html lang="fil">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(title)}</title>
<meta name="description" content="{html.escape(desc)}">
<link rel="canonical" href="{canon}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Dunong Bantay">
<meta property="og:title" content="{html.escape(title)}">
<meta property="og:description" content="{html.escape(desc)}">
<meta property="og:url" content="{canon}">
<meta property="og:image" content="{SITE}/og.png">
<meta name="theme-color" content="#d9684f">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="apple-touch-icon" href="/icon-192.png">
<link rel="manifest" href="/manifest.json">
<link rel="stylesheet" href="/style.css?v={VER}">
{extra_head}{ld}
</head>
<body>
<header class="site"><div class="wrap">
  <a class="logo" href="/"><img src="/favicon.svg" alt=""><span>Dunong Bantay<small>Totoo ba 'to?</small></span></a>
  <nav class="top"><a href="/">Scam<span class="lg"> Checker</span></a><a class="ai-link" href="/ai-video/">AI Video</a><a class="gb" href="/gabay/">Gabay</a><a class="opt" href="/saan-magreport">Mag-report</a></nav>
</div></header>
<main class="wrap">
{body}
</main>
<footer class="site"><div class="wrap">
  <strong>Dunong Bantay</strong> — libreng scam checker para sa bawat Pilipino. Walang sign-up, walang account.
  <div class="strands">
    <a href="https://dunong.org">Dunong</a>
    <a href="https://basa.dunong.org">Dunong Basa</a>
    <a href="https://lingkod.dunong.org">Dunong Lingkod</a>
    <a href="https://balita.dunong.org">Balitang Panalo</a>
  </div>
  <a href="/gabay/">Lahat ng gabay</a> · <a href="/saan-magreport">Saan magre-report</a> · <a href="/tungkol">Tungkol at Privacy</a>
  <p style="margin:12px 0 0">Ang resulta ng checker ay gabay lang, hindi garantiya. Kapag may duda, tumawag sa 1326.</p>
</div></footer>
</body>
</html>
"""
    fp = os.path.join(OUT, path + ".html")
    os.makedirs(os.path.dirname(fp), exist_ok=True)
    open(fp, "w", encoding="utf-8").write(doc)

def guide_cards(exclude=None, limit=None):
    items = [g for g in GUIDES if g["slug"] != exclude][:limit]
    return '<div class="grid">' + "".join(
        f'<a class="gcard" href="/gabay/{g["slug"]}"><strong>{html.escape(g["title"].split(":")[0])}</strong><span>{html.escape(g["short"])}</span></a>'
        for g in items) + "</div>"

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
             "description": "Libreng scam checker para sa Pilipino."})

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
    page("gabay/" + g["slug"], g["title"] + " | Dunong Bantay", g["desc"], body, schema=schema)

# ---------- Guide index ----------
gi = """
<section class="hero"><h1>Gabay laban sa scam</h1>
<p>Simpleng paliwanag ng mga karaniwang scam sa Pilipinas — paano ito gumagana, paano makikilala, at ano ang gagawin.</p></section>
""" + guide_cards() + """
<div class="cta-box"><p><strong>May kahina-hinalang mensahe?</strong></p><a class="btn" href="/">🔍 Suriin ngayon</a></div>
"""
page("gabay/index", "Gabay Laban sa Scam sa Pilipinas | Dunong Bantay",
     "Mga gabay sa Taglish tungkol sa OTP scam, task scam, parcel scam, loan app, investment scam, love scam, pekeng ayuda at iba pa.", gi)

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
     rep)

# ---------- About + privacy ----------
about = """
<article>
<h1>Tungkol sa Dunong Bantay</h1>
<p class="lead">Ang Dunong Bantay ay libreng tool para matulungan ang bawat Pilipino — lalo na ang mga lolo, lola, magulang, at bagong gumagamit ng internet — na makilala ang scam bago pa sila maloko.</p>
<p>Bahagi ito ng <a href="https://dunong.org">Dunong</a>, kasama ang Dunong Basa (reading fluency), Dunong Lingkod (libreng tools para sa simbahan at organisasyon), at Balitang Panalo (magandang balita).</p>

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
     "Tungkol sa Dunong Bantay, ang libreng scam checker ng Dunong. Walang sign-up at sa device mo lang sinusuri ang mensahe.", about)

# ---------- 404 ----------
page("404", "Hindi makita ang page | Dunong Bantay", "Hindi makita ang page.",
     '<section class="hero"><h1>Hindi makita ang page</h1><p>Baka mali ang link. <a href="/">Bumalik sa checker</a> o <a href="/gabay/">tingnan ang mga gabay</a>.</p></section>')

# ---------- sitemap, robots, CNAME, manifest, service worker ----------
urls = ["/", "/gabay/", "/saan-magreport", "/tungkol"] + [f"/gabay/{g['slug']}" for g in GUIDES]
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
pages = ["/", "/style.css?v=" + VER, "/rules.js?v=" + VER, "/app.js?v=" + VER, "/favicon.svg", "/saan-magreport", "/gabay/"]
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
