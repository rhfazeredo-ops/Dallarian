"""Fotos de movimentos, de lado e de cima (câmera da Pequena Aventura) -> /tmp/ver.png. Trocar a lista de (arquivo, animação) abaixo."""
import os,bpy,math
from mathutils import Vector
from PIL import Image
fs=[]
for arq,an in (('UAL1','Walk_Loop'),('UAL2','Sword_Regular_Combo')):
    bpy.ops.wm.read_factory_settings(use_empty=True); bpy.ops.import_scene.gltf(filepath=f'{os.path.dirname(os.path.realpath(__file__))}/{arq}.glb')
    arm=[o for o in bpy.data.objects if o.type=='ARMATURE'][0]; act=[x for x in bpy.data.actions if x.name.startswith(an)][0]
    for t in list(arm.animation_data.nla_tracks): arm.animation_data.nla_tracks.remove(t)
    arm.animation_data.action=act
    if act.slots: arm.animation_data.action_slot=act.slots[0]
    for o in bpy.data.objects:
        if o.name.startswith('Icosphere'): o.hide_render=True
    sc=bpy.context.scene; w=bpy.data.worlds.new('w'); sc.world=w; sc.render.engine='CYCLES'; sc.cycles.samples=8; sc.cycles.device='CPU'; w.use_nodes=True
    bg=[n for n in w.node_tree.nodes if n.type=='BACKGROUND']; 
    if bg: bg[0].inputs[0].default_value=(.6,.7,.6,1)
    l=bpy.data.objects.new('l',bpy.data.lights.new('l','SUN')); l.data.energy=3; l.rotation_euler=(.6,.4,0); sc.collection.objects.link(l)
    sc.render.resolution_x=sc.render.resolution_y=200; f0,f1=act.frame_range
    for top in (0,1):
        c=bpy.data.objects.new('c',bpy.data.cameras.new('c')); c.data.type='ORTHO'; c.data.ortho_scale=2.6; sc.collection.objects.link(c)
        c.location=(0,0,6) if top else (4,-4,1); c.rotation_euler=(0,0,0) if top else (math.radians(90),0,math.radians(45)); sc.camera=c
        for k in range(6):
            sc.frame_set(int(f0+(f1-f0)*k/6)); sc.render.filepath=f'/tmp/v_{len(fs)}.png'; bpy.ops.render.render(write_still=True); fs.append(sc.render.filepath)
W=Image.new('RGB',(1200,800)); [W.paste(Image.open(f).convert('RGB'),(i%6*200,i//6*200)) for i,f in enumerate(fs)]; W.save('/tmp/ver.png'); print('ok')
