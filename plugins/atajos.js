// Atajo de Android (pulsación larga en el icono): "Regar la que toca".
// Abre la app con el enlace plantas://regar, que App.tsx convierte en el riego de la planta más urgente.
const fs = require("fs");
const path = require("path");
const { AndroidConfig, withAndroidManifest, withDangerousMod, withStringsXml } = require("expo/config-plugins");

const ENLACE = "plantas://regar";

function withAtajoManifest(config) {
  return withAndroidManifest(config, (c) => {
    const actividad = AndroidConfig.Manifest.getMainActivityOrThrow(c.modResults);
    const meta = actividad["meta-data"] ?? [];
    if (!meta.some((m) => m.$["android:name"] === "android.app.shortcuts")) {
      meta.push({ $: { "android:name": "android.app.shortcuts", "android:resource": "@xml/shortcuts" } });
    }
    actividad["meta-data"] = meta;
    return c;
  });
}

function withAtajoTextos(config) {
  return withStringsXml(config, (c) => {
    c.modResults = AndroidConfig.Strings.setStringItem(
      [{ $: { name: "atajo_regar_corto", translatable: "false" }, _: "Regar la que toca" }],
      c.modResults,
    );
    c.modResults = AndroidConfig.Strings.setStringItem(
      [{ $: { name: "atajo_regar_largo", translatable: "false" }, _: "Regar la planta que toca ahora" }],
      c.modResults,
    );
    return c;
  });
}

function withAtajoXml(config) {
  return withDangerousMod(config, [
    "android",
    async (c) => {
      const paquete = c.android?.package;
      if (!paquete) throw new Error("atajos: falta android.package en app.json");
      const dir = path.join(c.modRequest.platformProjectRoot, "app", "src", "main", "res", "xml");
      fs.mkdirSync(dir, { recursive: true });
      const xml = `<?xml version="1.0" encoding="utf-8"?>
<shortcuts xmlns:android="http://schemas.android.com/apk/res/android">
  <shortcut
    android:shortcutId="regar"
    android:enabled="true"
    android:icon="@mipmap/ic_launcher"
    android:shortcutShortLabel="@string/atajo_regar_corto"
    android:shortcutLongLabel="@string/atajo_regar_largo">
    <intent
      android:action="android.intent.action.VIEW"
      android:targetPackage="${paquete}"
      android:targetClass="${paquete}.MainActivity"
      android:data="${ENLACE}" />
  </shortcut>
</shortcuts>
`;
      fs.writeFileSync(path.join(dir, "shortcuts.xml"), xml);
      return c;
    },
  ]);
}

module.exports = (config) => withAtajoXml(withAtajoTextos(withAtajoManifest(config)));
