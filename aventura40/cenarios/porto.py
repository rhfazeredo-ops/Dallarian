import os; os.environ['TAM']='2268x1836'; os.environ['CENTRO']='0.5'
from kit import *
import kit,modelos4 as M4
random.seed(33)
AREIA=[(214,186,128),(232,206,148),(244,222,170)]; VELA=mat('vela',(240,230,206)); VELS=mat('vels',(214,198,168)); CAS=matr('cas',[(96,60,42),(116,74,50),(136,90,60)],2); OURO=mat('ouro',(236,182,76)); BAN=mat('ban',(40,78,176)); VRM=mat('vrm',(206,70,70)); AZC=mat('azc',(74,122,192)); CR=mat('crm',(246,240,226)); VRD=mat('vrd',(86,152,92)); CORD=mat('cord',(196,160,104)); PEI=mat('pei',(150,186,206)); BRA=matr('bra',[(178,178,192),(198,198,208),(216,216,222)],1)
def ss(a,b,x): t=max(0,min(1,(x-a)/(b-a))); return t*t*(3-2*t)
costa=lambda x:1.6-17.5*ss(8.8,14.6,abs(x))+.35*math.sin(x*1.3)*ss(6,9,abs(x))   # baía em ferradura
CAIS=(0,-10.2,4.3); NAVIO=(-.6,-22.4)
RU=[[(-24,5.2),(24,5.2)],[(0,5),(0,26)],[(-10,5),(-10,26)],[(10.4,5),(10.4,26)],[(-24,14.6),(24,14.6)]]; TER=[[(-17.4,5),(-17.4,-12)],[(17.2,5),(17.4,-9)]]
via=lambda x,y:min(dist(P,x,y) for P in RU)-1.75
def cais(x,y): return abs(x)<9.6 and 1.6<=y<4.4   # calçadão de pedra
def f(x,y,r):
    n=fbm(x,y,.3)*.6+fbm(x,y,1.5,5)*.4; c=costa(x)+(fbm(x,y,.8,3)*.5 if abs(x)>9.6 else 0); 
    if y<c:
        p=c-y; w=fbm(x*.6,y*1.4,.9,8); q=p+fbm(x,y,.35,4)*2
        if p<.35 and abs(x)>9.6: return (224,240,236),-.7
        return ((104,190,204) if q<1.5 and abs(x)>9.6 else (66,150,186) if q<4.5 else (46,116,164) if w<.16 else (72,146,190)),-.75
    if cais(x,y) or (via(x,y)<0 and y>3):
        j=math.floor(y/.55); u=x/.7+(j%2)*.5; a,b=(y/.55)%1,u%1; h=(j*7919+math.floor(u)*104729)%97
        return ((112,104,102) if a<.13 or b<.11 else (172,158,140) if h<34 else (190,174,152) if h<70 else (154,142,130)),0
    if y-c<3.6+n*2 and abs(x)>9.4 and y<4: return AREIA[0 if y-c<.7 else 1 if n<.1 else 2],-.72*max(0,1-(y-c)/1.1)
    d=min(dist(P,x,y) for P in TER)+fbm(x,y,1,9)*.5
    if d<1.4 and y<5: return ((172,132,86) if n<.1 else (198,160,106)),0
    return ((62,116,60),(82,142,64),(108,166,70),(134,186,80))[max(0,min(3,int((n+.55)*3.3+(r-.5)*.25)))],.03
chao(f)
# muro de pedra do cais e escadas
s=Peca()
for k in range(24): s.cx(-9.2+k*.8,1.62,-.3,.78,.5,.86,PED2 if k%3 else PED)
s.fecha('beira')
for k in range(9): X=-8.6+k*2.15; (abs(X)>1.6) and Peca().cil(X,1.95,0,.13,.4,FER,.16,8).cil(X,1.95,.38,.2,.1,FER,.18,8).fecha('amarra',1.9,['c',X,1.95,.18])
def pier(x0,x1,y0,y1,nome='pier'):
    s=Peca(); v=(y1-y0)>(x1-x0); L=(y1-y0) if v else (x1-x0)
    for k in range(int(L/.36)):
        q=.18+k*.36; (s.cx((x0+x1)/2,y0+q,.02+rs(0,.03),x1-x0,.33,.12,MAD) if v else s.cx(x0+q,(y0+y1)/2,.02+rs(0,.03),.33,y1-y0,.12,MAD))
    for k in range(int(L/2)+1):
        q=min(L-.1,.1+k*2)
        for l in(0,1): (s.cil(x0 if l==0 else x1,y0+q,-1.2,.13,1.6,MAE,.13,7) if v else s.cil(x0+q,y0 if l==0 else y1,-1.2,.13,1.6,MAE,.13,7))
    s.fecha(nome)
PI=[(-1.5,1.5,-6.4,1.7),(-8.0,-6.2,-7.6,1.7),(6.3,8.1,-7.6,1.7),(-13.6,-9.0-1.0,-6.6+.0,-5.0),(-1.3,1.3,-20.4,-14.0)]
pier(*PI[0]); pier(*PI[1]); pier(*PI[2]); pier(*PI[4]); PI=[PI[0],PI[1],PI[2],PI[4]]
# cais redondo de pedra
X,Y,R0_=CAIS; s=Peca().cil(X,Y,-1.2,R0_,1.12,PED2,R0_,30)
for k in range(1,8):
    n=max(6,int(k*6.2)); r=k*.6-.05
    for j in range(n): a=(j+.5*(k%2))/n*math.tau; s.cx(X+math.cos(a)*r,Y+math.sin(a)*r,-.03+rs(0,.02),.56,2*math.pi*r/n*.93,.1,PED2 if random.random()<.75 else PED,rz=a)
s.fecha('redondo')
s=Peca().cil(X,Y,0,1.0,.4,PED2,.95,8).cil(X,Y,.35,.65,.5,BRA,.55,8).linha([(X,Y,.8),(X,Y,2.6)],.11,PED).linha([(X-.55,Y-.05,2.1),(X+.55,Y-.05,2.1)],.09,PED).cil(X,Y,2.55,.24,.1,PED,None,12)   # âncora, símbolo do porto
P=[(X+math.cos(a)*.95,Y-.02,1.75+math.sin(a)*.8) for a in[math.pi*(1+k/10) for k in range(11)]]; s.linha(P,.11,PED).cil(P[0][0],Y,P[0][2],.2,.36,PED,0,6).cil(P[-1][0],Y,P[-1][2],.2,.36,PED,0,6).fecha('ancora',Y-.9,['c',X,Y,1.05])
def poste2(x,y): Peca().cil(x,y,0,.2,.25,PED,.14,8).cil(x,y,.2,.06,1.6,FER).cx(x,y,1.95,.26,.26,.36,VID).cil(x,y,2.13,.24,.2,FER,0,8).fecha('poste',y,['c',x,y,.14]); BR.append((x,y,1.95,'l'))
poste2=troca(poste2,kit.poste2)
for k in range(6): a=k*math.tau/6+.52; poste2(X+math.cos(a)*3.8,Y+math.sin(a)*3.8)
# navios
def barco(x,y,e,mastros,alto=1,bandeira=BAN,nome='navio'):
    s=Peca(); n=14; L=5.2*e; B=1.35*e
    def sec(t): w=B*(1-abs(t)**3.2*(.55 if t<0 else 1))*(.98); return max(w,.05)
    zc=lambda t:(.75+.55*t*t+(.35 if t<-.55 else 0))*e*alto
    st=[-1+2*k/n for k in range(n+1)]; niv=[(-.95,.35),(-.45,.8),(0,.93),(.5,1.0)]
    for a,b in zip(st,st[1:]):
        for l in(-1,1):
            s.c=(.42+.1*l,.36,.61); pa=[(x+a*L*(1+.0*q),y+l*sec(a)*q,-.75+(zc(a)+.75)*h) for h,q in((0,.5),(.35,.82),(.72,.96),(1,1))]; pb=[(x+b*L,y+l*sec(b)*q,-.75+(zc(b)+.75)*h) for h,q in((0,.5),(.35,.82),(.72,.96),(1,1))]
            for i in range(3): s.add([pa[i],pb[i],pb[i+1],pa[i+1]],[(0,1,2,3)],(MAE,CAS,OURO if i==2 and 0 else CAS)[i] if i<2 else MAD)
            s.linha([(pa[3][0],pa[3][1],pa[3][2]),(pb[3][0],pb[3][1],pb[3][2])],.07*e,OURO,5); s.c=None
        za,zb=zc(a)-.22*e,zc(b)-.22*e; s.add([(x+a*L,y-sec(a),za),(x+b*L,y-sec(b),zb),(x+b*L,y+sec(b),zb),(x+a*L,y+sec(a),za)],[(0,1,2,3)],MAD)
    if alto and e>1:
        s.cx(x-L*.78,y,1.75*e,L*.36,B*1.5,.9*e,CAS).cx(x-L*.78,y,2.22*e,L*.4,B*1.62,.1*e,MAD); [s.cx(x-L*.78,y+l*B*.8,2.34*e,L*.41,.07*e,.18*e,OURO) for l in(-1,1)]; [s.cx(x-L*.78+l*L*.2,y,2.34*e,.07*e,B*1.6,.18*e,OURO) for l in(-1,1)]; [s.cil(x-L*.78+q*L*.066,y-B*.8,2.4*e,.03*e,.26*e,MAE,.03*e,6) for q in(-3,-2,-1,0,1,2,3)]; s.cx(x-L*.78,y-B*.8,2.68*e,L*.41,.09*e,.07*e,MAD); M4.lanterna(s,x-L*.98,y-B*.8,2.95*e,1.3)
        for k in range(4): s.cx(x-L*.93+k*L*.1,y-B*.77,1.75*e,.3*e,.06,.42*e,VID)
        for k in range(6): s.cx(x-L*.55+k*L*.2,y-sec(-.55+k*.2)*.93,.32*e,.34*e,.1,.3*e,mat('pre',(40,24,26))).cx(x-L*.55+k*L*.2,y-sec(-.55+k*.2)*.96,.5*e,.4*e,.1,.06*e,OURO)
    s.linha([(x+L*.92,y,zc(1)*.95),(x+L*1.42,y,zc(1)*1.5)],.09*e,MAE)
    for t,h in mastros:
        X=x+t*L; h*=e; s.linha([(X,y,0),(X,y,h)],.12*e,MAE,8); z0=.36*h; z1=.9*h; w=.36*h
        nx=6; nz=6   # vela cheia, virada para a câmera
        def pv(i,j): u=i/nx*2-1; v=j/nz; W=w*(1-.18*v); return (X+u*W+.1*e,y-.12-.55*e*math.sin(math.pi*(i/nx))*math.sin(math.pi*(.15+.75*v)),z0+(z1-z0)*v+.12*e*(abs(u)**2)*(1-v)*-1)
        for i in range(nx):
            for j in range(nz): s.c=(.2+t*.3,.7,.4+h*.02); s.add([pv(i,j),pv(i+1,j),pv(i+1,j+1),pv(i,j+1)],[(0,1,2,3)],M4.tom(VELA,-1) if (i+j)%5==0 else VELS if j in(1,4) else VELA); s.c=None
        for z,q in((z0,1.05),(z1,.88)): s.linha([(X-w*q,y-.1,z),(X+w*q,y-.1,z)],.07*e,MAE)
        s.linha([(X,y,h),(X,y,h+.5*e)],.04,OURO).cx(X-.42*e,y,h+.3*e,.8*e,.04,.36*e,bandeira)
        s.linha([(X,y,h),(x+(L*1.3 if t>.2 else -L*.9),y,zc(1))],.022,CORD,4)
    if len(mastros)>1: t,h=mastros[len(mastros)//2]; X=x+t*L; z=.64*h*e; s.cil(X,y-.72*e,z,.62*e,.05,BAN,.62*e,16,rx=math.pi/2).cil(X,y-.77*e,z,.4*e,.05,OURO,.4*e,8,rx=math.pi/2)
    s.fecha(nome,y-B)
barco(NAVIO[0],NAVIO[1],1.3,((-.5,5.0),(.02,6.0),(.52,4.6))); barco(-14.8,-20.6,.62,((.05,5.4),),1,VRM,'veleiro'); barco(14.6,-22.2,.55,((.05,5.2),),1,AZC,'veleiro')
def bote(x,y,a,e=1,agua_=1):
    s=Peca(); z=-.72 if agua_ else 0; ca,sa=math.cos(a),math.sin(a); n=10; P=lambda t,l,q,h:(x+(t*1.25*ca-l*q*.48*(1-abs(t)**2.6)*sa)*e,y+(t*1.25*sa+l*q*.48*(1-abs(t)**2.6)*ca)*e,z+h+(.12*t*t if h>.2 else 0))
    for k in range(n):
        t,u=-1+2*k/n,-1+2*(k+1)/n
        for l in(-1,1): s.add([P(t,l,.6,0),P(u,l,.6,0),P(u,l,1,.42),P(t,l,1,.42)],[(0,1,2,3)],CAS); s.linha([P(t,l,1,.42),P(u,l,1,.42)],.045,MAD,5)
        s.add([P(t,-1,.8,.14),P(u,-1,.8,.14),P(u,1,.8,.14),P(t,1,.8,.14)],[(0,1,2,3)],MAD)
    for t in(-.45,.25): s.linha([P(t,-1,.95,.34),P(t,1,.95,.34)],.07,MAE,5)
    s.linha([P(-.1,-1,.9,.4),P(.5,-1,2.4,.3)],.035,MAD,5); s.fecha('bote',y-.4,None if agua_ else ['c',x,y,.75])
for q in((-4.7,-1.6,.15),(-9.3+.3,-3.6,1.5),(4.6,-2.6,-.2),(4.9,-5.4,.3),(-4.6,-5.6,2.9),(9.6-.2,-5.2,1.6)): bote(*q)
bote(-15.6,-8.6,.4,1,0); bote(15.0,-6.6,2.7,1,0)
# farol
X,Y=17.4,-11.4; s=Peca()
for k in range(9): a=k*.698; s.pedra(X+math.cos(a)*1.9,Y+math.sin(a)*1.7,.1,(.8,.7,.5),PED,.4)
s.cil(X,Y,0,1.65,.7,PED2,1.6,18)
for k in range(6): s.cil(X,Y,.6+k*1.15,1.38-k*.12,1.15,VRM if k%2 else CR,1.38-(k+1)*.12,18)
s.cil(X,Y,7.5,1.05,.18,FER,None,18).cil(X,Y,7.6,.55,1.1,VID,.55,12)
for k in range(10): a=k*math.tau/10; s.linha([(X+math.cos(a)*.98,Y+math.sin(a)*.98,7.6),(X+math.cos(a)*.98,Y+math.sin(a)*.98,8.15)],.035,FER,4)
s.cil(X,Y,8.65,.85,.9,AZ[1],.05,18).cil(X,Y,9.5,.12,.3,OURO,0,8).cx(X,Y-1.42,1.25,.85,.3,1.5,MAE).cx(X,Y-1.52,1.2,.62,.3,1.3,MAD).cx(X,Y-1.1,4.0,.34,.3,.6,VID).cx(X,Y-.95,6.0,.3,.3,.5,VID); PORTAS.append((X,Y-2.0,'farol')); s.fecha('farol',Y-1.4,['c',X,Y,1.7]); BR.append((X,Y,8.1,'b2'))
# casas em duas fileiras + armazém e capitania
for x,y,w,d,h,p,t,nm in((-14.6,9.6,4.4,3.0,2.1,0,AZ,'casa'),(-5.0,9.4,5.2,3.2,3.2,1.1,AZ,'taverna'),(5.2,9.4,5.6,3.2,3.2,-1.3,VERM,'capitania'),(14.8,9.6,4.4,3.0,2.1,.9,AZ,'casa'),(-15.0,19.0,4.4,3.0,2.1,.8,AZ,'casa'),(-5.0,19.0,4.6,3.0,2.1,0,AZ,'casa'),(5.2,19.0,4.4,3.0,2.1,.8,AZ,'casa'),(15.0,19.0,4.4,3.0,2.1,0,VERM,'casa'),(-17.6-.4,1.2-.0,3.0,2.8,2.1,0,AZ,'pescador')): 
    (nm!='pescador') and casa(x,y,w,d,h,p,t,rot=nm)
X,Y=-13.6,1.4; s=Peca()   # galpão de peixe, aberto
for a in(-1.7,0,1.7):
    for b in(-.9,.9): s.cx(X+a,Y+b,1.0 if b<0 else 1.25,.14,.14,2.0 if b<0 else 2.5,MAE)
for k in range(10): Peca().cx(X-2.05+k*.455,Y,2.3,.45,2.5,.09,random.choice(AZ),rx=.24)
with M4.quieto(8):
    n_=M4.V3((0,-math.sin(.24),math.cos(.24))); d_=M4.V3((0,-math.cos(.24),-math.sin(.24)))
    for i in range(9):
        for q in range(15+i%2): M4.telha(s,M4.V3((X-2.2+(q+.5-(i%2)*.5)*4.4/15,Y,2.32))+d_*(-1.28+i*.28)+n_*.03,M4.V3((1,0,0)),n_,4.4/15,.35,.05,M4.tom(random.choice(AZ),random.choice((0,0,-1,1))))
    s.cx(X,Y,2.26,4.4,2.5,.06,MAE,rx=.24)
s.cx(X,Y-.2,.62,3.4,.9,.12,MAD).linha([(X-1.7,Y-.95,1.75),(X+1.7,Y-.95,1.75)],.035,CORD)
for k in range(9): x=X-1.5+k*.375; s.pedra(x,Y-1.0,1.5,(.07,.05,.18),PEI,.05).cx(x,Y-1.0,1.28,.14,.04,.1,PEI); s.pedra(x,Y-.3,.75,(.2,.08,.07),PEI,.05)
s.fecha('peixaria',Y-.95,['r',X-1.8,Y-.95,X+1.8,Y+.95])
s=Peca(); X,Y=-15.2,-3.6   # varal de redes
for a in(-1.4,1.4): s.linha([(X+a,Y,0),(X+a,Y,1.6)],.07,MAE)
s.linha([(X-1.5,Y,1.5),(X+1.5,Y,1.5)],.045,MAE)
for k in range(12): x=X-1.3+k*.236; s.linha([(x,Y-.02,1.5),(x+.12,Y-.1,.35+.2*math.sin(k))],.02,CORD,4)
for k in range(4): s.linha([(X-1.3,Y-.05,1.25-k*.25),(X+1.35,Y-.05,1.2-k*.25)],.02,CORD,4)
s.fecha('redes',Y,['r',X-1.5,Y-.12,X+1.5,Y+.12])
# guindaste de madeira
X,Y=8.6,3.0; s=Peca().cil(X,Y,0,.7,.35,PED2,.7,10).linha([(X,Y,.3),(X,Y,3.6)],.16,MAE,8).linha([(X+.8,Y+.1,2.6),(X-2.6,Y-.9,4.3)],.12,MAE,8).linha([(X,Y,3.5),(X-2.5,Y-.88,4.3)],.03,CORD,4).linha([(X,Y,1.4),(X-1.1,Y-.33,3.5)],.08,MAE).linha([(X-2.6,Y-.9,4.3),(X-2.6,Y-.9,1.9)],.03,CORD,4); caixote(s,X-2.6,Y-.9,.8,1.1); s.cil(X+.5,Y-.3,.9,.36,.5,MAD,.36,12,rx=math.pi/2).fecha('guindaste',Y-.5,['c',X,Y,.72])
def banca(x,y,c1,c2,P):
    s=Peca()
    for a in(-.9,.9):
        for b in(-.45,.45): s.cx(x+a,y+b,.85 if b>0 else .75,.1,.1,1.7 if b>0 else 1.5,MAE)
    for k in range(6): s.cx(x-1.05+k*.42,y-.05,1.62,.42,1.35,.07,(c1,c2)[k%2],rx=.18)
    s.cx(x,y-.1,.55,1.9,.7,.12,MAD).cx(x,y-.42,.28,1.9,.06,.5,MAE)
    for k in range(12): s.pedra(x-.75+(k%6)*.3,y-.28+(k//6)*.28,.68,(.13,.1,.09),random.choice(P),.1)
    s.fecha('banca',y-.45,['r',x-1.05,y-.5,x+1.05,y+.45])
banca=troca(banca,lambda x,y,c1,c2,P:kit.banca.des(x,y,c1,c2)); banca(-7.6,3.5,VRM,CR,[PEI,CR]); banca(-4.4,3.5,AZC,CR,[FLO[0],FLO[1],VRD]); banca(4.4,3.5,VRD,CR,[FLO[1],OURO,VRD])
for L,y,c in((((-2.6,2.5,.6),(-2.1,2.9,.5)),2.3,['r',-3,2.2,-1.8,3.2]),(((6.2,2.6,.7),(6.0,3.3,.6)),2.3,['r',5.7,2.2,6.6,3.6])): 
    s=Peca(); [caixote(s,a,b,e) for a,b,e in L]; caixote(s,L[0][0]+.05,L[0][1]+.05,.45,L[0][2],.3); s.fecha('caixas',y,c)
s=Peca(); [barril(s,*q) for q in((-1.8-.3,-8.6),(2.0,-12.4),(2.5,-12.0),(-7.6,-6.9),(7.7,-7.0),(7.3,-6.8))]; s.fecha('barris',-12.5) if 0 else None
for x,y in((-2.3,-7.7),(2.3,-12.6),(2.8,-12.2),(-7.6,-7.0),(7.7,-7.1)): s=Peca(); barril(s,x,y); s.fecha('barril',y-.2,['c',x,y,.26])
s=Peca()
for k in range(5): s.cil(-6.6,-5.8,.08+k*.07,.32-k*.03,.07,CORD,None,14)
for k in range(4): s.cil(2.9,-8.0,.03+k*.07,.36-k*.03,.07,CORD,None,14)
s.fecha('cordas')
for x in(-8.6,-3.0,3.0,): poste2(x,4.1)
for x,y in((-12.4,7.2),(-1.9,7.2),(1.9,7.2),(12.6,7.2),(-7.7,-3.4),(6.6,-3.2),(-1.9,12.7),(8.2,12.7),(-12.2,16.8)): poste2(x,y)
for x,y,e,k in((-19.2,10.6,1.0,0),(-19.6,19.6,1.1,1),(19.4,12.0,1.0,1),(19.6,2.0,1.0,0),(-19.8,-6.2,.9,1),(-11.6-.2,20.6,.8,0),(12.0,20.4,.8,1),(-1.9,22.4,.8,1),(1.9,21.8,.0,0),(19.2,-2.6,.9,1),(-19.4,2.4,.0+.95,0)): e and arvore(x,y,e,k)
def palma(x,y,e):
    s=Peca(); P=[(x+.14*e*k*k*.35,y,.55*e*k) for k in range(6)]; [s.linha([a,b],.15*e-.012*i,CORD if i%2 else TRO,8) for i,(a,b) in enumerate(zip(P,P[1:]))]; T=Vector(P[-1])
    for k in range(9):
        a=k*math.tau/9; d=Vector((math.cos(a),math.sin(a)*.9,0)); q=Vector((-d.y,d.x,0))*.22*e; pts=[T,T+d*.7*e+Vector((0,0,.32*e)),T+d*1.3*e+Vector((0,0,.12*e)),T+d*1.75*e-Vector((0,0,.45*e))]
        for i,(u,v) in enumerate(zip(pts,pts[1:])): w0,w1=(.3,1)[min(i,1)],(1,.8,.05)[i]; s.add([u-q*w0,v-q*w1,v+q*w1,u+q*w0],[(0,1,2,3)],FOL[k%2])
    for k in range(3): s.pedra(T.x+.12*math.cos(k*2),T.y-.12,T.z-.12*e,(.12*e,.12*e,.12*e),MAE,.05)
    s.fecha('palmeira',y,['c',x,y,.22*e])
palma=troca(palma,kit.palma)
for q in((-12.4,-3.4+1.2,1.25),(12.6,1.6,1.3),(-18.8,-10.6,1.3),(14.8,-9.4,1.1),(19.0,-7.0,1.25),(-16.6,-12.6,1.1)): palma(*q)
for x,y,e in((-11.2,-.6,.5),(11.2,-.9,.55),(-13.8,-13.8,.5),(13.7,-13.6,.6),(-19.0,-14.2,.55),(11.0,.8,.3)): rocha(x,y,e)
s=Peca()
for x,y in((-14.2,-7.6),(-13.8,-8.0),(14.6,-4.2),(16.2,-3.6),(-12.6,-1.0),(-16.2,-10.6)): 
    for k in range(5): a=k*1.257; s.linha([(x,y,.05),(x+math.cos(a)*.17,y+math.sin(a)*.14,.04)],.045,VERM[1],5)
s.fecha('estrelas')
for x,y,c in((-7.3,7.3,0),(-2.7,7.4,1),(3.2,7.4,2),(7.4,7.4,1),(-17.2,7.8,2),(17.4,7.8,0)): moita(x,y,.65,None,FLO[c])
tufos(420,lambda x,y:y>costa(x)+4.2 and via(x,y)>.4 and not cais(x,y) and min(dist(P,x,y) for P in TER)>1.9,[(66,130,60),(96,160,66),(150,200,86)])
def anda(x,y):
    if abs(x)>20.6 or y>23 or y<-20.2: return False
    if y>-15.4 and y>max(costa(x)+.25,1.8 if abs(x)<9.6 else -99): return True
    return math.hypot(x-CAIS[0],y-CAIS[1])<CAIS[2]-.2 or any(a+.12<x<b-.12 and c+.1<y<d+.4 for a,b,c,d in PI)
AG=[]
while len(AG)<420:
    x,y=rs(-21,21),rs(-22,1)
    if y<costa(x)-.6 and math.hypot(x,y+10.2)>4.6 and not any(a-.2<x<b+.2 and c<y<d for a,b,c,d in PI): AG.append((x,y,-.75))
fecha('porto',anda,[(255,214,110),(224,240,236),(236,182,76),(206,70,70)],(0,3.4),n=60,agua=AG,portal={},entradas=dict(desfiladeiro=[PX_(-19.4),PY_(5.2),2],pradaria=[PX_(0),PY_(21.4),0],costa=[PX_(19.4),PY_(5.2),6]),saidas=[saida(-21.4,3.4,-20.3,7,'desfiladeiro'),saida(-2,22.3,2,24,'pradaria'),saida(20.3,3.4,21.4,7,'costa')],seguro=1,nome='Porto de Brumamar',sub='Porto: cidade segura')
