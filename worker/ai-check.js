/*
  Dunong Bantay — AI Check Worker (Cloudflare Workers)

  Ginagamit ng AI Video Checker (bantay.dunong.org/ai-video/).
  GET /check?url=<link ng YouTube, TikTok o Facebook video>

  Ginagawa nito:
  1. Kinukuha ang title, channel at thumbnail ng video (YouTube at TikTok oEmbed).
  2. Ipinapasuri ang thumbnail (isang frame ng video) sa AI-image detector ng Sightengine.
  3. (Opsyonal) Binabasa ang "altered or synthetic content" flag ng YouTube kung may YT_API_KEY.
  4. Tinatandaan ang resulta ng bawat video nang 30 araw, kaya isang check lang kahit ilang tao ang sumuri.

  Secrets na ilalagay sa Cloudflare (Settings → Variables and Secrets):
    SE_USER      — Sightengine API user
    SE_SECRET    — Sightengine API secret
    YT_API_KEY   — (opsyonal) YouTube Data API key
*/

const ALLOWED_ORIGINS = ['https://bantay.dunong.org', 'http://localhost:8000', 'http://127.0.0.1:8000'];
const CACHE_VERSION = 'v6';
const WORKER_VERSION = '2026-12-11g';
const DAY = 86400;

export default {
  async fetch(request, env, ctx) {
    const origin = request.headers.get('Origin') || '';
    const cors = {
      'Access-Control-Allow-Origin': ALLOWED_ORIGINS.includes(origin) ? origin : ALLOWED_ORIGINS[0],
      'Access-Control-Allow-Methods': 'GET, POST, OPTIONS',
      'Access-Control-Allow-Headers': 'Content-Type',
      'Access-Control-Max-Age': '86400',
      'Vary': 'Origin'
    };
    if (request.method === 'OPTIONS') return new Response(null, { status: 204, headers: cors });
    const reqUrl = new URL(request.url);
    // POST /check-image : a screenshot uploaded by the visitor (JPEG/PNG/WebP, up to 4 MB)
    if (request.method === 'POST' && reqUrl.pathname === '/check-image') return checkImage(request, env, cors);
    if (reqUrl.pathname === '/version') return json({ ok: true, version: WORKER_VERSION, screenshot: true, configured: !!(env.SE_USER && env.SE_SECRET) }, 200, cors);
    if (request.method !== 'GET' || reqUrl.pathname !== '/check') return json({ ok: false, error: 'not_found' }, 404, cors);

    const video = parseVideoUrl(reqUrl.searchParams.get('url') || '');
    if (!video) return json({ ok: false, error: 'unsupported_url' }, 400, cors);

    // Cached result for this video?
    const cacheKey = new Request(`https://ai-check.cache/${CACHE_VERSION}/${video.platform}/${encodeURIComponent(video.id || video.url)}`);
    const cache = caches.default;
    const hit = await cache.match(cacheKey);
    if (hit) {
      const body = await hit.json();
      const hasScore = body.ai && typeof body.ai.score === 'number';
      if (hasScore || !reqUrl.searchParams.get('thumb')) return json(Object.assign(body, { cached: true, version: WORKER_VERSION }), 200, cors);
    }

    const out = { ok: true, version: WORKER_VERSION, platform: video.platform, id: video.id, title: '', author: '', authorUrl: '', thumb: '', ai: null, ytSynthetic: null };

    // 1. Title, channel, thumbnail
    const diag = [];
    const meta = await getMeta(video, diag);
    if (meta) {
      out.title = meta.title || '';
      out.author = meta.author_name || '';
      out.authorUrl = meta.author_url || '';
      out.thumb = meta.thumbnail_url || '';
      if (video.platform === 'tiktok' && !out.id && meta.embed_product_id) out.id = String(meta.embed_product_id);
    }
    if (video.platform === 'youtube') out.thumb = `https://i.ytimg.com/vi/${video.id}/hqdefault.jpg`;
    if (!out.thumb && video.platform === 'tiktok') {
      out.thumb = safeThumb(reqUrl.searchParams.get('thumb') || '');
      if (out.thumb) diag.push('thumb_from_page');
    }
    if (!out.id && video.id) out.id = video.id;
    if (diag.length) out.diag = diag;

    // 2. AI-image check of one frame (the thumbnail)
    if (out.thumb && env.SE_USER && env.SE_SECRET) {
      out.ai = await sightengine(out.thumb, env);
    } else if (!out.thumb) {
      out.ai = { error: 'no_thumbnail' };
    } else {
      out.ai = { error: 'not_configured' };
    }

    // 3. YouTube's own disclosure flag (optional)
    if (video.platform === 'youtube' && env.YT_API_KEY) {
      out.ytSynthetic = await youtubeSynthetic(video.id, env.YT_API_KEY);
    }

    // 3b. YouTube's AI label as shown on the video's own page ("Made with AI" / "Altered or synthetic content")
    if (video.platform === 'youtube' && out.ytSynthetic !== true) {
      const lab = await youtubePageLabel(video.id, diag);
      if (lab) { out.ytSynthetic = true; out.ytLabel = lab; }
      if (diag.length) out.diag = diag;
    }

    out.checkedAt = new Date().toISOString();
    // Keep good results for 30 days; keep "no result" for 1 hour so a later try can still work.
    const ttl = out.ai && typeof out.ai.score === 'number' ? 30 * DAY : 3600;
    ctx.waitUntil(cache.put(cacheKey, new Response(JSON.stringify(out), {
      headers: { 'Content-Type': 'application/json', 'Cache-Control': `public, max-age=${ttl}` }
    })));
    return json(out, 200, cors);
  }
};

function json(obj, status, headers) {
  return new Response(JSON.stringify(obj), { status, headers: Object.assign({ 'Content-Type': 'application/json; charset=utf-8', 'Cache-Control': 'no-store' }, headers) });
}

async function fetchJSON(url, ms) {
  const ctrl = new AbortController();
  const t = setTimeout(() => ctrl.abort(), ms || 8000);
  try {
    const r = await fetch(url, { signal: ctrl.signal, headers: { 'User-Agent': 'DunongBantay/1.0 (+https://bantay.dunong.org)' } });
    const text = await r.text();
    let data = null;
    try { data = JSON.parse(text); } catch (e) { /* not JSON */ }
    return { ok: r.ok, status: r.status, data, text: data ? '' : text.slice(0, 80) };
  } catch (e) {
    return { ok: false, status: 0, data: null, text: '' };
  } finally {
    clearTimeout(t);
  }
}

async function getMeta(video, diag) {
  if (video.platform === 'youtube') {
    const r = await fetchJSON('https://www.youtube.com/oembed?format=json&url=' + encodeURIComponent(video.url));
    if (!(r.ok && r.data)) diag.push('youtube_oembed_' + r.status);
    return r.ok && r.data ? r.data : null;
  }
  if (video.platform === 'tiktok') {
    const tries = [video.url];
    // Short links (vt.tiktok.com / vm.tiktok.com / tiktok.com/t/…): find the full video address first
    if (!video.id) {
      const full = await resolveRedirect(video.url);
      if (full) {
        const v2 = parseVideoUrl(full);
        if (v2 && v2.id) { video.id = v2.id; tries.unshift(v2.url); }
        else diag.push('tiktok_short_unresolved');
      } else diag.push('tiktok_short_no_redirect');
    }
    if (video.id) tries.push('https://www.tiktok.com/@tiktok/video/' + video.id);
    let best = null;
    for (const t of tries) {
      const r = await fetchJSON('https://www.tiktok.com/oembed?url=' + encodeURIComponent(t));
      if (r.ok && r.data && r.data.thumbnail_url) return r.data;
      if (r.ok && r.data && r.data.title && !best) best = r.data;
      if (r.ok && r.data && !r.data.title && r.data.html && !best) {
        best = fromEmbedHtml(r.data.html);
        if (!best) diag.push('embed_html=' + String(r.data.html).replace(/\s+/g, ' ').slice(0, 400));
      }
      diag.push('tiktok_oembed_' + r.status + (r.data ? ':keys=' + Object.keys(r.data).slice(0, 6).join(',') : ':notjson=' + (r.text || '').replace(/\s+/g, ' ').slice(0, 50)));
    }
    // Fallback: TikTok's embed page also carries the video's cover image
    if (video.id) {
      const cover = await tiktokEmbedCover(video.id, diag);
      if (cover) return Object.assign({}, best || {}, { thumbnail_url: cover, embed_product_id: video.id });
    }
    return best;
  }
  return null; // Facebook needs an app token for oEmbed
}

function fromEmbedHtml(h) {
  const strip = (x) => x.replace(/<[^>]+>/g, ' ').replace(/&amp;/g, '&').replace(/&quot;/g, '"').replace(/&#39;/g, "'").replace(/\s+/g, ' ').trim();
  const sec = (h.match(/<section>([\s\S]*?)<\/section>/) || [])[1] || '';
  const auth = (h.match(/<a[^>]+title=["']@([^"']+)["'][^>]*href=["']([^"']+)["']/) || h.match(/<a[^>]+href=["'](https:\/\/www\.tiktok\.com\/@([^?"']+))[^"']*["']/) || []);
  const author = auth[1] && !/^https/.test(auth[1]) ? auth[1] : (auth[2] || '');
  const para = (sec.match(/<p>([\s\S]*?)<\/p>/) || [])[1];
  const title = strip(para || sec);
  return title || author ? { title: title.slice(0, 300), author_name: author, author_url: author ? 'https://www.tiktok.com/@' + author : '' } : null;
}

async function checkImage(request, env, cors) {
  if (!env.SE_USER || !env.SE_SECRET) return json({ ok: false, ai: { error: 'not_configured' } }, 200, cors);
  const type = (request.headers.get('Content-Type') || '').split(';')[0].trim();
  if (!/^image\/(jpeg|png|webp)$/.test(type)) return json({ ok: false, ai: { error: 'bad_type' } }, 400, cors);
  const buf = await request.arrayBuffer();
  if (!buf.byteLength || buf.byteLength > 4 * 1024 * 1024) return json({ ok: false, ai: { error: 'too_big' } }, 413, cors);
  const fd = new FormData();
  fd.append('media', new Blob([buf], { type }), 'frame.' + type.split('/')[1]);
  fd.append('models', 'genai');
  fd.append('api_user', env.SE_USER);
  fd.append('api_secret', env.SE_SECRET);
  let d = null, status = 0;
  try {
    const r = await fetch('https://api.sightengine.com/1.0/check.json', { method: 'POST', body: fd });
    status = r.status; d = await r.json();
  } catch (e) { /* network */ }
  if (d && d.status === 'success' && d.type && typeof d.type.ai_generated === 'number') {
    return json({ ok: true, version: WORKER_VERSION, ai: { score: d.type.ai_generated, operations: d.request && d.request.operations } }, 200, cors);
  }
  const err = d && d.error ? d.error : {};
  return json({ ok: false, version: WORKER_VERSION, ai: { error: err.type || ('http_' + status), message: err.message || '' } }, 200, cors);
}

async function tiktokEmbedCover(id, diag) {
  try {
    const r = await fetch('https://www.tiktok.com/embed/v2/' + id + '?lang=en', { headers: { 'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124 Safari/537.36', 'Accept-Language': 'en' } });
    const html = await r.text();
    const pats = [/<meta[^>]+property=["']og:image["'][^>]+content=["']([^"']+)["']/i,
                  /"(?:originCover|cover|dynamicCover)"\s*:\s*"(https:[^"]+)"/];
    for (const re of pats) {
      const m = html.match(re);
      if (m) {
        const u = m[1].replace(/\\u002F/g, '/').replace(/\\\//g, '/').replace(/&amp;/g, '&');
        if (safeThumb(u)) { diag.push('cover_from_embed'); return u; }
      }
    }
    diag.push('tiktok_embed_' + r.status + ':nocover');
  } catch (e) { diag.push('tiktok_embed_error'); }
  return '';
}

async function resolveRedirect(url) {
  let cur = url;
  for (let i = 0; i < 4; i++) {
    try {
      const r = await fetch(cur, { redirect: 'manual', headers: { 'User-Agent': 'Mozilla/5.0 (Linux; Android 14) AppleWebKit/537.36 Chrome/124 Mobile Safari/537.36' } });
      const loc = r.headers.get('Location');
      if (!loc) return i ? cur : null;
      cur = new URL(loc, cur).toString();
      if (/\/video\/\d{8,}/.test(cur)) return cur;
    } catch (e) { return null; }
  }
  return cur;
}

// A preview image sent by the page itself (from the visitor's own TikTok lookup). Only TikTok's image servers are accepted.
function safeThumb(raw) {
  try {
    const u = new URL(raw);
    if (u.protocol !== 'https:') return '';
    return /(^|\.)(tiktokcdn\.com|tiktokcdn-us\.com|tiktokcdn-eu\.com|ibyteimg\.com)$/.test(u.hostname) ? u.toString() : '';
  } catch (e) { return ''; }
}

async function sightengine(imageUrl, env) {
  const q = new URLSearchParams({ models: 'genai', url: imageUrl, api_user: env.SE_USER, api_secret: env.SE_SECRET });
  const r = await fetchJSON('https://api.sightengine.com/1.0/check.json?' + q.toString(), 15000);
  const d = r.data;
  if (d && d.status === 'success' && d.type && typeof d.type.ai_generated === 'number') {
    return { score: d.type.ai_generated, operations: d.request && d.request.operations };
  }
  // e.g. usage limit reached, image could not be downloaded
  const err = d && d.error ? d.error : {};
  return { error: err.type || ('http_' + r.status), message: err.message || '' };
}

async function youtubeSynthetic(id, key) {
  const r = await fetchJSON(`https://www.googleapis.com/youtube/v3/videos?part=status&id=${encodeURIComponent(id)}&key=${encodeURIComponent(key)}`);
  const item = r.ok && r.data && r.data.items && r.data.items[0];
  if (!item || !item.status) return null;
  return item.status.containsSyntheticMedia === true;
}

async function youtubePageLabel(id, diag) {
  try {
    const r = await fetch('https://www.youtube.com/watch?v=' + id + '&hl=en&gl=US', { headers: {
      'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124 Safari/537.36',
      'Accept-Language': 'en-US,en', 'Cookie': 'CONSENT=YES+1; SOCS=CAI' } });
    const html = await r.text();
    const start = html.indexOf('ytInitialData');
    if (start < 0) { diag.push('yt_page_' + r.status + ':no_data'); return ''; }
    const data = html.slice(start);   // the video's own data, not YouTube's general scripts
    const m = data.match(/Made with AI|Altered or synthetic content|Sounds? or visuals were (?:significantly edited|altered)[^"]{0,40}generated/i);
    if (!m) diag.push('yt_page_ok:no_label');
    return m ? m[0].slice(0, 60) : '';
  } catch (e) { diag.push('yt_page_error'); return ''; }
}

// Same link rules as the checker page (ai-video/app.js)
export function parseVideoUrl(raw) {
  raw = (raw || '').trim();
  if (!raw) return null;
  if (!/^https?:\/\//i.test(raw)) raw = 'https://' + raw;
  let u;
  try { u = new URL(raw); } catch (e) { return null; }
  const host = u.hostname.toLowerCase().replace(/^(www|m|mobile|web|music)\./, '');
  const parts = u.pathname.split('/').filter(Boolean);
  const idOk = (id) => /^[\w-]{11}$/.test(id || '');
  if (host === 'youtu.be') return idOk(parts[0]) ? { platform: 'youtube', id: parts[0], url: 'https://www.youtube.com/watch?v=' + parts[0] } : null;
  if (/(^|\.)youtube(-nocookie)?\.com$/.test(host)) {
    const v = u.searchParams.get('v');
    if (idOk(v)) return { platform: 'youtube', id: v, url: 'https://www.youtube.com/watch?v=' + v };
    if (['shorts', 'live', 'embed', 'v'].includes(parts[0]) && idOk(parts[1])) return { platform: 'youtube', id: parts[1], url: 'https://www.youtube.com/watch?v=' + parts[1] };
    return null;
  }
  if (/(^|\.)tiktok\.com$/.test(host)) {
    const m = u.pathname.match(/\/(?:video|v)\/(\d{8,})/);
    const clean = u.origin + u.pathname;
    if (m) return { platform: 'tiktok', id: m[1], url: clean };
    if (/^(vt|vm)\./.test(u.hostname) || parts[0] === 't') return { platform: 'tiktok', id: null, url: clean };
    return null;
  }
  if (/(^|\.)(facebook|fb)\.com$/.test(host) || host === 'fb.watch') {
    const fid = u.searchParams.get('v') || (u.pathname.match(/\/(?:videos|reel|reels)\/(?:[^/]+\/)?(\d{6,})/) || [])[1] || null;
    return { platform: 'facebook', id: fid, url: u.origin + u.pathname + (u.searchParams.get('v') ? '?v=' + u.searchParams.get('v') : '') };
  }
  return null;
}
