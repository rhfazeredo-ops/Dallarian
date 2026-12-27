# Templos das vilas (um por povo; onde fica quem vende poção). Gera templos.png + templos_i.json {nome:[x,w,h,ax,ay]}: ax,ay = meio da porta, no chão
import os,sys; MODO=[a for a in sys.argv[1:] if a in('t','r')]; SO='norte' in sys.argv; os.environ['TAM']='700x760' if SO else '1500x1300'; sys.argv=['templos.py']+MODO
from kit import *
import modelos4 as M4
from modelos4 import tom
random.seed(11); chao(lambda x,y,r:((90,120,80),0)); COL.clear(); BR.clear(); PORTAS.clear()
OURO=mat('ouro9',(236,182,76)); OUC=mat('ouroc9',(255,216,118)); ESC=mat('esc9',(34,26,36)); AGUA=mat('agua9',(96,206,226)); LUZ=mat('luz9',(150,230,255)); POC=mat('poc9',(232,60,84)); POA=mat('poa9',(70,130,240)); VDR=mat('vdr9',(214,238,248)); COR_=mat('cort9',(150,104,62))
MAR=M3('marm',(196,198,212),(216,216,224),(236,234,232),1.4); BRC=M3('brc',(222,220,214),(238,234,226),(250,246,238),1.2); PRT=M3('prt',(136,146,196),(158,168,212),(184,194,230),1.4); MRF=M3('mrf',(226,206,176),(240,226,198),(250,242,222),1.2); ARN=M3('arn',(214,168,110),(230,190,134),(242,210,160),1.2); RCH=M3('rch',(92,60,58),(112,74,66),(134,92,78),1.6); COU=M3('cour9',(104,58,46),(128,74,56),(152,92,66),2)
AZL=[mat('tz%d'%i,c) for i,c in enumerate(((58,72,168),(72,90,190),(48,60,148)))]; TEA=[mat('te%d'%i,c) for i,c in enumerate(((40,140,150),(54,162,168),(32,120,134)))]; RUB=[mat('ru%d'%i,c) for i,c in enumerate(((196,50,48),(216,66,54),(172,40,46)))]; DRD=[mat('dr%d'%i,c) for i,c in enumerate(((232,172,62),(246,194,84),(212,148,48)))]; SAG=[mat('sg%d'%i,c) for i,c in enumerate(((150,40,36),(124,34,34),(172,52,42)))]; AZT=[mat('at%d'%i,c) for i,c in enumerate(((36,118,196),(50,140,214),(28,98,172)))]
def el(s,x,y,z,e,m,n=12):   # elipsoide reto (sem giro sorteado)
    P=[(math.sin(math.pi*i/n),-math.cos(math.pi*i/n)) for i in range(n+1)]; v=[(x+e[0]*r*math.cos(k*math.tau/16),y+e[1]*r*math.sin(k*math.tau/16),z+e[2]*c) for r,c in P for k in range(16)]; return s.add(v,[(i*16+k,i*16+(k+1)%16,(i+1)*16+(k+1)%16,(i+1)*16+k) for i in range(n) for k in range(16)],m)
def cupula(s,x,y,z,r,ms,alt=1.0,n=18,gomos=1):   # cúpula em anéis
    k=7
    for i in range(k): a,b=i/k*math.pi/2,(i+1)/k*math.pi/2; s.cil(x,y,z+math.sin(a)*r*alt,r*math.cos(a),(math.sin(b)-math.sin(a))*r*alt,ms[i%len(ms)],r*math.cos(b) if i<k-1 else .02,n)
    q=max(4,round(r*1.57/.24)); Pf=[(r*1.01*math.cos(i/q*math.pi/2),z+math.sin(i/q*math.pi/2)*r*alt) for i in range(q)]+[(.03,z+r*alt)]
    with M4.quieto(int(abs(x*9+z*7))): M4.casca(s,x,y,Pf,ms,.25 if r>.8 else .17)
def bulbo(s,x,y,z,r,ms,n=16):   # cúpula em gota
    P=[(0,.82),(.18,1.0),(.42,1.04),(.7,.9),(.98,.62),(1.24,.34),(1.5,.12),(1.85,.02)]
    for i,((a,p),(b,q)) in enumerate(zip(P,P[1:])): s.cil(x,y,z+a*r,r*p,(b-a)*r,ms[i%len(ms)],r*q,n)
    f=lambda t:next(p+(q-p)*(t-a)/(b-a) for (a,p),(b,q) in zip(P,P[1:]) if t<=b+1e-6); q_=max(5,round(r*2.2/.24)); Pf=[(r*1.01*f(i/q_*1.5),z+i/q_*1.5*r) for i in range(q_+1)]
    with M4.quieto(int(abs(x*9+z*7))): M4.casca(s,x,y,Pf,ms,.25 if r>.8 else .16)
def degraus(s,x,yf,w,n,m,p=.32,h=.14): [s.cx(x,yf-(n-k-.5)*p,h*(k+.5),w+(n-1-k)*.34,p,h*(k+1)-h*k,m).cx(x,yf-(n-k-.5)*p,h*(k+.5)/2,w+(n-1-k)*.34,p,h*(k+.5),m) for k in range(n)]
def porta(s,x,yf,z,w,h,mold,folha,arco=1,ft=None):   # porta dupla com arco
    s.cx(x,yf,z+h/2,w+.36,.16,h,mold).cx(x,yf-.05,z+h/2,w,.16,h,folha).cx(x,yf-.14,z+h/2,.05,.03,h,ESC); arco and s.cil(x,yf+.08,z+h,w/2+.18,.16,mold,w/2+.18,16,rx=math.pi/2).cil(x,yf+.03,z+h,w/2,.16,ft or VDR,w/2,16,rx=math.pi/2)
    for l in(-1,1): s.pedra(x+l*.12,yf-.16,z+h*.46,(.05,.04,.05),OURO,.02,1); [s.cx(x+l*w*.27,yf-.14,z+h*q,w*.34,.03,.07,OURO) for q in(.2,.8)]
def frasco(s,x,y,z,e,m,ferro=FER):   # placa: frasco de poção pendurado
    s.linha([(x-.5*e,y,z+.72*e),(x+.32*e,y,z+.72*e)],.045*e,ferro,6).linha([(x,y,z+.72*e),(x,y,z+.42*e)],.03*e,ferro,5); el(s,x,y,z,(.27*e,.17*e,.26*e),m); s.cil(x,y,z+.18*e,.085*e,.16*e,VDR,.085*e,8).cil(x,y,z+.33*e,.1*e,.09*e,COR_,.1*e,8).pedra(x-.09*e,y-.12*e,z+.07*e,(.06*e,.03*e,.07*e),BRC,.02,1); BR.append((x,y,z,'l'))
def placa(s,x,y,m,pau=MAE): return   # a plaquinha agora é a mesma em toda vila (placas.png)
def placa_v(s,x,y,m,pau=MAE): s.cx(x,y,1.1,.12,.12,2.2,pau); frasco(s,x+.42*(1 if x<XC else -1),y-.02,1.2,1.25,m)
def coluna_(s,x,y,z,h,m,cap,r=.17): s.cx(x,y,z+.07,r*3,r*3,.14,cap).cil(x,y,z+.14,r,h-.3,m,r*.86,10).cx(x,y,z+h-.08,r*2.9,r*2.9,.16,cap)
def flamula(s,x,y,z,w,h,m,sim=None): s.cx(x,y,z,w+.14,.08,.07,OURO).add([(x-w/2,y-.04,z),(x+w/2,y-.04,z),(x+w/2,y-.04,z-h),(x,y-.04,z-h-.25),(x-w/2,y-.04,z-h)],[(0,4,3,2,1)],m); sim and sim(x,y-.07,z-h*.5)
def janela(s,x,y,z,w,h,mold,v): s.cx(x,y,z,w+.16,.1,h+.1,mold).cil(x,y+.05,z+h/2,w/2+.08,.1,mold,w/2+.08,10,rx=math.pi/2).cx(x,y-.05,z,w,.08,h,v).cil(x,y-.01,z+h/2,w/2,.08,v,w/2,10,rx=math.pi/2).cx(x,y-.1,z+.05,.04,.03,h+w*.4,mold); BR.append((x,y,z,'l'))
def lua_(s,x,y,z,r,m,ab=250,g=.42):
    P=[math.radians(-215+k*ab/16) for k in range(17)]
    for a,b in zip(P,P[1:]):
        ra,rb=[r*(1-g*math.sin(math.pi*(q-P[0])/(P[-1]-P[0]))) for q in(a,b)]; s.add([(x+math.cos(q)*t,y+w,z+math.sin(q)*t) for w in(0,.12) for q,t in((a,ra),(a,r),(b,r),(b,rb))],[(0,1,2,3),(1,5,6,2),(0,3,7,4)],m)
def sol_(s,x,y,z,r,n=16):
    for k in range(n): a=k*math.tau/n; L=r*(1.75 if k%2==0 else 1.42); s.add([(x+math.cos(a-.14)*r*.95,y,z+math.sin(a-.14)*r*.95),(x+math.cos(a+.14)*r*.95,y,z+math.sin(a+.14)*r*.95),(x+math.cos(a)*L,y,z+math.sin(a)*L)],[(0,1,2)],OUC)
    s.cil(x,y+.06,z,r,.14,OURO,r,20,rx=math.pi/2).cil(x,y-.06,z,r*.72,.08,OUC,r*.72,18,rx=math.pi/2)
Z=[]
def fim(s,n,x,yf): s.fecha('T_'+n,yf); Z.append((n,x,yf))
# ---------- humanos: igreja branca de telhado dourado, rosácea e campanário duplo ----------
def humano(X,Y):
    global XC; XC=X; s=Peca(); W,D,h=3.4,3.2,2.7; yf=Y-D/2; s.cx(X,Y,.12,W+.5,D+.4,.24,PED2).cx(X,Y,.24+h/2,W,D,h,BRC); a=.86; H=(W/2+.25)*math.tan(a); s.tri(X,Y,.24+h,W,D,(W/2)*math.tan(a),BRC); z0=.24+h
    n=7; ny=8; cs=(W/2+.25)/math.cos(a)
    for l in(-1,1):
        for i in range(n):
            q=(i+.5)/n; xx=X+l*(W/2+.25)*(1-q); z=z0-.25*math.tan(a)+q*H+.08
            for j in range(ny): Peca().cx(xx,yf-.2+(j+.5)*(D+.4)/ny,z+rs(0,.03),cs/n*1.14,(D+.4)/ny,.1,random.choice(DRD),ry=l*a+l*.06)
        nn=M4.V3((l*math.sin(a),0,math.cos(a))); dn=M4.V3((l*math.cos(a),0,-math.sin(a))); tp=M4.V3((X,yf-.2,z0+(W/2)*math.tan(a)+.1)); s.add([tp-nn*.05,tp-nn*.05+dn*cs,tp-nn*.05+dn*cs+M4.V3((0,D+.4,0)),tp-nn*.05+M4.V3((0,D+.4,0))],[(0,1,2,3) if l>0 else (3,2,1,0)],tom(DRD[0],-2))
        for i in range(11):
            for j in range(13+i%2): M4.telha(s,tp+dn*cs*i/11+M4.V3((0,(j+.5-(i%2)*.5)*(D+.4)/13,0)),M4.V3((0,1,0)),nn,(D+.4)/13,cs/11*1.25,.05,tom(random.choice(DRD),random.choice((0,0,0,1,-1))))
    s.cx(X,Y,z0+(W/2)*math.tan(a)+.16,.2,D+.5,.18,OURO)
    for l in(-1,1):   # torres
        x=X+l*(W/2+.42); y=yf+.25; s.cx(x,y,.2,1.36,1.36,.4,PED2).cx(x,y,2.1,1.14,1.14,3.8,BRC); [s.cx(x,y,z,1.26,1.26,.14,MAR if z<3.9 else OURO) for z in(1.6,2.9,4.0)]; janela(s,x,y-.58,2.2,.34,.6,MAR,LUZ); s.cx(x,y-.56,3.45,.62,.08,.72,ESC).cil(x,y-.6,3.2,.2,.3,OURO,.1,10); s.cil(x,y,4.05,.94,1.7,DRD[0],0,4,rz=math.pi/4).cil(x,y,4.05,.95,.25,DRD[2],.82,4,rz=math.pi/4); s.pedra(x,y,5.8,(.12,.12,.12),OUC,.02,1); s.cil(x,y,5.85,.04,.5,OURO,.01,6)
    yf-=.02; s.cil(X,yf+.05,3.35,.62,.16,OURO,.62,20,rx=math.pi/2).cil(X,yf,3.35,.5,.14,AZT[1],.5,18,rx=math.pi/2); [s.cx(X+math.cos(k*math.pi/4)*.25,yf-.14,3.35+math.sin(k*math.pi/4)*.25,.5,.04,.05,OURO,ry=-k*math.pi/4) for k in range(8)]; s.cil(X,yf-.1,3.35,.16,.08,RUB[1],.16,12,rx=math.pi/2)
    sol_(s,X,yf-.1,4.55,.2,12); porta(s,X,yf-.04,.24,1.15,1.35,MAR,MAD,ft=AZT[2]); [coluna_(s,X+l*.98,yf-.42,.24,1.75,MAR,OURO) for l in(-1,1)]; s.cx(X,yf-.4,2.08,2.5,.62,.16,MAR).tri(X,yf-.4,2.16,2.6,.66,.55,DRD[1]); degraus(s,X,yf-.7,2.3,2,PED2)
    [flamula(s,X+l*(W/2+.42),yf-.36,1.42,.44,.62,RUB[1]) for l in(-1,1)]; placa(s,X+1.75,yf-1.15,POC); fim(s,'hum',X,yf-1.35)
# ---------- porto: templo das marés, branco com cúpula turquesa e concha ----------
def mares(X,Y):
    global XC; XC=X; s=Peca(); D=3.0; yf=Y-D/2; s.cx(X,Y,.12,5.2,D+.4,.24,ARN).cx(X,Y,.32,4.8,D+.1,.2,BRC); s.cx(X,Y,1.45,4.3,D-.3,2.1,BRC).cx(X,Y,2.56,4.6,D,.16,TEA[0]).cx(X,Y,2.72,4.3,D-.3,.18,BRC); [s.cx(X-1.95+k*.65,yf+.1,2.92,.34,.3,.26,BRC) for k in range(7)]
    s.cil(X,Y,2.75,1.42,.7,BRC,1.42,18).cil(X,Y,3.4,1.52,.14,OURO,1.52,18); [s.cx(X+math.cos(a)*1.42,Y+math.sin(a)*1.42,3.08,.26,.1,.42,AGUA,rz=a+math.pi/2) for a in[math.radians(d) for d in(200,235,270,305,340)]]; cupula(s,X,Y,3.5,1.4,TEA,1.05); s.cil(X,Y,4.9,.1,.7,OURO,.02,8).pedra(X,Y,5.15,(.17,.17,.17),AGUA,.02,2)
    for l in(-1,1): x=X+l*2.15; y=yf+.35; s.cil(x,y,.3,.5,3.2,BRC,.44,14).cil(x,y,3.45,.56,.14,OURO,.56,14); cupula(s,x,y,3.55,.5,TEA,1.2,14); s.cil(x,y,4.1,.05,.45,OURO,.01,6); janela(s,x,y-.48,2.0,.28,.6,TEA[2],AGUA)
    y=yf-.02; [coluna_(s,X+q,y-.28,.4,1.95,BRC,TEA[1],.15) for q in(-1.45,-.8,.8,1.45)]; s.cx(X,y-.28,2.42,3.5,.6,.18,BRC)
    for k in range(7): a=math.pi*(k+.5)/7; s.linha([(X,y-.56,2.5),(X+math.cos(a)*.72,y-.5,2.55+math.sin(a)*.72)],.11,(DRD[1],BRC)[k%2],7)   # concha
    s.pedra(X,y-.62,2.6,(.15,.1,.13),LUZ,.02,2); porta(s,X,y+.12,.42,1.05,1.25,TEA[1],MAD,ft=AGUA); degraus(s,X,y-.5,3.0,3,ARN); [flamula(s,X+l*1.12,y+.02,2.0,.34,.6,TEA[0]) for l in(-1,1)]; placa(s,X+1.95,y-1.1,POC,MAD); fim(s,'mar',X,y-1.46)
# ---------- elfos da lua: rotunda prateada com crescente e torres finas ----------
def lunar(X,Y):
    global XC; XC=X; s=Peca(); s.cil(X,Y,0,2.6,.2,PED,2.55,24).cil(X,Y,.2,2.3,.2,PRT,2.25,24).cil(X,Y,.4,1.55,2.4,PRT,1.5,20); R=2.0
    for k in range(12): a=-math.pi/2+(k+.5)*math.tau/12; coluna_(s,X+math.cos(a)*R,Y+math.sin(a)*R,.4,2.15,MAR,AZL[1],.13)
    s.cil(X,Y,2.52,2.2,.2,MAR,2.2,24).cil(X,Y,2.72,2.3,.42,AZL[0],1.75,24); M4.casca(s,X,Y,[(2.42,2.7),(2.18,2.86),(1.95,3.01),(1.72,3.16)],AZL); s.cil(X,Y,3.1,1.5,.55,PRT,1.45,20).cil(X,Y,3.6,1.6,.14,LUZ,1.6,20); cupula(s,X,Y,3.72,1.48,AZL,1.15,20); s.cil(X,Y,5.35,.09,.5,OURO,.04,8); lua_(s,X,Y-.05,6.2,.55,OUC); s.pedra(X,Y,6.35,(.13,.13,.13),LUZ,.02,2)
    [s.cx(X+math.cos(a)*1.5,Y+math.sin(a)*1.5,3.36,.24,.08,.36,LUZ,rz=a+math.pi/2) for a in[math.radians(d) for d in(205,235,270,305,335)]]
    for l in(-1,1): x=X+l*2.35; y=Y+.15; s.cil(x,y,.1,.42,3.7,PRT,.32,12).cil(x,y,3.75,.46,.14,LUZ,.46,12).cil(x,y,3.88,.52,1.75,AZL[1],0,12).cil(x,y,3.88,.54,.3,AZL[2],.42,12); s.pedra(x,y,5.68,(.09,.09,.13),LUZ,.02,1); janela(s,x,y-.4,2.4,.22,.6,MAR,LUZ)
    y=Y-1.52; s.cx(X,y,1.35,1.7,.5,1.95,MAR); porta(s,X,y-.24,.4,1.0,1.2,PRT,AZL[2],ft=LUZ); lua_(s,X,y-.36,2.62,.34,OUC); [flamula(s,X+math.cos(a)*2.05,Y+math.sin(a)*2.05-.14,2.4,.36,.8,AZL[1]) for a in(math.radians(228),math.radians(312))]; degraus(s,X,Y-2.05,1.8,3,PED); placa(s,X+1.75,Y-2.75,POA,MAE); fim(s,'lua',X,Y-3.0)
# ---------- elfos do sol: pirâmide de terraços marfim, disco solar e torres de chama ----------
def solar(X,Y):
    global XC; XC=X; s=Peca(); s.cx(X,Y,.14,5.2,3.4,.28,ARN).cx(X,Y,1.3,4.2,2.8,2.2,MRF).cx(X,Y,2.44,4.5,3.1,.18,OURO).cx(X,Y+.15,3.1,3.1,2.1,1.25,MRF).cx(X,Y+.15,3.76,3.35,2.35,.16,OURO).cx(X,Y+.3,4.3,2.0,1.5,1.0,MRF).cx(X,Y+.3,4.84,2.25,1.7,.14,OURO); s.cil(X,Y+.3,4.9,1.3,1.5,RUB[0],0,4,rz=math.pi/4).cil(X,Y+.3,4.9,1.32,.3,RUB[2],1.06,4,rz=math.pi/4); s.pedra(X,Y+.3,6.45,(.16,.16,.2),OUC,.02,2)
    yf=Y-1.4
    for l in(-1,1):
        x=X+l*2.2; y=yf+.1; s.cil(x,y,.1,.52,.3,ARN,.5,8).cil(x,y,.3,.42,3.3,MRF,.34,8).cil(x,y,3.55,.5,.16,OURO,.5,8); bulbo(s,x,y,3.72,.42,RUB,12); s.cil(x,y,4.45,.04,.5,OURO,.01,6); [s.cil(x,y,z,.44-.02*z,.1,RUB[1],.43-.02*z,8) for z in(1.2,2.3)]
        [janela(s,X+l*q,yf-.02,1.45,.26,.7,OURO,VID) for q in(1.45,)]; s.cx(X+l*1.1,Y-.92,3.1,.3,.06,.6,VID)
    sol_(s,X,Y-1.02,3.35,.52); porta(s,X,yf-.06,.28,1.1,1.35,OURO,RUB[2],ft=VID); [coluna_(s,X+l*.9,yf-.4,.28,1.95,MRF,OURO,.16) for l in(-1,1)]; s.cx(X,yf-.36,2.3,2.4,.6,.16,MRF).cx(X,yf-.66,2.3,2.4,.04,.08,OURO); [flamula(s,X+l*1.45+l*.02,yf-.1,2.28,.34,.0,RUB[0]) for l in()]; degraus(s,X,yf-.62,2.4,3,ARN)
    for l in(-1,1): x=X+l*1.75; y=yf-.95; s.cil(x,y,0,.24,.5,ARN,.16,8).cil(x,y,.5,.16,.2,OURO,.36,10).cil(x,y,.7,.26,.5,FOGO,0,7); BR.append((x,y,.9,'b'))
    placa(s,X+2.35,yf-.95,POC,MAE); fim(s,'sol',X,yf-1.6)
# ---------- orcs: salão dos ancestrais, couro vermelho, presas gigantes e crânio ----------
def orc(X,Y):
    global XC; XC=X; s=Peca(); D=3.6; yf=Y-D/2; s.pedra(X,Y,.05,(2.9,2.3,.28),RCH,.2,3); s.cx(X,Y,.75,4.3,D-.2,1.5,RCH); [s.pedra(X+l*2.15,yf+.2+k*.6,.5+.5*(k%2),(.4,.36,.36),RCH,.35,2) for l in(-1,1) for k in range(6)]; a=.92; W=5.0; H=(W/2)*math.tan(a)
    n=7; ny=6; cs=(W/2)/math.cos(a)
    for l in(-1,1):
        for i in range(n):
            q=(i+.5)/n; xx=X+l*(W/2)*(1-q); z=1.0+q*H
            for j in range(ny): s.cx(xx,yf-.1+(j+.5)*(D+.2)/ny,z+rs(0,.04),cs/n*1.18,(D+.2)/ny*1.02,.11,SAG[(i+j)%3] if i%3 else COU,ry=l*a+l*.05,rz=rs(-.03,.03))
    s.add([(X-2.2,yf,1.0),(X+2.2,yf,1.0),(X,yf,1.0+2.2*math.tan(a))],[(0,1,2)],COU).linha([(X,yf-.35,1.05+H),(X,Y+D/2+.35,1.05+H)],.13,MAE,8)
    for l in(-1,1):
        s.linha([(X+l*2.6,yf-.14,.75),(X-l*.38,yf-.18,1.28+H+.42)],.12,MAE,8); P=[(X+l*1.75,yf-.65,.05),(X+l*2.3,yf-.8,1.0),(X+l*2.15,yf-.85,2.1),(X+l*1.35,yf-.85,3.0),(X+l*.62,yf-.8,3.4)]; [s.linha([p,q],.25-.05*i,OSSO,9) for i,(p,q) in enumerate(zip(P,P[1:]))]; [s.cil(p[0],p[1],p[2]-.06,.27-.04*i,.12,OURO,.27-.04*i,9) for i,p in enumerate(P[1:3])]
    # crânio de fera sobre a porta
    z=2.75; y=yf-.35; el(s,X,y,z,(.66,.42,.5),OSSO); el(s,X,y-.2,z-.5,(.34,.34,.36),OSSO)
    for l in(-1,1):
        el(s,X+l*.29,y-.36,z-.06,(.18,.1,.15),PRE,8); el(s,X+l*.29,y-.46,z-.07,(.07,.05,.07),FOGO,6); el(s,X+l*.09,y-.52,z-.42,(.05,.05,.1),PRE,6); s.linha([(X+l*.12,y-.34,z+.14),(X+l*.52,y-.3,z+.24)],.075,OSSO,7)
        P=[(X+l*.5,y,z+.2),(X+l*1.05,y,z+.34),(X+l*1.35,y-.05,z+.95)]; [s.linha([p,q],.17-.06*i,OSSO,8) for i,(p,q) in enumerate(zip(P,P[1:]))]; s.cil(P[2][0],P[2][1],P[2][2]-.02,.1,.3,OSSO,.01,7); [s.cil(X+l*(.07+.13*k),y-.44+.05*k,z-1.02+.04*k,.012,.24,OSSO,.055,6) for k in range(2)]
    s.cx(X,yf-.12,.95,1.5,.1,1.75,PRE); [s.add([(X+l*.75,yf-.2,1.85),(X+l*.08,yf-.2,1.85),(X+l*.62,yf-.24,.3),(X+l*.82,yf-.24,.3)],[(0,1,2,3)] if l<0 else [(3,2,1,0)],SAG[0]) for l in(-1,1)]; [s.cx(X+l*.86,yf-.16,.95,.2,.24,1.9,MAE) for l in(-1,1)]; s.cx(X,yf-.18,1.92,2.0,.26,.2,MAE)
    for l in(-1,1): x=X+l*2.75; y=yf-.55; s.cil(x,y,0,.32,3.0,MAD,.27,9); [s.cx(x,y-.18,.6+k*.75,.66,.34,.56,(SAG[2],COU,OURO)[k]).pedra(x-.15,y-.38,.68+k*.75,(.07,.04,.07),PRE,.02,1).pedra(x+.15,y-.38,.68+k*.75,(.07,.04,.07),PRE,.02,1).cx(x,y-.37,.46+k*.75,.34,.04,.09,OSSO) for k in range(3)]; [s.linha([(x+m*.2,y,2.75),(x+m*.62,y,2.95),(x+m*.7,y,3.4)],.075,OSSO) for m in(-1,1)]
    for l in(-1,1): x=X+l*1.35; y=yf-1.35; s.cil(x,y,0,.2,.6,FER,.12,8).cil(x,y,.55,.16,.24,FER,.4,10).cil(x,y,.8,.3,.6,FOGO,0,7); BR.append((x,y,1.05,'b'))
    placa(s,X+2.15,yf-1.2,POC,MAE); degraus(s,X,yf-.25,1.7,2,RCH,.36,.1); fim(s,'orc',X,yf-1.3)
# ---------- deserto: templo do oásis, arcos azulejados, cúpula em gota e minaretes ----------
def deserto(X,Y):
    global XC; XC=X; s=Peca(); D=3.0; yf=Y-D/2; s.cx(X,Y,.12,5.4,D+.4,.24,ARN).cx(X,Y,1.35,4.6,D,2.3,ARN).cx(X,Y,2.55,4.8,D+.2,.2,BRC); [s.cx(X-2.1+k*.6,yf-.02,2.8,.3,.24,.32,BRC) for k in range(8)]; [s.cx(X-2.1+k*.3,yf-.12,2.55,.16,.04,.13,AZT[k%2]) for k in range(15)]
    s.cil(X,Y,2.6,1.4,.7,BRC,1.36,16).cil(X,Y,3.25,1.45,.14,OURO,1.45,16); [s.cx(X+math.cos(a)*1.38,Y+math.sin(a)*1.38,2.95,.26,.1,.4,VID,rz=a+math.pi/2) for a in[math.radians(d) for d in(215,245,270,295,325)]]; bulbo(s,X,Y,3.38,1.34,AZT,20); s.cil(X,Y,5.8,.05,.6,OURO,.02,6); lua_(s,X,Y,6.45,.24,OUC)
    for l in(-1,1): x=X+l*2.55; y=yf+.2; s.cil(x,y,.1,.42,3.9,ARN,.32,10).cil(x,y,1.4,.42,.14,AZT[1],.41,10).cil(x,y,2.7,.4,.14,AZT[1],.39,10).cil(x,y,3.9,.4,.16,BRC,.58,10).cil(x,y,4.06,.58,.1,OURO,.58,10); [s.cil(x+math.cos(q)*.36,y+math.sin(q)*.36,4.16,.05,.55,BRC,.05,6) for q in[k*math.tau/6 for k in range(6)]]; s.cil(x,y,4.7,.5,.08,BRC,.5,10); bulbo(s,x,y,4.78,.4,AZT,12); s.cil(x,y,5.5,.03,.35,OURO,.01,5)
    # portal alto com arco pontudo
    s.cx(X,yf-.2,1.65,2.2,.5,2.9,BRC).cx(X,yf-.2,3.14,2.4,.6,.16,OURO).cx(X,yf-.46,1.5,1.72,.06,2.5,AZT[2]); [s.cx(X+l*.72,yf-.5,.5+k*.3,.2,.05,.2,AZT[1] if k%2 else OUC) for l in(-1,1) for k in range(7)]
    porta(s,X,yf-.46,.24,1.0,1.2,OURO,MAD,ft=VID); s.add([(X-.6,yf-.53,1.45),(X+.6,yf-.53,1.45),(X,yf-.53,2.35)],[(0,1,2)],OURO).add([(X-.44,yf-.56,1.5),(X+.44,yf-.56,1.5),(X,yf-.56,2.16)],[(0,1,2)],VID); [janela(s,X+l*1.65,yf-.02,1.4,.4,.7,AZT[1],VID) for l in(-1,1)]
    degraus(s,X,yf-.46,1.9,2,BRC); [Pv(s,X+l*1.5,yf-1.0) for l in(-1,1)]; placa(s,X+2.3,yf-1.0,POA,MAD); fim(s,'des',X,yf-1.15)
def Pv(s,x,y): s.cil(x,y,0,.2,.36,BRC,.28,10).cil(x,y,.3,.29,.08,AZT[1],.29,10); [s.linha([(x,y,.35),(x+math.cos(a)*.2,y+math.sin(a)*.15,.85),(x+math.cos(a)*.48,y+math.sin(a)*.3,.72)],.05,FOL[k%2],5) for k,a in enumerate([k*.9 for k in range(7)])]
# ---------- Morgélia: igreja de tábuas do norte, três telhados de neve, dragões nas pontas e a chama na torre ----------
def norte(X,Y):
    global XC; XC=X; s=Peca(); yf=Y-1.75; MA=M3('man',(84,54,46),(104,68,54),(124,84,64),2); TB=[mat('tn%d'%i,c) for i,c in enumerate(((66,76,106),(80,92,124),(56,64,92)))]; NV=M3('nvt',(206,220,240),(232,242,254),(250,252,255),1.2)
    s.cx(X,Y,.14,5.2,4.0,.28,PED2)
    def nivel(z,w,d,h,sub):   # corpo de madeira + telhado de duas águas com neve
        s.cx(X,Y,z+h/2,w,d,h,MA); [s.cx(X-w/2+k*w/6,Y-d/2-.03,z+h/2,.12,.08,h,MAE) for k in range(7)]; a=.95; H=(w/2+.42)*math.tan(a)*.62; za=z+h
        for l in(-1,1):
            for i in range(5):
                q=(i+.5)/5; s.cx(X+l*(w/2+.42)*(1-q),Y,za-.12+q*H,(w/2+.42)/5/math.cos(math.atan2(H,w/2+.42))*1.15,d+.7,.1,TB[i%3],ry=l*math.atan2(H,w/2+.42))
            rr=w/2+.42; al=math.atan2(H,rr); nn=M4.V3((l*math.sin(al),0,math.cos(al))); dn=M4.V3((l*math.cos(al),0,-math.sin(al))); Lr=math.hypot(rr,H); nf=max(4,round(Lr/.26)); nq=max(5,round((d+.7)/.28)); tp=M4.V3((X,Y-(d+.7)/2,za-.06+H))
            for i in range(nf):
                for j in range(nq+i%2): M4.telha(s,tp+dn*Lr*i/nf+M4.V3((0,(j+.5-(i%2)*.5)*(d+.7)/nq,0)),M4.V3((0,1,0)),nn,(d+.7)/nq,Lr/nf*1.25,.045,tom(random.choice(TB),random.choice((0,0,0,1,-1))))
            n=8; e=.17; Pn=lambda k,u:(X+l*(w/2+.42)*(1-u),Y-d/2-.38+k*(d+.76)/n,za-.12+u*H+e)
            for k in range(n): a_,b_=[.34+.13*math.sin(j*2.1+z*3+l) for j in(k,k+1)]; s.add([Pn(k,1),Pn(k+1,1),Pn(k+1,b_),Pn(k,a_)],[(0,1,2,3) if l<0 else (3,2,1,0)],NV)
        yf_=Y-d/2; s.add([(X-w/2,yf_-.02,za),(X+w/2,yf_-.02,za),(X,yf_-.02,za+H*w/(w+.84))],[(0,1,2)],MA); [s.linha([(X+l*(w/2+.44),yf_-.4,za-.14),(X,yf_-.4,za+H-.06)],.08,MAE,6) for l in(-1,1)]; zt=za+H
        s.linha([(X,yf_-.35,zt),(X,yf_-.7,zt+.3),(X-.0,yf_-.95,zt+.72),(X,yf_-1.25,zt+.7)],.085,OURO,6); [s.cil(X+l*(w/2+.36)*(1-k*.28),yf_-.42,za-.3+k*.28*H-.1,0,.26+(k%2)*.1,LUZ,.05,5) for l in(-1,1) for k in range(3)]; return za+H*.52
    z=nivel(.28,4.4,3.3,1.75,1); z=nivel(z,2.7,2.3,1.15,1); z=nivel(z,1.35,1.3,.95,0); s.cil(X,Y,z+.5,.34,.14,FER,.46,10).cil(X,Y,z+.62,.34,.9,FOGO,0,7).cil(X,Y-.1,z+.62,.2,.6,OUC,0,7); BR.append((X,Y,z+1.0,'b'))
    porta(s,X,yf+.08,.28,1.1,1.25,OURO,MAD,ft=LUZ); s.cil(X,yf+.02,2.75,.34,.12,OURO,.34,16,rx=math.pi/2).cil(X,yf-.04,2.75,.24,.1,LUZ,.24,16,rx=math.pi/2); BR.append((X,yf,2.75,'l'))
    for l in(-1,1): janela(s,X+l*1.5,yf+.04,1.2,.36,.6,MAE,VID); x=X+l*1.35; y=yf-.95; s.cil(x,y,0,.2,.6,FER,.12,8).cil(x,y,.55,.16,.24,FER,.4,10).cil(x,y,.8,.3,.6,FOGO,0,7); BR.append((x,y,1.05,'b'))
    degraus(s,X,yf-.3,1.7,2,PED2); placa(s,X+2.45,yf-.75,POC,MAE); fim(s,'gel',X,yf-1.2)
if SO: norte(0,-3.5)   # o templo de Morgélia sai sozinho (python3 templos.py norte) e entra no fim de templos.png: junto com os outros falta memória
else: humano(-9.0,3.6); mares(0,3.6); lunar(9.0,3.6); solar(-9.0,-9.6); orc(0,-9.6); deserto(9.0,-9.6)
P0=[(-9,3.6)]
fecha('templo_norte' if SO else 'templos',lambda x,y:1,[(255,150,50),(255,214,110),(150,230,255),(232,60,84),(70,130,240)],(4.5,-9) if SO else (4.5,-14),n=110)
if not TESTE:
    j=json.load(open(('templo_norte' if SO else 'templos')+'.json')); F=Image.open(('templo_norte' if SO else 'templos')+'_frente.png'); O={}; X=0; ims=[]
    if SO: O={k:v for k,v in json.load(open('templos_i.json')).items() if k!='gel'}; V=Image.open('templos.png').convert('RGBA'); X=max(v[0]+v[1] for v in O.values())+2; ims=[V.crop((0,0,X-2,V.height))]
    for sx,sy,x,y,w,h,by,nm in j['pecas']:
        if nm[:2]!='T_': continue
        n,cx_,cy_=[q for q in Z if 'T_'+q[0]==nm][0]; ims.append(F.crop((sx,sy,sx+w,sy+h))); O[n]=[X,w,h,round(PX_(cx_)-x),round(PY_(cy_)-y)]; X+=w+2
    W=Image.new('RGBA',(X,max(i.height for i in ims))); X=0
    for i in ims: W.paste(i,(X,0)); X+=i.width+2
    W.save('templos.png'); json.dump(O,open('templos_i.json','w')); print(O,W.size)
