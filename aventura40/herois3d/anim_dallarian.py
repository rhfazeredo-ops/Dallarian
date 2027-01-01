"""Dallarian: martelo de duas maos. Uma mao perto da cabeca do martelo, outra na ponta; no impacto a de cima escorrega.
 Tabela do jogo ANH: h2 .52/.17, h3 .62/.35, h4 .56/.20, h5 .36 (laco), h6 1.0/.30. Terra Santa (m1) .64/.34"""
import sys; from acao import *; import dallarian,heroi
B=dallarian.RACA; r=Rig(B); MO=moles(r.J,saia=.40,capa=1.20,cab=.30,tra=.20); MO['capa1'].update(cai=.72,lim=80,k=75); MO['capa2'].update(cai=.65,lim=45); MO['capa3'].update(cai=.55,lim=45); a=Acao(r,MO,heroi.OSSOS); S_=math.sin; C_=math.cos
BL={l:r.J['foot_'+l]-r.J['ball_'+l] for l in 'lr'}
def pe(l,v):
    """planta do pe no mundo: v=(x,y,z,giro para fora,calcanhar levantado) medido na bola do pe"""
    g=1 if l=='l' else -1; x,y,z,gz,cal=v; R=gr('z',g*gz)@gr('x',cal); al=A(x*g,y,z+r.J['ball_'+l][2])+R@BL[l]; r.perna(l,al,R); r.gira('ball_'+l,gr('z',g*gz)@gr('x',cal*.25)@r.T['ball_'+l][0].T)
def limpa():
    """Rig.mao gira por M.T: o erro de arredondamento dobra a cada volta; aqui as matrizes voltam a ser rotacao pura"""
    for b in ORD: M,t=r.T[b]; U,_,V=np.linalg.svd(M); R=U@V; h=r.J[b]; r.T[b]=(R,M@h+t-R@h)
PX={}   # dedos do quadro anterior: quando o antebraco alinha com o cabo a mao nao pode virar de repente
def polo(l,c):
    """para onde vai o cotovelo: para baixo com o braco na horizontal, para fora com o braco em pe"""
    g=1 if l=='l' else -1; d=un(A(*c)-r.p('upperarm_'+l)); k=d[2]**2; v=r.dpeito((g*(k+.30),.15+.2*k,-(1-k))); v=v-d*(v@d); return v if l not in PQ else v+(PQ[l]-d*(PQ[l]@d))*.9
def poeMao(l,c,z):
    g=1 if l=='l' else -1; ca=['upperarm_'+l,'lowerarm_'+l,'hand_'+l]; c=A(*c); z=un(z); limpa()
    for i in range(7):
        r.ik(ca,r.p('hand_'+l)+(c-r.p('hand_'+l,r.punho(l))),polo(l,c)); fa=un(r.p('hand_'+l)-r.p('lowerarm_'+l)); x=fa-z*(fa@z)
        if l in PX: x=x+(PX[l]-z*(PX[l]@z))*.55
        x=un(x); R0=quadro(A(g,0,0),A(0,-1,0)); r.gira('hand_'+l,quadro(x,z)@R0.T@r.T['hand_'+l][0].T)
    HX[l]=x; limpa()
HX={}; PQ={}
def quadro(d,n): d=un(d); n=un(n-d*(n@d)); return np.stack([d,n,np.cross(d,n)],1)
def rola_braco(l):
    """giro do braco em volta de si mesmo sempre pela dobra do cotovelo: sem isso ele muda de um quadro para outro e a malha rasga no meio"""
    g=1 if l=='l' else -1; a,e,h=[r.p(b+l) for b in('upperarm_','lowerarm_','hand_')]; H=r.T['hand_'+l][0].copy(); d=un(h-a); q=(e-a)-d*((e-a)@d); po=polo(l,h); q=q+un(po-d*(po@d))*.01; n=np.cross(q,d); R0=quadro(A(g,0,0),np.cross(A(0,1,0),A(g,0,0)))
    for b,v in(('upperarm_'+l,e-a),('lowerarm_'+l,h-e)): r.gira(b,quadro(v,n)@R0.T@r.T[b][0].T)
    r.gira('hand_'+l,H@r.T['hand_'+l][0].T); limpa()
def maoZ(z,s):
    """direcao do polegar: s=1 para a cabeca do martelo, -1 para a ponta; no meio passa de lado"""
    p=un(np.cross(z,(0,1,.01))); return un(z*s+p*(1-abs(s)))
def martelo(O,z,f,hr=0.,hl=-.46,kr=1.,kl=1.,sr=1.,sl=1.,ml=None,mr=None,mundo=0.,zl=(0,-.4,.9)):
    """O = pegada do martelo (relativa ao peito em eixos do mundo, ou no mundo), z = cabo para a cabeca, f = face que bate. hr/hl = onde cada mao segura; kl=0 solta a esquerda e ela vai para ml"""
    c=r.p('spine_03'); O=A(*O)+c*(1-mundo); z=un(z); f=A(*f); f=un(f-z*(f@z)); M=np.stack([f,np.cross(z,f),z],1); kr,kl=float(kr),float(kl)
    poeMao('r',O+z*hr,maoZ(z,sr)); pl=O+z*hl
    if kl<1: q=sm(kl); pl=pl*q+(c+A(*ml))*(1-q)+A(.06,-.26,0)*math.sin(math.pi*q); poeMao('l',pl,un(maoZ(z,sl)*q+A(*zl)*(1-q)))
    else: poeMao('l',pl,maoZ(z,sl))
    # a mao direita manda: se o braco nao alcancou, o martelo vem junto
    e=r.p('hand_r',r.punho('r'))-(O+z*hr); r.ex['arma']=(M,O+e)
    if kl>=1:
        for _ in range(6):   # braco esquerdo curto: o martelo inteiro cede para o lado dele
            f_=(O+e+z*hl)-r.p('hand_l',r.punho('l'))
            if np.linalg.norm(f_)<.006: break
            e=e-f_*.8; poeMao('r',O+e+z*hr,maoZ(z,sr)); e=r.p('hand_r',r.punho('r'))-(O+z*hr); poeMao('l',O+e+z*hl,maoZ(z,sl))
        r.ex['arma']=(M,O+e)
    N={l:polo(l,r.p('hand_'+l)) for l in 'lr'}
    for l in 'lr': rola_braco(l); PX[l]=HX[l]
    PQ.update({l:un(N[l]) for l in N})
PR=dict(O=(-.30,-.30,-.12),z=(-.78,-.08,.62),f=(.62,-.05,.78))
B0=dict(q=(0,-.02,-.022),qr=0.,qz=-10.,tx=-2.,tz=-4.,ty=0.,hx=-9.,hz=8.,pl=(.215,-.155,0,16,0),pr=(.225,-.02,0,28,0),hr=0.,hl=-.46,kl=1.,sr=1.,sl=1.,ml=(.35,-.2,-.3),mundo=0.,zl=(0,-.4,.9),**PR)
def corpo_(q,fase=0.,ac='Idle_Loop'):
    a.mo(ac,fase); r.move((0,0,r.J['pelvis'][2]-r.p('pelvis')[2])); r.gira('pelvis',gr('z',q['qz'])@gr('x',q['qr']),q['q'])
    for l in 'lr': pe(l,q['p'+l])
    r.tronco(q['tx'],q['ty'],q['tz'],.75); r.gira('head',gr('z',q['hz'])@gr('x',q['hx'])); martelo(**{k:q[k] for k in 'O z f hr hl kl sr sl ml mundo zl'.split()})
def golpe(tab): return lambda t:corpo_(chaves([(0,B0)]+tab,t))
def parado(t):
    w=t/2.4*TAU; q=dict(B0); b=S_(w); q.update(O=A(*PR['O'])+A(0,0,.008*b),tx=-2+1.2*b,q=(.008*S_(w+1),-.02,-.022-.005*b),z=A(*PR['z'])+A(.01*S_(w),0,0),hz=8+4*S_(w)); corpo_(q,t/2.4*60)
def correr(t):
    u=t/.62; a.mo('Jog_Fwd_Loop',u*23); w=u*TAU; r.tronco(-3,0,0,1.); b=S_(2*w); z=(-.74,-.10+.05*S_(w),.66); martelo((-.24+.02*S_(w),-.34,-.10+.015*b),z,(.66,-.1,.74)); r.gira('head',gr('x',-10))
E0=dict(B0,q=(0,-.03,-.06))
# de lado: recolhe sobre o ombro direito, varre da direita para a esquerda
g1=golpe([(.15,dict(q=(-.05,.07,-.09),qz=-34,tz=-34,tx=-6,ty=-4,hz=46,O=(-.33,-.14,.12),z=(-.62,.50,.62),f=(.5,.8,-.1),pl=(.17,-.20,.02,8,-8),pr=(.23,.10,0,40,0),hr=0.,hl=-.44)),
 (.25,dict(q=(-.01,-.02,-.11),qz=-8,tz=-12,tx=8,hz=20,O=(-.27,-.40,.0),z=(-.93,-.30,.18),f=(.25,-.95,0),pl=(.18,-.36,.03,6,-10),hr=-.06,hl=-.48)),
 (.33,dict(q=(.03,-.11,-.14),qz=18,tz=14,tx=15,hz=-18,hx=-14,O=(-.05,-.64,-.03),z=(.02,-1,.00),f=(1,0,0),pl=(.19,-.42,0,10,0),pr=(.20,.10,0,30,22),hr=-.26,hl=-.56)),
 (.37,dict(O=(.10,-.62,-.02),z=(.30,-.95,.03),f=(.95,.30,0),qz=22,tz=20,hz=-26)),
 (.46,dict(q=(.04,-.09,-.12),qz=30,tz=30,tx=10,hz=-44,O=(.28,-.44,.02),z=(.86,-.42,.28),f=(.42,.86,0),hr=-.16,hl=-.50)),
 (.64,dict(B0,q=(.01,-.05,-.06),qz=8,tz=8,hz=-8,O=(.05,-.40,.04),z=(.20,-.40,.90),f=(.95,-.1,-.2),hr=-.06,pl=(.20,-.30,0,12,0),pr=(.21,.02,0,28,0)))])
# de cima: sobe acima da cabeca e desce rachando
g2=golpe([(.16,dict(q=(0,.05,-.01),qz=-14,qr=-4,tz=-8,tx=-20,hz=14,hx=2,O=(-.10,-.16,.42),z=(-.08,.52,.85),f=(-.05,-.85,.52),pl=(.18,-.26,.06,8,-12),pr=(.21,.08,0,32,8),hr=-.02,hl=-.44)),
 (.24,dict(q=(0,-.01,-.03),tx=-10,O=(-.06,-.30,.44),z=(-.03,-.10,1.),f=(0,-1,-.1),pl=(.19,-.38,.04,8,-8))),
 (.33,dict(q=(0,-.13,-.20),qz=6,qr=10,tz=4,tx=30,hz=-4,hx=-20,O=(.0,-.62,-.12),z=(0,-.93,-.36),f=(0,.36,-.93),pl=(.20,-.46,0,10,0),pr=(.20,.10,0,30,28),hr=-.24,hl=-.56)),
 (.37,dict(O=(.0,-.62,-.07),z=(0,-.97,-.22))),(.45,dict(q=(0,-.13,-.19),tx=28,O=(.0,-.60,-.11),z=(0,-.95,-.32))),
 (.64,dict(B0,q=(0,-.07,-.09),tx=8,O=(-.10,-.46,-.06),z=(-.25,-.72,.60),f=(.9,-.2,.1),hr=-.08,pl=(.20,-.34,0,12,0),pr=(.21,.04,0,28,0)))])
# de volta: da esquerda para a direita, subindo
g3=golpe([(.15,dict(q=(.05,.03,-.13),qz=32,tz=36,tx=10,ty=4,hz=-50,O=(.10,-.40,.0),z=(.84,.06,.40),f=(-.1,-1,0),pl=(.20,-.18,0,20,0),pr=(.19,.04,0,20,10),hr=-.04,hl=-.44)),
 (.25,dict(q=(.02,-.06,-.13),qz=12,tz=12,tx=12,hz=-20,O=(.20,-.52,-.06),z=(.70,-.72,-.02),f=(-.72,-.70,0),pr=(.18,-.24,.05,8,-10),hr=-.18,hl=-.52)),
 (.33,dict(q=(-.03,-.12,-.10),qz=-16,tz=-14,tx=6,hz=20,hx=-14,O=(-.02,-.64,.02),z=(-.04,-1,.06),f=(-1,0,0),pr=(.20,-.38,0,10,0),pl=(.20,.08,0,24,24),hr=-.26,hl=-.56)),
 (.37,dict(O=(-.16,-.60,.06),z=(-.36,-.92,.14),f=(-.92,.36,0),qz=-22,tz=-20)),
 (.47,dict(q=(-.04,-.09,-.07),qz=-32,tz=-30,tx=-4,hz=46,O=(-.36,-.36,.14),z=(-.84,-.12,.52),f=(.1,1,0),hr=-.10,hl=-.47)),
 (.64,dict(B0,q=(-.01,-.05,-.05),qz=-14,tz=-10,hz=18,f=(.5,-.6,.3),pr=(.21,-.16,0,20,0),pl=(.20,-.02,0,16,0)))])
# Terra Santa: martelada no chao
terra=golpe([(.13,dict(q=(0,.04,.00),qr=-4,tx=-20,qz=-6,tz=-4,hz=6,hx=0,O=(-.08,-.16,.44),z=(-.05,.50,.86),f=(0,-.86,.5),pl=(.19,-.18,.03,10,-4),pr=(.21,.06,0,30,16))),
 (.22,dict(q=(0,-.02,.02),tx=-16,O=(-.05,-.22,.50),z=(0,.12,1),pl=(.20,-.34,.07,10,-10))),
 (.285,dict(q=(0,-.10,-.16),tx=14,O=(0,-.52,.10),z=(0,-.80,.55),f=(0,-.55,-.80),hr=-.14,hl=-.52)),
 (.34,dict(q=(0,-.16,-.42),qr=22,tx=47,hx=-32,hz=2,O=(0,-.55,-.76),z=(0,-.96,-.27),f=(0,.27,-.96),pl=(.22,-.46,0,16,0),pr=(.20,.16,0,28,42),hr=-.28,hl=-.58)),
 (.38,dict(O=(0,-.55,-.69),z=(0,-.98,-.16))),(.42,dict(O=(0,-.55,-.76),z=(0,-.96,-.27))),(.50,dict(q=(0,-.16,-.41))),
 (.64,dict(q=(0,-.11,-.22),qr=8,tx=18,hx=-20,O=(-.04,-.50,-.24),z=(-.15,-.95,.15),f=(.2,0,-1),hr=-.14,pl=(.21,-.38,0,14,0),pr=(.20,.10,0,28,20)))])
# Escudo de Luz: crava o martelo no chao, maos na ponta do cabo, peito erguido
FI=dict(O=(-.02,-.30,.525),z=(0,-.02,-1),f=(-1,0,0),mundo=1.,hr=-.44,hl=-.585,sr=-1.,sl=-1.)
PL=r.J['spine_03']
def cravado(t):
    tab=[(0,dict(B0,O=A(*PR['O'])+PL+A(0,0,-.03),mundo=1.)),(.07,dict(q=(0,.02,.0),qr=-3,tx=-12,tz=0,qz=0,hz=0,hx=-4,O=(.05,-.44,1.62),z=(-.99,-.10,.10),f=(.1,0,1),hr=-.14,hl=-.50,sr=.4,sl=.4)),
     (.12,dict(O=(-.02,-.42,1.20),z=(-.45,-.15,-.88),f=(-.88,0,.45),hr=-.36,hl=-.57,sr=-.7,sl=-.7)),(.17,dict(FI,q=(0,-.02,-.13),tx=12,tz=0,qz=0,qr=4,hx=-20,pl=(.25,-.10,0,20,0),pr=(.25,-.04,0,24,0))),
     (.21,dict(O=(-.02,-.30,.550))),(.25,dict(O=(-.02,-.30,.525))),(.34,dict(q=(0,0,-.05),tx=-6,qr=0,hx=-12)),(.52,dict(q=(0,0,-.05),tx=-7,hx=-13))]
    corpo_(chaves(tab,t))
# Martelo Sagrado: aponta o martelo ao ceu e manda cair
chama=golpe([(.08,dict(q=(-.02,.03,-.10),tx=8,tz=-10,O=(-.26,-.28,-.06),z=(-.35,.0,.94),kl=1.)),
 (.19,dict(q=(0,0,.01),qz=-16,tz=-10,tx=-18,hx=-26,hz=16,O=(-.26,-.12,.62),z=(-.06,.02,1),f=(.9,-.4,0),hr=-.16,kl=0.,ml=(.44,-.22,.02),zl=(.2,-.5,.8),pr=(.21,.04,0,26,14))),
 (.26,dict(tx=-20,O=(-.26,-.12,.64))),(.35,dict(q=(0,-.10,-.12),qz=14,tz=16,tx=16,hx=-14,hz=-14,O=(-.12,-.66,.06),z=(-.04,-.98,.18),f=(0,-.18,-.98),hr=-.18,ml=(.50,-.22,-.24),zl=(.1,-.6,.7),pl=(.20,-.42,0,10,0),pr=(.21,.10,0,30,26))),
 (.39,dict(O=(-.12,-.64,.10),z=(-.04,-.96,.26))),(.48,dict(O=(-.12,-.65,.06),z=(-.04,-.98,.18))),(.62,dict(B0,pl=(.20,-.28,0,12,0),O=(-.16,-.44,.0),z=(-.35,-.60,.70)))])
# Luz Curadora: mao esquerda ao alto, martelo em guarda ao lado
cura=golpe([(.08,dict(q=(0,0,-.09),tx=8,hx=0,kl=.5,O=(-.26,-.30,-.10),z=(-.34,-.14,.93),ml=(.20,-.42,.0),zl=(-.3,-.3,.9))),
 (.20,dict(q=(.02,0,.0),qz=4,tz=-10,tx=-13,ty=-5,hx=-24,hz=-6,kl=0.,O=(-.32,-.26,-.12),z=(-.30,-.12,.95),f=(.9,-.2,.3),ml=(.25,-.16,.66),zl=(.45,-.35,.55),pl=(.20,-.20,0,14,0),pr=(.21,.0,0,26,8))),
 (.30,dict(ml=(.25,-.15,.69),tx=-15)),(.42,dict(ml=(.26,-.16,.67),tx=-13)),(.56,dict(B0,kl=.6,ml=(.28,-.34,.05)))])
# Investida do Leao: martelo em riste
def riste(t):
    u=t/.42; a.mo('Sprint_Loop',u*(len(MOV['Sprint_Loop'])-1)); w=u*TAU; r.tronco(-1,0,-8,1.); r.gira('head',gr('x',-14)); martelo((-.14,-.50,-.10+.012*S_(2*w)),(.10,-.98,.16),(0,.16,.98),hr=-.05,hl=-.44)
# Avatar da Luz: junta, explode de peito aberto com o martelo no ceu
avatar=golpe([(.13,dict(q=(0,.02,-.24),qr=6,tx=20,hx=-8,qz=0,tz=0,hz=0,O=(-.10,-.34,-.16),z=(-.30,-.35,.88),f=(.9,-.2,.2),hl=-.44,pl=(.23,-.14,0,18,0),pr=(.23,-.02,0,22,0))),
 (.22,dict(q=(0,0,-.08),tx=4,hx=-8,O=(-.20,-.34,.20),z=(-.16,-.10,.98),kl=.6,ml=(.34,-.34,.05))),
 (.32,dict(q=(0,-.02,.05),qr=-4,tx=-26,hx=-28,O=(-.28,-.06,.64),z=(-.10,.06,1),f=(1,-.1,0),hr=-.18,kl=0.,ml=(.58,-.10,.24),zl=(.35,-.45,.8),pl=(.22,-.12,.0,18,26),pr=(.22,-.02,.0,22,26))),
 (.50,dict(tx=-29,hx=-31,O=(-.28,-.05,.66),ml=(.60,-.08,.28))),(.76,dict(tx=-27,hx=-29,O=(-.28,-.06,.65),ml=(.59,-.09,.26))),(1.0,dict(B0,q=(0,0,-.05)))])
def rola(t): a.mo('Roll',tempo([(0,3),(.44,30)],t),1.); r.arma('arma','r')
def cai(t): a.mo('Death01',min(57,t*38),.35); r.arma('arma','r')
def sela(t):
    a.mo('Idle_Loop',t/2.4*60); pernas_sela(r,abre=.32); r.tronco(-2); b=S_(t/2.4*TAU); q=.006*b
    r.mao('l',r.p('spine_03')+A(.10,-.40,-.22+q),(0,-.5,.85)); O=A(-.34,-.20,.17+q); z=un(A(-.28,.42,.86)); c=r.p('spine_03'); r.mao('r',c+O-z*.26,z); f=un(A(.94,0,.34)); r.ex['arma']=(np.stack([f,np.cross(z,f),z],1),c+O); r.gira('head',gr('x',-8))
def senta(t):
    a.mo('Sitting_Idle_Loop',t/2.4*40); martelo((-.02,-.50,.525),(0,.04,-1),(1,0,0),hr=-.30,hl=-.44,sr=-1,sl=-1,mundo=1.)
if __name__=='__main__':
    for n,f,d,l in(('parado',parado,2.4,1),('correr',correr,.62,1),('g1',g1,.64,0),('g2',g2,.64,0),('g3',g3,.64,0),('m1',terra,.64,0),('h2',cravado,.52,0),('h3',chama,.62,0),('h4',cura,.56,0),('h5',riste,.42,1),('h6',avatar,1.,0),('rola',rola,.44,0),('cai',cai,1.5,0),('sela',sela,2.4,1),('senta',senta,2.4,1)): a.fps=dict(h2=120).get(n) or 60 if n in 'g1 g2 g3 m1 h2 h3 h4 h6 rola'.split() else 30; PX.clear(); PQ.clear(); [f(d*i/20) for i in range(20)] if l else None; a.clipe(n,f,d,l,dict(correr=15.,h5=24.).get(n,0.))
    # o jogo mistura quadros vizinhos: confere quanto a junta abre no meio do caminho
    import leva
    for n,(L,fps,l) in a.C.items():
        pi=(0,)
        for i in range(len(L)-1):
            C={}
            for b in('spine_03','upperarm_l','lowerarm_l','hand_l','upperarm_r','lowerarm_r','hand_r'): q0,q1=[leva.quat(m[b][:3,:3]) for m in(L[i],L[i+1])]; q=q0+q1*(1 if q0@q1>0 else -1); q/=np.linalg.norm(q); x,y,z,w=q; C[b]=(A((1-2*(y*y+z*z),2*(x*y-z*w),2*(x*z+y*w)),(2*(x*y+z*w),1-2*(x*x+z*z),2*(y*z-x*w)),(2*(x*z-y*w),2*(y*z+x*w),1-2*(x*x+y*y))),(L[i][b][:3,3]+L[i+1][b][:3,3])/2)
            for s_ in 'lr':
                for f_,p_ in(('hand_','lowerarm_'),('lowerarm_','upperarm_')): j=r.J[f_+s_]; f=lambda b:C[b][0]@j+C[b][1]; pi=max(pi,(round(float(np.linalg.norm(f(f_+s_)-f(p_+s_))),3),i,f_+s_))
        print(n,pi,end=' | ')
    print('quadros, bytes',a.grava(heroi.M_+'dallarian.p3'))
