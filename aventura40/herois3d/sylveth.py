"""Sylveth, maga do gelo, elfa lunar: pele lilas clara, cabelo de prata comprido (risca do lado esquerdo dela), cajado na direita. python3 heroi.py sylveth [syl0 syl sylg sylp sylc sylo sylh]
 Todo pano abaixo da cintura sai de vest(): o peso so depende do angulo e da altura (peso_pano); anim_sylveth.py abre a saia quadro a quadro para a perna nao furar."""
import lunara as N
from lunara import *
from kazhra import estrela as estr
import kazhra as K
RACA=dict(ELFA,bus=.72,cab=1.13,om=-.006,qd=.020,mao=1.05,pe=.98,per=1.13,m=.76,cin=.83,pes=.76)
PELE=dict(pele=(226,192,238),pele2=(182,138,206),labio=(206,92,128),risco=(104,52,98),iris=(226,255,255),cilio=(44,34,72),sobr=(70,128,196),estrelinha=(112,116,226),cabelo=(200,216,255),mecha=(166,186,246),topo2=(180,199,252),topo3=(160,194,250),azulc=(116,176,246),fundo=(104,124,204),
 prata=(206,208,228),prata2=(150,156,190),gelo=(112,190,248),gelo2=(190,230,255),luz=(150,226,255),linho=(232,228,244),sola=(48,44,62))
MT=dict(prata=.55,prata2=.5,metal=.8); BR=dict(iris=.95,luz=.7)
J=juntas(RACA); ZS=1.145; ZP=-1.15; Z3=J['spine_03'][2]; ZN=J['neck_01'][2]; W1={'spine_03':1.}; PV_={'pelvis':1.}
_friso=friso
def tuboo(g,P,r,cl,W,n=6,tom=None):
    V,F=tubo(P,r,n); F=vira_(V,F); t=tom if tom is not None else [1.06 if i%2 else .92 for i in range(len(F))]; g.poe(V,F,cl,W,[t[i%len(t)] for i in range(len(F))] if isinstance(t,list) else t)
def friso(g,P,c,cl,larg=.016,W=None,fecha=0,**k):
    """o da caixa comum, aceitando peso por ponto tambem no anel fechado"""
    W={q:(np.r_[v,v[:4]] if fecha and np.ndim(v) else v) for q,v in W.items()} if isinstance(W,dict) else W; _friso(g,P,c,cl,larg,W,fecha,**k)
_beira=beira
def beira(g,*a,**k):
    """a da base; os vertices comecam pelo meio da barra (solta.py le o osso do primeiro)"""
    poe=type(g).poe
    def p(V,F,cl,W=None,*q,**w): n=len(V); h=n//8*4; return poe(g,np.roll(V,-h,0),[tuple((i-h)%n for i in f) for f in F],cl,{b:np.roll(v,-h) for b,v in W.items()},*q,**w)
    g.poe=p
    try: _beira(g,*a,**k)
    finally: del g.poe
TT=lambda i,j,a=1.05,b=.93:a if (i+j)%2 else b
class GS(GL):
    """cabelo e rosto nao levam a sombra pintada forte"""
    def sombra(s,n=40,**k): super().sombra(n,**k); m=np.array([c in('cabelo','mecha','topo2','topo3','azulc','pele') for c in s.C]); s.T=np.where(m,np.maximum(s.T,.80),s.T); b=np.array([c in('branco','branco2','pelo','pelo2','creme','pena','pena2','lilas','lilasC','lilas2') for c in s.C]); s.T=np.where(b,np.maximum(s.T,.84),s.T)
def cor(**k): return dict(BASE,**{**PELE,**k})
def corpo_s(cortes,classe):
    """classe(x,y,z,p): p = A antebraco, B braco, T tronco, P perna"""
    g=GS(RACA,cache='syl',cortes=cortes); mb=lambda x,z:'A' if abs(x)>J['lowerarm_l'][0] and z>1.3 else 'B' if abs(x)>J['upperarm_l'][0]-.03 and z>1.42 else 'T' if z>J['pelvis'][2]-.02 else 'P'
    g.nu(lambda C:['' if z<.125 else 'pele' if z>ZN-.02 and abs(x)<.085 else classe(x,y,z,mb(x,z)) for x,y,z in C]); return g
# ================================================= rosto: calmo e frio (palpebra de cima reta, queixo fino, sobrancelha azul quase reta)
def olhos(c):
    C0=[(-.0200,-.0040),(-.0150,.0038),(-.0030,.0066),(.0100,.0072),(.0225,.0062),(.0150,-.0038),(.0020,-.0070),(-.0110,-.0066)]
    for s in(-1,1):
        f=lambda k,kz,o,dz=0.,m=.004:[c.sup((.0335+x*k)*s,.1030+z*kz+dz,o) for x,z in C0]+[c.sup(.0335*s,.1030+dz,o+m)]
        F=[(i,(i+1)%8,8) for i in range(8)]; F=F if s>0 else [q[::-1] for q in F]; c.poe(f(1.16,1.38,.0012,.0008,.001),F,'cilio'); c.poe(f(1.,1.,.0042,0.,.0028),F,'iris')
        V,G=grade([[c.sup((.0335+x*1.10)*s,.1030+z*1.02+dz,o) for x,z in((-.0205,-.0020),(-.0150,.0046),(-.0030,.0076),(.0100,.0084),(.0262,.0098))] for dz,o in((-.0010,.0062),(.0040,.0034))]); c.poe(V,G if s<0 else [q[::-1] for q in G],'cilio')
def boca(c):
    f=c.sup; U=[(-.0200,.0468),(-.0065,.0512),(0,.0492),(.0065,.0512),(.0200,.0468)]; M=[(-.0205,.0462),(-.008,.0440),(0,.0434),(.008,.0440),(.0205,.0462)]; D=[(-.0185,.0450),(-.0085,.0345),(0,.0332),(.0085,.0345),(.0185,.0450)]
    for a,b,t,oa,ob in((U,M,.90,.0005,.0045),(M,D,1.14,.0050,.0005)): V,F=grade([[f(*p,oa) for p in a],[f(*p,ob) for p in b]]); c.poe(V,F,'labio',t)
    V,F=grade([[f(x,z+.0009,.0056) for x,z in M],[f(x,z-.0009,.0056) for x,z in M]]); c.poe(V,F,'risco')
def rosto(g,brinco=1):
    c=Cara(g,'elfo',1,larg=.95,queixo=.80,nariz=.74); c.pele(labio=None); olhos(c); boca(c); c.orelhas(comp=.21,abre=.175,sobe=.066)
    for s in(-1,1):
        P=[c.sup(x*s,z,.003) for x,z in((.0130,.1310),(.030,.1352),(.050,.1352))]+[A(.074*s,-.066,.1370)]; P=curva(np.array(P),2)[0]; n=len(P); w=np.interp(np.linspace(0,1,n),[0,.3,.7,1],[.0042,.0056,.0048,.0012]); V=np.vstack([np.stack([p+Z_*a,p+A(0,-.004,0),p-Z_*a]) for p,a in zip(P,w)]); F=[(i*3+j,i*3+j+1,i*3+j+4,i*3+j+3) for i in range(n-1) for j in(0,1)]; c.poe(V,F if s<0 else [f[::-1] for f in F],'sobr')
        # estrelas no rosto
        for x,z,r in(((.050,.0820,.0080),(.0385,.0770,.0045),(.0590,.0905,.0042),(.0560,.0720,.0040)) if s<0 else ((.052,.0815,.0052),(.0425,.0790,.0038),(.0590,.0890,.0036))): P=[c.sup((x+a)*s,z+b,.0016) for a,b in estr(r,r*.42)]+[c.sup(x*s,z,.0024)]; F=[(i,(i+1)%8,8) for i in range(8)]; c.poe(P,F if s>0 else [q[::-1] for q in F],'estrelinha')
        if brinco: q=c.m((.0755*s,-.004,.052)); tuboo(g,[q,q-Z_*.020],[.0045,.0045],'prata',CABE,4); tuboo(g,[q-Z_*.016,q-Z_*.032,q-Z_*.046,q-Z_*.078],[.006,.011,.0095,.002],'gelo',CABE,5)
    return c
# ================================================= cabelo
PF=(.50,1.,1.08,1.,1.,.85,.28); COST=lambda P:N._desce(P,'costas')
def calota(c): c.calota('mecha',lambda C:(C[:,2]>.162+.30*np.maximum(0,-C[:,1]-.03)-.30*np.maximum(0,np.abs(C[:,0])-.030))|((C[:,1]>.030)&(C[:,2]>.045))|((C[:,1]>-.028)&(C[:,2]>.112)),.006,.80)
def onda(P,amp=.010,fase=0.,voltas=1.5,n=None,ini=.10):
    """mecha ondulada: a linha serpenteia para os lados, rente a cabeca"""
    P=np.asarray(P,float); Q,_=curva(P,6); n=n or len(P)*2; Q=Q[np.linspace(0,len(Q)-1,n).round().astype(int)]; t=np.linspace(0,1,n); d=np.gradient(Q,axis=0); L=np.cross(d,Q-A(0,.01,.09)); L/=np.maximum(np.linalg.norm(L,axis=1,keepdims=True),1e-9); return Q+L*(amp*np.sin(TAU*voltas*t+fase)*sm(t/ini)*(1-.25*t))[:,None]
def mecha_(c,P,w,e,cl,amp=.010,fase=0.,voltas=1.4,n=None,pf=(.45,1.,1.1,.95,1.08,.85,.35),W=None,t=1.05): Q=onda(P,amp,fase,voltas); c.fio(Q,w,e,cl,n=n or len(P)*2+1,perfil=pf,W=W,topo=t)
def moldura(c,off=.05,comp=1.,dir_=1):
    """topete ondulado: nasce na risca (lado esquerdo dela); mechas de comprimentos diferentes que se cruzam, a mais clara por cima da testa"""
    R=.030; f=lambda P,w,e,cl,a=.010,fs=0.,v=1.4,**k:mecha_(c,P,w,e,cl,a,fs,v,**k)
    P=N._tras(c,[(R,-.072,.216),(R-.024,-.112,.244),(-.038,-.118,.224),(-.082,-.092,.172),(-.096,-.062,.112),(-.116,-.044,.052),(-.096,-.040,-.005),(-.122,.02,-.060),(-.108,.05,-.130)],off); f(P if dir_ else P[:6],.029,.024,'cabelo',.007,.6,2. if dir_ else 1.2,n=17 if dir_ else 12,pf=(.40,.95,1.1,1.,1.08,.85,.3),W=COST(P))
    f([(R-.004,-.060,.232),(R-.030,-.096,.264),(-.058,-.094,.240),(-.094,-.062,.186),(-.112,-.030,.120),(-.110,.0,.060)],.021,.026,'topo2',.011,2.4)
    f([(R-.010,-.034,.246),(R-.046,-.064,.276),(-.078,-.056,.236),(-.112,-.018,.168),(-.120,.016,.095)],.030,.026,'cabelo',.013,.2); f([(-.030,-.086,.264),(-.070,-.082,.228),(-.100,-.050,.166),(-.118,-.020,.110)],.012,.030,'topo3',.010,1.2)
    f([(R,-.072,.214),(.054,-.098,.198),(.082,-.072,.158),(.092,-.034,.122),(.104,.010,.092),(.102,.045,.05)],.021,.020,'cabelo',.008,3.4); f([(R+.004,-.050,.234),(.066,-.070,.228),(.098,-.034,.178),(.104,.016,.126),(.110,.048,.075)],.028,.023,'topo2',.012,.8)
    f([(R-.004,-.012,.254),(.056,-.018,.268),(.094,.014,.214),(.108,.046,.140)],.030,.027,'cabelo',.014,2.8); f([(.020,.010,.258),(.052,.034,.262),(.078,.070,.205),(.096,.082,.120)],.026,.024,'topo2',.014,.4)
    f([(.018,-.020,.256),(-.034,-.020,.278),(-.080,.008,.226),(-.106,.040,.140)],.030,.026,'topo2',.014,1.8); f([(.014,.008,.258),(-.022,.036,.272),(-.060,.070,.212),(-.086,.086,.120)],.029,.026,'cabelo',.014,3.9); f([(.006,-.040,.268),(-.010,.014,.282),(.010,.066,.256),(-.008,.108,.190)],.024,.022,'cabelo',.013,1.,1.2)
def solto(c,off=.05,comp=1.,vol=1.,cheio=1,topo=1):
    """ondas largas ate o quadril"""
    f=lambda P,w,cl,n=None:c.fio(P,w,.030,cl,n=n or len(P)*2-2,perfil=(.5,1.,1.06,1.,1.,.92,.50),W=COST(P),topo=1.06)
    z_=lambda z:.06+(z-.06)*comp if z<.06 else z
    for s in(-1,1):
        L=(([(.050,.030,.250),(.110,.066,.160),(.118,.084,.060),(.104,.10,-.040),(.150*vol,.11,-.140),(.122*vol,.12,-.240),(.168*vol,.13,-.350),(.140*vol,.14,-.450),(.170*vol,.16,-.520)],.046,'cabelo'),([(.022,.056,.254),(.060,.118,.170),(.066,.128,.060),(.082,.13,-.060),(.052,.14,-.190),(.092,.15,-.320),(.056,.15,-.450),(.084,.17,-.585)],.050,'mecha'),
           ([(.080,.020,.170),(.120,.040,.090),(.132,.056,.020),(.120,.07,-.040),(.184*vol,.085,-.110),(.160*vol,.10,-.190),(.212*vol,.11,-.270),(.184*vol,.12,-.345)],.034,'azulc' if s<0 else 'mecha'),([(.070,.060,.120),(.098,.080,.030),(.112,.09,-.060),(.150*vol,.10,-.160),(.190*vol,.11,-.250),(.165*vol,.12,-.350),(.205*vol,.13,-.430)],.036,'fundo'))
        for i,(P,w,cl) in enumerate(L[:4 if cheio else 2]): P=N._tras(c,[(x*s,y,z_(z)) for x,y,z in P],off-(.016 if cl=='fundo' else 0)); P=onda(P,.012,1.7*i+s,2.2,len(P)*2-1,.05); f(P,w,{'mecha':'topo2'}.get(cl,cl) if i==1 else cl,len(P))
    P=N._tras(c,[(.0,.050,.252),(-.006,.126,.165),(.012,.138,.040),(-.014,.14,-.080),(.016,.14,-.220),(-.014,.15,z_(-.370)),(.012,.16,z_(-.520)),(-.004,.18,z_(-.650))],off+.012); P=onda(P,.014,.5,2.4,15,.05); f(P,.050,'cabelo',15)
    for x in(-.10,-.035,.035,.10): P=N._tras(c,[(x*.8,.088,.10),(x,.105,-.02),(x*1.1,.11,-.18),(x*1.05,.12,z_(-.36)),(x*1.25,.13,z_(-.47))],off-.020); c.fio(P,.050,.018,'fundo',n=9,perfil=(.8,1.,1.,.9,.45),W=COST(P),topo=1.)
def cabelo(c,off=.05,**k): calota(c); moldura(c,off); solto(c,off,**k)
# ================================================= pano abaixo da cintura
def peso_pano(V):
    """so depende do angulo em volta do quadril e da altura"""
    V=np.asarray(V,float); z=V[:,2]; a=np.arctan2(V[:,0],-(V[:,1]-.010)); s,c=np.sin(a),np.cos(a); e=sm((1.095-z)/.28); le=sm(.5+s*1.05); cx=(.52+.28*np.clip(c,0,1))*e; k=.74*sm((.68-z)/.32); W={'pelvis':1-e}
    for l,q in(('l',le),('r',1-le)): W['thigh_'+l]=cx*q*(1-k); W['calf_'+l]=cx*q*k
    m=e-cx
    for b,q in(('saiaF',np.clip(c,0,1)**2),('saiaT',np.clip(-c,0,1)**2),('saiaE',np.clip(s,0,1)**2),('saiaD',np.clip(-s,0,1)**2)): W[b]=m*q
    return W
def raio_saia(z,abre,z0=ZS,zb=.12): return abre*np.clip((z0-z)/(z0-zb),0,1.1)
def vest(g,zf,cl,abre=.19,ang=(0,360),n=32,m=8,off=.016,prega=.012,barra=(),z0=ZS,tom=1.,alterna=1,oval=.94,lados=None,ll=.02):
    """pano em aneis. zf = altura da barra (numero ou funcao do angulo; 0 frente, + esquerda dela); ang = (a0,a1) ou ((a0,a1) em cima,(a0,a1) embaixo); barra = ((classe,largura),...) de baixo para cima; lados = classe do friso nas bordas abertas"""
    top=ang[0] if isinstance(ang[0],tuple) else ang; bot=ang[1] if isinstance(ang[0],tuple) else ang; fe=bot[1]-bot[0]>=359.9; cz=centro(g,z0); zq=J['pelvis'][2]-.055; cq=centro(g,zq); lb=sum(b for _,b in barra); nc=n if fe else n+1; zf=zf if callable(zf) else (lambda a,v=zf:v); H=np.array([zf(bot[0]+(bot[1]-bot[0])*j/n) for j in range(nc)]); R=[]
    def linha(Z,u):
        T=[(top[0]+(bot[0]-top[0])*u)*(1-j/n)+(top[1]+(bot[1]-top[1])*u)*j/n for j in range(nc)]; D=np.array([(S(rad(a)),-Co(rad(a))*oval,0) for a in T]); r0=np.linalg.norm(g.c.raio(cz,D,off)-cz,axis=1); r1=np.maximum(np.linalg.norm(g.c.raio(cq,D,off+.012)-cq,axis=1),r0); b=np.clip((z0-Z)/(z0-zq),0,1); r=r0+(r1-r0)*sm(b)+raio_saia(Z,abre)+prega*np.where(np.arange(nc)%2,1.,-1.)*min(1,u*1.8)
        return np.array([(cz[0]+d[0]*q,cz[1]+d[1]*q,z) for d,q,z in zip(D,r,Z)])
    for i in range(m+1): u=i/m; R.append(linha(z0+(H+lb-z0)*u,u))
    acc=lb
    for b,w in barra[::-1]: acc-=w; R.append(linha(H+acc,1.))
    R=np.array(R); nl=len(R); V,F=grade(R,fe); nq=n; f=F[nq//2]; c0=V[list(f)].mean(0)*A(1,1,0); F=F if np.cross(V[f[1]]-V[f[0]],V[f[2]]-V[f[0]])@c0>0 else [x[::-1] for x in F]; cs=[]; to=[]
    for i in range(nl-1):
        for j in range(nq): cs.append(barra[::-1][i-m][0] if i>=m else cl(bot[0]+(bot[1]-bot[0])*(j+.5)/n,(i+.5)/m,j) if callable(cl) else cl); to.append(tom*((1.06 if j%2 else .92) if alterna else TT(i,j,1.03,.96))*(1.03-.07*min(1,i/m)))
    W=peso_pano(V); g.poe(V,F,cs,W,to)
    if lados: beira(g,R,W,lados,ll,.006,'bed')
    return R,W
def tira(g,la,zf,cl,barra='prata',abre=.19,off=.034,lb=.020,ponta=0.,an=0.,n=4,m=7,z0=ZS-.03,prega=0.,cima=None,tom=1.):
    """pano que pende do cinto por cima da saia; la = meia largura em graus embaixo (cima = em cima); ponta = bico"""
    ci=cima or la; return vest(g,lambda a:zf-ponta*(1-abs(a-an)/la),cl,abre,((an-ci,an+ci),(an-la,an+la)),n,m,off,prega,z0=z0,alterna=0,lados=barra,ll=lb,tom=tom)
def bico(g,a0,a1,z0_,z1_,cl,barra='prata',**k):
    """pano enviesado: barra vai de z0_ (em a0) a z1_ (em a1)"""
    return vest(g,lambda a:z0_+(z1_-z0_)*(a-a0)/(a1-a0),cl,ang=(a0,a1),lados=barra,**k)
def flocoP(P,g,u,v,r,cl,h=.006):
    """floco de neve bordado num Pano: tres riscos cruzados com farpas"""
    lg=max(.0065,r*.15)
    for i in range(6):
        a=math.pi*i/3; d=A(S(a),Co(a)); n_=A(-d[1],d[0]); P.linha(g,u,v,[tuple(d*r*.04),tuple(d*r*.55),tuple(d*r)],cl,lg,0,h)
        for q,L in((.50,.34),): [P.linha(g,u,v,[tuple(d*r*q),tuple(d*r*(q+L*.72)+n_*e*r*L)],cl,lg*.85,0,h*.8) for e in(-1,1)]
def constela(P,g,u,v,L,cl='estrelaP',r=.014,lg=.005,k=1.,e=1):
    P.linha(g,u,v,[(x*k*e,z*k) for x,z in L],cl,lg,0,.003); [P.forma(g,*P.em(u,v,x*k*e,z*k),estr(r*(1.35 if i%2 else 1.),r*.42),cl,.006) for i,(x,z) in enumerate(L)]
# ================================================= tronco, mangas, ombros, cinto
def gola_(g,cl,barra='prata',alt_=.075,abre=24): gola(g,cl,barra,alt_,abre)
def capinha(g,cl,z0=1.655,comp=.22,rx=(.066,.290),ry=(.062,.20),n=24,bicos=.014,lb=.022,fr=.02,tom=1.,y=.016,m=6,corte=0,pot=1.9,off=.030,lado=.62,barra=None):
    """pano que cobre os ombros; corte = abertura em graus na frente; lado = quanto desce no lado"""
    R=[]; Tt=np.linspace(corte,360-corte,n+1); Tt=Tt if corte else Tt[:-1]; nc=len(Tt); ant=None; zt=ZN-.02
    for i in range(m+1):
        u=i/m; q=[]
        for j,a in enumerate(Tt):
            sa,ca=S(rad(a)),Co(rad(a)); z=z0-comp*u**(pot*(1+.75*sa**2))*(1-(1-lado)*sa**2)-fr*max(0,ca)*(.3+u)+bicos*(j%2)*u*u; x=(rx[0]+(rx[1]-rx[0])*u**.62)*sa; yy=(ry[0]+(ry[1]-ry[0])*u**.8)
            cy=centro(g,z)[1]; zz=min(z,zt); pr=g.c.raio(A(np.clip(x,-.13,.13),cy,zz),(0,-1 if ca>0 else 1,0),off)[0][1] if abs(ca)>.12 else cy; yb=max(abs(pr-y),.05) if zz<zt+.005 else .05; q.append((x*(1+.02*(-1)**j*u),y-(1 if ca>0 else -1)*max(yy*abs(ca),yb*min(1,abs(ca)*1.9)*min(1,u*3))*(1+.03*(-1)**j*u),z))
        q=np.array(q)
        if ant is not None: q[:,1]=np.where(q[:,1]<y,np.minimum(q[:,1],ant[:,1]),np.maximum(q[:,1],ant[:,1]))
        ant=q; R.append(q)
    R=np.array(R); V,F=grade(R,0 if corte else 1); q=nc-1 if corte else nc; x=np.abs(V[:,0]); k=sm((x-.12)/.13); e=V[:,0]>0; W={'spine_03':1-k*.72,'clavicle_l':k*.50*e,'clavicle_r':k*.50*~e,'upperarm_l':k*.22*e,'upperarm_r':k*.22*~e}; f=F[q*2]; F=F if np.cross(V[f[1]]-V[f[0]],V[f[2]]-V[f[0]])[2]>0 else [t[::-1] for t in F]; cs=cl if isinstance(cl,str) else [cl(i,j) for i in range(m) for j in range(q)]; g.poe(V,F,cs,W,[tom*(1.05 if j%2 else .93) for i in range(m) for j in range(q)])
    if barra: beira(g,R,W,barra,lb,.007) if corte else friso(g,R[-1],(0,0,z0-.1),barra,lb,{k_:np.repeat(v[-nc:],4) for k_,v in W.items()},1)
    return R,W
def manga_(g,l,E,cl,barra=None,lb=.018,n=12,tom=1.,forro=None):
    """manga em aneis: E = [(0..1 braco, 1..2 antebraco, raio, quanto pende)]"""
    s=1 if l=='l' else -1; a,b,h=J['upperarm_'+l],J['lowerarm_'+l],J['hand_'+l]; pos=lambda t:a+(b-a)*t if t<=1 else b+(h-b)*(t-1); R=[]
    for i,(t,r,pe) in enumerate(E): c=pos(t); R.append([c+A(s*pe*.18*max(0,S(w))**1.5,r*S(w)+pe*max(0,S(w))**1.7,r*Co(w)*(1-.25*min(1,pe*6)*max(0,S(w))))+A(0,0,.004*(-1)**k*(i>1)) for k,w in enumerate(TAU*k/n for k in range(n))])
    R=np.array(R); V,F=grade(R,1); F=vira_(V,F+[tuple(range(n))[::-1],tuple((len(E)-1)*n+k for k in range(n))])[:len(F)]; x=np.repeat([e[0] for e in E],n); k=sm((x-.86)/.28); c0=sm((.22-x)/.3)*.6; W={'clavicle_'+l:c0*(1-k),'upperarm_'+l:(1-c0)*(1-k),'lowerarm_'+l:k}; g.poe(V,F,cl,W,[tom*(1.05 if (i//n+i)%2 else .94) for i in range(len(F))])
    if forro: I=R[-1].mean(0)+(R[-1]-R[-1].mean(0))*.92; V,F=grade([I,R[-2].mean(0)+(R[-2]-R[-2].mean(0))*.8],1); g.poe(V,F,forro,{k_:np.r_[v[-n:],v[-n:]] for k_,v in W.items()},.8)
    if barra: friso(g,R[-1],R[-1].mean(0),barra,lb,{k_:np.repeat(v[-n:],4) for k_,v in W.items()},1,h=.007)
    return R,W
def cristalo(g,o,d,L,r,cl='gelo',W=AR,n=5,base=.55):
    """lasca de gelo: nasce em o, engrossa e termina em ponta"""
    o=A(*o); d=un(d); tuboo(g,[o,o+d*L*.38,o+d*L*.72,o+d*L],[r*base,r,r*.72,r*.05],cl,W,n,[(1.16,.84,1.04,.92,1.10)[(i%n)%5]*(1.05 if i//n==1 else .97) for i in range(3*n+2)])
def floco3(g,o,r,cl='gelo',cl2='gelo2',W=AR,N_=Y_,U=Z_,esp=.011):
    """floco de neve macico; plano perpendicular a N_"""
    o=A(*o); N_=un(N_); U=un(A(*U)-N_*(A(*U)@N_)); X=np.cross(U,N_)
    for i in range(6):
        a=math.pi*i/3; d=X*S(a)+U*Co(a); t=X*Co(a)-U*S(a); tuboo(g,[o+d*r*.08,o+d*r*.52,o+d*r*.80,o+d*r],[esp*.8,esp,esp*1.35,.002],cl if i%2 else cl2,W,4)
        for q,L in((.36,.26),(.62,.24)): [tuboo(g,[o+d*r*q,o+d*r*(q+L*.45)+t*e*r*L*.75,o+d*r*(q+L*.66)+t*e*r*L*1.1],[esp*.55,esp*.95,.002],cl2 if i%2 else cl,W,4) for e in(-1,1)]
    tuboo(g,[o-N_*esp*1.9,o,o+N_*esp*1.9],[.002,r*.17,.002],'luz',W,6)
def gem(g,o,n,w,h,cl='gelo',mb='prata',W=None,e=.014): N.gema3(g,o,n,w,h,cl,mb,W,e)
def na_cintura(g,z,ang=0,off=.05): d=A(S(rad(ang)),-Co(rad(ang)),0); return g.c.raio(centro(g,z),d,off)[0],d
def luas(g,o,n,r,cl,W,g0=0.,h=.012): chapa_lua(g,o,n,Z_,r,cl,W,h,g0)
def botas_(g,l,zb,cl,bico=None,lam=(),cll='prata',sola='sola',off=.013): s=1 if l=='l' else -1; g.casca(lambda C:(C[:,2]<zb)&(C[:,2]>.115)&(C[:,0]*s>0),off,cl); sapato_(g,l,cl,bico,sola,lam,cll); salto(g,l,sola); a,b=J['calf_'+l],J['foot_'+l]; return a,b,(a[2]-zb)/(a[2]-b[2])
def capa_(g,cl,comp,w0=.20,w1=.46,barra='prata',forro=None,lb=.030,**k):
    n=[0]; poe=type(g).poe
    def p(*q,**w): n[0]+=1; return None if n[0]==2 else poe(g,*q,**w)   # sem forro: o motor desenha os dois lados e o forro furava o pano
    g.poe=p
    try: R,W=capa(g,cl,comp,w0,w1,None,forro=forro,off=k.pop('off',.045),**k)
    finally: del g.poe
    barra and beira(g,R,W,barra,lb,.007); return R,W
# ------------------------------------------------ cajado: pegada na origem, face para +-y
def haste_(g,cl,z0=ZP+.05,z1=.56,r=.0165,aneis=(),an='prata',n=7): cabo(g,z0,z1,r,cl,n=n,m=9); [anel_(g,z,r*k,h,an) for z,k,h in aneis]
def anel_(g,z,r,h,cl='prata'): tuboo(g,[(0,0,z-h),(0,0,z-h*.5),(0,0,z+h*.5),(0,0,z+h)],[r*.7,r,r,r*.7],cl,AR,8)
def espira(g,z0,z1,voltas,cl='prata',r=.0095,R=.023,fase=0.,n=7):
    k=int(voltas*n)+1; T=np.linspace(0,1,k); tuboo(g,[A(Co(fase+t*voltas*TAU)*R,S(fase+t*voltas*TAU)*R,z0+(z1-z0)*t) for t in T],r*np.interp(T,[0,.12,.88,1],[.3,1,1,.3]),cl,AR,4)
def pont(g,z=ZP+.10,cl='gelo',mb='prata',r=.026): anel_(g,z+.02,.030,.022,mb); anel_(g,z-.035,.026,.014,mb); tuboo(g,[(0,0,z-.02),(0,0,z-.055),(0,0,z-.090),(0,0,ZP-.0)],[r*.5,r,r*.85,.002],cl,AR,5); cristalo(g,(0,0,z+.03),Z_,.10,r*.95,cl)
def duas(g,z,w,h,cl='gelo',mb='prata',y=.020): [gem(g,(0,s*y,z),(0,s,0),w,h,cl,mb,AR) for s in(-1,1)]
# ------------------------------------------------ pecas comuns das roupas
def maos(g,cl='pele',cr=None): mao(g,'r','punho',cr or cl); mao(g,'l','aberta',cl)
def peito3(g,L,cl,w=.013,off=.018,esp=.006):
    for pts in L: N.risca(g,pts,cl,w,off,esp)
def calota_perna(z1): return lambda x,y,z,p:z<z1
def no_peito_(g,z,off=.040,x=0.): return noC(g,A(x*.5,0,z),A(x*.5,-.16,0) if x else A(0,-1,0),off)
def estrela_(g,o,n,R,r2,cl,W=None,h=.018,k=4,ry=1.,mb=None,R2=None):
    """estrela facetada com outra, menor, virada por cima"""
    o=A(*o); n=un(n); W=W or pesa(g,o)
    if mb: chapa(g,o,n,Z_,estr(R*1.20,r2*1.6,k,0,ry),mb,h*.5,W)
    chapa(g,o+n*h*.25,n,Z_,estr(R*.66,r2,k,45,1.),cl,h*.6,W); chapa(g,o+n*h*.4,n,Z_,estr(R,r2,k,0,ry),cl,h,W)
def pena3(g,o,d,n,L,w,cl,W,tom=1.,arco=.10): folha(g,o,d,n,L,w,cl,W,arco,tom)
class PanoI(Pano):
    """avesso: borda por dentro"""
    def nor(s,u,v): return -Pano.nor(s,u,v)
def penas_saia(g,filas,cl,z0=ZS,abre=.20,ponta_=None,arco=.04):
    """penas que pendem do cinto: filas = [(a0,a1,n,z de onde sai,comprimento no meio,comprimento na ponta,largura,off)] ; presas com o peso do pano"""
    for a0,a1,n,z,l0,l1,w,off in filas:
        for j,a in enumerate(np.linspace(a0,a1,n)):
            t=abs(a-(a0+a1)/2)/max(1e-6,abs(a1-a0)/2); L=l0+(l1-l0)*t; d=A(S(rad(a)),-Co(rad(a)),0); cz=centro(g,z); zq=J['pelvis'][2]-.055; r_=[np.linalg.norm(g.c.raio(centro(g,q),d,off+o_)[0]-centro(g,q)) for q,o_ in((ZS,0),(zq,.012))]; r_[1]=max(r_); m=5; P=[]
            for i in range(m+1): zz=z-L*i/m; r=r_[0]+(r_[1]-r_[0])*float(sm(np.clip((ZS-zz)/(ZS-zq),0,1))); P.append(A(cz[0],cz[1],0)+d*(r+raio_saia(zz,abre)+.010*(j%2))+A(0,0,zz))
            P=np.array(P[::-1]); x=un(np.cross(Z_,d)); ww=np.array([.45,.85,1.,.92,.62,.04])[::-1]*w; V=np.vstack([np.stack([p-x*q-d*q*.22,p+d*.004,p+x*q-d*q*.22]) for p,q in zip(P,ww)]); F=[(i*3+k,i*3+k+1,i*3+k+4,i*3+k+3) for i in range(m) for k in(0,1)]; f=F[0]; F=F if np.cross(V[f[1]]-V[f[0]],V[f[2]]-V[f[0]])@d>0 else [q[::-1] for q in F]; c=cl if isinstance(cl,str) else cl[j%len(cl)]; g.poe(V,F,c,peso_pano(V),[(1.10,.90)[k]*(1.04,.97)[j%2]*(.83+.04*i) for i in range(m) for k in(0,1)])
def drape(g,a0,a1,z0,sag,larg,cl,off=.075,abre=.285,n=10,tom=1.):
    """pano em barriga preso no cinto dos dois lados do quadril; anda com a saia"""
    zq=J['pelvis'][2]-.055; rb=lambda d:max(np.linalg.norm(g.c.raio(centro(g,q),d,off)[0]-centro(g,q)) for q in(ZS,zq)); R=[]
    for i in range(n+1):
        u=i/n; k=1-abs(2*u-1)**2.3; a=rad(a0+(a1-a0)*(.5+(u-.5)*(1+.06*k))); d=A(S(a),-Co(a),0); w=larg*(.45+.55*k**.6); z=z0-sag*k; r=rb(d); R.append([A(0,centro(g,ZS)[1],0)+d*(r+raio_saia(zz,abre)+h)+Z_*zz for zz,h in((z+w*.5,-.004),(z,.022),(z-w*.5,-.004))])
    V,F=grade(np.array(R)); f=F[len(F)//2]; F=F if np.cross(V[f[1]]-V[f[0]],V[f[2]]-V[f[0]])@(V[f[0]]*A(1,1,0))>0 else [q[::-1] for q in F]; g.poe(V,F,cl,peso_pano(V),[tom*(1.05,.88)[i%2]*(1.03 if (i//2)%2 else .97) for i in range(len(F))])
def coxa_lisa(g,l,z0,z1,cl,off=.010): s=1 if l=='l' else -1; g.casca(lambda C:(C[:,2]<z1)&(C[:,2]>z0)&(C[:,0]*s>0),off,cl)
def boca_bota(g,l,z,cl='prata',bico=.05,larg=.022,off=.020):
    """friso em bico na boca da bota (na frente sobe ou desce)"""
    a,b=(J['thigh_'+l],J['calf_'+l]) if z>J['calf_l'][2] else (J['calf_'+l],J['foot_'+l]); t=(a[2]-z)/(a[2]-b[2]); c=a+(b-a)*t; n=12; P=[]
    for i in range(n): an=TAU*i/n; d=A(S(an),-Co(an),0); dz=bico*max(0,Co(an))**3; P.append(g.c.raio(c+A(0,0,dz),d,off,mx=.25)[0])
    P=np.array(P); w=sm((J['calf_l'][2]+.07-P[:,2])/.14); friso(g,P,c,cl,larg,{'thigh_'+l:np.repeat(1-w,4),'calf_'+l:np.repeat(w,4)},1,h=.008)
def floco_mao(g,r=.085,alt_=.17,extra=0,cl='gelo',cl2='gelo2'):
    """floco de luz que paira sobre a palma esquerda (osso arma_l)"""
    floco3(g,(0,0,alt_),r,cl,cl2,AL,Y_,Z_,.0085)
    if extra:
        for i in range(6): a=math.pi*i/3+math.pi/6; o=A(S(a)*r*1.25,0,alt_+Co(a)*r*1.25); chapa(g,o,(0,-1,0),Z_,losango(.010,.018),cl2,.008,AL); chapa(g,o,(0,1,0),Z_,losango(.010,.018),cl2,.008,AL)
    else:
        for g0 in(20,200): P=[(Co(rad(g0+t))*r*1.45,.0,alt_+S(rad(g0+t))*r*1.10) for t in np.linspace(0,110,8)]; tuboo(g,[A(*p) for p in P],[.001]+[.0055]*5+[.004,.001],cl2,AL,4)
def lua_aco(g,o,r,cl,g0,ab,larg=.36,esp=.020,miolo=None): N.lua3(g,o,r,cl,AR,esp,g0,ab,larg,14)
# ================================================= 1. Astronoma Perdida
def syl0():
    zb=.40; g=corpo_s([alt(ZS),perna(zb),alt(ZN-.005,.16)]+braco(.30),lambda x,y,z,p:'' if p=='T' and z>ZS-.02 and abs(x)<.16 else 'linho' if p in 'TB' and z>ZS else 'calca' if p in 'TP' else 'pele'); maos(g)
    c=rosto(g); cabelo(c,.090)
    N.tronco(g,ZS-.05,ZN-.005,'azul',.013,.19); frente(g,[(0,ZS+.02),(0,Z3-.08),(0,Z3+.06),(0,ZN-.01)],'prata',.030,.018,.006,2); gola_(g,'azul','prata',.080,22)
    # manga arregacada, atadura no antebraco
    for l in 'lr':
        manga_(g,l,[(.0,.066,0),(.25,.080,0),(.60,.086,.01),(.92,.092,.03),(1.12,.098,.045),(1.26,.082,.035),(1.33,.060,.01)],'linho',None,n=10,forro='linho2'); cano(g,l,'ante',.34,.98,.008,'faixaA',None,m=2); [volta(g,J['lowerarm_'+l]+(J['hand_'+l]-J['lowerarm_'+l])*t,X_,.016,'couro',.004,.011,10,{'lowerarm_'+l:1.},inc=i_) for t,i_ in((.50,.010),(.68,-.010),(.86,.008))]
    # capinha desfiada com constelacao
    R,W=capinha(g,lambda i,j:'fiapo' if i==6 else 'manto',z0=1.640,comp=.335,rx=(.070,.285),ry=(.066,.205),n=28,bicos=.030,fr=.045,m=7,off=.034,lado=.66,pot=1.7); P=Pano(np.concatenate([R,R[:,:1]],1),{k:np.concatenate([np.asarray(v).reshape(R.shape[:2]),np.asarray(v).reshape(R.shape[:2])[:,:1]],1) for k,v in W.items()})
    for v,e in((.855,1),(.145,-1),(.60,1)): constela(P,g,.58,v,[(-.085,-.050),(-.030,-.010),(-.055,.045),(.015,.050),(.060,.005),(.030,-.045)],'estrelaP',.019,.006,1.05,e)
    R2=volta(g,(0,.012,1.628),(0,-.28,1),.050,'manto',.020,.020,16,{'spine_03':.7,'neck_01':.3},mx=.11,tom=1.12); q=no_peito_(g,1.575,.070); estrela_(g,q,(0,-1,.15),.052,.015,'prata',{'spine_03':1.},.020)
    # tunica comprida: atras mais longa; aba da frente cruzada
    zf=lambda a:.755-.150*float(sm((abs(((a+180)%360)-180)-95)/50)); vest(g,zf,'azul',abre=.25,ang=(-4,350),n=30,m=6,off=.016,prega=.007,barra=(('prata',.024),),lados=None)
    vest(g,lambda a:.728,'azul',abre=.26,ang=(-42,2),n=5,m=6,off=.024,prega=0,lados='prata',ll=.024,alterna=0)
    # cinto de couro, faixa azul com pontas de franja
    cinto(g,ZS+.050,.046,'couro2',.014,.022); q=noC(g,centro(g,ZS+.050),(0,-1,0),.036); aro_(g,q,(0,-1,0),Z_,[(-.030,.028),(.030,.028),(.030,-.028),(-.030,-.028)],'prata',.012,.010,PV_); chapa(g,q,(0,-1,0),Z_,[(-.005,.022),(.005,.022),(.005,-.022),(-.005,-.022)],'prata',.006,PV_)
    for dz,i_,cl,of in((.008,.014,'faixa',.026),(-.024,-.010,'faixa2',.032)): cinto(g,ZS+dz,.040,cl,.020,of,inc=i_)
    q,_=na_cintura(g,ZS-.010,16,.062); tuboo(g,[q+Z_*.030,q,q-Z_*.034],[.022,.032,.024],'faixa',PV_,6)
    for a0,a1,z1,of in((2,15,.770,.060),(16,31,.610,.056)):
        R,W=vest(g,z1,'faixa',abre=.26,ang=((10,20),(a0,a1)),n=4,m=7,off=of,prega=.003,barra=(('fiapo',.055),),z0=ZS-.02,alterna=0); P=Pano(R,W); P.traco(g,[(.78,.04),(.78,.96)],'estrelaP',.008,.004); [P.forma(g,u,v,estr(r,r*.34),'estrelaP',.005) for u,v,r in((.36,.55,.017),(.50,.40,.013),(.62,.62,.018))]
    for l in 'lr':
        a,b,t=botas_(g,l,zb,'bota',sola='sola',off=.020); cano(g,l,'canela',t-.04,t+.20,.036,'botaC',None,abre=.020,m=2); [volta(g,a+(b-a)*t_,(0,0,1),.040,'bota',.012,.022,10,{'calf_'+l:1.-q,'foot_'+l:q},inc=i_,tom=k_) for t_,i_,k_,q in((.62,.016,1.07,0),(.76,-.014,.92,0),(.90,.010,1.05,.3))]
    # cajado: galho torto com forquilha e cristal
    N.haste(g,ZP,.60,'pau',.0215,.010,3,nos=.20,cl2='pau2')
    for s in(-1,1): N.ramo(g,[(0,0,.55),(s*.028,0,.63),(s*.070,0,.700),(s*.078,0,.775),(s*.050,0,.850)],.026,.008,'pau',5,3); N.ramo(g,[(s*.066,0,.70),(s*.098,0,.745),(s*.108,0,.80)],.013,.004,'pau2',5,2)
    N.cristal(g,(0,0,.775),.033,.095,.095,'gelo',n=6); duas(g,.775,.014,.050,'gelo2','gelo',.018)
    return g,cor(azul=(66,92,142),manto=(92,100,128),fiapo=(196,168,140),linho=(226,212,196),linho2=(150,130,120),faixaA=(150,116,98),couro=(118,82,64),couro2=(92,58,44),faixa=(54,84,188),faixa2=(44,68,160),calca=(50,52,86),bota=(184,154,132),botaC=(206,178,154),sola=(112,84,68),estrelaP=(244,222,186),pau=(196,154,108),pau2=(164,122,80)),MT,BR
# ================================================= 2. Rainha do Inverno
def diadema_(c,cl,larg=.016,z=.196,cai=.030): T=np.radians(np.linspace(-84,84,13)); P=np.array([c.m((.112*S(t),-.120*Co(t)+.012,z-cai*(1-Co(t))+.014*abs(S(t))**2)) for t in T]); N_=np.array([(S(t),-Co(t),.25) for t in T]); V,F=fita(P,N_,[Z_]*13,larg*c.k,.009); c.g.poe(V,F,cl,CABE); return P
def ombro_gelo(g,l,L,cl=('gelo','gelo2'),k=1.):
    """ombreira de lascas de gelo; L = [(theta, phi, comprimento, raio)]"""
    o,X,Zn,Q,nn,W=N.ombro_folhas(g,l,[],'marinho',100,.5,r=(.112,.116,.088)); s=1 if l=='l' else -1
    for i,(t,f,L_,r) in enumerate(L): n=nn(f,t); d=un(n*.45+X*.50+Zn*(1.05 if f<50 else .62)+Y_*S(rad(t))*.30); cristalo(g,Q(f,t,-.020),d,L_*k,r*k,cl[i%2],W,5,.70)
    return o,X,Zn,Q,nn,W
def syl():
    zk=Z3+.035; g=corpo_s([alt(ZS),alt(ZN-.005,.16),perna(.30)]+braco(J['lowerarm_l'][0]+.10),lambda x,y,z,p:'pele' if p=='T' and y<0 and abs(x)<.06 and z>Z3-.03 else '' if p=='T' and z>ZS-.02 and abs(x)<.15 else 'linho' if p in 'TB' else 'pele' if p=='A' else 'meia'); maos(g)
    c=rosto(g); cabelo(c,.085); diadema_(c,'prata'); o=c.m((0,-.122,.206)); chapa_lua(g,o+Z_*.030,(0,-1,.2),Z_,.034*c.k,'prata',CABE,.012,90); gem(g,o+A(0,-.008,-.004),(0,-1,.1),.013,.030,W=CABE)
    vao=lambda C:~((C[:,1]<0)&(np.abs(C[:,0])<.044-.30*np.maximum(0,zk-.02-C[:,2])-.10*np.maximum(0,C[:,2]-zk))&(C[:,2]>zk-.13)&(C[:,2]<zk+.085)); g.casca(lambda C:(C[:,2]<ZN-.005)&(C[:,2]>ZS-.05)&(np.abs(C[:,0])<.19)&vao(C),.013,'azul')
    peito3(g,[[(.0,zk-.105),(.040,zk-.030),(.046,zk+.03),(.030,zk+.085),(.0,zk+.105)],[(.0,ZS+.03),(.022,ZS+.12),(.018,zk-.10)],[(.035,ZS+.02),(.066,ZS+.12),(.052,zk-.09),(.110,zk-.03),(.150,zk+.02)],[(.085,ZS+.02),(.108,ZS+.13),(.120,zk-.09)],[(.046,zk+.045),(.090,zk+.06),(.135,zk+.09)]],'prata',.015,.020)
    gola_(g,'azul','prata',.090,20); q=no_peito_(g,ZN-.030,.055); gem(g,q,(0,-1,.12),.022,.040,W={'spine_03':.8,'neck_01':.2})
    for l in 'lr':
        ombro_gelo(g,l,[(-70,70,.20,.036),(-35,76,.25,.040),(5,78,.25,.042),(45,76,.22,.038),(80,70,.18,.034),(-50,42,.22,.038),(0,40,.27,.044),(45,42,.22,.038),(-15,14,.20,.036),(30,16,.18,.034)])
        manga_(g,l,[(.02,.066,0),(.35,.074,0),(.75,.082,.015),(1.05,.092,.065),(1.30,.102,.145),(1.44,.108,.190)],'branco','prata',.020,12,forro='branco2'); cano(g,l,'ante',.52,.97,.008,'branco',None,m=1)
    # saia branca com filigrana, manto azul por tras, sobressaia e faixa com flocos
    R,W=vest(g,.075,'branco',abre=.235,n=32,m=9,off=.016,prega=.013,barra=(('branco2',.020),)); P=Pano(np.concatenate([R,R[:,:1]],1),{k:np.concatenate([v.reshape(R.shape[:2]),v.reshape(R.shape[:2])[:,:1]],1) for k,v in W.items()})
    for v,e in((.125,1),(.875,-1)):
        P.linha(g,.86,v,[(-.110*e,-.060),(-.03*e,-.035),(.045*e,.040),(.075*e,.140),(.085*e,.260)],'azulc',.015); P.linha(g,.945,v,[(-.090*e,.0),(.10*e,.0)],'azulc',.010)
        for dx,dz,r,g0 in((-.045,-.035,.032,90),(.030,-.015,.040,60),(.075,.085,.034,120)): P.linha(g,.905,v,[(dx*e+x,dz+z) for x,z in N.espiral(r,1.05,9,g0,e)],'azulc',.013)
    vest(g,lambda a:.105,'marinho',abre=.262,ang=((78,282),(52,308)),n=18,m=8,off=.036,prega=.012,lados='prata',ll=.024)
    for s in(-1,1):
        for a0,a1,z0_,z1_,of,cl in((14,88,.98,.60,.034,'azul'),(20,112,1.04,.76,.044,'marinho'),(16,96,1.085,.92,.054,'azul')): bico(g,*((a0,a1,z0_,z1_) if s>0 else (-a1,-a0,z1_,z0_)),cl,'prata',abre=.225,n=7,m=6,off=of,prega=.004,ll=.024)
    R,W=tira(g,9.,.215,'azul','prata',.245,.062,.024,.075,n=6,m=10,z0=ZS-.01,cima=19); P=Pano(R,W)
    P.linha(g,.20,.5,[(-.022,.045),(.022,.0),(-.022,-.045)],'prata',.010); P.linha(g,.20,.5,[(.022,.045),(-.022,.0),(.022,-.045)],'prata',.010); P.traco(g,[(u,.5) for u in np.linspace(.08,.84,7)],'prata',.008,.004)
    for u,r in((.37,.040),(.57,.054),(.775,.070)): flocoP(P,g,u,.5,r,'prata',.008)
    for e in(-1,1): [P.linha(g,u,.5+.24*e,N.espiral(.030,1.0,8,90,e),'prata',.011) for u in(.895,)]
    R,W=capa_(g,'marinho',1.42,.25,.60,'prata','marinho2',.034,m=9,n=12,off=.060,pregas=.020,abraca=1.05)
    Q,I=Pano(R,W),PanoI(R-Y_*.012,W); 
    for e in(-1,1):
        for u,K_ in((.36,1.0),(.58,1.1),(.80,1.2)):
            for q_ in(Q,I): constela(q_,g,u,.5+.355*e,[(-.030,.085),(.030,.045),(-.020,.0),(.035,-.050),(-.010,-.095)],'branco',.018,.006,K_,e)
    cinto(g,ZS+.022,.020,'prata',.014,.022); cinto(g,ZS-.008,.040,'azul',.014,.030); cinto(g,ZS-.036,.020,'prata',.016,.044); q,_=na_cintura(g,ZS-.004,0,.072); estrela_(g,q,(0,-1,0),.075,.018,'gelo',PV_,.028,4,1.15,'prata')
    for l in 'lr': botas_(g,l,.46,'pratab',bico='pratab',lam=LAM,cll='prata')
    # cajado: lua crescente de prata com floco de gelo
    haste_(g,'prata',ZP+.08,.50,.0155,((-.02,1.5,.016),(-.22,1.5,.020),(-.30,1.4,.014),(-.92,1.7,.026),(-.98,1.5,.016))); espira(g,-.72,.42,3.2,'prata',.0115,.021); pont(g)
    for s in(-1,1): N.ramo(g,[(0,0,.42),(s*.030,0,.475),(s*.082,0,.500),(s*.100,0,.560)],.016,.004,'prata',5,2); N.ramo(g,[(s*.082,0,.500),(s*.060,0,.545),(s*.030,0,.600)],.012,.010,'prata',5,2)
    duas(g,.505,.018,.046,y=.016); lua_aco(g,(.025,0,.770),.215,'prata',48,255,.34,.026); lua_aco(g,(.025,0,.770),.198,'azulp',48,215,.20,.031); duas(g,.590,.028,.062,y=.030); floco3(g,(.045,0,.800),.135,esp=.0125)
    return g,cor(azul=(42,58,128),marinho=(32,44,102),marinho2=(38,50,112),branco=(238,234,248),branco2=(206,202,230),linho=(232,228,244),azulp=(84,100,164),pratab=(200,200,218),meia=(226,220,240)),MT,BR
# ================================================= 3. Sacerdotisa da Lua Antiga
def volutas(g,o,n,up,r,cl,W,e=1,larg=.013): risco3(g,o,n,up,N.espiral(r,1.15,10,90,e),cl,larg,.010,W)
def sylg():
    zk=Z3+.030; g=corpo_s([alt(ZS),alt(zk-.015,.19),perna(.66)]+braco(J['lowerarm_l'][0]+.04),lambda x,y,z,p:'pele' if not(p in 'TP' and z<ZS+.005 and z>J['pelvis'][2]-.055) else 'azula'); maos(g)
    c=rosto(g); cabelo(c,.060)
    # corpete: bojos de prata, tiras azuis e prata
    g.casca(lambda C:(C[:,2]<zk+.018-.10*np.abs(C[:,0])*(C[:,1]>0))&(C[:,2]>ZS-.05)&(np.abs(C[:,0])<.19),.012,lambda c_:'prata' if c_[2]>zk-.085 and c_[1]<-.02 else 'azula' if int((math.atan2(c_[0],-c_[1])+9)*5)%2 else 'azulg')
    peito3(g,[[(.0,zk-.070),(.040,zk-.100),(.100,zk-.085),(.150,zk-.030)],[(.0,zk-.035),(.030,zk+.018),(.085,zk+.036),(.150,zk+.015)],[(.0,zk-.10),(.042,ZS+.10),(.030,ZS+.02)],[(.060,zk-.10),(.082,ZS+.10),(.066,ZS+.02)]],'prata2',.016,.020,.008)
    for s in(-1,1): q=no_peito_(g,zk-.030,.026,s*.085); volutas(g,q,(s*.35,-1,.1),Z_,.030,'prata2',{'spine_03':1.},s)
    gem(g,no_peito_(g,zk-.060,.035),(0,-1,0),.016,.030); gem(g,no_peito_(g,ZS+.125,.030),(0,-1,0),.010,.024)
    gola_(g,'prata','prata2',.085,16); q=no_peito_(g,ZN-.020,.050); N.joia3(g,q,(0,-1,.12),.024,.034,'gelo','prata',{'spine_03':.8,'neck_01':.2},.018); peito3(g,[[(.030,ZN-.045),(.060,zk+.09),(.095,zk+.045)]],'prata',.014,.016)
    for l in 'lr':
        s=1 if l=='l' else -1; o,X,Zn,Q,nn,W=N.ombro_folhas(g,l,[(94,7,.300,.036,('lilas','lilas2'),None),(84,6,.240,.036,('lilasC','lilas'),None)],None,92,.95,r=(.124,.124,.098)); casco(g,o,(X,Y_,Zn),(.146,.146,.120),None,'prata','prata2',(-112,112),(0,84),10,4,.010,.026,1.,.10,W=W)
        casco(g,o+X*.004,(X,Y_,Zn),(.150,.150,.126),None,'azula',None,(-60,60),(44,76),8,2,.004,W=W); p=Q(50,-32,.030); n=nn(50,-32); k=10; chapa(g,p,n,Zn,[(.046*S(TAU*i/k),.046*Co(TAU*i/k)) for i in range(k)],'prata2',.008,W); chapa(g,p+n*.006,n,Zn,[(.036*S(TAU*i/k),.036*Co(TAU*i/k)) for i in range(k)],'gelo',.024,W)
        volutas(g,Q(66,-78,.030),nn(66,-78),Zn,.030,'prata',W,-s); volutas(g,Q(64,30,.030),nn(64,30),Zn,.034,'prata',W,s); friso(g,np.array([Q(f,-10+t,.032) for f,t in((8,-95),(24,-80),(36,-60))]),o,'prata',.022,W,h=.010)
        cano(g,l,'ante',.22,.97,.012,lambda *_:'x','prata2',.016,abre=.012) if 0 else cano(g,l,'ante',.22,.97,.012,'prata','prata2',.016,abre=.012); a,b=J['lowerarm_'+l],J['hand_'+l]
        for e in(-1,1): P=[g.c.raio(a+(b-a)*t,(0,y*e,1),.020,mx=.2)[0] for t,y in((.30,.7),(.48,-.3),(.66,.6),(.86,-.2))]; P=curva(np.array(P),2)[0]; V,F=fita(P,[(0,0,1)]*len(P),np.cross((0,0,1),np.gradient(P,axis=0)),.014,.007); g.poe(V,F,'azulg',{'lowerarm_'+l:1.})
        manga_(g,l,[(.80,.060,0),(.95,.070,.015),(1.10,.078,.045),(1.24,.084,.085)],'branco','prata',.014,12,forro='lilasC')
    # cauda de penas lilas, forro azul; placas nos quadris; fralda
    R,W=vest(g,lambda a:.05+.30*(1-min(1,abs(((a+360)%360)-180)/120*.9)) if 0 else .06,'azulf',abre=.24,ang=((66,294),(60,300)),n=20,m=9,off=.018,prega=.010)
    for k_,(a0,a1,n,z,L0,L1,w,of,cl) in enumerate(((62,298,17,ZS-.02,1.06,1.04,.070,.030,('lilas','lilasC','lilas2')),(56,304,15,ZS-.02,.72,.62,.060,.044,('lilasC','lilas')),(40,320,15,ZS-.02,.42,.34,.046,.056,('lilas','lilas2','lilasC')))): penas_saia(g,[(a0,a1,n,z,L0,L1,w,of)],cl,abre=.275)
    R,W=tira(g,15,.765,'azula','prata',.20,.018,.018,.110,n=6,m=6,z0=ZS-.01,cima=24); P=Pano(R,W); [P.linha(g,.45,.5,[(e*.050,.060),(e*.018,.0),(e*.012,-.090)],'azulg',.012) for e in(-1,1)]
    R,W=vest(g,.98,'azula',abre=.2,ang=(120,240),n=8,m=3,off=.020,prega=0)
    for s in(-1,1):
        for a0,a1,z0_,z1_,of,cl in((20,92,1.020,.900,.064,'azulg'),(14,76,1.075,.985,.074,'prata')): bico(g,*((a0,a1,z0_,z1_) if s>0 else (-a1,-a0,z1_,z0_)),cl,'prata' if cl!='prata' else 'prata2',abre=.19,n=7,m=4,off=of,ll=.026)
        q,d=na_cintura(g,ZS-.085,s*52,.092); volutas(g,q,d,Z_,.036,'prata',PV_,s,.015)
    cinto(g,ZS+.006,.050,'prata',.018,.030); cinto(g,ZS-.022,.018,'prata2',.018,.046); q,_=na_cintura(g,ZS-.030,0,.072); chapa(g,q,(0,-1,0),Z_,[(-.070,.055),(0,.075),(.070,.055),(.045,-.030),(0,-.105),(-.045,-.030)],'prata',.014,PV_); N.joia3(g,q+A(0,-.014,0),(0,-1,0),.024,.036,'gelo','prata2',PV_,.018)
    for s in(-1,1): [drape(g,s*a0,s*a1,ZS-.075,sg,la,'branco',of) for a0,a1,sg,la,of in((36,132,.52,.120,.078),(46,122,.35,.115,.085),(57,111,.18,.100,.092))]
    # botas compridas de prata
    for l in 'lr':
        coxa_lisa(g,l,.115,.68,'prata',.014); botas_(g,l,.30,'prata',bico='prata',lam=LAM,cll='prata2'); boca_bota(g,l,.665,'prata2',.075,.024,.022); W={'calf_'+l:1.}; a,b=J['calf_'+l],J['foot_'+l]
        for z,w,h,W_ in((.615,.030,.060,{'calf_'+l:.55,'thigh_'+l:.45}),(.43,.020,.042,W),(.215,.026,.050,W)): p=g.c.raio(A(a[0],a[1]+(b[1]-a[1])*max(0,(a[2]-z)/(a[2]-b[2])),z),(0,-1,0),.026,mx=.25)[0]; chapa(g,p+Y_*.004,(0,-1,.0),Z_,losango(w*1.9,h*1.5),'prata2',.008,W_); N.joia3(g,p-Y_*.006,(0,-1,0),w*.8,h*.72,'gelo','prata',W_,.018)
        for e in(-1,1): 
            for L in(((.02,.95),(.20,.45),(.42,.75),(.62,.30)),((.30,1.1),(.48,.50),(.66,.95),(.86,.35))): P=curva(np.array([g.c.raio(a+(b-a)*t,(e*x,-1,0),.022,mx=.2)[0] for t,x in L]),2)[0]; Nn=g.c.normal(P); V,F=fita(P,Nn,np.cross(Nn,np.gradient(P,axis=0)),.013,.008); g.poe(V,F,'azulg',W)
    # coroa: diadema, chifres de lua em gelo, galhada clara com correntes
    diadema_(c,'prata2',.034,.200,.020); o=c.m((0,-.126,.222)); N.joia3(g,o,(0,-1,.25),.026,.034,'gelo','prata',CABE,.018); gem(g,o-Z_*.055-Y_*.004,(0,-1,.1),.011,.022,W=CABE); gem(g,o+Z_*.056,(0,-1,.2),.012,.026,W=CABE)
    for s in(-1,1):
        f=lambda *L:[c.m((x*s,y,z)) for x,y,z in L]; Q=curva(np.array(f((.040,-.100,.235),(.088,-.092,.275),(.100,-.084,.330),(.072,-.078,.385))),3)[0]; r=np.interp(np.linspace(0,1,len(Q)),[0,.35,.8,1],[.020,.026,.013,.001]); tuboo(g,Q,r,'gelo',CABE,6); tuboo(g,Q[:5],r[:5]*1.16,'prata',CABE,6)
        N.chifre(g,f((.085,-.070,.225),(.140,-.050,.245),(.205,-.030,.290),(.260,-.020,.350),(.285,-.020,.430)),.021,'galho','galho2',CABE,[(.34,(s*.1,-.2,1),.080),(.58,(s*.15,-.2,1),.120),(.60,(s*1.,-.1,.15),.090),(.80,(s*1.,0,.5),.075)])
        K0=[c.m((x*s,y,z)) for x,y,z in((.130,-.058,.238),(.190,-.040,.270),(.248,-.026,.325),(.330,-.026,.345))]
        for a_,b_ in zip(K0[:-1],K0[1:]): P=[a_*(1-t)+b_*t-Z_*.045*4*t*(1-t) for t in np.linspace(0,1,6)]; tuboo(g,P,[.0042]*6,'prata',CABE,4)
        for q,L in zip(K0[1:],(.055,.065,.055)): tuboo(g,[q,q-Z_*L],[.004,.004],'prata',CABE,4); cristalo(g,q-Z_*(L-.008),-Z_,.048,.012,'gelo',CABE,4)
    # cajado: gancho de gelo e prata com espinhos e a gota pendurada
    haste_(g,'prata',ZP+.10,.34,.019,((.10,1.5,.020),(.16,1.3,.014),(-.48,1.4,.016))); espira(g,-.68,.08,3.,'prata2',.010,.022); espira(g,-.68,.08,3.,'gelo',.006,.022,3.1); pont(g,r=.030)
    for z in(-.72,-.92): duas(g,z,.027,.050,mb='prata2',y=.020); anel_(g,z,.030,.050,'prata')
    Q=curva(np.array([(0,0,.30),(.018,0,.42),(.058,0,.53),(.070,0,.65),(.020,0,.755),(-.080,0,.780),(-.160,0,.720),(-.178,0,.620),(-.150,0,.540),(-.172,0,.455)],float),3)[0]; r=np.interp(np.linspace(0,1,len(Q)),[0,.35,.7,.9,1],[.022,.036,.030,.020,.002]); k=len(Q)-1; V,F=tubo(Q,r,6); g.poe(V,vira_(V,F),[('prata','gelo','prata')[(i//6)%3] if i%6 in(1,2,4,5) else 'prata' for i in range(len(F))],AR,[1.06 if i%2 else .92 for i in range(len(F))])
    for (x,z),d,L in(((.060,.700),(.5,0,1),.130),((.000,.765),(-.2,0,1),.150),((.080,.610),(1,0,.25),.130),((.072,.655),(1,0,.75),.120),((-.090,.780),(-.6,0,1),.075),((.060,.520),(1,0,-.1),.080),((-.155,.545),(1,0,.25),.085)): cristalo(g,(x,0,z),d,L,.026,'gelo',AR,5,.9)
    duas(g,.44,.026,.048,mb='prata2',y=.030)
    for o,L,R_ in(((-.060,0,.755),.085,.036),((.120,0,.500),.045,.022)): o=A(*o); tuboo(g,[o,o-Z_*L],[.004,.004],'prata',AR,4); q=o-Z_*(L+R_); tuboo(g,[q+Z_*R_,q+Z_*R_*.5,q-Z_*R_*.5,q-Z_*R_],[R_*.45,R_*.95,R_*.95,R_*.3],'luz',AR,7); cristalo(g,q-Z_*R_*.9,-Z_,.045,.010,'gelo',AR,4)
    return g,cor(azula=(108,128,176),azulg=(150,176,216),azulf=(58,70,128),lilas=(176,154,240),lilas2=(150,128,222),lilasC=(206,190,250),branco=(234,232,248),galho=(206,204,222),galho2=(240,240,250),prata=(222,226,242),prata2=(146,154,184)),dict(MT,prata=.35,prata2=.35),BR
# ================================================= 4. Viajante das Neves
def rabo4(c,off,faixa_='azul'):
    """tudo puxado para tras num rabo alto com faixa; ondas ate o meio das costas; tranca do lado esquerdo"""
    g=c.g; calota(c); f=lambda P,w,e,cl,a=.008,fs=0.,v=1.2,**k:mecha_(c,P,w,e,cl,a,fs,v,pf=(.5,1.,1.08,1.,.95,.7,.45),**k)
    for s in(-1,1):
        h=lambda P,w,e,cl,a,fs:f([(x*s,y,z) for x,y,z in P],w,e,cl,a,fs+s)
        h([(.030,-.088,.198),(.060,-.048,.236),(.048,.022,.264),(.012,.082,.254)],.028,.022,('cabelo','topo2')[s>0],.011,.3); h([(.064,-.070,.168),(.092,-.028,.196),(.072,.034,.232),(.020,.088,.246)],.028,.020,('topo2','cabelo')[s>0],.012,2.1); h([(.084,-.036,.120),(.104,.016,.156),(.082,.064,.202),(.020,.094,.238)],.028,.020,'cabelo',.012,4.); h([(.082,.036,.070),(.086,.078,.124),(.052,.102,.184),(.014,.100,.235)],.030,.018,'topo2',.012,1.1); h([(.034,.100,.040),(.042,.116,.110),(.022,.114,.190),(.006,.104,.235)],.032,.018,'mecha',.010,3.)
    f([(.030,-.080,.210),(-.006,-.104,.236),(-.056,-.098,.214),(-.090,-.064,.160),(-.100,-.030,.105),(-.108,.005,.055)],.026,.024,'cabelo',.008,.6,n=13); f([(.022,-.064,.238),(-.022,-.074,.262),(-.072,-.056,.226),(-.106,-.008,.160)],.022,.024,'topo2',.012,2.2); f([(.010,-.078,.252),(-.034,-.086,.250),(-.078,-.066,.206)],.011,.028,'topo3',.009,.9); f([(.030,-.080,.210),(.060,-.098,.192),(.084,-.072,.150),(.094,-.044,.105)],.020,.020,'cabelo',.008,3.2); f([(-.004,-.078,.226),(.012,-.022,.278),(-.004,.056,.268)],.028,.023,'cabelo',.012,1.4)
    P=[(.004,.060,.236),(.002,.084,.268),(0,.106,.294)]; tuboo(g,[c.m(p) for p in P],[.042*c.k,.048*c.k,.040*c.k],faixa_,CABE,8)
    for i,(s,al,x,y,w,cl,fa) in enumerate(((0,.060,0,.29,.060,'cabelo',0),(-1,.050,.062,.27,.056,'mecha',1),(1,.050,.062,.27,.056,'cabelo',1),(-1,.025,.120,.20,.050,'cabelo',0),(1,.025,.120,.20,.050,'azulc',0),(-1,.010,.045,.17,.056,'fundo',1),(1,.010,.045,.17,.056,'mecha',1))):
        o=.026*(1 if fa else -1); fx=lambda a:s*(x+a) if s else a*.7
        P=[(s*.010,.088,.275),(s*(x*.45+.006),.118,.312+al*.35),(fx(0),y*.45+.065,.300),(fx(o),y*.58+.075,.215),(fx(-o*.7),y*.66+.070,.100),(fx(o*1.2),y*.68+.070,-.010),(fx(-o),y*.66+.095,-.110),(fx(o*1.3),y*.62+.135,-.190)]; P=N._tras(c,P,off+.02*(y-.18)*5); c.fio(P,w,.032,cl,n=15,fora=(s*.8,.75,.25),perfil=(.50,1.,1.1,1.05,.98,.85,.45),W=K._rabo(P,(0,.10,.24)),topo=1.12)
def tranca_(c,s=1,x0=.092,zf=-.215,fr=.03):
    """uma tranca so, gomos em V, presa com aro"""
    g=c.g; l='l' if s>0 else 'r'; P=[((x0+.002)*s,-.066,.125),((x0+.010)*s,-.080,.055)]
    for z,x in((-.02,.100),(-.09,.102),(-.16,.100),(zf,.096)): w=c.m((x*s,0,z)); y=(g.c.raio(A(w[0]*.9,0,min(w[2],1.53)),(0,-1,0),fr+.024,mx=.3)[0][1]-c.o[1])/c.k; P.append((x*s,min(y,-.090),z))
    W=N._desce(P,'tra_'+l); Q,_=curva(np.array(P),8); cc=np.r_[0,np.cumsum(np.linalg.norm(np.diff(Q,axis=0),axis=1))]; ps=lambda u:c.m(np.array([np.interp(u*cc[-1],cc,Q[:,k]) for k in range(3)])); n=8; w1=lambda u:{k:float(v[0]) for k,v in W(np.array([u])).items()}
    for i in range(n):
        u0,u1=max((i-.15)/n*.90,0),min((i+1.75)/n*.90,1); r=.0250*c.k*(1.06-.22*i/n)
        for e in(-1,1): a,b=ps(u0),ps(u1); m=(a+b)/2; tuboo(g,[a+X_*e*r*.95,m+X_*e*r*.55-Y_*r*.35,b-X_*e*r*.25],[r*.30,r*.74,r*.34],('cabelo','mecha')[e>0],w1((u0+u1)/2),5,[(1.12,1.,.85,.78,.95)[k%5] for k in range(12)])
    a,b=ps(.90),ps(1.); d=un(b-a); tuboo(g,[a-d*.012,a+d*.006,a+d*.022],[.020,.025,.020],'azulb',w1(.9),7); tuboo(g,[a+d*.018,a+d*.052,a+d*.105],[.014,.027,.005],'cabelo',w1(1.),5)
def sylp():
    zb=.505; zk=Z3+.030; g=corpo_s([alt(ZS),perna(zb),alt(ZN-.005,.16)]+braco(J['lowerarm_l'][0]+.12),lambda x,y,z,p:'pele' if p=='T' and z>ZS else 'azul' if p in 'TP' else 'luva' if p=='A' and abs(x)>J['lowerarm_l'][0]+.12 else 'azul'); maos(g,'luva')
    c=rosto(g); rabo4(c,.13,'azulb'); tranca_(c,1,fr=.050); gem(g,c.m((0,-.107,.158)),(0,-1,.1),.011,.022,cl='gelo',mb='gelo',W=CABE,e=.010)
    vao=lambda C:~((C[:,1]<0)&(np.abs(C[:,0])<.075-.35*np.maximum(0,zk+.01-C[:,2])-.35*np.maximum(0,C[:,2]-zk-.035))&(C[:,2]>zk-.10)&(C[:,2]<zk+.105)); g.casca(lambda C:(C[:,2]<ZN-.005)&(C[:,2]>ZS-.05)&(np.abs(C[:,0])<.19)&vao(C),.012,lambda c_:'creme' if c_[2]<zk+.060-.10*abs(c_[0]) and c_[2]>ZS+.085 and c_[1]<.01 else 'azul')
    gola_(g,'azul','prata',.090,20); gem(g,no_peito_(g,ZN-.040,.045),(0,-1,.12),.018,.030,W={'spine_03':.9,'neck_01':.1})
    peito3(g,[[(.0,zk-.095),(.045,zk-.035),(.088,zk+.040)]],'pratab',.036,.016,.006); peito3(g,[[(.0,zk-.112),(.056,zk-.045),(.102,zk+.032)],[(.0,zk-.072),(.034,zk-.025),(.072,zk+.046)]],'prata2',.009,.022,.005); peito3(g,[[(.0,zk+.095),(.040,zk+.085),(.082,zk+.045)]],'prata',.012,.018)
    for L in([(-.10,zk-.02),(-.02,zk-.110),(.085,ZS+.105)],[(.115,zk-.03),(.04,zk-.100),(-.05,ZS+.115)]): frente(g,L,'creme2',.012,.018,.006,3)
    for l in 'lr': manga_(g,l,[(.02,.064,0),(.35,.070,0),(.80,.068,.0),(1.12,.066,.0),(1.28,.070,.0)],'azul',None,n=10); cano(g,l,'ante',.16,.36,.036,'branco',None,abre=.006,m=2); cano(g,l,'ante',.42,.99,.010,'luva',None,abre=.008,m=2); [volta(g,J['lowerarm_'+l]+(J['hand_'+l]-J['lowerarm_'+l])*t,X_,.018,'couro',.005,.013,10,{'lowerarm_'+l:1.}) for t in(.50,.93)]
    # cinto, pelo na cintura, cinta cruzada, pano creme
    R,W=tabardo(g,ZS-.02,.080,.110,.725,'creme','creme2',.014,off=.050,abre=.050,ponta=.060,m=9); P=Pano(R,W); P.traco(g,[(u,.5) for u in np.linspace(.15,.9,6)],'creme2',.006,.003)
    for k in range(3): n=(22,20,18)[k]; PP=[];NN=[]; [(PP.append(na_cintura(g,ZS-.004-.016*k,360*(i+.5*(k%2))/n,.022+.010*(2-k))[0]),NN.append(na_cintura(g,ZS,360*(i+.5*(k%2))/n)[1])) for i in range(n)]; K.manta(g,PP,NN,(0,0,-1),.085-.012*k,.042,.018,('pelo2','pelo','pelo')[k],PV_,3+k,.75,1.)
    cinto(g,ZS+.034,.040,'couro',.014,.024); q,_=na_cintura(g,ZS+.034,8,.046); N.lua_frente(g,q,.036,PV_,'prata',.40,20,285)
    V_=[na_cintura(g,z,a_,.060)[0] for a_,z in((34,1.075),(10,1.045),(-16,1.010),(-44,.965),(-70,.935),(-100,.930),(-140,.955),(-180,1.000))]; Q=curva(np.array(V_),3)[0]; N_=[un(q*A(1,1,0)) for q in Q]; V,F=fita(Q,N_,np.cross(np.array(N_),np.gradient(Q,axis=0)),.044,.012); g.poe(V,F,'couro',{k:v for k,v in peso_pano(V).items()})
    q=Q[10]; n_=un(q*A(1,1,0)); aro_(g,q+n_*.006,n_,Z_,[(-.026,.030),(.026,.030),(.026,-.030),(-.026,-.030)],'prata',.011,.010,{k:float(v[0]) for k,v in peso_pano(q[None]).items()})
    # capa azul de barra prata com forro de pelo nas beiradas
    R,W=capa_(g,'azul',1.20,.225,.52,'prata','azul2',.030,m=8,n=10,off=.075,pregas=.020,abraca=1.1); P=Pano(R,W); cw=lambda u,v:P.w(u,v)
    for e in(-1,1):
        v0=.5+.5*e; rg=np.random.default_rng(3 if e>0 else 4)
        for i,u in enumerate(np.linspace(.03,.93,11)):
            for dv,out,cl_,k in((.0,1.0,'pelo2',1.1),(.045,.45,'pelo',1.),(.105,-.10,'pelo',.95)):
                vv=v0-e*dv; u_=min(max(u+rg.uniform(-.03,.03),.01),.97); vc=min(max(vv,.01),.99); pp=P.p(u_,vc,0); L=rg.uniform(.17,.30)*k*(1.25 if u>.85 else 1.); K.tufo(g,pp-Y_*(.018+.10*dv),un(A(e*(.75-5*dv),-.7,0)),A(e*out*rg.uniform(.15,1.5)+e*(.45 if dv==0 else 0)+rg.normal(0,.18),rg.uniform(-.25,.12),-1),L,rg.uniform(.085,.15),.045,cl_,cw(u_,vc),rg.uniform(.92,1.07),.45)
        p=P.p(.985,abs(v0-.05),0)-Y_*.02; w=cw(1.,abs(v0-.05)); z0_=p-Z_*.20
        tuboo(g,[p,z0_],[.008,.008],'prata',w,4); [K.joia_(g,z0_-Z_*(.018+.042*j),r_,'prata',w,7) for j,r_ in((0,.026),(1,.018))]; tuboo(g,[z0_-Z_*.060,z0_-Z_*.090,z0_-Z_*.20],[.012,.026,.034],'azulv',w,6)
    # gola de pelo enorme
    rg=np.random.default_rng(7)
    for k,(rx_,ry_,z0,dz,L,wd,n) in enumerate(((.285,.185,1.495,.085,.190,.120,19),(.250,.170,1.545,.066,.185,.120,18),(.205,.145,1.590,.046,.165,.110,15),(.145,.115,1.628,.026,.140,.095,12))):
        for i in range(n):
            t=-180+360*(i+.5*(k%2)+rg.uniform(-.28,.28))/n; sa,ca=S(rad(t)),Co(rad(t))
            if ca>.0 and abs(sa)<(.44,.46,.52,.66)[k]: continue
            z=z0-dz*abs(sa)**2.5*.9+rg.uniform(-.018,.018); p=A(rx_*sa,.016-ry_*ca,z); x=abs(p[0]); m_=sm((x-.12)/.13)*.55; l='l' if p[0]>0 else 'r'; n_=un(A(sa*.9,-ca*.9,.55)); v_=rg.normal(0,.30,3); K.tufo(g,p,n_,A(sa*.85,-ca*.65,-.80)+v_*A(1,1,.4),L*rg.uniform(.72,1.35),wd*rg.uniform(.75,1.2),.040,('pelo2','pelo','pelo','pelo')[(k+i%3//2)%4],{'spine_03':1-m_,'clavicle_'+l:m_*.75,'upperarm_'+l:m_*.25},rg.uniform(.90,1.06),.50)
    # botas de cadarco, joelheira de prata
    for l in 'lr':
        a,b,t=botas_(g,l,zb,'bota',off=.014,sola='sola'); atadura(g,l,t+.06,.98,'bota2','botaC',6,.018,('calf_','foot_'),.014); boca_bota(g,l,zb-.005,'prata',.045,.030,.026); p=J['calf_'+l]; W={'calf_'+l:.55,'thigh_'+l:.45}; q=g.c.raio(p+A(0,0,.01),(0,-1,0),.030)[0]; chapa(g,q,(0,-1,.05),Z_,[(0,.105),(.046,.040),(.060,-.055),(0,-.120),(-.060,-.055),(-.046,.040)],'prata',.012,W); chapa(g,q-Y_*.010+Z_*.008,(0,-1,.05),Z_,[(0,.070),(.026,.022),(.022,-.030),(0,-.052),(-.022,-.030),(-.026,.022)],'azul',.012,W); volta(g,p+(b-p)*.20,(0,S(.2),1),.028,'prata',.010,.026,12,{'calf_'+l:1.},inc=.014)
    # cajado de viagem (a arte nao mostra): madeira escura, lua de prata, pedra de gelo, fita e borlas dela
    N.haste(g,ZP+.05,.54,'pau',.0185,.006,5,nos=.12,cl2='pau2'); pont(g); [anel_(g,z,.026,.014) for z in(-.16,.18,.48)]; lua_aco(g,(0,0,.680),.135,'prata',90,270,.36,.024); N.cristal(g,(0,0,.690),.032,.075,.090,'gelo'); amar=[volta]; N.amarra(g,.40,4,'azulb',.027,.014); N.amarra(g,-.02,7,'couro',.024,.016)
    for y_,L in((-.030,.20),(.030,.15)): o=A(-.02,y_,.40); tuboo(g,[o,o-Z_*L],[.005,.005],'prata',AR,4); K.joia_(g,o-Z_*L,.016,'prata',AR,6); tuboo(g,[o-Z_*(L+.010),o-Z_*(L+.035),o-Z_*(L+.110)],[.010,.018,.022],'azulv',AR,5)
    return g,cor(azul=(40,66,138),azul2=(30,50,112),azulb=(44,70,150),azulv=(70,160,240),creme=(238,230,216),creme2=(204,190,176),pelo=(240,242,252),pelo2=(216,222,244),branco=(240,240,250),luva=(108,74,66),couro=(128,76,60),bota=(122,112,128),bota2=(96,88,106),botaC=(160,150,164),sola=(70,62,74),pratab=(168,178,204),pau=(112,82,76),pau2=(90,64,62)),MT,BR
# ================================================= 5. Dama dos Cristais
def cristais(g,o,z,x,W,k=1.):
    """drusa de gelo: uma ponta grande e quatro menores, pontas claras"""
    o=A(*o); z=un(z); x=un(A(*x)-z*(A(*x)@z)); y=np.cross(z,x)
    for dx,dy,L,r,ab,cl in((0,0,.185,.030,0,'gelo2'),(-.036,.004,.115,.022,-.30,'gelo'),(.036,-.004,.125,.023,.28,'gelo'),(.004,.034,.095,.021,0,'gelo2'),(-.004,-.034,.088,.021,.05,'gelo')):
        b=o+(x*dx+y*dy)*k; d=un(z+x*ab+y*dy*6); L*=k; r*=k; tuboo(g,[b-d*.012*k,b+d*L*.10,b+d*L*.70],[r*.75,r,r*.92],cl,W,6,[(1.12,.84,1.04,.90,1.16,.96)[i%6] for i in range(20)]); tuboo(g,[b+d*L*.70,b+d*L],[r*.92,r*.04],'neve',W,6,[(1.,.86,.96,.90,1.02,.94)[i%6] for i in range(10)])
def sylc():
    zk=Z3+.050; zb=.66; g=corpo_s([alt(ZS),alt(zk,.19),perna(zb)],lambda x,y,z,p:'meia' if z<zb else 'pele'); maos(g)
    c=rosto(g,0); calota(c); moldura(c,.030); solto(c,.030,vol=1.30)
    # gola solta
    gola_(g,'azul','prata',.078,14); q=no_peito_(g,ZN-.018,.030); chapa(g,q,(0,-1,.3),Z_,[(-.060,.030),(0,.010),(.060,.030),(.020,-.022),(0,-.060),(-.020,-.022)],'azul',.008,{'spine_03':.6,'neck_01':.4}); aro_(g,q-Y_*.002,(0,-1,.3),Z_,[(-.060,.030),(0,.010),(.060,.030),(.020,-.022),(0,-.060),(-.020,-.022)],'prata',.010,.010,{'spine_03':.6,'neck_01':.4})
    # corpete tomara que caia
    g.casca(lambda C:(C[:,2]<zk+.010+.10*np.maximum(0,.10-np.abs(np.abs(C[:,0])-.085))*(C[:,1]<0)-.20*np.maximum(0,C[:,1]))&(C[:,2]>ZS-.05)&(np.abs(C[:,0])<.19),.013,lambda c_:'cinza' if c_[1]<-.015 and c_[2]>zk-.085-.25*max(0,.05-abs(c_[0])) else 'azul')
    peito3(g,[[(.0,zk-.035),(.028,zk+.008),(.070,zk+.026),(.118,zk+.018),(.150,zk+.040)],[(.0,zk-.110),(.034,zk-.085),(.090,zk-.092),(.140,zk-.060),(.155,zk-.010)],[(.0,ZS+.050),(.050,ZS+.115),(.108,zk-.095)]],'prata',.017,.020,.008); volta(g,centro(g,zk-.035),(0,-.10,1),.016,'prata',.010,.018,16,{'spine_03':1.},ang=(25,155)) if 0 else None
    N.tronco(g,ZS-.02,ZS+.03,'azul',.014,.19)
    for l in 'lr':
        s=1 if l=='l' else -1; cano(g,l,'ante',.30,.97,.012,'prata','pratab',.012,abre=.010); a,b=J['lowerarm_'+l],J['hand_'+l]; W={'lowerarm_'+l:1.}
        for t,y,z_,L in((.42,.6,-.3,.17),(.40,1.,.5,.14),(.55,-.4,.9,.12)): p=g.c.raio(a+(b-a)*t,(0,y,z_),.020,mx=.2)[0]; n=un(A(0,y,z_)); folha(g,p+X_*s*.03,A(-s,y*.12,z_*.12),n,L,.030,'pratab',W,.05)
    # saia: dois rasgos na frente; painel do meio estreito; laterais com friso de prata
    R,W=vest(g,.075,'azul',abre=.335,ang=((24,336),(44,316)),n=34,m=9,off=.020,prega=.014,lados='prata',ll=.036)
    tira(g,9,.62,'azul2','prata',.20,.030,.018,.20,n=4,m=8,z0=ZS-.02,cima=13); R,W=vest(g,.10,'azul2',abre=.24,ang=((110,250),(70,290)),n=18,m=8,off=.012,prega=.010)
    for s in(-1,1):
        for a0,a1,z0_,z1_,of,cl in((14,104,1.065,.845,.046,'azul'),(14,92,1.110,1.020,.056,'azul2')): bico(g,*((a0,a1,z0_,z1_) if s>0 else (-a1,-a0,z1_,z0_)),cl,'prata',abre=.215,n=8,m=5,off=of,ll=.026)
    vest(g,1.03,'azul',abre=.2,ang=(95,265),n=12,m=3,off=.040,prega=0,lados='prata',ll=.022); cinto(g,ZS+.018,.018,'prata',.016,.024); cinto(g,ZS-.014,.022,'prata',.018,.050)
    q,_=na_cintura(g,ZS-.012,0,.078); chapa(g,q,(0,-1,0),Z_,[(r_*S(rad(a_)),r_*Co(rad(a_))) for i in range(8) for a_,r_ in((45*i,(.100,.064)[i%2]),(45*i+22.5,.056))],'prata',.012,PV_); k=12
    for r_,cl,dy,h in((.060,'prata2',.008,.008),(.050,'pratab',.014,.010),(.039,'luzc',.018,.024)): chapa(g,q-Y_*dy,(0,-1,0),Z_,[(r_*S(TAU*i/k),r_*Co(TAU*i/k)) for i in range(k)],cl,h,PV_)
    for l in 'lr':
        coxa_lisa(g,l,.115,zb+.005,'meia',.012); botas_(g,l,.30,'meia',sola='sola'); boca_bota(g,l,zb-.005,'prata',.055,.024,.020); W={'thigh_'+l:.7,'calf_'+l:.3}; p=g.c.raio(A(J['calf_'+l][0],0,zb+.015),(0,-1,0),.026)[0]; chapa(g,p,(0,-1,0),Z_,[(0,.035),(.020,.0),(0,-.075),(-.020,.0)],'pratab',.012,W)
    # cristais nas duas maos: na direita nascem do punho (presos na mao), na esquerda pousam na palma
    o=J['hand_r']+A(-.085*RACA['mao'],-.018,-.030*RACA['mao']); cristais(g,o+A(0,-.050,0),(0,-1,0),X_,{'hand_r':1.},1.30); tuboo(g,[o+A(0,.060,0),o+A(0,.034,0),o+A(0,-.045,0)],[.004,.017,.022],'gelo',{'hand_r':1.},6); cristais(g,(0,0,.010),Z_,X_,AL,1.20)
    return g,cor(azul=(40,48,108),azul2=(30,36,86),cinza=(112,112,132),meia=(86,86,112),pratab=(222,226,238),luzc=(120,226,255),neve=(244,252,255),sola=(44,44,60)),MT,dict(BR,luzc=.75,gelo=.22,gelo2=.22,neve=.5)
# ================================================= 6. Coruja da Meia-Noite
def sylo():
    zk=Z3+.030; zb=.60; g=corpo_s([alt(ZS),alt(ZN-.005,.16),perna(zb)]+braco(J['lowerarm_l'][0]+.04),lambda x,y,z,p:'pele' if z>ZN-.01 and abs(x)<.1 else 'anil' if p in 'TBA' and z>ZS else 'roxo'); maos(g)
    c=rosto(g); cabelo(c,.075)
    N.tronco(g,ZS-.05,ZN-.005,'anil',.012,.19,lambda c_:'anilb' if c_[1]<-.02 and zk-.10<c_[2]<zk+.02 else 'roxo' if c_[2]<zk-.13 and c_[1]<0 else 'anil'); gola_(g,'roxo','rosa',.088,20)
    peito3(g,[[(.0,zk-.118),(.040,zk-.150),(.100,zk-.120),(.155,zk-.075)]],'rosa',.030,.018,.010); peito3(g,[[(.0,ZS+.095),(.050,ZS+.060),(.110,ZS+.085)],[(.030,zk-.16),(.046,ZS+.07)],[(.085,zk-.14),(.100,ZS+.09)],[(.040,ZN-.03),(.090,ZN-.07),(.135,zk+.07)]],'rosa',.014,.018)
    # leque de penas no peito com a estrela
    q=no_peito_(g,zk+.085,.045); W={'spine_03':1.}
    for i,a_ in enumerate((-112,-88,-66,-44,-22,22,44,66,88,112)): d=A(S(rad(a_)),-.18,Co(rad(a_))*.85+.15); pena3(g,q+Y_*(.016-.004*(i%2)),d,(0,-1,.1),(.150,.165,.160,.135,.110,.110,.135,.160,.165,.150)[i],.026,('pena','pena2')[i%2],W)
    for a_ in(-155,155,180): pena3(g,q+Y_*.012,A(S(rad(a_)),-.1,Co(rad(a_))),(0,-1,0),.115,.024,'pena2' if a_!=180 else 'pena',W)
    estrela_(g,q-Y_*.014,(0,-1,.08),.066,.016,'gelo2',W,.022,4,1.25)
    for l in 'lr':
        s=1 if l=='l' else -1; o,X,Zn,Q,nn,W=N.ombro_folhas(g,l,[(100,7,.240,.040,('pena','pena2'),None),(86,7,.170,.038,('pena2','pena'),None)],None,98,.80,r=(.120,.122,.094))
        casco(g,o,(X,Y_,Zn),(.152,.148,.112),None,'anil','rosa',(-112,112),(0,88),10,4,.010,.030,1.,.16,W=W); casco(g,o-X*.012+Zn*.012,(X,Y_,Zn),(.132,.134,.116),None,'anilb','rosa',(-106,106),(0,58),9,3,.008,.024,1.,.10,W=W)
        for t,L in((-58,.095),(0,.130),(48,.095)): b=Q(66,t,.022); espinho(g,b-X*.03,b+X*.055*Co(rad(t))+Y_*.05*S(rad(t))+Zn*L,.022,'rosa',W,4,b+X*.065*Co(rad(t))+Y_*.07*S(rad(t))+Zn*.012)
        for t0_ in(-44,-18): P=np.array([Q(f,t0_+dt,.034) for f,dt in((44,-10),(56,4),(66,-4),(78,12))]); Nn=np.array([nn(f,t0_) for f in(44,56,66,78)]); V,F=fita(P,Nn,np.cross(Nn,np.gradient(P,axis=0)),.013,.006); g.poe(V,F,'luz',W)
        a,b=J['upperarm_'+l],J['lowerarm_'+l]; cano(g,l,'braco',.62,.94,.012,'anilb','rosa',.016,m=2); p=g.c.raio(a+(b-a)*.78,(0,-.9,.5),.018,mx=.2)[0]; chapa(g,p,(0,-.9,.5),X_,[(-.016,.030),(.014,.040),(.018,-.030),(-.010,-.036)],'luz',.008,{'upperarm_'+l:1.}); cano(g,l,'ante',.10,.97,.014,'anil','rosa',.022,abre=.014)
    # casaca comprida aberta na frente com losangos de luz
    for s in(-1,1):
        R,W=vest(g,lambda a_:.185+.11*abs(abs(a_)-52)/30 if abs(a_)<82 else .28+.0*a_,'anil',abre=.235,ang=((26*s,92*s),(24*s,88*s))[::1] if s>0 else ((-92,-26),(-88,-24)),n=8,m=9,off=.030,prega=.004,lados='rosa',ll=.036,alterna=0); P=Pano(R,W); L=[(0,.100),(.058,0),(0,-.100),(-.058,0)]; v=.46 if s>0 else .54
        P.linha(g,.69,v,L,'rosa',.022,1,.010); P.forma(g,.69,v,[(0,.066),(.036,0),(0,-.066),(-.036,0)],'luz',.010); P.forma(g,.69,v,[(0,.040),(.020,0),(0,-.040),(-.020,0)],'anil',.016); P.forma(g,.69,v,[(0,.017),(.009,0),(0,-.017),(-.009,0)],'luz',.020)
    R,W=vest(g,lambda a_:.20+.05*(int(round(a_/17))%2),'roxo',abre=.235,ang=((86,274),(82,278)),n=12,m=8,off=.024,prega=.008,lados='rosa',ll=.026)
    # penas: leque na frente e dos lados
    penas_saia(g,[(-10,10,5,ZS-.06,.48,.27,.027,.046),(-7,7,4,ZS-.06,.33,.22,.027,.056)],('pena','pena2'),abre=.215)
    for s in(-1,1): penas_saia(g,[(37*s,84*s,6,ZS-.09,.50,.34,.040,.052),(41*s,80*s,5,ZS-.09,.34,.26,.038,.062)],('pena2','pena'),abre=.235)
    penas_saia(g,[(112,248,9,ZS-.06,.42,.34,.046,.046),(118,242,8,ZS-.06,.27,.22,.042,.056)],('pena2','pena'),abre=.235)
    for s in(-1,1):
        for a0,a1,z0_,z1_,of,cl in((12,98,1.045,.915,.072,'roxo'),(12,86,1.095,1.010,.082,'anilb')): bico(g,*((a0,a1,z0_,z1_) if s>0 else (-a1,-a0,z1_,z0_)),cl,'rosa',abre=.20,n=8,m=4,off=of,ll=.028)
    vest(g,1.03,'roxo',abre=.2,ang=(95,265),n=10,m=3,off=.066,prega=0,lados='rosa',ll=.024); cinto(g,ZS+.012,.026,'rosa',.018,.026); cinto(g,ZS-.022,.030,'rosa',.020,.070,inc=.010); q,_=na_cintura(g,ZS-.030,0,.104); gem(g,q,(0,-1,0),.040,.066,'gelo2','rosa',PV_,.024)
    for l in 'lr':
        a,b,t=botas_(g,l,zb,'roxo',bico='rosa',lam=LAM,cll='rosa',off=.014); cano(g,l,'canela',.14,.86,.020,'anilb','rosa',.022,abre=.014,m=4); W={'calf_'+l:1.}; p=J['calf_'+l]; W2={'calf_'+l:.55,'thigh_'+l:.45}
        q=g.c.raio(p+A(0,0,-.03),(0,-1,0),.036)[0]; chapa(g,q+Z_*.012,(0,-1,.05),Z_,[(-.072,.060),(-.030,.020),(0,.055),(.030,.020),(.072,.060),(.050,-.030),(0,-.085),(-.050,-.030)],'rosa',.014,W2); gem(g,q-Y_*.014-Z_*.008,(0,-1,.05),.016,.032,'gelo2','rosa',W2)
        q=g.c.raio(p+A(0,0,.105),(0,-1,0),.026)[0]; chapa(g,q,(0,-1,.05),Z_,[(-.060,.050),(0,.010),(.060,.050),(.036,-.015),(0,-.050),(-.036,-.015)],'rosa',.012,{'thigh_'+l:1.}); a_=J['thigh_'+l]; volta(g,a_+(p-a_)*.56,(S(.2),0,1),.022,'rosa',.008,.012,12,{'thigh_'+l:1.},inc=.02)
        for e in(-1,1): P=curva(np.array([g.c.raio(a+(b-a)*t_,(e*x_,-1,0),.030,mx=.2)[0] for t_,x_ in((.24,.55),(.40,.18),(.58,.40),(.70,.20))]),2)[0]; Nn=g.c.normal(P); V,F=fita(P,Nn,np.cross(Nn,np.gradient(P,axis=0)),.013,.006); g.poe(V,F,'luz',W)
    # cajado: haste roxa com fita clara, duas pontas de aco em lua e cristal flutuando
    haste_(g,'roxoh',ZP+.14,.40,.0165,((.36,1.7,.022),(.30,1.4,.014),(-.84,1.6,.020)),'aco2'); espira(g,-.66,.28,3.3,'pena2',.0125,.018,.8); tuboo(g,[(0,0,-.86),(0,0,-.90),(0,0,-.98),(0,0,-1.03)],[.018,.030,.018,.028],'aco2',AR,6); duas(g,-.92,.014,.030,'gelo2','aco2',.022); cristalo(g,(0,0,-1.01),-Z_,.14,.026,'gelo2',AR,5,.8); cristalo(g,(0,0,-1.03),Z_,.06,.030,'aco2',AR,5,.9)
    tuboo(g,[(0,0,.38),(0,0,.42),(0,0,.50),(0,0,.545)],[.022,.040,.022,.036],'aco2',AR,6); duas(g,.445,.018,.046,'gelo2','aco2',.026); [espinho(g,A(s*.02,0,.47),A(s*.085,0,.44),.016,'aco2',AR,4) for s in(-1,1)]; lua_aco(g,(0,0,.705),.180,'aco2',90,262,.36,.028); lua_aco(g,(0,0,.700),.166,'aco3',90,225,.16,.033); duas(g,.560,.022,.046,'gelo2','aco2',.030)
    N.cristal(g,(0,0,.740),.040,.110,.120,'gelo2'); floco_mao(g,.085)
    return g,cor(anil=(64,54,140),anilb=(82,68,172),roxo=(52,36,86),roxoh=(84,62,140),rosa=(164,112,140),pena=(212,232,252),pena2=(146,186,236),aco2=(186,178,198),aco3=(112,98,124)),dict(MT,rosa=.5,aco2=.55),dict(BR,gelo2=.25,gelo=.25)
# ================================================= 7. Estrela da Lua Antiga
def coque7(c,off):
    """coque em rolos no alto, tranca em volta, ondas soltas ate o quadril"""
    g=c.g; calota(c); moldura(c,off,dir_=0); 
    for s in(-1,1):
        f=lambda P,w,cl,n=8:mecha_(c,[(x*s,y,z) for x,y,z in P],w,.024,{'mecha':'topo2'}.get(cl,cl),.012,1.3+s+w*40*(cl=='mecha')); f([(.060,-.066,.180),(.086,-.020,.205),(.068,.040,.240),(.020,.070,.262)],.030,'cabelo'); f([(.090,-.030,.125),(.102,.022,.165),(.078,.066,.205),(.024,.084,.245)],.030,'mecha')
        c.fio(N._tras(c,[(.090*s,-.060,.130),(.108*s,-.046,.060),(.100*s,-.050,-.010),(.122*s,-.020,-.080),(.112*s,.02,-.150)],off),.020,.018,'cabelo' if s<0 else 'mecha',n=10,perfil=(.5,1.,1.05,1.,.9,.4),W=COST([(0,0,.05)]*2) if 0 else None,topo=1.12)
    solto(c,off,topo=1,vol=.95)
    o=A(0,.045,.300)
    for i in range(6):
        a_=TAU*i/6; q=o+A(Co(a_)*.050,S(a_)*.050,.0); t=A(-S(a_),Co(a_),.25); tuboo(g,[c.m(q-t*.042+Z_*-.006),c.m(q-t*.020+A(Co(a_),S(a_),0)*.014),c.m(q+t*.020+A(Co(a_),S(a_),0)*.014),c.m(q+t*.042+Z_*.006)],[.016*c.k,.034*c.k,.034*c.k,.016*c.k],('cabelo','mecha')[i%2],CABE,6,[(1.12,1.04,.90,.78,.86,1.)[k%6] for k in range(20)])
    tuboo(g,[c.m(o+A(0,0,.010)),c.m(o+A(0,0,.044)),c.m(o+A(.010,-.01,.066))],[.050*c.k,.040*c.k,.012*c.k],'cabelo',CABE,7)
    for i in range(9):
        a_=rad(-10+200*i/8); q=A(-Co(a_)*.088,.045+S(a_)*.075-.02,.262-.030*S(a_)); t=un(A(S(a_),Co(a_),0)); [tuboo(g,[c.m(q-t*.020+Z_*e*.012),c.m(q+Z_*e*.004),c.m(q+t*.020-Z_*e*.010)],[.007*c.k,.017*c.k,.007*c.k],('mecha','cabelo')[e>0],CABE,5) for e in(-1,1)]
def lencol(g,a0,a1,pts,cl,barra='prata',abre=.21,off=.03,n=6,m=6,ll=.022,prega=.0,tom=1.):
    """barra quebrada em pontas (lenco): pts = alturas por angulo"""
    An=np.linspace(a0,a1,len(pts)); return vest(g,lambda a_:float(np.interp(a_,An,pts)),cl,abre=abre,ang=(a0,a1),n=n,m=m,off=off,prega=prega,lados=barra,ll=ll,tom=tom)
def sylh():
    zk=Z3+.030; zb=.42; g=corpo_s([alt(ZS),alt(ZN-.005,.16),perna(zb)]+braco(J['lowerarm_l'][0]+.06),lambda x,y,z,p:'pele' if (z>ZN-.01 and abs(x)<.1) or p in 'BA' else 'roxo2' if p=='T' and z>ZS else 'calca'); maos(g)
    c=rosto(g); coque7(c,.075); diadema_(c,'prata',.013,.190); gem(g,c.m((0,-.126,.196)),(0,-1,.1),.013,.026,'verde','prata',CABE)
    N.tronco(g,ZS-.05,ZN-.005,'roxo2',.013,.19,lambda c_:'roxoC' if c_[1]<-.03 and zk-.085<c_[2]<zk+.025 and .012<abs(c_[0])<.125 else 'roxo2'); gola_(g,'roxo2','prata',.084,18); gem(g,no_peito_(g,ZN-.035,.045),(0,-1,.12),.018,.034,'verde','prata',{'spine_03':.9,'neck_01':.1})
    peito3(g,[[(.0,zk-.040),(.030,zk+.022),(.080,zk+.036),(.128,zk+.006),(.110,zk-.060),(.050,zk-.090),(.0,zk-.130)],[(.0,ZS+.055),(.040,ZS+.120),(.118,zk-.085)],[(.030,zk+.022),(.045,zk+.085),(.020,ZN-.06)],[(.080,zk+.036),(.105,zk+.085),(.140,zk+.10)],[(.075,ZS+.03),(.088,ZS+.13)]],'prata',.013,.019)
    for l in 'lr':
        s=1 if l=='l' else -1; o,X,Zn,Q,nn,W=N.ombro_folhas(g,l,[(100,8,.190,.036,('pena','pena2'),None),(88,7,.130,.034,('pena2','pena'),None)],None,98,.85,r=(.120,.122,.094)); casco(g,o,(X,Y_,Zn),(.148,.146,.114),None,'roxoC','prata',(-112,112),(0,86),10,4,.010,.024,1.,.12,W=W)
        casco(g,o-X*.010+Zn*.010,(X,Y_,Zn),(.130,.132,.114),None,'roxoC2','prata',(-104,104),(0,52),9,3,.008,.020,1.,.10,W=W); b=Q(40,-5,.030); espinho(g,b-X*.02,b+X*.040+Zn*.115,.022,'prata',W,4,b+X*.060+Zn*.02); gem(g,Q(44,-34,.036),nn(44,-34),.022,.040,'verde','prata',W); volutas(g,Q(70,-62,.030),nn(70,-62),Zn,.032,'prata',W,-s); volutas(g,Q(70,42,.030),nn(70,42),Zn,.032,'prata',W,s)
        manga_(g,l,[(.16,.062,0),(.45,.072,0),(.75,.086,.040),(1.0,.096,.130),(1.16,.102,.200)],'lilas','prata',.018,12,forro='lilas2'); cano(g,l,'ante',.26,.97,.012,'roxo2','prata',.018,abre=.012); a,b=J['lowerarm_'+l],J['hand_'+l]; [volta(g,a+(b-a)*t,X_,.012,'prata',.006,.018,10,{'lowerarm_'+l:1.},inc=i_) for t,i_ in((.52,.016),(.72,-.014))]
    # saias de lenco: forro lilas comprido, roxo escuro por cima
    for s in(-1,1):
        q=lambda a0,a1,p:(a0,a1,p) if s>0 else (-a1,-a0,p[::-1])
        lencol(g,*q(104,180,(.34,.14,.40,.10)),'lilas2','prata',.235,.018,6,8,prega=.006); lencol(g,*q(54,118,(.52,.20,.44,.26)),'lilas','prata',.230,.024,6,8,prega=.006); lencol(g,*q(20,66,(.72,.30,.56)),'lilas2','prata',.215,.020,4,7)
        lencol(g,*q(112,180,(.58,.36,.62)),'roxo2','prata',.235,.040,6,6,prega=.004); R,W=lencol(g,*q(46,126,(.82,.44,.66,.50)),'roxo','prata',.232,.046,8,7,prega=.003); constela(Pano(R,W),g,.58,.42 if s>0 else .58,[(-.060,.075),(-.010,.030),(-.040,-.020),(.030,-.050),(.055,.010)],'ouro',.016,.005,1.,s); lencol(g,*q(13,54,(.90,.54,.80)),'roxo2','prata',.220,.050,4,6)
    R,W=tira(g,10,.435,'roxoC','prata',.225,.064,.022,.045,an=3,n=5,m=8,z0=ZS-.02,cima=15); P=Pano(R,W); P.forma(g,.68,.5,estr(.050,.010,4,0,1.25),'ouro',.010); P.forma(g,.68,.5,estr(.030,.010,4,45,1.),'ouro',.012); P.forma(g,.42,.56,estr(.026,.007,4,0,1.3),'ouro',.007); P.forma(g,.86,.36,estr(.024,.007,4,0,1.3),'ouro',.007); P.traco(g,[(u,.52) for u in(.12,.22,.33)],'ouro',.005,.003)
    lencol(g,-14,-3,(.56,.33,.46),'lilas','prata',.225,.058,3,6)
    for s in(-1,1):
        for a0,a1,z0_,z1_,of,cl in((9,100,1.030,.900,.074,'roxo'),(9,90,1.075,.965,.082,'roxo2'),(9,80,1.105,1.030,.090,'roxo')): bico(g,*((a0,a1,z0_,z1_) if s>0 else (-a1,-a0,z1_,z0_)),cl,'prata',abre=.20,n=8,m=4,off=of,ll=.018)
    vest(g,.96,'roxo2',abre=.2,ang=(90,270),n=10,m=3,off=.076,prega=0,lados='prata',ll=.020); cinto(g,ZS+.022,.018,'prata',.016,.024); cinto(g,ZS-.004,.040,'roxo2',.016,.040); cinto(g,ZS-.032,.018,'prata',.018,.060); q,_=na_cintura(g,ZS-.008,6,.085); N.lua_frente(g,q,.062,PV_,'prata',.40,20,280)
    for l in 'lr':
        a,b,t=botas_(g,l,zb,'roxo',bico='prata',lam=LAM,cll='prata',off=.016); cano(g,l,'canela',t-.02,.96,.026,'roxo',None,abre=.016,m=4); boca_bota(g,l,zb+.005,'prata',.050,.030,.046); W={'calf_'+l:1.}; p=g.c.raio(a+(b-a)*((a[2]-.345)/(a[2]-b[2])),(0,-1,0),.042,mx=.2)[0]; gem(g,p,(0,-1,.05),.022,.042,'verde','prata',W,.016)
        for e in(-1,1): P=curva(np.array([g.c.raio(a+(b-a)*t_,(e*x_,-1,0),.040,mx=.2)[0] for t_,x_ in((.36,.85),(.56,.30),(.72,.42),(.94,.95))]),2)[0]; Nn=g.c.normal(P); V,F=fita(P,Nn,np.cross(Nn,np.gradient(P,axis=0)),.020,.009); g.poe(V,F,'prata',W)
    # cajado: lua de gelo com losango, asas de prata, gemas pela haste
    haste_(g,'pauR',ZP+.20,.44,.0165,((-.98,1.7,.016),(.40,1.6,.018)),'prata'); espira(g,-.90,.38,2.6,'prata',.0085,.0175)
    for z,k_ in((.30,1.15),(-.20,1.),(-.52,1.),(-.80,.9)): [chapa(g,(0,s*.014,z),(0,s,0),Z_,losango(.036*k_,.070*k_),'prata',.010,AR) for s in(-1,1)]; duas(g,z,.014*k_,.032*k_,'gelo' if z!=-.20 else 'gelo2','prata',.022)
    tuboo(g,[(0,0,-.92),(0,0,-.96),(0,0,-1.00),(0,0,-1.15)],[.016,.034,.036,.002],'verde',AR,5); [espinho(g,A(s*.014,0,-.95),A(s*.050,0,-1.02),.014,'prata',AR,4) for s in(-1,1)]
    duas(g,.520,.026,.066,'verde','prata',.026); tuboo(g,[(0,0,.42),(0,0,.50),(0,0,.57)],[.020,.032,.022],'prata',AR,6); lua_aco(g,(.020,0,.745),.185,'gelo',45,270,.40,.030); lua_aco(g,(.020,0,.745),.190,'gelo2',45,240,.10,.034)
    for s in(-1,1):
        for d,L,z in(((s*1.,0,.55),.170,.515),((s*1.,0,.25),.150,.490),((s*.9,0,-.10),.100,.465),((s*.8,0,1.),.130 if s>0 else .24,.535)): folha(g,(s*.018,0,z),d,(0,-1,0),L,.026,'prata' if L<.2 else 'gelo2',AR,.03)
    N.cristal(g,(.060,0,.775),.038,.085,.085,'gelo2'); floco_mao(g,.082,extra=1,cl='verdeC',cl2='gelo2')
    return g,cor(roxo=(88,58,116),roxo2=(66,44,92),roxoC=(134,86,166),roxoC2=(158,110,196),lilas=(184,148,222),lilas2=(150,114,194),calca=(56,44,72),pena=(236,234,248),pena2=(196,196,226),verde=(40,222,186),verdeC=(110,240,220),ouro=(252,226,170),pauR=(132,96,150),sola=(56,44,66)),dict(MT,ouro=.3),dict(BR,verde=.45,gelo=.22,gelo2=.22,verdeC=.35)
SKINS=dict(syl0=syl0,syl=syl,sylg=sylg,sylp=sylp,sylc=sylc,sylo=sylo,sylh=sylh)
