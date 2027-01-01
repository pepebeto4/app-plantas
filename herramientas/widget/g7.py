_g6=open('/home/claude/cuenta/g6.py').read();_g6=_g6[:_g6.index('\nG6=[')];exec(_g6)
import colorsys
KO=['pot','peq','mon','esp','len','are']
def fsrc(n):
    i=_g6.index(f'def {n}():');j=_g6.find('\n# ',i);return _g6[i:j if j>0 else None]
def hh(k,c): return hoja(k,c,0,0,0,1)
FIJO={c.upper() for v in(V1,V2,V3) for c in v}|{'#FFFFFF','#FFF','#0C1240','#FFD23F','#E0901E','#F5C33B','#D79A1C','#EAF5DC','#E3EEDC'}
def gira(html,deg,keep=()):
    if not deg: return html
    kp=FIJO|{x.upper() for x in keep}
    def f(m):
        c=m.group(0).upper()
        if c in kp or len(c)!=7: return m.group(0)
        r,g,b=[int(c[i:i+2],16)/255 for i in(1,3,5)];h,l,s=colorsys.rgb_to_hls(r,g,b);L0=.3*r+.59*g+.11*b
        r,g,b=colorsys.hls_to_rgb((h+deg/360)%1,l,s);L1=.3*r+.59*g+.11*b;q=(L0-L1)*.75
        return '#'+''.join('%02X'%round(255*min(1,max(0,x+q))) for x in(r,g,b))
    return re.sub(r'#[0-9A-Fa-f]{6}\b',f,html)
def var(n,reps,keep=()):
    src=fsrc(n).replace(f'def {n}():','def f_(K_,N_,FR_):')
    for a,b in reps: assert a in src,(n,a);src=src.replace(a,b)
    m=re.search(r",'(pot|mon|peq|esp|are|len)',(-?\d+),'[^']*'",src);src=src[:m.start()]+',K_,N_,FR_'+src[m.end():]
    ns=globals().copy();exec(src,ns);return lambda k,nn,fr,deg=0:gira(ns['f_'](k,nn,fr),deg,keep)
EB=dict(pot=.62,peq=1.15,mon=.62,esp=.62,len=.72,are=.62);EO=dict(pot=.8,peq=1.05,mon=.72,esp=.72,len=.84,are=.76)
EM=dict(pot=.3,peq=.5,mon=.3,esp=.34,len=.38,are=.36);ET=dict(pot=.46,peq=.8,mon=.5,esp=.62,len=.62,are=.62)
def pelo(k,capa):
    H=lambda L:''.join(hoja(k,(V1,V2,V3)[c],x,y,r,s*ZH[k]) for x,y,r,s,c in L)
    if k=='len': 
        L=[(118+0,196,-128,.62,1),(112,168,-108,.74,1),(118,142,-82,.84,1),(134,122,-58,.92,1),(156,110,-34,.98,1),(182,104,-12,1,1),(208,106,8,.92,1)] if capa==0 else [(114,182,-118,.6,0),(115,155,-95,.7,0),(125,132,-70,.8,0),(145,116,-46,.88,0),(169,107,-23,.92,2),(195,105,-2,.86,0),(220,114,14,.66,2)]
        return H(L)
    if k in('pot','peq'):
        q=random.Random(5);n=(15,15) if k=='pot' else (24,24);o=[]
        for i in range(n[capa]):
            t=i/(n[capa]-1);a=math.radians(-222+t*200);R_=(58 if capa==0 else 38);x=172+R_*1.02*math.cos(a);y=140+R_*.86*math.sin(a);o.append((round(x),round(y),round(math.degrees(a)+90+q.uniform(-26,26)),(.72 if k=='pot' else .52)*(1 if capa==0 else .86),(1,0)[capa] if i%3 else 2*capa))
        return H(o)+(H([(150,132,-40,.5,0),(178,120,-8,.55,2),(206,122,24,.5,0),(130,158,-80,.5,2)]) if capa and k=='pot' else H([(150,130,-40,.5,0),(174,118,-8,.5,2),(200,120,18,.5,0),(134,154,-70,.5,2),(222,130,40,.42,0),(128,180,-100,.45,0)]) if capa else '')
    if k=='mon': return H([(118,178,-112,1,1),(116,150,-84,1.1,1),(136,124,-52,1.1,1),(168,110,-18,1.05,1),(204,108,18,.95,1)] if capa==0 else [(122,190,-140,.8,0),(118,166,-100,.9,0),(130,138,-66,.95,2),(156,120,-32,.95,0),(190,112,2,.9,2),(224,122,40,.7,0)])
    if k=='esp': return H([(120,190,-150,1,1),(116,170,-122,1.1,1),(116,148,-94,1.15,1),(128,130,-68,1.15,1),(146,116,-42,1.15,1),(170,108,-18,1.1,1),(196,106,6,1,1)] if capa==0 else [(124,200,-164,.85,0),(118,180,-136,.95,0),(120,158,-108,1,2),(126,138,-82,1,0),(142,122,-54,1,2),(164,112,-28,1,0),(190,108,-4,.95,2),(216,114,24,.75,0)])+(G(150,196,-22,.72,flor("#FFFFFF","#EAF5DC","#FFD23F","#E0901E")) if capa else '')
def busto2(k,n,fr,deg=0):
    if k=='are': return gira(var('busto',[])(k,n,fr),deg,('#2FB07A','#4CC98E','#0E6B4C','#17885C'))
    src=fsrc('busto').replace('def busto():','def f_(K_,N_,FR_):');i=src.index("{pe([(\"#0E6B4C\"");j=src.index("])}",i)+3;src=src[:i]+'{pelo(K_,0)}'+src[j:]
    i=src.index("{pe([(\"#2FB07A\"");j=src.index("])}",i)+3;src=src[:i]+'{pelo(K_,1)}'+src[j:];src=src.replace("'are',5,'Pelazo.',321","K_,N_,FR_,321")
    ns=globals().copy();exec(src,ns);return gira(ns['f_'](k,n,fr),deg)
SX=dict(pot=1.3,peq=1.3,mon=1.3,esp=1.9,len=2.1,are=1.5)
def globo2(k,n,fr,deg=0):
    src=fsrc('globo_').replace('def globo_():','def f_(K_,N_,FR_):');a='G(0,-84,180,1.22,heart(*c),1.3)';assert a in src
    src=src.replace(a,'(G(0,36,0,1.22,HD(K_,c),SX[K_]) if K_=="len" else G(0,-84,180,1.22,HD(K_,c),SX[K_]))').replace("'pot',6,'Me voy a que<br>me dé el aire.'","K_,N_,FR_");ns=globals().copy();exec(src,ns);return gira(ns['f_'](k,n,fr),deg,('#3FC07E','#178A58','#E9FFC9','#C8803A','#B8702E','#6A3A1C'))
HD=lambda k,c:dict(esp=spath,mon=monst,pot=heart,peq=heart,len=snake,are=frond)[k](*(c if k!='len' else (c[0],c[1],mix(c[2],c[0],.0))))
SR=lambda k,o:P(SIL[k],o) if k in SIL else frond(o,o,o)
ESC=[
 ('Ballena','La ballena',var('ballena',[('G(150,120,-4,.8,fig("pot",V1))','G(150,120,-4,EO[K_],fig(K_,V1))')]),[('pot',5,'Respiro hondo.<br>Y floto.',0),('peq',7,'Pasajero pequeño.<br>Calado enorme.',-80),('mon',4,'Floto porque<br>tengo agujeros.',-45),('esp',3,'Sube, que<br>hay sitio.',50),('len',9,'Vuelo directo.<br>Sin escalas.',85),('are',6,'Isla móvil.<br>No molestar.',-20)]),
 ('Ovni','El ovni',var('ovni',[('potted("mon"','potted(K_'),('monst(*V2)','hh(K_,V2)')],('#C8FF8A','#FF8A5C','#FFB08A','#9A3A1E','#FFE3A8','#FFD65A','#FF7AA8','#8FE07A','#12203A')),[('pot',1,'Me llevan.<br>Tenían agua.',40),('peq',2,'Cabe en la nave.<br>Y bebe poco.',-50),('mon',2,'Si no riegas tú,<br>vienen ellos.',0),('esp',1,'Vienen en paz.<br>Y con regadera.',80),('len',2,'Me devolverán.<br>Siempre lo hacen.',-90),('are',1,'Mi casa…<br>está más húmeda.',-25)]),
 ('Buzo','El buzo',var('buzo',[('1.15,fig("peq",V1)','EB[K_],fig(K_,V1)')],('#FF8A5C','#FFD65A','#FFE6D0','#E8902E','#FF7AA8','#FFE0EC','#101A30','#FFD98A','#E09A3A','#9A5418','#7A3E12','#C8782E','#8A4A14','#F2BE62','#B8701E','#7A4426','#E8FFFA','#8ADCD4')),[('pot',4,'Bajo a por ella<br>si hace falta.',35),('peq',6,'Trabajo bien<br>bajo presión.',0),('mon',5,'A veinte mil<br>leguas del grifo.',70),('esp',3,'Tanta agua<br>y yo en seco.',100),('len',10,'Aguanto<br>la respiración.',-45),('are',4,'Tocar fondo<br>tiene su punto.',-20)]),
 ('Busto','El busto',busto2,[('are',5,'Pelazo.',0),('pot',4,'Rizo natural.',-140),('peq',6,'Recién peinado.',30),('mon',3,'Volumen. Demasiado.',-95),('esp',5,'Flor en la oreja.',165),('len',8,'Mi etapa punk.',-45)]),
 ('Pulpo','El pulpo',var('pulpo',[('heart(*c)','hh(K_,c)')]),[('pot',1,'Ocho brazos y aquí<br>no riega nadie.',0),('peq',2,'Pido con todas<br>las manos.',110),('mon',1,'Me faltan manos.<br>Y agua.',35),('esp',2,'Mucho tentáculo.<br>Poca regadera.',-60),('len',1,'Mano arriba quien<br>tenga sed.',-30),('are',2,'Abanico propio.<br>Agua, ninguna.',-100)]),
 ('Matrioskas','Las matrioskas',var('matrioskas',[("G(0,-138,0,.5,fig('peq',V1))","G(0,-138,0,EM[K_],fig(K_,V1))"),('heart(c3,mix(c3,\'#000000\',.25),\'#FFFFFF\')','hh(K_,(c3,mix(c3,"#000000",.25),"#FFFFFF"))')],('#FFE3C8','#5A2A14','#2A1010','#FF9A8A','#A82A2A')),[('pot',1,'Cuatro cabezas.<br>Una sed.',150),('peq',2,'Dentro hay otro.<br>También con sed.',0),('mon',2,'La familia crece.<br>El agua, no.',190),('esp',1,'La pequeña<br>es la que manda.',-40),('len',2,'De tal suegra,<br>tal suegra.',-90),('are',1,'Todas de punta.<br>De la sed.',45)]),
 ('Tarot','El tarot',var('tarot',[("G(0,68,0,.62,wilt('are',","G(0,68,0,ET[K_],wilt(K_,")],('#8FD07A','#4F9A4E','#E6F5B0','#C8783A','#8A4A1C','#FFE9A8','#D9A03A','#6A3A0C','#FFF6DC','#FFD98A')),[('pot',2,'Veo un viaje.<br>A por agua.',60),('peq',1,'Las cartas dicen<br>que bebo mañana.',-50),('mon',2,'Tu futuro:<br>una regadera.',80),('esp',1,'Ha salido La Sed.<br>Otra vez.',-95),('len',2,'No creo en esto.<br>Pero riega.',-25),('are',1,'Veo agua en tu futuro.<br>Mañana.',0)]),
 ('Volcan','El volcán',var('volcan',[('monst(*c)','hh(K_,c)'),('monst(*V1)','hh(K_,V1)')],('#8FE07A','#E8FFC0')),[('pot',-2,'Hasta aquí<br>hemos llegado.',-60),('peq',-4,'Pequeño, pero<br>en erupción.',-110),('mon',-3,'Estoy que<br>echo humo.',0),('esp',-1,'De la paz<br>al magma.',-150),('len',-7,'Mucho he<br>aguantado ya.',40),('are',-2,'Aviso: esto<br>no es ceniza.',-30)]),
 ('Rupestre','La pintura rupestre',var('rupestre',[("P(SIL['pot'],o)",'SR(K_,o)')]),[('pot',-6,'Último riego<br>documentado.',0),('peq',-4,'Regar: costumbre<br>de otra era.',-14),('mon',-3,'Ellos sí<br>se acordaban.',14),('esp',-8,'Hace mucho,<br>alguien regó.',24),('len',-12,'Llevo aquí<br>desde el mamut.',-28),('are',-5,'Cuenta la leyenda<br>que hubo agua.',42)]),
 ('Globos','Los globos',globo2,[('pot',6,'Me voy a que<br>me dé el aire.',0),('mon',4,'Con agujeros.<br>Y vuela.',150),('esp',5,'Ligero de<br>equipaje.',-40),('len',11,'Cohete casero.<br>Sin prisa.',60),('peq',7,'Vuelo corto.<br>Vistas largas.',-168),('are',4,'A merced<br>del viento.',30)]),
 ('Gigante','El gigante',var('gigante',[('heart(*c)','hh(K_,c)')],()),[('pot',10,'No despertar<br>hasta el riego.',0),('peq',7,'Cinco minutitos.<br>O siete días.',-20),('mon',5,'Ronco.<br>Avisados estáis.',-45),('esp',4,'Hoy no me<br>levanta nadie.',120),('len',13,'Hibernación<br>en curso.',-130),('are',8,'Dormir también<br>es cuidarse.',160)]),
]
# ---------- nuevas
def medusa():
    d=rg('a',[(0,'#7A4ACB'),(1,'#1E1150')],'cx=".5" cy=".42" r=".8"')+lg('p',[(0,'#BFE8C0'),(1,'#6FB79A')],(0,0,1,1))+som('s',0,6,6,.4,'#0A0428');a=P(FULL,'url(#a)')+Ci(190,150,136,'#9A6AE8','opacity=".35"')
    def cu(p,r,s=1):
        q=f'M{p[0]} {p[1]}C{p[2]} {p[3]} {p[4]} {p[5]} {p[6]} {p[7]}';x,y=p[6],p[7]
        return S(q,'#FFDC5A',25*s)+S(q,'#35B07E',17*s)+f'<path d="{q}" fill="none" stroke="#0C5A44" stroke-width="{17*s}" stroke-dasharray="4 10"/>'+G(x,y,r,s,S('M0 -30V-42M0 -42L-6 -50M0 -42L6 -50','#FF5A6E',3.4)+P('M-13 6C-19 -14 -11 -32 0 -34C11 -32 19 -14 13 6Z','#FFDC5A')+P('M-9 5C-14 -13 -8 -27 0 -29C8 -27 14 -13 9 5Z','#2A9E70')+Ci(-6,-13,3.6,'#FFF')+Ci(6,-13,3.6,'#FFF')+Ci(-6,-14,1.8,'#111')+Ci(6,-14,1.8,'#111'))
    L=[((150,130,60,140,30,190,66,214),190),((230,130,320,140,350,190,314,214),170),((140,110,70,90,20,130,30,84),10),((240,110,310,90,360,130,350,84),-10),((160,90,100,70,70,60,86,44),20),((220,90,280,70,310,60,294,44),-20),((178,84,140,60,160,44,146,46),-14),((202,84,240,60,214,44,234,46),14)]
    a+=f'<g filter="url(#s)">{"".join(cu(p,r,.95) for p,r in L)}</g><g filter="url(#s)">{P("M170 230H210V300H170Z","#5FA68C")}{P("M126 134C126 84 254 84 254 134C258 190 226 246 190 246S122 190 126 134Z","url(#p)")}</g>'+P('M190 92C240 92 256 130 254 140C258 190 226 246 190 246Z','#4E9A82','opacity=".28"')
    a+=f'<g filter="url(#s)">{cu((190,96,176,80,204,72,190,62),0,.9)}</g>'+P('M140 152Q162 136 180 156Q160 168 140 152ZM240 152Q218 136 200 156Q220 168 240 152Z','#FFF8DC')+Ci(161,153,8.5,'#E0304E')+Ci(219,153,8.5,'#E0304E')+Ci(161,153,3.6,'#1A0818')+Ci(219,153,3.6,'#1A0818')+S('M136 136L178 146M244 136L202 146','#1F5A4C',7)+S('M190 160L184 188Q190 194 197 189','#3E8A72',4)+P('M166 212Q180 203 190 208Q200 203 214 212Q190 226 166 212Z','#C2305E')
    return cie(d+fade('#1E1150',.6,.72),a+P(FULL,'url(#b)'),'len',1,'Mírame a los ojos.<br>Y riega.',256,'#F6FFE8','#FFDC5A','#2A1560','Medusa con lenguas de suegra en vez de serpientes')
def pavo():
    d=lg('a',[(0,'#FFD9A8'),(1,'#F08A5C')],(0,0,.3,1))+som('s',0,4,4,.22,'#4A1A08')+lg('c',[(0,'#3E7BFF'),(1,'#1A2F9E')]);a=P(FULL,'url(#a)');o=''
    for i,(R_,n,c) in enumerate(((1.86,13,V2),(1.42,11,V1),(1.0,9,V3))):
        for j in range(n):
            r=-98+196*j/(n-1);o+=G(190,232,r,R_,frond(*c),R_*.86)
        for j in range(n):
            r=-98+196*j/(n-1);x=190+R_*92*math.sin(math.radians(r));y=232-R_*92*math.cos(math.radians(r));o+=G(round(x),round(y),r,1.0-.14*i,El(0,0,13,17,'#FFD23F')+El(0,2,9,12,'#1FB5C8')+El(0,4,5,7,'#1A2F9E'))
    a+=f'<g filter="url(#s)">{o}</g><g filter="url(#s)">{P("M150 300C146 236 172 226 176 190C176 160 172 146 190 144S206 160 204 190C208 226 234 236 230 300Z","url(#c)")}{Ci(190,150,22,"url(#c)")}</g>'+''.join(S(f'M190 130L{190+q} {104}','#1A2F9E',2.6)+Ci(190+q,102,4.6,'#FFD23F') for q in(-14,0,14))+El(181,147,7,8,'#FFF')+El(199,147,7,8,'#FFF')+Ci(182,148,3.6,'#101030')+Ci(198,148,3.6,'#101030')+P('M184 157H196L190 170Z','#FFB02E')+S('M173 137L186 141M207 137L194 141','#101A5E',3)
    return cie(d+fade('#8E3014',.6,.71),a+P(FULL,'url(#b)'),'are',5,'No es por<br>presumir. Es.',288,'#FFF3E0','','','Un pavo real con la cola de hojas de areca')
def dino():
    d=lg('a',[(0,'#C9F2F0'),(1,'#FFE9B8')],(0,0,0,.75))+som('s',0,6,6,.24,'#3A1A4A')+lg('d',[(0,'#FF9A6A'),(1,'#E0506A')]);a=P(FULL,'url(#a)')+Ci(76,74,34,'#FFC94A')+P('M250 262L306 128L326 146L346 130L400 262Z','#C9A0D8','opacity=".7"')+P('M306 128L326 146L346 130L338 112H316Z','#FF7A5A','opacity=".8"')+nubes(320,84,.8,'#FFFFFF',.8)+P('M-10 256C90 236 260 238 390 258V420H-10Z','#2E8F6E')
    cu='M10 214C40 224 66 210 86 184C112 146 176 124 226 146C256 158 274 178 300 176C330 172 356 182 358 200C358 214 340 218 318 216C296 220 282 226 268 228L270 276H238L232 240C204 250 168 250 146 242L142 276H110L106 226C78 238 40 236 10 214Z'
    pl=[(82,190,-52,.62,V2),(106,166,-38,.82,V1),(134,148,-22,1.02,V3),(166,138,-8,1.14,V1),(200,139,8,1.06,V3),(230,150,24,.86,V1),(256,166,34,.62,V2)]
    a+=f'<g filter="url(#s)">{"".join(G(x,y+10,r,s,heart(*c)) for x,y,r,s,c in pl)}</g><g filter="url(#s)">{P(cu,"url(#d)")}</g>'+S('M22 214L6 196M34 220L22 200','#FFE9B8',6)+''.join(Ci(x,y,r,'#C23A5E','opacity=".5"') for x,y,r in((130,190,9),(160,176,7),(178,204,11),(214,182,8),(226,208,6),(108,204,6)))+Ci(328,190,7,'#FFF')+Ci(330,190,3.8,'#2A0A20')+S('M320 208Q336 210 350 203','#8E1F48',3.6)+S('M318 180L334 180','#8E1F48',4)+S('M112 274h26M240 274h26','#8E1F48',5)
    return cie(d+fade('#14523E',.64,.78),a+P(FULL,'url(#b)'),'pot',7,'Extinción<br>aplazada.',290,'#F4FFE8','','','Un estegosaurio con placas de hojas de poto')
def elefante():
    d=lg('a',[(0,'#FFB7C9'),(1,'#F2708E')],(0,0,.3,1))+som('s',0,6,6,.26,'#4A0F30')+lg('e',[(0,'#A9A6D8'),(1,'#6B66AE')]);a=P(FULL,'url(#a)')+Ci(190,140,122,'#FFD9E2','opacity=".7"')
    a+=f'<g filter="url(#s)">{G(150,150,-74,1.62,monst(*V1),1.75)}{G(230,150,74,1.62,monst(*V1),1.75)}</g><g filter="url(#s)">{P("M112 140C108 70 150 46 190 46S272 70 268 140C266 180 244 200 226 206C222 236 226 262 246 262C258 262 258 248 252 240C266 236 280 246 278 264C274 292 236 296 214 282C190 266 178 236 168 208C136 200 114 180 112 140Z","url(#e)")}</g>'
    a+=P('M150 200C144 220 132 230 122 232C128 216 134 204 138 192Z','#FFF6E4')+P('M234 200C240 212 250 220 258 222C254 208 248 198 244 190Z','#FFF6E4')+S('M184 214q14 -3 28 -6M190 232q14 -2 28 -5M200 250q12 0 24 -5','#544E98',3.4)+Ci(152,132,13,'#FFF')+Ci(228,132,13,'#FFF')+Ci(154,134,6.6,'#1A1238')+Ci(226,134,6.6,'#1A1238')+S('M134 116L168 122M246 116L212 122','#4A4490',6)+P('M176 46C178 30 186 28 190 16C194 28 202 30 204 46Z','#6B66AE')
    a=P(FULL,'url(#a)')+G(15,-2,0,.92,a.replace(P(FULL,'url(#a)'),'',1));return cie(d+fade('#8E1F4C',.6,.7),a+P(FULL,'url(#b)'),'mon',-2,'Yo no olvido.<br>Tú, sí.',258,'#FFF0F2','#FFD9A0','#6A1038','Un elefante con orejas de monstera')
def monja():
    d=lg('a',[(0,'#2A2F8E'),(1,'#141648')])+som('s',0,7,7,.4,'#04041E')+lg('h',[(0,'#FFFFFF'),(1,'#D9E6D6')],(0,0,1,0));a=P(FULL,'url(#a)')+'<clipPath id="v"><path d="M70 330V130C70 60 130 16 190 4C250 16 310 60 310 130V330Z"/></clipPath>'
    co=['#FF7A5A','#FFC94A','#3FB8C8','#8A5AE0','#F0608E','#5AC88A'];vi=''.join(P(f'M190 150L{190+300*math.cos(math.radians(i*20)):.0f} {150+300*math.sin(math.radians(i*20)):.0f}L{190+300*math.cos(math.radians(i*20+20)):.0f} {150+300*math.sin(math.radians(i*20+20)):.0f}Z',co[i%6],'stroke="#0E1038" stroke-width="5"') for i in range(18))
    a+=f'<g clip-path="url(#v)">{vi}<circle cx="190" cy="150" r="124" fill="none" stroke="#0E1038" stroke-width="6"/>{P(FULL,"#141648","opacity=\'.18\'")}</g>'+S('M70 330V130C70 60 130 16 190 4C250 16 310 60 310 130V330','#5A5FC8',7)
    a+=f'<g filter="url(#s)">{hojas("esp",(V2,V1),[(150,316,-74,1.3),(230,316,74,1.3),(160,316,-46,1.3),(220,316,46,1.3)])}</g><g filter="url(#s)">{G(190,300,0,1,P("M0 -292C34 -250 106 -214 112 -128C114 -60 96 -10 70 20H-70C-96 -10 -114 -60 -112 -128C-106 -214 -34 -250 0 -292Z","#17162E"))}{P("M190 26C214 62 274 92 276 170C276 240 236 284 190 292C144 284 104 240 104 170C106 92 166 62 190 26Z","url(#h)")}</g>'+P('M190 80C222 84 240 112 240 152C240 196 218 226 190 226S140 196 140 152C140 112 158 84 190 80Z','#C5D6C4')+P('M190 92C216 94 230 118 230 152C230 190 214 214 190 214S150 190 150 152C150 118 164 94 190 92Z','#FFD23F')+''
    a+=S('M162 150Q171 158 180 150M200 150Q209 158 218 150','#7A3E08',4.6)+Ci(163,168,7,'#FF9A5A','opacity=".8"')+Ci(217,168,7,'#FF9A5A','opacity=".8"')+S('M182 180Q190 185 198 180','#7A3E08',4)+S('M150 246Q190 290 230 246','#7A8E7C',3)+drop(190,274,.72,'#3FA8F0')
    return cie(d+fade('#141648',.66,.8),a+P(FULL,'url(#b)'),'esp',3,'Voto de<br>sequía.',290,'#F4F6FF','','','Una flor de espatifilo vestida de monja delante de una vidriera')
def fuegos():
    d=lg('a',[(0,'#0B0F3A'),(1,'#3A2A7E')])+blur('f',16);a=P(FULL,'url(#a)')+est(24,5,'#FFFFFF',150)
    fu=lambda x,y,s,c,c2,n,q=0:Ci(x,y,60*s,c,'opacity=".28" filter="url(#f)"')+''.join(G(x,y,q+i*360/n,s,frond(c,c2,'#FFF6DC')) for i in range(n))+Ci(x,y,7*s,'#FFFFFF')
    a+=S('M196 280Q188 200 190 122M78 280Q92 200 88 172M306 280Q292 180 298 90','#FFE6A8',3,'stroke-dasharray="2 10"')+fu(190,116,1.04,'#5AE08E','#2FB06E',9)+fu(76,84,.66,'#FF8AB0','#F0507E',8,14)+fu(314,72,.62,'#FFD65A','#F09A2E',8,8)+fu(306,196,.5,'#7AD0FF','#3E8EF0',7,20)+fu(66,206,.46,'#C89AFF','#8A5AF0',7,4)
    q=random.Random(3);x=-6
    while x<384:
        w=q.randint(24,44);h=q.randint(26,70);a+=R(x,300-h,w,140,q.choice(['#171448','#1E1A58','#120F3C']))+''.join(R(x+6+i*10,308-h+j*13,4,6,'#FFD98A',1) for i in range((w-8)//10) for j in range(max(1,h//16)) if q.random()<.6);x+=w
    return cie(d+fade('#120F3C',.7,.8),a+P(FULL,'url(#b)'),'are',4,'Mucho ruido<br>y poca agua.',290,'#FFF6E0','','','Fuegos artificiales hechos con hojas de areca sobre la ciudad')
def kong():
    d=lg('a',[(0,'#5A2A7E'),(.6,'#F0708A'),(1,'#FFC27A')],(0,0,0,.8))+som('s',0,6,6,.34,'#2A0A38');a=P(FULL,'url(#a)')+Ci(280,90,46,'#FFE6A8');q=random.Random(8)
    for x,w,h in((-6,54,90),(44,42,130),(270,50,110),(316,40,160),(352,40,96)): a+=R(x,310-h,w,130,'#7A3A7E')
    a+=f'<g filter="url(#s)">{R(140,150,100,200,"#3A2468")}{R(154,122,72,34,"#4A2E7E")}{R(166,100,48,26,"#5A3A92")}</g>'+''.join(R(150+i*21,166+j*22,11,13,'#FFD98A' if q.random()<.6 else '#241650',1.5) for i in range(4) for j in range(6))
    vi='M250 330C262 300 120 300 122 272S262 252 256 226S122 210 130 180S200 176 204 128'
    a+=f'<g filter="url(#s)">{S(vi,"#1C7F50",13)}{S(vi,"#4DB04E",5)}{"".join(G(x,y,r,s,heart(*c)) for x,y,r,s,c in((122,276,-80,.6,V1),(256,232,84,.62,V3),(126,186,-70,.62,V1),(250,302,110,.5,V1),(130,304,-112,.5,V3)))}</g>'
    a+=f'<g filter="url(#s)">{S("M190 112C150 122 122 104 112 84M214 112C246 118 268 118 282 132","#1C7F50",12)}{G(114,90,-34,.5,heart(*V3))}{G(280,128,118,.5,heart(*V3))}{G(200,134,4,1.24,heart(*V1),1.36)}</g>'+Ci(182,84,13,'#FFF')+Ci(222,85,13,'#FFF')+Ci(184,87,6.4,'#1A0A28')+Ci(220,88,6.4,'#1A0A28')+S('M166 68L194 76M238 70L210 77','#0B4A30',6)+P('M182 108H220C218 126 186 126 182 108Z','#5A1030')+P('M187 108l4 7l4 -7ZM207 108l4 7l4 -7Z','#FFF')
    av=lambda x,y,s,r,c:G(x,y,r,s,R(-24,-6,48,12,c,6)+R(-10,-22,20,5,mix(c,'#000000',.25),2)+R(-12,6,24,5,mix(c,'#000000',.25),2)+S('M-6 -18V6M6 -18V6','#3A1A48',2)+P('M22 -4L34 -15V6L22 4Z',c)+S('M-27 -13V13','#FFF3DC',3.4)+Ci(-2,-7,5,'#FFE0B8'))
    a+=f'<g filter="url(#s)">{av(56,126,.9,12,"#E0442E")}{av(334,48,.8,-10,"#2F7FD0")}{av(62,40,.6,-6,"#F2A52A")}</g>'
    return cie(d+fade('#2A1450',.58,.7),a+P(FULL,'url(#b)'),'pot',1,'Bajo cuando<br>subas agua.',256,'#FFF3E0','#FFD98A','#3A1A5E','Un poto gigante trepa un rascacielos rodeado de avionetas')
def tiburon():
    d=lg('a',[(0,'#FF9A7A'),(1,'#FFE0A0')],(0,0,0,.42))+lg('m',[(0,'#2FB0C8'),(1,'#0B3E7A')])+som('s',0,5,5,.25,'#062A4E');a=P(FULL,'url(#a)')+Ci(96,120,46,'#FFF3C8')+P('M0 126H380V410H0Z','url(#m)')+''.join(R(x,y,w,5,'#BDF0F0',2.5,'opacity=".6"') for x,y,w in((66,138,60),(80,152,34),(250,142,50),(20,176,40),(330,176,44),(180,196,34),(24,250,50),(312,262,40)))
    al=lambda x,y,s,r,i:f'<clipPath id="t{i}"><rect x="{x-70}" y="{y-170}" width="140" height="170"/></clipPath><g clip-path="url(#t{i})"><g filter="url(#s)">{G(x,y+16,r,s,snake("#35B07E","#0C5A44","#FFDC5A"),s*1.5)}</g></g>'+S(f'M{x-30*s:.0f} {y}q{8*s:.0f} -7 {15*s:.0f} 0t{15*s:.0f} 0t{15*s:.0f} 0t{15*s:.0f} 0','#E8FFFF',5)
    a+=al(298,166,.62,24,1)+al(58,206,.8,22,2)+al(346,232,1.0,-22,3)+al(116,250,1.05,20,4)
    m0=a;a=''
    a+=El(214,262,58,9,'#0B3E7A','opacity=".45"')+f'<g filter="url(#s)">{P("M164 226C160 256 184 262 212 262S262 254 264 222C250 232 240 232 232 224C236 214 238 202 230 192C218 178 192 182 188 202C186 212 190 218 192 224C182 232 172 232 164 226Z","#FFD23F")}</g>'+P('M190 200L168 206L190 213Z','#FF7A2E')+Ci(204,198,8,'#FFF')+Ci(202,199,4.4,'#1A1030')+S('M196 186L212 184','#8A5A08',3.4)+S('M212 236Q230 246 244 236','#E0A01E',5)+S('M156 262q12 -7 24 0t24 0t24 0t24 0t24 0','#E8FFFF',5)
    a=m0+G(8,-22,0,1,a);return cie(d+fade('#0B3466',.6,.72),a+P(FULL,'url(#b)'),'len',2,'Huelo el agua<br>a kilómetros.',282 if 0 else 260,'#F2FDFF','#FFDC5A','#0B3466','Aletas de tiburón hechas de lengua de suegra rodean a un patito de goma')
def leon(k='esp'):
    d=rg('a',[(0,'#FFD98A'),(1,'#F0803A')],'cx=".5" cy=".38" r=".75"')+som('s',0,5,5,.26,'#5A1A04')+lg('l',[(0,'#FFD06A'),(1,'#F0A03A')]);a=P(FULL,'url(#a)');q=random.Random(2);o=''
    for R_,n,s,c in((92,18,1.0,V2),(76,16,.95,V1),(62,14,.85,V3)): o+=''.join(hoja(k,c,round(190+R_*.62*math.sin(math.radians(i*360/n+R_)),1),round(144-R_*.62*math.cos(math.radians(i*360/n+R_)),1),i*360/n+R_+q.uniform(-7,7),s*ZH[k]*.95) for i in range(n))
    a+=f'<g filter="url(#s)">{o}</g><g filter="url(#s)">{Ci(138,98,18,"#F0A03A")}{Ci(242,98,18,"#F0A03A")}{Ci(138,98,9,"#C2602E")}{Ci(242,98,9,"#C2602E")}{P("M126 142C124 98 156 84 190 84S256 98 254 142C254 184 226 212 190 212S126 184 126 142Z","url(#l)")}</g>'+El(174,178,22,18,'#FFF0CC')+El(206,178,22,18,'#FFF0CC')+P('M174 154H206C206 166 196 172 190 174C184 172 174 166 174 154Z','#7A2E12')+S('M190 174V184M190 184Q178 194 168 186M190 184Q202 194 212 186','#7A2E12',4)+El(160,134,8,10,'#3A1408')+El(220,134,8,10,'#3A1408')+Ci(163,130,3,'#FFF')+Ci(223,130,3,'#FFF')+S('M146 116L170 120M234 116L210 120','#A85A1E',6)+''.join(Ci(x,y,2.2,'#C28A4A') for x,y in((162,176),(168,184),(212,184),(218,176)))
    a+=f'<g filter="url(#s)">{P("M160 62L156 28L174 44L190 20L206 44L224 28L220 62Z","#FFE04A")}</g>'+drop(190,54,.5,'#3FA8F0')
    return cie(d+fade('#8E3410',.64,.78),a+P(FULL,'url(#b)'),k,4,'Rey de la sala.<br>Sin fuente.',290,'#FFF6E0','','','Un león con melena de hojas y una corona')
def cuco(k='peq'):
    d=lg('a',[(0,'#2E7F86'),(1,'#0E3E4E')])+som('s',0,8,7,.36,'#021A22')+lg('m',[(0,'#B8703A'),(1,'#7A3E1A')]);a=P(FULL,'url(#a)')+''.join(P(f'M{x} {y}l9 14l-9 14l-9 -14Z','#FFFFFF','opacity=".06"') for x in range(20,380,46) for y in range(6,300,46))
    a+=S('M150 226V290M230 226V270','#E8C27A',3)+G(150,300,0,.7,P('M-9 -20H9L13 14C8 22 -8 22 -13 14Z','#D9A03A'))+G(230,280,0,.7,P('M-9 -20H9L13 14C8 22 -8 22 -13 14Z','#D9A03A'))
    a+=f'<g filter="url(#s)">{"".join(hoja("pot",(V2,V1)[i%2],x,y,r,s) for i,(x,y,r,s) in enumerate(((96,104,-58,.56),(284,104,58,.56),(120,82,-44,.6),(260,82,44,.6),(150,60,-32,.6),(230,60,32,.6))))}{P("M190 18L306 112H280V230H100V112H74Z","url(#m)")}{P("M190 34L286 112H94Z","#5A2A10")}{R(92,226,196,14,"#5A2A10",4)}</g>'
    a+=f'<g filter="url(#s)">{Ci(190,180,44,"#FFF3DC")}</g>'+Ci(190,180,44,'none','stroke="#D9A03A" stroke-width="6"')+''.join(S(f'M{190+32*math.sin(i*math.pi/6):.1f} {180-32*math.cos(i*math.pi/6):.1f}L{190+36*math.sin(i*math.pi/6):.1f} {180-36*math.cos(i*math.pi/6):.1f}','#5A2A10',4) for i in range(12))+S('M190 180L190 154M190 180L176 166','#5A2A10',5)+Ci(190,180,5,'#E0442E')
    a+=P('M160 112V88C160 64 220 64 220 88V112Z','#2A1006')+P('M160 112V84L140 78V118Z','#C8803A')+P('M220 112V84L240 78V118Z','#C8803A')+S('M190 104L206 110L194 118L212 124L202 132L218 138','#D9D4E8',4)+f'<g filter="url(#s)">{G(234,134,12,dict(peq=.95,len=.7).get(k,.6),potted(k,0,0,.72,V3,("#FF6A4A","#FF9A7A","#9A2A1E"),62,42))}</g>'
    return cie(d+fade('#0E3E4E',.62,.76),a+P(FULL,'url(#b)'),k,1,'Cucú.<br>Es la hora. Casi.',256,'#F2FFF8','#FFD98A','#0E3E4E','Un reloj de cuco del que sale una planta en un muelle')
def momia(k='mon'):
    d=lg('a',[(0,'#1E1A5A'),(.7,'#8A4A8E'),(1,'#F0A06A')],(0,0,0,.75))+som('s',0,6,6,.34,'#1A0A28');a=P(FULL,'url(#a)')+est(28,11,'#FFF6DC',150)+Ci(316,62,24,'#FFF0C0')+Ci(306,56,21,'#2C205E')+P('M-20 260L70 130L160 260Z','#C2784A')+P('M70 130L160 260H92Z','#8E4E3A')+P('M230 262L320 158L410 262Z','#B06A48')+P('M320 158L410 262H340Z','#7E4438')+P('M-10 252C90 236 280 240 390 256V420H-10Z','#D9965A')
    a+=f'<g filter="url(#s)">{G(190,170,0,dict(mon=1.0,pot=.9,are=1.05,peq=1.3).get(k,1),wilt(k,("#B9A85A","#8A7A3A","#E6DCA0")))}</g>'
    ma='M128 160H252L246 188L234 282H146L134 188Z';a+=f'<clipPath id="m"><path d="{ma}"/></clipPath><g filter="url(#s)">{P(ma,"#F2E6CC")}</g><g clip-path="url(#m)">{"".join(S(f"M110 {y}L270 {y+q}","#C9B48E",3.4) for y,q in((172,12),(190,-10),(206,14),(226,-12),(238,14),(262,-14),(272,8)))}{P("M100 196H280L276 224H104Z","#3A2434")}</g>'+Ci(168,210,11,'#FFF')+Ci(212,210,11,'#FFF')+Ci(170,211,5.4,'#1A0A18')+Ci(210,211,5.4,'#1A0A18')+S('M250 178C276 184 270 210 290 214M136 262C112 266 116 286 98 288','#F2E6CC',9)
    return cie(d+fade('#5A2430',.6,.7),a+P(FULL,'url(#b)'),k,-7,'Me conservo<br>de milagro.',256,'#FFF3DC','#FFD98A','#5A2430','Una maceta momificada con la planta seca entre pirámides')
def coctel(k='esp'):
    d=lg('a',[(0,'#3A0F4E'),(1,'#8E1F5E')])+som('s',0,6,6,.35,'#14021E')+blur('f',10)+lg('g',[(0,'#C8F6FF',.75),(1,'#7AD0F0',.45)]);a=P(FULL,'url(#a)')+R(-40,64,460,7,'#5A1A5E')+R(-40,150,460,7,'#5A1A5E')
    bo=lambda x,y,h,w,c:R(x,y-h,w,h,c,6)+R(x+w*.32,y-h-20,w*.36,24,c,3)+R(x+w*.28,y-h-24,w*.44,8,'#FFE0A8',2)+R(x+3,y-h*.62,w-6,h*.34,'#FFF3DC',3,'opacity=".85"')+R(x+4,y-h+7,4,h-14,'#FFFFFF',2,'opacity=".35"')
    a+=''.join(bo(*v) for v in((20,150,52,24,'#2FA08A'),(52,150,40,28,'#E0803A'),(306,150,54,24,'#4A6AE0'),(338,150,42,26,'#D93A6E'),(24,64,34,22,'#C2A02E'),(320,64,36,24,'#2FA0B8')))
    a+=S('M96 92C96 20 284 20 284 92','#FF7AC0',14,'opacity=".5" filter="url(#f)"')+S('M96 92C96 20 284 20 284 92','#FFC2E4',5)
    a+=f'<g filter="url(#s)">{G(190,184,-3,dict(peq=1.1,len=.85,esp=.86).get(k,.8),fig(k,V1))}</g>'+P('M96 140H284L200 226H180Z','url(#g)')+P('M112 156H268L200 226H180Z','#3FB0F0','opacity=".55"')+S('M96 140L186 230V276M284 140L194 230V276','#E8FCFF',5)+S('M96 140H284','#FFFFFF',5)+R(150,274,80,9,'#E8FCFF',4.5)+S('M120 152L168 200','#FFFFFF',6,'opacity=".7"')
    a+=S('M238 92L206 196','#FFE0A8',4)+Ci(228,124,12,'#E0304E')+Ci(224,120,3.6,'#FFF','opacity=".8"')+f'<g filter="url(#s)">{G(270,140,18,1,Ci(0,0,25,"#FFD23F")+Ci(0,0,20,"#FFF0A0")+"".join(S(f"M0 0L{17*math.cos(i*math.pi/4):.0f} {17*math.sin(i*math.pi/4):.0f}","#FFD23F",3) for i in range(8)))}</g>'+''
    a=P(FULL,'url(#a)')+G(19,-2,0,.9,a.replace(P(FULL,'url(#a)'),'',1))+P('M0 250H380V410H0Z','#4A1030')+P('M0 250H380V256H0Z','#C2406E')
    return cie(d,a,k,1,'Lo de siempre.<br>Doble de agua.',292 if 0 else 262,'#FFF0F6','#FF9AD0','#4A1030','Una planta servida en una copa de cóctel')
NV=[('Nuevas1','Nuevas · 1',[medusa,pavo,dino,elefante,monja,fuegos]),('Nuevas2','Nuevas · 2',[kong,tiburon,leon,cuco,momia,coctel])]
def main():
    os.makedirs('project8',exist_ok=True)
    loc="<style>@font-face{font-family:Gabarito;src:url(file:///home/claude/nuevos/node_modules/@fontsource-variable/gabarito/files/gabarito-latin-wght-normal.woff2);font-weight:400 900}body{margin:0}</style>"
    for f,nm,ws in [(f,nm,[fn(k,n,fr,dg) for k,n,fr,dg in L]) for f,nm,fn,L in ESC]+[(f,nm,[q() for q in fs]) for f,nm,fs in NV]:
        s,h=bd(f,nm,ws);open(f'k_{f}.html','w').write('<html><meta charset=utf-8>'+loc+'<body>'+re.search(r'</helmet>(.*?)</x-dc>',s,re.S).group(1));open(f'k_{f}.h','w').write(str(h));open(f'project8/{f}.dc.html','w').write(s);print(f,len(s))
if __name__=='__main__': main()
