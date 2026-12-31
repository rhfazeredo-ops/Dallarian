import os; os.environ['TAM']='2268x2160'; os.environ['CENTRO']='3.9'
from kit import *
import kit,modelos4 as M4
random.seed(21)
OURO=mat('ouro',(240,186,76)); BAN=mat('ban',(40,78,176)); BAN2=mat('ban2',(186,58,56)); BRA=matr('bra',[(164,166,184),(182,184,200),(198,200,212)],.8); BR2=matr('br2',[(138,142,162),(156,160,178),(174,178,194)],1.4); AGM=mat('agm',(108,200,226)); VIT=mat('vit',(96,190,240)); VERDE=matr('ver',[(66,120,58),(90,152,66),(130,188,80)],3)
# ruas (escala real: avenida 6,4 u = 11 m, rua 3,4 u = 6 m)
AV=[[(0,-30),(0,6)],[(-24,-3),(24,-3)]]; RU=[[(14.5,-3),(14.5,26)],[(-17.2,-3),(-17.2,-21.6)],[(-17.2,-12.3),(17.2,-12.3)],[(17.2,-3),(17.2,-21.6)],[(-17.2,-21.5),(17.2,-21.5)],[(-8.8,-12),(-8.8,-21.5)],[(9.0,-12),(9.0,-21.5)],[(-17.6,-3),(-17.6,13)],[(14.5,6),(20,6)]]
def cid(x,y): return min(min(dist(P,x,y) for P in AV)-3.2,min(dist(P,x,y) for P in RU)-1.7,math.hypot(x,y+3)-7.2)
FOS=lambda x,y:abs(y-6.1)<1.1 and abs(x)<12.4
G=[(62,116,60),(82,142,64),(108,166,70),(134,186,80)]; CA=[(150,146,146),(166,160,156),(182,176,168),(138,136,142)]; REJ=(108,102,108)
def f(x,y,r):
    n=fbm(x,y,.3)*.6+fbm(x,y,1.5,5)*.4; d=cid(x,y)
    if y<-24: d=abs(x)-3.2
    if abs(x)>19.6: d=abs(y+3)-3.2
    if y>19: d=abs(x-14.5)-1.7
    if FOS(x,y): w=fbm(x*.6,y*1.6,1.2,8); return ((58,134,176) if w<.2 else (92,170,200)),-.5
    fora=abs(x)>19.6 or y>19.2 or y<-24.6
    if d<0 or (abs(x)<12.6 and 4.6<y<8.4):
        if fora: return ((142,106,70),(172,132,86),(198,160,106))[0 if n<-.2 else 1 if n<.22 else 2],0
        R_=math.hypot(x,y+3)
        if R_<7.2: k=int(R_/.62); u=(math.atan2(y+3,x)/math.tau%1)*max(6,k*9); a,b,ii,jj=(R_/.62)%1,u%1,k,int(u)
        else: j=math.floor(y/.5); u=x/.62+(j%2)*.5; a,b,ii,jj=(y/.5)%1,u%1,j,math.floor(u)
        if a<.13 or b<.12: return REJ,0
        h=(ii*7919+jj*104729)%97; return (OUC if (R_<7.2 and k in(4,9)) else CA[0 if h<30 else 1 if h<62 else 2 if h<86 else 3]),0
    if d<.28 and not fora: return (120,114,120),.05
    return G[max(0,min(3,int((n+.55)*3.3+(r-.5)*.25)))],.03
OUC=(196,166,104)
chao(f)
# muralha com ameias
def muro(x0,x1,y,h=3.0):   # trecho leste-oeste
    n=max(1,round((x1-x0)/6)); L=(x1-x0)/n
    for i in range(n):
        a=x0+i*L; s=Peca().cx(a+L/2,y,h/2,L,1.3,h,BR2).cx(a+L/2,y,.2,L,1.5,.4,PED).cx(a+L/2,y-.6,h+.05,L,.2,.2,PED)
        for z in range(4):
            for k in range(int(L/1.3)): (random.random()<.5) and s.cx(a+.6+k*1.3+(z%2)*.6-.2,y-.67,.7+z*.62,1.0,.06,.42,BRA)
        for k in range(int(L/.8)):
            for q in(-.55,.55): s.cx(a+.4+k*.8,y+q,h+.3,.46,.2,.55,BR2)
        s.fecha('muro',y-.7,['r',a,y-.7,a+L,y+.7])
def murov(x,y0,y1,h=3.0):   # trecho norte-sul
    n=max(1,round((y1-y0)/5)); L=(y1-y0)/n
    for i in range(n):
        a=y0+i*L; s=Peca().cx(x,a+L/2,h/2,1.3,L,h,BR2)
        for k in range(int(L/.9)):
            for q in(-.55,.55): s.cx(x+q,a+.45+k*.9,h+.3,.2,.5,.55,BR2)
        s.fecha('murov',a,['r',x-.7,a,x+.7,a+L])
def torre(x,y,r=1.5,h=5,cor=None,ban=0,nome='torre',tel=1):
    s=Peca().cil(x,y,0,r*1.12,.5,PED,r*1.05,16).cil(x,y,.4,r,h,BRA,r*.96,16).cil(x,y,h*.55,r*1.03,.2,PED,None,16).cil(x,y,h+.2,r*1.15,.5,BR2,r*1.2,16)
    for k in range(10): a=k*math.tau/10; s.cx(x+math.cos(a)*r*1.12,y+math.sin(a)*r*1.12,h+.95,.4,.4,.5,BR2,rz=a)
    if tel:
        T=cor or AZ
        for k in range(5): q=r*1.1*(1-k/5.4); Peca().cil(x,y,h+.8+k*r*.42,q,r*.44,T[k%4],q-r*.2,16)
        with quieto(int(abs(x*7+y))): cone_telhas(s,x,y,h+.72,r*1.22,r*2.2,T,7,1.05)
        s.cil(x,y,h+.8+r*2.1,.1,.9,OURO,.02,6).cx(x+.45,y,h+1.3+r*2.1,.8,.04,.4,BAN)
    for z in(h*.38,h*.8): s.cx(x,y-r*.98,z,.3,.14,.8,MAE).cx(x,y-r*1.01,z,.18,.14,.62,VID)
    if ban: s.cx(x,y-r*1.06,h*.6,.8,.06,1.9,BAN).cx(x,y-r*1.09,h*.62,.34,.05,.6,OURO).cx(x,y-r*1.09,h*.6-.85,.8,.05,.12,OURO)
    s.fecha(nome,y-r*.9,['c',x,y,r*1.1])
def portao(x,y,vert=0,w=5.0):   # portão da cidade
    if not vert:
        torre(x-w/2-1.2,y,1.5,4.6,ban=1); torre(x+w/2+1.2,y,1.5,4.6,ban=1); s=Peca().cx(x,y,4.1,w+.4,1.4,1.4,BR2).cx(x,y-.72,3.5,w,.1,.3,OURO)
        for k in range(int(w/.8)): s.cx(x-w/2+.45+k*.8,y-.6,5.0,.46,.2,.5,BR2)
        s.cx(x,y-.76,4.2,1.1,.08,1.0,BAN).cx(x,y-.82,4.2,.5,.06,.5,OURO)
        for k in range(9): s.cx(x-w/2+.35+k*w/9,y-.3,3.2,.12,.12,.7,FER)
        s.fecha('arco',y-.7)
    else: torre(x,y-w/2-1.0,1.3,2.5,tel=0); torre(x,y+w/2+1.0,1.3,2.5,tel=0)
portao(0,-24.4); [muro(a,b,-24.4) for a,b in((-19.5,-5.2),(5.2,19.5))]; [muro(a,b,19.2) for a,b in((-19.5,11.0),(18.0,19.8))]; portao(14.5,19.2,w=3.6)
for x in(-20,20): murov(x,-23,-7.4); murov(x,1.2,18); portao(x,-3,1,6.2)
for x,y in((-20,-24.4),(20,-24.4),(-20,19.2)): torre(x,y,1.8,5)
# castelo
s=Peca(); Y=12.0
for k in range(5): s.cx(0,8.15+k*.36,.1+k*.17,6.4,.4,.2+k*.34,BRA)
s.fecha('degraus',99); COL.append(['r',-9.4,8.4,-3.2,9.6]); COL.append(['r',3.2,8.4,9.4,9.6])
s=Peca().cx(0,Y+1,3.2,15,4.4,6.4,BRA).cx(0,Y-1.25,.5,15.2,.2,1.0,BR2).cx(0,Y-1.25,5.0,15.2,.2,.3,OURO)
for k in range(17): s.cx(-7.2+k*.9,Y-1.1,6.65,.5,.3,.6,BR2)
for k in range(6):
    X=(-6.4,-5.0,-3.6,3.6,5.0,6.4)[k]; s.cx(X,Y-1.24,2.6,.7,.12,2.2,BR2).cx(X,Y-1.3,2.6,.5,.12,1.9,VIT).cx(X,Y-1.35,2.6,.06,.12,1.9,MAE).cil(X,Y-1.2,3.5,.35,.14,BR2,rx=math.pi/2)
for X in(-4.3,4.3): s.cx(X,Y-1.32,4.1,.9,.06,.2,OURO)
s.fecha('castelo',Y-1.2,['r',-7.6,Y-2.4,7.6,Y+3])
s=Peca().cx(0,Y-1.6,2.6,4.2,1.6,5.2,BRA).cx(0,Y-2.45,1.7,2.5,.16,3.2,BR2).cx(0,Y-2.52,1.55,2.0,.14,2.8,MAD)
for l in(-1,1): s.cx(l*.5,Y-2.6,1.55,.08,.08,2.8,OURO).cx(l*1.75,Y-2.5,3.0,.8,.06,2.6,BAN).cx(l*1.75,Y-2.55,3.3,.4,.05,.7,OURO)
s.cx(0,Y-2.6,1.55,.07,.08,2.8,MAE).cil(0,Y-2.35,4.1,.72,.2,BR2,rx=math.pi/2,n=16).cil(0,Y-2.42,4.1,.56,.2,VIT,rx=math.pi/2,n=16).cx(0,Y-2.66,4.1,.08,.05,1.1,OURO).cx(0,Y-2.66,4.1,1.1,.05,.08,OURO).tri(0,Y-1.6,5.2,4.6,1.8,1.7,AZ[3]).tri(0,Y-2.5,5.2,3.4,.1,1.2,BR2)
with M4.quieto(13):
    al=math.atan2(1.7,2.3)
    for l in(-1,1):
        nn=M4.V3((l*math.sin(al),0,math.cos(al))); dn=M4.V3((l*math.cos(al),0,-math.sin(al))); Lr=math.hypot(2.4,1.78)
        for i in range(9):
            for j in range(6+i%2): M4.telha(s,M4.V3((0,Y-2.55+(j+.5-(i%2)*.5)*1.9/6,6.95))+dn*Lr*i/9,M4.V3((0,1,0)),nn,1.9/6,Lr/9*1.25,.05,M4.tom(random.choice(AZ),random.choice((0,0,1,-1))))
        s.linha([(l*2.42,Y-2.6,5.16),(0,Y-2.6,6.98)],.09,OURO,6)
    s.cil(0,Y-2.5,6.95,.1,.7,OURO,.0,6)
s.fecha('entrada',Y-2.4)
torre(-8.4,Y-.6,1.9,8,ban=1,nome='torrao'); torre(8.4,Y-.6,1.9,8,ban=1,nome='torrao')
torre(-3.4,Y+2.4,1.3,9.6,nome='torrao'); torre(3.4,Y+2.4,1.3,9.6,nome='torrao')
# ponte do fosso e beiradas
s=Peca()
for k in range(8):
    for j in range(8): s.cx(-2.8+j*.8,4.75+k*.4,.04,.77,.38,.14,BRA if (j+k)%3 else BR2)
s.fecha('ponte'); 
for l in(-1,1):
    s=Peca().cx(l*3.3,6.1,.4,.3,3.4,.8,BR2)
    for q in(4.5,7.7): s.cx(l*3.3,q,.6,.5,.5,1.2,BRA).pedra(l*3.3,q,1.4,(.24,.24,.24),OURO,.02)
    s.fecha('mureta',4.3,['r',l*3.3-.2,4.4,l*3.3+.2,7.9])
s=Peca()
for q in(4.85,7.35):
    for a,b in((-12.6,-3.3),(3.3,12.6)): s.cx((a+b)/2,q,.12,b-a,.26,.3,BR2)
s.fecha('beira'); [COL.append(['r',a,4.8,b,7.4]) for a,b in((-12.6,-3.2),(3.2,12.6))]
# estátua do rei sobre a fonte
X,Y=0,-3; s=Peca().cil(X,Y,0,2.5,.55,BR2,2.5,20).cil(X,Y,.45,2.2,.12,AGM,2.2,20).cil(X,Y,.4,1.0,1.1,BRA,.85,8).cil(X,Y,1.45,1.05,.22,OURO,.95,8)
s.cx(X-.2,Y,1.95,.26,.34,.7,BR2).cx(X+.2,Y,1.95,.26,.34,.7,BR2).cx(X,Y,2.65,.8,.5,.8,BR2).pedra(X,Y,3.35,(.27,.27,.3),BR2,.05).cil(X,Y,3.5,.28,.2,OURO,.32,8).linha([(X+.5,Y-.1,2.9),(X+.85,Y-.2,3.5)],.12,BR2).linha([(X+.85,Y-.2,3.2),(X+.95,Y-.25,5.0)],.07,OURO).linha([(X-.5,Y-.1,2.9),(X-.6,Y-.3,2.3)],.12,BR2).cx(X-.5,Y-.42,2.3,.62,.1,.8,BAN).cx(X-.5,Y-.5,2.35,.24,.05,.4,OURO).cx(X,Y+.32,2.5,.9,.1,1.4,BR2)
for k in range(8): a=k*math.tau/8+.39; s.cx(X+math.cos(a)*2.5,Y+math.sin(a)*2.5,.7,.3,.3,.3,BRA,rz=a)
s.fecha('fonte',Y-2.4,['c',X,Y,2.55])
# catedral
X,Y=-11.6,3.4; s=Peca().cx(X,Y,2.1,4.6,5.4,4.2,PAR).cx(X,Y,.25,4.9,5.7,.5,PED2)
s.tri(X,Y,4.2,4.5,5.4,2.7,AZ[0])
for l in(-1,1):
    for k in range(6):
        for j in range(8): Peca().cx(X+l*(2.62-(k+.5)*.437),Y-2.65+j*.757,4.12+(k+.5)*.525,.74,.755,.09,random.choice(AZ),ry=l*.80)
with M4.quieto(12):
    al=math.atan2(2.7+.42,2.62)
    for l in(-1,1):
        nn=M4.V3((l*math.sin(al),0,math.cos(al))); dn=M4.V3((l*math.cos(al),0,-math.sin(al))); Lr=math.hypot(2.62,3.12); tp=M4.V3((X,Y-3.03,7.12)); s.add([tp-nn*.05,tp-nn*.05+dn*Lr,tp-nn*.05+dn*Lr+M4.V3((0,6.06,0)),tp-nn*.05+M4.V3((0,6.06,0))],[(0,1,2,3) if l>0 else (3,2,1,0)],M4.tom(AZ[0],-2))
        for i in range(14):
            for j in range(20+i%2): M4.telha(s,tp+dn*Lr*i/14+M4.V3((0,(j+.5-(i%2)*.5)*6.06/20,0)),M4.V3((0,1,0)),nn,6.06/20,Lr/14*1.25,.05,M4.tom(random.choice(AZ),random.choice((0,0,0,1,-1))))
    [s.linha([(X+l*2.66,Y-3.06,4.0),(X,Y-3.06,7.16)],.09,OURO,6) for l in(-1,1)]
s.cx(X,Y,7.2,.26,6.2,.2,OURO); [s.cil(X,Y-3.0+q*1.5,7.28,.09,.34,OURO,.0,6) for q in range(5)]
s.tri(X,Y-2.66,4.2,4.4,.14,2.7,PAR).cil(X,Y-2.6,4.7,.85,.2,OURO,rx=math.pi/2,n=16).cil(X,Y-2.68,4.7,.7,.2,VIT,rx=math.pi/2,n=16).cx(X,Y-2.9,4.7,.07,.05,1.4,BRA).cx(X,Y-2.9,4.7,1.4,.05,.07,BRA).cx(X,Y-2.72,1.3,1.7,.16,2.6,BR2).cx(X,Y-2.8,1.15,1.3,.14,2.3,MAD).cx(X,Y-2.9,1.15,.07,.06,2.3,OURO)
for l in(-1,1): s.cx(X+l*1.45,Y-2.75,2.0,.5,.12,2.0,BR2).cx(X+l*1.45,Y-2.8,2.0,.32,.12,1.7,VIT)
PORTAS.append((X,Y-3.6,'catedral')); s.cx(X,Y-3.1,.14,2.6,.6,.28,PED2).fecha('catedral',Y-2.8,['r',X-2.5,Y-2.9,X+2.5,Y+2.8])
for l in(-1,1):
    x=X+l*2.9; s=Peca().cx(x,Y-2.1,3.4,1.5,1.5,6.8,PAR).cx(x,Y-2.1,.3,1.7,1.7,.6,PED2)
    for z in(2.4,4.6,6.7): s.cx(x,Y-2.1,z,1.7,1.7,.2,BR2)
    s.cx(x,Y-2.9,3.4,.4,.1,1.3,VIT).cx(x,Y-2.9,5.6,.7,.1,1.2,MAE).cil(x,Y-2.1,6.8,1.25,3.0,AZ[1],0,4,rz=math.pi/4).cx(x,Y-2.1,10.1,.1,.1,.9,OURO).cx(x,Y-2.1,10.2,.5,.1,.1,OURO); s.fecha('campanario',Y-2.9,['r',x-.8,Y-2.9,x+.8,Y-1.3])
# bairros: cada casa numa quadra, frente para a rua
def tav(x,y,p=1): Peca().cx(x,y,1.7,.09,.7,.09,MAE).cx(x,y-.3,1.35,.08,.6,.5,MAD).cx(x-.06,y-.3,1.35,.05,.36,.3,OURO).fecha('placa')
for i,(x,y,w,d,h,p,t,nm) in enumerate(((-13.4,-8.2,4.4,3.0,2.1,0,AZ,'casa'),(-6.6,-8.4,4.8,3.2,3.2,-1.1,AZ,'taverna'),(-13.2,-18.2,4.4,3.0,2.1,.9,VERM,'casa'),(-5.5,-18.2,3.6,3.0,2.1,-.7,AZ,'casa'),
  (6.9,-8.4,5.0,3.2,3.2,1.2,VERM,'banco'),(13.2,-8.2,4.2,3.0,2.1,0,VERM,'ferraria'),(5.6,-18.2,3.9,3.0,2.1,.7,VERM,'casa'),(13.1,-18.2,4.6,3.0,2.1,-1,AZ,'armazem'),(17.9,10.4,2.6,3.0,2.1,0,AZ,'quartel'))): casa(x,y,w,d,h,p,t,rot=nm)
def banca(x,y,c1,c2):
    s=Peca(); P=[FLO[0],FLO[1],VERDE,OURO]
    for a in(-.9,.9):
        for b in(-.45,.45): s.cx(x+a,y+b,.85 if b>0 else .75,.1,.1,1.7 if b>0 else 1.5,MAE)
    for k in range(6): s.cx(x-1.05+k*.42,y-.05,1.62,.42,1.35,.07,(c1,c2)[k%2],rx=.18)
    s.cx(x,y-.1,.55,1.9,.7,.12,MAD).cx(x,y-.42,.28,1.9,.06,.5,MAE)
    for k in range(12): s.pedra(x-.75+(k%6)*.3,y-.28+(k//6)*.28,.68,(.11,.11,.1),random.choice(P),.1)
    s.fecha('banca',y-.45,['r',x-1.05,y-.5,x+1.05,y+.45])
banca=troca(banca,kit.banca)
CR=mat('crm',(246,240,226)); VRM=mat('vrm',(206,70,70)); AZC=mat('azc',(74,122,192)); VRD=mat('vrd',(86,152,92))
for x,y,c in((7.0,3.2,VRM),(10.4,3.2,AZC),(8.6,.9,VRD),(11.6,.8,VRM),(-5.2,2.9,AZC)): banca(x,y,c,CR)
def poste2(x,y): Peca().cil(x,y,0,.2,.25,PED,.14,8).cil(x,y,.2,.06,1.6,FER).cx(x,y,1.95,.26,.26,.36,VID).cil(x,y,2.13,.24,.2,FER,0,8).fecha('poste',y,['c',x,y,.14]); BR.append((x,y,1.95,'l'))
poste2=troca(poste2,kit.poste2)
for y in(-20.4,-15.4,-10): poste2(-3.7,y); poste2(3.7,y)
for x in(-15.6,-11.5,11.5,15.8): poste2(x,-6.6)
for k in range(8): a=k*math.tau/8+.39; poste2(math.cos(a)*6.8,-3+math.sin(a)*6.8)
for x,y in((-15.6,6.6),(12.6,9.4),(12.6,14),(-4.0,3.9),(4.0,3.9),(-15.6,11.6)): poste2(x,y)
def estand(x,y): s=Peca().cil(x,y,0,.07,3.0,MAE).cx(x+.02,y-.08,2.2,.9,.05,1.5,BAN).cx(x+.02,y-.12,2.3,.36,.05,.5,OURO).cx(x,y,2.98,1.1,.08,.08,OURO); s.fecha('estandarte',y,['c',x,y,.12])
estand=troca(estand,lambda x,y:M4.estand(x,y,BAN,OURO))
for y in(-22.4,-14.6,-9.6): estand(-4.6,y); estand(4.6,y)
estand(-6.2,9.0); estand(6.2,9.0)
def canteiro(x,y,w,d):
    s=Peca(); s.cx(x,y,.16,w,d,.32,BR2).cx(x,y,.2,w-.2,d-.2,.32,VERDE)
    for i in range(int(w*d*9)): s.cx(x+rs(-w/2+.2,w/2-.2),y+rs(-d/2+.15,d/2-.15),.42+rs(0,.08),.11,.11,.12,random.choice(FLO))
    s.fecha('canteiro',y-d/2,['r',x-w/2,y-d/2,x+w/2,y+d/2])
canteiro=troca(canteiro,lambda x,y,w,d:M4.canteiro(x,y,w,d,BR2))
canteiro(-5.6,9.2+.6,2.2,.9); canteiro(5.6,9.8,2.2,.9); canteiro(-16.0+.7,8.4,1.4,.9)
for x,y,e,k in((-15.4,15.8,1.0,0),(-10.6,16.8,.95,1),(-15.2,9.8,.0+.85,1),(10.6,16.4,1.0,0),(11.4,10.4,.8,1),(17.8,14.6,.95,0),(17.6,2.6,.8,1),(-10.0,-8.0,.75,0),(10.2,-8.2,.7,1),(-9.6+.6,8.9,.0+.7,1),(-10.6,-17.2,.8,1),(11.0-.4,-16.6,.7,0),(-12.4,13.2,1.0,0),(-15.6,13.0,.9,1),(2.9+.5,-16.8,.6,1)): e>.1 and arvore(x,y,e,k)
def banco(x,y): Peca().cx(x,y,.28,1.1,.34,.08,MAD).cx(x,y+.16,.52,1.1,.07,.3,MAD).cx(x-.42,y,.14,.1,.3,.28,FER).cx(x+.42,y,.14,.1,.3,.28,FER).fecha('banco',y-.17,['r',x-.55,y-.17,x+.55,y+.2])
for x,y in((-9.0,-1.0+.2),(-4.6,-9.9-.0),(4.7,-10.4),(9.4,-6.2),(-9.6,-6.2)): banco(x,y)
s=Peca(); [barril(s,*q) for q in((15.5,-20.2),(15.2,-20.5),(15.5,-7.6))]; caixote(s,10.9,-20.4,.7); caixote(s,11.6,-20.3,.6); caixote(s,10.95,-20.35,.5,.7,.3); s.fecha('tralha',-20.6,[['r',10.5,-20.8,12,-20],['c',15.35,-20.35,.45],['c',15.5,-7.6,.3]])
s=Peca()   # treino dos soldados
for x in(17.0,18.4): s.cil(x,5.0-.2,0,.08,1.0,MAE).cil(x,4.8,.6,.24,.6,PALHA,.26,9).pedra(x,4.8,1.36,(.17,.17,.18),PALHA,.05).cx(x,4.8,1.0,.9,.09,.09,MAE)
s.fecha('treino',4.7,[['c',17,4.8,.25],['c',18.4,4.8,.25]])
tufos(420,lambda x,y:cid(x,y)>.5 and not(abs(x)<12.8 and 4.4<y<16),[(66,130,60),(96,160,66),(150,200,86)])
fecha('cidade',lambda x,y:abs(x)<20.6 and -26.6<y<24 and not(FOS(x,y) and abs(x)>3.1),[(255,214,110),(108,200,226),(240,186,76),(236,92,98),(40,78,176)],(0,-9),n=60,agua=[(rs(-12,12),rs(5.1,7),-.5) for _ in range(60)]+[(math.cos(a)*1.7,-3+math.sin(a)*1.7,.6) for a in range(20)],portal={},entradas=dict(desfiladeiro=[PX_(0),PY_(-25.4),4],floresta=[PX_(14.5),PY_(22.6),0],pantano=[PX_(-19.4),PY_(-3),2],pradaria=[PX_(19.4),PY_(-3),6]),saidas=[saida(-3,-28,3,-26.2,'desfiladeiro'),saida(12.8,23.3,16.2,26,'floresta'),saida(-21.4,-6,-20.3,0,'pantano'),saida(20.3,-6,21.4,0,'pradaria')],seguro=1,nome='Cidade Real de Aldren',sub='Capital: cidade segura')
