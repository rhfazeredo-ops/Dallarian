"""Elarion, arqueiro elfo do sol. python3 heroi.py elarion [skins]
 Arco no osso arma_l: pegada na ORIGEM, pontas em +-z, alvo em +x, corda em -x. Corda em duas metades: a ponta anda com a haste e o meio com o osso tra_r
 (mesmo giro do arma_l, deslocado ate a mao que puxa); as pontas da haste levam um pouco desse peso e o arco verga sozinho. Flecha no osso arma: rabeira na ORIGEM, ponta em +z."""
from lyandra_base import *
from lyandra import fralda
RACA=dict(ELFO,m=.91,om=.034,qd=.020,cab=1.14,mao=1.14,pe=1.06,cin=.90,bra=1.)
PELE=dict(pele=(248,182,132),pele2=(222,128,94),labio=(216,128,96),iris=(52,214,84),cabelo=(184,26,34),sobra=(110,20,26),cilio=(50,16,20),liga=(226,174,60))
OURO_=dict(metal=(234,164,44),ouro=(252,190,66)); MET=dict(metal=.8,ouro=.7,aco=.8,ferro=.6)
def medidas(): J=juntas(RACA); return J,J['spine_01'][2]-.010   # altura do cinto
def membros(C,J):
    r=[]
    for x,y,z in C: a=abs(x); r.append('A' if a>J['lowerarm_l'][0] and z>1.3 else 'B' if a>J['upperarm_l'][0]-.03 and z>1.38 else 'T' if z>J['pelvis'][2]-.02 else 'P')
    return r
class GE(GL):
    """o arco nao escurece a si mesmo: as penas sobrepostas viravam barro"""
    def sombra(s,n=40,**k):
        T=s.T.copy(); super().sombra(n,**k); q=s.M[:,s.ossos.index('arma_l')]>.5
        for i,f in enumerate(s.F):
            if q[f[0]]: s.T[i]=max(s.T[i],T[i]*.95)
import corpo as _C
_vol=_C.volumes
def _volumes(B,J):
    """enche embaixo do peitoral: a roupa caia da quina e parecia busto"""
    z=J['spine_03'][2]; V=_vol(B,J); V[2]=Elip((.086,-.072,z+.050),(.092,.030,.060),{'spine_03':1},k=.03,yaw=-14,giro=6); return V+[Elip((.058,-.064,z-.045),(.098,.048,.095),{'spine_03':.6,'spine_02':.4},k=.03),Elip((.030,-.080,z+.030),(.085,.030,.080),{'spine_03':1},k=.03)]
def corpo_g(cortes,classe):
    _C.volumes=_volumes
    try: J,zc=medidas(); g=GE(RACA,cache='ela',cortes=cortes)
    finally: _C.volumes=_vol
    g.nu(lambda C:['pele' if p=='T' and z>J['neck_01'][2]+.012 and abs(x)<.10 else classe(x,y,z,p) for (x,y,z),p in zip(C,membros(C,J))]); return g
# ================= rosto e cabelo
def rosto(g,chama=0):
    c=Cara(g,'elfo',0,larg=.97,queixo=.96,nariz=.95); c.pele(); c.olhos(giro=.16,alto=.0100,larg=.0222); c.sobrancelha('sobra',grossa=1.45,z=.1165,sobe=.006,x0=.011); c.orelhas(comp=.2,abre=.125,sobe=.125)
    if chama:   # olhos que soltam luz verde
        for s in(-1,1):
            q=c.sup(.046*s,.106,.004)
            for d,l in((A(s*.75,-.25,.55),.060),(A(s*1.,-.05,.20),.042)): folha(g,c.m(q),d,(0,-1,.2),l,.010,'iris',CABE,-.10)
    return c
PF=(.50,1.,1.10,1.,1.08,.92,.18)
def _mane(u): u=np.asarray(u); a=sm((u-.28)/.40); b=sm((u-.58)/.40); return {'head':1-a,'cab2':a*(1-b),'cab3':a*b}
def _rabo(u): u=np.asarray(u); p=sm(u/.18); a=sm((u-.30)/.35); b=sm((u-.60)/.38); return {'head':1-p,'cab1':p*(1-a),'cab2':p*a*(1-b),'cab3':p*a*b}
class _Fio:
    def __init__(s,g,c): s.g=g; s.c=c
    def __call__(s,P,w,e,tom=1.,**k): a=len(s.g.T); s.c.fio(P,w,e,'cabelo',tom=tom,**k); s.g.T[a:]=[tom*(1+(x/tom-1)*.62) for x in s.g.T[a:]]
def cabelo(g,c,modo='rabo',seed=4):
    """ruivo comprido, risca quase no meio, duas mechas no rosto. rabo = preso no alto com liga dourada e o resto solto; solto = juba"""
    T=(1.04,.90,1.10,.97); F=_Fio(g,c); R=.008
    c.calota('cabelo',lambda C:(C[:,2]>.180+.25*np.maximum(0,-C[:,1]-.04))&(C[:,1]<.02)|((C[:,1]>.018)&(C[:,2]>.045)),.010,.80)
    alto=modo=='rabo'
    for s in(-1,1):
        x0=R+s*.002
        # do alto da testa para tras, por cima da orelha
        if alto:
            L=[([(x0,-.066,.222),(x0+s*.026,-.098,.246),(s*.070,-.070,.234),(s*.080,.000,.226),(s*.030,.088,.232)],.040,.017,1.06),([(x0,-.030,.240),(x0+s*.026,-.050,.264),(s*.056,.000,.262),(s*.022,.080,.248)],.040,.016,.98),
               ([(s*.060,-.088,.204),(s*.088,-.060,.196),(s*.098,.000,.184),(s*.086,.060,.190),(s*.026,.108,.216)],.036,.016,.96),([(s*.088,-.046,.160),(s*.100,-.006,.160),(s*.098,.050,.160),(s*.050,.110,.196)],.032,.015,1.02)]
        else:
            L=[([(x0,-.066,.222),(x0+s*.028,-.104,.248),(s*.078,-.080,.238),(s*.100,-.010,.206),(s*.112,.060,.176),(s*.124,.110,.150)],.048,.019,1.06),([(x0,-.036,.238),(x0+s*.030,-.060,.272),(s*.072,-.020,.262),(s*.096,.050,.226),(s*.104,.120,.196)],.048,.018,.98),
               ([(x0,.000,.244),(x0+s*.022,-.010,.276),(s*.050,.050,.262),(s*.060,.120,.226),(s*.068,.160,.196)],.048,.018,1.03),([(s*.088,-.046,.164),(s*.104,-.004,.160),(s*.108,.050,.130),(s*.126,.098,.090)],.040,.017,.97)]
        for p,w,e,t in L: F(p,w,e,n=9,tom=t,perfil=(.6,1.,1.,.95,.75) if alto else (.6,1.,1.05,.85,.15))
        # mechas do rosto: contornam a face e viram na ponta
        k=1. if s<0 else .88
        F([(x0,-.062,.226),(x0+s*.034,-.100,.238),(s*.084,-.094,.202),(s*.102,-.076,.140),(s*.096,-.076,.085),(s*.112,-.074,.215-.175*k-.01)],.020,.015,n=11,tom=1.10,perfil=PF)
        F([(x0+s*.010,-.064,.228),(x0+s*.018,-.104,.230),(s*.056,-.110,.204),(s*.076,-.100,.172)],.014,.011,n=7,tom=.98,perfil=(.5,1.,1.,.7,.1))
        W=lambda u:{'head':1-.55*sm((u-.55)/.45),'spine_03':.55*sm((u-.55)/.45)}
        # mechas compridas por tras da orelha, caem no peito
        F([(s*.090,.020,.120),(s*.106,.016,.060),(s*.096,-.012,-.005),(s*.116,-.058,-.050),(s*.098,-.100,-.105),(s*.120,-.110,-.150)],.024,.018,n=12,tom=.96,perfil=PF,W=W)
        F([(s*.086,.040,.130),(s*.112,.050,.060),(s*.104,.040,-.010),(s*.136,.030,-.070),(s*.118,.040,-.120)],.028,.020,n=10,tom=1.06,perfil=PF,W=W)
    # juba nas costas em ondas
    for k,(n_,w,z0) in enumerate(((5,.036,.150),(4,.040,.170))):
        for i in range(n_):
            a=(i-(n_-1)/2)/((n_-1)/2); x=a*(.078 if k==0 else .060); q=.014*k; b=(-1)**i*.016; zf=-.40+.05*abs(a)+.035*k+.02*(i%2)
            F([(x,.088-.02*abs(a)+q,z0),(x*1.15,.126-.03*abs(a)+q,.100),(x*1.25-b,.132-.02*abs(a)+q,.020),(x*1.45+b,.168-.02*abs(a)+q,-.070),(x*1.40-b,.166-.01*abs(a)+q,-.170),(x*1.60+b*1.4,.186+q,-.270),(x*1.45-b,.176+q,zf+.05),(x*1.7+b*1.5,.205+q,zf)],w,.024,n=14,tom=T[(i+2*k)%4]*(.90 if k==0 else 1.02),perfil=PF,W=_mane)
    if alto:
        V,Fa=tubo([(0,.088,.226),(0,.104,.244),(0,.120,.262)],[.036,.040,.034],8); c.poe(V,vira_(V,Fa),'liga',[1.1 if i%2 else .88 for i in range(len(Fa))])
        for i,(x,y1,z1,x2,y2,z2,x3,zf,w) in enumerate(((0,.170,.318,.01,.235,.250,-.02,-.02,.036),(.045,.160,.306,.075,.205,.230,.060,.03,.032),(-.045,.160,.306,-.078,.205,.226,-.070,.00,.032),(.028,.190,.290,.040,.232,.190,.066,-.06,.034),(-.028,.190,.290,-.038,.230,.184,-.060,-.10,.034),(.0,.150,.330,.030,.215,.290,.050,.14,.028),(-.020,.140,.326,-.060,.200,.290,-.090,.15,.026))):
            F([(x*.35,.112,.254),(x*.8,y1-.022,z1-.008),((x+x2)/2,(y1+y2)/2+.016,(z1+z2)/2+.014),(x2,y2,z2-.030),(x3,y2-.030,(z2+zf)/2-.02),(x3*1.5,y2-.006,zf)],w,.026,n=12,tom=T[i%4],perfil=(.45,.95,1.12,1.10,.95,.16),W=_rabo)
    else:
        for i,(a,zf,y) in enumerate(((-1.,.02,.26),(-.45,-.04,.28),(.1,-.02,.29),(.6,-.05,.28),(1.,.03,.25))): F([(a*.046,.030,.256),(a*.070,.100,.244),(a*.088,.150,.190),(a*.110,.176,.110),(a*.125+.01*(-1)**i,.190,.050),(a*.165,y-.02,zf)],.036,.026,n=12,tom=T[i%4],perfil=PF,W=_mane)
# ================= arco, corda, flecha, aljava
BR=.125; NZ=.055; AL_={'arma_l':1.}
def peso_arco(V): z=np.abs(np.asarray(V)[:,2]); w=.13*np.clip((z-.10)/.62,0,1)**1.7; return {'arma_l':1-w,'tra_r':w}
class Arco:
    """tudo que se poe aqui verga com a corda; dois=1 espelha para a haste de baixo"""
    def __init__(s,g,dois=1): s.g=g; s.J=g.J; s.B=g.B; s.c=g.c; s.dois=dois
    def poe(s,V,F,cl,W=None,tom=1.):
        V=np.asarray(V,float); s.g.poe(V,F,cl,peso_arco(V),tom)
        if s.dois: U=V*A(1,1,-1); s.g.poe(U,[tuple(f)[::-1] for f in F],cl,peso_arco(U),tom)
    def haste(s,P,w,e,cl,n=6,tom=(1.06,.92)): galho(s,[(x,0,z) for x,z in P],w,e,cl,AL_,(1,0,0),n,tom)
    def pega(s,z=.085,cl='couro',cl2='couro2',r=.021,anel='metal',k=6):
        d=s.dois; s.dois=0
        for i in range(k): a=-z+2*z*i/k; b=a+2*z/k; V,F=tubo([(0,0,a+.002),(0,0,(a+b)/2),(0,0,b-.002)],[r*.94,r*1.08,r*.94],7); s.poe(V,vira_(V,F),cl if i%2 else cl2)
        s.dois=d
        if anel: V,F=tubo([(0,0,z-.006),(0,0,z+.004),(0,0,z+.016),(0,0,z+.024)],[r*1.2,r*1.55,r*1.55,r*1.1],8); s.poe(V,vira_(V,F),anel,None,[1.1 if i%2 else .9 for i in range(len(F))])
    def corda(s,x,z,cl='corda',r=.0055):
        for q in(1,-1):
            a=A(x,0,z*q); b=A(-BR,0,NZ); V,F=tubo([a,b],r,4); w=peso_arco([a]); W={k:np.r_[np.full(4,v[0]),np.full(4,float(k=='tra_r'))] for k,v in w.items()}; s.g.poe(V,vira_(V,F),cl,W)
        V,F=tubo([(-BR,0,NZ-.035),(-BR,0,NZ+.035)],r*1.5,5); s.g.poe(V,vira_(V,F),cl,{'tra_r':1.})
    def penas(s,L,cls,w=.03,esp=.016,arco=.05):
        """L=[(x,z,angulo a partir de +z para +x, comprimento)] nas duas faces"""
        for i,(x,z,an,l) in enumerate(L):
            a=rad(an)
            for y in(-1,1): folha(s,(x,y*esp,z),(S(a),y*.02,Co(a)),(0,y,0),l,w if np.isscalar(w) else w[i],cls[i%len(cls)],AL_,arco,(1.1,.92,1.)[i%3])
    def losa(s,x,z,a,b,cl,mb='metal',y=.020,h=.012):
        """losango com moldura nas duas faces"""
        for k in(-1,1): M=lambda u,v,q:(A(x+u,k*(y+q),z+v),AL_); estrela(s,(0,0),losango(a*1.45,b*1.42),M,mb,h,n=(0,k,0)); estrela(s,(0,0),losango(a,b),lambda u,v,q:M(u,v,q+h*.5),cl,h*1.2,n=(0,k,0),claro=1.25,escuro=.82)
    def chapa(s,P,cl,y=.016,h=.006,tom=1.):
        """recorte (x,z) erguido nas duas faces"""
        for k in(-1,1): relevo(s,P,lambda u,v,q:(A(u,k*(y+q),v),AL_),cl,h,None,(),(),tom,-.006,(0,k,0))
def flecha(g,M=None,W=None,haste='haste',pena='pena',ponta='aco',so_cima=0,comp=.70,tom=1.):
    """rabeira em 0, ponta em +z; M = (giro, lugar) para as que ficam na aljava"""
    f=(lambda V:np.asarray(V,float)) if M is None else (lambda V:np.asarray(V,float)@M[0].T+M[1]); W=W or {'arma':1.}; L=.26 if so_cima else comp
    V,F=tubo([(0,0,-.004),(0,0,.012),(0,0,L)],[.0095,.0075,.0075],5); g.poe(f(V),vira_(V,F),haste,W,tom)
    for k in range(3):
        a=TAU*k/3+.5; d=A(Co(a),S(a),0); t=np.cross(d,(0,0,1)); P=[(.006,.010),(.034,.034),(.034,.120),(.006,.158)]; V=[d*r+A(0,0,z)+t*e for e in(-.004,.004) for r,z in P]; F=[(0,1,2,3),(7,6,5,4)]+[(i,(i+1)%4+0,(i+1)%4+4,i+4) for i in range(4)]; g.poe(f(V),vira_(V,F),pena,W,tom*(1.1,.92,1.)[k])
    if not so_cima: V,F=tubo([(0,0,L-.015),(0,0,L+.008),(0,0,L+.022),(0,0,L+.086)],[.010,.014,.028,.001],4); g.poe(f(V),vira_(V,F),ponta,W,[1.12 if i%2 else .88 for i in range(len(F))])
QB,QT=A(-.030,.215,1.085),A(-.215,.200,1.655)   # fundo e boca da aljava no descanso
def aljava(g,cl='couro',aro='couro2',pena='pena',haste='haste',ponta='aco',dy=0.,r=.066,enfeite=None,n=5,meio=None):
    W={'spine_03':1.}; u=un(QT-QB); o=A(0,dy,0); B_,T_=QB+o,QT+o; x=un(np.cross(u,(0,1,0))); y=np.cross(u,x); R=np.stack([x,np.cross(-u,x),-u],1); L=np.linalg.norm(QT-QB)
    V,F=tubo([B_-u*.012,B_+u*.01,B_+u*L*.55,T_],[r*.55,r*.74,r*.92,r*1.04],8); g.poe(V,vira_(V,F),cl,W,[1.06 if i%2 else .92 for i in range(len(F))]); V,F=tubo([T_-u*.030,T_-u*.004],r*.99,8); g.poe(V,vira_(V,F),'escuro',W)
    for t,h,k in((1.,.030,1.12),(.10,.026,.84))+(((meio,.022,.98),) if meio else ()): q=B_+u*L*t; V,F=tubo([q-u*h,q-u*h*.8,q+u*h*.3,q+u*h*.4],[r*k*.98,r*k*1.06,r*k*1.06,r*k*.94],8); g.poe(V,vira_(V,F[:-2]+([] if t==1. else F[-2:])),aro,W,[1.08 if i%2 else .9 for i in range(len(F)-(2 if t==1. else 0))])
    V=np.array([T_-u*.010+(x*Co(TAU*(i+.5)/8)+y*S(TAU*(i+.5)/8))*r*.98 for i in range(8)]); g.poe(V,[tuple(range(8))],'escuro',W)
    for i in range(n):
        a=TAU*i/n+.4; d=(x*Co(a)+y*S(a)); inc=un(u+d*.10); R2=rot3(u,inc)@R; flecha(g,(R2,T_+d*r*.56+inc*(.185+.014*(i%2))),W,haste,pena,so_cima=1,tom=(1.05,.92,1.)[i%3])
    if enfeite:
        d=un(A(-.35,1,.1)); q=B_+u*L*.70; d=un(d-u*(d@u)); placa(g,q+d*r*.86,d,u,.040,.058,enfeite,aro,LOSANGO,.014,W,b=.62,vinco=1.8)
    flecha(g,None,None,haste,pena,ponta)
def rot3(a,b):
    v=np.cross(a,b); K=A((0,-v[2],v[1]),(v[2],0,-v[0]),(-v[1],v[0],0)); return np.eye(3)+K+K@K/(1+a@b)
# ================= roupa
def correia_aljava(g,cl,larg=.036,off=.020,cost=1,fiv='metal'):
    """correia do ombro direito ao quadril esquerdo, com fivela"""
    J,zc=medidas(); s3=J['spine_03'][2]; P=[(-.125,-.10,s3+.105),(-.075,-.15,s3+.045),(.0,-.16,s3-.040),(.075,-.14,s3-.13),(.135,-.08,zc+.06),(.155,-.02,zc+.02)]; Q,N=correia(g,P,larg,cl,.009,off,10)
    correia(g,[(-.118,-.11,s3+.10),(-.125,-.06,s3+.165),(-.125,.01,s3+.185),(-.120,.08,s3+.14),(-.110,.12,s3+.07)],larg,cl,.009,off+.004,6,de=(-.120,.01,s3+.02))
    if cost: correia(g,[(.155,.00,zc+.02),(.12,.10,zc+.07),(.04,.15,s3-.10),(-.06,.16,s3+.0),(-.115,.13,s3+.08)],larg,cl,.009,off,10)
    if fiv:
        i=3; q=Q[i]; n=N[i]; d=un(Q[i+1]-Q[i-1]); X=un(np.cross(n,d)); W=pesa(g,q); q=q+n*.012
        for a,b,c_ in((1,.030,0),(-1,.030,0)): g.poe(*caixa6(q+d*a*.026,X*(larg*.72),n*.005,d*.006),fiv,W); g.poe(*caixa6(q+X*a*larg*.66,X*.006,n*.005,d*.030),fiv,W)
        g.poe(*caixa6(q,X*.005,n*.006,d*.024),fiv,W)
def calca(g,zb,cl='calca',folga=.010,tufo=.022,zt=None):
    J,zc=medidas(); g.casca(lambda C:(C[:,2]<(zt or zc-.02))&(C[:,2]>zb-.03)&(np.abs(C[:,0])<.34),lambda V:folga+tufo*np.exp(-((V[:,2]-(zb+.075))/.060)**2)+.006*np.sin(V[:,2]*52+V[:,0]*30)*(V[:,2]<.80),cl)
def fivela_(g,z,w,h,cl='metal',off=.036,x=0.):
    q=noC(g,centro(g,z),(x*6+1e-5,-1,0),off); W=pesa(g,q); n=un(A(x*6,-1,0)); X=A(-n[1],n[0],0)
    for d,a,b in((A(0,0,h),w,.007),(A(0,0,-h),w,.007)): g.poe(*caixa6(q+d,X*a,n*.007,A(0,0,b)),cl,W)
    for s in(-1,1): g.poe(*caixa6(q+X*s*w,X*.007,n*.007,A(0,0,h)),cl,W)
    g.poe(*caixa6(q+X*w*.2,X*w*.7,n*.008,A(0,0,.005)),cl,W)
def sapato_m(g,l,cl,bico=None,sola='sola',lam=(),cll='metal',salto=.030,larg=1.):
    """bota masculina: peito do pe cheio, bico arredondado, sola e salto; lam = laminas (y, graus que abraca)"""
    J=g.J; o=J['foot_'+l]; s=1 if l=='l' else -1; P=[(.100,.032,.120),(.074,.050,.170),(.0,.057,.182),(-.060,.060,.138),(-.115,.067,.104),(-.170,.066,.084),(-.216,.050,.064),(-.240,.022,.046)]; X=lambda y:o[0]+s*max(0,-y)*.06; oy=o[1]-.030; Z0_=.020
    E=((-1.,0),(-1.,.42),(-.58,.88),(0,1.),(.58,.88),(1.,.42),(1.,0)); R=[[(X(y)+w*larg*a,oy+y,Z0_+(h-Z0_)*b) for a,b in E] for y,w,h in P]; pw=lambda V:(lambda w:{'foot_'+l:1-w,'ball_'+l:w})(np.clip((-(np.asarray(V)[:,1]-o[1])-.11)/.06,0,1))
    V,F=grade(R,1); F=vira_(V,F+[tuple(range(7)),tuple(49+j for j in range(7))]); g.poe(V,F,[(bico if bico and i//7>=4 else cl) for i in range(len(F)-2)]+[cl,bico or cl],pw(V),[1.06 if (i%7) in(2,4) else .94 for i in range(len(F))])
    Q=[(X(y)+w*larg*1.08*k,oy+y*1.02) for k,LL in((1,P),(-1,P[::-1])) for y,w,h in LL]; n=len(Q); V=np.array([(x,y,z) for z in(.0,.024) for x,y in Q]); g.poe(V,vira_(V,[(i,(i+1)%n,(i+1)%n+n,i+n) for i in range(n)]+[tuple(range(n))[::-1],tuple(range(n,2*n))]),sola,pw(V)); g.poe(*caixa6((o[0],oy+.056,salto/2),(.048*larg,0,0),(0,.046,0),(0,0,salto/2+.004)),sola,{'foot_'+l:1.},.85)
    for y,w in lam:   # aba em V sobre o peito do pe
        h=np.interp(-y,[-p[0] for p in P],[p[2] for p in P]); wi=np.interp(-y,[-p[0] for p in P],[p[1] for p in P])*larg; V,F=fita([(X(y)+wi*a*1.05,oy+y+.030*abs(a)-.014,Z0_+(h-Z0_)*b+.004) for a,b in E[1:-1]],[(a,-.25,b) for a,b in((-1,.2),(-.5,1),(0,1),(.5,1),(1,.2))],[(0,-1,-.5)]*5,w,.010); g.poe(V,F,cll,pw(V))
def fio(g,P,larg,cl,off=.022,esp=.008,n=2,W=None):
    """friso desenhado no peito: P em (x,z)"""
    Q=curva(np.array([noC(g,(x*.5,0,z),(x*.5+1e-5,-.16,0),off) for x,z in P]),n)[0]; N=g.c.normal(Q); V,F=fita(Q,N,np.cross(N,np.gradient(Q,axis=0)),larg,esp); g.poe(V,F,cl,W)
def na_grade(R,W):
    """M(u,v,h): u em metros a partir do meio do pano, v em metros a partir do alto"""
    R=np.array(R); nl,nc=R.shape[:2]; W={k:np.asarray(v).reshape(nl,nc) for k,v in W.items()}; Sv=np.r_[0,np.cumsum(np.linalg.norm(np.diff(R[:,nc//2],axis=0),axis=1))]
    def M(u,v,h):
        i=int(np.clip(np.searchsorted(Sv,v)-1,0,nl-2)); t=float(np.clip((v-Sv[i])/(Sv[i+1]-Sv[i]),0,1)); L=R[i]*(1-t)+R[i+1]*t; s_=np.r_[0,np.cumsum(np.linalg.norm(np.diff(L,axis=0),axis=1))]; q=np.clip(s_[-1]/2+u,0,s_[-1]); j=int(np.clip(np.searchsorted(s_,q)-1,0,nc-2)); a=float(np.clip((q-s_[j])/(s_[j+1]-s_[j]),0,1)); p=L[j]*(1-a)+L[j+1]*a
        n=np.cross(R[i,j+1]-R[i,j],R[i+1,j]-R[i,j]); n=un(n); n=n if n@A(p[0],p[1]-.01,0)>0 else -n; return p+n*(h+.005),{k:float((w[i,j]*(1-a)+w[i,j+1]*a)*(1-t)+(w[i+1,j]*(1-a)+w[i+1,j+1]*a)*t) for k,w in W.items()}
    M.alto=Sv[-1]; M.nn=un((R[nl//2,nc//2])*A(1,1,0)); return M
def ramo(g,M,u,v,k,cl='ouro',L=((0,1.,.9),(-52,.72,.62),(52,.72,.62)),lado=0,base=1.):
    """bordado: folhas saindo de (u,v) para cima"""
    for an,l,w in L:
        a=rad(an+lado); d=A(S(a),-Co(a)); t=A(-d[1],d[0]); o=A(u,v)+d*.10*k; P=[o,o+d*l*k*.35+t*w*k*.20,o+d*l*k*.70+t*w*k*.15,o+d*l*k,o+d*l*k*.65-t*w*k*.13,o+d*l*k*.30-t*w*k*.16]; relevo(g,P,M,cl,.005,n=M.nn)
def escamas(g,a,b,n,m,l,w,h,cls,osso=None,off=.006,d=None,t0=0.,t1=1.,ang=(0,360)):
    """aneis de losangos ao longo de a->b"""
    a,b=A(*a),A(*b); e=un(b-a) if d is None else un(d); x=un(A(0,-1,0)-e*(A(0,-1,0)@e)); y=np.cross(e,x)
    for i in range(m):
        c=a+(b-a)*(t0+(t1-t0)*i/max(m-1,1)); T=[ang[0]+(ang[1]-ang[0])*(j+.5*(i%2))/n for j in range(n)]; D=np.array([x*Co(rad(t))+y*S(rad(t)) for t in T]); P=g.c.raio(c,D,off,mx=.3)
        for j in range(n): escama(g,P[j],D[j],e,l,w,h,cls[(i+j)%len(cls)],{osso:1.} if osso else None)
def rosto_cab(g,modo='rabo',chama=0,luva='pele',dedo=None): c=rosto(g,chama); cabelo(g,c,modo); mao(g,'l','punho',luva); mao(g,'r','solta',luva); return c
def capa_(g,cl,barra,forro=None,comp=.98,w0=.215,w1=.40,lb=.055,off=.060,**k): import dallarian as D; return D.manto(g,cl,barra,forro or cl,comp,w0,w1,lb,off,**k)
def greva(g,l,cl,barra,t0=.02,t1=.86,off=.016,abre=.012,lb=.018,quilha=None,V=(),clV=None):
    """cano da bota/greva com frisos em V na canela"""
    cano(g,l,'canela',t0,t1,off,cl,barra,lb,abre=abre,m=5); a,b=g.J['calf_'+l],g.J['foot_'+l]; W={'calf_'+l:1.}
    if quilha: P=[g.c.raio(a+(b-a)*t,(0,-1,0),off+.008+abre*max(0,1-t*2)**2,mx=.2)[0] for t in np.linspace(t0+.10,t1,5)]; VV,F=fita(P,[(0,-1,0)]*5,[(1,0,0)]*5,.015,.008); g.poe(VV,F,quilha,W)
    for t,dz,lg in V:
        D=[(x,-1,0) for x in(-1.6,-.7,0,.7,1.6)]; P=[g.c.raio(a+(b-a)*t+A(0,0,dz*abs(x)/1.6),d,off+.007+abre*max(0,1-t*2)**2,mx=.2)[0] for x,d in zip((-1.6,-.7,0,.7,1.6),D)]; VV,F=fita(P,D,[(0,0,1)]*5,lg,.010); g.poe(VV,F,clV or barra,W)
def pluma(p,P,N,w,cl,W,h=.010,perf=(.50,.92,1.,.95,.66,.04),tom=1.):
    """pena em lamina curva com quilha"""
    Q=curva(np.asarray(P,float),4)[0]; Q=Q[np.linspace(0,len(Q)-1,len(perf)).round().astype(int)]; d=np.gradient(Q,axis=0); d/=np.linalg.norm(d,axis=1,keepdims=True); N=np.broadcast_to(np.asarray(N,float),Q.shape); N=N-d*(N*d).sum(1,keepdims=True); N=N/np.linalg.norm(N,axis=1,keepdims=True); L=np.cross(N,d); V=[]
    for q,n,l,k in zip(Q,N,L,perf): V+=[q-l*w*k-n*.003,q+n*h*min(1,k*1.5),q+l*w*k-n*.003]
    m=len(perf); p.poe(np.array(V),[(3*i+j,3*i+j+1,3*i+j+4,3*i+j+3) for i in range(m-1) for j in(0,1)],cl,W,[tom*(1.10 if j else .88) for i in range(m-1) for j in(0,1)])
def asa_omb(g,l,cls,n=6,comp=.25,sobe=.06,ang=(-105,105),r=.118,w=.036,cam=2,dx=-.055,inc=-6,enc=.68,recua=.03):
    """asa no ombro: penas compridas que saem do pescoco, passam por cima do ombro e viram na ponta"""
    s=1 if l=='l' else -1; o=g.J['upperarm_'+l]+A(s*.012,0,.016); a=rad(inc); Z=A(s*S(a),0,Co(a)); X=A(s*Co(a),0,-S(a)); Y=A(0,1,0); W={'clavicle_'+l:.62,'upperarm_'+l:.38}
    for c in range(cam):
        m=n-c; Lc=comp*enc**c; rr=r+.012*c
        for i in range(m):
            t=ang[0]+(ang[1]-ang[0])*(i+.5)/m; u=Y*S(rad(t))+Z*Co(rad(t)); q=Lc*(1-.22*abs(t)/105); P=[o+X*(dx+q*f)+u*(rr*(.90+.12*S(math.pi*min(1,f*1.1)))+sobe*enc**c*max(0,(f-.45)/.55)**1.6)+Y*recua*f*f for f in(0,.3,.6,.85,1.)]; pluma(g,P,u,w*(1-.1*c),cls[(c+i)%len(cls)] if len(cls)>2 else cls[c%len(cls)],W,.012,tom=(1.05,.93)[i%2])
def asa_bow(k,P,cls,n,l,w,abre=.34,y=.018,t0=.0,t1=.9,h=.010):
    """asa no arco: penas longas deitadas na haste, com a ponta virada para o lado do alvo"""
    Q,_=curva(np.array([(x,0,z) for x,z in P],float),6); d=np.gradient(Q,axis=0); d/=np.linalg.norm(d,axis=1,keepdims=True)
    for i in range(n):
        f=i/max(n-1,1); j=int(round((t0+(t1-t0)*f)*(len(Q)-1))); u=d[j]; o=A(u[2],0,-u[0]); ll=float(np.interp(f,np.linspace(0,1,len(l)),l))
        for yy in(-1,1): B=Q[j]+A(0,yy*(y+.004*(n-i)*.6),0); pluma(k,[B,B+u*ll*.35+o*ll*abre*.42,B+u*ll*.70+o*ll*abre*.85,B+u*ll+o*ll*abre*.80],(0,yy,0),w,cls[i%len(cls)],AL_,h,(.45,.95,1.,.85,.50,.03),(1.05,.93)[i%2])
def asa_arco(k,P,cls,n,l,w,ab=35,y=.020,t0=.05,t1=.95,lf=None):
    """penas ao longo da haste: saem para o lado do alvo e apontam para a ponta"""
    Q,_=curva(np.array([(x,0,z) for x,z in P],float),6); d=np.gradient(Q,axis=0); d/=np.linalg.norm(d,axis=1,keepdims=True); L=[]
    for i in range(n):
        t=t0+(t1-t0)*i/max(n-1,1); j=int(round(t*(len(Q)-1))); u=d[j]; o=A(u[2],0,-u[0]); e=u*Co(rad(ab))+o*S(rad(ab)); ll=(l if np.isscalar(l) else np.interp(t,np.linspace(0,1,len(l)),l)); L.append((Q[j][0],Q[j][2],math.degrees(math.atan2(e[0],e[2])),float(ll)))
    k.penas(L[::-1] if lf else L,cls,w,y)
def ela0():
    """arqueiro do bosque: tunica verde, couro, arco de madeira com a folha dourada"""
    J,zc=medidas(); s3=J['spine_03'][2]; zb=.43; xm=J['upperarm_l'][0]+.150; zv=s3+.060
    g=corpo_g([alt(zc),perna(zb)]+braco(xm)+vcorte(zv,3.),lambda x,y,z,p:'pele' if (p in 'BA' and abs(x)>xm-.03) or (p=='T' and y<.02 and z>zv+3.*abs(x)-.01) else ''); rosto_cab(g)
    V_=lambda C:(C[:,1]<.02)&(C[:,2]>zv+3.*np.abs(C[:,0]))
    R=g.casca(lambda C:(np.abs(C[:,0])<xm)&(C[:,2]>zc-.06)&(C[:,2]<J['neck_01'][2]+.014)&~V_(C),lambda V:.010+.012*sm((np.abs(V[:,0])-xm+.13)/.13),'verde'); debrum(g,R,'barra',.022,.006,lambda P:P[:,2]>zc+.05)
    for an,la in((23,36),(120,57),(-97,70)): Rr,W=saia(g,zc+.005,.285,'verde',None,abre=.085,ang=(an-la,an+la),n=max(4,int(la/8)),m=4,off=.016,pregas=.003,np_=11); beira(g,Rr,W,'barra',.020,.004)
    calca(g,zb); cinto(g,zc+.006,.056,'couro',.014,.020); fivela_(g,zc+.006,.034,.034,x=0.)
    volta(g,centro(g,zc-.040),(0,0,1),.034,'couro2',.012,.040,20,inc=-.030); bolsa(g,-62,zc-.090,'couro',.056,.062,.036,'couro3',off=.062); correia_aljava(g,'couro')
    for l in 'lr':
        s=1 if l=='l' else -1; o,X,Z_,Rs=ombreira(g,l,1,(.142,.134,.098),'couro3','couro2',lb=.022,inc=20,ph=(0,86),off=(.004,-.002,.012)); m=RACA['m']**.6
        for t in(-64,-36): f=rad(50); q=o+X*Co(rad(t))*S(f)*.142*m+A(0,1,0)*S(rad(t))*S(f)*.134*m+Z_*Co(f)*.098*m; botao(g,q,q-o,.015,'metal',{'clavicle_'+l:.62,'upperarm_'+l:.38})
        a,b=J['lowerarm_'+l],J['hand_'+l]
        for i in range(5): t=.26+.155*i; volta(g,a+(b-a)*t,b-a,.050,'couro' if i%2 else 'couro3',.012,.008+.002*(i==0),12,{'lowerarm_'+l:1.},inc=.008*(1 if i%2 else -1))
        g.casca(lambda C,s=s:(C[:,2]<zb)&(C[:,2]>.13)&(C[:,0]*s>0),.014,'bota'); sapato_m(g,l,'bota','bota2'); a,b=J['calf_'+l],J['foot_'+l]; h=a[2]-b[2]; cano(g,l,'canela',(a[2]-zb-.028)/h,(a[2]-zb+.070)/h,.030,'couro3','bota2',.014,abre=.016)
        for t,i in((.66,.010),(.80,-.012)): volta(g,a+(b-a)*t,(0,.1,1),.030,'bota2',.009,.014,10,{'calf_'+l:1.},inc=i)
    k=Arco(g); k.pega(.10,anel=None); k.haste([(.0,.095),(.006,.13),(.030,.20),(.060,.29),(.046,.37),(-.014,.47),(-.090,.535),(-.118,.585),(-.100,.645),(-.066,.662),(-.050,.642)],[.022,.026,.033,.037,.034,.028,.024,.020,.017,.014,.010],[.021,.022,.024,.024,.022,.018,.016,.015,.014,.012,.010],'pau'); k.corda(-BR,.560)
    k.dois=0; k.penas([(.040,.20,2,.10),(.044,.225,36,.06),(.044,.225,-30,.06),(.050,.262,32,.055),(.052,.262,-26,.055)],['ouro'],.017,.020); aljava(g,'couro','couro2',meio=.62)
    return g,dict(BASE,**PELE,**OURO_,verde=(92,122,34),barra=(198,166,70),couro=(122,64,36),couro2=(88,44,28),couro3=(150,82,44),bota=(156,78,40),bota2=(122,58,32),calca=(92,52,38),pau=(206,120,46),corda=(244,228,190),haste=(214,166,90),pena=(200,34,40),escuro=(36,24,24)),dict(MET),{}
def ela():
    """fenix sanvari: casaca vermelha de bordas douradas, gemas verdes, arco-fenix de ouro"""
    J,zc=medidas(); s3=J['spine_03'][2]; zb=.60; g=corpo_g([alt(zc),alt(s3+.095),perna(zb)]+braco(.180),lambda x,y,z,p:'vinho' if p=='A' else 'verm2' if p=='B' else ''); rosto_cab(g,'solto',1)
    g.casca(lambda C:(np.abs(C[:,0])<J['lowerarm_l'][0]+.02)&(C[:,2]>zc-.05)&(C[:,2]<J['neck_01'][2]+.012),lambda V:.010+.008*np.exp(-((np.abs(V[:,0])-J['lowerarm_l'][0]+.03)/.06)**2),'verm'); gola(g,'verm2','metal',.090,24,.020); import dallarian as D; D.cachecol(g,'rubro',z=s3+.150,grosso=.026)
    M=no_peito(g,0,0,.016); relevo(g,[(-.045,s3+.10),(.045,s3+.10),(.060,s3),(.045,zc+.02),(-.045,zc+.02),(-.060,s3)],M,'rubro',.004,xs=(-.03,0,.03),zs=np.arange(zc+.04,s3+.09,.05))
    for s in(-1,1):
        for z,k,an in((s3-.13,.090,24),(s3-.07,.110,32),(s3-.01,.120,40),(s3+.05,.10,52)): a=rad(an); q=noC(g,(s*.006,0,z),(s*.02,-1,0),.024); folha(g,q,A(s*S(a),-.10,Co(a)),(0,-1,0),k,.021,'metal',None,.06)
        fio(g,[(s*.105,s3+.07),(s*.098,s3-.02),(s*.085,s3-.12),(s*.080,zc+.03)],.016,'metal',.014)
    for sg in(-1,1):   # casaca: abas da frente e caudas
        R,W=fralda(g,zc,sg*50,40,.40,'verm','metal',.022,.085,7,6,.026,.03,.6,.1); M=na_grade(R,W); ramo(g,M,sg*-.01,.33,.19); R,W=fralda(g,zc-.01,sg*136,42,.78,'verm','metal',.016,.15,7,8,.030,.07,.5,.35); M=na_grade(R,W); ramo(g,M,0,.68,.22)
    R,W=tabardo(g,zc-.01,.110,.100,.17,'rubro','verm2',.014,ponta=.06,off=.030); cinto(g,zc+.008,.054,'couro',.014,.026); cinto(g,zc+.048,.018,'metal',.014,.024); volta(g,centro(g,zc-.045),(0,0,1),.034,'couro2',.012,.048,20,inc=.034); gema_corpo(g,0,zc+.006,.030,.042,'gema',off=.052); calca(g,zb,'vinho',.010,.018); correia_aljava(g,'couro',off=.030)
    for l in 'lr':
        s=1 if l=='l' else -1; W={'clavicle_'+l:.62,'upperarm_'+l:.38}; ombreira(g,l,2,(.142,.130,.098),'verm2','metal',desce=.055,lb=.022,inc=18,off=(.004,0,.006)); asa_omb(g,l,['metal','ouro'],5,.235,.055,(-88,88),.128,.040); q=J['upperarm_'+l]+A(-s*.060,-.118,.030); gema_corpo(g,0,0,.022,.028,'gema',W={'spine_03':.5,'clavicle_'+l:.5},o=q,d=(s*.2,-1,.25))
        cano(g,l,'ante',.26,.98,.013,'couro2','metal',.026,abre=.014,m=3); a,b=J['lowerarm_'+l],J['hand_'+l]
        for t,k in((.34,1.1),(.88,.8)):
            for d in((0,-1,.15),(0,0,1)): p=g.c.raio(a+(b-a)*t,d,.020,mx=.2)[0]; gema_corpo(g,0,0,.017*k,.023*k,'gema',W={'lowerarm_'+l:1.},o=p,d=d)
        greva(g,l,'bota','metal',.10,.97,.018,.014,.020,'metal',((.80,.030,.024),)); joelho(g,l,'metal','metal',None,.050,.072,z=-.02); k=J['calf_'+l]; p=g.c.raio(k+A(0,0,-.02),(0,-1,0),.052)[0]; gema_corpo(g,0,0,.024,.034,'gema',W={'calf_'+l:.65,'thigh_'+l:.35},o=p,d=(0,-1,0))
        for i in(-1,1): P=[g.c.raio(k+A(0,0,-.02+i*x*.055),(y,-1,0),.030,mx=.2)[0] for x,y in((-1,-1.5),(-.5,-.6),(.5,.6),(1,1.5))]; V,F=fita(P,[(y,-1,0) for y in(-1.5,-.6,.6,1.5)],[(0,0,1)]*4,.022,.010); g.poe(V,F,'metal',{'calf_'+l:.65,'thigh_'+l:.35})
        sapato_m(g,l,'bota',None,lam=((-.020,.030),))
    k=Arco(g); k.pega(.085); H=[(.0,.095),(.030,.15),(.090,.215),(.135,.30),(.130,.39),(.070,.48),(-.010,.55),(-.090,.60),(-.125,.635)]; k.haste(H,[.026,.034,.040,.042,.040,.036,.032,.028,.020],[.020,.022,.024,.024,.022,.020,.018,.016,.012],['metal','verm','verm','verm','metal','metal','ouro','metal']); k.corda(-BR,.625)
    k.losa(.050,.170,.020,.036,'gema',y=.024); asa_bow(k,H[1:8],['metal','ouro'],6,[.20,.25,.22,.13],.036,.42,.018,0,.74); asa_bow(k,H[2:7],['ouro','metal'],4,[.15,.17,.12],.028,.16,.032,0,.70)
    k.dois=0; zt=.700   # cabeca da fenix na ponta de cima, cauda na de baixo
    for y in(-1,1):
        Mf=lambda u,v,h,y=y:(A(u,y*(.020+h),v),AL_); r_=lambda P,cl,h:relevo(k,P,Mf,cl,h,base=-.018,n=(0,y,0))
        r_([(-.160,zt-.075),(-.090,zt-.100),(-.030,zt-.070),(.030,zt-.050),(.066,zt-.020),(.060,zt+.030),(.020,zt+.062),(-.060,zt+.070),(-.130,zt+.040),(-.165,zt-.010)],'metal',.014); r_([(.050,zt+.036),(.110,zt+.022),(.150,zt-.018),(.158,zt-.062),(.130,zt-.038),(.085,zt-.026),(.050,zt-.030)],'ouro',.010); r_([(-.060,zt+.048),(.000,zt+.046),(.062,zt+.018),(.062,zt+.034),(.010,zt+.070),(-.060,zt+.078)],'ouro',.022); r_([(-.030,zt+.018),(.006,zt+.032),(.034,zt+.012),(.004,zt+.002)],'gema',.022)
    k.penas([(-.11,zt+.01,-118+i*25,l) for i,l in enumerate((.13,.16,.17,.16,.13))],['ouro','metal'],.027,.014); k.haste([(-.125,-.625),(-.165,-.69),(-.235,-.745),(-.320,-.765)],[.022,.026,.020,.003],[.014,.012,.010,.003],'metal')
    aljava(g,'couro2','metal','pena','ouro','ouro')
    return g,dict(BASE,**PELE,**OURO_,verm=(172,24,40),verm2=(116,20,34),rubro=(206,30,42),vinho=(88,34,40),couro=(112,60,42),couro2=(84,42,36),bota=(112,56,46),gema=(24,190,72),corda=(250,232,160),haste=(240,190,80),pena=(206,34,40),escuro=(36,24,24)),dict(MET),dict(gema=.3,iris=.9)
def elac():
    """cacador carmesim: preto com ouro, capa vermelha, arco negro de garras douradas"""
    J,zc=medidas(); s3=J['spine_03'][2]; zb=.55; g=corpo_g([alt(zc),alt(s3+.095),perna(zb)]+braco(.180),lambda x,y,z,p:'preto2' if p in 'AB' else ''); rosto_cab(g)
    torso(g,zc+.0,s3+.095,'preto',None,.016,x=.180); torso(g,s3+.06,1.64,'preto',None,.018,x=.130); gola(g,'preto','metal',.100,22,.022); capa_(g,'capa','metal','capa2',1.02,w1=.44,off=.062,y1=.09,bicos=lambda j:.05*(j%4==2))
    for s in(-1,1):
        fio(g,[(s*.018,s3+.045),(s*.065,s3+.060),(s*.120,s3+.085)],.015,'metal'); fio(g,[(s*.020,s3+.020),(s*.070,s3+.030),(s*.135,s3+.045)],.015,'metal'); fio(g,[(s*.004,s3-.055),(s*.060,s3-.010),(s*.145,s3+.010)],.017,'metal'); fio(g,[(s*.004,s3-.115),(s*.050,s3-.080),(s*.095,s3-.020)],.013,'metal'); fio(g,[(s*.004,zc+.03),(s*.060,zc+.085),(s*.155,zc+.110)],.018,'metal'); fio(g,[(s*.118,s3-.01),(s*.108,s3-.07),(s*.088,zc+.10)],.011,'rubro'); fio(g,[(s*.050,s3+.13),(s*.095,s3+.118)],.010,'rubro')
    fio(g,[(0,s3-.05),(0,s3-.14),(0,zc+.04)],.012,'metal'); gema_corpo(g,0,s3+.035,.027,.042,'gema',off=.028)
    for sg in(-1,1):
        fralda(g,zc,sg*132,46,.56,'preto','metal',.014,.045,7,7,.020,.06,.6,.2)
        R,W=fralda(g,zc,sg*84,26,.44,'preto','metal',.022,.075,5,6,.020,.12,.6,.1); R,W=fralda(g,zc+.006,sg*30,25,.46,'preto','metal',.028,.080,4,6,.020,.19,.62,.1); M=na_grade(R,W)
        for u in(-.035,.035): relevo(g,[(u-.005,.05),(u+.005,.05),(u+.005,.34),(u-.005,.34)],M,'rubro',.004,zs=(.12,.19,.26),n=M.nn)
        relevo(g,[(-.05,.345),(0,.415),(.05,.345),(.05,.365),(0,.440),(-.05,.365)],M,'rubro',.004,n=M.nn)
    calca(g,zb,'calca',.012,.026)
    for l in 'lr':
        s=1 if l=='l' else -1; W={'clavicle_'+l:.62,'upperarm_'+l:.38}; a,b=J['upperarm_'+l],J['lowerarm_'+l]; cano(g,l,'braco',.24,.52,.020,'preto','metal',.018,abre=.006,m=2); escamas(g,a,b,9,4,.062,.052,.008,('preto','preto2'),'upperarm_'+l,.006,t0=.60,t1=.92)
        ombreira(g,l,1,(.134,.124,.098),'preto','metal',lb=.018,inc=18,off=(.002,0,.006)); asa_omb(g,l,['metal','ouro'],6,.245,.075,(-112,112),.124,.036)
        cano(g,l,'ante',.16,.96,.015,'preto','metal',.022,abre=.020,m=3); a,b=J['lowerarm_'+l],J['hand_'+l]
        for d in(0,-1),(-.7,.7),(.7,-.9): P=[g.c.raio(a+(b-a)*t,(0,d[0]*Co(t*2)-.3,d[1]*-1+t),.022,mx=.2)[0] for t in(.26,.45,.66,.84)]; V,F=fita(P,[p-(a+(b-a)*t) for p,t in zip(P,(.26,.45,.66,.84))],[np.cross(b-a,p-(a+(b-a)*t)) for p,t in zip(P,(.26,.45,.66,.84))],.013,.007); g.poe(V,F,'metal' if d[1]!=.7 else 'rubro',{'lowerarm_'+l:1.})
        greva(g,l,'preto','metal',.04,.90,.018,.016,.020,'rubro',((.30,.055,.018),(.86,.030,.024))); joelho(g,l,'preto','metal','gema',.066,.100); sapato_m(g,l,'preto',None,'metal',((.0,.026),(-.070,.022)))
    k=Arco(g); k.pega(.085,'preto','preto2'); H=[(.0,.095),(.014,.15),(.044,.21),(.060,.30),(.040,.39),(-.010,.47),(-.070,.54),(-.110,.60)]; k.haste(H,[.026,.032,.036,.036,.034,.030,.026,.020],[.020,.022,.022,.022,.020,.018,.016,.014],['metal','metal','verm','preto','verm','verm','metal']); k.corda(-BR,.585,'cordae')
    k.haste([(.030,.155),(-.030,.185),(-.068,.240),(-.050,.300),(-.012,.305)],[.024,.022,.020,.014,.003],[.016,.016,.014,.010,.003],'metal'); k.haste([(.010,.12),(.060,.130),(.105,.170)],[.022,.018,.003],[.014,.012,.003],'metal')
    for x,z,dx,dz in((.040,.37,.085,.075),(.005,.44,.075,.085)): k.haste([(x-.02,z),(x+dx*.5,z+dz*.35),(x+dx,z+dz)],[.022,.016,.003],[.018,.012,.003],'metal')
    k.haste([(-.120,.575),(-.125,.620),(-.090,.665),(-.035,.672)],[.030,.030,.022,.003],[.018,.018,.014,.003],'metal'); k.haste([(-.120,.62),(-.160,.650),(-.180,.690)],[.018,.014,.003],[.012,.010,.003],'metal'); k.chapa([(.030,.215),(.066,.245),(.072,.315),(.045,.380),(.050,.30)],'gema',.020)
    aljava(g,'preto','metal','pena','ouro',dy=.030)
    return g,dict(BASE,**PELE,**OURO_,preto=(52,46,54),preto2=(36,32,40),calca=(44,38,44),verm=(178,22,30),rubro=(196,26,36),capa=(176,18,30),capa2=(118,12,26),gema=(236,30,44),corda=(200,190,180),cordae=(120,104,96),haste=(176,120,70),pena=(206,30,38),escuro=(26,20,24)),dict(MET,preto=.25),dict(gema=.25)
def elae():
    """flecha estelar: azul com arabescos de ouro, gemas que brilham, capa com constelacoes"""
    J,zc=medidas(); s3=J['spine_03'][2]; zb=.55; g=corpo_g([alt(zc),alt(s3+.095),alt(s3-.10),perna(zb)]+braco(.180),lambda x,y,z,p:'noite' if p in 'AB' else ''); rosto_cab(g)
    torso(g,zc,s3-.09,'noite',None,.012,x=.180); torso(g,s3-.10,s3+.095,'azul',None,.018,x=.172); torso(g,s3+.06,1.64,'noite',None,.016,x=.130); gola(g,'noite','metal',.096,24,.022); import dallarian as D
    R,W=capa_(g,'capa','metal','capa2',1.06,w1=.46,lb=.075,off=.062,y1=.09); M=na_grade(R,W); rg=np.random.default_rng(5); Es=[(-.20,.62),(-.11,.70),(-.16,.82),(-.02,.86),(.10,.74),(.17,.64),(.22,.80),(.06,.52),(-.08,.46),(.15,.40),(-.24,.48),(.0,.66)]
    for i,(u,v) in enumerate(Es): k=.030 if i in(1,4,6) else .017; relevo(g,[(u+x*k,v+y*k) for x,y in pontas(4,1.,.28)],M,'ouro',.006,n=(0,1,0))
    for a,b in((0,1),(1,2),(2,3),(4,5),(4,6),(7,9)): p,q=A(*Es[a]),A(*Es[b]); t=un(q-p); n_=A(-t[1],t[0])*.0032; relevo(g,[p+n_,q+n_,q-n_,p-n_],M,'ouro',.003,n=(0,1,0))
    for s in(-1,1):
        fio(g,[(s*.012,s3+.080),(s*.070,s3+.085),(s*.135,s3+.050),(s*.150,s3-.020),(s*.110,s3-.075),(s*.060,s3-.100)],.018,'metal'); fio(g,[(s*.060,s3-.100),(s*.085,s3-.150),(s*.060,zc+.045)],.014,'metal',.016); fio(g,[(s*.030,s3+.045),(s*.070,s3+.050),(s*.085,s3+.010),(s*.055,s3-.005)],.012,'metal'); fio(g,[(s*.004,s3-.150),(s*.035,s3-.070),(s*.045,s3-.025)],.014,'metal'); relevo(g,[(s*.008,s3-.12),(s*.030,s3-.065),(s*.032,s3-.035),(s*.008,s3-.060)],no_peito(g,0,0,.020),'azul2',.003)
    q=noC(g,(0,0,s3+.050),(0,-1,0),.030); M=no_corpo(g,q,(0,-1,.1)); estrela(g,(0,0),[(0,.075),(.016,.020),(.058,.010),(.018,-.012),(0,-.090),(-.018,-.012),(-.058,.010),(-.016,.020)],M,'metal',.014); estrela(g,(0,.0),[(0,.048),(.011,.011),(.036,.004),(.011,-.009),(0,-.048),(-.011,-.009),(-.036,.004),(-.011,.011)],lambda x,z,h:M(x,z,h+.008),'gema',.018)
    for sg in(-1,1):
        fralda(g,zc,sg*122,52,.34,'azul','metal',.016,.045,7,5,.020,.05,.55); fralda(g,zc+.004,sg*52,26,.30,'azul','metal',.024,.065,5,5,.018,.12,.6); fralda(g,zc+.004,sg*20,13,.22,'noite','metal',.032,.08,3,4,.014,.07,.6)
    R,W=tabardo(g,zc-.01,.080,.070,.10,'azul','metal',.014,ponta=.09,off=.040); cinto(g,zc+.008,.052,'couro',.014,.028); fivela_(g,zc+.008,.034,.034,off=.046); cinto(g,zc+.046,.014,'metal',.014,.022); volta(g,centro(g,zc-.045),(0,0,1),.030,'couro2',.012,.046,20,inc=.036)
    WP={'pelvis':.75,'thigh_r':.25}; d=un(A(-.85,-.62,0)); q=g.c.raio(centro(g,zc-.045),d,.064)[0]; placa(g,q,d,(0,0,1),.062,.070,'azul','metal',LOSANGO,.016,WP,b=.66); gema_corpo(g,0,0,.018,.026,'gema',W=WP,o=q+d*.020,d=d); R,W=saia(g,zc-.085,lambda a:.27,'pano',None,abre=.030,ang=(-66,-38),n=5,m=4,off=.075,pregas=.008,np_=26,coxa=.6)
    calca(g,zb,'noite',.008,.012)
    for l in 'lr':
        s=1 if l=='l' else -1; W={'clavicle_'+l:.62,'upperarm_'+l:.38}; o,X,Z,Rs=ombreira(g,l,3,(.146,.136,.108),'azul','metal',desce=.052,lb=.022,inc=18,bico=.14,off=(.004,0,.008),cores=['azul','azul2','azul']); m=RACA['m']**.6; d=un(X*.35+A(0,-.6,0)+Z*.75); q=o+(X*.35*.146+A(0,-.6,0)*.136+Z*.75*.108)*m*1.03; gema_corpo(g,0,0,.022,.034,'gema',W=W,o=q,d=d)
        a,b=J['lowerarm_'+l],J['hand_'+l]; cano(g,l,'ante',.14,.96,.015,'azul','metal',.022,abre=.022,m=3)
        for d in((0,-1,.25),(0,0,1)): p=g.c.raio(a+(b-a)*.30,d,.030,mx=.2)[0]; gema_corpo(g,0,0,.034,.024,'gema',W={'lowerarm_'+l:1.},o=p,d=d); p=g.c.raio(a+(b-a)*.74,d,.020,mx=.2)[0]; placa(g,p,d,(1,0,0),.018,.050,'noite','metal',LOSANGO,.010,{'lowerarm_'+l:1.})
        a,b=J['thigh_'+l],J['calf_'+l]; WT={'thigh_'+l:1.}
        for t in(.56,): D_=[(x,-1,0) for x in(-2.4,-1.,0,1.,2.4)]; P=[g.c.raio(a+(b-a)*t+A(0,0,.05*abs(x)/2.4),e,.020,mx=.2)[0] for x,e in zip((-2.4,-1.,0,1.,2.4),D_)]; V,F=fita(P,D_,[(0,0,1)]*5,.022,.010); g.poe(V,F,'metal',WT)
        g.casca(lambda C,s=s:(C[:,2]<a[2]-.20)&(C[:,2]>zc-.36)&(C[:,0]*s>0)&(np.abs(C[:,0])<.34),.020,'azul')
        greva(g,l,'azul','metal',.04,.92,.018,.018,.020,'metal',((.42,.060,.016),)); joelho(g,l,'azul2','metal','gema',.078,.125,off=.034); sapato_m(g,l,'noite',None,'metal',((.0,.034),)); p=g.c.raio(J['foot_'+l]+A(0,0,.02),(0,-1,0),.030,mx=.2)[0]; gema_corpo(g,0,0,.016,.026,'azul2',W={'calf_'+l:.5,'foot_'+l:.5},o=p,d=(0,-1,.3))
    k=Arco(g); k.pega(.085,'couro','couro2'); H=[(.0,.095),(.004,.14),(.030,.205),(.044,.29),(.014,.385),(-.050,.47),(-.105,.54),(-.118,.59),(-.098,.640),(-.062,.655),(-.046,.636)]; k.haste(H,[.024,.030,.046,.052,.038,.030,.024,.020,.018,.015,.010],[.019,.020,.020,.020,.018,.016,.015,.014,.013,.012,.010],['metal','metal','azul','azul','azul','metal','metal','metal','metal','metal']); k.corda(-BR,.565,'gema',.007)
    for P in([(.055,.17),(.078,.24),(.090,.315),(.110,.40)],[(.060,.36),(.030,.43),(-.030,.50)],[(-.015,.17),(-.010,.26),(-.022,.35),(-.060,.44)]): k.haste(P,[.006,.010,.010,.003],[.026,.026,.024,.008],'metal',5) if len(P)==4 else k.haste(P,[.004,.009,.006],[.024,.022,.018],'metal',5)
    k.haste([(.045,.325),(.085,.300),(.120,.225)],[.022,.018,.003],[.016,.012,.003],'metal'); k.haste([(.0,.120),(.045,.125),(.080,.155)],[.020,.014,.003],[.016,.010,.003],'metal')
    for y in(-1,1): M=lambda u,v,h,y=y:(A(.034+u,y*(.020+h),.262+v),AL_); estrela(k,(0,0),losango(.042,.066),M,'metal',.010,n=(0,y,0)); estrela(k,(0,0),pontas(4,.030,.010,alt=.046)[0:8],lambda u,v,h,y=y:(A(.034+u,y*(.027+h),.262+v),AL_),'gema',.014,n=(0,y,0))
    aljava(g,'noite','metal','pena','ouro',dy=.030,enfeite='gema')
    return g,dict(BASE,**PELE,**OURO_,azul=(46,66,176),azul2=(74,104,216),noite=(42,40,84),capa=(112,122,214),capa2=(146,142,206),pano=(222,214,232),couro=(106,60,46),couro2=(74,42,38),gema=(44,206,255),corda=(150,240,255),haste=(220,170,70),pena=(40,92,224),escuro=(24,22,44)),dict(MET,azul=.35,azul2=.4),dict(gema=.8)
def elaf():
    """asa da fenix: peito esquerdo nu com a tatuagem, ombreira de aguia, arco com orbes"""
    J,zc=medidas(); s3=J['spine_03'][2]; zb=.55; XB=J['lowerarm_l'][0]
    dg=lambda x,z:(z-(s3+.02))-1.05*(x-.0)   # faixa: cobre o lado direito, do ombro direito ao quadril esquerdo
    lim=[((0,0,s3+.02),(-1.05,0,1),lambda C:np.abs(C[:,0])<.21)]
    g=corpo_g([alt(zc),perna(zb),alt(zc+.10)]+lim,lambda x,y,z,p:('pele' if x>0 or abs(x)>.34 else 'vinho') if p in 'AB' else '' if p=='P' else 'pele' if dg(x,z)<.02 and z>zc+.05 else ''); rosto_cab(g)
    r_=g.casca(lambda C:(C[:,2]>zc+.05)&(C[:,2]<J['neck_01'][2]+.0)&(dg(C[:,0],C[:,2])>0)&(C[:,0]>-.37)&(np.abs(C[:,0])<.5),.014,'vinho'); g.casca(lambda C:(C[:,2]>zc-.05)&(C[:,2]<zc+.10)&(np.abs(C[:,0])<.25),.016,'vinho')
    # faixa larga e placas
    import dallarian as D; P=[(-.120,-.10,s3+.13),(-.06,-.14,s3+.065),(.03,-.15,s3-.03),(.10,-.12,s3-.115),(.145,-.06,zc+.085)]; correia(g,P,.085,'rubro',.014,.022,10); correia(g,[(x-.012,y,z+.048) for x,y,z in P],.016,'metal',.018,.022,10); correia(g,[(x+.012,y,z-.048) for x,y,z in P[:-1]],.014,'metal',.018,.022,10); correia(g,[(.15,.02,zc+.09),(.10,.12,s3-.10),(.0,.15,s3-.01),(-.09,.14,s3+.08)],.080,'rubro',.014,.020,8)
    for z in(s3-.06,s3-.15): fio(g,[(-.165,z+.030),(-.11,z),(-.05,z-.012)],.014,'metal',.016)
    d=un(A(-.30,-1,.15)); q=noC(g,(-.085,0,s3+.085),(-.08,-1,0),.040); W=pesa(g,q); placa(g,q,d,(0,0,1),.046,.056,'metal','ouro',HEXA,.014,W); joia(g,q+d*.014,d,.026,W,1.3,'gema','metal',8); [folha(g,q+A(0,-.004,-.04),A(S(rad(a)),-.1,-Co(rad(a))),(0,-1,0),l,.016,'metal',W,.02) for a,l in((0,.10),(28,.075),(-28,.075))]
    # tatuagem: cabeca e asa de fogo no peito esquerdo, cauda roxa no braco
    Mp=no_peito(g,0,0,.0015); tt=lambda P,cl,h=.0012:relevo(g,[(.105+(x-.105)*1.28,s3+.045+(z-s3-.045)*1.35) for x,z in P],Mp,cl,h,base=-.003,xs=(.06,.10,.14),zs=(s3+.03,s3+.07))
    tt([(.045,s3+.085),(.070,s3+.100),(.095,s3+.092),(.120,s3+.105),(.160,s3+.080),(.172,s3+.030),(.150,s3-.010),(.145,s3+.030),(.125,s3+.005),(.120,s3+.045),(.095,s3+.030),(.090,s3+.060),(.066,s3+.050),(.070,s3+.075)],'fogo'); tt([(.085,s3+.084),(.120,s3+.092),(.150,s3+.070),(.155,s3+.040),(.130,s3+.060),(.110,s3+.058)],'fogo2',.0025)
    a,b=J['upperarm_l'],J['lowerarm_l']; WU={'upperarm_l':1.}
    for i,(t,an,l,w,cl) in enumerate(((.16,-60,.13,.026,'fogo'),(.20,-15,.14,.026,'fogo2'),(.22,-105,.13,.024,'fogo'),(.40,-75,.14,.024,'roxo'),(.44,-35,.15,.024,'fogo'),(.58,-58,.14,.020,'roxo'),(.14,20,.10,.022,'roxo'))):
        P=[];Q=[]; 
        for k,wk in((0,.25),(.35,1.),(.7,.7),(1,.05)):
            c=a+(b-a)*(t+k*l/.274)
            for sgn in(-1,1): e=rad(an+sgn*wk*w/.055*57*.5); P.append(g.c.raio(c,(0,S(e),Co(e)),.0015,mx=.2)[0])
        g.poe(P,[(2*i_,2*i_+1,2*i_+3,2*i_+2) for i_ in range(3)],cl,WU)
    # cintura
    for z,lg,cl,of,inc in((zc+.030,.075,'rubro',.022,.006),(zc-.020,.060,'vinho',.032,-.022),(zc-.045,.045,'rubro',.040,.026)): volta(g,centro(g,z),(0,0,1),lg,cl,.014,of,20,inc=inc)
    for z,inc,of in((zc+.066,.006,.026),(zc-.004,-.014,.036)): volta(g,centro(g,z),(0,0,1),.014,'metal',.016,of,20,inc=inc)
    q=noC(g,centro(g,zc+.02),(0,-1,0),.044); W=pesa(g,q); placa(g,q,(0,-1,0),(0,0,1),.040,.048,'metal','ouro',ESCUDO,.014,W); gema_corpo(g,0,0,.010,.016,'escuro','ouro',W=W,o=q+A(0,-.018,.004),d=(0,-1,0))
    for sg in(-1,1):
        fralda(g,zc-.01,sg*128,50,.26,'vinho','metal',.022,.05,7,4,.020,.03,.55); R,W=fralda(g,zc-.01,sg*62,28,.24,'metal','ouro',.036,.065,5,4,.020,.05,.6); M=na_grade(R,W); relevo(g,[(-.05,.02),(.05,.02),(.045,.10),(-.045,.10)],M,'vinho',.004,n=M.nn); e=M(0,.155,.006); estrela(g,(0,0),losango(.024,.034),lambda x,z,h:M(x,.155-z,h+.004),'gema',.016,n=M.nn); fralda(g,zc-.01,sg*27,13,.27,'vinho','metal',.044,.09,3,4,.018,.09,.6)
    q=noC(g,centro(g,zc-.055),(0,-1,0),.060); W={'pelvis':.55,'tab1':.45}
    for a_,l in((52,.10),(-52,.10),(26,.14),(-26,.14),(0,.17)): folha(g,q+A(0,-.004*(3-abs(a_)/26),0),A(S(rad(a_)),-.12,-Co(rad(a_))),(0,-1,0),l,.024,'metal' if a_ else 'ouro',W,.02)
    calca(g,zb,'vinho',.010,.024)
    for l in 'lr': escamas(g,J['thigh_'+l]+A(0,0,-.19),J['calf_'+l]+A(0,0,.10),9,4,.095,.066,.006,('quilt','vinho'),'thigh_'+l,.011)
    # ombreira da aguia no ombro direito
    W={'clavicle_r':.62,'upperarm_r':.38}; ombreira(g,'r',2,(.146,.136,.104),'vinho','metal',desce=.050,lb=.022,inc=18,off=(.004,0,.006)); asa_omb(g,'r',['rubro','azul','vinho2'],7,.265,.0,(-112,112),.132,.036,3,-.03,-26,.74); o=J['upperarm_r']+A(-.010,-.128,.092); dn=un(A(.25,-.95,-.05))
    for y in(-1,1):   # cabeca de aguia: bico para a frente
        X=dn; Yv=un(np.cross((0,0,1),X)); Mq=lambda u,v,h,y=y:(o+X*u*1.45+Yv*y*((.036*(1-.72*min(1,max(0,(u+.02)/.10)))*(1-.55*min(1,max(0,v/.050)))+h*.8)*(1 if h>-.02 else 0)+min(0,h)*.0)+A(0,0,1)*v*1.45,W); relevo(g,[(-.120,.020),(-.060,.052),(.0,.056),(.050,.036),(.088,.0),(.082,-.040),(.060,-.018),(.020,-.026),(-.030,-.040),(-.090,-.030)],Mq,'metal',.010,base=-.030,n=Yv*y); relevo(g,[(.045,.036),(.088,.0),(.082,-.040),(.060,-.018)],Mq,'ouro',.014,n=Yv*y); relevo(g,[(-.010,.012),(.022,.022),(.034,.010),(.008,.002)],Mq,'gema',.018,n=Yv*y)
    for i in range(3): folha(g,o+A(.0,.02,.03)-dn*.03,-dn+A(-.3*(i-1),.1,.35),(0,0,1),.16,.026,'metal' if i%2 else 'ouro',W,.05)
    volta(g,J['neck_01']+A(0,-.006,.006),(0,-.25,1),.028,'metal',.012,.014,14,{'spine_03':.7,'neck_01':.3},mx=.10) if 0 else None
    # bracadeiras: direita alta com gema, esquerda de tiras
    cano(g,'r','ante',.06,.96,.016,'rubro','metal',.022,abre=.026,m=3); a,b=J['lowerarm_r'],J['hand_r']
    for d in((0,-1,.2),(0,0,1)): p=g.c.raio(a+(b-a)*.58,d,.024,mx=.2)[0]; joia(g,p,d,.019,{'lowerarm_r':1.},1.5,'gema','metal',8); p=g.c.raio(a+(b-a)*.10,d,.036,mx=.2)[0]; folha(g,p,A(.9,0,0)+A(*d)*.35,d,.095,.026,'metal',{'lowerarm_r':1.},0.)
    a,b=J['lowerarm_l'],J['hand_l']
    for i in range(4): t=.36+.18*i; volta(g,a+(b-a)*t,b-a,.054,'rubro' if i%2 else 'vinho',.012,.008,12,{'lowerarm_l':1.},inc=.008*(1 if i%2 else -1))
    volta(g,a+(b-a)*.30,b-a,.018,'metal',.014,.010,12,{'lowerarm_l':1.}); volta(g,a+(b-a)*.96,b-a,.016,'metal',.014,.010,12,{'lowerarm_l':1.})
    for l in 'lr':
        s=1 if l=='l' else -1; greva(g,l,'rubro','metal',.10,.92,.018,.018,.020,None,((.42,.060,.022),(.64,.050,.020),(.88,.030,.022)),'metal'); k=J['calf_'+l]; WJ={'calf_'+l:.6,'thigh_'+l:.4}; p=g.c.raio(k,(0,-1,0),.030)[0]
        for a_,l_,cl in((-64,.100,'teal'),(64,.100,'teal'),(-36,.125,'teal2'),(36,.125,'teal2'),(0,.120,'teal')): folha(g,p+A(0,.010,-.01),A(S(rad(a_)),.10,Co(rad(a_))),(0,-1,.1),l_,.030,cl,WJ,.05)
        for a_,l_ in((-52,.085),(52,.085),(-25,.105),(25,.105),(0,.120)): folha(g,p+A(0,-.012-.004*(a_==0),-.055),A(S(rad(a_)),.02,Co(rad(a_))),(0,-1,.1),l_,.024,'metal' if a_ else 'ouro',WJ,.04)
        sapato_m(g,l,'rubro','metal','metal',((-.010,.026),))
    k=Arco(g); k.pega(.085,'couro','couro2'); H=[(.0,.095),(-.006,.13),(.012,.20),(.034,.29),(.010,.37),(-.040,.44),(-.095,.49),(-.115,.535),(-.095,.575)]; k.haste(H,[.024,.028,.034,.036,.034,.032,.032,.030,.024],[.020,.022,.024,.024,.022,.020,.018,.018,.016],'vinho2'); k.corda(-BR,.520,'gema',.007)
    k.haste([(-.100,.545),(-.060,.620),(.0,.685),(.075,.740)],[.030,.030,.020,.002],[.016,.014,.010,.002],'gema'); k.haste([(-.145,.50),(-.100,.560),(-.055,.575)],[.016,.022,.006],[.024,.024,.010],'metal')
    V,F=tubo([(.004,q_,.235) for q_ in(-.040,-.030,.030,.040)],[.022,.040,.040,.022],10); k.poe(V,F,'gema',None,1.); V,F=tubo([(.004+.050*Co(t),0,.235+.050*S(t)) for t in np.linspace(0,TAU,10,endpoint=False)],.012,6,1); k.poe(V,vira_(V,F),'metal')
    for P in([(.040,.20),(.090,.235),(.095,.300),(.060,.345)],[(-.030,.21),(-.085,.235),(-.100,.290)],[(-.030,.26),(-.060,.31),(-.050,.37)],[(.05,.27),(.030,.36),(-.030,.43),(-.085,.47)]): k.haste(P,[.020,.022,.016,.003][:len(P)] if len(P)==4 else [.018,.016,.003],[.018,.018,.014,.003][:len(P)] if len(P)==4 else [.016,.012,.003],'metal' if P[0][0]>0 else 'ouro')
    aljava(g,'couro2','couro','pena','ouro')
    return g,dict(BASE,**PELE,**OURO_,vinho=(104,24,36),vinho2=(122,30,38),quilt=(124,32,44),rubro=(160,28,40),azul=(44,74,150),teal=(24,128,136),teal2=(40,164,166),couro=(118,62,40),couro2=(86,40,32),gema=(56,220,236),fogo=(238,98,40),fogo2=(252,182,64),roxo=(140,62,150),corda=(150,240,250),haste=(220,170,70),pena=(200,30,38),escuro=(34,22,26)),dict(MET),dict(gema=.7)
def elab():
    """alvorada branca: placas brancas e ouro, capa vermelha forrada de azul, arco de penas brancas"""
    J,zc=medidas(); s3=J['spine_03'][2]; zb=.60; g=corpo_g([alt(zc),alt(s3+.095),perna(zb)]+braco(.180),lambda x,y,z,p:'azul' if p in 'AB' else ''); c=rosto_cab(g); import dallarian as D
    torso(g,zc+.0,s3+.095,'branco',None,.018,x=.180,classe=lambda q:'azul' if q[2]<s3-.045-.25*abs(q[0]) and abs(q[0])>.055 and q[2]<s3-.05 else 'branco'); torso(g,s3+.06,1.64,'branco',None,.018,x=.130); gola(g,'azul','metal',.090,24,.022); R,W=capa_(g,'verm','metal','azul2',1.06,w1=.47,lb=.050,off=.066,prega=.024,y1=.11)
    q=c.m((0,-.112,.170)); M=no_corpo(g,q,(0,-1,.1),W=CABE); estrela(g,(0,0),[(0,.040),(.010,.010),(.020,0),(0,-.028),(-.020,0),(-.010,.010)],M,'metal',.010); estrela(g,(0,0),losango(.009,.015),lambda x,z,h:M(x,z,h+.006),'gema',.010)
    for s in(-1,1): P=[c.m(p) for p in((0,-.108,.166),(s*.040,-.100,.172),(s*.074,-.074,.182),(s*.090,-.040,.188))]; V,F=fita(P,[p-c.m((0,0,.17)) for p in P],[(0,0,1)]*4,.011,.006); g.poe(V,F,'metal',CABE)
    for s in(-1,1):
        fio(g,[(s*.012,s3-.060),(s*.060,s3-.020),(s*.145,s3-.030)],.016,'metal',.022); fio(g,[(s*.135,s3+.060),(s*.085,s3+.055),(s*.070,s3+.010),(s*.100,s3-.010),(s*.120,s3+.018)],.014,'metal',.022); fio(g,[(s*.055,s3-.055),(s*.078,s3-.110),(s*.050,zc+.070)],.014,'metal',.021); fio(g,[(s*.004,s3-.165),(s*.050,s3-.090)],.013,'metal',.021)
    q=noC(g,(0,0,s3+.045),(0,-1,0),.030); M=no_corpo(g,q,(0,-1,.1)); estrela(g,(0,0),[(0,.060),(.012,.022),(.050,.045),(.026,.010),(.088,.012),(.030,-.012),(.040,-.045),(.012,-.030),(0,-.075),(-.012,-.030),(-.040,-.045),(-.030,-.012),(-.088,.012),(-.026,.010),(-.050,.045),(-.012,.022)],M,'metal',.014); estrela(g,(0,0),losango(.020,.032),lambda x,z,h:M(x,z,h+.008),'gema',.018)
    for sg in(-1,1):
        fralda(g,zc-.04,sg*122,54,.32,'branco','metal',.016,.040,6,5,.022,.06,.6); fralda(g,zc,sg*74,34,.36,'branco','metal',.026,.075,5,5,.024,.06,.62); fralda(g,zc+.004,sg*70,32,.20,'branco','metal',.040,.060,5,4,.024,.05,.5); fralda(g,zc+.004,sg*25,12,.27,'azul','metal',.040,.08,3,5,.016,.11,.6)
    R,W=tabardo(g,zc-.01,.100,.090,.20,'branco','metal',.014,ponta=.07,off=.036)
    Q_=np.radians(np.linspace(0,360,24,endpoint=False)); e=np.array([(S(t),-Co(t),0) for t in Q_])
    for dz,lg,cl,of in((.010,.056,'branco',.034),(.040,.016,'metal',.038),(-.018,.018,'metal',.040)): oo=np.array([A(0,.008,zc+.012+dz-.050*max(0,Co(t))**4) for t in Q_]); P=g.c.raio(oo,e,of); V,F=fita(P,e,[(0,0,1)]*24,lg,.012,1); g.poe(V,F,cl)
    calca(g,zb,'azul2',.008,.006)
    for l in 'lr':
        s=1 if l=='l' else -1; W={'clavicle_'+l:.62,'upperarm_'+l:.38}; ombreira(g,l,2,(.146,.136,.110),'branco','metal',desce=.056,lb=.024,inc=18,off=(.004,0,.008)); asa_omb(g,l,['metal','ouro'],6,.30,.12,(-96,70),.128,.036,2,.0,2,.72)
        cano(g,l,'braco',.52,.90,.014,'branco','metal',.018,abre=.004,m=2); a,b=J['lowerarm_'+l],J['hand_'+l]; cano(g,l,'ante',.14,.98,.016,'branco','metal',.024,abre=.022,m=3); WA={'lowerarm_'+l:1.}
        for d in((0,-1,.25),(0,0,1)): p=g.c.raio(a+(b-a)*.28,d,.030,mx=.2)[0]; gema_corpo(g,0,0,.026,.015,'gema',W=WA,o=p,d=d); ts=(.42,.58,.74,.88); P=[g.c.raio(a+(b-a)*t,A(*d)+A(0,.5*S(t*9),-.5*S(t*9)*0),.022,mx=.2)[0] for t in ts]; V,F=fita(P,[p_-(a+(b-a)*t) for p_,t in zip(P,ts)],[np.cross(b-a,p_-(a+(b-a)*t)) for p_,t in zip(P,ts)],.013,.007); g.poe(V,F,'metal',WA)
        a,b=J['thigh_'+l],J['calf_'+l]; D_=[(x,-1,0) for x in(-2.4,-1.,0,1.,2.4)]; P=[g.c.raio(a+(b-a)*.62+A(0,0,s*x*.022),e_,.014,mx=.2)[0] for x,e_ in zip((-2.4,-1.,0,1.,2.4),D_)]; V,F=fita(P,D_,[(0,0,1)]*5,.020,.010); g.poe(V,F,'metal',{'thigh_'+l:1.})
        greva(g,l,'branco','metal',.04,.92,.020,.020,.022,'metal',((.24,.060,.020),)); joelho(g,l,'branco','metal',None,.072,.110,off=.036); sapato_m(g,l,'branco',None,'metal',((.010,.030),(-.080,.022)))
    k=Arco(g); k.pega(.085,'couro','couro2'); H=[(.0,.095),(.012,.15),(.050,.22),(.080,.31),(.060,.40),(.0,.48),(-.070,.545),(-.115,.60),(-.118,.66),(-.088,.710),(-.044,.718),(-.026,.692)]; k.haste(H,[.028,.034,.040,.040,.036,.030,.026,.022,.019,.016,.014,.010],[.020,.022,.022,.022,.020,.018,.017,.016,.015,.014,.012,.010],['metal','branco','branco','branco','branco','metal','metal','metal','metal','metal','metal']); k.corda(-BR,.610)
    k.chapa([(.010,.160),(.048,.190),(.082,.270),(.078,.350),(.052,.300),(.040,.330),(.022,.240),(.005,.220)],'fogo',.022,.008); k.chapa([(.030,.200),(.060,.260),(.068,.310),(.044,.260)],'gema',.028,.008); k.haste([(-.020,.140),(-.024,.210),(.008,.290),(.022,.370)],[.008,.014,.010,.003],[.024,.026,.024,.008],'metal',5); asa_bow(k,H[2:8],['pluma','branco'],6,[.22,.28,.24,.17],.034,.36,.020,0,.72); asa_bow(k,H[3:7],['branco','pluma'],3,[.17,.18,.14],.026,.08,.034,0,.7)
    aljava(g,'branco','metal','pluma','ouro',dy=.032,enfeite='gema')
    return g,dict(BASE,**PELE,**OURO_,branco=(232,222,214),pluma=(250,246,240),azul=(38,76,140),azul2=(30,60,116),verm=(186,24,34),couro=(122,66,44),couro2=(88,46,34),gema=(255,146,30),fogo=(232,70,24),corda=(240,232,214),haste=(226,176,70),escuro=(40,30,40)),dict(MET,branco=.25),dict(gema=.55,fogo=.35)
def elah():
    """arco da fenix: escamas azuis, peitoral vermelho, asas de ouro no arco, manto de sol"""
    J,zc=medidas(); s3=J['spine_03'][2]; zb=.60; g=corpo_g([alt(zc),alt(s3+.095),alt(s3-.07),perna(zb)]+braco(.180),lambda x,y,z,p:'esc' if p in 'ABP' else ''); rosto_cab(g,'solto'); import dallarian as D
    torso(g,zc-.03,s3-.05,'esc',None,.006,x=.180); torso(g,s3-.07,s3+.095,'rubro','metal',.020,x=.172,lb=.020,bico=.055); torso(g,s3+.06,1.64,'esc',None,.016,x=.130); gola(g,'esc','metal',.090,24,.022); escamas(g,(0,.008,zc+.075),(0,.008,s3-.10),15,3,.060,.052,.008,('esc','esc2'),None,.008)
    R,W=capa_(g,'verm','metal','capa2',1.02,w1=.46,lb=.050,off=.064,prega=.022,y1=.10,bicos=lambda j:.10*(j/12)); M=na_grade(R,W)
    for u,v,k in((-.14,.66,.085),(.13,.70,.085),(.0,.36,.065)): relevo(g,[(u+x*k,v-y*k) for x,y in pontas(8,1.25,.30,alt=.72)],M,'metal',.006,n=(0,1,0)); estrela(g,(u,v),losango(k*.16,k*.26),M,'gema',.014,n=(0,1,0))
    for s in(-1,1): fio(g,[(s*.010,s3+.0),(s*.060,s3+.030),(s*.120,s3+.065)],.010,'verm2',.026)
    fio(g,[(0,s3+.01),(0,s3-.075)],.010,'verm2',.026); q=noC(g,(0,0,s3+.095),(0,-1,0),.032); M=no_corpo(g,q,(0,-1,.25)); estrela(g,(0,0),pontas(8,.064,.024,alt=.044),M,'metal',.014); estrela(g,(0,0),losango(.018,.034),lambda x,z,h:M(x,z,h+.008),'verde',.018)
    for sg in(-1,1):
        fralda(g,zc-.01,sg*134,44,.66,'verm','metal',.014,.065,7,7,.022,.08,.6,.3); fralda(g,zc-.01,sg*76,20,.34,'verm','metal',.022,.12,4,5,.020,.10,.6); 
        W={'pelvis':.75,('thigh_l' if sg>0 else 'thigh_r'):.25}
        for i,(an,l) in enumerate(((34,.13),(58,.17),(82,.18),(106,.16))): d=A(sg*S(rad(an)),-Co(rad(an)),0); q=g.c.raio(centro(g,zc-.018),d,.040)[0]; folha(g,q,A(sg*S(rad(an+30))*.5,-Co(rad(an+30))*.5,-.85),d,l,.044,'metal' if i%2 else 'ouro',W,.02)
    R,W=tabardo(g,zc-.01,.125,.135,.62,'verm','metal',.022,ponta=.13,off=.036); M=na_grade(R,W); relevo(g,[(x*.060,.52-y*.060) for x,y in pontas(8,1.9,.30,alt=.95)],M,'metal',.006,n=M.nn,zs=(.42,.47,.52,.57)); estrela(g,(0,.52),losango(.016,.028),lambda x,z,h:M(x,z,h+.006),'gema',.014,n=M.nn); relevo(g,[(-.016,.04),(.016,.04),(0,.30)],M,'verm2',.003,n=M.nn,zs=(.1,.2))
    cinto(g,zc+.006,.046,'verm2',.014,.024); cinto(g,zc+.040,.018,'metal',.014,.024); cinto(g,zc+.095,.018,'metal',.012,.012); cinto(g,zc-.022,.016,'metal',.014,.030); gema_corpo(g,0,zc+.006,.028,.044,'gema',off=.050); calca(g,zb,'esc',.004,.0)
    for l in 'lr':
        s=1 if l=='l' else -1; W={'clavicle_'+l:.62,'upperarm_'+l:.38}; a,b=J['upperarm_'+l],J['lowerarm_'+l]; ombreira(g,l,1,(.128,.120,.096),'verm','metal',lb=.018,inc=18,off=(.002,0,.004)); asa_omb(g,l,['metal','ouro'],7,.30,.065,(-115,115),.126,.038,3,-.055,-10,.74); q=J['upperarm_'+l]+A(-s*.050,-.116,.045); gema_corpo(g,0,0,.022,.024,'gema',W={'spine_03':.5,'clavicle_'+l:.5},o=q,d=(s*.2,-1,.25))
        volta(g,a+(b-a)*.56,b-a,.030,'metal',.012,.010,12,{'upperarm_'+l:1.}); escamas(g,a,b,9,2,.062,.050,.008,('esc','esc2'),'upperarm_'+l,.006,t0=.72,t1=.90); a,b=J['lowerarm_'+l],J['hand_'+l]; WA={'lowerarm_'+l:1.}; cano(g,l,'ante',.20,.92,.015,'verm','metal',.024,abre=.014,m=3)
        for d in((0,-1,.2),(0,0,1),(0,-.75,.75),(0,.6,.9),(0,-1,-.6)): p=g.c.raio(a+(b-a)*.62,d,.022,mx=.2)[0]; folha(g,p,A(-s*.95,0,0)+A(*d)*.16,d,.20 if d[1]!=.6 else .16,.030,'metal' if d[1]!=-.75 else 'ouro',WA,-.06); p=g.c.raio(a+(b-a)*.80,d,.024,mx=.2)[0]; folha(g,p,A(-s*.95,0,0)+A(*d)*.12,d,.12,.024,'ouro' if d[1]!=-.75 else 'metal',WA,-.02)
        for d in((0,-1,.2),(0,0,1)): p=g.c.raio(a+(b-a)*.58,d,.036,mx=.2)[0]; gema_corpo(g,0,0,.026,.018,'gema',W=WA,o=p,d=d)
        a,b=J['thigh_'+l],J['calf_'+l]; WT={'thigh_'+l:1.}; escamas(g,a,b,10,3,.082,.066,.008,('esc','esc2'),'thigh_'+l,.006,t0=.60,t1=.84)
        for t in(.44,.54): volta(g,a+(b-a)*t,(0,0,1),.028,'metal',.012,.012,14,WT)
        greva(g,l,'metal','ouro',.04,.92,.018,.014,.018,'ouro'); a,b=J['calf_'+l],J['foot_'+l]; WC={'calf_'+l:1.}
        for i,t in enumerate((.80,.60,.40)):
            for an,cc in((32,.150),(-32,.150),(74,.17),(-74,.17),(116,.15),(-116,.15)): d=A(S(rad(an)),-Co(rad(an)),0); p=g.c.raio(a+(b-a)*t,d,.020,mx=.2)[0]; folha(g,p,A(0,0,1)+d*(.10+.06*(abs(an)>60)),d,cc,.036,('metal','ouro')[(i+abs(an)//40)%2],WC,.0,1.1)
        joelho(g,l,'metal','ouro','gema',.062,.100,asas=4,clasa='metal'); sapato_m(g,l,'metal','ouro','couro2',((.012,.030),(-.060,.024)),'ouro',.045); p=g.c.raio(J['foot_'+l]+A(0,0,.045),(0,-1,0),.044,mx=.2)[0]; gema_corpo(g,0,0,.014,.024,'gema',W={'calf_'+l:.5,'foot_'+l:.5},o=p,d=(0,-1,.3))
    k=Arco(g); k.pega(.085,'verm2','couro2'); H=[(.0,.095),(-.002,.14),(.030,.20),(.090,.265),(.135,.35),(.125,.45),(.060,.55),(-.030,.64),(-.110,.715),(-.140,.775),(-.120,.825),(-.080,.832),(-.066,.808)]; k.haste(H,[.030,.034,.038,.040,.040,.038,.034,.030,.026,.022,.018,.015,.010],[.022,.022,.022,.022,.020,.020,.018,.016,.015,.014,.013,.012,.010],['metal','metal','ouro','verm','verm','metal','metal','ouro','metal','metal','metal','metal']); k.corda(-BR,.735,'cordao',.006)
    k.losa(.0,.118,.022,.032,'gema',y=.024); asa_bow(k,H[3:10],['metal','ouro'],7,[.24,.33,.32,.24,.17],.042,.40,.020,0,.80); asa_bow(k,H[3:9],['ouro','metal'],5,[.20,.24,.20,.15],.034,.16,.036,0,.78); asa_bow(k,H[3:8],['metal','ouro'],3,[.15,.16,.13],.026,-.06,.050,0,.7); k.losa(.120,.43,.020,.032,'gema',y=.064)
    aljava(g,'metal','ouro','pena','ouro','ouro',dy=.032,enfeite='gema')
    return g,dict(BASE,**PELE,**OURO_,esc=(50,54,96),esc2=(70,78,128),rubro=(190,30,40),verm=(166,20,32),verm2=(112,16,28),capa2=(96,14,26),couro2=(92,50,34),gema=(224,30,48),verde=(24,186,84),corda=(250,226,110),cordao=(255,232,110),haste=(240,190,70),pena=(246,196,74),escuro=(40,26,20)),dict(MET),dict(gema=.25,verde=.25,cordao=.8)
SKINS={k:globals()[k] for k in 'ela0 ela elac elae elaf elab elah'.split() if k in globals()}
