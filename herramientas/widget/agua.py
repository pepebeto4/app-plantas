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
def pantalla(n,*z): open(f'{BASE}/layout/agua_{n}.xml','w').write('<?xml version="1.0" encoding="utf-8"?>\n<!-- Generado por herramientas/widget/agua.py -->\n<FrameLayout xmlns:android="http://schemas.android.com/apk/res/android" android:layout_width="match_parent" android:layout_height="match_parent">\n<ImageView android:id="@+id/agua_imagen" android:layout_width="match_parent" android:layout_height="match_parent" android:scaleType="fitXY" android:importantForAccessibility="no"/>'+''.join(z)+'\n</FrameLayout>\n')
pantalla('esq',zona(0,160,380,216,[('agua_a0','agua_esq_atras'),('agua_b0','agua_esq_frente'),('agua_a1','agua_esq_linea')]),zona(210,180,370,390,[('agua_a2','agua_burbujas')]))
pantalla('esqs',zona(0,282,380,322,[('agua_a0','agua_esqs_atras'),('agua_b0','agua_esqs_frente'),('agua_a1','agua_esqs_linea')]))
pantalla('gota',zona(70,200,310,326,[('agua_g0','agua_gota_atras'),('agua_g1','agua_gota_frente')]))
pantalla('ultima',zona(160,266,220,330,[('agua_g0','agua_caida')]))
