// Decide qué muestra el widget. Sin dependencias de React Native: se puede probar en Node.
import type { EstadoPlanta } from "../calculo";
import { fechaLegible, isoLocal, textoDias } from "../fechas";
import { fraseDelDia } from "./frases";

const mayuscula = (t: string) => t.charAt(0).toUpperCase() + t.slice(1);

export type Seleccion =
  | { tipo: "ahora"; id: string; nombre: string; detalle: string; masPendientes: number; dias: number; fraccion: number }
  | { tipo: "proxima"; id: string; nombre: string; detalle: string; dias: number; fraccion: number }
  | { tipo: "contento"; frase: string; id: string; nombre: string; dias: number }
  | { tipo: "vacio"; nombre: string; detalle: string };

// Muestra una planta solo si toca hoy, va atrasada o faltan 1 o 2 días (la más urgente).
// Si a todas les faltan más días: una frase del día. Sin fechas registradas: aviso.
export function seleccionar(estados: EstadoPlanta[], hoy: string = isoLocal()): Seleccion {
  const pendientes = estados.filter((e) => e.riego.estado === "atrasada" || e.riego.estado === "hoy");
  if (pendientes.length > 0) {
    const e = pendientes[0];
    const dias = e.riego.diasRestantes ?? 0;
    return {
      tipo: "ahora",
      id: e.planta.id,
      nombre: e.planta.nombre,
      detalle: dias < 0 ? `Atrasada ${-dias} ${-dias === 1 ? "día" : "días"}` : "Toca hoy",
      masPendientes: pendientes.length - 1,
      dias,
      fraccion: 1, // ya toca: barra llena
    };
  }
  const conFecha = estados
    .filter((e) => e.riego.proximoRiego !== null && e.riego.diasRestantes !== null)
    .sort((a, b) => (a.riego.diasRestantes ?? 0) - (b.riego.diasRestantes ?? 0));
  if (conFecha.length > 0) {
    const e = conFecha[0];
    const dias = e.riego.diasRestantes ?? 0;
    if (dias <= 2) {
      return {
        tipo: "proxima",
        id: e.planta.id,
        nombre: e.planta.nombre,
        detalle: `${mayuscula(textoDias(dias))} · ${fechaLegible(e.riego.proximoRiego as string)}`,
        dias,
        // sed: cuanto más cerca de la fecha, más llena la barra
        fraccion: Math.min(1, Math.max(0.1, 1 - dias / Math.max(1, e.riego.intervaloDias))),
      };
    }
    return { tipo: "contento", frase: fraseDelDia(hoy), id: e.planta.id, nombre: e.planta.nombre, dias };
  }
  return { tipo: "vacio", nombre: "Sin fechas", detalle: "Abre la app y anota el último riego de cada planta" };
}
