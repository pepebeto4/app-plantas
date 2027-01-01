import { Pressable, ScrollView, View } from "react-native";
import type { EstadoPlanta } from "../calculo";
import { isoLocal } from "../fechas";
import { agua, nombres, titularRiegos } from "../resumen";
import { Agua, Boton, colorDe, Dibujo, Nav, T, Titular, useMedidas, type Medidas, type Seccion } from "./estilo";

interface Props {
  estados: EstadoPlanta[];
  onRegar: (id: string) => void;
  onFicha: (id: string) => void;
  onIr: (s: Seccion) => void;
  onCopia: () => void;
}

export function cifra(d: number | null): [string, string] {
  if (d === null) return ["?", "sin apuntar"];
  if (d === 0) return ["HOY", ""];
  if (d < 0) return [String(-d), d === -1 ? "día tarde" : "días tarde"];
  return [String(d), d === 1 ? "día" : "días"];
}

export function Riegos({ estados, onRegar, onFicha, onIr, onCopia }: Props) {
  const m = useMedidas();
  const [titulo, texto] = titularRiegos(estados, isoLocal());
  const [primera, ...resto] = estados;
  const cuadros = resto.slice(0, 4);
  const anchos = resto.slice(4);
  return (
    <View style={{ flex: 1, backgroundColor: "#0F3D35" }}>
      <ScrollView showsVerticalScrollIndicator={false} contentContainerStyle={{ flexGrow: 1 }}>
        <Titular m={m} titulo={titulo} texto={texto} color="#FFFFFF" />
        <View style={{ paddingHorizontal: m.e(14), paddingTop: m.e(18), gap: m.e(10) }}>
          {primera && <Grande m={m} e={primera} onRegar={onRegar} onFicha={onFicha} />}
          {[cuadros.slice(0, 2), cuadros.slice(2, 4)].map((par, i) => (
            <View key={i} style={{ flexDirection: "row", gap: m.e(10) }}>
              {par.map((e) => <Cuadro key={e.planta.id} m={m} e={e} onFicha={onFicha} />)}
            </View>
          ))}
          {anchos.map((e) => <Cuadro key={e.planta.id} m={m} e={e} onFicha={onFicha} ancho />)}
          <Boton m={m} texto="Copia de seguridad" onPress={onCopia} fondo="#1C5A4F" color="#FFFFFF" style={{ marginTop: m.e(2), marginBottom: m.e(10) }} />
        </View>
      </ScrollView>
      {/* Al desplazar, el titular no se mezcla con la barra de estado */}
      <View pointerEvents="none" style={{ position: "absolute", left: 0, right: 0, top: 0, height: m.e(m.arriba + 24), backgroundColor: "#0F3D35" }} />
      <Nav m={m} activa="riegos" color="#FFFFFF" onIr={onIr} />
    </View>
  );
}

function Grande({ m, e, onRegar, onFicha }: { m: Medidas; e: EstadoPlanta; onRegar: (id: string) => void; onFicha: (id: string) => void }) {
  const c = colorDe(e.planta.id);
  const [n, u] = cifra(e.riego.diasRestantes);
  const alto = 226 - m.falta;
  return (
    <Pressable onPress={() => onFicha(e.planta.id)} accessibilityRole="button" accessibilityLabel={`Ficha de ${nombres(e.planta.id).el}`} style={{ height: m.e(alto), borderRadius: m.e(36), backgroundColor: c.fondo, overflow: "hidden" }}>
      <Agua m={m} color={c.agua} alto={alto * agua(e)} />
      <Dibujo id={e.planta.id} style={{ position: "absolute", right: m.e(6), top: m.e(12), width: m.e(168), height: m.e(alto - 20) }} />
      <View style={{ position: "absolute", left: m.e(22), top: m.e(20 - m.falta / 3) }}>
        <T k={m.k} s={21} w={800} l={1.1} c={c.tinta}>{nombres(e.planta.id).corto}</T>
        <View style={{ flexDirection: "row", alignItems: "flex-end", gap: m.e(8), marginTop: m.e(10 - m.falta / 4) }}>
          <T k={m.k} s={84} w={900} l={0.9} c={c.tinta} style={{ letterSpacing: -2.5 * m.k, marginLeft: -m.e(2) }}>{n}</T>
          {u !== "" && <T k={m.k} s={20} w={800} l={1.02} c={c.tinta} style={{ paddingBottom: m.e(10) }}>{u.replace(" ", "\n")}</T>}
        </View>
      </View>
      <Boton m={m} texto="Regar" onPress={() => onRegar(e.planta.id)} fondo={c.tinta} color="#FFFFFF" alto={60} s={21} style={{ position: "absolute", left: m.e(18), bottom: m.e(18 - m.falta / 6), width: m.e(164) }} />
    </Pressable>
  );
}

function Cuadro({ m, e, onFicha, ancho }: { m: Medidas; e: EstadoPlanta; onFicha: (id: string) => void; ancho?: boolean }) {
  const c = colorDe(e.planta.id);
  const [n, u] = cifra(e.riego.diasRestantes);
  const alto = ancho ? 98 : 146;
  return (
    <Pressable onPress={() => onFicha(e.planta.id)} accessibilityRole="button" accessibilityLabel={`${nombres(e.planta.id).corto}, ${n} ${u}`} style={{ flex: ancho ? undefined : 1, height: m.e(alto), borderRadius: m.e(28), backgroundColor: c.fondo, overflow: "hidden" }}>
      <Agua m={m} color={c.agua} alto={alto * agua(e)} />
      <Dibujo id={e.planta.id} style={{ position: "absolute", right: m.e(8), bottom: m.e(8), width: m.e(ancho ? 104 : 92), height: m.e(ancho ? 78 : 96) }} />
      <T k={m.k} s={18} w={800} l={1.1} c={c.tinta} style={{ position: "absolute", left: m.e(16), top: m.e(12) }}>{nombres(e.planta.id).corto}</T>
      <View style={[{ position: "absolute", left: m.e(15), bottom: m.e(12) }, ancho && { flexDirection: "row", alignItems: "flex-end", gap: m.e(8) }]}>
        <T k={m.k} s={n.length > 2 ? 36 : 60} w={900} l={0.8} c={c.tinta} style={{ letterSpacing: -1.8 * m.k }}>{n}</T>
        {u !== "" && <T k={m.k} s={16} w={700} l={1.05} c={c.tinta} style={{ marginTop: ancho ? 0 : m.e(8), maxWidth: m.e(ancho ? 160 : 70) }}>{u}</T>}
      </View>
    </Pressable>
  );
}
