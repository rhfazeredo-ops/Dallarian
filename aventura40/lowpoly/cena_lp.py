import sys; sys.path[:0]=['/home/claude/gente']; import cena3d as C3, bpy, math, numpy as np, os, pickle
from PIL import Image; from mathutils import Vector,Matrix
import importlib.util as iu
import dallarian as D
from malha import *
sys.path.append('/home/claude/corpo50')
def rot(a,b):
    a=un(a);b=un(b);v=np.cross(a,b);c=a@b; 
    if c<-.9999: return -np.eye(3)
    K=np.array([[0,-v[2],v[1]],[v[2],0,-v[0]],[-v[1],v[0],0]]); return np.eye(3)+K+K@K/(1+c)
FACE={'ca':13,'cabe':13,'orel':2,'ol':2,'orr':2,'h':2}
ABERTO=.50   # distancia entre as maos no cabo (martelo de duas maos)
_p=((-.20,-.30,.03),(-.74,-.10,.66),.50)
GOLPE=[(0,*_p),(7,(-.15,-.20,.36),(-.42,.42,.80),.44),(12,(-.05,-.42,-.10),(.08,-.78,-.62),.28),(18,(-.05,-.42,-.13),(.08,-.74,-.67),.28),(28,*_p),(60,*_p)]   # quadro, mao direita, direcao do cabo (no peito), abertura
RIG={}; MOV=pickle.load(open('/home/claude/corpo50/mov.pkl','rb')); RE=MOV['rest']
PAI=dict(pelvis='Root',spine_01='pelvis',spine_02='spine_01',spine_03='spine_02',neck_01='spine_03',head='neck_01')
for s in'lr': PAI.update({f'clavicle_{s}':'spine_03',f'upperarm_{s}':f'clavicle_{s}',f'lowerarm_{s}':f'upperarm_{s}',f'hand_{s}':f'lowerarm_{s}',f'thigh_{s}':'pelvis',f'calf_{s}':f'thigh_{s}',f'foot_{s}':f'calf_{s}',f'ball_{s}':f'foot_{s}'})
nm=lambda b:'Head' if b=='head' else b
class Heroi:
    def __init__(s,J): s.J=J; s.al={}
    def prep(s):
        J=s.J
        for b in PAI:
            n=b[:-2] if b[-2:] in('_l','_r') else b
            if n in('upperarm','lowerarm','hand','thigh','calf'):
                d1=J[b][1]-J[b][0]; d2=RE['middle_01'+b[-2:]][1]-RE[b][1] if n=='hand' else RE[b][0]@V(0,1,0); s.al[b]=rot(d1,d2)
            else: s.al[b]=np.eye(3)
    def pose(s,ac,f,passo=.80):
        L=MOV[ac]; f=f%len(L); i=int(f); g=f-i; q0,q1=L[i],L[(i+1)%len(L)]; J=s.J; k=J['pelvis'][0][2]/RE['pelvis'][1][2]; T={'Root':(np.eye(3),np.zeros(3))}
        def R_(n):
            M=q0[n][0]*(1-g)+q1[n][0]*g; U,_,Vt=np.linalg.svd(M); return U@Vt
        for b,p in PAI.items():
            n=nm(b); A=R_(n)@RE[n][0].T@s.al[b]; h=J[b][0]
            c=h+((q0['pelvis'][1]*(1-g)+q1['pelvis'][1]*g)-RE['pelvis'][1])*k if b=='pelvis' else T[p][0]@h+T[p][1]; T[b]=(A,c-A@h)
        s.T=T; return T
    def p(s,b,x): A,t=s.T[b]; return A@x+t
    def ik(s,l,alvo):
        T=s.T; bs=['upperarm_'+l,'lowerarm_'+l,'hand_'+l]; a,e,h=[s.p(b,s.J[b][0]) for b in bs]; L1,L2=np.linalg.norm(e-a),np.linalg.norm(h-e); d=alvo-a; D_=min(np.linalg.norm(d),(L1+L2)*.992); d=un(d); alvo=a+d*D_; x=(L1*L1-L2*L2+D_*D_)/(2*D_); r=math.sqrt(max(0,L1*L1-x*x)); po=s.tr@V(.75 if l=='l' else -.75,.55,-.75); po=un(po-d*(po@d)); e2=a+d*x+po*r; R1=rot(e-a,e2-a); R2=rot(h-e,alvo-e2)
        A,t=T[bs[0]]; T[bs[0]]=(R1@A,R1@(t-a)+a); A,t=T[bs[1]]; T[bs[1]]=(R2@A,R2@(t-e)+e2); A,t=T[bs[2]]; T[bs[2]]=(R2@A,R2@(t-h)+alvo)
    def peg(s,l): A,_=s.T['hand_'+l]; return s.p('hand_'+l,s.J['PEG_'+l]),A@V(0,-1,0)
    def leva(s,l,alvo,z):
        for _ in range(5):
            c,zz=s.peg(l); 
            if zz@z<-.2 and l=='l' and False: z=-z
            g=rot(zz,z); h=s.p('hand_'+l,s.J['hand_'+l][0]); A,t=s.T['hand_'+l]; s.T['hand_'+l]=(g@A,g@(t-h)+h); c,_=s.peg(l); s.ik(l,alvo-(c-h)); 
        c,zz=s.peg(l); g=rot(zz,z); h=s.p('hand_'+l,s.J['hand_'+l][0]); A,t=s.T['hand_'+l]; s.T['hand_'+l]=(g@A,g@(t-h)+h)
    def quadro(s,ac,f):
        ab=ABERTO; s.pose(ac,f); A,_=s.T['spine_03']; s.tr=A; o=s.p('spine_03',s.J['spine_03'][0]); n=ac.split('_')[0]
        if n in('Jog','Sprint'): c=o+A@V(-.20,-.27,.0); z=un(A@V(-.80,.02,.60))
        elif n in('Idle','Walk'): c=o+A@V(-.20,-.30,.03); z=un(A@V(-.74,-.10,.66))
        else:   # golpe de martelo: ergue por cima do ombro, esmaga na frente (a mao de cima escorrega pelo cabo)
            i=max(j for j in range(len(GOLPE)-1) if GOLPE[j][0]<=min(f,GOLPE[-1][0]-.01)); a0,b0=GOLPE[i],GOLPE[i+1]; u=(f-a0[0])/(b0[0]-a0[0]); u=min(max(u,0),1); u=u*u*(3-2*u) if i!=1 else u*u; q=[np.array(x)*(1-u)+np.array(y)*u for x,y in zip(a0[1:],b0[1:])]; c=o+A@q[0]; z=un(A@q[1]); ab=float(q[2])
        OFF=-ab; SOBE=ab-.28; a=s.p('upperarm_l',s.J['upperarm_l'][0]); al=c+z*OFF; v=a-al; lim=sum(np.linalg.norm(s.J[b+'_l'][1]-s.J[b+'_l'][0]) for b in('upperarm','lowerarm'))+.05; d=np.linalg.norm(v)
        if d>lim: c=c+v/d*(d-lim)
        s.leva('r',c,z); s.leva('l',c+z*OFF,z); c,_=s.peg('r'); X=s.T['hand_r'][0]@V(-1,0,0); X=un(X-z*(X@z)); X=un(np.cross(z,un(np.cross(X,z)))) ; Y=np.cross(z,X); s.T['MART']=(np.stack([X,Y,z],1),c-z*SOBE); return s.T
    def lado(s,X,Y): return False
def monta():
    P=D.monta(); h=Heroi(D.J); h.prep(); return P,h
def blender(P,atlas='atlas.png'):
    im=bpy.data.images.load(os.path.abspath(atlas)); mt=bpy.data.materials.new('pint'); mt.use_nodes=True; t=mt.node_tree; b=[x for x in t.nodes if x.type=='BSDF_PRINCIPLED'][0]; tx=t.nodes.new('ShaderNodeTexImage'); tx.image=im; t.links.new(tx.outputs[0],b.inputs['Base Color']); b.inputs['Roughness'].default_value=.9; b.inputs['Specular IOR Level'].default_value=.12
    t.links.new(tx.outputs[0],b.inputs['Emission Color']); b.inputs['Emission Strength'].default_value=.06
    R=bpy.data.objects.new('R',None); bpy.context.scene.collection.objects.link(R); O={}
    for n,m in P.items():
        me=bpy.data.meshes.new(n); me.from_pydata([tuple(p) for p in m.P],[],m.F); uv=me.uv_layers.new(name='u'); 
        k=0
        for pl,us in zip(me.polygons,m.UV):
            for li,u in zip(pl.loop_indices,us): uv.data[li].uv=u
        import bmesh; bm=bmesh.new(); bm.from_mesh(me); bmesh.ops.recalc_face_normals(bm,faces=bm.faces) if n not in('cabelo','h') else None; bm.to_mesh(me); bm.free()
        me.materials.append(mt); o=bpy.data.objects.new(n,me); bpy.context.scene.collection.objects.link(o); o.parent=R; me.shade_smooth(); me.set_sharp_from_angle(angle=math.radians(2 if n=='cabelo' else FACE.get(n[:4],8))); O[n]=o
    return R,O
def aplica(P,O,T):
    for n,m in P.items():
        N=np.zeros((len(m.P),3))
        for i,(p,b) in enumerate(zip(m.P,m.B)):
            for bb,w in b: A,t=T[bb]; N[i]+=w*(A@p+t)
        O[n].data.vertices.foreach_set('co',N.ravel()); O[n].data.update()
def cena():
    sc=C3.zera(); l=sc.objects['sol']; l.data.energy=3.0; l.data.angle=.25; l.data.color=(1,.95,.86); l.rotation_euler=(math.radians(42),math.radians(-30),0); k=bpy.data.objects.new('ct',bpy.data.lights.new('ct','SUN')); k.data.energy=1.1; k.data.color=(.55,.70,1); sc.collection.objects.link(k); k.rotation_euler=(math.radians(-60),math.radians(35),0); sc.cycles.samples=24; sc.cycles.max_bounces=3; return sc
def cam(sc,l,alvo,px,e):
    if sc.camera: bpy.data.objects.remove(sc.camera)
    C3.camera(sc,l,alvo,1,ss=1,elev=e); sc.render.resolution_x=sc.render.resolution_y=px
