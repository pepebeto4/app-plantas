import type { ReactNode } from "react";
import { Pressable, ScrollView, StyleSheet, Text, View } from "react-native";
import type { EstadoPlanta } from "../calculo";
import { ABONO_MAX, ABONO_MIN } from "../core/abono";
import { fechaLegible, haceDias, isoLocal, textoDias } from "../fechas";
import { ETIQUETA_ESTADO, ETIQUETA_LUZ, num, useTema, type Tema } from "./tema";

interface Props {
  e: EstadoPlanta;
  onVolver: () => void;
  onRegar: (fecha: string) => void;
  onDeshacer: () => void;
  onIntervalo: (dias: number | undefined) => void; // undefined = automático
  onAbonar: (fecha: string) => void;
  onDeshacerAbono: () => void;
  onIntervaloAbono: (dias: number) => void;
}

const OPCIONES_FECHA = [
  { etiqueta: "Hoy", dias: 0 },
  { etiqueta: "Ayer", dias: 1 },
  { etiqueta: "Hace 3 días", dias: 3 },
  { etiqueta: "Hace 1 semana", dias: 7 },
];

export function Ficha({ e, onVolver, onRegar, onDeshacer, onIntervalo, onAbonar, onDeshacerAbono, onIntervaloAbono }: Props) {
  const t = useTema();
  const s = estilos(t);
  const { riego, luz, especie, valoracionLuz } = e;
  const color = t[riego.estado];
  const historial = [...e.planta.historialRiegos].reverse();
  const hoy = isoLocal();
  const { abono } = e;
  const historialAbonos = [...(e.planta.historialAbonos ?? [])].reverse();
  const abonadoHoy = e.planta.ultimoAbono === hoy;
  const mediaReal = mediaDias(e.planta.historialRiegos);

  const estadoLuz =
    valoracionLuz.estado === "insuficiente"
      ? "Por debajo del mínimo de la especie"
      : valoracionLuz.estado === "justa"
        ? "Suficiente, por debajo del ideal"
        : "Adecuada";

  return (
    <ScrollView style={{ backgroundColor: t.fondo }} contentContainerStyle={s.contenido}>
      <Pressable onPress={onVolver} hitSlop={12} accessibilityRole="button">
        <Text style={s.volver}>‹ Plantas</Text>
      </Pressable>

      <View style={{ gap: 4 }}>
        <Text style={s.titulo}>{e.planta.nombre}</Text>
        <Text style={[s.estado, { color }]}>
          {ETIQUETA_ESTADO[riego.estado]}
          {riego.proximoRiego && riego.diasRestantes !== null
            ? ` · próximo riego ${fechaLegible(riego.proximoRiego)} (${textoDias(riego.diasRestantes)})`
            : ""}
        </Text>
      </View>

      <Seccion t={t} titulo="Registrar riego">
        <View style={s.opciones}>
          {OPCIONES_FECHA.map((o) => {
            const fecha = haceDias(o.dias);
            const hecho = e.planta.historialRiegos.includes(fecha);
            return (
              <Pressable
                key={o.dias}
                onPress={() => onRegar(fecha)}
                disabled={hecho}
                style={({ pressed }: { pressed: boolean }) => [
                  s.opcion,
                  o.dias === 0 && !hecho && { backgroundColor: t.acento, borderColor: t.acento },
                  hecho && { opacity: 0.45 },
                  pressed && { opacity: 0.7 },
                ]}
                accessibilityRole="button"
              >
                <Text style={[s.opcionTexto, o.dias === 0 && !hecho && { color: t.acentoTexto }]}>{o.etiqueta}</Text>
              </Pressable>
            );
          })}
        </View>
        {historial.length > 0 && (
          <Pressable onPress={onDeshacer} hitSlop={8} accessibilityRole="button">
            <Text style={s.enlace}>Deshacer último riego ({fechaLegible(historial[0])})</Text>
          </Pressable>
        )}
      </Seccion>

      <Seccion t={t} titulo="Intervalo de riego">
        <View style={s.paso}>
          <Pressable
            onPress={() => onIntervalo(Math.max(1, Math.round(riego.intervaloDias) - 1))}
            style={s.paso_boton}
            accessibilityRole="button"
            accessibilityLabel="Un día menos"
          >
            <Text style={s.paso_signo}>−</Text>
          </Pressable>
          <View style={{ alignItems: "center", flex: 1 }}>
            <Text style={s.paso_valor}>{Math.round(riego.intervaloDias)} días</Text>
            <Text style={s.nota}>{riego.fijoPlanta ? "Fijado a mano" : riego.fijo ? "Fijo de la especie" : "Automático"}</Text>
          </View>
          <Pressable
            onPress={() => onIntervalo(Math.min(30, Math.round(riego.intervaloDias) + 1))}
            style={s.paso_boton}
            accessibilityRole="button"
            accessibilityLabel="Un día más"
          >
            <Text style={s.paso_signo}>+</Text>
          </Pressable>
        </View>
        {riego.fijoPlanta && (
          <Pressable onPress={() => onIntervalo(undefined)} hitSlop={8} accessibilityRole="button">
            <Text style={s.enlace}>Volver al cálculo automático</Text>
          </Pressable>
        )}
      </Seccion>

      <Seccion t={t} titulo="Cómo se calcula el intervalo">
        {riego.fijo ? (
          <Text style={s.nota}>
            {riego.fijoPlanta ? "Intervalo fijado a mano en esta planta" : "Intervalo fijado para la especie"}: no depende de la época, el clima ni la luz.
          </Text>
        ) : (
          <>
            <Fila t={t} etiqueta="Base de la especie en esta época" valor={`${num(riego.base)} días`} />
            <Fila t={t} etiqueta="Clima de los últimos días" valor={`× ${num(riego.fClima, 2)}`} />
            <Fila t={t} etiqueta="Luz que recibe" valor={`× ${num(riego.fLuz, 2)}`} />
            <Fila t={t} etiqueta="Tamaño de maceta" valor={`× ${num(riego.fMaceta, 2)}`} />
          </>
        )}
        <View style={s.separador} />
        <Fila t={t} etiqueta="Intervalo" valor={`${num(riego.intervaloDias)} días`} fuerte />
        <Text style={s.nota}>Señal de sed: {especie.señalSed}. Comprueba el sustrato antes de regar.</Text>
      </Seccion>

      <Seccion t={t} titulo="Abonado">
        <Text style={[s.estado, { color: abono.estado === "atrasada" || abono.estado === "hoy" ? t.atrasada : t.texto }]}>
          {textoEstadoAbono(abono)}
        </Text>
        {abono.activo && (
          <Pressable
            onPress={() => onAbonar(hoy)}
            disabled={abonadoHoy}
            style={({ pressed }: { pressed: boolean }) => [
              s.opcion,
              !abonadoHoy && { backgroundColor: t.acento, borderColor: t.acento },
              abonadoHoy && { opacity: 0.45 },
              pressed && { opacity: 0.7 },
              { alignSelf: "flex-start" },
            ]}
            accessibilityRole="button"
          >
            <Text style={[s.opcionTexto, !abonadoHoy && { color: t.acentoTexto }]}>Abonada hoy</Text>
          </Pressable>
        )}
        <View style={s.paso}>
          <Pressable
            onPress={() => onIntervaloAbono(Math.max(ABONO_MIN, abono.intervalo - 7))}
            style={s.paso_boton}
            accessibilityRole="button"
            accessibilityLabel="Abonar con más frecuencia"
          >
            <Text style={s.paso_signo}>−</Text>
          </Pressable>
          <View style={{ alignItems: "center", flex: 1 }}>
            <Text style={s.paso_valor}>cada {abono.intervalo} días</Text>
            <Text style={s.nota}>Primavera y verano (marzo a septiembre)</Text>
          </View>
          <Pressable
            onPress={() => onIntervaloAbono(Math.min(ABONO_MAX, abono.intervalo + 7))}
            style={s.paso_boton}
            accessibilityRole="button"
            accessibilityLabel="Abonar con menos frecuencia"
          >
            <Text style={s.paso_signo}>+</Text>
          </Pressable>
        </View>
        {historialAbonos.length > 0 && (
          <Pressable onPress={onDeshacerAbono} hitSlop={8} accessibilityRole="button">
            <Text style={s.enlace}>Deshacer último abonado ({fechaLegible(historialAbonos[0])})</Text>
          </Pressable>
        )}
      </Seccion>

      <Seccion t={t} titulo="Luz hoy">
        <Fila t={t} etiqueta="Luz diaria (DLI)" valor={`${num(luz.dli)} mol/m²`} fuerte />
        <Fila t={t} etiqueta="Rango de la especie" valor={`${num(especie.dliMin)}–${num(especie.dliIdeal)}`} />
        <Fila t={t} etiqueta="Nivel" valor={ETIQUETA_LUZ[e.nivel]} />
        <Fila t={t} etiqueta="Máximo estimado" valor={`${Math.round(luz.luxMediodia).toLocaleString("es-ES")} lux`} />
        <Fila t={t} etiqueta="Sol directo sobre la planta" valor={`${num(luz.horasSolEnPunto)} h`} />
        <Text style={[s.nota, valoracionLuz.estado === "insuficiente" && { color: t.atrasada }]}>{estadoLuz}.</Text>
      </Seccion>

      <Seccion t={t} titulo="Historial de riegos">
        {mediaReal !== null && <Fila t={t} etiqueta="Media real entre riegos" valor={`${num(mediaReal)} días`} fuerte />}
        {historial.length === 0 ? (
          <Text style={s.nota}>Sin riegos registrados.</Text>
        ) : (
          historial.slice(0, 12).map((f, i) => {
            const anterior = historial[i + 1];
            const separacion = anterior
              ? Math.round((Date.parse(f) - Date.parse(anterior)) / 86400000)
              : null;
            return (
              <Fila
                key={f}
                t={t}
                etiqueta={f === hoy ? "Hoy" : fechaLegible(f)}
                valor={separacion !== null ? `${separacion} d después` : ""}
              />
            );
          })
        )}
      </Seccion>
    </ScrollView>
  );
}

function mediaDias(fechas: string[]): number | null {
  if (fechas.length < 2) return null;
  const orden = [...fechas].sort();
  const dias = (Date.parse(orden[orden.length - 1]) - Date.parse(orden[0])) / 86400000;
  return dias / (orden.length - 1);
}

function textoEstadoAbono(a: EstadoPlanta["abono"]): string {
  if (a.estado === "parado")
    return `Parado en otoño e invierno. Se reanuda el ${a.proximo ? fechaLegible(a.proximo) : "1 de marzo"}.`;
  if (a.estado === "sin_datos") return "Sin abonados registrados. Anota el último para empezar el calendario.";
  const cuando = a.diasRestantes !== null ? textoDias(a.diasRestantes) : "";
  if (a.estado === "atrasada") return `Abono atrasado: tocaba ${cuando}.`;
  if (a.estado === "hoy") return "Toca abonar hoy.";
  return `Próximo abonado ${a.proximo ? fechaLegible(a.proximo) : ""} (${cuando}).`;
}

function Seccion({ t, titulo, children }: { t: Tema; titulo: string; children: ReactNode }) {
  return (
    <View style={{ backgroundColor: t.superficie, borderRadius: 14, padding: 16, gap: 10 }}>
      <Text style={{ color: t.tenue, fontSize: 12, fontWeight: "600", letterSpacing: 0.6, textTransform: "uppercase" }}>
        {titulo}
      </Text>
      {children}
    </View>
  );
}

function Fila({ t, etiqueta, valor, fuerte }: { t: Tema; etiqueta: string; valor: string; fuerte?: boolean }) {
  return (
    <View style={{ flexDirection: "row", justifyContent: "space-between", gap: 12 }}>
      <Text style={{ color: fuerte ? t.texto : t.tenue, fontSize: 15, flex: 1 }}>{etiqueta}</Text>
      <Text
        style={{
          color: t.texto,
          fontSize: 15,
          fontWeight: fuerte ? "700" : "500",
          fontVariant: ["tabular-nums"],
        }}
      >
        {valor}
      </Text>
    </View>
  );
}

const estilos = (t: Tema) =>
  StyleSheet.create({
    contenido: { paddingHorizontal: 16, paddingTop: 8, paddingBottom: 48, gap: 14 },
    volver: { color: t.acento, fontSize: 17, paddingVertical: 4 },
    titulo: { color: t.texto, fontSize: 30, fontWeight: "700", letterSpacing: -0.4 },
    estado: { fontSize: 15, fontWeight: "600" },
    opciones: { flexDirection: "row", flexWrap: "wrap", gap: 8 },
    opcion: {
      borderWidth: 1,
      borderColor: t.linea,
      borderRadius: 999,
      paddingHorizontal: 14,
      paddingVertical: 9,
    },
    opcionTexto: { color: t.texto, fontSize: 14, fontWeight: "600" },
    enlace: { color: t.tenue, fontSize: 14, textDecorationLine: "underline" },
    paso: { flexDirection: "row", alignItems: "center", gap: 12 },
    paso_boton: {
      width: 44,
      height: 44,
      borderRadius: 22,
      borderWidth: 1,
      borderColor: t.linea,
      alignItems: "center",
      justifyContent: "center",
    },
    paso_signo: { color: t.texto, fontSize: 24, fontWeight: "500", lineHeight: 26 },
    paso_valor: { color: t.texto, fontSize: 20, fontWeight: "700", fontVariant: ["tabular-nums"] },
    separador: { height: StyleSheet.hairlineWidth, backgroundColor: t.linea },
    nota: { color: t.tenue, fontSize: 13, lineHeight: 18 },
  });
