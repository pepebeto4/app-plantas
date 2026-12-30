import re,json,os,sys,math,random,html as H_
g4=open('gen4.py').read();lib5=open('cuerpo5_lib.py').read();c6=open('cuerpo6.py').read();lote=open('lote.py').read()
def rp(s,a,b,n=1):
    assert s.count(a)==n,(s.count(a),a[:90]);return s.replace(a,b)
# --- días más visibles que en el lienzo
g4=rp(g4,"t(29,362,foot,23,rt,wt=600)","t(29,357,foot,27,ln,wt=800)")
g4=rp(g4,"t(28,356-39*(phrase.count('<br>')+1),phrase,38,'#FFF7DF')+t(29,364,pie(k),22,'#FFF7DF',wt=600)","t(28,350-39*(phrase.count('<br>')+1),phrase,38,'#FFF7DF')+t(29,358,pie(k),27,'#FFF7DF',wt=800)")
g4=rp(g4,"t(178,360-34*(b1.count('<br>')+1),b1,33,lt,'text-align:right;',172)+t(100,366,pie(k),20,lt,'text-align:right;',250,wt=600)","t(178,354-34*(b1.count('<br>')+1),b1,33,lt,'text-align:right;',172)+t(50,360,pie(k),24,lt,'text-align:right;',300,wt=800)")
g4=rp(g4,"foot,22,ink,wt=600),f'Sombra","foot,27,ink,wt=800),f'Sombra")
g4=rp(g4,"tc(192 if k!='esp' else 190,cy+n_*fz*1.02+9,200 if cy>100 else 320,pie(k,'<br>' if cy>100 else ' · '),21,ink,wt=600)","(tc(192,cy+n_*fz*1.02+8,200,NAME[k],22,ink,wt=700)+tc(192,cy+n_*fz*1.02+31,200,'en 5 días',29,ink,wt=900) if cy>100 else tc(190,cy+n_*fz*1.02+8,320,pie(k),27,ink))")
lib5=rp(lib5,"tc(190,338,220,pie(k,'<br>'),23,","tc(190,356,220,'en 5 días',31,'#%02X%02X%02X'%tuple(int(int(s1[i:i+2],16)*.45) for i in(1,3,5)),wt=900)+tc(190,331,220,NAME[k],23,")
lote=rp(lote,"h.replace('top:312px','top:286px')","h.replace('top:312px','top:281px')");lote=rp(lote,"t(29,364,pie('esp'),22,'#FFF6D8','text-shadow:0 0 14px #041318,0 0 6px #041318;',wt=600)","t(29,358,pie('esp'),27,'#FFF6D8',wt=800)")
c6=rp(c6,"t(29,364,f'{NAME[k]} · en {n} días',22,p[3],wt=700)","t(29,361,f'{NAME[k]} · en {n} días',27,p[3],wt=800)")
c6=rp(c6,"t(29,362,f'{NAME[k]} · en {n} días',22,p[0],wt=700)","t(29,358,f'{NAME[k]} · en {n} días',27,p[0],wt=800)")
c6=rp(c6,"    raise ValueError","""    for yy in range(int(D['y0'])+(150 if D.get('n')=='5' else 78),int(D['y0'])+30,-4):   # 2, 3 y 5: curva abierta por la izquierda
        g=sorted(getattr(D['p'].intersection(LineString([(0,yy),(380,yy)])),'geoms',[D['p'].intersection(LineString([(0,yy),(380,yy)]))]),key=lambda q:q.bounds[0])
        if g[-1].bounds[0]-D['x0']>44: return g[-1].bounds[0]-20,yy
    raise ValueError""")
c6=rp(c6,"return dict(d=d,p=P_","return dict(n=n,d=d,p=P_")
c6=rp(c6,'((-96,62,54),(98,66,-54),(-52,106,60),(56,112,-60),(-10,92,14))','((-104,70,56),(106,74,-56),(-78,24,34),(80,26,-34),(-46,58,34),(50,62,-34))');c6=rp(c6,'y+dy,bd,30,13,.1,4)','y+dy,bd,30 if i<4 else 17,13,.1,4)')
pre_t=g4;g4=rp(g4,'mon=258).get(k,282)','mon=258).get(k,290)')
# --- marcas de capa: lo que sigue a «n» va en la capa n (0 = fondo; b = fondo y además la capa actual)
g4=rp(g4,"a+=potted(k,px_,top,s,c,w=60,h=38)","a+='«1»'+G(px_,top-38*.92,0,s,fig(k,c))+'«2»'+pot(px_,top,60,38,'#FFF3DC','#FFFFFF','#9A8C74')")
g4=rp(g4,'<g opacity=".68" filter="url(#f)">{fg}</g>','«1»<g opacity=".68" filter="url(#f)">{fg}</g>')
c6=rp(c6,"+G(tx_,D['y0']+16,0,s,fig(k,c))+NUM_(D)","+'«1»'+G(tx_,D['y0']+16,0,s,fig(k,c))+'«2»'+NUM_(D)")
c6=rp(c6,"+G(D['x0']-22,g+6,-8,s,fig(k,cd))+G(D['x1']+24,g+6,8,s*1.08,fig(k,cd))+NUM_(D)","+'«1»'+G(D['x0']-22,g+6,-8,s,fig(k,cd))+'«2»'+G(D['x1']+24,g+6,8,s*1.08,fig(k,cd))+'«3»'+NUM_(D)")
c6=rp(c6,"    a+=P(f'M0 {g}C90 {g-8} 250 {g+7} {W} {g-3}V{H}H0Z',ink)","    a+='«b»'+P(f'M0 {g}C90 {g-8} 250 {g+7} {W} {g-3}V{H}H0Z',ink)")
c6=rp(c6,"""a=P(FULL,'url(#a)')+back+f'<g transform="rotate({rot} 190 177)">""","""a=P(FULL,'url(#a)')+'«1»'+back+f'<g transform="rotate({rot} 190 177)">""")
c6=rp(c6,"        a+=NUM_(D)+''.join(palm(c[i%2]","        a+='«2»'+NUM_(D)+'«3»'+''.join(palm(c[i%2]")
c6=rp(c6,"        a+=G(tx_-4,y+6,-112,1.25,snake(*c),.95)+G(tx_+4,y+6,108,1.3,snake(*c),.95)+NUM_(D)+","        a+='«1»'+G(tx_-4,y+6,-112,1.25,snake(*c),.95)+G(tx_+4,y+6,108,1.3,snake(*c),.95)+'«2»'+NUM_(D)+'«3»'+")
c6=rp(c6,"        a+=S(f'M{tx_} {y}C{tx_-20} {y-54}","        a+='«1»'+S(f'M{tx_} {y}C{tx_-20} {y-54}");c6=rp(c6,"{tx_+102} {y+54}',st_,5)+NUM_(D)","{tx_+102} {y+54}',st_,5)+'«2»'+NUM_(D)+'«3»'")
REC=[];DEP=[0]
ns={'__name__':'base','__builtins__':__builtins__}
def wrap(*names):
    for nm in names:
        f=ns[nm]
        def g(*a,_f=f,_n=nm):
            if DEP[0]==0: REC.append((_n,a))
            DEP[0]+=1
            try: return _f(*a)
            finally: DEP[0]-=1
        ns[nm]=g
ns['wrap']=wrap
pre,post=g4.split("exec(open('lote.py').read())")
exec(compile(pre,'g4','exec'),ns);wrap('esq','esqs','gota','encima','rever','contra','sombra','jardin','entre','troquel','ultima','diag','cortina')
exec(compile(lote+post,'lote','exec'),ns);FV=list(ns['F6'])
lib5=rp(lib5,"L4=lambda i:LIVE[i%4]","wrap('planeta','retrato','lapida','esqs2','rever2')\nL4=lambda i:LIVE[i%4]")
exec(compile(lib5,'lib5','exec'),ns);FM=list(ns['F6'])
i=c6.index("C3=lambda i");exec(compile(c6[:i],'c6','exec'),ns)
NAME=ns['NAME'];KS=ns['KS'];CL,HT,LT,LIVE=ns['CL'],ns['HT'],ns['LT'],ns['LIVE']
# ---------- textos
def css(st): return dict((a.strip(),b.strip()) for a,b in (x.split(':',1) for x in st.split(';') if ':' in x))
def plant(s):
    s=re.sub(r'\ben \d+ días\b','{en}',s)
    if re.fullmatch(r'\d+',s): return '{n}'
    if re.fullmatch(r'\d+ días?',s): return '{dias}'
    s=re.sub(r'^días? tarde','{tarde}',s);s=re.sub(r'^días?<br>quedan?','{quedabr}',s);return re.sub(r'^días? quedan?','{queda}',s)
def partes(h):
    h=h.replace('>toca poto pequeño<','>toca poto<br>pequeño<')
    i=h.index('<svg');j=h.index('</svg>')+6;svg=h[i:j];rest=h[j:];its=[];bot=None
    for m in re.finditer(r'<(div|button)([^>]*?)style="([^"]*)"[^>]*>(.*?)</\1>',rest,re.S):
        c=css(m.group(3));px=lambda k,d=0:float(c.get(k,str(d)).replace('px',''))
        if m.group(1)=='button': bot=[px('left'),px('top'),px('width'),px('height'),c['background'],c['color'],px('font-size'),m.group(4).split('>')[-1] or m.group(4)];continue
        ls=c.get('letter-spacing','0');ls=float(ls.replace('em','')) if 'em' in ls else 0
        its.append([px('left'),px('top'),px('width',0),{'center':1,'right':2}.get(c.get('text-align'),0),px('font-size'),int(c.get('font-weight',800)),c['color'].upper(),ls,float(c.get('line-height',1)),plant(m.group(4))])
    return svg,its,bot
VAR=[] # dict(d=diseño,k=planta,lo,hi,svg,capas=[ [its,bot] ...])
def add(dis,k,lo,hi,hs):
    ps=[partes(x) for x in hs];assert all(p[1] or p[2] for p in ps);VAR.append(dict(d=dis,k=k,lo=lo,hi=hi,svg=ps[0][0],capas=[[p[1],p[2]] for p in ps]))
FIN=99;R=lambda n,*a:ns[n](*a)
IDX=dict(esq=(0,2),contra=(0,2),sombra=(0,2),cortina=(0,2),planeta=(0,2),esqs2=(0,3),rever2=(0,3),lapida=(0,3))
pool={}
for n,a in REC:
    if n in IDX: pool.setdefault((n,a[0]),[]).append(a[IDX[n][1]])
    if n=='diag': pool.setdefault((n,a[0]),[]).append((a[2],a[3]))
DEP[0]=1
def con(a,i,v): a=list(a);a[i]=v;return a
for n,a in REC:
    if n in('esq','contra','sombra','cortina','planeta'): add(n,a[0],3,FIN,[R(n,*con(a,2,f)) for f in pool[n,a[0]]])
    elif n=='diag': add(n,a[0],3,FIN,[R(n,a[0],a[1],f[0],f[1],a[4]) for f in pool[n,a[0]]])
    elif n in('esqs2','rever2','lapida'): add({'esqs2':'esqs','rever2':'rever'}.get(n,n),a[0],-FIN,-1,[R(n,*con(a,3,f)) for f in pool[n,a[0]]])
    elif n in('esqs','rever'): add(n,a[0],-FIN,-1,[R(n+'2',a[0],a[1],a[2],f) for f in pool[n+'2',a[0]]])
    elif n=='jardin':
        k=KS[a[0]];
        for lo,hi,b in((0,0,'HOY'),(1,2,'2 días')): add(n,k,lo,hi,[R(n,*con(a,2,b))])
    elif n=='gota':
        for lo,hi,x,u in((0,0,'HOY','toca regar'),(1,2,'2','días quedan')): add(n,a[0],lo,hi,[R(n,a[0],a[1],x,u,a[4])])
    elif n in('entre','ultima'): add(n,a[0],0,0,[R(n,*a)])
    elif n in('encima','troquel'):
        d0={'1':1,'2':2,'HOY':0}
        for x in(('1','2') if n=='encima' else ('1','2','HOY')):
            add(n,a[0],d0[x],d0[x],[R(n,*con(a,2,x))])
# encima/troquel repiten planta: se quedan dos colores por planta (ya vienen así)
def lista(F,f): return next(w for a,_,w in F if a==f)
def cambia(h,viejo,nuevo): assert viejo in h,viejo;return h.replace(viejo,nuevo)
for dis,k,fv,fm,pv,pm in(('lamp','esp','VarLamparas','MasLamparas',ns['PL'],ns['PL2']),('aguj','mon','VarAgujeros','MasAgujeros',ns['PA'],ns['PA2']),('bandera','esp','VarBandera','MasBandera',ns['PF'],ns['PF2']),('tutor','mon','VarTutor','MasTutor',ns['PT'],ns['PT2'])):
    todo=list(zip(lista(FV,fv)+lista(FM,fm),pv+pm))
    for h,f in todo:
        if dis=='aguj': h=re.sub(r'(top:)\d+(px[^"]*?font-size:)22(px[^"]*?)font-weight:600','\\g<1>188\\g<2>29\\g<3>font-weight:900',h)
        if dis=='bandera': h,nn=re.subn(r'top:280px([^"]*?)font-size:23px;',r'top:270px\1font-size:32px;font-weight:900;',h);assert nn==1
        if dis=='tutor':
            m=re.search(r'<div style="([^"]*)">Monstera · en 6 días</div>',h);c=css(m.group(1))['color'];h=h.replace(m.group(0),ns['t'](28,326,'Monstera',23,c,wt=700)+ns['t'](28,350,'en 6 días',31,c,wt=900))
        igual=[g for _,g in todo if g.count('<br>')==f.count('<br>')]
        add(dis,k,3,FIN,[cambia(h,f,g) for g in igual])
# ---------- cifras grandes: un dibujo por planta y número
NF={3:["Tres días.<br>Sin agobios.","Faltan tres.<br>Tranquilidad."],4:["Cuatro días.<br>Vete al cine.","Cuatro días<br>de hamaca."],5:["Cinco días<br>de tregua.","Cinco.<br>Choca esa hoja."],6:["Seis días.<br>Haz tu vida.","Seis días.<br>Ni me busques."],7:["Siete días.<br>Ni me inmuto.","Una semana<br>sin ti. Bien."],8:["Ocho días.<br>Qué pesado.","Ocho días.<br>Disfruta."],9:["Nueve días.<br>Porque insistes.","Nueve días.<br>Olvídame."]}
DF=dict(brota=["De aquí<br>no me mueves.","Maceta<br>de diseño.","Sombrero<br>nuevo."],plantado=["Cuenta atrás<br>con raíces.","Lo tengo<br>apuntado.","Día a día.<br>Hoja a hoja."],ojal=["Por el ojo<br>de la aguja.","Atajo<br>encontrado.","Con permiso.<br>O sin él.","Se cuela<br>sin entrada.","Quepo.<br>Por poco."],frondoso=["Muchas hojas.<br>Pocas prisas.","Despeinado<br>a propósito.","Ecológico<br>y orgulloso.","Selva<br>con cifra."],espiral=["Lo tengo<br>atado.","Tres vueltas<br>y sin marearme.","No suelto<br>prenda."],columpio=["Se mece.<br>No se riega.","Que no cunda<br>el pánico.","Días colgados.<br>Como tú."])
RF=["Yo también sé contar.","Cada día, más drama.","El número crece. Yo no.","Bonita cifra. Riega.","Récord personal. Tuyo.","Suma y sigue.","Me pesa hasta el número.","Vas sumando. Yo, restando.","Un día más y escribo.","Cuenta conmigo. O no.","Esto no es un adorno.","Me agarro a lo que hay."]
q=0
for di,dis in enumerate(('brota','plantado','ojal','frondoso','espiral','columpio')):
    kk={'espiral':['pot','peq','mon'],'columpio':['pot','peq']}.get(dis,KS)
    for ki,k in enumerate(kk):
        for n in range(1,10):
            if n<3 and dis in('ojal','frondoso','columpio'): continue
            if dis=='ojal' and n==7: continue
            q+=1;pal=(CL[[1,2,8,5,10,4,9,7,3][(n+ki)%9]] if dis=='frondoso' else CL[(n*5+ki*2+di*3)%12]) if n>2 else HT[(n+ki+di)%6];c=LIVE[(n+ki)%4]
            ex=dict(plantado=(n,),frondoso=(n+5,),espiral=(1 if (n+ki)%2 else -1,),columpio=([-6,5,-4,6][n%4],)).get(dis,())
            fr=(NF[n]+DF[dis]+(["Visto tumbado,<br>infinito."] if n==8 else [])) if n>2 else [0]
            try: add(dis,k,n,n,[ns[dis](k,str(n),pal,c,f,*ex) for f in fr])
            except ValueError: print('sin hueco',dis,k,n)
for ki,k in enumerate(KS):
    for n in range(1,10): add('rendida',k,-n,-n,[ns['rendida'](k,str(n),(LT if (n+ki)%2 else HT)[(n+ki*2)%6],RF[(n*3+ki*5+j*4)%12]) for j in range(3)])
bgT=[tuple(x) for x in ns['bgC']+ns['bg2']];PI=ns['PI']+ns['PI2'];PIp=[f for f in PI if 'poto' not in f and 'Pequeño' not in f and 'Cuenta' not in f];inj2=ns['inj2'];bgS=ns['bgS'];LV=ns['LV']
def pieinj(h): 
    m=re.search(r'<div style="([^"]*)">([^<]* · en \d+ días)</div>',h);c=css(m.group(1))['color'];return h.replace(m.group(0),ns['t'](29,364,m.group(2),26,c,wt=800)).replace('top:296px','top:290px')
for ki,k in enumerate(('pot','peq')):
    for n in range(1,10):
        if n>2:
            b1,b2,n1,n2=bgT[(n+ki*5)%12];fr=NF[n]+PIp+(["Hasta el poto<br>pasa de ti."] if k=='pot' else ["Pequeño<br>y escalador."])
            add('injerto',k,n,n,[pieinj(inj2('calma',{'#E4D8FF':b1,'#B094FA':b2,'#3B1B8F':n1,'#22085E':n2},str(n),{'Hasta el poto<br>pasa de ti.':f,'Poto · en 4 días':f'{NAME[k]} · en {n} días'})) for f in fr])
        for late in((0,1) if n<3 else (1,)):
            b1,b2,n1,n2,ink,bt=bgS[(n+ki*2+late*3)%6];m={'#FF6A45':b1,'#D4144B':b2,'#FFE3E0':n1,'#FFB3BE':n2,'#5C0B26':ink,'#FFD95A':bt}
            if late: m.update(LV)
            if b1=='#FFD04A': m['#FFF1F3']='#3A0F6B'
            u=('día ' if n==1 else 'días ')+('tarde' if late else ('queda' if n==1 else 'quedan'))
            add('injerto',k,-n if late else n,-n if late else n,[inj2('sed',m,str(n),{'día queda · Poto':f'{u} · {NAME[k]}'})])
print(len(VAR),'dibujos',{d:sum(v['d']==d for v in VAR) for d in dict.fromkeys(v['d'] for v in VAR)})
# ---------- salida
import hashlib,glob,shutil
from fontTools.ttLib import TTFont
from fontTools.varLib import instancer
from fontTools.pens.recordingPen import DecomposingRecordingPen
APP='/home/claude/app-plantas';OUT=APP+'/assets/widget/arte'
MARCA=re.compile('«(\\w)»')
def separa(svg):
    t_=MARCA.split(svg)
    if len(t_)==1: return svg,None
    cola='</svg>';t_[-1]=t_[-1][:t_[-1].rindex(cola)]
    m=re.match(r'(<svg[^>]*><defs>.*?</defs>)(.*)$',t_[0],re.S);capa={0:m.group(2)};act=0
    for q_,x_ in zip(t_[1::2],t_[2::2]):
        if q_=='b': capa[0]+=x_;capa[act]+=x_
        else: act=int(q_);capa[act]=capa.get(act,'')+x_
    return t_[0]+''.join(t_[2::2])+cola,(m.group(1),capa)
arte={};orden=[]
for v in VAR:
    v['svg'],v['sep']=separa(v['svg'])
    h=hashlib.md5(v['svg'].encode()).hexdigest()
    if h not in arte: arte[h]=len(orden);orden.append(v['svg'])
    v['a']=arte[h]
print('imágenes',len(orden))
# ---------- agua en movimiento: el mismo dibujo sin la superficie (la pinta y la mueve Android por encima)
def mezcla(a,b,q): return '#'+''.join('%02X'%round(int(a[i:i+2],16)*q+int(b[i:i+2],16)*(1-q)) for i in(1,3,5))
def sub1(pat,rep,s):
    s,n=re.subn(pat,rep,s,flags=re.S);assert n==1,(pat,n);return s
def sin_agua(v):
    if v['d'] in('rever','lapida') and v['k'] in('len','are'): return None # no sueltan hojas de esa forma
    s=v['svg'];gr=lambda i:re.findall(r'stop-color="(#\w+)"',re.search(r'<linearGradient[^>]*id="%s".*?</linearGradient>'%i,s,re.S).group(0))
    if v['d'] in('esq','esqs'):
        w1=gr('w')[0]
        if v['d']=='esq':
            y=178;ln,rt=re.search(r'<path d="M0 178[^"]*380 178"[^>]*stroke="(#\w+)"',s).group(1),re.search(r'<circle[^>]*stroke="(#\w+)"',s).group(1);col=[w1,ln,rt]
            s=re.sub(r'<circle[^>]*fill="none"[^>]*opacity="\.6"[^>]*/>','',s)
        else: y=296;col=[mezcla(w1,gr('a')[1],.93),mezcla('#FFF3DC',gr('a')[1],.8)]
        s=sub1(r'<path d="M0 %d[^"]*380 %d"[^>]*/>'%(y,y),'',s);s=sub1(r'M0 %d[^"]*V410H0Z'%y,f'M0 {y+10}H380V410H0Z',s);return s,col
    if v['d']=='ultima':
        s=sub1(r'<path d="M190 276C196[^>]*/>','',s);return sub1(r'<ellipse cx="184" cy="304"[^>]*/>','',s),[]
    if v['d'] in('gota','jardin','contra','lamp','planeta','lapida','rever'): return None,[]
# desplazamiento previo (px hacia abajo) para que al girar no asome el borde cortado; agua.py lo deshace
BAJA={'columpio':6,'sombra':-4}
capas_={};ordenc=[]
def capa(v,n):
    cab,c=v['sep']
    if n not in c: return ''
    x=c[n];b=BAJA.get(v['d'],0)
    if v['d']=='plantado': x=f'<clipPath id="zz"><rect width="380" height="{279 if n==3 else 268}"/></clipPath><g clip-path="url(#zz)">{x}</g>'
    x=cab+(f'<g transform="translate(0 {b})">{x}</g>' if b else x)+'</svg>'
    if x not in capas_: capas_[x]=len(ordenc);ordenc.append(x)
    return f'capa_{capas_[x]:03d}'
artea={};ordena=[]
for v in VAR:
    x=sin_agua(v)
    if x:
        if x[0] is None: v['agua']=[-1,x[1]];continue
        if x[0] not in artea: artea[x[0]]=len(ordena);ordena.append(x[0])
        v['agua']=[artea[x[0]],x[1]]
    elif v['sep']:
        f_=v['sep'][0]+v['sep'][1][0]+'</svg>'
        if f_ not in artea: artea[f_]=len(ordena);ordena.append(f_)
        v['agua']=[artea[f_],[],[capa(v,i) for i in range(1,1+max(v['sep'][1]))]]
print('fondos',len(ordena),'capas',len(ordenc),'animadas',sum('agua' in v for v in VAR),sorted({v['d'] for v in VAR if 'agua' in v}))
R1=lambda x:int(x) if float(x).is_integer() else round(x,1)
cat=[]
for v in VAR:
    capas=[]
    for its,b in v['capas']:
        capas.append([[[R1(i[0]),R1(i[1]),R1(i[2]),i[3],R1(i[4]),i[5],i[6],i[7],i[8],i[9]] for i in its],[R1(x) if isinstance(x,float) else x for x in b] if b else None])
    cat.append([v['d'],v['k'],v['lo'],v['hi'],v['a'],capas]+([v['agua']] if 'agua' in v else []))
json.dump(cat,open(APP+'/src/widget/catalogo.json','w'),ensure_ascii=False,separators=(',',':'))
chars=sorted(set(''.join(i[9] for v in VAR for its,_ in v['capas'] for i in its)+''.join(b[7] for v in VAR for _,b in v['capas'] if b)+'0123456789abcdefghijklmnñopqrstuvwxyzáéíóúüABCDEFGHIJKLMNÑOPQRSTUVWXYZÁÉÍÓÚ·.,:;¿?¡!«»…-− ')-set('<>{}'))
fz={'u':1000,'g':{}}
for w in(600,700,800,900):
    f=instancer.instantiateVariableFont(TTFont('node_modules/@fontsource-variable/gabarito/files/gabarito-latin-wght-normal.woff2'),{'wght':w});cm=f.getBestCmap();gs=f.getGlyphSet();fz['u']=f['head'].unitsPerEm;fz['asc']=f['hhea'].ascent;fz['desc']=-f['hhea'].descent;G_={}
    for ch in chars:
        if ord(ch) not in cm: print('falta',repr(ch));continue
        g=cm[ord(ch)];p=DecomposingRecordingPen(gs);gs[g].draw(p);d=''
        for op,a in p.value:
            a=[q_ for q_ in a if q_]
            if op=='moveTo': d+='M%d %d'%tuple(map(round,a[0]))
            elif op=='lineTo': d+='L%d %d'%tuple(map(round,a[0]))
            elif op=='qCurveTo':
                for i in range(len(a)-1):
                    c=a[i];e=a[i+1] if i==len(a)-2 else ((a[i][0]+a[i+1][0])/2,(a[i][1]+a[i+1][1])/2);d+='Q%d %d %d %d'%tuple(map(round,(*c,*e)))
            elif op=='curveTo': d+='C'+' '.join(str(round(z)) for q_ in a for z in q_)
            elif op=='closePath': d+='Z'
        G_[ch]=[round(f['hmtx'][g][0]),d]
    fz['g'][w]=G_
json.dump(fz,open(APP+'/src/widget/fuente.json','w'),ensure_ascii=False,separators=(',',':'))
def pinta(orden,OUT,nom='a',alfa=False):
    from playwright.sync_api import sync_playwright
    from PIL import Image
    import io
    shutil.rmtree(OUT,ignore_errors=True);os.makedirs(OUT)
    fnt="@font-face{font-family:Gabarito;src:url(data:font/woff2;base64,%s);font-weight:400 900}body{margin:0;background:%s}"%(__import__('base64').b64encode(open('node_modules/@fontsource-variable/gabarito/files/gabarito-latin-wght-normal.woff2','rb').read()).decode(),'transparent' if alfa else '#000')
    with sync_playwright() as P_:
        br=P_.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox']);pg=br.new_page(viewport={'width':380*4,'height':410*3},device_scale_factor=1.5)
        for s in range(0,len(orden),12):
            pg.set_content(f'<style>{fnt}</style>'+''.join(f'<div style="position:absolute;left:{(i%4)*380}px;top:{(i//4)*410}px;width:380px;height:410px;overflow:hidden;font-family:Gabarito;font-weight:900">{ns["uniq"](x)}</div>' for i,x in enumerate(orden[s:s+12])))
            pg.evaluate('document.fonts.ready');im=Image.open(io.BytesIO(pg.screenshot(omit_background=alfa))).convert('RGBA' if alfa else 'RGB')
            for i in range(len(orden[s:s+12])):
                x,y=(i%4)*570,(i//4)*615;im.crop((x,y,x+570,y+615)).save(f'{OUT}/{nom}{s+i:03d}.webp',quality=84,method=5)
        br.close()
if '--img' in sys.argv: pinta(orden,OUT)
if '--img' in sys.argv or '--agua' in sys.argv: pinta(ordena,APP+'/assets/widget/agua');pinta(ordenc,APP+'/nativo/agua/drawable-nodpi','capa_',True)
open(APP+'/src/widget/imagenes.ts','w').write('// Generado: dibujos del widget sin texto (570×615). El índice es el que usa catalogo.json.\nexport const IMAGENES: number[] = [\n'+''.join(f'  require("../../assets/widget/arte/a{i:03d}.webp"),\n' for i in range(len(orden)))+'];\n// Los mismos diseños sin la superficie del agua, que va animada por encima.\nexport const IMAGENES_AGUA: number[] = [\n'+''.join(f'  require("../../assets/widget/agua/a{i:03d}.webp"),\n' for i in range(len(ordena)))+'];\n')
