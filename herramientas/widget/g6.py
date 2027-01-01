_s=open('/home/claude/cuenta/g5.py').read();exec(_s[:_s.index('\ndef main():')])
def cie(d,a,k,n,fr,y,tx,bb,bt,alt,x=25,sz=33,tl=None):
    lg_=max(map(len,fr.split('<br>')));sz=min(sz,round(325/(lg_*.485)));h=t(x,y,fr,sz,tx,'letter-spacing:-.02em;line-height:.98;white-space:nowrap;',wt=900);tl=tl or tx
    es='Toca hoy' if n==0 else (f'{-n} días tarde' if n<-1 else '1 día tarde') if n<0 else 'Falta 1 día' if n==1 else f'Faltan {n} días'
    if n>2: h+=t(26,360,f'{NAME[k]} · en {n} días',23,tl,'white-space:nowrap;',wt=700)
    else: h+=t(26,331,NAME[k],23,tl,'white-space:nowrap;',wt=900)+t(26,358,es,20,tl,'white-space:nowrap;',wt=600)+B(236,326,122,60,bb,bt,24)
    return widget(d,a,h,f'{alt}. {NAME[k]}, {es.lower()}')
def est(n,sd,c,y1=250,w=380): 
    q=random.Random(sd);return ''.join(Ci(round(q.uniform(8,w-8)),round(q.uniform(8,y1)),q.choice([1.3,1.8,2.6]),c,'opacity=".8"') for _ in range(n))
def nubes(x,y,s,c,o=1): return G(x,y,0,s,P('M-50 14C-66 14 -68 -6 -50 -8C-50 -28 -22 -32 -14 -16C-4 -34 26 -30 26 -10C44 -14 54 12 36 14Z',c),None) if o==1 else f'<g opacity="{o}">{nubes(x,y,s,c)}</g>'
def tenta(pts,w0,w1,c): # brazo que se afina
    b=bez(pts,16);N=len(b);return unary_union([Point(b[i]).buffer((w0+(w1-w0)*i/(N-1))/2) for i in range(N)]),b
# 1
def ballena():
    d=lg('a',[(0,'#151B5E'),(.6,'#6A3FA8'),(1,'#F48FA0')])+lg('w',[(0,'#4F7DE8'),(1,'#22348F')],(0,0,.2,1))+som('s',0,12,10,.3,'#120A3A');c='M26 206C28 142 92 108 172 112C250 116 304 152 326 188C336 168 340 146 330 122C350 124 364 138 362 156C374 142 392 142 400 152C390 182 368 204 342 212C320 258 248 288 168 284C88 280 24 260 26 206Z'
    d+=f'<clipPath id="c"><path d="{c}"/></clipPath>';a=P(FULL,'url(#a)')+est(34,4,'#FFFFFF',230)+nubes(70,300,1.5,'#FFC2C8',.5)+nubes(330,262,1.2,'#FFC2C8',.4)
    a+=f'<g filter="url(#s)">{G(150,120,-4,.8,fig("pot",V1))}{P(c,"url(#w)")}</g><g clip-path="url(#c)">{P("M10 214C70 262 180 262 318 214C300 300 60 320 10 214Z","#DDE8FF")}{S("M52 246C96 262 150 266 210 258M66 262C110 276 160 278 214 270M90 278C130 288 170 288 210 282","#9DB4F0",4)}{P("M150 236C150 262 128 290 104 296C98 272 112 246 132 232Z","#1C2C80")}</g>'
    a+=Ci(78,204,8,'#0C1240')+Ci(75,201,2.8,'#FFFFFF')+S('M44 224C58 236 80 238 96 232','#16246E',4)+El(150,118,20,6,'#1A2A7A')+nubes(280,290,1.7,'#FFD6D4',.85)+nubes(110,306,1.3,'#FFE4DC',.9)
    return cie(d+fade('#5A2A78',.66,.82),a+P(FULL,'url(#b)'),'pot',5,'Respiro hondo.<br>Y floto.',288,'#FFFFFF','','','Una ballena que vuela con un poto saliendo del espiráculo')
# 2
def rana():
    d=lg('a',[(0,'#FFE08A'),(1,'#FF9E5E')])+lg('r',[(0,'#E8467C'),(1,'#A81E5A')])+som('s',0,7,6,.28,'#7A2A08');a=P(FULL,'url(#a)')+Ci(296,84,54,'#FFF3C4','opacity=".6"')
    a+=P('M-10 322C70 296 180 300 390 316V420H-10Z','#8A2A3E')+''.join(S(f'M{x} 322C{x+q} 280 {x+q*1.6} 250 {x+q*2.4} 226','#C2502E',6) for x,q in((318,8),(340,14),(356,10),(20,-4)))
    a+=f'<g filter="url(#s)">'+P('M30 320C14 284 34 232 110 226C190 232 210 284 196 320Z','url(#r)')+P('M22 322C0 300 10 262 40 262C60 268 62 306 58 322ZM204 322C226 300 216 262 186 262C166 268 164 306 168 322Z','#C82F68')+'</g>'
    a+=f'<g filter="url(#s)">'+P('M20 214C20 160 64 150 114 150S208 160 208 214C208 256 160 270 114 270S20 256 20 214Z','url(#r)')+Ci(60,158,29,'#E8467C')+Ci(168,158,29,'#E8467C')+'</g>'
    a+=Ci(60,156,20,'#FFF6DC')+Ci(168,156,20,'#FFF6DC')+Ci(66,152,10,'#2A0A1E')+Ci(174,152,10,'#2A0A1E')+Ci(69,148,3.4,'#FFF')+Ci(177,148,3.4,'#FFF')+P('M44 204C70 226 158 226 186 204C182 246 150 256 114 256S48 246 44 204Z','#5A0C2E')+Ci(100,184,3,'#8A1848')+Ci(128,184,3,'#8A1848')
    a+=f'<g filter="url(#s)">{G(122,244,52,2.45,snake("#3FB884","#0F5E4C","#FFE06A"),2.1)}</g>'+P('M60 236C80 258 150 258 170 236C172 262 146 272 114 272S56 262 60 236Z','#C82F68')
    a+=f'<g filter="url(#s)">{drop(322,92,2.1,"#2F8FF0")}</g>'+S('M312 98q3 9 9 10','#FFF',3.4)
    return cie(d,a,'len',3,'Cazo lo que cae.<br>Con mi lengua.',22,'#5A1230','','','Una rana cuya lengua es una hoja de lengua de suegra atrapa una gota',tl='#FFE6C8')
# 3
def ovni():
    d=lg('a',[(0,'#0B1030'),(1,'#2C2A6E')])+lg('r',[(0,'#C8FF8A',.95),(1,'#C8FF8A',.08)])+lg('m',[(0,'#D9E2FF'),(1,'#7C86C8')])+lg('v',[(0,'#BDF5FF',.95),(1,'#4AB8E8',.75)])+som('s',0,8,7,.4,'#000000');a=P(FULL,'url(#a)')+est(40,9,'#FFFFFF',240)+Ci(64,70,22,'#FFE3A8')+Ci(72,64,20,'#10163C')
    a+=P('M-10 262C60 232 140 244 210 248S330 230 390 256V420H-10Z','#171A4C')+El(196,262,84,15,'#C8FF8A','opacity=".55"')+P('M146 118H246L284 262C250 278 142 278 108 262Z','url(#r)')
    a+=f'<g filter="url(#s)">{G(196,206,-13,.86,potted("mon",0,30,.72,V3,("#FF8A5C","#FFB08A","#9A3A1E"),62,42))}</g>'
    a+=f'<g filter="url(#s)">{P("M148 78C148 34 244 34 244 78Z","url(#v)")}{G(196,80,0,.34,"")}{El(196,68,17,19,"#8FE07A")}{El(189,64,5,8,"#12203A","transform=\'rotate(18 189 64)\'")}{El(203,64,5,8,"#12203A","transform=\'rotate(-18 203 64)\'")}{P("M84 94C84 72 308 72 308 94C308 122 246 130 196 130S84 122 84 94Z","url(#m)")}{El(196,86,86,13,"#F2F5FF")}</g>'+''.join(Ci(x,y,6.5,c) for x,y,c in((112,102,'#FFD65A'),(154,113,'#FF7AA8'),(196,117,'#FFD65A'),(238,113,'#FF7AA8'),(280,102,'#FFD65A')))
    a+=''.join(G(x,y,r,.32,monst(*V2)) for x,y,r in((120,214,-60),(268,196,50),(262,240,150)))
    return cie(d,a,'mon',2,'Si no riegas tú,<br>vienen ellos.',260,'#F3FFE4','#C8FF8A','#12183E','Un ovni se lleva a la monstera')
# 4
def buzo():
    d=rg('a',[(0,'#3FC0C8'),(1,'#063A5A')],'cx=".5" cy=".28" r=".85"')+lg('l',[(0,'#FFD98A'),(.5,'#E09A3A'),(1,'#9A5418')],(0,0,1,1))+rg('v',[(0,'#E8FFFA'),(1,'#8ADCD4')])+som('s',0,10,8,.35,'#021E30')+'<clipPath id="c"><circle cx="190" cy="136" r="66"/></clipPath>'
    a=P(FULL,'url(#a)')+P('M60 -20L10 330H110L120 -20ZM190 -20L200 330H290L240 -20Z','#FFFFFF','opacity=".07"')
    a+=S('M268 178C330 190 372 150 350 96S330 10 372 -20','#7A3E12',20)+S('M268 178C330 190 372 150 350 96S330 10 372 -20','#C8782E',12)
    a+=f'<g filter="url(#s)">{P("M94 246C94 214 286 214 286 246L300 286C250 306 130 306 80 286Z","url(#l)")}{Ci(190,136,102,"url(#l)")}</g>'+Ci(190,136,82,'#8A4A14')+Ci(190,136,76,'#F2BE62')+Ci(190,136,66,'url(#v)')
    a+=f'<g clip-path="url(#c)">{P("M110 176C150 168 230 168 270 176V220H110Z","#7A4426")}{G(190,182,0,1.15,fig("peq",V1))}</g>'+S('M146 106C152 92 164 82 178 78','#FFF',8,'opacity=".85"')
    a+=''.join(Ci(round(190+79*math.cos(i*math.pi/6)),round(136+79*math.sin(i*math.pi/6)),4.6,'#8A4A14') for i in range(12))+''.join(Ci(x,258,7,'#7A3E12') for x in(118,154,226,262))+R(170,22,40,18,'#B8701E',7)
    fis=lambda x,y,s,c,c2,f=1:f'<g transform="translate({x} {y}) scale({s*f} {s})">{P("M-26 0C-14 -20 16 -18 30 0C16 18 -14 20 -26 0Z",c)}{P("M-22 0L-44 -15C-38 -4 -38 4 -44 15Z",c)}{P("M-4 -15C4 -6 4 6 -4 15L4 14C12 6 12 -6 4 -14Z",c2)}{Ci(17,-3,3.2,"#101A30")}</g>'
    a+=fis(48,84,.9,'#FF8A5C','#FFE6D0')+fis(36,206,.62,'#FFD65A','#E8902E')+fis(336,232,.8,'#FF7AA8','#FFE0EC',-1)+''.join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="none" stroke="#E8FFFF" stroke-width="2.6" opacity=".75"/>' for x,y,r in((300,60,9),(318,34,6),(92,34,7),(76,14,4)))
    return cie(d+fade('#063A5A',.62,.78),a+P(FULL,'url(#b)'),'peq',6,'Trabajo bien<br>bajo presión.',288,'#F2FFFC','','','Poto pequeño dentro de una escafandra de buzo')
# 5
def busto():
    d=lg('a',[(0,'#FF8E6E'),(1,'#E2476A')],(0,0,.4,1))+lg('m',[(0,'#FFFFFF'),(1,'#D3CBE0')],(1,0,0,1))+som('s',0,8,8,.3,'#5A0F2E');cab='M140 292C146 262 142 244 128 218C108 180 112 128 154 108C196 90 236 108 240 138C242 152 248 160 260 178C264 185 257 189 249 190C252 198 254 202 249 206C254 210 252 216 247 218C251 230 242 242 222 239C211 238 206 244 209 262C212 278 222 286 236 292Z'
    d+=f'<clipPath id="c"><path d="{cab}"/></clipPath>';a=P(FULL,'url(#a)')+Ci(190,160,138,'#FFB48A','opacity=".45"')
    pe=lambda L:''.join(palm(c,160,128,x,y,b_,L_,17,.1,5) for c,x,y,b_,L_ in L)
    a+=f'<g filter="url(#s)">{pe([("#0E6B4C",42,60,24,46),("#0E6B4C",30,140,34,44),("#0E6B4C",48,214,30,40),("#17885C",84,18,14,48),("#17885C",296,48,-26,46),("#17885C",238,12,-16,48)])}</g>'
    a+=f'<g filter="url(#s)">{P(cab,"url(#m)")}</g><g clip-path="url(#c)">{P("M100 90C130 150 128 220 170 300H90Z","#B9AECB","opacity=\'.55\'")}</g>'+S('M212 160C220 166 230 166 238 160','#8C7FA6',4)+S('M206 144C216 137 230 137 240 143','#8C7FA6',5)+S('M232 207C238 209 244 208 248 206','#8C7FA6',3.4)+S('M172 176C160 168 152 182 160 194C166 202 176 198 174 188','#A89CBE',4)
    a+=f'<g filter="url(#s)">{pe([("#2FB07A",112,22,18,46),("#2FB07A",190,6,-6,46),("#2FB07A",58,96,30,44),("#4CC98E",262,86,-30,38),("#4CC98E",92,180,30,38)])}</g>'
    a+=f'<g filter="url(#s)">{P("M104 288H272V304H104Z","#FFFFFF")}{P("M118 304H258V420H118Z","#E9E2F2")}</g>'.replace('V420','V322')+P('M0 318H380V410H0Z','#A8254E')
    return cie(d,a,'are',5,'Pelazo.',321,'#FFF6EA','','','Un busto de mármol con el pelo de areca',tl='#FFE9DC') .replace('Pelazo.','Pelazo.')
# 6
def pulpo():
    d=rg('a',[(0,'#FFD0B8'),(1,'#F0786E')],'cx=".5" cy=".3" r=".9"')+lg('o',[(0,'#7A5CF5'),(1,'#4327B0')])+som('s',0,6,5,.26,'#6A1230');a=P(FULL,'url(#a)');cx,cy=190,120
    T=[([(160,160),(110,196),(70,170),(52,110)],V1,-10),([(170,170),(120,230),(50,236),(26,190)],V3,-24),([(180,176),(160,226),(112,244),(84,226)],V2,-70),([(200,176),(222,226),(270,246),(300,222)],V1,66),([(210,170),(262,230),(332,232),(354,186)],V2,22),([(220,160),(272,196),(312,166),(330,104)],V3,12)]
    b_='';l_=''
    for i,(p,c,r) in enumerate(T):
        g,ps=tenta(p,32,11,0);b_+=P(dp(g.simplify(.3)),'url(#o)' if 0 else ramp(['#5A3AD0','#7A5CF5'],i/5));N=len(ps)
        b_+=''.join(Ci(round(ps[j][0],1),round(ps[j][1],1),round(5.2-3*j/N,1),'#C3B2FF') for j in range(3,N-1,2));x,y=ps[-1];l_+=G(round(x),round(y+3),r,.72,heart(*c))
    a+=f'<g filter="url(#s)">{l_}</g><g filter="url(#s)">{b_}</g><g filter="url(#s)">{P("M112 128C108 62 144 26 190 26S272 62 268 128C266 160 244 186 190 186S114 160 112 128Z","url(#o)")}</g>'+S('M136 84C142 66 154 54 168 48','#B9A6FF',8,'opacity=".7"')
    a+=Ci(162,122,19,'#FFF')+Ci(218,122,19,'#FFF')+Ci(166,126,9.5,'#1A1040')+Ci(222,126,9.5,'#1A1040')+Ci(169,122,3,'#FFF')+Ci(225,122,3,'#FFF')+S('M176 158Q190 150 204 158','#1F1060',5)+S('M146 98L172 104M234 98L208 104','#2A1870',5)
    return cie(d+fade('#C23A56',.56,.68),a+P(FULL,'url(#b)'),'pot',1,'Ocho brazos y aquí<br>no riega nadie.',256,'#FFF4EC','#FFE0A8','#5A1230','Un pulpo sostiene hojas de poto con cada brazo')
# 7
def vinilo():
    d=lg('a',[(0,'#FFD24A'),(1,'#FF9A2E')],(0,0,1,1))+som('s',0,7,6,.3,'#7A3408')+lg('g',[(0,'#2FA06E'),(1,'#0B4F3E')],(0,0,1,1));hu=re.sub(r'^','',SIL['mon'])
    d+=f'<clipPath id="c"><path d="{hu}" clip-rule="evenodd" transform="translate(164 264) rotate(-8) scale(2.5 2.35)"/></clipPath>';a=P(FULL,'url(#a)')+R(18,16,344,258,'#F2F0E8',26)+R(18,262,344,14,'#CFC8B8',10)
    a+=Ci(164,146,120,'#D9D4C6')+Ci(164,146,112,'#2A2630')+Ci(164,146,104,'#38323F')
    a+=f'<g filter="url(#s)"><path d="{hu}" fill="url(#g)" fill-rule="evenodd" transform="translate(164 264) rotate(-8) scale(2.5 2.35)"/></g><g clip-path="url(#c)">'+''.join(f'<circle cx="164" cy="146" r="{r}" fill="none" stroke="{"#CFF7C0" if r%3 else "#083A2E"}" stroke-width="1.6" opacity=".4"/>' for r in range(38,170,6))+P('M164 146L60 -10H120ZM164 146L270 310H206Z','#FFFFFF','opacity=".14"')+'</g>'
    a+=Ci(164,146,31,'#FF6A4A')+Ci(164,146,31,'none','stroke="#FFF3DC" stroke-width="3"')+Ci(164,146,5,'#2A2630')
    a+=f'<g filter="url(#s)">{Ci(322,58,22,"#C9C3D4")}{Ci(322,58,12,"#5A5468")}{S("M322 58L326 168L268 226","#E6E2EE",9)}{G(262,232,45,1,R(-10,-14,20,30,"#3A3446",5))}</g>'+Ci(322,238,12,'#FF6A4A')+R(306,204,6,18,'#B9B2A2',3)+R(318,204,6,18,'#B9B2A2',3)+R(330,204,6,18,'#B9B2A2',3)
    a=P(FULL,'url(#a)')+G(15,-8,0,.92,a.replace(P(FULL,'url(#a)'),'',1));return cie(d,a,'mon',1,'Rayada en la misma:<br>agua, agua, agua.',264,'#4A1C04','#4A1C04','#FFE6A8','Un tocadiscos que pincha una hoja de monstera',sz=26)
# 8
def rape():
    d=rg('a',[(0,'#12506A'),(.6,'#07263E'),(1,'#030F1E')],'cx=".26" cy=".3" r=".9"')+blur('f',22)+lg('p',[(0,'#5A4A9A'),(1,'#221A4E')],(0,0,1,1))+som('s',0,6,6,.5,'#000000');a=P(FULL,'url(#a)')+est(16,3,'#8FE8E0',290)
    a+=Ci(92,92,74,'#FFF3B8','opacity=".55" filter="url(#f)"')+S('M262 92C232 14 128 6 100 74','#6E5CB4',8)+f'<g filter="url(#s)">{G(98,150,0,1.0,flor("#FFFFFF","#EAF5DC","#FFD23F","#E0901E"))}</g>'
    cu='M392 74C330 58 246 74 204 132C190 152 184 166 178 180C200 178 214 184 226 192C214 200 196 214 184 236C216 288 300 306 392 292Z'
    a+=f'<g filter="url(#s)">{P(cu,"url(#p)")}</g>'+P('M178 180C200 178 214 184 226 192C214 200 196 214 184 236C200 232 250 232 286 214C296 196 262 172 178 180Z','#1A0A2A')
    a+=''.join(P(f'M{x} {y}l7 {h}l9 {-h+q}Z','#F6F3E0') for x,y,h,q in((184,180,22,0),(202,179,28,1),(222,181,20,3),(240,184,24,4),(258,190,15,4)))+''.join(P(f'M{x} {y}l8 {-h}l9 {h+q}Z','#F6F3E0') for x,y,h,q in((192,234,26,-1),(212,232,32,-1),(234,230,24,-2),(254,225,18,-4)))
    a+=Ci(252,126,21,'#FFF6C8')+Ci(246,126,9,'#14081E')+Ci(243,122,3,'#FFF')+S('M226 104L262 96','#1C1440',7)+P('M330 180C356 164 372 176 380 196C366 216 344 220 326 208Z','#7A68C0')+S('M340 184L366 190M338 196L362 204','#3A2E74',3)+P('M300 74C312 40 346 34 380 44V80Z','#6E5CB4')+''.join(Ci(x,y,3,'#8FE8E0','opacity=".7"') for x,y in((300,120),(322,140),(300,250),(330,262),(356,130)))
    return cie(d+fade('#030F1E',.6,.76),a+P(FULL,'url(#b)'),'esp',1,'Ven. Acércate.<br>Trae agua.',250,'#F6FFE6','#FFE98A','#07263E','Un pez abisal cuyo cebo es la flor del espatifilo')
# 9
def serpiente():
    d=lg('a',[(0,'#F9C8E0'),(1,'#D978B8')],(0,0,.4,1))+som('s',0,8,6,.3,'#5A104A')+lg('p',[(0,'#F28A4A'),(1,'#A83E1E')],(0,0,1,0));a=P(FULL,'url(#a)')+Ci(206,132,112,'#FFE6F2','opacity=".55"')
    L=LineString(bez([(188,262),(188,214),(296,220),(298,168),(300,120),(110,176),(104,112),(100,64),(150,42),(204,56)],22));W_=lambda u:24-3*u
    def cinta(m,c):
        n_=90;l_=[];r_=[]
        for i in range(n_+1):
            z=L.length*i/n_;pt_=L.interpolate(z);an=math.radians(ang(L,z)+90);w=W_(i/n_)+m;l_.append((pt_.x+w*math.cos(an),pt_.y+w*math.sin(an)));r_.append((pt_.x-w*math.cos(an),pt_.y-w*math.sin(an)))
        return P(dp(unary_union([Polygon(l_[i:i+2]+r_[i:i+2][::-1]).buffer(.6) for i in range(n_)])),c)
    zz=''
    for i in range(3,54):
        z=L.length*i/54;pt_=L.interpolate(z);an=ang(L,z)+90;w=W_(i/54)-6;zz+=f'<g transform="translate({pt_.x:.1f} {pt_.y:.1f}) rotate({an:.0f})">{S(f"M{-w:.0f} 0Q{-w/2:.0f} -5 0 0T{w:.0f} 0","#0C5A44",4.6 if i%2 else 2.8)}</g>'
    a+=f'<g filter="url(#s)">{cinta(0,"#FFDC5A")}{cinta(-5,"#35B07E")}{zz}</g>'
    a+=f'<g filter="url(#s)">{G(206,56,8,1,P("M-22 -24C10 -36 56 -28 66 0C56 28 10 34 -22 24Z","#FFDC5A")+P("M-20 -18C10 -29 48 -22 58 0C48 22 10 28 -20 18Z","#2A9E70"))}</g>'+S('M270 65H292M292 65L304 56M292 65L304 74','#E0304E',4.4)+Ci(236,48,8.5,'#FFF8DC')+El(238,48,3,7,'#1A0A1E')+Ci(258,66,2,'#0C4A38')
    a+=f'<g filter="url(#s)">{P("M112 252H264L246 330H130Z","url(#p)")}{R(102,238,172,30,"#FFA066",10)}</g>'+S('M126 292q12 -10 24 0t24 0t24 0t24 0t24 0','#FFD0A0',5)
    a=P(FULL,'url(#a)')+G(36,2,0,.84,a.replace(P(FULL,'url(#a)'),'',1))+P('M0 272H380V410H0Z','#7A1E68')+P('M0 272H380V278H0Z','#A8408E')
    return cie(d,a,'len',8,'Sin veneno.<br>Con opinión.',292,'#FFF2FA','','','Una lengua de suegra convertida en serpiente que sale del tiesto',tl='#FFE6F4').replace('top:22px','top:22px')
# 10
def flamenco():
    d=lg('a',[(0,'#BFF0E4'),(1,'#FFE3C8')],(0,0,0,.7))+som('s',0,6,5,.22,'#6A2A3E')+lg('f',[(0,'#FF9FB8'),(1,'#F0527E')],(0,0,1,1));a=P(FULL,'url(#a)')+Ci(286,86,42,'#FF9A6A','opacity=".8"')
    a+=P('M0 236H380V410H0Z','#3FB0B0')+''.join(R(x,y,w,5,'#C6F2EA',2.5,'opacity=".7"') for x,y,w in((20,256,70),(250,250,90),(200,284,60),(40,296,50),(300,300,60)))
    a+=f'<g filter="url(#s)">{G(330,244,6,1.05,fig("esp",V2))}{G(36,246,-6,.8,fig("esp",V1))}</g>'
    def fl(x,y,s,m=1):
        return f'<g transform="translate({x} {y}) scale({s*m} {s})">'+S('M6 40V132','#E0486E',6)+S('M-6 40L-26 78L2 84','#E0486E',6)+S('M6 132H22','#E0486E',6)+G(-62,34,72,1.35,spath('url(#f)','#D93E6C','#FFD0DC'),1.5)+S('M52 -2C96 -14 82 -58 56 -76S26 -124 54 -134','url(#f)' if 0 else '#F7739A',15)+Ci(60,-134,15,'#F7739A')+P('M70 -142C88 -142 96 -128 92 -112C84 -116 74 -122 66 -124Z','#FFF3E6')+P('M88 -128C94 -122 95 -114 92 -106C86 -110 82 -114 80 -118Z','#2A1020')+Ci(62,-137,2.8,'#2A1020')+'</g>'
    a+=f'<g filter="url(#s)">{fl(170,146,.92)}</g>'+El(180,268,40,6,'#1E7A80','opacity=".5"')
    return cie(d+lg('b',[(0,'#1C7078',0),(1,'#1C7078')],(0,.7,0,.84)),a+P(FULL,'url(#b)'),'esp',4,'A la pata coja<br>hasta el riego.',288,'#F2FFFA','','','Un flamenco cuyo cuerpo es una hoja de espatifilo rosa')
# 11
def paraguas():
    d=lg('a',[(0,'#3A5CA8'),(1,'#8FB4E8')])+som('s',0,6,6,.3,'#0C1E48');rnd=random.Random(4);a=P(FULL,'url(#a)')+''.join(S(f'M{x} {y}l-7 26','#CFE2FF',3,'opacity=".6"') for x,y in[(round(rnd.uniform(0,400)),round(rnd.uniform(-10,280))) for _ in range(46)])
    a+=P('M-10 300C80 286 300 286 390 300V420H-10Z','#22366E')+El(196,304,120,10,'#CFE2FF','opacity=".25"')
    hj=G(190,150,0,1,f'<g transform="scale(1 .62)">{G(0,60,0,2.55,monst("#6FD07A","#2F9A5A","#F1FFC6"),3.1)}</g>')
    # hoja como cúpula: vista de lado, nervio en el centro
    a+=S('M190 100V270C190 288 214 288 214 272','#5A3418',7)
    gato='M150 302C138 268 146 238 168 230C166 214 166 200 170 190L184 202C190 200 202 200 208 202L222 190C226 200 226 214 224 230C246 240 252 270 242 302Z'
    a+=f'<g filter="url(#s)">{G(-14,0,0,1,P(gato,"#FF9A4A"))}{S("M232 298C262 300 268 268 252 256","#FF9A4A",13)}</g>'+G(-14,0,0,1,P('M172 194L184 202L176 208ZM220 194L208 202L216 208Z','#FFC9A0')+S('M178 219L188 222M214 219L204 222','#3A1408',4)+P('M192 228h8l-4 5Z','#3A1408')+S('M186 240Q196 234 206 240','#3A1408',3.2)+S('M170 228H154M170 234L156 238M222 228H238M222 234L236 238','#FFE6CC',2.4)+S('M160 262q10 -5 20 0M158 276q11 -5 22 0M212 262q10 -5 20 0M212 276q11 -5 22 0','#D9682A',4))
    a+=f'<g filter="url(#s)">{hj}</g>'
    for x,y in((120,150),(146,172),(236,168),(262,150)): a+=S(f'M{x} {y}V{y+44}','#CFF0FF',5,'opacity=".9"')+drop(x,y+66,.9,'#5AC0FF')
    a=P(FULL,'url(#a)')+G(0,-12,0,1,a.replace(P(FULL,'url(#a)'),'',1))+P('M0 330H380V410H0Z','#22366E');return cie(d,a,'mon',5,'Paraguas de diseño.<br>Con goteras.',297,'#F4F9FF','','','Un gato se moja bajo una hoja de monstera llena de agujeros',sz=26)
# 12
def hamaca():
    d=lg('a',[(0,'#0E1A4A'),(.7,'#3C3A92'),(1,'#D86A9A')])+lg('m',[(0,'#FFF6D0'),(1,'#F4C86A')],(0,0,0,1))+som('s',0,8,8,.35,'#050A28');a=P(FULL,'url(#a)')+est(36,14,'#FFFFFF',210)
    tr=lambda x0,x1,c:S(f'M{x0} 330C{x0+(x1-x0)*.2:.0f} 230 {x1-(x1-x0)*.1:.0f} 160 {x1} 92',c,13)
    cp=lambda x,y,c1,c2:''.join(palm(c,x,y,x+u,y+v,b_,34,15,.1,4) for c,u,v,b_ in((c2,-78,26,-30),(c2,80,22,30),(c1,-62,-34,-18),(c1,64,-36,18),(c1,-24,-60,-6),(c1,26,-60,6),(c2,-46,58,-26),(c2,48,56,26)))
    a+=S('M56 148L122 196M324 148L262 196','#FFE9C0',4)+f'<g filter="url(#s)">{G(192,196,0,1,P("M-82 -28C-70 44 70 44 82 -28C62 14 -62 14 -82 -28Z","url(#m)"))}</g>'+S('M164 208q7 5 14 0M196 208q7 5 14 0','#A8702A',3.6)+S('M182 219q6 4 12 0','#A8702A',3)
    a+=f'<g filter="url(#s)">{tr(20,52,"#5A3A6E")}{cp(52,92,"#2F8A8A","#1C5A74")}{tr(364,328,"#5A3A6E")}{cp(328,92,"#2F8A8A","#1C5A74")}</g>'
    q,_=mano('z z z',214,170,40);a+=P(q,'#FFE9C0','opacity=".9"')+P('M-10 326C80 296 300 296 390 326V420H-10Z','#150F38')
    return cie(d,a,'are',9,'Cerrado<br>por siesta.',268,'#FFF3E0','','','La luna duerme como hamaca entre dos arecas',x=118 if 0 else 25)
# 13
def matrioskas():
    d=lg('a',[(0,'#FFE9C2'),(1,'#FFC27A')],(0,0,.4,1))+som('s',0,7,6,.26,'#7A2A10');a=P(FULL,'url(#a)')+P('M0 226H380V410H0Z','#B8322E')+P('M0 226H380V233H0Z','#D9584A')
    def mu(x,y,s,c1,c2,c3):
        b_='M-46 0C-58 -30 -52 -72 -34 -88C-50 -112 -36 -146 0 -146S50 -112 34 -88C52 -72 58 -30 46 0C30 8 -30 8 -46 0Z'
        g=G(0,-138,0,.5,fig('peq',V1))+P(b_,c1)+P('M4 -146C38 -144 50 -112 34 -88C52 -72 58 -30 46 0C36 6 20 8 6 7C40 -30 40 -100 4 -146Z',mix(c1,'#000000',.22),'opacity=".5"')+Ci(0,-112,23,'#FFE3C8')+P('M-23 -114C-20 -138 20 -138 23 -114C12 -124 -12 -124 -23 -114Z','#5A2A14')+Ci(-8,-110,2.8,'#2A1010')+Ci(8,-110,2.8,'#2A1010')+Ci(-14,-103,4,'#FF9A8A','opacity=".8"')+Ci(14,-103,4,'#FF9A8A','opacity=".8"')+S('M-4 -100Q0 -97 4 -100','#A82A2A',2.4)
        g+=El(0,-40,30,32,c2)+G(0,-22,0,.42,heart(c3,mix(c3,'#000000',.25),'#FFFFFF'))+G(-3,-24,-62,.28,heart(c3,mix(c3,'#000000',.25),'#FFFFFF'))+G(3,-24,62,.28,heart(c3,mix(c3,'#000000',.25),'#FFFFFF'))+S('M-34 -88C-18 -80 18 -80 34 -88',c2,5)+S('M-44 -8C-26 0 26 0 44 -8',c2,4)
        return f'<g filter="url(#s)">{G(x,y,0,s,g)}</g>'
    a+=G(27,0,0,.86,mu(78,286,1.36,'#1F8A7A','#FFE3B0','#E0442E')+mu(182,290,1.04,'#E8554A','#FFF0D8','#1F8A5A')+mu(262,292,.78,'#F2A52A','#FFF6E0','#C2305E')+mu(322,294,.56,'#5A4AC8','#EDE6FF','#2FA06E'))
    return cie(d+fade('#8E1F24',.6,.72),a+P(FULL,'url(#b)'),'peq',2,'Dentro hay otro.<br>También con sed.',262,'#FFF3E0','#FFD98A','#6A1414','Muñecas rusas con un poto pequeño en la cabeza',tl='#FFF3E0')
# 14
def tarot():
    d=rg('a',[(0,'#5A2A8E'),(1,'#1C0B3E')],'cx=".5" cy=".36" r=".8"')+som('s',0,12,10,.5,'#0A0218')+lg('o',[(0,'#FFE9A8'),(1,'#D9A03A')],(0,0,1,1))+lg('c',[(0,'#1E5A7A'),(1,'#0C2A4E')]);a=P(FULL,'url(#a)')+est(26,8,'#FFE9A8',300)
    ra=''.join(P(f'M0 -44L{5 if i%2 else 7} {-62 if i%2 else -78}L{-5 if i%2 else -7} {-62 if i%2 else -78}Z' if 0 else f'M-6 -40L0 {-60 if i%2 else -76}L6 -40Z','url(#o)',f'transform="rotate({i*18})"') for i in range(20))
    q,x=mano('LA SED',0,0,30);
    ca=R(-90,-128,180,256,'url(#o)',14)+R(-82,-120,164,240,'#FFF6DC',9)+R(-75,-113,150,198,'url(#c)',6)+G(0,-48,0,.86,ra+Ci(0,0,40,'url(#o)')+El(-13,-6,5,7,'#6A3A0C')+El(13,-6,5,7,'#6A3A0C')+S('M-12 15Q0 8 12 15','#6A3A0C',4)+S('M-22 -20L-8 -16M22 -20L8 -16','#6A3A0C',3.6))
    ca+=P('M-75 58C-40 40 40 40 75 58V85H-75Z','#C8783A')+S('M-60 66L-46 60L-34 72M20 58L34 68L52 62','#8A4A1C',3)+G(0,68,0,.62,wilt('are',('#8FD07A','#4F9A4E','#E6F5B0')))+f'<g transform="translate({-x/2:.0f} 110)">{P(q,"#4A1C5E")}</g>'+Ci(-62,-100,4,'#FFE9A8')+Ci(62,-100,4,'#FFE9A8')
    a+=R(210,34,120,176,'#7A4AB8',12,'transform="rotate(14 270 122)"')+R(50,34,120,176,'#7A4AB8',12,'transform="rotate(-14 110 122)"')+f'<g filter="url(#s)">{G(190,130,-3,.9,ca)}</g>'
    return cie(d+fade('#1C0B3E',.6,.7),a+P(FULL,'url(#b)'),'are',1,'Veo agua en tu futuro.<br>Mañana.',258,'#FFF3D0','#FFD98A','#2A1054','Una carta de tarot llamada La Sed',sz=30)
# 15
def volcan():
    d=lg('a',[(0,'#3A0A2A'),(.6,'#C22E3E'),(1,'#FF9A4A')],(0,0,0,.8))+lg('v',[(0,'#5A2438'),(1,'#1E0A1A')])+som('s',0,6,6,.4,'#1A0410')+blur('f',14);a=P(FULL,'url(#a)')+El(190,150,120,70,'#FFC85A','opacity=".5" filter="url(#f)"')
    a+=''.join(Ci(x,y,r,c,'opacity=".9"') for x,y,r,c in((70,36,34,'#5A1A34'),(112,22,40,'#6A2238'),(300,30,38,'#5A1A34'),(346,52,28,'#4A142C'),(262,14,34,'#6A2238'),(30,60,24,'#4A142C')))
    LV=[(190,172,r,s,c) for r,s,c in((-78,1.0,V2),(78,1.02,V2),(-54,1.25,V1),(56,1.22,V1),(-28,1.42,V3),(30,1.4,V3),(0,1.55,V1))]
    a+=f'<g filter="url(#s)">{"".join(G(x+38*math.sin(math.radians(r)),y-22*math.cos(math.radians(r)),r,s*.86,monst(*c)) for x,y,r,s,c in LV)}</g>'
    a+=f'<g filter="url(#s)">{P("M-10 330C60 316 112 236 142 176C160 166 220 166 238 176C268 236 320 316 390 330V420H-10Z","url(#v)")}</g>'+El(190,175,48,10,'#FFD25A')+P('M148 176C150 200 166 206 164 232C162 250 178 252 180 232C182 212 194 214 196 240C198 276 216 280 216 250C216 220 230 208 232 176C206 188 172 188 148 176Z','#8FE07A')+P('M160 182C166 200 174 204 172 222','none')+S('M160 186C166 200 172 206 171 224M206 188C206 214 206 230 206 250','#E8FFC0',4,'opacity=".8"')
    a+=''.join(G(x,y,r,.3,monst(*V1)) for x,y,r in((60,120,-40),(322,128,60),(92,196,-110),(300,206,120)))
    return cie(d+fade('#1E0A1A',.62,.76),a+P(FULL,'url(#b)'),'mon',-3,'Estoy que<br>echo humo.',252,'#FFF0DC','#FFC85A','#4A1024','Un volcán en erupción de hojas de monstera')
# 16
def rupestre():
    d=lg('a',[(0,'#E8B478'),(.5,'#D08E52'),(1,'#8A4E26')],(0,0,.5,1))+f'<filter id="r" x="0" y="0" width="100%" height="100%"><feTurbulence type="fractalNoise" baseFrequency=".018 .03" numOctaves="4" seed="7"/><feColorMatrix type="matrix" values="0 0 0 0 .28 0 0 0 0 .12 0 0 0 0 .04 0 0 0 1.5 -.62"/></filter><filter id="w" x="-5%" y="-5%" width="110%" height="110%"><feTurbulence type="fractalNoise" baseFrequency=".05" numOctaves="2" seed="4" result="t"/><feDisplacementMap in="SourceGraphic" in2="t" scale="7" xChannelSelector="R" yChannelSelector="G" result="q"/><feTurbulence type="fractalNoise" baseFrequency=".6" numOctaves="2" seed="2"/><feColorMatrix type="matrix" values="0 0 0 0 1 0 0 0 0 1 0 0 0 0 1 0 0 0 -2.4 2.1" result="m"/><feComposite in="q" in2="m" operator="in"/></filter>'
    a=P(FULL,'url(#a)')+'<rect width="380" height="410" filter="url(#r)"/>';o='#7A1E12';o2='#2A120C'
    hum=lambda x,y,s,c,m=1:f'<g transform="translate({x} {y}) scale({s*m} {s})">{Ci(0,-58,9,c)}{S("M0 -48L-3 -12M-3 -12L-20 14L-26 30M-3 -12L14 10L24 26M0 -42L24 -50L16 -74M0 -42L-24 -50L-16 -74",c,7)}{P("M-13 -92H13L10 -87C22 -80 18 -68 9 -66H-9C-18 -68 -22 -80 -10 -87Z","#7A1E12")}</g>'
    mn=lambda x,y,s,r,c:G(x,y,r,s,El(0,0,15,17,c)+''.join(S(f'M{a_} {b_}L{e_} {f_}',c,7.5) for a_,b_,e_,f_ in((-9,-12,-15,-36),(-2,-14,-4,-42),(5,-13,7,-39),(11,-9,17,-30),(-13,4,-29,-6))))
    dib=P('M236 182H304L294 244H246Z',o)+S('M230 180H310',o,9)+S('M250 212l10 -9l10 9l10 -9l10 9',"#E8B478",4)+S('M270 178C268 140 262 112 238 112S208 124 206 138M270 160C276 118 300 108 322 122S338 144 338 150M270 150C264 90 280 84 292 88',o,6)+''.join(G(x,y,rr,.6,P(SIL['pot'],o)) for x,y,rr in((206,138,186),(338,148,172),(294,86,140),(240,112,215)))+hum(66,216,.98,o2)+hum(136,228,.8,o2)+S('M20 244H200','#7A1E12',4)+mn(326,58,1.0,12,o)+mn(48,62,.86,-14,o)+Ci(150,50,20,o)+''.join(S(f'M{150+28*math.cos(i*math.pi/5):.0f} {50+28*math.sin(i*math.pi/5):.0f}L{150+40*math.cos(i*math.pi/5):.0f} {50+40*math.sin(i*math.pi/5):.0f}',o,5) for i in range(10))+''
    a+=f'<g filter="url(#w)" opacity=".92">{dib}</g>'
    return cie(d+fade('#4A2210',.62,.8),a+P(FULL,'url(#b)'),'pot',-6,'Último riego<br>documentado.',252,'#FFF0DC','#F2C27A','#4A2210','Pintura rupestre de gente llevando agua a un poto marchito')
# 17
def globo_():
    d=lg('a',[(0,'#5AB8E8'),(.7,'#CFF0F2'),(1,'#FFE6C4')],(0,0,0,.8))+som('s',0,9,8,.25,'#1A4A6A');a=P(FULL,'url(#a)')+nubes(60,70,1.1,'#FFFFFF',.9)+nubes(330,130,1.3,'#FFFFFF',.85)+nubes(300,40,.7,'#FFFFFF',.7)
    a+=P('M-10 286C50 246 110 268 160 262S290 226 390 268V420H-10Z','#8FCB9A')+P('M-10 306C70 276 150 306 220 292S330 276 390 296V420H-10Z','#4FA57A')+P('M-10 326C90 306 220 326 390 312V420H-10Z','#1F6E5A')
    gl=lambda x,y,s,c,ce:G(x,y,0,s,S('M-26 6L-13 44M26 6L13 44M0 14V44','#6A3A1C',2.6)+G(0,-88,180,1.0,'') +G(0,-84,180,1.22,heart(*c),1.3)+R(-16,44,32,24,ce,6)+R(-18,42,36,7,mix(ce,'#FFFFFF',.3),3.5)+S('M-14 56H14',mix(ce,'#000000',.3),2.4))
    a+=f'<g filter="url(#s)">{gl(62,232,.42,V3,"#B8702E")}{gl(206,186,1.18,("#3FC07E","#178A58","#E9FFC9"),"#C8803A")}{gl(328,226,.5,("#FF9A8A","#E0566A","#FFE6DC"),"#B8702E")}</g>'
    return cie(d+fade('#145247',.62,.78),a+P(FULL,'url(#b)'),'pot',6,'Me voy a que<br>me dé el aire.',294,'#F2FFF2','','','Globos aerostáticos hechos con hojas de poto',sz=28)
# 18
def gigante():
    d=lg('a',[(0,'#FFC98A'),(.55,'#FF8E8A'),(1,'#B85AA0')],(0,0,0,.65))+som('s',0,-4,8,.2,'#4A1650')+lg('g',[(0,'#6CC48E'),(1,'#1A6A62')]);a=P(FULL,'url(#a)')+Ci(286,92,44,'#FFF3C8')+nubes(80,60,.9,'#FFE3D0',.7)
    a+=P('M-10 214C60 176 140 196 200 186S330 158 390 190V420H-10Z','#C2689A','opacity=".7"')
    # perfil tumbado: frente, nariz, labios, barbilla
    pf='M-10 236C10 196 44 172 84 170C104 169 116 176 124 182C130 160 146 142 160 140C172 140 174 156 176 176C182 184 186 184 190 178C196 170 206 170 210 180C214 176 222 172 230 180C236 188 240 190 248 182C262 168 288 172 298 194C318 206 350 214 390 212V420H-10Z'
    a+=''.join(f'<g filter="url(#s)">{G(x,y,r,s,heart(*c))}</g>' for x,y,r,s,c in((2,206,-66,.9,V2),(18,188,-36,1.0,V1),(44,178,-12,.96,V3),(26,214,-84,.8,V1),(70,174,14,.8,V2)))
    a+=f'<g filter="url(#s)">{P(pf,"url(#g)")}</g>'+S('M96 196Q110 208 126 200','#0C3A3A',5)+S('M100 205l-5 8M111 208v9M121 206l5 8','#0C3A3A',3.4)+S('M192 192Q202 197 212 190','#0C3A3A',4)
    a+=''.join(P(f'M{x} {y}l{-9*s} {26*s}h{18*s}Z','#1F6E62') for x,y,s in((262,176,1),(276,172,1.2),(334,198,1.1),(350,196,.9),(320,196,.8)))+''.join(R(x,y,5,5,'#FFE08A',1) for x,y in((300,226),(312,230),(330,224),(342,232)))+S('M-10 268C80 244 180 262 260 250S350 244 390 252','#5FBF9A',4,'opacity=".5"')
    q,_=mano('z z',186,128,46);q2,_=mano('z',246,96,60);a+=P(q+q2,'#7A2A6A','opacity=".85"')
    return cie(d+fade('#0F3E44',.62,.78),a+P(FULL,'url(#b)'),'pot',10,'No despertar<br>hasta el riego.',288,'#F0FFF2','','','Un gigante dormido hecho de colinas, con el pelo de hojas de poto',sz=30)
G6=[('Randoms1','Sueltas · 1',[ballena,rana,ovni,buzo,busto,pulpo]),('Randoms2','Sueltas · 2',[vinilo,rape,serpiente,flamenco,paraguas,hamaca]),('Randoms3','Sueltas · 3',[matrioskas,tarot,volcan,rupestre,globo_,gigante])]
def main():
    os.makedirs('project7',exist_ok=True)
    loc="<style>@font-face{font-family:Gabarito;src:url(file:///home/claude/nuevos/node_modules/@fontsource-variable/gabarito/files/gabarito-latin-wght-normal.woff2);font-weight:400 900}body{margin:0}</style>"
    for f,nm,fs in G6:
        s,h=bd(f,nm,[q() for q in fs]);open(f'k_{f}.html','w').write('<html><meta charset=utf-8>'+loc+'<body>'+re.search(r'</helmet>(.*?)</x-dc>',s,re.S).group(1));open(f'k_{f}.h','w').write(str(h));open(f'project7/{f}.dc.html','w').write(s);print(f,len(s))
if __name__=='__main__': main()
