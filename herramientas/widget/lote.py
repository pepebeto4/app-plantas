def lamp(h):
    h=h.replace('top:312px','top:286px');i=h.rindex('</div>');return h[:i]+t(29,364,pie('esp'),22,'#FFF6D8','text-shadow:0 0 14px #041318,0 0 6px #041318;',wt=600)+h[i:]
F6=[]
CC=[G1,G2,G3,G4,G1,G2,G3,G1,G4,G2,G3,G1]
ph1=dict(esp='Hidratado<br>y digno.<br>Por hoy.',mon='Echando<br>raíces.<br>Como tú.',pot='Crece<br>mientras<br>no miras.',peq='Pequeño,<br>pero<br>bebedor.',len='Ni sed<br>ni prisa.',are='De charca<br>en charca.')
ph2=dict(esp='Con el agua<br>al cuello.<br>Feliz.',mon='Bañera<br>llena.<br>Y yo.',pot='Flota.<br>Como tus<br>planes.',peq='Aquí se<br>hace pie.',len='Bebe poco.<br>Juzga<br>mucho.',are='Pensión<br>completa.')
F6.append(('VarEsqueje','Esqueje · frases · 6 plantas × 2 colores',[esq(k,AIR[i],ph1[k],f'{NAME[k]} · en {[4,6,5,9,4,3][i]} días',CC[i],i+3) for i,k in enumerate(['pot','esp','mon','len','are','peq'])]+[esq(k,AIR[6+i],ph2[k],f'{NAME[k]} · en {[3,5,8,4,3,6][i]} días',CC[i+3],i+13) for i,k in enumerate(['mon','are','len','pot','peq','esp'])]))
F6.append(('VarEsquejeTarde','Esqueje · con retraso',[esqs(k,HOT[i],n,'día tarde' if n=='1' else 'días tarde') for i,(k,n) in enumerate((('pot','2'),('esp','1'),('mon','3'),('len','5'),('are','2'),('peq','1')))]+[esqs(k,HOT[(i+6)%8],n,'día tarde' if n=='1' else 'días tarde') for i,(k,n) in enumerate((('are','4'),('mon','1'),('esp','3'),('peq','2'),('pot','1'),('len','2')))]))
F6.append(('VarJardin','Jardín · 6 plantas × 2 cielos',[jardin(i,DUSK[i],'HOY',i+2) for i in range(6)]+[jardin(i,DUSK[(i+3)%6],['1 día','2 días'][i%2],i+20) for i in range(6)]))
F6.append(('VarGota','Gota · 6 plantas × 2 colores',[gota(k,DROP[i],n,u,LIVE[i%4]) for i,(k,n,u) in enumerate((('esp','1','día queda'),('mon','2','días quedan'),('pot','HOY','toca regar'),('peq','1','día queda'),('len','2','días quedan'),('are','HOY','toca regar')))]+[gota(k,DROP[(i+6)%8],n,u,LIVE[(i+2)%4]) for i,(k,n,u) in enumerate((('len','HOY','toca regar'),('are','1','día queda'),('esp','2','días quedan'),('pot','1','día queda'),('mon','HOY','toca regar'),('peq','2','días quedan')))]))
F6.append(('VarEncima','Encima · 6 plantas × 2 colores',[encima(k,ON[i],'2',LIVE[i%2]) for i,k in enumerate(['peq','esp','mon','pot','len','are'])]+[encima(k,ON[(i+6)%8],'1',LIVE[(i+1)%4]) for i,k in enumerate(['are','len','pot','peq','esp','mon'])]))
F6.append(('VarReverencia','Reverencia · 6 plantas × 2 colores',[rever(k,MO[i],n) for i,(k,n) in enumerate((('esp','3'),('mon','2'),('pot','4'),('peq','1'),('len','6'),('are','3')))]+[rever(k,MO[(i+6)%8],n) for i,(k,n) in enumerate((('pot','2'),('are','1'),('len','3'),('esp','2'),('mon','5'),('peq','3')))]))
F6.append(('VarEntre','Entre hojas · 6 plantas × 2 colores',[entre(k,EN[i],'HOY',CC[i],CC[i+1][1:2]*2+CC[i+1][2:]) for i,k in enumerate(['len','esp','are','mon','pot','peq'])]+[entre(k,EN[[4,3,0,5,2,1][i]],'HOY',CC[i+2],CC[i][1:2]*2+CC[i][2:]) for i,k in enumerate(['are','len','peq','esp','mon','pot'])]))
F6.append(('VarTroquel','Troquel · hojas anchas × 3 colores',[troquel(k,TR[i],n,LIVE[i%2]) for i,(k,n) in enumerate((('mon','1'),('esp','2'),('pot','HOY'),('peq','1'),('esp','HOY'),('mon','2')))]+[troquel(k,TR[(i+6)%8],n,[G2,G2,G4,G1,G2,G3][i]) for i,(k,n) in enumerate((('pot','2'),('mon','HOY'),('peq','2'),('esp','1'),('pot','1'),('peq','HOY')))]))
F6.append(('VarUltima','Última gota · hojas anchas × 3 colores',[ultima(k,UL[i],LIVE[i%2]) for i,k in enumerate(['pot','esp','mon','peq','esp','mon'])]+[ultima(k,UL[(i+6)%8],LIVE[(i+1)%4]) for i,k in enumerate(['mon','pot','peq','pot','peq','esp'])]))
q1=dict(mon='Con estas vistas,<br>ni me muevo.',esp='Tomando el sol.<br>De lejos.',pot='Mi lado bueno<br>es todos.',peq='Colgado,<br>pero contento.',len='Ni parpadeo.',are='Esto ya es<br>Caribe.')
q2=dict(mon='Sin planes.<br>Un planazo.',esp='Hoy, cero<br>dramas.',pot='Aquí,<br>echando ramas.',peq='Chiquito<br>y con brillo.',len='Impasible<br>desde 2026.',are='Falta<br>el chiringuito.')
F6.append(('VarContraluz','Contraluz · 6 plantas × 2 cielos',[contra(k,SKY[i],q1[k]) for i,k in enumerate(['mon','esp','pot','are','len','peq'])]+[contra(k,SKY[(i+6)%8],q2[k],('#1C6F5C','#0A4038') if i%2 else ('#2B7A3E','#124A26')) for i,k in enumerate(['pot','len','are','peq','mon','esp'])]))
s1=dict(are='Ella posa.<br>Tú admiras.',mon='Sombra<br>con diseño.',esp='Hoy no<br>se desmaya.',pot='Se cuela<br>en todo.',peq='Sombra<br>de grande.',len='Te vigila.<br>De pie.')
s2=dict(are='Brisa<br>no incluida.',mon='Agujereada<br>y feliz.',esp='Flor de<br>un rato.',pot='Sin prisa,<br>con hoja.',peq='Poca maceta,<br>mucha cara.',len='Seria,<br>pero sana.')
F6.append(('VarSombra','Sombra · 6 plantas × 2 paredes',[sombra(k,WALL[i],s1[k],f'{NAME[k]} · en {[4,5,3,6,8,4][i]} días') for i,k in enumerate(['are','mon','esp','pot','len','peq'])]+[sombra(k,WALL[(i+6)%8],s2[k],f'{NAME[k]} · en {[3,9,4,5,6,3][i]} días') for i,k in enumerate(['esp','len','peq','are','mon','pot'])]))
D1=dict(len=('Un mes<br>sin verte.','Ni lo he<br>notado.'),esp=('Hoy no<br>me caigo.','Mañana,<br>veremos.'),mon=('Calada.','Y a la<br>moda.'),pot=('No pido<br>nada.','Raro.'),peq=('Subo.','Sin<br>prisa.'),are=('Mucha<br>pluma.','Poca<br>queja.'))
D2=dict(len=('Recta.','Tú, no<br>tanto.'),esp=('Estoy<br>divina.','Gracias<br>por nada.'),mon=('Soy<br>salvaje.','Se me<br>nota.'),pot=('Sobrevivo<br>a todo.','Hasta<br>a ti.'),peq=('Hoja<br>a hoja.','La balda<br>es mía.'),are=('Trópico.','Sin<br>avión.'))
F6.append(('VarDiagonal','Diagonal · 6 plantas × 2 colores',[diag(k,DI[i],*D1[k],CC[i]) for i,k in enumerate(['len','esp','mon','are','pot','peq'])]+[diag(k,DI[(i+6)%8],*D2[k],CC[i+2]) for i,k in enumerate(['pot','are','peq','len','esp','mon'])]))
c1=dict(pot='Crece<br>mientras<br>no miras.',peq='Poca cosa,<br>mucho<br>pelo.',mon='Aquí<br>mandan<br>ellas.',are='Siesta<br>bajo la<br>palmera.',len='Todas firmes.<br>Tú también.',esp='Ramo gratis.<br>De nada.')
c2=dict(pot='Se abre<br>el telón.<br>Fin.',peq='Vista<br>previa<br>de selva.',mon='Pasa,<br>pero no<br>riegues.',are='Todo<br>en orden.<br>Raro.',len='Reunión<br>de vecinas.',esp='Tres flores.<br>Cero quejas.')
F6.append(('VarCortina','Cortina · 6 plantas × 2 colores',[cortina(k,CO[i],c1[k],CC[i]) for i,k in enumerate(['pot','are','mon','peq','len','esp'])]+[cortina(k,CO[(i+6)%8],c2[k],CC[i+1]) for i,k in enumerate(['mon','peq','esp','pot','are','len'])]))
# solo una planta
def inj2(st,m,num=None,txt={}):
    h=inj(st).replace('color:#3B1B8F','color:#22085E');h=h.replace('font-family:Anybody,sans-serif;font-weight:900;font-stretch:125%','font-family:Gabarito,sans-serif;font-weight:900')
    h=re.sub(r'font-stretch:\d+%;?','',h)
    if num: h=re.sub(r'(<text [^>]*>)\d(</text>)',lambda z:z.group(1)+num+z.group(2),h)
    return rec(rec(h,m),txt)
LV={'#8BE86A':'#FFD968','#2E9E4C':'#D9982A','#0C4A2C':'#8A4A0E','#0E5A34':'#7A3E10'}
bgS=[('#FF6A45','#D4144B','#FFE3E0','#FFB3BE','#5C0B26','#FFD95A'),('#FFD04A','#F59A1C','#7A2BC2','#4E1590','#3A0F6B','#FFF0C0'),('#3F7BFF','#1E2FB0','#FFE27A','#FFC22E','#121C66','#FFE27A'),('#23A58C','#0B5E5E','#FFD9C2','#FF9E7A','#063A3A','#FFD0B0'),('#F58AB8','#C73A86','#FFF3C4','#FFD977','#5A0F3C','#FFF3C4'),('#6B4BD6','#33188E','#C9F56A','#8FD13F','#1F0C5C','#D8F56A')]
sed=[]
for i,(b1,b2,n1,n2,ink,bt) in enumerate(bgS):
    late=i in(2,4);num=['1','2','3','2','1','1'][i];lab=['día queda · Poto','días quedan · Poto','días tarde · Poto','días quedan · Poto peq.','día tarde · Poto peq.','día queda · Poto peq.'][i]
    m={'#FF6A45':b1,'#D4144B':b2,'#FFE3E0':n1,'#FFB3BE':n2,'#5C0B26':ink,'#FFD95A':bt}
    if late: m.update(LV)
    if i==1: m['#FFF1F3']='#3A0F6B'
    sed.append(inj2('sed',m,num,{'día queda · Poto':lab}))
bgC=[('#E4D8FF','#B094FA','#3B1B8F','#22085E'),('#FFF0B8','#FFC94A','#C2381E','#8E1C0E'),('#FFDCE6','#F99CB8','#1F6FA8','#0D4170'),('#CFF2E4','#7FD0B2','#D9447A','#9C1C4E'),('#FFDCC2','#FF9F78','#1E6E5C','#0A4438'),('#D6E6FF','#94B6F5','#F0642E','#BF3C10')]
cal=[]
PI=['Hasta el poto<br>pasa de ti.','Enredado,<br>pero bien.','Trepa más<br>que tú.','Pequeño<br>y escalador.','Se agarra<br>a lo que sea.','Sube solo.<br>Aprende.']
for i,(b1,b2,n1,n2) in enumerate(bgC):
    num='4364 53'.replace(' ','')[i];cal.append(inj2('calma',{'#E4D8FF':b1,'#B094FA':b2,'#3B1B8F':n1,'#22085E':n2},num,{'Hasta el poto<br>pasa de ti.':PI[i],'Poto · en 4 días':f'{"Poto" if i<3 else "Poto pequeño"} · en {num} días'}))
F6.append(('VarInjerto','Injerto · solo potos',sed+cal))
def g8(h): return re.sub(r"font-style:italic;?|font-family:'[^;\"]*;?",'',h).replace('font-weight:400','font-weight:800')
LA=[{},{'#0C2F3A':'#3A1650','#041318':'#16062A','#0F4B48':'#4A2470','#0A3638':'#331555','#1C6A60':'#6B3C98','#2C7A66':'#7A4BA8'},{'#0C2F3A':'#5A1A2E','#041318':'#240610','#0F4B48':'#1F5A44','#0A3638':'#143F30','#1C6A60':'#3A8A68','#2C7A66':'#4A9A74'},{'#0C2F3A':'#16306B','#041318':'#070F2E','#0F4B48':'#20488C','#0A3638':'#16356B','#1C6A60':'#3A6BB8','#2C7A66':'#4A7FC9'},{'#0C2F3A':'#23401A','#041318':'#0B1807','#0F4B48':'#3A6626','#0A3638':'#294B1A','#1C6A60':'#5C9440','#2C7A66':'#6BA64C'},{'#0C2F3A':'#6B3410','#041318':'#260E03','#0F4B48':'#3F6B2A','#0A3638':'#2A4C1B','#1C6A60':'#6E9E48','#2C7A66':'#7FAE55'}]
PL=['Luz propia.<br>Agua, la justa.','No molestar.<br>Estoy brillando.','Modo noche<br>activado.','Tres luces<br>y cero sed.','Se apaga sola.<br>Tú, tranquilo.','Encendida<br>y servida.']
F6.append(('VarLamparas','Lámparas · solo espatifilo',[lamp(rec(rec(f_lamparas(),m),{'Luz propia.<br>Agua, la justa.':PL[i]}).replace('line-height:1.02','font-weight:800;line-height:1.02')) for i,m in enumerate(LA)]))
AG=[{},{'#FFE3EC':'#FFF3B8','#FFB3CB':'#FFCE4A','#1FA06A':'#2B8C9A','#075B45':'#0B4256','#7FE0A0':'#8FE0E0','#064034':'#0B3A4A'},{'#FFE3EC':'#EDE4FF','#FFB3CB':'#BFA6F7','#1FA06A':'#5DB53C','#075B45':'#17632F','#7FE0A0':'#C9F08A','#064034':'#2A1660'},{'#FFE3EC':'#FFE2CC','#FFB3CB':'#FF9A6E','#1FA06A':'#3A9A78','#075B45':'#0E4A44','#7FE0A0':'#A9EBC8','#064034':'#5A1C08'},{'#FFE3EC':'#DDF3FF','#FFB3CB':'#8CC8F0','#1FA06A':'#8AB82E','#075B45':'#3F6B14','#7FE0A0':'#E2F59A','#064034':'#0E2F4A'},{'#FFE3EC':'#FFD6D0','#FFB3CB':'#F0705E','#1FA06A':'#2E7A4A','#075B45':'#0A3320','#7FE0A0':'#9FE0A8','#064034':'#4A0A0A'}]
PA=['Agujeros<br>de fábrica.<br>No la has roto.','Ventilación<br>de serie.','Vengo así<br>de casa.','Menos hoja,<br>más estilo.','Hoja con<br>ventanas.','Queso suizo,<br>pero planta.']
F6.append(('VarAgujeros','Agujeros · solo monstera',[rec(rec(aguj('calma'),m),{'Agujeros<br>de fábrica.<br>No la has roto.':PA[i],'en 5 días':f'en {[5,4,6,3,7,5][i]} días','top:92px':'top:%dpx'%(92 if i==0 else 104)}) for i,m in enumerate(AG)]))
FL_=[{},{'#1E7A4F':'#F7A1A8','#0A3D2B':'#C93A62'},{'#1E7A4F':'#8E74EA','#0A3D2B':'#33188E'},{'#1E7A4F':'#FFC23D','#0A3D2B':'#B85A0A'},{'#1E7A4F':'#2E86B0','#0A3D2B':'#0C3558'},{'#1E7A4F':'#F07A4A','#0A3D2B':'#8E2412'}]
PF=['Bandera<br>blanca.<br>Por ahora.','Paz.<br>De<br>momento.','Me rindo<br>otro día.','Blanco<br>y sin<br>dramas.','Tregua<br>firmada.','Hoy no<br>hay guerra.']
F6.append(('VarBandera','Bandera blanca · solo espatifilo',[rec(rec(g8(florw('calma')),m),{'Bandera<br>blanca.<br>Por ahora.':PF[i],'font-size:48px':'font-size:42px','font-size:27px':'font-size:23px','en 3 días':f'en {[3,4,5,3,6,4][i]} días','top:128px':'top:%dpx'%(132 if PF[i].count('<br>')==2 else 156)}) for i,m in enumerate(FL_)]))
TU=[{},{'#DDF0A6':'#FFE6B0','#9CD48A':'#FFB65C'},{'#DDF0A6':'#FFDCE6','#9CD48A':'#F896B4'},{'#DDF0A6':'#E6DBFF','#9CD48A':'#B79CF7'},{'#DDF0A6':'#CFF0EC','#9CD48A':'#7CCBC4'},{'#DDF0A6':'#FFD3BC','#9CD48A':'#F98A66'}]
PT=['Trepa<br>sola. Tú,<br>a lo tuyo.','Subiendo<br>sin<br>ascensor.','Va por<br>el sexto.','Aspira<br>a techo.','Escalada<br>libre.<br>Muy libre.','Sube como<br>el alquiler.']
IK=['#083D2C','#4A2206','#4A0A28','#26124F','#06363A','#4A1206']
F6.append(('VarTutor','Tutor · solo monstera',[rec(rec(tutor('calma'),{**m,'#083D2C':IK[i]}),{'Trepa<br>sola. Tú,<br>a lo tuyo.':PT[i],'font-size:47px':'font-size:36px','font-weight:900;line-height:.94':'font-weight:800;line-height:1','font-size:25px':'font-size:22px'}) for i,m in enumerate(TU)]))
GAf="Gabarito,system-ui,sans-serif;font-weight:800";PW=2580
def bd(f,title,ws):
    global FW,FH
    rows=(len(ws)+5)//6;FW,FH=PW,rows*410+(rows-1)*40+100
    s=board(f,title,lambda st:'\n'.join(uniq(w) for w in ws) if st=='sed' else '',GAf,'Gabarito:wght@400..900').replace('padding:40px 50px','padding:50px').replace('gap:40px;align-items:center','flex-wrap:wrap;gap:40px;align-content:flex-start')
    return s,FH
if __name__=='__main__':
    loc="<style>@font-face{font-family:Gabarito;src:url(file:///home/claude/nuevos/node_modules/@fontsource-variable/gabarito/files/gabarito-latin-wght-normal.woff2);font-weight:400 900}body{margin:0}</style>"
    cv=json.load(open('p2/canvas.json'));cv['pages']=[{'id':'exploracion','name':'Exploración'},{'id':'variantes','name':'Variantes'}];cv['launch']={'view':'canvas','page':'variantes'}
    y=0;tot=0
    for f,title,ws in F6:
        s,h=bd(f,title,ws);open(f'p4/{f}.dc.html','w').write(s);tot+=len(ws)
        open(f'v_{f}.html','w').write('<html><meta charset=utf-8>'+loc+'<body>'+re.search(r'</helmet>(.*?)</x-dc>',s,re.S).group(1));open(f'v_{f}.h','w').write(str(h))
        cv['boards'][f+'.dc.html']={'x':0,'y':y,'w':PW,'h':h,'title':title,'page':'variantes'};cv['order'].append(f+'.dc.html');y+=h+120
    json.dump(cv,open('p4/canvas.json','w'),ensure_ascii=False);print(tot,len(F6))
