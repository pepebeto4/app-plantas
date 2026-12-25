# Plantas

App de riego con clima de Bormujos (Open-Meteo) y luz calculada por planta.

## App de Android

Ver `COMPILAR-ANDROID.md`: APK compilado gratis con GitHub Actions (`.github/workflows/compilar-android.yml`), con widget de pantalla de inicio.

## Versión web

Ver `PUBLICAR-WEB.md`. Está en `docs/` y se publica con GitHub Pages.

## Notificaciones push

Ver `NOTIFICACIONES.md`.

## Estructura

- `src/core/`: cálculo puro (sol, luz, riego, clima). No depende de la interfaz.
- `src/core/datos-iniciales.ts`: cuarto, ventana y posición de las plantas. Medidas estimadas: sustituir por las reales.
- `src/data/`: almacenamiento en el móvil, clima con caché y avisos.
- `src/ui/`: pantallas (Cuarto con la maqueta 3D, Riegos, ficha de planta).
- `src/widget/`: widget de Android (qué planta mostrar, diseño y acciones).
- `escena-web/escena.js`: la maqueta 3D. Se incrusta en la app con three.js al generar la escena (`node scripts/generar-escena.js`).
- `src/escena/plantas3d.ts`: forma, color y altura de cada planta en la maqueta.

## Avisos

Cada vez que se abre la app se reprograman los avisos de riego a las 10:00 del día que toca.
Las plantas que se pasan de fecha se avisan al día siguiente a las 10:00.
