// Preferencias de la app: color de las paredes y fechas del último viaje.
import AsyncStorage from "@react-native-async-storage/async-storage";

const CLAVE = "ajustes.v1";

export interface Ajustes {
  pared: number;
  viaje: { ida: string; vuelta: string } | null;
}
export const AJUSTES_INICIALES: Ajustes = { pared: 0, viaje: null };

export async function cargarAjustes(): Promise<Ajustes> {
  try {
    const raw = await AsyncStorage.getItem(CLAVE);
    return raw ? { ...AJUSTES_INICIALES, ...(JSON.parse(raw) as Partial<Ajustes>) } : AJUSTES_INICIALES;
  } catch {
    return AJUSTES_INICIALES;
  }
}

export async function guardarAjustes(a: Ajustes): Promise<void> {
  await AsyncStorage.setItem(CLAVE, JSON.stringify(a)).catch(() => undefined);
}
