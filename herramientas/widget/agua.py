# Genera las capas animadas del agua (nativo/agua): dibujos vectoriales animados y disposiciones.
# Coordenadas en el lienzo de 380×410 de los diseños.
import math,os
BASE=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','nativo','agua')
for d in('drawable','layout'): os.makedirs(f'{BASE}/{d}',exist_ok=True)
def curva(f,x0,x1,paso=19):
    n=round((x1-x0)/paso);h=(x1-x0)/n;xs=[x0+i*h for i in range(n+1)];d=''
    der=lambda x:(f(x+.5)-f(x-.5))
    for a,b in zip(xs,xs[1:]): d+=f'C{a+h/3:.1f} {f(a)+der(a)*h/3:.2f} {b-h/3:.1f} {f(b)-der(b)*h/3:.2f} {b:.1f} {f(b):.2f}'
    return f'M{x0} {f(x0):.2f}'+d
AVD='<?xml version="1.0" encoding="utf-8"?>\n<animated-vector xmlns:android="http://schemas.android.com/apk/res/android" xmlns:aapt="http://schemas.android.com/aapt">\n<aapt:attr name="android:drawable">\n<vector android:width="%ddp" android:height="%ddp" android:viewportWidth="%s" android:viewportHeight="%s">\n%s\n</vector>\n</aapt:attr>\n%s\n</animated-vector>\n'
def grad(y0,y1,stops): return f'<aapt:attr name="android:fillColor"><gradient android:type="linear" android:startX="0" android:startY="{y0}" android:endX="0" android:endY="{y1}">'+''.join(f'<item android:offset="{o}" android:color="{c}"/>' for o,c in stops)+'</gradient></aapt:attr>'
def anim(obj,prop,ks,dur,inter='linear'):
    # ks: lista de (fracción, valor[, interpolador])
    k=''.join(f'<keyframe android:fraction="{f}" android:value="{v}"'+(f' android:interpolator="@android:interpolator/{i[0]}"' if i else '')+'/>' for f,v,*i in ks)
    return f'<objectAnimator android:duration="{dur}" android:repeatCount="infinite" android:repeatMode="restart" android:interpolator="@android:interpolator/{inter}"><propertyValuesHolder android:propertyName="{prop}" android:valueType="floatType">{k}</propertyValuesHolder></objectAnimator>'
def obj(n,*a): return f'<target android:name="{n}"><aapt:attr name="android:animation"><set android:ordering="together">'+''.join(a)+'</set></aapt:attr></target>'
def guarda(n,w,h,cuerpo,targets): open(f'{BASE}/drawable/{n}.xml','w').write(AVD%(w/2,h/2,w,h,cuerpo,targets))
def onda(n,w,h,f,lam,dur,sentido,relleno=None,linea=None,clip='',y0=0):
    """f periódica en lam; la tira mide w+lam y se desplaza una longitud de onda por vuelta."""
    d=curva(f,0 if sentido<0 else -lam,w+lam if sentido<0 else w)
    ini=0 if sentido<0 else -lam;fin=w+lam if sentido<0 else w
    if linea: p=f'<path android:pathData="{d}" android:strokeColor="#FFFFFF" android:strokeWidth="{linea[0]}" android:strokeAlpha="{linea[1]}"/>'
    else: p=f'<path android:pathData="{d}V{h}H{ini}Z">{relleno}</path>'
    guarda(n,w,h,f'<group>{clip}<group android:name="ola">{p}</group></group>',obj('ola',anim('ola','translateX',[(0,0),(1,sentido*lam)],dur)))
s=lambda a,lam,k,fase:(lambda x:a*math.sin(2*math.pi*k*x/lam+fase))
def suma(b,*fs): return lambda x:b+sum(f(x) for f in fs)
# --- Esqueje: banda 160–216, superficie en 178
fr=suma(18,s(5.5,380,1,.4),s(3,380,2,1.9));at=suma(13,s(5,380,1,2.6),s(3.2,380,2,.3))
SOL=lambda a,b:[(0,'#FFFFFFFF'),(a,'#FFFFFFFF'),(b,'#00FFFFFF'),(1,'#00FFFFFF')]
onda('agua_esq_atras',380,56,at,380,9000,1,grad(0,56,[(0,'#73FFFFFF'),(.5,'#73FFFFFF'),(.72,'#00FFFFFF'),(1,'#00FFFFFF')]))
onda('agua_esq_frente',380,56,fr,380,6000,-1,grad(0,56,SOL(.52,.62)))
onda('agua_esq_linea',380,56,fr,380,6000,-1,linea=(3.5,1))
# --- Esqueje seco: banda 282–322, superficie en 296, el agua baja y casi quieta
fs=suma(14,s(4,380,1,.4),s(2,380,2,1.9));as_=suma(10,s(3.4,380,1,2.6),s(2,380,2,.3))
onda('agua_esqs_atras',380,40,as_,380,11000,1,grad(0,40,[(0,'#66FFFFFF'),(.5,'#66FFFFFF'),(.7,'#00FFFFFF'),(1,'#00FFFFFF')]))
onda('agua_esqs_frente',380,40,fs,380,8000,-1,grad(0,40,SOL(.62,.72)))
onda('agua_esqs_linea',380,40,fs,380,8000,-1,linea=(3.5,1))
# --- Burbujas del esqueje: zona x 210–370, y 180–390, y el cuello de la raíz (x 280), que une tallo y raíces
c='<path android:pathData="M70 6V15" android:strokeColor="#FFFFFF" android:strokeWidth="7" android:strokeAlpha=".85"/>';tg=''
for i,(x,r,y,sub,dur,des) in enumerate(((140,6,186,150,5200,.0),(128,3.5,170,140,4300,.35),(14,4,120,96,4800,.6),(96,2.8,190,160,6100,.75),(150,3,150,118,3900,.5))):
    y+=10;circ=f'M{x-r} {y}a{r} {r} 0 1 1 {2*r} 0a{r} {r} 0 1 1 {-2*r} 0Z'
    c+=f'<group android:name="b{i}"><path android:name="p{i}" android:pathData="{circ}" android:strokeColor="#FFFFFF" android:strokeWidth="2" android:strokeAlpha="0"/></group>'
    ini=des;L=.62 # sale en la fracción «des» y sube durante L del ciclo (si pasa del final, sigue al empezar)
    if des+L<=1: ty=[(0,0),(des,0),(des+L,-sub),(1,-sub)] if des else [(0,0),(L,-sub),(1,-sub)];al=[(0,0),(des+.08,.75),(des+L-.1,.75),(des+L,0),(1,0)] if not des else [(0,0),(des,0),(des+.08,.75),(des+L-.1,.75),(des+L,0),(1,0)]
    else:
        q=(1-des)/L;ty=[(0,round(-sub*q,1)),(round(des+L-1,3),-sub),(round(des+L-.99,3),0),(des,0),(1,round(-sub*q,1))];al=[(0,.75),(round(des+L-1.06,3),.75),(round(des+L-1,3),0),(des,0),(des+.08,.75),(1,.75)]
        al=[(max(0,a),b) for a,b in al]
    tg+=obj(f'b{i}',anim('',"translateY",[(round(a,3),b) for a,b in ty],dur))+obj(f'p{i}',anim('','strokeAlpha',[(round(a,3),b) for a,b in al],dur))
guarda('agua_burbujas',160,210,c,tg)
# --- Gota: zona x 70–310, y 200–326; dos olas claras dentro de la silueta
G='<clip-path android:pathData="M120 -196C144 -134 234 -72 234 8C234 74 184 120 120 120C56 120 6 74 6 8C6 -72 96 -134 120 -196Z"/>'
onda('agua_gota_atras',240,126,suma(26,s(5,240,1,2.2),s(2.5,240,2,.4)),240,8000,1,grad(0,126,[(0,'#2EFFFFFF'),(1,'#0AFFFFFF')]),clip=G)
onda('agua_gota_frente',240,126,suma(32,s(5.5,240,1,.2),s(2.5,240,2,1.4)),240,5500,-1,grad(0,126,[(0,'#3DFFFFFF'),(1,'#0FFFFFFF')]),clip=G)
# --- Última gota: zona x 160–220, y 266–330. Se forma, cuelga y cae detrás del botón
gota='<path android:pathData="M30 10C36 24 46 30 46 40A16 16 0 0 1 14 40C14 30 24 24 30 10Z"><aapt:attr name="android:fillColor"><gradient android:type="linear" android:startX="30" android:startY="10" android:endX="30" android:endY="56"><item android:offset="0" android:color="#FF6FD3EE"/><item android:offset="1" android:color="#FF1C7FB8"/></gradient></aapt:attr></path><path android:pathData="M20.6 38a3.4 5 0 1 1 6.8 0a3.4 5 0 1 1 -6.8 0Z" android:fillColor="#E4F8FF"/>'
D=3600
esc=lambda p:anim('',p,[(0,0),(.45,1,'decelerate_quad'),(1,1)],D)
guarda('agua_caida',60,64,f'<group android:name="cae"><group android:name="crece" android:pivotX="30" android:pivotY="8">{gota}</group></group>',
 obj('crece',esc('scaleX'),esc('scaleY'))+obj('cae',anim('','translateY',[(0,0),(.68,0),(.82,64,'accelerate_quad'),(1,64)],D)))
# ---------- disposiciones: pesos sobre 380×410, así casan con el dibujo a cualquier tamaño
BAR='<ProgressBar android:id="@+id/%s" style="@android:style/Widget.ProgressBar" android:layout_width="match_parent" android:layout_height="match_parent" android:minWidth="0dp" android:minHeight="0dp" android:maxWidth="4000dp" android:maxHeight="4000dp" android:indeterminate="true" android:indeterminateOnly="false" android:indeterminateDrawable="@drawable/%s" android:indeterminateTintMode="src_in" android:importantForAccessibility="no"/>'
def zona(x0,y0,x1,y1,bars):
    h=lambda w,q='':f'<FrameLayout android:layout_width="0dp" android:layout_height="match_parent" android:layout_weight="{w}">{q}</FrameLayout>'
    v=lambda w,q='':f'<FrameLayout android:layout_width="match_parent" android:layout_height="0dp" android:layout_weight="{w}">{q}</FrameLayout>'
    q=''.join('\n'+BAR%b for b in bars)
    if x0>0 or x1<380: q=f'\n<LinearLayout android:layout_width="match_parent" android:layout_height="match_parent" android:orientation="horizontal" android:layoutDirection="ltr" android:baselineAligned="false" android:weightSum="380">{h(x0)}{h(x1-x0,q)}{h(380-x1)}</LinearLayout>'
    return f'\n<LinearLayout android:layout_width="match_parent" android:layout_height="match_parent" android:orientation="vertical" android:weightSum="410">{v(y0)}{v(y1-y0,q)}{v(410-y1)}</LinearLayout>'
def pantalla(n,*z): open(f'{BASE}/layout/agua_{n}.xml','w').write('<?xml version="1.0" encoding="utf-8"?>\n<!-- Generado por herramientas/widget/agua.py -->\n<FrameLayout xmlns:android="http://schemas.android.com/apk/res/android" android:layout_width="match_parent" android:layout_height="match_parent" android:background="@drawable/agua_marco" android:clipToOutline="true">\n<ImageView android:id="@+id/agua_imagen" android:layout_width="match_parent" android:layout_height="match_parent" android:scaleType="fitXY" android:importantForAccessibility="no"/>'+''.join(z)+'\n</FrameLayout>\n')
pantalla('esq',zona(0,160,380,216,[('agua_a0','agua_esq_atras'),('agua_b0','agua_esq_frente'),('agua_a1','agua_esq_linea')]),zona(210,180,370,390,[('agua_a2','agua_burbujas')]))
pantalla('esqs',zona(0,282,380,322,[('agua_a0','agua_esqs_atras'),('agua_b0','agua_esqs_frente'),('agua_a1','agua_esqs_linea')]))
pantalla('gota',zona(70,200,310,326,[('agua_g0','agua_gota_atras'),('agua_g1','agua_gota_frente')]))
pantalla('ultima',zona(160,266,220,330,[('agua_g0','agua_caida')]))
# ===================== resto de diseños con movimiento =====================
os.makedirs(f'{BASE}/anim',exist_ok=True)
circ=lambda x,y,r:f'M{x-r} {y}a{r} {r} 0 1 1 {2*r} 0a{r} {r} 0 1 1 {-2*r} 0Z'
EASE='accelerate_decelerate'
def vaiven(prop,a,b,des=0): # a→b→a suave; des = fracción de ciclo ya recorrida (coseno muestreado)
    N=16;return [(round(i/N,4),round(a+(b-a)*(1-math.cos(2*math.pi*(i/N+des)))/2,3)) for i in range(N+1)]
def luz(x,y,r,col): return f'<path android:pathData="{circ(x,y,r)}"><aapt:attr name="android:fillColor"><gradient android:type="radial" android:centerX="{x}" android:centerY="{y}" android:gradientRadius="{r}"><item android:offset="0" android:color="#FF{col}"/><item android:offset=".45" android:color="#80{col}"/><item android:offset="1" android:color="#00{col}"/></gradient></aapt:attr></path>'
def luces(n,w,h,L):
    c=tg=''
    for i,(x,y,r,col,a,b,des,dur) in enumerate(L):
        c+=luz(x,y,r,col).replace('<path ',f'<path android:name="l{i}" android:fillAlpha="{a}" ',1);tg+=obj(f'l{i}',anim('','fillAlpha',vaiven('',a,b,des),dur))
    guarda(n,w,h,c,tg)
# Contraluz: el sol respira. Zona x 116–380, y 0–262, sol en (256,122)
luces('agua_sol',264,262,[(140,122,122,'FFFDF0',.05,.6,0,5200)])
# Lámparas: cada flor a su ritmo. Zona x 0–380, y 20–300
luces('agua_lamparas',380,280,[(223,118,104,'FFF3C4',0,.5,0,4600),(98,205,62,'FFF3C4',0,.45,.35,3900),(327,223,62,'FFF3C4',0,.45,.65,5300)])
# Jardín: luciérnagas. Zona x 0–380, y 150–310
c=tg=''
for i,(x,y,dx,dy,dur,des) in enumerate(((52,96,26,-34,7000,0),(124,54,-22,26,8200,.3),(196,110,24,-46,6400,.55),(262,62,28,30,9000,.15),(332,112,-26,-52,7600,.7),(304,26,-30,24,8600,.45))):
    c+=f'<group android:name="x{i}"><group android:name="y{i}"><path android:name="h{i}" android:pathData="{circ(x,y,8)}" android:fillColor="#FFF3A8" android:fillAlpha="0"/><path android:name="n{i}" android:pathData="{circ(x,y,3)}" android:fillColor="#FFFBDD" android:fillAlpha="0"/></group></group>'
    tg+=obj(f'x{i}',anim('','translateX',vaiven('',0,dx,des),dur))+obj(f'y{i}',anim('','translateY',vaiven('',0,dy,des+.25),dur*2//3))+obj(f'h{i}',anim('','fillAlpha',vaiven('',0,.3,des),dur//2))+obj(f'n{i}',anim('','fillAlpha',vaiven('',0,1,des),dur//2))
guarda('agua_luciernagas',380,160,c,tg)
# Planeta: destellos. Zona x 0–380, y 110–300
c=tg=''
for i,(x,y,r,dur,des) in enumerate(((24,96,9,3400,0),(78,40,7,4100,.4),(352,98,9,3700,.6),(300,30,7,4400,.2),(100,150,6,3900,.75),(286,142,6,3100,.5),(40,160,7,4700,.3),(346,160,7,4300,.9))):
    k=r*.16;c+=f'<group android:name="e{i}" android:pivotX="{x}" android:pivotY="{y}" android:scaleX=".2" android:scaleY=".2"><path android:name="d{i}" android:fillAlpha="0" android:fillColor="#FFFFFF" android:pathData="M{x} {y-r}Q{x+k:.2f} {y-k:.2f} {x+r} {y}Q{x+k:.2f} {y+k:.2f} {x} {y+r}Q{x-k:.2f} {y+k:.2f} {x-r} {y}Q{x-k:.2f} {y-k:.2f} {x} {y-r}Z"/></group>'
    tg+=obj(f'e{i}',anim('','scaleX',vaiven('',.2,1,des),dur),anim('','scaleY',vaiven('',.2,1,des),dur))+obj(f'd{i}',anim('','fillAlpha',vaiven('',0,.95,des),dur))
guarda('agua_destellos',380,190,c,tg)
# Hoja seca que cae con vaivén (Reverdecer y Lápida). Zona de 110×170
def caida(n,L):
    c=tg=''
    for i,(x,y,cae,s,dur,des) in enumerate(L):
        hoja=f'<path android:pathData="M0 -13C9 -7 8 5 0 13Z" android:fillColor="#B8923E"/><path android:pathData="M0 -13C-9 -7 -8 5 0 13Z" android:fillColor="#E8CC78"/>'
        c+=f'<group android:name="v{i}" android:translateX="{x}" android:translateY="{y}"><group android:name="w{i}"><group android:name="r{i}" android:scaleX="{s}" android:scaleY="{s}">'+hoja.replace('<path ',f'<path android:fillAlpha="0" android:name="q{i}" ',1).replace('/><path ',f'/><path android:fillAlpha="0" android:name="z{i}" ',1)+'</group></group></group>'
        f=lambda t:round(des+t*.5,3)
        al=[(0,0),(des,0),(f(.08),1),(f(.9),1),(f(1.3),0),(1,0)] if des else [(0,0),(f(.08),1),(f(.9),1),(f(1.3),0),(1,0)]
        N=8;pas=[f(j/N) for j in range(N+1)]
        o=lambda a,fin:([(0,a[0])] if des else [])+[(p,round(v,2)) for p,v in zip(pas,a)]+[(1,round(fin,2))]
        ys=[y+cae*(j/N)**1.15 for j in range(N+1)];xs=[15*math.sin(j/N*math.pi*2.5) for j in range(N+1)];rs=[-50*math.cos(j/N*math.pi*2.5) for j in range(N)]+[84]
        tg+=obj(f'v{i}',anim('','translateY',o(ys,ys[-1]),dur))+obj(f'w{i}',anim('','translateX',o(xs,xs[-1]),dur))+obj(f'r{i}',anim('','rotation',o(rs,rs[-1]),dur))+''.join(obj(f'{q}{i}',anim('','fillAlpha',al,dur)) for q in 'qz')
    guarda(n,110,170,c,tg)
caida('agua_hoja_rever',[(62,20,136,1.0,7600,0),(34,40,118,.8,9800,.3)])
caida('agua_hoja_lapida',[(50,16,134,.9,8200,0),(80,30,122,.75,10400,.32)])
pantalla('contra',zona(116,0,380,262,[('agua_g0','agua_sol')]))
pantalla('lamp',zona(0,20,380,300,[('agua_g0','agua_lamparas')]))
pantalla('jardin',zona(0,150,380,310,[('agua_g0','agua_luciernagas')]))
pantalla('planeta',zona(0,110,380,300,[('agua_g0','agua_destellos')]))
pantalla('rever',zona(190,132,300,302,[('agua_g0','agua_hoja_rever')]))
pantalla('lapida',zona(248,136,358,306,[('agua_g0','agua_hoja_lapida')]))
# --- capas de imagen que se mecen: (grados, pivote x, pivote y, ms de ida, píxeles que se deshacen) o None si es fija
def mece(n,g,px,py,ms,baja=0):
    fin=lambda k:f'android:duration="{ms}" android:repeatCount="infinite" android:repeatMode="{k}"'
    t=f'\n  <translate android:fromYDelta="{-baja/4.1:.3f}%" android:toYDelta="{-baja/4.1:.3f}%" {fin("restart")}/>' if baja else ''
    open(f'{BASE}/anim/{n}.xml','w').write(f'<?xml version="1.0" encoding="utf-8"?>\n<set xmlns:android="http://schemas.android.com/apk/res/android" android:shareInterpolator="false">\n  <rotate android:fromDegrees="{-g}" android:toDegrees="{g}" android:pivotX="{px/3.8:.2f}%" android:pivotY="{py/4.1:.2f}%" android:interpolator="@android:anim/accelerate_decelerate_interpolator" {fin("reverse")}/>{t}\n</set>\n')
    open(f'{BASE}/anim/{n}_ya.xml','w').write(f'<?xml version="1.0" encoding="utf-8"?>\n<layoutAnimation xmlns:android="http://schemas.android.com/apk/res/android" android:delay="0" android:animation="@anim/{n}"/>\n')
MECE=dict(brota=[(2.2,190,124,2900),None],encima=[(2.4,133,90,2700),None],plantado=[(1.7,72,270,3100),(-1.7,308,270,3700),None],
          columpio=[(2.4,190,-8,2300,6)],rendida=[(1.4,190,68,3000),None,(1.4,190,68,3000)],sombra=[(1.3,262,420,4300,-4)])
for d,L in MECE.items():
    q=''
    for i,m in enumerate(L,1):
        an=''
        if m: mece(f'mece_{d}_{i}',*m);an=f' android:layoutAnimation="@anim/mece_{d}_{i}_ya"'
        q+=f'\n<FrameLayout android:layout_width="match_parent" android:layout_height="match_parent"{an}><ImageView android:id="@+id/capa_{i}" android:layout_width="match_parent" android:layout_height="match_parent" android:scaleType="fitXY" android:importantForAccessibility="no"/></FrameLayout>'
    pantalla(d,q)
os.makedirs(f'{BASE}/raw',exist_ok=True)
open(f'{BASE}/raw/agua_keep.xml','w').write('<?xml version="1.0" encoding="utf-8"?>\n<resources xmlns:tools="http://schemas.android.com/tools" tools:keep="@drawable/capa_*,@layout/agua_*"/>\n')
# recorte con las esquinas del widget (28 dp, como RADIO en PlantaWidget.tsx)
open(f'{BASE}/drawable/agua_marco.xml','w').write('<?xml version="1.0" encoding="utf-8"?>\n<shape xmlns:android="http://schemas.android.com/apk/res/android" android:shape="rectangle"><solid android:color="#00000000"/><corners android:radius="28dp"/></shape>\n')
