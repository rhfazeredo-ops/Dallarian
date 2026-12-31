"""Fotografa peças do cenário lisas e em alta definição (135 px por unidade), várias por foto. As peças ficam afastadas na profundidade para uma não fazer sombra na outra."""
import bpy,math,numpy as np,os,cen
from mathutils import Vector
from cen import SE,CO,PP
from PIL import Image
KS=2.5; U=PP*KS; R_=Vector((1,0,0)); UP=Vector((0,SE,CO)); FD=Vector((0,-CO,SE))
def cena():
    s=bpy.data.scenes.get('FOTO')
    if s: return s
    s=bpy.data.scenes.new('FOTO'); s.render.engine='CYCLES'; s.cycles.device='CPU'; s.cycles.samples=int(os.environ.get('AM','28')); s.cycles.use_denoising=bool(os.environ.get('DEN')); s.cycles.denoiser='OPENIMAGEDENOISE'; s.cycles.denoising_input_passes='RGB_ALBEDO_NORMAL'; s.cycles.denoising_prefilter='FAST'; s.cycles.use_adaptive_sampling=False; s.cycles.max_bounces=3; s.render.film_transparent=True; s.view_settings.view_transform='Standard'; s.render.image_settings.file_format='PNG'; s.render.image_settings.color_mode='RGBA'; s.cycles.pixel_filter_type='BLACKMAN_HARRIS'; s.cycles.filter_width=1.35
    w=bpy.data.worlds.new('wf'); s.world=w; w.use_nodes=True; b=[n for n in w.node_tree.nodes if n.type=='BACKGROUND'][0]; b.inputs[0].default_value=(.62,.70,.90,1); b.inputs[1].default_value=.62
    for nm,e,cor,rot,ang in(('solf',3.3,(1,.93,.80),(math.radians(40),math.radians(-34),0),.03),('ctf',.55,(.70,.80,1),(math.radians(62),math.radians(48),0),.5)):
        l=bpy.data.objects.new(nm,bpy.data.lights.new(nm,'SUN')); l.data.energy=e; l.data.color=cor; l.data.angle=ang; l.rotation_euler=rot; s.collection.objects.link(l)
    c=bpy.data.objects.new('camf',bpy.data.cameras.new('camf')); c.data.type='ORTHO'; c.data.sensor_fit='HORIZONTAL'; c.data.clip_start=1; c.data.clip_end=60000; c.rotation_euler=(math.radians(50),0,0); s.collection.objects.link(c); s.camera=c; return s
def faz(L,tmp='/tmp/folhao.png',W=3000,alt=2600):
    """L = [(chave, objeto, (x0,y0,x1,y1) em unidades de tela: x e y=UP)] -> {chave:(imagem RGBA, ox, oy)}; ox, oy = onde cai o canto em px a partir da origem do mundo"""
    s=cena(); out={}; F=[]; x=y=lh=0; at=[]
    for k,o,(x0,y0,x1,y1) in sorted(L,key=lambda q:-(q[2][3]-q[2][1])):
        w=math.ceil((x1-x0)*U)+10; h=math.ceil((y1-y0)*U)+10
        if x+w>max(W,w): x=0; y+=lh; lh=0
        if at and y+h>alt: F.append(at); at=[]; x=y=lh=0
        at.append((k,o,x0,y1,x,y,w,h)); x+=w; lh=max(lh,h)
    if at: F.append(at)
    for at in F:
        IWf=max(q[4]+q[6] for q in at); IHf=max(q[5]+q[7] for q in at); N=len(at); ob=[]
        for i,(k,o,x0,y1,px,py,w,h) in enumerate(at):
            c=o.copy(); c.matrix_world.translation=R_*((px+5)/U-x0)+UP*(-(py+5)/U-y1)+FD*(-150.*i); s.collection.objects.link(c); ob.append(c)
        cm=s.camera; cm.location=R_*(IWf/2/U)-UP*(IHf/2/U)+FD*300; cm.data.ortho_scale=IWf/U; s.render.resolution_x=IWf; s.render.resolution_y=IHf; s.render.filepath=tmp; bpy.ops.render.render(write_still=True,scene='FOTO'); A=np.array(Image.open(tmp).convert('RGBA'))
        for k,o,x0,y1,px,py,w,h in at: out[k]=(A[py:py+h,px:px+w].copy(),x0*U-5,-y1*U-5)
        for c in ob: bpy.data.objects.remove(c)
    return out
