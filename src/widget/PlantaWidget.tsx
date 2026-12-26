import { FlexWidget, SvgWidget, TextWidget } from "react-native-android-widget";
import { PROPORCION_SVG, SVG_PLANTA } from "./plantasSvg";
import type { Paleta } from "./paletas";
import { ilustracionDe } from "./resumen";
import type { Seleccion } from "./seleccion";

type Color = `#${string}`;
const col = (c: string) => c as Color;

const ANCHO_SVG = 58;
const ALTO_SVG = Math.round(ANCHO_SVG * PROPORCION_SVG);
const ANCHO_BARRA = 64;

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

// ilustracion: planta que se dibuja a la derecha (la de la selección, o la del día en la frase)
export function crearWidget(sel: Seleccion, p: Paleta, ilustracionDelDia: string) {
  const conPlanta = sel.tipo === "ahora" || sel.tipo === "proxima";
  const clave = conPlanta ? ilustracionDe(sel.id, sel.nombre) : ilustracionDelDia;
  const svg = SVG_PLANTA[clave] ?? SVG_PLANTA.espatifilo;
  const colorEstado = sel.tipo === "ahora" ? p.rojo : p.amarillo;

  return (
    <FlexWidget
      clickAction="OPEN_APP"
      style={{
        width: "match_parent",
        height: "match_parent",
        flexDirection: "row",
        padding: 14,
        borderRadius: 28,
        backgroundGradient: { from: col(p.fondo1), to: col(p.fondo2), orientation: "TL_BR" },
      }}
    >
      <FlexWidget style={{ flex: 1, height: "match_parent", flexDirection: "column", justifyContent: "space-between" }}>
        {conPlanta ? (
          <FlexWidget style={{ flexDirection: "column" }}>
            <TextWidget
              text={sel.dias === 0 ? "Hoy" : String(Math.abs(sel.dias))}
              style={{ fontSize: sel.dias === 0 ? 34 : 44, fontWeight: "bold", color: col(colorEstado) }}
            />
            <TextWidget text={etiquetaDias(sel.dias)} maxLines={1} style={{ fontSize: 11, color: col(p.etiqueta) }} />
            <FlexWidget style={{ height: 6 }} />
            <Barra p={p} fraccion={sel.fraccion} color={colorEstado} />
          </FlexWidget>
        ) : (
          <FlexWidget style={{ flexDirection: "column" }}>
            <TextWidget text="TUS PLANTAS" style={{ fontSize: 10, fontWeight: "bold", letterSpacing: 1, color: col(p.etiqueta) }} />
            <TextWidget
              text={sel.tipo === "contento" ? sel.frase : sel.nombre}
              maxLines={5}
              truncate="END"
              style={{
                fontSize: sel.tipo === "contento" ? (sel.frase.length > 40 ? 14 : 16) : 16,
                fontWeight: "bold",
                color: col(p.nombrePlanta),
              }}
            />
            {sel.tipo === "vacio" && (
              <TextWidget text={sel.detalle} maxLines={3} truncate="END" style={{ fontSize: 11, color: col(p.secundario) }} />
            )}
          </FlexWidget>
        )}

        {conPlanta && (
          <FlexWidget style={{ flexDirection: "column" }}>
            <TextWidget text={sel.nombre} maxLines={2} truncate="END" style={{ fontSize: 14, fontWeight: "bold", color: col(p.nombrePlanta) }} />
            <TextWidget
              text={sel.tipo === "ahora" && sel.masPendientes > 0 ? `+${sel.masPendientes} más` : sel.detalle.split(" · ")[0]}
              maxLines={1}
              style={{ fontSize: 11, color: col(p.secundario) }}
            />
            <FlexWidget style={{ height: 6 }} />
            <FlexWidget
              clickAction="REGAR"
              clickActionData={{ id: sel.id }}
              style={{
                width: "match_parent",
                height: 30,
                alignItems: "center",
                justifyContent: "center",
                borderRadius: 15,
                backgroundColor: col(p.botonFondo),
              }}
            >
              <TextWidget
                text="Regada"
                clickAction="REGAR"
                clickActionData={{ id: sel.id }}
                style={{ fontSize: 13, fontWeight: "bold", color: col(p.botonTexto) }}
              />
            </FlexWidget>
          </FlexWidget>
        )}
      </FlexWidget>

      <FlexWidget style={{ height: "match_parent", justifyContent: "flex-end", alignItems: "flex-end" }}>
        <SvgWidget svg={svg} style={{ width: ANCHO_SVG, height: ALTO_SVG }} />
      </FlexWidget>
    </FlexWidget>
  );
}
