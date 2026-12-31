"""BASE DOS QUADRUPEDES (montarias novas). Um bicho = tabela de volumes anatomicos -> UMA malha facetada -> pele nos ossos.
Frente = -y, x>0 = lado E (esquerdo do bicho), chao z=0. Nada aqui e do cavalo: ver cavalo6.py.
 Loft  : volume ao longo de uma linha no plano y-z, com estacoes (y,z, frente/cima, tras/baixo, meia largura, x)
 Elip  : musculo; Elip(...,tira=1) cava um sulco
 malha : soma suave -> marching cubes -> filtro de normais (vira plano talhado) -> reducao -> espelho
 pesos : cada volume conhece seus ossos; o vertice herda dos volumes mais perto
 Pecas : junta malha + arreio + mechas numa lista so de vertices, a mesma em todo quadro"""
import sys; sys.dont_write_bytecode=True
import bpy,bmesh,math,os,json,hashlib,numpy as np
from mathutils.bvhtree import BVHTree
from mathutils import Vector
A=lambda *a:np.array(a,float); TAU=math.tau; rad=math.radians
def sm(x): x=np.clip(x,0,1); return x*x*(3-2*x)
def curva(P,n):
    """Catmull-Rom por linhas de estacoes; devolve estacoes e o indice t de cada uma"""
    P=np.asarray(P,float); Q=np.vstack([2*P[0]-P[1],P,2*P[-1]-P[-2]]); o=[]; T=[]
    for i in range(len(P)-1):
        a,b,c,d=Q[i:i+4]
        for j in range(n): u=j/n; o.append(.5*((2*b)+(c-a)*u+(2*a-5*b+4*c-d)*u*u+(3*b-a-3*c+d)*u**3)); T.append(i+u)
    return np.array(o+[P[-1]]),np.array(T+[len(P)-1.])
class Loft:
    def __init__(s,est,ossos,k=.03,pot=2.2,cap=.6,n=4,tau=1.):
        """ossos = [nome0,(t,larg,nome1),...]: troca de osso na estacao t, numa faixa larg"""
        E=[tuple(e)+((0,) if len(e)==5 else ()) for e in est]; s.S,s.T=curva(E,n); s.S[:,2:5]=np.maximum(s.S[:,2:5],.004); s.ossos=ossos; s.k=k; s.p=pot; s.tira=0; s.tau=tau
        d=np.gradient(s.S[:,:2],axis=0); d/=np.linalg.norm(d,axis=1,keepdims=True); s.N=np.stack([d[:,1],-d[:,0]],1); s.D=d; s.cap=cap
        m=s.S[:,2:5].max()+.0; s.lo=np.r_[s.S[:,5].min()-m,s.S[:,:2].min(0)-m]; s.hi=np.r_[s.S[:,5].max()+m,s.S[:,:2].max(0)+m]
    def acha(s,P):
        Y=P[:,1:3]; B=np.full(len(P),9e9); T=np.zeros(len(P)); I=np.zeros(len(P),int)
        for i in range(len(s.S)-1):
            a=s.S[i,:2]; ab=s.S[i+1,:2]-a; h=np.clip((Y-a)@ab/(ab@ab),0,1); q=((Y-a-h[:,None]*ab)**2).sum(1); m=q<B; B[m]=q[m]; T[m]=h[m]; I[m]=i
        return I,T
    def __call__(s,P):
        I,h=s.acha(P); h=h[:,None]; L=s.S[I]*(1-h)+s.S[I+1]*h; N=s.N[I]*(1-h)+s.N[I+1]*h; N/=np.linalg.norm(N,axis=1,keepdims=True); D=np.stack([-N[:,1],N[:,0]],1)
        v=P[:,1:3]-L[:,:2]; u=(v*N).sum(1); a=(v*D).sum(1); x=P[:,0]-L[:,5]; r=np.where(u>0,L[:,2],L[:,3]); c=s.cap*np.minimum(np.minimum(L[:,2],L[:,3]),L[:,4]); p=s.p
        k=((np.abs(u)/r)**p+(np.abs(x)/L[:,4])**p+(np.abs(a)/c)**p)**(1/p); n=np.sqrt(u*u+x*x+a*a); return np.where(k>1e-3,n*(1-1/np.maximum(k,1e-3)),-np.minimum(r,L[:,4]))
    def w(s,P):
        I,h=s.acha(P); t=s.T[I]+h*(s.T[I+1]-s.T[I]); r={s.ossos[0]:np.ones(len(P))}
        for q,l,n in s.ossos[1:]:
            b=sm((t-q)/l+.5); r={m:v*(1-b) for m,v in r.items()}; r[n]=r.get(n,0)+b
        return r
class Elip:
    def __init__(s,c,e,ossos=None,giro=0,k=.03,tira=0,yaw=0,tau=1.):
        """giro = em volta do x (graus, + levanta a frente), yaw = em volta do z"""
        s.c=A(*c); s.e=A(*e); s.ossos=ossos; s.k=k; s.tira=tira; s.R=rx(-giro)[:3,:3]@rz(yaw)[:3,:3]; s.tau=tau; m=max(e); s.lo=s.c-m; s.hi=s.c+m
    def __call__(s,P):
        v=(P-s.c)@s.R; q=v/s.e; k=np.sqrt((q*q).sum(1)); n=np.sqrt((v*v).sum(1)); return np.where(k>1e-3,n*(1-1/np.maximum(k,1e-3)),-min(s.e))
    def w(s,P): return {n:np.full(len(P),float(v)) for n,v in s.ossos.items()}
def rx(g):
    c,s=math.cos(rad(g)),math.sin(rad(g)); return A((1,0,0,0),(0,c,-s,0),(0,s,c,0),(0,0,0,1))
def rz(g):
    c,s=math.cos(rad(g)),math.sin(rad(g)); return A((c,-s,0,0),(s,c,0,0),(0,0,1,0),(0,0,0,1))
def ry(g):
    c,s=math.cos(rad(g)),math.sin(rad(g)); return A((c,0,s,0),(0,1,0,0),(-s,0,c,0),(0,0,0,1))
def tr(v): m=np.eye(4); m[:3,3]=v; return m
def em(p,M): return tr(p)@M@tr(-A(*p))
class Corpo:
    """vol: volumes do lado x>=0 (o outro lado e espelho). Ossos com '#' no nome viram E ou D pelo lado."""
    def __init__(s,vol): s.vol=vol
    def campo(s,P):
        P=np.array(P,float); P[:,0]=np.abs(P[:,0]); d=np.full(len(P),.5)
        for i,v in enumerate(s.vol):
            m=np.all((P>v.lo-.09)&(P<v.hi+.09),1)
            if not m.any(): continue
            e=v(P[m]); q=d[m]
            if v.tira: e=-e; w=np.maximum(v.k-np.abs(q-e),0)/v.k; d[m]=np.maximum(q,e)+w*w*v.k*.25
            else: w=np.maximum(v.k-np.abs(q-e),0)/v.k; d[m]=np.minimum(q,e)-w*w*v.k*.25
        return d
    def normal(s,P,h=.004): return (lambda g:g/np.maximum(np.linalg.norm(g,axis=1,keepdims=True),1e-9))(np.stack([s.campo(P+e)-s.campo(P-e) for e in np.eye(3)*h],1))
    def raio(s,o,d,off=0,mx=.45,n=90):
        """de dentro para fora: ponto onde a reta sai do corpo, mais uma folga"""
        o=np.asarray(o,float).reshape(-1,3); d=np.asarray(d,float).reshape(-1,3); d=d/np.linalg.norm(d,axis=1,keepdims=True); o=np.broadcast_to(o,d.shape); T=np.linspace(0,mx,n)
        F=s.campo((o[:,None]+d[:,None]*T[None,:,None]).reshape(-1,3)).reshape(len(o),n)-off; r=np.empty(len(o))
        for i in range(len(o)):
            f=F[i]; j=np.where((f[:-1]<0)&(f[1:]>=0))[0]; j=j[0] if len(j) else 0; r[i]=T[j]+(T[j+1]-T[j])*np.clip(-f[j]/(f[j+1]-f[j]+1e-9),0,1)
        return o+d*r[:,None]
    def pesos(s,P,tau=.016):
        P=np.asarray(P,float); Q=P.copy(); Q[:,0]=np.abs(Q[:,0]); lado=np.where(P[:,0]>=0,1.,0.); W={}; tot=np.zeros(len(P)); dm=np.min([v(Q) for v in s.vol if not v.tira],0)
        for v in s.vol:
            if v.tira: continue
            g=np.exp(-np.maximum(v(Q)-dm,0)/(tau*v.tau)); g[g<1e-3]=0; tot+=g
            for n,q in v.w(Q).items():
                if '#' in n:
                    W[n.replace('#','E')]=W.get(n.replace('#','E'),0)+g*q*lado; W[n.replace('#','D')]=W.get(n.replace('#','D'),0)+g*q*(1-lado)
                else: W[n]=W.get(n,0)+g*q
        return {n:q/tot for n,q in W.items()}
    def malha(s,h,tris,peso=None,sig=.35,it=14,cache=None):
        """tris = triangulos do corpo inteiro; peso(P) 0..1: onde guardar mais detalhe"""
        ch=hashlib.md5((repr([(v.__dict__ if not isinstance(v,Loft) else (v.S.tolist(),v.k,v.p,v.cap)) for v in s.vol])+repr((h,tris,sig,it))+(repr(peso.__code__.co_consts)+repr(peso.__code__.co_code) if peso else '')).encode()).hexdigest()[:12]; f=f'{cache}_{ch}.npz' if cache else None
        if f and os.path.exists(f): z=np.load(f); return z['v'],z['f']
        from skimage.measure import marching_cubes
        lo=np.min([v.lo for v in s.vol if not v.tira],0)-.03; hi=np.max([v.hi for v in s.vol if not v.tira],0)+.03; lo[0]=-2*h; ax=[np.arange(lo[i],hi[i],h) for i in range(3)]; G=np.stack(np.meshgrid(*ax,indexing='ij'),-1); sh=G.shape[:3]; d=s.campo(G.reshape(-1,3)).reshape(sh)
        V,F,_,_=marching_cubes(d,0,spacing=(h,)*3); V=V+lo; V,F=talha(V,F,sig,it)
        c=V[F].mean(1); n=np.cross(V[F[:,1]]-V[F[:,0]],V[F[:,2]]-V[F[:,0]])
        if ((s.campo(c+n/np.maximum(np.linalg.norm(n,axis=1,keepdims=True),1e-9)*h)-s.campo(c)).mean()<0): F=F[:,::-1]
        bm=bmesh.new(); vs=[bm.verts.new(p) for p in V]
        for a in F:
            try: bm.faces.new([vs[i] for i in a])
            except ValueError: pass
        bmesh.ops.bisect_plane(bm,geom=bm.verts[:]+bm.edges[:]+bm.faces[:],plane_co=(0,0,0),plane_no=(1,0,0),clear_inner=True); bmesh.ops.remove_doubles(bm,verts=bm.verts[:],dist=h*.05)
        # joga fora ilhas soltas
        bm.verts.ensure_lookup_table(); vis=set(); best=[]
        for v0 in bm.verts:
            if v0 in vis: continue
            p=[v0]; vis.add(v0); g=[]
            while p:
                v=p.pop(); g.append(v)
                for e in v.link_edges:
                    q=e.other_vert(v)
                    if q not in vis: vis.add(q); p.append(q)
            if len(g)>len(best): best=g
        b=set(best); bmesh.ops.delete(bm,geom=[v for v in bm.verts if v not in b],context='VERTS')
        me=bpy.data.meshes.new('t'); bm.to_mesh(me); bm.free(); o=bpy.data.objects.new('t',me); bpy.context.scene.collection.objects.link(o); m=o.modifiers.new('d','DECIMATE'); m.ratio=tris/2/len(me.polygons); m.use_collapse_triangulate=True
        if peso is not None:
            P=np.array([v.co for v in me.vertices]); g=o.vertex_groups.new(name='g'); [g.add([i],float(1-q),'REPLACE') for i,q in enumerate(np.clip(peso(P),0,1))]; m.vertex_group='g'; m.vertex_group_factor=1.
        dg=bpy.context.evaluated_depsgraph_get(); ev=o.evaluated_get(dg); m2=ev.to_mesh(); bm=bmesh.new(); bm.from_mesh(m2); ev.to_mesh_clear(); bpy.data.objects.remove(o)
        for v in bm.verts:
            if abs(v.co.x)<h*.8 and any(e.is_boundary for e in v.link_edges): v.co.x=0
        g=bmesh.ops.duplicate(bm,geom=bm.verts[:]+bm.edges[:]+bm.faces[:])['geom']; ff=[x for x in g if isinstance(x,bmesh.types.BMFace)]
        for x in g:
            if isinstance(x,bmesh.types.BMVert): x.co.x*=-1
        bmesh.ops.reverse_faces(bm,faces=ff); bmesh.ops.remove_doubles(bm,verts=bm.verts[:],dist=1e-4); bm.verts.index_update(); V=np.array([v.co for v in bm.verts]); F=np.array([[v.index for v in a.verts] for a in bm.faces]); bm.free()
        if f: np.savez(f,v=V,f=F)
        return V,F
def talha(V,F,sig,it):
    """filtro bilateral das normais: areas quase planas viram um plano so, a quina entre musculos fica viva"""
    from scipy.sparse import coo_matrix
    nf=len(F); e=np.sort(np.vstack([F[:,[0,1]],F[:,[1,2]],F[:,[2,0]]]),1); i=np.tile(np.arange(nf),3); k=e[:,0].astype(np.int64)*len(V)+e[:,1]; o=np.argsort(k,kind='stable'); k=k[o]; i=i[o]; s=np.where(k[:-1]==k[1:])[0]; a,b=i[s],i[s+1]
    vf=coo_matrix((np.ones(3*nf),(F.ravel(),np.repeat(np.arange(nf),3))),shape=(len(V),nf)).tocsr(); gr=np.maximum(vf.sum(1).A1 if hasattr(vf.sum(1),'A1') else np.asarray(vf.sum(1)).ravel(),1)
    def nor(V): n=np.cross(V[F[:,1]]-V[F[:,0]],V[F[:,2]]-V[F[:,0]]); l=np.linalg.norm(n,axis=1,keepdims=True); return n/np.maximum(l,1e-12),l[:,0]/2
    N,ar=nor(V)
    for _ in range(it):
        w=np.exp(-((N[a]-N[b])**2).sum(1)/sig**2); M=N*ar[:,None]
        for c in range(3): M[:,c]+=np.bincount(a,w*N[b,c]*ar[b],nf)+np.bincount(b,w*N[a,c]*ar[a],nf)
        N=M/np.maximum(np.linalg.norm(M,axis=1,keepdims=True),1e-12)
    for _ in range(12):
        c=V[F].mean(1); D=np.zeros_like(V)
        for j in range(3): q=N*((c-V[F[:,j]])*N).sum(1,keepdims=True); [np.add.at(D[:,x],F[:,j],q[:,x]) for x in range(3)]
        V=V+D/gr[:,None]
    return V,F
# ---------- pecas
class Pecas:
    """tudo que o bicho tem, numa malha so: V vertices em descanso, F faces, C classe, T tom (volume pintado), W pesos"""
    def __init__(s,corpo): s.c=corpo; s.V=[]; s.F=[]; s.C=[]; s.T=[]; s.W=[]; s.n=0; s.vivos=[]
    def poe(s,V,F,cl,W=None,tom=1.):
        """W: None = herda do corpo; dict osso->peso (numero ou lista); cl: nome ou lista por face"""
        V=np.asarray(V,float); n=len(V); W=s.c.pesos(V) if W is None else {k:np.broadcast_to(np.asarray(v,float),(n,)) for k,v in W.items()}
        s.V.append(V); s.F+=[tuple(int(i)+s.n for i in f) for f in F]; s.C+=[cl]*len(F) if isinstance(cl,str) else list(cl); s.T+=[tom]*len(F) if np.isscalar(tom) else list(tom); s.W.append(W); a=s.n; s.n+=n; return a,a+n
    def fecha(s):
        s.V=np.vstack(s.V); s.ossos=sorted({k for w in s.W for k in w}); s.M=np.zeros((s.n,len(s.ossos))); a=0
        for w in s.W:
            n=len(next(iter(w.values())))
            for k,v in w.items(): s.M[a:a+n,s.ossos.index(k)]=v
            a+=n
        s.M/=s.M.sum(1,keepdims=True); s.T=np.array(s.T,float)
    def pele(s,B):
        H=np.c_[s.V,np.ones(s.n)]; o=np.zeros((s.n,3))
        for j,k in enumerate(s.ossos):
            m=s.M[:,j]>1e-5; o[m]+=s.M[m,j:j+1]*(H[m]@B[k][:3].T)
        return o
    def sombra(s,n=40,r=.22,piso=.70,mask=None):
        """oclusao no descanso vai para o tom: vincos e baixo-ventre mais fundos, sem custo no jogo"""
        t=BVHTree.FromPolygons([tuple(v) for v in s.V],s.F); g=np.random.default_rng(3); D=g.normal(size=(n,3)); D/=np.linalg.norm(D,axis=1,keepdims=True)
        for i,f in enumerate(s.F):
            p=s.V[list(f)]; c=p.mean(0); nn=np.cross(p[1]-p[0],p[2]-p[0]); l=np.linalg.norm(nn)
            if l<1e-12: continue
            nn/=l; q=0
            for d in D:
                d=nn+d*.98; h=t.ray_cast(Vector(c+nn*.004),Vector(d).normalized(),r)
                if h[0] is not None: q+=1-h[3]/r
            s.T[i]*=1-(1-piso)*min(1,q/n*1.6)
def grade(P,fecha=0,vira=0):
    """P[i][j] -> vertices e quadrados"""
    P=np.asarray(P,float); a,b=P.shape[:2]; F=[(i*b+j,i*b+(j+1)%b,(i+1)*b+(j+1)%b,(i+1)*b+j) for i in range(a-1) for j in range(b if fecha else b-1)]; return P.reshape(-1,3),[f[::-1] for f in F] if vira else F
def caixa6(c,X,Y,Z):
    c,X,Y,Z=[np.asarray(v,float) for v in(c,X,Y,Z)]; V=[c+a*X+b*Y+d*Z for a in(-1,1) for b in(-1,1) for d in(-1,1)]; F=[(0,1,3,2),(4,6,7,5),(0,4,5,1),(2,3,7,6),(0,2,6,4),(1,5,7,3)]; F=F if np.dot(np.cross(X,Y),Z)>0 else [f[::-1] for f in F]; return V,F
def tubo(P,r,n=5,fecha=0):
    """tubo facetado por pontos"""
    P=np.asarray(P,float); m=len(P); r=np.broadcast_to(r,(m,)); d=np.array([(P[(i+1)%m]-P[i-1]) if fecha else P[min(i+1,m-1)]-P[max(i-1,0)] for i in range(m)]); d/=np.linalg.norm(d,axis=1,keepdims=True); x=np.cross(d[0],(1,0,0) if abs(d[0,0])<.8 else (0,1,0)); R=[]
    for i in range(m): x=x-d[i]*(x@d[i]); x/=np.linalg.norm(x); y=np.cross(d[i],x); R.append([P[i]+(x*math.cos(a)+y*math.sin(a))*r[i] for a in(TAU*(k+.5)/n for k in range(n))])
    if fecha: R.append(R[0])
    V,F=grade(R,1)
    if not fecha: F=F+[tuple(range(n))[::-1],tuple((m-1)*n+k for k in range(n))]
    return V,F
def fita(P,N,L,larg,esp=.006,fecha=0):
    """correia chata: P pontos ja na superficie, N normais, L direcao da largura; canto chanfrado"""
    P,N,L=[np.asarray(v,float) for v in(P,N,L)]; q=[]
    for p,n,l in zip(P,N,L): n=n/np.linalg.norm(n); l=l-n*(l@n); l/=np.linalg.norm(l); q.append([p-l*larg/2-n*.006,p-l*larg*.42+n*esp,p+l*larg*.42+n*esp,p+l*larg/2-n*.006])
    if fecha: q.append(q[0])
    V,F=grade(q); q=np.array(q); 
    if len(q)>1 and np.dot(np.cross(q[0][2]-q[0][1],q[1][1]-q[0][1]),N[0])<0: F=[f[::-1] for f in F]
    return V,F
# ---------- pernas
def liga(a,b,A_,B_,x=0.):
    """matriz do osso cujo descanso vai de a a b (plano y-z) e agora vai de A_ a B_"""
    g=lambda p,q:math.atan2(q[1]-p[1],q[0]-p[0]); t=math.degrees(g(A_,B_)-g(a,b)); return tr((x,A_[0],A_[1]))@rx(t)@tr((0,-a[0],-a[1]))
def dois(a,c,l1,l2,s):
    """joelho de dois ossos no plano (y,z); s=+1 dobra para tras (+y), -1 para frente"""
    a,c=A(*a),A(*c); v=c-a; D=np.linalg.norm(v); D2=min(D,(l1+l2)*.999); u=v/D; n=A(-u[1],u[0]); n=n if n[0]*s>0 else -n; k=np.clip((l1*l1+D2*D2-l2*l2)/(2*l1*D2),-1,1); return a+u*l1*k+n*l1*math.sqrt(1-k*k),D-D2
def tres(a,d,l,ang0,c=1.,mx=165):
    """quadril-soldra-jarrete-boleto: soldra e jarrete dobram juntos (como no bicho real). ang0 = angulos internos de descanso"""
    a,d=A(*a),A(*d); D=np.linalg.norm(d-a)
    def forma(s):
        k,h=min(mx,ang0[0]+s),min(mx,ang0[1]+c*s); p=[A(0,0)]; t=0.; p.append(p[-1]+l[0]*A(math.cos(t),math.sin(t))); t+=rad(180-k); p.append(p[-1]+l[1]*A(math.cos(t),math.sin(t))); t-=rad(180-h); p.append(p[-1]+l[2]*A(math.cos(t),math.sin(t))); return p
    lo,hi=-95.,60.
    for _ in range(40):
        m=(lo+hi)/2
        if np.linalg.norm(forma(m)[3])<D: lo=m
        else: hi=m
    p=forma(lo); e=p[3]; t=math.atan2(d[1]-a[1],d[0]-a[0])-math.atan2(e[1],e[0]); c_,s_=math.cos(t),math.sin(t); r=[a+A(c_*q[0]-s_*q[1],s_*q[0]+c_*q[1]) for q in p]; return r,D-np.linalg.norm(e)
# ---------- mechas (crina, cauda, topete): cada uma e uma corrente propria; a malha nao muda, so os pontos da corrente
def mecha(larg,esp,n,perfil=(.8,1.,1.,.86,.55,.16),crista=.35):
    """seção em telhado, 4 vertices por estacao; devolve faces e os coeficientes (lateral, fora) de cada vertice"""
    u=np.linspace(0,1,n); w=np.interp(u,np.linspace(0,1,len(perfil)),perfil); K=[]
    for i in range(n): a=larg*w[i]; e=esp*(.55+.45*w[i]); K.append([(-a,-e*.35),(-a*.45,e*.8),(a*.38,e),(a,-e*.35)])
    F=[(i*4+j,i*4+(j+1)%4,(i+1)*4+(j+1)%4,(i+1)*4+j) for i in range(n-1) for j in range(4)]+[(3,2,1,0),tuple((n-1)*4+j for j in range(4))]; return np.array(K),F
def veste(K,P,L,N):
    """coloca a mecha na linha P (n,3); L lateral, N para fora"""
    d=np.gradient(P,axis=0); d/=np.maximum(np.linalg.norm(d,axis=1,keepdims=True),1e-9); L=L-d*(L*d).sum(1,keepdims=True); L/=np.maximum(np.linalg.norm(L,axis=1,keepdims=True),1e-9); M=np.cross(d,L); M*=np.sign((M*N).sum(1,keepdims=True)+1e-9); return (P[:,None]+K[...,0:1]*L[:,None]+K[...,1:2]*M[:,None]).reshape(-1,3)
