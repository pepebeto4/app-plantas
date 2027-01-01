import { Platform } from "react-native";
import { FlexWidget, ImageWidget, OverlapWidget, SvgWidget } from "react-native-android-widget";
import { turnoActual } from "./azar";
import { componer, LIENZO, svgTextos } from "./composicion";
import { IMAGENES, IMAGENES_AGUA } from "./imagenes";
import type { Seleccion } from "./seleccion";

const RADIO = 28;
const PROPORCION = LIENZO.ancho / LIENZO.alto;

// El dibujo llena el widget si su forma se parece al lienzo; si se ha redimensionado mucho, se centra entero.
export function medidas(ancho: number, alto: number): { w: number; h: number } {
  const p = ancho / alto;
  if (Math.abs(p / PROPORCION - 1) <= 0.12) return { w: ancho, h: alto };
  return p > PROPORCION ? { w: alto * PROPORCION, h: alto } : { w: ancho, h: ancho / PROPORCION };
}

export function crearWidget(sel: Seleccion, info: { width: number; height: number }, turno: number = turnoActual(), soloAgua = false) {
  const c = componer(sel, turno, soloAgua);
  const { w, h } = medidas(info.width || 180, info.height || 194);
  const y = h / LIENZO.alto;
  const x = w / LIENZO.ancho;
  // Botón a lo ancho: vale toda la franja de abajo. Botón a un lado: solo su esquina, para no apuntar riegos sin querer.
  const izq = c.boton && c.boton[0] > 40 ? c.boton[0] - 12 : 0;
  // El agua se mueve desde Android 12 y si el dibujo llena el widget; si no, va la versión quieta.
  const agua = Number(Platform.Version) >= 31 && w === info.width && h === info.height ? c.agua : undefined;
  return (
    <FlexWidget
      clickAction="OPEN_APP"
      clickActionData={agua ? { agua: agua[3] ?? c.diseno, aguaColores: agua[1].join(","), aguaCapas: (agua[2] ?? []).join(",") } : undefined}
      accessibilityLabel={c.descripcion}
      style={{ width: "match_parent", height: "match_parent", alignItems: "center", justifyContent: "center" }}
    >
      <OverlapWidget style={{ width: w, height: h, borderRadius: RADIO, overflow: "hidden" }}>
        <ImageWidget image={agua && agua[0] >= 0 ? IMAGENES_AGUA[agua[0]] : IMAGENES[c.imagen]} imageWidth={w} imageHeight={h} radius={RADIO} resizeMode="stretch" style={{ width: w, height: h }} />
        <SvgWidget svg={svgTextos(c, Math.round(w), Math.round(h))} style={{ width: w, height: h }} />
        {sel.tipo === "planta" && c.boton && (
          <FlexWidget style={{ width: w, height: h, flexDirection: "column", justifyContent: "flex-end", alignItems: "flex-end" }}>
            <FlexWidget
              clickAction="REGAR"
              clickActionData={{ id: sel.id }}
              accessibilityLabel={`Marcar ${sel.nombre} como regada`}
              style={{ width: w - izq * x, height: (LIENZO.alto - c.boton[1] + 6) * y }}
            />
          </FlexWidget>
        )}
      </OverlapWidget>
    </FlexWidget>
  );
}
