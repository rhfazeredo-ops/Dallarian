"""Exporta o herói numa pose como malha (para virar estátua): HEROI=aur python3 pose_malha.py p 0 saida.npz [ignora materiais]"""
import sys; A_=sys.argv[1:]; sys.argv=['x']; exec(open('heroi.py').read())
import numpy as np
faz(A_[0],int(A_[1])); R0.rotation_euler=(0,0,math.pi); up(); dg=bpy.context.evaluated_depsgraph_get(); V=[];F=[];K=[];O=[]; nm=[];b=0; no=0
for i in dg.object_instances:
    o=i.object
    if o.type not in('MESH','CURVE') or o.hide_render: continue
    try: me=o.to_mesh()
    except RuntimeError: continue
    if not me or not len(me.polygons): continue
    M4=np.array(i.matrix_world); v=np.empty(len(me.vertices)*3,np.float32); me.vertices.foreach_get('co',v); v=v.reshape(-1,3)@M4[:3,:3].T+M4[:3,3]
    ms=[(m.name.split('.')[0] if m else '?') for m in me.materials] or ['?']; me.calc_loop_triangles()
    # ilhas viram ids de contorno
    p=list(range(len(v)))
    def ac(a):
        while p[a]!=a: p[a]=p[p[a]]; a=p[a]
        return a
    for e in me.edges: p[ac(e.vertices[0])]=ac(e.vertices[1])
    V.append(v)
    for t in me.loop_triangles:
        m=ms[min(t.material_index,len(ms)-1)]; m in nm or nm.append(m); F.append([b+q for q in t.vertices]); K.append(nm.index(m)); O.append(b+ac(t.vertices[0]))
    b+=len(v); no+=1; o.to_mesh_clear()
V=np.concatenate(V); np.savez(A_[2],V=V,F=np.array(F),K=np.array(K),O=np.array(O),nm=np.array(nm),cor=np.array([C.get(n,(150,150,150))[:3] for n in nm])); print(HR,no,len(V),len(F),V.min(0),V.max(0),nm)
