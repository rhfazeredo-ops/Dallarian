"""Elarion: arco na esquerda, flecha puxada da aljava pela direita. Tabela do jogo ANH: h2 .56/.30, h3 .68/.42, h4 .56/.34, h5 .36 (salto), h6 1.0/.32; g1-3 e m1 .64, flecha sai em .30
 Mao direita tem 3 lugares que se misturam: D (livre, a partir do peito), aljava (kq) e corda (k, puxada pu). Flecha: aljava -> mao (ta) -> corda (tn) -> solta (tr) e volta para a aljava escondida no meio das outras.
 Corda: osso tra_r com o mesmo giro do arco, deslocado ate a mao enquanto esta presa; solta, treme e para."""
import sys; from acao import *; import elarion as E,heroi
r=Rig(E.RACA); MO=moles(r.J,saia=.50,capa=1.08,cab=.44,tra=.2); [MO.pop(n) for n in('tra_l','tra_r')]; MO['capa1'].update(cai=.74,lim=44,k=95,am=11); MO['capa2'].update(cai=.66,lim=22,am=9); MO['capa3'].update(cai=.56,lim=22,am=8); MO['cab2'].update(lim=42); MO['cab3'].update(lim=32); MO['cab1'].update(k=150,am=12,lim=24)
a=Acao(r,MO,heroi.OSSOS); S_,C_=math.sin,math.cos; QU=un(E.QT-E.QB); P0N=A(-E.BR,0,E.NZ)
def col(x,z): x=un(x); z=un(A(*z)-x*(x@A(*z))); return np.stack([x,np.cross(z,x),z],1)
def limpa():
    for b in ORD: M,t=r.T[b]; U,_,V=np.linalg.svd(M); R=U@V; h=r.J[b]; r.T[b]=(R,M@h+t-R@h)
PX={}   # dedos do quadro anterior: quando o antebraco alinha com o cabo a mao nao pode virar de repente
def quadro(d,n): d=un(d); n=un(n-d*(n@d)); return np.stack([d,n,np.cross(d,n)],1)
def mao(l,c,z,po):
    """punho em c, polegar para z, cotovelo para po; o giro do braco segue a dobra do cotovelo (a malha nao torce nem salta entre quadros)"""
    g=1 if l=='l' else -1; ca=[b+l for b in('upperarm_','lowerarm_','hand_')]; c=A(*c); z=un(z); po=un(po); R0=quadro(A(g,0,0),A(0,-1,0))
    for i in range(7):
        r.ik(ca,r.p('hand_'+l)+(c-r.p('hand_'+l,r.punho(l))),po); fa=un(r.p('hand_'+l)-r.p('lowerarm_'+l)); x=fa-z*(fa@z)
        if l in PX: x=x+(PX[l]-z*(PX[l]@z))*.6
        x=un(x); r.gira('hand_'+l,quadro(x,z)@R0.T@r.T['hand_'+l][0].T); limpa()
    PX[l]=x; a_,e,h=[r.p(b) for b in ca]; H=r.T['hand_'+l][0].copy(); d=un(h-a_); q=(e-a_)-d*((e-a_)@d)+un(po-d*(po@d))*.01; n=np.cross(q,d); R1=quadro(A(g,0,0),np.cross(A(0,1,0),A(g,0,0)))
    for b,v in((ca[0],e-a_),(ca[1],h-e)): r.gira(b,quadro(v,n)@R1.T@r.T[b][0].T)
    r.gira(ca[2],H@r.T[ca[2]][0].T); limpa()
def naAljava():
    R,t=r.T['spine_03']; u=QU; x=un(np.cross(u,(0,1,0))); return R@np.stack([x,np.cross(-u,x),-u],1),R@(E.QT+u*.205)+t
def corda(M,c,N=None,x=0.):
    """N = onde a mao segura; x = tremor (m)"""
    r.ex['tra_r']=(M,c if N is None else N-M@P0N) if N is not None else (M,c+M@A(x,0,0))
def arco(c,x,z,po=(.7,.35,-.65)):
    M=col(x,z); mao('l',c,M[:,2],po); c=r.p('hand_l',r.punho('l')); r.ex['arma_l']=(M,c); return M,c
def guardada(): r.ex['arma']=naAljava()
P0=dict(q=(0,0,-.022),gq=-20,gp=-26,inc=0,lado=0,pe=(.045,-.10,0),pd=(-.050,.10,0),ce=0,cd=0,ve=2,vd=-38,hy=2,hx=-15,B=(.315,-.335,-.300),bx=(.50,-.86,.05),bz=(.06,-.10,1),pl=(.8,.45,-.6),D=(-.345,.000,-.395),dz=(.30,-1,-.10),pr=(-.55,.75,-.2),k=0.,kq=0.,pu=.145)
def chave(q,resp=0.,ta=9,tn=9,tr=-9,t=0.,junto=None):
    b=S_(resp*TAU); a.mo('Idle_Loop',0); F={}
    for l,n,c,v,s in(('l','pe','ce','ve',1),('r','pd','cd','vd',-1)):
        y=q[v]; h=q[c]; p=A(*q[n])+A(s*.115,.0,.104); F[l]=(p+gr('z',y)@(gr('x',h)@A(0,.15,.08)-A(0,.15,.08)),gr('z',y)@gr('x',h))
    pv=r.p('pelvis'); alvo=A(q['q'][0],q['q'][1]+.02,r.J['pelvis'][2]+q['q'][2]-.006*b); r.move(alvo-pv); r.gira('pelvis',gr('z',q['gq']))
    for l in 'lr': r.perna(l,F[l][0],F[l][1])
    r.tronco(q['inc']+.8*b,q['lado'],q['gp']-q['gq'],0.); r.gira('neck_01',gr('z',(q['hy']-q['gp'])*.45)@gr('x',-q['inc']*.5)); r.gira('head',gr('z',q['hy'])@gr('x',q['hx']-.5*b)@r.T['head'][0].T)
    if junto: junto()
    C=r.p('spine_03'); M,c=arco(C+A(*q['B'])+A(0,0,.005*b),q['bx'],q['bz'],q['pl']); N=c+M@A(-q['pu'],0,E.NZ); Z,o=naAljava(); k,kq=q['k'],q['kq']; D=C+A(*q['D'])+A(0,0,.004*b); al=D*(1-kq)+o*kq+A(-.26,-.06,.04)*4*kq*(1-kq)*(1-k*.6); al=al*(1-k)+N*k; zz=un(A(*q['dz'])*(1-max(k,kq))+M[:,2]*k+A(1,-.1,.15)*1.4*kq*(1-k)); mao('r',al,zz,q['pr']); h=r.p('hand_r',r.punho('r'))
    pr=tn<=t<=tr+1e-4; corda(M,c,h if pr else None,0 if t<tr or tr<0 else .050*math.exp(-(t-tr)*11)*C_((t-tr)*95))
    if ta<=t<=tr+1e-4:   # flecha na mao: sai da aljava por cima do ombro e aponta
        u=sm((t-ta)/max(tn-ta,.01)); d0=Z[:,2]; al=un(c+M@A(.0,.030,E.NZ+.006)-h); d=un(d0*(1-u)**2+A(-.9,.1,.55)*2*u*(1-u)+al*u*u); R=col(d,A(.1,.2,1) if abs(d[2])<.9 else A(0,-1,.1)); r.ex['arma']=(np.stack([R[:,1],R[:,2],R[:,0]],1),h)
    else: guardada()
def golpe(tab,ta=9,tn=9,tr=-9): T=[(t,{**(P0 if i==0 else {}),**d}) for i,(t,d) in enumerate(tab)]; return lambda t:chave(chaves(T,t),0,ta,tn,tr,t)
def parado(t):
    w=t/2.4*TAU; q=dict(P0); q.update(hy=4+5*S_(w),q=(.007*S_(w),0,-.022),bz=(.06+.012*S_(w),-.10,1)); chave(q,t/2.4)
def correr(t):
    u=t/.62; w=u*TAU; q=S_(w); a.mo('Jog_Fwd_Loop',u*23); r.tronco(-8,0,0,1.); C=r.p('spine_03'); M,c=arco(C+A(.345,-.030-.075*q,-.375+.012*C_(2*w)),(-.45,-.20,-.9),(.06,-.90,.40+.05*q),(.6,.8,-.1)); corda(M,c); guardada(); r.gira('head',gr('x',-26))
# mira: corpo de lado, braco esticado, corda ate o queixo
MI=dict(gq=-52,gp=-80,hy=-4,hx=-11,B=(-.105,-.700,.190),bx=(0,-1,0),bz=(-.06,0,1),pl=(.9,.1,-.55),pr=(-.25,1,.42),pe=(.00,-.28,0),pd=(.03,.24,0),ve=-18,vd=-72)
PEGA=dict(kq=1.,k=0.,gq=-34,gp=-46,hy=0,B=(.11,-.54,-.03),bx=(.15,-1,0),bz=(.10,-.10,1),pr=(-.9,.3,.5),pe=(.02,-.22,.05),pd=(.0,.18,0),ve=-8,vd=-56)
POS=dict(k=0.,D=(-.300,.34,.13),dz=(-.5,-.2,.8))
g1=golpe([(0,{}),(.09,dict(PEGA,q=(0,.02,-.04),inc=-2)),(.17,dict(MI,kq=0.,k=1.,pu=.16,q=(0,-.01,-.045),inc=0)),(.262,dict(pu=.645,inc=-3,q=(0,.015,-.055))),(.30,dict(pu=.665)),(.335,dict(pu=.78,inc=-5,B=(-.105,-.715,.20))),(.43,dict(POS,pu=.80,inc=-3,bz=(-.05,-.10,1))),(.64,dict(D=(-.34,.16,-.14),gq=-38,gp=-56,inc=0,q=(0,0,-.035),B=(.06,-.60,-.02),bx=(.2,-1,-.10),dz=(.1,-.8,.3),pr=(-.55,.75,-.2)))],.09,.17,.30)
g2=golpe([(0,dict(gq=-34,gp=-46,B=(.10,-.52,-.08),bx=(.2,-1,0))),(.09,dict(PEGA,q=(0,.0,-.13),inc=6)),(.17,dict(MI,kq=0.,k=1.,pu=.16,q=(0,-.01,-.19),inc=6,pe=(.01,-.34,0),pd=(.04,.26,0),cd=16,bz=(-.38,0,.92),B=(-.105,-.695,.165))),(.262,dict(pu=.64,inc=3,q=(0,.01,-.21))),(.30,dict(pu=.66)),(.335,dict(pu=.77,B=(-.10,-.71,.18))),(.43,dict(POS,pu=.80,inc=2,D=(-.32,.32,.05))),(.64,dict(D=(-.34,.14,-.16),gq=-38,gp=-56,inc=2,q=(0,0,-.07),cd=0,bz=(-.05,-.1,1),B=(.06,-.60,-.02),dz=(.1,-.8,.3),pr=(-.55,.75,-.2)))],.09,.17,.30)
g3=golpe([(0,dict(gq=-34,gp=-46,B=(.10,-.52,-.08),bx=(.2,-1,0),pe=(.02,-.16,0),pd=(.0,.14,0))),(.09,dict(PEGA,q=(0,.05,-.03),inc=-7,pe=(.02,-.24,.10),ce=-14)),(.17,dict(MI,kq=0.,k=1.,pu=.16,q=(0,-.02,-.06),inc=-2,pe=(.0,-.40,.02),ce=-6,pd=(.03,.18,0),cd=8)),(.245,dict(q=(0,-.09,-.10),ce=0,pu=.60,inc=3,pe=(.0,-.44,0),cd=24)),(.30,dict(pu=.665,inc=5,cd=28,q=(0,-.10,-.105))),(.335,dict(pu=.78,B=(-.105,-.72,.20))),(.43,dict(POS,pu=.80,inc=6)),(.64,dict(D=(-.34,.16,-.14),gq=-36,gp=-52,inc=2,cd=12,q=(0,-.05,-.06),pe=(.01,-.32,0),B=(.06,-.60,-.02),bx=(.2,-1,-.10),dz=(.1,-.8,.3),pr=(-.55,.75,-.2)))],.09,.17,.30)
# Flecha de Energia: base larga, puxa ate atras da orelha e o coice joga os bracos
m1=golpe([(0,{}),(.085,dict(PEGA,q=(0,.05,-.07),inc=-4,pe=(.02,-.28,.06))),(.155,dict(MI,kq=0.,k=1.,pu=.18,q=(0,.03,-.13),inc=-2,pe=(.0,-.40,0),pd=(.04,.32,0),ve=-14,vd=-80)),(.255,dict(pu=.70,gp=-88,gq=-58,inc=-9,q=(0,.10,-.20),B=(-.10,-.690,.215))),(.30,dict(pu=.725,inc=-11,q=(0,.115,-.21))),(.34,dict(k=.6,pu=.88,inc=2,q=(0,-.06,-.17),gp=-94,B=(-.09,-.700,.26),bz=(-.06,.22,1),D=(-.44,.38,.16),dz=(-.4,-.1,.9),cd=26,pr=(-.5,.6,.4))),(.45,dict(k=0.,D=(-.46,.36,.10),inc=5,q=(0,-.08,-.16))),(.64,dict(D=(-.34,.20,-.10),gq=-38,gp=-56,inc=0,cd=6,q=(0,0,-.06),pe=(.01,-.28,0),pd=(.02,.22,0),B=(.06,-.60,-.02),bx=(.2,-1,-.10),bz=(0,-.1,1),dz=(.1,-.8,.3),pr=(-.55,.75,-.2)))],.085,.155,.30)
# Rede Magica: recolhe o braco direito atras da cabeca e arremessa por cima, como quem lanca tarrafa
BX=dict(B=(.36,-.20,-.28),bx=(.75,-.60,-.1),bz=(.10,.30,.95))
h2=golpe([(0,{}),(.10,dict(q=(-.02,.06,-.10),gq=-46,gp=-70,inc=-2,pe=(.03,-.16,.03),hy=-4,D=(-.42,.30,-.18),dz=(-.3,-.6,.6),pr=(-.6,.6,-.3),B=(.14,-.48,.02),bx=(.3,-1,0),bz=(.25,-.1,1))),(.20,dict(q=(-.02,.08,-.07),gq=-48,gp=-76,inc=-10,pe=(.03,-.30,.08),ce=-12,D=(-.30,.40,.34),dz=(-.2,.5,.9),pr=(-.9,.5,.3))),(.255,dict(q=(0,-.02,-.10),gq=-14,gp=-18,inc=3,pe=(.03,-.40,0),ce=0,cd=14,D=(-.30,-.10,.52),dz=(.3,.1,.9),pr=(-1,.1,.0),**BX)),(.30,dict(q=(.01,-.12,-.13),gq=10,gp=22,inc=16,cd=32,D=(-.10,-.60,.22),dz=(.6,-.3,.7),hy=0,hx=-6,B=(.38,.02,-.26),bx=(.95,-.1,-.2))),(.37,dict(gq=14,gp=32,inc=20,D=(.06,-.58,-.02),dz=(.8,-.5,.3))),(.56,dict(P0,q=(0,-.03,-.05),pe=(.04,-.26,0),cd=8,gq=-8,gp=-8,D=(-.24,-.28,-.26)))])
# Chuva de Flechas: aponta para o ceu
CEU=un(A(-.02,-.46,.89)); cB=A(.02,-.16,.145)+CEU*.52+A(-.06,0,0)
h3=golpe([(0,{}),(.085,dict(PEGA,q=(0,.02,-.07),inc=2,hx=-6)),(.18,dict(MI,kq=0.,k=1.,pu=.16,B=tuple(cB),bx=tuple(CEU),bz=(-.10,.89,.46),inc=-12,q=(0,.04,-.10),hx=-34,pe=(.02,-.34,0),pd=(.03,.24,0),pr=(-.55,.75,-.45))),(.34,dict(pu=.625,inc=-20,q=(0,.07,-.19),hx=-40)),(.42,dict(pu=.645,inc=-22,q=(0,.075,-.20))),(.455,dict(pu=.76,inc=-19,q=(0,.06,-.14))),(.54,dict(k=0.,D=(-.33,.26,-.18),dz=(-.4,-.6,.5),pu=.78,hx=-38)),(.68,dict(D=(-.34,.10,-.28),dz=(.1,-.8,.3),gq=-34,gp=-48,inc=-3,q=(0,0,-.05),hx=-14,B=(.10,-.56,.02),bx=(.2,-1,.2),bz=(0,.1,1)))],.085,.18,.42)
# Olhar de Falcao: agacha, leva a mao a testa e varre o horizonte
h4=golpe([(0,{}),(.10,dict(q=(0,.01,-.15),inc=14,gq=-26,gp=-36,hx=10,hy=-10,D=(-.16,-.32,.12),dz=(.5,.2,.8),pr=(-1,.1,-.3),B=(.34,-.30,-.26))),(.20,dict(q=(0,-.02,-.10),inc=8,hx=2,hy=-14,D=(-.155,-.235,.405),dz=(.25,.35,-.9),pr=(-1,-.1,.15),pe=(.04,-.22,0))),(.27,dict(hy=-16,inc=6)),(.34,dict(q=(0,-.02,.0),inc=-6,gq=-10,gp=-4,hx=-18,hy=8,D=(-.42,-.30,.37),dz=(.1,.5,-.8),B=(.42,-.26,-.16),bz=(.16,-.12,1),cd=10)),(.42,dict(D=(-.50,-.18,.30),hy=10)),(.56,dict(P0,D=(-.42,-.06,-.20)))])
def h5(t):
    """Salto Elfico: mortal para a frente encolhido, abre no fim. O jogo ergue o corpo; aqui o giro e em volta do quadril"""
    u=min(1,t/.36); g=360*sm(np.clip((u-.02)/.94,0,1)); e=S_(math.pi*min(1,u*1.02))**.7; a.mo('Idle_Loop',0); r.gira('pelvis',gr('z',-20*(1-e))); r.tronco(34*e,0,-10,.3); pv=r.p('pelvis')
    for l,s in(('l',1),('r',-1)): d0=r.p('foot_'+l); d1=pv+A(s*.13,-.16+.10*(s<0),-.40+.06*(s<0)); d=d0*(1-e)+d1*e; r.ik(['thigh_'+l,'calf_'+l,'foot_'+l],d,(s*.25,-1,.25)); r.gira('foot_'+l,gr('x',26*e)@gr('z',s*12)@r.T['foot_'+l][0].T)
    C=r.p('spine_03'); M,c=arco(C+A(.34+.06*e,-.34-.06*e,-.30+.20*e),(.45,-.86,.05),(.30*e+.06,-.30*e-.1,1)); mao('r',C+A(-.345+.06*e,-.34*e,-.395+.24*e),(.3,-1+.6*e,.5*e),(-.8,.5,-.3)); h=r.p('hand_r',r.punho('r')); corda(M,c); guardada()
    o=A(0,0,1.0)+A(0,.0,.10*e); R=gr('x',g); r.T={b:(R@M_,R@(t_-o)+o) for b,(M_,t_) in r.T.items()}; r.ex={b:(R@M_,R@(t_-o)+o) for b,(M_,t_) in r.ex.items()}
# Espirito da Fenix: encolhe com o arco no peito, estoura de bracos abertos como asas
h6=golpe([(0,{}),(.13,dict(q=(0,-.01,-.25),inc=28,gq=-10,gp=-12,hx=14,hy=-2,pe=(.05,-.16,0),pd=(-.05,.16,0),cd=28,vd=-20,B=(.16,-.42,-.12),bx=(.2,-1,-.2),bz=(-.35,-.1,.9),D=(-.06,-.34,-.14),dz=(.8,-.2,.4),pr=(-1,.1,-.3))),(.24,dict(q=(0,-.01,-.05),inc=0,B=(.34,-.34,.20),D=(-.30,-.30,.16),hx=-8)),(.32,dict(q=(0,.03,.045),inc=-17,gq=-2,gp=-2,hx=-24,cd=30,ce=26,B=(.50,-.12,.40),bx=(.60,-.75,.25),bz=(-.25,.10,.95),pl=(.7,.6,-.4),D=(-.52,-.06,.38),dz=(.2,-.3,.9),pr=(-.6,.7,-.4))),(.48,dict(q=(0,.03,.05),inc=-20,B=(.51,-.08,.43),D=(-.53,-.02,.42))),(.76,dict(q=(0,.025,.03),inc=-17,cd=20,ce=14,B=(.50,-.10,.39),D=(-.52,-.04,.37))),(1.0,P0)])
def solto():   # arco acompanha a mao como esta na captura
    r.arma('arma_l','l'); M,c=r.ex['arma_l']; corda(M,c); guardada()
def rola(t): a.mo('Roll',tempo([(0,3),(.44,30)],t),1.); solto()
def cai(t): a.mo('Death01',min(57,t*38),.35); solto()
def sela(t):
    b=S_(t/2.4*TAU); a.mo('Idle_Loop',t/2.4*60); pernas_sela(r); r.tronco(3); C=r.p('spine_03'); mao('r',C+A(-.05,-.42,-.24),(-.1,-.3,.9),(-.8,.4,-.5)); M,c=arco(C+A(.385,-.21,-.215+.004*b),(-.35,-.55,-.62),(-.10,-.72,.66)); corda(M,c); guardada(); r.gira('head',gr('x',-14))
def senta(t): a.mo('Sitting_Idle_Loop',t/2.4*40); C=r.p('spine_03'); M,c=arco(A(.44,-.36,.80),(.5,-.86,0),(.10,-.06,1)); corda(M,c); guardada(); r.gira('head',gr('x',-14))
L_=(('parado',parado,2.4,1),('correr',correr,.62,1),('g1',g1,.64,0),('g2',g2,.64,0),('g3',g3,.64,0),('m1',m1,.64,0),('h2',h2,.56,0),('h3',h3,.68,0),('h4',h4,.56,0),('h5',h5,.36,0),('h6',h6,1.0,0),('rola',rola,.44,0),('cai',cai,1.5,0),('sela',sela,2.4,1),('senta',senta,2.4,1))
if __name__=='__main__':
    for n,f,d,l in L_: a.fps=60 if n in 'g1 g2 g3 m1 h2 h3 h4 h5 rola'.split() else 30; PX.clear(); [f(d*i/20) for i in range(20)] if l else f(0); a.clipe(n,f,d,l,dict(correr=5.).get(n,0.))
    for n,(L,fps,l) in a.C.items():   # giro entre quadros vizinhos: acima de 60 graus o membro salta
        pi=(0,)
        for i in range(len(L)-1):
            for b in('upperarm_l','lowerarm_l','hand_l','upperarm_r','lowerarm_r','hand_r'):
                pb=PAI[b]; q=[L[j][pb][:3,:3].T@L[j][b][:3,:3] for j in(i,i+1)]; g=math.degrees(math.acos(np.clip((np.trace(q[0].T@q[1])-1)/2,-1,1))); pi=max(pi,(round(g),i,b))
        print(n,*pi,end=' | ')
    print('quadros, bytes',a.grava(heroi.M_+'elarion.p3'))
    if '-v' in sys.argv:
        for n in 'g1 m1 h2 h3 h4 rola'.split():
            L=a.C[n][0]; print(n,*[(i,b,round(g)) for i in range(len(L)-1) for b in('upperarm_l','lowerarm_l','hand_l','upperarm_r','lowerarm_r','hand_r') for g in[math.degrees(math.acos(np.clip((np.trace((L[i][PAI[b]][:3,:3].T@L[i][b][:3,:3]).T@(L[i+1][PAI[b]][:3,:3].T@L[i+1][b][:3,:3]))-1)/2,-1,1)))] if g>40])
