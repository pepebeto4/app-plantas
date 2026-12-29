import math,random,json,sys
W,H=380,410
def P(d,f,x=''): return f'<path d="{d}" fill="{f}" {x}/>'
def S(d,c,w,x=''): return f'<path d="{d}" fill="none" stroke="{c}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round" {x}/>'
def G(x,y,a,s,c,sx=None): return f'<g transform="translate({x} {y}) rotate({a}) scale({sx if sx else s} {s})">{c}</g>'
def ell(cx,cy,rx,ry,a):
    r=math.radians(a);dx,dy=rx*math.cos(r),rx*math.sin(r)
    return f'M{cx-dx:.1f} {cy-dy:.1f}A{rx} {ry} {a} 1 0 {cx+dx:.1f} {cy+dy:.1f}A{rx} {ry} {a} 1 0 {cx-dx:.1f} {cy-dy:.1f}Z'
# hojas: base en 0,0, punta hacia arriba, largo 100. a=mitad clara, b=mitad oscura, v=nervio
def heart(a,b,v):
    R='M0 0C8 13 38 16 47 -8C56 -38 26 -72 0 -100Z';L='M0 0C-8 13 -38 16 -47 -8C-56 -38 -26 -72 0 -100Z'
    return P(L,a)+P(R,b)+S('M0 2C2 -30 1 -60 0 -88',v,2.6)+S('M1 -14C-12 -18 -22 -20 -33 -16M1 -36C-9 -42 -17 -45 -27 -44M1 -14C14 -18 24 -20 34 -16M1 -36C10 -42 18 -45 27 -44',v,1.6,'opacity=".7"')
def spath(a,b,v):
    L='M0 0C-26 -10 -34 -52 0 -100Z';R='M0 0C26 -10 34 -52 0 -100Z'
    return P(L,a)+P(R,b)+S('M0 6L0 -90',v,2.2)+S('M0 -14C-8 -22 -14 -30 -18 -40M0 -34C-6 -42 -11 -50 -14 -58M0 -14C8 -22 14 -30 18 -40M0 -34C6 -42 11 -50 14 -58',v,1.3,'opacity=".6"')
def monst(a,b,v):
    hs=[(24,-18,13,4.6,-24),(28,-37,13,5,-34),(24,-57,11.5,4.6,-44),(15,-75,8,3.6,-54),(9,-29,4.5,2.2,-40),(8,-50,4,2,-50)]
    hR=''.join(ell(*h) for h in hs);hL=''.join(ell(-x,y+3,rx,ry,-r) for x,y,rx,ry,r in hs)
    R='M0 0C20 10 47 -4 49 -36C51 -70 26 -92 0 -104Z';L='M0 0C-20 10 -47 -4 -49 -36C-51 -70 -26 -92 0 -104Z'
    return P(L+hL,a,'fill-rule="evenodd"')+P(R+hR,b,'fill-rule="evenodd"')+S('M0 8C2 -30 1 -60 0 -94',v,2.4)
def frond(a,b,v,n=11):
    o='';
    for i in range(n):
        t=i/(n-1);y=-12-t*82;l=(34*math.sin(math.pi*(.22+.7*t))+8);an=62-38*t
        for s,c in((-1,a),(1,b)):
            o+=G(0,round(y,1),s*an,round(l/100,3),P('M0 0C-13 -22 -11 -70 0 -100C11 -70 13 -22 0 0Z',c),round(l/100*1.25,3))
    return o+S('M0 10L0 -92',v,2.2)
def snake(a,b,v):
    o=P('M-13 0C-19 -38 -13 -78 0 -100C13 -78 19 -38 13 0Z',v)+P('M-9.5 0C-15 -38 -9.5 -76 0 -94C9.5 -76 15 -38 9.5 0Z',a)
    for y in(-12,-26,-40,-54,-67,-78): 
        w=11.5 if y>-60 else 8 if y>-70 else 5.5
        o+=S(f'M{-w} {y}Q{-w/2} {y-5} 0 {y}T{w} {y}',b,3.4)
    return o
def droop(x,y,x2,y2,bend,c,w): return S(f'M{x} {y}Q{bend[0]} {bend[1]} {x2} {y2}',c,w)
def lg(i,stops,v=(0,0,0,1)):
    return f'<linearGradient id="{i}" x1="{v[0]}" y1="{v[1]}" x2="{v[2]}" y2="{v[3]}">'+''.join(f'<stop offset="{o}" stop-color="{c}"{f" stop-opacity=\"{q[0]}\"" if q else ""}/>' for o,c,*q in stops)+'</linearGradient>'
def rg(i,stops,c='cx=".5" cy=".5" r=".5"'):
    return f'<radialGradient id="{i}" {c}>'+''.join(f'<stop offset="{o}" stop-color="{k}"{f" stop-opacity=\"{q[0]}\"" if q else ""}/>' for o,k,*q in stops)+'</radialGradient>'
def T(x,y,t,size,color,extra='',w=None,tag='div'):
    return f'<{tag} style="position:absolute;left:{x}px;top:{y}px;margin:0;font-size:{size}px;color:{color};'+(f'width:{w}px;' if w else 'white-space:nowrap;')+f'{extra}">{t}</{tag}>'
def B(x,y,w,h,bg,fg,size=28,extra='',label='Regada'):
    return f'<button type="button" style="position:absolute;left:{x}px;top:{y}px;width:{w}px;height:{h}px;border:0;border-radius:{h/2}px;background:{bg};color:{fg};font-family:inherit;font-size:{size}px;font-weight:800;cursor:pointer;{extra}">{label}</button>'
def widget(defs,art,html,alt):
    return f'<div style="position:relative;width:{W}px;height:{H}px;border-radius:60px;overflow:hidden;flex:none">\n<svg width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="{alt}" style="position:absolute;left:0;top:0;display:block"><defs>{defs}</defs>{art}</svg>\n{html}\n</div>'

# ---------- A · ESQUEJE: la tarjeta es el frasco, el nivel de agua es el tiempo
def roots(x,y,n,l,c,seed,w=2.6):
    random.seed(seed);o=''
    for i in range(n):
        dx=(i-(n-1)/2)*13+random.uniform(-4,4);L=l*random.uniform(.65,1)
        o+=S(f'M{x} {y}C{x+dx*.3:.0f} {y+L*.3:.0f} {x+dx*1.5:.0f} {y+L*.55:.0f} {x+dx:.0f} {y+L:.0f}',c,w)
        o+=S(f'M{x+dx*.95:.0f} {y+L*.55:.0f}q{6 if i%2 else -6} 7 {10 if i%2 else -10} 15',c,1.6)
    return o
def esq(st):
    if st=='sed':
        d=lg('a1',[(0,'#FFB25E'),(.7,'#F4662F'),(1,'#E2481F')])+lg('a2',[(0,'#1F7F68'),(1,'#0A3D35')])
        y=296
        c=('#FFD968','#E9A52C','#A85A12')
        a=P(f'M0 0H{W}V{H}H0Z','url(#a1)')
        a+=S('M284 236C288 170 296 92 262 62C246 50 226 58 216 78','#8A4A12',7)+S('M288 150C304 118 326 112 338 130','#8A4A12',5)+S('M287 176C274 154 256 150 244 166','#8A4A12',5)
        a+=G(217,75,190,.98,heart(*c),.84)+G(337,128,172,.96,heart(*c),.8)+G(245,164,186,.72,heart(*c),.6)
        a+=roots(284,232,6,118,'#7A3A0E',4,3)
        a+=P(f'M0 {y}C70 {y-9} 120 {y+8} 190 {y}S310 {y-8} {W} {y}V{H}H0Z','url(#a2)','opacity=".93"')+S(f'M0 {y}C70 {y-9} 120 {y+8} 190 {y}S310 {y-8} {W} {y}','#BFF3D6',3.5)
        h=T(24,-8,'2',212,'#3A0F05','font-weight:800;font-stretch:75%;line-height:1;letter-spacing:-.04em')
        h+=T(29,194,'días tarde',28,'#3A0F05','font-weight:800;line-height:1')+T(29,238,'Poto',38,'#3A0F05','font-weight:800;line-height:1')
        h+=B(22,322,336,66,'#D8F56A','#0A3D35',30)
        return widget(d,a,h,'Esqueje de poto mustio, con el agua casi agotada')
    d=lg('a3',[(0,'#F7F3C2'),(1,'#CDE58A')])+lg('a4',[(0,'#23936F'),(.55,'#0F5F4C'),(1,'#083B33')])
    y=178;c=('#3FB56F','#17784C','#CFF29A')
    a=P(f'M0 0H{W}V{H}H0Z','url(#a3)')
    a+=S('M268 190C268 150 262 120 246 92','#17784C',7)+S('M268 164C284 132 300 120 318 112','#17784C',5)+S('M267 150C240 138 210 140 186 126','#17784C',5)
    a+=G(186,127,-74,1.02,heart(*c))+G(317,113,46,1.0,heart(*c))+G(247,96,-8,1.02,heart('#59CB82','#239058','#E4FBB4'))
    a+=P(f'M0 {y}C80 {y-11} 130 {y+10} 200 {y}S320 {y-9} {W} {y}V{H}H0Z','url(#a4)')
    a+=S(f'M0 {y}C80 {y-11} 130 {y+10} 200 {y}S320 {y-9} {W} {y}','#D9FBC0',3.5)
    a+=S('M276 184C278 200 279 212 280 226','#8FE3A8',7,'opacity=".85"')+f'<g opacity=".8">{roots(280,222,7,136,"#A9EDBB",9,2.8)}</g>'
    a+=''.join(f'<circle cx="{x}" cy="{q}" r="{r}" fill="none" stroke="#A9EDBB" stroke-width="2" opacity=".6"/>' for x,q,r in((346,262,6),(338,238,3.5),(222,212,4)))
    h=T(28,218,'Crece<br>mientras<br>no miras.',43,'#F6FBD8','font-weight:800;font-stretch:88%;line-height:1;letter-spacing:-.015em')
    h+=T(29,361,'Poto · en 4 días',24,'#C4EFC9','font-weight:600;line-height:1')
    return widget(d,a,h,'Esqueje de poto frondoso con el agua alta')

# ---------- B · CENITAL: la maceta vista desde arriba
def cen(st):
    cx,cy=190,172
    if st=='sed':
        d=rg('b1',[(0,'#FFC94A'),(1,'#F08A1D')],'cx=".5" cy=".42" r=".75"')
        a=P(f'M0 0H{W}V{H}H0Z','url(#b1)')
        c1=('#C8571F','#8E2F12','#FFC25C');c2=('#A33B14','#6E210C','#F29A3A')
        for i in range(8): a+=G(cx,cy,i*45+24+(i%3)*5,[2.0,1.8,2.1,1.9][i%4],spath(*c2),1.6)
        for i in range(8): a+=G(cx,cy,i*45-2+(i%3)*5,[1.82,2.02,1.74][i%3],spath(*c1),1.5)
        rim,rim2,soil,ink='#5A1230','#7A1E42','#2B0716','#FFE9B8'
    else:
        d=rg('b2',[(0,'#1B7A55'),(1,'#06382B')],'cx=".5" cy=".5" r=".75"');cy=205
        a=P(f'M0 0H{W}V{H}H0Z','url(#b2)')
        c1=('#A6EA6A','#4DB452','#F0FFC0');c2=('#3FA65A','#1C7544','#A6EA6A')
        for i in range(9): a+=G(cx,cy,i*40+20,2.75,spath(*c2),2.15)
        for i in range(9): a+=G(cx,cy,i*40,2.12,spath(*c1),1.85)
        rim,rim2,soil,ink='#F6EFD9','#FFFFFF','#0A3B2C','#F6EFD9'
    k=st
    d+=rg('bs'+k,[(0,'#000000',.42),(.8,'#000000',.34),(1,'#000000',0)])
    a+=f'<circle cx="{cx+5}" cy="{cy+9}" r="146" fill="url(#bs{k})"/><circle cx="{cx}" cy="{cy}" r="127" fill="{rim}"/><circle cx="{cx}" cy="{cy}" r="123" fill="none" stroke="{rim2}" stroke-width="3"/><circle cx="{cx}" cy="{cy}" r="93" fill="{soil}"/>'
    d+=f'<path id="bp{k}" d="M{cx-102} {cy}A102 102 0 0 1 {cx+102} {cy}"/><path id="bq{k}" d="M{cx-118} {cy}A118 118 0 0 0 {cx+118} {cy}"/>'
    tc='#FFE9B8' if st=='sed' else '#0A3B2C'
    tt=lambda p,t:f'<text font-size="21" font-weight="700" letter-spacing="1.5" fill="{tc}" text-anchor="middle"><textPath href="#{p}{k}" startOffset="50%">{t}</textPath></text>'
    a+=tt('bp','ESPATIFILO')
    if st=='sed':
        h=T(cx-93,cy-72,'2',116,'#FFC94A','font-weight:800;line-height:1;text-align:center',186)+T(cx-93,cy+42,'días tarde',20,ink,'font-weight:600;line-height:1;text-align:center',186)
        h+=B(22,322,336,66,'#2B0716','#FFE9B8',25)
    else:
        a+=tt('bq','EN 4 DÍAS')
        h=T(cx-88,cy-45,'Sin<br>dramas.<br>Todavía.',28,ink,'font-weight:700;line-height:1.08;text-align:center',176)
    return widget(d,a,h,'Espatifilo visto desde arriba, '+('con hojas secas' if st=='sed' else 'frondoso'))

# ---------- C · JARDÍN: seis tallos, la altura es el tiempo que queda
def jar(st):
    sed=st=='sed'
    base=318 if sed else 350
    if sed:
        d=lg('c1',[(0,'#3B1350'),(.5,'#B02A5B'),(1,'#FF8A4C')])+lg('c2',[(0,'#FFE08A'),(1,'#FF7A45')])
        a=P(f'M0 0H{W}V{H}H0Z','url(#c1)')+'<circle cx="262" cy="206" r="92" fill="url(#c2)"/>'
        gr,st1,st2='#210A2E','#210A2E','#3A1246'; days=[0,2,4,7,3,5]
    else:
        d=lg('c3',[(0,'#0B2B4A'),(.6,'#14655F'),(1,'#5FBF7A')])+rg('c4',[(0,'#FFF9DC'),(1,'#F3E6A6')])
        a=P(f'M0 0H{W}V{H}H0Z','url(#c3)')+'<circle cx="306" cy="78" r="44" fill="url(#c4)"/>'
        gr,st1,st2='#06211F','#06211F','#0E3A34'; days=[3,5,6,9,4,7]
    kinds=[spath,monst,heart,snake,frond,heart];xs=[44,102,162,220,279,337]
    top=[26,26]
    for i,(k,x,n) in enumerate(zip(kinds,xs,days)):
        hgt=(16+n*17) if sed else (n*17+4)
        lf={spath:.72,monst:.62,heart:.56,snake:1.0,frond:.92}[k]
        if i==5: lf=.46
        if sed and i==0:
            c=('#D9F56A','#8FD13F','#3A6B12')
            a+=S(f'M{x} {base+4}V{base-34}','#8FD13F',5)+G(x,base-30,8,.62,spath(*c))+G(x-1,base-10,-52,.5,spath(*c))+G(x+1,base-10,56,.5,spath(*c))
            continue
        if k is snake:
            tot=(hgt+58)/100
            a+=G(x-10,base+4,-9,tot*.72,snake(st1,st2,st2),.62)+G(x+11,base+4,9,tot*.6,snake(st1,st2,st2),.62)+G(x,base+4,0,tot,snake(st1,st2,st2),.85)
        else:
            sw=6 if i%2 else -6
            a+=S(f'M{x} {base+4}C{x+sw} {base-hgt*.4:.0f} {x-sw} {base-hgt*.7:.0f} {x} {base-hgt}',st1,4.5)
            if hgt>50 and k is not frond: a+=G(x,base-hgt*.45,64 if i%2 else -64,lf*.6,k(st1,st2,st2))
            a+=G(x,base-hgt,(-7 if i%2 else 7),lf,k(st1,st2,st2))
    a+=P(f'M0 {base}C90 {base-8} 250 {base+7} {W} {base-3}V{H}H0Z',gr)
    ny=base+10
    if sed:
        h=T(28,22,'HOY',88,'#FFE9C2','font-weight:900;line-height:1;letter-spacing:-.02em')+T(30,108,'Espatifilo',32,'#FFE9C2','font-weight:700;line-height:1')
        h+=B(22,330,336,64,'#FFC22E','#210A2E',30)
    else:
        h=T(28,28,'Nadie te<br>necesita hoy.',38,'#FFF9DC','font-weight:800;line-height:1.02;letter-spacing:-.01em')
        for x,n in zip(xs,days): h+=T(x-20,ny+8,str(n),24,'#F3E6A6' if n==min(days) else '#9FD8B4','font-weight:800;line-height:1;text-align:center',40)
    return widget(d,a,h,'Las seis plantas como tallos; la altura indica los días que quedan')

# ---------- D · SELLO
def stamp_path(x,y,w,h,r,nx,ny):
    sx,sy=w/nx,h/ny;p=f'M{x} {y}'
    def edge(n,dx,dy,step):
        o=''
        for _ in range(n):
            g=(step-2*r)/2
            o+=f'l{dx*g:.2f} {dy*g:.2f}a{r} {r} 0 0 0 {dx*2*r:.2f} {dy*2*r:.2f}l{dx*g:.2f} {dy*g:.2f}'
        return o
    return p+edge(nx,1,0,sx)+edge(ny,0,1,sy)+edge(nx,-1,0,sx)+edge(ny,0,-1,sy)+'Z'
def sel(st):
    sed=st=='sed'
    if sed:
        d=lg('d1',[(0,'#2B4BDB'),(1,'#16289A')],(0,0,1,1))+lg('d2',[(0,'#FFC94D'),(1,'#F98B2B')])
        a=P(f'M0 0H{W}V{H}H0Z','url(#d1)');x,y,w,h_=36,24,308,282;fill='url(#d2)';nx,ny=14,13
        lf=G(246,240,14,1.92,monst('#C23A1E','#8F1F1A','#FFC94D'))
        ink='#5A0F14'
    else:
        d=lg('d3',[(0,'#FF9FB8'),(1,'#F5688F')],(0,0,1,1))+lg('d4',[(0,'#0F6B4F'),(1,'#064032')])
        a=P(f'M0 0H{W}V{H}H0Z','url(#d3)');x,y,w,h_=36,24,308,362;fill='url(#d4)';nx,ny=14,16
        lf=G(236,262,14,2.12,monst('#8FE388','#3FB36A','#EFFFC4'))
        ink='#EFFFC4'
    sh=stamp_path(x,y,w,h_,7,nx,ny)
    k=st
    d+=f'<clipPath id="dc{k}"><rect x="{x+18}" y="{y+18}" width="{w-36}" height="{h_-36}" rx="4"/></clipPath>'
    rot=f'rotate(-2.5 190 {y+h_/2})'
    a+=f'<g transform="{rot}"><path d="{sh}" fill="#000" opacity=".22" transform="translate(4 9)"/><path d="{sh}" fill="#FFF8E6"/><g clip-path="url(#dc{k})"><rect x="{x+18}" y="{y+18}" width="{w-36}" height="{h_-36}" fill="{fill}"/>{lf}</g></g>'
    if sed:
        # matasellos
        a+=f'<g transform="rotate(-14 282 246)" fill="none" stroke="#1B2FA8" stroke-width="3.6" opacity=".92"><circle cx="276" cy="244" r="49" fill="#FFF8E6" fill-opacity=".88"/><circle cx="276" cy="244" r="41" stroke-width="2"/></g>'
        h=f'<div style="position:absolute;left:0;top:0;width:{W}px;height:320px;transform:rotate(-2.5deg);transform-origin:190px {y+h_/2}px">'
        h+=T(64,44,'−2',84,ink,'line-height:1;letter-spacing:-.05em')+T(68,140,'días<br>tarde',26,ink,'line-height:1.05')
        h+=T(67,252,'Monstera',28,ink,'line-height:1')+'</div>'
        h+=T(228,221,'REGAR<br>29 DIC',22,'#1B2FA8',"font-family:'Bricolage Grotesque',sans-serif;font-weight:800;font-stretch:75%;line-height:1.05;text-align:center;transform:rotate(-14deg)",96)
        h+=B(22,328,336,62,'#FFC94D','#16206B',28,'font-weight:400')
    else:
        h=f'<div style="position:absolute;left:0;top:0;width:{W}px;height:{H}px;transform:rotate(-2.5deg);transform-origin:190px {y+h_/2}px">'
        h+=T(66,44,'4',84,ink,'line-height:1')+T(68,146,'días',26,ink,'line-height:1')
        h+=T(67,292,'Trepa sola.<br>Tú, a lo tuyo.',30,ink,'line-height:1.1')+'</div>'
    return widget(d,a,h,'Sello de correos con una hoja de monstera')

# ---------- E · INJERTO: la planta trepa por la cifra
def inj(st):
    sed=st=='sed';k=st
    if sed:
        d=lg('e1',[(0,'#FF6A45'),(1,'#D4144B')],(0,0,1,1))+lg('e3',[(0,'#FFE3E0'),(1,'#FFB3BE')])
        a=P(f'M0 0H{W}V{H}H0Z','url(#e1)');n,nx,ny,fs,fill='1',150,254,306,'url(#e3)'
        c=('#8BE86A','#2E9E4C','#0C4A2C');vc='#0E5A34'
        v='M392 58C330 30 268 70 222 104C160 150 76 120 70 170C66 214 150 196 214 206C262 214 282 246 330 236'
        fr=[(0,0,380,172)]
        lv=[(330,45,196,.8,0),(262,76,20,.78,0),(84,166,-84,.8,1),(326,232,70,.8,1),(262,212,10,.6,1)]
    else:
        d=lg('e2',[(0,'#E4D8FF'),(1,'#B094FA')],(0,0,1,1))+lg('e4',[(0,'#3B1B8F'),(1,'#22085E')])
        a=P(f'M0 0H{W}V{H}H0Z','url(#e2)');n,nx,ny,fs,fill='4',178,262,318,'url(#e4)'
        c=('#7BE36F','#2FA856','#0C5B34');vc='#127A41'
        v='M392 40C340 20 312 84 262 92C196 104 178 60 126 82C70 106 26 150 58 178C100 210 190 176 240 188C290 200 300 236 352 226'
        fr=[(0,0,380,132)]
        lv=[(346,35,200,.84,0),(306,68,-30,.7,0),(236,94,186,.56,1),(122,84,-38,.8,0),(46,140,-150,.66,0),(66,184,196,.7,1),(300,214,168,.72,1),(350,226,84,.7,1)]
    d+=f'<clipPath id="ec{k}">'+''.join(f'<rect x="{x}" y="{y}" width="{w}" height="{h}"/>' for x,y,w,h in fr)+'</clipPath>'
    num=f'<text x="{nx}" y="{ny}" font-size="{fs}" text-anchor="middle" fill="{fill}" style="font-family:Anybody,sans-serif;font-weight:900;font-stretch:125%">{n}</text>'
    a+=S(v,vc,7)+''.join(G(x,y,r,s,heart(*c)) for x,y,r,s,f in lv if not f)
    a+=num+f'<g clip-path="url(#ec{k})">{S(v,vc,7)}</g>'+''.join(G(x,y,r,s,heart(*c)) for x,y,r,s,f in lv if f)
    if sed:
        h=T(28,274,'día queda · Poto',28,'#FFF1F3','font-weight:800;font-stretch:90%;line-height:1')+B(22,322,336,66,'#FFD95A','#5C0B26',28,'font-weight:900;font-stretch:110%')
    else:
        h=T(28,296,'Hasta el poto<br>pasa de ti.',34,'#22085E','font-weight:900;font-stretch:90%;line-height:1.02')+T(29,370,'Poto · en 4 días',22,'#3B1B8F','font-weight:700;line-height:1;font-stretch:90%')
    return widget(d,a,h,'Un poto trepa por la cifra de los días')

BR="'Bricolage Grotesque',system-ui,sans-serif"
C=[('Esqueje','Esqueje',esq,BR,'Bricolage+Grotesque:opsz,wdth,wght@12..96,75..100,200..800'),
('Cenital','Cenital',cen,"Unbounded,system-ui,sans-serif",'Unbounded:wght@200..900'),
('Jardin','Jardín',jar,"Gabarito,system-ui,sans-serif",'Gabarito:wght@400..900'),
('Sello','Sello',sel,"'Young Serif',Georgia,serif",'Young+Serif|Bricolage+Grotesque:opsz,wdth,wght@12..96,75..100,200..800'),
('Injerto','Injerto',inj,"Anybody,system-ui,sans-serif",'Anybody:wdth,wght@50..150,100..900')]
FW,FH=900,490
def board(f,title,fn,font,gf):
    link='https://fonts.googleapis.com/css2?'+'&amp;'.join('family='+g for g in gf.split('|'))+'&amp;display=swap'
    pv=json.dumps({"$preview":{"width":FW,"height":FH}})
    return f"""<!doctype html>
<html lang="es">
<head>
<meta charset="utf-8">
<title>{title}</title>
<script src="./support.js"></script>
</head>
<body>
<x-dc>
<helmet>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link href="{link}" rel="stylesheet">
<style>
body{{margin:0}}
</style>
</helmet>
<div style="width:{FW}px;height:{FH}px;box-sizing:border-box;padding:40px 50px;background:#20251F;font-family:{font};display:flex;gap:40px;align-items:center">
{fn('sed')}
{fn('calma')}
</div>
</x-dc>
<script type="text/x-dc" data-dc-script data-props='{pv}'>
class Component extends DCLogic {{
renderVals() {{
return {{}};
}}
}}
</script>
</body>
</html>
"""
import re
F='file:///home/claude/nuevos/node_modules/'
loc=f"""<style>@font-face{{font-family:'Bricolage Grotesque';src:url({F}@fontsource-variable/bricolage-grotesque/files/bricolage-grotesque-latin-standard-normal.woff2);font-weight:200 800;font-stretch:75% 100%}}
@font-face{{font-family:Unbounded;src:url({F}@fontsource-variable/unbounded/files/unbounded-latin-wght-normal.woff2);font-weight:200 900}}
@font-face{{font-family:Gabarito;src:url({F}@fontsource-variable/gabarito/files/gabarito-latin-wght-normal.woff2);font-weight:400 900}}
@font-face{{font-family:'Young Serif';src:url({F}@fontsource/young-serif/files/young-serif-latin-400-normal.woff2)}}
@font-face{{font-family:Anybody;src:url({F}@fontsource-variable/anybody/files/anybody-latin-standard-normal.woff2);font-weight:100 900;font-stretch:50% 150%}}body{{margin:0}}</style>"""
pv='<html><meta charset=utf-8>'+loc+'<body style="width:1800px;display:flex;flex-wrap:wrap">'
for f,t,fn,font,gf in C:
    s=board(f,t,fn,font,gf);open(f'project/{f}.dc.html','w').write(s)
    pv+=re.search(r'</helmet>(.*?)</x-dc>',s,re.S).group(1)
open('pv.html','w').write(pv)
