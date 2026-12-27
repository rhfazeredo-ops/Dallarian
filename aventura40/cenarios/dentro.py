import os,sys; QUAL=sys.argv[1]; TM_=dict(casa=(7.0,5.0,2.1),capela=(5.4,6.0,2.8),taverna=(8.6,5.8,2.1),loja=(7.2,4.8,2.1),botica=(6.6,4.8,2.1),ferraria=(7.6,5.2,2.2),catedral=(10.0,9.6,3.2)); os.environ['TAM']='%dx%d'%((int(TM_[QUAL][0]*54)+190)//2*2,(int((TM_[QUAL][1]*.643+TM_[QUAL][2]*.77)*54)+190)//2*2); os.environ['CENTRO']='1.3' if QUAL=='catedral' else '.95'
from kit import *
import kit,modelos2 as M2,modelos4 as M4
from modelos4 import tom,quieto,cor_unica,flor5,copa,touceira,palhas,_barril
random.seed(3); sol.data.energy=2.6; sol.rotation_euler=(math.radians(34),math.radians(-20),0)
ESCURO=mat('escuro',(24,18,30)); OURO=mat('ouro',(236,182,76)); VERM_=matr('verm',[(140,40,48),(166,52,56),(186,70,66)],3); VERM2=mat('verm2',(214,150,72)); LEN=mat('len',(238,232,220)); COB=mat('cob',(74,112,176)); VIT=mat('vit',(120,200,240)); GAR=[mat('g%d'%i,c) for i,c in enumerate(((92,160,96),(196,84,70),(96,130,200),(226,180,90)))]
W,D,Hh=TM_[QUAL]; PO=dict(casa=0,capela=0,taverna=2.4,loja=0,botica=0,ferraria=0,catedral=0)[QUAL]; IGR=QUAL in('capela','catedral')
from contextlib import contextmanager
from mathutils import Vector as V_
DL=[0,0]; _ad=Peca.add; _fe=Peca.fecha
def _add(s,vs,fs,m,mt=None,uv=None):
    if DL!=[0,0]: vs=[tuple(mt@V_(p)) if mt else tuple(p) for p in vs]; vs=[(a+DL[0],b+DL[1],c) for a,b,c in vs]; mt=None
    return _ad(s,vs,fs,m,mt,uv)
Peca.add=_add; Peca.fecha=lambda s,nome,y=None,col=None:_fe(s,nome,None if y is None else y+DL[1],col)
@contextmanager
def desl(dx,dy):   # tudo que se desenha aqui dentro anda dx,dy (móveis no mesmo arranjo, em outro canto da sala)
    a,b=len(COL),len(BR); DL[:]=[dx,dy]; yield; DL[:]=[0,0]
    for i in range(a,len(COL)): q=COL[i]; COL[i]=type(q)([q[0],q[1]+dx,q[2]+dy,*( [q[3]] if q[0]=='c' else [q[3]+dx,q[4]+dy] )])
    for i in range(b,len(BR)): q=BR[i]; BR[i]=(q[0]+dx,q[1]+dy,*q[2:])
RJ=mat('rejunte',(74,76,94)); s=Peca(); s.c=(.4,.6,.5); Peca.QUINA=0   # piso
if QUAL=='ferraria':
    s.cx(0,0,-.075,W,D,.03,RJ)
    for i in range(16):
        for j in range(int(D/.457)+1): s.cx(-W/2+.24+i*.475,-D/2+.23+j*.457,-.05,.46,.44,.1,PED if (i*7+j*3)%5 else PED2)
elif IGR:
    s.cx(0,0,-.075,W,D,.03,RJ)
    for i in range(math.ceil(W/.425-1e-6)):
        for j in range(math.ceil(D/.45-1e-6)): s.cx(-W/2+.21+i*.425,-D/2+.225+j*.45,-.05,.41,.435,.1,PED2 if (i+j)%2 else PED)
    s.cx(0,-.15,.01,.8,D-.4,.03,VERM_); [s.cx(l*.36,-.15,.02,.05,D-.4,.03,OURO) for l in(-1,1)]
else:
    s.cx(0,0,-.075,W,D,.03,MAE)   # vão escuro entre as tábuas
    for j in range(int(D/.25)): 
        x=-W/2
        while x<W/2-.01: L=min(rs(.9,1.6),W/2-x); s.cx(x+L/2,-D/2+.125+j*.25,-.05,L-.03,.222,.1,MAD); x+=L
s.c=None; Peca.QUINA=1; s.cx(PO,-D/2-.2,-.05,.9,.45,.1,PED2); s.fecha('piso')
with quieto(5):   # sujeirinha e brilho no piso
    s=Peca(); [s.pedra(rs(-W/2+.2,W/2-.2),rs(-D/2+.2,D/2-.3),.0,(.03,.025,.012),PALHA if QUAL in('casa','taverna') else PED,.2,1) for _ in range(16)]; s.fecha('ciscos')
s=Peca().cx(0,D/2+.08,Hh/2,W+.3,.16,Hh,PAR).cx(0,D/2-.01,.12,W,.05,.24,MAE).cx(0,D/2-.01,Hh-.08,W+.3,.08,.16,MAE).cx(0,D/2+.08,Hh+.04,W+.34,.2,.1,MAE)
for k in range(4): s.cx(-W/2+.06+k*(W-.12)/3,D/2-.02,Hh/2,.11,.06,Hh,MAE)
s.fecha('parede')
with quieto(9):   # rodapé de madeira ou pedra e vigas com mão-francesa
    s=Peca()
    if IGR:
        [s.cx(-W/2+.2+k*.4,D/2-.03,.3,.38,.06,.56,PED2 if k%3 else PED) for k in range(int(W/.4))]; s.cx(0,D/2-.05,.62,W,.1,.08,OURO)
        for k in range(4): X=-W/2+.12+k*(W-.24)/3; s.cx(X,D/2-.06,Hh/2,.2,.12,Hh,PED2).cx(X,D/2-.09,Hh-.25,.34,.18,.16,PED).cx(X,D/2-.09,.16,.32,.18,.3,PED)
    else:
        [s.cx(-W/2+.13+k*.25,D/2-.025,.36,.235,.04,.54,MAD if k%2 else tom(MAD,-1) if 0 else MAD) for k in range(int(W/.25))]; s.cx(0,D/2-.05,.66,W,.08,.07,MAE).cx(0,D/2-.06,.07,W,.09,.14,MAE)
        for k in range(4): X=-W/2+.06+k*(W-.12)/3; s.linha([(X,D/2-.05,Hh-.55),(X,D/2-.32,Hh-.12)],.05,MAE,4)
    s.fecha('parede2')
for l in(-1,1): Peca().cx(l*(W/2+.08),0,Hh/2-.02,.16,D+.2,Hh,PAR).cx(l*(W/2+.08),0,Hh+.04,.2,D+.3,.1,MAE).fecha('lado',-D/2-.1)
for a,b in((-W/2-.16,PO-.48),(PO+.48,W/2+.16)): Peca().cx((a+b)/2,-D/2-.08,.13,b-a,.16,.26,PED2).cx((a+b)/2,-D/2-.08,.29,b-a,.2,.07,MAE).fecha('frente',-D/2-.1); COL.append(['r',a,-D/2-.2,b,-D/2+.02])
def janela(x,z=1.35,m=VID): Peca().cx(x,D/2-.04,z,.74,.06,.7,MAE).cx(x,D/2-.07,z,.58,.06,.54,m).cx(x,D/2-.1,z,.05,.04,.54,MAE).cx(x,D/2-.1,z,.58,.04,.05,MAE).fecha('janela'); BR.append((x,D/2,z,'l'))
janela_=janela
def janela(x,z=1.35,m=VID):
    Peca.CAP=[]; janela_(x,z,m); Peca.CAP=None
    with quieto(int(abs(x*31))+1):
        s=Peca(); y=D/2; s.cx(x,y-.04,z,.8,.08,.78,MAE).cx(x,y-.09,z,.6,.05,.58,m)
        if IGR:
            VS=[mat('vt%d'%i,c) for i,c in enumerate(((236,92,98),(250,214,96),(120,200,240),(150,110,220),(110,206,140)))]
            for i in range(4):
                for k in range(5): s.cx(x-.225+i*.15,y-.12,z-.23+k*.116,.13,.03,.1,VS[(i*2+k*3+int(abs(x)*9))%5] if abs(i-1.5)+abs(k-2)>1.6 else VS[1])
            s.cil(x,y-.02,z+.36,.36,.08,MAE,.36,16,rx=math.pi/2).cil(x,y-.06,z+.34,.28,.06,VS[2],.28,14,rx=math.pi/2)
        else:
            s.cx(x-.14,y-.125,z+.12,.2,.01,.2,M2.VDE).cx(x,y-.13,z,.04,.04,.58,MAE).cx(x,y-.13,z,.6,.04,.04,MAE); s.cx(x,y-.16,z+.45,1.02,.05,.05,OURO); C=(VERM_,COB)[QUAL in('loja','botica')]
            for l in(-1,1):
                with cor_unica(s): [s.add([(x+l*(.46-k*.06),y-.15-.02*(k%2),z+.44),(x+l*(.40-k*.06),y-.15-.02*((k+1)%2),z+.44),(x+l*(.44-k*.035),y-.16-.02*((k+1)%2),z-.4),(x+l*(.5-k*.035),y-.16-.02*(k%2),z-.4)],[(0,1,2,3) if l>0 else (3,2,1,0)],C if k%2 else tom(C,-1)) for k in range(4)]
                s.cx(x+l*.43,y-.19,z-.12,.14,.04,.05,VERM2)
        s.cx(x,y-.13,z-.42,.9,.2,.07,MAE)
        if not IGR: s.cil(x+.18,y-.16,z-.38,.055,.12,M2.TIJ,.075,8); copa(s,x+.18,y-.16,z-.2,.12,.1,.1,FOL[1],.08); [flor5(s,x+.18+q,y-.26,z-.18+abs(q),.04,FLO[0]) for q in(-.07,0,.07)]
        s.fecha('janela')
def quadro(x,z,w=.5,h=.4,k=0):   # quadrinho com paisagem
    s=Peca(); y=D/2-.05; s.cx(x,y,z,w+.12,.05,h+.12,OURO).cx(x,y-.03,z,w,.03,h,mat('qce%d'%k,((150,206,236),(246,196,140),(120,130,200))[k%3])).cx(x,y-.05,z-h*.28,w,.02,h*.44,mat('qch%d'%k,((96,160,80),(180,110,70),(60,80,120))[k%3])).pedra(x-w*.2,y-.05,z-h*.02,(w*.2,.02,h*.24),mat('qmo%d'%k,((90,120,150),(140,80,80),(90,100,160))[k%3]),.0,1).pedra(x+w*.24,y-.06,z+h*.24,(.045,.02,.045),VID,0,1).fecha('quadro')
def vaso_(s,x,y,z,e=1,k=0): s.cil(x,y,z,.07*e,.1*e,(COB,M2.TIJ,LEN)[k%3],.1*e,10).cil(x,y,z+.1*e,.1*e,.08*e,(COB,M2.TIJ,LEN)[k%3],.06*e,10); copa(s,x,y,z+.3*e,.13*e,.12*e,.12*e,FOL[1],.09); [flor5(s,x+rs(-.1,.1)*e,y-.11*e,z+rs(.24,.4)*e,.05*e,FLO[(k+q)%4]) for q in range(4)]
def panela(s,x,y,z): s.linha([(x,y,z),(x,y,z-.14)],.012,FER,4).cil(x,y,z-.3,.09,.13,FER,.11,10).cil(x,y,z-.18,.115,.025,tom(FER,1),.115,10)
def mesa(x,y,w=.8,d=.5,h=.46,nome='mesa',cima=None):
    s=Peca(); [s.cx(x,y-d/2+(k+.5)*d/3,h,w,d/3*.97,.07,MAD) for k in range(3)]; s.cx(x,y,h-.06,w-.08,d-.08,.06,MAE); [s.cx(x+a*(w/2-.07),y+b*(d/2-.07),h/2,.07,.07,h,MAE) for a in(-1,1) for b in(-1,1)]; cima and cima(s,x,y,h+.03); s.fecha(nome,y-d/2,['r',x-w/2,y-d/2,x+w/2,y+d/2])
def cadeira(x,y,enc=1): s=Peca().cx(x,y,.26,.3,.3,.05,MAD).cx(x,y,.3,.24,.24,.04,VERM_); [s.cx(x+a*.12,y+b*.12,.13,.05,.05,.26,MAE) for a in(-1,1) for b in(-1,1)]; enc and [s.cx(x+a*.12,y+.13,.46,.05,.05,.44,MAE) for a in(-1,1)]; enc and [s.cx(x,y+.13,z,.24,.04,.07,MAD) for z in(.42,.54,.65)]; s.fecha('cadeira',y-.14,['c',x,y,.15])
def lareira(x):
    y=D/2-.24; TJ=M2.TIJ; s=Peca().cx(x,y,.55,1.05,.46,1.1,TJ); [s.cx(x+l*.45,y-.05,.5,.2,.5,1.0,PED2) for l in(-1,1)]; s.cx(x,y-.33,.03,1.2,.36,.07,PED2); s.cx(x,y+.05,1.6,.7,.36,1.1,PED).cx(x,y-.04,1.12,1.2,.52,.1,MAE).cx(x,y-.2,.36,.6,.12,.6,ESCURO).cil(x,y-.24,.08,.16,.4,FOGO,0,7).linha([(x-.2,y-.28,.08),(x+.2,y-.28,.08)],.05,TRO).linha([(x-.16,y-.2,.12),(x+.14,y-.32,.14)],.045,TRO); s.cil(x-.42,y-.1,1.18,.04,.14,LEN,.04,8).cil(x+.42,y-.1,1.18,.035,.2,LEN,.035,8).cx(x+.1,y-.1,1.26,.2,.05,.18,OURO).cx(x+.1,y-.13,1.26,.14,.02,.12,LEN).cil(x-.16,y-.1,1.18,.05,.11,COB,.07,8); [s.linha([(x+.62+k*.05,y-.18,.02),(x+.6+k*.05,y-.05,.62)],.015,FER,4) for k in range(2)]; [s.cil(x-.74+(k%3)*.13,y-.05,.06+(k//3)*.11,.06,.34,TRO,.06,8,rx=math.pi/2) for k in range(5)]; s.fecha('lareira',y-.26,['r',x-.55,y-.26,x+.55,D/2]); BR.append((x,y-.26,.25,'b'))
def estante(x,w=.9,cor=GAR,vidro=0):
    y=D/2-.12; s=Peca().cx(x,y+.06,.75,w,.06,1.5,MAE); [s.cx(x,y,z,w,.24,.05,MAD) for z in(.05,.5,.95,1.42)]; [s.cx(x+l*w/2,y,.75,.05,.24,1.5,MAE) for l in(-1,1)]
    for z in(.07,.52,.97):
        q=x-w/2+.08
        while q<x+w/2-.06: h=rs(.18,.32); (s.cil(q,y-.02,z,.04,h,random.choice(cor),.025,7) if vidro else s.cx(q,y-.02,z+h/2,.06,.16,h,random.choice(cor))); q+=rs(.08,.13)
    s.fecha('estante',y-.14,['r',x-w/2,y-.14,x+w/2,D/2])
def tapete(x,y,r=.95):   # tapete redondo com franja, pétalas e barra
    s=Peca(); n=40
    with cor_unica(s): [s.cx(x+math.cos(a)*(r+.02),y+math.sin(a)*(r+.02),.005,.07,.045,.012,LEN,rz=a) for a in[k*math.tau/n for k in range(n)]]
    for k,(q,m) in enumerate(((1,VERM_),(.9,VERM2),(.84,tom(VERM_,-1)),(.6,VERM2),(.55,COB),(.26,VERM2),(.2,VERM_))): s.cil(x,y,k*.004,r*q,.018,m,None,28)
    for k in range(12): a=k*math.tau/12; s.pedra(x+math.cos(a)*r*.72,y+math.sin(a)*r*.72,.03,(.075,.075,.012),VERM2 if k%2 else LEN,0,2)
    for k in range(8): a=k*math.tau/8; s.cx(x+math.cos(a)*r*.42,y+math.sin(a)*r*.42,.038,.16*r/.95,.07,.012,LEN,rz=a)
    s.fecha('tapete')
if QUAL=='casa':
    tapete(0,-.55,1.3); lareira(.2); janela(-2.2); janela(1.8); estante(2.9,.95)
    with desl(-1.2,1):
        s=Peca().cx(-1.72,.55,.18,.78,1.4,.26,MAE).cx(-1.72,.5,.34,.72,1.26,.14,LEN).cx(-1.72,-.13,.3,.84,.08,.5,MAD).cx(-1.72,1.25,.5,.84,.08,.95,MAD).cx(-1.72,1.23,1.0,.92,.12,.08,MAE)
        [s.cil(-1.72+l*.4,q,0,.05,h_,MAE,.05,8).pedra(-1.72+l*.4,q,h_+.04,(.065,.065,.065),MAD,0,2) for l in(-1,1) for q,h_ in((-.13,.62),(1.25,1.06))]
        for a in range(4):
            for b in range(5): s.cx(-1.72-.285+a*.19,-.02+b*.18,.425,.185,.175,.09,(COB,VERM_,LEN,VERM2)[(a+b*3)%4] if (a+b)%2 else COB)
        s.cx(-1.72,.88,.43,.78,.14,.09,LEN); [s.pedra(-1.72+l*.17,1.07,.47,(.18,.13,.08),LEN,.04,2) for l in(-1,1)]; s.fecha('cama',-.16,['r',-2.12,-.16,-1.32,1.4])
    with desl(1.05,0.35):
        def c(s,x,y,h): s.cil(x-.15,y,h,.1,.06,PAR,.13,10).pedra(x-.15,y,h+.09,(.07,.07,.05),GAR[1],.1,1).cil(x+.2,y+.05,h,.05,.12,PAR,.05,8).cx(x+.05,y-.12,h+.03,.24,.12,.07,PALHA)
        mesa(1.15,-.2,.9,.55,cima=c); cadeira(1.15,.32,1); cadeira(1.9,-.2,1); cadeira(1.15,-.72,0)
    with desl(-1.25,-.85): s=Peca().cx(-1.7,-.95,.2,.72,.42,.4,MAD).cx(-1.7,-.95,.42,.76,.46,.08,MAE).cx(-1.7,-1.18,.32,.1,.04,.14,OURO); s.fecha('bau',-1.16,['r',-2.06,-1.17,-1.34,-.72])
    with desl(1.25,-2.85): s=Peca(); barril(s,1.9,1.0,.75); s.fecha('barril',.85,['c',1.9,1.0,.2])
    with quieto(21):
        quadro(-.75,1.5,.5,.38,0); s=Peca(); y=D/2-.1; s.cx(.98,y,1.72,.5,.2,.05,MAE) if 0 else None
        s=Peca(); DL[:]=[-1.2,.1]; s.linha([(-2.1,-.55,.02),(-2.05,-.5,1.0)],.022,MAD,5).cil(-2.1,-.55,0,.09,.2,PALHA,.04,8); DL[:]=[.45,1.0]; s.cil(.62,.98,0,.15,.2,PALHA,.2,12).cil(.62,.98,.17,.21,.05,tom(PALHA,1),.21,12); [s.pedra(.62+q,.95,.24,(.09,.08,.07),(COB,VERM_,LEN)[i],.0,2) for i,q in enumerate((-.08,.07,0))]; DL[:]=[0,0]; s.fecha('miudos',-.6)
        s=Peca(); vaso_(s,2.47,.27,.5,.7,0); s.fecha('vasinho',-.13); s=Peca(); s.cil(-.95,2.15,0,.16,.3,M2.TIJ,.2,12); copa(s,-.95,2.15,.55,.3,.26,.34,FOL[1],.12); s.fecha('planta',2.0); COL.append(['c',-.95,2.15,.2]); s=Peca(); s.cx(-1.7,.0,.0,.01,.01,.01,MAE); s.cx(-.62,-1.12,.012,.7,.36,.02,VERM2) if 0 else None; s.fecha('nada')
def balcao(x,y,w,cima=None):
    s=Peca().cx(x,y,.36,w,.36,.7,MAD).cx(x,y,.74,w+.14,.46,.08,MAE); [s.cx(x-w/2+.2+k*.42,y-.19,.36,.05,.03,.6,MAE) for k in range(int(w/.42))]; s.cx(x,y-.2,.08,w,.05,.14,MAE).cx(x,y-.24,.72,w+.16,.03,.05,OURO); [s.pedra(x-w/2+.41+k*.42,y-.19,.4,(.06,.02,.09),tom(MAD,2),0,2) for k in range(int(w/.42)-1)]; cima and cima(s,x,y,.78); s.fecha('balcao',y-.22,['r',x-w/2-.06,y-.22,x+w/2+.06,y+.22])
if QUAL=='taverna':
    lareira(-2.9); estante(1.2,2.6,GAR,1); janela(-.75)
    def c(s,x,y,h): [s.cil(x+q,y-.02,h,.055,.13,PALHA,.055,8).cil(x+q,y-.02,h+.12,.05,.03,LEN,.05,8) for q in(-.8,-.55,.2,.7)]
    balcao(1.2,1.5,2.7,c)
    with desl(1.6,1.2): s=Peca(); barril(s,2.3,1.2,.85); barril(s,2.3,.7,.8); s.fecha('barril',.4,['r',2.05,.5,2.6,1.7])
    with desl(-1.6,.95): s=Peca(); barril(s,-2.35,.55,.8); s.fecha('barril',.4,['c',-2.35,.55,.2])
    for x,y in((-3.05,.3),(-1.15,-.15),(-3.15,-1.75),(-1.0,-2.05),(3.3,-.45)):
        s=Peca().cil(x,y,0,.06,.44,MAE,.06,8).cil(x,y,.42,.36,.06,MAD,.36,16).cil(x-.12,y,.48,.05,.12,PALHA,.05,8).cil(x+.12,y+.05,.48,.09,.04,PAR,.11,9); s.fecha('mesa',y-.3,['c',x,y,.32])
        for a in(.4,2.6,4.6): u,v=x+math.cos(a)*.54,y+math.sin(a)*.47; Peca().cil(u,v,0,.1,.26,MAE,.12,8).fecha('banquinho',v-.1,['c',u,v,.1])
    for x in(-.2,2.6): s=Peca().linha([(x,-.2,2.1),(x,-.2,1.75)],.02,MAE).cil(x,-.2,1.52,.1,.2,VID,.1,8).cil(x,-.2,1.72,.13,.09,FER,.03,8).cil(x,-.2,1.48,.11,.04,FER,.11,8).fecha('lamp',-1.5); BR.append((x,-.2,1.6,'l'))
if QUAL=='taverna':
    with quieto(4):
        quadro(-3.95,1.55,.4,.34,1); s=Peca(); [panela(s,q,D/2-.2,1.98) for q in(.3,.7,1.8)]; s.fecha('panelas'); DL[:]=[1.6,0]; s=Peca().cx(1.75,D/2-.04,1.72,.66,.05,.3,MAE); s.pedra(1.75,D/2-.1,1.74,(.14,.08,.12),TRO,.05,2); [s.linha([(1.75+l*.1,D/2-.1,1.8),(1.75+l*.3,D/2-.12,1.92),(1.75+l*.34,D/2-.12,2.05)],.03,PALHA,5) for l in(-1,1)]; s.fecha('trofeu'); DL[:]=[0,0]
        s=Peca(); _barril(s,-3.95,.85,0,.7); s.cil(-3.95,.85,.42,.12,.03,PAR,.12,10).fecha('barrilzinho',.65); COL.append(['c',-3.95,.85,.18])
if QUAL in('loja','botica'):
    b=QUAL=='botica'; tapete(0,-1.0,1.15); [estante(l*(2.25 if b else 2.45),1.6,GAR,int(b)) for l in(-1,1)]; janela(0)
    def c(s,x,y,h):
        if b: [s.cil(x+q,y-.02,h,.06,.1,m,.06,8).cil(x+q,y-.02,h+.1,.025,.07,m,.025,6) for q,m in((-.7,GAR[1]),(-.5,GAR[2]),(-.3,GAR[0]),(.6,GAR[1]))]; s.cil(x+.25,y,h,.12,.09,PED2,.16,10).linha([(x+.25,y,h+.05),(x+.38,y,h+.24)],.025,PED,6)
        else: s.cx(x-.55,y,h+.03,.5,.3,.05,VERM_).pedra(x-.65,y,h+.1,(.06,.06,.07),GAR[2],.1,1).pedra(x-.45,y,h+.1,(.06,.06,.07),GAR[1],.1,1).cil(x+.5,y,h,.03,.22,OURO,.03,8).cx(x+.5,y,h+.24,.44,.04,.03,OURO); [s.cil(x+.5+q,y,h+.1,.09,.02,OURO,.09,9) for q in(-.2,.2)]
    balcao(0,.95,2.4,c)
    if b:
        DL[:]=[-.95,-.45]; s=Peca().cil(-1.45,-.5,.05,.26,.36,FER,.3,14).cil(-1.45,-.5,.4,.26,.03,GAR[0],.26,14).linha([(-1.45,-.5,.4),(-1.2,-.4,.85)],.03,MAE,6); s.fecha('caldeirao',-.75,['c',-2.4,-.95,.3]); DL[:]=[0,0]; BR.append((-2.4,-.95,.5,'l'))
        s=Peca(); barril(s,2.85,-1.75,.8); caixote(s,2.75,-1.1); s.fecha('caixas',-1.95,['r',2.45,-1.95,3.1,-.8])
        s=Peca(); [s.linha([(x,1.7,2.0),(x+.04,1.68,1.7)],.05,GAR[0],5) for x in(-1.1,-.8,.8,1.1)]; s.fecha('ervas',1.6)
    else:
        for x,m in((-2.7,COB),(2.7,VERM2)): Peca().cil(x,-.45,0,.16,.06,MAE,.16,10).cil(x,-.45,.05,.035,.6,MAE).pedra(x,-.45,.85,(.2,.13,.24),m,.06).cil(x,-.45,1.05,.05,.1,MAD,.05,8).fecha('manequim',-.6,['c',x,-.45,.17])
        s=Peca(); barril(s,2.95,-1.85,.8); caixote(s,2.85,-1.3); s.fecha('caixas',-2.05,['r',2.55,-2.05,3.25,-1.0]); DL[:]=[-1.3,-.85]; s=Peca().cx(-1.55,-1.05,.2,.7,.4,.4,MAD).cx(-1.55,-1.05,.42,.74,.44,.08,MAE).cx(-1.55,-1.27,.32,.1,.04,.14,OURO); s.fecha('bau',-1.26,['r',-3.22,-2.12,-2.48,-1.67]); DL[:]=[0,0]
if QUAL in('loja','botica'):
    with quieto(6):
        s=Peca(); [vaso_(s,q,D/2-.14,1.45,.7,i) for i,q in enumerate((-2.7,-2.1,2.1,2.7))]; s.fecha('vasos'); s=Peca(); DL[:]=[0,.4]; s.linha([(0,-.1,2.1),(0,-.1,1.8)],.015,FER,4).cil(0,-.1,1.6,.09,.18,VID,.09,8).cil(0,-.1,1.78,.13,.08,FER,.03,8).cil(0,-.1,1.56,.1,.04,FER,.1,8).fecha('lamp',-1.4); DL[:]=[0,0]
if QUAL=='ferraria':
    with quieto(7):
        s=Peca(); [s.linha([(x,D/2-.12,1.9),(x,D/2-.14,1.55)],.018,FER,4).cil(x,D/2-.16,1.42,.07,.05,FER,.07,10,rx=math.pi/2) for x in(-.75,-.5,.25)]; s.fecha('ferramentas'); s=Peca(); balde_=M4.balde; balde_(s,3.2,-1.95); s.fecha('balde',-2.05); COL.append(['c',3.2,-1.95,.1]); s=Peca(); [s.pedra(-.85+rs(-.2,.2),1.6+rs(-.05,.05),.05,(.07,.06,.05),mat('carvI',(48,40,48)),.3,1) for _ in range(9)]; s.fecha('carvao')
    lareira(-2.5)
    with desl(-.5,1.0): s=Peca().cx(-.35,.95,.3,.55,.5,.6,PED).cx(-.35,.95,.62,.45,.4,.06,FOGO); s.fecha('forja',.68,['r',-.65,.68,-.05,1.6]); BR.append((-.35,.95,.7,'b'))
    with desl(-.2,.3): s=Peca().cil(-.9,-.15,0,.2,.4,TRO,.2,10).cx(-.9,-.15,.5,.5,.2,.14,FER).cx(-.9,-.15,.42,.24,.16,.1,FER); s.pedra(-.62,-.15,.5,(.12,.07,.06),FER,.05); s.fecha('bigorna',-.35,['c',-.9,-.15,.24])
    DL[:]=[.8,0]; s=Peca().cx(1.5,D/2-.05,1.15,1.7,.06,1.0,MAD)
    for k,x in enumerate((.85,1.15,1.45,1.75,2.1)): s.cx(x,D/2-.1,1.2,.07,.03,.62,FER).cx(x,D/2-.11,.9,.2,.04,.05,OURO) if k%2==0 else s.cx(x,D/2-.1,1.1,.04,.04,.75,MAE).cx(x,D/2-.12,1.42,.22,.05,.2,FER)
    s.fecha('armas',D/2-.1); DL[:]=[0,0]; balcao(2.3,1.1,1.9,lambda s,x,y,h:s.cx(x-.3,y,h+.03,.5,.1,.04,FER).cx(x+.4,y,h+.06,.16,.16,.1,OURO)); 
    with desl(-1.3,.6): s=Peca(); barril(s,-2.05,.2,.85); s.fecha('barril',0,['c',-2.05,.2,.2])
    with desl(-1.15,-.95): s=Peca(); [s.cx(-1.9+q*.05,-.95+q*.12,.06+q*.09,.6,.12,.08,FER) for q in range(3)]; s.fecha('barras',-1.0,['r',-2.25,-1.05,-1.5,-.65])
if QUAL=='catedral':
    for x in(-3.9,-2.4,2.4,3.9): janela(x,1.9,VIT)
    y=D/2-.5; s=Peca().cx(0,y-.1,.08,3.4,1.1,.16,PED2).cx(0,y,.22,2.4,.8,.14,PED).cx(0,y,.58,1.3,.45,.6,LEN).cx(0,y-.02,.9,1.5,.56,.07,OURO).cx(0,y-.24,.6,.4,.03,.44,COB).cil(0,D/2-.06,2.2,.55,.06,OURO,.55,18,rx=math.pi/2).cil(0,D/2-.1,2.2,.34,.06,VID,.34,14,rx=math.pi/2)
    for k in range(10): a=k*math.tau/10; s.linha([(math.cos(a)*.6,D/2-.08,2.2+math.sin(a)*.6),(math.cos(a)*.9,D/2-.08,2.2+math.sin(a)*.9)],.05,OURO,5)
    for l in(-1,1): s.cil(l*.55,y,.93,.05,.24,LEN,.05,8).cil(l*.55,y,1.17,.04,.1,FOGO,0,6); BR.append((l*.55,y,1.2,'l'))
    s.fecha('altar',y-.6,['r',-1.75,y-.66,1.75,D/2])
    for l in(-1,1):
        for y in((3.1,1.0,-1.2,-3.5) if l<0 else (3.3,-1.2,-3.5)): Peca().cil(l*4.0,y,0,.26,.16,PED,.26,14).cil(l*4.0,y,.15,.18,2.5,PED2,.18,14).cil(l*4.0,y,2.6,.2,.16,PED,.28,14).cx(l*4.0,y-.2,1.6,.3,.03,.9,(COB,VERM_)[l>0]).fecha('coluna',y-.2,['c',l*4.0,y,.26])
        for y in(1.7,.75,-.2,-1.15,-2.1,-3.05): Peca().cx(l*2.05,y,.25,2.2,.24,.05,MAD).cx(l*2.05,y-.13,.4,2.2,.05,.38,MAD).cx(l*.98,y,.16,.05,.26,.32,MAE).cx(l*3.12,y,.16,.05,.26,.32,MAE).fecha('banco',y-.16,['r',l*2.05-1.1,y-.16,l*2.05+1.1,y+.13])
        Peca().cil(l*2.6,3.1,0,.14,.06,OURO,.12,8).cil(l*2.6,3.1,.05,.035,1.0,OURO).cil(l*2.6,3.1,1.05,.06,.2,LEN,.06,8).cil(l*2.6,3.1,1.25,.04,.1,FOGO,0,6).fecha('castical',3.03,['c',l*2.6,3.1,.12]); BR.append((l*2.6,3.1,1.3,'l'))
    with desl(.55,1.5): s=Peca().cx(2.55,.62,.36,.9,.36,.7,MAD).cx(2.55,.62,.74,1.0,.46,.08,OURO); [s.cil(2.25+k*.2,.6,.78,.05,.1,GAR[k%3],.05,8).cil(2.25+k*.2,.6,.88,.022,.07,GAR[k%3],.022,6) for k in range(4)]; s.fecha('mesa_pocoes',.4,['r',2.05,.4,3.1,.85])
if QUAL=='capela':
    for x in(-1.75,1.75): janela(x,1.6,VIT)
    y=D/2-.42; s=Peca().cx(0,y,.08,2.0,.8,.16,PED2).cx(0,y,.42,1.1,.4,.55,LEN).cx(0,y-.02,.71,1.24,.5,.07,OURO).cx(0,y-.22,.45,.34,.03,.4,COB).cx(0,y-.24,.47,.16,.03,.2,OURO).cil(0,D/2-.06,1.75,.34,.06,OURO,.34,16,rx=math.pi/2).cil(0,D/2-.1,1.75,.2,.06,VID,.2,12,rx=math.pi/2)
    for k in range(8): a=k*math.tau/8; s.linha([(math.cos(a)*.38,D/2-.08,1.75+math.sin(a)*.38),(math.cos(a)*.56,D/2-.08,1.75+math.sin(a)*.56)],.035,OURO,5)
    for l in(-1,1): s.cil(l*.45,y,.74,.045,.2,LEN,.045,8).cil(l*.45,y,.94,.035,.09,FOGO,0,6); BR.append((l*.45,y,1,'l'))
    s.fecha('altar',y-.4,['r',-1.0,y-.42,1.0,D/2])
    for y in(1.0,.15,-.7,-1.55):
        for x in(-1.55,1.55): Peca().cx(x,y,.25,1.5,.24,.05,MAD).cx(x,y-.13,.38,1.5,.05,.34,MAD).cx(x-.72,y,.14,.05,.24,.28,MAE).cx(x+.72,y,.14,.05,.24,.28,MAE).fecha('banco',y-.16,['r',x-.75,y-.16,x+.75,y+.13])
    for x in(-2.2,2.2): Peca().cil(x,2.1,0,.12,.06,OURO,.1,8).cil(x,2.1,.05,.03,.9,OURO).cil(x,2.1,.95,.05,.18,LEN,.05,8).cil(x,2.1,1.13,.035,.1,FOGO,0,6).fecha('castical',2.05,['c',x,2.1,.1]); BR.append((x,2.1,1.2,'l'))
VG=dict(casa=[(1.0,1.3),(-1.7,.2)],taverna=[(1.2,2.15),(-1.9,1.25),(-2.05,-.9),(1.3,-.2)],capela=[(.0,1.9),(.9,1.6)],loja=[(0,1.55),(1.6,-1.0)],botica=[(0,1.55),(1.6,-.9)],ferraria=[(2.3,1.7),(-.3,-.8)],catedral=[(3.1,2.75),(-1.6,2.6),(.0,2.9)])[QUAL]
fecha('i_'+QUAL,lambda x,y:abs(x)<W/2-.1 and -D/2-.36<y<D/2-.08 and (y>-D/2+.05 or abs(x-PO)<.36),[(255,150,50),(255,214,110),(120,200,240),(236,182,76)],(PO,-D/2+.35),n=44,int=1,
 entradas={'*':[PX_(PO),PY_(-D/2+.3),4]},vagas=[[PX_(x),PY_(y)] for x,y in VG],saidas=[saida(PO-.5,-D/2-.6,PO+.5,-D/2-.12,'@volta')],nome=dict(casa='Casa',taverna='Taverna',capela='Capela',loja='Loja de Artefatos',botica='Boticário',ferraria='Ferraria',catedral='Catedral do Sol')[QUAL],sub='')

if not TESTE:
    j=json.load(open('i_'+QUAL+'.json')); j['cor']='#%02x%02x%02x'%Image.open('i_'+QUAL+'_fundo.png').convert('RGB').getpixel((3,3)); json.dump(j,open('i_'+QUAL+'.json','w'))   # cor em volta da sala
