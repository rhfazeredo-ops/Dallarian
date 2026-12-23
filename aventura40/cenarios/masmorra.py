"""Interior das masmorras: python3 masmorra.py dg_<id> [t]. Cada masmorra tem a sua planta (PL); a última sala é sempre a do chefe. Paredes altas atrás e baixas na frente."""
import os,sys,json as _j
ID=sys.argv[1]; os.environ['TAM']=dict(minas='2700x1400',tecela='1944x1944',templo='1944x2160',abadia='1728x2592',forja='2700x1512',inverno='2160x2160',tumba='2160x2160',coral='2700x1512',colmeia='2160x1944',santuario='2160x2160',necropole='2592x1728',cidadela='2160x2376',covil='3024x2376')[ID[3:]]; os.environ['LEVE']='1'
from kit import *
random.seed(sum(map(ord,ID))*13); K=ID[3:]; MU=_j.load(open('/home/claude/dallarian/aventura40/mundo.json'))
# piso 4 tons, junta, parede, topo, poça, enfeites
TM=dict(
 minas=dict(p=[(112,84,66),(130,98,74),(148,114,86),(166,130,98)],j=(84,62,54),w=(96,76,72),t=(62,50,56),liso=1,e=['escora','caixa','rocha','tocha','trilho']),tecela=dict(p=[(74,62,80),(88,74,92),(104,88,106),(120,104,120)],j=(52,42,62),w=(70,58,80),t=(44,36,56),liso=1,e=['teia','ovo','ossos','tocha','rocha']),
 templo=dict(p=[(72,98,88),(86,114,98),(102,132,112),(120,150,128)],j=(48,70,68),w=(76,104,98),t=(44,64,68),ag=[(40,96,92),(56,122,112),(96,164,146)],e=['coluna','junco','tocha','vaso']),abadia=dict(p=[(96,92,112),(112,108,128),(130,126,146),(148,146,164)],j=(68,64,84),w=(98,92,116),t=(58,52,76),e=['banco','vela','tumulo','coluna','tocha']),
 forja=dict(p=[(82,62,70),(98,74,80),(114,88,92),(130,104,104)],j=(56,42,52),w=(90,64,70),t=(52,38,48),ag=[(255,206,84),(255,146,44),(236,84,34)],e=['bigorna','tocha','corrente','rocha']),inverno=dict(p=[(158,186,214),(180,206,230),(204,226,242),(226,242,252)],j=(122,152,190),w=(140,176,214),t=(96,130,178),e=['cristal','cristal','coluna','tocha']),
 tumba=dict(p=[(190,152,98),(208,172,116),(224,190,134),(238,208,154)],j=(150,114,74),w=(198,160,106),t=(136,102,72),e=['estatua','vaso','coluna','tocha']),coral=dict(p=[(82,126,146),(98,146,162),(118,166,178),(140,188,194)],j=(58,96,122),w=(80,120,150),t=(50,80,114),ag=[(40,110,150),(60,146,180),(110,200,210)],e=['coral','coral','coluna','tocha']),
 colmeia=dict(p=[(92,70,110),(108,84,128),(126,100,146),(146,120,166)],j=(66,48,84),w=(94,66,110),t=(58,40,76),liso=1,e=['cogu','cogu','ovo','tocha']),santuario=dict(p=[(112,104,158),(130,122,178),(150,144,198),(174,170,216)],j=(80,72,124),w=(116,104,168),t=(74,62,122),e=['cristal','cristal','coluna','tocha']),
 necropole=dict(p=[(142,130,116),(160,148,132),(178,168,150),(196,188,170)],j=(108,96,90),w=(136,122,114),t=(84,72,78),e=['ossos','tumulo','vela','tocha']),cidadela=dict(p=[(92,104,148),(108,122,168),(128,144,190),(152,170,212)],j=(64,74,116),w=(98,112,164),t=(58,66,112),e=['estatua','coluna','cristal','tocha']),
 covil=dict(p=[(96,52,60),(114,62,68),(134,76,76),(154,92,86)],j=(66,34,46),w=(104,52,60),t=(56,28,42),ag=[(255,206,84),(255,146,44),(236,84,34)],liso=1,e=['ovo','ossos','rocha','tocha']))[K]
# ---- plantas: formas ('r' reta, 'e' redonda, 'c' caverna, 'o' octógono, 'h' hexágono, 'l' corredor por pontos, 'x' buraco reto, 'y' buraco redondo)
def oval(a,b,w,h,n=28,i0=0,i1=1): return [(a+w*math.sin(i0*6.2832+(i1-i0)*6.2832*k/n),b-h*math.cos(i0*6.2832+(i1-i0)*6.2832*k/n)) for k in range(n+1)]
C_='c'; ROCHA=K in('minas','tecela','coral','colmeia','covil'); CEU=K=='cidadela'; ENT='s'; TRI=None; POC=[]; FAI=[]; CAR=[]
if K=='minas':   # rede de túneis com trilho; entra pelo oeste, chefe no fundo leste
    ENT='w'; TRI=[(-27,-7),(-18,-7),(-9,1),(0,-2),(8,3),(17,2)]; SALAS=[(-19,-7,3.8,4),(-12,12,6,4.6),(0,-2,5.4,5),(3,-14,6.4,4),(7,14,5.6,4),(17,1,7,9)]; F=[('l',TRI,2.0),('l',[(-9,1),(-13,7),(-12,12)],1.6),('l',[(0,-2),(1,-8),(3,-14)],1.6),('l',[(5,1),(8,8),(7,14)],1.6),('l',[(3,-14),(13,-14),(17,-8)],1.5)]+[('c',*q) for q in SALAS]
if K=='tecela':   # teia: anel em volta do ninho, que só abre pelo norte
    SALAS=[(0,-22,4.2,3.6),(-13,-9,4.4,5),(13,-9,4.4,5),(-13,12,4.4,5),(13,12,4.4,5),(0,1,7,8)]; F=[('l',oval(0,1,12.6,17.5),1.9),('l',[(0,-30),(0,-16)],1.8),('l',[(0,19),(0,6)],1.8)]+[('c',*q) for q in SALAS]
if K=='templo':   # praça alagada, travessia e altar
    SALAS=[(0,-26.5,4.6,3),(0,-13,12,8),(-14,5,3.4,4),(14,5,3.4,4),(0,5,9,3.4),(0,20,12.5,8.6)]; F=[('r',*q) for q in SALAS]+[('l',[(0,-32),(0,-18)],2),('l',[(0,-7),(0,3)],2),('l',[(-15,5),(15,5)],1.7),('l',[(0,5),(0,14)],2.2)]; POC=[(-6.2,-13,3.6,4.6),(6.2,-13,3.6,4.6),(-8.6,20,2.6,4.6),(8.6,20,2.6,4.6)]
if K=='abadia':   # igreja: nave comprida, braços e abside redonda
    SALAS=[(0,-32,5.6,3.4),(0,-17,6.6,9),(-11,-16,3.2,4.2),(11,6,4,4.6),(-11,6,4,4.6),(0,3,6.6,9),(0,24.5,9.4,9.6)]; F=[('r',0,-8,6.6,21),('r',*SALAS[0]),('l',[(0,-39),(0,-26)],2),('r',0,6,14,2.6),('o',*SALAS[2]),('l',[(-12,-16),(-5,-16)],1.5),('o',11,-16,3.2,4.2),('l',[(12,-16),(5,-16)],1.5),('r',*SALAS[3]),('r',*SALAS[4]),('l',[(0,10),(0,20)],3),('e',*SALAS[6])]; CAR=[(0,-34,30)]
if K=='forja':   # três plataformas cortadas por rios de lava, com pontes em zigue-zague
    SALAS=[(-18,-14.5,4.5,4.4),(4,-14.5,9,4.4),(16,-.5,6,3.6),(-6,-.5,9,3.6),(-17,12.5,5,4.6),(8,12.5,12,5.4)]; F=[('r',0,-.5,23.4,18.6),('l',[(-18,-24),(-18,-15)],2),('x',-23.4,-.5,1.6,3.2),('x',23.4,14,1.6,3.6)]; FAI=[(-7.6,1.7,16.5),(6.6,1.7,-17)]
if K=='inverno':   # palácio: salão, duas galerias e a sala do trono larga
    SALAS=[(0,-26,4.4,3),(0,-15,16.5,5.2),(-14,1,3.4,10),(14,1,3.4,10),(0,1,4.4,4.6),(0,18.5,17,8.6)]; F=[('r',*q) for q in SALAS]+[('l',[(0,-32),(0,-18)],2.2),('l',[(0,-12),(0,0)],1.8),('l',[(-14,-14),(-14,10)],1.8),('l',[(14,-14),(14,10)],1.8),('o',-16,-15,4,5),('o',16,-15,4,5)]; CAR=[(0,12.6,24)]
if K=='tumba':   # pirâmide: andares cada vez mais estreitos, subindo de um lado e do outro
    SALAS=[(0,-26,17.6,3),(0,-15.6,14.8,3.1),(0,-5.2,12,3.1),(0,5.2,9.2,3.1),(0,19.5,10,8.2)]; F=[('r',*q) for q in SALAS]+[('l',[(0,-32),(0,-25)],2),('l',[(13.4,-26),(13.4,-15.6)],1.5),('l',[(-10.6,-15.6),(-10.6,-5.2)],1.5),('l',[(7.8,-5.2),(7.8,5.2)],1.5),('l',[(-7,5.2),(-7,15)],1.5)]; CAR=[(0,14.4,25)]
if K=='coral':   # grutas redondas em curva, com poças
    CA=[(-19,-22),(-19,-14),(-9,-10),(-16,6),(-5,13),(4,0),(6,-14),(16,-10),(17,2)]; SALAS=[(-19,-14,4,4.6),(-9,-10,5,5.4),(-16,6,6,6),(-4.5,13.5,6,5),(4,0,5.2,5),(6,-14.5,5,4.6),(17,3.5,7,11)]; F=[('l',CA,1.7)]+[('c',*q) for q in SALAS]; POC=[(-17,8,2.4,1.8),(-3,15,2.2,1.6),(-10.5,-11.5,1.9,1.5),(5.6,1.6,1.8,1.5),(20,9,2.6,2.4),(14,-2,1.7,1.7)]
if K=='colmeia':   # favos
    q=(5.9,7.2); SALAS=[(0,-17,*q),(-11.6,-8.6,*q),(0,0,*q),(11.6,-8.6,*q),(-11.6,8.6,*q),(11.6,8.6,*q),(0,18.2,6.9,8)]; F=[('h',*q) for q in SALAS]+[('l',[(0,-29),(0,-18)],1.8)]+[('l',[SALAS[a][:2],SALAS[b][:2]],1.5) for a,b in((0,1),(1,2),(2,3),(3,5),(2,4),(4,6),(5,6))]
if K=='santuario':   # estrela: octógono no meio, quatro capelas nas pontas
    SALAS=[(0,-25.5,4,3.4),(0,-4,7.4,8.8),(-14,-16,4.6,5.6),(14,-16,4.6,5.6),(-14,8,4.6,5.6),(14,8,4.6,5.6),(0,20.5,9.4,9)]; F=[('o',*q) for q in SALAS]+[('l',[(0,-32),(0,-8)],1.9)]+[('l',[(0,-4),SALAS[i][:2]],2.1) for i in(2,3,4,5)]+[('l',[(0,-4),(0,17)],2.1)]
if K=='necropole':   # catacumbas: galerias em pente e o salão do lich atravessado no alto
    SALAS=[(-19,-18.5,3.6,3),(-19,-3,2.9,9.6),(-6.4,-5,2.9,8),(6.4,-5,2.9,8),(19,-3,2.9,9.6),(0,16.2,19,6.4)]; F=[('r',*q) for q in SALAS]+[('l',[(-19,-26),(-19,-18)],1.8),('l',[(-19,-17.5),(20,-17.5)],1.9),('l',[(-6.4,-17),(-6.4,-8)],1.5),('l',[(6.4,-17),(6.4,-8)],1.5),('l',[(19,-17),(19,14)],1.6),('l',[(-19,-16),(-19,14)],1.6)]
if K=='cidadela':   # plataformas redondas no céu, ligadas por pontes em espiral
    SALAS=[(0,-29,4.6,5),(13,-20.5,5.2,6),(14,-1,5,6),(5.4,18.5,5.4,6.4),(-10.5,18.5,5,6),(-13.8,-2,4.8,6),(.4,-2.2,6.8,8.6)]; F=[('e',*q) for q in SALAS]+[('l',[(0,-37),(0,-29)],1.6)]+[('l',[SALAS[i][:2],SALAS[i+1][:2]],1.85) for i in range(6)]
if K=='covil':   # caverna colossal: três guardas e o ninho do dragão
    SALAS=[(0,-27,6,4.6),(0,-11,7,6.4),(-17.5,-13,7.6,8.4),(17.5,-13,7.6,8.4),(0,-11,7,6.4),(0,14.5,23,15)]; F=[('c',*q) for q in SALAS]+[('l',[(0,-36),(0,-26)],2.4),('l',[(0,-27),(-13,-20),(-18,-13)],2.2),('l',[(0,-27),(13,-20),(18,-13)],2.2),('l',[(0,-27),(0,-11)],2.2),('l',[(0,-11),(0,4)],2.6),('l',[(-17.5,-13),(-15,4)],2.2),('l',[(17.5,-13),(15,4)],2.2)]; POC=[(-16,17,4.6,5),(16,17,4.6,5),(-9,25,3.4,2.4),(9,25,3.4,2.4),(-20,-16,2.6,2.6),(20.5,-16,2.6,2.6)]
NC=len(SALAS)-1
def dep(q,x,y):
    k=q[0]
    if k=='l':
        m=9e9
        for (a,b),(c,d) in zip(q[1],q[1][1:]): u=max(0,min(1,((x-a)*(c-a)+(y-b)*(d-b))/max(1e-6,(c-a)**2+(d-b)**2))); m=min(m,math.hypot(x-a-(c-a)*u,y-b-(d-b)*u))
        return q[2]+(fbm(x,y,.5,6)*.7 if ROCHA else 0)-m
    a,b,w,h=q[1:5]; dx,dy=abs(x-a),abs(y-b)
    if k in 'rx': return min(w-dx,h-dy)
    if k=='o': return min(w-dx,h-dy,(w*.72*h-dx*h*.72-dy*w*.72+w*h*.27)/math.hypot(w,h)*1.1)
    if k=='h': return min(h*.88-dy,(w-dx-dy*w/h*.52)*.88)
    return (1-math.hypot(dx/w,dy/h))*min(w,h)+(fbm(x,y,.45,3)*1.3 if k=='c' else 0)
AD=[q for q in F if q[0]!='x']; RE_=[q for q in F if q[0]=='x']
borda=lambda x,y:min(max(dep(q,x,y) for q in AD),*[-dep(q,x,y) for q in RE_],9e9) if RE_ else max(dep(q,x,y) for q in AD)
den=lambda x,y,f=0:borda(x,y)>-f
noc=lambda x,y,f=0:any(q[0]=='l' and dep(q,x,y)>-f for q in AD)
if TM.get('ag') and K=='templo': pass
def faixa(x,y):   # rio de lava atravessando, com uma ponte
    m=-9
    for yy,w,px in FAI:
        if abs(x-px)>2.6: m=max(m,(w-abs(y-yy-math.sin(x*.35)*.5))/w)
    return m
ag=lambda x,y:max([1-math.hypot((x-a)/w,(y-b)/h)+fbm(x,y,.8,4)*.3*(1 if ROCHA or K=='forja' else .15) for a,b,w,h in POC]+[faixa(x,y)] or [-9])
if os.environ.get('PLANTA'):   # só o desenho da planta, sem render
    from PIL import Image as Im; q=.3; W_=int(LX*2/q); H_=int(LY*2/q); I_=Im.new('RGB',(W_,H_),(30,26,40)); P_=I_.load()
    for i in range(W_):
        for j in range(H_):
            x,y=-LX+i*q,LY-j*q
            if den(x,y): P_[i,j]=(250,120,40) if ag(x,y)>-.05 else (170,160,190)
    for n,(a,b,w,h) in enumerate(SALAS):
        for d in range(-3,4): 
            for u in range(-3,4): P_[max(0,min(W_-1,int((a+LX)/q)+d)),max(0,min(H_-1,int((LY-b)/q)+u))]=(230,40,60) if n==NC else (60,200,90)
    I_.resize((W_*2,int(H_*2*.6428))).save(f'/tmp/pl_{K}.png'); sys.exit()
PI_=TM['p']; TAP=(66,92,168) if K=='inverno' else (150,44,52)
def f(x,y,r):
    for yy,w,px in FAI:   # tabuleiro de ferro das pontes
        if abs(x-px)<2.45 and abs(y-yy)<w+.7: return ((58,48,60) if y%.7<.1 or abs(abs(x-px)-2.1)<.09 else (124,110,124) if math.floor(y/.7)%2 else (110,96,112)),.02
    if not den(x,y,.95 if CEU else .1):
        if CEU: q=fbm(x*.6,y,.35,9); return ((222,232,250) if q>.34 else (176,196,236) if q>.2 else (116,144,214) if q>-.15 else (92,118,196)),-.8
        return TM['t'],0
    w=ag(x,y)
    if w>0: q=fbm(x,y*1.4,1.1,8); return TM['ag'][0 if q<0 else 2 if q>.34 else 1],-.3
    if w>-.16: return TM['j'],0
    n=fbm(x,y,.4)*.7+fbm(x,y,1.6,5)*.3
    for a,y0,y1 in CAR:
        if abs(x-a)<1.25 and y0<y<y1: return (TAP if abs(x-a)<1.0 else (226,176,76)),0
    if TRI:
        z=2.0+fbm(x,y,.5,6)*.7-dep(('l',TRI,2.0),x,y); 
        if abs(z-.42)<.07: return (150,150,164),.03
        if z<.72 and (x*1.3+y*.4)%.8<.24: return (96,64,48),.02
    if TM.get('liso'): return PI_[max(0,min(3,int((n+.5)*4)))],.05*fbm(x,y,.6,2)
    j=math.floor(y/1.0); u=x/1.2+(j%2)*.5; h=(math.floor(u)*7919+j*104729)%97
    # linha mais larga que o passo da malha do chão, senão ela some
    if y%1.0<.087 or u%1<.067: return TM['j'],0
    return PI_[max(0,min(3,1+(h>40)+(h>85)-(n<-.3)))],0
WM=matr('pw',[tuple(int(v*k) for v in TM['w']) for k in(.86,1,1.14)],1.1); TP=mat('pt',TM['t']); TP2=mat('pt2',tuple(int(v*1.25) for v in TM['t']))
chao(f)
g=1.4; N=int(LX*2/g)+4; M_=int(LY*2/g)+4
for i in range(N):
    for j in range(M_):
        x,y=-LX-1.33+i*g,-LY-1+j*g
        if den(x,y): continue
        viz=[den(x+a*g,y+b*g) for a in(-1,0,1) for b in(-1,0,1)]
        if not any(viz): continue
        sul=den(x,y-g); nor=den(x,y+g); h=2.3 if sul else .55 if nor or not(den(x-g,y) or den(x+g,y) or sul or den(x-g,y-g) or den(x+g,y-g)) else 1.5
        s=Peca()
        if CEU: s.cx(x,y,-.3,g+.02,g+.02,.9,WM).cx(x,y,.2,g+.06,g+.06,.14,TP2); (i+j)%3==0 and s.cx(x,y,.5,.42,.42,.6,WM).cx(x,y,.84,.56,.56,.12,TP2)
        elif ROCHA: h*=rs(.85,1.2); s.pedra(x+rs(-.12,.12),y+rs(-.1,.1),h*.36,(g*.78,g*.74,h*.7),WM,.2); h>1 and s.pedra(x+rs(-.3,.3),y+.1,h*.86,(g*.5,g*.46,h*.26),TP2,.2)
        else:
            s.cx(x,y,h/2,g+.02,g+.02,h,WM).cx(x,y,h+.05,g+.06,g+.06,.12,TP2 if h>1 else TP)
            if sul: s.cx(x,y-g/2-.03,.12,g,.08,.24,TP2)
        s.fecha('muro',y-g/2,['r',x-g/2,y-g/2,x+g/2,y+g/2])
for yy,w,px in FAI:   # pontes de ferro sobre a lava
    for l in(-1,1): Peca().cx(px+l*2.5,yy,.45,.2,w*2+1.4,.9,FER).fecha('ponte',yy-w,['r',px+l*2.5-.12,yy-w-.6,px+l*2.5+.12,yy+w+.6])
LON_=[mat('band',(150,44,52)),mat('teia',(226,226,236)),mat('ovo',(222,214,196))]
def tocha(x,y): braseiro(x,y)
def enf(k,x,y):
    if k=='tocha': braseiro(x,y)
    if k=='rocha': rocha(x,y,rs(.35,.6))
    if k=='escora': s=Peca(); [s.cx(x+l*.7,y,.95,.18,.18,1.9,MAE) for l in(-1,1)]; s.cx(x,y,1.95,1.9,.22,.2,MAD).cil(x,y-.12,1.5,.08,.16,FOGO,.05,7).fecha('escora',y-.1,['c',x-.7,y,.14]); COL.append(['c',x+.7,y,.14]); BR.append((x,y,1.5,'l'))
    if k=='caixa': s=Peca(); caixote(s,x,y); caixote(s,x+.5,y+.1,.45); barril(s,x-.55,y); s.fecha('caixas',y-.25,['r',x-.8,y-.25,x+.75,y+.3])
    if k=='trilho': s=Peca().cx(x,y,.42,.9,.6,.5,FER).cx(x,y,.7,.7,.45,.12,OURO if 'OURO' in globals() else PALHA); [s.cil(x+a,y+b,.0,.12,.24,TRO,.12,8) for a in(-.3,.3) for b in(-.3,.3)]; s.fecha('vagao',y-.3,['r',x-.5,y-.35,x+.5,y+.35])
    if k=='teia': s=Peca(); [s.linha([(x,y,.04),(x+math.cos(a)*1.3,y+math.sin(a)*1.1,.04)],.018,LON_[1],4) for a in[q*.785 for q in range(8)]]; [s.linha([(x+math.cos(a)*r,y+math.sin(a)*r*.85,.04) for a in[q*.785 for q in range(9)]],.014,LON_[1],4) for r in(.45,.8,1.15)]; s.fecha('teia')
    if k=='ovo': s=Peca(); [s.pedra(x+a,y+b,.2,(.17,.17,.24),LON_[2],.04) for a,b in((-.25,0),(.22,.08),(0,-.2))]; s.fecha('ovos',y-.3,['c',x,y,.4])
    if k=='ossos': costelas(x,y-.6,.55) if random.random()<.4 else [Peca().pedra(x,y,.13,(.15,.17,.14),LON_[2],.04).linha([(x-.4,y-.2,.05),(x-.05,y-.32,.05)],.04,LON_[2]).linha([(x+.2,y+.1,.05),(x+.5,y+.24,.05)],.04,LON_[2]).fecha('ossos')]
    if k=='coluna': coluna(x,y,rs(1.6,2.6))
    if k=='vaso': s=Peca(); [s.cil(x+a,y+b,0,.1,.18,PALHA,.18,10).cil(x+a,y+b,.18,.18,.2,PALHA,.09,10) for a,b in((0,0),(.4,.12))]; s.fecha('vasos',y-.2,['r',x-.2,y-.2,x+.6,y+.3])
    if k=='junco': junco(x,y)
    if k=='tumulo': tumulo(x,y,0)
    if k=='vela': s=Peca(); [s.cil(x+a,y+b,0,.05,h,PAR,.045,8).cil(x+a,y+b,h,.035,.09,FOGO,0,6) for a,b,h in((0,0,.35),(.16,.05,.22),(-.12,.08,.28))]; s.fecha('velas',y-.1,['c',x,y,.15]); BR.append((x,y,.4,'l'))
    if k=='banco': Peca().cx(x,y,.25,1.4,.26,.06,MAD).cx(x,y-.14,.42,1.4,.06,.36,MAD).cx(x-.6,y,.14,.06,.24,.28,MAE).cx(x+.6,y,.14,.06,.24,.28,MAE).fecha('banco',y-.16,['r',x-.7,y-.16,x+.7,y+.14])
    if k=='bigorna': Peca().cil(x,y,0,.24,.44,TRO,.24,10).cx(x,y,.54,.62,.24,.16,FER).cx(x,y,.45,.3,.2,.1,FER).fecha('bigorna',y-.2,['c',x,y,.28])
    if k=='corrente': Peca().cx(x,y,.3,.9,.6,.6,PED).cx(x,y,.63,.74,.46,.06,FOGO).fecha('braseira',y-.3,['r',x-.45,y-.3,x+.45,y+.3]); BR.append((x,y,.7,'b'))
    if k=='estatua': Peca().cx(x,y,.3,1.0,.9,.6,PED).cil(x,y,.6,.36,1.5,PED2,.26,10).pedra(x,y,2.3,(.28,.28,.3),PED2,.06).cx(x,y-.38,1.4,.1,.1,1.6,FER).fecha('estatua',y-.45,['r',x-.5,y-.5,x+.5,y+.5])
    if k=='cristal': cristal(x,y,rs(.7,1.1),random.choice(CRIS))
    if k=='coral': coral(x,y,rs(.8,1.2),random.choice(COR))
    if k=='cogu': gcogu(x,y,rs(.7,1.1),random.choice(CHAP))
    if k=='neve': s=Peca(); s.pedra(x,y,.05,(.7,.5,.16),PAR,.1); s.fecha('neve')
OC=[]; bx,by,bw,bh=SALAS[NC]; red=lambda n:.62 if not any(q[0]=='r' and q[1:5]==tuple(SALAS[n]) for q in AD) else None
def poe(k,x,y,f=2.0):
    if den(x,y,-(.7 if f==1 or k=='tocha' else 1.35)) and ag(x,y)<-.5 and all(math.hypot(x-u,y-v)>f for u,v in OC): OC.append((x,y)); enf(k,x,y); return 1
for n,(a,b,w,h) in enumerate(SALAS):
    for l in(-1,1): z=red(n); poe('tocha',a+l*(w*z if z else w-.9),b+(h*z if z else h-.9))
if K=='abadia':
    for y in range(-26,12,5): [poe('coluna',l*5.3,y,1) for l in(-1,1)]
    for y in(-22.5,-19,-15.5,-12,-8.5): [poe('banco',l*3.2,y,1) for l in(-1,1)]
if K=='templo': [poe('coluna',l*(2.2+k*3.6),y,1) for l in(-1,1) for k in(0,2) for y in(-19,13.4)]
if K=='forja': [poe('bigorna' if k%2 else 'corrente',x,y,1) for k,(x,y) in enumerate(((-3,12),(3,16),(13,16),(17,10),(-11,-1),(-1,1),(10,.5),(20,-1),(-9,-16),(1,-12.5),(9,-16.5),(16,-13)))]
if K=='necropole': [poe('tumulo',a+l*1.9,b-h+2.8+k*2.6,1) for a,b,w,h in SALAS[1:5] for l in(-1,1) for k in range(int((h*2-1.6)/2.6))]
if K=='inverno': [poe('coluna',l*4.2,y,1) for l in(-1,1) for y in(12.5,17,21.5)]; [poe('coluna',x,-15+l*3.4,1) for x in(-9,-4.5,4.5,9) for l in(-1,1)]
if K=='tumba': [poe('estatua',l*x,b+1.6,1) for (a,b,w,h) in SALAS[:4] for x in(w*.32,w*.66) for l in(-1,1)]; [poe('estatua',l*4,y,1) for l in(-1,1) for y in(15,19,23)]
if K=='santuario': [poe('cristal',a+l*w*.72,b+m*h*.34,1) for a,b,w,h in SALAS[1:] for l in(-1,1) for m in(-1,1)]
if K=='cidadela': [poe('estatua',bx+l*4.6,by+m*4,1) for l in(-1,1) for m in(-1,1)]
if K=='tecela': [poe('ovo',bx+math.cos(a)*5.2,by+math.sin(a)*6,1) for a in(.3,1,2.1,2.8,3.6,4.3,5.1,5.9)]
if K=='covil': [poe('ovo',bx+math.cos(a)*15,by+math.sin(a)*9,1) for a in(.4,.9,2.2,2.7,3.5,4.1,5.3,5.8)]; costelas(-6,4,1.3); costelas(7,3.4,1.1)
for n,(a,b,w,h) in enumerate(SALAS):
    for _ in range(3 if n==0 else 5 if n<NC else 10):
        for _t in range(60):
            x,y=a+rs(-w+.8,w-.8),b+rs(-h+.8,h-.9)
            if borda(x,y)<2.1 and not noc(x,y,.9) and not any(abs(x-c[0])<2 and c[1]<y<c[2] for c in CAR) and poe(random.choice([e for e in TM['e'] if e!='tocha']),x,y,2.7): break
if K in('templo','abadia','forja','inverno','tumba','santuario','necropole','cidadela','colmeia'): altar(bx,by+bh*(.7 if red(NC) is None else .6))
anda=lambda x,y:borda(x,y)>.12 and den(x,y) and ag(x,y)<-.05
e={'s':(next((q[1][0][0] for q in F if q[0]=='l' and min(p[1] for p in q[1])<=-LY+1.5),0),-LY+1.7),'w':(-LX+1.6,TRI[0][1] if TRI else 0)}[ENT]; AG=[(rs(a-w,a+w),rs(b-h,b+h),-.3) for a,b,w,h in POC for _ in range(14)]+[(rs(-22,22),yy+rs(-w,w),-.3) for yy,w,px in FAI for _ in range(40)]
SD=saida(e[0]-1.9,-LY-2,e[0]+1.9,-LY+.7,'@volta') if ENT=='s' else saida(-LX-2,e[1]-2.2,-LX+.7,e[1]+2.2,'@volta')
IN=(e[0],e[1]+1.4) if ENT=='s' else (e[0]+1.4,e[1])
viv=[(255,150,50),(236,92,98),(250,214,96),(108,200,226)]+(TM.get('ag') or [])
fecha(ID,anda,viv,IN,n=56,agua=AG,entradas={'*':[PX_(IN[0]),PY_(IN[1]),4 if ENT=='s' else 2]},saidas=[SD],nome=ID,sub='',dg=1,
 salas=[[PX_(a),PY_(b),round(w*54),round(h*54*.643)] for a,b,w,h in SALAS],cor='#%02x%02x%02x'%((92,118,196) if CEU else TM['t']),tipoagua='lava' if K in('forja','covil') else 'rio')
