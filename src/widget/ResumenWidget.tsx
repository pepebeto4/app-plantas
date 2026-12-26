import { FlexWidget, SvgWidget, TextWidget } from "react-native-android-widget";
import type { Paleta } from "./paletas";
import { RATIO_PLANTA, SVG_PLANTA } from "./plantasSvg";
import type { Celda, NivelCelda } from "./resumen";

type Color = `#${string}`;
const col = (c: string) => c as Color;

const ANCHO_MAX = 50;
const ALTO_MAX = 74;

function colorNivel(n: NivelCelda, p: Paleta): string {
  if (n === "tarde" || n === "hoy") return p.rojo;
  if (n === "pronto") return p.amarillo;
  return p.secundario;
}

function PlantaCelda({ clave }: { clave: string }) {
  const k = SVG_PLANTA[clave] ? clave : "espatifilo";
  const ratio = RATIO_PLANTA[k];
  const w = Math.min(ANCHO_MAX, Math.floor(ALTO_MAX / ratio));
  return <SvgWidget svg={SVG_PLANTA[k]} style={{ width: w, height: Math.round(w * ratio) }} />;
}

export function crearResumen(items: Celda[], p: Paleta) {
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
        backgroundGradient: { from: col(p.fondo1), to: col(p.fondo2), orientation: "TL_BR" },
      }}
    >
      {visibles.length === 0 ? (
        <TextWidget text="Abre la app para añadir plantas" style={{ fontSize: 14, color: col(p.nombrePlanta) }} />
      ) : (
        visibles.map((it) => (
          <FlexWidget
            key={it.id}
            style={{ flex: 1, height: "match_parent", flexDirection: "column", alignItems: "center", justifyContent: "space-between" }}
          >
            <PlantaCelda clave={it.ilustracion} />
            <TextWidget text={it.texto} maxLines={1} style={{ fontSize: 13, fontWeight: "bold", color: col(colorNivel(it.nivel, p)) }} />
            <TextWidget text={it.nombre} maxLines={1} truncate="END" style={{ fontSize: 10, color: col(p.nombrePlanta) }} />
          </FlexWidget>
        ))
      )}
    </FlexWidget>
  );
}
