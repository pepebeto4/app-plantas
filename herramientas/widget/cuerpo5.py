import colorsys
def hs(p,deg,sat=1.0):
    o=[]
    for c in p:
        r_,g_,b_=[int(c[i:i+2],16)/255 for i in(1,3,5)];h,l_,s=colorsys.rgb_to_hls(r_,g_,b_);H_=((h+deg/360)%1);cap=.58 if .13<H_<.47 else .66 if .47<=H_<.72 else .8;s2_=min(cap,s*sat) if l_<.85 else min(.8,s*sat);l2_=l_*.96 if .13<H_<.47 and l_>.5 else l_;r_,g_,b_=colorsys.hls_to_rgb(H_,l2_,s2_);o.append('#%02X%02X%02X'%tuple(round(v*255) for v in(r_,g_,b_)))
    return tuple(o)
D=lambda n:'día tarde' if n=='1' else 'días tarde'
# ===== nuevas ideas
PLN=[('#1B1554','#4A36A8','#FF9E7A','#E0567A','#FFF1D6'),('#0A3140','#1F7F86','#FFD36B','#EE9A2E','#F4FBE0'),('#4A0F3C','#B03A6E','#8FE0C4','#3BA08C','#FFE9F0'),('#0F2A5C','#3E78C9','#FFC2D6','#F0709C','#EEF5FF'),('#3A1408','#C2542A','#FFE39A','#E8AE3A','#FFEEDA'),('#123A24','#3F8F52','#D9C4FF','#9478E0','#F0FBDC')]
def planeta(k,p,phrase,c,seed):
    s1,s2,g1,g2,tx=p;random.seed(seed);d=lg('a',[(0,s1),(1,s2)])+lg('b',[(0,g1),(1,g2)])
    a=P(FULL,'url(#a)')+''.join(Ci(random.randint(8,372),random.randint(126,300),random.choice([1.6,2.2,3]),'#FFF',f'opacity="{random.choice([.5,.8])}"') for _ in range(26))
    sg=1 if seed%2 else -1;x=190+sg*0
    a+=Ci(190+sg*138,168,15,tx,'opacity=".9"')+Ci(190+sg*133,164,3.5,s2,'opacity=".5"')
    s=dict(esp=.86,mon=.95,pot=.98,peq=1.25,len=.88,are=.9)[k]
    a+=G(x,296,0,s,fig(k,c))+Ci(190,420,132,'url(#b)')
    d+='<clipPath id="c"><circle cx="190" cy="420" r="132"/></clipPath>'
    a+=f'<g clip-path="url(#c)">{El(92,356,15,8,g2,"opacity=\'.75\'")}{El(286,350,16,8,g2,"opacity=\'.75\'")}{El(160,308,16,6,g2,"opacity=\'.75\'")}{El(238,318,12,5,g2,"opacity=\'.75\'")}{El(300,392,18,8,g2,"opacity=\'.75\'")}{El(82,396,14,7,g2,"opacity=\'.75\'")}{Ci(250,452,140,"#000","opacity=\'.04\'")}</g>'
    return widget(d,a,tc(190,34,340,phrase,37,tx)+tc(190,338,220,pie(k,'<br>'),23,'#%02X%02X%02X'%tuple(int(int(s1[i:i+2],16)*.45) for i in(1,3,5)),wt=800),f'{NAME[k]} en su propio planeta')
RET=[('#E4574A','#B22F38','#FFD27A','#C98A2E','#FCE9C6','#FFF2DC'),('#2E7F86','#134B57','#F5C46A','#B87F28','#F9D9C2','#E9FAF4'),('#6A54C9','#3B2A8C','#FFD98A','#C78F35','#DDF3D8','#F3EDFF'),('#F2B23E','#D9861C','#8A3B2A','#5C2015','#FFF3D2','#4A1C08'),('#D9668E','#A33362','#FFE3A6','#D0A045','#D3ECF2','#FFEFF5'),('#3F8F5A','#1D5A38','#F7CF7E','#BB862F','#FBE0E4','#F0FCE4')]
def retrato(k,p,phrase,c):
    b1,b2,f1,f2,inn,tx=p;d=lg('a',[(0,b1),(1,b2)])+lg('f',[(0,f1),(1,f2)],(0,0,1,1))+'<clipPath id="c"><ellipse cx="190" cy="146" rx="98" ry="112"/></clipPath>'
    a=P(FULL,'url(#a)')+''.join(R(x,0,2,H,'#FFF',0,'opacity=".07"') for x in range(20,380,34))
    a+=El(196,158,122,136,'#000','opacity=".2"')+El(190,146,122,136,'url(#f)')+El(190,146,110,124,f2)+El(190,146,98,112,inn)
    s=dict(esp=.78,mon=.86,pot=.86,peq=1.15,len=.76,are=.84)[k]
    a+=f'<g clip-path="url(#c)">{R(80,216,220,60,f1,0,"opacity=\'.55\'")}{G(190,204,0,s,fig(k,c))}{pot(190,238,64,42,b1,f1,"#3A1408")}</g>'
    return widget(d,a,tc(190,306,350,phrase,35,tx),f'Retrato enmarcado de {NAME[k]}')
LAP=[('#6F7FA8','#39456E','#D5DBEA','#A3AECB','#2B3557','#FFE39A'),('#9A6A8E','#573552','#EAD9E4','#C2A3B8','#45263F','#FFD9C2'),('#6E9184','#37564B','#DCEAE0','#A9C4B6','#26423A','#F6EDA8'),('#C28A62','#7A4A2E','#F2E2D0','#D0B093','#552F1A','#FFE9B0'),('#5F8FA3','#2C5163','#DCEBF0','#A6C3CF','#1E3F4F','#FFD0A8'),('#A79A5A','#635A2A','#F1ECD2','#C9BF8E','#463F18','#FFE3D0')]
def lapida(k,p,n,phrase):
    b1,b2,s1,s2,ink,bt=p;d=lg('a',[(0,b1),(1,b2)])+lg('b',[(0,s1),(1,s2)]);a=P(FULL,'url(#a)')+Ci(320,62,30,'#FFF7DC','opacity=".85"')
    a+=P('M0 296C100 280 270 300 380 288V410H0Z',ink)
    a+=P('M36 306V130C36 62 82 30 136 30S236 62 236 130V306Z','#000','opacity=".18" transform="translate(9 5)"')+P('M36 306V130C36 62 82 30 136 30S236 62 236 130V306Z','url(#b)')+S('M52 300V132C52 76 90 47 136 47S220 76 220 132V300',ink,2.5,'opacity=".25"')
    s=dict(esp=.62,mon=.72,pot=.66,peq=1.05,len=.78,are=.95)[k]
    a+=G(306,306,0,s,wilt(k,DRY))+S('M30 306q6 -14 2 -22M42 306q0 -12 8 -18M226 306q4 -14 0 -22M240 306q0 -12 8 -18',ink,4)
    return widget(d,a,tc(136,54,180,n,112,ink,wt=900)+tc(136,164,180,D(n),25,ink)+tc(136,208,184,phrase,24,ink,wt=700)+B(22,322,336,66,bt,ink,29,'','Revivir '+('a la lengua' if k=='len' else ('al ' if k in('esp','pot','peq') else 'a la ')+NAME[k].lower())),f'Lápida: {n} {D(n)}')
# ===== avisos con guasa
def esqs2(k,p,n,phrase):
    h=esqs(k,p,n,D(n));old=t(29,224,NB[k],33 if k!='peq' else 30,p[4]);assert old in h
    return h.replace(old,t(29,226,phrase,23,p[4],wt=600)).replace('>Regada<',f'>{NAME[k]} · Regada<').replace('font-size:30px;font-weight:800;cursor','font-size:27px;font-weight:800;cursor')
def rever2(k,p,n,phrase):
    h=rever(k,p,n);old=t(29,176,NB[k],27,p[2],'opacity:.85;',wt=600);assert old in h
    return h.replace(old,t(29,180,phrase,23,p[2],'opacity:.9;',wt=600)).replace('>Regada<',f'>{NAME[k]} · Regada<').replace('font-size:30px;font-weight:800;cursor','font-size:27px;font-weight:800;cursor')
L4=lambda i:LIVE[i%4]
F6=[]
def fam(f,title,ws): F6.append((f,title,ws))
x=[('esp','El mundo<br>gira por mí.'),('mon','Un planeta<br>sin lunes.'),('pot','Colonizando.<br>Con calma.'),('peq','Mundo pequeño.<br>Ego normal.'),('len','Aquí mando yo.<br>Y fuera también.'),('are','Isla privada.<br>Alquiler cero.'),
('pot','Ni un vecino.<br>Qué paz.'),('are','Sin cobertura.<br>Perfecto.'),('esp','Gravedad: poca.<br>Drama: cero.'),('len','He echado<br>a los marcianos.'),('mon','Houston,<br>estoy regada.'),('peq','A años luz<br>de la sed.')]
fam('MasPlaneta','Planeta · nueva · 6 plantas × 2 colores',[planeta(k,PLN[i] if i<6 else hs(PLN[(i+2)%6],150),q,L4(i),i+2) for i,(k,q) in enumerate(x)])
x=[('len','Empleada<br>del mes.'),('esp','Primera actriz.<br>Y la última.'),('pot','Director<br>de crecimiento.'),('peq','Becario<br>con futuro.'),('mon','Arte moderno.<br>Con agujeros.'),('are','Jefa de relax.<br>Turno completo.'),
('esp','Su Alteza,<br>la bien regada.'),('len','La suegra.<br>Con cariño.'),('are','Marquesa<br>del cuarto.'),('mon','Se busca.<br>Por guapa.'),('peq','Miniatura.<br>Precio alto.'),('pot','Óleo sobre poto.<br>Sin firmar.')]
fam('MasRetrato','Retrato · nueva · 6 plantas × 2 colores',[retrato(k,RET[i] if i<6 else (hs(RET[(i+1)%6][:2],200)+RET[(i+1)%6][2:5]+('#FFF6E4',)),q,L4(i)) for i,(k,q) in enumerate(x)])
x=[('pot','2','Dijo «mañana<br>la riego».'),('esp','3','Esta vez<br>no actuaba.'),('mon','4','Trepó. Esperó.<br>Se cansó.'),('len','9','Y mira que<br>aguantaba.'),('are','3','Quería playa.<br>Tuvo desierto.'),('peq','1','Tan joven.<br>Tan seco.'),
('mon','2','Más agujeros<br>que riegos.'),('peq','5','Nadie miró<br>la balda.'),('are','1','Casi palmera.<br>Casi palma.'),('pot','6','Sobrevivía<br>a todo. Casi.'),('len','7','Ni ella pudo<br>contigo.'),('esp','2','Último acto.<br>Sin bises.')]
fam('MasLapida','Lápida · nueva · con retraso',[lapida(k,LAP[i] if i<6 else hs(LAP[(i+3)%6][:5],70)+(LAP[(i+3)%6][5],),n,q) for i,(k,n,q) in enumerate(x)])
x=[('are','2','El oasis<br>era mentira.'),('pot','3','Sobrevivo.<br>Por rencor.'),('esp','1','Me desmayo<br>en 3, 2…'),('mon','4','Hay más agua<br>en Marte.'),('peq','2','Soy pequeño,<br>no invisible.'),('len','5','Te lo dije.<br>Bajito.'),
('mon','1','Un vasito,<br>si eso.'),('len','8','Hasta yo<br>tengo sed.'),('peq','1','Glu, glu.<br>Ojalá.'),('are','4','Se acabó<br>el Caribe.'),('esp','2','¿Y mi<br>ambulancia?'),('pot','1','Floto.<br>De pena.')]
fam('MasEsquejeTarde','Esqueje con retraso · con guasa',[esqs2(k,hs(HOT[i%8],[-14,22][i//6]),n,q) for i,(k,n,q) in enumerate(x)])
x=[('are','3','De palmera<br>a escoba.'),('mon','2','Ya me riego<br>yo, si eso.'),('esp','1','Tranquilo,<br>no hay prisa.'),('len','6','Y yo era<br>la dura.'),('pot','2','Todo bien.<br>Todo fatal.'),('peq','4','¿Hola?<br>¿Alguien?'),
('peq','1','Con un chupito<br>me apaño.'),('pot','5','Dejo mis hojas<br>a otro.'),('len','3','Apunta<br>la fecha.'),('mon','3','Agujeros<br>y disgustos.'),('are','2','Ya solo<br>barro.'),('esp','4','Mándame flores.<br>Qué ironía.')]
fam('MasReverencia','Reverencia · con guasa',[rever2(k,hs(MO[i%8],[35,75][i//6],1.35),n,q) for i,(k,n,q) in enumerate(x)])
x=[('pot','Vivo<br>del<br>cuento.',4),('esp','Drama<br>aplazado.',3),('mon','Raíces sí.<br>Ataduras<br>no.',5),('are','Aquí<br>nadie<br>ficha.',4),('len','Hidratada.<br>Y con<br>opinión.',9),('peq','Bajito.<br>No corto.',3),
('mon','Piso con<br>piscina.<br>Sin fianza.',6),('len','He visto<br>rocas más<br>blandas.',8),('pot','Esfuerzo:<br>cero.<br>Hojas: mil.',5),('peq','Ya<br>merendé.',4),('esp','Hoy me<br>porto<br>bien.',4),('are','Estrés:<br>no me<br>suena.',3)]
fam('MasEsqueje','Esqueje · frases con guasa',[esq(k,hs(AIR[i],[28,-32][i//6]),q,f'{NAME[k]} · en {n} días',L4(i+1),i+30) for i,(k,q,n) in enumerate(x)])
x=[('esp','Cinco minutos<br>y me levanto.'),('mon','Morena<br>sin crema.'),('len','No sonrío<br>en las fotos.'),('pot','Hago fotosíntesis.<br>¿Y tú?'),('are','Modo avión:<br>playa.'),('peq','Pequeño, pero<br>tapo el sol.'),
('are','Postal<br>sin enviar.'),('peq','Mi perfil bueno<br>es colgando.'),('esp','Guapa de lejos.<br>De cerca, más.'),('mon','El filtro<br>lo pongo yo.'),('pot','Trabajo al sol.<br>Literalmente.'),('len','Posado robado.<br>Autorizado.')]
fam('MasContraluz','Contraluz · frases con guasa',[contra(k,hs(SKY[i%8],[-20,40][i//6]),q,('#1C6F5C','#0A4038') if i%2 else ('#167047','#0C4A32')) for i,(k,q) in enumerate(x)])
x=[('len','Mala sombra.<br>Buena planta.',9),('are','Se me ve<br>el plumero.',4),('pot','No soy yo.<br>Es mi sombra.',5),('mon','Misterio<br>con huecos.',6),('peq','De lejos<br>impongo.',3),('esp','Drama,<br>pero sutil.',3),
('pot','Ocupo poco.<br>De momento.',4),('esp','Famosa<br>en esta pared.',5),('are','Medio Caribe<br>en tu cuarto.',3),('len','Vigilancia<br>24 horas.',7),('mon','Cine mudo.<br>Gran reparto.',4),('peq','Proyecto<br>a lo grande.',6)]
fam('MasSombra','Sombra · frases con guasa',[sombra(k,hs(WALL[i%8],[30,-38][i//6],1.1),q,f'{NAME[k]} · en {n} días') for i,(k,q,n) in enumerate(x)])
x=[('len','Firme.','Tú, a<br>ratos.'),('esp','Viva.','Sor-<br>presa.'),('mon','Rota no.','Cara.'),('are','Peinada.','Más<br>o menos.'),('pot','Fácil.','No como<br>el lunes.'),('peq','Mini.','Pero con<br>carácter.'),
('are','Relax.','Del caro.'),('pot','Crezco.','Tú<br>verás.'),('peq','Ya llego.','Al techo.'),('esp','Dramas<br>hoy: 0.','Récord.'),('len','Suegra.','Pero<br>maja.'),('mon','Trepa.','En buen<br>plan.')]
x[1]=('esp','Sigo<br>viva.','Quién lo<br>diría.')
fam('MasDiagonal','Diagonal · frases con guasa',[diag(k,hs(DI[i%8],[-28,34][i//6]),q1_,q2_,L4(i)) for i,(k,q1_,q2_) in enumerate(x)])
x=[('mon','Selva.<br>Con wifi.'),('pot','Pelazo<br>natural.<br>Envidia.'),('len','Junta<br>de suegras.'),('are','Cerrado<br>por<br>siesta.'),('esp','Boda no.<br>Flores sí.'),('peq','Flequillo<br>nuevo.'),
('esp','Coro de divas.<br>Todas solistas.'),('len','Comité<br>de bienvenida.'),('peq','Necesito<br>un corte.<br>Mentira.'),('mon','Zona<br>VIP.<br>Tú no.'),('are','Cóctel<br>no<br>incluido.'),('pot','Pase sin<br>llamar.<br>Ni regar.')]
fam('MasCortina','Cortina · frases con guasa',[cortina(k,hs(CO[i%8],[24,-34][i//6]),q,L4(i)) for i,(k,q) in enumerate(x)])
bg2=[('#FFE3D6','#FFA58C','#7A2BC2','#431577'),('#D8F0FF','#8FC6F2','#C92A5C','#7E0F36'),('#F1F6B8','#C7DE62','#2450B8','#122B70'),('#F0D9FF','#CC9BF2','#0F7A6C','#07463E'),('#FFE9B8','#FFBE4A','#1D7F9C','#0B4560'),('#D4F5DF','#84D6A6','#B8391E','#6E1B0B')]
PI2=['Lía,<br>pero con estilo.','Escala<br>sin arnés.','Abrazo<br>no solicitado.','Raíces, pocas.<br>Morro, mucho.','Se enreda<br>más que tú.','Cuenta atrás.<br>Sin nervios.']
fam('MasInjerto','Injerto · solo potos · frases con guasa',[inj2('calma',{'#E4D8FF':b1,'#B094FA':b2,'#3B1B8F':n1,'#22085E':n2},n,{'Hasta el poto<br>pasa de ti.':PI2[i],'Poto · en 4 días':f'{"Poto" if i<3 else "Poto pequeño"} · en {n} días'}) for i,((b1,b2,n1,n2),n) in enumerate(zip(bg2,'356435'))])
def hsm(m,deg,keep=()): return m
def shift_html(h,deg,keep):
    return re.sub(r'#[0-9A-Fa-f]{6}',lambda m:m.group(0) if m.group(0).upper() in keep else hs((m.group(0),),deg)[0],h)
KW={'#FFFBEA','#F6E7B8','#F5B83B','#D9931C','#FFF2C2','#FFE59A','#FFF6D8','#FFFFFF','#000000'}
PL2=['Luz tenue.<br>Ego no tanto.','Apaga el móvil.<br>Mírame a mí.','Ilumino más<br>que tus ideas.','Ambiente chill.<br>Riego, luego.','Estrella.<br>De salón.','Turno de noche.<br>Sin plus.']
fam('MasLamparas','Lámparas · solo espatifilo · frases con guasa',[lamp(rec(shift_html(f_lamparas(),dg,KW),{'Luz propia.<br>Agua, la justa.':PL2[i]}).replace('line-height:1.02','font-weight:800;line-height:1.02')) for i,dg in enumerate((-22,-48,18,40,62,84))])
PA2=['Transparencia<br>total.','Falta hoja.<br>Sobra clase.','Por aquí se va<br>la culpa.','Rota no.<br>De temporada.','Aquí cabía<br>una excusa.','Vistas<br>al interior.']
AG2=[('#FFF0D0','#FFC070','#2F9E7A','#0A4F44','#9FEBC6','#4A2406'),('#E2FBE8','#98E0B0','#6B8F1E','#2F4F0A','#DDF08A','#1C3A0A'),('#FFDDF2','#F596D2','#2A8F5E','#0B4A36','#9FE8B4','#4A0A3A'),('#E0E8FF','#9FB6F7','#4FA83A','#175A28','#C6F090','#122A6B'),('#FFF7C2','#F2DC4E','#1E8C7E','#07474A','#8FE8D8','#3E3204'),('#FFE0D6','#FF9C86','#7FA62A','#34580E','#E0F59A','#5A160A')]
fam('MasAgujeros','Agujeros · solo monstera · frases con guasa',[rec(rec(aguj('calma'),dict(zip(('#FFE3EC','#FFB3CB','#1FA06A','#075B45','#7FE0A0','#064034'),AG2[i]))),{'Agujeros<br>de fábrica.<br>No la has roto.':PA2[i],'en 5 días':f'en {[3,6,4,5,7,4][i]} días','top:92px':'top:104px'}) for i in range(6)])
PF2=['Alto<br>el fuego.<br>Y el riego.','Vengo<br>en son<br>de paz.','Blanca.<br>Y sin lejía.','Negociable:<br>nada.','Paz mundial.<br>O casi.','Firmo<br>donde<br>sea.']
BF2=[('#D94F7A','#7A1240'),('#3E9FA8','#0D4854'),('#B65FD0','#561A72'),('#5C7FE0','#1E3288'),('#E89A2E','#8A4306'),('#7FA83A','#2F5010')]
fam('MasBandera','Bandera blanca · solo espatifilo · frases con guasa',[rec(rec(g8(florw('calma')),{'#1E7A4F':BF2[i][0],'#0A3D2B':BF2[i][1]}),{'Bandera<br>blanca.<br>Por ahora.':PF2[i],'font-size:48px':'font-size:40px','font-size:27px':'font-size:23px','en 3 días':f'en {[5,3,4,6,3,5][i]} días','top:128px':'top:%dpx'%(134 if PF2[i].count('<br>')==2 else 158)}) for i in range(6)])
PT2=['Ascenso<br>sin jefe.','Alpinista<br>de salón.','Busco ático<br>con luz.','Sin vértigo<br>ni culpa.','Trepa.<br>Con todas<br>las letras.','Más alta<br>que ayer.<br>Y lo sabe.']
TU2=[('#FFE0D0','#FFA98A','#5A1C08'),('#FFF3B0','#F2D24E','#3E2F04'),('#DCEBFF','#9FC2F5','#12305E'),('#F3DBFF','#CF9BF0','#3E1259'),('#D8F7DC','#8FDCA0','#0B4020'),('#FFD9E8','#FF9CC0','#5A0A34')]
fam('MasTutor','Tutor · solo monstera · frases con guasa',[rec(rec(tutor('calma'),{'#DDF0A6':TU2[i][0],'#9CD48A':TU2[i][1],'#083D2C':TU2[i][2]}),{'Trepa<br>sola. Tú,<br>a lo tuyo.':PT2[i],'font-size:47px':'font-size:35px','font-weight:900;line-height:.94':'font-weight:800;line-height:1','font-size:25px':'font-size:22px'}) for i in range(6)])
def main():
    loc="<style>@font-face{font-family:Gabarito;src:url(file:///home/claude/nuevos/node_modules/@fontsource-variable/gabarito/files/gabarito-latin-wght-normal.woff2);font-weight:400 900}body{margin:0}</style>"
    cv=json.load(open('live_canvas.json'));cv['pages']=[p for p in cv['pages'] if p['id']!='guasa']+[{'id':'guasa','name':'Más, con guasa'}];cv['launch']={'view':'canvas','page':'guasa'};y=0;tot=0
    for f,title,ws in F6:
        s,h=bd(f,title,ws);open(f'p5/{f}.dc.html','w').write(s);tot+=len(ws)
        open(f'v_{f}.html','w').write('<html><meta charset=utf-8>'+loc+'<body>'+re.search(r'</helmet>(.*?)</x-dc>',s,re.S).group(1));open(f'v_{f}.h','w').write(str(h))
        cv['boards'][f+'.dc.html']={'x':0,'y':y,'w':PW,'h':h,'title':title,'page':'guasa'};cv['order'].append(f+'.dc.html');y+=h+120
    json.dump(cv,open('p5/canvas.json','w'),ensure_ascii=False);print(tot,len(F6))
main()
