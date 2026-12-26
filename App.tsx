import { StatusBar } from "expo-status-bar";
import { useCallback, useEffect, useMemo, useState } from "react";
import * as Notifications from "expo-notifications";
import { Alert, AppState, Linking, Platform, Pressable, StyleSheet, Text, View } from "react-native";
import { SafeAreaProvider, SafeAreaView } from "react-native-safe-area-context";
import { calcularEstados } from "./src/calculo";
import type { Plant } from "./src/core/types";
import { procesarRespuesta } from "./src/data/acciones";
import {
  cargarPlantas,
  deshacerUltimoAbono,
  deshacerUltimoRiego,
  fijarIntervalo,
  fijarIntervaloAbono,
  guardarPlantas,
  registrarAbono,
  registrarRiego,
} from "./src/data/almacen";
import { reprogramarAvisos } from "./src/data/avisos";
import { climaActual, type EstadoClima } from "./src/data/clima";
import { isoLocal } from "./src/fechas";
import { Cuarto } from "./src/ui/Cuarto";
import { Ficha } from "./src/ui/Ficha";
import { Lista } from "./src/ui/Lista";
import { useTema } from "./src/ui/tema";
import { actualizarWidget } from "./src/widget/tarea";

export default function App() {
  const t = useTema();
  const [plantas, setPlantas] = useState<Plant[] | null>(null);
  const [clima, setClima] = useState<EstadoClima | null>(null);
  const [cargando, setCargando] = useState(true);
  const [abierta, setAbierta] = useState<string | null>(null);
  const [pestana, setPestana] = useState<"cuarto" | "riegos">("cuarto");
  const [seleccion, setSeleccion] = useState<string | null>(null);
  const [dia, setDia] = useState(isoLocal());
  const [pendienteAtajo, setPendienteAtajo] = useState(false);

  const refrescarClima = useCallback(async (forzar: boolean) => {
    setCargando(true);
    setClima(await climaActual(forzar));
    setCargando(false);
  }, []);

  useEffect(() => {
    cargarPlantas().then(setPlantas);
    refrescarClima(false);
    // Al volver a la app: recalcular el día y refrescar el clima si está viejo
    const sub = AppState.addEventListener("change", (estado) => {
      if (estado === "active") {
        // El widget puede haber registrado un riego mientras la app estaba en segundo plano
        cargarPlantas().then(setPlantas);
        setDia(isoLocal());
        refrescarClima(false);
      }
    });
    return () => sub.remove();
  }, [refrescarClima]);

  // Atajo de pulsación larga "Regar la que toca" (enlace plantas://regar) y botones de las notificaciones
  useEffect(() => {
    const alAbrirEnlace = (url: string | null | undefined) => {
      if (url && url.startsWith("plantas://regar")) setPendienteAtajo(true);
    };
    Linking.getInitialURL().then(alAbrirEnlace).catch(() => undefined);
    const enlace = Linking.addEventListener("url", ({ url }) => alAbrirEnlace(url));
    const respuesta = Notifications.addNotificationResponseReceivedListener((r) => {
      procesarRespuesta(r)
        .then(() => cargarPlantas().then(setPlantas))
        .catch(() => undefined);
    });
    return () => {
      enlace.remove();
      respuesta.remove();
    };
  }, []);

  const estados = useMemo(
    () => (plantas ? calcularEstados(plantas, clima?.dias ?? []) : []),
    // `dia` fuerza el recálculo al cambiar de fecha
    // eslint-disable-next-line react-hooks/exhaustive-deps
    [plantas, clima, dia],
  );

  useEffect(() => {
    if (plantas) reprogramarAvisos(estados, clima?.dias ?? []);
  }, [estados, plantas, clima]);

  // Mantiene el widget de la pantalla de inicio al día
  useEffect(() => {
    if (plantas && Platform.OS === "android") actualizarWidget(estados);
  }, [estados, plantas]);

  const actualizar = useCallback((cambio: (p: Plant[]) => Plant[]) => {
    setPlantas((prev) => {
      if (!prev) return prev;
      const nuevas = cambio(prev);
      guardarPlantas(nuevas);
      return nuevas;
    });
  }, []);

  const actual = estados.find((e) => e.planta.id === abierta);

  const regarHoy = (id: string) => actualizar((p) => registrarRiego(p, id, isoLocal()));

  // Riega la planta más urgente cuando se pulsa el atajo del icono; espera a tener datos y clima
  useEffect(() => {
    if (!pendienteAtajo || !plantas || cargando) return;
    setPendienteAtajo(false);
    const toca = estados.find((e) => e.riego.estado === "atrasada" || e.riego.estado === "hoy");
    if (!toca) {
      Alert.alert("Nada que regar", "Ninguna planta toca hoy ni va atrasada.");
      return;
    }
    const id = toca.planta.id;
    actualizar((p) => registrarRiego(p, id, isoLocal()));
    Alert.alert(`Regada: ${toca.planta.nombre}`, "Anotado hoy.", [
      { text: "Deshacer", style: "cancel", onPress: () => actualizar((p) => deshacerUltimoRiego(p, id)) },
      { text: "Vale" },
    ]);
  }, [pendienteAtajo, plantas, cargando, estados, actualizar]);
  const pendientes = estados.filter((e) => e.riego.estado === "atrasada" || e.riego.estado === "hoy").length;

  return (
    <SafeAreaProvider>
      <SafeAreaView style={{ flex: 1, backgroundColor: t.fondo }} edges={["top", "left", "right", "bottom"]}>
        <StatusBar style="auto" />
        {actual ? (
          <Ficha
            e={actual}
            onVolver={() => setAbierta(null)}
            onRegar={(fecha) => actualizar((p) => registrarRiego(p, actual.planta.id, fecha))}
            onDeshacer={() => actualizar((p) => deshacerUltimoRiego(p, actual.planta.id))}
            onIntervalo={(dias) => actualizar((p) => fijarIntervalo(p, actual.planta.id, dias))}
            onAbonar={(fecha) => actualizar((p) => registrarAbono(p, actual.planta.id, fecha))}
            onDeshacerAbono={() => actualizar((p) => deshacerUltimoAbono(p, actual.planta.id))}
            onIntervaloAbono={(dias) => actualizar((p) => fijarIntervaloAbono(p, actual.planta.id, dias))}
          />
        ) : (
          <>
            {/* El cuarto se vuelve a crear al volver a la pestaña: un WebView oculto pierde el contexto WebGL en iOS */}
            {pestana === "cuarto" && (
              <View style={{ flex: 1 }}>
                <Cuarto
                  estados={estados}
                  seleccion={seleccion}
                  onSeleccionar={setSeleccion}
                  onRegar={regarHoy}
                  onAbrirFicha={setAbierta}
                />
              </View>
            )}
            {pestana === "riegos" && (
              <Lista
                estados={estados}
                clima={clima}
                cargando={cargando || !plantas}
                onRefrescar={() => refrescarClima(true)}
                onAbrir={setAbierta}
                onRegar={regarHoy}
              />
            )}
            <View style={[barra.contenedor, { borderTopColor: t.linea, backgroundColor: t.fondo }]}>
              {([
                ["cuarto", "Cuarto"],
                ["riegos", pendientes ? `Riegos · ${pendientes}` : "Riegos"],
              ] as const).map(([id, texto]) => (
                <Pressable
                  key={id}
                  onPress={() => setPestana(id)}
                  style={barra.boton}
                  accessibilityRole="tab"
                  accessibilityState={{ selected: pestana === id }}
                >
                  <Text style={[barra.texto, { color: pestana === id ? t.acento : t.tenue }]}>{texto}</Text>
                </Pressable>
              ))}
            </View>
          </>
        )}
      </SafeAreaView>
    </SafeAreaProvider>
  );
}

const barra = StyleSheet.create({
  contenedor: { flexDirection: "row", borderTopWidth: StyleSheet.hairlineWidth },
  boton: { flex: 1, alignItems: "center", paddingVertical: 12 },
  texto: { fontSize: 15, fontWeight: "600" },
});
