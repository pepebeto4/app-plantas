// Fechas de calendario en hora local, como texto yyyy-mm-dd.
export function isoLocal(d = new Date()) {
    const y = d.getFullYear();
    const m = String(d.getMonth() + 1).padStart(2, "0");
    const dd = String(d.getDate()).padStart(2, "0");
    return `${y}-${m}-${dd}`;
}
export function haceDias(n) {
    const d = new Date();
    d.setDate(d.getDate() - n);
    return isoLocal(d);
}
// El núcleo trabaja con fechas UTC a mediodía para evitar saltos de huso.
export function aFechaNucleo(iso) {
    return new Date(iso + "T12:00:00Z");
}
const DIAS = ["domingo", "lunes", "martes", "miércoles", "jueves", "viernes", "sábado"];
const MESES = ["ene", "feb", "mar", "abr", "may", "jun", "jul", "ago", "sep", "oct", "nov", "dic"];
export function fechaLegible(iso) {
    const d = aFechaNucleo(iso);
    return `${DIAS[d.getUTCDay()]} ${d.getUTCDate()} ${MESES[d.getUTCMonth()]}`;
}
export function textoDias(n) {
    if (n === 0)
        return "hoy";
    if (n === 1)
        return "mañana";
    if (n === -1)
        return "ayer";
    return n > 0 ? `en ${n} días` : `hace ${-n} días`;
}
