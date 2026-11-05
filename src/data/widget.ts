// Publica la agenda de riegos en un Gist de GitHub. El widget del iPhone la descarga desde allí.
// La firma gratuita no permite compartir datos entre la app y el widget, por eso este puente.
import AsyncStorage from "@react-native-async-storage/async-storage";
import type { EstadoPlanta } from "../calculo";

const CLAVE = "widget.v1";
const ARCHIVO = "agenda.json";

export interface AjustesWidget {
  gistId: string;
  token: string;
}

export async function cargarAjustesWidget(): Promise<AjustesWidget | null> {
  try {
    const raw = await AsyncStorage.getItem(CLAVE);
    return raw ? (JSON.parse(raw) as AjustesWidget) : null;
  } catch {
    return null;
  }
}

export async function guardarAjustesWidget(a: AjustesWidget | null): Promise<void> {
  if (a) await AsyncStorage.setItem(CLAVE, JSON.stringify(a));
  else await AsyncStorage.removeItem(CLAVE);
}

// Parte estable de la agenda: sirve para no publicar si no ha cambiado nada.
export function plantasAgenda(estados: EstadoPlanta[]) {
  return estados.map((e) => ({
    id: e.planta.id,
    nombre: e.planta.nombre,
    proximo: e.riego.proximoRiego,
    estado: e.riego.estado,
  }));
}

export async function publicarAgenda(
  a: AjustesWidget,
  plantas: ReturnType<typeof plantasAgenda>,
): Promise<{ ok: boolean; mensaje: string }> {
  const contenido = JSON.stringify({ generado: new Date().toISOString(), plantas });
  try {
    const r = await fetch(`https://api.github.com/gists/${encodeURIComponent(a.gistId.trim())}`, {
      method: "PATCH",
      headers: {
        Authorization: `Bearer ${a.token.trim()}`,
        Accept: "application/vnd.github+json",
        "Content-Type": "application/json",
        "X-GitHub-Api-Version": "2022-11-28",
      },
      body: JSON.stringify({ files: { [ARCHIVO]: { content: contenido } } }),
    });
    if (r.ok) return { ok: true, mensaje: `Publicado ${new Date().toLocaleTimeString("es-ES")}` };
    if (r.status === 401) return { ok: false, mensaje: "Token no válido (401)" };
    if (r.status === 404) return { ok: false, mensaje: "Gist no encontrado, o el token no tiene permiso de gist (404)" };
    return { ok: false, mensaje: `Error de GitHub (${r.status})` };
  } catch {
    return { ok: false, mensaje: "Sin conexión" };
  }
}
