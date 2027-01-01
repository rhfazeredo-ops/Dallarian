"""Murgash: cajado na mao esquerda (osso arma_l), chama viva na palma direita (osso arma). Velho pesado: apoia-se no cajado, inclina o corpo todo para conjurar.
 Tabela do jogo ANH: h2 dreno (laco), h3 maldicao .66/.33, h4 crava o cajado .60/.30, h5 passo da sombra .42, h6 forma demoniaca 1.0/.32; golpe comum e orbe (m1) .64, saem em .30
 Chaves: q quadril (desloca), qr/qz inclina/gira; tx ty tz tronco; hx hz cabeca; pl/pr pes; mr dr nr mao direita (posicao a partir do peito, dedos, palma); cajado: ml posicao a partir do peito, mg posicao no mundo, k = 1 usa mg (plantado), zc direcao do cabo, sob = quanto a mao desce no cabo, fr = para onde olha a cabeca do cajado"""
import sys; from acao import *; import murgash,heroi
B=murgash.RACA; r=Rig(B); J=r.J; MO=moles(J,saia=.60,capa=1.10,cab=.36,tra=.34); a=Acao(r,MO,heroi.OSSOS); S_,C_=math.sin,math.cos; HD=J['head']
for n,k in(('capa1',dict(cai=.80,lim=40,k=95,am=12)),('capa2',dict(cai=.7,lim=24,k=70,am=10)),('capa3',dict(cai=.6,lim=24,k=60,am=9)),
  ('cab2',dict(p=(0,-.170,HD[2]-.045),d=un((0,-.10,-1)),L=.17,k=120,am=13,cai=.55,lim=42)),('cab3',dict(p=(0,-.190,HD[2]-.215),d=(0,0,-1),L=.19,k=85,am=10,cai=.45,lim=26))): MO[n].update(k)
for n,s in(('tra_l',1),('tra_r',-1)): MO[n].update(p=(.10*s,-.115,HD[2]+.05),d=un((0,-.12,-1)),L=.38,k=110,am=12,cai=.7,lim=36)
# mangas largas (negro, carmesim): penduradas no antebraco, caem sempre para baixo
for n,l,s in(('sol1','l',1),('sol2','r',-1)): MO[n].update(pai='lowerarm_'+l,p=A(s*.70,.065,J['hand_l'][2]-.05),d=(0,0,-1),L=.50,k=130,am=17,cai=.97,lim=100)
ANC=dict(saiaF=MO.pop('saiaF')['p'],saiaT=MO.pop('saiaT')['p'],saiaE=MO.pop('saiaE')['p'],saiaD=MO.pop('saiaD')['p'])
def manto(L,laco,mexe=0.,teto=(62,52),arr=0.,lado=34):
    """L = quadros (dict osso->4x4). mexe = ondulacao em graus; arr = arrasto para tras; teto = maximo frente/costas"""
    n=len(L); G=np.zeros((n,4)); N=np.zeros((n,4))
    for i,m in enumerate(L):
        P=m['pelvis']; I=np.linalg.inv(P); g=P[:3,:3].T@A(0,0,-1); pos=lambda b,j:(I@(m[b]@np.r_[r.J[j],1]))[:3]; K=[pos('calf_'+l,'calf_'+l) for l in 'lr']; T=[pos('foot_'+l,'foot_'+l) for l in 'lr']
        an=lambda q,o,e,f:math.degrees(math.atan2((q-A(*o))@A(*e)+f,max(.12,-(q-A(*o))[2])))
        N[i]=[max([an(k,ANC['saiaF'],(0,-1,0),.075) for k in K]+[an(t,ANC['saiaF'],(0,-1,0),.035) for t in T])-7,max([an(k,ANC['saiaT'],(0,1,0),.050) for k in K]+[an(t,ANC['saiaT'],(0,1,0),.030) for t in T])-9,max(an(K[0],ANC['saiaE'],(1,0,0),.050),an(T[0],ANC['saiaE'],(1,0,0),.03))-8,max(an(K[1],ANC['saiaD'],(-1,0,0),.050),an(T[1],ANC['saiaD'],(-1,0,0),.03))-8]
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
def gira_(M,p,R): N=np.eye(4); N[:3,:3]=R; N[:3,3]=p-R@p; return N@M
PEITO=-.215   # frente do peito vestido, no descanso
def barba(L):
    """barba e trancas nunca entram no peito"""
    for m in L:
        I=np.linalg.inv(m['spine_03']); ax=m['spine_03'][:3,:3]@A(1,0,0)
        for o,fs in(('cab2',('cab2','cab3')),('cab3',('cab3',)),('tra_l',('tra_l',)),('tra_r',('tra_r',))):
            q=MO[o]; a_=(m[o]@np.r_[A(*q['p']),1])[:3]; A_=(I@np.r_[a_,1])[:3]
            for _ in range(4):
                e=(I@m[o]@np.r_[A(*q['p'])+un(q['d'])*q['L'],1])[:3]; f=e[1]-(PEITO+(.012 if o[0]=='t' else 0)+.10*max(0,abs(e[0])-.08))
                if f<=.002: break
                R=eixo(ax,-min(.6,f/max(.10,A_[2]-e[2])))
                for b in fs: m[b]=gira_(m[b],a_,R)
VEN={}
def fogo(L,laco,fps,nome):
    """a chama nasce na palma, sobe sempre e fica para tras quando a mao corre"""
    n=len(L); ix=(lambda i:i%n) if laco else (lambda i:min(max(i,0),n-1)); H=J['hand_r']; pu=r.punho('r')+A(-.012,-.012,0); P=np.array([(m['hand_r']@np.r_[pu,1])[:3] for m in L]); N=np.array([m['hand_r'][:3,:3]@A(0,0,-1) for m in L]); V=np.array([(P[ix(i+1)]-P[ix(i-1)])*fps/2 for i in range(n)])
    for _ in range(2): V=np.array([V[ix(i-1)]*.3+V[i]*.4+V[ix(i+1)]*.3 for i in range(n)])
    vx=A(*VEN.get(nome,(0,0,0)))
    for i,m in enumerate(L):
        w=TAU*(i/n*max(1,round(n/fps*1.6)) if laco else i/fps*1.6); u=A(0,0,1.)-np.clip(V[i]*.17,-.9,.9)+vx+A(.06*S_(w),.05*C_(w),0)+N[i]*.30; u[2]=max(u[2],.30); z=un(u); x=un(A(1,0,0)-z*z[0]); R=np.stack([x,np.cross(z,x),z],1)@gr('z',10*S_(w+1)); t=i/fps; d=N[i]*.012
        if nome in('g1','g3','m1'): d=d+A(0,-.14,.02)*math.exp(-((t-.315)/.035)**2)
        if nome=='cai' and t>.40: R=m['spine_03'][:3,:3]; M=np.eye(4); M[:3,:3]=R; M[:3,3]=(m['spine_03']@np.r_[0,.01,J['spine_03'][2]-.12,1])[:3]; m['arma']=M; continue
        M=np.eye(4); M[:3,:3]=R; M[:3,3]=P[i]+d; m['arma']=M
def clipe(nome,f,dur,laco=0,vento=0.,**k):
    n=max(1,int(round(dur*a.fps))) if laco else int(round(dur*a.fps))+1; L=[]
    for i in range(n): r.ex={}; f(i/a.fps if not laco else i/n*dur); L.append(r.mat())
    fps=n/dur if laco else a.fps; manto(L,laco,**k); molas(L,MO,fps,bool(laco),vento); barba(L); fogo(L,laco,fps,nome)
    def ang(m): d=m['capa1'][:3,:3]@A(0,0,-1); return math.degrees(math.atan2(d[1],-d[2]))
    def ergue(m,f):
        p=(m['spine_03']@np.r_[PC,1])[:3]
        for b in('capa1','capa2','capa3'): m[b]=gira_(m[b],p,gr('x',f))
    def minimo(m): return max(math.degrees(math.atan2(y-PC[1],PC[2]-z)) for y,z in((m['saiaT']@A(0,y0,z0,1))[1:3] for y0,z0 in((.30,.36),(.27,.62),(.24,.88))))-11
    if nome=='correr':   # capa corre estendida para tras, so ondula; nao bate asa
        an=np.array([ang(m) for m in L]); mi=np.array([minimo(m) for m in L]); me=max(34.,mi.max()-12); k=len(L); print('capa na corrida',round(me),mi.round().tolist())
        for i_,m in enumerate(L): ergue(m,me+.10*(an[i_]-an.mean())+3*S_(2*TAU*i_/k)-an[i_]); q=m['capa2'][:3,:3]; R=m['capa1'][:3,:3]; p=(m['capa1']@np.r_[A(*MO['capa2']['p']),1])[:3]; x=rot(q@A(0,0,-1),un(R@A(0,0,-1)*.8+q@A(0,0,-1)*.2)); [m.__setitem__(b,gira_(m[b],p,x)) for b in('capa2','capa3')]
    for m in L:   # a capa nunca entra na saia
        f_=minimo(m)-ang(m)
        if f_>0 and nome!='correr': ergue(m,f_)
        for b in a.os:
            if b not in m: m[b]=m['spine_03']
    a.C[nome]=(L,fps,laco)
def ombros():
    """osso da ombreira: segue a clavicula e parte do giro do braco, sem torcer"""
    for l,g in(('l',1),('r',-1)):
        Rc,Ru=r.T['clavicle_'+l][0],r.T['upperarm_'+l][0]; d0,d1=Rc@A(g,0,0),Ru@A(g,0,0); ax=np.cross(d0,d1); an=math.atan2(np.linalg.norm(ax),d0@d1); R=(eixo(ax,an*.45) if an>1e-4 else np.eye(3))@Rc; r.ex['asa_'+l]=(R,r.p('upperarm_'+l)-R@J['upperarm_'+l])
BL={l:J['foot_'+l]-J['ball_'+l] for l in 'lr'}
def pe(l,v):
    """planta do pe: v=(x,y,z,giro para fora,calcanhar levantado) na bola do pe"""
    g=1 if l=='l' else -1; x,y,z,gz,cal=v; R=gr('z',g*gz)@gr('x',cal); al=A(x*g,y,z+J['ball_'+l][2])+R@BL[l]; r.perna(l,al,R); r.gira('ball_'+l,gr('z',g*gz)@gr('x',cal*.25)@r.T['ball_'+l][0].T)
def limpa():
    for b in ORD: M,t=r.T[b]; U,_,V=np.linalg.svd(M); R=U@V; h=J[b]; r.T[b]=(R,M@h+t-R@h)
def cajado(c,z,sob=0.,fr=0.,po=None):
    """fecha a mao esquerda no cabo em c (mundo), cabo apontando para z; o cajado vai com a mao"""
    z=un(z); r.mao('l',c,z=z,po=po); limpa(); p=r.p('hand_l',r.punho('l')); z=r.T['hand_l'][0]@A(0,-1,0); f=A(S_(rad(fr)),-C_(rad(fr)),0); y=-(f-z*(f@z)); y=un(y) if np.linalg.norm(y)>.15 else un(A(0,0,1)-z*z[2]); r.ex['arma_l']=(np.stack([np.cross(y,z),y,z],1),p+z*sob)
ZG=1.245
B0=dict(q=(0,0,-.022),qr=0.,qz=-8.,tx=-1.,ty=0.,tz=-5.,hx=-8.,hz=11.,pl=(.175,-.13,0,18,0),pr=(.185,.06,0,32,0),
 mr=(-.445,-.305,.010),dr=(-.55,-.82,.16),nr=(.12,-.12,1),ml=(.46,-.27,-.10),mg=(.525,-.255,ZG),k=1.,zc=(.045,-.02,1),sob=0.,fr=8.,g=0.)
def corpo_(q,fase=0.):
    a.mo('Idle_Loop',fase); r.move((0,0,J['pelvis'][2]-r.p('pelvis')[2])); r.gira('pelvis',gr('z',q['qz'])@gr('x',q['qr']),q['q'])
    for l in 'lr': pe(l,q['p'+l])
    r.tronco(q['tx'],q['ty'],q['tz'],.75); r.gira('head',gr('z',q['hz'])@gr('x',q['hx'])); limpa(); c=r.p('spine_03')
    r.mao('r',c+A(*q['mr']),palma=(q['dr'],q['nr'])); limpa(); cajado((c+A(*q['ml']))*(1-q['k'])+A(*q['mg'])*q['k'],q['zc'],q['sob'],q['fr']); ombros()
    if q['g']: R=gr('z',q['g']); r.T={k:(R@M,R@t) for k,(M,t) in r.T.items()}; r.ex={k:(R@M,R@t) for k,(M,t) in r.ex.items()}
def golpe(tab): return lambda t:corpo_(chaves([(0,B0)]+tab,t))
def parado(t):
    """apoiado no cajado; a mao da chama sobe e desce com a respiracao, a cabeca acompanha o fogo"""
    w=t/2.4*TAU; b=S_(w); q=dict(B0); q.update(q=(.008*S_(w+1),0,-.022-.006*b),tx=-1+1.6*b,hz=11-7*S_(w-.4),hx=-8+1.5*b,mr=A(*B0['mr'])+A(.006*C_(w),.008*b,.016*S_(w-.5)),dr=A(*B0['dr'])+A(0,0,.07*S_(w-.5))); corpo_(q,t/2.4*60)
P0_=Rig(B).pose('Idle_Loop',0).copia()
def passo(w): r.mistura(P0_,lambda b:w if b[:5] in('thigh','calf_') else .40 if b=='pelvis' else .60 if b[:5]=='spine' else 0.); limpa(); a.chao(.02)
def correr(t):
    """cajado quase deitado ao lado do corpo, uma mao no meio; a chama vai protegida na frente"""
    u=t/.62; w=u*TAU; a.mo('Jog_Fwd_Loop',u*23); passo(.16); r.tronco(3,0,0,.9); r.gira('head',gr('x',-10)); limpa(); b=S_(2*w); c=r.p('spine_03'); sw=S_(w)
    r.mao('r',c+A(-.34,-.34+.030*sw,-.11+.016*b),palma=((-.25,-.95,.18),(.10,-.15,1))); limpa(); cajado(c+A(.455,-.02-.060*sw,-.40+.012*b),(-.03,-1,.20+.03*sw),.16,0,po=r.dpeito((.55,.9,-.3))); ombros()
# 1: apoia no cajado, recolhe a chama ao lado da orelha e empurra a palma para a frente
g1=golpe([(.12,dict(q=(-.02,.07,-.055),qz=-34,tz=-26,tx=-8,hz=50,hx=-6,pl=(.17,-.18,.03,12,-6),pr=(.19,.11,0,38,0),mr=(-.370,.050,.150),dr=(-.25,-.15,1),nr=(.1,-1,.15),zc=(.06,.04,1))),(.19,dict(mr=(-.365,.035,.170))),
 (.30,dict(q=(.02,-.12,-.095),qz=14,tz=22,tx=11,hz=-22,hx=-14,pl=(.18,-.38,0,10,0),pr=(.19,.11,0,34,26),mr=(-.060,-.620,.080),dr=(-.08,-.45,1),nr=(0,-1,-.1),zc=(.03,-.09,1))),(.36,dict(mr=(-.065,-.585,.100))),(.46,dict(mr=(-.080,-.600,.080),qz=16)),(.64,dict(B0,q=(0,-.04,-.035),pl=(.175,-.24,0,16,0)))])
# 2: o cajado desce por cima e aponta: a cabeca dele cospe a seta
g2=golpe([(.13,dict(q=(.01,.07,-.045),qz=24,tz=22,tx=-10,hz=-38,hx=-2,k=0.,ml=(.34,.02,.20),zc=(.20,.55,.95),sob=-.10,pl=(.18,-.10,.04,20,0),pr=(.19,.10,0,30,0),mr=(-.36,-.36,-.06),dr=(-.15,-.95,.2))),(.20,dict(ml=(.33,.04,.24),zc=(.22,.66,.85))),
 (.27,dict(ml=(.26,-.30,.20),zc=(.06,-.35,1.),q=(.0,-.04,-.06))),(.31,dict(q=(0,-.14,-.11),qz=-12,tz=-20,tx=16,hz=24,hx=-16,pl=(.18,-.42,0,8,0),pr=(.19,.12,0,36,28),ml=(.17,-.47,-.03),zc=(-.10,-1,.34),mr=(-.50,-.06,-.02),dr=(-.85,-.35,.1),nr=(.1,-.2,1))),(.37,dict(ml=(.17,-.455,.0),zc=(-.10,-1,.42))),(.47,dict(ml=(.17,-.46,-.02),zc=(-.10,-1,.36))),(.64,dict(B0,k=.6,sob=-.03,q=(0,-.05,-.04),pl=(.175,-.24,0,16,0)))])
# 3: bate o pe do cajado no chao e atira a chama de baixo para cima
g3=golpe([(.13,dict(q=(-.01,.04,-.10),qz=-26,tz=-28,tx=14,hz=44,hx=-10,mg=(.50,-.28,ZG+.16),mr=(-.40,.10,-.36),dr=(-.15,-.35,-1),nr=(.1,-1,.2),pr=(.19,.10,0,36,0))),(.20,dict(mg=(.50,-.28,ZG+.18),mr=(-.40,.12,-.34))),
 (.29,dict(q=(.01,-.12,-.07),qz=14,tz=20,tx=-3,hz=-22,hx=-18,mg=(.50,-.34,ZG),pl=(.18,-.38,0,12,0),pr=(.19,.11,0,34,26),mr=(-.120,-.600,.160),dr=(-.05,-.70,.75),nr=(.05,-.45,1))),(.37,dict(mr=(-.10,-.500,.340),dr=(-.05,-.30,1),nr=(0,-.9,.5),tx=-8)),(.47,dict(mr=(-.11,-.490,.330))),(.64,dict(B0,q=(0,-.04,-.035),pl=(.175,-.24,0,16,0)))])
# Orbe das Sombras: ergue a chama acima da cabeca, arqueado, e a joga com o peso do corpo
m1=golpe([(.11,dict(q=(0,.03,-.12),tx=12,tz=-10,hx=-4,mr=(-.34,-.30,-.20),dr=(-.3,-.9,.1),qz=-16)),(.20,dict(q=(-.01,.10,-.01),qz=-26,tz=-22,tx=-20,hz=40,hx=-6,pl=(.17,-.22,.07,12,-10),pr=(.19,.11,0,36,0),mr=(-.270,.060,.560),dr=(-.15,.55,.8),nr=(.05,-.25,1),zc=(.06,.10,1))),
 (.25,dict(mr=(-.24,-.16,.60))),(.30,dict(q=(.01,-.16,-.13),qz=14,tz=20,tx=24,hz=-20,hx=-18,pl=(.18,-.46,0,8,0),pr=(.19,.12,0,34,34),mr=(-.070,-.620,.060),dr=(0,-.95,-.2),nr=(0,-.45,-1),zc=(.02,-.12,1))),(.37,dict(mr=(-.05,-.540,-.160),dr=(.05,-.7,-.7),nr=(0,-.8,-.6),tx=28)),(.47,dict(mr=(-.05,-.530,-.170))),(.64,dict(B0,q=(0,-.06,-.045),pl=(.175,-.27,0,16,0)))])
# Dreno de Vida: a palma agarra o fio de vida e o corpo puxa para tras, apoiado no cajado
def dreno(t):
    w=t/2.*TAU; p=S_(2*w); x=S_(9*w)*.006; y=S_(11*w+1)*.006; corpo_(dict(B0,q=(0,-.03+.030*p,-.115-.010*C_(2*w)),qr=-2,qz=12,tz=15-3*p,tx=6-4*p,hz=-20,hx=-14,pl=(.19,-.36,0,12,0),pr=(.20,.17,0,36,6),mr=(-.120+x,-.590+.045*p+y,.090+.5*x),dr=(-.10,-.60,.85),nr=(.05,-1,.30),mg=(.50,-.24,ZG),zc=(.05,.06,1)),t/2.*60)
# Maldicao da Agonia: ergue a garra e o cajado e esmaga o inimigo para baixo, de longe
h3=golpe([(.14,dict(q=(0,.05,-.07),qz=-10,tz=-8,tx=6,hz=16,mr=(-.30,-.24,.0),dr=(.1,-.6,.8),nr=(.3,-1,0))),(.24,dict(q=(0,.03,.0),qz=-4,tz=-4,tx=-16,hz=4,hx=-10,k=0.,ml=(.42,-.10,.28),zc=(.14,.10,1),mr=(-.300,-.220,.560),dr=(-.10,-.20,1),nr=(0,-1,-.1),pl=(.175,-.18,.05,12,0))),(.28,dict(mr=(-.27,-.30,.57))),
 (.34,dict(q=(0,-.13,-.17),qz=6,tz=8,tx=26,hz=-8,hx=-22,pl=(.18,-.42,0,10,0),pr=(.19,.12,0,34,30),mr=(-.100,-.560,-.140),dr=(0,-1,.15),nr=(0,-.1,-1),ml=(.44,-.28,.06),zc=(.10,-.30,1),sob=.10)),(.41,dict(mr=(-.10,-.55,-.17),tx=29)),(.50,dict(mr=(-.10,-.55,-.16),k=.3)),(.66,dict(B0,q=(0,-.05,-.04),pl=(.175,-.25,0,16,0)))])
# Almas Famintas: levanta o cajado e crava no chao; as almas saltam e a chama sobe
h4=golpe([(.16,dict(q=(0,.04,.01),qz=6,tz=8,tx=-15,hz=-10,hx=-4,mg=(.40,-.30,ZG+.42),zc=(.06,.06,1),pl=(.175,-.16,.05,12,0),pr=(.185,.07,0,30,14),mr=(-.38,-.30,.10),dr=(-.4,-.8,.4))),(.21,dict(mg=(.40,-.31,ZG+.45))),
 (.30,dict(q=(0,-.07,-.20),qz=-4,tz=-8,tx=22,hz=6,hx=-18,mg=(.40,-.42,ZG-.02),zc=(.03,0,1),pl=(.19,-.30,0,16,0),pr=(.20,.12,0,36,22),mr=(-.42,-.20,-.20),dr=(-.6,-.7,-.3))),(.35,dict(mg=(.40,-.42,ZG+.01))),(.43,dict(q=(0,-.05,-.13),tx=-4,hx=-16,mr=(-.44,-.22,.30),dr=(-.35,-.40,.85),nr=(.1,-.5,.8))),(.60,dict(B0,q=(0,-.03,-.035),mg=(.48,-.30,ZG),pl=(.175,-.2,0,16,0)))])
# Passo da Sombra: mergulha e desliza, cajado e chama arrastados atras
h5=golpe([(.07,dict(q=(0,-.10,-.19),qr=6,qz=0,tz=0,tx=34,hz=0,hx=-30,k=0.,ml=(.47,-.10,-.44),zc=(.02,-1,.30),sob=.14,mr=(-.43,.18,-.20),dr=(-.35,.75,-.2),nr=(-.1,-.2,1),pl=(.14,-.34,0,8,0),pr=(.15,.26,.02,20,46))),(.21,dict(q=(0,-.13,-.22),tx=38,mr=(-.45,.22,-.17))),(.33,dict(q=(0,-.10,-.18),tx=32,pl=(.15,-.36,0,8,0))),(.42,dict(B0,k=.5,q=(0,-.04,-.07),tx=10,zc=(.06,-.25,1),sob=.05,pl=(.175,-.24,0,16,0)))])
# Forma Demoniaca: encolhe sobre a chama e explode aberto, cajado no alto, urrando
h6=golpe([(.16,dict(q=(0,.02,-.25),qr=5,qz=0,tz=0,tx=30,hz=0,hx=8,pl=(.19,-.17,0,22,0),pr=(.19,.06,0,30,8),mr=(-.06,-.34,-.16),dr=(.5,-.8,.2),nr=(0,-.1,1),mg=(.36,-.40,ZG),zc=(.02,-.04,1))),(.23,dict(mr=(-.10,-.36,-.10),mg=(.36,-.40,ZG+.02))),
 (.32,dict(q=(0,-.01,.0),qr=-4,tx=-20,hx=-20,k=0.,ml=(.50,-.10,.34),zc=(.34,-.05,1),sob=-.02,mr=(-.540,-.120,.300),dr=(-.80,-.20,.50),nr=(.25,-.15,1),pl=(.21,-.14,0,20,12),pr=(.21,.03,0,28,16))),(.50,dict(tx=-24,hx=-24,ml=(.51,-.08,.38),mr=(-.550,-.090,.350))),(.76,dict(tx=-21,hx=-21,ml=(.50,-.10,.34),mr=(-.540,-.110,.320))),(1.0,B0)])
def rola(t):
    """esquiva: encolhe e gira baixo, cajado colado ao corpo"""
    u=t/.44; k=S_(math.pi*min(1,u*1.04)); m=lambda p,q:tuple(A(*p)*(1-k)+A(*q)*k); q=dict(B0); q.update(q=m(B0['q'],(0,-.03,-.27)),tx=-1+27*k,qz=-8*(1-k),tz=-5*(1-k),hz=11*(1-k),hx=-8-8*k,pl=m(B0['pl'],(.17,-.22,0,20,14)),pr=m(B0['pr'],(.14,.14,0,16,42)),mr=m(B0['mr'],(-.34,-.34,-.06)),k=1-k,ml=(.40,-.26,-.06),zc=m(B0['zc'],(.05,-.45,1)),sob=.20*k,g=-360*(.5*u+.5*float(sm(u)))); corpo_(q)
def cai(t):
    """cai de costas; a chama se apaga na mao, a esquerda larga o cabo e o cajado tomba para o lado"""
    a.mo('Death01',min(57,t*38),.35); limpa(); ombros(); r.ex['arma']=(np.eye(3),A(0,0,1)); z0=un(A(*B0['zc'])); b0=A(*B0['mg'])-z0*ZG; k=1-float(sm((t-.10)/.22))
    if k>0: T0=r.copia(); cajado(b0+z0*(ZG-.25*t),z0,0.); T1=r.copia(); r.T=T0; r.mistura(T1,lambda o:k if o in('upperarm_l','lowerarm_l','hand_l') else 0.)
    u=float(np.clip((t-.24)/.64,0,1)); an=rad(87.5)*u**2.1 if u<1 else rad(87.5)-abs(S_((t-.88)*14))*.05*math.exp(-(t-.88)*7); d=un(A(.90,-.44,0)); z=un(z0*C_(an)+d*S_(an)); y=un(A(0,1,0)-z*z[1]); r.ex['arma_l']=(np.stack([np.cross(y,z),y,z],1),b0+A(0,0,.04*u)+z*ZG)
def sela(t):
    b=S_(t/2.4*TAU); a.mo('Idle_Loop',t/2.4*60); pernas_sela(r,abre=.34); r.tronco(-2); limpa(); c=r.p('spine_03'); r.mao('r',c+A(-.36,-.33,-.05+.010*b),palma=((-.35,-.92,.15),(.1,-.12,1))); limpa(); cajado(c+A(.50,-.24,-.08),(-.05,-.12,1),.16,6); ombros(); r.gira('head',gr('x',-9)@gr('z',5*b))
def senta(t):
    b=S_(t/2.4*TAU); a.mo('Sitting_Idle_Loop',t/2.4*40); limpa(); c=r.p('spine_03'); r.mao('r',c+A(-.35,-.34,-.07+.012*b),palma=((-.35,-.92,.15),(.1,-.12,1))); limpa(); h=c+A(.45,-.30,-.05); cajado(h,(.05,-.03,1),ZG-h[2],6); ombros(); r.gira('head',gr('z',6*b))
VEN.update(correr=(0,.60,.0),h5=(0,.8,0),h2=(0,.10,0))
CL=dict(parado=(parado,2.4,1),correr=(correr,.62,1),g1=(g1,.64,0),g2=(g2,.64,0),g3=(g3,.64,0),m1=(m1,.64,0),h2=(dreno,2.,1),h3=(h3,.66,0),h4=(h4,.60,0),h5=(h5,.42,0),h6=(h6,1.,0),rola=(rola,.44,0),cai=(cai,1.5,0),sela=(sela,2.4,1),senta=(senta,2.4,1))
EX=dict(correr=dict(mexe=4.,arr=7.,teto=(50,46)),h2=dict(mexe=2.,arr=5.),h5=dict(arr=16.),sela=dict(teto=(76,44),lado=44),senta=dict(teto=(80,44),lado=40))
if __name__=='__main__':
    for n,(f,d,l) in CL.items(): a.fps=30; clipe(n,f,d,l,dict(correr=3.,h2=1.5).get(n,0.),**EX.get(n,{}))
    print('quadros, bytes',a.grava(heroi.M_+'murgash.p3'))
