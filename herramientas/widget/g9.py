_g8=open('/home/claude/cuenta/g8.py').read();exec(_g8[:_g8.index('\nT8=[')])
def fsrc8(n,src=None):
    src=src or _g8;i=src.index(f'\ndef {n}(k=')+1;j=min(x for x in(src.find('\ndef ',i),src.find('\n# ===',i),src.find('\nCOLA',i)) if x>0);return src[i:j]
def multi(n,L,ex=(),todo=None,src=None):
    s0=fsrc8(n,src);fa=re.search(r"[lr]g\('a',\[(.*?)\]",s0).group(1);cs=re.findall(r'#[0-9A-F]{6}',fa);fx=re.search(r"return fi\(d,a,k,-?\d+,'[^']*','(#\w{6})','#\w{6}','(#\w{6})?'",s0);cs+=[fx.group(1)]+list(ex);o=[]
    s1=re.sub(rf"def {n}\(k='\w+'\):",'def f_(k,N_,FR_):',s0,count=1);s1=re.sub(r"return fi\(d,a,k,-?\d+,'[^']*'",'return fi(d,a,k,N_,FR_',s1,count=1)
    bb=re.search(r"FR_,'#\w{6}','#\w{6}','(#?\w*)','(#?\w*)'",s1)
    if not bb.group(1): s1=s1.replace("'','',","'#FFE08A','#2A1A30',",1)
    for k,n_,fr,dg in L:
        ns=globals().copy();exec(s1,ns);h=ns['f_'](k,n_,fr);o.append(gira(h,dg,todo) if todo is not None else solo(h,dg,sorted(set(cs))))
    return o
Z=lambda *v:[(k,n,fr,dg) for k,(n,fr,dg) in zip(KO,v)]
M6=[
('Atlas','Atlas','atlas',Z((1,'Cargo con todo.<br>Menos con agua.',-30),(2,'Mundo grande.<br>Hoja pequeña.',60),(2,'El peso del mundo.<br>Y sin beber.',0),(1,'Me pesa todo.<br>Hasta el lunes.',100),(2,'Firme.<br>Como siempre.',-70),(1,'Un poco de agua<br>y sigo.',150)),()),
('Sisifo','Sísifo','sisifo',Z((4,'Casi arriba.<br>Otra vez.',0),(7,'Pesa poco.<br>Cansa igual.',-40),(5,'Arriba, abajo.<br>Cardio.',150),(3,'Cuesta arriba<br>y cuesta abajo.',-95),(11,'Sin prisa.<br>Hay eternidad.',40),(6,'Hoy la subo.<br>Mañana, también.',190)),('#8E3A6E','#4A1650','#D9527E','#F0A0B0')),
('Troya','El caballo de Troya','troya',Z((4,'No mires dentro.<br>Riega y ya.',-35),(5,'Traigo un regalo.<br>Es sed.',0),(3,'Sorpresa.<br>Tengo agujeros.',60),(6,'Vengo en paz.<br>Más o menos.',-80),(9,'Regalo<br>de la suegra.',110),(4,'Relincho<br>si me riegas.',-130)),('#6A3A7E','#4A2050')),
('Ciclope','El cíclope','ciclope',Z((1,'Te tengo<br>echado el ojo.',0),(2,'Un ojo solo.<br>Te veo igual.',140),(1,'Te miro<br>y no parpadeo.',-60),(2,'Ojo avizor.<br>Grifo también.',185),(1,'Ojo por ojo.<br>Agua por agua.',-95),(2,'Flequillo nuevo.<br>No veo.',60)),('#FFE9A0',)),
('Cerbero','Cerbero','cerbero',Z((2,'Tres cabezas.<br>Ningún cuenco.',0),(1,'Muerdo poco.<br>Bebo triple.',50),(2,'Tres ladridos<br>y un vaso.',-60),(1,'Guardo la puerta.<br>Y la sed.',-110),(2,'Seis orejas.<br>Te oigo no regar.',95),(1,'Perro bueno.<br>Agua mala no hay.',160)),('#FFB03A',)),
('Pandora','Pandora','pandora',Z((-2,'Queda esperanza.<br>Agua, ya no.',70),(-1,'Caja pequeña.<br>Drama enorme.',-50),(-1,'La he abierto yo.<br>Buscaba agua.',0),(-3,'Salió de todo.<br>Menos agua.',120),(-6,'Ni los males<br>me riegan.',-95),(-2,'No ponía<br>que no abriera.',165)),()),
('Dafne','Dafne','dafne',Z((4,'Dedos verdes.<br>Literal.',-50),(6,'Me hice planta<br>por no esperar.',0),(3,'Me ha salido<br>una hoja. Otra.',60),(5,'Echo raíces<br>donde quiero.',-110),(10,'Antes muerta<br>que sin hojas.',110),(4,'Peluquería:<br>el bosque.',165)),('#FFE6F2',)),
('Zeus','Zeus','zeus',Z((2,'Que llueva.<br>Es una orden.',0),(1,'Barba de tres<br>días. De sed.',50),(2,'Rayos, sí.<br>Lluvia, no.',100),(1,'No truena<br>por gusto.',-45),(2,'Trueno.<br>Luego riegas.',-80),(1,'Nublado<br>y con melena.',150)),('#3A4A9A',)),
('Laberinto','El laberinto','laberinto',Z((6,'Sigue el hilo.<br>Trae agua.',60),(7,'Perdido.<br>Pero centrado.',150),(4,'Salida: el grifo.',-45),(3,'Lejos del grifo.<br>Cerca del centro.',0),(12,'Sin salida.<br>Sin prisa.',-130),(5,'A la izquierda.<br>Otra vez.',195)),()),
('Anfora','El ánfora','anfora',Z((-3,'Regar: arte<br>perdido.',-25),(-1,'Pieza única.<br>Sed común.',150),(-2,'Regar es<br>de clásicos.',0),(-4,'Ellos regaban.<br>Siglo quinto.',180),(-9,'Antigua.<br>Como tu riego.',60),(-2,'Vasija llena.<br>Yo, no.',-60)),()),
('Calavera','La calavera mexicana','calavera',Z((-3,'Fiesta hoy.<br>Funeral mañana.',45),(-1,'Huesos pequeños.<br>Sed enorme.',-60),(-2,'Muerta de sed.<br>Con mucha clase.',0),(-5,'Flores traes.<br>Agua, ninguna.',-120),(-10,'Ni muerta<br>me quejo.',95),(-2,'En los huesos.<br>Con corona.',160)),()),
('Moai','El moái','moai',Z((4,'Cara de piedra.<br>Pelo natural.',-50),(6,'Peinado nuevo.<br>Misma cara.',150),(5,'No me muevo<br>hasta el riego.',-100),(8,'Siglos esperando.<br>Una semana más.',0),(13,'Estatua<br>de paciencia.',50),(4,'Mucha cara.<br>Más pelo.',185)),()),
('Western','Western','western',Z((1,'Desenfunda<br>la regadera.',-30),(2,'Pequeño, pero<br>rápido.',35),(1,'Se busca.<br>Con agua.',-65),(2,'Al amanecer.<br>Con regadera.',150),(2,'Aquí no cabe<br>más sed, forastero.',0),(1,'Silencio.<br>Rueda una hoja.',190)),('#B83A2E','#E08A4A')),
('Noir','Cine negro','noir',Z((2,'Seguí la pista.<br>Estaba seca.',0),(1,'Un caso pequeño.<br>Una sed enorme.',0),(1,'El agua se fue.<br>Sin decir nada.',0),(2,'La flor lo sabía.<br>No habló.',0),(2,'Nadie regó.<br>Todos mintieron.',0),(1,'Tengo un testigo:<br>el grifo.',0)),()),
('Vampiro','La sombra del vampiro','vampiro',Z((-2,'Salgo de noche.<br>A por agua.',70),(-1,'Muerdo flojo.<br>Bebo mucho.',-35),(-3,'Sin reflejo.<br>Y sin riego.',140),(-4,'Invítame a entrar.<br>Y a beber.',-60),(-7,'Inmortal.<br>De momento.',200),(-1,'No quiere sangre.<br>Quiere agua.',0)),(),()),
('Zombi','El zombi','zombi',Z((-3,'He vuelto.<br>A por agua.',0),(-2,'Resucito<br>con un vaso.',60),(-4,'Cerebros, no.<br>Agua.',-50),(-1,'Casi muerto.<br>Casi.',100),(-12,'Yo no muero.<br>Me aplazo.',150),(-5,'Levántate<br>y riega.',-90)),('#22403A',)),
('Kungfu','Artes marciales','kungfu',Z((5,'Flexible<br>como el agua.',150),(7,'Cinturón blanco.<br>Hoja verde.',60),(3,'Golpe de hoja.<br>Con agujeros.',185),(4,'Aguanto golpes.<br>Y sequías.',0),(10,'El maestro<br>no suda.',-60),(6,'Patada voladora.<br>Sin agua.',100)),('#8A3A1E',)),
('Atraco','El atraco','atraco',Z((2,'Nadie se mueva.<br>Yo tampoco puedo.',40),(1,'El golpe perfecto:<br>tu grifo.',0),(1,'Botín: un litro.',-60),(2,'Ladrón de<br>guante verde.',110),(2,'El plan es lento.<br>Pero seguro.',160),(1,'Entrar fue fácil.<br>Salir mojado, no.',-110)),('#2A3850',)),
('Espacio','El espacio','astronauta',Z((4,'Gravedad cero.<br>Agua, también.',40),(7,'Pequeña planta.<br>Gran paso.',-50),(3,'Órbita estable.<br>Sed, también.',90),(5,'Un pequeño riego<br>para ti.',0),(13,'Misión larga.<br>Sin problema.',-90),(6,'Vida en Marte.<br>Con peluca.',140)),()),
('Capitulo','Final de capítulo','acantilado',Z((1,'Continuará.<br>Si riegas.',0),(2,'En el próximo<br>capítulo: agua.',-60),(1,'¿Sobrevivirá?<br>Depende de ti.',60),(2,'Últimos minutos.<br>Últimas gotas.',-110),(1,'Aguanto otra<br>temporada.',110),(2,'Me agarro<br>a un clavo.',160)),()),
('Telenovela','La telenovela','telenovela',Z((-1,'¡Le regaste<br>a ella primero!',-40),(-3,'¡Soy tu hijo!<br>¡Y tengo sed!',45),(-2,'¡Me dejaste<br>por un cactus!',0),(-4,'¡Prometiste<br>volver con agua!',-90),(-8,'¡No soy tu<br>suegra, Ricardo!',100),(-2,'¡Lloro, y es<br>mi única agua!',170)),('#8E1048','#C83A78','#FFD0E0')),
('Musical','El musical','musical',Z((1,'Agua, maestro.',-50),(2,'Cantando bajo<br>ninguna lluvia.',0),(2,'Público entregado.<br>Grifo, no.',60),(1,'Última función<br>en seco.',-95),(2,'Otra, otra.<br>Regadera.',160),(1,'Solo de agua.<br>En do mayor.',110)),('#7A1230','#D92A4A')),
('Hospital','La serie médica','hospital',Z((-2,'Doctor, es grave:<br>es sed.',-50),(-1,'Recién ingresado.<br>Dadme agua.',60),(-3,'Receta: un litro.<br>En vena.',110),(-5,'Pronóstico<br>reservado.',-100),(-14,'Ingreso<br>por despecho.',160),(-4,'Pulso estable.<br>Riego urgente.',0)),('#B0E0DC','#A0D8D4')),
]
# ---- tutor de coco
def coco(k,n,fr,p):
    d=lg('a',[(0,p[0]),(1,p[1])],(0,0,.3,1))+som('s',0,6,6,.3,p[2])+lg('m',[(0,'#E8845A'),(1,'#B8502E')],(0,0,1,0));q=random.Random(n*7+len(fr))
    pts=bez([(132,78),(132,24),(250,20),(250,76),(250,118),(160,142),(132,190),(170,190),(210,190),(254,190)],26) if n==2 else bez([(146,74),(168,66),(188,52),(198,36),(198,90),(198,150),(198,222)],26)
    L=LineString(pts);W=22;pol=L.buffer(W,join_style=1,cap_style=1);x0=None
    def pt(u,o=0):
        z=max(0,min(L.length,u));p_=L.interpolate(z);a=math.radians(ang(L,min(max(z,1),L.length-1)));return p_.x-o*math.sin(a),p_.y+o*math.cos(a),a
    D=dp(pol);d+=f'<clipPath id="c"><path d="{D}"/></clipPath>';te={}
    for i in range(int(L.length*1.9)):
        u=q.uniform(-W,L.length+W);o=q.uniform(-W,W);x,y,a=pt(u,o);e=(u if u<0 else u-L.length if u>L.length else 0);x+=e*math.cos(a);y+=e*math.sin(a);a+=q.uniform(-.55,.55);l=q.uniform(5,13);c=q.choice(['#6E3E1C','#8A5228','#B47A42','#C89254','#5A3014','#D8A868'] if o<6 else ['#5A3014','#6E3E1C','#8A5228','#4A260E','#9A6234']);te[c]=te.get(c,'')+f'M{x:.0f} {y:.0f}l{l*math.cos(a):.0f} {l*math.sin(a):.0f}'
    pe='';
    for i in range(int(pol.exterior.length/4)):
        p_=pol.exterior.interpolate(i*4+q.uniform(-2,2));t_=pol.exterior.interpolate((i*4+2.5)%pol.exterior.length);a=math.atan2(t_.y-p_.y,t_.x-p_.x)+(q.choice([-1,1])*q.uniform(.5,1.2));pe+=f'M{p_.x:.0f} {p_.y:.0f}l{6*math.cos(a):.0f} {6*math.sin(a):.0f}'
    ma='';u=6
    while u<L.length:
        for m in(-1,1): xa,ya,_=pt(u,-W*m);xb,yb,_=pt(u+19,W*m);ma+=f'M{xa:.0f} {ya:.0f}L{xb:.0f} {yb:.0f}'
        u+=24
    pal=F_(R(180,196,22,40,'#7A4A22',3)) if n==2 else ''
    num=pal+F_(S(pe,'#8A5228',1.7)+P(D,'#9A6232'))+f'<g clip-path="url(#c)">{"".join(S(v,c,2) for c,v in te.items())}{S(ma,"#3E1E0A",2.6,"opacity=.5".replace("=.5",chr(61)+chr(34)+".5"+chr(34)))}{S(ma,"#E8D0A0",1.4)}</g>'
    de=fr_='';hd=[];
    if k in('pot','peq','mon'):
        st=46 if k!='peq' else 38;N_=int(L.length//st);am=W+5
        for i in range(N_+1):
            u0=L.length-i*st;u1=u0-st/2;u2=u0-st
            A=pt(u0,-am)[:2];B_=pt(u1,am)[:2];C=pt(u2,-am)[:2];c1=pt(u0-st*.12,am*.2)[:2];c2=pt(u1-st*.2,am*.1)[:2]
            if u1>-4: fr_+=f'M{A[0]:.0f} {A[1]:.0f}Q{c1[0]:.0f} {c1[1]:.0f} {B_[0]:.0f} {B_[1]:.0f}'
            if u2>-4: de+=f'M{B_[0]:.0f} {B_[1]:.0f}Q{c2[0]:.0f} {c2[1]:.0f} {C[0]:.0f} {C[1]:.0f}'
            for o,u_ in((-1,u0),(1,u1)):
                if u_<0 or u_>L.length-8: continue
                x,y,a=pt(u_,o*am);ex=math.degrees(a)+(0 if o<0 else 180);hd.append((x,y,ex+q.uniform(-22,22),q.uniform(.9,1.15)))
        xx,yy,a=pt(0,0);s=dict(pot=.4,peq=.33,mon=.43)[k]
        def fuera(x,y,r_,z_):
            p_=LineString([(x+8*math.sin(math.radians(r_)),y-8*math.cos(math.radians(r_))),(x+100*s*z_*math.sin(math.radians(r_)),y-100*s*z_*math.cos(math.radians(r_)))]).buffer(14);return p_.intersection(pol).area/p_.area
        nh=[]
        for x,y,r_,z_ in hd:
            b_=min(((fuera(x,y,r_+e,z_)+abs(e)/900,r_+e) for e in range(-90,91,15)));
            ce=Point(x+62*s*z_*math.sin(math.radians(b_[1])),y-62*s*z_*math.cos(math.radians(b_[1])))
            if b_[0]<.34 and y<214 and not pol.convex_hull.buffer(-6).contains(ce): nh.append((x,y,b_[1],z_*1.12))
        hd=nh;hj=[hoja(k,(V1,V3,V2)[i%3],round(x),round(y),round(r),s*z_) for i,(x,y,r,z_) in enumerate(hd)]
        hj.append(hoja(k,V3,round(xx-W*.8),round(yy),-60 if n==2 else -80,s*1.05))
        a=A0+F_(S(de,'#14603C',6)+''.join(hj[::3]))+num+F_(S(fr_,'#1C7F50',6.5)+S(fr_,'#3FB868',2.2))+F_(''.join(h for i,h in enumerate(hj) if i%3))
    else:
        b=222;cx=194
        if k=='esp': bk=[(112,b,-50,1.2),(128,b,-30,1.55),(262,b,30,1.55),(280,b,50,1.2)];fd=[(116,b+10,-66,.75),(272,b+10,66,.75)];fl=[(96,74,-16,1),(292,64,14,1.1),(300,142,30,.8)]
        elif k=='len': bk=[(104,b,-16,1.5),(118,b,-7,1.95),(274,b,7,2.0),(290,b,17,1.45),(192,b,1,2.0)];fd=[(104,b+14,-26,.7),(282,b+14,26,.7)];fl=[]
        else: bk=[(150,b,-66,1.5),(160,b,-44,1.85),(174,b,-24,1.95),(194,b,-4,1.9),(212,b,18,1.95),(226,b,40,1.85),(238,b,64,1.5)];fd=[(112,b+12,-66,.8),(276,b+12,66,.8)];fl=[]
        g=lambda Ls,cs:''.join(hoja(k,cs[i%2],x,y,r,s*ZH[k]*.92) for i,(x,y,r,s) in enumerate(Ls))
        a=A0+F_(g(bk,(V2,V1)))+''.join(S(f'M{190+(x-190)*.3:.0f} 210Q{(x+190)//2} {(y+230)//2} {x} {y}','#1C7F50',6) for x,y,r,s in fl)+F_(''.join(G(x,y,r,.62*s,flor('#FFFFFF','#E4F0DC','#FFD23F','#E0901E')) for x,y,r,s in fl))+num+F_(g(fd,(V1,V3)))
        # brazos que abrazan el tutor
        W2=W+4;ab=''
        for u_ in ((.28,.55) if n==2 else (.42,.62)):
            for w_ in(0,7): xa,ya,_=pt(L.length*u_+w_,-W2);xb,yb,_=pt(L.length*u_+w_,W2);ab+=S(f'M{xa:.0f} {ya:.0f}L{xb:.0f} {yb:.0f}','#F6E6C0',4.4)
        a+=F_(ab)
    a+=F_(P('M92 236H290L278 310H104Z','url(#m)')+R(84,224,214,20,'#F2A078',7))
    return fi(d,a,k,n,fr,p[3],p[4],p[5],p[6],f'El número {n} hecho de tutor de fibra de coco con la planta alrededor',b0=.615)
PC=dict(pot=('#FFE3C0','#F5A878','#5A2208','#8E3A1E','#FFF3E6','#FFE08A','#6A2410'),mon=('#CDEBF6','#7FB8E0','#0E2E50','#1C4A7A','#F0F8FF','#FFD98A','#14365A'),peq=('#F6D6F0','#C890DC','#3A1050','#5E2A7E','#FBF0FF','#FFE08A','#4A1A62'),esp=('#FFD8D8','#F08A96','#5A0E20','#9A2440','#FFF2F2','#FFE0A8','#6A1028'),len=('#FFF0A8','#F0BE3A','#5A3A04','#8A5A0A','#FFFBE6','#FFF0B0','#5A3A04'),are=('#D8D8FF','#8E8EE8','#1A1A5A','#34349A','#F4F4FF','#FFD98A','#22226A'))
CO=[('Coco1','Tutor de coco · trepadoras',[('mon',2,'Sigo la guía.<br>Dos días más.'),('mon',1,'Última vuelta.<br>Mañana, agua.'),('pot',2,'Me agarro<br>dos días más.'),('pot',1,'Me queda<br>una vuelta.'),('peq',2,'Dos días de<br>escalada.'),('peq',1,'Casi en<br>la cima.')]),('Coco2','Tutor de coco · las demás',[('esp',2,'Dos días<br>bien atada.'.replace('atada','atado')),('esp',1,'Un día más<br>de pie.'),('len',2,'No necesito tutor.<br>Agua, en dos.'),('len',1,'Recta. Sola.<br>Y mañana, agua.'),('are',2,'Dos días<br>de postura.'),('are',1,'Me sujeto.<br>Un día.')])]
# ---- cultura popular, de invención propia
def dragon(k='mon'):
    d=lg('a',[(0,'#2A1A5E'),(1,'#E0607A')])+som('s',0,6,6,.34,'#14062E')+lg('p',[(0,'#F0A03A'),(1,'#C8502A')]);a=A0+Ci(190,110,84,'#FFD0A0','opacity=".5"')+P('M-10 280L60 190L110 240L170 200L250 250L320 180L390 260V420H-10Z','#3E1E5A')
    a+=F_(G(150,160,-50,1.5,hoja(k,V1,0,0,0,ZH[k]))+G(150,166,-88,1.25,hoja(k,V2,0,0,0,ZH[k]))+G(232,160,50,1.5,hoja(k,V1,0,0,0,ZH[k]))+G(232,166,88,1.25,hoja(k,V2,0,0,0,ZH[k])))
    a+=F_(S('M250 250C330 270 350 220 322 200','#C8502A',17)+hoja(k,V3,322,204,-20,.34*ZH[k])+P('M130 290C116 220 150 170 190 170S266 220 252 290Z','url(#p)')+P('M158 290C150 236 170 200 190 200S230 236 224 290Z','#FFE0A8'))+''.join(S(f'M{164-i*2} {220+i*18}Q190 {228+i*18} {216+i*2} {220+i*18}','#E0A860',3) for i in range(4))
    a+=F_(P('M150 84L128 44L168 66ZM232 84L254 44L214 66Z','#FFF0D0')+P('M138 112C136 74 160 62 191 62S246 74 244 112C242 132 232 140 228 156C224 182 158 182 154 156C150 140 140 132 138 112Z','url(#p)'))+oj(166,108,11,dy=1)+oj(216,108,11,dy=1)+S('M148 92L176 100M234 92L206 100','#7A2410',6)+Ci(178,146,4,'#7A2410')+Ci(204,146,4,'#7A2410')+S('M164 162Q191 174 218 162','#7A2410',4.6)+P('M172 164l4 9l5 -7ZM210 164l-4 9l-5 -7Z','#FFF')+''.join(Ci(x,y,q_,'#F4E8FF','opacity=".85"') for x,y,q_ in((244,150,7),(260,140,10),(282,126,14),(304,104,18),(326,112,13),(312,84,13)))
    return fi(d,a,k,3,'Escupo humo.<br>Por falta de agua.','#2E1248','#FFF0E6','#FFD98A','#2E1248','Un dragón con alas de hoja')
def caballero(k='are'):
    d=lg('a',[(0,'#6AB8D8'),(1,'#F0E0B0')],(0,0,0,.7))+som('s',0,6,6,.3,'#14283A')+lg('m',[(0,'#E8EEF4'),(1,'#8A98AA')],(0,0,1,0));a=A0+nubes(70,60,.9,'#FFF',.9)+P('M-10 250V170H14V156H30V170H46V156H62V170H78V250ZM300 250V150H320V134H338V150H354V134H370V150H392V250Z','#A8909E')+P('M-10 246C100 232 280 232 390 246V420H-10Z','#5E9A4E')
    a+=F_(''.join(G(190,76,r,s*(1 if k!='peq' else .8),HD(k,c)) for r,s,c in((-52,.92,V2),(-26,1.02,V1),(0,.72,V3),(26,1.02,V1),(52,.92,V2))))
    a+=F_(P('M84 300C84 236 120 212 190 212S296 236 296 300Z','#8A98AA')+P('M110 232C100 200 132 200 150 214L140 252ZM270 232C280 200 248 200 230 214L240 252Z','url(#m)')+P('M120 140C116 84 150 64 190 64S264 84 260 140L252 200C240 226 140 226 128 200Z','url(#m)'))+S('M190 66V214','#C0CAD6',8)+P('M130 124H250L246 152H134Z','#1E2838')+oj(164,138,10)+oj(216,138,10)+''.join(S(f'M{x} 172V200','#3A465A',5) for x in(150,164,216,230))+S('M124 118H256','#FFD23F',7)+F_(G(296,206,0,1,P('M-32 -40H32V0C32 26 12 40 0 48C-12 40 -32 26 -32 0Z','#D93A4A')+P('M0 -40H32V0C32 26 12 40 0 48Z','#A82038'))+drop(296,204,.8,'#8AD8FF'))
    return fi(d,a,k,6,'Mi reino<br>por un vaso.','#2A4E2E','#F8FFE8','#FFE08A','#24422A','Un caballero con penacho de hojas')
def piedra(k='pot'):
    d=rg('a',[(0,'#C8F0A0'),(1,'#14503E')],'cx=".5" cy=".3" r=".8"')+som('s',0,6,6,.34,'#04201A')+lg('m',[(0,'#FFE9A8'),(1,'#D9A03A')],(0,0,1,1));a=A0+''.join(R(x,-10,w,290,'#0E3E32','','opacity=".7"').replace('rx=""','') for x,w in((14,26),(62,16),(300,18),(344,28)))+''.join(G(190,60,i*30,1,P('M-5 0L-16 -190H16L5 0Z','#FFFFE0','opacity=".18"')) for i in range(12))
    a+=F_(G(190,110,0,1,P('M-34 -34H34L42 44H-42Z','url(#m)')+El(0,-34,34,8,'#B87A20')+S('M-36 -22C-82 -24 -82 32 -40 30','#D9A03A',10)+S('M36 26L78 -14','#E8B85A',13)+P('M68 -26L92 -8L86 2L62 -14Z','#FFE9A8')))+drop(190,118,.9,'#3FA8F0')
    a+=F_(P('M84 262C80 214 110 176 140 168L164 150L214 148L246 168C282 184 300 222 296 264Z','#8A94A0')+P('M214 148L246 168C282 184 300 222 296 264H230L214 200Z','#66707E'))+S('M140 196L160 216L152 240M236 190L222 212','#4E5866',4)
    a+=F_(S('M104 262C110 220 150 232 146 196S196 190 190 160','#1C7F50',8)+''.join(hoja(k,c,x,y,r,s*ZH[k]) for x,y,r,s,c in((112,234,-70,.46,V1),(146,222,40,.42,V3),(146,194,-60,.44,V1),(180,192,70,.42,V2),(190,164,-20,.4,V3),(276,250,60,.5,V1),(262,256,20,.44,V3),(96,258,-100,.44,V2))))
    return fi(d,a,k,1,'Solo el digno<br>la levantará.','#0C3A2E','#F4FFE0','#FFE08A','#0C3A2E','Una regadera dorada clavada en la roca de un bosque')
def torre(k='pot'):
    d=lg('a',[(0,'#F6A0C0'),(1,'#FFE0B8')],(0,0,0,.75))+som('s',0,6,6,.28,'#5A1A3A');a=A0+Ci(74,74,34,'#FFF3D0')+nubes(300,70,1.1,'#FFF',.85)+nubes(50,180,.9,'#FFF',.8)+P('M-10 250C80 214 300 214 390 250V420H-10Z','#6AAE6A')+F_(P('M226 96H314L326 300H214Z','#C8B8CC')+P('M276 96H314L326 300H280Z','#A08EAA')+R(216,84,108,18,'#E0D4E4',4)+P('M270 2L330 86H210Z','#D9486A')+P('M270 2L330 86H278Z','#A82E50'))+''.join(R(x,y,18,8,'#A898B2',2) for x,y in((238,180),(250,214),(286,160),(290,232),(232,246)))+P('M246 156V128C246 108 292 108 292 128V156Z','#3A1E3E')+R(240,154,58,8,'#E0D4E4',3)
    vi='M262 152C220 140 190 160 200 190S170 222 140 214S96 236 110 262';a+=F_(S(vi,'#1C7F50',11)+S(vi,'#4DB04E',4)+''.join(hoja(k,c,x,y,r,s*ZH[k]) for x,y,r,s,c in((232,142,-20,.52,V1),(206,158,-70,.56,V3),(200,186,70,.52,V1),(186,212,10,.5,V2),(160,218,170,.52,V3),(134,214,-20,.56,V1),(108,232,-80,.56,V3),(108,258,100,.5,V1))))
    a+=oj(262,136,7,dx=-3,dy=2)+oj(280,136,7,dx=-3,dy=2)
    return fi(d,a,k,4,'Trepa si quieres.<br>Pero con agua.','#24603E','#F6FFE8','#FFE08A','#1E4E34','Una planta deja caer su tallo desde la torre de un cuento')
def caldero(k='esp'):
    d=lg('a',[(0,'#1A1446'),(1,'#5A2A7E')])+som('s',0,6,6,.36,'#08041E')+rg('p',[(0,'#4A4A66'),(1,'#1A1A2E')],'cx=".35" cy=".25" r=".85"')+blur('f',16);a=A0+est(26,9,'#FFE9A8',160)+El(190,140,110,60,'#8FF06A','opacity=".4" filter="url(#f)"')
    a+=F_(G(190,168,0,dict(peq=1.3,len=.95).get(k,.84),fig(k,V1)))+F_(El(190,166,92,17,'#3A3A52')+P('M100 168C84 240 120 276 190 276S296 240 280 168Z','url(#p)'))+El(190,166,80,11,'#8FF06A')+''.join(Ci(x,y,r,'#C8FF9A') for x,y,r in((136,160,9),(160,166,6),(228,164,8),(252,158,11),(206,168,5),(120,140,5),(262,134,6),(246,116,4)))
    a+=S('M92 176C66 190 66 220 92 226M288 176C314 190 314 220 288 226','#3A3A52',8)+oj(160,214,11,dy=-1)+oj(220,214,11,dy=-1)+P('M166 240Q190 256 214 240Q206 262 190 262T166 240Z','#0E0E1E')+''.join(P(f'M{x} 292C{x-16} 276 {x+2} 268 {x} 252C{x+16} 268 {x+14} 282 {x+10} 292Z','#FF9A3A') for x in(120,150,222,252))+F_(G(68,92,-18,1,R(-16,-22,32,44,'#8A4A2A',4)+R(-11,-17,22,34,'#FFF0D0',2)+drop(0,2,.5,'#3FA8F0'))+G(320,98,14,1,P('M-8 -24H8V-8L20 22C20 30 -20 30 -20 22L-8 -8Z','#C8E8FF','opacity=".85"')+P('M-14 8H14L20 22C20 30 -20 30 -20 22Z','#F0609A')+R(-10,-30,20,8,'#8A4A2A',3)))
    return fi(d,a,k,2,'Poción secreta:<br>agua del grifo.','#1E1044','#F4FFE6','#B8F08A','#1E1044','Un caldero de bruja del que sale una planta')
def calabaza(k='mon'):
    d=lg('a',[(0,'#1E1E5A'),(1,'#8A3A7A')])+som('s',0,6,6,.36,'#0A0424')+rg('o',[(0,'#FFB04A'),(1,'#D9601E')],'cx=".4" cy=".3" r=".8"');a=A0+Ci(300,70,40,'#FFF0C0')+est(22,13,'#FFF',150)+P('M-10 250C100 226 280 226 390 250V420H-10Z','#2A1246')+''.join(R(x,206,9,60,'#150A2E',3)+P(f'M{x} 206L{x+4.5} 194L{x+9} 206Z','#150A2E') for x in(8,32,56,320,344,368))+S('M0 222H76M312 222H390','#150A2E',7)
    a+=F_(G(190,110,0,dict(peq=1.05,len=.72).get(k,.62),fig(k,V1)))+F_(El(122,186,46,64,'#D9601E')+El(258,186,46,64,'#C2500E')+El(156,184,48,72,'#F08A2E')+El(224,184,48,72,'#E0701E')+El(190,184,46,76,'url(#o)'))
    a+=P('M130 162C138 142 162 146 170 168C158 176 138 176 130 162ZM250 162C242 142 218 146 210 168C222 176 242 176 250 162Z','#3A0E14')+Ci(154,162,6,'#FFE04A')+Ci(226,162,6,'#FFE04A')+P('M132 200Q190 226 248 200C244 242 136 242 132 200Z','#3A0E14')+P('M150 208H166V220H150ZM212 208H228V220H212ZM182 234H198V222H182Z','#F08A2E')+P('M190 178l7 11h-14Z','#3A0E14')
    return fi(d,a,k,1,'Truco o riego.','#1E0E3A','#FFF3E0','#FFC25A','#2A0E34','Una calabaza tallada con pelo de planta')
def villano(k='len'):
    d=lg('a',[(0,'#14283E'),(1,'#2A6E7A')])+som('s',0,6,6,.4,'#020A14')+lg('v',[(0,'#9A2AC8'),(1,'#4A0E7A')]);a=A0+R(40,26,300,150,'#0A1626',10)+''.join(S(f'M52 {y}H328','#1E4A5A',2) for y in range(44,170,22))+''.join(S(f'M{x} 34V168','#1E4A5A',2) for x in range(70,330,28))+P('M90 100C96 70 140 60 160 74S200 70 214 84S270 66 288 96S250 140 220 134S160 150 140 134S86 130 90 100Z','#2FA08A')+''.join(Ci(x,y,6,'#FF5A6E')+Ci(x,y,12,'none','stroke="#FF5A6E" stroke-width="2.6"') for x,y in((66+46,92),(262,104)))
    ca=oj(-17,36,9,dx=2)+oj(17,36,9,dx=2)+S('M-32 20L-7 31M32 20L7 31','#1A0E2E',6)+P('M-20 56Q2 68 22 52Q16 76 -4 74T-20 56Z','#1A0E2E')+S('M-14 62L16 58','#FFF',3)
    a+=F_(P('M190 168C130 160 96 220 84 300H296C284 220 250 160 190 168Z','url(#v)')+P('M128 184L106 138L160 166ZM252 184L274 138L220 166Z','#7A1EAA'))+F_(G(190,172,0,1,mac(k,1.0,'#F0A03A','#C8702A',V1,ca)))+F_(S('M238 216C276 222 290 206 292 190','#1C7F50',10)+hoja(k,V1,292,196,10,.42*ZH[k])+S('M142 216C110 222 96 210 92 196','#1C7F50',10)+hoja(k,V1,92,200,-12,.42*ZH[k]))+F_(R(40,262,300,60,'#0A1626',10))+''.join(Ci(x,278,6,c) for x,c in((70,'#FF5A6E'),(92,'#FFD23F'),(114,'#5AF08A'),(290,'#FF5A6E'),(312,'#FFD23F')))
    return fi(d,a,k,7,'Mi plan malvado:<br>no necesitarte.','#0A1626','#F0FAFF','#FFD23F','#0A1626','Una planta supervillana con capa en su guarida')
def heroe(k='peq'):
    d=lg('a',[(0,'#FF9A5A'),(1,'#FFD88A')],(0,0,0,.7))+som('s',0,6,6,.3,'#4A1A0A');a=A0+''.join(G(190,150,i*30,1,P('M-10 -40L-34 -330H34L10 -40Z','#FFF0B8','opacity=".55"')) for i in range(12));q=random.Random(6);x=-8
    while x<390: w=q.randint(28,48);h=q.randint(30,84);a+=R(x,290-h,w,140,q.choice(['#C2583A','#A8442E','#D0683E']))+''.join(R(x+7+i*12,298-h+j*15,6,7,'#FFE0A0',1) for i in range((w-8)//12) for j in range(h//20));x+=w
    ca=oj(-17,38,8.5)+oj(17,38,8.5)+S('M-8 60Q4 68 16 58','#1A2A5A',4.6);ca=P('M-45 26H45V44C26 54 14 48 0 42C-14 48 -26 54 -45 44Z','#2A5AD0')+ca
    a+=F_(G(190,146,14,1,P('M-44 10C-100 20 -130 70 -150 130C-110 110 -90 130 -60 112C-40 130 -10 116 20 120L40 10Z','#E0304E')+P('M-44 10C-80 40 -90 80 -96 122C-80 124 -70 118 -60 112C-40 130 -10 116 20 120L40 10Z','#B01E3E')))+F_(S('M232 172C270 160 290 130 300 96','#1C7F50',12)+hoja(k,V1,298,104,16,.5*ZH[k])+S('M148 186C120 196 118 216 132 226','#1C7F50',12))+F_(G(190,132,14,1,mac(k,1.02,'#F0B03A','#D0802A',V1,ca)))+F_(G(182,206,14,1,Ci(0,0,1,'#FFF')))
    return fi(d,a,k,2,'Salvo el mundo.<br>Después del riego.','#7A2416','#FFF6E0','#FFE08A','#6A1E10','Una maceta superheroína con capa vuela sobre la ciudad')
def pirata(k='are'):
    d=lg('a',[(0,'#3AC0D0'),(1,'#D8F6E0')],(0,0,0,.6))+som('s',0,6,6,.3,'#06303E');a=A0+Ci(312,60,30,'#FFF0B0')+P('M0 196H380V420H0Z','#1E8EA8')+''.join(R(x,y,w,4,'#C8F6F4',2,'opacity=".7"') for x,y,w in((20,208,50),(300,206,60),(330,226,40),(30,232,40)))+F_(P('M-10 262C70 226 310 226 390 262V330H-10Z','#F2D08A'))
    ca=Ci(-17,38,13,'#1A1224')+S('M-44 20L44 48','#1A1224',5)+oj(18,36,10)+S('M6 22L32 18','#1A1224',5)+S('M-12 60Q4 70 20 58','#1A1224',4.6)+R(0,60,7,7,'#FFD23F',1)
    a+=F_(G(176,168,-3,1,mac(k,1.0,'#C8603E','#9A3E26',V1,ca)))+F_(G(174,108,-5,1,P('M-72 14C-66 -30 -30 -44 0 -44S66 -30 72 14C40 -4 -40 -4 -72 14Z','#1E1830')+S('M-70 12C-40 -6 40 -6 70 12','#FFD23F',5)+drop(0,-20,.62,'#FFF')))
    a+=F_(G(288,236,6,1,R(-36,-10,72,38,'#8A4A22',5)+P('M-36 -10C-36 -40 36 -40 36 -10Z','#A85E2E','transform="translate(0 -8) rotate(-8)"')+R(-36,-10,72,8,'#FFD23F',2)+R(-7,-4,14,16,'#FFD23F',3)+''.join(drop(x,y,.42,'#3FA8F0') for x,y in((-18,-20),(0,-26),(18,-20)))))+S('M70 250l18 18M88 250l-18 18','#D92A3E',7)
    return fi(d,a,k,4,'El tesoro<br>era un grifo.','#8A5A1E','#FFF8E0','#FFE08A','#5A3A10','Una planta pirata en una isla con un cofre de agua')
def cohete(k='mon'):
    d=lg('a',[(0,'#1A0E4A'),(1,'#D0508A')])+som('s',0,6,6,.34,'#0A0428')+lg('m',[(0,'#FFF6E6'),(1,'#C8B8C8')],(0,0,1,0));a=A0+est(40,17,'#FFF',220)+Ci(70,76,34,'#FFB05A')+Ci(60,68,8,'#E08A3A')+Ci(84,90,6,'#E08A3A')+Ci(330,48,14,'#8AE0D0')
    a+=P('M-10 246C60 214 120 250 190 236S330 220 390 244V420H-10Z','#7A2A8E')+''.join(El(x,y,w,5,'#5A1A6E') for x,y,w in((60,262,22),(320,258,26),(230,272,18)))
    a+=F_(hoja(k,V1,180,232,-112,.9*ZH[k])+hoja(k,V1,224,232,112,.9*ZH[k])+hoja(k,V2,180,210,-66,.62*ZH[k])+hoja(k,V2,224,210,66,.62*ZH[k]))+F_(P('M202 14C246 60 254 130 238 236H166C150 130 158 60 202 14Z','url(#m)')+P('M202 14C222 34 234 58 240 84H164C170 58 182 34 202 14Z','#E0405E')+P('M170 236H234L226 252H178Z','#5A4A6A'))+Ci(202,132,27,'#5A4A6A')+Ci(202,132,20,'#8AE0FF')+S('M190 126q4 -8 12 -8','#FFF',4)+S('M164 192Q202 202 240 192','#E0405E',8)
    al=lambda x,y,s,c:G(x,y,0,s,S('M-7 -34L-14 -52M7 -34L14 -52',c,4)+Ci(-14,-54,5,'#FFD23F')+Ci(14,-54,5,'#FFD23F')+P('M-22 0C-26 -46 26 -46 22 0Z',c)+oj(0,-20,10)+S('M-8 -5Q0 1 8 -5','#1A0E3A',3.4));a+=F_(al(76,256,1,'#5AD0A0')+al(112,262,.7,'#F0A0D0')+al(316,254,.9,'#8AC0FF'))
    return fi(d,a,k,5,'Otro planeta.<br>Tampoco hay agua.','#3E1258','#FFF0FA','#FFD98A','#3E1258','Un cohete con aletas de hoja llega a un planeta de marcianos')
def robot(k='pot'):
    d=lg('a',[(0,'#FFE0B0'),(1,'#F09A6A')])+som('s',0,6,6,.3,'#5A1E0A')+lg('m',[(0,'#7AD0D0'),(1,'#3A8E9A')],(0,0,1,1));a=A0+''.join(G(x,y,r,s,P('M-6 -34H6L8 -24L18 -20L26 -28L34 -20L26 -10L30 0L26 10L34 20L26 28L18 20L8 24L6 34H-6L-8 24L-18 20L-26 28L-34 20L-26 10L-30 0L-26 -10L-34 -20L-26 -28L-18 -20L-8 -24Z','#FFFFFF','opacity=".3"')) for x,y,r,s in((50,70,10,1.3),(336,100,30,1.6),(60,220,0,1)))
    a+=F_(G(190,96,0,dict(peq=.9,len=.64).get(k,.56),fig(k,V1)))+F_(P('M124 98C124 40 256 40 256 98Z','#D8F6FF','opacity=".45"'))+S('M140 84C146 66 158 58 170 54','#FFF',6,'opacity=".8"')+F_(R(112,96,156,92,'url(#m)',16)+R(96,124,18,36,'#E0603E',6)+R(266,124,18,36,'#E0603E',6)+R(166,186,48,16,'#5A6A7A',3)+R(122,200,136,90,'url(#m)',14))+Ci(154,136,21,'#14343E')+Ci(226,136,21,'#14343E')+Ci(154,136,12,'#8FF06A')+Ci(226,136,12,'#8FF06A')+Ci(158,131,4,'#FFF')+Ci(230,131,4,'#FFF')+R(160,166,60,12,'#14343E',4)+''.join(R(166+i*13,168,8,8,'#8FF06A',1) for i in range(4))
    a+=R(140,216,100,34,'#FFF3DC',6)+S('M152 240A38 38 0 0 1 228 240','#B8C8C8',6)+S('M190 242L160 226','#E0304E',5)+S('M118 222C84 226 78 250 88 262M262 222C296 226 302 250 292 262','#5A6A7A',11)
    return fi(d,a,k,-1,'Error 404:<br>agua no encontrada.','#8A3418','#FFF6E6','#B8F08A','#4A1E0C','Un robot retro con una planta en la cúpula')
def laboratorio(k='esp'):
    d=lg('a',[(0,'#10283E'),(1,'#1E5A5A')])+som('s',0,6,6,.38,'#020C14')+lg('t',[(0,'#B8FFB0',.6),(1,'#4AD08A',.5)])+blur('f',12);a=A0+''.join(R(x,y,60,26,'#16344A',3) for y in range(-4,280,32) for x in range(-20+(y//32%2)*32,390,66))+Ci(190,140,110,'#7AF09A','opacity=".3" filter="url(#f)"')
    a+=S('M70 40L96 74L78 82L108 122M312 36L286 72L304 80L272 118','#F0F0A0',6)+F_(G(190,226,0,dict(peq=1.5,len=1.05,esp=.98).get(k,.98),fig(k,V1)))+R(118,44,144,186,'url(#t)',20)+''.join(Ci(x,y,r,'none','stroke="#E8FFE0" stroke-width="2.6"') for x,y,r in((140,190,6),(236,160,5),(146,110,7),(244,90,5),(150,70,4)))+S('M134 64V200','#FFF',8,'opacity=".55"')+F_(R(108,26,164,26,'#8A98A8',6)+R(100,226,180,30,'#8A98A8',6))+''.join(Ci(x,240,6,c) for x,c in((122,'#FF5A6E'),(142,'#FFD23F'),(238,'#5AF08A'),(258,'#FF5A6E')))+S('M130 26C130 0 60 20 60 -10M250 26C250 0 320 20 320 -10','#5A6878',9)
    a+=F_(R(30,170,46,90,'#3A4A5E',5))+S('M53 210L72 176','#C8D0DC',7)+Ci(73,174,9,'#FF5A6E')+F_(G(326,236,0,1,P('M-9 -46H9V-16L26 22H-26L-9 -16Z','#D8F6FF','opacity=".8"')+P('M-17 2H17L26 22H-26Z','#F0609A')))
    return fi(d,a,k,-3,'¡Vive!<br>Por poco.','#0A2030','#F0FFF0','#B8F08A','#0A2030','Una planta en un tubo de laboratorio con rayos')
COLA=0
T9=[('Pop1','Cultura popular · 1',[dragon,caballero,piedra,torre,caldero,calabaza]),('Pop2','Cultura popular · 2',[villano,heroe,pirata,cohete,robot,laboratorio])]
def main():
    os.makedirs('project10',exist_ok=True)
    loc="<style>@font-face{font-family:Gabarito;src:url(file:///home/claude/nuevos/node_modules/@fontsource-variable/gabarito/files/gabarito-latin-wght-normal.woff2);font-weight:400 900}body{margin:0}</style>"
    for f,nm,ws in [(f,nm,lambda fs=fs:[q() for q in fs]) for f,nm,fs in T9]+[(f,nm,lambda L=L:[coco(k,n,fr,PC[k]) for k,n,fr in L]) for f,nm,L in CO]+[(m[0],m[1],lambda m=m:multi(*m[2:])) for m in M6]:
        try: s,h=bd(f,nm,ws())
        except Exception as e: print('FALLA',f,repr(e));continue
        open(f'k_{f}.html','w').write('<html><meta charset=utf-8>'+loc+'<body>'+re.search(r'</helmet>(.*?)</x-dc>',s,re.S).group(1));open(f'k_{f}.h','w').write(str(h));open(f'project10/{f}.dc.html','w').write(s);print(f,len(s))
if __name__=='__main__': main()
