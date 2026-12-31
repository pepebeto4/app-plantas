// Piezas comunes. Las medidas son las del lienzo de diseño (390 de ancho) y se escalan al móvil.
import type { ReactNode } from "react";
import { Image, Pressable, StyleSheet, Text, useWindowDimensions, View, type ImageStyle, type StyleProp, type TextStyle, type ViewStyle } from "react-native";
import { useSafeAreaFrame, useSafeAreaInsets } from "react-native-safe-area-context";
import Svg, { Path } from "react-native-svg";

export interface Medidas {
  k: number;
  e: (n: number) => number; // medida del diseño → puntos del móvil
  arriba: number; // hueco extra bajo la barra de estado, en medidas del diseño
  abajo: number; // hueco extra sobre la barra de gestos
  falta: number; // lo que le falta a la pantalla para el alto del diseño
  alto: number; // alto de la pantalla en medidas del diseño
}

export function useMedidas(): Medidas {
  const { width } = useWindowDimensions();
  const marco = useSafeAreaFrame();
  const i = useSafeAreaInsets();
  const k = Math.min(width, 520) / 390;
  const arriba = Math.max(0, i.top / k - 24);
  const abajo = Math.max(0, i.bottom / k - 10);
  const alto = marco.height / k;
  return { k, e: (n) => n * k, arriba, abajo, alto, falta: Math.min(34, Math.max(0, 844 - (alto - arriba - abajo))) };
}

// fondo, tinta, agua y fondo al regar
export const COLOR: Record<string, { fondo: string; tinta: string; agua: string; claro: string }> = {
  espatifilo: { fondo: "#FF8A7A", tinta: "#5A0F2E", agua: "#F26C6B", claro: "#FFB9A8" },
  monstera: { fondo: "#C3AEFF", tinta: "#2A1466", agua: "#A78DF7", claro: "#DCCFFF" },
  "poto-balda": { fondo: "#7FE3D4", tinta: "#0A4A4C", agua: "#4CCBBD", claro: "#B4F0E6" },
  poto: { fondo: "#D3EE6E", tinta: "#234A0B", agua: "#B4DA44", claro: "#E6F6A8" },
  areca: { fondo: "#FFCF55", tinta: "#5A3200", agua: "#F8B62F", claro: "#FFE294" },
  lengua: { fondo: "#9DC2FF", tinta: "#10235E", agua: "#79A8FA", claro: "#C6DBFF" },
};
export const colorDe = (id: string) => COLOR[id] ?? COLOR.monstera;

const DIBUJO: Record<string, number> = {
  espatifilo: require("../../assets/app/espatifilo.webp"),
  monstera: require("../../assets/app/monstera.webp"),
  "poto-balda": require("../../assets/app/poto-balda.webp"),
  poto: require("../../assets/app/poto.webp"),
  areca: require("../../assets/app/areca.webp"),
  lengua: require("../../assets/app/lengua.webp"),
};
export function Dibujo({ id, style }: { id: string; style: StyleProp<ImageStyle> }) {
  return <Image source={DIBUJO[id] ?? DIBUJO.monstera} style={style} resizeMode="contain" fadeDuration={0} accessible={false} />;
}

const FUENTE = { 600: "Gabarito-SemiBold", 700: "Gabarito-Bold", 800: "Gabarito-ExtraBold", 900: "Gabarito-Black" } as const;

// Texto con el interlineado de CSS: Android recorta si lineHeight baja del alto de la letra (1,2), así que se compensa con márgenes.
export function T({ s, w = 700, l = 1.2, c, k, style, lineas, children }: { s: number; w?: keyof typeof FUENTE; l?: number; c?: string; k: number; style?: StyleProp<TextStyle>; lineas?: number; children: ReactNode }) {
  const px = s * k;
  const alto = Math.max(l, 1.2);
  const sobra = ((l - alto) / 2) * px;
  return (
    <Text
      allowFontScaling={false}
      numberOfLines={lineas}
      adjustsFontSizeToFit={lineas === 1}
      style={[{ fontFamily: FUENTE[w], fontSize: px, lineHeight: l >= 1 ? l * px : undefined, includeFontPadding: false, color: c }, l < 1 && { marginVertical: sobra }, style]}
    >
      {children}
    </Text>
  );
}

export function Titular({ m, titulo, texto, color }: { m: Medidas; titulo: string; texto: string; color: string }) {
  return (
    <View pointerEvents="none" style={{ paddingHorizontal: m.e(24), paddingTop: m.e(34 + m.arriba) }}>
      <T k={m.k} s={36} w={900} l={1.05} c={color} lineas={1} style={{ letterSpacing: -0.7 * m.k }}>{titulo}</T>
      <T k={m.k} s={17} w={600} l={1.2} c={color} style={{ marginTop: m.e(5) }}>{texto}</T>
    </View>
  );
}

export function Boton({ m, texto, onPress, fondo, color, alto = 58, s = 19, style }: { m: Medidas; texto: string; onPress: () => void; fondo: string; color: string; alto?: number; s?: number; style?: StyleProp<ViewStyle> }) {
  return (
    <Pressable onPress={onPress} accessibilityRole="button" style={({ pressed }) => [{ height: m.e(alto), borderRadius: m.e(alto / 2), backgroundColor: fondo, alignItems: "center", justifyContent: "center", paddingHorizontal: m.e(12), transform: [{ scale: pressed ? 0.97 : 1 }] }, style]}>
      <T k={m.k} s={s} w={800} c={color} lineas={1}>{texto}</T>
    </Pressable>
  );
}

const ICONOS = { volver: "M13 3L6 10l7 7", menos: "M4 10h12", mas: "M4 10h12M10 4v12" };
export function BotonRedondo({ m, icono, voz, onPress, fondo, color, style }: { m: Medidas; icono: keyof typeof ICONOS; voz: string; onPress: () => void; fondo: string; color: string; style?: StyleProp<ViewStyle> }) {
  return (
    <Pressable onPress={onPress} accessibilityRole="button" accessibilityLabel={voz} style={({ pressed }) => [{ width: m.e(50), height: m.e(50), borderRadius: m.e(25), backgroundColor: fondo, alignItems: "center", justifyContent: "center", transform: [{ scale: pressed ? 0.94 : 1 }] }, style]}>
      <Svg width={m.e(20)} height={m.e(20)} viewBox="0 0 20 20">
        <Path d={ICONOS[icono]} stroke={color} strokeWidth={3.4} strokeLinecap="round" strokeLinejoin="round" fill="none" />
      </Svg>
    </Pressable>
  );
}

// Agua quieta de las tarjetas: un bloque con la superficie ondulada
export function Agua({ m, color, alto }: { m: Medidas; color: string; alto: number }) {
  if (alto <= 0) return null;
  return (
    <View pointerEvents="none" style={{ position: "absolute", left: 0, right: 0, bottom: 0, height: m.e(alto), backgroundColor: color }}>
      <Svg width="100%" height={m.e(8)} viewBox="0 0 400 12" preserveAspectRatio="none" style={{ position: "absolute", left: 0, right: 0, top: -m.e(7) }}>
        <Path d="M0 7C35 0 65 0 100 7S165 14 200 7S265 0 300 7S365 14 400 7V12H0Z" fill={color} />
      </Svg>
    </View>
  );
}

export type Seccion = "cuarto" | "riegos" | "calendario";
export function Nav({ m, activa, color, onIr }: { m: Medidas; activa: Seccion; color: string; onIr: (s: Seccion) => void }) {
  return (
    <View style={{ height: m.e(76 + m.abajo), paddingHorizontal: m.e(12), paddingBottom: m.e(12 + m.abajo), flexDirection: "row" }}>
      {(["cuarto", "riegos", "calendario"] as const).map((id) => (
        <Pressable key={id} onPress={() => onIr(id)} accessibilityRole="tab" accessibilityState={{ selected: activa === id }} style={{ flex: 1, alignItems: "center", justifyContent: "center" }}>
          <View style={activa === id && { borderBottomWidth: m.e(4), borderBottomColor: color, paddingBottom: m.e(3) }}>
            <T k={m.k} s={16} w={800} c={color}>{id === "cuarto" ? "Cuarto" : id === "riegos" ? "Riegos" : "Calendario"}</T>
          </View>
        </Pressable>
      ))}
    </View>
  );
}

export const base = StyleSheet.create({ llena: { flex: 1 }, fila: { flexDirection: "row", alignItems: "center" } });
