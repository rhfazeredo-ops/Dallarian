"""Lyandra: espada na direita, escudo no braco esquerdo. Tabela do jogo ANH: h2 .56/.20, h3 .62/.30, h4 .72/.27, h5 carga (laco), h6 1.0/.32; m1 .64/.33
 Pose por chaves no espaco do peito (como no modelo antigo aprovado): quadril, giro do quadril e do peito, pes presos no chao, mao da espada, mao do escudo."""
import sys; from acao import *; import lyandra,heroi
r=Rig(lyandra.RACA); a=Acao(r,moles(r.J,saia=.62,capa=1.0,cab=.42,tra=.26),heroi.OSSOS); S_,C_=math.sin,math.cos
for n,k in(('sol1',dict(k=95,am=11,cai=.35,lim=26)),('sol2',dict(k=70,am=9,cai=.3,lim=26))): a.defs[n].update(k)
def armas(): r.arma('arma','r'); r.arma('arma_l','l')
def espada(m,z,po=None): r.mao('r',r.peito(m),r.dpeito(z),po=None if po is None else r.dpeito(po)); r.arma('arma','r')
def escudo(m,z=(0,0,1),po=(.9,.25,-.5),n=None):
    """mao do escudo no espaco do peito; n = para onde a frente do escudo olha, no MUNDO (o escudo gira na pega, o antebraco fica atras dele)"""
    r.mao('l',r.peito(m),r.dpeito(z),po=r.dpeito(po)); r.arma('arma_l','l')
    if n is not None: M,c=r.ex['arma_l']; y=un(n); zz=M[:,2]; zz=un(zz-y*(zz@y)); r.ex['arma_l']=(np.stack([np.cross(y,zz),y,zz],1),c)
P0=dict(q=(0,0,-.035),gq=-16,gp=-14,inc=4,lado=0,pe=(.035,-.10,0),pd=(-.045,.12,0),ce=0,cd=6,ve=6,vd=-34,hx=-12,hz=12,m=(-.300,-.235,-.235),z=(-.42,-.72,.50),pu=(.110,-.325,-.135),zu=(.06,-.04,1),eu=(.9,.35,-.45),n=(.34,-.94,.10))
def chave(q,resp=0.):
    """monta a pose; resp 0..1 = ciclo da respiracao"""
    b=S_(resp*TAU); a.mo('Idle_Loop',0); R0=r.T['foot_l'][0].copy(); F={}
    for l,n,c,v,s in(('l','pe','ce','ve',1),('r','pd','cd','vd',-1)):
        y=q[v]; h=q[c]; p=A(*q[n])+A(s*.115,.0,.104); R=gr('z',y)@gr('x',h); e=gr('z',y)@(gr('x',h)@A(0,.15,.08)-A(0,.15,.08)); F[l]=(p+e*A(1,1,1)+A(0,0,0),R)   # gira na ponta do pe
    pv=r.p('pelvis'); alvo=A(q['q'][0],q['q'][1]+.02,pv[2]+q['q'][2]-.005*b); r.move(alvo-pv); r.gira('pelvis',gr('z',q['gq']))
    for l in 'lr': r.perna(l,F[l][0],F[l][1])
    r.tronco(q['inc']+.8*b,q['lado'],q['gp']-q['gq'],.5); r.gira('head',gr('x',q['hx']-.5*b)@gr('z',q['hz']))
    espada(A(*q['m'])+A(0,0,.006*b),q['z']); escudo(A(*q['pu'])+A(0,0,.005*b),q['zu'],q['eu'],q['n'])
def golpe(tab): 
    T=[(t,{**(P0 if i==0 else {}),**d}) for i,(t,d) in enumerate(tab)]; return lambda t:chave(chaves(T,t))
def parado(t): chave(P0,t/2.4)
def correr(t):
    u=t/.62; q=S_(u*TAU); a.mo('Jog_Fwd_Loop',u*23); r.tronco(5,0,4*q,1.1); espada((-.290,-.110-.11*q,-.235+.02*q),(-.50,-.62,.34+.10*q)); escudo((.120,-.315+.03*q,-.120),(.05,-.05,1),(.9,.3,-.4),(.36,-.93,.10)); r.gira('head',gr('x',-9))
def captura(ac,tab,fica=.8,esc=((0,dict(pu=P0['pu'],zu=P0['zu'],k=1)),)):
    def f(t):
        a.mo(ac,tempo(tab,t),fica); a.chao(); r.arma('arma','r'); q=chaves(list(esc)+[(9,{})],t); T0=r.copia(); escudo(q['pu'],q['zu'],n=q['n']); 
        if q['k']<.999: T1=r.copia(); r.T=T0; r.mistura(T1,lambda b:q['k'] if b in('clavicle_l','upperarm_l','lowerarm_l','hand_l') else 0.); r.arma('arma_l','l')
        r.gira('head',gr('x',-6))
    return f
LADO=dict(pu=(.180,-.285,-.110),eu=(.8,.5,-.3),n=(.45,-.89,.06)); FORA=dict(pu=(.300,-.150,-.080),eu=(.6,.8,-.2),n=(.72,-.69,.08))
# 1: corte de fora para dentro; 2: volta de dentro para fora; 3: de cima para baixo com passo
g1=golpe([(0,{}),(.13,dict(q=(-.03,.05,-.06),gq=-34,gp=-58,inc=2,pe=(.035,-.13,.03),m=(-.40,.02,.13),z=(-.50,.60,.62),pu=(.10,-.31,-.02),hz=34)),(.21,dict(gq=-37,gp=-62,m=(-.39,.05,.15),z=(-.42,.68,.60),pe=(.035,-.20,.04))),
 (.28,dict(q=(.01,-.06,-.08),gq=-8,gp=-14,inc=8,pe=(.04,-.26,0),cd=18,m=(-.38,-.28,.08),z=(-.90,-.38,.22),hz=8,**LADO)),(.33,dict(q=(.02,-.10,-.09),gq=12,gp=20,inc=10,cd=30,m=(-.12,-.45,.03),z=(-.12,-.98,.10),hz=-10,**FORA)),(.40,dict(q=(.03,-.11,-.09),gq=22,gp=42,cd=34,m=(.05,-.41,-.02),z=(.74,-.66,.02),hz=-26)),(.48,dict(gq=23,gp=45,m=(.07,-.40,-.03),z=(.80,-.60,.0))),(.64,dict(q=(.01,-.05,-.06),gq=6,gp=10,cd=16,m=(-.02,-.38,-.10),z=(.55,-.70,.30),hz=-4,**LADO))])
g2=golpe([(0,dict(gq=10,gp=20,pe=(.035,-.18,0),m=(.02,-.38,-.08),z=(.60,-.66,.25),hz=-10)),(.13,dict(q=(.02,-.02,-.08),gq=26,gp=56,inc=8,cd=24,m=(.12,-.34,.06),z=(.72,.10,.62),pu=(.28,-.17,-.08),eu=(.6,.8,-.2),n=(.75,-.66,.08),hz=-36)),(.21,dict(gq=29,gp=61,m=(.13,-.32,.08),z=(.68,.25,.66))),
 (.28,dict(q=(.0,-.08,-.09),gq=8,gp=18,inc=9,pd=(-.10,.02,0),cd=10,m=(-.02,-.45,.06),z=(.62,-.76,.14),hz=-8,**LADO)),(.33,dict(q=(-.02,-.11,-.09),gq=-10,gp=-14,inc=10,pd=(-.13,-.04,0),cd=4,m=(-.26,-.45,.02),z=(-.20,-.97,.06),hz=8,pu=(.12,-.29,-.09),n=(.36,-.93,.08))),(.41,dict(q=(-.03,-.11,-.08),gq=-22,gp=-42,inc=7,m=(-.45,-.22,-.02),z=(-.94,-.32,.0),hz=28)),(.48,dict(gq=-23,gp=-45,m=(-.46,-.18,-.02),z=(-.97,-.22,.04))),(.64,dict(q=(-.01,-.04,-.05),gq=-18,gp=-24,inc=4,pd=(-.07,.08,0),m=(-.36,-.22,-.16),z=(-.60,-.62,.40),hz=14,**{k:P0[k] for k in('pu','eu','n')}))])
g3=golpe([(0,{}),(.13,dict(q=(-.01,.05,-.02),gq=-22,gp=-34,inc=-8,pe=(.035,-.14,.06),m=(-.28,-.16,.40),z=(-.24,.30,.90),pu=(.14,-.31,.0),hz=20,hx=-4)),(.21,dict(q=(-.01,.06,.0),gq=-24,gp=-38,inc=-15,pe=(.035,-.24,.09),m=(-.24,-.02,.50),z=(-.20,.72,.62))),
 (.28,dict(q=(.0,-.06,-.07),gq=-4,gp=-6,inc=8,pe=(.04,-.34,.01),cd=22,m=(-.18,-.34,.34),z=(-.10,-.62,.78),hz=4,hx=-10,**LADO)),(.33,dict(q=(.01,-.14,-.14),gq=8,gp=12,inc=22,pe=(.04,-.36,0),cd=38,m=(-.08,-.46,-.02),z=(.0,-.95,-.26),hz=-6,hx=-16)),(.37,dict(q=(.01,-.14,-.145),inc=24,m=(-.07,-.45,-.08),z=(.02,-.90,-.40))),(.48,dict(inc=23,m=(-.07,-.45,-.06),z=(.02,-.92,-.36))),(.64,dict(q=(0,-.06,-.07),gq=-6,gp=-6,inc=9,pe=(.035,-.24,0),cd=16,m=(-.22,-.34,-.16),z=(-.22,-.90,.20),hz=4,hx=-9,**{k:P0[k] for k in('pu','eu','n')}))])
# Corte Divino: giro largo do corpo inteiro, lamina na horizontal, sai a lamina de luz
m1=golpe([(0,{}),(.11,dict(q=(-.04,.07,-.10),gq=-44,gp=-78,inc=8,pe=(.05,-.12,.02),m=(-.36,.04,-.06),z=(-.35,.86,-.20),pu=(.06,-.32,.02),hz=50)),(.22,dict(q=(-.04,.07,-.09),gq=-48,gp=-88,inc=4,pe=(.06,-.24,.05),m=(-.38,.10,.06),z=(-.20,.95,.10),hz=56)),
 (.28,dict(q=(.0,-.07,-.12),gq=-8,gp=-14,inc=10,pe=(.07,-.36,0),cd=24,m=(-.40,-.30,.02),z=(-.95,-.30,.06),hz=8,**LADO)),(.33,dict(q=(.02,-.13,-.13),gq=16,gp=28,inc=12,cd=36,m=(-.14,-.48,.0),z=(-.22,-.97,.06),hz=-14,pu=(.34,-.10,-.06),eu=(.4,.9,-.1),n=(.80,-.60,.1))),(.40,dict(q=(.04,-.13,-.12),gq=32,gp=66,inc=8,cd=44,m=(.04,-.44,.04),z=(.82,-.55,.16),hz=-44,pu=(.36,-.02,-.05),n=(.96,-.26,.1))),(.50,dict(gq=34,gp=70,m=(.06,-.42,.06),z=(.88,-.42,.22))),(.64,dict(q=(.01,-.06,-.06),gq=8,gp=12,inc=5,cd=20,pe=(.04,-.20,0),m=(-.08,-.38,-.08),z=(.30,-.80,.35),hz=-4,**LADO))])
# Escudo Divino: ergue o escudo a frente, corpo atras dele
h2=golpe([(0,{}),(.08,dict(q=(0,.03,-.10),gq=-20,gp=-20,inc=12,m=(-.32,-.10,-.24),z=(-.50,-.20,.80),pu=(.13,-.27,-.20),hx=-4)),(.20,dict(q=(0,-.05,-.03),gq=-10,gp=-6,inc=-4,pe=(.05,-.20,0),cd=16,m=(-.44,.02,-.10),z=(-.72,.30,.62),pu=(.02,-.34,.20),zu=(.0,-.22,1),eu=(1.,-.1,-.25),n=(.10,-.92,.36),hx=-16,hz=4)),(.28,dict(pu=(.03,-.33,.25),inc=-3)),(.40,dict(pu=(.03,-.33,.24),inc=-2)),(.56,P0)])
# Voo da Fenix: junta o escudo no quadril direito e lanca para a frente, braco aberto
h3=golpe([(0,{}),(.11,dict(q=(-.02,.05,-.09),gq=-38,gp=-64,inc=12,pu=(-.16,-.28,-.06),zu=(.25,-.1,1),eu=(.5,-.7,-.4),n=(-.50,-.85,.15),m=(-.38,.04,-.18),z=(-.55,.45,.55),hz=44)),(.20,dict(gq=-42,gp=-72,pu=(-.22,-.26,-.06),pe=(.05,-.22,.04))),(.30,dict(q=(.02,-.12,-.10),gq=14,gp=30,inc=12,pe=(.06,-.34,0),cd=34,pu=(.16,-.54,.12),zu=(-.35,-.20,.90),eu=(.9,.2,-.5),n=(.10,-.97,.20),m=(-.46,.08,-.10),z=(-.70,.60,.30),hz=-14)),(.38,dict(gq=20,gp=44,pu=(.32,-.48,.12),zu=(-.38,-.20,.90),hz=-24)),(.47,dict(gq=18,gp=38,pu=(.30,-.46,.08))),(.62,{k:v for k,v in P0.items()})])
# Voto Solar: ergue e crava a espada no chao, joelho dobrado, escudo ao lado
h4=golpe([(0,{}),(.12,dict(q=(0,.02,.005),gq=-8,gp=-10,inc=-12,m=(-.16,-.28,.46),z=(-.05,.30,-.95),pu=(.27,-.16,-.10),eu=(.7,.7,-.3),n=(.62,-.78,.06),hx=-16,hz=6)),(.19,dict(q=(0,.0,.01),inc=-14,m=(-.14,-.28,.50),z=(.0,.22,-.97))),(.27,dict(q=(0,-.04,-.34),gq=-2,gp=-2,inc=20,pe=(.05,-.28,0),pd=(-.06,.26,0),cd=52,m=(-.05,-.42,.14),z=(.02,-.20,-.98),pu=(.30,-.17,-.10),zu=(.06,-.10,1),eu=(.6,.8,-.2),n=(.58,-.81,.05),hx=-10,hz=0)),(.32,dict(q=(0,-.04,-.355),m=(-.05,-.42,.11))),(.52,dict(q=(0,-.04,-.345),inc=15,hx=-18)),(.72,dict(q=(0,-.01,-.08),gq=-12,gp=-12,inc=5,pe=(.035,-.14,0),pd=(-.045,.14,0),cd=14,m=(-.26,-.30,-.18),z=(-.30,-.70,.30),hx=-9,hz=10,**{k:P0[k] for k in('pu','zu','eu','n')}))])
def carga(t):
    u=t/.46; q=S_(u*TAU); a.mo('Sprint_Loop',u*(len(MOV['Sprint_Loop'])-1)); r.tronco(12,0,10+3*q,1.2); escudo((.010,-.330,.03+.012*S_(2*u*TAU)),(.0,-.30,1),(1.,.0,-.3),(.12,-.97,.22)); espada((-.36,.08+.04*q,-.20),(-.42,.62,.34)); r.gira('head',gr('x',-10))
# Renascer: encolhe, estoura para cima com a espada no ceu e os bracos abertos
h6=golpe([(0,{}),(.14,dict(q=(0,-.02,-.24),gq=-6,gp=-8,inc=30,pe=(.04,-.16,0),pd=(-.05,.16,0),cd=30,m=(-.10,-.36,-.16),z=(.10,-.55,-.80),pu=(.03,-.33,-.06),n=(.2,-.97,-.1),hx=10,hz=4)),(.24,dict(q=(0,-.01,-.06),inc=2,m=(-.24,-.30,.30),z=(-.10,-.20,.97),pu=(.26,-.30,.05))),(.32,dict(q=(0,.03,.015),gq=-2,gp=-2,inc=-17,cd=34,ce=10,m=(-.22,-.10,.62),z=(-.12,-.04,.99),pu=(.47,-.14,.16),zu=(-.20,-.05,.97),eu=(.3,.9,-.3),n=(.62,-.76,.20),hx=-22,hz=0)),(.42,dict(q=(0,.03,.02),inc=-20,m=(-.22,-.07,.64),z=(-.14,.02,.99),pu=(.49,-.10,.20))),(.72,dict(q=(0,.025,.01),inc=-17,cd=28,ce=6,m=(-.22,-.08,.63),pu=(.48,-.11,.18))),(1.0,P0)])
def rola(t): a.mo('Roll',tempo([(0,3),(.44,30)],t),1.); armas()
def bainha():
    """espada guardada no quadril esquerdo, apontando para tras"""
    R,t=r.T['pelvis']; J=r.J['pelvis']; z=un(A(.10,.86,-.42)); x=un(np.cross(A(1,0,0),z)); D=np.stack([x,np.cross(z,x),z],1); r.ex['arma']=(R@D,R@(J+A(.205,-.135,.100))+t)
def sela(t):
    b=S_(t/2.4*TAU); a.mo('Idle_Loop',t/2.4*60); pernas_sela(r); r.tronco(4); r.mao('r',r.peito((-.05,-.40,-.22)),r.dpeito((-.1,-.3,.9))); escudo((.22,-.30,-.20+.004*b),(.0,-.10,1),(.8,.5,-.5),(.90,-.42,.06)); bainha(); r.gira('head',gr('x',-12))
def senta(t): a.mo('Sitting_Idle_Loop',t/2.4*40); r.arma('arma','r'); escudo((.25,-.24,-.22),(.05,-.1,1),(.8,.5,-.5),(.80,-.60,.06)); bainha()
def cai(t): a.mo('Death01',min(57,t*38),.35); armas()
if __name__=='__main__':
    for n,f,d,l in(('parado',parado,2.4,1),('correr',correr,.62,1),('g1',g1,.64,0),('g2',g2,.64,0),('g3',g3,.64,0),('m1',m1,.64,0),('h2',h2,.56,0),('h3',h3,.62,0),('h4',h4,.72,0),('h5',carga,.46,1),('h6',h6,1.0,0),('rola',rola,.44,0),('cai',cai,1.5,0),('sela',sela,2.4,1),('senta',senta,2.4,1)): a.clipe(n,f,d,l)
    print('quadros, bytes',a.grava(heroi.M_+'lyandra.p3'))
