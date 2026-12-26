// Ajuste de texto para los widgets: elige el tamaño más grande en el que ninguna palabra se corta
// y todo el texto cabe. Android parte las líneas por palabras, así que basta con garantizar que
// cada palabra entra en el ancho. Sin dependencias de React Native: se puede probar en Node.

const ESTRECHOS = new Set("iljtfr .,:;'!¡¿?()|-".split(""));
const ANCHOS = new Set("mwMW".split(""));
const MARGEN = 1.3; // la fuente real puede ser algo más ancha que la estimada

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

// Dimensiones interiores del widget 2×2 en un Pixel (dp), descontado el relleno.
export const INTERIOR = { ancho: 148, alto: 158 } as const;

export interface DisenoFrase {
  anchoTexto: number; // dp de la columna de texto
  anchoPlanta: number; // dp del dibujo (se superpone al texto por detrás)
  ajuste: Ajuste;
}

export const ETIQUETA_ALTO = 14; // "TUS PLANTAS"
const ANCHO_PLANTA_FRASE = 84;
const SOLAPE = 30; // dp que la planta puede entrar bajo la columna de texto

// La planta se dibuja grande detrás, abajo a la derecha; el texto ocupa la parte izquierda.
// Si la frase no cabe con letra >= 13 sp, la columna se ensancha (el texto pasa por encima de la planta).
export function disenoFrase(frase: string): DisenoFrase {
  const { ancho, alto } = INTERIOR;
  const anchoPlanta = ANCHO_PLANTA_FRASE;
  const base = ancho - anchoPlanta + SOLAPE;
  let mejor: DisenoFrase | null = null;
  for (const anchoCol of [base, base + 16, base + 32, ancho]) {
    const ajuste = ajustarTexto(frase, Math.min(anchoCol, ancho), alto - ETIQUETA_ALTO - 4, 17, 11);
    const d = { anchoTexto: Math.min(anchoCol, ancho), anchoPlanta, ajuste };
    if (ajuste.cabe && ajuste.fuente >= 13) return d;
    if (ajuste.cabe && (!mejor || !mejor.ajuste.cabe || ajuste.fuente > mejor.ajuste.fuente)) mejor = d;
    if (!mejor) mejor = d;
  }
  return mejor as DisenoFrase;
}
