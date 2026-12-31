#!/bin/bash
# Recorre las pantallas de la app con datos de ejemplo y deja una captura de cada una en salida/.
S=salida; mkdir -p $S; P=com.plantasbormujos.riego; DB=/data/data/$P/databases/RKStorage
adb root; sleep 5; adb wait-for-device; adb install -r app.apk; adb install -r anfitrion.apk
adb shell settings put system screen_off_timeout 1800000
adb shell settings put global auto_time 0; adb shell cmd alarm set-timezone Europe/Madrid
adb shell pm grant $P android.permission.POST_NOTIFICATIONS
adb shell cmd overlay enable-exclusive --category com.android.internal.systemui.navbar.gestural
T=$(TZ=Europe/Madrid date -d "2026-12-31 12:00" +%s); adb shell date -u @$T >/dev/null
abrir() { adb shell am start -W -n $P/.MainActivity >/dev/null; sleep ${1:-20}; }
foto() { adb exec-out screencap -p > $S/$1.png; }
toca() { # texto o descripción (principio)
  for n in 1 2 3; do rm -f /tmp/u.xml; adb shell "rm -f /sdcard/u.xml; uiautomator dump /sdcard/u.xml" >/dev/null 2>&1; adb pull /sdcard/u.xml /tmp/u.xml >/dev/null 2>&1; [ -s /tmp/u.xml ] && break; sleep 4; done; [ -s /tmp/u.xml ] || echo "<x/>" > /tmp/u.xml
  XY=$(python3 - "$1" <<'PY'
import re,sys
r=''
for m in re.finditer(r'<node [^>]*>',open('/tmp/u.xml').read()):
    a=dict(re.findall(r'([\w-]+)="([^"]*)"',m[0]))
    if a.get('text')==sys.argv[1] or a.get('content-desc','').startswith(sys.argv[1]):
        x,y,X,Y=map(int,re.findall(r'\d+',a['bounds']));r=f'{(x+X)//2} {(y+Y)//2}' # la última: la pantalla de encima
print(r)
PY
); echo "$1 → $XY" | tee -a $S/toques.txt; [ -n "$XY" ] && adb shell input tap $XY; sleep ${2:-4}; }
dato() { adb shell "sqlite3 $DB \"select value from catalystLocalStorage where key='$1'\""; }
adb logcat -c
abrir 30; foto 00_sin_datos
adb shell am force-stop $P; sleep 2
python3 herramientas/anfitrion/todas.py $T > /tmp/e.sql; adb push /tmp/e.sql /data/local/tmp/e.sql >/dev/null
adb shell "sqlite3 $DB < /data/local/tmp/e.sql; chown \$(stat -c %u:%g /data/data/$P) $DB*"
abrir 25; foto 01_cuarto
toca "Cambiar el color" 4; 
toca "Monstera," 15; foto 04_tocar
adb shell input keyevent 4; sleep 6
toca Riegos; foto 10_riegos; toca "Lengua," ; foto 11_ficha; toca "Por qué 21"; foto 12_porque; adb shell input keyevent 4; sleep 2
toca "Un día más"; toca "La regué otro día"; foto 13_otro_dia; toca 28; foto 14_apuntada
toca Luz; foto 15_luz; adb shell input keyevent 4; sleep 2; adb shell input keyevent 4; sleep 3; foto 16_atras
toca Calendario; foto 17_calendario; adb shell input swipe 900 700 200 700 200; sleep 3; foto 18_febrero; adb shell input swipe 200 700 900 700 200; sleep 2
toca "Me voy de viaje"; foto 19_viaje; toca Cambiar; toca 8; toca 18; foto 20_fechas; toca Listo; foto 21_viaje; toca "Enviar instrucciones" 6; foto 22_enviar
adb shell input keyevent 4; sleep 2; adb shell input keyevent 4; sleep 2; adb shell input keyevent 4; sleep 5; foto 23_atras; adb shell input keyevent 4; sleep 3; foto 24_fuera
abrir 6; adb shell dumpsys gfxinfo $P reset >/dev/null; for i in 1 2 3; do adb shell input swipe 300 1100 800 1100 700; done; foto 25_girada
adb shell dumpsys gfxinfo $P | grep -E "Total frames|Janky|percentile" > $S/fps.txt
adb shell am force-stop $P; sleep 1; abrir 25; foto 26_reabierta; dato ajustes.v1 > $S/ajustes.json
adb shell am start -a android.intent.action.VIEW -d "plantas://regar" $P >/dev/null; sleep 6; foto 27_atajo
adb logcat -d | grep -E "ReactNativeJS|AndroidRuntime|FATAL|chromium" | tail -200 > $S/registro.txt
exit 0
