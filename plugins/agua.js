// Añade a react-native-android-widget la capa de agua animada (nativo/agua) antes de compilar.
const fs = require("fs");
const path = require("path");
const { withDangerousMod } = require("expo/config-plugins");

const LLAMADA = "AguaCapa.poner(appContext, remoteWidgetView, widgetWithViews.getClickableViews(), imagenAgua);";

function cambiar(texto, viejo, nuevo) {
  if (texto.split(viejo).length !== 2) throw new Error(`agua: react-native-android-widget ha cambiado, no encuentro: ${viejo}`);
  return texto.replace(viejo, nuevo);
}

module.exports = function withAgua(config) {
  return withDangerousMod(config, [
    "android",
    async (c) => {
      const raiz = c.modRequest.projectRoot;
      const lib = path.join(path.dirname(require.resolve("react-native-android-widget/package.json", { paths: [raiz] })), "android", "src", "main");
      const origen = path.join(raiz, "nativo", "agua");
      const java = path.join(lib, "java", "com", "reactnativeandroidwidget");
      for (const tipo of ["anim", "drawable", "drawable-nodpi", "layout", "raw"]) {
        const destino = path.join(lib, "res", tipo);
        fs.mkdirSync(destino, { recursive: true });
        for (const f of fs.readdirSync(path.join(origen, tipo))) fs.copyFileSync(path.join(origen, tipo, f), path.join(destino, f));
      }
      for (const f of ["AguaCapa.java", "ToqueDoble.java"]) fs.copyFileSync(path.join(origen, f), path.join(java, f));
      const archivo = path.join(java, "RNWidget.java");
      let t = fs.readFileSync(archivo, "utf8").replace(/\r\n/g, "\n");
      if (!t.includes(LLAMADA)) {
        t = cambiar(t, "addClickableAreas(widgetId, remoteWidgetView, widgetWithViews);", "addClickableAreas(widgetId, remoteWidgetView, widgetWithViews, bitmapUri);");
        t = cambiar(
          t,
          "private void addClickableAreas(int widgetId, RemoteViews remoteWidgetView, WidgetWithViews widgetWithViews) {\n        remoteWidgetView.removeAllViews(R.id.rn_widget_clickable_container);",
          `private void addClickableAreas(int widgetId, RemoteViews remoteWidgetView, WidgetWithViews widgetWithViews, Uri imagenAgua) {\n        remoteWidgetView.removeAllViews(R.id.rn_widget_clickable_container);\n        ${LLAMADA}`,
        );
        fs.writeFileSync(archivo, t);
      }
      // La librería gasta el primer toque en medir el tamaño real del widget: que «Regada» funcione también en ese toque.
      const receptor = path.join(java, "RNWidgetProvider.java");
      let r = fs.readFileSync(receptor, "utf8").replace(/\r\n/g, "\n");
      if (!r.includes('"REGAR"')) {
        r = cambiar(
          r,
          "            RNWidgetSizing.updateStoredSize(context, widgetId);\n            Data resizeData",
          '            RNWidgetSizing.updateStoredSize(context, widgetId);\n            if ("REGAR".equals(incomingIntent.getStringExtra("clickAction"))) {\n                handleWidgetClick(context, incomingIntent, widgetId);\n                return;\n            }\n            Data resizeData',
        );
        fs.writeFileSync(receptor, r);
      }
      // Un toque abre la app; dos seguidos cambian de diseño (ToqueDoble.java).
      if (!r.includes("ToqueDoble")) {
        r = cambiar(
          r,
          "        if (RNWidgetSizing.correct(context, widgetId, incomingIntent)) {",
          `        if ("OPEN_APP".equals(incomingIntent.getStringExtra("clickAction"))) {
            if (RNWidgetSizing.correct(context, widgetId, incomingIntent)) {
                RNWidgetSizing.updateStoredSize(context, widgetId);
                RNWidgetJsCommunication.startBackgroundTask(context, RNWidgetJsCommunication.buildData(context, getClass().getSimpleName(), widgetId, "WIDGET_RESIZED"));
            }
            final Context app = context.getApplicationContext();
            ToqueDoble.recibir(() -> openApp(app), () -> {
                Intent otro = new Intent(incomingIntent);
                otro.putExtra("clickAction", "OTRO_DISENO");
                handleWidgetClick(app, otro, widgetId);
            });
            return;
        }

        if (RNWidgetSizing.correct(context, widgetId, incomingIntent)) {`,
        );
        r = cambiar(r, "            context.startActivity(launchIntent);", "            launchIntent.addFlags(Intent.FLAG_ACTIVITY_NEW_TASK);\n            context.startActivity(launchIntent);");
        fs.writeFileSync(receptor, r);
      }
      return c;
    },
  ]);
};
