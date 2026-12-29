import re,json,math
src=open('gen.py').read(); exec(src[:src.index('# ---------- A')])
exec(src[src.index('def stamp_path'):src.index('def sel(')])
def R(x,y,w,h,f,r=0,e=''): return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{f}" {e}/>'
def Ci(x,y,r,f,e=''): return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{f}" {e}/>'
def El(x,y,a,b,f,e=''): return f'<ellipse cx="{x}" cy="{y}" rx="{a}" ry="{b}" fill="{f}" {e}/>'
FULL=f'M0 0H{W}V{H}H0Z'
FL='M0 0C-28 -4 -45 -34 -39 -60C-33 -84 -10 -90 2 -110C10 -92 33 -84 39 -60C45 -34 28 -4 0 0Z'
def flor(a,b,sp,sd): return P(FL,a)+P('M0 0C28 -4 45 -34 39 -60C33 -84 10 -92 2 -110C6 -70 4 -30 0 0Z',b)+R(-6,-62,12,50,sp,6)+R(1,-60,5,46,sd,3)
def pot(x,y,w,h,c,r,k):  # x centro, y base
    return P(f'M{x-w*.42} {y-h}H{x+w*.42}L{x+w*.33} {y-6}Q{x+w*.32} {y} {x+w*.26} {y}H{x-w*.26}Q{x-w*.32} {y} {x-w*.33} {y-6}Z',c)+P(f'M{x+w*.08} {y-h}H{x+w*.42}L{x+w*.33} {y-6}Q{x+w*.32} {y} {x+w*.26} {y}H{x+w*.05}Z',k,'opacity=".35"')+R(x-w/2,y-h-h*.1,w,h*.27,r,h*.07)
def text(cx,y,w,t,s,c,e=''): return T(cx-w/2,y,t,s,c,'line-height:1;text-align:center;'+e,w)

def palm(c,x0,y0,x1,y1,bend,L,n=17,wd=.085,rw=5):
    # hoja de palmera: raquis curvo y foliolos finos separados
    mx,my=(x0+x1)/2,(y0+y1)/2;dx,dy=x1-x0,y1-y0;q=math.hypot(dx,dy);cx_,cy_=mx-dy/q*bend,my+dx/q*bend
    o=S(f'M{x0} {y0}Q{cx_:.0f} {cy_:.0f} {x1} {y1}',c,rw)
    for i in range(n):
        t=.14+.86*i/(n-1);px_=(1-t)**2*x0+2*t*(1-t)*cx_+t*t*x1;py=(1-t)**2*y0+2*t*(1-t)*cy_+t*t*y1
        tx=2*(1-t)*(cx_-x0)+2*t*(x1-cx_);ty=2*(1-t)*(cy_-y0)+2*t*(y1-cy_);an=math.degrees(math.atan2(tx,-ty))
        l=L*(.42+.62*math.sin(math.pi*min(1,.18+.78*t)));sp=58-34*t
        for sg in(-1,1):
            if i==n-1 and sg==1: continue
            aa=an+sg*(sp if i<n-1 else 0);w=l*wd
            o+=f'<path d="M0 0C{-w:.1f} {-l*.3:.0f} {-w*.8:.1f} {-l*.75:.0f} {sg*l*.05:.1f} {-l:.0f}C{w*.8:.1f} {-l*.75:.0f} {w:.1f} {-l*.3:.0f} 0 0Z" fill="{c}" transform="translate({px_:.1f} {py:.1f}) rotate({aa:.0f})"/>'
    return o

# 1 ESPATIFILO · Drama
def drama(st):
    sed=st=='sed';k='dr'+st
    bg=('#3A0B2B','#16040F') if sed else ('#0E4B47','#05211F')
    cu=('#E0263F','#7E0A22')
    d=lg(k+'a',[(0,bg[0]),(1,bg[1])])+lg(k+'l',[(0,'#FFF3C4',.62),(1,'#FFF3C4',.10)])
    a=P(FULL,f'url(#{k}a)')+P(f'M160 0H220L336 {306 if sed else 372}H44Z',f'url(#{k}l)')
    fy=304 if sed else 366
    a+=P(f'M0 {fy-14}H{W}V{H}H0Z','#7A3E1D' if sed else '#5F3A1E')+El(190,fy,142,17,'#FFE9A8','opacity=".55"')
    if sed:
        g=('#B9A24A','#7F6A22','#E7D68A')
        for x2,y2,bx,by,r,s in((86,250,120,196,200,.62),(120,226,140,196,190,.5),(296,252,262,196,160,.62),(258,226,240,196,172,.5)):
            a+=S(f'M190 262Q{bx} {by} {x2} {y2-6}',g[1],4)+G(x2,y2-8,r,s,spath(*g))
        a+=S('M190 262C196 196 238 176 246 214','#A58E3C',4.5)+G(246,212,176,.6,flor('#FFF6E2','#E8D3B0','#E0A02E','#B97A16'))
        a+=pot(190,304,62,42,'#EFE4D2','#FFF8EA','#8C7A62')
    else:
        g=('#5FCB7C','#23894F','#D6F7B8')
        for r,s in((-62,.98),(-38,1.2),(38,1.2),(62,.98),(-14,1.25),(18,1.22)): a+=S(f'M190 316L{190+math.sin(math.radians(r))*34:.0f} {316-math.cos(math.radians(r))*34:.0f}',g[1],4)+G(190+math.sin(math.radians(r))*26,316-math.cos(math.radians(r))*26,r,s,spath(*g))
        for x,y,r,s in((150,236,-14,.62),(228,222,12,.7)): a+=S(f'M190 318Q{(190+x)/2} {y+50} {x} {y}','#2F9A5A',5)+G(x,y,r,s,flor('#FFFFFF','#E3EEDC','#F5C33B','#D79A1C'))
        a+=pot(190,370,84,56,'#EFE4D2','#FFF8EA','#8C7A62')
    for sgn,x in((1,0),(-1,W)):
        for i,(x0,wd) in enumerate(((0,26),(20,24),(38,20))):
            f=cu[0] if i%2==0 else '#B8152F'
            q=x+sgn*x0;a+=P(f'M{q} 0H{q+sgn*wd}C{q+sgn*(wd+6)} 150 {q+sgn*(wd-16)} 250 {q+sgn*(wd-14-x0*.35):.0f} {H}H{q}Z',f)
            a+=S(f'M{q+sgn*(wd-4)} 0C{q+sgn*(wd+2)} 150 {q+sgn*(wd-19)} 250 {q+sgn*(wd-18-x0*.35):.0f} {H}',cu[1],3,'opacity=".6"')
    a+=''.join(P(f'M{i*76-1} -2H{i*76+77}V14C{i*76+72} 46 {i*76+4} 46 {i*76-1} 14Z',cu[0] if i%2 else '#C81B36')+S(f'M{i*76} 15C{i*76+5} 46 {i*76+71} 46 {i*76+76} 15','#FFC94D',4) for i in range(5))
    if sed: h=text(190,44,240,'2',112,'#FFF3D6')+text(190,152,240,'días de drama',27,'#FFF3D6')+B(22,326,336,62,'#FFC94D','#3A0B2B',28,'font-weight:400')
    else: h=text(190,52,270,'Hoy no hay<br>función.',36,'#FFF3D6')+T(0,378,'Espatifilo · en 4 días',20,'#FFF3D6','line-height:1;text-align:center;font-weight:400',W)
    return widget(d,a,h,'Espatifilo en un escenario')
# 2 ESPATIFILO · Flor
def florw(st):
    sed=st=='sed';k='fl'+st
    if sed:
        d=lg(k+'a',[(0,'#F7A1A8'),(1,'#D8476B')])+lg(k+'w',[(0,'#FFFFFF'),(1,'#FFF9EE')])+lg(k+'x',[(0,'#F9EBDD'),(1,'#F3DDCB')])
        g=('#2F9E5E','#17703F','#A7E58B');rot=13;sc=3.55;by=402;ink='#5A0F2E'
    else:
        d=lg(k+'a',[(0,'#1E7A4F'),(1,'#0A3D2B')])+lg(k+'w',[(0,'#FFFFFF'),(1,'#F4F9EC')])+lg(k+'x',[(0,'#EEF4E4'),(1,'#D7E6CC')])
        g=('#46B96A','#2A8B4E','#A7E58B');rot=-5;sc=3.75;by=424;ink='#0A3D2B'
    a=P(FULL,f'url(#{k}a)')
    for x,y,r,s in((60,430,-22,3.3),(330,440,20,3.2),(20,440,-48,2.6),(370,440,50,2.6)): a+=G(x,y,r,s,spath(*g))
    a+=G(196,by+8,rot,sc,P(FL,'#04140E','opacity=".25"'))+G(188,by,rot,sc,P(FL,f'url(#{k}w)')+P('M0 0C28 -4 45 -34 39 -60C33 -84 10 -92 2 -110C6 -70 4 -30 0 0Z',f'url(#{k}x)'))
    if sed:
        h=text(206,104,220,'HOY',98,ink,'letter-spacing:-.03em')+text(200,200,240,'pide agua',44,ink,'font-style:italic')+text(196,254,240,'Espatifilo',29,ink)+B(22,326,336,62,'#5A0F2E','#FFE6D6',32,'font-weight:400')
    else:
        a+=G(182,416,-5,1,R(-15,-104,30,120,'#F5C33B',15)+R(2,-100,12,112,'#DC9F20',6)+''.join(Ci(-7+(i%2)*9,-92+i*12,2.6,'#FFE9A0') for i in range(9)))
        h=text(180,128,250,'Bandera<br>blanca.<br>Por ahora.',48,ink,'line-height:.98')+text(180,280,220,'en 3 días',27,ink,'font-style:italic')
    return widget(d,a,h,'Flor blanca de espatifilo a gran tamaño')
# 3 MONSTERA · Agujeros
def aguj(st):
    sed=st=='sed';k='ag'+st
    if sed: d=lg(k+'a',[(0,'#FFF3B0'),(1,'#FFD04F')])+lg(k+'b',[(0,'#5DB53C'),(1,'#17632F')],(0,0,1,1));v='#C9F08A';ink='#17451F'
    else: d=lg(k+'a',[(0,'#FFE3EC'),(1,'#FFB3CB')])+lg(k+'b',[(0,'#1FA06A'),(1,'#075B45')],(0,0,1,1));v='#7FE0A0';ink='#064034'
    hs=[(328,225,44,14,-24),(306,322,44,14,-14),(346,150,30,11,-34),(62,300,44,14,14),(118,356,48,15,10),(158,22,36,11,-6)]
    big='M34 176C26 96 96 48 168 56C246 62 280 118 262 176C246 232 190 250 132 248C76 246 40 226 34 176Z'
    lf=FULL+big+''.join(ell(*h) for h in hs)
    a=P(FULL,f'url(#{k}a)')+P(lf,'#000','fill-rule="evenodd" opacity=".2" transform="translate(7 10)"')+P(lf,f'url(#{k}b)','fill-rule="evenodd"')
    a+=S('M206 424C228 330 268 250 306 128C322 76 340 30 372 -6',v,8)
    a+=S('M284 200C316 190 352 172 392 148M258 268C300 262 350 246 392 222M224 354C290 368 340 356 392 332M306 128C330 118 360 100 392 78M318 96C296 78 276 60 262 44C246 26 230 8 222 -6M247 296C180 292 90 262 -8 248M226 356C170 330 80 330 -8 318M212 398C150 392 70 392 -8 372',v,3.4,f'opacity=".7" clip-path="url(#{k}v)"')
    d+=f'<clipPath id="{k}v"><path d="{lf}" clip-rule="evenodd"/></clipPath>'
    if sed: h=text(150,76,220,'1',142,ink,'letter-spacing:-.04em')+text(150,206,200,'día queda',27,ink)+B(22,322,336,66,'#FFE67A','#17451F',30)
    else: h=text(149,92,226,'Agujeros<br>de fábrica.<br>No la has roto.',27.5,ink,'line-height:1.04')+text(149,194,200,'en 5 días',22,ink,'font-weight:600')
    return widget(d,a,h,'Hoja de monstera gigante; el texto se ve por un agujero')
# 4 MONSTERA · Tutor
def tutor(st):
    sed=st=='sed';k='tu'+st;n=2 if sed else 6
    if sed: d=lg(k+'a',[(0,'#FFB28A'),(1,'#F5714F')]);c=('#3FB264','#157347','#D2F5A0');stc='#157347';ink='#4A1206'
    else: d=lg(k+'a',[(0,'#DDF0A6'),(1,'#9CD48A')]);c=('#2FA062','#0F6B45','#C9F2A0');stc='#0F6B45';ink='#083D2C'
    y0=300 if sed else 372;st_=38 if sed else 48;px=268
    a=P(FULL,f'url(#{k}a)')+R(px-19,-20,38,H+40,'#8B5A36')+R(px+5,-20,14,H+40,'#6F4427')
    random.seed(3)
    for i in range(70):
        y=random.uniform(-10,410);x=px-19+random.uniform(0,30);a+=S(f'M{x:.0f} {y:.0f}l{random.uniform(3,9):.0f} {random.uniform(-5,5):.0f}',random.choice(['#B98A5E','#5A3620','#A5744A']),1.8)
    for i in range(0,8 if not sed else 8):
        y=y0-i*st_
        if y<10: continue
        a+=S(f'M{px-19} {y}h{-20 if i==n else -11}',ink,4 if i==n else 2.5)
    top=y0-n*st_
    a+=S(f'M{px+8} {y0+110}C{px+40} {y0} {px-34} {y0-60} {px+4} {top+30:.0f}S{px+6} {top+8} {px+2} {top}',stc,8)
    if sed: a+=G(px+10,y0-22,66,.8,monst(*c))+G(px-2,top+14,-34,.84,monst(*c))
    else:
        for x,y,r,s in((px+14,330,74,.95),(px-8,262,-70,.62),(px+16,214,62,1.0),(px-6,150,-60,.66),(px+12,118,48,.98),(px+2,86,-14,.86)): a+=G(x,y,r,s,monst(*c))
    h=''
    for i in range(0,8):
        y=y0-i*st_
        if y<20 or not sed or i<n+1 or i==3: continue
        if i!=n and not sed and i>5: continue
        h+=T(px-82 if i==n else px-62,y-13,str(i),30 if i==n else 22,ink,f'line-height:1;text-align:right;font-weight:{900 if i==n else 700};opacity:{1 if i==n else .75}',36 if i==n else 26) if not(sed and i==n) else ''
    if sed: h+=T(26,22,'2',214,ink,'font-weight:900;line-height:.84;letter-spacing:-.02em')+T(28,210,'días quedan',34,ink,'font-weight:800;line-height:1')+T(28,250,'Monstera',34,ink,'font-weight:800;line-height:1')+B(22,322,336,66,'#4A1206','#FFE3C2',34)
    else: h=T(28,40,'Trepa<br>sola. Tú,<br>a lo tuyo.',47,ink,'font-weight:900;line-height:.94')+T(28,358,'Monstera · en 6 días',25,ink,'font-weight:800;line-height:1')
    return widget(d,a,h,'Monstera que trepa por un tutor graduado en días')
# 5 POTO · Vidas (píxel)
def px(rows,x,y,s,pal): 
    o=''
    for j,r in enumerate(rows):
        i=0
        while i<len(r):
            ch=r[i];n=1
            while i+n<len(r) and r[i+n]==ch:n+=1
            if ch!='.': o+=f'<rect x="{x+i*s}" y="{y+j*s}" width="{n*s+.4}" height="{s+.4}" fill="{pal[ch]}"/>'
            i+=n
    return o
HE=['.aa.bb.','aaaavbb','aaavbbb','aavabbb','.avbbb.','..abb..','...b...']
PL=['......aa.bb.......','.....aaaabbb......','.....aaavbbb......','.aa...aavbb..aabb.','aaab...abb..aaabbb','aavbb...g...aavbbb','.avbb...g....avbb.','..abg...g...g.bb..','....gg..g..gg.....','.....gg.g.gg......','....rrrrrrrrr.....','....rrrrrrrrq.....','.....pppppqq......','.....pppppqq......','.....pppppqq......','......pppqq.......']
def vidas(st):
    sed=st=='sed'
    g={'a':'#7DF06A','b':'#25B05A','v':'#0C5C3A','g':'#1C8F4B','r':'#FF9A5C','q':'#B4482A','p':'#E46A3A'}
    e={'a':'#5B4A86','b':'#4A3A73','v':'#4A3A73'}
    sky=['#2A1B5C','#3A2470','#4F2D82'] if sed else ['#5B3FD6','#6F56EA','#8A74F7']
    a=R(0,0,W,140,sky[0])+R(0,140,W,110,sky[1])+R(0,250,W,160,sky[2])
    random.seed(5)
    for _ in range(16): a+=R(random.randrange(3,46)*8,random.randrange(9,26)*8,5,5,'#FFF',0,'opacity=".55"')
    nl=2 if sed else 6
    for i in range(7): a+=px(HE,34+i*46,32,5.4,g if i<nl else e)
    if sed:
        a+=px([r for r in PL],196,112,10,{'a':'#FFD65A','b':'#E59A22','v':'#9A5A0C','g':'#B87516','r':'#FF9A5C','q':'#B4482A','p':'#E46A3A'})
        a+=R(0,272,W,140,'#1B1040')
        a+=px(['.nnnn.','nn..nn','....nn','...nn.','..nn..','.nn...','nnnnnn'],36,96,18,{'n':'#FFE66B'})
        h=T(34,240,'vidas: poto',26,'#FFFFFF','font-weight:600;line-height:1')
        a+=R(28,318,324,68,'#0A0520')+R(22,324,336,56,'#0A0520')
        h+=B(28,324,324,56,'#7DF06A','#0C3A24',32,'border-radius:0')
    else:
        a+=R(0,236,W,30,'#36C56A')+R(0,250,W,170,'#1E9A55')
        a+=px(PL,118,84,9.6,g)
        a+=R(22,262,336,122,'#0F0A2E')+R(28,256,324,134,'#0F0A2E')+R(30,264,320,118,'#FFFFFF')+R(36,270,308,106,'#1A1250')
        h=T(50,280,'El poto sobrevive<br>a todo. Hasta a ti.',29,'#FFFFFF','font-weight:600;line-height:1.08')+T(50,348,'en 6 días',21,'#7DF06A','font-weight:600;line-height:1')
    return widget('',a,h,'Poto en píxeles con corazones como vidas')
# 6 POTO · Melena
def melena(st):
    sed=st=='sed';k='me'+st
    if sed: d=lg(k+'a',[(0,'#8FD3C8'),(1,'#3E9C9A')]);ink='#0B3338'
    else: d=lg(k+'a',[(0,'#FFD23F'),(1,'#FFA51F')]);ink='#4A1B05'
    a=P(FULL,f'url(#{k}a)');cx=190 if not sed else 244;by=430 if not sed else 366;w=196 if not sed else 176;hh=196 if not sed else 158
    top=by-hh*1.1
    P1=('#46C06C','#1C8A4A','#D7F7B0');P2=('#2F9E58','#12693A','#B4EB9A');Y=('#E9D25A','#B8952A','#7A5A10')
    if not sed:
        random.seed(11)
        for i in range(8):
            for s in(-1,1): a+=G(cx+s*(98+random.uniform(-4,14)),top+4+i*24,s*random.uniform(140,176),.66,heart(*(P2 if i%2 else P1)))
    a+=pot(cx,by,w,hh,'#E07A48','#F0935F','#A8431F')
    if sed:
        for x2,y2,bx,by2,r in((cx-66,top-2,cx-44,top-66,196),(cx+66,top+4,cx+46,top-70,166),(cx+6,top-52,cx-8,top-40,24)):
            a+=S(f'M{cx} {top+4}Q{bx} {by2} {x2} {y2}','#8A7A2A',5)+G(x2,y2,r,.5,heart(*Y))
        ey=top+76
        for s in(-1,1): a+=Ci(cx+s*30,ey,13,'#FFF')+Ci(cx+s*30+0,ey+4,6.5,'#3A1206')+S(f'M{cx+s*44} {ey-18}L{cx+s*20} {ey-27}','#3A1206',5)
        a+=P(f'M{cx+50} {ey+12}c-10 15 -10 24 0 24s10 -9 0 -24Z','#D8F6FF')
        a+=S(f'M{cx-13} {ey+32}q13 -12 26 0','#3A1206',5)
        h=T(26,28,'−3',120,ink,'font-weight:700;line-height:1')+T(30,156,'días tarde',28,ink,'font-weight:600;line-height:1')+T(30,196,'Poto',34,ink,'font-weight:700;line-height:1')+B(22,322,336,66,'#0B3338','#D9FFF2',31,'font-weight:700')
    else:
        random.seed(4)
        for r in range(3):
            for i in range(9-r): a+=G(cx-88+r*10+i*22,top+26-r*20+random.uniform(-5,5),random.uniform(-40,40)+(i-4+r/2)*24,.6,heart(*(P1 if (i+r)%2 else P2)))
        ey=top+84
        a+=P(f'M{cx-66} {ey-20}H{cx+66}V{ey-6}C{cx+64} {ey+26} {cx+14} {ey+28} {cx+8} {ey-4}H{cx-8}C{cx-14} {ey+28} {cx-64} {ey+26} {cx-66} {ey-6}Z','#23120B')+S(f'M{cx-52} {ey-8}l16 16M{cx+22} {ey-8}l16 16','#FFF',5,'opacity=".45"')
        a+=S(f'M{cx-20} {ey+42}q22 18 42 -4','#3A1206',6)
        h=text(190,34,330,'Pelazo.<br>Y sin champú.',42,ink,'font-weight:700;line-height:1')+text(190,122,300,'Poto · en 5 días',22,ink,'font-weight:600')
    return widget(d,a,h,'Maceta con cara y melena de hojas de poto')
# 7 POTO PEQUEÑO · Balda
def balda(st):
    sed=st=='sed';k='ba'+st
    if sed: d=lg(k+'a',[(0,'#F6C1D0'),(1,'#EE8FAE')])+lg(k+'n',[(0,'#E8203F'),(1,'#B50F3A')]);sh=('#FFF1E0','#D9A98C');ink='#6B0A2A';c=('#4CC274','#1C8A4A','#E2FBC4');sy=274
    else: d=lg(k+'a',[(0,'#2C4A7F'),(1,'#1A2C57')]);sh=('#E9A15A','#A8632B');ink='#FFF0D2';c=('#6FD68A','#2E9C5B','#E2FBC4');sy=232
    a=P(FULL,f'url(#{k}a)')+R(-10,sy+18,W+20,16,'#000',0,'opacity=".16"')+R(-10,sy,W+20,15,sh[0])+R(-10,sy+15,W+20,8,sh[1])
    px_=304
    if sed:
        a+=f'<text x="122" y="{sy}" font-size="282" text-anchor="middle" fill="#8E0A30" transform="translate(9 0)" style="font-family:Rubik,sans-serif;font-weight:900">2</text><text x="122" y="{sy}" font-size="282" text-anchor="middle" fill="url(#{k}n)" style="font-family:Rubik,sans-serif;font-weight:900">2</text>'
        a+=S(f'M{px_} {sy-54}L{px_-22} {sy-82}M{px_} {sy-54}L{px_+22} {sy-82}M{px_} {sy-54}V{sy-96}','#1C8A4A',4)
        for x,y,r in((px_-18,sy-74,-58),(px_+18,sy-74,58),(px_-8,sy-88,-16),(px_+12,sy-62,96)): a+=G(x,y,r,.5,heart(*c))
        h=T(222,34,'días<br>quedan',32,ink,'font-weight:800;line-height:1')
        h+=B(22,322,336,66,'#6B0A2A','#FFE3EA',29)
    else:
        for x,w_,hh,cc,t in((40,30,104,'#E8514A',0),(72,24,88,'#F4C24A',0),(98,34,112,'#4FB3A6',0),(134,22,80,'#F1E3C8',0)): a+=R(x,sy-hh,w_,hh,cc,3)+R(x,sy-hh+14,w_,6,'#000',0,'opacity=".18"')+R(x,sy-22,w_,5,'#000',0,'opacity=".18"')
        a+=f'<g transform="rotate(14 176 {sy})">{R(166,sy-98,24,96,"#8C6BD8",3)}{R(166,sy-84,24,6,"#000",0,"opacity=\'.18\'")}</g>'
        for pth,pts in((f'M{px_} {sy-54}C{px_+66} {sy-80} {px_+44} {sy+30} {px_+46} {sy+128}',[(px_+34,sy-46,110),(px_+48,sy-2,160),(px_+47,sy+40,200),(px_+45,sy+84,158),(px_+46,sy+124,184)]),(f'M{px_} {sy-54}C{px_-62} {sy-84} {px_-44} {sy+10} {px_-46} {sy+66}',[(px_-34,sy-48,-110),(px_-46,sy-4,200),(px_-45,sy+34,160),(px_-46,sy+64,188)])):
            a+=S(pth,'#2E9C5B',4)+''.join(G(x,y,r,.4,heart(*c)) for x,y,r in pts)
        a+=''.join(G(px_+dx,sy-56,r,.44,heart(*c)) for dx,r in((-12,-44),(12,44),(0,0)))
        h=T(28,32,'Pequeño, pero con<br>la vida resuelta.',35,ink,'font-weight:800;line-height:1.04;letter-spacing:-.01em')+T(28,292,'Poto<br>pequeño',34,ink,'font-weight:800;line-height:1')+T(28,374-4,'en 3 días',22,'#F6C98E','font-weight:600;line-height:1')
    a+=pot(px_,sy,64,46,'#F6EBD8','#FFFFFF','#8C7A62')
    return widget(d,a,h,'Poto pequeño en una balda')
# 8 POTO PEQUEÑO · Cerillas
def ceri(st):
    sed=st=='sed';k='ce'+st;n=2 if sed else 5
    if sed: bg,box,box2,ink,lab='#F5E3B5','#C92A1E','#8E1710','#5A0E08','#FFF3CF'
    else: bg,box,box2,ink,lab='#CDEBD0','#0E5A4A','#083C32','#083C32','#F5E3B5'
    a=P(FULL,bg)
    ty=304 if sed else 286
    a+=R(14,ty-20,W-28,40,box2,8)
    for i in range(7):
        x=52+i*46;ok=i<n
        if ok:
            a+=R(x-6,ty-108,12,122,'#E8B878')+R(x+1,ty-108,5,122,'#C98F4E')
            a+=G(x,ty-100,(-6,5,-3,7,-5)[i%5],.62,heart('#4DC46E','#1B8848','#E2FBC4') if not sed else heart('#4DB45E','#1B7A3E','#E2FBC4'))
        else:
            a+=S(f'M{x} {ty+10}C{x} {ty-34} {x+(-7 if i%2 else 7)} {ty-50} {x+(-3 if i%2 else 4)} {ty-(74 if i%3 else 60)}','#3A2A22',8)+Ci(x+(-3 if i%2 else 4),ty-(76 if i%3 else 62),7.5,'#1E1512')
            a+=S(f'M{x} {ty-96}q-9 -11 0 -21t0 -21','#7A6A5A',2.4,'opacity=".55"')
    a+=R(14,ty,W-28,H-ty+30,box,10)
    if sed:
        h=T(28,24,'Quedan',44,ink,'line-height:1;font-weight:400')+T(28,72,'2 días',72,ink,'line-height:1;font-weight:400')
        h+=B(28,322,324,64,lab,'#8E1710',29,'font-weight:400')
    else:
        a+=f'<rect x="28" y="{ty+14}" width="{W-56}" height="94" rx="40" fill="none" stroke="{lab}" stroke-width="2.5"/>'
        h=text(190,34,330,'Pequeño, pero<br>con mecha.',41,ink,'line-height:1.02;font-weight:400')+text(190,ty+32,300,'POTO PEQUEÑO',29,lab,'font-weight:400')+text(190,ty+68,300,'quedan 5 días',21,lab,'font-weight:400')
    return widget('',a,h,'Caja de cerillas con hojas de poto; cada cerilla es un día')
# 9 LENGUA · Habladora (cómic)
def comic(st):
    sed=st=='sed';k='co'+st
    b1,b2,ink=('#FF4D3D','#FF7A5C','#1B0B12') if sed else ('#29C4A9','#5FE0C6','#0B1B24')
    d=f'<pattern id="{k}p" width="18" height="18" patternUnits="userSpaceOnUse" patternTransform="rotate(30)"><circle cx="9" cy="9" r="4.6" fill="{b2}"/></pattern>'
    a=P(FULL,b1)+P(FULL,f'url(#{k}p)')
    def bl(x,y,r,s,sx):
        c=('#FFE066','#E8A21C','#FFF3A8') if sed else ('#2F9E62','#0F5A3C','#FFE14D')
        return G(x,y,r,s,f'<path d="M-13 0C-19 -38 -13 -78 0 -100C13 -78 19 -38 13 0Z" fill="none" stroke="{ink}" stroke-width="7" stroke-linejoin="round"/>'+snake(*c),sx)
    if sed:
        a+=bl(300,330,16,1.5,1.35)+bl(228,330,-10,1.2,1.3)+bl(262,336,4,1.72,1.45)
        pts='';N=15
        for i in range(N*2):
            t=math.pi*i/N-1.2;r=1 if i%2==0 else .76;w_=1+.08*math.sin(i*2.3)
            pts+=f'{"M" if i==0 else "L"}{172+162*r*w_*math.cos(t):.0f} {126+112*r*w_*math.sin(t):.0f}'
        a+=P(pts+'Z','#FFF',f'stroke="{ink}" stroke-width="6" stroke-linejoin="round"')
        h=text(172,72,240,'¡Hoy!',98,ink,'font-weight:400;transform:rotate(-5deg)')+B(22,322,336,66,'#FFF','#1B0B12',36,f'font-weight:400;border:5px solid {ink};letter-spacing:.03em')
    else:
        a+=bl(318,424,15,2.0,1.6)+bl(216,424,-13,1.62,1.6)+bl(266,428,2,2.3,1.75)
        a+=P('M62 30H310C340 30 354 48 354 74V146C354 172 340 188 310 188H226L240 226L176 188H62C36 188 24 172 24 146V74C24 48 36 30 62 30Z','#FFF',f'stroke="{ink}" stroke-width="6" stroke-linejoin="round"')
        h=text(189,54,320,'¿Agua? Ni se<br>te ocurra.',54,ink,'font-weight:400;line-height:1;letter-spacing:.01em')
        a+=R(20,300,126,82,'#FFE14D',0,f'stroke="{ink}" stroke-width="5" transform="rotate(-4 83 341)"')
        h+=T(26,314,'Lengua<br>en 9 días',29,ink,'font-weight:400;line-height:1;text-align:center;transform:rotate(-4deg);letter-spacing:.02em',114)
    return widget(d,a,h,'Lengua de suegra de cómic que habla')
# 10 LENGUA · Rayas
def rayas(st):
    sed=st=='sed';k='ra'+st
    if sed: d=lg(k+'a',[(0,'#FF7E33'),(1,'#D93B1E')]);bn='#B92A17';ed='#FFD84A';bg='#4A0A18';ink='#FFF4D0'
    else: d=lg(k+'a',[(0,'#3FAE74'),(1,'#12664A')]);bn='#0C5140';ed='#F2E45A';bg='#062A26';ink='#F8FBD8'
    a=P(FULL,bg)+P('M-10 -10H318C362 90 366 300 322 420H-10Z',ed)+P('M-10 -10H288C334 90 338 300 292 420H-10Z',f'url(#{k}a)')
    d+=f'<clipPath id="{k}c"><path d="M-10 -10H288C334 90 338 300 292 420H-10Z"/></clipPath>'
    b=''
    for i in range(8):
        y=10+i*56;b+=P(f'M-10 {y}C40 {y-26} 70 {y+22} 120 {y}S200 {y-24} 250 {y-2}S310 {y+14} 350 {y-8}V{y+14}C310 {y+38} 290 {y+8} 250 {y+20}S170 {y+42} 120 {y+22}S40 {y+4} -10 {y+22}Z',bn,'opacity=".62"')
    a+=f'<g clip-path="url(#{k}c)">{b}</g>'
    if sed: h=T(26,18,'−1',206,ink,'font-weight:400;line-height:1;letter-spacing:-.02em')+T(30,232,'día tarde · Lengua',34,ink,'font-weight:400;line-height:1.1')+B(22,322,336,66,'#FFF4D0','#4A0A18',32,'font-weight:400')
    else: h=T(28,40,'Callada,<br>por una<br>vez.',76,ink,'font-weight:400;line-height:1.08')+T(30,346,'Lengua · en 8 días',29,ink,'font-weight:400;line-height:1.1')
    return widget(d,a,h,'Franjas de la hoja de lengua de suegra en gran formato')
# 11 ARECA · Postal
def postal(st):
    sed=st=='sed';k='po'+st
    if sed: sky=[(0,'#4B1566'),(.55,'#E13A5E'),(1,'#FF9A4A')];sea=('#8E1F5A','#35104C');sun='#FFE07A';sy=236;hz=252;lf='#2A0A36';ink='#FFF0CF'
    else: sky=[(0,'#FF9F6B'),(.6,'#FFC98A'),(1,'#FFE9B8')];sea=('#1FA39A','#0B5E68');sun='#FFF6D2';sy=150;hz=262;lf='#0A4A4A';ink='#0A4A4A'
    d=lg(k+'a',sky)+lg(k+'s',[(0,sea[0]),(1,sea[1])])
    a=R(0,0,W,hz,f'url(#{k}a)')+Ci(196,sy,82 if sed else 74,sun)+R(0,hz,W,H-hz,f'url(#{k}s)')
    for i,wd in enumerate((120,86,104,58,70,34)): a+=R(196-wd/2+(i%2)*10,hz+10+i*(13 if not sed else 9),wd,4.5,sun,2,'opacity=".75"')
    if sed: a+=palm(lf,416,122,272,172,42,72)+palm(lf,416,30,306,40,26,56)+palm(lf,408,190,300,262,34,60)
    else: a+=palm(lf,424,184,284,228,50,78)+palm(lf,424,150,322,146,34,58)+palm(lf,-30,424,92,262,-46,92)+palm(lf,-30,430,160,356,-44,80)
    if sed: h=T(28,34,'HOY',92,ink,'font-weight:700;line-height:1;letter-spacing:-.02em')+T(31,128,'toca la areca',29,ink,'font-weight:600;line-height:1')+B(22,322,336,66,'#FFE07A','#4B1566',30,'font-weight:700;padding-top:8px')
    else: h=T(26,36,'Bormujos',76,ink,"font-family:Yellowtail,cursive;font-weight:400;line-height:1")+T(32,114,'Sin playa,<br>con palmera.',26,ink,'font-weight:700;line-height:1.1')+T(180,364,'en 5 días',26,'#FFF6D2','font-weight:700;line-height:1;text-align:right',164)
    return widget(d,a,h,'Postal tropical de Bormujos con areca y sol')
# 12 ARECA · Sombra
def sombra(st):
    sed=st=='sed';k='so'+st
    if sed: w1,w2,li,sh,ink='#C75B33','#A23F20','#FFB074','#7A2410','#3D0D04'
    else: w1,w2,li,sh,ink='#93A889','#74906F','#EEF0C8','#4F6E52','#1B3324'
    d=lg(k+'a',[(0,w1),(1,w2)],(0,0,1,1))+f'<filter id="{k}f" x="-20%" y="-20%" width="140%" height="140%"><feGaussianBlur stdDeviation="2.6"/></filter><filter id="{k}g" x="-20%" y="-20%" width="140%" height="140%"><feGaussianBlur stdDeviation="6"/></filter><clipPath id="{k}c"><path d="M28 34L348 -20V330L28 {400}Z"/></clipPath>'
    pn=''
    for i in range(2):
        for j in range(2):
            x0=26+i*168;x1=x0+154;f=lambda x,y:y-(x-26)*.17
            y0=30+j*186;y1=y0+172
            pn+=P(f'M{x0} {f(x0,y0):.0f}L{x1} {f(x1,y0):.0f}V{f(x1,y1):.0f}L{x0} {f(x0,y1):.0f}Z',li)
    a=P(FULL,f'url(#{k}a)')+f'<g filter="url(#{k}f)">{pn}</g>'
    if sed: fg=palm(sh,330,420,262,214,40,84,13,.075);bgf=palm(sh,350,420,356,226,-40,70,11,.075)
    else: fg=palm(sh,330,440,214,236,60,140,15,.05)+palm(sh,350,440,356,222,-40,120,14,.05);bgf=palm(sh,300,440,96,322,70,120,14,.055)+palm(sh,430,330,320,206,40,100,13,.055)
    a+=f'<g opacity="{.42 if sed else .4}" filter="url(#{k}g)">{bgf}</g><g opacity="{.8 if sed else .66}" filter="url(#{k}f)">{fg}</g>'
    if sed: h=T(34,24,'3',206,ink,'font-weight:400;line-height:1;letter-spacing:-.04em')+T(40,216,'días tarde',36,ink,'font-weight:400;line-height:1')+T(40,256,'Areca',36,ink,'font-weight:400;line-height:1;font-style:italic')+B(22,322,336,66,'#3D0D04','#FFD9B0',34,'font-weight:400')
    else: h=T(40,50,'Ella posa.<br>Tú admiras.',60,ink,'font-weight:400;line-height:.98;letter-spacing:-.01em')+T(42,182,'Areca, en 4 días',28,ink,'font-weight:400;line-height:1;font-style:italic')
    return widget(d,a,h,'Sombra de areca sobre una pared con luz de ventana')
br='Bricolage+Grotesque:opsz,wdth,wght@12..96,75..100,200..800'
C=[('EspDrama','Espatifilo · Drama',drama,"'DM Serif Display',Georgia,serif",'DM+Serif+Display'),
('EspFlor','Espatifilo · Flor',florw,"'Instrument Serif',Georgia,serif",'Instrument+Serif:ital@0;1'),
('MonAgujeros','Monstera · Agujeros',aguj,"'Bricolage Grotesque',system-ui,sans-serif;font-weight:800",br),
('MonTutor','Monstera · Tutor',tutor,"'Big Shoulders Display',Impact,sans-serif",'Big+Shoulders+Display:wght@100..900'),
('PotVidas','Poto · Vidas',vidas,"'Pixelify Sans',monospace",'Pixelify+Sans:wght@400..700'),
('PotMelena','Poto · Melena',melena,"Fredoka,system-ui,sans-serif",'Fredoka:wght@300..700'),
('PeqBalda','Poto pequeño · Balda',balda,"Rubik,system-ui,sans-serif",'Rubik:wght@300..900'),
('PeqCerillas','Poto pequeño · Cerillas',ceri,"'Alfa Slab One',Rockwell,serif",'Alfa+Slab+One'),
('LenComic','Lengua · Cómic',comic,"Bangers,Impact,sans-serif",'Bangers'),
('LenRayas','Lengua · Rayas',rayas,"Anton,Impact,sans-serif",'Anton'),
('AreBormujos','Areca · Postal',postal,"'Josefin Sans',system-ui,sans-serif",'Josefin+Sans:wght@100..700|Yellowtail'),
('AreSombra','Areca · Sombra',sombra,"'Instrument Serif',Georgia,serif",'Instrument+Serif:ital@0;1')]
FW,FH=900,490
exec(src[src.index('def board('):src.index('import re\nF=')])
exec(open('gen3.py').read()) if __import__('os').path.exists('gen3.py') else None
import glob
F='/home/claude/nuevos/node_modules/'
def ff(n,p,w='400',st=''): 
    g=[x for x in glob.glob(F+p)]
    assert g,p
    return f"@font-face{{font-family:'{n}';src:url(file://{g[0]});font-weight:{w};{st}}}"
loc='<style>'+ff('DM Serif Display','@fontsource/dm-serif-display/files/dm-serif-display-latin-400-normal.woff2')+ff('Instrument Serif','@fontsource/instrument-serif/files/instrument-serif-latin-400-normal.woff2')+ff('Instrument Serif','@fontsource/instrument-serif/files/instrument-serif-latin-400-italic.woff2','400','font-style:italic')+ff('Bricolage Grotesque','@fontsource-variable/bricolage-grotesque/files/bricolage-grotesque-latin-standard-normal.woff2','200 800','font-stretch:75% 100%')+ff('Big Shoulders Display','@fontsource-variable/big-shoulders-display/files/*latin-wght-normal.woff2','100 900')+ff('Pixelify Sans','@fontsource-variable/pixelify-sans/files/*sans-latin-wght-normal.woff2','400 700')+ff('Fredoka','@fontsource-variable/fredoka/files/fredoka-latin-wght-normal.woff2','300 700')+ff('Rubik','@fontsource-variable/rubik/files/rubik-latin-wght-normal.woff2','300 900')+ff('Alfa Slab One','@fontsource/alfa-slab-one/files/alfa-slab-one-latin-400-normal.woff2')+ff('Bangers','@fontsource/bangers/files/bangers-latin-400-normal.woff2')+ff('Anton','@fontsource/anton/files/anton-latin-400-normal.woff2')+ff('Yellowtail','@fontsource/yellowtail/files/yellowtail-latin-400-normal.woff2')+ff('Josefin Sans','@fontsource-variable/josefin-sans/files/josefin-sans-latin-wght-normal.woff2','100 700')+'body{margin:0}</style>'
for n,ch in enumerate((C[:6],C[6:])):
    pv='<html><meta charset=utf-8>'+loc+'<body style="width:1800px;display:flex;flex-wrap:wrap">'
    for f,t,fn,font,gf in ch:
        s=board(f,t,fn,font,gf);open(f'p2/{f}.dc.html','w').write(s);pv+=re.search(r'</helmet>(.*?)</x-dc>',s,re.S).group(1)
    open(f'q{n}.html','w').write(pv)

cv=json.loads('''{"v": 3, "createdOnFiles": {"v": 1, "at": "2026-12-25T20:00:00Z"}, "title": "Widget de riego: nuevo estilo", "launch": {"view": "canvas"}, "pages": [], "boards": {"Main.dc.html": {"x": 0, "y": 0, "w": 1020, "h": 900, "title": "Widget de riego 2×2"}, "Paletas.dc.html": {"x": 1120, "y": 0, "w": 1020, "h": 1360, "title": "Combinaciones de color"}, "Esqueje.dc.html": {"x": 2240, "y": 0, "w": 900, "h": 490, "title": "Esqueje"}, "Cenital.dc.html": {"x": 3220, "y": 0, "w": 900, "h": 490, "title": "Cenital"}, "Jardin.dc.html": {"x": 2240, "y": 610, "w": 900, "h": 490, "title": "Jardín"}, "Sello.dc.html": {"x": 3220, "y": 610, "w": 900, "h": 490, "title": "Sello"}, "Injerto.dc.html": {"x": 2240, "y": 1220, "w": 900, "h": 490, "title": "Injerto"}}, "order": ["Main.dc.html", "Paletas.dc.html", "Esqueje.dc.html", "Cenital.dc.html", "Jardin.dc.html", "Sello.dc.html", "Injerto.dc.html"], "notes": {}, "designSystems": []}''')
for i,(f,t,*_) in enumerate(C):
    cv['boards'][f+'.dc.html']={'x':(i%4)*980,'y':2100+(i//4)*610,'w':900,'h':490,'title':t};cv['order'].append(f+'.dc.html')
cv['notes']['porplanta']={'x':0,'y':1860,'text':'Diseños por planta','kind':'title1','maxW':3840}
for (L,y0,t,i_) in ((FRA,4200,'Frases: independientes','frases'),(REG,5700,'Toca regar: independientes','regar')):
    cv['notes'][i_]={'x':0,'y':y0-240,'text':t,'kind':'title1','maxW':3160}
    for i,(f,t2,*_) in enumerate(L):
        cv['boards'][f+'.dc.html']={'x':(i%6)*540,'y':y0+(i//6)*610,'w':460,'h':490,'title':t2};cv['order'].append(f+'.dc.html')
json.dump(cv,open('p2/canvas.json','w'),ensure_ascii=False)
extra=''.join([ff('Gabarito','@fontsource-variable/gabarito/files/gabarito-latin-wght-normal.woff2','400 900'),ff('Anybody','@fontsource-variable/anybody/files/anybody-latin-standard-normal.woff2','100 900','font-stretch:50% 150%')])
for n,L in ((2,FRA),(3,REG)):
    pv='<html><meta charset=utf-8>'+loc.replace('</style>',extra+'</style>')+'<body style="width:1840px;display:flex;flex-wrap:wrap">'
    for f,t,fn,font,gf in L:
        s=board1(f,t,fn,font,gf);open(f'p2/{f}.dc.html','w').write(s);pv+=re.search(r'</helmet>(.*?)</x-dc>',s,re.S).group(1)
    open(f'q{n}.html','w').write(pv)
