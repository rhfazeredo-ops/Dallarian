import sys,os; sys.path[:0]=['/home/claude/lowpoly']; AQ=os.path.abspath(os.path.dirname(__file__)); cwd=os.getcwd(); os.chdir('/home/claude/lowpoly'); from cena_lp import cena,cam,C3; os.chdir(AQ); sys.path.insert(0,AQ)
import bpy,math,json,numpy as np; from pecas import *; from copas import *; from PIL import Image
PECAS.update(PECAS_V2); ESC,KR=41.,2.8; PPM=ESC*KR
def material():
    m=bpy.data.materials.new('v'); m.use_nodes=True; t=m.node_tree; b=[n for n in t.nodes if n.type=='BSDF_PRINCIPLED'][0]; a=t.nodes.new('ShaderNodeVertexColor'); a.layer_name='cor'; t.links.new(a.outputs[0],b.inputs['Base Color']); b.inputs['Roughness'].default_value=.85; b.inputs['Specular IOR Level'].default_value=.12; return m
def poe(m,mt):
    P=np.vstack(m.v)
    if getattr(m,'nn',None):   # vira a face que estiver de costas para a normal pintada
        for i,(f,k) in enumerate(zip(m.f,m.nn)):
            if k is None: continue
            a,b,c=P[f[0]],P[f[1]],P[f[2]]; n=np.cross(b-a,c-a); q=np.mean(k,0) if isinstance(k,list) else k
            if n@q<0: m.f[i]=f[::-1]; m.nn[i]=k[::-1] if isinstance(k,list) else k
    me=bpy.data.meshes.new('p'); me.from_pydata(P.tolist(),[],[list(f) for f in m.f]); at=me.color_attributes.new('cor','FLOAT_COLOR','CORNER'); n=sum(len(f) for f in m.f); c=np.ones((n,4)); i=0
    for f,k in zip(m.f,m.c): c[i:i+len(f),:3]=(np.clip(k,0,255)/255)**2.2; i+=len(f)
    at.data.foreach_set('color',c.ravel());
    nn=getattr(m,'nn',None)
    if nn:
        me.update(); me.polygons.foreach_set('use_smooth',np.ones(len(m.f),bool)); fn=np.empty(len(m.f)*3); me.polygons.foreach_get('normal',fn); fn=fn.reshape(-1,3); L=[]
        for f,k,g in zip(m.f,nn,fn): L+= [tuple(g)]*len(f) if k is None else [tuple(x) for x in k] if isinstance(k,list) else [tuple(k)]*len(f)
        me.normals_split_custom_set(L)
    me.materials.append(mt); o=bpy.data.objects.new('p',me); bpy.context.scene.collection.objects.link(o); return o,P
def tudo(nomes,pasta='q'):
    os.makedirs(pasta,exist_ok=True); sc=cena(); mt=material(); sc.cycles.samples=int(os.environ.get('AM','32')); c,s=math.cos(math.radians(40)),math.sin(math.radians(40))
    pl=bpy.data.meshes.new('ch'); pl.from_pydata([(-40,-40,0),(40,-40,0),(40,40,0),(-40,40,0)],[],[(0,1,2,3)]); ch=bpy.data.objects.new('ch',pl); sc.collection.objects.link(ch); ch.is_shadow_catcher=True; BG=[n for n in sc.world.node_tree.nodes if n.type=='BACKGROUND'][0]
    J=json.load(open(pasta+'/pecas.json')) if os.path.exists(pasta+'/pecas.json') else {}
    for n in nomes:
        o,P=poe(PECAS[n](),mt); r=sc.render; r.use_border=False
        for som in(0,1):
            k=PPM if not som else ESC; X=P[:,0]; Y=P[:,2]*c+P[:,1]*s
            if som: # sombra do sol no chao
                L=np.array(sc.objects['sol'].matrix_world)[:3,2]; Q=P-P[:,2:3]*L/L[2]; X=np.r_[Q[:,0],P[:,0]]; Y=np.r_[Q[:,1]*s,P[:,1]*s]
            x0,x1,y0,y1=X.min()-.12,X.max()+.12,Y.min()-.12,Y.max()+.12; w,h=int(math.ceil((x1-x0)*k)),int(math.ceil((y1-y0)*k)); q=max(w,h); cx,cy=(x0+x1)/2,(y0+y1)/2
            cam(sc,q/k,(cx,0,0),q,40); cm=sc.camera; up=np.array([0,s,c]); base=np.array([cx,0,0])+up*cy; d=np.array([0,-c,s])*60; cm.location=tuple(base+d); r.resolution_x=w; r.resolution_y=h; cm.data.ortho_scale=q/k
            ch.hide_render=not som; o.visible_camera=not som; sc.objects['ct'].data.energy=0 if som else 1.1; BG.inputs[1].default_value=.18 if som else .5; f=f'{pasta}/{n}{"_s" if som else ""}.png'; im_=C3.foto(sc,f)
            if som: A=np.array(im_).astype(float); a_=np.clip((A[...,3]-46)/(np.percentile(A[...,3],99.5)-60+1e-3),0,1); from scipy.ndimage import gaussian_filter as GF; a_=GF(a_,1.1); e_=np.ones_like(a_); [e_.__setitem__(ix,0) for ix in((0,),(-1,),(slice(None),0),(slice(None),-1))]; a_*=np.minimum(1,GF(e_,2)*1.0); Image.fromarray(np.dstack([np.full(a_.shape,22),np.full(a_.shape,30),np.full(a_.shape,38),a_*150]).astype(np.uint8)).save(f)
            J.setdefault(n,{})['s' if som else 'o']=[w,h,float(round((0-x0)*k,1)),float(round(y1*k,1))]
        print(n,J[n],len(P),flush=True); bpy.data.objects.remove(o); json.dump(J,open(pasta+'/pecas.json','w'))
if __name__=='__main__': a=sys.argv[1:]; tudo(a or [n for n in PECAS if not os.path.exists(f'q/{n}_s.png')])
