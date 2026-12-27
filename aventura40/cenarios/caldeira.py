from kit import *
import kit,modelos4 as M4
random.seed(9)
sol.data.color=(1,.72,.56); sol.data.energy=3.0
B=[mat('b%d'%i,c) for i,c in enumerate(((78,56,66),(98,70,76),(60,44,56),(116,82,82)))]; TOPO=matr('topo',[(96,74,82),(118,92,96),(142,112,110)],.9); LAV=[(255,214,90),(255,150,40),(236,88,30),(170,44,32)]; LVM=mat('lvm',(255,160,50)); CIN=matr('cin',[(70,54,62),(92,72,78),(114,90,92)],2); FERR=matr('ferr',[(84,88,108),(112,118,138),(146,152,170)],1.6); OURO=mat('ouro',(236,178,72)); CRV=mat('crv',(255,96,60))
L1=lambda x:4.6+1.4*math.sin(x*.32+.5)+.4*math.sin(x*1.1); L2=[(-15,-6.5),(-9,-7.4),(-5,-10),(-4.4,-16)]; L3=[(15.5,-3),(10.5,-4.8),(8.2,-9),(9.2,-16)]
def lava(x,y): d1=abs(y-L1(x))-1.05; return min(d1,dist(L2,x,y)-1.35,dist(L3,x,y)-1.5)+fbm(x,y,.8,4)*.5
PX=-.6; TR=[[(-.6,-16),(-.2,-6),(-.6,0),(-.6,11)],[(-.4,-2.4),(-7,-1.2),(-15,-1.6)],[(-.4,-2.4),(5,-.2),(15,1.2)]]; via=lambda x,y:min(dist(P,x,y) for P in TR)
def f(x,y,r):
    d=lava(x,y); n=fbm(x,y,.32)*.6+fbm(x,y,1.4,5)*.4
    if d<0: w=fbm(x*1.2,y,.9,7); return (LAV[3] if w>.33 else LAV[2] if d>-.16 else LAV[0] if w<-.12 else LAV[1] if w<.14 else LAV[2]),-.5
    if d<.4: return (52,36,44),-.5+d*1.25
    k=abs(fbm(x,y,.75,3)); v=via(x,y)*.66+fbm(x,y,.9,9)*.3
    if v<.9: return ((132,104,102) if n<.1 else (152,122,116)) if v<.78 else (98,74,78),0
    return ((70,52,62),(86,64,72),(104,80,86),(124,96,98))[max(0,min(3,int((n+.55)*3.4+(r-.5)*.2)))],.1*fbm(x,y,.5,2)
chao(f)
def mesa(x,y,rx,ry,h,col=1):
    k=max(3,round(h/.5)); Peca().mesa(x,y,-.6,rx,ry,[(h+.5)/k*rs(.8,1.2) for _ in range(k)],B,.28,topo=TOPO,inc=.045).fecha('mesa',y-ry*.9)
    for i in range(6): a=i*math.tau/6; COL.append(['c',x+math.cos(a)*rx*.52,y+math.sin(a)*ry*.52,min(rx,ry)*.55])
    COL.append(['c',x,y,min(rx,ry)*.8])
for q in((-13,13,3.6,2.6,3.4),(-8.6,13.4,2.8,2.2,3.8),(-4.9,13.6,1.9,1.8,3.2),(3.7,13.6,1.9,1.8,3.2),(7.6,13.4,2.8,2.2,3.8),(12.6,13,3.6,2.6,3.4),(-13.4,8.6,1.8,1.4,2.2),(13.2,8.4,1.9,1.5,2.4),(-13.2,-11.6,2.6,2.4,2.6),(-9.4,-13.4,2.2,1.5,1.8),(13.2,-8.6,2.0,2.6,2.8),(12.6,-13.6,2.4,1.6,2.0),(-13.4,2.2,1.6,1.3,1.8),(12.9,3.9,1.4,1.0,1.6)): mesa(*q)
def basalto(x,y,n,e):   # colunas de basalto
    s=Peca()
    for k in range(n): a=k*2.4; r=.36*math.sqrt(k)*e; h=rs(.9,2.4)*e*(1-.07*k); s.cil(x+math.cos(a)*r,y+math.sin(a)*r*.8,-.05,.34*e,h,B[k%4],.33*e,6).cil(x+math.cos(a)*r,y+math.sin(a)*r*.8,h-.06,.34*e,.06,TOPO,.33*e,6)
    s.fecha('basalto',y-.5*e,['c',x,y,.36*math.sqrt(n)*e+.15])
for q in((-6.4,-4.4,9,1.0),(5.6,-5.6,10,1.05),(-10.6,-3.9,6,.8),(8.8,2.4,7,.8),(-4.4,1.6,7,.8),(4.6,8.0,8,.9),(-6.4,8.2,8,.95),(-9.6,.8,6,.85),(2.8,-12.6,7,.9)): basalto(*q)
# ponte de pedra sobre a lava
yl=L1(PX); s=Peca()
for k in range(11):
    for j in range(3): s.cx(PX-.72+j*.72,yl-1.95+k*.39,.04+rs(0,.03),.7,.37,.16,PED if (k+j)%3 else FERR)
s.fecha('ponte_piso')
for l in(-1,1):
    X=PX+l*1.2; s=Peca()
    for k in range(5): s.cx(X,yl-1.9+k*.95,.35,.3,.34,.75,FERR)
    s.cx(X,yl,.62,.22,4.1,.16,PED); s.fecha('mureta',yl-1.95); COL.append(['r',X-.2,yl-2.15,X+.2,yl+2.15])
# portão da Forja: fachada anã na montanha
s=Peca(); Y=9.7; s.cx(PX,Y+.6,1.9,5.0,1.0,3.9,FERR).cx(PX,Y+.5,3.95,5.6,1.3,.4,PED).cx(PX,Y+.5,4.35,3.6,1.1,.45,FERR).cx(PX,Y+.5,4.72,2.0,.9,.35,PED)
for l in(-1,1): s.cx(PX+l*2.1,Y-.05,1.9,.7,.5,3.8,PED).cx(PX+l*2.1,Y-.1,.25,.95,.65,.5,FERR).cx(PX+l*2.1,Y-.1,3.6,.95,.65,.4,FERR); [s.cx(PX+l*2.1,Y-.33,.9+k*.6,.3,.08,.3,CRV,ry=math.pi/4) for k in range(4)]
s.cx(PX,Y+.05,1.45,2.7,.2,2.9,PED).cx(PX,Y-.03,1.35,2.3,.16,2.6,FER)
for l in(-1,1): s.cx(PX+l*.58,Y-.13,1.35,1.06,.1,2.5,CIN).cx(PX+l*.58,Y-.2,1.35,.12,.06,2.5,OURO); [s.cx(PX+l*.58,Y-.2,z,1.0,.06,.12,OURO) for z in(.4,1.4,2.3)]; s.cil(PX+l*.2,Y-.2,1.3,.12,.08,OURO,rx=math.pi/2)
s.pedra(PX,Y-.25,3.15,(.42,.2,.42),CRV,.1).cx(PX,Y-.1,3.15,1.2,.12,.3,OURO)
for k in range(3): s.cx(PX,Y-.45-k*.4,.24-k*.09,3.4+k*.3,.42,.16,PED2)
s.fecha('portao',Y-.3,['r',PX-2.9,Y-.35,PX+2.9,Y+1.5]); BR.append((PX,Y-.2,3.15,'b'))
def estatua(x,y):   # guardião de pedra com martelo
    s=Peca().cx(x,y,.3,1.3,1.1,.6,PED).cx(x,y,.68,1.05,.9,.2,FERR).cx(x-.22,y,1.05,.3,.36,.6,CIN).cx(x+.22,y,1.05,.3,.36,.6,CIN).cx(x,y,1.65,.86,.55,.75,CIN).cx(x,y-.29,1.6,.5,.06,.5,FERR).pedra(x,y,2.3,(.32,.32,.34),CIN,.08).cx(x,y-.24,2.05,.36,.22,.42,FERR).cil(x,y,2.5,.35,.16,OURO,.26,8).cx(x-.12,y-.31,2.36,.08,.05,.07,CRV).cx(x+.12,y-.31,2.36,.08,.05,.07,CRV)
    for l in(-1,1): s.pedra(x+l*.55,y,1.95,(.3,.3,.26),FERR,.1).cx(x+l*.55,y-.15,1.5,.24,.3,.7,CIN)
    s.cx(x,y-.45,1.3,.12,.12,1.5,MAE).cx(x,y-.45,.85,.62,.36,.36,FERR).cx(x,y-.64,.85,.3,.04,.2,OURO).fecha('estatua',y-.5,['r',x-.65,y-.55,x+.65,y+.55])
estatua(PX-3.7,8.6); estatua(PX+3.7,8.6)
def braseiro(x,y): s=Peca().cil(x,y,0,.34,.14,FER,.3).cil(x,y,.1,.1,.75,FER).cil(x,y,.8,.2,.3,FER,.44).cil(x,y,1.06,.36,.1,FOGO,.3).cil(x,y,1.1,.2,.42,FOGO,0,7); s.fecha('braseiro',y,['c',x,y,.36]); BR.append((x,y,1.15,'b'))
braseiro=troca(braseiro,kit.braseiro)
for x,y in((PX-1.9,1.6),(PX+1.9,1.6),(PX-1.75,7.5),(PX+1.75,7.5),(-2.6,-6.4),(2.2,-6.2)): braseiro(x,y)
# trilho com vagonete de minério
s=Peca(); y=-3.4
for k in range(15): s.cx(4.4+k*.42,y+.6+k*.12,.05,.14,.95,.08,MAE)
for l in(-.3,.3): s.linha([(4.2,y+.55+l,.13),(10.6,y+2.38+l,.13)],.045,FER)
s.fecha('trilho'); s=Peca().cx(7.4,y+1.46,.55,1.25,.85,.6,FERR,rz=.28).cx(7.4,y+1.46,.86,1.35,.95,.1,FER,rz=.28)
for k in range(9): s.pedra(7.4+rs(-.42,.42),y+1.46+rs(-.22,.22),.95,(.2,.2,.18),CRV if k%3==0 else B[k%4],.4)
for a in(-.4,.4): s.cil(7.4+a+.1,y+.98+a*.28,.22,.2,.1,FER,rx=math.pi/2)
s.fecha('vagonete',y+1.0,['r',6.7,y+.9,8.1,y+2.0])
def tronco(x,y,e):
    s=Peca(); m=CIN; s.linha([(x,y,0),(x+.1*e,y,e),(x-.1*e,y,2*e),(x+.2*e,y,2.9*e)],.14*e,m,7)
    for z,dx,dz in((1.2,.9,.8),(1.6,-1,.7),(2.1,.6,.7),(2.3,-.5,.6)): s.linha([(x,y,z*e),(x+dx*.6*e,y-.1,(z+dz*.4)*e),(x+dx*e,y-.15,(z+dz)*e)],.06*e,m,5)
    s.fecha('tronco',y,['c',x,y,.3*e])
tronco=troca(tronco,lambda x,y,e:kit.morta.des(x,y,e,CIN))
for q in((-3.4,-3.8,.9),(9.9,-.9,.8),(3.6,-9.0,.95),(-11.6,-.0,.8),(-9.6,9.4,.9),(9.0,9.2,.95),(-1.9,-12.4,.8)): tronco(*q)
for q in((3.2,2.0,.45),(-2.9,-9.6,.45),(1.9,-9.8,.35),(-8.0,-2.8,.4),(11.4,-1.2,.45),(-6.4,6.2,.35)): rocha(*q,m=B[1])
s=Peca()
for i in range(130):
    x,y=rs(-14,14),rs(-14,15)
    if lava(x,y)>.4: s.pedra(x,y,.04,(rs(.06,.17),rs(.06,.14),.1),B[i%4] if i%7 else LVM,.3,1)
for i in range(26):
    x,y=rs(-14,14),rs(-14,15)
    if lava(x,y)<-.6: s.pedra(x,y,-.45,(rs(.2,.5),rs(.16,.36),.1),B[i%3],.4)
s.fecha('pedrinhas')
fecha('caldeira',lambda x,y:abs(x)<13.9 and -13.6<y<12 and (lava(x,y)>.35 or (abs(x-PX)<1.05 and abs(y-yl)<2.3)),LAV[:3]+[(255,96,60),(236,178,72)],(-.3,-5),entradas=dict(mata=[PX_(-12.8),PY_(-1.5),2],passo_brasas=[PX_(12.8),PY_(.9),6],cinzas=[PX_(-.5),PY_(-12.4),4]),saidas=[saida(-14.5,-3.4,-13.4,.4,'mata'),saida(13.4,-.8,14.5,2.8,'passo_brasas'),saida(-2.4,-15,1.4,-13.2,'cinzas')],nv=[19,22],nome='Caldeira de Brasa',sub='Níveis 19–22')
