import { FlexWidget, SvgWidget, TextWidget } from "react-native-android-widget";
import { SVG_PLANTA } from "./plantasSvg";
import type { Celda, NivelCelda } from "./resumen";

const CLARO = {
  fondo: "#F6F0E1",
  fondo2: "#E9DDC3",
  nombre: "#2B2118",
  numero: { tarde: "#C0392B", hoy: "#C0392B", pronto: "#B26B00", bien: "#2E6A44", sin_datos: "#7C8A80" },
} as const;
const OSCURO = {
  fondo: "#12261B",
  fondo2: "#0A1A12",
  nombre: "#F2F5EE",
  numero: { tarde: "#FF6B5E", hoy: "#FF6B5E", pronto: "#FFD54A", bien: "#9FDCAB", sin_datos: "#93A298" },
} as const;
type Paleta = { fondo: string; fondo2: string; nombre: string; numero: Record<NivelCelda, string> };

const ANCHO_PLANTA = 44;
const ALTO_PLANTA = Math.round((ANCHO_PLANTA * 226) / 180);

function Contenido({ items, c }: { items: Celda[]; c: Paleta }) {
  const visibles = items.slice(0, 6);
  return (
    <FlexWidget
      clickAction="OPEN_APP"
      style={{
        width: "match_parent",
        height: "match_parent",
        flexDirection: "row",
        alignItems: "center",
        justifyContent: "space-between",
        paddingHorizontal: 8,
        paddingVertical: 10,
        borderRadius: 28,
        backgroundGradient: { from: c.fondo as `#${string}`, to: c.fondo2 as `#${string}`, orientation: "TOP_BOTTOM" },
      }}
    >
      {visibles.length === 0 ? (
        <TextWidget text="Abre la app para añadir plantas" style={{ fontSize: 14, color: c.nombre as `#${string}` }} />
      ) : (
        visibles.map((it) => (
          <FlexWidget
            key={it.id}
            style={{ flex: 1, height: "match_parent", flexDirection: "column", alignItems: "center", justifyContent: "space-between" }}
          >
            <SvgWidget svg={SVG_PLANTA[it.ilustracion] ?? SVG_PLANTA.espatifilo} style={{ width: ANCHO_PLANTA, height: ALTO_PLANTA }} />
            <TextWidget
              text={it.texto}
              maxLines={1}
              style={{ fontSize: 13, fontWeight: "bold", color: c.numero[it.nivel] as `#${string}` }}
            />
            <TextWidget
              text={it.nombre}
              maxLines={1}
              truncate="END"
              style={{ fontSize: 10, color: c.nombre as `#${string}` }}
            />
          </FlexWidget>
        ))
      )}
    </FlexWidget>
  );
}

export function crearResumen(items: Celda[]) {
  return { light: <Contenido items={items} c={CLARO} />, dark: <Contenido items={items} c={OSCURO} /> };
}
