# Lleva todas las escenas elegidas al widget. Repetible: sustituye las suyas y conserva el resto.
import sys,json,os,io,base64
_g10=open('/home/claude/cuenta/g10.py').read();exec(_g10[:_g10.index('\ndef main')])
ns5={};s5=open('/home/claude/cuenta/g5.py').read();exec(s5[:s5.index('\ndef main()')],ns5);F8_={f[0]:f for f in ns5['F8']}
import mov
APP='/home/claude/app-plantas';CAT=APP+'/src/widget/catalogo.json';OUT=APP+'/assets/widget/arte'
def css(st): return dict((a.strip(),b.strip()) for a,b in (x.split(':',1) for x in st.split(';') if ':' in x))
def partes(h):
    j=h.index('</svg>')+6;svg=h[h.index('<svg'):j];its=[];bot=None
    for m in re.finditer(r'<(div|button)([^>]*?)style="([^"]*)"[^>]*>(.*?)</\1>',h[j:],re.S):
        c=css(m.group(3));px=lambda k,d=0:float(c.get(k,str(d)).replace('px',''));r=lambda x:int(x) if float(x).is_integer() else round(x,1)
        if m.group(1)=='button': bot=[r(px('left')),r(px('top')),r(px('width')),r(px('height')),c['background'],c['color'],r(px('font-size')),m.group(4)];continue
        if not m.group(4): continue
        its.append([r(px('left')),r(px('top')),r(px('width',0)),0,r(px('font-size')),int(c.get('font-weight',800)),c['color'].upper(),float(c.get('letter-spacing','0').replace('em','')),float(c.get('line-height',1)),m.group(4)])
    return svg,its,bot
KS_=['esp','mon','pot','peq','len','are'];FEM={'mon','len','are'}
E=[] # id, planta, días del diseño, html, movimiento, color de párpado
def un(ident,f,k=None,mv=None): 
    h=f() if callable(f) else f;E.append([ident,k,h,mv or (ident if ident in mov.M else None),None])
for ident,f,k in (('rana',rana,'len'),('vinilo',vinilo,'mon'),('rape',rape,'esp'),('serpiente',serpiente,'len'),('flamenco',flamenco,'esp'),('paraguas',paraguas,'mon'),('hamaca',hamaca,'are'),('medusa',medusa,'len'),('pavo',pavo,'are'),('dino',dino,'pot'),('elefante',elefante,'mon'),('monja',monja,'esp'),('fuegos',fuegos,'are'),('kong',kong,'pot'),('tiburon',tiburon,'len'),('icaro',icaro,'are'),('narciso',narciso,'esp'),('luna',luna,'len')): un(ident,f,k)
for f,_,fn,L in ESC:
    for k,n,fr,dg in L:
        un(f.lower(),fn(k,n,fr,dg),k)
        if f=='Pulpo': E[-1][4]=gira('#6A4CE4',dg)
LS={f:[(m.group(1)) for m in re.finditer(r"\('(pot|peq|mon|esp|len|are)',-?\d+,'",_g8[_g8.index(f"('{f}','"):].split('\n')[0]+'')] for f in('Leon','Cuco','Momia','Coctel')}
for f,_,g_ in S6:
    for k,h in zip(KO,g_()): un(f.lower(),h,k)
for m in M6+MP:
    for (k,*_),h in zip(m[3],multi(*m[2:],src=_g9 if m in MP else None)): un(dict(Espacio='astronauta',Capitulo='acantilado').get(m[0],m[0].lower()),h,k)
for _,_,L in CO:
    for k,n,fr in L: un('coco',coco(k,n,fr,PC[k]),k)
ESP=re.compile(r'mañana|pasado|\bd[ií]as?\b|\bdos\b|\buna vuelta|última vuelta|lunes|jueves|semana|siete|vuelta\.',re.I)
cat=json.load(open(CAT));nuevos={e[0] for e in E}|{'crisalidas','pasos','velas','olas'};cat=[v for v in cat if v[0] not in nuevos];base=max(v[4] for v in cat)+1;arte=[];rev=[]
# diseños de antes que ahora se mueven
for v in cat:
    if v[0] in('ojos','estanque','lunas'):
        mv='ojos%d'%v[2] if v[0]=='ojos' else v[0];b={'mon':'#23946A','pot':'#B0306E','esp':'#3F78E0'}
        v[6:]=[[-1,[],[],mv]]
OJC=dict(mon='#14694E',pot='#7C1F5C',esp='#2850B0',peq='#14694E',len='#7C1F5C',are='#2850B0')
for v in cat:
    if v[0]=='ojos': v[6][1]=[OJC[v[1]]]
CAMBIA={'Cinco minutitos.<br>O siete días.':'Cinco minutitos.<br>O unos cuantos.','Siglos esperando.<br>Una semana más.':'Siglos esperando.<br>Y lo que quede.','Juré no beber<br>hasta el jueves.':'Juré no beber.<br>De momento.','Nos vemos<br>en dos lunas.':'Nos vemos<br>en otra luna.','Modo ahorro<br>desde hace días.':'Modo ahorro<br>activado.'}
res={}
for ident,k,h,mv,lid in E:
    svg,its,bot=partes(h);its[0][9]=CAMBIA.get(its[0][9],its[0][9]);fr=its[0][9];lab=its[-1][9];m=re.search(r'en (\d+) días',lab)
    if m: lo,hi=3,99;its[-1][9]=lab.replace(m.group(0),'{en}')
    elif 'tarde' in lab: lo,hi=-99,-1;its[-1][9]='{n} {tarde}'
    else:
        n=int(re.search(r'\d+',lab).group(0));esp=ident=='coco' or (ESP.search(fr) and ident not in('zeus','atlas'));lo,hi=(n,n) if esp else (0,2);its[-1][9]='{faltan}'
    if ESP.search(fr): rev.append((ident,k,lo,hi,fr))
    v=[ident,k,lo,hi,base+len(arte),[[its,bot]]]
    if mv: v.append([-1,[lid] if lid else [],[],mv])
    cat.append(v);arte.append(svg);res[(ident,k)]=(svg,mv,lid)
NO_FEM=set();NO_MAS=set()
for f,ident in(('Crisalidas','crisalidas'),('Pasos','pasos'),('Velas','velas'),('Olas','olas')):
    _,_,fn,L=F8_[f][:4];hay={x[0]:i for i,x in enumerate(L)};lib=0
    for k in KS_:
        if k in hay: i=hay[k]
        else: i=lib%len(L);lib+=1
        for n in(2,1):
            fr=list(dict.fromkeys(q_[2 if n==2 else 3] for q_ in L));p0=L[i][2 if n==2 else 3];fr=[p0]+[x for x in fr if x!=p0]
            ps=[partes(fn(k,str(n),L[i][1],x,i*7+(3 if n==2 else 4))) for x in fr];mv=dict(velas='velas%d'%n,olas='olas').get(ident)
            v=[ident,k,n,n,base+len(arte),[[p[1],p[2]] for p in ps]]
            if mv: v.append([-1,[],[],mv])
            cat.append(v);arte.append(ps[0][0]);res[(ident,k,n)]=(ps[0][0],mv,None)
print(len(cat),'variantes;',len(arte),'dibujos desde',base)
if '--ver' in sys.argv: print(*rev,sep='\n')
import pickle;pickle.dump(res,open('/tmp/res.pkl','wb'))
if '--seco' in sys.argv: sys.exit()
json.dump(cat,open(CAT,'w'),ensure_ascii=False,separators=(',',':'))
fz=json.load(open(APP+'/src/widget/fuente.json'));print('letras que faltan',{c for v in cat for cp in v[5] for t in cp[0] for c in t[9].replace('<br>','') if '{' not in t[9] and c not in fz['g'][str(t[5])]})
im_=APP+'/src/widget/imagenes.ts';s=open(im_).read();a=s.index('= [',s.index('IMAGENES: number'))+4;b=s.index('];',a)
s=s[:a]+''.join(f'  require("../../assets/widget/arte/a{i:03d}.webp"),\n' for i in range(base+len(arte)))+s[b:];open(im_,'w').write(s)
from playwright.sync_api import sync_playwright
from PIL import Image as I2
tot=0
with sync_playwright() as p_:
    br=p_.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox']);pg=br.new_page(viewport={'width':380,'height':410},device_scale_factor=1.5)
    for i,x in enumerate(arte):
        pg.set_content(f'<style>body{{margin:0;background:#000}}</style><div style="position:relative;width:380px;height:410px;overflow:hidden">{x}</div>');f=f'{OUT}/a{base+i:03d}.webp'
        I2.open(io.BytesIO(pg.screenshot())).convert('RGB').save(f,quality=82,method=6);tot+=os.path.getsize(f)
    br.close()
print('KB',tot//1024)
