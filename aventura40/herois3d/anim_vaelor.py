"""Vaelor: conjura com a mao direita, orbe na palma esquerda (osso arma_l, flutua quando ele conjura); osso arma = livro da skin asa (na mao parado e correndo, paira ao lado do quadril enquanto conjura).
 Tabela do jogo ANH: h2 .42/.16 (teleporte), h3 .62/.30 (fenda), h4 .56/.30 (barreira), h5 1.5 (raio, laco), h6 1.0/.32 (ascensao); golpe comum e misseis .64/.30"""
import sys; from acao import *; import vaelor,heroi
B=vaelor.RACA; r=Rig(B); MO=moles(r.J,saia=.66,capa=1.20,cab=.56,tra=.34); a=Acao(r,MO,heroi.OSSOS); S_,C_=math.sin,math.cos; HD=r.J['head']
for n,k in(('capa1',dict(cai=.80,lim=40,k=95,am=12)),('capa2',dict(cai=.7,lim=24,k=70,am=10)),('capa3',dict(cai=.6,lim=24,k=60,am=9)),('cab2',dict(k=85,am=10,cai=.7,lim=34)),('cab3',dict(k=60,am=8,cai=.5,lim=28)),
  ('sol1',dict(pai='spine_03',p=(.43,.10,1.62),d=(0,0,-1),L=.95,k=55,am=8,cai=.85,lim=60)),('sol2',dict(pai='spine_03',p=(-.43,.10,1.62),d=(0,0,-1),L=.95,k=55,am=8,cai=.85,lim=60))): MO[n].update(k)
for n,s in(('tra_l',1),('tra_r',-1)): MO[n].update(p=(.10*s,-.10,HD[2]+.05),k=110,am=12,cai=.8,lim=24)
# ---- manto: saiaF acompanha a perna mais adiantada, saiaT a mais atrasada (tenda), E/D abrem para os lados
ANC=dict(saiaF=MO.pop('saiaF')['p'],saiaT=MO.pop('saiaT')['p'],saiaE=MO.pop('saiaE')['p'],saiaD=MO.pop('saiaD')['p'])
def manto(L,laco,mexe=0.,teto=(62,52),arr=0.,lado=34):
    """L = quadros (dict osso->4x4). mexe = ondulacao em graus; arr = arrasto para tras; teto = maximo frente/costas"""
    n=len(L); G=np.zeros((n,4)); N=np.zeros((n,4))
    for i,m in enumerate(L):
        P=m['pelvis']; I=np.linalg.inv(P); g=P[:3,:3].T@A(0,0,-1); pos=lambda b,j:(I@(m[b]@np.r_[r.J[j],1]))[:3]; K=[pos('calf_'+l,'calf_'+l) for l in 'lr']; T=[pos('foot_'+l,'foot_'+l) for l in 'lr']
        an=lambda q,o,e,f:math.degrees(math.atan2((q-A(*o))@A(*e)+f,max(.12,-(q-A(*o))[2])))
        N[i]=[max([an(k,ANC['saiaF'],(0,-1,0),.060) for k in K]+[an(t,ANC['saiaF'],(0,-1,0),.035) for t in T])-7,max([an(k,ANC['saiaT'],(0,1,0),.050) for k in K]+[an(t,ANC['saiaT'],(0,1,0),.030) for t in T])-9,max(an(K[0],ANC['saiaE'],(1,0,0),.050),an(T[0],ANC['saiaE'],(1,0,0),.03))-8,max(an(K[1],ANC['saiaD'],(-1,0,0),.050),an(T[1],ANC['saiaD'],(-1,0,0),.03))-8]
        h=lambda e:math.degrees(math.atan2(g@A(*e),-g[2])); w=TAU*i/n
        G[i]=[h((0,-1,0))-arr*.5,h((0,1,0))+arr+mexe*S_(2*w+.6),h((1,0,0))+mexe*.6*S_(2*w),h((-1,0,0))+mexe*.6*S_(2*w+2)]
    X=np.maximum(G,N); ix=lambda i:i%n if laco else min(max(i,0),n-1)
    for _ in range(3): X=np.array([X[ix(i-1)]*.3+X[i]*.45+X[ix(i+1)]*.25 for i in range(n)]); X=np.maximum(X,N-3)
    X[:,0]=np.minimum(X[:,0],teto[0]); X[:,1]=np.minimum(X[:,1],teto[1]); X[:,2:]=np.minimum(X[:,2:],lado)
    for i,m in enumerate(L):
        P=m['pelvis']
        for b,e,x in zip(('saiaF','saiaT','saiaE','saiaD'),(gr('x',1),gr('x',-1),gr('y',-1),gr('y',1)),X[i]):
            s=1 if b in('saiaT','saiaD') else -1; R=gr('x',-x if b=='saiaF' else x) if b in('saiaF','saiaT') else gr('y',-x if b=='saiaE' else x); p=A(*ANC[b]); M=np.eye(4); M[:3,:3]=R; M[:3,3]=p-R@p; m[b]=P@M
PC=A(*MO['capa1']['p'])
def clipe(nome,f,dur,laco=0,vento=0.,**k):
    n=max(1,int(round(dur*a.fps))) if laco else int(round(dur*a.fps))+1; L=[]
    for i in range(n): r.ex={}; f(i/a.fps if not laco else i/n*dur); L.append(r.mat())
    D=dict(MO); D.update({c:dict(MO[c],lim=14,am=24,k=150) for c in('capa1','capa2','capa3')}) if nome=='h2' else None; manto(L,laco,**k); molas(L,D,n/dur if laco else a.fps,bool(laco),vento)
    for m in L:   # a capa nunca entra na saia: se a saia de tras passou dela, ela sobe junto
        q=max(math.degrees(math.atan2(y-PC[1],PC[2]-z)) for y,z in((m['saiaT']@A(0,y0,z0,1))[1:3] for y0,z0 in((.30,.36),(.26,.62),(.22,.88)))); d=m['capa1'][:3,:3]@A(0,0,-1); p=(m['spine_03']@np.r_[PC,1])[:3]; f=q-11-math.degrees(math.atan2(d[1],-d[2]))
        if f>0:
            R=np.eye(4); R[:3,:3]=gr('x',f); R[:3,3]=p-R[:3,:3]@p
            for b in('capa1','capa2','capa3'): m[b]=R@m[b]
        for b in a.os:
            if b not in m: m[b]=m['spine_03']
    a.C[nome]=(L,n/dur if laco else a.fps,laco)
BL={l:r.J['foot_'+l]-r.J['ball_'+l] for l in 'lr'}
def pe(l,v):
    """planta do pe: v=(x,y,z,giro para fora,calcanhar levantado) na bola do pe"""
    g=1 if l=='l' else -1; x,y,z,gz,cal=v; R=gr('z',g*gz)@gr('x',cal); al=A(x*g,y,z+r.J['ball_'+l][2])+R@BL[l]; r.perna(l,al,R); r.gira('ball_'+l,gr('z',g*gz)@gr('x',cal*.25)@r.T['ball_'+l][0].T)
def limpa():
    for b in ORD: M,t=r.T[b]; U,_,V=np.linalg.svd(M); R=U@V; h=r.J[b]; r.T[b]=(R,M@h+t-R@h)
def mao_(l,c,d,n,po=None): r.mao(l,c,palma=(d,n),po=po); limpa()
# livro: na mao direita, encostado na palma
def livro_mao(): r.arma('arma','r'); M,c=r.ex['arma']; r.ex['arma']=(M,c+M@A(-.050,.006,0))
LIV=None
def livro_solto(b=0.,fora=0.):
    R,t=r.T['pelvis']; M,c=LIV; r.ex['arma']=(R@M,R@c+t+A(-fora,0,.02*b+fora*.4))
def orbe(of=(0,0,0),g=0.,tomba=0.):
    r.ex['arma_l']=(gr('x',tomba)@gr('z',g),r.p('hand_l',r.punho('l'))+A(*of))
def astros(b1=0.,b2=0.,sobe=0.,fora=0.):
    R,t=r.T['spine_03']
    for l,g,b in(('l',1,b1),('r',-1,b2)): r.ex['asa_'+l]=(R,t+A(g*fora,0,.018*b+sobe))
B0=dict(q=(0,.0,-.020),qr=0.,qz=-12.,tx=-4.,ty=0.,tz=-3.,hx=-7.,hz=13.,pl=(.155,-.12,0,16,0),pr=(.150,.06,0,30,0),
 mr=(-.345,-.050,-.475),dr=(-.02,-.34,-1),nr=(1,.25,-.10),ml=(.325,-.315,-.190),dl=(.42,-.88,.10),nl=(-.05,-.14,1),ol=(0,0,0),og=0.,as_=0.,af=0.,g=0.,lf=0.)
def corpo_(q,fase=0.,mao_livro=0,b=0.):
    a.mo('Idle_Loop',fase); r.move((0,0,r.J['pelvis'][2]-r.p('pelvis')[2])); r.gira('pelvis',gr('z',q['qz'])@gr('x',q['qr']),q['q'])
    for l in 'lr': pe(l,q['p'+l])
    r.tronco(q['tx'],q['ty'],q['tz'],.75); r.gira('head',gr('z',q['hz'])@gr('x',q['hx'])); limpa(); c=r.p('spine_03')
    for l in 'rl': mao_(l,c+A(*q['m'+l]),q['d'+l],q['n'+l])
    orbe(q['ol'],q['og']); livro_mao() if mao_livro else livro_solto(b,q['lf']); astros(b,-b,q['as_'],q['af'])
    if q['g']:
        R=gr('z',q['g']); r.T={k:(R@M,R@t) for k,(M,t) in r.T.items()}; r.ex={k:(R@M,R@t) for k,(M,t) in r.ex.items()}
def golpe(tab,fim=None): return lambda t:corpo_(chaves([(0,B0)]+tab,t))
def parado(t):
    w=t/2.4*TAU; b=S_(w); q=dict(B0); q.update(q=(.006*S_(w+1),0,-.020-.005*b),tx=-4+1.3*b,hz=13+4*S_(w),ml=A(*B0['ml'])+A(0,0,.010*S_(w-.6)),ol=(0,0,.006+.006*S_(w-1.1)),og=16*S_(w),mr=A(*B0['mr'])+A(.008*S_(w),.010*C_(w),.006*b),dr=A(*B0['dr'])+A(.08*S_(w),.08*C_(w),0)); corpo_(q,t/2.4*60,1,S_(w))
P0_=Rig(B).pose('Idle_Loop',0).copia()
def passo(w):
    """passada mais curta e de tronco erguido: quem corre de manto"""
    r.mistura(P0_,lambda b:w if b[:5] in('thigh','calf_') else .25 if b=='pelvis' else 0.); limpa(); a.chao(.02*abs(1))
def correr(t):
    u=t/.62; w=u*TAU; a.mo('Jog_Fwd_Loop',u*23); passo(.24); r.tronco(-11,0,0,.8); r.gira('head',gr('x',-13)); limpa(); b=S_(2*w)
    mao_('l',r.peito((.315,-.300+.012*S_(w),-.215+.010*b)),(.40,-.90,.12),(-.05,-.12,1)); p=r.p('hand_r',r.punho('r')); c=r.p('spine_03'); d=p-c; d[0]=min(d[0],-.33); d[2]=min(d[2],-.24); fa=un(r.p('hand_r')-r.p('lowerarm_r')); mao_('r',c+d,fa+A(0,-.15,-.25),(1,.15,-.05)); orbe((0,0,.012+.008*b),12*S_(w)); livro_mao(); astros(.6*b,-.6*b)
# 1: mao recolhe ao lado da orelha e empurra a palma para a frente
g1=golpe([(.12,dict(q=(-.01,.06,-.055),qz=-34,tz=-26,tx=-7,hz=48,hx=-5,pl=(.155,-.16,.03,10,-6),pr=(.16,.10,0,38,0),mr=(-.300,.060,.150),dr=(-.15,-.10,1),nr=(.1,-1,.1),ml=(.300,-.400,-.080),ol=(0,0,.08),og=30)),
 (.19,dict(mr=(-.290,.040,.170),ol=(0,0,.11))),
 (.30,dict(q=(.01,-.11,-.085),qz=14,tz=20,tx=9,hz=-20,hx=-13,pl=(.155,-.36,0,8,0),pr=(.16,.10,0,34,24),mr=(-.030,-.600,.100),dr=(-.05,-.45,1),nr=(0,-1,-.1),ml=(.380,-.100,-.170),dl=(.75,-.6,.1),ol=(0,0,.05),og=120,lf=.05)),
 (.35,dict(mr=(-.030,-.565,.125),og=150)),(.45,dict(mr=(-.030,-.590,.105),og=170)),(.64,dict(B0,og=180,q=(0,-.03,-.03),pl=(.155,-.22,0,14,0)))])
# 2: corte com as costas da mao, da esquerda para a direita
g2=golpe([(.13,dict(q=(.02,.04,-.06),qz=20,tz=28,tx=3,hz=-36,pr=(.15,-.06,.02,20,0),pl=(.155,-.10,0,20,0),mr=(.150,-.270,.060),dr=(.75,-.10,.55),nr=(.35,.85,-.2),ml=(.350,-.220,-.240),ol=(0,0,.06),og=-30)),
 (.20,dict(mr=(.165,-.255,.085),ol=(0,0,.09))),
 (.30,dict(q=(-.02,-.10,-.08),qz=-14,tz=-10,tx=7,hz=18,hx=-12,pr=(.15,-.28,0,14,0),pl=(.16,.10,0,18,22),mr=(-.190,-.580,.100),dr=(-.25,-.95,.35),nr=(.70,-.25,.60),ml=(.300,-.360,-.150),og=-120,lf=.08)),
 (.40,dict(q=(-.03,-.09,-.07),qz=-26,tz=-26,hz=38,mr=(-.480,-.330,.160),dr=(-.75,-.55,.50),nr=(.55,-.55,.60),og=-160)),(.48,dict(mr=(-.500,-.290,.150))),(.64,dict(B0,og=-180,pr=(.15,-.06,0,26,0),pl=(.155,-.04,0,16,0)))])
# 3: junta o orbe ao peito entre as duas maos e lanca a energia com as duas palmas
g3=golpe([(.13,dict(q=(0,.04,-.11),qz=-4,tz=-6,tx=13,hz=6,hx=-8,mr=(-.150,-.235,.040),dr=(.15,-.55,.80),nr=(.90,-.10,-.35),ml=(.130,-.250,-.110),dl=(-.25,-.95,.15),nl=(-.25,0,1),ol=(-.06,0,.03),og=90)),
 (.20,dict(q=(0,.05,-.12),mr=(-.150,-.215,.060),og=150)),
 (.30,dict(q=(0,-.13,-.09),qz=2,tz=2,tx=12,hz=-4,hx=-16,pl=(.16,-.40,0,10,0),pr=(.16,.10,0,30,28),mr=(-.130,-.560,.090),dr=(-.35,-.35,.9),nr=(.15,-1,0),ml=(.130,-.560,.060),dl=(.35,-.35,.9),nl=(-.15,-1,0),ol=(-.13,-.11,-.05),og=270,lf=.06)),
 (.36,dict(mr=(-.160,-.530,.110),ml=(.160,-.530,.080),og=310)),(.45,dict(mr=(-.200,-.520,.090),ml=(.200,-.500,.040),og=330)),(.64,dict(B0,og=360,q=(0,-.04,-.04),pl=(.155,-.26,0,14,0)))])
# Misseis Arcanos: a mao desenha um leque por cima da cabeca
m1=golpe([(.12,dict(q=(.02,.03,-.12),qz=22,tz=28,tx=12,hz=-32,mr=(.130,-.330,-.260),dr=(.65,-.55,-.50),nr=(.25,.75,-.55),ml=(.360,-.200,-.200),ol=(0,0,.05),og=-40)),
 (.21,dict(q=(0,-.03,-.03),qz=6,tz=8,tx=-4,hz=-6,hx=-12,mr=(.020,-.400,.430),dr=(.35,-.25,.9),nr=(.1,-1,-.1),ml=(.370,-.310,-.040),ol=(0,0,.12),og=-120,pl=(.155,-.28,.03,10,0))),
 (.30,dict(q=(-.01,-.09,-.05),qz=-10,tz=-8,tx=-2,hz=14,hx=-15,pl=(.155,-.34,0,10,0),pr=(.155,.08,0,32,22),mr=(-.290,-.440,.370),dr=(-.35,-.40,.90),nr=(-.1,-1,-.25),ml=(.380,-.330,.040),ol=(0,0,.15),og=-200,lf=.10)),
 (.41,dict(q=(-.02,-.08,-.05),qz=-24,tz=-22,tx=3,hz=34,mr=(-.540,-.190,.130),dr=(-.85,-.40,.35),nr=(-.1,-.75,-.6),og=-290)),(.48,dict(mr=(-.545,-.170,.100),og=-320)),(.64,dict(B0,og=-360,pl=(.155,-.20,0,14,0)))])
# Teleporte: recolhe o manto e gira sobre si; some em .15 e aparece abrindo os bracos
h2=golpe([(.07,dict(q=(0,.01,-.10),g=40,tx=10,tz=12,qz=0,hz=0,mr=(-.02,-.30,-.02),dr=(.8,-.35,.45),nr=(.2,.9,-.1),ml=(.10,-.30,-.14),dl=(-.6,-.75,.1),nl=(0,0,1),ol=(0,0,.02),pl=(.10,-.07,0,8,10),pr=(.10,.05,0,8,16))),
 (.16,dict(q=(0,0,-.06),g=180,tx=4,tz=4,mr=(.02,-.28,.02),pl=(.09,-.05,0,6,24),pr=(.09,.04,0,6,24))),
 (.27,dict(q=(0,-.01,-.02),g=300,tx=-8,tz=-6,hx=-12,mr=(-.44,-.22,-.16),dr=(-.75,-.5,-.1),nr=(-.1,-.3,-1),ml=(.43,-.24,.02),dl=(.7,-.6,.2),nl=(0,0,1),ol=(0,0,.10),og=120,lf=.08,pl=(.14,-.11,0,12,8),pr=(.14,.06,0,24,10))),
 (.35,dict(g=352,mr=(-.46,-.16,-.22),q=(0,0,-.035))),(.42,dict(B0,g=360,og=180,mr=(-.40,-.10,-.38)))])
# Fenda do Vazio: comprime o vazio ao lado do quadril, empurra e rasga o espaco com as duas maos
h3=golpe([(.16,dict(q=(-.03,.05,-.14),qz=-30,tz=-30,tx=9,hz=46,hx=-8,pl=(.16,-.16,0,10,0),pr=(.17,.12,0,38,0),mr=(-.260,-.200,.060),dr=(.30,-.90,-.1),nr=(.15,.05,-1),ml=(-.110,-.290,-.220),dl=(-.85,-.45,.0),nl=(0,0,1),ol=(-.02,0,.01),og=120)),
 (.22,dict(mr=(-.270,-.180,.040),og=200)),
 (.30,dict(q=(.01,-.13,-.10),qz=8,tz=10,tx=12,hz=-10,hx=-16,pl=(.16,-.42,0,8,0),pr=(.16,.12,0,32,26),mr=(-.060,-.580,.100),dr=(-.25,-.50,.85),nr=(.3,-1,0),ml=(.070,-.570,.040),dl=(.25,-.50,.85),nl=(-.3,-1,0),ol=(-.06,-.12,-.06),og=360,lf=.08)),
 (.44,dict(q=(0,-.10,-.08),qz=0,tz=0,tx=2,hz=0,hx=-16,mr=(-.440,-.360,.140),dr=(-.45,-.85,.35),nr=(-.80,-.35,.1),ml=(.440,-.360,.100),dl=(.45,-.85,.25),nl=(.1,-.3,1),ol=(0,0,.10),og=440)),(.50,dict(mr=(-.450,-.340,.130))),(.62,dict(B0,og=540,pl=(.155,-.24,0,14,0)))])
# Barreira de Prisma: os bracos desenham um circulo de baixo para cima
h4=golpe([(.11,dict(q=(0,.01,-.12),qz=0,tz=0,tx=12,hz=0,hx=-2,mr=(.040,-.350,-.300),dr=(.60,-.45,-.65),nr=(.2,.6,-.7),ml=(.020,-.380,-.260),dl=(-.75,-.6,-.1),nl=(0,0,1),ol=(0,0,.03),og=60)),
 (.20,dict(q=(0,-.01,-.03),tx=-3,mr=(-.380,-.380,-.060),dr=(-.55,-.80,.20),nr=(-.1,-.55,.80),ml=(.380,-.380,-.040),dl=(.55,-.8,.2),nl=(0,-.2,1),ol=(0,0,.08),og=150)),
 (.30,dict(q=(0,0,.03),tx=-13,hx=-20,pl=(.155,-.12,0,16,22),pr=(.155,.03,0,24,22),mr=(-.420,-.140,.440),dr=(-.30,-.20,.95),nr=(.45,-.85,.1),ml=(.420,-.140,.420),dl=(.70,-.45,.40),nl=(0,0,1),ol=(0,0,.10),og=300,as_=.06,af=.03,lf=.12)),
 (.42,dict(tx=-15,hx=-22,mr=(-.440,-.110,.440),ml=(.440,-.110,.420),og=390)),(.56,dict(B0,og=540))])
# Raio Arcano: apoiado na perna da frente, as duas palmas seguram o feixe
def raio(t):
    w=t/1.5*TAU; x=S_(9*w)*.006; y=S_(7*w+1)*.007; z=S_(2*w); corpo_(dict(B0,q=(0,-.10+.006*z,-.115),qz=2,tx=15+1.2*z,tz=0,hx=-20,hz=0,pl=(.17,-.40,0,12,0),pr=(.17,.20,0,34,30),mr=(-.120+x,-.530+y,.075),dr=(-.45,-.35,.85),nr=(.25,-1,-.05),ml=(.120+x,-.530+y,.055),dl=(.45,-.35,.85),nl=(-.25,-1,.05),ol=(-.12,-.11,-.075),og=t/1.5*360,lf=.10+.01*z,as_=.03,af=.02),0,0,z)
# Ascensao Arcana: recolhe tudo e abre os bracos, erguido na ponta dos pes
h6=golpe([(.14,dict(q=(0,.02,-.25),qr=4,qz=0,tz=0,tx=24,hz=0,hx=4,pl=(.17,-.14,0,20,0),pr=(.17,.03,0,26,8),mr=(.060,-.300,-.150),dr=(.70,-.25,.60),nr=(.1,.95,0),ml=(-.010,-.330,-.240),dl=(-.8,-.5,.1),nl=(0,0,1),ol=(0,0,.03),og=90)),
 (.22,dict(q=(0,0,-.10),tx=6,mr=(-.240,-.360,.020),ml=(.240,-.360,.000),og=160)),
 (.32,dict(q=(0,0,.045),qr=-3,tx=-18,hx=-26,pl=(.13,-.10,0,16,30),pr=(.13,.0,0,20,32),mr=(-.540,-.110,.260),dr=(-.85,-.20,.45),nr=(.1,-.45,.9),ml=(.540,-.110,.260),dl=(.85,-.2,.35),nl=(0,-.1,1),ol=(0,0,.16),og=300,as_=.12,af=.05,lf=.16)),
 (.52,dict(tx=-21,hx=-28,mr=(-.550,-.080,.310),ml=(.550,-.080,.310),ol=(0,0,.20),og=470)),(.76,dict(tx=-19,hx=-26,q=(0,0,.04),mr=(-.540,-.100,.280),ol=(0,0,.17),og=620)),(1.0,dict(B0,og=720))])
def rola(t): a.mo('Roll',tempo([(0,3),(.44,30)],t),1.); limpa(); orbe(); livro_mao(); astros()
def cai(t):
    a.mo('Death01',min(57,t*38),.35); limpa(); livro_mao(); astros(0,0,-.5*sm(t/1.)); orbe(); M,c=r.ex['arma_l']
    if t<=.3: cai.c=c.copy()
    else:   # o orbe escapa da mao, quica e rola
        u=t-.3; z=cai.c[2]-4.9*u*u; t1=math.sqrt(max(cai.c[2]-.02,0)/4.9); v=u-t1; z=z if v<0 else max(.02,.02+.9*v-4.9*v*v); x=min(u,1.)*.30; r.ex['arma_l']=(gr('x',u*200),A(cai.c[0]+x*1.5,cai.c[1]-x*.6,z))
def sela(t):
    b=S_(t/2.4*TAU); a.mo('Idle_Loop',t/2.4*60); pernas_sela(r,abre=.32); r.tronco(-3); limpa(); c=r.p('spine_03'); mao_('r',c+A(-.10,-.40,-.24+.005*b),(.35,-.8,-.3),(.7,.2,-.7)); mao_('l',c+A(.345,-.285,-.150+.008*b),(.42,-.88,.10),(-.05,-.14,1)); orbe((0,0,.010+.006*b),14*b); livro_mao(); astros(b,-b); r.gira('head',gr('x',-9))
def senta(t):
    b=S_(t/2.4*TAU); a.mo('Sitting_Idle_Loop',t/2.4*40); limpa(); c=r.p('spine_03'); mao_('l',c+A(.28,-.34,-.190+.006*b),(.35,-.9,.10),(-.05,-.14,1)); orbe((0,0,.02+.012*b),14*b); livro_mao(); astros(b,-b)
corpo_(dict(B0),0,1); _R,_t=r.T['pelvis']; _M,_c=r.ex['arma']; LIV=(_R.T@_M,_R.T@(_c-_t))
if __name__=='__main__':
    for n,f,d,l in(('parado',parado,2.4,1),('correr',correr,.62,1),('g1',g1,.64,0),('g2',g2,.64,0),('g3',g3,.64,0),('m1',m1,.64,0),('h2',h2,.42,0),('h3',h3,.62,0),('h4',h4,.56,0),('h5',raio,1.5,1),('h6',h6,1.,0),('rola',rola,.44,0),('cai',cai,1.5,0),('sela',sela,2.4,1),('senta',senta,2.4,1)): a.fps=60 if n=='h2' else 30; clipe(n,f,d,l,dict(correr=3.,h5=3.).get(n,0.),**dict(correr=dict(mexe=4.,arr=7.,teto=(50,46)),h5=dict(mexe=3.,arr=12.),sela=dict(teto=(48,40),lado=26),senta=dict(teto=(48,40))).get(n,{}))
    print('quadros, bytes',a.grava(heroi.M_+'vaelor.p3'))
