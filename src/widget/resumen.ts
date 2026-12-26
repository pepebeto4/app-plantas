// Datos del widget 4×2: una celda por planta, en orden de urgencia. Sin dependencias de React Native.
import type { EstadoPlanta } from "../calculo";

export type NivelCelda = "tarde" | "hoy" | "pronto" | "bien" | "sin_datos";

export interface Celda {
  id: string;
  nombre: string; // corto, cabe en ~50 dp
  ilustracion: string; // clave de SVG_PLANTA
  texto: string; // lo que se ve grande: "Hoy", "1 d", "2 d tarde"
  nivel: NivelCelda;
}

const CORTO: Record<string, { nombre: string; ilustracion: string }> = {
  espatifilo: { nombre: "Espatifilo", ilustracion: "espatifilo" },
  monstera: { nombre: "Monstera", ilustracion: "monstera" },
  poto: { nombre: "Poto", ilustracion: "poto" },
  lengua: { nombre: "Lengua", ilustracion: "lengua" },
  areca: { nombre: "Areca", ilustracion: "areca" },
  "poto-balda": { nombre: "Poto peq.", ilustracion: "poto" },
};

export const ILUSTRACIONES = ["espatifilo", "monstera", "poto", "lengua", "areca"] as const;

export function ilustracionDe(id: string, nombre = ""): string {
  return (CORTO[id] ?? { ilustracion: nombre.toLowerCase().includes("lengua") ? "lengua" : "espatifilo" }).ilustracion;
}

export function celdas(estados: EstadoPlanta[]): Celda[] {
  return estados.map((e) => {
    const c = CORTO[e.planta.id] ?? { nombre: e.planta.nombre.split(" ")[0], ilustracion: "espatifilo" };
    const d = e.riego.diasRestantes;
    let nivel: NivelCelda;
    let texto: string;
    if (d === null) {
      nivel = "sin_datos";
      texto = "—";
    } else if (d < 0) {
      nivel = "tarde";
      texto = `${-d} d tarde`;
    } else if (d === 0) {
      nivel = "hoy";
      texto = "Hoy";
    } else {
      nivel = d <= 2 ? "pronto" : "bien";
      texto = `${d} d`;
    }
    return { id: e.planta.id, nombre: c.nombre, ilustracion: c.ilustracion, texto, nivel };
  });
}
