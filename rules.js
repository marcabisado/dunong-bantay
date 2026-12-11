/* Dunong Bantay — scam-check engine.
   Runs fully on the user's device. Nothing is sent anywhere.
   Each category has patterns; each pattern adds points and a reason (Taglish). */
(function (root) {
  'use strict';

  // ---------- Scam categories (each links to a guide page) ----------
  var CATEGORIES = [
    {
      id: 'otp', label: 'OTP / Account Phishing', guide: 'otp-mpin-scam',
      patterns: [
        [/\b(otp|one[- ]time[- ]pin|verification code|mpin|pin code)\b/, 4, 'Humihingi o bumabanggit ng OTP/MPIN. Walang totoong bangko o e-wallet na hihingi nito sa text o chat.'],
        [/(send|pakisend|pa-?send|i-?send|ibigay|pakibigay|i-?forward|forward|sabihin|i-?reply|reply|i-?screenshot).{0,30}(otp|code|pin|6[- ]digit)/, 6, 'Hinihingi sa iyo ang code na natanggap mo. Kapag ibinigay mo ito, makukuha nila ang account mo.'],
        [/(verify|i-?verify|update|i-?update|confirm|i-?confirm|re-?activate|unlock).{0,40}(account|acct|gcash|maya|wallet|bank)/, 3, 'Pinapa-"verify" o pinapa-update ang account mo gamit ang link — karaniwang phishing ito.'],
        [/(account|acct|wallet|gcash|maya).{0,40}(suspend|deactivat|block|lock|frozen|freeze|restrict|ma-?ba-?block|isasara|isara)/, 3, 'Tinatakot ka na isasara o ma-bablock ang account mo para magmadali ka.'],
        [/(unauthori[sz]ed|suspicious) (login|transaction|activity)/, 2, 'Sinasabing may "suspicious login" para mag-panic ka at mag-click.'],
        [/\b(password|passcode|card number|cvv|expiry)\b/, 3, 'Humihingi ng password o card details.'],
        [/(points?|rewards?).{0,30}(expir|mag-?e-?expire|ma-?expire|redeem)/, 2, 'Sinasabing mag-eexpire ang points mo — sikat na pain para sa phishing link.']
      ]
    },
    {
      id: 'job', label: 'Fake Job / Task Scam', guide: 'task-job-scam',
      patterns: [
        [/(like|follow|subscribe|rate|review|task|tasks).{0,40}(earn|kita|kikita|sahod|bayad|commission|₱|php|p\d)/, 4, 'Kikita ka raw sa simpleng "like, follow, o task" — klasikong task scam.'],
        [/(part[- ]?time|full[- ]?time|online job|work from home|wfh|hiring|hiring now|we are hiring|naghahanap kami)/, 1, 'Job offer na dumating nang hindi mo hinahanap.'],
        [/(₱|php|p)\s?\d{1,3}(,\d{3})*(\.\d+)?\s?(-|to|hanggang)?\s?(₱|php|p)?\s?\d*.{0,15}(per day|a day|daily|kada araw|isang araw|\/day)/, 3, 'Malaking kita kada araw para sa madaling trabaho — sobrang ganda para maging totoo.'],
        [/(telegram|whatsapp|wa\.me|t\.me).{0,40}(hr|recruit|mentor|receptionist|contact|add|message)/, 3, 'Pinapalipat ka sa Telegram o WhatsApp para kausapin ng "HR" o "mentor".'],
        [/(deposit|top[- ]?up|recharge|mag-?deposit|mag-?top up).{0,40}(task|level|vip|unlock|withdraw)/, 6, 'Pinapag-deposit ka bago maka-withdraw o maka-"level up" — dito na nawawala ang pera.'],
        [/(no experience|walang experience|kahit walang experience|no interview)/, 1, 'Walang interview o experience na kailangan pero malaki ang sahod.']
      ]
    },
    {
      id: 'parcel', label: 'Parcel / Delivery Scam', guide: 'parcel-delivery-scam',
      patterns: [
        [/(parcel|package|padala|delivery|shipment|waybill).{0,60}(on hold|hold|failed|cannot be delivered|hindi ma-?deliver|unable|pending|naka-?hold|address)/, 3, 'Sinasabing naka-hold o hindi ma-deliver ang parcel mo.'],
        [/(customs|shipping|delivery|redelivery|clearance|handling).{0,20}(fee|bayad|charge)/, 3, 'Pinapabayad ka ng "fee" para ma-release ang parcel.'],
        [/(phlpost|lbc|j&t|jnt|j ?& ?t|ninja ?van|flash express|2go|dhl|fedex|ups)\b/, 1, 'Nagpapanggap na courier — tingnan lang ang tracking sa official app nila.']
      ]
    },
    {
      id: 'prize', label: 'Fake Prize / Promo', guide: 'prize-promo-scam',
      patterns: [
        [/(congrat|congratulations|binabati|nanalo ka|you (have )?won|winner|napili ka|you are selected|lucky)/, 3, 'Sinasabing nanalo ka sa promo o raffle na hindi mo naman sinalihan.'],
        [/(claim|i-?claim|kunin).{0,30}(prize|premyo|reward|pera|cash|₱|php)/, 3, 'Pinapa-"claim" ang premyo gamit ang link o bayad.'],
        [/(processing|claiming|release|admin|tax).{0,15}(fee|bayad)/, 3, 'Kailangan mo raw magbayad muna bago makuha ang premyo — hindi ganito ang totoong promo.'],
        [/(dti|fda)[- ]?(permit|per\.|no\.)/, 1, 'May nakalagay na "DTI permit" — madaling pekehin ito.']
      ]
    },
    {
      id: 'loan', label: 'Loan App Scam', guide: 'loan-app-scam',
      patterns: [
        [/(loan|utang|pautang|cash ?loan|pera agad).{0,60}(approved|approve|aprub|instant|no collateral|walang collateral|low interest|mabilis)/, 3, 'Instant "approved" na loan na hindi mo inapply-an nang maayos.'],
        [/(processing|insurance|release|advance|membership).{0,15}(fee|bayad)/, 3, 'Pinapabayad ng fee bago i-release ang loan — advance-fee scam ito.'],
        [/(contacts?|kakilala|pamilya|family|employer|boss|ka-?trabaho).{0,60}(i-?text|text|ipapahiya|post|tawagan|message|ipagkakalat)/, 4, 'Nananakot na ipapahiya ka sa contacts mo — bawal ito at dapat i-report.'],
        [/(kulong|makukulong|kakasuhan|estafa|warrant|pulis)/, 2, 'Nananakot ng kulong o kaso para magbayad ka agad.']
      ]
    },
    {
      id: 'invest', label: 'Investment / Doubling Scam', guide: 'investment-scam',
      patterns: [
        [/(double|doble|x2|times two|triple|x3|paluwagan|pay ?in|payout)/, 2, 'Pinapangakong dodoble o tatriple ang pera mo.'],
        [/(guaranteed|sure|siguradong|walang talo|no risk|risk[- ]free).{0,30}(profit|kita|return|tubo|income)/, 4, 'Sigurado raw ang kita at walang talo — walang legit na investment na ganito.'],
        [/(\d{1,3}\s?%).{0,30}(daily|weekly|a day|kada araw|kada linggo|per day|per week|in \d+ days)/, 4, 'Napakalaking tubo sa maikling panahon — palatandaan ng ponzi o pyramid.'],
        [/(crypto|bitcoin|usdt|forex|trading bot|mining|nft)/, 2, 'Crypto o trading na may pangakong mabilis na kita.'],
        [/(recruit|invite|refer|downline|i-?invite).{0,40}(earn|kita|bonus|commission)/, 2, 'Kikita ka kapag nag-recruit — pyramid o networking scheme.']
      ]
    },
    {
      id: 'love', label: 'Love / Romance Scam', guide: 'love-scam',
      patterns: [
        [/(my love|my dear|darling|honey|sweetheart|mahal ko|babe).{0,120}(send|padala|pay|bayad|money|pera|fee|gcash|western union|remit)/, 4, 'Malambing na mensahe na nauuwi sa paghingi ng pera.'],
        [/(gift|package|box|regalo).{0,60}(customs|airport|fee|clear)/, 4, 'May "regalo" raw na naka-hold sa customs at kailangan mong bayaran — sikat na love scam.'],
        [/(soldier|military|un peacekeeper|engineer|oil rig|ship|seaman|doctor).{0,60}(abroad|overseas|syria|yemen|offshore)/, 2, 'Kwento ng foreigner na sundalo, engineer, o doktor sa malayong lugar.']
      ]
    },
    {
      id: 'hacked', label: 'Hacked Account / Panggagaya', guide: 'hacked-account-scam',
      patterns: [
        [/(pa-?load|pahiram|pautang muna|pa-?send|pa-?gcash|padalhan mo|send ko mamaya|ibabalik ko|babayaran ko agad)/, 3, 'Biglang humihiram ng pera o load — baka na-hack ang account ng kakilala mo.'],
        [/(is this you|ikaw ba (ito|to|'?to)|nakita kita sa video|ikaw yung nasa video|look at this video)/, 4, '"Ikaw ba \'to sa video?" — link ito para nakawin ang Facebook account mo.'],
        [/(bagong number|new number|nawala (ang )?phone|nasira (ang )?phone|nagpalit ako ng number)/, 3, 'Nagpapakilalang kakilala na may "bagong number" — tawagan muna sa lumang number.'],
        [/(emergency|urgent|ospital|hospital|naaksidente|aksidente|nahuli|presinto).{0,60}(pera|send|padala|gcash|kailangan)/, 3, 'Emergency daw at kailangan ng pera agad — i-verify muna sa ibang paraan.']
      ]
    },
    {
      id: 'seller', label: 'Online Selling Scam', guide: 'online-selling-scam',
      patterns: [
        [/(full payment|bayad muna|downpayment|reservation fee|pa-?reserve).{0,40}(before|bago|first|muna)/, 2, 'Pinapabayad muna nang buo bago ipadala ang item.'],
        [/(sobra|overpaid|overpayment|nasobrahan|naparami).{0,40}(bayad|send|ibalik|pakibalik|refund|transfer)/, 6, '"Nasobrahan ang bayad, pakibalik" — sikat na panloloko sa sellers.'],
        [/(screenshot|proof of payment|resibo|receipt).{0,40}(sent|na-?send|nagbayad|paid|bayad na)/, 2, 'Screenshot lang ng "bayad" ang pinapakita — i-check muna sa app mo kung pumasok talaga.'],
        [/(sale|clearance|lugi|steal deal|brand new).{0,40}(iphone|samsung|laptop|ps5|motor)/, 2, 'Sobrang mura ng mamahaling gamit — madalas bogus seller ito.']
      ]
    },
    {
      id: 'ayuda', label: 'Pekeng Ayuda / Government', guide: 'fake-ayuda-scam',
      patterns: [
        [/(ayuda|akap|4ps|tupad|sap|cash assistance|financial assistance|subsidy|educational assistance)/, 2, 'Bumabanggit ng ayuda o government assistance.'],
        [/(dswd|dole|sss|philhealth|pag-?ibig|gsis|bir|lto|dfa|comelec|cicc)/, 1, 'Nagpapanggap na government agency.'],
        [/(register|mag-?register|i-?fill up|apply|mag-?apply|claim).{0,40}(link|dito|here|bit\.ly|form)/, 2, 'Pinapa-register ka sa link para sa ayuda — hindi ganito ang official na proseso.']
      ]
    }
  ];

  // ---------- General red flags (not tied to one category) ----------
  var GENERAL = [
    [/(urgent|immediately|asap|ngayon din|agad-?agad|within \d+ (hours?|hrs?|minutes?|mins?)|sa loob ng \d+|today only|ngayong araw lang|last chance|huling pagkakataon)/, 2, 'Minamadali ka. Gusto ng scammer na hindi ka na makapag-isip.'],
    [/(click|i-?click|pindutin|tap) (the |ang )?(link|here|dito|below)/, 2, 'Pinapa-click ka sa link.'],
    [/(gift ?card|google play card|itunes|steam card|load card|usdt|bitcoin|western union|moneygram)/, 3, 'Pinapabayad gamit ang gift card, load, crypto, o remittance — mahirap itong mabawi.'],
    [/(huwag (mo )?(sabihin|ipaalam)|secret|sikreto|don'?t tell|wag mong sabihin|confidential)/, 3, 'Pinapalihim sa pamilya o kaibigan — malaking red flag.'],
    [/(send|ipadala|i-?send|padala).{0,30}(id|selfie|valid id|picture ng id|litrato ng id)/, 3, 'Humihingi ng ID o selfie — puwedeng gamitin sa identity theft at pagkuha ng SIM o loan.'],
    [/(dear (customer|client|user|valued)|valued customer|dear sir\/?madam)/, 1, 'Generic na pagbati ("Dear customer") — hindi ka kilala ng nagpadala.'],
    [/(free|libre).{0,20}(load|gcash|cash|iphone|pera|₱|php)/, 2, 'May "libreng" pera o gadget — walang libre na kailangan mo pang mag-click o magbayad.']
  ];

  // ---------- Links ----------
  var SHORTENERS = ['bit.ly','tinyurl.com','t.co','goo.gl','is.gd','cutt.ly','rb.gy','ow.ly','s.id','shorturl.at','tiny.cc','rebrand.ly','bit.do','t.ly','v.gd','shorturl.asia','surl.li','lnkd.in','buff.ly','tr.ee'];
  var RISKY_TLDS = ['xyz','top','icu','click','shop','online','site','vip','cc','buzz','live','ltd','work','loan','win','bid','monster','cyou','sbs','cfd','rest','quest','lol','fun','store','link','asia','info','biz','tk','ml','ga','cf','gq','pw','support','help','life','world','today','club'];
  // Brand keyword -> official domains (any subdomain of these is OK)
  var BRANDS = {
    gcash: ['gcash.com'], maya: ['maya.ph','paymaya.com'], paymaya: ['maya.ph','paymaya.com'],
    bdo: ['bdo.com.ph'], bpi: ['bpi.com.ph'], landbank: ['landbank.com'], metrobank: ['metrobank.com.ph'],
    unionbank: ['unionbankph.com'], rcbc: ['rcbc.com'], pnb: ['pnb.com.ph'], securitybank: ['securitybank.com'],
    gotyme: ['gotyme.com.ph'], seabank: ['seabank.ph'], chinabank: ['chinabank.ph'], eastwest: ['eastwestbanker.com'],
    shopee: ['shopee.ph','shopee.com'], lazada: ['lazada.com.ph','lazada.com'], tiktok: ['tiktok.com'],
    lbc: ['lbcexpress.com'], jnt: ['jtexpress.ph'], jtexpress: ['jtexpress.ph'], phlpost: ['phlpost.gov.ph'],
    ninjavan: ['ninjavan.co'], flashexpress: ['flashexpress.ph'],
    meralco: ['meralco.com.ph'], globe: ['globe.com.ph'], smart: ['smart.com.ph'], dito: ['dito.ph'], pldt: ['pldthome.com','pldt.com'],
    sss: ['sss.gov.ph'], philhealth: ['philhealth.gov.ph'], pagibig: ['pagibigfund.gov.ph'], gsis: ['gsis.gov.ph'],
    dswd: ['dswd.gov.ph'], dole: ['dole.gov.ph'], bir: ['bir.gov.ph'], lto: ['lto.gov.ph'], dfa: ['dfa.gov.ph'],
    facebook: ['facebook.com','fb.com','fb.me','meta.com'], messenger: ['messenger.com','facebook.com'],
    google: ['google.com','google.com.ph','goo.gl','g.co'], apple: ['apple.com','icloud.com'], netflix: ['netflix.com'],
    paypal: ['paypal.com'], grab: ['grab.com'], foodpanda: ['foodpanda.ph']
  };

  function normalize(s) {
    return (s || '')
      .toLowerCase()
      .normalize('NFKD').replace(/[̀-ͯ]/g, '')
      .replace(/[‘’]/g, "'")
      .replace(/[“”]/g, '"')
      .replace(/\s+/g, ' ');
  }

  // Finds http(s) links and bare domains like "gcash-verify.xyz/login"
  function extractLinks(text) {
    var found = [];
    var re = /\b((?:https?:\/\/|www\.)[^\s<>"')]+|(?:[a-z0-9-]+\.)+[a-z]{2,24}(?:\/[^\s<>"')]*)?)/gi;
    var m;
    while ((m = re.exec(text)) !== null) {
      var raw = m[1].replace(/[.,;:!?]+$/, '');
      var url = raw;
      if (!/^https?:\/\//i.test(url)) url = 'http://' + url;
      var host = '';
      try { host = new URL(url).hostname.toLowerCase(); } catch (e) { continue; }
      if (!host || host.indexOf('.') < 0) continue;
      var tld = host.split('.').pop();
      // skip things that look like file names or amounts, e.g. "file.jpg", "2.50"
      if (/^\d+$/.test(tld)) {
        if (!/^\d{1,3}(\.\d{1,3}){3}$/.test(host)) continue;
      } else if (['jpg','jpeg','png','gif','pdf','doc','docx','mp4','txt'].indexOf(tld) >= 0) continue;
      found.push({ raw: raw, host: host, https: /^https:\/\//i.test(raw) });
    }
    // de-duplicate by host
    var seen = {}, out = [];
    found.forEach(function (l) { if (!seen[l.host]) { seen[l.host] = 1; out.push(l); } });
    return out;
  }

  function isUnder(host, domain) {
    return host === domain || host.slice(-(domain.length + 1)) === '.' + domain;
  }

  function checkLink(l) {
    var host = l.host.replace(/^www\./, '');
    var flags = []; // [points, reason]
    var official = false;

    // Official brand domain?
    Object.keys(BRANDS).forEach(function (b) {
      BRANDS[b].forEach(function (d) { if (isUnder(host, d)) official = true; });
    });
    var gov = /\.gov\.ph$/.test(host);

    if (SHORTENERS.indexOf(host) >= 0) flags.push([3, 'Naka-shorten ang link (' + host + ') kaya hindi mo makita kung saan talaga ito pupunta.']);
    if (/^\d{1,3}(\.\d{1,3}){3}$/.test(host)) flags.push([4, 'Numero (IP address) ang link sa halip na pangalan ng website.']);
    if (host.indexOf('xn--') >= 0) flags.push([4, 'May kakaibang letra ang link (' + host + ') na puwedeng gumaya sa totoong website.']);

    if (!official && !gov) {
      var plain = host.replace(/[-.]/g, '');
      Object.keys(BRANDS).forEach(function (b) {
        if (b.length >= 3 && plain.indexOf(b) >= 0 && !(b === 'smart' && /smartphone/.test(plain))) {
          flags.push([5, 'Ginagaya ang "' + b.toUpperCase() + '" pero HINDI ito ang official website nila (' + host + '). Official: ' + BRANDS[b][0] + '.']);
        }
      });
      if (/(gov|dswd|sss|philhealth|pagibig|dole|ayuda)/.test(plain)) {
        flags.push([4, 'Mukhang government website pero hindi nagtatapos sa ".gov.ph" (' + host + ').']);
      }
      var tld = host.split('.').pop();
      if (RISKY_TLDS.indexOf(tld) >= 0) flags.push([2, 'Ang ".' + tld + '" ay madalas gamitin ng scam websites dahil mura at madaling kunin.']);
      if ((host.match(/-/g) || []).length >= 2) flags.push([1, 'Maraming gitling (-) ang pangalan ng website — karaniwan sa pekeng site.']);
      if (/(login|verify|secure|update|account|claim|reward|promo|bonus|confirm|unlock|support|help|auth|wallet)/.test(host)) {
        flags.push([2, 'May salitang tulad ng "verify", "login", o "claim" sa mismong pangalan ng website.']);
      }
      if (host.split('.').length >= 5) flags.push([1, 'Sobrang haba ng address ng website.']);
    }
    if (l.raw.indexOf('@') > 0 && /https?:\/\/[^\/]*@/.test(l.raw)) flags.push([4, 'May "@" sa link — paraan ito para itago ang totoong website.']);

    return { host: host, official: official, gov: gov, flags: flags };
  }

  // Philippine mobile numbers in the message (we can't verify them, but we point it out)
  function extractNumbers(text) {
    var m = text.match(/(\+?63|0)\s?9\d{2}[\s-]?\d{3}[\s-]?\d{4}/g) || [];
    return m.filter(function (v, i, a) { return a.indexOf(v) === i; });
  }

  function analyze(input) {
    var text = normalize(input);
    var reasons = [];   // {points, text}
    var catScores = {};
    var score = 0;

    CATEGORIES.forEach(function (c) {
      var s = 0;
      c.patterns.forEach(function (p) {
        if (p[0].test(text)) { s += p[1]; reasons.push({ points: p[1], text: p[2], cat: c.id }); }
      });
      if (s) catScores[c.id] = s;
      score += s;
    });

    GENERAL.forEach(function (p) {
      if (p[0].test(text)) { score += p[1]; reasons.push({ points: p[1], text: p[2] }); }
    });

    // A genuine OTP notice ("Your OTP is 123456. Never share it") is not a scam by itself.
    var otpNotice = /\b\d{4,8}\b/.test(text) &&
      /(never share|do not share|don'?t share|huwag (itong )?ibigay|huwag ibahagi|wag ibigay)/.test(text) &&
      !/(send|ipadala|i-?send|reply|i-?reply|sabihin|ibigay mo|pakibigay|i-?forward|forward)\b.{0,30}(code|otp|pin)/.test(text);
    if (otpNotice) {
      reasons = reasons.filter(function (r) {
        if (r.cat === 'otp' && /OTP\/MPIN/.test(r.text)) { score -= r.points; catScores.otp -= r.points; if (catScores.otp <= 0) delete catScores.otp; return false; }
        return true;
      });
    }

    var links = extractLinks(input || '').map(checkLink);
    var anyOfficial = false, anyBad = false;
    links.forEach(function (l) {
      if (l.official || l.gov) anyOfficial = true;
      l.flags.forEach(function (f) { score += f[0]; anyBad = true; reasons.push({ points: f[0], text: f[1], link: true }); });
    });

    // A link plus scam words is worse than either alone
    if (links.length && score >= 3 && !anyBad && !anyOfficial) {
      score += 2;
      reasons.push({ points: 2, text: 'May link kasama ng mga kahina-hinalang salita. Huwag itong i-click — buksan na lang mismo ang official app.' });
    }

    // De-duplicate reasons by text, sort strongest first
    var seen = {};
    reasons = reasons.filter(function (r) { if (seen[r.text]) return false; seen[r.text] = 1; return true; })
                     .sort(function (a, b) { return b.points - a.points; });

    var top = null, topScore = 0;
    Object.keys(catScores).forEach(function (k) { if (catScores[k] > topScore) { topScore = catScores[k]; top = k; } });
    var category = top ? CATEGORIES.filter(function (c) { return c.id === top; })[0] : null;

    var level = score >= 6 ? 'red' : score >= 3 ? 'yellow' : 'green';

    return {
      level: level,
      score: score,
      reasons: reasons,
      category: category ? { id: category.id, label: category.label, guide: category.guide } : null,
      links: links,
      numbers: extractNumbers(input || ''),
      otpNotice: otpNotice,
      empty: !text.trim()
    };
  }

  var api = { analyze: analyze, categories: CATEGORIES, extractLinks: extractLinks, checkLink: checkLink };
  if (typeof module !== 'undefined' && module.exports) module.exports = api;
  else root.BantayRules = api;
})(this);
