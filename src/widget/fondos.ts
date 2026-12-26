// Fondos del widget "Hoja" (degradado + hoja, 720×720, sin texto). Generado desde el diseño aprobado.
// Para cada planta y estado hay dos paletas; se elige una al día.

export interface Fondo {
  archivo: number; // require() del PNG
  texto: string;
  botonFondo?: string;
  botonTexto?: string;
}

export const FONDOS: Record<string, { sed: Fondo[]; calma: Fondo[] }> = {
  "espatifilo": {
    sed: [
      { archivo: require("../../assets/widget/hoja/espatifilo_sed_albero.png"), texto: "#fff5dc", botonFondo: "#ffd84d", botonTexto: "#2a1200" },
      { archivo: require("../../assets/widget/hoja/espatifilo_sed_vino.png"), texto: "#fff1f6", botonFondo: "#e8ee6a", botonTexto: "#2a0b14" },
    ],
    calma: [
      { archivo: require("../../assets/widget/hoja/espatifilo_calma_selva.png"), texto: "#f0ffe9" },
      { archivo: require("../../assets/widget/hoja/espatifilo_calma_agua.png"), texto: "#052331" },
    ],
  },
  "monstera": {
    sed: [
      { archivo: require("../../assets/widget/hoja/monstera_sed_tostado.png"), texto: "#fff0d6", botonFondo: "#f6b73c", botonTexto: "#261000" },
      { archivo: require("../../assets/widget/hoja/monstera_sed_melocoton.png"), texto: "#35100a", botonFondo: "#35100a", botonTexto: "#fff0e6" },
    ],
    calma: [
      { archivo: require("../../assets/widget/hoja/monstera_calma_noche.png"), texto: "#eefaff" },
      { archivo: require("../../assets/widget/hoja/monstera_calma_menta.png"), texto: "#06291a" },
    ],
  },
  "poto": {
    sed: [
      { archivo: require("../../assets/widget/hoja/poto_sed_coral.png"), texto: "#fff6ea", botonFondo: "#fff6ea", botonTexto: "#5a0d20" },
      { archivo: require("../../assets/widget/hoja/poto_sed_arena.png"), texto: "#2c1700", botonFondo: "#2c1700", botonTexto: "#fff3d6" },
    ],
    calma: [
      { archivo: require("../../assets/widget/hoja/poto_calma_ciruela.png"), texto: "#f8efff" },
      { archivo: require("../../assets/widget/hoja/poto_calma_selva.png"), texto: "#f0ffe9" },
    ],
  },
  "poto-balda": {
    sed: [
      { archivo: require("../../assets/widget/hoja/poto_pequeno_sed_vino.png"), texto: "#fff1f6", botonFondo: "#e8ee6a", botonTexto: "#2a0b14" },
      { archivo: require("../../assets/widget/hoja/poto_pequeno_sed_melocoton.png"), texto: "#35100a", botonFondo: "#35100a", botonTexto: "#fff0e6" },
    ],
    calma: [
      { archivo: require("../../assets/widget/hoja/poto_pequeno_calma_petroleo.png"), texto: "#f4ffe6" },
      { archivo: require("../../assets/widget/hoja/poto_pequeno_calma_menta.png"), texto: "#06291a" },
    ],
  },
  "lengua": {
    sed: [
      { archivo: require("../../assets/widget/hoja/lengua_de_suegra_sed_arena.png"), texto: "#2c1700", botonFondo: "#2c1700", botonTexto: "#fff3d6" },
      { archivo: require("../../assets/widget/hoja/lengua_de_suegra_sed_albero.png"), texto: "#fff5dc", botonFondo: "#ffd84d", botonTexto: "#2a1200" },
    ],
    calma: [
      { archivo: require("../../assets/widget/hoja/lengua_de_suegra_calma_noche.png"), texto: "#eefaff" },
      { archivo: require("../../assets/widget/hoja/lengua_de_suegra_calma_ciruela.png"), texto: "#f8efff" },
    ],
  },
  "areca": {
    sed: [
      { archivo: require("../../assets/widget/hoja/areca_sed_coral.png"), texto: "#fff6ea", botonFondo: "#fff6ea", botonTexto: "#5a0d20" },
      { archivo: require("../../assets/widget/hoja/areca_sed_tostado.png"), texto: "#fff0d6", botonFondo: "#f6b73c", botonTexto: "#261000" },
    ],
    calma: [
      { archivo: require("../../assets/widget/hoja/areca_calma_agua.png"), texto: "#052331" },
      { archivo: require("../../assets/widget/hoja/areca_calma_petroleo.png"), texto: "#f4ffe6" },
    ],
  },
};
