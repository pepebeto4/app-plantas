import { StatusBar } from "expo-status-bar";
import { useCallback, useEffect, useMemo, useState } from "react";
import * as Notifications from "expo-notifications";
import { AppState, BackHandler, Linking, Platform, StyleSheet, View } from "react-native";
import { SafeAreaProvider } from "react-native-safe-area-context";
import { calcularEstados } from "./src/calculo";
import { UBICACION } from "./src/core/datos-iniciales";
import { sunPosition } from "./src/core/solar";
import { apuntarCuidado, borrarCuidado } from "./src/core/cuidados";
import { APLAZA, marcarHumeda } from "./src/core/humedad";
import type { Plant } from "./src/core/types";
import { AJUSTES_INICIALES, cargarAjustes, guardarAjustes, type Ajustes } from "./src/data/ajustes";
import { procesarRespuesta } from "./src/data/acciones";
import {
  cambiarPlanta,
  cargarPlantas,
  deshacerUltimoAbono,
  deshacerRiego,
  deshacerUltimoRiego,
  fijarIntervalo,
  guardarPlantas,
  registrarAbono,
  registrarRiego,
} from "./src/data/almacen";
import { reprogramarAvisos } from "./src/data/avisos";
import { climaActual, type EstadoClima } from "./src/data/clima";
import { elegirCopia, guardarCopia } from "./src/data/copia";
import { isoLocal } from "./src/fechas";
import { diaMes, sumar, textoHumeda } from "./src/resumen";
import { avisar, Avisos } from "./src/ui/Aviso";
import { Calendario } from "./src/ui/Calendario";
import { Cuarto, type Momento } from "./src/ui/Cuarto";
import type { Seccion } from "./src/ui/estilo";
import { Ficha } from "./src/ui/Ficha";
import { Regar } from "./src/ui/Regar";
import { Riegos } from "./src/ui/Riegos";
import { Viaje } from "./src/ui/Viaje";
import { actualizarWidget } from "./src/widget/tarea";

export default function App() {
  const [plantas, setPlantas] = useState<Plant[] | null>(null);
  const [clima, setClima] = useState<EstadoClima | null>(null);
  const [cargando, setCargando] = useState(true);
  const [seccion, setSeccion] = useState<Seccion>("cuarto");
  const [abierta, setAbierta] = useState<string | null>(null); // ficha
  const [regando, setRegando] = useState<string | null>(null);
  const [viajando, setViajando] = useState(false);
  const [seleccion, setSeleccion] = useState<string | null>(null); // planta tocada en el cuarto
  const [momento, setMomento] = useState<Momento>(momentoAhora);
  const [ajustes, setAjustes] = useState<Ajustes>(AJUSTES_INICIALES);
  const [dia, setDia] = useState(isoLocal());
  const [pendienteAtajo, setPendienteAtajo] = useState(false);

  const refrescarClima = useCallback(async (forzar: boolean) => {
    setCargando(true);
    setClima(await climaActual(forzar));
    setCargando(false);
  }, []);

  useEffect(() => {
    cargarPlantas().then(setPlantas);
    cargarAjustes().then(setAjustes);
    refrescarClima(false);
    // Al volver a la app: recalcular el día y refrescar el clima si está viejo
    const sub = AppState.addEventListener("change", (estado) => {
      if (estado === "active") {
        // El widget puede haber registrado un riego mientras la app estaba en segundo plano
        cargarPlantas().then(setPlantas);
        setDia(isoLocal());
        setMomento(momentoAhora());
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

  const ajustar = useCallback((cambio: Partial<Ajustes>) => {
    setAjustes((prev) => {
      const nuevos = { ...prev, ...cambio };
      guardarAjustes(nuevos);
      return nuevos;
    });
  }, []);

  // El gesto de volver atrás cierra lo último que se abrió
  useEffect(() => {
    const sub = BackHandler.addEventListener("hardwareBackPress", () => {
      if (regando) setRegando(null);
      else if (abierta) setAbierta(null);
      else if (viajando) setViajando(false);
      else if (seccion === "cuarto" && seleccion) setSeleccion(null);
      else if (seccion !== "cuarto") setSeccion("cuarto");
      else return false;
      return true;
    });
    return () => sub.remove();
  }, [regando, abierta, viajando, seccion, seleccion]);

  // Tocaba, pero la tierra sigue mojada: se aplaza y, si se repite, aprende
  const humeda = (id: string) => {
    const e = estados.find((x) => x.planta.id === id);
    if (!e) return;
    const nueva = marcarHumeda(e.planta, isoLocal());
    actualizar((p) => cambiarPlanta(p, id, () => nueva));
    setRegando(null);
    avisar({
      titulo: "Aún está húmeda",
      texto: textoHumeda(e, nueva.ajuste ?? 0, isoLocal(), APLAZA),
      planta: id,
      opciones: [{ texto: "Vale" }, { texto: "Deshacer", onPress: () => actualizar((p) => cambiarPlanta(p, id, () => e.planta)) }],
    });
  };

  const copia = () => {
    const falla = (que: string) => () => avisar({ titulo: "No ha podido ser", texto: que });
    const recuperar = async () => {
      const c = await elegirCopia();
      if (!c || !plantas) return;
      const antes = { plantas, ajustes };
      const poner = (x: typeof antes) => {
        actualizar((p) => p.map((q) => x.plantas.find((n) => n.id === q.id) ?? q));
        ajustar(x.ajustes);
      };
      const n = c.plantas.reduce((s, p) => s + p.historialRiegos.length, 0);
      avisar({
        titulo: "Recuperar la copia",
        texto: `Es del ${diaMes(c.fecha)} y tiene ${n} ${n === 1 ? "riego" : "riegos"}. Sustituye lo que hay ahora.`,
        opciones: [
          {
            texto: "Recuperar",
            onPress: () => {
              poner(c);
              avisar({ titulo: "Copia recuperada", texto: "Todo está como el día en que la guardaste.", opciones: [{ texto: "Vale" }, { texto: "Deshacer", onPress: () => poner(antes) }] });
            },
          },
          { texto: "Dejarlo como está" },
        ],
      });
    };
    avisar({
      titulo: "Copia de seguridad",
      texto: "Un archivo con los riegos, los abonos, los cuidados y los ajustes. Guárdalo en Drive o envíatelo.",
      opciones: [
        { texto: "Guardar copia", onPress: () => { if (plantas) guardarCopia(plantas, ajustes).catch(falla("No se ha podido crear el archivo.")); } },
        { texto: "Recuperar una", onPress: () => { recuperar().catch(falla("Ese archivo no es una copia de Plantas.")); } },
      ],
    });
  };

  const actual = estados.find((e) => e.planta.id === abierta);
  const enRiego = estados.find((e) => e.planta.id === regando);

  // Riega la planta más urgente cuando se pulsa el atajo del icono; espera a tener datos y clima
  useEffect(() => {
    if (!pendienteAtajo || !plantas || cargando) return;
    setPendienteAtajo(false);
    const toca = estados.find((e) => e.riego.estado === "atrasada" || e.riego.estado === "hoy");
    if (!toca) {
      avisar({ titulo: "Nada que regar", texto: "Ninguna planta toca hoy ni va atrasada." });
      return;
    }
    const id = toca.planta.id;
    actualizar((p) => registrarRiego(p, id, isoLocal()));
    avisar({
      titulo: "Regada",
      texto: `${toca.planta.nombre}, apuntado hoy.`,
      planta: id,
      opciones: [{ texto: "Vale" }, { texto: "Deshacer", onPress: () => actualizar((p) => deshacerUltimoRiego(p, id)) }],
    });
  }, [pendienteAtajo, plantas, cargando, estados, actualizar]);

  const oscura = !enRiego && !actual && !viajando && (seccion !== "cuarto" || (momento === "noche" && !seleccion));
  const tapado = Boolean(enRiego || actual || viajando || seccion !== "cuarto");
  const hoy = isoLocal();
  const viaje = ajustes.viaje && ajustes.viaje.vuelta > hoy && ajustes.viaje.ida > hoy ? ajustes.viaje : { ida: sumar(hoy, 1), vuelta: sumar(hoy, 8) };

  return (
    <SafeAreaProvider>
      <StatusBar style={oscura ? "light" : "dark"} />
      {/* El cuarto sigue montado debajo de las demás pantallas: así no se vuelve a cargar la escena */}
      <View style={StyleSheet.absoluteFill} importantForAccessibility={tapado ? "no-hide-descendants" : "auto"}>
        <Cuarto
          estados={estados}
          momento={momento}
          onMomento={setMomento}
          pared={ajustes.pared}
          onPared={(pared) => ajustar({ pared })}
          seleccion={seleccion}
          onSeleccionar={setSeleccion}
          onRegar={setRegando}
          onFicha={setAbierta}
          onIr={setSeccion}
          lluvia={Boolean(clima?.lluvia && !clima.desactualizado)}
          tapado={tapado}
        />
      </View>
      {tapado && (
        <View style={StyleSheet.absoluteFill}>
          {enRiego ? (
            <Regar
              key={enRiego.planta.id}
              e={enRiego}
              onRegada={() => actualizar((p) => registrarRiego(p, enRiego.planta.id, isoLocal()))}
              onDeshacer={() => actualizar((p) => deshacerRiego(p, enRiego.planta.id, isoLocal()))}
              onHumeda={() => humeda(enRiego.planta.id)}
              onCerrar={() => {
                setRegando(null);
                setSeleccion(null);
              }}
            />
          ) : actual ? (
            <Ficha
              e={actual}
              onVolver={() => setAbierta(null)}
              onRegar={setRegando}
              onApuntar={(fecha) => actualizar((p) => registrarRiego(p, actual.planta.id, fecha))}
              onDeshacer={() => actualizar((p) => deshacerUltimoRiego(p, actual.planta.id))}
              onIntervalo={(dias) => actualizar((p) => fijarIntervalo(p, actual.planta.id, dias))}
              onAbonar={(fecha) => actualizar((p) => registrarAbono(p, actual.planta.id, fecha))}
              onDeshacerAbono={() => actualizar((p) => deshacerUltimoAbono(p, actual.planta.id))}
              onHumeda={humeda}
              onCuidado={(tipo, fecha, hecho) => actualizar((p) => cambiarPlanta(p, actual.planta.id, (q) => (hecho ? apuntarCuidado : borrarCuidado)(q, tipo, fecha)))}
            />
          ) : viajando ? (
            <Viaje estados={estados} viaje={viaje} onViaje={(v) => ajustar({ viaje: v })} />
          ) : seccion === "riegos" ? (
            <Riegos estados={estados} onRegar={setRegando} onFicha={setAbierta} onIr={setSeccion} onCopia={copia} />
          ) : (
            <Calendario estados={estados} onFicha={setAbierta} onViaje={() => setViajando(true)} onIr={setSeccion} />
          )}
        </View>
      )}
      <Avisos />
    </SafeAreaProvider>
  );
}

// Día, tarde o noche según el sol de Bormujos a esta hora
function momentoAhora(): Momento {
  const ahora = new Date();
  const alto = sunPosition(ahora, UBICACION.lat, UBICACION.lon).altitud;
  if (alto < -4) return "noche";
  return alto < 14 && ahora.getHours() >= 12 ? "tarde" : "dia";
}
