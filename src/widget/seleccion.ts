// Decide qué planta muestra el widget. Sin dependencias de React Native: se puede probar en Node.
import type { EstadoPlanta } from "../calculo";
import { turnar, turnoActual } from "./azar";

export const DIAS_AVISO = 2;

export type Clase = "esp" | "mon" | "pot" | "peq" | "len" | "are";
export type Seleccion = { tipo: "planta"; id: string; clase: Clase; nombre: string; dias: number } | { tipo: "vacio" };

const POR_ESPECIE: Record<string, Clase> = {
  spathiphyllum: "esp",
  monstera_adansonii: "mon",
  epipremnum: "pot",
  sansevieria: "len",
  dypsis_lutescens: "are",
};

export function claseDe(id: string, especie: string): Clase {
  return id === "poto-balda" ? "peq" : (POR_ESPECIE[especie] ?? "pot");
}

// Con alguna planta a 2 días o menos (o atrasada): la más urgente.
// Si a todas les queda más: una distinta en cada turno, al azar, sin mirar cuánto le falta.
export function seleccionar(estados: EstadoPlanta[], turno: number = turnoActual()): Seleccion {
  const con = estados
    .filter((e) => e.riego.proximoRiego !== null && e.riego.diasRestantes !== null)
    .map((e) => ({ id: e.planta.id, nombre: e.planta.nombre, clase: claseDe(e.planta.id, e.planta.especie), dias: e.riego.diasRestantes as number }));
  if (con.length === 0) return { tipo: "vacio" };
  const urgentes = con.filter((p) => p.dias <= DIAS_AVISO).sort((a, b) => a.dias - b.dias);
  if (urgentes.length > 0) return { tipo: "planta", ...urgentes[0] };
  const orden = [...con].sort((a, b) => (a.id < b.id ? -1 : 1)); // orden fijo: que regar no altere la baraja
  return { tipo: "planta", ...orden[turnar(orden.length, turno, "planta")] };
}
