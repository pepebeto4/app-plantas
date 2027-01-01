// Avisos propios: una hoja de color que sube desde abajo. Se llama con avisar() desde cualquier sitio y la pinta <Avisos />.
import { useCallback, useEffect, useRef, useState } from "react";
import { Animated, BackHandler, Easing, Pressable, View } from "react-native";
import { Boton, colorDe, Dibujo, T, useMedidas } from "./estilo";

export interface Opcion {
  texto: string;
  onPress?: () => void;
}
export interface DatosAviso {
  titulo: string;
  texto: string;
  planta?: string; // id: su color y su dibujo
  colores?: { fondo: string; tinta: string }; // si no son los de la planta
  opciones?: Opcion[]; // la primera es la principal; sin opciones, «Vale»
}

const COLORES = { fondo: "#7FE3D4", tinta: "#0A4A4C" };
let mostrar: ((d: DatosAviso) => void) | null = null;
export const avisar = (d: DatosAviso): void => mostrar?.(d);

// El gesto de volver atrás cierra la hoja antes que la pantalla de debajo
export function useAtras(activo: boolean, cerrar: () => void): void {
  const f = useRef(cerrar);
  f.current = cerrar;
  useEffect(() => {
    if (!activo) return;
    const sub = BackHandler.addEventListener("hardwareBackPress", () => {
      f.current();
      return true;
    });
    return () => sub.remove();
  }, [activo]);
}

export function Avisos() {
  const m = useMedidas();
  const [d, setD] = useState<DatosAviso | null>(null);
  const sube = useRef(new Animated.Value(0)).current;
  const turno = useRef(0); // si llega otro aviso mientras uno se va, el que se va no lo borra

  useEffect(() => {
    mostrar = (x) => {
      turno.current++;
      setD(x);
      sube.setValue(0);
      Animated.timing(sube, { toValue: 1, duration: 260, easing: Easing.out(Easing.cubic), useNativeDriver: true }).start();
    };
    return () => {
      mostrar = null;
    };
  }, [sube]);

  const cerrar = useCallback(
    (despues?: () => void) => {
      const este = turno.current;
      Animated.timing(sube, { toValue: 0, duration: 160, easing: Easing.in(Easing.quad), useNativeDriver: true }).start(() => {
        if (turno.current === este) setD(null);
      });
      despues?.();
    },
    [sube],
  );
  useAtras(d !== null, () => cerrar());

  if (!d) return null;
  const c = d.colores ?? (d.planta ? colorDe(d.planta) : COLORES);
  const [principal, ...otras] = d.opciones?.length ? d.opciones : [{ texto: "Vale" } as Opcion];
  return (
    <View accessibilityViewIsModal style={{ position: "absolute", left: 0, right: 0, top: 0, bottom: 0, justifyContent: "flex-end" }}>
      <Animated.View style={{ position: "absolute", left: 0, right: 0, top: 0, bottom: 0, backgroundColor: "rgba(20,10,40,0.45)", opacity: sube }}>
        <Pressable onPress={() => cerrar()} accessibilityRole="button" accessibilityLabel="Cerrar" style={{ flex: 1 }} />
      </Animated.View>
      <Animated.View style={{ transform: [{ translateY: sube.interpolate({ inputRange: [0, 1], outputRange: [m.e(420), 0] }) }] }}>
        {d.planta && <Dibujo id={d.planta} style={{ position: "absolute", right: m.e(22), top: -m.e(74), width: m.e(104), height: m.e(128), zIndex: 1 }} />}
        <View style={{ backgroundColor: c.fondo, borderTopLeftRadius: m.e(40), borderTopRightRadius: m.e(40), paddingHorizontal: m.e(16), paddingTop: m.e(28), paddingBottom: m.e(22 + m.abajo) }}>
          <T k={m.k} s={30} w={900} l={1.05} c={c.tinta} style={{ marginLeft: m.e(10), marginRight: m.e(d.planta ? 124 : 10), letterSpacing: -0.5 * m.k }}>{d.titulo}</T>
          <T k={m.k} s={18} w={600} l={1.3} c={c.tinta} style={{ marginHorizontal: m.e(10), marginTop: m.e(d.planta ? 18 : 10) }}>{d.texto}</T>
          <Boton m={m} texto={principal.texto} onPress={() => cerrar(principal.onPress)} fondo={c.tinta} color="#FFFFFF" alto={62} s={21} style={{ marginTop: m.e(24) }} />
          {otras.length > 0 && (
            <View style={{ flexDirection: "row", gap: m.e(8), marginTop: m.e(8) }}>
              {otras.map((o) => <Boton key={o.texto} m={m} texto={o.texto} onPress={() => cerrar(o.onPress)} fondo="rgba(255,255,255,0.6)" color={c.tinta} style={{ flex: 1 }} />)}
            </View>
          )}
        </View>
      </Animated.View>
    </View>
  );
}
