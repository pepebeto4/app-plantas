# SQL con las seis plantas para dejar el widget en un estado concreto.
import datetime,json,sys
estado=sys.argv[1];hoy=datetime.date.today()
IDS=json.load(open('herramientas/anfitrion/plantas.json'))
# Todas con intervalo fijo de 10 días; la primera marca el estado
atras={'0':[1]*6,'aviso':[8]+[1]*5,'hoy':[10]+[1]*5,'hoymon':[1,10,1,1,1,1],'hoypot':[1,1,10,1,1,1],'hoypeq':[1]*5+[10],'tarde':[14]+[1]*5}[estado]
for p,a in zip(IDS,atras):
    f=(hoy-datetime.timedelta(days=a)).isoformat();p['historialRiegos']=[f];p['ultimoRiego']=f;p['intervaloManual']=10
v=json.dumps(IDS,ensure_ascii=False).replace("'","''")
print("create table if not exists catalystLocalStorage (key text primary key, value text not null);")
print(f"insert or replace into catalystLocalStorage(key,value) values('plantas.v1','{v}');")
print("delete from catalystLocalStorage where key='agua.estreno.v1';")
