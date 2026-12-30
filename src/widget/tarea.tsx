// Lógica del widget: se ejecuta en segundo plano (sin abrir la app) al añadirlo, al refrescarlo y al pulsar "Regada".
import AsyncStorage from "@react-native-async-storage/async-storage";
import type { WidgetTaskHandlerProps } from "react-native-android-widget";
import { requestWidgetUpdate } from "react-native-android-widget";
import { calcularEstados, type EstadoPlanta } from "../calculo";
import { cargarPlantas, guardarPlantas, registrarRiego } from "../data/almacen";
import { reprogramarAvisos } from "../data/avisos";
import { climaActual } from "../data/clima";
import { isoLocal } from "../fechas";
import { crearWidget } from "./PlantaWidget";
import { seleccionar } from "./seleccion";

export const NOMBRE_WIDGET = "PlantaRiego";

const CLAVE_ESTRENO = "agua.estreno.v1";
const HORAS_ESTRENO = 2;

// Las dos primeras horas tras instalar esta versión solo salen diseños con agua en movimiento.
async function enEstreno(): Promise<boolean> {
  try {
    const visto = await AsyncStorage.getItem(CLAVE_ESTRENO);
    if (!visto) await AsyncStorage.setItem(CLAVE_ESTRENO, String(Date.now()));
    return !visto || Date.now() - Number(visto) < HORAS_ESTRENO * 3600000;
  } catch {
    return false;
  }
}

async function datosActuales() {
  const [plantas, clima] = await Promise.all([cargarPlantas(), climaActual(false)]);
  return { estados: calcularEstados(plantas, clima?.dias ?? []), clima: clima?.dias ?? [] };
}

export async function widgetTaskHandler(props: WidgetTaskHandlerProps): Promise<void> {
  if (props.widgetAction === "WIDGET_DELETED") return;

  if (props.widgetAction === "WIDGET_CLICK" && props.clickAction === "REGAR") {
    const id = props.clickActionData?.id;
    if (typeof id === "string") {
      const plantas = await cargarPlantas();
      await guardarPlantas(registrarRiego(plantas, id, isoLocal()));
      // Los avisos programados dependían de la fecha anterior
      try {
        const d = await datosActuales();
        await reprogramarAvisos(d.estados, d.clima);
      } catch {
        // sin permiso o sin contexto de notificaciones: el widget se actualiza igual
      }
    }
  }

  const { estados } = await datosActuales();
  props.renderWidget(crearWidget(seleccionar(estados), props.widgetInfo, undefined, await enEstreno()));
}

// Para llamar desde la app cuando cambian los datos.
export function actualizarWidget(estados: EstadoPlanta[]): void {
  enEstreno()
    .then((agua) => requestWidgetUpdate({ widgetName: NOMBRE_WIDGET, renderWidget: (info) => crearWidget(seleccionar(estados), info, undefined, agua) }))
    .catch(() => {
      // el widget no está añadido o el módulo no está disponible
    });
}
