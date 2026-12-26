// Alertas de clima extremo a partir de la previsión diaria.
import type { WeatherDay } from "./types";

export const UMBRAL_CALOR = 38; // ºC de máxima
export const UMBRAL_FRIO = 4; // ºC de mínima
export const HORIZONTE_DIAS = 3; // hoy y los dos días siguientes

export interface AlertaClima {
  tipo: "calor" | "frio";
  fecha: string; // primer día afectado
  ultima: string; // último día afectado dentro del horizonte
  valor: number; // temperatura extrema
  titulo: string;
  texto: string;
}

export function alertasClima(dias: WeatherDay[], hoy: string): AlertaClima[] {
  const ventana = dias.filter((d) => d.fecha >= hoy).slice(0, HORIZONTE_DIAS);
  const salida: AlertaClima[] = [];
  const calor = ventana.filter((d) => d.tempMax >= UMBRAL_CALOR);
  if (calor.length) {
    const pico = calor.reduce((a, b) => (b.tempMax > a.tempMax ? b : a));
    salida.push({
      tipo: "calor",
      fecha: calor[0].fecha,
      ultima: calor[calor.length - 1].fecha,
      valor: Math.round(pico.tempMax),
      titulo: `Ola de calor: hasta ${Math.round(pico.tempMax)}°`,
      texto: "Las plantas se secarán antes. Comprueba el sustrato y aleja del cristal las que reciban sol directo.",
    });
  }
  const frio = ventana.filter((d) => d.tempMin <= UMBRAL_FRIO);
  if (frio.length) {
    const pico = frio.reduce((a, b) => (b.tempMin < a.tempMin ? b : a));
    salida.push({
      tipo: "frio",
      fecha: frio[0].fecha,
      ultima: frio[frio.length - 1].fecha,
      valor: Math.round(pico.tempMin),
      titulo: `Frío: mínima de ${Math.round(pico.tempMin)}°`,
      texto: "Aleja las plantas del cristal por la noche y riega con menos agua: el sustrato tarda más en secarse.",
    });
  }
  return salida;
}
