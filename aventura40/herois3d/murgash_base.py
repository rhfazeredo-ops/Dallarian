"""Base do Murgash: o que as 7 skins dividem. Manto, murca, gola, riscos e orbes vieram do vaelor.py (copiados com as medidas do orc); rosto, barba, capuz, cajado e chama sao daqui.
 Arma: cajado na mao ESQUERDA (osso arma_l), chama na palma DIREITA (osso arma), como na arte."""
from lyandra_base import *
import thrakar as T
from anim import Rig
from contextlib import contextmanager
RACA=dict(ORC,m=1.30,om=.070,qd=.032,per=1.0,tor=1.05,bra=1.02,cab=1.16,cin=1.10,pes=1.18,bar=.25,mao=1.34,pe=1.24)
JB=juntas(RACA); ZC=JB['spine_01'][2]+.012; ZN=JB['neck_01'][2]; ZP=JB['spine_03'][2]
class VG(GL):
    def sombra(s,n=40,**k):
        super().sombra(n,**k); j=s.ossos.index('head')
        for i,f in enumerate(s.F):
            if s.C[i] in('pele','labio','sobra') and s.M[list(f),j].min()>.9: s.T[i]=.90+.10*s.T[i] if s.T[i]<1 else s.T[i]
# ================= bracos caidos -> descanso
def _caido():
    r=Rig(RACA).pose('Idle_Loop',0); q=lambda b:(lambda m:(m.__setitem__((slice(3),slice(3)),r.T[b][0]),m.__setitem__((slice(3),3),r.T[b][1]),m)[2])(np.eye(4)); S0_=np.linalg.inv(q('spine_03')); D={}
    for l in 'lr':
        for b in('clavicle_','upperarm_','lowerarm_','hand_'): D[b+l]=S0_@q(b+l)
    return D
CAI=_caido(); ponto=lambda b:(CAI[b]@np.r_[JB[b],1])[:3]
OMB={l:ponto('upperarm_'+l) for l in 'lr'}
@contextmanager
def caido(g):
    """dentro do bloco, pecas (sempre com W explicito) sao modeladas com os bracos ao longo do corpo"""
    cl=type(g); poe=cl.poe
    def p(V,F,c,W=None,tom=1.):
        V=np.asarray(V,float); n=len(V); assert W is not None,'no bloco caido o peso e obrigatorio'; M=np.zeros((n,4,4)); so_=np.zeros(n)
        for b,w in W.items(): w=np.broadcast_to(np.asarray(w,float),(n,)); so_+=w; M+=w[:,None,None]*CAI.get(b,np.eye(4))
        M/=so_[:,None,None]; return poe(g,np.array([np.linalg.solve(m,np.r_[v,1])[:3] for m,v in zip(M,V)]),F,c,W,tom)
    g.poe=p
    try: yield
    finally: del g.poe
def WO(l,k=.5): return {'clavicle_'+l:1-k,'upperarm_'+l:k}
# ================= riscos, gemas, brasoes sobre uma superficie M(x,z,h)->(ponto,pesos)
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
def chapa(g,M,P,cl,h=.008,tom=1.,passo=.045):
    a=np.array(P,float); xs=np.arange(a[:,0].min(),a[:,0].max(),passo)[1:]; zs=np.arange(a[:,1].min(),a[:,1].max(),passo)[1:]; relevo(g,P,M,cl,h,None,xs,zs,tom,-.002,nM(M,*np.mean(P,0)))
def borda(g,M,P,cl,barra,w=.012,h=.008,n=1): chapa(g,M,P,cl,h); risco(g,M2(M,h),P,w,barra,.005,n,fecha=1)
def M2(M,d): return lambda x,z,h:M(x,z,h+d)
def losg(g,M,x,z,a,b,w,cl,miolo=None):
    P=[(x+p,z+q) for p,q in losango(a,b)]; risco(g,M,P,w,cl,.006,fecha=1); miolo and est(g,M,x,z,losango(a*.55,b*.55),miolo,.008)
def peito(g,off=.016,x0=0.): return no_peito(g,x0,0.,off)
def dorso(g,off=.016):
    def M(x,z,h): p=g.c.raio(A(x*.5,0,z),A(x*.5+1e-5,.16,0),off+h)[0]; return p,pesa(g,p)
    return M
def fixo(o,d,up,W):   # plano solto com peso fixo
    X,U,N=eixos_(d,up); o=A(*o); return lambda x,z,h:(o+X*x+U*z+N*h,W)
def no_membro(g,l,parte,off=.016,lado=(0,-1,0)):
    """M(x,t,h): t = fracao ao longo do osso, x = em volta (m), a partir do lado dado (descanso)"""
    b0,b1={'coxa':('thigh_','calf_'),'ante':('lowerarm_','hand_'),'canela':('calf_','foot_'),'braco':('upperarm_','lowerarm_')}[parte]; a,b=g.J[b0+l],g.J[b1+l]; d=un(b-a); n=un(A(*lado)-d*(A(*lado)@d)); s=np.cross(d,n); W={b0+l:1.}
    def M(x,t,h): r=.055; q=x/r; c=a+(b-a)*t; return g.c.raio(c,n*Co(q)+s*S(q),off+h,mx=.2)[0],W
    return M
# ================= manto
class Manto:
    def __init__(s,g,abre=.14,prega=.010,np_=12,zh=ZC-.17,zr=.20,fr=.80,tr=1.15,cF=.34,cT=.26,cL=.42,ca=.55):
        s.g=g; s.c=A(0,.012,0); s.ab=abre; s.pr=prega; s.n=np_; s.zh=zh; s.zr=zr; s.fr=fr; s.tr=tr; s.co=(cF,cT,cL); s.ca=ca; s.A=np.arange(0,361,7.5); s.Z=np.array([ZC+.05,ZC+.02,ZC-.01,ZC-.05,ZC-.09,ZC-.13,zh]); T=[]
        D=np.array([(S(rad(a)),-Co(rad(a)),0) for a in s.A[:-1]])
        for z in s.Z: q=g.c.raio(s.c+A(0,0,z),D,0.,mx=.4); r=np.linalg.norm((q-s.c)[:,:2],axis=1); T.append(r)
        T=np.maximum.accumulate(np.array(T),0)
        for _ in range(3): T=np.maximum(T,(np.roll(T,1,1)+np.roll(T,-1,1))/2)
        s.T=np.c_[T,T[:,:1]]
    def r(s,a,z):
        a=a%360; i=min(int(a/7.5),len(s.A)-2); t=a/7.5-i; L=s.T[:,i]*(1-t)+s.T[:,i+1]*t; r=float(np.interp(-z,-s.Z,L)); u=max(0,(s.zh-z)/s.zh); k=1+(s.fr-1)*max(0,Co(rad(a)))**2+(s.tr-1)*max(0,-Co(rad(a)))**2; return r+s.ab*k*u**.85+s.pr*Co(rad(a*s.n))*min(1,max(0,ZC-z)*2)
    def p(s,a,z,off=0.): u=max(0,(ZC-z)); return s.c+A(S(rad(a)),-Co(rad(a)),0)*(s.r(a,z)+off*(1+.5*u))+A(0,0,z)
    def w(s,a,z):
        """frente e costas vao com os ossos do pano (a animacao poe saiaF na perna que avanca e saiaT na que fica: o manto vira tenda); uma parte segue a propria perna"""
        a=rad(a); e=sm((ZC-.01-z)/.34); fe=np.clip(S(a)*1.35,-1,1); le=sm(.5+fe*.9); fr,tr,es,di=max(Co(a),0)**1.3,max(-Co(a),0)**1.3,max(S(a),0)**1.5,max(-S(a),0)**1.5; t=fr+tr+es+di; cx=(s.co[0]*fr+s.co[1]*tr+s.co[2]*(es+di))/t*e; k=s.ca*sm((JB['calf_l'][2]+.06-z)/.20); W={'pelvis':float(1-e)}
        for l,q in(('l',le),('r',1-le)): W['thigh_'+l]=float(cx*q*(1-k)); W['calf_'+l]=float(cx*q*k)
        for b,x in zip(('saiaF','saiaT','saiaE','saiaD'),(fr,tr,es,di)): W[b]=float((e-cx)*x/t)
        return W
    def pano(s,a0,a1,z1,cl,off=.012,barra=None,lb=.022,passo=15,m=7,z0=None,lados='bed',tom=1.,h=.006,xs=None,leva=0.,afina=(0,0)):
        """tira entre os angulos a0..a1 (0 frente, 90 esquerda dele), do cinto ate z1 (numero ou funcao do angulo). cl nome ou f(u,a)->nome. leva = abre para fora embaixo"""
        z0=z0 or ZC; n=max(2,int(round((a1-a0)/passo))); T=np.linspace(a0,a1,n+1) if xs is None else np.array(xs,float); n=len(T)-1; zf=z1 if callable(z1) else (lambda a:z1); z00=z0 if callable(z0) else (lambda a:z0); R=[];W=[]; TT=np.array([[a+(afina[0]*(1-j/n)+afina[1]*j/n)*i/m for j,a in enumerate(T)] for i in range(m+1)])
        for i in range(m+1):
            u=i/m; L=[(s.p(b,z00(a)+(zf(a)-z00(a))*u,off+leva*u*u),s.w(b,z00(a)+(zf(a)-z00(a))*u)) for a,b in zip(T,TT[i])]; R.append([q[0] for q in L]); W+=[q[1] for q in L]
        R=np.array(R); W=_W(W); V,F=grade(R); f=F[0]; F=F if np.cross(V[f[1]]-V[f[0]],V[f[2]]-V[f[0]])@(V[f[0]]-A(0,0,V[f[0]][2]))>0 else [x[::-1] for x in F]; cs=[cl if isinstance(cl,str) else cl((i+.5)/m,(T[j]+T[j+1])/2) for i in range(m) for j in range(n)]; s.g.poe(V,F,cs,W,[tom*(1.07 if j%2 else .94)*(1.03-.06*i/m) for i in range(m) for j in range(n)])
        if barra: beira(s.g,R,W,barra,lb,h,'b' if a1-a0>=359 else lados)
        return Pano(s,TT,R,W)
class Pano:
    def __init__(s,mt,T,R,W): s.mt=mt; s.T=T; s.R=R; nl,nc=R.shape[:2]; s.W={k:v.reshape(nl,nc) for k,v in W.items()}; s.ac=(T[0,0]+T[0,-1])/2
    def em(s,a,z,h=0.):
        T=np.array([np.interp(-z,-s.R[:,c,2],s.T[:,c]) for c in range(s.T.shape[1])]); j=int(np.clip(np.searchsorted(T,a)-1,0,len(T)-2)); t=(a-T[j])/(T[j+1]-T[j]); P=0;W={}
        for c,f in((j,1-t),(j+1,t)):
            Z=s.R[:,c,2]; i=int(np.clip(np.searchsorted(-Z,-z)-1,0,len(Z)-2)); q=(Z[i]-z)/(Z[i]-Z[i+1]); P=P+f*(s.R[i,c]*(1-q)+s.R[i+1,c]*q)
            for k,v in s.W.items(): W[k]=W.get(k,0.)+f*(v[i,c]*(1-q)+v[i+1,c]*q)
        d=un(A(S(rad(a)),-Co(rad(a)),.18)); return P+d*(h+.004),{k:float(max(v,0)) for k,v in W.items()}
    def M(s,ac=None):
        ac=s.ac if ac is None else ac; return lambda x,z,h:s.em(ac+math.degrees(x/max(.10,s.mt.r(ac,z))),z,h)
# ================= roupa
def membro(x,z): a=abs(x); return 'A' if a>JB['lowerarm_l'][0] and z>1.3 else 'B' if a>JB['upperarm_l'][0]-.02 and z>1.38 else 'T' if z>ZC-.02 else 'P'
def nasce(pele=lambda x,y,z,p:False,cortes=(),calca=None,zs=.42,cache='vael',zi=.25):
    """corpo: pele onde pele(...); calca = classe das pernas abaixo de zs (o resto fica escondido sob o manto e nao e desenhado)"""
    g=VG(RACA,tris=3300,cortes=[alt(ZC)]+list(cortes),cache=cache); g.nu(lambda C:['pele' if (z>ZN+.004 and abs(x)<.10) or pele(x,y,z,membro(x,z)) else (calca if calca and membro(x,z)=='P' and zi<z<(zs if y<.0 else min(zs,.70)) else '') for x,y,z in C]); return g
def tunica(g,cl,off=.012,z0=None,x1=.27,cond=None,zt=None):
    zt=zt or ZN+.008; return g.casca(lambda C:(C[:,2]>(z0 or ZC)-.004)&(np.abs(C[:,0])<x1)&((C[:,2]<zt)|(np.abs(C[:,0])>.085))&(cond(C) if cond else True),off,cl)
def manga(g,x0,x1,cl,off=.012,bufo=0.,xb=None,sg=(1,-1),dobra=0.,cond=None):
    """manga; bufo = volume que cai perto de xb; dobra = pregas em volta do braco"""
    xb=xb or x1-.05; f=lambda V:off+bufo*np.exp(-((np.abs(V[:,0])-xb)/.075)**2)*(1+.35*(V[:,2]<JB['hand_l'][2]))+dobra*np.sign(np.sin(V[:,0]*125+V[:,1]*30))
    for s in sg: g.casca(lambda C:(C[:,0]*s>x0)&(C[:,0]*s<x1)&(C[:,2]>1.35),f,cl)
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
def faixa(g,z,larg,cl,off=.014,esp=.010,inc=0.,ang=None,n=20): return volta(g,centro(g,z),(0,0,1),larg,cl,esp,off,n,None,inc=inc,ang=ang)
def frenteP(g,z,off=.02,x=0.): return noC(g,centro(g,z)+A(0,0,0),(x*5,-1,0),off)
def munheca(g,l,cl,t0=.45,t1=1.,n=5,off=.006,larg=.034,tons=(1.,.84)):
    """tiras de couro enroladas no punho"""
    a,b=JB['lowerarm_'+l],JB['hand_'+l]
    for i in range(n): t=t0+(t1-t0)*(i+.5)/n; volta(g,a+(b-a)*t,b-a,larg,cl,.008,off+.002*(i%2),12,{'lowerarm_'+l:1.},inc=.006*(1 if i%2 else -1),tom=tons[i%2])
def _arvore(g):
    """corpo com o braco caido, para pousar pano em cima"""
    if not hasattr(g,'_cai'):
        V=np.c_[g.bV,np.ones(len(g.bV))]; o=np.zeros((len(V),3))
        for b,w in g.bW.items(): o+=w[:,None]*(V@CAI.get(b,np.eye(4))[:3].T)
        k=[f for f in g.bF if np.abs(o[f][:,0]).max()<.60 and o[f][:,2].max()<JB['head'][2]+.02]; g._cf=k; g._cai=BVHTree.FromPolygons([tuple(v) for v in o],[tuple(int(i) for i in f) for f in k])
    return g._cai
def empurra(g,R,off,it=6):
    """nenhum ponto (nem o meio das faces) a menos de off da pele"""
    t=_arvore(g); nl,nc=R.shape[:2]
    def d(p): q,n,_,h=t.find_nearest(Vector(p)); n=A(*n); v=(p-A(*q))@n; return n,(h if v>0 else -h)
    for _ in range(it):
        D=np.zeros_like(R)
        for i in range(nl):
            for j in range(nc):
                n,h=d(R[i,j])
                if h<off: D[i,j]=n*(off-h)
        for i in range(nl-1):
            for j in range(nc-1):
                n,h=d(R[i:i+2,j:j+2].mean((0,1)))
                if h<off*.9: v=n*(off*.9-h); q=D[i:i+2,j:j+2]; m=np.linalg.norm(q,axis=2)<np.linalg.norm(v); q[m]=v
        D[0]*=.3; R+=D*.8
def convexa(R,T,cy,lim=72,it=40):
    """pano esticado de lado a lado do peito e das costas"""
    nl,nc=R.shape[:2]; fr=lambda a:abs((a+180)%360-180)<lim or abs(a-180)<lim
    for i in range(1,nl):
        for _ in range(it):
            for j in range(1,nc-1):
                if not fr(T[j]): continue
                p,q=R[i,j-1,:2]-A(0,cy),R[i,j+1,:2]-A(0,cy); d=A(S(rad(T[j])),-Co(rad(T[j]))); x=q-p; den=d[0]*x[1]-d[1]*x[0]
                if abs(den)>1e-6:
                    r=(p[0]*x[1]-p[1]*x[0])/den; c=R[i,j,:2]-A(0,cy); rc=c@d
                    if r>rc: R[i,j,:2]+=d*(r-rc)
def pesos_pele(g,R,it=3,firme=0.):
    """pano anda como a pele que esta logo abaixo (com o braco caido), alisado na grade; firme puxa para o tronco"""
    t=_arvore(g); nl,nc=R.shape[:2]; B=('spine_03','clavicle_l','clavicle_r','upperarm_l','upperarm_r'); W=np.zeros((nl*nc,5))
    for i,p in enumerate(R.reshape(-1,3)):
        f=g._cf[t.find_nearest(Vector(p))[2]]
        for b,w in g.bW.items(): w=float(w[list(f)].mean()); k=b.replace('lowerarm','upperarm').replace('hand','upperarm'); W[i,B.index(k) if k in B else 0]+=w
    W=W.reshape(nl,nc,5)
    for _ in range(it): Q=np.pad(W,((1,1),(1,1),(0,0)),'edge'); W=W*.4+(Q[:-2,1:-1]+Q[2:,1:-1]+Q[1:-1,:-2]+Q[1:-1,2:])*.15
    W[...,1:]*=1-firme; W[...,0]=1-W[...,1:].sum(2); return {b:W[...,i].ravel() for i,b in enumerate(B)}
def _casco2(P):
    """casco convexo de cima de pontos (r,z): pano esticado"""
    H=[]
    for p in sorted(P):
        while len(H)>1 and (H[-1][0]-H[-2][0])*(p[1]-H[-2][1])-(H[-1][1]-H[-2][1])*(p[0]-H[-2][0])>=0: H.pop()
        H.append(p)
    return H
def murca(g,cl,barra=None,zf=None,off=.042,r0=.085,n=24,m=8,lb=.018,cls=None,cy=.014,pregas=.006,abre=0,fora=.0,bl=.50,a0=None,a1=None,forma=None):
    """pano pousado nos ombros com o braco caido (usar dentro de caido). zf(a) = altura da barra; fora = quanto abre embaixo; a0..a1 = so um pedaco; forma(a,u)->(dr,dz) retoque"""
    t=_arvore(g); zf=zf or (lambda a:ZN-.19); T=np.linspace(abre if a0 is None else a0,360-abre if a1 is None else a1,n+1); L_=[]
    for a in T:
        d=A(S(rad(a)),-Co(rad(a)),0); c=A(0,cy,0); z1=zf(a); P=[]; rm=0
        for z in np.arange(z1,ZN+.02,.02):
            h=t.ray_cast(Vector(c+d*.9+A(0,0,z)),Vector(-d),.9-.03)
            if h[0] is not None: rm=max(rm,.9-h[3])
        rm+=off*.8; Z=[]
        for r in np.linspace(r0,rm,9):
            h=t.ray_cast(Vector(c+d*min(r,rm-off*.8)+A(0,0,2.)),Vector((0,0,-1)))
            if h[0] is not None and h[0][2]>z1: Z.append((r,h[0][2]+off*(.75 if r<rm-.02 else .2)))
        Z=[(r,min(z,ZN+.045)) for r,z in Z]; H=_casco2(Z+[(rm,min(Z[-1][1],ZN-.05) if Z else ZN-.06)]); H=[h for h in H]; H.append((rm+.012+fora,z1)); H=np.array(H); L_.append(H)
    R=np.zeros((m+1,len(T),3)); W=[]
    for j,(a,H) in enumerate(zip(T,L_)):
        s_=np.r_[0,np.cumsum(np.linalg.norm(np.diff(H,axis=0),axis=1))]; u=np.linspace(0,1,m+1)
        for i,q in enumerate(u):
            r,z=[float(np.interp(q*s_[-1],s_,H[:,k])) for k in(0,1)]; r+=pregas*Co(math.pi*j)*q
            if forma: dr,dz=forma(a,q); r+=dr; z+=dz
            R[i,j]=(S(rad(a))*r,cy-Co(rad(a))*r,z)
    R[1:-1,1:-1]=R[1:-1,1:-1]*.6+(R[1:-1,:-2]+R[1:-1,2:])*.2
    empurra(g,R,off); convexa(R,T,cy); W=pesos_pele(g,R)
    V,F=grade(R); f=F[len(F)//2]; F=F if np.cross(V[f[1]]-V[f[0]],V[f[2]]-V[f[0]])@(V[f[0]]-A(0,0,1.2))>0 else [x[::-1] for x in F]; g.poe(V,F,[cls((i+.5)/m,(T[j]+T[j+1])/2) if cls else cl for i in range(m) for j in range(n)],W,[1.06 if j%2 else .93 for i in range(m) for j in range(n)])
    if barra: beira(g,R,W,barra,lb,.006,'bed' if (abre or a0 is not None) else 'b')
    return R,W
# ================= orbes (osso arma_l: a origem e a palma, z para cima)
AL={'arma_l':1.}
def esfera(g,c,r,f,cor,nr=9,ns=16,W=AL,tom=None):
    """bola facetada com os aneis em volta do eixo f; cor(anel 0..1, setor, i)->classe"""
    f=un(f); x=un(np.cross(f,(0,0,1))) if abs(f[2])<.9 else A(1,0,0); y=np.cross(f,x); c=A(*c); R=[]
    for i in range(nr+1): t=math.pi*(i/nr)*.985+.012; R.append([c+(f*Co(t)+(x*Co(q)+y*S(q))*S(t))*r for q in(TAU*(j+.5*(i%2)*0)/ns for j in range(ns))])
    V,F=grade(R,1); F=F+[tuple(range(ns))]; F=vira(V,F,c); g.poe(V,F,[cor((i+.5)/nr,j,i) for i in range(nr) for j in range(ns)]+[cor(0,0,0)],W,1. if tom is None else [tom((i+.5)/nr,j) for i in range(nr) for j in range(ns)]+[1.])
OLHAR=(-.10,-.78,.62)
def orbe(g,r=.088,cls=('vidro','vidro2','giro','miolo'),brilho_=1):
    """bola de vidro com redemoinho virado para quem olha"""
    def cor(u,j,i):
        if u>.62: return cls[1]
        if u<.10: return cls[3]
        if i<=4 and (j+2*i)%8 in(0,1): return cls[3] if i<=2 else cls[2]
        if i<=4 and (j+2*i)%8==2: return cls[2]
        return cls[0]
    esfera(g,(0,0,r-.012),r,OLHAR,cor,11,16); f=un(OLHAR); q=A(0,0,r-.012)+un(f+A(-.55,0,.50))*r*1.004; X,U,N=eixos_(q-A(0,0,r-.012),(0,0,1)); P=[q+X*a*r*.24+U*b*r*.15-N*(a*a+b*b)*r*.02 for a,b in((-1,-.2),(-.4,.8),(.5,.9),(1,.2),(.3,-.7),(-.5,-.9))]; g.poe(P,[tuple(range(6))],'lustro',AL)
def anel(g,c,r,e,eixo_,cl,n=18,a0=0,a1=360,W=AL,chato=1.,perf=None):
    d=un(eixo_); x=un(np.cross(d,(0,1,0))) if abs(d[1])<.9 else A(1,0,0); y=np.cross(d,x); fe=a1-a0>=359; T=np.linspace(rad(a0),rad(a1),n+1); T=T[:-1] if fe else T; P=[A(*c)+(x*Co(t)+y*S(t))*r for t in T]; V,F=tubo(P,e if perf is None else e*np.interp(np.linspace(0,1,len(P)),np.linspace(0,1,len(perf)),perf),4,1 if fe else 0); g.poe(V,F if fe else vira_(V,F),cl,W,[1.1 if i%2 else .88 for i in range(len(F))])
def cristal(g,c,a,b,cl,W=AL,d=(0,0,1),n=4):
    """losango 3D"""
    d=un(d); x=un(np.cross(d,(0,1,.01))); y=np.cross(d,x); c=A(*c); V=[c+d*b]+[c+(x*Co(t)+y*S(t))*a for t in(TAU*(i+.5)/n for i in range(n))]+[c-d*b]; F=[(0,1+i,1+(i+1)%n) for i in range(n)]+[(n+1,1+(i+1)%n,1+i) for i in range(n)]; g.poe(V,vira(V,F,c),cl,W,[1.18 if i%2 else .9 for i in range(n)]+[.94 if i%2 else .74 for i in range(n)])
# ================= skins
MT=dict(METAL)
def ombro(g,l,cl,barra,zf,off=.055,fora=.03,a=(35,145),n=8,m=5,lb=.018,forma=None,r0=.10,cls=None):
    """pedaco de murca so no ombro l; angulos medidos como no lado esquerdo"""
    e=l=='l'; f=lambda an:an if e else 360-an; a0,a1=(a if e else (360-a[1],360-a[0])); return murca(g,cl,barra,lambda an:zf(f(an)),off,r0,n,m,lb,cls and (lambda u,an:cls(u,f(an))),a0=a0,a1=a1,fora=fora,pregas=0.,forma=forma and (lambda an,u:forma(f(an),u)))
def nog(R,W,i,j,up=(0,0,1)):
    """plano fixo num ponto da grade de murca/ombro"""
    nl,nc=R.shape[:2]; p=R[i,j]; n=np.cross(R[i,min(j+1,nc-1)]-R[i,max(j-1,0)],R[min(i+1,nl-1),j]-R[max(i-1,0),j]); n=un(n); n=n if n@(p-A(0,0,1.3))>0 else -n; return fixo(p,n,up,{k:float(v.reshape(nl,nc)[i,j]) for k,v in W.items() if v.reshape(nl,nc)[i,j]>.01})
def domo(l,r=(.135,.125,.110),dx=-.005,dz=-.005):
    s=1 if l=='l' else -1; o=OMB[l]+A(s*dx,0,dz)
    def q(f,t): f,t=rad(f),rad(t); d=A(s*S(f)*Co(t),S(f)*S(t),Co(f)); return o+d*A(*r),un(d/A(*r))
    return q
def petala(g,p,d,n,l,w,cl,barra,W,arco=.15,tom=1.): folha(g,p-A(*n)*.004,d,n,l*1.06,w*1.16,barra,W,arco,tom); folha(g,A(*p)+un(n)*.013,d,n,l*.95,w*.97,cl,W,arco,tom)
def estrelinha(g,M,x,z,r,cl='metal',h=.006): est(g,M,x,z,pontas(4,r,r*.24),cl,h)
def constel(g,M,P,cl='metal',w=.006):
    risco(g,M,P,w,cl,.004); [estrelinha(g,M,x,z,.030 if i%2 else .022,cl) for i,(x,z) in enumerate(P)]
def lua(g,M,x,z,r,cl,h=.008,aber=.62,gira=0.):
    P=[(r*Co(t),r*S(t)) for t in np.radians(np.linspace(50,310,13))]; r2=math.hypot(P[0][0]-aber*r*.35,P[0][1]); Q=[(aber*r*.35+r2*Co(t),r2*S(t)) for t in np.linspace(math.atan2(P[-1][1],P[-1][0]-aber*r*.35)%TAU,math.atan2(P[0][1],P[0][0]-aber*r*.35),9)[1:-1]]; c,s=Co(rad(gira)),S(rad(gira)); chapa(g,M,[(x+a*c-b*s,z+a*s+b*c) for a,b in P+Q],cl,h)

# ################# daqui para baixo: so do Murgash #################
PELE=dict(pele=(212,58,44),pele2=(156,36,34),labio=(120,24,28),iris=(255,176,48),pupila=(60,10,10),cilio=(70,18,22),olho=(252,226,168),cabelo=(238,226,206),barba2=(206,186,166),anelb=(196,128,62),osso=(238,224,188),osso2=(196,170,126),oco=(40,26,34),elo=(104,102,114),sola=(66,44,34))
K=lambda k:{k:1.}
AR={'arma':1.}
def Wv(f,V):
    """pesos por vertice a partir de f(ponto)->dict"""
    return _W([f(p) for p in np.asarray(V)])
# ---------------- rosto: velho, comprido, macas fundas, nariz de gancho, sobrancelha branca caida
class CaraMur(T.CaraOrc):
    def __init__(s,g,tris=900):
        s.g=g; s.o=g.J['head']; s.k=g.B['cab']; s.raca='orc'; s.fem=0
        V=[Elip((0,.016,.150),(.079,.100,.090),{'head':1},k=.03),
           Loft([(-.020,.185,.066,.06,.066),(-.026,.130,.068,.06,.070),(-.030,.088,.066,.055,.068),(-.033,.045,.066,.05,.064),(-.035,.008,.064,.04,.056),(-.034,-.016,.052,.03,.038)],['head'],k=.03,pot=2.7,cap=.3),
           Elip((.014,-.103,.1215),(.020,.019,.0120),{'head':1},k=.012),Elip((.043,-.087,.130),(.031,.019,.0125),{'head':1},k=.014,yaw=-30),
           Elip((.050,-.076,.084),(.022,.022,.014),{'head':1},k=.018,yaw=-28),Elip((.052,-.070,.052),(.014,.020,.022),None,k=.018,tira=1),
           Mem([(0,-.100,.118),(0,-.117,.100),(0,-.123,.082),(0,-.115,.067)],[(.010,.011),(.012,.012),(.013,.012),(.010,.008)],(0,-1,0),['head'],k=.010,cap=.9),Elip((.016,-.106,.070),(.011,.013,.0095),{'head':1},k=.008),
           Elip((.032,-.115,.1035),(.021,.018,.0115),None,k=.009,tira=1),
           Elip((0,-.094,.048),(.036,.020,.015),{'head':1},k=.016),Elip((0,-.099,.024),(.032,.018,.011),{'head':1},k=.010),
           Elip((0,-.122,.0385),(.030,.014,.0038),None,k=.006,tira=1),Elip((0,-.098,.002),(.026,.020,.017),{'head':1},k=.018),
           Elip((0,-.112,.145),(.030,.008,.0022),None,k=.006,tira=1),Elip((0,-.110,.160),(.034,.008,.0022),None,k=.006,tira=1)]
        s.c=CorpoH(V); pe=lambda P:.25+.65*((P[:,1]<-.055)&(P[:,2]>.0)&(P[:,2]<.165)&(np.abs(P[:,0])<.07)); v,F=s.c.malha(.0036,tris,pe,sig=.38,it=6,cache='/home/claude/her6/cache_cara'); s.V,s.F=v,F; s.t=T.Sup(v,[tuple(f) for f in F])
def orelha_(c,s,comp=.125):
    """orelha comprida que sai pela boca do capuz (aponta para a frente e para cima)"""
    b=A(.071*s,-.020,.100); pt=b+A(s*comp,-.052,.050); d=pt-b; up=un(A(0,0,1)-un(d)*un(d)[2]); n=un(np.cross(d,up)); n=n if n[1]<0 else -n
    L=[(-.02,.019,.0),(.20,.026,.007),(.52,.017,.006),(1.,.0,.0),(.56,-.013,.004),(.25,-.022,.007),(-.02,-.024,.0)]; P=[b+d*t+up*u for t,u,_ in L]; m=len(P); V=np.array([p+n*.005 for p in P]+[p-n*.008 for p in P]+[b+d*.42-n*.003+up*.001,b+d*.4-n*.013])
    F=[(i,(i+1)%m,2*m) for i in range(m)]; q=V[list(F[0])]; ok=np.cross(q[1]-q[0],q[2]-q[0])@n>0; F=F+[((i+1)%m+m,i+m,2*m+1) for i in range(m)]+[((i+1)%m,i,i+m,(i+1)%m+m) for i in range(m)]; c.poe(V,F if ok else [f[::-1] for f in F],['pele2']*m+['pele']*(2*m))
def wb(u):   # barba: cabeca -> cab2 -> cab3 (ancora no queixo, ver anim_murgash.py)
    a=sm((u-.18)/.30); b=sm((u-.52)/.34); return {'head':1-a,'cab2':a*(1-b),'cab3':a*b}
def wt(o): return lambda u:{'head':1-sm(u*2.4),o:sm(u*2.4)}
def rosto(g,tufos=1,anel_='anelb',barba=1.,orelha=1):
    """cara inteira: pele, olhos, sobrancelhas brancas, presas, barba em blocos e duas trancas"""
    c=CaraMur(g); c.pele(labio=None); c.olhos(giro=.10,larg=.0185,alto=.0100,x=.0330,z=.1035); c.traco([(0,.0385,.0028),(.018,.0375,.0030),(.034,.0320,.0026),(.042,.0260,.0010)],'labio',.0018)
    for s in(-1,1):
        orelha and orelha_(c,s)
        # sobrancelha: dois blocos brancos, o de fora passa do rosto e cai
        p=[c.sup(x*s,z,.004) for x,z in((.010,.1190),(.028,.1275),(.048,.1335),(.064,.1330))]; c.fio(p+[p[-1]+A(s*.012,.004,-.010)],.0115,.010,'cabelo',fora=(0,-1,.35),n=7,perfil=(.55,1.05,1.1,1.,.8,.25),topo=1.06)
        q=c.sup(.0255*s,.030,-.004); espinho(g,c.m(q-A(0,0,.010)),c.m(q+A(s*.005,-.014,.038)),.0092*c.k,'osso',CABE,6,c.m(q+A(s*.012,-.017,.012)),.10)
    F=lambda P,w,e,**k:c.fio(P,w,e,k.pop('cl','cabelo'),**k); B=barba
    # barba: nasce larga no maxilar inteiro, blocos grossos que se cobrem e acabam em pontas de alturas diferentes
    Z=lambda z:z*B if z<-.05 else z
    for s in(-1,1):
        F([(s*.070,-.026,.080),(s*.074,-.044,.030),(s*.068,-.070,-.020),(s*.062,-.104,-.085),(s*.054,-.128,Z(-.150)),(s*.034,-.136,Z(-.215))],.034,.022,fora=(s*.6,-1,0),n=10,perfil=(.45,.95,1.1,1.1,.85,.14),tom=.90,W=wb)
        F([(s*.046,-.076,.034),(s*.050,-.106,.004),(s*.048,-.132,-.050),(s*.044,-.152,Z(-.130)),(s*.036,-.156,Z(-.205)),(s*.014,-.158,Z(-.285))],.033,.024,fora=(s*.35,-1,0),n=11,perfil=(.85,1.05,1.1,1.1,.85,.12),tom=1.05,W=wb)
    F([(.012,-.100,.020),(.014,-.128,-.006),(.018,-.156,-.060),(.008,-.174,Z(-.160)),(.014,-.176,Z(-.250)),(-.006,-.170,Z(-.345))],.032,.026,fora=(.1,-1,0),n=12,perfil=(1.,1.1,1.2,1.15,.9,.10),tom=1.10,W=wb); F([(-.014,-.098,.018),(-.018,-.122,-.010),(-.022,-.148,-.070),(-.024,-.166,Z(-.170)),(-.014,-.166,Z(-.240)),(-.022,-.160,Z(-.300))],.030,.024,fora=(-.15,-1,0),n=11,perfil=(1.,1.1,1.15,1.1,.85,.10),tom=.97,W=wb)
    F([(0,-.066,-.010),(0,-.095,-.070),(0,-.120,-.150),(0,-.135,Z(-.235))],.062,.026,fora=(0,-1,0),n=7,perfil=(.9,1.1,1.,.7,.1),tom=.80,W=wb,cl='barba2')   # miolo de tras
    for s,o in((1,'tra_l'),(-1,'tra_r')):
        P=[c.m((.070*s,-.060,.150)),c.m((.087*s,-.086,.085)),c.m((.090*s,-.124,.000)),c.m((.086*s,-.158,-.085)),c.m((.080*s,-.172,-.160))]; tranca(g,P,.0200*c.k,'cabelo',wt(o),9,None); q=P[-1]; V,Fa=tubo([q+A(0,.001,.020),q-A(0,0,.006)],[.0205,.0205],7); g.poe(V,vira_(V,Fa),anel_,{o:1.},[1.1 if i%2 else .88 for i in range(len(Fa))])
        for dx,dy,l in((-.008,0,.105),(.008,0,.115),(0,-.006,.135)): a=q+A(dx,dy,-.002); c.fio([(x-c.o)/c.k for x in(a,a+A(dx*.9,-.004+dy,-l*.42),a+A(dx*.3,0,-l))],.0150,.012,'cabelo',fora=(dx*40,-1,0),n=6,perfil=(.7,1.15,1.1,.8,.10),W={o:1.})
    return c
# ---------------- capuz
HZ=(-.120,-.060,.000,.055,.110,.160,.200,.232,.262,.300,.340,.372); HX=(.160,.128,.120,.124,.128,.126,.116,.100,.080,.054,.029,.003); HF=(.165,.130,.124,.130,.138,.144,.146,.134,.106,.066,.032,.003); HB=(.160,.130,.126,.132,.138,.136,.126,.110,.088,.060,.032,.003); HY=(.020,.018,.016,.014,.014,.014,.016,.022,.036,.056,.078,.098); HO=(30,48,60,66,65,58,34,0,0,0,0,0)
def capuz(g,c,cl,barra=None,dentro=None,ponta_=1.,tomba=.030,lb=.014,n=16,pontos=None,larg=1.,bar2=None):
    """capuz pontudo aberto na frente; devolve M(x,z) sobre a testa e a borda"""
    R=[];I=[]
    for i,z in enumerate(HZ):
        h=max(0,(z-.235)/.137); zz=z if z<.235 else .235+(z-.235)*ponta_; cx=tomba*h*h; L=[];Q=[]
        for a in np.linspace(HO[i],360-HO[i],n+1):
            f=Co(rad(a)); ry=HF[i] if f>0 else HB[i]; pr=1+.022*(1 if int(round((a-180)*n/360))%2 else -1)*(z<.24); L.append((cx+S(rad(a))*HX[i]*larg*pr,HY[i]-f*ry*pr,zz)); Q.append((cx+S(rad(a))*max(HX[i]*larg-.010,.001),HY[i]-f*max(ry-.010,.001),zz-.006*(z>.2)))
        R.append(L);I.append(Q)
    R,I=np.array(R),np.array(I); nl,nc=R.shape[:2]; wf=lambda z:{'head':sm((z+.10)/.11),'spine_03':1-sm((z+.10)/.11)}; W={k:np.repeat([wf(z)[k] for z in HZ],nc) for k in('head','spine_03')}
    V,F=grade(R); f=F[nc//2]; F=F if np.cross(V[f[1]]-V[f[0]],V[f[2]]-V[f[0]])@(V[f[0]]-A(0,.014,.1))>0 else [x[::-1] for x in F]; c.poe(V,F,[cl if not bar2 or not(9<=i//(nc-1)) else bar2 for i in range(len(F))],[1.035 if (i%(nc-1))%2 else .965 for i in range(len(F))],W); c.poe(I.reshape(-1,3),[x[::-1] for x in F],dentro or cl,.62,W)
    top=7; E=[(i,0) for i in range(top+1)]+[(i,nc-1) for i in range(top,-1,-1)]; P=np.array([R[i,j] for i,j in E]); Q=np.array([I[i,j] for i,j in E]); m=len(P); We={k:np.r_[[W[k][i*nc+j] for i,j in E]] for k in W}
    N=np.array([un(A(p[0]*.9,-.06-abs(p[1])*.5,(p[2]-.10)*.5)) for p in P]); g.poe(*(lambda V,F:(V,F))(*grade(np.stack([c.m(P),c.m(Q)],1))),cl,{k:np.repeat(v,2) for k,v in We.items()},.7)
    T.moldura(g,c.m(P),N,barra or cl,lb,We,.007,0)
    sp=T.Sup(*grade(R)); return lambda x,z,h:(c.m(sp.raio(A(x*.5,.02,z),(x,-.16,0),h)[0]),CABE)
def pontos_(g,M,P,cl='corda',w=.009,t=.020):
    """pontos de costura em X: P=[(x,z,giro)]"""
    for x,z,a in P: dx,dz=t*Co(rad(a)),t*S(rad(a)); risco(g,M,[(x-dx,z-dz),(x,z),(x+dx,z+dz)],w,cl,.007)
# ---------------- panos rasgados
def rasga(z,amp=.07,passo=7.5,seed=1,extra=None):
    """barra rasgada: funcao do angulo -> altura; dentes irregulares"""
    rg=np.random.default_rng(seed); t=rg.random(200)
    def f(a): i=int(round((a%360)/passo)); return (z(a) if callable(z) else z)+(amp*(.45+.55*t[i%200]) if i%2 else -amp*.55*t[(i*7)%200])+(extra(a) if extra else 0)
    return f
def trapo(mt,a0,a1,z,cl,off,barra=None,amp=.07,passo=7.5,seed=1,lb=.011,m=7,lados='bed',**k): return mt.pano(a0,a1,rasga(z,amp,passo,seed),cl,off,barra,lb,passo,m,lados=lados,h=.004,**k)
def furo(g,M,x,z,r,cl='oco',s=1,b=None): P=[(r*.9,.1*r),(.25*r,.95*r),(-.55*r,.55*r),(-.9*r,-.35*r),(-.1*r,-.95*r),(.6*r,-.6*r)]; chapa(g,M,[(x+a*s*1.35,z+c*1.35) for a,c in P],b or cl,.003); chapa(g,M,[(x+a*s,z+c) for a,c in P],cl,.006)
def corda(g,P,r,cl='corda',W=None,n=6,passo=.020,fecha=0):
    """corda torcida"""
    P=np.asarray(P,float); Q=np.vstack([P,P[:1]]) if fecha else P; c=np.r_[0,np.cumsum(np.linalg.norm(np.diff(Q,axis=0),axis=1))]; k=max(3,int(c[-1]/passo)); t=np.linspace(0,c[-1],k+1); t=t[:-1] if fecha else t; Q=np.array([[np.interp(x,c,Q[:,i]) for i in range(3)] for x in t]); V,F=tubo(Q,r,n,fecha); F=F if fecha else vira_(V,F); g.poe(V,F,cl,W(V) if callable(W) else W,[(1.14,.98,.80)[(i//n+i%n)%3] for i in range(len(F))])
def em_volta(g,z,off,inc=0.,n=28,a0=0,a1=360): c=centro(g,z); D=np.array([(S(rad(a)),-Co(rad(a)),0) for a in np.linspace(a0,a1,n+1)]); P=g.c.raio(c,D,off); P[:,2]+=inc*D[:,0]; return P[:-1] if a1-a0>=359 else P
def dente_(g,p,W,l=.075,r=.016,fio='couro',cf=.0,cl='osso',s=1):
    """dente pendurado: amarra + presa"""
    p=A(*p); V,F=tubo([p+A(0,0,.012),p-A(0,0,.012)],r*.95,6); g.poe(V,vira_(V,F),fio,W); espinho(g,p-A(0,0,.008),p-A(-.012*s,0,l),r,cl,W,6,p-A(.012*s,0,l*.5),.08)
def colar_dente(g,c,y=-.235,z=-.235,cl='osso',met='corda'):
    """cordao da barba com um dente, abaixo da barba"""
# ---------------- pernas
def _folga(z,x,zb,bufa,zt,folga): return .004+(folga+bufa*.030*np.exp(-((z-(zb+.09))/.075)**2)+.010*np.sign(np.sin(z*75+x*40))*(z<zt-.06)*.5)*(1-sm((z-zt+.05)/.10))
def calca_(g,zb,cl='calca',bufa=1.35,zt=.64,folga=.018,zmax=None):
    """calca fofa; acima de zt ela encosta no corpo para nao furar a tunica; zmax = corta ali (o resto fica escondido pela saia)"""
    g._calca=(zb,bufa,zt,folga); g.casca(lambda C:(C[:,2]<(zmax or ZC-.03))&(C[:,2]>zb-.03)&(np.abs(C[:,0])<.34),lambda V:_folga(V[:,2],V[:,0],*g._calca),cl)
def remendo(g,l='r',cl='remendo',cs='corda',z=.535,r=.066):
    """remendo costurado que acompanha o volume da calca"""
    a=g.J['thigh_'+l]; b=g.J['calf_'+l]; x0=-.028
    def M(x,zz,h):
        t=(a[2]-zz)/(a[2]-b[2]); q=(x+x0*(l=='r'))/.085; c=a+(b-a)*t; p=g.c.raio(c,A(S(q),-Co(q),0),0.,mx=.2)[0]; zb,bu,zt,fo=g._calca; return p+A(S(q),-Co(q),0)*(.010+fo+bu*.030*math.exp(-((zz-(zb+.09))/.075)**2)+h),{'thigh_'+l:float(sm((zz-.46)/.12)),'calf_'+l:1-float(sm((zz-.46)/.12))+1e-6}
    P=[(r*Co(t)*(1+.08*(i%2)),z+r*1.05*S(t)*(1+.08*((i+1)%2))) for i,t in enumerate(TAU*k/9 for k in range(9))]; chapa(g,M,P,cl,.006,passo=.03)
    for i in range(9): t=TAU*(i+.5)/9; d=A(Co(t),S(t)); u,v=d*r*.80,d*r*1.30; risco(g,M2(M,.007),[(u[0],z+u[1]),(v[0],z+v[1])],.011,cs,.006)
def tiras_bota(g,l,cl,zs,off=.022,larg=.030,inc=.022):
    J=g.J; 
    for i,z in enumerate(zs): volta(g,(J['calf_'+l][0],J['calf_'+l][1]*.3+J['foot_'+l][1]*.7-.006,z),(0,0,1),larg,cl,.008,off+.003*(i%2),12,K('calf_'+l) if z>.13 else {'calf_'+l:.4,'foot_'+l:.6},inc=inc*(1 if i%2 else -1),tom=1.06 if i%2 else .92)
def bota_couro(g,zb=.33,cl='bota',tira='tira',sola='sola',pelo=None,zs=(.29,.235,.18,.13),bufa=.006,tp=(.0,-.055,-.105)):
    T.cano_bota(g,zb,cl,.016,bufa=bufa); r=[]
    for l in 'lr':
        sp=T.sapato(g,l,cl,sola,dentes=1); tiras_bota(g,l,tira,zs); [T.tira_pe(g,sp,l,y,tira,.028,.03*(1 if i%2 else -1)) for i,y in enumerate(tp) if y]; r.append(sp)
        if pelo: T.pelego(g,(g.J['calf_'+l][0],g.J['calf_'+l][1]+.015,zb-.012),(0,0,1),12,pelo,.100,.056,.020,.50,K('calf_'+l),.018,1,seed=4,abre=1.1)
    return r
def faixas_(g,l,cl,t0=.38,t1=1.,n=6,off=.010,larg=.040): munheca(g,l,cl,t0,t1,n,off,larg,(1.04,.88))
# ---------------- cajado: osso arma_l, pegada na origem; frente = -y
ZB,ZT=-1.24,.74
def haste(g,P,r,cl,n=7,W=AL,tons=(1.06,.90),no_=None,m=None,seed=2):
    """haste torta com nos: P pontos, r raio por ponto"""
    Q,t=curva(np.c_[np.asarray(P,float),np.broadcast_to(r,(len(P),))],m or 3); rg=np.random.default_rng(seed); R=Q[:,3]*(1+(no_ or 0)*rg.uniform(-1,1,len(Q))); V,F=tubo(Q[:,:3],R,n); g.poe(V,vira_(V,F),cl,W,[tons[(i%n+i//n)%2] for i in range(len(F))]); return Q[:,:3]
def volta_c(g,z,cl,r=.030,h=.016,inc=0.,x=0.,y=0.,W=AL,n=8,tom=1.):
    """anel em volta do cabo; inc = inclinado"""
    d=un(A(inc,inc*.3,1)); o=A(x,y,z); V,F=tubo([o-d*h*.5,o-d*h*.42,o+d*h*.42,o+d*h*.5],[r*.9,r,r,r*.9],n); g.poe(V,vira_(V,F),cl,W,[tom*(1.06 if i%2 else .9) for i in range(len(F))])
def xis(g,z,cl,r=.030,h=.05,x=0.,y=0.): [volta_c(g,z+d,cl,r+.001*(s>0),.022,s*.75,x,y,n=6) for s,d in((1,0),(-1,0))]; volta_c(g,z-h*.6,cl,r,.018,.1,x,y,n=6)
def espira(g,z0,z1,r,cl,voltas_=3,larg=.022,n=12,W=AL,h=.005,a0=0.):
    """fita em caracol pelo cabo"""
    m=int(n*voltas_); P=[];N=[]
    for i in range(m+1): a=a0+TAU*voltas_*i/m; d=A(Co(a),S(a),0); P.append(d*r+A(0,0,z0+(z1-z0)*i/m)); N.append(d)
    P=np.array(P); N=np.array(N); D=np.gradient(P,axis=0); V,F=fita(P,N,np.cross(N,D),larg,h); g.poe(V,F,cl,W,[1.08 if (i//3)%2 else .9 for i in range(len(F))])
# ---------------- chama
def lingua(g,P,w,cl,W,tons=(1.06,.9),n=5,perfil=(.35,.9,1.,.8,.45,.05)):
    Q,_=curva(np.asarray(P,float),2); u=np.linspace(0,1,len(Q)); R=w*np.interp(u,np.linspace(0,1,len(perfil)),perfil); V,F=tubo(Q,R,n); cs=cl if isinstance(cl,str) else [cl[min(len(cl)-1,int((i//n)/(len(Q)-1)*len(cl)))] for i in range((len(Q)-1)*n)]+[cl[0],cl[-1]]; g.poe(V,vira_(V,F),cs,W,[tons[i%2] for i in range(len(F))])
def chama(g,o=(0,0,0),h=.30,W=AR,C=('fogo1','fogo2','fogo3','fogo4'),k=1.,seed=0):
    """labareda: miolo branco embaixo, linguas que escurecem para a ponta"""
    o=A(*o); q=lambda x,y,z:o+A(x*h,y*h,z*h)
    lingua(g,[q(0,0,.02),q(0,-.01,.20),q(.02,0,.42),q(-.02,.01,.66),q(.035,0,.86),q(.01,0,1.02)],.20*h*k,('fogo3','fogo4','fogo4','fogo3','fogo2','fogo1'),W,n=7,perfil=(.5,1.,1.05,.72,.36,.03))
    for i in range(6):
        a=rad(60*i+20+seed*17); e=.20+.03*((i*2)%3); z=(.62,.80,.55,.74,.50,.68)[i]; d=A(Co(a),S(a),0); t=A(-S(a),Co(a),0)*(1 if i%2 else -1); f=lambda r,b,z_:o+(d*r+t*b+A(0,0,z_))*h
        lingua(g,[f(.05,0,.02),f(e*.9,0,.14),f(e*1.10,.03,z*.45),f(e*.72,-.04,z*.74),f(e*.95,.05,z)],.105*h*k,('fogo2','fogo2','fogo1','fogo1'),W,perfil=(.5,1.,.95,.6,.04))
    for i in range(5): a=rad(72*i+50+seed*9); d=A(Co(a),S(a),0); lingua(g,[o+(d*.06+A(0,0,.03))*h,o+(d*.17+A(0,0,.18))*h,o+(d*.19+A(0,0,.34))*h,o+(d*.12+A(0,0,.54))*h],.085*h*k,('fogo4','fogo3','fogo2'),W,perfil=(.5,1.,.8,.05))
    for x,y,z in((.20,-.05,.88),(-.22,.06,.74)): cristal(g,q(x,y,z),.018*h/.3,.030*h/.3,'fogo2',W)
ROXO=dict(fogo1=(126,34,222),fogo2=(176,70,255),fogo3=(226,160,255),fogo4=(255,246,255)); FOGO=dict(fogo1=1.,fogo2=1.,fogo3=1.,fogo4=1.)
def maos(g,cl='pele'): mao(g,'r','aberta',cl); mao(g,'l','punho',cl)
def corpo(pele,cortes=(),cache='mur',tris=3300): g=VG(RACA,tris=tris,cortes=[alt(ZC)]+list(cortes),cache=cache); g.nu(lambda C:['pele' if pele(x,y,z,abs(x)) else '' for x,y,z in C]); return g

from dallarian import manto as capaD
# ---------------- enfeites
def prisma(g,o,d,l,r,cl,W,n=5,gira=0.):
    """cristal comprido de ponta lapidada"""
    d=un(d); o=A(*o); V,F=tubo([o-d*.02,o+d*l*.12,o+d*l*.68,o+d*l],[r*.8,r,r*.92,r*.06],n); g.poe(V,vira_(V,F),cl,W,[(1.2,.78,1.02,.9,.7)[i%n%5]*(1.12 if i//n==2 else 1) for i in range(n*3)]+[.8,1.2])
def cranio(g,o,n,up,k,W,presas=0,abre=.12,chif=0): T.cabeca_fera(g,o,n,up,k,W,'osso','osso2','oco','oco',0,'osso',presas,abre)
def cadeia(g,pts,cl='ferro',W=None,elo=.046,r=.0085,folga=0.):
    """corrente leve: elos quadrados alternados"""
    P,_=curva(np.asarray(pts,float),8); c=np.r_[0,np.cumsum(np.linalg.norm(np.diff(P,axis=0),axis=1))]; P[:,2]-=folga*4*(c/c[-1])*(1-c/c[-1]); n=max(2,int(c[-1]/(elo*.80))); Q=np.array([[np.interp(t,c,P[:,k]) for k in range(3)] for t in np.linspace(0,c[-1],n+1)])
    for i in range(n):
        a,b_=Q[i],Q[i+1]; d=un(b_-a); x=un(np.cross(d,(0,1,0) if abs(d[1])<.8 else (1,0,0))); y=np.cross(d,x); w=x if i%2 else y; m=(a+b_)/2; V,F=tubo([m+d*elo*.62*p+w*elo*.34*q for p,q in((1,.45),(1,-.45),(-1,-.45),(-1,.45))],r,3,1); g.poe(V,vira_(V,F),'elo',W(m) if callable(W) else (W or pesa(g,m)),[1.1 if k%2 else .85 for k in range(len(F))])
def pelos_mt(mt,a0,a1,z,cl,comp=.17,off=.03,n=16,larg=.060,seed=1,tons=(.84,1.1),W=None,cai=1.,abre=.25,cls=None):
    """fileira de pelo/penas sobre o manto: cada mecha segue o pano debaixo dela"""
    rg=np.random.default_rng(seed); zf=z if callable(z) else (lambda a:z)
    for i,a in enumerate(np.linspace(a0,a1,n,endpoint=a1-a0<359)):
        d=A(S(rad(a)),-Co(rad(a)),0); zz=zf(a); p=mt.p(a,zz,off+.008*(i%2)); w=W or mt.w(a,zz-comp*.45); L=comp*(.86+.30*rg.random()+.08*(i%2)); sl=np.cross((0,0,1),d); v=un(A(0,0,-cai)+d*abre+sl*rg.normal(0,.10)); Q,_=curva(np.array([p,p+un(v+d*.15)*L*.5,p+v*L]),2); K_,F=mecha(larg*(.9+.25*rg.random()),.014,len(Q),(.85,1.1,1.,.62,.08)); V=veste(K_,Q,np.repeat(sl[None],len(Q),0),np.repeat(d[None],len(Q),0)); t=tons[i%2]*(.94+.12*rg.random()); c=(cls[i%len(cls)] if cls else cl); g=mt.g; g.poe(V,vira_(V,F),c,w,[t*(.94,1.08,1.,.7)[k%4]*(1.05-.2*(k//4)/4) for k in range(len(F)-2)]+[t*.7,t*.8])
def pelos(g,P,N,cl,comp,W,larg=.056,seed=1,cai=.9,abre=.5,esp=.016,tom=1.,cam=1): T.pelego(g,None,A(0,0,1),0,cl,comp,larg,esp,cai,W,cam=cam,seed=seed,P=P,N=N,abre=abre,tom=tom,ang=(0,50))
def no_mt(mt,a,z,off=0.): d=A(S(rad(a)),-Co(rad(a)),0); return mt.p(a,z,off),d,mt.w(a,z)
def manga_larga(g,l,cl,forro,barra=None,x0=.40,x1=.80,fundo=.50,cls=None,lb=.020,ras=0.,m=6,extra=None):
    """manga de tunel que pende do antebraco (ossos sol1/sol2: sempre para baixo). cls(i,m)->classe da faixa i"""
    s=1 if l=='l' else -1; o='sol1' if l=='l' else 'sol2'; y0,z0=g.J['hand_l'][1],g.J['hand_l'][2]; R=[];I=[];U=[]; rg=np.random.default_rng(7+s); n=12
    SC=[(0,1.),(.62,.80),(1.,.20),(1.02,-.45),(.96,-1.2),(.86,-2.),(.35,-3.)]; SC=SC+[(-a,b) for a,b in SC[-2:0:-1]]; k=len(SC)
    for i in range(m+1):
        u=i/m; x=x0+(x1-x0)*u; rr=.082-.006*u; f=fundo*(.10+.90*u**1.5); L=[];Q=[];w=[]
        for j,(a,b) in enumerate(SC):
            e=max(0,-b-.45)/2.55; z=z0+.0+(rr*b if b>-.5 else -rr*.45-e*f); y=y0+a*rr*(1+.25*e); xx=x+(.05*e*u)+(ras*(1 if j%2 else -1)*e*(i==m)); L.append((s*xx,y,z)); Q.append((s*(xx-.004),y-.010*np.sign(a),z+.012*(b<-1)-.010*(b>.5))); w.append(float(sm(e*1.6)))
        R.append(L);I.append(Q);U+=w
    R,I=np.array(R),np.array(I); U=np.array(U); W={'lowerarm_'+l:1-U,o:U}; V,F=grade(R,1); F=vira_(V,F+[tuple(range(k))[::-1],tuple(m*k+j for j in range(k))])[:-2]; cs=[(cls(i//k,m) if cls else cl) for i in range(len(F))]; g.poe(V,F,cs,W,[1.06 if (i%k)%2 else .93 for i in range(len(F))]); g.poe(I.reshape(-1,3),[f[::-1] for f in F],forro,W,.85)
    def borda_(i,cl_,lb_): P=R[i]; N=np.array([un(p-A(p[0],y0,z0-.0)*A(1,1,1)) if 1 else 0 for p in P]); N[:,2]*=.3; T.moldura(g,P,np.array([un(q) for q in N]),cl_,lb_,{b:v[i*k:(i+1)*k] for b,v in W.items()},.008,1)
    if barra: borda_(m,barra,lb)
    return R,W,borda_
def olhos_(g,o,n,k,cl,W): pass

def fogueira(nome): return dict(azul=dict(fogo1=(24,60,220),fogo2=(40,120,255),fogo3=(90,200,255),fogo4=(228,250,255)),vermelho=dict(fogo1=(196,22,22),fogo2=(246,58,34),fogo3=(255,160,84),fogo4=(255,246,214)))[nome]
def espiga(g,p,d,l,r,cl,W,n=5,cur=None): espinho(g,A(*p)-un(d)*.01,A(*p)+un(d)*l,r,cl,W,n,None if cur is None else A(*p)+un(d)*l*.5+A(*cur),.05)
def na_capa(R,W,i,j):
    nl,nc=R.shape[:2]; return R[i][j]+A(0,.010,0),{k:float(np.asarray(v).reshape(nl,nc)[i][j]) for k,v in W.items() if np.asarray(v).reshape(nl,nc)[i][j]>.001}
def asa_plana(g,P,o,X,U,N,cl,barra,W,e=.008,lb=.016,tom=1.):
    """lamina plana de contorno P (x,z) com friso: serve de machado, asa de morcego, crista"""
    X,U,N=un(X),un(U),un(N); o=A(*o)
    for s in(1,-1):
        M=lambda x,z,h,s=s:(o+X*x+U*z+N*s*(e+h),W); relevo(g,P,M,cl,.0,None,(),(),tom,-e,N*s); barra and risco(g,M,P,lb,barra,.006,fecha=1)
