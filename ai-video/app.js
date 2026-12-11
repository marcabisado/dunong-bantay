/* AI ba 'to? — AI Video Checker (Dunong Bantay)
   Gumagana nang buo sa browser. Walang server, walang account. */
(function () {
  'use strict';

  var EN = (document.documentElement.lang || '').toLowerCase().indexOf('en') === 0;
  var T = function (fil, en) { return EN ? en : fil; };
  // Automatic AI check (Cloudflare Worker: worker/ai-check.js). Empty = off.
  var AI_API = 'https://ai-check.dunong.org/check';
  var AI_IMG_API = 'https://ai-check.dunong.org/check-image';
  var SHARE_BASE = EN ? 'https://bantay.dunong.org/ai-video/en/' : 'https://bantay.dunong.org/ai-video/';
  var GUIDE_SCAM = EN ? 'guides/ai-video-scams-and-hoaxes-philippines/' : 'gabay/ai-video-scam-at-hoax-sa-pilipinas/';
  var $ = function (id) { return document.getElementById(id); };
  var enc = encodeURIComponent;

  /* ---------- Ratings (Snopes-style) ---------- */
  var RATINGS = {
    ai:       { label: 'GAWA NG AI',        icon: '🤖', color: '#c62828' },
    likelyai: { label: 'MALAMANG AI',       icon: '⚠️', color: '#e8590c' },
    ctx:      { label: 'MALING KONTEKSTO',  icon: '🕰️', color: '#7b2cbf' },
    mixed:    { label: 'MAY HALONG DUDA',   icon: '🔍', color: '#c99a06' },
    unk:      { label: 'HINDI PA MATIYAK',  icon: '❔', color: '#6c757d' },
    real:     { label: 'MALAMANG TOTOO',    icon: '✅', color: '#2b8a3e' }
  };
  var ORDER = ['ai', 'likelyai', 'mixed', 'unk', 'real'];

  var SUMMARY = {
    ai: 'May malinaw na palatandaan na gawa o binago ng AI ang video na ito. Huwag itong i-share bilang totoong pangyayari.',
    likelyai: 'Maraming senyales ng AI ang video at walang matibay na patunay na totoo ito. Ituring muna itong AI hangga\'t walang mapagkakatiwalaang source.',
    ctx: 'Mukhang totoong video ito, pero mali ang kuwento, lugar o petsa na kasama nito. Ang lumang video na sinasabing bago ay isa sa pinakakaraniwang hoax.',
    mixed: 'May senyales ng AI pero may ebidensya ring may totoong pangyayari. Posibleng totoong footage na in-edit, o AI video tungkol sa totoong balita. Huwag munang i-share.',
    mixedLabel: 'May AI label, watermark o fact-check, pero may news report din tungkol sa pangyayari. Malamang AI na bersyon ito ng totoong balita, o totoong footage na binago ng AI.',
    unk: 'Kulang pa ang ebidensya para masabing AI o totoo. Sagutin pa ang ibang tanong o hanapin ang pangyayari sa news.',
    real: 'Walang malinaw na senyales ng AI at may mapagkakatiwalaang source na nagpapatunay sa pangyayari. Tingnan pa rin kung tama ang caption bago i-share.'
  };

  var TODO = {
    ai: ['Huwag i-share. Kung ishe-share mo, lagyan ng malinaw na paalala na AI ito.',
         'Kung may pinapa-click na link, pinapabili o pinapa-invest ang video, scam ito. I-report ang post.',
         'Sabihan nang mahinahon ang nag-share sa inyong GC na AI ang video.'],
    likelyai: ['Huwag munang i-share.',
         'Hanapin ang pangyayari sa Google News o sa fact-checkers.',
         'Kung kilalang tao ang “nag-eendorse,” tingnan ang opisyal nilang page kung totoo ito.'],
    ctx: ['Huwag i-share gamit ang maling caption.',
         'Kung may nag-share sa GC, sabihin kung kailan at saan talaga ito nangyari.'],
    mixed: ['Huwag munang i-share.',
         'Basahin ang mismong news report imbes na ang viral video.',
         'Kapag tungkol sa pera, kalusugan o emergency, sundin lang ang opisyal na abiso.'],
    unk: ['Sagutin ang 4 na mabilis na tanong sa ibaba.',
         'Gamitin ang Google Lens at Google News sa Hakbang 2.',
         'Kapag hindi sigurado, huwag munang i-share.'],
    real: ['Puwede itong i-share, pero isama ang source (news report o opisyal na page).',
         'Siguraduhing tama ang petsa at lugar sa caption.']
  };

  /* ---------- Checklist ---------- */
  var GROUPS = [{ id: 'q', title: '' }];
  var QS = [
    { id: 'label', g: 'q', kind: 'ai',
      t: 'May AI label ba sa video, sa ilalim nito, o sa description?',
      s: 'Hal. “Made with AI” o “Altered or synthetic content” (YouTube), “AI-generated” o “Creator labeled as AI-generated” (TikTok), “AI info” (Facebook; puwede ring nasa ⋯ menu ng post).',
      y: { ai: 10, decisive: 'ai' }, yWhy: 'May AI label mula sa platform o sa gumawa.' },
    { id: 'mark', g: 'q', kind: 'ai',
      t: 'May watermark ba ng AI app, o sulok na tila binura?',
      s: 'Hal. logo o salitang “Sora”, “Veo”, “Kling”, “Meta AI”, sparkle icon ng Gemini, o malabong patch sa gilid ng video.',
      y: { ai: 8, decisive: 'ai' }, u: { ai: 0.5 }, yWhy: 'May watermark ng AI app, o tila binura ang watermark.' },
    { id: 'signs', g: 'q', kind: 'ai',
      t: 'May kakaibang detalye ba sa video?',
      s: 'Hal. sobra o kulang na daliri, sulat sa background na hindi mabasa, mukha o bagay na biglang nagbabago o nawawala, o bibig na hindi tugma sa salita.',
      y: { ai: 4 }, u: { ai: 1 }, n: { real: 1 },
      yWhy: 'May kakaibang detalye sa video (daliri, sulat, galaw o bibig).', nWhy: 'Walang napansing kakaibang detalye sa video.' },
    { id: 'news', g: 'q', kind: 'real',
      t: 'May news outlet ba na nag-report ng parehong pangyayari?',
      s: 'Pindutin ang “Hanapin sa Google News” sa itaas. Kapag malaking pangyayari pero walang kahit isang news report, magduda.',
      y: { real: 4 }, n: { ai: 1.5 },
      yWhy: 'May news report tungkol sa parehong pangyayari.', nWhy: 'Walang news report tungkol sa pangyayari.' }
  ];


  /* ---------- English ---------- */
  if (EN) {
    var RL = { ai: 'AI-GENERATED', likelyai: 'LIKELY AI', ctx: 'MISCAPTIONED', mixed: 'MIXED SIGNALS', unk: 'UNPROVEN', real: 'LIKELY REAL' };
    Object.keys(RL).forEach(function (k) { RATINGS[k].label = RL[k]; });
    SUMMARY = {
      ai: 'There is a clear sign that this video was made or altered with AI. Do not share it as a real event.',
      likelyai: 'The video shows several signs of AI and there is no solid proof that it is real. Treat it as AI until a trustworthy source says otherwise.',
      ctx: 'The footage looks real, but the story, place or date attached to it is wrong. Old videos passed off as new are one of the most common hoaxes.',
      mixed: 'There are signs of AI, but also evidence that a real event happened. It may be real footage that was edited, or an AI video about real news. Hold off on sharing.',
      mixedLabel: 'There is an AI label, watermark or fact-check, but news outlets also reported the event. This is likely an AI version of a real story, or real footage altered with AI.',
      unk: 'There is not enough evidence yet to call it AI or real. Answer more questions or look for the event in the news.',
      real: 'There are no clear signs of AI and a trustworthy source confirms the event. Still check that the caption is accurate before sharing.'
    };
    TODO = {
      ai: ['Do not share it. If you do, clearly say it is AI.',
           'If the video asks you to click a link, buy something or invest, it is a scam. Report the post.',
           'Gently let whoever shared it in your group chat know that it is AI.'],
      likelyai: ['Hold off on sharing.',
           'Search for the event on Google News or fact-checking sites.',
           'If a well-known person is “endorsing” something, check their official page.'],
      ctx: ['Do not share it with the wrong caption.',
           'If someone shared it in your group chat, tell them when and where it really happened.'],
      mixed: ['Hold off on sharing.',
           'Read the actual news report instead of the viral video.',
           'For anything about money, health or emergencies, follow official advisories only.'],
      unk: ['Answer the 4 quick questions below.',
           'Use Google Lens and Google News in Step 2.',
           'When in doubt, do not share.'],
      real: ['You can share it, but include the source (a news report or official page).',
           'Make sure the date and place in the caption are right.']
    };
    GROUPS = [{ id: 'q', title: '' }];
    var QEN = {
      label: ['Is there an AI label on the video, below it, or in the description?',
        'E.g. “Made with AI” or “Altered or synthetic content” (YouTube), “AI-generated” or “Creator labeled as AI-generated” (TikTok), “AI info” (Facebook; it may also be in the post’s ⋯ menu).',
        'The platform or the creator labeled it as AI.'],
      mark: ['Is there an AI app watermark, or a corner that looks erased?',
        'E.g. a logo or the words “Sora”, “Veo”, “Kling”, “Meta AI”, Gemini’s sparkle icon, or a blurry patch along the edge of the video.',
        'There is an AI app watermark, or the watermark seems to have been erased.'],
      signs: ['Does anything in the video look off?',
        'E.g. extra or missing fingers, background text that can’t be read, faces or objects that suddenly change or vanish, or lips that don’t match the words.',
        'Something in the video looks off (fingers, text, movement or lips).', 'Nothing in the video looked off.'],
      news: ['Has a news outlet reported the same event?',
        'Tap “Search Google News” above. If it is a big event but there is not a single news report, be suspicious.',
        'News outlets reported the same event.', 'No news reports about the event.']
    };
    QS.forEach(function (q) {
      var e = QEN[q.id]; if (!e) return;
      q.t = e[0]; q.s = e[1]; q.yWhy = e[2]; if (e[3]) q.nWhy = e[3];
    });
  }

  /* ---------- Caption / title scanning ---------- */
  var STRONG = [
    /\bai[\s-]?generated\b/i, /\bgenerated (?:by|with|using) ai\b/i, /\bmade (?:with|by|using) ai\b/i,
    /\b(?:gawa|ginawa)\s+(?:ng|sa|gamit(?:\s+ang)?)\s+ai\b/i,
    /#ai(?:video|art|generated|animation|films?|content|short)?\b/i,
    /\bai[\s-](?:video|art|animation|short film|generated|edit|movie)\b/i,
    /\bsora\b/i, /\bveo\s?\d?\b/i, /\bkling(?:\s?ai)?\b/i, /\bhailuo\b/i, /\bmidjourney\b/i,
    /\bheygen\b/i, /\bsynthesia\b/i, /\bhedra\b/i, /\brunway\s?(?:ml|gen[-\s]?\d)\b/i,
    /\bdream machine\b/i, /\bpika\s?(?:labs|art|ai)\b/i, /\bdeepfake\b/i, /\bgrok imagine\b/i,
    /\bseedance\b/i, /\bmeta ai\b/i, /\btext[\s-]to[\s-]video\b/i, /\bsynthetic\b/i
  ];
  var WEAK_AI = /(?:^|[^A-Za-z])(?:AI|A\.I\.)(?:[^A-Za-z]|$)/;
  var REALCLAIM = [/\bnot\s+ai\b/i, /\bhindi\s+(?:ito\s+)?ai\b/i, /\b100\s?%\s*(?:real|totoo)\b/i, /\breal footage\b/i, /\bcaught on (?:camera|cam|cctv)\b/i, /\bnahuli(?:ng)?\s+sa\s+(?:camera|cctv)\b/i];
  var CLICKBAIT = [/\bbreaking\b/i, /\bnakakagulat\b/i, /\bshocking\b/i, /\bpanoorin\s+(?:bago|habang)\b/i, /\bbago\s+(?:burahin|i-?delete|tanggalin)\b/i, /\bhimala\b/i, /\bmiracle\b/i, /\bunbelievable\b/i, /\bkapani-?paniwala\b/i, /\bi-?share\s+(?:mo|nyo|niyo|na)\b/i, /\bshare\s+(?:this|now|mo)\b/i, /\bwatch\s+(?:before|till|until)\b/i, /\byou\s+won'?t\s+believe\b/i];
  var SCAM = [/\blibre(?:ng)?\s+pera\b/i, /\bayuda\b/i, /\binvest(?:ment|ing)?\b/i, /\bmag-?invest\b/i, /\bkumita(?:ng)?\b/i, /\bkita\s+(?:agad|araw-araw)\b/i, /\bgcash\b/i, /\bcrypto\b/i, /\bbitcoin\b/i, /\bforex\b/i, /\blunas\b/i, /\bgamot\s+sa\b/i, /\bguaranteed\b/i, /\bclick\s+(?:the\s+)?link\b/i, /\bi-?click\s+ang\s+link\b/i, /\bgiveaway\b/i, /\bpamigay\b/i, /\bfree\s+money\b/i, /\bcure[sd]?\b/i, /\bclaim\s+(?:your|now)\b/i];
  var NEWS_ORGS = /\b(gma|abs-?cbn|inquirer|rappler|philstar|philippine star|manila bulletin|news5|tv5|one news|ptv|pna|philippine news agency|bombo radyo|dzrh|dzbb|super radyo|brigada|reuters|associated press|afp|bbc|cnn|al jazeera|vera files)\b/i;

  function firstMatch(list, s) {
    for (var i = 0; i < list.length; i++) { var m = s.match(list[i]); if (m) return m[0]; }
    return null;
  }

  function scanText(title, caption, author) {
    var text = [title || '', caption || ''].join(' \n ');
    var out = { ai: 0, flags: [], scam: false, strong: false };
    var strong = firstMatch(STRONG, text);
    var rc = firstMatch(REALCLAIM, text);
    if (strong) {
      out.ai += 5; out.strong = true;
      out.flags.push({ c: 'f-ai', t: T('Binanggit sa title o caption ang “' + strong.trim() + '”. Madalas, ito ang paraan ng gumawa para aminin na AI ang video.', 'The title or caption mentions “' + strong.trim() + '”. This is often how creators admit a video is AI.') });
    } else if (!rc && WEAK_AI.test(text)) {
      out.ai += 1;
      out.flags.push({ c: 'f-warn', t: T('May “AI” sa title o caption. Puwedeng inaamin na AI ito, o tungkol lang sa AI ang video. Basahin nang buo.', 'The title or caption mentions “AI.” It may be admitting the video is AI, or the video may just be about AI. Read it in full.') });
    }
    if (author && /(?:^|[^a-z])(?:ai|a\.i\.)(?:[^a-z]|$)/i.test(author)) {
      out.ai += 2;
      out.flags.push({ c: 'f-warn', t: T('May “AI” sa pangalan ng channel o page (“' + author + '”).', 'The channel or page name contains “AI” (“' + author + '”).') });
    }
    if (rc) out.ai += 1;
    if (rc) out.flags.push({ c: 'f-warn', t: T('Idinidiin ng caption na totoo ito (“' + rc.trim() + '”). Hindi ito patunay. Karaniwan itong ginagamit sa viral hoaxes.', 'The caption insists it is real (“' + rc.trim() + '”). That is not proof; viral hoaxes often say this.') });
    var cb = firstMatch(CLICKBAIT, text);
    if (cb) out.flags.push({ c: 'f-warn', t: T('Clickbait na salita sa caption (“' + cb.trim() + '”). Hindi ito patunay na AI, pero dahilan para mag-ingat.', 'Clickbait wording in the caption (“' + cb.trim() + '”). Not proof of AI, but a reason to be careful.') });
    var sc = firstMatch(SCAM, text);
    if (sc) {
      out.scam = true; out.ai += 1;
      out.flags.push({ c: 'f-ai', t: T('May kinalaman sa pera, produkto o ayuda ang caption (“' + sc.trim() + '”). Ang deepfake ng kilalang tao na nag-eendorse ay karaniwang scam.', 'The caption is about money, a product or aid (“' + sc.trim() + '”). Deepfakes of famous people endorsing things are a common scam.') + ' <a href="' + GUIDE_SCAM + '">' + T('Basahin ang gabay', 'Read the guide') + '</a>.' });
    }
    if (author && NEWS_ORGS.test(author)) {
      out.flags.push({ c: 'f-ok', t: T('Mukhang news outlet ang nag-post (“' + author + '”). Tingnan kung opisyal na account ito at hindi pekeng page na kapangalan.', 'It looks like a news outlet posted this (“' + author + '”). Check that it is the official account and not a fake look-alike page.') });
    }
    if (!out.flags.length && (title || caption)) {
      out.flags.push({ c: 'f-ok', t: T('Walang nakitang AI na salita o clickbait sa title o caption. Hindi pa ito patunay na totoo ang video. Sagutin ang 4 na tanong sa ibaba para mas sigurado.', 'No AI words or clickbait found in the title or caption. That does not prove the video is real. Answer the 4 questions below to be more certain.') });
    }
    return out;
  }

  /* ---------- URL parsing ---------- */
  function parseVideoUrl(raw) {
    raw = (raw || '').trim();
    if (!raw) return null;
    if (!/^https?:\/\//i.test(raw)) raw = 'https://' + raw;
    var u;
    try { u = new URL(raw); } catch (e) { return null; }
    var host = u.hostname.toLowerCase().replace(/^(www|m|mobile|web|music)\./, '');
    var parts = u.pathname.split('/').filter(Boolean);
    var idOk = function (id) { return /^[\w-]{11}$/.test(id || ''); };

    if (host === 'youtu.be') {
      if (idOk(parts[0])) return { platform: 'youtube', id: parts[0], url: 'https://www.youtube.com/watch?v=' + parts[0], short: false };
      return null;
    }
    if (/(^|\.)youtube(-nocookie)?\.com$/.test(host)) {
      var v = u.searchParams.get('v');
      if (idOk(v)) return { platform: 'youtube', id: v, url: 'https://www.youtube.com/watch?v=' + v, short: false };
      if (['shorts', 'live', 'embed', 'v'].indexOf(parts[0]) > -1 && idOk(parts[1])) {
        var isShort = parts[0] === 'shorts';
        return { platform: 'youtube', id: parts[1], url: isShort ? 'https://www.youtube.com/shorts/' + parts[1] : 'https://www.youtube.com/watch?v=' + parts[1], short: isShort };
      }
      return null;
    }
    if (/(^|\.)tiktok\.com$/.test(host)) {
      var m = u.pathname.match(/\/(?:video|v)\/(\d{8,})/);
      var clean = u.origin + u.pathname;
      if (m) return { platform: 'tiktok', id: m[1], url: clean, short: true };
      if (/^(vt|vm)\./.test(u.hostname) || parts[0] === 't') return { platform: 'tiktok', id: null, url: clean, short: true };
      if (/\/photo\//.test(u.pathname)) return { platform: 'tiktok', id: null, url: clean, short: true, photo: true };
      return null;
    }
    if (/(^|\.)(facebook|fb)\.com$/.test(host) || host === 'fb.watch') {
      var fid = u.searchParams.get('v');
      var mm = u.pathname.match(/\/(?:videos|reel|reels)\/(?:[^/]+\/)?(\d{6,})/);
      if (!fid && mm) fid = mm[1];
      var isReel = /\/reels?\//.test(u.pathname) || /\/share\/r\//.test(u.pathname);
      var fburl = fid && !mm ? 'https://www.facebook.com/watch/?v=' + fid : (host === 'fb.watch' ? raw : u.origin.replace('://m.', '://www.') + u.pathname + (u.search && fid && !mm ? u.search : ''));
      if (fid || host === 'fb.watch' || /\/share\/(v|r)\//.test(u.pathname) || /\/watch/.test(u.pathname) || mm) {
        return { platform: 'facebook', id: fid || null, url: fburl, short: isReel };
      }
      return null;
    }
    return null;
  }

  /* ---------- Metadata (oEmbed) ---------- */
  function fetchJSON(url, ms) {
    var ctrl = window.AbortController ? new AbortController() : null;
    var timer = setTimeout(function () { if (ctrl) ctrl.abort(); }, ms || 7000);
    return fetch(url, ctrl ? { signal: ctrl.signal } : {}).then(function (r) {
      clearTimeout(timer);
      if (!r.ok) throw new Error('HTTP ' + r.status);
      return r.json();
    }).then(function (j) { if (!j || j.error) throw new Error(j && j.error || 'walang laman'); return j; });
  }

  function getMeta(info) {
    var tries = [];
    var noembed = 'https://noembed.com/embed?url=' + enc(info.url);
    if (info.platform === 'youtube') tries = [noembed, 'https://www.youtube.com/oembed?format=json&url=' + enc(info.url)];
    else if (info.platform === 'tiktok') tries = ['https://www.tiktok.com/oembed?url=' + enc(info.url), noembed];
    else return Promise.resolve(null);
    var i = 0;
    function next() {
      if (i >= tries.length) return Promise.resolve(null);
      return fetchJSON(tries[i++]).catch(next);
    }
    return next();
  }

  /* ---------- State ---------- */
  var state = { info: null, title: '', author: '', authorUrl: '', thumb: '', scan: null, answers: {}, shown: false };

  /* ---------- Rendering: metadata ---------- */
  var PLATFORM_NAME = { youtube: 'YouTube', tiktok: 'TikTok', facebook: 'Facebook' };

  function esc(s) { return String(s == null ? '' : s).replace(/[&<>"']/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]; }); }

  function renderPlayer() {
    var info = state.info, box = $('playerBox'), src = '';
    if (info.platform === 'youtube') src = 'https://www.youtube-nocookie.com/embed/' + info.id;
    else if (info.platform === 'tiktok' && info.id) src = 'https://www.tiktok.com/embed/v2/' + info.id;
    else if (info.platform === 'facebook') src = 'https://www.facebook.com/plugins/video.php?href=' + enc(info.url) + '&show_text=false&t=0';
    if (src) {
      box.innerHTML = '<div class="player' + (info.short ? '' : ' wide') + '"><iframe src="' + esc(src) + '" title="Video player" loading="lazy" allow="encrypted-media; picture-in-picture; fullscreen" allowfullscreen referrerpolicy="strict-origin-when-cross-origin"></iframe></div>' +
        '<p class="hint">' + T('Hindi lumalabas? ', 'Not loading? ') + '<a href="' + esc(info.url) + T('" target="_blank" rel="noopener">Buksan sa ', '" target="_blank" rel="noopener">Open in ') + PLATFORM_NAME[info.platform] + ' ›</a></p>';
    } else if (state.thumb) {
      box.innerHTML = '<img class="thumb" src="' + esc(state.thumb) + '" alt="' + T('Thumbnail ng video', 'Video thumbnail') + '"><p class="hint"><a href="' + esc(info.url) + '" target="_blank" rel="noopener">' + T('Panoorin sa ', 'Watch on ') + PLATFORM_NAME[info.platform] + ' ›</a></p>';
    } else {
      box.innerHTML = '<p class="hint"><a class="btn ghost" href="' + esc(info.url) + '" target="_blank" rel="noopener">' + T('Panoorin sa ', 'Watch on ') + PLATFORM_NAME[info.platform] + ' ›</a></p>';
    }
  }

  function searchQuery() {
    var t = (state.title || $('caption').value || '').replace(/#[\w-]+/g, ' ').replace(/https?:\/\/\S+/g, ' ').replace(/[^\p{L}\p{N}\s'-]/gu, ' ').replace(/\s+/g, ' ').trim();
    return t.split(' ').slice(0, 12).join(' ');
  }

  function renderTools() {
    var q = searchQuery(), html = '';
    if (state.thumb) html += '<a class="btn ghost" target="_blank" rel="noopener" href="https://lens.google.com/uploadbyurl?url=' + enc(state.thumb) + '">🔎 Google Lens (reverse search)</a>';
    if (q) {
      html += '<a class="btn ghost" target="_blank" rel="noopener" href="https://news.google.com/search?q=' + enc(q) + '' + T('&hl=fil&gl=PH&ceid=PH:fil">📰 Hanapin sa Google News</a>', '&hl=en-PH&gl=PH&ceid=PH:en">📰 Search Google News</a>');
      html += '<a class="btn ghost" target="_blank" rel="noopener" href="https://toolbox.google.com/factcheck/explorer/search/' + enc(q) + ';hl=' + T('fil', 'en') + '">✔️ Fact Check Explorer</a>';
    }
    if (state.authorUrl) html += '<a class="btn ghost" target="_blank" rel="noopener" href="' + esc(state.authorUrl) + '">' + T('👤 Silipin ang nag-post', '👤 View the poster') + '</a>';
    html += '<a class="btn ghost" target="_blank" rel="noopener" href="' + esc(state.info.url) + '">' + T('▶️ Buksan ang video', '▶️ Open the video') + '</a>';
    if (!state.thumb && !q) html += T('<span class="hint">I-paste ang caption para lumabas ang Google News at Fact Check na search.</span>', '<span class="hint">Paste the caption to enable the Google News and Fact Check searches.</span>');
    $('tools').innerHTML = html;
  }

  function renderFlags(extra) {
    state.scan = scanText(state.title, $('caption').value, state.author);
    var df = detFlag();
    var noScore = !!(state.det && !state.det.loading && !(state.det.ai && typeof state.det.ai.score === 'number'));
    $('shotBox').classList.toggle('hidden', !noScore || !AI_IMG_API);
    var all = [].concat(df || [], extra || [], state.scan.flags);
    $('flags').innerHTML = all.map(function (f) { return '<li class="' + f.c + '">' + f.t + '</li>'; }).join('');
    renderTools();
    if (state.shown) renderResult();
  }

  var metaExtra = [];

  function start(raw, presetAnswers) {
    $('urlErr').classList.add('hidden');
    var info = parseVideoUrl(raw);
    if (!info) {
      $('urlErr').textContent = T('Hindi namin makilala ang link na ito. Siguraduhing link ito ng video mula YouTube, TikTok o Facebook. Tip: pindutin ang “Share” sa app, tapos “Copy link.”', 'We could not recognize this link. Make sure it is a video link from YouTube, TikTok or Facebook. Tip: tap “Share” in the app, then “Copy link.”');
      $('urlErr').classList.remove('hidden');
      return;
    }
    state = { info: info, title: '', author: '', authorUrl: '', thumb: '', scan: null, answers: presetAnswers || {}, shown: true };
    $('caption').value = '';
    $('mPlatform').textContent = PLATFORM_NAME[info.platform] + (info.short ? (info.platform === 'youtube' ? ' Shorts' : '') : '');
    $('mTitle').textContent = T('Kinukuha...', 'Loading...');
    $('mAuthor').textContent = '—';
    if (info.platform === 'youtube') state.thumb = 'https://i.ytimg.com/vi/' + info.id + '/hqdefault.jpg';
    $('metaCard').classList.remove('hidden');
    $('qCard').classList.remove('hidden');
    renderQuestions();
    renderPlayer();
    metaExtra = [];
    if (info.photo) metaExtra.push({ c: 'f-warn', t: T('Photo post ito sa TikTok, hindi video. Magagamit pa rin ang checklist para sa mga litrato.', 'This is a TikTok photo post, not a video. The checklist still works for photos.') });
    renderFlags(metaExtra);
    $('metaCard').scrollIntoView({ behavior: 'smooth', block: 'start' });

    getMeta(info).then(function (m) {
      if (state.info !== info) return;
      if (m) {
        applyMeta(info, m);
      } else if (!state.title) {
        $('mTitle').textContent = T('Hindi makuha. I-paste na lang ang caption sa ibaba.', 'Not available. Paste the caption below instead.');
        metaExtra.push({ c: 'f-warn', t: info.platform === 'facebook'
          ? T('Hindi ibinibigay ng Facebook ang caption sa ibang website. Kopyahin ang caption ng post at i-paste sa kahon sa itaas para ma-scan namin.', 'Facebook does not share captions with other websites. Copy the post’s caption and paste it in the box above so we can scan it.')
          : T('Hindi namin makuha ang title ngayon (baka private, na-delete, o mahina ang internet). I-paste na lang ang caption sa kahon sa itaas.', 'We could not get the title right now (the video may be private or deleted, or the connection is slow). Paste the caption in the box above instead.'), metafail: true });
      }
      renderFlags(metaExtra);
      checkAI(info);
    });
  }

  function applyMeta(info, m) {
    if (m.title) state.title = m.title;
    if (m.author_name) state.author = m.author_name;
    if (m.author_url) state.authorUrl = m.author_url;
    if (m.thumbnail_url && !state.thumb) state.thumb = m.thumbnail_url;
    if (info.platform === 'tiktok' && !info.id && m.embed_product_id) { info.id = String(m.embed_product_id); renderPlayer(); }
    $('mTitle').textContent = state.title || T('(walang title)', '(no title)');
    $('mAuthor').innerHTML = state.author ? (state.authorUrl ? '<a href="' + esc(state.authorUrl) + '" target="_blank" rel="noopener">' + esc(state.author) + '</a>' : esc(state.author)) : '—';
    if (state.title) metaExtra = metaExtra.filter(function (f) { return !f.metafail; });
  }

  /* ---------- Automatic AI check (one frame of the video) ---------- */
  function checkAI(info) {
    if (!AI_API) return;
    state.det = { loading: true };
    renderFlags(metaExtra);
    var extra = info.platform === 'tiktok' && state.thumb ? '&thumb=' + enc(state.thumb) : '';
    var ctrl = window.AbortController ? new AbortController() : null;
    var timer = setTimeout(function () { if (ctrl) ctrl.abort(); }, 25000);
    fetch(AI_API + '?url=' + enc(info.url) + extra, ctrl ? { signal: ctrl.signal } : {})
      .then(function (r) { return r.json(); })
      .then(function (d) {
        clearTimeout(timer);
        if (state.info !== info) return;
        state.det = d || { error: 'offline' };
        if (d && d.ok) {
          if (d.thumb && !state.thumb) state.thumb = d.thumb;
          if (d.title) applyMeta(info, { title: d.title, author_name: d.author, author_url: d.authorUrl, embed_product_id: d.platform === 'tiktok' ? d.id : null });
        }
        renderFlags(metaExtra);
      })
      .catch(function () {
        clearTimeout(timer);
        if (state.info !== info) return;
        state.det = { error: 'offline' };
        renderFlags(metaExtra);
      });
  }

  function usedDetNow() { return !!(state.det && state.det.ai && typeof state.det.ai.score === 'number'); }
  // Screenshot upload → resize to max 1280px JPEG → Worker → AI detector
  function checkShot(file) {
    var st = $('shotStatus'), info = state.info;
    if (!file || !/^image\//.test(file.type)) { st.textContent = T('Larawan lang ang puwede.', 'Images only, please.'); return; }
    st.textContent = T('Sinusuri…', 'Checking…');
    var img = new Image(), url = URL.createObjectURL(file);
    img.onload = function () {
      var k = Math.min(1, 1280 / Math.max(img.width, img.height));
      var c = document.createElement('canvas'); c.width = Math.round(img.width * k); c.height = Math.round(img.height * k);
      c.getContext('2d').drawImage(img, 0, 0, c.width, c.height);
      URL.revokeObjectURL(url);
      c.toBlob(function (blob) {
        fetch(AI_IMG_API, { method: 'POST', headers: { 'Content-Type': 'image/jpeg' }, body: blob })
          .then(function (r) { return r.json().catch(function () { return { ai: { error: 'http_' + r.status } }; }); })
          .then(function (d) {
            if (state.info !== info) return;
            if (d && d.ai && typeof d.ai.score === 'number') {
              state.det = Object.assign({}, state.det || {}, { ai: { score: d.ai.score }, viaShot: true });
              st.textContent = '';
            } else {
              st.textContent = (d && d.ai && /limit/i.test((d.ai.error || '') + (d.ai.message || '')))
                ? T('Naabot na ng AI detector ang limit ngayong araw.', 'The AI detector has reached today’s limit.')
                : T('Hindi masuri ang screenshot ngayon. Subukan ulit.', 'Couldn’t check the screenshot right now. Please try again.') + ' (' + ((d && (d.ai && (d.ai.error + (d.ai.message ? ': ' + d.ai.message : '')) || d.error)) || 'unknown') + ')';
            }
            renderFlags(metaExtra);
          })
          .catch(function (e) { st.textContent = T('Hindi masuri ang screenshot ngayon. Subukan ulit.', 'Couldn’t check the screenshot right now. Please try again.') + ' (network: ' + ((e && e.message) || 'blocked') + ')'; });
      }, 'image/jpeg', 0.88);
    };
    img.onerror = function () { st.textContent = T('Hindi mabasa ang larawan.', 'Couldn’t read that image.'); };
    img.src = url;
  }

  function pct(x) { return Math.round(x * 100) + '%'; }

  // The detector's verdict as a flag line for Step 2
  function detFlag() {
    var d = state.det;
    if (!d) return null;
    if (d.loading) return { c: 'f-warn', t: T('🔍 Sinusuri ng AI detector ang isang frame ng video…', '🔍 The AI detector is checking a frame of the video…') };
    var out = [];
    if (d.ytSynthetic === true) out.push({ c: 'f-ai', t: T('May AI label ang video sa YouTube mismo (“Made with AI” / “Altered or synthetic content”).', 'YouTube itself labels this video as AI (“Made with AI” / “Altered or synthetic content”).') });
    var a = d.ai || {};
    if (typeof a.score === 'number') {
      var sc = a.score;
      if (d.viaShot) out.push({ c: 'f-ok', t: T('📸 Sinuri ng AI detector ang screenshot mo.', '📸 The AI detector checked your screenshot.') });
      if (sc >= 0.7) out.push({ c: 'f-ai', t: T('🤖 AI detector: ' + pct(sc) + ' ang tsansang gawa ng AI ang frame ng video.', '🤖 AI detector: ' + pct(sc) + ' chance that the video frame is AI-generated.') });
      else if (sc >= 0.4) out.push({ c: 'f-warn', t: T('🤖 AI detector: ' + pct(sc) + ' ang tsansang AI. Hindi tiyak, kaya tingnan ang 4 na tanong sa ibaba.', '🤖 AI detector: ' + pct(sc) + ' chance of AI. Not conclusive, so check the 4 questions below.') });
      else out.push({ c: 'f-warn', t: T('🤖 AI detector: walang nakitang senyales ng AI sa isang frame ng video (' + pct(sc) + '). Isang frame lang ito, kaya hindi pa patunay na totoo ang video. Tingnan kung may AI label ang video.', '🤖 AI detector: no signs of AI in one frame of the video (' + pct(sc) + '). It is only one frame, so it does not prove the video is real. Check whether the video has an AI label.') });
    } else if (state.info && state.info.platform === 'facebook') {
      out.push({ c: 'f-warn', t: T('Hindi masuri ng AI detector ang Facebook videos dahil walang larawang ibinibigay ang Facebook. Mag-upload ng screenshot ng video sa ibaba, o sagutin ang 4 na tanong.', 'The AI detector can’t check Facebook videos because Facebook doesn’t share a preview image. Upload a screenshot of the video below, or answer the 4 questions.') });
    } else if (a.error === 'no_thumbnail') {
      out.push({ c: 'f-warn', t: T('Hindi makuha ng AI detector ang larawan ng video na ito (baka private, na-delete, o ayaw ibigay ng TikTok ngayon). Mag-upload ng screenshot ng video sa ibaba, o sagutin ang 4 na tanong.', 'The AI detector couldn’t get a preview image for this video (it may be private or deleted, or TikTok refused for now). Upload a screenshot of the video below, or answer the 4 questions.') });
    } else if (a.error === 'usage_limit' || /limit/i.test(a.message || '')) {
      out.push({ c: 'f-warn', t: T('Naabot na ng AI detector ang limit nito ngayong araw. Subukan ulit bukas, o gamitin ang 4 na tanong sa ibaba.', 'The AI detector has reached its limit for today. Try again tomorrow, or use the 4 questions below.') });
    } else if (d.error || a.error) {
      out.push({ c: 'f-warn', t: T('Hindi magamit ang AI detector ngayon. Gamitin ang 4 na tanong sa ibaba.', 'The AI detector isn’t available right now. Use the 4 questions below.') });
    }
    return out;
  }

  /* ---------- Rendering: questions ---------- */
  function renderQuestions() {
    var html = '';
    GROUPS.forEach(function (g) {
      html += '<div class="qgroup">' + (g.title ? '<h3>' + g.title + '</h3>' : '');
      QS.filter(function (q) { return q.g === g.id; }).forEach(function (q) {
        var a = state.answers[q.id];
        html += '<div class="q" id="q-' + q.id + '"><p>' + q.t + '</p><small>' + q.s + '</small>' +
          '<div class="seg' + (q.kind === 'real' ? ' realq' : '') + '" role="group" aria-label="' + esc(q.t) + '">' +
          ['y', 'n', 'u'].map(function (k) {
            var lbl = (EN ? { y: 'Yes', n: 'No', u: 'Not sure' } : { y: 'Oo', n: 'Hindi', u: 'Di sigurado' })[k];
            return '<button type="button" class="' + k + '" data-q="' + q.id + '" data-a="' + k + '" aria-pressed="' + (a === k) + '">' + lbl + '</button>';
          }).join('') + '</div></div>';
      });
      html += '</div>';
    });
    $('questions').innerHTML = html;
  }

  $('questions').addEventListener('click', function (e) {
    var b = e.target.closest('button[data-q]');
    if (!b) return;
    var id = b.getAttribute('data-q'), a = b.getAttribute('data-a');
    state.answers[id] = state.answers[id] === a ? undefined : a;
    var btns = document.querySelectorAll('button[data-q="' + id + '"]');
    for (var i = 0; i < btns.length; i++) btns[i].setAttribute('aria-pressed', String(btns[i].getAttribute('data-a') === state.answers[id]));
    if (state.shown) renderResult();
  });

  /* ---------- Verdict ---------- */
  function compute() {
    var scan = state.scan || { ai: 0, flags: [], scam: false };
    var ai = scan.ai, real = 0, why = [], decisive = {}, answered = 0, usedDet = false;
    var d = state.det || {};
    if (d.ytSynthetic === true) { decisive.ai = true; why.push(T('May AI label ang video sa YouTube mismo (“Made with AI”).', 'YouTube itself labels the video as AI (“Made with AI”).')); }
    if (d.ai && typeof d.ai.score === 'number') {
      var sc = d.ai.score; usedDet = true;
      if (sc >= 0.9) { ai += 6; why.push(T('AI detector: ' + pct(sc) + ' ang tsansang gawa ng AI ang frame ng video.', 'AI detector: ' + pct(sc) + ' chance the video frame is AI-generated.')); }
      else if (sc >= 0.7) { ai += 4; why.push(T('AI detector: ' + pct(sc) + ' ang tsansang gawa ng AI ang frame ng video.', 'AI detector: ' + pct(sc) + ' chance the video frame is AI-generated.')); }
      else if (sc >= 0.4) { ai += 2; why.push(T('AI detector: ' + pct(sc) + ' ang tsansang AI (hindi tiyak).', 'AI detector: ' + pct(sc) + ' chance of AI (not conclusive).')); }
      else if (sc < 0.15) { real += 1; why.push(T('AI detector: walang nakitang senyales ng AI sa isang frame ng video (' + pct(sc) + '). Hindi ito sapat na patunay na totoo ang video.', 'AI detector: no signs of AI in one frame of the video (' + pct(sc) + '). That alone does not prove the video is real.')); }
    }
    scan.flags.forEach(function (f) { if (f.c === 'f-ai') why.push(f.t.replace(/<[^>]+>/g, '').replace(/\s*(?:Basahin ang gabay|Read the guide)\.?$/, '')); });
    QS.forEach(function (q) {
      var a = state.answers[q.id];
      if (!a) return;
      answered++;
      var w = q[a];
      if (w) { ai += w.ai || 0; real += w.real || 0; if (w.decisive) decisive[w.decisive] = true; }
      if (a === 'y' && q.yWhy) why.push(q.yWhy);
      if (a === 'n' && q.nWhy) why.push(q.nWhy);
    });
    var r, summary;
    if (decisive.ai) { r = real >= 4 ? 'mixed' : 'ai'; summary = real >= 4 ? SUMMARY.mixedLabel : SUMMARY.ai; }
    else if (decisive.ctx) { r = 'ctx'; }
    else if (ai >= 4 && real < 3) { r = 'likelyai'; }
    else if (real >= 4 && ai < 2) { r = 'real'; }
    else if (ai >= 2.5 && real >= 3) { r = 'mixed'; }
    else { r = 'unk'; }
    summary = summary || SUMMARY[r];
    if (usedDet && !decisive.ai) summary += T(' Isang frame lang ng video ang sinuri ng AI detector, kaya posibilidad ito at hindi patunay.', ' The AI detector checked one frame of the video, so this is a probability, not proof.');
    if (!why.length) why.push(state.det && state.det.loading ? T('Hinihintay pa ang AI detector…', 'Waiting for the AI detector…') : answered ? T('Walang malinaw na senyales sa mga isinagot.', 'No clear signs in the answers so far.') : T('Walang malinaw na senyales sa title, caption o channel ng video.', 'No clear signs in the video’s title, caption or channel.'));
    var todo = TODO[r].slice();
    if (scan.scam && r !== 'real') todo.push(T('Mukhang may kinalaman sa pera o produkto ang video. Huwag magbigay ng pera, OTP o personal info dahil lang sa video.', 'The video seems to involve money or a product. Never give money, OTPs or personal info just because of a video.'));
    return { r: r, summary: summary, why: why, todo: todo, answered: answered, ai: ai, real: real };
  }

  var last = null;
  function renderResult() {
    var v = compute(); last = v;
    var R = RATINGS[v.r];
    var card = $('resultCard');
    card.style.setProperty('--rc', R.color);
    $('rClaim').textContent = state.title ? '“' + state.title + T('” — totoong video ba ito?', '” — is this video real?') : T('Totoong nangyari ba ang nasa video na ito?', 'Did what this video shows really happen?');
    $('rIcon').textContent = R.icon;
    $('rLabel').textContent = R.label;
    $('meter').innerHTML = ORDER.map(function (k) { return '<span class="' + (k === v.r ? 'on' : '') + '" title="' + RATINGS[k].label + '"></span>'; }).join('');
    $('rSummary').textContent = v.summary + (v.answered ? T(' (Batay sa link at ' + v.answered + ' sa ' + QS.length + ' tanong.)', ' (Based on the link and ' + v.answered + ' of ' + QS.length + ' questions.)') : T(' (Batay sa link' + (usedDetNow() ? ' at AI detector' : '') + '. Puwede pang sagutin ang 4 na tanong sa ibaba.)', ' (Based on the link' + (usedDetNow() ? ' and the AI detector' : '') + '. You can still answer the 4 questions below.)'));
    $('rWhy').innerHTML = v.why.map(function (w) { return '<li>' + esc(w) + '</li>'; }).join('');
    $('rDo').innerHTML = v.todo.map(function (w) { return '<li>' + esc(w) + '</li>'; }).join('');
    card.classList.remove('hidden');
  }

  /* ---------- Share ---------- */
  function answerCode() {
    return QS.map(function (q) { return state.answers[q.id] || '-'; }).join('');
  }
  function shareLink() {
    return SHARE_BASE + '?url=' + enc(state.info.url) + '&r=' + answerCode();
  }
  function toast(msg) {
    var t = $('toast'); t.textContent = msg; t.classList.add('show');
    clearTimeout(toast.t); toast.t = setTimeout(function () { t.classList.remove('show'); }, 2200);
  }
  function copy(text, msg) {
    var done = function () { toast(msg); };
    if (navigator.clipboard && window.isSecureContext) {
      navigator.clipboard.writeText(text).then(done, function () { fallbackCopy(text); done(); });
    } else { fallbackCopy(text); done(); }
  }
  function fallbackCopy(text) {
    var ta = document.createElement('textarea'); ta.value = text; ta.style.position = 'fixed'; ta.style.opacity = '0';
    document.body.appendChild(ta); ta.select();
    try { document.execCommand('copy'); } catch (e) { /* ignore */ }
    document.body.removeChild(ta);
  }

  $('copyLink').addEventListener('click', function () { copy(shareLink(), T('Nakopya ang link ng fact-check', 'Fact-check link copied')); });
  $('copyText').addEventListener('click', function () {
    var v = last || compute();
    var txt = T('🛡️ AI ba \'to? Fact-check ng video\n', '🛡️ Is this AI? Video fact-check\n') +
      'Rating: ' + RATINGS[v.r].label + '\n' + v.summary + T('\n\nNakita:\n', '\n\nWhat we found:\n') +
      v.why.slice(0, 4).map(function (w) { return '• ' + w; }).join('\n') +
      T('\n\nSuriin dito: ', '\n\nCheck it here: ') + shareLink();
    copy(txt, T('Nakopya. I-paste bilang comment o sa GC.', 'Copied. Paste it as a comment or in your group chat.'));
  });
  $('again').addEventListener('click', function () {
    $('url').value = ''; $('metaCard').classList.add('hidden'); $('qCard').classList.add('hidden'); $('resultCard').classList.add('hidden');
    window.scrollTo({ top: 0, behavior: 'smooth' }); $('url').focus();
  });

  /* ---------- Result card image ---------- */
  function wrap(ctx, text, x, y, maxW, lh, maxLines) {
    var words = String(text).split(/\s+/), line = '', lines = [];
    for (var i = 0; i < words.length; i++) {
      var test = line ? line + ' ' + words[i] : words[i];
      if (ctx.measureText(test).width > maxW && line) { lines.push(line); line = words[i]; } else line = test;
    }
    if (line) lines.push(line);
    if (maxLines && lines.length > maxLines) { lines = lines.slice(0, maxLines); lines[maxLines - 1] = lines[maxLines - 1].replace(/\s*\S*$/, '') + '…'; }
    lines.forEach(function (l, j) { ctx.fillText(l, x, y + j * lh); });
    return y + lines.length * lh;
  }
  $('dlCard').addEventListener('click', function () {
    var v = last || compute(), R = RATINGS[v.r];
    var W = 1080, F = 'Outfit, system-ui, sans-serif';
    var paint = function (c, H) {
      var x = c.getContext('2d');
      x.fillStyle = '#f5f7fb'; x.fillRect(0, 0, W, H);
      x.fillStyle = '#14386c'; x.fillRect(0, 0, W, 190);
      x.fillStyle = '#f2a93b'; x.font = '600 30px ' + F; x.fillText('DUNONG BANTAY · FACT-CHECK', 70, 80);
      x.fillStyle = '#fff'; x.font = '700 64px ' + F; x.fillText(T('AI ba \'to?', 'Is this AI?'), 70, 150);
      x.fillStyle = '#fff'; x.beginPath(); if (x.roundRect) x.roundRect(50, 230, W - 100, H - 330, 28); else x.rect(50, 230, W - 100, H - 330); x.fill();
      x.fillStyle = R.color; x.fillRect(50, 230, W - 100, 14);
      x.fillStyle = '#5b6578'; x.font = '600 26px ' + F; x.fillText('CLAIM', 100, 310);
      x.fillStyle = '#1b2333'; x.font = '500 36px ' + F;
      var y = wrap(x, state.title ? '“' + state.title + T('” — totoong video ba ito?', '” — is this video real?') : T('Totoong nangyari ba ang nasa video na ito?', 'Did what this video shows really happen?'), 100, 360, W - 200, 48, 3);
      y += 40;
      x.fillStyle = R.color; x.beginPath(); x.arc(170, y + 70, 70, 0, Math.PI * 2); x.fill();
      x.font = '72px ' + F; x.textAlign = 'center'; x.fillStyle = '#fff'; x.fillText(R.icon, 170, y + 96); x.textAlign = 'left';
      x.fillStyle = '#5b6578'; x.font = '600 26px ' + F; x.fillText('RATING', 270, y + 50);
      x.fillStyle = R.color; x.font = '700 64px ' + F; x.fillText(R.label, 270, y + 118);
      y += 190;
      x.fillStyle = '#1b2333'; x.font = '400 32px ' + F; y = wrap(x, v.summary, 100, y, W - 200, 44, 5);
      y += 30;
      x.fillStyle = '#14386c'; x.font = '600 30px ' + F; x.fillText(T('Ano ang nakita', 'What we found'), 100, y); y += 46;
      x.fillStyle = '#1b2333'; x.font = '400 29px ' + F;
      v.why.slice(0, 4).forEach(function (w) { y = wrap(x, '• ' + w, 100, y, W - 200, 40, 2) + 6; });
      x.fillStyle = '#14386c'; x.font = '600 30px ' + F; x.fillText(T('Suriin ang iba pang video: bantay.dunong.org/ai-video', 'Check other videos: bantay.dunong.org/ai-video/en'), 70, H - 45);
      return y;
    };
    var draw = function () {
      var probe = document.createElement('canvas'); probe.width = W; probe.height = 2000;
      var H = Math.max(1080, Math.ceil(paint(probe, 2000) + 150));
      var c = document.createElement('canvas'); c.width = W; c.height = H;
      paint(c, H);
      c.toBlob(function (b) {
        var a = document.createElement('a'); a.href = URL.createObjectURL(b); a.download = T('AI-ba-to-fact-check.png', 'Is-this-AI-fact-check.png');
        document.body.appendChild(a); a.click(); a.remove();
        setTimeout(function () { URL.revokeObjectURL(a.href); }, 4000);
        toast(T('Na-download ang result card', 'Result card downloaded'));
      });
    };
    (document.fonts && document.fonts.ready ? document.fonts.ready : Promise.resolve()).then(draw, draw);
  });

  /* ---------- Wire up ---------- */
  $('urlForm').addEventListener('submit', function (e) { e.preventDefault(); start($('url').value); });
  $('shotInput').addEventListener('change', function () { if (this.files[0]) checkShot(this.files[0]); this.value = ''; });
  $('rescan').addEventListener('click', function () { renderFlags(metaExtra); toast(T('Na-scan ulit ang caption', 'Caption scanned again')); });

  // Shared link: ?url=...&r=yn-u...
  try {
    var p = new URLSearchParams(location.search), su = p.get('url');
    if (su) {
      $('url').value = su;
      var code = (p.get('r') || '').slice(0, QS.length), pre = {};
      for (var i = 0; i < code.length; i++) if ('ynu'.indexOf(code[i]) > -1) pre[QS[i].id] = code[i];
      start(su, pre);
    }
  } catch (e) { /* ignore */ }

  try { var ls = $('langSwitch'); if (ls && location.search) ls.href = ls.getAttribute('href') + location.search; } catch (e) { /* ignore */ }

  // for tests
  window.__aiCheck = { parseVideoUrl: parseVideoUrl, scanText: scanText, QS: QS };
})();
