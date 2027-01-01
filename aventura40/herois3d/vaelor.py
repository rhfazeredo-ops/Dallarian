"""Vaelor, mago arcano elfo do sol. python3 heroi.py vaelor [skins]
 Manto = cone unico por skin: todo pano da saia (forro, abas, tabardo) sai do mesmo perfil e dos mesmos pesos, por isso as camadas andam juntas e a perna nao fura.
 Ombro(g) = modela ombreira/capuz/murca com o braco JA caido e devolve ao descanso em T pelos pesos."""
from lyandra_base import *
import lyandra_base as _LB
from anim import Rig
from contextlib import contextmanager
RACA=dict(ELFO,m=1.02,om=.036,qd=.020,cab=1.15,mao=1.16,pe=1.06,cin=.94,tor=1.02,bra=1.0,pes=.94)
JB=juntas(RACA); ZC=JB['spine_01'][2]-.006; ZN=JB['neck_01'][2]; ZP=JB['spine_03'][2]
PELE=dict(pele=(255,210,166),pele2=(240,172,134),labio=(240,172,142),olho=(250,248,240),iris=(44,190,84),pupila=(14,46,26),cilio=(92,56,30),sobra=(178,122,44),cabelo=(246,190,84),fita=(128,26,40),brinco=(240,186,60))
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
# ================= rosto e cabelo
def rosto(g,bravo=0):
    c=Cara(g,'elfo',0,larg=.97,queixo=1.04,nariz=.98); V=c.V.copy(); F=c.F; fixo_=np.exp(-((np.abs(V[:,0])/.022)**4))*(V[:,2]>.02)*(V[:,2]<.125)*(V[:,1]<-.06); k=(1-fixo_)[:,None]   # pele lisa: alisa testa, macas e maxilar, sem tocar nariz e boca
    for _ in range(10):
        a_=np.zeros_like(V); n_=np.zeros((len(V),1))
        for i in range(3): np.add.at(a_,F[:,i],V[F[:,(i+1)%3]]+V[F[:,(i+2)%3]]); np.add.at(n_,F[:,i],2.)
        V=V+(a_/np.maximum(n_,1)-V)*k*(.5 if _%2==0 else -.47)
    c.V=V; c.pele(); c.olhos(giro=.16,alto=.0112,larg=.0196); c.sobrancelha('sobra',grossa=1.35,z=.1185-.002*bravo,sobe=.010,x0=.010,x1=.066); c.orelhas(comp=.2,abre=.120,sobe=.100); return c
PF=(.55,1.,1.12,1.,1.10,.95,.18)
def _wf(s):   # mecha da frente
    o='tra_l' if s>0 else 'tra_r'
    def f(u): a=sm(np.clip((u-.34)/.4,0,1))*.9; return {'head':1-a,o:a}
    return f
def _wc(a0=.34):
    def f(u): a=sm(np.clip((u-a0)/.28,0,1)); b=sm(np.clip((u-.60)/.34,0,1)); return {'head':1-a,'cab2':a*(1-b),'cab3':a*b}
    return f
def cabelo(g,c,modo='meio',comp=.56,yt=0.,fr=0.,cf=.22):
    """meio = metade preso com fita e cachos compridos atras; coque = com no no alto; curto = chanel. yt empurra para tras (capa), fr para a frente (gola)"""
    T=(1.05,.90,1.10,.97); F=lambda P,w,e,**k:c.fio(P,w,e,'cabelo',**k)
    c.calota('cabelo',lambda C:(C[:,2]>.172+.30*np.maximum(0,-C[:,1]-.03))&(C[:,1]<.02)|((C[:,1]>.018)&(C[:,2]>.045)),.008,.80)
    if modo=='curto':
        R=.016
        for s in(-1,1):
            k=0 if s>0 else .004
            F([(R,-.088,.212),(R+s*.030,-.118,.228),(s*.078,-.110,.190),(s*.100,-.086,.120),(s*.100,-.070,.050),(s*.084,-.078,-.010-k)],.030,.022,n=11,tom=1.06,perfil=PF)
            F([(R,-.060,.232),(R+s*.036,-.082,.256),(s*.092,-.064,.214),(s*.112,-.036,.130),(s*.108,-.022,.045),(s*.088,-.034,-.024)],.034,.024,n=11,tom=.94,perfil=PF)
            F([(R,-.020,.242),(R+s*.036,-.030,.262),(s*.094,-.006,.222),(s*.110,.030,.130),(s*.104,.040,.040),(s*.084,.028,-.030)],.036,.024,n=11,tom=1.08,perfil=PF)
            F([(R,.020,.242),(s*.046,.040,.250),(s*.086,.070,.196),(s*.092,.086,.110),(s*.086,.082,.030),(s*.066,.066,-.032)],.036,.024,n=11,tom=.92,perfil=PF)
            F([(R*.5,.040,.240),(s*.024,.084,.236),(s*.044,.118,.170),(s*.046,.124,.090),(s*.042,.108,.020),(s*.030,.088,-.034)],.036,.024,n=11,tom=1.04,perfil=PF)
        F([(.0,.060,.238),(0,.112,.212),(0,.134,.140),(0,.130,.060),(0,.104,-.030)],.030,.022,n=9,tom=.96,perfil=(.6,1.,1.1,1.,.3)); return
    R=.010; no=A(0,.112,.196)
    for s in(-1,1):   # penteado para tras ate a fita
        for i,(x,y,z,t) in enumerate(((.012,-.090,.204,1.08),(.036,-.082,.200,.95),(.058,-.066,.190,1.06),(.074,-.040,.172,.92))):
            F([(R+s*x*.8,y,z),(R*.6+s*(x+.012),y+.022,z+.030-.004*i),(s*(x*1.02+.014),-.004+.01*i,.246-.020*i),(s*(x*.75+.010),.062,.236-.014*i),tuple(no+A(s*.010,-.004,-.003*i))],.029,.018,n=10,tom=t,perfil=(.6,1.,1.1,.95,.5))
        # mecha da frente: sai da risca, contorna a testa e cai rente ao rosto ate o peito
        q=[(s*.030,-.088,.214),(s*.052,-.096,.212),(s*.074,-.082,.184),(s*.086,-.064,.138),(s*.083,-.058,.070),(s*.090,-.064-fr*.4,.005),(s*.078,-.088-fr,-.070),(s*.092,-.112-fr,-cf+.06),(s*.076,-.122-fr,-cf-.02-.02*(s>0))]
        F(q,.0135,.012,n=16,tom=1.08,perfil=(.5,1.,1.1,1.,1.,1.1,.85,.15),W=_wf(s))
        F([(s*.066,-.060,.200),(s*.088,-.046,.184),(s*.099,-.032,.130),(s*.094,-.032,.060),(s*.102,-.044-fr*.3,.0),(s*.090,-.066-fr*.6,-.060),(s*.100,-.080-fr*.6,-.125)],.011,.010,n=12,tom=.90,perfil=(.5,1.,1.1,1.,1.,.8,.15),W=_wf(s))
    for s in(-1,1): F([(R,-.098,.190),(R+s*.018,-.104,.212),(R+s*.034,-.070,.246),(s*.040,.0,.256),(s*.018,.085,.222)],.018,.014,n=10,tom=1.12 if s>0 else 1.0,perfil=(.25,.9,1.1,1.,.5))
    V,Fa=tubo([tuple(no+A(0,-.014,.002)),tuple(no+A(0,.006,-.001)),tuple(no+A(0,.022,-.006))],[.026,.031,.024],8); c.poe(V,vira_(V,Fa),'fita',[1.12 if i%2 else .86 for i in range(len(Fa))])
    # cachos compridos: fileira de dentro (curta) e de fora
    H=lambda z:float(np.interp(-z,(0,.10,.25,.45),(.022,.050,.074,.080)))+yt*float(np.interp(-z,(-.05,.08),(0,1)))
    L=[(0,0,1.04,.0),(-.55,.0,.93,.05),(.55,.0,.97,-.02),(-1.,-.02,1.08,.10),(1.,-.02,1.0,.06)]
    for k,(a,dy,t,dz) in enumerate(L+[(-.80,-.030,.86,.17),(.80,-.030,.84,.20),(-.28,-.022,.82,.10),(.28,-.022,.88,.13)]):
        dentro=k>=5; x=a*.072; b=(-1)**k*.020; zf=-comp+dz; y=lambda z,e=0:.105-.030*abs(a)+H(z)+dy+e
        ini=[tuple(no+A(x*.25,.012,-.004)),(x*.9,.140-.03*abs(a),.170)] if not dentro and abs(a)<.9 else [(x*1.05,.062-.02*abs(a),.200),(x*1.25,.088-.02*abs(a),.160)]
        Z=np.linspace(.085,zf,6); F(ini+[(x*(1.22+.06*i)+b*(1 if i%2 else -1)*(.6+.18*i),y(z,.012*(1 if i%2 else -1)),z) for i,z in enumerate(Z)],.036-.004*dentro,.024,n=15,tom=t,perfil=(.5,.95,1.1,1.,1.12,1.,.95,.7,.16),W=_wc())
    if modo=='coque':
        q=A(0,.074,.256); V,Fa=tubo([tuple(q+A(0,-.004,-.030)),tuple(q+A(0,0,-.014)),tuple(q+A(0,.006,.002))],[.030,.033,.026],8); c.poe(V,vira_(V,Fa),'fita',[1.1 if i%2 else .86 for i in range(len(Fa))])
        for i in range(7): a=TAU*i/7; d=A(Co(a),S(a),0); F([tuple(q+d*.012),tuple(q+d*.038+A(0,.004,.014)),tuple(q+d*.034+A(0,.008,.038)),tuple(q+d*.006+A(0,.010,.050))],.026,.017,fora=tuple(d+A(0,0,.4)),n=6,tom=T[i%4],perfil=(.6,1.,1.,.7,.3))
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
    b0,b1={'ante':('lowerarm_','hand_'),'canela':('calf_','foot_'),'braco':('upperarm_','lowerarm_')}[parte]; a,b=g.J[b0+l],g.J[b1+l]; d=un(b-a); n=un(A(*lado)-d*(A(*lado)@d)); s=np.cross(d,n); W={b0+l:1.}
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
def tomo(g,o,X,U,N,w,h,e,W,capa_='couro',pag='papel',met='metal',emb=None):
    """livro: X largura (lombada em -X), U altura, N frente"""
    o=A(*o); X,U,N=un(X),un(U),un(N); bx=lambda c,a,b,d,cl,t=1.:g.poe(*caixa6(o+X*c[0]+U*c[1]+N*c[2],X*a,U*b,N*d),cl,W,t)
    bx((.004,0,0),w*.93,h*.93,e*.72,pag); 
    for s in(-1,1): bx((0,0,s*e*.86),w,h,e*.14,capa_)
    bx((-w*.96,0,0),w*.07,h,e,capa_,.85)
    for k in(-.55,.55): bx((-w*.96,h*k,0),w*.09,h*.05,e*1.06,met)
    for s in(-1,1):
        M=lambda x,z,hh,s=s:(o+X*x+U*z+N*s*(e+hh),W)
        for a in(-1,1):
            for b in(-1,1): q=[(a*w*1.03,b*h*1.03),(a*w*.58,b*h*1.03),(a*w*.66,b*h*.66),(a*w*1.03,b*h*.58)]; relevo(g,q,M,met,.005,n=N*s,base=-.006)
        if emb: emb(M)
    bx((w*.62,0,0),w*.42,h*.07,e*1.10,met,.95)
def livro_(g,mt,a=-58,z=None,off=.050,w=.072,h=.090,e=.026,capa_='livro',pag='papel',met='metal',emb=None,tira='couro'):
    z=z or ZC-.150; p=mt.p(a,z,off+e); d=A(S(rad(a)),-Co(rad(a)),0); W={k:v for k,v in mt.w(a,z).items()}; U=un(A(0,0,1)-d*.10); X=np.cross(U,d); X=X if X@A(0,-1,0)>0 or 1 else -X; N=un(d+A(0,0,.10)); tomo(g,p,X,U,N,w,h,e,W,capa_,pag,met,emb)
    for s in(-1,1): q=p+X*s*w*.5+U*(h-.004); q2=mt.p(a+s*12,ZC+.004,.030); V,F=fita([q+N*.004,(q+q2)/2+N*.012,q2+N*.004],[N]*3,[X]*3,.020,.006); g.poe(V,F,tira,{k:np.r_[[v]*8,[mt.w(a,ZC).get(k,0.)]*4] for k,v in W.items()}); g.poe(*caixa6((q+q2)/2+N*.016,X*.013,U*.010,N*.004),met,W)
def bota_(g,l,zt,cl,bico=None,sola='sola',off=.014,boca=None,barra=None,lam=(),cll='metal',ponta_=None,alt_=.070,abre=.012):
    """bota: cano justo ate zt e pe fino de bico; boca = classe da virola larga; ponta_ = (classe,altura) bico que sobe no joelho"""
    s=1 if l=='l' else -1; g.casca(lambda C:(C[:,2]<zt)&(C[:,2]>.115)&(C[:,0]*s>0),off,cl); sapato_(g,l,cl,bico,sola,lam,cll); a,b=JB['calf_'+l][2],JB['foot_'+l][2]; t=(a-zt)/(a-b)
    if boca: cano(g,l,'canela',t-.02,t+alt_/(a-b),off+.012,boca,None,n=12,abre=abre,m=2)
    if barra: volta(g,(JB['calf_'+l][0],JB['calf_'+l][1]+.012,zt-.006),(0,0,1),.024,barra,.010,off+.002,14,{'calf_'+l:1.})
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
def maos(g,cl='pele',unha=None): [mao(g,l,'aberta',cl if isinstance(cl,str) else cl[l=='r']) for l in 'lr']
def vae0():
    xe=JB['lowerarm_l'][0]; g=nasce(lambda x,y,z,p:p=='A',braco(xe+.085)+[perna(.30)],'calca',.37); c=rosto(g); cabelo(g,c,yt=.050); maos(g)
    mt=Manto(g,.115,.012,12); tunica(g,'vinho',.012); manga(g,.24,xe+.090,'creme',.020,.030,xe+.030,dobra=.005)
    zb=.335; P=mt.pano(4,356,lambda a:zb-.05*Co(rad(a))-.02*abs(S(rad(a))),'vinho',.012,'rosa',.026,m=8); mt.pano(-16,16,zb-.03,'vinho2',.0,None,m=8)
    M=peito(g,.014); risco(g,M,[(0,ZN-.045),(0,ZP),(0,ZC+.02)],.020,'rosa',n=4)
    faixa(g,ZC+.004,.046,'couro',.018,.012); q=frenteP(g,ZC+.004,.034); W=pesa(g,q)
    for d,w,h in(((0,0,.026),.034,.006),((0,0,-.026),.034,.006),((-.030,0,0),.006,.030),((.030,0,0),.006,.030),((.008,-.002,0),.022,.004)): g.poe(*caixa6(q+A(*d),(w,0,0),(0,.008,0),(0,0,h)),'metal',W)
    livro_(g,mt,-52,emb=lambda M:est(g,M,0,0,losango(.030,.040),'livro2',.004))
    with caido(g): murca(g,'roxo','rosa',zf=lambda a:ZN-.225-.030*abs(S(rad(a)))**3+.02*(Co(rad(a))<0)*Co(rad(a))**2,lb=.022,abre=5,fora=.012,off=.050)
    colarinho(g,'roxo','rosa',.085,20,.014,.014); M=peito(g,.045); q=A(0,-.150,ZN-.060); gema(g,fixo(q,(0,-1,.25),(0,0,1),{'spine_03':1.}),0,0,.014,.016,'metal','metal2',.018)
    for l in 'lr': munheca(g,l,'couro2',.52,1.,5); bota_(g,l,.300,'bota',None,'sola',.016,'bota2',alt_=.075,abre=.014)
    orbe(g); return g,dict(BASE,**PELE,vinho=(112,34,80),vinho2=(78,24,58),rosa=(190,116,158),roxo=(112,62,166),creme=(238,216,178),calca=(66,52,62),livro=(126,74,44),livro2=(186,112,60),bota=(128,74,44),bota2=(150,90,54),metal2=(160,112,40),vidro=(170,120,216),vidro2=(132,92,190),giro=(214,124,255),miolo=(250,226,255),lustro=(255,255,255)),MT,ORB
ORB=dict(vidro=.75,vidro2=.55,giro=1.,miolo=1.,lustro=1.)
from dallarian import manto as capaD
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
def vae():
    g=nasce(calca='calca',zs=.86,zi=.46); J=JB; c=rosto(g,1); cabelo(g,c,yt=.045); maos(g); mt=Manto(g,.19,.006,12,cF=.80,cL=.72,ca=.40)
    tunica(g,'ameixa',.012); manga(g,.24,J['lowerarm_l'][0]+.16,'ameixa',.016,.014,.50,dobra=.004)
    duas=lambda u,a:'magenta' if (a%360<72+18*u or a%360>288-18*u) else 'roxo'
    mt.pano(118,242,lambda a:.30+.07*abs(Co(rad(a*3))),'magenta2',.004,'metal',.026)
    for s in(-1,1):
        P=mt.pano(*((14,138) if s>0 else (-138,-14)),lambda a:.27+.16*abs(abs(a)-80)/80-.10*(abs(a)<40),duas,.016,'metal',.032,afina=(44,0) if s>0 else (0,-44),leva=.03)
        M=P.M(s*72); losg(g,M,0,.47,.048,.086,.020,'metal','metal'); risco(g,M,[(-s*.07,.36),(-s*.085,.46),(-s*.05,.58),(0,.72)],.020,'metal',n=3,perf=(1,1,.3)); risco(g,M,[(s*.075,.36),(s*.09,.47),(s*.05,.58)],.020,'metal',n=3,perf=(1,1,.3))
    T=mt.pano(-16,16,lambda a:.52+.006*abs(a),lambda u,a:'magenta' if u<.62 else 'roxo',.040,'metal',.022,passo=8,h=.008); M=T.M(0)
    losg(g,M,0,.83,.030,.062,.014,'metal'); losg(g,M,0,.655,.034,.058,.014,'metal','roxo'); risco(g,M,[(0,1.02),(0,.89)],.010,'metal'); [risco(g,M,[(s*.055,.70),(s*.045,.62),(0,.575)],.010,'metal',n=3) for s in(-1,1)]
    M=peito(g,.015)
    for s in(-1,1):
        borda(g,M,[(s*.055,ZN-.06),(s*.115,ZN-.075),(s*.150,ZP-.03),(s*.120,ZP-.115),(s*.085,ZP-.075)],'magenta','metal',.012); risco(g,M,[(s*.018,ZN-.055),(s*.050,ZP+.055),(s*.016,ZP+.005),(0,ZP-.055)],.012,'metal',n=2); risco(g,M,[(s*.085,ZP-.075),(s*.04,ZP-.14),(0,ZP-.16)],.010,'metal',n=2)
    losg(g,M,0,ZP+.045,.020,.042,.009,'metal')
    colarinho(g,'ameixa','metal',.085,24,.016,.018); gema(g,fixo((0,-.118,ZN-.028),(0,-1,.35),(0,0,1),{'spine_03':.9,'neck_01':.1}),0,0,.017,.020,'verde','metal')
    faixa(g,ZC+.040,.030,'couro',.016); faixa(g,ZC+.000,.042,'couro2',.020,.012); faixa(g,ZC-.010,.030,'couro',.032,inc=.028)
    gema(g,fixo(frenteP(g,ZC+.008,.074),(0,-1,0),(0,0,1),{'pelvis':.8,'spine_01':.2}),0,0,.030,.046,'gema','metal',.030)
    livro_(g,mt,-56,ZC-.17,.055,.082,.105,.030,emb=lambda M:(losg(g,M,0,0,.034,.050,.010,'metal','gema')))
    with caido(g):
        for l in 'lr':
            s=1 if l=='l' else -1; R,W=ombro(g,l,'roxo','metal',lambda a:ZN-.185-.035*(1-abs(a-90)/55),.050,.045,(38,142)); M=nog(R,W,3,4); losg(g,M,0,0,.030,.040,.012,'metal')
            R,W=ombro(g,l,'roxo2','metal',lambda a:ZN-.070-.045*(1-abs(a-80)/60),.072,.040,(22,140),8,4,.022,r0=.085,cls=lambda u,a:'magenta' if u>.6 else 'roxo'); [losg(g,nog(R,W,2,j),0,0,.028,.034,.011,'metal','metal') for j in(2,5)]
    for l in 'lr':
        cano(g,l,'ante',.30,.96,.016,'couro2','metal',.020,abre=.016); M=no_membro(g,l,'ante',.020,(0,-1,.6)); risco(g,M,[(0,.36),(.030,.55),(0,.90),(-.030,.55)],.010,'metal',fecha=1); est(g,M,0,.56,[(a,b*2.4) for a,b in losango(.014,.05)],'gema',.010)
        bota_(g,l,.500,'bota','metal','sola',.014,None,'metal',LAM,'metal'); joelho(g,l,'metal','metal','gema',.046,.074,off=.022,z=-.055)
    orbe(g,.110,('cristal','cristal2','giro','miolo')); c0=(0,0,.098)
    for a,b in((20,140),(200,300)): anel(g,c0,.150,.0065,(.15,-.35,1),'giro',12,a,b,perf=(.2,1,1.6,.2))
    for a in(60,180,300): cristal(g,A(*c0)+A(.165*Co(rad(a)),.165*S(rad(a)),.07*S(rad(a+40))),.011,.022,'giro')
    cristal(g,A(*c0)+A(0,0,.155),.014,.030,'giro')
    return g,dict(BASE,**PELE,ameixa=(78,34,84),roxo=(136,50,178),roxo2=(112,40,150),magenta=(186,34,108),magenta2=(128,22,72),metal=(248,182,46),calca=(70,52,66),couro=(136,76,46),couro2=(104,54,44),livro=(128,70,42),bota=(104,48,50),gema=(176,70,240),verde=(40,190,90),cristal=(168,140,232),cristal2=(122,96,196),giro=(206,90,255),miolo=(252,230,255),lustro=(255,255,255)),MT,dict(ORB,cristal=.7,cristal2=.45,gema=.35)
def triquetra(g,M,x,z,r,cl,w=.009):
    for a in(90,210,330): risco(g,M,[(x+Co(rad(a))*r*.62+r*Co(t),z+S(rad(a))*r*.62+r*S(t)) for t in(TAU*i/14 for i in range(14))],w,cl,.006,fecha=1)
def vaer():
    g=nasce(calca='vinho',zs=.34); J=JB; c=rosto(g); cabelo(g,c,yt=.120,fr=.02); mao(g,'l','aberta','ouro2'); mao(g,'r','aberta','ouro2'); mt=Manto(g,.17,.008,12)
    tunica(g,'rubro',.012); manga(g,.24,J['lowerarm_l'][0]+.12,'rubro',.018,.014,.49,dobra=.004)
    mt.pano(0,360,.19,'rubro',.0,'metal',.030,m=8); [mt.pano(s*36-14,s*36+14,lambda a:.255+.004*abs(a-s*36),'roxo',.016,'metal',.024,passo=7,h=.006) for s in(-1,1)]
    for s in(-1,1): mt.pano(*((20,172) if s>0 else (-172,-20)),lambda a:.40+.20*abs(Co(rad(a)))*(abs(a)<90)+.02*S(rad(a*5)),'rubro2',.030,'metal',.026,afina=(26,0) if s>0 else (0,-26),leva=.02); mt.pano(s*27-9,s*27+9,lambda a:.60+.005*abs(a-s*27),'roxo2',.044,'metal',.014,passo=6,h=.005)
    T=mt.pano(-15,15,lambda a:.305+.006*abs(a),'rubro',.060,'metal',.020,passo=7.5,h=.008); M=T.M(0); triquetra(g,M2(M,.004),0,.66,.048,'metal',.014); gema(g,M2(M,.008),0,.66,.015,.036,'gema','metal',.016); losg(g,M,0,.46,.018,.040,.009,'metal','gema'); est(g,M,0,.795,losango(.010,.026),'metal',.008)
    M=peito(g,.015)
    for s in(-1,1): risco(g,M,[(s*.020,ZC+.05),(s*.030,ZP-.02),(s*.060,ZP+.06),(s*.11,ZP+.09)],.011,'metal',n=3); risco(g,M,[(s*.065,ZC+.05),(s*.075,ZP-.03),(s*.120,ZP+.04)],.010,'metal',n=3); risco(g,M,[(0,ZP+.02),(s*.045,ZP+.10),(s*.03,ZN-.06)],.011,'metal',n=3)
    gema(g,M,0,ZP+.105,.014,.022); gema(g,M,0,ZP-.015,.010,.016)
    colarinho(g,'rubro','metal',.125,34,lambda q:.045+.030*q,.040,lb=.014,forro='rubro2',y0=.010); colarinho(g,'rubro2','metal',.070,16,.010,.0,lb=.010)
    faixa(g,ZC+.018,.085,'couro',.014); faixa(g,ZC+.060,.016,'metal',.022); faixa(g,ZC-.026,.016,'metal',.022); gema(g,fixo(frenteP(g,ZC+.014,.086),(0,-1,0),(0,0,1),{'pelvis':.8,'spine_01':.2}),0,0,.028,.048,h=.028)
    for s in(-1,1): P=mt.pano(s*62-44,s*62+44,lambda a:ZC-.135-.055*(1-abs(a-s*62)/44),'rubro2',.046,'metal',.020,m=3,h=.008)
    capaD(g,'roxo','metal','roxo2',comp=1.30,w0=.235,w1=.50,lb=.055,off=.085,prega=.024,n=12,z0=ZP+.145,y1=.20)
    with caido(g):
        for l in 'lr':
            s=1 if l=='l' else -1; q=domo(l,(.140,.145,.118)); W=WO(l,.45); ombro(g,l,'rubro2','metal',lambda a:ZN-.14,.040,.01,(40,140))
            for f,ls,T_ in((84,.150,(-62,-22,22,62)),(60,.185,(-72,-26,22,68)),(34,.205,(-84,-30,30,84))):
                for t in T_: p,n=q(f,t); petala(g,p+n*.014-A(s*.02,0,0),un(A(s*(.45+.55*Co(rad(t))),S(rad(t))*.62,-.50+.30*(f<70)+.18*(f<40))),un(n+A(0,0,.35)),ls*(1-.0012*abs(t)),.088,'rubro' if f!=54 else 'rubro2','metal',W,.02)
            p=A(s*.135,-.118,ZN-.055); gema(g,fixo(p,(s*.25,-1,.25),(0,0,1),{'spine_03':.6,'clavicle_'+l:.4}),0,0,.022,.036,h=.026)
    for l in 'lr':
        cano(g,l,'ante',.22,.98,.016,'couro2','metal',.022,abre=.020); M=no_membro(g,l,'ante',.022,(0,-1,.6))
        for s in(-1,1): risco(g,M,[(0,.30),(s*.030,.48),(s*.008,.66),(s*.028,.82),(0,.94)],.010,'metal',n=3)
        est(g,M,0,.46,[(a,b*3) for a,b in losango(.016,.040)],'gema',.014); bota_(g,l,.40,'couro2','metal','sola',.014,None,None,LAM,'metal'); gema(g,no_membro(g,l,'canela',.018),0,.60,.014,.10)
    orbe(g,.090); return g,dict(BASE,**PELE,rubro=(140,20,34),rubro2=(110,14,30),vinho=(74,16,28),roxo=(108,36,128),roxo2=(78,24,98),metal=(228,160,66),ouro2=(216,152,70),couro=(108,46,38),couro2=(96,48,40),gema=(160,60,230),vidro=(168,104,226),vidro2=(130,76,200),giro=(226,140,255),miolo=(252,232,255),lustro=(255,255,255)),dict(MT,ouro2=.55),dict(ORB,gema=.35)
def vaen():
    zv=ZP+.000; g=nasce(lambda x,y,z,p:p=='T' and y<.03 and z>zv+1.9*abs(x),vcorte(zv,1.9),'bota',.30); J=JB; c=rosto(g,1); cabelo(g,c,'coque',yt=.055,fr=.015); maos(g); mt=Manto(g,.235,.012,12)
    V=lambda C:~((C[:,1]<.03)&(C[:,2]>zv+1.9*np.abs(C[:,0]))); debrum(g,tunica(g,'negro',.012,cond=V),'negro2',.014,.006,lambda P:(P[:,2]>zv-.02)&(np.abs(P[:,0])<.10)&(P[:,1]<-.02)); manga(g,.24,J['lowerarm_l'][0]+.10,'negro',.020,.020,.47,dobra=.005)
    M=peito(g,.014)
    for i in range(4):
        z=zv-.005-.030*i
        for s in(-1,1): risco(g,M,[(-s*.026,z),(s*.026,z-.028)],.010,'couro',.006)
    B_=mt.pano(0,360,.085,lambda u,a:'negro2' if int((a+7)//15)%4==0 else 'negro',.0,'metal',.030,m=9)
    for a in(-55,55,-110,110,180): M=B_.M(a%360); risco(g,M,[(0,.42),(0,.11)],.026,'metal',perf=(.1,1.)); [risco(g,M,[(0,.16),(k*.06,.115)],.014,'metal') for k in(-1,1)]
    # estola vermelha de borda recortada
    Z=[1.05,.92,.80,.765,.70,.56,.475,.455,.42,.385,.30,.20,.125]; X=[.062,.072,.078,.060,.076,.082,.098,.072,.110,.128,.110,.060,.0]; P=mt.pano(-34,34,.122,'negro',.004,None,passo=6,m=9); M=P.M(0); C_=[(x,z) for x,z in zip(X,Z)]+[(-x,z) for x,z in zip(X[-2::-1],Z[-2::-1])]; chapa(g,M,C_,'rubro',.034,passo=.06); risco(g,M2(M,.034),C_,.016,'metal',.007,fecha=1)
    risco(g,M2(M,.036),[(-.100,.345),(-.05,.27),(0,.245),(.05,.27),(.100,.345)],.012,'metal',n=2); gema(g,M2(M,.038),0,.255,.020,.046,h=.024)
    faixa(g,ZC+.045,.130,'rubro',.016,.012); faixa(g,ZC+.108,.018,'metal',.024); faixa(g,ZC-.018,.018,'metal',.026); M=peito(g,.030); borda(g,M,[(-.050,ZC+.135),(.050,ZC+.135),(.036,ZC+.01),(0,ZC-.03),(-.036,ZC+.01)],'rubro','metal',.011); gema(g,fixo(frenteP(g,ZC-.005,.060),(0,-1,0),(0,0,1),{'pelvis':.9,'spine_01':.1}),0,0,.020,.038,h=.026)
    W=mt.w(0,ZC-.10); corrente(g,[mt.p(-46,ZC-.02,.05),mt.p(-25,ZC-.15,.07),mt.p(0,ZC-.20,.075),mt.p(25,ZC-.15,.07),mt.p(46,ZC-.02,.05)],'metal',.0062,.030,W)
    livro_(g,mt,-64,ZC-.16,.055,.078,.100,.028,emb=lambda M:(losg(g,M,0,0,.036,.052,.009,'metal'),gema(g,M,0,0,.014,.024)))
    colarinho(g,'rubro','metal',.190,48,lambda q:.070+.075*q,lambda q:.030*q,lb=.016,forro='rubro2',y0=.012,rb=.080)
    with caido(g):
        for l in 'lr':
            s=1 if l=='l' else -1; q=domo(l,(.125,.135,.108)); W=WO(l,.45)
            for f,ls,T_ in((92,.20,(-55,-28,0,28,56)),(72,.26,(-48,-22,6,34,62)),(52,.31,(-36,-8,20,48))):
                for k,t in enumerate(T_): p,n=q(f,t); folha(g,p+n*.010,un(A(s*(.4+.6*Co(rad(t))),S(rad(t))*.55+.12,-.42+.34*(f<80)+.26*(f<55))),un(n+A(0,0,.3)),ls*(1-.08*(k==0)),.052,'pena' if k%2 else 'pena2',W,-.22)
            for k in range(3): p,n=q(36,-25+40*k); folha(g,p+n*.02,un(A(s*.95,.10+.25*k,.62)),un(n+A(0,0,.2)),.30-.03*k,.046,'pena',W,-.25)
            R,W2=ombro(g,l,'rubro','metal',lambda a:ZN-.060-.095*(1-abs(a-62)/50),.060,.045,(34,128),8,4,.020,r0=.10); M=nog(R,W2,2,3); [risco(g,M,[(x*s,-.03),(x*s+.02,.0),(x*s,.03)],.008,'metal',n=3) for x in(-.03,.02)]
            p=A(*OMB[l])+A(-s*.030,-.01,.118); esfera(g,p+A(0,0,.045),.046,(-.2,-.7,.6),lambda u,j,i:'miolor' if u<.12 else 'gema' if u<.5 else 'gema2',7,10,W); anel(g,p+A(0,0,.018),.046,.010,(0,0,1),'metal',12,W=W); [espinho(g,p+A(.046*Co(t),.046*S(t),.018),p+A(.054*Co(t),.054*S(t),.050),.010,'metal',W,4) for t in(TAU*i/6 for i in range(6))]
            p=A(s*.135,-.185,ZN-.055); corrente(g,[p+A(0,.01,.02),p+A(0,-.012,-.08),p+A(0,-.004,-.19)],'metal',.0068,.030,{'spine_03':1.})
    for l in 'lr':
        cano(g,l,'ante',.18,.92,.016,'rubro','metal',.020,abre=.022); volta(g,J['hand_'+l]-A((1 if l=='l' else -1)*.018,0,0),(1,0,0),.034,'couro2',.008,.008,12,{'lowerarm_'+l:1.}); M=no_membro(g,l,'ante',.022,(0,-1,.6)); est(g,M,0,.40,[(a,b*3) for a,b in losango(.018,.040)],'gema',.014); [risco(g,M,[(s*.03,.24),(s*.022,.5),(0,.74)],.010,'metal',n=2) for s in(-1,1)]; est(g,M,0,.80,[(a,b*3) for a,b in losango(.010,.022)],'gema',.010)
        bota_(g,l,.28,'bota','rubro','sola',.014,None,None,LAM,'metal')
    orbe(g,.098,('vidro','vidro2','giro','miolo')); anel(g,(0,0,.030),.078,.010,(0,0,1),'metal',14,W=AL); [espinho(g,A(.080*Co(t),.080*S(t),.030),A(.100*Co(t+.25),.100*S(t+.25),.074),.009,'metal',AL,4) for t in(TAU*i/7 for i in range(7))]
    return g,dict(BASE,**PELE,negro=(50,44,48),negro2=(66,56,58),pena=(46,42,54),pena2=(66,60,74),rubro=(156,20,28),rubro2=(116,12,22),metal=(214,162,84),couro=(112,66,42),couro2=(92,54,38),livro=(104,68,40),bota=(64,42,40),gema=(232,28,36),gema2=(150,10,24),miolor=(255,190,180),vidro=(96,14,18),vidro2=(52,12,16),giro=(236,34,36),miolo=(255,150,120),lustro=(255,236,230)),MT,dict(ORB,gema=.4,miolor=.8)
def estrelinha(g,M,x,z,r,cl='metal',h=.006): est(g,M,x,z,pontas(4,r,r*.24),cl,h)
def constel(g,M,P,cl='metal',w=.006):
    risco(g,M,P,w,cl,.004); [estrelinha(g,M,x,z,.030 if i%2 else .022,cl) for i,(x,z) in enumerate(P)]
def vaee():
    xe=JB['lowerarm_l'][0]; g=nasce(calca='azul3',zs=.34); J=JB; c=rosto(g); cabelo(g,c,yt=.150,fr=.02); maos(g); mt=Manto(g,.165,.008,12)
    tunica(g,'azul',.012); manga(g,.24,xe+.10,'creme',.024,.034,xe+.02,dobra=.005)
    mt.pano(0,360,.20,'azul3',.0,'metal',.030,m=8); M=mt.pano(-20,20,.19,'azul3',.006,None,m=8).M(0); gema(g,M,0,.265,.018,.050); risco(g,M,[(-.085,.21),(0,.38),(.085,.21)],.014,'metal')
    for s in(-1,1):
        P=mt.pano(*((16,168) if s>0 else (-168,-16)),lambda a:.27+.11*(abs(abs(a)-50)/50)**1.,'azul',.018,'metal',.026,afina=(8,0) if s>0 else (0,-8),leva=.02); M=P.M(s*48); constel(g,M,[(-.06,.84),(-.01,.76),(.03,.64),(-.03,.56),(.05,.48)]); risco(g,M,[(s*.07,.40),(s*.03,.50),(s*.05,.62)],.008,'metal',n=3,perf=(1,.3)); risco(g,M,[(-s*.06,.36),(-s*.02,.47),(-s*.055,.58)],.008,'metal',n=3,perf=(1,.3)); constel(g,P.M(s*100),[(-.05,.75),(.02,.62),(.0,.48)]); constel(g,P.M(s*140),[(-.03,.70),(.03,.55),(-.02,.42)])
    for s in(-1,1): mt.pano(*((20,110) if s>0 else (-110,-20)),lambda a:.62-.24*(abs(a)-20)/90,'azul2',.034,'metal',.018,afina=(34,0) if s>0 else (0,-34),h=.006)
    T=mt.pano(-11,11,lambda a:.56+.008*abs(a),'azul',.052,'metal',.018,passo=5.5,h=.008); gema(g,T.M(0),0,.66,.014,.034); risco(g,T.M(0),[(0,1.03),(0,.74)],.008,'metal')
    M=peito(g,.014); risco(g,M,[(0,ZN-.05),(0,ZC+.03)],.030,'azul2'); [risco(g,M,[(s*.022,ZN-.05),(s*.022,ZC+.03)],.010,'metal') for s in(-1,1)]; [constel(g,M,[(s*.11,ZP+.0),(s*.065,ZP-.05),(s*.085,ZP-.12),(s*.05,ZP-.19)]) for s in(-1,1)]
    colarinho(g,'azul','metal',.105,26,.018,.020,lb=.012)
    faixa(g,ZC+.006,.052,'couro',.018,.012); q=fixo(frenteP(g,ZC+.006,.080),(0,-1,0),(0,0,1),{'pelvis':.8,'spine_01':.2}); est(g,q,0,0,pontas(4,.068,.024),'metal',.016); gema(g,M2(q,.008),0,0,.022,.028,h=.024)
    livro_(g,mt,-56,ZC-.155,.058,.078,.098,.028,emb=lambda M:estrelinha(g,M,0,0,.050,'metal',.010))
    # capa de pele branca
    R,W=capaD(g,'pelo',None,'pelo2',comp=1.28,w0=.240,w1=.48,off=.080,prega=.014,n=10,z0=ZP+.140,y1=.20); nl,nc=R.shape[:2]; W={k:v.reshape(nl,nc) for k,v in W.items()}; rg=np.random.default_rng(5)
    def w_(i,j): i=min(max(i,0),nl-1); i0=int(min(i,nl-2)); t=i-i0; return {k:float(v[i0,j]*(1-t)+v[i0+1,j]*t) for k,v in W.items()}
    def tufo(j,i0,i1,larg,cl,lado=0.,fora=.006,tom=1.,sobra=0.):
        T=np.linspace(i0,i1,5); P=[]; Ws=[]
        for q,i in enumerate(T):
            k=int(min(i,nl-2)); t=i-k; u=q/4; P.append(R[k,j]*(1-t)+R[k+1,j]*t+A(lado*u**1.5,fora+.012*S(math.pi*u),-sobra*u*u)); Ws.append(w_(i,j))
        P=np.array(P); K,F=mecha(larg,.020,5,(.55,1.,1.,.75,.10)); V=veste(K,P,np.repeat([[1.,0,0]],5,0),np.repeat([[0,1.,.1]],5,0)); g.poe(V,vira_(V,F),cl,_W([w for w in Ws for _ in range(4)]),[tom*(.95,1.05,1.,.7)[i%4] for i in range(len(F))])
    C3=('pelo','pelo3','pelo2')
    for j in range(nc):
        i=-.3-rg.random()*.8; k=j
        while i<nl-1.2: L=rg.uniform(1.9,2.7); e=min(i+L,nl-1); tufo(j,max(i,0),e,rg.uniform(.042,.056),C3[k%3],rg.normal(0,.02),.008+.004*(k%2),1.,.07*(e>nl-1.5)+.02); i+=L*.66; k+=1+int(rg.integers(2))
    for j,s in((0,-1),(nc-1,1)):
        for i in np.arange(.4,nl-.8,.62): tufo(j,i,min(i+1.25,nl-1),.040,C3[int(i*3)%2],s*rg.uniform(.06,.10),.004,1.,.03)
    with caido(g):
        R,W=murca(g,'azul','metal',zf=lambda a:ZN-.190-.060*abs(S(rad(a)))**6+.05*max(0,-Co(rad(a)))-.035*max(0,Co(rad(a)))**4,off=.056,abre=7,fora=.020,lb=.020)
        for j in(4,20): M=nog(R,W,5,j); constel(g,M,[(-.065,.025),(.0,-.015),(.065,.030)],w=.008)
        for l in 'lr':
            s=1 if l=='l' else -1; W_=WO(l,.45); o=OMB[l]; 
            for k in range(1): espinho(g,o+A(s*.085,.0,.055),o+A(s*.215,.0,.170),.036,'osso',W_,6,o+A(s*.205,0,.050),.06)
            anel(g,o+A(s*.098,0,.055),.036,.009,(1*s,0,.1),'metal',10,W=W_)
            for k in range(7):   # estola de pelo no pescoco
                a=rad(28+k*24); p=A(s*S(a)*.112,.016-Co(a)*.104,ZN+.055-.060*max(0,Co(a))); 
                for q in range(2): folha(g,p+A(0,0,.014*(1-q)),un(A(s*S(a)*1.,-Co(a)*1.,-.22-.16*q+rg.normal(0,.1))),A(s*S(a)*.4,-Co(a)*.4,1),.135+.03*q,.056,('pelo','pelo3')[(k+q)%2],{'spine_03':.75,'clavicle_'+l:.25},.16)
    M=fixo((0,-.170,ZN-.085),(0,-1,.25),(0,0,1),{'spine_03':1.}); est(g,M,0,0,pontas(4,.070,.026),'metal',.018); gema(g,M2(M,.008),0,0,.020,.028,h=.024)
    for l in 'lr':
        cano(g,l,'ante',.36,.97,.016,'azul','metal',.018,abre=.014); M=no_membro(g,l,'ante',.020,(0,-1,.6)); gema(g,M,0,.52,.014,.09); gema(g,M,0,.80,.009,.05); bota_(g,l,.30,'bota',None,'sola',.014); cano(g,l,'canela',.40,.74,.016,'azul','metal',.014,abre=.004); o=JB['foot_'+l]; gema(g,fixo(o+A(0,-.100,.030),(0,-.62,.8),(0,.8,.62),{'foot_'+l:1.}),0,0,.014,.030)
    orbe_estrela(g); return g,dict(BASE,**PELE,azul=(34,58,170),azul2=(44,82,206),azul3=(26,34,102),creme=(236,218,186),metal=(230,190,112),couro=(124,74,46),livro=(116,66,40),bota=(124,72,48),pelo=(250,244,232),pelo2=(222,208,190),pelo3=(238,228,212),osso=(246,238,222),gema=(70,150,250),vidro=(46,66,180),vidro2=(26,34,110),giro=(120,206,255),miolo=(232,248,255),lustro=(255,255,255)),MT,dict(ORB,vidro=.5,vidro2=.35,gema=.4)
def orbe_estrela(g,r=.096):
    c=A(0,0,r-.012); esfera(g,c,r,OLHAR,lambda u,j,i:'vidro' if u<.5 and (i+j)%2 else 'vidro2' if u>.35 else 'vidro',9,14)
    f=un(OLHAR); M=fixo(c+f*r*.96,f,(0,0,1),AL); est(g,M,0,0,pontas(4,.082,.020),'giro',.026); est(g,M2(M,.016),0,0,pontas(4,.040,.014,45),'miolo',.020)
    for e in((.5,-.5,.9),(-.6,-.4,.8)): anel(g,c,r*1.10,.0038,e,'metal',18)
def orbe_negro(g,c,r,W):
    """buraco negro: miolo escuro e aneis de luz"""
    c=A(*c); esfera(g,c,r*.80,OLHAR,lambda u,j,i:'vazio' if u<.42 else 'vazio2',8,12,W)
    for e,rr,w,cl in((OLHAR,1.,.014,'giro'),((.25,-.85,.45),1.12,.007,'ciano'),((-.35,-.7,.62),1.10,.008,'giro2'),((.1,-.55,.83),.90,.008,'miolo')): anel(g,c,r*rr,w,e,cl,20,W=W)
def echarpe(g,l,cl='noite'):
    """pano de noite estrelada que pende do chifre da ombreira (osso sol1/sol2)"""
    s=1 if l=='l' else -1; b='sol1' if s>0 else 'sol2'; R=[]; W={b:1.}; rg=np.random.default_rng(3+s); H=(1.50,1.32,1.10,.86,.62,.44)
    for i,z in enumerate(H): u=i/5; w=.020+.085*min(1,u*1.5); R.append([(s*(.43+x*w+.035*u),.10+.030*(1 if j%2 else -1)*min(1,u*2)+.02*u,z-(.16*max(0,x)*u+.05*(1-abs(x))*u)) for j,x in enumerate((-1,-.5,0,.5,1))])
    R=np.array(R); V,F=grade(R); g.poe(V,F,[cl if (i//4+i)%2 else cl+'2' for i in range(len(F))],W,[1.06 if i%2 else .92 for i in range(len(F))]); nl,nc=R.shape[:2]; WW={b:np.ones(nl*nc)}; risco(g,lambda x,z,h:(A(x,np.interp(-z,-R[:,0 if x*s<.43 else 4,2],R[:,0 if x*s<.43 else 4,1])-h-.003,z),W),[tuple(p[[0,2]]) for p in R[:,0]]+[tuple(p[[0,2]]) for p in R[-1,1:-1]]+[tuple(p[[0,2]]) for p in R[::-1,4]],.012,'metal')
    for k in range(34):
        i=int(rg.integers(1,5)); j=int(rg.integers(0,4)); a,c=rg.random(2); p=(R[i,j]*(1-a)+R[i+1,j]*a)*(1-c)+(R[i,j+1]*(1-a)+R[i+1,j+1]*a)*c; r=rg.choice((.006,.009,.013)); nn=un(np.cross(R[i,j+1]-R[i,j],R[i+1,j]-R[i,j])); nn=nn if nn[1]<0 else -nn
        for q in(-1,1): X,U,N=eixos_(nn*q,(0,0,1)); g.poe([p+N*.003+U*r*1.3,p+N*.003+X*r,p+N*.003-U*r*1.3,p+N*.003-X*r],[(0,1,2,3)],('astro','miolo','giro')[k%3],W)
    return b
def lua(g,M,x,z,r,cl,h=.008,aber=.62,gira=0.):
    P=[(r*Co(t),r*S(t)) for t in np.radians(np.linspace(50,310,13))]; r2=math.hypot(P[0][0]-aber*r*.35,P[0][1]); Q=[(aber*r*.35+r2*Co(t),r2*S(t)) for t in np.linspace(math.atan2(P[-1][1],P[-1][0]-aber*r*.35)%TAU,math.atan2(P[0][1],P[0][0]-aber*r*.35),9)[1:-1]]; c,s=Co(rad(gira)),S(rad(gira)); chapa(g,M,[(x+a*c-b*s,z+a*s+b*c) for a,b in P+Q],cl,h)
def vaez():
    zv=ZP+.015; xs=.405; J=JB; g=nasce(lambda x,y,z,p:(p=='T' and y<.03 and z>zv+1.7*abs(x)) or (p in 'BA' and abs(x)>xs-.03),vcorte(zv,1.7)+braco(xs),'calca',.86,zi=.50); c=rosto(g); cabelo(g,c,yt=.05,fr=.005); maos(g); mt=Manto(g,.18,.006,12,cF=.80,cL=.72,ca=.40)
    V=lambda C:~((C[:,1]<.03)&(C[:,2]>zv+1.7*np.abs(C[:,0]))); debrum(g,tunica(g,'negro',.014,x1=.26,cond=V),'metal',.016,.008,lambda P:(P[:,2]>zv-.02)&(np.abs(P[:,0])<.11)&(P[:,1]<-.02)); manga(g,.25,xs,'negro',.022,.012,xs); M=peito(g,.018); risco(g,M,[(0,zv),(.05,zv-.075),(.085,ZC+.07)],.016,'metal')
    c.fio([(s*.0+x,y,z) for s,x,y,z in((0,-.084,-.050,.166),(0,-.050,-.092,.172),(0,0,-.108,.172),(0,.050,-.092,.172),(0,.084,-.050,.166))],.0055,.005,'metal',n=9,perfil=(1,1)); q=c.m((0,-.108,.172)); joia(g,q,(0,-1,.1),.014,CABE,1.1,'gema','metal')
    # faixa, esferas
    faixa(g,ZC+.040,.120,'roxo',.016,.012); [faixa(g,z,.010,'roxo2',.027,.006,inc=i) for z,i in((ZC+.075,.010),(ZC+.035,-.012),(ZC+.005,.012))]; W={'pelvis':.6,'spine_01':.4}
    for z in(ZC+.062,ZC-.022): p=frenteP(g,z,.040); esfera(g,p,.036,(-.25,-.9,.4),lambda u,j,i:'miolo' if u<.10 else 'gema' if u<.45 else 'gema2',7,10,W); anel(g,p,.044,.010,(0,-1,.05),'metal',16,W=W)
    # panos
    mt.pano(150,210,lambda a:.24+.10*abs(Co(rad(a*6))),'negro2',.002,'metal',.018)
    for s in(-1,1): mt.pano(*((20,165) if s>0 else (-165,-20)),lambda a:.24+.22*abs(S(rad((abs(a)-20)*2.48))),'negro',.018,'metal',.022,afina=(20,0) if s>0 else (0,-20),leva=.03)
    M=mt.pano(-13,13,lambda a:.19+.012*(13-a)*.9,'noite',.010,'metal',.012,passo=6.5,h=.005).M(0); [est(g,M,x,z,losango(.007,.010),'astro',.004) for x,z in((-.03,.5),(.02,.47),(-.01,.42),(.03,.40),(-.035,.37),(0,.34),(.03,.52))]
    for s in(-1,1): mt.pano(s*17-7,s*17+7,lambda a:.47+.010*abs(a-s*17),'lilas',.020,'roxo',.014,passo=7,h=.005)
    T=mt.pano(-13,15,lambda a:.40+.010*(a+13),'negro2',.030,'metal',.012,passo=7,h=.006); lua(g,T.M(1),0,.67,.062,'metal',.007,gira=200); risco(g,T.M(1),[(.085*Co(t),.67+.085*S(t)) for t in np.radians(np.linspace(150,400,14))],.006,'metal',.004)
    T=mt.pano(-34,22,lambda a:.90-.24*max(0,(a+34)/40) if a<6 else .66+.014*(a-6),'roxo',.046,'metal',.016,passo=8,h=.007); M=mt.pano(36,78,lambda a:.88-.10*(1-abs(a-57)/21),'roxo',.034,'metal',.014,passo=10,m=3)
    W=mt.w(0,ZC-.12); corrente(g,[mt.p(-14,ZC-.05,.075),mt.p(-7,ZC-.17,.085),mt.p(0,ZC-.20,.088)],'metal',.0055,.026,W); corrente(g,[mt.p(14,ZC-.05,.075),mt.p(7,ZC-.17,.085),mt.p(0,ZC-.20,.088)],'metal',.0055,.026,W); p=mt.p(0,ZC-.265,.092); cristal(g,p,.019,.058,'gema',W); cristal(g,p+A(0,0,.055),.014,.016,'metal',W)
    livro_(g,mt,-62,ZC-.16,.056,.076,.098,.028,capa_='negro2',emb=lambda M:lua(g,M,0,0,.034,'metal',.007,gira=30),tira='negro2')
    colarinho(g,'negro','metal',.155,56,lambda q:.055+.060*q,lambda q:.018*q,lb=.014,y0=.012,rb=.080)
    with caido(g):
        for l in 'lr':
            s=1 if l=='l' else -1; W_=WO(l,.40); o=OMB[l]
            R,W2=ombro(g,l,'negro','metal',lambda a:ZN-.165-.040*(1-abs(a-60)/60),.048,.040,(26,146),lb=.018); ombro(g,l,'negro2','metal',lambda a:ZN-.075-.055*(1-abs(a-60)/60),.072,.055,(12,140),8,4,.018,r0=.09)
            # chifre em meia-lua: negro com fio de ouro por fora
            B_=[o+A(s*.02,-.02,.085),o+A(s*.15,-.03,.035),o+A(s*.245,-.01,.120),o+A(s*.225,.02,.290)]; P,_=curva(np.array(B_),4); n=len(P); u=np.linspace(0,1,n); w=.046*(1-u)**.7+.003; galho(g,P,w,w*.55,'negro2',W_,(0,0,1)); galho(g,P+np.array([A(s*.020*(1-k),0,-.030*(1-k)**.6) for k in u]),w*.35+.003,w*.62+.003,'metal',W_,(0,0,1)); P2=P[2:]-A(s*.04,0,0); espinho(g,o+A(s*.05,-.04,.095),o+A(s*.10,-.03,.235),.022,'negro2',W_,5,o+A(s*.14,-.04,.13),.1)
            b='sol1' if s>0 else 'sol2'; p=A(s*.43,.10,1.50); a_=o+A(s*.215,.0,.045); corrente(g,[a_,(a_+p)/2,p+A(0,0,.055)],'metal',.0055,.026,{'clavicle_'+l:.30,'upperarm_'+l:.20,b:.5}); anel(g,p+A(0,0,.030),.030,.007,(0,1,0),'metal',12,W={b:1.}); echarpe(g,l)
            orbe_negro(g,(s*.315,.05,1.865),.078,{'asa_'+l:1.})
    for l in 'lr':
        M=no_membro(g,l,'braco',.004,(0,-1,.55)); [risco(g,M,[(k*.030,.60+d),(0,.70+d),(k*.004,.76+d)],.011,'tinta',.0015,n=2,perf=(.3,1,.2)) for k in(-1,1) for d in(0,.10)]
        if l=='l': a,b=J['upperarm_l'],J['lowerarm_l']; [volta(g,a+(b-a)*t,(1,0,0),.014,'metal',.008,.006,14,{'upperarm_l':1.}) for t in(.93,.99)]
        cano(g,l,'ante',.22,.97,.016,'negro','metal',.018,abre=.018); M=no_membro(g,l,'ante',.020,(0,-1,.6)); [risco(g,M,[(k*.034,.30),(k*.010,.50),(k*.030,.70),(0,.90)],.009,'metal',n=3) for k in(-1,1)]; e=J['lowerarm_'+l]; s=1 if l=='l' else -1; espinho(g,e+A(s*.06,.05,.0),e+A(-s*.05,.095,-.01),.018,'metal',{'lowerarm_'+l:1.},5,None,.1)
        bota_(g,l,.54,'negro','metal','sola',.014,None,None,LAM[:1],'metal'); joelho(g,l,'negro2','metal',None,.050,.085,off=.024,z=-.060); M=no_membro(g,l,'canela',.018); [risco(g,M,[(k*.055,.20),(0,.32)],.014,'metal') for k in(-1,1)]; risco(g,M,[(0,.36),(0,.86)],.006,'metal')
    return g,dict(BASE,**PELE,negro=(50,48,56),negro2=(38,36,46),calca=(44,42,50),metal=(226,170,58),roxo=(112,48,148),roxo2=(78,30,110),lilas=(178,166,204),noite=(74,28,140),noite2=(54,18,112),astro=(246,226,255),tinta=(126,58,160),gema=(40,90,230),gema2=(20,40,140),miolo=(224,204,255),giro=(150,60,255),giro2=(210,90,255),ciano=(70,200,240),vazio=(8,4,18),vazio2=(24,10,48)),MT,dict(giro=1.,giro2=1.,ciano=1.,miolo=1.,astro=1.,vazio=1.,vazio2=1.,noite=.25,noite2=.25,gema=.3)
def dragao(g,l,W):
    """ombreira cabeca de dragao: focinho para fora e para baixo, olho de joia, espinhos atras"""
    s=1 if l=='l' else -1; o=OMB[l]+A(-s*.02,-.01,.035); f=un(A(s*.80,-.30,-.42)); u=un(A(s*.45,-.05,.88)-f*(A(s*.45,-.05,.88)@f)); n=np.cross(f,u); n=n if n[1]<0 else -n; Q=lambda a,b,c:o+f*a+u*b+n*c
    Q0=Q; Q=lambda a,b,c:Q0(a*1.38+.015,b*1.34,c*1.22)
    S_=[(-.090,.110,-.060,.110),(-.020,.125,-.085,.125),(.060,.105,-.080,.105),(.120,.065,-.065,.075),(.190,.045,-.050,.055),(.240,.010,-.045,.030)]; R=[]
    for a,t,b,w in S_: R.append([Q(a,b+(t-b)*y,w*x) for x,y in((0,1.),(.62,.88),(1.,.50),(.85,.12),(0,0),(-.85,.12),(-1.,.50),(-.62,.88))])
    V,F=grade(R,1); F+= [tuple(range(8)),tuple(range(40,48))]; g.poe(V,vira_(V,F),'metal',W,[(1.1,.96,.84,.7,.7,.84,.96,1.1)[i%8]*(1.04 if (i//8)%2 else .95) for i in range(40)]+[.9,.9])
    espinho(g,Q(.225,.0,0),Q(.262,-.095,0),.026,'metal',W,5,Q(.285,-.03,0),.1)
    for k in(-1,1):
        q=lambda a,b,c:Q(a,b,c*k); M=fixo(q(.045,.045,.118),un(n*k*1.+u*.35+f*.1),u,W); P=[(-.055,.012),(-.01,.034),(.045,.020),(.060,-.012),(.0,-.026)]; P=[(x*(1 if (np.cross(u,n*k)@f)>0 else -1),z) for x,z in P]; est(g,M,0,0,[(x*1.35,z*1.4) for x,z in P],'ouro2',.012); est(g,M2(M,.008),0,0,P,'gema',.020,claro=1.15,escuro=.9)
        espinho(g,q(.10,.085,.085),q(-.02,.150,.105),.022,'ouro2',W,5,q(.05,.14,.10),.15); espinho(g,q(.05,-.045,.105),q(-.055,-.135,.125),.026,'metal',W,5,q(-.01,-.10,.13),.1); espinho(g,q(.14,-.050,.060),q(.10,-.105,.066),.014,'osso',W,4,None,.1); espinho(g,q(-.07,.06,.10),q(-.19,.10,.13),.030,'metal',W,5,None,.1)
    for a,h in((.09,.05),(.03,.075),(-.03,.09),(-.085,.09)): espinho(g,Q(a+.02,.085,0),Q(a-.055,.120+h,0),.026,'metal',W,4,None,.08)
def vaed():
    J=JB; # lado esquerdo do peito nu: pano cruza do ombro direito ao quadril esquerdo
    dv=lambda C:C[:,2]<ZP+.030-1.05*C[:,0]; cz=[((0,0,ZP+.030),(1.05,0,1),lambda C:np.abs(C[:,0])<.24)]; g=nasce(lambda x,y,z,p:p in 'TB' and not (z<ZP+.030-1.05*x) and x>-.16 or (p=='B' and x>0),cz,'couro2',.34); c=rosto(g,1); cabelo(g,c,yt=.05); mao(g,'l','aberta','pele'); mao(g,'r','aberta','couro2'); mt=Manto(g,.135,.008,12)
    R=g.casca(lambda C:(C[:,2]>ZC-.004)&(C[:,0]>-.27)&(C[:,0]<.24)&dv(C)|(C[:,2]>1.35)&(C[:,0]<-.10)&(C[:,0]>-.27)&(C[:,2]<1.6),.014,'indigo'); debrum(g,R,'metal',.016,.007,lambda P:(np.abs(P[:,2]-(ZP+.030-1.05*P[:,0]))<.035)&(P[:,0]>-.17)); manga(g,.25,.44,'indigo',.026,.016,.42,sg=(-1,)); manga(g,.40,J['hand_l'][0]-.02,'vinho',.012,.010,.50,sg=(-1,),dobra=.003); g.casca(lambda C:(C[:,0]>J['lowerarm_l'][0]-.06)&(C[:,0]<J['hand_l'][0]-.01)&(C[:,2]>1.35),.010,'vinho')
    M=peito(g,.016); risco(g,M,[(-.085,ZP+.07),(-.045,ZP-.05),(-.115,ZP-.05),(-.085,ZP+.07)],.007,'metal'); risco(g,M,[(-.10,ZP+.02),(-.02,ZP-.09)],.007,'metal'); [risco(g,no_membro(g,'r','braco',.030,(0,-1,.5)),[(x,.42),(x+.02,.66)],.008,'metal') for x in(-.03,.0,.03)]
    for k in range(3): risco(g,no_peito(g,0,0,.004),[(.155+.012*k,ZP+.10-.030*k),(.120+.012*k,ZP+.065-.030*k),(.145+.012*k,ZP+.035-.030*k)],.011,'tinta',.0015,n=2,perf=(.2,1,.2))
    M=no_membro(g,'l','braco',.004,(0,-1,.6)); [risco(g,M,[(k*.035,.40+d),(0,.52+d),(k*.02,.62+d)],.011,'tinta',.0015,n=2,perf=(.2,1,.2)) for k in(-1,1) for d in(0,.14)]
    # colar
    colar(g,(0,.006,ZN-.006),(0,-.40,1),.034,'metal',.016,.022,18,{'spine_03':.7,'neck_01':.3},None,.088); q=A(0,-.118,ZN-.085); M=fixo(q,(0,-1,.3),(0,0,1),{'spine_03':1.}); borda(g,M,[(-.040,.030),(.040,.030),(.030,-.025),(0,-.060),(-.030,-.025)],'metal','ouro2',.008); joia(g,q+A(0,-.012,.004),(0,-1,.3),.022,{'spine_03':1.},1.,'gema','ouro2',8)
    # manto: saia vinho, sobretudo indigo com chamas douradas
    mt.pano(0,360,.195,'vinho',.0,'metal',.030,m=8); 
    for a in range(-150,181,30): M=mt.pano(a-15,a+15,.20,'vinho',.005,None,m=8).M(a); chapa(g,M,[(-.075,.215),(.075,.215),(.045,.245),(.050,.300),(.015,.255),(-.010,.330),(-.030,.250),(-.060,.280)],'metal',.008)
    for s in(-1,1):
        P=mt.pano(*((16,178) if s>0 else (-178,-16)),lambda a:.56+.10*S(rad(abs(a)*4)),'indigo',.016,'metal',.022,afina=(6,0) if s>0 else (0,-6))
        for a in(44,92,140): M=P.M(s*a); risco(g,M,[(-s*.08,.64),(-s*.02,.68),(s*.035,.80),(s*.075,.86)],.018,'metal',n=3,perf=(.3,1,1,.15)); risco(g,M,[(-s*.02,.68),(s*.03,.66),(s*.055,.71)],.014,'metal',n=3,perf=(1,.9,.15)); risco(g,M,[(-s*.07,.78),(-s*.02,.84),(-s*.03,.92)],.014,'metal',n=3,perf=(1,.9,.15))
        for k,(z0,ls) in enumerate(((ZC-.155,.150),(ZC-.095,.140),(ZC-.040,.130))):
            for i in range(8): a=s*(24+k%2*9+i*19); p=mt.p(a,z0,.032+.008*k); d=mt.p(a,z0-.12,.040+.008*k)-p; folha(g,p,d,A(S(rad(a)),-Co(rad(a)),.25),ls*1.08,.066,'metal' if (i+k)%2 else 'ouro2',mt.w(a,z0-.05),-.02)
    P=mt.pano(-20,20,.215,'vinho',.010,None,passo=5,m=9); M=P.M(0)
    C_=[(.036,1.03),(.046,.74),(.032,.58),(.060,.50),(.064,.44),(.094,.385),(.036,.29),(0,.20)]; C_=C_+[(-x,z) for x,z in C_[-2::-1]]; chapa(g,M,C_,'creme',.020,passo=.06); M=M2(M,.020); risco(g,M,C_,.020,'metal',.009,fecha=1)
    for s in(-1,1): risco(g,M,[(s*.060,.50),(s*.030,.46),(s*.040,.40),(s*.015,.37)],.012,'metal',n=2,perf=(1,1,.3))
    gema(g,M2(M,.010),0,.545,.016,.055); gema(g,M2(M,.010),0,.335,.018,.055); risco(g,M2(M,.010),[(0,.48),(0,.40)],.014,'metal')
    faixa(g,ZC+.055,.040,'prata',.018); faixa(g,ZC+.012,.050,'metal',.022,.012); faixa(g,ZC+.012,.018,'ouro2',.036,.008); q=fixo(frenteP(g,ZC+.015,.050),(0,-1,0),(0,0,1),{'pelvis':.7,'spine_01':.3}); borda(g,q,[(0,.085),(.045,.060),(.085,.085),(.062,.0),(.040,-.045),(0,-.105),(-.040,-.045),(-.062,0),(-.085,.085),(-.045,.060)],'metal','ouro2',.010,.014); est(g,M2(q,.018),0,-.002,[(0,.040),(.034,.046),(.040,.010),(.022,-.026),(0,-.040),(-.022,-.026),(-.040,.010),(-.034,.046)],'gema',.024)
    livro_(g,mt,-64,ZC-.165,.075,.070,.088,.026,emb=lambda M:est(g,M,0,0,losango(.026,.036),'livro2',.004))
    with caido(g): dragao(g,'r',WO('r',.45))
    a,b=J['upperarm_l'],J['lowerarm_l']; [volta(g,a+(b-a)*t,(1,0,0),w,cl,.010,.008,14,{'upperarm_l':1.}) for t,w,cl in((.80,.050,'metal'),(.80,.016,'ouro2'))]
    for l in 'lr':
        s=1 if l=='l' else -1; cano(g,l,'ante',.16,.92,.016,'couro2','metal',.030,abre=.022); M=no_membro(g,l,'ante',.022,(0,-1,.7)); borda(g,M,[(0,.10),(.034,.26),(.024,.52),(0,.72),(-.024,.52),(-.034,.26)],'metal','ouro2',.008); est(g,M2(M,.010),0,.38,[(a,b*3) for a,b in losango(.020,.050)],'gema',.016); e=J['lowerarm_'+l]; [espinho(g,e+A(s*.05,.03*k,.060),e+A(-s*.055,.05*k,.095),.018,'metal',{'lowerarm_'+l:1.},4,None,.1) for k in(-1,1)]
        if l=='r':
            k=RACA['mao']; h=J['hand_r']
            for y in(-.040,-.013,.013,.039): espinho(g,h+A(-.140*k,y*k*1.10,.004*k),h+A(-.215*k,y*k*1.3,-.016*k),.013*k,'metal',{'hand_r':1.},5,None,.15)
        else: V,F=tubo([J['hand_l']+A(x*RACA['mao'],0,-.003) for x in(-.010,.03,.070)],[.040*1.16,.046*1.16,.046*1.16],8); V=(V-J['hand_l'])*A(1,1,.62)+J['hand_l']; g.poe(V,F,'couro2',{'hand_l':1.},[1.05 if i%2 else .92 for i in range(len(F))])
        bota_(g,l,.33,'couro2','metal','sola',.014,None,None,LAM[:1],'couro')
    orbe(g); return g,dict(BASE,**PELE,indigo=(54,42,84),vinho=(118,22,48),creme=(236,226,206),prata=(206,206,214),metal=(244,178,48),ouro2=(200,134,34),couro=(112,66,46),couro2=(78,50,48),livro=(130,76,44),livro2=(186,112,60),tinta=(66,82,140),gema=(30,196,240),osso=(246,236,206),vidro=(176,128,216),vidro2=(138,98,190),giro=(214,124,255),miolo=(250,226,255),lustro=(255,255,255)),dict(MT,ouro2=.7),dict(ORB,gema=.55)
def sol(g,M,x,z,r,cl='metal',m=8,h=.008): est(g,M,x,z,pontas(m,r,r*.34,90,r*.66),cl,h)
def pena_(g,p,d,n,l,w,W,k=0,arco=.12): folha(g,p,d,n,l,w,'metal' if k%2 else 'ouro2',W,arco)
def vaeh():
    J=JB; g=nasce(calca='indigo',zs=.86,zi=.46); c=rosto(g); cabelo(g,c,'curto'); maos(g); mt=Manto(g,.20,.006,12,cF=.80,cL=.72,ca=.40)
    tunica(g,'rubro',.012); manga(g,.235,J['hand_l'][0]-.03,'indigo',.014,.010,.49,dobra=.003)
    M=peito(g,.014)
    for s in(-1,1): borda(g,M,[(s*.075,ZC+.045),(s*.065,ZP-.10),(s*.105,ZP-.04),(s*.165,ZP-.03),(s*.165,ZC+.045)],'indigo','metal',.012); risco(g,M,[(s*.012,ZP-.13),(s*.055,ZP-.02),(s*.095,ZP+.06),(s*.14,ZP+.09)],.012,'metal',n=2)
    colarinho(g,'rubro','metal',.100,18,.012,.010,lb=.013); q=fixo((0,-.118,ZN-.040),(0,-1,.35),(0,0,1),{'spine_03':.9,'neck_01':.1}); sol(g,q,0,0,.085,h=.010); gema(g,M2(q,.010),0,0,.018,.024,'verde','metal',.022); gema(g,M,0,ZC+.115,.016,.024)
    mt.pano(100,260,lambda a:.25+.05*abs(Co(rad(a*4.5))),'indigo',.0,'metal',.020)
    duas=lambda u,a:'rubro'
    for s in(-1,1):
        P=mt.pano(*((18,150) if s>0 else (-150,-18)),lambda a:.24+.20*abs(abs(a)-62)/70,duas,.018,'metal',.032,afina=(36,0) if s>0 else (0,-36),leva=.04); M=P.M(s*72); sol(g,M,0,.46,.095); gema(g,M2(M,.008),0,.46,.017,.030); [risco(g,M,[(k*.10,.36),(k*.06,.345),(0,.34)],.008,'metal',n=2) for k in(-1,1)]
        mt.pano(s*28-10,s*28+10,lambda a:.70-.10*(a*s-18)/20,'indigo',.030,'metal',.016,passo=7,h=.006); mt.pano(s*34-14,s*34+14,lambda a:.82-.10*(a*s-20)/28,'rubro',.040,'metal',.016,passo=9,h=.006)
    mt.pano(158,202,lambda a:.30+.004*abs(a-180),'rubro',.018,'metal',.026,passo=11); M=mt.pano(160,200,.6,'rubro',.010,None,m=5).M(180); sol(g,M2(M,.012),0,.70,.080); gema(g,M2(M,.02),0,.70,.015,.026)
    T=mt.pano(-17,17,lambda a:.33+.0075*abs(a),'rubro',.050,'metal',.030,passo=8.5,h=.009); M=T.M(0); sol(g,M,0,.56,.095); gema(g,M2(M,.008),0,.56,.018,.032); [risco(g,M,[(s*.075,.50),(s*.07,.45),(0,.40)],.008,'metal',n=2) for s in(-1,1)]
    faixa(g,ZC+.040,.036,'rubro2',.018); faixa(g,ZC+.060,.010,'metal',.026); faixa(g,ZC+.020,.010,'metal',.026); faixa(g,ZC-.012,.030,'rubro2',.028,inc=.020); faixa(g,ZC-.012,.010,'metal',.040,inc=.020); gema(g,fixo(frenteP(g,ZC+.018,.080),(0,-1,0),(0,0,1),{'pelvis':.7,'spine_01':.3}),0,0,.026,.042,h=.028)
    for a,ls,cl in((-24,.20,'gema'),(-14,.26,'metal')): W=mt.w(a,ZC-.15); p,q=mt.p(a,ZC-.02,.055),mt.p(a,ZC-ls,.072); V,F=tubo([p,(p+q)/2,q],.006,5); g.poe(V,vira_(V,F),'metal',W); cristal(g,q-A(0,0,.02),.016,.030,cl,W); cristal(g,p*.45+q*.55,.011,.016,'verde' if cl=='gema' else 'metal',W)
    with caido(g):
        for l in 'lr':
            s=1 if l=='l' else -1; q=domo(l,(.140,.150,.116)); W=WO(l,.45); ombro(g,l,'ouro2',None,lambda a:ZN-.13,.036,.01,(38,142))
            for k,(f,ls,T_) in enumerate(((98,.15,(-92,-64,-34,0,34,64,92)),(78,.20,(-104,-76,-46,-14,18,50,82)),(56,.24,(-112,-82,-50,-18,16,50,84)),(36,.27,(-120,-80,-40,0,40,80)),(16,.28,(-110,-50,10,70)))):
                for i,t in enumerate(T_): p,n=q(f,t); pena_(g,p+n*(.008+.004*k),un(A(s*(.62+.38*Co(rad(t))),S(rad(t))*.42+.06,-.50+.165*k)),un(n+A(0,0,.25)),ls*(1-.0010*abs(t-8)),.046,W,i+k,-.08)
            p=A(s*.150,-.128,ZN-.045); gema(g,fixo(p,(s*.3,-1,.3),(0,0,1),{'spine_03':.5,'clavicle_'+l:.5}),0,0,.016,.024)
    for l in 'lr':
        s=1 if l=='l' else -1; cano(g,l,'ante',.20,.94,.014,'ouro2','metal',.018,abre=.012); a,b=J['lowerarm_'+l],J['hand_'+l]; W={'lowerarm_'+l:1.}
        for k,t0 in enumerate((.86,.66,.46,.30)):
            for i in range(6): t=TAU*(i+.5*(k%2))/6; n=A(0,Co(t),S(t)); p=g.c.raio(a+(b-a)*t0,n,.018,mx=.2)[0]; pena_(g,p,un(A(-s,0,0)+n*.28),n,.115,.030,W,i+k,-.10)
        M=no_membro(g,l,'ante',.034,(0,-1,.6)); gema(g,M,0,.42,.016,.075); gema(g,M,0,.78,.012,.055); volta(g,a+(b-a)*.97,(1,0,0),.026,'negro',.008,.012,12,W); a2,b2=J['upperarm_'+l],J['lowerarm_'+l]; volta(g,a2+(b2-a2)*.72,(1,0,0),.018,'metal',.008,.018,14,{'upperarm_'+l:1.})
        bota_(g,l,.50,'ouro2','metal','sola',.012,None,None,LAM[:1],'ouro2'); a,b=J['calf_'+l],J['foot_'+l]; W={'calf_'+l:1.}
        for k,t0 in enumerate((.86,.66,.46,.28)):
            for i in range(7): t=TAU*(i+.5*(k%2))/7; n=A(Co(t),S(t),0); p=g.c.raio(a+(b-a)*t0,n,.014,mx=.2)[0]; pena_(g,p,un(A(0,0,1)+n*.24),n,.120,.034,W,i+k,-.10)
        joelho(g,l,'metal','ouro2','gema',.050,.085,off=.030,z=-.030)
    # livro preso no cinto, como nas outras roupas
    livro_(g,mt,-62,ZC-.165,.070,.076,.098,.028,capa_='rubro',tira='rubro2',emb=lambda M:(sol(g,M,0,0,.060,h=.006),gema(g,M2(M,.005),0,0,.016,.026)))
    armilar(g); return g,dict(BASE,**{**PELE,'cabelo':(254,224,132)},rubro=(168,24,38),rubro2=(122,18,32),indigo=(50,48,92),metal=(250,192,62),ouro2=(214,148,44),negro=(46,40,48),gema=(226,34,40),verde=(36,190,90),solar=(255,206,70),solar2=(255,236,160)),dict(MT,ouro2=.75),dict(solar=.9,solar2=1.,gema=.3,verde=.3)
def armilar(g,r=.150):
    """sol dentro de aneis, flutuando um palmo acima da mao"""
    c=A(0,0,r+.045); esfera(g,c,.036,OLHAR,lambda u,j,i:'solar2' if u<.4 else 'solar',6,8)
    D=[A(a,b,d) for a in(-1,0,1) for b in(-1,0,1) for d in(-1,0,1) if (a,b,d)!=(0,0,0) and abs(a)+abs(b)+abs(d)<3]
    for d in D: l=.115 if np.abs(d).sum()==1 else .080; espinho(g,c+un(d)*.02,c+un(d)*l,.022,'solar' if np.abs(d).sum()==1 else 'solar2',AL,4,None,.04)
    for e in((0,0,1),(.25,-.95,.2),(.9,.2,.35)): anel(g,c,r,.0085,e,'metal',22)
    for d,cl in(((0,0,1),'verde'),((0,0,-1),'gema'),((1,0,0),'verde'),((-1,0,0),'verde')): cristal(g,c+A(*d)*r*(1.+.16*(d[2]!=0)),.018,.032,cl)
SKINS=dict(vae0=vae0,vae=vae,vaer=vaer,vaen=vaen,vaee=vaee,vaez=vaez,vaed=vaed,vaeh=vaeh)
