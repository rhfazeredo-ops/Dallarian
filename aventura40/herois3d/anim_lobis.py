"""Movimentos do lobisomem (modelos/f_lobis.p3). Pose por chaves: quadril, coluna, cabeca, maos e pes no MUNDO; cauda, juba e tanga atrasam sozinhas.
 python3 anim_lobis.py   ;  efeitos: g1 g2 g3 .28 | h3 cai em .42 | h4 .24 | h6 uiva em .32"""
import sys; sys.path.insert(0,'/home/claude/her6'); import fera
from acao import *; from lobis_fen import J,PAI,MAO
import lobis_fen as LB
S_,C_=math.sin,math.cos; ORD=[]
def _o(b):
    if b in ORD: return
    if PAI[b]: _o(PAI[b])
    ORD.append(b)
for b in J: _o(b)
MOLE={'cauda2':(38,5.5,.10,50),'cauda3':(30,5,.14,45),'cauda4':(24,4.5,.12,45),'juba_t':(120,10,.05,26),'juba_b':(110,10,.10,24),'juba_l':(120,10,.15,24),'juba_r':(120,10,.15,24),'peito':(110,10,.20,26),'tab1':(80,9,.6,62),'tab2':(55,7,.5,45),'tbt1':(80,9,.6,62),'tbt2':(55,7,.5,45)}
DIR={'cauda2':LB.CAU[2]-LB.CAU[1],'cauda3':LB.CAU[3]-LB.CAU[2],'cauda4':LB.CAU[4]-LB.CAU[3],'juba_t':(0,.75,-.2),'juba_b':(0,.35,-1),'juba_l':(.3,.1,-1),'juba_r':(-.3,.1,-1),'peito':(0,-.15,-1),'tab1':(0,-.05,-1),'tab2':(0,-.05,-1),'tbt1':(0,.05,-1),'tbt2':(0,.05,-1)}
DEF={b:dict(pai=PAI[b],p=tuple(J[b]),d=un(DIR[b]),L=.25,k=k,am=am,cai=c,lim=l) for b,(k,am,c,l) in MOLE.items()}
DUROS=[b for b in ORD if b not in MOLE]; FIL={b:[x for x in DUROS if x==b or b in (lambda q:[q:=PAI[q] for _ in range(20) if q])(x)] for b in DUROS}
fr=lambda d,n:(lambda d,n:np.stack([d,n,np.cross(d,n)],1))(un(d),un(A(*n)-un(d)*(A(*n)@un(d))))
def meio(R,t):
    w=math.acos(np.clip((np.trace(R)-1)/2,-1,1)); ax=A(R[2,1]-R[1,2],R[0,2]-R[2,0],R[1,0]-R[0,1]); return eixo(ax,w*t) if np.linalg.norm(ax)>1e-6 else np.eye(3)
class RL:
    def zera(s): s.T={b:(np.eye(3),np.zeros(3)) for b in DUROS}
    def p(s,b,x=None): R,t=s.T[b]; return R@(J[b] if x is None else A(*x))+t
    def gira(s,b,R,d=None):
        p=s.p(b); d=0 if d is None else A(*d)
        for x in FIL[b]: M,t=s.T[x]; s.T[x]=(R@M,R@(t-p)+p+d)
    def poe(s,b,R): s.gira(b,R@s.T[b][0].T)
    def dois(s,a,b,c,alvo,po,tw):
        """dobra de dois ossos; devolve a folga. O plano da dobra acompanha a junta (cotovelo/joelho nunca vira do lado errado)"""
        A0=s.p(a); l1=np.linalg.norm(J[b]-J[a]); l2=np.linalg.norm(J[c]-J[b]); v=A(*alvo)-A0; D=np.linalg.norm(v); u=v/D; D2=min(D,(l1+l2)*.988); x=(l1*l1-l2*l2+D2*D2)/(2*D2); h=math.sqrt(max(0,l1*l1-x*x)); q=un(A(*po)-u*(A(*po)@u)); E=A0+u*x+q*h; C=A0+u*D2
        n0=np.cross(J[b]-J[a],J[c]-J[b]); n1=np.cross(E-A0,C-E); F1=fr(E-A0,n1)@fr(J[b]-J[a],n0).T; R=s.T[a][0]; m=rot(R@(J[b]-J[a]),E-A0)@R; s.poe(a,m@meio(m.T@F1,tw)); s.poe(b,fr(C-E,n1)@fr(J[c]-J[b],n0).T); return D-D2
    def braco(s,l,c,d,n,po):
        """c = punho no mundo; d = para onde apontam os dedos; n = costas da mao"""
        D,N,_=MAO[l]; s.dois('upperarm_'+l,'lowerarm_'+l,'hand_'+l,c,po,.6); R=fr(d,n)@fr(D,N).T; lo='lowerarm_'+l; M=s.T[lo][0]; ax=un(s.p('hand_'+l)-s.p(lo)); Q=R@M.T; v=A(Q[2,1]-Q[1,2],Q[0,2]-Q[2,0],Q[1,0]-Q[0,1]); w=math.acos(np.clip((np.trace(Q)-1)/2,-1,1)); q=math.cos(w/2); z=(un(v)@ax)*math.sin(w/2) if np.linalg.norm(v)>1e-6 else 0; tw=2*math.atan2(z,q); tw=(tw+math.pi)%TAU-math.pi; s.poe(lo,eixo(ax,tw*.45)@M); s.poe('hand_'+l,R)
    def perna(s,l,b,yw,pt,tp,ab,jz=.25):
        """b = bola do pe no mundo; yw = para onde aponta; pt = calcanhar sobe; tp = dedos; ab = joelho para fora"""
        g=1 if l=='l' else -1; Ry=gr('z',yw); R=Ry@gr('x',pt); b=A(*b)+A(0,0,max(0,S_(rad(tp)))*.25); h=b+R@(J['foot_'+l]-J['ball_'+l]); fo=s.dois('thigh_'+l,'calf_'+l,'foot_'+l,h,Ry@A(g*ab,-1,jz),.8); s.poe('foot_'+l,R); s.poe('ball_'+l,Ry@gr('x',tp)); s.fo=max(getattr(s,'fo',0),fo)
    def mat(s):
        r={}
        for b,(M,t) in s.T.items(): m=np.eye(4); m[:3,:3]=M; m[:3,3]=t; r[b]=m
        return r
r=RL()
# q=quadril (deslocamento) qr=giro(x,y,z) t=coluna h=cabeca acima do horizonte yw=cabeca para o lado in=inclina a cabeca; f=pe(x,y,z) y=(rumo,calcanhar,dedos); h_=punho d_=dedos n_=costas p_=cotovelo; c=dedos fechados a=dedos abertos; b=boca; o=orelhas para tras; r=rabo(sobe,lado); om=ombros
P0=dict(q=(0,.04,-.10),qr=(4,0,5),t=(4,0,-5),h=2,yw=0,inc=0,fl=(.30,-.20,0),fr=(-.34,.20,0),yl=(16,0,0),yr=(-26,6,0),hl=(.66,-.46,1.04),hr=(-.68,-.34,1.06),dl=(-.18,-.42,-.90),dr=(.18,-.30,-.94),nl=(.80,-.55,.20),nr=(-.80,-.55,.15),pl=(.95,.35,.10),pr=(-.95,.35,.10),c=6,a=4,b=7,o=0,r=(6,0),om=4,gl=(0,0,0),ab=.30,jz=.25)
def corpo_(q):
    r.zera(); r.gira('pelvis',gr('z',q['qr'][2])@gr('x',q['qr'][0])@gr('y',q['qr'][1]),q['q'])
    for b in('spine_01','spine_02','spine_03'): r.gira(b,gr('z',q['t'][2]/3)@gr('x',q['t'][0]/3)@gr('y',q['t'][1]/3))
    f=un(r.T['head'][0]@A(0,-1,0)); al=min(q['h']+9,66); w=un((S_(rad(q['yw'])),-C_(rad(q['yw'])),math.tan(rad(al)))); v=rot(f,w); v=meio(v,1.); r.gira('neck_01',meio(v,.55)); f=un(r.T['head'][0]@A(0,-1,0)); r.gira('head',rot(f,w)); up=r.T['head'][0]@A(0,0,1); x=un(np.cross(w,(0,0,1)) if abs(w[2])<.97 else A(-1,0,0)); u2=un(np.cross(x,w)); an=math.atan2(np.cross(up,u2)@w,up@u2); r.gira('head',eixo(w,an*.8+rad(q['inc']))); r.gira('neck_01',eixo(w,0))
    for l,g in(('l',1),('r',-1)): r.gira('clav_'+l,gr('y',-q['om']*g))
def extras(q):
    X=r.T['head'][0]@A(1,0,0); r.gira('mandi',eixo(X,rad(q['b'])))
    for l,g in(('l',1),('r',-1)):
        r.gira('ore_'+l,eixo(X,-rad(q['o']))); Rh=r.T['hand_'+l][0]; D,N,U=[Rh@v for v in MAO[l]]; c,a=q['c'+l],q['a'+l]
        for i in range(4):
            e=(1.5,.5,-.5,-1.5)[i]; k=c*(1+.06*i); w=np.cross(N,D); r.gira(f'ded{i}_{l}',eixo(w,rad(k))@rot(D,D+U*e*math.tan(rad(a))))
        r.gira('pol_'+l,eixo(np.cross(N,D),rad(c*.6))@rot(D,D+U*math.tan(rad(a*1.5))))
    r.gira('cauda1',gr('z',q['r'][1])@eixo(r.T['pelvis'][0]@A(1,0,0),rad(q['r'][0])))
PONTA={l:[J[f'ded{i}_{l}']+MAO[l][0]*.335-MAO[l][1]*.10 for i in range(4)]+[J[f'ded{i}_{l}']+MAO[l][0]*.27-MAO[l][1]*.05 for i in range(4)] for l in'lr'}
def pose(q):
    """monta; se a ponta das garras passou do chao, levanta a mao e monta de novo"""
    q=dict(q)
    for _ in range(3):
        pose_(q); fa={l:min(r.p(f'ded{i%4}_{l}',x)[2] for i,x in enumerate(PONTA[l])) for l in'lr'}; ok=1
        if np.abs(A(*q['gl'])).max()>.01: break
        for l in'lr':
            if fa[l]<.012: q['h'+l]=A(*q['h'+l])+A(0,0,.014-fa[l]); ok=0
        if ok: break
def pose_(q):
    q=dict(q); [q.setdefault(k+l,q[k]) for k in'ca' for l in'lr']; corpo_(q)
    for l in'lr': r.perna(l,A(*q['f'+l])+A(0,0,J['ball_l'][2]),*q['y'+l],q['ab'],q['jz']); r.braco(l,q['h'+l],q['d'+l],q['n'+l],q['p'+l])
    extras(q)
    if np.abs(A(*q['gl'])).max()>.01: roda(*q['gl'])
def roda(x,y,z):
    """gira o bicho inteiro em volta da barriga"""
    c=(r.p('pelvis')+r.p('spine_03'))/2; R=gr('z',z)@gr('x',x)@gr('y',y)
    for b in r.T: M,t=r.T[b]; r.T[b]=(R@M,R@(t-c)+c)
_mal=[]
def assenta(folga=0.,w=1.,sem=('tab','tbt','cauda','ded','pol')):
    if not _mal:
        h,d=fera.abre(fera.AQ+'flb0.h3'); v=h['v']; V=np.frombuffer(d,'<i2')[:v*3].reshape(-1,3)/8000.; o=(v*6+3)//4*4; B=np.frombuffer(d,np.uint8)[o:o+4*v].reshape(-1,4)[:,0]; n=np.array(h['o']); ok=np.array([not b.startswith(sem) and b in DUROS for b in n])[B]; _mal.append([(b,V[ok&(n[B]==b)][::3]) for b in n if (ok&(n[B]==b)).any()])
    z=min((X@r.T[b][0][2]).min()+r.T[b][1][2] for b,X in _mal[0]); d=(folga-z)*w
    for x,(M,v) in r.T.items(): r.T[x]=(M,v+A(0,0,d))
C={}; FOLGA={}
def clipe(nome,f,dur,laco=0,fps=30):
    n=max(1,int(round(dur*fps))) if laco else int(round(dur*fps))+1; L=[]; r.fo=0
    for i in range(n): f(i/n*dur if laco else i/fps); L.append(r.mat())
    F=n/dur if laco else fps; D_=DEF if nome not in('cai','rola') else {b:dict(q,cai=q['cai']*(.15 if b[0]=='t' else .5),k=q['k']*2,lim=min(q['lim'],30 if nome=='cai' else 10)) for b,q in DEF.items()}; molas(L,D_,F,bool(laco)); C[nome]=(L,round(F,3),laco); FOLGA[nome]=round(r.fo,3)
def ch(t,/,**k): return (t,k)
def giros(tab):
    """punho por rotacao (slerp): dedos e costas da mao giram juntos, sem estalo"""
    from scipy.spatial.transform import Rotation as Ro, Slerp
    T=[a for a,_ in tab]; G={}
    for l in'lr':
        d=n=None; M=[]
        for _,k in tab: d=k.get('d'+l,d); n=k.get('n'+l,n); M.append(fr(d,n))
        Q=[T[0]]; N_=[M[0]]; g=1 if l=='l' else -1
        for t0,t1,a,b in zip(T,T[1:],M,M[1:]):   # meia volta: passa com os dedos para a frente e as costas da mao para cima
            if math.degrees((Ro.from_matrix(a).inv()*Ro.from_matrix(b)).magnitude())>130: Q.append((t0+t1)/2); N_.append(fr((g*.25,-1,0),(g*.3,.1,1)))
            Q.append(t1); N_.append(b)
        M=N_; an=[math.degrees((Ro.from_matrix(a).inv()*Ro.from_matrix(b)).magnitude()) for a,b in zip(M,M[1:])]; GA.append((max(an),l,Q[int(np.argmax(an))+1])); G[l]=Slerp(Q,Ro.from_matrix(M))
    def f(t,l):
        R_=sum(w*G[l](float(np.clip(t+e,T[0],T[-1]))).as_matrix() for e,w in((-.022,.2),(-.011,.25),(0,.3),(.011,.25),(.022,.2))); U,_,V=np.linalg.svd(R_); R_=U@V; return R_[:,0],R_[:,1]
    return f
GA=[]
def quadro(tab):
    f=giros(tab)
    def g(t):
        q=chaves(tab,t)
        for l in'lr': q['d'+l],q['n'+l]=f(t,l)
        pose(q)
    return g
fim=lambda t:(t,P0)
def parado(t):
    p=t/2.4*TAU; s=S_(p); c=C_(p); q=dict(P0); ins=.5-.5*C_(p); q.update(q=(.018*S_(p),.04,-.10-.016*ins),t=(6-8*ins,0,-5+1.5*s),om=1+17*ins,h=2+2*ins,yw=5*S_(p+.5),hl=(.66+.03*ins,-.46-.01*s,1.03+.05*ins),hr=(-.68-.03*ins,-.34-.01*s,1.05+.05*ins),c=14-22*ins,a=2+7*ins,b=6+8*ins,r=(6+3*s,13*S_(p)),o=6*max(0,S_(2*p))); pose(q)
PC=dict(q=(0,0,-.16),qr=(24,0,0),t=(12,0,0),h=4,yw=0,b=16,o=22,r=(26,0),om=6,c=10,a=7)
def correr(t):
    """corrida de fera em pe: tronco deitado, passada enorme com voo, as maos vao quase ao chao"""
    p=t/.56*TAU; q=dict(P0); q.update(PC); q.update(q=(0,-.02,-.19+.065*C_(2*p+.5)),qr=(27+3*C_(2*p),0,11*C_(p)),t=(15-4*C_(2*p),0,-22*C_(p)),om=8)
    for l,g,f in(('l',1,0.),('r',-1,math.pi)):
        u=(p+f)%TAU; c=C_(u); s=S_(u)   # c=1 pe na frente (toca), depois vai para tras no chao; volta pelo ar
        y=-.58*c+.10; sobe=max(0,-s)**.9; q['f'+l]=(g*.17,y,.30*sobe*(1+.35*c*-1)+.0); q['y'+l]=(g*5,float(np.clip(26-34*c+38*sobe,-16,88)),float(np.clip(14*sobe-30*max(0,-c)*0+18*sobe,0,40)))
        k=C_(u+math.pi); z=max(0,S_(u+math.pi+.15)); q['h'+l]=(g*(.40+.10*z),-.50-.50*k,.74+.12*k+.34*max(0,-k)**1.5+.10*z); q['d'+l]=(-g*.15,-.35-.45*k,-.85+.45*k); q['n'+l]=(g*.75,-.55-.1*k,.45+.45*k); q['p'+l]=(g*.9,.65,.25)
    pose(q)
# 1: a garra direita arma atras da cabeca e rasga em diagonal ate o joelho esquerdo
g1=quadro([(0,P0),
 ch(.11,q=(-.07,.14,-.15),qr=(-4,0,-26),t=(-12,0,-34),h=6,yw=8,om=12,b=22,o=20,hr=(-.74,.06,2.24),dr=(-.15,.45,.90),nr=(-.5,.75,-.2),pr=(-.9,.5,-.2),hl=(.42,-.86,1.34),dl=(-.35,-.90,-.1),nl=(.55,-.2,.8),cr=-12,ar=9,fl=(.30,-.22,0),yr=(-34,16,8)),
 ch(.18,q=(-.06,.13,-.14),t=(-15,0,-38),hr=(-.72,.10,2.28),b=30),
 ch(.245,q=(.0,-.10,-.20),qr=(12,0,8),t=(14,0,8),hr=(-.50,-.86,1.86),dr=(.20,-.85,.25),nr=(-.35,.30,.9),pr=(-.95,.1,.2),fl=(.26,-.50,0),yl=(8,0,0),yr=(-26,40,22)),
 ch(.28,q=(.03,-.20,-.26),qr=(18,0,24),t=(24,0,30),h=4,yw=-6,b=36,hr=(.02,-1.06,1.22),dr=(.50,-.72,-.48),nr=(-.20,-.50,.80),pr=(-.95,.0,.35),hl=(.70,-.16,1.16),dl=(-.1,-.35,-.93),nl=(.85,-.4,.2),cr=10),
 ch(.33,q=(.04,-.22,-.30),qr=(20,0,30),t=(28,0,38),hr=(.44,-.72,.80),dr=(.70,-.20,-.68),nr=(-.10,-.85,.35),b=30),
 ch(.40,q=(.04,-.20,-.29),t=(27,0,36),hr=(.46,-.66,.80)),fim(.56)])
# 2: garra esquerda de fora para dentro, baixa e larga, puxada pelo quadril
g2=quadro([(0,P0),
 ch(.11,q=(.08,.10,-.20),qr=(8,0,34),t=(6,0,42),h=4,yw=-8,b=20,o=20,om=8,hl=(1.00,.02,1.62),dl=(.75,.30,.55),nl=(.35,.85,-.3),pl=(.5,.9,-.2),hr=(-.36,-.84,1.22),dr=(.45,-.85,-.1),nr=(-.5,-.3,.8),cl=-14,al=9,yl=(26,14,8)),
 ch(.18,q=(.08,.10,-.21),t=(6,0,46),hl=(1.00,.08,1.66),b=28),
 ch(.245,q=(.02,-.08,-.25),qr=(14,0,4),t=(16,0,2),hl=(.66,-.88,1.42),dl=(.10,-.98,.10),nl=(.85,.3,.45),pl=(.95,.2,.1),fr=(-.26,-.44,0),yr=(-8,0,0),yl=(24,38,20),fl=(.32,.16,0)),
 ch(.28,q=(-.03,-.16,-.28),qr=(16,0,-20),t=(22,0,-30),h=4,yw=6,b=36,hl=(.02,-1.08,1.20),dl=(-.70,-.70,-.10),nl=(.62,-.68,.40),pl=(.95,.1,.2),hr=(-.74,-.20,1.14),dr=(.1,-.3,-.95),nr=(-.85,-.4,.2),cl=8),
 ch(.33,q=(-.05,-.17,-.30),qr=(16,0,-28),t=(24,0,-40),hl=(-.46,-.74,1.06),dl=(-.95,.05,-.30),nl=(.25,-.90,.35),b=28),
 ch(.40,t=(23,0,-38),hl=(-.48,-.70,1.06)),fim(.56)])
# 3: levanta inteiro e desce as duas garras
g3=quadro([(0,P0),
 ch(.11,q=(0,.10,-.10),qr=(-10,0,0),t=(-24,0,0),h=16,b=26,o=26,om=16,hl=(.50,-.02,2.52),hr=(-.50,-.02,2.52),dl=(-.1,.35,.95),dr=(.1,.35,.95),nl=(.3,.9,-.3),nr=(-.3,.9,-.3),pl=(.95,.1,.2),pr=(-.95,.1,.2),c=-14,a=9),
 ch(.19,q=(0,.11,-.07),t=(-28,0,0),h=20,hl=(.52,.04,2.56),hr=(-.52,.04,2.56),b=34,yl=(14,10,6),yr=(-24,18,10)),
 ch(.245,q=(0,-.10,-.20),qr=(10,0,0),t=(10,0,0),h=6,hl=(.34,-.90,2.02),hr=(-.34,-.90,2.02),dl=(-.1,-.80,.5),dr=(.1,-.80,.5),nl=(.25,.45,.85),nr=(-.25,.45,.85),fl=(.30,-.46,0),yl=(10,0,0),yr=(-22,36,20)),
 ch(.28,q=(0,-.18,-.34),qr=(24,0,0),t=(34,0,0),h=2,b=40,hl=(.24,-1.10,1.10),hr=(-.24,-1.10,1.10),dl=(-.10,-.70,-.70),dr=(.10,-.70,-.70),nl=(.30,-.62,.72),nr=(-.30,-.62,.72),c=8),
 ch(.33,q=(0,-.18,-.40),qr=(28,0,0),t=(40,0,0),h=0,hl=(.34,-.82,.66),hr=(-.34,-.82,.66),dl=(.15,-.25,-.95),dr=(-.15,-.25,-.95),nl=(.45,-.85,.2),nr=(-.45,-.85,.2),b=30),
 ch(.40,q=(0,-.17,-.39),t=(38,0,0)),fim(.56)])
# salto: agacha, voa esticado com as garras atras da cabeca, cai com as duas no chao em .42
salto=quadro([(0,P0),
 ch(.09,q=(0,.10,-.44),qr=(30,0,0),t=(30,0,0),h=6,b=16,o=26,hl=(.52,-.34,.50),hr=(-.52,-.34,.50),dl=(.1,.15,-.98),dr=(-.1,.15,-.98),nl=(.7,-.7,0),nr=(-.7,-.7,0),yl=(12,8,0),yr=(-20,14,4)),
 ch(.19,q=(0,-.08,.10),qr=(10,0,0),t=(-16,0,0),h=8,b=30,om=14,hl=(.58,-.30,2.42),hr=(-.58,-.30,2.42),dl=(.1,.2,.97),dr=(-.1,.2,.97),nl=(.3,.9,-.2),nr=(-.3,.9,-.2),pl=(.95,.1,.1),pr=(-.95,.1,.1),c=-14,a=9,fl=(.24,.34,.16),fr=(-.26,.52,.20),yl=(8,62,20),yr=(-10,78,30),r=(20,0)),
 ch(.30,q=(0,-.06,.12),qr=(16,0,0),t=(-20,0,0),h=4,b=38,hl=(.56,-.22,2.50),hr=(-.56,-.22,2.50),fl=(.24,-.14,.34),fr=(-.26,.06,.34),yl=(8,34,10),yr=(-10,44,14)),
 ch(.37,q=(0,-.10,-.10),qr=(20,0,0),t=(14,0,0),hl=(.34,-.98,1.90),hr=(-.34,-.98,1.90),dl=(-.1,-.85,.3),dr=(.1,-.85,.3),nl=(.2,.3,.9),nr=(-.2,.3,.9),fl=(.30,-.44,.05),fr=(-.32,.04,.03),yl=(12,-6,0),yr=(-18,16,0)),
 ch(.42,q=(0,-.10,-.50),qr=(38,0,0),t=(42,0,0),h=4,b=42,hl=(.36,-1.02,.34),hr=(-.36,-1.02,.34),dl=(.05,-.62,-.78),dr=(-.05,-.62,-.78),nl=(.3,-.6,.75),nr=(-.3,-.6,.75),fl=(.34,-.38,0),fr=(-.36,.10,0),yl=(16,0,0),yr=(-22,18,10),c=12,r=(40,0)),
 ch(.49,q=(0,-.09,-.47),qr=(37,0,0),t=(40,0,0),b=34),fim(.62)])
# tres rasgos: direita, esquerda, direita
rasgos=quadro([(0,P0),
 ch(.06,q=(-.03,.06,-.20),qr=(8,0,-20),t=(6,0,-28),b=26,o=24,om=10,hr=(-.82,-.16,1.96),dr=(-.35,-.2,.90),nr=(-.5,.8,0),hl=(.50,-.80,1.20),dl=(-.2,-.95,-.1),nl=(.6,0,.8),pr=(-.95,.3,0),c=-8,a=8),
 ch(.12,q=(.01,-.10,-.26),qr=(16,0,16),t=(20,0,26),hr=(.08,-1.04,1.22),dr=(.65,-.70,-.3),nr=(-.5,-.6,.6),hl=(.90,-.20,1.90),dl=(.35,-.2,.90),nl=(.5,.8,0),pl=(.95,.3,0),b=36,fl=(.28,-.40,0),yr=(-26,26,14)),
 ch(.18,q=(.03,-.12,-.26),t=(20,0,32),hr=(.36,-.80,1.00),hl=(.90,-.30,1.94)),
 ch(.24,q=(-.02,-.16,-.30),qr=(18,0,-18),t=(24,0,-28),hl=(-.08,-1.06,1.16),dl=(-.65,-.70,-.3),nl=(.5,-.6,.6),hr=(-.82,-.24,1.96),dr=(-.35,-.3,.88),nr=(-.5,.8,.1),b=40),
 ch(.29,t=(24,0,-32),hl=(-.38,-.80,.98),hr=(-.80,-.34,1.98)),
 ch(.35,q=(.03,-.20,-.34),qr=(22,0,20),t=(28,0,32),hr=(.12,-1.08,1.06),dr=(.60,-.65,-.45),nr=(-.4,-.6,.7),hl=(.72,-.20,1.16),dl=(-.1,-.35,-.93),nl=(.85,-.4,.2),b=38),
 ch(.40,t=(28,0,36),hr=(.44,-.74,.76)),fim(.50)])
def galope(t):
    """de quatro patas: maos juntas alcancam longe, puxam, e os pes caem na frente das maos; a coluna dobra e estica"""
    p=t/.36*TAU; e=C_(p); q=dict(P0); q.update(q=(0,.14,-.28+.07*S_(p+.5)),qr=(58-12*e,0,0),t=(10-26*e,0,0),h=4+5*S_(p),b=18,o=34,r=(36-14*e,0),om=4,c=4,a=5,ab=.55)
    for l,g,f in(('l',1,-.25),('r',-1,.25)):
        u=p+f; c=C_(u); s=S_(u); z=max(0,-s)          # maos: c=1 la na frente, tocam; puxam ate c=-1
        q['h'+l]=(g*.30,-.86-.46*c,.20+.34*z+.0); q['d'+l]=(0,-.80+.0*c,-.35-.75*max(0,-c)*(1-z)-.9*z); q['n'+l]=(g*.1,-.35*z-.3*max(0,-c),1); q['p'+l]=(g*.55,.8,.35)
        u=p+math.pi+f*1.2; c=C_(u); s=S_(u); z=max(0,-s); q['f'+l]=(g*.25,.36-.48*c,.26*z); q['y'+l]=(g*6,float(np.clip(34-34*c+30*z,0,95)),float(np.clip(30*z,0,40)))
    pose(q)
_uivo=[(0,P0),
 ch(.13,q=(0,.10,-.50),qr=(30,0,0),t=(50,0,0),h=-34,b=4,o=30,om=-6,hl=(.20,-.66,.86),hr=(-.20,-.60,.80),dl=(-.75,.1,-.65),dr=(.75,.1,-.65),nl=(.5,-.85,.1),nr=(-.5,-.85,.1),pl=(.95,-.1,-.3),pr=(-.95,-.1,-.3),c=40,a=0,r=(-20,0)),
 ch(.20,t=(53,0,0),h=-36,q=(0,.10,-.53)),
 ch(.32,q=(0,.02,-.05),qr=(-12,0,0),t=(-34,0,0),h=58,b=40,o=40,om=14,fl=(.40,-.18,0),fr=(-.42,.14,0),yl=(26,0,0),yr=(-34,4,0),hl=(1.02,-.16,1.58),hr=(-1.02,-.16,1.58),dl=(.55,-.35,.55),dr=(-.55,-.35,.55),nl=(.25,.75,-.55),nr=(-.25,.75,-.55),pl=(.4,.8,-.5),pr=(-.4,.8,-.5),c=14,a=10,r=(34,0)),
 ch(.46,t=(-39,0,0),h=64,b=44,hl=(1.06,-.10,1.66),hr=(-1.06,-.10,1.66),q=(0,.03,-.03)),ch(.78,t=(-37,0,0),h=62,b=42),fim(1.)]
_ug=giros(_uivo)
def uivo(t):
    q=chaves(_uivo,t)
    for l in'lr': q['d'+l],q['n'+l]=_ug(t,l)
    k=float(np.clip((t-.30)/.06,0,1)*np.clip((.84-t)/.1,0,1)); v=S_(t*68)*k; q['hl']=A(*q['hl'])+A(0,0,.012*v); q['hr']=A(*q['hr'])-A(0,0,.012*v); q['h']+=1.4*v; q['b']+=3*S_(t*40)*k; q['r']=(q['r'][0],10*S_(t*12)*k); pose(q)
def rola(t):
    """cambalhota por cima do ombro, encolhido como bola"""
    tu=dict(q=(0,.0,-.46),qr=(40,0,0),t=(70,0,0),h=-62,b=4,o=30,om=-4,hl=(.34,-.52,.52),hr=(-.34,-.52,.52),dl=(-.6,.3,-.7),dr=(.6,.3,-.7),nl=(.5,-.85,.1),nr=(-.5,-.85,.1),fl=(.24,-.16,.10),fr=(-.24,-.10,.10),yl=(8,20,10),yr=(-8,20,10),c=40,a=0,r=(-105,0))
    k=chaves([(0,dict(P0,gl=(0,0,0))),(.09,dict(tu,gl=(40,0,0))),(.20,dict(tu,gl=(180,0,0))),(.32,dict(tu,gl=(325,0,0))),(.38,dict(P0,q=(0,.02,-.38),qr=(24,0,0),t=(26,0,0),hl=(.50,-.60,.56),hr=(-.52,-.50,.60),gl=(360,0,0))),(.44,dict(P0,gl=(360,0,0)))],t); pose(k)
    if k['gl'][0]>.5: assenta(0.,float(sm(min(k['gl'][0],360-k['gl'][0])/25)))
# morre: leva o golpe, cambaleia, cai de joelhos e tomba de peito, a cabeca por ultimo
_cai=quadro([(0,P0),
 ch(.14,q=(.03,.16,-.06),qr=(-8,0,10),t=(-26,0,14),h=30,b=36,o=34,hl=(.90,-.20,1.50),hr=(-.84,.0,1.44),dl=(.5,-.6,.3),dr=(-.5,-.5,.3),nl=(.3,.5,.8),nr=(-.3,.5,.8),c=-8,a=9,yl=(16,4,0)),
 ch(.36,q=(.02,.10,-.30),qr=(12,0,4),t=(22,0,6),h=-12,b=20,inc=10,hl=(.58,-.44,.84),hr=(-.50,-.52,1.02),dl=(-.1,-.1,-.99),dr=(.5,-.3,-.8),nl=(.85,-.5,0),nr=(-.7,-.6,.3),c=18,a=2),
 ch(.62,q=(.0,.12,-.66),qr=(16,0,0),t=(26,0,4),h=-20,b=16,inc=14,fl=(.32,.42,.02),fr=(-.34,.56,.02),yl=(10,78,48),yr=(-12,80,50),hl=(.56,-.56,.36),hr=(-.52,-.50,.40),dl=(0,-.5,-.85),dr=(0,-.5,-.85),nl=(.5,-.5,.7),nr=(-.5,-.5,.7)),
 ch(.74,t=(28,0,4),h=-24,q=(0,.10,-.68)),
 ch(.98,q=(.0,-.06,-.94),qr=(84,0,-4),t=(0,0,-6),h=-10,b=24,inc=34,yw=20,fl=(.30,.86,.0),fr=(-.34,.96,.0),yl=(14,96,60),yr=(-16,98,60),hl=(.72,-.86,.11),hr=(-.70,-.52,.11),dl=(.15,-.98,-.05),dr=(-.45,-.88,-.05),nl=(.1,0,1),nr=(-.1,0,1),c=8,r=(-62,14),ab=.45,jz=-1.2,pl=(1,.30,.05),pr=(-1,.30,.05)),
 ch(1.08,q=(0,-.06,-.91),h=-4),ch(1.22,q=(.0,-.06,-.95),qr=(86,0,-4),h=-14,b=14,inc=40),ch(1.5,h=-15,b=10,c=14,r=(-74,20))])
def cai(t): _cai(t); assenta(0.,float(sm((t-.50)/.3)))
CL=dict(parado=(parado,2.4,1,30),correr=(correr,.56,1,50),g1=(g1,.56,0,60),g2=(g2,.56,0,60),g3=(g3,.56,0,60),h3=(salto,.62,0,60),h4=(rasgos,.50,0,60),h5=(galope,.36,1,60),h6=(uivo,1.,0,50),rola=(rola,.44,0,60),cai=(cai,1.5,0,30))
if __name__=='__main__':
    for n,(f,d,la,fp) in CL.items(): clipe(n,f,d,la,fp)
    print('giros grandes do punho',[(round(a),l,t) for a,l,t in GA if a>110]); print('folga das pernas (m)',FOLGA); fera.poses('f_lobis',J,PAI,C)
