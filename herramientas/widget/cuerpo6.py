from fontTools.ttLib import TTFont
from fontTools.varLib import instancer
from fontTools.pens.recordingPen import DecomposingRecordingPen
from shapely.geometry import Polygon,Point,LineString,box
from shapely.ops import unary_union
from shapely import affinity
_f=instancer.instantiateVariableFont(TTFont('/home/claude/nuevos/node_modules/@fontsource-variable/gabarito/files/gabarito-latin-wght-normal.woff2'),{'wght':900});_gs=_f.getGlyphSet();_cm=_f.getBestCmap()
def _rec(n):
    p=DecomposingRecordingPen(_gs);_gs[_cm[ord(n)]].draw(p);return p.value
def glifo(n,cx,top,h):
    v=_rec(n);pts=[q for _,a in v for q in a if q];xs=[q[0] for q in pts];ys=[q[1] for q in pts];k=h/(max(ys)-min(ys));mx=(min(xs)+max(xs))/2;Y=max(ys)
    T_=lambda q:(cx+(q[0]-mx)*k,top+(Y-q[1])*k);d='';rings=[];r_=[]
    for op,a in v:
        a=[T_(q) for q in a if q]
        if op=='moveTo': d+=f'M{a[0][0]:.1f} {a[0][1]:.1f}';r_=[a[0]]
        elif op=='lineTo': d+=f'L{a[0][0]:.1f} {a[0][1]:.1f}';r_.append(a[0])
        elif op=='qCurveTo':
            for i in range(len(a)-1):
                c=a[i];e=a[i+1] if i==len(a)-2 else ((a[i][0]+a[i+1][0])/2,(a[i][1]+a[i+1][1])/2);s=r_[-1]
                d+=f'Q{c[0]:.1f} {c[1]:.1f} {e[0]:.1f} {e[1]:.1f}'
                for t_ in(.25,.5,.75,1): r_.append(((1-t_)**2*s[0]+2*t_*(1-t_)*c[0]+t_*t_*e[0],(1-t_)**2*s[1]+2*t_*(1-t_)*c[1]+t_*t_*e[1]))
        elif op=='curveTo':
            c1,c2,e=a;s=r_[-1];d+=f'C{c1[0]:.1f} {c1[1]:.1f} {c2[0]:.1f} {c2[1]:.1f} {e[0]:.1f} {e[1]:.1f}'
            for t_ in(.2,.4,.6,.8,1): r_.append(tuple((1-t_)**3*s[j]+3*t_*(1-t_)**2*c1[j]+3*t_*t_*(1-t_)*c2[j]+t_**3*e[j] for j in(0,1)))
        elif op in('closePath','endPath'): d+='Z';rings.append(Polygon(r_).buffer(0))
    P_=rings[0]
    for q in rings[1:]: P_=P_.difference(q) if P_.contains(q.representative_point()) and P_.buffer(1).contains(q) else P_.union(q)
    holes=[]
    for g in getattr(P_,'geoms',[P_]): holes+=[Polygon(i) for i in g.interiors]
    x0,y0,x1,y1=P_.bounds
    return dict(d=d,p=P_,holes=sorted(holes,key=lambda q:q.centroid.y),x0=x0,y0=y0,x1=x1,y1=y1)
def cima(D,dy=5):
    s=D['p'].intersection(LineString([(0,D['y0']+dy),(380,D['y0']+dy)]));g=max(getattr(s,'geoms',[s]),key=lambda q:q.length);return g.centroid.x,g.length
CL=[('#D4F5DF','#84D6A6','#B8391E','#6E1B0B'),('#FFDCE6','#F99CB8','#1F6FA8','#0D4170'),('#FFF0B8','#FFC94A','#6A2BC2','#3E1280'),('#D6E6FF','#94B6F5','#D9502E','#8E2A0E'),('#E4D8FF','#B094FA','#0F7A6C','#07463E'),('#FFDCC2','#FF9F78','#1E6E8C','#0A3A52'),('#F1F6B8','#C7DE62','#C2255C','#7A0F36'),('#CFF2EE','#7FCFCB','#8A3BB8','#4E1772'),('#FFE3D6','#FFA58C','#2450B8','#122B70'),('#F7E3C2','#E8BE82','#B02A4A','#64102A'),('#F0D9FF','#CC9BF2','#C2500E','#6E2806'),('#DFF3C8','#A6D67A','#3B3FA8','#1C1E66')]
HT=[('#FF6A45','#D4144B','#FFE3E0','#FFB3BE','#5C0B26','#FFD95A'),('#23A58C','#0B5E5E','#FFD9C2','#FF9E7A','#063A3A','#FFD0B0'),('#6B4BD6','#33188E','#F5F0B0','#E8D24A','#1F0C5C','#F2E27A'),('#F58A3C','#B83A12','#FFF1CC','#FFD98A','#5A1A06','#FFE9A8'),('#3F7BE0','#1E2F9A','#FFD6E2','#FF9DBB','#121C60','#FFC9DA'),('#D0508E','#7A1A5A','#D8F5E4','#8FE0BC','#430A30','#C4F0D6')]
LT=[('#7A6A9A','#3E3260','#F3E6D8','#D9BFA8','#2A1F48','#F6E3C8'),('#A65A48','#5A241C','#F9E3C4','#E8BE8A','#3E120C','#FFE2B8'),('#4E7C82','#1F444C','#F4E6D0','#DDBE98','#0F2C34','#F7E6C8'),('#9A7A3A','#54400F','#FBEFD4','#E6CFA0','#382A06','#FFF0C8'),('#9A5070','#521E3A','#F8E2E0','#E3B4B4','#380E26','#FCE0D8'),('#5E7A4E','#2C4420','#F6EBCB','#DCC890','#1A2E10','#F8EDC6')]
NUM_=lambda D,e='':f'<path d="{D["d"]}" fill="url(#n)" fill-rule="nonzero" {e}/>'
def base(p,D): return lg('a',[(0,p[0]),(1,p[1])],(0,0,1,1))+lg('n',[(0,p[2]),(1,p[3])])
def txt(p,k,n,phrase): return t(28,288,phrase,33,p[3],wt=900)+t(29,364,f'{NAME[k]} · en {n} días',22,p[3],wt=700)
def txa(p,k,n):
    q='día queda' if n=='1' else 'días quedan';return t(28,278,f'{q} · {NAME[k]}',27,'#FFF6E8')+btn(p[5],p[4])
def fin(p,k,n,D,d,a,phrase,alt): return widget(d,a,txt(p,k,n,phrase) if phrase else txa(p,k,n),alt)
HD=lambda k,c:dict(esp=spath,mon=monst,pot=heart,peq=heart,len=snake,are=frond)[k](*c)
# A · BROTA
def brota(k,n,p,c,phrase):
    D=glifo(n,190,108,164 if phrase else 154);d=base(p,D);tx_,w=cima(D,6);s=dict(esp=.6,mon=.66,pot=.66,peq=.86,len=.58,are=.62)[k]
    a=P(FULL,'url(#a)')+G(tx_,D['y0']+16,0,s,fig(k,c))+NUM_(D)
    if k in('pot','peq'):
        z=.44 if k=='pot' else .34;b=D['x1']
        a+=S(f'M{tx_} {D["y0"]+4}C{tx_+30} {D["y0"]-14} {b+16} {D["y0"]-6} {b+12} {D["y0"]+42}S{b-6} {D["y0"]+96} {b+10} {D["y0"]+126}',c[1],4.5)+''.join(G(x,y,r_,z,heart(*c)) for x,y,r_ in((b+2,D['y0']+6,120),(b+12,D['y0']+44,210),(b+3,D['y0']+82,148),(b+10,D['y0']+124,186)))
        a+=G(tx_-12,D['y0']+4,212,z,heart(*c))
    elif k in('esp','mon'): a+=G(tx_-12,D['y0']+8,222,.42,HD(k,c))+G(tx_+14,D['y0']+8,146,.46,HD(k,c))
    elif k=='len': a+=G(tx_-6,D['y0']+16,-14,.5,snake(*c),.6)+G(tx_+12,D['y0']+16,10,.42,snake(*c),.55)+El(tx_+2,D['y0']+16,min(w/2,24),6,p[3])
    else: a+=palm(c[0],tx_,D['y0']+8,tx_-62,D['y0']+44,34,26,12,.1,3)+palm(c[0],tx_,D['y0']+8,tx_+64,D['y0']+48,-34,26,12,.1,3)
    return fin(p,k,n,D,d,a,phrase,f'{NAME[k]} brota de un {n}')
# B · PLANTADO
def plantado(k,n,p,c,phrase,seed):
    D=glifo(n,190,30,238);d=base(p,D);g=264;s=dict(esp=1.05,mon=1.12,pot=1.05,peq=1.3,len=1.2,are=1.12)[k];cd=(c[1],p[3] if k=='len' else c[1],c[0])
    cd=(c[1],c[1],c[0]) if k!='len' else (c[1],'#0B3B2E',c[2])
    s*=.92 if k!='are' else .78;a=P(FULL,'url(#a)')+G(D['x0']-22,g+6,-8,s,fig(k,cd))+G(D['x1']+24,g+6,8,s*1.08,fig(k,cd))+NUM_(D)
    s2=s*.5;a+=G(D['x0']-4,g+4,-6,s2,fig(k,c))+G(D['x1']+8,g+4,6,s2*1.2,fig(k,c))
    ink=p[3] if phrase else p[4]
    a+=P(f'M0 {g}C90 {g-8} 250 {g+7} {W} {g-3}V{H}H0Z',ink)
    if phrase: h=t(28,284,phrase,33,p[0],wt=900)+t(29,362,f'{NAME[k]} · en {n} días',22,p[0],wt=700)
    else: h=t(28,280,('día queda' if n=='1' else 'días quedan')+f' · {NAME[k]}',27,'#FFF6E8')+btn(p[5],p[4])
    return widget(d,a,h,f'Un {n} plantado entre {NAME[k]}')
def paso(D):
    if D['holes']: q=D['holes'][0].centroid;return q.x,q.y+4
    for yy in range(int(D['y0'])+120,int(D['y0'])+30,-4):   # el 4 abierto: hueco entre la diagonal y el palo
        g=sorted(getattr(D['p'].intersection(LineString([(0,yy),(380,yy)])),'geoms',[]),key=lambda q:q.bounds[0])
        if len(g)==2 and g[1].bounds[0]-g[0].bounds[2]>22: return (g[0].bounds[2]+g[1].bounds[0])/2,yy
    raise ValueError
# C · OJAL
def ojal(k,n,p,c,phrase,hi=0):
    D=glifo(n,176,38,224);d=base(p,D);hx,hy=paso(D);lc=''
    if k=='len' and n=='8': q_=D['holes'][1].centroid;hx,hy=q_.x,q_.y
    a=P(FULL,'url(#a)')+S(f'M-10 {hy+66}C40 {hy+80} {hx-60} {hy+30} {hx} {hy}',c[1],8)
    z=dict(esp=1.0,mon=.86,pot=.84,peq=.56,len=1.1,are=1)[k]
    if k=='len':
        a=P(FULL,'url(#a)');ux,uy=math.sin(math.radians(66)),-math.cos(math.radians(66));hoja=G(round(hx-ux*230,1),round(hy-uy*230,1),66,4.0,snake(*c),1.0)
        q4=[(hx-uy*300*t_+ux*u_,hy+ux*300*t_+uy*u_) for t_,u_ in((-1,0),(1,0),(1,500),(-1,500))];d+='<clipPath id="k"><path d="M'+'L'.join(f'{x_:.0f} {y_:.0f}' for x_,y_ in q4)+'Z"/></clipPath>'
        return fin(p,k,n,D,d,a+hoja+NUM_(D)+f'<g clip-path="url(#k)">{hoja}</g>',phrase,f'{NAME[k]} atraviesa un {n}')
    if k=='are': bk=palm(c[1],-20,hy+76,hx,hy+4,-22,52,16,.09,6)
    elif k=='len': bk=G(-16,hy+70,66,1.1,snake(c[1],'#0B3B2E',c[2]),1.1)+G(-6,hy+84,38,.9,snake(c[1],'#0B3B2E',c[2]),1.0)
    else: bk=G(34,hy+68,-28,z*.8,HD(k,(c[1],c[1],c[0])))+G(max(52,hx-54),hy+34,166,z*.7,HD(k,c))
    a+=bk+NUM_(D)
    ex,ey=max(D['x1']+22,hx+66),max(64,hy-54)
    if k=='are': a+=palm(c[0],hx,hy,366,max(26,hy-92),-18,60,17,.09,6)
    elif k=='len': a+=G(hx-3,hy+5,52,2.05,snake(*c),1.25)
    else:
        a+=S(f'M{hx} {hy}C{hx+22} {hy-26} {ex-34} {ey+16} {ex} {ey}',c[1],8)
        a+=G(ex-2,ey+1,46,z*1.12,HD(k,c))+G((hx+ex)/2+6,(hy+ey)/2+1,132,z*.8,HD(k,c))
        if k=='peq': a+=G(ex-24,ey+9,-14,.5,HD(k,c))+G(ex+4,ey+4,112,.5,HD(k,c))
        if k=='esp': a+=S(f'M{ex} {ey}C{ex+14} {ey-6} {ex+20} {ey-12} {ex+24} {ey-22}',c[1],5)
    return fin(p,k,n,D,d,a,phrase,f'{NAME[k]} pasa por el hueco de un {n}')
# D · FRONDOSO
def frondoso(k,n,p,c,phrase,seed):
    D=glifo(n,190,34,222);d=base(p,D);random.seed(seed);c2=(c[1],c[1],c[0]) if k!='len' else (c[1],'#0B3B2E',c[2])
    dk=tuple([c[1]]);und='#%02X%02X%02X'%tuple(int(int(c[1][i:i+2],16)*.62) for i in(1,3,5))
    d+=f'<g id="h1">{HD(k,c) if k!="are" else frond(*c,9)}</g><g id="h2">{HD(k,c2) if k!="are" else frond(*c2,9)}</g>'
    z,ds=dict(esp=(.4,17),mon=(.31,16.5),pot=(.33,18),peq=(.24,13.5),len=(.46,15),are=(.42,17))[k];pts=[];sh=D['p'].buffer(-4)
    for _ in range(9000):
        x,y=random.uniform(D['x0'],D['x1']),random.uniform(D['y0'],D['y1'])
        if sh.contains(Point(x,y)) and all((x-u)**2+(y-v)**2>ds*ds for u,v in pts): pts.append((x,y))
    pts.sort(key=lambda q:q[1] if k in('pot','peq') else q[1]);a=P(FULL,'url(#a)')+f'<path d="{D["d"]}" fill="{und}"/>'
    for i,(x,y) in enumerate(pts):
        r_=random.uniform(130,230) if k in('pot','peq') else random.uniform(-26,26) if k=='len' else random.uniform(-70,70)
        off=z*42;ra=math.radians(r_);x-=math.sin(ra)*off;y+=math.cos(ra)*off;s=z*random.uniform(.88,1.12)
        a+=f'<use href="#h{1 if random.random()<.62 else 2}" transform="translate({x:.1f} {y:.1f}) rotate({r_:.0f}) scale({s:.2f})"/>'
    if k=='esp':
        for x,y in random.sample(pts,4): a+=G(x,y+20,random.uniform(-16,16),.42,flor('#FFFFFF','#E3EEDC','#F5C33B','#D79A1C'))
    return fin(p,k,n,D,d,a,phrase,f'Un {n} hecho de hojas de {NAME[k]}')
# E · ESPIRAL
def espiral(k,n,p,c,phrase,m=1):
    D=glifo(n,190,36 if phrase else 32,224 if phrase else 216);d=base(p,D);L_,R_=D['x0']-16,D['x1']+16;v=3;st_=224/v;back='';front='';lf=[]
    y=D['y1']+2;X=lambda x:x if m==1 else 380-x
    z=dict(pot=.6,peq=.42,mon=.6)[k];fn=HD(k,c)
    def cv(x1,y1,cx1,cy1,cx2,cy2,x2,y2): return S(f'M{X(x1):.0f} {y1:.0f}C{X(cx1):.0f} {cy1:.0f} {X(cx2):.0f} {cy2:.0f} {X(x2):.0f} {y2:.0f}',c[1],7)
    if m!=1: L_,R_=380-R_,380-L_
    front+=cv(-12,y+6,L_-20,y+16,L_-10,y-6,L_,y-14);y-=14
    for i in range(v):
        dy=st_*.42
        front+=cv(L_,y,L_+20,y-24,R_-30,y-dy+14,R_,y-dy)
        lf+=[(L_,y,-64,z),(R_,y-dy,74,z)]+([(L_+(R_-L_)*.5,y-dy*.62-6,(158 if i else 24),z*.66)] if i!=1 else [])
        y2=y-dy
        if i<v-1:
            y3=y2-st_*.58;back+=cv(R_,y2,R_+22,y2-20,L_-24,y3+30,L_,y3);y=y3
        else: front+=cv(R_,y2,R_+26,y2-16,R_+30,y2-24,R_+44,y2-26);lf.append((R_+40,y2-25,60,z*.9))
    a=P(FULL,'url(#a)')+back+NUM_(D)+front+''.join(G(round(X(x),1),round(yy,1),r_*m,s,fn) for x,yy,r_,s in lf)
    return fin(p,k,n,D,d,a,phrase,f'{NAME[k]} enrollada en un {n}')
# F · COLUMPIO
def columpio(k,n,p,c,phrase,rot):
    D=glifo(n,190,92,170);d=base(p,D);z=.4 if k=='pot' else .33
    A=[(D['x0']+18,D['y0']+(30 if n in'3698' else 14)),(D['x1']-18,D['y0']+(30 if n in'36984' else 14))]
    if n=='4': A[0]=(D['x0']+66,D['y0']+20)
    R_=lambda x,y:(190+(x-190)*math.cos(math.radians(rot))-(y-177)*math.sin(math.radians(rot)),177+(x-190)*math.sin(math.radians(rot))+(y-177)*math.cos(math.radians(rot)))
    A=[R_(*q) for q in A];back=front=''
    for j,(x,y) in enumerate(A):
        top=x+(-44 if j==0 else 44)
        back+=S(f'M{x} {y}C{x+12} {y+26} {x+22} {y-30} {top+10} -10',c[1],5)
        front+=S(f'M{top} -10C{top-4} 40 {x-14} {y-40} {x} {y}',c[1],6)
        for i in range(4):
            tt=.12+i*.25;px_=top+(x-top)*tt;py=-10+(y+10)*tt;front+=G(px_,py,(128 if (i+j)%2 else 232),z,heart(*(c if i%2 else (c[1],c[1],c[0]))))
        front+=G(x,y,150 if j else 210,z*.95,heart(*c))
    a=P(FULL,'url(#a)')+back+f'<g transform="rotate({rot} 190 177)">{NUM_(D)}</g>'+front
    return fin(p,k,n,D,d,a,phrase,f'Un {n} colgado de lianas de {NAME[k]}')
# G · RENDIDA (tarde)
def rendida(k,n,p,phrase):
    D=glifo(n,190,56,186);d=base(p,D);c=YEL;tx_,w=cima(D,6);y=D['y0']+10;a=P(FULL,'url(#a)');f=HD(k,c) if k!='are' else '';st_=c[2]
    if k=='are':
        a+=NUM_(D)+''.join(palm(c[i%2],tx_,y,tx_+dx,y+dy,bd,30,13,.1,4) for i,(dx,dy,bd) in enumerate(((-96,62,54),(98,66,-54),(-52,106,60),(56,112,-60),(-10,92,14))))
    elif k=='len':
        a+=G(tx_-4,y+6,-112,1.25,snake(*c),.95)+G(tx_+4,y+6,108,1.3,snake(*c),.95)+NUM_(D)+G(tx_-6,y+4,-146,1.12,snake(*c),.95)+G(tx_+8,y+4,150,1.05,snake(*c),.95)+G(tx_,y+6,-34,.62,snake(*c),.9)
    else:
        z=dict(esp=.74,mon=.66,pot=.7,peq=.54)[k];E=[(-100,48,186),(102,54,174)]
        a+=S(f'M{tx_} {y}C{tx_-20} {y-54} {tx_-98} {y-46} {tx_-100} {y+48}M{tx_} {y}C{tx_+20} {y-52} {tx_+100} {y-44} {tx_+102} {y+54}',st_,5)+NUM_(D)
        a+=S(f'M{tx_} {y}C{tx_-10} {y-30} {tx_-34} {y-22} {tx_-34} {y+20}M{tx_} {y}C{tx_+12} {y-32} {tx_+38} {y-20} {tx_+36} {y+34}',st_,5)
        a+=G(tx_-34,y+16,190,z*.68,f,z*.55)+(G(tx_+36,y+30,172,z*.68,f,z*.55) if k!='esp' else '')+''.join(G(tx_+dx,y+dy-4,r_,z,f,z*.82) for dx,dy,r_ in (E if k!='esp' else E[:1]))
        if k=='esp': a+=G(tx_+36,y+30,172,.5,f,.42)+G(tx_+102,y+48,174,.84,flor('#F6E9D2','#DCC7A2','#C08A2E','#99691C'))
    h=t(28,254,f'{D_(n)} · {NAME[k]}',26,'#FFF3DF')+t(29,286,phrase,21,'#FFF3DF',wt=600)+btn(p[5],p[4])
    return widget(d,a,h,f'{NAME[k]} marchita colgando de un {n}')
D_=D
C3=lambda i:LIVE[i%4]
F6=[]
x=[('mon','5','Cinco días.<br>Más agujeros.'),('esp','4','Cuatro días<br>sin dramas.'),('pot','6','Seis días.<br>Ni me busques.'),('len','9','Nueve días.<br>Porque insistes.'),('are','4','Cuatro días<br>de hamaca.'),('peq','3','Tres días.<br>Soy bajito.'),
('are','1',0),('pot','2',0),('mon','1',0),('esp','2',0),('peq','1',0),('len','2',0)]
F6.append(('NumBrota','Brota · la cifra es la maceta',[brota(k,n,CL[i] if q else HT[i-6],C3(i),q) for i,(k,n,q) in enumerate(x)]))
x=[('len','8','Ocho días.<br>Qué pesado.'),('are','3','Faltan tres.<br>Cuenta cocos.'),('esp','5','Cinco días<br>de tregua.'),('pot','4','Cuatro días.<br>Vete al cine.'),('mon','6','Seis días.<br>Haz tu vida.'),('peq','5','Cinco días.<br>Lo tengo apuntado.'),
('esp','1',0),('mon','2',0),('len','1',0),('are','2',0),('pot','1',0),('peq','2',0)]
F6.append(('NumPlantado','Plantado · la cifra entre las plantas',[plantado(k,n,CL[(i+3)%12] if q else HT[(i-4)%6],C3(i+1),q,i) for i,(k,n,q) in enumerate(x)]))
x=[('mon','6','Por el ojo<br>de la aguja.'),('pot','4','Se cuela<br>sin entrada.'),('len','9','Nueve vidas.<br>Digo, días.'),('esp','4','Paso por aquí<br>y saludo.'),('are','6','Aquí hay<br>corriente.'),('peq','6','Atajo<br>encontrado.'),
('len','8','Visto tumbado,<br>infinito.'),('pot','6','Con permiso.<br>O sin él.'),('are','4','Salida<br>de emergencia.'),('mon','4','Agujero ajeno.<br>Me gusta.'),('esp','6','Entrada<br>triunfal.'),('peq','4','Quepo.<br>Por poco.')]
F6.append(('NumOjal','Ojal · la planta pasa por el hueco',[ojal(k,n,CL[(i+6)%12],C3(i+(i//6)),q) for i,(k,n,q) in enumerate(x)]))
x=[('pot','5','Cinco días<br>de barra libre.'),('mon','4','Número<br>de temporada.'),('esp','3','Tres días.<br>Recién podado.'),('are','5','Despeinado<br>a propósito.'),('len','7','Siete días.<br>Ni me inmuto.'),('peq','4','Muchas hojas.<br>Pocas prisas.'),
('peq','5','Cinco.<br>Choca esa hoja.'),('len','9','Cuenta larga.<br>Lengua corta.'),('pot','3','Un tres<br>muy suyo.'),('mon','6','Selva<br>con cifra.'),('esp','5','Ecológico<br>y orgulloso.'),('are','3','Tres días.<br>Sopla brisa.')]
F6.append(('NumFrondoso','Frondoso · la cifra está hecha de hojas',[frondoso(k,n,CL[[1,2,8,5,10,4,9,7,2,3,5,1][i]],C3(i),q,i+5) for i,(k,n,q) in enumerate(x)]))
x=[('pot','5','Cinco días<br>de abrazo.'),('mon','4','Subo al cuatro<br>por deporte.'),('peq','3','Tres vueltas<br>y sin marearme.'),('pot','7','Siete días.<br>Ya me soltaré.'),('mon','6','Seis días.<br>Estoy liada.'),('peq','4','Lo tengo<br>atado.'),
('pot','1',0),('mon','2',0),('peq','1',0),('pot','2',0),('mon','1',0),('peq','2',0)]
F6.append(('NumEspiral','Espiral · solo las que trepan',[espiral(k,n,CL[(i+9)%12] if q else HT[(i-5)%6],C3(i+2),q,1 if i%2==0 else -1) for i,(k,n,q) in enumerate(x)]))
x=[('pot','3','Tres días<br>en el aire.'),('peq','4','Cuatro días.<br>Empújame.'),('pot','5','Cinco días.<br>Sin bajarme.'),('peq','6','Se mece.<br>No se riega.'),('pot','4','Días colgados.<br>Como tú.'),('peq','3','Que no cunda<br>el pánico.')]
F6.append(('NumColumpio','Columpio · solo los potos',[columpio(k,n,CL[(i*2+1)%12],C3(i),q,[-6,5,-4,6,5,-6][i]) for i,(k,n,q) in enumerate(x)]))
x=[('pot','3','Yo también sé contar.'),('esp','2','Cada día, más dramática.'),('mon','4','El número crece. Yo no.'),('are','1','Bonita cifra. Riega.'),('len','7','Récord personal. Tuyo.'),('peq','2','Suma y sigue.'),
('are','5','Me pesa hasta el número.'),('len','3','Vas sumando. Yo, restando.'),('peq','1','Un día más y escribo.'),('pot','6','Cuenta conmigo. O no.'),('mon','2','Esto no es un adorno.'),('esp','4','Me agarro a lo que hay.')]
F6.append(('NumRendida','Rendida · con retraso',[rendida(k,n,LT[i] if i<6 else HT[[1,2,4,5,0,3][i-6]],q) for i,(k,n,q) in enumerate(x)]))
def main():
    loc="<style>@font-face{font-family:Gabarito;src:url(file:///home/claude/nuevos/node_modules/@fontsource-variable/gabarito/files/gabarito-latin-wght-normal.woff2);font-weight:400 900}body{margin:0}</style>"
    cv=json.load(open('live_canvas6.json'));cv['pages']=[p for p in cv['pages'] if p['id']!='numeros']+[{'id':'numeros','name':'Números'}];cv['launch']={'view':'canvas','page':'numeros'};y=0;tot=0
    for f,title,ws in F6:
        s,h=bd(f,title,ws);open(f'p6/{f}.dc.html','w').write(s);tot+=len(ws)
        open(f'v_{f}.html','w').write('<html><meta charset=utf-8>'+loc+'<body>'+re.search(r'</helmet>(.*?)</x-dc>',s,re.S).group(1));open(f'v_{f}.h','w').write(str(h))
        cv['boards'][f+'.dc.html']={'x':0,'y':y,'w':PW,'h':h,'title':title,'page':'numeros'};cv['order'].append(f+'.dc.html');y+=h+120
    json.dump(cv,open('p6/canvas.json','w'),ensure_ascii=False);print(tot,len(F6))
main()
