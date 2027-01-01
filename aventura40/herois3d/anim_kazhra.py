"""Kazhra: garras nas duas maos, postura baixa de felina. ANH: h2 .62/.26, h3 .70/.24, h4 .54/.28, h5 corre (laco), h6 1.0/.34"""
import sys; from acao import *; import kazhra,heroi
r=Rig(kazhra.RACA); D_=moles(r.J,saia=.36,capa=1.05); hd=r.J['head'][2]; k_=r.B['cab']
# rabo de cavalo alto: arco no no, depois duas quedas em corrente
D_['cab1']=dict(pai='head',p=(0,.10*k_,hd+.245*k_),d=un((0,.85,.35)),L=.13,k=150,am=11,cai=.08,lim=24)
D_['cab2']=dict(pai='cab1',p=(0,.19*k_,hd+.20*k_),d=A(0,0,-1),L=.26,k=70,am=7.5,cai=.30,lim=34)
D_['cab3']=dict(pai='cab2',p=(0,.20*k_,hd-.06*k_),d=A(0,0,-1),L=.28,k=48,am=6,cai=.25,lim=34)
for n,c,l in(('capa1',.16,20),('capa2',.34,26),('capa3',.34,26),('tbt1',.25,30)): D_[n].update(cai=c,lim=l)
a=Acao(r,D_,heroi.OSSOS); S_=math.sin; C_=math.cos; M_=np.diag([-1.,1.,1.])
def espelha():
    """troca direita por esquerda"""
    t=lambda b:b[:-1]+('r' if b[-1]=='l' else 'l') if b.endswith(('_l','_r')) else b; r.T={b:(M_@r.T[t(b)][0]@M_,M_@r.T[t(b)][1]) for b in r.T}
def armas(): r.arma('arma','r'); r.arma('arma_l','l')
def olha(g=9): r.gira('head',gr('x',-g))
def ergue(al=-8,w=.9):
    """cabeca volta a olhar para a frente (-y), por mais que o tronco dobre; al = graus acima do horizonte"""
    f=r.T['head'][0]@A(0,-1,0); q=un((f[0]*.25,-1,S_(rad(-al))*1.)); v=rot(f,q); ax=A(v[2,1]-v[1,2],v[0,2]-v[2,0],v[1,0]-v[0,1]); an=math.acos(np.clip((np.trace(v)-1)/2,-1,1)); 
    if an<1e-4: return
    an=min(an,rad(75))*w; r.gira('neck_01',eixo(ax,an*.45)); r.gira('head',eixo(ax,an*.55))
def leva(l,c,z,po=None):
    """mao ao alvo partindo sempre do braco estendido para a frente: o giro do braco nunca estala"""
    g=1 if l=='l' else -1; R3=r.T['spine_03'][0]
    for b,R in(('upperarm_'+l,R3@gr('z',-75*g)),('lowerarm_'+l,R3@gr('z',-85*g)),('hand_'+l,R3@gr('z',-85*g))): r.gira(b,R@r.T[b][0].T)
    r.mao(l,c,z,po=po)
# ---- pose montada a mao: quadril, tronco, pes e garras por chaves
P0=dict(q=(0,.03,-.13),qr=(6,0,-16),t=(18,0,8),h=10,fl=(.20,-.17,0),fr=(-.20,.19,0),yl=(14,0),yr=(-38,0),hl=(.27,-.46,.0),hr=(-.32,-.38,-.04),zl=(-.85,-.20,.45),zr=(.85,-.20,.45),f=0,po=(.75,.45,-.75))
def pose(q):
    a.mo('Idle_Loop',q['f']); r.move(q['q']); r.gira('pelvis',gr('z',q['qr'][2])@gr('x',q['qr'][0])@gr('y',q['qr'][1]))
    for l in 'lr':
        yw,pt=q['y'+l]; al=A(*q['f'+l])+A(0,0,.104+S_(rad(max(pt,0)))*.15); R=gr('z',yw)@gr('x',pt); d=R@A(0,-1,0); r.perna(l,al,R,un(A(d[0],d[1],0)+A(.22 if l=='l' else -.22,-.15,.10))); r.gira('ball_'+l,gr('z',yw)@gr('x',-max(pt,0))@gr('z',-yw))
    r.tronco(*q['t'],.5)
    for l,g in(('l',1),('r',-1)): leva(l,r.peito(q['h'+l]),r.dpeito(q['z'+l]),po=r.dpeito(A(*q['po'])*A(g,1,1)))
    ergue(q['h']); armas()
def quadros(tab):
    def f(t): pose(chaves(tab,t))
    return f
def macio(L,laco,w=3):
    """punho sem estalo: a virada da mao em relacao ao antebraco e espalhada por alguns quadros; a garra acompanha"""
    n=len(L); g=np.exp(-.5*(np.arange(-w,w+1)/(w*.55))**2); g/=g.sum()
    for l,o in(('l','arma_l'),('r','arma')):
        J=r.J['hand_'+l]; Q=[m['lowerarm_'+l][:3,:3].T@m['hand_'+l][:3,:3] for m in L]
        for i,m in enumerate(L):
            S=sum(g[k+w]*Q[(i+k)%n if laco else min(max(i+k,0),n-1)] for k in range(-w,w+1)); U,_,V=np.linalg.svd(S); R=m['lowerarm_'+l][:3,:3]@U@np.diag([1,1,np.linalg.det(U@V)])@V; p=(m['hand_'+l]@np.r_[J,1])[:3]; H=np.eye(4); H[:3,:3]=R; H[:3,3]=p-R@J; G=H@np.linalg.inv(m['hand_'+l]); m['hand_'+l]=H; m[o]=G@m[o]
def clipe(n,f,d,laco=0):
    L=a.clipe(n,f,d,laco); macio(L,laco)
def parado(t):
    p=t/2.4*TAU; q=dict(P0); s=S_(p); c=C_(p); q.update(f=0,q=(.022*s,.03,-.13-.013*C_(2*p)),t=(18+1.6*C_(2*p),0,8+3*s),hl=(.27+.012*s,-.46-.012*c,.0+.018*C_(2*p+.5)),hr=(-.32+.012*s,-.38+.012*c,-.04+.018*C_(2*p+.9)),h=10+2*c); pose(q)
def correr(t):
    """corrida baixa e comprida, garras para tras"""
    f=t/.62; a.mo('Sprint_Loop',f*16); r.tronco(14,0,0,.4); ergue(10); armas()
def captura(ac,tab,fica=.85,esp=0,h=6,mov=None,w=.9):
    def f(t):
        a.mo(ac,tempo(tab,t),fica)
        if esp: espelha()
        a.chao(); mov and mov(t); ergue(h,w); armas()
    return f
g1=captura('Zombie_Scratch',[(0,6),(.13,10.5),(.24,14.2),(.31,16.6),(.36,19),(.46,22.5),(.64,28)])
g2=captura('Zombie_Scratch',[(0,6),(.13,10.5),(.24,14.2),(.31,16.6),(.36,19),(.46,22.5),(.64,28)],esp=1)
def dupla(t):
    """bote: as duas garras sobem por cima da cabeca e rasgam para baixo"""
    o=dict(po=(.95,.3,-.25))
    q=chaves([(0,P0),(.11,dict(q=(0,.09,-.24),qr=(8,0,0),t=(14,0,0),hl=(.34,-.20,.10),hr=(-.34,-.20,.10),zl=(-.9,-.3,.3),zr=(.9,-.3,.3),yr=(-34,16),**o)),(.21,dict(q=(0,-.02,.05),qr=(-10,0,0),t=(-20,0,0),h=4,fl=(.16,-.26,.15),fr=(-.18,.24,.14),yl=(8,14),yr=(-20,40),hl=(.22,-.16,.47),hr=(-.22,-.16,.47),zl=(-.95,-.3,.0),zr=(.95,-.3,.0))),(.33,dict(q=(0,-.16,-.29),qr=(20,0,0),t=(28,0,0),h=6,fl=(.19,-.46,0),fr=(-.20,.34,0),yl=(8,0),yr=(-18,46),hl=(.16,-.58,.12),hr=(-.16,-.58,.12),zl=(-.9,.1,.4),zr=(.9,.1,.4))),(.42,dict(q=(0,-.16,-.32),t=(33,0,0),hl=(.20,-.52,-.08),hr=(-.20,-.52,-.08))),(.64,P0)],t); pose(q)
def raio(t):
    """arremessa o relampago: a garra direita carrega atras, o corpo destorce e estica para a frente"""
    q=chaves([(0,P0),(.15,dict(q=(-.04,.14,-.17),qr=(-4,0,-34),t=(-6,0,-34),fl=(.17,-.24,.03),yl=(6,-12),hr=(-.40,-.02,.26),zr=(.85,-.45,.1),po=(.9,.4,-.3),hl=(.14,-.50,.06),zl=(-.9,0,.4))),(.24,dict(q=(.0,.02,-.17),qr=(6,0,-8),t=(10,0,-4),fl=(.17,-.38,0),yl=(4,0),hr=(-.30,-.28,.24),zr=(.95,-.1,.2))),(.30,dict(q=(.03,-.12,-.19),qr=(12,0,22),t=(20,0,26),yr=(-20,34),hr=(-.10,-.58,.16),zr=(.95,.2,.2),hl=(.34,-.24,-.22),zl=(-.8,-.3,.5))),(.40,dict(q=(.03,-.13,-.20),t=(22,0,28),hr=(-.08,-.60,.10))),(.64,{**P0,'yr':(-38,0)})],t); pose(q)
def totem(t):
    """ergue o totem com as duas maos e crava no chao, dobrando o corpo inteiro"""
    q=chaves([(0,P0),(.12,dict(q=(0,.06,-.02),qr=(-8,0,0),t=(-16,0,0),h=24,fl=(.22,-.14,0),fr=(-.22,.10,0),yl=(18,6),yr=(-22,10),hl=(.10,-.24,.44),hr=(-.10,-.24,.44),zl=(-.95,-.1,.1),zr=(.95,-.1,.1),po=(.95,.3,-.15))),(.18,dict(q=(0,.03,.0),t=(-18,0,0))),(.26,dict(q=(0,.06,-.40),qr=(26,0,0),t=(40,0,0),h=-6,fl=(.25,-.20,0),yl=(24,0),yr=(-34,30),hl=(.10,-.56,.06),hr=(-.10,-.56,.06),zl=(-.95,-.1,.25),zr=(.95,-.1,.25))),(.31,dict(q=(0,.06,-.37))),(.42,dict(q=(0,.06,-.39),h=4)),(.62,P0)],t); pose(q)
def tempestade(t):
    """agacha juntando o raio e abre os bracos para o ceu"""
    q=chaves([(0,P0),(.12,dict(q=(0,.05,-.27),qr=(16,0,0),t=(28,0,0),h=-10,hl=(.17,-.42,-.20),hr=(-.17,-.42,-.20),zl=(-.8,-.3,.5),zr=(.8,-.3,.5))),(.24,dict(q=(0,-.01,-.02),qr=(-8,0,0),t=(-22,0,0),h=34,yl=(16,8),yr=(-34,16),hl=(.34,-.12,.50),hr=(-.34,-.12,.50),zl=(-.9,-.4,.0),zr=(.9,-.4,.0),po=(.95,.3,-.3))),(.34,dict(q=(0,-.01,.0),t=(-25,0,0),h=38,hl=(.36,-.08,.52),hr=(-.36,-.08,.52))),(.50,dict(t=(-22,0,0),h=32)),(.70,P0)],t); pose(q)
def escudo(t):
    """fecha as garras em X no peito e abre de uma vez"""
    q=chaves([(0,P0),(.13,dict(q=(0,.04,-.22),qr=(10,0,0),t=(26,0,0),h=-4,hl=(-.12,-.33,.06),hr=(.12,-.40,.06),zl=(-.15,-.35,.92),zr=(.15,-.35,.92))),(.20,dict(q=(0,.04,-.24),t=(29,0,0),h=-8)),(.28,dict(q=(0,.0,-.10),qr=(-4,0,0),t=(-10,0,0),h=16,hl=(.52,-.22,-.10),hr=(-.52,-.22,-.10),zl=(-.1,-.6,.8),zr=(.1,-.6,.8))),(.38,dict(t=(-12,0,0),hl=(.55,-.18,-.08),hr=(-.55,-.18,-.08))),(.54,P0)],t); pose(q)
def lobo(t):
    """corre como fera: tronco deitado, bracos puxando o chao um depois do outro"""
    f=t/.40; a.mo('Sprint_Loop',f*16); r.tronco(44,0,0,.2); 
    for l,g,fa in(('l',1,0.),('r',-1,.5)):
        p=TAU*(f+fa); c=C_(p); s=S_(p); leva(l,r.p('spine_03')+A(g*.24,-.30-.30*c,-.52+.20*max(s,0)),un((-g*.8,-.3,.5)))
    a.chao(.03*abs(S_(TAU*f))); ergue(14,1.); armas()
def furia(t):
    """recolhe, abre os bracos e grita aos ancestrais"""
    v=.012*S_(t*70)*float(np.clip((t-.30)/.05,0,1)*np.clip((.80-t)/.1,0,1))
    q=chaves([(0,P0),(.18,dict(q=(0,.06,-.30),qr=(18,0,0),t=(34,0,0),h=-16,hl=(.06,-.34,-.06),hr=(-.06,-.40,-.10),zl=(-.6,-.3,.75),zr=(.6,-.3,.75))),(.34,dict(q=(0,-.02,-.12),qr=(-8,0,0),t=(-26,0,0),h=30,fl=(.27,-.14,0),fr=(-.27,.12,0),yl=(26,0),yr=(-40,0),hl=(.56,-.10,.16),hr=(-.56,-.10,.16),zl=(-.35,-.45,.8),zr=(.35,-.45,.8))),(.50,dict(t=(-30,0,0),h=36,hl=(.58,-.04,.20),hr=(-.58,-.04,.20))),(.74,dict(t=(-27,0,0),h=32)),(1.0,P0)],t); q['hl']=A(*q['hl'])+A(0,0,v); q['hr']=A(*q['hr'])-A(0,0,v); pose(q)
def rola(t): a.mo('Roll',tempo([(0,3),(.44,30)],t),1.); armas()
def cai(t): a.mo('Death01',min(57,t*38),.35); armas()
def sela(t):
    a.mo('Idle_Loop',t/2.4*60); pernas_sela(r); r.tronco(8)
    for l,g in(('l',1),('r',-1)): r.mao(l,r.peito((g*.12,-.40,-.20)),r.dpeito((-g*.85,-.1,.5)))
    olha(6); armas()
def senta(t):
    a.mo('Sitting_Idle_Loop',t/2.4*40); armas()
a.clipe('parado',parado,2.4,1); a.fps=48; clipe('correr',correr,.62,1)
for n,f,d in(('g1',g1,.64),('g2',g2,.64),('g3',dupla,.64),('m1',raio,.64),('h2',totem,.62),('h3',tempestade,.70),('h4',escudo,.54)): a.fps=60; clipe(n,f,d)
clipe('h5',lobo,.40,1); clipe('h6',furia,1.); clipe('rola',rola,.44); a.fps=30; clipe('cai',cai,1.5); clipe('sela',sela,2.4,1); clipe('senta',senta,2.4,1)
print('quadros, bytes',a.grava(heroi.M_+'kazhra.p3'))
