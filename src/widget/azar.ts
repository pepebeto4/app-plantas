// Azar reproducible: el mismo turno da siempre el mismo resultado, y dentro de una vuelta no se repite nada.
export const MINUTOS_TURNO = 30; // cada cuánto cambia lo que se ve (igual que el refresco del widget)

export const turnoActual = (ahora: number = Date.now()): number => Math.floor(ahora / (MINUTOS_TURNO * 60000));

export function semilla(texto: string): number {
  let h = 2166136261;
  for (let i = 0; i < texto.length; i++) h = Math.imul(h ^ texto.charCodeAt(i), 16777619);
  return h >>> 0;
}

function barajar(n: number, sem: number): number[] {
  let s = sem >>> 0;
  const al = () => {
    s = (s + 0x6d2b79f5) >>> 0;
    let t = Math.imul(s ^ (s >>> 15), 1 | s);
    t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t;
    return ((t ^ (t >>> 14)) >>> 0) / 4294967296;
  };
  const v = Array.from({ length: n }, (_, i) => i);
  for (let i = n - 1; i > 0; i--) {
    const j = Math.floor(al() * (i + 1));
    [v[i], v[j]] = [v[j], v[i]];
  }
  return v;
}

// Reparte n opciones como una baraja: salen todas antes de repetir y nunca dos iguales seguidas.
export function turnar(n: number, turno: number, clave: string): number {
  if (n <= 1) return 0;
  const vuelta = Math.floor(turno / n);
  const orden = barajar(n, semilla(`${clave}/${vuelta}`));
  const previa = barajar(n, semilla(`${clave}/${vuelta - 1}`));
  if (n > 2) {
    if (previa[0] === barajar(n, semilla(`${clave}/${vuelta - 2}`))[n - 1]) [previa[0], previa[1]] = [previa[1], previa[0]];
    if (orden[0] === previa[n - 1]) [orden[0], orden[1]] = [orden[1], orden[0]];
    return orden[turno - vuelta * n];
  }
  return (turno + n) % n;
}
