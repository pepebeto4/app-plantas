#!/bin/bash
# Recorre plan2.txt (nombre, hora, planta, días, salto): fuerza cada diseño fijo de 2 días y 1 día. Al final comprueba dónde responde "Regada".
S=salida; mkdir -p $S; P=com.plantasbormujos.riego; DB=/data/data/$P/databases/RKStorage
adb root; sleep 5; adb wait-for-device
adb install -r app.apk; adb install -r anfitrion.apk
adb shell appwidget grantbind --package prueba.anfitrion --user 0
adb shell settings put system screen_off_timeout 1800000
adb shell settings put global auto_time 0; adb shell cmd alarm set-timezone GMT
adb shell pm grant $P android.permission.POST_NOTIFICATIONS
adb logcat -c
adb shell am start -W -n prueba.anfitrion/.Anfitrion; sleep 45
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
  sleep 15; adb exec-out screencap -p > $S/$1.png
}
while read -r n h q d s <&3; do estado $n $h $q $d $s; done 3< herramientas/anfitrion/plan2.txt
dato() { adb shell "sqlite3 $DB \"select value from catalystLocalStorage where key='plantas.v1'\"" | python3 -c "import json,sys;print([p.get('ultimoRiego') for p in json.load(sys.stdin) if p['id']=='poto-balda'][0])"; }
arriba() { adb shell dumpsys activity activities | grep -m1 -E "topResumedActivity|ResumedActivity" | grep -oE "[a-z.]+/[A-Za-z.]+"; }
adb shell uiautomator dump /sdcard/u.xml >/dev/null; adb pull /sdcard/u.xml $S/pantalla.xml >/dev/null
python3 - <<'PY' > /tmp/xy
import re
s=open('salida/pantalla.xml').read();m=re.search(r'content-desc="Marcar[^"]*"[^>]*bounds="\[(\d+),(\d+)\]\[(\d+),(\d+)\]"',s)
x,y,X,Y=map(int,m.groups());print((x+X)//2,(y+Y)//2,x-60,(y+Y)//2)
PY
read BX BY LX LY < /tmp/xy
echo "botón $BX $BY, al lado $LX $LY. Antes: $(dato)" | tee $S/toque.txt
adb shell input tap $LX $LY; sleep 8; echo "al lado: $(dato) $(arriba)" | tee -a $S/toque.txt
adb shell am start -W -n prueba.anfitrion/.Anfitrion >/dev/null; sleep 3
adb shell input tap $BX $BY; sleep 18; echo "botón: $(dato) $(arriba)" | tee -a $S/toque.txt
adb exec-out screencap -p > $S/regada.png
adb logcat -d | grep -E "ReactNativeJS|AndroidRuntime.*Exception|FATAL|RemoteViews" | tail -100 > $S/registro.txt
exit 0
