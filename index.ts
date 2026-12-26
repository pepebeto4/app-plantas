import { registerRootComponent } from "expo";
import * as Notifications from "expo-notifications";
import * as TaskManager from "expo-task-manager";
import { registerWidgetTaskHandler } from "react-native-android-widget";
import App from "./App";
import { procesarRespuesta, TAREA_NOTIFICACIONES } from "./src/data/acciones";
import { widgetTaskHandler } from "./src/widget/tarea";

// Botón "Regada" / "Abonada" de las notificaciones con la app cerrada (solo Android)
TaskManager.defineTask<Notifications.NotificationTaskPayload>(TAREA_NOTIFICACIONES, async ({ data, error }) => {
  if (error || !data || !("actionIdentifier" in data)) return;
  await procesarRespuesta(data as Notifications.NotificationResponse);
});
Notifications.registerTaskAsync(TAREA_NOTIFICACIONES).catch(() => {
  // plataforma sin soporte de tareas en segundo plano
});

registerRootComponent(App);
registerWidgetTaskHandler(widgetTaskHandler);
