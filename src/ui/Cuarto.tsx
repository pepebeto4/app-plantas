import { useEffect, useMemo, useRef, useState } from "react";
import { Pressable, StyleSheet, View } from "react-native";
import { WebView, type WebViewMessageEvent } from "react-native-webview";
import type { EstadoPlanta } from "../calculo";
import { htmlEscena } from "../escena/html";
import { isoLocal } from "../fechas";
import { fraseAgua, nombres, titularCuarto } from "../resumen";
import { Boton, BotonRedondo, colorDe, Dibujo, Nav, T, Titular, useMedidas, type Medidas, type Seccion } from "./estilo";

export type Momento = "dia" | "tarde" | "noche";
const MOMENTOS: { id: Momento; nombre: string; tinta: string; fondo: string }[] = [
  { id: "dia", nombre: "Día", tinta: "#0C3B33", fondo: "#7FDCC4" },
  { id: "tarde", nombre: "Tarde", tinta: "#4A1530", fondo: "#FFB35C" },
  { id: "noche", nombre: "Noche", tinta: "#FFFFFF", fondo: "#27337A" },
];
export const PAREDES = ["#2F9C8F", "#FF9D7A", "#B9A6FF", "#2F56C6", "#FFF7EA"];

// Cuánto se mustia en el cuarto: nada hasta que le toca, algo ese día y cada vez más si va tarde
const sed = (d: number | null) => (d === null || d > 0 ? 0 : Math.min(1, 0.22 + -d * 0.14));

interface Props {
  lluvia: boolean; // llueve ahora en Bormujos
  tapado: boolean; // hay otra pantalla encima: la escena se para
  estados: EstadoPlanta[];
  momento: Momento;
  onMomento: (m: Momento) => void;
  pared: number;
  onPared: (n: number) => void;
  seleccion: string | null;
  onSeleccionar: (id: string | null) => void;
  onRegar: (id: string) => void;
  onFicha: (id: string) => void;
  onIr: (s: Seccion) => void;
}

export function Cuarto(p: Props) {
  const m = useMedidas();
  const web = useRef<WebView>(null);
  const [lista, setLista] = useState(0);
  const momento = MOMENTOS.find((x) => x.id === p.momento) ?? MOMENTOS[0];
  const html = useMemo(() => htmlEscena(momento.fondo), []); // eslint-disable-line react-hooks/exhaustive-deps

  const datos = useMemo(
    () => JSON.stringify({ momento: p.momento, pared: PAREDES[p.pared % PAREDES.length], seleccion: p.seleccion, lluvia: p.lluvia, parado: p.tapado, sed: Object.fromEntries(p.estados.map((e) => [e.planta.id, sed(e.riego.diasRestantes)])), centro: (346 + m.arriba) / m.alto, centroPlanta: (300 + m.arriba / 2) / m.alto }),
    [p.momento, p.pared, p.seleccion, p.lluvia, p.tapado, p.estados, m.arriba, m.alto],
  );
  useEffect(() => {
    if (lista) web.current?.injectJavaScript(`window.recibir(${datos});true;`);
  }, [datos, lista]);

  const alMensaje = (ev: WebViewMessageEvent) => {
    try {
      const x = JSON.parse(ev.nativeEvent.data) as { tipo: string; id?: string | null };
      if (x.tipo === "listo") setLista((n) => n + 1);
      if (x.tipo === "tocar") p.onSeleccionar(x.id ?? null);
    } catch {
      // mensaje no reconocido
    }
  };

  const actual = p.estados.find((e) => e.planta.id === p.seleccion);
  const [titulo, texto] = titularCuarto(p.estados, p.momento === "noche");

  return (
    <View style={{ flex: 1, backgroundColor: momento.fondo }}>
      <WebView
        ref={web}
        source={{ html, baseUrl: "" }}
        originWhitelist={["*"]}
        onMessage={alMensaje}
        onRenderProcessGone={() => web.current?.reload()}
        scrollEnabled={false}
        overScrollMode="never"
        bounces={false}
        javaScriptEnabled
        textZoom={100}
        style={[StyleSheet.absoluteFill, { backgroundColor: momento.fondo }]}
        containerStyle={StyleSheet.absoluteFill}
      />
      {actual ? (
        <>
          <BotonRedondo m={m} icono="volver" voz="Volver al cuarto entero" onPress={() => p.onSeleccionar(null)} fondo="#FFFFFF" color="#2A1466" style={{ position: "absolute", left: m.e(16), top: m.e(28 + m.arriba) }} />
          <Tarjeta m={m} e={actual} onRegar={p.onRegar} onFicha={p.onFicha} />
        </>
      ) : (
        <>
          <Titular m={m} titulo={titulo} texto={texto} color={momento.tinta} />
          <View style={{ flex: 1 }} pointerEvents="none" />
          <View style={{ paddingHorizontal: m.e(16), paddingBottom: m.e(26), gap: m.e(12) }}>
            <View style={{ flexDirection: "row", gap: m.e(6) }}>
              {p.estados.map((e) => {
                const c = colorDe(e.planta.id);
                const d = e.riego.diasRestantes;
                return (
                  <Pressable
                    key={e.planta.id}
                    onPress={() => p.onSeleccionar(e.planta.id)}
                    accessibilityRole="button"
                    accessibilityLabel={`${nombres(e.planta.id).corto}, ${d === null ? "sin apuntar" : d < 0 ? `${-d} días tarde` : d === 0 ? "le toca hoy" : `en ${d} días`}`}
                    style={{ flex: 1, height: m.e(76), borderRadius: m.e(20), backgroundColor: c.fondo, alignItems: "center", justifyContent: "flex-end", paddingBottom: m.e(5) }}
                  >
                    <View pointerEvents="none" style={{ position: "absolute", left: m.e(5), right: m.e(5), top: -m.e(8), height: m.e(52) }}>
                      <Dibujo id={e.planta.id} style={{ width: "100%", height: "100%" }} />
                    </View>
                    <T k={m.k} s={18} w={900} l={1.05} c={c.tinta} lineas={1}>{d === null ? "?" : d <= 0 ? (d === 0 ? "Hoy" : `−${-d}`) : d}</T>
                  </Pressable>
                );
              })}
            </View>
            <View style={{ flexDirection: "row", gap: m.e(10), alignItems: "center" }}>
              <View style={{ flex: 1, flexDirection: "row", padding: m.e(3), borderRadius: m.e(25), backgroundColor: p.momento === "noche" ? "rgba(255,255,255,0.18)" : "rgba(255,255,255,0.5)" }}>
                {MOMENTOS.map((x) => {
                  const on = x.id === p.momento;
                  return (
                    <Pressable key={x.id} onPress={() => p.onMomento(x.id)} accessibilityRole="button" accessibilityState={{ selected: on }} style={{ flex: 1, height: m.e(44), borderRadius: m.e(22), alignItems: "center", justifyContent: "center", backgroundColor: on ? "#FFFFFF" : "transparent" }}>
                      <T k={m.k} s={15} w={700} c={on ? "#0C3B33" : momento.tinta}>{x.nombre}</T>
                    </Pressable>
                  );
                })}
              </View>
              <Pressable onPress={() => p.onPared((p.pared + 1) % PAREDES.length)} accessibilityRole="button" accessibilityLabel="Cambiar el color de las paredes" style={{ width: m.e(50), height: m.e(50), borderRadius: m.e(25), borderWidth: m.e(4), borderColor: "#FFFFFF", backgroundColor: PAREDES[p.pared % PAREDES.length] }} />
            </View>
          </View>
          <Nav m={m} activa="cuarto" color={momento.tinta} onIr={p.onIr} />
        </>
      )}
    </View>
  );
}

function Tarjeta({ m, e, onRegar, onFicha }: { m: Medidas; e: EstadoPlanta; onRegar: (id: string) => void; onFicha: (id: string) => void }) {
  const c = colorDe(e.planta.id);
  const d = e.riego.diasRestantes;
  const [cifra, texto] = d === null ? ["?", "sin\napuntar"] : d === 0 ? ["HOY", "le toca\nbeber"] : d < 0 ? [String(-d), d === -1 ? "día\ntarde" : "días\ntarde"] : [String(d), d === 1 ? "día\nle queda" : "días\nle quedan"];
  return (
    <View style={{ position: "absolute", left: 0, right: 0, bottom: 0, height: m.e(336 + m.abajo), borderTopLeftRadius: m.e(40), borderTopRightRadius: m.e(40), backgroundColor: c.fondo, paddingHorizontal: m.e(24), paddingTop: m.e(24) }}>
      <T k={m.k} s={22} w={800} l={1.05} c={c.tinta} lineas={1}>{e.planta.nombre}</T>
      <View style={{ flexDirection: "row", alignItems: "flex-end", gap: m.e(12), marginTop: m.e(10) }}>
        <T k={m.k} s={cifra === "HOY" ? 96 : 124} w={900} l={0.8} c={c.tinta} style={{ letterSpacing: -4 * m.k }}>{cifra}</T>
        <T k={m.k} s={26} w={800} l={1.04} c={c.tinta} style={{ paddingBottom: m.e(4) }}>{texto}</T>
      </View>
      <T k={m.k} s={18} w={600} l={1.2} c={c.tinta} lineas={1} style={{ marginTop: m.e(20) }}>{fraseAgua(e, isoLocal())}</T>
      <View style={{ position: "absolute", left: m.e(16), right: m.e(16), bottom: m.e(28 + m.abajo), flexDirection: "row", gap: m.e(8) }}>
        <Boton m={m} texto="Regar ya" onPress={() => onRegar(e.planta.id)} fondo={c.tinta} color="#FFFFFF" alto={60} s={21} style={{ flex: 1 }} />
        <Boton m={m} texto="Ficha" onPress={() => onFicha(e.planta.id)} fondo="#FFFFFF" color={c.tinta} alto={60} style={{ width: m.e(112) }} />
      </View>
    </View>
  );
}
