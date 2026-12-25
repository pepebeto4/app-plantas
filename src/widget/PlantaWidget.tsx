import { FlexWidget, TextWidget } from "react-native-android-widget";
import type { Seleccion } from "./seleccion";

const CLARO = { fondo: "#F3F0E8", texto: "#1F2A1F", tenue: "#5E695F", acento: "#2F7D4F", alerta: "#C0452B", sobreAcento: "#FFFFFF" } as const;
const OSCURO = { fondo: "#1B211C", texto: "#ECEFE8", tenue: "#9AA59B", acento: "#6FCB91", alerta: "#FF8A6B", sobreAcento: "#10200F" } as const;
type Paleta = { [K in keyof typeof CLARO]: string };

function Contenido({ sel, c }: { sel: Seleccion; c: Paleta }) {
  const ahora = sel.tipo === "ahora";
  const etiqueta = ahora ? "REGAR AHORA" : sel.tipo === "proxima" ? "PRÓXIMO RIEGO" : "TUS PLANTAS";
  const titulo = sel.tipo === "contento" ? sel.frase : sel.nombre;
  const tamano = sel.tipo === "contento" ? (sel.frase.length > 40 ? 17 : 19) : 22;
  return (
    <FlexWidget
      clickAction="OPEN_APP"
      style={{
        width: "match_parent",
        height: "match_parent",
        flexDirection: "column",
        justifyContent: "space-between",
        padding: 14,
        borderRadius: 24,
        backgroundColor: c.fondo as `#${string}`,
      }}
    >
      <FlexWidget style={{ width: "match_parent", flexDirection: "column" }}>
        <TextWidget
          text={etiqueta}
          style={{ fontSize: 11, fontWeight: "bold", letterSpacing: 1, color: (ahora ? c.alerta : c.acento) as `#${string}` }}
        />
        <TextWidget
          text={titulo}
          maxLines={sel.tipo === "contento" ? 5 : 2}
          truncate="END"
          style={{ fontSize: tamano, fontWeight: "bold", color: c.texto as `#${string}` }}
        />
        {sel.tipo !== "contento" && (
          <TextWidget
            text={sel.detalle}
            maxLines={2}
            truncate="END"
            style={{ fontSize: 13, color: c.tenue as `#${string}` }}
          />
        )}
        {sel.tipo === "ahora" && sel.masPendientes > 0 && (
          <TextWidget
            text={`+${sel.masPendientes} más`}
            style={{ fontSize: 12, fontWeight: "bold", color: c.alerta as `#${string}` }}
          />
        )}
      </FlexWidget>
      {sel.tipo === "ahora" && (
        <FlexWidget
          clickAction="REGAR"
          clickActionData={{ id: sel.id }}
          style={{
            width: "match_parent",
            alignItems: "center",
            justifyContent: "center",
            paddingVertical: 8,
            borderRadius: 16,
            backgroundColor: c.acento as `#${string}`,
          }}
        >
          <TextWidget
            text="Regada"
            clickAction="REGAR"
            clickActionData={{ id: sel.id }}
            style={{ fontSize: 14, fontWeight: "bold", color: c.sobreAcento as `#${string}` }}
          />
        </FlexWidget>
      )}
    </FlexWidget>
  );
}

// Devuelve las dos variantes: el sistema elige según el tema del móvil.
export function crearWidget(sel: Seleccion) {
  return { light: <Contenido sel={sel} c={CLARO} />, dark: <Contenido sel={sel} c={OSCURO} /> };
}
