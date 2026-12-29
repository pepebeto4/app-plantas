import itertools
_g=open('gen2.py').read();exec(_g[:_g.index('import glob\nF=')])
import glob
def t(x,y,s,sz,c,e='',w=None,wt=800): return T(x,y,s,sz,c,f'font-weight:{wt};line-height:1.02;letter-spacing:-.01em;'+e,w)
def tc(cx,y,w,s,sz,c,e='',wt=800): return T(cx-w/2,y,s,sz,c,f'font-weight:{wt};line-height:1.02;letter-spacing:-.01em;text-align:center;'+e,w)
def btn(bg,fg,n=None): return B(22,322,336,66,bg,fg,30 if not n else 27,'',(NAME[n]+' · Regada') if n else 'Regada')
NAME=dict(esp='Espatifilo',mon='Monstera',pot='Poto',peq='Poto pequeño',len='Lengua',are='Areca');NB=dict(NAME,peq='Poto<br>pequeño')
G1=('#59CB82','#1F8A52','#E1FBB4');G2=('#37AC78','#0F6447','#BFF0B0');G3=('#8FDD62','#3A9E48','#F1FFC6');G4=('#45BFA0','#12705F','#D2FBE4')
LIVE=[G1,G2,G3,G4]
YEL=('#FFD968','#E0A02C','#A0600F');DRY=('#D2B45A','#98752C','#E9D79A')
KS=['esp','mon','pot','peq','len','are']
_dd=dict(esp=itertools.cycle([3,4,5,3]),mon=itertools.cycle([5,4,6,3]),pot=itertools.cycle([4,6,5,3]),peq=itertools.cycle([3,5,4,4]),len=itertools.cycle([9,7,8,10]),are=itertools.cycle([4,3,5,6]))
def pie(k,sep=' · '): return f'{NAME[k]}{sep}en {next(_dd[k])} días'
# ---- figuras: base en 0,0 hacia arriba, ~160 de alto
def fig(k,c,fl=('#FFFFFF','#E3EEDC','#F5C33B','#D79A1C')):
    a,b,v=c;o=''
    d=(b,b,v)
    if k=='esp':
        for r_,s,p in((-66,.98,c),(66,.98,c),(-38,1.25,(b,b,a)),(38,1.25,(b,b,a)),(-16,1.3,c),(24,1.12,c)): o+=G(0,2,r_,s,spath(*p))
        return S('M0 0C8 -60 12 -90 8 -112',b,5)+o+G(8,-106,5,.62,flor(*fl))
    if k=='mon':
        o=S('M0 4C8 -40 -8 -80 2 -112',b,6)+S('M2 -52C18 -58 24 -62 32 -70M0 -40C-16 -46 -24 -48 -34 -56',b,4.5)
        return o+G(30,-68,62,.74,monst(*c))+G(-32,-54,-64,.74,monst(*c))+G(2,-94,-4,.76,monst(*c))
    if k=='pot':
        o=S('M0 4C0 -30 -6 -64 -20 -92',b,6)+S('M0 -26C14 -54 28 -62 44 -70M-1 -38C-26 -48 -50 -50 -72 -56',b,4.5)
        return o+G(-70,-55,-76,.72,heart(*c))+G(42,-68,46,.82,heart(*c))+G(-19,-88,-8,.84,heart(*c))
    if k=='peq':
        o=S('M0 4V-40M0 -10C-20 -30 -34 -34 -46 -36M0 -10C20 -30 32 -36 44 -40',b,4.5)
        return o+''.join(G(x,y,r_,s,heart(*p)) for x,y,r_,s,p in((-44,-35,-82,.5,c),(42,-38,76,.52,c),(-10,-34,-38,.56,(b,b,a)),(12,-34,34,.56,c),(0,-42,-2,.6,c)))
    if k=='len':
        s1=(b,'#0B3B2E' if a!=b else b,v)
        return G(-34,4,-20,.95,snake(*s1),.95)+G(34,4,18,1.02,snake(*s1),.95)+G(-16,4,-8,1.3,snake(a,b,v),1.1)+G(20,4,8,1.38,snake(a,b,v),1.1)+G(1,6,0,1.64,snake(a,b,v),1.2)
    o=''
    for x1,y1,bd,cc,L in((-92,-70,22,b,38),(92,-66,-22,b,38),(-54,-128,16,b,42),(58,-124,-16,b,42),(-22,-150,7,a,42),(26,-148,-8,a,42),(-78,-104,20,a,38),(80,-100,-20,a,38)): o+=palm(cc,0,2,x1,y1,bd,L,14,.1,3.2)
    return o
def wilt(k,c):
    a,b,v=c;st_=v if k!='len' else b
    if v in('#E9D79A',): st_=b
    if k=='esp':
        o=''
        for x2,y2,bx,by,r_,s in((-98,-22,-62,-104,192,.62),(-62,-44,-40,-104,184,.52),(100,-20,66,-104,168,.62)): o+=S(f'M0 2Q{bx} {by} {x2} {y2}',st_,4)+G(x2,y2,r_,s*1.0,spath(*c),s*.8)
        return o+S('M0 2C4 -90 30 -142 58 -92',st_,5)+G(57,-94,176,.66,flor('#F6E9D2','#DCC7A2','#C08A2E','#99691C'))
    if k=='mon':
        return S('M0 4C6 -60 14 -132 -26 -142C-40 -145 -52 -138 -58 -126M4 -84C18 -108 38 -110 50 -92M2 -52C-14 -78 -30 -76 -38 -64',st_,6)+G(-57,-128,190,.72,monst(*c),.62)+G(50,-94,172,.72,monst(*c),.62)+G(-37,-66,186,.52,monst(*c),.44)
    if k=='pot':
        return S('M0 4C4 -66 12 -144 -22 -174C-38 -186 -58 -178 -68 -158M4 -86C20 -118 42 -124 54 -106M3 -60C-10 -82 -28 -86 -40 -70',st_,6)+G(-67,-161,190,.86,heart(*c),.72)+G(53,-108,172,.86,heart(*c),.72)+G(-39,-72,186,.64,heart(*c),.52)
    if k=='peq':
        return S('M0 4C-6 -50 -34 -74 -50 -46M0 4C6 -54 36 -76 52 -44M0 4C0 -40 -4 -80 8 -90C16 -94 22 -88 24 -78',st_,4.5)+G(-49,-48,188,.52,heart(*c),.42)+G(51,-46,172,.52,heart(*c),.42)+G(24,-80,172,.5,heart(*c),.4)
    if k=='len':
        o=''
        for x,r_,s in((-8,-76,1.0),(8,70,1.05),(-6,-44,1.15),(6,34,1.3),(0,-10,1.2)): o+=G(x,4,r_,s,snake(a,b,v),s*.8)
        return o
    o=S('M0 4C2 -50 0 -90 -2 -118',st_,6)
    for x1,y1,bd in((-84,-52,40),(80,-46,-42),(-58,-18,50),(56,-14,-50),(-30,-30,26),(30,-26,-26)): o+=palm(b if abs(x1)<60 else a,-2,-116,x1,y1,-bd if x1<0 else -bd,28,12,.09,3.2)
    return o
def potted(k,x,y,s,c,pc=('#FFF3DC','#FFFFFF','#9A8C74'),w=64,h=40,dead=False):
    return G(x,y-h*.92,0,s,(wilt if dead else fig)(k,c))+pot(x,y,w,h,*pc)
# ---- 1 ESQUEJE
AIR=[('#F7F3C2','#CDE58A','#23936F','#083B33','#D9FBC0','#A9EDBB'),('#FFE6C9','#FFB98A','#1F7C86','#0A3A48','#FFE9CF','#A5E3E0'),('#FFE1EB','#FFA9C4','#8E3C7A','#3E1446','#FFE1EB','#F0B4DA'),('#EAE1FF','#BDA6F7','#4B40B8','#1F185E','#EDE6FF','#BDB6F7'),('#FFF1AE','#FFD04A','#17806E','#07413B','#FFF6CF','#A2E6CC'),('#DFF7E2','#9FDDB8','#23558F','#0D234C','#E4FBE8','#AACBF2'),
('#FFD9CC','#FF9A86','#A03A34','#4A1019','#FFE7DF','#FFC0B0'),('#E3F0A8','#A9CF5A','#2E6B35','#12331B','#F3FAD0','#BFE59A'),('#D9F0F0','#8FCFCB','#0F6B6B','#053638','#DDF7F5','#9FE0DC'),('#FFEBC2','#F7B955','#8A4A1E','#3D1B08','#FFF0D2','#F2C58E'),('#F2DDF7','#CF9BE0','#3E7C6A','#123B33','#F6E8FA','#B5E6D2'),('#FDE7A6','#F59A63','#6B2F73','#2C0F3A','#FFEBC4','#E3B4E6')]
def esq(k,p,phrase,foot,c,seed=9):
    a1,a2,w1,w2,ln,rt=p;y=178;d=lg('a',[(0,a1),(1,a2)])+lg('w',[(0,w1),(1,w2)])
    s=dict(esp=.9,mon=.98,pot=1.02,peq=1.15,len=.93,are=.98)[k]
    a=P(FULL,'url(#a)')+G(280,y+8,0,s,fig(k,c))+P(f'M0 {y}C80 {y-11} 130 {y+10} 200 {y}S320 {y-9} {W} {y}V{H}H0Z','url(#w)')+S(f'M0 {y}C80 {y-11} 130 {y+10} 200 {y}S320 {y-9} {W} {y}',ln,3.5)
    if k in('len','esp','are'): a+=f'<g opacity=".85">{El(280,y+18,20 if k=="len" else 13,9,rt)}</g>'
    a+=S(f'M280 {y+6}V{y+34}',rt,7,'opacity=".85"')+f'<g opacity=".8">{esqr(282,y+30,7,148,rt,seed)}</g>'+''.join(f'<circle cx="{x}" cy="{q}" r="{r_}" fill="none" stroke="{rt}" stroke-width="2" opacity=".6"/>' for x,q,r_ in((350,262,6),(342,236,3.5),(222,212,4)))
    return widget(d,a,t(28,214,phrase,41,ln)+t(29,362,foot,23,rt,wt=600),f'Esqueje de {NAME[k]} con agua')
def esqr(x,y,n,l,c,seed):
    random.seed(seed);o=''
    for i in range(n):
        dx=(i-(n-1)/2)*13+random.uniform(-4,4);L=l*random.uniform(.6,1);o+=S(f'M{x} {y}C{x+dx*.3:.0f} {y+L*.3:.0f} {x+dx*1.5:.0f} {y+L*.55:.0f} {x+dx:.0f} {y+L:.0f}',c,2.6)+S(f'M{x+dx*.95:.0f} {y+L*.55:.0f}q{6 if i%2 else -6} 7 {10 if i%2 else -10} 15',c,1.6)
    return o
HOT=[('#FFB25E','#E2481F','#1F7F68','#0A3D35','#3A0F05','#D8F56A','#0A3D35'),('#FFC9A8','#F0637A','#5A3C8C','#2A1650','#4A0B2A','#FFE08A','#2A1650'),('#FFE08A','#F2A02E','#1F6E86','#0A3448','#4A2206','#FFF3C4','#0A3448'),('#F7B7B0','#C9405A','#1E5C54','#0B2E2B','#40060F','#FFD9A8','#40060F'),('#E9C79A','#C07A3E','#2F6B58','#103A30','#3A1A06','#F6EDB0','#103A30'),('#E6B0D8','#A54C9E','#245A7A','#0D2C44','#350A38','#FFE3F4','#350A38'),
('#FFD0B0','#FF7A45','#3B3F9A','#1A1C52','#4A1206','#FFE9A0','#1A1C52'),('#F4DE9A','#D9A12F','#7A2E3C','#3C0F1C','#3C1406','#FFE9C9','#3C0F1C')]
def esqs(k,p,n,u):
    a1,a2,w1,w2,ink,bg,fg=p;y=296;d=lg('a',[(0,a1),(1,a2)])+lg('w',[(0,w1),(1,w2)])
    a=P(FULL,'url(#a)')+G(282 if k!='esp' else 292,240,0,.98 if k!='esp' else .84,wilt(k,YEL))+esqr(282,238,6,112,YEL[2],4)
    a+=P(f'M0 {y}C70 {y-9} 120 {y+8} 190 {y}S310 {y-8} {W} {y}V{H}H0Z','url(#w)','opacity=".93"')+S(f'M0 {y}C70 {y-9} 120 {y+8} 190 {y}S310 {y-8} {W} {y}','#FFF3DC',3.5,'opacity=".8"')
    return widget(d,a,t(24,4,n,188,ink,'letter-spacing:-.03em;',wt=900)+t(29,190,u,27,ink)+t(29,224,NB[k],33 if k!='peq' else 30,ink)+btn(bg,fg),f'{NAME[k]} mustia, {n} {u}')
# ---- 2 GOTA
DROP=[('#FFC2A1','#FF8E73','#17788A','#073B50','#5A1A12'),('#FFE27A','#FFB92E','#1E7F5C','#07402E','#4A2A02'),('#E0D2FF','#AE93F5','#4A3BB0','#21175E','#21175E'),('#FFC4D8','#F77FA8','#7A2B66','#3A0F38','#4A0A2C'),('#C8F0DA','#7FCFA8','#1F5C8A','#0B2B4A','#0B2B4A'),('#FFD3B8','#F28A5A','#8A2E3C','#430E1C','#4A1006'),('#D3EDF2','#8FC8DA','#0F6A5E','#053A34','#053A34'),('#F3E7B0','#D9BE5A','#3C6B2C','#173512','#2C2A06')]
def gota(k,p,n,u,c):
    b1,b2,g1,g2,ink=p;d=lg('a',[(0,b1),(1,b2)])+lg('b',[(0,g1),(1,g2)]);dr='M190 4C214 66 304 128 304 208C304 274 254 320 190 320C126 320 76 274 76 208C76 128 166 66 190 4Z';d+=f'<clipPath id="c"><path d="{dr}"/></clipPath>'
    s=dict(esp=.7,mon=.74,pot=.74,peq=1.0,len=.62,are=.74)[k]
    a=P(FULL,'url(#a)')+P(dr,ink,'opacity=".2" transform="translate(6 10)"')+P(dr,'url(#b)')+f'<g clip-path="url(#c)">{G(190,322,0,s,fig(k,c))}</g>'+S('M104 190C108 160 124 136 142 116','#FFFFFF',7,'opacity=".5"')
    h=tc(190,70 if n!='HOY' else 98,190,n,92 if n!='HOY' else 60,'#FFFBEA',wt=900)+tc(190,160,170,u,23,'#FFFBEA',wt=700)+t(24,32,NB[k],25,ink)
    return widget(d,a,h+btn(g2,'#FFFBEA'),f'{NAME[k]} verde dentro de una gota')
# ---- 3 ENCIMA
ON=[('#BFE6DE','#7CC8BE','#FF7A5C','#E0452F','#A82A1C','#0E4A48','#E4FFF6'),('#FFE59A','#FFC73D','#6C4BD8','#4A2BB0','#2F1880','#2F1880','#FFE59A'),('#FFCBDA','#F98FB2','#1F8F7A','#0F6757','#07443A','#5A0F34','#FFE3EC'),('#D9CCFF','#A98FF2','#FFC23D','#F09A1C','#B8660A','#2A1660','#FFE9B0'),('#FFD0AE','#FF9A6A','#2A6FC9','#1A4C99','#0E2F66','#0E2F66','#FFE6D2'),('#CFEFA8','#93CF66','#E8467C','#BF2258','#861038','#1B4A1E','#EDFBD4'),('#C9DDF7','#8FB2E8','#F2643C','#CC3F1E','#8E2509','#17305E','#E6F0FF'),('#F6E3C0','#E3BE82','#2E9A68','#14704A','#0A4A30','#4A2A0C','#FFF1D6')]
def encima(k,p,n,c):
    b1,b2,n1,n2,sh,ink,bt=p;d=lg('a',[(0,b1),(1,b2)])+lg('n',[(0,n1),(1,n2)])
    x=136 if n=='2' else 122
    tx=lambda dx,dy,f:f'<text x="{x+dx}" y="{302+dy}" font-size="262" text-anchor="middle" fill="{f}" style="font-family:Gabarito,sans-serif;font-weight:900">{n}</text>'
    a=P(FULL,'url(#a)')+tx(9,6,sh)+tx(0,0,'url(#n)')
    px_=132 if n=='2' else 134;top=124;s=dict(esp=.46,mon=.44,pot=.44,peq=.6,len=.48,are=.46)[k]
    a+=potted(k,px_,top,s,c,w=60,h=38)
    if k in('pot','peq'):
        a+=S(f'M{px_+10} {top-36}C{px_+60} {top-66} {px_+92} {top-30} {px_+88} {top+24}S{px_+98} {top+70} {px_+92} {top+90}',c[1],4)+''.join(G(X,Y,r_,.42,heart(*c)) for X,Y,r_ in((px_+50,top-48,70),(px_+82,top-26,110),(px_+90,top+12,205),(px_+92,top+50,150),(px_+93,top+88,200)))
    return widget(d,a,t(240,34,NB[k],23,ink)+t(250,250,('día<br>queda' if n=='1' else 'días<br>quedan'),26,ink)+btn(ink,bt),f'{NAME[k]} verde sobre un {n}')
# ---- 4 REVERENCIA
MO=[('#5C6B78','#2F3A47','#F3EAD6'),('#7A4E6B','#3C2038','#F7E3EC'),('#4E6B62','#223A34','#EAF2DC'),('#8A5A48','#4A2A22','#FBE6D2'),('#54598C','#282B52','#E9E8FB'),('#85733F','#43391A','#FAF0CC'),('#3E6F80','#173844','#E2F3F2'),('#8C4A52','#471D26','#FCE2DC')]
def rever(k,p,n):
    b1,b2,ink=p;d=lg('a',[(0,b1),(1,b2)]);a=P(FULL,'url(#a)')+El(258,304,112,12,'#000','opacity=".25"')
    s=dict(esp=1.0,mon=1.02,pot=.9,peq=1.3,len=1.12,are=1.22)[k]
    a+=G(270,302,0,s,wilt(k,DRY))
    lf=dict(esp=spath,mon=monst,pot=heart,peq=heart,len=snake,are=lambda *q:'')[k]
    if k in('mon','pot','peq'): a+=G(96,300,72,.4,lf(*DRY),.3)
    return widget(d,a,t(26,8,n,138,ink,wt=900)+t(29,144,'día tarde' if n=='1' else 'días tarde',27,ink)+t(29,176,NB[k],27,ink,'opacity:.85;',wt=600)+btn(ink,b2),f'{NAME[k]} marchita e inclinada')
# ---- 5 CONTRALUZ
SKY=[('#FFF6C8','#FFC45A','#F0762F','#5A1B08'),('#FFF3E0','#FF9FA0','#C9407A','#4A0B3A'),('#F4FBE0','#9FD9C0','#2E8F95','#07343C'),('#FFF8DC','#D6B8F5','#7A54C9','#26124F'),('#FFFBE0','#F2DE6A','#D99A1C','#4A2C02'),('#FFF1E6','#FFB48A','#D9502E','#4A0F08'),('#F2F7FF','#A9C6F5','#4A6FC9','#101F55'),('#FAFFE0','#BCDD6A','#4C9440','#0F3512')]
def contra(k,p,phrase,c=('#167047','#0C4A32')):
    s0,s1,s2,dk=p;v=s1;d=rg('a',[(0,s0),(.45,s1),(1,s2)],'cx=".68" cy=".3" r=".95"')+lg('t',[(0,dk,0),(1,dk,.88)]);a=P(FULL,'url(#a)')+Ci(256,122,74,'#FFFDF0')
    A,B_=c;pal=(A,B_,v)
    if k=='mon': a+=S('M196 330C200 370 190 400 180 420',B_,12)+G(196,336,16,3.15,monst(*pal))
    elif k=='esp': a+=G(120,430,-14,3.2,spath(B_,B_,A))+G(150,440,14,4.1,spath(*pal))+G(330,440,10,2.4,spath(*pal))
    elif k=='pot': a+=S('M150 22C156 0 176 -10 196 -20',B_,10)+G(150,26,176,3.0,heart(*pal),2.6)
    elif k=='peq':
        for i,(x,L) in enumerate(((150,170),(212,250),(268,205),(326,280),(372,150),(96,110))): a+=hang(x,-20,L,pal if i%2 else (B_,B_,A),.56,i,34,3.5)
    elif k=='len': a+=G(120,440,-10,3.1,snake(B_,'#07301F',v),2.4)+G(330,440,12,3.3,snake(B_,'#07301F',v),2.5)+G(222,440,2,4.0,snake(A,B_,v),2.8)
    else: a+=palm(B_,400,350,90,96,60,96,17,.075,7)+palm(A,410,410,196,30,30,112,18,.075,7)+palm(B_,410,250,250,-20,20,80,15,.08,6)
    a+=R(0,165,W,245,'url(#t)')
    return widget(d,a,t(28,356-39*(phrase.count('<br>')+1),phrase,38,'#FFF7DF')+t(29,364,pie(k),22,'#FFF7DF',wt=600),f'{NAME[k]} a contraluz')
# ---- 6 SOMBRA
WALL=[('#93A889','#74906F','#EEF0C8','#4F6E52','#1B3324'),('#E0967E','#C76E62','#FFDcC0','#8E3E40','#4A1218'),('#A79AC9','#8477AE','#EDE2F5','#5A4C8C','#261A4A'),('#D9B25E','#C2923C','#FFF0B8','#8C5E16','#402604'),('#7FA8B5','#5F8A9C','#E2F2EC','#36606F','#0D2C38'),('#D99AAE','#C27690','#FFE3E6','#8C3F62','#48102E'),('#B5A48C','#978468','#F7EBD0','#6B573A','#33230F'),('#86A85E','#688A44','#F1F6B8','#42652A','#1C3208')]
def sombra(k,p,phrase,foot):
    w1,w2,li,sh,ink=p;d=lg('a',[(0,w1),(1,w2)],(0,0,1,1))+blur('f',2.4)+blur('g',6);pn=''
    for i in range(2):
        for j in range(2):
            x0=26+i*168;x1=x0+154;f=lambda x,y:y-(x-26)*.17;y0=30+j*186;y1=y0+172
            pn+=P(f'M{x0} {f(x0,y0):.0f}L{x1} {f(x1,y0):.0f}V{f(x1,y1):.0f}L{x0} {f(x0,y1):.0f}Z',li)
    q=(sh,sh,li)
    if k=='are': fg=palm(sh,330,440,214,236,60,140,15,.05)+palm(sh,350,440,356,222,-40,120,14,.05);bg_=palm(sh,300,440,96,322,70,120,14,.055)+palm(sh,430,330,320,206,40,100,13,.055)
    else:
        s=dict(esp=1.35,mon=1.45,pot=1.5,peq=2.3,len=1.3)[k];q2=(sh,sh,sh)
        fg=G(262,424,0,s,fig(k,q if k!='len' else (sh,li,sh),(sh,sh,li,li)));bg_=G(330,440,14,s*1.05,fig(k,q2,(sh,)*4))+G(90,470,-10,s*.8,fig(k,q2,(sh,)*4))
    a=P(FULL,'url(#a)')+f'<g filter="url(#f)">{pn}</g><g opacity=".34" filter="url(#g)">{bg_}</g><g opacity=".68" filter="url(#f)">{fg}</g>'
    return widget(d,a,t(40,46,phrase,43,ink)+t(41,148 if phrase.count('<br>')==1 else 190,foot,22,ink,wt=600),f'Sombra de {NAME[k]} en la pared')
# ---- 7 JARDÍN
DUSK=[('#3B1350','#B02A5B','#FF8A4C','#FFE08A','#FF7A45','#210A2E','#3A1246','#FFE9C2','#FFC22E'),('#0B2B4A','#14655F','#5FBF7A','#FFF9DC','#F3E6A6','#06211F','#0E3A34','#FFF9DC','#F6E27A'),('#1E1B5C','#5B3FB0','#E58AC2','#FFE3F0','#FFB0CE','#120F3C','#241C60','#FFE9F5','#FFB9D8'),('#7A1E2E','#D9502E','#FFC05A','#FFF0B0','#FFD04A','#3C0A14','#5A1420','#FFF0C9','#FFE27A'),('#0E3B5C','#2E86A0','#FFC79A','#FFF3DC','#FFD9A0','#08243A','#113C56','#FFF3DC','#FFB56B'),('#24402A','#5E8A3A','#F0DC7A','#FFFBDC','#F6EBA0','#10230F','#1F3A1C','#FCF8D0','#F2DC5A')]
def jardin(i,p,big,seed,st='hoy'):
    s1,s2,s3,u1,u2,gr,gr2,tx,bt=p;base=318;d=lg('a',[(0,s1),(.5,s2),(1,s3)])+lg('u',[(0,u1),(1,u2)])
    random.seed(seed);days=[random.choice([3,4,5,6]) for _ in KS];days[4]=7
    sx=262 if i<3 else 126
    a=P(FULL,'url(#a)')+Ci(sx if i<3 else 146,206 if i<3 else 234,90 if i<3 else 76,'url(#u)')
    xs=[44,102,162,220,279,337];kd=[spath,monst,heart,heart,snake,None];lf=[.72,.62,.56,.44,1,.9]
    for j in list(range(i))+list(range(i+1,6))+[i]:
        x=xs[j];n=days[j];k=KS[j];hot=j==i;c=(gr,gr2,gr2) if not hot else ('#DDF76E','#93D344','#3F7014');stc=gr if not hot else '#93D344';hg=16+n*17 if not hot else 46
        if k=='len':
            tt=(hg+58)/100 if not hot else .8;a+=G(x-10,base+4,-9,tt*.72,snake(*c),.62)+G(x+11,base+4,9,tt*.6,snake(*c),.62)+G(x,base+4,0,tt,snake(*c),.85)
        elif k=='are':
            for x1,y1,bd in((-34,-30,8),(34,-28,-8),(-20,-56,6),(22,-54,-6),(0,-64,0.1)): a+=palm(c[0] if abs(x1)>25 or not hot else c[1],x,base+4,x+x1*(1 if hot else 1.0),base+y1*(1 if hot else hg/62),bd,18 if hot else 20,11,.1,2.6)
        else:
            w_=6 if j%2 else -6;a+=S(f'M{x} {base+4}C{x+w_} {base-hg*.4:.0f} {x-w_} {base-hg*.7:.0f} {x} {base-hg}',stc,4.5)
            if hot: a+=G(x,base-8,-74,lf[j]*.6,kd[j](*c))+G(x,base-8,74,lf[j]*.6,kd[j](*c))
            elif hg>50: a+=G(x,base-hg*.45,64 if j%2 else -64,lf[j]*.6,kd[j](*c))
            a+=G(x,base-hg,-7 if j%2 else 7,lf[j],kd[j](*c))
    a+=P(f'M0 {base}C90 {base-8} 250 {base+7} {W} {base-3}V{H}H0Z',gr)
    return widget(d,a,t(28,20,big,86 if big=='HOY' else 58,tx,'letter-spacing:-.02em;',wt=900)+t(30,108 if big=='HOY' else 82,NAME[KS[i]],31,tx,wt=700)+B(22,330,336,64,bt,gr,30),f'Jardín al atardecer con {NAME[KS[i]]} destacada')
# ---- 8 ENTRE HOJAS
EN=[('#F9EFD9','#F2D6B0','#E2452E','#0A4430'),('#FFE07A','#FFC02E','#B01E5A','#4A0A2C'),('#DDEBFF','#A9C6F5','#2B3FB8','#141E5E'),('#FFD3DF','#F9A0B8','#C2213A','#5A0A1C'),('#E6F5C2','#BFE07A','#D9502E','#23401A'),('#E9DFFF','#C2ACF5','#6A2BC2','#2C0F5E')]
def entre(k,p,w,c1,c2):
    b1,b2,tx,bt=p;d=lg('a',[(0,b1),(1,b2)]);a=P(FULL,'url(#a)');y=344
    back,front='',''
    if k=='len': back=G(66,y,-7,2.7,snake(*c2),2.5)+G(190,y,2,3.1,snake(*c2),2.7)+G(314,y,8,2.75,snake(*c2),2.5);front=G(128,y,-2,2.35,snake(*c1),1.7)+G(248,y,4,2.5,snake(*c1),1.7)
    if k=='esp': back=''.join(G(x,y,r_,s,spath(*c2),s*.8) for x,r_,s in((40,-16,2.7),(150,-4,3.1),(250,5,3.1),(345,16,2.7)));front=G(126,y,-3,2.15,spath(*c1),1.35)+G(252,y,4,2.25,spath(*c1),1.35)
    if k=='mon': back=''.join(G(x,yy,r_,s,monst(*c2)) for x,yy,r_,s in((70,170,-24,1.5),(196,140,6,1.4),(318,176,28,1.5),(40,320,-50,1.3),(346,324,52,1.3)));front=G(128,y,-8,1.35,monst(*c1),1.15)+G(256,y,10,1.4,monst(*c1),1.15)
    if k in('pot','peq'):
        z=1 if k=='pot' else .68
        back=''.join(G(x,yy,r_,s*z,heart(*c2)) for x,yy,r_,s in((60,70,-30,1.0),(200,60,12,1.0),(330,74,34,1.0),(40,318,214,1.0),(196,300,176,.9),(344,310,150,1.0)));
        front=S('M-10 262C60 300 90 200 130 196S170 300 206 290S246 180 268 190S320 290 392 236',c1[1],6)+''.join(G(x,yy,r_,s*z,heart(*c1)) for x,yy,r_,s in((40,276,150,.8),(131,196,8,.74),(196,290,190,.8),(262,190,-10,.74),(338,262,160,.8)))
    if k=='are': back=palm(c2[0],70,y,30,40,-14,86,16,.09,6)+palm(c2[1],190,y,196,14,8,90,17,.09,6)+palm(c2[0],310,y,352,44,14,86,16,.09,6);front=palm(c1[0],130,y,124,118,-4,50,13,.12,5)+palm(c1[0],254,y,262,112,4,50,13,.12,5)
    a+=back+f'<text x="190" y="238" font-size="{214 if w=="HOY" else 250}" text-anchor="middle" fill="{tx}" textLength="{336 if w=="HOY" else 130}" lengthAdjust="spacingAndGlyphs" style="font-family:Gabarito,sans-serif;font-weight:900">{w}</text>'+front
    a+=P('M0 340H380V410H0Z',b2,'opacity=".0"')
    return widget(d,a,btn(bt,b1,k),f'{w} entre hojas de {NAME[k]}')
# ---- 9 TROQUEL
TR=[('#FF8FB0','#F2557F','#5A0F2E'),('#FFD45A','#FFA81F','#4A2602'),('#C9B6FF','#9273EE','#2A1266'),('#FFB08A','#F2643C','#4A1206'),('#A9E3F0','#4FB0D0','#06364A'),('#F6E6B8','#E8C877','#3E2A08'),('#FF9A8A','#E23A4A','#4A0614'),('#BFEBC9','#6CC48C','#0A3B24')]
SH=dict(esp=('M0 0C-26 -10 -46 -50 0 -104Z','M0 0C26 -10 46 -50 0 -104Z'),mon=('M0 0C-20 10 -47 -4 -49 -36C-51 -70 -26 -92 0 -104Z','M0 0C20 10 47 -4 49 -36C51 -70 26 -92 0 -104Z'),pot=('M0 0C-8 13 -38 16 -47 -8C-56 -38 -26 -72 0 -100Z','M0 0C8 13 38 16 47 -8C56 -38 26 -72 0 -100Z'))
SH['peq']=SH['pot']
def troquel(k,p,n,c):
    b1,b2,ink=p;hoy=n=='HOY';d=lg('a',[(0,b1),(1,b2)])
    fs=230 if not hoy else (118 if k!='esp' else 104);cy=250 if not hoy else 214;cx=172
    ho=''
    if k=='mon': ho=''.join(f'<path d="{ell(*h)}" fill="#000"/>' for h in(((312,128,24,9,-32),(318,214,25,9,-27),(82,192,25,9,28),(104,112,20,8,26)) if not hoy else ((104,106,20,8,26),(300,246,24,8,-27))))
    d+=f'<mask id="m"><rect width="{W}" height="{H}" fill="#fff"/><text x="{cx+ (18 if hoy else 0)}" y="{cy}" font-size="{fs}" text-anchor="middle" fill="#000" transform="rotate({8 if not hoy else -6} {cx} 170)" style="font-family:Gabarito,sans-serif;font-weight:900">{n}</text>{ho}</mask>'
    rot,s,bx,by,sx=dict(esp=(-10,3.6,214,356,4.9),mon=(-10,3.55,214,352,3.55),pot=(184,3.35,200,34,3.3),peq=(172,3.1,176,40,3.1))[k]
    L=lambda a_,b_:G(bx,by,rot,s,P(SH[k][0],a_)+P(SH[k][1],b_),sx)
    rr=math.radians(rot);tx_,ty_=bx+math.sin(rr)*104*s,by-math.cos(rr)*104*s
    d+=f'<clipPath id="q"><path d="{SH[k][0]}{SH[k][1]}" transform="translate({bx} {by}) rotate({rot}) scale({sx} {s})"/></clipPath>';ve=S(f'M{bx} {by}L{tx_:.0f} {ty_:.0f}',c[2],5)
    if k in('esp','mon'): ve+=S('M210 318C150 300 90 262 44 214M196 236C250 220 300 190 350 160M206 296C260 290 320 262 366 222M184 150C220 134 270 108 306 84M190 200C130 190 80 160 40 130',c[2],2.6,'opacity=".55"')
    else: ve+=S('M196 90C140 84 90 96 50 120M196 90C250 84 300 96 340 120M194 180C150 180 110 196 80 224M194 180C240 180 280 196 306 224',c[2],2.6,'opacity=".55"')
    a=P(FULL,'url(#a)')+f'<g transform="translate(6 10)" opacity=".25"><g mask="url(#m)">{L(ink,ink)}</g></g><g mask="url(#m)">{L(c[0],c[1])}<g clip-path="url(#q)">{ve}</g></g>'
    h=''
    if not hoy: h+=t(dict(esp=236,mon=258).get(k,282),dict(esp=252,mon=250).get(k,262),'día<br>queda' if n=='1' else 'días<br>quedan',24,'#FAFFE6' if k in('esp','mon') else ink)
    return widget(d,a,h+btn(ink,b1,k),f'Hoja de {NAME[k]} con {n} recortado')
# ---- 10 ÚLTIMA GOTA
UL=[('#FFE36A','#FFC22E','#0D5B3A','#FFF0A8'),('#FFC9B0','#FF8F78','#5A1420','#FFE6DA'),('#D6C8FF','#A78CF2','#2A1660','#EDE4FF'),('#BDEBE0','#74CDBE','#0A4A48','#E0FFF6'),('#FFC6DA','#F584AC','#5A0F38','#FFE3EE'),('#F4E9C4','#E2C98A','#4A3210','#FFF6DA'),('#FFB08A','#F2643C','#4A1206','#FFE3CC'),('#C6DBFB','#86A8EA','#142A60','#E6EFFF')]
def ultima(k,p,c,w='HOY',sub=None):
    b1,b2,ink,bt=p;d=lg('a',[(0,b1),(1,b2)])+lg('b',[(0,c[0]),(1,c[1])],(0,0,0,1))+lg('d',[(0,'#6FD3EE'),(1,'#1C7FB8')])
    s,sx,by=dict(esp=(2.36,4.7,34),mon=(2.3,3.1,38),pot=(2.42,3.05,40),peq=(2.2,2.7,62))[k]
    l,r_=SH[k];ho=''
    HL=((-41,-30,3,7,8),(-37,-55,3.4,7,24));hl=hr=''
    if k=='mon': hl=''.join(ell(*h) for h in HL);hr=''.join(ell(-x,y,a_,b_,-q) for x,y,a_,b_,q in HL)
    a=P(FULL,'url(#a)')+S(f'M190 {by+4}C196 {by-20} 216 6 240 -8',c[1],9)
    if k=='peq': a+=S('M206 20C236 10 262 14 284 24M200 26C176 8 150 8 126 20',c[1],5)+G(280,20,112,.62,heart(*c))+G(130,18,-112,.62,heart(*c))
    a+=G(190,by,180,s,P(l+hl,c[1],'fill-rule="evenodd"')+P(r_+hr,'url(#b)','fill-rule="evenodd"'),sx)
    a+=P('M190 276C196 290 206 296 206 306A16 16 0 0 1 174 306C174 296 184 290 190 276Z','url(#d)')+El(184,304,3.4,5,'#E4F8FF')
    yy=dict(pot=84,peq=98).get(k,104)
    sub=sub or ('toca '+NAME[k].lower())
    return widget(d,a,tc(190,yy,260,w,82,'#FAFFE6',wt=900)+tc(190,yy+86,160,sub,24,'#FAFFE6',wt=700)+B(22,330,336,62,ink,bt,29),f'Hoja de {NAME[k]} con una gota en la punta')
# ---- 11 DIAGONAL
DI=[('#F2D24B','#EDB92E','#1B3B33','#F6E77A'),('#FFB7A0','#FF8E78','#5A1230','#FFDCC9'),('#D9C9FF','#B79CF7','#2A1660','#E9DEFF'),('#BFEBDD','#86D3C0','#0C3F4A','#D3F7EC'),('#FFC9DC','#F794B8','#15463C','#FFE0EB'),('#FFE0B0','#FFBE6A','#3A2A72','#FFE7C4'),('#CFE3FF','#9CBDF2','#6A1E2E','#FFE1DC'),('#E6F2A8','#C3DB62','#4A1E4A','#F3F9C9')]
def diag(k,p,a1,b1,c):
    y1,y2,dk,lt=p;d=lg('a',[(0,y1),(1,y2)]);a=P(FULL,'url(#a)')+P('M0 410L380 30V410Z',dk);an=42
    if k=='len': a+=G(24,440,40,5.1,snake(*c),2.9)
    elif k=='esp': a+=G(30,432,an,4.9,spath(*c),2.5)
    elif k=='mon': a+=S('M-10 440L70 360',c[1],10)+G(62,366,an,3.7,monst(*c),1.75)
    elif k=='pot': a+=S('M-10 440L84 346',c[1],10)+G(76,350,an,3.5,heart(*c),1.75)
    elif k=='peq':
        a+=S('M-10 430C80 360 90 300 170 236S290 130 390 20',c[1],7)+''.join(G(x,y,r_,.8,heart(*c)) for x,y,r_ in((40,382,-60),(108,300,-50),(136,262,124),(180,228,-44),(214,196,130),(258,152,-50),(290,122,122),(338,72,-40)))
    else: a+=palm(c[0],14,404,352,52,16,86,22,.075,7)
    return widget(d,a,t(28,30,a1,42,dk)+t(178,360-34*(b1.count('<br>')+1),b1,33,lt,'text-align:right;',172)+t(100,366,pie(k),20,lt,'text-align:right;',250,wt=600),f'Hoja de {NAME[k]} en diagonal')
# ---- 12 CORTINA / marco
CO=[('#F4B8A6','#E9788A','#4A0F24','#C9677A'),('#FFE9A8','#FFC24A','#4A2A02','#E0A040'),('#D9CCFF','#A68CF2','#26124F','#8A6FD9'),('#C4E8F0','#7CBFD4','#08303F','#5CA3BA'),('#E9F5C0','#B8DB74','#1E3A0E','#94BD54'),('#FFD0DE','#F78FAF','#4A0A28','#DB6E92'),('#FFD2B0','#F98A5E','#4A1606','#DB6A40'),('#CFEFDD','#86CFAE','#0A3A2A','#62B08E')]
def cortina(k,p,phrase,c):
    b1,b2,ink,far=p;d=lg('a',[(0,b1),(1,b2)]);a=P(FULL,'url(#a)');f3=(far,far,b1);c2=(c[1],c[1],c[0]);cy=196
    if k in('pot','peq'):
        s,st_=(.62,36) if k=='pot' else (.42,26)
        for i,(x,L) in enumerate(((40,300),(96,190),(160,96),(224,84),(290,170),(354,270))): a+=hang(x,-14,L,f3,s*.85,i+20,st_+2)
        for i,(x,L) in enumerate(((4,392),(52,250),(108,140),(176,64),(238,72),(304,150),(346,232),(384,400))): a+=hang(x,-20,L,c if i%2 else c2,s,i,st_)
    elif k=='mon':
        for x,y,r_,s in((60,-10,150,1.3),(300,-10,205,1.3),(190,-30,176,1.2)): a+=G(x,y,r_,s,monst(*f3))
        for i,(x,y,r_,s) in enumerate(((-20,40,120,1.5),(400,30,238,1.5),(-24,190,96,1.3),(404,180,262,1.3),(110,-30,166,1.15),(268,-30,192,1.15),(-20,330,74,1.15),(402,330,288,1.15))): a+=G(x,y,r_,s,monst(*(c if i%2 else c2)))
    elif k=='are':
        for x,y,x1,y1,bd in((-20,-10,200,120,-40),(400,-10,180,116,40)): a+=palm(far,x,y,x1,y1,bd,70,15,.09,5)
        for i,(x,y,x1,y1,bd) in enumerate(((-20,10,86,236,-40),(400,10,296,232,40),(40,-30,190,96,-30),(340,-30,196,100,30),(-20,150,54,360,-24),(400,150,330,360,24))): a+=palm(c[i//2%2],x,y,x1,y1,bd,62,15,.09,5)
    elif k=='len':
        cy=40
        for x,r_,s in((60,-6,1.9),(140,2,1.5),(236,-2,1.55),(320,6,1.95)): a+=G(x,430,r_,s,snake(far,b2,far),s*.95)
        for i,(x,r_,s) in enumerate(((10,-8,2.3),(98,-3,1.7),(188,1,1.5),(280,4,1.75),(370,8,2.35))): a+=G(x,436,r_,s,snake(*(c if i%2 else (c[1],'#0B3B2E',c[2]))),s*.95)
    else:
        cy=44
        for x,r_,s in((50,-14,2.1),(190,0,1.7),(330,14,2.1)): a+=G(x,430,r_,s,spath(*f3))
        for i,(x,r_,s) in enumerate(((0,-18,2.5),(90,-8,1.9),(290,8,1.9),(380,18,2.5),(190,2,1.5))): a+=G(x,436,r_,s,spath(*(c if i%2 else c2)))
        for x,y,r_ in((100,268,-10),(196,300,3),(290,262,10)): a+=S(f'M{x} {y}V420',c[1],5)+G(x,y,r_,.72,flor('#FFFFFF','#E3EEDC','#F5C33B','#D79A1C'))
    fz=43 if k!='are' else 37;n_=phrase.count('<br>')+1;cy=cy-8 if cy>100 else cy-8
    return widget(d,a,tc(192 if k!='esp' else 190,cy,230 if cy>100 else 320,phrase,fz,ink)+tc(192 if k!='esp' else 190,cy+n_*fz*1.02+9,200 if cy>100 else 320,pie(k,'<br>' if cy>100 else ' · '),21,ink,wt=600),f'Cortina de {NAME[k]}')
# ---- recoloreado de las que solo encajan con una planta
def rec(html,m):
    for i,(o,n) in enumerate(m.items()): html=html.replace(o,f'@@{i}@@')
    for i,(o,n) in enumerate(m.items()): html=html.replace(f'@@{i}@@',n)
    return html
gsrc=open('gen.py').read();ns={};exec(gsrc[:gsrc.index("BR=\"'Bricolage")],ns);inj=ns['inj']
CT=itertools.count()
def uniq(h):
    n=f'w{next(CT)}'
    h=re.sub(r'\bid="([\w]+)"',lambda m:f'id="{n}{m.group(1)}"',h);h=re.sub(r'url\(#([\w]+)\)',lambda m:f'url(#{n}{m.group(1)})',h)
    return re.sub(r'href="#([\w]+)"',lambda m:f'href="#{n}{m.group(1)}"',h)
exec(open('lote.py').read())
