import { useState } from "react";
import { Pressable, ScrollView, View } from "react-native";
import Svg, { Path } from "react-native-svg";
import type { EstadoPlanta } from "../calculo";
import type { TipoCuidado } from "../core/types";
import { fechaLegible, isoLocal } from "../fechas";
import { agua, diaMes, diaMesCorto, distancia, intervalo, porQue } from "../resumen";
import { avisar, type Opcion } from "./Aviso";
import { ElegirFechas } from "./ElegirFechas";
import { Agua, Boton, BotonRedondo, colorDe, Dibujo, T, useMedidas } from "./estilo";

interface Props {
  e: EstadoPlanta;
  onVolver: () => void;
  onRegar: (id: string) => void;
  onApuntar: (fecha: string) => void;
  onDeshacer: () => void;
  onIntervalo: (dias: number | undefined) => void; // undefined = automático
  onAbonar: (fecha: string) => void;
  onDeshacerAbono: () => void;
  onHumeda: (id: string) => void;
  onCuidado: (tipo: TipoCuidado, fecha: string, hecho: boolean) => void; // false = borra el de esa fecha
}

const CUIDADO: Record<TipoCuidado, { nombre: string; titulo: string; dia: string; como: string; fondo: string; tinta: string }> = {
  girar: { nombre: "Girar", titulo: "Girar la maceta", dia: "¿Qué día la giraste?", como: "Un cuarto de vuelta, para que no se tuerza hacia la ventana.", fondo: "#9DC2FF", tinta: "#10235E" },
  limpiar: { nombre: "Limpiar", titulo: "Limpiar las hojas", dia: "¿Qué día las limpiaste?", como: "Un paño húmedo por las hojas. Con polvo aprovecha menos la luz.", fondo: "#7FE3D4", tinta: "#0A4A4C" },
  trasplantar: { nombre: "Trasplantar", titulo: "Trasplantar", dia: "¿Qué día fue?", como: "Una maceta dos dedos más ancha y tierra nueva, entre marzo y junio.", fondo: "#FFB9A8", tinta: "#5A0F2E" },
};
const ABONO = { fondo: "#D3EE6E", tinta: "#234A0B" };
const cuando = (dias: number | null) => (dias === null ? "Sin\napuntar" : dias <= 0 ? "Toca\nya" : dias === 1 ? "Mañana" : dias < 60 ? `En ${dias}\ndías` : dias < 720 ? `En ${Math.round(dias / 30)}\nmeses` : `En ${Math.round(dias / 365)}\naños`);
const cada = (n: number) => (n >= 365 ? `cada ${Math.round(n / 365)} años` : `cada ${n} días`);

export function Ficha({ e, onVolver, onRegar, onApuntar, onDeshacer, onIntervalo, onAbonar, onDeshacerAbono, onHumeda, onCuidado }: Props) {
  const m = useMedidas();
  const c = colorDe(e.planta.id);
  const hoy = isoLocal();
  const id = e.planta.id;
  // Qué día se está eligiendo: título de la hoja y qué hacer con la fecha
  const [eligiendo, setEligiendo] = useState<{ titulo: string; colores: { fondo: string; tinta: string }; poner: (f: string) => void } | null>(null);
  const d = e.riego.diasRestantes;
  const [n, u] = d === null ? ["?", "sin\napuntar"] : d === 0 ? ["HOY", "le toca\nbeber"] : d < 0 ? [String(-d), d === -1 ? "día\ntarde" : "días\ntarde"] : [String(d), d === 1 ? "día para\nregar" : "días para\nregar"];
  const dias = intervalo(e);
  const riegos = [...e.planta.historialRiegos].reverse().slice(0, 5);
  const todos = [...e.planta.historialRiegos].reverse();

  const explicar = () =>
    avisar({
      titulo: dias === 1 ? "Por qué cada día" : `Por qué ${dias} días`,
      texto: porQue(e),
      planta: id,
      opciones: e.riego.fijoPlanta || e.riego.ajuste ? [{ texto: "Vale" }, { texto: e.riego.fijoPlanta ? "Volver al automático" : "Quitar ese ajuste", onPress: () => onIntervalo(undefined) }] : undefined,
    });

  // Luz de hoy sobre una escala de 0 a 1,5 veces la ideal
  const tope = e.especie.dliIdeal * 1.5;
  const parte = (v: number) => Math.min(1, Math.max(0, v / tope));
  const luz = e.valoracionLuz.estado === "insuficiente" ? "Le falta" : e.valoracionLuz.estado === "justa" ? "Va justa" : "Le llega";

  const a = e.abono;
  const abono = !a.activo ? "Descansa\nhasta marzo" : a.estado === "sin_datos" ? "Sin\napuntar" : a.estado === "hoy" ? "Le toca\nhoy" : a.estado === "atrasada" ? "Le toca\nya" : `En ${a.diasRestantes}\n${a.diasRestantes === 1 ? "día" : "días"}`;
  // Hoja de un cuidado: hecho hoy, otro día o borrar el último apuntado
  const apuntar = (titulo: string, texto: string, dia: string, colores: { fondo: string; tinta: string }, ultimo: string | null | undefined, poner: (f: string) => void, borrar: () => void) => {
    const otroDia: Opcion = { texto: "Otro día", onPress: () => setEligiendo({ titulo: dia, colores, poner }) };
    const quitar: Opcion[] = ultimo ? [{ texto: "Borrar el último", onPress: borrar }] : [];
    const cuandoFue = ultimo ? `\n\nÚltima vez: ${ultimo === hoy ? "hoy" : `el ${diaMes(ultimo)}`}.` : "";
    avisar({ titulo, texto: texto + cuandoFue, colores, planta: id, opciones: ultimo === hoy ? [{ texto: "Vale" }, otroDia, ...quitar] : [{ texto: "Hecho hoy", onPress: () => poner(hoy) }, otroDia, ...quitar] });
  };
  const abonar = () =>
    apuntar("Abonar", a.activo ? `Toca cada ${a.intervalo} días.` : "En otoño e invierno no se abona. Vuelve a tocar en marzo.", "¿Qué día se abonó?", ABONO, e.planta.ultimoAbono, onAbonar, onDeshacerAbono);
  const cuidar = (x: EstadoPlanta["cuidados"][number]) => {
    const q = CUIDADO[x.tipo];
    apuntar(q.titulo, `${q.como} Toca ${cada(x.ritmo)}.`, q.dia, q, x.ultimo, (f) => onCuidado(x.tipo, f, true), () => x.ultimo && onCuidado(x.tipo, x.ultimo, false));
  };
  const verLuz = () => {
    const n = (v: number, d = 1) => v.toFixed(d).replace(".", ",").replace(/,0$/, "");
    avisar({
      titulo: "Luz de hoy",
      texto: `Recibe ${n(e.luz.dli)} mol/m². Esta especie quiere entre ${n(e.especie.dliMin)} y ${n(e.especie.dliIdeal)}.\n\nSol directo: ${n(e.luz.horasSolEnPunto)} h.`,
      colores: { fondo: "#FFCF55", tinta: "#5A3200" },
      planta: id,
    });
  };

  return (
    <View style={{ flex: 1, backgroundColor: "#F4EFFF" }}>
      <ScrollView showsVerticalScrollIndicator={false} contentContainerStyle={{ paddingBottom: m.e(22 + m.abajo) }}>
        <View style={{ height: m.e(366 + m.arriba), backgroundColor: c.fondo, borderBottomLeftRadius: m.e(44), borderBottomRightRadius: m.e(44), overflow: "hidden" }}>
          <Agua m={m} color={c.agua} alto={366 * agua(e)} />
          <Dibujo id={e.planta.id} style={{ position: "absolute", right: -m.e(14), bottom: m.e(10), width: m.e(260), height: m.e(274) }} />
          <BotonRedondo m={m} icono="volver" voz="Volver" onPress={onVolver} fondo="#FFFFFF" color={c.tinta} style={{ position: "absolute", left: m.e(16), top: m.e(28 + m.arriba) }} />
          <T k={m.k} s={26} w={900} l={1.1} c={c.tinta} lineas={1} style={{ position: "absolute", left: m.e(78), right: m.e(16), top: m.e(39 + m.arriba) }}>{e.planta.nombre}</T>
          <View style={{ position: "absolute", left: m.e(22), bottom: m.e(118) }}>
            <T k={m.k} s={n === "HOY" ? 82 : n.length > 1 ? 122 : 158} w={900} l={0.8} c={c.tinta} style={{ letterSpacing: -5 * m.k }}>{n}</T>
          </View>
          <T k={m.k} s={24} w={800} l={1.04} c={c.tinta} style={{ position: "absolute", left: m.e(24), bottom: m.e(24) }}>{u}</T>
        </View>

        <View style={{ paddingHorizontal: m.e(14), paddingTop: m.e(18), gap: m.e(12) }}>
          <View style={{ flexDirection: "row", gap: m.e(8) }}>
            <Boton m={m} texto="Regar hoy" onPress={() => onRegar(e.planta.id)} fondo={c.tinta} color="#FFFFFF" style={{ flex: 1 }} />
            <Boton m={m} texto="La regué otro día" onPress={() => setEligiendo({ titulo: "¿Qué día bebió?", colores: c, poner: onApuntar })} fondo="#FFFFFF" color={c.tinta} style={{ flex: 1 }} />
          </View>
          {d !== null && d <= 0 && <Boton m={m} texto="Aún está húmeda" onPress={() => onHumeda(e.planta.id)} fondo={c.fondo} color={c.tinta} />}

          <View style={{ height: m.e(78), borderRadius: m.e(28), backgroundColor: "#FFFFFF", paddingLeft: m.e(20), paddingRight: m.e(14), flexDirection: "row", alignItems: "center", gap: m.e(8) }}>
            <View style={{ flex: 1 }}>
              <T k={m.k} s={21} w={800} l={1.15} c={c.tinta}>{dias === 1 ? "Cada día" : `Cada ${dias} días`}</T>
              <Pressable onPress={explicar} hitSlop={12} accessibilityRole="button">
                <T k={m.k} s={15} w={700} c={c.tinta} style={{ textDecorationLine: "underline", opacity: 0.8 }}>{`Por qué ${dias}`}</T>
              </Pressable>
            </View>
            <BotonRedondo m={m} icono="menos" voz="Un día menos" onPress={() => onIntervalo(Math.max(1, dias - 1))} fondo={c.fondo} color={c.tinta} />
            <BotonRedondo m={m} icono="mas" voz="Un día más" onPress={() => onIntervalo(Math.min(60, dias + 1))} fondo={c.fondo} color={c.tinta} />
          </View>

          <View style={{ flexDirection: "row", gap: m.e(10) }}>
            <Pressable onPress={verLuz} accessibilityRole="button" style={{ flex: 1, height: m.e(112), borderRadius: m.e(28), backgroundColor: "#FFCF55", paddingHorizontal: m.e(18), paddingTop: m.e(15) }}>
              <T k={m.k} s={16} w={700} c="#5A3200">Luz</T>
              <T k={m.k} s={25} w={900} l={1.05} c="#5A3200" lineas={1} style={{ marginTop: m.e(3) }}>{luz}</T>
              <View style={{ height: m.e(10), borderRadius: m.e(5), backgroundColor: "#FFF1C2", marginTop: m.e(14) }}>
                <View style={{ position: "absolute", top: 0, height: m.e(10), borderRadius: m.e(5), backgroundColor: "#F09A1E", left: `${parte(e.especie.dliMin) * 100}%`, width: `${(parte(e.especie.dliIdeal) - parte(e.especie.dliMin)) * 100}%` }} />
                <View style={{ position: "absolute", top: -m.e(5), width: m.e(20), height: m.e(20), marginLeft: -m.e(10), borderRadius: m.e(10), backgroundColor: "#5A3200", left: `${Math.max(0.06, Math.min(0.94, parte(e.luz.dli))) * 100}%` }} />
              </View>
            </Pressable>
            <Pressable onPress={abonar} accessibilityRole="button" style={{ flex: 1, height: m.e(112), borderRadius: m.e(28), backgroundColor: "#D3EE6E", paddingHorizontal: m.e(18), paddingTop: m.e(15) }}>
              <T k={m.k} s={16} w={700} c="#234A0B">Abono</T>
              <T k={m.k} s={25} w={900} l={1.04} c="#234A0B" style={{ marginTop: m.e(3) }}>{abono}</T>
            </Pressable>
          </View>

          <View style={{ flexDirection: "row", gap: m.e(10) }}>
            {e.cuidados.map((x) => {
              const q = CUIDADO[x.tipo];
              return (
                <Pressable key={x.tipo} onPress={() => cuidar(x)} accessibilityRole="button" style={{ flex: 1, height: m.e(112), borderRadius: m.e(28), backgroundColor: q.fondo, paddingHorizontal: m.e(14), paddingTop: m.e(15) }}>
                  <T k={m.k} s={16} w={700} c={q.tinta} lineas={1}>{q.nombre}</T>
                  <T k={m.k} s={22} w={900} l={1.04} c={q.tinta} style={{ marginTop: m.e(3) }}>{cuando(x.dias)}</T>
                </Pressable>
              );
            })}
          </View>

          <View style={{ minHeight: m.e(156), borderRadius: m.e(28), backgroundColor: "#FFFFFF", paddingHorizontal: m.e(20), paddingVertical: m.e(17) }}>
            <T k={m.k} s={21} w={800} l={1.1} c={c.tinta}>Últimos riegos</T>
            {riegos.length === 0 ? (
              <T k={m.k} s={17} w={600} l={1.25} c={c.tinta} style={{ marginTop: m.e(14), opacity: 0.8 }}>Ninguno apuntado. Si la regaste hace poco, usa «La regué otro día».</T>
            ) : (
              <View style={{ flexDirection: "row", marginTop: m.e(13) }}>
                {Array.from({ length: 5 }, (_, i) => {
                  const f = riegos[i];
                  if (!f) return <View key={i} style={{ flex: 1 }} />;
                  const sep = todos[i + 1] ? distancia(todos[i + 1], f) : null;
                  return (
                    <Pressable
                      key={f}
                      disabled={i > 0}
                      onPress={() => avisar({ titulo: `Riego del ${diaMes(f)}`, texto: "Es el último apuntado.", planta: id, opciones: [{ texto: "Dejarlo" }, { texto: "Borrarlo", onPress: onDeshacer }] })}
                      accessibilityLabel={`Riego del ${fechaLegible(f)}`}
                      style={{ flex: 1, alignItems: "center" }}
                    >
                      <Svg width={m.e(30)} height={m.e(38)} viewBox="0 0 30 38">
                        <Path d="M15 1C19 10 29 16 29 25A14 13 0 0 1 1 25C1 16 11 10 15 1Z" fill={i === 0 ? "#2E8BEF" : "#9CCBFA"} />
                      </Svg>
                      <T k={m.k} s={15} w={800} c={c.tinta} style={{ marginTop: m.e(3) }}>{diaMesCorto(f)}</T>
                      <T k={m.k} s={14} w={600} l={1.1} c={c.tinta} style={{ opacity: 0.75 }}>{sep === null ? "" : sep === 1 ? "1 día" : `${sep} días`}</T>
                    </Pressable>
                  );
                })}
              </View>
            )}
          </View>
        </View>
      </ScrollView>
      {eligiendo && (
        <ElegirFechas
          titulo={eligiendo.titulo}
          hoy={hoy}
          pasado
          fondo={eligiendo.colores.fondo}
          tinta={eligiendo.colores.tinta}
          onCerrar={() => setEligiendo(null)}
          onElegir={(f) => {
            eligiendo.poner(f);
            setEligiendo(null);
          }}
        />
      )}
    </View>
  );
}
