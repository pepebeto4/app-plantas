import { useEffect, useRef, useState } from "react";
import { AccessibilityInfo, Animated, Easing, Pressable, StyleSheet, Vibration, View } from "react-native";
import Svg, { Defs, LinearGradient, Path, Rect, Stop } from "react-native-svg";
import type { EstadoPlanta } from "../calculo";
import { isoLocal } from "../fechas";
import { diaMes, intervalo, nombres, sumar } from "../resumen";
import { colorDe, Dibujo, T, useMedidas } from "./estilo";

const REPOSO = 0.36; // agua antes de pulsar, como fracción de la pantalla
const LLENAR = 1500; // ms de pulsación para llenarla

interface Props {
  e: EstadoPlanta;
  onRegada: () => void; // se llena: apunta el riego de hoy
  onDeshacer: () => void;
  onCerrar: () => void;
  onHumeda: () => void; // tocaba, pero la tierra sigue mojada
}

export function Regar({ e, onRegada, onDeshacer, onCerrar, onHumeda }: Props) {
  const m = useMedidas();
  const c = colorDe(e.planta.id);
  const [hecho, setHecho] = useState(false);
  const nivel = useRef(new Animated.Value(REPOSO)).current;
  const ola = useRef(new Animated.Value(0)).current;
  const llena = useRef(false);
  const tocado = useRef(false); // soltar el dedo con el que se llenó no cuenta como «Deshacer»
  const cierre = useRef<ReturnType<typeof setTimeout> | null>(null);
  const H = m.e(m.alto);
  const L = m.e(390);

  useEffect(() => {
    let bucle: Animated.CompositeAnimation | null = null;
    AccessibilityInfo.isReduceMotionEnabled().then((quieto) => {
      if (quieto) return;
      bucle = Animated.loop(Animated.timing(ola, { toValue: 1, duration: 5000, easing: Easing.linear, useNativeDriver: true }));
      bucle.start();
    });
    return () => {
      bucle?.stop();
      if (cierre.current) clearTimeout(cierre.current);
    };
  }, [ola]);

  const llenar = () => {
    llena.current = true;
    tocado.current = false;
    setHecho(true);
    Vibration.vibrate(30);
    onRegada();
    cierre.current = setTimeout(onCerrar, 5000);
  };
  const pulsar = () => {
    if (hecho) return;
    Animated.timing(nivel, { toValue: 1, duration: LLENAR, easing: Easing.linear, useNativeDriver: true }).start(({ finished }) => finished && llenar());
  };
  const soltar = () => {
    if (llena.current) return;
    nivel.stopAnimation();
    Animated.spring(nivel, { toValue: REPOSO, speed: 6, bounciness: 4, useNativeDriver: true }).start();
  };
  const deshacer = () => {
    if (cierre.current) clearTimeout(cierre.current);
    llena.current = false;
    setHecho(false);
    onDeshacer();
    Animated.timing(nivel, { toValue: REPOSO, duration: 500, easing: Easing.out(Easing.cubic), useNativeDriver: true }).start();
  };

  const alto = H * 1.08;
  const sube = nivel.interpolate({ inputRange: [0, 1], outputRange: [alto, 0] });
  const va = ola.interpolate({ inputRange: [0, 1], outputRange: [-L, 0] });
  const viene = ola.interpolate({ inputRange: [0, 1], outputRange: [0, -L] });
  const tinta = hecho ? "#FFFFFF" : c.tinta;

  return (
    <View style={{ flex: 1, backgroundColor: c.claro, overflow: "hidden" }}>
      <Animated.View pointerEvents="none" style={{ position: "absolute", left: 0, right: 0, bottom: 0, height: alto, transform: [{ translateY: sube }] }}>
        <Animated.View style={{ position: "absolute", left: 0, top: -m.e(44), width: L * 2, height: m.e(48), opacity: 0.45, transform: [{ translateX: viene }] }}>
          <Svg width={L * 2} height={m.e(48)} viewBox="0 0 780 48" preserveAspectRatio="none"><Path d="M0 20C65 0 130 0 195 20S325 40 390 20S520 0 585 20S715 40 780 20V48H0Z" fill="#3FA9F5" /></Svg>
        </Animated.View>
        <Animated.View style={{ position: "absolute", left: 0, top: -m.e(34), width: L * 2, height: m.e(40), transform: [{ translateX: va }] }}>
          <Svg width={L * 2} height={m.e(40)} viewBox="0 0 780 40" preserveAspectRatio="none"><Path d="M0 20C65 36 130 36 195 20S325 4 390 20S520 36 585 20S715 4 780 20V40H0Z" fill="#3FA9F5" /></Svg>
        </Animated.View>
        <Svg width="100%" height="100%" style={StyleSheet.absoluteFill}>
          <Defs><LinearGradient id="agua" x1="0" y1="0" x2="0" y2="1"><Stop offset="0" stopColor="#3FA9F5" /><Stop offset="1" stopColor="#1C5FD0" /></LinearGradient></Defs>
          <Rect x="0" y="0" width="100%" height="100%" fill="url(#agua)" />
        </Svg>
      </Animated.View>

      <Dibujo id={e.planta.id} style={{ position: "absolute", left: m.e(55), top: m.e(226 + m.arriba), width: m.e(280), height: m.e(400) }} />

      <View style={{ paddingHorizontal: m.e(24), paddingTop: m.e(34 + m.arriba) }}>
        <T k={m.k} s={44} w={900} l={1} c={tinta} style={{ letterSpacing: -0.9 * m.k }}>{hecho ? "Bebida.\nGracias." : `Dale de beber\n${nombres(e.planta.id).al}.`}</T>
        <T k={m.k} s={19} w={600} l={1.2} c={tinta} style={{ marginTop: m.e(10) }}>{hecho ? `Vuelve a tocarle el ${diaMes(sumar(isoLocal(), intervalo(e)))}.` : "Mantén pulsado hasta que se llene."}</T>
      </View>

      {!hecho && e.riego.diasRestantes !== null && e.riego.diasRestantes <= 0 && (
        <Pressable onPress={onHumeda} accessibilityRole="button" style={({ pressed }) => ({ position: "absolute", left: m.e(84), right: m.e(84), bottom: m.e(124 + m.abajo), height: m.e(50), borderRadius: m.e(25), backgroundColor: "rgba(255,255,255,0.28)", alignItems: "center", justifyContent: "center", transform: [{ scale: pressed ? 0.97 : 1 }] })}>
          <T k={m.k} s={18} w={800} c="#FFFFFF">Aún está húmeda</T>
        </Pressable>
      )}

      {hecho && <Pressable onPress={onCerrar} accessibilityRole="button" accessibilityLabel="Cerrar" style={StyleSheet.absoluteFill} />}
      <Pressable
        key={hecho ? "deshacer" : "llenar"}
        onPressIn={hecho ? () => (tocado.current = true) : pulsar}
        onPressOut={hecho ? undefined : soltar}
        onPress={hecho ? () => tocado.current && deshacer() : undefined}
        accessibilityRole="button"
        accessibilityActions={[{ name: "activate" }]}
        onAccessibilityAction={() => (hecho ? deshacer() : pulsar())}
        pressRetentionOffset={60}
        style={{ position: "absolute", left: m.e(24), right: m.e(24), bottom: m.e(40 + m.abajo), height: m.e(72), borderRadius: m.e(36), backgroundColor: "#FFFFFF", alignItems: "center", justifyContent: "center" }}
      >
        <T k={m.k} s={22} w={900} c="#12346F">{hecho ? "Deshacer" : "Mantén pulsado"}</T>
      </Pressable>
    </View>
  );
}
