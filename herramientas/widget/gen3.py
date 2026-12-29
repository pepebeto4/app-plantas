# Series independientes: un widget por tablero
from scipy.spatial import Voronoi
GR=('#4CC274','#1C8A4A','#D9F7B8');GD=('#2C9A5C','#0F5F3E','#A6E6A0');GL=('#A9E86A','#55B552','#F1FFC8')
YE=('#E8C24A','#B07F22','#6E4710');BRW=('#C98B3A','#8A5320','#5A3210')
def vig(k,st_,v=(0,0,0,1)): return lg(k,st_,v)
def blur(k,n): return f'<filter id="{k}" x="-30%" y="-30%" width="160%" height="160%"><feGaussianBlur stdDeviation="{n}"/></filter>'
def hang(x,y0,L,c,s,seed,step=34,w=3.5,sway=7):
    random.seed(seed);o='';pts=[(x+sway*math.sin(i*.9+seed),y0+i*step) for i in range(int(L/step)+1)]
    d_=f'M{pts[0][0]:.0f} {pts[0][1]:.0f}'+''.join(f'Q{(pts[i-1][0]+pts[i][0])/2+3:.0f} {(pts[i-1][1]+pts[i][1])/2:.0f} {pts[i][0]:.0f} {pts[i][1]:.0f}' for i in range(1,len(pts)))
    o+=S(d_,c[1],w)
    for i,(a_,b_) in enumerate(pts[1:]):
        sg=1 if (i+seed)%2 else -1;last=i==len(pts)-2
        o+=G(round(a_,1),round(b_,1),180 if last else sg*random.uniform(118,150),round(s*random.uniform(.88,1.08),2),heart(*c))
    return o
BTN=lambda bg,fg,size=28,e='':B(22,322,336,66,bg,fg,size,e)
IS="'Instrument Serif',Georgia,serif";ISg='Instrument+Serif:ital@0;1'
BR="'Bricolage Grotesque',system-ui,sans-serif";BS="'Big Shoulders Display',Impact,sans-serif";BSg='Big+Shoulders+Display:wght@100..900'
DM="'DM Serif Display',Georgia,serif";GA="Gabarito,system-ui,sans-serif";YS="'Young Serif',Georgia,serif";AN="Anton,Impact,sans-serif";UN="Unbounded,system-ui,sans-serif";RU="Rubik,system-ui,sans-serif";JO="'Josefin Sans',system-ui,sans-serif";FR="Fredoka,system-ui,sans-serif";AY="Anybody,system-ui,sans-serif"

# ===== FRASES =====
def f_lamparas():
    k='f1';d=lg(k+'a',[(0,'#0C2F3A'),(1,'#041318')])+rg(k+'g',[(0,'#FFF2C2',.75),(.35,'#FFE59A',.28),(1,'#FFE59A',0)])
    a=P(FULL,f'url(#{k}a)')
    for x,y,r_,s in((60,440,-20,2.3),(150,450,-4,2.0),(260,450,12,2.3),(360,440,30,2.0)): a+=G(x,y,r_,s,spath('#0F4B48','#0A3638','#1C6A60'))
    for x,y,r_,s in((106,268,-10,1.0),(216,212,6,1.35),(318,286,14,.9)):
        a+=Ci(x,y-50*s,118*s,f'url(#{k}g)')+S(f'M{x} {y}C{x+4} {y+60} {x-4} {y+120} {x-6} 420','#2C7A66',5)+G(x,y,r_,s,flor('#FFFBEA','#F6E7B8','#F5B83B','#D9931C'))
    return widget(d,a,T(28,312,'Luz propia.<br>Agua, la justa.',36,'#FFF6D8','line-height:1.02;text-shadow:0 0 14px #041318,0 0 6px #041318'),'Flores de espatifilo que brillan como lámparas')
def f_contraluz():
    k='f2';d=rg(k+'a',[(0,'#FFF6C8'),(.45,'#FFC45A'),(1,'#F0762F')],'cx=".68" cy=".3" r=".95"')+lg(k+'t',[(0,'#5A1B08',0),(1,'#5A1B08',.85)])
    a=P(FULL,f'url(#{k}a)')+Ci(256,122,74,'#FFFBE6')
    a+=S('M196 330C200 370 190 400 180 420','#0C3B26',12)+G(196,336,16,3.15,monst('#167047','#0C4A32','#FFD87A'))
    a+=R(0,230,W,180,f'url(#{k}t)')
    return widget(d,a,T(28,312,'Con estas vistas,<br>ni me muevo.',39,'#FFF3D0','font-weight:800;line-height:1.02;letter-spacing:-.01em'),'Hoja de monstera a contraluz')
def f_cortina():
    k='f3';d=lg(k+'a',[(0,'#F4B8A6'),(1,'#E9788A')])
    a=P(FULL,f'url(#{k}a)')
    for i,(x,L) in enumerate(((30,300),(86,190),(150,96),(214,84),(280,170),(344,270))): a+=hang(x+10,-14,L,('#C9677A','#B8556C','#D98A94'),.52,i+20,38)
    for i,(x,L) in enumerate(((4,392),(52,250),(108,140),(176,64),(238,72),(304,150),(346,232),(384,400))): a+=hang(x,-20,L,GR if i%2 else GD,.62,i,36)
    return widget(d,a,text(200,214,250,'Crece<br>mientras<br>no miras.',50,'#4A0F24','line-height:.98'),'Cortina de poto colgante')
def f_diagonal():
    k='f4';d=lg(k+'a',[(0,'#F2D24B'),(1,'#EDB92E')])
    a=P(FULL,f'url(#{k}a)')+P('M0 410L380 60V410Z','#1B3B33')+G(24,440,40,5.1,snake('#3FA06B','#17603F','#F6E77A'),2.9)
    return widget(d,a,T(28,34,'Un mes<br>sin verte.',50,'#1B3B33','font-weight:900;line-height:.92')+T(190,300,'Ni lo he<br>notado.',42,'#F6E77A','font-weight:900;line-height:.95;text-align:right',156),'Hoja de lengua de suegra en diagonal')
def f_abanico():
    k='f5';d=lg(k+'a',[(0,'#123F63'),(1,'#0A2440')])
    a=P(FULL,f'url(#{k}a)')
    cs=['#1B5B6E','#22806F','#3BA872','#8AD06A']
    for j,(L,n,off) in enumerate(((400,5,0),(330,5,9),(255,4,3),(180,4,12))):
        for i in range(n):
            an=math.radians(4+off+i*(82/(n-.4)));a+=palm(cs[j],384,414,384-math.sin(an)*L,414-math.cos(an)*L,18,[92,78,62,46][j],15,.09,5)
    return widget(d,a,T(28,32,'Vacaciones<br>sin salir<br>del cuarto.',43,'#F4FBD6','font-weight:800;line-height:1;text-shadow:0 0 16px #0A2440,0 0 8px #0A2440'),'Abanico de hojas de areca')
def f_ventana():
    k='f6';d=lg(k+'a',[(0,'#2B2360'),(1,'#5B3F8C')])+rg(k+'m',[(0,'#FFF8DE'),(1,'#FFE3A0')])+rg(k+'h',[(0,'#FFE9B0',.5),(1,'#FFE9B0',0)])
    a=P(FULL,'#EAD9F2')+P('M50 292V150A140 140 0 0 1 330 150V292Z',f'url(#{k}a)')
    d+=f'<clipPath id="{k}c"><path d="M50 292V150A140 140 0 0 1 330 150V292Z"/></clipPath>'
    st_=''.join(Ci(x,y,r_,'#FFF') for x,y,r_ in((92,150,2.4),(120,96,2),(150,60,2.6),(100,206,2),(176,120,2),(290,212,2.4),(306,150,2),(146,176,2.4)))
    a+=f'<g clip-path="url(#{k}c)">{st_}{Ci(232,112,92,f"url(#{k}h)")}{Ci(232,112,44,f"url(#{k}m)")}</g>'+S('M190 12V292M50 176H330','#EAD9F2',9)+R(28,288,324,16,'#FFFFFF',4)+R(28,304,324,8,'#C9B2D8',3)
    x=128;sy=288
    for p_,q_ in(('M128 244C90 220 78 262 80 330',[(98,244,-120),(82,276,200),(80,308,165),(80,334,186)]),('M128 244C168 224 172 262 170 300',[(154,240,120),(172,268,150),(170,302,184)])): a+=S(p_,GD[1],4)+''.join(G(X,Y,r_,.42,heart(*GR)) for X,Y,r_ in q_)
    a+=''.join(G(x+dx,sy-44,r_,.46,heart(*GR)) for dx,r_ in((-12,-46),(12,46),(0,0)))+pot(x,sy,64,46,'#F2994A','#FFB26B','#A3521B')
    return widget(d,a,T(188,328,'Aquí arriba<br>se está mejor.',27,'#3A2468','font-weight:800;line-height:1.06',176),'Poto pequeño en una ventana de noche')
def f_reflejo():
    k='f7';d=lg(k+'a',[(0,'#F6D9E6'),(1,'#F3B9CC')])+lg(k+'b',[(0,'#B85A86'),(1,'#5E2150')])
    hz=214;pl=S(f'M196 {hz}C200 180 196 150 188 130',GD[1],6)+G(196,hz,-52,1.25,spath(*GR))+G(196,hz,54,1.3,spath(*GR))+G(196,hz,-26,1.35,spath(*GD))+G(196,hz,30,1.35,spath(*GD))+G(189,142,-6,1.12,flor('#FFFFFF','#F2E4EA','#F5C33B','#D79A1C'))
    pl=f'<g transform="translate(70 0)">{pl}</g>'
    a=P(FULL,f'url(#{k}a)')+pl+R(0,hz,W,200,f'url(#{k}b)')+f'<g opacity=".42" transform="matrix(1 0 0 -1 0 {hz*2})">{pl}</g>'
    a+=''.join(R(x,y,w_,3,'#FBDCE8',1.5,'opacity=".55"') for x,y,w_ in((40,232,80),(250,240,104),(20,262,46),(300,276,60),(120,250,40)))
    return widget(d,a,T(28,286,'Guapa<br>por partida<br>doble.',35,'#FFEAF2','line-height:1.02;text-shadow:0 0 14px #5E2150,0 0 6px #5E2150'),'Espatifilo reflejado en el agua')
def f_selva():
    k='f8';d=rg(k+'a',[(0,'#F9FBC8'),(.5,'#A9DC86'),(1,'#3E9A6A')],'cx=".5" cy=".46" r=".7"')
    a=P(FULL,f'url(#{k}a)')
    L=[('#5DB27C','#4CA06E','#86CFA0',[(40,70,150,1.9),(330,60,214,1.9),(30,390,30,1.8),(360,390,-34,1.8)]),
       ('#1F8457','#15694A','#5DB27C',[(-24,150,96,1.9),(404,210,-92,1.9),(150,-30,176,1.5),(250,440,8,1.5)]),
       ('#0C4A38','#07382C','#1F8457',[(-30,-10,128,1.9),(410,-10,232,1.9),(-26,430,48,2.0),(408,430,-52,2.0)])]
    d+=rg(k+'l',[(0,'#FBFCCB'),(.62,'#F1F7B4',.92),(1,'#D9EE9A',0)])
    for n_,(a_,b_,v_,it) in enumerate(L):
        if n_==2: a+=El(190,214,172,146,f'url(#{k}l)')
        a+=''.join(G(x,y,r_,s,monst(a_,b_,v_)) for x,y,r_,s in it)
    return widget(d,a,text(190,150,220,'Hoy<br>mandan<br>ellas.',45,'#07382C','font-weight:800;line-height:.96'),'Claro en una selva de monsteras')
def f_guardia():
    k='f9';d=lg(k+'a',[(0,'#101B4A'),(.7,'#3A3E9A'),(1,'#8D6CC9')])+rg(k+'h',[(0,'#FFF3C8',.55),(1,'#FFF3C8',0)])
    a=P(FULL,f'url(#{k}a)')+Ci(286,96,110,f'url(#{k}h)')+Ci(286,96,40,'#FFF6D8')+Ci(270,86,7,'#EFDDAA')+Ci(296,108,10,'#EFDDAA')
    for x,s,r_,c in((40,1.7,-6,0),(110,2.3,3,0),(190,1.9,-3,0),(268,2.2,5,0),(344,1.8,-4,0)): a+=G(x,430,r_,s,snake('#3C4AA8','#2D3A92','#5A66C4'),s*.95)
    for x,s,r_ in((8,1.5,-8),(74,1.75,2),(150,2.0,-4),(228,1.6,4),(306,1.95,-2),(376,1.6,7)): a+=G(x,436,r_,s,snake('#1F7F6C','#0E5048','#C7E86A'),s*.92)
    return widget(d,a,T(28,30,'De guardia<br>toda<br>la noche.',43,'#FFF6D8','font-weight:800;line-height:1'),'Lenguas de suegra bajo la luna')
def f_persiana():
    k='fa';d=lg(k+'a',[(0,'#E88F86'),(1,'#C9606E')],(0,0,1,1))+blur(k+'f',2.4)+blur(k+'g',5)
    a=P(FULL,f'url(#{k}a)')+f'<g filter="url(#{k}f)">'+''.join(P(f'M-10 {30+i*44}L400 {-40+i*44}V{-16+i*44}L-10 {54+i*44}Z','#FFD9B8') for i in range(11))+'</g>'
    a+=f'<g opacity=".5" filter="url(#{k}g)">{palm("#7E2A44",410,120,190,300,60,120,14,.055)}</g><g opacity=".72" filter="url(#{k}f)">{palm("#7E2A44",420,20,216,232,70,130,15,.05)}{palm("#7E2A44",430,250,250,372,40,92,13,.055)}</g>'
    return widget(d,a,T(30,246,'Siesta.',74,'#4A0F26','line-height:.95;font-style:italic')+T(33,322,'No molestar.',36,'#4A0F26','line-height:1'),'Sombra de areca a través de una persiana')
def f_rocio():
    k='fb';d=lg(k+'a',[(0,'#4CC67C'),(1,'#12704A')],(0,0,1,1))+lg(k+'b',[(0,'#2A9A60'),(1,'#0B5A3C')],(0,0,1,1))+rg(k+'d',[(0,'#FFFFFF',.1),(.7,'#E9FFE0',.28),(1,'#FFFFFF',.75)])
    a=P(FULL,'#05281E')+G(214,24,176,4.3,P('M0 0C-8 13 -38 16 -47 -8C-56 -38 -26 -72 0 -100Z',f'url(#{k}b)')+P('M0 0C8 13 38 16 47 -8C56 -38 26 -72 0 -100Z',f'url(#{k}a)'),4.3)
    a+=S('M214 24C220 150 226 280 238 440','#A9EBA0',7)+S('M216 84C160 80 110 96 60 130M220 170C170 176 120 200 84 240M226 260C196 270 170 290 150 320M216 84C270 76 320 90 372 120M220 170C274 170 316 190 350 222M227 262C258 262 290 276 306 300','#A9EBA0',3.4,'opacity=".6"')
    for x,y,r_ in((292,130,30),(330,196,14),(262,214,19),(118,146,22),(84,190,10),(166,232,13),(300,262,11),(190,130,9)):
        a+=El(x+r_*.16,y+r_*.26,r_,r_,'#02301F','opacity=".35"')+Ci(x,y,r_,f'url(#{k}d)')+El(x-r_*.34,y-r_*.4,r_*.26,r_*.18,'#FFF','opacity=".95"')
    return widget(d,a,T(28,306,'Bien bebido.<br>Nada que añadir.',36,'#F4FFD8','font-weight:800;line-height:1.04;text-shadow:0 0 14px #063F2C,0 0 8px #063F2C'),'Hoja de poto con gotas de rocío')
def f_papel():
    k='fc';a=P(FULL,'#F05A3C')+P('M0 0H214V178H0Z','#F7C6D6')+P('M214 0H380V236H214Z','#2447B8')+P('M0 178H150V410H0Z','#1B8A5C')+P('M150 236H380V410H150Z','#F6B62E')
    a+=G(104,172,8,1.42,monst('#0E5F43','#0E5F43','#F7C6D6'))+G(300,232,0,1.75,frond('#F7E6C8','#F7E6C8','#2447B8',10))+G(72,398,-6,1.75,heart('#C9F07A','#C9F07A','#1B8A5C'))
    return widget('',a,T(168,268,'Todo en orden.<br>Sospechoso.',26,'#4A1206','font-weight:900;line-height:1.05;letter-spacing:-.01em')+T(168,346,'Ninguna<br>pide agua',22,'#4A1206','font-weight:600;line-height:1.1'),'Composición de hojas de papel recortado')
# ===== TOCA REGAR =====
def r_gota():
    k='r1';d=lg(k+'a',[(0,'#FFC2A1'),(1,'#FF8E73')])+lg(k+'b',[(0,'#17788A'),(1,'#073B50')])
    dr='M190 4C214 66 304 128 304 208C304 274 254 320 190 320C126 320 76 274 76 208C76 128 166 66 190 4Z'
    d+=f'<clipPath id="{k}c"><path d="{dr}"/></clipPath>'
    inn=S('M190 330V240','#2B9A5E',6)+''.join(G(190,322,r_,s,spath(*(GR if i%2 else GD))) for i,(r_,s) in enumerate(((-62,1.2),(62,1.2),(-34,1.25),(36,1.25))))+G(192,272,4,.6,flor('#FFFFFF','#DDEBE4','#F5C33B','#D79A1C'))
    a=P(FULL,f'url(#{k}a)')+P(dr,'#7A2A20','opacity=".22" transform="translate(6 10)"')+P(dr,f'url(#{k}b)')+f'<g clip-path="url(#{k}c)">{inn}</g>'+S('M104 190C108 160 124 136 142 116','#9FE6E6',7,'opacity=".7"')
    return widget(d,a,text(190,72,150,'1',92,'#EFFFF4','font-weight:800')+text(190,164,150,'día queda',24,'#EFFFF4','font-weight:700')+T(22,34,'Espatifilo',26,'#5A1A12','font-weight:800;line-height:1')+BTN('#073B50','#EFFFF4'),'Espatifilo verde dentro de una gota')
def r_regadera():
    k='r2';d=lg(k+'a',[(0,'#CBB7F5'),(1,'#9C80E6')])+lg(k+'m',[(0,'#FFD75E'),(1,'#F0A422')])
    a=P(FULL,f'url(#{k}a)')
    can=P('M0 0H120L112 96H8Z',f'url(#{k}m)')+R(-6,-10,132,16,'#FFE48C',8)+S('M112 18C172 4 176 84 110 78','#E89A1C',13)+P('M10 74L-74 6L-60 -8L12 42Z','#F0A422')+P('M-92 12L-56 -24L-48 -14L-82 22Z','#FFE48C')
    a+=G(222,52,-24,1,can)
    for i in range(5):
        x=112+i*9;a+=''.join(R(x-6*i*(j/9)-j*2+i*2,112+j*24+i*7,4.5,14,'#EAF7FF',2.2) for j in range(5-(i%2)))
    a+=S('M100 330C104 300 100 270 96 250','#0F5F3E',7)+G(98,262,-44,1.02,monst(*GR))+G(98,268,50,.96,monst(*GD))
    return widget(d,a,T(190,176,'HOY',86,'#2A1458','font-weight:900;font-stretch:85%;line-height:1;letter-spacing:-.02em')+T(194,264,'Monstera',29,'#2A1458','font-weight:800;line-height:1')+BTN('#2A1458','#FFE48C',28,'font-weight:900;'),'Regadera regando una monstera')
def r_colgado():
    k='r3';d=lg(k+'a',[(0,'#E9E2D0'),(1,'#CFC3A8')])
    a=P(FULL,f'url(#{k}a)')+f'<text x="126" y="266" font-size="292" text-anchor="middle" fill="#7B3F1D" style="font-family:Rubik,sans-serif;font-weight:900">2</text>'
    a+=S('M392 40C330 10 250 8 190 44C150 68 158 120 164 150','#6E4710',6)+S('M250 18C262 70 252 120 262 176M320 16C334 60 322 110 330 150','#6E4710',5)
    for x,y,r_,s in((164,146,184,.86),(262,172,172,.9),(330,146,188,.8),(256,96,206,.6),(326,84,152,.56),(200,40,196,.6)): a+=G(x,y,r_,s,heart(*YE),s*.72)
    return widget(d,a,T(234,282,'días tarde',25,'#4A2410','font-weight:800;line-height:1')+BTN('#4A2410','#F6E3A8'),'Poto mustio colgando de un dos')
def r_grietas():
    k='r4';random.seed(8);pts=[]
    for i in range(-1,7):
        for j in range(-1,7): pts.append((i*66+random.uniform(6,60),j*66+random.uniform(6,60)))
    vor=Voronoi(pts);d=lg(k+'a',[(0,'#E8A765'),(1,'#C26B3A')]);a=P(FULL,'#5A2412');b=''
    for rg_ in vor.point_region:
        reg=vor.regions[rg_]
        if not reg or -1 in reg: continue
        V=[vor.vertices[i] for i in reg];cx=sum(v[0] for v in V)/len(V);cy=sum(v[1] for v in V)/len(V)
        V=[(cx+(x-cx)*.91,cy+(y-cy)*.91) for x,y in V]
        dd='M'+'L'.join(f'{x:.0f} {y:.0f}' for x,y in V)+'Z';b+=f'<path d="{dd}" stroke-width="5" stroke-linejoin="round" stroke="url(#{k}a)" fill="url(#{k}a)"/>'
    d=d.replace('<linearGradient id="r4a"','<linearGradient gradientUnits="userSpaceOnUse" id="r4a"').replace('y2="1"','y2="410"')
    a+=b+El(292,306,56,12,'#3A1408','opacity=".45"')
    a+=G(286,308,-16,1.35,snake('#C9A24A','#8E6A24','#E9CF7A'),1.15)+G(300,308,58,1.15,snake('#B98A3C','#7E5A1E','#DDBE68'),1.0)+G(276,308,-66,.95,snake('#B98A3C','#7E5A1E','#DDBE68'),.9)
    return widget(d,a,T(26,26,'−4',178,'#3A1408','font-weight:900;line-height:.86')+T(30,186,'días tarde',37,'#3A1408','font-weight:800;line-height:1')+T(30,228,'Lengua',37,'#3A1408','font-weight:800;line-height:1')+BTN('#3A1408','#FFD9A0',34,'font-weight:800;'),'Lengua de suegra vencida en tierra agrietada')
def r_solazo():
    k='r5';d=rg(k+'a',[(0,'#FFEFA8'),(.5,'#FFC038'),(1,'#F58A1C')],'cx=".3" cy=".28" r=".95"')
    a=P(FULL,f'url(#{k}a)')+Ci(120,122,128,'#FFF7D6','opacity=".45"')+Ci(120,122,98,'#F2461F')
    a+=P('M0 292C120 280 260 300 380 286V410H0Z','#C9551C')
    a+=S('M300 330C304 250 300 190 292 132','#6E3A14',10)
    for x1,y1,bd in((214,214,-44),(374,226,46),(246,252,-58),(350,262,58),(300,238,20)): a+=palm('#8E5A1C',292,136,x1,y1,bd,42,11,.08,4)
    return widget(d,a,text(120,66,180,'−1',112,'#FFF1C4','letter-spacing:-.03em')+T(28,240,'día tarde',34,'#5A1E08','line-height:1')+BTN('#5A1E08','#FFE9A8',30,'font-weight:400;'),'Areca seca bajo un sol enorme')
def r_encima():
    k='r6';d=lg(k+'a',[(0,'#BFE6DE'),(1,'#7CC8BE')])+lg(k+'n',[(0,'#FF7A5C'),(1,'#E0452F')])
    t='<text x="{}" y="{}" font-size="270" text-anchor="middle" fill="{}" style="font-family:Rubik,sans-serif;font-weight:900">2</text>'
    a=P(FULL,f'url(#{k}a)')+t.format(136,306,'#A82A1C')+t.format(128,300,f'url(#{k}n)')
    x=118;sy=110
    a+=S('M118 66C176 40 218 70 214 128S228 196 218 232','#1C8A4A',4)+''.join(G(X,Y,r_,.46,heart(*GR)) for X,Y,r_ in((160,54,64),(200,72,100),(216,110,150),(214,148,205),(222,190,155),(218,230,184)))
    a+=''.join(G(x+dx,sy-46,r_,.48,heart(*GR)) for dx,r_ in((-14,-56),(8,24),(-4,-14)))+pot(x,sy,68,48,'#FFF3DC','#FFFFFF','#9A8C74')
    return widget(d,a,T(246,236,'días<br>quedan',27,'#0E4A48','font-weight:800;line-height:1.02')+T(246,34,'Poto<br>pequeño',25,'#0E4A48','font-weight:800;line-height:1.02')+BTN('#0E4A48','#E4FFF6'),'Poto pequeño verde subido a un dos')
def r_reverencia():
    k='r7';d=lg(k+'a',[(0,'#5C6B78'),(1,'#2F3A47')])
    a=P(FULL,f'url(#{k}a)')+El(250,300,110,12,'#1B232D','opacity=".5"')
    a+=S('M286 302C300 200 296 92 232 74C190 64 170 104 172 140','#8C8A4E',6)+S('M286 302C250 262 214 262 190 284M286 302C318 256 350 262 366 288','#7A7844',5)
    a+=G(172,132,184,1.25,flor('#E9DFC9','#CDBE9E','#C08A2E','#99691C'))+G(192,280,216,.72,spath('#A79A4C','#776C2C','#D9CF8E'),.5)+G(364,284,160,.7,spath('#A79A4C','#776C2C','#D9CF8E'),.5)
    a+=El(110,296,20,7,'#CDBE9E')+El(134,302,12,4.5,'#E9DFC9')
    return widget(d,a,T(28,30,'3',150,'#F3EAD6','line-height:.86')+T(30,166,'días',38,'#F3EAD6','line-height:1;font-style:italic')+T(30,202,'tarde',38,'#F3EAD6','line-height:1;font-style:italic')+BTN('#F3EAD6','#2F3A47',33,'font-weight:400;'),'Flor de espatifilo inclinada y marchita')
def r_troquel():
    k='r8';d=lg(k+'a',[(0,'#FF8FB0'),(1,'#F2557F')])
    d+=f'<mask id="{k}m"><rect width="{W}" height="{H}" fill="#fff"/><text x="174" y="246" font-size="236" text-anchor="middle" fill="#000" transform="rotate(8 174 170)" style="font-family:\'Bricolage Grotesque\',sans-serif;font-weight:800">1</text></mask>'
    L=lambda a_,b_,v_:G(214,352,-10,3.55,P('M0 0C-20 10 -47 -4 -49 -36C-51 -70 -26 -92 0 -104Z',a_)+P('M0 0C20 10 47 -4 49 -36C51 -70 26 -92 0 -104Z',b_))
    a=P(FULL,f'url(#{k}a)')+f'<g transform="translate(6 10)" opacity=".25"><g mask="url(#{k}m)">{L("#5A0F2E","#5A0F2E","")}</g></g><g mask="url(#{k}m)">{L("#35B26C","#14764A","")}'
    a+=S('M214 352L151 -8','#A9EBA0',5)+S('M210 318C150 300 90 262 44 214M196 236C250 220 300 190 350 160M206 296C260 290 320 262 366 222M184 150C220 134 270 108 306 84M190 200C130 190 80 160 40 130','#A9EBA0',2.6,'opacity=".6"')+'</g>'
    return widget(d,a,T(262,246,'día<br>queda',28,'#EFFFE0','font-weight:800;line-height:1')+T(84,284,'Monstera',25,'#EFFFE0','font-weight:800;line-height:1')+BTN('#5A0F2E','#FFE1EA',28),'Hoja de monstera con un uno recortado')
def r_ultima():
    k='r9';d=lg(k+'a',[(0,'#FFE36A'),(1,'#FFC22E')])+lg(k+'b',[(0,'#48C173'),(1,'#1B8A4E')])+lg(k+'c',[(0,'#2C9A5C'),(1,'#0D5B3A')])+lg(k+'d',[(0,'#5BC8E8'),(1,'#1C7FB8')])
    a=P(FULL,f'url(#{k}a)')+S('M190 44C196 20 216 6 240 -8','#0D5B3A',9)
    a+=G(190,40,180,2.42,P('M0 0C-8 13 -38 16 -47 -8C-56 -38 -26 -72 0 -100Z',f'url(#{k}c)')+P('M0 0C8 13 38 16 47 -8C56 -38 26 -72 0 -100Z',f'url(#{k}b)'),3.05)
    a+=P('M190 276C196 290 206 296 206 306A16 16 0 0 1 174 306C174 296 184 290 190 276Z',f'url(#{k}d)')+El(184,304,3.4,5,'#E4F8FF')
    return widget(d,a,text(190,72,250,'HOY',88,'#F6FFD9','font-weight:700')+text(190,162,200,'toca poto',27,'#F6FFD9','font-weight:600')+B(22,330,336,62,'#0D5B3A','#FFF0A8',29,'font-weight:700;'),'Hoja de poto con una gota en la punta')
def r_entre():
    k='ra';d=lg(k+'a',[(0,'#F9EFD9'),(1,'#F2D6B0')])
    bl=lambda x,r_,s,c,w_=None:G(x,344,r_,s,snake(*c),w_ or s*.92)
    c1=('#2F9E62','#0F5A3C','#F2D84A');c2=('#1D7A52','#0A4430','#D9C23E')
    a=P(FULL,f'url(#{k}a)')+bl(66,-7,2.7,c2)+bl(190,2,3.1,c2)+bl(314,8,2.75,c2)
    a+=f'<text x="190" y="236" font-size="206" text-anchor="middle" fill="#E2452E" textLength="330" lengthAdjust="spacingAndGlyphs" style="font-family:Anton,sans-serif">HOY</text>'
    a+=bl(128,-2,2.35,c1,1.7)+bl(248,4,2.5,c1,1.7)
    return widget(d,a,BTN('#0A4430','#F9EFD9',32,'font-weight:400;'),'La palabra hoy entre hojas de lengua de suegra')
def r_soles():
    k='rb';d=lg(k+'a',[(0,'#FFD8C2'),(1,'#FF9E8A')])+lg(k+'s',[(0,'#FF6A3D'),(1,'#F23E5C')])
    a=P(FULL,f'url(#{k}a)')+Ci(122,142,62,f'url(#{k}s)')+Ci(262,142,62,f'url(#{k}s)')
    a+=palm('#0F6B58',-16,330,150,214,-50,74,15,.075)+palm('#0B4F45',-20,250,84,180,-30,54,13,.08)+palm('#0F6B58',398,330,226,232,54,74,15,.075)+palm('#0B4F45',402,260,310,186,34,54,13,.08)+palm('#17876A',190,350,196,214,6,48,13,.08)
    return widget(d,a,T(28,28,'Dos soles y riegas',34,'#5A1424','font-weight:700;line-height:1')+BTN('#0B4F45','#FFE6D6',29,'font-weight:700;padding-top:8px;'),'Dos soles entre hojas verdes de areca: quedan dos días')
def r_caida():
    k='rc';d=lg(k+'a',[(0,'#D7D3EA'),(1,'#A79FCB')])
    a=P(FULL,f'url(#{k}a)')+R(210,132,190,12,'#FFFFFF')+R(210,144,190,7,'#7E74A8')
    x=296
    a+=S('M296 86C268 58 246 76 244 112C242 138 246 150 246 162M296 86C318 60 344 72 346 104','#8A6A22',4)+G(246,158,186,.5,heart(*YE),.36)+G(346,100,176,.48,heart(*YE),.36)+pot(x,132,62,44,'#6E63A0','#8A7FBE','#3A3168')
    a+=S('M232 176C200 196 246 214 214 236','#FFFFFF',3,'stroke-dasharray="2 9" opacity=".9"')+G(206,250,248,.62,heart(*YE),.5)+El(180,304,46,6,'#6E63A0','opacity=".35"')
    return widget(d,a,T(28,22,'1',196,'#2E2558','font-weight:900;line-height:.94;letter-spacing:-.04em')+T(28,212,'día<br>tarde',36,'#2E2558','font-weight:900;line-height:.98')+T(238,262,'Poto peq.',25,'#2E2558','font-weight:700;line-height:1')+BTN('#2E2558','#F6E3A8',29,'font-weight:900;'),'A un poto pequeño se le cae una hoja')
U='Unbounded:wght@200..900';brg='Bricolage+Grotesque:opsz,wdth,wght@12..96,75..100,200..800';rug='Rubik:wght@300..900'
FRA=[('FraLamparas','Espatifilo · Lámparas',f_lamparas,DM,'DM+Serif+Display'),('FraContraluz','Monstera · Contraluz',f_contraluz,BR,brg),('FraCortina','Poto · Cortina',f_cortina,IS,ISg),('FraDiagonal','Lengua · Diagonal',f_diagonal,BS,BSg),('FraAbanico','Areca · Abanico',f_abanico,GA,'Gabarito:wght@400..900'),('FraVentana','Poto pequeño · Ventana',f_ventana,GA,'Gabarito:wght@400..900'),
('FraReflejo','Espatifilo · Reflejo',f_reflejo,DM,'DM+Serif+Display'),('FraSelva','Monstera · Selva',f_selva,BR,brg),('FraGuardia','Lengua · Guardia',f_guardia,GA,'Gabarito:wght@400..900'),('FraPersiana','Areca · Persiana',f_persiana,IS,ISg),('FraRocio','Poto · Rocío',f_rocio,BR,brg),('FraPapel','Todas · Papel',f_papel,RU,rug)]
REG=[('RegGota','Espatifilo · Gota (queda 1)',r_gota,BR,brg),('RegRegadera','Monstera · Regadera (hoy)',r_regadera,AY,'Anybody:wdth,wght@50..150,100..900'),('RegColgado','Poto · Colgado (2 tarde)',r_colgado,RU,rug),('RegGrietas','Lengua · Grietas (4 tarde)',r_grietas,BS,BSg),('RegSolazo','Areca · Solazo (1 tarde)',r_solazo,DM,'DM+Serif+Display'),('RegEncima','Poto pequeño · Encima (quedan 2)',r_encima,RU,rug),
('RegReverencia','Espatifilo · Reverencia (3 tarde)',r_reverencia,IS,ISg),('RegTroquel','Monstera · Troquel (queda 1)',r_troquel,BR,brg),('RegUltima','Poto · Última gota (hoy)',r_ultima,FR,'Fredoka:wght@300..700'),('RegEntre','Lengua · Entre hojas (hoy)',r_entre,AN,'Anton'),('RegSoles','Areca · Dos soles (quedan 2)',r_soles,JO,'Josefin+Sans:wght@100..700'),('RegCaida','Poto pequeño · Caída (1 tarde)',r_caida,RU,rug)]
def board1(f,title,fn,font,gf):
    global FW,FH
    o=(FW,FH);FW,FH=460,490
    s=board(f,title,lambda st:fn() if st=='sed' else '',font,gf).replace('padding:40px 50px','padding:40px');FW,FH=o
    return s
