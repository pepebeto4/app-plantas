src=open('/home/claude/cuenta/g3.py').read();exec(src[:src.index('def main(sel=None)')])
def fin4(d,a,k,n,fr,x,y,sz,tx,bb,bt,alt,tx2=None,al=''):
    lg_=max(map(len,fr.split('<br>')),default=1) or 1;sz=min(sz,round(325/(lg_*.485)))
    h=t(x,y,fr,sz,tx,'letter-spacing:-.02em;line-height:.98;white-space:nowrap;'+al,wt=900)+t(26,331,NAME[k],23,tx2 or tx,'white-space:nowrap;',wt=900)+t(26,358,'Faltan 2 días' if n=='2' else 'Falta 1 día',20,tx2 or tx,'white-space:nowrap;',wt=600)+B(236,326,122,60,bb,bt,24)
    return widget(d,a,h,f'{alt}. {NAME[k]}, '+('faltan 2 días' if n=='2' else 'falta 1 día'))
def drop(x,y,s,f,e=''): return P(f'M{x} {y-14*s}C{x+4*s} {y-5*s} {x+9*s} {y} {x+9*s} {y+5*s}A{9*s} {9*s} 0 0 1 {x-9*s} {y+5*s}C{x-9*s} {y} {x-4*s} {y-5*s} {x} {y-14*s}Z',f,e)
Z=dict(esp=1,mon=1,pot=1,peq=.8,len=1,are=1)
# 1 OJOS
def ojos(k,n,p,fr,sd):
    b,c1,c2,c3,oj,ir,tx,bb,bt=p;rnd=random.Random(sd//7);d=rg('a',[(0,mix(b,'#000000',.55)),(1,b)],'cx=".5" cy=".36" r=".7"')+som('s',0,7,7,.5,'#000000')+rg('i',[(0,mix(ir,'#FFFFFF',.35)),(1,ir)])
    a=P(FULL,'url(#a)');cx,cy=190,128
    def corona(m,r0,s,co,off,f=''):
        g=''
        for i in range(m):
            an=off+i*360/m+rnd.uniform(-7,7);x=cx+r0*1.12*math.sin(math.radians(an));y=cy-r0*math.cos(math.radians(an));cc=(co,mix(co,b,.35),mix(co,'#FFFFFF',.22));g+=hoja(k,cc,round(x),round(y),round(an+180+rnd.uniform(-16,16)),s*rnd.uniform(.88,1.12)*dict(esp=1.12,mon=1,pot=1,peq=.85,len=1.15,are=.95)[k])
        return f'<g filter="url(#s)">{g}</g>'
    a+=corona(13,212,1.35,c3,0)
    for i,sx in enumerate((-1,1)):
        x=cx+sx*50;cl=n=='1' and sx==1
        if cl: a+=S(f'M{x-37} {cy+2}Q{x} {cy+34} {x+37} {cy+2}',oj,8)+S(f'M{x-22} {cy+17}l-7 11M{x} {cy+22}v13M{x+22} {cy+17}l7 11',oj,6)
        else: a+=El(x,cy,41,43,oj)+Ci(x+4,cy+5,25,'url(#i)')+Ci(x+4,cy+5,13,'#0B0A14')+Ci(x-4,cy-4,6.5,'#FFFFFF')+Ci(x+12,cy+13,3,'#FFFFFF')
    a+=corona(11,232,1.32,c2,14)+corona(9,268,1.42,c1,33)
    d+=lg('b',[(0,b,0),(1,b)],(0,.44,0,.68));a+=P(FULL,'url(#b)')
    return fin4(d,a,k,n,fr,25,232,33,tx,bb,bt,f'{NAME[k]} asoma entre las hojas con '+('los dos ojos abiertos' if n=='2' else 'un ojo cerrado'))
# 2 ESTANQUE
def koi(cx,cy,ang_,s,cols,cur=.9,seed=1):
    rnd=random.Random(seed);bl,ma,m2,al=cols;pts=[];h=0;x=y=0;N=40
    for i in range(N+1):
        u=i/N;pts.append((x,y,h));h+=cur*math.radians(3.1)*math.sin(max(0,u-.12)*math.pi*2.05)*1.5;x-=4.2*math.cos(h);y-=4.2*math.sin(h)
    w=lambda u:(19*math.sin(math.pi*min(1,(u*1.0+.045))**.62)*(1-u*.42)+1.5)
    L=[(x-w(i/N)*math.sin(h),y+w(i/N)*math.cos(h)) for i,(x,y,h) in enumerate(pts)];R_=[(x+w(i/N)*math.sin(h),y-w(i/N)*math.cos(h)) for i,(x,y,h) in enumerate(pts)]
    body=Polygon(L+R_[::-1]).buffer(1.5);x,y,h=pts[-1];ta=math.degrees(h)
    cola=G(round(x,1),round(y,1),ta,1,P('M6 0C-12 -6 -30 -28 -52 -30C-44 -14 -38 -6 -30 0C-38 6 -44 16 -56 26C-32 26 -12 8 6 0Z',al,'opacity=".92"')+S('M0 0C-14 -6 -28 -18 -44 -26M0 0C-14 6 -28 16 -46 22',bl,1.4,'opacity=".6"'))
    fi='';
    for i,sg,ss in((9,1,1),(9,-1,1),(24,1,.6),(24,-1,.6)):
        x,y,h=pts[i];q=w(i/N);fi+=G(round(x-sg*q*.8*math.sin(h),1),round(y+sg*q*.8*math.cos(h),1),math.degrees(h),ss,f'<g transform="scale(1 {sg})">{P("M8 -2C4 14 -10 30 -30 36C-30 20 -22 6 -10 -3Z",al,"opacity=\'.85\'")}</g>')
    ma_=unary_union([affinity.scale(Point(pts[i][0]+rnd.uniform(-6,6),pts[i][1]+rnd.uniform(-7,7)).buffer(r),1.2,.9) for i,r in((3,11),(12,16),(15,11),(26,12),(33,7))]).intersection(body);m3=unary_union([Point(pts[i][0]+rnd.uniform(-9,9),pts[i][1]+rnd.uniform(-9,9)).buffer(r) for i,r in((8,5),(20,7),(29,4))]).intersection(body)
    x,y,h=pts[2];ey=''.join(Ci(round(x-sg*12*math.sin(h)+2,1),round(y+sg*12*math.cos(h),1),2.6,'#15101F') for sg in(1,-1))
    dors=S('M'+'L'.join(f'{q[0]:.1f} {q[1]:.1f}' for q in pts[11:25]),al,5,'opacity=".9"')
    g=fi+cola+P(dp(body),bl)+P(dp(ma_),ma)+P(dp(m3),m2)+dors+ey
    sil=P(dp(body),'#000')+cola.replace(al,'#000').replace(bl,'#000')+fi.replace(al,'#000')
    f=lambda c,dx,dy:G(cx+dx,cy+dy,ang_,s,c)
    return f'<g opacity=".2">{f(sil,12,18)}</g>'+f(g,0,0)
def estanque(k,n,p,fr,sd):
    w1,w2,lz,hc,K1,K2,tx,bb,bt=p;rnd=random.Random(sd//7+2);d=rg('a',[(0,w1),(1,w2)],'cx=".42" cy=".3" r=".9"')+som('s',9,14,5,.3,mix(w2,'#000000',.7));a=P(FULL,'url(#a)')
    pts=[(rnd.uniform(-40,420),rnd.uniform(-40,440)) for _ in range(34)];V=voronoi_diagram(MultiPoint(pts),envelope=box(-80,-80,460,490))
    a+='<g opacity=".3">'+''.join(S(dl(c.buffer(-3).buffer(-9).buffer(9).exterior)+'Z',lz,2.2) for c in V.geoms if not c.buffer(-13).is_empty)+'</g>'
    if n=='2': a+=koi(322,136,24,1.12,K1,1,3)+koi(48,196,166,1.0,K2,-1,8)
    else: a+=koi(306,168,24,1.42,K1,1,3)
    LV=[(-18,84,52,.95),(402,262,-62,1.15),(344,-24,190,.9),(40,-22,150,.85)]
    if n=='1': LV+=[(-26,226,70,.9)]
    zz=dict(esp=1.25,mon=1.1,pot=1.1,peq=.85,len=1.2,are=1.05)[k]
    a+=f'<g filter="url(#s)">'+''.join(hoja(k,hc[i%2],x,y,r,s*zz) for i,(x,y,r,s) in enumerate(LV))+'</g>'
    for x,y,r in((210,250,30),(150,40,20)): a+=El(x,y,r,r*.94,'none',f'stroke="{lz}" stroke-width="2.4" opacity=".55"')+El(x,y,r*.55,r*.5,'none',f'stroke="{lz}" stroke-width="2" opacity=".5"')
    d+=lg('b',[(0,w2,0),(1,w2)],(0,.5,0,.76));a+=P(FULL,'url(#b)')
    return fin4(d,a,k,n,fr,25,244,34,tx,bb,bt,'Estanque visto desde arriba con '+('dos carpas' if n=='2' else 'una carpa'))
# 3 LUNAS
def lunas(k,n,p,fr,sd):
    s1,s2,m1,m2,c1,c2,tx,bb,bt=p;rnd=random.Random(sd);U_=lambda:next((x,y) for x,y in iter(lambda:(round(rnd.uniform(8,372)),round(rnd.uniform(8,250))),0) if x>262 or y>108);d=lg('a',[(0,s1),(1,s2)],(0,0,0,.8))+lg('m',[(0,m1),(1,m2)],(0,0,.6,1))+blur('f',18)
    def luna(x,y,r,i):
        cr=''.join(El(round(x+r*u),round(y+r*v),round(r*q,1),round(r*q*.8,1),m2,'opacity=".5"') for u,v,q in((-.35,-.3,.2),(.3,.1,.26),(-.1,.45,.14),(.42,-.45,.1),(-.55,.2,.09)))
        return Ci(x,y,r*1.12,m1,'opacity=".35" filter="url(#f)"')+Ci(x,y,r,'url(#m)')+cr
    a=P(FULL,'url(#a)')+''.join(Ci(*U_(),rnd.choice([1.4,1.8,2.6]),m1,'opacity=".8"') for _ in range(26))
    a+=(luna(292,168,70,1)+luna(84,158,48,2)) if n=='2' else luna(248,190,92,1)
    z=dict(esp=1.18,mon=1.2,pot=1.2,peq=1.7,len=1.15,are=1.1)[k];q=lambda c:(c,mix(c,s2,.35),mix(c,m2,.3));fl=(mix(c1,m1,.5),mix(c1,m1,.32),c1,c1)
    a+=G(60,336,-8,z*.9,fig(k,q(c1),fl))+G(330,340,8,z*.82,fig(k,q(c1),fl))+G(214,338,0,z*1.12,fig(k,q(c2),(mix(c2,m1,.3),mix(c2,m1,.18),c2,c2)))
    d+=lg('b',[(0,c2,0),(1,c2)],(0,.66,0,.78));a+=P(FULL,'url(#b)')
    return fin4(d,a,k,n,fr,25,22,37,tx,bb,bt,f'{NAME[k]} de noche con '+('dos lunas' if n=='2' else 'una luna'))
# 4 RELOJ DE SOL
def solar(k,n,p,fr,sd):
    g1,g2,li,so,hc,po,ag,tx,bb,bt=p;d=lg('a',[(0,g1),(1,g2)],(0,0,1,1))+som('s',5,8,5,.3,mix(g2,'#000000',.6))+blur('h',1.2)
    cx,cy=70,236;R0=246;a=P(FULL,'url(#a)');A_=[-4,18,40,62,84]  # hoy-2, hoy-1 ...
    sec=lambda a0,a1,r:f'M{cx} {cy}L{cx+r*math.sin(math.radians(a0)):.1f} {cy-r*math.cos(math.radians(a0)):.1f}A{r} {r} 0 0 1 {cx+r*math.sin(math.radians(a1)):.1f} {cy-r*math.cos(math.radians(a1)):.1f}Z'
    ids=[4,38,72] ;now=0 if n=='2' else 1
    for i in range(2):
        if i>=now: a+=P(sec(ids[i]+0,ids[i+1],R0-34),li,f'opacity="{.55 if i==now else .3}"')
    pt=lambda an,r:(cx+r*math.sin(math.radians(an)),cy-r*math.cos(math.radians(an)))
    a+=f'<path d="M{pt(-16,R0-34)[0]:.1f} {pt(-16,R0-34)[1]:.1f}A{R0-34} {R0-34} 0 0 1 {pt(96,R0-34)[0]:.1f} {pt(96,R0-34)[1]:.1f}" fill="none" stroke="{li}" stroke-width="4" stroke-dasharray="2 11" stroke-linecap="round"/>'
    # sombra larga de la planta, hace de aguja
    f=fig(k,(so,so,so),(so,)*4);an=ids[now];z=dict(esp=1.28,mon=1.35,pot=1.3,peq=1.9,len=1.2,are=1.12)[k]
    a+=f'<g transform="translate({cx} {cy}) rotate({an}) scale({z*.62:.2f} {z*1.12:.2f})" opacity=".5" filter="url(#h)">{f}{P("M-26 0L-14 -34H14L26 0Z",so)}</g>'
    x,y=pt(ids[2],R0-34);a+=Ci(round(x),round(y),29,ag)+drop(x,y+1,1.45,'#FFFFFF')
    for i in range(2):
        x,y=pt(ids[i],R0-34);a+=Ci(round(x),round(y),13,tx if i>=now else li)
    # maceta cenital
    ro=''.join(hoja(k,hc[(j+i)%2],0,0,j*360/m+o,s) for i,(m,s,o) in enumerate(((9,.92,0),(7,.66,20),(5,.44,8))) for j in range(m))
    a+=f'<g filter="url(#s)">{Ci(cx,cy,50,po)}{Ci(cx,cy,40,mix(po,"#000000",.45))}</g><g filter="url(#s)">{G(cx,cy,0,dict(esp=.92,mon=.86,pot=.86,peq=.8,len=.92,are=.62)[k],ro)}</g>'
    return fin4(d,a,k,n,fr,158,248,30,tx,bb,bt,f'{NAME[k]} desde arriba, su sombra marca que '+('faltan dos días' if n=='2' else 'falta un día'))
# 5 VUELTAS: la abeja
def abeja(k,n,p,fr,sd):
    b1,b2,hc,tr,tx,bb,bt=p;d=lg('a',[(0,b1),(1,b2)],(0,0,.6,1))+som('s',0,7,7,.24,mix(b2,'#000000',.6));a=P(FULL,'url(#a)')
    zz=dict(esp=1,mon=.92,pot=.92,peq=.78,len=1,are=.85)[k]
    a+=f'<g filter="url(#s)">'+''.join(hoja(k,hc[i%2],x,y,r,s*zz) for i,(x,y,r,s) in enumerate([(-30,346,26,2.45),(412,338,-30,2.55),(186,376,-6,1.95)]))+'</g>'
    if n=='2': L=bez([(-14,150),(40,120),(92,150),(128,172),(176,202),(206,150),(176,118),(146,88),(96,118),(128,172),(156,214),(232,196),(268,150),(300,108),(338,84),(316,54),(294,26),(246,64),(268,120),(280,150),(316,170),(338,176)],20)
    else: L=bez([(-14,120),(50,96),(110,124),(160,160),(224,206),(292,160),(262,104),(232,50),(140,84),(160,160),(174,208),(250,222),(318,186)],22)
    a+=f'<path d="M{"L".join(f"{x:.1f} {y:.1f}" for x,y in L[:-3])}" fill="none" stroke="{tr}" stroke-width="5" stroke-linecap="round" stroke-dasharray="1 12.5"/>'
    x,y=L[-1];x0,y0=L[-4];an=math.degrees(math.atan2(y-y0,x-x0))
    be=El(-4,-20,14,21,'#FFFFFF','opacity=".85" transform="rotate(-18 -4 -8)"')+El(9,-19,12,18,'#FFFFFF','opacity=".7" transform="rotate(14 9 -8)"')+f'<clipPath id="b"><ellipse cx="0" cy="0" rx="26" ry="18"/></clipPath>'+El(0,0,26,18,'#FFC52E')+f'<g clip-path="url(#b)">{R(-14,-20,8,40,"#2A1608")}{R(0,-20,8,40,"#2A1608")}{R(14,-20,14,40,"#2A1608")}{El(0,12,30,9,"#000","opacity=\'.12\'")}</g>'+P('M-25 -4L-36 0L-25 4Z','#2A1608')+Ci(19,-4,3.4,'#FFFFFF')+Ci(20,-4,1.7,'#15101F')+S('M20 -15C24 -26 32 -28 36 -26M14 -17C16 -28 22 -32 27 -32','#2A1608',2.6)
    a+=f'<g filter="url(#s)">{G(round(x),round(y),max(-14,min(14,an)),1.12,be)}</g>'
    return fin4(d,a+P(FULL,'url(#q)'),k,n,fr,25,22,36,tx,bb,bt,f'Una abeja da '+('dos vueltas' if n=='2' else 'una vuelta')+f' antes de llegar a {NAME[k]}',tx2='#FFFFFF') if 0 else fin4(d+lg('q',[(0,bb,0),(1,bb)],(0,.68,0,.8)),a+P(FULL,'url(#q)'),k,n,fr,25,22,36,tx,mix(tr,'#FFFFFF',.0),bt,f'Una abeja da '+('dos vueltas' if n=='2' else 'una vuelta')+f' antes de llegar a {NAME[k]}',tx2='#FFFFFF')
# 6 CARTEL: la palabra, no el número
def palabra(s,x,y,sz,esp=-.02):
    o=[];u=_f['head'].unitsPerEm;k=sz/u
    for ch in s:
        g=_gs[_cm[ord(ch)]];pn=DecomposingRecordingPen(_gs);g.draw(pn);q='';T_=lambda c:f'{x+c[0]*k:.1f} {y-c[1]*k:.1f}'
        for op,a in pn.value:
            if op=='moveTo': q+='M'+T_(a[0])
            elif op=='lineTo': q+='L'+T_(a[0])
            elif op=='curveTo': q+='C'+' '.join(map(T_,a))
            elif op=='qCurveTo':
                for i in range(len(a)-1):
                    e=a[i+1] if i==len(a)-2 else ((a[i][0]+a[i+1][0])/2,(a[i][1]+a[i+1][1])/2);q+='Q'+T_(a[i])+' '+T_(e)
            elif op in('closePath','endPath'): q+='Z'
        o.append((q,x));x+=g.width*k+esp*sz
    return o,x
def cartel(k,n,p,fr,sd):
    b1,b2,le,hc,tx,bb,bt=p;d=lg('a',[(0,b1),(1,b2)],(0,0,1,1))+som('s',3,8,5,.34,mix(b2,'#000000',.7));a=P(FULL,'url(#a)')
    ls=[('Pasado',118),('mañana',118)] if n=='2' else [('Ma',152),('ña',152),('na',152)] if 0 else [('Maña',160),('na.',160)]
    G_=[];y=118 if n=='2' else 142
    for s,sz in ls:
        _,x=palabra(s,0,0,sz);sz=min(sz,sz*336/x) if n=='2' or s=='Maña' else sz;_,x=palabra(s,0,0,sz);o,_=palabra(s,20,y,sz);G_+=o;y+=sz*(.92 if n=='2' else .82)
    a+=''.join(P(q,le) for q,_ in G_)
    zz=dict(esp=1.15,mon=1,pot=1,peq=.82,len=1.1,are=.95)[k]
    if n=='2': tl='M-10 262C40 268 74 246 66 206S70 134 128 132S232 150 262 134S350 118 400 40';L=[(20,262,-130,.5),(62,244,-104,.66),(66,190,-66,.66),(104,134,-28,.6),(170,137,190,.66),(236,142,-8,.62),(296,126,172,.66),(338,102,64,.62),(366,76,-30,.66)];den=(5,)
    else: tl='M-10 60C30 40 50 100 40 160S96 292 190 282S300 210 330 170S372 90 400 84';L=[(14,58,-24,.62),(44,122,-84,.7),(48,214,-70,.7),(100,266,250,.6),(170,280,14,.66),(236,264,128,.66),(284,226,-24,.8),(322,182,84,.72),(356,124,-46,.7)];den=()
    sob=[q for q in range(len(G_)) if q not in den]
    a+=f'<g filter="url(#s)">{S(tl,hc[0][1],7)}{"".join(hoja(k,hc[i%2],x,y_,r,s*zz) for i,(x,y_,r,s) in enumerate(L))}</g>'
    a+=''.join(f'<g filter="url(#s)">{P(G_[i][0],le)}</g>' for i in sob if i<len(G_))
    return fin4(d,a,k,n,'',25,280,20,tx,bb,bt,('Pasado mañana' if n=='2' else 'Mañana')+f' escrito en grande con {NAME[k]} enredada entre las letras')
# 7 CARACOL
def caracol(k,n,p,fr,sd):
    b1,b2,h1,h2,vn,ca,cu,ag,tx,bb,bt=p;d=lg('a',[(0,b1),(1,b2)],(0,0,1,1))+som('s',0,10,8,.28,mix(b2,'#000000',.6))+lg('h',[(0,h1),(1,h2)],(0,0,.3,1));a=P(FULL,'url(#a)')
    # hoja en arco: el camino es el borde de arriba
    C=bez([(-30,250),(70,150),(210,140),(352,226)],60);l=LineString(C);w={'esp':96,'mon':120,'pot':122,'peq':110,'len':64,'are':20}[k]
    lo=[(x-6*math.sin(i/60*3),y+w*math.sin(math.pi*min(1,.28+.72*i/60))**.8) for i,(x,y) in enumerate(C)]
    q=Polygon(C+lo[::-1]).buffer(0)
    if k=='mon':
        q=q.difference(unary_union([affinity.rotate(affinity.scale(Point(x,y).buffer(1),21,8),r) for x,y,r in((70,232,62),(124,222,66),(180,220,72),(232,226,80),(280,236,92))]))
    a+=f'<g filter="url(#s)"><path d="{dp(q)}" fill="url(#h)" fill-rule="evenodd"/></g>'
    d+=f'<clipPath id="g"><path d="{dp(q)}" clip-rule="evenodd"/></clipPath>'
    mid=[(x*.5+u*.5,y*.45+v*.55) for (x,y),(u,v) in zip(C,lo)]
    ve=''.join(f'M{mid[i][0]:.0f} {mid[i][1]:.0f}Q{mid[i][0]+18:.0f} {(mid[i][1]+C[i][1])/2+4:.0f} {C[min(60,i+7)][0]:.0f} {C[min(60,i+7)][1]+9:.0f}M{mid[i][0]:.0f} {mid[i][1]:.0f}Q{mid[i][0]+18:.0f} {(mid[i][1]+lo[i][1])/2:.0f} {lo[min(60,i+7)][0]:.0f} {lo[min(60,i+7)][1]-8:.0f}' for i in range(4,54,7))
    if k=='len': ve=''.join(f'M{C[i][0]:.0f} {C[i][1]:.0f}q12 {w*.25:.0f} -4 {w*.5:.0f}t4 {w*.55:.0f}' for i in range(2,58,4))
    a+=f'<g clip-path="url(#g)">{S("M"+"L".join(f"{x:.0f} {y:.0f}" for x,y in mid),vn,5) if k!="len" else ""}{S(ve,vn if k!="len" else h2,3 if k!="len" else 8,"opacity=\'.75\'")}</g>'+(S('M'+'L'.join(f'{x:.0f} {y:.0f}' for x,y in C),vn,6) if k=='len' else '')
    z=l.length*(.36 if n=='2' else .66);pt=l.interpolate(z);an=ang(l,z)
    tr=[l.interpolate(z*i/30) for i in range(31)];a+=S('M'+'L'.join(f'{q_.x:.1f} {q_.y-1:.1f}' for q_ in tr),'#FFFFFF',6,'opacity=".55"')
    cuerpo=P('M-62 0C-48 -10 -30 -16 0 -16C22 -16 34 -20 38 -36C40 -46 58 -46 60 -32C62 -14 50 0 32 0Z',cu)+S('M44 -40L38 -62M54 -40L60 -60',cu,5)+Ci(38,-64,5.5,cu)+Ci(60,-62,5.5,cu)+Ci(39,-65,2.2,'#1A1020')+Ci(61,-63,2.2,'#1A1020')+S('M48 -24Q53 -20 57 -25',mix(cu,'#000000',.55),2.6)
    sh=Ci(-6,-40,37,ca[0])+Ci(-6,-40,37,'url(#k)');sp='M'+'L'.join(f'{-6+ (32-r*2.05)*math.cos(r*.62+.5):.1f} {-40+(32-r*2.05)*math.sin(r*.62+.5):.1f}' for r in[i*.25 for i in range(60)])
    d+=lg('k',[(0,ca[0]),(1,ca[1])])
    a+=f'<g filter="url(#s)">{G(round(pt.x),round(pt.y+2),an,1.02,cuerpo+sh+S(sp,ca[2],5.5))}</g>'
    e=l.interpolate(l.length);a+=drop(e.x-2,e.y+22,1.55,ag)+S(f'M{e.x-9:.0f} {e.y+27:.0f}q1 8 7 9','#FFFFFF',3,'opacity=".8"')
    return fin4(d,a,k,n,fr,25,22,36,tx,bb,bt,f'Un caracol '+('a mitad de camino' if n=='2' else 'casi al final')+f' de una hoja de {NAME[k]}, hacia una gota')
K_A=('#FFF6EA','#F2542D','#2A1A22','#FFE3D0');K_B=('#FFFFFF','#F5A21C','#E8541E','#FFF2DC');K_C=('#2B2440','#F2B632','#FFFFFF','#6A5A8C')
FQ=[
('Ojos','Ojos · dos abiertos, uno abierto',ojos,[('mon',('#062620','#23946A','#14694E','#0C4A3A','#FFF7D6','#F2A516','#F0FFE4','#FFD65A','#062620'),'Cierro un ojo al día.<br>Quedan dos.','Cierro un ojo al día.<br>Queda uno.'),('pot',('#240A2E','#B0306E','#7C1F5C','#4C1444','#E9FFE8','#2FC48C','#FFEAF4','#8FF0C0','#240A2E'),'Dos ojos, dos días.<br>Te vigilo.','Un ojo, un día.<br>Y sigo vigilando.'),('esp',('#0A143C','#3F78E0','#2850B0','#183478','#FFF3E4','#F2603C','#EAF2FF','#FFB08A','#0A143C'),'Un ojo por día.<br>Me quedan dos.','Un ojo por día.<br>Me queda uno.')]),
('Estanque','Estanque · un pez por día',estanque,[('pot',('#2FB8B0','#07484E','#C8FFF2',[V1,V3],K_A,K_B,'#EFFFFA','#FFC9A8','#07484E'),'Dos peces, dos días.<br>Ellos sí tienen agua.','Un pez, un día.<br>Él nada. Yo, nada.'),('mon',('#4A78E8','#101F66','#CFE0FF',[V3,V2],K_B,K_A,'#EFF4FF','#FFD27A','#101F66'),'Se va un pez al día.<br>Quedan dos.','Se va un pez al día.<br>Queda uno.'),('esp',('#F29A8A','#6E1C44','#FFE9DC',[V2,V4],K_C,K_A,'#FFF0EA','#FFE08A','#6E1C44'),'Dos peces más<br>y me toca agua.','Un pez más<br>y me toca agua.')]),
('Lunas','Lunas · una por noche',lunas,[('are',('#1B1656','#7A3FA0','#FFF6D8','#F2D08A','#3E1F72','#150C38','#FFF3E0','#FFD98A','#150C38'),'Dos lunas más<br>y bebo.','Una luna más<br>y bebo.'),('len',('#062B3E','#1F8A8C','#F2FFF0','#A8E0C4','#0E5058','#04202C','#E8FFF4','#A8F0CC','#04202C'),'Una luna por noche.<br>Faltan dos.','Una luna por noche.<br>Falta una.'),('mon',('#4A0E3A','#F0745A','#FFF1DC','#FFC48A','#7A1C4A','#2E0826','#FFEDE0','#FFC48A','#2E0826'),'Dos lunas, dos días.<br>Luego aúllo.','Una luna, un día.<br>Luego aúllo.')]),
('Solar','Reloj de sol · su sombra es la aguja',solar,[('esp',('#FFE2A6','#FFB45E','#FFF6DA','#A8421C',[V1,V3],'#D9583A','#2F8FE0','#5A1E0C','#5A1E0C','#FFE9C4'),'A dos sombras<br>del agua.','A una<br>sombra.'),('len',('#F3C9E0','#D98AC0','#FFEFF8','#6A1F66',[V2,V1],'#5B3BC0','#1FA7A0','#48104A','#48104A','#FFE4F2'),'Sol tengo.<br>Agua, luego.','Se hace<br>tarde.'),('mon',('#CDEFC4','#86CFA0','#F4FFE8','#175E4C',[V1,V2],'#F2A03A','#2F6FE0','#0C3F34','#0C3F34','#E6FBDC'),'Voy girando.<br>Paciencia.','Ya me da<br>el agua.')]),
('Abeja','Vueltas · la abeja da una por día',abeja,[('esp',('#FFF0B8','#FFC94A',[V1,V3],'#5A2A08','#5A2A08','#0F5C40','#FFF3C4'),'Dos vueltas<br>y aterriza.','Última<br>vuelta.'),('pot',('#FFDCE8','#FF9DBE',[V2,V4],'#7A1240','#7A1240','#0E5A4C','#FFE4EE'),'Ni ella<br>tiene prisa.','Ya la oigo<br>llegar.'),('mon',('#D9EEFF','#8CC4F8',[V3,V1],'#123A7A','#123A7A','#14523A','#E4F3FF'),'Zumba, pero<br>no riega.','Que venga<br>con agua.')]),
('Cartel','Cartel · la palabra en vez del número',cartel,[('pot',('#FF7A5C','#D92A56','#FFF1D8',[V1,V3],'#FFF1D8','#FFF1D8','#A8173F'),'',''),('mon',('#FFD75A','#FFAA2E','#43118A',[V2,V1],'#43118A','#43118A','#FFE9A8'),'',''),('are',('#2F56D8','#1A1F8A','#FFD0E2',[V3,V4],'#FFD0E2','#FFD0E2','#1A1F8A'),'','')]),
('Caracol','Caracol · el agua llega a su ritmo',caracol,[('pot',('#D9F2FF','#8FD0F2','#4FCB84','#14724C','#DDFBC4',('#F58A4A','#C23A3A','#FFE2B8'),'#F7D7B0','#2F8FE0','#0B3C5C','#0B3C5C','#DDF3FF'),'Viene el agua.<br>Sin correr.','Ya casi,<br>campeón.'),('mon',('#FFE4C4','#FFB07A','#2FA880','#0B5548','#CFF5C0',('#8A5CF0','#4A28A8','#F0DFFF'),'#F2C9D8','#2F7FE0','#5A1C10','#5A1C10','#FFEAD2'),'Ha salido.<br>Ya es algo.','Un esfuerzo<br>más.'),('len',('#E4DAFF','#B49AF5','#3FB884','#0F5E4C','#FFE06A',('#FF7FA8','#C22E68','#FFE6EE'),'#FFE3BC','#2F7FE0','#2A1266','#2A1266','#EFE8FF'),'Me adelanta<br>un caracol.','Hasta él<br>llega antes.')]),
]
def main(sel=None):
    os.makedirs('project4',exist_ok=True)
    loc="<style>@font-face{font-family:Gabarito;src:url(file:///home/claude/nuevos/node_modules/@fontsource-variable/gabarito/files/gabarito-latin-wght-normal.woff2);font-weight:400 900}body{margin:0}</style>"
    for j,(f,nm,fn,L) in enumerate(FQ):
        ws=[]
        for i,(k,p,f2,f1) in enumerate(L): ws+=[fn(k,'2',p,f2,i*7+3),fn(k,'1',p,f1,i*7+4)]
        s,h=bd(f,nm,ws);open(f'y_{f}.html','w').write('<html><meta charset=utf-8>'+loc+'<body>'+re.search(r'</helmet>(.*?)</x-dc>',s,re.S).group(1));open(f'y_{f}.h','w').write(str(h));open(f'project4/{f}.dc.html','w').write(s);print(f,len(s))
if __name__=='__main__': main()
