# 15 skins de 27/dez/2026: 12 de raça (10 capítulos da história: leão, alcateia, fênix, lua antiga) e 3 de fragmento. Mesmo formato de skins18_pecas.py.
H15='''
_l15=los
def los(l,s,esp=.03,r=(0,0,0),m='ouro',b=None): return _l15(l,s,esp,r,m,b or S3)
def troca_(OB,de,pa): [o_.data.materials.__setitem__(0,M[pa]) for o_ in OB.children if o_.type=='MESH' and o_.data.materials and o_.data.materials[0].name.split('.')[0] in de]
def leao_(b,x,y,z,s=1,f=(0,1),m='leaob',m2='leaos',tl=.42):   # cabeça de leão com juba, olhando um pouco para cima
    fx,fy=f; q=math.hypot(fx,fy); fx/=q; fy/=q; ct,st_=math.cos(tl),math.sin(tl)
    def F(a,c,h): a,h=a*ct-h*st_,a*st_+h*ct; return (x+fx*a*s-fy*c*s,y+fy*a*s+fx*c*s,z+h*s)
    for r_,R_,n_ in((0,.17,11),(1,.12,9)):
        for k in range(n_): a=k*math.tau/n_+.3*r_; pe(F(-.03+.05*r_,math.sin(a)*.05,math.cos(a)*.05),F(-.09+.06*r_,math.sin(a)*R_,math.cos(a)*R_),.06*s,m2 if r_==0 else (m if k%2 else m2),b,5)
    PQ(es(F(.05,0,.02),(.078*s,.078*s,.078*s)),m,b); PQ(es(F(.12,0,-.02),(.05*s,.05*s,.04*s)),m,b); PQ(es(F(.155,0,.012),(.027*s,.027*s,.018*s)),'leaop',b); PQ(es(F(.14,0,-.062),(.045*s,.045*s,.018*s)),'leaop',b)
    for q_ in(-1,1): PQ(es(F(.113,q_*.045,.045),(.018*s,.018*s,.014*s)),'ouro',b); PQ(es(F(.03,q_*.075,.08),(.028*s,.028*s,.03*s)),m2,b)
def lobo_(b,x,y,z,s=1,f=(0,1),m='ferro',m2='ferroc',ol='olhol',FN=None):   # cabeça de lobo de metal
    PP=FN or (lambda o,mm:PQ(o,mm,b)); fx,fy=f; q=math.hypot(fx,fy); fx/=q; fy/=q; F=lambda a,c,h:(x+fx*a*s-fy*c*s,y+fy*a*s+fx*c*s,z+h*s)
    PP(es(F(0,0,0),(.08*s,.08*s,.07*s)),m); PP(co(F(.03,0,.0),F(.155,0,-.022),.052*s,.026*s,8),m2); PP(co(F(.03,0,-.045),F(.12,0,-.07),.034*s,.016*s,7),m); PP(es(F(.158,0,-.012),(.018*s,.018*s,.014*s)),'preto')
    for q_ in(-1,1):
        PP(co(F(-.01,q_*.05,.04),F(-.04,q_*.075,.135),.034*s,.003,5),m2); PP(es(F(.06,q_*.04,.03),(.015*s,.015*s,.012*s)),ol); PP(co(F(.12,q_*.02,-.03),F(.12,q_*.02,-.07),.01*s,.001,4),'osso')
        for k in range(3): PP(co(F(-.01-.02*k,q_*.05,.0-.02*k),F(-.05-.02*k,q_*.12,-.03-.035*k),.03*s,.002,4,False),m if k%2 else m2)
def asa_(sg,m1='ouro',m2='ouroc',e=1,c=None):   # ombreira de penas de ouro
    c=c or cl_(sg); PQ(es((sg*.29,-.05,1.5),(.14,.14,.08),(0,sg*.4,0)),m1,c)
    for r_,(n_,x0,x1,z0,z1,w) in enumerate(((6,.3,.62,1.44,1.36,.17),(6,.27,.57,1.5,1.5,.15),(5,.23,.48,1.55,1.63,.12))):
        for k in range(n_): t=k/(n_-1)*2-1; pe((sg*x0,-.05+t*w*.45,z0),(sg*(x0+(x1-x0)*e*(1-.16*abs(t))),-.05+t*w*1.35,z1-.03*(k%2)),.062,m2 if (k+r_)%2 else m1,c)
def cruz_(b,x,y,z,s,m,FN=None):   # cruz de pontas largas
    for dx,dz in((0,1),(0,-1),(1,0),(-1,0)): o=co((x+dx*s*.1,y,z+dz*s*.1),(x+dx*s,y,z+dz*s),s*.12,s*.46,4,False); (FN(o,m) if FN else PQ(o,m,b))
def crista_(b,x,y,z,r,m,g=.03,ab=0,FN=None):   # lua crescente deitada para cima
    o=CV0([(x+math.sin(a)*r,y,z-math.cos(a)*r) for a in(-2.35+ab,-1.6+ab,-.8+ab,0+ab,.8+ab,1.6+ab,2.35+ab)],[.003,g*.6,g*.95,g*1.15,g*.95,g*.6,.003]); (FN(o,m) if FN else PQ(o,m,b))
def saiote_(m,m2,n,lg,w0,w1,R=.17,esc=None,z=1.0,k=.7,pul=()):   # saia de panos que balançam
    for i in range(n):
        a=i*math.tau/n
        if i in pul: continue
        faixa('pelvis',(math.sin(a)*R*.9,math.cos(a)*R*.78,z),a,lg,w0,w1,m if i%2==0 or not esc else esc,m2,k,.15,.05)
'''
def S15(k,**d): d['fim']=d.get('fim','')+"\nif 'GS' in os.environ: G.scale=[v*float(os.environ['GS']) for v in G.scale]\n"; d['add']='\nPK_=P; P=_P0\n'+H15+d.get('add','')+'\nP=PK_\n'; SK18[k]=d
_OU="ouro=(236,170,44),ouroc=(255,218,104)"
# ---------- HUMANOS (leão)
S15('palh',cores="aco=(206,206,222),acoc=(248,248,254),malha=(52,60,120),"+_OU+",azul=(38,70,190),azule=(46,84,214),noite=(28,50,150),dobra=(30,54,160),vinho=(38,72,200),leao=(240,180,56),couro=(112,70,50),cabo=(40,76,204),olho=(50,120,230),gema=(50,120,255),leaob=(240,236,236),leaos=(158,152,176),leaop=(104,94,120)",
 tira=lambda n,b,m,w: 57<=n<=61 or b=='clavicle_l' and (abs(w.x)>.46 or w.z>1.53 or m=='gema' and abs(w.x)>.3 or m=='ouro' and abs(w.x)>.36),
 pinta=lambda n,b,m,w: 'azul' if n in(3,) else 'acoc' if b.startswith('lowerarm') and m=='aco' else 'couro' if b.startswith('hand') else None,
 add='''
PQ(to((0,.01,1.545),.125,.05,(1.05,1.05,.8),(.12,0,0)),'azul'); PQ(to((0,.03,1.505),.15,.042,(1.05,1.05,.8),(.18,0,0)),'azule')
for sg in(-1,1):
    c=cl_(sg); leao_(c,sg*.37,.0,1.5,1.12,(sg*.75,.7)); PQ(to((sg*.33,-.05,1.5),.17,.026,(1,1.08,1),(0,sg*.62,0)),'ouroc',c); PQ(to((sg*.41,-.05,1.41),.15,.022,(1,1.08,1),(0,sg*.75,0)),'ouro',c)
    PQ(co((sg*.19,.17,1.47),(sg*.19,.205,1.47),.052,.045,14),'ouroc'); estr(sg*.19,.213,1.47,.03,'gema'); faixa(S3,(sg*.2,.17,1.43),sg*.3,.34,.06,.12,'azule','noite',.5,.06,.05,None,False)
[PQ(co((q*.045,.205,1.425),(q*.045,.2,1.475),.018,.003,4),'ouroc') for q in(-1,0,1)]
for y in(-1,1): leao_y=y; Q(es((0,y*.17,.8),(.06,.035,.07)),'ouro'); [Q(co((math.sin(a)*.03,y*.165,.8+math.cos(a)*.03),(math.sin(a)*.11,y*.16,.8+math.cos(a)*.12),.034,.002,4,False),'ouroc') for a in[k_*math.tau/9 for k_ in range(9)]]; [Q(es((q*.024,y*.203,.822),(.01,.008,.008)),'preto') for q in(-1,1)]; Q(es((0,y*.205,.79),(.018,.012,.014)),'preto')
''',fim='''
me.materials.clear(); [me.materials.append(M[k]) for k in('vinho','ouro','noite','noite','ouro','dobra')]; q_=CP.modifiers[0]; q_.material_offset=3; q_.material_offset_rim=1; [setattr(f_,'material_index',2) for f_ in me.polygons if f_.index//NX<NY-2 and f_.index%NX in(3,7,11,14)]
''')
S15('ignh',cores="roupa=(246,238,224),roupa2=(212,200,196),manga=(246,238,224),bota=(238,228,216),capa=(38,72,200),verms=(38,72,200),calca=(58,50,88),corpete=(246,238,224),gema=(50,120,255),fogo=(255,104,20),energia=(255,190,48),luz=(255,246,190),chama=(255,170,60),"+_OU+",leaob=(240,236,236),leaos=(158,152,176),leaop=(104,94,120),azulf=(28,50,150)",
 tira=lambda n,b,m,w: 14<=n<=27 or cla(b) and abs(w.x)>.3 and w.z>1.45 or n in(35,41),
 pinta=lambda n,b,m,w: 'capa' if n in(5,28) else 'roupa' if b in('spine_01','spine_03') and m=='pele' and n!=6 else 'roupa' if b.startswith(('upperarm','lowerarm')) and m=='pele' else 'calca' if b.startswith('thigh') and m in('roupa','pele') else 'calca' if b.startswith('thigh') and m=='bota' else 'capa' if n in(5,11,28) else 'ouro' if b.startswith('ball') else None,
 add='''
[PQ(es((q*.13,.03,1.33),(.09,.15,.17)),'capa') for q in(-1,1)]; PQ(es((0,-.065,1.35),(.18,.12,.2)),'capa'); PQ(co((0,-.02,1.02),(0,-.02,1.26),.165,.15,20),'capa',S1); PQ(co((0,-.045,.84),(0,-.03,1.06),.215,.17,20),'capa','pelvis'); PQ(co((0,.03,1.02),(0,.035,1.26),.14,.13,20),'roupa',S1); [CV([(q*.05,.16,1.5),(q*.075,.18,1.36),(q*.05,.15,1.2)],[.013]*3,'ouroc') for q in(-1,1)]
HD(es((0,-.1,1.93),(.07,.07,.06)),'cab'); HD(to((0,-.07,1.9),.062,.018,(1,1,1),(.7,0,0)),'ouro'); PQ(co((0,.185,1.3),(0,.18,1.38),.022,.003,5),'ouroc'); PQ(es((0,.183,1.3),(.024,.014,.028)),'ouro'); PQ(to((0,-.01,1.545),.105,.05,(1.1,1.05,1.0),(.15,0,0)),'capa'); PQ(to((0,.0,1.585),.12,.014,(1.1,1.05,1),(.15,0,0)),'ouroc')
los((0,.17,1.02),.07,.05,m='ouroc',b='pelvis'); los((0,.19,1.02),.045,.05,m='gema',b='pelvis')
for a_ in(-1.0,1.0,-1.75,1.75,-2.5,2.5,3.14): faixa('pelvis',(math.sin(a_)*.15,math.cos(a_)*.125,1.07),a_,.8,.18,.34,'capa','ouro',.75,.16,.08,'ouroc' if abs(a_)<2 else None)
PQ(cx((-.225,.075,.875),(.075,.15,.18),(0,.1,-.12),.01),'capa','pelvis'); PQ(cx((-.262,.075,.875),(.016,.07,.08),(0,.1,-.12),.004),'ouro','pelvis')
for sg in(-1,1):
    c=cl_(sg); leao_(c,sg*.33,-.01,1.48,.86,(sg*.7,.72)); PQ(to((sg*.34,-.05,1.43),.135,.02,(1,1.08,1),(0,sg*.55,0)),'ouro',c); PQ(co((sg*.16,.15,1.46),(sg*.16,.185,1.46),.042,.036,12),'ouroc'); estr(sg*.16,.19,1.46,.024,'gema'); faixa(S3,(sg*.17,.155,1.43),sg*.35,.24,.05,.1,'capa','azulf',.5,.06,.04,None,False)
    x=sg*.11; leao_('calf'+lado(sg),x,.07,.5,.5); PQ(co(XR(sg)(.6),XR(sg)(.76),.086,.07),'roupa','lowerarm'+lado(sg)); PQ(es(XR(sg)(.67,.0,.075),(.035,.03,.02)),'ouro','lowerarm'+lado(sg))
''',fim="CP.hide_render=True; rabo_alto((0,-.14,1.92),range(7),.62,1.3,1.6)\n")
S15('auh',cores="tunica=(250,240,220),tunica2=(214,196,178),painel=(38,72,200),painel2=(28,50,150),capa=(38,72,200),capuz=(38,72,200),manga=(250,240,220),mad=(248,240,228),mad2=(255,250,240),calca=(214,196,178),couro=(238,226,206),gema=(50,120,255),energia=(255,214,96),"+_OU+",leaob=(240,236,236),leaos=(158,152,176),leaop=(104,94,120)",
 tira=lambda n,b,m,w: n==59 or 22<=n<=26,
 pinta=lambda n,b,m,w: 'tunica' if n in(0,3) else None,
 add='''
c=co((0,-.045,1.27),(0,-.035,1.53),.31,.13,28); c.scale=(1.12,.74,1); PQ(c,'capa'); c=to((0,-.045,1.272),.31,.016,(1.12,.74,1)); PQ(c,'ouro')
PQ(co((0,.2,1.45),(0,.235,1.45),.055,.05,16),'ouroc'); leao_(S3,0,.215,1.45,.36); [los((x,y,1.225),.03,.025,m='gema',b=S3) for x,y in((-.2,.14),(-.1,.195),(.1,.195),(.2,.14))]
PQ(cx((-.27,.12,.9),(.06,.14,.17),(0,.12,-.2),.01),'painel','pelvis'); PQ(cx((-.302,.125,.9),(.014,.07,.08),(0,.12,-.2),.004),'ouro','pelvis'); [faixa('pelvis',(math.sin(a_)*.23,math.cos(a_)*.17-.03,1.27),a_,1.06,.2,.38,'capa','ouro',.7,.24,.08) for a_ in(math.pi,2.55,-2.55,1.95,-1.95)]; [PQ(co((q*.03,.17,1.42),(q*.05,.2,1.24),.03,.02,6),'painel') for q in(-1,1)]
for sg in(-1,1): leao_(cl_(sg),sg*.3,-.0,1.5,.8,(sg*.7,.72))
QS(.7); Q(to((0,0,.98),.115,.022,(1,1,1),(0,math.pi/2,0)),'ouroc'); Q(es((0,0,.98),(.045,.1,.1)),'leaos'); Q(co((0,0,.72),(0,0,.87),.03,.055,8),'ouro')
for q in(-1,1): Q(es((q*.045,0,.985),(.04,.062,.066)),'leaob'); Q(es((q*.075,0,.97),(.03,.03,.024)),'leaob'); Q(es((q*.1,0,.98),(.012,.014,.01)),'preto'); [Q(es((q*.075,y,1.005),(.012,.01,.009)),'preto') for y in(-.026,.026)]
[Q(co((0,math.sin(a)*.12,.98+math.cos(a)*.12),(0,math.sin(a)*(.215 if k%2 else .18),.98+math.cos(a)*(.215 if k%2 else .18)),.024,.002,4,False),'ouroc' if k%2 else 'ouro') for k,a in enumerate([k_*math.tau/12 for k_ in range(12)])]; Q(co((0,-.0,.72),(0,0,.66),.04,.03,8),'gema')
''',fim='''
for p_ in SME.polygons:
    i,j=p_.index%NC,p_.index//NC; a=min(i,NC-1-i); p_.material_index=2 if j>=NR-2 else 3 if a<=1 or a>NC*.27 else 2 if a==2 else 1 if a%4==3 else 0
''')
# ---------- ORCS (alcateia)
_AL="ferro=(104,98,110),ferroc=(166,160,176),olhol=(255,200,50),rub=(168,26,40),rubs=(118,18,32),pelog=(226,190,122),pelod=(56,50,60)"
_ESP='''
def lam_(c,x,y,z,sg,s=1,m='ferroc'):   # lâmina curva que sobe do ombro
    CV([(x,y,z),(x+sg*.07*s,y,z+.1*s),(x+sg*.06*s,y-.01,z+.22*s),(x-sg*.02*s,y-.02,z+.34*s)],[.05*s,.055*s,.036*s,.003],m,c); CV([(x+sg*.012,y+.022,z+.02),(x+sg*.07*s,y+.028,z+.1*s),(x+sg*.055*s,y+.02,z+.2*s)],[.03*s,.032*s,.005],'rub',c)
def corr_(b,x,y,z,n,m='ferroc'): [PQ(to((x,y,z-.042*k),.021,.008,(1,1,1.25),(math.pi/2 if k%2 else 0,(k%2)*1.4,math.pi/2 if k%2==0 else 0)),m,b) for k in range(n)]
def espi_(c,P,D,r,m='ferroc'): PQ(co(P,tuple(p+d for p,d in zip(P,D)),r,.003,7),m,c)
'''
S15('bruh',cores="pano=(142,22,38),pano2=(100,16,30),borda=(156,150,166),panof=(142,22,38),pelo=(226,190,122),pelo2=(58,52,62),couro=(76,54,52),couroc=(156,150,166),couroe=(52,42,46),mad=(126,26,40),calca=(66,48,48),cristal=(166,92,255),chifre=(156,150,166),"+_AL,bri=('cristal',),
 tira=lambda n,b,m,w: 133<=n<=137 or b=='clavicle_l' and m in('osso','cristal','chifre') or n in(18,19) or b.startswith('calf') and m in('pelo','pelo2'),
 pinta=lambda n,b,m,w: 'rub' if cla(b) and m=='couro' else 'couroe' if b.startswith('spine') and m=='pele' and n<8 and w.z<1.3 else None,
 cab=lambda n,m,z: 'ferroc' if m in('borda','corda') else m,
 add=_ESP+'''
for q in(-1,1): PQ(es((q*.12,.13,1.25),(.09,.06,.17)),'couroe'); CV([(q*.16,.13,1.42),(q*.14,.19,1.25),(q*.1,.2,1.1)],[.017]*3,'ferroc')
lobo_('pelvis',0,.2,1.02,.95); PQ(to((0,0,1.03),.21,.034,(1.05,.88,1)),'ferro','pelvis')
T(cx((0,.245,.72),(.17,.03,.5)),'ferroc'); T(cx((0,.258,.725),(.12,.03,.48)),'rub'); T(cx((0,.276,.66),(.02,.012,.12),(0,.785,0),.002),'ferroc'); T(cx((0,.276,.66),(.12,.012,.02),(0,.785,0),.002),'ferroc')
[corr_('pelvis',q*.13,.22,.95,5) for q in(-1,1)]
for sg in(-1,1):
    c=cl_(sg); PQ(es((sg*.32,-.05,1.5),(.17,.17,.08),(0,sg*.4,0)),'rub',c); PQ(to((sg*.35,-.05,1.455),.16,.026,(1,1.05,1),(0,sg*.5,0)),'ferroc',c); lam_(c,sg*.36,-.06,1.53,sg,.85); [espi_(c,(sg*.44,.06-.11*k,1.46),(sg*.1,.03,.05),.034) for k in(0,1)]
    PQ(cx((sg*.2,.18,1.47),(.075,.03,.075),(0,.785,0),.01),'ferroc'); corr_(S3,sg*.2,.2,1.4,4)
    for k in range(9): a=-1.4+k*.35; pe((sg*.38,-.05+math.sin(a)*.1,1.44),(sg*(.5+.02*(k%2)),-.06+math.sin(a)*.26,1.25-.04*(k%3)),.06,'pelod' if k%3 else 'pelog',c)
    X=XR(sg); l=lado(sg); PQ(co(X(.6),X(.8),.098,.086,10),'rubs','lowerarm'+l); [PQ(to(X(x_),.096,.018,(1,1,1),(0,math.pi/2,0)),'ferroc','lowerarm'+l) for x_ in(.6,.7,.8)]
    x=sg*.14; PQ(co((x,-.02,.44),(x,-.045,.12),.12,.115,10),'couroe','calf'+l); PQ(cx((x,.08,.34),(.13,.06,.2),b=.02),'rub','calf'+l); [PQ(to((x,-.03,z),.125,.02),'ferroc','calf'+l) for z in(.44,.14)]; [espi_('ball'+l,(x+dx,.14,.06),(dx*.4,.07,.08),.03) for dx in(-.05,0,.05)]
QS(.6); Fq=lambda o,m:Q(o,m); lobo_(None,0,0,.86,1.15,(1,0),FN=Fq); lobo_(None,0,0,.86,1.15,(-1,0),FN=Fq); Q(co((0,0,.6),(0,0,.78),.035,.055,8),'ferro')
for q in(-1,1): QC([(0,q*.05,.8),(0,q*.17,.76),(0,q*.25,.86),(0,q*.22,1.02)],[.03,.045,.04,.003],'ferroc'); QC([(0,q*.07,.84),(0,q*.17,.83),(0,q*.215,.92)],[.03,.045,.006],'rub'); [Q(to((0,q*.17,.7-.045*k),.02,.007,(1,1,1.2),(0,(k%2)*1.57,0)),'ferroc') for k in range(3)]
Q(co((0,0,.92),(0,0,1.02),.02,.05,5,False),'cristal'); Q(co((0,0,1.02),(0,0,1.18),.05,.002,5,False),'cristal')
''',fim="CP.hide_render=True\n")
S15('thrh',cores="couro=(84,62,56),couroe=(56,48,54),pelo=(196,152,96),pelo2=(126,92,62),verm=(168,26,40),verms=(118,18,32),calca=(60,54,62),lam=(66,60,70),lamc=(186,182,198),faixa=(232,216,196),osso=(186,182,198),"+_AL,
 tira=lambda n,b,m,w: 15<=n<=31 or 38<=n<=53 or 145<=n<=205 or b=='clavicle_l' and m!='pele' or 123<=n<=135,
 pinta=lambda n,b,m,w: 'couroe' if b.startswith('spine') and m in('pele','pele2') and w.z<1.34 else 'rub' if b.startswith('calf') and m=='ferro' else 'couroe' if b.startswith(('foot',)) and m=='ferro' else 'couroe' if b.startswith('upperarm') else 'rub' if b.startswith('lowerarm') and m=='ferro' else 'ferro' if b=='pelvis' and m=='ferro' else None,
 add=_ESP+'''
PQ(es((0,-.02,1.35),(.275,.19,.2)),'couroe'); PQ(es((0,.02,1.38),(.22,.19,.16)),'rub'); PQ(es((0,-.0,1.14),(.215,.165,.13)),'couroe',S1); [CV([(q*.22,.08,1.5),(q*.15,.2,1.3),(0,.23,1.22)],[.028]*3,'ferroc') for q in(-1,1)]; [CV([(q*.2,.12,1.52),(q*.1,.19,1.47),(0,.2,1.45)],[.022]*3,'ferroc') for q in(-1,1)]; lobo_(S3,0,.2,1.37,1.05); [PQ(es((q*.17,.18,1.36),(.017,.012,.017)),'ferroc') for q in(-1,1)]
PQ(to((0,0,1.02),.21,.04,(1.05,.88,1)),'couro','pelvis'); PQ(cx((0,.21,1.02),(.17,.05,.17),(0,.785,0),.02),'ferro','pelvis'); PQ(cx((0,.235,1.02),(.09,.04,.09),(0,.785,0),.01),'ferroc','pelvis')
semT(); T(cx((0,.225,.76),(.17,.03,.42)),'rub'); T(cx((0,.24,.76),(.05,.02,.42),b=.004),'verms'); [corr_('pelvis',q*.125,.22,.95,6) for q in(-1,1)]; lobo_('pelvis',0,.23,.6,.6)
for sg in(-1,1):
    c=cl_(sg); l=lado(sg); X=XR(sg)
    PQ(es((sg*.35,-.05,1.5),(.2,.2,.11),(0,sg*.35,0)),'rub',c); PQ(to((sg*.33,-.05,1.525),.17,.03,(1,1.08,1),(0,sg*.3,0)),'ferroc',c); PQ(to((sg*.41,-.05,1.43),.185,.03,(1,1.06,1),(0,sg*.5,0)),'ferroc',c); PQ(es((sg*.45,-.05,1.38),(.15,.17,.08),(0,sg*.7,0)),'rubs',c); PQ(to((sg*.49,-.05,1.33),.155,.024,(1,1.06,1),(0,sg*.7,0)),'ferroc',c)
    [espi_(c,(sg*(.36+.07*k),y,1.57-.045*k),(sg*.06,y*.35,.13),.045) for k,y in((0,.03),(1,-.12),(1.4,.07))]; lam_(c,sg*.22,-.1,1.56,sg,1.15)
    for k in range(9): a=-1.4+k*.35; pe((sg*.45,-.05+math.sin(a)*.12,1.36),(sg*(.58+.02*(k%2)),-.06+math.sin(a)*.25,1.16+.02*(k%3)),.062,'pelog' if k%3 else 'pelo2',c)
    PQ(cx((sg*.2,.2,1.46),(.08,.03,.08),(0,.785,0),.01),'ferroc'); corr_(S3,sg*.2,.22,1.39,5)
    for i,a in enumerate((.55,1.25,2.0,2.75)): a*=sg; PQ(cx((math.sin(a)*.22,math.cos(a)*.19,.88),(.16,.04,.2),(.15,0,-a),.014),'rub','pelvis'); PQ(cx((math.sin(a)*.235,math.cos(a)*.205,.785),(.17,.045,.035),(.15,0,-a),.01),'ferroc','pelvis'); [pe((math.sin(a+d)*.225,math.cos(a+d)*.195,.79),(math.sin(a+d)*.26,math.cos(a+d)*.23,.66),.045,'pelog','pelvis') for d in(-.2,.2)]
    x=sg*.14; PQ(es((x,.09,.6),(.115,.09,.115)),'rub','calf'+l); PQ(to((x,.12,.6),.11,.024,(1,1,1),(math.pi/2-.2,0,0)),'ferroc','calf'+l); espi_('calf'+l,(x,.16,.61),(0,.1,.05),.045); [espi_('ball'+l,(x+dx,.16,.07),(dx*.5,.08,.09),.036) for dx in(-.06,0,.06)]
    PQ(co(X(.58),X(.84),.115,.095,10),'rub','lowerarm'+l); [PQ(to(X(x_),.112-.05*(x_-.58),.022,(1,1,1),(0,math.pi/2,0)),'ferroc','lowerarm'+l) for x_ in(.58,.71,.84)]; [espi_('lowerarm'+l,X(x_,0,.09),(0,0,.09),.03) for x_ in(.64,.77)]
Fq=lambda o,m:Q(o,m); [lobo_(None,.06,s*.05,.36,.8,(.2,s),FN=Fq,ol='ferroc') for s in(-1,1)]
''')
S15('kazh',cores="pedra=(168,26,40),pedrac=(166,160,176),ouro=(156,150,166),couro=(116,76,54),couroe=(58,52,60),verde=(62,56,64),verm=(176,30,44),verms=(130,22,36),corda=(190,146,96),pelo=(226,190,122),pelo2=(186,148,92),gema=(255,200,50),luva=(58,52,60),calca=(74,56,50),malha=(62,56,64),turqb=(48,196,180),"+_AL,
 tira=lambda n,b,m,w: 11<=n<=20 or n in(1000,) or b.startswith('hand') and m=='gema' or b=='clavicle_l' and False,
 pinta=lambda n,b,m,w: 'pele' if False else 'ferroc' if b.startswith('hand') and m in('ouro','pedrac') else 'couro' if n in(21,) else 'rub' if b.startswith('lowerarm') and m=='couro' else 'ferroc' if cla(b) and m=='couroe' and w.z>1.45 else None,
 cab=lambda n,m,z: 'verm' if m in('ouro','corda') else m,
 add=_ESP+'''
PQ(to((0,.01,1.53),.115,.05,(1.05,1,.8),(.12,0,0)),'verm'); PQ(to((0,.03,1.49),.14,.04,(1.05,1,.8),(.2,0,0)),'verms')
PQ(es((0,.07,1.34),(.17,.12,.13)),'rub'); [CV([(q*.17,.1,1.44),(q*.12,.18,1.28),(0,.2,1.17)],[.02]*3,'ferroc') for q in(-1,1)]; lobo_(S3,0,.16,1.37,.92); [CV([(q*.05,.15,1.16-.05*k),(q*.12,.12,1.14-.05*k)],[.009]*2,'corda',S1) for q in(-1,1) for k in(0,1)]
PQ(es((-.2,.09,.92),(.075,.085,.09)),'couro','pelvis'); PQ(to((-.2,.09,.975),.05,.014),'corda','pelvis'); PQ(co((-.09,.2,.9),(-.09,.215,.9),.04,.036,12),'ferroc','pelvis'); [PQ(es((-.14+.03*k,.18,.96-.02*k),(.014,.014,.014)),'turqb','pelvis') for k in range(3)]
for sg in(-1,1):
    c=cl_(sg); X=XR(sg); l=lado(sg); espi_(c,(sg*.42,.02,1.5),(sg*.12,.05,.05),.04); corr_(S3,sg*.19,.13,1.42,4)
    for k in range(9): a=-1.4+k*.35; pe((sg*.33,-.05+math.sin(a)*.1,1.4),(sg*(.45+.02*(k%2)),-.06+math.sin(a)*.22,1.22+.02*(k%3)),.05,'pelo' if k%3 else 'pelo2',c)
    p_=X(.86,.0,.055); lobo_('hand'+l,p_[0],p_[1],p_[2],.72,(sg,.25))
    [espi_('calf'+l,(sg*.16,.02,z),(sg*.08,.02,.04),.026) for z in(.5,.3)]; PQ(es((sg*.11,.09,.33),(.07,.05,.13)),'rub','calf'+l)
''',fim="CP.hide_render=True; troca_(TB,('couroe',),'rub'); troca_(TB,('verm',),'pelod')\n")
# ---------- ELFOS DO SOL (fênix)
_FX=_OU+",esm=(34,190,104),marinho=(58,56,98),marinhoc=(82,80,132)"
S15('lyah',cores="verm=(188,24,42),verms=(136,16,32),vermc=(214,36,52),preto2=(58,56,98),calca=(58,56,98),gema=(226,36,50),capa=(188,24,42),dobra=(136,16,32),aco=(236,214,170),acoc=(255,246,222),cabo=(188,24,42),"+_FX,
 tira=lambda n,b,m,w: cla(b) and m!='pele' or n in(11,12) or b.startswith('thigh') and False,
 pinta=lambda n,b,m,w: 'ouro' if _leg(b) and m in('verm',) else 'calca' if b.startswith('thigh') and m=='vermc' else 'ouroc' if b.startswith('ball') else 'ouro' if b.startswith('lowerarm') and m=='vermc' else None,
 add='''
los((0,.18,1.44),.075,.06,m='ouroc'); los((0,.205,1.44),.05,.05,m='esm'); [CV([(q*.17,.05,1.34),(q*.09,.17,1.29),(0,.19,1.24)],[.02]*3,'ouroc') for q in(-1,1)]
for sg in(-1,1):
    asa_(sg,'ouro','ouroc',1.02); PQ(es((sg*.2,.1,1.52),(.045,.035,.045)),'ouroc',cl_(sg)); PQ(es((sg*.2,.13,1.525),(.03,.02,.03)),'gema',cl_(sg)); l=lado(sg); X=XR(sg)
    for k in range(3): pe(X(.76-.07*k,.0,.06),X(.6-.07*k,.02,.13),.05,'ouroc' if k%2 else 'ouro','lowerarm'+l)
    x=sg*.105; [pe((x+q*.03,.08,.52),(x+q*.14,.03,.66),.045,'ouroc','calf'+l) for q in(-1,1)]; [pe((x+q*.03,.08,.47),(x+q*.15,.02,.55),.04,'ouro','calf'+l) for q in(-1,1)]; los((x,.12,.5),.045,.04,m='gema',b='calf'+l)
HD(to((0,-.09,1.93),.05,.02,(1,1,1),(.9,0,0)),'ouro'); [HD(co((math.sin(a)*.02,-.05,1.93+math.cos(a)*.02),(math.sin(a)*.105,-.055,1.93+math.cos(a)*.105),.026,.004,4,False),'ouroc') for a in(-1.1,-.65,-.2,.2,.65,1.1)]
[o_.__setattr__('hide_render',True) for o_ in ES.children if o_.data.materials and o_.data.materials[0].name.startswith(('ouroc','gema'))]
[E_(co((math.sin(a)*.05,.075,.02+math.cos(a)*.05),(math.sin(a)*r_*.8,.05-.25*(math.sin(a)*r_)**2,.02+math.cos(a)*r_),.034,.003,4,False),'ouroc') for a,r_ in[(k*math.tau/8,.25 if k%2==0 else .17) for k in range(8)]]; E_(co((0,.07,.02),(0,.12,.02),.055,.002,4,False),'esm')
for k in range(16): a=k*math.tau/16; E_(co((math.sin(a)*.2,.0,.02+math.cos(a)*.27),(math.sin(a+.25)*.29,-.05,.02+math.cos(a+.25)*.4),.05,.003,4,False),'ouro' if k%2 else 'ouroc')
''',fim='''
me.materials[0]=M['capa']; me.materials[1]=M['ouro']; me.materials.append(M['dobra']); [setattr(f_,'material_index',2) for f_ in me.polygons if f_.index//NX<NY-2 and f_.index%NX in(2,3,7,11,14,15,19)]; rabo_alto((0,-.12,1.9),range(7),.66,1.25,1.5); troca_(TB,('preto2','calca','verms'),'verm')
''')
S15('vaeh',cores="tunica=(168,24,42),tunica2=(124,16,32),capa=(58,56,98),capa2=(168,24,42),rubro=(168,24,42),magenta=(58,56,98),calca=(58,56,98),couro=(236,170,44),couroe=(124,16,32),gema=(226,36,50),orbe=(240,170,40),orbec=(255,236,140),energia=(255,206,80),laco=(168,24,42),cab=(236,218,158),cab2=(196,168,108),cabc=(252,240,198),"+_FX,bri=('orbec',),
 tira=lambda n,b,m,w: 31<=n<=41 or cla(b) and b.endswith('_l') and m in('rubro','ouro','ouroc','gema') or b.startswith('upperarm') and m in('capa','capa2','barra') or n in(46,47,12,13),
 pinta=lambda n,b,m,w: 'marinho' if b.startswith('upperarm') or b.startswith('lowerarm') and m=='tunica' else 'marinho' if b=='spine_01' and m=='tunica' else 'ouro' if b.startswith('lowerarm') and m=='calca' else 'pele' if b.startswith('hand') else 'marinho' if b.startswith(('thigh',)) else 'tunica' if n==54 else None,
 add='''
[PQ(co((math.sin(a)*.03,.185,1.45+math.cos(a)*.03),(math.sin(a)*r_,.17,1.45+math.cos(a)*r_),.024,.003,4,False),'ouroc') for a,r_ in[(k*math.tau/8,.15 if k==4 else .11 if k%2==0 else .08) for k in range(8)]]; los((0,.205,1.45),.055,.05,m='esm')
for sg in(-1,1):
    asa_(sg,'ouro','ouroc',1.05); los((sg*.2,.12,1.52),.045,.04,m='gema',b=cl_(sg)); l=lado(sg); X=XR(sg)
    for k in range(3): pe(X(.76-.07*k,.0,.06),X(.6-.07*k,.02,.13),.05,'ouroc' if k%2 else 'ouro','lowerarm'+l)
    CV([(sg*.16,.06,1.38),(sg*.1,.15,1.26),(sg*.02,.16,1.2)],[.014]*3,'ouroc'); x=sg*.12; PQ(co((x,-.02,.46),(x,-.04,.14),.095,.085,10),'ouro','calf'+l); [pe((x+q*.03,.06,.46),(x+q*.12,.03,.58),.045,'ouroc','calf'+l) for q in(-1,0,1)]; los((x,.1,.42),.045,.04,m='gema',b='calf'+l)
[HC([(q*.055,.075,1.885),(q*.115,.045,1.83),(q*.125,.03,1.74),(q*.09,.035,1.63)],[.03,.045,.045,.006],'cab') for q in(-1,1)]; [HC([(q*.05,-.07,1.9),(q*.1,-.09,1.76),(q*.06,-.09,1.6)],[.06,.07,.01],'cab2') for q in(-1,0,1)]
''',fim='''
CP.hide_render=True; some(range(len(RAB)))
''')
S15('elah',cores="roupa=(168,24,42),roupa2=(58,56,98),calca=(58,56,98),couro=(236,170,44),couroe=(206,138,34),verm=(168,24,42),verms=(124,16,32),pau=(236,170,44),gema=(226,36,50),capa=(168,24,42),cab=(176,28,46),cab2=(122,18,36),energia=(255,206,80),malha=(82,80,132),"+_FX,
 tira=lambda n,b,m,w: cla(b) and m in('ouro','ouroc','gema') or n in(5,6,7,9,14,15,16,17,40,41,42),
 pinta=lambda n,b,m,w: 'ouroc' if n in(23,26,29,32,35) else 'ouro' if n in(18,22,25,28,31,34) else 'roupa2' if b=='spine_01' else 'roupa' if n in(47,65) else None,
 add='''
[PQ(co((math.sin(a)*.03,.185,1.43+math.cos(a)*.03),(math.sin(a)*r_,.17,1.43+math.cos(a)*r_),.024,.003,4,False),'ouroc') for a,r_ in[(k*math.tau/8,.14 if k==4 else .1 if k%2==0 else .07) for k in range(8)]]; los((0,.205,1.43),.055,.05,m='esm')
[CV([(q*.17,.05,1.32),(q*.09,.16,1.26),(0,.18,1.2)],[.018]*3,'ouroc') for q in(-1,1)]; faixa('pelvis',(0,.17,1.0),0,.5,.13,.15,'roupa','ouro',.5,.16,.1,'ouroc')
for sg in(-1,1):
    asa_(sg,'ouro','ouroc',1.0); PQ(es((sg*.2,.1,1.53),(.045,.035,.045)),'ouroc',cl_(sg)); los((sg*.2,.13,1.53),.034,.03,m='gema',b=cl_(sg)); l=lado(sg); X=XR(sg)
    for k in range(3): pe(X(.76-.07*k,.0,.06),X(.6-.07*k,.02,.13),.05,'ouroc' if k%2 else 'ouro','lowerarm'+l)
    x=sg*.12; [pe((x+q*.03,.06,.46),(x+q*.12,.03,.6),.045,'ouroc','calf'+l) for q in(-1,0,1)]; [PQ(to((x,0,z),.1,.016,(1,1,1),(.1,0,0)),'ouro','thigh'+l) for z in(.82,.72)]
''',fim='''
CP.hide_render=False; CPV.scale=(1.02,1.14,.92)
''')
# ---------- ELFOS LUNARES (lua antiga)
_LU="prata=(200,198,216),roxa=(108,72,168),roxae=(76,48,126),roxap=(84,62,122),turq=(52,226,190),noi=(52,44,86)"
S15('fenh',cores="prata2=(146,144,170),pelo=(96,72,140),pelo2=(70,52,110),pano=(108,46,120),pano2=(74,34,92),gema=(52,226,190),couro=(108,72,168),couroe=(76,48,126),aco=(214,216,234),"+_LU,
 tira=lambda n,b,m,w: n in(17,18,49),
 pinta=lambda n,b,m,w: 'noi' if b.startswith('thigh') or b.startswith('calf') and m=='pele' else 'roxa' if b.startswith('foot') else 'prata' if b.startswith('ball') else 'aco' if b.startswith('hand') and m=='osso' else 'roxa' if b.startswith('hand') and m=='couroe' else None,
 add='''
PQ(es((0,-.06,1.34),(.19,.13,.2)),'roxa'); PQ(es((0,-.045,1.13),(.17,.13,.12)),'roxae',S1); [CV([(q*.05,-.17,1.5),(q*.1,-.195,1.36),(q*.03,-.18,1.2)],[.014]*3,'prata') for q in(-1,1)]
for sg in(-1,1):
    c=cl_(sg); l=lado(sg); X=XR(sg)
    CV([(sg*.12,.06,1.53),(sg*.15,.13,1.4),(sg*.13,.13,1.22),(sg*.13,.12,1.08)],[.03,.034,.032,.024],'roxa'); CV([(sg*.09,.09,1.52),(sg*.115,.155,1.4),(sg*.095,.155,1.22),(sg*.1,.14,1.08)],[.013]*4,'prata')
    PQ(es((sg*.33,-.04,1.5),(.17,.17,.1),(0,sg*.35,0)),'roxa',c); PQ(co((sg*.36,.03,1.48),(sg*.47,.15,1.42),.1,.05,8),'roxa',c); PQ(co((sg*.38,.05,1.42),(sg*.46,.14,1.36),.05,.03,7),'roxae',c); PQ(es((sg*.475,.16,1.43),(.02,.02,.016)),'preto',c); PQ(es((sg*.41,.07,1.41),(.03,.05,.02)),'turq',c)
    [PQ(es((sg*.4+dx,.11+dy,1.51),(.017,.015,.014)),'turq',c) for dx,dy in((-sg*.03,.02),(sg*.05,-.03))]; PQ(to((sg*.36,-.05,1.44),.17,.024,(1,1.06,1),(0,sg*.45,0)),'prata',c)
    CV([(sg*.2,-.05,1.55),(sg*.29,-.05,1.61),(sg*.36,-.06,1.71),(sg*.35,-.06,1.84)],[.05,.05,.034,.003],'prata',c); CV([(sg*.36,-.07,1.55),(sg*.48,-.07,1.6),(sg*.54,-.08,1.72)],[.04,.034,.003],'prata2',c); los((sg*.3,.0,1.66),.03,.03,m='turq',b=c)
    for k in range(10): a=-1.45+k*.32; pe((sg*.42,-.05+math.sin(a)*.11,1.4),(sg*(.57+.02*(k%2)),-.06+math.sin(a)*.27,1.17+.03*(k%3)),.058,'roxap' if k%2 else 'pelo2',c)
    PQ(co(X(.58),X(.8),.1,.084,10),'roxa','lowerarm'+l); [PQ(to(X(x_),.1-.06*(x_-.58),.016,(1,1,1),(0,math.pi/2,0)),'prata','lowerarm'+l) for x_ in(.58,.8)]; pe(X(.66,0,.08),X(.5,0,.17),.05,'prata','lowerarm'+l); los(X(.7,.06,.07),.035,.03,m='turq',b='lowerarm'+l)
    x=sg*.12; PQ(co((x,-.0,.52),(x,-.04,.12),.105,.095,10),'roxa','calf'+l); PQ(cx((x,.09,.52),(.13,.05,.13),(0,.785,0),.014),'prata','calf'+l); los((x,.12,.42),.06,.05,m='prata',b='calf'+l); los((x,.14,.42),.038,.05,m='turq',b='calf'+l); [PQ(to((x,-.03,z),.105,.015),'prata','calf'+l) for z in(.3,.14)]; PQ(es((x+sg*.02,.03,.76),(.12,.12,.1)),'noi','thigh'+l)
    for i,a in enumerate((.6,1.2,1.85,2.5)): a*=sg; pe((math.sin(a)*.18,math.cos(a)*.155,1.0),(math.sin(a)*.27,math.cos(a)*.23,.72-.03*(i%2)),.075,'roxa','pelvis'); pe((math.sin(a+.25)*.185,math.cos(a+.25)*.16,.92),(math.sin(a+.25)*.27,math.cos(a+.25)*.235,.62),.06,'prata2','pelvis')
PQ(to((0,0,1.03),.192,.036,(1.05,.85,1)),'roxae','pelvis'); crista_('pelvis',0,.205,1.03,.045,'prata',.02,1.2)
T(cx((0,.225,.77),(.16,.03,.42)),'prata'); T(cx((0,.235,.775),(.115,.03,.42)),'pano'); ponta(0,.225,.57,.38,.113,'prata'); ponta(0,.237,.58,.43,.08,'pano')
HD(es((0,-.03,1.99),(.07,.075,.075)),'cab'); [HD(co((q*.03,-.04,1.99),(q*.12,-.1,2.08),.04,.003,5),'cab') for q in(-1,0,1)]; HD(to((0,-.03,1.935),.055,.016),'prata')
''')
S15('lunh',cores="verde=(108,72,168),verde2=(76,48,126),oliva=(84,62,122),folha=(200,198,216),ouro=(200,198,216),gema=(52,226,190),couro=(108,72,168),couroe=(76,48,126),calca=(60,42,88),mad=(112,76,62),creme=(236,222,198),"+_LU,bri=('gema',),
 tira=lambda n,b,m,w: 10<=n<=26 or 113<=n<=121 or cla(b) and b.endswith('_l') and m in('oliva','verde','ouro','mad','gema'),
 pinta=lambda n,b,m,w: 'roxap' if False else 'mbolsa' if n==30 else None,
 add='''
los((0,.17,1.46),.05,.05,m='prata'); los((0,.19,1.46),.034,.04,m='gema'); [CV([(q*.02,.16,1.2),(q*.12,.15,1.27),(q*.09,.15,1.38),(q*.02,.18,1.4)],[.012,.016,.014,.005],'prata') for q in(-1,1)]; CV([(0,.18,1.4),(0,.18,1.28),(0,.15,1.14)],[.02,.018,.008],'prata')
for sg in(-1,1):
    c=cl_(sg); l=lado(sg); X=XR(sg); PQ(es((sg*.29,-.05,1.5),(.14,.14,.08),(0,sg*.35,0)),'roxa',c); PQ(to((sg*.32,-.05,1.455),.135,.02,(1,1.06,1),(0,sg*.45,0)),'prata',c); CV([(sg*.2,-.05,1.54),(sg*.3,-.05,1.58),(sg*.38,-.06,1.66),(sg*.38,-.06,1.77)],[.04,.04,.028,.003],'prata',c); los((sg*.36,.06,1.48),.036,.04,m='gema',b=c)
    for r_ in(0,1):
        for k in range(8): a=-1.35+k*.385+.15*r_; pe((sg*(.34+.04*r_),-.05+math.sin(a)*.1,1.44-.05*r_),(sg*(.47+.05*r_),-.06+math.sin(a)*.24,1.25-.07*r_+.02*(k%2)),.052,'roxap' if (k+r_)%2 else 'roxa',c)
    PQ(co(X(.6),X(.76),.078,.066),'roxa','lowerarm'+l); x=sg*.1; PQ(co((x,-.0,.5),(x,-.035,.14),.09,.078,10),'roxa','calf'+l); los((x,.09,.46),.055,.05,m='prata',b='calf'+l); los((x,.11,.46),.034,.05,m='gema',b='calf'+l); [PQ(to((x,-.02-.02*q,z),.09,.013),'prata','calf'+l) for q,z in((0,.36),(1,.14))]
for r_,(R1,z0,z1,n_) in enumerate(((.3,.88,.5,9),(.26,.98,.68,9))):
    for i in range(n_): a=(i+.5*r_)*math.tau/n_; p0=(math.sin(a)*.17,math.cos(a)*.145,z0); p1=(math.sin(a)*R1,math.cos(a)*R1*.86,z1-.04*(i%2)); pm=[(u+v)/2 for u,v in zip(p0,p1)]; pe(pm,(p1[0],p1[1],p1[2]-.02),.05,'prata','pelvis'); pe((p0[0]*1.05,p0[1]*1.05,p0[2]),(p1[0]*1.03,p1[1]*1.03,p1[2]+.035),.1,'roxa' if (i+r_)%2 else 'roxae','pelvis')
crista_('pelvis',0,.19,1.02,.045,'prata',.02,1.2)
HD(es((0,-.1,1.92),(.065,.075,.065)),'cab'); HD(to((0,-.07,1.89),.06,.018,(1,1,1),(.7,0,0)),'prata'); HC([(-.03,-.02,1.9),(-.07,.0,1.95),(-.06,.0,2.02),(.0,-.01,2.05)],[.006,.018,.014,.002],'prata')
HC([(0,-.14,1.94),(-.05,-.24,1.86),(.03,-.28,1.66),(-.02,-.3,1.44),(.03,-.34,1.3)],[.06,.085,.085,.06,.004],'cab'); HC([(.04,-.13,1.92),(.1,-.22,1.8),(.08,-.25,1.6),(.12,-.28,1.42)],[.04,.055,.05,.004],'cab2')
QS(.62); Q(co((0,0,.6),(0,0,.72),.03,.045,8),'mad')
for q in(-1,1): QC([(0,q*.02,.68),(0,q*.12,.76),(0,q*.15,.92),(0,q*.08,1.06)],[.026,.028,.02,.003],'prata'); [Q(co((0,q*a,b_),(0,q*(a+.08),b_+.05),.024,.002,4,False),'prata') for a,b_ in((.1,.72),(.15,.84),(.14,.96))]
Q(co((0,0,.78),(0,0,.86),.004,.05,5,False),'gema'); Q(co((0,0,.86),(0,0,1.02),.05,.002,5,False),'gema')
''',fim="CP.hide_render=True\n")
SK18['lunh']['cores']+=",mbolsa=(150,92,54)"
S15('sylh',cores="verde=(88,64,144),verde2=(58,42,100),capaz=(214,214,240),barra=(170,170,208),prata2=(200,198,216),creme=(66,50,112),couro=(88,64,144),couroe=(200,198,216),calca=(48,40,78),mad=(150,134,172),mad2=(110,96,140),gema=(80,226,236),coura=(150,120,196),pena=(224,224,246),pena2=(172,172,212),lil=(170,140,214),"+_LU,bri=('gema',),
 tira=lambda n,b,m,w: 28<=n<=41 or n in(43,44,45,46,47) or 9<=n<=27 or 94<=n<=103 or cla(b) and b.endswith('_l'),
 pinta=lambda n,b,m,w: 'roxae' if b=='pelvis' and m=='couro' else None,
 add='''
los((0,.17,1.46),.05,.05,m='prata'); los((0,.19,1.46),.034,.04,m='turq'); PQ(to((0,.0,1.535),.09,.036,(1.05,1.05,1),(.1,0,0)),'verde2'); [CV([(q*.02,.16,1.18),(q*.13,.15,1.26),(q*.11,.16,1.38),(q*.03,.19,1.36)],[.012,.018,.016,.005],'prata') for q in(-1,1)]; [PQ(es((q*.075,.14,1.31),(.05,.04,.055)),'lil') for q in(-1,1)]
crista_('pelvis',0,.19,1.02,.048,'prata',.022,1.2); PQ(to((0,0,1.02),.175,.03,(1.05,.85,1)),'roxae','pelvis')
for a_ in(0,-.85,.85,-1.5,1.5,-2.15,2.15,-2.8,2.8): faixa('pelvis',(math.sin(a_)*.14,math.cos(a_)*.12,1.0),a_,.6 if a_==0 else .78 if abs(a_)>1 else .66,.13 if a_==0 else .15,.15 if a_==0 else .28,'lil' if a_==0 or abs(a_) in(1.5,2.8) else 'verde' if abs(a_)<1 else 'verde2','prata',.7,.17,.12,'pena' if a_==0 else None)
for sg in(-1,1):
    c=cl_(sg); X=XR(sg); l=lado(sg); PQ(es((sg*.29,-.05,1.5),(.14,.14,.08),(0,sg*.35,0)),'roxa',c); PQ(to((sg*.32,-.05,1.455),.135,.02,(1,1.06,1),(0,sg*.45,0)),'prata',c); CV([(sg*.2,-.05,1.54),(sg*.3,-.05,1.58),(sg*.38,-.06,1.66),(sg*.38,-.06,1.77)],[.04,.04,.028,.003],'prata',c); los((sg*.36,.06,1.48),.036,.04,m='turq',b=c)
    for r_ in(0,1):
        for k in range(8): a=-1.35+k*.385+.15*r_; pe((sg*(.34+.04*r_),-.05+math.sin(a)*.1,1.44-.05*r_),(sg*(.47+.05*r_),-.06+math.sin(a)*.24,1.25-.07*r_+.02*(k%2)),.05,'pena' if (k+r_)%2 else 'pena2',c)
    PQ(co(X(.6),X(.76),.076,.064),'roxae','lowerarm'+l); [PQ(to(X(x_),.074,.013,(1,1,1),(0,math.pi/2,0)),'prata','lowerarm'+l) for x_ in(.6,.76)]
    x=sg*.1; PQ(co((x,-.0,.5),(x,-.035,.14),.09,.078,10),'roxae','calf'+l); los((x,.09,.46),.055,.05,m='prata',b='calf'+l); los((x,.11,.46),.034,.05,m='turq',b='calf'+l)
HD(es((0,-.09,1.94),(.085,.085,.07)),'cab'); HD(to((0,-.09,1.94),.06,.024,(1,1,1),(.3,0,0)),'cab2'); HD(to((0,.0,1.83),.112,.011,(1,1.03,1),(.2,0,0)),'prata'); HD(co((0,.115,1.82),(0,.12,1.9),.02,.002,4,False),'gema')
QS(.62); Q(co((0,0,.58),(0,0,.76),.03,.05,8),'prata'); QC([(0,-.02,1.14),(0,-.15,1.06),(0,-.18,.94),(0,-.1,.82),(0,.04,.8),(0,.14,.88)],[.003,.036,.05,.05,.036,.003],'gema'); Q(co((0,.02,.9),(0,.02,.97),.003,.04,4,False),'gema'); Q(co((0,.02,.97),(0,.02,1.07),.04,.002,4,False),'gema'); [Q(co((0,q*.03,.74),(0,q*.17,.76+.03*k),.026,.002,4,False),'prata') for q in(-1,1) for k in(0,2)]
''',fim="troca_(TB,('faixa2',),'verde'); troca_(TB,('faixa',),'pena')\n")
# ---------- FRAGMENTOS
_CZ="ouro=(228,164,42),ouroc=(255,216,100),creme=(248,232,196),pratac=(222,222,232),gema=(222,28,48),negro=(52,46,54),negroc=(82,74,84),sang=(158,22,42)"
S15('palx',cores="aco=(50,44,52),acoc=(90,82,92),malha=(46,40,48),azul=(52,46,54),azulc=(82,74,84),azule=(158,22,42),noite=(46,40,48),couro=(116,74,50),cabo=(140,28,44),olho=(60,130,220),"+_CZ,
 tira=lambda n,b,m,w: 6<=n<=9 or 12<=n<=14 or n in(20,21,22),
 pinta=lambda n,b,m,w: 'sang' if n==19 else 'ouro' if b.startswith(('foot','ball','hand')) else 'sang' if b.startswith('upperarm') and m in('malha','sang') else None,
 add='''
PQ(cx((0,.2,1.35),(.17,.03,.19),b=.03),'ouro'); PQ(cx((0,.215,1.35),(.135,.03,.155),b=.024),'negro'); cruz_(S3,0,.24,1.355,.06,'pratac'); PQ(cx((0,.215,1.02),(.13,.04,.13),b=.02),'ouro','pelvis'); cruz_('pelvis',0,.245,1.02,.046,'pratac')
saiote_('sang','sang',8,.8,.17,.3,.17,None,.98,.65)
for a_ in(0,-.75,.75,-1.6,1.6,-2.4,2.4,3.14): faixa('pelvis',(math.sin(a_)*.185,math.cos(a_)*.16,1.0),a_,.62 if a_ else .7,.14,.22 if a_ else .15,'negro','ouro',.65,.17,.12)
for sg in(-1,1):
    c=cl_(sg); PQ(es((sg*.18,.19,1.47),(.04,.028,.04)),'ouroc'); PQ(es((sg*.18,.215,1.47),(.026,.018,.026)),'gema'); faixa(S3,(sg*.18,.2,1.43),sg*.15,.32,.06,.075,'creme','creme',.4,.06,-.05,'ouro',False); PQ(es((sg*.15,.2,.98),(.034,.025,.034)),'gema','pelvis'); faixa('pelvis',(sg*.15,.2,.94),sg*.3,.34,.06,.075,'creme','creme',.5,.08,-.05,'ouro',False)
    los((sg*.33,.09,1.5),.075,.06,m='ouroc',b=c); los((sg*.33,.115,1.5),.052,.05,m='sang',b=c); cruz_(c,sg*.33,.145,1.5,.03,'pratac'); [PQ(to((sg*(.36+.055*k),-.05,1.47-.05*k),.165-.012*k,.02,(1,1.06,1),(0,sg*(.5+.15*k),0)),'ouroc' if k%2 else 'ouro',c) for k in range(3)]; [PQ(co((sg*(.3+.09*k),-.07,1.55-.04*k),(sg*(.32+.12*k),-.09,1.7-.05*k),.034,.003,4,False),'ouro',c) for k in(0,1)]
for y in(-1,1): Q(cx((0,y*.155,.8),(.17,.02,.2),b=.02),'ouroc'); Q(cx((0,y*.165,.8),(.13,.02,.16),b=.016),'negro'); cruz_(None,0,y*.18,.8,.05,'pratac',lambda o,m:Q(o,m))
''',fim='''
me.materials[0]=M['negro']; me.materials[1]=M['ouro']; troca_(G,('aco','acoc'),'ouro')
''')
S15('lyaz',cores="verm=(52,46,54),verms=(158,22,42),vermc=(82,74,84),preto2=(158,22,42),calca=(82,30,44),capa=(52,46,54),dobra=(36,32,40),aco=(190,190,206),acoc=(246,246,252),cabo=(158,22,42),"+_CZ,
 tira=lambda n,b,m,w: n in(11,12) or cla(b) and m=='gema',
 pinta=lambda n,b,m,w: 'ouro' if _leg(b) or b.startswith('ball') else 'verms' if b.startswith('upperarm') else None,
 add='''
PQ(cx((0,.18,1.37),(.14,.03,.16),b=.024),'ouro'); PQ(cx((0,.195,1.37),(.11,.03,.13),b=.02),'negro'); cruz_(S3,0,.22,1.375,.05,'pratac'); PQ(cx((0,.19,1.02),(.1,.04,.1),b=.016),'ouro','pelvis'); cruz_('pelvis',0,.215,1.02,.036,'pratac')
saiote_('sang','sang',8,.8,.15,.28,.155,None,.98,.65)
for a_ in(0,-.75,.75,-1.6,1.6,-2.4,2.4,3.14): faixa('pelvis',(math.sin(a_)*.165,math.cos(a_)*.145,1.0),a_,.62 if a_ else .7,.12,.2 if a_ else .13,'negro','ouro',.65,.17,.12)
for sg in(-1,1):
    c=cl_(sg); PQ(es((sg*.15,.16,1.47),(.036,.026,.036)),'ouroc'); PQ(es((sg*.15,.182,1.47),(.023,.016,.023)),'gema'); faixa(S3,(sg*.15,.17,1.43),sg*.15,.3,.052,.066,'creme','creme',.4,.06,-.05,'ouro',False); faixa('pelvis',(sg*.13,.18,.96),sg*.3,.34,.052,.066,'creme','creme',.5,.08,-.05,'ouro',False)
    los((sg*.29,.07,1.49),.06,.05,m='ouroc',b=c); los((sg*.29,.09,1.49),.042,.045,m='sang',b=c); cruz_(c,sg*.29,.115,1.49,.026,'pratac'); PQ(co((sg*.28,-.07,1.52),(sg*.31,-.09,1.68),.03,.003,4,False),'ouro',c)
HD(es((0,-.055,1.8),(.15,.15,.16)),'negro'); HD(es((0,-.15,1.86),(.085,.1,.085)),'negro'); HD(co((0,-.07,1.78),(0,-.08,1.55),.135,.17,18),'negro'); HD(to((0,.035,1.79),.128,.017,(1,1.12,1),(math.pi/2-.22,0,0)),'ouroc'); HD(to((0,.03,1.79),.112,.02,(1,1.12,1),(math.pi/2-.22,0,0)),'sang'); HD(co((0,.0,1.92),(0,.05,1.955),.04,.004,4,False),'ouroc'); PQ(to((0,-.01,1.55),.12,.05,(1.1,1.1,.9),(.15,0,0)),'negro')
HC([(.07,.085,1.86),(.1,.1,1.76),(.095,.13,1.6),(.12,.16,1.46),(.08,.19,1.38)],[.022,.032,.045,.04,.004],'cab'); HC([(-.07,.09,1.86),(-.1,.095,1.77),(-.1,.09,1.68)],[.022,.026,.004],'cab')
[o_.__setattr__('hide_render',True) for o_ in ES.children if o_.data.materials and o_.data.materials[0].name.startswith(('ouroc','gema'))]; E_(cx((0,.05,.03),(.3,.03,.42),b=.05),'sang'); cruz_(None,0,.085,.05,.12,'pratac',lambda o,m:E_(o,m)); [E_(cx((q*.07,.07,.2),(.016,.02,.16),(0,q*.35,0),.003),'ouroc') for q in(-1,1)]; [E_(co((0,.07,z),(0,.09,z),.026,.002,4,False),'gema') for z in(.24,-.24)]
''',fim='''
me.materials[0]=M['capa']; me.materials[1]=M['ouro']; some(range(len(RAB)))
''')
S15('aum',cores="tunica=(172,214,206),tunica2=(132,180,176),painel=(172,214,206),painel2=(172,214,206),capa=(90,82,98),capuz=(90,82,98),manga=(172,214,206),calca=(132,180,176),creme=(248,232,196),mad=(94,58,44),mad2=(120,78,56),gema=(255,250,232),energia=(255,226,110),cinz=(90,82,98),cinzs=(62,56,70),brz=(108,64,46),ouro=(206,140,36),ouroc=(246,196,80)",bri=('gema','energia'),
 tira=lambda n,b,m,w: 20<=n<=28 or n in(58,59) or b=='lowerarm_l' and (m=='painel2' or m=='barra' and abs(w.x)<.74) or cla(b) and b.endswith('_l') or 32<=n<=41,
 pinta=lambda n,b,m,w: 'pele' if b.startswith('lowerarm') and m=='painel2' else 'tunica' if b.startswith('upperarm') else 'ouro' if b.startswith('lowerarm') and m=='tunica' else 'ouro' if b.startswith(('foot','ball','calf')) else 'cinz' if b=='neck_01' and m!='pele' else None,
 add='''
PQ(to((0,.0,1.52),.125,.055,(1.1,1.05,.85),(.12,0,0)),'cinz'); PQ(to((0,.03,1.465),.155,.05,(1.1,1.0,.8),(.2,0,0)),'cinzs'); PQ(es((0,.02,1.12),(.168,.15,.14)),'ouro',S1); PQ(to((0,.0,1.23),.158,.02,(1.05,.92,1)),'ouroc',S1); los((0,.165,1.15),.06,.05,m='brz',b=S1); [CV([(q*.15,.04,1.24),(q*.08,.15,1.12),(0,.18,1.04)],[.017]*3,'ouroc',S1) for q in(-1,1)]
PQ(to((0,0,1.0),.185,.036,(1.05,.88,1)),'ouroc','pelvis'); [PQ(cx((math.sin(a)*.2,math.cos(a)*.17,.88),(.16,.045,.24),(.12,0,-a),.02),'ouro','pelvis') for a in(-1.35,1.35,-.75,.75)]; [PQ(cx((math.sin(a)*.215,math.cos(a)*.185,.77),(.17,.04,.03),(.12,0,-a),.008),'ouroc','pelvis') for a in(-1.35,1.35,-.75,.75)]; faixa('pelvis',(0,.19,1.0),0,.5,.13,.11,'brz','ouro',.45,.17,.12,'ouroc')
for sg in(-1,1):
    c=cl_(sg); l=lado(sg); X=XR(sg); [PQ(es((sg*(.29+.055*k),-.05,1.5-.055*k),(.135-.01*k,.145,.07),(0,sg*(.35+.25*k),0)),'ouro' if k%2 else 'ouroc',c) for k in range(3)]; PQ(to((sg*.39,-.05,1.38),.125,.018,(1,1.06,1),(0,sg*.8,0)),'ouro',c)
    [PQ(co((sg*(.27+.07*k),-.06,1.56-.04*k),(sg*(.3+.1*k),-.08,1.68-.05*k),.022,.02,6),'brz',c) for k in(0,1,2)]
    PQ(co(X(.4),X(.52),.09,.12,14),'tunica','upperarm'+l); PQ(co(X(.44),X(.64),.062,.056),'pele','lowerarm'+l); PQ(co(X(.62),X(.78),.076,.064),'ouro','lowerarm'+l); [PQ(to(X(x_),.074,.012,(1,1,1),(0,math.pi/2,0)),'ouroc','lowerarm'+l) for x_ in(.62,.7,.78)]
HD(es((0,-.05,1.8),(.132,.12,.13)),'cinz'); [HC([(q*.1,-.06,1.84),(q*.15,-.08,1.7),(q*.17,-.1,1.52)],[.03,.045,.05],'cinz') for q in(-1,1)]; HD(to((0,.005,1.83),.115,.03,(1,1.03,1),(.15,0,0)),'ouro'); HD(co((0,.1,1.9),(0,.14,1.79),.045,.004,4,False),'ouroc'); [HC([(q*.105,.06,1.8),(q*.12,.09,1.68),(q*.115,.1,1.6)],[.012,.016,.018],'ouro') for q in(-1,1)]
HD(CV0([(math.sin(a)*.215,-.07,1.9+math.cos(a)*.215) for a in[.16+k*(math.tau-.32)/14 for k in range(15)]],[.022]*15),'ouroc'); [HD(co((math.sin(a)*.22,-.07,1.9+math.cos(a)*.22),(math.sin(a)*.285,-.075,1.9+math.cos(a)*.285),.03,.003,5),'ouroc' if abs(a)<1 else 'ouro') for a in(.42,.84,1.26,1.68,-.42,-.84,-1.26,-1.68)]
QS(.66); Q(co((0,0,.64),(0,0,.74),.03,.055,8),'ouro'); QC([(0,math.sin(a)*.15,.92+math.cos(a)*.15) for a in[.45+k*(math.tau-.9)/10 for k in range(11)]],[.02]*11,'ouroc'); [Q(co((0,math.sin(a)*.16,.92+math.cos(a)*.16),(0,math.sin(a)*.225,.92+math.cos(a)*.225),.02,.003,5),'brz') for a in(.8,1.3,1.8,-.8,-1.3,-1.8)]; Q(co((0,0,.83),(0,0,.89),.003,.045,5,False),'gema'); Q(co((0,0,.89),(0,0,1.04),.045,.002,5,False),'gema'); [Q(es((0,q*.14,.68),(.02,.02,.045)),'ouro') for q in(-1,1)]
''',fim='''
SME.materials.append(M['cinz'])
for p_ in SME.polygons:
    i,j=p_.index%NC,p_.index//NC; a=min(i,NC-1-i); p_.material_index=len(SME.materials)-1 if a>NC*.33 else 1 if a%4==3 else 0
troca_(G,('tunica','tunica2','painel','painel2'),'mad'); [setattr(o,'hide_render',True) for o in LV.children]; CP.hide_render=False; [me.materials.__setitem__(k_,M[v_]) for k_,v_ in enumerate(('cinz','ouro')) if k_<len(me.materials)]
''')
# lobisomem da skin da lua antiga (sem roupa, sempre roxo)
SK18['fenlh']=dict(cores="pelo=(96,64,158),pelo2=(66,44,116),ponta=(200,198,216),gema=(52,226,190),marca=(120,240,214),olho=(110,246,214),orelha=(130,84,170)")
