// Service worker: red primero, copia guardada si no hay conexión (así la app sigue abriendo sin red).
const CACHE = "plantas-v2";
const BASE = [
  "./", "index.html", "style.css", "app.js", "escena.js", "manifest.webmanifest", "icono-180.png",
  "lib/calculo.js", "lib/fechas.js", "lib/core/datos-iniciales.js", "lib/core/light.js", "lib/core/solar.js",
  "lib/core/species.js", "lib/core/types.js", "lib/core/watering.js", "lib/core/weather.js", "lib/escena/plantas3d.js",
];
self.addEventListener("install", (e) => {
  e.waitUntil(caches.open(CACHE).then((c) => c.addAll(BASE)).then(() => self.skipWaiting()));
});
self.addEventListener("activate", (e) => {
  e.waitUntil(
    caches.keys().then((ks) => Promise.all(ks.filter((k) => k !== CACHE).map((k) => caches.delete(k)))).then(() => self.clients.claim()),
  );
});
self.addEventListener("fetch", (e) => {
  const req = e.request;
  if (req.method !== "GET") return;
  const url = new URL(req.url);
  // Clima y API de GitHub: nunca se cachean aquí
  if (url.hostname.includes("open-meteo.com") || url.hostname.includes("github")) return;
  e.respondWith(
    fetch(req)
      .then((res) => {
        if (res.ok || res.type === "opaque") {
          const copia = res.clone();
          caches.open(CACHE).then((c) => c.put(req, copia));
        }
        return res;
      })
      .catch(() => caches.match(req).then((r) => r || caches.match("index.html"))),
  );
});

// Notificaciones push (las envía scripts/avisar.js desde GitHub Actions)
self.addEventListener("push", (e) => {
  let d = {};
  try { d = e.data ? e.data.json() : {}; } catch { d = { title: "Plantas", body: e.data ? e.data.text() : "" }; }
  e.waitUntil(
    self.registration.showNotification(d.title || "Plantas", {
      body: d.body || "",
      icon: "icono-192.png",
      tag: "riego",
    }),
  );
});
self.addEventListener("notificationclick", (e) => {
  e.notification.close();
  e.waitUntil(
    self.clients.matchAll({ type: "window", includeUncontrolled: true }).then((lista) => {
      for (const c of lista) if ("focus" in c) return c.focus();
      return self.clients.openWindow("./");
    }),
  );
});
