// Copia de seguridad: un archivo .json con las plantas, sus historiales y los ajustes. Se guarda o se envía donde se quiera.
import * as DocumentPicker from "expo-document-picker";
import { File, Paths } from "expo-file-system";
import * as Sharing from "expo-sharing";
import { PLANTAS } from "../core/datos-iniciales";
import type { Plant } from "../core/types";
import { isoLocal } from "../fechas";
import type { Ajustes } from "./ajustes";

const FORMATO = "plantas-copia";

export interface Copia {
  formato: typeof FORMATO;
  version: 1;
  fecha: string;
  plantas: Plant[];
  ajustes: Ajustes;
}

export async function guardarCopia(plantas: Plant[], ajustes: Ajustes): Promise<void> {
  const copia: Copia = { formato: FORMATO, version: 1, fecha: isoLocal(), plantas, ajustes };
  const archivo = new File(Paths.cache, `plantas-${copia.fecha}.json`);
  if (archivo.exists) archivo.delete();
  archivo.create();
  await archivo.write(JSON.stringify(copia, null, 1));
  await Sharing.shareAsync(archivo.uri, { mimeType: "application/json", dialogTitle: "Guardar copia de las plantas" });
}

const FECHA = /^\d{4}-\d{2}-\d{2}$/;
const fechas = (v: unknown): string[] => (Array.isArray(v) ? Array.from(new Set(v.filter((f): f is string => typeof f === "string" && FECHA.test(f)))).sort() : []);

// Comprueba el archivo antes de tocar nada. Las plantas que no conoce la app se ignoran y las que falten conservan lo suyo.
export function leerCopia(texto: string): Copia {
  const c = JSON.parse(texto) as Partial<Copia> | null;
  if (c?.formato !== FORMATO || !Array.isArray(c.plantas)) throw new Error("no es una copia");
  const plantas = c.plantas
    .filter((p) => p && PLANTAS.some((q) => q.id === p.id))
    .map((p) => {
      const base = PLANTAS.find((q) => q.id === p.id) as Plant;
      const riegos = fechas(p.historialRiegos);
      const abonos = fechas(p.historialAbonos);
      return { ...p, especie: base.especie, historialRiegos: riegos, ultimoRiego: riegos[riegos.length - 1], historialAbonos: abonos, ultimoAbono: abonos[abonos.length - 1] };
    });
  if (!plantas.length) throw new Error("sin plantas");
  const pared = Number(c.ajustes?.pared);
  return { formato: FORMATO, version: 1, fecha: FECHA.test(String(c.fecha)) ? String(c.fecha) : isoLocal(), plantas, ajustes: { pared: Number.isInteger(pared) && pared >= 0 ? pared : 0, viaje: c.ajustes?.viaje ?? null } };
}

// null si se cierra el selector sin elegir nada
export async function elegirCopia(): Promise<Copia | null> {
  const r = await DocumentPicker.getDocumentAsync({ type: ["application/json", "text/plain", "application/octet-stream"], copyToCacheDirectory: true });
  if (r.canceled || !r.assets?.[0]) return null;
  return leerCopia(await new File(r.assets[0].uri).text());
}
