// Acciones de los botones de las notificaciones. Se ejecutan con la app cerrada (tarea en segundo plano)
// o abierta (escucha en App.tsx); son idempotentes, así que ejecutarse dos veces no duplica el registro.
import * as Notifications from "expo-notifications";
import { calcularEstados } from "../calculo";
import { marcarHumeda } from "../core/humedad";
import { isoLocal } from "../fechas";
import { actualizarWidget } from "../widget/tarea";
import { cambiarPlanta, cargarPlantas, guardarPlantas, registrarAbono, registrarRiego } from "./almacen";
import { ACCION_ABONADA, ACCION_HUMEDA, ACCION_REGADA, reprogramarAvisos, type DatosAviso } from "./avisos";
import { climaActual } from "./clima";

export const TAREA_NOTIFICACIONES = "plantas-acciones-notificacion";

export async function procesarRespuesta(r: Notifications.NotificationResponse): Promise<void> {
  const datos = r.notification.request.content.data as Partial<DatosAviso> | undefined;
  const ids = datos?.ids;
  const regar = r.actionIdentifier === ACCION_REGADA && datos?.tipo === "riego";
  const abonar = r.actionIdentifier === ACCION_ABONADA && datos?.tipo === "abono";
  const humeda = r.actionIdentifier === ACCION_HUMEDA && datos?.tipo === "riego";
  if (!ids?.length || (!regar && !abonar && !humeda)) return;

  let plantas = await cargarPlantas();
  const hoy = isoLocal();
  for (const id of ids) plantas = regar ? registrarRiego(plantas, id, hoy) : humeda ? cambiarPlanta(plantas, id, (p) => marcarHumeda(p, hoy)) : registrarAbono(plantas, id, hoy);
  await guardarPlantas(plantas);

  try {
    await Notifications.dismissNotificationAsync(r.notification.request.identifier);
    const clima = await climaActual(false);
    const estados = calcularEstados(plantas, clima?.dias ?? []);
    await reprogramarAvisos(estados, clima?.dias ?? []);
    actualizarWidget(estados);
  } catch {
    // el registro ya está guardado; los avisos se reprograman al abrir la app
  }
}
