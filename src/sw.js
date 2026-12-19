// Alif Ba : fonctionnement hors connexion. Le nom du cache change à chaque version.
const CACHE = "alifba-__VERSION__";
const FILES = ["./", "./index.html", "./manifest.webmanifest", "./icons/icon-192.png", "./icons/icon-512.png", "./icons/apple-touch-icon.png"];
self.addEventListener("install", e => {
  e.waitUntil(caches.open(CACHE).then(c => c.addAll(FILES.map(f => new Request(f, { cache: "reload" })))).then(() => self.skipWaiting()));
});
self.addEventListener("activate", e => {
  e.waitUntil(caches.keys().then(ks => Promise.all(ks.filter(k => k !== CACHE).map(k => caches.delete(k)))).then(() => self.clients.claim()));
});
self.addEventListener("fetch", e => {
  const r = e.request;
  if (r.method !== "GET") return;
  const u = new URL(r.url);
  if (u.pathname.includes('/downloads/')) return; // APK downloads never fill the game cache.
  if (r.mode === "navigate") {
    // la page : réseau d'abord (pour recevoir les nouvelles versions), cache si hors connexion
    e.respondWith(fetch(r, { cache: "no-store" }).then(res => { const c = res.clone(); caches.open(CACHE).then(k => k.put("./index.html", c)); return res; })
      .catch(() => caches.match("./index.html")));
    return;
  }
  if (u.origin === location.origin || /fonts\.(googleapis|gstatic)\.com$/.test(u.hostname)) {
    // fichiers et polices : cache d'abord
    e.respondWith(caches.match(r).then(hit => hit || fetch(r, { cache: "reload" }).then(res => {
      if (res.ok || res.type === "opaque") { const c = res.clone(); caches.open(CACHE).then(k => k.put(r, c)); }
      return res;
    })));
  }
});
