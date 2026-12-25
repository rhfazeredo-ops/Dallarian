"""Paladino 3D feito por código seguindo a arte do dono, sobre o esqueleto da Quaternius (CC0) -> pixel art a 40°, 8 direções."""
import sys,os
from cena3d import *
from pix import *
D='/home/claude/dallarian/biblioteca/animacoes-humanoides/'; PP=30; PX=138; K=1.2
sc=zera(); bpy.data.objects['sol'].data.energy=3.3; bpy.data.objects['sol'].data.color=(1,.92,.78)
bpy.ops.import_scene.gltf(filepath=D+'UAL1.glb'); [bpy.data.objects.remove(o) for o in list(bpy.data.objects) if o.type in('MESH','ARMATURE')]
bpy.ops.import_scene.gltf(filepath=D+'UAL2.glb'); rig=[o for o in bpy.data.objects if o.type=='ARMATURE'][0]; [bpy.data.objects.remove(o) for o in list(bpy.data.objects) if o.name.startswith('Icos')]; man=[o for o in bpy.data.objects if o.name.startswith('Mannequin')][0]
import bmesh
bm=bmesh.new(); bm.from_mesh(man.data); dl=bm.verts.layers.deform.active; gi={g.index for g in man.vertex_groups if any(k in g.name for k in('index','middle','ring','pinky','thumb'))}; bmesh.ops.delete(bm,geom=[v for v in bm.verts if sum(w for i,w in v[dl].items() if i in gi)>.4],context='VERTS'); bm.to_mesh(man.data); bm.free()
AC={}; [AC.setdefault(a.name.split('.')[0],a) for a in bpy.data.actions]
# ombros mais largos e pernas mais afastadas
bpy.context.view_layer.objects.active=rig; bpy.ops.object.mode_set(mode='EDIT')
for b in rig.data.edit_bones:
    for l,sg in (('_l',-1),('_r',1)):
        if b.name.endswith(l):
            braco=any(k in b.name for k in('upperarm','lowerarm','hand','index','middle','ring','pinky','thumb')); dx=.085 if braco else .035 if any(k in b.name for k in('thigh','calf','foot','ball')) else 0
            if dx: b.use_connect=False; b.head.x-=sg*dx; b.tail.x-=sg*dx
bpy.ops.object.mode_set(mode='OBJECT'); rig.data.pose_position='REST'; bpy.context.view_layer.update()
C=dict(aco=(150,158,190),acoc=(196,206,232),malha=(74,72,104),ouro=(236,166,48),ouroc=(255,212,98),azul=(38,84,206),azule=(24,48,140),pele=(248,190,142),cab=(250,200,84),cab2=(230,162,56),barba=(158,96,52),couro=(124,68,42),olho=(36,58,120),preto=(40,28,48),gema=(72,190,255),luz=(255,244,196),sob=(138,84,44))
M={k:mat(k,c) for k,c in C.items()}; CORES=list(C.values()); NM=list(C); BRI=[NM.index('gema'),NM.index('luz'),NM.index('olho')]; man.data.materials.clear(); man.data.materials.append(M['malha'])
def P(o,b,m=None):
    if m: o.data.materials.clear(); o.data.materials.append(M[m])
    bpy.context.view_layer.update(); w=o.matrix_world.copy(); pb=rig.pose.bones[b]; o.parent=rig; o.parent_type='BONE'; o.parent_bone=b; o.matrix_parent_inverse=(rig.matrix_world@pb.matrix@Matrix.Translation((0,pb.bone.length,0))).inverted(); o.matrix_world=w; return o
def es(l,e,r=(0,0,0),n=24):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=n,ring_count=n//2,location=l,rotation=r); o=bpy.context.object; o.scale=e; bpy.ops.object.shade_smooth(); return o
def cx(l,d,r=(0,0,0),b=.012):
    bpy.ops.mesh.primitive_cube_add(size=1,location=l); o=bpy.context.object; o.scale=d; bpy.ops.object.transform_apply(location=False,rotation=False,scale=True); q=o.modifiers.new('b','BEVEL'); q.width=b; q.segments=2; o.rotation_euler=r; return o
def co(a,b,r0,r1,n=14,liso=True):
    a,b=Vector(a),Vector(b); d=b-a; bpy.ops.mesh.primitive_cone_add(vertices=n,radius1=r0,radius2=r1,depth=d.length,location=(a+b)/2); o=bpy.context.object; o.rotation_mode='QUATERNION'; o.rotation_quaternion=d.to_track_quat('Z','Y'); liso and bpy.ops.object.shade_smooth(); return o
def to(l,R,r,e=(1,1,1),rot=(0,0,0)):
    bpy.ops.mesh.primitive_torus_add(location=l,major_radius=R,minor_radius=r,major_segments=28,minor_segments=8,rotation=rot); o=bpy.context.object; o.scale=e; bpy.ops.object.shade_smooth(); return o
def los(l,s,esp=.03,r=(0,0,0),m='ouro',b=None):   # losango com pirâmide
    bpy.ops.mesh.primitive_cone_add(vertices=4,radius1=s,radius2=0,depth=esp,location=l,rotation=(-math.pi/2+r[0],r[1],r[2])); return P(bpy.context.object,b,m)
def mecha(pts,r,m):
    cu=bpy.data.curves.new('m','CURVE'); cu.dimensions='3D'; cu.bevel_depth=1; cu.bevel_resolution=2; s=cu.splines.new('BEZIER'); s.bezier_points.add(len(pts)-1)
    for i,p in enumerate(pts): q=s.bezier_points[i]; q.co=p; q.handle_left_type=q.handle_right_type='AUTO'; q.radius=r*(1 if i<len(pts)-1 else .12)*(1.12 if i==1 else 1)
    o=bpy.data.objects.new('mecha',cu); sc.collection.objects.link(o); bpy.ops.object.select_all(action='DESELECT'); o.select_set(True); bpy.context.view_layer.objects.active=o; bpy.ops.object.convert(target='MESH'); return P(bpy.context.object,'Head',m)
# tronco: malha > aço > ouro > azul (elipsoides encaixados)
P(es((0,-.01,1.33),(.285,.185,.235)),'spine_03','aco'); P(es((0,.012,1.32),(.2,.197,.225)),'spine_03','ouro'); P(es((0,.026,1.315),(.166,.205,.225)),'spine_03','azul')
P(es((0,0,1.12),(.215,.165,.17)),'spine_01','malha'); P(es((0,.02,1.13),(.13,.17,.19)),'spine_01','azul')
P(to((0,-.01,1.5),.11,.032,(1.15,1.05,.9)),'spine_03','azule'); P(to((0,.01,1.475),.15,.022,(1.15,1.05,.9)),'spine_03','ouro')
LE=[]
def le(o,m): o.data.materials.append(M[m]); LE.append(o)
le(es((0,.228,1.355),(.064,.03,.075)),'ouroc')
for i in range(11): a=math.tau*i/11+math.pi/2; le(co((math.cos(a)*.045,.216,1.36+math.sin(a)*.05),(math.cos(a)*.11,.205,1.36+math.sin(a)*(.11 if math.sin(a)>-.5 else .165)),.034,.004,8),'ouro')
for q in (-1,1): le(cx((q*.026,.257,1.375),(.024,.012,.013)),'preto')
le(cx((0,.262,1.335),(.026,.012,.022)),'couro')
c=co((0,0,.985),(0,0,1.065),.2,.2,24); c.scale=(1.1,.9,1); P(c,'pelvis','couro'); los((0,.195,1.025),.088,.05,m='ouro',b='pelvis'); los((0,.215,1.025),.05,.04,m='ouroc',b='pelvis')
for sg in (-1,1):
    for x,y,rz in ((.12,.135,-.35),(.215,.0,-1.45),(.13,-.14,-2.7)): P(cx((sg*x,y,.9),(.17,.035,.2),(.16,0,sg*rz)),'pelvis','aco'); P(cx((sg*x*1.03,y*1.05,.805),(.18,.045,.035),(.16,0,sg*rz)),'pelvis','ouro')
# saiote do tabardo (pivô próprio)
TB=bpy.data.objects.new('tb',None); sc.collection.objects.link(TB); TB.location=(0,.18,.99); bpy.context.view_layer.update()
def T(o,m): o.data.materials.clear(); o.data.materials.append(M[m]); bpy.context.view_layer.update(); w=o.matrix_world.copy(); o.parent=TB; o.matrix_parent_inverse=TB.matrix_world.inverted(); o.matrix_world=w
T(cx((0,.19,.76),(.2,.022,.4)),'ouro'); T(cx((0,.198,.775),(.145,.022,.4)),'azul'); T(co((0,.19,.565),(0,.19,.5),.142,.0,4,False),'ouro'); bpy.context.object.scale=(1,.12,1); T(cx((0,.213,.72),(.026,.012,.2)),'ouroc'); T(cx((0,.213,.755),(.1,.012,.026)),'ouroc')
# ombreiras, braços e pernas
for sg,l in ((-1,'_l'),(1,'_r')):
    cl='clavicle'+l
    P(es((sg*.325,-.055,1.47),(.165,.175,.115),(0,sg*.38,0)),cl,'aco'); P(es((sg*.3,-.055,1.505),(.12,.15,.09),(0,sg*.38,0)),cl,'acoc'); P(to((sg*.36,-.055,1.425),.15,.036,(1.0,1.14,1.2),(0,sg*.42,0)),cl,'ouro'); P(cx((sg*.33,-.055,1.545),(.2,.035,.05),(0,sg*.42,0)),cl,'ouro')
    P(es((sg*.355,-.06,1.375),(.115,.13,.07),(0,sg*.3,0)),cl,'aco'); P(to((sg*.365,-.06,1.33),.108,.018,(1,1.1,1),(0,sg*.36,0)),cl,'ouro')
    P(to((sg*.2,-.03,1.5),.125,.028,(1,1,1.0),(0,math.pi/2-sg*.25,0)),cl,'ouroc'); los((sg*.36,.1,1.5),.075,.04,(.35,0,-sg*.3),'ouro',cl); los((sg*.363,.122,1.508),.05,.04,(.35,0,-sg*.3),'gema',cl); los((sg*.18,.165,1.455),.066,.03,(-.2,0,-sg*.1),'ouro',cl); los((sg*.18,.182,1.455),.042,.03,(-.2,0,-sg*.1),'gema',cl)
    X=lambda x:(sg*(x+.085),-.07,1.44)
    P(co(X(.24),X(.46),.082,.072),'upperarm'+l,'malha'); P(co(X(.34),X(.42),.088,.084),'upperarm'+l,'aco'); P(to(X(.42),.08,.014,(1,1,1),(0,math.pi/2,0)),'upperarm'+l,'ouro')
    P(es(X(.47),(.082,.08,.08)),'lowerarm'+l,'aco'); P(co(X(.5),X(.71),.102,.07),'lowerarm'+l,'acoc'); P(to(X(.52),.094,.024,(1,1,1),(0,math.pi/2,0)),'lowerarm'+l,'ouro'); P(to(X(.7),.068,.022,(1,1,1),(0,math.pi/2,0)),'lowerarm'+l,'ouro')
    P(es(X(.79),(.06,.062,.056)),'hand'+l,'pele'); P(es((sg*(.785+.085),-.07,1.465),(.062,.06,.04)),'hand'+l,'aco')
    x=sg*.125
    P(co((x,0,.94),(x,0,.56),.12,.092),'thigh'+l,'malha'); P(es((x,.0,.53),(.092,.09,.09)),'calf'+l,'malha')
    los((x,.095,.545),.115,.05,m='ouro',b='calf'+l); los((x,.115,.545),.08,.06,m='acoc',b='calf'+l)
    P(co((x,-.012,.5),(x,-.035,.14),.098,.074),'calf'+l,'aco'); P(co((x,.05,.48),(x,.02,.16),.05,.036,4,False),'calf'+l,'acoc'); P(to((x,-.01,.48),.092,.02),'calf'+l,'ouro'); P(to((x,-.03,.14),.082,.03,(1,1.1,1)),'calf'+l,'ouro')
    P(es((x,.03,.055),(.078,.125,.062)),'foot'+l,'aco'); P(es((x,.115,.05),(.076,.095,.052)),'ball'+l,'acoc')
# cabeça
H='Head'; HZ=.05; HK=1.14; LEOES=1; PIV=Vector((0,.01,1.6)); RS=[]; HA=[]
def ajeita(o): o.location=PIV+(Vector(o.location)-PIV)*HK+Vector((0,0,HZ)); o.scale=[v*HK for v in o.scale]
def c_(o,m): ajeita(o); o.data.materials.append(M[m]); RS.append(o); return o
def une(L,b):
    for o in L: bpy.ops.object.select_all(action='DESELECT'); o.select_set(True); bpy.context.view_layer.objects.active=o; bpy.ops.object.convert(target='MESH')
    bpy.ops.object.select_all(action='DESELECT'); [o.select_set(True) for o in L]; bpy.context.view_layer.objects.active=L[0]; bpy.ops.object.join(); return P(bpy.context.object,b)
P(co((0,0,1.47),(0,.01,1.68),.082,.074),'neck_01','pele')
c_(es((0,.02,1.715),(.098,.106,.118)),'pele'); c_(cx((0,.045,1.632),(.165,.14,.105),b=.035),'pele'); c_(cx((0,.075,1.592),(.12,.095,.055),b=.02),'pele')   # crânio, maxilar largo, queixo
c_(co((0,.115,1.715),(0,.152,1.678),.014,.022,6),'pele')
for q in (-1,1):
    c_(es((q*.102,.0,1.695),(.018,.026,.034)),'pele'); c_(cx((q*.042,.12,1.708),(.03,.024,.036),b=.004),'olho'); c_(cx((q*.046,.122,1.744),(.07,.026,.024),(0,q*.3,0),.004),'sob')
c_(cx((0,.118,1.588),(.075,.03,.046),b=.01),'barba'); c_(cx((0,.124,1.633),(.06,.02,.012),b=.003),'sob')
def me(pts,r,m,pt=.05):   # mecha grossa que afina numa ponta
    cu=bpy.data.curves.new('m','CURVE'); cu.dimensions='3D'; cu.bevel_depth=1; cu.bevel_resolution=1; s_=cu.splines.new('BEZIER'); s_.bezier_points.add(len(pts)-1); n=len(pts)-1
    for i,p in enumerate(pts): q=s_.bezier_points[i]; q.co=PIV+(Vector(p)-PIV)*HK+Vector((0,0,HZ)); q.handle_left_type=q.handle_right_type='AUTO'; q.radius=r*HK*[.75,1.15,1,.8][min(3,i)]*(1 if i<n else pt)
    o=bpy.data.objects.new('m',cu); sc.collection.objects.link(o); o.data.materials.append(M[m]); HA.append(o)
o=es((0,-.03,1.765),(.108,.108,.098)); ajeita(o); o.data.materials.append(M['cab']); HA.append(o)
me([(.02,.085,1.79),(-.02,.06,1.86),(-.06,-.02,1.872),(-.1,-.12,1.8)],.05,'cab'); me([(.03,.085,1.79),(.06,.05,1.852),(.09,-.03,1.85),(.12,-.12,1.78)],.046,'cab2')   # penteado para trás
me([(-.03,.085,1.79),(-.085,.055,1.835),(-.125,-.01,1.8),(-.15,-.07,1.72)],.042,'cab'); me([(.0,.02,1.86),(.01,-.06,1.868),(.02,-.14,1.8),(.02,-.2,1.72)],.05,'cab')
for q in (-1,1):   # laterais em camadas, com pontas viradas para fora
    me([(q*.09,.03,1.8),(q*.128,-.01,1.74),(q*.135,-.03,1.65),(q*.18,.0,1.575)],.042,'cab'); me([(q*.09,-.02,1.79),(q*.135,-.055,1.7),(q*.14,-.08,1.6),(q*.2,-.08,1.52)],.046,'cab2'); me([(q*.07,-.07,1.79),(q*.115,-.12,1.69),(q*.12,-.15,1.58),(q*.16,-.2,1.49)],.05,'cab')
me([(0,-.1,1.82),(0,-.155,1.71),(-.01,-.175,1.6),(.02,-.22,1.47)],.056,'cab2'); me([(-.04,-.1,1.8),(-.055,-.15,1.69),(-.06,-.17,1.58),(-.07,-.23,1.5)],.05,'cab'); me([(.05,-.1,1.8),(.06,-.15,1.69),(.065,-.17,1.57),(.09,-.22,1.49)],.05,'cab')
une(RS,H); une(LE,'spine_03'); une(HA,H)
# capa
NX,NY=22,20; me=bpy.data.meshes.new('capa'); me.from_pydata([(0,0,0)]*((NX+1)*(NY+1)),[],[(j*(NX+1)+i,j*(NX+1)+i+1,(j+1)*(NX+1)+i+1,(j+1)*(NX+1)+i) for j in range(NY) for i in range(NX)]); CP=bpy.data.objects.new('capa',me); sc.collection.objects.link(CP); [me.materials.append(M[k]) for k in('azul','ouro')]
for f in me.polygons: f.material_index=1 if f.index//NX>=NY-2 else 0; f.use_smooth=True
so=CP.modifiers.new('s','SOLIDIFY'); so.thickness=.02
def capa(sw,on):
    for j in range(NY+1):
        t=j/NY
        for i in range(NX+1):
            u=i/NX*2-1; w=.25+.17*t**.8; me.vertices[j*(NX+1)+i].co=(u*w,-.205-.03*math.sin(min(1,t*2.6)*math.pi)-(.04+sw)*t**1.3+.13*u*u*(1-t*.5)-.05*t**.6*math.sin(u*10+on)-.018*math.sin(u*21),.03-1.2*t*math.cos(min(1.2,sw*.75))+.025*t*math.sin(on+u*4))
    me.update()
CPV=bpy.data.objects.new('cpv',None); sc.collection.objects.link(CPV); CP.parent=CPV
# martelo
G=bpy.data.objects.new('g',None); sc.collection.objects.link(G)
def Q(o,m): o.data.materials.clear(); o.data.materials.append(M[m]); bpy.context.view_layer.update(); w=o.matrix_world.copy(); o.parent=G; o.matrix_world=w
Q(co((0,0,-.28),(0,0,.66),.03,.03,10),'couro'); Q(es((0,0,-.31),(.045,.045,.05)),'ouro'); Q(co((0,0,.5),(0,0,.66),.045,.06,10),'ouro'); Q(co((0,0,.93),(0,0,1.0),.06,.02,10),'ouro')
Q(cx((0,0,.8),(.46,.27,.29),b=.04),'aco')
for s in (-1,1): Q(cx((s*.15,0,.8),(.055,.295,.315),b=.012),'ouro')
for y in (-1,1): Q(cx((0,y*.14,.8),(.05,.02,.22),b=.006),'ouroc'); Q(cx((0,y*.14,.8),(.17,.02,.05),b=.006),'ouroc')
RT=bpy.data.meshes.new('rt'); RO=bpy.data.objects.new('rt',RT); sc.collection.objects.link(RO); RT.materials.append(M['luz'])
rig.data.pose_position='POSE'; ad=rig.animation_data; [ad.nla_tracks.remove(t) for t in list(ad.nla_tracks)]
R0=bpy.data.objects.new('raiz',None); sc.collection.objects.link(R0)
for o in (rig,TB,CPV,G,RO): o.parent=R0
R0.scale=(K,)*3; pb=rig.pose.bones; up=lambda:bpy.context.view_layer.update()
def base(nome,f):
    a=AC[nome]; ad.action=a; ad.action_slot=a.slots[0]; f0,f1=a.frame_range; x=f0+(f1-f0)*f; sc.frame_set(int(x),subframe=x%1); B={b.name:b.matrix_basis.copy() for b in pb}; ad.action=None
    for b in pb: b.matrix_basis=B[b.name]
    up()
RM=Matrix.Rotation(math.pi,4,'Z'); RI=RM.inverted()
def ler(n): return RM@pb[n].matrix
def delta(n): return RM@pb[n].matrix@pb[n].bone.matrix_local.inverted()@RI
def gira_osso(b,eixo,ang): m=RM@b.matrix; h=m.translation.copy(); b.matrix=RI@Matrix.Translation(h)@Matrix.Rotation(ang,4,eixo)@Matrix.Translation(-h)@m; up()
def aponta(b,alvo): m=RM@b.matrix; h=m.translation.copy(); y=(m.to_3x3()@Vector((0,1,0))).normalized(); q=y.rotation_difference((alvo-h).normalized()); b.matrix=RI@Matrix.Translation(h)@q.to_matrix().to_4x4()@Matrix.Translation(-h)@m; up()
DBG=[]
def braco(l,alvo,polo,nomes=('upperarm','lowerarm')):
    a,b=pb[nomes[0]+l],pb[nomes[1]+l]; S=(RM@a.matrix).translation.copy(); L1=(b.bone.head_local-a.bone.head_local).length; L2={'upperarm':.32,'thigh':.43}[nomes[0]]; d=alvo-S; D=min(d.length,L1+L2-.004); d.normalize(); p=Vector(polo)-S; p=(p-d*p.dot(d)).normalized(); c=(L1*L1+D*D-L2*L2)/(2*L1*D); c=max(-1,min(1,c)); E=S+d*(L1*c)+p*(L1*math.sqrt(1-c*c)); aponta(a,E); aponta(b,S+d*D); m=RM@b.matrix; DBG.append((nomes[0]+l,round((m@Vector((0,L2,0))-alvo).length,3),round((m.translation-E).length,3),round((alvo-S).length,2)))
def martelo(pos,dr,giro=0): q=Vector(dr).to_track_quat('Z','Y'); G.rotation_mode='QUATERNION'; G.location=pos; G.rotation_quaternion=q@Matrix.Rotation(giro,3,'Z').to_quaternion(); up()
def acessorios(sw,on,frente=0):
    d=delta('spine_03'); h=d@Vector((0,0,1.47)); f=d.to_3x3()@Vector((0,1,0)); CPV.location=h; CPV.rotation_euler=(max(-.5,min(.5,math.asin(max(-1,min(1,f.z)))*.45)),0,math.atan2(-f.x,f.y)); capa(sw,on)
    p=ler('pelvis').translation; m=max((ler('calf'+l).translation-ler('thigh'+l).translation).y for l in('_l','_r')); e=delta('pelvis').to_3x3()@Vector((0,1,0)); yw=math.atan2(-e.x,e.y); TB.rotation_mode='ZYX' if 0 else 'XYZ'; TB.rotation_euler=(math.asin(max(-.1,min(.92,m/.42)))*.9,0,yw); TB.location=(p.x-math.sin(yw)*.2,p.y+.03+math.cos(yw)*.2,p.z+.065); up()
def olha(g=12): gira_osso(pb['neck_01'],'X',math.radians(g))
def na_frente(on=0,f=0):
    m=delta('spine_03'); v=m.to_3x3()@Vector((0,1,0)); Y=Matrix.Rotation(math.atan2(-v.x,v.y),3,'Z'); c=m@Vector((0,0,1.2)); b=math.sin(f*math.tau*2)*.025 if on else 0
    pos=c+Y@(Vector((-.02,.4,-.12+b)) if on else Vector((.0,.36,-.16))); dr=(Y@(Vector((-.74,.1,.62)) if on else Vector((-.66,.14,.72)))).normalized(); martelo(pos,dr,.2); braco('_r',pos-dr*.17,c+Y@Vector((.9,-.35,-.5))); braco('_l',pos+dr*.17,c+Y@Vector((-.9,-.3,-.5)))
PO=[((.12,.36,1.12),(-.25,.35,.9),4,-8,0,.0),((.24,.12,1.52),(.3,-.35,.88),-6,-24,0,-.03),((.14,.0,1.86),(.12,-.9,.38),-15,-14,.02,-.07),((.12,-.03,1.86),(.08,-.98,.12),-18,-10,.02,-.08),((.04,.44,1.56),(0,.72,.69),16,6,-.05,.08),((.0,.56,.86),(0,.84,-.54),38,10,-.16,.16),((.0,.55,.85),(0,.84,-.54),36,8,-.16,.15),((.08,.42,1.0),(0,.72,.4),14,0,-.06,.05)]
LD=[((.04,.36,1.12),(-.35,.4,.8),4,-12,0,0),((.3,.2,1.2),(.72,-.3,.55),0,-38,-.03,-.04),((.34,.04,1.2),(.62,-.76,.22),-2,-62,-.05,-.08),((.33,.0,1.2),(.5,-.86,.16),-3,-68,-.06,-.09),((.26,.36,1.08),(.96,.28,-.06),10,-20,-.1,.1),((.02,.5,1.02),(.1,.99,-.1),16,22,-.13,.17),((-.28,.34,1.04),(-.9,.42,-.02),12,56,-.11,.16),((-.32,.14,1.12),(-.9,-.36,.24),6,64,-.06,.08)]
def ataque(i,PO=None):
    PO=PO or globals()['PO']
    base('A_TPose',0); FE={l:Matrix.Translation((sx*.1,sy,.0))@ler('foot'+l) for l,sx,sy in(('_l',-1,.3),('_r',1,-.24))}; pos,dr,lean,tw,dz,dy=PO[i]; m=ler('pelvis'); pb['pelvis'].matrix=RI@Matrix.Translation((0,dy,dz-.09))@m; up()
    for b,k in (('pelvis',.25),('spine_01',.3),('spine_02',.25),('spine_03',.2)): gira_osso(pb[b],'X',math.radians(-lean*k)); gira_osso(pb[b],'Z',math.radians(tw*k))
    gira_osso(pb['neck_01'],'Z',math.radians(-tw*.55)); gira_osso(pb['neck_01'],'X',math.radians(lean*.5+10))
    for l,s in (('_l',-1),('_r',1)): f=FE[l]; braco(l,f.translation,(f.translation.x+s*.05,3,.6),('thigh','calf')); pb['foot'+l].matrix=RI@f; up()
    martelo(pos,dr); d=Vector(dr).normalized(); braco('_r',Vector(pos)-d*.12,(.9,-.5,.6)); braco('_l',Vector(pos)+d*.14,(-.9,-.3,.6))
def rastro(i,lado=False):
    V=[];F=[]
    if lado and i in (4,5,6):
        a0,a1={4:(150,68),5:(118,4),6:(52,-66)}[i]; N=26
        for k in range(N+1): u=k/N; a=math.radians(a0+(a1-a0)*u); r=1.2; V+=[(math.sin(a)*r,math.cos(a)*r+.12,1.04),(math.sin(a)*(r-.42*u),math.cos(a)*(r-.42*u)+.12,1.04)]
        F=[(2*k,2*k+2,2*k+3,2*k+1) for k in range(N)]; i=-1
    if i in(4,5):
        A,B=(3,4) if i==4 else (4,5); N=22
        for k in range(N+1):
            u=(k/N)*(.75)+.25; p=Vector(PO[A][0]).lerp(Vector(PO[B][0]),u); a0=math.atan2(PO[A][1][2],PO[A][1][1]); a1=math.atan2(PO[B][1][2],PO[B][1][1]); a=a0+(a1-a0)*u; d=Vector((0,math.cos(a),math.sin(a))); w=.36*(k/N); V+=[p+d*.98,p+d*(.98-w)]
        F=[(2*k,2*k+2,2*k+3,2*k+1) for k in range(N)]
    RT.clear_geometry(); RT.from_pydata([tuple(v) for v in V],[],F); RT.update()
Q_=[('p',i) for i in range(4)]+[('c',i) for i in range(8)]+[('a',i) for i in range(8)]+[('s',i) for i in range(8)]
def firma(k=.78):   # corrida: o tronco balança só um pouco, senão ele mostra as costas correndo de lado
    vi=lambda: (lambda f: math.atan2(-f.x,f.y))(delta('spine_03').to_3x3()@Vector((0,1,0))); m=ler('pelvis'); pb['pelvis'].matrix=RI@Matrix.Translation((-m.translation.x,0,(.875-m.translation.z)*.45))@m; up()   # quadril no meio e pulo menor
    alvo=vi()*(1-k)*.8
    for _ in range(4):   # peito quase de frente e cabeça sempre em cima do quadril: sem a segunda parte o herói se joga para os lados
        y=vi()-alvo
        for b in ('spine_01','spine_02'): gira_osso(pb[b],'Z',-y/2)
        h=ler('Head').translation; o=ler('spine_01').translation; gira_osso(pb['spine_01'],'Y',-math.atan2(h.x,h.z-o.z))
    for l,q in(('_l',1),('_r',-1)): gira_osso(pb['thigh'+l],'Y',-q*.065)   # o pé pisa mais perto da linha do meio, como em corrida de verdade
    for _ in range(4):   # o rosto olha para onde corre e a cabeça fica de pé: sem isso ela tomba 11 graus para cada lado e o topo balança
        f=delta(H).to_3x3()@Vector((0,1,0)); gira_osso(pb['neck_01'],'Z',-math.atan2(-f.x,f.y)*.9)
        r=delta(H).to_3x3()@Vector((1,0,0)); gira_osso(pb['neck_01'],'Y',math.atan2(r.z,math.hypot(r.x,r.y))*.9)
        z=delta(H).to_3x3()@Vector((0,0,1)); h=ler('Head').translation; o=ler('spine_01').translation; gira_osso(pb['spine_01'],'Y',-math.atan2(h.x+z.x*.15,h.z+.15-o.z))
def faz(t,i):
    if t=='p': base('Idle_Loop',i/4); olha(); na_frente(); acessorios(.02+.02*math.sin(i*1.57),i*1.57); rastro(-1)
    if t=='c': base('Sprint_Loop',i/8); firma(); olha(16); na_frente(1,i/8); acessorios(.42+.07*math.sin(i*1.57),i*1.57); rastro(-1)
    if t=='a': ataque(i,LD); acessorios([.05,.1,.12,.12,.4,.5,.42,.2][i],i); rastro(i,True)
    if t=='s': ataque(i); acessorios([.05,.0,-.02,-.02,.35,.6,.45,.2][i],i); rastro(i)
if __name__=='__main__':
    camera(sc,PX/PP,(0,0,.95),PX,ss=4,elev=40); idm=mat_id(); teste='t' in sys.argv; cels=[]; dirs=[0] if teste else range(8)
    so_c='c' in sys.argv[1:]
    if so_c: lista=[(d,('c',i)) for d in range(8) for i in range(8)]
    elif teste: lista=[(d,q) for d,q in ((0,('p',0)),(1,('p',0)),(6,('p',0)),(4,('p',0)),(7,('c',1)),(2,('c',3)),(0,('c',5)),(3,('c',5)),(1,('a',2)),(1,('a',4)),(1,('a',5)),(1,('a',6)),(0,('a',5)),(6,('a',5)),(3,('a',6)),(1,('s',5)))]
    else: lista=[(d,q) for d in dirs for q in Q_]
    for d,(t,i) in lista: faz(t,i); R0.rotation_euler=(0,0,math.pi+math.radians(45*d)); up(); cels.append(leve(sc,PX,CORES,BRI,idm=idm,tmp='/tmp/pa.png'))
    if teste:
        W=Image.new('RGBA',(2208,2208),(96,130,72,255)); [W.alpha_composite(Image.fromarray(c).resize((552,552),0),(k%4*552,k//4*552)) for k,c in enumerate(cels)]; W.save('/tmp/pa_t.png')
    elif so_c:
        W=Image.open('paladino.png').convert('RGBA'); [W.paste(Image.fromarray(c),((k%8+4)*PX,k//8*2*PX)) for k,c in enumerate(cels)]; W.save('paladino.png')
    else: n=len(Q_); W=Image.new('RGBA',(PX*14,PX*16)); [W.paste(Image.fromarray(c),(i%n%14*PX,(i//n*2+i%n//14)*PX)) for i,c in enumerate(cels)]; W.save('paladino.png')
    print('OK',len(cels))
