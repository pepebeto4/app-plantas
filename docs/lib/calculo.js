// Une el núcleo con los datos: estado de luz y riego de cada planta para hoy.
import { CUARTO, UBICACION } from "./core/datos-iniciales.js";
import { luzDiariaEnPunto, nivelLuz, valoracionParaEspecie } from "./core/light.js";
import { SPECIES } from "./core/species.js";
import { estadoRiego } from "./core/watering.js";
import { aFechaNucleo, isoLocal } from "./fechas.js";
const ORDEN = {
    atrasada: 0,
    hoy: 1,
    sin_datos: 2,
    pronto: 3,
    ok: 4,
};
export function calcularEstados(plantas, clima) {
    const hoy = isoLocal();
    const diaHoy = clima.find((d) => d.fecha === hoy);
    const recientes = clima.filter((d) => d.fecha <= hoy).slice(-4);
    const nubosidad = diaHoy?.nubosidad ?? 30;
    const estados = plantas.map((p) => {
        const especie = SPECIES[p.especie];
        const luz = luzDiariaEnPunto(CUARTO, UBICACION, hoy, p, nubosidad);
        const valoracionLuz = valoracionParaEspecie(luz.dli, especie);
        const riego = estadoRiego(p, especie, aFechaNucleo(hoy), recientes, valoracionLuz.ratio);
        return { planta: p, especie, luz, nivel: nivelLuz(luz.dli), valoracionLuz, riego };
    });
    return estados.sort((a, b) => ORDEN[a.riego.estado] - ORDEN[b.riego.estado] ||
        (a.riego.diasRestantes ?? 0) - (b.riego.diasRestantes ?? 0));
}
