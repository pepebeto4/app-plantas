# SQL con las 6 plantas y riegos de ejemplo. Uso: todas.py <hora en segundos>
import datetime,json,sys
hoy=datetime.datetime.fromtimestamp(int(sys.argv[1]),datetime.timezone.utc).date()
HACE={'espatifilo':(6,None),'monstera':(6,8),'poto':(4,9),'lengua':(5,21),'areca':(1,9),'poto-balda':(3,7)}
P=json.load(open('herramientas/anfitrion/plantas.json'))
for p in P:
    n,i=HACE[p['id']];p.pop('intervaloManual',None)
    if i: p['intervaloManual']=i
    p['historialRiegos']=[(hoy-datetime.timedelta(days=n+s)).isoformat() for s in(32,24,15,8,0)];p['ultimoRiego']=p['historialRiegos'][-1]
v=json.dumps(P,ensure_ascii=False).replace("'","''")
print(f"insert or replace into catalystLocalStorage(key,value) values('plantas.v1','{v}');")
