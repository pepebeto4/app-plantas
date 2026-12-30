// Lógica del widget: se ejecuta en segundo plano (sin abrir la app) al añadirlo, al refrescarlo, al pulsar "Regada" y con doble toque.
import AsyncStorage from "@react-native-async-storage/async-storage";
import type { WidgetTaskHandlerProps } from "react-native-android-widget";
import { requestWidgetUpdate } from "react-native-android-widget";
import { calcularEstados, type EstadoPlanta } from "../calculo";
import { cargarPlantas, guardarPlantas, registrarRiego } from "../data/almacen";
import { reprogramarAvisos } from "../data/avisos";
import { climaActual } from "../data/clima";
import { isoLocal } from "../fechas";
import { turnoActual } from "./azar";
import { componer } from "./composicion";
import { crearWidget } from "./PlantaWidget";
import { seleccionar, type Seleccion } from "./seleccion";

export const NOMBRE_WIDGET = "PlantaRiego";

const CLAVE_ESTRENO = "agua.estreno.v2";

// El día en que se estrena esta versión (hasta medianoche) solo salen diseños con movimiento.
async function enEstreno(): Promise<boolean> {
  try {
    const hoy = isoLocal();
    const dia = await AsyncStorage.getItem(CLAVE_ESTRENO);
    if (!dia) await AsyncStorage.setItem(CLAVE_ESTRENO, hoy);
    return !dia || dia === hoy;
  } catch {
    return false;
  }
}

const CLAVE_SALTO = "widget.salto";

// Qué diseño toca: el del turno más los saltos dados con doble toque. Con el primer salto se acaba el estreno:
// a partir de ahí se recorren todos los diseños, también los quietos.
type Turno = { turno: number; soloAgua: boolean };

async function turnoVisible(): Promise<Turno> {
  const salto = Number(await AsyncStorage.getItem(CLAVE_SALTO).catch(() => null)) || 0;
  return { turno: turnoActual() + salto, soloAgua: salto === 0 && (await enEstreno()) };
}

// Doble toque: siguiente diseño válido para la misma planta y los mismos días.
async function saltar(sel: Seleccion): Promise<void> {
  const antes = await turnoVisible();
  const visto = componer(sel, antes.turno, antes.soloAgua).diseno;
  let salto = antes.turno - turnoActual() + 1;
  for (let i = 0; i < 4 && componer(sel, turnoActual() + salto).diseno === visto; i++) salto++;
  await AsyncStorage.setItem(CLAVE_SALTO, String(salto));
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
  const sel = seleccionar(estados);
  if (props.widgetAction === "WIDGET_CLICK" && props.clickAction === "OTRO_DISENO") await saltar(sel);
  const { turno, soloAgua } = await turnoVisible();
  props.renderWidget(crearWidget(sel, props.widgetInfo, turno, soloAgua));
}

// Para llamar desde la app cuando cambian los datos.
export function actualizarWidget(estados: EstadoPlanta[]): void {
  turnoVisible()
    .then(({ turno, soloAgua }) => requestWidgetUpdate({ widgetName: NOMBRE_WIDGET, renderWidget: (info) => crearWidget(seleccionar(estados), info, turno, soloAgua) }))
    .catch(() => {
      // el widget no está añadido o el módulo no está disponible
    });
}
