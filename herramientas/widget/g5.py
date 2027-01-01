_s=open('/home/claude/cuenta/g4.py').read();exec(_s[:_s.index('\ndef main(sel=None)')])
_cb=TTFont('/home/claude/cuenta/node_modules/@fontsource/caveat-brush/files/caveat-brush-latin-400-normal.woff2');_cg=_cb.getGlyphSet();_cc=_cb.getBestCmap()
def mano(s,x,y,sz):
    k=sz/_cb['head'].unitsPerEm;q=''
    for ch in s:
        g=_cg[_cc[ord(ch)]];pn=DecomposingRecordingPen(_cg);g.draw(pn);T_=lambda c:f'{x+c[0]*k:.1f} {y-c[1]*k:.1f}'
        for op,a in pn.value:
            if op=='moveTo': q+='M'+T_(a[0])
            elif op=='lineTo': q+='L'+T_(a[0])
            elif op=='curveTo': q+='C'+' '.join(map(T_,a))
            elif op=='qCurveTo':
                a=[z for z in a if z]
                for i in range(len(a)-1):
                    e=a[i+1] if i==len(a)-2 else ((a[i][0]+a[i+1][0])/2,(a[i][1]+a[i+1][1])/2);q+='Q'+T_(a[i])+' '+T_(e)
            elif op in('closePath','endPath'): q+='Z'
        x+=g.width*k
    return q,x
ZH=dict(esp=1.2,mon=1,pot=1,peq=.8,len=1.15,are=.95)
fade=lambda c,a,b,i='b':lg(i,[(0,c,0),(1,c)],(0,a,0,b))
def hojas(k,hc,L): return ''.join(hoja(k,hc[i%2],x,y,r,s*ZH[k]) for i,(x,y,r,s) in enumerate(L))
# 1 MARGARITA
def margarita(k,n,p,fr,sd):
    b1,b2,pe,pe2,di,di2,hc,tx,bb,bt=p;d=lg('a',[(0,b1),(1,b2)],(0,0,.5,1))+som('s',2,8,6,.28,mix(b2,'#000000',.7))+rg('d',[(0,mix(di,'#FFFFFF',.35)),(1,di)],'cx=".4" cy=".35" r=".75"')+lg('p',[(0,pe2),(.55,pe),(1,pe)],(0,1,0,0))+fade(b2,.52,.7)
    cx,cy=190,122;a=P(FULL,'url(#a)')+f'<g filter="url(#s)">{S(f"M{cx} {cy}C{cx+6} 210 {cx-14} 260 {cx-6} 420",hc[0][1],13)}{hojas(k,hc,[(cx-6,262,-74,1.35),(cx-2,248,70,1.3)])}</g>'
    pt='M0 6C-12 2 -23 -34 -20 -76C-18 -100 -8 -108 0 -98C8 -108 18 -100 20 -76C23 -34 12 2 0 6Z'
    pet=lambda x,y,r_,q=1,sx=1:f'<g transform="translate({x:.0f} {y:.0f}) rotate({r_}) scale({sx*q:.2f} {q})">'+P(pt,pe)+P('M0 6C12 2 23 -34 20 -76C18 -100 8 -108 0 -98C4 -60 4 -30 0 6Z',pe2,'opacity=".7"')+S('M-7 -10C-10 -40 -9 -64 -7 -82',pe2,2.4)+'</g>'
    M=14;viv={2:(2,11),1:(2,)}[int(n)];g=''
    for i in range(M):
        an=i*360/M+4;x=cx+40*math.sin(math.radians(an));y=cy-40*math.cos(math.radians(an))
        g+=pet(x,y,round(an),1.0) if i in viv else f'<g transform="translate({x:.0f} {y:.0f}) rotate({an:.0f})">{P("M-7 6C-9 -4 -8 -9 -6 -14L-2 -10L2 -16L6 -11C8 -6 8 -2 7 6Z",mix(pe2,b2,.18))}</g>'
    a+=f'<g filter="url(#s)">{g}</g><g filter="url(#s)">{Ci(cx,cy,46,"url(#d)")}</g>'
    for j in range(1,112):
        q=4.1*math.sqrt(j);t_=j*2.39996;a+=Ci(round(cx+q*math.cos(t_),1),round(cy+q*math.sin(t_),1),2.1,di2,'opacity=".55"') if q<43 else ''
    cae=[(16,64,-150,.8,.85),(356,150,150,.82,.8),(76,214,-100,.84,.75),(330,232,70,.84,.7),(30,170,20,.7,.7)]+([] if n=='2' else [(96,96,-128,.86,.9)])
    a+='<g filter="url(#s)">'+''.join(pet(x,y,q,w,sx) for x,y,q,w,sx in cae)+'</g>'+P(FULL,'url(#b)')
    return fin4(d,a,k,n,fr,25,244,34,tx,bb,bt,f'Una margarita con {"dos pétalos" if n=="2" else "un pétalo"}')
# 2 CRISÁLIDAS
def maripo(c1,c2,c3):
    w=P('M2 -4C10 -40 44 -58 62 -44C74 -32 58 -6 30 2C52 4 58 24 44 36C28 46 6 28 2 6Z',c1)+P('M8 -8C16 -32 40 -46 52 -38C60 -30 46 -10 26 -3Z',c2)+P('M10 6C30 8 44 18 36 28C26 34 12 22 8 10Z',c2)+Ci(53,-37,4.2,c3)+Ci(60,-28,3.2,c3)+Ci(40,28,4,c3)
    return w+f'<g transform="scale(-1 1)">{w}</g>'+El(0,0,4.2,20,'#1C1226')+Ci(0,-21,5,'#1C1226')+S('M-2 -24C-6 -36 -12 -40 -17 -40M2 -24C6 -36 12 -40 17 -40','#1C1226',2.4)
def crisalidas(k,n,p,fr,sd):
    b1,b2,ra,c1,c2,m1,m2,hc,tx,bb,bt=p;d=rg('a',[(0,b1),(1,b2)],'cx=".5" cy=".3" r=".9"')+som('s',3,9,6,.28,mix(b2,'#000000',.7))+lg('c',[(0,c1),(1,c2)],(0,0,1,1))+fade(b2,.5,.7)
    a=P(FULL,'url(#a)')+f'<g filter="url(#s)">{S("M-10 40C70 22 120 58 196 44S320 20 396 46",ra,11)}{hojas(k,hc,[(20,38,28,.95),(66,40,196,.8),(352,36,-24,.9),(312,34,168,.8),(196,46,8,.62)])}</g>'
    cu=lambda x,y,s,r:G(x,y,r,s,S('M0 -8V6',ra,4)+P('M0 4C16 8 26 28 24 52C22 78 10 98 0 110C-10 98 -22 78 -24 52C-26 28 -16 8 0 4Z','url(#c)')+P('M0 4C16 8 26 28 24 52C22 78 10 98 0 110C6 84 8 40 0 4Z',mix(c2,'#000000',.4),'opacity=".28"')+S('M-22 38Q0 50 22 38M-23 54Q0 66 23 54M-20 70Q0 81 20 70M-15 85Q0 93 15 85',mix(c2,'#000000',.3),2.6,'opacity=".6"')+S('M-13 22C-18 34 -18 44 -16 54','#FFFFFF',4,'opacity=".6"')+Ci(-7,20,2.4,'#FFE9A0')+Ci(3,17,2.4,'#FFE9A0')+Ci(12,21,2.4,'#FFE9A0'))
    va=lambda x,y,s,r:G(x,y,r,s,S('M0 -8V6',ra,4)+P('M0 4C16 8 26 28 24 52L16 46L12 62L4 50L-4 66L-10 52L-18 62L-24 52C-26 28 -16 8 0 4Z','url(#c)','opacity=".6"'))
    X=[(98,54),(196,58),(292,42)]
    if n=='2': cs=cu(*X[0],1.12,3)+cu(*X[1],1.12,-2)+va(*X[2],1.12,2);mr=G(306,158,24,1.02,maripo(m1,m2,'#FFFFFF'))
    else: cs=va(*X[0],1.12,3)+cu(*X[1],1.24,-2)+va(*X[2],1.12,2);mr=G(306,158,24,1.02,maripo(m1,m2,'#FFFFFF'))+G(76,176,-28,.86,maripo(m2,m1,'#FFFFFF'))
    a+=f'<g filter="url(#s)">{cs}</g><g filter="url(#s)">{mr}</g>'+P(FULL,'url(#b)')
    return fin4(d,a,k,n,fr,25,244,34,tx,bb,bt,f'{"Dos crisálidas" if n=="2" else "Una crisálida"} por abrirse en {NAME[k]}')
# 3 PIZARRA
def pizarra(k,n,p,fr,sd):
    bo1,bo2,ma1,ma2,tz,re_,bb,bt=p;L=fr.split('|');d=lg('a',[(0,bo1),(1,bo2)],(0,0,1,1))+lg('m',[(0,ma1),(1,ma2)],(0,0,1,1))+f'<filter id="t" x="-5%" y="-5%" width="110%" height="110%"><feTurbulence type="fractalNoise" baseFrequency=".75" numOctaves="2" seed="{sd}" result="n"/><feColorMatrix in="n" type="matrix" values="0 0 0 0 1 0 0 0 0 1 0 0 0 0 1 0 0 0 -2.6 2.05" result="m"/><feComposite in="SourceGraphic" in2="m" operator="in"/></filter>'+blur('f',22)
    a=P(FULL,'url(#m)')+S('M0 30H380M0 392H380M14 0V410M366 0V410',mix(ma2,'#000000',.4),1.6,'opacity=".35"')+R(22,22,336,288,mix(ma2,'#000000',.55),20)+R(26,26,328,280,'url(#a)',16)
    a+=f'<g filter="url(#f)" opacity=".13">{El(120,120,90,30,tz)}{El(270,230,90,34,tz)}</g>'
    # dibujo de tiza de la planta
    g=''
    if k=='are': g=G(304,290,0,.62,''.join(palm(tz,0,2,x1,y1,b_,34,11,.1,3) for x1,y1,b_ in((-78,-62,20),(78,-60,-20),(-34,-112,12),(36,-110,-12))))
    else: g=''.join(f'<g transform="translate({x} {y}) rotate({r}) scale({s*ZH[k]:.2f})"><path d="{SIL[k]}" fill="{tz}" fill-opacity=".16" stroke="{tz}" stroke-width="{3/s:.1f}" stroke-linejoin="round"/><path d="{VEN.get(k,"M0 0V-88")}" fill="none" stroke="{tz}" stroke-width="{2/s:.1f}" stroke-linecap="round"/></g>' for x,y,r,s in(((302,296,8,1.0),) if k=='mon' else ((300,296,-36,.62),(308,296,34,.64),(304,294,-2,.76))))
    tt='';y=88 if n=='2' else 106;st=62 if n=='2' else 80
    for i,l in enumerate(L):
        sz=52 if n=='2' else 62;_,w=mano(l,0,0,sz);sz=min(sz,sz*(300 if i<len(L)-1 else 232)/w);q,x=mano(l,48,y+i*st,sz);ul=i==len(L)-1;tt+=P(q,re_ if ul else tz)
        if ul: tt+=S(f'M50 {y+i*st+15}C{90} {y+i*st+9} {x-60:.0f} {y+i*st+20} {x-4:.0f} {y+i*st+12}',re_,5)
    a+=f'<g filter="url(#t)">{g}{tt}</g>'+R(60,302,66,8,tz,4,'opacity=".9"')+R(134,303,26,7,re_,3.5)
    return fin4(d,a,k,n,'',25,280,20,tz,bb,bt,'Pizarra: '+', '.join(L))
# 4 PASOS
def pasos(k,n,p,fr,sd):
    g1,g2,ln,hu,hc,po,tx,bb,bt=p;d=lg('a',[(0,g1),(1,g2)],(0,0,1,1))+som('s',5,8,5,.3,mix(g2,'#000000',.6))+fade(g2,.5,.72);a=P(FULL,'url(#a)')
    a+='<g transform="rotate(-24 190 150)">'+S(''.join(f'M{x} -200V600' for x in range(-80,480,74))+''.join(f'M-200 {y}H600' for y in range(-160,560,74)),ln,3,'opacity=".6"')+'</g>'
    so='M0 -44C15 -44 23 -32 22 -16C21 0 14 6 14 14H-13C-13 4 -21 -2 -21 -18C-21 -34 -13 -44 0 -44Z';ta='M-13 22H14C15 36 11 46 1 46C-10 46 -14 36 -13 22Z'
    zu=P(so+ta,hu)+S('M-15 -28H16M-18 -18H18M-17 -8H17M-13 2H13M-9 31H10M-8 39H8',g1,3.4,'opacity=".75"')
    hue=f'<path d="{so}{ta}" fill="none" stroke="{hu}" stroke-width="4.4" stroke-dasharray="1 9" stroke-linecap="round"/>'
    Q=[(26,186,50),(82,212,62),(118,136,54),(184,156,60)];he=4-int(n)
    a+=''.join(G(x,y,r,1.02,(zu if i<he else hue)) if i%2 else f'<g transform="translate({x} {y}) rotate({r}) scale(-1.02 1.02)">{zu if i<he else hue}</g>' for i,(x,y,r) in enumerate(Q))
    cx,cy=308,78;ro=''.join(hoja(k,hc[(j+i)%2],0,0,j*360/m+o,s) for i,(m,s,o) in enumerate(((9,.86,0),(7,.62,20),(5,.42,8))) for j in range(m))
    a+=f'<g filter="url(#s)">{Ci(cx,cy,48,po)}{Ci(cx,cy,38,mix(po,"#000000",.45))}</g><g filter="url(#s)">{G(cx,cy,0,dict(esp=.95,mon=.88,pot=.88,peq=.8,len=.95,are=.62)[k],ro)}</g>'+P(FULL,'url(#b)')
    return fin4(d,a,k,n,fr,25,246,34,tx,bb,bt,f'Huellas hacia {NAME[k]}: {"faltan dos pasos" if n=="2" else "falta un paso"}')
# 5 VELAS
def velas(k,n,p,fr,sd):
    o1,o2,gl,ce,ce2,ll,hc,me,tx,bb,bt=p;L=[(84,96),(296,128)] if n=='2' else [(296,116)];d=lg('a',[(0,o1),(1,o2)])+blur('f',26)+blur('h',2)+som('s',0,8,8,.4,'#000000')+lg('l',[(0,'#FFFBE0'),(.5,'#FFD75A'),(1,'#FF8A2E')])+fade(me,.56,.68)
    X=[(84,150),(190,186),(296,128)];act=[0,2] if n=='2' else [2];a=P(FULL,'url(#a)')
    for i in act: x,h=X[i];a+=f'<g filter="url(#f)">{Ci(x,238-h*.62-34,112,gl,"opacity=\'.5\'")}{Ci(x,238-h*.62-34,58,gl,"opacity=\'.75\'")}</g>'
    a+=G(196,244,0,dict(esp=1.15,mon=1.2,pot=1.15,peq=1.55,len=1.15,are=1.1)[k],fig(k,hc,(mix(ce,hc[1],.25),mix(ce,hc[1],.45),ll,hc[1])))
    a+=P('M0 236H380V410H0Z',me)+S('M0 236H380',mix(me,gl,.35),3)
    for i,(x,h) in enumerate(X):
        t_=238-h*.62;on=i in act;w=21;co=ce if on else mix(ce,o1,.45);c2=ce2 if on else mix(ce2,o1,.5)
        a+=El(x,246,44,9,'#000000','opacity=".28"')+P(f'M{x-w} {t_+6}Q{x-w} {t_-2} {x-w+9} {t_}T{x+3} {t_-1}T{x+w} {t_+5}V244Q{x} 252 {x-w} 244Z',co)+P(f'M{x+4} {t_}T{x+w} {t_+5}V244Q{x+12} 249 {x+4} 249Z',c2,'opacity=".7"')+P(f'M{x-w} {t_+4}C{x-w-3} {t_+26} {x-w+2} {t_+38} {x-w+6} {t_+34}S{x-w+8} {t_+14} {x-w+12} {t_+3}Z',mix(co,'#FFFFFF',.35))+S(f'M{x} {t_}V{t_-12}','#2A1A1A',3.4)
        if on: a+=P(f'M{x} {t_-62}C{x+7} {t_-44} {x+17} {t_-34} {x+15} {t_-20}C{x+13} {t_-6} {x-13} {t_-6} {x-15} {t_-20}C{x-17} {t_-32} {x-5} {t_-42} {x} {t_-62}Z','url(#l)')+El(x,t_-17,6,9,'#FFFFFF','opacity=".85"')
        else: a+=S(f'M{x} {t_-16}C{x-14} {t_-32} {x+12} {t_-44} {x-2} {t_-62}S{x+8} {t_-84} {x} {t_-96}',ce,4,'opacity=".3" filter="url(#h)"')
    a+=P(FULL,'url(#b)')
    return fin4(d,a,k,n,fr,25,252,33,tx,bb,bt,f'{"Dos velas encendidas" if n=="2" else "Una vela encendida"} junto a {NAME[k]}')
# 6 ESCALERA
def escalera(k,n,p,fr,sd):
    b1,b2,t1,l1,r1,ag,hc,po,tx,bb,bt=p;d=lg('a',[(0,b1),(1,b2)],(0,0,.3,1))+lg('g',[(0,mix(ag,'#FFFFFF',.45)),(1,ag)])+som('s',0,6,5,.25,mix(b2,'#000000',.7));a=P(FULL,'url(#a)')
    cs,sn=.866,.5;U=58;HH=31;ox,oy=258,268
    iso=lambda x,y,z:(ox+(x-y)*cs,oy+(x+y)*sn-z)
    pg=lambda L,c:P('M'+'L'.join(f'{x:.1f} {y:.1f}' for x,y in L)+'Z',c)
    def caja(x,y,w,l,h,q=0): c=(t1,l1,r1);return pg([iso(x,y+l,h),iso(x+w,y+l,h),iso(x+w,y+l,q),iso(x,y+l,q)],c[1])+pg([iso(x+w,y,h),iso(x+w,y+l,h),iso(x+w,y+l,q),iso(x+w,y,q)],c[2])+pg([iso(x,y,h),iso(x+w,y,h),iso(x+w,y+l,h),iso(x,y+l,h)],c[0])
    A=78;o='';N=3
    a+=pg([iso(-N*U-30,-24,0),iso(92,-24,0),iso(92,A+34,0),iso(-N*U-30,A+34,0)],mix(b2,'#FFFFFF',.22))
    # escalones: el más alto al fondo izquierda, bajan hacia la planta
    for i in range(N): a+=caja(-(N-i)*U,0,U,A,(N-i)*HH)
    pl=iso(56,A/2-12,0);a+=El(pl[0],pl[1],34,12,'#000000','opacity=".2"')+potted(k,round(pl[0]),round(pl[1]+5),dict(esp=.56,mon=.54,pot=.5,peq=.7,len=.58,are=.52)[k],hc,po,54,40)
    s=int(n);q=iso(-(s-.5)*U,A/2,s*HH);x,y=q
    for j in range(N,s,-1):
        x0,y0=iso(-(j-.5)*U,A/2,j*HH);a+=El(round(x0,1),round(y0,1),15,6,ag,'opacity=".5"')
    a+=El(round(x),round(y+1),20,7,'#000000','opacity=".22"')+G(round(x),round(y),0,1,P('M0 -66C7 -46 25 -32 25 -16C25 2 12 7 0 7C-12 7 -25 2 -25 -16C-25 -32 -7 -46 0 -66Z','url(#g)')+S('M-15 -18C-14 -26 -10 -32 -6 -37','#FFFFFF',4.5,'opacity=".85"')+Ci(4,-15,3.3,'#0B1E3A')+Ci(15,-15,3.3,'#0B1E3A')+S('M6 -7Q10 -4 14 -7','#0B1E3A',2.6))
    for j in range(s,0,-1): 
        x0,y0=iso(-(j-.5)*U+U,A/2,(j-1)*HH)
        if j-1>0: a+=El(round(x0,1),round(y0,1),13,5.4,'none',f'stroke="{ag}" stroke-width="2.6" stroke-dasharray="4 5"')
    return fin4(d,a,k,n,fr,25,22,33,tx,bb,bt,f'Una gota baja la escalera hacia {NAME[k]}: {"le quedan dos escalones" if n=="2" else "le queda un escalón"}')
# 7 OLAS
def olas(k,n,p,fr,sd):
    s1,s2,so,w1,w2,w3,es,ar,hc,bb,bt,tx=p;d=lg('a',[(0,s1),(1,s2)],(0,0,0,.6))+lg('w',[(0,w1),(1,w2)],(0,0,0,1))+som('s',0,-3,6,.22,mix(w3,'#000000',.6));a=P(FULL,'url(#a)')+P('M0 250H380V410H0Z',w3)+f'<g transform="translate(-14 26) scale(1.1)">'+Ci(196,150,52,so)
    a+=P('M0 186C40 176 60 192 100 186S180 178 220 186 300 192 380 182V410H0Z',mix(w1,s2,.55))+P('M0 204C40 196 70 212 120 204S220 196 260 206 330 210 380 200V410H0Z',mix(w1,s2,.28))
    def ola(x,y,s): # cresta que rompe hacia la derecha
        c='M-92 60C-60 58 -46 10 -18 -26C2 -52 40 -58 62 -34C76 -18 72 2 56 8C58 -8 46 -20 30 -14C10 -6 12 30 40 60Z'
        e='M-18 -26C2 -52 40 -58 62 -34C76 -18 72 2 56 8C58 -8 46 -20 30 -14C24 -22 12 -26 -4 -18C-12 -14 -22 -4 -30 8C-28 -4 -24 -18 -18 -26Z'
        return G(x,y,0,s,P(c,'url(#w)')+S('M-58 48C-40 32 -28 6 -12 -10M-30 54C-18 38 -10 18 0 2M-4 56C-2 42 0 30 4 20',w3,3.4,'opacity=".6"')+P(e,es)+Ci(66,14,5,es)+Ci(50,20,3.6,es)+Ci(74,-2,3.4,es)+Ci(60,28,3,es))
    # orilla con la planta
    a+=P('M250 262C286 226 330 212 392 210V330H250Z',ar)+G(312,232,3,dict(esp=.66,mon=.66,pot=.6,peq=.86,len=.68,are=.62)[k],fig(k,hc))
    bx=62 if n=='2' else 108;barco=P('M-46 0H46L30 24H-30Z','#FFFFFF')+P('M0 -44L26 0H-26Z','#F1F4F8')+P('M0 -44L26 0H0Z','#D4DDE8')+P('M-46 0L-10 0L-30 24Z','#E3E9F0')+drop(0,-60,1.15,'#2F8FE8')
    a+=f'<g filter="url(#s)">{G(bx,190,-6,.98,barco)}</g>'
    a+=(ola(146,212,.94)+ola(238,220,.86)) if n=='2' else ola(222,214,1.04)
    a+=f'<g filter="url(#s)">{P("M-10 226C30 214 60 236 104 230S190 246 240 250 330 262 392 250V420H-10Z","url(#w)")}</g>'+S('M-10 240C30 230 60 248 104 242S190 258 240 262 330 274 392 262',es,3.4,'opacity=".7"')+P('M-10 258C40 246 90 270 150 262S270 278 392 268V420H-10Z',w3)+'</g>'
    return fin4(d,a,k,n,fr,25,22,33,tx,bb,bt,f'Un barco trae agua a {NAME[k]}: {"faltan dos olas" if n=="2" else "falta una ola"}',tx2='#FFFFFF')
# 8 PARTITURA
def partitura(k,n,p,fr,sd):
    b1,b2,li,no,si,ag,hc,tx,bb,bt=p;d=lg('a',[(0,b1),(1,b2)],(0,0,1,1))+som('s',2,7,5,.26,mix(b2,'#000000',.7));a=P(FULL,'url(#a)')
    f=lambda x:204+22*math.sin(x/62+.4);sp=27
    ln=lambda o:'M'+'L'.join(f'{x} {f(x)+o:.1f}' for x in range(-10,396,6))
    B_=[8,112,214,316]
    for b in range(3):
        if b>=3-int(n):
            q=[(x,f(x)-2*sp) for x in range(B_[b]+5,B_[b+1]-3,5)]+[(x,f(x)+2*sp) for x in range(B_[b+1]-5,B_[b]+4,-5)];a+=P('M'+'L'.join(f'{x} {y:.1f}' for x,y in q)+'Z',si,'opacity=".28"')
    a+=''.join(S(ln(o*sp),li,3.2) for o in(-2,-1,0,1,2))
    a+=''.join(S(f'M{x} {f(x)-2*sp:.1f}V{f(x)+2*sp:.1f}',li,4) for x in B_[1:])
    def nota(x,g,up,i):
        y=f(x)+g*sp;s=.74;h=hoja(k,hc[i%2],0,0,62,s*ZH[k]*.92);return S(f'M{x} {y:.0f}V{y-84 if up else y+84:.0f}',no,5)+G(x,round(y),0,1,h)
    ns_=''
    for b in range(3-int(n)):
        x0=B_[b];N_=[(x0+20,1.2,1,0),(x0+58,-.2,1,1)] if b==0 else [(x0+18,.2,1,1),(x0+56,1.0,1,0)]
        ns_+=''.join(nota(*q) for q in N_);xa,xb=N_[0][0],N_[1][0];ns_+=P(f'M{xa-2.5} {f(xa)+N_[0][1]*sp-86:.0f}L{xb+2.5} {f(xb)+N_[1][1]*sp-86:.0f}v13L{xa-2.5} {f(xa)+N_[0][1]*sp-70:.0f}Z',no)
    for b in range(3-int(n),3):
        x=(B_[b]+B_[b+1])/2;y=f(x)-sp;ns_+=R(round(x-27),round(y),54,21,no,3)+S(f'M{x-36:.0f} {y:.0f}H{x+36:.0f}',no,4)
    a+=f'<g filter="url(#s)">{ns_}{drop(349,f(349)+4,2.5,ag)}</g>'+S(f'M338 {f(349)+16:.0f}q2 9 9 10','#FFFFFF',3.4,'opacity=".85"')
    return fin4(d,a,k,n,fr,25,22,33,tx,bb,bt,f'Partitura con {"dos compases" if n=="2" else "un compás"} de silencio antes del agua')
P0=('#FFF3DC','#FFFFFF','#9A8C74')
F8=[
('Margarita','Margarita · un pétalo por día',margarita,[('esp',('#8FD6F2','#1F5FA8','#FFFFFF','#CFE0F2','#FFC93A','#C9761A',[V3,V1],'#F0FAFF','#FFD65A','#143E78'),'Me riega. No me riega.<br>Quedan dos.','Me riega. No me riega.<br>Queda uno.'),('mon',('#FFC78A','#A82A4E','#FFF1E2','#FFC9B4','#7A2E5C','#3E0F34',[V1,V2],'#FFF0E6','#FFD98A','#6A1434'),'Dos pétalos, dos días.<br>Sale que sí.','Un pétalo, un día.<br>Sale que sí.'),('pot',('#C9B2FF','#3A2390','#FFD6EC','#F29AC8','#FFD75A','#C98A1E',[V3,V4],'#F4EDFF','#FFB8DC','#2A1670'),'Un pétalo al día.<br>Me quedan dos.','Un pétalo al día.<br>Me queda uno.')]),
('Crisalidas','Crisálidas · se abre una al día',crisalidas,[('mon',('#E9F7B8','#2F7A4A','#6A4426','#B9E86A','#4FA04A','#FF7A3C','#FFC24A',[V2,V1],'#F6FFE4','#FFE07A','#1A4A2C'),'Se abre una al día.<br>Quedan dos.','Se abre una al día.<br>Queda una.'),('pot',('#FFD9C9','#B8405E','#5A2438','#FFC86A','#E8703A','#5A6CF0','#A9C8FF',[V1,V3],'#FFF0EA','#FFD98A','#6E1A38'),'Quedan dos capullos.<br>Tres, contándote.','Queda un capullo.<br>Dos, contándote.'),('are',('#CFE4FF','#2A3E9A','#3A2A5C','#D8C2FF','#8A62E0','#FF6FA8','#FFD0E0',[V3,V4],'#EEF3FF','#FFC2DC','#1C2A74'),'Dos por salir.<br>Luego, agua.','Una por salir.<br>Luego, agua.')]),
('Pizarra','Pizarra · el menú del día',pizarra,[('mon',('#2F4A42','#1C302C','#C98A52','#8A5228','#F6F3E6','#FFD65A','#F6F3E6','#5A3014'),'Hoy: nada.|Mañana: nada.|Pasado: agua.','Hoy: nada.|Mañana: agua.'),('esp',('#2C3350','#1A1F36','#E3B27A','#A8703C','#F2F0FF','#7FE0F2','#F2F0FF','#4A2A12'),'Primero: aire.|Segundo: aire.|Postre: agua.','Primero: aire.|Postre: agua.'),('len',('#4A2436','#2C1220','#8A5A44','#52301F','#FFF1EC','#FF9AB8','#FFF1EC','#3A1A14'),'Hoy no.|Mañana tampoco.|Pasado, agua.','Hoy no.|Mañana, agua.')]),
('Pasos','Pasos · uno por día',pasos,[('esp',('#F7DFA8','#C9823C','#E8BE7A','#7A4214',[V1,V3],'#D9583A','#3E1C06','#3E1C06','#FFE9C4'),'Estás a dos pasos.<br>Literal.','Estás a un paso.<br>Literal.'),('pot',('#BFE6DC','#3F9C90','#8CCFC2','#0C4F4C',[V2,V1],'#F08A4A','#042E2C','#043A38','#DDFBF2'),'Dos pasos, dos días.<br>Trae agua.','Un paso, un día.<br>Trae agua.'),('mon',('#E0D4FF','#8E74DE','#C0ACF5','#38207E',[V3,V1],'#FFC24A','#1E0E54','#240F60','#EFE8FF'),'Un paso al día.<br>Te faltan dos.','Un paso al día.<br>Te falta uno.')]),
('Velas','Velas · una por noche',velas,[('are',('#2A1030','#5A1E3A','#FF9A4A','#FFE9CC','#E8B48A','#FFD75A',('#B0586E','#74324E','#FFB59A'),'#1E0A1C','#FFEBD8','#FFC46E','#3A1028'),'A dos velas.<br>Y sin agua.','A una vela.<br>Peor me lo pones.'),('mon',('#0C1E3A','#1C4660','#FFB45A','#FFF3D8','#D9C09A','#FFD75A',('#3F7A72','#1F4E56','#A8D8B0'),'#081428','#EAF4FF','#FFD084','#0C2440'),'Soplo una cada noche.<br>Quedan dos.','Soplo una cada noche.<br>Queda una.'),('esp',('#241446','#5A2E86','#FF8AB0','#FFE6F0','#E0A8C8','#FFD75A',('#6A52B8','#3E2A80','#C9A8F5'),'#170B30','#F6ECFF','#FFB4D4','#2A1450'),'Dos velas, dos noches.<br>Romántico. Seco.','Una vela, una noche.<br>Romántico. Seco.')]),
('Escalera','Escalera · la gota baja un peldaño al día',escalera,[('pot',('#FFE3D0','#FFA68A','#FFF4EA','#E8705A','#C2405A','#2F9BF0',V1,P0,'#6A1430','#6A1430','#FFE6DA'),'Baja un peldaño al día.<br>Le quedan dos.','Baja un peldaño al día.<br>Le queda uno.'),('len',('#D6F0FF','#7FB8F2','#FFFFFF','#8FA8F0','#5A6CD0','#1F86E8',V2,('#FFB04A','#FFC97A','#B8641A'),'#14246A','#14246A','#E2EEFF'),'Dos escalones, dos días.<br>No la empujes.','Un escalón, un día.<br>No la empujes.'),('are',('#F1F7C4','#A8D47A','#FFFDE8','#5FB08A','#2F7E74','#2A8CF0',V1,P0,'#12443C','#12443C','#F0FAD0'),'Viene andando.<br>Le quedan dos.','Viene andando.<br>Le queda uno.')]),
('Olas','Olas · el agua viene por mar',olas,[('are',('#FFC58A','#FFEBC0','#FF6A4A','#2FA6C0','#12628E','#0B3E66','#FFFFFF','#F2C27A',V1,'#FFD98A','#0B3E66','#6A1E1A'),'Dos olas y<br>llega el agua.','Una ola y<br>llega el agua.'),('mon',('#F2B8E0','#FFE3EE','#FFF3C0','#6A78E8','#3A3CB0','#231F78','#FFFFFF','#FFD2A0',V2,'#FFC2DC','#231F78','#54206A'),'Viene por mar.<br>Faltan dos olas.','Viene por mar.<br>Falta una ola.'),('pot',('#9FE0E8','#E6FBE4','#FFD24A','#2FB49C','#0F766E','#084A4C','#FFFFFF','#F4D08A',V3,'#FFE07A','#084A4C','#0A4A52'),'Una ola al día.<br>Quedan dos.','Una ola al día.<br>Queda una.')]),
]
def main():
    os.makedirs('project5',exist_ok=True)
    loc="<style>@font-face{font-family:Gabarito;src:url(file:///home/claude/nuevos/node_modules/@fontsource-variable/gabarito/files/gabarito-latin-wght-normal.woff2);font-weight:400 900}body{margin:0}</style>"
    for f,nm,fn,L in F8:
        ws=[]
        for i,(k,p,f2,f1) in enumerate(L): ws+=[fn(k,'2',p,f2,i*7+3),fn(k,'1',p,f1,i*7+4)]
        s,h=bd(f,nm,ws);open(f'z_{f}.html','w').write('<html><meta charset=utf-8>'+loc+'<body>'+re.search(r'</helmet>(.*?)</x-dc>',s,re.S).group(1));open(f'z_{f}.h','w').write(str(h));open(f'project5/{f}.dc.html','w').write(s);print(f,len(s))
if __name__=='__main__': main()
