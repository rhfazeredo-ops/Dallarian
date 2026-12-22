"""Paladino 3D feito por código seguindo a arte do dono, sobre o esqueleto da Quaternius (CC0) -> pixel art a 40°, 8 direções."""
import sys,os
from cena3d import *
D='/home/claude/dallarian/biblioteca/animacoes-humanoides/'; PP=60; PX=256; K=1.2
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
C=dict(aco=(152,148,178),acoc=(196,192,216),malha=(78,72,98),ouro=(240,170,44),ouroc=(255,206,88),azul=(26,62,186),azule=(14,34,116),pele=(238,164,110),cab=(248,192,66),cab2=(226,160,48),barba=(150,92,44),couro=(112,56,30),olho=(40,110,230),preto=(24,18,34),branco=(250,250,255))
M={k:mat(k,c) for k,c in C.items()}; M['pele']=mat('pele',(250,186,132),.22); M['gema']=mat('gema',(50,150,255),.7); M['luz']=mat('luz',(255,226,130),1.4); man.data.materials.clear(); man.data.materials.append(M['malha'])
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
H='Head'; HZ=.055; LEOES=1
RS=[]
def c_(o,m): o.location.z+=HZ; o.data.materials.append(M[m]); RS.append(o); return o
def une(L,b):
    for o in L:
        bpy.ops.object.select_all(action='DESELECT'); o.select_set(True); bpy.context.view_layer.objects.active=o; bpy.ops.object.convert(target='MESH')
    bpy.ops.object.select_all(action='DESELECT'); [o.select_set(True) for o in L]; bpy.context.view_layer.objects.active=L[0]; bpy.ops.object.join(); return P(bpy.context.object,b)
P(co((0,0,1.47),(0,.01,1.68),.078,.07),'neck_01','pele'); c_(es((0,.025,1.7),(.098,.108,.122)),'pele'); c_(cx((0,.055,1.622),(.138,.125,.09),b=.035),'pele'); c_(co((0,.12,1.71),(0,.158,1.672),.014,.022,6),'pele')
for q in (-1,1):
    c_(es((q*.1,.005,1.69),(.018,.026,.036)),'pele'); c_(cx((q*.04,.121,1.71),(.046,.022,.026),b=.004),'branco'); c_(cx((q*.038,.13,1.708),(.024,.016,.027),b=.003),'olho'); c_(cx((q*.043,.126,1.742),(.062,.024,.017),(0,q*.24,0),.004),'couro')
c_(cx((0,.115,1.588),(.07,.034,.05),b=.012),'barba'); c_(cx((0,.12,1.632),(.056,.012,.009),b=.002),'couro')
HA={'cab':[],'cab2':[]}
def me(pts,r,m): o=mecha([(x,y,z+HZ) for x,y,z in pts],r,m); w=o.matrix_world.copy(); o.parent=None; o.matrix_world=w; HA[m].append(o)
o=es((0,-.03,1.752),(.112,.112,.105)); o.location.z+=HZ; o.data.materials.append(M['cab']); HA['cab'].append(o)
for q in (-1,1):   # laterais: saem da testa, passam por cima da orelha e caem no ombro
    for k in range(4): v=k/3; me([(q*(.03+.05*v),.085-.05*v,1.815-.01*v),(q*(.125+.012*v),.03-.05*v,1.765),(q*(.142+.012*v),-.03-.045*v,1.64),(q*(.165+.02*v),-.035-.05*v,1.5+.02*(k%2))],.04,'cab2' if k==1 else 'cab')
for k in range(9):   # nuca
    t=(k-4)/4; me([(t*.07,-.06,1.835),(t*.115,-.135+.03*abs(t),1.75),(t*.14,-.17+.04*abs(t),1.6),(t*.17,-.2+.05*abs(t),1.44-.03*(k%2))],.042,'cab2' if k%3==1 else 'cab')
for k in range(5): t=(k-2)/2; me([(t*.05+.012,.095-.02*abs(t),1.822),(t*.07+.01,.05,1.868),(t*.09,-.05,1.862),(t*.1,-.13,1.79)],.036,'cab2' if k%2 else 'cab')
une(RS,H); une(LE,'spine_03'); une(HA['cab']+HA['cab2'],H)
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
def no_ombro(on=0):   # martelo apoiado no ombro direito
    m=delta('spine_03'); pos=m@Vector((.27,.27,1.24)); f=m.to_3x3()@Vector((0,1,0)); dr=(Matrix.Rotation(math.atan2(-f.x,f.y),3,'Z')@Vector((.42,-.86,.34 if not on else .1))).normalized(); martelo(pos,dr,.3); braco('_r',pos,m@Vector((.75,-.1,.7)))
PO=[((.12,.36,1.12),(-.25,.35,.9),4,-8,0,.0),((.24,.12,1.52),(.3,-.35,.88),-6,-24,0,-.03),((.14,.0,1.86),(.12,-.9,.38),-15,-14,.02,-.07),((.12,-.03,1.86),(.08,-.98,.12),-18,-10,.02,-.08),((.04,.44,1.56),(0,.72,.69),16,6,-.05,.08),((.0,.56,.86),(0,.84,-.54),38,10,-.16,.16),((.0,.55,.85),(0,.84,-.54),36,8,-.16,.15),((.08,.42,1.0),(0,.72,.4),14,0,-.06,.05)]
def ataque(i):
    base('A_TPose',0); FE={l:Matrix.Translation((sx*.1,sy,.0))@ler('foot'+l) for l,sx,sy in(('_l',-1,.3),('_r',1,-.24))}; pos,dr,lean,tw,dz,dy=PO[i]; m=ler('pelvis'); pb['pelvis'].matrix=RI@Matrix.Translation((0,dy,dz-.09))@m; up()
    for b,k in (('spine_01',.4),('spine_02',.35),('spine_03',.25)): gira_osso(pb[b],'X',math.radians(-lean*k)); gira_osso(pb[b],'Z',math.radians(tw*k))
    gira_osso(pb['neck_01'],'X',math.radians(lean*.5+10))
    for l,s in (('_l',-1),('_r',1)): f=FE[l]; braco(l,f.translation,(f.translation.x+s*.05,3,.6),('thigh','calf')); pb['foot'+l].matrix=RI@f; up()
    martelo(pos,dr); d=Vector(dr).normalized(); braco('_r',Vector(pos)-d*.12,(.9,-.5,.6)); braco('_l',Vector(pos)+d*.14,(-.9,-.3,.6))
def rastro(i):
    V=[];F=[]
    if i in(4,5):
        A,B=(3,4) if i==4 else (4,5); N=22
        for k in range(N+1):
            u=(k/N)*(.75)+.25; p=Vector(PO[A][0]).lerp(Vector(PO[B][0]),u); a0=math.atan2(PO[A][1][2],PO[A][1][1]); a1=math.atan2(PO[B][1][2],PO[B][1][1]); a=a0+(a1-a0)*u; d=Vector((0,math.cos(a),math.sin(a))); w=.36*(k/N); V+=[p+d*.98,p+d*(.98-w)]
        F=[(2*k,2*k+2,2*k+3,2*k+1) for k in range(N)]
    RT.clear_geometry(); RT.from_pydata([tuple(v) for v in V],[],F); RT.update()
Q_=[('p',i) for i in range(4)]+[('c',i) for i in range(8)]+[('a',i) for i in range(8)]
def faz(t,i):
    if t=='p': base('Idle_Loop',i/4); olha(); no_ombro(); acessorios(.02+.02*math.sin(i*1.57),i*1.57); rastro(-1)
    if t=='c': base('Sprint_Loop',i/8); olha(16); no_ombro(1); acessorios(.42+.07*math.sin(i*1.57),i*1.57); rastro(-1)
    if t=='a': ataque(i); acessorios([.05,.0,-.02,-.02,.35,.6,.45,.2][i],i); rastro(i)
if __name__=='__main__':
    camera(sc,PX/PP,(0,0,.95),PX,ss=4,elev=40); idm=mat_id(); teste='t' in sys.argv; cels=[]; dirs=[0] if teste else range(8)
    if teste: lista=[(d,q) for d,q in ((0,('p',0)),(1,('p',0)),(2,('p',0)),(4,('p',0)),(1,('c',1)),(2,('c',3)),(0,('c',5)),(3,('c',5)),(1,('a',1)),(1,('a',3)),(1,('a',4)),(1,('a',5)))]
    else: lista=[(d,q) for d in dirs for q in Q_]
    for d,(t,i) in lista: faz(t,i); R0.rotation_euler=(0,0,math.pi+math.radians(45*d)); up(); cels.append(pixel(sc,PX,idm=idm,tmp='/tmp/pa.png',linha=.5))
    px=np.concatenate([c[c[...,3]>0][:,:3] for c in cels]).astype(int); px=px[::max(1,len(px)//150000)]; pele=px[(px[:,0]>150)&(px[:,2]>70)&(px[:,2]<175)&(px[:,0]-px[:,2]>45)&(px[:,0]-px[:,2]<125)]; vivo=px[(px[:,2]>200)&(px[:,0]<130)]
    am=np.concatenate([px]+[pele]*max(1,int(len(px)*.12/max(1,len(pele))))+[vivo]*max(1,int(len(px)*.03/max(1,len(vivo))))).astype(np.uint8); PL=Image.fromarray(am[:len(am)//256*256].reshape(-1,256,3)).quantize(80,method=Image.Quantize.MEDIANCUT,kmeans=1)
    cels=[contorno(np.dstack([np.array(Image.fromarray(c[...,:3]).quantize(palette=PL,dither=0).convert('RGB')),c[...,3]])) for c in cels]
    if teste:
        W=Image.new('RGBA',(2048,1536),(96,130,72,255)); [W.alpha_composite(Image.fromarray(c).resize((512,512),0),(k%4*512,k//4*512)) for k,c in enumerate(cels)]; W.save('/tmp/pa_t.png')
    else: W=Image.new('RGBA',(PX*10,PX*16)); [W.paste(Image.fromarray(c),(i%20%10*PX,(i//20*2+i%20//10)*PX)) for i,c in enumerate(cels)]; W.save('paladino.png')
    print('OK',len(cels)); teste and print(DBG)
