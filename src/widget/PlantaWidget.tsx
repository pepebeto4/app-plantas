import { FlexWidget, ImageWidget, OverlapWidget, SvgWidget } from "react-native-android-widget";
import { turnoActual } from "./azar";
import { componer, LIENZO, svgTextos } from "./composicion";
import { IMAGENES } from "./imagenes";
import type { Seleccion } from "./seleccion";

const RADIO = 28;
const PROPORCION = LIENZO.ancho / LIENZO.alto;

// El dibujo llena el widget si su forma se parece al lienzo; si se ha redimensionado mucho, se centra entero.
export function medidas(ancho: number, alto: number): { w: number; h: number } {
  const p = ancho / alto;
  if (Math.abs(p / PROPORCION - 1) <= 0.12) return { w: ancho, h: alto };
  return p > PROPORCION ? { w: alto * PROPORCION, h: alto } : { w: ancho, h: ancho / PROPORCION };
}

export function crearWidget(sel: Seleccion, info: { width: number; height: number }, turno: number = turnoActual()) {
  const c = componer(sel, turno);
  const { w, h } = medidas(info.width || 180, info.height || 194);
  const y = h / LIENZO.alto;
  return (
    <FlexWidget
      clickAction="OPEN_APP"
      accessibilityLabel={c.descripcion}
      style={{ width: "match_parent", height: "match_parent", alignItems: "center", justifyContent: "center" }}
    >
      <OverlapWidget style={{ width: w, height: h, borderRadius: RADIO, overflow: "hidden" }}>
        <ImageWidget image={IMAGENES[c.imagen]} imageWidth={w} imageHeight={h} radius={RADIO} resizeMode="stretch" style={{ width: w, height: h }} />
        <SvgWidget svg={svgTextos(c, Math.round(w), Math.round(h))} style={{ width: w, height: h }} />
        {sel.tipo === "planta" && c.boton && (
          <FlexWidget style={{ width: w, height: h, flexDirection: "column", justifyContent: "flex-end" }}>
            <FlexWidget
              clickAction="REGAR"
              clickActionData={{ id: sel.id }}
              accessibilityLabel={`Marcar ${sel.nombre} como regada`}
              style={{ width: w, height: (LIENZO.alto - c.boton[1] + 6) * y }}
            />
          </FlexWidget>
        )}
      </OverlapWidget>
    </FlexWidget>
  );
}
