import os,sys; os.chdir('/home/claude/jogo_lp'); sys.path.insert(0,'/home/claude/jogo_lp'); from poses import *; import bpy
sc=cena(); R,O=BL(); aplica(P,O,clip(os.environ.get('CL','parado'),float(os.environ.get('TT','0')))); bpy.context.view_layer.update(); V=[];F=[];C=[];N=[];G=[];n=0
for o in bpy.data.objects:
    if o.type!='MESH' or o.name in('ch','chao'): continue
    me=o.data; v=np.empty(len(me.vertices)*3); me.vertices.foreach_get('co',v); w=np.array(o.matrix_world); v=v.reshape(-1,3)@w[:3,:3].T+w[:3,3]; uv=me.uv_layers.active; img=None; ca=me.color_attributes.active_color if len(me.color_attributes) else None
    for m in me.materials:
        if m and m.use_nodes:
            for q in m.node_tree.nodes:
                if q.type=='TEX_IMAGE' and q.image: img=q.image
    px=None
    if img: a=np.empty(img.size[0]*img.size[1]*img.channels,np.float32); img.pixels.foreach_get(a); px=a.reshape(img.size[1],img.size[0],-1)
    for f in me.polygons:
        F.append([n+i for i in f.vertices]+[-1]*(4-len(f.vertices)) if len(f.vertices)<=4 else [n+i for i in list(f.vertices)[:4]])
        if px is not None and uv: u=np.mean([uv.data[l].uv for l in f.loop_indices],0)%1; c=px[int(u[1]*(px.shape[0]-1)),int(u[0]*(px.shape[1]-1))][:3]**(1/2.2 if 0 else 1)
        else: c=np.array((.5,.5,.5))
        C.append(c); G.append(o.name)
    print(o.name,len(me.vertices),len(me.polygons),img and img.name, v.min(0).round(2),v.max(0).round(2)); V.append(v); n+=len(v)
np.savez(os.environ['OUT'],V=np.vstack(V),F=np.array(F),C=np.array(C),G=np.array(G))
