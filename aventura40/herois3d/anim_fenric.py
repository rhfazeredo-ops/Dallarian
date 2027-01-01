"""Fenric: fera em pe. Costas curvas, pernas abertas, bracos soltos e largos com as garras perto do joelho; golpes que sobem rasgando, giram e abrem.
 ANH (feral.js, forma de elfo): h2 troca de forma .30 | h3 Toque da Lua .62/.30 | h4 Regeneracao .50/.26 | h5 Passo da Fera (laco) | h6 Furia da Lua Cheia 1.0/.32.
 Maos por posicao no MUNDO (x, y, z); zl/zr = lado do polegar; po = para onde o cotovelo aponta."""
import sys; from acao import *; import fenric,heroi
r=Rig(fenric.RACA); D_=moles(r.J,saia=.40,capa=1.10,tra=.34); hd=r.J['head'][2]; k_=r.B['cab']; S_=math.sin; C_=math.cos; M_=np.diag([-1.,1.,1.])
D_['cab1']=dict(pai='head',p=(0,.09*k_,hd+.265*k_),d=un((0,.85,.35)),L=.13,k=150,am=11,cai=.06,lim=22)
D_['cab2']=dict(pai='cab1',p=(0,.17*k_,hd+.19*k_),d=A(0,0,-1),L=.24,k=75,am=8,cai=.22,lim=30)
D_['cab3']=dict(pai='cab2',p=(0,.19*k_,hd-.02*k_),d=A(0,0,-1),L=.24,k=52,am=6.5,cai=.22,lim=32)
for n in('tra_l','tra_r'): D_[n].update(k=80,am=8.5,cai=.55,lim=42)
for n,c,l in(('capa1',.66,62),('capa2',.50,30),('capa3',.42,26),('tbt1',.62,44),('tbt2',.5,26)): D_[n].update(cai=c,lim=l)
for n in('capa2','capa3','tbt2'): D_[n].pop('J',None)   # so a raiz do pano bate no corpo: a perna de tras nao joga a ponta para o ceu
a=Acao(r,D_,heroi.OSSOS)
def armas(): r.arma('arma','r'); r.arma('arma_l','l')
def ergue(al=8,w=.95,yaw=0.):
    """a cabeca continua olhando para a frente (al graus acima do horizonte), por mais que o tronco dobre ou gire"""
    f=r.T['head'][0]@A(0,-1,0); q=un((S_(rad(yaw))+f[0]*.15,-C_(rad(yaw)),S_(rad(al)))); v=rot(f,q); ax=A(v[2,1]-v[1,2],v[0,2]-v[2,0],v[1,0]-v[0,1]); an=math.acos(np.clip((np.trace(v)-1)/2,-1,1))
    if an<1e-4: return
    an=min(an,rad(88))*w; r.gira('neck_01',eixo(ax,an*.5)); r.gira('head',eixo(ax,an*.5))
def leva(l,c,z,po):
    """parte sempre do braco estendido para a frente: o giro do braco nunca estala"""
    g=1 if l=='l' else -1; R3=r.T['spine_03'][0]
    for b,R in(('upperarm_'+l,R3@gr('z',-75*g)),('lowerarm_'+l,R3@gr('z',-85*g)),('hand_'+l,R3@gr('z',-85*g))): r.gira(b,R@r.T[b][0].T)
    r.mao(l,c,z,po=po)
def pe(l,f,yw,pt,cima=.15,ab=.22):
    """pt > 0 levanta o calcanhar; joelho sempre para onde o pe aponta"""
    g=1 if l=='l' else -1; al=A(*f)+A(0,0,.104+S_(rad(max(pt,0)))*cima); R=gr('z',yw)@gr('x',pt); d=R@A(0,-1,0); d=un(A(d[0],d[1],0)); r.perna(l,al,R,un(d+A(ab*g,-.15,.10))); r.gira('ball_'+l,gr('z',yw)@gr('x',-max(pt,0))@gr('z',-yw))
P0=dict(q=(0,.05,-.14),qr=(8,0,10),t=(21,0,-10),h=8,yw=0,fl=(.25,-.20,0),fr=(-.29,.15,0),yl=(20,0),yr=(-36,8),hl=(.50,-.43,.80),hr=(-.52,-.30,.84),zl=(-.75,-.60,.20),zr=(.75,-.60,.20),pl=(.85,.55,.10),pr=(-.85,.55,.10),f=0,om=6)
def pose(q,solta=0):
    a.mo('Idle_Loop',q['f']); r.move(q['q']); r.gira('pelvis',gr('z',q['qr'][2])@gr('x',q['qr'][0])@gr('y',q['qr'][1]))
    for l in 'lr': pe(l,q['f'+l],*q['y'+l])
    r.tronco(*q['t'],.0)
    for l,g in(('l',1),('r',-1)): r.gira('clavicle_'+l,gr('y',-q['om']*g)); leva(l,q['h'+l],un(q['z'+l]),q['p'+l])   # om = ombros erguidos
    ergue(q['h'],1.,q['yw']); armas()
def macio(L,laco,w=3):
    """a virada do punho e espalhada por alguns quadros; a garra acompanha"""
    n=len(L); g=np.exp(-.5*(np.arange(-w,w+1)/(w*.55))**2); g/=g.sum()
    for l,o in(('l','arma_l'),('r','arma')):
        J=r.J['hand_'+l]; Q=[m['lowerarm_'+l][:3,:3].T@m['hand_'+l][:3,:3] for m in L]
        for i,m in enumerate(L):
            S=sum(g[k+w]*Q[(i+k)%n if laco else min(max(i+k,0),n-1)] for k in range(-w,w+1)); U,_,V=np.linalg.svd(S); R=m['lowerarm_'+l][:3,:3]@U@np.diag([1,1,np.linalg.det(U@V)])@V; p=(m['hand_'+l]@np.r_[J,1])[:3]; H=np.eye(4); H[:3,:3]=R; H[:3,3]=p-R@J; G=H@np.linalg.inv(m['hand_'+l]); m['hand_'+l]=H; m[o]=G@m[o]
def clipe(n,f,d,laco=0): macio(a.clipe(n,f,d,laco),laco)
def parado(t):
    """respira fundo e balanca o peso de um pe para o outro; as garras abrem e fecham devagar"""
    p=t/2.4*TAU; s=S_(p); c=C_(2*p); q={k:v for k,v in P0.items()}
    q.update(q=(.035*s,.05,-.14-.014*c),t=(21+2.2*c,2.5*s,-10+4*s),h=8+2*C_(p),yw=5*S_(p+.6),hl=(.50+.030*s,-.43-.015*c,.80-.022*S_(2*p+.7)),hr=(-.52+.030*s,-.30-.015*c,.84-.022*S_(2*p+1.3)),om=6+2.5*c); pose(q)
def correr(t):
    """corrida de fera: passada comprida, tronco deitado, garras varrendo o ar bem abertas"""
    f=t/.62; a.mo('Jog_Fwd_Loop',f*(len(MOV['Jog_Fwd_Loop'])-1)); q=r.pes(); r.gira('pelvis',gr('x',5),(0,.02,-.06))
    for l in 'lr': r.perna(l,*q[l])
    r.tronco(22,0,0,0); pf={l:(r.p('foot_'+l)-r.p('pelvis'))[1] for l in 'lr'}
    for l,g,o in(('l',1,'r'),('r',-1,'l')):
        k=float(np.clip(-pf[o]/.36,-1,1)); k0=.5+.5*k; c=r.p('spine_03')+A(g*(.44-.10*k0),.12-.56*k0,-.46+.30*k0**1.5); leva(l,c,un((-g*.8,-.55+.3*k0,.15+.35*k0)),(g*.9,.55,.15))
    ergue(10,1.); armas()
def quadro(tab): return lambda t: pose(chaves(tab,t))
def ch(q_,/,**k): return (q_,k)
def fim(t): return (t,P0)
# 1: garra direita sobe rasgando de baixo para cima, o corpo inteiro estica atras dela
g1=quadro([(0,P0),
 ch(.14,q=(-.06,.12,-.30),qr=(20,0,-26),t=(42,0,-34),h=4,fl=(.24,-.20,0),fr=(-.30,.20,0),hr=(-.52,.10,.66),zr=(.55,-.80,-.1),pr=(-.7,.8,.3),hl=(.34,-.62,.98),zl=(-.95,-.1,.3),pl=(.9,.3,-.2)),
 ch(.22,q=(-.06,.11,-.31),t=(44,0,-38),hr=(-.55,.13,.66)),
 ch(.30,q=(.0,-.12,-.18),qr=(8,0,14),t=(22,0,18),fl=(.22,-.44,0),yl=(12,0),yr=(-24,34),hr=(-.24,-.66,1.02),zr=(.80,.05,.60),pr=(-.95,.1,-.1),hl=(.46,-.26,.90)),
 ch(.34,q=(.02,-.18,-.10),qr=(2,0,24),t=(6,0,30),h=14,hr=(.06,-.74,1.42),zr=(.70,.50,.50),hl=(.52,-.06,.86),zl=(-.7,-.6,.3)),
 ch(.40,q=(.02,-.19,-.08),t=(-2,0,36),yr=(-22,42),hr=(.22,-.62,1.66),zr=(.55,.75,.30),hl=(.54,.02,.86)),
 ch(.47,q=(.02,-.17,-.10),t=(2,0,32),hr=(.22,-.62,1.58)),fim(.64)])
# 2: garra esquerda varre de fora a fora com o giro do quadril, agachado
g2=quadro([(0,P0),
 ch(.13,q=(.05,.10,-.24),qr=(12,0,38),t=(26,0,42),h=6,yw=-4,hl=(.72,.02,1.22),zl=(-.35,-.30,.95),pl=(.7,.7,-.3),hr=(-.30,-.56,.92),zr=(.95,-.1,.3),yr=(-30,4)),
 ch(.22,q=(.05,.11,-.25),t=(26,0,48),hl=(.72,.08,1.26)),
 ch(.30,q=(.0,-.10,-.27),qr=(14,0,2),t=(30,0,-2),fl=(.24,-.42,0),yl=(8,0),yr=(-40,30),hl=(.40,-.72,1.08),zl=(-.25,.10,.97),pl=(.95,.1,-.2),hr=(-.46,-.28,.86)),
 ch(.345,q=(-.03,-.15,-.28),qr=(14,0,-20),t=(30,0,-28),hl=(-.04,-.84,.98),zl=(.15,.10,.98),hr=(-.56,-.06,.84),zr=(.7,-.6,.3)),
 ch(.41,q=(-.05,-.15,-.29),qr=(14,0,-30),t=(30,0,-42),yr=(-46,38),hl=(-.42,-.62,.88),zl=(.45,.25,.85),hr=(-.58,.02,.84)),
 ch(.48,q=(-.05,-.13,-.28),t=(31,0,-38),hl=(-.40,-.62,.84)),fim(.64)])
# 3: pula com os bracos cruzados no peito e abre as duas garras de uma vez
g3=quadro([(0,P0),
 ch(.13,q=(0,.10,-.36),qr=(22,0,0),t=(40,0,0),h=2,hl=(-.14,-.46,.94),hr=(.14,-.54,.98),zl=(.05,-.25,.97),zr=(-.05,-.25,.97),pl=(.9,-.1,-.3),pr=(-.9,-.1,-.3),om=10),
 ch(.23,q=(0,-.02,.04),qr=(2,0,0),t=(8,0,0),h=6,fl=(.20,-.26,.20),fr=(-.22,.16,.17),yl=(10,16),yr=(-20,34),hl=(-.20,-.56,1.48),hr=(.20,-.64,1.50)),
 ch(.30,q=(0,-.14,-.10),qr=(12,0,0),t=(22,0,0),fl=(.24,-.44,.02),fr=(-.25,.26,.0),yl=(12,0),yr=(-26,38),hl=(.04,-.82,1.24),hr=(-.04,-.84,1.28),zl=(-.10,-.05,.99),zr=(.10,-.05,.99),pl=(.95,.1,.1),pr=(-.95,.1,.1)),
 ch(.35,q=(0,-.18,-.26),qr=(18,0,0),t=(26,0,0),h=10,hl=(.46,-.76,.98),hr=(-.46,-.76,.98),zl=(-.45,-.35,.82),zr=(.45,-.35,.82)),
 ch(.42,q=(0,-.18,-.30),t=(24,0,0),hl=(.72,-.28,.84),hr=(-.72,-.28,.84),zl=(-.45,-.75,.48),zr=(.45,-.75,.48)),
 ch(.49,q=(0,-.16,-.29),hl=(.71,-.24,.82),hr=(-.71,-.24,.82)),fim(.64)])
# troca de forma: levanta das quatro patas
forma=quadro([ch(0,**{**P0,'q':(0,.10,-.42),'qr':(30,0,0),'t':(56,0,0),'h':0,'hl':(.26,-.62,.30),'hr':(-.26,-.62,.30),'zl':(-.95,-.3,.1),'zr':(.95,-.3,.1),'yl':(20,24),'yr':(-34,30)}),ch(.12,q=(0,.02,-.16),qr=(6,0,0),t=(0,0,0),h=20,hl=(.66,-.18,1.06),hr=(-.66,-.18,1.06),zl=(-.35,-.70,.60),zr=(.35,-.70,.60),yl=(20,0),om=10),ch(.19,t=(-4,0,0),h=22),fim(.30)])
# Toque da Lua: ergue a garra ao ceu, segura o luar e puxa para baixo
luar=quadro([(0,P0),
 ch(.12,q=(.03,.08,-.22),qr=(10,0,-12),t=(28,0,-16),h=12,hr=(-.34,-.44,.78),zr=(.9,-.4,.1),hl=(.44,-.50,.88)),
 ch(.21,q=(-.02,.0,-.04),qr=(-6,0,-8),t=(-16,0,-10),h=34,yw=0,yr=(-30,10),hr=(-.20,-.20,2.00),zr=(.80,.60,.05),pr=(-.95,-.2,-.2),hl=(.58,-.20,.92),zl=(-.5,-.75,.4)),
 ch(.255,q=(-.02,.01,-.03),t=(-19,0,-12),h=38,hr=(-.18,-.14,2.02)),
 ch(.31,q=(.0,-.12,-.20),qr=(14,0,14),t=(24,0,14),h=8,fl=(.24,-.40,0),yl=(12,0),yr=(-28,34),hr=(-.10,-.82,1.16),zr=(.97,.05,.20),pr=(-.95,.1,.0),hl=(.56,-.02,.88)),
 ch(.37,q=(.0,-.13,-.25),t=(34,0,18),hr=(-.06,-.76,.86)),ch(.45,t=(32,0,16),hr=(-.06,-.74,.90)),fim(.62)])
# Regeneracao: recolhe as garras ao peito e abre para a lua, palmas para cima
cura=quadro([(0,P0),ch(.13,q=(0,.06,-.30),qr=(18,0,0),t=(40,0,0),h=-14,hl=(.10,-.54,.92),hr=(-.10,-.56,.86),zl=(-.5,-.2,.85),zr=(.5,-.2,.85),pl=(.95,.1,-.2),pr=(-.95,.1,-.2)),ch(.18,t=(42,0,0),h=-16),
 ch(.27,q=(0,.0,-.06),qr=(-4,0,0),t=(-14,0,0),h=34,yl=(22,0),hl=(.56,-.34,1.34),hr=(-.56,-.34,1.34),zl=(.80,-.30,.40),zr=(-.80,-.30,.40),pl=(.5,.3,-.85),pr=(-.5,.3,-.85),om=8),ch(.36,t=(-17,0,0),h=37,hl=(.60,-.30,1.40),hr=(-.60,-.30,1.40)),fim(.50)])
def galope(t):
    """Passo da Fera: galope de quatro patas, maos juntas e depois pes juntos"""
    f=t/.36; p=TAU*f; s=S_(p); c=C_(p); a.mo('Idle_Loop',0); r.move((0,.10,-.38+.06*S_(p+.6))); r.gira('pelvis',gr('x',46+14*c))
    for l,g,d in(('l',1,0.),('r',-1,.45)):
        u=p+d; y=.16-.40*C_(u); z=max(0,S_(u))*.20; pe(l,(g*.20,y,z),g*14,float(np.clip(34-46*C_(u),0,70)),.15,.5)
    r.tronco(26-22*c,0,0,0)
    for l,g,d in(('l',1,.0),('r',-1,.40)):
        u=p+math.pi+d; y=-.52-.34*C_(u); z=.16+max(0,S_(u))*.24; leva(l,(g*.21,y-.02,z),un((-g*.95,-.25,.20)),(g*.9,.5,.3))
    ergue(6,1.); armas()
# Furia da Lua Cheia: encolhe, arqueia para tras e uiva
_furia=[(0,P0),ch(.15,q=(0,.10,-.40),qr=(24,0,0),t=(52,0,0),h=-24,hl=(.14,-.56,.72),hr=(-.14,-.52,.66),zl=(-.7,-.3,.6),zr=(.7,-.3,.6),om=12),ch(.20,t=(54,0,0),h=-26),
 ch(.34,q=(0,-.04,-.14),qr=(-10,0,0),t=(-30,0,0),h=52,fl=(.32,-.20,0),fr=(-.34,.12,0),yl=(28,0),yr=(-40,0),hl=(.66,.02,1.02),hr=(-.66,.02,1.02),zl=(-.30,-.90,.15),zr=(.30,-.90,.15),pl=(.6,.9,.2),pr=(-.6,.9,.2),om=14),
 ch(.50,t=(-36,0,0),h=60,hl=(.68,.08,1.02),hr=(-.68,.08,1.02)),ch(.78,t=(-34,0,0),h=57),fim(1.)]
def furia(t):
    v=.010*S_(t*72)*float(np.clip((t-.30)/.05,0,1)*np.clip((.84-t)/.1,0,1)); q=chaves(_furia,t); q['hl']=A(*q['hl'])+A(0,0,v); q['hr']=A(*q['hr'])-A(0,0,v); q['h']=q['h']+v*160; pose(q)
def rola(t): a.mo('Roll',tempo([(0,3),(.44,30)],t),1.); armas()
def cai(t): a.mo('Death01',min(57,t*38),.35); armas()
def sela(t):
    p=t/2.4*TAU; a.mo('Idle_Loop',t/2.4*60); pernas_sela(r,.32); r.tronco(20,0,0,0)
    for l,g in(('l',1),('r',-1)): leva(l,r.p('spine_03')+A(g*.15,-.44,-.34+.006*S_(p)),un((-g*.85,-.35,.4)),(g*.95,.3,-.2))
    ergue(8,1.); armas()
def senta(t): a.mo('Sitting_Idle_Loop',t/2.4*40); armas()
if __name__=='__main__':
    a.clipe('parado',parado,2.4,1); a.fps=40; clipe('correr',correr,.62,1); a.fps=60
    for n,f,d in(('g1',g1,.64),('g2',g2,.64),('g3',g3,.64),('h2',forma,.30),('h3',luar,.62),('h4',cura,.50)): clipe(n,f,d)
    clipe('h5',galope,.36,1); clipe('h6',furia,1.); clipe('rola',rola,.44); a.fps=30; clipe('cai',cai,1.5); clipe('sela',sela,2.4,1); clipe('senta',senta,2.4,1)
    print('quadros, bytes',a.grava(heroi.M_+'fenric.p3'))
