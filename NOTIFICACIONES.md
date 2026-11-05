# Notificaciones push reales (gratis)

Cómo funciona: la app instalada se suscribe a Web Push. Guarda su suscripción y tus próximos riegos en un Gist de GitHub. Un workflow de GitHub Actions (`avisar.yml`) se ejecuta cada día, lee el Gist y envía la notificación al iPhone a partir de las 10:00 (hora de Madrid). Funciona con la app cerrada. Sin servidor propio.

Requisitos: iPhone con iOS 16.4 o superior, web publicada con GitHub Pages (ver `PUBLICAR-WEB.md`) y app instalada en la pantalla de inicio.

## 1. Claves VAPID (una vez, en tu PC)

1. Abre el Símbolo del sistema (Windows) en cualquier carpeta.
2. Ejecuta: `npx web-push generate-vapid-keys`
3. Salen dos líneas: Public Key y Private Key. Cópialas en un bloc de notas. La privada no se comparte con nadie.

## 2. Gist

1. gist.github.com > nombre de archivo `datos.json`, contenido `{}` > "Create secret gist".
2. Copia el ID del Gist (final de su URL).

## 3. Token

github.com > Settings > Developer settings > Personal access tokens > Tokens (classic) > Generate new token (classic). Permiso solo `gist`. Sin caducidad. Copia el token.

## 4. Secretos del repositorio

Repositorio > Settings > Secrets and variables > Actions > New repository secret. Crea cuatro:

| Nombre | Valor |
|---|---|
| `GIST_ID` | ID del Gist |
| `GIST_TOKEN` | el token |
| `VAPID_PUBLIC_KEY` | Public Key |
| `VAPID_PRIVATE_KEY` | Private Key |

## 5. Subir los archivos

Descomprime el zip sobre la carpeta del repositorio, Commit y Push origin. Espera 1–2 minutos a que se republique la web.

## 6. Activar en el iPhone

1. Si la app ya estaba instalada, ciérrala del todo y ábrela dos veces para que cargue la versión nueva.
2. Pestaña "Avisos": pega ID del Gist, token y la Public Key. "Guardar y publicar". Debe salir "Publicado HH:MM".
3. Pulsa "Activar notificaciones" y acepta el permiso. La suscripción pasa a "Activa".

## 7. Probar

1. Repositorio > pestaña Actions > "Avisar riegos" > Run workflow > marca "Enviar ahora" > Run.
2. Si hay alguna planta con riego hoy o atrasado, llega la notificación. Si no, el registro dice "Nada que regar hoy". Para probar, registra el último riego de una planta con fecha antigua en su ficha.
3. Si falla, el registro del paso "Enviar aviso" indica la causa. Pega ese texto.

## Comportamiento

- Aviso diario a partir de las 10:00 Madrid, mientras haya plantas con riego hoy o atrasado. Para de avisar al marcarlas como regadas (la app actualiza el Gist).
- GitHub ejecuta los cron con retraso variable, de minutos a más de una hora en horas punta.
- El Gist solo se actualiza al abrir la app o registrar un riego. Si el clima cambia sin abrir la app, el aviso usa la última fecha calculada.
- GitHub desactiva los workflows programados de un repositorio sin actividad durante 60 días. Un commit lo reactiva (Actions > habilitar).
- El Gist secreto no aparece en listados, pero quien tenga su URL puede verlo. Contiene el endpoint de tu iPhone, que no permite enviar sin la clave privada.
- El calendario `.ics` sigue disponible como alternativa en la pestaña "Avisos".
