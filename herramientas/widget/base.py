import os,re,json,math,random
os.chdir('/home/claude/nuevos')
ns={'__name__':'base'}
exec(compile(open('gen4.py').read(),'gen4.py','exec'),ns);exec(compile(open('cuerpo5_lib.py').read(),'c5','exec'),ns)
s=open('cuerpo6.py').read();exec(compile(s[:s.index('C3=lambda')],'c6','exec'),ns)
globals().update({k:v for k,v in ns.items() if not k.startswith('__')})
os.chdir('/home/claude/cuenta')
from shapely.geometry import Point,Polygon,LineString,box
from shapely.ops import unary_union
from shapely import affinity
def dp(g):
    o=''
    for q in getattr(g,'geoms',[g]):
        if q.geom_type!='Polygon': continue
        for r in [q.exterior,*q.interiors]: o+='M'+'L'.join(f'{x:.1f} {y:.1f}' for x,y in list(r.coords)[:-1])+'Z'
    return o
def dl(g): return ''.join('M'+'L'.join(f'{x:.1f} {y:.1f}' for x,y in q.coords) for q in getattr(g,'geoms',[g]) if not q.is_empty and q.geom_type in('LineString','LinearRing'))
