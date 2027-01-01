# Plantas

App de riego con clima de Bormujos (Open-Meteo) y luz calculada por planta.

## App de Android

Ver `COMPILAR-ANDROID.md`: APK compilado gratis con GitHub Actions (`.github/workflows/compilar-android.yml`), con widget de pantalla de inicio.

## Notificaciones push

Ver `NOTIFICACIONES.md`.

## Estructura

- `src/core/`: cálculo puro (sol, luz, riego, clima). No depende de la interfaz.
- `src/core/datos-iniciales.ts`: cuarto, ventana y posición de las plantas. Medidas estimadas: sustituir por las reales.
- `src/data/`: almacenamiento en el móvil, clima con caché y avisos.
- `src/ui/`: pantallas (Cuarto con la escena 3D, Regar, Riegos, Ficha, Calendario, Viaje) y `estilo.tsx` con las piezas y colores comunes.
- `src/resumen.ts`: titulares, previsión de riegos y plan de viaje.
- `escena-web/escena.js`: escena 3D del cuarto y las plantas.
- `herramientas/anfitrion/`: pruebas en emulador (`app.sh` recorre la app, `probar.sh` los diseños con movimiento, `fijos.sh` los de 2 días y 1 día, `nuevo.sh` la versión 0.10).
- `src/widget/`: widget de Android (qué planta mostrar, diseño y acciones).
- `escena-web/escena.js`: la maqueta 3D. Se incrusta en la app con three.js al generar la escena (`node scripts/generar-escena.js`).

## Avisos

Cada vez que se abre la app se reprograman los avisos a las 10:00 del día que toca.
Las plantas que se pasan de fecha se avisan al día siguiente a las 10:00.

- Riego: la notificación lleva el botón "Regada" (o "Todas regadas" si avisa de varias). Se anota sin abrir la app.
- Abonado: cada 21 días por defecto (14, 21 o 28 en la ficha), de marzo a septiembre. Parado en otoño e invierno. Botón "Abonada" en la notificación.
- Clima: aviso a las 9:00 si la previsión de hoy y los dos días siguientes trae 38° o más de máxima, o 4° o menos de mínima. También sale como cuadro en la pestaña Riegos.

## Widget

Riego de plantas (2×2). Regla de `src/widget/seleccion.ts`:

- Si a alguna planta le quedan 2 días o menos (o va con retraso), sale la más urgente, con botón "Regada".
- Si a todas les quedan más de 2 días, sale una al azar, con los días que le quedan. Cambia cada 30 minutos y no repite hasta que han salido todas.

`src/widget/catalogo.json` reparte 1187 combinaciones de planta, estado, diseño y color. El dibujo es una imagen (`assets/widget/arte`) y los textos se pintan encima como trazados de Gabarito (`src/widget/composicion.ts`), así que el tamaño de letra del móvil no los corta.

Los dibujos se generan con `herramientas/widget/exporta.py --img` (los 27 primeros diseños), `exporta1.py` (los 10 de 2 días y 1 día) y `exporta2.py` (las escenas: `g6.py` a `g10.py`). Las escenas que admiten cualquier planta están hechas para las seis; las demás, solo para la suya.

### Toques

Un toque abre la app (tras 0,5 s, por si llega otro). Dos toques seguidos pasan al siguiente diseño válido para esa planta y esos días: primero recorre todos los diseños y luego repite con otro color y otra frase. "Regada" responde a un solo toque, solo sobre el botón cuando está a un lado.

### Movimiento

16 de los 37 primeros diseños se mueven, y también la mayoría de las escenas (Android 12 o posterior). La imagen va de fondo y encima se pone una capa, de dos tipos:

- Dibujos vectoriales animados dentro de `ProgressBar`: Esqueje, Esqueje seco, Gota y Última gota (agua), Contraluz y Lámparas (luz), Jardín (luciérnagas), Planeta (destellos), Reverdecer y Lápida (hoja que cae).
- Capas de imagen que se mecen con `layoutAnimation`: Brota, Encima, Plantado, Columpio, Rendida y Sombra. Las capas (`nativo/agua/drawable-nodpi`) las separa `exporta.py`; los fondos sin ellas están en `assets/widget/agua`.

Las escenas llevan un dibujo animado cada una (`mov_*.xml`: párpados, llamas, burbujas, lluvia, láseres…), generado por `herramientas/widget/mov.py`.

`herramientas/widget/agua.py` genera los movimientos y `plugins/agua.js` los añade a `react-native-android-widget` 0.26.1 antes de compilar; si se cambia de versión, el plugin avisa con un error.

El día del estreno (`agua.estreno.v2`), hasta medianoche, solo salen diseños con movimiento.

`.github/workflows/probar-widget.yml` monta el widget en un emulador y guarda capturas en la rama `capturas-widget`.

## Descarga directa

Cada compilación publica el APK en Releases: `https://github.com/pepebeto4/app-plantas/releases/latest/download/Plantas.apk`. Se compila sola al subir cambios de la app a `main`.

## Atajo del icono

Pulsación larga en el icono: "Regar la que toca" riega la planta más urgente y deja deshacer.

## Tierra aún húmeda

Cuando toca regar y la tierra sigue mojada, "Aún está húmeda" (pantalla de regar, ficha y notificación) aplaza el riego 2 días. Si se repite en el mismo ciclo o en el siguiente, esa planta pasa a regarse un día más tarde (`src/core/humedad.ts`). Fijar el intervalo a mano borra lo aprendido.

## Otros cuidados

En la ficha: girar la maceta (14 días), limpiar las hojas (30) y trasplantar (2 años, de marzo a junio); la lengua de suegra lleva ritmos más largos (`src/core/cuidados.ts`). Avisan a las 10:00 desde que se apuntan la primera vez.

## Copia de seguridad

En Riegos. Guarda un `.json` con riegos, abonos, cuidados y ajustes, y lo recupera (`src/data/copia.ts`).

## Cuarto vivo

Las plantas se mustian en la escena desde el día que les toca y se levantan al regarlas. Si Open-Meteo dice que llueve en Bormujos, llueve tras la ventana.

## Intervalo fijo por planta

En la ficha de cada planta, sección "Intervalo de riego": − y + fijan los días a mano; "Volver al cálculo automático" lo quita.
