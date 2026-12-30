# monta no Blender, projeta a arte do dono (frente/costas/lados) como cor por vertice em malha fina e tira foto
import sys; sys.path.insert(0,'/home/claude/gente'); from cena3d import *; from corpo import malha
import numpy as np
H=1.8
def cor_proj(P,Nn,n,DY,livre=None):
    out=np.zeros((len(P),3)); tot=np.zeros(len(P))
    for v in('frente','costas','esq','dir'):
        im=np.array(Image.open(f'ref/{n}_{v}.png')).astype(float); h,w=im.shape[:2]; m=h/H
        if v=='frente': X=w/2+P[:,0]*m; k=np.clip(-Nn[:,1],0,1)**3
        elif v=='costas': X=w/2-P[:,0]*m; k=np.clip(Nn[:,1],0,1)**3
        elif v=='esq': X=(P[:,1]-DY)*m; k=np.clip(Nn[:,0],0,1)**6
        else: X=w-(P[:,1]-DY)*m; k=np.clip(-Nn[:,0],0,1)**6
        Y=h-1-P[:,2]*m
        # preenche fora da silhueta com a cor mais perto de dentro
        from scipy import ndimage as nd
        M=nd.binary_erosion(im[...,3]>127,iterations=3); ix=nd.distance_transform_edt(~M,return_distances=False,return_indices=True); C=im[...,:3][ix[0],ix[1]]; C=np.stack([nd.gaussian_filter(C[...,i],.6) for i in range(3)],-1)
        c=np.stack([nd.map_coordinates(C[...,i],[np.clip(Y,0,h-1),np.clip(X,0,w-1)],order=1) for i in range(3)],-1); 
        if v in('esq','dir') and livre is not None: k=k*livre
        else: k=k+1e-3
        out+=c*k[:,None]; tot+=k
    return out/np.maximum(tot,1e-4)[:,None]
def corpo_bl(n,sub=2):
    d=np.load(n+'.npz'); V,F,G=malha(); N=d['N']; f=[q for q,g in zip(F,G) if g=='body']; me=bpy.data.meshes.new(n); me.from_pydata(N[:13380].tolist(),[],f); me.update(); o=bpy.data.objects.new(n,me); GB=[str(b) for b in d['B']]; W=d['W'][:13380]; [o.vertex_groups.new(name=b) for b in GB]; [o.vertex_groups[int(j)].add([int(i)],float(W[i,j]),'REPLACE') for i,j in zip(*np.where(W>.002))]; bpy.context.scene.collection.objects.link(o)
    if sub: bpy.context.view_layer.objects.active=o; m=o.modifiers.new('s','SUBSURF'); m.levels=m.render_levels=sub; dg=bpy.context.evaluated_depsgraph_get(); e=bpy.data.meshes.new_from_object(o.evaluated_get(dg)); o.modifiers.clear(); o.data=e
    me=o.data; me.shade_smooth(); return o,float(d['DY'])
def material(o,n,DY,metodo='cor'):
    me=o.data; k=len(me.vertices); P=np.empty(k*3); me.vertices.foreach_get('co',P); P=P.reshape(-1,3); Nn=np.empty(k*3); me.vertices.foreach_get('normal',Nn); Nn=Nn.reshape(-1,3)
    gi={g.index:g.name for g in o.vertex_groups}; livre=np.array([sum(g.weight for g in v.groups if gi[g.group].split('_')[0] in('upperarm','lowerarm','hand','index','middle','ring','pinky','thumb','head','neck','calf','foot','ball')) if v.co.z>.72 else 1 for v in me.vertices]); livre=np.clip(livre*1.5-.4,0,1); c=cor_proj(P,Nn,n,DY,livre)/255; a=me.color_attributes.new('cor','FLOAT_COLOR','POINT'); a.data.foreach_set('color',np.c_[c**2.2,np.ones(k)].ravel()); m=mat('pele_',(200,150,110)); t=m.node_tree; at=t.nodes.new('ShaderNodeVertexColor'); at.layer_name='cor'; b=[x for x in t.nodes if x.type=='BSDF_PRINCIPLED'][0]; t.links.new(at.outputs[0],b.inputs['Base Color']); b.inputs['Roughness'].default_value=.6; me.materials.clear(); me.materials.append(m); return m
def cinza(o): m=mat('cz',(170,170,175)); o.data.materials.clear(); o.data.materials.append(m)
if __name__=='__main__':
    n=sys.argv[1]; sc=zera(); o,DY=corpo_bl(n); camera(sc,2.0,(0,-.05,.9),1,ss=1,elev=12); sc.render.resolution_x=sc.render.resolution_y=620; sc.cycles.samples=24; sc.objects['sol'].data.angle=.3; sc.objects['sol'].data.energy=2.6
    W=Image.new('RGB',(620*4,1240),(110,125,110))
    for l,fn in enumerate((lambda:cinza(o),lambda:material(o,n,DY))):
        fn()
        for i,a in enumerate((0,-40,90,180)): o.rotation_euler=(0,0,math.radians(a)); q=foto(sc,'/tmp/p.png'); W.paste(q,(i*620,l*620),q)
    W.resize((1860,930)).save('/tmp/v.png')
