"""Ignara, maga do fogo humana: cabelo ruivo em ondas, chamas em blocos nas duas maos (ossos arma = direita, arma_l = esquerda), sem cajado.
 python3 heroi.py ignara [ign0 ign igna ignc ignr ignv ignh]
 Pano abaixo da cintura sai de vest(): peso so pelo angulo e altura (peso_pano), e anim_ignara.py abre a saia quadro a quadro para a perna nao furar."""
from lyandra_base import *
import lyandra_base as L
import dallarian as D
from dallarian import manto,leao
from kazhra import tuboo,joia_,Pano
Y_,Z_=A(0,1,0),A(0,0,1)
RACA=dict(MULHER,per=1.06,om=-.002,qd=.024,bus=.95,cab=1.13,mao=1.10,pe=1.0,bra=.97,cin=.84,m=.79,pes=.78)
JB=juntas(RACA); ZS=1.085; ZN=JB['neck_01'][2]; S3=JB['spine_03'][2]; X1=JB['upperarm_l'][0]
AR={'arma':1.}; AL={'arma_l':1.}
CP=dict(pele=(250,186,140),pele2=(226,134,98),labio=(196,74,62),risco=(112,38,34),iris=(236,160,40),iris2=(132,72,18),brancoo=(252,248,240),cilio=(52,24,20),sobr=(132,42,16),sarda=(224,136,92),cabelo=(214,74,22),cabc=(244,114,36),cabs=(160,42,18),metal=(236,172,48),ouro=(250,196,66),couro=(128,74,42),couro2=(88,48,32),sola=(60,38,30),papel=(242,224,184),pupila=(30,16,20),
 fogo0=(255,250,206),fogo1=(255,222,78),fogo2=(255,164,34),fogo3=(246,96,22),fogo4=(208,40,20))
MT=dict(metal=.85,ouro=.8,ferro=.6); BR=dict(fogo0=1.,fogo1=1.,fogo2=.95,fogo3=.9,fogo4=.85)
def cor(**k): return dict(BASE,**{**CP,**k})
class GI(GL):
    """cabelo e fogo nao levam a sombra pintada forte"""
    def sombra(s,n=40,**k): super().sombra(n,**k); m=np.array([c.startswith(('cab','fogo')) for c in s.C]); s.T=np.where(m,np.maximum(s.T,.66),s.T); h=s.M[:,s.ossos.index('head')]; m=np.array([h[list(f)].mean()>.6 and not c.startswith(('cab','fogo')) for c,f in zip(s.C,s.F)]); s.T=np.where(m,np.maximum(s.T,.90),s.T)
def membros(C): return ['A' if abs(x)>JB['lowerarm_l'][0] and z>1.25 else 'B' if abs(x)>X1-.02 and z>1.32 else 'T' if z>JB['pelvis'][2]-.02 else 'P' for x,y,z in C]
def corpo(cortes,classe): g=GI(RACA,cache='ign',cortes=cortes); g.nu(lambda C:[classe(x,y,z,p) for (x,y,z),p in zip(C,membros(C))]); return g
# ================================================= pecas de pano e enfeite (mesma familia de aurelia.py e vaelor.py)
TT=lambda i,j,a=1.05,b=.93:a if (i+j)%2 else b
def w4(W,n,ult=1):
    """pesos da ultima (ou primeira) volta de n pontos, para friso fechado"""
    return {k:np.repeat(np.r_[q,q[:1]],4) for k,v in W.items() for q in [np.asarray(v)[-n:] if ult else np.asarray(v)[:n]]}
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
def cinto2(g,z=ZS,larg=.052,cl='couro',barra=None,off=.022,fiv=None,fc='metal',gema=None,k=1.):
    volta(g,centro(g,z),(0,0,1),larg,cl,.013,off,22)
    if barra: [volta(g,centro(g,z+s*larg*.5),(0,0,1),.011,barra,.016,off,22) for s in(-1,1)]
    o=g.c.raio(centro(g,z),(0,-1,0),off+.016)[0]
    if fiv=='quadro': placa(g,o,(0,-1,0),(0,0,1),.036*k,.036*k,cl,fc,CHAPA,.012); g.poe(*caixa6(o+A(0,-.016,0),(.020*k,0,0),(0,.004,0),(0,0,.004)),fc,pesa(g,o))
    elif fiv=='losango': M=no_corpo(g,o,(0,-1,0)); estrela(g,(0,0),losango(.044*k,.050*k),M,fc,.016); estrela(g,(0,0),losango(.026*k,.030*k),lambda x,z_,h:M(x,z_,h+.010),gema or 'ouro',.014,claro=1.2,escuro=.84)
    elif fiv=='sol': M=no_corpo(g,o,(0,-1,0)); sol(g,M,(0,0),.075*k,fc,gema or 'ouro',h=.016)
    return o
def traco(g,M,P,cl,larg=.012,h=.006,fecha=0):
    """risco em relevo por pontos (x,z) em cima de M"""
    T=[M(x,z,.002) for x,z in P]; N=[un(M(x,z,.03)[0]-M(x,z,0)[0]) for x,z in P]; Q=np.array([t[0] for t in T]); n=len(Q); d=np.array([Q[(i+1)%n]-Q[i-1] if fecha else Q[min(i+1,n-1)]-Q[max(i-1,0)] for i in range(n)]); V,F=fita(Q,N,np.cross(N,d),larg,h,fecha); K={k for t in T for k in t[1]}; I=list(range(n))+([0] if fecha else []); g.poe(V,F,cl,{k:np.repeat([T[i][1].get(k,0.) for i in I],4)[:len(V)] for k in K})
def xyz(g,ang,z,off): d=A(S(rad(ang)),-Co(rad(ang)),0); return g.c.raio(centro(g,z),d,off)[0],d
def _W(L): return {k:np.array([w.get(k,0.) for w in L]) for k in {k for w in L for k in w}}
def nM(M,x,z): return un(M(x,z,.03)[0]-M(x,z,.0)[0])
def risco(g,M,pts,w=.012,cl='metal',h=.006,n=1,perf=None,fecha=0,tom=1.,d=.5):
    """cordao em telhado ao longo de pts (x,z); n>1 arredonda; perf = afinamento"""
    P=np.array(pts,float)
    if n>1: P=curva(np.vstack([P,P[:1]]) if fecha else P,n)[0]
    elif fecha: P=np.vstack([P,P[:1]])
    k=len(P); w=w*np.interp(np.linspace(0,1,k),np.linspace(0,1,len(perf)),perf) if perf else np.full(k,w); Q=[M(x,z,0.) for x,z in P]; C=np.array([q[0] for q in Q]); N=np.array([nM(M,x,z) for x,z in P]); D=np.gradient(C,axis=0)
    if fecha: D[0]=D[-1]=C[1]-C[-2]
    V=[]
    for c,nn,dd,ww in zip(C,N,D,w): l=un(np.cross(nn,dd)); V+=[c-l*ww/2-nn*.003,c-l*ww*.16+nn*h,c+l*ww*.16+nn*h,c+l*ww/2-nn*.003]
    F=[(4*i+j,4*i+j+1,4*i+j+5,4*i+j+4) for i in range(k-1) for j in range(3)]; V=np.array(V); f=F[1]; F=F if np.cross(V[f[1]]-V[f[0]],V[f[2]]-V[f[0]])@N[0]>0 else [x[::-1] for x in F]; g.poe(V,F,cl,_W([q[1] for q in Q for _ in range(4)]),[tom*(.94,1.1,.86)[i%3] for i in range(len(F))])
def est(g,M,x,z,R,cl,h=.012,sobe=0.,**k): estrela(g,(x,z),R,(lambda a,b,c:M(a,b,c+sobe)) if sobe else M,cl,h,n=nM(M,x,z),**k)
def gema(g,M,x,z,a,b,cl='gema',mb='metal',h=.020): est(g,M,x,z,losango(a*1.55,b*1.45),mb,h*.55,.001,claro=1.1,escuro=.86); est(g,M,x,z,losango(a,b),cl,h*.9,h*.28,claro=1.2,escuro=.82)
def M2(M,d): return lambda x,z,h:M(x,z,h+d)
def colarinho(g,cl,barra,alt_=.085,ab=26,fora=.020,bico=0.,rx=.070,ry=.066,z=None,lb=.012,forro=None,n=12,cai=.030,y0=0.,rb=None):
    """gola em pe aberta na frente: ab = meia abertura em graus; fora = abre em cima; bico = altura extra (f(t 0 costas..1 ponta))"""
    z=z or ZN-.004; T=np.linspace(ab,360-ab,n+1); R=[]; bi=bico if callable(bico) else (lambda q:bico*q**3); fo=fora if callable(fora) else (lambda q:fora)
    for i in range(4):
        u=i/3; L=[]
        for a in T: q=abs(a-180)/(180-ab); f=Co(rad(a)); al=alt_+bi(q); k=fo(q)*u**1.3; L.append((S(rad(a))*((rb or rx)*(1-u)+rx*u+k),.012+y0-f*((rb or ry)*(1-u)+ry*u+k),z-cai*max(0,f)+al*u))
        R.append(L)
    R=np.array(R); nl,nc=R.shape[:2]; V,F=grade(R); f=F[0]; F=F if np.cross(V[f[1]]-V[f[0]],V[f[2]]-V[f[0]])@(V[f[0]]*A(1,1,0))>0 else [x[::-1] for x in F]; u=np.repeat(np.linspace(0,1,4),nc); W={'spine_03':.75-.3*u,'neck_01':.25+.3*u}; t=[1.07 if j%2 else .92 for i in range(3) for j in range(nc-1)]; g.poe(V,F,cl,W,t); Vi=(R-A(0,.012,0))*A(.965,.965,1)+A(0,.012,-.002); g.poe(Vi.reshape(-1,3),[x[::-1] for x in F],forro or cl,W,[q*.8 for q in t])
    if barra: beira(g,R,W,barra,lb,.005)
    return R
def no_membro(g,l,parte,off=.016,lado=(0,-1,0)):
    """M(x,t,h): t = fracao ao longo do osso, x = em volta (m), a partir do lado dado (descanso)"""
    b0,b1={'ante':('lowerarm_','hand_'),'canela':('calf_','foot_'),'braco':('upperarm_','lowerarm_')}[parte]; a,b=g.J[b0+l],g.J[b1+l]; d=un(b-a); n=un(A(*lado)-d*(A(*lado)@d)); s=np.cross(d,n); W={b0+l:1.}
    def M(x,t,h): r=.055; q=x/r; c=a+(b-a)*t; return g.c.raio(c,n*Co(q)+s*S(q),off+h,mx=.2)[0],W
    return M
CHAMA=[(0,0),(-.20,.06),(-.32,.24),(-.31,.42),(-.23,.58),(-.19,.42),(-.12,.38),(-.14,.58),(-.03,.76),(.05,.88),(.01,1.10),(.15,.92),(.19,.72),(.10,.55),(.13,.40),(.21,.46),(.22,.62),(.33,.42),(.32,.20),(.19,.05)]
GOTA=[(0,.09),(-.10,.18),(-.07,.32),(.02,.48),(.09,.30),(.09,.16)]
def chama2(g,M,x,z,k,cl='metal',miolo=None,h=.007,vira_x=1):
    """emblema de chama, em relevo: k = altura em metros"""
    f=lambda P:[(x+a*k*vira_x,z+b*k) for a,b in P]; n=nM(M,x,z+k*.4); relevo(g,f(CHAMA),M,cl,h,None,(x,),tuple(z+k*q for q in(.25,.5,.75)),n=n); miolo and relevo(g,f(GOTA),M2(M,h),miolo,.003,n=n)
def peito(g,off=.016): return no_peito(g,0.,0.,off)
def dorso(g,off=.016):
    def M(x,z,h): p=g.c.raio(A(x*.5,0,z),A(x*.5+1e-5,.16,0),off+h)[0]; return p,pesa(g,p)
    return M
def dois(g,M,P,w,cl='metal',h=.006,n=2,**k):
    """risco espelhado"""
    for s in(-1,1): risco(g,M,[(s*x,z) for x,z in P],w,cl,h,n,**k)
PESC=[((e*.082,0,0),(1,0,0),lambda C,e=e:(C[:,2]>1.47)&(C[:,2]<1.60)&(C[:,0]*e>0)&(np.abs(C[:,0])<.16)) for e in(-1,1)]+[((0,0,1.512),(0,0,1),lambda C:np.abs(C[:,0])<.083)]   # boca da gola: reta no pescoco e nos ombros
def blusa(g,cl,off=.015,z0=ZS-.03,zt=1.512,x=.172,cond=None,cf=None): return g.casca(lambda C:(np.abs(C[:,0])<x)&(C[:,2]>z0)&((C[:,2]<zt)|(np.abs(C[:,0])>.082))&(cond(C) if cond else True),off,cf or cl)
def calca(g,zb,cl='calca',folga=.012,tufo=.022,zt=ZS): g.casca(lambda C:(C[:,2]<zt)&(C[:,2]>zb-.03)&(np.abs(C[:,0])<.34),lambda V:folga+tufo*np.exp(-((V[:,2]-(zb+.07))/.055)**2),cl)
def bota(g,l,zb,cl,bico=None,boca=None,barra=None,salto_=None,off=.013,alt_=.07,abre=.014,lam=(),cll='metal',sola='sola'):
    s=1 if l=='l' else -1; g.casca(lambda C:(C[:,2]<zb)&(C[:,2]>.10)&(C[:,0]*s>0),off,cl); sapato_(g,l,cl,bico,sola,lam,cll); a,b=g.J['calf_'+l][2],g.J['foot_'+l][2]; t=(a-zb)/(a-b); salto_ and salto(g,l,salto_)
    if boca: cano(g,l,'canela',t-.02,t+alt_/(a-b),off+.012,boca,barra,.014,abre=abre,m=2)
    return t
def mao_f(g,cl='pele',luva=None):
    """mao aberta; luva = palma e 1a falange na cor da luva (dedos de fora)"""
    for l in 'lr':
        a=len(g.C); mao(g,l,'aberta',cl)
        if luva:
            C=g.C; i=a; C[a:a+26]=[luva]*26; i=a+26
            for n in(5,5,5,5,4): C[i:i+8]=[luva]*8; i+=(n-1)*8+2
def argola(g,c,r=.030,cl='ouro',esp=.0052):
    for s in(-1,1): o=c.m((.090*s,.006,.050)); P=[o+A(s*.006+.006*s*Co(t),S(t)*r*.9,-r*.6+Co(t)*r) for t in(TAU*i/10 for i in range(10))]; V,F=tubo(P,esp,5,1); g.poe(V,vira_(V,F),cl,CABE,[1.1 if i%2 else .88 for i in range(len(F))])
# ================================================= rosto: ousada, sobrancelha em asa, meio sorriso, sardas
def rosto(g,batom=None,sardas=1):
    c=Cara(g,'humano',1,larg=.99,queixo=.94,nariz=.84,labio=1.05); c.pele(labio=None); sup=c.sup
    def chapa(P,cl,o,tom=1.):
        P=np.array(P); V,F,_=plano_poli(P,(-.045,-.032,-.020,.020,.032,.045)); Q=np.array([sup(x,z,o) for x,z in V]); F=[f if np.cross(Q[f[1]]-Q[f[0]],Q[f[2]]-Q[f[0]])[1]<0 else f[::-1] for f in F]; c.poe(Q,F,cl,tom)
    el=lambda x,z,a,b,n=8:[(x+a*Co(TAU*i/n),z+b*S(TAU*i/n)) for i in range(n)]
    for s in(-1,1):
        m=lambda *L_:[(s*a,b) for a,b in L_]; d=.0022 if s>0 else 0.   # a sobrancelha esquerda dela sobe mais
        ol=m((.0135,.0972),(.0195,.1058),(.0305,.1108),(.0415,.1106),(.0515,.1062),(.0450,.0972),(.0330,.0928),(.0210,.0938)); chapa(ol,'brancoo',.0008)
        ix=s*.0318-.0012; chapa(L._clip(el(ix,.1022,.0102,.0112),ol),'iris2',.0014); chapa(L._clip(el(ix,.1004,.0080,.0084),ol),'iris',.0019); chapa(L._clip(el(ix,.1026,.0038,.0056,6),ol),'pupila',.0024); chapa(el(ix-.0032,.1060,.0023,.0023,6),'brancoo',.0029)
        chapa(m((.0112,.0955),(.0180,.1062),(.0305,.1115),(.0420,.1112),(.0520,.1066),(.0625,.1118),(.0540,.1150),(.0425,.1172),(.0300,.1172),(.0170,.1108)),'cilio',.0032)
        chapa(m((.0100,.1212),(.0125,.1276),(.0300,.1375+d),(.0480,.1428+d),(.0640,.1345+d),(.0470,.1368+d),(.0290,.1305+d)),'sobr',.0030)
        if sardas: [chapa(el(s*a,b,.0019,.0019,4),'sarda',.0012) for a,b in((.024,.0835),(.033,.0795),(.041,.0850),(.049,.0800),(.0165,.0790))]
    f=lambda x,z,o:sup(x,z,o); k=.0032   # meio sorriso: o canto esquerdo sobe
    U=[(-.0215,.0500),(-.0070,.0528),(0,.0508),(.0070,.0530),(.0230,.0500+k)]; M=[(-.0230,.0494),(-.009,.0446),(0,.0436),(.0095,.0450),(.0250,.0494+k)]; B=[(-.0190,.0466),(-.0090,.0350),(0,.0332),(.0095,.0354),(.0205,.0462+k)]
    for a,b,t,oa,ob in((U,M,.84,.0022,.0050),(M,B,1.10,.0052,.0018)): V,F=grade([[f(*p,oa) for p in a],[f(*p,ob) for p in b]]); c.poe(V,F,'labio',t)
    V,F=grade([[f(x*1.04,z+.0009,.0060) for x,z in M],[f(x*1.04,z-.0009,.0060) for x,z in M]]); c.poe(V,F,'risco'); c.orelhas(comp=.045); return c
# ================================================= cabelo ruivo em ondas largas, risca do lado esquerdo dela
PF=(.50,1.,1.10,1.,1.08,.95,.28); RX=.030
def _W3(z0,z1,z2,o1='cab2',o2='cab3'):
    def f(P): z=P[:,2]; a=sm((z0-z)/(z0-z1)); b=sm((z1-z)/(z1-z2)) if o2 else 0; return {'head':1-a,o1:a*(1-b),**({o2:a*b} if o2 else {})}
    return f
WT=_W3(.02,-.12,-.30); WFR=_W3(.05,-.10,0,'spine_03',None)
def fio(c,P,w,e=.024,cl='cabelo',W=None,n=None,**k):
    if W is not None:
        Q,_=curva(np.asarray(P,float),8); T=np.linspace(0,1,len(Q)); f=W; W=lambda u:f(np.array([[np.interp(t,T,Q[:,i]) for i in range(3)] for t in np.atleast_1d(u)]))
    c.fio(P,w,e,cl,W=W,n=n or max(6,len(P)*2-1),perfil=k.pop('perfil',PF),**k)
def ondas(x,y,z0,z1,amp,fase=0,dx=0.,dy=0.,passo=.088):
    k=max(2,int(round((z0-z1)/passo))); return [(x+dx*i/k+amp*(-1)**(i+fase),y+dy*i/k+.010*(-1)**(i+fase+1),z0+(z1-z0)*i/k) for i in range(k+1)]
def assenta(c,P,off,frente=0):
    """abaixo da nuca a mecha passa por fora das costas (ou do peito)"""
    o=[]
    for x,y,z in P:
        if z<-.045:
            w=c.m((x,0,z)); b=(c.g.c.raio(A(np.clip(w[0],-.12,.12),0,np.clip(w[2],1.12,1.49)),(0,-1 if frente else 1,0),off,mx=.35)[0][1]-c.o[1])/c.k; y=min(y,b) if frente else max(y,b)
        o.append((x,y,z))
    return o
def couro_cab(c,tras=1): c.calota('cabs',lambda C:(C[:,2]>.172+.25*np.maximum(0,-C[:,1]-.04))&(C[:,1]<.02)|((C[:,1]>.015)&(C[:,2]>.045))|((C[:,1]>-.03)&(C[:,2]>.118)),.007,.95)
def raiz(c,comp=-.30,off=.050,vol=1.,peito_=-.17,curto=0):
    """cabelo solto: onda grande que atravessa a testa, lados cheios, cascata nas costas. comp = ate onde desce (altura local)"""
    couro_cab(c); a=.020*vol; v=lambda x:x*vol
    F=[([(RX,-.062,.222),(.004,-.100,.236),(-.050,-.104,.220),(-.090,-.078,.172),(-.108,-.048,.112)],-.122,-.040,-.05,'cabc',.029,0),([(RX+.004,-.062,.220),(.066,-.090,.214),(.094,-.066,.166),(.104,-.042,.112)],.118,-.038,-.05,'cabc',.026,1)]
    for P,x,y,dy,cl,w,f in F: P=P+(ondas(x,y,.050,peito_,a,f,dx=-x*.10,dy=dy) if not curto else ondas(x*.98,y,.060,-.025,.012,f,dx=-x*.10,dy=-.01)); fio(c,assenta(c,P,off+.012,1),w,.020,cl,W=WFR,tom=1.02)
    fio(c,[(RX,-.048,.232),(.010,-.092,.256),(-.046,-.098,.248),(-.090,-.072,.204),(-.116,-.036,.140)],.026,.018,'cabelo',n=9)   # crista da onda
    LADO=[(-1,[(RX-.004,-.022,.246),(-.034,-.050,.272),(-.094,-.026,.236),(-.126,.010,.165)],.146,.036,.085,-.13,'cabelo',.042,1),(-1,[(RX-.006,.008,.252),(-.040,-.010,.280),(-.102,.014,.236),(-.136,.040,.150)],.160,.060,.070,-.20,'cabs',.044,0),(1,[(RX+.006,-.022,.244),(.074,-.044,.246),(.112,.000,.186)],.138,.036,.100,-.12,'cabelo',.040,0),(1,[(RX+.006,.010,.250),(.078,-.008,.256),(.124,.030,.180)],.155,.060,.090,-.19,'cabs',.044,1)]
    for s,P,x,y,z0,z1,cl,w,f in LADO: z1=z1 if not curto else .0+.02*f; x=v(x) if not curto else x*.88; fio(c,assenta(c,P+ondas(s*x,y,z0,z1,a,f,dx=s*.018 if not curto else -s*.02,dy=.06 if not curto else .02),off),w if not curto else w*.95,.028,cl,W=WT)
    for i,(x,cl,d) in enumerate(((-.108,'cabelo',.06),(-.056,'cabc',.02),(0,'cabelo',0),(.056,'cabs',.03),(.108,'cabelo',.05))): z1=comp+d if not curto else .005+d*.3; P=[(RX*.5+x*.15,.030,.256),(x*.72,.092,.232-.3*abs(x)*.3),(x,.132-.2*abs(x),.160)]+ondas(x*(1.18 if not curto else 1.05),.140-.2*abs(x),.085,z1,a,i%2,dx=x*.25,dy=.012 if not curto else -.02); fio(c,assenta(c,P,off+.022),.046,.030,cl,W=WT)
    for i,x in enumerate((-.140,-.084,-.028,.028,.084,.140)): z1=comp+.05+.05*(i%2) if not curto else .0; P=[(x*.5,.085,.205),(x*.82,.114-.15*abs(x),.120)]+ondas(x*1.05,.118-.15*abs(x),.050,z1,a*.9,(i+1)%2,dx=x*.25); fio(c,assenta(c,P,off),.044,.026,('cabs','cabelo')[i%3==1],W=WT,tom=.95)
# ================================================= fogo em blocos (origem = palma, z para cima; sem luz: a cor faz o volume)
def lingua(g,P,R,cls,W,n=6,gira=0):
    """lingua de fogo: cls = cores de baixo para cima; as faces alternam um degrau para dar plano"""
    Q,_=curva(np.c_[np.asarray(P,float),np.asarray(R,float)],3); m=len(Q); V,F=tubo(Q[:,:3],np.maximum(Q[:,3],.0015),n); F=vira_(V,F); C=[]
    for i in range(m-1):
        for j in range(n): t=(i+.5)/(m-1)*(len(cls)-1)+(.55 if (j+gira)%n in(0,3) else -.55 if (j+gira)%n in(1,4) else 0)*(.9 if i else .3); C.append(cls[int(np.clip(round(t),0,len(cls)-1))])
    g.poe(V,F,C+[cls[0],cls[-1]],W,1.)
F5=('fogo0','fogo0','fogo1','fogo1','fogo2','fogo3','fogo4'); F4=('fogo1','fogo2','fogo2','fogo3','fogo4'); F3=('fogo2','fogo3','fogo4')
def chama(g,W,s=1,k=1.,alta=1.,fagulhas=1):
    """chama de mao: corpo em S alto, linguas em volta que abrem e enrolam para cima"""
    q=lambda *P:[(s*x*k,y*k,z*k*alta+.012) for x,y,z in P]; r=lambda *R:[a*k for a in R]
    lingua(g,q((0,0,0),(-.010,0,.045),(.014,0,.110),(-.026,0,.185),(.026,-.004,.262),(-.012,0,.330),(.026,0,.405)),r(.030,.056,.060,.050,.036,.021,.001),F5,W,7)
    for x,y,d,h,R,c,gi in((.052,-.034,.060,.250,.038,F4,0),(-.058,-.022,-.055,.310,.040,F4,1),(.010,.056,.014,.275,.038,F4,2),(-.016,-.060,-.030,.195,.032,F4,1),(.052,.026,.065,.335,.032,F4,3),(-.046,.040,-.060,.225,.032,F4,0)):
        lingua(g,q((x*.35,y*.35,.008),(x*1.05,y*1.05,h*.24),(x*1.35+d*.20,y*1.35,h*.50),(x*.85+d*.40,y*.95,h*.76),(x*1.45+d*.85,y*1.3,h)),r(R*.6,R,R*.88,R*.55,.001),c,W,5,gi)
    if fagulhas:
        for x,y,z,R in((.085,.0,.265,.013),(-.078,.01,.320,.011),(.040,-.02,.405,.010)): p=A(*q((x,y,z))[0]); tuboo(g,[p-Z_*R*k*1.5,p,p+Z_*R*k*1.9],[.001,R*k,.001],'fogo3',W,4)
def duas(g,**k): chama(g,AR,1,**k); chama(g,AL,-1,**k)
def livro(g,ang,z,capa_='couro',emb=None,k=1.,off=.045,met='metal',e=.030): livro2(g,ang,z,capa_,met,.072*k,.092*k,e*k,off,None); return None
def munheca(g,l,cl='couro2',t0=.55,t1=.99,n=4,off=.006):
    a,b=JB['lowerarm_'+l],JB['hand_'+l]
    for i in range(n): t=t0+(t1-t0)*(i+.5)/n; volta(g,a+(b-a)*t,b-a,abs(b[0]-a[0])*(t1-t0)/n*1.1,cl,.010,off+.002*(i%2),12,{'lowerarm_'+l:1.},inc=.005*(1 if i%2 else -1),tom=(1.06,.88)[i%2])
def emb_livro(g,ang,z,k,off,f,e=.030):
    """desenho na capa do livro: f(M)"""
    d=A(S(rad(ang)),-Co(rad(ang)),0); q=g.c.raio(centro(g,z),d,off+e*k)[0]; W={'pelvis':.72,('thigh_l' if d[0]>0 else 'thigh_r'):.28}; u=un(A(0,0,1)+d*-.16); d=un(d-u*(d@u)); f(no_corpo(g,q+d*(e*k+.006),d,u,W))
NU=lambda x,y,z,p:'pele'
# ================================================= 1. Fagulha Errante
def ign0():
    """tunica vermelha de viajante, corpete de couro, calca larga e botas dobradas"""
    zb=.42; xm=X1+.105; g=corpo([alt(ZS),perna(zb)]+PESC+vcorte(1.395,1.32)+braco(xm),lambda x,y,z,p:'pele' if p=='A' or (p=='B' and abs(x)>xm) or z>1.36 and abs(x)<.16 else '')
    c=rosto(g); argola(g,c,.022); raiz(c); mao_f(g); duas(g)
    V_=lambda C:~((C[:,1]<0)&(C[:,2]>1.395+1.32*np.abs(C[:,0])))
    r=g.casca(lambda C:(np.abs(C[:,0])<xm)&(C[:,2]>ZS-.03)&((C[:,2]<1.512)|(np.abs(C[:,0])>.082))&V_(C),.014,'tun'); M=peito(g,.018); dois(g,M,[(.0,1.388),(.040,1.442),(.086,1.505)],.026,'barra',.008,1); dois(g,M,[(.0,1.400),(.0,1.330)],.014,'barra'); DM=dorso(g,.018); risco(g,DM,[(-.090,1.520),(-.045,1.505),(0,1.500),(.045,1.505),(.090,1.520)],.024,'barra',.008,1)
    for l in 'lr': s=1 if l=='l' else -1; a=g.J['upperarm_'+l]; volta(g,(s*(xm-.006),a[1],a[2]),(s,0,0),.030,'barra',.008,.014,14,{'upperarm_'+l:1.}); munheca(g,l)
    # corpete e cadarco
    g.casca(lambda C:(np.abs(C[:,0])<.19)&(C[:,2]>ZS+.000)&(C[:,2]<1.235),.026,'couro2'); M=peito(g,.030); [volta(g,centro(g,z),(0,0,1),.016,'couro',.008,.028,20) for z in(ZS+.006,1.232)]
    dois(g,M,[(.040,ZS+.01),(.040,1.225)],.016,'couro',n=1)
    for i in range(3): z=1.118+i*.036; risco(g,M2(M,.003),[(-.036,z),(.036,z+.030)],.009,'ouro',.004); risco(g,M2(M,.006),[(.036,z),(-.036,z+.030)],.009,'ouro',.004)
    calca(g,zb)
    for l in 'lr': bota(g,l,zb,'bota',boca='botac',alt_=.075,abre=.022)
    ab=.150
    for a0,a1,zf,pt,of in((26,154,.700,0,.022),(206,334,.700,0,.022),(148,212,.66,.03,.030)): R,W=vest(g,lambda a:zf-pt*(1-abs(a-180)/32),'tun',ab,(a0,a1),max(4,int((a1-a0)/13)),5,of,.006); beira(g,R,W,'barra',.026,.006,'bed')
    R,W=avental(g,25,.60,'tun','barra',ab,.034,.026,.075,n=4,m=6); chama2(g,M_pano(R,W),0,.625,.125,'ouro','tun')
    cinto2(g,1.052,.040,'couro',None,.040,'quadro'); livro2(g,-52,.945,'couro',emb=None,off=.060); 
    d=A(S(rad(-52)),-Co(rad(-52)),0)
    return g,cor(tun=(168,26,34),barra=(238,112,34),calca=(92,74,68),bota=(168,80,36),botac=(188,98,46)),MT,BR
# ------------------------------------------------ pecas das outras roupas
CIR=lambda r,n=8:[(r*Co(TAU*i/n),r*S(TAU*i/n)) for i in range(n)]
def rosca(g,M,x,z,r,cl,mb='metal',h=.016): est(g,M,x,z,CIR(r*1.34),mb,h*.6,.001,claro=1.08,escuro=.9); est(g,M,x,z,CIR(r),cl,h,h*.35,claro=1.15,escuro=.88)
def MR(c,off=.004): return lambda x,z,h:(c.m(c.sup(x,z,off+h)),CABE)
def diadema(c,gema_='gema',k=1.):
    M=MR(c); dois(c.g,M,[(.0,.143),(.020,.150),(.040,.158),(.062,.160)],.008*k,'metal',.006); dois(c.g,M,[(.012,.150),(.024,.163),(.040,.166)],.0055*k,'metal',.005); gema(c.g,M,0,.152,.0085*k,.0125*k,gema_,'metal',.012)
def corpete(g,cl,barra='metal',cf=None,off=.016,z0=ZS-.03,zc=None,sobe=.55,pico=.087,tras=.060,lb=.022):
    """corpete tomara que caia com decote em coracao"""
    zc=zc or S3+.040; r=g.casca(lambda C:(np.abs(C[:,0])<.185)&(C[:,2]>z0)&np.where(C[:,1]<.02,C[:,2]<np.minimum(zc+sobe*np.abs(C[:,0]),S3+pico),C[:,2]<S3+tras),off,cf or cl); barra and debrum(g,r,barra,lb,.008,fil=lambda P:P[:,2]>S3); return r
CORT=lambda zc=None,sobe=.55,pico=.087,tras=.060:vcorte(zc or S3+.040,sobe)+[((0,0,S3+pico),(0,0,1),lambda C:(C[:,1]<.03)&(np.abs(C[:,0])<.21)),((0,0,S3+tras),(0,0,1),lambda C:(C[:,1]>.0)&(np.abs(C[:,0])<.21))]
def na_coluna(R,W,ang,a0,a1): nc=np.array(R).shape[1]; return M_pano(R,W,int(round((ang-a0)/(a1-a0)*(nc-1))))
def M_capa(R,W,s=1):
    """M(x,z,h) em cima da capa (s=1 lado de fora, -1 forro)"""
    R=np.array(R); nl,nc=R.shape[:2]; W={k:np.asarray(v).reshape(nl,nc) for k,v in W.items()}; Z=R[:,nc//2,2]
    def M(x,z,h):
        i=int(np.clip(np.searchsorted(-Z,-z)-1,0,nl-2)); t=float(np.clip((Z[i]-z)/(Z[i]-Z[i+1]),0,1)); C=R[i]*(1-t)+R[i+1]*t; j=int(np.clip(np.searchsorted(C[:,0],x)-1,0,nc-2)); q=float(np.clip((x-C[j,0])/(C[j+1,0]-C[j,0]),0,1)); p=C[j]*(1-q)+C[j+1]*q; f=lambda v:(v[i,j]*(1-q)+v[i,j+1]*q)*(1-t)+(v[i+1,j]*(1-q)+v[i+1,j+1]*q)*t; return A(x,p[1]+s*(h+.014),z),{k:float(f(v)) for k,v in W.items()}
    return M
def capa_g(g,cl,forro,comp=1.30,w0=.225,w1=.56,chamas=None,bicos=None,lb=.045,off=.075,enfeite=None):
    R,W=manto(g,cl,'metal',forro,comp=comp,w0=w0,w1=w1,lb=lb,off=off,prega=.024,m=8,n=12,bicos=bicos,y1=.03)
    if chamas:
        zb=np.array(R)[-1,:,2].mean()
        for s in(1,-1):
            M=M_capa(R,W,s); [chama2(g,M,e*w1*.66,zb+lb+.035,chamas,'metal',cl if s>0 else forro,.006,-e*s) for e in(-1,1)]
    return R,W
def M_omb(g,l,ret,r,f=52,t=-38,h=.010):
    """M em cima da ombreira de lyandra_base.ombreira"""
    o,X,Z,_=ret; k=RACA['m']**.6; r=A(*r)*k; d=X*Co(rad(t))*S(rad(f))*r[0]+Y_*S(rad(t))*S(rad(f))*r[1]+Z*Co(rad(f))*r[2]; n=un(X*Co(rad(t))*S(rad(f))/r[0]+Y_*S(rad(t))*S(rad(f))/r[1]+Z*Co(rad(f))/r[2]); return no_corpo(g,o+d+n*h,n,W={'clavicle_'+l:.62,'upperarm_'+l:.38}),o+d+n*h,n,X,Z
def cristal_p(g,q,W,comp=.13,r=.022,cl='cristal'):
    """cristal pendurado por uma argola"""
    q=A(*q); tuboo(g,[q+A(0,Co(t)*.016,S(t)*.016) for t in(TAU*i/7 for i in range(8))],.005,'metal',W,4); a=q-Z_*.016; tuboo(g,[a,a-Z_*.016],[.007,.014],'metal',W,5); tuboo(g,[a-Z_*.014,a-Z_*(.014+comp*.28),a-Z_*(.014+comp)],[r*.55,r,.001],cl,W,5,[(1.18,.86,1.04,.78,1.)[i%5] for i in range(12)])
def quilha(g,l,pts,w=.018,cl='metal',off=.018): risco(g,no_membro(g,l,'canela',off),pts,w,cl,.008)
def coxa_faixa(g,l,z,larg,cl,barra=None,off=.014):
    th,kn=g.J['thigh_'+l],g.J['calf_'+l]; t=(th[2]-z)/(th[2]-kn[2]); o=th+(kn-th)*t; W={'thigh_'+l:1.}; volta(g,o,(0,0,1),larg,cl,.010,off,14,W,mx=.2)
    if barra: [volta(g,o+Z_*e*larg*.5,(0,0,1),.013,barra,.013,off,14,W,mx=.2) for e in(-1,1)]
    return o,W
def lamina_fogo(g,o,d,n,l,w,W,cl='metal'): folha(g,o,d,n,l,w,cl,W,-.18)
# ================================================= penteados
def curto(c): raiz(c,curto=1,vol=.9)
def puxa(c,alvo,cls=('cabelo','cabs'),n=9,wd=.030):
    """todo o cabelo puxado para alvo"""
    couro_cab(c)
    for i in range(n):
        a=-1+2*i/(n-1); x=S(a*1.5)*.088; y=.050+.060*Co(a*1.5); fio(c,[(x,y-.016,.046+.03*abs(a)),(x*1.12,y+.008,.110),(x*.62+alvo[0]*.38,(y+alvo[1])/2+.008,(.180+alvo[2])/2),alvo],wd,.016,cls[i%2],perfil=(.6,1.,1.,.9,.6))
    for s,P,w,cl in((-1,[(RX,-.062,.220),(-.004,-.106,.240),(-.060,-.100,.222),(-.100,-.050,.190),(-.098,.020,.190)],.030,'cabc'),(1,[(RX+.004,-.062,.220),(.066,-.088,.214),(.096,-.045,.180),(.098,.020,.170)],.028,'cabc'),(-1,[(RX-.002,-.040,.238),(-.020,-.070,.262),(-.072,-.050,.252),(-.090,.010,.228)],.034,'cabelo'),(1,[(RX+.004,-.040,.238),(.060,-.058,.244),(.086,-.010,.224),(.080,.040,.208)],.032,'cabelo'),(-1,[(RX-.006,-.014,.250),(-.020,-.010,.272),(-.040,.030,.262)],.036,'cabelo'),(1,[(RX+.004,-.014,.250),(.050,-.006,.262),(.046,.040,.250)],.034,'cabs')): P=P+[tuple((A(*P[-1])+A(*alvo))/2+A(0,.0,.020)),alvo]; fio(c,P,w,.020,cl,perfil=(.5,1.,1.08,1.,.9,.6))
def franjas(c,z=.0):
    """duas mechas soltas que emolduram o rosto"""
    for s,P,w in((-1,[(RX-.01,-.062,.228),(-.046,-.100,.232),(-.098,-.070,.172),(-.118,-.040,.105),(-.124,-.030,.050),(-.140,-.022,z)],.019),(1,[(RX+.01,-.062,.228),(.082,-.084,.212),(.108,-.052,.154),(.120,-.036,.095),(.126,-.028,.045),(.142,-.020,z+.01)],.018)): fio(c,P,w,.016,'cabc',perfil=(.4,.95,1.,1.,.9,.2))
def coque(c):
    """coque alto em voltas, mechas soltas e grampo de chama"""
    g=c.g; no=(0,.062,.250); puxa(c,no); franjas(c,-.005)
    for z,r,w,cl,f in((.262,.060,.030,'cabs',0),(.292,.056,.032,'cabelo',1.),(.326,.040,.030,'cabc',2.)):
        for k in range(3): a0=f+k*TAU/3; P=[(r*S(a0+t),.066+r*Co(a0+t),z+.012*S(3*t+f)) for t in np.linspace(0,TAU/3*1.25,6)]; c.fio(P,w,.030,cl,n=8,fora=(S(a0+1.3)*.8,Co(a0+1.3)*.8,.5),perfil=(.45,1.,1.1,1.,.45))
    fio(c,[(-.03,.03,.338),(0,.070,.366),(.03,.10,.338)],.034,.026,'cabc',n=6,perfil=(.5,1.,1.,.5)); fio(c,[(.00,.10,.350),(.005,.066,.368),(-.01,.03,.345)],.024,.022,'cabelo',n=6,perfil=(.5,1.,1.,.5))
    o=c.m((-.080,.010,.318)); d=un(A(-.90,-.35,.22)); tuboo(g,[c.m((.06,.10,.285)),o],[.006,.008],'metal',CABE,5); N=un(A(-.25,-1,.25)); W=CABE
    X=d; M=fixo_(o,N,X); chama2(g,M,0,-.005,.090,'metal','gema',.008); chama2(g,lambda x,z,h:(A(*M(x,z,-h)[0]),W),0,-.005,.090,'metal',None,.006)
def fixo_(o,n,up,W=CABE): X,U,N=eixos_(n,up); o=A(*o); return lambda x,z,h:(o+X*x+U*z+N*h,W)
def rabo_(c):
    """rabo de cavalo alto, cheio e ondulado, laco azul e ouro"""
    g=c.g; no=A(0,.088,.236); puxa(c,tuple(no)); franjas(c,-.02); W0={'head':.85,'cab1':.15}; tuboo(g,[c.m(no+A(0,-.020,-.012)),c.m(no+A(0,.008,.014)),c.m(no+A(0,.028,.034))],[.040,.047,.040],'metal',W0,8)
    def W(P): a=sm((np.linalg.norm(P-no,axis=1)-.02)/.09); b=sm((.20-P[:,2])/.14)*sm((P[:,1]-.12)/.05); d=sm((-.02-P[:,2])/.20); return {'head':1-a,'cab1':a*(1-b),'cab2':a*b*(1-d),'cab3':a*b*d}
    for i,(x,y1,z1,y2,zf,w,cl) in enumerate(((0,.170,.325,.250,-.42,.046,'cabelo'),(-.050,.160,.312,.232,-.36,.042,'cabc'),(.050,.160,.312,.232,-.34,.042,'cabelo'),(-.085,.140,.280,.205,-.27,.038,'cabelo'),(.085,.140,.280,.205,-.28,.038,'cabs'),(0,.130,.275,.185,-.34,.050,'cabs'),(.026,.180,.330,.262,-.30,.034,'cabc'),(-.028,.178,.330,.258,-.38,.034,'cabelo'))):
        b=.030; P=[no+A(x*.15,.010,.012),(x*.65,y1,z1),(x*1.05-b*.3,y2,.215),(x*1.25+b,y2+.020,.070),(x*1.15-b,y2,-.075),(x*1.05+b,y2+.020,zf*.60),(x*.6-b*.6,y2+.035,zf)]; fio(c,P,w,.034,cl,W=W,n=14,fora=(x*4,.8,.2),perfil=(.40,.95,1.1,1.,1.08,.88,.16))
# ================================================= 2. Senhora das Chamas
def ign():
    """tomara que caia rubi e ouro, saia comprida aberta na frente, botas ate o joelho"""
    zb=.505; g=corpo([alt(ZS),perna(.865)]+CORT(),lambda x,y,z,p:'pele' if p in 'AB' or (p=='T' and z>S3) else '' if p=='T' and z>ZS else 'ameixa' if z>.865 else 'pele')
    c=rosto(g); argola(g,c,.034); raiz(c,-.34,.030,1.06); mao_f(g); duas(g); corpete(g,'tun'); M=peito(g,.020)
    dois(g,M,[(.0,S3-.030),(.036,S3-.050),(.082,S3-.036),(.118,S3+.010),(.138,S3+.055)],.016); dois(g,M,[(.010,S3-.045),(.046,S3-.095),(.040,ZS+.060),(.022,ZS+.018)],.015); dois(g,M,[(.100,S3-.050),(.098,S3-.11),(.112,ZS+.03)],.012); est(g,M,0,S3-.035,losango(.017,.030),'metal',.012)
    MP=peito(g,.010); dois(g,MP,[(.0,S3+.128),(.040,S3+.165),(.074,1.515)],.024,'couro2',.008,1); dois(g,M2(MP,.005),[(.0,S3+.128),(.040,S3+.165),(.074,1.515)],.006,'metal',.006,1); gema(g,MP,0,S3+.126,.020,.024,'gema','metal',.022)
    cano(g,'r','braco',.44,.72,.010,'ameixa','metal',.020)
    for l in 'lr': cano(g,l,'ante',.50,.985,.010,'ameixa','metal',.022,abre=.006)
    ab=.240
    for a0,a1 in((40,180),(180,320)):
        R,W=vest(g,lambda a:.185-.085*math.exp(-((min(a,360-a)-58)/20)**2),lambda a,u,j:'saiam' if j%4==1 else 'tun',ab,(a0,a1),14,8,.020,.014,(('metal',.045),)); beira(g,R,W,'metal',.036,.007,'e' if a0==40 else 'd'); an=63 if a0==40 else 297; chama2(g,na_coluna(R,W,an,a0,a1),0,.200,.215,'metal','tun',.008)
    R,W=avental(g,11.5,.52,'tun','metal',ab,.040,.028,.105,m=7); chama2(g,M_pano(R,W),0,.535,.235,'metal','tun',.008)
    o,W=coxa_faixa(g,'r',.740,.062,'ameixa','metal'); q=g.c.raio(o,(-.25,-1,0),.030,mx=.2)[0]; placa(g,q,(-.25,-1,0),Z_,.030,.040,'ameixa','metal',CHAPA,.010,W)
    cinto2(g,1.085,.060,'couro',None,.026); cinto2(g,1.040,.050,'couro2','metal',.048); q=g.c.raio(centro(g,1.060),(0,-1,0),.066)[0]; gema(g,no_corpo(g,q,(0,-1,0)),0,0,.040,.050,'gema','metal',.032)
    for an in(-28,30): q,d=xyz(g,an,1.085,.042); placa(g,q,d,Z_,.024,.034,'couro','metal',CHAPA,.010)
    livro2(g,-56,.925,'ameixa',w=.082,h=.104,e=.032,off=.085,emb=None); emb_livro(g,-56,.925,1.,.085,lambda M:chama2(g,M,0,-.062,.125,'metal','ameixa',.005),.032)
    for l in 'lr':
        bota(g,l,zb,'ameixa',bico='metal',lam=LAM,salto_='ameixa'); quilha(g,l,[(-.070,-.04),(-.034,.02),(0,.13),(.034,.02),(.070,-.04)],.024); quilha(g,l,[(-.060,.10),(0,.25),(.060,.10)],.016); quilha(g,l,[(-.060,.66),(0,.78),(.060,.66)],.022); quilha(g,l,[(-.060,.80),(0,.92),(.060,.80)],.022); volta(g,(JB['calf_'+l][0],JB['calf_'+l][1]+.012,zb-.008),(0,0,1),.022,'metal',.010,.015,14,{'calf_'+l:1.})
    return g,cor(tun=(158,24,38),saiam=(184,40,84),ameixa=(82,48,62),gema=(232,44,40),couro=(150,82,48)),MT,BR
# ================================================= 3. Chama Estelar
def igna():
    """branco, ouro e ameixa; cabelo curto, fogo azul, manto comprido e botas ate a coxa"""
    z1=1.005; zt=.745; zb0=S3-.062; g=corpo([alt(z1),alt(zb0,.2),perna(.885),perna(zt)]+PESC+vcorte(S3+.085,1.15),lambda x,y,z,p:'pele' if p=='A' or z>1.40 and abs(x)<.16 else '' if p=='B' or (p=='T' and z>zb0) else 'pele' if p=='T' and z>z1 else 'branco' if z>.885 else 'pele' if z>zt else 'pele')
    c=rosto(g); argola(g,c,.026); curto(c); diadema(c,'ouro'); mao_f(g); duas(g,alta=1.08)
    r=blusa(g,'branco',.018,zb0,1.512,.172,lambda C:~((C[:,1]<0)&(C[:,2]>S3+.085+1.15*np.abs(C[:,0])))); debrum(g,r,'metal',.022,.008,fil=lambda P:P[:,2]<S3-.03); M=peito(g,.022)
    dois(g,M,[(.0,S3+.078),(.040,S3+.126),(.084,1.505)],.020,'metal',.008,1); dois(g,M,[(.014,S3-.050),(.050,S3-.040),(.100,S3-.010),(.110,S3+.050),(.070,S3+.052),(.040,S3+.024)],.014); rosca(g,M,0,S3+.045,.030,'gema','metal',.024)
    est(g,M,0,S3-.045,[(-.045,-.020),(.045,-.020),(.045,.018),(-.045,.018)],'couro2',.010); [est(g,M2(M,.006),s*.034,S3-.045,CIR(.008,6),'ouro',.008) for s in(-1,1)]
    colarinho(g,'ameixa','metal',alt_=.085,ab=40,fora=.055,bico=.060,forro='ameixac',lb=.016)
    for l in 'lr':
        r_=(.150,.135,.108); ombreira(g,l,2,r_,'branco','metal',inc=16,desce=.060,lb=.022,bico=.16,off=(.0,0,.012))
        manga(g,l,[(.10,.070,0),(.50,.068,0),(.90,.070,.010),(1.20,.084,.040),(1.42,.094,.085)],'ameixa','metal',.020,forro='ameixac'); cano(g,l,'ante',.50,.985,.014,'metal','ouro2',.016,abre=.012)
    ab=.240
    for s in(-1,1):
        rg=lambda a,b:tuple(sorted((s*a,s*b)))
        R,W=vest(g,lambda a:.15-.055*math.exp(-((abs(a)-74)/10)**2),'ameixa',ab,rg(66,118),5,8,.018,.012,(('metal',.040),),z0=z1-.02); beira(g,R,W,'metal',.030,.006,'ed'); Mp=na_coluna(R,W,s*80,*rg(66,118)); [lamina_fogo(g,Mp(-s*.050,z,.004)[0],(s*.55,-.3,.75),(s*.9,-.5,0),.085,.018,Mp(-s*.05,z,0)[1]) for z in(.22,.29,.36)]
        for la,zf,of in((52,.800,.030),(44,.865,.044)): R,W=vest(g,lambda a,zf=zf,la=la:zf+.060*((abs(a)-62)/la)**2,'branco',.16,rg(62-la*.62,62+la*.9),6,3,of,.0,(('metal',.018),),z0=z1+.012); beira(g,R,W,'metal',.016,.006,'ed')
    R,W=avental(g,9.5,.43,'branco','metal',ab,.052,.020,.02,m=8,z0=z1+.010); Mp=M_pano(R,W)
    for z,rr,cl in((.895,.040,'g1'),(.790,.032,'g2'),(.700,.030,'g2'),(.622,.019,'gema')): rosca(g,Mp,0,z,rr,cl,'metal',.022)
    p,w=Mp(0,.415,.012); tuboo(g,[p+Z_*.032,p+Z_*.014,p-Z_*.014,p-Z_*.032],[.014,.033,.033,.014],'perola',w,8); tuboo(g,[p-Z_*.026,p-Z_*.075,p-Z_*.16],[.010,.026,.001],'branco',w,5)
    volta(g,centro(g,z1),(0,0,1),.020,'metal',.012,.014,22); dois(g,peito(g,.016),[(.0,z1-.028),(.060,z1-.012),(.120,z1+.020)],.018,'metal',.008)
    for l in 'lr':
        bota(g,l,zt,'ameixac',bico=None,salto_='metal',sola='metal',off=.011); coxa_faixa(g,l,zt-.022,.040,'ouro2','metal',.012); quilha(g,l,[(0,1.02),(0,.60),(0,.30),(.036,.10),(.052,-.02)],.016); quilha(g,l,[(0,.30),(-.036,.10),(-.052,-.02)],.016); J=g.J; f=J['foot_'+l]; volta(g,A(f[0],f[1]-.03,.075),un((0,-.5,1)),.016,'metal',.010,.026,12,{'foot_'+l:1.},mx=.2)
    capa_g(g,'ameixa','ameixac',1.34,.225,.60,chamas=.20)
    return g,cor(branco=(240,232,226),ameixa=(104,28,72),ameixac=(84,34,62),perola=(222,206,236),g1=(84,216,168),g2=(246,140,34),gema=(216,30,40),ouro2=(186,126,36),fogo0=(238,255,255),fogo1=(160,244,255),fogo2=(70,212,252),fogo3=(28,152,238),fogo4=(22,92,196)),dict(MT,ouro2=.7),BR
# ================================================= 4. Chama Carmesim
def ignc():
    """carmesim e negro: corpete, saias sobrepostas, manto enorme de chamas, tiara"""
    g=corpo([alt(ZS),alt(S3-.062,.2),perna(.21)]+CORT(),lambda x,y,z,p:'pele' if p in 'AB' or (p=='T' and z>S3) else '' if p=='T' and z>ZS else 'preto')
    c=rosto(g); argola(g,c,.026); raiz(c,-.30,.085,1.05); diadema(c,'gema',1.25); mao_f(g); duas(g,alta=1.12)
    corpete(g,'tun',cf=lambda q:'tun' if q[2]>S3-.062 else 'preto'); M=peito(g,.020)
    dois(g,M,[(.0,S3-.052),(.040,S3-.070),(.088,S3-.056),(.125,S3-.010),(.142,S3+.050)],.017); dois(g,M,[(.012,ZS+.01),(.030,ZS+.06),(.020,ZS+.11)],.011); dois(g,M,[(.030,ZS+.05),(.070,ZS+.085),(.062,ZS+.125),(.084,ZS+.155)],.012); dois(g,M,[(.110,ZS+.02),(.100,ZS+.08),(.118,ZS+.13)],.011); gema(g,M,0,S3-.010,.021,.036,'gema','metal',.024)
    colarinho(g,'tun','metal',alt_=.070,ab=52,fora=.040,bico=.030,forro='tune',lb=.014)
    for l in 'lr':
        s=1 if l=='l' else -1; r_=(.148,.134,.106); ret=ombreira(g,l,2,r_,'preto','metal',inc=16,desce=.058,lb=.024,bico=.12,off=(.0,0,.014)); Mo,p,n,X,Z=M_omb(g,l,ret,r_,58,-30); gema(g,Mo,0,0,.020,.028,'gema','metal',.018); W={'clavicle_'+l:.62,'upperarm_'+l:.38}
        for t,L_ in((-62,.10),(0,.12),(50,.10)): _,p,n,X,Z=M_omb(g,l,ret,r_,40,t); folha(g,p,un(X*.7+Z*.8+Y_*S(rad(t))*.3),n,L_,.022,'metal',W,-.25)
        manga(g,l,[(.10,.078,0),(.40,.082,.01),(.66,.090,.03)],'tun','metal',.016,forro='tune')
        cano(g,l,'ante',.42,.985,.012,'couro2','metal',.020,abre=.010); Mb=no_membro(g,l,'ante',.016,(0,0,1)); risco(g,Mb,[(.0,.52),(.022,.62),(-.018,.74),(.012,.88)],.013,'metal',.007,2)
    ab=.215
    vest(g,.34,'tune',ab,(88,272),14,7,.018,.012,(('metal',.030),))
    for s in(-1,1):
        for a0,a1,z0_,z1_,of in((10,104,.800,.400,.026),(12,98,.880,.560,.040),(14,88,.955,.730,.054)):
            T=tuple(sorted((s*a0,s*a1))); f=lambda a,a0=a0,a1=a1,z0_=z0_,z1_=z1_:z0_+(z1_-z0_)*sm((abs(a)-a0)/(a1-a0)*.92+.05); R,W=vest(g,f,'tun',ab,T,7,5,of,.006,(('metal',.022),),tom=1.-.04*(of<.03)); beira(g,R,W,'metal',.016,.006,'ed')
    R,W=avental(g,11.5,.37,'tun','metal',ab,.070,.026,.095,m=8); chama2(g,M_pano(R,W),0,.400,.235,'metal','tun',.008)
    M=peito(g,.040); dois(g,M,[(.0,ZS-.050),(.060,ZS-.005),(.125,ZS+.045)],.024,'metal',.010,1); volta(g,centro(g,ZS+.012),(0,0,1),.030,'metal',.012,.026,20,ang=(-20,200)); gema(g,M,0,ZS-.022,.018,.032,'gema','metal',.020)
    for l in 'lr':
        bota(g,l,.205,'vinho',bico=None,salto_='metal',sola='vinho',off=.014); volta(g,(JB['foot_'+l][0],JB['foot_'+l][1]+.010,.200),(0,0,1),.020,'metal',.010,.016,12,{'calf_'+l:.7,'foot_'+l:.3}); f=JB['foot_'+l]; risco(g,lambda x,z,h:(A(f[0]+x,f[1]-.036-z,.014+np.interp(z,[0,.055,.11,.16,.212,.248],[.170,.124,.090,.072,.056,.040])+h),{'foot_'+l:.4,'ball_'+l:.6}),[(0,.02),(0,.10),(0,.17),(0,.235)],.016,'metal',.006)
        quilha(g,l,[(0,.14),(.0,.40),(.0,.72)],.014,off=.008); quilha(g,l,[(-.050,.62),(0,.78),(.050,.62)],.016,off=.008); quilha(g,l,[(-.045,-.06),(-.052,.10),(-.020,.26)],.014,off=.008); quilha(g,l,[(.045,-.06),(.052,.10),(.020,.26)],.014,off=.008); coxa_faixa(g,l,.575,.022,'metal',None,.008); k=g.J['calf_'+l]; q=g.c.raio(k,(0,-1,0),.024,mx=.2)[0]; gema(g,no_corpo(g,q,(0,-1,0),W={'calf_'+l:.6,'thigh_'+l:.4}),0,0,.030,.046,'gema','metal',.030)
    capa_g(g,'tun','tune',1.36,.235,.62,chamas=.24,bicos=lambda j:.05*(j%4==2))
    return g,cor(tun=(160,18,30),tune=(104,14,26),preto=(54,38,40),vinho=(120,24,34),gema=(228,34,34),labio=(132,34,40),couro2=(92,50,34)),MT,BR
# ================================================= 5. Rosa de Fogo
def ignr():
    """vestido de baile em ouro e vinho, coque com grampo de chama, luvas e botas de verniz"""
    zt=.765; xl=X1+.13; g=corpo([alt(ZS),perna(.90),perna(zt)]+CORT(S3+.030,.70,.090,.050)+braco(xl),lambda x,y,z,p:('verniz' if abs(x)>xl else 'pele') if p in 'AB' else 'pele' if p=='T' and z>S3 else '' if p=='T' and z>ZS+.01 else 'tune' if z>.90 and abs(x)<.085 else 'pele')
    c=rosto(g); argola(g,c,.024); coque(c); mao_f(g,luva='verniz'); duas(g,alta=1.05)
    corpete(g,'tun',zc=S3+.030,sobe=.70,pico=.090,tras=.050,lb=.030); M=peito(g,.020)
    dois(g,M,[(.0,S3-.045),(.034,S3-.010),(.080,S3-.030),(.118,S3+.030)],.018); dois(g,M,[(.0,S3-.065),(.044,S3-.060),(.088,S3-.085),(.070,S3-.125),(.094,ZS+.055)],.016); dois(g,M,[(.0,ZS+.085),(.040,ZS+.060),(.060,ZS+.015)],.015); dois(g,M,[(.030,ZS+.15),(.024,ZS+.10),(.050,ZS+.095)],.010); gema(g,M,0,S3-.030,.020,.032,'gema','metal',.022)
    MP=peito(g,.014); z=S3+.160; risco(g,MP,[(-.145,z+.018),(-.08,z+.006),(0,z),(.08,z+.006),(.145,z+.018)],.034,'preto',.009,1); [risco(g,M2(MP,.003),[(x,z-.016),(x,z+.022)],.009,'metal',.009) for x in(-.085,-.045,.045,.085)]; est(g,M2(MP,.006),0,z,[(-.028,0),(0,.020),(.028,0),(0,-.020)],'metal',.010)
    for l in 'lr':
        s=1 if l=='l' else -1; r_=(.150,.136,.108); ret=ombreira(g,l,2,r_,'tun','metal',inc=14,desce=.058,lb=.030,bico=.14,off=(.0,0,.012)); W={'clavicle_'+l:.62,'upperarm_'+l:.38}; Mo,p,n,X,Z=M_omb(g,l,ret,r_,50,-20); risco(g,Mo,[(-.042,-.030),(-.046,.018),(-.008,.036),(.022,.012),(.004,-.010)],.014,'metal',.008,2); risco(g,Mo,[(.016,-.040),(.046,-.016),(.052,.022)],.012,'metal',.007,2)
        for t in(-55,0,55): _,p,n,X,Z=M_omb(g,l,ret,r_,34,t); folha(g,p,un(X*.45+Z*.9),n,.085,.020,'metal',W,-.2)
        cano(g,l,'ante',.40,.985,.014,'metal','ouro2',.018,abre=.020); Mb=no_membro(g,l,'ante',.018,(0,-.5,1)); q,w=Mb(0,.70,.0); gema(g,no_corpo(g,q,(0,-.5,1),(s,0,0),w),0,0,.024,.034,'gema','ouro2',.016)
        tuboo(g,[g.J['upperarm_'+l]+A(s*xl-g.J['upperarm_'+l][0]+Co(0)*0,S(t)*.060,Co(t)*.060-.004) for t in np.linspace(0,TAU,9)],.007,'preto',{'upperarm_'+l:1.},4)
    ab=.215
    vest(g,.095,'tune',ab,(138,222),8,8,.020,.012,(('metal',.030),)); 
    for s in(-1,1):
        T=tuple(sorted((s*104,s*146))); R,W=vest(g,.105,'tun',ab,T,4,8,.030,.008,(('metal',.030),)); beira(g,R,W,'metal',.022,.006,'ed')
        for z,i_ in((1.060,-.030),(1.025,-.040),(.985,-.055)): a0,a1=(-62,62); volta(g,centro(g,z),(0,0,1),.012,'ouro',.009,.008,10,None,ang=(a0,a1) if s>0 else (180-62,180+62),inc=0.) if i_ else 0
    R,W=avental(g,14,.085,'tun','metal',ab,.034,.030,.0,m=9,n=6,z0=ZS+.015); Mp=M_pano(R,W)
    for sg in(-1,1): risco(g,Mp,[(sg*.050,.985),(sg*.030,.93),(0,.86)],.016,'metal',.007,2); risco(g,Mp,[(sg*.0,.700),(sg*.070,.520),(0,.340),(-sg*.090,.160)],.015,'metal',.007,3); risco(g,Mp,[(sg*.045,.74),(sg*.060,.62),(sg*.020,.50)],.010,'metal',.006,2)
    gema(g,Mp,0,.790,.024,.046,'gema','metal',.024)
    for l in 'lr':
        s=1 if l=='l' else -1; bota(g,l,zt,'verniz',salto_='metal',sola='metal',off=.011); coxa_faixa(g,l,zt-.008,.020,'preto',None,.012); f=g.J['foot_'+l]
        for a,L_,y,z in((.0,.17,-.020,.110),(.25,.14,.014,.100),(-.28,.12,-.055,.095)): folha(g,(f[0]+s*.050,f[1]+y,z),(s*.05,-a,1),(s,-.1,.05),L_,.022,'metal',{'calf_'+l:.5,'foot_'+l:.5},-.06)
    return g,cor(tun=(132,16,30),tune=(104,12,28),preto=(42,30,32),verniz=(58,42,44),gema=(232,36,32),ouro2=(190,128,38)),dict(MT,verniz=.35,ouro2=.7),BR
# ================================================= 6. Feiticeira do Crepusculo
def ignv():
    """toga vinho sobre saia lilas, gola alta, cristais pendurados"""
    g=corpo([alt(ZS),perna(.30)]+PESC+vcorte(S3+.060,1.05),lambda x,y,z,p:'pele' if z>1.50 and abs(x)<.11 or (p=='A' and abs(x)>JB['hand_l'][0]-.03) else '' if p in 'TBA' or z>.45 else 'roxo')
    c=rosto(g); argola(g,c,.024); raiz(c,-.14,.060,.96); mao_f(g,luva='roxo'); duas(g)
    blusa(g,'lilas',.010,S3+.02,1.560,.15); blusa(g,'tun',.018,cond=lambda C:~((C[:,1]<0)&(C[:,2]>S3+.060+1.05*np.abs(C[:,0])))); M=peito(g,.022)
    dois(g,M,[(.0,S3+.055),(.050,S3+.110),(.090,S3+.155)],.020,'metal',.008,1); dois(g,M,[(.030,S3+.050),(.060,S3-.04),(.045,ZS+.04)],.014); dois(g,M,[(.085,S3+.080),(.105,S3-.03),(.092,ZS+.04)],.012); gema(g,M,0,S3+.075,.034,.046,'gema','metal',.030)
    colarinho(g,'roxo','metal',alt_=.090,ab=46,fora=.062,bico=.075,forro='roxoe',lb=.018)
    for l in 'lr':
        s=1 if l=='l' else -1; r_=(.176,.146,.106); ret=ombreira(g,l,1,r_,'tun','metal',inc=8,lb=.030,bico=.24,off=(.0,0,.014)); W={'clavicle_'+l:.62,'upperarm_'+l:.38}; Mo,p,n,X,Z=M_omb(g,l,ret,r_,56,0); risco(g,Mo,[(-.050,-.020),(-.030,.022),(.012,.018),(.030,-.014)],.014,'metal',.008,2); [folha(g,M_omb(g,l,ret,r_,72,t)[1],un(X*.5+Z*.9),M_omb(g,l,ret,r_,72,t)[2],.095,.022,'metal',W,-.25) for t in(-42,42)]
        ombro=g.J['upperarm_'+l]; cristal_p(g,ombro+A(s*.150,-.090,-.075),{'upperarm_'+l:1.},.11,.018)
        manga(g,l,[(.10,.066,0),(.40,.072,0),(.62,.060,0),(.90,.076,.008),(1.20,.092,.022),(1.45,.090,.024),(1.62,.060,.010),(1.68,.046,0)],'lilas',None); a=g.J['upperarm_'+l]; b=g.J['lowerarm_'+l]; o=a+(b-a)*.62; tuboo(g,[o-A(s*.022,0,0),o-A(s*.018,0,0),o+A(s*.018,0,0),o+A(s*.022,0,0)],[.062,.072,.072,.062],'metal',{'upperarm_'+l:1.},10)
        cano(g,l,'ante',.66,.99,.022,'metal','ouro2',.018,abre=.008); h=g.J['lowerarm_'+l]+(g.J['hand_'+l]-g.J['lowerarm_'+l])*.80; cristal_p(g,h-Z_*.066,{'lowerarm_'+l:1.},.15,.026)
    ab=.225
    vest(g,.115,'lilas',.205,(-62,62),12,8,.014,.016,(('metal',.030),)); R0_=.155
    for a0,a1 in((26,180),(180,334)):
        R,W=vest(g,lambda a:.110+.03*(min(a,360-a)<34),'tun',ab,(a0,a1),14,8,.022,.016,(('metal',.034),)); beira(g,R,W,'metal',.026,.007,'e' if a0==26 else 'd')
        an=46 if a0==26 else 314; Mp=na_coluna(R,W,an,a0,a1); sg=1 if a0==26 else -1; risco(g,Mp,[(-sg*.045,.20),(sg*.040,.27),(sg*.050,.36),(-sg*.005,.38),(.0,.32)],.014,'metal',.007,2)
        T=(18,122) if a0==26 else (238,342); f=lambda a:.800-.24*math.exp(-((min(a,360-a)-34)/20)**2)+.02*S(rad(a*6)); R,W=vest(g,f,'tun',ab,T,10,5,.044,.010,(('metal',.028),),tom=1.06); beira(g,R,W,'metal',.022,.006,'e' if a0==26 else 'd'); Mp=na_coluna(R,W,34 if a0==26 else 326,*T); risco(g,Mp,[(-sg*.030,.66),(sg*.026,.70),(.0,.77),(-sg*.022,.73)],.013,'metal',.007,2)
    vest(g,.72,'tun',ab,(120,240),8,4,.040,.010,(('metal',.028),),tom=1.06)
    R,W=avental(g,9.5,.27,'roxo','metal',ab,.040,.024,.080,m=8); Mp=M_pano(R,W); chama2(g,Mp,0,.345,.210,'metal','roxo',.008); risco(g,Mp,[(-.055,.345),(-.028,.315),(0,.340),(.028,.315),(.055,.345)],.013,'metal',.007)
    cinto2(g,ZS+.004,.062,'metal','ouro2',.030); q=g.c.raio(centro(g,ZS),(0,-1,0),.066)[0]; Mq=no_corpo(g,q,(0,-1,0)); gema(g,Mq,0,0,.040,.056,'gema','metal',.034); dois(g,M_pano(*vest(g,lambda a:.80-.09*(1-abs(a)/12),'lilas',ab,(-12,12),4,4,.052,0,z0=1.055)),[(.0,.740),(.042,.84),(.052,.95),(.050,1.03)],.022,'metal',.008,1)
    livro2(g,-58,.925,'couro',w=.080,h=.092,e=.034,off=.100,emb=None)
    for l in 'lr': bota(g,l,.28,'roxo',bico='metal',lam=LAM[:1],salto_='roxo')
    return g,cor(tun=(158,24,34),lilas=(196,160,214),roxo=(92,38,122),roxoe=(62,28,88),gema=(118,50,216),cristal=(206,172,246),ouro2=(190,128,38)),dict(MT,ouro2=.7),dict(BR,cristal=.25)
# ================================================= 7. Magistra do Leao
def chama_leao(g,W,s=1,k=1.):
    """cabeca de leao feita de fogo, olhando para a frente, com pescoco e juba em linguas"""
    q=lambda *P:[(s*x*k,y*k,z*k+.012) for x,y,z in P]; r=lambda *R:[a*k for a in R]; w=W
    lingua(g,q((0,0,0),(.014,-.020,.050),(-.012,.030,.110),(0,.040,.175),(0,.010,.235)),r(.022,.036,.052,.070,.060),('fogo2','fogo1','fogo1','fogo1','fogo2'),w,6)
    def caixa(P,cl,tom=1.): V,F=grade(P,1); m=len(P[0]); F=vira_(V,F+[tuple(range(m))[::-1],tuple((len(P)-1)*m+j for j in range(m))]); g.poe(np.array(V)*A(s,1,1)*k+A(0,0,.012),F if s>0 else [f[::-1] for f in F],[cl if isinstance(cl,str) else cl[(i//m) if i<len(F)-2 else (0 if i==len(F)-2 else -1)] for i in range(len(F))],w,[tom*(1.,.94,1.06,.9,1.06,.94)[i%6] for i in range(len(F))])
    an=lambda y,w_,z0,z1:[(w_*a,y,z0+(z1-z0)*b) for a,b in((-.55,0),(-1,.45),(-.6,1),(.6,1),(1,.45),(.55,0))]
    caixa([an(.060,.060,.185,.290),an(.0,.070,.185,.300),an(-.050,.058,.200,.290),an(-.085,.040,.215,.262),an(-.135,.034,.216,.250),an(-.150,.022,.220,.242)],('fogo2','fogo1','fogo1','fogo1','fogo2'))   # cranio e focinho
    caixa([an(-.010,.046,.160,.196),an(-.060,.038,.150,.176),an(-.112,.024,.146,.166)],('fogo2','fogo2'))   # queixo: boca aberta
    caixa([an(-.030,.030,.178,.204),an(-.095,.020,.172,.190)],'fogo4'); V=q((-.016,-.151,.244),(.016,-.151,.244),(0,-.155,.226)); g.poe(np.array(V),[(0,1,2),(2,1,0)],'escuro',w)
    for e in(-1,1):
        espinho(g,q((e*.018,-.136,.218))[0],q((e*.018,-.138,.186))[0],.008*k,'fogo0',w,4); espinho(g,q((e*.014,-.104,.164))[0],q((e*.014,-.106,.188))[0],.006*k,'fogo0',w,4)
        V=np.array(q((e*.030,-.094,.262),(e*.060,-.060,.276),(e*.058,-.062,.262),(e*.040,-.088,.252)))+A(0,-.004,.001); g.poe(V,[(0,1,2,3),(3,2,1,0)],'escuro',w); lingua(g,q((e*.040,.000,.290),(e*.058,.010,.318),(e*.062,.016,.340)),r(.016,.018,.002),('fogo2','fogo3'),w,5)
    for i,(a,L_,R) in enumerate(((0,.20,.040),(38,.19,.040),(-38,.19,.040),(76,.18,.040),(-76,.18,.040),(114,.17,.038),(-114,.17,.038),(152,.15,.034),(-152,.15,.034))):   # juba
        a=rad(a); dx,dz=S(a),Co(a); o=A(dx*.050,.030,.235+dz*.050); P=[o,o+A(dx*.045,.030,dz*.045),o+A(dx*.060-.02*dz,.030+L_*.40,dz*.050+.030),o+A(dx*.085,.030+L_*.72,dz*.050+.030+L_*.16),o+A(dx*.070+.02*dz,.030+L_,dz*.045+.040+L_*.42)]; lingua(g,q(*P),r(R*.9,R,R*.85,R*.5,.001),('fogo2','fogo2','fogo3','fogo3','fogo4') if i%2 else ('fogo1','fogo2','fogo2','fogo3','fogo4'),w,5,i)
def ignh():
    """casaca azul e ouro da Ordem do Leao, ombros e joelhos de leao branco, fogo em forma de leao"""
    zb=.52; g=corpo([alt(ZS),perna(zb)]+PESC,lambda x,y,z,p:'pele' if p=='A' and abs(x)>JB['hand_l'][0]-.05 or z>1.48 and abs(x)<.10 else 'marinho' if p=='P' else '')
    c=rosto(g); argola(g,c,.024); rabo_(c); mao_f(g); chama_leao(g,AR,1,1.12); chama_leao(g,AL,-1,1.12)
    blusa(g,'azul',.016); R=D.painel(g,(1.490,1.40,1.28,1.17,1.08),(.040,.078,.088,.066,.058),'creme','metal',.026,.016); M=lambda x,z,h:(D.meio(R,z,.004+h,x),{'spine_03':.5,'spine_02':.5}); chama2(g,M,0,1.330,.105,'ouro','creme',.008); dois(g,M,[(.034,1.10),(.040,1.20),(.030,1.30)],.009,'ouro2',.005); dois(g,peito(g,.022),[(.128,ZS+.03),(.118,S3-.08),(.140,S3-.02)],.013)
    colarinho(g,'azul','metal',alt_=.068,ab=40,fora=.026,bico=.026,forro='azule',lb=.014)
    for l in 'lr':
        s=1 if l=='l' else -1; r_=(.140,.130,.100); W={'clavicle_'+l:.62,'upperarm_'+l:.38}; ret=ombreira(g,l,2,r_,'creme','metal',inc=16,desce=.066,lb=.022,bico=.05,off=(.0,0,.010)); _,p,n,X,Z=M_omb(g,l,ret,r_,58,-18,.018); leao(g,p,n,un(Z+X*-.2),.084,'branco','branco','pupila',W)
        manga(g,l,[(.30,.064,0),(.70,.064,0),(.95,.066,.006),(1.25,.070,.012),(1.48,.062,.006),(1.52,.048,0)],'creme','metal',.014); cano(g,l,'ante',.46,.985,.014,'creme','metal',.022,abre=.014); Mb=no_membro(g,l,'ante',.022,(0,-.6,1)); q,w=Mb(0,.72,0); leao(g,q,(0,-.6,1),(-s,0,0),.036,'ouro2','ouro','pupila',w)
        p=g.c.raio(A(s*.055,0,S3+.120),(s*.055,-.16,0),.040)[0]; Wb={'spine_03':.7,'clavicle_'+l:.3}; Mq=no_corpo(g,p+A(s*.045,0,0),(s*.3,-1,.1),W=Wb); rosca(g,Mq,0,0,.032,'ouro2','metal',.016); est(g,M2(Mq,.014),0,0,losango(.014,.018),'gema',.010)
        for dx,L_,t in((-.016,.145,1.),(.016,.175,.9)): folha(g,p+A(s*.045+dx,-.004,-.030),(s*.10+dx*2,-.12,-1),(s*.2,-1,0),L_,.026,'azulc',Wb,.06,t)
    calca(g,zb,'marinho',.011,.018); ab=.200
    for a0,a1 in((36,178),(182,324)):
        R,W=vest(g,lambda a:.215-.085*math.exp(-((min(a,360-a)-56)/18)**2),'azul',ab,(a0,a1),12,8,.022,.012,(('metal',.034),)); beira(g,R,W,'metal',.028,.007,'ed'); an=60 if a0==36 else 300; chama2(g,na_coluna(R,W,an,a0,a1),0,.205,.25,'metal','azul',.008,1 if a0==36 else -1)
        T=(20,100) if a0==36 else (260,340); R,W=vest(g,lambda a:.83-.10*S(rad((min(a,360-a)-20)*2.2)),'azulc',ab,T,8,4,.040,.012,(('azule',.014),))
    R,W=avental(g,17,.71,'creme','metal',.15,.052,.022,.095,m=5); Mp=M_pano(R,W); dois(g,Mp,[(.030,.98),(.036,.86),(.018,.76)],.010,'ouro2',.005)
    cinto2(g,1.078,.056,'couro',None,.040); q=g.c.raio(centro(g,1.070),(0,-1,0),.066)[0]; gema(g,no_corpo(g,q,(0,-1,0)),0,0,.032,.046,'gema','metal',.030); q,d=xyz(g,-32,1.078,.058); placa(g,q,d,Z_,.030,.036,'couro','metal',CHAPA,.010)
    livro2(g,-58,.905,'azul',w=.086,h=.106,e=.034,off=.090,emb=None); emb_livro(g,-58,.905,1.,.090,lambda M:leao(g,M(0,0,0)[0],un(M(0,0,.05)[0]-M(0,0,0)[0]),M(0,1,0)[0]-M(0,0,0)[0],.056,'ouro2','ouro','pupila',M(0,0,0)[1]),.034)
    for l in 'lr':
        bota(g,l,zb,'creme',bico='metal',off=.018,sola='couro',salto_='couro'); cano(g,l,'canela',-.04,.84,.026,'creme','metal',.024,abre=.016); quilha(g,l,[(-.062,.10),(0,.27),(.062,.10)],.020,off=.032); quilha(g,l,[(-.056,.66),(0,.80),(.056,.66)],.020,off=.030); quilha(g,l,[(0,.60),(0,.84)],.010,'metal',.030); Mc=no_membro(g,l,'canela',.032); q,w=Mc(0,.47,0); gema(g,no_corpo(g,q,(0,-1,0),W=w),0,0,.016,.026,'gema','metal',.016); k_=g.J['calf_'+l]; q=g.c.raio(k_+A(0,0,.012),(0,-1,0),.040,mx=.2)[0]; leao(g,q,(0,-1,.12),Z_,.076,'branco','branco','pupila',{'calf_'+l:.65,'thigh_'+l:.35})
    return g,cor(azul=(38,62,158),azulc=(44,86,196),azule=(28,40,108),creme=(236,226,206),branco=(244,242,240),marinho=(44,44,76),gema=(40,98,226),ouro2=(200,138,44),escuro=(112,34,14)),dict(MT,ouro2=.7),BR
SKINS=dict(ign0=ign0,ign=ign,igna=igna,ignc=ignc,ignr=ignr,ignv=ignv,ignh=ignh)
