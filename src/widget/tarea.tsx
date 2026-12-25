// Lógica del widget: se ejecuta en segundo plano (sin abrir la app) al añadirlo, al refrescarlo y al pulsar "Regada".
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

async function estadosActuales(): Promise<EstadoPlanta[]> {
  const [plantas, clima] = await Promise.all([cargarPlantas(), climaActual(false)]);
  return calcularEstados(plantas, clima?.dias ?? []);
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
        await reprogramarAvisos(await estadosActuales());
      } catch {
        // sin permiso o sin contexto de notificaciones: el widget se actualiza igual
      }
    }
  }

  props.renderWidget(crearWidget(seleccionar(await estadosActuales())));
}

// Para llamar desde la app cuando cambian los datos.
export function actualizarWidget(estados: EstadoPlanta[]): void {
  const sel = seleccionar(estados);
  requestWidgetUpdate({ widgetName: NOMBRE_WIDGET, renderWidget: () => crearWidget(sel) }).catch(() => {
    // el widget no está añadido o el módulo no está disponible
  });
}
