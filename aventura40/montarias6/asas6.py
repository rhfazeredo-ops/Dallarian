"""ASAS que voam: pena (ave) e couro (morcego). Tres ossos (braco, antebraco, mao) num plano que inclina; as penas nascem na linha dos ossos
e abrem ou fecham em leque. A malha e sempre a mesma; so os pontos sao refeitos em cada quadro (p.vivos).
par = dict(O raiz, a1 a2 a3 elevacao de cada osso, tw torcao, fe 0 aberta..1 fechada, sw vai para tras, arc ponta curva, k tamanho)"""
from bichoa6 import *
mx_=lambda a,b,t:a+(b-a)*t
class Folhas:
    """monte de penas com a mesma malha: junta as faces uma vez; pontos() refaz as posicoes"""
    ST={'g':((0,.45),(.30,1.),(.70,.98),(.90,.62)),'c':((0,.60),(.45,1.),(.80,.80)),'q':((0,.30),(.35,.85),(.72,1.),(.92,.70))}
    def __init__(s,p): s.p=p; s.F=[]; s.C=[]; s.T=[]; s.n=0; s.K=[]
    def nova(s,tipo,cs,tom=1.):
        st=s.ST[tipo]; K=[]; 
        for t,k in st: K+=[(t,-k,-.5*k,0),(t,-.10*k,.5,0),(t,k,-.5*k,0),(t,0,-.55*k,0)]
        K.append((1.,0,0,0)); m=len(st); cs=cs if len(cs)==m else [cs[0]]*(m-len(cs))+list(cs)
        for i in range(m-1):
            for j in range(4): s.F.append(tuple(s.n+q for q in(i*4+j,i*4+(j+1)%4,i*4+4+(j+1)%4,i*4+4+j))); s.C.append(cs[i]); s.T.append(tom*(1.05,.95,.84,.84)[j])
        for j in range(4): s.F.append((s.n+(m-1)*4+j,s.n+(m-1)*4+(j+1)%4,s.n+m*4)); s.C.append(cs[-1]); s.T.append(tom*(1.05,.95,.84,.84)[j])
        s.K.append(np.array(K,float)); s.n+=len(K)
    def pontos(s,L):
        """L[i] = (raiz, direcao, normal, comprimento, meia largura, grossura, arco)"""
        o=[]
        for K,(q,d,n,l,w,h,arc) in zip(s.K,L): d=un(d); n=un(n-d*(n@d)); sd=np.cross(d,n); t=K[:,:1]; o.append(q+d*l*t+sd*w*K[:,1:2]+n*(h*K[:,2:3]+arc*l*t*t))
        return np.vstack(o)
    def poe(s,fn,W=None):
        V=s.pontos(fn(None,0,None)); f=s.F[0]; F=s.F     # face 0 olha para a normal
        q=V[list(f)]; L=fn(None,0,None)[0]
        if np.dot(np.cross(q[1]-q[0],q[2]-q[0]),L[2])<0: F=[x[::-1] for x in F]
        a,b=s.p.poe(V,F,s.C,W or {'peito':1.},s.T); s.p.vivos.append((a,b,lambda B,f,mo:s.pontos(fn(B,f,mo))))
class Asa:
    """quadro da asa num instante"""
    AB=dict(b1=32,b2=-26,b3=12); FE=dict(b1=78,b2=-80,b3=84); L=(.30,.44,.30)
    def __init__(s,sg,O,q,L=None,AB=None,FE=None):
        s.s=sg; s.q=q; k=q.get('k',1.); L1,L2,L3=[x*k for x in(L or s.L)]; ab=AB or s.AB; fe=FE or s.FE; e=q['fe']; s.fe=e; s.a=(q['a1'],q['a2'],q['a3']); sw=q.get('sw',0); s.sw=sw; s.tw=q['tw']; b=[mx_(ab[x],fe[x],e)+sw for x in('b1','b2','b3')]; s.b=b
        s.O=np.asarray(O,float); s.E=s.O+s.d(s.a[0],b[0])*L1; s.W=s.E+s.d(s.a[1],b[1])*L2; s.T=s.W+s.d(s.a[2],b[2])*L3
    def eixo(s,a): u=A(s.s*Co(rad(a)),0,S(rad(a))); n=A(-s.s*S(rad(a)),0,Co(rad(a))); t=rad(s.tw); v=A(0,Co(t),0)+n*S(t); return u,v,un(np.cross(u,v)*s.s)
    def d(s,a,b): u,v,_=s.eixo(a); return u*Co(rad(b))+v*S(rad(b))
    def linha(s,x):
        """x 0..3 ao longo dos ossos -> ponto, elevacao suavizada, normal"""
        P=(s.O,s.E,s.W,s.T); i=min(int(x),2); h=x-i; q=P[i]*(1-h)+P[i+1]*h; a=np.interp(x,(0,.75,1.25,1.8,2.2,3),(s.a[0],s.a[0],s.a[1],s.a[1],s.a[2],s.a[2])); return q,a,s.eixo(a)[2]
def asa_pena(p,sg,raiz,par,cor,W=None,L=None,np_=10,ns_=9,tam=1.,AB=None,FE=None,raio=(.058,.050,.044,.034,.012),lp=None,fechab=None):
    """cor: prim, prim2 (ponta), sec, sec2, cob (coberteiras grandes), cob2, peq (pequenas), baixo, braco. raiz(B)->O, par(f,mo)->dict"""
    G_=Folhas(p); lp=lp or (.50,.54,.59,.63,.66,.675,.665,.63,.57,.47); fb=fechab or (96,84)
    for k in range(np_): G_.nova('q',[cor['prim'],cor['prim'],cor['prim'],cor['prim2']],(1.,.93)[k%2])
    for k in range(ns_): G_.nova('g',[cor['sec'],cor['sec'],cor['sec'],cor['sec2']],(1.,.94)[k%2])
    for k in range(4): G_.nova('g',[cor['sec'],cor['sec'],cor['sec'],cor['sec2']],(1.,.94)[k%2])
    G1=[(x,1) for x in np.linspace(.12,2.92,17)]; G2=[(x,1) for x in np.linspace(.05,2.75,16)]; G3=[(x,1) for x in np.linspace(.0,2.45,14)]
    for x,_ in G1: G_.nova('c',[cor['cob'],cor['cob'],cor['cob2']],(1.,.93)[int(x*7)%2])
    for x,_ in G2: G_.nova('c',[cor['med'],cor['med'],cor['med2']],(.97,1.04)[int(x*7)%2])
    for x,_ in G3: G_.nova('c',[cor['peq'],cor['peq'],cor['peq']],(1.,.92)[int(x*8)%2])
    for x,_ in G1: G_.nova('c',[cor['baixo'],cor['baixo'],cor['baixo2']],(.96,.90)[int(x*7)%2])
    for x,_ in G3: G_.nova('c',[cor['baixo2']]*3,(.96,.90)[int(x*8)%2])
    for _ in range(2): G_.nova('c',[cor['prim']]*3)
    def ang(x,A_):   # angulo da pena que nasce em x, no plano da asa
        ab=np.interp(x,(0,1,2,2.12,3),(98,90,78,72,7)); fe=np.interp(x,(0,1,2,3),(92,92,92,88)) if not fechab else np.interp(x,(0,2,3),(fechab[0],fechab[0],fechab[1])); return mx_(ab,fe,A_.fe)+A_.sw*.6
    def fn(B,f,mo):
        q=par(f,mo); X=Asa(sg,raiz(B),q,L,AB,FE); kt=q.get('k',1.)*tam; o=[]; arc=q['arc']; f_=X.fe
        def pena(x,l,w,up,rec=0.,arcs=1.,rol=7.,da=0.,h=.010):
            P,a,n=X.linha(x); d=X.d(a,ang(x,X)+da); v=X.eixo(a)[1]; nn=n if up>=0 else -n; n2=un(nn+np.cross(d,nn)*S(rad(rol))*sg*(1 if up>=0 else -1)); ar=(arc*arcs) if up>=0 else -arc*arcs; o.append((P+n*up-v*rec,d,n2,l*kt,w*kt,h*kt,ar))
        for k in range(np_): x=2.04+.96*k/(np_-1); pena(x,lp[k],.050,.002-.004*k/np_,arcs=1.2)
        for k in range(ns_): x=1.0+1.0*(k+.3)/ns_; pena(x,.45+.02*(k/ns_),.062,.004)
        for k in range(4): x=.18+.80*k/4; pena(x,.36+.02*k,.066,.006)
        for i,(x,_) in enumerate(G1): pena(x,mx_(.27,.31,sm(x-1.6))*(1-.25*sm((x-2.5)/.5)),.050,.016,.012,.4)
        for i,(x,_) in enumerate(G2): pena(x,.175*(1-.2*sm((x-2.3)/.5)),.044,.027,.024,.2)
        for i,(x,_) in enumerate(G3): pena(x,.105,.036,.036,.032,0.)
        for i,(x,_) in enumerate(G1): pena(x,.25*(1-.25*sm((x-2.5)/.5)),.050,-.014,.010,.4)
        for i,(x,_) in enumerate(G3): pena(x,.13,.040,-.026,.026,0.)
        for j in(0,1): P,a,n=X.linha(2.06+.05*j); d=X.d(a,mx_(-4+16*j,82,f_)); o.append((P+n*.022-X.eixo(a)[1]*.02,d,n,.17*kt,.026*kt,.008,0.))
        return o
    G_.poe(fn,W); braco_(p,sg,raiz,par,cor['braco'],raio,L,AB,FE,W); return G_
def braco_(p,sg,raiz,par,cl,raio,L,AB,FE,W=None,n=6):
    XS=(0,.5,1.,1.5,2.,3.)
    def fn(B,f,mo):
        q=par(f,mo); X=Asa(sg,raiz(B),q,L,AB,FE); P=[X.linha(x) for x in XS]; R=[]
        for i,(o,a,nn) in enumerate(P): d=un(P[min(i+1,len(P)-1)][0]-P[max(i-1,0)][0]); nn=un(nn-d*(nn@d)); sd=np.cross(d,nn); r=np.interp(XS[i],(0,.5,1,2,3),raio)*q.get('k',1.); R.append([o+sd*Co(g)*r+nn*S(g)*r*.72 for g in(TAU*j/n for j in range(n))])
        return np.array(R).reshape(-1,3)
    V=fn(None,0,None); m=len(XS); F=[(i*n+j,i*n+(j+1)%n,(i+1)*n+(j+1)%n,(i+1)*n+j) for i in range(m-1) for j in range(n)]+[tuple(range((m-1)*n,m*n))]; c=V[:2*n].mean(0); f=F[1]
    if np.dot(np.cross(V[f[1]]-V[f[0]],V[f[2]]-V[f[0]]),V[list(f)].mean(0)-c)<0: F=[x[::-1] for x in F]
    a,b=p.poe(V,F,cl,W or {'peito':1.},[1.04 if i%2 else .94 for i in range(len(F))]); p.vivos.append((a,b,fn))
def asa_couro(p,sg,raiz,quadril,par,cor,W=None,L=None,AB=None,FE=None,LD=(.80,.83,.76,.62),AD=(-14,22,52,84),FD=(80,85,90,95),raio=(.056,.044,.034,.027,.020)):
    """cor: osso, pele, pele2 (borda e raiz), garra. quadril(B) = ponto do corpo onde a pele termina"""
    nc=3; ST=(0,.30,.62,.88,1.); FI=(0,.34,.67,1.)
    def fn(B,f,mo):
        q=par(f,mo); X=Asa(sg,raiz(B),q,L,AB,FE); H=quadril(B); kt=q.get('k',1.); e=X.fe; ot=[]; D=[]; ba=q.get('bal',0.)
        for i in range(4):      # dedos: levemente arqueados
            aa=X.a[2] if i<2 else mx_(X.a[2],X.a[1],(i-1)*.33); an=mx_(AD[i],FD[i],e)+X.sw*.6; d=X.d(aa,an); n=X.eixo(aa)[2]; l=LD[i]*kt; D.append((d,n,l)); 
        P=[X.W+d*l*t+n*(.10*t*(1-t)*l*(1-e)+q['arc']*l*t*t) for d,n,l in D for t in FI]; P=np.array(P).reshape(4,4,3); R=[]
        for i in range(4):
            d,n,l=D[i]; sd=np.cross(d,n)
            for j,r in enumerate((.020,.0145,.0115,.004)): R+=[P[i,j]+(sd*Co(g)+n*S(g))*r*kt for g in(TAU*k/5 for k in range(5))]
            R.append(P[i,3]+d*.05*kt-n*.012)
        o=[np.array(R)]; n1=X.eixo(X.a[0])[2]; n2=X.eixo(X.a[1])[2]; lin=lambda i,t:np.array([np.interp(t,FI,P[i,:,c]) for c in range(3)])
        for i in range(4):      # panos entre os dedos e do dedo ao corpo
            for c in range(nc+1):
                h=c/nc; sc=1-(.24 if i<3 else .20)*S(math.pi*h)
                for t in ST:
                    tt=t*sc; A0=lin(i,tt); B0=lin(i+1,tt) if i<3 else X.E+(H-X.E)*tt; n=un(D[i][1]*(1-h)+(D[i+1][1] if i<3 else n1)*h); o.append((A0*(1-h)+B0*h+n*(ba*S(math.pi*h)*S(math.pi*min(1,tt*.8+.1))*(1-e)-(.045*e*S(math.pi*h)*t if i<3 else 0)))[None])
        for c in range(nc+1): h=c/nc; q0=X.E*(1-h)+X.O*h; [o.append((q0+(H-q0)*t*(1-.10*S(math.pi*h)))[None]) for t in ST]
        m1=(X.W+X.O)/2; m1=m1+(X.E-m1)*.28      # pele da frente, entre o ombro e o punho
        o.append(np.array([X.O,X.O*.55+m1*.45+n1*.004,m1,X.W*.55+m1*.45+n1*.004,X.W,X.O*.5+X.E*.5,X.E,X.E*.5+X.W*.5]))
        d=X.d(X.a[2],mx_(-62,20,e)); n=X.eixo(X.a[2])[2]; sd=np.cross(d,n); o.append(np.array([X.W+(sd*Co(g)+n*S(g))*.020*kt for g in(0,TAU/3,2*TAU/3)]+[X.W+d*.12*kt-n*.02])); return np.vstack(o)
    V=fn(None,0,None); F=[]; C=[]; T=[]; k=0
    for i in range(4):
        for j in range(3):
            for g in range(5): F.append((k+j*5+g,k+j*5+(g+1)%5,k+j*5+5+(g+1)%5,k+j*5+5+g)); C.append(cor['osso']); T.append(1.05 if g%2 else .92)
        F+=[(k+15+g,k+15+(g+1)%5,k+20) for g in range(5)]; C+=[cor['garra']]*5; T+=[1.]*5; k+=21
    nt=len(ST)
    for i in range(5):
        for c in range(nc):
            for t in range(nt-1): F.append((k+c*nt+t,k+c*nt+t+1,k+c*nt+nt+t+1,k+c*nt+nt+t)); C.append(cor['pele2'] if t==nt-2 or (t==0 and i<3) else cor['pele']); T.append((1.06,.90,1.0)[c]*(1.02 if t%2 else .98))
        k+=(nc+1)*nt
    F+=[(k,k+1,k+5),(k+1,k+2,k+6,k+5),(k+2,k+3,k+7,k+6),(k+3,k+4,k+7)]; C+=[cor['pele']]*4; T+=[1.,.92,1.02,.95]; k+=8; F+=[(k,k+1,k+3),(k+1,k+2,k+3),(k+2,k,k+3)]; C+=[cor['garra']]*3; T+=[1.]*3
    a,b=p.poe(V,F,C,W or {'peito':1.},T); p.vivos.append((a,b,fn)); braco_(p,sg,raiz,par,cor['osso'],raio,L,AB,FE,W)
# ---------------------------------------------------------------- a batida
BATE=[(.06,-20,-26,-24,.04,3,-9,.07,.03),(.20,2,-12,-44,.40,-13,2,-.05,-.03),(.33,27,13,-26,.48,-15,8,-.07,-.05),(.46,46,42,20,.22,-5,8,-.02,-.02),(.56,50,53,50,.0,4,5,.05,.03),(.68,37,44,54,.0,11,0,.13,.08),(.80,14,21,35,.0,12,-4,.15,.09),(.92,-7,-6,6,.0,8,-8,.12,.07)]
def batida(f,k=1.): v=per(BATE,f%1.); return dict(a1=float(v[0]),a2=float(v[1]),a3=float(v[2]),fe=float(v[3]),tw=float(v[4]),sw=float(v[5]),arc=float(v[6]),bal=float(v[7]),k=k)
def asa_fechada(p,s,cor,osso='peito',top=.700,alt=.235,y0=-.300,comp=1.,sobe=.0,off=.020,yq=.34,tras=1.,abre=0.,W=None):
    """asa de ave recolhida: escudo de coberteiras no ombro, secundarias por cima, primarias compridas em leque cruzando para tras"""
    G_=Folhas(p); L=[]; c=p.c
    def xb(y,z,o): y=min(y,yq); r=max(c.raio((0,y,z_),(s,0,0),0,mx=.5)[0][0]*s for z_ in(z,z-.03)); return A(s*(r+o),y,z)
    def linha(n,yr,yc,zt,zb,l,lt,zf,w,cam,cls,tipo,cone=0.,j=0):
        """n penas: raiz em y=yr (+yc na curva da frente), de zt a zb; pontas sobem ou descem para zf(v)"""
        for i in range(n):
            v=i/max(n-1,1); yy=yr+yc*(2*v-1)**2; z=zt+(zb-zt)*v; le=(l+(lt-l)*v)*comp; a=xb(yy,z,off+cam); zp=zf(v); b=A(0,yy+le,zp); xb_=xb(yy+le*tras,min(z,zp),off+cam+.004); b=A(xb_[0]+s*abre*le,yy+le,zp); G_.nova(tipo,cls[(i+j)%len(cls)],(1.,.93)[i%2]); L.append((a,un(b-a),float(np.linalg.norm(b-a)),w,cam,v))
    t,h=top,alt
    linha(8,y0+.300,.015,t-.32*h,t-.80*h,.66,.44,lambda v:t-.10*h-1.0*h*v+sobe,.038,.000,cor['prim'],'q')
    linha(9,y0+.200,.020,t-.02*h,t-.88*h,.52,.36,lambda v:t-.06*h-.92*h*v+sobe*.7,.042,.010,cor['sec'],'g')
    linha(9,y0+.130,.030,t+.00*h,t-.93*h,.30,.24,lambda v:t-.02*h-.98*h*v+sobe*.3,.038,.034,cor['cob'],'c')
    linha(8,y0+.075,.030,t+.01*h,t-.96*h,.20,.17,lambda v:t+.0*h-1.0*h*v,.037,.050,cor['med'],'c',j=1)
    linha(7,y0+.030,.030,t+.00*h,t-.96*h,.135,.12,lambda v:t-.01*h-.99*h*v,.036,.060,cor['peq'],'c')
    linha(6,y0-.005,.030,t-.05*h,t-.88*h,.105,.10,lambda v:t-.07*h-.86*h*v,.034,.062,cor['peq'],'c',j=1)
    def fn(B,f,mo):
        M=B[osso] if B else np.eye(4); w=TAU*f; g_=0 if mo in(None,'para') else 1; o=[]; pv=A(0,y0,0); ro=rad(s*((2.5+2.5*S(2*w-1.)) if g_ else .6*S(w))); co,si=Co(ro),S(ro)
        if B is not None and hasattr(p,'nm'):    # a coxa passa por baixo: a asa inteira abre no ombro, nunca fura
            from scipy.spatial import cKDTree
            if not hasattr(p,'_px'): p._px=np.where(p.M[:p.nm,[j for j,k in enumerate(p.ossos) if k[:-1] in('coxa','gaskin','umero')]].sum(1)>.25)[0]
            C=p.agora[p._px]; C=C[C[:,0]*s>0]; T=cKDTree(C[:,1:3]); lx=np.linalg.norm(M[:3,0]); th=0.
            for q,d,l,wd,cam,v in L:
                for t in(.3,.5,.7,.9,1.):
                    r=P3(M,q+d*l*t); h=T.query_ball_point(r[1:3],.045); dy=q[1]+d[1]*l*t-y0
                    if h and dy>.15: th=max(th,math.atan2(np.abs(C[h,0]).max()+.022-abs(r[0]),dy))
            ro=-s*max(abs(ro),th*1.05+rad(1.) if th>0 else 0); co,si=Co(ro),S(ro)
        for q,d,l,wd,cam,v in L:
            q=q-pv; q=A(q[0]*co-q[1]*si,q[0]*si+q[1]*co,q[2])+pv; d=A(d[0]*co-d[1]*si,d[0]*si+d[1]*co,d[2]); n=un(A(s,0,.10+.25*(1-v))); n=n+A(0,0,1)*.16*(-1 if 0 else 1)
            ar=-.03+((.05*S(2*w-1.6-2*l)) if g_ else .008*S(w-1)); o.append((P3(M,q),M[:3,:3]@d,M[:3,:3]@n,l,wd,.010,ar))
        return o
    G_.poe(fn,W or {'peito':1.})
P3=lambda M,q:(M@np.r_[q,1])[:3]
