"""Base dos cenários 40°: 40 px = 1 unidade. Cada mapa importa isto, monta as peças e chama fecha()."""
import json,random,sys,os
from cena3d import *
from pix import *
from mathutils import noise
from scipy import ndimage as N
# ESCALA REAL (regra do dono): 1 unidade = 1,7 m = 54 px. Pessoa 1,8 m = 1,05 u; porta 1,4 u; casa 4,4 x 3 u; poste 1,8 u; rua de vila 3 u; avenida 6 u.
PP=54; IW,IH=map(int,os.environ.get('TAM','1512x1026').split('x')); SE,CO=math.sin(math.radians(40)),math.cos(math.radians(40)); CY=float(os.environ.get('CENTRO','.75')); sc=zera(); rs=random.uniform; TESTE='t' in sys.argv; SS=2 if TESTE or os.environ.get('LEVE') else 4 if IW<1700 else 3; LX,LY=IW/PP/2,IH/PP/2/.6428
sol=bpy.data.objects['sol']; sol.data.energy=3.4; sol.data.color=(1,.86,.62); sol.rotation_euler=(math.radians(40),math.radians(-42),0)
camera(sc,IW/PP,(0,CY,0),IW,elev=40); sc.render.resolution_x=IW*SS; sc.render.resolution_y=IH*SS
lin=lambda c:tuple((v/255)**2.2 for v in c)
def fbm(x,y,s,z=0): return noise.fractal(Vector((x*s,y*s,z)),1,2,4)
def matr(nome,cs,esc=3,det=2):
    m=mat(nome,cs[0]); t=m.node_tree; b=[n for n in t.nodes if n.type=='BSDF_PRINCIPLED'][0]; b.inputs['Roughness'].default_value=.9; n=t.nodes.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value=esc; n.inputs['Detail'].default_value=det; r=t.nodes.new('ShaderNodeValToRGB'); r.color_ramp.interpolation='CONSTANT'; tc=t.nodes.new('ShaderNodeTexCoord'); t.links.new(tc.outputs['Object'],n.inputs['Vector']); t.links.new(n.outputs[0],r.inputs[0]); t.links.new(r.outputs[0],b.inputs['Base Color'])
    e=r.color_ramp.elements; e[0].position=0; e[0].color=(*lin(cs[0]),1); e[1].position=.43; e[1].color=(*lin(cs[1]),1); q=e.new(.57); q.color=(*lin(cs[2]),1); return m
OC=[]; COL=[]; BR=[]; PORTAS=[]
class Peca:
    """junta caixas, cilindros e pedras numa malha só; cada parte ganha cor de identificação própria (vira linha de contorno)"""
    def __init__(s): s.v=[]; s.f=[]; s.m=[]; s.i=[]; s.M=[]
    def add(s,vs,fs,m,mt=None):
        b=len(s.v); s.v+=[tuple(mt@Vector(p)) if mt else tuple(p) for p in vs]; m not in s.M and s.M.append(m); k=s.M.index(m); c=(random.random(),random.random(),random.random()); s.f+=[tuple(b+q for q in f) for f in fs]; s.m+=[k]*len(fs); s.i+=[c]*len(fs); return s
    def tr(s,x,y,z,rx=0,ry=0,rz=0): return Matrix.Translation((x,y,z))@Matrix.Rotation(rz,4,'Z')@Matrix.Rotation(ry,4,'Y')@Matrix.Rotation(rx,4,'X')
    def cx(s,x,y,z,a,b,c,m,rx=0,ry=0,rz=0): a/=2;b/=2;c/=2; return s.add([(i*a,j*b,k*c) for i in(-1,1) for j in(-1,1) for k in(-1,1)],[(0,1,3,2),(4,6,7,5),(0,4,5,1),(2,3,7,6),(0,2,6,4),(1,5,7,3)],m,s.tr(x,y,z,rx,ry,rz))
    def cil(s,x,y,z,r,h,m,r2=None,n=12,rx=0,ry=0,rz=0):   # base em z
        r2=r if r2 is None else r2; v=[(math.cos(k*math.tau/n)*q,math.sin(k*math.tau/n)*q,w) for w,q in((0,r),(h,max(r2,.001))) for k in range(n)]; return s.add(v,[(k,(k+1)%n,n+(k+1)%n,n+k) for k in range(n)]+[tuple(range(n,2*n)),tuple(range(n-1,-1,-1))],m,s.tr(x,y,z,rx,ry,rz))
    def tri(s,x,y,z,w,d,h,m,rz=0): w/=2;d/=2; return s.add([(-w,-d,0),(w,-d,0),(0,-d,h),(-w,d,0),(w,d,0),(0,d,h)],[(0,1,2),(3,5,4),(0,2,5,3),(1,4,5,2),(0,3,4,1)],m,s.tr(x,y,z,0,0,rz))
    def pedra(s,x,y,z,e,m,ru=.35,n=2):
        import bmesh; b=bmesh.new(); bmesh.ops.create_icosphere(b,subdivisions=n,radius=1); q=rs(0,99); vs=[]
        for v in b.verts: k=1+ru*noise.noise(v.co*1.3+Vector((q,0,0))); k=round(k*7)/7 if ru>.2 else k; vs.append(v.co*k)
        b.verts.index_update(); a=rs(0,6); fs=[[v.index for v in f.verts] for f in b.faces]; b.free(); mt=Matrix.Translation((x,y,z))@Matrix.Rotation(a,4,'Z')@Matrix.Diagonal((*e,1)); return s.add(vs,fs,m,mt)
    def linha(s,pts,r,m,n=6):
        for p,q in zip(pts,pts[1:]):
            p,q=Vector(p),Vector(q); d=q-p; mt=Matrix.Translation(p)@Vector((0,0,1)).rotation_difference(d.normalized()).to_matrix().to_4x4(); h=d.length; s.add([(math.cos(k*math.tau/n)*r,math.sin(k*math.tau/n)*r,w) for w in(0,h) for k in range(n)],[(k,(k+1)%n,n+(k+1)%n,n+k) for k in range(n)]+[tuple(range(n,2*n))],m,mt)
        return s
    def mesa(s,x,y,z,rx,ry,hs,ms,ru=.3,n=36,inc=.05,topo=None):   # rocha em camadas (estratos)
        q=rs(0,99); base=[(1+ru*noise.fractal(Vector((math.cos(k*math.tau/n)*1.1+q,math.sin(k*math.tau/n)*1.1,q)),1,2,3)) for k in range(n)]; w=z; e=1
        for i,h in enumerate(hs):
            j=e*(1+(.05 if i%2 else -.02)); P=[(x+math.cos(k*math.tau/n)*rx*base[k]*j*(1+.03*math.sin(k*5+i)),y+math.sin(k*math.tau/n)*ry*base[k]*j*(1+.03*math.sin(k*5+i))) for k in range(n)]; v=[(a,b,w) for a,b in P]+[(a,b,w+h) for a,b in P]
            s.add(v,[(k,(k+1)%n,n+(k+1)%n,n+k) for k in range(n)]+[tuple(range(n,2*n))],topo if topo and i==len(hs)-1 else ms[i%len(ms)]); w+=h; e-=inc
        return s
    def fecha(s,nome,y=None,col=None):
        me=bpy.data.meshes.new(nome); me.from_pydata(s.v,[],s.f); [me.materials.append(m) for m in s.M]; me.polygons.foreach_set('material_index',s.m); a=me.color_attributes.new('idc','FLOAT_COLOR','CORNER'); k=0
        for p,c in zip(me.polygons,s.i):
            for _ in p.loop_indices: a.data[k].color=(*c,1); k+=1
        me.update(); o=bpy.data.objects.new(nome,me); sc.collection.objects.link(o)
        if y is not None: OC.append((o,y))
        for c in (col if isinstance(col,list) and col and isinstance(col[0],list) else [col] if col else []): COL.append(c)
        return o
def idm():
    m=bpy.data.materials.new('id'); m.use_nodes=True; t=m.node_tree; t.nodes.clear(); o=t.nodes.new('ShaderNodeOutputMaterial'); e=t.nodes.new('ShaderNodeEmission'); i=t.nodes.new('ShaderNodeObjectInfo'); h=t.nodes.new('ShaderNodeHueSaturation'); h.inputs['Color'].default_value=(1,.1,.1,1); v=t.nodes.new('ShaderNodeVertexColor'); v.layer_name='idc'; x=t.nodes.new('ShaderNodeMix'); x.data_type='RGBA'; x.inputs[0].default_value=.65
    t.links.new(i.outputs['Random'],h.inputs['Hue']); t.links.new(h.outputs[0],x.inputs[6]); t.links.new(v.outputs[0],x.inputs[7]); t.links.new(x.outputs[2],e.inputs[0]); t.links.new(e.outputs[0],o.inputs[0]); return m
def chao(f):
    w=2*LX+3; h=2*LY+5; nx=int(w*13); ny=int(h*12)   # f(x,y,r)->(cor,z)
    v=[];c=[]
    for j in range(ny+1):
        for i in range(nx+1): x=(i/nx-.5)*w; y=(j/ny-.5)*h+CY; k,z=f(x,y,random.random()); v.append((x,y,z)); c+=[*lin(k),1]
    me=bpy.data.meshes.new('chao'); me.from_pydata(v,[],[(j*(nx+1)+i,j*(nx+1)+i+1,(j+1)*(nx+1)+i+1,(j+1)*(nx+1)+i) for j in range(ny) for i in range(nx)]); a=me.color_attributes.new('cor','FLOAT_COLOR','POINT'); a.data.foreach_set('color',c); me.polygons.foreach_set('use_smooth',[True]*len(me.polygons))
    m=mat('chao',(90,130,70)); t=m.node_tree; q=t.nodes.new('ShaderNodeVertexColor'); q.layer_name='cor'; t.links.new(q.outputs[0],[n for n in t.nodes if n.type=='BSDF_PRINCIPLED'][0].inputs['Base Color']); me.materials.append(m); o=bpy.data.objects.new('chao',me); sc.collection.objects.link(o); return o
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
def pintar(A,LZ,I,vivas,n):
    a=A[...,:3]; PL=Image.fromarray(a[::3,::3]).quantize(n,method=Image.Quantize.MEDIANCUT,kmeans=2); pal=np.array(PL.getpalette()[:n*3]).reshape(-1,3); pal=np.concatenate([pal,np.array(vivas)]).astype(np.uint8); Q=Image.new('P',(1,1)); Q.putpalette(pal.ravel().tolist()+[0]*(768-pal.size)); ix=np.minimum(np.array(Image.fromarray(a).quantize(palette=Q,dither=0)),len(pal)-1); B=blocos(ix,IW,SS)[...,0]
    id_=np.zeros(B.shape[:2],np.int16); me=np.full(B.shape[:2],-1,np.float32)   # um por vez: gasta pouca memória
    for k in range(len(pal)): c=(B==k).sum(-1).astype(np.float32); c=N.uniform_filter(c,3)+c*.8; m=c>me; id_[m]=k; me[m]=c[m]
    del B,ix,me; lu=LZ[...,1].reshape(IH,SS,IW,SS).mean((1,3),dtype=np.float32)/255; lu=N.gaussian_filter(N.median_filter(lu,3),.6); t=(lu>.30).astype(int)+(lu>.52)+(lu>.86); J=I[SS//2::SS,SS//2::SS].astype(int); d=np.zeros(t.shape,bool)
    for ax in(0,1): d|=np.abs(J-np.roll(J,1,ax))[...,:3].sum(-1)>46
    d[0]=d[:,0]=False; br=id_>=len(pal)-len(vivas); t=np.where(br,2+(lu>.5),t); R=np.stack([rampa(c) for c in pal]); o=R[id_,t]; o[d]=R[id_[d],0]*.66+np.array((20,14,40))*.34; return o.clip(0,255).astype(np.uint8)
PX_=lambda x:round(x*PP+IW/2)
PY_=lambda y:round(IH/2-(y-CY)*PP*SE)
def pp(L): return [[PX_(q[0]),PY_(q[1]),*q[2:]] for q in L]
def saida(x0,y0,x1,y1,para,ex=0,ey=0,d=0,msg=''): return dict(r=[PX_(x0),PY_(y1),PX_(x1),PY_(y0)],para=para,x=ex,y=ey,d=d,msg=msg)
def fecha(nm,anda,vivas,inicio,n=52,agua=(),**extra):
    if 'r' in sys.argv: q=np.array(Image.open(f'{nm}_fundo.png').convert('RGB'))   # refaz só os recortes
    else: A,LZ,I=fotos(sc,IW,SS,idm(),f'/tmp/{nm}.png'); q=pintar(A,LZ,I,vivas,n); Image.fromarray(q).save(f'{nm}_fundo.png')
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
    x=yy=lh=0; W=Image.new('RGBA',(2000,9000))
    for i in sorted(range(len(pe)),key=lambda i:-pe[i].shape[0]):
        h,w=pe[i].shape[:2]
        if x+w>2000: x=0; yy+=lh; lh=0
        W.paste(Image.fromarray(pe[i]),(x,yy)); inf[i]=[x,yy]+inf[i]; x+=w; lh=max(lh,h)
    W.crop((0,0,2000,yy+lh)).save(f'{nm}_frente.png'); g=8; gw,gh=IW//g,IH//g; ma=np.zeros((gh,gw),np.uint8); r=float(os.environ.get('RAIO','.17'))
    XX=((np.arange(gw)+.5)*g-IW/2)/PP; YY=CY-((np.arange(gh)+.5)*g-IH/2)/PP/SE; ma=np.array([[bool(anda(X,Y)) for X in XX] for Y in YY]); GX,GY=np.meshgrid(XX,YY)
    for k in COL: ma&=~((np.hypot(GX-k[1],GY-k[2])<=k[3]+r) if k[0]=='c' else ((k[1]-r<GX)&(GX<k[3]+r)&(k[2]-r<GY)&(GY<k[4]+r)))
    ma=ma.astype(np.uint8)
    si=(int(px(inicio[0])//g),int(py(inicio[1])//g)); lb,_=N.label(ma); assert lb[si[1],si[0]],'início bloqueado'; ma=(lb==lb[si[1],si[0]]).astype(np.uint8)
    json.dump(dict(w=IW,h=IH,g=g,gw=gw,mask=''.join(map(str,ma.ravel())),pecas=inf,luz=[[round(px(x)),round(py(y)-z*PP*CO),t] for x,y,z,t in BR],portas=[[round(px(x)),round(py(y)),t] for x,y,t in PORTAS],agua=[[round(px(x)),round(py(y)-z*PP*CO)] for x,y,z in agua],inicio=[round(px(inicio[0])),round(py(inicio[1]))],**extra),open(f'{nm}.json','w')); print('OK',nm,len(inf),yy+lh,'livre',round(ma.mean(),2))
