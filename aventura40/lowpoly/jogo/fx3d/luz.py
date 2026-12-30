# pecas de luz: malha facetada com calor (k: 0 borda ambar .. 1 nucleo branco) e alfa por vertice; render ortografico a 40 graus
import sys; sys.path[:0]=['/home/claude/gente']; import cena3d as C3, bpy, math, numpy as np, json, os
from PIL import Image; from mathutils import Vector
V=lambda *a:np.array(a,float); un=lambda v:v/max(np.linalg.norm(v),1e-9); TAU=2*math.pi; EL=math.radians(40); SE,CE=math.sin(EL),math.cos(EL); PPM=102.5; VISTA=V(0,-CE,SE)
OURO=[(-.45,(96,24,8)),(-.1,(160,58,8)),(.2,(226,112,14)),(.48,(255,176,34)),(.74,(255,222,104)),(1.,(255,252,232))]
FOGO=[(-.45,(84,8,14)),(-.1,(150,16,12)),(.2,(222,44,12)),(.48,(255,112,16)),(.74,(255,196,52)),(1.,(255,250,220))]
class L:
    def __init__(s): s.P=[];s.K=[];s.A=[];s.F=[]
    def v(s,p,k,a=1.): s.P.append(np.array(p,float));s.K.append(float(k));s.A.append(float(a));return len(s.P)-1
    def f(s,*i): s.F.append(list(i))
    def junta(s,o): n=len(s.P);s.P+=o.P;s.K+=o.K;s.A+=o.A;s.F+=[[i+n for i in f] for f in o.F];return s
    def move(s,R=np.eye(3),t=0): s.P=[R@p+t for p in s.P];return s
    def esp(s): o=L();o.P=[p*V(-1,1,1) for p in s.P];o.K=s.K[:];o.A=s.A[:];o.F=[f[::-1] for f in s.F];return o
def rot(e,g):
    c,q=math.cos(math.radians(g)),math.sin(math.radians(g)); return np.array([[c,-q,0],[q,c,0],[0,0,1]]) if e=='z' else np.array([[1,0,0],[0,c,-q],[0,q,c]]) if e=='x' else np.array([[c,0,q],[0,1,0],[-q,0,c]])
def aneis(R,K,A,pts0=None,pts1=None):   # R: lista de aneis (mesmo numero de pontos); K,A por anel ou por ponto
    m=L(); I=[]; n=len(R[0]); g=lambda q,i,j:q[i][j] if hasattr(q[i],'__len__') else q[i]
    for i,r in enumerate(R): I.append([m.v(p,g(K,i,j),g(A,i,j)) for j,p in enumerate(r)])
    for a,b in zip(I,I[1:]):
        for j in range(n): k=(j+1)%n; m.f(a[j],a[k],b[k],b[j])
    for i,e in((0,pts0),(-1,pts1)):
        c=m.v(np.mean(R[i],0) if e is None else e,np.mean(K[i]),np.mean(A[i])); r=I[i]
        for j in range(n): m.f(c,r[j],r[(j+1)%n])
    return m
def tub(C,rr,seg=6,K=.5,A=1.,up=V(0,0,1),fase=.5,ponta=(0,0)):   # rr: (largura, altura) por ponto
    C=[np.array(c,float) for c in C]; n=len(C); K=K if hasattr(K,'__len__') else [K]*n; A=A if hasattr(A,'__len__') else [A]*n; R=[]
    for i,c in enumerate(C):
        d=un(C[min(i+1,n-1)]-C[max(i-1,0)]); Y=un(up-d*(up@d)); X=np.cross(d,Y); a,b=rr[i] if hasattr(rr[i],'__len__') else (rr[i],)*2
        R.append([c+X*a*math.cos(TAU*(j+fase)/seg)+Y*b*math.sin(TAU*(j+fase)/seg) for j in range(seg)])
    return aneis(R,K,A,C[0]-un(C[1]-C[0])*ponta[0],C[-1]+un(C[-1]-C[-2])*ponta[1])
PENA=((0,.38),(.16,.80),(.50,1.),(.80,.86),(.94,.46),(1,.06)); CHAMA=((0,.42),(.18,.92),(.42,1.),(.68,.66),(.88,.28),(1,.03)); BLOCO=((0,.72),(.30,1.),(.68,.86),(.93,.40),(1,.10))
def lam(b,d,n,comp,larg,esp=.25,perf=PENA,k=(.9,.35),kb=-.28,a=(1,.7),curva=0,onda=0,fase=0,tomba=0):
    """lamina facetada: nervura clara no meio, borda escura. curva: desvio lateral na ponta; onda: serpenteio; tomba: desvio na normal"""
    d=un(np.array(d,float)); n=un(np.array(n,float)-d*(np.array(n,float)@d)); s=np.cross(d,n); R=[];K=[];A=[]
    for t,w in perf:
        c=np.array(b,float)+d*comp*t+s*(curva*t*t+onda*math.sin(TAU*(t*.9)+fase)*t)+n*tomba*t*t; w=w*larg/2; h=w*esp*2; kk=k[0]+(k[1]-k[0])*t**1.2; R.append([c-s*w,c+n*h,c+s*w,c-n*h]); K.append([kk+kb,kk,kk+kb,kk]); u=max(0,(t-.45)/.55); aa=a[0]+(a[1]-a[0])*u**1.3; A.append([aa*(1-.12*u),aa,aa*(1-.12*u),aa])
    return aneis(R,K,A)
def ik(a,b,l1,l2,po):   # junta do meio, dobrando para po
    d=b-a; D=min(np.linalg.norm(d),(l1+l2)*.995); d=un(d); x=(l1*l1-l2*l2+D*D)/(2*D); r=math.sqrt(max(0,l1*l1-x*x)); return a+d*x+un(po-d*(po@d))*r, a+d*D
def smooth(t): t=min(max(t,0),1); return t*t*(3-2*t)
# ---------- cena ----------
def material(rampa,luz=.24,frente=.20,ao=.30,dist=.22,forca=1.0):
    m=bpy.data.materials.new('luz'); m.use_nodes=True; t=m.node_tree; t.nodes.clear(); N=t.nodes.new; k=lambda a,b:t.links.new(a,b)
    ak=N('ShaderNodeAttribute');ak.attribute_name='k';aa=N('ShaderNodeAttribute');aa.attribute_name='a';ge=N('ShaderNodeNewGeometry')
    def dot(v): q=N('ShaderNodeVectorMath');q.operation='DOT_PRODUCT';k(ge.outputs['True Normal'],q.inputs[0]);q.inputs[1].default_value=v;return q.outputs['Value']
    def ma(op,a,b,c=None):
        q=N('ShaderNodeMath');q.operation=op
        for i,x in enumerate((a,b,c)):
            if x is None: continue
            if isinstance(x,(int,float)): q.inputs[i].default_value=x
            else: k(x,q.inputs[i])
        return q.outputs[0]
    oc=N('ShaderNodeAmbientOcclusion');oc.samples=6;oc.inputs['Distance'].default_value=dist
    s=ma('MULTIPLY_ADD',dot(tuple(un(V(-.55,-.35,.80)))),luz,ak.outputs['Fac']); s=ma('MULTIPLY_ADD',ma('SUBTRACT',dot(tuple(VISTA)),.6),frente,s); s=ma('MULTIPLY_ADD',ma('SUBTRACT',oc.outputs['AO'],1.),ao,s)
    a0,a1=rampa[0][0],rampa[-1][0]; s=ma('DIVIDE',ma('SUBTRACT',s,a0),a1-a0); r=N('ShaderNodeValToRGB');e=r.color_ramp.elements
    while len(e)<len(rampa): e.new(.5)
    for q,(p,c) in zip(e,rampa): q.position=(p-a0)/(a1-a0);q.color=(*[(x/255)**2.2 for x in c],1)
    for q,(p,c) in zip(e,rampa): q.color=(*[(x/255)**2.2 for x in c],1)
    k(s,r.inputs[0]); em=N('ShaderNodeEmission');k(r.outputs[0],em.inputs[0]);em.inputs[1].default_value=forca; tr=N('ShaderNodeBsdfTransparent');mx=N('ShaderNodeMixShader');k(aa.outputs['Fac'],mx.inputs[0]);k(tr.outputs[0],mx.inputs[1]);k(em.outputs[0],mx.inputs[2]);o=N('ShaderNodeOutputMaterial');k(mx.outputs[0],o.inputs[0]);return m
def tela(P): return np.stack([P[:,0],-(P[:,1]*SE+P[:,2]*CE)],1)*PPM   # px a partir do ponto de apoio, y para baixo
def folha(nome,malhas,giros,rampa,am=40,col=None,so=None,**mk_):
    """malhas[q]: quadro; giros: graus em z, um por linha. Celula sai do tamanho justo, ancora em pixel inteiro."""
    sc=C3.zera(); [bpy.data.objects.remove(o) for o in list(sc.objects)]; sc.cycles.samples=am; sc.cycles.transparent_max_bounces=24; sc.cycles.max_bounces=0; sc.render.filter_size=1.1; mt=material(rampa,**mk_); B=[]
    var=isinstance(malhas[0],list); MM=malhas if var else [malhas]*len(giros); malhas=MM[0]   # var: uma lista de quadros por direcao
    for gi_,g in enumerate(giros):
        for m in MM[gi_]: q=tela(np.array(m.P)@rot('z',g).T); B.append((q.min(0),q.max(0)))
    lo=np.floor(np.min([b[0] for b in B],0))-3; hi=np.maximum(np.ceil(np.max([b[1] for b in B],0))+3,4); W,H=[int(x) for x in hi-lo]; W+=W%2; H+=H%2; an=[int(-lo[0]),int(-lo[1])]
    c=bpy.data.objects.new('cam',bpy.data.cameras.new('cam')); sc.collection.objects.link(c); c.data.type='ORTHO'; c.data.ortho_scale=max(W,H)/PPM; c.data.clip_end=100; c.rotation_euler=(math.radians(50),0,0); r=V(1,0,0);u=V(0,SE,CE); c.location=Vector(r*(W/2-an[0])/PPM-u*(H/2-an[1])/PPM+VISTA*30); sc.camera=c; sc.render.resolution_x=W; sc.render.resolution_y=H
    ob=[]
    for m in (sum(MM,[]) if var else malhas):
        me=bpy.data.meshes.new('m'); me.from_pydata([tuple(p) for p in m.P],[],m.F)
        for n,D in(('k',m.K),('a',m.A)): me.attributes.new(n,'FLOAT','POINT').data.foreach_set('value',np.array(D,np.float32))
        me.materials.append(mt); o=bpy.data.objects.new('o',me); sc.collection.objects.link(o); o.hide_render=True; ob.append(o)
    nq,ng=len(malhas),len(giros); lin=ng; C=nq
    if col: C=col; lin=nq*ng//col
    S=Image.new('RGBA',(W*C,H*lin)); i=0
    for gi,g in enumerate(giros):
        for q,o in enumerate(ob[gi*nq:gi*nq+nq] if var else ob):
            if so is None or (gi,q) in so:
                o.rotation_euler=(0,0,math.radians(g)); o.hide_render=False; im=C3.foto(sc,f'/tmp/fx_{nome}.png'); o.hide_render=True; S.paste(im,(i%C*W,i//C*H))
            i+=1
    tri=sum(len(f)-2 for f in malhas[0].F); d=dict(arquivo=nome+'.png',celula=[W,H],ancora=an,colunas=C,linhas=lin,quadros=nq,ppm=PPM); print(nome,d,'tri',tri,S.size)
    if so is None:
        S.save(nome+'.png'); import fcntl
        with open('.trava','w') as t: fcntl.flock(t,2); J=json.load(open('pecas.json')) if os.path.exists('pecas.json') else {}; J[nome]=d; json.dump(J,open('pecas.json','w'),indent=1,ensure_ascii=False)
    else: S.save(f'q/{nome}.png')
    return S,d
def grama(S,arq,esc=1): W=Image.new('RGBA',S.size,(92,130,72,255)); W.alpha_composite(S); W=W.convert('RGB'); W=W.resize((int(W.width*esc),int(W.height*esc)),Image.LANCZOS) if esc!=1 else W; W.save(arq)
