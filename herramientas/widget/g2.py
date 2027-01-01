exec(open('/home/claude/cuenta/base.py').read())
def mix(a,b,t):
    f=lambda c:[int(c[i:i+2],16) for i in(1,3,5)];x,y=f(a),f(b);return '#%02X%02X%02X'%tuple(round(p+(q-p)*t) for p,q in zip(x,y))
def ramp(cs,t):
    t=max(0,min(.9999,t))*(len(cs)-1);i=int(t);return mix(cs[i],cs[i+1],t-i)
def bez(p,n=26):
    o=[p[0]]
    for i in range(0,len(p)-1,3):
        a,b,c,d=p[i:i+4];o+=[((1-t)**3*a[0]+3*t*(1-t)**2*b[0]+3*t*t*(1-t)*c[0]+t**3*d[0],(1-t)**3*a[1]+3*t*(1-t)**2*b[1]+3*t*t*(1-t)*c[1]+t**3*d[1]) for t in[(j+1)/n for j in range(n)]]
    return o
# trazo central de la cifra en caja 1×1 (de arriba abajo)
C2=bez([(.05,.30),(.05,.10),(.24,0),(.50,0),(.80,0),(.97,.15),(.97,.34),(.97,.56),(.62,.70),(.05,1.0)])+[(.05+.95*j/12,1.0) for j in range(1,13)]
C1=[(.12+.46*j/10,.24-.24*(j/10)**1.15) for j in range(11)]+[(.58,j/26) for j in range(1,27)]
def eje(n,x,y,w,h): return LineString([(x+a*w,y+b*h) for a,b in(C2 if n=='2' else C1)])
def ang(l,d):
    a=l.interpolate(max(0,d-1.5));b=l.interpolate(min(l.length,d+1.5));return math.degrees(math.atan2(b.y-a.y,b.x-a.x))
def som(i,dx,dy,s,o,c='#000'): return f'<filter id="{i}" x="-20%" y="-20%" width="140%" height="140%"><feDropShadow dx="{dx}" dy="{dy}" stdDeviation="{s}" flood-color="{c}" flood-opacity="{o}"/></filter>'
def cierre(d,a,k,n,fr,tx,bb,bt,alt):
    q=f'{NAME[k]} · '+('1 día' if n=='1' else '2 días')
    h=t(26,329,fr,25,tx,'letter-spacing:-.015em;white-space:nowrap;',wt=900)+t(26,360,q,19,tx,'white-space:nowrap;',wt=600)+B(236,326,122,60,bb,bt,24)
    return widget(d,a,h,f'{alt}. {q}')
HF=dict(esp=spath,mon=monst,pot=heart,peq=heart,len=snake)
def hoja(k,c,x,y,r,s,sx=None):
    if k=='are': return G(x,y,r,1,palm(c[0],0,0,8*s,-120*s,10*s,38*s,15,.095,4.2*s))
    return G(x,y,r,s,HF[k](*c),sx)
# 1 CAÑÓN: papel recortado en capas; el fondo es la luz
def canon(k,n,p,fr,sd):
    luz,cs,hc,tx,bb,bt=p;D=glifo(n,190,56,206);P0=D['p'];rnd=random.Random(sd);N=6
    d=lg('a',[(0,luz[0]),(1,luz[1])])+som('s',0,5,5,.42,'#0A0520');a=P(FULL,'url(#a)')
    def capa(i):
        q=P0.buffer(i*10.5+(0 if i==0 else 1),quad_segs=12)
        if i:
            w=[Point(q.exterior.interpolate(u/14,normalized=True)).buffer(rnd.uniform(4,10)) for u in range(14)]
            q=unary_union([q,*w]).buffer(6).buffer(-6)
            q=Polygon(q.exterior) if i>2 else q
        return q
    x0,y0,x1,y1=P0.bounds
    for i in range(N):
        q=capa(i);co=ramp(cs,i/(N-1))
        g=P('M-30 -30H410V440H-30Z'+dp(q),co,'fill-rule="evenodd"')
        a+=f'<g filter="url(#s)">{g}</g>'
        if i in(1,3,4):
            L=[]
            m={1:3,3:4,4:5}[i];ring=q.exterior
            for u in range(m):
                f=(u+rnd.uniform(.1,.7))/m;pt=ring.interpolate(f,normalized=True);cx,cy=190,160
                if pt.y>292: continue
                r=math.degrees(math.atan2(cx-pt.x,-(cy-pt.y)))+rnd.uniform(-28,28);z=rnd.uniform(.42,.58)*(.8 if k=='len' else 1)
                bx=pt.x-(cx-pt.x)*.16;by=pt.y-(cy-pt.y)*.16
                L.append(hoja(k,hc[(u+i)%2],bx,by,r,z if i>1 else z*.62))
            a+=f'<g filter="url(#s)">{"".join(L)}</g>'
    a+=R(0,300,380,110,cs[-1],0,f'opacity="0"')
    return cierre(d,a,k,n,fr,tx,bb,bt,f'{n} recortado en capas de papel con hojas de {NAME[k]}')
# 2 NERVIO: la hoja llena el widget y su nervio dibuja la cifra
def nervio(k,n,p,fr,sd):
    g1,g2,g3,nv,tx,bb,bt=p;l=eje(n,92 if n=='2' else 112,46,196,224);d=lg('a',[(0,g1),(1,g2)],(0,0,1,1))+rg('r',[(0,g3,.95),(1,g3,0)],'cx=".5" cy=".42" r=".62"')+lg('b',[(0,g2,0),(1,g2)],(0,.62,0,.8))
    a=P(FULL,'url(#a)')+P(FULL,'url(#r)');st=17;m=int(l.length/st);fr_=box(-40,-40,420,450);bands='';vs=''
    for sg in(-1,1):
        prev=None
        for i in range(m+1):
            z=min(l.length-.5,i*st+4);pt=l.interpolate(z);an=ang(l,z)+180
            pts=[(pt.x,pt.y)];x,y=pt.x,pt.y;b=an+sg*62
            for j in range(44):
                b-=sg*.75;x+=7*math.cos(math.radians(b));y+=7*math.sin(math.radians(b));
                if j>2 and l.distance(Point(x,y))<4+j*.9 and j<999: 
                    if l.distance(Point(x,y))<9: break
                pts.append((x,y))
                if not -30<x<410 or not -30<y<440: break
            if prev and i%2:
                q=Polygon(prev+pts[::-1]).buffer(0)
                if q.area<26000: bands+=P(dp(q),g3,'opacity=".34"')
            prev=pts;vs+=S('M'+'L'.join(f'{u:.1f} {v:.1f}' for u,v in pts),nv,2.1,'opacity=".62"')
    a+=bands+vs
    if k=='mon':
        rnd=random.Random(sd);hs=[]
        for _ in range(400):
            z=rnd.uniform(10,l.length-10);pt=l.interpolate(z);sg=rnd.choice((-1,1));an=ang(l,z)+180+sg*52;u=rnd.uniform(62,120);x=pt.x+u*math.cos(math.radians(an));y=pt.y+u*math.sin(math.radians(an))
            e=affinity.rotate(affinity.scale(Point(x,y).buffer(1),rnd.uniform(19,27),rnd.uniform(8,11)),an)
            if l.distance(e)>26 and all(e.distance(h)>12 for h in hs) and y<300 and -10<x<390: hs.append(e)
        a+=''.join(P(dp(e),tx if False else mix(g2,'#000000',.55)) for e in hs)
    pa=list(l.coords);W0=30;pol=[]
    for s_ in(1,-1):
        side=[]
        for i in range(61):
            z=l.length*i/60;pt=l.interpolate(z);an=math.radians(ang(l,z)+90);w=(9+ (W0-9)*min(1,(z/l.length)*2.2+.25))/2
            side.append((pt.x+s_*w*math.cos(an),pt.y+s_*w*math.sin(an)))
        pol.append(side)
    q=unary_union([Polygon(pol[0]+pol[1][::-1]).buffer(0),*[Point(l.interpolate(l.length*i/60)).buffer((9+(W0-9)*min(1,(i/60)*2.2+.25))/2) for i in range(61)]])
    d+=som('s',0,5,5,.4,mix(g2,'#000000',.7))
    a+=f'<g filter="url(#s)">{P(dp(q),nv)}</g>'+P('M0 240H380V410H0Z','url(#b)')+(P(dp(q.intersection(box(0,240,380,300))),nv))
    return cierre(d,a,k,n,fr,tx,bb,bt,f'Hoja de {NAME[k]} cuyo nervio dibuja un {n}')
# 3 TALLO: la planta crece en forma de cifra
def tallo(k,n,p,fr,sd):
    b1,b2,su,tl,hc,tx,bb,bt=p;l=eje(n,98 if n=='2' else 110,58,184,226);d=lg('a',[(0,b1),(1,b2)],(0,0,.6,1))+som('s',0,6,6,.3,mix(b2,'#000000',.7))
    a=P(FULL,'url(#a)')+Ci(196,160,142,su,'opacity=".5"')
    L=l.length;back='';front='';rnd=random.Random(sd);m=9 if n=='2' else 7
    for i in range(m):
        z=L*(.06+.86*i/(m-1));pt=l.interpolate(z);sg=1 if i%2 else -1
        an=ang(l,z)+180+90+sg*52
        if n=='2' and pt.y>270: an=-24 if sg<0 else 20
        s=(.74+.26*math.sin(math.pi*(i+1)/(m+1)))*dict(esp=.98,mon=.86,pot=.86,peq=.7,len=.8,are=.66)[k]
        back+=hoja(k,hc[i%2],pt.x,pt.y,an,s)
    a+=f'<g filter="url(#s)">{back}</g>'
    pol=unary_union([Point(l.interpolate(L*i/90)).buffer(8+7*(i/90)) for i in range(91)])
    a+=f'<g filter="url(#s)">{P(dp(pol.buffer(1).buffer(-1)),tl)}</g>'
    q=l.interpolate(0)
    a+=G(q.x,q.y,ang(l,0)-90,1,flor('#FFFFFF','#E6EFE0','#F7C53D','#D79A1C')) if k=='esp' else hoja(k,hc[0],q.x,q.y,ang(l,0)-90+(0 if n=='2' else -14),.6*dict(mon=1,pot=1,peq=.9,len=1,are=.8)[k])
    return cierre(d,a,k,n,fr,tx,bb,bt,f'{NAME[k]} creciendo en forma de {n}')
# 4 ROCÍO: la cifra es agua sobre la hoja
def rocio(k,n,p,fr,sd):
    g1,g2,g3,vn,tx,bb,bt=p;D=glifo(n,190,48,232);q=D['p'].buffer(-15).buffer(24,quad_segs=14).buffer(-4);rnd=random.Random(sd)
    d=lg('a',[(0,g1),(1,g2)],(0,0,1,1))+lg('v',[(0,g3,.0),(1,g3,.75)],(0,0,1,1))
    a=P(FULL,'url(#a)')
    # hoja macro: nervio diagonal y laterales
    a+=P('M-20 330C90 250 240 120 330 -20H-20Z',g3,'opacity=".28"')
    for i in range(12):
        u=i/11;x=-10+u*335;y=330-u*340+18*math.sin(u*3)
        a+=S(f'M{x:.0f} {y:.0f}Q{x-20:.0f} {y-100:.0f} {x-120:.0f} {y-150:.0f}',vn,2.4,'opacity=".4"')+S(f'M{x:.0f} {y:.0f}Q{x+105:.0f} {y+8:.0f} {x+170:.0f} {y+92:.0f}',vn,2.4,'opacity=".4"')
    a+=S('M-20 336C90 254 240 120 330 -20',vn,7,'opacity=".75"')
    G_=[q]
    for _ in range(500):
        r=rnd.choice([3,4,5,6,8,11,14]) if n=='2' else rnd.choice([3,4,5,6]);c=Point(rnd.uniform(14,366),rnd.uniform(16,304)).buffer(r);
        if all(c.distance(z)>7 for z in G_) and len(G_)<(20 if n=='2' else 15): G_.append(affinity.scale(c,1,rnd.uniform(.9,1.12)))
    U=unary_union(G_);pa=dp(U)
    d+=f'<clipPath id="g"><path d="{pa}" clip-rule="evenodd"/></clipPath>'+f'<filter id="f" x="-10%" y="-10%" width="120%" height="120%"><feGaussianBlur stdDeviation="7"/></filter><filter id="h" x="-10%" y="-10%" width="120%" height="120%"><feGaussianBlur stdDeviation="3.2"/></filter><filter id="m" x="-10%" y="-10%" width="120%" height="120%"><feGaussianBlur stdDeviation="1.1"/></filter>'
    dk=mix(g2,'#000000',.62);full=box(-60,-60,440,470)
    a+=f'<path d="{dp(affinity.translate(U,7,10))}" fill="{dk}" fill-rule="evenodd" opacity=".55" filter="url(#h)"/>'
    a+=f'<g clip-path="url(#g)">{P(FULL,g3,"opacity=.55".replace("=.55","=\'.5\'"))}<path d="{dp(full.difference(affinity.translate(U,9,11)))}" fill="{dk}" fill-rule="evenodd" opacity=".8" filter="url(#f)"/><path d="{dp(full.difference(affinity.translate(U,-7,-9)))}" fill="#FFFFFF" fill-rule="evenodd" opacity=".85" filter="url(#f)"/><path d="{dp(U.boundary.buffer(1.3))}" fill="#FFFFFF" opacity=".5"/></g>'
    # brillos: arcos en el borde superior izquierdo
    for g in getattr(U,'geoms',[U]):
        r=g.buffer(-min(7,math.sqrt(g.area)*.16))
        if r.is_empty: continue
        hi=r.difference(affinity.translate(r,min(5,math.sqrt(g.area)*.1),min(6,math.sqrt(g.area)*.12)))
        a+=f'<path d="{dp(hi)}" fill="#FFFFFF" opacity=".92" filter="url(#m)"/>'
    d+=lg('b',[(0,g2,0),(1,g2)],(0,.72,0,.82));a+=P(FULL,'url(#b)')
    return cierre(d,a,k,n,fr,tx,bb,bt,f'{n} de agua sobre una hoja de {NAME[k]}')
# 5 TINTAS: dos tintas sobreimpresas
def tintas(k,n,p,fr,sd):
    pa,t1,t2,tx,bb,bt=p;D=glifo(n,196 if n=='2' else 186,14,300);d=lg('n',[(0,t2[0]),(1,t2[1])],(0,0,.4,1))+lg('l',[(0,t1[0]),(1,t1[1])],(0,0,0,1));M='style="mix-blend-mode:multiply"'
    one=lambda c:(c,c,'#FFFFFF')
    c=one(t1[0]);c2=one(t1[1])
    L={'mon':lambda:G(150,352,-16,3.0,monst(*c))+G(300,120,38,1.5,monst(*c2)),'esp':lambda:G(110,330,-24,2.5,spath(*c))+G(190,340,6,3.1,spath(*c2))+G(280,330,34,2.3,spath(*c)),
       'pot':lambda:G(150,300,-24,2.75,heart(*c))+G(330,214,24,1.7,heart(*c2)),'peq':lambda:G(110,170,-20,1.4,heart(*c))+G(280,190,18,1.6,heart(*c2))+G(160,310,-8,1.5,heart(*c))+G(320,320,24,1.1,heart(*c2)),
       'len':lambda:''.join(G(x,330,r,s,snake(t1[0],t1[1],'#FFFFFF'),s*1.15) for x,r,s in((70,-9,2.5),(150,-3,3.1),(236,4,2.8),(318,10,2.2))),
       'are':lambda:palm(t1[0],190,330,40,60,46,92,17,.12,6)+palm(t1[1],190,330,350,70,-46,92,17,.12,6)}[k]()
    a=P(FULL,pa)+f'<g {M}>{L}</g><g {M}><path d="{D["d"]}" fill="url(#n)" transform="translate(0 0)"/></g>'
    a+=P('M0 316H380V410H0Z',pa)
    return cierre(d,a,k,n,fr,tx,bb,bt,f'{n} y hojas de {NAME[k]} sobreimpresos a dos tintas')
# 6 ROSETA
def roseta(k,n,p,fr,sd):
    b1,b2,cs,vv,nu,tx,bb,bt=p;co=cs[0];d=rg('a',[(0,co),(1,b1)],'cx=".5" cy=".4" r=".8"')+som('s',0,5,5,.45,mix(co,'#000000',.6))+rg('c',[(0,mix(co,'#000000',.35),1),(.62,mix(co,'#000000',.2),.92),(1,co,0)])
    cx,cy=190,160;a=P(FULL,ramp(cs,1));rings=[(11,2.75,0,1),(11,2.3,16,.8),(10,1.88,3,.6),(9,1.48,22,.38),(8,1.12,6,.16)]
    for j,(m,s,o,u) in enumerate(rings):
        c=ramp(cs,u);c2=mix(c,co,.3 if k!='len' else .16);v=mix(c,vv,.55);g=''
        if k=='are': g=''.join(G(cx,cy,o+i*360/m,1,palm(c if i%2 else c2,0,0,5,-98*s,9,34*s**.8,19,.12,4)) for i in range(m))
        else: g=''.join(G(cx,cy,o+i*360/m,s,HF[k](c,c2,v),s*dict(esp=1.15,mon=.95,pot=.8,peq=.8,len=1.25)[k]) for i in range(m))
        a+=f'<g filter="url(#s)">{g}</g>'
    a+=Ci(cx,cy,104,'url(#c)');D=glifo(n,cx if n=='2' else cx-8,cy-79,158);a+=f'<g filter="url(#s)"><path d="{D["d"]}" fill="{nu}"/></g>'
    d+=lg('b',[(0,co,0),(1,co)],(0,.66,0,.8));a+=P(FULL,'url(#b)')
    return cierre(d,a,k,n,fr,tx,bb,bt,f'Roseta de {NAME[k]} vista desde arriba con un {n} en el centro')
# 7 RAÍZ: bajo tierra, la raíz ya lleva la cuenta
def raiz(k,n,p,fr,sd):
    s1,s2,e1,e2,rz,hc,tx,bb,bt=p;rnd=random.Random(sd);gy=104;l=eje(n,104 if n=='2' else 96,126,172,160);sx=190
    d=lg('s',[(0,s1),(1,s2)],(0,0,0,.27))+lg('e',[(0,e1),(1,e2)],(0,.25,0,1))+lg('z',[(0,rz[0]),(1,rz[1])],(0,.3,0,.75))
    a=P(FULL,'url(#s)')+G(sx if n=='2' else 196,gy+6,0,dict(esp=.62,mon=.62,pot=.6,peq=1.0,len=.6,are=.6)[k],fig(k,hc))
    a+=P(f'M0 {gy}C70 {gy-8} 130 {gy+7} 200 {gy}S320 {gy-7} 380 {gy+2}V410H0Z','url(#e)')
    for i in range(3): a+=P(f'M0 {168+i*52}C90 {158+i*52} 150 {186+i*52} 230 {172+i*52}S340 {160+i*52} 380 {176+i*52}V410H0Z',e2,'opacity=".28"')
    for _ in range(16):
        x,y=rnd.uniform(10,370),rnd.uniform(122,312)
        if l.distance(Point(x,y))>34: a+=El(round(x),round(y),rnd.uniform(3,8),rnd.uniform(2.5,5),rz[0],'opacity=".2"')
    hair=''
    L=l.length
    for i in range(46):
        z=L*(i+.5)/46;pt=l.interpolate(z);sg=1 if i%2 else -1;an=ang(l,z)+sg*rnd.uniform(38,70);x,y=pt.x,pt.y;le=rnd.choice([26,34,44,58,74]);pts=[(x,y)];nn=9
        for j in range(nn):
            an+=rnd.uniform(-16,16)+(90-an if abs(90-an)<180 else 0)*.05;x+=le/nn*math.cos(math.radians(an));y+=le/nn*math.sin(math.radians(an));y=min(y,313);pts.append((x,y))
        pg=[];w0=4.6
        for s_ in(1,-1): pg.append([(px+s_*w0*(1-u/nn)/2*-math.sin(math.radians(an)),py+s_*w0*(1-u/nn)/2*math.cos(math.radians(an))) for u,(px,py) in enumerate(pts)])
        hair+=P('M'+'L'.join(f'{u:.1f} {v:.1f}' for u,v in pg[0]+pg[1][::-1])+'Z','url(#z)')
    a+=hair
    top=max(l.coords,key=lambda c:-c[1]);tx_=top[0]
    pol=[Point(l.interpolate(L*i/90)).buffer(12.5+1.6*math.sin(i*.42)-(0 if i<66 else (i-66)*.3)) for i in range(91)]
    neck=LineString([(sx if n=='2' else 196,gy+2),(tx_,top[1])]).buffer(8)
    if n=='1': neck=LineString([(196,gy+2),(l.interpolate(L*.4).x,top[1]+20)]).buffer(10)
    q=unary_union([*pol,neck]).buffer(4).buffer(-4)
    d+=som('q',0,5,5,.35,e2)
    a+=f'<g filter="url(#q)">{P(dp(q),"url(#z)")}</g>'
    d+=f'<clipPath id="g"><path d="{dp(q)}"/></clipPath>';a+=f'<g clip-path="url(#g)"><path d="{dp(q.difference(affinity.translate(q,-6,-5)))}" fill="{rz[2]}" opacity=".45"/></g>'
    a+=P(f'M0 314H380V410H0Z',e2,'opacity=".0"')
    return cierre(d,a,k,n,fr,tx,bb,bt,f'Raíz de {NAME[k]} con forma de {n}')
# 8 ONDA: la cifra cae al agua
def onda(k,n,p,fr,sd):
    cs,nu,hc,tx,bb,bt=p;D=glifo(n,196,58,196);P0=D['p'];d=som('s',4,9,6,.34,cs[-1]);N=17;a=P(FULL,cs[-1])
    for i in range(N,0,-1):
        u=i/N;q=P0.buffer(2+i*8.2+i*i*.42,quad_segs=18);q=Polygon(q.exterior) if q.geom_type=='Polygon' else q
        c=ramp(cs,u);c=c if i%2 else mix(c,'#FFFFFF',.2);a+=P(dp(q),c)
    a+=f'<path d="{D["d"]}" fill="{nu}"/>'
    z=dict(esp=2.3,mon=1.75,pot=1.75,peq=1.4,len=2.2,are=1.6)[k]
    a+='<g filter="url(#s)">'+(hoja(k,hc[0],-6,316,30,z)+hoja(k,hc[1],398,-14,-146,z*.86) if n=='2' else hoja(k,hc[0],-2,316,30,z))+'</g>'
    d+=lg('b',[(0,cs[-1],0),(1,cs[-1])],(0,.7,0,.8));a+=P(FULL,'url(#b)')
    return cierre(d,a,k,n,fr,tx,bb,bt,f'Ondas de agua alrededor de un {n} con hojas de {NAME[k]}')
# 9 SOMBRA: el número está de pie y su sombra es la planta
def sombra2(k,n,p,fr,sd):
    b1,b2,s1,s2,n1,n2,sh,tx,bb,bt=p;yb=150;D=glifo(n,150 if n=='2' else 146,22,yb-22);d=lg('a',[(0,b1),(1,b2)],(0,0,0,.36))+lg('s',[(0,s1),(1,s2)],(0,.3,0,1))+lg('n',[(0,n1),(1,n2)])+lg('z',[(0,sh),(1,sh,.72)],(0,1,0,0))+blur('f',.9)
    c=(sh,sh,s2);s=dict(esp=1.22,mon=1.28,pot=1.3,peq=1.75,len=1.3,are=1.2)[k]
    a=P(FULL,'url(#a)')+P(f'M0 118H380V410H0Z','url(#s)')
    f=fig(k,c,(sh,)*4);x=D['p'].centroid.x+4
    a+=f'<g transform="translate({x:.0f} {yb-3}) matrix(1 0 -.46 -.98 0 0) scale({s} {s*.92:.2f})" filter="url(#f)">{f}</g>'
    z=''.join(f'<path d="{D["d"]}" fill="{n2}" transform="translate({i} {-i*.35:.1f})"/>' for i in range(9,0,-1))
    a+=z.replace(n2,mix(n2,'#000000',.32))+f'<path d="{D["d"]}" fill="url(#n)"/>'
    d+=lg('b',[(0,s2,0),(1,s2)],(0,.72,0,.8));a+=P(FULL,'url(#b)')
    return cierre(d,a,k,n,fr,tx,bb,bt,f'Un {n} cuya sombra es {NAME[k]}')
V1=('#2FA866','#1C7F50','#C9F5B0');V2=('#1C7F50','#0F5C40','#9BE0A4');V3=('#8FDD62','#4DB04E','#F1FFC6');V4=('#22A08A','#0E6B62','#BDF3DD');V5=('#0E6B62','#07474A','#86DCC6')
SIL=dict(pot='M0 0C8 13 38 16 47 -8C56 -38 26 -72 0 -100C-26 -72 -56 -38 -47 -8C-38 16 -8 13 0 0Z',esp='M0 0C26 -10 34 -52 0 -100C-34 -52 -26 -10 0 0Z',mon='M0 0C20 10 47 -4 49 -36C51 -70 26 -92 0 -104C-26 -92 -51 -70 -49 -36C-47 -4 -20 10 0 0Z'+''.join(ell(*h)+ell(-h[0],h[1]+3,h[2],h[3],-h[4]) for h in[(24,-18,13,4.6,-24),(28,-37,13,5,-34),(24,-57,11.5,4.6,-44),(15,-75,8,3.6,-54),(9,-29,4.5,2.2,-40),(8,-50,4,2,-50)]))
SIL['peq']=SIL['pot'];SIL['len']='M-13 0C-19 -38 -13 -78 0 -100C13 -78 19 -38 13 0Z'
VEN=dict(pot='M0 2C2 -30 1 -60 0 -88M1 -14C-12 -18 -22 -20 -33 -16M1 -36C-9 -42 -17 -45 -27 -44M1 -14C14 -18 24 -20 34 -16M1 -36C10 -42 18 -45 27 -44',esp='M0 6L0 -90M0 -14C-8 -22 -14 -30 -18 -40M0 -34C-6 -42 -11 -50 -14 -58M0 -14C8 -22 14 -30 18 -40M0 -34C6 -42 11 -50 14 -58',mon='M0 8C2 -30 1 -60 0 -94')
# CONTRACAMBIO: donde la hoja tapa la cifra, se cambian los colores
def cambio(k,n,p,fr,sd):
    A1,A2,B1,B2,tx,bb,bt=p;D=glifo(n,190 if n=='2' else 176,16,296);d=lg('a',[(0,A1),(1,A2)],'')if 0 else ''
    d=f'<linearGradient id="a" gradientUnits="userSpaceOnUse" x1="0" y1="0" x2="380" y2="410"><stop offset="0" stop-color="{A1}"/><stop offset="1" stop-color="{A2}"/></linearGradient><linearGradient id="b" gradientUnits="userSpaceOnUse" x1="60" y1="0" x2="300" y2="400"><stop offset="0" stop-color="{B1}"/><stop offset="1" stop-color="{B2}"/></linearGradient>'
    T={'pot':['translate(300 288) rotate(-38) scale(2.95 2.95)'],'esp':['translate(318 330) rotate(-38) scale(4.1 3.75)'],'len':['translate(62 330) rotate(-7) scale(3.1 2.45)','translate(166 330) rotate(-1) scale(3.3 3.1)','translate(268 330) rotate(4) scale(3.1 2.65)','translate(352 330) rotate(10) scale(2.6 1.9)']}[k]
    d+='<clipPath id="h">'+''.join(f'<path d="{SIL[k]}" transform="{q}"/>' for q in T)+f'</clipPath><clipPath id="g"><path d="{D["d"]}"/></clipPath>'
    ve=lambda c:''.join(f'<path d="{VEN.get(k,"M0 0V-92")}" transform="{q}" fill="none" stroke="{c}" stroke-width="{1.5 if k!="len" else 1.3}" stroke-linecap="round"/>' for q in T)
    a=P(FULL,'url(#a)')+f'<path d="{D["d"]}" fill="url(#b)"/><g clip-path="url(#h)">{P(FULL,"url(#b)")}{ve(mix(A1,A2,.5))}<path d="{D["d"]}" fill="url(#a)"/><g clip-path="url(#g)">{ve(mix(B1,B2,.5))}</g></g>'
    a+=P('M0 316H380V410H0Z','url(#a)')
    return cierre(d,a,k,n,fr,tx,bb,bt,f'{n} y hoja gigante de {NAME[k]} con los colores cambiados al cruzarse')
# PIEL: la cifra es una hoja
def piel(k,n,p,fr,sd):
    b1,b2,g1,g2,g3,vn,ed,tx,bb,bt=p;D=glifo(n,190 if n=='2' else 180,16,292);q=D['p'].buffer(-5).buffer(5);x0,y0,x1,y1=q.bounds;sw=.235*292
    l=eje(n,x0+sw*.42,y0+sw*.36,(x1-x0)-sw*.75,(y1-y0)-sw*.72) if n=='2' else LineString([(x0+16,y0+66),(x1-sw*.52,y0+26),(x1-sw*.5,y1-10)])
    if n=='1': l=LineString(bez([(x0+12,y0+62),(x0+50,y0+60),(x1-sw*.5,y0+40),(x1-sw*.5,y0+100)])+[(x1-sw*.5,y0+100+(y1-y0-104)*i/20) for i in range(1,21)])
    d=lg('a',[(0,b1),(1,b2)],(0,0,1,1))+lg('g',[(0,g1),(1,g2)],(0,0,.5,1))+som('s',0,9,8,.38,mix(b2,'#000000',.7))
    a=P(FULL,'url(#a)');inn=q.buffer(-9) if k=='len' else q;st=26 if k!='esp' else 19;m=int(l.length/st);hol=[];vs=''
    if k!='len':
        for sg in(-1,1):
            for i in range(m+1):
                z=min(l.length-2,4+i*st);pt=l.interpolate(z);b=ang(l,z)+180+sg*58;x,y=pt.x,pt.y;pts=[(x,y)]
                for j in range(26):
                    b-=sg*1.5;x+=4*math.cos(math.radians(b));y+=4*math.sin(math.radians(b))
                    if not inn.buffer(-3).contains(Point(x,y)) or (j>7 and l.distance(Point(x,y))<14): break
                    pts.append((x,y))
                if k=='esp' and len(pts)>4: vs+=S('M'+'L'.join(f'{u:.1f} {v:.1f}' for u,v in pts),vn,2.6,'opacity=".7"')
                if k=='mon' and i<m:
                    z2=z+st/2;pt=l.interpolate(min(z2,l.length-2));b=ang(l,z2)+180+sg*52
                    e=affinity.rotate(affinity.scale(Point(pt.x+29*math.cos(math.radians(b)),pt.y+29*math.sin(math.radians(b))).buffer(1),15.5,5.6),b)
                    if all(e.distance(h)>4 for h in hol) and l.distance(e)>7: hol.append(e)
        if hol: q=q.difference(unary_union(hol)).buffer(-1.5).buffer(1.5)
    d+=f'<clipPath id="g1"><path d="{dp(q if k!="len" else inn)}" clip-rule="evenodd"/></clipPath>'
    a+=f'<g filter="url(#s)"><path d="{dp(q)}" fill="{ed if k=="len" else "url(#g)"}" fill-rule="evenodd"/></g><g clip-path="url(#g1)">'
    if k=='len':
        a+=P(FULL,'url(#g)')
        for i in range(17):
            y=y0-6+i*19;w='M-10 %.0f'%y+''.join(f'q12 {-9 if u%2 else 9} 24 0' for u in range(17));a+=S(w,g3,8 if i%2 else 4.5)
    else:
        half=l.buffer(90,single_sided=True);a+=P(dp(half),g3,'opacity=".4"')
        if k in('pot','peq'):
            rnd=random.Random(sd)
            for _ in range(46):
                z=rnd.uniform(5,l.length-5);pt=l.interpolate(z);sg=rnd.choice((-1,1));b=ang(l,z)+180+sg*52;u=rnd.uniform(14,46);a+=G(round(pt.x+u*math.cos(math.radians(b))),round(pt.y+u*math.sin(math.radians(b))),round(b),1,El(0,0,rnd.uniform(6,19),rnd.uniform(2.5,6.5),ed))
        a+=vs+S('M'+'L'.join(f'{u:.1f} {v:.1f}' for u,v in l.coords),vn,7)
    a+='</g>'
    return cierre(d,a,k,n,fr,tx,bb,bt,f'{n} con la piel de una hoja de {NAME[k]}')
# SELVA: la cifra amanece detrás de la planta
def selva(k,n,p,fr,sd):
    c0,c1,c2,c3,c4,nu,tx,bb,bt=p;D=glifo(n,190,22,204);d=rg('a',[(0,c0),(.42,c1),(1,c2)],'cx=".5" cy=".36" r=".78"')+blur('f',16)+blur('h',1.6)
    a=P(FULL,'url(#a)')+f'<path d="{D["d"]}" fill="{nu}" opacity=".85" filter="url(#f)"/><path d="{D["d"]}" fill="{nu}"/>'
    z=dict(esp=1,mon=1.02,pot=.84,peq=1.25,len=1,are=.98)[k]
    def cap(c,L,e=''):
        cc=(c,mix(c,c4,.28),mix(c,c1,.35));return f'<g {e}>'+''.join(G(x,y,r,s*z,fig(k,cc,(mix(c2,c0,.9),mix(c2,c0,.66),mix(c1,c2,.4),c2))) for x,y,r,s in L)+'</g>'
    a+=cap(mix(c2,c3,.35),[(40,300,-8,1.05),(340,300,8,1.1),(190,336,0,.5)],'filter="url(#h)"')
    a+=cap(c3,[(2,330,4,1.45),(384,336,-6,1.5),(112,352,-8,.72),(280,352,9,.72)])
    a+=cap(mix(c3,c4,.72),[(-22,396,16,1.75),(404,400,-16,1.75),(76,392,-4,.95),(306,394,4,.95),(190,384,0,.62)])
    d+=lg('b',[(0,c4,0),(1,c4)],(0,.68,0,.79));a+=P(FULL,'url(#b)')
    return cierre(d,a,k,n,fr,tx,bb,bt,f'Un {n} luminoso amanece detrás de {NAME[k]}')
F=[
('Tintas','Dos tintas · donde se cruzan, nace un tercer color',tintas,[('mon',('#FFF4DC',('#2FBF8F','#1D9A8A'),('#FF5A5F','#FF8A3C'),'#4A1028','#C2203F','#FFF4DC'),'Edición limitada.','Última copia.'),('len',('#E9F0FF',('#7FC6FF','#3F8FF0'),('#FF6FB5','#FF4F7E'),'#1B1A66','#1B1A66','#E9F0FF'),'Tirada de dos.','Prueba final.'),('are',('#FFF7B8',('#5CC98A','#1FA39A'),('#8A5CF0','#5B6CF5'),'#1C1A5E','#4A35C8','#FFF7B8'),'Falta el agua.','Se corre la tinta.')]),
('Cambio','Contracambio · la hoja le roba el color a la cifra',cambio,[('len',('#FFD36B','#FF9A4F','#C2246B','#5A1580','#4A0F5C','#5A1580','#FFE0A0'),'Ahora sí. O no.','Cambio de turno.'),('pot',('#0E3F56','#0A2440','#B8F2C2','#4FD0A0','#DDFBE4','#8FE6B4','#0A2440'),'Medio llena.','Medio vacía.'),('esp',('#F3D9FF','#D3A8FF','#3F2AA8','#1B1466','#24167A','#2A1C86','#F6E6FF'),'Doble cara.','Sin medias tintas.')]),
('Piel','Piel · la cifra es una hoja',piel,[('len',('#FFC9B0','#F5776A','#2FA374','#0E5A48','#0B4238','#0B4238','#FFE27A','#5A0F22','#5A0F22','#FFE4D6'),'Rayas de fábrica.','Piel dura.'),('mon',('#5B49D6','#251A7E','#7BE08A','#1F9A62','#C6F59A','#F3FFD6','#FFFFFF','#EFEBFF','#C6F59A','#1C1466'),'Bien ventilada.','Todo agujeros.'),('pot',('#FFE88A','#FFB53D','#2FA86C','#0F5E4C','#5CC488','#F6FFD8','#F4F7B0','#4A2404','#0B4F45','#FFF1B8'),'Moteado natural.','Me salen manchas.'),]),
('Roseta','Roseta · la planta desde arriba',roseta,[('esp',('#8FE0A0','#06302E',['#06352F','#0E5F4C','#23906A','#7BD07A','#D8F08A'],'#F4FFD8','#F7FFC8','#EFFFE0','#E6F58A','#06302E'),'Mírame a mí.','Cara a cara.'),('len',('#FFB0A0','#3E0A3C',['#3A0838','#7A1A56','#C2305E','#F2695A','#FFC67A'],'#FFF0C8','#FFEFC8','#FFE9E2','#FFC67A','#3A0838'),'Vista de pájaro.','Pájaro con sed.'),('are',('#A8C8FF','#0C1650',['#0B1248','#22379E','#3A6BDC','#5CB6F0','#C4F3E6'],'#FFFFFF','#E4FFF6','#E8F2FF','#C4F3E6','#0B1248'),'Todo gira por mí.','Me da vueltas.')]),
('Selva','Selva · la cifra amanece detrás',selva,[('are',('#FFF6C4','#FFB45A','#E2506A','#8A2466','#2C0B40','#FFFBE6','#FFEBDD','#FFC46E','#2C0B40'),'Buenos días. Aún.','Amanece. Yo no.'),('mon',('#F6FFD0','#9FE28A','#2F9C84','#0F5A5E','#052A34','#FBFFE4','#E8FBE6','#C2F07A','#052A34'),'Vengo de noche.','Sale el sol. Mal.'),('esp',('#FFE9F6','#F3A0D6','#8A56D8','#3F2A9C','#150C4C','#FFFFFF','#F3EBFF','#FFB8E0','#150C4C'),'Luz tengo.','Agua, no.')]),
('Onda','Onda · la cifra cae al agua',onda,[('pot',(['#FFE98A','#FF9A4A','#E8405E','#7A1660','#2C0A48'],'#2C0A48',[V1,V3],'#FFE6DC','#FFB45C','#2C0A48'),'Se nota la onda.','Casi en calma.'),('mon',(['#F2FFD0','#8FE6B0','#2FA8B0','#1C4F9A','#101A58'],'#101A58',[V3,V1],'#E6F6FF','#A8F0C0','#101A58'),'Tiré la piedra.','Escondo la mano.'),('esp',(['#FFE6F2','#FFA8D0','#B062E8','#4A34B8','#180E58'],'#3A1078',[V3,V4],'#F6E8FF','#FFB8DA','#180E58'),'Hace eco.','Eco. Eco. Agua.')]),
('Raiz','Raíz · bajo tierra ya llevan la cuenta',raiz,[('pot',('#FFE7A8','#FFB65C','#8A3040','#2E0E26',('#FFF0CF','#F6B27A','#B0563C'),V1,'#FFE9D6','#FFC98A','#2E0E26'),'Escarbando.','Más abajo, nada.'),('len',('#BFE8FF','#7FC4F2','#1F6474','#08263E',('#F0FFF4','#8FE0C4','#2A8C7E'),V2,'#E4F8FF','#A6EBD0','#08263E'),'Buscando agua.','Aquí tampoco.'),('are',('#FFD0E0','#FF98B4','#6A349E','#200E4E',('#FFF3D0','#FFC06A','#C2702C'),V1,'#F4E8FF','#FFD084','#200E4E'),'De raíz lo digo.','Arraigada y seca.')]),
]
X={f[0]:f for f in F}
X['Selva'][3].extend([('len',('#E8FBFF','#86D0F5','#3A78D0','#1E3A94','#0A1448','#FFFFFF','#E4F2FF','#9FE0FF','#0A1448'),'Bonito día. Seco.','Mañana, nublado.'),('pot',('#FFF0C0','#FF9E7A','#D23C5E','#6E1546','#26061F','#FFF9E4','#FFE8E0','#FFB48A','#26061F'),'Pido poco.','Pido agua.'),('peq',('#FFFBD0','#F2DC5E','#8DB53A','#2E6B3A','#0B2A1E','#FFFFF0','#F4FBD8','#F6E36A','#0B2A1E'),'Amanezco. Poco.','Pequeño drama.')])
X['Tintas'][3].extend([('esp',('#FFE9EF',('#4FC3B0','#1E9C9C'),('#FFB000','#FF7A2E'),'#0E3B44','#0E5A62','#FFE9EF'),'Tinta fresca.','Tinta seca. Y yo.'),('pot',('#EAF7D8',('#4AA8F0','#3A78E0'),('#FF7A9A','#F0508A'),'#1A1F66','#C22A66','#FFFFFF'),'Va por capas.','Falta una capa.'),('peq',('#F1E8FF',('#5CC98A','#2FAE8A'),('#FF8A5C','#F2553F'),'#3A1470','#3A1470','#F1E8FF'),'Copia de bolsillo.','Agotado. Yo.')])
F=[X[q] for q in('Selva','Tintas','Roseta','Onda','Raiz')]
def main():
    os.makedirs('project2',exist_ok=True);bs={};order=[]
    loc="<style>@font-face{font-family:Gabarito;src:url(file:///home/claude/nuevos/node_modules/@fontsource-variable/gabarito/files/gabarito-latin-wght-normal.woff2);font-weight:400 900}body{margin:0}</style>"
    for j,(f,nm,fn,L) in enumerate(F):
        ws=[]
        for i,(k,p,f2,f1) in enumerate(L): ws+=[fn(k,'2',p,f2,i*7+3),fn(k,'1',p,f1,i*7+4)]
        s,h=bd(f,nm,ws);open(f'w_{f}.html','w').write('<html><meta charset=utf-8>'+loc+'<body>'+re.search(r'</helmet>(.*?)</x-dc>',s,re.S).group(1));open(f'w_{f}.h','w').write(str(h))
        if not j: f='Main'
        open(f'project2/{f}.dc.html','w').write(s);bs[f+'.dc.html']=dict(x=0,y=sum(v['h']+130 for v in bs.values()),w=PW,h=h,title=nm);order.append(f+'.dc.html')
    json.dump(dict(v=3,createdOnFiles=dict(v=1,at='2026-12-31T22:45:00Z'),title='Widget: 2 días y 1 día',launch=dict(view='canvas'),boards=bs,order=order),open('project2/canvas.json','w'),ensure_ascii=False)
    return bs,order
if __name__=='__main__': main()
