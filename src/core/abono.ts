// Abonado: cada 2-4 semanas en primavera y verano, parado en otoño e invierno.
import type { Plant } from "./types";

export const ABONO_POR_DEFECTO = 21; // días
export const ABONO_MIN = 14;
export const ABONO_MAX = 28;
const MES_INICIO = 3; // marzo
const MES_FIN = 9; // septiembre

export interface EstadoAbono {
  activo: boolean; // dentro de la temporada de abonado
  intervalo: number;
  proximo: string | null; // yyyy-mm-dd
  diasRestantes: number | null; // negativo = atrasado
  estado: "parado" | "sin_datos" | "ok" | "pronto" | "hoy" | "atrasada";
}

const DIA = 86400000;
const aMs = (iso: string) => Date.parse(iso + "T00:00:00Z");
const aIso = (ms: number) => new Date(ms).toISOString().slice(0, 10);

export function enTemporada(iso: string): boolean {
  const mes = Number(iso.slice(5, 7));
  return mes >= MES_INICIO && mes <= MES_FIN;
}

// Si la fecha cae fuera de temporada, salta al 1 de marzo siguiente.
function dentroDeTemporada(iso: string): string {
  if (enTemporada(iso)) return iso;
  const anio = Number(iso.slice(0, 4));
  const mes = Number(iso.slice(5, 7));
  return `${mes > MES_FIN ? anio + 1 : anio}-0${MES_INICIO}-01`;
}

export function estadoAbono(p: Plant, hoy: string): EstadoAbono {
  const intervalo = Math.min(ABONO_MAX, Math.max(ABONO_MIN, p.intervaloAbono ?? ABONO_POR_DEFECTO));
  if (!enTemporada(hoy)) {
    const reanuda = dentroDeTemporada(hoy);
    return {
      activo: false,
      intervalo,
      proximo: reanuda,
      diasRestantes: Math.round((aMs(reanuda) - aMs(hoy)) / DIA),
      estado: "parado",
    };
  }
  if (!p.ultimoAbono) return { activo: true, intervalo, proximo: null, diasRestantes: null, estado: "sin_datos" };
  const proximo = dentroDeTemporada(aIso(aMs(p.ultimoAbono) + intervalo * DIA));
  const diasRestantes = Math.round((aMs(proximo) - aMs(hoy)) / DIA);
  const estado = diasRestantes < 0 ? "atrasada" : diasRestantes === 0 ? "hoy" : diasRestantes <= 2 ? "pronto" : "ok";
  return { activo: true, intervalo, proximo, diasRestantes, estado };
}
