import { useMemo, useRef, useState } from "react";
import { PanResponder, Pressable, ScrollView, View } from "react-native";
import Svg, { Circle, Path } from "react-native-svg";
import type { EstadoPlanta } from "../calculo";
import { isoLocal } from "../fechas";
import { mesInicial, mesRiegos, nombres, otroMes, previstos, semanaCorta, sumar } from "../resumen";
import { Boton, colorDe, Dibujo, Nav, T, Titular, useMedidas, type Seccion } from "./estilo";

export function Calendario({ estados, onFicha, onViaje, onIr }: { estados: EstadoPlanta[]; onFicha: (id: string) => void; onViaje: () => void; onIr: (s: Seccion) => void }) {
  const m = useMedidas();
  const hoy = isoLocal();
  const [mes, setMes] = useState(() => mesInicial(hoy));
  const r = useMemo(() => mesRiegos(estados, hoy, mes), [estados, hoy, mes]);
  const proximos = useMemo(() => previstos(estados, hoy, sumar(hoy, 1), sumar(hoy, 60)), [estados, hoy]);
  // Deslizar el mes a los lados pasa de mes
  const dedo = useRef(
    PanResponder.create({
      onMoveShouldSetPanResponder: (_, g) => Math.abs(g.dx) > 16 && Math.abs(g.dx) > Math.abs(g.dy) * 1.5,
      onPanResponderRelease: (_, g) => {
        if (Math.abs(g.dx) > 40) setMes((x) => otroMes(x, g.dx < 0 ? 1 : -1));
      },
    }),
  ).current;
  const filas = Math.ceil((r.huecos + r.dias.length) / 7);

  return (
    <View style={{ flex: 1, backgroundColor: "#221A5E" }}>
      <ScrollView showsVerticalScrollIndicator={false}>
        <View {...dedo.panHandlers}>
          <Titular m={m} titulo={r.titulo} texto={r.resumen} color="#FFFFFF" />
          <View style={{ flexDirection: "row", paddingHorizontal: m.e(14), marginTop: m.e(18) }}>
            {["L", "M", "X", "J", "V", "S", "D"].map((x) => <View key={x} style={{ flex: 1, alignItems: "center" }}><T k={m.k} s={15} w={700} c="#B9B4E8">{x}</T></View>)}
          </View>
          <View style={{ flexDirection: "row", flexWrap: "wrap", paddingHorizontal: m.e(14), marginTop: m.e(6), rowGap: m.e(4) }}>
            {Array.from({ length: r.huecos }, (_, i) => <View key={`h${i}`} style={{ width: "14.28%", height: m.e(48) }} />)}
            {r.dias.map((d, i) => (
              <View key={d.iso} accessible accessibilityLabel={`${i + 1}: ${d.ids.length ? d.ids.map((x) => nombres(x).corto).join(", ") : "nada"}`} style={{ width: "14.28%", height: m.e(48), alignItems: "center", justifyContent: "center" }}>
                <Rueda tam={m.e(44)} colores={d.ids.map((x) => colorDe(x).fondo)} />
                <T k={m.k} s={19} w={d.ids.length ? 900 : 600} c={d.ids.length ? "#1B1340" : d.iso === hoy ? "#FFFFFF" : "#B9B4E8"}>{i + 1}</T>
              </View>
            ))}
          </View>
        </View>
        <View style={{ paddingHorizontal: m.e(14), paddingTop: m.e(18), gap: m.e(8) }}>
          {proximos.slice(0, filas > 5 ? 3 : 4).map((x) => {
            const c = colorDe(x.id);
            return (
              <Pressable key={x.iso + x.id} onPress={() => onFicha(x.id)} accessibilityRole="button" style={{ height: m.e(62 - m.falta / 4), borderRadius: m.e(24), backgroundColor: c.fondo, flexDirection: "row", alignItems: "center", paddingHorizontal: m.e(18), overflow: "hidden" }}>
                <T k={m.k} s={20} w={900} c={c.tinta} style={{ width: m.e(78) }}>{semanaCorta(x.iso)}</T>
                <T k={m.k} s={20} w={700} c={c.tinta}>{nombres(x.id).corto}</T>
                <Dibujo id={x.id} style={{ position: "absolute", right: m.e(14), top: m.e(6 - m.falta / 8), width: m.e(60), height: m.e(50) }} />
              </Pressable>
            );
          })}
          <Boton m={m} texto="Me voy de viaje" onPress={onViaje} fondo="#FFFFFF" color="#221A5E" style={{ marginTop: m.e(6) }} />
        </View>
      </ScrollView>
      <Nav m={m} activa="calendario" color="#FFFFFF" onIr={onIr} />
    </View>
  );
}

// Círculo del día, repartido entre las plantas que beben
function Rueda({ tam, colores }: { tam: number; colores: string[] }) {
  if (!colores.length) return null;
  const n = colores.length;
  const punto = (i: number) => `${(22 + 22 * Math.sin((2 * Math.PI * i) / n)).toFixed(2)} ${(22 - 22 * Math.cos((2 * Math.PI * i) / n)).toFixed(2)}`;
  return (
    <Svg width={tam} height={tam} viewBox="0 0 44 44" style={{ position: "absolute" }}>
      {n === 1 ? <Circle cx={22} cy={22} r={22} fill={colores[0]} /> : colores.map((c, i) => <Path key={i} d={`M22 22L${punto(i)}A22 22 0 ${n === 1 ? 1 : 0} 1 ${punto(i + 1)}Z`} fill={c} />)}
    </Svg>
  );
}
