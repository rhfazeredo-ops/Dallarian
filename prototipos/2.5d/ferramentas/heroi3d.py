from cena3d import *
K='/tmp/rep/KayKit-Character-Pack-Adventures-1.0/addons/kaykit_character_pack_adventures/Characters/gltf/Knight.glb'
AZUL,OURO,ACO,CAB=(38,82,190),(240,178,52),(176,186,208),(244,196,84)
def monta(sc,custom=True):
    bpy.ops.import_scene.gltf(filepath=K); O=bpy.data.objects; rig=O['Rig']; gi=bpy.data.objects.new('giro',None); sc.collection.objects.link(gi); rig.parent=gi
    for n in ('1H_Sword','1H_Sword_Offhand','Badge_Shield','Knight_Helmet','Rectangle_Shield','Round_Shield','Spike_Shield','Icosphere'): O.remove(O[n])
    if not custom: return rig,gi
    O.remove(O['2H_Sword'])
    M={k:mat(k,c) for k,c in dict(azul=AZUL,ouro=OURO,aco=ACO,cab=CAB,cab2=(206,146,48),couro=(112,66,38),escuro=(92,100,128)).items()}
    return rig,gi,M
def osso(rig,ob,nome):   # prende na pose de descanso, em coordenadas do mundo
    mw=ob.matrix_world.copy(); ob.parent=rig; ob.parent_type='BONE'; ob.parent_bone=nome; b=rig.pose.bones[nome]; ob.matrix_parent_inverse=(rig.matrix_world@b.matrix@Matrix.Translation((0,b.bone.length,0))).inverted(); ob.matrix_world=mw
def anima(rig,nome):
    act=bpy.data.actions[nome]; ad=rig.animation_data or rig.animation_data_create()
    for t in list(ad.nla_tracks): ad.nla_tracks.remove(t)
    ad.action=act
    if act.slots: ad.action_slot=act.slots[0]
    return act.frame_range
def bola(M,nome,loc,esc,m,seg=20,rot=(0,0,0)):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=seg,ring_count=seg//2,location=loc,rotation=rot); o=bpy.context.object; o.scale=esc; o.data.materials.append(M[m]); bpy.ops.object.shade_smooth(); o.name=nome; bpy.context.view_layer.update(); return o
def caixa(M,loc,dim,m,bis=.0):
    bpy.ops.mesh.primitive_cube_add(size=1,location=loc); o=bpy.context.object; o.scale=dim; o.data.materials.append(M[m])
    bpy.ops.object.transform_apply(location=False,rotation=False,scale=True)
    if bis: b=o.modifiers.new('b','BEVEL'); b.width=bis; b.segments=2
    bpy.context.view_layer.update(); return o
def mecha(M,p0,p1,r,m):   # mecha de cabelo: cone de p0 até p1
    p0,p1=Vector(p0),Vector(p1); d=p1-p0; bpy.ops.mesh.primitive_cone_add(vertices=10,radius1=r,radius2=.02,depth=d.length,location=(p0+p1)/2); o=bpy.context.object; o.rotation_mode='QUATERNION'; o.rotation_quaternion=d.to_track_quat('Z','Y'); o.data.materials.append(M[m]); bpy.ops.object.shade_smooth(); bpy.context.view_layer.update(); return o
def dallarian(sc):
    rig,gi,M=monta2(sc); rig.data.pose_position='REST'; bpy.context.view_layer.update()
    im=[i for i in bpy.data.images if 'knight' in i.name.lower()][0]; n=im.size[0]*im.size[1]; a=np.empty(n*4,np.float32); im.pixels.foreach_get(a); a=a.reshape(-1,4); r,g,b=a[:,0],a[:,1],a[:,2]; mx=a[:,:3].max(1); mn=a[:,:3].min(1); s=(mx-mn)/np.maximum(mx,1e-3)
    verm=(r>g*1.9)&(r>b*1.7)&(mx>.35); marrom=(r>g*1.2)&(r>b*1.35)&~verm&(mx<.72)&(s>.3); cinza=(s<.28)&(mx<.93)&(mx>.2); loiro=(mx>.7)&(s>.32)&(s<.75)&(g>r*.74)&(b<g*.82)&~verm
    def pinta(k,c,f): a[k,:3]=np.clip(np.array(c)/255*(f[k][:,None]),0,1)
    pinta(verm,(40,92,214),mx/.85+.05); pinta(marrom,(246,184,56),mx*1.5+.1); pinta(cinza,(176,192,226),mx*1.05+.27); pinta(loiro,(255,208,96),mx*.6+.42); im.pixels.foreach_set(a.ravel()); im.update()
    P=lambda o,b: osso(rig,o,b)
    for sg,l in ((1,'l'),(-1,'r')):   # ombreiras
        P(bola(M,'omb',(sg*.36,0,1.2),(.25,.28,.2),'aco'),'upperarm.'+l); P(bola(M,'omb2',(sg*.4,0,1.14),(.27,.305,.1),'ouro'),'upperarm.'+l); P(bola(M,'gema',(sg*.38,-.08,1.4),(.075,.075,.05),'gema'),'upperarm.'+l)
    # tabardo azul com barra dourada e fivela
    P(caixa(M,(0,-.33,.8),(.36,.09,.62),'ouro',.02),'spine'); P(caixa(M,(0,-.36,.82),(.27,.09,.6),'azul',.02),'spine'); P(bola(M,'leao',(0,-.41,.98),(.1,.05,.11),'ouro'),'spine')
    # cabelo comprido: mechas para trás e topete
    for i in range(9):
        t=(i-4)/4; P(mecha(M,(.42*t,.24-.12*abs(t),1.75),(.56*t,.52-.2*abs(t),1.0+.12*abs(t)),.17,'cab' if i%2 else 'cab2'),'head')
    for i in range(7):
        t=(i-3)/3; P(mecha(M,(.36*t,.02,2.12-.12*abs(t)),(.5*t+.03,.34,2.3-.3*abs(t)),.17,'cab2' if i%2 else 'cab'),'head')
    for t in (-.8,-.35,.2,.7): P(mecha(M,(.36*t,-.18,2.12),(.5*t,-.52,1.86),.15,'cab'),'head')
    # martelo no lugar da espada (mesmo encaixe: cabo no Z local)
    esp=bpy.data.objects['2H_Sword']; mw=esp.matrix_world.copy()
    pecas=[caixa(M,(0,0,.55),(.1,.1,1.9),'couro',.02),caixa(M,(0,0,-.42),(.17,.17,.14),'ouro',.03),caixa(M,(0,0,.98),(.17,.17,.12),'ouro',.03),caixa(M,(0,0,1.44),(.9,.5,.54),'aco',.06),caixa(M,(.34,0,1.44),(.12,.56,.6),'ouro',.03),caixa(M,(-.34,0,1.44),(.12,.56,.6),'ouro',.03),caixa(M,(0,0,1.44),(.12,.58,.36),'ouro',.02),caixa(M,(0,0,1.44),(.36,.58,.12),'ouro',.02),caixa(M,(0,0,1.75),(.2,.2,.14),'ouro',.04)]
    for o in pecas: o.matrix_world=mw@o.matrix_world; bpy.context.view_layer.update(); P(o,'handslot.r')
    bpy.data.objects.remove(esp); rig.data.pose_position='POSE'
    c=rig.pose.bones['head'].constraints.new('LIMIT_SCALE'); c.use_max_x=c.use_max_y=c.use_max_z=True; c.max_x=c.max_y=c.max_z=.8; c.owner_space='LOCAL'
    return rig,gi
def monta2(sc):
    rig,gi=monta(sc,False); M={k:mat(k,c) for k,c in dict(azul=(36,84,204),ouro=(248,184,48),aco=(168,184,220),cab=(255,208,92),cab2=(214,146,42),couro=(116,66,36),gema=(70,190,255)).items()}; return rig,gi,M
