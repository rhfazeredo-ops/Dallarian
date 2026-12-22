import sys,json,time
from heroi3d import *
quem,ELV=sys.argv[1],int(sys.argv[2]); sc=zera(); tmp=f'/tmp/r_{quem}_{ELV}.png'
if quem=='heroi':
    rig,gi=dallarian(sc); PX,L,ALV=160,5,.9; AN=[('2H_Melee_Idle',[0,6,13,19]),('Running_A',[i*19.2/8 for i in range(8)]),('2H_Melee_Attack_Chop',[4,11,16,18.5,20,22,27,35])]
else:
    bpy.ops.import_scene.gltf(filepath='/tmp/rep/KayKit-Character-Pack-Skeletons-1.0/addons/kaykit_character_pack_skeletons/Characters/gltf/Skeleton_Warrior.glb'); rig=[o for o in bpy.data.objects if o.type=='ARMATURE'][0]; print([o.name for o in bpy.data.objects])
    for o in list(bpy.data.objects):
        if o.name.startswith('Icosphere'): bpy.data.objects.remove(o)
    rig.data.pose_position='REST'; bpy.context.view_layer.update(); M={'l':mat('l',(170,180,190)),'c':mat('c',(120,70,40))}
    for z,dim,m in ((-.75,(.16,.95,.05),'l'),(-.2,(.42,.1,.12),'c'),(-.02,(.09,.36,.09),'c')): osso(rig,caixa(M,(-.88,z,1.05),dim,m),'handslot.r')
    rig.data.pose_position='POSE'; gi=bpy.data.objects.new('g',None); sc.collection.objects.link(gi); rig.parent=gi; PX,L,ALV=144,5.25,.9; AN=[('Walking_D_Skeletons' if 'Walking_D_Skeletons' in bpy.data.actions else 'Walking_A',None),('1H_Melee_Attack_Chop',None),('Death_A',None)]; NQ=(6,6,5)
    AN=[(n,[f*bpy.data.actions[n].frame_range[1]/(q if k==0 else q-1) for f in range(q)]) for k,((n,_),q) in enumerate(zip(AN,NQ))]
camera(sc,L,(0,0,ALV),PX,elev=ELV); idm=mat_id(); cels=[]; t=time.time(); teste=len(sys.argv)>3
for d in ([0,1] if teste else range(8)):   # 0=baixo e gira: baixo, baixo-direita, direita, ...
    gi.rotation_euler=(0,0,math.radians(45*d))
    for n,fs in AN:
        anima(rig,n)
        for f in fs: sc.frame_set(int(f),subframe=f%1); cels.append(pixel(sc,PX,idm=idm,tmp=tmp))
nq=sum(len(f) for _,f in AN); cels=paleta(cels); W=Image.new('RGBA',(PX*nq,PX*(len(cels)//nq)))
for i,c in enumerate(cels): W.paste(Image.fromarray(c),(i%nq*PX,i//nq*PX))
W.save(f'{quem}_{ELV}.png'); print('OK',W.size,round(time.time()-t,1),'s')
