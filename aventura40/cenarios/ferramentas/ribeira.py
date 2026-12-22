from nat import *
random.seed(11)
rio=lambda y:8.9+1.5*math.sin(y*.22+.6)+.5*math.sin(y*.6)
LR=1.75; RU=[[(-15,-1.2),(-6,-1),(-1,-.6),(4,-1.2),(15.5,-1.4)],[(-1,-.6),(-1.2,5),(-.2,9),(.4,17)],[(-1,-.6),(-2.6,-6),(-6.2,-8.2)],[(-1,-.6),(2.2,-5.4),(2.6,-7.4)],[(-6,-1),(-6.6,1.4)],[(-1.2,3.7),(4.4,3.6)],[(-1.1,7),(-5.4,7.2)]]
rua=lambda x,y:min(dist(P,x,y) for P in RU)
G=[(62,116,60),(82,142,64),(108,166,70),(134,186,80)]; T=[(142,106,70),(172,132,86),(198,160,106)]; AG=[(40,104,150),(58,134,176),(92,170,200)]
HOR=[(-12.4,6.4,-9.6,9.6),(2.9,9.6,6.3,12.0)]; TRI=(-13.8,-13.6,-9.0,-10.2)
def f(x,y,r):
    n=fbm(x,y,.3)*.6+fbm(x,y,1.5,5)*.4; dr=abs(x-rio(y))+fbm(x,y,.9,3)*.45; dp=math.hypot(x+1,(y+.6)*1.05)
    if dr<LR: p=LR-dr; w=fbm(x*1.6,y*.5,1.2,8); return AG[0 if p>.9 and w<.12 else 2 if w>.3 or p<.22 else 1],-.42
    if dr<LR+.5: return ((188,170,124) if n>-.1 else (150,140,120)),-.42+(dr-LR)*.84
    for a,b,c,d in HOR:
        if a<x<c and b<y<d: return ((98,66,46) if (y*2.2)%1<.55 else (124,86,58)),.06 if (y*2.2)%1<.55 else 0
    d=rua(x,y)*.62+fbm(x,y,1.0,9)*.3
    if dp<3.1: return (132,128,124),-.03
    if d<.85: return T[0 if d>.72 or n<-.2 else 1 if n<.22 else 2],-.03
    if TRI[0]<x<TRI[2] and TRI[1]<y<TRI[3]: return (164,126,64),0
    return G[max(0,min(3,int((n+.55)*3.3+(r-.5)*.25)))],.08*fbm(x,y,.5,2)
chao(f)
# praça redonda de pedra com a fonte
s=Peca()
for k in range(1,7):
    n=max(6,int(k*6.2))
    for j in range(n): a=(j+.5*(k%2))/n*math.tau; r=k*.49; s.cx(-1+math.cos(a)*r,-.6+math.sin(a)*r,.0+rs(0,.025),.44,2*math.pi*r/n*.9,.1,PED2 if random.random()<.75 else PED,rz=a)
s.fecha('praca')
AGM=mat('agm',(108,200,226)); s=Peca().cil(-1,-.6,0,1.15,.5,PED2,1.15,16).cil(-1,-.6,.42,.95,.1,AGM,.95,16).cil(-1,-.6,.3,.2,1.1,PED2,.16).cil(-1,-.6,1.3,.2,.2,PED2,.6,12).cil(-1,-.6,1.46,.5,.06,AGM,.5,12).cil(-1,-.6,1.45,.1,.5,PED,.02,8); s.fecha('fonte',-1.6,['c',-1,-.6,1.2])
casa(-5.4,9.4,4.4,3.0); casa(3.6,5.7,3.8,2.8,porta=.9); casa(-10.6,-4.6,4.0,2.8,porta=-.8); casa(4.2,-9.6,4.2,3.0,rot='ferraria')
# capela com torre
casa(-6.7,3.7,3.4,3.6,2.4,cham=0,rot='capela'); s=Peca().cx(-9.3,3.2,2.3,1.9,1.9,4.6,PAR)
for z in(.2,2.4,4.55): s.cx(-9.3,3.2,z,2.1,2.1,.24,PED2 if z<1 else MAE)
for a in(-.9,.9): s.cx(-9.3+a,2.22,2.3,.16,.12,4.5,MAE)
s.cx(-9.3,2.2,3.7,.8,.12,1.1,MAE).cx(-9.3,2.16,3.65,.56,.12,.8,VID).cil(-9.3,3.2,4.6,1.55,2.4,AZ[1],0,4,rz=math.pi/4).cx(-9.3,3.2,7.2,.1,.1,.8,VID).cx(-9.3,3.2,7.3,.45,.1,.1,VID); s.fecha('torre',2.2,['r',-10.35,2.1,-8.25,4.3])
# moinho
MX,MY=-6.6,-10.2; s=Peca().cil(MX,MY,0,1.6,.5,PED2,1.55,14).cil(MX,MY,.4,1.42,3.4,PAR,1.0,14)
for z in(1.4,2.6,3.7): s.cil(MX,MY,z,1.36-z*.11+.03,.14,MAE,None,14)
for k in range(4): r=1.4-k*.34; s.cil(MX,MY,3.8+k*.38,r,.42,AZ[k%4],r-.3,14)
s.cx(MX,MY-1.44,.95,.8,.2,1.3,MAE).cx(MX,MY-1.5,.9,.58,.2,1.14,MAD).cx(MX,MY-1.15,2.5,.5,.3,.55,VID); H=Vector((MX,MY-1.5,3.7)); VELA=mat('vela',(240,230,206))
s.cil(MX,MY-1.05,3.7,.16,.7,MAE,rx=math.pi/2)
for k in range(4):
    a=k*math.pi/2+.5; d=Vector((math.cos(a),0,math.sin(a))); p=Vector((-d.z,0,d.x)); s.linha([H,H+d*2.7],.06,MAE)
    s.add([H+d*.7,H+d*2.6,H+d*2.6+p*.62,H+d*.7+p*.62],[(0,1,2,3)],VELA)
    for q in(.7,1.17,1.65,2.12,2.6): s.linha([H+d*q-Vector((0,.03,0)),H+d*q+p*.62-Vector((0,.03,0))],.035,MAE)
s.fecha('moinho',MY-1.5,['c',MX,MY,1.6])
# ponte de madeira
yb=-1.35; xb=rio(yb); s=Peca()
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
s=Peca(); y=TRI[1]
while y<TRI[3]:
    x=TRI[0]
    while x<TRI[2]: q=rs(-.06,.06); s.linha([(x,y,0),(x+q,y,.55)],.03,PALHA,4).cx(x+q,y,.62,.11,.09,.24,PALHA); x+=.27
    y+=.27
s.fecha('trigo'); COL.append(['r',*TRI])
# bancas do mercado, carroça, barris, poço
def banca(x,y,c1,c2):
    s=Peca()
    for a in(-.9,.9):
        for b in(-.45,.45): s.cx(x+a,y+b,.85 if b>0 else .75,.1,.1,1.7 if b>0 else 1.5,MAE)
    for k in range(6): s.cx(x-1.05+k*.42+.0,y-.05,1.62,.42,1.35,.07,(c1,c2)[k%2],rx=.18)
    s.cx(x,y-.1,.55,1.9,.7,.12,MAD).cx(x,y-.42,.28,1.9,.06,.5,MAE)
    for k in range(12): s.pedra(x-.75+(k%6)*.3,y-.28+(k//6)*.28,.68,(.11,.11,.1),random.choice(FLO[:2]+[ABO,VERD[0]]),.1)
    s.fecha('banca',y-.45,['r',x-1.05,y-.5,x+1.05,y+.45])
VM=mat('vm',(206,70,70)); BRC=mat('brc',(244,238,224)); AZC=mat('azc',(74,122,192)); banca(-3.6,1.7,VM,BRC); banca(2.9,1.3,AZC,BRC)
s=Peca(); barril(s,1.6,-7.9); barril(s,1.15,-8.3,.9); caixote(s,6.9,-8.3); caixote(s,7.0,-8.25,.45,.6,.4); caixote(s,6.4,-8.6,.5); s.fecha('tralha',-8.5,[['c',1.4,-8.1,.45],['r',6.1,-8.9,7.3,-8]])
s=Peca().cx(2.2,-5.0+1.9,.5,1.9,1.0,.12,MAD); y=-3.1; s=Peca().cx(4.9,y,.55,1.9,1.0,.12,MAD).cx(4.9,y-.5,.78,1.9,.07,.4,MAD).cx(4.9,y+.5,.78,1.9,.07,.4,MAD).pedra(4.8,y,.85,(.75,.45,.35),PALHA,.3)
for a in(-.55,.55): s.cil(4.9+a,y-.52,.4,.4,.1,MAE,rx=math.pi/2,n=14).cil(4.9+a,y-.6,.4,.12,.06,FER,rx=math.pi/2)
s.linha([(5.8,y-.3,.55),(7.0,y-.3,.15)],.05,MAE); s.fecha('carroca',y-.6,['r',3.9,y-.6,5.9,y+.55])
for x,y in((-3.9,-3.2),(1.9,-2.7),(.6,2.7),(-2.8,6.4),(5.9,1.0),(-9.4,-.1),(-4.9,-6.2)): poste(x,y)
cerca([(-13.6,-2.4),(-8.2,-2.4)]); cerca([(-13.6,.6),(-10.8,.6)])
for x,y,e,f_ in((-12.9,12.6,1.2,0),(-10.6,14.0,1.05,1),(-13.2,3.4,1.1,1),(-12.9,9.6,1.0,0),(3.0,14.6,1.0,0),(-9.0,12.6,1.0,1),(12.9,11.8,1.2,0),(12.6,7.0,1.1,1),(13.2,2.6,1.05,0),(12.4,-5.2,1.1,1),(13.0,-9.6,1.2,0),(11.2,-12.6,1.0,1),(-1.9,-9.4,1.0,1),(.2,-12.8,1.1,0),(-1.6,13.6,.95,1)): arvore(x,y,e,f_)
for x,y,e,c in((-11.2,1.8,.8,0),(-4.6,2.6,.7,2),(1.2,4.6,.7,1),(6.2,4.2,.75,0),(-8.2,-6.3,.7,3),(-12.9,-6.0,.8,1),(6.6,-10.9,.8,0),(-2.4,8.2,.7,3),(-8.4,7.4,.8,2),(4.6,-5.6,.7,1),(11.6,.6,.8,3),(-4.2,-4.6,.7,0),(6.2,3.0,.7,2)): moita(x,y,e,None,FLO[c])
for x,y,e in((6.6,-6.2,.42),(11.4,4.6,.5),(7.0,7.4,.4),(11.2,-7.6,.45),(-12.0,-9.0,.4)): rocha(x,y,e)
livre=lambda x,y:abs(x-rio(y))>LR+.7 and rua(x,y)>1.7 and math.hypot(x+1,y+.6)>3.3 and not any(a-.3<x<c+.3 and b-.3<y<d+.3 for a,b,c,d in HOR+[TRI])
tufos(560,livre,[(66,130,60),(96,160,66),(150,200,86)]); s=Peca()
for i in range(150):
    x,y=rs(-14,14),rs(-14,15.5)
    if livre(x,y): [s.cx(x+rs(-.3,.3),y+rs(-.2,.2),.13,.09,.09,.09,FLO[i%4]) for _ in range(3)]
s.fecha('flores')
s=Peca()
for i in range(26):
    y=-14+i*1.15; l=1 if i%2 else -1; x=rio(y)+l*(LR+.12)
    if abs(y-yb)>1.5: s.pedra(x,y,-.12,(rs(.2,.34),rs(.2,.3),.24),PED,.4)
s.fecha('margem')
fecha('ribeira',lambda x,y:abs(x)<13.9 and -13.6<y<15 and (abs(x-rio(y))>LR+.25 or abs(y-yb)<.95),[(255,150,50),(236,92,98),(250,214,96),(108,200,226)],(-1,-3.2),agua=[(rio(y)+rs(-1.2,1.2),y,-.42) for y in [rs(-14,16) for _ in range(150)]],nome='Vila de Ribeira',sub='Início dos humanos')
