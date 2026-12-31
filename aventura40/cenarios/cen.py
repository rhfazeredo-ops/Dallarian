"""Base dos cenários 40°: 40 px = 1 unidade. Cada mapa importa isto, monta as peças e chama fecha()."""
import json,random,sys,os
import os as _os; _os.environ["OPENCV_IO_ENABLE_OPENEXR"]="1"
from cena3d import *
from pix import *
from mathutils import noise
from scipy import ndimage as N
# ESCALA REAL (regra do dono): 1 unidade = 1,7 m = 54 px. Pessoa 1,8 m = 1,05 u; porta 1,4 u; casa 4,4 x 3 u; poste 1,8 u; rua de vila 3 u; avenida 6 u.
PP=54; IW,IH=map(int,os.environ.get('TAM','1512x1026').split('x')); SE,CO=math.sin(math.radians(40)),math.cos(math.radians(40)); CY=float(os.environ.get('CENTRO','.75')); W0,H0,CY0,ANT=IW,IH,CY,0; ANEL=os.environ.get('ANEL'); LX,LY=IW/PP/2,IH/PP/2/.6428
if ANEL: ANT=H0 if ANEL=='sul' else H0//2; IW,IH=W0*2,H0*2; CY+=(ANT-H0/2)/PP/SE; os.environ.setdefault('SS_','1')   # mapa pronto com campo novo em volta (anel.py)
sc=zera(); rs=random.uniform; TESTE='t' in sys.argv; SS=int(os.environ['SS_']) if os.environ.get('SS_') else 2 if TESTE or os.environ.get('LEVE') else 4 if IW<1700 else 3
sol=bpy.data.objects['sol']; sol.data.energy=3.4; sol.data.color=(1,.86,.62); sol.rotation_euler=(math.radians(40),math.radians(-42),0)
camera(sc,IW/PP,(0,CY,0),IW,elev=40); sc.render.resolution_x=IW*SS; sc.render.resolution_y=IH*SS
lin=lambda c:tuple((v/255)**2.2 for v in c)
def fbm(x,y,s,z=0): return noise.fractal(Vector((x*s,y*s,z)),1,2,4)
import re
EXT_=os.environ.get('EXTRAI'); CSM={}   # tons de cada material (o modelo novo tira daqui o claro e o escuro)
_mat1=mat
def _mat0(nome,cor,emit=0,metal=0):   # toda cor lisa entra na tabela de tons (sem isso o claro/escuro dela saía cinza)
    m=_mat1(nome,cor,emit,metal); EXT_ and CSM.setdefault(m.name,[tuple(v*.8 for v in cor),tuple(cor),tuple(min(255,v*1.18) for v in cor)]); return m
def tipo_(n):
    n=n.lower()
    if n.startswith('brasa'): return 'liso'
    for ts,k in ((('mad','man','mae','cas','quei','tro','caule','seca','cour','rch','cort'),'madeira'),(('ped','mr','pv','pw','marm','mar0','mar1','mar2','mr','pdr','marf','prata','arn','bas','are','gel0','gel1','gel2','sol0','sol1','orc0','orc1','brc','br2','bra','prt','barro'),'pedra'),(('par',),'reboco'),(('pal',),'palha'),(('neve','nvb','nevd'),'neve')):
        if n.startswith(ts): return k
    if re.fullmatch(r'r[apbxd]?\d+|b\d',n): return 'pedra'
    if n[:1] in 'flousagv' and n[1:].isdigit() or n.startswith(('pin','folj','musg')): return 'folha'
    return 'liso'
class No:   # conta com nós, para escrever textura como fórmula
    def __init__(s,t,k): s.t,s.k=t,k
    def _o(s,op,b=0,c=None):
        n=s.t.nodes.new('ShaderNodeMath'); n.operation=op
        for i,v in enumerate((s,b,c)):
            if v is None: continue
            s.t.links.new(v.k,n.inputs[i]) if isinstance(v,No) else setattr(n.inputs[i],'default_value',v)
        return No(s.t,n.outputs[0])
    def __add__(s,b): return s._o('ADD',b)
    def __sub__(s,b): return s._o('SUBTRACT',b)
    def __mul__(s,b): return s._o('MULTIPLY',b)
    def __lt__(s,b): return s._o('LESS_THAN',b)
    def __gt__(s,b): return s._o('GREATER_THAN',b)
    def fl(s): return s._o('FLOOR')
    def fr(s): return s._o('FRACT')
    def mx(s,b): return s._o('MAXIMUM',b)
    def mn(s,b): return s._o('MINIMUM',b)
def tex_(t,k,x,y,z,**p):
    c=t.nodes.new('ShaderNodeCombineXYZ'); [t.links.new(v.k,c.inputs[i]) if isinstance(v,No) else setattr(c.inputs[i],'default_value',v) for i,v in enumerate((x,y,z))]
    n=t.nodes.new(dict(n='ShaderNodeTexNoise',w='ShaderNodeTexWhiteNoise',v='ShaderNodeTexVoronoi')[k]); t.links.new(c.outputs[0],n.inputs['Vector'])
    if k=='n': n.inputs['Scale'].default_value=1; n.inputs['Detail'].default_value=p.get('det',1)
    if k=='v': n.inputs['Scale'].default_value=1; n.feature=p.get('f','F1'); return No(t,n.outputs[p.get('s','Color' if p.get('f','F1')=='F1' else 'Distance')])
    return No(t,n.outputs[0])
def tons_(cs):   # 3 tons viram 5: um mais fundo e um mais aceso
    cs=[tuple(map(float,c)) for c in cs]; f=lambda c,k,p,m:tuple(max(0,min(255,v*k*(1-m)+q*m)) for v,q in zip(c,p)); return [f(cs[0],.80,(60,46,110),.10),cs[0],cs[1],cs[2],f(cs[2],1.12,(255,240,200),.12)]
def matr(nome,cs,esc=3,det=2,tipo=None):
    m=_mat0(nome,cs[0]); CSM[m.name]=[tuple(c) for c in cs]; k=tipo or tipo_(nome); m['tipo']=k; t=m.node_tree; b=[n for n in t.nodes if n.type=='BSDF_PRINCIPLED'][0]; b.inputs['Roughness'].default_value=.9; T=tons_(cs)
    a=t.nodes.new('ShaderNodeVertexColor'); a.layer_name='uvx'; sp=t.nodes.new('ShaderNodeSeparateColor'); t.links.new(a.outputs[0],sp.inputs[0]); u,v,w=[No(t,o) for o in sp.outputs[:3]]; q=No(t,a.outputs[1])   # u, v em metros de jogo; w = largura da face (só caixas); q = sorteio da peça
    ps=t.nodes.new('ShaderNodeNewGeometry'); se=t.nodes.new('ShaderNodeSeparateXYZ'); t.links.new(ps.outputs['Position'],se.inputs[0]); X,Y,Z=[No(t,o) for o in se.outputs]; esc_=None; e2=None
    ram=[(0,1),(.43,2),(.60,3)]
    if k=='madeira':
        n=tex_(t,'n',u*1.5+q*37,v*13,q*11,det=2); p=(v*(1/.21)+q*7).fl(); wn=tex_(t,'w',p,q*91,0); big=w>.33; F=n*.62+(wn*.42+.08)*big+(No(t,q.k)*.5)*(big*-1+1)*.76; ram=[(0,0),(.36,1),(.47,2),(.60,3),(.70,4)]; esc_=((v*(1/.21)+q*7).fr()<.13)*big; e2=.55
        no=tex_(t,'v',u*.9+q*13,v*2.6,q*5,f='F1',s='Distance'); esc_=esc_.mx((no<.10)*(w>.09)*.8)
    elif k in('pedra','tijolo'):
        rh,rw=(.3,.58) if k=='pedra' else (.17,.34); r=v*(1/rh); lin=r.fl(); uu=u*(1/rw)+(lin*.5).fr()+q*3; wn=tex_(t,'w',lin,uu.fl(),q*57); n=tex_(t,'n',X*3.1,Y*3.1,Z*3.1,det=3); bl=w>.36; F=(n*.62+wn*.36)*bl+(n*.86+q*.12+.01)*(bl*-1+1); ram=[(0,0),(.33,1),(.46,2),(.585,3),(.70,4)]
        esc_=((r.fr()<.10).mx(uu.fr()<.055))*bl; tr=tex_(t,'v',X*1.25,Y*1.25,Z*1.25,f='DISTANCE_TO_EDGE'); esc_=esc_.mx((tr<.016)*.75*(n>.5)); e2=.6
    elif k=='reboco':
        n=tex_(t,'n',X*1.7,Y*1.7,Z*2.1,det=3); suj=(Z*-1+.95)*.22; F=n-suj.mx(0); ram=[(0,0),(.30,1),(.45,2),(.56,3)]; f2=tex_(t,'n',u*1.15+q*20,v*1.4,q*9,det=2); r=v*(1/.17); uu=u*(1/.34)+(r.fl()*.5).fr(); falha=(f2>.655)*(w>.6); esc_=falha; e2=.80; tij=((r.fr()<.2).mx(uu.fr()<.12))*falha
    elif k=='folha':
        n=tex_(t,'n',X*esc*.8,Y*esc*.8,Z*esc*.8,det=1); wn=tex_(t,'v',X*7.5,Y*7.5,Z*7.5); F=n*.55+wn*.45; ram=[(0,0),(.32,1),(.45,2),(.60,3),(.72,4)]
    elif k=='palha':
        n=tex_(t,'n',u*2+q*31,v*26,Z*9,det=1); F=n; ram=[(0,0),(.38,1),(.48,2),(.58,3),(.68,4)]
    elif k=='neve': n=tex_(t,'n',X*esc,Y*esc,Z*esc,det=2); F=n; ram=[(0,1),(.40,2),(.54,3)]
    else: n=tex_(t,'n',X*esc,Y*esc,Z*esc,det=det); F=n; ram=[(0,0),(.34,1),(.46,2),(.58,3),(.69,4)]
    r=t.nodes.new('ShaderNodeValToRGB'); r.color_ramp.interpolation='CONSTANT'; t.links.new(F.k,r.inputs[0]); e=r.color_ramp.elements; e[0].position=0; e[0].color=(*lin_(T[ram[0][1]]),1); e[1].position=ram[1][0]; e[1].color=(*lin_(T[ram[1][1]]),1)
    for p,i in ram[2:]: z=e.new(p); z.color=(*lin_(T[i]),1)
    out=r.outputs[0]
    if esc_ is not None:
        x=t.nodes.new('ShaderNodeMix'); x.data_type='RGBA'; t.links.new(esc_.k,x.inputs[0]); t.links.new(out,x.inputs[6]); x.inputs[7].default_value=(*lin_((186,128,96) if k=='reboco' else tuple(v_*e2 for v_ in T[1])),1); out=x.outputs[2]
        if k=='reboco': x=t.nodes.new('ShaderNodeMix'); x.data_type='RGBA'; t.links.new(tij.k,x.inputs[0]); t.links.new(out,x.inputs[6]); x.inputs[7].default_value=(*lin_((140,92,78)),1); out=x.outputs[2]
    if os.environ.get('EXTRAI') and k in('pedra','folha','liso','neve'):
        x=t.nodes.new('ShaderNodeMix'); x.data_type='RGBA'; t.links.new(((w>.36)*-.62+.80).k,x.inputs[0]) if k=='pedra' else setattr(x.inputs[0],'default_value',.55); t.links.new(out,x.inputs[6]); x.inputs[7].default_value=(*lin_(T[2]),1); out=x.outputs[2]
    t.links.new(out,b.inputs['Base Color']); return m
lin_=lambda c:tuple((max(0,v)/255)**2.2 for v in c)
def mat(nome,cor,emit=0,metal=0):   # cor lisa; madeira e ferro ganham textura
    k=tipo_(nome)
    if not emit and k in('madeira','pedra','reboco') : return matr(nome,[tuple(v*.88 for v in cor),cor,tuple(min(255,v*1.13) for v in cor)],2.4,tipo=k)
    m=_mat0(nome,cor,emit,metal); CSM[m.name]=[tuple(v*.8 for v in cor),tuple(cor),tuple(min(255,v*1.18) for v in cor)]; return m
def tom(m,k):   # material liso com um tom do material dado: -2 fundo .. 2 aceso
    n=m.name+'~%d'%k
    if n in bpy.data.materials: return bpy.data.materials[n]
    return _mat0(n,tuple(int(v) for v in tons_(CSM.get(m.name,[(90,90,90)]*3))[k+2]))
# mapa novo: cada parte um fio de cabelo à frente da anterior (faces no mesmo plano ficavam pretas)
OC=[]; COL=[]; BR=[]; PORTAS=[]
class Peca:
    """junta caixas, cilindros e pedras numa malha só; cada parte ganha cor de identificação própria (vira linha de contorno)"""
    def __init__(s): s.v=[]; s.f=[]; s.m=[]; s.i=[]; s.M=[]; s.u=[]; s.c=None
    def add(s,vs,fs,m,mt=None,uv=None):
        b=len(s.v); s.k=getattr(s,'k',0)+1; o_=min(s.k,110)*.0005 if EXT_ else 0; s.v+=[(q[0],q[1]-.766*o_,q[2]+.643*o_) for q in((mt@Vector(p) if mt else p) for p in vs)]; m not in s.M and s.M.append(m); k=s.M.index(m); c=(random.random(),random.random(),random.random()); c=s.c or c; s.f+=[tuple(b+q for q in f) for f in fs]; s.m+=[k]*len(fs); s.i+=[c]*len(fs); s.u+=uv if uv else [None]*len(fs); return s
    def tr(s,x,y,z,rx=0,ry=0,rz=0): return Matrix.Translation((x,y,z))@Matrix.Rotation(rz,4,'Z')@Matrix.Rotation(ry,4,'Y')@Matrix.Rotation(rx,4,'X')
    def cx(s,x,y,z,a,b,c,m,rx=0,ry=0,rz=0):
        d=(a,b,c); a/=2;b/=2;c/=2; h=min(d); g=min(.045,h*.2)*Peca.QUINA if h>=.075 else 0; pe_=m.get('tipo') in('pedra','tijolo','reboco') and not(rx or ry); mt=s.tr(x,y,z,rx,ry,rz)
        def fu(ax,q):   # uv da face perpendicular a ax: u corre no lado mais comprido
            if pe_ and ax<2: return [((p[1-ax]+(0 if rz else (y,x)[ax])),p[2]+z,min(d[2],d[1-ax])) for p in q]
            o=[k for k in(0,1,2) if k!=ax]; (o.reverse() if d[o[1]]>d[o[0]]*1.02 else None); return [(p[o[0]],p[o[1]]+d[o[1]]/2,d[o[1]]) for p in q]
        if not g:
            v=[(i*a,j*b,k*c) for i in(-1,1) for j in(-1,1) for k in(-1,1)]; F=[(0,1,3,2),(4,6,7,5),(0,4,5,1),(2,3,7,6),(0,2,6,4),(1,5,7,3)]; return s.add(v,F,m,mt,[fu(ax,[v[q] for q in f]) for f,ax in zip(F,(0,0,1,1,2,2))])
        v=[]; ix={}
        for i in(-1,1):
            for j in(-1,1):
                for k in(-1,1):
                    for n,p in enumerate(((i*a,j*(b-g),k*(c-g)),(i*(a-g),j*b,k*(c-g)),(i*(a-g),j*(b-g),k*c))): ix[i,j,k,n]=len(v); v.append(p)
        R=((-1,-1),(-1,1),(1,1),(1,-1)); F=[]; U=[]
        for q in(-1,1):
            for n in range(3): f=[ix[(q,p,r,0) if n==0 else (p,q,r,1) if n==1 else (p,r,q,2)] for p,r in R]; F.append(tuple(f)); U.append(fu(n,[v[z_] for z_ in f]))
        for p in(-1,1):
            for r in(-1,1): F+=[(ix[p,r,-1,0],ix[p,r,1,0],ix[p,r,1,1],ix[p,r,-1,1]),(ix[p,-1,r,0],ix[p,1,r,0],ix[p,1,r,2],ix[p,-1,r,2]),(ix[-1,p,r,1],ix[1,p,r,1],ix[1,p,r,2],ix[-1,p,r,2])]; F+=[(ix[p,r,k,0],ix[p,r,k,1],ix[p,r,k,2]) for k in(-1,1)]
        return s.add(v,F,m,mt,U+[[(v[z_][0]+v[z_][1],v[z_][2],.05) for z_ in f] for f in F[6:]])
    def cil(s,x,y,z,r,h,m,r2=None,n=12,rx=0,ry=0,rz=0):   # base em z
        if GANCHO and r2==0 and r>=.09 and not(rx or ry) and m.name in GANCHO: return GANCHO[m.name](s,m,x,y,z,r,h)
        r2=r if r2 is None else r2; n=n if n<=8 else max(n,min(28,round(max(r,r2)*22))); v=[(math.cos(k*math.tau/n)*q,math.sin(k*math.tau/n)*q,w) for w,q in((0,r),(h,max(r2,.001))) for k in range(n)]; c_=math.tau*max(r,r2)/n; P_=.4 if max(r,r2)>.34 and h>.34 else .1; de=h>math.tau*max(r,r2)*.8 and m.get('tipo')=='madeira'; U=[[((w,q*c_) if de else (q*c_,w))+(P_,) for q,w in((k,0),(k+1,0),(k+1,h),(k,h))] for k in range(n)]+[[(p[0],p[1],.1) for p in v[n:]],[(p[0],p[1],.1) for p in v[n-1::-1]]]; return s.add(v,[(k,(k+1)%n,n+(k+1)%n,n+k) for k in range(n)]+[tuple(range(n,2*n)),tuple(range(n-1,-1,-1))],m,s.tr(x,y,z,rx,ry,rz),U)
    def tri(s,x,y,z,w,d,h,m,rz=0): w/=2;d/=2; return s.add([(-w,-d,0),(w,-d,0),(0,-d,h),(-w,d,0),(w,d,0),(0,d,h)],[(0,1,2),(3,5,4),(0,2,5,3),(1,4,5,2),(0,3,4,1)],m,s.tr(x,y,z,0,0,rz))
    def pedra(s,x,y,z,e,m,ru=.35,n=2):
        import bmesh; b=bmesh.new(); bmesh.ops.create_icosphere(b,subdivisions=n,radius=1); q=rs(0,99); vs=[]
        for v in b.verts: k=1+ru*noise.noise(v.co*1.3+Vector((q,0,0))); k=round(k*7)/7 if ru>.2 else k; vs.append(v.co*k)
        b.verts.index_update(); a=rs(0,6); fs=[[v.index for v in f.verts] for f in b.faces]; b.free(); mt=Matrix.Translation((x,y,z))@Matrix.Rotation(a,4,'Z')@Matrix.Diagonal((*e,1)); return s.add(vs,fs,m,mt)
    def linha(s,pts,r,m,n=6):
        for p,q in zip(pts,pts[1:]):
            p,q=Vector(p),Vector(q); d=q-p; mt=Matrix.Translation(p)@Vector((0,0,1)).rotation_difference(d.normalized()).to_matrix().to_4x4(); h=d.length; s.add([(math.cos(k*math.tau/n)*r,math.sin(k*math.tau/n)*r,w) for w in(0,h) for k in range(n)],[(k,(k+1)%n,n+(k+1)%n,n+k) for k in range(n)]+[tuple(range(n,2*n))],m,mt,[[(w,q*math.tau*r/n,.1) for q,w in((k,0),(k+1,0),(k+1,h),(k,h))] for k in range(n)]+[[(0,0,.1)]*n])
        return s
    def mesa(s,x,y,z,rx,ry,hs,ms,ru=.3,n=36,inc=.05,topo=None):   # rocha em camadas (estratos)
        q=rs(0,99); base=[(1+ru*noise.fractal(Vector((math.cos(k*math.tau/n)*1.1+q,math.sin(k*math.tau/n)*1.1,q)),1,2,3)) for k in range(n)]; w=z; e=1
        est=int(q*1e6); rg=random.Random(est); L=len(hs)-1; fr=lambda k:math.sin(k*math.tau/n)<.55
        for i,h in enumerate(hs):
            random.random(),random.random(),random.random(); st_=random.getstate(); random.seed(est+i); s.c=(random.random(),random.random(),random.random()); m=ms[i%len(ms)]; j=e*(1+(.05 if i%2 else -.02)); T=[tom(m,k) for k in(-1,1)]
            ga=[1+(.045 if (k*7+i*5)%4==0 else -.05 if (k*11+i*3)%5==0 else 0)+rg.uniform(-.015,.015) for k in range(n)]; an=[k*math.tau/n+(rg.uniform(-.3,.3)*math.tau/n) for k in range(n)]
            R=lambda f,z,g=1:[(x+math.cos(an[k])*rx*base[k]*j*(1+(ga[k]-1)*g)*f,y+math.sin(an[k])*ry*base[k]*j*(1+(ga[k]-1)*g)*f,z) for k in range(n)]
            an_=[R(.965,w),R(1.015,w+h*.16),R(1.0,w+h*.84),R(.955,w+h)]
            for a,b,mm in((0,1,T[0]),(1,2,m),(2,3,T[1])): s.add(an_[a]+an_[b],[(k,(k+1)%n,n+(k+1)%n,n+k) for k in range(n)],mm)
            s.add(an_[3],[tuple(range(n))],topo if topo and i==L else m)
            for k in range(0,n,1):   # rachas em pé
                if fr(k) and rg.random()<.22: a,b=Vector(an_[1][k]),Vector(an_[2][k]); d=Vector((math.cos(an[k]),math.sin(an[k]),0)); s.linha([a.lerp(b,rg.uniform(0,.3))+d*.004,a.lerp(b,.5)+d*.006+Vector((rg.uniform(-.06,.06),0,0)),b+d*.004],.022,tom(m,-2),4)
            if topo and i==L:   # beirada de cima caindo pela pedra
                s.c=(random.random(),random.random(),random.random()); C=R(1.03,w+h+.05); D_=R(1.045,w+h-.02); q_=[rg.uniform(.10,.24)*(1+1.1*(rg.random()<.25)) for _ in range(n*2)]
                s.add(C,[tuple(range(n))],topo); s.add(C+D_,[(k,n+k,n+(k+1)%n,(k+1)%n)[::-1] for k in range(n)],topo)
                for k in range(n):
                    a,b=Vector(D_[k]),Vector(D_[(k+1)%n]); c=(a+b)/2; u=lambda p,l:p-Vector((0,0,l)); s.add([a,c,u(c,q_[2*k]),u(a,q_[2*k]*.55)],[(0,3,2,1)],topo).add([c,b,u(b,q_[(2*k+2)%(2*n)]*.55),u(c,q_[2*k])],[(0,3,2,1)],topo)
                s.c=None
                for _ in range(max(2,int(rx*2))): a=rg.uniform(0,6.28); r_=rg.uniform(0,.72); g=rg.uniform(.08,.24); s.pedra(x+math.cos(a)*rx*e*r_,y+math.sin(a)*ry*e*r_,w+h+.08,(g,g*.85,g*.8),m,.4,2)
            s.c=None
            if i==0:   # pedras caídas no pé
                for _ in range(max(4,int(rx*4.5))): a=rg.uniform(math.pi*.95,math.pi*2.05); k=int(a/math.tau*n)%n; g=rg.uniform(.08,.3); f_=base[k]*rg.uniform(1.0,1.13); s.pedra(x+math.cos(a)*rx*f_,y+math.sin(a)*ry*f_,g*.3,(g,g*.85,g*.8),ms[rg.randrange(len(ms))],.4,2)
            random.setstate(st_); w+=h; e-=inc
        return s
    CAP=None; QUINA=1
    def fecha(s,nome,y=None,col=None):
        if Peca.CAP is not None:   # só anota: o modelo novo é quem desenha
            Peca.CAP.append((nome,y,s)); col and (COL.extend(col) if isinstance(col[0],list) else COL.append(col)); return s
        me=bpy.data.meshes.new(nome); me.from_pydata(s.v,[],s.f); [me.materials.append(m) for m in s.M]; me.polygons.foreach_set('material_index',s.m); a=me.color_attributes.new('idc','FLOAT_COLOR','CORNER'); k=0
        for p,c in zip(me.polygons,s.i):
            for _ in p.loop_indices: a.data[k].color=(*c,1); k+=1
        me.update(); a=me.color_attributes.new('uvx','FLOAT_COLOR','CORNER'); L=[]
        for p,c,U in zip(me.polygons,s.i,s.u):
            if U: L+=[z for q in U for z in(q[0],q[1],q[2],c[0])]
            else:   # projeção pela direção da face
                n=p.normal; hz=abs(n.z)>.75; k=math.hypot(n.x,n.y) or 1
                for q in p.vertices: w=me.vertices[q].co; L+=[w.x if hz else (-n.y*w.x+n.x*w.y)/k,w.y if hz else w.z,.0,c[0]]
        a.data.foreach_set('color',L)
        o=bpy.data.objects.new(nome,me); sc.collection.objects.link(o)
        if y is not None: OC.append((o,y))
        for c in (col if isinstance(col,list) and col and isinstance(col[0],list) else [col] if col else []): COL.append(c)
        return o
def idm():
    m=bpy.data.materials.new('id'); m.use_nodes=True; t=m.node_tree; t.nodes.clear(); o=t.nodes.new('ShaderNodeOutputMaterial'); e=t.nodes.new('ShaderNodeEmission'); i=t.nodes.new('ShaderNodeObjectInfo'); h=t.nodes.new('ShaderNodeHueSaturation'); h.inputs['Color'].default_value=(1,.1,.1,1); v=t.nodes.new('ShaderNodeVertexColor'); v.layer_name='idc'; x=t.nodes.new('ShaderNodeMix'); x.data_type='RGBA'; x.inputs[0].default_value=.65
    t.links.new(i.outputs['Random'],h.inputs['Hue']); t.links.new(h.outputs[0],x.inputs[6]); t.links.new(v.outputs[0],x.inputs[7]); t.links.new(x.outputs[2],e.inputs[0]); t.links.new(e.outputs[0],o.inputs[0]); return m
CAPIM=[]; GANCHO={}; PISO=[None]
SOLO=dict(grama=1,neve=2,areia=3,terra=4,agua=5,piso=6); BLOCO_=0
def _solo(cs):   # que tipo de chão natural é este: pelo tom das cores
    r,g,b=[sum(c[i] for c in cs)/len(cs) for i in range(3)]
    if min(r,g,b)>168 and b>=r-8: return 2
    if g>=r*.98 and g>b*1.02 or b>r*1.15 and g>r*1.05 and r<120: return 1
    if r>g>b and g>b*1.75 and r<232: return 1   # capim dourado e folhas de outono
    return 3
def chao(f,solo=None):
    G_=sys._getframe(1).f_globals; NT=G_.get('C_') if isinstance(G_.get('C_'),list) else G_.get('G') if isinstance(G_.get('G'),list) else None; TE=G_.get('E_') if isinstance(G_.get('E_'),list) else G_.get('T') if isinstance(G_.get('T'),list) else []; dg='masmorra' in sys.argv[0]
    if ANEL: import anel; f=anel.chao_f(f,G_)
    w=2*(IW/PP/2 if ANEL else LX)+3; h=2*(IH/PP/2/.6428 if ANEL else LY)+5; gd=.78 if w*h>7000 else 1; nx=int(w*13*gd); ny=int(h*12*gd)   # f(x,y,r)->(cor,z)
    v=[];c=[]; KL={}; cl=[]
    if NT and not isinstance(NT[0],(tuple,list)): NT=None
    if NT and (solo or _solo(NT))==1: CAPIM[:]=[tuple(k) for k in NT]
    if NT: q=solo or _solo(NT); KL.update({tuple(k):q for k in NT})
    KL={**{tuple(k):4 for k in TE if isinstance(k,(tuple,list))},**(KL if solo or not NT or not set(map(tuple,NT))&set(tuple(k) for k in TE if isinstance(k,(tuple,list))) else KL)}
    for j in range(ny+1):
        for i in range(nx+1): x=(i/nx-.5)*w; y=(j/ny-.5)*h+CY; k,z=f(x,y,random.random()); v.append((x,y,z)); c.append(k); cl.append(5 if z<-.27 else KL.get(tuple(k),6))
    C=np.array(c,np.float32)[:,:3].reshape(ny+1,nx+1,3); K_=np.array(cl).reshape(ny+1,nx+1)
    Zc=np.array([p[2] for p in v],np.float32).reshape(ny+1,nx+1); ba=(Zc<-.05)&(Zc>-.40)&(K_!=5)
    if ba.sum()>30 and (K_==5).any():
        sec=ba&~np.isin(K_,(1,2)); lb,nl=N.label(ba|(K_==5)); toca=np.zeros(nl+1,bool); toca[np.unique(lb[K_==5])]=True; toca[0]=False; solt=ba&~toca[lb]   # barranco sem água: volta a ser chão
        if solt.any(): iy,ix=N.distance_transform_edt(ba,return_distances=False,return_indices=True); C[solt]=C[iy[solt],ix[solt]]; K_[solt]=K_[iy[solt],ix[solt]]; Zc[solt]=0; ba=ba&~solt; v=[(p[0],p[1],0.) if so else p for p,so in zip(v,solt.ravel())]
        cor_=np.median(C[sec&ba],0) if sec.sum()>20 else np.array((150,130,96),np.float32); C[ba]=cor_*(1+.45*Zc[ba][:,None]); K_[ba]=7
    for q in(1,2,3,4):   # menos camuflagem: cada mancha puxa para a média em volta
        m=(K_==q).astype(np.float32)
        if m.sum()<50: continue
        g=N.gaussian_filter(m,4)+1e-4; M_=np.stack([N.gaussian_filter(C[...,k]*m,4)/g for k in range(3)],-1); kk=dict({1:.76,2:.6,3:.72,4:.62})[q]; C=np.where(m[...,None]>0,C*(1-kk)+M_*kk,C)
    globals()['CHAO']=(C.copy(),K_.copy(),Zc.copy(),w,h)
    me=bpy.data.meshes.new('chao'); me.from_pydata(v,[],[(j*(nx+1)+i,j*(nx+1)+i+1,(j+1)*(nx+1)+i+1,(j+1)*(nx+1)+i) for j in range(ny) for i in range(nx)]); a=me.color_attributes.new('cor','FLOAT_COLOR','POINT'); a.data.foreach_set('color',np.dstack([(np.maximum(C,0)/255)**2.2,np.ones(C.shape[:2])]).astype(np.float32).ravel()); me.polygons.foreach_set('use_smooth',[True]*len(me.polygons))
    a=me.attributes.new('cls','FLOAT','FACE'); a.data.foreach_set('value',K_[:-1,:-1].astype(np.float32).ravel())
    m=_mat0('chao',(90,130,70)); t=m.node_tree; q=t.nodes.new('ShaderNodeVertexColor'); q.layer_name='cor'; t.links.new(q.outputs[0],[n for n in t.nodes if n.type=='BSDF_PRINCIPLED'][0].inputs['Base Color']); me.materials.append(m); o=bpy.data.objects.new('chao',me); o.pass_index=1; sc.collection.objects.link(o); return o
def dist(P,x,y):
    m=99
    for (a,b),(c,d) in zip(P,P[1:]): vx,vy=c-a,d-b; t=max(0,min(1,((x-a)*vx+(y-b)*vy)/(vx*vx+vy*vy))); m=min(m,math.hypot(x-a-vx*t,y-b-vy*t))
    return m
def tufos(n,ok,cs,hh=(.16,.34)):
    s=Peca(); m=matr('tuf',cs,2)
    for i in range(n):
        x,y=rs(-LX,LX),rs(-LY,LY+1.5)
        if not ok(x,y): continue
        for k in range(4): a=rs(0,6.28); h=rs(*hh); w=.035; dx,dy=math.cos(a)*.09,math.sin(a)*.05; s.add([(x+dx-w,y+dy,0),(x+dx+w,y+dy,0),(x+dx*2.4,y+dy*1.5,h)],[(0,1,2)],m)
    s.fecha('tufos')
def posm():
    m=bpy.data.materials.new('pos'); m.use_nodes=True; t=m.node_tree; t.nodes.clear(); o=t.nodes.new('ShaderNodeOutputMaterial'); e=t.nodes.new('ShaderNodeEmission'); g=t.nodes.new('ShaderNodeNewGeometry'); s=t.nodes.new('ShaderNodeSeparateXYZ'); t.links.new(g.outputs['Position'],s.inputs[0]); i=t.nodes.new('ShaderNodeObjectInfo'); a=t.nodes.new('ShaderNodeAttribute'); a.attribute_name='cls'; c=t.nodes.new('ShaderNodeCombineXYZ'); X,Y,Z=[No(t,k) for k in s.outputs]
    t.links.new((X+No(t,i.outputs['Object Index'])*1000).k,c.inputs[0]); t.links.new(Y.k,c.inputs[1]); t.links.new((Z+No(t,a.outputs['Fac'])*1000).k,c.inputs[2]); t.links.new(c.outputs[0],e.inputs[0]); t.links.new(e.outputs[0],o.inputs[0]); return m
def posicao(tmp):   # onde fica no mundo cada pixel da imagem final
    vl=bpy.context.view_layer; r=sc.render; im=r.image_settings; vl.material_override=posm(); ve=(r.resolution_x,r.resolution_y,im.file_format,sc.cycles.samples,sc.cycles.filter_width); r.resolution_x,r.resolution_y=IW,IH; im.file_format='OPEN_EXR'; im.color_depth='32'; sc.cycles.samples=1; sc.cycles.filter_width=.01; r.filepath=tmp; bpy.ops.render.render(write_still=True)
    q=bpy.data.images.load(tmp,check_existing=False); q.colorspace_settings.name='Non-Color'; a=np.empty(IW*IH*q.channels,np.float32); q.pixels.foreach_get(a); a=a.reshape(IH,IW,-1)[::-1,:,:3].copy(); bpy.data.images.remove(q); _os.remove(tmp); r.resolution_x,r.resolution_y,im.file_format,sc.cycles.samples,sc.cycles.filter_width=ve; im.color_mode='RGBA'; vl.material_override=None
    ch=a[...,0]>500; P=a.copy(); P[...,0]-=1000*ch; K_=np.zeros(a.shape[:2],np.int8); K_[ch]=np.round(a[...,2][ch]/1000).astype(np.int8); P[...,2]-=1000.0*K_.astype(np.float32); return P,ch,K_
def oclusao(P):   # sombra nos encontros: quanto a vizinhança tapa cada ponto
    H,W=P.shape[:2]; d=lambda ax:(lambda f,b:np.where((np.abs(f).sum(-1)<np.abs(b).sum(-1))[...,None],f,b))(np.roll(P,-1,ax)-P,P-np.roll(P,1,ax)); n=np.cross(d(1),-d(0)); n/=np.linalg.norm(n,axis=-1,keepdims=True)+1e-6; n*=np.where(n[...,1:2]*-CO+n[...,2:3]*SE<0,-1,1); oc=np.zeros((H,W),np.float32); T=0
    for r,k in((3,8),(7,8),(14,10),(24,10)):
        for q in range(k): a=q*math.tau/k+r; dx,dy=round(math.cos(a)*r),round(math.sin(a)*r); D=np.roll(P,(dy,dx),(0,1))-P; l=np.sqrt((D*D).sum(-1))+1e-4; oc+=np.maximum(0,(D*n).sum(-1)/l-.22)*np.maximum(0,1-l/.95); T+=1
    return np.clip(oc/T*3.1,0,1),n
RP7=((.40,.32,(52,36,104)),(.56,.22,(60,42,112)),(.74,.12,(74,56,122)),(.90,.05,(90,72,120)),(1.03,.0,(0,0,0)),(1.15,.10,(255,238,190)),(1.27,.22,(255,244,206)))
def rampa7(c): return np.array([[max(0,min(255,v*f*(1-m)+a*m)) for v,a in zip(c,am)] for f,m,am in RP7])
CARIMBO=dict(   # desenhos de poucos pixels: + clareia, - escurece
 grama=(['+...+','+.+.+','-+-+-','.---.'],['..+..','+.+.+','-+++-','.---.'],['.+.','.+.','+-+','.-.'],['+..','++.','-+-'],['..+','+.+','-+-']),
 neve=(['.++++++.','++----++'],['.+++.','+...+'],['..++++++++..','++--------++'],['+']),areia=(['.------.','--++++--'],['----','.++++'],['-.','.-'],['.----------.','--.++++++.--']),
 terra=(['.++.','++++','----'],['++','--'],['.+.','++-','.-.'],['-'],['--']),piso=(['-'],['-.','.-'],['--.','..-'],['+'],['++']),agua=(['.++++.','+....+'],['++++++'],['.+++++++.'],['++']))
def carimba(t,K_,z,rg):   # textura do chão feita em pixel, por tipo de solo
    H,W=t.shape; S={k:[np.array([[1 if c=='+' else -1 if c=='-' else 0 for c in l.ljust(max(map(len,d)),'.')] for l in d]) for d in v] for k,v in CARIMBO.items()}; NM={1:'grama',2:'neve',3:'areia',4:'terra',5:'agua',6:'piso'}; gx,gy=11,8; D=np.zeros((H,W),np.int8)
    pt=N.gaussian_filter(rg.random((H//gy+2,W//gx+2)),1.6); pt=(pt-pt.min())/(np.ptp(pt)+1e-6); DS={1:(.45,1.0),2:(.10,.34),3:(.14,.42),4:(.22,.6),5:(.05,.30),6:(.03,.14)}
    for j in range(H//gy):
        for i in range(W//gx):
            x,y=i*gx+int(rg.integers(0,gx)),j*gy+int(rg.integers(0,gy)); 
            if x>=W-13 or y>=H-6: continue
            k=int(K_[y,x])
            if k not in NM: continue
            a,b=DS[k]
            if rg.random()>a+(b-a)*pt[j,i]**1.5: continue
            q=S[NM[k]]; q=q[int(rg.integers(0,len(q)))]; h,w=q.shape; m=K_[y:y+h,x:x+w]==k; q=q*(2 if k in(1,4) and rg.random()<.38 else 1)
            if m.all(): D[y:y+h,x:x+w]=np.where(q!=0,q,D[y:y+h,x:x+w])
    return D
PALF=None; SAI=os.environ.get('SAIDA','')
POSF=None
def em_ladrilhos(nm,vivas,n):   # mapa grande: fotografa inteiro e pinta em pedaços do tamanho de um mapa comum, com a mesma paleta
    global IW,IH,PALF,POSF
    W,H=IW,IH; NX,NY=-(-W//2300),-(-H//1700); MG=32; r=sc.render; T_=f'/tmp/{nm}.png'; A=LZ=I=P=ch=K_=None
    cam=sc.camera; L0=cam.location.copy(); O0=cam.data.ortho_scale; U_=cam.rotation_euler.to_matrix()@Vector((0,1,0)); id0=idm(); CXS=[]; NF=2 if H<4000 else 3   # em faixas: só entra na memória o que aparece (com folga para a sombra)
    for o in sc.objects:
        if o.type!='MESH' or o.name=='chao' or not len(o.data.vertices): continue
        v=np.empty(len(o.data.vertices)*3,np.float32); o.data.vertices.foreach_get('co',v); v=v.reshape(-1,3); M4=np.array(o.matrix_world); v=v@M4[:3,:3].T+M4[:3,3]; Y=H/2-((v[:,1]-CY)*SE+v[:,2]*CO)*PP; CXS.append((o,float(Y.min()),float(Y.max())))
    for q in range(NF):
        a0,b0=H*q//NF,H*(q+1)//NF; IH=b0-a0
        for o,a,b in CXS: o.hide_render=bool(b<a0-460 or a>b0+560)
        cam.location=L0-U_*(((a0+b0)/2-H/2)/PP); r.resolution_x,r.resolution_y=W*SS,IH*SS; a_,l_,i_=fotos(sc,W,SS,id0,T_); p_=posicao(f'/tmp/pos_{nm}.exr')
        if A is None: A,LZ,I=[np.zeros((H*SS,W*SS,3),np.uint8) for _ in range(3)]; P=np.zeros((H,W,3),np.float32); ch=np.zeros((H,W),bool); K_=np.zeros((H,W),np.int8)
        for D_,s_ in((A,a_),(LZ,l_),(I,i_)): D_[a0*SS:b0*SS]=s_[...,:3]
        P[a0:b0],ch[a0:b0],K_[a0:b0]=p_; del a_,l_,i_,p_; print('faixa',q,flush=True)
    for o,*_ in CXS: o.hide_render=False
    IH=H; cam.location=L0
    k=min(max(n+80,216),254-len(vivas)); PALF=np.array(Image.fromarray(A[::3,::3,:3].copy()).quantize(k,method=Image.Quantize.MEDIANCUT,kmeans=3).getpalette()[:k*3]).reshape(-1,3); out=np.zeros((H,W,3),np.uint8); tw,th=-(-W//NX),-(-H//NY)
    for j in range(NY):
        for i in range(NX):
            x0,y0,x1,y1=max(0,i*tw-MG),max(0,j*th-MG),min(W,(i+1)*tw+MG),min(H,(j+1)*th+MG); IW,IH=x1-x0,y1-y0; z=(slice(y0,y1),slice(x0,x1)); z2=(slice(y0*SS,y1*SS),slice(x0*SS,x1*SS)); POSF=(P[z].copy(),ch[z].copy(),K_[z].copy())
            q=pintar(A[z2].copy(),LZ[z2].copy(),I[z2].copy(),vivas,n); a0,b0,a1,b1=i*tw,j*th,min(W,(i+1)*tw),min(H,(j+1)*th); out[b0:b1,a0:a1]=q[b0-y0:b1-y0,a0-x0:a1-x0]; print('ladrilho',i,j,flush=True)
    IW,IH=W,H; PALF=POSF=None; return np.array(Image.fromarray(out).quantize(255,method=Image.Quantize.MEDIANCUT,kmeans=1,dither=0).convert('RGB'))
def pintar(A,LZ,I,vivas,n):
    P,ch,K_=POSF or posicao('/tmp/pos_%d.exr'%_os.getpid()); a=A[...,:3]; n=min(max(n+80,216),254-len(vivas)); pal=PALF if PALF is not None else np.array(Image.fromarray(a[::3,::3]).quantize(n,method=Image.Quantize.MEDIANCUT,kmeans=3).getpalette()[:n*3]).reshape(-1,3); pal=np.concatenate([pal,np.array(vivas)]).astype(np.uint8); Q=Image.new('P',(1,1)); Q.putpalette(pal.ravel().tolist()+[0]*(768-pal.size)); ix=np.minimum(np.array(Image.fromarray(a).quantize(palette=Q,dither=0)),len(pal)-1); B=blocos(ix,IW,SS)[...,0]
    id_=np.zeros(B.shape[:2],np.int16); me=np.full(B.shape[:2],-1,np.float32)   # um por vez: gasta pouca memória
    for k in range(len(pal)): c=(B==k).sum(-1).astype(np.float32); c=np.where(ch,N.uniform_filter(c,3)+c*.8,c); m=c>me; id_[m]=k; me[m]=c[m]
    del B,ix,me; rg=np.random.default_rng(7); lu=LZ[...,1].reshape(IH,SS,IW,SS).mean((1,3),dtype=np.float32)/255; lu=np.where(ch,N.gaussian_filter(N.median_filter(lu,3),.6),lu); fr_=N.uniform_filter(np.abs(lu-N.median_filter(lu,3)),7)>.010; lu=np.where(fr_,N.gaussian_filter(N.median_filter(lu,7),1.6),lu); oc,nn=oclusao(P); e=lu*(1-.62*oc) if ch.any() else np.minimum(1,lu*1.22+.05)*(1-.42*oc)
    t=np.searchsorted((.17,.30,.45,.62,.905,.972),e).astype(np.int16)
    perto=-P[...,1]*CO+P[...,2]*SE; J=I[SS//2::SS,SS//2::SS].astype(int); fora=np.zeros(t.shape,bool); dentro=np.zeros(t.shape,bool); topo=np.zeros(t.shape,bool)
    for ax in(0,1):
        for s in(1,-1):
            dd=perto-np.roll(perto,s,ax); fora|=(dd>.30)&~ch
            if s==1: dentro|=(np.abs(J-np.roll(J,1,ax))[...,:3].sum(-1)>46)&~(ch&np.roll(ch,1,ax))&(np.abs(dd)<=.30)
        if ax==0: topo=np.roll(fora,1,0)&~fora
    for m in(fora,dentro): m[:2]=False; m[:,:2]=False; m[-2:]=False; m[:,-2:]=False
    # beira do mato: o capim invade a trilha com altura irregular
    veg=(K_==1)|(K_==2); alt=(N.gaussian_filter1d(rg.random((1,IW)),.6)[0]*9-2.4)+np.sin(np.arange(IW)*.9)*.8
    for k in range(1,6):
        m=np.roll(veg,k,0)&((K_==4)|(K_==6)|(K_==3))&(alt[None]>=k)&ch; m[:k]=False; src=np.roll(id_,k,0); ts=np.roll(t,k,0); ult=~(alt[None]>=k+1); id_=np.where(m,src,id_); t=np.where(m,ts-ult.astype(int),t)
    lab=np.roll(veg,1,0)&(K_==4)&ch; t=np.where(np.roll(lab,3,0)&(K_==4)&~veg,t-1,t)
    D=carimba(t,np.where(ch,K_,0),P[...,2],rg); t=t+np.where(ch,D,0); t=np.where(topo&~ch,t+1,t); t=np.where(dentro,np.maximum(0,t-2),t)
    ag=(K_==5)&ch; di=N.distance_transform_edt(ag|~ch) if ag.any() else np.full(t.shape,99.); on=np.sin(P[...,0]*5.2+np.sin(P[...,1]*3.1)*1.7)*.9; t=np.where(ag&(di<2.2+on),t+2,t); t=np.where(ag&(di>4.6+on)&(di<6.2+on),t+1,t)
    if PISO[0]: t=np.where((K_==6)&ch,t+PISO[0](P[...,0],P[...,1],id_,pal,rg),t)
    br=id_>=len(pal)-len(vivas); t=np.where(br,np.maximum(t,4)+(lu>.5),t).clip(0,6); R=np.stack([rampa7(c) for c in pal]); o=R[id_,t]; o[fora]=R[id_[fora],0]*.62+np.array((20,14,40))*.38
    o=o.clip(0,255).astype(np.uint8)
    if PALF is not None: return o
    q=Image.fromarray(o).quantize(255,method=Image.Quantize.MEDIANCUT,kmeans=1,dither=0); return np.array(q.convert('RGB'))
PX_=lambda x:round(x*PP+IW/2)
PY_=lambda y:round(IH/2-(y-CY)*PP*SE)
def pp(L): return [[PX_(q[0]),PY_(q[1]),*q[2:]] for q in L]
def saida(x0,y0,x1,y1,para,ex=0,ey=0,d=0,msg=''): return dict(r=[PX_(x0),PY_(y1),PX_(x1),PY_(y0)],para=para,x=ex,y=ey,d=d,msg=msg)
def so_json(nm,anda,inicio,agua,extra):   # mapa novo feito do zero: grava n3/orig/<mapa>.json só com lugares (sem foto)
    px=lambda x:x*PP+IW/2; py=lambda y:IH/2-(y-CY)*PP*SE; inf=[]; ru=extra.pop('_rua',None)
    for o,y in OC:
        me=o.data; v=np.empty(len(me.vertices)*3,np.float32); me.vertices.foreach_get('co',v); v=v.reshape(-1,3); M4=np.array(o.matrix_world); v=v@M4[:3,:3].T+M4[:3,3]; X=v[:,0]*PP+IW/2; Y=IH/2-((v[:,1]-CY)*SE+v[:,2]*CO)*PP
        x0,x1,y0,y1=[int(k) for k in(max(0,np.floor(X.min())-1),min(IW,np.ceil(X.max())+2),max(0,np.floor(Y.min())-1),min(IH,np.ceil(Y.max())+2))]
        if x1-x0<2 or y1-y0<2: continue
        inf.append([0,0,x0,y0,x1-x0,y1-y0,round(py(y)),o.name.split('.')[0]])
    g=8; gw,gh=IW//g,IH//g; r=float(os.environ.get('RAIO','.17')); XX=((np.arange(gw)+.5)*g-IW/2)/PP; YY=CY-((np.arange(gh)+.5)*g-IH/2)/PP/SE; ma=np.array([[bool(anda(X,Y)) for X in XX] for Y in YY]); GX,GY=np.meshgrid(XX,YY)
    for k in COL: ma&=~((np.hypot(GX-k[1],GY-k[2])<=k[3]+r) if k[0]=='c' else ((k[1]-r<GX)&(GX<k[3]+r)&(k[2]-r<GY)&(GY<k[4]+r)))
    si=(int(px(inicio[0])//g),int(py(inicio[1])//g)); lb,_=N.label(ma); assert lb[si[1],si[0]],'início bloqueado'; ma=(lb==lb[si[1],si[0]]).astype(np.uint8)
    if ru: w=IW//32; extra.update(ruaw=w,rua=''.join('1' if ru((i*32+16-IW/2)/PP,CY-(j*32+16-IH/2)/PP/SE) else '0' for j in range(IH//32) for i in range(w)))
    json.dump(dict(w=IW,h=IH,g=g,gw=gw,mask=''.join(map(str,ma.ravel())),pecas=inf,luz=[[round(px(x)),round(py(y)-z*PP*CO),t] for x,y,z,t in BR],portas=[[round(px(x)),round(py(y)),t] for x,y,t in PORTAS],agua=[[round(px(x)),round(py(y)-z*PP*CO)] for x,y,z in agua],inicio=[round(px(inicio[0])),round(py(inicio[1]))],**extra),open(f'n3/orig/{nm}.json','w')); Image.fromarray(ma*255).save(f'/tmp/mask_{nm}.png'); print('JSON',nm,len(inf),'livre',round(ma.mean(),2))
def fecha(nm,anda,vivas,inicio,n=52,agua=(),**extra):
    if ANEL: import anel,kit,modelos4; K=dict(vars(kit)); K.update(M4=modelos4,mesa0=kit.mesa); anel.enche(K); anda=anel.anda2(anda); extra=anel.muda(extra)
    if os.environ.get('EXTRAI')=='J': return so_json(nm,anda,inicio,agua,extra)
    extra.pop('_rua',0)
    if os.environ.get('EXTRAI'): import extrai; return extrai.sai(nm,extra)   # mapa novo (n3): guarda o chão e as peças, sem fotografar nada
    if 'r' in sys.argv: q=np.array(Image.open(f'{SAI}{nm}_fundo.png').convert('RGB'))   # refaz só os recortes
    elif IW*IH>9e6: q=em_ladrilhos(nm,vivas,n); Image.fromarray(q).save(f'{SAI}{nm}_fundo.png')
    else: A,LZ,I=fotos(sc,IW,SS,idm(),f'/tmp/{nm}.png'); q=pintar(A,LZ,I,vivas,n); Image.fromarray(q).save(f'{SAI}{nm}_fundo.png')
    print('fundo',nm,flush=True)
    px=lambda x:x*PP+IW/2; py=lambda y:IH/2-(y-CY)*PP*SE
    if TESTE: print('OK teste'); return
    import cv2; inf=[]; pe=[]   # recorte por projeção das faces (sem fotografar peça por peça)
    for o,y in OC:
        me=o.data; v=np.empty(len(me.vertices)*3,np.float32); me.vertices.foreach_get('co',v); v=v.reshape(-1,3); M4=np.array(o.matrix_world); v=v@M4[:3,:3].T+M4[:3,3]; X=v[:,0]*PP+IW/2; Y=IH/2-((v[:,1]-CY)*SE+v[:,2]*CO)*PP
        x0,x1,y0,y1=[int(k) for k in(max(0,np.floor(X.min())-1),min(IW,np.ceil(X.max())+2),max(0,np.floor(Y.min())-1),min(IH,np.ceil(Y.max())+2))]
        if x1-x0<2 or y1-y0<2: continue
        m=np.zeros((y1-y0,x1-x0),np.uint8); P2=np.stack([(X-x0)*16,(Y-y0)*16],1).round().astype(np.int32)
        for f in me.polygons: cv2.fillConvexPoly(m,P2[list(f.vertices)],255,lineType=8,shift=4)
        m=m>0; pe.append(np.dstack([q[y0:y1,x0:x1],np.where(m,255,0)]).astype(np.uint8)); inf.append([x0,y0,x1-x0,y1-y0,round(py(y)),o.name.split('.')[0]])
    x=yy=lh=0; W=Image.new('RGBA',(2000,9000 if IW*IH<9e6 else 30000))
    for i in sorted(range(len(pe)),key=lambda i:-pe[i].shape[0]):
        h,w=pe[i].shape[:2]
        if x+w>2000: x=0; yy+=lh; lh=0
        W.paste(Image.fromarray(pe[i]),(x,yy)); inf[i]=[x,yy]+inf[i]; x+=w; lh=max(lh,h)
    W.crop((0,0,2000,yy+lh)).save(f'{SAI}{nm}_frente.png'); g=8; gw,gh=IW//g,IH//g; ma=np.zeros((gh,gw),np.uint8); r=float(os.environ.get('RAIO','.17'))
    XX=((np.arange(gw)+.5)*g-IW/2)/PP; YY=CY-((np.arange(gh)+.5)*g-IH/2)/PP/SE; ma=np.array([[bool(anda(X,Y)) for X in XX] for Y in YY]); GX,GY=np.meshgrid(XX,YY)
    for k in COL: ma&=~((np.hypot(GX-k[1],GY-k[2])<=k[3]+r) if k[0]=='c' else ((k[1]-r<GX)&(GX<k[3]+r)&(k[2]-r<GY)&(GY<k[4]+r)))
    ma=ma.astype(np.uint8)
    si=(int(px(inicio[0])//g),int(py(inicio[1])//g)); lb,_=N.label(ma); assert lb[si[1],si[0]],'início bloqueado'; ma=(lb==lb[si[1],si[0]]).astype(np.uint8)
    json.dump(dict(w=IW,h=IH,g=g,gw=gw,mask=''.join(map(str,ma.ravel())),pecas=inf,luz=[[round(px(x)),round(py(y)-z*PP*CO),t] for x,y,z,t in BR],portas=[[round(px(x)),round(py(y)),t] for x,y,t in PORTAS],agua=[[round(px(x)),round(py(y)-z*PP*CO)] for x,y,z in agua],inicio=[round(px(inicio[0])),round(py(inicio[1]))],**extra),open(f'{SAI}{nm}.json','w')); print('OK',nm,len(inf),yy+lh,'livre',round(ma.mean(),2))
