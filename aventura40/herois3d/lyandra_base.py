"""Lyandra: o que todas as skins dividem. Rosto, orelhas, brinco e cabelo sao os do modelo antigo aprovado (lyandra_base.npz, tirado de lyandra_lp/cabeca_lya.py);
 aqui viram cor por face. Tambem: relevo (emblemas), escudo, espada, penas, debrum, costura."""
from roupa import *; import leva
from mathutils.geometry import tessellate_polygon
NPZ='/home/claude/her6/lyandra_base.npz'
RACA=dict(ELFA,bus=.78,cab=1.10,om=-.002,qd=.024,mao=1.06,pe=1.0)
KH=.94; S0=.00112; Z0=1.552
def _converte():
    """modelo antigo -> vertices, faces, tom e peso"""
    import importlib.util as iu
    sys.path.insert(0,'/home/claude/lowpoly'); ant=sys.modules.pop('malha',None); e=iu.spec_from_file_location('cabeca_lya','/home/claude/lyandra_lp/cabeca_lya.py'); m=iu.module_from_spec(e); e.loader.exec_module(m); ca,o,br,h=m.monta_cabeca(); D={}
    sys.path.pop(0); sys.modules.pop('malha',None)
    for n,q in(('ca',ca),('o',o),('br',br),('h',h)):
        D[n+'V']=np.array(q.P); D[n+'F']=np.array([list(f)+[-1]*(16-len(f)) for f in q.F]); D[n+'U']=np.array([[np.mean([u[0] for u in uv]),np.mean([u[1] for u in uv])] for uv in q.UV])
    src=open('/home/claude/lyandra_lp/lyandra.py').read(); i=src.index('def fenix'); j=src.index('def atlas'); ns={}; exec(src[i:j],ns); L=[]
    class d_: polygon=staticmethod(lambda p,fill=0:L.append(p))
    ns['fenix'](lambda a,b:(a,b))(d_,1); D['fen']=np.array(L[0],float); D['asinha']=np.array(L[1],float); np.savez(NPZ,**D)
if not os.path.exists(NPZ): _converte()
_Z=np.load(NPZ); _f=lambda n:[tuple(int(i) for i in f if i>=0) for f in _Z[n+'F']]
FEN=[((a-572)*.585*(1. if a<572 else 1.27)/512*.46,-((b-760)*.365+226-240)/512*.74) for a,b in _Z['fen']]   # fenix do escudo, centro em 0
class GL(Gente):
    """Gente em que a espada e o escudo nao fazem sombra pintada nas pernas (no descanso eles ficam na origem)"""
    def sombra(s,n=40,**k):
        V=s.V.copy()
        for o,d in(('arma',6.),('arma_l',-6.)):
            if o in s.ossos: s.V[s.M[:,s.ossos.index(o)]>.5]+=A(d,0,0)
        super().sombra(n,**k); s.V=V
# ---------------------------------------------------------------- poligonos em relevo
def plano_poli(P,xs=(),zs=()):
    """poligono 2D (x,z) -> triangulos, cortados nas linhas x=xs e z=zs"""
    P=[(float(a),float(b)) for a,b in P]; T=tessellate_polygon([[Vector((a,b,0)) for a,b in P]]); bm=bmesh.new(); vs=[bm.verts.new((a,0,b)) for a,b in P]
    for t in T:
        try: bm.faces.new([vs[i] for i in t])
        except ValueError: pass
    for x in xs: bmesh.ops.bisect_plane(bm,geom=bm.verts[:]+bm.edges[:]+bm.faces[:],dist=1e-4,plane_co=(x,0,0),plane_no=(1,0,0))
    for z in zs: bmesh.ops.bisect_plane(bm,geom=bm.verts[:]+bm.edges[:]+bm.faces[:],dist=1e-4,plane_co=(0,0,z),plane_no=(0,0,1))
    bmesh.ops.triangulate(bm,faces=[f for f in bm.faces if len(f.verts)>3]); bm.verts.index_update(); V=np.array([(v.co.x,v.co.z) for v in bm.verts]); F=[tuple(v.index for v in f.verts) for f in bm.faces]; B=[(e.verts[0].index,e.verts[1].index) for e in bm.edges if e.is_boundary]; bm.free(); return V,F,B
def relevo(g,P,M,cl,h=.006,lado=None,xs=(),zs=(),tom=1.,base=-.002,n=(0,-1,0)):
    """emblema: M(x,z,h)->(ponto,pesos)"""
    V,F,B=plano_poli(P,xs,zs); T=[M(x,z,h) for x,z in V]; D=[M(x,z,base) for x,z in V]; W_=lambda T:{k:np.array([t[1].get(k,0.) for t in T]) for k in {k for t in T for k in t[1]}}; Q=np.array([t[0] for t in T]); n=A(*n); F=[f if np.cross(Q[f[1]]-Q[f[0]],Q[f[2]]-Q[f[0]])@n>0 else f[::-1] for f in F]; g.poe(Q,F,cl,W_(T),tom); L=T+D; g.poe(np.array([t[0] for t in L]),[(a,b,b+len(V),a+len(V)) for a,b in B],lado or cl,W_(L),tom*.72)
def estrela(g,o,R,M,cl,h=.012,tom=1.,n=(0,-1,0),claro=1.16,escuro=.80):
    """estrela/losango/cruz facetada: R = contorno em volta de o; cada aba num tom (cume no meio)"""
    V=[M(o[0],o[1],h)]+[M(o[0]+x,o[1]+z,0.) for x,z in R]; Q=np.array([v[0] for v in V]); k=len(R); W={q:np.array([v[1].get(q,0.) for v in V]) for q in {q for v in V for q in v[1]}}; F=[(0,1+i,1+(i+1)%k) for i in range(k)]; n=A(*n); F=[f if np.cross(Q[f[1]]-Q[f[0]],Q[f[2]]-Q[f[0]])@n>0 else f[::-1] for f in F]; g.poe(Q,F,cl,W,[tom*(claro if i%2 else escuro) for i in range(k)])
def pontas(n,r1,r0,a0=90,alt=None):
    """contorno de estrela de n pontas; alt = raio das pontas pares"""
    return [((r if i%2 else ((alt or r1) if (i//2)%2 else r1))*Co(rad(a0+180*i/n)),(r if i%2 else ((alt or r1) if (i//2)%2 else r1))*S(rad(a0+180*i/n))) for r in(r0,) for i in range(2*n)]
def losango(a,b): return [(0,b),(a,0),(0,-b),(-a,0)]
def cruz(w,h,e,f): return [(-e,-e),(-f,-h),(f,-h),(e,-e),(w,-f),(w,f),(e,e),(f,h*.8),(-f,h*.8),(-e,e),(-w,f),(-w,-f)]
def so(osso): return lambda p:(A(*p),{osso:1.})
def no_pano(R,W,w0=None):
    """M(x,u,h) sobre um tabardo devolvido por tabardo(): x em metros a partir do meio, z = altura absoluta"""
    R=np.array(R); nl,nc=R.shape[:2]; W={k:np.asarray(v).reshape(nl,nc) for k,v in W.items()}; c=nc//2; Zc=R[:,c,2]
    def M(x,z,h):
        i=int(np.clip(np.searchsorted(-Zc,-z)-1,0,nl-2)); t=float(np.clip((Zc[i]-z)/(Zc[i]-Zc[i+1]),0,1.2)); X=R[i,:,0]*(1-t)+R[i+1,:,0]*t; Y=R[i,:,1]*(1-t)+R[i+1,:,1]*t; j=int(np.clip(np.searchsorted(X,X[c]+x)-1,0,nc-2)); s=float(np.clip((X[c]+x-X[j])/(X[j+1]-X[j]),0,1)); y=Y[j]*(1-s)+Y[j+1]*s; d=-1 if Y[c]<0 else 1; return A(X[c]+x,y+d*(h+.004),z),{k:float((v[i,j]*(1-s)+v[i,j+1]*s)*(1-t)+(v[i+1,j]*(1-s)+v[i+1,j+1]*s)*t) for k,v in W.items()}
    return M
def no_corpo(g,o,d,up=(0,0,1),W=None):
    """M sobre uma superficie plana em o com normal d"""
    X,U,N=eixos_(d,up); W=W or pesa(g,A(*o)); return lambda x,z,h:(A(*o)+X*x+U*z+N*h,W)
def no_peito(g,x0,z0,off=.016):
    """M que segue a curva do peito (raio para a frente)"""
    def M(x,z,h): p=g.c.raio(A((x0+x)*.5,0,z0+z),A((x0+x)*.5+1e-5,-.16,0),off+h)[0]; return p,pesa(g,p)
    return M
# ---------------------------------------------------------------- cabeca
def _clip(P,C):
    """poligono P dentro do convexo C"""
    cx=np.mean(C,0)
    for i in range(len(C)):
        a,b=A(*C[i]),A(*C[(i+1)%len(C)]); n=A(-(b-a)[1],(b-a)[0]); n=n if n@(cx-a)>0 else -n; Q=[]
        for j in range(len(P)):
            p,q=A(*P[j]),A(*P[(j+1)%len(P)]); u,v=(p-a)@n,(q-a)@n
            if u>=0: Q.append(tuple(p))
            if u*v<0: Q.append(tuple(p+(q-p)*(u/(u-v))))
        P=Q
    return P
class Cabeca:
    def __init__(s,g,bravo=0): s.g=g; s.o=g.J['head']+A(0,.004,.004); s.cai=None
    def leva(s,V): return s.o+(np.asarray(V,float)-A(0,.006,Z0))*KH
    def m(s,x,d,z): return s.leva((x*S0,-d*S0+.006,Z0+z*S0))    # pixels da arte antiga
    def rosto(s,sombra='palp'):
        V,F=_Z['caV'],_f('ca'); F=[f for f in F if V[list(f)][:,2].min()>Z0-.030]; s.g.poe(s.leva(V),F,'pele',CABE,[1.03 if i%3==1 else 1. for i in range(len(F))]); t=BVHTree.FromPolygons([tuple(v) for v in V],F)
        def P(x,z,h): r=t.ray_cast(Vector((x*S0,-.6,Z0+z*S0)),Vector((0,1,0))); y=r[0][1] if r[0] is not None else -.08; return s.leva((x*S0,y-h,Z0+z*S0)),CABE
        def cola(L,cl,h,tom=1.,corte=9):
            a=np.array(L); xs=np.arange(np.floor(a[:,0].min()/corte)*corte,a[:,0].max(),corte)[1:]; zs=np.arange(np.floor(a[:,1].min()/corte)*corte,a[:,1].max(),corte)[1:]; V,F,_=plano_poli(L,xs,zs); Q=np.array([P(x,z,h)[0] for x,z in V]); s.g.poe(Q,[f if np.cross(Q[f[1]]-Q[f[0]],Q[f[2]]-Q[f[0]])[1]<0 else f[::-1] for f in F],cl,CABE,tom)
        el=lambda x,z,a,b,n=10:[(x+a*Co(TAU*i/n),z+b*S(TAU*i/n)) for i in range(n)]
        for k in(1,-1):
            q=lambda *L:[(k*a,z) for a,z in L]
            cola(q((15,126),(24,139),(42,148),(60,146),(71,141),(60,134),(30,130)),sombra,.0006)
            ol=q((17,121),(24,127),(36,132),(48,133),(59,130.5),(63,127),(54,118),(40,115),(27,116)); cola(ol,'olho',.0014); cola(_clip(el(k*40,125,10.2,13),ol),'iris2',.0019); cola(_clip(el(k*40,124,8.2,10.5),ol),'iris',.0024); cola(_clip(el(k*40,119.5,5.5,4.5),ol),'iris3',.0028); cola(_clip(el(k*40,125.5,3.1,5.6,8),ol),'pupila',.0032); cola(_clip(el(k*40-2.4,128.8,2.,2.2,6),ol),'olho',.0036)
            cola(q((13,118),(22,127.5),(35,135),(49,137),(60,134.5),(72,141),(68,132),(64,126),(57,129),(48,131),(36,129.5),(25,124.5),(18,119.5)),'cilio',.0040)
            cola(q((12,147),(13,154.5),(31,161.5),(52,171.5),(62,167),(75,154),(61,161.5),(51,165),(31,154.5)),'sobr',.0050)
            cola(el(k*6,89.5,2.2,1.7,6),'narina',.0028)
        cola([(-27,65),(-14,73),(-5,76.5),(0,74),(5,76.5),(14,73),(27,66),(12,61),(0,60),(-12,61)],'labio',.0034,.84); cola([(-26,64.5),(-12,62),(0,61),(12,62),(26,65.5),(14,52),(5,49),(-5,49),(-14,52)],'labio',.0036,1.10); cola([(-33,69),(-27,63.5),(-12,61.5),(0,60.3),(12,61.5),(27,64.5),(34,71.5),(26,66.5),(12,63.6),(0,62.3),(-12,63.6),(-27,66)],'boca',.0050)
    def orelhas(s,brinco=('metal','metal'),so_brinco=0):
        for k in(1,-1):
            V=_Z['oV']*A(k,1,1); U=_Z['oU']; F=_f('o'); F=F if k>0 else [f[::-1] for f in F]; so_brinco or s.g.poe(s.leva(V),F,['pele2' if .52<((u*4)%1)<.74 and True else 'pele' for u,_ in U],CABE)
            if brinco: V=_Z['brV']*A(k,1,1); F=_f('br'); F=F if k>0 else [f[::-1] for f in F]; c=V.mean(0); s.g.poe(s.leva(c+(V-c)*1.15),F,[brinco[0]]*len(F),CABE,[1.12 if i%2 else .84 for i in range(len(F))])
    def pesoh(s,V,mole=('sol1','sol2')):
        z=V[:,2]; hz=s.o[2]; k=sm((hz+.055-z)/.20); t=sm((hz-.26-z)/.20); return {'head':1-k,mole[0]:k*(1-t),mole[1]:k*t}
    def solto(s,quais=None,escala=None,peso=None,cl='cabelo'):
        """cabelo comprido ondulado do modelo aprovado. quais(centro em px)-> True fica"""
        V,F,U=_Z['hV'],_f('h'),_Z['hU']; P=(V-A(0,.006,Z0))/S0*A(1,-1,1); e=.006; T=[]; G=[]
        pai=list(range(len(V)))
        def ac(i):
            while pai[i]!=i: pai[i]=pai[pai[i]]; i=pai[i]
            return i
        for f in F:
            for i in f[1:]: pai[ac(i)]=ac(f[0])
        gr={}; [gr.setdefault(ac(i),[]).append(i) for i in range(len(V))]; fica=set(); 
        for n,(r,ix) in enumerate(gr.items()):
            if quais is None or quais(n,P[ix]): fica.add(r)
        for f,(u,v) in zip(F,U):
            if ac(f[0]) not in fica: continue
            vl=((1-v)*4-1-e)/(1-2*e); G.append(f); T.append(float(np.interp(vl,(0,.05,.22,.42,.64,.88),(1.2,1.16,1.,.86,.68,.52))))
        u=sorted({i for f in G for i in f}); ix={a:b for b,a in enumerate(u)}; Q=V[u]; Q=Q if escala is None else escala(Q); Q=s.leva(Q); s.g.poe(Q,[tuple(ix[i] for i in f) for f in G],cl,(peso or s.pesoh)(Q),T); return len(gr)
    def fio(s,P,L,H,cl='cabelo',W=None,fora=None,tons=(.94,1.14,1.0,.70),n=None,afina=1):
        """bloco largo de cabelo, mesma lingua do antigo: P em px (x,d,z); L meia largura por ponto; seção em telhado. W(V,u)->pesos"""
        C=np.array([s.m(*p) for p in P]); k=len(C); Q,tt=curva(np.c_[C,np.array(L,float)*S0*KH],2 if n is None else n); R=np.maximum(Q[:,3],.002); Q=Q[:,:3]; d=np.gradient(Q,axis=0); d/=np.linalg.norm(d,axis=1,keepdims=True); c=s.m(0,-15,150); O=(Q-c) if fora is None else np.broadcast_to(A(*fora),Q.shape); V=[]; m=len(Q); h_=H*S0*KH
        for i in range(m): o=un(O[i]-d[i]*(O[i]@d[i])); l=np.cross(d[i],o); r=R[i]; h=h_*min(1,r/(14*S0)); V+=[Q[i]-l*r,Q[i]-l*r*.45+o*h,Q[i]+l*r*.38+o*h*.9,Q[i]+l*r,Q[i]-o*h*.45]
        V=np.array(V); F=[(i*5+j,i*5+(j+1)%5,(i+1)*5+(j+1)%5,(i+1)*5+j) for i in range(m-1) for j in range(5)]+[(4,3,2,1,0),tuple((m-1)*5+j for j in range(5))]; u=np.repeat(np.linspace(0,1,m),5); w=CABE if W is None else W(V,u) if callable(W) else W
        t=[(tons[0],tons[1],tons[2],tons[3],tons[3]*.9)[j]*(1.05-.16*i/(m-1))*(1.04 if i%2 else .97) for i in range(m-1) for j in range(5)]+[.8,.8]; s.g.poe(V,vira_(V,F),cl,w,t); return Q
def rosto_padrao(g,cabelo=1,brinco=('metal','metal')):
    c=Cabeca(g); c.rosto(); c.orelhas(brinco); cabelo and c.solto(); return c
# ---------------------------------------------------------------- roupa
_omb=ombreira; _saia=saia
import roupa as _R
_ps=_R.pesos_saia
def _pesos_longa(g,V,z0,comp,coxa=.55,mole=('saiaF','saiaT','saiaE','saiaD'),canela=.0):
    """saia comprida: abaixo do joelho o pano vai com a canela, para o pe que chuta atras na corrida nao furar"""
    if comp<.5: return _ps(g,V,z0,comp,coxa,mole,canela)
    V=np.asarray(V); u=np.clip((z0-V[:,2])/comp,0,1); e=sm(u*1.25); a=np.arctan2(V[:,0],-V[:,1]); W={}; fe=np.clip(np.sin(a)*1.35,-1,1); le=sm(.5+fe*.9); fr=np.clip(np.cos(a),0,1); tr=np.clip(-np.cos(a),0,1); es=np.clip(np.sin(a),0,1); di=np.clip(-np.sin(a),0,1); s=fr+tr+es+di
    cx=(CO_F*fr+CO_T*tr+CO_L*(es+di))/s*e; k=CA_*sm((g.J['calf_l'][2]+.10-V[:,2])/.20); W['pelvis']=1-e
    for l,q in(('l',le),('r',1-le)): W['thigh_'+l]=cx*q*(1-k); W['calf_'+l]=cx*q*k
    for b,x in zip(mole,(fr,tr,es,di)): W[b]=(e-cx)*x/s
    return W
CO_F,CO_T,CO_L,CA_=.72,.86,.74,.80
def saia(g,*a,**k):
    """sem a segunda folha (forro): a placa de video desenha os dois lados e, dobrado pela perna, o forro furava o pano em quadradinhos"""
    k.setdefault('esp',.010); _R.pesos_saia=_pesos_longa; n=[0]; cl=type(g); poe=cl.poe
    def p(*q,**w): n[0]+=1; return None if n[0]==2 else poe(g,*q,**w)
    g.poe=p
    try: return _saia(g,*a,**k)
    finally: del g.poe; _R.pesos_saia=_ps
def ombreira(g,l,camadas=3,r=(.115,.105,.085),cl='ferro',barra='metal',inc=18,peso=(.62,.38),**k):
    """a da caixa comum, deitada para dentro no descanso em T: com o braco caido ela assenta no ombro em vez de empinar"""
    return _omb(g,l,camadas,r,cl,barra,inc=inc-30,peso=peso,**k)
def sapato_(g,l,cl,bico=None,sola='sola',lam=(),cll='metal'):
    """bota fina de bico e salto, em blocos (a do modelo antigo)"""
    J=g.J; o=J['foot_'+l]; s=1 if l=='l' else -1; P=[(.098,.030,.120),(.070,.047,.158),(.0,.052,.165),(-.055,.052,.118),(-.110,.057,.084),(-.160,.054,.066),(-.212,.036,.050),(-.248,.008,.034)]; R=[]
    for y,w,h in P: x0=o[0]+s*max(0,-y)*.05; R.append([(x0+w*a,o[1]-.036+y,.014+(h-.014)*b) for a,b in((-1.,0),(-1.,.45),(-.55,.92),(0,1.),(.55,.92),(1.,.45),(1.,0))])
    V,F=grade(R,1); F=vira_(V,F+[tuple(range(7)),tuple(49+j for j in range(7))]); w=np.clip((-(V[:,1]-o[1])-.13)/.06,0,1); W={'foot_'+l:1-w,'ball_'+l:w}; g.poe(V,F,[(bico if bico and i//7>=5 else cl) for i in range(len(F)-2)]+[cl,bico or cl],W,[1.05 if (i%7)%2 else .95 for i in range(len(F))])
    Q=[[(x0_,y_,z_) for z_ in(0.,.018)] for x0_,y_ in [(o[0]+s*max(0,-y)*.05+w_*1.05*sg,o[1]-.036+y*1.01) for sg,LL in((1,P),(-1,P[::-1])) for y,w_,h in LL]]; V,F=grade(Q); n=len(Q); F=vira_(V,F+[(2*(n-1),2*(n-1)+1,1,0),tuple(2*i for i in range(n)),tuple(2*i+1 for i in range(n))]); w=np.clip((-(V[:,1]-o[1])-.13)/.06,0,1); g.poe(V,F,sola,{'foot_'+l:1-w,'ball_'+l:w}); g.poe(*caixa6((o[0],o[1]+.030,.020),(.036,0,0),(0,.034,0),(0,0,.022)),sola,{'foot_'+l:1.})
    for y,w,h in lam: x0=o[0]+s*max(0,-y)*.05; V,F=fita([(x0+w*a*1.06,o[1]-.036+y-.012*(1-abs(a)),.014+(h-.008)*b) for a,b in((-1.,.05),(-1.,.45),(-.55,.92),(0,1.),(.55,.92),(1.,.45),(1.,.05))],[(a,-.2,b) for a,b in((-1,0),(-1,.3),(-.5,1),(0,1),(.5,1),(1,.3),(1,0))],[(0,-1,-.5)]*7,.030,.007); g.poe(V,F,cll,{'foot_'+l:1.})
LAM=((-.020,.053,.140),(-.075,.055,.104))
def vcorte(z0,k,tras=0):
    """linhas em V: dentro fica z > z0+k*|x|"""
    f=lambda C:(C[:,1]>.0) if tras else (C[:,1]<.03); return [((0,0,z0),(k,0,-1),lambda C:(C[:,0]>=-.002)&(C[:,0]<.21)&f(C)),((0,0,z0),(-k,0,-1),lambda C:(C[:,0]<=.002)&(C[:,0]>-.21)&f(C))]
def debrum(g,ret,cl,larg=.018,h=.007,fil=None,off=.0,tom=1.,passo=.022):
    """cordao na beirada de uma casca: ret = o que casca() devolve. fil(P)->mascara dos pontos que levam o friso"""
    L,u,V=ret; nx={}
    for a,b in L: nx.setdefault(a,[]).append(b)
    while nx:
        a=next(iter(nx)); c=[a]
        while c[-1] in nx:
            b=nx[c[-1]].pop()
            if not nx[c[-1]]: del nx[c[-1]]
            c.append(b)
            if b==c[0]: break
        P=V[c]; fe=c[0]==c[-1]; P=P[:-1] if fe else P
        k=np.ones(len(P),bool) if fil is None else fil(P); 
        if not k.any(): continue
        if k.all(): TR=[(P,fe)]
        else:
            i0=int(np.where(~k)[0][0]) if fe else 0; I=[(i0+i)%len(P) for i in range(len(P))] if fe else list(range(len(P))); TR=[]; at=[]
            for i in I+[None]:
                if i is not None and k[i]: at.append(i)
                elif at: TR.append((P[at],False)); at=[]
        for Q,f in TR:
            if len(Q)<3: continue
            q=np.vstack([Q,Q[:1]]) if f else Q; s=np.r_[0,np.cumsum(np.linalg.norm(np.diff(q,axis=0),axis=1))]
            if s[-1]<.05: continue
            n=max(4,int(s[-1]/passo)); T=np.linspace(0,s[-1],n+1); T=T[:-1] if f else T; q=np.array([[np.interp(t,s,q[:,i]) for i in range(3)] for t in T]); N=g.c.normal(q); q=q+N*off; d=np.roll(q,-1,0)-np.roll(q,1,0) if f else np.gradient(q,axis=0); VV,F=fita(q,N,np.cross(N,d),larg,h,fecha=f); g.poe(VV,F,cl,None,tom)
def costura(g,R,W,u=.72,cl='linha',alt_=.010,n=2,fora=.0035,lados=()):
    """pesponto: tracos grossos ao longo da barra de uma saia/tabardo (grade R, pesos W)"""
    R=np.array(R); nl,nc=R.shape[:2]; W={k:np.asarray(v).reshape(nl,nc) for k,v in W.items()}; a,b=R[-2],R[-1]; c=R.reshape(-1,3).mean(0)
    def traco(p0,p1,w0,w1,up):
        nn=np.cross(p1-p0,up); nn=un(nn*np.sign(nn@(p0-c*A(1,1,0)-A(0,0,p0[2])))); h=un(up)*alt_/2; V=np.array([p0-h,p1-h,p1+h,p0+h])+nn*fora; F=(0,1,2,3); F=F if np.cross(V[1]-V[0],V[2]-V[0])@nn>0 else F[::-1]; g.poe(V,[F],cl,{k:np.array([w0[k],w1[k],w1[k],w0[k]]) for k in w0})
    L=a*(1-u)+b*u; WL={k:v[-2]*(1-u)+v[-1]*u for k,v in W.items()}
    for j in range(nc-1):
        for i in range(n):
            s0,s1=(i+.18)/n,(i+.78)/n; traco(L[j]*(1-s0)+L[j+1]*s0,L[j]*(1-s1)+L[j+1]*s1,{k:v[j]*(1-s0)+v[j+1]*s0 for k,v in WL.items()},{k:v[j]*(1-s1)+v[j+1]*s1 for k,v in WL.items()},A(0,0,1))
    for j,jj in lados:
        for i in range(nl-1):
            for q in range(2):
                s0,s1=(q+.15)/2,(q+.75)/2; C0=R[:,j]*.72+R[:,jj]*.28; w={k:v[:,j] for k,v in W.items()}; p0,p1=C0[i]*(1-s0)+C0[i+1]*s0,C0[i]*(1-s1)+C0[i+1]*s1; 
                if i==nl-2 and q: continue
                traco(p0,p1,{k:v[i]*(1-s0)+v[i+1]*s0 for k,v in w.items()},{k:v[i]*(1-s1)+v[i+1]*s1 for k,v in w.items()},R[i,jj]-R[i,j])
def beira(g,R,W,cl='metal',larg=.020,h=.006,quais='bed'):
    """moldura em volta de um pano (grade R): b = barra, e/d = lados"""
    R=np.array(R); nl,nc=R.shape[:2]; W={k:np.asarray(v).reshape(nl,nc) for k,v in W.items()}; I=([(i,0) for i in range(nl)] if 'e' in quais else [(nl-1,0)])+[(nl-1,j) for j in range(1,nc-1)]+([(i,nc-1) for i in range(nl-1,-1,-1)] if 'd' in quais else [(nl-1,nc-1)]); ce=R.reshape(-1,3).mean(0)*A(0,0,1); P=np.array([R[i] for i in I]); Q=[]
    for k,(i,j) in enumerate(I):
        d=un(P[min(k+1,len(P)-1)]-P[max(k-1,0)]); a=R[i,min(j+1,nc-1)]-R[i,max(j-1,0)]; b=R[min(i+1,nl-1),j]-R[max(i-1,0),j]; n=un(np.cross(a,b)); n=n if n@(P[k]-A(0,0,P[k][2]))>0 else -n; l=np.cross(n,d); q=R[max(i-1,0),min(max(j,1),nc-2)]-P[k]; l=un(l if l@q>0 else -l); Q.append([P[k]-l*.004-n*h*1.4,P[k]-l*.004+n*h,P[k]+l*larg*.8+n*h,P[k]+l*larg-n*h*.5])
    V,F=grade(Q); f=F[1]; n0=P[0]-A(0,0,P[0][2]); F=F if np.cross(V[f[1]]-V[f[0]],V[f[2]]-V[f[0]])@n0>0 else [x[::-1] for x in F]; g.poe(V,F,cl,{k:np.repeat([v[i] for i in I],4) for k,v in W.items()},[1.,1.08,.88]*(len(P)-1))
def penas(g,L,cl='metal',W=None,larg=.030,arco=.12,tons=(1.08,.92,1.,.96)):
    """fileira de penas: L = [(raiz, direcao, normal, comprimento)]"""
    for i,(o,d,n,l) in enumerate(L): folha(g,o,d,n,l,larg if np.isscalar(larg) else larg[i],cl,W,arco,tons[i%len(tons)])
def asa_ombro(g,l,filas,cl='metal',larg=.030,W=None,o=None,inc=14,r=(.108,.100,.082),arco=.20,cls=None,cam=None):
    inc-=26
    """asa de metal por cima do ombro. filas = [(ph graus do topo, comprimento, n penas, abre theta0, theta1, sobe)]; penas apontam para fora e um pouco para cima/tras"""
    s=1 if l=='l' else -1; o=g.J['upperarm_'+l]+A(s*.018,0,.012) if o is None else o; W={'clavicle_'+l:.62,'upperarm_'+l:.38}; a=rad(inc); Z=A(s*S(a),0,Co(a)); X=A(s*Co(a),0,-S(a)); Y=A(0,1,0)
    for k,(ph,co,n,t0,t1,so_) in enumerate(filas):
        for i,t in enumerate(np.linspace(t0,t1,n)):
            f=rad(ph); q=o+X*Co(rad(t))*S(f)*r[0]+Y*S(rad(t))*S(f)*r[1]+Z*Co(f)*r[2]; nn=un(X*Co(rad(t))*S(f)/r[0]+Y*S(rad(t))*S(f)/r[1]+Z*Co(f)/r[2]); d=un(X*Co(rad(t))*1.0+Y*S(rad(t))*.9+Z*so_); folha(g,q,d,nn,co*(1-.18*abs(t)/90),larg*(1-.1*k),(cls[k] if cls else cl),W,arco,(1.08,.9,1.)[i%3])
    return o,X,Y,Z,W
def placa_ombro(o,X,Y,Z,r):
    return lambda f,t,h=0.:o+(X*Co(rad(t))*S(rad(f))*(r[0]+h)+Y*S(rad(t))*S(rad(f))*(r[1]+h)+Z*Co(rad(f))*(r[2]+h))
def joelho(g,l,cl='metal',barra='metal',gema=None,w=.060,h=.085,bico=0.,asas=0,clasa='metal',off=.030,z=.0):
    k=g.J['calf_'+l]; W={'calf_'+l:.65,'thigh_'+l:.35}; p=g.c.raio(k+A(0,0,z),(0,-1,0),off)[0]; placa(g,p,(0,-1,.05),(0,0,1),w,h,cl,barra,((0,1.05),(.62,.50),(1,.10),(.55,-.55),(0,-1.),(-.55,-.55),(-1,.10),(-.62,.50)),.016,W,curvo=.022)
    if gema: q=p+A(0,-.020,0); estrela(g,(0,0),losango(w*.44,h*.52),lambda x,zz,hh:(q+A(x,-hh-.002,zz),W),gema,.014)
    if asas:
        for s in(-1,1):
            for i,(a,c) in enumerate(((28,1.),(52,.92),(76,.78),(100,.6))[:asas]): folha(g,p+A(s*w*.62,.010,-.012-.008*i),A(s*S(rad(a)),.55,Co(rad(a))),A(s*.6,-.8,.1),.115*c,.020,clasa,W,.10,1.06 if i%2 else .9)
    return p
def salto(g,l,cl='sola'): J=g.J; o=J['foot_'+l]; V,F=caixa6((o[0],o[1]+.030,.012),(.026,0,0),(0,.022,0),(0,0,.014)); g.poe(V,F,cl,{'foot_'+l:1.})
def sapato(g,l,cl,bico=None,barra=None,laminas=0,cll=None):
    """pe de metal: casca da malha + biqueira em bico + laminas"""
    J=g.J; an=J['foot_'+l]; bl=J['ball_'+l]; W={'foot_'+l:.2,'ball_'+l:.8}; e=g.B['pe']
    if bico: casco(g,A(an[0]+.006*(1 if l=='l' else -1),bl[1]+.012,.004),((0,-1,0),(1,0,0),(0,0,1)),(.120*e,.062*e,.062),None,bico,None,(-90,90),(0,90),8,3,.005,W=W,bico=.22)
    for i in range(laminas): t=i/max(1,laminas-1); y=an[1]-.040-.050*t; P,_=volta(g,(an[0],y,.030+.022*(1-t)),un(A(0,-.75,.45)),.030,cll or barra or cl,.008,.012,9,{'foot_'+l:1.},ang=(0,180),mx=.16)
def colar(g,o,d,larg,cl,esp=.010,off=.010,n=16,W=None,ang=None,rmax=.080):
    """faixa em volta do pescoco; o raio lateral nao escapa pelo ombro"""
    d=un(d); x=un(A(1,0,0)-d*d[0]); y=np.cross(d,x); T=np.radians(np.linspace(*ang,n+1)) if ang else np.radians(np.linspace(0,360,n,endpoint=False)); D=[x*Co(t)+y*S(t) for t in T]; o=A(*o); P=g.c.raio(o,np.array(D),off,mx=.3); r=np.linalg.norm(P-o,axis=1); P=o+np.array(D)*np.minimum(r,rmax+off)[:,None]; V,F=fita(P,D,[d]*len(D),larg,esp,fecha=ang is None); g.poe(V,F,cl,W)
def gola(g,cl,barra=None,alt_=.062,abre=28,z=.016,off=.012):
    J=g.J; W={'spine_03':.5,'neck_01':.5}; o=(0,.010,J['neck_01'][2]+z); a=(270+abre-360,270-abre); colar(g,o,(0,-.22,1),alt_,cl,.011,off,16,W,a,.066)
    if barra: colar(g,A(*o)+A(0,-.1,.45)*alt_,(0,-.22,1),.016,barra,.015,off,16,W,a,.066); colar(g,A(*o)-A(0,-.1,.45)*alt_,(0,-.22,1),.014,barra,.015,off,16,W,a,.068)
def torso(g,z0,z1,cl,barra='metal',off=.015,v=0.,k=.0,x=.158,tras=None,lb=.018,bico=0.,classe=None):
    """couraca: de z0 a z1 (na frente desce em V: z1+k|x|); bico = a barra de baixo desce no meio"""
    zt=z1 if tras is None else tras
    r=g.casca(lambda C:(np.abs(C[:,0])<x)&(C[:,2]>z0-bico*np.maximum(0,1-np.abs(C[:,0])/.14)*(C[:,1]<0))&np.where(C[:,1]<.02,C[:,2]<z1+k*np.abs(C[:,0]),C[:,2]<zt),off,classe or cl); barra and debrum(g,r,barra,lb,.007); return r
def perna_placa(g,l,zb,cl,barra,pe_=None,bico=None,lam=2,joe=None,tom=1.,t0=.10,abre=.010,fr=None,cll=None,meio=None):
    """greva + sapato. joe = dict de joelho()"""
    s=1 if l=='l' else -1; J=g.J; sapato_(g,l,pe_ or cl,bico,'sola',LAM[:lam],cll or barra); cano(g,l,'canela',t0,.90,.014,cl,barra,.020,abre=abre,m=4)
    if fr:   # quilha na canela
        a,b=J['calf_'+l],J['foot_'+l]; P=[g.c.raio(a+(b-a)*t,(0,-1,0),.022,mx=.2)[0] for t in(.16,.38,.62,.84)]; V,F=fita(P,[(0,-1,0)]*4,[(1,0,0)]*4,.026,.010); g.poe(V,F,fr,{'calf_'+l:1.})
    volta(g,J['calf_'+l]+(J['foot_'+l]-J['calf_'+l])*.92,(0,.15,1),.026,barra,.010,.016,10,{'calf_'+l:.5,'foot_'+l:.5})
    if joe: joelho(g,l,**joe)
def braco_placa(g,l,cl,barra,t0=.30,t1=.96,abre=.014,ponta_=None,gema=None,off=.012):
    """bracadeira; ponta_ = (classe, comprimento) aba que sobe no cotovelo"""
    s=1 if l=='l' else -1; cano(g,l,'ante',t0,t1,off,cl,barra,.018,abre=abre,m=3); a,b=g.J['lowerarm_'+l],g.J['hand_'+l]; W={'lowerarm_'+l:1.}
    if ponta_ and l=='r':
        for dz,k in((.0,1.),(.55,.8),(-.55,.8)): d=un(A(0,-dz*.9,1)); p=g.c.raio(a+(b-a)*(t0+.10),d,off+.008,mx=.2)[0]; folha(g,p,A(-s*.9,0,0)+d*.55,d,ponta_[1]*k,.024,ponta_[0],W,-.10)
    if gema: p=g.c.raio(a+(b-a)*(t0+t1)/2,(0,0,1),off+.004,mx=.2)[0]; estrela(g,(0,0),losango(.030,.019),lambda x,z,h:(p+A(x*s,z,h),W),barra,.008,n=(0,0,1)); estrela(g,(0,0),losango(.021,.013),lambda x,z,h:(p+A(x*s,z,h+.005),W),gema,.012,n=(0,0,1))
def gema_corpo(g,x,z,a,b,cl='gema',mb='metal',off=.02,W=None,o=None,d=None):
    """losango com moldura no peito/cinto"""
    d=A(x*3,-1,0) if d is None else A(*d); p=noC(g,centro(g,z),d,off) if o is None else A(*o); M=no_corpo(g,p,d,W=W); estrela(g,(0,0),losango(a*1.45,b*1.4),M,mb,.012,n=d); estrela(g,(0,0),losango(a,b),lambda x,z,h:M(x,z,h+.006),cl,.018,n=d,claro=1.22,escuro=.84); return p
def coroa(c,cl,sobe=0.,larg=.020,frente=124):
    """tiara em volta da testa"""
    T=np.radians(np.linspace(-115,115,15)); P=np.array([c.m(122*S(t),-14+(frente+14)*Co(t) if Co(t)>0 else -14+40*Co(t),196+22*Co(t)+sobe*max(0,Co(t))**6) for t in T]); N=np.array([(S(t),-Co(t),.15) for t in T]); V,F=fita(P,N,[(0,0,1)]*15,larg,.007); c.g.poe(V,F,cl,CABE)
def rabo(c,P,cls,L,H=16,amarra=None,W=None):
    """rabo de cavalo: P = [caminhos em px]; cls = cor de cada bloco"""
    def w(V,u): a=sm((u-.12)/.42); b=sm((u-.50)/.45); return {'head':1-a,'cab2':a*(1-b),'cab3':a*b}
    c.fio([(0,-104,236),(0,-180,288),(0,-252,262),(0,-286,150),(0,-292,30),(0,-300,-60)],[30,66,84,80,60,10],46,cls[0],W or w,n=2)   # miolo: sem ele o rabo parece oco visto de frente
    for p,cl,l in zip(P,cls,L): c.fio(p,l,H,cl,W or w,n=2)
# ---------------------------------------------------------------- escudo (osso arma_l: pegada na origem, +y = frente do escudo, +z = em cima, -x = antebraco)
AL={'arma_l':1.}; CX,CY=-.115,.092
class Escudo:
    def __init__(s,g,C,cl,aro='metal',w=.036,quina=.055,e=.018,costa='couro2',cz=0.,alt_aro=.012):
        """C = metade direita do contorno (x>=0), do topo a ponta, (x,z). quina = quanto o meio fica a frente da beirada"""
        s.g=g; C=[(float(a),float(b)) for a,b in C]; s.R=C+[(-a,b) for a,b in C[::-1] if a>1e-6]; s.mx=max(a for a,_ in C); s.q=quina; s.cz=cz; n=len(s.R); K=A(*s.R[0])*0; I=[]
        for i in range(n):
            p,a,b=A(*s.R[i]),A(*s.R[i-1]),A(*s.R[(i+1)%n]); u,v=un(p-a),un(b-p); n1,n2=A(-u[1],u[0]),A(-v[1],v[0]); m=un(n1+n2); m=m if m@(A(0,-.02)-p)>0 or True else -m; I.append(p+m*w/max(.45,m@n1)*1.)
        ar=lambda L:sum(L[i-1][0]*L[i][1]-L[i][0]*L[i-1][1] for i in range(len(L)))/2
        if ar(s.R)<0: I=[2*A(*p)-i for p,i in zip(s.R,I)]
        s.I=[(0. if abs(s.R[i][0])<1e-6 else float(q[0]),float(q[1])) for i,q in enumerate(I)]
        ca=[[s.M(x,z,-e)[0] for x,z in s.R],[s.M(x*.995,z*.995,alt_aro)[0] for x,z in s.R],[s.M((x+a)/2,(z+b)/2,alt_aro*1.7)[0] for (x,z),(a,b) in zip(s.R,s.I)],[s.M(a,b,alt_aro*.9)[0] for a,b in s.I],[s.M(a,b,-.001)[0] for a,b in s.I]]; V,F=grade(ca,1); f=F[n]; nn=np.cross(V[f[1]]-V[f[0]],V[f[2]]-V[f[0]]); F=F if nn[1]>0 else [x[::-1] for x in F]; g.poe(V,F,aro,AL,[(.72,1.02,.90,.7)[i//n]*(1.05 if (i%n)%2 else .95) for i in range(len(F))])
        relevo(g,s.I,s.M,cl,0.,None,(0,),(),1.,-.001,(0,1,0))
        V,F,_=plano_poli([(x*.985,z*.985) for x,z in s.R],(0,)); Q=np.array([s.M(x,z,-e-.001)[0] for x,z in V]); g.poe(Q,[f if np.cross(Q[f[1]]-Q[f[0]],Q[f[2]]-Q[f[0]])[1]<0 else f[::-1] for f in F],costa,AL)
        # correia no antebraco e pega
        for x in(-.02,-.16): V,F=caixa6((x,.032,0),(.012,0,0),(0,.040,0),(0,0,.046)); g.poe(V,F,'couro',AL,.8)
        V,F=tubo([(0,0,-.060),(0,0,.060)],.011,6); g.poe(V,vira_(V,F),'couro',AL); [g.poe(*caixa6((0,.028,z),(.010,0,0),(0,.030,0),(0,0,.008)),'couro',AL) for z in(-.056,.056)]
    def M(s,x,z,h): return A(CX-x,CY+s.q*(1-min(1,abs(x)/s.mx))+h,z+s.cz),AL
    def rel(s,P,cl,h=.008,tom=1.,dx=0,dz=0,k=1.,kz=None): relevo(s.g,[(x*k+dx,z*(kz or k)+dz) for x,z in P],s.M,cl,h,None,(0,),(),tom,-.002,(0,1,0))
    def est(s,o,R,cl,h=.02,**k): estrela(s.g,o,R,s.M,cl,h,n=(0,1,0),**k)
    def gema(s,x,z,a,b,cl='gema',mb='metal',h=.016): s.est((x,z),losango(a*1.42,b*1.36),mb,h*.8); s.est((x,z),losango(a,b),cl,h*1.9,claro=1.2,escuro=.82)
    def pena(s,o,d,l,w,cl='metal',tom=1.,h=.012,arco=.05): p=s.M(o[0],o[1],h)[0]; folha(s.g,p,(-d[0],0,d[1]),(0,1,0),l,w,cl,AL,arco,tom)
# ---------------------------------------------------------------- espada (osso arma: pegada na origem, lamina +z, largura em x)
AR={'arma':1.}
class Espada:
    def __init__(s,g,P,esp=.014,cl='aco',fio='fio',lf=.34,zg=.075,cabo_='couro2',volta_=None,pomo='metal',zp=-.105,r=.0155,pr=.027):
        """P = [(z,meia largura)] do talao a ponta"""
        s.g=g; s.esp=esp
        for k in(-1,1): lamina(g,[(k*w,z) for z,w in P],[(0,z) for z,_ in P],esp,cl,fio,lf=lf,tom=1. if k>0 else .9)
        cabo(g,zp,zg,r,cabo_,voltas=(volta_ or 'couro',zp+.012,zg-.012,7)); V,F=tubo([(0,0,zp-.046),(0,0,zp-.030),(0,0,zp-.008),(0,0,zp+.004)],[pr*.45,pr,pr*.9,pr*.55],6); pomo and g.poe(V,vira_(V,F),pomo,AR,[1.08 if i%2 else .9 for i in range(len(F))])
    def M(s,y): return lambda x,z,h:(A(x,y*(s.esp+h),z),AR)
    def rel(s,P,cl,h=.006,tom=1.,base=-.004):
        for y in(-1,1): relevo(s.g,P,s.M(y),cl,h,None,(0,),(),tom,base,(0,y,0))
    def est(s,o,R,cl,h=.012,sobe=0.,**k):
        for y in(-1,1): M=s.M(y); estrela(s.g,o,R,lambda x,z,hh:M(x,z,hh+sobe),cl,h,n=(0,y,0),**k)
    def gema(s,z,a,b,cl='gema',mb='metal',h=.018): s.est((0,z),losango(a*1.5,b*1.45),mb,h*.7,.004); s.est((0,z),losango(a,b),cl,h*1.3,.004,claro=1.2,escuro=.82)
    def braco(s,P,w,e,cl='metal',dois=1):
        """haste da guarda: P em (x,z), w larguras, e espessuras"""
        for k in((1,-1) if dois else (1,)): galho(s.g,[(k*x,0,z) for x,z in P],w,e,cl,AR,(0,0,1) if abs(P[-1][0]-P[0][0])>abs(P[-1][1]-P[0][1]) else (1,0,0),6)
# ---------------------------------------------------------------- cores
CARA=dict(pele=(255,196,152),pele2=(222,126,98),palp=(214,140,108),labio=(190,78,64),boca=(96,38,32),narina=(168,92,72),sobr=(84,36,22),cilio=(40,20,22),olho=(252,248,240),iris=(44,178,74),iris2=(16,84,44),iris3=(138,238,104),cabelo=(204,84,36),linha=(244,182,62),fio=(238,242,250),aco=(190,196,210))
def cores(**k): return dict(BASE,**{**CARA,**k})
