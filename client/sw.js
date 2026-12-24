// Keeps a copy of the game on the device, so that it can be installed and played alone without a network.
// The network always goes first, so nobody is ever stuck on an old version.
const BOX = 'hollowstar';
self.addEventListener('install', () => self.skipWaiting());
self.addEventListener('activate', (e) => e.waitUntil(self.clients.claim()));
self.addEventListener('fetch', (e) => {
  const u = new URL(e.request.url); if (e.request.method !== 'GET' || u.origin !== location.origin || /\/(ws|health|files\.json)$/.test(u.pathname)) return;
  const key = u.origin + u.pathname; // one copy whatever the question mark says
  e.respondWith((async () => {
    const box = await caches.open(BOX);
    try { const r = await fetch(e.request); if (r.ok && r.status === 200) e.waitUntil(box.put(key, r.clone())); return r; } catch (err) { const r = await box.match(key); if (r) return r; throw err; }
  })());
});
// the page asks for the rest of the files once it has nothing better to do
self.addEventListener('message', (e) => {
  if (e.data !== 'fill') return; const from = e.source;
  e.waitUntil((async () => {
    const box = await caches.open(BOX), list = await (await fetch('files.json')).json(), old = await box.match('files.json'), was = old ? await old.json() : {}; const need = Object.keys(list).filter((f) => was[f] !== list[f]); let n = 0;
    for (let i = 0; i < need.length; i += 6) { await Promise.all(need.slice(i, i + 6).map(async (f) => { const r = await fetch(f, { cache: 'no-cache' }); if (!r.ok) throw new Error(f); await box.put(new URL(f, location.origin + location.pathname).href, r); })); n = Math.min(need.length, i + 6); if (from) from.postMessage({ t: 'fill', n, of: need.length }); }
    const root = await box.match(new URL('index.html', location.href).href); if (root) await box.put(new URL('./', location.href).href, root);
    for (const q of await box.keys()) { const f = q.url.slice(new URL('./', location.href).href.length); if (f && f !== 'files.json' && !list[f]) await box.delete(q); }
    await box.put('files.json', new Response(JSON.stringify(list))); if (from) from.postMessage({ t: 'ready' });
  })().catch(() => {}));
});
