# SQL para dejar el widget con una sola planta con fecha. Uso: datos.py <id> <días que faltan> <hora en segundos>
import datetime,json,sys
quien,dias,ahora=sys.argv[1],int(sys.argv[2]),int(sys.argv[3])
hoy=datetime.datetime.fromtimestamp(ahora,datetime.timezone.utc).date()
P=json.load(open('herramientas/anfitrion/plantas.json'))
for p in P:
    p['intervaloManual']=20
    if p['id']==quien:
        f=(hoy-datetime.timedelta(days=20-dias)).isoformat();p['historialRiegos']=[f];p['ultimoRiego']=f
v=json.dumps(P,ensure_ascii=False).replace("'","''")
print("create table if not exists catalystLocalStorage (key text primary key, value text not null);")
print(f"insert or replace into catalystLocalStorage(key,value) values('plantas.v1','{v}');")
print("delete from catalystLocalStorage where key='agua.estreno.v2';")
