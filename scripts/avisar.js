// Envía el aviso de riego por Web Push. Lo ejecuta GitHub Actions (avisar.yml) cada día.
// Lee del Gist: datos.json (suscripción del iPhone y próximos riegos) y estado.json (último aviso enviado).
const webpush = require("web-push");

const { GIST_ID, GIST_TOKEN, VAPID_PUBLIC_KEY, VAPID_PRIVATE_KEY, FORZAR, GITHUB_REPOSITORY } = process.env;
const forzar = FORZAR === "true";

function fallar(msg) {
  console.error("ERROR: " + msg);
  process.exit(1);
}
for (const [k, v] of Object.entries({ GIST_ID, GIST_TOKEN, VAPID_PUBLIC_KEY, VAPID_PRIVATE_KEY })) {
  if (!v) fallar(`falta el secreto ${k} (Settings > Secrets and variables > Actions)`);
}

const cabeceras = {
  Authorization: `Bearer ${GIST_TOKEN}`,
  Accept: "application/vnd.github+json",
  "Content-Type": "application/json",
};
const ahora = new Date();
const hoy = new Intl.DateTimeFormat("en-CA", { timeZone: "Europe/Madrid" }).format(ahora); // yyyy-mm-dd
const hora = Number(new Intl.DateTimeFormat("en-GB", { timeZone: "Europe/Madrid", hour: "2-digit", hour12: false }).format(ahora));

async function main() {
  const r = await fetch(`https://api.github.com/gists/${GIST_ID}`, { headers: cabeceras });
  if (!r.ok) fallar(`no se pudo leer el Gist (${r.status}). Revisa GIST_ID y GIST_TOKEN.`);
  const gist = await r.json();
  const leer = (nombre) => {
    const f = gist.files?.[nombre];
    if (!f?.content) return null;
    try { return JSON.parse(f.content); } catch { return null; }
  };
  const datos = leer("datos.json");
  const estado = leer("estado.json") ?? {};

  if (!forzar && hora < 10) return console.log(`Son las ${hora}:xx en Madrid: aún no toca (aviso a partir de las 10).`);
  if (!forzar && estado.ultimoAviso === hoy) return console.log(`Ya se avisó hoy (${hoy}).`);
  if (!datos?.suscripcion) fallar("el Gist no tiene suscripción: activa las notificaciones en la app.");

  const pendientes = (datos.plantas ?? []).filter((p) => p.proximo && p.proximo <= hoy);
  if (pendientes.length === 0) return console.log(`Nada que regar hoy (${hoy}).`);

  const nombres = pendientes.map((p) => p.nombre);
  const payload = JSON.stringify({
    title: nombres.length === 1 ? `Toca regar: ${nombres[0]}` : `Toca regar ${nombres.length} plantas`,
    body: nombres.join(", "),
  });

  webpush.setVapidDetails(`https://github.com/${GITHUB_REPOSITORY || "plantas"}`, VAPID_PUBLIC_KEY, VAPID_PRIVATE_KEY);
  try {
    const res = await webpush.sendNotification(datos.suscripcion, payload, { TTL: 86400, urgency: "normal" });
    console.log(`Enviado (${res.statusCode}): ${payload}`);
  } catch (e) {
    if (e.statusCode === 404 || e.statusCode === 410) {
      fallar("la suscripción ya no es válida. Vuelve a pulsar 'Activar notificaciones' en la app.");
    }
    fallar(`fallo al enviar (${e.statusCode ?? ""}) ${e.body ?? e.message}`);
  }

  const p = await fetch(`https://api.github.com/gists/${GIST_ID}`, {
    method: "PATCH",
    headers: cabeceras,
    body: JSON.stringify({ files: { "estado.json": { content: JSON.stringify({ ultimoAviso: hoy }) } } }),
  });
  if (!p.ok) console.warn(`Aviso enviado, pero no se pudo guardar estado.json (${p.status}). Puede repetirse en la siguiente ejecución.`);
}
main().catch((e) => fallar(e.message));
