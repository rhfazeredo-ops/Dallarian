"""Humanoides: python3 bando.py mob|npc id... [t]. mob -> 11 colunas (correr 6, atacar 4, caído 1), célula 108, pé (54,72); com g: chefe, célula 176. npc -> formato dos moradores (84, 12 colunas)."""
import sys
MODO=sys.argv[1]; ARGS=sys.argv[2:]; sys.argv=['x']; exec(open('gente.py').read().split("if __name__=='__main__':")[0].replace("PV=0","PV=0"))
_monta=monta
def el(a,b,r0,r1,n=8): return co(a,b,r0,r1,n)
def arma(k,l='_r',s=1):
    X=s*.78; y=-.05; z=1.44; Hd='hand'+l
    if k=='espada': P(co((X,y-.1,z),(X,y+.1,z),.022,.022,8),Hd,'couro'); P(cx((X,y+.12,z),(.2,.04,.05)),Hd,'luz'); P(cx((X,y+.5,z),(.085,.72,.028)),Hd,'aco'); P(el((X,y+.86,z),(X,y+.98,z),.045,.004,4),Hd,'aco')
    if k=='adaga': P(co((X,y-.07,z),(X,y+.07,z),.022,.022,8),Hd,'couro'); P(cx((X,y+.08,z),(.12,.03,.04)),Hd,'luz'); P(el((X,y+.08,z),(X,y+.42,z),.04,.004,5),Hd,'aco')
    if k in('machado','maca','picareta','martelo'):
        P(co((X,y-.2,z),(X,y+.62,z),.026,.026,8),Hd,'couro')
        if k=='machado': [P(cx((X+q*.13,y+.52,z),(.18,.26,.03),(0,0,0),.02),Hd,'aco') for q in(-1,1)]
        if k=='maca': P(es((X,y+.66,z),(.13,.16,.13)),Hd,'aco'); [P(el((X+math.cos(a)*.1,y+.66,z+math.sin(a)*.1),(X+math.cos(a)*.22,y+.66,z+math.sin(a)*.22),.035,.004,5),Hd,'luz') for a in(0,1.57,3.14,4.71)]
        if k=='picareta': P(el((X,y+.58,z),(X+.32,y+.44,z),.045,.006,6),Hd,'aco'); P(el((X,y+.58,z),(X-.32,y+.44,z),.045,.006,6),Hd,'aco')
        if k=='martelo': P(cx((X,y+.6,z),(.36,.2,.2),(0,0,0),.03),Hd,'aco')
    if k=='lanca' and MODO=='npc': P(co((s*1.4,y+.08,z),(-s*.02,y+.08,z),.02,.02,8),Hd,'couro'); P(el((-s*.0,y+.08,z),(-s*.24,y+.08,z),.055,.004,5),Hd,'aco'); P(cx((s*.0,y+.08,z),(.04,.14,.04)),Hd,'luz')
    elif k=='lanca': P(co((X,y-.7,z),(X,y+.85,z),.022,.022,8),Hd,'couro'); P(el((X,y+.85,z),(X,y+1.12,z),.055,.004,5),Hd,'aco'); P(cx((X,y+.84,z),(.14,.04,.04)),Hd,'luz')
    if k=='cajado': P(co((s*1.32,y+.08,z),(s*.2,y+.08,z),.024,.024,8),Hd,'couro'); P(es((s*.14,y+.08,z),(.075,.075,.075)),Hd,'luz')
    if MODO=='mob': arma2_(k,X,y,z,Hd)
    if k=='arco':
        pts=[(X+.02,y-.0,z-.0)]; q=[(X-.52,y-.12,z),(X-.3,y+.1,z),(X,y+.14,z),(X+.3,y+.1,z),(X+.52,y-.12,z)]; [P(co(a,b,.024,.024,7),Hd,'couro') for a,b in zip(q,q[1:])]; P(co(q[0],q[-1],.007,.007,5),Hd,'luz')
    if k=='tocha': P(co((X,y-.1,z),(X,y+.4,z),.025,.035,8),Hd,'couro'); P(el((X,y+.38,z),(X,y+.62,z),.075,.01,7),Hd,'luz')
    if k=='escudo': P(es((X-.02,y+.06,z+.07),(.24,.24,.05)),Hd,'sob'); P(es((X-.02,y+.06,z+.115),(.08,.08,.04)),Hd,'luz')
def arma2_(k,X,y,z,Hd):   # detalhes que faltavam nas armas
    if k=='espada': P(cx((X,y+.44,z+.016),(.022,.6,.012)),Hd,'couro'); P(es((X,y-.13,z),(.036,.036,.036)),Hd,'luz'); [P(el((X+q*.1,y+.12,z),(X+q*.15,y+.19,z),.026,.006,5),Hd,'luz') for q in(-1,1)]
    if k=='machado': [P(el((X+q*.2,y+.52,z-.0),(X+q*.3,y+.52,z),.17,.13,4),Hd,'aco') for q in(-1,1)]; P(el((X,y+.6,z),(X,y+.78,z),.04,.004,5),Hd,'aco'); [P(to((X,y+v,z),.03,.012,(1,1,1),(math.pi/2,0,0)),Hd,'sob') for v in(-.1,.0,.1)]
    if k=='maca': [P(to((X,y+.5+v,z),.05,.018,(1,1,1),(math.pi/2,0,0)),Hd,'luz') for v in(0,)]; P(el((X,y+.76,z),(X,y+.92,z),.04,.004,5),Hd,'luz')
    if k=='adaga': P(es((X,y-.09,z),(.03,.03,.03)),Hd,'luz')
    if k=='lanca': [P(el((X,y+.8,z),(X+q*.11,y+.92,z),.03,.004,5),Hd,'aco') for q in(-1,1)]; [P(el((X,y+.78,z),(X+q*.05,y+.6,z-.03),.03,.008,5),Hd,'capa') for q in(-1,1)]
    if k=='cajado': [P(el((.14+.02,y+.08,z),(.14-.1,y+.08+q*.12,z),.022,.006,6),Hd,'couro') for q in(-1,1)]; P(to((.2,y+.08,z),.06,.018,(1,1,1),(0,math.pi/2,0)),Hd,'couro')
    if k=='escudo': P(to((X-.02,y+.06,z+.075),.23,.024,(1,1,1)),Hd,'aco'); [P(es((X-.02+math.cos(a)*.17,y+.06+math.sin(a)*.17,z+.115),(.022,.022,.018)),Hd,'luz') for a in(.78,2.36,3.93,5.5)]
def trato(n,g,w,h,z):   # equipamento novo por monstro: silhueta própria, camadas e detalhes (só monstros)
    cz=lambda p,d,m,b,r=(0,0,0),c=.012: P(cx(p,d,r,c),b,m); co_=lambda a,b,r0,r1,m,o,k=7: P(el(a,b,r0,r1,k),o,m)
    L_=((-1,'_l'),(1,'_r'))
    def alca(m='couro',s=1): P(to((0,0,1.27),.225*w,.024,(.84,.66,1),(0,.72*s,0)),'spine_03',m); cz((0,.165*w,1.28),(.055,.03,.055),'luz','spine_03')
    def bolsas(): [cz((s*.17*w,.07,.96),(.09,.09,.11),'couro','pelvis') for s in(-1,1)]; cz((.17*w,.115,.985),(.05,.02,.03),'luz','pelvis')
    def abas(m,k=6,l=.3,b='pelvis',r=.17):   # saiote de tiras
        for i in range(k): a=i*math.tau/k+.3; co_((math.sin(a)*r*w,math.cos(a)*r*.8*w,.98),(math.sin(a)*(r+.05)*w,math.cos(a)*(r+.05)*.9*w,.98-l),.062,.03,m,b,4)
    def ombro(m='aco',esp=0,cam=2,e=1):
        for s,l in L_:
            for i in range(cam): P(es((s*(.225+.045*i)*w,-.05,1.52-.055*i),(.12*w*e,.115*w*e,.07*e)),'clavicle'+l,m if i%2==0 else 'couro')
            if esp: [co_((s*(.24+.05*i)*w,-.05,1.55-.03*i),(s*(.3+.1*i)*w,-.06,1.72-.09*i),.034,.004,'dente',('clavicle'+l),6) for i in range(esp)]
    def bracal(m='couro',f='luz'): [(P(co((s*.52,-.07,1.44),(s*.69,-.07,1.44),.078*w,.066*w,10),'lowerarm'+l,m),P(to((s*.54,-.07,1.44),.074*w,.014,(1,1,1),(0,math.pi/2,0)),'lowerarm'+l,f)) for s,l in L_]
    def joelho(m='aco'): [(P(es((s*.09,.055,.53),(.066,.05,.078)),'calf'+l,m),P(co((s*.09,-.0,.46),(s*.09,-.02,.16),.084,.068,8),'calf'+l,m)) for s,l in L_]
    def tufos(m,lst): [co_(a,b,r,.004,m,o,5) for a,b,r,o in lst]
    if n=='bandido': alca(); bolsas(); bracal(); abas('roupa',7,.24); P(to((0,-.0,1.5),.125,.05,(1.3,1.12,.8)),'spine_03','sob'); co_((0,-.13,1.5),(-.12,-.24,1.2),.06,.02,'sob','spine_03',5); co_((-.2*w,-.1,1.0),(-.24*w,-.2,.72),.03,.018,'couro','pelvis')
    if n=='bandida': alca('couro',-1); bolsas(); bracal('sob'); abas('sob',6,.3); h(to((0,.0,z(1.795)),.128,.02,(1,1.03,1),(.1,0,0)),'sob'); [h(el((0,-.12,z(1.79)),(q*.07,-.27,z(1.7)),.03,.012,5),'sob') for q in(-1,1)]; ombro('couro',0,1,.85)
    if n=='bruto': ombro('couro',2,2,.92); bracal('couro','aco'); abas('couro',7,.26); P(to((0,0,1.0),.19*w,.045,(1.05,.86,1)),'pelvis','couro'); P(es((0,.165*w,1.0),(.075,.04,.075)),'pelvis','luz'); [P(to((0,.0,1.3),.235*w,.026,(.8,.64,1),(0,q*.72,0)),'spine_03','couro') for q in(-1,1)]; [h(el((q*.05,-.02,z(1.83)),(q*.02,-.05,z(1.95)),.035,.006,5),'cab') for q in(-1,0,1)]
    if n=='arqueiro': alca('couro'); bolsas(); bracal(); abas('roupa',7,.26); P(co((-.05,-.2,1.05),(.12,-.2,1.52),.06,.07,9),'spine_03','couro'); [co_((.12+q*.03,-.2+abs(q)*.02,1.5),(.16+q*.035,-.21,1.68),.011,.011,'couro','spine_03',4) or co_((.15+q*.035,-.21,1.63),(.17+q*.035,-.21,1.72),.03,.012,'sob','spine_03',4) for q in(-1,0,1)]; h(el((.1,-.02,z(1.84)),(.2,-.16,z(2.02)),.028,.004,4),'sob')
    if n=='espantalho':
        for s,l in L_: tufos('cab',[((s*.68,-.07+math.sin(a)*.04,1.44+math.cos(a)*.04),(s*.86,-.07+math.sin(a)*.12,1.44+math.cos(a)*.12),.028,'lowerarm'+l) for a in[k*1.05 for k in range(6)]]+[((s*.09+math.sin(a)*.05,-.02+math.cos(a)*.05,.2),(s*.09+math.sin(a)*.13,-.02+math.cos(a)*.13,.07),.028,'calf'+l) for a in[k*1.05 for k in range(6)]])
        tufos('cab',[((math.sin(a)*.09,math.cos(a)*.09,1.5),(math.sin(a)*.2,math.cos(a)*.18,1.4),.035,'spine_03') for a in[k*.785 for k in range(8)]]); cz((.09,.14*w,1.2),(.1,.03,.1),'sob','spine_02',(0,.2,0)); cz((-.08,.135*w,1.36),(.08,.03,.09),'calca','spine_03',(0,-.3,0)); abas('roupa',8,.28); [h(cx((q*.03,.155,z(1.64)),(.014,.02,.04)),'preto') for q in(-1.5,-.5,.5,1.5)]; h(cx((0,.152,z(1.64)),(.13,.02,.012)),'preto'); h(es((.02,-.03,z(1.91)),(.1,.09,.045)),'palha'); [h(el((q*.1,-.06,z(1.84)),(q*.2,-.12,z(1.93)),.02,.004,4),'cab') for q in(-1,1)]
    if n in('cavaleiro','capitao'):
        ombro('aco',0,3,1.12); bracal('aco'); joelho('aco'); abas('aco' if n=='cavaleiro' else 'sob',7,.22); P(es((0,.05,1.34),(.19*w,.125*w,.15)),'spine_03','aco'); cz((0,.165*w,1.34),(.05,.03,.17),'luz','spine_03'); cz((0,.17*w,1.37),(.14,.03,.045),'luz','spine_03'); cz((0,.19*w,.78),(.17,.025,.4),'roupa','pelvis',(.06,0,0)); cz((0,.205*w,.6),(.17,.02,.04),'luz','pelvis')
        if n=='cavaleiro': [h(el((q*.12,.0,z(1.78)),(q*.24,-.03,z(1.86)),.05,.03,7),'aco') or h(el((q*.24,-.03,z(1.86)),(q*.27,.02,z(2.02)),.03,.004,7),'aco') for q in(-1,1)]; h(cx((0,.145,z(1.76)),(.03,.03,.16)),'luz'); [h(cx((q*.045,.158,z(1.705)),(.04,.02,.02),(0,0,0),.003),'luz') for q in(-1,1)]; [co_((0,-.06-.05*k,z(1.9)-.02*k),(0,-.14-.07*k,z(2.03)-.07*k),.045,.008,'roupa','Head',5) for k in range(4)]
        else: [co_((0,.02-.05*k,z(1.9)),(0,-.02-.09*k,z(2.06)-.04*k),.05,.01,'capa','Head',5) for k in range(5)]; [P(es((s*.17*w,.09,1.46),(.04,.03,.04)),'spine_03','luz') for s in(-1,1)]; alca('luz')
    if n in('cultista','feiticeiro'):
        P(co((0,-.02,1.38),(0,-.02,1.53),.27*w,.13,14),'spine_03','roupa'); P(to((0,-.02,1.385),.265*w,.02,(1,.92,1)),'spine_03','sob'); P(to((0,0,1.02),.175*w,.026,(1.05,.84,1)),'pelvis','sob'); cz((0,.27*w,.55),(.13,.025,.82),'sob','pelvis',(.27,0,0)); [h(el((q*.13,.05,z(1.78)),(q*.08,.13,z(1.88)),.02,.02,6),'sob') or h(el((q*.13,.05,z(1.78)),(q*.12,.08,z(1.6)),.02,.018,6),'sob') for q in(-1,1)]; h(el((-.08,.13,z(1.88)),(.08,.13,z(1.88)),.02,.02,6),'sob')
        [(P(co((s*.5,-.07,1.44),(s*.7,-.09,1.42),.075*w,.13*w,10),'lowerarm'+l,'roupa'),P(to((s*.7,-.09,1.42),.125*w,.016,(1,1,1),(0,math.pi/2,0)),'lowerarm'+l,'sob')) for s,l in L_]; P(es((0,.17,1.33),(.04,.03,.05)),'spine_03','luz'); [co_((q*.13,.06,1.5),(0,.165,1.36),.012,.012,'luz','spine_03',5) for q in(-1,1)]
        if n=='feiticeiro': [h(el((s*.1,.0,z(1.84)),(s*.24,-.03,z(1.95)),.036,.026,7),'dente') or h(el((s*.24,-.03,z(1.95)),(s*.27,.04,z(2.24)),.026,.003,7),'dente') for s in(-1,1)]; [P(es((s*.24*w,-.02,1.5),(.07,.07,.05)),'clavicle'+l,'sob') for s,l in L_]; cz((-.2*w,.06,.93),(.12,.07,.15),'couro','pelvis')
        else: [cz((s*.17*w,.13,.9),(.02,.02,.22),'luz','pelvis') for s in(-1,1)]
    if n=='esqueleto':
        for k in range(4): [co_((q*.02,.115*w,1.42-k*.07),(q*(.165-.012*k)*w,.02,1.4-k*.07),.02,.016,'pele','spine_03' if k<3 else 'spine_02',6) for q in(-1,1)]
        cz((0,.125*w,1.33),(.035,.03,.24),'pele','spine_03'); h(cx((0,.09,z(1.585)),(.13,.1,.045)),'pele'); [h(cx((q*.022,.146,z(1.612)),(.014,.018,.03),(0,0,0),.002),'dente') for q in(-2,-1,0,1,2)]; h(co((0,.13,z(1.665)),(0,.158,z(1.65)),.02,.012,4),'preto')
        [P(es((s*.24*w,-.05,1.5),(.13,.12,.09)),'clavicle'+l,'roupa' if s<0 else 'aco') for s,l in L_]; co_((-.2,-.05,1.55),(-.28,-.06,1.74),.035,.004,'aco','clavicle_l',6); h(es((0,-.01,z(1.8)),(.128,.135,.09)),'aco'); h(to((0,.0,z(1.775)),.13,.018,(1,1.05,1)),'luz'); h(cx((0,.13,z(1.75)),(.03,.03,.11)),'aco')
        abas('sob',7,.34); [P(es((s*.09,.03,.53),(.06,.055,.06)),'calf'+l,'pele') for s,l in L_]; alca('couro')
    if n=='mumia':
        [co_((s*.68,-.07,1.46),(s*.62,-.1,1.16),.035,.012,'sob','lowerarm'+l,4) for s,l in L_]; co_((.1,-.13,1.12),(.15,-.2,.82),.05,.02,'sob','pelvis',4); co_((-.05,-.1,z(1.6)),(-.09,-.14,z(1.44)),.03,.014,'sob','Head',4); P(to((0,-.0,1.44),.17,.03,(1.25,1.02,1)),'spine_03','couro'); P(to((0,0,1.0),.18*w,.032,(1.05,.84,1)),'pelvis','luz'); P(es((0,.155*w,1.0),(.05,.03,.05)),'pelvis','olho'); cz((0,.17*w,.76),(.13,.025,.42),'sob','pelvis',(.05,0,0)); [P(to((s*.09,-.0,.2+.13*k),.074+.006*k,.013,(1,1,1),(.25*(-1)**k,0,0)),'calf'+l,'sob') for s,l in L_ for k in range(3)]
    if n=='kobold':
        ombro('couro',0,1,.9); alca(); bolsas(); abas('roupa',6,.22); [h(el((0,-.09-.03*k,z(1.86)-.07*k),(0,-.2-.02*k,z(1.93)-.08*k),.034,.004,4),'cab') for k in range(4)]; [h(el((q*.045,.24,z(1.625)),(q*.05,.25,z(1.575)),.014,.003,5),'dente') for q in(-1,1)]; h(cx((0,.13,z(1.585)),(.11,.2,.035)),'pele'); P(co((0,-.12,.95),(0,-.34,.62),.06,.045),'pelvis','pele'); co_((0,-.34,.62),(0,-.52,.52),.045,.006,'pele','pelvis'); [h(es((q*.055,.12,z(1.73)),(.034,.03,.038)),'luz') for q in(-1,1)]; h(to((0,.02,z(1.815)),.115,.022,(1,1.05,1)),'couro'); bracal()
    if n=='draconato':
        joelho('aco'); bracal('aco'); abas('sob',7,.28); [h(el((0,-.1-.02*k,z(1.86)-.09*k),(0,-.24,z(1.94)-.1*k),.04,.004,4),'cab') for k in range(4)]; [h(el((q*.045,.24,z(1.625)),(q*.05,.25,z(1.565)),.016,.003,5),'dente') for q in(-1,1)]; [h(el((q*.1,.03,z(1.66)),(q*.2,-.05,z(1.63)),.03,.004,5),'cab') for q in(-1,1)]; P(es((0,.05,1.32),(.17*w,.12*w,.17)),'spine_03','sob'); [cz((0,.165*w,1.2+.07*k),(.2-.02*k,.03,.02),'cab','spine_03' if k>1 else 'spine_02') for k in range(4)]; P(co((0,-.12,.95),(0,-.42,.5),.1,.07),'pelvis','pele'); co_((0,-.42,.5),(0,-.78,.32),.07,.008,'pele','pelvis',8); [co_((0,-.2-.12*k,.88-.12*k),(0,-.32-.12*k,.96-.12*k),.03,.004,'cab','pelvis',4) for k in range(4)]; [co_((s*.24*w,-.06,1.55),(s*.34*w,-.1,1.74),.04,.004,'dente','clavicle'+l,6) for s,l in L_]
    if n=='lobisomem':
        tufos('cab',[((math.sin(a)*.12,math.cos(a)*.1-.02,z(1.68)),(math.sin(a)*.27,math.cos(a)*.22-.06,z(1.52)),.07,'Head') for a in[.9,1.5,2.1,2.7,3.3,3.9,4.5,5.1]]+[((q*.05,-.09,z(1.81)-.03*abs(q)),(q*.09,-.28,z(1.82)-.04*abs(q)),.07,'Head') for q in(-1,0,1)]+[((math.sin(a)*.16*w,math.cos(a)*.12*w,1.5),(math.sin(a)*.27*w,math.cos(a)*.22*w,1.33),.075,'spine_03') for a in[k*.7 for k in range(9)]]); P(es((0,.1,1.3),(.13*w,.07,.17)),'spine_03','sob'); [tufos('cab',[((s*.62,-.07,1.44+.04*q),(s*.5,-.1,1.44+.15*q),.05,'lowerarm'+l) for q in(-1,1)]+[((s*.09,-.04,.46),(s*.11,-.17,.34),.055,'calf'+l)]) for s,l in L_]
        [[P(el((s*.79,-.07+q*.035,1.42),(s*.92,-.07+q*.055,1.4),.018,.003,5),'hand'+l,'dente') for q in(-1,0,1)] for s,l in L_]; [h(el((q*.045,.245,z(1.625)),(q*.05,.255,z(1.555)),.018,.003,5),'dente') for q in(-1,1)]; h(cx((0,.13,z(1.585)),(.11,.2,.035)),'pele'); P(co((0,-.12,.95),(0,-.36,.78),.05,.09),'pelvis','cab'); co_((0,-.36,.78),(0,-.6,.6),.09,.006,'cab','pelvis',8); abas('calca',7,.22); P(to((0,0,1.0),.18*w,.03,(1.05,.85,1)),'pelvis','couro')
    if n in('rei','rainha'):
        P(co((0,-.02,1.37),(0,-.02,1.53),.27*w,.14,14),'spine_03','sob' if n=='rei' else 'capa'); P(to((0,0,1.02),.175*w,.03,(1.05,.84,1)),'pelvis','luz'); cz((0,.27*w,.55),(.14,.025,.84),'sob','pelvis',(.27,0,0)); [cz((0,(.21+.075*k)*w,.8-.22*k),(.07,.03,.07),'luz','pelvis',(.27,.78,0)) for k in range(3)]; [h(el((math.sin(a)*.135,math.cos(a)*.135-.01,z(1.86)),(math.sin(a)*.17,math.cos(a)*.17-.01,z(2.06)),.026,.004,4),'luz') for a in[k*math.tau/6+.52 for k in range(6)]]; h(es((0,.13,z(1.85)),(.03,.03,.036)),'olho')
        if n=='rei': [P(es((s*(.25+.04*k)*w,-.05,1.54-.05*k),(.13,.12,.07)),'clavicle'+l,'luz' if k else 'aco') for s,l in L_ for k in(1,0)]; bracal('aco')
        else: [co_((math.sin(a)*.14,-.08+math.cos(a)*.05,1.47),(math.sin(a)*.36,-.2,1.62+.16*abs(math.cos(a*.5))),.05,.006,'sob','spine_03',5) for a in(-1.7,-1.25,1.25,1.7)]; [(P(co((s*.5,-.07,1.44),(s*.7,-.09,1.42),.07,.13,10),'lowerarm'+l,'roupa'),P(to((s*.7,-.09,1.42),.125,.016,(1,1,1),(0,math.pi/2,0)),'lowerarm'+l,'luz')) for s,l in L_]
def monta(n):
    novos,g=_monta(n); antes=set(bpy.data.objects); H='Head'; q=1.14; z=lambda v:1.6+(v-1.6)*q+.04; h=lambda o,m:P(o,H,m); w=(.86 if g['f'] else 1.0)*g['forte']
    if g.get('orelha'): [h(el((s*.11,-.01,z(1.7)),(s*(.11+.17*g['orelha']),-.07,z(1.70+.085*g['orelha'])),.036,.004,6),'pele') for s in(-1,1)]
    if g.get('presas'): [h(el((s*.045,.15,z(1.625)),(s*.052,.165,z(1.675)),.017,.004,5),'dente') for s in(-1,1)]; h(cx((0,.12,z(1.61)),(.15,.08,.05)),'pele')
    if g.get('mascara'): h(cx((0,.1,z(1.645)),(.2,.12,.085),(0,0,0),.03),'sob')
    if g.get('sombra'): h(es((0,.055,z(1.7)),(.105,.1,.115)),'preto'); [h(cx((s*.045,.158,z(1.71)),(.05,.02,.024),(0,0,0),.004),'olho') for s in(-1,1)]
    if g.get('chifres'): [h(el((s*.08,.02,z(1.82)),(s*.17,-.02,z(1.98)),.034,.018,7),'dente') or h(el((s*.17,-.02,z(1.98)),(s*.15,.06,z(2.09)),.018,.003,7),'dente') for s in(-1,1)]
    if g.get('coroa'): h(to((0,-.01,z(1.83)),.13,.022),'luz'); [h(el((math.sin(a)*.13,math.cos(a)*.13-.01,z(1.84)),(math.sin(a)*.14,math.cos(a)*.14-.01,z(1.95)),.03,.004,4),'luz') for a in[k*math.tau/6 for k in range(6)]]
    if g.get('focinho'): h(co((0,.08,z(1.67)),(0,.27,z(1.64)),.085,.055,10),'pele'); h(es((0,.275,z(1.655)),(.03,.02,.02)),'preto')
    if g.get('orelhona'): [h(el((s*.09,-.01,z(1.74)),(s*.27,-.04,z(1.86)),.07,.01,6),'pele') for s in(-1,1)]
    if g.get('vela'): h(cx((0,.05,z(1.9)),(.06,.06,.1)),'dente'); h(el((0,.05,z(1.95)),(0,.05,z(2.06)),.03,.004,6),'luz')
    if g.get('ombreira'): [P(es((s*.23*w,-.06,1.5),(.13*w,.12*w,.1)),'clavicle'+l,'aco') for s,l in((-1,'_l'),(1,'_r'))]
    if g.get('elmo'): h(es((0,-.01,z(1.76)),(.142,.148,.135)),'aco'); h(cx((0,.13,z(1.7)),(.21,.05,.035)),'preto'); g['elmo']==2 and [h(el((s*.12,0,z(1.8)),(s*.27,.02,z(1.95)),.045,.005,7),'dente') for s in(-1,1)]
    mu=g.get('musculo')
    if mu:   # corpo de orc: pele à mostra, peitoral, barriga marcada, ombros e braços grandes
        nu=('upperarm','lowerarm','clavicle')+(('spine_01','spine_02','spine_03') if mu==1 else ('spine_01','spine_02') if mu==2 else ())
        for o in novos:
            if o.parent_bone.startswith(nu) and o.data.materials and o.data.materials[0] in(M['roupa'],M['sob']): o.data.materials[0]=M['pele']
        for s,l in((-1,'_l'),(1,'_r')):
            if mu==1: P(es((s*.088*w,.1,1.37),(.105*w,.075,.085),(0,0,s*.25)),'spine_03','pele')
            mu!=3 and P(es((s*.23*w,-.05,1.47),(.115*w,.11*w,.105)),'clavicle'+l,'pele'); P(es((s*.1*w,-.05,1.53),(.13*w,.09,.07)),'spine_03','pele')
            P(es((s*.36,-.03,1.45),(.12,.088*w,.082*w)),'upperarm'+l,'pele'); P(es((s*.34,-.11,1.43),(.1,.06*w,.07*w)),'upperarm'+l,'pele'); P(es((s*.56,-.07,1.44),(.12,.082*w,.078*w)),'lowerarm'+l,'pele'); P(to((s*.69,-.07,1.44),.07*w,.024,(1,1,1),(0,math.pi/2,0)),'lowerarm'+l,'couro')
            mu!=3 and [P(es((s*.045*w,.115*w+.012*(k==1),1.12+k*.075),(.046*w,.032,.036)),'spine_01' if k<1 else 'spine_02','pele') for k in range(3)]
        if mu==1: P(to((0,.0,1.28),.235*w,.026,(.78,.66,1),(0,.72,0)),'spine_03','roupa')
        P(cx((0,.17*w,.8),(.2,.03,.34),(.06,0,0),.02),'pelvis','roupa'); P(cx((0,-.15*w,.8),(.22,.03,.36),(-.06,0,0),.02),'pelvis','roupa')
    if g.get('faixas'):
        for k in range(5): P(to((0,0,1.02+k*.1),.165*w,.02,(1.05,.82,1),(.15*(-1)**k,0,0)),'spine_02','sob')
        [h(to((0,.01,z(1.64+k*.07)),.118,.014,(1,1.05,1),(.2*(-1)**k,.1,0)),'sob') for k in range(3)]
        for s,l in((-1,'_l'),(1,'_r')): [P(to((s*x_,-.07,1.44),.066*w,.013,(1,1,1),(0,math.pi/2+.25,0)),b+l,'sob') for x_,b in((.3,'upperarm'),(.42,'upperarm'),(.55,'lowerarm'),(.65,'lowerarm'))]
    if g.get('osso'):
        for k in range(4): P(to((0,.0,1.14+k*.085),.15*w+.01*k,.016,(1.0,.8,1)),'spine_02' if k<2 else 'spine_03','pele')
        [h(cx((s*.046,.135,z(1.705)),(.06,.035,.07),(0,0,0),.012),'preto') for s in(-1,1)]; [h(cx((s*.046,.155,z(1.705)),(.026,.02,.03),(0,0,0),.004),'olho') for s in(-1,1)]; h(cx((0,.14,z(1.618)),(.1,.03,.03)),'preto')
    if g.get('manto'):   # túnica longa aberta por cima da calça
        P(co((0,-.02,.3),(0,0,1.0),.3*w,.18*w,18),'pelvis','roupa'); P(to((0,-.02,.32),.29*w,.022,(1,1,1)),'pelvis','sob')
    if g.get('arma'): [arma(k) for k in([g['arma']] if isinstance(g['arma'],str) else g['arma'][:1])]
    if g.get('arma2'): arma(g['arma2'],'_l',-1)
    if g.get('asas'): 
        for s in(-1,1):   # asa de couro: braço, dedos e borda recortada
            V=[(s*.08,-.15,1.42),(s*.42,-.3,1.72),(s*.62,-.33,1.66),(s*1.0,-.34,1.38),(s*.8,-.31,1.3),(s*.82,-.32,1.02),(s*.6,-.29,1.12),(s*.5,-.28,.88),(s*.36,-.24,1.06),(s*.12,-.17,1.02)]; me=bpy.data.meshes.new('a'); me.from_pydata(V,[],[(0,1,8,9),(1,7,8),(1,6,7),(1,2,6),(2,5,6),(2,4,5),(2,3,4)]); ob=bpy.data.objects.new('a',me); sc.collection.objects.link(ob); P(ob,'spine_03','capa')
            for i,j,r0,r1 in((0,1,.036,.03),(1,2,.03,.024),(2,3,.02,.005),(2,5,.018,.005),(1,7,.018,.005)): P(co(V[i],V[j],r0,r1,7),'spine_03','cab')
            P(co(V[1],(V[1][0],V[1][1]-.02,1.86),.022,.004,5),'spine_03','dente')
    if MODO=='mob': trato(n,g,w,h,z)
    return novos+[o for o in bpy.data.objects if o not in antes],g
_g0=globals()['monta']
# materiais extras
src2=open('gente.py').read(); exec(src2[src2.index('def monta(n):'):src2.index("exec(src[src.index(\"rig.data.pose_position='POSE'\")")].replace('def monta(n):','def _monta(n):').replace("NM=['pele'","NM=['dente','preto','pele'").replace("C=dict(olho=","C=dict(dente=(248,238,214),preto=(30,22,34),olho="))
RUBRO=(186,58,44)   # regra do dono: orcs sempre vermelhos e musculosos
G_.update(
 # moradores
 taverneiro=dict(pele=(238,182,140),cab=(140,72,44),roupa=(236,226,204),sob=(120,72,48),avental=(120,72,48),calca=(90,76,70),bota=(70,50,44),barba='bigode',careca=1,forte=1.2,K=1.04),nobre=dict(pele=(246,200,164),cab=(120,84,58),roupa=(120,60,130),sob=(236,196,96),calca=(70,58,86),bota=(66,46,52),capa=(92,44,104),barba='cheia',K=1.04),
 mago=dict(pele=(238,190,152),cab=(224,224,234),roupa=(70,84,160),sob=(236,196,96),saia=1,barba='longa',capuz=1,arma='cajado',K=1.02),guarda=dict(pele=(232,180,140),cab=(84,56,44),roupa=(52,92,176),sob=(168,176,204),calca=(74,72,104),bota=(120,126,152),armadura=1,arma='lanca',barba='cheia',K=1.08),
 dama=dict(f=1,pele=(250,206,172),cab=(92,58,44),roupa=(176,70,96),sob=(244,222,190),saia=1,longo=1,K=1.0),marujo=dict(pele=(216,156,112),cab=(66,46,42),roupa=(236,236,240),sob=(64,104,170),calca=(56,66,104),bota=(70,50,46),barba='cheia',mascara=0,forte=1.08,K=1.04),
 elfo=dict(pele=(250,214,178),cab=(246,220,140),roupa=(196,70,56),sob=(246,206,110),calca=(120,60,54),bota=(96,56,44),orelha=1.2,longo=1,manto=1,K=1.08),elfa=dict(f=1,pele=(252,216,184),cab=(248,226,150),roupa=(204,74,60),sob=(248,212,120),saia=1,longo=1,orelha=1.2,K=1.05),
 guardaelfo=dict(pele=(250,214,178),cab=(246,220,140),roupa=(196,70,56),sob=(236,196,110),calca=(120,60,54),bota=(150,110,70),armadura=1,longo=1,orelha=1.2,arma='lanca',capa=(176,50,46),K=1.1),
 orc=dict(pele=RUBRO,cab=(36,28,36),roupa=(104,72,50),sob=(226,196,150),calca=(92,66,54),bota=(66,48,44),olho=(255,214,90),presas=1,orelha=.7,forte=1.3,careca=1,coque=1,musculo=1,K=1.16),orca=dict(f=1,pele=(200,74,54),cab=(40,30,38),roupa=(104,72,50),sob=(226,196,150),calca=(92,66,54),bota=(66,48,44),olho=(255,214,90),presas=1,orelha=.7,longo=1,forte=1.26,musculo=2,K=1.1),
 guardaorc=dict(pele=RUBRO,cab=(36,28,36),roupa=(70,62,72),sob=(110,104,116),calca=(84,62,54),bota=(74,64,70),olho=(255,214,90),armadura=1,presas=1,orelha=.7,ombreira=1,forte=1.32,musculo=3,arma='machado',K=1.14),
 # inimigos
 bandido=dict(pele=(222,166,124),cab=(66,46,44),roupa=(120,58,52),sob=(66,52,60),calca=(84,70,70),bota=(62,46,44),capuz=1,mascara=1,arma='espada',K=1.04),bandida=dict(f=1,pele=(240,190,150),cab=(196,72,48),roupa=(96,60,72),sob=(206,150,84),calca=(70,58,70),bota=(62,46,50),longo=1,mascara=1,arma='adaga',arma2='adaga',K=1.02),
 bruto=dict(pele=(216,152,112),cab=(74,46,40),roupa=(140,92,60),sob=(96,64,50),calca=(82,72,84),bota=(66,48,44),careca=1,barba='cheia',forte=1.34,ombreira=1,arma='maca',K=1.16),arqueiro=dict(pele=(226,172,130),cab=(110,74,50),roupa=(94,104,62),sob=(120,84,56),calca=(88,72,60),bota=(70,50,44),capuz=1,arma='arco',K=1.03),
 capitao=dict(pele=(226,170,130),cab=(44,34,42),roupa=(140,36,44),sob=(190,196,214),calca=(66,58,78),bota=(56,44,52),armadura=1,ombreira=1,capa=(150,30,40),barba='bigode',arma='espada',forte=1.1,K=1.1),cavaleiro=dict(pele=(226,170,130),cab=(44,34,42),roupa=(140,40,46),sob=(120,124,148),calca=(86,88,112),bota=(110,114,138),aco=(150,156,182),armadura=1,elmo=1,ombreira=1,arma='espada',arma2='escudo',forte=1.14,K=1.1),
 cultista=dict(pele=(196,170,170),cab=(40,30,40),roupa=(74,44,92),sob=(196,60,72),saia=1,capuz=1,sombra=1,olho=(255,96,84),arma='adaga',K=1.04),feiticeiro=dict(pele=(196,170,170),cab=(40,30,40),roupa=(120,34,50),sob=(236,176,70),saia=1,capuz=1,sombra=1,olho=(255,206,84),luz=(255,150,70),arma='cajado',chifres=1,K=1.08),
 esqueleto=dict(pele=(226,220,196),cab=(226,220,196),roupa=(96,84,92),sob=(150,60,56),calca=(206,198,174),bota=(110,96,92),olho=(120,240,255),careca=1,osso=1,forte=.74,arma='espada',arma2='escudo',K=1.04),mumia=dict(pele=(206,188,146),cab=(206,188,146),roupa=(196,176,132),sob=(230,214,176),calca=(196,176,132),bota=(206,188,146),olho=(255,150,60),careca=1,faixas=1,K=1.06),
 kobold=dict(pele=(176,116,78),cab=(110,72,56),roupa=(104,84,72),sob=(150,60,52),calca=(92,72,62),bota=(140,92,64),focinho=1,orelhona=1,careca=1,vela=1,arma='picareta',forte=.92,K=.8),draconato=dict(pele=(150,62,58),cab=(92,34,42),roupa=(74,60,78),sob=(226,160,96),calca=(110,44,48),bota=(92,34,42),olho=(255,226,90),focinho=1,chifres=1,careca=1,asas=1,capa=(196,84,66),ombreira=1,forte=1.22,arma='lanca',K=1.12),
 lobisomem=dict(pele=(96,86,100),cab=(64,56,72),roupa=(96,86,100),sob=(150,138,146),calca=(88,64,58),bota=(74,66,80),olho=(255,206,74),focinho=1,orelhona=1,capuz=0,forte=1.32,K=1.18),espantalho=dict(pele=(222,196,136),cab=(214,170,84),roupa=(150,96,60),sob=(196,70,54),calca=(96,84,104),bota=(222,186,104),chapeu='palha',careca=1,arma='machado',K=1.1),
 rei=dict(pele=(210,206,200),cab=(230,230,238),roupa=(70,64,110),sob=(196,176,120),calca=(60,54,84),bota=(130,120,140),olho=(120,240,255),armadura=0,saia=1,ombreira=1,coroa=1,barba='longa',capa=(110,36,60),arma='espada',forte=1.12,K=1.12),rainha=dict(f=1,pele=(206,214,232),cab=(236,240,250),roupa=(70,110,176),sob=(196,226,244),saia=1,longo=1,coroa=1,capa=(56,76,140),olho=(120,240,255),arma='cajado',K=1.1))
ATQ=dict(espada='Sword_Attack',adaga='Sword_Regular_A',maca='TreeChopping_Loop',machado='TreeChopping_Loop',picareta='TreeChopping_Loop',martelo='TreeChopping_Loop',lanca='Sword_Attack',cajado='Sword_Attack',arco='Pistol_Shoot')
ARMA_C=(-35,-45)
def pose_mob(g,m,i):
    a=g.get('arma')
    if m=='para': base('Idle_Loop',i/4)
    a=g.get('arma'); an=ATQ.get(a,'Zombie_Scratch')
    if m=='corre': base('Zombie_Walk_Fwd_Loop' if g.get('faixas') else 'Jog_Fwd_Loop',i/6); firma(.6)
    if m=='bate':
        if a=='arco': base('Idle_Loop' if i==0 else an,(.1,.12,.3,.72)[i]); gira_osso(pb['spine_02'],'X',math.radians((0,-16,12,0)[i])); gira_osso(pb['spine_01'],'Z',math.radians((0,-22,10,0)[i]))
        else: base(an,(.62,.12,.36,.48)[i] if an=='TreeChopping_Loop' else (.12,.3,.5,.72)[i] if an!='Sword_Attack' else (.1,.24,.38,.6)[i])
    if m=='corre' and a in('machado','maca','picareta'): gira_osso(pb['upperarm_r'],'X',math.radians(ARMA_C[0])); gira_osso(pb['lowerarm_r'],'X',math.radians(ARMA_C[1]))
    if m=='morre': base('Death01',.98)
    if g.get('faixas') and m!='morre': gira_osso(pb['spine_02'],'X',math.radians(18)); gira_osso(pb['Head'],'X',math.radians(22))
    m!='morre' and gira_osso(pb['neck_01'],'X',math.radians(52 if g.get('faixas') else 16))
if __name__=='__main__' or 1:
    T='t' in ARGS; GG='g' in ARGS; ids=[a for a in ARGS if a in G_]; import json,os
    if MODO=='mob': PX=172 if not GG else 296
    PPx=PP; PX=108 if MODO=='npc' else PX; alvo=1.05
    camera(sc,PX/PPx,(0,0,alvo*(1.7 if GG else 1)),PX,ss=4 if not GG else 3,elev=40); idm=mat_id(); out=[]
    for n in ids:
        rig.data.pose_position='REST'; R0.scale=(1,1,1); R0.rotation_euler=(0,0,0); R0.location=(0,0,0); [setattr(b,'matrix_basis',Matrix()) for b in pb]; up(); novos,g=monta(n); rig.data.pose_position='POSE'; R0.scale=(1.2*g['K']*(1.7 if GG else 1),)*3; cels=[]
        FR=([('p',i) for i in range(4)]+[('a',i) for i in range(8)]) if MODO=='npc' else [('corre',i) for i in range(6)]+[('bate',i) for i in range(4)]+[('morre',0)]
        if 'm' in ARGS: FR=[('morre',0)]   # refaz só o quadro caído
        if T: FR=[FR[0],FR[5]]+([FR[7],FR[8],FR[10]] if MODO=='mob' else [])
        IDLE='idle' in ARGS; FR=[('para',i) for i in range(4)] if IDLE else FR
        DS=(1,6) if T else range(8); im={}
        for q in FR:
            quadro(*q) if MODO=='npc' else pose_mob(g,*q)
            for d in DS: R0.rotation_euler=(0,0,math.pi+math.radians(45*d)); R0.location=(Matrix.Rotation(math.pi+math.radians(45*d),3,'Z')@Vector((0,.2*(1.7 if GG else 1),0))) if q[0]=='morre' else (0,0,0); up(); im[d,q]=leve(sc,PX,CORES,(NMS_.index('olho'),NMS_.index('luz')) if 0 else tuple(i for i,k in enumerate(M) if k in('olho','luz')),ss=sc.render.resolution_x//PX,idm=idm,tmp=f'/tmp/b_{ids[0]}{GG}.png')
        W=Image.new('RGBA',(PX*len(FR),PX*len(DS))); [W.paste(Image.fromarray(im[d,q]),(i*PX,j*PX)) for i,q in enumerate(FR) for j,d in enumerate(DS)]
        nome=n+('_g' if GG else '')
        if 'm' in ARGS: V=Image.open(nome+'.png').convert('RGBA'); V.paste(W,(10*PX,0)); V.save(nome+'.png'); print('caido',nome); [bpy.data.objects.remove(o) for o in novos]; continue
        if T: out.append(W)
        elif IDLE: W.save(nome+'_i.png'); print('OK',nome+'_i',flush=True)
        else:
            W.save(nome+'.png'); J=json.load(open('cores2.json')) if os.path.exists('cores2.json') else {}; J[n]={k:list(c) for k,c in zip(M,CORES)}; J.setdefault('_cel',{})[nome]=[PX,len(FR),round(PX/2+alvo*(1.7 if GG else 1)*PPx*math.cos(math.radians(40)))]; json.dump(J,open('cores2.json','w')); print('OK',nome,flush=True)
        for o in novos: bpy.data.objects.remove(o)
    if T:
        nc=3 if MODO=='mob' else 6; w,h=out[0].size; V=Image.new('RGBA',(w*nc,h*((len(out)+nc-1)//nc)),(96,130,72,255)); [V.alpha_composite(o,(k%nc*w,k//nc*h)) for k,o in enumerate(out)]; V.save(f'/tmp/bando_{MODO}.png')
    print('FIM')
