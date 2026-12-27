# Vila de Ribeira, maior (26/dez/2026, pedido do dono): TAM=2160x1458 CENTRO=.75 RAIO=.27 python3 ribeira.py
# O templo, o estábulo, a barraca de artefatos e a estátua entram pelo jogo (vilas.js e sistemas.js): os lugares deles ficam livres aqui.
from kit import *
import kit,modelos4 as M4
random.seed(11)
rio=lambda y:14.0+1.3*math.sin(y*.2+.6)+.5*math.sin(y*.55)
LR=1.75; RU=[[(-22,-1),(-12,-1.2),(-6,-.9),(0,0),(6,-.9),(14,-1.1),(22,-1.2)],[(0,0),(.7,5),(1.4,11),(.8,22)],[(0,0),(-3.4,-5.4),(-6.6,-8.6),(-7.4,-10.2)],[(0,0),(1.6,-6),(1.0,-13.4)],[(1.4,-5.2),(4.4,-9.6),(5.2,-11.4),(7.3,-11.8)],[(1.0,6.6),(4,6.6),(7.5,7.2)],[(1.3,10.6),(-2.4,11.2),(-4.3,11.4)],[(-10.5,-1),(-10.5,2.6)],[(-15.4,-1),(-18.9,3),(-17,9.6),(-16.2,11.8)],[(-15.4,-9.8),(-11.6,-10.2),(-7.4,-10.2)],[(1.0,-13.4),(-4,-14.6),(-10,-13.2),(-15.4,-10.6)]]
rua=lambda x,y:min(dist(P,x,y) for P in RU)
G=[(62,116,60),(82,142,64),(108,166,70),(134,186,80)]; T=[(142,106,70),(172,132,86),(198,160,106)]; AG=[(40,104,150),(58,134,176),(92,170,200)]
HOR=[(4.4,15.4,8.6,18.4),(-11.4,16.0,-7.6,18.8)]; TRI=(-19.0,-18.6,-12.2,-13.6)
def f(x,y,r):
    n=fbm(x,y,.3)*.6+fbm(x,y,1.5,5)*.4; dr=abs(x-rio(y))+fbm(x,y,.9,3)*.45; dp=math.hypot(x,y*1.05)
    if dr<LR: p=LR-dr; w=fbm(x*1.6,y*.5,1.2,8); return AG[0 if p>.9 and w<.12 else 2 if w>.3 or p<.22 else 1],-.42
    if dr<LR+.5: return ((188,170,124) if n>-.1 else (150,140,120)),-.42+(dr-LR)*.84
    for a,b,c,d in HOR:
        if a<x<c and b<y<d: return ((98,66,46) if (y*2.2)%1<.55 else (124,86,58)),.06 if (y*2.2)%1<.55 else 0
    d=rua(x,y)*.52+fbm(x,y,1.0,9)*.3
    if dp<4.3: return (132,128,124),-.03
    if d<.85: return T[0 if d>.72 or n<-.2 else 1 if n<.22 else 2],-.03
    if TRI[0]<x<TRI[2] and TRI[1]<y<TRI[3]: return (164,126,64),0
    return G[max(0,min(3,int((n+.55)*3.3+(r-.5)*.25)))],.08*fbm(x,y,.5,2)
chao(f)
# praça redonda de pedra com a fonte
s=Peca()
for k in range(1,9):
    n=max(6,int(k*6.2))
    for j in range(n): a=(j+.5*(k%2))/n*math.tau; r=k*.49; s.cx(math.cos(a)*r,math.sin(a)*r,.0+rs(0,.025),.44,2*math.pi*r/n*.9,.1,PED2 if random.random()<.75 else PED,rz=a)
s.fecha('praca')
AGM=mat('agm',(108,200,226))
with M4.quieto(): M4.fonte(0,0,1.03).fecha('fonte',-1.0)
Peca.CAP=[]; s=Peca().cil(0,0,0,1.15,.5,PED2,1.15,16).cil(0,0,.42,.95,.1,AGM,.95,16).cil(0,0,.3,.2,1.1,PED2,.16).cil(0,0,1.3,.2,.2,PED2,.6,12).cil(0,0,1.46,.5,.06,AGM,.5,12).cil(0,0,1.45,.1,.5,PED,.02,8); s.fecha('fonte',-1.0,['c',0,0,1.15]); Peca.CAP=None
casa(-4.3,13.4,4.4,3.0); casa(6.6,9.2,3.8,2.8,porta=.9,rot='taverna'); casa(-15.4,-8.0,4.0,2.8,porta=-.8); casa(-16.2,13.6,4.0,2.8,porta=.6); casa(7.3,-9.6,4.2,3.0,rot='ferraria')
# moinho
moinho(-7.4,-11.9)
# ponte de madeira
yb=-1.1; xb=rio(yb); s=Peca()
for k in range(17): s.cx(xb-2.7+k*.34,yb,.05+.0*k+rs(0,.02),.31,2.0,.12,MAD)
s.fecha('ponte_piso')
for yy,n in((yb+1.05,'gp1'),(yb-1.05,'gp2')):
    s=Peca()
    for k in range(6): s.cx(xb-2.7+k*1.08,yy,.35,.16,.16,.9,MAE)
    s.cx(xb,yy,.72,5.7,.1,.12,MAD).cx(xb,yy,.4,5.7,.08,.09,MAD); s.fecha('guarda',yy); COL.append(['r',xb-2.9,yy-.08,xb+2.9,yy+.08])
# hortas
VERD=[matr('v1',[(54,120,54),(84,156,62),(120,190,84)],6),matr('v2',[(66,132,84),(104,170,104),(150,206,134)],6)]; ABO=mat('abo',(236,138,50))
for i,(a,b,c,d) in enumerate(HOR):
    s=Peca(); y=b+.35
    while y<d-.2:
        x=a+.35
        while x<c-.2:
            s.pedra(x,y,.14,(.17,.17,.16),VERD[(i+int(y*2.2))%2],.5); (random.random()<.3) and s.pedra(x+.12,y-.14,.12,(.12,.12,.1),ABO,.1); x+=.42
        y+=.455
    s.fecha('horta'); cerca([(a-.2,b-.2),(c+.2,b-.2)]); cerca([(a-.2,d+.2),(c+.2,d+.2)]); cerca([(a-.2,b-.2),(a-.2,d+.2)]); cerca([(c+.2,b-.2),(c+.2,d+.2)])
trigal(*TRI)
# bancas do mercado, carroça, barris, poço
def banca(x,y,c1,c2):
    s=Peca()
    for a in(-.9,.9):
        for b in(-.45,.45): s.cx(x+a,y+b,.85 if b>0 else .75,.1,.1,1.7 if b>0 else 1.5,MAE)
    for k in range(6): s.cx(x-1.05+k*.42+.0,y-.05,1.62,.42,1.35,.07,(c1,c2)[k%2],rx=.18)
    s.cx(x,y-.1,.55,1.9,.7,.12,MAD).cx(x,y-.42,.28,1.9,.06,.5,MAE)
    for k in range(12): s.pedra(x-.75+(k%6)*.3,y-.28+(k//6)*.28,.68,(.11,.11,.1),random.choice(FLO[:2]+[ABO,VERD[0]]),.1)
    s.fecha('banca',y-.45,['r',x-1.05,y-.5,x+1.05,y+.45])
banca=troca(banca,kit.banca)
VM=mat('vm',(206,70,70)); BRC=mat('pnb',(244,238,224)); AZC=mat('azc',(74,122,192)); banca(-6.2,2.5,VM,BRC)
s=Peca(); barril(s,9.95,-9.0); barril(s,10.25,-9.5,.9); caixote(s,10.1,-10.5); caixote(s,10.15,-10.45,.45,.6,.4); s.fecha('tralha',-10.6,[['c',10.1,-9.3,.45],['r',9.8,-10.8,10.5,-10.2]])
y=-16.4; WX=-10.2
with M4.quieto(): s=Peca(); M4.carroca(s,WX,y,'feno'); s.fecha('carroca',y-.6)
Peca.CAP=[]; s=Peca().cx(WX,y,.55,1.9,1.0,.12,MAD).cx(WX,y-.5,.78,1.9,.07,.4,MAD).cx(WX,y+.5,.78,1.9,.07,.4,MAD).pedra(WX-.1,y,.85,(.75,.45,.35),PALHA,.3)
for a in(-.55,.55): s.cil(WX+a,y-.52,.4,.4,.1,MAE,rx=math.pi/2,n=14).cil(WX+a,y-.6,.4,.12,.06,FER,rx=math.pi/2)
s.linha([(WX+.9,y-.3,.55),(WX+2.1,y-.3,.15)],.05,MAE); s.fecha('carroca',y-.6,['r',WX-1,y-.6,WX+1,y+.55]); Peca.CAP=None
for x,y in((-4.9,-2.9),(4.9,-2.9),(4.6,3.0),(-1.3,7.4),(3.2,12.6),(-8.2,-2.9),(-13.4,1.0),(9.8,1.0),(-1.6,-9.4),(-13.0,11.2)): poste(x,y)
cerca([(-19.6,1.6),(-16.6,1.6)]); cerca([(-19.4,-3.2),(-13.6,-3.2)]); cerca([(-19.4,-13.0),(-12.0,-13.0)])
for x,y,e,f_ in((-18.6,18.6,1.2,0),(-14.2,19.6,1.05,1),(-19.0,6.6,1.1,1),(-4.6,19.4,1.0,0),(-18.8,11.0,1.0,1),(11.4,18.8,1.0,1),(17.6,16.4,1.2,0),(18.6,10.6,1.1,1),(17.4,4.8,1.05,0),(17.8,-9.2,1.0,1),(18.8,-13.4,1.1,0),(16.4,-16.6,1.0,1),(10.6,-17.4,1.1,0),(5.2,-17.6,1.0,1),(-4.2,-18.4,1.1,0),(-18.6,-5.6,1.0,1),(3.4,19.6,.95,0),(-19.0,-11.0,1.0,0)): arvore(x,y,e,f_)
_c=len(COL)   # moita e flor são macias: dá para passar por cima
for x,y,e,c in((-13.9,2.6,.8,0),(-7.6,5.6,.7,2),(3.0,5.2,.7,1),(9.6,7.2,.75,0),(-12.0,-6.8,.7,3),(-18.6,-8.4,.8,1),(10.0,-12.2,.8,0),(-1.4,14.4,.7,3),(-7.6,11.0,.8,2),(4.2,-7.0,.7,1),(18.2,1.6,.8,3),(-5.8,-5.0,.7,0),(9.4,12.4,.7,2),(-13.0,8.0,.8,1),(-18.8,14.4,.7,2),(3.8,-12.8,.7,3),(-3.0,3.9,.6,0),(4.0,-4.4,.7,2)): moita(x,y,e,None,FLO[c])
del COL[_c:]
for x,y,e in((10.4,-5.4,.42),(16.8,7.4,.5),(10.6,14.6,.4),(16.4,-9.0,.45),(-11.0,-4.6,.4),(-1.8,18.0,.4)): rocha(x,y,e)
livre=lambda x,y:abs(x-rio(y))>LR+.7 and rua(x,y)>2.0 and math.hypot(x,y)>4.6 and not any(a-.3<x<c+.3 and b-.3<y<d+.3 for a,b,c,d in HOR+[TRI])
tufos(1050,livre,[(66,130,60),(96,160,66),(150,200,86)]); s=Peca()
for i in range(300):
    x,y=rs(-20,20),rs(-20,21)
    if livre(x,y): [s.cx(x+rs(-.3,.3),y+rs(-.2,.2),.13,.09,.09,.09,FLO[i%4]) for _ in range(3)]
s.fecha('flores')
s=Peca()
for i in range(38):
    y=-20.5+i*1.15; l=1 if i%2 else -1; x=rio(y)+l*(LR+.12)
    if abs(y-yb)>1.6: s.pedra(x,y,-.12,(rs(.2,.34),rs(.2,.3),.24),PED,.4)
s.fecha('margem')
fecha('ribeira',lambda x,y:abs(x)<19.8 and -19.4<y<21.0 and (abs(x-rio(y))>LR+.25 or abs(y-yb)<.95),[(255,150,50),(236,92,98),(250,214,96),(108,200,226)],(0,-3.0),agua=[(rio(y)+rs(-1.2,1.2),y,-.42) for y in [rs(-20,22) for _ in range(210)]],entradas=dict(campos=[PX_(18.7),PY_(-1.1),6],riacho=[PX_(.9),PY_(19.2),0]),portal=dict(casa='i_casa',taverna='i_taverna'),
 npcs=pp([(1.2,3.6,'elisa',0),(-3.0,-6.4,'odilon',60),(4.34,-11.1,'tonho',0),(-9.8,-9.6,'lia',40),(-4.3,3.2,'zeca',0),(1.8,14.8,'dimas',50),(11.1,4.2,'juvencio',0),(9.0,-3.2,'iara',0)]),
 rondas=[['v1',pp([(1.0,6.4),(1.4,3.4),(-2.3,2.3),(-3.05,-3.4),(-5.4,-7.4),(-3.05,-3.4),(-2.3,2.3),(1.4,3.4)])],['v2',pp([(-18.2,-1.1),(-8,-1.0),(-3.6,-2.0),(3.6,-2.2),(10.2,-1.0),(3.6,-2.2),(-3.6,-2.0),(-8,-1)])],['v3',pp([(1.0,18.4),(1.3,10),(4.2,6.6),(6.5,6.7),(4.2,6.6),(1.3,10)])]],
 saidas=[saida(19.3,-2.7,20.3,.5,'campos'),saida(-1.0,20.3,2.8,22.5,'riacho'),saida(-20.3,-2.7,-19.5,.6,'',msg='A estrada para o oeste ainda está fechada')],nome='Vila de Ribeira',sub='Início dos humanos')
