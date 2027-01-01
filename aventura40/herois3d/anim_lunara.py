"""Lunara: leve e flutuante; o cajado na direita e extensao do corpo, a mao esquerda aberta puxa a mata. ANH: h2 cura .56/.20, h3 raizes .68/.31, h4 casca .54/.28, h5 passo do cervo .36/0, h6 lua cheia 1.0/.32; m1 brotar .64/.30
 Pose por chaves: pes presos no chao, maos no espaco do peito, direcao do cajado no MUNDO (aponta sempre para onde ela olha)."""
import sys; from acao import *; import lunara,heroi
r=Rig(lunara.RACA); D_=moles(r.J,saia=.60,capa=1.15,cab=.42,tra=.42); hd=r.J['head'][2]; k_=r.B['cab']; S_,C_=math.sin,math.cos; PAU=1.13   # do punho a ponta de baixo
for n,q in (('sol1',dict(k=80,am=9.5,cai=.40,lim=30)),('sol2',dict(k=52,am=7,cai=.36,lim=32)),('tra_l',dict(cai=.30,lim=24,k=85)),('tra_r',dict(cai=.30,lim=24,k=85)),('capa1',dict(cai=.80,lim=26,k=90)),('capa2',dict(cai=.75,lim=18)),('capa3',dict(cai=.55,lim=18))): D_[n].update(q)
D_['cab1']=dict(pai='head',p=(0,.10*k_,hd+.245*k_),d=un((0,.85,.35)),L=.13,k=150,am=11,cai=.08,lim=24)
D_['cab2']=dict(pai='cab1',p=(0,.19*k_,hd+.20*k_),d=A(0,0,-1),L=.28,k=66,am=7.5,cai=.30,lim=32)
D_['cab3']=dict(pai='cab2',p=(0,.20*k_,hd-.08*k_),d=A(0,0,-1),L=.34,k=44,am=6,cai=.25,lim=34)
for n,c in (('tab1',.92),('tab2',.9),('tbt1',.8),('tbt2',.8),('saiaF',.75),('saiaT',.7),('saiaE',.65),('saiaD',.65)): D_[n]['cai']=c
a=Acao(r,D_,heroi.OSSOS)
def cajado(c,z,desl=0.,k=0.,po=None,mundo=0):
    """mao direita em c (peito), haste na direcao z (mundo). desl = quanto a haste escorrega para cima na mao; k=1 apoia a ponta no chao"""
    z=un(z); r.mao('r',A(*c) if mundo else r.peito(c),z,po=r.dpeito((-.75,.45,-.75) if po is None else po)); r.arma('arma','r'); M,p=r.ex['arma']; y=un(np.cross(z,un(A(1,0,0)-z*z[0]))); x=np.cross(y,z); d=(.006-p[2])/max(z[2],.3)+PAU; desl=max(desl,d) if z[2]>.3 else desl; r.ex['arma']=(np.stack([x,y,z],1),p+z*(desl*(1-k)+d*k))   # a cabeca do cajado fica sempre de face
def esquerda(c,dd,n,po=None): r.mao('l',r.peito(c),palma=(r.dpeito(dd),r.dpeito(n)),po=r.dpeito((.75,.45,-.75) if po is None else po))
P0=dict(q=(.012,.0,.006),gq=-10,gp=-8,ri=0,inc=-1,lado=0,pe=(.030,-.085,0),pd=(-.020,.065,0),ce=0,cd=0,ve=12,vd=-24,hx=-12,hz=8,ht=3,m=(-.345,-.250,-.255),z=(-.07,-.03,1),d=0,k=1,e=(.330,-.330,-.235),ed=(.45,-.88,.20),en=(-.12,-.18,1),po=(.75,.45,-.75))
def chave(q,t=0.,onda=0.):
    b=S_(onda*TAU); c=C_(onda*TAU); a.mo('Idle_Loop',0); F={}
    for l,n,cc,v,s in(('l','pe','ce','ve',1),('r','pd','cd','vd',-1)):
        R=gr('z',q[v])@gr('x',q[cc]); e=gr('z',q[v])@(gr('x',q[cc])@A(0,.15,.08)-A(0,.15,.08)); F[l]=(A(*q[n])+A(s*.115,0,.104)+e,R)
    pv=r.p('pelvis'); alvo=A(q['q'][0],q['q'][1]+.02,pv[2]+q['q'][2]-.006*b); r.move(alvo-pv); r.gira('pelvis',gr('z',q['gq'])@gr('y',q['ri']))
    for l in 'lr': r.perna(l,F[l][0],F[l][1]); cc=q['c'+('e' if l=='l' else 'd')]; cc>0 and q['p'+('e' if l=='l' else 'd')][2]<.05 and r.gira('ball_'+l,gr('z',q['v'+('e' if l=='l' else 'd')])@gr('x',-cc)@gr('z',-q['v'+('e' if l=='l' else 'd')]))
    r.tronco(q['inc']+1.*b,q['lado']-.6*c,q['gp']-q['gq'],.5); r.gira('head',gr('x',q['hx']-.8*b)@gr('z',q['hz'])@gr('y',q['ht']))
    cajado(A(*q['m'])+A(0,0,.006*b),q['z'],q['d'],q['k']); esquerda(A(*q['e'])+A(.010*c,0,.020*b),q['ed'],q['en'],q['po'])
def golpe(tab):
    T=[(t,{**(P0 if i==0 else {}),**d}) for i,(t,d) in enumerate(tab)]; return lambda t:chave(chaves(T,t))
V=lambda *k:{n:P0[n] for n in k}
MAO_F=dict(ed=(.05,-.35,.95),en=(0,-1,-.25))   # palma para a frente
def parado(t): chave(P0,t,t/2.4)
def correr(t):
    u=t/.62; q=S_(u*TAU); a.mo('Jog_Fwd_Loop',u*23); r.tronco(4,0,3*q,1.1); r.move((0,0,.012)); v=r.p('pelvis'); cajado((-.335,v[1]-.055-.085*q,v[2]+.045+.020*q),(.035,-.96,.25+.04*q),.10,0,(-.75,.75,-.3),1); r.gira('head',gr('x',-9))
# golpe comum: 1 do alto para a frente; 2 varrida de fora; 3 as duas maos, cajado tomba e a palma empurra
g1=golpe([(0,{}),(.12,dict(q=(-.02,.05,-.035),gq=-26,gp=-44,inc=-4,pe=(.03,-.12,.03),cd=4,k=0,d=.18,m=(-.46,-.14,.04),z=(-.08,.34,.93),e=(.17,-.45,-.06),**MAO_F,hz=26)),(.19,dict(q=(-.02,.06,-.03),gq=-29,gp=-49,m=(-.46,-.10,.10),z=(-.08,.48,.87),pe=(.03,-.19,.05))),
 (.25,dict(q=(.0,-.04,-.05),gq=-4,gp=-8,inc=4,pe=(.03,-.25,0),cd=16,m=(-.39,-.32,.10),z=(-.04,-.45,.90),e=(.30,-.34,-.14),hz=6)),(.30,dict(q=(.01,-.10,-.07),gq=12,gp=20,inc=9,cd=32,d=.30,m=(-.40,-.42,-.02),z=(.12,-.90,.44),e=(.42,-.12,-.16),ed=(.7,-.4,.3),en=(.1,-.3,1),hz=-10,hx=-12)),(.37,dict(gq=16,gp=26,m=(-.40,-.42,-.05),z=(.15,-.95,.30))),(.46,dict(gq=14,gp=23,m=(-.40,-.41,-.04),z=(.14,-.93,.35))),(.64,dict(q=(.01,-.04,-.03),gq=0,gp=0,inc=3,cd=10,pe=(.03,-.17,0),d=.12,m=(-.35,-.34,-.15),z=(.02,-.45,.89),hz=2,hx=-9,**V('e','ed','en')))])
g2=golpe([(0,dict(k=0,d=.12,z=(.0,-.45,.9),m=(-.35,-.34,-.15))),(.12,dict(q=(-.03,.04,-.06),gq=-32,gp=-56,inc=3,pe=(.03,-.11,.02),d=.24,m=(-.50,-.33,-.01),z=(-.56,.30,.76),e=(.12,-.40,-.10),**MAO_F,hz=36)),(.19,dict(gq=-35,gp=-62,m=(-.50,-.33,.02),z=(-.60,.38,.70),pe=(.03,-.18,.04))),
 (.25,dict(q=(.0,-.05,-.07),gq=-8,gp=-14,inc=6,pe=(.04,-.24,0),cd=16,m=(-.38,-.32,-.03),z=(-.62,-.66,.42),e=(.32,-.30,-.10),hz=10)),(.30,dict(q=(.02,-.09,-.08),gq=12,gp=20,inc=8,cd=30,d=.30,m=(-.30,-.44,-.02),z=(.06,-.92,.38),e=(.46,-.10,-.06),ed=(.8,-.3,.3),en=(.1,-.2,1),hz=-10,hx=-12)),(.38,dict(q=(.03,-.09,-.07),gq=22,gp=40,inc=5,m=(-.20,-.47,.0),z=(.58,-.70,.42),hz=-24)),(.47,dict(gq=23,gp=42,m=(-.20,-.47,.01),z=(.62,-.63,.47))),(.64,dict(q=(.01,-.04,-.03),gq=2,gp=4,inc=2,cd=10,pe=(.03,-.17,0),d=.12,m=(-.33,-.36,-.13),z=(.10,-.42,.90),hz=0,hx=-9,**V('e','ed','en')))])
g3=golpe([(0,{}),(.13,dict(q=(0,.045,.0),gq=-14,gp=-20,inc=-9,pe=(.03,-.13,.05),ce=14,cd=12,k=0,d=.0,m=(-.28,-.20,.38),z=(-.16,.30,.94),e=(.20,-.22,.10),ed=(.1,.0,1),en=(.1,-1,0),hz=12,hx=-6)),(.20,dict(q=(0,.055,.015),inc=-13,pe=(.03,-.22,.09),m=(-.27,-.10,.46),z=(-.16,.56,.82))),
 (.25,dict(q=(0,-.03,-.04),gq=-4,gp=-6,inc=0,pe=(.03,-.30,.02),ce=0,cd=18,d=.16,m=(-.30,-.34,.28),z=(-.04,-.40,.92),e=(.18,-.40,.06),hz=4)),(.30,dict(q=(.0,-.12,-.10),gq=2,gp=2,inc=14,pe=(.03,-.32,0),cd=36,d=.30,m=(-.35,-.44,.02),z=(.13,-.92,.38),e=(.15,-.53,.03),**MAO_F,hz=0,hx=-16)),(.37,dict(inc=15,m=(-.35,-.44,-.03),z=(.11,-.97,.22),e=(.15,-.54,.03))),(.47,dict(inc=14,m=(-.35,-.43,-.02),z=(.11,-.95,.28))),(.64,dict(q=(.0,-.05,-.04),gq=-4,gp=-4,inc=4,pe=(.03,-.20,0),cd=12,d=.10,m=(-.34,-.34,-.15),z=(.0,-.45,.89),hz=4,hx=-9,**V('e','ed','en')))])
# Brotar: a mao esquerda desce ate o chao e puxa as plantas para cima; o cajado fica plantado
m1=golpe([(0,{}),(.14,dict(q=(.03,-.02,-.27),gq=6,gp=14,inc=27,pe=(.03,-.18,0),pd=(-.03,.16,0),cd=34,m=(-.52,-.30,.10),z=(-.10,-.06,1),e=(.26,-.44,-.50),ed=(.25,-.85,-.30),en=(0,-.35,1),hx=-2,hz=-10)),(.19,dict(q=(.03,-.02,-.28),e=(.24,-.46,-.50))),
 (.30,dict(q=(.01,-.03,.005),gq=-4,gp=0,inc=-6,cd=20,ce=8,m=(-.36,-.26,-.18),z=(-.08,-.02,1),e=(.33,-.38,.30),ed=(.30,-.55,.75),en=(-.10,-.45,.85),hx=-16,hz=-4)),(.38,dict(q=(.01,-.02,.015),inc=-9,e=(.37,-.32,.38))),(.48,dict(e=(.38,-.31,.36),inc=-8)),(.64,dict(P0))])
# Clarao Verde: recolhe a luz no peito e abre para o alto
h2=golpe([(0,{}),(.09,dict(q=(0,.02,-.08),gq=-4,gp=-4,inc=13,k=0,d=-.02,m=(-.27,-.38,-.10),z=(-.05,-.04,1),e=(.06,-.30,-.02),ed=(-.75,-.35,.35),en=(.1,1,.1),hx=6,hz=0)),(.20,dict(q=(0,.01,.02),inc=-9,ce=16,cd=20,d=.05,m=(-.32,-.28,.20),z=(-.10,-.06,1),e=(.44,-.20,.30),ed=(.55,-.30,.75),en=(-.25,-.25,.9),hx=-18,hz=2)),(.30,dict(q=(0,.01,.03),inc=-12,m=(-.32,-.26,.24),e=(.47,-.16,.35))),(.40,dict(inc=-10,ce=12,cd=16)),(.56,P0)])
# Raizes Vivas: sobe o cajado e finca no chao; a mao esquerda agarra a terra e puxa
h3=golpe([(0,{}),(.14,dict(q=(0,.03,.01),gq=-12,gp=-16,inc=-8,ce=16,cd=12,pe=(.03,-.14,.03),k=0,d=.0,m=(-.28,-.28,.27),z=(-.05,.04,1),e=(.24,-.34,.24),ed=(.1,-.3,.95),en=(0,-1,.1),hx=-6,hz=8)),(.23,dict(q=(0,.035,.02),inc=-11,m=(-.28,-.27,.33),pe=(.03,-.20,.06))),
 (.31,dict(q=(0,-.07,-.25),gq=2,gp=4,inc=23,pe=(.04,-.29,0),pd=(-.05,.22,0),ce=0,cd=46,k=1,m=(-.30,-.44,.10),z=(.0,.02,1),e=(.24,-.48,-.28),ed=(.15,-.90,-.30),en=(0,-.30,-1),hx=-12,hz=-2)),(.36,dict(q=(0,-.07,-.265),inc=25,e=(.24,-.47,-.33))),(.50,dict(q=(0,-.06,-.23),inc=18,e=(.26,-.42,-.10),ed=(.15,-.85,.25),en=(0,-.5,-.8),hx=-14)),(.68,dict(P0))])
# Casca de Arvore: abraca o cajado e finca os pes, peito aberto
h4=golpe([(0,{}),(.12,dict(q=(0,.03,-.10),gq=-4,gp=-6,inc=16,k=0,d=.0,m=(-.05,-.42,-.04),z=(.02,-.04,1),e=(-.04,-.36,.06),ed=(-.80,-.20,.45),en=(.1,1,.1),hx=6,hz=0,pe=(.05,-.08,.02))),(.17,dict(q=(0,.03,-.11),inc=18)),(.225,dict(m=(-.36,-.50,-.02),z=(-.04,-.04,1))),(.28,dict(q=(0,-.01,-.14),gq=0,gp=0,inc=-3,pe=(.14,-.08,0),pd=(-.14,.08,0),ve=24,vd=-28,k=1,m=(-.44,-.28,-.02),z=(-.10,-.04,1),e=(.46,-.26,-.10),ed=(.60,-.50,-.45),en=(.25,-.35,-.9),hx=-14,hz=0)),(.34,dict(q=(0,-.01,-.15),inc=-5)),(.42,dict(q=(0,-.01,-.14))),(.54,dict(P0))])
# Passo do Cervo: salto comprido, perna da frente esticada, cajado deitado ao lado
def cervo(t):
    q=chaves([(0,dict(z=-.03,inc=16,pe=(.02,-.30,.10),ce=-10,pd=(-.02,.30,.05),cd=45,e=(.24,-.36,-.05),x=0)),(.08,dict(z=.15,inc=19,pe=(.02,-.56,.42),ce=12,pd=(-.02,.66,.50),cd=86,e=(.20,-.50,.10),x=1)),(.22,dict(z=.18,inc=17,pe=(.02,-.60,.40),ce=6,pd=(-.02,.70,.56),cd=92,e=(.22,-.48,.14),x=1)),(.36,dict(z=-.04,inc=15,pe=(.02,-.38,.04),ce=-14,pd=(-.02,.38,.30),cd=62,e=(.28,-.38,-.05),x=0))],t)
    a.mo('Idle_Loop',0); pv=r.p('pelvis'); r.move(A(0,.02,pv[2]+q['z'])-pv); r.gira('pelvis',gr('x',q['inc']*.5))
    for l,n,c,s in(('l','pe','ce',1),('r','pd','cd',-1)): r.perna(l,A(*q[n])+A(s*.10,0,.104),gr('x',q[c]),A(s*.15,-1,.35 if l=='l' else -.25))
    r.tronco(q['inc'],0,6,1.1); cajado((-.34,.02,-.33),(.04,-.97,.22),.10,0,(-.75,.75,-.3)); esquerda(q['e'],(.15,-.95,.2),(0,-.2,-1)); r.gira('head',gr('x',-14))
# Lua Cheia: recolhe, sobe do chao com o cajado na lua, paira e desce
h6=golpe([(0,{}),(.15,dict(q=(0,.0,-.24),gq=-4,gp=-6,inc=26,pe=(.03,-.12,0),pd=(-.03,.13,0),cd=26,k=0,d=-.05,m=(-.30,-.42,.0),z=(-.03,-.04,1),e=(.12,-.40,-.24),ed=(-.3,-.8,.2),en=(0,0,1),hx=8,hz=0)),(.20,dict(q=(0,.0,-.24))),(.26,dict(m=(-.40,-.32,.28))),
 (.32,dict(q=(0,.0,.12),gq=-2,gp=-2,inc=-12,pe=(.0,-.06,.13),pd=(-.02,.10,.17),ce=34,cd=52,ve=8,vd=-12,d=.05,m=(-.25,-.14,.56),z=(-.06,-.02,1),e=(.45,-.12,.34),ed=(.55,-.15,.80),en=(-.4,-.2,.9),hx=-20,hz=0)),(.45,dict(q=(0,.0,.17),inc=-15,pe=(.0,-.05,.18),pd=(-.02,.12,.23),ce=40,cd=58,m=(-.25,-.12,.58),e=(.48,-.08,.38))),(.62,dict(q=(0,.0,.155),inc=-13,pe=(.0,-.05,.165),pd=(-.02,.12,.215),e=(.47,-.10,.35))),(.80,dict(q=(0,.0,.06),inc=-6,pe=(.03,-.08,.06),pd=(-.02,.08,.07),ce=24,cd=34,m=(-.33,-.24,.20),e=(.42,-.22,.10),hx=-14)),(1.0,dict(P0))])
def rola(t):
    a.mo('Roll',tempo([(0,3),(.44,30)],t),1.); r.gira('head',gr('x',-26*float(sm((t-.24)/.16)))); p=r.p('pelvis'); c=r.p('spine_02'); z=un((.05,-1,.10)); al=A(-.34,c[1]-.10,max(c[2],.30)); r.mao('r',al,z); r.arma('arma','r'); M,q=r.ex['arma']; y=un(np.cross(z,(1,0,0))); r.ex['arma']=(np.stack([np.cross(y,z),y,z],1),q+z*.10)
def cai(t):
    """a mao abre e o cajado tomba do lado dela"""
    a.mo('Death01',min(57,t*38),.35); k=float(sm((t-.14)/.60)); z=un(A(-.07,-.03,1)*(1-k)+un((-.30,-1,.02))*k); ini=A(-.42,-.25,PAU); fim=A(-.84,-.10,.035); q=ini*(1-k)+fim*k; w=float(1-sm((t-.10)/.22))
    if w>0: h=r.p('hand_r',r.punho('r')); r.mao('r',h*(1-w)+ini*w,z if w>.4 else None)
    x=un(A(1,0,0)-z*z[0]); y=np.cross(z,x); q=q+A(0,0,max(0,.035-min((q-z*PAU)[2],(q+z*.95)[2]))); r.ex['arma']=(np.stack([x,y,z],1),q)
def sela(t):
    b=S_(t/2.4*TAU); a.mo('Idle_Loop',t/2.4*60); pernas_sela(r); r.tronco(3); cajado((-.36,-.24,-.20+.004*b),(-.12,-.24,.96),.62,0); r.mao('l',r.peito((.10,-.38,-.26)),r.dpeito((.2,-.3,.9))); r.gira('head',gr('x',-12))
def senta(t): b=S_(t/2.4*TAU); a.mo('Sitting_Idle_Loop',t/2.4*40); cajado((-.38,-.26,-.06),(-.08,-.02,1),0,1); esquerda((.20,-.34,-.34+.006*b),(-.1,-.95,0),(0,0,1))
LISTA=(('parado',parado,2.4,1),('correr',correr,.62,1),('g1',g1,.64,0),('g2',g2,.64,0),('g3',g3,.64,0),('m1',m1,.64,0),('h2',h2,.56,0),('h3',h3,.68,0),('h4',h4,.54,0),('h5',cervo,.36,0),('h6',h6,1.0,0),('rola',rola,.44,0),('cai',cai,1.5,0),('sela',sela,2.4,1),('senta',senta,2.4,1))
def confere():
    """a haste nao pode entrar no tronco, nas coxas nem na cabeca; nem furar o chao"""
    def dist(a0,a1,b0,b1):
        T=np.linspace(0,1,40)[:,None]; P=a0+(a1-a0)*T; Q=b0+(b1-b0)*T; return np.linalg.norm(P[:,None]-Q[None],axis=2).min()
    J=r.J
    for n,(L,f,la) in a.C.items():
        W=[]
        for i,m in enumerate(L):
            p=lambda b,x:(m[b]@np.r_[x,1])[:3]; A0,A1=p('arma',(0,0,-PAU)),p('arma',(0,0,.62)); 
            for nm,(u,ju,v,jv,R) in dict(tronco=('pelvis',J['pelvis'],'spine_03',J['spine_03'],.155),coxaE=('thigh_l',J['thigh_l'],'calf_l',J['calf_l'],.095),coxaD=('thigh_r',J['thigh_r'],'calf_r',J['calf_r'],.095),cabeca=('head',J['head']+A(0,0,.05),'head',J['head']+A(0,0,.2),.12),canela=('calf_r',J['calf_r'],'foot_r',J['foot_r'],.065)).items():
                d=dist(A0,A1,p(u,ju),p(v,jv)); d<R and W.append((i,nm,round(R-d,3)))
            A0[2]<-.03 and W.append((i,'chao',round(float(A0[2]),2)))
        W and print('  cajado',n,W[:6],len(W))
if __name__=='__main__':
    for n,f,d,l in LISTA: a.clipe(n,f,d,l)
    confere(); print('quadros, bytes',a.grava(heroi.M_+'lunara.p3'))
