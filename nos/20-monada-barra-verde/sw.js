/* KBLX service worker — somente a NOSSA origem.
   Nao intercepta, nao reescreve e nao remove CSP/X-Frame-Options de terceiros. */
const CACHE = "kblx-monada-pwa-v1";
const CASCA = ["./", "./index.html", "./manifest.webmanifest", "./offline.html",
               "./icon-192.png", "./icon-512.png", "./icon-maskable-512.png"];
self.addEventListener("install", (e) => {
  e.waitUntil(caches.open(CACHE).then((c) => c.addAll(CASCA)).then(() => self.skipWaiting()));
});
self.addEventListener("activate", (e) => {
  e.waitUntil(caches.keys().then((ks) => Promise.all(
    ks.filter((k) => k !== CACHE).map((k) => caches.delete(k))
  )).then(() => self.clients.claim()));
});
self.addEventListener("fetch", (e) => {
  const url = new URL(e.request.url);
  if (e.request.method !== "GET" || url.origin !== self.location.origin) return; // terceiro: rede direta, regra dele
  if (e.request.mode === "navigate") {
    e.respondWith(fetch(e.request).then((r) => {
      const copia = r.clone();
      caches.open(CACHE).then((c) => c.put("./index.html", copia));
      return r;
    }).catch(() => caches.match("./index.html").then((r) => r || caches.match("./offline.html"))));
    return;
  }
  e.respondWith(caches.match(e.request).then((hit) => hit || fetch(e.request).then((r) => {
    if (r.ok) { const copia = r.clone(); caches.open(CACHE).then((c) => c.put(e.request, copia)); }
    return r;
  })));
});
