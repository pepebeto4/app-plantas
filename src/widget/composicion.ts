// Elige diseño y frase, y dibuja los textos como trazados sobre un lienzo de 380×410.
// Al ir en trazados, el tamaño de letra del sistema no los agranda ni los corta.
// catalogo.json, fuente.json e imagenes.ts se generan a partir de los diseños del lienzo.
import catalogoJson from "./catalogo.json";
import fuenteJson from "./fuente.json";
import { turnar, turnoActual } from "./azar";
import type { Clase, Seleccion } from "./seleccion";

export const LIENZO = { ancho: 380, alto: 410 } as const;

// x, y, ancho, alineación (0 izq, 1 centro, 2 dcha), tamaño, peso, color, espaciado (em), interlineado, texto
export type Texto = [number, number, number, number, number, number, string, number, number, string];
// x, y, ancho, alto, fondo, color, tamaño, texto
export type Boton = [number, number, number, number, string, string, number, string];
type Capa = [Texto[], Boton | null];
// Movimiento: índice en IMAGENES_AGUA (-1 = la imagen normal), colores del agua, capas que se mecen y nombre de la animación (si no es el del diseño)
export type Agua = [number, string[], string[]?, string?];
// diseño, clase de planta, días mínimo y máximo, índice de imagen, capas de texto posibles, agua
export type Variante = [string, Clase, number, number, number, Capa[], Agua?];

export const CATALOGO = catalogoJson as unknown as Variante[];
const FUENTE = fuenteJson as unknown as { u: number; asc: number; desc: number; g: Record<string, Record<string, [number, string]>> };

export interface Composicion {
  diseno: string;
  imagen: number;
  agua?: Agua;
  textos: Texto[];
  boton: Boton | null;
  descripcion: string;
}

export function rellenar(t: string, dias: number): string {
  const n = Math.abs(dias);
  const uno = n === 1;
  return t
    .replace("{faltan}", n === 0 ? "Toca hoy" : uno ? "Falta 1 día" : `Faltan ${n} días`)
    .replace("{en}", `en ${n} ${uno ? "día" : "días"}`)
    .replace("{dias}", `${n} ${uno ? "día" : "días"}`)
    .replace("{tarde}", uno ? "día tarde" : "días tarde")
    .replace("{quedabr}", uno ? "día<br>queda" : "días<br>quedan")
    .replace("{queda}", uno ? "día queda" : "días quedan")
    .replace("{n}", String(n));
}

export function ajustar(t: Texto, dias: number): Texto {
  const r = [...t] as Texto;
  // Cifra grande con dos dígitos: se reduce para que no invada la planta
  if (t[9] === "{n}" && Math.abs(dias) >= 10 && t[4] > 60) {
    r[4] = t[4] * 0.64;
    r[1] = t[1] + t[4] * 0.2;
  }
  r[9] = rellenar(t[9], dias);
  // Si una línea se saldría por la derecha, se encoge lo justo
  const larga = Math.max(...r[9].split("<br>").map((l) => anchoLinea(l, r[4], r[5], r[7])));
  const libre = r[3] === 0 ? LIENZO.ancho - 16 - r[0] : LIENZO.ancho - 40;
  if (larga > libre) r[4] *= libre / larga;
  return r;
}

export function candidatos(clase: Clase, dias: number): Variante[] {
  return CATALOGO.filter((v) => v[1] === clase && dias >= v[2] && dias <= v[3]);
}

export function componer(sel: Seleccion, turno: number = turnoActual(), soloAgua = false): Composicion {
  if (sel.tipo === "vacio") {
    const v = CATALOGO.find((c) => c[0] === "esq" && c[1] === "pot") as Variante;
    const textos = v[5][0][0].map((t, i) => {
      const r = [...t] as Texto;
      r[9] = i === 0 ? "Aún no<br>sé nada." : "Anota el último riego";
      if (i > 0) r[4] = 24;
      return r;
    });
    return { diseno: v[0], imagen: v[4], agua: v[6], textos, boton: null, descripcion: "Abre la app y anota el último riego de cada planta" };
  }
  const { clase, dias } = sel;
  const todos = candidatos(clase, dias);
  const posibles = soloAgua ? todos.filter((v) => v[6]) : todos;
  const disenos = [...new Set(posibles.map((v) => v[0]))];
  const diseno = disenos[turnar(disenos.length, turno, `diseno/${clase}`)];
  const variantes = posibles.filter((v) => v[0] === diseno);
  // Color y frase giran aparte, una vez por vuelta de diseños
  const vuelta = Math.floor(turno / disenos.length);
  const v = variantes[turnar(variantes.length, vuelta, `color/${clase}/${diseno}`)];
  const capa = v[5][turnar(v[5].length, vuelta, `frase/${clase}/${diseno}`)];
  const cuando = dias === 0 ? "toca regar hoy" : dias < 0 ? rellenar("{n} {tarde}", dias) : rellenar("regar {en}", dias);
  return { diseno, imagen: v[4], agua: v[6], textos: capa[0].map((t) => ajustar(t, dias)), boton: capa[1], descripcion: `${sel.nombre}: ${cuando}` };
}

function linea(texto: string, x: number, base: number, ancho: number, alin: number, tam: number, peso: number, color: string, esp: number): string {
  const g = FUENTE.g[String(peso)] ?? FUENTE.g["800"];
  const k = tam / FUENTE.u;
  const extra = esp * FUENTE.u;
  let cur = 0;
  let trazos = "";
  for (const c of texto) {
    const gl = g[c] ?? g[" "];
    if (gl[1]) trazos += `<path transform="translate(${Math.round(cur)} 0)" d="${gl[1]}"/>`;
    cur += gl[0] + extra;
  }
  const real = cur * k;
  const x0 = alin === 1 ? x + (ancho - real) / 2 : alin === 2 ? x + ancho - real : x;
  return `<g fill="${color}" transform="translate(${x0.toFixed(1)} ${base.toFixed(1)}) scale(${k.toFixed(5)} ${(-k).toFixed(5)})">${trazos}</g>`;
}

export function anchoLinea(texto: string, tam: number, peso: number, esp: number): number {
  const g = FUENTE.g[String(peso)] ?? FUENTE.g["800"];
  let a = 0;
  for (const c of texto) a += (g[c] ?? g[" "])[0] + esp * FUENTE.u;
  return (a * tam) / FUENTE.u;
}

function bloque(t: Texto): string {
  const [x, y, ancho, alin, tam, peso, color, esp, inter, texto] = t;
  const alto = tam * inter;
  const caja = ((FUENTE.asc + FUENTE.desc) * tam) / FUENTE.u;
  const asc = (FUENTE.asc * tam) / FUENTE.u;
  return texto
    .split("<br>")
    .map((l, i) => linea(l, x, y + i * alto + (alto - caja) / 2 + asc, ancho, alin, tam, peso, color, esp))
    .join("");
}

export function svgTextos(c: Composicion, ancho: number, alto: number): string {
  let s = c.textos.map(bloque).join("");
  if (c.boton) {
    const [x, y, w, h, fondo, color, tam, texto] = c.boton;
    s += `<rect x="${x}" y="${y}" width="${w}" height="${h}" rx="${h / 2}" fill="${fondo}"/>`;
    s += bloque([x, y + (h - tam) / 2, w, 1, tam, 800, color, 0, 1, texto]);
  }
  return `<svg xmlns="http://www.w3.org/2000/svg" width="${ancho}" height="${alto}" viewBox="0 0 ${LIENZO.ancho} ${LIENZO.alto}" preserveAspectRatio="none">${s}</svg>`;
}
