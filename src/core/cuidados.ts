// Cuidados que no son agua ni abono: girar la maceta, limpiar las hojas y trasplantar. Cada uno con su ritmo.
import type { Plant, SpeciesId, TipoCuidado } from "./types";

export const CUIDADOS: TipoCuidado[] = ["girar", "limpiar", "trasplantar"];

const RITMO: Record<TipoCuidado, number> = { girar: 14, limpiar: 30, trasplantar: 730 }; // días
const PROPIO: Partial<Record<SpeciesId, Partial<Record<TipoCuidado, number>>>> = {
  sansevieria: { girar: 30, trasplantar: 1095 }, // crece despacio
};
const MES_TRASPLANTE = [3, 6] as const; // de marzo a junio, con la planta creciendo

const DIA = 86400000;
const aMs = (iso: string) => Date.parse(iso + "T00:00:00Z");
const aIso = (ms: number) => new Date(ms).toISOString().slice(0, 10);

export interface EstadoCuidado {
  tipo: TipoCuidado;
  ritmo: number; // días
  ultimo: string | null;
  proximo: string | null; // null = nunca apuntado
  dias: number | null; // negativo = atrasado
}

// Un trasplante que cae fuera de temporada espera a marzo
function enTemporada(iso: string): string {
  const mes = Number(iso.slice(5, 7));
  if (mes >= MES_TRASPLANTE[0] && mes <= MES_TRASPLANTE[1]) return iso;
  return `${Number(iso.slice(0, 4)) + (mes > MES_TRASPLANTE[1] ? 1 : 0)}-03-01`;
}

export function estadoCuidado(p: Plant, tipo: TipoCuidado, hoy: string): EstadoCuidado {
  const ritmo = PROPIO[p.especie]?.[tipo] ?? RITMO[tipo];
  const lista = p.cuidados?.[tipo] ?? [];
  const ultimo = lista[lista.length - 1] ?? null;
  if (!ultimo) return { tipo, ritmo, ultimo, proximo: null, dias: null };
  let proximo = aIso(aMs(ultimo) + ritmo * DIA);
  if (tipo === "trasplantar") proximo = enTemporada(proximo < hoy ? hoy : proximo);
  return { tipo, ritmo, ultimo, proximo, dias: Math.round((aMs(proximo) - aMs(hoy)) / DIA) };
}

export function apuntarCuidado(p: Plant, tipo: TipoCuidado, fecha: string): Plant {
  const lista = Array.from(new Set([...(p.cuidados?.[tipo] ?? []), fecha])).sort();
  return { ...p, cuidados: { ...p.cuidados, [tipo]: lista } };
}

export function borrarCuidado(p: Plant, tipo: TipoCuidado, fecha: string): Plant {
  return { ...p, cuidados: { ...p.cuidados, [tipo]: (p.cuidados?.[tipo] ?? []).filter((f) => f !== fecha) } };
}
