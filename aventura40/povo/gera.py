# QUEM=dimas,... PARTE=0/2 python3 gera.py -> q/<tipo>/<clipe>_<i>_<d>.png (cor em cinza) e _m.png (classe)
import sys; sys.path.insert(0,'/home/claude/povo5'); from povo import *; import time,bpy,zlib
ESC=41.; KR=2.5; AM=int(os.environ.get('AM','16')); O_='/home/claude/povo5/q/'
NIV=(0,.5,1.); IDC=[(NIV[a],NIV[b],NIV[c]) for a in range(3) for b in range(3) for c in range(3)][1:]   # cor de cada classe na passada de máscara
def material():
    mt=bpy.data.materials.new('cin'); mt.use_nodes=True; t=mt.node_tree; b=[x for x in t.nodes if x.type=='BSDF_PRINCIPLED'][0]; a=t.nodes.new('ShaderNodeVertexColor'); a.layer_name='tom'; t.links.new(a.outputs[0],b.inputs['Base Color']); b.inputs['Roughness'].default_value=.85; b.inputs['Specular IOR Level'].default_value=.15
    mi=bpy.data.materials.new('ids'); mi.use_nodes=True; t=mi.node_tree; t.nodes.clear(); o=t.nodes.new('ShaderNodeOutputMaterial'); e=t.nodes.new('ShaderNodeEmission'); a=t.nodes.new('ShaderNodeVertexColor'); a.layer_name='ide'; t.links.new(a.outputs[0],e.inputs[0]); t.links.new(e.outputs[0],o.inputs[0]); return mt,mi
def poe(G,mt):
    import bmesh; R=bpy.data.objects.new('R',None); bpy.context.scene.collection.objects.link(R); O={}; tri=0
    for n,m in G.PC.items():
        me=bpy.data.meshes.new(n); me.from_pydata([tuple(p) for p in m.P],[],m.F); cl=[int(u[0][0]*4)+4*int((1-u[0][1])*4) for u in m.UV]; at=me.attributes.new('cls','INT','FACE'); at.data.foreach_set('value',cl); bm=bmesh.new(); bm.from_mesh(me); bmesh.ops.recalc_face_normals(bm,faces=bm.faces) if n!='rosto' else None; bm.to_mesh(me); bm.free()
        cl=np.empty(len(me.polygons),int); me.attributes['cls'].data.foreach_get('value',cl); a=me.color_attributes.new('tom','FLOAT_COLOR','CORNER'); b=me.color_attributes.new('ide','FLOAT_COLOR','CORNER'); rr=np.random.RandomState(zlib.crc32(n.encode())%9999)
        for pl,c in zip(me.polygons,cl):
            tri+=len(pl.vertices)-2; j=1+rr.uniform(-.035,.035); nz=pl.normal.z
            for li in pl.loop_indices:
                z=me.vertices[me.loops[li].vertex_index].co.z; g=np.interp(z,[0,.35,.95,1.35,1.8],[.74,.86,.95,1.04,1.10]) if n!='arma' else 1.
                if CL[c]=='pele': g=.5+.5*g
                v=(.80*CLARO.get(CL[c],1.)*g*j*(1+.05*nz))**2.2; a.data[li].color=(v,v,v,1); b.data[li].color=(*[q**2.2 if q!=1 else 1. for q in IDC[c]],1)
        me.materials.append(mt); o=bpy.data.objects.new(n,me); bpy.context.scene.collection.objects.link(o); o.parent=R; me.shade_smooth(); me.set_sharp_from_angle(angle=math.radians(12)); O[n]=o
    return R,O,tri
def prepara(t):
    G=Gente(**TIPOS[t]); h=Heroi(G.J); h.prep(); sc=cena(); sc.render.film_transparent=True; sc.cycles.samples=AM; mt,mi=material(); R,O,tri=poe(G,mt); R.scale=(G.k['alt'],)*3
    R.scale=(G.k['alt'],)*3; return G,h,sc,mt,mi,R,O,tri
def camera(sc,G):
    CEL=200 if G.k['alt']<1.2 else 260; AY=CEL*.66; sc.cycles.pixel_filter_type='BLACKMAN_HARRIS'; c40=math.cos(math.radians(40)); cam(sc,CEL/ESC,(0,0,((AY-CEL/2)/ESC)/c40),int(CEL*KR),40); return CEL,AY
def foto2(sc,mi,f,am=AM):
    vl=bpy.context.view_layer; vl.material_override=None; sc.cycles.samples=am; sc.cycles.filter_width=1.4; C3.foto(sc,f+'.png'); vl.material_override=mi; sc.cycles.samples=1; sc.cycles.filter_width=.01; C3.foto(sc,f+'_m.png'); vl.material_override=None
def borda(sc,O,lado):
    bpy.context.view_layer.update(); M_=np.array(sc.camera.matrix_world.inverted()); Q=[]
    for o in O.values(): v=np.empty(len(o.data.vertices)*3); o.data.vertices.foreach_get('co',v); v=v.reshape(-1,3); w=np.array(o.matrix_world); p=v@w[:3,:3].T+w[:3,3]; Q.append((p@M_[:3,:3].T+M_[:3,3])[:,:2])
    Q=np.vstack(Q)/lado+.5; a,b=Q.min(0)-.012,Q.max(0)+.012; assert a.min()>-.01 and b.max()<1.01,(a,b); r=sc.render; r.use_border=True; r.use_crop_to_border=False; r.border_min_x,r.border_min_y=np.clip(a,0,1); r.border_max_x,r.border_max_y=np.clip(b,0,1)
if __name__=='__main__':
    a,b=map(int,os.environ.get('PARTE','0/1').split('/')); L=os.environ.get('QUEM','').split(',') if os.environ.get('QUEM') else list(TIPOS)
    for t in L[a::b]:
        t0=time.time(); G,h,sc,mt,mi,R,O,tri=prepara(t); CEL,AY=camera(sc,G); os.makedirs(O_+t,exist_ok=True)
        for n,(ac,q) in CLP.items():
            for i in range(q):
                if n=='falar' and 'guarda' in t: continue
                fs=[f'{O_}{t}/{n}_{i}_{d}' for d in range(8)]
                if all(os.path.exists(f+'_m.png') for f in fs): continue
                aplica(G.PC,O,clip(h,G,n,i))
                for d,f in enumerate(fs): R.rotation_euler=(0,0,math.radians(45*d)); borda(sc,O,CEL/ESC); foto2(sc,mi,f)
        print(t,tri,'tri',round(time.time()-t0),'s',flush=True)
