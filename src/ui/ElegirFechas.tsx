// Hoja con un mes para elegir un día (riego pasado) o un tramo (viaje).
import { useState } from "react";
import { Pressable, View } from "react-native";
import { aFechaNucleo } from "../fechas";
import { MESES, otroMes, sumar } from "../resumen";
import { useAtras } from "./Aviso";
import { Boton, BotonRedondo, T, useMedidas } from "./estilo";

interface Props {
  titulo: string;
  hoy: string;
  pasado?: boolean; // solo días hasta hoy
  tramo?: { ida: string; vuelta: string };
  fondo: string;
  tinta: string;
  onCerrar: () => void;
  onElegir: (desde: string, hasta: string) => void;
}

export function ElegirFechas({ titulo, hoy, pasado, tramo, fondo, tinta, onCerrar, onElegir }: Props) {
  const m = useMedidas();
  useAtras(true, onCerrar);
  const [mes, setMes] = useState((tramo?.ida ?? hoy).slice(0, 7));
  const [ida, setIda] = useState<string | null>(tramo?.ida ?? null);
  const [vuelta, setVuelta] = useState<string | null>(tramo?.vuelta ?? null);
  const uno = `${mes}-01`;
  const total = Number(sumar(`${otroMes(mes, 1)}-01`, -1).slice(8, 10));
  const huecos = (aFechaNucleo(uno).getUTCDay() + 6) % 7;
  const vale = (f: string) => (pasado ? f <= hoy : f > hoy);

  const tocar = (f: string) => {
    if (!tramo) return onElegir(f, f);
    if (!ida || vuelta || f <= ida) {
      setIda(f);
      setVuelta(null);
    } else setVuelta(f);
  };

  return (
    <View style={{ position: "absolute", left: 0, right: 0, top: 0, bottom: 0, justifyContent: "flex-end" }}>
      <Pressable onPress={onCerrar} accessibilityLabel="Cerrar" style={{ position: "absolute", left: 0, right: 0, top: 0, bottom: 0, backgroundColor: "rgba(20,10,40,0.45)" }} />
      <View style={{ backgroundColor: fondo, borderTopLeftRadius: m.e(40), borderTopRightRadius: m.e(40), paddingHorizontal: m.e(14), paddingTop: m.e(24), paddingBottom: m.e(20 + m.abajo) }}>
        <T k={m.k} s={26} w={900} l={1.1} c={tinta} style={{ paddingHorizontal: m.e(10) }}>{tramo ? (ida && !vuelta ? "¿Y cuándo vuelves?" : titulo) : titulo}</T>
        <View style={{ flexDirection: "row", alignItems: "center", justifyContent: "space-between", marginTop: m.e(12) }}>
          <BotonRedondo m={m} icono="volver" voz="Mes anterior" onPress={() => setMes(otroMes(mes, -1))} fondo="rgba(255,255,255,0.55)" color={tinta} />
          <T k={m.k} s={20} w={800} c={tinta}>{`${MESES[Number(mes.slice(5, 7)) - 1]} ${mes.slice(0, 4)}`}</T>
          <BotonRedondo m={m} icono="volver" voz="Mes siguiente" onPress={() => setMes(otroMes(mes, 1))} fondo="rgba(255,255,255,0.55)" color={tinta} style={{ transform: [{ rotate: "180deg" }] }} />
        </View>
        <View style={{ flexDirection: "row", flexWrap: "wrap", marginTop: m.e(10), minHeight: m.e(288) }}>
          {Array.from({ length: huecos }, (_, i) => <View key={`h${i}`} style={{ width: "14.28%", height: m.e(48) }} />)}
          {Array.from({ length: total }, (_, i) => {
            const f = sumar(uno, i);
            const extremo = tramo && (f === ida || f === vuelta);
            const dentro = tramo && ida && vuelta && f > ida && f < vuelta;
            return (
              <Pressable key={f} disabled={!vale(f)} onPress={() => tocar(f)} accessibilityRole="button" style={{ width: "14.28%", height: m.e(48), alignItems: "center", justifyContent: "center" }}>
                {/* La clave rehace el círculo al cambiar de estado: Android no le aplicaba el redondeo */}
                <View key={extremo ? "extremo" : dentro ? "dentro" : "libre"} style={{ width: m.e(44), height: m.e(44), borderRadius: m.e(22), alignItems: "center", justifyContent: "center", backgroundColor: extremo ? tinta : dentro ? "rgba(255,255,255,0.7)" : pasado && f === hoy ? "rgba(255,255,255,0.7)" : "transparent" }}>
                  <T k={m.k} s={19} w={800} c={extremo ? "#FFFFFF" : tinta} style={!vale(f) && { opacity: 0.3 }}>{i + 1}</T>
                </View>
              </Pressable>
            );
          })}
        </View>
        {tramo && <Boton m={m} texto="Listo" onPress={() => (ida && vuelta ? onElegir(ida, vuelta) : onCerrar())} fondo={ida && vuelta ? tinta : "rgba(255,255,255,0.6)"} color={ida && vuelta ? "#FFFFFF" : tinta} alto={60} s={20} />}
      </View>
    </View>
  );
}
