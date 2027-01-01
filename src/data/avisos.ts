// Avisos locales: riego, abonado y alertas de clima. Se reprograman enteros cada vez que cambian los datos.
import * as Notifications from "expo-notifications";
import type { EstadoPlanta } from "../calculo";
import { alertasClima } from "../core/alertas";
import type { TipoCuidado, WeatherDay } from "../core/types";
import { fechaLegible, isoLocal } from "../fechas";
import { nombres } from "../resumen";

const HACER: Record<TipoCuidado, (id: string) => string> = {
  girar: (id) => `girar ${nombres(id).el}`,
  limpiar: (id) => `limpiar las hojas ${nombres(id).del}`,
  trasplantar: (id) => `trasplantar ${nombres(id).el}`,
};

const HORA_AVISO = 10; // riego y abonado a las 10:00
const HORA_ALERTA = 9; // alertas de clima a las 9:00

export const CATEGORIA_RIEGO_UNA = "riego-una";
export const CATEGORIA_RIEGO_VARIAS = "riego-varias";
export const CATEGORIA_ABONO = "abono";
export const ACCION_REGADA = "REGADA";
export const ACCION_ABONADA = "ABONADA";
export const ACCION_HUMEDA = "HUMEDA";

export type DatosAviso = { tipo: "riego" | "abono" | "clima" | "cuidado"; ids?: string[] };

Notifications.setNotificationHandler({
  handleNotification: async () => ({
    shouldShowBanner: true,
    shouldShowList: true,
    shouldPlaySound: true,
    shouldSetBadge: false,
  }),
});

let preparado: boolean | null = null;

async function prepararNotificaciones(): Promise<boolean> {
  if (preparado !== null) return preparado;
  // Android 8+ exige un canal; Android 13+ pide el permiso al crearlo/solicitarlo
  await Notifications.setNotificationChannelAsync("riegos", {
    name: "Riegos",
    importance: Notifications.AndroidImportance.HIGH,
  });
  await Notifications.setNotificationChannelAsync("cuidados", {
    name: "Abonado, cuidados y clima",
    importance: Notifications.AndroidImportance.DEFAULT,
  });
  // Botones de las notificaciones. Sin abrir la app: la acción se procesa en segundo plano.
  const sinAbrir = { opensAppToForeground: false };
  await Notifications.setNotificationCategoryAsync(CATEGORIA_RIEGO_UNA, [
    { identifier: ACCION_REGADA, buttonTitle: "Regada", options: sinAbrir },
    { identifier: ACCION_HUMEDA, buttonTitle: "Aún está húmeda", options: sinAbrir },
  ]);
  await Notifications.setNotificationCategoryAsync(CATEGORIA_RIEGO_VARIAS, [
    { identifier: ACCION_REGADA, buttonTitle: "Todas regadas", options: sinAbrir },
  ]);
  await Notifications.setNotificationCategoryAsync(CATEGORIA_ABONO, [
    { identifier: ACCION_ABONADA, buttonTitle: "Abonada", options: sinAbrir },
  ]);
  const actual = await Notifications.getPermissionsAsync();
  if (actual.granted) return (preparado = true);
  const pedido = await Notifications.requestPermissionsAsync({
    ios: { allowAlert: true, allowBadge: false, allowSound: true },
  });
  return (preparado = pedido.granted);
}

function fechaA(iso: string, hora: number): Date {
  const [y, m, d] = iso.split("-").map(Number);
  return new Date(y, m - 1, d, hora, 0, 0);
}

// Agrupa por día: un solo aviso con todas las plantas que tocan ese día.
function agruparPorDia(
  items: { dia: string; id: string; nombre: string }[],
  ahora: Date,
): Map<string, { ids: string[]; nombres: string[] }> {
  const manana = new Date(ahora);
  manana.setDate(manana.getDate() + 1);
  const porDia = new Map<string, { ids: string[]; nombres: string[] }>();
  for (const it of items) {
    // Si ya pasó la hora del aviso (atrasada u hoy tarde), se avisa mañana
    const dia = fechaA(it.dia, HORA_AVISO) <= ahora ? isoLocal(manana) : it.dia;
    const g = porDia.get(dia) ?? { ids: [], nombres: [] };
    g.ids.push(it.id);
    g.nombres.push(it.nombre);
    porDia.set(dia, g);
  }
  return porDia;
}

export async function reprogramarAvisos(estados: EstadoPlanta[], clima: WeatherDay[] = []): Promise<number> {
  try {
    if (!(await prepararNotificaciones())) return 0;
    await Notifications.cancelAllScheduledNotificationsAsync();
    const ahora = new Date();
    let n = 0;

    const riegos = estados
      .filter((e) => e.riego.proximoRiego)
      .map((e) => ({ dia: e.riego.proximoRiego as string, id: e.planta.id, nombre: e.planta.nombre }));
    for (const [dia, g] of agruparPorDia(riegos, ahora)) {
      const datos: DatosAviso = { tipo: "riego", ids: g.ids };
      await Notifications.scheduleNotificationAsync({
        content: {
          title: g.nombres.length === 1 ? `Toca regar: ${g.nombres[0]}` : `Toca regar ${g.nombres.length} plantas`,
          body: g.nombres.join(", "),
          data: datos,
          categoryIdentifier: g.ids.length === 1 ? CATEGORIA_RIEGO_UNA : CATEGORIA_RIEGO_VARIAS,
        },
        trigger: { type: Notifications.SchedulableTriggerInputTypes.DATE, date: fechaA(dia, HORA_AVISO), channelId: "riegos" },
      });
      n++;
    }

    const abonos = estados
      .filter((e) => e.abono.activo && e.abono.proximo)
      .map((e) => ({ dia: e.abono.proximo as string, id: e.planta.id, nombre: e.planta.nombre }));
    for (const [dia, g] of agruparPorDia(abonos, ahora)) {
      const datos: DatosAviso = { tipo: "abono", ids: g.ids };
      await Notifications.scheduleNotificationAsync({
        content: {
          title: g.nombres.length === 1 ? `Toca abonar: ${g.nombres[0]}` : `Toca abonar ${g.nombres.length} plantas`,
          body: g.nombres.join(", "),
          data: datos,
          categoryIdentifier: CATEGORIA_ABONO,
        },
        trigger: { type: Notifications.SchedulableTriggerInputTypes.DATE, date: fechaA(dia, HORA_AVISO), channelId: "cuidados" },
      });
      n++;
    }

    // Girar, limpiar y trasplantar: solo lo que ya se apuntó alguna vez
    const cuidados = estados.flatMap((e) =>
      e.cuidados.filter((c) => c.proximo).map((c) => ({ dia: c.proximo as string, id: e.planta.id, nombre: HACER[c.tipo](e.planta.id) })),
    );
    for (const [dia, g] of agruparPorDia(cuidados, ahora)) {
      const datos: DatosAviso = { tipo: "cuidado", ids: g.ids };
      const texto = g.nombres.join(", ");
      await Notifications.scheduleNotificationAsync({
        content: { title: g.nombres.length === 1 ? "Un cuidado pendiente" : `${g.nombres.length} cuidados pendientes`, body: texto.charAt(0).toUpperCase() + texto.slice(1) + ".", data: datos },
        trigger: { type: Notifications.SchedulableTriggerInputTypes.DATE, date: fechaA(dia, HORA_AVISO), channelId: "cuidados" },
      });
      n++;
    }

    // Alertas de calor y frío: a las 9:00 mientras dure la alerta dentro del horizonte de previsión
    const manana = new Date(ahora);
    manana.setDate(manana.getDate() + 1);
    const proximas9 = fechaA(isoLocal(ahora), HORA_ALERTA) > ahora ? isoLocal(ahora) : isoLocal(manana);
    for (const a of alertasClima(clima, isoLocal(ahora))) {
      if (proximas9 > a.ultima) continue;
      const datos: DatosAviso = { tipo: "clima" };
      await Notifications.scheduleNotificationAsync({
        content: { title: a.titulo, body: `${fechaLegible(a.fecha)}. ${a.texto}`, data: datos },
        trigger: { type: Notifications.SchedulableTriggerInputTypes.DATE, date: fechaA(proximas9, HORA_ALERTA), channelId: "cuidados" },
      });
      n++;
    }
    return n;
  } catch {
    return 0;
  }
}
