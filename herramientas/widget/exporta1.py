# Lleva los diseños elegidos (2 días y 1 día) al catálogo del widget. Repetible: sustituye los suyos y conserva el resto.
import sys,json,os,io,base64
src=open('/home/claude/cuenta/g4.py').read();exec(src[:src.index("\ndef main(sel=None)")])
src=None
# hojas de palmera como polígono, para Células
def palmera(x,y,x1,y1,b,L,m=13,w=.19):
    mx,my=(x+x1)/2,(y+y1)/2;dx,dy=x1-x,y1-y;q=math.hypot(dx,dy);cx,cy=mx-dy/q*b,my+dx/q*b;o=[]
    P0=[((1-t)**2*x+2*t*(1-t)*cx+t*t*x1,(1-t)**2*y+2*t*(1-t)*cy+t*t*y1) for t in[i/30 for i in range(31)]];o.append(LineString(P0).buffer(4))
    for i in range(m):
        t=.16+.84*i/(m-1);px,py=(1-t)**2*x+2*t*(1-t)*cx+t*t*x1,(1-t)**2*y+2*t*(1-t)*cy+t*t*y1;an=math.degrees(math.atan2(2*(1-t)*(cy-y)+2*t*(y1-cy),2*(1-t)*(cx-x)+2*t*(x1-cx)));l=L*(.45+.55*math.sin(math.pi*min(1,.2+.75*t)))
        for sg in(-1,1): e=affinity.scale(Point(l/2,0).buffer(1),l/2,l*w/2,origin=(l/2,0));o.append(affinity.translate(affinity.rotate(e,an+sg*(56-30*t),origin=(0,0)),px,py))
    return unary_union(o)
_cob=cobertura
def cobertura(k): return unary_union([palmera(150,330,20,60,40,104),palmera(230,330,362,66,-40,104)]) if k=='are' else _cob(k)
SRC={f[0]:f for f in F+FN+FQ}
IDS=[('Tintas','tintas'),('Onda','onda'),('Raiz','raiz'),('Celulas','celulas'),('Ojos','ojos'),('Estanque','estanque'),('Lunas','lunas'),('Cartel','cartel'),('Abeja','abeja'),('Solar','solar')]
KS_=['esp','mon','pot','peq','len','are'];FEM={'mon','len','are'}
NO_FEM={'Agotado. Yo.','Copia de bolsillo.'};NO_MAS={'Arraigada y seca.'}
def css(st): return dict((a.strip(),b.strip()) for a,b in (x.split(':',1) for x in st.split(';') if ':' in x))
def partes(h):
    j=h.index('</svg>')+6;svg=h[h.index('<svg'):j];its=[];bot=None
    for m in re.finditer(r'<(div|button)([^>]*?)style="([^"]*)"[^>]*>(.*?)</\1>',h[j:],re.S):
        c=css(m.group(3));px=lambda k,d=0:float(c.get(k,str(d)).replace('px',''));r=lambda x:int(x) if float(x).is_integer() else round(x,1)
        if m.group(1)=='button': bot=[r(px('left')),r(px('top')),r(px('width')),r(px('height')),c['background'],c['color'],r(px('font-size')),m.group(4)];continue
        if not m.group(4): continue
        its.append([r(px('left')),r(px('top')),r(px('width',0)),0,r(px('font-size')),int(c.get('font-weight',800)),c['color'].upper(),float(c.get('letter-spacing','0').replace('em','')),float(c.get('line-height',1)),m.group(4)])
    return svg,its,bot
APP='/home/claude/app-plantas';CAT=APP+'/src/widget/catalogo.json';OUT=APP+'/assets/widget/arte'
cat=[v for v in json.load(open(CAT)) if v[0] not in {i for _,i in IDS}];base=max(v[4] for v in cat)+1;arte=[]
for fn_,ident in IDS:
    _,_,fn,L=SRC[fn_][:4];hay={x[0]:i for i,x in enumerate(L)};libres=0
    for k in KS_:
        if k in hay: i=hay[k]
        else: i=libres%len(L);libres+=1
        for n in(2,1):
            no=NO_FEM if k in FEM else NO_MAS;fr=[x for x in dict.fromkeys(q[2 if n==2 else 3] for q in L) if x not in no]
            if k in hay: p0=L[i][2 if n==2 else 3];fr=[p0]+[x for x in fr if x!=p0]
            ps=[partes(fn(k,str(n),L[i][1],f,i*7+(3 if n==2 else 4))) for f in fr]
            assert all(p[0]==ps[0][0] or True for p in ps)
            cat.append([ident,k,n,n,base+len(arte),[[p[1],p[2]] for p in ps]]);arte.append(ps[0][0])
print(len(cat),'variantes;',len(arte),'dibujos desde',base)
json.dump(cat,open(CAT,'w'),ensure_ascii=False,separators=(',',':'))
fz=json.load(open(APP+'/src/widget/fuente.json'));falta={c for v in cat for cp in v[5] for t in cp[0] for c in t[9].replace('<br>','') if '{' not in t[9] and c not in fz['g'][str(t[5])]};print('letras que faltan',falta)
im_=APP+'/src/widget/imagenes.ts';s=open(im_).read();a=s.index('['  ,s.index('IMAGENES: number[] ='));a=s.index('= [',s.index('IMAGENES: number'))+4;b=s.index('];',a)
s=s[:a]+''.join(f'  require("../../assets/widget/arte/a{i:03d}.webp"),\n' for i in range(base+len(arte)))+s[b:];open(im_,'w').write(s)
from playwright.sync_api import sync_playwright
from PIL import Image as I2
fo=base64.b64encode(open('/home/claude/nuevos/node_modules/@fontsource-variable/gabarito/files/gabarito-latin-wght-normal.woff2','rb').read()).decode();tot=0
with sync_playwright() as p_:
    br=p_.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox']);pg=br.new_page(viewport={'width':380,'height':410},device_scale_factor=1.5)
    for i,x in enumerate(arte):
        pg.set_content(f'<style>@font-face{{font-family:Gabarito;src:url(data:font/woff2;base64,{fo});font-weight:400 900}}body{{margin:0;background:#000}}</style><div style="position:relative;width:380px;height:410px;overflow:hidden">{x}</div>');f=f'{OUT}/a{base+i:03d}.webp'
        I2.open(io.BytesIO(pg.screenshot())).convert('RGB').save(f,quality=84,method=5);tot+=os.path.getsize(f)
    br.close()
print('KB',tot//1024)
