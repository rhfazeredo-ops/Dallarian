"""Base da forma de urso do Fenric: COPIA enxuta de mont6/base6.py e quad6.py (volumes, malha facetada, mechas, patas, recorte de cor). Nao altera os originais."""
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

"""BASE DOS CANINOS E URSOS: o que lobo, raposa e urso tem em comum (cabeca, cores cortadas na malha, pelo em mechas, arreio, patas, passada).
O bicho (canino6.py, urso6.py) preenche o espaco G com medidas e chama estas funcoes. Partiu das ideias do felino6 (copia propria, para um nao quebrar o outro)."""
from types import SimpleNamespace
S,Co=math.sin,math.cos
OURO=(240,184,62); PRATA=(188,194,216); COURO=(118,72,50); OSSO=(236,224,190); PERG=(236,206,150)
G=SimpleNamespace()
mis=lambda a,b,t:tuple(round(x+(y-x)*t) for x,y in zip(a,b)); esc=lambda c,k:tuple(min(255,round(x*k)) for x in c); un=lambda v:np.asarray(v,float)/max(np.linalg.norm(v),1e-9)
K1={'cabeca':1.}
# ---------------------------------------------------------------- cabeca: quadro proprio (a = para o focinho, b = para cima)
class Cab:
    def __init__(s,HC,HP,HK): s.HC=A(*HC); s.HP=HP; s.HK=HK; s.f=A(-Co(rad(HP)),-S(rad(HP))); s.u=A(-S(rad(HP)),Co(rad(HP))); s.FW=A(0,*s.f); s.UP=A(0,*s.u)
    def hl(s,a,b): q=s.HC+(s.f*a+s.u*b)*s.HK; return float(q[0]),float(q[1])
    def h3(s,x,a,b): return A(x*s.HK,*s.hl(a,b))
    def loft(s,E,**k): K=s.HK; return Loft([(*s.hl(e[0],e[1]),e[2]*K,e[3]*K,e[4]*K)+((e[5]*K,) if len(e)>5 else ()) for e in E],['cabeca'],**k)
    def elip(s,x,a,b,e,giro=0,k=.012,tira=0,yaw=0): return Elip((x*s.HK,*s.hl(a,b)),A(*e)*s.HK,None if tira else dict(K1),giro=s.HP+giro,k=k,tira=tira,yaw=yaw)
    def abx(s,P): return (P[:,1:]-s.HC)@s.f/s.HK,(P[:,1:]-s.HC)@s.u/s.HK,np.abs(P[:,0])/s.HK
def engorda(v,i0,fr,w): v.S[:,2:4]*=1+(fr-1)*sm((v.T-i0)/1.)[:,None]; v.S[:,4]*=1+(w-1)*sm((v.T-i0)/1.); m=v.S[:,2:5].max(); v.lo=np.minimum(v.lo,np.r_[v.S[:,5].min()-m,v.S[:,:2].min(0)-m]); v.hi=np.maximum(v.hi,np.r_[v.S[:,5].max()+m,v.S[:,:2].max(0)+m])
# ---------------------------------------------------------------- recorte das cores (a mancha fica plana e presa na malha)
class PecasQ(Pecas):
    def recorta(s,nf,camadas,passo=.0085):
        s.base=(s.V.copy(),list(s.F)); V=s.V; tri=np.array(s.F[:nf]); L=np.max([np.linalg.norm(V[tri[:,i]]-V[tri[:,(i+1)%3]],axis=1) for i in range(3)],0); par=[];lam=[]
        for n in range(1,40):
            q=np.where(np.clip(np.ceil(L/passo),1,39)==n)[0]
            if not len(q): continue
            g=lambda i,j:(1-(i+j)/n,i/n,j/n); T=[(g(i,j),g(i+1,j),g(i,j+1)) for i in range(n) for j in range(n-i)]+[(g(i+1,j),g(i+1,j+1),g(i,j+1)) for i in range(n) for j in range(n-i-1)]; T=np.array(T); par.append(np.repeat(q,len(T))); lam.append(np.tile(T,(len(q),1,1)))
        par=np.concatenate(par); lam=np.concatenate(lam); cl=np.array([s.C[i] for i in par],object); on=lambda par,lam:np.einsum('nij,njk->nik',lam,V[tri[par]])
        for nome,f,so in camadas:
            P=on(par,lam); u,iv=np.unique(np.round(P.reshape(-1,3),6),axis=0,return_inverse=True); v=f(u)[iv.ravel()].reshape(-1,3); v=np.where(np.abs(v)<1e-7,1e-7,v); pode=np.ones(len(par),bool) if so is None else np.isin(cl.astype(str),so); d=(v>0).sum(1); cl[(d==3)&pode]=nome; novo=[]
            for lado in(1,2):
                i=np.where((d==lado)&pode)[0]
                if not len(i): continue
                so_=(v[i]>0) if lado==1 else (v[i]<=0); k=so_.argmax(1); o=(k[:,None]+np.arange(3))%3; l=lam[i][np.arange(len(i))[:,None],o]; w=v[i][np.arange(len(i))[:,None],o]; a=(w[:,0]/(w[:,0]-w[:,1]))[:,None]; b=(w[:,0]/(w[:,0]-w[:,2]))[:,None]; p=l[:,0]+(l[:,1]-l[:,0])*a; q=l[:,0]+(l[:,2]-l[:,0])*b
                T1=np.stack([l[:,0],p,q],1); T2=np.stack([p,l[:,1],l[:,2]],1); T3=np.stack([p,l[:,2],q],1); c0=cl[i]; n_=np.full(len(i),nome,object); den,fo=(n_,c0) if lado==1 else (c0,n_); novo+=[(par[i],T1,den),(par[i],T2,fo),(par[i],T3,fo)]
            if novo: m=~(((d==1)|(d==2))&pode); par=np.concatenate([par[m]]+[x[0] for x in novo]); lam=np.concatenate([lam[m]]+[x[1] for x in novo]); cl=np.concatenate([cl[m]]+[x[2] for x in novo])
        F=[];C=[];pai=[]; o=np.argsort(par,kind='stable'); par,lam,cl=par[o],lam[o],cl[o]; ini=np.r_[0,np.where(np.diff(par))[0]+1,len(par)]; ex=[]; exl=[]; n0=s.n; ne=0
        for a,b in zip(ini[:-1],ini[1:]):
            q=par[a]; cs=set(cl[a:b])
            if len(cs)==1: F.append(tuple(tri[q])); C.append(cl[a]); pai.append(q); continue
            for j in range(a,b): F.append((n0+ne,n0+ne+1,n0+ne+2)); ne+=3; C.append(cl[j]); pai.append(q); ex.append(tri[q]); exl.append(lam[j])
        s.ex=np.repeat(np.array(ex),3,0); s.exl=np.array(exl).reshape(-1,3); s.pai=np.array(pai+list(range(nf,len(s.F)))); s.F=F+s.F[nf:]; s.C=C+s.C[nf:]; s.Tb=s.T; s.T=s.T[s.pai]; s.nb=s.n; s.V=s.enche(s.V); s.n=len(s.V); s.M=np.vstack([s.M,np.einsum('nj,njk->nk',s.exl,s.M[s.ex])])
    def enche(s,V): return np.vstack([V[:s.nb],np.einsum('nj,njk->nk',s.exl,V[s.ex])])
    def sombra(s,**k): q=Pecas(s.c); q.V,q.F=s.base; q.T=s.Tb.copy(); q.sombra(**k); s.T=q.T[s.pai]
def risca(P,riscos):
    o=np.full(len(P),-1.)
    for Q,W in riscos:
        lo,hi=Q.min(0)-.05,Q.max(0)+.05; m=np.where(np.all((P>lo)&(P<hi),1))[0]
        if not len(m): continue
        p=P[m]; b=np.full(len(m),-1.)
        for i in range(len(Q)-1): ab=Q[i+1]-Q[i]; h=np.clip((p-Q[i])@ab/(ab@ab+1e-12),0,1); b=np.maximum(b,W[i]+(W[i+1]-W[i])*h-np.linalg.norm(p-Q[i]-h[:,None]*ab,axis=1))
        o[m]=np.maximum(o[m],b)
    return o
def serra(t,a=.72):
    """borda de pelo: dente de serra 0..1, sobe devagar e cai rapido"""
    x=np.mod(t,1.); return np.where(x<a,x/a,(1-x)/(1-a))
# ---------------------------------------------------------------- superficie
def noface(p,de,q,e=0.):
    """ponto da malha na direcao q (quadro da cabeca), visto de 'de'"""
    h3=G.K.h3; o=h3(*de); d=un(h3(*q)-o); h=p.bvh.ray_cast(Vector(o+d*.5),Vector(-d),.5)
    if h[0] is None: return h3(*q)+d*e,d
    n=A(*h[1]); return A(*h[0])+n*e,n
def lado(p,y,z,s,off=0.): return p.c.raio((0,y,z),(s,0,0),off)[0]
def gruda(p,q):
    """traz o ponto para a pele"""
    for _ in range(4): q=q-p.c.normal(q[None])[0]*p.c.campo(q[None])[0]
    return q
def vira(V,F,c0):
    """todas as faces para fora de c0"""
    V=np.asarray(V,float); return [f if np.dot(np.cross(V[f[1]]-V[f[0]],V[f[2]]-V[f[0]]),V[list(f)].mean(0)-c0)>0 else tuple(f)[::-1] for f in F]
def pesa(p,o): return {k:float(v[0]) for k,v in p.c.pesos(np.asarray(o,float)[None]).items() if v[0]>1e-3}
# ---------------------------------------------------------------- pelo: cada mecha anda sobre a pele e so a ponta solta
def pelos(p,R,n=5):
    """R = [dict(o raiz, d direcao, l comprimento, w largura, cl cor, sobe ponta fora da pele, cola 1 = segue a pele, 0 = cai reta, e grossura, mole)]"""
    if not R: return
    O=np.array([r['o'] for r in R],float); D=np.array([un(r['d']) for r in R]); g=lambda k,v:np.array([r.get(k,v) for r in R],float)
    l=g('l',.1); so=g('sobe',.02); co=g('cola',1.)[:,None]; N0=p.c.normal(O); fu=g('fundo',.010); O=O-N0*(p.c.campo(O)+fu)[:,None]; P=[O]; N=[N0]; q=O.copy(); nn=N0
    for k in range(1,n):
        t=k/(n-1); d=D-nn*((D*nn).sum(1)[:,None])*co; d/=np.maximum(np.linalg.norm(d,axis=1,keepdims=True),1e-6); q=q+d*(l/(n-1))[:,None]; al=-fu+(fu+so)*t**.8
        for _ in range(2): nk=p.c.normal(q); q=q-nk*((p.c.campo(q)-al)[:,None])*co
        nn=nn*(1-co)+p.c.normal(q)*co; nn/=np.linalg.norm(nn,axis=1,keepdims=True); P.append(q); N.append(nn)
    P=np.stack(P,1); N=np.stack(N,1)
    for i,r in enumerate(R):
        T=np.gradient(P[i],axis=0); L=np.cross(N[i],T); Kk,F=mecha(r.get('w',.03),r.get('e',.014),n,r.get('pf',(.74,1.,1.02,.70,.08)),0); V=veste(Kk,P[i],L,N[i]); f=F[1]
        if np.dot(np.cross(V[f[1]]-V[f[0]],V[f[2]]-V[f[0]]),N[i][0])<0: F=[x[::-1] for x in F]
        a,b=p.poe(V,F,r.get('cl','pelo'),r.get('W') or pesa(p,O[i]),r.get('tom',(1.,.94,1.05,.98)[i%4])); p.mec.append(dict(a=a,b=b,K=Kk,P=P[i],L=L,N=N[i],lon=r['l'],mole=r.get('mole',.35),fase=r.get('fase',float(-P[i][0][1]*2.2)),ba=1-float(co[i,0])))
def anelp(p,L,t,a,s,off=0.,mx=.4):
    """ponto na pele em volta da estacao t do loft L; a = graus (0 em cima)"""
    i=np.interp(t,L.T,np.arange(len(L.T))); k=int(min(i,len(L.S)-2)); h=i-k; E=L.S[k]*(1-h)+L.S[k+1]*h; N=L.N[k]*(1-h)+L.N[k+1]*h; D=L.D[k]; N=N if N[1]>-.2 else -N; o=A(0,E[0],E[1]); d=A(s*S(rad(a)),*(N*Co(rad(a)))); return p.c.raio(o,d,off,mx=mx)[0],un(d),A(0,*D)
# ---------------------------------------------------------------- rosto
def olho(p,s,x,a,b,k=1.,gi=-.30,palp='pelo',lado_=.62,fr=.76,pup=1,aro='risco'):
    h=G.K; HK=h.HK*k; o,_=noface(p,(s*.02,-.03,.01),(s*x,a,b)); n=un(A(s*lado_,0,0)+h.FW*fr+h.UP*.16); u=np.cross(h.UP,n); u=un(u*np.sign(u@h.FW)); w=np.cross(n,u); w*=np.sign(w@h.UP); u=un(u*.95+w*gi); w=np.cross(n,u); w*=np.sign(w@h.UP)
    pt=[(-.026,.004),(-.012,.012),(.008,.011),(.025,-.002),(.010,-.009),(-.012,-.008)]; o=o+n*.003; M_=lambda k_,h_:[o+(u*a_+w*b_)*k_*HK+n*h_ for a_,b_ in pt]
    V,F=grade([M_(1.50,-.012),M_(1.36,.006),M_(.94,.009)],1); F.append(tuple(range(12,18))); p.poe(V,vira(V,F,o-n*.03),[aro]*12+['olho'],K1)
    if pup: V=[o+(u*(a_+.002)+w*b_)*HK+n*.0105 for a_,b_ in((-.0065,.0),(-.003,.0095),(.0045,.0095),(.008,.0),(.004,-.008),(-.003,-.008))]; p.poe(V,vira(V,[tuple(range(6))],o),'pupila',K1); V,F=caixa6(o+(u*-.005+w*.0055)*HK+n*.011,u*.0036,w*.0032,n*.0015); p.poe(V,F,'brilho_olho',K1)
    V=[o+(u*a_+w*b_)*HK+n*h_ for a_,b_,h_ in((-.040,.010,.003),(-.014,.0165,.015),(.012,.0140,.015),(.038,-.002,.003),(-.038,.024,-.008),(-.010,.032,.003),(.016,.027,.003),(.038,.008,-.008))]; F=[(0,1,5,4),(1,2,6,5),(2,3,7,6)]; p.poe(V,vira(V,F,o-n*.05-w*.03),palp,K1,1.04)
def orelha(p,s,b,ei,fr,H,An,Tufo=(-.4,.35),ct='claro',ponta=None,encurva=None,larg=1.):
    """concha facetada. An = [(altura 0..1, largura, fundo, cor da borda, cor de fora)]; ponta = altura onde comeca o osso da ponta; encurva(h) desloca o eixo"""
    HK=G.K.HK*larg; L='E' if s>0 else 'D'; ei=un(ei); fr=un(fr-ei*(fr@ei)); la=np.cross(ei,fr); R=[]; ec=encurva or (lambda h:0); hs=[a[0] for a in An]
    for h,w_,t_,_,_2 in An: c=b+ei*H*h+ec(max(h,0)); R.append([c+la*w_*HK*a+fr*t_*HK*q for a,q in((-.86,.95),(-1.05,-.05),(-.50,-.95),(.50,-.95),(1.05,-.05),(.86,.95),(.0,-.42))])
    V,F=grade(R,1); C=[]
    for i in range(len(An)-1): b_,o_=An[i][3],An[i][4]; C+=[b_,o_,o_,o_,b_,'orelha','orelha']
    F.append(tuple(7*(len(An)-1)+j for j in range(7))); C.append(An[-1][4]); f=F[2]
    if np.dot(np.cross(V[f[1]]-V[f[0]],V[f[2]]-V[f[0]]),-fr)<0: F=[x[::-1] for x in F]
    h=np.repeat(hs,7); w=sm((h-ponta[0])/ponta[1]) if ponta else h*0; W={'orelha'+L:1-w}
    if ponta: W['ponta'+L]=w
    p.poe(V,F,C,W)
    for q in Tufo:
        hh=(-.06,.22,.46); P=np.array([b+la*q*.034*HK+fr*.010+ei*H*h_+ec(max(h_,0)) for h_ in hh]); Kk,F=mecha(.013*HK,.006,3,(1.,.8,.12)); p.poe(veste(Kk,P,np.tile(la,(3,1)),np.tile(fr,(3,1))),F,ct,{'orelha'+L:1.})
def linha(p,pts,de=(0,.10,-.05),e=.0025,h=.0045,cl='risco'):
    """fio colado no rosto"""
    P=[noface(p,de,q,e) for q in pts]; V=[]; [V.extend([q-G.K.UP*h*G.K.HK,q+G.K.UP*h*G.K.HK]) for q,_ in P]; F=[(2*i,2*i+1,2*i+3,2*i+2) for i in range(len(P)-1)]; p.poe(V,F+[f[::-1] for f in F],cl,K1)
def dente(p,q,d,r,cl='dente',W=None,cur=None,n=5):
    a=np.asarray(q,float); b=a+np.asarray(d,float); espinho(p,a,b,r,cl,W or K1,n,cur)
# ---------------------------------------------------------------- patas com dedos
def patas(p,ded,rd,cg,cl='claro',sola='orelha',alt=.054,comp=1.):
    """ded[nm] = [(desvio, frente, abre)]; rd[nm] = raio do dedo; cg = (comprimento da garra, cai)"""
    for s in(-1,1):
        L='E' if s>0 else 'D'
        for X,pv,nm in((G.XF,G.PF,'f'),(G.XT,G.PT,'t')):
            for i,(dx,fr,ab) in enumerate(ded[nm]):
                r=rd[nm]; k=r/.0195; D=un(A(ab*s,-1,0)); T=A(D[1],-D[0],0); T=T*np.sign(T[0]); o=A(s*(X+dx),pv[0],0); R=[]
                for t,h,w in((-.55*fr,alt*.96,.95),(.10*fr,alt*1.04,1.08),(.58*fr,alt*.86,1.08),(.92*fr,alt*.46,.78)): R.append([o+D*t+T*r*w*x+A(0,0,z) for x,z in((-.85,.0),(-1.05,h*.45),(-.55,h),(.55,h),(1.05,h*.45),(.85,.0))])
                V,F=grade(R,1); F+=[tuple(range(18,24)),tuple(range(6))]; F=vira(V,F,np.array(R).mean((0,1))); p.poe(V,F,[cl if len(f)==6 or V[list(f)].mean(0)[2]>.004 else sola for f in F],{'dedo'+nm+L:1.},[1.,.95,1.04,.98,.93][i])
                e=o+D*(fr*.80)+A(0,0,alt*.52); gl,gc=cg; w=.0066*k**.5; q=[e+D*gl*t-A(0,0,gc*t**1.7-.006*S(math.pi*t)) for t in(0,.5,1)]; V=[q[j]+T*x*w*z_+A(0,0,y*w*1.25*z_) for j,z_ in((0,1.),(1,.72)) for x,y in((-1,-.7),(1,-.7),(.55,.9),(-.55,.9))]+[q[2]]; F=[(j,(j+1)%4,4+(j+1)%4,4+j) for j in range(4)]+[(4+j,4+(j+1)%4,8) for j in range(4)]; p.poe(V,vira(V,F,(q[0]+q[1])/2),'garra',{'dedo'+nm+L:1.})
# ---------------------------------------------------------------- arreio
def anel_c(p,o,ds,L,larg,cl,esp=.007,fecha=0,W=None,off=.0,mx=.45):
    O=np.array([o]*len(ds) if np.ndim(o)==1 else o,float); P=p.c.raio(O,ds,off,mx=mx); N=p.c.normal(P); V,F=fita(P,N,[L]*len(P) if np.ndim(L)==1 else L,larg,esp,fecha); p.poe(V,F,cl,W); return P,N
def pingente(p,q,W=None,cl='barra',k=1.): V,F=tubo([q,q-A(0,0,.018*k),q-A(0,0,.030*k),q-A(0,0,.064*k)],[.006*k,.011*k,.009*k,.017*k],6); p.poe(V,F,['metal']*12+[cl]*(len(F)-12),W or pesa(p,q))
def joia(p,q,n,r,W=None,alto=1.2,cl='gema',mb='metal',m=6):
    n=un(n); t=un(np.cross(n,(0,0,1) if abs(n[2])<.9 else (0,1,0))); w=np.cross(t,n); W=W or pesa(p,q); R=lambda T:grade([[q+n*h+(t*S(a)+w*Co(a)*alto)*k*r for a in(TAU*(j+.5)/m for j in range(m))] for h,k in T],1)
    V,F=R(((-.008,1.45),(.007,1.38),(.009,1.02))); p.poe(V,vira(V,F,q-n*.05),mb,W); V,F=R(((.008,1.),(.018,.62))); F.append(tuple(range(m,2*m))); p.poe(V,vira(V,F,q-n*.05),cl,W,[1.]*m+[1.1])
def espinho(p,a,b,r,cl='osso',W=None,n=5,curva=None,ponta=.12):
    a,b=np.asarray(a,float),np.asarray(b,float); m=(a+b)/2 if curva is None else np.asarray(curva,float); k=3 if curva is None else 6; T=np.linspace(0,1,k); P=np.array([a*(1-t)**2+2*m*t*(1-t)+b*t*t for t in T]); V,F=tubo(P,r*(1-T*(1-ponta)),n); p.poe(V,vira(V,F,P.mean(0)) if curva is None else F,cl,W or pesa(p,a),[1.03 if i%2 else .92 for i in range(len(F))])
ESCUDO=((-.72,.86),(0,1),(.72,.86),(.92,.18),(.55,-.55),(0,-1.1),(-.55,-.55),(-.92,.18)); HEXA=((-.8,.6),(0,1),(.8,.6),(.8,-.55),(0,-1),(-.8,-.55)); LOSANGO=((0,1),(.7,0),(0,-1),(-.7,0)); CHAPA=((-.90,.70),(-.62,1),(.62,1),(.90,.70),(.90,-.62),(.50,-1),(-.50,-1),(-.90,-.62)); BOLSO=((-.86,.74),(-.60,.98),(.60,.98),(.86,.74),(1.,-.55),(.70,-1),(-.70,-1),(-1.,-.55)); PONTA=((-.9,1),(.9,1),(.8,-.1),(0,-1),(-.8,-.1))
def eixos(n,up): n=un(n); up=np.asarray(up,float); up=un(up-n*(up@n)); return un(np.cross(up,n)),up,n
def placa(p,o,n,up,w,h,m,mb,f=ESCUDO,e=.02,W=None,b=.76,tom=1.,vinco=1.7,curvo=0.):
    """chapa com moldura chanfrada, miolo erguido e vinco; curvo = as beiradas recuam (abraca o corpo)"""
    o=np.asarray(o,float); s,up,n=eixos(n,up); k=len(f); f=np.array(f)*A(w,h); V=[(x,y,-e*.6) for x,y in f]+[(x,y,e*.55) for x,y in f]+[(x*b,y*b,e) for x,y in f]+[(x*b*.93,y*b*.93,e*.72) for x,y in f]+[(0,h*.05,e*vinco)]; F=[(r*k+j,r*k+(j+1)%k,(r+1)*k+(j+1)%k,(r+1)*k+j) for r in range(3) for j in range(k)]+[(3*k+j,3*k+(j+1)%k,4*k) for j in range(k)]
    V=np.array(V,float); V[:,2]-=curvo*(V[:,0]/w)**2; V=o+V[:,:1]*s+V[:,1:2]*up+V[:,2:]*n; f0=F[k]
    if np.dot(np.cross(V[f0[1]]-V[f0[0]],V[f0[2]]-V[f0[0]]),n)<0: F=[x[::-1] for x in F]
    p.poe(V,F,[mb]*(3*k)+[m]*k,W or pesa(p,o),[tom*.86]*k+[tom]*k+[tom*.9]*k+[tom*(1.05 if i%2 else .95) for i in range(k)]); return s,up,n
def bloco(p,o,n,up,w,h,e,cl,f=BOLSO,W=None,tom=1.,barr=1.10):
    """volume macio de couro: contorno em tres aneis, tampo menor"""
    o=np.asarray(o,float); s,up,n=eixos(n,up); f=np.array(f); k=len(f); R=[[o+s*x*w*q+up*y*h*q+n*e*z for x,y in f] for z,q in((0,.92),(.35,barr),(.78,1.02),(1.,.76))]; V,F=grade(R,1); F.append(tuple(range(3*k,4*k))); F=vira(V,F,np.array(R).mean((0,1))); p.poe(V,F,cl,W or pesa(p,o),[tom*(.94 if i%2 else 1.) for i in range(3*k)]+[tom*1.04])
def ossinho(p,a,b,r,W=None,cl='osso'):
    """osso com as duas cabecas"""
    a,b=np.asarray(a,float),np.asarray(b,float); d=un(b-a); l=un(np.cross(d,(1,0,.2))); W=W or pesa(p,(a+b)/2); V,F=tubo([a,a*.7+b*.3,a*.3+b*.7,b],[r*1.05,r*.80,r*.80,r*1.05],6); p.poe(V,F,cl,W)
    for q,sg in((a,-1),(b,1)):
        for x in(-1,1): c=q+d*sg*r*.55+l*x*r*.95; V,F=tubo([c-d*r*1.3,c-d*r*.5,c+d*r*.6,c+d*r*1.35],[r*.55,r*1.15,r*1.12,r*.45],6); p.poe(V,F,cl,W,[1.04 if i%2 else .95 for i in range(len(F))])
def botao(p,q,n,r,cl='metal',W=None): n=un(n); t=un(np.cross(n,(0,.1,1))); w=np.cross(n,t); R=[[q+n*h+(t*S(a)+w*Co(a))*x*r for a in(TAU*k/6 for k in range(6))] for h,x in((-.004,1.),(.007,.85),(.011,.34))]; V,F=grade(R,1); F.append(tuple(range(12,18))); p.poe(V,vira(V,F,q-n*.05),cl,W or pesa(p,q))
# ---------------------------------------------------------------- cauda: Q = (t ao longo, x, y) em volta de uma linha que ondula
def cauda(p,r,cores,aneis,n=8):
    """miolo r(t), cores(i,j) por face, aneis = [dict(t0,t1,m,w,r0,r1,cl,fase)] de mechas"""
    LC,C0=G.LC,G.CAU0; TT=np.linspace(0,1,13); R=[[C0+A(S(a)*r(t),Co(a)*r(t),-LC*t) for a in(TAU*(j+.5)/n for j in range(n))] for t in TT]; V,F=grade(R,1); F+=[tuple(range(n)),tuple(12*n+j for j in range(n))]; F=[f if np.dot(np.cross(V[f[1]]-V[f[0]],V[f[2]]-V[f[0]]),V[list(f)].mean(0)-A(C0[0],C0[1],V[list(f)].mean(0)[2]) if i<12*n else (A(0,0,1) if i==12*n else A(0,0,-1)))>0 else f[::-1] for i,f in enumerate(F)]
    a,b=p.poe(V,F,[cores(i//n,i%n) for i in range(12*n)]+[cores(0,0),cores(11,0)],{'cauda':1.}); p.cau=dict(mio=(a,b),mec=[])
    for c,an in enumerate(aneis):
        for i in range(an['m']):
            a_=TAU*(i+an.get('fase',.5*(c%2)))/an['m']+an.get('jit',.0)*S(i*7.3+c); ns=6; u=np.linspace(0,1,ns); l=1+.12*S(i*5.1+c*2); t=an['t0']+(an['t1']*l-an['t0'])*u; pr=np.interp(u,(0,.25,.6,.85,1),(.55,1.,1.08,1.,.82))*(an['r0']+(an['r1']-an['r0'])*u); Q=np.stack([t,S(a_)*pr,Co(a_)*pr],1); Kk,F=mecha(an['w'],an.get('e',.022),ns,(.7,1.,1.08,.96,.62,.06),0); P=C0+np.stack([Q[:,1],Q[:,2],-LC*Q[:,0]],1); l_=A(Co(a_),-S(a_),0); d=A(S(a_),Co(a_),0); V=veste(Kk,P,np.tile(l_,(ns,1)),np.tile(d,(ns,1))); f=F[5]
            if np.dot(np.cross(V[f[1]]-V[f[0]],V[f[2]]-V[f[0]]),d)<0: F=[x[::-1] for x in F]
            cl=an['cl']; cl=cl(i,Co(a_)) if callable(cl) else cl[i%len(cl)]; a,b=p.poe(V,F,cl,{'cauda':1.},[1.,.95,1.04][i%3]); p.cau['mec'].append(dict(a=a,b=b,K=Kk,Q=Q,l=l_,d=d))
# ================================================================= MOVIMENTO
VEL=1.64
def per(ch,p):
    from scipy.interpolate import PchipInterpolator
    k=np.array(ch,float); k=np.vstack([k[-2:]-np.r_[1,np.zeros(k.shape[1]-1)],k,k[:2]+np.r_[1,np.zeros(k.shape[1]-1)]]); return PchipInterpolator(k[:,0],k[:,1:])(p)
_TR={}
def trilha(p,D,tr):
    """pivo do dedo: y relativo ao meio do passo, z, palma (graus, + = calcanhar sobe), dedo, abre"""
    A2=VEL*D/2; f0=G.rola[tr]*D; am=G.sai[tr]
    if p<D: a=0 if p<f0 else am*sm((p-f0)/(D-f0)); return ('chao',-A2+VEL*p,0.,a,0.,1.)
    s=(p-D)/(1-D)
    if tr not in _TR:
        from scipy.interpolate import CubicSpline
        k=np.array(G.ar[tr](A2),float); ld=1-D; v=G.arv[tr]; _TR[tr]=CubicSpline(k[:,0],k[:,1:],bc_type=((1,A(VEL*ld,*v[0])),(1,A(VEL*ld,*v[1]))))
    v=_TR[tr](s); return ('ar',v[0],max(0.,v[1]),v[2],v[3],0.)
