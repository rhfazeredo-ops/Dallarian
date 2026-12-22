import json,random
from cena3d import *
from pix import *
from mathutils import noise
import bmesh
PP=40; IW,IH=852,576; sc=zera(); random.seed(5); rs=random.uniform
sol=bpy.data.objects['sol']; sol.data.energy=3.4; sol.data.color=(1,.86,.62); sol.rotation_euler=(math.radians(40),math.radians(-42),0)
c=camera(sc,IW/PP,(0,.75,0),IW,elev=40); sc.render.resolution_x=IW*4; sc.render.resolution_y=IH*4
def fbm(v,s): return noise.fractal(Vector(v)*s,1,2,4)
def matr(nome,cs,esc=3,det=6,rug=.9):   # material com manchas em degraus (cara de pixel art)
    m=mat(nome,cs[0]); t=m.node_tree; b=[n for n in t.nodes if n.type=='BSDF_PRINCIPLED'][0]; b.inputs['Roughness'].default_value=rug; n=t.nodes.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value=esc; n.inputs['Detail'].default_value=det; r=t.nodes.new('ShaderNodeValToRGB'); r.color_ramp.interpolation='CONSTANT'; tc=t.nodes.new('ShaderNodeTexCoord'); t.links.new(tc.outputs['Object'],n.inputs['Vector']); t.links.new(n.outputs[0],r.inputs[0]); t.links.new(r.outputs[0],b.inputs['Base Color'])
    e=r.color_ramp.elements; e[0].position=0; e[0].color=(*[(v/255)**2.2 for v in cs[0]],1); e[1].position=.42; e[1].color=(*[(v/255)**2.2 for v in cs[1]],1); q=e.new(.56); q.color=(*[(v/255)**2.2 for v in cs[2]],1); return m
PED=matr('ped',[(78,80,100),(104,108,128),(134,138,154)],2.2); PED2=matr('ped2',[(110,104,104),(142,136,128),(172,164,148)],3); TRO=matr('tro',[(62,40,34),(88,58,44),(112,76,54)],5); FOL=[matr('f1',[(24,70,58),(38,96,62),(62,126,66)],5),matr('f2',[(34,82,48),(56,112,54),(92,144,62)],5),matr('f3',[(92,58,30),(150,88,36),(196,124,48)],5)]
CAP=matr('cap',[(46,98,50),(66,124,56),(94,150,66)],2.5); TEIA=mat('teia',(226,232,246),.55); OVO=matr('ovo',[(176,180,190),(208,212,220),(236,238,242)],4); PRE=mat('pre',(14,10,24)); COG=mat('cog',(90,220,230),.9); FER=mat('fer',(70,60,66)); BRA=mat('bra',(255,150,50),3)
OC=[]; COL=[]
def fim(o,m): o.data.materials.clear(); o.data.materials.append(m); return o
def junta(L,nome):
    bpy.ops.object.select_all(action='DESELECT'); [o.select_set(True) for o in L]; bpy.context.view_layer.objects.active=L[0]; bpy.ops.object.join(); o=bpy.context.object; o.name=nome; return o
def pedra(x,y,z,e,m=PED,sub=3,ru=.35):
    bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=sub,location=(x,y,z)); o=bpy.context.object; s=rs(0,99)
    for v in o.data.vertices: k=1+ru*noise.noise(v.co*1.3+Vector((s,0,0))); v.co*=round(k*7)/7 if ru>.2 else k
    o.scale=e; o.rotation_euler=(0,0,rs(0,6)); return fim(o,m)
def caixa(x,y,z,d,m=PED2,rz=0,rx=0,bis=.05):
    bpy.ops.mesh.primitive_cube_add(size=1,location=(x,y,z)); o=bpy.context.object; o.scale=d; bpy.ops.object.transform_apply(location=False,rotation=False,scale=True); b=o.modifiers.new('b','BEVEL'); b.width=bis; bpy.ops.object.modifier_apply(modifier='b'); o.rotation_euler=(rx,0,rz); return fim(o,m)
def tubo(pts,r,m,n=8):
    cu=bpy.data.curves.new('c','CURVE'); cu.dimensions='3D'; cu.bevel_depth=1; cu.bevel_resolution=2; s=cu.splines.new('POLY'); s.points.add(len(pts)-1)
    for i,p in enumerate(pts): s.points[i].co=(*p,1); s.points[i].radius=r[i] if isinstance(r,list) else r
    o=bpy.data.objects.new('tubo',cu); sc.collection.objects.link(o); bpy.ops.object.select_all(action='DESELECT'); o.select_set(True); bpy.context.view_layer.objects.active=o; bpy.ops.object.convert(target='MESH'); return fim(bpy.context.object,m)
def oc(L,nome,y,col=None): o=junta(L,nome); OC.append((o,y)); col and COL.append(col); return o
def arvore(x,y,e,f):
    L=[tubo([(x,y,0),(x+rs(-.1,.1),y,.9*e),(x+rs(-.25,.25),y,1.9*e)],[.24*e,.17*e,.13*e],TRO)]
    for k in range(5): a=k*1.256+rs(0,.4); L.append(tubo([(x,y,.18),(x+math.cos(a)*.42*e,y+math.sin(a)*.42*e,0)],[.12*e,.04],TRO))
    for k in range(9): a=k*2.4; r=[0,.75,.7,.72,.62,.6,.4,.45,0][k]*e; z=[2.3,2.0,2.1,2.0,2.45,2.5,2.9,2.95,3.2][k]*e; q=rs(.62,.8)*e*(1 if k<6 else .8); L.append(pedra(x+math.cos(a)*r,y+math.sin(a)*r,z,(q,q,q*.8),FOL[f],4,.55))
    oc(L,'arv',y,['c',x,y,.42*e])
def seca(x,y,e):
    L=[tubo([(x,y,0),(x+.1*e,y,1*e),(x-.1*e,y,2.1*e),(x+.15*e,y,3*e)],[.24*e,.17*e,.12*e,.03],TRO)]
    for z,dx,dz in ((1.3,.9,.8),(1.7,-1,.7),(2.2,.6,.7),(2.4,-.5,.6)): L.append(tubo([(x,y,z*e),(x+dx*.6*e,y-.1,(z+dz*.4)*e),(x+dx*e,y-.15,(z+dz)*e)],[.1*e,.06*e,.015],TRO))
    oc(L,'seca',y,['c',x,y,.36*e])
def teia(cx,cy,cz,r,nx=0,nome='teia',y=None):   # teia em pé virada para a câmera
    P=lambda a,q:(cx+math.cos(a)*q,cy+math.sin(a)*q*nx,cz+math.sin(a)*q); L=[tubo([(cx,cy,cz),P(a*math.tau/10+.1,r*rs(.95,1.15))],.018,TEIA) for a in range(10)]
    for k in (.25,.45,.65,.85): L.append(tubo([P(a*math.tau/10+.1,r*k*(1 if a%2 else .95)) for a in range(11)],.014,TEIA))
    return L
# chão
bpy.ops.mesh.primitive_grid_add(x_subdivisions=420,y_subdivisions=340,size=1); ch=bpy.context.object; ch.scale=(26,22,1); bpy.ops.object.transform_apply(scale=True); att=ch.data.color_attributes.new('cor','FLOAT_COLOR','POINT')
TOCA=(3.2,5.0)
def trilha(x,y):
    P=[(-1.5,-9),(-1.2,-4),(0,-1),(1.6,2),(TOCA[0],TOCA[1])]; m=9
    for (a,b),(c_,d) in zip(P,P[1:]): vx,vy=c_-a,d-b; t=max(0,min(1,((x-a)*vx+(y-b)*vy)/(vx*vx+vy*vy))); m=min(m,math.hypot(x-a-vx*t,y-b-vy*t))
    return m
G=[(52,92,54),(66,112,58),(84,134,62),(110,156,70)]; T=[(104,78,62),(130,98,72),(156,122,86)]
for i,v in enumerate(ch.data.vertices):
    x,y=v.co.x,v.co.y; n=fbm((x,y,0),.35)*.6+fbm((x,y,5),1.6)*.4; d=trilha(x,y)+fbm((x,y,9),1.1)*.7; r=random.random()
    if d<.95: k=T[0 if n<-.12+(r-.5)*.2 else 1 if n<.2 else 2]; k=T[0] if d>.84 else k
    else: k=G[max(0,min(3,int((n+.55)*3.4+(r-.5)*.5)))]
    if math.hypot(x-TOCA[0],y-TOCA[1])<2.2+n: k=tuple(int(q*.62) for q in T[1]) if d<.95 else (58,66,74)
    v.co.z=.10*fbm((x,y,2),.5) if d>1 else -.03; att.data[i].color=(*[(q/255)**2.2 for q in k],1)
m=mat('chao',(90,130,70)); t=m.node_tree; a=t.nodes.new('ShaderNodeVertexColor'); a.layer_name='cor'; t.links.new(a.outputs[0],[n for n in t.nodes if n.type=='BSDF_PRINCIPLED'][0].inputs['Base Color']); fim(ch,m); bpy.ops.object.shade_smooth()
# paredão no fundo, com a toca
L=[]; cap=[]
for i in range(46):
    x=-12.5+i*.56; 
    for k in range(3):
        z=[.45,1.35,2.2][k]; y=6.6+k*.35+rs(-.15,.25)+.5*math.sin(x*.5)
        if abs(x-TOCA[0])<1.25 and k<2: continue
        L.append(pedra(x+rs(-.15,.15),y,z,(rs(.6,.85),.8,rs(.6,.8)),PED,3,.4))
    cap.append(pedra(x,7.6+.5*math.sin(x*.5),2.75,(.8,1.1,.45),CAP,3,.3))
junta(L,'paredao'); junta(cap,'capim'); COL.append(['r',-13,5.75,1.9,11]); COL.append(['r',4.5,5.75,13,11]); COL.append(['r',1.9,6.3,4.5,11])
bpy.ops.mesh.primitive_uv_sphere_add(location=(TOCA[0],6.9,.75),scale=(1.3,.75,1.35)); fim(bpy.context.object,PRE)
for a in range(9): u=math.pi*a/8; pedra(TOCA[0]+math.cos(u)*1.42,6.15,.35+math.sin(u)*1.6,(.42,.4,.4),PED,3,.3)
junta(teia(TOCA[0]-.95,5.7,1.6,.75),'t1'); junta(teia(TOCA[0]+1.15,5.75,.85,.6),'t2')
for x,y,q in ((1.35,5.3,.34),(1.75,4.95,.24),(5.0,5.2,.36),(5.45,4.85,.24),(4.75,4.75,.2)): pedra(x,y,q*.9,(q,q,q*1.15),OVO,3,.12); COL.append(['c',x,y,q])
for x,y in ((1.5,5.1),(5.1,5.0)): junta(teia(x,y,.1,.7,.9),'tc')
# árvores
for x,y,e,f in ((-9.2,4.7,1.15,0),(-7.0,5.4,1.0,1),(-9.8,1.6,1.1,1),(-9.4,-2.0,1.2,0),(-8.4,-5.4,1.1,1),(8.6,4.6,1.15,0),(9.6,1.0,1.15,1),(9.2,-2.6,1.1,0),(8.2,-5.6,1.15,2),(-5.2,-6.4,1.0,2),(4.6,-6.6,1.05,1)): arvore(x,y,e,f)
seca(6.7,3.5,1.0); seca(-4.6,4.3,1.0); L=teia(-3.9,4.2,1.5,.62)+teia(6.0,3.4,1.5,.6); junta(L,'tt')
# ruínas: colunas, muro, lajes e braseiros
def coluna(x,y,h):
    L=[caixa(x,y,.14,(.95,.95,.28)),]; bpy.ops.mesh.primitive_cylinder_add(vertices=12,radius=.33,depth=h,location=(x,y,.28+h/2)); L.append(fim(bpy.context.object,PED2))
    for k in range(int(h/.6)): bpy.ops.mesh.primitive_cylinder_add(vertices=12,radius=.36,depth=.07,location=(x,y,.5+k*.6)); L.append(fim(bpy.context.object,PED2))
    L.append(pedra(x+.05,y,.3+h,(.36,.36,.2),PED2,2,.4)); h>2 and L.append(caixa(x,y,.36+h,(.9,.9,.24)))
    oc(L,'col',y,['c',x,y,.52])
coluna(-3.4,1.3,2.3); coluna(4.6,.9,1.3); coluna(-3.6,-2.6,1.0); coluna(4.4,-2.9,2.3)
L=[]
for k in range(6):
    for z in range(3 if k<2 else 2 if k<4 else 1): L.append(caixa(-7.3+k*.72+(z%2)*.3,-.6+.04*k,.24+z*.46,(.7,.5,.44),PED2,rs(-.04,.04)))
oc(L,'muro',-.6,['r',-7.7,-.95,-3.4,-.3])
L=[caixa(5.9+k*.7,-.5,.24,(.68,.5,.44),PED2,rs(-.05,.05)) for k in range(3)]+[caixa(6.2,-.5,.7,(.68,.5,.44),PED2)]; oc(L,'muro2',-.5,['r',5.5,-.85,7.7,-.15])
for i in range(46):
    a=rs(0,math.tau); r=2.9*math.sqrt(random.random()); x,y=.45+math.cos(a)*r,-1+math.sin(a)*r; x=round(x/.72)*.72+(round(y/.72)%2)*.3; y=round(y/.72)*.72; caixa(x,y,-.02+rs(0,.03),(.66,.66,.12),PED2 if i%4 else PED,rs(-.06,.06))
BR=[]
for x,y in ((-1.9,.9),(2.9,.7)):
    L=[tubo([(x+math.cos(a)*.3,y+math.sin(a)*.3,0),(x+math.cos(a)*.1,y+math.sin(a)*.1,.6)],.05,FER) for a in (0.5,2.6,4.7)]; bpy.ops.mesh.primitive_cone_add(vertices=12,radius1=.16,radius2=.4,depth=.32,location=(x,y,.78)); L.append(fim(bpy.context.object,FER)); L.append(pedra(x,y,.92,(.32,.32,.1),BRA,2,.3)); oc(L,'bra',y,['c',x,y,.34]); BR.append([x,y,.98])
for x,y,q in ((-6.4,2.6,.5),(6.9,1.9,.42),(-6.2,-4.3,.46),(2.6,-5.2,.4),(7.0,-4.2,.5),(-2.6,5.2,.5)): oc([pedra(x,y,q*.45,(q,q*.85,q*.75),PED,3,.4),pedra(x+q,y-.2,q*.2,(q*.45,q*.4,q*.36),PED,2,.3)],'rocha',y,['c',x,y,q*.95])
L=[]
for x,y in ((-6.6,3.4),(-6.9,3.1),(6.3,2.7),(-7.8,-3.6),(7.4,-3.5),(-2.9,5.0),(7.7,2.6)):
    for k in range(3): u,v,h=x+rs(-.25,.25),y+rs(-.2,.2),rs(.14,.3); L+= [tubo([(u,v,0),(u,v,h)],.035,OVO),pedra(u,v,h,(.13,.13,.08),COG,2,.05)]
junta(L,'cogu')
# tufos de capim numa malha só
bm=bmesh.new()
for i in range(620):
    x,y=rs(-11,11),rs(-8,6.2)
    if trilha(x,y)<1.25 or math.hypot(x-.45,y+1)<3.1: continue
    for k in range(4): a=rs(0,6.28); h=rs(.16,.34); w=.035; dx,dy=math.cos(a)*.09,math.sin(a)*.05; bm.faces.new([bm.verts.new(p) for p in ((x+dx-w,y+dy,.0),(x+dx+w,y+dy,.0),(x+dx*2.4,y+dy*1.5,h))])
me=bpy.data.meshes.new('capim'); bm.to_mesh(me); o=bpy.data.objects.new('tufos',me); sc.collection.objects.link(o); fim(o,matr('tuf',[(60,112,56),(86,142,60),(136,178,78)],2))
# fotos
def pintar(A,LZ,I,n=40):
    a=A[...,:3]; PL=Image.fromarray(a[::3,::3]).quantize(n,method=Image.Quantize.MEDIANCUT,kmeans=2); pal=np.array(PL.getpalette()[:n*3]).reshape(-1,3); vivas=np.array([(255,150,50),(90,220,230),(226,232,246),(255,214,110)]); pal=np.concatenate([pal,vivas]).astype(np.uint8); PP_=Image.new('P',(1,1)); PP_.putpalette(pal.ravel().tolist()+[0]*(768-pal.size)); ix=np.array(Image.fromarray(a).quantize(palette=PP_,dither=0)); ix=np.minimum(ix,len(pal)-1)
    B=blocos(ix,IW,4)[...,0]; cont=np.stack([(B==k).sum(-1) for k in range(len(pal))],-1); from scipy import ndimage as N
    cont=np.stack([N.uniform_filter(cont[...,k].astype(float),3)+cont[...,k]*.55 for k in range(len(pal))],-1); id_=cont.argmax(-1); lu=N.gaussian_filter(N.median_filter(blocos(LZ[...,:3].astype(float),IW,4).mean((2,3))/255,3),.6); t=(lu>.30).astype(int)+(lu>.52)+(lu>.86); J=I[2::4,2::4].astype(int); d=np.zeros(t.shape,bool)
    for ax in (0,1): e=np.abs(J-np.roll(J,1,ax))[...,:3].sum(-1)>60; d|=e
    d[0]=d[:,0]=False; br=np.isin(id_,range(len(pal)-4,len(pal))); t=np.where(br,2+(lu>.5),t); R=np.stack([rampa(c) for c in pal]); o=R[id_,t]; o[d]=R[id_[d],0]*.62+np.array((20,14,40))*.38; return o.clip(0,255).astype(np.uint8)
def red(im,k):
    a=np.array(im).astype(float); h,w=a.shape[0]//k,a.shape[1]//k; b=a.reshape(h,k,w,k,4).transpose(0,2,1,3,4).reshape(h,w,k*k,4); return b.mean(2)
A,LZ,I=fotos(sc,IW,4,mat_id(),'/tmp/ce.png'); np.savez_compressed('/tmp/ce.npz',A=A,L=LZ,I=I); q=pintar(A,LZ,I); Image.fromarray(q).save('fundo.png')
ob=[o for o in bpy.data.objects if o.type=='MESH']; inf=[]; pe=[]; sc.render.resolution_percentage=25; sc.cycles.samples=4; sc.cycles.filter_width=1.0
se,co=math.sin(math.radians(40)),math.cos(math.radians(40)); px=lambda x:(x*PP+IW/2); py=lambda y:(IH/2-(y-.75)*PP*se)
for o,y in OC:
    for z in ob: z.hide_render=z is not o
    m=np.array(foto(sc,'/tmp/oc.png'))[...,3]>100; from scipy import ndimage as N; m=N.binary_dilation(m); ys,xs=np.nonzero(m)
    if not len(ys): continue
    x0,x1,y0,y1=int(xs.min()),int(xs.max())+1,int(ys.min()),int(ys.max())+1; pe.append(np.dstack([q[y0:y1,x0:x1],np.where(m[y0:y1,x0:x1],255,0)]).astype(np.uint8)); inf.append([x0,y0,x1-x0,y1-y0,round(py(y)/1,1),o.name.split('.')[0]])
x=yy=lh=0; W=Image.new('RGBA',(1000,1800)); od=sorted(range(len(pe)),key=lambda i:-pe[i].shape[0])
for i in od:
    h,w=pe[i].shape[:2]
    if x+w>1000: x=0; yy+=lh; lh=0
    W.paste(Image.fromarray(pe[i]),(x,yy)); inf[i]=[x,yy]+inf[i]; x+=w; lh=max(lh,h)
W.crop((0,0,1000,yy+lh)).save('frente.png')
cl=[['c',round(px(k[1])),round(py(k[2])),round(k[3]*PP)] if k[0]=='c' else ['r',round(px(k[1])),round(py(k[4])),round(px(k[3])),round(py(k[2]))] for k in COL]
json.dump(dict(w=IW,h=IH,pecas=inf,col=cl,braseiros=[[round(px(x)),round(py(y)-z*PP*co)] for x,y,z in BR],toca=[round(px(TOCA[0])),round(py(5.2))]),open('cena.json','w')); print('OK',len(inf),yy+lh)
