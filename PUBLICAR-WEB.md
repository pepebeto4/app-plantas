# Versión web (gratis, sin Apple Developer, sin firmas)

La web está en la carpeta `docs/`. Se publica con GitHub Pages y se instala en el iPhone como app desde Safari. No caduca a los 7 días.

## Publicar (una vez)

1. Descomprime el zip sobre la carpeta de tu repositorio (sustituye archivos).
2. GitHub Desktop: Commit y Push origin.
3. github.com > tu repositorio > Settings > Pages.
4. Source: "Deploy from a branch". Branch: `main`. Carpeta: `/docs`. Save.
5. Espera 1–2 minutos. La URL aparece arriba en esa página: `https://TU_USUARIO.github.io/NOMBRE_DEL_REPOSITORIO/`

## Instalar en el iPhone

1. Abre la URL en Safari (no en Chrome).
2. Compartir > Añadir a pantalla de inicio > Añadir.
3. Abre "Plantas" desde el icono.

Los datos viven en esa app instalada. Lo que registres en la pestaña de Safari no se comparte con ella.

## Avisos

Una web instalada no puede lanzar notificaciones sin un servidor. Alternativa incluida: pestaña "Avisos" > publica un calendario en un Gist de GitHub > te suscribes desde el Calendario del iPhone. Cada día de riego sale una alarma a las 10:00. Instrucciones dentro de la pestaña.

Límites: iOS refresca los calendarios suscritos cada pocas horas, no al instante. Los avisos se actualizan al abrir la app.

## Qué no hace la versión web

- No hay widget de pantalla de inicio.
- No hay notificaciones push reales.
- El primer arranque necesita conexión (carga three.js desde cdnjs); después funciona sin red con la última copia.

## Actualizar la web

Sustituye los archivos en el repositorio y haz Push. Para que el iPhone coja la versión nueva, cierra y vuelve a abrir la app (puede hacer falta abrirla dos veces).

## Recompilar el núcleo (solo si cambias `src/core`)

`node scripts/construir-web.js` regenera `docs/lib`. Requiere TypeScript.
