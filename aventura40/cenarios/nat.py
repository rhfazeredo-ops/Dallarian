from cen import *
TRO=matr('tro',[(66,44,38),(92,62,46),(116,80,56)],5); FOL=[matr('f1',[(24,78,58),(36,102,62),(66,134,66)],3.2),matr('f2',[(40,98,50),(62,126,56),(104,160,66)],3.2),matr('f3',[(140,74,34),(184,104,40),(224,146,58)],3.2)]
PED=matr('ped',[(82,86,104),(108,112,130),(138,142,156)],1.6); PED2=matr('ped2',[(118,112,110),(148,142,134),(178,170,154)],2); MAD=matr('mad',[(104,70,46),(130,90,56),(152,108,68)],4); MAE=mat('mae',(82,54,40)); PAR=matr('par',[(214,196,158),(228,212,174),(238,224,190)],1.4); VID=mat('vid',(255,214,110)); FER=mat('fer',(74,72,86)); FOGO=mat('fogo',(255,150,50)); PALHA=matr('pal',[(196,158,66),(218,182,82),(236,206,110)],4)
AZ=[mat('az%d'%i,c) for i,c in enumerate(((52,92,158),(62,106,176),(74,122,192),(44,80,142)))]
VERM=[mat('ve%d'%i,c) for i,c in enumerate(((178,72,58),(196,86,66),(160,62,54),(208,102,74)))]
def arvore(x,y,e,f,m=None):
    e*=1.32   # árvore adulta: uns 7 a 8 m
    s=Peca(); s.linha([(x,y,0),(x+rs(-.08,.08),y,.9*e),(x+rs(-.2,.2),y,1.9*e)],.17*e,TRO)
    for k in range(5): a=k*1.256+rs(0,.4); s.linha([(x,y,.2),(x+math.cos(a)*.42*e,y+math.sin(a)*.42*e,0)],.08*e,TRO)
    for k in range(10): a=k*2.4; r=[0,.8,.75,.75,.66,.62,.42,.45,0,.2][k]*e; z=[2.2,1.9,2.0,1.9,2.4,2.45,2.9,2.95,3.25,2.7][k]*e; q=rs(.6,.8)*e*(1 if k<6 else .8); s.pedra(x+math.cos(a)*r,y+math.sin(a)*r,z,(q,q,q*.78),m or FOL[f],.5,3)
    s.fecha('arv',y,['c',x,y,.36*e])
def moita(x,y,e,m=None,flor=None):
    s=Peca()
    for k in range(4): s.pedra(x+rs(-.35,.35)*e,y+rs(-.2,.2)*e,.26*e,(.34*e,.32*e,.3*e),m or FOL[1],.5)
    if flor:
        for k in range(7): s.cx(x+rs(-.5,.5)*e,y-.3*e+rs(-.1,.1),.3*e+rs(0,.25)*e,.1,.1,.1,flor)
    s.fecha('moita',y,['c',x,y,.38*e])
def rocha(x,y,e,m=None): Peca().pedra(x,y,e*.4,(e,e*.85,e*.75),m or PED,.4,3).pedra(x+e,y-.2,e*.2,(e*.45,e*.4,e*.36),m or PED,.3).fecha('rocha',y,['c',x,y,e*.95])
def cerca(P,m=None,h=.7):
    s=Peca(); m=m or MAD
    for (a,b),(c,d) in zip(P,P[1:]):
        L=math.hypot(c-a,d-b); n=max(1,round(L/1.1)); rz=math.atan2(d-b,c-a)
        for k in range(n+1): s.cx(a+(c-a)*k/n,b+(d-b)*k/n,h/2,.13,.13,h,m)
        for z in(.3,.55): s.cx((a+c)/2,(b+d)/2,z*h/.7,L,.06,.1,m,rz=rz)
        r=.12; COL.append(['r',min(a,c)-r,min(b,d)-r,max(a,c)+r,max(b,d)+r])
    s.fecha('cerca',min(p[1] for p in P))
def barril(s,x,y,e=1): s.cil(x,y,0,.24*e,.6*e,MAD,.24*e); [s.cil(x,y,z*e,.265*e,.06*e,FER) for z in(.1,.44)]
def caixote(s,x,y,e=.6,z=0,rz=0): s.cx(x,y,z+e/2,e,e,e,MAD,rz=rz); [s.cx(x,y,z+e*q,e*1.06,e*1.06,e*.14,MAE,rz=rz) for q in(.08,.92)]
def poste(x,y): s=Peca().cx(x,y,.9,.13,.13,1.8,MAE).cx(x+.2,y,1.75,.5,.09,.09,MAE).cx(x+.4,y,1.45,.2,.2,.28,VID).cx(x+.4,y,1.63,.28,.28,.07,FER); s.fecha('poste',y,['c',x,y,.12]); BR.append((x+.4,y,1.45,'l'))
def casa(x,y,w,d,h=2.0,porta=0,tel=None,cham=1,rot='casa'):   # frente para a câmera
    tel=tel or AZ; s=Peca(); s.cx(x,y,.18,w+.2,d+.2,.36,PED2).cx(x,y,.3+h/2,w,d,h,PAR); a=.72; hr=(d/2+.4)*math.tan(a); z0=h+.3; yf=y-d/2
    for k in range(int(w/1.1)+1): X=x-w/2+.08+k*(w-.16)/int(w/1.1); s.cx(X,yf-.03,.3+h/2,.15,.1,h,MAE)
    for z in(.42,h*.55+.2,h+.2): s.cx(x,yf-.03,z,w+.06,.1,.13,MAE)
    s.tri(x-w/2+.06,y,z0,d,.12,(d/2)*math.tan(a),PAR,math.pi/2).tri(x+w/2-.06,y,z0,d,.12,(d/2)*math.tan(a),PAR,math.pi/2)
    cs=(d/2+.42)/math.cos(a); nf=5; nt=max(6,int((w+.7)/.42))
    for lado in(-1,1):
        for i in range(nf):
            q=(i+.5)/nf; Y=y+lado*(d/2+.42)*(1-q); Z=z0-.42*math.tan(a)+q*(d/2+.42)*math.tan(a)+.10
            for j in range(nt): W=(w+.7)/nt; s.cx(x-(w+.7)/2+(j+.5)*W,Y,Z+rs(0,.03),W*1.0,cs/nf*1.12,.09,random.choice(tel),rx=-lado*a-lado*.07)
    s.cx(x,y,z0+(d/2)*math.tan(a)+.16,w+.8,.24,.16,MAE)
    X=x+porta; s.cx(X,yf-.07,.95,.92,.12,1.4,MAE).cx(X,yf-.11,.9,.7,.12,1.24,MAD).cx(X,yf-.45,.1,1.1,.6,.2,PED2)
    for X2 in [x+q for q in((-w*.3,w*.3) if abs(porta)<.3 else (-porta,)) ]: s.cx(X2,yf-.07,1.35,.8,.12,.72,MAE).cx(X2,yf-.11,1.35,.6,.12,.52,VID).cx(X2,yf-.15,1.35,.07,.12,.52,MAE).cx(X2,yf-.16,.9,.86,.24,.16,MAD); [s.cx(X2+rs(-.36,.36),yf-.2,1.03,.1,.1,.12,random.choice(FLO)) for _ in range(6)]; BR.append((X2,yf,1.35,'l'))
    if cham: s.cx(x+w*.28,y+.3,z0+d*.5,.5,.5,1.5,PED2).cx(x+w*.28,y+.3,z0+d*.5+.75,.62,.62,.14,PED); BR.append((x+w*.28,y+.3,z0+d*.5+.9,'f'))
    PORTAS.append((X,yf-.75,rot)); s.fecha(rot,yf,['r',x-w/2-.1,yf-.1,x+w/2+.1,y+d/2+.1]); COL.append(['r',X-.5,yf-.72,X+.5,yf])
FLO=[mat('fl%d'%i,c) for i,c in enumerate(((236,92,98),(250,214,96),(238,238,246),(186,132,232)))]
def fogueira(x,y):
    s=Peca()
    for k in range(9): a=k*.698; s.pedra(x+math.cos(a)*.5,y+math.sin(a)*.5,.1,(.17,.17,.14),PED,.3)
    for k in range(4): a=k*1.57+.4; s.linha([(x+math.cos(a)*.4,y+math.sin(a)*.4,.05),(x,y,.4)],.07,TRO)
    s.cil(x,y,.05,.24,.62,FOGO,0,7); s.fecha('fogueira',y-.3,['c',x,y,.55]); BR.append((x,y,.3,'b'))
VELA=mat('vela',(240,230,206))
def moinho(MX,MY):
    s=Peca().cil(MX,MY,0,1.6,.5,PED2,1.55,14).cil(MX,MY,.4,1.42,3.4,PAR,1.0,14)
    for z in(1.4,2.6,3.7): s.cil(MX,MY,z,1.36-z*.11+.03,.14,MAE,None,14)
    for k in range(4): r=1.4-k*.34; s.cil(MX,MY,3.8+k*.38,r,.42,AZ[k%4],r-.3,14)
    s.cx(MX,MY-1.44,.95,.8,.2,1.3,MAE).cx(MX,MY-1.5,.9,.58,.2,1.14,MAD).cx(MX,MY-1.15,2.5,.5,.3,.55,VID); H=Vector((MX,MY-1.5,3.7)); pass
    s.cil(MX,MY-1.05,3.7,.16,.7,MAE,rx=math.pi/2)
    for k in range(4):
        a=k*math.pi/2+.5; d=Vector((math.cos(a),0,math.sin(a))); p=Vector((-d.z,0,d.x)); s.linha([H,H+d*2.7],.06,MAE)
        s.add([H+d*.7,H+d*2.6,H+d*2.6+p*.62,H+d*.7+p*.62],[(0,1,2,3)],VELA)
        for q in(.7,1.17,1.65,2.12,2.6): s.linha([H+d*q-Vector((0,.03,0)),H+d*q+p*.62-Vector((0,.03,0))],.035,MAE)
    s.fecha('moinho',MY-1.5,['c',MX,MY,1.6])
def trigal(x0,y0,x1,y1,h=.62):
    y=y0   # uma peça por fileira: dá para andar no meio do trigo
    while y<y1:
        x=x0; s=Peca()
        while x<x1: q=rs(-.06,.06); s.linha([(x,y,0),(x+q,y,h-.07)],.03,PALHA,4).cx(x+q,y,h,.11,.09,.24,PALHA); x+=.21
        s.fecha('trigo',y); y+=.36
