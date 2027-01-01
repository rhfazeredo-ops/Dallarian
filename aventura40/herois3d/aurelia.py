"""Aurelia, sacerdotisa humana do sol, cajado na direita, mao esquerda livre. python3 heroi.py aurelia [aur0 aur aus auc aui aub auk auh aum]
 Todo pano abaixo da cintura sai de vest(): o peso depende so do angulo e da altura (peso_pano), entao as camadas andam juntas e nao se furam;
 anim_aurelia.py abre a saia quadro a quadro para a perna nunca passar para fora."""
import lyandra_base as L
from lyandra_base import *
import dallarian as D
from dallarian import leao,manto
RACA=dict(MULHER,per=1.055,om=-.004,qd=.018,bus=.86,cab=1.15,mao=1.10,pe=1.0,bra=.97,cin=.86,pes=.78,m=.78)
CP=dict(pele=(252,202,160),pele2=(232,156,120),labio=(226,128,112),risco=(150,70,58),iris=(52,142,226),iris2=(22,70,140),brancoo=(252,250,246),cilio=(84,50,34),sobra=(184,128,50),bochecha=(252,186,152),cabelo=(246,194,70),cabc=(255,216,112),cabs=(226,164,56),metal=(232,176,58),ouro=(246,192,76),ouro2=(190,128,40),brilho=(255,244,190),couro=(126,76,46),couro2=(92,54,34),bota=(124,74,44),sola=(62,42,32),papel=(244,230,196),madeira=(140,86,48),pupila=(24,22,40))
MT=dict(metal=.85,ouro=.8,ouro2=.7,ferro=.6)
class GA(GL):
    """rosto, maos e cabelo nao levam a sombra pintada forte (mancha em cima de triangulo pequeno)"""
    def sombra(s,n=40,**k):
        super().sombra(n,**k); m=np.array([1 if c.startswith('cab') else 0 for c in s.C]); s.T=np.where(m==1,np.maximum(s.T,.62),s.T)
def cor(**k): return dict(BASE,**{**CP,**k})
AR={'arma':1.}; ZS=1.085; S3=juntas(RACA)['spine_03'][2]   # cintura e peito
def w4(W,n,ult=1):
    """pesos da ultima (ou primeira) volta de n pontos, para friso fechado"""
    return {k:np.repeat(np.r_[q,q[:1]],4) for k,v in W.items() for q in [np.asarray(v)[-n:] if ult else np.asarray(v)[:n]]}
TT=lambda i,j,a=1.05,b=.93:a if (i+j)%2 else b
# ================================================= rosto
def rosto(g,brinco=None):
    c=Cara(g,'humano',1,larg=1.0,queixo=1.06,nariz=.80,labio=1.0); k=c.k; c.pele(labio=None)
    olhos(c); c.orelhas(comp=.045); boca(c)
    if brinco:
        for s in(-1,1): q=c.m((.090*s,.004,.072)); estrela(g,(0,0),pontas(4,.022,.007),lambda x,z,h:(q+A(s*(h+.002),x,z-.012),CABE),brinco,.008,n=(s,0,0))
    return c
def olhos(c):
    """olho grande e calmo: cilio curvo em cima, iris azul em dois tons, brilho; sobrancelha arqueada e leve"""
    sup=lambda x,z,o:c.sup(x,z,o)
    def chapa(P,cl,o,tom=1.):
        P=np.array(P); V,F,_=plano_poli(P,(-.045,-.032,-.020,.020,.032,.045)); Q=np.array([sup(x,z,o) for x,z in V]); F=[f if np.cross(Q[f[1]]-Q[f[0]],Q[f[2]]-Q[f[0]])[1]<0 else f[::-1] for f in F]; c.poe(Q,F,cl,tom)
    el=lambda x,z,a,b,n=8:[(x+a*Co(TAU*i/n),z+b*S(TAU*i/n)) for i in range(n)]
    for s in(-1,1):
        m=lambda *L_:[(s*a,b) for a,b in L_]
        ol=m((.0135,.0990),(.0190,.1085),(.0300,.1135),(.0410,.1115),(.0495,.1045),(.0440,.0965),(.0325,.0935),(.0210,.0950)); chapa(ol,'brancoo',.0008)
        chapa(L._clip(el(s*.0310,.1040,.0100,.0112),ol),'iris2',.0014); chapa(L._clip(el(s*.0310,.1022,.0080,.0086),ol),'iris',.0019); chapa(L._clip(el(s*.0310,.1046,.0036,.0054,6),ol),'pupila',.0024); chapa(el(s*.0310-.0030,.1082,.0024,.0024,6),'brancoo',.0029)
        chapa(m((.0115,.0975),(.0180,.1085),(.0300,.1138),(.0415,.1118),(.0505,.1045),(.0580,.1075),(.0500,.1130),(.0420,.1172),(.0300,.1190),(.0175,.1135)),'cilio',.0032)
        chapa(m((.0105,.1250),(.0120,.1305),(.0280,.1385),(.0450,.1380),(.0590,.1275),(.0440,.1325),(.0280,.1325)),'sobra',.0030)
        chapa(m((.0400,.0790),(.0500,.0850),(.0600,.0800),(.0520,.0700)),'bochecha',.0012)
def boca(c):
    f=lambda x,z,o:c.sup(x,z,o)
    U=[(-.0215,.0508),(-.0065,.0530),(0,.0512),(.0065,.0530),(.0215,.0508)]; M=[(-.0230,.0502),(-.009,.0448),(0,.0438),(.009,.0448),(.0230,.0502)]; B=[(-.0195,.0474),(-.0090,.0355),(0,.0338),(.0090,.0355),(.0190,.0462)]
    for a,b,t,oa,ob in((U,M,.86,.0022,.0050),(M,B,1.10,.0052,.0018)): V,F=grade([[f(*p,oa) for p in a],[f(*p,ob) for p in b]]); c.poe(V,F,'labio',t)
    V,F=grade([[f(x*1.06,z+.0009,.0060) for x,z in M],[f(x*1.06,z-.0009,.0060) for x,z in M]]); c.poe(V,F,'risco')
# ================================================= cabelo (blocos largos)
PF=(.50,1.,1.10,1.,1.08,.92,.22); R0=.010
def _w(z0,z1,z2,o1='cab2',o2='cab3'):
    """peso pela altura local: acima de z0 cabeca, entre z1 e z2 passa para o segundo osso"""
    def f(P):
        z=P[:,2]; a=sm((z0-z)/(z0-z1)); b=sm((z1-z)/(z1-z2)); return {'head':1-a,o1:a*(1-b),o2:a*b}
    return f
def fio(c,P,w,e,cl='cabelo',W=None,n=None,**k):
    if W is not None:
        Q,_=curva(np.asarray(P,float),8); T=np.linspace(0,1,len(Q)); f=W; W=lambda u:f(np.array([[np.interp(t,T,Q[:,i]) for i in range(3)] for t in np.atleast_1d(u)]))
    c.fio(P,w,e,cl,W=W,n=n or max(6,len(P)*2-1),perfil=k.pop('perfil',PF),**k)
def couro_cab(c,tras=1): c.calota('cabs',lambda C:(tras|(C[:,1]<.0))&((C[:,2]>.166+.25*np.maximum(0,-C[:,1]-.04))&(C[:,1]<.02)|((C[:,1]>.015)&(C[:,2]>.040))),.009,.98)
def franja(c,ate=.02,cheio=1,curto=0):
    """moldura do rosto igual em todas as roupas: risca quase no meio, duas ondas de cada lado"""
    for s in(-1,1):
        P=[(R0,-.060,.222),(R0+s*.026,-.106,.226),(s*.070,-.102,.192),(s*.092,-.074,.142),(s*.093,-.062,.090),(s*.107,-.060,.046),(s*.094,-.072,.000)]
        Q=[(R0,-.028,.238),(R0+s*.036,-.072,.256),(s*.090,-.060,.214),(s*.108,-.028,.140),(s*.105,-.018,.070),(s*.118,-.022,.018),(s*.106,-.040,-.036)]
        if curto: P=P[:5]+[(s*.088,-.055,.058)]; Q=Q[:5]
        else: P[-1]=(P[-1][0],P[-1][1],ate)
        fio(c,P,.024,.018,'cabc',tom=1.02); cheio and fio(c,Q,.032,.022,'cabelo',tom=.97)
    fio(c,[(R0-.002,-.064,.226),(R0-.026,-.118,.240),(-.050,-.118,.204),(-.066,-.104,.176)],.013,.011,'cabc',n=6,perfil=(.5,1.,1.,.8,.3))
def topo(c,fim,n=5,wd=.040,cls=('cabelo','cabc','cabelo','cabs')):
    """faixas que vao da risca por cima da cabeca ate fim(a)->[pontos locais] """
    for i in range(n):
        a=-1+2*i/(n-1); x=a*.078; fio(c,[(R0+(x-R0)*.30,-.010-.02*abs(a),.244),(R0+(x-R0)*.62,.040,.250-.012*abs(a)),(x*.98,.096-.030*abs(a),.206-.01*abs(a))]+fim(a,i),wd,.020,cls[i%4],tom=(1.,.95)[i%2],W=_w(.06,-.06,-.22))
def solto(c,comp=.16,vol=1.,frente_=0):
    """ondas ate os ombros ou compridas (comp = quanto passa da nuca)"""
    def f(a,i): b=(-1)**i*.012; return [(x_*vol,y_,z_) for x_,y_,z_ in((a*.104,.128-.040*abs(a),.110),(a*.100+b,.116-.030*abs(a),.020),(a*.122-b,.140-.034*abs(a),.02-comp*.45),(a*.112+b,.124-.030*abs(a),.02-comp*.75),(a*.136,.150-.034*abs(a),.02-comp))]
    topo(c,f,5,.046); topo(c,lambda a,i:[(q[0]*1.10+(.016 if i%2 else -.016),q[1]-.016,q[2]-.045) for q in f(a,i+1)],4,.044,('cabs','cabelo','cabs','cabelo'))
    for s in(-1,1):   # lados, por cima da orelha
        P=[(R0,.0,.244),(s*.050,-.020,.258),(s*.102,.008,.212),(s*.118,.036,.130),(s*.112,.050,.060),(s*.134,.050,.000),(s*.120*vol,.040,-comp*.45),(s*.146*vol,.046,-comp*.9)]; fio(c,P,.038,.024,'cabelo',W=_w(.04,-.08,-.24))
def nuca(c,alvo,n=7,wd=.030):
    """cabelo puxado para alvo (no do penteado)"""
    for i in range(n): a=-1+2*i/(n-1); x=S(a*1.45)*.086; y=.060+.055*Co(a*1.45); fio(c,[(x,y-.012,.048+.02*abs(a)),(x*1.08,y+.008,.110),(x*.62+alvo[0]*.38,(y+alvo[1])/2+.006,(.175+alvo[2])/2),alvo],wd,.014,('cabelo','cabs')[i%2],perfil=(.7,1.,1.,.9,.6))
def tranca_(c,P,r,n,cl='cabelo',amarra='couro',W=None,g=None,ponta=1,claro='cabc'):
    """tranca em espiga: a cada passo um gomo de cada lado, entrando no meio; amarra e ponta solta"""
    g=c.g; Q,_=curva(np.asarray(P,float),8); s=np.r_[0,np.cumsum(np.linalg.norm(np.diff(Q,axis=0),axis=1))]; at=lambda t:np.array([np.interp(t*s[-1],s,Q[:,k]) for k in range(3)]); W=W or CABE; ps=s[-1]/n
    for i in range(2*n):
        t=(i+.1)/(2*n); k=(-1)**i; e=r*(1-.28*t); p=at(t); d=un(at(min(1,t+.05))-at(max(0,t-.05))); x=un(np.cross(d,(0,1,0))); u=un(np.cross(x,d)); u=u if u[1]<0 else -u; w=W(t) if callable(W) else W; h=ps*1.05
        L_=[p-d*h*.55+x*k*e*.62,p-d*h*.05+x*k*e*.66+u*e*.10,p+d*h*.55+x*k*e*.20+u*e*.16,p+d*h*.85-x*k*e*.10]; R=[]
        for q,a,b in zip(L_,(.30,.58,.52,.16),(.45,.95,.90,.3)): R.append([c.m(q+x*a*e*Co(v)+u*b*e*S(v)) for v in(TAU*(m+.5)/6 for m in range(6))])
        V,F=grade(R,1); F=F+[tuple(range(6))[::-1],tuple(18+m for m in range(6))]; V,F=V,vira_(V,F); N=[np.cross(V[f[1]]-V[f[0]],V[f[2]]-V[f[0]]) for f in F]; g.poe(V,F,(claro,cl)[i%2],w,[1.10 if nn@un(A(-k*.3*0+x[0]*k,0,0)+u+A(0,0,.7))>0 else .84 for nn in N])
    if not ponta: return
    a=at(.99); d=un(at(1.)-at(.95)); w=W(1.) if callable(W) else W
    V,F=tubo([c.m(a-d*.004),c.m(a+d*.022)],r*.80*c.k,7); g.poe(V,vira_(V,F),amarra,w); V,F=tubo([c.m(a+d*t) for t in(.020,.045,.070,.105)],np.array([.55,1.0,.80,.08])*r*c.k,6); g.poe(V,vira_(V,F),cl,w,[1.08 if j%2 else .88 for j in range(len(F))])
def trancas_frente(c,amarra='couro',comp=.30,gema=None):
    for s in(-1,1):
        P=[(s*.092,-.050,.075),(s*.108,-.072,.010),(s*.100,-.105,-.060),(s*.086,-.140,-.140),(s*.080,-.150,.07-comp)]; l='tra_l' if s>0 else 'tra_r'
        tranca_(c,P,.031,7,amarra=amarra,W=lambda t,l=l:(lambda k:{'head':1-k,l:.45*k,'spine_03':.55*k})(float(sm((t-.05)/.5))))
        if gema: q=c.m(P[-1]); joia(c.g,q+A(0,-.032,.005),(0,-1,0),.013,{l:.45,'spine_03':.55},1.3,gema,'metal')
# ================================================= capuz
def capuz(g,c,cl,barra,forro,sol_=None,fundo=.20):
    """capuz macio com bico atras; a boca deixa rosto e franja livres"""
    SE=[(-.098,.120,.276,.0),(-.060,.138,.294,0),(.005,.144,.294,0),(.070,.140,.282,0),(.125,.116,.250,0),(.168,.076,.196,.3),(.196,.028,.136,.6)]; zs=[-.140,-.085,-.025,.045,.120]; R=[]
    for i,(y,w,h,q) in enumerate(SE):
        X=[]
        for z in zs: e=max(0,-.02-z)/.12; X.append((w*(1+.26*e*(1-i/8)),y+.050*e*(1-i/5)*(i<5)-.018*e*(i<2),z))
        for a in(28,58): X.append((w*Co(rad(a))**.85,y-.004*(i==0),.120+(h-.120)*S(rad(a))))
        X+=[(0,y-.016*(i==0),h+.010)]; R.append(X+[(-x,a,z) for x,a,z in X[-2::-1]])
    R=np.array(R); nl,nc=R.shape[:2]; P=c.m(R.reshape(-1,3)).reshape(R.shape); z=R.reshape(-1,3)[:,2]; a=sm((z+.11)/.13); W={'head':a,'spine_03':1-a}; V,F=grade(P); t=[TT(i,j) for i in range(nl-1) for j in range(nc-1)]; g.poe(V,F,cl,W,t)
    V2=c.m((R.reshape(-1,3)-A(0,.02,.10))*A(.92,.93,.94)+A(0,.02,.10)); g.poe(V2,F,forro,W,[q*.82 for q in t]); b=[(nl-1)*nc+j for j in range(nc)]; g.poe(V[b],[tuple(range(nc))],cl,{k:v[b] for k,v in W.items()},.85)
    wk={k:np.repeat(v[:nc],4) for k,v in W.items()}; I=V2[:nc]; V3,F3=grade([P[0]+A(0,-.002,0),I+A(0,-.002,0)]); g.poe(V3,F3,barra,{k:np.r_[v[:nc],v[:nc]] for k,v in W.items()},.9); friso(g,P[0],c.m((0,.06,.08)),barra,.026,wk,h=.009)
    if sol_:
        for s in(-1,1): o=c.m((s*.136,.045,.205)); M=no_corpo(g,o,(s*.88,-.15,.45),(0,.1,1),W=CABE); sol(g,M,(0,0),.052,sol_,sol_)
# ================================================= emblemas
CIR=lambda r,n=8:[(r*Co(TAU*i/n),r*S(TAU*i/n)) for i in range(n)]
def sol(g,M,o,r,cl='ouro',cl2='ouro',n=8,h=.008,alt=.74,ri=.44,a0=90):
    """sol do templo: 8 raios facetados e disco"""
    nn=M(o[0],o[1],.05)[0]-M(o[0],o[1],0)[0]; estrela(g,o,pontas(n,r,r*ri,a0,r*alt),M,cl,h,n=nn); M2=lambda x,z,q:M(x,z,q+h*.55); estrela(g,o,CIR(r*.44),M2,'ouro2',h*.7,n=nn,claro=1.,escuro=.9); M3=lambda x,z,q:M(x,z,q+h*.9); estrela(g,o,CIR(r*.33),M3,cl2,h*.9,n=nn,claro=1.08,escuro=.94)
def no_torso(g,z,x=0.,off=.026,tras=0):
    s=1 if tras else -1; p=g.c.raio(A(x,centro(g,z)[1],z),(x*2,s,0),off)[0]; return no_corpo(g,p,(x*2.4,s,0))
# ================================================= pano abaixo da cintura
def peso_pano(V):
    """so depende do angulo em volta do quadril e da altura: serve para saia, avental, sobretudo, fita"""
    V=np.asarray(V,float); z=V[:,2]; a=np.arctan2(V[:,0],-(V[:,1]-.010)); s,c=np.sin(a),np.cos(a); e=sm((1.03-z)/.27); le=sm(.5+s*1.05); cx=.52*e; k=.74*sm((.64-z)/.30); W={'pelvis':1-e}
    for l,q in(('l',le),('r',1-le)): W['thigh_'+l]=cx*q*(1-k); W['calf_'+l]=cx*q*k
    m=e-cx
    for b,q in(('saiaF',np.clip(c,0,1)**2),('saiaT',np.clip(-c,0,1)**2),('saiaE',np.clip(s,0,1)**2),('saiaD',np.clip(-s,0,1)**2)): W[b]=m*q
    return W
def raio_saia(z,abre,pot=1.,z0=ZS,zb=.13): return abre*np.clip((z0-z)/(z0-zb),0,1.1)**pot
def vest(g,zf,cl,abre=.19,ang=(0,360),n=32,m=8,off=.016,prega=.012,barra=(),z0=ZS,tom=1.,alterna=1,oval=.94):
    """pano em aneis. zf = altura da barra (numero ou funcao do angulo, 0 = frente, + = esquerda dela). barra = ((classe,largura),...) de baixo para cima; cl = classe ou funcao(ang,u,j). Devolve R (linhas x colunas), W"""
    fe=ang[1]-ang[0]>=359.9; T=np.linspace(ang[0],ang[1],n+1); T=T[:-1] if fe else T; Dd=np.array([(S(rad(a)),-Co(rad(a))*oval,0) for a in T]); cz=centro(g,z0); zq=g.J['pelvis'][2]-.055; r0=np.linalg.norm(g.c.raio(cz,Dd,off)-cz,axis=1); r1=np.maximum(np.linalg.norm(g.c.raio(centro(g,zq),Dd,off+.012)-centro(g,zq),axis=1),r0); zf=zf if callable(zf) else (lambda a,v=zf:v); H=np.array([zf(a) for a in T]); lb=sum(b for _,b in barra); R=[]
    def linha(Z,u):
        b=np.clip((z0-Z)/(z0-zq),0,1); f=raio_saia(Z,abre)+(.006 if z0<ZS-.02 else 0); r=r0+(r1-r0)*sm(b)+f+prega*np.where(np.arange(len(T))%2,1.,-1.)*min(1,u*1.8)
        return np.array([(cz[0]+d[0]*q,cz[1]+d[1]*q,z) for d,q,z in zip(Dd,r,Z)])
    for i in range(m+1): u=i/m; R.append(linha(z0+(H+lb-z0)*u,u))
    acc=lb
    for b,w in barra[::-1]: acc-=w; R.append(linha(H+acc,1.))
    R=np.array(R); nl,nc=R.shape[:2]; V,F=grade(R,fe); nq=nc if fe else nc-1; f=F[0]; F=F if np.cross(V[f[1]]-V[f[0]],V[f[2]]-V[f[0]])@Dd[0]>0 else [x[::-1] for x in F]; cs=[]; to=[]
    for i in range(nl-1):
        for j in range(nq): cs.append(barra[::-1][i-m][0] if i>=m else cl(T[j]+(T[1]-T[0])/2,(i+.5)/m,j) if callable(cl) else cl); to.append(tom*((1.06 if j%2 else .92) if alterna else TT(i,j,1.03,.96))*(1.03-.07*min(1,i/m)))
    W=peso_pano(V); g.poe(V,F,cs,W,to); return R,W
def M_pano(R,W,j0=None):
    """M(x,z,h) em cima de um pano de vest: x em metros a partir da coluna j0, z = altura"""
    R=np.array(R); nl,nc=R.shape[:2]; W={k:np.asarray(v).reshape(nl,nc) for k,v in W.items()}; j0=nc//2 if j0 is None else j0; Z=R[:,j0,2]
    def M(x,z,h):
        i=int(np.clip(np.searchsorted(-Z,-z)-1,0,nl-2)); t=float(np.clip((Z[i]-z)/(Z[i]-Z[i+1]+1e-9),0,1.15)); C=R[i]*(1-t)+R[i+1]*t; C=C.copy(); d=np.linalg.norm(np.diff(C,axis=0),axis=1); s=np.r_[0,np.cumsum(d)]; s-=s[j0]; j=int(np.clip(np.searchsorted(s,x)-1,0,nc-2)); q=float(np.clip((x-s[j])/(s[j+1]-s[j]),0,1)); p=C[j]*(1-q)+C[j+1]*q; nn=un(A(p[0],p[1]-.008,0)); return p+nn*(h+.004),{k:float((v[i,j]*(1-q)+v[i,j+1]*q)*(1-t)+(v[i+1,j]*(1-q)+v[i+1,j+1]*q)*t) for k,v in W.items()}
    return M
def avental(g,la,zf,cl,barra='ouro',abre=.19,off=.034,lb=.020,ponta=0.,an=0.,n=4,m=7,quais='bed',z0=1.050,prega=0.):
    """tira que pende do cinto por cima da saia; la = meia largura em graus embaixo; ponta = bico"""
    R,W=vest(g,lambda a:zf-ponta*(1-abs(a-an)/la),cl,abre,(an-la,an+la),n,m,off,prega,z0=z0,alterna=0)
    # mais estreita em cima: a borda vem do angulo, entao so a beira
    barra and beira(g,R,W,barra,lb,.006,quais); return R,W
# ================================================= tronco, mangas, cinto
def corpo(cortes,classe,cache='aur'):
    J=juntas(RACA); g=GA(RACA,cache=cache,cortes=cortes); g.nu(lambda C:[classe(x,y,z,p) for (x,y,z),p in zip(C,membros_(C,J))]); return g
def membros_(C,J): return ['A' if abs(x)>J['lowerarm_l'][0] and z>1.25 else 'B' if abs(x)>J['upperarm_l'][0]-.02 and z>1.32 else 'T' if z>J['pelvis'][2]-.02 else 'P' for x,y,z in C]
def blusa(g,cl,off=.017,zg=1.545,x=.172,classe=None,z0=ZS-.03): return g.casca(lambda C:(np.abs(C[:,0])<x)&(C[:,2]>z0)&((C[:,2]<zg)|(np.abs(C[:,0])>.085)),lambda V:off-.014*sm((np.abs(V[:,0])-.13)/.04)-.008*sm((V[:,2]-1.50)/.04)*(np.abs(V[:,0])<.09),classe or cl)
def manga(g,l,E,cl,barra=None,lb=.018,n=12,esp=1,tom=1.,forro=None):
    """manga em aneis: E = [(x a partir do ombro em fracao do braco 0..2 (1 = cotovelo, 2 = pulso), raio, quanto pende para tras)]"""
    J=g.J; s=1 if l=='l' else -1; a,b,h=J['upperarm_'+l],J['lowerarm_'+l],J['hand_'+l]; R=[]; pos=lambda t:a+(b-a)*t if t<=1 else b+(h-b)*(t-1)
    for i,(t,r,pe) in enumerate(E):
        c=pos(t); q=[]
        for k in range(n): w=TAU*k/n; y,z=S(w),Co(w); q.append(c+A(s*pe*.18*max(0,y)**1.5,r*y+pe*max(0,y)**1.7,r*z*(1-.25*min(1,pe*6)*max(0,y)) )+A(0,0,.004*(-1)**k*(i>1)))
        R.append(q)
    R=np.array(R); V,F=grade(R,1); F2=vira_(V,F+[tuple(range(n))[::-1],tuple((len(E)-1)*n+k for k in range(n))]); F=F2[:len(F)]; x=np.repeat([e[0] for e in E],n); k=sm((x-.86)/.28); c0=sm((.22-x)/.3)*.6; W={'clavicle_'+l:c0*(1-k),'upperarm_'+l:(1-c0)*(1-k),'lowerarm_'+l:k}; g.poe(V,F,cl,W,[tom*(1.05 if (i//n+i)%2 else .94) for i in range(len(F))])
    if forro: I=pos(E[-1][0])*0+R[-1].mean(0)+(R[-1]-R[-1].mean(0))*.90; d=R[-3].mean(0) if len(E)>2 else a; Q=np.array([I,R[-2].mean(0)+(R[-2]-R[-2].mean(0))*.8]); V,F=grade(Q,1); w={k_:np.r_[v[-n:],v[-n:]] for k_,v in W.items()}; f=F[0]; g.poe(V,F,forro,w,.8)
    if barra: friso(g,R[-1],R[-1].mean(0),barra,lb,w4(W,n),1,h=.007)
    return R,W
SINO=lambda f=1.98,pe=.16,r=.075:[(.10,.072,0),(.45,.060,0),(.85,.058,.006),(1.15,.062,.030*pe/.16),(1.55,.068,.090*pe/.16),(f,r,pe)]
def faixas(g,l,t0,t1,n,cl='couro',cl2='couro2',off=.008): a,b=g.J['lowerarm_'+l],g.J['hand_'+l]; [volta(g,a+(b-a)*(t0+(t1-t0)*(i+.5)/n),b-a,abs(b[0]-a[0])*(t1-t0)/n*1.12,cl if i%2 else cl2,.011,off,10,{'lowerarm_'+l:1.},inc=.006*(-1)**i) for i in range(n)]
def bracel(g,l,cl,barra,t0=.45,t1=.95,off=.014,abre=.010): cano(g,l,'ante',t0,t1,off,cl,barra,.020,abre=abre,m=2,n=10)
def gola_alta(g,cl,barra=None,alt_=.060):
    """gola de pe, aberta para cima, um pouco mais baixa na frente"""
    R=np.array([[(a*S(t),.012-b*Co(t),z-i*Co(t)) for t in(TAU*k/16 for k in range(16))] for z,a,b,i in((1.512,.092,.088,.016),(1.540,.070,.070,.012),(1.528+alt_,.074,.078,.012))]); V,F=grade(R,1); F=vira_(V,F+[tuple(range(16))[::-1],tuple(32+k for k in range(16))])[:32]; W={'spine_03':[.8]*16+[.5]*16+[.35]*16,'neck_01':[.2]*16+[.5]*16+[.65]*16}; g.poe(V,F,cl,W,[TT(k//16,k) for k in range(32)]); c=A(0,.012,1.5)
    if barra: friso(g,R[2],c,barra,.015,{'spine_03':.35,'neck_01':.65},1)
def livro2(g,ang,z,capa_,met='metal',w=.072,h=.092,e=.030,off=.040,emb='sol',gema=None,z_r=None):
    """livro fechado pendurado no cinto: capas grossas, paginas, cantoneiras e emblema"""
    d=A(S(rad(ang)),-Co(rad(ang)),0); q=g.c.raio(centro(g,z),d,off+e)[0]; W={'pelvis':.72,('thigh_l' if d[0]>0 else 'thigh_r'):.28}; u=un(A(0,0,1)+d*-.16); d=un(d-u*(d@u)); x=un(np.cross(u,d))
    for k,cl_,a in((1,capa_,1.),(-1,capa_,1.)): g.poe(*caixa6(q+d*e*k,x*w,u*h,d*.006),cl_,W,1. if k>0 else .8)
    g.poe(*caixa6(q-x*.004,x*w*.94,u*h*.93,d*(e-.004)),'papel',W,[.95,1.,.9,.96,1.,.9]); g.poe(*caixa6(q-x*w,x*.008,u*h,d*e),capa_,W,.85)
    for a in(-1,1):
        for b in(-1,1): g.poe(*caixa6(q+d*(e+.005)+x*w*.84*a+u*h*.86*b,x*.014,u*.014,d*.004),met,W)
    M=no_corpo(g,q+d*(e+.006),d,u,W)
    if emb=='sol': sol(g,M,(0,0),w*.62,met,met,h=.006)
    elif emb: estrela(g,(0,0),losango(w*.3,h*.55),M,met,.008,n=d); estrela(g,(0,h*.18),losango(w*.5,h*.14),M,met,.010,n=d)
    V,F=caixa6(q+u*(h+.030)-d*.01,x*.016,u*.034,d*.006); g.poe(V,F,'couro2',W)
def borla(g,ang,z,comp,cl='ouro',off=.05,gema=None):
    d=A(S(rad(ang)),-Co(rad(ang)),0); q=g.c.raio(centro(g,z),d,off)[0]; W={'pelvis':.6,('thigh_l' if d[0]>0 else 'thigh_r'):.4}; V,F=tubo([q-A(0,0,comp*t) for t in(0,.28,.30,.42,.46,.60,.66,1.)],[.005,.005,.015,.017,.008,.011,.016,.030],6); g.poe(V,vira_(V,F),cl,W,[1.08 if i%2 else .9 for i in range(len(F))])
    if gema: joia(g,q-A(0,0,comp*.36)+d*.016,d,.012,W,1.2,gema,cl)
def murca(g,cl,barra=None,z0=1.580,comp=.20,rx=(.062,.298),ry=(.060,.20),n=24,bicos=.014,lb=.022,fr=.02,tom=1.,y=.016,m=6,corte=0,pot=1.9,off=.030,lado=.62):
    """murca: pano que cobre os ombros ate o comeco do braco (feita para o braco caido); corte = abertura em graus na frente; lado = quanto desce no lado"""
    R=[]; Tt=np.linspace(corte,360-corte,n+1); Tt=Tt if corte else Tt[:-1]; nc=len(Tt); ant=None
    for i in range(m+1):
        u=i/m; q=[]
        for j,a in enumerate(Tt):
            sa,ca=S(rad(a)),Co(rad(a)); z=z0-comp*u**(pot*(1+.75*sa**2))*(1-(1-lado)*sa**2)-fr*max(0,ca)*(.3+u)+bicos*(j%2)*u*u; x=(rx[0]+(rx[1]-rx[0])*u**.62)*sa; yy=(ry[0]+(ry[1]-ry[0])*u**.8)
            cy=centro(g,z)[1]; zz=min(z,1.50); pr=g.c.raio(A(np.clip(x,-.13,.13),cy,zz),(0,-1 if ca>0 else 1,0),off)[0][1] if abs(ca)>.12 else cy; yb=max(abs(pr-y),.05) if zz<1.505 else .05; q.append((x*(1+.02*(-1)**j*u),y-(1 if ca>0 else -1)*max(yy*abs(ca),yb*min(1,abs(ca)*1.9)*min(1,u*3))*(1+.03*(-1)**j*u),z))
        q=np.array(q)
        if ant is not None: f=np.where(q[:,1]<y,np.minimum(q[:,1],ant[:,1]),np.maximum(q[:,1],ant[:,1])); q[:,1]=f
        ant=q; R.append(q)
    R=np.array(R); V,F=grade(R,0 if corte else 1); q=nc-1 if corte else nc; x=np.abs(V[:,0]); k=sm((x-.12)/.13); e=V[:,0]>0; W={'spine_03':1-k*.72,'clavicle_l':k*.50*e,'clavicle_r':k*.50*~e,'upperarm_l':k*.22*e,'upperarm_r':k*.22*~e}; f=F[q*2]; F=F if np.cross(V[f[1]]-V[f[0]],V[f[2]]-V[f[0]])[2]>0 else [t[::-1] for t in F]; g.poe(V,F,cl,W,[tom*(1.05 if j%2 else .93) for i in range(m) for j in range(q)])
    if barra:
        if corte: beira(g,R,W,barra,lb,.007)
        else: friso(g,R[-1],(0,0,z0-.1),barra,lb,w4(W,nc),1)
    return R,W
def M_murca(R,W,i,ang):
    """M encostado na murca, na fileira i e no angulo ang (0 = frente)"""
    R=np.array(R); nl,nc=R.shape[:2]; j=int(round((ang%360)/360*nc))%nc; p=R[i,j]; a,b=R[min(i+1,nl-1),j]-R[max(i-1,0),j],R[i,(j+1)%nc]-R[i,j-1]; n=un(np.cross(a,b)); n=n if n@A(p[0],p[1],.25)>0 else -n; return no_corpo(g_(R),p,n,W={k:float(np.asarray(v).reshape(nl,nc)[i,j]) for k,v in W.items()})
g_=lambda R:None
def botas(g,cl='bota',zb=.46,barra=None,tiras=(),bico=None,cll='couro2',sola='sola'):
    for l in 'lr':
        s=1 if l=='l' else -1; g.casca(lambda C:(C[:,2]<zb)&(C[:,2]>.10)&(C[:,0]*s>0),.013,cl); sapato_(g,l,cl,bico,sola); a,b=g.J['calf_'+l],g.J['foot_'+l]; tz=lambda z:(a[2]-z)/(a[2]-b[2]); cano(g,l,'canela',tz(zb+.01),tz(zb-.045),.020,barra or cll,None,abre=.004,m=1)
        for z in tiras: volta(g,A(b[0],b[1]-.01*(z<.14),z),(0,.15,1),.022,cll,.009,.016,10,{'calf_'+l:.5,'foot_'+l:.5} if z<.2 else {'calf_'+l:1.})
def cinto2(g,z=ZS,larg=.052,cl='couro',barra=None,off=.022,fiv=None,fc='metal',gema=None,k=1.):
    volta(g,centro(g,z),(0,0,1),larg,cl,.013,off,22)
    if barra: [volta(g,centro(g,z+s*larg*.5),(0,0,1),.011,barra,.016,off,22) for s in(-1,1)]
    o=g.c.raio(centro(g,z),(0,-1,0),off+.016)[0]
    if fiv=='quadro': placa(g,o,(0,-1,0),(0,0,1),.036*k,.036*k,cl,fc,CHAPA,.012); g.poe(*caixa6(o+A(0,-.016,0),(.020*k,0,0),(0,.004,0),(0,0,.004)),fc,pesa(g,o))
    elif fiv=='losango': M=no_corpo(g,o,(0,-1,0)); estrela(g,(0,0),losango(.044*k,.050*k),M,fc,.016); estrela(g,(0,0),losango(.026*k,.030*k),lambda x,z_,h:M(x,z_,h+.010),gema or 'ouro',.014,claro=1.2,escuro=.84)
    elif fiv=='sol': M=no_corpo(g,o,(0,-1,0)); sol(g,M,(0,0),.075*k,fc,gema or 'ouro',h=.016)
    return o
# ================================================= cajado: pegada na origem, +z = cabeca; as faces do sol olham para +-x
ZP=-1.14
def haste(g,cl,z1=.52,r=.0165,aneis=(),an='metal',ponta=1,z0=ZP+.07,torcido=None):
    cabo(g,z0,z1,r,cl,n=7,m=7)
    for z,k,h in aneis: V,F=tubo([(0,0,z-h),(0,0,z-h*.6),(0,0,z+h*.6),(0,0,z+h)],[r*1.15,r*k,r*k,r*1.15],8); g.poe(V,vira_(V,F),an,AR,[1.08 if i%2 else .9 for i in range(len(F))])
    if ponta: V,F=tubo([(0,0,z0+q) for q in(-.085,-.045,-.020,-.005,.030,.045)],[.003,.030,.022,.030,.026,r*1.1],7); g.poe(V,vira_(V,F),an,AR,[1.1 if i%2 else .9 for i in range(len(F))])
    else: V,F=tubo([(0,0,z0-.025),(0,0,z0+.03)],r*1.25,7); g.poe(V,vira_(V,F),an,AR)
    if torcido:
        for f in(0,): P=[(Co(t)*r*1.25,S(t)*r*1.25,z0+.10+(z1-z0-.12)*t/(TAU*torcido[1])) for t in np.linspace(0,TAU*torcido[1],int(torcido[1]*7))]; P=[p for p in P if abs(p[2])>.06]; 
        for lado in(-1,1):
            Q=[p for p in P if p[2]*lado>0]; V,F=tubo(Q,r*.62,4); g.poe(V,vira_(V,F),torcido[0],AR)
def raios3(g,z,R_,ri,cl,n=8,e=.020,alt=.78,a0=90,W=AR,arco=None,tom=1.):
    """estrela grossa de duas faces no plano y-z"""
    P=pontas(n,R_,ri,a0,R_*alt); k=len(P); V=[(e,0,z),(-e,0,z)]+[(0,x,z+y) for x,y in P]; F=[(0,2+i,2+(i+1)%k) for i in range(k)]+[(1,2+(i+1)%k,2+i) for i in range(k)]; V=np.array(V); g.poe(V,vira_(V,F),cl,W,[tom*(1.14 if i%2 else .82) for i in range(k)]*2)
def disco3(g,z,r,cl,e=.026,n=10,W=AR,bojo=1.5,miolo=None):
    V=[]; L_=((-e*bojo,.35),(-e,.80),(-e*.5,1.),(e*.5,1.),(e,.80),(e*bojo,.35)); V,F=grade([[(x,Co(TAU*j/n)*r*q,z+S(TAU*j/n)*r*q) for j in range(n)] for x,q in L_],1); F+=[tuple(range(n)),tuple(5*n+j for j in range(n))]; cs=[miolo if miolo and i//n in(0,4) else cl for i in range(5*n)]+[miolo or cl]*2; g.poe(V,vira_(V,F),cs,W,[1.06 if i%2 else .94 for i in range(5*n)]+[1.1,1.1])
def aro3(g,z,R_,r,cl,a=(0,360),n=18,W=AR,e=None):
    f=a[1]-a[0]>=359; T=np.radians(np.linspace(a[0],a[1],n+(not f),endpoint=not f)); V,F=tubo([(0,Co(t)*R_,z+S(t)*R_) for t in T],r,6,1 if f else 0); g.poe(V,vira_(V,F),cl,W,[1.08 if i%2 else .88 for i in range(len(F))])
def pinos(g,z,R_,L_,cl,angs,r=.011,W=AR,base=None):
    for a in angs: d=A(0,Co(rad(a)),S(rad(a))); o=A(0,0,z)+d*R_; V,F=tubo([o-d*.006,o+d*L_*.35,o+d*L_],[r,r*1.15,.001],5); g.poe(V,vira_(V,F),cl,W,[1.1 if i%2 else .86 for i in range(len(F))])
def copa(g,z,cl='metal',k=1.,h=.10,ate=None):
    """pescoco da cabeca do cajado; ate = altura em que encosta na cabeca"""
    if ate: V,F=tubo([(0,0,z+h*.9),(0,0,(z+h+ate)/2),(0,0,ate)],[.020*k,.015*k,.022*k],8); g.poe(V,vira_(V,F),cl,AR,[1.08 if i%2 else .9 for i in range(len(F))])
    V,F=tubo([(0,0,z+h*q) for q in(0,.12,.30,.50,.72,1.)],np.array([.020,.030,.020,.034,.022,.026])*k,8); g.poe(V,vira_(V,F),cl,AR,[1.1 if i%2 else .9 for i in range(len(F))])
def cristal3(g,z0,z1,r,cl,W=AR,o=(0,0),n=6):
    h=z1-z0; V,F=tubo([(o[0],o[1],z0+h*q) for q in(0,.30,.62,1.)],[r*.2,r*.85,r,.002],n); g.poe(V,vira_(V,F),cl,W,[(1.15,.82,1.02,.9,1.1,.78)[i%6] for i in range(len(F))])
def pend3(g,y,z,comp,cl,gema,W=AR): V,F=tubo([(0,y,z),(0,y,z-comp*.45)],.0045,4); g.poe(V,vira_(V,F),cl,W); cristal3(g,z-comp,z-comp*.38,.014,gema,W,(0,y),5)
def livro_aberto(g,capa_='azul',met='metal',pag='papel',k=1.):
    """livro aberto apoiado na palma esquerda"""
    o=g.J['hand_l']+A(.080,.0,-.034); W={'hand_l':1.}; 
    for s in(-1,1):
        d=un(A(0,s,-.38)); nn=un(A(0,s*-.38,-1)); g.poe(*caixa6(o+d*.085*k,(.108*k,0,0),d*.085*k,nn*.0045),capa_,W)
        R=[[o+A(x*.100*k,0,0)+d*t*.160*k+nn*(.006+.030*k*S(math.pi*(t*.62+.12))) for x in(-1,1)] for t in(0,.18,.42,.70,1.)]; V,F=grade(R); F=F if np.cross(V[F[0][1]]-V[F[0][0]],V[F[0][2]]-V[F[0][0]])@nn>0 else [f[::-1] for f in F]; g.poe(V,F,pag,W,[.9,1.05,1.,.94])
        for x in(0,1): P=[r[x] for r in R]; Q=[o+A((x*2-1)*.100*k,0,0)+d*t*.160*k+nn*.004 for t in(0,.18,.42,.70,1.)]; V,F=grade([P,Q]); g.poe(V,F,pag,W,.82)
        P=[R[-1][0],R[-1][1]]; Q=[p-nn*.014 for p in P]; V,F=grade([P,Q]); g.poe(V,F,pag,W,.78)
        M=no_corpo(g,o+d*.085*k-nn*.006,-nn,(1,0,0),W); sol(g,M,(0,0),.045*k,met,met,h=.006)
        for a in(-1,1): g.poe(*caixa6(o+A(a*.096*k,0,0)+d*.158*k,(.015,0,0),d*.015,nn*.008),met,W)
    V,F=tubo([o+A(-.11*k,0,.003),o+A(.11*k,0,.003)],.012,6); g.poe(V,vira_(V,F),met,W)
# ================================================= roupas
def maos(g,cr='pele',cl='pele'): mao(g,'r','punho',cr); mao(g,'l','aberta',cl)
NUV=lambda x,y,z,p:'pele' if z>1.50 and abs(x)<.11 else 'pele' if p=='A' else '' if p in 'TB' else ('' if z>.50 else 'bota')
def aur0():
    """novica do templo: vestido creme, murca azul, capuz e duas trancas"""
    g=corpo([alt(ZS),perna(.46)]+braco(.60),NUV); c=rosto(g); couro_cab(c); franja(c,.03); trancas_frente(c); maos(g); blusa(g,'creme')
    capuz(g,c,'creme','ouro','cremee',sol_='ouro'); murca(g,'azul','azule',z0=1.580,comp=.24,fr=.03); M=no_corpo(g,(0,-.168,1.435),(0,-1,.35)); sol(g,M,(0,0),.040); [g.poe(*caixa6((s*.018,-.160,1.385),(.011,0,s*.002),(0,.004,0),(s*.006,-.004,.045)),'azul',{'spine_03':1.},1.1) for s in(-1,1)]
    for l in 'lr':
        manga(g,l,[(.10,.070,0),(.45,.064,0),(.85,.062,.008),(1.10,.072,.030),(1.36,.082,.060),(1.52,.060,.030),(1.56,.046,.004)],'creme','ouro',.014); faixas(g,l,.58,.96,5)
    vest(g,.17,'creme',.205,prega=.010,off=.030,barra=(('creme',.030),('ouro',.016)))
    R,W=avental(g,15,.24,'azul','ouro',.185,.040,.016); M=M_pano(R,W); sol(g,M,(0,.36),.062)
    cinto2(g,fiv='quadro',cl='couro'); livro2(g,-52,.96,'couro',emb=None); botas(g,cll='couro2')
    haste(g,'madeira',.56,.0175,ponta=0); copa(g,.50,h=.07); raios3(g,.70,.155,.078,'metal',alt=.82,e=.030); disco3(g,.70,.066,'ouro',.030)
    return g,cor(creme=(240,224,190),cremee=(206,178,132),azul=(56,62,116),azule=(44,48,94),metal=(226,164,50)),MT,{}

def xyz(g,ang,z,off): d=A(S(rad(ang)),-Co(rad(ang)),0); return g.c.raio(centro(g,z),d,off)[0],d
def no_ombro(g,l,x=.225,y=-.085,z=1.455,n=(.62,-.62,.48)):
    s=1 if l=='l' else -1; return no_corpo(g,(s*x,y,z),(s*n[0],n[1],n[2]),W={'spine_03':.28,'clavicle_'+l:.50,'upperarm_'+l:.22})
def em_ombreira(g,l,o,X,Z,r,f=52,t=-38,h=.012):
    """M em cima da ombreira: f graus do topo, t em volta (negativo = frente)"""
    k=RACA['m']**.6; r=A(*r)*k; d=X*Co(rad(t))*S(rad(f))*r[0]+A(0,1,0)*S(rad(t))*S(rad(f))*r[1]+Z*Co(rad(f))*r[2]; n=un(X*Co(rad(t))*S(rad(f))/r[0]+A(0,1,0)*S(rad(t))*S(rad(f))/r[1]+Z*Co(rad(f))/r[2]); return no_corpo(g,o+d+n*h,n,W={'clavicle_'+l:.62,'upperarm_'+l:.38}),o+d+n*h,n
def traco(g,M,P,cl,larg=.012,h=.006,fecha=0):
    """risco em relevo por pontos (x,z) em cima de M"""
    T=[M(x,z,.002) for x,z in P]; N=[un(M(x,z,.03)[0]-M(x,z,0)[0]) for x,z in P]; Q=np.array([t[0] for t in T]); n=len(Q); d=np.array([Q[(i+1)%n]-Q[i-1] if fecha else Q[min(i+1,n-1)]-Q[max(i-1,0)] for i in range(n)]); V,F=fita(Q,N,np.cross(N,d),larg,h,fecha); K={k for t in T for k in t[1]}; I=list(range(n))+([0] if fecha else []); g.poe(V,F,cl,{k:np.repeat([T[i][1].get(k,0.) for i in I],4)[:len(V)] for k in K})
def ramo(g,M,x,z,k,cl='ouro',h=.006,espelho=1):
    """arabesco: haste com folhas curvas"""
    for s in((-1,1) if espelho else (1,)):
        for P in([(.05,-.06),(.20,.02),(.42,.02),(.58,.20),(.60,.40),(.40,.26),(.16,.20)],[(.04,.28),(.16,.34),(.32,.52),(.34,.76),(.14,.60)],[(.05,-.44),(.22,-.48),(.46,-.38),(.52,-.16),(.26,-.22)]): relevo(g,[(x+s*a*k,z+b*k) for a,b in P],M,cl,h)
    relevo(g,[(x,z+1.05*k),(x+.10*k,z+.62*k),(x+.045*k,z+.1*k),(x+.07*k,z-.62*k),(x-.07*k,z-.62*k),(x-.045*k,z+.1*k),(x-.10*k,z+.62*k)],M,cl,h*1.1)
def lanterna(g,ang,z,comp=.16,off=.06):
    q,d=xyz(g,ang,z,off); W={'pelvis':.6,('thigh_l' if d[0]>0 else 'thigh_r'):.4}
    for L_,R_,cl in(((0,.34),(.004,.004),'metal'),((.32,.40,.44),(.006,.026,.024),'metal'),((.44,.80),(.019,.021),'brilho'),((.80,.86,1.),(.026,.022,.003),'metal')): V,F=tubo([q-A(0,0,comp*t) for t in L_],R_,6); g.poe(V,vira_(V,F),cl,W)
    for i in range(3): a=TAU*i/3; V,F=tubo([q+A(Co(a)*.022,S(a)*.022,-comp*t) for t in(.42,.82)],.004,4); g.poe(V,vira_(V,F),'metal',W)
def lisos(g,l,t0=.10,t1=1.97,r0=.066,r1=.040,cl='preto'): manga(g,l,[(t0,r0,0),(.45,r0*.92,0),(.85,r0*.84,.002),(1.15,r0*.86,.004),(1.55,(r0+r1)*.48,0),(t1,r1,0)],cl,n=10)
def mecha_peito(c,comp=.34,w=.032,x=.100,cl='cabelo',dx=0,n=12,y=0):
    """mecha comprida que desce na frente do ombro ate o peito"""
    for s in(-1,1):
        P=[(s*.096,-.030,.120),(s*(.112+dx),-.046,.040),(s*(x+.016+dx),-.088+y,-.045),(s*(x-.022+dx),-.130+y,-.115),(s*(x+.022+dx),-.142+y,-.175),(s*(x-.016+dx),-.142+y,-.235),(s*(x+.020+dx),-.136+y,-.03-comp)]; f=lambda q:(lambda k:{'head':1-k,'spine_03':k})(sm((.06-q[:,2])/.13)); fio(c,P,w,.022,cl,W=f,n=n)
def aur():
    """sacerdotisa do sol: azul e creme, capuz, sois nos ombros, livro grande"""
    g=corpo([alt(ZS),perna(.46)]+braco(.60),NUV); c=rosto(g,'ouro'); couro_cab(c); franja(c,-.03); maos(g); blusa(g,'azul')
    tranca_(c,[(-.100,-.010,.060),(-.120,-.030,-.030),(-.128,-.088,-.130),(-.112,-.130,-.240),(-.108,-.140,-.33)],.030,8,amarra='metal',W=lambda t:(lambda k:{'head':1-k,'tra_r':.45*k,'spine_03':.55*k})(float(sm((t-.05)/.5))))
    R=D.painel(g,(1.44,1.34,1.22,1.11),(.088,.100,.072,.046),'creme','metal',.026,.016); M=lambda x,z,h:(D.meio(R,z,.004+h,x),{'spine_03':.5,'spine_02':.5}); estrela(g,(0,1.315),[(0,.045),(.020,.010),(.034,.022),(.010,-.050),(0,-.07),(-.010,-.050),(-.034,.022),(-.020,.010)],M,'ouro',.010)
    capuz(g,c,'creme','metal','cremee',sol_='ouro'); Rm,Wm=murca(g,'azul','metal',z0=1.575,comp=.255,fr=.02,lb=.030); murca(g,'creme','metal',z0=1.592,comp=.150,rx=(.064,.225),ry=(.064,.215),fr=.055,lb=.020,off=.058,lado=.50); M=no_corpo(g,(0,-.226,1.425),(0,-1,.30)); sol(g,M,(0,0),.066,h=.014)
    for l in 'lr':
        manga(g,l,[(.10,.072,0),(.45,.072,0),(.85,.074,.010),(1.10,.084,.034),(1.32,.088,.052),(1.45,.066,.024),(1.50,.050,.004)],'creme','metal',.022); bracel(g,l,'marinho','metal',.54,.98,.016,.012); sol(g,M_murca(Rm,Wm,4,62 if l=='l' else -62),(0,0),.062,h=.012)
        s=1 if l=='l' else -1; a,b=g.J['lowerarm_'+l],g.J['hand_'+l]; p=g.c.raio(a+(b-a)*.76,(0,0,1),.022,mx=.2)[0]; estrela(g,(0,0),pontas(4,.034,.009),lambda x,z,h:(p+A(x*s,z,h),{'lowerarm_'+l:1.}),'ouro',.008,n=(0,0,1))
    vest(g,lambda a:.165+.025*(int(round(a/11.25))%4<2),lambda a,u,j:'azul' if (j//2)%2 else 'creme',.235,prega=.016,barra=(('metal',.042),))
    for s in(-1,1): R,W=vest(g,lambda a,s=s:.40+.24*(1-sm((s*a-26)/56)),'creme',.250,tuple(sorted((s*26,s*100))),6,6,.034,.010,(('metal',.030),)); beira(g,R,W,'metal',.020,.005,'ed')
    R,W=vest(g,lambda a:.36+.05*abs(a-180)/46,'creme',.250,(134,226),8,6,.034,.012,(('metal',.030),)); beira(g,R,W,'metal',.018,.005,'ed')
    R,W=avental(g,13.5,.42,'creme','metal',.250,.052,.024,.10); M=M_pano(R,W); sol(g,M,(0,.50),.078); estrela(g,(0,.62),[(0,.055),(.016,0),(0,-.06),(-.016,0)],M,'ouro',.010)
    cinto2(g,1.055,.040,'couro2',None,.040); cinto2(g,1.095,.048,'couro','metal',.026,'losango',k=1.05); livro2(g,-50,.93,'grafite',w=.092,h=.112,e=.034,off=.060); borla(g,-20,1.03,.26,off=.070); botas(g,cll='couro2',tiras=(.17,))
    haste(g,'madeira',.50,.0165,aneis=((.42,1.9,.024),(-.95,1.6,.03)),); copa(g,.44,h=.12,ate=.645); aro3(g,.72,.092,.020,'metal'); raios3(g,.72,.215,.075,'metal',n=4,e=.028); raios3(g,.72,.150,.075,'metal',n=4,a0=45,e=.022); disco3(g,.72,.066,'ouro',.034,miolo='brilho')
    return g,cor(creme=(236,226,212),cremee=(198,180,160),azul=(58,80,146),marinho=(46,54,86),grafite=(78,70,66),metal=(240,180,54),madeira=(112,62,48)),MT,dict(brilho=1.)
def aus():
    """arauta do sol: azul real e ouro, ombreiras com sol, saia drapeada, livro aberto na mao"""
    g=corpo([alt(ZS),alt(S3+.085),perna(.46)]+braco(.60),NUV); c=rosto(g,'ouro'); couro_cab(c); franja(c,-.04); solto(c,.22)
    for s in(-1,1): tranca_(c,[(s*.050,-.098,.232),(s*.106,-.045,.222),(s*.128,.030,.196),(s*.086,.118,.172),(s*.010,.150,.160)],.024,8,ponta=0,claro='cabs')
    maos(g); blusa(g,'azul'); J=g.J; s3=J['spine_03'][2]; torso(g,ZS,s3+.085,'azul','metal',.022,lb=.016); gola_alta(g,'azul','metal',.070)
    M=no_torso(g,1.440,0,.040); sol(g,M,(0,0),.062,h=.014); 
    for s in(-1,1): traco(g,lambda x,z,h:no_torso(g,z,x,.024+h)(0,0,0),[(s*.010,1.30),(s*.050,1.275),(s*.098,1.300),(s*.118,1.36)],'metal',.016); traco(g,lambda x,z,h:no_torso(g,z,x,.024+h)(0,0,0),[(s*.006,1.14),(s*.045,1.19),(s*.060,1.25),(s*.040,1.278)],'metal',.014)
    for l in 'lr':
        r=(.158,.145,.112); o,X,Z,_=ombreira(g,l,2,r,'azul','metal',inc=16,desce=.058,lb=.028,bico=.10,off=(.004,0,.012)); M,_,_=em_ombreira(g,l,o,X,Z,r); sol(g,M,(0,0),.054)
        D.gorjal(g,l,'azul','metal',{'clavicle_'+l:.7,'spine_03':.3},.07) if 0 else None
        manga(g,l,[(.15,.072,0),(.50,.068,0),(.90,.068,.010),(1.20,.074,.050),(1.55,.082,.130),(1.86,.090,.235)],'azul','metal',.020,forro='roxo'); bracel(g,l,'azul','metal',.62,.97,.014,.010)
    vest(g,.15,lambda a,u,j:'azulc' if abs(a if a<180 else a-360)<32 else 'roxo',.235,prega=.020)
    onda=lambda a:.19+.44*math.exp(-((min(a,360-a)-20)/34)**2)+.028*S(rad(a*9))
    R,W=vest(g,onda,'azulc',.262,(20,340),40,8,.034,.016,(('metal',.030),)); beira(g,R,W,'metal',.020,.005,'ed')
    R,W=vest(g,lambda a:.52+.20*math.exp(-((min(a,360-a)-30)/30)**2)+.02*S(rad(a*9)),'azul',.262,(30,330),32,6,.050,.014,(('metal',.024),))
    for s in(-1,1): avental(g,5.5,.66,'azul','metal',.262,.060,.016,.05,s*14.5,n=2)
    R,W=avental(g,10,.38,'azul','metal',.262,.066,.020,.09); M=M_pano(R,W); sol(g,M,(0,.475),.070); estrela(g,(0,.575),[(0,.05),(.014,0),(0,-.06),(-.014,0)],M,'ouro',.010)
    for s in(-1,1): avental(g,15,.90,'azul','metal',.20,.058,.018,.05,s*38,n=3,m=3)
    cinto2(g,1.095,.060,'metal','ouro2',.026,'sol',k=1.20); livro2(g,-56,.90,'couro',w=.060,h=.074,e=.024,off=.085)
    for an in(-34,62): lanterna(g,an,.99,.20,.120)
    q0,_=xyz(g,-34,.985,.120); q1,_=xyz(g,-84,.99,.110); corrente(g,[q0,q1],'metal',.0045,.022,{'pelvis':.8,'thigh_r':.2},.07)
    botas(g,'azul',barra='metal',tiras=(.16,.24),cll='metal',bico='metal',sola='roxo'); livro_aberto(g,'azul')
    haste(g,'azul',.50,.0185,aneis=((.30,1.9,.032),(-.18,1.9,.032),(-.42,1.9,.032),(-.80,1.9,.032))); copa(g,.43,h=.13,k=1.1,ate=.585); aro3(g,.74,.165,.011,'metal',n=20); raios3(g,.74,.215,.062,'metal',alt=.80,e=.026); disco3(g,.74,.060,'ouro',.030)
    return g,cor(azul=(44,58,140),azulc=(34,86,204),roxo=(48,40,98),metal=(238,172,52)),MT,dict(brilho=1.)
CRES=[(.10,.52),(-.16,.46),(-.38,.20),(-.44,-.14),(-.30,-.46),(-.02,-.62),(.26,-.54),(.42,-.32),(.20,-.42),(-.02,-.40),(-.18,-.24),(-.22,.02),(-.10,.20),(.06,.26)]
def dragao(g,M,x,z,k,cl='ouro',h=.008):
    """dragao enrolado: corpo em meia-lua, cabeca com chifre, cristas"""
    f=lambda P,hh=1.:relevo(g,[(x+a*k,z+b*k) for a,b in P],M,cl,h*hh); f(CRES); f([(.02,.24),(.02,.56),(.16,.72),(.40,.66),(.62,.44),(.44,.44),(.58,.30),(.34,.32),(.22,.26)],1.3); f([(.06,.60),(-.16,.92),(.20,.72)],.9)
    for a,b,c_,d in((-.30,.34,-.52,.52),(-.42,.06,-.68,.14),(-.40,-.24,-.64,-.32),(-.20,-.50,-.34,-.72)): f([(a+.07,b+.07),(c_,d),(a-.02,b-.09)],.9)
def auc():
    """carmesim: mitra alta, preto e vinho, capa rasgada, pernas de placa"""
    def nu(x,y,z,p): return 'pele' if z>1.50 and abs(x)<.11 else '' if p in 'TB' else 'preto'
    g=corpo([alt(ZS),alt(S3+.095)]+braco(.60),nu); c=rosto(g); couro_cab(c); franja(c,-.05); solto(c,.52,1.10); mecha_peito(c,.27,.030,.128); maos(g); J=g.J; s3=J['spine_03'][2]
    blusa(g,'preto'); torso(g,ZS,s3+.095,'cinza','metal',.022,lb=.014); gola_alta(g,'preto','metal',.066); MT_=lambda x,z,h:no_torso(g,z,x,.026+h)(0,0,0)
    for s in(-1,1): traco(g,MT_,[(s*.006,1.275),(s*.060,1.30),(s*.115,1.275)],'metal',.016); traco(g,MT_,[(s*.052,1.296),(s*.040,1.20),(s*.030,1.12)],'metal',.014)
    M=no_torso(g,1.430,0,.036); estrela(g,(0,0),losango(.046,.056),M,'metal',.012); estrela(g,(0,0),losango(.030,.038),lambda x,z,h:M(x,z,h+.008),'rubi',.016,claro=1.25)
    for l in 'lr':
        s=1 if l=='l' else -1; r=(.170,.140,.092); o,X,Z,_=ombreira(g,l,2,r,'preto','metal',inc=12,desce=.050,lb=.022,bico=.42,off=(-.006,0,.016)); M,_,_=em_ombreira(g,l,o,X,Z,r,46,-44); dragao(g,lambda x,z,h:M(s*x,z,h),0,0,.046,'osso',.006); correia(g,[(s*.045,-.15,1.47),(s*.085,-.12,1.53),(s*.10,-.02,1.57)],.030,'metal',.010,.030,4)
        manga(g,l,[(.15,.070,0),(.50,.068,0),(.90,.072,.015),(1.15,.080,.050),(1.42,.090,.110)],'preto','metal',.014,forro='vinho'); bracel(g,l,'cinza','metal',.48,.96,.016,.016); perna_placa(g,l,.5,'cinza','metal','cinza','metal',2,dict(cl='cinzac',barra='metal',gema=None,w=.074,h=.112),fr='metal',cll='metal')
    D.manto(g,'preto',None,'vinho',comp=1.30,w0=.20,w1=.52,off=.075,prega=.028,m=9,n=14,z0=1.545,bicos=lambda j:(.0,.17,.05,.22,.02,.13,.20)[j%7]-.06)
    vest(g,lambda a:.20+(.0,.16,.05,.22,.08,.18,.02)[int(round(a/7.5))%7],'vinho',.25,(62,298),30,8,.030,.018)
    R,W=vest(g,lambda a:.90-.50*sm((min(a,360-a)-24)/62),'vinho',.25,(24,336),28,6,.044,.014,(('metal',.026),)); beira(g,R,W,'metal',.020,.005,'ed')
    R,W=avental(g,13,.46,'vinho','metal',.235,.056,.024,.12); M=M_pano(R,W); dragao(g,M,0,.60,.085); estrela(g,(0,.505),losango(.018,.034),M,'metal',.010)
    cinto2(g,1.090,.062,'couroe','ouro2',.030,'quadro',k=1.65); [botao(g,*(lambda q,d:(q,d))(*xyz(g,a,1.090,.046)),.010,'metal') for a in(-58,-42,42,58)]
    mitra(g,c)
    haste(g,'cinza',.50,.0185,an='metal',torcido=('metal',3.2)); copa(g,.43,h=.14,k=1.15,ate=.645); aro3(g,.74,.108,.020,'metal',n=14); pinos(g,.74,.118,.085,'metal',(0,45,135,180,225,315),.022); pinos(g,.74,.118,.130,'metal',(90,),.028); disco3(g,.74,.082,'rubib',.036,bojo=1.7)
    return g,cor(preto=(52,46,52),cinza=(74,68,76),cinzac=(112,106,118),vinho=(128,22,42),vinhoe=(96,18,36),rubi=(232,30,44),rubib=(236,20,34),couroe=(66,48,44),metal=(196,138,66),ouro=(214,156,78),ouro2=(150,100,46)),dict(MT,cinza=.35,cinzac=.5),dict(rubib=.85)
def mitra(g,c):
    SE=((.158,.118,.132,.004,0),(.200,.121,.136,.008,0),(.290,.126,.138,.020,0),(.350,.132,.141,.032,.045)); n=16; R=[]
    for z,rx,ry,y,b in SE: R.append([(rx*S(t),y-ry*Co(t)*(1 if Co(t)>0 else .96),z+b*max(0,Co(t))**2+b*.5*max(0,-Co(t))**2-(0.)) for t in(TAU*i/n for i in range(n))])
    R=np.array(R); P=c.m(R.reshape(-1,3)).reshape(R.shape); V,F=grade(P,1); cs=['vinho' if (j%4 in(0,3)) else 'vinhoe' for i in range(3) for j in range(n)]; g.poe(V,F,cs,CABE,[1.04 if j%2 else .95 for i in range(3) for j in range(n)]); ce=P[-1].mean(0)+A(0,0,-.03); g.poe(np.vstack([P[-1],[ce]]),[(i,(i+1)%n,n) for i in range(n)],'vinhoe',CABE,.9)
    o=c.m((0,.02,.28)); friso(g,P[0],o,'metal',.040,CABE,1,h=.010); friso(g,P[-1],o,'metal',.026,CABE,1,h=.008)
    for j in(2,6,10,14): friso(g,np.array([P[i][j] for i in range(4)]),o,'metal',.018,CABE,h=.007)
    q=P[2][0]*.55+P[1][0]*.45; M=no_corpo(g,q+A(0,-.004,0),(0,-1,-.10),W=CABE); dragao(g,M,0,.0,.088); q=P[-1][0]; M=no_corpo(g,q,(0,-1,0),W=CABE); estrela(g,(0,.012),[(0,.070),(.024,0),(0,-.045),(-.024,0)],M,'metal',.018); q=P[0][0]; M=no_corpo(g,q,(0,-1,0),W=CABE); estrela(g,(0,.0),[(0,.050),(.022,0),(0,-.040),(-.022,0)],lambda x,z,h:M(x,z,h+.008),'metal',.014)
RUNAS=([(0,.30),(.09,.20),(0,.08),(-.09,.20)],[(0,.04),(.16,-.10),(.10,-.22),(0,-.08),(-.10,-.22),(-.16,-.10)],[(.0,-.18),(.05,-.30),(0,-.42),(-.05,-.30)])
def runas(g,M,x,z,k,cl='rubi',h=.004): [relevo(g,[(x+a*k,z+b*k) for a,b in P],M,cl,h) for P in RUNAS]
def aui():
    """guardia das escrituras: rubi, ouro e preto, coques, correntes com selos, livro aceso"""
    def nu(x,y,z,p): return 'pele' if z>1.545 and abs(x)<.11 else '' if p in 'TB' else 'preto'
    g=corpo([alt(ZS),alt(S3+.095),alt(1.545)]+braco(.60),nu); c=rosto(g); couro_cab(c); franja(c,curto=1); J=g.J; s3=J['spine_03'][2]
    for s in(-1,1):   # coques com tranca em volta e cachos soltos
        o=(s*.088,.050,.232); V=[];
        for i in range(6): a=TAU*i/6; x=un(A(s*.55,.25,.80)); u=un(np.cross(x,(0,1,0))); w=np.cross(x,u); d=u*Co(a)+w*S(a); O=A(*o); fio(c,[O+d*.030,O+d*.064+x*.020,O+d*.056+x*.062,O+x*.086],.036,.022,('cabelo','cabc')[i%2],n=6,fora=tuple(d+x*.5),perfil=(.8,1.,1.,.5))
        tranca_(c,[A(*o)+(u*Co(a)+w*S(a))*.058+x*.006 for a in np.linspace(0,TAU*.96,9)],.020,8,ponta=0,claro='cabs')
        fio(c,[(s*.080,-.070,.160),(s*.104,-.072,.100),(s*.094,-.080,.040),(s*.112,-.082,-.015),(s*.094,-.092,-.065),(s*.108,-.096,-.105)],.017,.014,'cabc',W=_w(.0,-.3,-.5),n=12); fio(c,[(s*.100,.0,.120),(s*.116,.0,.060),(s*.104,.0,.0),(s*.124,-.004,-.055),(s*.108,-.006,-.11)],.016,.013,'cabelo',n=10); nuca(c,(s*.070,.060,.215),4)
    topo(c,lambda a,i:[(a*.080,.110,.150),(a*.060,.100,.080)],5,.040)
    maos(g); blusa(g,'preto',zg=1.542); gola_alta(g,'preto',None,.056); torso(g,ZS,s3+.095,'rubi','metal',.022,lb=.016); R=D.painel(g,(1.44,1.34,1.22,1.11),(.092,.094,.066,.050),'branco','metal',.030,.016); M=lambda x,z,h:(D.meio(R,z,.004+h,x),{'spine_03':.6,'spine_02':.4}); estrela(g,(0,1.335),pontas(7,.066,.034,90),M,'rubi',.005); estrela(g,(0,1.335),CIR(.027),lambda x,z,h:M(x,z,h+.005),'branco',.004); estrela(g,(0,1.335),CIR(.018),lambda x,z,h:M(x,z,h+.008),'rubi',.006)
    for l in 'lr':
        s=1 if l=='l' else -1; lisos(g,l,r0=.066,r1=.042); r=(.134,.126,.098); o,X,Z,_=ombreira(g,l,2,r,'metal','ouro2',inc=14,desce=.046,lb=.016); L.asa_ombro(g,l,[(78,.120,6,-85,85,-.30),(56,.130,6,-78,78,-.02)],'metal',.040,r=(.120,.112,.088),cls=['ouro','metal']); _,q,n=em_ombreira(g,l,o,X,Z,r,40,-52,.004); placa(g,q,n,(0,0,1),.040,.044,'rubi','metal',LOSANGO,.016,{'clavicle_'+l:.62,'upperarm_'+l:.38})
        D.trapo(g,s*.140,1.455,.30,'papel',.060,None,ponta=.030); M=None
        for i in range(3): p=D.centro(g,1.38)*0+A(s*.140,0,1.40-.075*i); q=g.c.raio(A(s*.140,centro(g,p[2])[1],p[2]),(0,-1,0),.041)[0]; estrela(g,(0,0),losango(.013,.026),no_corpo(g,q,(0,-1,0),W={'spine_03':1.}),'rubi',.004)
        bracel(g,l,'metal','ouro2',.40,.97,.014,.018); perna_placa(g,l,.5,'metal','ouro2','metal','ouro',2,dict(cl='metal',barra='ouro2',gema='rubi',w=.060,h=.085),cll='ouro2')
    R,W=avental(g,20,.34,'preto',None,.20,.022,.02,.06); M=M_pano(R,W); [traco(g,M,[(-.085,z+.05),(0,z),(.085,z+.05)],'cinza',.020,.005) for z in(.66,.58,.50,.42)]
    R,W=vest(g,.27,'rubi',.225,(17,343),34,8,.030,.016,(('metal',.036),)); beira(g,R,W,'metal',.018,.005,'ed'); nc=R.shape[1]; aV=np.linspace(17,343,nc)
    R2,W2=avental(g,10.5,.62,'metal','ouro2',.225,.056,.022,.14); M=M_pano(R2,W2); [traco(g,M,[(-.050,z+.045),(0,z),(.050,z+.045)],'ouro2',.016,.006) for z in(.78,.72,.66)]; estrela(g,(0,.90),[(0,.085),(.030,.03),(.016,-.03),(0,-.075),(-.016,-.03),(-.030,.03)],M,'ouro',.014)
    for s in(-1,1):
        an=s*32; j=int(np.argmin(np.abs(aV-(an%360)))); M=M_pano(R,W,j); q,d=xyz(g,an*.75,1.075,.050); joia(g,q,d,.026,{'pelvis':1.},1.,'rubib','metal'); zt=1.02
        for i in range(8):
            z=zt-.066*i; w,h=(.030,.042) if i%2==0 else (.015,.038); traco(g,lambda x,zz,hh:M(x,zz,hh+(.010 if i%2 else .004)),[(x,z+y-.02) for x,y in((0,h),(w,0),(0,-h),(-w,0))],'metal',.014,.010,1)
        for dx,cl,k in((-.052,'cinzac',.9),(.052,'cinzac',.9),(0,'papel',1.)): PP=[(dx+a*k,.395+b*k) for a,b in((-.036,-.105),(.036,-.105),(.036,.060),(0,.098),(-.036,.060))]; h=.016 if dx==0 else .008; relevo(g,PP,lambda x,z,hh:M(x,z,hh),cl,h); traco(g,lambda x,z,hh:M(x,z,hh+h-.002),PP,'metal',.010,.005,1)
        runas(g,lambda x,z,hh:M(x,z,hh+.022),0,.385,.19); joia(g,M(0,.462,.020)[0],un(M(0,.462,.05)[0]-M(0,.462,0)[0]),.011,M(0,.462,0)[1],1.,'rubib','metal')
        R3,W3=vest(g,lambda a:.56+.03*abs(a-s*64)/5,'papel',.27,(s*64-5,s*64+5),2,5,.066,0); M3=M_pano(R3,W3); [estrela(g,(0,z),losango(.014,.028),M3,'rubi',.004) for z in(.92,.84,.76,.68)]
    cinto2(g,1.095,.064,'metal','ouro2',.030); q,_=xyz(g,0,1.095,.050); placa(g,q,(0,-1,0),(0,0,1),.036,.046,'cinzac','metal',ESCUDO,.014,{'pelvis':.6,'spine_01':.4})
    livro_aberto(g,'rubi',pag='pagb',k=1.08)
    haste(g,'rubi',.50,.0195,aneis=((.34,1.7,.05),(-.10,1.7,.04),(-.50,1.7,.04),(-.96,1.7,.04)),ponta=1); copa(g,.44,h=.12,k=1.15,ate=.645); aro3(g,.73,.098,.015,'metal',n=14); raios3(g,.73,.225,.040,'metal',alt=.84,e=.018)
    for a in(45,135,225,315): d=A(0,Co(rad(a)),S(rad(a)))*.132; V,F=tubo([d+A(0,Co(t)*.036,.73+S(t)*.036) for t in(TAU*i/8 for i in range(8))],.009,5,1); g.poe(V,vira_(V,F),'metal',AR)
    disco3(g,.73,.062,'metal',.022,miolo='rubib'); joia3=[(e,0,.73) for e in(-.036,.036)]; [estrela(g,(0,0),CIR(.048),lambda x,z,h,e=e:(A(e*(.6+h/.05),x,.73+z),AR),'rubib',.020,n=(e,0,0),claro=1.15,escuro=.86) for e in(-.036,.036)]
    for s in(-1,1):
        V,F=fita([(0,s*.120,.60),(.004,s*.124,.50),(-.004,s*.128,.40),(0,s*.126,.30)],[(1,0,0)]*4,[(0,1,0)]*4,.055,.005); g.poe(V,F,'papel',AR)
        for z in(.53,.45,.37): [estrela(g,(0,0),losango(.012,.026),lambda x,zz,h,e=e:(A(e*(.008+h),s*.126+x,z+zz),AR),'rubi',.003,n=(e,0,0)) for e in(-1,1)]
    return g,cor(rubi=(178,24,46),rubib=(214,20,52),preto=(58,54,60),cinza=(84,80,88),cinzac=(168,164,168),branco=(240,232,224),papel=(244,230,206),pagb=(255,246,150),metal=(234,176,52),ouro2=(176,118,34)),dict(MT,cinzac=.4),dict(pagb=.95,rubib=.25)
def aub():
    """valquiria de cristal: perola e rosa, saiote de petalas, pernas de malha roxa"""
    def nu(x,y,z,p): return 'pele' if z>1.555 and abs(x)<.11 else '' if p=='T' and z>1.24 else 'malha'
    g=corpo([alt(ZS),alt(1.555),alt(1.215),alt(S3+.085)]+braco(.60),nu); c=rosto(g,'gema'); couro_cab(c); franja(c,curto=1); J=g.J; s3=J['spine_03'][2]
    topo(c,lambda a,i:[(a*.110,.126-.035*abs(a),.110),(a*.104,.112-.03*abs(a),.045),(a*.118,.094-.02*abs(a),-.010)],6,.040)
    for s in(-1,1):
        fio(c,[(R0,.0,.244),(s*.056,-.030,.256),(s*.106,-.010,.206),(s*.122,.016,.130),(s*.112,.006,.060),(s*.104,-.018,.008)],.040,.026,'cabelo'); fio(c,[(s*.07,.09,.10),(s*.112,.05,.05),(s*.106,-.016,.004)],.034,.022,'cabs')
        q=[c.m((s*.104,-.020,.006)),c.m((s*.106,-.042,-.010))]; V,F=tubo(q,.030,7); g.poe(V,vira_(V,F),'metal',CABE); f=lambda p:(lambda k:{'head':1-k,'spine_03':k})(sm((-.0-p[:,2])/.10)*.8)
        for i,(dx,w,cl) in enumerate(((0,.026,'cabc'),(.016,.022,'cabelo'),(-.014,.020,'cabelo'))): fio(c,[(s*.106,-.044,-.012),(s*(.116+dx),-.086,-.040),(s*(.112+dx),-.112,-.090),(s*(.104+dx),-.108,-.122)],w,.020,cl,W=f,n=8,perfil=(.5,1.1,1.1,.8,.15))
    T=np.radians(np.linspace(-98,98,15)); P=np.array([c.m((.112*S(t),.0-.126*Co(t),.200+.034*Co(t))) for t in T]); V,F=fita(P,[(S(t),-Co(t),.2) for t in T],[(0,0,1)]*15,.022,.010); g.poe(V,F,'metal',CABE); q=c.m((0,-.134,.246)); M=no_corpo(g,q,(0,-1,.25),W=CABE); estrela(g,(0,0),[(0,.070),(.036,.004),(0,-.034),(-.036,.004)],M,'metal',.012); estrela(g,(0,.004),losango(.020,.036),lambda x,z,h:M(x,z,h+.008),'gema',.018,claro=1.2)
    for s in(-1,1):
        for x,h in((.030,.036),(.055,.026)): t=math.asin(x/.112); q=c.m((s*x,-.130*Co(t),.210+.034*Co(t))); folha(g,q,(s*.25,0,1),(s*x*4,-1,0),h*1.3,.011,'metal',CABE,.05)
    maos(g,'malha','malha'); blusa(g,'malha',.010,1.550,z0=1.20); gola_alta(g,'malha2','metal',.050); torso(g,1.215,s3+.085,'perola','metal',.024,lb=.018,bico=.055); volta(g,centro(g,1.15),(0,0,1),.09,'malha2',.006,.006,20); M=no_torso(g,1.415,0,.056); estrela(g,(0,0),pontas(10,.090,.042,alt=.062),M,'metal',.010); joia(g,M(0,0,.012)[0],(0,-1,0),.028,M(0,0,0)[1],1.,'gema','metal'); MT_=lambda x,z,h:no_torso(g,z,x,.028+h)(0,0,0)
    for s in(-1,1): traco(g,MT_,[(s*.010,1.305),(s*.050,1.275),(s*.100,1.300),(s*.122,1.36)],'metal',.018); traco(g,MT_,[(s*.030,1.275),(s*.045,1.225),(s*.03,1.18)],'rosa',.014)
    for l in 'lr':
        s=1 if l=='l' else -1; r=(.150,.138,.108); o,X,Z,_=ombreira(g,l,2,r,'perola','metal',inc=15,desce=.058,lb=.024,bico=.12,off=(.0,0,.010),cores=['perola','rosac']); WO={'clavicle_'+l:.62,'upperarm_'+l:.38}; _,q,n=em_ombreira(g,l,o,X,Z,r,34,-30,.0); placa(g,q,n,(0,-.3,1),.058,.050,'gema','metal',HEXA,.030,WO,vinco=1.9)
        cano(g,l,'ante',.16,.95,.015,'perola','metal',.022,abre=.018,m=4,n=10); cano(g,l,'ante',.10,.34,.026,'perola','metal',.018,abre=.014,m=2,n=10)
        perna_placa(g,l,.5,'perola','metal','perola','metal',2,None,cll='metal',t0=.06); joelho(g,l,'perola','metal','ouro',.070,.120,z=.02); cano(g,l,'coxa',.72,.93,.016,'perola','metal',.018,n=12,m=2); a,b=J['calf_'+l],J['foot_'+l]
        for t in(.30,.50): q=[g.c.raio(a+(b-a)*(t+.06*(1-abs(x))),(x,-1,0),.019,mx=.2)[0] for x in(-1.1,-.5,0,.5,1.1)]; V,F=fita(q,[(x,-1,0) for x in(-1.1,-.5,0,.5,1.1)],[(0,0,1)]*5,.022,.008); g.poe(V,F,'metal' if t<.4 else 'rosac',{'calf_'+l:1.})
        th,kn=J['thigh_'+l],J['calf_'+l]
        for i in range(4):   # losangos da malha acolchoada
            for sg in(-1,1): q=[g.c.raio(th+(kn-th)*(.30+.11*i+sg*.055*((k%2)*2-1)),(S(w),-Co(w),0),.002,mx=.2)[0] for k,w in enumerate(np.radians((-90,-54,-18,18,54,90)))]; V,F=fita(q,[(S(w),-Co(w),0) for w in np.radians((-90,-54,-18,18,54,90))],[(0,0,1)]*6,.007,.003); g.poe(V,F,'malha2',{'thigh_'+l:1.})
    for k,(n_,a0,zf,la,of) in enumerate(((8,22.5,.735,25,.008),(8,0,.855,24,.020))):
        for i in range(n_):
            ac=a0+45*i; ff=lambda a,ac=ac,zf=zf,la=la:zf+.115*(abs(a-ac)/la)**1.15; R,W=vest(g,ff,lambda a,u,j,ac=ac,k=k:'rosa' if u>.28 and .0<(abs(a-ac)/la) and ((u+abs(a-ac)/la*.35)*3.2)%1<.42 else ('perola' if k else 'rosac'),.47,(ac-la,ac+la),6,6,of,0.,alterna=0); beira(g,R,W,'metal',.018,.007,'bed'); M=M_pano(R,W); k==0 and botao(g,M(0,zf+.075,.004)[0],un(M(0,zf+.075,.05)[0]-M(0,zf+.075,0)[0]),.012,'metal',M(0,zf+.075,0)[1])
    volta(g,centro(g,1.088),(0,0,1),.050,'metal',.014,.020,22,inc=0); volta(g,centro(g,1.088),(0,0,1),.022,'rosac',.019,.020,22); q,_=xyz(g,0,1.080,.058); WP={'pelvis':.8,'spine_01':.2}; placa(g,q,(0,-1,0),(0,0,1),.062,.076,'perola','metal',ESCUDO,.018,WP); [traco(g,no_corpo(g,q+A(0,-.024,0),(0,-1,0),W=WP),[(x*.3,-.04),(x,.040)],'ouro',.007,.004) for x in(-.030,-.011,.011,.030)]
    haste(g,'malha2',.40,.0175,aneis=((.22,1.7,.022),(-.22,1.7,.022),(-.56,1.7,.022),(-.98,1.8,.04)),ponta=0,z0=ZP+.13); cabo(g,-.14,.20,.021,'perola',n=8); cristal3(g,ZP-.01,ZP+.15,.030,'gema'); pinos(g,ZP+.15,0,.0,'metal',(0,)) if 0 else None
    V,F=tubo([(0,0,z) for z in(.38,.42,.46,.50,.54)],[.022,.030,.052,.046,.030],8); g.poe(V,vira_(V,F),'perola',AR,[1.06 if i%2 else .92 for i in range(len(F))]); [estrela(g,(0,0),losango(.022,.036),lambda x,z,h,e=e:(A(e*(.046+h),x,.465+z),AR),'gema',.014,n=(e,0,0)) for e in(-1,1)]
    cristal3(g,.50,.90,.066,'gemab'); aro3(g,.70,.120,.012,'metal',(-52,232),18); pinos(g,.70,.126,.070,'metal',(-45,-18,10,38,142,170,198,225),.016)
    for s in(-1,1): galho(g,[(0,s*.030,.47),(0,s*.085,.50),(0,s*.098,.575),(0,s*.070,.640)],[.018,.026,.022,.003],[.016,.020,.016,.003],'perola',AR,(1,0,0),6); pend3(g,s*.118,.585,.17,'metal','gema')
    return g,cor(malha=(110,40,82),malha2=(142,62,110),perola=(244,226,230),rosa=(232,164,204),rosac=(236,200,218),gema=(238,60,206),gemab=(246,80,220),brancoo=(252,250,246),metal=(232,172,74)),dict(MT,perola=.30,rosac=.25),dict(gema=.35,gemab=.75)
def rabo_alto(c,clipe='ouro'):
    """rabo de cavalo alto e ondulado"""
    no=A(0,.088,.232); g=c.g; W0={'head':.85,'cab1':.15}; V,F=tubo([c.m(no+A(0,-.022,-.016)),c.m(no+A(0,.010,.014)),c.m(no+A(0,.030,.036))],[.040,.046,.038],8); g.poe(V,vira_(V,F),'metal',W0)
    def W(P): a=sm((np.linalg.norm(P-no,axis=1)-.02)/.09); b=sm((.20-P[:,2])/.14)*sm((P[:,1]-.12)/.05); d=sm((-.02-P[:,2])/.20); return {'head':1-a,'cab1':a*(1-b),'cab2':a*b*(1-d),'cab3':a*b*d}
    for i,(x,y1,z1,y2,zf,w,cl) in enumerate(((0,.165,.300,.235,-.44,.040,'cabelo'),(-.040,.155,.290,.220,-.38,.036,'cabc'),(.040,.155,.290,.220,-.36,.036,'cabelo'),(-.066,.140,.262,.200,-.29,.032,'cabs'),(.066,.140,.262,.200,-.30,.032,'cabs'),(0,.130,.270,.180,-.36,.042,'cabs'),(.022,.172,.305,.248,-.32,.030,'cabc'),(-.022,.172,.305,.246,-.40,.030,'cabelo'))):
        b=.030; P=[no+A(x*.15,.010,.012),(x*.6,y1,z1),(x-b*.3,y2,.200),(x*1.15+b,y2+.020,.050),(x*1.1-b,y2+.000,-.090),(x*.95+b,y2+.020,zf*.62),(x*.5-b*.6,y2+.035,zf)]; fio(c,P,w,.032,cl,W=W,n=14,fora=(x*4,.8,.2),perfil=(.40,.95,1.1,1.,1.08,.85,.12))
    M=no_corpo(g,c.m((-.050,.050,.262)),(-.55,-.60,.45),W=CABE); sol(g,M,(0,0),.044,h=.010) if clipe else None
def auk():
    """peregrina do sol: branco com fio de ouro, corpete de couro, fenda na saia, botas altas"""
    def nu(x,y,z,p): return 'pele' if z>1.50 and abs(x)<.11 else '' if p in 'TB' else 'pele' if p=='A' or (.50<z<.96) else 'bota' if z<.5 else ''
    g=corpo([alt(ZS),alt(1.265),perna(.50),perna(.96)]+braco(.60),nu); c=rosto(g); couro_cab(c); franja(c,curto=1,cheio=0); J=g.J
    topo(c,lambda a,i:[(a*.040,.090,.232)],7,.034); nuca(c,(0,.082,.226),9,.032); rabo_alto(c)
    for s in(-1,1): fio(c,[(s*.082,-.040,.168),(s*.098,-.010,.172),(s*.064,.050,.215),(0,.085,.232)],.026,.014,'cabelo',perfil=(.5,1.,1.,.6)); fio(c,[(s*.078,-.078,.170),(s*.100,-.074,.110),(s*.090,-.078,.050),(s*.106,-.076,.0),(s*.092,-.084,-.045),(s*.104,-.084,-.080)],.014,.012,'cabc',n=11)
    maos(g); blusa(g,'branco'); gola_alta(g,'branco','ouro',.064); murca(g,'branco','ouro',z0=1.572,comp=.250,fr=.0,lb=.012,corte=5,off=.030); murca(g,'branco','ouro',z0=1.584,comp=.175,rx=(.064,.262),ry=(.062,.19),fr=.0,lb=.012,corte=5,off=.046,lado=.6,tom=.98); M=no_corpo(g,(0,-.158,1.475),(0,-1,.35)); sol(g,M,(0,0),.052,h=.012); joia(g,M(0,0,.016)[0],(0,-1,.35),.014,M(0,0,0)[1],1.,'ciano','ouro')
    torso(g,ZS-.01,1.265,'couro','couro2',.024,lb=.014); M=no_torso(g,1.195,0,.034); sol(g,M,(0,0),.044); MT_=lambda x,z,h:no_torso(g,z,x,.026+h)(0,0,0)
    for s in(-1,1): traco(g,MT_,[(s*.060,1.245),(s*.090,1.225),(s*.082,1.180),(s*.055,1.160)],'couroc',.010,.004); traco(g,MT_,[(s*.095,1.17),(s*.072,1.14),(s*.045,1.13)],'couroc',.010,.004)
    for l in 'lr': manga(g,l,[(.10,.070,0),(.50,.064,0),(.90,.062,.006),(1.15,.068,.050),(1.50,.078,.150),(1.82,.088,.290)],'branco','ouro',.014,forro='azulc'); bracel(g,l,'bronze','metal',.52,.97,.012,.008)
    R,W=vest(g,lambda a:.245+.012*S(rad(a*5)),'branco',.20,(-13,316),34,8,.018,.016,(('branco',.034),('ouro',.014))); beira(g,R,W,'ouro',.014,.005,'ed'); R,W=vest(g,lambda a:.90-.20*abs(a+28)/18,'branco',.20,(-46,-10),6,4,.016,.0,alterna=0)
    cinto2(g,1.085,.040,'couro',None,.030); q,_=xyz(g,14,1.085,.048); placa(g,q,(.25,-1,0),(0,0,1),.030,.030,'couro','metal',CHAPA,.010,{'pelvis':1.})
    T=np.radians(np.linspace(-62,78,12)); P=[]; 
    for t in T: u=(math.degrees(t)+62)/140; z=1.045-.20*u; q=g.c.raio(centro(g,max(z,.93)),(S(t),-Co(t),0),.040+.03*u)[0]; q[2]=z; P.append(q)
    N=[(S(t),-Co(t),.15) for t in T]; V,F=fita(P,N,[(0,0,1)]*12,.040,.012); w=peso_pano(V); g.poe(V,F,'couro',w); q=P[5]; placa(g,q+A(0,-.012,0),(S(T[5]),-Co(T[5]),.1),(.3,0,1),.030,.032,'couro','metal',CHAPA,.010,{k:float(v[20]) for k,v in w.items()})
    livro2(g,-50,.93,'couro',w=.068,h=.086,e=.028,off=.050); botas(g,zb=.52,barra='ouro',tiras=(.20,),cll='ouro'); 
    for l in 'lr': M=no_corpo(g,g.c.raio(A(J['calf_'+l][0],J['calf_'+l][1],.44),(0,-1,0),.022,mx=.2)[0],(0,-1,0),W={'calf_'+l:1.}); traco(g,M,[(-.050,.045),(0,-.035),(.050,.045)],'ouro',.012,.005); traco(g,M,[(-.050,.015),(0,-.065),(.050,.015)],'ouro',.008,.004)
    haste(g,'madeira',.52,.0175,aneis=((.40,1.5,.016),(-.12,1.5,.016),(-.52,1.5,.016),(-.98,1.5,.016)),ponta=0); V,F=tubo([(0,0,ZP+q) for q in(-.01,.01,.04,.07)],[.018,.034,.034,.022],8); g.poe(V,vira_(V,F),'metal',AR); copa(g,.48,h=.08); raios3(g,.71,.170,.082,'metal',alt=.86,e=.032); disco3(g,.71,.072,'ouro',.034)
    return g,cor(branco=(242,240,248),azulc=(150,178,222),ciano=(70,214,236),bronze=(168,116,62),couro=(112,68,44),couroc=(166,112,70),madeira=(150,92,52),metal=(232,174,62)),dict(MT,bronze=.8),dict(ciano=.4)
def auh():
    """luz do leao: capuz e manto azul real, leoes de prata, vestido creme bordado"""
    g=corpo([alt(ZS),perna(.46)]+braco(.60),lambda x,y,z,p:(lambda n:'cremes' if n=='bota' else n)(NUV(x,y,z,p))); c=rosto(g); couro_cab(c); franja(c,.03); trancas_frente(c,'metal',gema='safira'); maos(g); blusa(g,'creme')
    capuz(g,c,'azul','ouro','creme'); 
    for s in(-1,1): M=no_corpo(g,c.m((s*.144,.0,.170)),(s,-.12,.28),(0,.1,1),W=CABE); ramo(g,M,0,-.0,.055)
    murca(g,'azul','ouro',z0=1.580,comp=.285,fr=.02,lb=.020); M=no_corpo(g,(0,-.190,1.405),(0,-1,.25)); estrela(g,(0,0),CIR(.050,10),M,'metal',.010,claro=1.05,escuro=.9); D.leao(g,M(0,0,.006)[0],un((0,-1,.25)),(0,0,1),.040,'prata','pratac',W={'spine_03':1.}); estrela(g,(0,-.066),losango(.012,.024),M,'safira',.010)
    for s in(-1,1): folha(g,M(s*.045,.0,.0)[0],(s,-.1,.35),(0,-1,.25),.075,.022,'ouro',{'spine_03':1.},.1); folha(g,M(s*.040,-.02,.0)[0],(s,-.1,-.15),(0,-1,.25),.060,.020,'ouro',{'spine_03':1.},.1); [g.poe(*caixa6((s*.026,-.176,1.315),(.018,0,s*.003),(0,.005,0),(s*.008,-.004,.045)),'azul',{'spine_03':1.},1.1)]
    for l in 'lr':
        s=1 if l=='l' else -1; WO={'spine_03':.28,'clavicle_'+l:.50,'upperarm_'+l:.22}; n=un((s*.72,-.52,.42)); D.leao(g,A(s*.232,-.072,1.470),n,(0,0,1),.098,'prata','pratac',W=WO)
        M=no_ombro(g,l,.262,-.075,1.385); [estrela(g,(x,-.0),losango(.011,.026),M,'ouro',.008) for x in(-.05,0,.05)]
        manga(g,l,[(.10,.070,0),(.50,.066,0),(.90,.070,.012),(1.20,.080,.050),(1.55,.090,.110),(1.80,.094,.165)],'creme','ouro',.022,forro='cremes')
    D.manto(g,'azul','ouro','azule',comp=1.30,w0=.20,w1=.46,lb=.040,off=.070,prega=.024,m=8,n=12,z0=1.52)
    R0_,W0_=vest(g,.145,'creme',.21,prega=.016,barra=(('creme',.022),('ouro',.014),('creme',.055),('ouro',.010)))
    for k in range(-7,8):
        j=(16+k*2)%32; M=M_pano(R0_,W0_,j) if 2<j<30 else None
        if M: relevo(g,[(a*.040,.226+b*.040) for a,b in((-.9,-.7),(-.3,-.1),(0,.9),(.3,-.1),(.9,-.7),(0,-.35))],M,'ouro',.004)
    for s in(-1,1): R,W=vest(g,lambda a,s=s:.42+.18*(1-sm((s*a-20)/40)),'creme',.225,tuple(sorted((s*20,s*78))),5,6,.034,.010,(('ouro',.022),)); beira(g,R,W,'ouro',.018,.005,'ed')
    R,W=avental(g,13.5,.34,'azul','ouro',.225,.050,.024,.05); M=M_pano(R,W); ramo(g,M,0,.50,.105); ramo(g,M,0,.76,.075); estrela(g,(0,.345),losango(.030,.042),M,'metal',.010); estrela(g,(0,.345),losango(.018,.028),lambda x,z,h:M(x,z,h+.006),'safira',.014,claro=1.25)
    cinto2(g,1.090,.044,'couro',None,.028,'losango',gema='safira'); livro2(g,-50,.93,'azul',w=.080,h=.102,e=.032,off=.055,emb='cruz'); borla(g,-32,.90,.22,off=.085,gema='safira'); botas(g,'cremes',cll='ouro',tiras=(.17,),bico='ouro')
    haste(g,'marfim',.46,.0195,aneis=((.36,1.7,.03),(-.14,1.9,.045),(-.94,1.8,.05)),ponta=0,z0=ZP+.12); cristal3(g,ZP-.01,ZP+.14,.030,'safira'); V,F=tubo([(0,0,ZP+q) for q in(.085,.11,.15)],[.036,.040,.022],8); g.poe(V,vira_(V,F),'metal',AR); copa(g,.42,h=.14,k=1.1,ate=.615); aro3(g,.72,.116,.016,'metal',n=16); pinos(g,.72,.122,.085,'metal',[20*i+50+20 for i in range(-5,10) if 1][:15],.019)
    V,F=tubo([(-.008,0,.72),(.008,0,.72)],.112,16); g.poe(V,vira_(V,F),'azul',AR); [D.leao(g,(e*.010,0,.715),(e,0,0),(0,0,1),.088,'prata','pratac',W=AR) for e in(-1,1)]; [estrela(g,(0,0),losango(.026,.044),lambda x,z,h,e=e:(A(e*(.030+h),x,.49+z),AR),'safira',.016,n=(e,0,0),claro=1.25) for e in(-1,1)]
    return g,cor(creme=(246,232,204),cremes=(222,200,164),azul=(34,64,152),azule=(24,40,100),prata=(186,188,200),pratac=(222,222,230),safira=(40,104,232),marfim=(244,236,220),metal=(232,172,54)),dict(MT,prata=.5,pratac=.4),dict(safira=.25)
def aum():
    """santa do sol partido: vestido menta, corpete de ouro velho, veu e sobretudo cinza, halo quebrado"""
    def nu(x,y,z,p): return 'pele' if (z>1.50 and abs(x)<.11) or p=='A' or (p=='B' and abs(x)>.30) else '' if p in 'TB' else '' if z>.5 else 'metal'
    g=corpo([alt(ZS),alt(1.295),perna(.46)]+braco(.30),nu); c=rosto(g); couro_cab(c,0); franja(c,-.06); mecha_peito(c,.29,.032,.120); mecha_peito(c,.20,.024,.098,'cabc',.012,y=-.006); maos(g); J=g.J; s3=J['spine_03'][2]
    blusa(g,'menta',.020); [traco(g,lambda x,z,h:no_torso(g,z,x,.021+h)(0,0,0),[(x,1.45),(x*1.15,1.31)],'mentae',.007,.003) for x in(-.09,-.055,-.02,.02,.055,.09)]
    for i,(dz,a,b,rr,inc) in enumerate(((0,.118,.104,.026,.050),(.030,.100,.096,.024,.030),(.056,.086,.086,.020,.012))): V,F=tubo([(a*S(t),.010-b*Co(t),1.512+dz-inc*Co(t)) for t in(TAU*j/16 for j in range(16))],rr,6,1); g.poe(V,vira_(V,F),'cinza',{'spine_03':.75,'neck_01':.25},[1.1 if (k+i)%2 else .88 for k in range(len(F))])
    torso(g,ZS-.01,1.295,'metal','ouro2',.030,lb=.018,bico=.0); MT_=lambda x,z,h:no_torso(g,z,x,.034+h)(0,0,0); [traco(g,MT_,[(-.090,z+.055),(0,z),(.090,z+.055)],'ouro2',.014,.006) for z in(1.10,1.16)]; M=no_torso(g,1.255,0,.040); estrela(g,(0,0),losango(.026,.046),M,'marrom',.012); [traco(g,MT_,[(s*.058,1.285),(s*.066,1.19)],'ouro2',.012,.006) for s in(-1,1)]
    for l in 'lr':
        s=1 if l=='l' else -1; r=(.140,.130,.104); o,X,Z,_=ombreira(g,l,3,r,'metal','ouro2',inc=14,desce=.040,lb=.016); WO={'clavicle_'+l:.62,'upperarm_'+l:.38}
        for f,t in((28,-50),(30,0),(28,50),(62,-18),(62,22)): _,q,n=em_ombreira(g,l,o,X,Z,r,f,t,-.004); V,F=tubo([q,q+n*.030,q+n*.046],[.017,.016,.008],6); g.poe(V,vira_(V,F),'marrom',WO,[1.1 if i%2 else .85 for i in range(len(F))])
        manga(g,l,[(.10,.074,0),(.40,.076,.0),(.62,.082,.0),(.72,.070,0),(.96,.104,.010)],'menta',None,forro='mentae',n=14); cano(g,l,'ante',.36,.96,.013,'metal','ouro2',.018,abre=.014,m=3,n=10); a,b=J['lowerarm_'+l],J['hand_'+l]; [volta(g,a+(b-a)*t,b-a,.016,'ouro2',.008,.014,10,{'lowerarm_'+l:1.}) for t in(.56,.76)]
    vest(g,.115,'menta',.20,prega=.018,n=36)
    for s in(-1,1): vest(g,lambda a:.56-.08*sm((s*a-15)/50),'menta',.215,tuple(sorted((s*14,s*84))),8,5,.030,.014,(('mentae',.012),),tom=1.03)
    R,W=vest(g,.105,'cinza',.245,(33,327),30,8,.040,.018,(('ouro',.040),)); beira(g,R,W,'ouro',.030,.007,'ed')
    for s in(-1,1):
        R,W=avental(g,20,.72,'metal','ouro2',.225,.050,.020,.0,s*42,n=4,m=4,z0=ZS); R,W=vest(g,lambda a:.66+.10*(s*a-12)/18,'metal',.225,tuple(sorted((s*12,s*30))),3,5,.062,0,alterna=0); beira(g,R,W,'ouro2',.016,.006); vest(g,.93,'metal',.18,tuple(sorted((s*30,s*112))),7,2,.062,0,(('ouro2',.014),))
    R,W=avental(g,9.5,.52,'marrom','ouro2',.225,.064,.014,.10,z0=ZS); M=M_pano(R,W); [estrela(g,(0,z),losango(.020,.032),M,'metal',.014) for z in(.96,.85,.74,.63,.52)]
    botas(g,'metal',cll='ouro2',bico='ouro2')
    # diadema, halo partido e veu
    for z,h,y in((.176,.030,-.112),(.206,.026,-.110)): T=np.radians(np.linspace(-112,112,17)); P=np.array([c.m((.112*S(t),-.004+(y-.016)*Co(t)*(1 if Co(t)>0 else .5)*1.,z+.014*Co(t)+.022*max(0,Co(t))**8)) for t in T]); V,F=fita(P,[(S(t),-Co(t),.2) for t in T],[(0,0,1)]*17,h*1.15,.011); g.poe(V,F,'metal' if h>.027 else 'ouro',CABE)
    M=no_corpo(g,c.m((0,-.142,.216)),(0,-1,.15),W=CABE); estrela(g,(0,0),[(0,.050),(.050,.030),(.016,-.010),(0,-.050),(-.016,-.010),(-.050,.030)],M,'ouro',.014)
    for s in(-1,1): V,F=tubo([c.m((s*.100,-.030,z)) for z in(.15,.10,.055,.015)],[.008,.014,.010,.002],5); g.poe(V,vira_(V,F),'ouro',CABE)
    ho=c.m((0,.075,.215)); hr=.205; HW=CABE
    for a0,a1 in((-50,76),(104,230)): T=np.radians(np.linspace(a0,a1,12)); V,F=tubo([ho+A(Co(t)*hr,0,S(t)*hr) for t in T],[.008]+[.014]*10+[.012],6); g.poe(V,vira_(V,F),'metal',HW,[1.08 if i%2 else .88 for i in range(len(F))])
    for a in(-38,-14,10,34,58,122,146,170,194,218): d=A(Co(rad(a)),0,S(rad(a))); V,F=tubo([ho+d*(hr+.006),ho+d*(hr+.026),ho+d*(hr+.056)],[.015,.014,.002],5); g.poe(V,vira_(V,F),'marrom',HW,[1.1 if i%2 else .85 for i in range(len(F))])
    for s in(-1,1): V,F=tubo([c.m((s*.095,.030,.190)),ho+A(s*hr*.98,0,-.04)],.008,5); g.poe(V,vira_(V,F),'metal',HW)
    veu(g,c)
    [estrela(g,(0,0),pontas(4,.060,.013),lambda x,z,h,e=e:(J['hand_l']+A(.100+e*h,x,z-.125),{'hand_l':1.}),'brilho',.014,n=(e,0,0)) for e in(-1,1)]
    haste(g,'marrom',.40,.0195,aneis=((.34,1.6,.05),(.02-.16,1.5,.03),(-.46,1.9,.05),(-.58,1.9,.05),(-.92,1.6,.05))); copa(g,.37,h=.14,k=1.25)
    for s in(-1,1): galho(g,[(0,s*.012,.47),(0,s*.070,.515),(0,s*.135,.535),(0,s*.165,.600)],[.020,.020,.016,.004],[.018,.018,.014,.004],'metal',AR,(1,0,0),6); pend3(g,s*.150,.545,.20,'metal','ouro')
    for a0,a1 in((-56,74),(106,236)): aro3(g,.72,.148,.017,'metal',(a0,a1),12)
    pinos(g,.72,.160,.060,'marrom',(-36,-10,16,42,66,114,138,164,190,216),.017); cristal3(g,.625,.845,.046,'brilho'); raios3(g,.715,.100,.045,'aura',n=12,alt=.82,e=.006)
    return g,cor(menta=(176,220,210),mentae=(128,178,170),cinza=(82,76,90),marrom=(88,56,40),veu=(70,62,76),metal=(212,150,48),ouro=(240,186,72),ouro2=(150,98,34),brilho=(255,250,226),aura=(255,214,110)),dict(MT,marrom=.2),dict(brilho=1.,aura=.8)
def veu(g,c):
    """veu que nasce no alto da cabeca e cai pelas costas"""
    J=g.J; SE=[(.196,-.050,.113,.262),(.120,.060,.135,.240),(.06,.158,.148,0),(-.08,.178,.170,0),(-.20,.190,.215,0),(-.34,.205,.25,0),(-.50,.225,.28,0),(-.66,.245,.30,0),(-.80,.260,.32,0)]; n=14; R=[]; W=[]; k0=c.k
    for i,(z,y,w,h) in enumerate(SE):
        L_=[]
        for j in range(n+1):
            a=rad(-90+180*j/n); x=w*S(a)
            if i==0: p=(w*S(a),-.060+.012*Co(a),.150+(.262-.150)*Co(a)**.8)
            elif i==1: p=(w*1.06*S(a),.045+.088*Co(a)**.6,.110+(.266-.110)*Co(a)**.6)
            else: p=(x*(1+.03*(-1)**j),y-.10*(1-Co(a))*(1 if i<5 else .7)+.016*(-1)**j*min(1,i/5),z-(.07*(1-Co(a)) if i>6 else 0))
            L_.append(c.m(p))
        R.append(L_)
    R=np.array(R); V,F=grade(R); zz=(V[:,2]-c.o[2])/k0; h=sm((zz+.04)/.14); u=np.clip((-.04-zz)/.74,0,1); b=sm((u-.28)*3); d=sm((u-.60)*3); g.poe(V,F,'veu',{'head':h,'capa1':(1-h)*(1-b),'capa2':(1-h)*b*(1-d),'capa3':(1-h)*b*d},[1.08 if j%2 else .90 for i in range(len(SE)-1) for j in range(n)])
def _pele(f):
    def q(): g,co,me,br=f(); return g,co,me,{**dict(pele=.26,pele2=.2,brancoo=.4,iris=.35,bochecha=.26,labio=.2,sobra=.15),**br}
    q.__doc__=f.__doc__; return q
SKINS=dict(aur0=aur0,aur=aur,aus=aus,auc=auc,aui=aui,aub=aub,auk=auk,auh=auh,aum=aum)
SKINS={k:_pele(f) for k,f in SKINS.items()}
