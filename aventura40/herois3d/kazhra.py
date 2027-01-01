"""Kazhra, xama orca laranja, garras nas duas maos. python3 heroi.py kazhra [kaz0 kaz kazr kazc kaze kazl kazh]"""
from roupa import *
RACA=dict(ORCA,qd=.016,om=.036,mao=1.20,cin=.90,m=1.04)
PELE=dict(pele=(238,122,40),pele2=(192,84,30),labio=(196,74,46),iris=(255,206,70),cabelo=(46,41,48),mecha=(70,62,72),risco=(34,24,28),garra=(244,228,186),garra2=(206,176,126),contas=(40,196,190),ouro=(232,176,62),couro=(128,82,50),couro2=(92,58,40),pelo=(222,196,152),luva=(66,54,52))
BR=dict(iris=.6)
X_,Y_,Z_=A(1,0,0),A(0,1,0),A(0,0,1)
class Kaz(Gente):
    """as duas armas descansam na origem: separa antes de calcular a sombra do volume"""
    def sombra(s,*a,**k):
        V=s.V.copy(); 
        for n,d in(('arma',(-3.,0,0)),('arma_l',(3.,0,0))):
            if n in s.ossos: s.V[s.M[:,s.ossos.index(n)]>.5]+=A(*d)
        super().sombra(*a,**k); s.V=V
_saia=saia
def saia(g,z0,comp,cl,barra=None,lb=.03,abre=.10,ang=(0,360),n=24,m=5,off=.014,coxa=.96,**k):
    """ela vive agachada: o pano da frente sobe junto com a coxa e abre mais em cima dela"""
    f=abre if callable(abre) else (lambda a:abre); return _saia(g,z0,comp,cl,barra,lb,lambda a:f(a)+.030*max(0,Co(rad(a)))**.5,ang,n,m,off,coxa,**k)
# ------------------------------------------------ ferramentas
def tufo(g,p,n,d,L,larg,esp,cl,W=None,tom=1.,abre=.5,fundo=.006,ns=5):
    """uma lasca larga de pelo: nasce em p, sai um pouco por n e escorre em d"""
    p,n,d=A(*p),un(n),un(d); q=p-n*fundo; Q=np.array([q,q+un(n*abre+d)*L*.40,q+un(n*abre*.35+d)*L*.98]); Q,_=curva(Q,2); Q=Q if ns==5 else Q[[0,2,4]]; n_=len(Q); K,F=mecha(larg,esp,n_,(.72,1.,.95,.62,.10)); lt=np.cross(d,n); V=veste(K,Q,np.repeat(lt[None],n_,0),np.repeat(n[None],n_,0)); F=vira_(V,F)
    g.poe(V,F,cl,W or pesa(g,p),[tom*(.92,1.12,1.,.7)[k%4]*(1-.10*(k//4)/n_) for k in range(len(F)-2)]+[tom*.7,tom*.9])
def manta(g,P,N,D,L,larg,esp,cl,W=None,seed=1,abre=.5,tom=1.,ns=5,var=.10):
    """fileira de lascas; W = dict ou funcao(p)"""
    rg=np.random.default_rng(seed); D=np.broadcast_to(A(*D) if np.ndim(D)==1 else np.asarray(D,float),np.shape(P))
    for i,(p,n,d) in enumerate(zip(P,N,D)): tufo(g,p,n,un(d)+rg.normal(0,var,3),L*(.86+.28*rg.random()),larg*(.9+.25*rg.random()),esp,cl if isinstance(cl,str) else cl[i%len(cl)],W(p) if callable(W) else W,tom*(.90+.20*rg.random()),abre,ns=ns)
class Pano:
    """superficie (linhas x colunas) ja vestida, para bordar em cima: uv de 0 a 1, medidas em metro"""
    def __init__(s,R,W,fe=0):
        s.R=np.asarray(R); a,b=s.R.shape[:2]; s.W={k:np.asarray(v).reshape(a,b) for k,v in W.items()}; s.L=np.linalg.norm(np.diff(s.R,axis=0),axis=2).mean(1); s.c=np.r_[0,np.cumsum(s.L)]; s.n=b
    def ij(s,u,v): i=np.interp(u*s.c[-1],s.c,np.arange(len(s.c))); return min(max(i,0),len(s.c)-1.001),min(max(v,0),1)*(s.n-1.001)
    def le(s,M,u,v): i,j=s.ij(u,v); a,b=int(i),int(j); x,y=i-a,j-b; return (M[a,b]*(1-y)+M[a,b+1]*y)*(1-x)+(M[a+1,b]*(1-y)+M[a+1,b+1]*y)*x
    def nor(s,u,v):
        e=.06; a,b=s.le(s.R,min(u+e,1),v)-s.le(s.R,max(u-e,0),v),s.le(s.R,u,min(v+e,1))-s.le(s.R,u,max(v-e,0)); n=un(np.cross(a,b)); p=s.le(s.R,u,v); return n if n@A(p[0],p[1]-.02,0)>0 else -n
    def p(s,u,v,off=.004): return s.le(s.R,u,v)+s.nor(u,v)*off
    def w(s,u,v): return {k:float(s.le(m,u,v)) for k,m in s.W.items()}
    def em(s,u,v,dx,dz):
        i,j=s.ij(u,v); a=int(i); l=np.linalg.norm(np.diff(s.R[a],axis=0),axis=1).sum(); return u-dz/s.c[-1],v+dx/l
    def traco(s,g,uv,cl,larg=.010,h=.004,off=.003,fecha=0,tom=1.):
        P=[s.p(*q,off) for q in uv]; N=[s.nor(*q) for q in uv]; Wl=[s.w(*q) for q in uv]; n=len(P); d=[(P[(i+1)%n]-P[i-1]) if fecha else P[min(i+1,n-1)]-P[max(i-1,0)] for i in range(n)]; L=[np.cross(a,b) for a,b in zip(N,d)]; V,F=fita(P,N,L,larg,h,fecha); Wl=Wl+Wl[:1] if fecha else Wl; g.poe(V,F,cl,{k:np.repeat([w[k] for w in Wl],4) for k in s.W},tom)
    def forma(s,g,u,v,pts,cl,h=.006,tom=1.,off=.002):
        """chapinha com miolo erguido: pts em metros em volta de (u,v)"""
        q=[s.em(u,v,*p) for p in pts]; P=[s.p(*a,off) for a in q]; c=s.p(u,v,off+h); W=[s.w(*a) for a in q]+[s.w(u,v)]; n=len(P); g.poe(np.array(P+[c]),[(i,(i+1)%n,n) for i in range(n)],cl,{k:[w[k] for w in W] for k in s.W},[tom*(1.08 if i%2 else .90) for i in range(n)])
    def linha(s,g,u,v,pts,cl,larg=.008,fecha=0,h=.004): s.traco(g,[s.em(u,v,*p) for p in pts],cl,larg,h,.003,fecha)
    def zigue(s,g,u,n,alt_,cl,larg=.008,v0=.04,v1=.96,h=.003): s.traco(g,[(u-(alt_ if i%2 else 0)/s.c[-1],v0+(v1-v0)*i/(2*n)) for i in range(2*n+1)],cl,larg,h)
def estrela(r,r2,n=4,g0=0.,ry=1.): return [((r if i%2==0 else r2)*S(rad(g0)+math.pi*i/n),(r if i%2==0 else r2)*Co(rad(g0)+math.pi*i/n)*ry) for i in range(2*n)]
def losango(w,h): return [(0,h),(w,0),(0,-h),(-w,0)]
def chapa(g,o,n,up,pts,cl,h=.008,W=None,tom=1.,base=.006,lado=None):
    """chapa solta de contorno livre com miolo erguido"""
    X,U,N=eixos_(n,up); o=A(*o); P=np.array([o+X*x+U*y for x,y in pts]); k=len(P); V=np.vstack([P-N*base,P,[o+N*h]]); F=[(i,(i+1)%k,(i+1)%k+k,i+k) for i in range(k)]+[(i+k,(i+1)%k+k,2*k) for i in range(k)]; F=vira(V,F,o-N*.05); g.poe(V,F,[lado or cl]*k+[cl]*k,W or pesa(g,o),[tom*.72]*k+[tom*(1.10 if i%2 else .88) for i in range(k)])
def aro_(g,o,n,up,pts,cl,larg=.012,h=.007,W=None): X,U,N=eixos_(n,up); P=np.array([A(*o)+X*x+U*y for x,y in pts]); k=len(P); d=[P[(i+1)%k]-P[i-1] for i in range(k)]; V,F=fita(P,[N]*k,[np.cross(N,a) for a in d],larg,h,1); g.poe(V,F,cl,W or pesa(g,o))
def risco3(g,o,n,up,pts,cl,larg=.010,h=.004,W=None): X,U,N=eixos_(n,up); P=np.array([A(*o)+X*x+U*y for x,y in pts]); k=len(P); d=[P[min(i+1,k-1)]-P[max(i-1,0)] for i in range(k)]; V,F=fita(P,[N]*k,[np.cross(N,a) for a in d],larg,h); g.poe(V,F,cl,W or pesa(g,o))
RUNA=[(-.9,-1),(-.9,1),(.9,1),(.9,-.35),(-.05,-.35),(-.05,.35)]
def runa(k): return [(x*k,y*k) for x,y in RUNA]
def tuboo(g,P,r,cl,W,n=6,tom=None): V,F=tubo(P,r,n); F=vira_(V,F); g.poe(V,F,cl,W,tom if tom is not None else [1.06 if i%2 else .92 for i in range(len(F))])
def caixa(g,c,X,Y,Z,cl,W,tom=1.): V,F=caixa6(c,X,Y,Z); g.poe(V,F,cl,W,tom)
# ------------------------------------------------ rosto e cabelo
def rosto(g,brinco='contas',tipo=0,metal_='ouro'):
    c=Cara(g,'orc',1,larg=.97,queixo=.84,nariz=.90); c.pele(labio=None); c.olhos(giro=.16,larg=.0228,alto=.0114,cilio='risco',z=.1045,x=.0335); c.sobrancelha('risco',grossa=1.25,sobe=.010,z=.1270,x0=.012,x1=.058); c.orelhas(comp=.10,abre=.088,sobe=.060); boca(c); c.presas('garra',h=.020,x=.0200,r=.0056,fora=.004)
    k=c.k
    for s in(-1,1):
        q=c.m((.088*s,.006,.082))
        if tipo==0: joia_(g,q-Z_*.012,.007,metal_); joia_(g,q-Z_*.032,.0135,brinco); joia_(g,q-Z_*.050,.006,metal_); espinho(g,q-Z_*.052,q-Z_*.072,.005,metal_,CABE,4)
        else: joia_(g,q-Z_*.012,.007,brinco); tuboo(g,[q-Z_*.018,q-Z_*.040,q-Z_*.066],[.004,.016,.002],metal_,CABE,4)
    return c
def boca(c):
    """labios desenhados: em cima escuro com arco, embaixo cheio, risco no meio"""
    f=lambda x,z,o:c.sup(x,z,o)
    U=[(-.0215,.0455),(-.0075,.0520),(0,.0495),(.0075,.0520),(.0215,.0455)]; M=[(-.0215,.0448),(-.008,.0432),(0,.0428),(.008,.0432),(.0215,.0448)]; D=[(-.0205,.0440),(-.0095,.0335),(0,.0318),(.0095,.0335),(.0205,.0440)]
    for A_,B_,t,oa,ob in((U,M,.88,.0005,.0045),(M,D,1.12,.0050,.0005)): V,F=grade([[f(*p,oa) for p in A_],[f(*p,ob) for p in B_]]); c.poe(V,F,'labio',t)
    V,F=grade([[f(x,z+.0011,.0056) for x,z in M],[f(x,z-.0011,.0056) for x,z in M]]); c.poe(V,F,'risco')
def joia_(g,o,r,cl,W=CABE,n=6): o=A(*o); tuboo(g,[o+Z_*r,o+Z_*r*.45,o-Z_*r*.45,o-Z_*r],[r*.45,r,r,r*.45],cl,W,n)
def _rabo(P,raiz=(0,.10,.24)):
    """pesos ao longo de uma mecha do rabo: nasce no no, arco no cab1, queda no cab2 e cab3"""
    Q,_=curva(np.asarray(P,float),8); 
    def W(u):
        q=np.array([[np.interp(t,np.linspace(0,1,len(Q)),Q[:,k]) for k in range(3)] for t in np.atleast_1d(u)]); a=sm((np.linalg.norm(q-A(*raiz),axis=1)-.01)/.09); b=sm((.20-q[:,2])/.12)*sm((q[:,1]-.10)/.06); c=sm((.00-q[:,2])/.18); return {'head':1-a,'cab1':a*(1-b),'cab2':a*b*(1-c),'cab3':a*b*c}
    return W
def puxado(c):
    """cabelo liso puxado para tras ate o no alto"""
    c.calota('cabelo',lambda C:(C[:,2]>.147+.34*np.maximum(0,-C[:,1]-.03)-.20*np.maximum(0,np.abs(C[:,0])-.040))|((C[:,1]>.030)&(C[:,2]>.060))|((C[:,1]>-.030)&(C[:,2]>.118)),.007,.86)
    no=(0,.085,.225)
    for i,a in enumerate((-72,-44,-16,16,44,72)): a=rad(a); c.fio([(S(a)*.072,-.082*Co(a)+.002,.168-.022*abs(S(a))),(S(a)*.066,-.022*Co(a)+.012,.222-.012*abs(S(a))),(S(a)*.022,.062,.240)],.027,.013,('cabelo','mecha')[i in(1,4)],n=6,perfil=(.55,1.,1.,.9,.75,.5))
    for s in(-1,1):   # contorno da testa liso, do bico ao lado
        P=[c.sup(x*s,z,.002) for x,z in((-.004,.169),(.022,.1765),(.046,.172),(.064,.157))]+[A(.0785*s,-.020,.128)]; c.fio(P,.0215,.010,'cabelo',n=7,perfil=(.5,1.,1.1,1.1,1.,.5))
    for s in(-1,1):   # lado e nuca
        for P,w in(([(.076,-.040,.128),(.084,.022,.168),(.030,.078,.220)],.022),([(.079,.030,.110),(.076,.062,.150),(.022,.092,.216)],.024),([(.058,.072,.062),(.056,.098,.120),(.014,.104,.205)],.026),([(.018,.092,.045),(.020,.114,.115),(.006,.108,.200)],.024)): c.fio([(x*s,y,z) for x,y,z in P],w,.010,'cabelo',n=6,perfil=(.6,1.,1.,.9,.7,.5))
    return no
def rabo(c,laco='ouro',laco2=None,comp=1.):
    """rabo de cavalo alto, grosso e comprido, em blocos grandes"""
    W={'head':.85,'cab1':.15}; tuboo(c.g,[c.m((0,.066,.214)),c.m((0,.086,.242)),c.m((0,.108,.272))],[.034*c.k,.037*c.k,.031*c.k],laco2 or laco,W,8); tuboo(c.g,[c.m((0,.078,.230)),c.m((0,.096,.256))],[.041*c.k,.041*c.k],laco,W,8)
    L=[(0,.105,.345,0,.235,.235,0,.250,-.02,0,.230,-.34,.050,1),(-1,.100,.330,.060,.215,.230,.085,.235,-.02,.070,.235,-.30,.046,0),(1,.100,.330,.060,.215,.230,.085,.235,-.02,.070,.235,-.30,.046,0),
       (-1,.110,.290,.095,.180,.180,.130,.185,-.04,.100,.215,-.22,.042,1),(1,.110,.290,.095,.180,.180,.130,.185,-.04,.100,.215,-.22,.042,1),(0,.120,.300,0,.165,.170,0,.170,-.05,0,.190,-.32,.055,0),
       (-1,.115,.300,.045,.180,.190,.055,.185,-.05,.030,.215,-.40,.045,0),(1,.115,.300,.045,.180,.190,.055,.185,-.05,.030,.215,-.40,.045,0)]
    for i,(s,y0,z0,x1,y1,z1,x2,y2,z2,x3,y3,z3,w,m) in enumerate(L):
        f=lambda z:z if z>.1 else .1+(z-.1)*comp
        P=[(s*.012,.096,.256),(s*(x1*.55+.006),y0+.045,z0),(s*x1,y1+.03,z1+.02),(s*x2,y2+.02,f(z2)),(s*(x3+.02),y3,f(z3)*.9),(s*x3,y3+.055,f(z3))]; c.fio(P,w,.030,('cabelo','mecha')[m],n=10,fora=(s*.8,.75,.25),perfil=(.45,.95,1.05,1.,.72,.10),W=_rabo(P),topo=1.25)
# ------------------------------------------------ maos
def punho(g,l,luva='luva',dedo='pele'):
    """punho com luva sem dedos: palma e primeira falange de luva"""
    a=len(g.C); mao(g,l,'punho',dedo)
    if luva:
        C=g.C; i=a; C[a:a+26]=[luva]*26; i=a+26
        for n in(5,5,5,5,4): C[i:i+8]=[luva]*8; i+=(n-1)*8+2
def arm(l):
    """pontos da arma: f = para a frente dos dedos, h = costas da mao, u = lado do polegar"""
    s=1 if l=='l' else -1; o='arma_l' if l=='l' else 'arma'; return (lambda f,h,u:A(f,h*s,u)),{o:1.},s
def garras_osso(g,tira='couro',placa_='luva',gema=None,comp=1.):
    """duas garras de marfim grossas presas nos nos dos dedos"""
    for l in 'lr':
        M,W,s=arm(l); caixa(g,M(-.020,.040,0),M(.040,0,0),M(0,.012,0),M(0,0,.046),placa_,W)
        for u in(-.026,.026):
            P=np.array([M(f*(comp if f>.05 else 1),h,u*(1+.9*max(f,0))) for f,h in((.030,.050),(.080,.060),(.145,.062),(.215,.046),(.285,.010),(.335,-.040))]); Q,_=curva(P,2); n=len(Q); r=.0215*np.interp(np.linspace(0,1,n),[0,.3,.6,.85,1],[1.,1.,.80,.46,.06]); V,F=tubo(Q,r,6); F=vira_(V,F); g.poe(V,F,['garra2' if i//6<1 else 'garra' for i in range(len(F))],W,[(1.06,.94,1.,.88,1.02,.96)[i%6] for i in range(len(F))])
            tuboo(g,[M(-.046,.052,u),M(-.036,.056,u),M(.014,.057,u),M(.026,.052,u)],[.012,.0195,.0195,.014],'garra',W,6); tuboo(g,[M(.018,.051,u),M(.052,.055,u)],[.026,.026],tira,W,7); tuboo(g,[M(.030,.053,u),M(.042,.054,u)],[.029,.029],tira,W,7,.8)
            if gema: tuboo(g,[M(-.090,.046,u),M(-.066,.060,u),M(-.040,.058,u)],[.004,.016,.006],gema,W,5)
        if gema: tuboo(g,[M(-.098,.050,0),M(-.072,.064,0),M(-.046,.060,0)],[.004,.016,.006],gema,W,5)
# ------------------------------------------------ roupa comum
def calca(g,z_bota,cl='calca',folga=.016,z1=None):
    J=g.J; z1=z1 or J['spine_01'][2]-.02; g.casca(lambda C:(C[:,2]<z1)&(C[:,2]>z_bota-.03)&(np.abs(C[:,0])<.34),lambda V:folga+.026*np.exp(-((V[:,2]-(z_bota+.08))/.06)**2)+.008*np.exp(-((V[:,2]-J['thigh_l'][2]+.20)/.10)**2),cl)
def cachecol(g,cl='cachecol',cl2=None):
    """lenco enrolado no pescoco: tres voltas grossas, tortas"""
    J=g.J; z=J['neck_01'][2]; W={'spine_03':.45,'neck_01':.55}
    for i,(dz,r,rx_,inc,ty) in enumerate(((-.006,.030,.112,-.012,-.012),(.024,.028,.098,.012,-.010),(.050,.022,.082,-.006,-.006))):
        P=[A(rx_*S(a),J['neck_01'][1]+ty-rx_*.92*Co(a),z+dz-.030*(1-i*.3)*Co(a)+inc*S(a)) for a in(TAU*k/14 for k in range(14))]; V,F=tubo(P,r,6,1); F=vira_(V,F); g.poe(V,F,cl if i!=1 or not cl2 else cl2,W,[(1.10,1.,.86,.80,.92,1.05)[k%6]*(1.03 if (k//6)%2 else .96) for k in range(len(F))])
def no_pescoco(g,ang,z,off=.01,inc=-.35): J=g.J; return g.c.raio(A(0,J['neck_01'][1],z),A(S(rad(ang)),-Co(rad(ang)),inc),off)[0]
def colar(g,n=5,ab=46,z=None,dente=.055,cl='garra',conta='contas',r=.0135,meio=1.4,off=.026,cai=.05):
    """colar de dentes e contas sobre o peito"""
    J=g.J; z=z or J['spine_03'][2]+.120; L=[]
    for i in range(2*n+1):
        t=-1+i/n; a=rad(t*ab*1.5); zz=z-cai*(1-t*t); q=g.c.raio(A(0,.01,zz),A(S(a),-Co(a),0),off)[0]; L.append(q); 
        if i%2: 
            k=meio if i==n else 1.; W=pesa(g,q); tuboo(g,[q+Z_*.008,q-Z_*.010],[r*.9*k,r*.9*k],'ouro' if k==1 else conta,W,6); espinho(g,q-Z_*.008,q+A(-S(a)*.010,-.030,-dente*k),.0115*k,cl,W,5,q+A(S(a)*.012,-.040,-dente*.5*k),.08)
        else: joia_(g,q,r,conta if i%4==0 else 'ouro',pesa(g,q))
    return L
def dente_pend(g,q,L=.06,cl='garra',W=None,r=.012,laco='couro',d=(0,0,-1)): d=un(d); q=A(*q); W=W or pesa(g,q); tuboo(g,[q,q+d*.022],[r*1.1,r*1.05],laco,W,6); espinho(g,q+d*.014,q+d*L+A(.006,0,0),r,cl,W,5,q+d*L*.55+A(0,-.012,0),.1)
def pelo_ombro(g,l,cl='pelo',r=(.120,.118,.095),L=.085,larg=.040,esp=.016,fil=((28,7),(52,9),(74,11)),th=(-150,150),off=(0,0,0),peso=(.6,.4),seed=1,tom=1.,ns=5):
    """ombro coberto de lascas de pelo em fileiras, de baixo para cima"""
    s=1 if l=='l' else -1; m=g.B['m']**.6; o=g.J['upperarm_'+l]+A(s*.022,0,.010)+A(*off)*A(s,1,1); r=A(*r)*m; a=rad(20); Zn=A(s*S(a),0,Co(a)); X=A(s*Co(a),0,-S(a)); W={'clavicle_'+l:peso[0],'upperarm_'+l:peso[1]}; q=lambda f,t:X*Co(rad(t))*S(rad(f))*r[0]+Y_*S(rad(t))*S(rad(f))*r[1]+Zn*Co(rad(f))*r[2]
    casco(g,o,(X,Y_,Zn),r*.94,None,cl,None,(0,360),(0,84),10,3,.006,W=W,tom=.72)
    for i,(f,n) in enumerate(fil[::-1]):
        T=np.linspace(th[0],th[1],n); P=np.array([o+q(f,t) for t in T]); N=np.array([un(q(f,t)/r**2) for t in T]); D=np.array([un(un(q(90,t))*.50+X*.72-Zn*(.75 if f>60 else .30)) for t in T]); manta(g,P,N,D,L*(1.1-.12*i),larg,esp,cl,W,seed+i,.35,tom*(1+.03*i),ns)
    [tufo(g,o+q(a_,t_),un(q(a_,t_)),X-Zn*.15,L*1.05,larg*1.25,esp,cl,W,tom*k_,.35,ns=ns) for a_,t_,k_ in((16,180,1.),(30,120,.94),(30,-120,1.06),(4,0,1.08))]
    return o,X,Zn,q,W
def bolsa_xama(g,ang=-52,z=None,erva=1,cl='bolsa',k=1.,laco='corda'):
    """bolsa de ervas amarrada no cinto"""
    d=A(S(rad(ang)),-Co(rad(ang)),0); q=g.c.raio(centro(g,z),d,.055*k)[0]; W={'pelvis':.8,'thigh_l' if d[0]>0 else 'thigh_r':.2}; x=un(np.cross(Z_,d)); R=[]
    for h,w,e in((.066,.030,.022),(.048,.022,.017),(.024,.050,.034),(-.020,.074,.050),(-.064,.066,.044),(-.090,.034,.024)): R.append([q+Z_*h*k+x*w*Co(a)*k+d*e*S(a)*k for a in(TAU*i/8 for i in range(8))])
    V,F=grade(R,1); F=vira_(V,F+[tuple(range(8)),tuple(40+i for i in range(8))[::-1]]); g.poe(V,F,cl,W,[1.06 if (i+i//8)%2 else .92 for i in range(len(F))]); tuboo(g,[q+Z_*.056*k,q+Z_*.040*k],[.027*k,.027*k],laco,W,7)
    if erva:
        for i in range(5): a=rad(-60+30*i); b=q+Z_*.060*k; folha(g,b+x*S(a)*.012,b+x*S(a)*.060+Z_*(.085+.02*(i%2))*k+d*.01*(i%2),d,.013,'erva',W) if 0 else tufo(g,b,d,x*S(a)*.8+Z_,.090*k,.014,.007,'erva',W,1+.15*(i%2),.1,ns=3)
    return q,d,x,W
def corset(g,cl='colete',zg=None,zb=None,off=.010,xb=None,cfun=None):
    J=g.J; zg=zg or J['spine_03'][2]+.105; zb=zb or J['spine_01'][2]-.04; xb=xb or J['upperarm_l'][0]-.030; g.casca(lambda C:(C[:,2]<zg)&(C[:,2]>zb)&(np.abs(C[:,0])<xb),off,cfun or cl)
def ilhos(g,x,z0,z1,n,cl='corda',larg=.016,off=.016,inc=.006):
    """pontos de costura atravessados"""
    for i in range(n):
        z=z0+(z1-z0)*i/max(n-1,1); xx=x(z) if callable(x) else x
        for s in(-1,1): P=[g.c.raio(A(0,.01,z+d*inc),A(xx*s+d*larg,-.11,0),off)[0] for d in(-1,0,1)]; N=[un(g.c.normal(np.array([p]))[0]) for p in P]; V,F=fita(P,N,[Z_]*3,.009,.005); g.poe(V,F,cl)
def frente(g,pts,cl,larg=.014,off=.012,esp=.006,n=4,fecha=0):
    """friso colado na roupa: pts = (x,z) vistos de frente (y<0) ou (x,z,1) de costas"""
    P,_=curva(np.array([p[:2] for p in pts],float),n) if n>1 else (np.array([p[:2] for p in pts],float),0); b=len(pts[0])>2; Q=[]
    for x,z in P: Q.append(g.c.raio(A(x*.55,.01,z),A(x*.45,(.11 if b else -.11),0),off)[0])
    Q=np.array(Q); N=g.c.normal(Q); d=np.gradient(Q,axis=0); V,F=fita(Q,N,np.cross(N,d),larg,esp,fecha); g.poe(V,F,cl)
def decote_v(z0,meia,zt): return [((s*meia[0],0,z0),(s*(zt-z0),0,-(meia[1]-meia[0])),lambda C,s=s:(C[:,1]<0)&(C[:,2]>z0-.05)&(C[:,2]<zt+.05)&(np.abs(C[:,0])<.16)) for s in(-1,1)]
def atadura(g,l,t0,t1,cl='couro2',cruz='corda',voltas=6,off=.010,parte=('lowerarm_','hand_'),lg=.013):
    """braco ou canela enfaixado: manga e tiras em X"""
    a,b=g.J[parte[0]+l],g.J[parte[1]+l]; W={parte[0]+l:1.}
    for i in range(voltas):
        t=t0+(t1-t0)*(i+.5)/voltas; 
        for s in((1,-1) if i%2==0 else (1,)): volta(g,a+(b-a)*t,b-a,lg,cruz,.006,off+.003,10,W,inc=.020*s)
def botas_cano(g,zb,cl='bota',sola='sola',off=.014,**k):
    for l in 'lr': bota(g,l,zb,cl,None,None,off,**k); solado(g,l,sola,off)
def solado(g,l,cl='sola',off=.014,h=.026):
    """sola grossa com salto, sobra um dedo em volta"""
    s=1 if l=='l' else -1; q=g.J['foot_'+l]; e=g.B['pe']; P=[(x*s+q[0],y+q[1]-.036) for x,y in((-.040*e,.082),(-.058*e,.02),(-.056*e,-.10*e),(-.050*e,-.170*e),(-.020*e,-.238*e),(.022*e,-.240*e),(.060*e,-.175*e),(.066*e,-.10*e),(.060*e,.02),(.042*e,.082))]; n=len(P); V=np.array([(x,y,z) for z in(-.004,h) for x,y in P]); w=np.clip((-V[:,1]-.055)/.05,0,1); g.poe(V,vira_(V,[(i,(i+1)%n,(i+1)%n+n,i+n) for i in range(n)]+[tuple(range(n))[::-1],tuple(n+i for i in range(n))]),cl,{'foot_'+l:1-w,'ball_'+l:w})
def punhal_base(): pass
def base(cortes,nu,**ro):
    g=Kaz(RACA,cache='kaz',cortes=cortes); g.nu(lambda C:[nu(*c) for c in C]); return g
def medidas():
    J=juntas(RACA); return J,J['spine_01'][2]+.02,J['spine_03'][2]
# ------------------------------------------------ 1. Filha do Cla
def kaz0():
    J,zc,z3=medidas(); zb=.395; zg=z3+.105; g=base([alt(zc),perna(zb),alt(zg)]+braco(J['lowerarm_l'][0]+.085)+decote_v(zc,(.034,.082),zg),lambda x,y,z:'' if z<zg-.04 and abs(x)<.17 else 'pele'); J=g.J
    c=rosto(g); puxado(c); rabo(c,'laco')
    mei=lambda z:.034+.048*(z-zc)/(zg-zc)
    corset(g,zg=zg,zb=zc-.06,cfun=lambda c:'escama' if c[1]<0 and abs(c[0])<mei(c[2]) else 'colete')
    for s in(-1,1): frente(g,[(s*mei(z),z) for z in np.linspace(zc+.01,zg-.01,5)],'couro',.016,.013,.006,2)
    for i in range(6): z=zc+.05+i*.040; m=mei(z); frente(g,[(-m,z+.012),(0,z-.012),(m,z+.012)],'escama2',.007,.011,.003,2)
    ilhos(g,lambda z:mei(z)+.012,zc+.04,zg-.05,6); ilhos(g,lambda z:.135,zc+.05,zc+.20,4,larg=.020)
    cachecol(g); colar(g,3,34,z3+.120,.078,cai=.050)
    for l in 'lr': pelo_ombro(g,l,seed=3)
    # calca e botas amarradas
    calca(g,zb); botas_cano(g,zb); 
    for l in 'lr':
        a,b=J['calf_'+l],J['foot_'+l]; t0=(a[2]-zb)/(a[2]-b[2]); cano(g,l,'canela',t0-.02,t0+.11,.024,'bota','couro2',.012,abre=.008,m=1); atadura(g,l,t0+.16,.98,voltas=5,off=.014,parte=('calf_','foot_'),lg=.012); f=A(J['foot_'+l][0],J['foot_'+l][1]-.10,0)
        t=.30; cano(g,l,'ante',.30,.98,.012,'couro2','couro',.014); atadura(g,l,.34,.96,voltas=6); punho(g,l)
    saia2(g,zc); 
    for dz,o,i in((.016,.022,.006),(-.012,.024,-.006)): cinto(g,zc+dz,.030,('corda','couro')[dz<0],.011,o,18,i)
    q=noC(g,centro(g,zc),(-.42,-1,0),.040); joia_(g,q,.026,'corda',pesa(g,q)); 
    for d in((-.05,-.02,-.16),(.02,-.02,-.19)): tuboo(g,[q,q+A(*d)*.5+A(0,-.012,0),q+A(*d)],[.010,.009,.011],'corda',{'pelvis':.6,'saiaF':.4},5)
    bolsa_xama(g,-62,zc-.075); garras_osso(g)
    return g,dict(BASE,**PELE,laco=(176,96,40),colete=(104,66,48),escama=(28,122,98),escama2=(20,90,76),cachecol=(192,62,42),calca=(84,66,66),bota=(152,96,50),corda=(190,140,84),saia=(188,58,40),saia2=(112,68,48),barra=(238,164,60),runa=(70,170,190),bolsa=(160,112,66),erva=(92,150,60)),dict(ouro=.7),BR
def saia2(g,zc):
    """duas camadas de pano vermelho nos lados, aventais na frente e atras"""
    R,W=saia(g,zc-.03,.34,'escama',None,ang=(36,324),abre=.030,n=18,m=4,off=.010)
    for a0,a1 in((28,152),(-152,-28)):
        for of,cp,ab,cl,b in((.014,.36,.070,'saia',.020),(.024,.20,.046,'saia2',.016)):
            R,W=saia(g,zc-.02,lambda a,cp=cp:cp+.05*abs(S(rad(a))),cl,'barra',b,ab,(a0,a1),8,4,of); P=Pano(R,W); P.zigue(g,1-.075*.36/cp,7,.022,'barra',.007); P.traco(g,[(1-.16*.36/cp,v) for v in np.linspace(.02,.98,9)],'barra',.006,.003)
    R,W=tabardo(g,zc-.01,.150,.170,.46,'saia','barra',.014,off=.040,abre=.05); P=Pano(R,W); P.zigue(g,.90,4,.026,'barra',.008,.14,.86); P.traco(g,[(.80,v) for v in np.linspace(.12,.88,5)],'barra',.007); P.linha(g,.60,.5,losango(.040,.052),'runa',.011,1); P.linha(g,.60,.5,losango(.016,.022),'runa',.009,1)
    R,W=tabardo(g,zc-.01,.150,.180,.54,'saia','barra',.016,tras=1,off=.032,abre=.05,ponta=.06,ossos=('tbt1','tbt2')); P=Pano(R,W); P.zigue(g,.86,4,.026,'barra',.008,.14,.86)
# ------------------------------------------------ pecas das outras roupas
def joelho(g,l,w,h,miolo,borda,f=HEXA,e=.018,sobe=.0,off=.020):
    """joelheira em placa: devolve ponto e direcoes para enfeitar"""
    k=g.J['calf_'+l]; s=1 if l=='l' else -1; d=un(A(.20*s,-1,.06)); W={'calf_'+l:.62,'thigh_'+l:.38}; q=g.c.raio(k+A(0,0,sobe),d,off,mx=.2)[0]; X,U,N=placa(g,q,d,Z_,w,h,miolo,borda,f,e,W,curvo=.018); return q+N*(e*1.75+.002),U,N,W
def greva(g,l,cl,borda,t0=.16,t1=.86,off=.018,placa_=None,lb=.018,abre=.008):
    cano(g,l,'canela',t0,t1,off,cl,borda,lb,abre=abre); a,b=g.J['calf_'+l],g.J['foot_'+l]; W={'calf_'+l:1.}
    return lambda t,ang=0,o=off: (lambda d:(g.c.raio(a+(b-a)*t,d,o,mx=.2)[0],d,W))(A(S(rad(ang)),-Co(rad(ang)),0))
def biqueira(g,l,cl,borda=None,r=(.085,.064,.062),y=-.045):
    b=g.J['ball_'+l]; s=1 if l=='l' else -1; casco(g,A(b[0]+.004*s,b[1]+y+.02,.016),((0,-1,0),(1,0,0),(0,0,1)),r,None,cl,borda,(-100,100),(0,90),8,3,.006,.014,W={'ball_'+l:1.})
def correia_bota(g,l,ts,cl,larg=.022,off=.018,inc=.0): a,b=g.J['calf_'+l],g.J['foot_'+l]; [volta(g,a+(b-a)*t,Z_,larg,cl,.008,off,10,{'calf_'+l:1.},inc=inc*(1 if i%2 else -1)) for i,t in enumerate(ts)]
def tira_pe(g,l,cl,dy=-.055,larg=.030,esp=.010,off=.016): f=g.J['foot_'+l]; volta(g,A(f[0],f[1]+dy,.045),un((0,-1,-.5)),larg,cl,esp,off,10,{'foot_'+l:1.},mx=.2)
def pelo_perna(g,l,t,cl='pelo',n=11,comp=.085,larg=.038,cam=1,off=.014,cai=1.0,tom=1.,parte=('calf_','foot_'),abre=.7):
    a,b=g.J[parte[0]+l],g.J[parte[1]+l]; d=un(b-a); o=a+(b-a)*t; x=un(A(0,-1,0)-d*(A(0,-1,0)@d)); y=np.cross(d,x); N=np.array([x*Co(q)+y*S(q) for q in(TAU*(i+.5)/n for i in range(n))]); P=g.c.raio(o,N,off,mx=.2); manta(g,P,N,d*cai,comp,larg,.014,cl,{parte[0]+l:1.},7,abre,tom)
    if cam>1: manta(g,P-d*.025,np.roll(N,1,0)+N,d*cai,comp*.8,larg,.013,cl,{parte[0]+l:1.},8,abre,tom*1.06)
def pelo_cinta(g,z,n=22,cl='pelo',comp=.07,larg=.036,off=.018,ang=(0,360),W=None,abre=.6,tom=1.,seed=4,d=(0,0,-1)):
    T=np.linspace(ang[0],ang[1],n,endpoint=ang[1]-ang[0]<359); N=np.array([(S(rad(t)),-Co(rad(t)),0) for t in T]); P=g.c.raio(centro(g,z),N,off); manta(g,P,N,d,comp,larg,.014,cl,W,seed,abre,tom)
def orla(g,P,n,cl='pelo',u=.97,comp=.08,larg=.04,seed=2,v=(0,1),abre=.3,tom=1.):
    """pelo na barra de um pano"""
    rg=np.random.default_rng(seed)
    for i in range(n): w=v[0]+(v[1]-v[0])*(i+.5)/n; tufo(g,P.p(u,w),P.nor(u,w),-Z_+rg.normal(0,.10,3),comp*(.85+.3*rg.random()),larg,.014,cl,P.w(u,w),tom*(.9+.2*rg.random()),abre)
def placa_braco(g,l,t,w,h,miolo,borda,f=LOSANGO,off=.016,e=.016):
    """placa nas costas do antebraco; z do braco em T = costas da mao"""
    a,b=g.J['lowerarm_'+l],g.J['hand_'+l]; d=un(A(0,-.25,1)); o=g.c.raio(a+(b-a)*t,d,off,mx=.2)[0]; W={'lowerarm_'+l:1.}; X,U,N=placa(g,o,d,-un(b-a),w,h,miolo,borda,f,e,W); return o+N*(e*1.75+.002),U,N,W
def ombro_placa(g,l,r,cl,borda,inc=24,off=(.012,0,.022),th=(-100,100),ph=(0,86),lb=.022,bico=0.,peso=(.58,.42),n=9):
    s=1 if l=='l' else -1; m=g.B['m']**.6; o=g.J['upperarm_'+l]+A(s*.030,0,.014)+A(*off)*A(s,1,1); r=A(*r)*m; a=rad(inc); Zn=A(s*S(a),0,Co(a)); X=A(s*Co(a),0,-S(a)); W={'clavicle_'+l:peso[0],'upperarm_'+l:peso[1]}; casco(g,o,(X,Y_,Zn),r,None,cl,borda,th,ph,n,4,.008,lb,1.,bico,W)
    q=lambda f,t,k=1.:o+(X*Co(rad(t))*S(rad(f))*r[0]+Y_*S(rad(t))*S(rad(f))*r[1]+Zn*Co(rad(f))*r[2])*k; nn=lambda f,t:un(X*Co(rad(t))*S(rad(f))/r[0]+Y_*S(rad(t))*S(rad(f))/r[1]+Zn*Co(rad(f))/r[2]); return o,X,Zn,q,nn,W
def xis(g,x,z,k,cl,off=.014):
    for s in(-1,1): frente(g,[(x-k*s,z-k),(x+k*s,z+k)],cl,.010,off,.005,1)
def lobo_cab(g,o,D,U,k,W,cl='prata',esc='prata2',olho='olhof',boca=1,focinho='risco',pelo_=0,chifre=0):
    """cabeca de lobo facetada: D para onde o focinho aponta, U o alto"""
    D=un(D); U=un(A(*U)-D*(A(*U)@D)); X=np.cross(U,D); o=A(*o); q=lambda x,u,d:o+(X*x+U*u+D*d)*k
    E=[(-.50,.02,.42,.44),(-.18,.06,.66,.60),(.14,.04,.60,.50),(.34,-.06,.34,.30),(.78,-.16,.24,.20),(.98,-.18,.17,.15)]; R=[[q(x*a,u0+u*b,d) for x,u in((-.45,1),(.45,1),(1,.35),(.86,-.55),(.45,-.9),(-.45,-.9),(-.86,-.55),(-1,.35))] for d,u0,a,b in E]
    V,F=grade(R,1); F=vira_(V,F+[tuple(range(8))[::-1],tuple(40+i for i in range(8))]); g.poe(V,F,[cl if (i%8) in(0,1,7) or i//8 in(0,2) else (esc if (i%8) in(3,4,5) else cl) for i in range(len(F))],W,[(1.1,1.,.88,.8,.75,.8,.88,1.)[i%8] for i in range(len(F))])
    caixa(g,q(0,-.10,1.0),X*.11*k,U*.08*k,D*.06*k,focinho,W)
    for s in(-1,1):
        V=[q(s*.18,.46,.06),q(s*.60,.40,-.06),q(s*.40,.34,-.30),q(s*.52,1.10,-.22)]; V=np.array(V); g.poe(V,vira_(V,[(0,1,3),(1,2,3),(2,0,3),(0,2,1)]),[cl,esc,esc,esc],W)
        tuboo(g,[q(s*.20,.34,.34),q(s*.44,.40,.16)],[.07*k,.05*k],cl,W,4)   # testa
        V=np.array([q(s*.235,.155,.36),q(s*.42,.30,.235),q(s*.44,.14,.235),q(s*.33,.08,.33)])+D*.030*k+X*s*.03*k; g.poe(V,[(0,1,2,3)],olho,W)
        for j,(u,d) in enumerate(((.20,-.05),(-.15,.0),(-.45,-.05))): espinho(g,q(s*.52,u,d),q(s*(.98-.1*j),u-.22-.12*j,d-.42),.16*k,(cl,esc)[j%2],W,4,None,.1)
        if boca:
            for d,h in((.90,.30),(.62,.20)): espinho(g,q(s*.15,-.26,d),q(s*.14,-.26-h,d+.02),.055*k,'garra',W,4)
            espinho(g,q(s*.12,-.56,.74),q(s*.13,-.34,.78),.045*k,'garra',W,4)
    if boca: V,F=grade([[q(x*a,-.50-.10*d+u*.07,d) for x,u in((-1,1),(1,1),(.8,-1),(-.8,-1))] for d,a in((-.10,.34),(.45,.20),(.86,.12))],1); F=vira_(V,F+[(0,1,2,3),(8,9,10,11)]); g.poe(V,F,esc,W,.85); V,F=grade([[q(x*a,-.34-.10*d,d) for x in(-1,1)] for d,a in((.0,.32),(.80,.10))]); g.poe(V,F,'goela',W)
    return q
def aguia_cab(g,M,W,s):
    """cabeca de aguia dourada nas costas da mao"""
    q=lambda f,h,u:M(f,h,u); E=[(-.085,.030,.030,.022),(-.050,.040,.052,.034),(-.005,.042,.056,.038),(.030,.036,.040,.030)]; R=[[q(f,h0+b*y,a*x) for x,y in((-.5,1),(.5,1),(1,.3),(.8,-.7),(-.8,-.7),(-1,.3))] for f,h0,a,b in E]; V,F=grade(R,1); F=vira_(V,F+[tuple(range(6))[::-1],tuple(18+i for i in range(6))]); g.poe(V,F,'ouro',W,[1.08 if i%2 else .88 for i in range(len(F))])
    V=np.array([q(.005,.080,0),q(.020,.064,.024),q(.020,.064,-.024),q(.060,.050,0),q(.030,.030,.016),q(.030,.030,-.016),q(.088,.018,0)]); g.poe(V,vira_(V,[(0,2,3),(0,3,1),(1,3,6,4),(2,5,6,3),(4,6,5),(0,1,4,5,2)]),'ouro',W,[1.15,1.05,.9,.9,.7,.7])
    for a in(-1,1):
        caixa(g,q(.008,.072,a*.030),M(.020,.006,a*.008)-M(0,0,0),M(-.002,.008,0),M(.004,0,a*.014)-M(0,0,0),'ouro2',W); V=np.array([q(.006,.066,a*.022),q(.028,.060,a*.034),q(.018,.054,a*.046),q(.000,.060,a*.040)]); V=V+M(.004,.004,0); g.poe(V,[(0,1,2,3)],'gema',W)
        for f,u,L in((-.030,.050,.055),(-.060,.046,.050)): espinho(g,q(f,.046,a*u),q(f-.045,.060,a*(u+L*.7)),.015,'ouro',W,4)
    o=q(-.046,.078,0); chapa(g,o,M(-.15,1,0),M(-1,0,0),losango(.030,.040),'ouro',.006,W); chapa(g,o+M(0,.008,0),M(-.15,1,0),M(-1,0,0),losango(.019,.028),'gema',.014,W)
def lam_mao(g,M,W,A1,A2,h0,esp,cl,fio=None,lf=.35,hs=None,tom=1.):
    """lamina chata nas costas da mao: A1 gume e A2 costas, pontos (f,u); hs = altura por ponto"""
    f,c=np.array(A1,float),np.array(A2,float); k=len(f); hs=[h0]*k if hs is None else hs; V=[]; cs=[]; F=[]; t=[]
    for a,b,h in zip(f,c,hs): i=a+(b-a)*lf; w=np.linalg.norm(b-a); e=esp*min(1,w/.03+.1); V+=[M(a[0],h,a[1]),M(i[0],h+e,i[1]),M(b[0],h+e*.4,b[1]),M(b[0],h-e*.4,b[1]),M(i[0],h-e,i[1])]
    for i in range(k-1):
        for j in range(5): F.append((i*5+j,i*5+(j+1)%5,(i+1)*5+(j+1)%5,(i+1)*5+j)); cs.append((fio or cl) if j in(0,4) else cl); t.append(tom*(1.12,1.,.8,1.,.95)[j])
    F+=[tuple(range(5))[::-1],tuple((k-1)*5+j for j in range(5))]; cs+=[cl,cl]; t+=[1,1]; V=np.array(V); g.poe(V,vira_(V,F),cs,W,t)
# ------------------------------------------------ 2. Grande Xama
def kaz():
    J,zc,z3=medidas(); zb=.36; zg=z3+.105; zr=z3+.045; g=base([alt(zc),perna(zb),alt(zg),alt(zr)]+braco(J['lowerarm_l'][0]+.085)+decote_v(zc,(.040,.066),zr),lambda x,y,z:'' if z<zg-.04 and abs(x)<.17 else 'pele'); J=g.J
    c=rosto(g,tipo=1); puxado(c); rabo(c,'ouro','couro'); mei=lambda z:.040+.026*(z-zc)/(zr-zc)
    corset(g,zg=zg,zb=zc-.06,cfun=lambda c:'cachecol' if c[2]>zr else ('escama' if c[1]<0 and abs(c[0])<mei(c[2]) else 'colete'))
    for s in(-1,1): frente(g,[(s*mei(z),z) for z in np.linspace(zc+.01,zr,4)],'ouro',.018,.013,.007,2); frente(g,[(s*mei(z3-.055),z3-.062),(s*.10,z3-.070),(s*.150,z3-.050),(s*.172,z3-.03)],'ouro',.018,.014,.007,3); frente(g,[(s*.060,zr-.004),(s*.110,zr+.014),(s*.155,zr+.050)],'ouro',.016,.014,.006,3)
    for i in range(5): z=zc+.04+i*.045; m=mei(z); frente(g,[(-m,z+.014),(0,z-.014),(m,z+.014)],'escama2',.009,.011,.004,2)
    ilhos(g,lambda z:.098,zc+.05,zc+.15,4,'laco',.020,.014); frente(g,[(-.03,z3-.045),(.03,z3-.015)],'laco',.010,.016,.006,1); frente(g,[(-.03,z3-.015),(.03,z3-.045)],'laco',.010,.018,.006,1)
    cachecol(g); colar(g,3,36,z3+.118,.085,cai=.060)
    for l in 'lr':
        s=1 if l=='l' else -1; pelo_ombro(g,l,r=(.126,.124,.100),L=.085,fil=((30,7),(60,9),(82,11)),seed=3); o,X,Zn,q,nn,W=ombro_placa(g,l,(.140,.132,.108),'pedra','ouro')
        for t in(-60,0,60): a=q(40,t); chapa(g,a,nn(40,t),X,[(.036*Co(u),.032*S(u)) for u in(TAU*i/6 for i in range(6))],'pedra2',.012,W)
        n=nn(30,-20 if s>0 else 20); a=q(34,-38,1.13); risco3(g,a,nn(34,-38),Zn,runa(.032),'runa',.013,.006,W)
        for t,f,L in((-20,82,.13),(62,58,.12)): a=q(f,t); d=un(nn(f,t)); tuboo(g,[a-d*.012,a+d*.022],[.036,.032],'ouro',W,7); espinho(g,a+d*.01,a+d*L*.75+Z_*L,.029,'garra',W,7,a+d*L*.95+Z_*.02,.08)
        cano(g,l,'ante',.28,.94,.012,'couro2','ouro',.018,abre=.008); pelo_perna(g,l,.24,n=10,comp=.065,larg=.034,off=.012,cai=-.9,parte=('lowerarm_','hand_')); q,U,N,W=placa_braco(g,l,.58,.040,.085,'pedra','ouro'); aro_(g,q,N,U,losango(.016,.028),'runa',.010,.005,W); punho(g,l,'couro2')
    calca(g,zb)
    # saia de tres placas de couro, panos vermelhos e pelo por baixo
    for a0,a1 in((26,150),(-150,-26)):
        R,W=saia(g,zc-.02,.40,'saia','barra',.018,.085,(a0,a1),8,4,.014); P=Pano(R,W); P.zigue(g,.83,6,.030,'barra',.008); orla(g,P,9,u=.96,comp=.085,larg=.042)
        for cp,of,ab,tn in((.235,.022,.072,.92),(.155,.032,.058,1.),(.080,.042,.040,1.08)): saia(g,zc-.01,lambda a,cp=cp:cp+.035*abs(S(rad(a))),'couro2','ouro',.016,ab,(a0-4,a1+4) if a0>0 else (a0-4,a1+4),8,2,of,tom=tn)
    R,W=tabardo(g,zc-.01,.150,.170,.56,'saia','barra',.014,tras=1,off=.036,abre=.05,ponta=.06,ossos=('tbt1','tbt2')); P=Pano(R,W); P.linha(g,.72,.5,losango(.040,.055),'barra',.011,1)
    R,W=tabardo(g,zc-.01,.090,.100,.40,'escama','ouro',.014,off=.036,abre=.045,ponta=.05,x0=-.055); P=Pano(R,W)
    for i in range(7): P.traco(g,[(.20+.11*i,.15),(.26+.11*i,.5),(.20+.11*i,.85)],'escama2',.011,.004)
    R,W=tabardo(g,zc-.01,.095,.115,.47,'saia','barra',.010,off=.046,abre=.055,ponta=.05,x0=.045); P=Pano(R,W); P.linha(g,.70,.5,losango(.030,.040),'barra',.010,1); P.linha(g,.70,.5,losango(.011,.015),'barra',.009,1); P.linha(g,.86,.5,[(-.030,.016),(0,-.016),(.030,.016)],'barra',.010); P.linha(g,.54,.5,[(-.030,-.016),(0,.016),(.030,-.016)],'barra',.010)
    cinto(g,zc+.030,.026,'escama',.012,.014); cinto(g,zc-.008,.058,'couro2',.013,.026); cinto(g,zc+.018,.013,'ouro',.018,.028); cinto(g,zc-.034,.013,'ouro',.018,.030)
    o=noC(g,centro(g,zc-.012),(0,-1,0),.060); placa(g,o,(0,-1,0),Z_,.062,.082,'pedra','ouro',HEXA,.016,{'pelvis':1.}); risco3(g,o+A(0,-.031,0),(0,-1,0),Z_,runa(.026),'runa',.011,.005,{'pelvis':1.})
    for x,z,L in((-.125,-.055,.115),(-.090,-.075,.125)): dente_pend(g,noC(g,centro(g,zc+z),(x*7,-1,0),.062),L,W={'pelvis':.5,'saiaF':.3,'thigh_r':.2},r=.017)
    A_=noC(g,centro(g,zc-.05),(-.55,-1,0),.060); B_=noC(g,centro(g,zc-.05),(.60,-1,0),.060)
    for i in range(11): t=i/10; p=A_+(B_-A_)*t-Z_*.115*4*t*(1-t)*.8+A(0,-.030*4*t*(1-t),0); joia_(g,p,.012 if i!=6 else .019,('contas2','garra','contas')[i%3] if i!=6 else 'contas',{'pelvis':.5,'tab1':.5},5)
    dente_pend(g,A_+(B_-A_)*.6-Z_*.100+A(0,-.032,0),.120,W={'pelvis':.4,'tab1':.6},r=.018)
    for l in 'lr':
        q,U,N,W=joelho(g,l,.072,.100,'pedra','ouro',LOSANGO,.020,.02); risco3(g,q,N,U,runa(.021),'runa',.010,.005,W); pelo_perna(g,l,.10,n=11,comp=.10,larg=.046,off=.016)
        bota(g,l,zb-.02,'greva',None,None,.014); solado(g,l); f=greva(g,l,'greva','ouro',.22,.84,.018); correia_bota(g,l,(.42,.66),'couro2',.020,.026); q,d,W=f(.52,18 if l=='l' else -18,.030); chapa(g,q,d,Z_,losango(.024,.036),'ouro',.008,W); chapa(g,q+d*.009,d,Z_,losango(.014,.024),'runa',.010,W); pelo_perna(g,l,.82,n=10,comp=.065,larg=.040,off=.018)
        b=J['foot_'+l]; tira_pe(g,l,'ouro',-.065,.026); biqueira(g,l,'ouro')
    garras_osso(g,'luva','couro2','runa')
    return g,dict(BASE,**PELE,laco=(222,160,76),colete=(88,62,56),escama=(28,116,98),escama2=(18,84,72),cachecol=(196,62,38),calca=(78,58,48),bota=(116,72,44),saia=(190,62,36),barra=(238,158,62),pedra=(92,98,112),pedra2=(122,130,146),runa=(40,226,216),greva=(52,76,80),contas2=(110,140,128)),dict(ouro=.7),dict(BR,runa=.85)
# ------------------------------------------------ 3. Pele do Rinoceronte
def kazr():
    J,zc,z3=medidas(); zb=.36; zg=z3+.085; g=base([alt(zc),perna(zb),alt(zg)]+braco(J['lowerarm_l'][0]+.085),lambda x,y,z:'' if z<zg-.04 and abs(x)<.17 else 'pele'); J=g.J
    c=rosto(g); k=c.k; c.calota('cabelo',lambda C:(C[:,2]>.138+.34*np.maximum(0,-C[:,1]-.03)-.20*np.maximum(0,np.abs(C[:,0])-.040))|((C[:,1]>.0)&(C[:,2]>.05)),.007,.9)
    for s,o in((1,'tra_l'),(-1,'tra_r')):   # duas trancas grossas na frente
        for P in([(.006,-.088,.172),(.050,-.078,.160),(.078,-.045,.110),(.086,-.035,.050)],[(.010,-.070,.195),(.062,-.050,.175),(.090,-.020,.110),(.090,-.020,.040)]): c.fio([(x*s,y,z) for x,y,z in P],.022,.014,'cabelo',n=7,perfil=(.6,1.,1.1,1.,.9,.7))
        P=[c.m((.090*s,-.030,.060)),c.m((.096*s,-.060,-.010)),c.m((.092*s,-.118,-.080)),c.m((.088*s,-.140,-.165)),c.m((.084*s,-.142,-.250))]; W=lambda u,o=o:{'head':1-sm(u*2.4),o:sm(u*2.4)}; tranca(g,P,.031*k,'cabelo',W,8,None); Q,_=curva(np.array(P),8)
        for t in(.50,.56,.62,.88,.94): i=int(t*(len(Q)-2)); d=un(Q[i+1]-Q[i]); tuboo(g,[Q[i]-d*.010,Q[i]+d*.010],[.0345*k*(1-.25*t)]*2,'tiraV',{o:1.},7)
        for d in(-1,0,1): tufo(g,P[-1]+A(d*.010,0,.006),A(d*.3,-1,0),-Z_,.085,.018,.014,'cabelo',{o:1.},1+.2*d,.1)
    # top de faixas e correia
    corset(g,'faixaP',zg,zc-.06,.010)
    for i in range(6): z=zc+.03+i*.036; volta(g,centro(g,z),Z_,.030,'faixaP',.007,.010+.002*(i%2),16,inc=.008*(1 if i%2 else -1),tom=(.86,1.1)[i%2])
    correia(g,[(-.15,-.10,z3+.12),(-.08,-.15,z3+.03),(.05,-.15,z3-.07),(.15,-.05,z3-.15),(.13,.08,z3-.14),(0,.13,z3-.03),(-.14,.10,z3+.10)],.046,'couro3',.010,.020); pelo_cinta(g,z3+.088,16,'pele3',.060,.040,.012,(-70,70),seed=9)
    calca(g,zb); rg=np.random.default_rng(4)
    for l in 'lr':
        faixas(g,l,.30,.98,6); mao(g,l,'punho','pele'); bota(g,l,zb,'couro2',None,None,.014); solado(g,l); pelo_perna(g,l,.34,'pele3',12,.110,.050,2,.018); correia_bota(g,l,(.56,.68,.80),'couro3',.026,.022,.016); pelo_perna(g,l,.60,'pele3',9,.055,.040,1,.014); pelo_perna(g,l,.86,'pele3',10,.085,.046,1,.014)
        f=J['foot_'+l]; b=J['ball_'+l]
        for dy,z,n in((-.03,.125,3),(-.075,.105,3),(-.125,.085,3)):
            for i in range(n): x=(i-(n-1)/2)*.040; tufo(g,(f[0]+x,f[1]+dy,z-abs(x)*.4),(x*6,-.2,1),(x*5,-1,-.40),.090,.044,.018,'pele3',{'foot_'+l:1.} if dy>-.1 else {'ball_'+l:.6,'foot_'+l:.4},.95+.08*(i%2),.3)
    # saiote de retalhos
    for a0,a1 in((24,152),(-152,-24)):
        for cp,of,cl,tm in((.38,.016,'retalho',.86),(.27,.024,'retalho',1.),(.16,.032,'retalho',1.1)): R,W=saia(g,zc-.02,lambda a,cp=cp:cp+.04*abs(S(rad(a))),cl,None,abre=.05+.03*cp,ang=(max(a0,-118),min(a1,118)),n=8,m=3,off=of,bicos=(8,.045),tom=tm); P=Pano(R,W); cp>.2 and orla(g,P,8,'pele3' if cp<.3 else 'retalho',.90,.080,.046,seed=int(cp*100))
    for s in(-1,1): R,W=saia(g,zc-.02,.37,'panoV',None,abre=.095,ang=(s*36-15,s*36+15),n=4,m=4,off=.034,bicos=(4,.05)); P=Pano(R,W); orla(g,P,4,'pele3',.93,.090,.044,seed=11)
    for x,w,L,tm in((-.085,.050,.30,.95),(.085,.050,.28,.95),(-.035,.046,.52,.85),(.0,.058,.46,1.08)): R,W=tabardo(g,zc-.02,w,w*1.1,L,'couro3',None,x0=x,off=.046 if x else .060,abre=.05,ponta=.025,tom=tm)
    cinto(g,zc+.026,.040,'couro3',.014,.020); cinto(g,zc-.022,.050,'couro',.014,.024)
    for a in(-72,-38,38,72): d=A(S(rad(a)),-Co(rad(a)),0); placa(g,g.c.raio(centro(g,zc-.020),d,.040)[0],d,Z_,.020,.040,'ferro','ferro2',CHAPA,.010,{'pelvis':1.})
    o=noC(g,centro(g,zc-.020),(0,-1,0),.056); chapa(g,o,(0,-1,0),Z_,[(-.050,.072),(0,.096),(.050,.072),(.058,.010),(.030,-.060),(0,-.125),(-.030,-.060),(-.058,.010)],'ferro2',.026,{'pelvis':1.},1.,.010,'ferro')
    for x,z in((-.032,.045),(.032,.045),(0,-.060)): botao(g,o+A(x,-.010,z),A(0,-1,0),.009,'ferro',{'pelvis':1.})
    # manto de pelo: ombros, capa, capuz
    for l in 'lr': pelo_ombro(g,l,'pele3',(.150,.150,.120),.125,.060,.020,((18,6),(42,8),(64,10),(84,12)),(-165,165),(-.030,0,.004),(.55,.45),5,1.,3); s=1 if l=='l' else -1; tuf=None; [chapa(g,J['upperarm_'+l]+A(s*dx,-.085-.02*dy,.105),(s*.3,-1,1.1),Z_,[(.030*Co(u)*a,.022*S(u)) for u,a in((TAU*i/6,1+.3*(i%2)) for i in range(6))],'mancha',.006,{'clavicle_'+l:.6,'upperarm_'+l:.4}) for dx,dy in((-.01,0),)] 
    R,W=capa(g,'pele3',1.10,.20,.44,None,forro='forro',m=8,n=10,z0=z3+.150,off=.050,esp=.022,pregas=.014,abraca=.75); P=Pano(R,W); rg=np.random.default_rng(8)
    for i in range(8):
        u=.0+.125*i; n=5+i//2+(i%2)
        for j in range(n): v=(j+.5+.0*(i%2))/n; tufo(g,P.p(u,v,.0),P.nor(u,v),-Z_+rg.normal(0,.10,3)*A(1,.3,0),.215,.066+.010*i/2,.020,'pele3',P.w(u,v),(.94,1.06,1.)[(i+j)%3],.28,ns=3)
    for s in(0,1):
        for i in range(9): u=.04+.112*i; tufo(g,P.p(u,s,.0),P.nor(u,s),A((2*s-1)*.55,-.15,-1),.170,.060,.018,'pele3',P.w(u,s),(1.05,.94)[i%2],.15,ns=3)
    orla(g,P,10,'pele3',.97,.150,.070,abre=.1)
    for s in(-1,1):   # bandas do manto caindo no peito
        for i in range(5): z=z3+.140-.060*i; x=.118+.010*i; q=g.c.raio(A(x*.7*s,.0,z),A(x*.5*s,-.11,0),.022)[0]; tufo(g,q,(s*.5,-1,.1),(s*.15-.05*s*i,-.1,-1),.130,.050,.018,'pele3',{'spine_03':.8,'clavicle_'+('l' if s>0 else 'r'):.2},(1.05,.95)[i%2],.25)
    capuz_rino(g,c)
    for l in 'lr':   # presas-foice
        M,W,s=arm(l); tuboo(g,[M(0,0,.105),M(0,0,.088),M(0,0,0),M(0,0,-.060)],[.016,.020,.0165,.019],'couro3',W,7); [tuboo(g,[M(0,0,u-.008),M(0,0,u+.008)],[.0225,.0225],'osso2',W,7,1+.1*(i%2)) for i,u in enumerate((.060,.078,.096))]
        Q,_=curva(np.array([M(0,0,-.052),M(.012,0,-.100),M(.070,0,-.165),(M(.165,0,-.205)),M(.275,0,-.185),M(.370,0,-.120),M(.430,0,-.040)]),3); n=len(Q); r=np.interp(np.linspace(0,1,n),[0,.12,.35,.65,.88,1],[.030,.044,.042,.031,.015,.002]); V,F=tubo(Q,r,7); F=vira_(V,F); g.poe(V,F,[('osso3' if i//7<4 else 'osso2' if i//7<7 else 'garra') for i in range(len(F))],W,[(1.06,.94,1.,.88,1.02,.96,1.)[i%7] for i in range(len(F))])
        for i,(j) in enumerate((1,2,3)): tuboo(g,[Q[j]-un(Q[j+1]-Q[j])*.010,Q[j]+un(Q[j+1]-Q[j])*.010],[.050,.049],'couro3',W,8,.9+.12*(i%2))
    return g,dict(BASE,**PELE,pele3=(232,216,190),mancha=(146,136,130),forro=(112,104,104),tiraV=(186,48,42),faixaP=(104,68,52),couro3=(160,110,64),retalho=(172,122,70),panoV=(186,56,50),calca=(104,66,48),faixa=(216,200,172),ferro=(150,152,160),ferro2=(112,114,124),osso2=(176,150,114),osso3=(96,76,62),chifre=(214,190,146),rino=(128,126,134),rino2=(96,94,104)),dict(ferro=.7,ferro2=.6),BR
def faixas(g,l,t0,t1,n,cl='faixa'):
    a,b=g.J['lowerarm_'+l],g.J['hand_'+l]; cano(g,l,'ante',t0,t1,.006,cl,None,m=1,tom=.8)
    for i in range(n): t=t0+(t1-t0)*(i+.5)/n; volta(g,a+(b-a)*t,b-a,(t1-t0)/n*np.linalg.norm(b-a)*1.20,cl,.009+.002*(i%2),.007,10,{'lowerarm_'+l:1.},inc=.008*(1 if i%2 else -1),tom=1.05 if i%2 else .90)
def capuz_rino(g,c):
    """capuz de pelo com a testa e o chifre do rinoceronte"""
    k=c.k; o=c.m((0,.030,.110)); casco(g,o,((0,-1,0),(1,0,0),(0,0,1)),(.125*k,.128*k,.160*k),None,'pele3',None,(50,310),(0,120),12,5,.008,W=CABE,tom=.8); casco(g,c.m((0,.020,.140)),((0,-1,0),(1,0,0),(0,0,1)),(.128*k,.118*k,.130*k),None,'pele3',None,(0,360),(0,62),12,3,.008,W=CABE,tom=.85); rg=np.random.default_rng(6)
    for f,n,L,a0,a1 in((118,10,.17,58,302),(92,12,.15,52,308),(66,13,.13,44,316),(42,10,.11,30,330),(18,6,.09,40,320)):
        for i in range(n): t=rad(a0+(a1-a0)*i/(n-1)); ff=rad(min(f,118)); d=A(S(t)*S(ff),-Co(t)*S(ff),Co(ff)); p=o+d*A(.132,.130,.158)*k; tufo(g,p,d,A(S(t)*.55,-Co(t)*.45+.25,-.9)+rg.normal(0,.08,3),L*k,.046,.018,'pele3',CABE if f<100 else {'head':.7,'neck_01':.3},.92+.16*rg.random(),.55,ns=3 if f<90 else 5)
    for s in(-1,1):   # orelhas do bicho
        b=c.m((.088*s,.020,.235)); pt=c.m((.150*s,.020,.325)); X=A(s*.8,0,-.6); V=np.array([b-X*.036,b+X*.036,b+A(0,.030,0),pt,b*.55+pt*.45+X*.030,b*.55+pt*.45-X*.034,b*.6+pt*.4+A(0,.006,0)]); g.poe(V,[(0,1,6),(1,4,6),(4,3,6),(3,5,6),(5,0,6)],'mancha',CABE); g.poe(V,[(0,2,1),(1,2,4),(4,2,3),(3,2,5),(5,2,0)],'pele3',CABE)
        tufo(g,b+A(0,-.004,0),(0,-1,0),un(pt-b),.085,.020,.010,'pele3',CABE,1.05,.1)
    # mascara de couro cinza
    R=[[c.m((x*w,-.108-dy+.042*abs(x)**2,z+.010*abs(x))) for x in(-1,-.6,-.25,.25,.6,1)] for z,w,dy in((.152,.062,.006),(.172,.088,.016),(.200,.090,.012),(.226,.078,-.012),(.246,.056,-.040))]; V,F=grade(R); g.poe(V,F,'rino',CABE,[1.10 if (i+i//5)%2 else .92 for i in range(len(F))]); R=np.array(R); bd=[R[0,j] for j in range(6)]+[R[i,5] for i in range(1,5)]+[R[4,j] for j in range(4,-1,-1)]+[R[i,0] for i in range(3,0,-1)]; friso(g,np.array(bd),R.mean((0,1))+A(0,.06,0),'rino2',.016,CABE,1,.006)
    for s in(-1,1): q=c.m((.050*s,-.121,.184)); aro_(g,q,(s*.35,-1,.15),Z_,[(.019*Co(a),.014*S(a)) for a in(TAU*i/7 for i in range(7))],'rino2',.009,.008,CABE); chapa(g,q,(s*.35,-1,.15),Z_,[(.015*Co(a),.010*S(a)) for a in(TAU*i/6 for i in range(6))],'pupila',.002,CABE)
    a=c.m((0,-.112,.205)); tuboo(g,[a+A(0,.02,-.018),a+A(0,-.002,.022)],[.046*k,.038*k],'rino',CABE,8); espinho(g,a,a+A(0,-.050,.300),.043*k,'chifre',CABE,8,a+A(0,-.075,.130),.05)
# ------------------------------------------------ 4. Loba Carmesim
def lado_s(l): return 1 if l=='l' else -1
def kazc():
    J,zc,z3=medidas(); zk=J['calf_l'][2]; zb=zk-.10; zx=zk+.215; zg=z3+.110; g=base([alt(zc),alt(zg+.03),perna(zx),perna(zc-.19)]+braco(J['lowerarm_l'][0]+.085),lambda x,y,z:'' if (z<zg-.04 and z>zc-.15 and abs(x)<.17) or (z<zx-.03 and abs(x)<.3) else 'pele'); J=g.J
    c=rosto(g,'gema'); puxado(c); rabo(c,'ouro','ouro2'); corset(g,'negro',zg+.030,zc-.06,xb=.215); g.casca(lambda C:(C[:,2]<zc+.01)&(C[:,2]>zc-.19)&(np.abs(C[:,0])<.34),.008,'negro')
    for s in(-1,1):
        frente(g,[(0,z3-.010),(s*.060,z3+.035),(s*.120,z3+.060)],'ouro',.014,.013,.007,3); frente(g,[(0,z3-.010),(s*.045,z3-.070),(s*.110,z3-.100),(s*.160,z3-.080)],'ouro',.014,.013,.007,3); frente(g,[(s*.045,z3-.070),(s*.030,z3-.150),(s*.040,zc+.02)],'ouro',.012,.013,.006,3)
        frente(g,[(s*.030,z3-.030),(s*.090,z3+.012),(s*.150,z3+.020)],'rubro',.008,.014,.005,3); frente(g,[(s*.085,z3-.110),(s*.070,z3-.170),(s*.085,zc+.02)],'rubro',.008,.013,.005,3); frente(g,[(s*.150,z3+.095),(s*.135,z3+.030),(s*.170,z3-.040)],'ouro',.014,.013,.006,3)
    o=noC(g,A(0,0,z3-.010),(0,-1,0),.016); chapa(g,o,(0,-1,0),Z_,losango(.020,.027),'ouro',.006); chapa(g,o+A(0,-.008,0),(0,-1,0),Z_,losango(.012,.018),'gema',.008)
    cachecol(g,'panoV'); colar(g,3,40,z3+.118,.085,conta='ouro',cai=.050)
    for l in 'lr':
        s=lado_s(l); ombro_placa(g,l,(.145,.140,.130),'negro','ouro',36,(.056,0,-.066),(-95,95),(20,88),.022); ombro_placa(g,l,(.156,.154,.130),'negro2','ouro',30,(.024,0,-.012),(-100,100),(0,88),.024); o,X,Zn,q,nn,W=ombro_placa(g,l,(.152,.156,.112),'negro','ouro',14,(-.034,0,.030),(-115,115),(0,84),.026)
        for (f,t),L in zip(((30,-30),(34,40),(70,0)),(.165,.150,.110)): a=q(f,t); d=un(nn(f,t)+Z_*.35); tuboo(g,[a-d*.012,a+d*.010],[.048,.044],'ouro',W,7); espinho(g,a,a+d*L,.040,'aco',W,6,None,.04)
        cano(g,l,'ante',.22,.97,.013,'negro','ouro',.022,abre=.010); a,b=J['lowerarm_'+l],J['hand_'+l]
        for t in(.45,.60,.75): volta(g,a+(b-a)*t,b-a,.012,'rubro',.007,.016,10,{'lowerarm_'+l:1.})
        q,U,N,W=placa_braco(g,l,.50,.034,.075,'rubro','ouro',CHAPA,.018,.014); cr=g.c.raio(a+(b-a)*.40,A(0,.8,.7),.018,mx=.2)[0]; espinho(g,cr,cr+A(0,.045,.040),.018,'aco',W,5,None,.05); punho(g,l,'luva')
        g.casca(lambda C,s=s:(C[:,2]<zx)&(C[:,2]>zb-.04)&(C[:,0]*s>0),.012,'negro'); cano(g,l,'coxa',1-(zx-zk)/(J['thigh_l'][2]-zk)-.015,1-(zx-zk)/(J['thigh_l'][2]-zk)+.075,.018,'negro','ouro',.018,m=1)
        q,U,N,W=joelho(g,l,.074,.108,'negro2','ouro',((-.75,.72),(0,1),(.75,.72),(1,.1),(.55,-.72),(0,-1),(-.55,-.72),(-1,.1)),.024,.045); 
        for z in(-.01,.07): a_=J['calf_'+l]+A(s*.085,-.02,z+.02); espinho(g,a_,a_+A(s*.050,-.01,.006),.018,'aco',W,5,None,.05)
        pelo_perna(g,l,.16,'pelo',12,.110,.050,2,.018); bota(g,l,zb,'negro',None,None,.014); solado(g,l); f=greva(g,l,'negro','ouro',.26,.80,.020,lb=.018); q,d,W=f(.50,8*s,.030); chapa(g,q,d,Z_,[(-.034,.085),(0,.105),(.034,.085),(.030,-.075),(0,-.095),(-.030,-.075)],'negro2',.016,W); aro_(g,q+d*.002,d,Z_,[(-.036,.088),(0,.110),(.036,.088),(.032,-.078),(0,-.100),(-.032,-.078)],'ouro',.013,.010,W); risco3(g,q+d*.016,d,Z_,[(0,.060),(0,-.060)],'rubro',.010,.004,W)
        for t,L in((.34,.070),(.50,.050),(.66,.045)): p,d,W=f(t,72*s,.016); espinho(g,p,p+d*L,.019,'aco',W,5,None,.05)
        correia_bota(g,l,(.86,.95),'ouro',.020,.020); tira_pe(g,l,'ouro',-.060,.020); tira_pe(g,l,'ouro',-.095,.020); biqueira(g,l,'negro2')
    # saia de placas
    for a0,a1 in((30,150),(-150,-30)): 
        for cp,of,ab in((.30,.020,.085),(.165,.030,.060)):
            R,W=saia(g,zc-.03,lambda a,cp=cp:cp-.05*abs(Co(rad(a))),'negro' if cp>.2 else 'negro2','ouro',.024,ab,(a0,a1),6,3,of); P=Pano(R,W); P.traco(g,[(u,.02) for u in(.1,.5,.96)],'ouro',.014,.005); P.traco(g,[(u,.98) for u in(.1,.5,.96)],'ouro',.014,.005)
        p=P.p(.55,.5 ,.0); n=P.nor(.55,.5); tuboo(g,[p-n*.006,p+n*.012],[.030,.027],'ouro',P.w(.55,.5),7); espinho(g,p,p+n*.075,.023,'aco',P.w(.55,.5),6,None,.05)
    tabardo(g,zc-.01,.150,.170,.60,'negro','ouro',.016,tras=1,off=.036,abre=.05,ponta=.05,ossos=('tbt1','tbt2')); R,W=tabardo(g,zc-.01,.135,.155,.66,'negro','ouro',.014,off=.040,abre=.06,ponta=.045); P=Pano(R,W)
    for v in(.17,.83): P.traco(g,[(u,v) for u in(.06,.3,.6,.9)],'rubro',.006,.003)
    for u in(.52,.64): [P.linha(g,u,.5,[(-.020,-.020*s),(.020,.020*s)],'ouro',.009) for s in(-1,1)]
    pelo_cinta(g,zc+.034,22,'pelo',.055,.036,.016,d=(0,0,.6),abre=.9); cinto(g,zc-.006,.070,'negro2',.014,.024); cinto(g,zc+.026,.016,'ouro',.018,.026); cinto(g,zc-.038,.016,'ouro',.018,.028); o=noC(g,centro(g,zc-.006),(0,-1,0),.058); placa(g,o,(0,-1,0),Z_,.072,.078,'negro2','ouro',HEXA,.018,{'pelvis':1.}); chapa(g,o+A(0,-.026,0),(0,-1,0),Z_,losango(.036,.046),'gema',.022,{'pelvis':1.})
    for a in range(-150,180,30):
        if abs(a)>25: d=A(S(rad(a)),-Co(rad(a)),0); botao(g,g.c.raio(centro(g,zc-.006),d,.040)[0],d,.010,'ouro',{'pelvis':1.})
    for l in 'lr':
        M,W,s=arm(l); f1=[(.020,.040),(.090,.046),(.115,.078),(.140,.050),(.205,.046),(.232,.072),(.258,.042),(.325,.026),(.400,.001)]
        for sg in(-1,1): lam_mao(g,M,W,[(f,u*sg) for f,u in f1],[(f,0) for f,u in f1],.030,.013,'aco2','aco',.45)
        for e in(-1,1): chapa(g,M(.160,.030+.0135*e,0),M(0,e,0),M(1,0,0),[(-.012,.140),(-.020,-.100),(.020,-.100),(.012,.140)],'gema',.004,W)
        aguia_cab(g,M,W,s)
    return g,dict(BASE,**PELE,negro=(46,44,52),negro2=(66,64,76),rubro=(176,26,34),panoV=(150,26,34),gema=(244,40,48),aco=(140,144,158),aco2=(92,96,110),ouro2=(190,130,40)),dict(METAL,ouro=.75,negro=.25,negro2=.35,aco=.6,aco2=.6,ouro2=.7),dict(BR,gema=.8)
# ------------------------------------------------ 5. Vidente Estelar
def lua(r,ab=.62,n=7,g0=0.):
    """crescente: contorno de fora e de dentro"""
    P=[(r*Co(a),r*S(a)) for a in np.linspace(rad(-145),rad(145),n)]+[(r*ab*Co(a)+r*.40,r*ab*S(a)) for a in np.linspace(rad(118),rad(-118),n-2)]; c,s=Co(rad(g0)),S(rad(g0)); return [(x*c-y*s,x*s+y*c) for x,y in P]
def chapa_lua(g,o,n,up,r,cl,W,h=.012,g0=0.):
    X,U,N=eixos_(n,up); o=A(*o); m=8; R=[]
    for i in range(m+1): a=rad(-150+300*i/m); w=.34*r*S(math.pi*i/m)**.7+.02*r; c,s=Co(a+rad(g0)),S(a+rad(g0)); R.append([o+(X*c+U*s)*(r+e*w*.5-(w*.5-.01*r))+N*z for e,z in((-1,0),(0,h),(1,0))])
    V,F=grade(R); g.poe(V,F,cl,W,[1.1 if i%2 else .88 for i in range(len(F))])
def kaze():
    J,zc,z3=medidas(); zb=.36; zg=z3+.125; g=base([alt(zc),perna(zb),alt(zg)]+braco(J['lowerarm_l'][0]+.075),lambda x,y,z:'' if z<zg-.04 and abs(x)<.20 else 'pele'); J=g.J
    c=rosto(g); puxado(c); rabo(c,'ouro','ouro2'); corset(g,'azul',zg,zc-.06,xb=.20)
    for s in(-1,1): frente(g,[(s*.020,z3+.105),(s*.075,z3+.075),(s*.110,z3+.020),(s*.112,z3-.040),(s*.078,z3-.110),(s*.085,zc+.02)],'ouro',.011,.013,.006,4); frente(g,[(s*.030,z3-.085),(s*.030,zc+.02)],'ouro',.008,.013,.005,1)
    ilhos(g,lambda z:.130,zc+.05,zc+.15,4,'ouro',.016,.013)
    
    for r_,r2,g0,o_ in((.100,.026,0,.014),(.046,.018,45,.016)):   # estrela colada no peito, acompanha o volume
        pt=lambda x,z,o:g.c.raio(A(x*.55,.01,z3-.020+z),A(x*.45,-.11,0),o)[0]; V=np.array([pt(x,z,o_) for x,z in estrela(r_,r2,4,g0,1.15)]+[pt(0,0,.050)]); g.poe(V,[(i,(i+1)%8,8) for i in range(8)],'ouro',None,[1.12 if i%2 else .88 for i in range(8)])
    for x,z in((.060,z3-.075),(-.055,z3-.082)): chapa(g,noC(g,A(0,0,z),(x*9,-1,0),.012),(x*3,-1,0),Z_,estrela(.016,.005),'ouro',.004)
    cachecol(g,'azul2','azul'); colar(g,3,34,z3+.128,.030,cl='ouro',conta='garra',cai=.020,meio=1.); q=no_pescoco(g,0,J['neck_01'][2]+.005,.070); joia(g,q,(0,-1,.1),.018,{'spine_03':.7,'neck_01':.3},1.25,'gema','ouro')
    for l in 'lr':
        s=lado_s(l); o,X,Zn,q,W=pelo_ombro(g,l,'pelo',(.142,.145,.118),.120,.052,.019,((20,6),(44,8),(66,10),(86,11)),(-160,160),(-.016,0,.004),seed=12)
        p=q(66,-78)*1.40+o+A(-s*.025,0,0); n=un(A(s*.25,-1,.15)); chapa_lua(g,p,n,Z_,.072,'ouro',W,.014,-50*s if s>0 else 230)
        for i,(dx,L) in enumerate(((-.030,3),(.030,2))):
            for j in range(L): joia_(g,p+A(dx,-.014,-.060-.026*j),.012,('garra','ouro')[j%2],W,5)
            chapa(g,p+A(dx,-.016,-.060-.026*L-.014),(0,-1,0),Z_,losango(.012,.024),'gema',.008,W)
        cano(g,l,'ante',.26,.97,.013,'azul2','ouro',.016,abre=.008); a,b=J['lowerarm_'+l],J['hand_'+l]
        for t,e in((.42,.030),(.60,.030),(.78,-.028)): volta(g,a+(b-a)*t,b-a,.011,'ouro',.006,.015,10,{'lowerarm_'+l:1.},inc=e)
        punho(g,l,'azul2')
    calca(g,zb); 
    for l in 'lr':
        bota(g,l,zb-.02,'azul2',None,None,.014); solado(g,l,'ouro2'); pelo_perna(g,l,.34,'pelo',12,.095,.046,2,.018); f=greva(g,l,'azul2','ouro',.44,.90,.016,lb=.012); q,d,W=f(.53,8*lado_s(l),.022); chapa(g,q,d,Z_,[(-.036,.065),(.036,.065),(0,-.085)],'azul',.010,W); aro_(g,q,d,Z_,[(-.040,.068),(.040,.068),(0,-.092)],'ouro',.011,.010,W); chapa(g,q+d*.009+Z_*.018,d,Z_,estrela(.030,.009),'ouro',.008,W); correia_bota(g,l,(.76,),'ouro',.012,.022,.010); tira_pe(g,l,'ouro',-.050,.014); tira_pe(g,l,'ouro',-.100,.014); q=J['ball_'+l]; 
    # manto comprido azul aberto na frente, constelacoes douradas
    R,W=saia(g,zc-.02,lambda a:.66+.05*abs(S(rad(a*.5))),'azul','ouro',.022,lambda a:.13,(34,326),22,6,.016,coxa=.62,canela=.35,pregas=.006,forro='forro'); P=Pano(R,W); R1,W1=R,W
    for v0,v1 in((.03,.44),(.56,.97)): P.zigue(g,.925,8,.018,'ouro',.007,v0,v1)
    for v,sg in((.11,1),(.89,-1)):
        L=[(-.060,.17),(.010,.13),(-.045,.05),(.030,.0),(-.020,-.075),(.050,-.11)]; P.linha(g,.50,v+sg*.02,[(x*sg,z) for x,z in L],'ouro',.006,0,.003)
        for i,(x,z) in enumerate(L): P.forma(g,*P.em(.50,v+sg*.02,x*sg,z),[(.014*Co(a),.014*S(a)) for a in(TAU*k/6 for k in range(6))],'ouro',.009)
        for x,z,r_ in((.060,.06,.022),(-.07,-.06,.020),(.075,-.02,.014)): P.forma(g,*P.em(.50,v+sg*.02,x*sg,z),estrela(r_,r_*.3),'ouro',.006)
    for v in(.30,.42,.58,.70):
        for u,r_ in((.35,.020),(.62,.028),(.78,.016)): P.forma(g,u+.05*S(v*40),v,estrela(r_,r_*.3),'ouro',.006)
    P.traco(g,[(u,.012) for u in np.linspace(.06,.97,7)],'ouro',.018,.006); P.traco(g,[(u,.988) for u in np.linspace(.06,.97,7)],'ouro',.018,.006)
    for s in(-1,1):   # sobressaia curta
        R,W=saia(g,zc-.015,lambda a,s=s:.15+.14*(1-abs(a*s-62)/48)**1. if abs(a*s-62)<48 else .15,'azul2','ouro',.016,.055,(s*62-46,s*62+46),8,3,.030)
        R,W=tabardo(g,zc-.01,.075,.090,.37,'azul2','ouro',.012,x0=s*.115,off=.034,abre=.05,ponta=.0); P=Pano(R,W); P.linha(g,.72,.5,[(-.012,.05),(.014,.02),(-.014,-.012),(.012,-.045)],'ouro',.008)
    tabardo(g,zc-.01,.050,.062,.60,'azul2','ouro',.010,off=.030,abre=.045,ponta=.06); R,W=tabardo(g,zc-.01,.135,.160,.44,'azul','ouro',.016,off=.044,abre=.06,ponta=.065); P=Pano(R,W); P.forma(g,.50,.5,estrela(.058,.014,4,0,1.2),'ouro',.012); P.linha(g,.80,.5,losango(.026,.034),'ouro',.008,1); P.linha(g,.80,.5,losango(.009,.012),'ouro',.008,1)
    for dx,dz in((.040,.050),(-.042,.040),(.040,-.045),(-.040,-.050)): P.forma(g,*P.em(.50,.5,dx,dz),estrela(.014,.004),'ouro',.005)
    cinto(g,zc+.012,.066,'azul2',.014,.018); cinto(g,zc+.044,.014,'ouro',.018,.020); cinto(g,zc-.020,.014,'ouro',.018,.022); pv={'pelvis':1.}; o=noC(g,centro(g,zc+.012),(0,-1,0),.056); joia(g,o,(0,-1,0),.040,pv,1.25,'gema','ouro')
    for i in range(7): t=-1+i/3; joia_(g,o+A(.055*t,-.010+.0*t,-.055-.022*(1-t*t)),.011,'garra' if i%2 else 'ouro',{'pelvis':.7,'tab1':.3},5)
    chapa(g,o+A(0,-.014,-.115),(0,-1,0),Z_,losango(.014,.028),'gema',.010,{'pelvis':.6,'tab1':.4})
    o=noC(g,centro(g,zc-.045),(-.80,-1,0),.070); wl={'pelvis':.55,'saiaF':.2,'thigh_r':.25}; chapa_lua(g,o,(-.6,-1,.1),Z_,.050,'ouro',wl,.014,200)
    for dx,L in((-.045,4),(-.010,5),(.030,3)):
        for j in range(L): joia_(g,o+A(dx,-.012,-.050-.022*j),.011,('garra','ouro')[j%2],wl,5)
        q=o+A(dx,-.014,-.050-.022*L); tufo(g,q,(-.4,-1,0),-Z_,.075,.020,.009,('garra','tiraV')[dx<-.02],wl,1.,.1)
    # pele branca caindo nas costas
    R,W=capa(g,'pelo',.50,.20,.25,None,m=4,n=6,z0=z3+.135,off=.034,esp=.018,pregas=.006,abraca=.3); P=Pano(R,W)
    for i in range(6):
        n=5-(i==5)
        for j in range(n+(i%2)): v=(j+.5)/(n+(i%2)); u=.0+.185*i; tufo(g,P.p(u,v,.006),P.nor(u,v),-Z_+A(.25*(v-.5),0,0),.185,.078,.022,'pelo',P.w(u,v),(.95,1.06,1.)[(i+j)%3],.3)
    for l in 'lr':   # lamina em lua com estrela azul
        M,W,s=arm(l); F1=[(.000,-.030),(.070,-.066),(.150,-.082),(.230,-.074),(.310,-.040),(.375,.018),(.420,.090)]; F2=[(.010,.034),(.075,.010),(.145,-.006),(.220,.000),(.290,.022),(.350,.056),(.415,.094)]; lam_mao(g,M,W,F1,F2,.045,.014,'azul','aco',.30)
        for e in(-1,1): risco3(g,M(0,.045+.008*e,0),M(0,e,0),M(1,0,0),[(u*(1 if (e*s)>0 else -1),f) for f,u in((.02,.012),(.08,-.010),(.15,-.024),(.22,-.018),(.285,.004))],'ouro',.014,.008,W)
        for f,u in((.120,-.044),(.190,-.046),(.255,-.030)): chapa(g,M(f,.058,u),M(0,1,0),M(1,0,0),estrela(.015,.005),'ouro',.004,W)
        caixa(g,M(-.030,.040,0),M(.060,0,0),M(0,.014,0),M(0,0,.036),'azul2',W); o=M(-.022,.060,0); chapa(g,o,M(.1,1,0),M(1,0,0),estrela(.092,.044,5),'ouro',.012,W); chapa(g,o+M(0,.011,0),M(.1,1,0),M(1,0,0),estrela(.072,.033,5),'gema',.020,W)
    return g,dict(BASE,**PELE,azul=(38,58,150),azul2=(26,36,96),forro=(22,28,70),calca=(34,50,128),gema=(56,150,255),aco=(210,224,246),ouro2=(190,136,48),tiraV=(200,60,50)),dict(METAL,ouro=.75,ouro2=.6),dict(BR,gema=.8)
# ------------------------------------------------ 6. Loba Branca
def juba(c):
    """cabelo solto, grande e ondulado, com mechas brancas"""
    c.calota('cabelo',lambda C:(C[:,2]>.147+.34*np.maximum(0,-C[:,1]-.03)-.20*np.maximum(0,np.abs(C[:,0])-.040))|((C[:,1]>.020)&(C[:,2]>.030)),.008,.86)
    def W(P):
        Q,_=curva(np.asarray(P,float),8)
        def w(u): z=np.interp(np.atleast_1d(u),np.linspace(0,1,len(Q)),Q[:,2]); y=np.interp(np.atleast_1d(u),np.linspace(0,1,len(Q)),Q[:,1]); a=sm((.17-z)/.16)*sm((y-.02)/.08); k=sm((-.02-z)/.20); return {'head':1-a,'cab2':a*(1-k),'cab3':a*k}
        return w
    for s in(-1,1):
        P=[c.sup(x*s,z,.002) for x,z in((-.004,.166),(.022,.1735),(.046,.168),(.064,.153))]+[A(.0785*s,-.020,.126)]; c.fio(P,.0165,.010,'cabelo',n=7,perfil=(.5,1.,1.1,1.1,1.,.5))
    L=[  # raiz x,y,z | alto | meio | fundo | ponta | largura, cor
      (.020,-.070,.190,.030,.060,.262,.050,.190,.130,.040,.215,-.12,.060,.250,-.34,.052,0),(.045,-.066,.180,.080,.030,.245,.120,.150,.130,.125,.190,-.10,.095,.235,-.33,.052,1),(.064,-.050,.165,.112,.010,.205,.160,.110,.090,.170,.165,-.08,.160,.230,-.26,.046,0),(.074,-.020,.140,.118,.045,.150,.155,.110,.020,.150,.150,-.15,.175,.200,-.31,.042,0),
      (.050,.020,.225,.075,.110,.230,.085,.190,.05,.080,.200,-.17,.120,.250,-.37,.055,2),(.078,.010,.105,.105,.060,.080,.120,.110,-.03,.110,.140,-.17,.090,.190,-.35,.042,0)]
    for s in(-1,1):
        for i,(a,b,d,e,f,h,i1,j,k,l,m,n,o,p,q,w,cor) in enumerate(L):
            P=[(a*s,b,d),(e*1.10*s,f,h+.012),(i1*1.12*s,j+.030,k),((l+.018)*1.10*s,m+.065,n),(o*1.1*s,p+.070,q-.06)]; cl=('cabelo','mecha','branco')[cor if not(cor==2 and s>0) else 0]
            if i==2 and s>0: cl='branco'
            c.fio(P,w,.028,cl,n=10,fora=(s*.8,.6,.35),perfil=(.45,.95,1.1,.92,.95,.60,.08),W=W(P),topo=1.25)
        P=[(.072*s,-.045,.140),(.100*s,-.030,.090),(.104*s,-.040,.000),(.088*s,-.050,-.070)]; c.fio(P,.020,.014,'cabelo',n=7,W={'head':1.},perfil=(.5,1.,1.,.8,.1))
    P=[(0,.02,.245),(0,.130,.225),(0,.215,.05),(0,.250,-.15),(0,.310,-.46)]; c.fio(P,.075,.030,'cabelo',n=10,W=W(P),perfil=(.4,.9,1.1,1.,.9,.5,.08),topo=1.2)
    for i in range(3): joia_(c.g,c.m((-.088,-.018,.080-.022*i)),.011,('ouro','contas','ouro')[i],CABE)
def kazl():
    J,zc,z3=medidas(); zb=.33; zt=z3-.075; zg=z3+.095; g=base([alt(zc),alt(zt),perna(zb),alt(zg)]+braco(J['lowerarm_l'][0]+.075)+decote_v(z3-.01,(.012,.050),zg),lambda x,y,z:'' if (zt+.03<z<zg-.04 and abs(x)<.17 and y>0) or z<zc-.06 and abs(x)<.34 else 'pele'); J=g.J
    c=rosto(g,tipo=1); juba(c); zv=z3-.01; mei=lambda z:.012+.038*(z-zv)/(zg-zv)
    g.casca(lambda C:(C[:,2]<zg)&(C[:,2]>zt)&(np.abs(C[:,0])<J['upperarm_l'][0]-.03)&~((C[:,1]<0)&(C[:,2]>zv)&(np.abs(C[:,0])<.012+.038*(C[:,2]-zv)/(zg-zv))),.012,'colete'); volta(g,centro(g,zt+.006),Z_,.020,'couro3',.008,.013,18)
    for s in(-1,1): frente(g,[(s*mei(z),z) for z in np.linspace(zv,zg-.005,4)],'couro3',.010,.014,.005,2)
    for i in range(4): z=z3-.045+.036*i; [frente(g,[(-.040*s,z-.014),(.040*s,z+.014)],'corda',.011,.017,.006,1) for s in(-1,1)]
    for s in(-1,1): q=noC(g,A(0,0,z3-.060),(s*.2,-1,0),.020); tuboo(g,[q,q+A(s*.006,-.006,-.050)],[.006,.006],'corda',None,5); tuboo(g,[q+A(s*.006,-.006,-.050),q+A(s*.006,-.006,-.085)],[.009,.008],'ouro',pesa(g,q),5)
    for l in 'lr':
        s=lado_s(l); o,X,Zn,q,W=pelo_ombro(g,l,'pele3',(.140,.145,.112),.120,.052,.019,((20,6),(44,8),(66,10),(86,11)),(-160,160),(-.030,0,.0),seed=12)
        if l=='r': 
            o2,X2,Z2,q2,nn,W2=ombro_placa(g,l,(.140,.140,.120),'colete','couro3',40,(.050,0,-.055),(-95,95),(15,88),.022); q3=J['upperarm_r']+A(.040,-.060,.115); lobo_cab(g,q3+A(-.010,-.080,.010),(-.05,-1,-.62),(0,-.35,1),.155,{'clavicle_r':.7,'spine_03':.3},'pele3','pelo2','pupila',0)
            for t in(-60,-20,20,60): tufo(g,q3+A(.055*S(rad(t)),.02,.050*Co(rad(t))),(S(rad(t))*.6,-.2,Co(rad(t))),(S(rad(t))*.6,1,.1),.100,.048,.018,'pele3',{'clavicle_r':.7,'spine_03':.3},1.03,.3)
        cano(g,l,'ante',.30,.97,.012,'couro2','couro3',.014); a,b=J['lowerarm_'+l],J['hand_'+l]; volta(g,a+(b-a)*.56,b-a,.046,'vermelho',.008,.013,10,{'lowerarm_'+l:1.})
        for t in(.44,.66,.78,.88): volta(g,a+(b-a)*t,b-a,.018,'couro3',.009,.015,10,{'lowerarm_'+l:1.},inc=.004)
        pelo_perna(g,l,.20,'pele3',11,.110,.052,2,.018,parte=('lowerarm_','hand_')); punho(g,l)
    # calca vinho bufante com barra de pelo
    J=g.J; g.casca(lambda C:(C[:,2]<zc-.01)&(C[:,2]>zb+.02)&(np.abs(C[:,0])<.34),lambda V:.018+.060*np.exp(-((V[:,2]-(zb+.20))/.11)**2),'vinho')
    for l in 'lr':
        s=lado_s(l)
        pelo_perna(g,l,.16,'pele3',12,.130,.060,2,.055); bota(g,l,zb,'couro2',None,None,.016); solado(g,l,'couro3'); correia_bota(g,l,(.44,.52,.60),'couro3',.020,.022,.005); correia_bota(g,l,(.72,.82,.92),'bota2',.030,.018,.008); tira_pe(g,l,'couro3',-.055,.024); biqueira(g,l,'ouro2')
    for s in(-1,1): R,W=saia(g,zc-.03,.30,'vinho',None,abre=.085,ang=(s*92-55,s*92+55),n=10,m=4,off=.018,pregas=.012,np_=18,inc=.0)
    # faixa verde torcida, cinto, avental de lobo
    for i,(dz,o,e) in enumerate(((.040,.016,.010),(.014,.020,-.012),(-.010,.018,.008))): volta(g,centro(g,zc+dz),Z_,.040,'verde',.016,o,20,inc=e,tom=(1.06,.90,1.)[i])
    pelo_cinta(g,zc+.050,20,'pele3',.050,.036,.014,d=(0,0,.5),abre=.9); cinto(g,zc-.040,.046,'couro',.014,.034,inc=-.006); cinto(g,zc-.040,.010,'couro3',.018,.036,inc=-.006)
    R,W=tabardo(g,zc-.045,.215,.270,.58,'verde',None,off=.040,abre=.07,m=8,ponta=.0); P=Pano(R,W)
    for v in np.linspace(.0,1,8)[:-1]: P.forma(g,1.,v+.07,[(-.019,.20),(.019,.20),(.018,-.025-.03*(int(v*9)%2)),(-.018,-.050+.03*(int(v*9)%2))],'vermelho',.004,1.05 if int(v*9)%2 else .9,.004)
    for u,w_ in((.63,.010),(.69,.010)): P.traco(g,[(u,v) for v in np.linspace(.02,.98,7)],('vermelho','verde2')[u>.65],w_,.006,.006)
    for e in(-1,1):
        for v0 in(.05,.35,.65): P.traco(g,[(.10,v0+(0 if e>0 else .30)),(.35,v0+.15),(.60,v0+(.30 if e>0 else 0))],'verde2',.007,.003)
    orla(g,P,7,'pele3',.995,.100,.050,3)
    pv={'pelvis':1.}; o=noC(g,centro(g,zc-.060),(0,-1,0),.072); f=[(-.085,.060),(.085,.060),(.080,-.045),(0,-.140),(-.080,-.045)]; chapa(g,o,(0,-1,0),Z_,f,'couro3',.010,{'pelvis':.8,'tab1':.2}); aro_(g,o,(0,-1,0),Z_,f,'couro2',.016,.010,{'pelvis':.8,'tab1':.2}); lobo_cab(g,o+A(0,-.018,.000),(0,-1,-.35),(0,-.25,1),.078,{'pelvis':.9,'tab1':.1},'prata','prata2','pupila',1)
    for s,z in((-1,-.05),(1,-.05)):
        q=noC(g,centro(g,zc+z),(s*1.15,-1,0),.070); w={'pelvis':.55,'thigh_'+('l' if s>0 else 'r'):.45}; tuboo(g,[q,q-Z_*.05,q-Z_*.10],[.014,.016,.012],'garra',w,6); [tuboo(g,[q-Z_*(h-.007),q-Z_*(h+.007)],[.019,.019],'couro3',w,6) for h in(.012,.070)]; [tufo(g,q-Z_*.10+A(d*.008,0,0),(0,-1,0),-Z_+A(d*.15,0,0),.110,.018,.012,'pele3',w,1+.1*d,.1) for d in(-1,0,1)]
    q,d,x,W=bolsa_couro(g,-82,zc-.120)
    # capa de pelo
    R,W=capa(g,'pele3',1.00,.20,.40,None,forro='forro',m=7,n=10,z0=z3+.135,off=.055,esp=.022,pregas=.014,abraca=.7); P=Pano(R,W); rg=np.random.default_rng(8)
    for i in range(7):
        u=.02+.142*i; n=5+i//2+(i%2)
        for j in range(n): v=(j+.5)/n; tufo(g,P.p(u,v,.0),P.nor(u,v),-Z_+rg.normal(0,.13,3)*A(1,.3,0),.225,.070+.008*i/2,.022,'pele3',P.w(u,v),(.94,1.06,1.)[(i+j)%3],.34,ns=3)
    for s in(0,1):
        for i in range(8): u=.04+.12*i; tufo(g,P.p(u,s,.0),P.nor(u,s),A((2*s-1)*.6,-.15,-1),.180,.064,.018,'pele3',P.w(u,s),(1.05,.94)[i%2],.15,ns=3)
    garras_osso(g,'luva')
    return g,dict(BASE,**PELE,branco=(214,204,196),pele3=(230,220,204),pelo2=(196,184,170),forro=(104,96,96),colete=(98,66,56),couro3=(164,112,66),corda=(206,156,96),verde=(104,150,92),verde2=(70,112,72),vermelho=(206,58,42),vinho=(116,38,52),bota2=(104,74,58),prata=(168,170,180),prata2=(120,122,134),goela=(54,20,26),ouro2=(214,160,80)),dict(ouro=.7,ouro2=.5,prata=.7,prata2=.6),BR
def bolsa_couro(g,ang,z):
    d=A(S(rad(ang)),-Co(rad(ang)),0); q=g.c.raio(centro(g,z),d,.040)[0]; W={'pelvis':.7,'thigh_l' if d[0]>0 else 'thigh_r':.3}; bloco(g,q,d,Z_,.062,.062,.052,'couro',BOLSO,W); bloco(g,q+Z_*.024+d*.008,d,Z_,.066,.044,.054,'couro2',BOLSO,W); botao(g,q+d*.066-Z_*.008,d,.012,'ouro',W); return q,d,un(np.cross(Z_,d)),W
# ------------------------------------------------ 7. Garra da Alcateia
def kazh():
    J,zc,z3=medidas(); zb=.37; zg=z3+.110; g=base([alt(zc),perna(zb),alt(zg)]+braco(J['lowerarm_l'][0]+.075),lambda x,y,z:'' if z<zg-.04 and abs(x)<.18 else 'pele'); J=g.J
    c=rosto(g); puxado(c); rabo(c,'panoV','couro2'); corset(g,'malha',zg,zc-.06,cfun=lambda c:'verm' if c[1]<0 and c[2]>z3-.050+abs(c[0])*.55 and abs(c[0])<.155 else 'malha' if abs(c[0])<.105 and c[1]<0 else 'couro2'); ilhos(g,lambda z:.108,zc+.04,zg-.10,6,'corda',.020,.014)
    for i in range(7): z=zc+.03+.033*i; frente(g,[(-.095,z+.010),(-.048,z-.010),(0,z+.010),(.048,z-.010),(.095,z+.010)],'malha2',.006,.011,.003,1)
    for i,(hw,z0,z1,cl) in enumerate(((.150,z3+.105,z3-.035,'prata'),)):
        f=[(-.150,.085),(-.060,.060),(.060,.060),(.150,.085),(.120,.010),(.050,-.060),(0,-.085),(-.050,-.060),(-.120,.010)]; P=np.array([g.c.raio(A(x*.5,.01,z3+.02+z),A(x*.5,-.11,0),.018)[0] for x,z in f]); friso(g,P,(0,.05,z3),'prata',.022,None,1,.010)
    o=noC(g,A(0,0,z3-.130),(0,-1,0),.018); chapa(g,o,(0,-1,0),Z_,[(-.034,.075),(.034,.075),(.030,-.030),(0,-.070),(-.030,-.030)],'verm',.010); aro_(g,o,(0,-1,0),Z_,[(-.038,.078),(.038,.078),(.034,-.032),(0,-.076),(-.034,-.032)],'prata',.014,.010)
    lobo_cab(g,noC(g,A(0,0,z3+.020),(0,-1,0),.040),(0,-1,-.12),Z_,.100,{'spine_03':1.},'prata','prata2','olhof'); cachecol(g,'panoV')
    for l in 'lr':
        s=lado_s(l); pelo_ombro(g,l,'pelo',(.140,.136,.108),.100,.046,.017,((62,9),(86,12)),seed=3); ombro_placa(g,l,(.140,.140,.116),'verm','prata',34,(.034,0,-.030),(-98,98),(10,88),.024); o,X,Zn,q,nn,W=ombro_placa(g,l,(.140,.144,.106),'verm','prata',18,(-.016,0,.026),(-105,105),(0,84),.026)
        a=q(50,0); d=un(nn(50,0)); tuboo(g,[a-d*.012,a+d*.012],[.046,.042],'prata',W,7); espinho(g,a,a+d*.155+Z_*.02,.038,'prata',W,6,None,.05)
        for t in(-45,45): botao(g,q(56,t),nn(56,t),.014,'prata',W)
        b0=q(20,180); b1=b0+A(-s*.006,-.010,.150); R=[[b0+Y_*y*w+Z_*0+A(0,0,0) for y in(-1,1)] for w in(0,)]; V=np.array([b0+A(s*.030,-.085,-.030),b0+A(s*.030,.085,-.030),b0+A(-s*.012,.070,.075),b0+A(-s*.030,.060,.135),b0+A(-s*.012,0,.085),b0+A(-s*.030,-.060,.135),b0+A(-s*.012,-.070,.075)]); V=np.vstack([V,V+A(s*.022,0,.004)]); n=7; g.poe(V,vira_(V,[tuple(range(n)),tuple(range(n,2*n))[::-1]]+[(i,(i+1)%n,(i+1)%n+n,i+n) for i in range(n)]),'prata',W)
        for a_,e_ in((0,-.004),(n,.004)): Q=V[a_:a_+n]; m_=Q.mean(0); g.poe((Q-m_)*A(.74,.74,.74)+m_+A(s*e_,0,0),[tuple(range(n))],'verm',W)
        p=o+A(-s*.085,-.100,.020); corrente(g,[p,p+A(0,-.010,-.060),p+A(0,-.004,-.130)],'prata',.0085,.046,{'clavicle_'+l:.8,'spine_03':.2})
        cano(g,l,'ante',.24,.97,.014,'couro2','couro',.016,abre=.006); q,U,N,W=placa_braco(g,l,.48,.050,.082,'verm','prata',((-.9,.55),(-.5,1),(.5,1),(.9,.55),(.8,-.8),(0,-1.1),(-.8,-.8)),.018,.018); punho(g,l); a,b=J['lowerarm_'+l],J['hand_'+l]; volta(g,a+(b-a)*.90,b-a,.024,'couro',.008,.016,10,{'lowerarm_'+l:1.})
    calca(g,zb); R,W=saia(g,zc-.03,.34,'malha',None,ang=(36,324),abre=.035,n=18,m=4,off=.012)
    for a0,a1 in((28,152),(-152,-28)):
        for cp,of,ab,pl in((.33,.018,.075,1),(.19,.030,.056,0)):
            R,W=saia(g,zc-.02,lambda a,cp=cp:cp+.03*abs(S(rad(a))),'verm','prata',.024,ab,(a0,a1),6,3,of); P=Pano(R,W); [P.forma(g,1-.050/cp,v,[(.011*Co(u),.011*S(u)) for u in(TAU*k/6 for k in range(6))],'prata',.010) for v in(.08,.5,.92)]
            P.traco(g,[(u,.02) for u in(.1,.5,.95)],'prata',.018,.006); P.traco(g,[(u,.98) for u in(.1,.5,.95)],'prata',.018,.006); pl and orla(g,P,9,'pelo',.95,.095,.048)
    R,W=tabardo(g,zc-.01,.150,.180,.56,'verm','prata',.018,tras=1,off=.036,abre=.05,ponta=.08,ossos=('tbt1','tbt2')); P=Pano(R,W); P.forma(g,.86,.5,estrela(.022,.014),'prata',.008)
    R,W=tabardo(g,zc-.01,.145,.165,.50,'verm','prata',.018,off=.044,abre=.055,ponta=.06); P=Pano(R,W)
    for v in(.28,.72): P.forma(g,.84,v,[(.013*Co(u),.013*S(u)) for u in(TAU*k/6 for k in range(6))],'prata',.012)
    cinto(g,zc+.030,.030,'couro2',.012,.018); cinto(g,zc-.004,.040,'couro',.014,.024); cinto(g,zc-.036,.024,'corda',.012,.026,inc=.008); pv={'pelvis':1.}; o=noC(g,centro(g,zc-.004),(0,-1,0),.058); chapa(g,o,(0,-1,0),Z_,[(r_*Co(a),r_*S(a)) for a,r_ in((TAU*i/12+TAU/24,(.060,.076)[i%2]) for i in range(12))],'prata',.014,pv); aro_(g,o+A(0,-.008,0),(0,-1,0),Z_,[(.044*Co(a),.044*S(a)) for a in(TAU*i/8 for i in range(8))],'prata2',.012,.008,pv); espinho(g,o+A(0,-.008,0),o+A(0,-.048,0),.026,'prata',pv,4,None,.1)
    o=noC(g,centro(g,zc-.040),(-.50,-1,0),.070); w={'pelvis':.55,'saiaF':.2,'thigh_r':.25}
    for dx,cl in((-.020,'contas'),(.016,'contas')): tuboo(g,[o+A(dx,0,.02),o+A(dx,-.006,-.11)],[.007,.007],'corda',w,5); joia_(g,o+A(dx,-.006,-.040),.016,cl,w)
    q=o+A(.0,-.014,-.125); ro=lambda r,n=10:[(r*Co(a),r*S(a)) for a in(TAU*i/n for i in range(n))]; chapa(g,q,(-.3,-1,0),Z_,ro(.044),'prata2',.006,w); aro_(g,q,(-.3,-1,0),Z_,ro(.044),'prata',.011,.010,w); X=un(np.cross(Z_,A(-.3,-1,0))); [chapa(g,q+X*x+Z_*z+A(-.003,-.009,0),(-.3,-1,0),Z_,ro(r_,6),'prata',.005,w) for x,z,r_ in((0,-.008,.015),(-.018,.010,.007),(-.006,.019,.007),(.008,.019,.007),(.020,.008,.007))]
    for dx,L in((-.045,.20),(-.020,.235),(.030,.19)): dente_pend(g,o+A(dx,-.004,-.10 if dx<0 else -.13),L-.09,W=w,r=.017,laco='corda')
    bolsa_xama(g,-76,zc-.085)
    for l in 'lr':
        s=lado_s(l); pelo_perna(g,l,.20,'pelo',12,.105,.048,2,.022); bota(g,l,zb-.02,'couro2',None,None,.016); solado(g,l); correia_bota(g,l,(.45,.58,.70,.82),'couro',.022,.020,.006); f=greva(g,l,'couro2','couro',.34,.90,.016,lb=.012); q,d,W=f(.58,10*s,.034); fo=[(-.050,.085),(0,.105),(.050,.085),(.036,-.085),(0,-.105),(-.036,-.085)]; chapa(g,q,d,Z_,fo,'verm',.020,W,base=.030); aro_(g,q+d*.002,d,Z_,fo,'prata',.020,.012,W)
        x=un(np.cross(Z_,d)); [espinho(g,q+x*e*.045+Z_*.080,q+x*e*.105+Z_*.110,.018,'prata',W,5) for e in(-1,1)]; [botao(g,q+x*e*.022+Z_*z+d*.014,d,.008,'prata',W) for e in(-1,1) for z in(.045,-.045)]
        b=J['foot_'+l]; wf={'foot_'+l:1.}; o=A(b[0]+.002*s,b[1]-.090,.112); chapa(g,o,(0,-.75,1),(0,1,.75),[(-.050,.050),(.050,.050),(.046,-.030),(0,-.062),(-.046,-.030)],'verm',.014,wf,base=.030); aro_(g,o,(0,-.75,1),(0,1,.75),[(-.050,.050),(.050,.050),(.046,-.030),(0,-.062),(-.046,-.030)],'prata',.016,.010,wf); espinho(g,o+A(0,-.010,.010),o+A(0,-.060,.075),.022,'prata',wf,5); biqueira(g,l,'couro2')
    for l in 'lr':   # cabeca de lobo com duas garras de aco
        M,W,s=arm(l); lobo_cab(g,M(-.020,.066,0),M(1,-.10,0),M(0,1,0),.085,W,'prata','prata2','olhof')
        for e in(-1,1): espinho(g,M(-.060,.062,e*.040),M(-.120,.095,e*.066),.020,'prata2',W,4)
        for u in(-.030,.030):
            fh=[(.020,.040),(.085,.050),(.150,.054),(.220,.042),(.290,.010),(.350,-.046)]; Q,_=curva(np.array([M(f,h,u*(1+.9*f)) for f,h in fh]),2); n=len(Q); w=np.interp(np.linspace(0,1,n),[0,.25,.6,.85,1],[.024,.026,.020,.011,.001]); d=np.gradient(Q,axis=0); d/=np.linalg.norm(d,axis=1,keepdims=True); U=A(0,0,1); R=[]
            for p,dd,ww in zip(Q,d,w): h=np.cross(dd,U); h*=np.sign(h@M(0,1,0)); R.append([p+h*ww,p+U*ww*.55,p-h*ww,p-U*ww*.55])
            V,F=grade(R,1); F=vira_(V,F+[(0,1,2,3),tuple(4*(n-1)+i for i in range(4))]); g.poe(V,F,'aco',W,[(1.1,.9,.85,1.)[i%4] for i in range(len(F))])
            for e in(-1,1): risco3(g,M(0,0,0),M(0,0,e),M(1,0,0),[(0,0),(1,0)],'verm',.001,.001,W) if 0 else g.poe(np.array([Q[i]+U*e*(w[i]*.55+.002)+np.cross(d[i],U)*k_*w[i]*.42 for i in range(1,n-3) for k_ in(-1,1)]),[(2*i,2*i+1,2*i+3,2*i+2) for i in range(n-5)],'rubro',W)
            tuboo(g,[Q[0]-d[0]*.02,Q[0]+d[0]*.030],[.034,.032],'prata2',W,6)
    return g,dict(BASE,**PELE,malha=(58,58,64),malha2=(92,92,100),verm=(160,24,38),rubro=(190,28,40),panoV=(172,34,40),prata=(168,164,174),prata2=(112,110,122),aco=(214,214,224),olhof=(255,210,50),goela=(60,16,24),corda=(198,146,86),calca=(76,62,58),bolsa=(160,108,62),erva=(92,150,60)),dict(METAL,prata=.75,prata2=.6,verm=.25,ouro=.7),dict(BR,olhof=.9)
SKINS={k:v for k,v in list(globals().items()) if k in('kaz0','kaz','kazr','kazc','kaze','kazl','kazh') and callable(v)}
