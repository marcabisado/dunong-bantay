const CACHE='bantay-v9-papeles1';
const CORE=["/", "/header.css?v=9", "/style.css?v=9", "/favicon.svg", "/na-scam-ako", "/saan-magreport", "/en/scammed", "/en/report", "/gabay/", "/papeles.css?v=1", "/papeles.js?v=1", "/papeles/", "/papeles/psa-birth-certificate", "/papeles/nbi-clearance", "/papeles/passport", "/papeles/sss", "/papeles/philhealth", "/papeles/pag-ibig", "/en/papers/", "/en/papers/psa-birth-certificate", "/en/papers/nbi-clearance", "/en/papers/passport", "/en/papers/sss", "/en/papers/philhealth", "/en/papers/pag-ibig"];
self.addEventListener('install',e=>{e.waitUntil(caches.open(CACHE).then(c=>c.addAll(CORE)).then(()=>self.skipWaiting()))});
self.addEventListener('activate',e=>{e.waitUntil(caches.keys().then(ks=>Promise.all(ks.filter(k=>k!==CACHE).map(k=>caches.delete(k)))).then(()=>self.clients.claim()))});
self.addEventListener('fetch',e=>{
  const u=new URL(e.request.url);
  if(e.request.method!=='GET'||u.origin!==location.origin)return;
  e.respondWith(fetch(e.request).then(r=>{if(r.ok){const c=r.clone();caches.open(CACHE).then(x=>x.put(e.request,c))}return r})
    .catch(()=>caches.match(e.request,{ignoreSearch:!/\.(css|js)$/.test(u.pathname)}).then(r=>r||caches.match('/'))));
});
