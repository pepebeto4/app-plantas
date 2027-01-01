// Textos y cálculos de las pantallas: titulares, previsión de riegos y viaje. Sin interfaz.
import type { EstadoPlanta } from "./calculo";
import { aFechaNucleo } from "./fechas";

const DIA = 86400000;
const NUM = ["cero", "una", "dos", "tres", "cuatro", "cinco", "seis"];
const DIAS = ["domingo", "lunes", "martes", "miércoles", "jueves", "viernes", "sábado"];
const DIAS_CORTOS = ["dom", "lun", "mar", "mié", "jue", "vie", "sáb"];
export const MESES = ["enero", "febrero", "marzo", "abril", "mayo", "junio", "julio", "agosto", "septiembre", "octubre", "noviembre", "diciembre"];
const MESES_CORTOS = ["ene", "feb", "mar", "abr", "may", "jun", "jul", "ago", "sep", "oct", "nov", "dic"];

export const sumar = (iso: string, n: number) => new Date(aFechaNucleo(iso).getTime() + n * DIA).toISOString().slice(0, 10);
export const distancia = (a: string, b: string) => Math.round((aFechaNucleo(b).getTime() - aFechaNucleo(a).getTime()) / DIA);
export const diaDe = (iso: string) => Number(iso.slice(8, 10));
export const mesDe = (iso: string) => Number(iso.slice(5, 7)) - 1;
export const diaMes = (iso: string) => `${diaDe(iso)} de ${MESES[mesDe(iso)]}`;
export const diaMesCorto = (iso: string) => `${diaDe(iso)} ${MESES_CORTOS[mesDe(iso)]}`;
export const semanaCorta = (iso: string) => `${DIAS_CORTOS[aFechaNucleo(iso).getUTCDay()]} ${diaDe(iso)}`;
const mayus = (s: string) => s.charAt(0).toUpperCase() + s.slice(1);

// Nombre corto y con artículo de cada planta
const FICHA_NOMBRE: Record<string, { corto: string; el: string; al: string; del: string }> = {
  espatifilo: { corto: "Espatifilo", el: "el espatifilo", al: "al espatifilo", del: "del espatifilo" },
  monstera: { corto: "Monstera", el: "la monstera", al: "a la monstera", del: "de la monstera" },
  poto: { corto: "Poto", el: "el poto", al: "al poto", del: "del poto" },
  "poto-balda": { corto: "Poto pequeño", el: "el poto pequeño", al: "al poto pequeño", del: "del poto pequeño" },
  areca: { corto: "Areca", el: "la areca", al: "a la areca", del: "de la areca" },
  lengua: { corto: "Lengua", el: "la lengua", al: "a la lengua", del: "de la lengua" },
};
export const nombres = (id: string) => FICHA_NOMBRE[id] ?? { corto: id, el: id, al: `a ${id}`, del: `de ${id}` };

const toca = (e: EstadoPlanta) => e.riego.diasRestantes !== null && e.riego.diasRestantes <= 0;
export const intervalo = (e: EstadoPlanta) => Math.max(1, Math.round(e.riego.intervaloDias));

// La siguiente que beberá, sin contar las que ya tocan
function siguiente(estados: EstadoPlanta[]): EstadoPlanta | null {
  const l = estados.filter((e) => (e.riego.diasRestantes ?? 0) > 0);
  return l.length ? l.reduce((a, b) => ((b.riego.diasRestantes as number) < (a.riego.diasRestantes as number) ? b : a)) : null;
}
const enDias = (n: number) => (n === 1 ? "Mañana." : `En ${n} días.`);

export function titularCuarto(estados: EstadoPlanta[], noche: boolean): [string, string] {
  const n = estados.filter(toca).length;
  const sig = siguiente(estados);
  if (!n && !sig) return ["Cuéntame.", "Toca una planta y apunta su último riego."];
  if (!n && sig) return [noche ? "Todas duermen." : "Hoy no bebe nadie.", `La próxima, ${nombres(sig.planta.id).el.replace(/^(el|la) /, "")}. ${enDias(sig.riego.diasRestantes as number)}`];
  if (n === estados.length) return ["Hoy beben todas.", "Coge la regadera."];
  const resto = estados.length - n;
  return [n === 1 ? "Hoy bebe una." : `Hoy beben ${NUM[n] ?? n}.`, resto === 1 ? "La otra, tranquila." : `Las otras ${NUM[resto] ?? resto}, tranquilas.`];
}

export function titularRiegos(estados: EstadoPlanta[], hoy: string): [string, string] {
  const n = estados.filter(toca).length;
  const sig = siguiente(estados);
  const d = sig?.riego.diasRestantes ?? null;
  const cuando = !sig || d === null ? "" : d === 1 ? "mañana" : d <= 6 ? `el ${DIAS[aFechaNucleo(sumar(hoy, d)).getUTCDay()]}` : `el ${diaMes(sumar(hoy, d))}`;
  if (!n && !sig) return ["Sin apuntar.", "Dime cuándo bebió cada una."];
  if (!n) return ["Nada que regar.", `Hasta ${cuando}, descansa.`];
  return [n === 1 ? "Toca regar una." : `Toca regar ${NUM[n] ?? n}.`, sig ? `Y ninguna más hasta ${cuando}.` : "Y ya está."];
}

export const agua = (e: EstadoPlanta) =>
  e.riego.diasRestantes === null ? 0 : Math.min(1, Math.max(0, e.riego.diasRestantes / intervalo(e)));

export function fraseAgua(e: EstadoPlanta, hoy: string): string {
  const { ultimoRiego } = e.planta;
  const d = e.riego.diasRestantes;
  if (!ultimoRiego || d === null) return "Aún no sé cuándo bebió.";
  const h = distancia(ultimoRiego, hoy);
  const bebio = h <= 0 ? "Bebió hoy." : h === 1 ? "Bebió ayer." : `Bebió hace ${h} días.`;
  const a = agua(e);
  return `${bebio} ${e.riego.aplazado && d > 0 ? "Aplazado: tierra húmeda." : d < 0 ? "Tiene sed." : d === 0 ? "Ya le toca." : a >= 0.9 ? "Va llena." : a >= 0.65 ? "Le quedan tres cuartos." : a >= 0.4 ? "Va por la mitad." : a >= 0.15 ? "Le queda un cuarto." : "Está en las últimas."}`;
}

export function porQue(e: EstadoPlanta): string {
  const r = e.riego;
  const extra = r.ajuste ? `\n\nTierra aún húmeda varias veces: + ${r.ajuste} ${r.ajuste === 1 ? "día" : "días"}.` : "";
  const x = (n: number) => n.toFixed(2).replace(".", ",");
  if (r.fijoPlanta) return `Lo has fijado tú. No cambia con la época, el clima ni la luz.${extra}\n\nSeñal de sed: ${e.especie.señalSed.toLowerCase()}.`;
  if (r.fijo) return `Es fijo para esta especie. No cambia con la época, el clima ni la luz.${extra}\n\nSeñal de sed: ${e.especie.señalSed.toLowerCase()}.`;
  return `En esta época le tocan ${r.base.toFixed(1).replace(".", ",")} días.\n\nClima de Bormujos: × ${x(r.fClima)}\nLuz que recibe: × ${x(r.fLuz)}\nTamaño de la maceta: × ${x(r.fMaceta)}${extra}\n\nSeñal de sed: ${e.especie.señalSed.toLowerCase()}.`;
}

// ---------- calendario
export interface MesRiegos {
  titulo: string;
  resumen: string;
  huecos: number; // casillas vacías antes del día 1 (semana desde el lunes)
  dias: { iso: string; ids: string[] }[];
}

// Riegos previstos entre dos fechas (incluidas), contando desde hoy. Los atrasados caen hoy.
export function previstos(estados: EstadoPlanta[], hoy: string, desde: string, hasta: string): { iso: string; id: string }[] {
  const salida: { iso: string; id: string }[] = [];
  for (const e of estados) {
    if (!e.riego.proximoRiego) continue;
    for (let f = e.riego.proximoRiego < hoy ? hoy : e.riego.proximoRiego; f <= hasta; f = sumar(f, intervalo(e))) if (f >= desde) salida.push({ iso: f, id: e.planta.id });
  }
  return salida.sort((a, b) => (a.iso < b.iso ? -1 : a.iso > b.iso ? 1 : 0));
}

// En los últimos días del mes se abre ya el siguiente
export function mesInicial(hoy: string): string {
  const fin = new Date(Date.UTC(Number(hoy.slice(0, 4)), mesDe(hoy) + 1, 0)).getUTCDate();
  return fin - diaDe(hoy) < 5 ? sumar(hoy.slice(0, 8) + "01", 32).slice(0, 7) : hoy.slice(0, 7);
}
export const otroMes = (mes: string, n: number) => new Date(Date.UTC(Number(mes.slice(0, 4)), Number(mes.slice(5, 7)) - 1 + n, 1, 12)).toISOString().slice(0, 7);

export function mesRiegos(estados: EstadoPlanta[], hoy: string, mes: string): MesRiegos {
  const uno = `${mes}-01`;
  const fin = sumar(`${otroMes(mes, 1)}-01`, -1);
  const lista = previstos(estados, hoy, uno, fin);
  for (const e of estados) for (const f of e.planta.historialRiegos) if (f.startsWith(mes) && !lista.some((x) => x.iso === f && x.id === e.planta.id)) lista.push({ iso: f, id: e.planta.id });
  const dias = Array.from({ length: diaDe(fin) }, (_, i) => {
    const iso = sumar(uno, i);
    return { iso, ids: estados.map((e) => e.planta.id).filter((id) => lista.some((x) => x.iso === iso && x.id === id)) };
  });
  const total = dias.reduce((s, d) => s + d.ids.length, 0);
  const pico = dias.reduce((a, b) => (b.ids.length > a.ids.length ? b : a), dias[0]);
  const n = pico.ids.length;
  const fiesta = n >= estados.length ? "bebe la casa entera" : n * 2 >= estados.length ? "bebe media casa" : `beben ${NUM[n] ?? n}`;
  return {
    titulo: `${mayus(MESES[mesDe(uno)])}, regado.`,
    resumen: total === 0 ? "Ningún riego apuntado." : `${total} ${total === 1 ? "riego" : "riegos"}.${n >= 2 ? ` El ${diaDe(pico.iso)} ${fiesta}.` : ""}`,
    huecos: (aFechaNucleo(uno).getUTCDay() + 6) % 7,
    dias,
  };
}

// ---------- me voy de viaje
export interface Viaje { ida: string; vuelta: string }
export interface PlanViaje {
  vispera: string; // día en que se riegan todas antes de salir
  dias: number;
  plantas: { id: string; hasta: string; llega: boolean; parte: number }[];
  visitas: { iso: string; ids: string[] }[];
}

export function planViaje(estados: EstadoPlanta[], v: Viaje, hoy: string): PlanViaje {
  const antes = sumar(v.ida, -1);
  const vispera = antes < hoy ? hoy : antes;
  const dias = Math.max(1, distancia(vispera, v.vuelta));
  const plantas = estados
    .map((e) => ({ id: e.planta.id, n: intervalo(e) }))
    .sort((a, b) => a.n - b.n)
    .map(({ id, n }) => ({ id, n, hasta: sumar(vispera, n), llega: n >= dias, parte: Math.min(1, n / dias) }));
  // Cada visita va el día que se seca la primera y riega todas las que no llegarían a la vuelta
  const seca = new Map(plantas.map((p) => [p.id, p.hasta]));
  const visitas: PlanViaje["visitas"] = [];
  for (let i = 0; i < 60; i++) {
    const faltan = plantas.filter((p) => (seca.get(p.id) as string) < v.vuelta);
    if (!faltan.length) break;
    const iso = faltan.map((p) => seca.get(p.id) as string).sort()[0];
    visitas.push({ iso, ids: faltan.map((p) => p.id) });
    for (const p of faltan) seca.set(p.id, sumar(iso, p.n));
  }
  return { vispera, dias, plantas: plantas.map(({ id, hasta, llega, parte }) => ({ id, hasta, llega, parte })), visitas };
}

const unir = (l: string[]) => (l.length < 2 ? l.join("") : `${l.slice(0, -1).join(", ")} y ${l[l.length - 1]}`);

export function textoFechas(v: Viaje): string {
  return mesDe(v.ida) === mesDe(v.vuelta) && v.ida.slice(0, 4) === v.vuelta.slice(0, 4) ? `Del ${diaDe(v.ida)} al ${diaMes(v.vuelta)}.` : `Del ${diaMes(v.ida)} al ${diaMes(v.vuelta)}.`;
}

export function textoViaje(p: PlanViaje, viaje: Viaje): { titulo: string; detalle: string; planta: string } {
  const libres = p.plantas.filter((x) => !p.visitas.some((v) => v.ids.includes(x.id)));
  const planta = (libres.length ? libres : p.plantas)[(libres.length ? libres : p.plantas).length - 1]?.id ?? "lengua";
  if (!p.visitas.length) return { titulo: "Llegan todas solas.", detalle: `Riégalas el ${diaDe(p.vispera)} y vete tranquilo.`, planta };
  const unMes = p.visitas.every((v) => mesDe(v.iso) === mesDe(viaje.ida));
  const fechas = p.visitas.map((v) => (unMes ? String(diaDe(v.iso)) : diaMesCorto(v.iso)));
  const titulo =
    fechas.length === 1 ? `Con una visita el ${fechas[0]}, llegan todas.` : fechas.length <= 3 ? `Con visitas el ${unir(fechas)}, llegan todas.` : `Con ${NUM[fechas.length] ?? fechas.length} visitas, llegan todas.`;
  const n = p.plantas.length - libres.length;
  const detalle =
    libres.length === 0 ? (p.visitas.length > 1 ? "Qué regar cada día va en las instrucciones." : "Que riegue las seis.") : libres.length <= 2 ? `Que riegue ${NUM[n] ?? n}. ${mayus(unir(libres.map((x) => nombres(x.id).el)))}, ni ${libres.length > 1 ? "tocarlas" : libres[0].id === "lengua" || libres[0].id === "monstera" || libres[0].id === "areca" ? "tocarla" : "tocarlo"}.` : p.visitas.length > 1 ? "Qué regar cada día va en las instrucciones." : `Que riegue ${unir(p.visitas[0].ids.map((id) => nombres(id).el))}.`;
  return { titulo, detalle, planta };
}

export function mensajeViaje(p: PlanViaje, v: Viaje): string {
  const lineas = [`Estoy fuera ${textoFechas(v).charAt(0).toLowerCase()}${textoFechas(v).slice(1)} ¿Me riegas las plantas?`, ""];
  if (!p.visitas.length) lineas.push("Al final no hace falta: aguantan todas hasta que vuelva.");
  for (const x of p.visitas) lineas.push(`${mayus(DIAS[aFechaNucleo(x.iso).getUTCDay()])} ${diaMes(x.iso)}: ${unir(x.ids.map((id) => nombres(id).el))}.`);
  const libres = p.plantas.filter((q) => !p.visitas.some((x) => x.ids.includes(q.id)));
  if (p.visitas.length && libres.length) lineas.push("", `No riegues ${unir(libres.map((x) => nombres(x.id).el))}: ${libres.length > 1 ? "aguantan" : "aguanta"} hasta que vuelva.`);
  if (p.visitas.length) lineas.push("", "Despacio, hasta que salga agua por abajo.");
  return lineas.join("\n");
}

// ---------- tierra aún húmeda
export function textoHumeda(antes: EstadoPlanta, ajusteNuevo: number, hoy: string, aplaza: number): string {
  const vuelve = `Espera un poco. Vuelve a tocar el ${diaMes(sumar(hoy, aplaza))}.`;
  return ajusteNuevo > antes.riego.ajuste ? `${vuelve}\n\nNo es la primera vez, así que desde ahora le tocará cada ${intervalo(antes) + ajusteNuevo - antes.riego.ajuste} días.` : `${vuelve} Si se repite, alargaré su ritmo.`;
}
