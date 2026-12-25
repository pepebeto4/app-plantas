import { calcularEstados } from "./lib/calculo.js";
import { CUARTO, PLANTAS, UBICACION } from "./lib/core/datos-iniciales.js";
import { obtenerClima } from "./lib/core/weather.js";
import { PLANTA_3D_DEFECTO, PLANTAS_3D } from "./lib/escena/plantas3d.js";
import { fechaLegible, haceDias, isoLocal, textoDias } from "./lib/fechas.js";

// ---------- Utilidades ----------
const $ = (id) => document.getElementById(id);
const esc = (s) => String(s).replace(/[&<>"]/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" })[c]);
const num = (n, d = 1) => n.toFixed(d).replace(".", ",");
const ETIQUETA_ESTADO = { atrasada: "Atrasada", hoy: "Hoy", pronto: "Mañana", ok: "Al día", sin_datos: "Sin registrar" };
const ETIQUETA_LUZ = { baja: "Baja", media: "Media", alta: "Alta", muy_alta: "Muy alta" };
const TEMAS = {
  claro: { cuarto: "#CDD3DC", remate: "#F4F6F9", escenario: "#DDE2E9", acento: "#2E6A44", atrasada: "#B9432C", hoy: "#B87A0E" },
  oscuro: { cuarto: "#3A4558", remate: "#8D99AC", escenario: "#141B26", acento: "#7EC394", atrasada: "#EE7A61", hoy: "#EDB441" },
};
const prefiereOscuro = () => window.matchMedia("(prefers-color-scheme: dark)").matches;

// ---------- Almacenamiento (localStorage) ----------
const K_PLANTAS = "plantas.v1", K_CLIMA = "clima.v1", K_AJUSTES = "avisos.v1";
const leer = (k) => { try { const r = localStorage.getItem(k); return r ? JSON.parse(r) : null; } catch { return null; } };
const escribir = (k, v) => { try { localStorage.setItem(k, JSON.stringify(v)); } catch {} };

function cargarPlantas() {
  const guardadas = leer(K_PLANTAS);
  if (Array.isArray(guardadas)) {
    const nuevas = PLANTAS.filter((p) => !guardadas.some((g) => g.id === p.id));
    return [...guardadas, ...nuevas.map((p) => ({ ...p, historialRiegos: [] }))];
  }
  return PLANTAS.map((p) => ({ ...p, historialRiegos: [...p.historialRiegos] }));
}
function registrarRiego(plantas, id, fecha) {
  return plantas.map((p) => {
    if (p.id !== id) return p;
    const h = Array.from(new Set([...p.historialRiegos, fecha])).sort();
    return { ...p, historialRiegos: h, ultimoRiego: h[h.length - 1] };
  });
}
function deshacerUltimoRiego(plantas, id) {
  return plantas.map((p) => {
    if (p.id !== id || p.historialRiegos.length === 0) return p;
    const h = p.historialRiegos.slice(0, -1);
    return { ...p, historialRiegos: h, ultimoRiego: h[h.length - 1] };
  });
}

// ---------- Clima ----------
const MAX_EDAD_MS = 3 * 60 * 60 * 1000;
async function climaActual(forzar = false) {
  const guardado = leer(K_CLIMA);
  if (guardado && !forzar && Date.now() - Date.parse(guardado.obtenido) < MAX_EDAD_MS) {
    return { ...guardado, desactualizado: false };
  }
  try {
    const dias = await obtenerClima(UBICACION);
    const nuevo = { dias, obtenido: new Date().toISOString() };
    escribir(K_CLIMA, nuevo);
    return { ...nuevo, desactualizado: false };
  } catch {
    return guardado ? { ...guardado, desactualizado: true } : null;
  }
}

// ---------- Estado ----------
let plantas = cargarPlantas();
let clima = null;
let cargandoClima = true;
let estados = [];
let seleccion = null;
let abierta = null;
let vista = "cuarto";
let ajustes = leer(K_AJUSTES); // { gistId, token, urlCalendario? }
let estadoAvisos = null;
let ultimaPublicacion = null;

function recalcular() {
  estados = calcularEstados(plantas, clima?.dias ?? []);
}
function guardarPlantas() {
  escribir(K_PLANTAS, plantas);
}
function cambiarPlantas(fn) {
  plantas = fn(plantas);
  guardarPlantas();
  recalcular();
  pintar();
  publicarCalendario();
}

// ---------- Calendario de avisos (.ics en un Gist) ----------
function construirIcs() {
  const ahora = new Date();
  const manana = new Date();
  manana.setDate(manana.getDate() + 1);
  const porDia = new Map();
  for (const e of estados) {
    if (!e.riego.proximoRiego) continue;
    let dia = e.riego.proximoRiego;
    const [y, m, d] = dia.split("-").map(Number);
    if (new Date(y, m - 1, d, 10, 0, 0) <= ahora) dia = isoLocal(manana);
    porDia.set(dia, [...(porDia.get(dia) ?? []), e.planta.nombre]);
  }
  const estampa = new Date().toISOString().replace(/[-:]/g, "").replace(/\.\d+/, "");
  const lineas = [
    "BEGIN:VCALENDAR", "VERSION:2.0", "PRODID:-//Plantas//ES", "CALSCALE:GREGORIAN",
    "X-WR-CALNAME:Riego de plantas", "REFRESH-INTERVAL;VALUE=DURATION:PT1H", "X-PUBLISHED-TTL:PT1H",
  ];
  for (const [dia, nombres] of [...porDia].sort()) {
    const f = dia.replace(/-/g, "");
    const titulo = nombres.length === 1 ? `Toca regar: ${nombres[0]}` : `Toca regar ${nombres.length} plantas`;
    lineas.push(
      "BEGIN:VEVENT", `UID:riego-${f}@plantas`, `DTSTAMP:${estampa}`,
      `DTSTART:${f}T100000`, `DTEND:${f}T101500`,
      `SUMMARY:${titulo}`, `DESCRIPTION:${nombres.join(", ")}`,
      "BEGIN:VALARM", "ACTION:DISPLAY", `DESCRIPTION:${titulo}`, "TRIGGER:PT0S", "END:VALARM",
      "END:VEVENT",
    );
  }
  lineas.push("END:VCALENDAR");
  return lineas.join("\r\n") + "\r\n";
}

function agendaPush() {
  return estados.map((e) => ({ nombre: e.planta.nombre, proximo: e.riego.proximoRiego, estado: e.riego.estado }));
}

// Publica en el Gist: datos.json (suscripción push + próximos riegos, lo lee el envío diario) y riegos.ics.
async function publicarCalendario() {
  if (!ajustes?.gistId || !ajustes?.token || !estados.length) return;
  const ics = construirIcs();
  const agenda = agendaPush();
  const clave = ajustes.gistId + JSON.stringify(ajustes.suscripcion ?? null) + JSON.stringify(agenda) + ics.replace(/DTSTAMP:\S+/g, "");
  if (clave === ultimaPublicacion) return;
  ultimaPublicacion = clave;
  const datos = JSON.stringify({ actualizado: new Date().toISOString(), suscripcion: ajustes.suscripcion ?? null, plantas: agenda });
  try {
    const r = await fetch(`https://api.github.com/gists/${encodeURIComponent(ajustes.gistId)}`, {
      method: "PATCH",
      headers: {
        Authorization: `Bearer ${ajustes.token}`,
        Accept: "application/vnd.github+json",
        "Content-Type": "application/json",
      },
      body: JSON.stringify({ files: { "riegos.ics": { content: ics }, "datos.json": { content: datos } } }),
    });
    if (r.ok) {
      const j = await r.json();
      const usuario = j.owner?.login;
      if (usuario) {
        ajustes = { ...ajustes, urlCalendario: `https://gist.githubusercontent.com/${usuario}/${ajustes.gistId}/raw/riegos.ics` };
        escribir(K_AJUSTES, ajustes);
      }
      estadoAvisos = `Publicado ${new Date().toLocaleTimeString("es-ES")}`;
    } else {
      ultimaPublicacion = null;
      estadoAvisos = r.status === 401 ? "Token no válido (401)" : r.status === 404 ? "Gist no encontrado o token sin permiso de gist (404)" : `Error de GitHub (${r.status})`;
    }
  } catch {
    ultimaPublicacion = null;
    estadoAvisos = "Sin conexión";
  }
  if (vista === "ajustes") pintarAjustes();
}

function claveABytes(b64) {
  const pad = "=".repeat((4 - (b64.length % 4)) % 4);
  const raw = atob((b64 + pad).replace(/-/g, "+").replace(/_/g, "/"));
  return Uint8Array.from(raw, (c) => c.charCodeAt(0));
}
const instalada = () => navigator.standalone === true || window.matchMedia("(display-mode: standalone)").matches;

// ---------- Escena 3D ----------
function datosEscena() {
  const v = CUARTO.ventanas[0];
  const oscuro = prefiereOscuro();
  const tm = oscuro ? TEMAS.oscuro : TEMAS.claro;
  return {
    cuarto: {
      w: CUARTO.ancho, d: CUARTO.fondo, h: CUARTO.alto,
      ventana: { x0: v.centroX - v.ancho / 2, x1: v.centroX + v.ancho / 2, y0: v.alfeizar, y1: v.alfeizar + v.alto },
    },
    tema: { oscuro, fondo: tm.escenario, cuarto: tm.cuarto, remate: tm.remate, acento: tm.acento, atrasada: tm.atrasada, hoy: tm.hoy },
    plantas: estados.map((e) => {
      const v3 = PLANTAS_3D[e.planta.id] ?? PLANTA_3D_DEFECTO;
      return {
        id: e.planta.id, forma: v3.forma, color: v3.color, x: e.planta.x, z: e.planta.y,
        base: v3.base, alto: v3.alto, pared: v3.pared ?? null, estado: e.riego.estado,
      };
    }),
    seleccion,
  };
}
function enviarEscena() {
  if (typeof window.recibir === "function") window.recibir(datosEscena());
}
window.addEventListener("escena", (ev) => {
  const msg = ev.detail;
  if (msg.tipo === "tocar") {
    seleccion = msg.id ?? null;
    pintarTarjetaCuarto();
    enviarEscena();
  }
});

// ---------- Vistas ----------
function pastilla(estado) {
  return `<span class="pastilla" style="color:var(--${estado});border-color:var(--${estado})">${ETIQUETA_ESTADO[estado]}</span>`;
}
function textoProximo(riego) {
  if (riego.diasRestantes === null) return "Sin riego registrado";
  return riego.diasRestantes < 0 ? `Tocaba ${textoDias(riego.diasRestantes)}` : `Regar ${textoDias(riego.diasRestantes)}`;
}

function pintarTarjetaCuarto() {
  const cont = $("tarjeta");
  const e = estados.find((x) => x.planta.id === seleccion);
  $("pista").hidden = !!e;
  if (!e) { cont.hidden = true; return; }
  const { riego, planta } = e;
  const ultimo = planta.ultimoRiego ? `${fechaLegible(planta.ultimoRiego)} (${textoDias(Math.round((Date.parse(planta.ultimoRiego) - Date.parse(isoLocal())) / 86400000))})` : "sin registrar";
  const regadaHoy = planta.ultimoRiego === isoLocal();
  cont.hidden = false;
  cont.innerHTML = `
    <div class="fila"><div><div class="nombre">${esc(planta.nombre)}</div>
      <div class="tenue">Último riego: ${ultimo}</div>
      <div class="tenue">${riego.proximoRiego ? `Próximo: ${fechaLegible(riego.proximoRiego)} (${textoDias(riego.diasRestantes)})` : "Próximo: indica el último riego"}</div>
    </div>${pastilla(riego.estado)}</div>
    <div class="botones">
      <button class="principal" data-act="regar" data-id="${esc(planta.id)}" ${regadaHoy ? "disabled" : ""}>${regadaHoy ? "Regada hoy" : "Marcar como regada"}</button>
      <button class="sec" data-act="ficha" data-id="${esc(planta.id)}">Detalle</button>
      <button class="sec" data-act="cerrar">Cerrar</button>
    </div>`;
}

function pintarRiegos() {
  const hoy = clima?.dias.find((d) => d.fecha === isoLocal());
  const pend = estados.filter((e) => e.riego.estado === "atrasada" || e.riego.estado === "hoy").length;
  const cab = `
    <h1>Plantas</h1>
    <div class="tenue">${pend === 0 ? "Nada que regar hoy" : `${pend} por regar hoy`}</div>
    <div class="clima">${hoy
      ? `<div><small>Bormujos</small><b>${Math.round(hoy.tempMin)}–${Math.round(hoy.tempMax)}°</b></div>
         <div><small>Humedad</small><b>${Math.round(hoy.humedadMedia)} %</b></div>
         <div><small>ET₀</small><b>${num(hoy.et0)} mm</b></div>
         <div><small>Nubes</small><b>${Math.round(hoy.nubosidad)} %</b></div>`
      : `<span class="tenue">${cargandoClima ? "Cargando clima…" : "Sin datos de clima."}</span>`}</div>
    ${clima?.desactualizado ? '<p class="aviso">Sin conexión: clima de la última consulta.</p>' : ""}
    <button class="enlace" data-act="refrescar">Actualizar clima</button>`;
  const items = estados.map((e) => {
    const { riego, planta } = e;
    const consumido = riego.diasRestantes === null ? 0 : Math.min(1, Math.max(0, 1 - riego.diasRestantes / riego.intervaloDias));
    const regadaHoy = planta.ultimoRiego === isoLocal();
    return `<div class="tarjeta" data-act="ficha" data-id="${esc(planta.id)}">
      <div class="fila"><div><div class="nombre">${esc(planta.nombre)}</div>
        <div class="tenue">${textoProximo(riego)} · cada ${num(riego.intervaloDias)} d</div></div>${pastilla(riego.estado)}</div>
      ${riego.diasRestantes !== null ? `<div class="pistab"><div style="width:${(1 - consumido) * 100}%;background:var(--${riego.estado})"></div></div>` : ""}
      ${riego.estado !== "sin_datos" ? `<button class="principal" data-act="regar" data-id="${esc(planta.id)}" ${regadaHoy ? "disabled" : ""}>${regadaHoy ? "Regada hoy" : "Marcar como regada"}</button>` : ""}
    </div>`;
  });
  $("v-riegos").innerHTML = cab + items.join("");
}

function dato(a, b, fuerte) {
  return `<div class="dato ${fuerte ? "fuerte" : ""}"><span>${a}</span><span>${b}</span></div>`;
}
function pintarFicha() {
  const e = estados.find((x) => x.planta.id === abierta);
  if (!e) return;
  const { riego, luz, especie, valoracionLuz, planta } = e;
  const historial = [...planta.historialRiegos].reverse();
  const hoy = isoLocal();
  const estadoLuz = valoracionLuz.estado === "insuficiente" ? "Por debajo del mínimo de la especie"
    : valoracionLuz.estado === "justa" ? "Suficiente, por debajo del ideal" : "Adecuada";
  const opciones = [["Hoy", 0], ["Ayer", 1], ["Hace 3 días", 3], ["Hace 1 semana", 7]].map(([t, d]) => {
    const f = haceDias(d);
    const hecho = planta.historialRiegos.includes(f);
    return `<button class="${d === 0 && !hecho ? "principal" : "sec"}" style="width:auto" data-act="regar-fecha" data-id="${esc(planta.id)}" data-fecha="${f}" ${hecho ? "disabled" : ""}>${t}</button>`;
  }).join("");
  const hist = historial.length === 0 ? '<span class="tenue">Sin riegos registrados.</span>'
    : historial.slice(0, 12).map((f, i) => {
        const ant = historial[i + 1];
        const sep = ant ? Math.round((Date.parse(f) - Date.parse(ant)) / 86400000) : null;
        return dato(f === hoy ? "Hoy" : fechaLegible(f), sep !== null ? `${sep} d después` : "");
      }).join("");
  $("v-ficha").innerHTML = `
    <button class="volver" data-act="volver">‹ Plantas</button>
    <h1 style="font-size:30px">${esc(planta.nombre)}</h1>
    <div style="color:var(--${riego.estado});font-weight:600;margin-bottom:12px">${ETIQUETA_ESTADO[riego.estado]}${riego.proximoRiego ? ` · próximo riego ${fechaLegible(riego.proximoRiego)} (${textoDias(riego.diasRestantes)})` : ""}</div>
    <div class="seccion"><h2>Registrar riego</h2><div class="opciones">${opciones}</div>
      ${historial.length ? `<button class="enlace" data-act="deshacer" data-id="${esc(planta.id)}">Deshacer último riego (${fechaLegible(historial[0])})</button>` : ""}</div>
    <div class="seccion"><h2>Cómo se calcula el intervalo</h2>
      ${riego.fijo ? `<p class="tenue">Intervalo fijado a mano: no depende de la época, el clima ni la luz.</p>` : `${dato("Base de la especie en esta época", `${num(riego.base)} días`)}
      ${dato("Clima de los últimos días", `× ${num(riego.fClima, 2)}`)}
      ${dato("Luz que recibe", `× ${num(riego.fLuz, 2)}`)}
      ${dato("Tamaño de maceta", `× ${num(riego.fMaceta, 2)}`)}`}
      ${dato("Intervalo", `${num(riego.intervaloDias)} días`, true)}
      <p class="tenue">Señal de sed: ${esc(especie["señalSed"])}. Comprueba el sustrato antes de regar.</p></div>
    <div class="seccion"><h2>Luz hoy</h2>
      ${dato("Luz diaria (DLI)", `${num(luz.dli)} mol/m²`, true)}
      ${dato("Rango de la especie", `${num(especie.dliMin)}–${num(especie.dliIdeal)}`)}
      ${dato("Nivel", ETIQUETA_LUZ[e.nivel])}
      ${dato("Máximo estimado", `${Math.round(luz.luxMediodia).toLocaleString("es-ES")} lux`)}
      ${dato("Sol directo sobre la planta", `${num(luz.horasSolEnPunto)} h`)}
      <p class="tenue" ${valoracionLuz.estado === "insuficiente" ? 'style="color:var(--atrasada)"' : ""}>${estadoLuz}.</p></div>
    <div class="seccion"><h2>Historial</h2>${hist}</div>`;
}

function pintarAjustes() {
  const a = ajustes ?? { gistId: "", token: "", vapid: "" };
  const permiso = "Notification" in window ? Notification.permission : "no disponible";
  const activa = !!ajustes?.suscripcion && permiso === "granted";
  $("v-ajustes").innerHTML = `
    <h1>Avisos</h1>
    <div class="seccion"><h2>Conexión con GitHub</h2>
      <p class="tenue">Un Gist guarda tus próximos riegos y la suscripción de este iPhone. Un envío diario en GitHub Actions lee el Gist y manda la notificación a las 10:00. Pasos en la guía <code>NOTIFICACIONES.md</code>.</p>
      <label>ID del Gist</label><input id="in-gist" autocapitalize="off" autocorrect="off" value="${esc(a.gistId)}">
      <label>Token de GitHub (permiso gist)</label><input id="in-token" type="password" autocapitalize="off" autocorrect="off" value="${esc(a.token)}">
      <label>Clave pública VAPID</label><input id="in-vapid" autocapitalize="off" autocorrect="off" value="${esc(a.vapid ?? "")}">
      <p><button class="principal" data-act="guardar-avisos">Guardar y publicar</button></p>
      ${ajustes ? '<button class="enlace" data-act="quitar-avisos" style="color:var(--atrasada)">Desactivar todo</button>' : ""}
    </div>
    <div class="seccion"><h2>Notificaciones</h2>
      <div class="dato"><span>Instalada en pantalla de inicio</span><span>${instalada() ? "Sí" : "No"}</span></div>
      <div class="dato"><span>Permiso</span><span>${esc({ granted: "Concedido", denied: "Denegado", default: "Sin pedir" }[permiso] ?? permiso)}</span></div>
      <div class="dato"><span>Suscripción</span><span>${activa ? "Activa" : "No"}</span></div>
      <p><button class="principal" data-act="activar-push">${activa ? "Reactivar notificaciones" : "Activar notificaciones"}</button></p>
      ${instalada() ? "" : '<p class="aviso">Las notificaciones solo funcionan desde la app instalada (Compartir > Añadir a pantalla de inicio).</p>'}
    </div>
    ${estadoAvisos ? `<div class="estado">${esc(estadoAvisos)}</div>` : ""}
    ${ajustes?.urlCalendario ? `<div class="seccion"><h2>Alternativa: calendario</h2><p class="tenue">Suscripción en el Calendario del iPhone (Ajustes > Calendario > Cuentas > Añadir cuenta > Otra > Añadir calendario suscrito):</p><p><code id="url-cal">${esc(ajustes.urlCalendario)}</code></p><button class="sec" data-act="copiar-url">Copiar URL</button></div>` : ""}
    <div class="seccion"><h2>Copia de seguridad</h2>
      <p class="tenue">Los riegos se guardan en este dispositivo. Copia los datos para conservarlos o moverlos a otro.</p>
      <button class="sec" data-act="exportar">Copiar datos</button>
      <label>Pegar datos para importar</label><textarea id="in-datos"></textarea>
      <p><button class="sec" data-act="importar">Importar</button></p>
      <div id="estado-copia" class="estado"></div>
    </div>`;
}

function pintar() {
  const ficha = !!abierta;
  $("v-cuarto").hidden = ficha || vista !== "cuarto";
  $("v-riegos").hidden = ficha || vista !== "riegos";
  $("v-ajustes").hidden = ficha || vista !== "ajustes";
  $("v-ficha").hidden = !ficha;
  document.querySelectorAll("#barra button").forEach((b) => b.classList.toggle("activa", b.dataset.vista === vista));
  if (ficha) pintarFicha();
  else if (vista === "riegos") pintarRiegos();
  else if (vista === "ajustes") pintarAjustes();
  pintarTarjetaCuarto();
  enviarEscena();
  if (!ficha && vista === "cuarto") setTimeout(() => window.dispatchEvent(new Event("resize")), 0);
}

// ---------- Eventos ----------
document.addEventListener("click", async (ev) => {
  const bt = ev.target.closest("[data-vista]");
  if (bt) { vista = bt.dataset.vista; abierta = null; pintar(); return; }
  const el = ev.target.closest("[data-act]");
  if (!el) return;
  const { act, id, fecha } = el.dataset;
  if (act === "ficha") { abierta = id; pintar(); }
  else if (act === "volver") { abierta = null; pintar(); }
  else if (act === "cerrar") { seleccion = null; pintarTarjetaCuarto(); enviarEscena(); }
  else if (act === "regar") { ev.stopPropagation(); cambiarPlantas((p) => registrarRiego(p, id, isoLocal())); }
  else if (act === "regar-fecha") cambiarPlantas((p) => registrarRiego(p, id, fecha));
  else if (act === "deshacer") cambiarPlantas((p) => deshacerUltimoRiego(p, id));
  else if (act === "refrescar") await refrescarClima(true);
  else if (act === "guardar-avisos") {
    const gistId = $("in-gist").value.trim(), token = $("in-token").value.trim(), vapid = $("in-vapid").value.trim();
    if (!gistId || !token) { estadoAvisos = "Falta el ID o el token"; pintarAjustes(); return; }
    ajustes = { ...(ajustes ?? {}), gistId, token, vapid };
    escribir(K_AJUSTES, ajustes);
    ultimaPublicacion = null;
    estadoAvisos = "Publicando...";
    pintarAjustes();
    publicarCalendario();
  } else if (act === "activar-push") {
    if (!ajustes?.gistId || !ajustes?.vapid) { estadoAvisos = "Guarda antes el Gist, el token y la clave VAPID"; pintarAjustes(); return; }
    if (!("PushManager" in window) || !("Notification" in window)) {
      estadoAvisos = "Este navegador no admite notificaciones. Instala la app en la pantalla de inicio."; pintarAjustes(); return;
    }
    try {
      const permiso = await Notification.requestPermission();
      if (permiso !== "granted") { estadoAvisos = "Permiso denegado. Actívalo en Ajustes del iPhone > Notificaciones > Plantas."; pintarAjustes(); return; }
      const reg = await navigator.serviceWorker.ready;
      const previa = await reg.pushManager.getSubscription();
      if (previa) await previa.unsubscribe();
      const sub = await reg.pushManager.subscribe({ userVisibleOnly: true, applicationServerKey: claveABytes(ajustes.vapid) });
      ajustes = { ...ajustes, suscripcion: sub.toJSON() };
      escribir(K_AJUSTES, ajustes);
      ultimaPublicacion = null;
      estadoAvisos = "Notificaciones activadas. Publicando...";
      pintarAjustes();
      publicarCalendario();
    } catch (err) {
      estadoAvisos = "Error: " + (err && err.message ? err.message : err);
      pintarAjustes();
    }
  } else if (act === "quitar-avisos") {
    ajustes = null;
    try { localStorage.removeItem(K_AJUSTES); } catch {}
    estadoAvisos = "Desactivado";
    pintarAjustes();
  } else if (act === "copiar-url") {
    try { await navigator.clipboard.writeText(ajustes.urlCalendario); estadoAvisos = "URL copiada"; } catch { estadoAvisos = "No se pudo copiar"; }
    pintarAjustes();
  } else if (act === "exportar") {
    const txt = JSON.stringify(plantas);
    let msg;
    try { await navigator.clipboard.writeText(txt); msg = "Datos copiados al portapapeles"; } catch { msg = "No se pudo copiar"; }
    $("estado-copia").textContent = msg;
  } else if (act === "importar") {
    try {
      const datos = JSON.parse($("in-datos").value);
      if (!Array.isArray(datos) || !datos.every((p) => p.id && Array.isArray(p.historialRiegos))) throw new Error();
      cambiarPlantas(() => datos);
      $("estado-copia")?.replaceChildren("Datos importados");
    } catch {
      $("estado-copia").textContent = "Datos no válidos";
    }
  }
});

async function refrescarClima(forzar) {
  cargandoClima = true;
  if (vista === "riegos") pintarRiegos();
  clima = await climaActual(forzar);
  cargandoClima = false;
  recalcular();
  pintar();
  publicarCalendario();
}

document.addEventListener("visibilitychange", () => {
  if (document.visibilityState === "visible") refrescarClima(false);
});
window.matchMedia("(prefers-color-scheme: dark)").addEventListener?.("change", () => enviarEscena());

// ---------- Inicio ----------
recalcular();
pintar();
refrescarClima(false);
if ("serviceWorker" in navigator) navigator.serviceWorker.register("sw.js").catch(() => {});
