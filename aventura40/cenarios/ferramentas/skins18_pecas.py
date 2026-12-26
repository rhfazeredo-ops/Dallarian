cla=lambda b:b.startswith('clavicle'); bra=lambda b:b.startswith(('upperarm','lowerarm','hand')); per=lambda b:b.startswith(('thigh','calf','foot','ball'))
SK18={}
# ---------- Vaelor: Senhor do Eclipse
SK18['vaez']=dict(cores="tunica=(48,42,58),tunica2=(34,30,44),capa=(48,42,58),capa2=(84,48,150),barra=(206,150,60),rubro=(48,42,58),calca=(48,42,58),couro=(52,44,58),couroc=(70,60,78),couroe=(36,30,42),creme=(196,180,220),ouro=(214,156,58),ouroc=(246,200,98),gema=(56,100,246),magenta=(104,62,184),orbe=(28,18,50),orbec=(120,84,255),laco=(84,48,150),estr=(206,178,255),noite=(74,42,140)",bri=('orbec','estr'),
 tira=lambda n,b,m,w: 31<=n<=41 or b.endswith('_l') and cla(b) and m in('rubro','ouro','ouroc','gema') or b.startswith('upperarm') and m in('capa','capa2','barra'),
 pinta=lambda n,b,m,w: 'pele' if b.startswith('upperarm') and m=='tunica' or b.startswith('lowerarm') and m=='tunica' or b.startswith('hand') else None,
 add='''
for sg in(-1,1):
    c=cl_(sg); PQ(es((sg*.3,-.05,1.5),(.17,.15,.06),(0,sg*.12,0)),'tunica',c); PQ(to((sg*.31,-.05,1.475),.145,.016,(1.1,.95,1),(0,sg*.12,0)),'ouro',c); PQ(es((sg*.26,-.05,1.545),(.12,.12,.05)),'tunica',c)
    CV([(sg*.3,-.05,1.5),(sg*.46,-.05,1.5),(sg*.57,-.05,1.6),(sg*.57,-.05,1.74),(sg*.5,-.05,1.84)],[.05,.075,.062,.04,.004],'tunica',c); CV([(sg*.34,-.02,1.455),(sg*.48,-.02,1.46),(sg*.605,-.02,1.58),(sg*.605,-.02,1.74),(sg*.52,-.03,1.85)],[.02,.024,.024,.018,.004],'ouro',c)
    [PQ(to((sg*.5,-.05,1.4-.045*k),.02,.008,(1,1,1.2),(math.pi/2,(k%2)*1.3,0)),'ouro',c) for k in range(3)]
    faixa(S3,(sg*.5,-.06,1.28),sg*.35,.62,.1,.24,'noite','ouro',.75,.05,.16,'estr'); PQ(es((sg*.36,-.02,1.86),(.062,.062,.062)),'preto',c); PQ(to((sg*.36,-.02,1.86),.078,.016,(1,1,1),(1.0,.3,0)),'orbec',c); PQ(to((sg*.36,-.02,1.86),.08,.01,(1,1,1),(1.9,-.4,0)),'capa2',c)
    CV([(sg*.42,.015,1.47),(sg*.46,.02,1.42),(sg*.5,.015,1.47)],[.006,.012,.005],'magenta','upperarm'+lado(sg))
PQ(es((0,.165,1.13),(.05,.03,.05)),'gema',S1); PQ(to((0,.16,1.13),.055,.014,(1,1,1),(math.pi/2,0,0)),'ouroc',S1); PQ(to((0,0,1.1),.185,.03,(1.05,.82,1)),'capa2',S1)
HD(to((0,.0,1.79),.108,.009,(1,1.03,1),(.1,0,0)),'ouro'); HD(es((0,.118,1.79),(.018,.012,.018)),'gema')
''',fim='''
CP.hide_render=True
for p_ in SME.polygons:
    i,j=p_.index%NC,p_.index//NC; a=min(i,NC-1-i)
    if j<NR-1: p_.material_index=(4 if j%4 else 3) if a<=1 else 2 if a==2 else 1 if a%5==4 else 0
''')
# ---------- Vaelor: Arauto do Dragão
SK18['vaed']=dict(cores="tunica=(136,26,46),tunica2=(98,18,36),capa=(48,206,240),capa2=(66,46,86),barra=(238,172,52),rubro=(66,46,86),calca=(120,26,44),couro=(92,58,50),couroe=(66,42,44),creme=(232,220,204),gema=(48,206,240),magenta=(232,220,204),orbe=(168,120,226),orbec=(224,214,250),roxo=(66,46,86),tinta=(52,82,130)",
 tira=lambda n,b,m,w: 31<=n<=41 or cla(b) and m in('rubro','ouro','ouroc','gema','capa') and b.endswith('_l') or b.startswith('upperarm') and m in('capa','capa2','barra') or n==12 or n==13,
 pinta=lambda n,b,m,w: 'pele' if b in('upperarm_l',) and m=='tunica' else 'roxo' if b.startswith('spine') and m=='tunica' else 'roxo' if b=='upperarm_r' else 'couroe' if b.startswith('hand') else None,
 add='''
sg=1; c='clavicle_r'
PQ(es((.32,-.05,1.5),(.17,.16,.1),(0,.3,0)),'ouro',c); PQ(es((.4,-.03,1.42),(.12,.14,.08),(0,.6,0)),'ouro',c); PQ(co((.36,.03,1.5),(.58,.1,1.38),.1,.035,10),'ouro',c); PQ(co((.42,.05,1.42),(.55,.09,1.3),.05,.01,8),'ouroc',c); PQ(es((.4,.09,1.535),(.075,.045,.035),(0,.35,0)),'gema',c)
[PQ(co(a,b,r,.004,7),'ouroc',c) for a,b,r in(((.22,-.05,1.56),(.16,-.12,1.76),.045),((.3,-.06,1.57),(.3,-.14,1.74),.042),((.38,-.05,1.55),(.44,-.1,1.7),.04),((.44,-.02,1.5),(.56,-.05,1.6),.036),((.42,-.1,1.42),(.58,-.16,1.44),.04),((.36,.06,1.4),(.44,.12,1.28),.03))]
PQ(es((-.25,-.05,1.45),(.1,.09,.085)),'pele','clavicle_l'); PQ(es((-.1,.075,1.4),(.115,.105,.1)),'pele'); PQ(es((-.15,-.03,1.45),(.1,.1,.07)),'pele')
for k in range(3): CV([(-.3-.05*k,.0,1.5),(-.33-.05*k,.025,1.46),(-.3-.05*k,.02,1.41)],[.004,.013,.004],'tinta','upperarm_l' if k else 'clavicle_l')
CV([(.13,.05,1.52),(.02,.175,1.36),(-.09,.15,1.22)],[.016]*3,'ouro'); PQ(to((-.6,-.07,1.44),.085,.016,(1,1,1),(0,math.pi/2,0)),'ouro','lowerarm_l')
for r_ in(0,1):
    for i in range(13):
        a=i*math.tau/13+.24*r_
        if abs(math.atan2(math.sin(a-math.pi/2),math.cos(a-math.pi/2)))<.3: continue
        pe((math.cos(a)*(.16+.03*r_),math.sin(a)*(.135+.03*r_),1.03-.08*r_),(math.cos(a)*(.235+.035*r_),math.sin(a)*(.2+.035*r_),.87-.1*r_),.062,'ouro' if (i+r_)%2 else 'ouroc','pelvis')
''',fim='''
CP.hide_render=True
for p_ in SME.polygons:
    i,j=p_.index%NC,p_.index//NC; a=min(i,NC-1-i)
    if j<NR-2: p_.material_index=(3 if a==0 and j in(5,6,NR-4) else 4) if a<=1 else 2 if a==2 else 1 if a%5==4 else 0
''')
# ---------- Fenric Estelar: Caçador das Constelações
SK18['fene']=dict(cores="pano=(70,56,184),pano2=(108,30,60),gema=(64,140,255),ferro=(76,56,176),ferroc=(242,182,66),pelo=(242,230,206),pelo2=(210,190,162),tufo=(242,230,206),tufo2=(210,190,162),couro=(120,72,52),couroe=(84,50,42),calca=(116,38,64),luz=(236,236,255),aco=(216,224,244),estr=(255,232,150)",bri=('estr',),
 tira=lambda n,b,m,w: 14<=n<=19 or 234<=n<=239 or b=='clavicle_l' and m in('ferro','ferroc','gema') or m=='marca',
 pinta=lambda n,b,m,w: 'aco' if b.startswith('hand') and m=='gema' or b.startswith('hand') and m=='ferroc' and abs(w.x)>.95 else 'ferro' if b=='spine_03' and m=='pele' and w.z<1.47 else 'couro' if b=='spine_01' and m=='pele' else 'calca' if b.startswith('upperarm') and m=='pele' else 'pele' if b.startswith(('foot','ball')) else 'couro' if b.startswith('calf') and m in('ferro',) else 'couroe' if b.startswith('calf') and m=='ferroc' and w.z<.3 else None,
 add='''
estr(0,.2,1.37,.12,'ferroc'); PQ(es((0,.215,1.37),(.03,.02,.03)),'gema'); [CV([(q*.02,.18,1.24),(q*.12,.15,1.25),(q*.2,.05,1.32)],[.013]*3,'ferroc') for q in(-1,1)]
[PQ(es(p,(.011,.01,.011)),'estr') for p in((-.13,.165,1.4),(-.09,.185,1.33),(.1,.185,1.42),(.14,.16,1.35),(.08,.19,1.29))]
for sg in(-1,1):
    cc=cl_(sg); PQ(es((sg*.3,-.05,1.42),(.15,.16,.1),(0,sg*.5,0)),'ferro',cc); PQ(to((sg*.36,-.05,1.38),.135,.016,(1,1.05,1),(0,sg*.95,0)),'ferroc',cc); PQ(es((sg*.12,.12,1.5),(.034,.02,.034)),'ferroc'); 
    h='hand'+lado(sg); estr(sg*.86,.005,1.5,.06,'ferroc',h); PQ(es((sg*.86,.0,1.51),(.026,.022,.026)),'gema',h)
    x=sg*.115; PQ(es((x,.075,.44),(.06,.04,.1)),'ferroc','calf'+lado(sg)); PQ(es((x,.095,.44),(.036,.035,.065)),'gema','calf'+lado(sg))
[T(es(p,(.01,.01,.01)),'estr') for p in((-.03,.236,.86),(.03,.236,.8),(-.01,.236,.73),(.035,.236,.66),(-.02,.236,.6))]
''')
# ---------- Fenric: Espreitador do Crepúsculo (pantera turquesa)
SK18['fenp']=dict(cores="pelo=(84,64,130),pelo2=(56,44,98),pano=(92,50,162),pano2=(62,34,112),gema=(48,210,224),turq=(34,128,140),prata=(204,206,216),prata2=(150,152,170),pena=(80,46,140),couro=(116,70,52),couroe=(80,48,42)",
 tira=lambda n,b,m,w: n in(17,18,49),
 add='''
CV([(-.17,.04,1.18),(-.05,.17,1.3),(.1,.17,1.42),(.2,.04,1.52)],[.024]*4,'couro'); PQ(to((.05,.185,1.4),.03,.01,(1,1,1),(math.pi/2,0,0)),'prata')
PQ(to((0,.0,1.5),.12,.05,(1.0,.95,.7),(.15,0,0)),'pano'); PQ(to((0,.02,1.54),.1,.04,(1.1,1.1,.9),(.2,0,0)),'pano2'); pe((-.03,.14,1.47),(-.06,.18,1.36),.04,'pano')
c='clavicle_r'
PQ(es((.32,-.05,1.49),(.17,.17,.1),(0,.35,0)),'turq',c); PQ(to((.345,-.05,1.455),.165,.02,(1,1.02,1),(0,.4,0)),'prata',c); PQ(es((.42,-.05,1.4),(.13,.15,.08),(0,.75,0)),'turq',c); PQ(to((.455,-.05,1.36),.135,.018,(1,1.05,1),(0,.85,0)),'prata',c); PQ(es((.36,.09,1.47),(.06,.045,.05)),'prata',c); [PQ(es((.36+q*.04,.1,1.52),(.018,.016,.02)),'prata',c) for q in(-1,1)]; PQ(es((.36,.135,1.455),(.025,.02,.02)),'prata2',c); PQ(es((.28,.0,1.6),(.045,.045,.03)),'gema',c)
CV([(.2,-.03,1.53),(.18,-.03,1.63),(.25,-.04,1.74),(.32,-.05,1.83)],[.05,.05,.032,.004],'prata',c); CV([(.4,-.06,1.52),(.5,-.07,1.58),(.56,-.08,1.7)],[.036,.03,.004],'prata',c)
for k in range(9): a=-1.3+k*.33; pe((.44,-.05+math.sin(a)*.1,1.42),(.6-.03*(k%2),-.06+math.sin(a)*.24,1.16+.05*(k%3)),.05,'pena' if k%2 else 'pano',c)
PQ(to((0,0,1.02),.186,.022,(1.05,.85,1)),'couroe','pelvis'); PQ(es((0,.18,1.02),(.066,.04,.066)),'prata','pelvis'); PQ(es((.012,.205,1.03),(.044,.025,.044)),'gema','pelvis')
[pe((q*x,.17-.03*x/.1,1.0),(q*(x+.02),.21-.03*x/.1,.88),.022,'osso','pelvis',6) for q in(-1,1) for x in(.09,.15)]
T(cx((0,.225,.76),(.16,.03,.42)),'prata'); T(cx((0,.235,.765),(.118,.03,.42)),'pano'); ponta(0,.225,.56,.38,.113,'prata'); ponta(0,.237,.57,.43,.083,'pano'); [T(cx((q*.02,.252,z),(.014,.012,.07),(0,q*.5,0),.003),'prata') for q in(-1,1) for z in(.62,.8)]
for sg in(-1,1):
    X=XR(sg); l=lado(sg); PQ(co(X(.56),X(.72),.088,.074),'couroe','lowerarm'+l); PQ(es(X(.64,.0,.075),(.05,.04,.03)),'prata','lowerarm'+l); PQ(es(X(.64,.0,.095),(.032,.028,.022)),'gema','lowerarm'+l); PQ(es(X(.86,.0,.05),(.03,.03,.024)),'gema','hand'+l)
    for k in range(9): a=k*math.tau/9; pe(X(.58,math.cos(a)*.06,math.sin(a)*.06),X(.46,math.cos(a)*.13,math.sin(a)*.13),.045,'tufo' if k%2 else 'tufo2','lowerarm'+l,6)
    x=sg*.115; PQ(es((x,.03,.35),(.085,.07,.16)),'prata','calf'+l); PQ(es((x,.075,.36),(.05,.045,.09)),'turq','calf'+l); PQ(es((x,.112,.38),(.025,.02,.03)),'gema','calf'+l)
    [pe((x+sg*.06,-.03,.46-.06*k),(x+sg*.2,-.09,.36-.09*k),.045,'pena' if k%2 else 'pano','calf'+l) for k in range(3)]
''')
# ---------- Fenric: Xamã da Geada Eterna
SK18['fenx']=dict(cores="pelo=(104,132,186),pelo2=(70,96,154),pano=(36,72,190),pano2=(26,50,140),gema=(66,220,255),gelo=(84,206,248),gelo2=(186,240,255),azulp=(44,86,204),roxo=(92,58,170),laranja=(238,164,58),turq=(36,160,190),barro=(124,82,58),couro=(116,72,52),couroe=(80,50,42),prata=(214,220,234)",bri=('gelo2',),
 tira=lambda n,b,m,w: n in(17,18,49),
 pinta=lambda n,b,m,w: 'gelo' if b.startswith('hand') and m=='osso' else None,
 add='''
for k in range(11): a=(k-5)*.27; L_=.36-.012*abs(k-5)**1.6; HD(co((math.sin(a)*.08,.02-.02*(k%2),1.84+math.cos(a)*.03),(math.sin(a)*(.1+L_),-.04-.05*(k%2),1.84+math.cos(a)*L_),.045,.006,4,False),('azulp','roxo','laranja','turq')[(k*3)%4])
HD(to((0,.0,1.825),.118,.026,(1,1.03,1),(.12,0,0)),'couroe'); [HD(co((math.sin(a)*.115,math.cos(a)*.115,1.8),(math.sin(a)*.135,math.cos(a)*.14,1.875),.022,.012,6),'osso') for a in(-1.2,-.8,-.4,.4,.8,1.2)]; HD(es((0,.135,1.835),(.03,.018,.036)),'gema')
[pe((math.sin(a)*.13,.06+math.cos(a)*.1,1.47),(math.sin(a)*.19,.1+math.cos(a)*.13,1.34+.03*abs(a)),.028,'gelo' if k%2 else 'gelo2',S3,6) for k,a in enumerate((-1.2,-.8,-.4,0,.4,.8,1.2))]; PQ(to((0,.05,1.47),.13,.012,(1,1,1),(-.1,0,0)),'couroe')
c='clavicle_r'
PQ(es((.32,-.05,1.49),(.17,.17,.1),(0,.35,0)),'barro',c); PQ(es((.42,-.05,1.4),(.13,.16,.09),(0,.75,0)),'barro',c); PQ(to((.36,-.05,1.44),.16,.018,(1,1,1),(0,.45,0)),'couroe',c)
CV([(.17,-.04,1.6),(.32,-.04,1.67),(.5,-.03,1.68),(.62,.0,1.58),(.64,.03,1.42)],[.06,.07,.062,.045,.005],'gelo',c); [PQ(to(p,.07,.016,(1,1,1),(0,math.pi/2,0)),'couro',c) for p in((.27,-.04,1.65),(.42,-.035,1.685))]; CV([(.36,.0,1.72),(.5,.03,1.71),(.6,.05,1.6)],[.012,.016,.004],'gelo2',c)
[PQ(co((x,.08,z),(x+.06,.2,z+.03),.034,.004,7),'osso',c) for x,z in((.26,1.52),(.36,1.48),(.45,1.42))]; [pe((x,y,1.38),(x+.02,y+.02,1.2+.03*(k%2)),.034,'gelo2' if k%2 else 'gelo',c,6) for k,(x,y) in enumerate(((.3,.1),(.4,.1),(.5,.04),(.52,-.06),(.48,-.16)))]
[pe((.4,-.05+math.sin(a)*.1,1.36),(.54,-.05+math.sin(a)*.2,1.14),.05,'azulp' if k%2 else 'roxo',c) for k,a in enumerate((-1.2,-.6,0,.6,1.2))]
c='clavicle_l'; PQ(es((-.3,-.05,1.49),(.14,.15,.09),(0,-.35,0)),'barro',c)
for k in range(8): a=-1.2+k*.34; pe((-.32,-.05+math.sin(a)*.08,1.5),(-.46-.05*(k%2),-.06+math.sin(a)*.22,1.74-.06*(k%3)),.05,('azulp','laranja','turq','roxo')[k%4],c)
[pe((-.36-.05*k,.08-.06*k,1.42),(-.38-.05*k,.1-.06*k,1.26),.034,'gelo2' if k%2 else 'gelo',c,6) for k in range(3)]
PQ(to((0,0,1.02),.19,.028,(1.05,.85,1)),'couro','pelvis'); [PQ(es((math.sin(a)*.2,math.cos(a)*.17,1.02),(.022,.018,.026)),'osso','pelvis') for a in(-1.3,-.95,-.6,.6,.95,1.3)]; PQ(es((0,.185,1.02),(.07,.04,.06)),'osso','pelvis'); PQ(es((0,.21,1.02),(.05,.03,.042)),'gema','pelvis')
T(cx((0,.225,.77),(.14,.03,.38)),'prata'); T(cx((0,.235,.775),(.1,.03,.38)),'pano'); ponta(0,.225,.59,.42,.1,'prata'); ponta(0,.237,.6,.47,.071,'pano')
for sg in(-1,1):
    X=XR(sg); l=lado(sg); PQ(co(X(.56),X(.72),.088,.074),'couroe','lowerarm'+l); PQ(es(X(.86,.0,.045),(.05,.05,.03)),'gelo','hand'+l); [PQ(es(X(.62+.05*k,.02,.075),(.018,.03,.02)),'osso','lowerarm'+l) for k in(0,1,2)]
    for k in range(9): a=k*math.tau/9; pe(X(.58,math.cos(a)*.06,math.sin(a)*.06),X(.46,math.cos(a)*.13,math.sin(a)*.13),.045,'pelo' if k%2 else 'pelo2','lowerarm'+l,6)
    x=sg*.115; PQ(co((x,-.01,.46),(x,-.04,.12),.09,.075),'couroe','calf'+l)
    [pe((x+q*.05,.05,.42-.09*k),(x,.1,.34-.09*k),.05,'osso','calf'+l) for q in(-1,1) for k in range(3)]
    for zz,rr in((.46,.12),(.16,.1)):
        for k in range(11): a=k*math.tau/11; pe((x+math.cos(a)*.06,-.02+math.sin(a)*.06,zz+.02),(x+math.cos(a)*rr,-.02+math.sin(a)*rr,zz-.1),.045,'pelo' if k%2 else 'pelo2','calf'+l,6)
''')

# ---------- Aurélia: Guardiã das Escrituras
SK18['aui']=dict(cores="tunica=(176,28,42),tunica2=(126,18,34),painel=(212,146,42),painel2=(54,46,50),capa=(54,46,50),capuz=(54,46,50),manga=(54,46,50),calca=(54,46,50),creme=(250,226,196),gema=(226,30,56),escr=(250,226,196),rubro=(196,34,46),couro=(150,44,38),energia=(255,232,120)",
 tira=lambda n,b,m,w: n in(27,28,30,31) or 32<=n<=33,
 pinta=lambda n,b,m,w: 'painel2' if b.startswith('spine') and m=='tunica' or b=='neck_01' and m=='tunica' else 'ouro' if cla(b) and m in('painel','tunica') else 'ouro' if b.startswith(('calf','foot','ball')) and m in('painel2','calca') and w.z<.5 else 'ouro' if b.startswith('lowerarm') and m=='tunica' else None,
 add='''
PQ(es((0,.085,1.35),(.135,.105,.145)),'escr'); PQ(es((0,.18,1.36),(.045,.03,.04)),'rubro'); [PQ(co((math.sin(a)*.03,.185,1.37+math.cos(a)*.03),(math.sin(a)*.085,.175,1.37+math.cos(a)*.085),.02,.003,5),'rubro') for a in(-1.4,-.85,-.3,.3,.85,1.4)]
[CV([(q*.13,.1,1.47),(q*.145,.12,1.33),(q*.09,.13,1.2)],[.018]*3,'ouro') for q in(-1,1)]
PQ(cx((0,.155,1.02),(.07,.03,.09),b=.01),'creme','pelvis'); [PQ(es((q*.14,.125,1.0),(.034,.03,.034)),'gema','pelvis') for q in(-1,1)]
for sg in(-1,1):
    c=cl_(sg); los((sg*.25,.085,1.5),.065,.05,m='ouroc',b=c); los((sg*.25,.11,1.5),.044,.05,m='gema',b=c)
    [PQ(es((sg*(.34+.05*k),-.05,1.44-.05*k),(.1,.13,.035),(0,sg*.7,0)),'ouro' if k%2 else 'ouroc',c) for k in range(3)]
    faixa(S3,(sg*.24,.13,1.42),sg*.5,.36,.055,.075,'escr','rubro',.5,.1,-.04,'rubro'); faixa(S3,(sg*.36,.0,1.36),sg*1.2,.34,.05,.07,'escr','rubro',.6,.08,-.04,'rubro')
    faixa('pelvis',(sg*.17,.12,.98),sg*.55,.44,.035,.05,'ouro','ouroc',.55,.2,.02)
faixa('pelvis',(0,.17,1.0),0,.4,.12,.09,'ouro','ouroc',.35,.17,.1)
for q in(-1,1): HD(es((q*.078,-.045,1.885),(.058,.058,.054)),'cab'); HD(es((q*.082,-.035,1.915),(.034,.034,.026)),'cabc'); HD(to((q*.07,-.04,1.85),.04,.014,(1,1,1),(0,q*.4,0)),'cab2')
HD(to((0,-.02,1.81),.1,.018,(1,1.05,1),(-.25,0,0)),'cab2')
Q(es((0,0,.88),(.08,.075,.075)),'gema'); [Q(co((0,q*.2,.8),(0,q*.2,.76),.012,.012,6),'ouro') for q in(-1,1)]; [Q(cx((0,q*.2,.64),(.012,.055,.24),b=.002),'escr') for q in(-1,1)]; [Q(cx((0,q*.2,z),(.018,.024,.03),b=.002),'rubro') for q in(-1,1) for z in(.58,.65,.72)]
''',fim='''
some(range(5))
for p_ in SME.polygons:
    i,j=p_.index%NC,p_.index//NC; a=min(i,NC-1-i); p_.material_index=2 if j>=NR-3 else 4 if a<=1 else 1 if a%4==3 else 0
''')
# ---------- Aurélia: Valquíria de Cristal
SK18['aub']=dict(cores="tunica=(248,232,240),tunica2=(230,184,214),painel=(248,232,240),painel2=(126,56,104),capa=(248,232,240),capuz=(248,232,240),manga=(126,56,104),calca=(126,56,104),gema=(240,56,190),energia=(255,130,226),rosa=(238,176,218),mad=(126,56,104),cris=(255,120,220)",bri=('cris',),
 tira=lambda n,b,m,w: n in(27,28,30,31,32,33,34,35,36,37,38,39,40,41) or b.startswith('lowerarm') and m in('painel2',) or b.startswith('lowerarm') and m=='barra' and abs(w.x)<.74 or 24<=n<=25,
 pinta=lambda n,b,m,w: 'tunica' if b.startswith(('foot','ball')) or b.startswith('calf') and m in('painel2',) or b.startswith('calf') and m=='calca' and w.z<.5 else 'painel2' if b.startswith('hand') or b=='spine_01' and m=='tunica' else None,
 add='''
PQ(es((0,.19,1.4),(.045,.03,.045)),'gema'); PQ(to((0,.18,1.4),.052,.014,(1,1,1),(math.pi/2,0,0)),'ouroc'); [PQ(co((math.sin(a)*.05,.175,1.4+math.cos(a)*.05),(math.sin(a)*.115,.16,1.4+math.cos(a)*.115),.018,.003,5),'ouroc') for a in[k*math.tau/8 for k in range(8)]]
[CV([(q*.03,.15,1.22),(q*.11,.14,1.24),(q*.17,.04,1.32)],[.018]*3,'ouroc') for q in(-1,1)]; los((0,.17,1.02),.09,.05,m='ouroc',b='pelvis'); los((0,.19,1.02),.055,.05,m='tunica',b='pelvis')
for r_,(z0,z1,R1,m1) in enumerate(((1.02,.72,.3,'rosa'),(1.03,.8,.27,'tunica'))):
    for i in range(11):
        a=(i+.5*r_)*math.tau/11; d=(math.sin(a),math.cos(a)); p0=(d[0]*.13,d[1]*.105,z0); p1=(d[0]*R1,d[1]*R1*.86,z1); p2=(d[0]*(R1+.02),d[1]*(R1+.02)*.86,z1-.11)
        PQ(co(p0,p1,.05,.095,4,False),m1,'pelvis'); PQ(co(p1,p2,.098,.004,4,False),'ouroc',"pelvis"); PQ(co((p0[0]*1.04,p0[1]*1.04,p0[2]),(p1[0]*1.05,p1[1]*1.05,p1[2]-.045),.03,.05,4,False),'tunica' if m1=='rosa' else 'rosa','pelvis')
for sg in(-1,1):
    c=cl_(sg); X=XR(sg); l=lado(sg); PQ(es((sg*.33,-.05,1.5),(.13,.14,.09),(0,sg*.4,0)),'tunica',c); PQ(to((sg*.36,-.05,1.46),.125,.018,(1,1.08,1),(0,sg*.5,0)),'ouroc',c); PQ(es((sg*.4,-.05,1.4),(.1,.13,.06),(0,sg*.8,0)),'tunica',c); PQ(to((sg*.425,-.05,1.37),.11,.015,(1,1.08,1),(0,sg*.85,0)),'ouroc',c)
    PQ(es((sg*.31,-.02,1.575),(.085,.09,.05),(0,sg*.4,0),6),'gema',c); PQ(co(X(.54),X(.74),.1,.066),'tunica','lowerarm'+l); PQ(to(X(.55),.1,.018,(1,1,1),(0,math.pi/2,0)),'ouroc','lowerarm'+l)
    x=sg*.1; [los((x,.085-.015*k,.55-.1*k),.07,.05,m='ouroc' if k%2==0 else 'tunica',b='calf'+l) for k in range(3)]; PQ(to((x,-.02,.47),.088,.016),'ouroc','calf'+l); PQ(to((x,-.045,.13),.07,.014),'ouroc','calf'+l)
HD(to((0,.0,1.83),.112,.013,(1,1.03,1),(.25,0,0)),'ouroc'); HD(es((0,.112,1.865),(.024,.02,.034)),'gema'); [HD(es((q*.06,.1,1.86),(.015,.014,.02)),'gema') for q in(-1,1)]
QS(.68); Q(co((0,0,.6),(0,0,.76),.03,.075,8),'tunica'); Q(co((0,0,.72),(0,0,.96),.06,.085,6,False),'cris'); Q(co((0,0,.96),(0,0,1.1),.085,.003,6,False),'cris'); Q(to((0,0,.92),.17,.018,(1,1,1),(0,math.pi/2,0)),'ouroc')
[Q(co((0,math.sin(a)*.17,.92+math.cos(a)*.17),(0,math.sin(a)*.235,.9+math.cos(a)*.235),.022,.003,5),'ouroc') for a in[k*math.tau/8 for k in range(8)]]; [Q(es((0,q*.14,.66),(.024,.024,.05)),'gema') for q in(-1,1)]; [QC([(0,q*.05,.7),(0,q*.12,.74),(0,q*.15,.84)],[.03,.026,.005],'tunica') for q in(-1,1)]
''',fim='''
SAI.hide_render=True; [setattr(o,'hide_render',True) for o in LV.children]
''')
# ---------- Aurélia: Peregrina do Sol
SK18['auk']=dict(cores="tunica=(250,248,250),tunica2=(208,212,232),painel=(250,248,250),painel2=(250,248,250),capa=(250,248,250),capuz=(250,248,250),manga=(250,248,250),calca=(146,86,52),couro=(146,86,52),couroe=(96,56,40),mad=(150,92,52),gema=(64,210,240),energia=(255,214,96)",
 tira=lambda n,b,m,w: 32<=n<=33 or 39<=n<=41 or cla(b) and m in('ouro','ouroc','painel','tunica','barra') or 5<=n<=8,
 pinta=lambda n,b,m,w: 'couro' if b.startswith(('foot','ball')) or b.startswith('calf') and m=='painel2' else 'couroe' if b.startswith('calf') and m=='barra' else 'ouro' if b.startswith('lowerarm') and m=='tunica' else 'couro' if b=='pelvis' and m in('ouro','ouroc','barra') else None,
 add='''
c=co((0,-.045,1.28),(0,-.035,1.53),.3,.13,28); c.scale=(1.12,.72,1); PQ(c,'tunica'); c=to((0,-.045,1.285),.3,.013,(1.12,.72,1)); PQ(c,'barra'); estr(0,.185,1.46,.06,'ouroc'); PQ(es((0,.195,1.46),(.022,.018,.022)),'gema')
PQ(es((0,0,1.14),(.172,.135,.13)),'couro',S1); PQ(to((0,0,1.05),.165,.018,(1.05,.8,1)),'couroe',S1); PQ(to((0,0,1.22),.165,.014,(1.05,.8,1)),'couroe',S1); estr(0,.15,1.14,.05,'ouroc',S1)
PQ(to((0,0,.98),.195,.02,(1.04,.86,1),(0,.28,0)),'couro','pelvis'); PQ(cx((-.02,.185,1.0),(.05,.02,.05),b=.006),'ouroc','pelvis'); PQ(to((0,0,.9),.225,.018,(1.02,.9,1),(0,-.32,0)),'couroe','pelvis'); PQ(cx((-.08,.21,.92),(.05,.02,.05),b=.006),'ouroc','pelvis')
HD(to((0,-.125,1.85),.034,.015,(1,1,1),(1.1,0,0)),'ouroc'); HD(es((0,-.03,1.84),(.085,.1,.05)),'cab'); HD(es((0,-.065,1.745),(.12,.1,.125)),'cab'); [HD(es((q*.1,-.035,1.73),(.034,.075,.105)),'cab') for q in(-1,1)]
''',fim='''
[setattr(o,'hide_render',True) for o in LV.children]; rabo_alto((0,-.13,1.86),range(5),.62,1.15,.9)
for p_ in SME.polygons:
    i,j=p_.index%NC,p_.index//NC; a=min(i,NC-1-i); p_.material_index=2 if j==NR-3 else 1 if a%4==3 else 0
''')
# ---------- Ignara: Rosa de Fogo
SK18['ignr']=dict(cores="roupa=(166,22,38),roupa2=(118,14,32),barra=(242,174,52),manga=(56,42,48),bota=(56,42,48),capa=(118,14,32),verms=(56,42,48),gema=(255,60,46),fogo=(255,92,22),energia=(255,178,40),luz=(255,246,190),olho=(255,176,40)",
 tira=lambda n,b,m,w: 14<=n<=27 or b=='Head' and m in('cab','cabc','cab2') or cla(b) and m=='roupa' and abs(w.x)>.3 and w.z>1.45,
 pinta=lambda n,b,m,w: 'roupa' if b=='spine_01' and m=='pele' else 'pele' if b.startswith('upperarm') and m=='verms' else 'pele' if b=='thigh_r' and m=='roupa' or b=='thigh_l' and m=='roupa' else None,
 add='''
PQ(to((0,.0,1.555),.072,.018,(1.05,1.05,1)),'manga','neck_01'); PQ(es((0,.075,1.555),(.018,.014,.018)),'ouroc','neck_01'); [CV([(q*.02,.15,1.1),(q*.1,.14,1.2),(q*.06,.165,1.32)],[.016,.02,.008],'ouro',S1) for q in(-1,1)]; los((0,.17,1.24),.045,.04,m='gema',b=S3)
for sg in(-1,1):
    c=cl_(sg); l=lado(sg); PQ(es((sg*.31,-.05,1.5),(.12,.13,.075),(0,sg*.4,0)),'roupa',c); PQ(to((sg*.33,-.05,1.47),.115,.018,(1,1.06,1),(0,sg*.45,0)),'ouro',c)
    [CV([(sg*(.24+.07*k),.02,1.53),(sg*(.27+.08*k),.0,1.6),(sg*(.24+.1*k),-.03,1.68)],[.03,.028,.004],'ouro',c) for k in(0,1,2)]; [CV([(sg*.3,.07,1.42-.02*k),(sg*.36,.07,1.36-.03*k),(sg*.42,.04,1.4-.02*k)],[.007]*3,'ouroc',c) for k in(0,1)]
    [CV([(sg*.1,.12,.98-.05*k),(sg*.19,.05,.93-.06*k),(sg*.18,-.07,.96-.05*k)],[.009]*3,'ouroc','pelvis') for k in(0,1)]
faixa('pelvis',(0,-.12,1.0),math.pi,.74,.28,.42,'roupa','barra',.9,.12,.04); HD(es((0,-.05,1.93),(.078,.076,.066)),'cab'); HD(to((0,-.05,1.895),.07,.022,(1,1,1)),'cab2'); HD(es((.02,-.03,1.965),(.045,.045,.03)),'cabc'); HC([(-.02,-.05,1.93),(-.13,-.02,1.95),(-.2,.0,1.97)],[.01,.012,.016],'ouro'); HC([(-.18,.0,1.96),(-.24,.01,2.0),(-.29,.01,1.98)],[.02,.03,.003],'ouroc'); HC([(-.2,.0,1.98),(-.23,.0,2.05),(-.2,.0,2.09)],[.02,.022,.003],'ouroc'); HD(es((-.2,.01,1.985),(.016,.016,.02)),'gema')
[HC([(q*.1,.07,1.8),(q*.128,.075,1.7),(q*.115,.09,1.6)],[.018,.017,.003],'cab') for q in(-1,1)]
''',fim="CP.hide_render=True; some(range(len(RAB)))\n")
# ---------- Ignara: Feiticeira do Crepúsculo
SK18['ignv']=dict(cores="roupa=(178,24,40),roupa2=(128,18,38),barra=(236,158,48),manga=(200,160,232),bota=(92,50,112),calca=(200,160,232),capa=(178,24,40),verms=(92,46,136),gema=(138,72,236),roxo=(92,46,136),lilas=(200,160,232),cris=(196,140,255),fogo=(255,92,22),energia=(255,178,40)",bri=('cris',),
 pinta=lambda n,b,m,w: 'roupa' if b=='spine_01' and m=='roupa2' else 'lilas' if b.startswith(('upperarm','lowerarm')) and m=='pele' else 'roxo' if b.startswith('hand') else 'ouro' if b.startswith('lowerarm') and m=='bota' else 'lilas' if n in(4,5,6) else 'roupa' if cla(b) and m=='roupa2' else None,
 tira=lambda n,b,m,w: 69<=n<=72 or b=='clavicle_l' and m in('ouro','gema'),
 add='''
[faixa('pelvis',(math.sin(a_)*.15,math.cos(a_)*.12,1.0),a_,.72,.22,.36,'roupa','barra',.8,.14,.03,None,False) for a_ in(-2.0,2.0,-2.75,2.75)]; PQ(cx((.225,.075,.875),(.075,.15,.18),(0,-.1,.12),.01),'couro','pelvis'); PQ(cx((.235,.075,.875),(.05,.156,.16),(0,-.1,.12),.004),'creme','pelvis'); PQ(cx((.262,.075,.875),(.014,.04,.05),(0,-.1,.12),.004),'ouro','pelvis')
for sg in(-1,1):
    c=cl_(sg); X=XR(sg); l=lado(sg); PQ(es((sg*.34,-.05,1.485),(.15,.15,.06),(0,sg*.25,0)),'roupa',c); PQ(to((sg*.35,-.05,1.46),.14,.018,(1.05,1.04,1),(0,sg*.3,0)),'ouro',c); CV([(sg*.42,-.03,1.47),(sg*.52,-.03,1.5),(sg*.57,-.03,1.6),(sg*.52,-.03,1.68),(sg*.47,-.03,1.64)],[.035,.036,.03,.02,.004],'ouro',c)
    PQ(co((sg*.57,-.02,1.44),(sg*.57,-.02,1.37),.005,.03,5,False),'cris',c); PQ(co((sg*.57,-.02,1.37),(sg*.57,-.02,1.24),.03,.002,5,False),'cris',c)
    PQ(es(X(.6),(.1,.092,.092)),'lilas','lowerarm'+l); PQ(co(X(.68),X(.78),.075,.068),'ouro','lowerarm'+l); PQ(co(X(.74,0,-.09),X(.74,0,-.24),.026,.002,5,False),'cris','lowerarm'+l)
''',fim='''
CP.hide_render=True; SME.materials.append(M['roxo'])
for p_,(i,j) in zip(SME.polygons,FACES):
    a=min(i,NC-1-i)
    if a<=1 and j<NR-2: p_.material_index=4 if a==0 and j in(6,7,8,9) or a==1 and j in(8,9) else 7
''')
# ---------- Dallarian: Rei de Ouro
SK18['palr']=dict(cores="aco=(70,78,106),acoc=(112,124,158),malha=(48,50,72),ouro=(236,172,48),ouroc=(255,214,96),azul=(236,172,48),azule=(60,66,92),noite=(246,184,56),dobra=(214,146,40),vinho=(196,130,36),leao=(236,172,48),cabo=(92,98,124),olho=(70,130,220),gema=(66,160,255),couro=(66,60,76),pelo=(236,238,248),pelo2=(190,196,220)",
 tira=lambda n,b,m,w: n==88 or cla(b) and m=='gema' or cla(b) and abs(w.x)>.46,
 pinta=lambda n,b,m,w: None,
 add='''
gola(.2,1.5,'pelo','pelo2',18,.32,.12,.055); gola(.17,1.55,'pelo','pelo2',14,.45,.09,.05)
for k in range(3): [PQ(cx((q*.055,.215-.012*k,1.38-.09*k),(.13,.02,.028),(0,q*.55,0),.004),'ouroc') for q in(-1,1)]
for sg in(-1,1):
    c=cl_(sg); PQ(co((sg*.18,.155,1.47),(sg*.18,.19,1.47),.05,.045,14),'ouroc',S3); estr(sg*.18,.2,1.475,.035,'azule'); [PQ(to((sg*(.27+.07*k),-.05,1.51-.03*k),.155-.012*k,.024,(1,1.1,1),(0,sg*(.75+.12*k),0)),'ouroc' if k%2 else 'ouro',c) for k in range(3)]; faixa(S3,(sg*.2,.16,1.42),sg*.3,.34,.07,.12,'noite','vinho',.5,.06,.05,None,False)
    x=sg*.12; los((x,.14,.56),.085,.05,m='ouroc',b='calf'+lado(sg))
HD(es((0,.0,1.795),(.126,.115,.105)),'aco'); HD(to((0,-.01,1.8),.122,.022,(1,1.04,1),(.12,0,0)),'ouro'); [HD(cx((q*.108,.05,1.69),(.03,.09,.16),(0,0,q*.25),.008),'aco') for q in(-1,1)]; [HD(cx((q*.1,.095,1.68),(.014,.02,.15),(0,0,0),.003),'ouro') for q in(-1,1)]
HD(co((0,.11,1.8),(0,.085,2.02),.045,.003,4,False),'ouroc'); [HD(co((q*.085,.05,1.82),(q*.12,.0,2.12),.048,.003,6),'ouro') for q in(-1,1)]; HD(co((0,.125,1.85),(0,.15,1.85),.034,.0,4,False),'gema'); [HD(co((q*.05,.1,1.83),(q*.06,.085,1.95),.026,.003,5),'ouro') for q in(-1,1)]
for y in(-1,1): [Q(co((0,y*.14,.8),(0,y*r2,.8),r1,.0,4,False),m_) for r1,r2,m_ in((.17,.18,'ouroc'),)]; [Q(co((dx*.02,y*.17,.8+dz*.02),(dx*.13,y*.165,.8+dz*.15),.05,.002,4,False),'gema') for dx,dz in((0,1),(0,-1),(1,0),(-1,0))]; Q(es((0,y*.17,.8),(.05,.035,.05)),'gema')
''',fim='''
me.materials.clear(); [me.materials.append(M[k]) for k in('vinho','ouro','couro','noite','ouro','dobra')]; q_=CP.modifiers[0]; q_.material_offset=3; q_.material_offset_rim=1; [setattr(f_,'material_index',2) for f_ in me.polygons if f_.index//NX<NY-2 and f_.index%NX in(2,3,7,11,14,15,19)]
''')
# ---------- Dallarian: Jarl do Norte
SK18['palv']=dict(cores="pelo=(244,236,222),pelo2=(210,196,176),tinta=(58,72,96),ouro=(206,158,72),ouroc=(240,200,116),vinho=(112,40,56),couro=(122,76,50),couroe=(84,52,42),calca=(64,58,84),peleb=(228,164,118),aco=(136,132,140),acoc=(176,172,178)",
 tira=lambda n,b,m,w: 6<=n<=13 or n in(17,18,24,25,50,51) or b=='clavicle_l' and m in('aco','acoc') or b.startswith('spine') and m in('couro','ouro','creme','azul') and n>0,
 pinta=lambda n,b,m,w: 'pele' if b.startswith('spine') else 'pele' if b.startswith('upperarm') or b.startswith('lowerarm') and m=='creme' else 'ouro' if b=='clavicle_r' or b.startswith('lowerarm') and m=='couro' or b.startswith('calf') and m=='couro' else 'couroe' if b.startswith('hand') else 'vinho' if b=='pelvis' and m in('azule',) else 'calca' if b=='pelvis' and m=='creme' else 'ouroc' if b.startswith('foot') and 0 else 'couro' if b.startswith(('foot','ball')) else None,
 add='''
semT(); [PQ(es((q*.09,.1,1.375),(.125,.085,.085)),'pele') for q in(-1,1)]; [PQ(es((q*.045,.125,z),(.05,.04,.038)),'pele',S1) for q in(-1,1) for z in(1.21,1.13)]; PQ(cx((0,.178,1.37),(.01,.012,.1),b=.003),'peleb'); [CV([(q*.02,.17,1.32),(q*.09,.19,1.315),(q*.16,.14,1.345)],[.007]*3,'peleb') for q in(-1,1)]
for q in(-1,1): CV([(q*.16,.12,1.5),(q*.1,.175,1.42),(q*.02,.187,1.36)],[.011]*3,'tinta'); CV([(q*.13,.14,1.5),(q*.06,.18,1.44),(q*.01,.18,1.42)],[.009]*3,'tinta')
gola(.23,1.52,'pelo','pelo2',20,.5,.13,.06); gola(.2,1.57,'pelo','pelo2',16,.6,.1,.055); PQ(co((.13,.17,1.46),(.13,.2,1.46),.04,.035,12),'ouroc')
PQ(to((0,0,1.05),.19,.032,(1.05,.85,1)),'couroe','pelvis'); PQ(es((0,.18,1.03),(.075,.035,.07)),'ouro','pelvis'); PQ(to((0,.195,1.03),.045,.012,(1,1,1),(math.pi/2,0,0)),'ouroc','pelvis')
for i in range(15): a=i*math.tau/15; PQ(cx((math.sin(a)*.21,math.cos(a)*.18,.93-.02*(i%2)),(.055,.02,.1),(0,0,-a),.004),'ouro' if i%2 else 'ouroc','pelvis')
for i in range(11): a=i*math.tau/11; pe((math.sin(a)*.2,math.cos(a)*.17,.86),(math.sin(a)*.25,math.cos(a)*.22,.6+.05*(i%3)),.075,'vinho','pelvis')
for sg in(-1,1):
    X=XR(sg); l=lado(sg); x=sg*.12; PQ(es((sg*.3,-.05,1.47),(.11,.12,.105)),'pele',cl_(sg))
    [CV([X(.36+.05*k,.07,.05),X(.4+.05*k,.02,.095),X(.36+.05*k,-.05,.085)],[.005,.013,.005],'tinta','upperarm'+l) for k in range(3)]
    for x0,x1 in((.6,.5),(.79,.84)):
        for k in range(10): a=k*math.tau/10; pe(X(x0,math.cos(a)*.06,math.sin(a)*.06),X(x1,math.cos(a)*(.13 if x0<.7 else .09),math.sin(a)*(.13 if x0<.7 else .09)),.045,'pelo' if k%3 else 'pelo2','lowerarm'+l,6)
    [PQ(to(X(.63+.055*k),.078-.005*k,.012,(1,1,1),(0,math.pi/2,0)),'ouroc','lowerarm'+l) for k in range(3)]
    for k in range(12): a=k*math.tau/12; pe((x+math.cos(a)*.07,math.sin(a)*.07,.52),(x+math.cos(a)*.14,math.sin(a)*.14-.01,.39),.05,'pelo' if k%3 else 'pelo2','calf'+l,6)
    [los((x,.07-.012*k,.33-.08*k),.055,.035,m='ouroc',b='calf'+l) for k in range(3)]
PQ(es((.36,-.05,1.5),(.15,.15,.09),(0,.45,0)),'ouro','clavicle_r'); PQ(to((.39,-.05,1.45),.14,.02,(1,1.05,1),(0,.55,0)),'couroe','clavicle_r'); PQ(to((.36,-.05,1.52),.11,.012,(1,1.05,1),(0,.45,0)),'ouroc','clavicle_r')
[HC([(q*.1,.06,1.72),(q*.112,.075,1.62),(q*.11,.1,1.5)],[.016,.018,.012],'cab2') for q in(-1,1)]; [HD(es((q*.11,.095,1.53),(.02,.02,.016)),'ouro') for q in(-1,1)]
for y in(-1,1):
    f_=lambda o:Q(o,'ouroc'); f_(co((0,y*.15,.74),(0,y*.15,.92),.036,.003,4,False)); [f_(CV0([(q*.015,y*.15,.76),(q*.07,y*.15,.86),(q*.085,y*.15,.8)],[.014,.018,.004])) for q in(-1,1)]; f_(cx((0,y*.15,.755),(.12,.02,.022),b=.004))
[Q(cx((s*.2,0,.8),(.03,.31,.33),b=.01),'ouro') for s in(-1,1)]
''',fim='''
CP.hide_render=False; CPV.scale=(1.18,1.0,1.02); TF=bpy.data.meshes.new('tufos'); TFO=bpy.data.objects.new('tufos',TF); sc.collection.objects.link(TFO); TFO.parent=CPV; [TF.materials.append(M[k]) for k in('pelo','pelo2')]; me.materials[0]=M['pelo']; me.materials[1]=M['pelo2']
_cap0=capa
def capa(sw,on):
    _cap0(sw,on); v=[q.co.copy() for q in me.vertices]; V=[]; F=[]; W=NX+1
    for r_,j in enumerate(range(0,NY+1,3)):
        for i in range(1+(r_%2),NX,3):
            a=v[j*W+i-1]; b=v[j*W+min(NX,i+2)]; c=v[j*W+i]; e=v[min(NY,j+4)*W+i] if j+3<=NY else c+(c-v[(j-3)*W+i]); n=len(V); V+=[a+Vector((0,-.012,0)),b+Vector((0,-.012,0)),c+Vector((0,-.03,0)),e+Vector((0,-.05,0))]; F+=[(n,n+2,n+3),(n+2,n+1,n+3)]
    TF.clear_geometry(); TF.from_pydata([tuple(q) for q in V],[],F); TF.update(); [setattr(p,'material_index',1 if (p.index//2*7919)%5<1 else 0) for p in TF.polygons]
''')
# ---------- Lyandra: Lança da Aurora
_leg=lambda b:b.startswith(('calf','foot'))
SK18['lyas']=dict(cores="verm=(214,30,96),verms=(156,20,74),vermc=(232,46,112),preto2=(150,24,76),calca=(150,24,76),gema=(255,56,72),capa=(240,174,54),dobra=(206,134,38),aco=(176,182,206),acoc=(236,240,250),cabo=(214,30,96)",
 pinta=lambda n,b,m,w: 'ouro' if _leg(b) and m in('verm','calca') and w.z<.5 else 'acoc' if b.startswith('ball') else 'ouro' if cla(b) and m=='vermc' else 'acoc' if cla(b) and m in('ouroc',) else 'acoc' if b.startswith(('calf','thigh')) and m=='ouro' else 'ouro' if b.startswith('lowerarm') and m=='vermc' else 'acoc' if b.startswith('lowerarm') and m=='ouro' else 'ouro' if b.startswith('hand') else None,
 add='''
HD(to((0,.0,1.81),.113,.014,(1,1.03,1),(.15,0,0)),'ouroc'); HD(co((0,.118,1.79),(0,.125,1.9),.03,.003,4,False),'ouroc')
for q in(-1,1):
    HD(es((q*.118,.01,1.77),(.024,.034,.034)),'ouro'); [HD(co((q*.12,-.0-.012*k,1.77+.012*k),(q*(.24-.02*k),-.06-.03*k,1.8+.065*k),.028,.003,4,False),'acoc' if k%2==0 else 'aco') for k in range(3)]
[CV([(q*.17,.05,1.36),(q*.09,.17,1.33),(0,.185,1.29)],[.018]*3,'ouroc') for q in(-1,1)]; PQ(to((0,.17,1.02),.05,.018,(1,1,1),(math.pi/2,0,0)),'ouroc','pelvis')
[o_.__setattr__('hide_render',True) for o_ in ES.children if o_.data.materials and o_.data.materials[0].name.startswith('ouroc')]
E_(to((0,.085,.02),.075,.026,(1,1,1),(math.pi/2,0,0)),'ouroc')
for k in range(8): a=k*math.tau/8; r_=.27 if k%2==0 else .2; E_(co((math.sin(a)*.09,.075,.02+math.cos(a)*.09),(math.sin(a)*r_*.86,.05-.25*(math.sin(a)*r_)**2,.02+math.cos(a)*r_),.03,.003,4,False),'acoc' if k%2==0 else 'ouroc')
Q(cx((0,0,.44),(.05,.055,.66),b=.006),'vermc'); Q(to((0,0,.13),.05,.018,(1,1,1),(math.pi/2,0,0)),'ouroc'); [Q(co((math.sin(a)*.05,0,.13+math.cos(a)*.05),(math.sin(a)*.14,0,.13+math.cos(a)*.14),.022,.003,5),'ouroc') for a in[k*math.tau/8+.39 for k in range(8)]]; Q(es((0,0,-.15),(.034,.034,.034)),'gema')
''',fim="me.materials[0]=M['capa']; me.materials[1]=M['acoc']; me.materials.append(M['dobra']); [setattr(f_,'material_index',2) for f_ in me.polygons if f_.index//NX<NY-2 and f_.index%NX in(2,3,7,11,14,15,19)]\n")
# ---------- Lyandra: Dama do Eclipse
SK18['lyax']=dict(cores="verm=(72,56,124),verms=(50,38,94),vermc=(92,74,154),preto2=(50,38,94),calca=(50,38,94),ouro=(150,142,182),ouroc=(200,192,224),gema=(206,96,255),energia=(214,120,255),luz=(250,226,255),aco=(178,112,240),acoc=(226,176,255),capa=(92,40,146),cabo=(92,40,146),halo=(240,200,255),dobra=(66,28,112),mecha=(236,230,246),barra=(150,142,182)",bri=('halo',),
 tira=lambda n,b,m,w: n in(11,12) or cla(b) and m=='gema',
 pinta=lambda n,b,m,w: None,
 add='''
HD(to((0,-.1,1.9),.17,.013,(1,1,1),(math.pi/2-.35,0,0)),'halo'); [HD(co((math.sin(a)*.17,-.1-.06*math.cos(a),1.9+math.cos(a)*.16),(math.sin(a)*.23,-.1-.08*math.cos(a),1.9+math.cos(a)*.215),.014,.002,5),'halo') for a in[k*math.tau/12 for k in range(12)] if math.cos(a)>-.6]
HD(to((0,.0,1.815),.112,.02,(1,1.03,1),(.15,0,0)),'ouro'); HD(co((0,.115,1.78),(0,.12,1.93),.036,.003,4,False),'ouroc'); HD(co((0,.135,1.82),(0,.155,1.82),.026,.0,4,False),'gema'); [HD(co((q*.07,.09,1.82),(q*.085,.08,1.91),.024,.003,4,False),'ouro') for q in(-1,1)]
PQ(to((0,.19,1.4),.045,.013,(1,1,1),(math.pi/2,0,0)),'gema'); PQ(es((0,.19,1.4),(.036,.02,.036)),'preto'); PQ(cx((0,.18,1.29),(.013,.02,.13),b=.003),'gema')
for sg in(-1,1): c=cl_(sg); [PQ(co((sg*x,-.05,z),(sg*(x+.09),-.06,z+.16),.045,.003,4,False),'ouro',c) for x,z in((.26,1.52),(.36,1.46))]
[o_.__setattr__('hide_render',True) for o_ in ES.children if o_.data.materials and o_.data.materials[0].name.startswith(('ouroc','gema'))]
E_(es((0,.06,.08),(.1,.03,.11)),'preto'); E_(to((0,.08,.08),.105,.022,(1,1,1.08),(math.pi/2,0,0)),'gema'); E_(to((0,.09,.08),.1,.009,(1,1,1.08),(math.pi/2,0,0)),'halo'); E_(co((0,.07,.2),(0,.06,.31),.022,.003,5),'halo'); E_(cx((0,.07,-.19),(.022,.03,.34),b=.004),'gema'); E_(cx((0,.082,-.17),(.009,.02,.28),b=.002),'halo'); [E_(co((q*.11,.075,.08),(q*.19,.05,.08),.022,.003,5),'halo') for q in(-1,1)]
[E_(co((q*.2,-.03,.2),(q*.27,-.06,.36),.045,.003,4,False),'ouro') for q in(-1,1)]; E_(co((0,-.0,-.42),(0,-.02,-.6),.06,.003,4,False),'ouro')
Q(to((0,0,.12),.055,.02,(1,1,1),(math.pi/2,0,0)),'gema'); Q(es((0,0,.12),(.045,.02,.045)),'preto'); [QC([(q*.05,0,.1),(q*.12,0,.12),(q*.13,0,.22)],[.03,.026,.004],'verm') for q in(-1,1)]
HD(es((0,-.065,1.745),(.12,.1,.125)),'cab'); [HD(es((q*.1,-.035,1.73),(.034,.075,.105)),'cab') for q in(-1,1)]
''',fim='''
me.materials[0]=M['capa']; me.materials[1]=M['ouro']; me.materials.append(M['dobra']); [setattr(f_,'material_index',2) for f_ in me.polygons if f_.index//NX<NY-2 and f_.index%NX in(2,3,7,11,14,15,19)]; rabo_alto((0,-.12,1.87),range(7),.62,1.2,1.5); RAB[2].data.materials[0]=M['mecha']; RAB[5].data.materials[0]=M['mecha']
''')
# ---------- Kazhra: Loba Branca
SK18['kazl']=dict(cores="pelo=(244,236,220),pelo2=(210,196,174),verm=(128,42,54),verms=(96,30,44),verde=(104,142,86),laranja=(206,66,42),ouro=(196,144,70),couroe=(86,56,46),couro=(126,80,54),pedra=(116,112,120),pedrac=(164,160,168),gema=(70,200,190),cabw=(238,232,236),luva=(86,56,46),corda=(190,134,82)",
 tira=lambda n,b,m,w: 135<=n<=147 or b=='clavicle_l' and m in('pedra','pedrac','ouro','gema','osso') or b.startswith('calf') and m in('pedra','gema') or n in(9,10,13,14) or 91<=n<=94 or 159<=n<=164 or n in(20,21,22,24,26) or b=='lowerarm_r' and m in('ouro','gema') or b=='lowerarm_l' and m in('ouro','gema'),
 pinta=lambda n,b,m,w: 'couroe' if b.startswith('spine') and m=='verde' and w.z>1.2 else 'pele' if b=='spine_01' else 'pelo2' if n in(25,) else 'laranja' if b.startswith('lowerarm') and m=='corda' and .6<abs(w.x)<.66 else None,
 cab=lambda n,m,z: m,
 add='''
[CV([(q*.045,.145,1.43-.05*k),(-q*.045,.15,1.4-.05*k)],[.008]*2,'corda') for q in(-1,1) for k in range(4)]; gola(.2,1.5,'pelo','pelo2',18,.5,.13,.055)
PQ(to((0,0,1.07),.17,.035,(1.05,.85,1)),'verde','pelvis')
PQ(es((0,.185,1.0),(.06,.045,.06)),'pedra','pelvis'); PQ(co((0,.2,.985),(0,.27,.96),.04,.024,8),'pedrac','pelvis'); [PQ(co((q*.04,.18,1.03),(q*.055,.18,1.1),.022,.003,5),'pedra','pelvis') for q in(-1,1)]; [PQ(co((q*.02,.25,.95),(q*.02,.25,.9),.01,.001,5),'osso','pelvis') for q in(-1,1)]; [PQ(es((q*.026,.215,1.02),(.01,.01,.01)),'olho','pelvis') for q in(-1,1)]
semT(); T(cx((0,.2,.8),(.2,.025,.34)),'verde'); T(cx((0,.205,.6),(.2,.022,.1)),'laranja'); T(cx((0,.214,.66),(.204,.012,.02),b=.003),'ouro'); [T(co((x,.203,.555),(x,.203,.46),.04,.003,4,False),'laranja') for x in(-.07,0,.07)]
[T(cx((x,.216,.82),(.01,.01,.24),(0,x*3,0),.002),'couroe') for x in(-.05,.0,.05)]
c='clavicle_r'; PQ(es((.28,.02,1.54),(.1,.11,.08)),'pelo',c); PQ(es((.27,.1,1.53),(.066,.07,.055)),'pelo',c); PQ(co((.27,.14,1.515),(.27,.235,1.48),.045,.026,8),'pelo',c); PQ(es((.27,.24,1.485),(.018,.014,.014)),'preto',c); [PQ(co((.27+q*.045,.05,1.58),(.27+q*.06,.03,1.67),.028,.003,5),'pelo2',c) for q in(-1,1)]; [PQ(es((.27+q*.034,.155,1.545),(.011,.01,.01)),'olho',c) for q in(-1,1)]; PQ(es((.4,-.05,1.43),(.11,.13,.06),(0,.7,0)),'couro',c); PQ(to((.43,-.05,1.39),.11,.014,(1,1.08,1),(0,.75,0)),'ouro',c)
for sg in(-1,1):
    X=XR(sg); l=lado(sg)
    for k in range(10): a=k*math.tau/10; pe(X(.6,math.cos(a)*.06,math.sin(a)*.06),X(.47,math.cos(a)*.13,math.sin(a)*.13),.048,'pelo' if k%3 else 'pelo2','lowerarm'+l,6)
for i,(x,m_) in enumerate(((-.17,'cabp'),(-.11,'cabb'),(-.05,'cabp'),(.02,'cabw'),(.07,'cabp'),(.13,'cabb'),(.18,'cabp'))): HC([(x*.45,-.05,1.86),(x*.9,-.16,1.76),(x*1.15,-.19,1.6),(x*1.35,-.2,1.42),(x*1.6,-.26,1.28+.04*(i%2))],[.05,.075,.08,.062,.005],m_)
[HC([(q*.08,.05,1.84),(q*.14,.02,1.74),(q*.165,.02,1.6),(q*.2,.03,1.45)],[.035,.045,.042,.005],'cabp' if q<0 else 'cabw') for q in(-1,1)]; HD(es((0,-.03,1.84),(.125,.13,.08)),'cabp'); HD(es((0,-.03,1.9),(.085,.1,.05)),'cabp'); HD(es((.03,.0,1.925),(.04,.07,.02)),'cabb')
''',fim='''
some(range(len(RAB)))
CP.hide_render=False; CPV.scale=(1.0,.95,.92); TF=bpy.data.meshes.new('tufos'); TFO=bpy.data.objects.new('tufos',TF); sc.collection.objects.link(TFO); TFO.parent=CPV; [TF.materials.append(M[k]) for k in('pelo','pelo2')]; me.materials[0]=M['pelo']; me.materials[1]=M['pelo2']
_cap0=capa
def capa(sw,on):
    _cap0(sw,on); v=[q.co.copy() for q in me.vertices]; V=[]; F=[]; W=NX+1
    for r_,j in enumerate(range(0,NY+1,3)):
        for i in range(1+(r_%2),NX,3):
            a=v[j*W+i-1]; b=v[j*W+min(NX,i+2)]; c=v[j*W+i]; e=v[min(NY,j+4)*W+i] if j+3<=NY else c+(c-v[(j-3)*W+i]); n=len(V); V+=[a+Vector((0,-.012,0)),b+Vector((0,-.012,0)),c+Vector((0,-.03,0)),e+Vector((0,-.05,0))]; F+=[(n,n+2,n+3),(n+2,n+1,n+3)]
    TF.clear_geometry(); TF.from_pydata([tuple(q) for q in V],[],F); TF.update(); [setattr(p,'material_index',1 if (p.index//2*7919)%5<1 else 0) for p in TF.polygons]
''')
# ---------- Murgash: Xamã do Lobo Branco
SK18['brul']=dict(cores="pano=(232,212,170),pano2=(206,182,138),borda=(166,122,76),panof=(104,68,50),pelo=(246,238,222),pelo2=(212,198,176),rubro=(186,38,44),mad=(130,80,54),couroe=(88,56,44),tealg=(44,206,196)",
 tira=lambda n,b,m,w: n in(15,16,18,20,21,22,23,24,25,26,27,28,29) or b.startswith('calf') and m=='couroc',
 pinta=lambda n,b,m,w: 'couroe' if b.startswith('spine') and m=='pano' and w.z<1.5 else 'pelo' if n==95 else 'rubro' if cla(b) and m=='pano' and w.z>1.45 else 'couro' if cla(b) and m in('pano','borda') else 'couro' if b.startswith('lowerarm') and m=='faixa' else 'couroe' if b.startswith('lowerarm') and m=='faixa2' else None,
 cab=lambda n,m,z: 'pelo' if m=='pano' and z[2]<1.8 else None if m in('pano','corda') else 'pelo2' if m=='borda' else m,
 add='''
HD(es((0,-.03,1.87),(.15,.15,.09)),'pelo'); HD(co((0,.07,1.885),(0,.2,1.87),.075,.036,9),'pelo'); HD(es((0,.205,1.878),(.026,.018,.02)),'preto'); HD(cx((0,.08,1.935),(.028,.2,.02),(-.1,0,0),.004),'rubro'); [HD(es((q*.05,.115,1.92),(.016,.013,.013)),'olho') for q in(-1,1)]
for q in(-1,1): HD(co((q*.095,-.02,1.92),(q*.125,-.03,2.08),.05,.003,6),'pelo'); HD(co((q*.098,.0,1.93),(q*.122,-.012,2.04),.026,.002,5),'borda'); HD(co((q*.045,.17,1.855),(q*.046,.175,1.8),.014,.002,5),'osso'); HD(co((q*.08,.12,1.85),(q*.082,.125,1.8),.012,.002,5),'osso')
gola(.24,1.52,'pelo','pelo2',20,.28,.13,.06)
for q in(-1,1):
    [pe((q*(.12+.03*(k%2)),.17,1.47-.09*k),(q*(.13+.03*(k%2)),.225,1.3-.09*k),.065,'pelo' if k%3 else 'pelo2',S3 if k<2 else S1,6) for k in range(4)]; [PQ(cx((q*(.15+.015*(-1)**k),.225,1.42-.05*k),(.02,.014,.055),(0,q*.5*(-1)**k,0),.003),'rubro') for k in range(3)]
    c=cl_(q)
    for k in range(3): a,b=Vector((q*(.3+.03*k),-.1+.03*k,1.52-.05*k)),Vector((q*(.46+.03*k),-.13+.03*k,1.72-.1*k)); PQ(co(a,b,.022,.02,8),'osso',c); [PQ(es(b+Vector((q*dx,0,dz)),(.032,.03,.03)),'osso',c) for dx,dz in((.018,-.012),(-.012,.02))]
    [CV([(q*.17,.1,.98),(q*.22,.13,1.0),(q*.25,.16,1.08)],[.03,.028,.004],'osso','pelvis')]
PQ(to((0,0,1.03),.21,.034,(1.05,.88,1)),'couroe','pelvis'); los((0,.22,1.03),.1,.05,m='rubro',b='pelvis'); PQ(to((0,.255,1.03),.03,.009,(1,1,1),(math.pi/2,0,0)),'couroe','pelvis'); PQ(to((-.19,.15,.9),.032,.011,(1,1,1),(math.pi/2,0,.6)),'tealg','pelvis')
T(cx((0,.24,.72),(.17,.03,.52)),'pelo'); T(cx((0,.25,.73),(.115,.03,.5)),'couroe'); ponta(0,.24,.47,.33,.12,'pelo') if 'ponta' in globals() else 0; [T(cx((0,.27,.9-.085*k),(.1,.02,.022),b=.006),'osso') for k in range(5)]; [T(es((q*.052,.272,.9-.085*k),(.017,.014,.018)),'osso') for q in(-1,1) for k in range(5)]
for sg in(-1,1): X=XR(sg); [PQ(co(X(.6+.06*k,.05,.05),X(.62+.06*k,.11,.12),.024,.003,6),'osso','lowerarm'+lado(sg)) for k in range(3)]
QS(.6); Q(es((0,-.02,.92),(.085,.11,.075)),'pelo'); Q(co((0,.03,.9),(0,.2,.89),.07,.036,9),'pelo'); Q(co((0,.03,.8),(0,.16,.74),.045,.022,8),'pelo2'); [Q(co((q*.045,-.06,.96),(q*.06,-.09,1.06),.03,.003,5),'pelo2') for q in(-1,1)]; [Q(es((q*.06,.06,.945),(.022,.026,.02)),'fogo') for q in(-1,1)]; [Q(co((q*.03,y,.86),(q*.03,y+.005,.8),.013,.002,5),'osso') for q in(-1,1) for y in(.1,.15,.19)]
Q(co((0,.08,.68),(0,.08,.8),.004,.045,5,False),'energia'); Q(co((0,.08,.8),(0,.08,.88),.045,.01,5,False),'energia'); [QC([(q*.02,0,.62),(q*.1,.0,.68),(q*.1,.05,.8)],[.03,.028,.004],'osso') for q in(-1,1)]; Q(co((0,-.1,.86),(0,-.11,.62),.006,.006,5),'couroe'); Q(co((0,-.11,.62),(0,-.11,.5),.024,.004,6),'osso')
''',fim='''
_bs18=base
def base(nome,f):
    global CORRE; CORRE=nome=='Sprint_Loop'; _bs18(nome,f)
_mt18=manto
def manto(sw,on): _mt18(sw*(.45 if globals().get('CORRE') else 1),on)
_co18=corpo
def corpo(*a,**k): _co18(*a,**k); globals()['CORRE']=(a[4] if len(a)>4 else k.get('pes',1))==0
''')
# ---------- Thrakar: Coração da Forja
SK18['thrl']=dict(cores="ferro=(96,92,102),ferroc=(146,142,154),lava=(255,126,24),lavac=(255,214,92),calca=(112,74,48),couro=(124,82,52),couroe=(66,50,48),lam=(74,72,82),lamc=(150,148,160),faixa=(124,82,52),faixa2=(96,92,102),osso2=(196,186,172),verm=(66,50,48),verms=(66,50,48)",bri=('lava','lavac'),
 tira=lambda n,b,m,w: 15<=n<=18 or 20<=n<=37 or cla(b) and m in('pelo','pelo2','couro','tinta') or b.startswith('calf') and m in('pelo','pelo2','corda'),
 pinta=lambda n,b,m,w: 'ferro' if b.startswith('foot') or b.startswith('calf') and m=='couro' else 'ferroc' if b.startswith('ball') else 'couro' if b.startswith('thigh') else 'couroe' if b=='upperarm_r' else 'ferro' if b.startswith('lowerarm') and m=='faixa2' else 'couroe' if b=='pelvis' and m=='verm' else None,
 add='''
semT(); PQ(es((0,-.055,1.33),(.28,.16,.22)),'couroe'); PQ(es((0,-.03,1.14),(.215,.16,.14)),'couroe',S1); PQ(es((-.1,.03,1.36),(.17,.18,.2)),'ferro'); PQ(es((-.03,.0,1.5),(.22,.17,.09)),'ferro'); PQ(to((.0,.0,1.52),.17,.032,(1.1,1,1),(.1,0,0)),'ferroc'); [PQ(es((x,.2-.3*(x+.08)**2,z),(.018,.014,.018)),'ferroc') for x,z in((-.17,1.45),(-.03,1.44),(-.17,1.27),(-.04,1.24))]; [PQ(es((x,.205-.3*(x+.08)**2,z),(.024,.014,.024)),'lava') for x,z in((-.13,1.37),(-.07,1.33),(-.12,1.29))]
PQ(to((0,0,1.02),.205,.05,(1.05,.86,1)),'ferro','pelvis'); PQ(cx((0,.2,1.02),(.2,.06,.15),b=.03),'ferroc','pelvis'); [PQ(cx((x,.232,1.02),(.026,.02,.085),b=.01),'lava','pelvis') for x in(-.045,0,.045)]
for i in range(8):
    a=i*math.tau/8+.39; PQ(cx((math.sin(a)*.2,math.cos(a)*.17,.88),(.15,.04,.17),(.15,0,-a),.012),'ferro' if i%2 else 'couro','pelvis')
for sg in(-1,1):
    l=lado(sg); x=sg*.14; X=XR(sg)
    PQ(es((x+sg*.025,.03,.79),(.15,.165,.12)),'ferro','thigh'+l); PQ(to((x+sg*.02,.0,.7),.155,.02),'ferroc','thigh'+l); PQ(co((x+sg*.1,.06,.8),(x+sg*.19,.08,.85),.032,.003,6),'ferroc','thigh'+l)
    PQ(es((x,.075,.56),(.13,.11,.11)),'ferro','calf'+l); PQ(co((x,-.02,.45),(x,-.045,.2),.158,.138,12),'ferro','calf'+l); PQ(to((x,-.025,.42),.155,.02),'ferroc','calf'+l); [PQ(es((x+dx,.182,.57+dz),(.018,.014,.018)),'lava','calf'+l) for dx,dz in((-.035,.02),(.035,.02),(0,-.03))]; [PQ(co((x+dx,.13,.48),(x+dx*2.1,.22,.68),.042,.003,6),'ferroc','calf'+l) for dx in(-.06,.06)]; PQ(co((x,.12,.45),(x,.17,.34),.05,.003,4,False),'ferroc','calf'+l)
    PQ(co((x,-.015,.42),(x,-.045,.12),.115,.12,10),'couro','calf'+l); PQ(cx((x,.1,.27),(.15,.05,.18),b=.02),'ferroc','calf'+l); PQ(cx((x+sg*.05,.128,.27),(.022,.02,.075),b=.006),'lava','calf'+l); PQ(to((x,-.04,.13),.12,.026),'ferroc','calf'+l); [PQ(co((x+dx,.14,.07),(x+dx*1.3,.2,.14),.026,.003,6),'ferroc','ball'+l) for dx in(-.05,0,.05)]
    PQ(co(X(.6),X(.82),.1,.085,10),'couro','lowerarm'+l); [PQ(to(X(x_),.1-.06*(x_-.6),.022,(1,1,1),(0,math.pi/2,0)),'ferro','lowerarm'+l) for x_ in(.6,.8)]; PQ(cx(X(.7,.02,.09),(.12,.1,.03),b=.012),'ferro','lowerarm'+l); PQ(es(X(.7,.05,.105),(.02,.02,.012)),'lava','lowerarm'+l)
c='clavicle_r'
PQ(es((.35,-.03,1.5),(.18,.18,.13),(0,.3,0)),'ferro',c); PQ(es((.42,.06,1.44),(.12,.13,.1)),'ferro',c); PQ(co((.4,.1,1.46),(.44,.25,1.4),.1,.06,9),'ferro',c); PQ(es((.43,.23,1.385),(.052,.03,.022)),'lava',c); [PQ(co((.43+dx,.24,1.38),(.43+dx,.245,1.27-.03*(k%2)),.012,.007,6),'lavac' if k%2 else 'lava',c) for k,dx in enumerate((-.03,.0,.03))]
[PQ(es((.4+q*.06,.17,1.5),(.026,.02,.016),(0,q*.4,0)),'lava',c) for q in(-1,1)]; CV([(.5,.08,1.44),(.6,.14,1.42),(.63,.23,1.48)],[.05,.042,.004],'ferroc',c); CV([(.33,.06,1.55),(.28,.12,1.65),(.3,.2,1.72)],[.05,.04,.004],'ferroc',c); [PQ(co((.36+.06*k,-.06,1.6-.04*k),(.38+.09*k,-.09,1.72-.05*k),.034,.003,6),'ferroc',c) for k in range(3)]
c='clavicle_l'
PQ(es((-.35,-.05,1.5),(.17,.18,.12),(0,-.35,0)),'ferro',c); PQ(cx((-.35,-.02,1.545),(.24,.24,.07),(0,-.35,0),.03),'ferroc',c); [PQ(co((-.27-.1*k,y,1.57-.04*k),(-.31-.15*k,y*1.4,1.74-.08*k),.042,.003,7),'ferroc',c) for k in(0,1) for y in(-.1,.05)]; [PQ(es((-.33-.05*(k%2),.105,1.52-.035*(k//2)),(.016,.012,.016)),'lava',c) for k in range(6)]; PQ(es((-.45,-.05,1.4),(.11,.14,.07),(0,-.8,0)),'couro',c)
QC([(.0,-.032,.42),(.05,-.034,.6),(-.01,-.034,.78),(.05,-.034,.95),(.03,-.034,1.12),(.07,-.034,1.24)],[.016,.02,.017,.02,.016,.005],'lava'); QC([(.0,.032,.42),(.05,.034,.6),(-.01,.034,.78),(.05,.034,.95),(.03,.034,1.12),(.07,.034,1.24)],[.016,.02,.017,.02,.016,.005],'lava'); Q(es((.0,0,.36),(.1,.075,.075)),'ferro'); [Q(co((.03,s*.06,.37),(.13,s*.13,.42),.035,.003,6),'osso2') for s in(-1,1)]; [Q(es((.06,s*.06,.39),(.018,.014,.014)),'lava') for s in(-1,1)]
''')
# ---------- Sylveth: Coruja da Meia-Noite
SK18['sylo']=dict(cores="verde=(62,52,146),verde2=(44,36,108),capaz=(214,232,252),barra=(158,188,236),prata=(196,164,214),prata2=(186,148,206),creme=(62,52,146),couro=(62,52,146),couroe=(186,148,206),calca=(48,40,112),mad=(186,148,206),mad2=(110,90,180),gema=(120,226,255),coura=(62,52,146),pena=(214,232,252),pena2=(158,188,236)",
 tira=lambda n,b,m,w: 28<=n<=41 or n in(43,44,45,46,47) or n==9 or 102<=n<=103,
 pinta=lambda n,b,m,w: 'couroe' if b=='pelvis' and m=='couro' else None,
 add='''
for k in range(7): a=(k-3)*.45; pe((math.sin(a)*.05,.13+math.cos(a)*.03,1.42),(math.sin(a)*.15,.19,1.42-.1-.04*math.cos(a)),.045,'pena' if k%2 else 'pena2')
estr(0,.21,1.42,.05,'gema'); [CV([(q*.02,.15,1.2),(q*.1,.145,1.25),(q*.15,.09,1.33)],[.014]*3,'couroe') for q in(-1,1)]; [CV([(q*.01,.13,1.12),(q*.08,.13,1.14),(q*.14,.06,1.2)],[.013]*3,'couroe',S1) for q in(-1,1)]
los((0,.17,1.02),.075,.05,m='couroe',b='pelvis'); los((0,.19,1.02),.045,.05,m='gema',b='pelvis')
for i in range(14):
    a=i*math.tau/14+.2; f_=abs(math.atan2(math.sin(a),math.cos(a))); pe((math.sin(a)*.15,math.cos(a)*.13,1.02),(math.sin(a)*.25,math.cos(a)*.21,.8-.1*(f_>.5)-.03*(i%2)),.062,'pena' if i%2 else 'pena2','pelvis')
for a_ in(-.95,.95,-1.6,1.6,-2.25,2.25,-2.85,2.85): faixa('pelvis',(math.sin(a_)*.14,math.cos(a_)*.12,1.0),a_,.76,.15,.3,'verde' if abs(a_)<1 or abs(a_)>2.5 else 'verde2','couroe',.7,.17,.1,None,abs(a_)<1)
for sg in(-1,1):
    c=cl_(sg); X=XR(sg); l=lado(sg); PQ(es((sg*.31,-.05,1.5),(.14,.14,.075),(0,sg*.35,0)),'verde',c); PQ(to((sg*.34,-.05,1.465),.13,.017,(1,1.06,1),(0,sg*.4,0)),'couroe',c); CV([(sg*.24,-.04,1.54),(sg*.36,-.04,1.6),(sg*.47,-.05,1.7)],[.04,.036,.004],'couroe',c); CV([(sg*.28,.07,1.52),(sg*.34,.085,1.49),(sg*.4,.075,1.5)],[.006,.013,.005],'gema',c)
    [pe((sg*.38,-.05+math.sin(b_)*.1,1.42),(sg*(.5-.02*(k%2)),-.05+math.sin(b_)*.22,1.2+.03*(k%3)),.05,'pena' if k%2 else 'pena2',c) for k,b_ in enumerate((-1.3,-.8,-.3,.3,.8,1.3))]
    PQ(to(X(.74),.06,.016,(1,1,1),(0,math.pi/2,0)),'couroe','lowerarm'+l); PQ(es(X(.62,.0,.06),(.05,.02,.014)),'gema','lowerarm'+l); x=sg*.1; [los((x,.08-.02*k,.5-.16*k),.055,.04,m='couroe',b='calf'+l) for k in(0,1)]; los((x,.1,.5),.03,.04,m='gema',b='calf'+l)
PQ(es((-.92,-.07,1.385),(.045,.045,.04)),'gema','hand_l')
QS(.6)
for q in(-1,1): QC([(0,0,.62),(0,0,.7),(q*.095,q*.095,.8),(q*.11,q*.11,.96),(q*.06,q*.06,1.12)],[.038,.038,.045,.036,.004],'prata'); Q(co((q*.095,q*.095,.8),(q*.16,q*.16,.74),.028,.003,5),'prata')
Q(co((0,0,.78),(0,0,.92),.004,.055,5,False),'gema'); Q(co((0,0,.92),(0,0,1.1),.055,.003,5,False),'gema')
''')

# ---------- lobisomens das skins do Fenric (sem roupa, sempre roxos)
SK18['fenls']=dict(cores="pelo=(58,66,170),pelo2=(38,42,120),ponta=(250,214,110),gema=(250,214,110),marca=(255,226,130),olho=(140,214,255),orelha=(120,90,190),estr=(255,232,150),pele=(140,92,184),pele2=(106,66,150)",bri=('estr',),add="estr(0,.2,1.36,.09,'estr'); [PQ(es(p,(.013,.012,.013)),'estr') for p in((-.12,.17,1.42),(.13,.165,1.4),(-.09,.18,1.27),(.1,.175,1.26))]\n")
SK18['fenlp']=dict(cores="pelo=(74,48,130),pelo2=(50,32,92),ponta=(70,214,216),gema=(70,214,216),marca=(90,230,230),olho=(90,236,236),orelha=(110,70,150)")
SK18['fenlx']=dict(cores="pelo=(92,150,214),pelo2=(62,104,170),ponta=(206,240,255),gema=(120,224,255),marca=(170,236,255),olho=(150,236,255),orelha=(150,110,190),gelo=(120,220,252),osso=(170,236,255)",add="""
for q in(-1,1): [PQ(co((q*(.2+.06*k),-.08,1.5-.02*k),(q*(.26+.09*k),-.14,1.7-.05*k),.036,.003,5,False),'gelo',cl_(q)) for k in range(3)]
""")
