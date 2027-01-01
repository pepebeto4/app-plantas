# Movimiento de los diseños de escena: un dibujo vectorial animado por diseño, encima de la imagen.
# Coordenadas en el lienzo de 380×410. Escribe nativo/agua/{drawable,layout}/mov_*.xml y una vista previa en SVG.
import math,os,random
APP=os.environ.get('APP','/home/claude/app-plantas');BASE=APP+'/nativo/agua'
circ=lambda x,y,r:f'M{x-r:.1f} {y:.1f}a{r} {r} 0 1 1 {2*r} 0a{r} {r} 0 1 1 {-2*r} 0Z'
elip=lambda x,y,a,b:f'M{x-a:.1f} {y:.1f}a{a} {b} 0 1 1 {2*a} 0a{a} {b} 0 1 1 {-2*a} 0Z'
coseno=lambda a,b:(lambda t:a+(b-a)*(1-math.cos(2*math.pi*t))/2)
class F: # pieza: trazado + lo que se mueve. Cada función va de 0 a 1 en un ciclo
    def __init__(s,d,fill=None,stroke=None,w=0,x=0,y=0,dur=4000,des=0,N=16,rad=None,**an): s.d,s.fill,s.stroke,s.w,s.x,s.y,s.dur,s.des,s.N,s.rad,s.an=d,fill,stroke,w,x,y,dur,des%1,N,rad,an
GR={'tx':('translateX',0),'ty':('translateY',0),'rot':('rotation',0),'sx':('scaleX',1),'sy':('scaleY',1)}
def claves(p,f):
    u=[i/p.N for i in range(p.N+1)];c=(1-p.des)%1;o=[]
    for a in u:
        if 0<c<1 and abs(a-c)<1e-6: continue
        o.append((a,f((a+p.des)%1 if not(a==1 and p.des==0) else 1)))
    if 0<c<1: o+=[(c-.002,f(.998)),(c,f(0))]
    return ''.join(f'<keyframe android:fraction="{a:.4f}" android:value="{v:.3f}"/>' for a,v in sorted(o))
def obj(n,props,p): return f'<target android:name="{n}"><aapt:attr name="android:animation"><set android:ordering="together">'+''.join(f'<objectAnimator android:duration="{p.dur}" android:repeatCount="infinite" android:repeatMode="restart" android:interpolator="@android:interpolator/linear"><propertyValuesHolder android:propertyName="{q}" android:valueType="floatType">{claves(p,f)}</propertyValuesHolder></objectAnimator>' for q,f in props)+'</set></aapt:attr></target>'
def relleno(p):
    if p.rad: cx,cy,r,c=p.rad;return f'<aapt:attr name="android:fillColor"><gradient android:type="radial" android:centerX="{cx}" android:centerY="{cy}" android:gradientRadius="{r}"><item android:offset="0" android:color="#FF{c}"/><item android:offset=".45" android:color="#80{c}"/><item android:offset="1" android:color="#00{c}"/></gradient></aapt:attr>'
    return ''
def dibujo(n,y0,y1,L):
    c=t=''
    for i,p in enumerate(L):
        al=p.an.get('al',lambda u:1);prop='strokeAlpha' if p.stroke else 'fillAlpha';g=relleno(p)
        at=f'android:strokeColor="{p.stroke}" android:strokeWidth="{p.w}" android:strokeLineCap="round" android:strokeLineJoin="round"' if p.stroke else '' if p.rad else f'android:fillColor="{p.fill}"'
        c+=f'<group android:name="g{i}" android:pivotX="{p.x}" android:pivotY="{p.y}"><path android:name="p{i}" android:pathData="{p.d}" {at} android:{prop}="{al(p.des):.2f}"'+(f'>{g}</path>' if g else '/>')+'</group>\n'
        if 'al' in p.an: t+=obj(f'p{i}',[(prop,al)],p)
        m=[(GR[q][0],f) for q,f in p.an.items() if q in GR]
        if m: t+=obj(f'g{i}',m,p)
    open(f'{BASE}/drawable/mov_{n}.xml','w').write(f'<?xml version="1.0" encoding="utf-8"?>\n<animated-vector xmlns:android="http://schemas.android.com/apk/res/android" xmlns:aapt="http://schemas.android.com/aapt">\n<aapt:attr name="android:drawable">\n<vector android:width="190dp" android:height="{(y1-y0)/2}dp" android:viewportWidth="380" android:viewportHeight="{y1-y0}">\n<group android:translateY="{-y0}">\n{c}</group>\n</vector>\n</aapt:attr>\n{t}\n</animated-vector>\n')
BAR='<ProgressBar android:id="@+id/%s" style="@android:style/Widget.ProgressBar" android:layout_width="match_parent" android:layout_height="match_parent" android:minWidth="0dp" android:minHeight="0dp" android:maxWidth="4000dp" android:maxHeight="4000dp" android:indeterminate="true" android:indeterminateOnly="false" android:indeterminateDrawable="@drawable/%s" android:indeterminateTintMode="src_in" android:importantForAccessibility="no"/>'
def pantalla(n,y0,y1,bar):
    v=lambda w,q='':f'<FrameLayout android:layout_width="match_parent" android:layout_height="0dp" android:layout_weight="{w}">{q}</FrameLayout>'
    open(f'{BASE}/layout/mov_{n}.xml','w').write(f'<?xml version="1.0" encoding="utf-8"?>\n<!-- Generado por herramientas/widget/mov.py -->\n<FrameLayout xmlns:android="http://schemas.android.com/apk/res/android" android:layout_width="match_parent" android:layout_height="match_parent" android:background="@drawable/agua_marco" android:clipToOutline="true">\n<ImageView android:id="@+id/agua_imagen" android:layout_width="match_parent" android:layout_height="match_parent" android:scaleType="fitXY" android:importantForAccessibility="no"/>\n<LinearLayout android:layout_width="match_parent" android:layout_height="match_parent" android:orientation="vertical" android:weightSum="410">{v(y0)}{v(y1-y0,BAR%bar)}{v(410-y1)}</LinearLayout>\n</FrameLayout>\n')
def svg(L,t,tinte=None): # fotograma para revisar; t en ms
    o=''
    for i,p in enumerate(L):
        u=(t/p.dur+p.des)%1;v={q:f(u) for q,f in p.an.items()};al=v.get('al',1);f=f'url(#mv{i})' if p.rad else (tinte or p.fill or 'none');df=''
        if p.rad: cx,cy,r,c=p.rad;df=f'<radialGradient id="mv{i}" gradientUnits="userSpaceOnUse" cx="{cx}" cy="{cy}" r="{r}"><stop offset="0" stop-color="#{c}"/><stop offset=".45" stop-color="#{c}" stop-opacity=".5"/><stop offset="1" stop-color="#{c}" stop-opacity="0"/></radialGradient>'
        o+=df+f'<g transform="translate({v.get("tx",0)+p.x:.2f} {v.get("ty",0)+p.y:.2f}) rotate({v.get("rot",0):.1f}) scale({v.get("sx",1):.3f} {v.get("sy",1):.3f}) translate({-p.x} {-p.y})"><path d="{p.d}" fill="{f if not p.stroke else "none"}" stroke="{p.stroke or "none"}" stroke-width="{p.w}" stroke-linecap="round" opacity="{al:.2f}"/></g>'
    return o
# ---- efectos
def destellos(L,c='#FFFFFF',mx=.95):
    o=[]
    for i,(x,y,r) in enumerate(L):
        k=r*.16;o.append(F(f'M{x} {y-r}Q{x+k:.2f} {y-k:.2f} {x+r} {y}Q{x+k:.2f} {y+k:.2f} {x} {y+r}Q{x-k:.2f} {y+k:.2f} {x-r} {y}Q{x-k:.2f} {y-k:.2f} {x} {y-r}Z',c,x=x,y=y,dur=3100+i*370%1700,des=i*.37,sx=coseno(.2,1),sy=coseno(.2,1),al=coseno(0,mx)))
    return o
def sube(L,c,sub,linea=0,mx=.8,vai=5,dur=4600): # burbujas, chispas, polvo
    o=[]
    for i,(x,y,r) in enumerate(L): o.append(F(circ(x,y,r),None if linea else c,c if linea else None,linea,x=x,y=y,dur=dur+(i*530)%1600,des=i*.31,ty=lambda u,s=sub:-s*u,tx=lambda u,f=i:vai*math.sin(u*7+f),al=lambda u:mx*min(1,u*6,(1-u)*4)))
    return o
def humo(L,c,sub,lat,mx=.45,dur=5200): return [F(circ(x,y,r),c,x=x,y=y,dur=dur,des=i/len(L),ty=lambda u:-sub*u,tx=lambda u:lat*u+5*math.sin(u*8),sx=lambda u:.4+1.2*u,sy=lambda u:.4+1.2*u,al=lambda u:mx*min(1,u*6)*(1-u)) for i,(x,y,r) in enumerate(L)]
def luz(L,c,a,b,dur=3600,pulso=None): return [F(circ(x,y,r),rad=(x,y,r,c),x=x,y=y,dur=dur+i*410,des=i*.29,N=24,al=pulso or coseno(a,b)) for i,(x,y,r) in enumerate(L)]
def parpadeo(L,c,dur=5200,cierra=.045): # un párpado baja y sube una vez por ciclo; a veces dos
    f=lambda u:max(0,1-abs(u-.5)/cierra)**.5 if abs(u-.5)<cierra else 0
    return [F(elip(x,y,a,b),c,x=x,y=y-b,dur=dur,N=100,sy=lambda u:max(.001,f(u)),al=lambda u:1 if f(u)>.02 else 0) for x,y,a,b in L]
def brillos(L,c,mx=.9): return [F(f'M{x} {y}h{w}',None,c,4,x=x+w/2,y=y,dur=3400+i*430,des=i*.27,sx=coseno(.35,1),al=coseno(0,mx)) for i,(x,y,w) in enumerate(L)]
def lluvia(L,c,y0,y1,al=.55,dur=1100): return [F(f'M{x} {y0}l-6 22',None,c,3,x=x,y=y0,dur=dur+(i*170)%500,des=i*.23,N=6,ty=lambda u:(y1-y0)*u,tx=lambda u:-(y1-y0)*.27*u,al=lambda u:al*min(1,(1-u)*5)) for i,x in enumerate(L)]
def ondas(L,c,w=2.4,esc=2.4,dur=4600,mx=.7): return [F(elip(x,y,a,b),None,c,w,x=x,y=y,dur=dur,des=i*.33+j*.5,sx=lambda u:.3+esc*u,sy=lambda u:.3+esc*u,al=lambda u:mx*min(1,u*8)*(1-u)) for i,(x,y,a,b) in enumerate(L) for j in(0,1)]
def gotas(L,c,cae,dur=2600,s=.4): return [F(f'M{x} {y-13*s*2}C{x+5*s*2} {y-5*s*2} {x+8.5*s*2} {y} {x+8.5*s*2} {y+5.5*s*2}A{8.5*s*2} {8.5*s*2} 0 0 1 {x-8.5*s*2} {y+5.5*s*2}C{x-8.5*s*2} {y} {x-5*s*2} {y-5*s*2} {x} {y-13*s*2}Z',c,x=x,y=y,dur=dur,des=i*.45,ty=lambda u:0 if u<.45 else cae*((u-.45)/.55)**2,sx=lambda u:min(1,.1+u*2.2),sy=lambda u:min(1,.1+u*2.2),al=lambda u:min(1,(1-u)*6)) for i,(x,y) in enumerate(L)]
def llamas(L): return [q for i,(x,b) in enumerate(L) for q in(luz([(x,b-30,74)],'FFC85A',.05,.42,1500+i*330)+[F(f'M{x} {b-62}C{x+7} {b-44} {x+17} {b-34} {x+15} {b-20}C{x+13} {b-6} {x-13} {b-6} {x-15} {b-20}C{x-17} {b-32} {x-5} {b-42} {x} {b-62}Z','#FFE58A',x=x,y=b-8,dur=1300+i*210,N=20,des=i*.4,sy=lambda u:.96+.11*math.sin(u*6.283)+.05*math.sin(u*18.85),sx=lambda u:.9+.06*math.sin(u*12.57),rot=lambda u:5*math.sin(u*6.283)),F(elip(x,b-17,6,9),'#FFFFFF',x=x,y=b-8,dur=1300+i*210,sy=coseno(.85,1.1))])]
NOCHE=[(38,46,7),(338,40,8),(304,96,6),(24,132,6),(356,142,7),(96,24,6),(262,22,6)]
g=lambda x,y,ox,oy,k:(round(ox+x*k,1),round(oy+y*k,1))
q=random.Random(4);LL=[round(20+i*46+q.uniform(-10,10)) for i in range(9)]
ZZ=[F(f'M{x-s} {y-s}H{x+s}L{x-s} {y+s}H{x+s}',None,'#FFFFFF',3.4,x=x,y=y,dur=5400,des=i/3,tx=lambda u:46*u,ty=lambda u:-70*u,sx=lambda u:.5+.8*u,sy=lambda u:.5+.8*u,al=lambda u:.85*min(1,u*6)*(1-u)) for i,(x,y,s) in enumerate(((176,136,6),(176,136,6),(176,136,6)))]
NOTA=lambda x,y,i:F(f'M{x} {y}v-26l16 -5v25M{x} {y}a6 5 0 1 1 -1 -1M{x+16} {y-6}a6 5 0 1 1 -1 -1',None,'#FFE08A',4,x=x,y=y,dur=5600,des=i*.27,ty=lambda u:-64*u,tx=lambda u:9*math.sin(u*9+i),rot=lambda u:10*math.sin(u*7+i),al=lambda u:.95*min(1,u*6,(1-u)*4))
AST=lambda u:.28+.5*abs(math.sin(u*9.42))
# diseño: (y0, y1, piezas[, teñido])
M={
 'velas2':(40,250,llamas([(84,145),(296,158.6)])),'velas1':(40,250,llamas([(296,158.6)])),
 'ojos2':(70,186,parpadeo([(140,128,43,45),(240,128,43,45)],'#FFFFFF'),1),'ojos1':(70,186,parpadeo([(140,128,43,45)],'#FFFFFF'),1),
 'estanque':(0,250,ondas([(196,70,26,24),(120,214,24,22),(300,230,20,18)],'#FFFFFF')),
 'lunas':(60,250,destellos([(30,110,7),(180,86,8),(352,96,7),(160,196,6),(20,210,6),(366,214,6)])),
 'olas':(190,290,brillos([(24,270,46),(120,282,60),(250,284,50),(330,276,36)],'#FFFFFF')),
 'ballena':(0,280,destellos(NOCHE)+humo([(150,112,7),(150,112,6)],'#DDE8FF',46,26,.5)),
 'ovni':(0,272,[F('M146 118H246L284 262C250 278 142 278 108 262Z','#C8FF8A',dur=2600,al=coseno(0,.3))]+[F(circ(x,y,9),'#FFFFFF',x=x,y=y,dur=1500,des=-i/5,al=lambda u:max(0,1-abs(u-.5)*5)) for i,(x,y) in enumerate(((112,102),(154,113),(196,117),(238,113),(280,102)))]+destellos([(36,150,6),(344,40,7),(330,130,6),(60,30,6)])),
 'buzo':(0,280,sube([(30,250,6),(52,262,4),(348,210,6),(330,262,4),(300,70,5),(84,90,4)],'#E8FFFF',130,2.4)),
 'pulpo':(96,148,parpadeo([(162,122,20,20),(218,122,20,20)],'#FFFFFF'),1),
 'tarot':(0,250,destellos([(32,54,8),(350,60,9),(56,196,7),(334,200,8),(24,130,6),(360,140,6)],'#FFE9A8')),
 'volcan':(0,240,sube([(160,172,3.4),(178,170,2.6),(196,172,3.6),(214,170,2.8),(228,174,3),(150,176,2.6),(188,168,2.4)],'#FFE08A',150,0,1,16,2900)),
 'gigante':(50,150,ZZ),
 'vinilo':(0,262,[F(f'M165.9 126.3L{165.9+96*math.cos(a):.1f} {126.3+96*math.sin(a):.1f}A96 96 0 0 1 {165.9+96*math.cos(a+.42):.1f} {126.3+96*math.sin(a+.42):.1f}Z','#FFFFFF',x=165.9,y=126.3,dur=5200,N=2,rot=lambda u:360*u,al=lambda u:.17) for a in(0,math.pi)]),
 'rape':(0,250,luz([(98,112,96)],'FFF3B8',0,.5)+sube([(40,210,2.6),(150,220,2),(60,250,2.2),(170,90,2),(24,120,2)],'#8FE8E0',70,0,.8)),
 'flamenco':(246,300,brillos([(20,258,64),(244,252,76),(120,282,46),(300,290,50)],'#E8FFFA')),
 'paraguas':(0,290,lluvia(LL+[60,150,250,340],'#DCEBFF',-26,300)),
 'hamaca':(0,250,destellos([(190,44,8),(150,86,6),(240,70,7),(208,130,6),(178,20,6)])),
 'medusa':(130,180,luz([(161,153,26),(219,153,26)],'FF3050',0,.75,2600)),
 'dino':(176,204,parpadeo([(329,190,9,9)],'#F07A6A')),
 'elefante':(98,142,parpadeo([(154.8,119.4,13,13),(224.8,119.4,13,13)],'#9692CA')),
 'fuegos':(0,260,destellos([(190,116,26),(76,84,18),(314,72,18),(306,196,14),(66,206,14),(150,40,9),(246,40,9),(250,170,8),(120,150,8)],'#FFFFFF',.9)),
 'kong':(66,104,parpadeo([(182,84,14,14)],'#2FA866')+parpadeo([(222,85,14,14)],'#1C7F50')),
 'tiburon':(126,272,brillos([(70,138,50),(250,146,46),(26,178,40),(176,196,40),(30,250,44),(300,262,46)],'#E8FFFF')),
 'leon':(118,150,parpadeo([(160,134,10,12),(220,134,10,12)],'#F7BE58')),
 'momia':(0,226,destellos([(30,40,7),(120,26,6),(250,40,6),(352,120,6),(24,120,6)],'#FFF6DC')+parpadeo([(168,210,12,12),(212,210,12,12)],'#3A2434')),
 'coctel':(0,220,sube([(180,176,3),(200,180,2.4),(160,160,2.6),(214,168,3)],'#E8FCFF',44,2,.9,3,3000)+[F('M105.4 80.8C105.4 16 274.6 16 274.6 80.8',None,'#FFFFFF',5,dur=4200,N=40,al=lambda u:.75 if (.4<u<.44 or .48<u<.5) else .12+.18*math.sin(u*6.283)**2)]),
 'icaro':(0,200,luz([(190,8,170)],'FFFBE0',.0,.7,4200)),
 'narciso':(160,250,ondas([(206,196,34,9)],'#E8FFFA',2.6,2.2)),
 'luna':(0,250,destellos([(40,62,13),(336,48,13),(56,216,11),(340,222,11),(20,140,7),(364,130,7)],'#F0E6C8')),
 'atlas':(0,250,destellos([(36,60,7),(344,70,8),(60,200,6),(330,210,6),(24,136,6)])),
 'troya':(0,150,destellos([(40,40,7),(120,26,6),(190,50,7),(350,40,7),(60,110,6)])),
 'ciclope':(90,182,parpadeo([(190,136,53,45)],'#55A9A8',6200,.05)),
 'cerbero':(96,262,parpadeo([(166.8,114,12,12),(213.2,114,12,12)],'#5A3A92')+luz([(34,200,56),(346,200,56)],'FFB03A',0,.45,1900)),
 'pandora':(0,220,sube([(130,186,3),(160,184,2.4),(190,182,3.2),(220,184,2.6),(250,186,3),(206,180,2.2)],'#FFF6C8',150,0,1,12,3600)),
 'zeus':(60,230,luz([(54,140,76),(330,140,76)],'FFF6A0',0,0,5200,lambda u:.95 if .5<u<.54 or .6<u<.66 else max(0,.5-(u-.66)*3) if u>=.66 else 0)),
 'laberinto':(230,276,ondas([(126,253,11,11)],'#2F8FF0',2.6,1.8,3200,.9)),
 'calavera':(112,180,luz([(154,146,26),(226,146,26)],'7FFFF0',0,.8,3000)),
 'western':(196,234,destellos([(258,214,17)],'#FFFBE0')),
 'noir':(90,226,humo([(240,212,8),(240,212,8),(240,212,8)],'#E8EAF0',112,10,.5,6400)),
 'vampiro':(68,110,luz([(185,88,20),(216,88,20)],'FFFFD0',0,.85,3300)),
 'zombi':(120,256,sube([(60,246,3),(130,250,2.4),(260,248,3),(330,244,2.6),(296,250,2.2)],'#D8FF9A',90,0,.9,14,5200)),
 'atraco':(0,250,[F(d,None,'#FF2A4A',7,dur=1700,des=i*.25,al=coseno(0,.6)) for i,d in enumerate(('M-10 40L390 190','M-10 230L390 60','M-10 130L390 270','M60 -10L190 284'))]),
 'astronauta':(0,290,destellos([(36,40,7),(96,90,6),(30,130,7),(340,140,7),(60,260,6),(330,270,6),(250,20,6)])),
 'acantilado':(110,260,[F(circ(x,y,r),'#6A3A5E',x=x,y=y,dur=2600,des=i*.37,N=12,ty=lambda u:150*u*u,tx=lambda u:-8*u,al=lambda u:min(1,u*8,(1-u)*5)) for i,(x,y,r) in enumerate(((182,118,4),(172,136,5),(166,150,3.4)))]),
 'telenovela':(196,262,gotas([(168,226),(212,222)],'#4AB0F0',30)),
 'musical':(40,230,[NOTA(50,196,0),NOTA(326,190,1),NOTA(80,120,2),NOTA(300,110,3)]),
 'hospital':(70,152,[F('M0 75V146',None,'#B8FFD0',5,x=0,y=110,dur=2400,N=24,tx=lambda u:36+102*u,al=lambda u:.55*min(1,u*10,(1-u)*10))]+parpadeo([(130,84,6,6)],'#0A1E1E',1400,.25)),
 'dragon':(40,180,humo([(242,152,11),(242,152,11),(242,152,11),(242,152,11)],'#F4E8FF',86,84,.7,4600)),
 'caballero':(124,152,parpadeo([(164,138,11,11),(216,138,11,11)],'#1E2838')),
 'piedra':(0,140,luz([(190,64,120)],'FFFFE0',0,.6,3800)+destellos([(146,70,8),(240,96,7),(190,36,9)],'#FFFFFF')),
 'torre':(124,148,parpadeo([(262,136,8,8),(280,136,8,8)],'#3A1E3E')),
 'caldero':(80,176,sube([(128,162,6),(152,166,4.4),(176,164,5),(206,166,4),(232,164,6),(252,160,4.4)],'#C8FF9A',62,0,.9,4,3200)),
 'calabaza':(130,250,luz([(154,162,34),(226,162,34),(190,222,58)],'FFE04A',0,0,1900,lambda u:.35+.25*math.sin(u*12.57)+.15*math.sin(u*31.4))),
 'villano':(40,170,ondas([(112,92,9,9),(262,104,9,9)],'#FF5A6E',2.4,2.2,3000,.9)),
 'pirata':(198,242,brillos([(20,210,46),(300,208,52),(330,228,34),(30,234,36)],'#E8FFFF')),
 'cohete':(0,220,destellos([(120,40,7),(270,30,7),(280,120,6),(140,110,6),(350,110,7),(26,150,6)])),
 'robot':(104,170,luz([(154,136,32),(226,136,32)],'C8FF9A',0,.85,2400)),
 'laboratorio':(30,230,sube([(140,216,5),(160,222,3.6),(220,220,5),(240,216,4),(190,224,4.4)],'#E8FFE0',150,2.4,.9,6)+luz([(92,82,54),(288,80,54)],'FFFFB0',0,0,3800,lambda u:.9 if .3<u<.34 or .4<u<.47 else max(0,.5-(u-.47)*3) if u>=.47 else 0)),
}
def escribe():
    for f in os.listdir(BASE+'/drawable'):
        if f.startswith('mov_'): os.remove(f'{BASE}/drawable/{f}')
    for f in os.listdir(BASE+'/layout'):
        if f.startswith('mov_'): os.remove(f'{BASE}/layout/{f}')
    for n,(y0,y1,L,*t) in M.items(): dibujo(n,y0,y1,L);pantalla(n,y0,y1,('agua_a0' if t else 'agua_g0','mov_'+n))
    open(f'{BASE}/raw/agua_keep.xml','w').write('<?xml version="1.0" encoding="utf-8"?>\n<resources xmlns:tools="http://schemas.android.com/tools" tools:keep="@drawable/capa_*,@layout/agua_*,@layout/mov_*"/>\n')
if __name__=='__main__': escribe();print(len(M),'movimientos')
