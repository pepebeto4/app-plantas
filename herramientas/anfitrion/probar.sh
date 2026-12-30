#!/bin/bash
# Recorre plan.txt (nombre, hora, planta, días): cada línea fuerza un diseño con movimiento. Al final pulsa "Regada".
S=salida; mkdir -p $S; P=com.plantasbormujos.riego
adb root; sleep 5; adb wait-for-device
adb install -r app.apk; adb install -r anfitrion.apk
adb shell appwidget grantbind --package prueba.anfitrion --user 0
adb shell settings put system screen_off_timeout 1800000
adb shell settings put global auto_time 0; adb shell setprop persist.sys.timezone GMT
adb logcat -c
captura() { # nombre
  adb exec-out screencap -p > $S/$1.png
  adb shell dumpsys gfxinfo prueba.anfitrion reset >/dev/null
  adb shell "for i in 01 02 03 04 05 06; do echo \$i \$(cat /proc/uptime); screencap -p /sdcard/f_\$i.png; done" > $S/$1.tiempos
  mkdir -p $S/$1; for i in 01 02 03 04 05 06; do adb pull /sdcard/f_$i.png $S/$1/ >/dev/null; done
  adb shell dumpsys gfxinfo prueba.anfitrion | grep -E "Total frames|Janky|percentile" > $S/$1.fps
}
DB=/data/data/$P/databases/RKStorage
adb shell am start -W -n prueba.anfitrion/.Anfitrion; sleep 45
captura vacio
adb shell uiautomator dump /sdcard/u.xml; adb pull /sdcard/u.xml $S/vacio.xml
estado() { # nombre, hora, planta, días
  adb shell date -u @$2 >/dev/null
  python3 herramientas/anfitrion/datos.py $3 $4 $2 > /tmp/e.sql
  adb push /tmp/e.sql /data/local/tmp/e.sql >/dev/null
  adb shell 'kill $(pidof com.plantasbormujos.riego)'; sleep 1
  adb shell "sqlite3 $DB < /data/local/tmp/e.sql; chown \$(stat -c %u:%g /data/data/$P) $DB*"
  adb shell am start -W -n prueba.anfitrion/.Anfitrion >/dev/null
  ID=$(adb shell dumpsys appwidget | tr -d '\r' | grep -o 'id=[0-9]*' | head -1 | cut -d= -f2)
  adb shell am broadcast -a android.appwidget.action.APPWIDGET_UPDATE --eia appWidgetIds $ID -n $P/$P.widget.PlantaRiego >/dev/null
  sleep 18; captura $1
}
while read -r n h q d <&3; do estado $n $h $q $d; done 3< herramientas/anfitrion/plan.txt
adb shell uiautomator dump /sdcard/u.xml >/dev/null; adb pull /sdcard/u.xml $S/tarde.xml >/dev/null
# Botón "Regada" en el estado con retraso
python3 - <<'PY' > /tmp/xy
import re
s=open('salida/tarde.xml').read();m=re.search(r'content-desc="Marcar[^"]*"[^>]*bounds="\[(\d+),(\d+)\]\[(\d+),(\d+)\]"',s) or re.search(r'bounds="\[(\d+),(\d+)\]\[(\d+),(\d+)\]"[^>]*content-desc="Marcar',s)
print((int(m[1])+int(m[3]))//2,(int(m[2])+int(m[4]))//2) if m else print('0 0')
PY
echo "toque $(cat /tmp/xy)" | tee $S/toque.txt
adb shell input tap $(cat /tmp/xy); sleep 20; captura regada
# Doble toque: cambia de diseño y no abre la app. Un toque: la abre.
arriba() { adb shell dumpsys activity activities | grep -m1 -E "topResumedActivity|ResumedActivity" | grep -oE "[a-z.]+/[A-Za-z.]+"; }
adb shell pm grant $P android.permission.POST_NOTIFICATIONS
for i in 01 02 03 04 05 06 07 08 09 10 11 12 13 14 15 16 17 18 19 20; do
  adb shell am start -W -n prueba.anfitrion/.Anfitrion --ei ritmo $((100 + (10#$i % 6) * 45)) >/dev/null; sleep 6
  echo "doble $i: $(arriba) salto $(adb shell "sqlite3 $DB \"select value from catalystLocalStorage where key='widget.salto'\"")" | tee -a $S/toque.txt
  adb exec-out screencap -p > $S/doble_$i.png
done
adb shell am start -W -n prueba.anfitrion/.Anfitrion >/dev/null; sleep 2
adb shell input tap 540 1150; sleep 6; echo "uno: $(arriba)" | tee -a $S/toque.txt
adb exec-out screencap -p > $S/abierta.png
adb logcat -d -s ToqueDoble > $S/tiempos_toque.txt
adb shell "sqlite3 $DB \"select value from catalystLocalStorage where key='plantas.v1'\"" > $S/datos.json
adb logcat -d | grep -iE "AppWidget|RemoteViews|Anfitrion|ReactNative|AndroidRuntime|Inflat|plantas" | tail -300 > $S/registro.txt
exit 0
