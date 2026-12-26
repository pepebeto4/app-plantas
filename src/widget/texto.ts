// Ajuste de texto para los widgets: elige el tamaño más grande en el que ninguna palabra se corta
// y todo el texto cabe. Android parte las líneas por palabras, así que basta con garantizar que
// cada palabra entra en el ancho. Sin dependencias de React Native: se puede probar en Node.

const ESTRECHOS = new Set("iljtfr .,:;'!¡¿?()|-".split(""));
const ANCHOS = new Set("mwMW".split(""));
const MARGEN = 1.1; // la fuente real puede ser algo más ancha que la estimada

// Ancho aproximado de un carácter en negrita, en múltiplos del tamaño de fuente.
function anchoCaracter(c: string): number {
  if (ESTRECHOS.has(c)) return 0.3;
  if (ANCHOS.has(c)) return 0.88;
  if (c !== c.toLowerCase() && c === c.toUpperCase() && /[A-ZÁÉÍÓÚÑÜ]/.test(c)) return 0.68;
  return 0.57;
}

export function anchoTexto(texto: string, fuente: number): number {
  let em = 0;
  for (const c of texto) em += anchoCaracter(c);
  return em * fuente * MARGEN;
}

export interface Ajuste {
  fuente: number;
  lineas: number;
  alto: number; // dp que ocupa
  cabe: boolean;
}

// Reparte las palabras en líneas del ancho dado. Devuelve null si alguna palabra no entra.
export function lineasDe(texto: string, ancho: number, fuente: number): number | null {
  const palabras = texto.split(/\s+/).filter(Boolean);
  let lineas = 1;
  let actual = 0;
  const espacio = anchoTexto(" ", fuente);
  for (const p of palabras) {
    const w = anchoTexto(p, fuente);
    if (w > ancho) return null;
    if (actual === 0) actual = w;
    else if (actual + espacio + w <= ancho) actual += espacio + w;
    else {
      lineas++;
      actual = w;
    }
  }
  return lineas;
}

export function ajustarTexto(
  texto: string,
  ancho: number,
  alto: number,
  max: number,
  min: number,
  interlineado = 1.22,
): Ajuste {
  for (let f = max; f >= min; f--) {
    const l = lineasDe(texto, ancho, f);
    if (l !== null && l * f * interlineado <= alto) return { fuente: f, lineas: l, alto: l * f * interlineado, cabe: true };
  }
  const l = lineasDe(texto, ancho, min) ?? Math.ceil(anchoTexto(texto, min) / ancho);
  return { fuente: min, lineas: l, alto: l * min * interlineado, cabe: false };
}

export interface DisenoFrase {
  modo: "fila" | "apilado";
  anchoPlanta: number; // dp
  ajuste: Ajuste;
}

// Dimensiones interiores del widget 2×2 (dp), con margen para lanzadores más ajustados.
export const INTERIOR = { ancho: 140, alto: 148 } as const;
const HUECO = 6;
const ETIQUETA = 14; // "TUS PLANTAS"

// Prueba, de mayor a menor planta, la primera combinación con letra >= preferida.
// Si ninguna llega, se queda con la que da la letra más grande.
export function disenoFrase(frase: string, ratioPlanta: number): DisenoFrase {
  const { ancho, alto } = INTERIOR;
  const opciones: DisenoFrase[] = [];
  for (const anchoPlanta of [66, 58, 50]) {
    const altoTexto = alto - ETIQUETA - 2;
    opciones.push({ modo: "fila", anchoPlanta, ajuste: ajustarTexto(frase, ancho - anchoPlanta - HUECO, altoTexto, 17, 11) });
  }
  const altoPlanta = Math.min(58 * ratioPlanta, 60);
  opciones.push({
    modo: "apilado",
    anchoPlanta: Math.round(altoPlanta / ratioPlanta),
    ajuste: ajustarTexto(frase, ancho, alto - ETIQUETA - altoPlanta - HUECO, 16, 11),
  });
  const preferida = opciones.find((o) => o.ajuste.cabe && o.ajuste.fuente >= 13);
  if (preferida) return preferida;
  const validas = opciones.filter((o) => o.ajuste.cabe);
  const pool = validas.length ? validas : opciones;
  return pool.reduce((a, b) => (b.ajuste.fuente > a.ajuste.fuente ? b : a));
}
