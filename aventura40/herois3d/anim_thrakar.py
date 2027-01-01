"""Thrakar: espadao de duas maos. Tabela do jogo ANH: h2 .54/.25, h3 .70/.43 (pula entre .1 e .42), h4 .74/.26, h5 gira 1.7 (laco), h6 1.0/.34"""
import sys; from acao import *; import thrakar,heroi
r=Rig(thrakar.RACA); a=Acao(r,moles(r.J,saia=.30,tra=.24),heroi.OSSOS); AB=.21
E0=(-.10,-.80,-.55)
def pega(l,c,z,e):
    """fecha a mao l no ponto c do peito, cabo para z e gume/nos dos dedos para e (peito). O rolo vem de e, nao do antebraco: a mao nunca da a volta sozinha"""
    g=1 if l=='l' else -1; ca=['upperarm_'+l,'lowerarm_'+l,'hand_'+l]; c=r.peito(c); zz=r.dpeito(z); x=r.dpeito(e); x=un(x-zz*(x@zz)); D=np.stack([x,np.cross(zz,x),zz],1); R0=np.stack([A(g,0,0),np.cross(A(0,-1,0),A(g,0,0)),A(0,-1,0)],1); R=D@R0.T; po=r.dpeito((g*.85,.20,-.45))
    d=R@(r.J['hand_'+l]-r.punho(l)); r.ik(ca,c+d,po); r.gira('hand_'+l,R@r.T['hand_'+l][0].T)
def segura(c,z,k=1.,d=AB,e=E0):
    """pose com a arma dada no peito: c = mao direita, z = cabo, e = gume. k = mao esquerda no cabo (atras da direita)"""
    pega('r',c,z,e); r.arma('arma','r')
    if k<=0: return
    R,p=r.ex['arma']; S=r.T['spine_03'][0]; q=S.T@(p-R[:,2]*d-r.p('spine_03')); T0=r.copia(); pega('l',q,z,e)
    if k<.999: T1=r.copia(); r.T=T0; r.mistura(T1,lambda b:k if b in('clavicle_l','upperarm_l','lowerarm_l','hand_l') else 0.)
PAR=dict(c=(-.28,-.34,-.22),z=(-.60,-.18,.78))
def parado(t):
    a.mo('Idle_Loop',t/2.4*60); r.quadril((0,0,-.02),z=-14); r.tronco(4,0,-6,1.); segura(PAR['c'],PAR['z'],0.); r.gira('head',gr('x',-9))
def correr(t):
    # lamina apoiada no ombro direito, uma mao so no cabo; o outro braco balanca
    a.mo('Jog_Fwd_Loop',t/.62*23); w=t/.62*TAU; q=S_(w); b=S_(2*w); r.tronco(2,0,-4,1.2); r.gira('clavicle_r',gr('y',6)); S=r.T['spine_03'][0]; o=r.p('upperarm_r')-r.p('spine_03'); P=o+A(.015,.04,.285+.012*b); H=P+A(-.06+.03*q,-.43,-.17+.012*b); segura(S.T@H,S.T@un(P-H),0.,AB,S.T@A(0,.3,1.)); r.gira('head',gr('x',-8))
S_=math.sin
def ombros():
    """osso da ombreira: segue a clavicula e parte do giro do braco, sem torcer"""
    for l,g in(('l',1),('r',-1)):
        Rc,Ru=r.T['clavicle_'+l][0],r.T['upperarm_'+l][0]; d0,d1=Rc@A(g,0,0),Ru@A(g,0,0); ax=np.cross(d0,d1); an=math.atan2(np.linalg.norm(ax),d0@d1); R=(eixo(ax,an*.45) if an>1e-4 else np.eye(3))@Rc; J=r.J['upperarm_'+l]; r.ex['asa_'+l]=(R,r.p('upperarm_'+l)-R@J)
_cl=a.clipe
def clipe(nome,f,dur,laco=0):
    a.fps=120 if nome in('g3','h3') else 60 if nome in('g1','g2','h2','h4','h6','rola','m1') else 30   # golpe rapido: mais quadros, senao a mao descola entre um e outro
    def h(t): f(t); ombros()
    return _cl(nome,h,dur,laco)
a.clipe=clipe
# ---- golpes do espadao: as duas maos no cabo; quadril, tronco e passo carregam a lamina. Medidas no peito dele
G0=dict(qy=0,qz=-.03,qx=0,qg=-14,tx=5,tz=-8,ty=0,hx=-9,hz=0,c=(-.28,-.34,-.22),z=(-.60,-.18,.78),pe=0,pl=0,pd=0,pa=0,tras=0,k=0,e=E0)
def golpe(tab):
    """chaves: qy quadril para a frente(-)/tras, qz agacha, qx inclina, qg gira; tx/ty/tz tronco; c mao direita no peito, z cabo e e gume em pe (so giram com o peito, nao tombam com ele); pe/pl passo e altura do pe esquerdo, pd/pa do direito; tras = calcanhar de tras levanta; k = mao esquerda no cabo"""
    def f(t):
        q=chaves(tab,t); a.mo('Idle_Loop',0); P=r.pes(); r.gira('pelvis',gr('z',q['qg'])@gr('x',q['qx']),(0,q['qy'],q['qz']))
        for l,d,h in(('l','pe','pl'),('r','pd','pa')): p,M=P[l]; M=gr('x',q['tras']*(1 if l=='r' else 0))@M; r.perna(l,p+A(0,-q[d],q[h]+(.11*math.sin(rad(q['tras'])) if l=='r' else 0)),M)
        r.tronco(q['tx'],q['ty'],q['tz'],.75); r.gira('head',gr('z',q['hz'])@gr('x',q['hx'])); S=r.T['spine_03'][0]; f=S@A(0,-1,0); Y=S.T@gr('z',math.degrees(math.atan2(f[0],-f[1]))); segura(q['c'],Y@un(q['z']),q['k'],AB,Y@un(q['e']))
    return f
def punho(t):
    """Punho Gor: ergue o punho esquerdo e soca o chao a frente"""
    q=chaves([(0,dict(qz=-.03,qy=0,qx=0,tx=5,tz=-8,hx=-9,el=(.1,-.9,-.35),ml=(.30,-.20,-.30),pe=0,pl=0,mr=G0['c'],zr=G0['z'])),(.06,dict(ml=(.40,-.36,-.02))),(.11,dict(ml=(.46,-.26,.26))),(.15,dict(qz=.01,qy=.05,qx=-6,tx=-16,tz=22,hx=6,ml=(.40,-.10,.44),pe=.12,pl=.14,mr=(-.34,-.20,-.16),zr=(-.62,.10,.78))),(.24,dict(qz=-.16,qy=-.05,qx=14,tx=22,tz=6,hx=-4,ml=(.16,-.42,.10),pe=.24,pl=.06)),(.33,dict(qz=-.40,qy=-.10,qx=28,tx=44,tz=-16,hx=-22,el=(-.1,-.35,-1.),ml=(.02,-.50,-.34),pe=.26,pl=0,mr=(-.44,-.08,-.10),zr=(-.66,.35,.66))),(.38,dict(qz=-.37,tx=41)),(.46,dict(qz=-.40,tx=44)),(.64,dict(qz=-.20,qy=0,qx=10,tx=20,tz=-8,hx=-12,ml=(.20,-.36,-.20),pe=.12,mr=G0['c'],zr=G0['z']))],t)
    a.mo('Idle_Loop',0); P=r.pes(); r.gira('pelvis',gr('z',-10)@gr('x',q['qx']),(0,q['qy'],q['qz'])); lev=max(0,-q['qz']-.14)*1.5; r.perna('l',P['l'][0]+A(.02,-q['pe'],q['pl']),P['l'][1]); r.perna('r',P['r'][0]+A(-.02,.16*min(1,lev*3),.10*min(1,lev*3)),gr('x',38*min(1,lev*3))@P['r'][1])
    r.tronco(q['tx'],0,q['tz'],.7); r.gira('head',gr('x',q['hx'])); pega('r',q['mr'],q['zr'],(-.1,-.9,-.3)); r.arma('arma','r'); pega('l',q['ml'],(.55,-.35,.75),q['el'])
def nas_costas(y=.30):
    """espadao preso as costas, na diagonal, por fora da capa"""
    R=r.T['spine_03'][0]; z=un(R@A(-.58,.04,-.80)); x=un(np.cross(R@A(0,1,0),z)); r.ex['arma']=(np.stack([x,np.cross(z,x),z],1),r.peito((.17,y,.30)))
def brado(tab):
    def f(t):
        q=chaves(tab,t); a.mo('Idle_Loop',0); r.quadril((0,q['qy'],q['qz']),q['qx']); r.tronco(q['tx'],0,q.get('tz',0),.3); r.gira('head',gr('x',q['hx'])); pega('r',q['mr'],q['zr'],(-.25,-.90,-.20)); r.arma('arma','r'); pega('l',q['ml'],q['zl'],(.20,-.85,-.40))
    return f
B0=dict(qy=0,qz=-.02,qx=0,tx=4,hx=-6,mr=PAR['c'],zr=PAR['z'],ml=(.26,-.30,-.34),zl=(.35,-.45,.80))
urro=brado([(0,B0),(.14,dict(qz=-.14,qx=10,tx=26,hx=14,mr=(-.30,-.28,-.10),zr=(-.2,-.5,.8),ml=(.30,-.28,-.10),zl=(.2,-.5,.8))),(.26,dict(qz=-.08,qy=.02,qx=-8,tx=-20,hx=-26,mr=(-.56,-.10,.02),zr=(-.55,-.25,.8),ml=(.56,-.10,.04),zl=(.3,-.4,.86))),(.36,dict(qz=-.07,tx=-24,hx=-30,mr=(-.60,-.06,.06),ml=(.60,-.06,.08))),(.52,dict(qz=-.06,tx=-21,hx=-26)),(.74,B0)])
furia=brado([(0,B0),(.16,dict(qz=-.17,qx=12,tx=30,hx=16,mr=(-.16,-.40,.0),zr=(0,-.5,.86),ml=(.16,-.34,-.06),zl=(0,-.5,.86))),(.34,dict(qz=.02,qx=-6,tx=-18,hx=-24,mr=(-.40,-.16,.46),zr=(-.25,-.05,.96),ml=(.52,-.16,.14),zl=(.2,-.5,.85))),(.50,dict(qz=.0,tx=-22,hx=-28,mr=(-.42,-.12,.50),ml=(.56,-.12,.18))),(.74,dict(qz=-.01,tx=-20,hx=-25)),(1.0,B0)])
def giro_(t):
    """redemoinho: o jogo ja gira o heroi; aqui a lamina fica estendida para o lado, corpo baixo, pes trocando"""
    a.mo('Jog_Fwd_Loop',t/.5*23); q=S_(t/.5*TAU); a.chao(); r.tronco(10,0,-34,.5); segura((-.12,-.44,-.10+.02*q),(-.62,-.78,.02),1.,AB,(.78,-.62,0))
def rola(t): a.mo('Roll',tempo([(0,3),(.44,30)],t),1.); r.arma('arma','r')
def sela(t):
    a.mo('Idle_Loop',t/2.4*60); pernas_sela(r); r.tronco(5); g=.0
    for l,s in(('l',1),('r',-1)): r.mao(l,r.peito((s*.08,-.40,-.20)),r.dpeito((s*.1,-.3,.9)))
    nas_costas()
def senta(t): a.mo('Sitting_Idle_Loop',t/2.4*40); nas_costas()
def cai(t):
    """a lamina tomba deitada no chao junto com a mao"""
    a.mo('Death01',min(57,t*38),.35); z=r.T['hand_r'][0]@A(0,-1,0); u=sm((t-.45)/.4)
    if u>0: d=un(A(z[0]-.25,z[1]+.05,-.04)); v=un(z*(1-u)+d*u); r.gira('hand_r',rot(z,v))
    r.arma('arma','r')
a.clipe('parado',parado,2.4,1); a.clipe('correr',correr,.62,1)
K=dict
CIMA=K(qy=.05,qz=.0,qx=-6,qg=-26,tx=-16,tz=-26,hx=8,hz=20,c=(-.16,-.22,.36),z=(-.42,.55,.72),e=(.2,-.75,.5),pe=.06,pl=.12,k=1)
# g1: de cima da direita para baixo a esquerda
a.clipe('g1',golpe([(0,K(G0,k=.6)),(.16,CIMA),(.23,CIMA|K(tx=-18,tz=-30,pl=.10)),(.29,K(qz=-.06,qy=-.05,qx=6,qg=-6,tx=8,tz=-6,hx=-6,hz=4,c=(-.08,-.42,.12),z=(-.20,-.62,.76),e=(.25,-.70,-.50),pe=.24,pl=.02)),(.33,K(qz=-.13,qy=-.10,qx=10,qg=8,tx=18,tz=10,hx=-14,hz=-10,c=(-.02,-.46,-.10),z=(.02,-1.,-.28),e=(.45,0,-.9),pl=0,tras=24)),(.40,K(qz=-.15,qg=18,tx=22,tz=30,hz=-26,c=(.08,-.38,-.24),z=(.72,-.52,-.34),e=(.3,.2,-.9),tras=32)),(.48,K(tz=33,c=(.09,-.37,-.25),z=(.78,-.46,-.32))),(.64,K(qz=-.08,qy=-.04,qx=4,qg=4,tx=10,tz=10,hx=-10,hz=-8,c=(.02,-.38,-.24),z=(.45,-.60,.50),e=(.2,-.4,-.8),pe=.12,tras=8))]),.64)
# g2: volta na horizontal, da esquerda para a direita
ESQ=K(qz=-.05,qg=20,tx=6,tz=42,hx=-8,hz=-34,c=(.10,-.34,-.06),z=(.80,.16,.50),e=(-.3,-.95,0),pe=.12,tras=12,k=1)
a.clipe('g2',golpe([(0,K(G0,qg=4,tz=12,c=(.02,-.38,-.20),z=(.45,-.55,.60),e=(-.2,-.8,-.55),pe=.12,tras=8,k=1)),(.15,ESQ),(.23,ESQ|K(tz=46,z=(.84,.24,.44))),(.29,K(qz=-.10,qy=-.06,qg=8,tx=10,tz=16,hx=-10,hz=-12,c=(.04,-.42,-.06),z=(.70,-.70,.16),e=(-.7,-.7,0),pd=.10,pa=.05,tras=0)),(.33,K(qz=-.12,qy=-.10,qg=-8,tx=12,tz=-10,hz=8,c=(-.04,-.46,-.08),z=(.05,-1.,.04),e=(-1.,0,-.1),pd=.24,pa=0)),(.40,K(qg=-24,tz=-34,hz=30,c=(-.14,-.38,-.10),z=(-.78,-.58,.10),e=(-.5,.75,-.2))),(.48,K(tz=-38,hz=33,z=(-.84,-.46,.16))),(.64,K(qz=-.06,qy=-.03,qg=-16,tx=6,tz=-14,hx=-9,hz=8,c=(-.22,-.36,-.18),z=(-.50,-.50,.70),e=E0,pd=.10,k=.5))]),.64)
# g3: por cima da cabeca, racha o chao a frente
ALTO=K(qy=.06,qz=.02,qx=-8,qg=-10,tx=-24,tz=-6,hx=10,hz=4,c=(-.07,-.16,.58),z=(-.06,.75,.62),e=(0,-.6,.75),pe=.08,pl=.16,k=1)
BATE=K(qz=-.20,qy=-.14,qx=16,qg=0,tx=34,tz=2,hx=-24,hz=0,c=(-.04,-.44,-.20),z=(.0,-.91,-.40),e=(0,0,-1.),pe=.30,pl=0,tras=34)
a.clipe('g3',golpe([(0,K(G0,k=.6)),(.17,ALTO),(.25,ALTO|K(tx=-27,c=(-.07,-.12,.58),z=(-.04,.86,.48))),(.29,K(qz=-.06,qy=-.05,qx=4,tx=6,hx=-4,c=(-.07,-.38,.24),z=(-.02,-.50,.86),e=(0,-.86,-.50),pe=.26,pl=.03)),(.33,BATE),(.37,BATE|K(tx=31,z=(0,-.96,-.26))),(.42,BATE),(.50,BATE),(.64,K(qz=-.09,qy=-.05,qx=6,qg=-8,tx=12,tz=-4,hx=-12,c=(-.12,-.40,-.22),z=(-.12,-.74,.60),e=(-.05,-.6,-.75),pe=.14,tras=10))]),.64)
a.clipe('m1',punho,.64)
# h2 Golpe Sedento: arco largo e baixo, corpo inteiro
DIR=K(qz=-.10,qy=.04,qg=-34,tx=8,tz=-44,hx=-8,hz=42,c=(-.18,-.34,-.08),z=(-.82,.30,.30),e=(0,-1.,.2),pe=.04,pl=.04,k=1)
a.clipe('h2',golpe([(0,K(G0,k=.6)),(.12,DIR),(.17,DIR|K(tz=-48,z=(-.84,.40,.24))),(.22,K(qz=-.14,qy=-.06,qg=-6,tx=12,tz=-14,hx=-12,hz=12,c=(-.06,-.44,-.08),z=(-.62,-.78,.04),e=(.75,-.60,0),pe=.26,pl=.02)),(.25,K(qz=-.17,qy=-.12,qg=8,tx=14,tz=10,hz=-8,c=(.0,-.47,-.08),z=(.0,-1.,.02),e=(1.,0,-.1),pe=.30,pl=0,tras=26)),(.32,K(qg=26,tz=42,hz=-34,c=(.13,-.36,-.02),z=(.84,-.44,.16),e=(.45,.85,-.1),tras=34)),(.40,K(tz=46,hz=-38,z=(.88,-.28,.24))),(.54,K(qz=-.08,qy=-.04,qg=6,tx=8,tz=14,hx=-9,hz=-10,c=(.02,-.38,-.20),z=(.45,-.58,.56),e=(.2,-.4,-.8),pe=.12,tras=8))]),.54)
# h3 Salto Esmagador: encolhe, voa com a lamina atras da cabeca e desce no chao (o jogo leva o heroi pelo ar)
AR_=K(qz=.02,qy=.02,qx=-6,qg=-6,tx=-26,tz=-4,hx=12,c=(-.07,-.13,.58),z=(-.04,.88,.46),e=(0,-.45,.88),pe=.20,pl=.32,pd=-.24,pa=.20,tras=46,k=1)
CHAO_=K(qz=-.34,qy=-.16,qx=22,qg=0,tx=44,tz=2,hx=-34,c=(-.03,-.46,-.24),z=(0,-.94,-.34),e=(0,0,-1.),pe=.32,pl=0,pd=-.14,pa=0,tras=44)
a.clipe('h3',golpe([(0,K(G0,k=.6)),(.09,K(qz=-.24,qx=12,tx=24,hx=-14,c=(-.16,-.38,-.24),z=(-.30,-.40,.86),e=E0,k=1)),(.19,AR_),(.33,AR_|K(tx=-30,pl=.34,z=(-.02,.95,.30))),(.39,K(qz=-.08,qy=-.06,qx=8,tx=12,hx=-10,c=(-.06,-.38,.22),z=(-.02,-.55,.84),e=(0,-.84,-.55),pe=.30,pl=.10,pd=-.10,pa=.06,tras=30)),(.43,CHAO_),(.47,CHAO_|K(tx=41,z=(0,-.97,-.20))),(.52,CHAO_),(.60,CHAO_|K(qz=-.30,tx=40)),(.70,K(qz=-.16,qy=-.08,qx=10,tx=22,hx=-16,c=(-.10,-.42,-.24),z=(-.08,-.85,.45),e=(0,-.45,-.85),pe=.20,pd=-.06,tras=20))]),.70)
a.clipe('h4',urro,.74); a.clipe('h5',giro_,.5,1); a.clipe('h6',furia,1.0); a.clipe('rola',rola,.44); a.clipe('cai',cai,1.5); a.clipe('sela',sela,2.4,1); a.clipe('senta',senta,2.4,1)
print('quadros, bytes',a.grava(heroi.M_+'thrakar.p3'))
