import { FlexWidget, ImageWidget, OverlapWidget, TextWidget } from "react-native-android-widget";
import { FONDOS, type Fondo } from "./fondos";
import { FRASES_PLANTA } from "./frasesPlanta";
import type { Paleta } from "./paletas";
import type { Seleccion } from "./seleccion";
import { ajustarTexto } from "./texto";

// Widget "Hoja" 2×2: fondo con degradado y la hoja de la planta (PNG sin texto) y el texto encima.
// Diseño de referencia: lienzo de 340 px; aquí 1 px de diseño = ESCALA dp.
type Color = `#${string}`;
const col = (c: string) => c as Color;
const ESCALA = 0.52;
const dp = (px: number) => Math.round(px * ESCALA * 10) / 10;

const RADIO = 28;
const MARGEN_X = dp(22);
const ANCHO_TEXTO = 150; // dp útiles para texto
const TAMANO_IMAGEN = 360;

// Una de las dos paletas de cada estado, fija durante el día y distinta según la planta.
function elegir(opciones: Fondo[], dia: number, id: string): Fondo {
  let h = 0;
  for (const c of id) h = (h * 31 + c.charCodeAt(0)) >>> 0;
  return opciones[(dia + h) % opciones.length];
}

function Marco({ fondo, children }: { fondo: Fondo; children: React.ReactNode }) {
  return (
    <FlexWidget clickAction="OPEN_APP" style={{ width: "match_parent", height: "match_parent", borderRadius: RADIO }}>
      <OverlapWidget style={{ width: "match_parent", height: "match_parent", borderRadius: RADIO, overflow: "hidden" }}>
        <ImageWidget
          image={fondo.archivo as never}
          imageWidth={TAMANO_IMAGEN}
          imageHeight={TAMANO_IMAGEN}
          radius={RADIO}
          resizeMode="cover"
          style={{ width: "match_parent", height: "match_parent" }}
        />
        {children}
      </OverlapWidget>
    </FlexWidget>
  );
}

function cifraYUnidad(dias: number): { cifra: string; unidad: string } {
  if (dias === 0) return { cifra: "HOY", unidad: "toca regar" };
  if (dias < 0) return { cifra: `−${-dias}`, unidad: dias === -1 ? "día tarde" : "días tarde" };
  return { cifra: String(dias), unidad: dias === 1 ? "día queda" : "días quedan" };
}

function Sed({ id, nombre, dias, fondo }: { id: string; nombre: string; dias: number; fondo: Fondo }) {
  const { cifra, unidad } = cifraYUnidad(dias);
  const nom = ajustarTexto(nombre, ANCHO_TEXTO - 8, dp(34) * 2.4, 17.5, 12);
  return (
    <Marco fondo={fondo}>
      <FlexWidget
        style={{
          width: "match_parent",
          height: "match_parent",
          flexDirection: "column",
          justifyContent: "space-between",
          paddingLeft: MARGEN_X,
          paddingRight: dp(20),
          paddingTop: dp(14),
          paddingBottom: dp(20),
        }}
      >
        <FlexWidget style={{ flexDirection: "column" }}>
          <TextWidget text={cifra} maxLines={1} style={{ fontSize: cifra === "HOY" ? 38 : 56, fontWeight: "bold", color: col(fondo.texto) }} />
          <TextWidget text={unidad} maxLines={1} style={{ fontSize: 13, fontWeight: "bold", color: col(fondo.texto) }} />
        </FlexWidget>
        <FlexWidget style={{ flexDirection: "column" }}>
          <TextWidget text={nombre} maxLines={2} style={{ fontSize: nom.fuente, fontWeight: "bold", color: col(fondo.texto) }} />
          <FlexWidget style={{ height: 6 }} />
          <FlexWidget
            clickAction="REGAR"
            clickActionData={{ id }}
            style={{
              width: "match_parent",
              height: dp(62),
              borderRadius: dp(31),
              alignItems: "center",
              justifyContent: "center",
              backgroundColor: col(fondo.botonFondo ?? "#FFFFFF"),
            }}
          >
            <TextWidget
              text="Regada"
              clickAction="REGAR"
              clickActionData={{ id }}
              style={{ fontSize: 15, fontWeight: "bold", color: col(fondo.botonTexto ?? "#000000") }}
            />
          </FlexWidget>
        </FlexWidget>
      </FlexWidget>
    </Marco>
  );
}

function Calma({ frase, pie, fondo }: { frase: string; pie: string; fondo: Fondo }) {
  const aj = ajustarTexto(frase, ANCHO_TEXTO, 62, 17, 11);
  return (
    <Marco fondo={fondo}>
      <FlexWidget
        style={{
          width: "match_parent",
          height: "match_parent",
          flexDirection: "column",
          justifyContent: "flex-end",
          paddingLeft: MARGEN_X,
          paddingRight: dp(20),
          paddingBottom: dp(24),
        }}
      >
        <TextWidget text={frase} maxLines={4} style={{ fontSize: aj.fuente, fontWeight: "bold", color: col(fondo.texto) }} />
        <FlexWidget style={{ height: 6 }} />
        <TextWidget text={pie} maxLines={1} style={{ fontSize: 11.5, fontWeight: "bold", color: col(fondo.texto) }} />
      </FlexWidget>
    </Marco>
  );
}

function diaDe(iso: string): number {
  const [a, m, d] = iso.split("-").map(Number);
  return Math.floor(Date.UTC(a, m - 1, d) / 86400000);
}

// Para el estado sin fechas: usa el fondo de calma del poto
function SinFechas({ nombre, detalle, fondo }: { nombre: string; detalle: string; fondo: Fondo }) {
  return <Calma frase={`${nombre}. ${detalle}`} pie="Abre la app" fondo={fondo} />;
}

export function crearWidget(sel: Seleccion, _paleta: Paleta, _ilustracion: string, hoy: string) {
  const dia = diaDe(hoy);
  if (sel.tipo === "ahora" || sel.tipo === "proxima") {
    const f = FONDOS[sel.id] ?? FONDOS.poto;
    return <Sed id={sel.id} nombre={sel.nombre} dias={sel.dias} fondo={elegir(f.sed, dia, sel.id)} />;
  }
  if (sel.tipo === "contento") {
    const clave = FONDOS[sel.id] ? sel.id : "poto";
    const fondo = elegir(FONDOS[clave].calma, dia, sel.id);
    const frases = FRASES_PLANTA[clave];
    const frase = frases[dia % frases.length];
    return <Calma frase={frase} pie={`${sel.nombre} · en ${sel.dias} días`} fondo={fondo} />;
  }
  return <SinFechas nombre={sel.nombre} detalle={sel.detalle} fondo={elegir(FONDOS.poto.calma, dia, "poto")} />;
}
