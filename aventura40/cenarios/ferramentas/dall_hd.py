# Dallarian esculpido (skin inicial): malhas contínuas com peso nos ossos, dobras, matelassê, rosto, mechas. Entra no lugar de '# tronco'..'# capa' (corpo) e do martelo.
man.hide_render=True; HRNG=np.random.RandomState(7)
def liga(L):   # junta objetos num só, já com a posição aplicada
    for o in L: bpy.ops.object.select_all(action='DESELECT'); o.select_set(True); bpy.context.view_layer.objects.active=o; bpy.ops.object.convert(target='MESH')
    bpy.ops.object.select_all(action='DESELECT'); [o.select_set(True) for o in L]; bpy.context.view_layer.objects.active=L[0]
    if len(L)>1: bpy.ops.object.join()
    bpy.ops.object.transform_apply(location=True,rotation=True,scale=True); return bpy.context.object
def funde(L,vox=.011,liso=4):   # une as formas numa pele só e alisa
    o=liga(L); m=o.modifiers.new('r','REMESH'); m.mode='VOXEL'; m.voxel_size=vox; m.use_smooth_shade=True
    if liso: q=o.modifiers.new('s','SMOOTH'); q.factor=.6; q.iterations=liso
    bpy.ops.object.convert(target='MESH'); return bpy.context.object
def vs(o): a=np.empty(len(o.data.vertices)*3,np.float32); o.data.vertices.foreach_get('co',a); return a.reshape(-1,3)
def ns(o): a=np.empty(len(o.data.vertices)*3,np.float32); o.data.vertices.foreach_get('normal',a); return a.reshape(-1,3)
def poe_(o,v): o.data.vertices.foreach_set('co',np.asarray(v,np.float32).ravel()); o.data.update()
def pinta(o,nomes,fn):   # fn(centro, normal) -> índice de cor por face
    d=o.data; n=len(d.polygons); c=np.empty(n*3,np.float32); q=np.empty(n*3,np.float32); d.polygons.foreach_get('center',c); d.polygons.foreach_get('normal',q); d.materials.clear(); [d.materials.append(M[k]) for k in nomes]
    d.polygons.foreach_set('material_index',np.asarray(fn(c.reshape(-1,3),q.reshape(-1,3)),np.int32)); d.polygons.foreach_set('use_smooth',np.ones(n,bool)); d.update(); return o
def ss(x,a,b): t=np.clip((x-a)/(b-a),0,1); return t*t*(3-2*t)
def pesa(o,W):   # W: osso -> peso por vértice
    S=sum(W.values())
    for b,w in W.items():
        g=o.vertex_groups.new(name=b); k=np.round(w/np.maximum(S,1e-6)*32).astype(int)
        for i in range(1,33):
            ix=np.nonzero(k==i)[0]
            if len(ix): g.add(ix.tolist(),i/32,'REPLACE')
    mw=o.matrix_world.copy(); o.parent=rig; o.matrix_parent_inverse=rig.matrix_world.inverted(); o.matrix_world=mw; m=o.modifiers.new('a','ARMATURE'); m.object=rig; return o
def tor_pesos(v):   # tronco: quadril, colunas e um pouco de clavícula
    z,x=v[:,2],v[:,0]; a=ss(z,1.0,1.1); b=ss(z,1.12,1.24); cl=.55*ss(np.abs(x),.17,.3)*ss(z,1.3,1.42); W=dict(pelvis=1-a,spine_01=a*(1-b)*.5,spine_02=a*(1-b)*.5,spine_03=b*(1-cl)); W['clavicle_l']=b*cl*(x<0); W['clavicle_r']=b*cl*(x>=0); return W
def flor(x,z):   # flor-de-lis em medida 1 de altura
    ax=np.abs(x); r=ax<.15*np.sqrt(np.clip(1-((z-.16)/.36)**2,0,1))*np.clip((.56-z)/.32,0,1)**.5
    d=np.hypot((ax-.26)/1.0,(z-.1)/1.15); r|=(np.abs(d-.15)<.062)&((ax<.27)|(z>.08)); r|=(ax<.05+.1*np.clip((-z-.2)/.3,0,1))&(z<.0)&(z>-.46); r|=(np.abs(z+.13)<.05)&(ax<.25); return r
def losangos(a,z,p): u=(a+z)/p; w=(a-z)/p; return np.minimum(np.abs(u-np.round(u)),np.abs(w-np.round(w)))*p/1.414
C3='spine_03'
# ---- tronco
o=funde([es((0,-.015,1.33),(.225,.142,.19)),*[es((q*.098,.052,1.365),(.118,.088,.092)) for q in(-1,1)],*[es((q*.15,-.03,1.28),(.09,.115,.17)) for q in(-1,1)],es((0,-.045,1.46),(.2,.08,.07)),*[es((q*.27,-.062,1.425),(.105,.1,.1)) for q in(-1,1)],es((0,.0,1.13),(.182,.138,.16)),es((0,0,1.03),(.19,.148,.1))],.010,6)
v=vs(o); n=ns(o); a=np.arctan2(v[:,0],v[:,1])*.2; fr=(n[:,1]>.12); mx=.105+.045*ss(v[:,2],1.12,1.42); tab=fr*(1-ss(np.abs(v[:,0]),mx-.006,mx+.006)); d=losangos(a,v[:,2],.105); al=np.abs(np.abs(v[:,0])-.178)<.024; al=al&(v[:,2]>1.2)
v+=n*((tab*.012)-(1-tab)*.009*np.exp(-(d/.010)**2)*(~al)+al*.014+tab*.004*np.sin(v[:,0]*55+v[:,2]*18)*ss(-v[:,2],-1.26,-1.1))[:,None]; poe_(o,v)
def cor(c,q):
    ax=np.abs(c[:,0]); m_=.105+.045*ss(c[:,2],1.12,1.42); t=(q[:,1]>.1)&(ax<m_); r=np.where(losangos(np.arctan2(c[:,0],c[:,1])*.2,c[:,2],.105)<.006,1,0); r=np.where(t,2,r); r=np.where(t&(ax>m_-.024),3,r)
    r=np.where(t&flor(c[:,0]/.19,(c[:,2]-1.172)/.19),4,r); s=(np.abs(ax-.178)<.024)&(c[:,2]>1.2); r=np.where(s,5,r); return np.where(s&(np.abs(np.abs(ax-.178)-.021)<.004),6,r)
pinta(o,['azule','azull','azul','creme','ouro','couro','couroe'],cor); pesa(o,tor_pesos(vs(o)))
for q in(-1,1): P(es((q*.178,.148,1.4),(.017,.012,.017),n=12),C3,'ouroc'); P(es((q*.178,-.142,1.4),(.015,.012,.015),n=12),C3,'ouro')
# ---- cinto, fivela, bolsa
def aro(z0,z1,rx,ry,m,b,esp=.0,n=40):
    o=co((0,0,z0),(0,0,z1),1,1,n); o.scale=(rx,ry,1); return P(o,b,m)
aro(.985,1.055,.212,.172,'couro','pelvis'); aro(.982,.992,.217,.177,'couroe','pelvis'); aro(1.048,1.058,.217,.177,'couroe','pelvis')
F_=liga([cx((0,.183,1.02+s*.038),(.1,.022,.014),b=.004) for s in(-1,1)]+[cx((s*.045,.183,1.02),(.014,.022,.09),b=.004) for s in(-1,1)]+[cx((.012,.187,1.02),(.07,.014,.012),b=.003)]); P(F_,'pelvis','ouro'); P(cx((-.1,.172,1.02),(.03,.02,.086),(0,0,.42),.005),'pelvis','couroe')
b_=funde([cx((-.2,.125,.92),(.125,.085,.14),(0,0,.75),.03)],.008,3); pinta(b_,['couro','couroe'],lambda c,q:np.where(c[:,2]<.862,1,0)); P(b_,'pelvis'); f_=funde([cx((-.206,.13,.965),(.135,.1,.07),(0,0,.75),.025),es((-.222,.158,.935),(.045,.03,.035))],.007,3); pinta(f_,['couroe','couro'],lambda c,q:np.where((c[:,2]>.95)|(q[:,2]>.5),1,0)); P(f_,'pelvis'); P(es((-.24,.176,.93),(.014,.012,.014),n=12),'pelvis','ouroc')
# ---- saiote matelassê: acompanha as coxas
def grade(nu,nv,fn,fecha=False):
    U,V=np.meshgrid(np.linspace(0,1,nu+1),np.linspace(0,1,nv+1)); p=fn(U,V); W=nu+1; f=[(j*W+i,j*W+i+1,(j+1)*W+i+1,(j+1)*W+i) for j in range(nv) for i in range(nu)]
    me=bpy.data.meshes.new('gr'); me.from_pydata([tuple(q) for q in p.reshape(-1,3)],[],f); o=bpy.data.objects.new('gr',me); sc.collection.objects.link(o); o['uv']=1; return o,U,V
def saia(U,V):
    t=U*math.tau; rx=.2+.088*V**.7; ry=.162+.096*V**.7; k=.013*V*np.sin(t*9)+.006*V*np.sin(t*17+1); a=t*.22; d=losangos(a,V*.3,.105); k=k-.007*np.exp(-(d/.009)**2)*(V<.9)+.012*(V>.9); return np.stack([np.sin(t)*(rx+k),np.cos(t)*(ry+k),1.0-.29*V],-1)
o,U,V=grade(150,44,saia); fu,fv=[(k[:-1,:-1]+k[1:,1:]).ravel()/2 for k in(U,V)]
pinta(o,['azule','azull','creme'],lambda c,q:np.where(fv>.9,2,np.where(losangos(fu*math.tau*.22,fv*.3,.105)<.006,1,0))); s_=o.modifiers.new('s','SOLIDIFY'); s_.thickness=.012
v=vs(o); t=V.ravel(); lx=ss(v[:,0],-.13,.13); k=.74*ss(t,.05,.9); pesa(o,{'pelvis':1-k,'thigh_l':k*(1-lx),'thigh_r':k*lx})
TB=bpy.data.objects.new('tb',None); sc.collection.objects.link(TB); TB.location=(0,.18,.99); bpy.context.view_layer.update()
for q_ in(-1,1):   # as duas abas da frente
    def aba(U,V): x=q_*(.006+U*(.128+.012*V)); return np.stack([x,.186+.03*V-.9*x*x+.006*np.sin(U*7+V*3)*V,1.0-(.385+.0*U)*V],-1)
    o,U,V=grade(26,56,aba); fu,fv=[(k[:-1,:-1]+k[1:,1:]).ravel()/2 for k in(U,V)]; pinta(o,['azul','creme','azull'],lambda c,q:np.where((fu<.13)|(fu>.84)|(fv>.93),1,0)); s_=o.modifiers.new('s','SOLIDIFY'); s_.thickness=.014
    bpy.context.view_layer.update(); w=o.matrix_world.copy(); o.parent=TB; o.matrix_parent_inverse=TB.matrix_world.inverted(); o.matrix_world=w
# ---- lenço em dobras
o=funde([to((0,-.005,1.5),.098,.038,(1.12,1.05,1),(.1,0,0)),to((0,.012,1.468),.122,.038,(1.12,1.02,1),(-.16,.05,0)),to((0,.012,1.45),.13,.027,(1.1,1.02,1),(-.26,-.05,0)),es((.0,.12,1.435),(.06,.035,.03))],.009,3)
v=vs(o); n=ns(o); a=np.arctan2(v[:,0],v[:,1]); v+=n*(.0075*np.sin(a*7+v[:,2]*85))[:,None]; poe_(o,v); pinta(o,['creme','cremee'],lambda c,q:np.where(np.sin(np.arctan2(c[:,0],c[:,1])*7+c[:,2]*85)<-.62,1,0)); P(o,C3)
# ---- calça com dobras
L=[es((0,0,.93),(.17,.13,.1))]
for x in(-.125,.125): L+=[co((x*.92,.0,.97),(x,.0,.56),.118,.086),es((x,.035,.78),(.092,.085,.17)),es((x*1.08,-.03,.8),(.09,.09,.15)),co((x,0,.6),(x,-.015,.28),.088,.084),es((x,-.045,.4),(.08,.075,.13)),es((x,0,.54),(.086,.086,.08))]
o=funde(L,.011,5); v=vs(o); n=ns(o); x0=np.where(v[:,0]<0,-.125,.125); a=np.arctan2(v[:,0]-x0,v[:,1]); z=v[:,2]; k=.012*np.sin(z*95+a*1.6)*np.exp(-((z-.53)/.1)**2)+.009*np.sin(z*60+a*2.2)*np.exp(-((z-.86)/.09)**2)+.006*np.sin(a*4+z*22); v+=n*(k-.016*ss(z,.66,.76)*(1-ss(z,.98,1.02)))[:,None]; poe_(o,v)
pinta(o,['calca','calcae'],lambda c,q:np.where((np.sin(c[:,2]*95+np.arctan2(c[:,0]-np.where(c[:,0]<0,-.125,.125),c[:,1])*1.6)<-.72)&(np.abs(c[:,2]-.53)<.13)|(np.abs(np.abs(c[:,0])-.243)<.007)&(c[:,2]<.86)&(np.abs(c[:,1])<.02),1,0)); lx=ss(v[:,0],-.03,.03); h=1-ss(z,.86,1.0); c_k=1-ss(z,.46,.6)
pesa(o,{'pelvis':1-h,'thigh_l':h*(1-c_k)*(1-lx),'thigh_r':h*(1-c_k)*lx,'calf_l':h*c_k*(1-lx),'calf_r':h*c_k*lx})
def lamina(cen,rad,rot,p0,p1,a0,a1,nomes,esp=.016,lab=.0,nu=40,nv=20,fr=.8):   # placa curva de armadura, com beirada virada
    R=Matrix.Rotation(rot[1],3,'Y')@Matrix.Rotation(rot[0],3,'X'); R=np.array(R)
    def f(U,V): p=p0+(p1-p0)*V; a=a0+(a1-a0)*U; b=1+lab*ss(V,fr-.06,fr+.04); q=np.stack([np.sin(p)*np.cos(a)*rad[0]*b,np.sin(p)*np.sin(a)*rad[1]*b,np.cos(p)*rad[2]*b],-1); return q@R.T+np.array(cen)
    o,U,V=grade(nu,nv,f); fv=((V[:-1,:-1]+V[1:,1:])/2).ravel(); pinta(o,nomes,lambda c,q:np.where(fv>fr,1,0)); s_=o.modifiers.new('s','SOLIDIFY'); s_.thickness=esp; s_.offset=1; return o
for sg,l in((-1,'_l'),(1,'_r')):
    X=lambda x,y=0,z=0:(sg*(x+.085),-.07+y,1.44+z); cl='clavicle'+l; up_,lo_='upperarm'+l,'lowerarm'+l
    def ax_(v): return sg*v[:,0]-.085
    def an_(v): return np.arctan2(v[:,1]+.07,v[:,2]-1.44)
    # manga azul e barra de malha de ferro
    o=funde([co(X(.17),X(.35),.094,.1),es(X(.21),(.1,.098,.1))],.009,3); v=vs(o); n=ns(o); d=losangos(an_(v)*.1,ax_(v),.07); v-=n*(.008*np.exp(-(d/.008)**2))[:,None]; poe_(o,v); pinta(o,['azule','azull'],lambda c,q:np.where(losangos(an_(c)*.1,ax_(c),.07)<.006,1,0)); w=.45*(1-ss(ax_(v),.17,.27)); pesa(o,{cl:w,up_:1-w})
    o=funde([co(X(.325),X(.392),.107,.112)],.007,1); pinta(o,['malha','aco','acoc'],lambda c,q:np.where(((np.round(an_(c)*.11/.013)+np.round(ax_(c)/.013)).astype(int)%2)==0,1,np.where(ax_(c)>.386,2,0))); P(o,up_)
    # camisa arregaçada
    o=funde([es(X(.42),(.08,.092,.092)),es(X(.475),(.062,.098,.096)),to(X(.515),.07,.03,(1,1,1),(0,math.pi/2,0))],.009,3); v=vs(o); n=ns(o); f=np.sin(ax_(v)*105+np.sin(an_(v)*3)*1.3); v+=n*(.008*f)[:,None]; poe_(o,v); pinta(o,['creme','cremee'],lambda c,q:np.where(np.sin(ax_(c)*105+np.sin(an_(c)*3)*1.3)<-.7,1,0)); w=ss(ax_(v),.4,.5); pesa(o,{up_:1-w,lo_:w})
    # antebraço e braçadeira de couro
    o=funde([es(X(.55,.0,.0),(.085,.066,.064)),es(X(.56,.02,.012),(.07,.05,.05)),co(X(.5),X(.77),.062,.043)],.009,4); pinta(o,['pele'],lambda c,q:0*c[:,0]); P(o,lo_)
    o=funde([co(X(.575),X(.765),.076,.056)],.007,2); v=vs(o); n=ns(o); v+=n*(.004*np.sin(ax_(v)*120+an_(v)*2))[:,None]; poe_(o,v); pinta(o,['couro','couroe'],lambda c,q:np.where((np.abs(ax_(c)-.625)<.009)|(np.abs(ax_(c)-.7)<.009)|(ax_(c)<.583)|(ax_(c)>.756)|(np.sin(ax_(c)*120+an_(c)*2)<-.93),1,0)); P(o,lo_)
    [P(cx(X(x,.066-.1*(x-.6),.02),(.026,.012,.026),b=.004),lo_,'ouro') for x in(.625,.7)]
    # ombreira em três lâminas
    cc=(sg*.31,-.058,1.44); rt=(0,sg*.5,0)
    P(lamina((sg*.33,-.058,1.385),(.126,.142,.12),rt,1.0,1.75,0,math.tau,['aco','acoc'],lab=.05),cl); P(lamina((sg*.318,-.058,1.412),(.14,.154,.118),rt,.9,1.55,0,math.tau,['aco','acoc'],lab=.05),cl); P(lamina((sg*.292,-.058,1.45),(.152,.164,.108),rt,.0,1.2,0,math.tau,['aco','acoc'],lab=.09,fr=.86),cl)
    for a_ in(.5,1.57,2.64,-.6,-1.57,-2.5): q=Matrix.Rotation(rt[1],3,'Y')@Vector((math.sin(1.0)*math.cos(a_)*.164,math.sin(1.0)*math.sin(a_)*.176,math.cos(1.0)*.122))+Vector((sg*.292,-.058,1.45)); P(es(q,(.011,.011,.011),n=8),cl,'ouroc')
    # joelheira
    x=sg*.125
    o=funde([es((x,.055,.545),(.072,.05,.085)),es((x,.085,.545),(.022,.03,.075))],.007,2); pinta(o,['aco','acoc'],lambda c,q:np.where((((c[:,0]-x)/.072)**2+((c[:,2]-.545)/.085)**2>.62)|(np.abs(c[:,0]-x)<.007),1,0)); P(o,'calf'+l)
    P(to((x,.0,.545),.09,.014,(1,1,1.5)),'calf'+l,'couro'); [P(es((x+s*.075,.055,.545),(.013,.013,.013),n=8),'calf'+l,'ouroc') for s in(-1,1)]
    # bota
    o=funde([co((x,-.022,.36),(x,-.036,.12),.1,.074),es((x,-.03,.1),(.072,.082,.07)),es((x,.03,.06),(.066,.12,.055)),es((x,.115,.047),(.068,.085,.045)),cx((x,-.06,.025),(.1,.09,.05),b=.02),cx((x,.05,.014),(.128,.27,.028),b=.014)],.0085,3); v=vs(o); n=ns(o); k=.009*np.sin(v[:,2]*80+v[:,1]*30)*np.exp(-((v[:,2]-.17)/.09)**2); v+=n*k[:,None]; poe_(o,v)
    pinta(o,['couro','couroe','preto'],lambda c,q:np.where(c[:,2]<.022,2,np.where((np.sin(c[:,2]*80+c[:,1]*30)<-.75)&(np.abs(c[:,2]-.17)<.1)|(np.abs(c[:,2]-.036)<.007)|(np.abs(c[:,1]-.105)<.006)&(c[:,2]>.05),1,0)))
    f=1-ss(v[:,2],.07,.16); b_=f*ss(v[:,1],.06,.13); pesa(o,{'calf'+l:1-f,'foot'+l:f-b_,'ball'+l:b_})
    def cano(U,V): a=U*math.tau; r=.103+.024*V+.005*np.sin(a*5+1)*V+.004*np.sin(a*3+V*9); return np.stack([x+np.sin(a)*r,-.018+np.cos(a)*r*1.02,.4-.125*V],-1)
    o,U,V=grade(48,14,cano); fv=((V[:-1,:-1]+V[1:,1:])/2).ravel(); fu=((U[:-1,:-1]+U[1:,1:])/2).ravel(); pinta(o,['couroc','couroe','couro'],lambda c,q:np.where((fv>.9)|(fv<.07),1,np.where(np.sin(fu*31+fv*4)<-.8,2,0))); s_=o.modifiers.new('s','SOLIDIFY'); s_.thickness=.014; P(o,'calf'+l)
# ---- cabeça (arte do dono em 4 vistas, 27/dez): rosto largo e aberto, cabelo em blocos facetados
H='Head'; HZ=.055; HK=1.2; PIV=Vector((0,.01,1.6)); PV=np.array(PIV)
def cab_(o): poe_(o,(vs(o)-PV)*HK+PV+np.array((0,0,HZ))); return P(o,H)
o=funde([co((0,-.015,1.46),(0,.0,1.68),.09,.08),es((0,-.02,1.44),(.12,.07,.05))],.01,3); pinta(o,['pele'],lambda c,q:0*c[:,0]); P(o,'neck_01')
o=funde([es((0,-.005,1.75),(.094,.108,.1)),cx((0,.035,1.722),(.156,.135,.135),b=.035),cx((0,.035,1.645),(.16,.13,.085),b=.028),cx((0,.07,1.606),(.1,.085,.055),b=.022),cx((0,.098,1.746),(.142,.032,.022),b=.009),co((0,.1,1.748),(0,.146,1.688),.012,.022,4),cx((0,.124,1.684),(.044,.034,.018),b=.007),cx((0,.103,1.642),(.066,.022,.016),b=.007),*[cx((q*.055,.082,1.69),(.05,.05,.03),b=.012) for q in(-1,1)],*[es((q*.094,-.002,1.695),(.018,.028,.036)) for q in(-1,1)]],.0062,2)
def rosto(c,q):
    x,y,z=c.T; ax=np.abs(x); f=y>.05; e=ax-.042; r=np.zeros(len(x),int)
    r=np.where(f&(np.abs(e)<.026)&(np.abs(z-1.7165)<.0135),1,r); r=np.where(f&(np.abs(e+.002)<.0125)&(np.abs(z-1.7165)<.0135),2,r); r=np.where(f&(np.abs(e)<.031)&(z>1.728)&(z<1.7365),3,r)
    l_=(np.abs(q[:,0])>.45)&(y>.062)&(ax>.05); r=np.where(l_&(y<.105)&(np.abs(z-1.7165)<.015),1,r); r=np.where(l_&(y>.08)&(y<.1)&(np.abs(z-1.7165)<.015),2,r); r=np.where(l_&(y<.108)&(z>1.7295)&(z<1.739),3,r)
    r=np.where(f&(np.abs(z-(1.6405+.35*np.maximum(0,ax-.022)))<.0045)&(ax<.036),4,r); return r
pinta(o,['pele','branco','olho','preto','boca'],rosto); cab_(o)
for q in(-1,1):
    b_=cx((q*.043,.108,1.7475),(.064,.024,.0165),(0,-q*.2,0),.004); pinta(liga([b_]),['sob'],lambda c,n:0*c[:,0]); cab_(bpy.context.object)
    b_=cx((q*.083,.03,1.705),(.012,.03,.06),b=.004); pinta(liga([b_]),['barba'],lambda c,n:0*c[:,0]); cab_(bpy.context.object)
b_=funde([co((0,.112,1.628),(0,.128,1.572),.024,.012,5),co((0,.1,1.6),(0,.124,1.574),.05,.018,5)],.006,1); pinta(b_,['barba'],lambda c,q:0*c[:,0]); cab_(b_)
CEN=Vector((0,-.02,1.72)); MECHAS=[]
def fio_c(pts,w,t,m='cab',solto=0):   # mecha em bloco: telhado de duas águas que acompanha a cabeça e fecha em ponta
    pts=[Vector((p[0]*.89,CEN.y+(p[1]-CEN.y)*.93,CEN.z+(p[2]-CEN.z)*(.93 if p[2]>CEN.z else 1))) for p in pts]; w=[a*.88 for a in w]; t=[a*.66 for a in t]; V=[]; F=[]; n=len(pts)
    for i,p in enumerate(pts):
        d=(pts[min(n-1,i+1)]-pts[max(0,i-1)]).normalized(); r=p-CEN; r=(r-d*r.dot(d)).normalized(); s=d.cross(r); a=w[i]/2; h=t[i]
        V+=[p-s*a-r*h*.5,p-s*a*.92+r*h*.35,p+s*a*.12+r*h,p+s*a*.95+r*h*.2,p+s*a-r*h*.5]
    for i in range(n-1):
        for k in range(5): F.append((i*5+k,i*5+(k+1)%5,(i+1)*5+(k+1)%5,(i+1)*5+k))
    F+=[tuple(range(4,-1,-1)),tuple(range((n-1)*5,n*5))]; me_=bpy.data.meshes.new('blc'); me_.from_pydata([tuple(v) for v in V],[],F); o=bpy.data.objects.new('blc',me_); sc.collection.objects.link(o)
    bpy.ops.object.select_all(action='DESELECT'); o.select_set(True); bpy.context.view_layer.objects.active=o; bpy.ops.object.mode_set(mode='EDIT'); bpy.ops.mesh.select_all(action='SELECT'); bpy.ops.mesh.normals_make_consistent(inside=False); bpy.ops.object.mode_set(mode='OBJECT')
    pinta(o,[m],lambda c,q:0*c[:,0]); me_.polygons.foreach_set('use_smooth',np.zeros(len(me_.polygons),bool)); cab_(o); MECHAS.append((o,solto)); return o
MIX=dict(cab=('cab','cab2','cabc'),cab2=('cab2','cab','cab2'),cabc=('cabc','cab','cab2'))
def bloco_c(pts,w,t,m='cab',solto=0,nf=3):   # cada bloco vira 3 mechas finas, um pouco separadas na ponta e de comprimentos diferentes
    P0=[Vector(p) for p in pts]; n=len(P0)
    for k in range(nf):
        u=(k-(nf-1)/2)/nf; L=[]; g=len(MECHAS)
        for i,p in enumerate(P0):
            d=(P0[min(n-1,i+1)]-P0[max(0,i-1)]).normalized(); r=p-CEN; r=(r-d*r.dot(d)).normalized(); s_=d.cross(r); v=i/(n-1); larg=max(w[i],.05 if i==n-1 else 0)
            L.append(p+s_*(u*larg*(.95+.45*v*v)+.004*math.sin(g*1.7+i*1.3))+r*(.006*((g*7)%3-1)))
        c=[1,.86,.95][g%3]; L[-1]=L[-2]+(L[-1]-L[-2])*c*1.05
        fio_c(L,[a/nf*(1.3 if i<n-1 else 1) for i,a in enumerate(w)],[a*.8 for a in t],MIX[m][k%3],solto)
bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=2,radius=1,location=(0,-.045,1.765)); o=bpy.context.object; o.scale=(.1,.106,.1); pinta(liga([o]),['cab2'],lambda c,q:0*c[:,0]); o=bpy.context.object; o.data.polygons.foreach_set('use_smooth',np.zeros(len(o.data.polygons),bool)); cab_(o)
for x_,m_,e_ in((-.066,'cab',-.008),(.066,'cab',-.008),(.0,'cabc',.012)):   # topo: três blocos da testa para trás
    bloco_c([(x_*.5+.01,.098-abs(x_)*.25,1.816+e_*.5),(x_*.9,.062,1.862+e_),(x_*1.2,-.03,1.872+e_*1.4),(x_*1.35,-.12,1.812+e_),(x_*1.3,-.16,1.73),(x_*1.25,-.16,1.68)],[.045,.09,.108,.11,.1,.06],[.022,.046,.05,.05,.04,.015],m_)
for q in(-1,1):
    bloco_c([(q*.052,.082,1.83),(q*.1,.046,1.808),(q*.138,-.002,1.752),(q*.16,-.034,1.69),(q*.186,-.032,1.648),(q*.176,-.045,1.618)],[.035,.072,.088,.092,.075,.015],[.03,.05,.055,.052,.045,.01],'cabc' if q<0 else 'cab')   # moldura do rosto
    bloco_c([(q*.108,-.02,1.812),(q*.14,-.075,1.765),(q*.158,-.108,1.7),(q*.168,-.118,1.64),(q*.15,-.128,1.605)],[.05,.095,.1,.085,.02],[.03,.05,.05,.045,.01],'cab2')
    bloco_c([(q*.094,-.04,1.68),(q*.13,-.052,1.625),(q*.176,-.046,1.578),(q*.222,-.036,1.54),(q*.226,-.036,1.522)],[.075,.095,.095,.07,.012],[.035,.05,.05,.04,.01],'cab')   # ponta que abre no ombro
    bloco_c([(q*.08,-.07,1.64),(q*.108,-.08,1.565),(q*.148,-.076,1.505),(q*.176,-.07,1.468)],[.07,.085,.075,.015],[.035,.045,.04,.01],'cab2')
    bloco_c([(q*.06,-.14,1.72),(q*.095,-.155,1.635),(q*.146,-.165,1.565),(q*.196,-.17,1.52),(q*.2,-.17,1.505)],[.085,.105,.1,.07,.012],[.035,.05,.048,.04,.01],'cab' if q<0 else 'cabc')
bloco_c([(0,-.155,1.7),(0,-.178,1.615),(0,-.188,1.535),(0,-.186,1.462)],[.1,.12,.105,.015],[.035,.05,.046,.01],'cab')
# ---- punho fechado no cabo e mão aberta (posicionados quadro a quadro)
MAO={}
def forma_mao(l,aberta):
    if aberta:
        L=[es((-.03,0,0),(.05,.022,.042)),co((.045,0,0),(-.01,0,0),.036,.036)]+[co((-.06,0,z),(-.115+.012*abs(z)/.03,-.012,z*1.2),.0125,.009,8) for z in(-.033,-.011,.011,.033)]+[co((-.02,.0,.035),(-.055,-.012,.075),.014,.01,8)]
        o=funde(L,.0065,1); poe_(o,vs(o)*np.array((1.3,1.7,1.45))); pinta(o,['couroe','pele'],lambda c,q:np.where(c[:,0]<-.07,1,0))
    else:
        L=[es((.03,0,0),(.045,.044,.054)),co((.075,0,0),(.03,0,0),.04,.044)]+[to((0,0,z),.041,.0155,(1,1,1)) for z in(-.039,-.013,.013,.039)]+[co((.03,.03,.05),(-.02,.045,.052),.016,.013,8)]
        o=funde(L,.0065,1); pinta(o,['couroe','pele','couro'],lambda c,q:np.where((c[:,0]<-.016)&(np.abs(c[:,2])<.055),1,np.where(np.abs(np.abs(c[:,2])%.026)<.004,2,0)))
    return o
for l in('_l','_r'): MAO[l]=(forma_mao(l,0),forma_mao(l,1))
#@@
Q(co((0,0,-.3),(0,0,.68),.026,.026,14),'mad')
o=funde([co((0,0,-.3),(0,0,.66),.0275,.0275,14)],.006,0); pinta(o,['mad','made'],lambda c,q:np.where(np.sin(np.arctan2(c[:,0],c[:,1])*3+c[:,2]*9+np.sin(c[:,2]*23))<-.75,1,0)); T_G=o; bpy.context.view_layer.update(); o.parent=G
def Qp(o): o.parent=G
o=funde([co((0,0,-.2),(0,0,.02),.031,.031,14)],.006,0); v=vs(o); pinta(o,['couro','couroe'],lambda c,q:np.where(np.sin(c[:,2]*150+np.arctan2(c[:,0],c[:,1]))<-.3,1,0)); Qp(o)
Q(es((0,0,-.33),(.045,.045,.04)),'aco'); Q(co((0,0,-.31),(0,0,-.27),.042,.034,12),'acoc'); Q(co((0,0,.52),(0,0,.6),.036,.05,12),'aco'); Q(to((0,0,.53),.038,.01),'acoc'); Q(to((0,0,.62),.052,.014),'acoc'); Q(co((0,0,.6),(0,0,.68),.05,.075,8),'aco')
def bloco(cen,d,b,seg=1): o=cx(cen,d,b=b); o.modifiers['b'].segments=seg; return o
o=funde([bloco((0,0,.8),(.36,.25,.255),.05)],.0075,0); pinta(o,['aco','preto','acoc'],lambda c,q:np.where((np.abs(q[:,1])>.7)&flor(c[:,0]/.23,(c[:,2]-.8)/.235),1,0)); Qp(o)
for s in(-1,1):
    Qp(pinta(liga([bloco((s*.2,0,.8),(.1,.285,.29),.06)]),['aco'],lambda c,q:0*c[:,0])); Qp(pinta(liga([bloco((s*.145,0,.8),(.022,.3,.305),.062)]),['acoc'],lambda c,q:0*c[:,0])); Qp(pinta(liga([bloco((s*.256,0,.8),(.014,.23,.235),.05)]),['acoc'],lambda c,q:0*c[:,0]))
    for y in(-1,1):
        for z in(-1,1): Q(es((s*.2,y*.143,.8+z*.055),(.011,.007,.011),n=8),'acoc')
Q(co((0,0,.925),(0,0,.965),.07,.045,8),'acoc')
CP.hide_render=True
