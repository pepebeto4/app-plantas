// Paletas del widget. Cada día sale una distinta, en orden aleatorio pero fijo para esa fecha.
// Sin dependencias de React Native: se puede probar en Node.

export interface Paleta {
  nombre: string;
  fondo1: string; // degradado arriba-izquierda
  fondo2: string; // degradado abajo-derecha
  rojo: string; // hoy o atrasada
  amarillo: string; // faltan 1 o 2 días
  etiqueta: string; // texto pequeño sobre el número
  nombrePlanta: string;
  secundario: string; // subtítulos y "bien" en el 4×2
  botonFondo: string;
  botonTexto: string;
  pista: string; // fondo de la barra de agua
}

// Mezcla dos colores #RRGGBB: t=0 devuelve a, t=1 devuelve b.
export function mezcla(a: string, b: string, t: number): string {
  const c = (h: string, i: number) => parseInt(h.slice(1 + i * 2, 3 + i * 2), 16);
  const m = (i: number) => Math.round(c(a, i) + (c(b, i) - c(a, i)) * t).toString(16).padStart(2, "0");
  return `#${m(0)}${m(1)}${m(2)}`.toUpperCase();
}

type Base = Omit<Paleta, "pista">;
const luz = (c: string): number => {
  const n = parseInt(c.slice(1), 16);
  return (0.299 * (n >> 16) + 0.587 * ((n >> 8) & 255) + 0.114 * (n & 255)) / 255;
};
// El degradado se acentúa: arriba-izquierda más luminoso, abajo-derecha más profundo.
const conPista = (p: Base): Paleta => {
  const clara = luz(p.fondo1) > 0.6;
  const fondo1 = mezcla(p.fondo1, "#FFFFFF", clara ? 0.35 : 0.16);
  const fondo2 = mezcla(p.fondo2, "#000000", clara ? 0.2 : 0.4);
  return { ...p, fondo1, fondo2, pista: mezcla(fondo2, p.nombrePlanta, 0.22) };
};

export const PALETAS: Paleta[] = [
  conPista({ nombre: "Bosque noche", fondo1: "#1B4B32", fondo2: "#0A1A12", rojo: "#FF6B5E", amarillo: "#FFD54A", etiqueta: "#FFE38A", nombrePlanta: "#FFFFFF", secundario: "#D9E3D5", botonFondo: "#B8F25A", botonTexto: "#0A1A12" }),
  conPista({ nombre: "Lila y lima", fondo1: "#D9B3FF", fondo2: "#B98CF0", rojo: "#C2185B", amarillo: "#7A4300", etiqueta: "#3F1C73", nombrePlanta: "#220A47", secundario: "#4A2A7D", botonFondo: "#D4F36B", botonTexto: "#2B0F55" }),
  conPista({ nombre: "Naranja vivo", fondo1: "#FF6A2B", fondo2: "#E5460C", rojo: "#5E0D00", amarillo: "#FFF1A8", etiqueta: "#FFE9A0", nombrePlanta: "#FFFFFF", secundario: "#FFE2D0", botonFondo: "#161616", botonTexto: "#FFFFFF" }),
  conPista({ nombre: "Oliva y lima", fondo1: "#556F20", fondo2: "#34490F", rojo: "#FF8A70", amarillo: "#E8F77A", etiqueta: "#D6E98C", nombrePlanta: "#FFFFFF", secundario: "#DCE8B8", botonFondo: "#F3FFB0", botonTexto: "#34490F" }),
  conPista({ nombre: "Rosa chicle", fondo1: "#FFC2DA", fondo2: "#F591BB", rojo: "#B0124F", amarillo: "#8F3A00", etiqueta: "#7A2E00", nombrePlanta: "#3B0A25", secundario: "#6B2A4A", botonFondo: "#3B0A25", botonTexto: "#FFC2DA" }),
  conPista({ nombre: "Crema editorial", fondo1: "#F7F0E1", fondo2: "#E9DDC3", rojo: "#C0392B", amarillo: "#A86100", etiqueta: "#7A4A00", nombrePlanta: "#2B2118", secundario: "#5E5040", botonFondo: "#2B2118", botonTexto: "#F7F0E1" }),
  conPista({ nombre: "Grafito y neón", fondo1: "#2D2F34", fondo2: "#16171A", rojo: "#FF5C5C", amarillo: "#FFE14D", etiqueta: "#FFE98A", nombrePlanta: "#FFFFFF", secundario: "#C9CBD1", botonFondo: "#7CFFB2", botonTexto: "#16171A" }),
  conPista({ nombre: "Cobalto", fondo1: "#2F5BFF", fondo2: "#1A33B8", rojo: "#FF8A80", amarillo: "#FFE066", etiqueta: "#FFEE9E", nombrePlanta: "#FFFFFF", secundario: "#D6E0FF", botonFondo: "#FFFFFF", botonTexto: "#1A33B8" }),
  conPista({ nombre: "Ciruela y durazno", fondo1: "#341040", fondo2: "#160720", rojo: "#FF6F8E", amarillo: "#FFB36B", etiqueta: "#FFCFA3", nombrePlanta: "#FFFFFF", secundario: "#E6D2EA", botonFondo: "#FF8FA3", botonTexto: "#160720" }),
];

function aleatorio(semilla: number): () => number {
  let a = semilla >>> 0;
  return () => {
    a = (a + 0x6d2b79f5) >>> 0;
    let t = a;
    t = Math.imul(t ^ (t >>> 15), t | 1);
    t ^= t + Math.imul(t ^ (t >>> 7), t | 61);
    return ((t ^ (t >>> 14)) >>> 0) / 4294967296;
  };
}

// Orden de un ciclo de N días: cada paleta una vez, mezcladas con la semilla del ciclo.
function ordenDelCiclo(ciclo: number, n: number): number[] {
  const rnd = aleatorio(ciclo * 2654435761 + 12345);
  const orden = Array.from({ length: n }, (_, i) => i);
  for (let i = n - 1; i > 0; i--) {
    const j = Math.floor(rnd() * (i + 1));
    [orden[i], orden[j]] = [orden[j], orden[i]];
  }
  return orden;
}

export function diaNumero(iso: string): number {
  return Math.floor(Date.parse(iso + "T00:00:00Z") / 86400000);
}

// Índice de la paleta del día. Ciclos de 9 días: no se repite ninguna dentro del ciclo,
// y el primer día de un ciclo nunca coincide con el último del anterior.
export function indicePaletaDelDia(iso: string, n: number = PALETAS.length): number {
  const d = diaNumero(iso);
  const ciclo = Math.floor(d / n);
  const pos = d - ciclo * n;
  const orden = ordenDelCiclo(ciclo, n);
  if (pos <= 1) {
    const anterior = ordenDelCiclo(ciclo - 1, n);
    if (orden[0] === anterior[n - 1]) [orden[0], orden[1]] = [orden[1], orden[0]];
  }
  return orden[pos];
}

export const paletaDelDia = (iso: string): Paleta => PALETAS[indicePaletaDelDia(iso)];
