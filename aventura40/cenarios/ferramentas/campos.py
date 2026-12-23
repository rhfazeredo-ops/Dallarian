import os; os.environ['TAM']='2268x1836'
from nat import *
random.seed(17)
QUEI=matr('quei',[(44,38,42),(62,52,54),(84,72,70)],3); CIN=mat('cin',(112,104,106)); BRASA=mat('brasa',(255,132,48)); PAPEL=mat('papel',(230,214,170)); ESC=mat('esc',(150,40,46))
TR=[[(-24,-3),(-12,-2.4),(-4,-.6),(4,.6),(12,-.4),(24,1.2)],[(-4,-.6),(-3.2,-9),(-5.0,-24)],[(4,.6),(8.6,6.6),(12.8,9.4)],[(-12,-2.4),(-12.6,3.4)]]; via=lambda x,y:min(dist(P,x,y) for P in TR)
TG=[(-9.6,2.4,-4.2,7.4),(-2.2,2.8,3.0,7.0),(-19.2,-11.6,-13.2,-6.4),(5.4,-9.4,11.6,-4.4)]; QX,QY=14.2,11.6
rio=lambda x:-17.4+1.0*math.sin(x*.3)+.4*math.sin(x*.9)
G=[(62,116,60),(82,142,64),(108,166,70),(134,186,80)]; T=[(142,106,70),(172,132,86),(198,160,106)]
def f(x,y,r):
    n=fbm(x,y,.26)*.6+fbm(x,y,1.5,5)*.4; dr=abs(y-rio(x))+fbm(x,y,.9,3)*.4
    if dr<1.5 : w=fbm(x*.6,y*1.6,1.2,8); return ((40,104,150) if dr<.7 and w<.12 else (92,170,200) if w>.3 or dr>1.3 else (58,134,176)),-.42
    if dr<2.0: return ((188,170,124) if n>-.1 else (150,140,120)),-.42+(dr-1.5)*.84
    q=math.hypot((x-QX)/5.4,(y-QY)/4.4)+fbm(x,y,.7,6)*.35
    if q<1: return ((58,50,52) if n<-.12 else (78,68,66) if n<.2 else (104,92,86)),0
    if q<1.25: return (120,116,70),0
    for a,b,c,d in TG:
        if a<x<c and b<y<d: return (164,126,64),0
        if a-.35<x<c+.35 and b-.35<y<d+.35: return (128,96,60),0
    d=via(x,y)*.62+fbm(x,y,1,9)*.3
    if d<.85: return T[0 if d>.72 or n<-.2 else 1 if n<.22 else 2],-.03
    return G[max(0,min(3,int((n+.55)*3.3+(r-.5)*.25)))],.08*fbm(x,y,.4,2)
chao(f)
moinho(-12.6,6.6); [trigal(a+.1,b+.1,c,d) for a,b,c,d in TG]
for a,b,c,d in TG: COL.append(['r',a+.2,b+.2,c-.2,d-.2])
casa(6.6,9.6,4.4,3.0,porta=.8)
# celeiro vermelho
s=Peca(); X,Y=-18.0,3.6; VR=matr('vr',[(150,56,48),(176,70,56),(196,86,66)],3); s.cx(X,Y,1.3,4.2,3.4,2.6,VR).cx(X,Y,.12,4.4,3.6,.24,PED2).tri(X,Y,2.6,4.2,3.4,1.9,VR)
for l in(-1,1): 
    for k in range(5): s.cx(X+l*(2.25-(k+.5)*.45),Y,2.6+(k+.5)*.385,.6,3.9,.1,MAE if k%2 else MAD,ry=l*.72)
s.cx(X,Y-1.75,1.15,1.9,.1,2.2,MAE).cx(X,Y-1.8,1.1,1.6,.1,2.0,VR)
for l in(-1,1): s.linha([(X-l*.75,Y-1.88,.2),(X+l*.75,Y-1.88,2.0)],.06,PAR)
s.cx(X,Y-1.76,3.1,.7,.1,.6,PRE:=mat('pre',(36,24,28))); s.fecha('celeiro',Y-1.7,['r',X-2.15,Y-1.75,X+2.15,Y+1.75])
# fazenda queimada e a marca da sombra
s=Peca(); X,Y=QX-.6,QY+1.4
for a,b,h in((-2.2,1.3,2.0),(-.7,1.3,1.3),(.9,1.3,2.3),(2.2,1.3,1.0),(-2.2,-1.1,1.5),(2.2,-1.1,1.9)): s.cx(X+a,Y+b,h/2,.2,.2,h,QUEI,rx=rs(-.08,.08),ry=rs(-.1,.1))
for k in range(9): s.cx(X-2+k*.42,Y+1.35,.4+rs(0,.4),.4,.12,.8+rs(0,.7),QUEI)
for a,b,c,d in((-2.3,1.2,1.4,-.9),(-.4,1.4,2.4,-.6),(-1.8,-1.2,.6,.6)): s.linha([(X+a,Y+b,rs(.9,1.6)),(X+c,Y+d,.12)],.11,QUEI)
s.cx(X+1.5,Y+.9,1.3,.7,.6,2.6,PED).cx(X+1.5,Y+.9,.4,.9,.8,.8,PED).fecha('ruina',Y-1.1,[['r',X-2.4,Y+.9,X+2.4,Y+1.6],['r',X+1.0,Y+.4,X+2,Y+1.3],['c',X-2.2,Y-1.1,.2],['c',X+2.2,Y-1.1,.2]]); BR.append((X-1.2,Y+.4,.2,'f')); BR.append((X+.6,Y-.2,.2,'f')); BR.append((X+1.5,Y+.9,2.6,'f'))
s=Peca()
for i in range(70):
    a=rs(0,6.28); q=rs(0,1)**.6; x,y=QX+math.cos(a)*q*4.9,QY+math.sin(a)*q*3.9; (random.random()<.25 and s.pedra(x,y,.05,(.09,.08,.06),BRASA,.2,1)) or s.cx(x,y,.06,rs(.1,.5),.09,.09,QUEI,rz=rs(0,3))
for cx_,cy_ in((QX-2.6,QY-2.0),(QX+2.8,QY-2.4)):   # marcas de garra gigante
    for k in(-1,0,1): s.linha([(cx_+k*.42,cy_+.8,.02),(cx_+k*.6,cy_-.5-.25*(k==0),.02)],.11,PRE,5)
s.fecha('cinzas')
s=Peca().pedra(QX+1.2,QY-1.6,.12,(.34,.26,.08),ESC,.12,2).pedra(QX+1.25,QY-1.62,.17,(.22,.16,.06),mat('esc2',(206,72,64)),.1,2); s.fecha('escama')
# espantalhos, feno, carroça, cercas, placas
def espantalho(x,y): s=Peca().cx(x,y,.75,.1,.1,1.5,MAE).cx(x,y-.02,1.1,1.1,.09,.09,MAE).cil(x,y,.75,.22,.5,ESC,.16,8).pedra(x,y,1.45,(.16,.16,.17),PALHA,.05).cil(x,y,1.55,.3,.04,MAD,.28,12).cil(x,y,1.57,.17,.2,MAD,.1,10); s.fecha('espantalho',y,['c',x,y,.15])
espantalho(-6.9,1.6); espantalho(8.4,-10.0); espantalho(.4,2.2)
def feno(x,y,e=1): Peca().cil(x,y-.4*e,.42*e,.42*e,.85*e,PALHA,.42*e,16,rx=-math.pi/2).cil(x,y-.42*e,.42*e,.2*e,.02,MAD,.2*e,12,rx=-math.pi/2).fecha('feno',y-.4*e,['r',x-.42*e,y-.4*e,x+.42*e,y+.45*e])
for q in((-15.0,1.4),(-14.4,.8,.9),(-19.6,.8),(3.8,8.2),(12.4,-3.4),(-12.0,-5.6),(-3.0,8.0,.9)): feno(*q)
cerca([(-9.9,2.0),(-7.6,2.0)]); cerca([(-6.2,2.0),(-3.9,2.0)]); cerca([(5.0,-4.0),(9.2,-4.0)]); cerca([(-19.4,-6.0),(-15.0,-6.0)]); cerca([(8.6,8.2),(8.6,11.6)]); cerca([(-15.4,3.2),(-15.4,7.2)])
def placa(x,y): Peca().cx(x,y,.6,.12,.12,1.2,MAE).cx(x+.1,y-.06,1.05,1.0,.08,.3,MAD).cx(x-.05,y-.06,.72,.8,.08,.26,MAD).fecha('placa',y,['c',x,y,.14])
placa(-3.0,-2.6); placa(5.6,-1.2); placa(18.6,-.8)
def acampa(x,y):   # tenda da Lyssa
    s=Peca().add([(x-1,y-.8,0),(x-1,y+.8,0),(x,y+.8,1.5),(x,y-.8,1.5)],[(0,1,2,3)],VERM[1]).add([(x+1,y-.8,0),(x+1,y+.8,0),(x,y+.8,1.5),(x,y-.8,1.5)],[(0,3,2,1)],VERM[0]).add([(x-1,y+.8,0),(x+1,y+.8,0),(x,y+.8,1.5)],[(0,1,2)],VERM[2]).linha([(x,y-.95,1.5),(x,y+.95,1.5)],.05,MAE).linha([(x-1.05,y-.82,0),(x,y-.82,1.6),(x+1.05,y-.82,0)],.045,MAE).cx(x,y,.06,1.2,1.4,.1,PAPEL); s.fecha('tenda',y-.7,['r',x-1,y-.75,x+1,y+.8])
acampa(8.8,3.8); fogueira(10.6,2.6)
for x,y,e,k in((-20,11.8,1.1,0),(-16.4,13.6,1.2,1),(-9.0,12.8,1.1,0),(-5.4,14.6,1.2,0),(-1.2,12.6,1.0,1),(2.4,14.6,1.15,0),(19.8,15.2,1.1,0),(20.2,5.8,1.0,1),(18.8,-5.0,1.1,0),(20.4,-9.4,1.2,1),(15.4,-11.4,1.1,0),(1.6,-12.8,1.1,1),(-9.6,-13.2,1.1,0),(-20.2,-14.0,1.0,1),(-8.2,-7.0,1.0,1),(1.2,-6.2,.95,0),(16.2,4.6,.0,0),(13.8,-13.0,.8,1),(-11.0,-9.4,.8,0),(4.0,-14.2,.9,0),(8.2,14.6,1.0,1),*[(-21+i*2.7+(i%2)*.6,17.6+(i%3)*1.2,1.0+.08*(i%4),i%2) for i in range(17)],*[(-20+i*3.4,22.6+(i%2)*1.2,1.15,(i+1)%2) for i in range(13)],(-17,-23.4,1.1,0),(-10.6,-22.4,1,1),(2.4,-22.8,1.1,0),(8.8,-23.6,1.1,1),(15.6,-22.6,1.15,0),(20.4,-24,1,1)): e and arvore(x,y,e,k)
for x,y in((10.0,14.8),(19.0,9.2)):   # árvores queimadas
    s=Peca().linha([(x,y,0),(x+.1,y,1.2),(x-.1,y,2.4)],.15,QUEI,7)
    for z,dx,dz in((1.3,.8,.7),(1.6,-.8,.6),(2.0,.5,.6)): s.linha([(x,y,z),(x+dx*.6,y-.1,z+dz*.4),(x+dx,y-.1,z+dz)],.06,QUEI,5)
    s.fecha('tronco',y,['c',x,y,.25])
for x,y,e in((-10.8,-11.4,.45),(14.6,-7.8,.5),(3.2,-9.2,.4),(18.4,2.8,.45),(-17.6,-.4,.35),(-.6,10.2,.45)): rocha(x,y,e)
for x,y,e,c in((-16.8,-3.8,.8,0),(-9.0,-.2,.7,1),(6.8,-2.4,.75,2),(14.2,2.0,.8,3),(-6.6,-3.6,.8,1),(9.8,11.4,.7,0),(-1.0,-4.4,.75,2),(16.4,-2.2,.7,1),(-19.8,7.4,.8,3)): moita(x,y,e,None,FLO[c])
# ponte do sul
xb=-4.7; yb=rio(xb); s=Peca()
for k in range(13): s.cx(xb,yb-2.1+k*.34,.05+rs(0,.02),2.4,.31,.12,MAD)
s.fecha('ponte_piso')
for l in(-1.2,1.2):
    s=Peca(); [s.cx(xb+l,yb-2+k*1.0,.35,.16,.16,.9,MAE) for k in range(5)]; s.cx(xb+l,yb,.72,.1,4.4,.12,MAD).cx(xb+l,yb,.4,.08,4.4,.09,MAD).fecha('guarda',yb-2); COL.append(['r',xb+l-.08,yb-2.2,xb+l+.08,yb+2.2])
s=Peca().cx(xb,yb-1.7,.55,2.6,.12,.16,MAE,rz=.12).cx(xb,yb-1.75,.55,2.6,.12,.16,MAE,rz=-.12).fecha('barreira',yb-1.7,['r',xb-1.2,yb-1.8,xb+1.2,yb-1.6])
livre=lambda x,y:abs(y-rio(x))>2.3 and via(x,y)>1.8 and math.hypot((x-QX)/5.4,(y-QY)/4.4)>1.3 and not any(a-.5<x<c+.5 and b-.5<y<d+.5 for a,b,c,d in TG)
tufos(900,livre,[(66,130,60),(96,160,66),(150,200,86)]); s=Peca()
for i in range(260):
    x,y=rs(-21,21),rs(-16,17)
    if livre(x,y): [s.cx(x+rs(-.3,.3),y+rs(-.2,.2),.13,.09,.09,.09,FLO[i%4]) for _ in range(3)]
s.fecha('flores')
anda=lambda x,y:abs(x)<20.95 and -21.5<y<15.6 and (abs(y-rio(x))>1.8 or abs(x-xb)<1.05)
def solto(n,x0,y0,x1,y1,k,r=1.1):
    L=[]
    while len(L)<n:
        x,y=rs(x0,x1),rs(y0,y1)
        if anda(x,y) and livre(x,y) and all(math.hypot(x-q[0],y-q[1])>2 for q in L) and all((math.hypot(x-c[1],y-c[2])>c[3]+r) if c[0]=='c' else not(c[1]-r<x<c[3]+r and c[2]-r<y<c[4]+r) for c in COL): L.append((x,y,k))
    return L
MB=solto(7,-19,-13,11,-3,'javali')+solto(4,-10,-13,14,-4,'javali')+solto(7,-14,8.4,7,14.4,'lobo')+solto(4,13,-12,20,5,'lobo')+solto(1,-19,10,-12,12.6,'lobo2')+solto(1,10,-13,19,-8,'javali2')
EV=solto(11,-19,-14,19,13,'erva',.5)
fecha('campos',anda,[(255,150,50),(236,92,98),(250,214,96),(255,132,48)],(-19.6,-2.9),n=58,agua=[(x,rio(x)+rs(-1,1),-.42) for x in [rs(-21,21) for _ in range(120)]],nome='Campos do Moinho',sub='Níveis 1–3',
 npcs=pp([(8.4,2.0,'lyssa',0)]),mobs=pp(MB),ervas=pp(EV),pontos=pp([(QX-.8,QY+.5,'Um celeiro partido ao meio, como se tivesse sido pisado.'),(QX-2.6,QY-2.6,'Marcas de garra do tamanho de uma carroça.'),(QX+1.2,QY-2.2,'Uma escama vermelha, ainda quente.')]),
 entradas=dict(ribeira=[PX_(-19.4),PY_(-2.9),2]),portal=dict(casa='i_casa'),saidas=[saida(-21.2,-4.8,-20.2,-1.2,'ribeira'),saida(20.3,-.6,21.2,2.8,'',msg='Trigais da Encruzilhada: em breve'),saida(-6,-20.5,-3.4,-18.2,'',msg='A ponte para o Lago Espelhado está quebrada')])
