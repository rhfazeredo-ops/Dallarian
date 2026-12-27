"""Monta um herói 3D (variável HEROI: pal = paladino dourado, pal0 = paladino inicial, kaz0 = Kazhra inicial, kaz = Kazhra elevada, lun0/lun = Lunara, thr0/thr = Thrakar, ela0/ela = Elarion).
Usado por folha.py, sela.py e hab.py com exec(). O paladino dourado é o pala41.py puro; os outros trocam as peças do corpo."""
import os,re
HRN=os.environ.get('HEROI','pal'); BASE18=dict(vaez='vaer',vaed='vaer',fene='fenw',fenp='fen0',fenx='fen0',aui='aus',auk='aus',aub='aus',ignr='igna',ignv='ignc',palr='pal2',palv='pal0',lyas='lya',lyax='lyae',kazl='kaz',brul='bru0',thrl='thr0',sylo='syl0',fenls='fenl',fenlp='fenl',fenlx='fenl',palh='pal2',ignh='igna',auh='aur',bruh='bru',thrh='thrf',kazh='kazc',lyah='lya',vaeh='vaer',elah='ela',fenh='fen0',lunh='lun',sylh='syl0',palx='pal3',lyaz='lya',aum='aus',fenlh='fenl'); HR=BASE18.get(HRN,HRN); HDN=HRN=='paln'; HR='pal0' if HDN else HR; _S=open('pala41.py').read().split("if __name__=='__main__':")[0]
def _troca(s,a,b): assert s.count(a)==1,(a[:60],s.count(a)); return s.replace(a,b)
def _bloco(s,a,b,novo): i,j=s.index(a),s.index(b); return s[:i]+novo+s[j:]
_C0=re.search(r'^C=dict\(.*\)$',_S,re.M).group(0)
if HR=='pal0':
    _S=_troca(_S,_C0,"C=dict(aco=(150,154,168),acoc=(204,208,216),malha=(92,92,108),ouro=(236,170,48),creme=(240,226,196),azul=(44,82,190),azule=(32,56,140),pele=(248,190,142),cab=(250,200,84),cab2=(230,162,56),barba=(158,96,52),couro=(134,82,50),couroe=(88,52,38),calca=(62,58,98),olho=(36,58,120),preto=(40,28,48),luz=(255,244,196),sob=(138,84,44),mad=(168,108,58))"); _S=_troca(_S,"NM.index('gema'),",""); _S=_troca(_S,"man.data.materials.append(M['malha'])","man.data.materials.append(M['couroe'])")
    _S=_bloco(_S,'# tronco','# cabeça','''# tronco: gibão azul acolchoado, tabardo com barra creme e flor-de-lis, lenço, correias
P(es((0,-.012,1.32),(.255,.172,.235)),'spine_03','azule'); P(es((0,.012,1.31),(.185,.182,.235)),'spine_03','creme'); P(es((0,.026,1.31),(.15,.189,.24)),'spine_03','azul')
P(es((0,0,1.12),(.205,.155,.17)),'spine_01','azule'); P(es((0,.016,1.12),(.15,.16,.18)),'spine_01','creme'); P(es((0,.026,1.12),(.118,.162,.19)),'spine_01','azul')
P(to((0,.0,1.485),.115,.045,(1.15,1.1,1)),'spine_03','creme'); P(to((0,.025,1.45),.13,.03,(1.05,1.15,1)),'spine_03','creme'); P(co((0,.15,1.45),(0,.2,1.39),.07,.01,4),'spine_03','creme')
P(co((0,.212,1.3),(0,.208,1.39),.032,.004,6),'spine_03','ouro'); P(co((0,.212,1.3),(0,.214,1.22),.022,.004,6),'spine_03','ouro'); P(cx((0,.216,1.285),(.08,.02,.018),b=.004),'spine_03','ouro')
for q in(-1,1): P(co((q*.02,.212,1.29),(q*.06,.2,1.345),.022,.012,6),'spine_03','ouro')
c=co((0,0,.99),(0,0,1.055),.195,.195,24); c.scale=(1.08,.88,1); P(c,'pelvis','couro'); P(cx((0,.18,1.022),(.09,.03,.07),b=.01),'pelvis','acoc'); P(cx((0,.19,1.022),(.045,.03,.034),b=.004),'pelvis','couroe')
P(cx((-.17,.13,.93),(.12,.09,.13),(0,0,.5),.02),'pelvis','couro'); P(cx((-.18,.15,.965),(.125,.09,.05),(0,0,.5),.015),'pelvis','couroe')
c=co((0,0,.76),(0,0,1.0),.262,.19,24); c.scale=(1.0,.84,1); P(c,'pelvis','azule'); P(to((0,0,.765),.258,.018,(1.0,.84,1)),'pelvis','creme')
TB=bpy.data.objects.new('tb',None); sc.collection.objects.link(TB); TB.location=(0,.18,.99); bpy.context.view_layer.update()
def T(o,m): o.data.materials.clear(); o.data.materials.append(M[m]); bpy.context.view_layer.update(); w=o.matrix_world.copy(); o.parent=TB; o.matrix_parent_inverse=TB.matrix_world.inverted(); o.matrix_world=w
T(cx((0,.2,.8),(.25,.022,.36)),'creme'); T(cx((0,.208,.815),(.19,.022,.36)),'azul')
for q in(-1,1): T(cx((q*.075,.2,.605),(.1,.022,.09)),'creme'); T(cx((q*.07,.208,.625),(.07,.022,.08)),'azul')
for sg,l in ((-1,'_l'),(1,'_r')):
    cl='clavicle'+l; X=lambda x:(sg*(x+.085),-.07,1.44)
    P(es((sg*.315,-.055,1.485),(.12,.135,.088),(0,sg*.38,0)),cl,'aco'); P(es((sg*.3,-.05,1.51),(.086,.105,.07),(0,sg*.38,0)),cl,'acoc'); P(to((sg*.345,-.055,1.445),.112,.015,(1,1.1,1.1),(0,sg*.42,0)),cl,'acoc')
    P(to((sg*.17,-.02,1.42),.15,.022,(.5,1.12,1),(0,math.pi/2-sg*.2,0)),'spine_03','couro'); P(es((sg*.165,.15,1.43),(.018,.018,.018)),'spine_03','ouro')
    P(co(X(.2),X(.36),.09,.09),'upperarm'+l,'azule'); P(to(X(.36),.082,.024,(1,1,1),(0,math.pi/2,0)),'upperarm'+l,'malha'); P(es(X(.43),(.08,.09,.09)),'upperarm'+l,'creme')
    P(es(X(.48),(.075,.084,.084)),'lowerarm'+l,'creme'); P(co(X(.5),X(.58),.062,.056),'lowerarm'+l,'pele'); P(co(X(.55),X(.73),.078,.062),'lowerarm'+l,'couro'); P(to(X(.56),.07,.016,(1,1,1),(0,math.pi/2,0)),'lowerarm'+l,'couroe'); P(to(X(.65),.066,.013,(1,1,1),(0,math.pi/2,0)),'lowerarm'+l,'couroe')
    P(es(X(.79),(.058,.062,.056)),'hand'+l,'couroe'); P(es((sg*(.83+.085),-.055,1.42),(.034,.04,.036)),'hand'+l,'pele')
    x=sg*.125
    P(co((x,0,.94),(x,0,.56),.112,.086),'thigh'+l,'calca'); P(es((x,.0,.53),(.088,.088,.088)),'calf'+l,'calca'); P(co((x,-.005,.5),(x,-.03,.3),.086,.08),'calf'+l,'calca')
    P(es((x,.055,.54),(.07,.055,.08)),'calf'+l,'aco'); P(es((x,.075,.55),(.045,.045,.055)),'calf'+l,'acoc'); P(to((x,.0,.53),.085,.013),'calf'+l,'couroe')
    P(co((x,-.022,.31),(x,-.035,.1),.084,.074),'calf'+l,'couro'); P(co((x,-.02,.36),(x,-.022,.29),.106,.096),'calf'+l,'couro'); P(to((x,-.02,.3),.094,.014),'calf'+l,'couroe')
    P(es((x,.03,.055),(.076,.122,.062)),'foot'+l,'couro'); P(es((x,.115,.05),(.074,.092,.052)),'ball'+l,'couro')
'''); _S=_bloco(_S,"Q(co((0,0,-.28)","RT=bpy.data.meshes","""Q(co((0,0,-.28),(0,0,.66),.029,.029,10),'mad'); Q(co((0,0,-.33),(0,0,-.27),.036,.036,10),'aco'); Q(co((0,0,.54),(0,0,.66),.04,.055,10),'aco')
Q(cx((0,0,.8),(.44,.26,.27),b=.05),'aco')
for s in (-1,1): Q(cx((s*.2,0,.8),(.05,.215,.225),b=.02),'acoc')
for y in (-1,1): Q(cx((0,y*.132,.8),(.03,.012,.15),b=.004),'malha'); Q(cx((0,y*.132,.79),(.1,.012,.028),b=.004),'malha')
CP.hide_render=True
"""); _S=_troca(_S,"une(LE,'spine_03'); ","")
if HR.startswith('kaz'):
    EL=HR=='kaz'
    _S=_troca(_S,_C0,"C=dict(pele=(232,112,38),cabp=(46,40,56),cabb=(74,66,92),olho=(255,206,70),osso=(250,234,200),pelo=(236,212,170),pelo2=(202,164,118),verm=(196,58,42),verms=(142,36,36),ouro=(238,170,70),verde=(30,118,92),couro=(128,78,50),couroe=(84,52,44),luva=(62,52,60),calca=(74,56,62),corda=(190,134,82),gema=(64,214,206),pedra=(104,110,136),pedrac=(150,160,186),preto=(40,28,40),luz=(214,250,255),labio=(168,66,40),malha=(84,52,44))"); _S=_troca(_S,"dx=.085 if braco","dx=.03 if braco"); _S=_troca(_S,"K=1.2\n","K=1.24\n"); _S=_troca(_S,"PX=138; ","PX=138; ")
    _S=_bloco(_S,'# tronco','# capa','''# Kazhra, xamã Gor
OF=.03; Xs=lambda sg:(lambda x,z=0,y=0:(sg*(x+OF),-.07+y,1.44+z)); EL=%s
def curva(pts,rs,m,b):
    cu=bpy.data.curves.new('g','CURVE'); cu.dimensions='3D'; cu.bevel_depth=1; cu.bevel_resolution=2; s=cu.splines.new('BEZIER'); s.bezier_points.add(len(pts)-1)
    for p,r,q in zip(pts,rs,s.bezier_points): q.co=p; q.handle_left_type=q.handle_right_type='AUTO'; q.radius=r
    o=bpy.data.objects.new('g',cu); sc.collection.objects.link(o); bpy.ops.object.select_all(action='DESELECT'); o.select_set(True); bpy.context.view_layer.objects.active=o; bpy.ops.object.convert(target='MESH'); return P(bpy.context.object,b,m)
S3,S1='spine_03','spine_01'
P(es((0,.0,1.42),(.17,.115,.1)),S3,'pele'); P(es((0,-.015,1.31),(.2,.145,.2)),S3,'couroe'); P(es((0,.03,1.29),(.085,.143,.18)),S3,'verde')
for q in(-1,1): P(es((q*.082,.085,1.325),(.088,.082,.082)),S3,'couroe'); P(co((q*.045,.158,1.36),(q*.05,.13,1.18),.012,.012,6),S3,'corda')
P(es((0,-.005,1.12),(.155,.118,.17)),S1,'couroe'); P(es((0,.012,1.12),(.07,.12,.18)),S1,'verde')
P(to((0,.0,1.475),.095,.04,(1.2,1.12,1)),S3,'verm'); P(to((0,.02,1.445),.108,.028,(1.12,1.15,1)),S3,'verms')
P(curva([(0,.155,1.41),(0,.18,1.36),(.012,.17,1.3)],[.02,.018,.002],'osso',S3),S3); [P(es((q*.035,.15,1.42),(.017,.017,.017)),S3,'gema') for q in(-1,1)]
c=co((0,0,.98),(0,0,1.045),.165,.16,20); c.scale=(1.08,.86,1); P(c,'pelvis','couro'); P(to((0,0,1.03),.172,.014,(1.08,.86,1)),'pelvis','corda'); P(to((0,0,.99),.175,.014,(1.08,.86,1)),'pelvis','corda')
P(es((-.185,.1,.9),(.075,.065,.085)),'pelvis','corda'); P(to((-.18,.1,.965),.036,.012),'pelvis','couroe'); [P(co((-.18+d*.02,.1,.97),(-.19+d*.045,.11,1.06),.012,.002,5),'pelvis','verde') for d in(-1,0,1)]
c=co((0,0,.8),(0,0,1.0),.25,.168,20); c.scale=(1,.86,1); P(c,'pelvis','verm'); P(to((0,0,.81),.246,.017,(1,.86,1)),'pelvis','ouro')
c=co((0,-.01,.68),(0,0,.86),.268,.215,20); c.scale=(1,.86,1); P(c,'pelvis','verms'); P(to((0,-.01,.69),.264,.017,(1,.86,1)),'pelvis','ouro')
TB=bpy.data.objects.new('tb',None); sc.collection.objects.link(TB); TB.location=(0,.18,.99); bpy.context.view_layer.update()
def T(o,m): o.data.materials.clear(); o.data.materials.append(M[m]); bpy.context.view_layer.update(); w=o.matrix_world.copy(); o.parent=TB; o.matrix_parent_inverse=TB.matrix_world.inverted(); o.matrix_world=w
T(cx((0,.2,.75),(.17,.022,.48)),'ouro'); T(cx((0,.208,.765),(.125,.022,.46)),'verm'); T(cx((0,.216,.555),(.12,.014,.03)),'ouro')
def lo(l,s,e,m): bpy.ops.mesh.primitive_cone_add(vertices=4,radius1=s,radius2=0,depth=e,location=l,rotation=(-math.pi/2,0,0)); T(bpy.context.object,m)
lo((0,.226,.66),.055,.03,'gema'); lo((0,.238,.66),.028,.03,'verm')
import random; RN=random.Random(4)
for sg,l in ((-1,'_l'),(1,'_r')):
    cl='clavicle'+l; X=Xs(sg); lt=lambda x,R,r,m,b: P(to(X(x),R,r,(1,1,1),(0,math.pi/2,0)),b+l,m)
    P(es((sg*.245,-.055,1.475),(.105,.12,.075),(0,sg*.35,0)),cl,'pelo2')
    for k in range(9):   # ombreira de pele: tufos caindo para fora
        a=-1.5+k*.375; o_=Vector((sg*.23,-.055+math.sin(a)*.05,1.525)); e=Vector((sg*(.3+.06*math.cos(a)),-.055+math.sin(a)*.165,1.40-.02*(k%%2))); P(co(o_,e,.058,.008,7),cl,'pelo' if k%%2 else 'pelo2')
    for k in range(5): a=-1.1+k*.55; P(co((sg*.17,-.055,1.545),(sg*(.27+.03*math.cos(a)),-.055+math.sin(a)*.12,1.5),.05,.008,7),cl,'pelo')
    P(co(X(.2),X(.46),.066,.056),'upperarm'+l,'pele'); P(es(X(.31),(.075,.066,.068)),'upperarm'+l,'pele'); P(es(X(.47),(.056,.056,.056)),'lowerarm'+l,'pele')
    P(co(X(.5),X(.72),.07,.056),'lowerarm'+l,'couro'); [lt(x,.066,.012,'corda','lowerarm') for x in(.53,.6,.67)]
    P(es(X(.78),(.056,.06,.052)),'hand'+l,'luva'); P(cx(X(.82),(.035,.12,.05),b=.01),'hand'+l,'couro')
    n=3 if EL else 2; tm=1.18 if EL else 1
    for k in range(n): y=(k-(n-1)/2)*(.052 if n==3 else .062); P(curva([X(.8,.01,y),X(.8+.13*tm,.012,y*1.15),X(.8+.24*tm,-.03,y*1.2),X(.8+.33*tm,-.1,y*1.2)],[.024,.026,.019,.003],'osso','hand'+l),'hand'+l)
    x=sg*.105
    P(co((x,0,.94),(x,0,.56),.108,.08),'thigh'+l,'calca'); P(es((x,0,.53),(.082,.082,.082)),'calf'+l,'calca'); P(co((x,-.005,.52),(x,-.03,.33),.084,.09),'calf'+l,'calca')
    P(co((x,-.02,.38),(x,-.035,.1),.082,.07),'calf'+l,'couro'); [P(to((x,-.022-.012*k,.36-.075*k),.08-.003*k,.012,(1,1,1),(.25*(-1)**k,0,0)),'calf'+l,'corda') for k in range(4)]
    P(es((x,.03,.052),(.068,.115,.058)),'foot'+l,'couro'); P(es((x,.11,.048),(.066,.085,.048)),'ball'+l,'couroe')
    if EL:   # roupa elevada: pedra com runas, chifres de osso, pele nos joelhos
        P(es((sg*.29,-.055,1.52),(.15,.16,.09),(0,sg*.42,0)),cl,'pedra'); P(es((sg*.265,-.055,1.555),(.1,.115,.065),(0,sg*.42,0)),cl,'pedrac'); P(to((sg*.325,-.055,1.47),.135,.02,(1,1.12,1),(0,sg*.45,0)),cl,'ouro')
        los((sg*.31,.085,1.545),.055,.035,(.5,0,-sg*.3),'gema',cl); los((sg*.36,-.055,1.585),.05,.03,(1.3,0,0),'gema',cl)
        for k in(-1,0,1): P(curva([(sg*.36,-.055+k*.1,1.53),(sg*.45,-.055+k*.13,1.58),(sg*.49,-.055+k*.14,1.68)],[.032,.026,.003],'osso',cl),cl)
        P(co((x,.045,.52),(x,.07,.6),.075,.03,8),'calf'+l,'pedra'); los((x,.1,.535),.05,.04,m='gema',b='calf'+l); [P(co((x+math.cos(a)*.06,-.01+math.sin(a)*.06,.43),(x+math.cos(a)*.125,-.01+math.sin(a)*.125,.34),.04,.006,6),'calf'+l,'pelo' if j%%2 else 'pelo2') for j,a in enumerate([i*math.tau/9 for i in range(9)])]
        lt(.51,.074,.02,'ouro','lowerarm'); los(X(.6,.075),.04,.03,(math.pi/2,0,0),'gema','lowerarm'+l)
        P(curva([(sg*.03,.15,1.3),(sg*.12,.14,1.29),(sg*.18,.05,1.32)],[.016,.018,.005],'osso',S3),S3); P(curva([(sg*.03,.15,1.24),(sg*.1,.14,1.22),(sg*.165,.05,1.24)],[.016,.018,.005],'osso',S3),S3)
if EL: los((0,.17,1.015),.06,.045,m='ouro',b='pelvis'); los((0,.19,1.015),.036,.04,m='gema',b='pelvis')
# cabeça
H='Head'; HZ=.05; HK=1.1; PIV=Vector((0,.01,1.6)); RS=[]
def ajeita(o): o.location=PIV+(Vector(o.location)-PIV)*HK+Vector((0,0,HZ)); o.scale=[v*HK for v in o.scale]
def c_(o,m): ajeita(o); o.data.materials.clear(); o.data.materials.append(M[m]); RS.append(o); return o
P(co((0,0,1.45),(0,.01,1.68),.066,.06),'neck_01','pele')
c_(es((0,.02,1.715),(.096,.102,.115)),'pele'); c_(cx((0,.045,1.635),(.14,.12,.1),b=.04),'pele'); c_(cx((0,.072,1.594),(.085,.08,.05),b=.02),'pele'); c_(co((0,.112,1.71),(0,.143,1.678),.012,.018,6),'pele')
for q in(-1,1):
    c_(co((q*.085,.0,1.695),(q*.21,-.05,1.745),.034,.003,8),'pele'); c_(es((q*.108,.0,1.61),(.012,.012,.016)),'gema')
    c_(cx((q*.043,.112,1.708),(.044,.026,.03),(0,-q*.2,0),.004),'preto'); c_(cx((q*.042,.12,1.707),(.024,.022,.022),b=.003),'olho'); c_(cx((q*.048,.116,1.742),(.07,.024,.02),(0,-q*.32,0),.004),'preto')
    c_(co((q*.034,.122,1.622),(q*.038,.136,1.662),.011,.003,6),'osso')
c_(cx((0,.12,1.628),(.055,.02,.016),b=.004),'labio')
c_(es((0,-.025,1.755),(.108,.112,.1)),'cabp'); c_(es((0,.05,1.8),(.078,.06,.04)),'cabp'); [c_(es((q*.085,.01,1.765),(.03,.06,.055)),'cabp') for q in(-1,1)]; c_(es((0,-.03,1.842),(.05,.07,.025)),'cabb')
c_(co((0,-.085,1.82),(0,-.13,1.86),.06,.052,12),'ouro' if EL else 'corda')
for o in RS: bpy.ops.object.select_all(action='DESELECT'); o.select_set(True); bpy.context.view_layer.objects.active=o; bpy.ops.object.convert(target='MESH')
bpy.ops.object.select_all(action='DESELECT'); [o.select_set(True) for o in RS]; bpy.context.view_layer.objects.active=RS[0]; bpy.ops.object.join(); P(bpy.context.object,H)
# rabo de cavalo: três mechas que balançam
RAB=[]
for m,n in(('cabp',5),('cabb',5),('cabp',5)):
    cu=bpy.data.curves.new('rab','CURVE'); cu.dimensions='3D'; cu.bevel_depth=1; cu.bevel_resolution=3; s=cu.splines.new('BEZIER'); s.bezier_points.add(n-1); [setattr(q,'handle_left_type','AUTO') or setattr(q,'handle_right_type','AUTO') for q in s.bezier_points]
    o=bpy.data.objects.new('rab',cu); sc.collection.objects.link(o); cu.materials.append(M[m]); RAB.append(o)
def rabo(sw,on):
    d=delta(H); a=d@(PIV+(Vector((0,-.12,1.855))-PIV)*HK+Vector((0,0,HZ))); f=d.to_3x3()@Vector((0,1,0)); y=math.atan2(-f.x,f.y); Yw=Matrix.Rotation(y,3,'Z')
    for k,o in enumerate(RAB):
        dx=(k-1)*.05; e=.0 if k!=1 else .03
        v=max(0,1-sw*1.6); L=[(dx*.3,0,0),(dx*.8-.045*v,-.075-e-.1*sw,.012),(dx-.13*v+.02*math.sin(on),-.13-e-.4*sw,-.17+.16*sw),(dx*1.2-.19*v+.05*math.sin(on+.8),-.14-e-.7*sw,-.4+.3*sw),(dx*1.4-.23*v+.09*math.sin(on+1.5),-.1-e-1.0*sw,-.66+.5*sw)]
        for q,p,r in zip(o.data.splines[0].bezier_points,L,(.045,.066,.074,.06,.006)): q.co=a+Yw@Vector(p); q.radius=r
        o.data.update_tag()
'''%EL); _S=_bloco(_S,"Q(co((0,0,-.28)","RT=bpy.data.meshes","CP.hide_render=True\n"); _S=_troca(_S,"for o in (rig,TB,CPV,G,RO): o.parent=R0","for o in (rig,TB,CPV,G,RO,*RAB): o.parent=R0"); _S=_troca(_S,"for k in('azul','ouro')]","for k in('verm','ouro')]")
    _S=_troca(_S,"CPV.location=h;","rabo(sw,on); CPV.location=h;"); _S=_troca(_S,"[NM.index('gema'),NM.index('luz'),NM.index('olho')]","[NM.index('gema'),NM.index('luz'),NM.index('olho')]"); _S=_troca(_S,"man.data.materials.append(M['malha'])","man.data.materials.append(M['malha'])")
    _S+='''
def giro(): m=delta('spine_03'); v=m.to_3x3()@Vector((0,1,0)); return m@Vector((0,0,1.2)),Matrix.Rotation(math.atan2(-v.x,v.y),3,'Z')
def maos(dr,es_,pr=(.9,-.5,-.1),pe=(-.9,-.5,-.1)):   # posição das mãos em volta do peito
    c,Y=giro(); braco('_r',c+Y@Vector(dr),c+Y@Vector(pr)); braco('_l',c+Y@Vector(es_),c+Y@Vector(pe))
def corpo(lean,tw,dz,dy,pes=1,abre=.12,av=.2):
    base('A_TPose',0); FE={l:Matrix.Translation((sx*abre,sy,0))@ler('foot'+l) for l,sx,sy in(('_l',-1,av),('_r',1,-av*.8))}; m=ler('pelvis'); pb['pelvis'].matrix=RI@Matrix.Translation((0,dy,dz))@m; up()
    for b,k in(('spine_01',.35),('spine_02',.35),('spine_03',.3)): gira_osso(pb[b],'X',math.radians(-lean*k)); gira_osso(pb[b],'Z',math.radians(tw*k))
    gira_osso(pb['neck_01'],'X',math.radians(lean*.5+8)); gira_osso(pb['neck_01'],'Z',math.radians(-tw*.6))
    for l,s in(('_l',-1),('_r',1)):
        if pes: f=FE[l]; braco(l,f.translation,(f.translation.x+s*.05,3,.6),('thigh','calf')); pb['foot'+l].matrix=RI@f; up()
GA=[((.42,.1,-.05),(-.34,.3,-.2),4,-12,-.05,0),((.5,-.12,.28),(-.3,.36,-.12),-4,-34,-.06,-.04),((.42,-.3,.46),(-.28,.38,-.1),-8,-46,-.06,-.06),((.42,-.32,.48),(-.28,.38,-.1),-8,-50,-.06,-.07),((.2,.52,.1),(-.46,.0,.1),14,18,-.12,.1),((-.24,.44,-.3),(-.5,-.2,.38),18,42,-.13,.13),((.4,.02,-.28),(-.04,.54,.02),16,-20,-.13,.15),((.44,.0,-.2),(.24,.42,-.3),12,-34,-.09,.1)]
RA=[((.2,.3,-.1),(-.2,.3,-.1),2,0,-.04,0),((.16,.24,.0),(-.16,.24,.0),-6,-8,-.06,-.04),((.14,.2,.04),(-.14,.2,.04),-10,-10,-.07,-.06),((.14,.2,.05),(-.14,.2,.05),-11,-10,-.07,-.07),((.12,.56,.1),(-.12,.56,.1),14,0,-.12,.1),((.13,.57,.12),(-.13,.57,.12),13,0,-.12,.1),((.16,.52,.1),(-.16,.52,.1),10,0,-.1,.08),((.3,.36,-.1),(-.3,.36,-.1),5,0,-.05,.02)]
def ataque(i,mg=False): r,l,ln,tw,dz,dy=(RA if mg else GA)[i]; corpo(ln,tw,dz,dy,av=.26); maos(r,l)
def rastro(i,lado=False):   # três riscos de garra
    V=[];F=[]
    if lado and i in(4,5,6):
        l=ler('hand_r' if i<6 else 'hand_l'); h=l.translation+l.to_3x3()@Vector((0,.26,0)); sg=1 if i<6 else -1; ah=math.degrees(math.atan2(h.x,h.y-.1)); rr=max(.62,math.hypot(h.x,h.y-.1)+.04); a0,a1,z0,z1=ah+sg*(92 if i==4 else 80),ah,h.z+(.5 if i<6 else .34),h.z; N=20
        for t in(-1,0,1):
            for k in range(N+1): u=k/N; a=math.radians(a0+(a1-a0)*u); r=rr; z=z0+(z1-z0)*u+t*.17; w=.045*math.sin(min(1,u*1.15)*math.pi)**.6+.006; V+=[(math.sin(a)*r,math.cos(a)*r+.1,z-w),(math.sin(a)*r,math.cos(a)*r+.1,z+w)]
            b=(t+1)*(N+1)*2; F+=[(b+2*k,b+2*k+2,b+2*k+3,b+2*k+1) for k in range(N)]
    RT.clear_geometry(); RT.from_pydata([tuple(v) for v in V],[],F); RT.update()
def faz(t,i):
    b=math.sin(i*1.57)*.015
    if t=='p': base('Idle_Loop',i/4); olha(10); maos((.38,.2,-.3+b),(-.38,.2,-.3+b)); acessorios(.03+.02*math.sin(i*1.57),i*1.57); rastro(-1)
    if t=='c': base('Sprint_Loop',i/8); firma(); olha(16); acessorios(.42+.08*math.sin(i*1.57),i*1.57); rastro(-1)
    if t=='a': ataque(i); acessorios([.06,.1,.14,.14,.4,.45,.4,.2][i],[0,-.6,-1,-1,1.4,2,-1.5,-.5][i]); rastro(i,True)
    if t=='s': ataque(i,True); acessorios([.05,.02,.0,.0,.45,.4,.25,.12][i],i); rastro(-1)
'''
if HR=='kazr':   # Kazhra, pele do rinoceronte branco: capuz de pelo com chifre, tranças de fita vermelha, duas presas nas mãos
    _k=re.search(r'^C=dict\(.*\)$',_S,re.M).group(0)
    _S=_troca(_S,_k,"C=dict(pele=(240,124,34),cabp=(44,38,50),cabb=(70,62,82),olho=(255,206,70),osso=(244,226,184),pelo=(244,234,216),pelo2=(196,182,172),verm=(190,54,44),verms=(140,92,62),ouro=(206,160,106),verde=(112,70,50),couro=(140,88,56),couroe=(92,60,46),luva=(240,124,34),calca=(96,64,54),corda=(222,198,166),gema=(64,214,206),pedra=(104,104,118),pedrac=(150,152,166),preto=(40,28,40),luz=(214,250,255),labio=(190,84,40),malha=(84,52,44))")
    i=_S.index("c=co((0,0,.8),(0,0,1.0)"); j=_S.index("TB=bpy.data.objects.new('tb'"); _S=_S[:i]+"""c=co((0,0,.82),(0,0,1.0),.24,.166,20); c.scale=(1,.86,1); P(c,'pelvis','couro')
for i_ in range(14):
    a=i_*math.tau/14+.1
    if abs(math.atan2(math.sin(a-math.pi/2),math.cos(a-math.pi/2)))<.3: continue
    P(co((math.cos(a)*.205,math.sin(a)*.175,.87),(math.cos(a)*.275,math.sin(a)*.24,(.58,.66,.62)[i_%3]),.082,.006,5,False),'pelvis',('couro','verm','verms','pelo2')[i_%4])
P(to((0,0,1.02),.178,.034,(1.08,.86,1)),'pelvis','couroe'); [P(cx((math.sin(a)*.2,math.cos(a)*.165,1.02),(.05,.04,.1),(0,0,-a),.01),'pelvis','pedrac') for a in(-1.5,-.85,.85,1.5)]; P(cx((0,.182,1.025),(.115,.045,.12),b=.02),'pelvis','pedra'); P(co((0,.185,.99),(0,.2,.86),.07,.004,4),'pelvis','pedra'); P(cx((0,.197,1.03),(.06,.04,.075),b=.012),'pelvis','pedrac')
"""+_S[j:]
    i=_S.index("T(cx((0,.2,.75)"); j=_S.index("def lo("); _S=_S[:i]+"T(cx((0,.2,.76),(.1,.022,.46)),'couro'); T(co((0,.2,.55),(0,.2,.44),.07,.0,4,False),'couro'); T(cx((.085,.196,.8),(.07,.02,.36)),'verm'); T(cx((-.085,.196,.82),(.07,.02,.32)),'pelo2')\n"+_S[j:]
    _S=_troca(_S,"lo((0,.226,.66),.055,.03,'gema'); lo((0,.238,.66),.028,.03,'verm')","")
    _S=_troca(_S,"'lowerarm'+l,'couro'); [lt(x,.066,.012,'corda','lowerarm') for x in(.53,.6,.67)]","'lowerarm'+l,'corda'); [lt(x,.068-.1*(x-.51),.007,'ouro','lowerarm') for x in(.52,.57,.62,.67,.71)]")
    _S=_troca(_S,"P(cx(X(.82),(.035,.12,.05),b=.01),'hand'+l,'couro')","P(co(X(.82,-.005,-.14),X(.82,-.005,.14),.024,.026,9),'hand'+l,'corda'); P(co(X(.82,-.005,.12),X(.85,-.005,.2),.046,.05,9),'hand'+l,'cabb')")
    _S=_troca(_S,"P(to((0,.0,1.475),.095,.04,(1.2,1.12,1)),S3,'verm'); P(to((0,.02,1.445),.108,.028,(1.12,1.15,1)),S3,'verms')","P(to((0,.0,1.475),.1,.03,(1.2,1.12,1)),S3,'pelo2')"); _S=_troca(_S,"[P(es((q*.035,.15,1.42),(.017,.017,.017)),S3,'gema') for q in(-1,1)]","curva([(.17,.05,1.47),(.08,.165,1.38),(-.05,.165,1.22),(-.15,.09,1.08)],[.026]*4,'verms',S3)")
    i=_S.index("    n=3 if EL else 2;"); j=_S.index("    x=sg*.105"); _S=_S[:i]+"    P(curva([X(.84,-.005,.17),X(.98,-.005,.25),X(1.16,-.01,.21),X(1.32,-.02,.05)],[.05,.05,.038,.003],'osso','hand'+l),'hand'+l); P(to(X(.9,-.005,.215),.05,.011,(1,1,1),(math.pi/2,0,-sg*1.0)),'hand'+l,'couroe')\n"+_S[j:]
    _S=_troca(_S,"P(es((x,.03,.052),(.068,.115,.058)),'foot'+l,'couro'); P(es((x,.11,.048),(.066,.085,.048)),'ball'+l,'couroe')","P(es((x,.03,.055),(.08,.13,.066)),'foot'+l,'pelo2'); P(es((x,.115,.052),(.078,.096,.056)),'ball'+l,'pelo'); [P(co((x+math.cos(a)*.06,-.015+math.sin(a)*.06,.43),(x+math.cos(a)*.13,-.015+math.sin(a)*.13,.32),.045,.006,6),'calf'+l,'pelo' if j_%2 else 'pelo2') for j_,a in enumerate([q_*math.tau/9 for q_ in range(9)])]; [P(co((x+math.cos(a)*.06,-.03+math.sin(a)*.06,.2),(x+math.cos(a)*.11,-.03+math.sin(a)*.11,.12),.04,.006,6),'calf'+l,'pelo2' if j_%2 else 'pelo') for j_,a in enumerate([q_*math.tau/8 for q_ in range(8)])]")
    i=_S.index("c_(es((0,-.025,1.755),(.108,.112,.1)),'cabp')"); j=_S.index("for o in RS:",i); _S=_S[:i]+"""c_(es((0,.03,1.78),(.1,.08,.06)),'cabp'); [c_(es((q*.092,.035,1.74),(.024,.045,.07)),'cabp') for q in(-1,1)]
c_(es((0,-.05,1.79),(.145,.135,.14)),'pelo'); c_(es((0,-.09,1.66),(.14,.09,.14)),'pelo2')
for r_ in range(3):
    for k in range(9): a=-1.75+k*.4375; c_(co((math.sin(a)*(.1+.02*r_),.03-.055*r_,1.77+math.cos(a)*(.075+.015*r_)),(math.sin(a)*(.185+.03*r_),-.05-.075*r_,1.75+math.cos(a)*(.15+.02*r_)-.05),.05,.004,6),'pelo' if (k+r_)%2 else 'pelo2')
for q in(-1,1): c_(co((q*.095,-.03,1.88),(q*.165,-.03,1.985),.05,.006,8),'pelo'); c_(co((q*.1,-.005,1.885),(q*.158,-.005,1.96),.028,.004,6),'verms')
c_(cx((0,.068,1.862),(.19,.085,.08),(.35,0,0),.03),'pedra'); c_(cx((0,.1,1.838),(.12,.05,.05),(.3,0,0),.02),'pedrac'); [c_(es((q*.062,.112,1.868),(.02,.014,.02)),'preto') for q in(-1,1)]; c_(co((0,.07,1.89),(0,.062,2.05),.05,.034,10),'ouro'); c_(co((0,.062,2.05),(0,.03,2.3),.034,.002,10),'osso'); c_(co((0,.07,1.88),(0,.069,1.92),.064,.056,10),'pedra')
"""+_S[j:]
    i=_S.index("# rabo de cavalo"); j=_S.index("# capa",i); _S=_S[:i]+"""# duas tranças na frente com fitas vermelhas
RAB=[]
for q in(-1,1):
    for k in range(9): o=es((0,0,0),(.042,.04,.04) if k<8 else (.034,.032,.062),n=12); o.data.materials.append(M['verm' if k in(2,7) else 'cabp' if k%2 else 'cabb']); RAB.append(o)
def rabo(sw,on):
    d=delta(H); hd=lambda p: d@(PIV+(Vector(p)-PIV)*HK+Vector((0,0,HZ))); ds=delta('spine_03')
    for j,q in enumerate((-1,1)):
        A=hd((q*.1,.05,1.71)); B_=hd((q*.115,.07,1.6)); C_=ds@Vector((q*.13,.185+.05*sw,1.44)); D_=ds@Vector((q*(.12+.02*math.sin(on+q)),.2+.02*math.cos(on)+.03*sw,1.24))
        for k in range(9): u=k/8; o=RAB[j*9+k]; v=1-u; o.location=A*v**3+B_*3*v*v*u+C_*3*v*u*u+D_*u**3
"""+_S[j:]
    _S=_troca(_S,"for k in('verm','ouro')]","for k in('pelo','pelo2')]"); _S=_troca(_S,"CP.hide_render=True\n","""CPV.scale=(1.08,.95,.98); TF=bpy.data.meshes.new('tufos'); TFO=bpy.data.objects.new('tufos',TF); sc.collection.objects.link(TFO); TFO.parent=CPV; [TF.materials.append(M[k]) for k in('pelo','pelo2')]
_cap0=capa
def capa(sw,on):   # mechas de pelo em cima da capa
    _cap0(sw,on); v=[q.co.copy() for q in me.vertices]; V=[]; F=[]; W=NX+1
    for r_,j in enumerate(range(0,NY+1,3)):
        for i in range(1+(r_%2),NX,3):
            a=v[j*W+i-1]; b=v[j*W+min(NX,i+2)]; c=v[j*W+i]; e=v[min(NY,j+4)*W+i] if j+3<=NY else c+(c-v[(j-3)*W+i]); n=len(V); V+=[a+Vector((0,-.012,0)),b+Vector((0,-.012,0)),c+Vector((0,-.03,0)),e+Vector((0,-.05,0))]; F+=[(n,n+2,n+3),(n+2,n+1,n+3)]
    TF.clear_geometry(); TF.from_pydata([tuple(q) for q in V],[],F); TF.update(); [setattr(p,'material_index',1 if (p.index//2*7919)%5<1 else 0) for p in TF.polygons]
""")
if HR.startswith(('lun','syl')):   # Lunara: peças em lunara.txt (corpo, cajado, poses)
    LL_=HR=='lunl'; BQ_=HR=='lunb'; G1=HR=='sylg'; G2=HR=='sylp'; G3=HR=='sylc'; AM='pele' if G1 or G3 else 'verde' if G2 else 'creme'; GL_=HR.startswith('syl'); GE_=HR=='syl'; EL=HR not in('lun0','syl0'); _A,_B,_D=open('lunara.txt').read().split('#@@\n')
    _S=_troca(_S,_C0,"C=dict(pele=(206,132,206),pint=(130,72,168),cab=(16,100,104),cab2=(12,70,88),cab3=(70,62,140),olho=(226,250,255),verde=(52,104,56),verde2=(34,76,48),oliva=(122,140,52),folha=(196,204,62),ouro=(238,176,74),creme=(232,214,186),couro=(136,82,52),couroe=(88,52,42),calca=(84,54,48),mad=(170,112,62),prata=(214,224,240),gema=(70,232,120),flor=(156,96,214),preto=(30,32,52),luz=(240,255,190),labio=(206,84,124)"+(",vest=(196,158,82),vinho=(116,44,74),turq=(56,176,170),couro2=(150,84,48),pena=(240,236,232),pena2=(196,190,200),flor2=(206,120,214)" if LL_ or BQ_ else "")+")")
    if LL_: _S=re.sub(r'C=dict\(pele=.*\)\n',lambda m:m.group(0)+"C.update(creme=(50,42,52),calca=(48,40,50),couro=(226,208,178),couroe=(182,104,56),vest=(238,206,104),verde=(38,86,54),verde2=(26,62,42),gema=(255,228,72),ouro=(250,200,64),mad=(122,74,52))\n",_S,count=1)
    if GL_: _S=re.sub(r'C=dict\(pele=.*\)\n',lambda m:m.group(0)+"C.update(%s)\n"%("pele=(216,172,240),pint=(116,138,232),cab=(236,238,250),cab2=(160,172,214),cab3=(120,190,240),labio=(196,96,130),gema=(140,226,255),gelo=(108,176,240),gelo2=(190,228,255),prata=(224,230,244),olho=(236,252,255),verde=(42,60,128),verde2=(30,44,98),capaz=(42,60,128),barra=(160,142,146),prata2=(200,208,228),creme=(240,238,250),calca=(214,218,234),couro=(216,220,236),couroe=(170,178,204),ouro=(200,208,228),folha=(200,208,228),mad=(186,194,216),mad2=(150,160,190),faixa=(62,92,196),faixa2=(44,68,156),vest=(238,238,250)" if GE_ else "pele=(216,172,240),pint=(116,138,232),cab=(236,238,250),cab2=(160,172,214),cab3=(120,190,240),labio=(196,96,130),gema=(140,226,255),gelo=(108,176,240),gelo2=(190,228,255),prata=(224,230,244),olho=(236,252,255),verde=(84,104,152),verde2=(64,80,124),capaz=(88,98,134),barra=(160,142,146),prata2=(206,206,220),creme=(228,216,206),calca=(58,56,84),couro=(206,184,158),couroe=(112,78,66),ouro=(206,206,220),folha=(206,206,220),mad=(206,172,128),mad2=(168,130,92),faixa=(62,92,196),faixa2=(44,68,156),vest=(220,220,236)"),_S,count=1)
    if G1 or G2 or G3:   # skins da Sylveth: Sacerdotisa da Lua, Viajante das Neves, Dama dos Cristais
        _x="pena=(196,182,244),pena2=(160,146,220),pluma=(244,244,252),pluma2=(204,206,230),bota=(116,98,104),bota2=(78,62,72),cinza=(92,92,112),cinza2=(62,62,82),chif=(232,226,226),"+("verde=(92,116,164),verde2=(64,80,132),calca=(216,172,240),creme=(240,238,250),prata=(222,228,244),prata2=(172,180,208),gelo=(120,196,248),mad=(204,210,230),mad2=(160,168,198),couro=(196,202,224),couroe=(146,152,184),ouro=(196,202,224)" if G1 else "verde=(44,64,140),verde2=(30,44,100),calca=(52,76,156),creme=(242,232,216),couro=(134,84,62),couroe=(104,66,56),prata2=(200,206,226)" if G2 else "verde=(44,52,110),verde2=(32,36,82),calca=(216,172,240),prata=(214,220,238),prata2=(196,200,222),gema=(150,230,255),gelo2=(110,190,250),couro=(92,92,112),couroe=(62,62,82),ouro=(196,200,222)")
        _S=re.sub(r'C=dict\(pele=.*\)\n',lambda m:m.group(0)+"C.update(%s)\n"%_x,_S,count=1)
        _i=_S.index('C.update('+_x[:20]); _j=_S.index('C.update(pele=(216'); assert _i<_j; _k=_S.index('\n',_i)+1; _l=_S.index('\n',_j)+1; _S=_S[:_i]+_S[_k:_l]+_S[_i:_k]+_S[_l:]
    if BQ_: _S=re.sub(r'C=dict\(pele=.*\)\n',lambda m:m.group(0)+"C.update(verde=(46,140,86),verde2=(24,98,86),oliva=(104,164,64),folha=(176,206,56),gema=(255,76,206),flor=(170,82,176),mad=(166,96,54),creme=(238,214,182))\n",_S,count=1)
    _S=_troca(_S,"dx=.085 if braco","dx=.02 if braco"); _S=_troca(_S,"K=1.2\n","K=1.24\n"); _S=_troca(_S,"man.data.materials.append(M['malha'])","man.data.materials.append(M['verde2'])"); _S=_troca(_S,"for k in('azul','ouro')]","for k in(%s)]"%("'verde','verde2'" if BQ_ else "'pluma2','pluma'" if G2 else "'verde','prata2'" if GL_ else "'verde','ouro'"))
    _S=_bloco(_S,'# tronco','# capa',_A); _S=_bloco(_S,"Q(co((0,0,-.28)","RT=bpy.data.meshes",_B); _S=_troca(_S,"for o in (rig,TB,CPV,G,RO): o.parent=R0","for o in (rig,TB,CPV,G,RO,*RAB): o.parent=R0"); _S=_troca(_S,"CPV.location=h;","rabo(sw,on); CPV.location=h;"); _S+=_D
if HR.startswith('fen'):   # Fenric, druida feral: peças em fenric.txt (fen0 inicial, fen pantera negra, fenl lobisomem lunar); poses de garra da Kazhra
    EL=HR=='fen'; LB_=HR.startswith('fenl'); LW=HR=='fenlw'; LU=HR=='fenlu'; FW=HR=='fenw'; FB=HR=='fenu'; _A,_D=open('fenric.txt').read().split('#@@\n'); _pk=open('heroi.py').read(); _pk=_pk[_pk.index("    _S+='''\ndef giro()")+9:]; _pk=_pk[:_pk.index("'''\n")]
    _S=_troca(_S,_C0,"C=dict("+("pele=(206,124,196),pele2=(168,92,166)" if not LB_ else "pele=(150,96,170),pele2=(116,70,140)")+",cab=(40,54,112),cab2=(28,36,82),cabc=(66,90,168),olho=(255,206,50),couro=(136,78,50),couroe=(88,50,40),"+("pelo=(168,154,148),pelo2=(124,110,110)" if not EL and not LB_ else "pelo=(78,74,92),pelo2=(52,48,64)" if EL else "pelo=(112,66,138),pelo2=(80,44,104)")+",ponta=(214,206,236),calca="+("(74,70,92)" if EL else "(206,124,196)")+",osso=(250,234,196),ferro=(134,136,156),ferroc=(210,216,232),marca=(252,246,255),focinho=(34,26,44),orelha=(120,62,120),preto=(38,22,44),luz=(236,220,255),labio=(150,64,120),pano=(84,46,134),pano2=(58,34,98),gema=(90,180,255),tufo=(238,238,248),tufo2=(196,198,220),barro=(168,84,44))\n"+("C.update(pelo=(238,238,248),pelo2=(194,196,220),couro=(54,46,66),couroe=(40,34,52),ferro=(150,156,178),ferroc=(226,232,244),calca=(62,58,92))\n" if FW else "C.update(pelo=(152,94,56),pelo2=(108,62,40),tufo=(196,166,146),tufo2=(160,128,110),couro=(122,70,46),couroe=(78,44,34),ferro=(150,92,54),ferroc=(206,146,80),ponta=(192,128,76))\n" if FB else "C.update(pelo=(236,238,250),pelo2=(178,182,212),ponta=(120,200,255),gema=(110,200,255),marca=(120,214,255),orelha=(150,96,170),olho=(120,220,255))\n" if LW else "C.update(pelo=(152,94,56),pelo2=(104,60,40),ponta=(216,162,104),marca=(255,214,130))\n" if LU else "")); _S=_troca(_S,"dx=.085 if braco","dx=.075 if braco"); _S=_troca(_S,"K=1.2\n","K=1.27\n" if not LB_ else "K=1.5\n"); _S=_troca(_S,"man.data.materials.append(M['malha'])","man.data.materials.append(M['pele'])"); _S=_troca(_S,"for k in('azul','ouro')]","for k in('pelo','pelo2')]"); _S=_troca(_S,"NM.index('gema'),","")
    _S=_bloco(_S,'# tronco','# capa',_A); _S=_bloco(_S,"Q(co((0,0,-.28)","RT=bpy.data.meshes","""CP.hide_render=not EL and not FB
CPV.scale=(1.1,.95,.8) if not FB else (1.22,1.05,.95)
if EL or FB:
    TF=bpy.data.meshes.new('tufos'); TFO=bpy.data.objects.new('tufos',TF); sc.collection.objects.link(TFO); TFO.parent=CPV; [TF.materials.append(M[k]) for k in('pelo','pelo2')]
    _cap0=capa
    def capa(sw,on):
        _cap0(sw,on); v=[q.co.copy() for q in me.vertices]; V=[]; F=[]; W=NX+1
        for r_,j in enumerate(range(0,NY+1,3)):
            for i in range(1+(r_%2),NX,3):
                a=v[j*W+i-1]; b=v[j*W+min(NX,i+2)]; c=v[j*W+i]; e=v[min(NY,j+4)*W+i] if j+3<=NY else c+(c-v[(j-3)*W+i]); n=len(V); V+=[a+Vector((0,-.012,0)),b+Vector((0,-.012,0)),c+Vector((0,-.03,0)),e+Vector((0,-.05,0))]; F+=[(n,n+2,n+3),(n+2,n+1,n+3)]
        TF.clear_geometry(); TF.from_pydata([tuple(q) for q in V],[],F); TF.update(); [setattr(p,'material_index',1 if (p.index//2*7919)%5<2 else 0) for p in TF.polygons]
"""); _S=_troca(_S,"for o in (rig,TB,CPV,G,RO): o.parent=R0","for o in (rig,TB,CPV,G,RO,*RAB): o.parent=R0"); _S=_troca(_S,"CPV.location=h;","rabo(sw,on); CPV.location=h;"); _S+=_pk+_D
if HR.startswith('thr'):   # Thrakar: peças em thrakar.txt
    EL=HR in('thr','thrv','thre'); OS=HR=='thro'; CR_=HR=='thrc'; FR_=HR=='thrf'; _A,_B,_D=open('thrakar.txt').read().split('#@@\n')
    _S=_troca(_S,_C0,"C=dict(pele=(226,62,50),pele2=(168,36,40),cab=(250,238,216) if 0 else (250,234,208),cab2=(218,190,160),couro=(132,76,50),couroe=(82,46,40),"+("pelo=(146,84,42),pelo2=(100,56,34)" if FR_ else "pelo=(240,226,200),pelo2=(202,184,158)" if CR_ else "pelo=(240,198,130),pelo2=(200,148,88)" if not OS else "pelo=(92,86,100),pelo2=(60,56,70)")+",faixa=(232,216,196),faixa2=(184,160,142),corda=(206,150,90),"+("verm=(206,34,36),verms=(142,24,34)" if FR_ else "verm=(186,24,44),verms=(116,24,40)" if CR_ else "verm=(188,30,46),verms=(124,22,40)" if not OS else "verm=(134,86,56),verms=(94,58,44)")+",calca=(98,62,56),"+("lam=(112,112,126),lamc=(180,184,198)" if FR_ else "lam=(74,76,90),lamc=(178,188,204)")+",osso=("+("250,232,188" if not OS else "236,212,164")+"),chifre=(206,44,40),osso2=(206,174,120),tinta=(255,186,144),olho=(255,216,90),ouro=(238,172,62),"+("ferro=(100,100,114),ferroc=(158,160,174)" if FR_ else "ferro=(74,70,88),ferroc=(116,114,136)" if not CR_ else "ferro=(140,140,156),ferroc=(194,194,208)")+",gema=(255,62,54),sangue=(255,70,60),preto=(44,20,30),luz=(255,236,206))"); _S=_troca(_S,"dx=.085 if braco","dx=.115 if braco"); _S=_troca(_S,"K=1.2\n","K=1.28\n"); _S=_troca(_S,"man.data.materials.append(M['malha'])","man.data.materials.append(M['pele' if not EL else 'pele'])"); _S=_troca(_S,"for k in('azul','ouro')]","for k in(%s)]"%("'pelo','pelo2'" if FR_ else "'verm','ouro'"))
    _S=_troca(_S,"NM.index('olho')]","NM.index('olho'),NM.index('sangue')]"); _S=_bloco(_S,'# tronco','# capa',_A); _S=_bloco(_S,"Q(co((0,0,-.28)","RT=bpy.data.meshes",_B); _S=_troca(_S,"for o in (rig,TB,CPV,G,RO): o.parent=R0","for o in (rig,TB,CPV,G,RO,*RAB): o.parent=R0"); _S=_troca(_S,"CPV.location=h;","rabo(sw,on); CPV.location=h;"); _S+=_D
if HR.startswith('ela'):   # Elarion, arqueiro: peças em elarion.txt
    EL=HR!='ela0'; CM=HR=='elac'; EE=HR=='elae'; FX_=HR=='elaf'; BB=HR=='elab'; SK_=CM or EE or FX_ or BB; _A,_B,_D=open('elarion.txt').read().split('#@@\n')
    _cor="roupa=(104,124,44),roupa2=(76,96,36),barra=(206,186,92),calca=(92,62,54),cab=(182,28,42),cab2=(126,16,34)" if not EL else "roupa=(150,22,48),roupa2=(102,20,44),barra=(240,176,54),calca=(84,50,58),cab=(208,40,42),cab2=(148,22,36)"
    _S=_troca(_S,_C0,"C=dict(pele=(252,190,142),olho=(110,255,90),"+_cor+",couro=(150,86,52),couroe=(98,58,44),ouro=(240,178,58),ouroc=(255,218,110),pau=(206,134,56),corda=(250,238,206),acoc=(206,214,230),verm=(206,36,44),verms=(140,20,36),gema=(74,232,110),energia=(255,196,64),preto=(40,24,36),luz=(255,250,206),labio=(206,120,96),malha=(70,50,46),capa=(150,22,48),azulp=(52,110,186),tat1=(255,160,60),tat2=(238,70,60),tat3=(130,60,170))\n"+("C.update(%s)\n"%("roupa=(66,60,76),roupa2=(44,40,54),barra=(240,176,54),calca=(46,42,56),capa=(172,24,40),cab=(204,34,42),cab2=(142,18,34),gema=(236,34,48),pau=(168,28,40),verm=(214,34,42),verms=(140,18,32),corda=(214,204,200),couroe=(48,42,56),couro=(70,58,66),energia=(255,92,80)" if CM else "roupa=(78,92,206),roupa2=(42,46,104),barra=(238,172,66),calca=(40,40,78),capa=(150,166,236),cab=(204,34,42),cab2=(142,18,34),gema=(96,216,255),pau=(56,64,150),verm=(62,98,226),verms=(38,60,160),corda=(130,226,255),energia=(96,190,255),couroe=(50,54,120)" if EE else "roupa=(150,32,46),roupa2=(104,22,40),barra=(240,176,54),calca=(96,34,46),cab=(204,34,42),cab2=(142,18,34),gema=(84,226,246),pau=(128,44,42),verm=(220,40,44),verms=(148,22,34),corda=(130,232,255)" if FX_ else "roupa=(240,234,238),roupa2=(56,92,172),barra=(240,176,54),calca=(44,64,126),capa=(192,28,44),cab=(204,34,42),cab2=(142,18,34),gema=(255,140,30),pau=(238,230,226),verm=(246,240,240),verms=(204,196,206),couroe=(214,206,214),couro=(196,144,58)") if SK_ else "")); _S=_troca(_S,"dx=.085 if braco","dx=.05 if braco"); _S=_troca(_S,"K=1.2\n","K=1.24\n"); _S=_troca(_S,"man.data.materials.append(M['malha'])","man.data.materials.append(M['roupa2'])"); _S=_troca(_S,"for k in('azul','ouro')]","for k in(%s)]"%("'capa','ouro'" if SK_ else "'roupa','ouro'"))
    if BB: _S=_troca(_S,"for k in('capa','ouro')]","for k in('roupa2','ouro','capa','ouro')]"); _S=_troca(_S,"so.thickness=.02","so.thickness=.02; so.material_offset=2; so.material_offset_rim=1")
    _S=_troca(_S,"NM.index('olho')]","NM.index('olho'),NM.index('energia')]"); _S=_bloco(_S,'# tronco','# capa',_A.replace("CP.hide_render=not EL; CPV.scale=(.62,.8,.78)\n","")); _S=_bloco(_S,"Q(co((0,0,-.28)","RT=bpy.data.meshes",_B+("CPV.scale=(.62,.8,.78)\n" if not SK_ else "CPV.scale=(.92,1.0,.96)\n")); _S=_troca(_S,"for o in (rig,TB,CPV,G,RO): o.parent=R0","for o in (rig,TB,CPV,G,RO,CO,FL,FP,FV,FE_,FG,RD,*RAB): o.parent=R0"); _S=_troca(_S,"CPV.location=h;","rabo(sw,on); h=delta('pelvis')@Vector((0,.04,1.03)); CPV.location=h;"); _S+=_D
if HR.startswith('lya'):   # Lyandra, paladina: peças em lyandra.txt
    EL=HR!='lya0'; ES_=HR=='lyae'; _A,_B,_D=open('lyandra.txt').read().split('#@@\n')
    _S=_troca(_S,_C0,"C=dict(pele=(252,192,150),olho=(110,255,90),cab=(188,76,36),cab2=(136,46,28),cabc=(212,98,46),verm=(184,28,42),verms=(122,16,38),vermc=(214,40,46),barra=(236,170,60),couro=(152,84,48),couroc=(178,106,62),couroe=(96,54,42),cabo=(150,50,40),calca=(78,64,76),corda=(204,146,92),ouro=(236,164,48),ouroc=(255,214,96),aco=(164,172,200),acoc=(228,232,246),ferro=(96,92,108),ferroc=(168,168,186),gema=(255,176,40),energia=(255,190,56),preto=(40,24,34),preto2=(58,42,56),luz=(255,250,206),labio=(204,84,72),malha=(78,64,76))" if not ES_ else "C=dict(pele=(252,192,150),olho=(110,255,90),cab=(196,82,34),cab2=(140,48,26),cabc=(222,108,46),verm=(34,62,122),verms=(24,42,88),vermc=(44,78,146),barra=(236,170,60),couro=(152,84,48),couroc=(178,106,62),couroe=(96,54,42),cabo=(150,96,44),calca=(52,46,76),corda=(204,146,92),ouro=(232,162,54),ouroc=(255,210,100),aco=(164,172,200),acoc=(228,232,246),ferro=(96,92,108),ferroc=(168,168,186),gema=(64,214,244),energia=(255,196,70),preto=(30,24,44),preto2=(50,46,76),luz=(255,250,206),labio=(204,84,72),malha=(52,46,76))"); _S=_troca(_S,"dx=.085 if braco","dx=.03 if braco"); _S=_troca(_S,"K=1.2\n","K=1.24\n"); _S=_troca(_S,"for k in('azul','ouro')]","for k in('verm','ouro')]")
    _S=_troca(_S,"NM.index('olho')]","NM.index('olho'),NM.index('energia')]"); _S=_bloco(_S,'# tronco','# capa',_A); _S=_bloco(_S,"Q(co((0,0,-.28)","RT=bpy.data.meshes",_B+("CPV.scale=(.72,.98,.9)\n" if not ES_ else "CPV.scale=(.86,1.0,.72)\n")); _S=_troca(_S,"for o in (rig,TB,CPV,G,RO): o.parent=R0","for o in (rig,TB,CPV,G,RO,ES,*RAB): o.parent=R0"); _S=_troca(_S,"CPV.location=h;","rabo(sw,on); CPV.location=h;" if not ES_ else "rabo(sw,on); h=delta('pelvis')@Vector((0,-.05,1.05)); CPV.location=h;"); _S+=_D
if HR=='pal2':   # Dallarian, Leão Carmesim: a armadura do leão em aço negro, olhos vermelhos, capa azul-noite por fora e vinho por dentro
    _S=_troca(_S,_C0,"C=dict(aco=(74,76,90),acoc=(116,120,138),malha=(46,42,54),ouro=(222,150,52),ouroc=(250,196,92),azul=(56,56,68),azule=(42,50,108),noite=(46,54,112),vinho=(156,26,44),leao=(92,94,106),pele=(248,190,142),cab=(252,198,66),cab2=(226,154,48),barba=(132,84,46),couro=(116,60,44),cabo=(150,28,48),olho=(255,44,40),preto=(34,24,34),gema=(255,46,72),luz=(255,240,196),sob=(118,72,40))"); _S=_troca(_S,"for k in('azul','ouro')]","for k in('vinho','ouro','noite','ouro')]")
    _S=_troca(_S,"so.thickness=.02","so.thickness=.02; so.material_offset=2; so.material_offset_rim=1")
    _S=_troca(_S,"le(es((0,.228,1.355),(.064,.03,.075)),'ouroc')","le(es((0,.228,1.355),(.068,.034,.08)),'leao')"); _S=_troca(_S,"(.024,.012,.013)),'preto')","(.026,.014,.016)),'gema')"); _S=_troca(_S,"(.026,.012,.022)),'couro')","(.03,.012,.024)),'preto')")
    _S=_troca(_S,"T(cx((0,.198,.775),(.145,.022,.4)),'azul')","T(cx((0,.198,.775),(.145,.022,.4)),'malha')"); _S=_troca(_S,"; T(cx((0,.213,.72),(.026,.012,.2)),'ouroc'); T(cx((0,.213,.755),(.1,.012,.026)),'ouroc')","; T(cx((0,.213,.74),(.02,.012,.3)),'ouro')"); _S=_troca(_S,"'hand'+l,'pele')","'hand'+l,'malha')")
    _S=_troca(_S,"(sg*.33,-.055,1.545),(.2,.035,.05),(0,sg*.42,0)),cl,'ouro')","(sg*.33,-.055,1.545),(.2,.035,.05),(0,sg*.42,0)),cl,'ouro'); P(co((sg*.43,-.06,1.5),(sg*.52,-.07,1.66),.062,.004,6),cl,'aco'); P(co((sg*.45,-.03,1.5),(sg*.53,-.05,1.675),.026,.004,6),cl,'ouro')")
    _S=_troca(_S,"Q(co((0,0,-.28),(0,0,.66),.03,.03,10),'couro')","Q(co((0,0,-.28),(0,0,.66),.032,.032,10),'cabo')"); _S=_troca(_S,"Q(cx((0,y*.14,.8),(.05,.02,.22),b=.006),'ouroc'); Q(cx((0,y*.14,.8),(.17,.02,.05),b=.006),'ouroc')","Q(cx((0,y*.14,.8),(.2,.02,.03),b=.006),'ouro'); Q(co((0,y*.13,.8),(0,y*.165,.8),.1,.0,4,False),'ouro'); Q(co((0,y*.14,.8),(0,y*.185,.8),.062,.0,4,False),'gema')")
    _S=_troca(_S,"    if t=='p': base('Idle_Loop',i/4); olha(); na_frente(); acessorios","    if t=='p': base('Idle_Loop',i/4); olha(8); plantado(i); acessorios"); _S=_troca(_S,"def faz(t,i):",'''def plantado(i):   # parado como na arte: martelo de cabeça no chão, as duas mãos no cabo
    b=math.sin(i*1.57)*.006; p=ler('pelvis').translation; pos=Vector((p.x,p.y+.47,1.04)); martelo(pos,(0,.17,-1)); braco('_r',Vector((p.x+.015,p.y+.42,1.27+b)),(.95,-.1,.75)); braco('_l',Vector((p.x-.015,p.y+.445,1.12+b)),(-.95,-.1,.7))
def faz(t,i):''')
if HR in('pal3','pal4'):   # Dallarian: pal3 = Guardião das Estrelas (Estelar, capuz), pal4 = Titã da Alvorada (armadura escura de ouro aceso). Peças em dallarian.txt
    EST=HR=='pal3'; _A,_B=open('dallarian.txt').read().split('#@@\n')
    _S=_troca(_S,_C0,"C=dict("+("aco=(98,104,134),acoc=(150,158,190),malha=(56,54,80),ouro=(232,166,54),ouroc=(255,214,104),azul=(34,72,206),azulc=(52,100,238),azule=(24,48,140),noite=(24,40,128),couro=(112,68,48),cabo=(54,58,88),gema=(84,200,255)" if EST else "aco=(92,88,108),acoc=(134,130,152),malha=(54,50,62),ouro=(196,128,34),ouroc=(240,180,70),azul=(92,88,104),azule=(54,50,62),cinza=(96,94,106),couro=(80,60,52),cabo=(84,66,60),chama=(255,168,26),gema=(255,216,44)")+",pele=(248,190,142),cab=(250,200,84),cab2=(230,162,56),barba=(158,96,52),olho=(36,96,170),preto=(34,26,40),luz=(255,244,170),sob=(138,84,44))")
    _S=_bloco(_S,'# tronco','# cabeça',"EST=%s\n"%EST+_A); _S=_troca(_S,"une(LE,'spine_03'); ","")
    if EST: _S=_troca(_S,'o=es((0,-.03,1.765),(.108,.108,.098))','o=es((0,-.03,1.745),(.1,.104,.08))')
    if EST:   # cabelo só em volta do rosto; o resto fica dentro do capuz
        i_,j_=_S.index("me([(.02,.085,1.79),(-.02"),_S.index("une(RS,H)"); _S=_S[:i_]+"""me([(.0,.085,1.782),(-.05,.085,1.775),(-.1,.055,1.73),(-.112,.04,1.64)],.032,'cab'); me([(.02,.085,1.782),(.06,.085,1.772),(.105,.055,1.73),(.115,.04,1.63)],.032,'cab')
for q in(-1,1): me([(q*.095,.03,1.78),(q*.12,.03,1.68),(q*.12,.045,1.58),(q*.13,.1,1.5)],.032,'cab2')
"""+_S[j_:]; _S=_troca(_S,"une(HA,H)\n","une(HA,H)\n"+_B)
    _S=_troca(_S,"for k in('azul','ouro')]","for k in('azul','ouro')]")
    _S=_troca(_S,"Q(co((0,0,-.28),(0,0,.66),.03,.03,10),'couro')","Q(co((0,0,-.28),(0,0,.66),.036,.036,10),'cabo')"+("; [Q(to((0,0,.02+k_*.13),.034,.01,(1,1,1),(.6,0,0)),'ouro') for k_ in range(5)]" if EST else "")); _S=_troca(_S,"Q(cx((0,y*.14,.8),(.05,.02,.22),b=.006),'ouroc'); Q(cx((0,y*.14,.8),(.17,.02,.05),b=.006),'ouroc')","[Q(co((0,y*.15,.8),(dx*.12,y*.15,.8+dz*.13),.036,.002,4,False),'gema') for dx,dz in((0,1),(0,-1),(1,0),(-1,0))]" if EST else "Q(cx((0,y*.14,.8),(.2,.02,.03),b=.006),'ouro'); Q(co((0,y*.13,.8),(0,y*.165,.8),.12,.0,4,False),'ouro'); Q(co((0,y*.14,.8),(0,y*.19,.8),.08,.0,4,False),'gema')")
    _S=_troca(_S,"# martelo\n","# martelo\n"+("CPV.scale=(.84,.95,.72)\n" if EST else "CP.hide_render=True\n"))
    _S=_troca(_S,"    if t=='p': base('Idle_Loop',i/4); olha(); na_frente(); acessorios","    if t=='p': base('Idle_Loop',i/4); olha(8); plantado(i); acessorios"); _S=_troca(_S,"def faz(t,i):","""def plantado(i):
    b=math.sin(i*1.57)*.006; p=ler('pelvis').translation; pos=Vector((p.x,p.y+.47,1.04)); martelo(pos,(0,.17,-1)); braco('_r',Vector((p.x+.015,p.y+.42,1.27+b)),(.95,-.1,.75)); braco('_l',Vector((p.x-.015,p.y+.445,1.12+b)),(-.95,-.1,.7))
def faz(t,i):""")
if HR.startswith('vae'):   # Vaelor, mago arcano: peças em vaelor.txt
    EL=HR!='vae0'; RB=HR=='vaer'; _A,_B,_D=open('vaelor.txt').read().split('#@@\n')
    _cor="tunica=(108,26,74),tunica2=(76,18,56),capa=(116,54,166),capa2=(84,38,128),barra=(214,132,186)" if not EL else "tunica=(92,34,110),tunica2=(66,24,84),capa=(134,48,176),capa2=(98,34,138),barra=(244,178,48)"
    if RB: _cor="tunica=(132,18,38),tunica2=(92,12,30),capa=(110,44,146),capa2=(136,20,40),barra=(236,166,50),rubro=(172,24,40)"
    _S=_troca(_S,_C0,"C=dict(pele=(252,194,146),olho=(110,255,90),cab=(222,174,74),cab2=(172,118,48),cabc=(244,206,114),"+_cor+",magenta="+("(200,34,104)" if not RB else "(122,56,166)")+",creme=(238,212,180),creme2=(206,170,140),couro=(138,76,48),couroc=(164,96,60),couroe=(90,50,42),calca="+("(76,50,68)" if not RB else "(112,66,50)")+",ouro=(238,170,46),ouroc=(255,214,92),laco=(150,30,62),orbe=(150,70,226),orbec=(196,128,255),gema=(176,84,255),verdeg=(64,220,120),energia=(206,104,255),preto=(38,22,40),luz=(255,232,255),labio=(204,116,96),malha=(76,50,68))"); _S=_troca(_S,"dx=.085 if braco","dx=.04 if braco"); _S=_troca(_S,"K=1.2\n","K=1.24\n"); _S=_troca(_S,"man.data.materials.append(M['malha'])","man.data.materials.append(M['tunica2'])"); _S=_troca(_S,"for k in('azul','ouro')]","for k in('capa','ouro')]")
    _S=_troca(_S,"NM.index('olho')]","NM.index('olho'),NM.index('energia')]"); _S=_bloco(_S,'# tronco','# capa',_A); _S=_bloco(_S,"Q(co((0,0,-.28)","RT=bpy.data.meshes",_B+""+("CPV.scale=(.7,.9,.6)\n" if not RB else "CPV.scale=(.86,1,.98)\n")); _S=_troca(_S,"for o in (rig,TB,CPV,G,RO): o.parent=R0","for o in (rig,TB,CPV,G,RO,SAI,LM,LM2,*RAB): o.parent=R0"); _S=_troca(_S,"CPV.location=h;","rabo(sw,on); "+("h=delta('pelvis')@Vector((0,-.02,1.04)); " if not RB else "")+"CPV.location=h;"); _S+=_D
if HR.startswith('au'):   # Aurélia, sacerdotisa: peças em aurelia.txt (aur0 inicial, aur branca e ouro, aus Arauta do Sol, auc Carmesim)
    VA=dict(aur0=0,aur=1,aus=2,auc=3)[HR]; EL=VA>0; _A,_B,_D=open('aurelia.txt').read().split('#@@\n')
    _cor=("tunica=(244,226,190),tunica2=(208,178,136),painel=(56,64,122),painel2=(42,46,92),capa=(56,64,122),capuz=(246,230,198),manga=(244,226,190),barra=(238,170,50),calca=(86,60,50)","tunica=(246,242,248),tunica2=(190,188,218),painel=(48,84,170),painel2=(34,56,124),capa=(246,242,248),capuz=(246,242,248),manga=(246,242,248),barra=(246,190,52),calca=(86,60,50)","tunica=(36,92,214),tunica2=(28,62,168),painel=(32,50,132),painel2=(30,42,112),capa=(32,50,132),capuz=(32,50,132),manga=(32,50,132),barra=(244,180,54),calca=(30,42,112)","tunica=(62,54,62),tunica2=(44,38,46),painel=(158,28,48),painel2=(108,18,38),capa=(54,46,54),capuz=(158,28,48),manga=(62,54,62),barra=(206,158,78),calca=(58,50,58)")[VA]
    _S=_troca(_S,_C0,"C=dict(pele=(250,192,146),olho=(70,170,236),sobr=(136,88,42),cab=(244,190,66),cab2=(218,156,54),cabc=(255,220,110),"+_cor+",creme=(244,230,200),couro=(146,82,46),couroc=(176,106,62),couroe=(94,54,38),mad=(176,104,54),mad2=(206,130,58),ouro=(240,176,48),ouroc=(255,218,96),sol0=(230,150,48),osso=(236,226,206),ferro=(92,84,92),gema=(255,48,60),energia=("+("255,206,84" if VA<3 else "255,84,84")+"),preto=(40,26,34),luz=(255,250,214),labio=(214,108,92),malha=(86,60,50))"); _S=_troca(_S,"dx=.085 if braco","dx=.03 if braco"); _S=_troca(_S,"K=1.2\n","K=1.24\n"); _S=_troca(_S,"man.data.materials.append(M['malha'])","man.data.materials.append(M['tunica'])"); _S=_troca(_S,"for k in('azul','ouro')]","for k in('capa','ouro')]")
    _S=_troca(_S,"NM.index('olho')]","NM.index('olho'),NM.index('energia')]"); _S=_bloco(_S,'# tronco','# capa',_A); _S=_bloco(_S,"Q(co((0,0,-.28)","RT=bpy.data.meshes",_B+"CPV.scale=(.8,.95,.86)\n"); _S=_troca(_S,"for o in (rig,TB,CPV,G,RO): o.parent=R0","for o in (rig,TB,CPV,G,RO,SAI,LM,LM2,LV,*RAB): o.parent=R0"); _S=_troca(_S,"CPV.location=h;","rabo(sw,on); CPV.location=h;"); _S+=_D
if HR.startswith('ign'):   # Ignara, maga de fogo: peças em ignara.txt
    EL=HR!='ign0'; AZ_=HR=='igna'; CM_=HR=='ignc'; _A,_B,_D=open('ignara.txt').read().split('#@@\n')
    _cor="roupa=(176,22,42),roupa2=(128,14,36),barra=(238,112,30),manga=(214,74,28),bota=(160,76,38),calca=(92,76,72),chama=(255,170,60)" if not EL else "roupa=(190,28,54),roupa2=(134,20,62),barra=(250,178,44),manga=(214,74,28),bota=(118,62,92),calca=(118,62,92),chama=(255,196,54)"
    _vs="verms=(120,18,34)"; _ch="fogo=(255,92,22),energia=(255,178,40)"; _lz="luz=(255,246,190)"
    if AZ_: _cor="roupa=(246,238,234),roupa2=(206,190,200),barra=(240,178,48),manga=(110,30,80),bota=(104,52,90),calca=(250,184,136),chama=(255,170,60),capa=(110,30,80)"; _vs="verms=(110,30,80)"; _ch="fogo=(34,128,240),energia=(78,206,255)"; _lz="luz=(226,250,255)"
    if CM_: _cor="roupa=(168,18,38),roupa2=(56,42,46),barra=(238,164,48),manga=(168,18,38),bota=(66,46,48),calca=(58,46,50),chama=(255,170,60),capa=(142,14,34)"; _vs="verms=(110,12,32)"
    _S=_troca(_S,_C0,"C=dict(pele=(250,184,136),olho=(255,176,40),cab=(196,56,24),cab2=(138,30,24),cabc=(230,96,34),"+_cor+",corpete=(92,54,42),creme=(244,226,192),couro=(150,84,46),couroc=(184,98,52),couroe=(92,50,36),ouro=(244,172,44),ouroc=(255,216,92),"+_vs+",gema=(255,60,36),"+_ch+",preto=(42,20,28),"+_lz+",labio=(206,82,72),malha=(92,76,72))"); _S=_troca(_S,"dx=.085 if braco","dx=.03 if braco"); _S=_troca(_S,"K=1.2\n","K=1.24\n"); _S=_troca(_S,"man.data.materials.append(M['malha'])","man.data.materials.append(M['roupa'])"); _S=_troca(_S,"for k in('azul','ouro')]","for k in(%s,'ouro')]"%("'capa'" if AZ_ or CM_ else "'roupa'"))
    _S=_troca(_S,"NM.index('olho')]","NM.index('olho'),NM.index('energia'),NM.index('fogo')]"); _S=_bloco(_S,'# tronco','# capa',_A); _S=_bloco(_S,"Q(co((0,0,-.28)","RT=bpy.data.meshes",_B); _S=_troca(_S,"for o in (rig,TB,CPV,G,RO): o.parent=R0","for o in (rig,TB,CPV,G,RO,SAI,FD,FE2,LM,*RAB): o.parent=R0"); _S=_troca(_S,"CPV.location=h;","rabo(sw,on); h=h+(Matrix.Rotation(math.atan2(-f.x,f.y),3,'Z')@Vector((0,-.045,0)) if AZ_ or CM_ else Vector((0,0,0))); CPV.location=h;"); _S+=_D
if HR.startswith('bru'):   # bruxo Gor: peças em bruxo.txt (bru0 trapos, bru cristais, brun negra)
    VA=dict(bru0=0,bru=1,brun=2,bruc=2,brue=0)[HR]; EL=VA>0; _A,_B,_D=open('bruxo.txt').read().split('#@@\n')
    _cor=("pano=(98,50,112),pano2=(72,34,88),borda=(152,82,146),panof=(98,50,112),mad=(140,92,60)","pano=(104,48,124),pano2=(74,32,96),borda=(166,80,156),panof=(104,48,124),mad=(104,56,112)","pano=(66,62,78),pano2=(46,42,56),borda=(98,92,108),panof=(150,124,104),mad=(108,72,58)")[VA]
    _S=_troca(_S,_C0,"C=dict(pele=(226,62,50),pele2=(168,36,40),cab=(248,234,216),cab2=(214,194,176),"+_cor+",calca=(100,70,60),couro=(134,80,54),couroc=(170,108,70),couroe=(84,50,42),faixa=(220,190,146),faixa2=(172,138,102),corda=(214,176,116),osso=(242,224,184),folha=(92,156,66),cristal=(44,214,232),ferro=(80,76,92),ferroc=(142,138,156),chifre=(104,86,84),pelo=("+("232,194,132" if VA<2 else "166,142,128")+"),pelo2=("+("190,146,94" if VA<2 else "120,100,94")+"),fogo=(150,52,224),energia=(208,112,255),olho=(255,206,60),ouro=(238,172,62),preto=(40,20,34),luz=(252,234,255))"); _S=_troca(_S,"dx=.085 if braco","dx=.1 if braco"); _S=_troca(_S,"K=1.2\n","K=1.28\n"); _S=_troca(_S,"man.data.materials.append(M['malha'])","man.data.materials.append(M['pele'])"); _S=_troca(_S,"for k in('azul','ouro')]","for k in('pano','borda')]")
    _S=_troca(_S,"NM.index('gema'),",""); _S=_troca(_S,"NM.index('olho')]","NM.index('olho'),NM.index('energia'),NM.index('fogo'),NM.index('cristal')]"); _S=_bloco(_S,'# tronco','# capa',_A); _S=_bloco(_S,"Q(co((0,0,-.28)","RT=bpy.data.meshes",_B); _S=_troca(_S,"for o in (rig,TB,CPV,G,RO): o.parent=R0","for o in (rig,TB,CPV,G,RO,SAI,FD,LM,*RAB): o.parent=R0"); _S=_troca(_S,"CPV.location=h;","rabo(sw,on); CPV.location=h;"); _S+=_D
if HR in('lune','lyac','lyaf'): exec(open('skins3.py').read())
if HR in('kazc','kaze','thrv','thre','vaen','vaee','bruc','brue'): exec(open('skins7.py').read())
if HR in('elac','elae','elab','sylp','vaee','lyac','lyaf'):   # manto longo: de costas, afastado do corpo; correndo, mais curto para a passada aparecer; na cambalhota, recolhido
    _S+="""
_ac0=acessorios; _cz=CPV.scale.copy()
def acessorios(sw,on,frente=0):
    _ac0(sw,on,frente); D_=globals().get('DIR',0); c_=globals().get('CORRE',0); CPV.scale=(_cz[0],_cz[1],_cz[2]*(.52 if globals().get("ROLA",0) else .6 if c_ and D_ in(3,4,5) and HR not in('sylp','vaee') else 1))
    if D_ in(3,4,5) or HR in('lyac','lyaf') and D_ in(2,6):
        f=delta('pelvis').to_3x3()@Vector((0,1,0)); f.z=0; CPV.location=CPV.location-f.normalized()*(.1 if HR in('sylp','vaee') else .085 if HR in('lyac','lyaf') else .05)
    up()
_fz0=faz
def faz(t,i):
    global CORRE; CORRE=t=='c'; _fz0(t,i); CORRE=0
"""
if HR in('sylg','sylc'):   # vestido longo: vista de costas, a canela não sobe a ponto de furar o pano
    _S+="""
_bs0=base
def base(nome,f):
    _bs0(nome,f)
    if nome=='Sprint_Loop' and globals().get('DIR',0) in(3,4,5):
        for l in('_l','_r'):
            for b,k_ in(('thigh',.35),('calf',.75)): m=pb[b+l].matrix_basis; q_=m.to_quaternion().slerp(__import__("mathutils").Quaternion((1,0,0,0)),k_); pb[b+l].matrix_basis=Matrix.Translation(m.translation)@q_.to_matrix().to_4x4()
        up()
"""
if (HRN!=HR and not HDN) or os.environ.get('PECAS'): exec(open('skins18.py').read())
if HDN:   # Dallarian esculpido, skin inicial (dall_hd.py)
    _k=re.search(r'^C=dict\(.*\)$',_S,re.M).group(0); _S=_troca(_S,_k,"C=dict(aco=(146,152,170),acoc=(196,202,216),malha=(78,80,98),ouro=(228,164,48),ouroc=(250,206,96),creme=(238,224,194),cremee=(196,174,146),azul=(38,76,190),azule=(34,60,158),azull=(20,38,112),pele=(246,186,138),peles=(206,130,94),cab=(246,194,76),cab2=(202,130,44),cabc=(255,222,128),barba=(150,94,48),couro=(132,80,50),couroc=(164,108,68),couroe=(84,50,40),calca=(62,60,98),calcae=(42,40,72),olho=(40,92,196),branco=(250,246,240),boca=(168,76,64),preto=(38,26,44),luz=(255,244,196),sob=(140,88,40),mad=(176,116,62),made=(132,80,44))")
    _A,_B=open('dall_hd.py').read().split('#@@\n'); _S=_bloco(_S,'# tronco','# capa',_A); _S=_bloco(_S,"Q(co((0,0,-.28)","RT=bpy.data.meshes",_B)
    _S=_troca(_S,"for o in (rig,TB,CPV,G,RO): o.parent=R0","for o in (rig,TB,CPV,G,RO,*[k for p in MAO.values() for k in p]): o.parent=R0")
    _S+="""
exec(open('pix2.py').read()); NRM=mat_normal(); METAL=[NM.index(k) for k in('aco','acoc','ouro','ouroc')]; FIXO=[NM.index(k) for k in('luz','olho','branco')]; FORTE={NM.index(k):w for k,w in dict(olho=2.6,branco=1.5,preto=1.5,barba=1.9,ouro=1.5,ouroc=1.3,sob=1.3,boca=1.5,luz=1.5).items()}
def punhos():
    m=G.matrix_basis; o_=m.translation; z=(m.to_3x3()@Vector((0,0,1))).normalized()
    for l,(f,a) in MAO.items():
        b=RM@pb['lowerarm'+l].matrix; h=b@Vector((0,.32,0)); e=(b.translation-h).normalized(); d=h-o_; u=d.dot(z); perto=(d-z*u).length<.07 and -.4<u<.65; k=z if z.z>0 else -z
        if not perto: k=Vector((0,0,1)) if abs(e.z)<.8 else Vector((0,1,0))
        x=(e-k*e.dot(k)); x=x.normalized() if x.length>.05 else k.orthogonal()
        if perto: y=k.cross(x); R=Matrix((x,y,k)).transposed()
        else: k=(k-e*k.dot(e)).normalized(); y=k.cross(e); R=Matrix((e,y,k)).transposed()
        o=f if perto else a; o.matrix_basis=Matrix.Translation(h)@R.to_4x4(); f.hide_render=not perto; a.hide_render=perto
DOBRO=[]
def leve(sc,px,cores,brilho=(),ss=4,idm=None,tmp='/tmp/r.png',linha=True):
    punhos(); up(); F=fotos2(sc,px*2,3,idm,NRM,tmp); DOBRO.append(limpa(monta(F,px*2,cores,METAL,FIXO,FORTE),40)); return limpa(monta(F,px,cores,METAL,FIXO,FORTE),12)
"""
exec(_S,globals())
