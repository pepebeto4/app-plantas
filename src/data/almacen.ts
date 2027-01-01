// Capa de almacenamiento. La interfaz no sabe dónde se guardan los datos:
// para cambiar a SQLite u otro sistema solo se sustituye este archivo.
import AsyncStorage from "@react-native-async-storage/async-storage";
import { PLANTAS } from "../core/datos-iniciales";
import type { Plant, WeatherDay } from "../core/types";

const CLAVE_PLANTAS = "plantas.v1";
const CLAVE_CLIMA = "clima.v1";

export async function cargarPlantas(): Promise<Plant[]> {
  try {
    const raw = await AsyncStorage.getItem(CLAVE_PLANTAS);
    if (raw) {
      const guardadas = JSON.parse(raw) as Plant[];
      // Añade las plantas nuevas del inventario que aún no estén guardadas
      const nuevas = PLANTAS.filter((p) => !guardadas.some((g) => g.id === p.id));
      return [...guardadas, ...nuevas.map((p) => ({ ...p, historialRiegos: [] }))];
    }
  } catch {
    // datos corruptos o almacenamiento no disponible: se parte de los iniciales
  }
  return PLANTAS.map((p) => ({ ...p, historialRiegos: [...p.historialRiegos] }));
}

export async function guardarPlantas(plantas: Plant[]): Promise<void> {
  await AsyncStorage.setItem(CLAVE_PLANTAS, JSON.stringify(plantas));
}

export interface ClimaGuardado {
  dias: WeatherDay[];
  obtenido: string; // ISO con hora
  lluvia?: boolean; // si llovía en ese momento
}

export async function cargarClimaGuardado(): Promise<ClimaGuardado | null> {
  try {
    const raw = await AsyncStorage.getItem(CLAVE_CLIMA);
    return raw ? (JSON.parse(raw) as ClimaGuardado) : null;
  } catch {
    return null;
  }
}

export async function guardarClima(c: ClimaGuardado): Promise<void> {
  await AsyncStorage.setItem(CLAVE_CLIMA, JSON.stringify(c));
}

// Operaciones sobre el historial: devuelven una lista nueva, no mutan.
export function registrarRiego(plantas: Plant[], id: string, fecha: string): Plant[] {
  return plantas.map((p) => {
    if (p.id !== id) return p;
    const historial = Array.from(new Set([...p.historialRiegos, fecha])).sort();
    return { ...p, historialRiegos: historial, ultimoRiego: historial[historial.length - 1] };
  });
}

export const cambiarPlanta = (plantas: Plant[], id: string, f: (p: Plant) => Plant): Plant[] => plantas.map((p) => (p.id === id ? f(p) : p));

export function deshacerUltimoRiego(plantas: Plant[], id: string): Plant[] {
  return plantas.map((p) => {
    if (p.id !== id || p.historialRiegos.length === 0) return p;
    const historial = p.historialRiegos.slice(0, -1);
    return { ...p, historialRiegos: historial, ultimoRiego: historial[historial.length - 1] };
  });
}

// Quita el riego de una fecha concreta, si está apuntado.
export function deshacerRiego(plantas: Plant[], id: string, fecha: string): Plant[] {
  return plantas.map((p) => {
    if (p.id !== id) return p;
    const historial = p.historialRiegos.filter((f) => f !== fecha);
    return { ...p, historialRiegos: historial, ultimoRiego: historial[historial.length - 1] };
  });
}

// Intervalo de riego fijado a mano. undefined vuelve al cálculo automático.
export function fijarIntervalo(plantas: Plant[], id: string, dias: number | undefined): Plant[] {
  return plantas.map((p) => {
    if (p.id !== id) return p;
    const { intervaloManual: _ignorado, ajuste: _aprendido, ...resto } = p; // fijarlo a mano borra lo aprendido
    return dias === undefined ? resto : { ...resto, intervaloManual: Math.min(60, Math.max(1, Math.round(dias))) };
  });
}

export function registrarAbono(plantas: Plant[], id: string, fecha: string): Plant[] {
  return plantas.map((p) => {
    if (p.id !== id) return p;
    const historial = Array.from(new Set([...(p.historialAbonos ?? []), fecha])).sort();
    return { ...p, historialAbonos: historial, ultimoAbono: historial[historial.length - 1] };
  });
}

export function deshacerUltimoAbono(plantas: Plant[], id: string): Plant[] {
  return plantas.map((p) => {
    const hist = p.historialAbonos ?? [];
    if (p.id !== id || hist.length === 0) return p;
    const historial = hist.slice(0, -1);
    return { ...p, historialAbonos: historial, ultimoAbono: historial[historial.length - 1] };
  });
}

export function fijarIntervaloAbono(plantas: Plant[], id: string, dias: number): Plant[] {
  return plantas.map((p) => (p.id === id ? { ...p, intervaloAbono: dias } : p));
}
