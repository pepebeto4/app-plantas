#!/bin/bash
# Versión 0.10: tierra húmeda, cuidados, copia de seguridad, cuarto con sed y lluvia, y los diseños de plan3.txt (dos fotos por diseño, para ver el movimiento).
S=salida; mkdir -p $S; P=com.plantasbormujos.riego; DB=/data/data/$P/databases/RKStorage
adb root; sleep 5; adb wait-for-device; adb install -r app.apk; adb install -r anfitrion.apk
adb shell appwidget grantbind --package prueba.anfitrion --user 0
adb shell settings put system screen_off_timeout 1800000
adb shell settings put global auto_time 0; adb shell cmd alarm set-timezone GMT
adb shell pm grant $P android.permission.POST_NOTIFICATIONS
adb shell cmd overlay enable-exclusive --category com.android.internal.systemui.navbar.gestural
T=1798801200; adb shell date -u @$T >/dev/null
abrir() { adb shell am start -W -n $P/.MainActivity >/dev/null; sleep ${1:-20}; }
foto() { adb exec-out screencap -p > $S/$1.png; }
toca() { # texto o descripción (principio)
  for n in 1 2 3; do rm -f /tmp/u.xml; adb shell "rm -f /sdcard/u.xml; uiautomator dump /sdcard/u.xml" >/dev/null 2>&1; adb pull /sdcard/u.xml /tmp/u.xml >/dev/null 2>&1; [ -s /tmp/u.xml ] && break; sleep 4; done; [ -s /tmp/u.xml ] || echo "<x/>" > /tmp/u.xml
  XY=$(python3 - "$1" <<'PY'
import re,sys
r=''
for m in re.finditer(r'<node [^>]*>',open('/tmp/u.xml').read()):
    a=dict(re.findall(r'([\w-]+)="([^"]*)"',m[0]))
    if a.get('text','').lower()==sys.argv[1].lower() or a.get('content-desc','').startswith(sys.argv[1]):
        x,y,X,Y=map(int,re.findall(r'\d+',a['bounds']));r=f'{(x+X)//2} {(y+Y)//2}' # la última: la pantalla de encima
print(r)
PY
); echo "$1 → $XY" | tee -a $S/toques.txt; [ -n "$XY" ] && adb shell input tap $XY; sleep ${2:-4}; }
dato() { adb shell "sqlite3 $DB \"select value from catalystLocalStorage where key='$1'\""; }
adb logcat -c
abrir 30; adb shell am force-stop $P; sleep 2
python3 herramientas/anfitrion/todas.py $T > /tmp/e.sql
echo "insert or replace into catalystLocalStorage(key,value) values('clima.v1','{\"dias\":[],\"lluvia\":true,\"obtenido\":\"2027-01-01T10:59:00.000Z\"}');" >> /tmp/e.sql
sed -i 's/2026-12-26","ultimoRiego/2026-12-26","ultimoRiego/' /tmp/e.sql
adb push /tmp/e.sql /data/local/tmp/e.sql >/dev/null
adb shell "sqlite3 $DB < /data/local/tmp/e.sql; chown \$(stat -c %u:%g /data/data/$P) $DB*"
abrir 30; foto 01_lluvia
toca "Espatifilo," 12; foto 02_sed
# Con lluvia la escena no para y uiautomator no puede leer la pantalla: se sigue sin ella
adb shell am force-stop $P; sleep 2; sed -i 's/"lluvia":true/"lluvia":false/' /tmp/e.sql; adb push /tmp/e.sql /data/local/tmp/e.sql >/dev/null; adb shell "sqlite3 $DB < /data/local/tmp/e.sql; chown \$(stat -c %u:%g /data/data/$P) $DB*"
abrir 25; toca "Espatifilo," 12; toca "Regar ya" 5; foto 03_regar; adb shell input tap 555 1964; sleep 5; foto 04_humeda; # las olas no paran: se toca por posición
 dato plantas.v1 > $S/p1.json; sleep 30; toca Vale 4; foto 05_tras
toca Ficha 4; foto 06_ficha; adb shell input swipe 500 1800 500 900 400; sleep 3; foto 07_cuidados; toca Girar 4; foto 08_girar; toca "Hecho hoy" 4; foto 09_girada; dato plantas.v1 > $S/p2.json
toca Limpiar 4; adb shell input keyevent 4; sleep 3; foto 09b_atras; toca Limpiar 4; toca "Otro día" 4; foto 09c_fecha; adb shell input keyevent 4; sleep 3; foto 09d_atras; toca Limpiar 4; toca "Otro día" 4; toca 1 4; foto 09e_puesta; dato plantas.v1 > $S/p2b.json
adb shell input keyevent 4; sleep 3; adb shell input keyevent 4; sleep 3
toca Riegos 4; adb shell input swipe 500 1900 500 600 400; sleep 3; foto 10_copia; toca "Copia de seguridad" 4; foto 11_menu; toca "Guardar copia" 8; foto 12_guardar; adb shell "run-as $P ls cache 2>/dev/null; ls /data/data/$P/cache" > $S/cache.txt; adb pull /data/data/$P/cache/plantas-2027-01-01.json $S/copia.json
adb shell input keyevent 4; sleep 4
python3 - <<'PY'
import json
c=json.load(open('salida/copia.json'));[p.update(historialRiegos=['2026-12-30']) for p in c['plantas']];c['ajustes']['pared']=3;json.dump(c,open('/tmp/plantas.json','w'))
PY
adb push /tmp/plantas.json /sdcard/Download/plantas.json; adb shell am broadcast -a android.intent.action.MEDIA_SCANNER_SCAN_FILE -d file:///sdcard/Download/plantas.json >/dev/null
toca "Copia de seguridad" 4; toca "Recuperar una" 8; foto 13_elegir; toca plantas.json 6; foto 14_confirmar; toca Recuperar 5; foto 15_recuperada; dato plantas.v1 > $S/p3.json; dato ajustes.v1 > $S/a3.json; toca Vale 3; toca Cuarto 8; foto 16_cuarto
estado() { # nombre, hora, planta, días, salto
  adb shell date -u @$2 >/dev/null
  python3 herramientas/anfitrion/datos.py $3 $4 $2 > /tmp/e.sql
  echo "insert or replace into catalystLocalStorage(key,value) values('agua.estreno.v2','2026-01-01');insert or replace into catalystLocalStorage(key,value) values('widget.salto','$5');" >> /tmp/e.sql
  adb push /tmp/e.sql /data/local/tmp/e.sql >/dev/null
  adb shell 'kill $(pidof com.plantasbormujos.riego)'; sleep 1
  adb shell "sqlite3 $DB < /data/local/tmp/e.sql; chown \$(stat -c %u:%g /data/data/$P) $DB*"
  adb shell am start -W -n prueba.anfitrion/.Anfitrion >/dev/null
  ID=$(adb shell dumpsys appwidget | tr -d '\r' | grep -o 'id=[0-9]*' | head -1 | cut -d= -f2)
  adb shell am broadcast -a android.appwidget.action.APPWIDGET_UPDATE --eia appWidgetIds $ID -n $P/$P.widget.PlantaRiego >/dev/null
  sleep 12; adb exec-out screencap -p > $S/w_$1.png; sleep 0.7; adb exec-out screencap -p > $S/w_$1_b.png
}
if [ -z "$SOLO_APP" ]; then
adb shell am force-stop $P; adb shell am start -W -n prueba.anfitrion/.Anfitrion; sleep 45
while read -r n h q d s <&3; do estado $n $h $q $d $s; done 3< herramientas/anfitrion/plan3.txt
fi
adb logcat -d | grep -E "ReactNativeJS|AndroidRuntime.*Exception|FATAL|RemoteViews|VectorDrawable" | tail -100 > $S/registro.txt
exit 0
