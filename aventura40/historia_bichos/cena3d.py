import bpy,math,numpy as np
from mathutils import Vector,Matrix
from PIL import Image
ELEV=65
def zera():
    bpy.ops.wm.read_factory_settings(use_empty=True); sc=bpy.context.scene; sc.render.engine='CYCLES'; sc.cycles.device='CPU'; sc.cycles.samples=6; sc.cycles.use_denoising=False; sc.cycles.max_bounces=2; sc.render.film_transparent=True
    sc.view_settings.view_transform='Standard'; sc.render.image_settings.file_format='PNG'; sc.render.image_settings.color_mode='RGBA'; sc.render.use_persistent_data=True
    w=bpy.data.worlds.new('w'); sc.world=w; w.use_nodes=True; [setattr(n.inputs[0],'default_value',(.62,.68,.85,1)) for n in w.node_tree.nodes if n.type=='BACKGROUND']; [setattr(n.inputs[1],'default_value',  .5) for n in w.node_tree.nodes if n.type=='BACKGROUND']
    l=bpy.data.objects.new('sol',bpy.data.lights.new('sol','SUN')); l.data.energy=2.9; l.data.color=(1,.95,.84); l.data.angle=.02; sc.collection.objects.link(l); l.rotation_euler=(math.radians(38),math.radians(-34),0)
    return sc
def camera(sc,larg,alvo,px,ss=4,elev=ELEV):
    c=bpy.data.objects.new('cam',bpy.data.cameras.new('cam')); c.data.type='ORTHO'; c.data.ortho_scale=larg; c.data.clip_end=200; sc.collection.objects.link(c); e=math.radians(elev)
    c.location=Vector(alvo)+Vector((0,-math.cos(e),math.sin(e)))*30; c.rotation_euler=(math.radians(90-elev),0,0); sc.camera=c; sc.render.resolution_x=sc.render.resolution_y=px*ss; return c
def mat(nome,cor,emit=0,metal=0):
    m=bpy.data.materials.new(nome); m.use_nodes=True; b=[n for n in m.node_tree.nodes if n.type=='BSDF_PRINCIPLED'][0]; L=[(v/255)**2.2 for v in cor]; b.inputs['Base Color'].default_value=(*L,1); b.inputs['Roughness'].default_value=.75
    if emit: b.inputs['Emission Color'].default_value=(*L,1); b.inputs['Emission Strength'].default_value=emit
    return m
def foto(sc,arq): sc.render.filepath=arq; bpy.ops.render.render(write_still=True); return Image.open(arq).convert('RGBA')
def reduz(im,px):   # reduz em bloco: cor média só dos pixels cheios, borda dura
    a=np.array(im).astype(float); k=a.shape[0]//px; b=a.reshape(px,k,px,k,4).transpose(0,2,1,3,4).reshape(px,px,k*k,4); al=b[...,3:]/255; s=al.sum(2); rgb=(b[...,:3]*al).sum(2)/np.maximum(s,1e-3); return np.dstack([rgb,np.where(s[...,0]>k*k*.5,255,0)]).clip(0,255).astype(np.uint8)
def contorno(a,ink=(26,22,40)):
    op=a[...,3]>0; p=np.pad(op,1); e=~op&(p[:-2,1:-1]|p[2:,1:-1]|p[1:-1,:-2]|p[1:-1,2:]); a=a.copy(); a[e]=(*ink,255); return a

def mat_id():   # cor sorteada por objeto + direção da face: serve para achar as linhas de dentro
    m=bpy.data.materials.new('id'); m.use_nodes=True; t=m.node_tree; t.nodes.clear(); o=t.nodes.new('ShaderNodeOutputMaterial'); e=t.nodes.new('ShaderNodeEmission'); i=t.nodes.new('ShaderNodeObjectInfo'); h=t.nodes.new('ShaderNodeHueSaturation'); h.inputs['Color'].default_value=(1,.1,.1,1)
    t.links.new(i.outputs['Random'],h.inputs['Hue']); t.links.new(h.outputs[0],e.inputs[0]); t.links.new(e.outputs[0],o.inputs[0]); return m
def pixel(sc,px,ss=4,idm=None,tmp='/tmp/r.png',linha=.62):
    vl=bpy.context.view_layer; vl.material_override=None; sc.cycles.samples=6; a=reduz(foto(sc,tmp),px)
    if idm:
        vl.material_override=idm; sc.cycles.samples=1; sc.render.resolution_x=sc.render.resolution_y=px*2; b=np.array(foto(sc,tmp)).astype(int)[::2,::2]; sc.render.resolution_x=sc.render.resolution_y=px*ss; vl.material_override=None
        d=np.zeros((px,px),bool); cheio=a[...,3]>0
        for ax in (0,1): df=np.abs(b-np.roll(b,1,ax))[...,:3].sum(2)>70; d|=df&cheio&np.roll(cheio,1,ax)
        f=a[...,:3].astype(float); f[d]=f[d]*linha+np.array((20,14,44))*(1-linha)*.6; a[...,:3]=f.clip(0,255).astype(np.uint8)
    return a
def paleta(cels,n=48):   # mesma paleta para todos os quadros
    px=np.concatenate([c[c[...,3]>0][:,:3] for c in cels]); px=px[::max(1,len(px)//200000)]; P=Image.fromarray(px[None]).quantize(n,method=Image.Quantize.MEDIANCUT); r=[]
    for c in cels:
        q=np.array(Image.fromarray(c[...,:3]).quantize(palette=P,dither=0).convert('RGB')); r.append(contorno(np.dstack([q,c[...,3]])))
    return r

def respira(L,i,a=.028):   # parado: o corpo sobe e desce de leve, mais em cima do que no pe
    k=[0,.6,1,.6][i%4]*a; bpy.context.view_layer.update()
    for o in L: m=o.matrix_local.copy(); m.translation.z*=1+k; o.matrix_local=m
