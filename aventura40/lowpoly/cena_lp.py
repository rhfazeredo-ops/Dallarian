import json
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
ABERTO=.54   # distancia entre as maos no cabo (martelo de duas maos)
_p=((-.20,-.30,.03),(-.74,-.10,.66),.54)
# golpes: quadro, quadril(x,y,z), giro quadril, giro peito, inclina frente, inclina lado, passo do pe esq (x,y), mao dir (no peito), cabo (no peito), abertura
_q=((0,0,0),0,0,0,0,(0,0))+_p
GOLPES={
 'GolpeLado':[(0,*_q),(9,(-.05,.03,-.05),-16,-44,2,-4,(0,0),(-.33,-.22,.04),(-.82,.40,.36),.42),(13,(.02,-.05,-.08),6,4,8,0,(.0,-.12),(-.17,-.46,-.03),(-.74,-.66,.02),.31),(16,(.05,-.06,-.08),20,42,8,4,(.0,-.14),(-.02,-.48,-.04),(-.25,-.96,-.02),.28),(20,(.05,-.05,-.07),22,52,6,4,(.0,-.14),(.0,-.46,.0),(-.15,-.98,.12),.28),(26,(.02,-.01,-.03),8,14,3,2,(.0,-.05),(-.17,-.46,.02),(-.80,-.52,.30),.42),(34,*_q)],
 'GolpeCima':[(0,*_q),(10,(0,.05,.0),-6,-14,-12,0,(0,0),(-.14,-.27,.38),(-.26,.30,.92),.40),(15,(.01,-.10,-.14),6,10,36,0,(.02,-.20),(-.08,-.46,-.14),(-.20,-.94,-.22),.23),(21,(.01,-.10,-.14),6,10,37,0,(.02,-.20),(-.08,-.46,-.14),(-.20,-.94,-.22),.23),(34,*_q)]}
FIM={k:v[-1][0] for k,v in GOLPES.items()}
def giro(eixo,g):
    c,q=math.cos(math.radians(g)),math.sin(math.radians(g)); return np.array([[c,-q,0],[q,c,0],[0,0,1]]) if eixo=='z' else np.array([[1,0,0],[0,c,-q],[0,q,c]]) if eixo=='x' else np.array([[c,0,q],[0,1,0],[-q,0,c]])
RIG={}; MOV=pickle.load(open('/home/claude/corpo50/mov.pkl','rb')); RE=MOV['rest']
PAI=dict(pelvis='Root',spine_01='pelvis',spine_02='spine_01',spine_03='spine_02',neck_01='spine_03',head='neck_01')
for s in'lr': PAI.update({f'clavicle_{s}':'spine_03',f'upperarm_{s}':f'clavicle_{s}',f'lowerarm_{s}':f'upperarm_{s}',f'hand_{s}':f'lowerarm_{s}',f'thigh_{s}':'pelvis',f'calf_{s}':f'thigh_{s}',f'foot_{s}':f'calf_{s}',f'ball_{s}':f'foot_{s}'})
nm=lambda b:'Head' if b=='head' else b
AJ={k:np.array(v) for k,v in json.load(open('ajuste_maos.json')).items()} if os.path.exists('ajuste_maos.json') else {}   # correcao por quadro (desvia.py): tira o martelo de dentro do corpo
class Heroi:
    def __init__(s,J): s.J=J; s.al={}; s.aj=None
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
    def gira(s,b,R,d=0):   # gira o osso b e tudo que pende dele em volta da junta
        p=s.p(b,s.J[b][0])
        for x in s.T:
            y=x
            while y in PAI and y!=b: y=PAI[y]
            if y==b: A,t=s.T[x]; s.T[x]=(R@A,R@(t-p)+p+d)
    def perna(s,l,alvo,Rp):   # pe preso no chao
        bs=['thigh_'+l,'calf_'+l,'foot_'+l]; a,e,h=[s.p(b,s.J[b][0]) for b in bs]; L1,L2=np.linalg.norm(e-a),np.linalg.norm(h-e); d=alvo-a; D_=min(np.linalg.norm(d),(L1+L2)*.998); d=un(d); x=(L1*L1-L2*L2+D_*D_)/(2*D_); r=math.sqrt(max(0,L1*L1-x*x)); po=e-a; po=un(po-d*(po@d)+V(0,-.02,0)); e2=a+d*x+po*r
        s.gira(bs[0],rot(e-a,e2-a)); e,h=[s.p(b,s.J[b][0]) for b in bs[1:]]; s.gira(bs[1],rot(h-e,a+d*D_-e)); s.gira(bs[2],Rp@s.T[bs[2]][0].T)
    def golpe(s,nome,f):
        s.pose('Idle_Loop',0); K=GOLPES[nome]; f=min(max(f,0),K[-1][0]); i=max(j for j in range(len(K)-1) if K[j][0]<=min(f,K[-1][0]-.001)); a,b=K[i],K[i+1]; u=(f-a[0])/(b[0]-a[0]); bate=2 if nome=='GolpeLado' else 1
        u=u*u if i==1 else (1-(1-u)**2 if (i==2 and bate==2) else u*u*(3-2*u)); q=[None]+[np.array(x,float)*(1-u)+np.array(y,float)*u for x,y in zip(a[1:],b[1:])]; q=[q[1],q[2],q[3],q[4],q[5],q[6],None,q[7],q[8],q[9]]
        pes={l:(s.p('foot_'+l,s.J['foot_'+l][0]),s.T['foot_'+l][0].copy()) for l in'lr'}; s.gira('pelvis',giro('z',q[1]),q[0])
        for w in('spine_01','spine_02','spine_03'): s.gira(w,giro('z',q[2]/3)@giro('x',q[3]/3)@giro('y',q[4]/3))
        s.gira('neck_01',giro('x',-q[3]*.35)@giro('z',-(q[1]+q[2])*.55))
        for l in'lr': p,R=pes[l]; s.perna(l,p+(V(q[5][0],q[5][1],.0) if l=='l' else 0),R)
        return q
    def quadro(s,ac,f):
        ab=ABERTO; K_=s.golpe(ac,f) if ac in GOLPES else s.pose(ac,f); A,_=s.T['spine_03']; s.tr=A; o=s.p('spine_03',s.J['spine_03'][0]); n=ac.split('_')[0]
        if n in('Jog','Sprint'): c=o+A@V(-.17,-.36,.03); z=un(A@V(-.80,-.20,.56))
        elif n in('Idle','Walk'): c=o+A@V(-.20,-.30,.03); z=un(A@V(-.74,-.10,.66))
        else: c=o+A@K_[7]; z=un(A@K_[8]); ab=float(K_[9])
        dl=s.aj if s.aj is not None else AJ.get(ac)
        if dl is not None:
            if s.aj is None: j=f%len(dl) if 'Loop' in ac else min(f,len(dl)-1); j0=int(j); dl=dl[j0]*(1-j+j0)+dl[(j0+1)%len(dl)]*(j-j0)
            c=c+A@dl[:3]; z=un(z+A@dl[3:6])
        OFF=-ab; SOBE=ab-.37; a=s.p('upperarm_l',s.J['upperarm_l'][0]); al=c+z*OFF; v=a-al; lim=sum(np.linalg.norm(s.J[b+'_l'][1]-s.J[b+'_l'][0]) for b in('upperarm','lowerarm'))+.05; d=np.linalg.norm(v)
        if d>lim: c=c+v/d*(d-lim)
        s.leva('r',c,z); s.leva('l',c+z*OFF,z); c,_=s.peg('r'); X=s.T['hand_r'][0]@V(-1,0,0); X=un(X-z*(X@z)); X=un(np.cross(z,un(np.cross(X,z)))) ; 
        if ac in GOLPES:   # a face do martelo aponta para onde ele vai
            K=GOLPES[ac]; w=min(f/K[1][0],1.)*min(max((K[-1][0]-f)/(K[-1][0]-(K[4] if len(K)>5 else K[3])[0]),0),1.); w=w*w*(3-2*w); N=V(0,0,1) if ac=='GolpeLado' else V(1,0,0); XX=np.cross(N,z); XX=un(XX-z*(XX@z)); XX=XX if XX@X>=0 or w>=.999 else XX; an=math.atan2(np.cross(X,XX)@z,X@XX); an=(an+math.pi/2)%math.pi-math.pi/2; X=X*math.cos(an*w)+np.cross(z,X)*math.sin(an*w)
        Y=np.cross(z,X); s.T['MART']=(np.stack([X,Y,z],1),c-z*SOBE); return s.T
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
