import { FlexWidget, SvgWidget, TextWidget } from "react-native-android-widget";
import type { Paleta } from "./paletas";
import { RATIO_PLANTA, SVG_PLANTA } from "./plantasSvg";
import { ilustracionDe } from "./resumen";
import type { Seleccion } from "./seleccion";
import { ajustarTexto, disenoFrase, INTERIOR } from "./texto";

type Color = `#${string}`;
const col = (c: string) => c as Color;

const ANCHO_BARRA = 64;
const ALTO_FILA_INFERIOR = 44;
const ANCHO_BOTON = 66;
const ANCHO_PLANTA_ESTADO = 62;

function etiquetaDias(dias: number): string {
  if (dias < 0) return dias === -1 ? "día de retraso" : "días de retraso";
  if (dias === 0) return "toca regar";
  return dias === 1 ? "día para regar" : "días para regar";
}

function Barra({ p, fraccion, color }: { p: Paleta; fraccion: number; color: string }) {
  return (
    <FlexWidget style={{ width: ANCHO_BARRA, height: 6, borderRadius: 3, backgroundColor: col(p.pista) }}>
      <FlexWidget style={{ width: Math.max(4, Math.round(ANCHO_BARRA * fraccion)), height: 6, borderRadius: 3, backgroundColor: col(color) }} />
    </FlexWidget>
  );
}

// Dibujo de la planta a un ancho dado; el alto sale de su proporción real.
function Planta({ clave, ancho, altoMax }: { clave: string; ancho: number; altoMax?: number }) {
  const k = SVG_PLANTA[clave] ? clave : "espatifilo";
  const ratio = RATIO_PLANTA[k];
  const w = altoMax ? Math.min(ancho, Math.floor(altoMax / ratio)) : ancho;
  return <SvgWidget svg={SVG_PLANTA[k]} style={{ width: w, height: Math.round(w * ratio) }} />;
}

function Marco({ p, children, direccion = "column" }: { p: Paleta; children: React.ReactNode; direccion?: "row" | "column" }) {
  return (
    <FlexWidget
      clickAction="OPEN_APP"
      style={{
        width: "match_parent",
        height: "match_parent",
        flexDirection: direccion,
        padding: 14,
        borderRadius: 28,
        backgroundGradient: { from: col(p.fondo1), to: col(p.fondo2), orientation: "TL_BR" },
      }}
    >
      {children}
    </FlexWidget>
  );
}

// Planta que toca (hoy, atrasada o faltan 1-2 días): número y barra arriba, planta a la derecha,
// nombre y botón en una fila inferior a todo el ancho.
function Estado({ sel, p }: { sel: Extract<Seleccion, { tipo: "ahora" | "proxima" }>; p: Paleta }) {
  const color = sel.tipo === "ahora" ? p.rojo : p.amarillo;
  const clave = ilustracionDe(sel.id, sel.nombre);
  const anchoNombre = INTERIOR.ancho - ANCHO_BOTON - 8;
  const nombre = ajustarTexto(sel.nombre, anchoNombre, ALTO_FILA_INFERIOR, 14, 10);
  const extra = sel.tipo === "ahora" && sel.masPendientes > 0 && nombre.lineas === 1 ? `+${sel.masPendientes} más` : null;
  const altoFilaSuperior = INTERIOR.alto - ALTO_FILA_INFERIOR - 6;
  return (
    <Marco p={p}>
      <FlexWidget style={{ flex: 1, width: "match_parent", flexDirection: "row", justifyContent: "space-between" }}>
        <FlexWidget style={{ flexDirection: "column" }}>
          <TextWidget
            text={sel.dias === 0 ? "Hoy" : String(Math.abs(sel.dias))}
            style={{ fontSize: sel.dias === 0 ? 32 : 40, fontWeight: "bold", color: col(color) }}
          />
          <TextWidget text={etiquetaDias(sel.dias)} maxLines={2} style={{ fontSize: 11, color: col(p.etiqueta) }} />
          <FlexWidget style={{ height: 6 }} />
          <Barra p={p} fraccion={sel.fraccion} color={color} />
        </FlexWidget>
        <FlexWidget style={{ height: "match_parent", justifyContent: "flex-end", alignItems: "flex-end" }}>
          <Planta clave={clave} ancho={ANCHO_PLANTA_ESTADO} altoMax={altoFilaSuperior} />
        </FlexWidget>
      </FlexWidget>
      <FlexWidget style={{ width: "match_parent", height: ALTO_FILA_INFERIOR, flexDirection: "row", alignItems: "center", justifyContent: "space-between" }}>
        <FlexWidget style={{ flexDirection: "column", width: anchoNombre }}>
          <TextWidget text={sel.nombre} maxLines={2} style={{ fontSize: nombre.fuente, fontWeight: "bold", color: col(p.nombrePlanta) }} />
          {extra && <TextWidget text={extra} maxLines={1} style={{ fontSize: 10, color: col(p.secundario) }} />}
        </FlexWidget>
        <FlexWidget
          clickAction="REGAR"
          clickActionData={{ id: sel.id }}
          style={{ width: ANCHO_BOTON, height: 30, alignItems: "center", justifyContent: "center", borderRadius: 15, backgroundColor: col(p.botonFondo) }}
        >
          <TextWidget
            text="Regada"
            clickAction="REGAR"
            clickActionData={{ id: sel.id }}
            style={{ fontSize: 13, fontWeight: "bold", color: col(p.botonTexto) }}
          />
        </FlexWidget>
      </FlexWidget>
    </Marco>
  );
}

// Frase del día (o aviso sin fechas): texto con el tamaño más grande que cabe, sin partir palabras,
// y una planta grande. Si la frase tiene palabras largas, la planta baja y el texto usa todo el ancho.
function Frase({ texto, detalle, clave, p }: { texto: string; detalle?: string; clave: string; p: Paleta }) {
  const ratio = RATIO_PLANTA[SVG_PLANTA[clave] ? clave : "espatifilo"];
  const d = disenoFrase(texto, ratio);
  const etiqueta = (
    <TextWidget text="TUS PLANTAS" style={{ fontSize: 10, fontWeight: "bold", letterSpacing: 1, color: col(p.etiqueta) }} />
  );
  const cuerpo = (
    <FlexWidget style={{ flexDirection: "column" }}>
      <TextWidget text={texto} maxLines={8} style={{ fontSize: d.ajuste.fuente, fontWeight: "bold", color: col(p.nombrePlanta) }} />
      {detalle && <TextWidget text={detalle} maxLines={3} style={{ fontSize: 11, color: col(p.secundario) }} />}
    </FlexWidget>
  );
  if (d.modo === "apilado") {
    return (
      <Marco p={p}>
        {etiqueta}
        <FlexWidget style={{ flex: 1, width: "match_parent", flexDirection: "column", justifyContent: "space-between" }}>
          {cuerpo}
          <FlexWidget style={{ width: "match_parent", alignItems: "flex-end" }}>
            <Planta clave={clave} ancho={d.anchoPlanta} />
          </FlexWidget>
        </FlexWidget>
      </Marco>
    );
  }
  return (
    <Marco p={p} direccion="row">
      <FlexWidget style={{ flex: 1, height: "match_parent", flexDirection: "column" }}>
        {etiqueta}
        {cuerpo}
      </FlexWidget>
      <FlexWidget style={{ height: "match_parent", justifyContent: "flex-end", alignItems: "flex-end" }}>
        <Planta clave={clave} ancho={d.anchoPlanta} altoMax={INTERIOR.alto} />
      </FlexWidget>
    </Marco>
  );
}

// ilustracionDelDia: planta que acompaña a la frase
export function crearWidget(sel: Seleccion, p: Paleta, ilustracionDelDia: string) {
  if (sel.tipo === "ahora" || sel.tipo === "proxima") return <Estado sel={sel} p={p} />;
  if (sel.tipo === "contento") return <Frase texto={sel.frase} clave={ilustracionDelDia} p={p} />;
  return <Frase texto={sel.nombre} detalle={sel.detalle} clave={ilustracionDelDia} p={p} />;
}
