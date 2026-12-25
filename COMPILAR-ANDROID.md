# App de Android (APK)

Compilación gratuita en GitHub Actions. El resultado es `Plantas.apk`, que se instala directamente en el Pixel. Sin cuenta de desarrollador, sin caducidad, sin límite de apps.

## Compilar

1. Copia el contenido de este zip dentro de la carpeta del repositorio (sobrescribe).
2. GitHub Desktop: Commit to main, Push origin.
3. GitHub > pestaña Actions > "Compilar Android" > Run workflow > Run workflow.
4. Espera 10–15 min hasta ver la marca verde.
5. Entra en la ejecución > sección Artifacts > descarga `Plantas-apk` (es un zip con `Plantas.apk` dentro).

Si falla: abre la ejecución, descarga el artefacto `registro-compilacion` o copia las últimas líneas del paso "Compilar" y pásaselas a Claude.

## Instalar en el Pixel

1. Pasa `Plantas.apk` al móvil (cable, Drive o descargándolo en el propio móvil y extrayéndolo con la app Archivos).
2. Ábrelo. Android pide permitir "Instalar apps desconocidas" para la app desde la que lo abres: actívalo.
3. Si Play Protect avisa, pulsa "Instalar de todos modos".
4. Abre Plantas y acepta el permiso de notificaciones.

## Widget

Pulsación larga en el escritorio > Widgets > Plantas > "Riego de plantas". Tamaño mínimo 2×2, redimensionable.

- Si alguna planta toca hoy o va atrasada: muestra la más urgente, "+N más" si hay otras, y el botón "Regada" (registra el riego de hoy sin abrir la app).
- Si a la más cercana le falta 1 o 2 días: muestra esa planta con los días y la fecha.
- Si a todas les faltan 3 días o más: muestra una frase del día ("Tus plantas están saciadas", etc.). Hay 60 en `src/widget/frases.ts`, una por día y sin repetir hasta agotarlas. Se pueden editar o añadir.
- Si no hay fechas registradas: lo indica.
- Se refresca al abrir la app, al pulsar "Regada" y cada ~30 min (el sistema puede espaciarlo).
- Pulsar el widget abre la app.
- También se puede colocar en la pantalla de bloqueo en versiones de Android que lo permiten.

## Actualizar la app

Mismo proceso: Push, Run workflow, descargar e instalar el APK nuevo encima. Los datos se conservan.

## Datos

Los riegos registrados se guardan en el móvil, separados de la versión web: hay que volver a anotar la fecha del último riego de cada planta.

## Espatifilo

Intervalo fijo de 6 días (`intervaloFijo` en `src/core/species.ts`). No depende de la época, el clima ni la luz. Para volver al cálculo automático, borra esa línea.
