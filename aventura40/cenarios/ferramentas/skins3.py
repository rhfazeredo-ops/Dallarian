# Lunara Estelar (lune), Lyandra Carmesim (lyac) e Fênix Esmeralda (lyaf). Lido pelo heroi.py como o skins7.py: troca peças no texto _S.
def _entre(s,a,b,novo): i=s.index(a); j=s.index(b,i); return s[:i]+novo+s[j:]
_k3=re.search(r'^C=dict\(.*\)$',_S,re.M).group(0)
def _mais(s,x): return s.replace(_k3,_k3+"\nC.update(%s)"%x)
if HR=='lune':
    _S=_mais(_S,"verde=(42,62,186),verde2=(30,38,116),oliva=(54,84,220),folha=(240,184,72),ouro=(240,184,72),creme=(44,38,92),couro=(46,44,112),couroe=(34,32,78),calca=(48,42,84),mad=(62,54,100),gema=(84,190,255),flor=(240,184,72),prata=(244,206,110),luz=(150,206,255),pena=(246,242,250),pena2=(196,190,214),estr=(150,226,255)")
    # gola alta, pedra de estrela e ramos de ouro no peito (no lugar da capinha de folhas)
    i=_S.index("else:\n    P(to((0,-.015,1.455),.105,.034"); j=_S.index("c=co((0,0,.99),(0,0,1.05),.155,.15,20)",i)
    _S=_S[:i]+"""else:
    P(es((0,-.02,1.44),(.17,.11,.08)),S3,'verde2')
    for q in(-1,1):
        for a_,h_ in((.75,1.6),(1.35,1.64),(2.0,1.64),(2.7,1.62)): p0=Vector((q*math.sin(a_)*.1,-.01+math.cos(a_)*.09,1.47)); p1=Vector((q*math.sin(a_)*.145,-.02+math.cos(a_)*.13,h_)); P(co(p0,p1,.055,.045,6),S3,'verde2'); P(es(p1,(.04,.034,.018)),S3,'ouro')
        curva([(0,.168,1.2),(q*.05,.172,1.29),(q*.13,.13,1.38)],[.016,.014,.008],'ouro',S3); curva([(q*.03,.166,1.25),(q*.1,.15,1.27),(q*.15,.09,1.3)],[.013,.012,.005],'ouro',S3); curva([(q*.03,.15,1.4),(q*.1,.12,1.45),(q*.16,.05,1.47)],[.015,.014,.01],'ouro',S3); curva([(0,.14,1.18),(q*.06,.125,1.12),(q*.1,.08,1.05)],[.013,.011,.006],'ouro',S1)
    [P(co((0,.165,1.42),(dx*.085,.175,1.42+dz*.11),.036,.002,4,False),S3,'ouro') for dx,dz in((1,0),(-1,0),(0,1),(0,-1))]; [P(co((0,.19,1.42),(dx*.055,.195,1.42+dz*.075),.03,.002,4,False),S3,'gema') for dx,dz in((1,0),(-1,0),(0,1),(0,-1))]
"""+_S[j:]
    _S=_troca(_S,"if not GL_: P(es((-.18,.09,.92)","if 0: P(es((-.18,.09,.92)")
    # cinto com lua crescente e folhas
    _S=_troca(_S,"elif EL: los((0,.15,1.02),.055,.04,m='couro' if LL_ else 'ouro',b='pelvis'); los((0,.168,1.02),.034,.035,m='gema',b='pelvis')","""elif EL:
    P(to((0,0,1.045),.166,.012,(1.08,.86,1)),'pelvis','ouro'); P(to((0,0,.99),.168,.012,(1.08,.86,1)),'pelvis','ouro'); curva([(.062*math.cos(a),.172,1.02+.062*math.sin(a)) for a in[.9+k*.55 for k in range(9)]],[.005,.014,.021,.026,.027,.026,.021,.014,.005],'ouro','pelvis'); [P(co((q*(.07+.05*k),.15-.03*k,1.02),(q*(.13+.05*k),.15-.045*k,1.05-.05*(k%2)),.022,.003,5),'pelvis','folha') for q in(-1,1) for k in(0,1)]""")
    _S=_troca(_S,"'oliva' if i%2 else 'ouro')\nTB=","'oliva' if i%2 else 'verde2')\nTB="); _S=_troca(_S,"in((.105,.0,bd),(.075,.03,","in((.092,-.004,bd),(.078,.026,")
    # constelações na saia
    _S=_troca(_S,"TB=bpy.data.objects.new('tb',None)","[P(es((math.cos(a)*r_,math.sin(a)*r_*.86,z_),(.014,.014,.014)),'pelvis','ouro') for a,r_,z_ in((.5,.212,.75),(.9,.225,.68),(2.3,.212,.76),(2.7,.226,.67),(3.6,.214,.74),(4.2,.226,.67),(4.9,.212,.76),(5.6,.224,.69))]\nTB=bpy.data.objects.new('tb',None)")
    _S=_troca(_S,"    for z in(.86,.76,.66): [T(co((0,.222,z-.03),(q*.055,.222,z+.03),.018,.003,5),'folha') for q in(-1,1)]","    [T(es((x_,.222,z_),(.013,.012,.013)),'ouro') for x_,z_ in((-.03,.9),(.03,.83),(-.035,.76),(.025,.7),(-.01,.62))]; [T(co((a_[0],.221,a_[1]),(b_[0],.221,b_[1]),.005,.005,4),'ouro') for a_,b_ in(((-.03,.9),(.03,.83)),((.03,.83),(-.035,.76)),((-.035,.76),(.025,.7)),((.025,.7),(-.01,.62)))]")
    # ombreira azul com barra de ouro, ponta virada e asa branca embaixo; manga justa, bota azul com estrela no joelho
    i=_S.index("        for k in range(5): a=-1.1+k*.55; P(co((sg*.2,-.055"); j=_S.index("if BQ_:   # disco de madeira",i)
    _S=_S[:i]+"""        for r_ in(1,0):
            for k in range(6): a=-1.2+k*.48; P(co((sg*(.25+.03*r_),-.055+math.sin(a)*.06,1.45-.02*r_),(sg*(.4+.05*r_+.05*math.cos(a)),-.055+math.sin(a)*.2,1.38-.09*r_+.03*(k%2)),.05,.006,6),cl,'pena' if (k+r_)%3 else 'pena2')
        P(es((sg*.24,-.055,1.5),(.13,.15,.075),(0,sg*.5,0)),cl,'verde'); P(to((sg*.275,-.055,1.475),.125,.021,(1,1.18,1),(0,sg*.55,0)),cl,'ouro'); P(to((sg*.17,-.05,1.53),.085,.017,(1,1.2,1),(0,sg*.8,0)),cl,'ouro'); P(co((sg*.27,-.055,1.55),(sg*.37,-.07,1.7),.045,.003,6),cl,'ouro'); curva([(sg*.2,.075,1.53),(sg*.27,.09,1.5),(sg*.32,.06,1.47)],[.008,.018,.006],'ouro',cl)
        P(co(X(.36),X(.47),.085,.075),'upperarm'+l,'verde'); lt(.47,.078,.014,'ouro','upperarm'); P(co(X(.52),X(.72),.066,.054),'lowerarm'+l,'verde'); [lt(x_,.064-.05*(x_-.52),.014,'ouro','lowerarm') for x_ in(.53,.71)]; P(co(X(.52,.05,0),X(.43,.11,0),.03,.003,5),'lowerarm'+l,'ouro')
        P(co((x,-.01,.5),(x,-.035,.1),.08,.066),'calf'+l,'couro'); P(co((x,.05,.5),(x,.05,.63),.062,.006,5,False),'calf'+l,'ouro'); los((x,.09,.52),.075,.04,m='ouro',b='calf'+l); los((x,.112,.52),.046,.035,m='gema',b='calf'+l); [P(to((x,-.03,z_),.08,.014),'calf'+l,'ouro') for z_ in(.33,.17)]; P(co((x,.05,.33),(x,.035,.19),.022,.01,5),'calf'+l,'ouro'); P(es((x,.115,.048),(.06,.085,.046)),'ball'+l,'ouro')
"""+_S[j:]
    # cajado: galho escuro com cipó de ouro, lua crescente e estrela
    i=_S.index("else:\n    gal([(0,0,.7),(-.12,0,.8)"); j=_S.index("if NV_:   # gira o gancho",i)
    _S=_S[:i]+"""else:
    gal([(0,0,.7),(-.1,0,.78),(-.17,0,.9)],[.036,.03,.006],'mad'); gal([(0,0,.7),(.09,0,.77),(.15,0,.87)],[.034,.026,.005],'mad'); gal([(.17*math.cos(a),0,.98+.17*math.sin(a)) for a in[1.1+k*.52 for k in range(9)]],[.005,.028,.04,.048,.052,.048,.04,.028,.005],'ouro')
    [Q(co((.03,0,.99),(.03+dx*.11,dy*.11,.99+dz*.15),.036,.002,4,False),'estr') for dx,dy,dz in((1,0,0),(-1,0,0),(0,0,1),(0,0,-1),(0,1,0),(0,-1,0))]; Q(es((.03,0,.99),(.034,.04,.04)),'gema')
    gal([(math.sin(k*1.25)*.036,math.cos(k*1.25)*.036,-.85+k*.12) for k in range(13)],[.013]*13,'folha'); [Q(co((q*a_,0,z_),(q*(a_+.1),0,z_+.09),.034,.003,6),'folha') for q,a_,z_ in((-1,.12,.8),(-1,.16,.88),(1,.12,.83),(1,.03,.3),(-1,.03,-.1),(1,.03,-.45))]
    bpy.context.view_layer.update(); R4=Matrix.Rotation(math.radians(48),4,'Z')
    for o_ in list(G.children): o_.matrix_world=G.matrix_world@R4@G.matrix_world.inverted()@o_.matrix_world
    G.scale=(.95,)*3
"""+_S[j:]
if HR in('lyac','lyaf'):
    CA=HR=='lyac'
    _S=_mais(_S,"verm=(56,46,54),verms=(38,32,42),vermc=(66,56,64),preto2=(46,40,48),rubro=(196,26,38),rubro2=(134,18,34),ouro=(212,146,56),ouroc=(240,184,84),barra=(212,146,56),gema=(255,48,54),energia=(255,46,52),luz=(255,36,46),aco=(56,50,62),acoc=(84,78,92),calca=(50,42,50),cabo=(120,40,40),malha=(50,42,50),labio=(190,40,44)" if CA else "verm=(188,28,40),verms=(126,18,36),vermc=(206,36,44),preto2=(34,104,52),rubro=(188,28,40),rubro2=(126,18,36),ouro=(240,176,48),ouroc=(255,212,84),barra=(240,176,48),gema=(44,214,92),energia=(255,196,60),luz=(255,226,120),calca=(188,28,40),branco=(244,236,214),luva=(92,46,44),malha=(126,18,36)")
    # tronco: top curto, barriga de fora
    i=_S.index("else:        # peitoral carmesim"); j=_S.index("# cinto, abas e saiote",i)
    _S=_S[:i]+"""else:        # top curto com a barriga de fora
    P(es((0,-.012,1.37),(.196,.142,.16)),S3,'verm'); [P(es((q*.085,.08,1.35),(.095,.086,.085)),S3,'%s') for q in(-1,1)]; P(es((0,-.02,1.47),(.17,.1,.06)),S3,'verm'); P(es((0,-.003,1.14),(.142,.11,.2)),S1,'pele'); [P(cx((q*.03,.1045,1.15),(.008,.012,.13),b=.002),S1,'cab') for q in()]
    P(to((0,-.005,1.255),.166,.018,(1.08,.86,1)),S3,'ouro'); [curva([(0,.17,1.285),(q*.09,.15,1.265),(q*.17,.06,1.27)],[.02,.018,.012],'ouro',S3) for q in(-1,1)]; [curva([(0,.168,1.44),(q*.07,.17,1.42),(q*.15,.1,1.36),(q*.17,.08,1.28)],[.013,.013,.012,.01],'%s',S3) for q in(-1,1)]
    c=co((0,-.005,1.47),(0,.0,1.56),.1,.112,16); c.scale=(1.05,.92,1); P(c,S3,'%s'); P(to((0,.0,1.56),.112,.012,(1.05,.92,1)),S3,'%s')
    for p_ in FENIX: P(chapa([(x*.5,1.35+z*.42) for x,z in p_],.182,'%s',.02,.8),S3,'%s')
    los((0,.17,1.45),.055,.035,(.1,0,0),'ouro',S3); los((0,.19,1.45),.036,.03,(.1,0,0),'gema',S3)
"""%(('vermc','rubro','rubro','ouro','rubro','rubro') if CA else ('preto2','ouro','verm','ouro','ouroc','ouroc'))+_S[j:]
    if not CA: _S=_troca(_S,"# cinto, abas e saiote\n","los((0,.205,1.34),.045,.035,m='gema',b=S3)\n# cinto, abas e saiote\n")
    # cinto largo e lados da saia
    i=_S.index("        for x,y,rz in((.135,.115,-.45)"); j=_S.index("TB=bpy.data.objects.new('tb'",i)
    _S=_S[:i]+"""        P(co((sg*.1,.02,1.0),(sg*.19,.0,.9),.12,.1,8),'pelvis','%s'); curva([(sg*.02,.17,1.0),(sg*.13,.12,.96),(sg*.21,-.02,.94),(sg*.12,-.15,.96)],[.02]*4,'ouro','pelvis')
        for k,a in enumerate((-.35,-.8)): P(co((sg*math.cos(a)*.17,math.sin(a)*.15,.98),(sg*math.cos(a)*(.27+.02*k),math.sin(a)*(.26+.02*k),.42),.085,.12,4,False),'pelvis','%s' if k%%2==0 else '%s'); P(co((sg*math.cos(a)*(.268+.02*k),math.sin(a)*(.258+.02*k),.44),(sg*math.cos(a)*(.275+.02*k),math.sin(a)*(.266+.02*k),.4),.123,.125,4,False),'pelvis','%s')
"""%(('verms','verms','verm','ouro') if CA else ('preto2','rubro','rubro2','rubro2'))+_S[j:]
    # tabardo
    i=_S.index("    T(cx((0,.18,.76),(.19,.02,.42)),'verm' if not ES_"); j=_S.index("else: T(cx((0,.12,.9),(.07,.012,.14)),'calca')",i)
    _S=_S[:i]+("""    T(cx((0,.18,.68),(.19,.02,.6)),'ouro'); T(cx((0,.188,.69),(.15,.022,.58)),'verms'); T(cx((0,.196,.79),(.15,.02,.36)),'ouro'); o=co((0,.196,.615),(0,.196,.52),.106,.0,4,False); o.scale=(1,.14,1); T(o,'ouro'); T(cx((0,.204,.8),(.11,.022,.35)),'verm'); o=co((0,.204,.63),(0,.204,.56),.078,.0,4,False); o.scale=(1,.16,1); T(o,'rubro'); T(co((0,.216,.94),(0,.216,.68),.02,.012,4),'rubro'); [T(co((0,.216,.72),(q*.045,.216,.78),.014,.003,4),'rubro') for q in(-1,1)]
""" if CA else """    T(cx((0,.18,.72),(.2,.02,.5)),'ouro'); T(cx((0,.188,.73),(.165,.022,.49)),'preto2'); T(cx((0,.196,.74),(.115,.02,.52)),'ouro'); T(cx((0,.204,.86),(.085,.022,.24)),'verm'); T(cx((0,.204,.62),(.085,.022,.26)),'branco'); o=co((0,.2,.49),(0,.2,.38),.084,.0,4,False); o.scale=(1,.2,1); T(o,'ouro'); T(co((0,.215,.76),(0,.23,.76),.045,.0,4,False),'gema'); [T(co((0,.216,.78),(q*.045,.216,.88),.014,.003,4),'ouroc') for q in(-1,1)]; T(co((0,.215,.49),(0,.23,.49),.035,.0,4,False),'gema')
""")+_S[j:]
    # ombros e braços
    i=_S.index("    else:   # três placas com beirada de ouro em cada ombro"); j=_S.index("    P(es(X(.78),(.052,.056,.05)),'hand'+l,'calca')",i)
    _S=_S[:i]+("""    else:   # penas vermelhas em três fileiras sob a placa preta
        for r_ in range(3):
            for k in range(5): a=-1.15+k*.575; P(co((sg*(.22+.05*r_),-.055+math.sin(a)*.07,1.5-.045*r_),(sg*(.4+.045*r_+.05*math.cos(a)),-.055+math.sin(a)*.21,1.49-.1*r_+.03*(k%2)),.056,.004,6),cl,('rubro','rubro','rubro2')[(k+r_)%3] if r_<2 else 'verm')
        P(es((sg*.2,-.05,1.52),(.1,.125,.055),(0,sg*.4,0)),cl,'verm'); P(to((sg*.235,-.05,1.5),.1,.018,(1,1.15,1),(0,sg*.5,0)),cl,'ouro'); P(to((sg*.15,-.045,1.54),.075,.015,(1,1.25,1),(0,sg*.9,0)),cl,'ouro')
        P(co(X(.3),X(.4),.078,.082),'upperarm'+l,'verms'); lt(.4,.08,.013,'ouro','upperarm'); P(co(X(.5),X(.72),.068,.054),'lowerarm'+l,'verm'); [P(co(X(.7-.07*k,.03,.0),X(.56-.07*k,.12,.0),.04,.003,5),'lowerarm'+l,'rubro') for k in range(2)]; lt(.71,.056,.012,'rubro','lowerarm')
""" if CA else """    else:   # asa dourada aberta em cada ombro, com esmeraldas
        for r_ in range(3):
            for k in range(3): a=-.85+k*.85; P(co((sg*(.2+.03*r_),-.055+math.sin(a)*.07,1.54-.055*r_),(sg*(.47+.02*r_+.03*math.cos(a)),-.055+math.sin(a)*.2,1.62-.13*r_),.085,.006,8),cl,('ouroc','ouro','ouroc')[r_])
        P(es((sg*.22,-.05,1.51),(.115,.14,.065),(0,sg*.45,0)),cl,'ouro'); P(es((sg*.23,-.02,1.575),(.045,.055,.03)),cl,'gema'); los((sg*.2,.085,1.49),.06,.03,(.4,0,-sg*.3),'ouroc',cl); los((sg*.202,.105,1.495),.042,.035,(.4,0,-sg*.3),'gema',cl)
        P(co(X(.28),X(.38),.085,.095),'upperarm'+l,'preto2'); lt(.38,.092,.016,'ouro','upperarm'); P(co(X(.36),X(.43),.08,.085),'upperarm'+l,'verm')
        P(co(X(.5),X(.72),.068,.054),'lowerarm'+l,'verm'); P(co(X(.71,.03,.0),X(.5,.1,.0),.05,.004,6),'lowerarm'+l,'ouro'); P(co(X(.69,.04,.02),X(.56,.12,.03),.036,.003,6),'lowerarm'+l,'ouroc'); [lt(x_,.06,.014,'ouro','lowerarm') for x_ in(.53,.71)]
""")+_S[j:]
    # pernas: coxa de fora, bota acima do joelho
    _S=_troca(_S,"'thigh'+l,'calca' if not EL else 'vermc'); P(es((x,0,.535)","'thigh'+l,'calca' if not EL else 'pele'); P(es((x,0,.535)")
    i=_S.index("    else:\n        P(to((x,0,.72),.1,.018),'thigh'+l,'ouro')"); j=_S.index("# cabeça\n",i)
    _S=_S[:i]+("""    else:
        P(co((x,0,.72),(x,0,.55),.102,.086),'thigh'+l,'verm'); P(to((x,0,.72),.1,.016),'thigh'+l,'rubro'); P(es((x,0,.53),(.084,.084,.085)),'calf'+l,'verm'); P(co((x,-.005,.52),(x,-.035,.1),.084,.068),'calf'+l,'verm'); los((x,.08,.53),.115,.045,m='ouro',b='calf'+l); los((x,.102,.53),.078,.045,m='gema',b='calf'+l); [P(co((x,.05,.42-.1*k),(x,.055,.34-.1*k),.05,.012,5,False),'calf'+l,'ouro' if k==0 else 'rubro') for k in range(3)]
        P(es((x,.03,.053),(.068,.118,.058)),'foot'+l,'rubro'); P(to((x,-.01,.12),.076,.016,(1,1.1,1),(.3,0,0)),'foot'+l,'ouro'); P(es((x,.118,.047),(.06,.082,.047)),'ball'+l,'verm'); P(co((x,.12,.07),(x,.2,.03),.03,.004,5),'ball'+l,'ouro')
""" if CA else """    else:
        P(co((x,0,.74),(x,0,.55),.102,.086),'thigh'+l,'branco'); P(to((x,0,.74),.1,.02),'thigh'+l,'ouro'); P(es((x,0,.53),(.086,.086,.088)),'calf'+l,'ouro'); P(co((x,-.005,.52),(x,-.035,.1),.088,.07),'calf'+l,'ouro'); [P(co((x+d_*.05,.05-abs(d_)*.03,.42),(x+d_*.085,.07-abs(d_)*.05,.68-.05*abs(d_)),.045,.004,6),'calf'+l,'ouroc') for d_ in(-1,0,1)]; los((x,.1,.52),.07,.045,m='gema',b='calf'+l)
        [P(co((x+d_*.045,.03,.16+.09*k),(x+d_*.1,.02,.3+.09*k),.034,.003,5),'calf'+l,'ouroc') for d_ in(-1,1) for k in(0,1)]; los((x,.06,.18),.045,.03,m='gema',b='calf'+l); P(es((x,.03,.053),(.068,.118,.058)),'foot'+l,'ouro'); P(es((x,.115,.047),(.062,.084,.047)),'ball'+l,'ouroc')
""")+_S[j:]
    if not CA:   # leque de penas de ouro nas costas e a coroa que flutua
        _S=_troca(_S,"# cabeça\n","""for q in(-1,1):
    for k,(a_,l_,w_) in enumerate(((.28,.62,.075),(.52,.54,.07),(.78,.48,.066),(1.05,.42,.06),(1.33,.36,.055),(1.62,.3,.05))):
        p0=Vector((q*.09,-.17,1.44)); d_=Vector((q*math.sin(a_),-.12,math.cos(a_))); m_=p0+d_*l_*.6+Vector((q*.05,0,-.02)); e_=p0+d_*l_+Vector((-q*.03*(k<2),0,.0)); P(curva([p0,m_,e_],[w_*.7,w_,.004],'ouro' if k%2 else 'ouroc',S3),S3)
# cabeça
""")
        _S=_troca(_S,"for o in RS: bpy.ops.object.select_all","""c_(co((0,-.01,1.93),(0,-.01,2.02),.004,.034,4,False),'ouroc'); c_(co((0,-.01,2.02),(0,-.01,2.1),.034,.002,4,False),'ouroc'); c_(es((0,.02,2.02),(.02,.02,.03)),'gema'); [c_(co((q*.02,-.01,1.985),(q*.11,-.01,2.01),.02,.004,5),'ouroc') for q in(-1,1)]
for o in RS: bpy.ops.object.select_all""")
    # saia longa atrás, presa na cintura
    _S=_troca(_S,"rabo(sw,on); CPV.location=h;","rabo(sw,on); h=delta('pelvis')@Vector((0,-.07,1.02)); CPV.location=h;"); _S=_troca(_S,"CPV.scale=(.72,.98,.9)\n","CPV.scale=(1.0,1.0,.76)\n"); 
    if not CA: _S=_troca(_S,"for k in('verm','ouro')]","for k in('verm','verms')]")
    # espada
    if CA: _S=_troca(_S,"lam_(.064,.022,.1,.8,.97,('acoc','aco'));","""Q(chapa([(0,.1),(.075,.14),(.05,.24),(.085,.33),(.055,.45),(.075,.55),(.045,.68),(.055,.76),(0,.99),(-.055,.76),(-.045,.68),(-.075,.55),(-.055,.45),(-.085,.33),(-.05,.24),(-.075,.14)],0,'aco',.036),'aco'); Q(chapa([(.0,.16),(.022,.3),(.01,.42),(.026,.52),(.008,.64),(.0,.8),(-.012,.62),(-.024,.5),(-.008,.4),(-.02,.28)],0,'gema',.05),'gema'); [Q(co((q*.082,0,.33),(q*.05,0,.45),.012,.008,4),'acoc') for q in(-1,1)]; Q(co((0,0,.8),(0,0,.99),.03,.002,4,False),'acoc');""")
    else: _S=_troca(_S,"lam_(.064,.022,.1,.8,.97,('acoc','aco'));","lam_(.078,.024,.1,.82,.99,('acoc','aco')); Q(cx((0,0,.44),(.016,.056,.6),b=.003),'ouroc'); [Q(co((q*.03,0,.12),(q*(.2-.03*k),0,.13-.07*k),.035,.003,6),'ouro' if k%2 else 'ouroc') for q in(-1,1) for k in range(3)];")
    # escudo
    i=_S.index("FO=[(0,.34)"); j=_S.index("E_(co((-.09,-.05,0)",i)
    _S=_S[:i]+("""FO=[(0,.27),(.05,.31),(.09,.42),(.13,.32),(.24,.24),(.25,.02),(.2,-.18),(.1,-.38),(0,-.5),(-.1,-.38),(-.2,-.18),(-.25,.02),(-.24,.24),(-.13,.32),(-.09,.42),(-.05,.31)]
E_(chapa(FO,0,'ouro',.045,1.1),'ouro'); E_(chapa([(x*.84,(z+.04)*.86-.04 if z<.3 else .22) for x,z in FO],.022,'verms',.03,1.1),'verms')
for p_ in FENIX: E_(chapa([(x*1.2,z*1.1-.05) for x,z in p_],.046,'rubro',.02,.9),'rubro')
E_(co((0,.03,.2),(0,.065,.2),.075,.0,4,False),'ouro'); E_(co((0,.05,.2),(0,.085,.2),.05,.0,4,False),'gema')
""" if CA else """FO=[(0,.42),(.1,.34),(.19,.2),(.225,.02),(.19,-.18),(.1,-.38),(0,-.54),(-.1,-.38),(-.19,-.18),(-.225,.02),(-.19,.2),(-.1,.34)]
E_(chapa(FO,0,'ouro',.045,1.1),'ouro'); E_(chapa(FO,.022,'verm',.03,1.1,.8),'verm')
for q in(-1,1):
    for k,(z0,z1,x1) in enumerate(((.02,.24,.2),(-.02,.13,.225),(-.06,.02,.225),(-.1,-.1,.2))): E_(co((q*.03,.05,z0),(q*x1,.02,z1),.045,.006,6),'ouroc' if k%2==0 else 'ouro')
E_(co((0,.05,.05),(0,.05,.25),.04,.03,8),'ouroc'); E_(es((.0,.055,.26),(.045,.03,.035)),'ouroc'); E_(co((.02,.055,.26),(.09,.05,.25),.022,.003,6),'ouroc'); E_(co((0,.04,.02),(0,.085,.02),.09,.0,4,False),'ouroc'); o=E_(co((0,.05,-.02),(0,.105,-.02),.075,.0,6,False),'gema'); [E_(co((q*.0,.05,-.2),(q*.14,.03,-.12),.022,.02,5),'ouroc') for q in(-1,1)]
""")+_S[j:]
    _S=_troca(_S,"CP.hide_render=not EL\n","CP.hide_render=False\n_cq=capa\ndef capa(sw,on): _cq(sw*.5,on)   # é saia, não capa: levanta menos\n")
