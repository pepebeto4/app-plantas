import re
src=open('/home/claude/cuenta/g2.py').read();exec(src[:src.index('def main():')])
import numpy as np
from PIL import Image,ImageFilter,ImageDraw
from shapely.ops import voronoi_diagram
from shapely.geometry import MultiPoint
def poli(d,x=0,y=0,r=0,s=1,sx=None):
    n=[float(q) for q in re.findall(r'-?\d+\.?\d*',d.split('Z')[0])];p=[(n[i],n[i+1]) for i in range(0,len(n),2)];q=Polygon(bez(p,14)).buffer(0)
    return affinity.translate(affinity.rotate(affinity.scale(q,sx or s,s,origin=(0,0)),r,origin=(0,0)),x,y)
SL=dict(pot=SIL['pot'],peq=SIL['pot'],esp=SIL['esp'],mon=SIL['mon'],len=SIL['len'] if 'len' in SIL else 'M-13 0C-19 -38 -13 -78 0 -100C13 -78 19 -38 13 0Z')
def cobertura(k):
    L=dict(mon=[(110,330,-16,2.7),(330,150,30,1.6)],pot=[(120,300,-22,2.6),(330,205,26,1.75)],peq=[(96,170,-20,1.35),(290,196,18,1.6),(150,318,-8,1.5),(330,322,24,1.2)],esp=[(100,330,-22,2.5),(200,336,4,2.9),(296,330,30,2.4)],len=[(56,322,-8,2.4),(146,322,-2,3.0),(238,322,4,2.8),(326,322,10,2.2)],are=[])[k]
    u=[poli(SL[k],x,y,r,s,s*1.25 if k=='len' else None) for x,y,r,s in L]
    if k=='mon':
        o=[]
        for (x,y,r,s),q in zip(L,u):
            for h in[(24,-18,13,4.6,-24),(28,-37,13,5,-34),(24,-57,11.5,4.6,-44),(15,-75,8,3.6,-54)]:
                for sg in(1,-1):
                    e=affinity.rotate(affinity.scale(Point(sg*h[0],h[1]).buffer(1),h[2],h[3]),sg*h[4]);o.append(affinity.translate(affinity.rotate(affinity.scale(e,s,s,origin=(0,0)),r,origin=(0,0)),x,y))
        return unary_union(u).difference(unary_union(o))
    return unary_union(u)
# 1 CÉLULAS
def celulas(k,n,p,fr,sd):
    gr,hj,nu,fo,tx,bb,bt=p;rnd=random.Random(sd);D=glifo(n,190 if n=='2' else 182,20,284);N=D['p'];H_=cobertura(k);st=27
    pts=[(x*st+(st/2 if y%2 else 0)+rnd.uniform(-8,8),y*st*.9+rnd.uniform(-8,8)) for x in range(-1,16) for y in range(-1,15)]
    V=voronoi_diagram(MultiPoint(pts),envelope=box(-60,-60,450,460));a=P(FULL,gr);W_=[]
    for c in V.geoms:
        c=c.intersection(box(-30,-30,410,322))
        for reg,pal,kk in((c.intersection(N),nu,2),(c.difference(N).intersection(H_),hj,1),(c.difference(N).difference(H_),fo,0)):
            for q in getattr(reg,'geoms',[reg]):
                if q.geom_type!='Polygon' or q.area<26: continue
                q=q.buffer(-1.7).buffer(-3.2 if q.area>240 else -.6).buffer(3.2 if q.area>240 else .6)
                if q.is_empty: continue
                co=ramp(pal,rnd.random());a+=P(dp(q.simplify(.25)),co)
                if q.area>210 and q.geom_type=='Polygon':
                    z=q.representative_point();r=math.sqrt(q.area)*.13;a+=El(round(z.x+rnd.uniform(-2,2)),round(z.y+rnd.uniform(-2,2)),round(r*1.15,1),round(r,1),mix(co,gr,.42 if kk else .3))
    a+=P('M0 314H380V410H0Z',gr)
    return cierre('',a,k,n,fr,tx,bb,bt,f'Células de {NAME[k]} al microscopio que dibujan un {n}')
# 2 EDIFICIO isométrico
def edificio(k,n,p,fr,sd):
    b1,b2,fa,la,te,vo,vi,su,tx,bb,bt=p;rnd=random.Random(sd);HB=186;D=glifo(n,0,0,HB);q0=affinity.translate(D['p'],-D['x0'],0).buffer(-2).buffer(2);w=D['x1']-D['x0'];ox,oy=(150,124) if n=='2' else (176,120)
    iso=lambda x,y:(ox+x*.866,oy+y-x*.36);dv=(-62*.866,-62*.36)
    d=lg('a',[(0,b1),(1,b2)],(0,0,.4,1));a=P(FULL,'url(#a)')
    bx=[iso(-30,HB),iso(w+36,HB)];gd=[(bx[0][0]+26,bx[0][1]+20),(bx[1][0]+22,bx[1][1]+14),(bx[1][0]+dv[0]*1.75,bx[1][1]+dv[1]*1.75-4),(bx[0][0]+dv[0]*1.5,bx[0][1]+dv[1]*1.5)]
    pg=lambda L,c,e='':P('M'+'L'.join(f'{x:.1f} {y:.1f}' for x,y in L)+'Z',c,e)
    a+=pg([(x,y+12) for x,y in gd],mix(su,b2,.55))+pg(gd,su)
    fs=[]
    q=q0.simplify(.5)
    from shapely.geometry.polygon import orient
    q=orient(q)
    for ring in[q.exterior,*q.interiors]:
        c=list(ring.coords)
        for (x1,y1),(x2,y2) in zip(c,c[1:]):
            nx,ny=(y2-y1),-(x2-x1);L=math.hypot(nx,ny) or 1;nx/=L;ny/=L
            m=Point((x1+x2)/2+nx*.6,(y1+y2)/2+ny*.6)
            if q.contains(m): nx,ny=-nx,-ny
            vis=nx*-.866+ny*(-.36*0-.72)
            if vis<=0.01: continue
            A,B_=iso(x1,y1),iso(x2,y2);co=ramp([la,te],max(0,min(1,-ny)));fs.append((((A[0]+B_[0])*.866+(A[1]+B_[1])*.36),pg([A,B_,(B_[0]+dv[0],B_[1]+dv[1]),(A[0]+dv[0],A[1]+dv[1])],co,f'stroke="{co}" stroke-width=".8"')))
    a+=''.join(f for _,f in sorted(fs,key=lambda z:-z[0]))
    # plantas en la azotea y repisas (detrás de la fachada)
    if n=='2': sit=[(w*.5,1,.5)]
    else: sit=[(w*.74,0,.52)]
    def pl(x,y,s):
        X,Y=iso(x,y);X+=dv[0]*.5;Y+=dv[1]*.5;return G(round(X),round(Y),0,s,fig(k,hc[0]) )+''
    hc=[V1,V3]
    a+=f'<g>{"".join(pl(*z) for z in sit)}</g>'
    F_=lambda g:P(dp(affinity.affine_transform(g,[.866,0,-.36,1,ox,oy])),fa,'fill-rule="evenodd"')
    a+=F_(q0)
    if n=='2':
        X,Y=iso(w*.86,HB-.232*HB);a+=G(round(X+dv[0]*.3),round(Y+dv[1]*.3+3),0,.3,fig(k,hc[1]))
    wi=q0.buffer(-5.5);
    for r in range(9):
        for c in range(7):
            x=8+c*21;y=9+r*21;v=box(x,y,x+11.5,y+13)
            if wi.contains(v):
                on=rnd.random()<.36;z=affinity.affine_transform(v,[.866,0,-.36,1,ox,oy]);a+=P(dp(z),vo if on else vi)
                if on and rnd.random()<.75: X,Y=iso(x+5.7,y+13);a+=G(round(X,1),round(Y,1),0,.075,fig(k,(V2[1],V2[1],V2[1]),(V2[1],)*4) if k!='are' else El(0,-50,50,55,V2[1]))
    a+=P('M0 314H380V410H0Z',b2,'opacity="0"')
    return cierre(d,a,k,n,fr,tx,bb,bt,f'Edificio isométrico con forma de {n} y {NAME[k]} en la azotea')
# 3 AZULEJO
def azulejo(k,n,p,fr,sd):
    es,es2,az,az2,oc,ve,tx,bb,bt=p;d=lg('a',[(0,es),(1,es2)],(0,0,1,1))+lg('n',[(0,az2),(1,az)])+f'<filter id="w" x="-5%" y="-5%" width="110%" height="110%"><feTurbulence type="fractalNoise" baseFrequency=".022" numOctaves="1" seed="{sd}" result="t"/><feDisplacementMap in="SourceGraphic" in2="t" xChannelSelector="R" yChannelSelector="G" scale="6"/></filter>'
    D=glifo(n,190 if n=='2' else 184,66,186);a=P(FULL,'url(#a)');g=''
    g+=f'<rect x="15" y="15" width="350" height="292" rx="44" fill="none" stroke="{az}" stroke-width="7"/><rect x="26" y="26" width="328" height="270" rx="35" fill="none" stroke="{oc}" stroke-width="4"/>'
    c=(ve,mix(ve,az,.45),es);c2=(az2,az,es)
    ram=S('M190 290C120 292 58 270 52 200S58 90 88 58',az,4.5)
    P_=[(150,289,-50,.44,c),(112,283,150,.4,c2),(86,268,-66,.46,c2),(66,240,62,.42,c),(54,206,-62,.48,c),(51,170,48,.42,c2),(55,132,-42,.48,c2),(66,96,54,.4,c),(88,58,24,.52,c)]
    zz=dict(esp=1.25,mon=1.02,pot=1.02,peq=.95,len=1.05,are=.8)[k]
    ram+=''.join(hoja(k,cc,x,y,r,s*zz) for x,y,r,s,cc in P_)+Ci(74,268,5,oc)+Ci(42,186,5,oc)+Ci(76,76,5,oc)+Ci(132,292,5,oc)
    g+=ram+f'<g transform="translate(380 0) scale(-1 1)">{ram}</g>'
    g+=G(190,54,0,1,flor(es,mix(es2,az2,.25),oc,mix(oc,az,.3))) if 0 else ''.join(G(190,46,r,.3,FLR) for r in())
    g+=G(190,300,0,.36,P(FL,oc))+G(190,300,-52,.3,P(FL,az2))+G(190,300,52,.3,P(FL,az2))+G(190,20,180,.3,P(FL,oc))+G(190,20,128,.24,P(FL,az2))+G(190,20,232,.24,P(FL,az2))
    g+=f'<path d="{D["d"]}" fill="{oc}" transform="translate(5 5)" opacity=".9"/><path d="{D["d"]}" fill="url(#n)" stroke="{az}" stroke-width="4"/>'
    q=D['p'].buffer(-11);r=q.difference(affinity.translate(q,5,4));g+=f'<path d="{dp(r)}" fill="{es}" opacity=".55"/>'
    a+=f'<g filter="url(#w)">{g}</g>'
    # juntas entre las piezas y brillo del esmalte
    a+=R(188.5,0,3,410,mix(es2,az,.35),0,'opacity=".38"')+R(0,203.5,380,3,mix(es2,az,.35),0,'opacity=".38"')+R(191.5,0,1.5,410,'#FFFFFF',0,'opacity=".8"')+R(0,206.5,380,1.5,'#FFFFFF',0,'opacity=".8"')+P('M0 0H150L40 203H0Z','#FFFFFF','opacity=".22"')+P('M192 207H300L240 316H192Z','#FFFFFF','opacity=".16"')
    a+=P('M0 316H380V410H0Z','url(#a)')
    return cierre(d,a,k,n,fr,tx,bb,bt,f'Azulejo de número de casa con un {n} y hojas de {NAME[k]}')
FLR=''
# 4 PUNTO DE CRUZ
def cruz(k,n,p,fr,sd):
    te,te2,co_,pal,tx,bb,bt=p;C=9.5;nx,ny=40,34;D=glifo(n,190 if n=='2' else 186,28,238);S_=8
    im=Image.new('P',(nx*S_,ny*S_),0);dr=ImageDraw.Draw(im);f=S_/C
    def pint(g,i):
        for q in getattr(g,'geoms',[g]):
            if q.geom_type=='Polygon':
                dr.polygon([(x*f,y*f) for x,y in q.exterior.coords],fill=i)
                for h in q.interiors: dr.polygon([(x*f,y*f) for x,y in h.coords],fill=0)
    def lf(x,y,r,s,i,j):
        g=poli(SL[k],x,y,r,s,s*1.3 if k=='len' else None);pint(g,i);ax=LineString([(x,y),(x+100*s*math.sin(math.radians(r)),y-100*s*math.cos(math.radians(r)))]);h=ax.buffer(200,single_sided=True).intersection(g);pint(h,j)
        pint(LineString([(x,y),(x+82*s*math.sin(math.radians(r)),y-82*s*math.cos(math.radians(r)))]).buffer(4.2),5)
        if k=='mon':
            for u,v in((21,-26),(22,-56),(-21,-26),(-22,-56)):
                e=affinity.translate(affinity.rotate(affinity.scale(Point(u,v).buffer(1),8.5*s,3.4*s),(-1 if u>0 else 1)*30),0,0);cx=x+s*(u*math.cos(math.radians(r))-v*math.sin(math.radians(r)));cy=y+s*(u*math.sin(math.radians(r))+v*math.cos(math.radians(r)));e=affinity.translate(affinity.rotate(affinity.scale(Point(0,0).buffer(1),9.5*s,5*s),(-1 if u>0 else 1)*30+r,origin=(0,0)),cx,cy);pint(e,0)
    B_=dict(mon=[(96,316,-30,1.75),(322,300,26,1.6),(60,150,-24,1.05),(330,120,24,1.0)],pot=[(96,310,-34,1.7),(320,306,30,1.6),(58,140,-24,1.05),(332,116,22,1.0)],peq=[(70,304,-34,1.25),(312,304,30,1.25),(50,186,-30,1.0),(334,176,26,1.0),(92,82,-30,.75),(306,82,30,.75)],esp=[(70,318,-28,1.9),(130,318,-10,1.5),(256,318,10,1.5),(316,318,28,1.9)],len=[(44,318,-6,2.2),(100,318,-2,1.7),(286,318,3,1.8),(342,318,7,2.3)],are=[])[k]
    for i,z in enumerate(B_): lf(*z,1+(i%2)*2,2+(i%2)*2)
    if k=='esp':
        for x,y in((58,132),(322,132)): pint(poli('M0 0C26 -10 40 -46 0 -84C-40 -46 -26 -10 0 0Z',x,y,0,1.0),8);pint(box(x-4,y-54,x+4,y-16),9)
    pint(affinity.translate(D['p'],C,C*.9),7);pint(D['p'],6)
    A=np.array(im);a=P(FULL,te);cel={}
    for j in range(ny):
        for i in range(nx):
            b=A[j*S_:(j+1)*S_,i*S_:(i+1)*S_].ravel();v=np.bincount(b,minlength=10);m=int(v.argmax())
            if m==0 and v[1:].max()>S_*S_*.44: m=int(v[1:].argmax())+1
            if k=='len' and m in(1,2,3,4) and (j+[0,1,1,0][i%4])%3==0: m=5
            cel.setdefault(m,[]).append((i,j))
    hol=''.join(f'M{i*C:.1f} {j*C:.1f}h.01' for i in range(nx+1) for j in range(44));a+=S(hol,te2,2.6)
    for m,L in cel.items():
        if m==0: continue
        c=pal[m-1];x1=''.join(f'M{i*C+1.7:.1f} {j*C+C-1.7:.1f}l{C-3.4:.1f} {-(C-3.4):.1f}' for i,j in L if j<33);x2=''.join(f'M{i*C+1.7:.1f} {j*C+1.7:.1f}l{C-3.4:.1f} {C-3.4:.1f}' for i,j in L if j<33)
        a+=S(x1,mix(c,'#000000',.24),4.1)+S(x2,c,4.1)+S(x2,mix(c,'#FFFFFF',.35),1.1,'opacity=".7"')
    a+=P('M0 316H380V410H0Z',te)+S(''.join(f'M{i*19+6:.0f} 318h9' for i in range(20)),co_,3)
    return cierre('',a,k,n,fr,tx,bb,bt,f'Punto de cruz con un {n} y hojas de {NAME[k]}')
# 5 RELIEVE
def relieve(k,n,p,fr,sd):
    b1,b2,l1,hjc,cs,tx,bb,bt=p;W_,H2=420,360;D=glifo(n,190 if n=='2' else 184,48,240)
    def cam(g,bl):
        im=Image.new('L',(W_,H2),0);dr=ImageDraw.Draw(im)
        for q in getattr(g,'geoms',[g]):
            if q.geom_type!='Polygon': continue
            dr.polygon([(x+20,y+20) for x,y in q.exterior.coords],fill=255)
            for h in q.interiors: dr.polygon([(x+20,y+20) for x,y in h.coords],fill=0)
        return np.array(im.filter(ImageFilter.GaussianBlur(bl)))/255
    M1=cam(D['p'],2.2);M2=cam(cobertura(k) if k!='are' else Polygon(),2.6);d=lg('a',[(0,b1),(1,b2)]);a=P(FULL,'url(#a)');stp=8.2
    for i in range(41):
        y=10+i*stp;yy=int(min(H2-1,max(0,y+20)));xs=np.arange(-14,396,3);pts=[];ins=[];inh=[]
        for x in xs:
            u=M1[yy,int(min(W_-1,max(0,x+20)))];v=M2[yy,int(min(W_-1,max(0,x+20)))];h=19*u+10*v*(1-u);pts.append((x,y-h));ins.append(u>.5);inh.append(v>.5 and u<=.5)
        s='M'+'L'.join(f'{x:.0f} {q:.1f}' for x,q in pts);t_=i/40
        if y-0>330: break
        a+=P(s+f'L396 {y+30:.0f}L-14 {y+30:.0f}Z',ramp([b1,b2],y/410))+S(s,ramp(l1,t_),2.5)
        for fl_,cc,ww in((inh,hjc,3.6),(ins,cs,5)):
            seg=[];cur=[]
            for pt,u in zip(pts,fl_):
                if u: cur.append(pt)
                elif cur: seg.append(cur);cur=[]
            if cur: seg.append(cur)
            for g in seg:
                if len(g)>1: a+=S('M'+'L'.join(f'{x:.0f} {q:.1f}' for x,q in g),ramp(cc,t_),ww)
    a+=P('M0 318H380V410H0Z',ramp([b1,b2],.82))
    a+=lg and ''
    return cierre(d,a,k,n,fr,tx,bb,bt,f'Líneas que se levantan formando un {n} y hojas de {NAME[k]}')
# 6 RADIOGRAFÍA
def radio(k,n,p,fr,sd):
    b1,b2,lu,nu,tx,bb,bt=p;D=glifo(n,194 if n=='2' else 186,22,282);d=rg('a',[(0,b1),(1,b2)],'cx=".5" cy=".4" r=".8"')+blur('f',7)+blur('h',1)
    a=P(FULL,'url(#a)');SC_='style="mix-blend-mode:screen"'
    def placa(g,c,i,o1,o2,ev=''):
        nonlocal d
        d+=f'<clipPath id="c{i}"><path d="{dp(g)}" clip-rule="evenodd"/></clipPath>'
        return f'<g {SC_}><g clip-path="url(#c{i})"><path d="{dp(g)}" fill="{c}" opacity="{o1}" fill-rule="evenodd"/><path d="{dp(g.boundary.buffer(7))}" fill="{c}" opacity="{o2}" filter="url(#f)"/><path d="{dp(g.boundary.buffer(1.6))}" fill="{c}" opacity=".8" filter="url(#h)"/>{ev}</g></g>'
    LL=dict(mon=[(96,336,-20,2.7),(300,342,18,2.5),(330,150,36,1.5)],pot=[(100,322,-24,2.6),(300,330,20,2.3),(338,140,34,1.4)],esp=[(84,334,-24,2.6),(196,340,0,3.1),(304,334,26,2.6)],len=[(52,330,-8,2.4),(140,330,-3,3.1),(236,330,4,2.9),(328,330,10,2.3)],peq=[(96,170,-20,1.35),(290,196,18,1.6),(150,318,-8,1.5),(330,322,24,1.2)])[k]
    for i,(x,y,r,s) in enumerate(LL):
        g=poli(SL[k],x,y,r,s,s*1.3 if k=='len' else None);
        if k=='mon': g=g.difference(unary_union([affinity.translate(affinity.rotate(affinity.scale(affinity.rotate(affinity.scale(Point(sg*h[0],h[1]).buffer(1),h[2],h[3]),sg*h[4]),s,s,origin=(0,0)),r,origin=(0,0)),x,y) for h in[(24,-18,13,4.6,-24),(28,-37,13,5,-34),(24,-57,11.5,4.6,-44),(15,-75,8,3.6,-54)] for sg in(1,-1)]))
        ve=VEN.get(k,'M0 0V-94'+''.join(f'M-12 {-8-j*9}Q-6 {-13-j*9} 0 {-8-j*9}T12 {-8-j*9}' for j in range(8)))
        a+=placa(g,lu,i,.13,.5,f'<path d="{ve}" transform="translate({x} {y}) rotate({r}) scale({s*(1.3 if k=="len" else 1)} {s})" fill="none" stroke="{lu}" stroke-width="1.5" stroke-linecap="round" opacity=".75"/>')
    N=D['p'].buffer(-3).buffer(3)
    a+=placa(N,nu,9,.34,.75,f'<path d="{dp(N.buffer(-15).boundary.buffer(1))}" fill="{nu}" opacity=".45" filter="url(#h)"/>')
    a+=S('M22 22h16M22 22v16M358 22h-16M358 22v16',nu,3,'opacity=".7"')
    d+=lg('b',[(0,b2,0),(1,b2)],(0,.7,0,.79));a+=P(FULL,'url(#b)')
    return cierre(d,a,k,n,fr,tx,bb,bt,f'Radiografía de {NAME[k]} con un {n}')
# 7 DRON
def dron(k,n,p,fr,sd):
    cam_,cs,fl,ar,tx,bb,bt=p;rnd=random.Random(sd);D=glifo(n,190 if n=='2' else 184,34,250);N=D['p'].buffer(3);M=box(-30,-30,410,330)
    d='';a=P(FULL,cam_);X=[-60,46,150,252,336,440];Y=[-60,58,150,236,340]
    pt={(i,j):(X[i]+rnd.uniform(-20,20)+(j-2)*9,Y[j]+rnd.uniform(-16,16)-(i-2)*7) for i in range(6) for j in range(5)}
    def surcos(g,an,st,c,w,das=''):
        if g.is_empty: return ''
        c0=g.centroid;o=''
        for i in range(-60,61):
            l=affinity.rotate(LineString([(c0.x-420,c0.y+i*st),(c0.x+420,c0.y+i*st)]),an,origin=(c0.x,c0.y)).intersection(g);o+=dl(l)
        return S(o,c,w,das)
    for i in range(5):
        for j in range(4):
            q=Polygon([pt[i,j],pt[i+1,j],pt[i+1,j+1],pt[i,j+1]]).buffer(-4).buffer(-4).buffer(4).intersection(M).difference(N.buffer(6))
            if q.is_empty: continue
            c=cs[rnd.randrange(len(cs))];a+=P(dp(q),c);an=rnd.choice([12,-20,68,102,40,-52]);tt=rnd.random()
            a+=surcos(q.buffer(-3),an,7.5 if tt<.6 else 10,mix(c,'#1A2A10',.3) if tt<.6 else mix(c,'#FFFFFF',.42),3 if tt<.6 else 4)
    a+=P(dp(N),ar)
    sty=''
    I=N.buffer(-7);z=0
    for j in range(24):
        for i in range(34):
            x=20+i*12.5+(6 if j%2 else 0);y=30+j*11.2;pt_=affinity.rotate(Point(x,y),-12,origin=(190,160))
            if I.contains(pt_): z+=1;c=fl[(j)%len(fl)];sty+=El(round(pt_.x+1.6,1),round(pt_.y+2.4,1),5,4.6,'#000000','opacity=".22"')+G(round(pt_.x,1),round(pt_.y,1),(i*47+j*31)%90,1,El(0,0,6.2,3,c)+El(0,0,3,6.2,c)+Ci(0,0,1.9,mix(c,'#FFFFFF',.6)))
    a+=sty
    # árboles vistos desde arriba: rosetas de la planta en las lindes
    for x,y,s in((40,66,.3),(342,44,.34),(352,262,.3),(30,238,.34),(332,170,.24),(60,292,.22)):
        if N.distance(Point(x,y))<34: continue
        rr=''.join(hoja(k,(V2,V1)[u%2],0,0,u*360/7+x,1) for u in range(7));a+=El(x+6,y+9,s*98,s*92,'#000000','opacity=".25"')+G(x,y,0,s,rr)
    a+=P('M0 316H380V410H0Z',tx if 0 else bt)
    return cierre(d,a,k,n,fr,tx,bb,bt,f'Campos vistos desde un dron con un {n} sembrado, {NAME[k]}')
FN=[
('Celulas','Células · tu planta al microscopio',celulas,[('mon',('#1B0F3A',['#1E8F63','#3FC47C','#8FE38A'],['#FF6A5A','#FF9A3D','#FFC83D'],['#3A2A8C','#4F3BB8','#6A54D6'],'#EFE9FF','#FFC24A','#1B0F3A'),'A nivel celular.','Célula a célula.'),('pot',('#062A30',['#F2B632','#FFD45E','#FFE79A'],['#F0487A','#FF6E92','#FF9CA8'],['#0E5A5E','#14767A','#23989A'],'#E2FFFA','#FFD45E','#062A30'),'Lo veo pequeño.','Lo veo negro.'),('esp',('#3A0A22',['#2FA98C','#5CCFA6','#A8EBC2'],['#FFE9B0','#FFF3D0','#FFD98A'],['#8E1F4E','#B52E62','#D8487C'],'#FFECEF','#FFE9B0','#3A0A22'),'Prueba: positiva.','Caso confirmado.')]),
('Edificio','Bloque · un edificio isométrico con azotea',edificio,[('pot',('#FFD9A0','#FF9A6E','#F4552F','#8E1F3A','#FFB08A','#FFE27A','#B83222','#FFC48A','#5A1024','#8E1F3A','#FFE9D2'),'2º sin ascensor.','1º sin agua.'),('are',('#BFE6FF','#6FB4F2','#FFF4DC','#D9A66A','#FFFFFF','#FF8A4A','#3A6FB0','#A8D8F8','#0D2C5C','#0D2C5C','#E4F3FF'),'Ático con sed.','Se alquila. Seco.'),('esp',('#E2D2FF','#A98CF0','#5A3BC8','#2A1674','#C9B2FF','#FFD66A','#42279E','#C6B0FA','#22105E','#22105E','#F1E9FF'),'Vistas al grifo.','Vecina en apuros.')]),
('Azulejo','Azulejo · el número de casa, a la sevillana',azulejo,[('pot',('#FBF8EC','#E9EBE6','#173C9E','#3F74D8','#F2B02E','#3E9A5A','#14327E','#173C9E','#FFF6D8'),'Calle Sequía, 2.','Calle Sequía, 1.'),('mon',('#F6FAEC','#E0EEDD','#0F5A44','#2F9A70','#EFA02A','#2F6FC0','#0B4434','#0F5A44','#F3FBE0'),'De Triana. Seca.','Cerámica. Casi.'),('esp',('#FFF6EE','#F3E2DC','#6A1F5C','#A8488E','#F0A83A','#2F8F86','#52154A','#6A1F5C','#FFF0E0'),'Mi arma, agua.','Mi arma. Ya.')]),
('Cruz','Punto de cruz · bordado en tela',cruz,[('mon',('#F6EEDC','#DCCFB2','#D8432F',['#2F9A62','#1F7A4C','#58B870','#36965A','#DDF0B0','#E2402F','#8E1A22','#FFFFFF','#F2B02E'],'#6A1A18','#C5301F','#FFF6E4'),'Con mucha labor.','Pierdo el hilo.'),('esp',('#1E2A5E','#141D48','#FFD45E',['#3FB88A','#2A9474','#7ADFA6','#4CC08E','#E6FFD2','#FFD45E','#D9862A','#FFFFFF','#FF8A4A'],'#F3F0FF','#FFD45E','#1E2A5E'),'Hilando fino.','Último punto.'),('len',('#FBD9D6','#EDB9B8','#1F5A52',['#1F7A62','#155A4C','#2F9A74','#1F7A62','#F3D66A','#3A2A9C','#1C1262','#FFFFFF','#F2B02E'],'#3A1050','#3A2A9C','#FFF0EC'),'Hecho por abuela.','Abuela, agua.')]),
('Relieve','Relieve · solo líneas que se levantan',relieve,[('len',('#1A1048','#3A1466',['#3E2E92','#5A2F96','#7A3490'],['#3FD0A8','#2FA8B8','#4F8FE8'],['#FFE27A','#FFB04A','#FF8A5A'],'#FFEFF4','#FFC45C','#1A1048'),'En línea contigo.','Pierdo la línea.'),('pot',('#F7F4C8','#F2D98A',['#DDD9A0','#D9C27A','#CFA860'],['#2FA07E','#1F8A84','#17707E'],['#E8402F','#D42A4E','#B01E64'],'#4A1038','#B01E64','#FFF6D2'),'Se ve venir.','Ya está encima.'),('esp',('#06383A','#0A2440',['#0F5254','#124A5E','#163E66'],['#2FC0A0','#2F9EC0','#5A86E8'],['#E8FFB0','#B8F59A','#7FEBB0'],'#E4FFF6','#C8F79A','#06283A'),'Subidón. Seco.','Bajón.')]),
('Radio','Radiografía · la planta por dentro',radio,[('mon',('#123E7A','#040F2A','#5FB8FF','#FFFFFF','#E4F3FF','#A8DCFF','#040F2A'),'No hay agua rota.','Falta de riego.'),('esp',('#0F5A50','#021C1E','#4FE0B0','#F6FFE8','#E2FFF4','#A6F5D2','#021C1E'),'Por dentro, seca.','Diagnóstico: tú.'),('pot',('#6A1F6E','#1A0428','#FF7AC8','#FFF0DC','#FFE9F8','#FFB4E0','#1A0428'),'Respire. No beba.','Urgencias, gracias.')]),
('Dron','A vista de dron · el número está sembrado',dron,[('mon',('#E9D9A6',['#8FBF5A','#6FA84A','#B9CF6A','#D9C25A','#5A9A56'],['#F0406A','#FF7A8E'],'#5A2A34','#F4FBE0','#F6E27A','#1F4A2A'),'Desde aquí, sed.','Aterriza. Riega.'),('are',('#F3E3C8',['#E8A85A','#D98A4A','#F0C878','#C9743E','#E9B96A'],['#5B4AE0','#8A7AF5'],'#2A1A6E','#FFEEDC','#FFD08A','#5A2410'),'Zona de secano.','Sequía a la vista.'),('pot',('#CFE8E0',['#5FB8A8','#3F9A94','#8AD0B0','#2F7F86','#A8DCC0'],['#FFC93A','#FF9F2E'],'#7A3A0E','#E6FBF4','#FFD45E','#0E3F4A'),'Todo verde. Aún.','Falta un riego.')]),
]
def main(sel=None):
    os.makedirs('project3',exist_ok=True);bs={};order=[]
    loc="<style>@font-face{font-family:Gabarito;src:url(file:///home/claude/nuevos/node_modules/@fontsource-variable/gabarito/files/gabarito-latin-wght-normal.woff2);font-weight:400 900}body{margin:0}</style>"
    for j,(f,nm,fn,L) in enumerate(FN):
        ws=[]
        for i,(k,p,f2,f1) in enumerate(L): ws+=[fn(k,'2',p,f2,i*7+3),fn(k,'1',p,f1,i*7+4)]
        s,h=bd(f,nm,ws);open(f'x_{f}.html','w').write('<html><meta charset=utf-8>'+loc+'<body>'+re.search(r'</helmet>(.*?)</x-dc>',s,re.S).group(1));open(f'x_{f}.h','w').write(str(h))
        open(f'project3/{f}.dc.html','w').write(s);bs[f+'.dc.html']=dict(x=0,y=j*(h+130),w=PW,h=h,title=nm,page='otros');order.append(f+'.dc.html');print(f,len(s))
    return bs,order
if __name__=='__main__': main()
