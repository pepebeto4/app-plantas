// «Aún está húmeda»: aplaza el riego y aprende. La primera vez solo aplaza; si se repite, alarga el intervalo un día.
import type { Plant } from "./types";

export const APLAZA = 2; // días
const AJUSTE_MAX = 10;
const DIA = 86400000;
const mas = (iso: string, n: number) => new Date(Date.parse(iso + "T00:00:00Z") + n * DIA).toISOString().slice(0, 10);

// ¿Ya estaba húmeda en este mismo ciclo o en el anterior?
function repetida(p: Plant, hoy: string): boolean {
  const penultimo = [...p.historialRiegos].sort().slice(-2, -1)[0] ?? "";
  return (p.humedades ?? []).some((h) => h > penultimo && h < hoy);
}

export function marcarHumeda(p: Plant, hoy: string): Plant {
  if ((p.humedades ?? []).includes(hoy)) return p; // dos toques el mismo día cuentan como uno
  return {
    ...p,
    aplazadoHasta: mas(hoy, APLAZA),
    humedades: [...(p.humedades ?? []), hoy].slice(-12),
    ajuste: repetida(p, hoy) ? Math.min(AJUSTE_MAX, (p.ajuste ?? 0) + 1) : p.ajuste,
  };
}
