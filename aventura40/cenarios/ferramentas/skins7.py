# Carmesim e Estelar de Kazhra (kazc, kaze), Thrakar (thrv, thre), Vaelor (vaen, vaee) e a Carmesim do bruxo (bruc). Lido pelo heroi.py logo antes de montar: troca peças no texto _S.
def _entre(s,a,b,novo): i=s.index(a); j=s.index(b,i); return s[:i]+novo+s[j:]
_est="""
def estrela(x,y,z,s,b,m,f=None):   # estrela de 4 pontas virada para a frente
    f=f or (lambda o:P(o,b,m)); [f(co((x,y,z),(x+dx*s,y,z+dz*s),s*.27,.002,4,False)) for dx,dz in((0,1),(0,-1),(.72,0),(-.72,0))]
"""
def _pele_capa(s,esc):   # capa de pelo branco com mechas (a mesma da Kazhra do rinoceronte)
    return s+"""
CP.hide_render=False; CPV.scale=%s; TF=bpy.data.meshes.new('tufos'); TFO=bpy.data.objects.new('tufos',TF); sc.collection.objects.link(TFO); TFO.parent=CPV; [TF.materials.append(M[k]) for k in('pelo','pelo2')]
_cap0=capa
def capa(sw,on):
    _cap0(sw,on); v=[q.co.copy() for q in me.vertices]; V=[]; F=[]; W=NX+1
    for r_,j in enumerate(range(0,NY+1,3)):
        for i in range(1+(r_%%2),NX,3):
            a=v[j*W+i-1]; b=v[j*W+min(NX,i+2)]; c=v[j*W+i]; e=v[min(NY,j+4)*W+i] if j+3<=NY else c+(c-v[(j-3)*W+i]); n=len(V); V+=[a+Vector((0,-.012,0)),b+Vector((0,-.012,0)),c+Vector((0,-.03,0)),e+Vector((0,-.05,0))]; F+=[(n,n+2,n+3),(n+2,n+1,n+3)]
    TF.clear_geometry(); TF.from_pydata([tuple(q) for q in V],[],F); TF.update(); [setattr(p,'material_index',1 if (p.index//2*7919)%%5<1 else 0) for p in TF.polygons]
"""%(esc,)
_k=re.search(r'^C=dict\(.*\)$',_S,re.M).group(0)
def _cores(s,**k):   # troca só as cores pedidas
    n=_k
    for a,c in k.items(): n,q=re.subn(r'\b%s=\([\d,]+\)'%a,'%s=(%d,%d,%d)'%((a,)+c),n); assert q,a
    return s.replace(_k,n)
if HR in('kazc','kaze'):
    CK=HR=='kazc'
    _S=_cores(_S,verm=(200,26,44),verms=(134,20,36),ouro=(224,164,50),verde=(40,38,50),couro=(62,58,74),couroe=(44,42,54),luva=(48,44,56),calca=(52,48,60),corda=(224,164,50),gema=(255,44,54),pedra=(58,56,72),pedrac=(142,142,164),pelo=(246,232,204),pelo2=(204,184,156),malha=(48,46,58),luz=(255,70,70)) if CK else _cores(_S,verm=(38,66,180),verms=(26,40,122),ouro=(240,180,60),verde=(34,54,150),couro=(34,46,124),couroe=(28,40,112),luva=(30,34,70),calca=(30,40,104),corda=(240,180,60),gema=(84,190,255),pedra=(34,52,150),pedrac=(80,120,226),pelo=(248,240,226),pelo2=(206,192,184),malha=(30,36,86),luz=(120,190,255))
    _S=_troca(_S,"P(curva([(0,.155,1.41),(0,.18,1.36),(.012,.17,1.3)],[.02,.018,.002],'osso',S3),S3);",_est.strip()+"\n"+("[P(co((math.sin(a)*.12,.07+math.cos(a)*.085,1.45),(math.sin(a)*.13,.1+math.cos(a)*.09,1.355+.025*abs(a)),.024,.004,6),S3,'osso') for a in(-1.1,-.55,0,.55,1.1)]; [curva([(q*.15,.09,1.4),(q*.05,.168,1.27),(-q*.06,.15,1.16)],[.017]*3,'ouro',S3) for q in(-1,1)]; los((0,.185,1.27),.045,.03,m='gema',b=S3);" if CK else "estrela(0,.185,1.31,.1,S3,'ouro'); P(to((0,.05,1.41),.115,.016,(1.05,1.15,1),(-.25,0,0)),S3,'ouro'); los((0,.185,1.41),.04,.03,m='gema',b=S3); [curva([(q*.14,.07,1.42),(q*.1,.145,1.28),(q*.075,.12,1.1)],[.012]*3,'ouro',S3) for q in(-1,1)];"))
    _S=_troca(_S,"P(es((-.185,.1,.9),(.075,.065,.085)),'pelvis','corda'); P(to((-.18,.1,.965),.036,.012),'pelvis','couroe'); [P(co((-.18+d*.02,.1,.97),(-.19+d*.045,.11,1.06),.012,.002,5),'pelvis','verde') for d in(-1,0,1)]","los((0,.19,1.015),.09,.05,m='ouro',b='pelvis'); los((0,.215,1.015),.055,.045,m='gema',b='pelvis')"+("; [P(co((math.cos(a)*.16,math.sin(a)*.14,1.05),(math.cos(a)*.235,math.sin(a)*.2,1.09),.05,.006,6),'pelvis','pelo') for a in[i_*math.tau/12 for i_ in range(12)]]" if CK else "; P(to((-.15,.15,.93),.04,.014,(1,1,1),(math.pi/2,0,.5)),'pelvis','ouro'); [P(co((-.15+d*.03,.17,.9),(-.16+d*.04,.19,.76),.016,.01,5),'pelvis','pelo' if d else 'verm') for d in(-1,0,1)]"))
    if CK:   # em vez da saia, placas pretas com barra de ouro e espinhos
        _S=_entre(_S,"c=co((0,0,.8),(0,0,1.0)","TB=bpy.data.objects.new('tb'","""for sg_ in(-1,1):
    for x_,y_,rz_ in((.13,.135,-.4),(.2,.0,-1.45),(.12,-.135,-2.7)): P(cx((sg_*x_,y_,.915),(.175,.04,.19),(.2,0,sg_*rz_)),'pelvis','pedra'); P(cx((sg_*x_*1.07,y_*1.08,.825),(.18,.05,.032),(.2,0,sg_*rz_)),'pelvis','ouro'); P(cx((sg_*x_*1.13,y_*1.14,.765),(.165,.04,.12),(.26,0,sg_*rz_)),'pelvis','couroe'); P(cx((sg_*x_*1.16,y_*1.2,.705),(.17,.045,.028),(.26,0,sg_*rz_)),'pelvis','ouro')
    P(co((sg_*.21,.05,.94),(sg_*.32,.07,.96),.036,.002,6),'pelvis','pedrac')
""")
        _S=_troca(_S,"T(cx((0,.2,.75),(.17,.022,.48)),'ouro'); T(cx((0,.208,.765),(.125,.022,.46)),'verm'); T(cx((0,.216,.555),(.12,.014,.03)),'ouro')","T(cx((0,.2,.7),(.17,.022,.6)),'ouro'); T(cx((0,.208,.715),(.122,.022,.58)),'couroe'); [T(cx((q*.045,.219,.72),(.012,.012,.5)),'verm') for q in(-1,1)]; [T(cx((0,.221,z_),(.07,.012,.014),(0,r_,0)),'ouro') for z_ in(.62,.7) for r_ in(-.7,.7)]")
        _S=_troca(_S,"lo((0,.226,.66),.055,.03,'gema'); lo((0,.238,.66),.028,.03,'verm')","")
    else:
        _S=_troca(_S,"lo((0,.226,.66),.055,.03,'gema'); lo((0,.238,.66),.028,.03,'verm')","estrela(0,.224,.76,.09,None,'ouro',lambda o:T(o,'ouro')); lo((0,.23,.61),.034,.02,'gema')\nfor a_ in(-2.6,-2.0,-1.3,-.75,.75,1.3,2.0,2.6): P(co((math.sin(a_)*.19,math.cos(a_)*.165,.97),(math.sin(a_)*.27,math.cos(a_)*.232,.69),.011,.011,5),'pelvis','ouro'); P(es((math.sin(a_+.22)*.262,math.cos(a_+.22)*.226,.76),(.017,.017,.017)),'pelvis','ouro'); P(es((math.sin(a_-.2)*.25,math.cos(a_-.2)*.216,.85),(.015,.015,.015)),'pelvis','ouro')")
    # ombros
    i=_S.index("    P(es((sg*.245,-.055,1.475)"); j=_S.index("    P(co(X(.2),X(.46),.066,.056)")
    if CK: _S=_S[:i]+"""    P(es((sg*.3,-.055,1.49),(.155,.165,.1),(0,sg*.4,0)),cl,'pedra'); P(es((sg*.275,-.055,1.53),(.1,.12,.07),(0,sg*.4,0)),cl,'pedrac'); P(to((sg*.33,-.055,1.445),.145,.026,(1,1.12,1.1),(0,sg*.43,0)),cl,'ouro'); P(to((sg*.2,-.05,1.53),.115,.022,(1,1.1,1),(0,math.pi/2-sg*.35,0)),cl,'ouro')
    P(es((sg*.345,-.06,1.375),(.105,.12,.065),(0,sg*.3,0)),cl,'couroe'); P(to((sg*.355,-.06,1.335),.1,.02,(1,1.08,1),(0,sg*.32,0)),cl,'ouro')
    for a_,b_,r_ in(((.26,-.05,1.58),(.29,-.05,1.78),.05),((.36,-.05,1.55),(.45,-.05,1.7),.045),((.42,-.05,1.47),(.55,-.05,1.55),.038)): P(co((sg*a_[0],a_[1],a_[2]),(sg*b_[0],b_[1],b_[2]),r_,.002,8),cl,'couroe'); P(to((sg*a_[0],a_[1],a_[2]+.012),r_*.95,.011,(1,1,1),(0,sg*.4,0)),cl,'ouro')
"""+_S[j:]
    else: _S=_S[:i]+"""    P(es((sg*.255,-.055,1.475),(.13,.15,.085),(0,sg*.35,0)),cl,'pelo2')
    for r_ in(0,1):
        for k in range(9): a=-1.7+k*.425; P(co((sg*(.2+.06*r_),-.055+math.sin(a)*.06,1.545-.05*r_),(sg*(.31+.07*r_+.06*math.cos(a)),-.055+math.sin(a)*(.2+.02*r_),1.44-.1*r_-.02*(k%2)),.066,.006,7),cl,'pelo' if (k+r_)%3 else 'pelo2')
    P(to((sg*.225,.125,1.475),.05,.022,(1,1,1),(1.2,0,-sg*.3)),cl,'ouro'); P(es((sg*.232,.135,1.492),(.03,.024,.03)),cl,'pelo'); [P(co((sg*(.225+d_*.035),.15,1.42),(sg*(.23+d_*.04),.165,1.32-.03*abs(d_)),.013,.013,5),cl,'pelo') for d_ in(-1,0,1)]; [los((sg*(.23+d_*.04),.17,1.31),.026,.024,m='gema',b=cl) for d_ in(-1,1)]
"""+_S[j:]
    # braceletes e armas da mão
    _S=_troca(_S,"P(cx(X(.82),(.035,.12,.05),b=.01),'hand'+l,'couro')","los(X(.64,.075),.05,.035,(math.pi/2,0,0),'gema' if 0 else 'ouro','lowerarm'+l)")
    _S=_entre(_S,"    n=3 if EL else 2;","    x=sg*.105",("""    P(es(X(.87),(.07,.07,.075)),'hand'+l,'ouro'); P(co(X(.9,.02),X(1.0,-.02),.05,.012,8),'hand'+l,'ouro'); [P(co(X(.85,.03,y_),X(.8,.09,y_*2.2),.026,.002,6),'hand'+l,'ouro') for y_ in(-.045,.045)]; P(es(X(.87,.066),(.034,.034,.022)),'hand'+l,'gema')
    for a_,b_,r0,r1 in((.95,1.14,.055,.05),(1.1,1.24,.066,.03),(1.2,1.42,.05,.002)): o=co(X(a_),X(b_),r0,r1,4,False); o.scale=(1.25,.42,1); P(o,'hand'+l,'pedrac'); o=co(X(a_+.01,.0),X(b_-.02,.0),r0*.4,max(r1*.36,.002),4,False); o.scale=(.9,1.15,1); P(o,'hand'+l,'gema')
""" if CK else """    P(es(X(.84),(.05,.055,.06)),'hand'+l,'ouro'); [P(co(X(.84,.04),X(.84+dx_*.095,.05+dz_*.04,dy_*.095),.034,.002,4,False),'hand'+l,'gema') for dx_,dz_,dy_ in((1,0,0),(-1,0,0),(0,0,1),(0,0,-1),(0,1.8,0))]
    P(curva([X(.86,.01,0),X(1.0,.03,.0),X(1.16,-.03,.0),X(1.3,-.17,.0)],[.036,.05,.042,.003],'pedra','hand'+l),'hand'+l); P(curva([X(.92,-.03,0),X(1.04,-.02,.0),X(1.17,-.075,.0),X(1.295,-.18,.0)],[.018,.03,.026,.003],'osso','hand'+l),'hand'+l); P(curva([X(.88,.05,0),X(1.0,.075,.0),X(1.15,.015,.0)],[.02,.022,.012],'ouro','hand'+l),'hand'+l)
"""))
    if not CK: _S=_troca(_S,"osso=(250,234,200)","osso=(206,224,250)")
    # pernas: pelo na boca da bota, joelheira
    i=_S.index("    if EL:   # roupa elevada: pedra"); _S=_S[:i]+"""    [P(co((x+math.cos(a)*.06,-.01+math.sin(a)*.06,.42),(x+math.cos(a)*.135,-.01+math.sin(a)*.135,.335),.046,.006,6),'calf'+l,'pelo' if j_%2 else 'pelo2') for j_,a in enumerate([q_*math.tau/9 for q_ in range(9)])]; lt(.51,.074,.02,'ouro','lowerarm'); lt(.72,.06,.016,'ouro','lowerarm')
"""+("""    P(es((x,.05,.56),(.085,.07,.105)),'calf'+l,'pedra'); los((x,.115,.56),.085,.045,m='ouro',b='calf'+l); los((x,.135,.56),.055,.04,m='pedrac',b='calf'+l); P(co((x+sg*.06,.0,.6),(x+sg*.17,.0,.63),.032,.002,6),'calf'+l,'pedrac'); P(co((x+sg*.06,-.03,.24),(x+sg*.16,-.03,.27),.03,.002,6),'calf'+l,'pedrac'); P(to((x,.0,.75),.108,.016),'thigh'+l,'ouro')
""" if CK else """    P(co((x,.045,.34),(x,.03,.12),.06,.03,6),'calf'+l,'verm'); estrela(x,.115,.26,.06,'calf'+l,'ouro'); P(to((x,.06,.06),.066,.013,(1.05,1.3,1),(.5,0,0)),'foot'+l,'ouro')
""")+_S[i:]
    if not CK: _S=_troca(_S,"P(co((0,0,1.45),(0,.01,1.68),.066,.06),'neck_01','pele')","P(co((0,0,1.45),(0,.01,1.68),.066,.06),'neck_01','pele'); P(to((0,.0,1.52),.082,.036,(1.1,1.1,1.1)),S3,'verm')"); _S=_troca(_S,"CP.hide_render=True\n",_pele_capa("",(.72,.95,.5)).lstrip()); _S=_troca(_S,"for k in('verm','ouro')]","for k in('pelo','pelo2')]")
if HR in('thrv','thre'):
    CV=HR=='thrv'
    _S=_cores(_S,verm=(196,26,40),verms=(120,20,34),ferro=(58,56,70),ferroc=(92,90,110),ouro=(214,162,56),calca=(56,54,66),couro=(66,60,72),couroe=(44,40,50),lam=(58,56,70),lamc=(170,172,190),osso=(222,220,228),chifre=(120,92,74),gema=(255,48,48),sangue=(255,44,44),luz=(255,80,70)) if CV else _cores(_S,verm=(36,62,176),verms=(24,38,118),ferro=(32,50,146),ferroc=(54,88,212),ouro=(240,180,58),calca=(34,40,84),couro=(36,46,112),couroe=(28,34,82),lam=(32,50,146),lamc=(196,220,252),gema=(84,170,255),sangue=(84,170,255),luz=(120,180,255))
    _S=_troca(_S,"# tronco largo:",_est.strip()+"\n# tronco largo:")
    _S=_troca(_S,"P(co((0,.215,1.46),(0,.2,1.2),.018,.012,6),S3,'ouro')","[curva([(q*.22,.13,1.42-z_),(q*.1,.215,1.36-z_),(0,.225,1.27-z_)],[.018]*3,'ouro',S3) for q in(-1,1) for z_ in(0,.11)]; [curva([(q*.2,.14,1.375),(q*.1,.21,1.315),(0,.22,1.225)],[.011]*3,'verm',S3) for q in(-1,1)]; los((0,.235,1.27),.05,.04,m='gema',b=S3)" if CV else "estrela(0,.225,1.35,.15,S3,'ouro'); los((0,.24,1.35),.05,.045,m='gema',b=S3); [curva([(q*.24,.1,1.36),(q*.13,.2,1.25),(0,.205,1.17)],[.017]*3,'ouro',S3) for q in(-1,1)]")
    if CV: _S=_troca(_S,"T(cx((0,.221,.78),(.024,.012,.22)),'tinta'); [T(co((q*.004,.221,.78),(q*.05,.221,.88),.014,.01,5),'tinta') for q in(-1,1)]","T(cx((0,.217,.775),(.1,.014,.42)),'ferro'); [P(co((q*.1+(.01*(k%2)),.2,.97-.055*k),(q*.1+(.01*(k%2)),.215,.93-.055*k),.022,.022,6),'pelvis','lamc') for q in(-1,1) for k in range(4)]")
    else: _S=_troca(_S,"T(cx((0,.221,.78),(.024,.012,.22)),'tinta'); [T(co((q*.004,.221,.78),(q*.05,.221,.88),.014,.01,5),'tinta') for q in(-1,1)]","estrela(0,.221,.72,.085,None,'ouro',lambda o:T(o,'ouro')); [T(es((q*.045,.221,z_),(.015,.012,.015)),'ouro') for q,z_ in((-1,.92),(1,.85),(-1,.6),(1,.57))]")
    # ombreiras: sem o javali
    i=_S.index("        # cabeça de javali dourada com presas"); j=_S.index("# cabeça\n",i)
    _S=_S[:i]+("""        P(es((sg*.4,-.06,1.385),(.15,.165,.075),(0,sg*.3,0)),cl,'ferro'); P(to((sg*.41,-.06,1.34),.142,.022,(1,1.1,1),(0,sg*.32,0)),cl,'ouro')
        for (a0,a1,a2),(b0,b1,b2),r_ in(((.29,-.05,1.61),(.31,-.05,1.83),.058),((.41,-.05,1.575),(.5,-.05,1.75),.056),((.36,.09,1.57),(.42,.17,1.7),.04)): P(co((sg*a0,a1,a2),(sg*b0,b1,b2),r_,.002,10),cl,'lamc'); P(to((sg*a0,a1,a2+.01),r_,.012,(1,1,1),(0,sg*.35,0)),cl,'ouro')
        [P(to((sg*(.3+.045*k),.125-.012*k,1.42-.02*(k%3)),.02,.009,(1,1,1),(1.2,k%2,0)),cl,'lamc') for k in range(4)]
""" if CV else """        for r_,z_,x_ in((.19,1.525,.34),(.172,1.565,.32),(.138,1.605,.295)): P(to((sg*x_,-.055,z_),r_,.021,(1,1.1,1),(0,sg*.4,0)),cl,'ouro')
        P(es((sg*.4,-.06,1.385),(.15,.165,.075),(0,sg*.3,0)),cl,'ferroc'); P(to((sg*.41,-.06,1.34),.142,.022,(1,1.1,1),(0,sg*.32,0)),cl,'ouro')
        P(es((sg*.27,.13,1.5),(.075,.04,.075)),cl,'ouro'); P(es((sg*.27,.16,1.505),(.05,.035,.05)),cl,'gema')
""")+_S[j:]
    # joelho e canela
    _S=_troca(_S,"P(to((x,-.028,.14),.096,.022),'calf'+l,'ouro'); P(to((x,.0,.47),.108,.018),'calf'+l,'ouro')","P(to((x,-.028,.14),.096,.022),'calf'+l,'ouro'); P(to((x,.0,.47),.108,.018),'calf'+l,'ouro'); P(es((x,.03,.06),(.1,.15,.075)),'foot'+l,'ferro'); P(es((x,.13,.055),(.098,.11,.062)),'ball'+l,'ferro' if %s else 'ouro')"%CV+("; [P(co((x+sg*.09,-.01,z_),(x+sg*.2,-.01,z_+.03),.036,.002,6),'calf'+l,'lamc') for z_ in(.56,.4,.26)]; P(co((x,.13,.56),(x,.23,.6),.045,.002,6),'calf'+l,'lamc'); P(cx((x,.09,.32),(.02,.03,.22),(-.05,0,0)),'calf'+l,'verm'); [P(co(X(x_,0,.08),X(x_,0,.19),.034,.002,6),'lowerarm'+l,'lamc') for x_ in(.56,.65)]" if CV else "; P(cx((x,.09,.32),(.03,.03,.24),(-.05,0,0)),'calf'+l,'ouro'); los((x,.155,.55),.05,.04,m='gema',b='calf'+l)"))
    if CV:   # elmo preto com testeira de ferro, espigão e chifres marrons
        i=_S.index("if CR_:   # elmo vermelho"); _S=_S[:i]+"""c_(es((0,-.012,1.79),(.122,.126,.085)),'ferro'); c_(to((0,.0,1.768),.118,.02,(1,1.06,1)),'ouro'); c_(co((0,.125,1.755),(0,.085,1.96),.04,.0,4),'lamc'); c_(cx((0,.135,1.722),(.026,.03,.1),b=.005),'ouro')
for q in(-1,1):
    c_(cx((q*.108,.045,1.68),(.026,.075,.17),(0,-q*.08,0),.008),'ferro'); c_(cx((q*.1,.092,1.63),(.02,.03,.1),(0,0,q*.3),.004),'ouro')
    L_=[(q*.105,.0,1.79),(q*.2,.0,1.785),(q*.265,.0,1.86),(q*.262,.0,1.96),(q*.215,.0,2.05),(q*.2,.0,2.13)]
    for a_,b_,r0,r1 in zip(L_,L_[1:],(.056,.054,.046,.035,.022),(.054,.046,.035,.022,.003)): c_(co(a_,b_,r0,r1,10),'chifre'); c_(es(b_,(r1,r1,r1),n=10),'chifre')
    c_(co((q*.12,.0,1.79),(q*.16,.0,1.787),.066,.064,10),'ouro')
"""+_S[i:]
    # arma: substitui a lâmina
    _S=_troca(_S,"def chapa(pts,e,m):\n","def chapa(pts,e,m):\n    pts=[(x*.8,.34+(z-.34)*.8) for x,z in pts]   # mais curta: a lâmina inteira cabe na célula\n")
    i=_S.index("    chapa([(",_S.index("# espadão de pedra negra")); q0=_S.index("Q(co((0,0,-.3),(0,0,.28),.03,.03,10),'couro')"); q1=_S.index("RT=bpy.data.meshes",q0)
    _S=_S[:q0]+"Q(co((0,0,-.3),(0,0,.28),.034,.034,10),'couro'); [Q(to((0,0,z),.034,.01),'couroe') for z in(-.2,-.1,0,.1,.2)]\n"+("""Q(es((0,0,-.35),(.055,.055,.055)),'ferro'); [Q(co((dx*.03,dy*.03,-.36+dz*.03),(dx*.11,dy*.11,-.36+dz*.12),.026,.002,5),'lamc') for dx,dy,dz in((1,0,0),(-1,0,0),(0,1,0),(0,-1,0),(0,0,-1))]; Q(to((0,0,-.28),.04,.016),'ouro')
Q(es((0,0,.34),(.12,.085,.1)),'ferro'); [Q(curva([(q*.07,0,.33),(q*.18,0,.34),(q*.23,0,.46)],[.045,.04,.003],'cab',None),'cab') for q in(-1,1)]; [Q(es((.035,q*.08,.37),(.024,.02,.02)),'sangue') for q in(-1,1)]
chapa([(-.1,.4),(.1,.4),(.13,.62),(.12,.85),(.19,1.1),(.3,1.34),(.16,1.42),(.04,1.44),(-.1,1.36),(-.13,1.1),(-.12,.75)],.05,'lam'); chapa([(.1,.4),(.15,.44),(.175,.62),(.165,.84),(.24,1.08),(.38,1.36),(.27,1.4),(.18,1.12),(.115,.85),(.125,.62)],.056,'lamc')
chapa([(-.1,.4),(-.16,.42),(-.17,.6),(-.24,.68),(-.17,.72),(-.175,.88),(-.25,.97),(-.175,1.0),(-.17,1.14),(-.21,1.26),(-.13,1.36),(.04,1.49),(.3,1.4),(.04,1.43),(-.09,1.33),(-.12,1.1),(-.115,.75)],.062,'ouro')
chapa([(-.03,.46),(.02,.56),(-.01,.68),(.045,.8),(.01,.92),(.08,1.06),(.07,1.2),(.12,1.33),(.03,1.2),(.035,1.07),(-.035,.93),(-.0,.8),(-.05,.68),(-.02,.56)],.07,'sangue')
""" if CV else """Q(es((0,0,-.35),(.055,.055,.065)),'ouro'); Q(co((0,0,-.38),(0,0,-.47),.05,.002,6,False),'gema'); Q(to((0,0,-.27),.04,.016),'ouro')
for q in(-1,1): Q(curva([(q*.03,0,.3),(q*.2,0,.29),(q*.3,0,.42),(q*.27,0,.62)],[.06,.058,.042,.003],'ouro',None),'ouro')
[Q(co((0,0,.42),(dx*.17,0,.42+dz*.2),.062,.002,4,False),'gema') for dx,dz in((1,0),(-1,0),(0,1),(0,-1))]; Q(es((0,0,.42),(.06,.075,.06)),'gema')
chapa([(-.09,.5),(.1,.5),(.12,.75),(.12,1.0),(.06,1.28),(-.06,1.5),(-.24,1.68),(-.14,1.4),(-.1,1.1),(-.1,.8)],.05,'lam'); chapa([(.09,.5),(.14,.54),(.165,.76),(.165,1.02),(.1,1.32),(-.04,1.55),(-.25,1.7),(-.05,1.46),(.05,1.26),(.11,1.0),(.11,.75)],.056,'lamc')
chapa([(-.09,.5),(-.14,.52),(-.145,.8),(-.145,1.1),(-.185,1.4),(-.26,1.7),(-.13,1.4),(-.095,1.1),(-.095,.8)],.062,'ouro'); [Q(co((.0,0,z_),(dx*.05,0,z_+dz*.07),.022,.002,4,False),'ouro') for z_ in(.86,) for dx,dz in((1,0),(-1,0),(0,1),(0,-1))]; [Q(es((x_,s*.03,z_),(.016,.012,.016)),'ouro') for x_,z_ in((.04,.68),(-.03,1.04),(.03,1.18),(-.05,1.34)) for s in(-1,1)]
""")+("CP.hide_render=True\n" if CV else "CP.hide_render=False; CPV.scale=(1.12,1,.98)\n")+_S[q1:]
if HR in('vaen','vaee'):
    CN=HR=='vaen'
    _S=_cores(_S,tunica=(58,50,56),tunica2=(40,34,40),capa=(58,50,56),capa2=(40,34,40),barra=(206,152,66),magenta=(176,22,42),creme=(58,50,56),creme2=(40,34,40),couro=(120,70,46),calca=(150,24,40),ouro=(206,152,66),ouroc=(238,190,96),laco=(150,24,40),orbe=(96,14,24),orbec=(255,50,56),gema=(255,48,56),verdeg=(255,48,56),energia=(255,52,60),luz=(255,176,170),malha=(48,42,48)) if CN else _cores(_S,tunica=(36,56,166),tunica2=(28,38,112),capa=(36,56,166),capa2=(28,38,112),barra=(226,180,92),magenta=(44,76,206),creme=(244,232,216),creme2=(210,192,178),couro=(126,78,52),calca=(34,50,140),ouro=(226,180,92),ouroc=(248,212,136),laco=(150,30,62),orbe=(58,80,190),orbec=(120,200,255),gema=(70,150,255),verdeg=(70,150,255),energia=(84,140,255),luz=(214,240,255),malha=(30,36,86))
    _S=_troca(_S,",malha=("+("48,42,48" if CN else "30,36,86")+"))",",malha=("+("48,42,48" if CN else "30,36,86")+"),pelo=(250,242,228),pelo2=(212,198,186),pena=(74,68,80),penac=(112,106,122))")
    _S=_troca(_S,"if RB: c_(to((0,-.115,1.8)","if 1: c_(to((0,-.115,1.8)")
    # desenho do manto
    _S=_troca(_S,"else: k=2 if j==NR-2 or a==3 or (a==9 and j>1) or a==17 else 3 if a<3 else 4 if a in(4,5,6) else 3 if a>9 else 0","else: k="+("2 if j==NR-2 or a==4-(j in(4,5)) and j>0 or a==0 and j==8 else 4 if a<4 else 1 if a%5==2 else 0" if CN else "2 if j==NR-2 or a==2 or a==8 and j>1 or (a*5+j*3)%17==0 and a>2 else 4 if a<2 else 0 if a<9 else 1"))
    _S=_troca(_S,"if EL and not RB and (a==0 and j in(3,6) or a==1 and j in(4,5)): k=2",("if 0" if CN else "if a==0 and j in(5,7)")+": k=2")
    # ombros
    i=_S.index("for k,(z0,z1,r0,r1,m) in enumerate"); j=_S.index("if RB:\n",i)
    if CN: _S=_S[:i]+"""PEN=[]
for sg in(-1,1):
    cl='clavicle'+('_l' if sg<0 else '_r'); P(es((sg*.24,-.05,1.47),(.12,.13,.075),(0,sg*.4,0)),cl,'tunica')
    for r_,(n_,x0,z0,le) in enumerate(((6,.3,1.44,.24),(5,.27,1.5,.26),(4,.24,1.545,.25))):   # asas de penas pretas em três fileiras
        for k in range(n_): a=-1.15+2.3*k/(n_-1); o=co((sg*x0,-.055+math.sin(a)*.07,z0),(sg*(x0+le*(.55+.45*math.cos(a))),-.055+math.sin(a)*.24,z0+.02+.1*r_+.03*math.cos(a)),.046,.004,6); P(o,cl,'penac' if (k+r_)%2 else 'pena')
    P(cx((sg*.265,.05,1.52),(.2,.12,.05),(.5,sg*.35,0),.02),cl,'magenta'); P(curva([(sg*.13,.13,1.5),(sg*.27,.13,1.44),(sg*.39,.05,1.47)],[.015]*3,'ouro',cl),cl); P(curva([(sg*.14,-.02,1.585),(sg*.28,-.03,1.58),(sg*.4,-.02,1.5)],[.015]*3,'ouro',cl),cl)
    P(co((sg*.25,-.03,1.56),(sg*.25,-.03,1.62),.045,.07,8),cl,'ouro'); P(es((sg*.25,-.03,1.66),(.062,.062,.062)),cl,'gema'); P(es((sg*.265,.02,1.69),(.018,.014,.018)),cl,'luz')
    [P(to((sg*.13,.165-.006*k,1.45-.04*k),.02,.008,(1,1,1.3),(math.pi/2,0,(k%2)*1.3)),S3,'ouroc') for k in range(6)]
    # gola alta em pontas
    for k,(a_,h_) in enumerate(((.55,1.7),(1.05,1.8),(1.6,1.82),(2.15,1.76),(2.7,1.7))): p0=Vector((sg*math.sin(a_)*.11,-.02+math.cos(a_)*.1,1.5)); p1=Vector((sg*math.sin(a_)*.21,-.035+math.cos(a_)*.19,h_)); P(co(p0,p1,.075,.012,5),S3,'magenta'); P(co(p0+(p1-p0)*.3+Vector((sg*math.sin(a_)*.018,math.cos(a_)*.018,0)),p1+Vector((sg*math.sin(a_)*.012,math.cos(a_)*.012,.02)),.02,.006,5),S3,'ouro')
[P(cx((0,.158,z_),(.06,.012,.01),(0,r_,0)),S3,'couro') for z_ in(1.38,1.32,1.26) for r_ in(-.6,.6)]
"""+_S[j:]
    else: _S=_S[:i]+"""for sg in(-1,1):   # gola de pelo e manto com pontas de chifre
    cl='clavicle'+('_l' if sg<0 else '_r')
    for k in range(10): a=-1.8+k*.4; P(co((sg*(.24+.05*math.cos(a)),-.05+math.sin(a)*.1,1.42),(sg*(.36+.06*math.cos(a)),-.05+math.sin(a)*.22,1.24+.03*(k%2)),.07,.006,6),cl,'pelo' if k%2 else 'pelo2')
    P(co((sg*.35,-.05,1.49),(sg*.45,-.06,1.52),.055,.045,8),cl,'pelo'); P(co((sg*.45,-.06,1.515),(sg*.53,-.07,1.66),.045,.003,8),cl,'pelo')
c=co((0,-.035,1.36),(0,-.03,1.53),.27,.11,28); c.scale=(1.18,.76,1); P(c,S3,'capa'); P(to((0,-.035,1.365),.268,.022,(1.18,.76,1)),S3,bd); [P(es((math.sin(a)*.27,-.03+math.cos(a)*.175,1.43),(.016,.016,.016)),S3,'ouroc') for a in(-2.4,-1.9,-1.3,-.8,-.4,.4,.8,1.3,1.9,2.4)]
for k in range(12): a=k*math.tau/12+.26; P(co((math.sin(a)*.1,-.03+math.cos(a)*.09,1.57),(math.sin(a)*.2,-.035+math.cos(a)*.155,1.49),.06,.008,6),S3,'pelo' if k%2 else 'pelo2') if math.cos(a)<.75 else None
"""+_S[j:]
    i=_S.index("elif EL:\n    for sg in(-1,1): cl='clavicle'"); j=_S.index("else: los((0,.172,1.455)",i)
    _S=_S[:i]+("elif EL:\n    P(es((0,.0,1.12),(.176,.136,.12)),S1,'magenta'); [P(to((0,0,z_),.166,.013,(1.03,.8,1)),S1,'ouro') for z_ in(1.21,1.04)]; los((0,.165,1.1),.06,.035,m='ouroc',b=S1); los((0,.183,1.1),.04,.03,m='gema',b=S1)\n" if CN else "elif EL:\n    [P(co((0,.18,1.43),(dx*.12,.185,1.43+dz*.15),.045,.002,4,False),S3,'ouroc') for dx,dz in((1,0),(-1,0),(0,1),(0,-1))]; los((0,.21,1.43),.055,.04,m='gema',b=S3); [curva([(q*.04,.155,1.36),(q*.1,.13,1.24),(q*.05,.13,1.08)],[.011]*3,'ouroc',S3) for q in(-1,1)]\n")+_S[j:]
    # orbe com estrela ou redemoinho
    i=_S.index("if EL and not RB:\n    for k in range(4): a=k*math.tau/4"); j=_S.index("def globo(m)",i)
    _S=_S[:i]+("[(o.data.materials.append(M['orbec']),setattr(o,'parent',ANEL)) for o in(to((0,.0,.0),.122,.012,(1,1,1),(.9,.2,0)),)]\n" if CN else "[(o.data.materials.append(M['luz']),setattr(o,'parent',ANEL)) for o in[co((0,.0,.03),(dx*.15,.0+dy*.15,.03+dz*.16),.042,.002,4,False) for dx,dy,dz in((1,0,0),(-1,0,0),(0,1,0),(0,-1,0),(0,0,1),(0,0,-1))]]\n")+_S[j:]
    if CN: _S=_troca(_S,"CP.hide_render=not EL\n","CP.hide_render=True\n")
    else: _S=_troca(_S,"CP.hide_render=not EL\n",_pele_capa("",(.98,1,.86)).lstrip()); _S=_troca(_S,"for k in('capa','ouro')]","for k in('pelo','pelo2')]"); _S=_troca(_S,"CPV.scale=(.7,.9,.6)\n","")
if HR=='bruc':
    _S=_cores(_S,pano=(62,56,72),pano2=(44,38,50),borda=(222,166,58),panof=(62,56,72),mad=(240,224,184),couro=(92,62,48),couroc=(206,150,56),couroe=(60,44,42),ferro=(62,56,72),ferroc=(222,166,58),chifre=(84,68,66),pelo=(222,166,58),pelo2=(168,112,40),fogo=(226,28,40),energia=(255,92,64),cristal=(255,44,56),luz=(255,236,190))
    _S=_troca(_S,"olho=(255,206,60)","rubro=(192,24,42),rubro2=(130,18,34),cobra=(40,104,84),olho=(255,206,60)")
    # manto: barras de ouro em camadas, tira vermelha dos lados, rasgado embaixo
    _S=_troca(_S,"a=min(i,NC-1-i); f_.material_index=2 if j>=NR-2 or VA==1 and a in(3,8) and j>1 else 3 if VA==2 and a<4 else 1 if (i//3)%3==0 else 0;","a=min(i,NC-1-i); f_.material_index=1 if j>=NR-2 else 2 if j in(3,6) or a%6==0 and j in(4,7) else 4 if a in(4,5) and j>6 else 1 if (i//3)%3==0 else 0;")
    _S=_troca(_S,"MS_=('pano','pano2','borda','panof')","MS_=('pano','pano2','borda','panof','rubro')")
    _S=_troca(_S,'(.62 if mon else 1)','(.62 if mon else 1-.42*max(0,min(1,((ler("foot_l").translation-ler("foot_r").translation).xy.length-.6)/.4)))')   # passada larga: a barra sobe e as pernas aparecem
    _S=_troca(_S,'(.68+.12*tri+.05*pf)','(.58+.12*tri+.05*pf)')
    _S=_troca(_S,"if VA==2: corrente([(-.17,.13,1.5),(-.15,.2,1.36),(-.1,.21,1.22)],S3,6); corrente([(.17,.13,1.5),(.15,.2,1.36),(.1,.21,1.22)],S3,6); [caveira((q*.13,.225,1.25),.09,S3) for q in(-1,1)]","[curva([(q*.24,.08,1.42-z_),(q*.12,.2,1.34-z_),(0,.21,1.24-z_)],[.02]*3,'borda',S3) for q in(-1,1) for z_ in(0,.12)]")
    i=_S.index("caveira((0,.215,1.0),.15,'pelvis',bico=1)"); j=_S.index("\n",i); _S=_S[:i]+"los((0,.21,1.02),.1,.05,m='borda',b='pelvis'); los((0,.235,1.02),.06,.05,m='cristal',b='pelvis'); [(corrente([(-.13,.2,z_+.09),(-.06,.25,z_+.02),(.06,.25,z_+.02),(.13,.2,z_+.09)],'pelvis',8),caveira((0,.285,z_),.115,'pelvis')) for z_ in(.86,.68)]"+_S[j:]
    _S=_troca(_S,"if VA:   # pele de bicho em volta do quadril\n    for i in range(17):","if VA:   # pontas de ouro em volta do quadril\n    for i in range(11):"); _S=_troca(_S,"a=i*math.tau/17+.18","a=i*math.tau/11+.28"); _S=_troca(_S,"(math.cos(a)*.3,math.sin(a)*.27,.78+.05*(i%2)),.075,.004,6)","(math.cos(a)*.29,math.sin(a)*.26,.86+.03*(i%2)),.055,.004,5)")
    # mangas largas: forro vermelho com barra de ouro
    _S=_troca(_S,"P(co(X(.44),X(.66),.12,.165),'lowerarm'+l,'pano');","P(co(X(.44),X(.67),.12,.17),'lowerarm'+l,'pano'); lt(.67,.165,.02,'borda','lowerarm'); P(co(X(.55),X(.685),.13,.158),'lowerarm'+l,'rubro');")
    _S=_troca(_S,"'lowerarm'+l,'pano2' if k%2 else 'borda')","'lowerarm'+l,'rubro2' if k%2 else 'rubro')")
    # ombreiras com pontas de ouro e gema vermelha
    _S=_troca(_S,"caveira((sg*.27,.04,1.6),.19,cl,rz=-sg*.5)","los((sg*.3,.105,1.53),.08,.045,(.5,0,-sg*.3),'borda',cl); los((sg*.302,.13,1.54),.055,.045,(.5,0,-sg*.3),'cristal',cl); [curva([(sg*x_,y_,1.53),(sg*(x_+.07),y_,1.57),(sg*(x_+.09),y_,1.7)],[.045,.036,.003],'borda',cl) for x_,y_ in((.25,-.06),(.35,-.04),(.42,-.08))]")
    # cabeça: caveira na testa, chifres, gola alta vermelha com ouro
    _S=_troca(_S,"for o in RS: bpy.ops.object.select_all","""c_(es((0,.085,1.875),(.075,.06,.062)),'osso'); c_(co((0,.12,1.85),(0,.15,1.775),.036,.006,6),'osso'); [c_(es((q*.034,.135,1.875),(.022,.016,.022)),'preto') for q in(-1,1)]
for q in(-1,1):
    L_=[(q*.06,.02,1.92),(q*.13,.0,2.0),(q*.15,-.01,2.1),(q*.115,-.01,2.19),(q*.13,-.01,2.28)]
    for a_,b_,r0,r1 in zip(L_,L_[1:],(.052,.048,.038,.024),(.048,.038,.024,.003)): c_(co(a_,b_,r0,r1,10),'chifre'); c_(es(b_,(r1,r1,r1),n=10),'chifre')
    for a_,h_,w_ in((.95,1.86,.2),(1.5,1.97,.25),(2.1,1.9,.24),(2.75,1.84,.2)): p0=Vector((q*math.sin(a_)*.14,-.05+math.cos(a_)*.12,1.6)); p1=Vector((q*math.sin(a_)*w_,-.06+math.cos(a_)*w_*.85,h_)); P(co(p0,p1,.085,.014,5),S3,'rubro'); d_=Vector((q*math.sin(a_)*.02,math.cos(a_)*.02,0)); P(co(p0.lerp(p1,.25)+d_,p1+d_*.6+Vector((0,0,.02)),.022,.007,5),S3,'borda')
for o in RS: bpy.ops.object.select_all""")
    # cajado: vértebras, lança de cristal, asas pretas e a cobra enrolada
    i=_S.index("    Qc([(0,.0,-1.1),(.02,.02,-.7),(-.02,-.015,-.3),(.015,.012,.1),(0,-.01,.45),(0,0,.7)]"); j=_S.index("if VA==2:   # chifres das costas",i)
    _S=_S[:i]+"""    Q(co((0,0,-1.1),(0,0,.66),.034,.036,10),'mad'); [Q(es((0,0,z_),(.052,.056,.03)),'mad') for z_ in(-1.08,-.86,-.64,-.42,-.2,.14,.34)]
    Qc([(math.cos(k*1.05)*.058,math.sin(k*1.05)*.058,.2+k*.045) for k in range(11)]+[(.06,-.12,.78),(.08,-.17,.9),(.1,-.12,.96)],[.022]*11+[.026,.026,.022],'cobra'); Q(es((.11,-.1,.965),(.034,.044,.026)),'cobra')
    Q(co((0,0,.6),(0,0,.8),.045,.09,8),'osso'); [Q(co((0,q*.06,.72),(0,q*.13,.86),.04,.01,6),'osso') for q in(-1,1)]; Q(co((0,0,.8),(0,0,1.0),.055,.075,4,False),'cristal'); Q(co((0,0,.995),(0,0,1.26),.075,.002,4,False),'cristal')
    for q in(-1,1): Qc([(0,q*.06,.76),(0,q*.2,.78),(0,q*.25,.92),(0,q*.18,1.08)],[.046,.05,.036,.004],'ferro'); Qc([(0,q*.08,.72),(0,q*.2,.68),(0,q*.27,.72)],[.034,.03,.003],'rubro')
"""+_S[j:]
    _S=_troca(_S,"if VA==2:   # chifres das costas","if 0:   # chifres das costas"); _S=_troca(_S,"FS.scale=(1e-4,)*3 if VA==0 else (1.15,)*3","FS.scale=(1e-4,)*3"); _S=_troca(_S,"viva(FS,1.1*(.85+.15*k)) if VA else None","None")
if HR=='brue':   # bruxo Estelar: capuz azul-noite com ouro, ombreiras de espinho, caveira de olhos azuis no cinto, cajado de esfera armilar
    _S=_cores(_S,pano=(54,54,146),pano2=(38,36,104),borda=(222,170,74),panof=(44,60,176),mad=(38,54,160),calca=(48,46,66),couro=(62,60,78),couroc=(200,150,66),couroe=(44,42,56),faixa=(52,52,76),faixa2=(222,170,74),corda=(222,170,74),ferro=(62,62,82),ferroc=(150,152,172),fogo=(36,72,232),energia=(76,146,255),cristal=(74,160,255),luz=(214,240,255))
    # cinto: caveira de olhos azuis no lugar da corda e da bolsa
    i=_S.index("    P(to((0,0,1.035),.2,.02,(1.06,.86,1)),'pelvis','corda')"); j=_S.index("elif VA==1:\n    for z in(1.045",i)
    _S=_S[:i]+"""    P(to((0,0,1.045),.203,.014,(1.06,.86,1)),'pelvis','borda'); P(to((0,0,.99),.207,.014,(1.06,.86,1)),'pelvis','borda'); caveira((0,.215,1.02),.17,'pelvis','ferroc'); [P(es((q*.036,.292,1.015),(.018,.014,.018)),'pelvis','cristal') for q in(-1,1)]; los((0,.215,1.13),.045,.035,m='cristal',b=S1)
"""+_S[j:]
    i=_S.index("if VA==0: curva([(-.2,.02,1.5)"); j=_S.index("\n",i)
    _S=_S[:i]+"""[curva([(q*.2,.1,1.4),(q*.1,.2,1.33),(q*.08,.19,1.2)],[.017]*3,'borda',S3) for q in(-1,1)]
[P(co((.17,.17,1.44),(.17+dx*.12,.185,1.44+dz*.14),.042,.002,4,False),S3,'borda') for dx,dz in((1,0),(-1,0),(0,1),(0,-1))]; [P(co((.17,.205,1.44),(.17+dx*.075,.21,1.44+dz*.09),.034,.002,4,False),S3,'cristal') for dx,dz in((1,0),(-1,0),(0,1),(0,-1))]"""+_S[j:]
    # manto comprido em tiras com barra de ouro e constelações
    _S=_troca(_S,"(.3+.09*tri+.04*pf) if VA==0","(.56+.1*tri+.04*pf if min(i,NC-1-i)>3 else .7-.03*min(i,NC-1-i)) if VA==0")
    _S=_troca(_S,"(.62 if mon else 1)","(.62 if mon else 1-.42*max(0,min(1,((ler('foot_l').translation-ler('foot_r').translation).xy.length-.6)/.4)))")
    _S=_troca(_S,"f_.material_index=2 if j>=NR-2 or VA==1 and a in(3,8) and j>1 else 3 if VA==2 and a<4 else 1 if (i//3)%3==0 else 0;","f_.material_index=2 if j>=NR-2 or a==4 or a==0 and j in(5,6) or a==1 and j==5 or a in(11,18) and j>2 or (a*7+j*5)%23==0 and a>4 else 3 if a<4 else 1 if (i//3)%3==0 else 0;")
    # ombreiras de placa com espinhos, bracelete com barra de ouro
    _S=_troca(_S,"        P(es((sg*.28,-.045,1.5),(.18,.18,.105),(0,sg*.42,0)),cl,'pano')\n","""        P(es((sg*.32,-.055,1.5),(.18,.19,.11),(0,sg*.42,0)),cl,'ferro'); P(to((sg*.35,-.055,1.455),.17,.026,(1,1.1,1.1),(0,sg*.45,0)),cl,'borda'); P(to((sg*.21,-.045,1.54),.125,.02,(1,1.1,1),(0,math.pi/2-sg*.3,0)),cl,'borda')
        [P(co((sg*a_[0],a_[1],a_[2]),(sg*b_[0],b_[1],b_[2]),r_,.002,5,False),cl,'ferroc') for a_,b_,r_ in(((.27,-.03,1.59),(.29,-.03,1.77),.06),((.38,-.04,1.55),(.47,-.04,1.69),.056),((.32,.09,1.56),(.35,.16,1.66),.042))]
""")
    _S=_troca(_S,"'pano' if k%2 else 'borda')\n    if VA==1:","'pano' if k%2 else 'pano2')\n    if VA==1:")
    _S=_troca(_S,"for x in(.565,.62,.675,.725)]","for x in((.555,.735) if VA==0 else (.565,.62,.675,.725))]")
    # cajado
    i=_S.index("if VA==0:\n    Qc([(0,.0,-1.1)"); j=_S.index("elif VA==1:\n    Q(co((0,0,-1.1),(0,0,.64)",i)
    _S=_S[:i]+"""if VA==0:
    Q(co((0,0,-1.1),(0,0,.62),.034,.034,10),'mad'); Q(co((0,0,-1.16),(0,0,-.98),.04,.055,8),'borda'); Qc([(math.cos(k*1.3)*.038,math.sin(k*1.3)*.038,-.95+k*.075) for k in range(20)],[.012]*20,'borda')
    Q(co((0,0,.5),(0,0,.66),.045,.07,8),'borda'); Q(co((0,0,.6),(0,0,.72),.05,.002,4,False),'cristal'); [Qc([(0,q*.04,.64),(0,q*.12,.7),(0,q*.17,.8)],[.03,.03,.02],'borda') for q in(-1,1)]
    for rx,ry in((0,math.pi/2),(.5,1.2),(-.5,1.2),(1.2,.0)): Q(to((0,0,.95),.2,.018,(1,1,1),(rx,ry,0)),'borda')
    [Q(co((0,0,.95),(dx*.24,dy*.27,.95+dz*.3),.06,.002,4,False),'cristal') for dx,dy,dz in((1,0,0),(-1,0,0),(0,1,0),(0,-1,0),(0,0,1),(0,0,-1))]; Q(es((0,0,.95),(.05,.05,.05)),'luz')
"""+_S[j:]
    _S=_troca(_S,"CP.hide_render=True; G.scale=(.9,)*3","CP.hide_render=False; CPV.scale=(1.02,1,.8); G.scale=(.9,)*3")
