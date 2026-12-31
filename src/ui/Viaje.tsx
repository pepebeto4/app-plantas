import { useMemo, useState } from "react";
import { ScrollView, Share, View } from "react-native";
import type { EstadoPlanta } from "../calculo";
import { isoLocal } from "../fechas";
import { diaDe, diaMes, mensajeViaje, mesDe, nombres, planViaje, textoFechas, textoViaje, type Viaje as Fechas } from "../resumen";
import { ElegirFechas } from "./ElegirFechas";
import { Boton, colorDe, Dibujo, T, Titular, useMedidas } from "./estilo";

export function Viaje({ estados, viaje, onViaje }: { estados: EstadoPlanta[]; viaje: Fechas; onViaje: (v: Fechas) => void }) {
  const m = useMedidas();
  const hoy = isoLocal();
  const [eligiendo, setEligiendo] = useState(false);
  const plan = useMemo(() => planViaje(estados, viaje, hoy), [estados, viaje, hoy]);
  const t = textoViaje(plan, viaje);
  const primera = plan.plantas[0];
  const tinta = "#5A3200";
  const dia = plan.vispera === hoy ? "hoy" : `el día ${diaDe(plan.vispera)}`;
  return (
    <View style={{ flex: 1, backgroundColor: "#FFF0BF" }}>
      <ScrollView showsVerticalScrollIndicator={false} contentContainerStyle={{ flexGrow: 1, paddingBottom: m.e(24 + m.abajo) }}>
        <View>
          <Titular m={m} titulo="Me voy de viaje." texto={textoFechas(viaje)} color={tinta} />
          <Boton m={m} texto="Cambiar" onPress={() => setEligiendo(true)} fondo="#FFFFFF" color={tinta} alto={44} s={16} style={{ position: "absolute", right: m.e(20), bottom: -m.e(24), paddingHorizontal: m.e(16) }} />
        </View>
        <T k={m.k} s={22} w={800} l={1.12} c={tinta} style={{ marginHorizontal: m.e(24), marginTop: m.e(40) }}>{`Si las riegas todas ${dia},\naguantan hasta el…`}</T>
        <View style={{ marginHorizontal: m.e(14), marginTop: m.e(16), gap: m.e(8) }}>
          {plan.visitas.length > 0 && <View style={{ position: "absolute", left: `${primera.parte * 100}%`, marginLeft: -m.e(4), top: -m.e(8), bottom: -m.e(8), width: m.e(4), borderRadius: m.e(2), backgroundColor: tinta }} />}
          {plan.plantas.map((p) => {
            const c = colorDe(p.id);
            const corta = p.parte < 0.5;
            const fecha = p.llega ? "llega" : mesDe(p.hasta) === mesDe(viaje.ida) ? String(diaDe(p.hasta)) : diaMes(p.hasta);
            return (
              <View key={p.id} accessible accessibilityLabel={`${nombres(p.id).corto}: ${p.llega ? "llega" : `hasta el ${diaMes(p.hasta)}`}`} style={{ height: m.e(46), borderRadius: m.e(23), backgroundColor: "#EFDFB0" }}>
                <View style={{ height: m.e(46), width: `${Math.max(13, p.parte * 100)}%`, borderRadius: m.e(23), backgroundColor: c.fondo }} />
                <View style={{ position: "absolute", left: m.e(16), top: 0, bottom: 0, justifyContent: "center", width: corta ? undefined : `${p.parte * 100}%`, paddingRight: m.e(30), flexDirection: "row", alignItems: "center", gap: m.e(10) }}>
                  <T k={m.k} s={17} w={800} c={c.tinta} style={{ flex: corta ? undefined : 1 }}>{nombres(p.id).corto}</T>
                  <T k={m.k} s={17} w={800} c={c.tinta}>{fecha}</T>
                </View>
              </View>
            );
          })}
        </View>
        <View style={{ flex: 1, minHeight: m.e(24) }} />
        <View style={{ marginHorizontal: m.e(14), minHeight: m.e(196), borderRadius: m.e(36), backgroundColor: tinta, overflow: "hidden", padding: m.e(22) }}>
          <Dibujo id={t.planta} style={{ position: "absolute", right: m.e(12), bottom: -m.e(4), width: m.e(112), height: m.e(168) }} />
          <View style={{ width: m.e(216) }}>
            <T k={m.k} s={30} w={900} l={1.04} c="#FFFFFF" style={{ letterSpacing: -0.3 * m.k }}>{t.titulo}</T>
            <T k={m.k} s={17} w={600} l={1.22} c="#FFE7B0" style={{ marginTop: m.e(10) }}>{t.detalle}</T>
          </View>
        </View>
        <Boton m={m} texto="Enviar instrucciones" onPress={() => void Share.share({ message: mensajeViaje(plan, viaje) }).catch(() => undefined)} fondo="#FFFFFF" color={tinta} alto={62} s={20} style={{ marginHorizontal: m.e(14), marginTop: m.e(14) }} />
      </ScrollView>
      {eligiendo && (
        <ElegirFechas
          titulo="¿Cuándo te vas?"
          hoy={hoy}
          tramo={viaje}
          fondo="#FFCF55"
          tinta={tinta}
          onCerrar={() => setEligiendo(false)}
          onElegir={(ida, vuelta) => {
            setEligiendo(false);
            onViaje({ ida, vuelta });
          }}
        />
      )}
    </View>
  );
}
