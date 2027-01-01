"""Murgash, o orc bruxo: velho de barba branca, capuz, cajado na mao esquerda e chama na palma direita. python3 heroi.py murgash [skins]
 bru0 inicial, bru cristais, brun ossos (negro), bruc carmesim, brue estrela, brul lobo branco, bruh alcateia. Ferramentas em murgash_base.py"""
from murgash_base import *; from murgash_base import _W
BR=JB['upperarm_l'][0]; COT=JB['lowerarm_l'][0]; PUN=JB['hand_l'][0]
def bru0():
    zb=.34; g=corpo(lambda x,y,z,a:a>.20 or z>ZN-.02,[perna(zb)]); c=rosto(g); maos(g); mt=Manto(g,.155,.010,10)
    calca_(g,zb); remendo(g,'r'); bota_couro(g,zb)
    # tunica sem manga, saia rasgada
    tunica(g,'roxo',.014,x1=.235); trapo(mt,0,360,lambda a:.66-.05*Co(rad(a)),'roxo',.024,'roxo2',.085,7.5,3,.013)
    M=peito(g,.016)
    # correia, cinto de corda, bolsa de ervas
    correia(g,[(.19,-.09,ZP+.12),(.06,-.17,ZP+.0),(-.06,-.17,ZP-.12),(-.17,-.08,ZC+.02),(-.14,.10,ZC+.03),(0,.13,ZP-.06),(.15,.11,ZP+.10)],.050,'couro',.010,.018)
    for z,i in((ZC+.012,.006),(ZC-.018,-.006)): corda(g,em_volta(g,z,.036,i),.0165,'corda',None,fecha=1)
    q=noC(g,centro(g,ZC),(.42,-1,0),.058); [corda(g,[q+A(x,0,-.030),q+A(0,-.016,0),q+A(-x,0,.030)],.017,'corda',K('pelvis')) for x in(-.030,.030)]
    for s,l in((-1,.27),(1,.23)):
        x=q[0]+s*.022; P=[A(x,q[1]-.006,q[2]-.01)]+[mt.p(math.degrees(math.atan2(x+s*.010,-q[1])),q[2]-l*u,.050) for u in(.35,.7,1.)]; wf=lambda V:Wv(lambda p:mt.w(28,p[2]),V); corda(g,P,.0165,'corda',wf); e=A(*P[-1]); V,F=tubo([e+A(0,0,.02),e,e-A(0,0,.055)],[.017,.023,.030],7); g.poe(V,vira_(V,F),'corda',wf(V),[1.12 if i%2 else .82 for i in range(len(F))])
    bolsa_ervas(g,mt)
    # murca rasgada, capuz
    with caido(g): R,W=murca(g,'roxo','roxo2',zf=rasga(lambda a:ZN-.170-.030*abs(S(rad(a)))**3,.060,7.5,8),off=.032,n=48,lb=.012,fora=.030,pregas=.004)
    with caido(g): [furo(g,nog(R,W,5,j),0,0,.022) for j in(9,38)]
    M=capuz(g,c,'roxo','roxo3','roxoe',tomba=.060); pontos_(g,M,[(.004,.262,20),(.008,.290,-15),(.012,.318,20)],t=.016); risco(g,M,[(.002,.245),(.012,.335)],.006,'roxoe',.004)
    for l in 'lr': faixas_(g,l,'faixa',.42,1.02,6)
    amuleto(g)
    # cajado: galho torto em forquilha com um dente pendurado
    P=haste(g,[(.012,0,ZB),(-.014,.006,-1.0),(.012,-.006,-.72),(-.012,.004,-.42),(.006,0,-.15),(0,0,.0),(-.006,0,.20),(.010,0,.38),(0,0,.50)],[.026,.028,.031,.030,.029,.028,.030,.033,.040],'pau',no_=.10)
    haste(g,[(0,0,.47),(-.030,0,.55),(-.075,-.006,.63),(-.098,-.01,.71)],[.040,.036,.030,.022],'pau',no_=.08); haste(g,[(0,0,.47),(.034,0,.56),(.060,0,.66),(.120,.004,.76),(.128,.006,.86)],[.040,.036,.032,.027,.014],'pau',no_=.08); haste(g,[(.085,0,.70),(.060,0,.77),(.064,0,.82)],[.022,.020,.012],'pau')
    for z in(.37,.395,.42): volta_c(g,z,'corda',.044,.024,.10,.006)
    for z in(.60,.625): volta_c(g,z,'corda',.040,.022,.35,.046)
    corda(g,[(.070,-.030,.64),(.100,-.042,.60),(.108,-.044,.50)],.006,'corda',AL,4); dente_(g,(.108,-.044,.485),AL,.100,.020)
    chama(g,(0,0,-.005),.30)
    return g,dict(BASE,**PELE,**ROXO,roxo=(92,42,84),roxo2=(146,78,126),roxo3=(138,62,136),roxoe=(60,26,66),calca=(112,72,50),remendo=(168,118,86),bota=(122,70,44),tira=(164,100,60),corda=(214,180,128),faixa=(222,200,162),pau=(142,90,54),folha=(62,150,60),folha2=(96,186,74)),dict(METAL),FOGO
def amuleto(g,cl='corda',z=None):
    """dente no peito, abaixo da barba"""
    z=z or ZP-.075; M=peito(g,.024); [risco(g,M,[(s*.070,z+.16),(s*.045,z+.06),(0,z+.012)],.008,cl,.007,n=2) for s in(-1,1)]; p,W=M(0,z,.012); dente_(g,p,W,.072,.017,cl)
def bolsa_ervas(g,mt,a=-62):
    z=ZC-.115; d=A(S(rad(a)),-Co(rad(a)),0); o=mt.p(a,z,.022); W=mt.w(a,ZC-.09); bloco(g,o,d,(0,0,1),.078,.082,.080,'couro2',((-.55,1.),(.55,1.),(.80,.45),(1.,-.35),(.72,-1.),(-.72,-1.),(-1.,-.35),(-.80,.45)),W); bloco(g,o+A(0,0,.080)+d*.008,d,(0,0,1),.058,.020,.058,'couro',CHAPA,W); X=un(np.cross((0,0,1),d)); V,F=caixa6(o+A(0,0,.058)+d*.078,X*.030,A(0,0,.008),d*.008); g.poe(V,F,'corda',W)
    rg=np.random.default_rng(4); t=o+A(0,0,.090)+d*.030
    for i in range(9): u=un(A(0,0,1.)+X*rg.uniform(-.9,.9)+d*rg.uniform(-.3,.7)); folha(g,t+X*rg.uniform(-.03,.03),u,un(d+A(0,0,.3)),rg.uniform(.085,.125),.028,'folha2' if i%3==0 else 'folha',W,.2)
    V,F=tubo([mt.p(a-9,ZC,.03),o+A(0,0,.085)-X*.03],.008,4); g.poe(V,F,'couro',W)
def capuz_(g,c,cl,cl2,cl3,**k):
    M=capuz(g,c,cl,cl2,cl3,**k); return M
def bru():
    zb=.36; nu_=lambda x,y,z:(y<.03)&(z>ZC+.075)&(abs(x)<.055+.16*(z-ZC-.075)); g=corpo(lambda x,y,z,a:a>.20 or z>ZN-.02 or bool(nu_(x,y,z)),[perna(zb)]); c=rosto(g); maos(g); mt=Manto(g,.170,.008,10)
    calca_(g,zb); remendo(g,'r') ; bota_couro(g,zb,pelo='pelo',zs=(.27,.22,.17,.125))
    tunica(g,'roxo',.014,x1=.235,cond=lambda C:~nu_(C[:,0],C[:,1],C[:,2]))
    # farrapos de tras, lados e frente em camadas
    trapo(mt,62,298,lambda a:.50+.16*abs(S(rad(a))),'roxoe',.006,'roxo2',.10,8,5,.012)
    for a0,a1,z,o,cl,sd in((24,74,.60,.018,'roxo',6),(-74,-46,.58,.018,'roxo',7),(96,150,.46,.022,'roxo',8),(-150,-96,.42,.022,'roxo',9),(150,210,.34,.024,'roxo',10),(-30,24,.50,.024,'roxo',11),(-14,15,.31,.038,'rosa',12)): trapo(mt,a0,a1,z,cl,o,'roxo2',.10,7,sd,.012,m=5 if a0!=-14 else 7)
    # tiras soltas da tunica no peito
    M=peito(g,.030)
    for s,x,z,l in((-1,.105,ZP+.06,.26),(1,.105,ZP+.06,.24),(-1,.145,ZP+.02,.34)): chapa(g,M,[(s*x-.022,z),(s*x+.022,z),(s*x+.030,z-l*.5),(s*x+.018,z-l*.72),(s*x+.010,z-l),(s*x-.008,z-l*.70),(s*x-.026,z-l*.84),(s*x-.030,z-l*.4)],'roxo','roxo' and .006)
    # pelo nos quadris, cinto, fivela de losango com cristal
    for z,cp,sd,o in((ZC-.085,.20,3,.040),(ZC-.030,.19,4,.050)):
        for s in(-1,1): pelos_mt(mt,min(s*26,s*128),max(s*26,s*128),z,'pelo',cp,o,10,.062,sd+s)
    cinto(g,ZC-.004,.058,'couro2',.016,.030); cinto(g,ZC+.050,.040,'couro',.014,.022,inc=.006); cinto(g,ZC-.030,.020,'couro',.016,.038,inc=-.010)
    for an in(-70,-50,50,70,-100,100,140,-140): d=A(S(rad(an)),-Co(rad(an)),0); T.bola(g,g.c.raio(centro(g,ZC-.004),d,.046)[0],d,.012,'prata',m=6)
    o=noC(g,centro(g,ZC+.012),(0,-1,0),.056); W={'pelvis':.85,'spine_01':.15}; T.estrela(g,o,(0,-1,0),(0,0,1),.108,'ferro',W,None,1.1); placa(g,o-A(0,.012,0),(0,-1,0),(0,0,1),.082,.092,'ferro','prata',LOSANGO,.014,W); M=fixo(o-A(0,.030,0),(0,-1,0),(0,0,1),W); gema(g,M,0,0,.026,.040,'cristal','ferro2',.030)
    for s in(-1,1): P=[noC(g,centro(g,ZC-.03),(s*.75,-1,0),.05),o+A(s*.06,-.012,-.12),o+A(.0,-.016,-.150)]; corda(g,curva(np.array(P),4)[0],.008,'couro',{'pelvis':.9,'tab1':.1},5)
    q=o+A(0,-.018,-.155); [g.poe(*caixa6(q+A(0,-.002*k,-.03),A(.020,0,.026*k),A(.006,0,-.006*k),A(0,.006,0)),'couro',{'pelvis':.7,'tab1':.3}) for k in(-1,1)]; corda(g,[q,q-A(0,0,.055)],.006,'couro',{'pelvis':.7,'tab1':.3},5)
    capa_trapo(g,w1=.33)
    M=capuz(g,c,'roxo','roxo3','roxoe',tomba=.060); pontos_(g,M,[(.004,.262,20),(.008,.290,-15),(.012,.318,20)],t=.016); risco(g,M,[(.002,.245),(.012,.335)],.006,'roxoe',.004)
    for l in 'lr': ombro_cristal(g,l); bracal_pelo(g,l)
    cajado_dragao(g); chama(g,(0,0,-.005),.34)
    return g,dict(BASE,**PELE,**ROXO,roxo=(94,38,86),roxo2=(168,84,146),roxo3=(138,62,136),roxoe=(62,24,68),rosa=(122,44,104),calca=(104,68,50),remendo=(168,118,86),bota=(110,66,44),tira=(166,100,60),corda=(200,160,110),pelo=(222,180,116),prata=(196,190,192),ferro=(108,102,110),ferro2=(70,66,76),cristal=(64,216,220),madeira=(98,48,110),olho_f=(70,230,230),boca=(40,30,44)),dict(METAL,ferro=.6,ferro2=.45,prata=.7),dict(FOGO,cristal=.45,olho_f=1.)
def capa_trapo(g,cl='roxo',b='roxo2',f='roxoe',comp=.98,w1=.40,seed=5):
    rg=np.random.default_rng(seed); t=rg.random(40); R,W=capaD(g,cl,None,f,comp=comp,w0=.20,w1=w1,off=.060,prega=.020,n=14,bicos=lambda j:(-.14*t[j+14] if j%2 else .08+.16*t[j]),y1=.06); 
    nl,nc=R.shape[:2]; W_={k:v.reshape(nl,nc)[-1] for k,v in W.items()}; P=R[-1]; T.moldura(g,P,np.tile(A(0,1,0),(nc,1)),b,.016,W_,.006,0); return R,W
def ombro_cristal(g,l):
    """tira de couro com rebites, chifre enrolado para fora, cristais atras e pelo embaixo"""
    n0,o,X,W=T.ombro(g,l); s=X[0]; k,o1,X_,Z=T.cupula(g,l,(.150,.150,.100),'couro2','couro',26,(-.012,0,.020),(0,84),n=10,lb=.024); tt=np.linspace(0,360,15)[:-1]
    pelos(g,[k(80,t,-.004) for t in tt],[un((k(84,t)-o1)*A(1,1,0)) for t in tt],'pelo',.120,W,seed=6)
    R=np.array([k(f,t,.014) for t in(-90,) for f in(74,54,32,10)]+[k(f,90,.014) for f in(10,32,54,74)]); N=np.array([un(p-o1) for p in R]); Lg=np.tile(X_,(8,1)); V,F=fita(R,N,Lg,.066,.010); g.poe(V,F,'couro',W); 
    for p,n in zip(R[1:-1],N[1:-1]):
        for q in(-.020,.020): T.bola(g,p+X_*q+n*.010,n,.010,'prata',W,m=5)
    a=k(44,0,.0); T.chifre(g,[a-X*.03,a+X*.07+A(0,-.01,.030),a+X*.155+A(0,-.02,.095),a+X*.130+A(0,-.03,.190),a+X*.045+A(0,-.035,.215),a+X*.010+A(0,-.04,.165)],.074,'osso',W,'osso2',.80,n=7,m=13,gomos=1,pot=.70,fim=.08)
    b=k(14,180,-.01)-X*.01
    for dx,dy,l_,r_,e in((0,-.005,.190,.034,0.),(-.050,-.030,.150,.027,-.35),(.045,.030,.145,.026,.30),(-.030,.050,.125,.024,-.25),(.02,-.060,.115,.022,.15)): prisma(g,b+X*dx+A(0,dy,0),A(0,dy*3,1)+X*e,l_,r_,'cristal',W)
    T.assenta(g,n0,l)
def bracal_pelo(g,l):
    a,b=JB['lowerarm_'+l],JB['hand_'+l]; W=K('lowerarm_'+l); s=1 if l=='l' else -1; cano(g,l,'ante',.30,.98,.014,'couro2',None); faixas_(g,l,'couro',.62,1.0,4,.018,.036)
    volta(g,a+(b-a)*.44,b-a,.060,'couro',.010,.018,14,W); [T.bola(g,*T.no_membro(g,l,'ante',.44,an,.030),.011,'prata',W,m=6) for an in range(-40,221,40)]
    for t,cp,ab in((.34,.065,1.),): n=8; D=[A(0,-Co(x),S(x)) for x in np.linspace(0,TAU,n+1)[:-1]]; P=g.c.raio(np.tile(a+(b-a)*t,(n,1)),np.array(D),.016,mx=.2); T.pelego(g,None,A(s,0,0),0,'pelo',cp,.060,.018,.5,W,cam=1,seed=3,P=P,N=D,abre=1.)
def cajado_dragao(g):
    haste(g,[(0,0,ZB+.10),(0,0,-.6),(0,0,0),(0,0,.44)],.0285,'madeira',n=8); [xis(g,z,'couro',.0315,.050) for z in(-1.0,-.62,-.34,.20)]; volta_c(g,.36,'couro',.034,.03)
    for z,r_,h in((ZB+.035,.040,.07),(ZB+.10,.048,.030),(.45,.040,.040),(.49,.048,.024)): volta_c(g,z,'ferro',r_,h)
    T.cabeca_fera(g,(0,.0,.60),(0,-1,-.30),(0,0,1),.082,AL,'ferro','ferro2','boca','olho_f',0,'prata',0,.20)
    M=fixo((0,-.070,.690),(0,-1,.30),(0,0,1),AL); gema(g,M,0,0,.024,.044,'cristal','prata',.026)
    for s in(-1,1):
        P=curva(np.array([(s*.045,0,.55),(s*.125,0,.575),(s*.175,0,.68),(s*.160,0,.82)]),4)[0]; u=np.linspace(0,1,len(P)); galho(g,P,.046*S(np.pi*np.clip(u*.9+.10,0,1))**.8+.004 if 0 else np.array([.046*max(.06,math.sin(math.pi*(.18+.80*x))) for x in u]),.016,'ferro',AL,(0,0,1)); espinho(g,(s*.13,0,.60),(s*.20,0,.535),.020,'ferro2',AL,5)
        espinho(g,(s*.05,-.02,.70),(s*.085,-.02,.80),.024,'ferro2',AL,5)
        espinho(g,(s*.055,-.045,.52),(s*.040,-.060,.43),.018,'ferro2',AL,5)
    for a_ in range(0,360,72): t=rad(a_); espinho(g,(.05*Co(t),.05*S(t),.70),(.066*Co(t),.066*S(t),.765),.016,'ferro2',AL,4)
    chama(g,(0,0,.70),.34,AL,seed=1)
def fivela_ave(g,o,W,k=1.):
    """cranio de ave: testa redonda, orbitas fundas e bico comprido para baixo"""
    o=A(*o); PF=((-1,.10),(-.80,.75),(0,1.),(.80,.75),(1,.10),(.62,-.40),(0,-.55),(-.62,-.40)); R=[[o+A(x*.078*w*k,-y,z*.080*w*k) for x,z in PF] for y,w in((-.01,1.),(.025,1.02),(.050,.70))]; V,F=grade(R,1); F=vira_(V,F+[tuple(range(8)),tuple(16+j for j in range(8))]); g.poe(V,F,'osso',W,[1.06 if i%2 else .92 for i in range(len(F))])
    espinho(g,o+A(0,-.018,-.005)*k,o+A(0,-.040,-.235)*k,.044*k,'osso',W,6,o+A(0,-.075,-.10)*k,.05)
    for s in(-1,1): est(g,fixo(o+A(s*.040,-.050,.016)*k,(s*.45,-1,0),(0,0,1),W),0,0,[(a*k,b*k) for a,b in((.024,.006),(.010,.022),(-.018,.016),(-.022,-.008),(.0,-.020))],'oco',.006)
def cintura_corrente(g,mt,pts,cl='ferro',**k): P=[no_mt(mt,a,z,o)[0] for a,z,o in pts]; cadeia(g,P,cl,lambda m:mt.w(math.degrees(math.atan2(m[0],-m[1])),m[2]),**k)
def brun():
    g=corpo(lambda x,y,z,a:z>ZN-.02 and a<.16,[perna(.34)]); c=rosto(g); maos(g); mt=Manto(g,.215,.010,12)
    g.casca(lambda C:(C[:,2]<.48)&(C[:,2]>.31)&(np.abs(C[:,0])<.34),.010,'negroe'); bota_couro(g,.34,zs=(.22,.15))
    tunica(g,'negro',.016); manga(g,.24,COT+.08,'negro',.020,.014,COT,dobra=.005); [chapa_x(g,z,e) for z,e in((ZP+.03,1),(ZP-.045,-1),(ZP-.10,1))]
    # manto rasgado: forro comprido, camada de cima, pano pardo na frente
    trapo(mt,0,360,lambda a:.145+.03*abs(S(rad(a))),'negroe',.0,'cinza',.075,7.5,3,.010,m=8); [trapo(mt,a0,a1,z,'negro',o,'cinza',.11,8,sd,.012,m=6) for a0,a1,z,o,sd in((24,100,.30,.016,4),(-100,-24,.28,.016,5),(100,180,.24,.018,6),(180,260,.26,.018,7))]
    trapo(mt,-25,25,lambda a:.27-.09*(1-abs(a)/25),'pardo',.022,'pardo2',.10,6.25,8,.012,m=8)
    # penas em duas fileiras nos quadris
    for z,cp,o,sd in((ZC-.20,.24,.046,3),(ZC-.055,.23,.050,4)):
        for s in(-1,1): pelos_mt(mt,min(s*30,s*180),max(s*30,s*180),lambda a,z=z:z-.05*(abs(a)>60),'pena',cp,o,11,.074,sd+s,cls=('pena','pena2','pena'))
    # cinto trancado, cranio de ave, correntes, caveiras
    for z,i in((ZC+.030,.004),(ZC+.002,-.004),(ZC-.026,.004)): corda(g,em_volta(g,z,.032,i,24),.0165,'couro',None,5,.030,1)
    Wc={'pelvis':.9,'spine_01':.1}; fivela_ave(g,noC(g,centro(g,ZC+.02),(0,-1,0),.055),Wc,1.05)
    cintura_corrente(g,mt,((-32,ZC+.01,.07),(-26,ZC-.13,.09),(-12,ZC-.25,.10),(0,ZC-.285,.105),(12,ZC-.25,.10),(26,ZC-.12,.09),(32,ZC+.01,.07))); cintura_corrente(g,mt,((0,ZC-.27,.11),(0,ZC-.52,.11))); cintura_corrente(g,mt,((-31,ZC+.0,.085),(-31,ZC-.34,.11)))
    p,d,W=no_mt(mt,-31,ZC-.40,.115); anel(g,p,.042,.011,d,'ferro',10,W=W); cintura_corrente(g,mt,((-34,ZC+.01,.075),(-60,ZC-.07,.085),(-86,ZC+.0,.06)))
    for a_,z,k in((40,ZC-.115,.058),(58,ZC-.105,.052)): p,d,W=no_mt(mt,a_,z,.115); caveira(g,p,d,(0,0,1),k,'osso',W,'oco')
    # correntes do peito com caveiras
    for s in(-1,1): P=[noC(g,A(0,0,ZP+.12),(s*1.5,-1,0),.075),noC(g,A(0,0,ZP+.0),(s*.85,-1,0),.060),noC(g,A(0,0,ZP-.14),(s*.75,-1,0),.055),noC(g,centro(g,ZC+.04),(s*.68,-1,0),.060)]; cadeia(g,P); caveira(g,noC(g,A(0,0,ZP-.06),(s*.80,-1,0),.085),(s*.5,-1,0),(0,0,1),.064,'osso',None,'oco')
    # chifres enormes atras dos ombros, com corrente
    for s in(-1,1):
        W={'spine_03':1.}; A0=[]
        for (x,y,z),L_,r in(((.10,.15,ZP+.06),((.20,.20,ZN+.16),(.255,.17,ZN+.42),(.215,.10,ZN+.66)),.052),((.19,.13,ZP+.03),((.36,.20,ZN+.06),(.475,.17,ZN+.22),(.475,.10,ZN+.42)),.044),((.22,.12,ZP-.03),((.40,.20,ZN-.06),(.54,.17,ZN+.02),(.60,.12,ZN+.15)),.034)):
            P=[(s*x,y,z)]+[(s*a_,b_,c_) for a_,b_,c_ in L_]; A0.append(T.chifre(g,P,r,'chif',W,'chif2',.72,n=7,m=11,gomos=1 if r>.05 else 0,pot=.72))
        cadeia(g,[A0[0][7],(A0[0][7]+A0[1][7])/2-A(0,0,.10),A0[1][7]],W=W,elo=.036,r=.0065)
    for l in 'lr': ombro_cranio(g,l); R,W,bo=manga_larga(g,l,'negro','negroe',None,COT-.10,PUN-.03,.50,ras=.035); cano(g,l,'ante',.50,.98,.016,'pardoe',None); faixas_(g,l,'couro2',.62,1.02,4,.016,.036)
    capa_trapo(g,'negro','cinza','negroe',1.12,.40,9); amuleto(g,'couro')
    capuz(g,c,'negro','cinza','negroe',tomba=.030,ponta_=.62,larg=1.06,lb=.018)
    cajado_caveira(g); chama(g,(0,0,-.005),.32)
    return g,dict(BASE,**PELE,**ROXO,negro=(66,64,74),negroe=(38,36,44),cinza=(118,116,128),pardo=(104,86,74),pardo2=(142,120,100),pardoe=(70,54,46),pena=(112,96,84),pena2=(84,70,62),bota=(104,82,64),tira=(138,110,86),couro=(124,88,60),couro2=(86,62,48),ferro=(122,124,138),ferro2=(84,86,100),chif=(112,92,78),chif2=(70,58,54),pau=(104,76,56)),dict(METAL,ferro=.6,ferro2=.5),FOGO
def chapa_x(g,z,e):
    M=peito(g,.022); risco(g,M,[(-.15*e,z+.030),(-.05*e,z+.008),(.05*e,z-.010),(.15*e,z-.030)],.020,'negroe',.006)
def ombro_cranio(g,l):
    """placas escuras, pena embaixo e um cranio de fera por cima"""
    n0,o,X,W=T.ombro(g,l); s=X[0]
    for i in(1,0): k,o1,X_,Z=T.cupula(g,l,A(.172,.165,.112)*(1-.05*i),'ferro2','ferro',26+12*i,(-.008+.034*i,0,.022-.040*i),(0,82),n=9,lb=.018,tom=1.-.06*i,quina=.84)
    tt=np.linspace(0,360,15)[:-1]; pelos(g,[k(84,t,-.010)+X*.02 for t in tt],[un((k(84,t)-o1)*A(1,1,0)) for t in tt],'pena',.200,W,.064,6,tom=1.)
    cranio(g,o+X*.035+A(0,-.045,.130),X*.35+A(0,-1,-.28),(0,0,1),.082,W,0,.10)
    for dy in(.06,.0): a=k(40,35+dy*300); T.chifre(g,[a,a+X*.07+A(0,.02,.03),a+X*.12+A(0,.03,.11)],.026,'chif',W,m=6,n=5)
    T.assenta(g,n0,l)
def cajado_caveira(g):
    P=haste(g,[(.014,0,ZB),(-.016,.006,-1.0),(.014,-.006,-.74),(-.012,.004,-.46),(.010,0,-.20),(0,0,.0),(-.006,0,.20),(.006,0,.36),(0,0,.52)],[.022,.026,.030,.031,.030,.029,.033,.038,.046],'pau',no_=.10)
    for z in(-1.02,-.80,-.56,-.34,-.13,.13,.24,.33,.41): x=float(np.interp(z,P[:,2],P[:,0])); volta_c(g,z,'couro',.036+.012*max(0,z),.034,.55 if int(z*50)%2 else -.55,x,n=6)
    for s in(-1,1): T.chifre(g,[(s*.03,.01,.47),(s*.075,.0,.56),(s*.060,-.01,.64)],.028,'pau',AL,m=6,n=5)
    o=A(0,-.012,.645); cranio(g,o,(0,-1,-.45),(0,0,1),.088,AL,0,.12)
    for s in(-1,1): T.chifre(g,[(s*.07,.015,.67),(s*.150,.02,.655),(s*.205,.01,.720),(s*.185,0,.83),(s*.150,-.01,.89)],.044,'chif',AL,'chif2',.6,n=7,m=12,gomos=1,pot=.7)
    cadeia(g,[(.155,0,.665),(.160,-.01,.57),(.158,-.01,.50)],W=AL,elo=.032,r=.006); caveira(g,(.158,-.02,.445),(0,-1,0),(0,0,1),.050,'osso',AL,'oco'); cadeia(g,[(.158,-.02,.40),(.158,-.02,.33)],W=AL,elo=.028,r=.005); cristal(g,(.158,-.02,.31),.012,.030,'ferro')
    chama(g,(0,.015,.74),.30,AL,seed=1)
# ---------------------------------------------------------------- carmesim
def bruc():
    g=corpo(lambda x,y,z,a:z>ZN-.02 and a<.16); c=rosto(g,anel_='ouro'); maos(g); mt=Manto(g,.235,.008,12); J=JB
    tunica(g,'negro',.016); manga(g,.24,COT+.06,'negro',.022,.016,COT-.02,dobra=.005)
    for l in 'lr': sp=T.sapato(g,l,'bota','sola',dentes=0); T.tira_pe(g,sp,l,-.040,'ouro',.030,.04); T.tira_pe(g,sp,l,-.100,'tira',.026,.02); T.tira_pe(g,sp,l,-.140,'tira',.022,.02)
    trapo(mt,0,360,.115,'negroe',.0,None,.055,7.5,3,m=8)
    # quatro andares negros de barra dourada, abertos na frente; garras de ouro nas quinas
    for k,(z,o) in enumerate(((.36,.020),(.55,.034),(.73,.048),(.885,.060))):
        for s in(-1,1):
            a0=(25,24,23,22)[k]; zf=lambda a,z=z:z-.055*(abs(a)-22)/150+.030*abs(S(rad((abs(a)-a0)*3))); mt.pano(*((a0,178) if s>0 else (-178,-a0)),zf,'negro' if k%2 else 'negro2',o,'ouro',.030,14,6,leva=.035,z0=min(ZC,z+.30),h=.009,lados='be' if s>0 else 'bd')
            for a_ in(a0+1,a0+44,a0+88): p,d,W=no_mt(mt,s*a_,zf(a_)+.016,o+.040); sl=un(np.cross((0,0,1),d))*(s); espiga(g,p,d*.75+A(0,0,-.35)+sl*(-.5 if a_==a0+1 else .2),.085,.020,'ouro',W,5,(0,0,-.012))
    for s in(-1,1): mt.pano(s*28-7,s*28+7,lambda a:.30+.05*abs(a-s*28)/7,'rubro',.016,'rubro2',.012,7,6)
    # avental: pregas negras, barra dourada em bico, tres caveiras presas por correntes
    mt.pano(-19,19,lambda a:.37-.085*(1-abs(a)/19),'negro2',.030,'ouro',.058,6.34,8,h=.010)
    for s in(-1,1): p,d,W=no_mt(mt,s*19,.385,.045); espiga(g,p,A(s*.8,-.4,.45),.090,.022,'ouro',W,5)
    for z,w in((ZC-.155,17),(ZC-.335,18),(ZC-.515,19)):
        for s in(-1,1): cadeia(g,[no_mt(mt,s*(w+6),z+.110,.060)[0],no_mt(mt,s*(w*.85),z+.045,.072)[0],no_mt(mt,s*w*.38,z+.005,.085)[0]],'prata',mt.w(0,z),.050,.0095)
        p,d,W=no_mt(mt,0,z,.082); caveira(g,p,(0,-1,.05),(0,0,1),.074,'osso',W,'oco'); [espinho(g,p+A(s*.030,-.040,-.055),p+A(s*.026,-.046,-.105),.011,'osso',W,4) for s in(-1,1)]
    # peito: laminas de ouro em V e gema
    M=peito(g,.022)
    for z,w in((ZP+.04,.150),(ZP-.045,.140),(ZP-.125,.130)): risco(g,M,[(-w,z+.055),(-w*.45,z+.012),(0,z-.040),(w*.45,z+.012),(w,z+.055)],.028,'ouro',.010); [espiga(g,M(s*w,z+.055,.0)[0],(s,-.35,.5),.050,.016,'ouro',None) for s in(-1,1)]
    faixa(g,ZC+.022,.060,'bota',.020,.012); faixa(g,ZC+.055,.018,'ouro',.032); faixa(g,ZC-.012,.018,'ouro',.034)
    o=noC(g,centro(g,ZC+.030),(0,-1,0),.066); W={'pelvis':.7,'spine_01':.3}; placa(g,o,(0,-1,0),(0,0,1),.088,.105,'negro2','ouro',((0,1.),(.62,.62),(1.,.10),(.50,-.42),(0,-1.1),(-.50,-.42),(-1.,.10),(-.62,.62)),.018,W); gema(g,fixo(o-A(0,.026,-.008),(0,-1,0),(0,0,1),W),0,0,.032,.050,'gema','ouro',.036)
    for s in(-1,1): espiga(g,o+A(s*.080,-.008,.012),(s,-.1,.30),.075,.020,'ouro',W,5,(0,0,-.012))
    capaD(g,'negro2','ouro','rubro2',comp=.66,w0=.215,w1=.29,lb=.034,off=.055,prega=.012,n=8,m=6,y1=.03,bicos=lambda j:.05*(1-abs(j-4)/4))
    # gola alta vermelha com garras de ouro
    R=colarinho(g,'rubro','ouro',.250,46,.055,lambda q:.085*S(3.1416*min(1,q*1.15))**2,.160,.158,ZN-.030,.022,'rubro2',14,rb=.125); E=R[-1]
    for i in(1,3,5,9,11,13): p=E[i]; espiga(g,p,A(p[0]*1.6,p[1]*.9,.24),.075 if i in(3,11) else .060,.018,'ouro',{'spine_03':.45,'neck_01':.55})
    # touca negra, diadema de cranio, chifres
    capuz(g,c,'negro','ouro','negroe',tomba=.0,ponta_=.16,larg=.98,lb=.018)
    k=c.k; cranio(g,c.m((0,-.118,.232)),(0,-1,-.30),(0,-.25,1),.060,CABE,0,.02)
    for s in(-1,1):
        T.chifre(g,[c.m((s*x,y,z)) for x,y,z in((.050,-.045,.228),(.098,-.040,.275),(.112,-.046,.345),(.082,-.062,.420),(.066,-.070,.455))],.042*k,'chif',CABE,'chif2',.75,n=7,m=14,gomos=1,pot=.62); q=[c.m((s*x,y,z)) for x,y,z in((.030,-.136,.214),(.078,-.100,.216),(.110,-.040,.216))]; V,F=fita(q,[(s*.1,-1,.2),(s*.7,-1,.2),(s*1,-.6,.2)],[(0,0,1)]*3,.030,.012); g.poe(V,F,'ouro',CABE)
    for l in 'lr': ombro_garra(g,l); manga_rica(g,l); [volta(g,JB['lowerarm_'+l]+(JB['hand_'+l]-JB['lowerarm_'+l])*t,(1,0,0),.030,'ouro',.010,.012+.004*(i%2),12,K('lowerarm_'+l),tom=1.06 if i%2 else .88) for i,t in enumerate((.74,.84,.94))]
    cajado_serpente(g); chama(g,(0,0,-.005),.34)
    return g,dict(BASE,**PELE,**fogueira('vermelho'),negro=(66,56,64),negro2=(54,46,54),negroe=(38,32,40),ouro=(222,164,62),rubro=(172,24,32),rubro2=(122,16,28),gema=(240,40,52),bota=(92,62,52),tira=(128,90,70),prata=(124,118,124),chif=(74,58,56),chif2=(48,38,42),cobra=(36,110,80),cobra2=(26,80,62),boca=(200,40,40)),dict(METAL,ouro=.75,prata=.7),dict(FOGO,gema=.4)
def ombro_garra(g,l):
    n0,o,X,W=T.ombro(g,l)
    for i in(1,0):
        k,o1,X_,Z=T.cupula(g,l,A(.185,.172,.118)*(1-.05*i),'negro2','ouro',24+14*i,(-.006+.040*i,0,.026-.046*i),(0,82),n=10,lb=.028,tom=1.-.06*i,quina=.84)
        for t in((-58,-8,42) if i==0 else (-40,10,55)): p=k(80,t); espiga(g,p,(p-o1)*A(1,1,.2)+Z*.055+X*.03,.100 if i==0 else .080,.022,'ouro',W,5,Z*.02-X*.0)
    for t,h in((180,.10),(-120,.085)): p=k(34,t); espiga(g,p,Z+X*-.2+A(0,-.1,0),h,.022,'ouro',W)
    for t in(-95,-20): P=np.array([k(f,t,.002) for f in(6,34,60,78)]); friso(g,P,o1,'ouro',.018,W,h=.007)
    p=k(50,-58,.004); d=un(p-o1); placa(g,p,d,(0,0,1),.050,.062,'rubro','ouro',LOSANGO,.014,W); gema(g,fixo(p+d*.016,d,(0,0,1),W),0,0,.026,.036,'gema','ouro',.030); T.assenta(g,n0,l)
def manga_rica(g,l):
    """mangao negro com barra vermelha e grega de ouro"""
    s=1 if l=='l' else -1; R,W,bo=manga_larga(g,l,'negro','rubro','ouro',COT-.10,PUN-.045,.55,lambda i,m:'rubro' if i==m-1 else 'negro',.022,m=6); bo(5,'ouro',.014); k=R.shape[1]; A_,B_=R[5],R[6]
    for col in(range(3,7),range(k-3,k-7,-1)):   # grega nas duas faces
        col=list(col); P=[];L=[]
        for a,b_ in zip(col[:-1],col[1:]):
            for t in(0,.5):
                e0,e1=A_[a]*(1-t)+A_[b_]*t,B_[a]*(1-t)+B_[b_]*t; w=(a*(1-t)+b_*t); q=[.25,.78] if t==0 else [.78,.25]
                for u in q: P.append(e0*(1-u)+e1*u); L.append({n:v[5*k+a]*(1-t)+v[5*k+b_]*t for n,v in W.items()})
        P=np.array(P); sd=np.sign(P[:,1].mean()-JB['hand_l'][1]); T.moldura(g,P+A(0,sd*.004,0),np.tile(A(0,sd,0),(len(P),1)),'ouro',.013,_W(L),.005,0)
def cajado_serpente(g):
    """cajado de ossos empilhados, ponta de cristal vermelho, meias-luas negras, asas de morcego e uma serpente verde"""
    zs=np.linspace(ZB,.34,7)
    for a,b_ in zip(zs[:-1],zs[1:]): P=[(0,0,a+(b_-a)*t) for t in(0,.07,.16,.30,.70,.84,.93,1.)]; V,F=tubo(P,[.026,.036,.033,.0225,.0225,.033,.036,.026],7); g.poe(V,vira_(V,F),'osso',AL,[1.05 if i%2 else .90 for i in range(len(F))])
    for a in(0,90,180,270): d=A(Co(rad(a)),S(rad(a)),0); P=curva(np.array([d*.020+A(0,0,.33),d*.060+A(0,0,.43),d*.088+A(0,0,.55),d*.052+A(0,0,.68)]),3)[0]; galho(g,P,np.interp(np.linspace(0,1,len(P)),(0,.5,1),(.016,.026,.012)),.016,'osso',AL,np.cross(d,(0,0,1))); espiga(g,d*.088+A(0,0,.54),d+A(0,0,.5),.045,.013,'osso',AL,4)
    V,F=tubo([(0,0,.32),(0,0,.66)],[.022,.030],6); g.poe(V,F,'chif2',AL); V,F=tubo([(0,0,.62),(0,0,.66),(0,0,.69)],[.040,.052,.036],6); g.poe(V,vira_(V,F),'chif',AL)
    V,F=tubo([(0,0,.67),(0,0,.74),(0,0,.80),(0,0,.96)],[.020,.056,.050,.003],6); g.poe(V,vira_(V,F),'gema',AL,[(1.25,.75,1.05,.9,.7,1.1)[i%6] for i in range(len(F))])
    for s in(-1,1):
        P=curva(np.array([(s*.055,0,.50),(s*.130,0,.52),(s*.180,0,.61),(s*.172,0,.76)]),4)[0]; galho(g,P,np.array([.040*max(.05,math.sin(math.pi*(.15+.83*x))) for x in np.linspace(0,1,len(P))]),.013,'chif2',AL,(0,0,1))
        asa_plana(g,[(.04,.56),(.155,.53),(.125,.475),(.150,.415),(.090,.435),(.045,.395)] if s>0 else [(-x,z) for x,z in((.04,.56),(.155,.53),(.125,.475),(.150,.415),(.090,.435),(.045,.395))],(0,.004,0),(1,0,0),(0,0,1),(0,1,0),'rubro','rubro2',AL,.006,.012)
    P=[(.050*Co(a),.050*S(a),z) for a,z in zip(np.linspace(-1.9,-1.9+TAU*1.6,15),np.linspace(.07,.40,15))]+[(.085,-.05,.46),(.150,-.045,.56),(.185,-.03,.66),(.150,-.03,.73),(.125,-.04,.77)]; Q,_=curva(np.array(P),2); u=np.linspace(0,1,len(Q)); V,F=tubo(Q,np.interp(u,(0,.15,.6,.95,1),(.005,.020,.025,.019,.018)),6); g.poe(V,F,['cobra' if i%6 in(0,1,2,3) else 'cobra2' for i in range(len(F))],AL,[1.1 if (i//6)%2 else .88 for i in range(len(F))])
    h=A(.120,-.045,.785); d=un(A(.75,-.65,-.05)); placa(g,h+d*.022,(0,0,1),d,.030,.050,'cobra','cobra',((0,1.),(.6,.6),(1.,-.2),(.5,-1),(-.5,-1),(-1.,-.2),(-.6,.6)),.022,AL); placa(g,h+d*.016-A(0,0,.024),(0,0,-1),d,.022,.042,'boca','cobra2',((0,1.),(.6,.6),(1.,-.2),(.5,-1),(-.5,-1),(-1.,-.2),(-.6,.6)),.010,AL); X=un(np.cross(d,(0,0,1))); [espiga(g,h+d*.055+X*s*.012-A(0,0,.006),(0,0,-1),.024,.005,'osso',AL,4) for s in(-1,1)]; [T.bola(g,h+d*.022+X*s*.022+A(0,0,.014),X*s+A(0,0,.4),.008,'gema',AL,m=5) for s in(-1,1)]
# ---------------------------------------------------------------- estrela
def brue():
    zb=.40; g=corpo(lambda x,y,z,a:a>.33 or (z>ZN-.02 and a<.16),[perna(zb)]); c=rosto(g,anel_='ouro'); maos(g); mt=Manto(g,.20,.008,12)
    g.casca(lambda C:(C[:,2]<.58)&(C[:,2]>zb-.03)&(np.abs(C[:,0])<.34),.012,'noite'); T.cano_bota(g,zb,'ferroe',.018,bufa=.006)
    for l in 'lr':
        sp=T.sapato(g,l,'ferro','sola','ferro',dentes=0); T.tira_pe(g,sp,l,-.045,'ouro',.030,.03); T.tira_pe(g,sp,l,-.105,'ferroe',.030,.02); T.placa_m(g,l,'canela',(.16,.34,.52),(80,76,62),(.034,.030,.034),'ferroe','ouro',0,v0=-.10,v1=.10,lb=.026,quina=.014); [volta(g,(JB['calf_'+l][0],JB['calf_'+l][1]+.014,z),(0,0,1),.030,cl,.009,.026,12,K('calf_'+l),inc=.012) for z,cl in((.200,'ferroe'),(.160,'ouro'))]
    tunica(g,'azul',.016); manga(g,.24,.375,'azul',.020,.010,.37)
    # paineis
    trapo(mt,0,360,lambda a:.235+.03*abs(S(rad(a))),'noite',.0,None,.05,9,3,m=7)
    for s in(-1,1):
        for a0,a1,z,o,cl in((52,98,.30,.012,'azul'),(92,140,.34,.020,'azul2'),(136,178,.27,.012,'azul')): mt.pano(*((a0,a1) if s>0 else (-a1,-a0)),lambda a,z=z,a0=a0,a1=a1:z+.10*(abs(a)-a0)/(a1-a0),cl,o,'ouro',.024,12,7,afina=(6,0) if s>0 else (0,-6),leva=.02)
        P=mt.pano(s*25-7,s*25+7,lambda a:.255+.006*abs(a-s*25),'azul2',.024,'ouro',.018,7,7); risco(g,P.M(s*25),[(0,.80),(0,.40)],.008,'ouro',.004); est(g,P.M(s*25),0,.52,pontas(4,.028,.008),'ouro',.008)
        mt.pano(*((18,92) if s>0 else (-92,-18)),lambda a:.66+.20*(abs(a)-18)/74,'azul',.042,'ouro',.024,12,5,h=.008)
    Tb=mt.pano(-13,13,lambda a:.185+.085*abs(a)/13,'azul2',.056,'ouro',.030,6.5,8,h=.010); M=Tb.M(0)
    est(g,M,0,.60,pontas(4,.078,.020,90,.105),'ouro',.014); [risco(g,M,[(r*Co(t),.60+r*S(t)) for t in np.linspace(0,TAU,15)[:-1]],.007,'ouro',.004,fecha=1) for r in(.066,)]; risco(g,M,[(0,.95),(0,.70)],.007,'ouro',.004); risco(g,M,[(0,.50),(0,.26)],.007,'ouro',.004); [risco(g,M,[(r*Co(t),z+r*S(t)) for t in np.linspace(.3,2.84,7)],.007,'ouro',.004) for z,r in((.44,.040),(.385,.034),(.335,.026))]; est(g,M,0,.82,pontas(4,.026,.008),'ouro',.008)
    # peito e cinto com caveira de prata
    M=peito(g,.020); [risco(g,M,[(-.15,z+.02),(0,z-.01),(.15,z+.02)],.030,'ferroe',.010) for z in(ZP-.075,ZP-.135)]; risco(g,M,[(0,ZP+.10),(0,ZC+.05)],.014,'ouro',.012); gema(g,M2(M,.010),0,ZP-.105,.018,.034,'gema','ouro',.028)
    cinto(g,ZC+.004,.070,'ferroe',.014,.030); cinto(g,ZC+.046,.018,'ouro',.014,.032); cinto(g,ZC-.038,.018,'ouro',.014,.036)
    for an in(-60,-42,42,60,90,-90,130,-130): d=A(S(rad(an)),-Co(rad(an)),0); T.bola(g,g.c.raio(centro(g,ZC+.004),d,.044)[0],d,.012,'prata',m=5)
    W={'pelvis':.85,'spine_01':.15}; o=noC(g,centro(g,ZC+.004),(0,-1,0),.066); T.cabeca_fera(g,o,(0,-1,-.10),(0,0,1),.072,W,'prata','prata','oco','gema',1,'prata',0,.25)
    # capa de noite com estrelas
    R,W=capaD(g,'azul','ouro','noite',comp=1.16,w0=.23,w1=.47,lb=.045,off=.080,prega=.022,n=12)
    for i,j in((3,3),(3,9),(4,6),(5,2),(5,10),(6,5),(7,8),(7,3),(2,6)): p,w=na_capa(R,W,i,j); T.estrela(g,p,(0,1,.1),(0,0,1),.040 if (i+j)%2 else .026,'ouro',w)
    for L in(((3,3),(4,6),(3,9)),((5,2),(6,5),(7,8),(5,10))):
        q=[na_capa(R,W,*x) for x in L]; T.moldura(g,np.array([p for p,_ in q]),np.tile(A(0,1,.1),(len(q),1)),'ouro',.008,_W([w for _,w in q]),.003,0)
    # broche estelar no ombro esquerdo
    q=A(.215,-.225,ZP+.125); d=un(A(.35,-1,.15)); W={'spine_03':.8,'clavicle_l':.2}; T.estrela(g,q,d,(.7,0,1),.060,'ouro',W,None,1.); T.estrela(g,q+d*.006,d,(0,0,1),.088,'ouro',W,None,1.15); T.estrela(g,q+d*.016,d,(0,0,1),.062,'gema',W,None,1.1)
    for l in 'lr':
        n0,o,X,W=T.ombro(g,l)
        for i in(1,0): k,o1,X_,Z=T.cupula(g,l,A(.182,.172,.116)*(1-.05*i),'ferroe','ouro',22+15*i,(-.006+.042*i,0,.026-.048*i),(0,82),n=9,lb=.030,tom=1.-.05*i,quina=.80)
        for f,t,h in((16,0,.105),(44,-62,.085),(46,0,.090),(44,62,.085)): a=k(f,t); T.bola(g,a,a-o1,.030,'ferroe',W,alto=.4,m=6); T.cravo(g,a,(a-o1)+Z*.04,.034,h,'prata',W,4)
        T.assenta(g,n0,l); cano(g,l,'ante',.28,.97,.016,'ferroe','ouro',.030,abre=.018); M=no_membro(g,l,'ante',.020,(0,-1,.6)); [risco(g,M,[(x,.36),(x+.03,.62),(x,.90)],.007,'ouro',.004) for x in(-.045,0.,.045)]; volta(g,JB['hand_'+l]-A((1 if l=='l' else -1)*.012,0,0),(1,0,0),.026,'ouro',.010,.012,12,K('lowerarm_'+l))
    M=capuz(g,c,'azul','ouro','noite',tomba=.050,ponta_=.80,lb=.022); risco(g,M,[(0,.235),(.004,.27),(.012,.315)],.009,'ouro',.005)
    for s in(-1,1): risco(g,M,[(s*.018,.300),(s*.050,.285),(s*.060,.255),(s*.040,.246)],.009,'ouro',.005,n=3); risco(g,M,[(s*.066,.262),(s*.092,.225),(s*.110,.17)],.008,'ouro',.005,n=2); est(g,M,s*.085,.255,pontas(4,.014,.005),'ouro',.006)
    cajado_astral(g); chama(g,(0,0,-.005),.34); [T.estrela(g,(0,-.052*s,.100),(0,-s,0),(0,0,1),.046,'fogo4',AR,None,1.5) for s in(1,-1)]
    return g,dict(BASE,**PELE,**fogueira('azul'),azul=(46,44,104),azul2=(38,46,132),noite=(34,32,62),ouro=(226,168,70),ferro=(92,90,104),ferroe=(56,54,70),prata=(178,178,190),gema=(50,140,255),haste_=(34,62,160),astro=(90,190,255)),dict(METAL,ouro=.75,ferro=.5,ferroe=.35,prata=.75),dict(FOGO,gema=.55,astro=.7)
def cajado_astral(g):
    haste(g,[(0,0,ZB+.10),(0,0,-.5),(0,0,.40)],.0285,'haste_',n=8); espira(g,ZB+.12,.38,.031,'ouro',4.6,.022); [volta_c(g,z,'ouro',r_,h) for z,r_,h in((ZB+.105,.042,.03),(ZB+.050,.034,.08),(.395,.040,.03))]
    V,F=tubo([(0,0,ZB-.02),(0,0,ZB+.03)],[.008,.040],6); g.poe(V,vira_(V,F),'ouro',AL)
    for s in(-1,1): P=curva(np.array([(s*.022,0,.40),(s*.060,0,.45),(s*.050,0,.51),(s*.090,0,.56)]),3)[0]; galho(g,P,.016,.014,'ouro',AL,(0,0,1))
    V,F=tubo([(0,0,.39),(0,0,.45),(0,0,.50),(0,0,.545)],[.030,.052,.040,.020],6); g.poe(V,vira_(V,F),'ouro',AL); [gema(g,fixo((0,-s*.046,.46),(0,-s,0),(0,0,1),AL),0,0,.018,.032,'gema','ouro',.022) for s in(1,-1)]
    c0=A(0,0,.725)
    for e in((.0,1,.10),(.75,.35,.55),(-.75,.35,.60)): d=un(A(*e)); anel(g,c0,.172,.013,d,'ouro',18)
    for s in(1,-1): T.estrela(g,c0-A(0,s*.004,0),(0,-s,0),(0,0,1),.150,'astro',AL,None,1.05); T.estrela(g,c0-A(0,s*.010,0),(0,-s,0),(1,0,1),.070,'gema',AL,None,1.)
    for d in((1,0,0),(-1,0,0),(0,0,1)): cristal(g,c0+A(*d)*.205,.018,.045,'gema',AL,d); T.bola(g,c0+A(*d)*.170,d,.020,'ouro',AL,m=6)
# ---------------------------------------------------------------- lobo branco
def tufos(g,P,N,cl,L,W,larg=.060,seed=1,d=(0,0,-1),abre=.25,esp=.016,cls=None,tons=(.90,1.08)):
    """mechas grossas de pelo em pontos dados; W(p) ou dict"""
    rg=np.random.default_rng(seed)
    for i,(p,n) in enumerate(zip(P,N)):
        n=un(n); d0=A(*(d(p) if callable(d) else d)); sl=un(np.cross(d0,n)); l=L*(.85+.3*rg.random()); v=un(d0+n*abre+sl*rg.normal(0,.13)); q=[A(*p)-n*.006,A(*p)+un(v+n*.25)*l*.5,A(*p)+v*l-n*.01]; Q,_=curva(np.array(q),2); K_,F=mecha(larg*(.9+.25*rg.random()),esp,len(Q),(.80,1.1,1.,.66,.08)); V=veste(K_,Q,np.repeat(sl[None],len(Q),0),np.repeat(n[None],len(Q),0)); t=tons[i%2]*(.96+.08*rg.random()); w=W(A(*p)) if callable(W) else W; g.poe(V,vira_(V,F),cls[i%len(cls)] if cls else cl,w,[t*(.96,1.06,1.,.72)[k%4]*(1.03-.12*(k//4)/4) for k in range(len(F)-2)]+[t*.7,t*.85])
def brul():
    g=corpo(lambda x,y,z,a:a>.26 or (z>ZN-.02 and a<.16)); c=rosto(g); maos(g); mt=Manto(g,.215,.007,12); bota_couro(g,.34,zs=(.15,))
    tunica(g,'couro2',.016); M=peito(g,.018); [risco(g,M,[(-.15,z),(.15,z+.02)],.012,'couro',.006) for z in(ZP-.03,ZP-.10,ZP-.16)]
    # saia de couro cru costurada, barra de pelo
    P=mt.pano(0,360,.175,'creme',.0,None,m=8); [pelos_mt(mt,0,360,z,'creme2',.115,o,28,.056,sd,(.88,1.08),abre=.22) for z,o,sd in((.225,.006,3),)]
    for a in(316,40,150,210):
        Mx=P.M(a); risco(g,Mx,[(0,.24),(.012,.45),(-.006,.64)],.010,'costura',.004); [risco(g,Mx,[(-.024,z-.006*(i%2)),(.024,z+.008*(i%2))],.018,'osso',.010) for i,z in enumerate((.30,.37,.44,.51,.58))]
    # faldas de couro tramado nos lados
    for s in(-1,1):
        Q=mt.pano(s*64-27,s*64+27,lambda a:.60+.10*(1-abs(a-s*64)/27) if 0 else .585+.0035*abs(abs(a)-52),'couro2',.032,'couro',.026,9,5,h=.008); Mx=Q.M(s*64)
        for k in(-2,-1,0,1,2): [risco(g,Mx,[(k*.040-.040*e,.70),(k*.040+.040*e,.88)],.009,'couroe',.004) for e in(-1,1)]
    # avental: couro com travessas de osso e moldura de pelo branco
    Av=mt.pano(-13,13,lambda a:.33+.012*abs(a),'couroe',.046,'couro',.022,6.5,8,h=.008); Mx=Av.M(0); risco(g,Mx,[(0,.98),(0,.42)],.050,'couro',.008)
    for i,z in enumerate((.90,.80,.70,.60)): p,w=Mx(0,z,.022); ossinho(g,p+A(-.062,0,0),p+A(.062,0,0),.0175,w); V,F=caixa6(p+A(0,-.012,0),A(.014,0,0),A(0,.010,0),A(0,0,.026)); g.poe(V,F,'couro',w)
    p,w=Mx(0,.445,.008); T.bola(g,p,(0,-1,0),.044,'ferro',w,alto=.5,m=9); T.bola(g,p-A(0,.010,0),(0,-1,0),.022,'couroe',w,alto=.9,m=7)
    for s in(-1,1):
        for q,z in enumerate(np.linspace(ZC-.07,.40,12)): p,d,w=no_mt(mt,s*12.2,z,.056); folha(g,p-A(s*.012,0,0),A(s*(.95 if q%2 else .70),-.10,-.75),A(s*.15,-1,0),.118 if q%2 else .135,.042,'pelt' if q%3 else 'pelt2',mt.w(s*13,z-.05),.10,1.05 if q%2 else .96)
    for q,a in enumerate((-9.5,-5,0,5,9.5)): p,d,w=no_mt(mt,a,.375-.045*(1-abs(a)/12),.058); folha(g,p,A(a*.05,-.05,-1),A(0,-1,0),.150,.044,'pelt' if q%2==0 else 'pelt2',mt.w(0,.32),.06,1.04 if q%2 else .98)
    # cinto, losango vermelho com espiral, presas, tufos, turquesa
    pelo_q=[no_mt(mt,a,ZC-.045,.040) for a in(-100,-82,-64,-46,46,64,82,100,125,150,180,-150,-125)]; tufos(g,[q[0] for q in pelo_q],[q[1] for q in pelo_q],'pelt',.150,lambda p:mt.w(math.degrees(math.atan2(p[0],-p[1])),p[2]-.06),.066,5,abre=.2,cls=('pelt','pelt2'))
    cinto(g,ZC+.004,.060,'couro',.016,.030); cinto(g,ZC+.042,.030,'couroe',.014,.026,inc=.006); W={'pelvis':.85,'spine_01':.15}; o=noC(g,centro(g,ZC-.004),(0,-1,0),.066)
    for s in(-1,1):
        T.chifre(g,[o+A(s*x,y,z) for x,y,z in((.060,.012,.045),(.120,-.004,.048),(.150,-.012,-.020),(.118,-.022,-.085))],.033,'osso',W,m=8,n=7); d=A(s*S(rad(56)),-Co(rad(56)),0); ossinho(g,o+A(s*.085,.010,.052),g.c.raio(centro(g,ZC+.02),A(s*S(rad(66)),-Co(rad(66)),0),.062)[0],.026,W); V,F=caixa6(o+A(s*.120,.010,.050),A(.012,0,0),A(0,.030,0),A(0,0,.032)); g.poe(V,F,'rubro',W)
    placa(g,o,(0,-1,0),(0,0,1),.124,.124,'rubro3','couroe',LOSANGO,.022,W,b=.80); T.espiral(g,o+A(0,-.040,0),(0,-1,0),(0,0,1),.046,'preto',W,.020,1.5,giro=.8,h=.004)
    p,d,w=no_mt(mt,-56,ZC-.155,.060); corda(g,[no_mt(mt,-56,ZC-.02,.055)[0],p],.007,'couro',w,5); [prisma(g,p+un(np.cross((0,0,1),d))*x-A(0,0,.005),A(0,0,-1)+un(np.cross((0,0,1),d))*e,.060,.014,'turquesa',w,4) for x,e in((-.018,.55),(.018,-.55))]
    # pele de lobo: juba que cai na frente dos dois lados da barba e manto nas costas
    Mp=peito(g,.034)
    for s in(-1,1):
        for k,(x0,x1,z0,z1,w,t) in enumerate(((.095,.088,ZN-.00,ZC-.010,.044,1.02),(.140,.128,ZN-.01,ZC+.055,.048,.92),(.185,.160,ZN-.02,ZC+.125,.046,1.05),(.118,.108,ZP+.03,ZC+.035,.040,1.10),(.165,.150,ZP+.05,ZC+.090,.040,1.0))):
            zs=np.linspace(z0,z1,6); q=[Mp(s*(x0+(x1-x0)*u+.006*(1 if n%2 else -1)),z,.014*(k>2)+.010*math.sin(3.14*u))[0] for n,(u,z) in enumerate(zip(np.linspace(0,1,6),zs))]; c.fio([(p-c.o)/c.k for p in q],w/c.k*1.1,.026,'pelt' if k!=1 else 'pelt2',fora=(s*.35,-1,.1),n=9,perfil=(.8,1.05,1.15,1.1,.85,.12),tom=t,W={'spine_03':.8,'spine_02':.2})
        for k in(0,1): q=[Mp(s*(.148+.010*k-.02*t+.018*(1 if (i%2) else -1)),ZP+.085-.060*i-.05*k,.056)[0] for i,t in enumerate(np.linspace(0,1,4))]; T.moldura(g,np.array(q),np.tile(A(s*.3,-1,0),(4,1)),'rubro',.026-.008*k,{'spine_03':1.},.012,0)
    R,W=capaD(g,'pelt2',None,'couro2',comp=.80,w0=.215,w1=.31,off=.070,prega=.010,n=8,m=6); nl,nc=R.shape[:2]
    # mechas compridas que descem a capa inteira, em duas camadas, pontas de alturas diferentes
    rg=np.random.default_rng(12); WW={k:np.asarray(v).reshape(nl,nc) for k,v in W.items()}
    for n,(js,i0,i1,w,of,cl) in enumerate([(j,0.,6.35+.5*(q%2)-.25*(q%3),.058,.012,'pelt2' if q%2 else 'pelt4') for q,j in enumerate(np.linspace(.1,nc-1.1,8))]+[(j,0.,(4.4,5.3,3.8,5.0,4.1,5.5,4.5)[q],.056,.036,'pelt') for q,j in enumerate(np.linspace(.6,nc-1.6,7))]+[(j,0.,(2.6,3.2,2.3,3.0,2.5)[q],.058,.058,'pelt' if q%2 else 'pelt4') for q,j in enumerate(np.linspace(1.2,nc-2.2,5))]):
        P=[];wi=[]; N=9
        for u in np.linspace(0,1,N):
            i=i0+(i1-i0)*u; a=min(int(i),nl-2); f=i-a; jj=min(max(js+(js/(nc-1)-.5)*.9*u+.16*math.sin(u*7+n*1.7)*u,0),nc-1.01); b_=int(jj); h=jj-b_; q=lambda X:(X[a,b_]*(1-h)+X[a,b_+1]*h)*(1-f)+(X[a+1,b_]*(1-h)+X[a+1,b_+1]*h)*f; P.append(q(np.array(R))+A(0,of+.014*math.sin(3.14*u),0)); wi.append({k:float(q(v)) for k,v in WW.items()})
        wf=lambda uu,wi=wi:{k:np.interp(uu,np.linspace(0,1,N),[max(x[k],0) for x in wi]) for k in wi[0]}; e=js/(nc-1)-.5
        c.fio([(p-c.o)/c.k for p in P],w,.022,cl,fora=(e*.9,1,.15),n=9,perfil=(.75,1.05,1.12,1.1,.9,.12),tom=rg.uniform(.95,1.05),W=wf)
    # cabeca: capuz de pele e cabeca do lobo por cima da testa
    M=capuz(g,c,'pelt2',None,'couroe',tomba=0.,ponta_=.10,larg=1.04)
    for s in(-1,1):
        P=[c.m(p) for p in((s*.110,-.035,.215),(s*.128,-.030,.160),(s*.128,-.032,.100),(s*.126,-.036,.040),(s*.130,-.040,-.020))]; tufos(g,P,[A(s*.9,-.8,.1)]*5,'pelt',.155,lambda p:{'head':1.} if p[2]>JB['head'][2]+.03 else {'head':.6,'spine_03':.4},.075,2+s,(s*.10,-.05,-1),.14,.024,cls=('pelt','pelt2'))
        P=[c.m(p) for p in((s*.085,.020,.255),(s*.118,.045,.200),(s*.122,.060,.130),(s*.118,.065,.060))]; tufos(g,P,[A(s*1.,.5,.2)]*4,'pelt',.180,K('head'),.090,6+s,(s*.05,.18,-1),.10,.024,cls=('pelt2','pelt'))
    wn=lambda u:{'head':1-sm((u-.45)/.45)*.75,'spine_03':sm((u-.45)/.45)*.75+1e-6}
    for n,(x,y1,zf,w,t,cl) in enumerate(((-.108,.055,-.110,.050,1.,'pelt2'),(.108,.055,-.120,.050,.97,'pelt2'),(-.082,.095,-.150,.050,1.05,'pelt'),(.082,.095,-.140,.050,1.02,'pelt'),(-.045,.120,-.175,.050,.95,'pelt4'),(.045,.120,-.165,.050,.98,'pelt4'),(0,.130,-.190,.054,1.06,'pelt'))):
        c.fio([(x*.45,.000+.1*abs(x),.268),(x*.85,y1*.75+.02,.245),(x*1.12,y1+.035,.170),(x*1.18,y1+.042,.085),(x*1.15,y1+.040,.0),(x*1.25,y1+.055,-.075),(x*1.35,y1+.062,zf)],w,.026,cl,fora=(x*9,1,.25),n=10,perfil=(.6,1.,1.15,1.1,1.,.14),tom=t,W=wn)
    cabeca_lobo(g,c)
    for l in 'lr': ombro_ossos(g,l); bracal_dentes(g,l)
    amuleto(g,'couro'); cajado_lobo(g); chama(g,(0,0,-.005),.34)
    return g,dict(BASE,**PELE,**ROXO,pelt=(246,238,220),pelt4=(234,222,200),pelt2=(218,204,180),pelt3=(200,186,164),rubro=(142,32,28),rubroe=(140,26,28),rubro3=(214,44,38),creme=(226,202,160),creme2=(206,170,112),costura=(150,112,76),couro=(132,82,48),couro2=(84,58,44),couroe=(60,44,38),bota=(110,68,44),tira=(138,88,56),ferro=(80,70,68),preto=(32,26,30),turquesa=(50,214,190),gema=(150,60,236),pau=(112,74,48),boca=(70,24,30),olho_l=(40,30,34),olho_r=(190,90,255)),dict(METAL,ferro=.4),dict(FOGO,gema=.5,olho_r=1.,turquesa=.2)
def cabeca_lobo(g,c):
    """cabeca inteira do lobo branco servindo de elmo: focinho sobre a testa, orelhas em pe, listra vermelha"""
    o=c.m((0,-.040,.285)); N=un(A(0,-1,-.16)); U=un(A(0,-.20,1)); k=.108; T.cabeca_fera(g,o,N,U,k,CABE,'pelt','pelt2','boca','olho_l',1,'osso',0,.10); q=lambda x,y,z:o+A(1,0,0)*x*k+U*y*k+N*z*k
    tufos(g,[q(0,.98,-.20),q(-.55,.80,-.22),q(.55,.80,-.22),q(-.95,.25,-.15),q(.95,.25,-.15),q(0,.45,-.30)],[A(0,.6,1),A(-.5,.6,.8),A(.5,.6,.8),A(-1,.4,.2),A(1,.4,.2),A(0,1,.1)],'pelt',.235,CABE,.115,21,(0,.75,-.70),.16,.026,cls=('pelt','pelt2','pelt'))
    for s in(-1,1): espinho(g,q(s*.64,.90,.16),q(s*.90,1.62,-.05),.20*k,'pelt3',CABE,4,None,.05)
    L=[(.0,1.02,-.42),(0,1.07,.10),(0,.93,.50),(0,.50,.78),(0,.34,1.05)]; w=(.10,.17,.15,.11,.05); P=[q(*p) for p in L]; V=[]; 
    for p,a in zip(P,w): V+=[p-A(a*k,0,0),p+(U*.7+N*.3)*.05*k,p+A(a*k,0,0)]
    V,F=grade(np.array(V).reshape(5,3,3)); f=F[0]; F=F if np.cross(V[f[1]]-V[f[0]],V[f[2]]-V[f[0]])@(U+N)>0 else [x[::-1] for x in F]; g.poe(V,F,'rubro',CABE)
    V,F=caixa6(q(0,.10,1.40),A(1,0,0)*.20*k,U*.13*k,N*.10*k); g.poe(V,F,'preto',CABE)
def ombro_ossos(g,l):
    n0,o,X,W=T.ombro(g,l)
    for i in(1,0): k,o1,X_,Z=T.cupula(g,l,A(.168,.160,.108)*(1-.04*i),'rubro','couro',28+15*i,(-.006+.040*i,0,.022-.048*i),(0,83),n=9,lb=.026,tom=1.-.08*i,quina=.88)
    for i,(t,f,e) in enumerate(((-34,40,(.55,-.25,.95)),(0,46,(.9,-.05,.62)),(34,52,(1.,.15,.28)))): a=k(f,t,.006); d=un(X*e[0]+A(0,e[1],e[2])); ossinho(g,a-d*.03,a+d*.185,.0205,W); n=un(a-o1); V,F=tubo([a+d*.035,a+d*.065],[.030,.030],6); g.poe(V,vira_(V,F),'couroe',W)
    for t in(-70,-45,-10,20,50): p=k(70,t,.004); d=un(p-o1); T.bola(g,p,d,.010,'osso',W,m=5)
    T.assenta(g,n0,l)
def bracal_dentes(g,l):
    s=1 if l=='l' else -1; a,b=JB['lowerarm_'+l],JB['hand_'+l]; W=K('lowerarm_'+l); cano(g,l,'ante',.30,.99,.014,'couro2',None)
    for i,(t,cl) in enumerate(((.34,'couro'),(.44,'rubro'),(.54,'osso2'),(.64,'couro'),(.74,'rubro'),(.84,'osso2'),(.95,'couro'))): volta(g,a+(b-a)*t,b-a,.030,cl,.011,.016+.003*(i%2),11,W,inc=.008*(1 if i%2 else -1))
    for t,an,h in((.40,-70,.075),(.56,-85,.085),(.72,-70,.075),(.88,-85,.062),(.50,140,.065),(.70,150,.065)): p,d=T.no_membro(g,l,'ante',t,an,.018); espinho(g,p,p+d*h-A(s*.030,0,0),.018,'osso',W,5,p+d*h*.6+A(s*.01,0,0),.06)
def cajado_lobo(g):
    P=haste(g,[(.012,0,ZB+.16),(-.012,.005,-.92),(.010,-.005,-.64),(-.010,.004,-.36),(.006,0,-.12),(0,0,.02),(-.006,0,.22),(.0,0,.44)],[.024,.027,.030,.030,.029,.029,.034,.044],'pau',no_=.08)
    V=np.array([(0,0,ZB-.03),(.046,0,ZB+.13),(0,-.026,ZB+.12),(-.046,0,ZB+.13),(0,.026,ZB+.12),(0,0,ZB+.24)]); g.poe(V,vira_(V,[(0,1,2),(0,2,3),(0,3,4),(0,4,1),(5,2,1),(5,3,2),(5,4,3),(5,1,4)]),'couro',AL,[1.1,.8]*4)
    for z in(-.90,-.70,-.48,-.26,.16,.34): xis(g,z,'rubro' if z!=.34 else 'couro',.037+.012*max(0,z),.046,float(np.interp(z,P[:,2],P[:,0])))
    n=un(A(.55,-1,.05)); c0=A(0,0,.690); X=un(np.cross((0,0,1),n))
    for s in(-1,1): T.chifre(g,[c0+X*s*.030-A(0,0,.26)+n*.0,c0+X*s*.085-A(0,0,.215)+n*.045,c0+X*s*.105-A(0,0,.11)+n*.085,c0+X*s*.070-A(0,0,.0)+n*.110],.036,'osso',AL,m=8,n=6); T.chifre(g,[c0+X*s*.03-A(0,0,.22)-n*.02,c0+X*s*.075-A(0,0,.15)-n*.06,c0+X*s*.060-A(0,0,.03)-n*.07],.028,'osso',AL,m=6,n=6)
    haste(g,[(0,0,.42),tuple(-n*.045+A(0,0,.54)),tuple(-n*.055+A(0,0,.66)),tuple(-n*.030+A(0,0,.73))],[.046,.040,.038,.03],'pau'); T.cabeca_fera(g,c0+A(0,0,.050)-n*.045,n+A(0,0,.10),(0,0,1),.098,AL,'osso','osso2','boca','olho_r',1,'osso',0,.72)
    o=c0+n*.066-A(0,0,.055); V,F=tubo([o-A(0,0,.085),o-A(0,0,.040),o+A(0,0,.030),o+A(0,0,.075)],[.014,.056,.052,.020],6); g.poe(V,vira_(V,F),'gema',AL,[(1.25,.75,1.05,.9,.7,1.15)[i%6] for i in range(len(F))])
    for x,l_ in((-.105,.13),(.110,.17)): corda(g,[(x*.35,0,.43),(x,-.02,.40),(x,-.02,.40-l_*.55)],.007,'couro',AL,4); dente_(g,(x,-.02,.40-l_*.55),AL,.095,.020,'couro')
# ---------------------------------------------------------------- alcateia
def bruh():
    zb=.42; g=corpo(lambda x,y,z,a:a>.33 or (z>ZN-.02 and a<.16),[perna(zb)]); c=rosto(g,anel_='aco'); maos(g); mt=Manto(g,.185,.008,12)
    calca_(g,zb,'couroe',bufa=.5,zt=.50,folga=.008,zmax=.50); T.cano_bota(g,zb,'couroe',.016)
    for l in 'lr':
        sp=T.sapato(g,l,'ferro2','sola2',dentes=0); T.cravos_pe(g,sp,l,'aco',((0,-.165,.070),(.046,-.135,.060),(-.046,-.135,.060))); T.tira_pe(g,sp,l,-.055,'aco',.036,.03)
        T.placa_m(g,l,'canela',(.10,.36,.62,.84),(84,74,66,80),(.040,.032,.030,.038),'rubro','aco',0,v0=-.08,v1=.06,lb=.032,quina=.014); T.greva_atras(g,l,'couroe','aco'); M=fixo(T.no_membro(g,l,'canela',.34,0,.050)[0],(0,-1,0),(0,0,1),K('calf_'+l)); est(g,M,0,0,losango(.026,.036),'aco',.016); cano(g,l,'canela',.90,1.0,.030,'aco',None,m=1)
    tunica(g,'couroe',.016); manga(g,.24,.365,'couroe',.020,.008,.36); M=peito(g,.020); chapa(g,M,[(-.075,ZN-.10),(.075,ZN-.10),(.062,ZC+.05),(-.062,ZC+.05)],'rubro',.008); [risco(g,M2(M,.008),[(s*.078,ZN-.08),(s*.064,ZC+.05)],.020,'aco',.008) for s in(-1,1)]
    for z in(ZP-.07,ZP-.14): risco(g,M2(M,.006),[(-.16,z+.05),(0,z-.03),(.16,z+.05)],.022,'aco',.010)
    D=dorso(g,.030); [risco(g,D,[(-.16,z+.05),(0,z-.04),(.16,z+.05)],.026,'aco',.010) for z in(ZP+.06,ZP-.05)]
    # panos vermelhos de barra de aco
    trapo(mt,20,340,lambda a:.33-.05*(abs(a-180)<60),'rubroe',.0,None,.03,10,3,m=7)
    for s in(-1,1):
        P=mt.pano(*((22,80) if s>0 else (-80,-22)),lambda a:.40+.09*(1-(abs(a)-22)/58)-.0,'rubro',.016,'aco',.030,9.67,7,leva=.02); M_=P.M(s*48); risco(g,M_,[(-s*.07,.58),(-s*.02,.50),(s*.055,.53)],.018,'aco',.007); risco(g,M_,[(-s*.03,.64),(s*.03,.58)],.014,'aco',.006); mt.pano(*((84,178) if s>0 else (-178,-84)),lambda a:.37+.06*abs(Co(rad((abs(a)-84)*1.9))),'rubro',.016,'aco',.030,11.75,7,lados='be' if s>0 else 'bd')
        mt.pano(s*18.5-4,s*18.5+4,lambda a:.44+.010*abs(a-s*18.5),'couroe',.034,'aco',.014,4,7)
    # penas negras em camadas e pelo dourado na cintura
    for z,o,sd in((ZC-.215,.036,3),(ZC-.125,.046,4)):
        for s in(-1,1): pelos_mt(mt,min(s*30,s*172),max(s*30,s*172),z,'pena',.150,o,10,.078,sd+s,cls=('pena','pena2'),abre=.18)
    for s in(-1,1): pelos_mt(mt,min(s*34,s*150),max(s*34,s*150),ZC-.045,'pelo',.165,.056,8,.072,7+s,cls=('pelo','negro','pelo2'),abre=.45)
    # avental central e cabeca de lobo
    Tb=mt.pano(-13,13,lambda a:.245+.008*abs(a),'rubro',.056,'aco',.030,6.5,8,h=.010); M=Tb.M(0); T2=mt.pano(-11,11,lambda a:.535+.009*abs(a),'rubro',.076,'aco',.024,5.5,5,h=.008); est(g,T2.M(0),0,.70,losango(.030,.050),'aco',.018); est(g,T2.M(0),0,.70,losango(.014,.026),'ferro2',.026)
    for s in(-1,1): risco(g,M,[(s*.008,.33),(s*.040,.355),(s*.052,.40),(s*.040,.435)],.016,'aco',.006,n=2); risco(g,M,[(0,.315),(s*.0,.40)],.014,'aco',.006)
    cinto(g,ZC+.006,.075,'couro2',.016,.028); cinto(g,ZC+.050,.018,'aco',.014,.034); cinto(g,ZC-.038,.018,'aco',.014,.038); W={'pelvis':.85,'spine_01':.15}
    for s in(-1,1):
        mt.pano(s*58-24,s*58+24,lambda a:ZC-.115+.0016*abs(a-s*58)-.03*(1-abs(a-s*58)/24),'rubro',.064,'aco',.026,12,3,h=.009); [T.bola(g,*((lambda q:(q[0],q[1]))(no_mt(mt,s*a_,ZC-.060,.072))),.014,'aco',mt.w(s*a_,ZC-.06),m=6) for a_ in(48,68)]
        cadeia(g,[no_mt(mt,s*25,ZC-.03,.080)[0],no_mt(mt,s*25,ZC-.17,.095)[0],no_mt(mt,s*25,ZC-.30,.105)[0]],'aco',mt.w(s*25,ZC-.16),.056,.0105); p,_,w=no_mt(mt,s*25,ZC-.335,.108); cristal(g,p,.020,.046,'aco',w)
    o=noC(g,centro(g,ZC+.012),(0,-1,0),.070); T.cabeca_fera(g,o,(0,-1,-.10),(0,0,1),.092,W,'ferro','ferro2','boca','olho_f',1,'osso',0,.35); [folha(g,o+A(s*.07,-.02,z),A(s*1.,-.1,e),A(0,-1,0),.085,.034,'aco' if k%2 else 'ferro',W,.15) for s in(-1,1) for k,(z,e) in enumerate(((.045,.55),(.005,.0),(-.040,-.55)))]
    M=capuz(g,c,'rubroe','aco','negro',tomba=.055,ponta_=.92,lb=.022); risco(g,M,[(0,.238),(.006,.28),(.014,.325)],.014,'aco',.006)
    for s in(-1,1): risco(g,M,[(s*.008,.262),(s*.045,.280),(s*.022,.305)],.012,'aco',.006); risco(g,M,[(s*.070,.215),(s*.100,.195),(s*.112,.15)],.012,'aco',.006)
    for l in 'lr': ombro_machado(g,l); bracal_aco(g,l)
    for s in(-1,1): q=A(s*.165,-.215,ZP+.090); W_={'spine_03':.85,'clavicle_'+('l' if s>0 else 'r'):.15}; placa(g,q,(s*.3,-1,.1),(0,0,1),.052,.064,'ferro','aco',LOSANGO,.016,W_); est(g,fixo(q+A(s*.006,-.020,0),(s*.3,-1,.1),(0,0,1),W_),0,0,losango(.020,.030),'aco',.016); cadeia(g,[q-A(0,-.0,.05),q-A(0,-.004,.15),q-A(0,-.006,.25)],'aco',{'spine_03':.8,'spine_02':.2},.056,.0105)
    cajado_alcateia(g); chama_lobo(g)
    return g,dict(BASE,**PELE,**ROXO,rubro=(142,22,30),rubroe=(96,18,28),aco=(160,156,170),ferro=(132,130,144),ferro2=(92,88,100),sola2=(70,66,76),couroe=(66,50,48),couro2=(54,44,46),pena=(70,62,72),pena2=(54,48,58),pelo=(222,178,104),pelo2=(176,130,80),negro=(44,38,46),boca=(96,18,26),olho_f=(255,196,40),gema=(168,70,246),fogo5=(70,20,140)),dict(METAL,aco=.7,ferro=.6,ferro2=.5,sola2=.4),dict(FOGO,olho_f=1.,gema=.55,fogo5=1.)
def ombro_machado(g,l):
    """placas vermelhas de aco, crista de machado atras, pelo por baixo"""
    n0,o,X,W=T.ombro(g,l); tt=np.linspace(0,360,14)[:-1]
    for i in(1,0): k,o1,X_,Z=T.cupula(g,l,A(.184,.174,.116)*(1-.05*i),'rubro','aco',24+16*i,(-.006+.040*i,0,.026-.048*i),(0,82),n=9,lb=.034,tom=1.-.07*i,quina=.80)
    pelos(g,[k(84,t,-.014)+X*.022-A(0,0,.03) for t in tt],[un((k(84,t)-o1)*A(1,1,0)) for t in tt],'pelo',.155,W,.066,6); pelos(g,[k(84,t+12,-.012)+X*.016-A(0,0,.01) for t in tt],[un((k(84,t)-o1)*A(1,1,0)) for t in tt],'negro',.120,W,.066,7)
    for f,t,h in((60,-8,.085),(50,-52,.065),(50,42,.065)): a=k(f,t); T.cravo(g,a,a-o1,.032,h,'aco',W,4)
    b=k(14,120)-Z*.02; C=[(-.055,-.01),(.060,-.01),(.050,.055),(.085,.115),(.165,.165),(.090,.185),(.005,.215),(-.085,.265),(-.055,.17),(-.060,.08)]; asa_plana(g,C,b+X*.01,X,A(0,.12,1),A(0,-1,.12),'rubro','aco',W,.010,.024)
    for x,z in((-.005,.045),(.0,.105)):
        for e in(-1,1): T.bola(g,b+X*(.01+x)+A(0,-e*.012+.1*z,z),(0,-e,.1),.013,'aco',W,m=6)
    T.assenta(g,n0,l)
def bracal_aco(g,l):
    s=1 if l=='l' else -1; a,b=JB['lowerarm_'+l],JB['hand_'+l]; W=K('lowerarm_'+l); cano(g,l,'ante',.16,.98,.014,'couroe',None); T.placa_m(g,l,'ante',(.14,.40,.70),(70,74,66),(.036,.030,.030),'rubro','aco',70,v0=-.08,lb=.028,quina=.010)
    for t,o in((.24,.040),(.72,.026),(.90,.022)): cano(g,l,'ante',t,t+.10,o,'aco',None,m=1)
    for an in(40,100): p,d=T.no_membro(g,l,'ante',.48,an,.040); T.cravo(g,p,d,.020,.040,'aco',W,4)
    if l=='r':   # pele que pende do antebraco, cai sempre para baixo (osso sol2)
        P=[T.no_membro(g,l,'ante',t,an,.008)[0] for t,an in((.20,-70),(.32,-105),(.44,-70),(.56,-105),(.66,-75),(.38,-85),(.52,-85))]; tufos(g,P,[A(0,-1 if i%2==0 else 1,.1) for i in range(7)],'pelo',.19,K('sol2'),.066,4,(.10,0,-1),.12,cls=('negro','pelo','negro','pelo2'))
def cajado_alcateia(g):
    haste(g,[(0,0,-.98),(0,0,-.5),(0,0,.38)],.0285,'rubro',n=8); volta_c(g,-.86,'ferro2',.033,.18); volta_c(g,0,'rubroe',.031,.16)
    for z in(-.97,-.74,-.60,-.54,-.36,-.22,-.16,.13,.19,.34): V,F=tubo([(0,0,z-.022),(0,0,z-.006),(0,0,z+.006),(0,0,z+.022)],[.032,.046,.046,.032],6); g.poe(V,vira_(V,F),'aco',AL,[1.1 if i%2 else .85 for i in range(len(F))])
    for s in(-1,1): lamina(g,[(s*.0,ZB+.30),(s*.040,ZB+.26),(s*.088,ZB+.27),(s*.062,ZB+.20),(s*.058,ZB+.13),(s*.030,ZB+.03),(0,ZB-.04)],[(0,z) for z in(ZB+.24,ZB+.22,ZB+.20,ZB+.17,ZB+.12,ZB+.02,ZB-.05)],.022,'aco','ferro','arma_l',.45)
    [gema(g,fixo((0,-e*.020,ZB+.17),(0,-e,0),(0,0,1),AL),0,0,.022,.036,'gema','aco',.022) for e in(1,-1)]
    # pescoco, cabeca de lobo, laminas de machado, cristal
    V,F=tubo([(0,0,.34),(0,0,.42),(0,0,.50),(0,0,.66)],[.034,.056,.044,.050],6); g.poe(V,vira_(V,F),'ferro2',AL); [placa(g,(0,-e*.046,.420),(0,-e,0),(0,0,1),.036,.056,'ferro2','aco',LOSANGO,.014,AL) for e in(1,-1)]
    T.cabeca_fera(g,(0,-.010,.610),(0,-1,-.12),(0,0,1),.084,AL,'ferro','ferro2','boca','olho_f',1,'osso',0,.38); [folha(g,A(s*.060,-.045,.61+z),A(s*.9,-.1,e),A(0,-1,0),.080,.034,'aco' if k%2 else 'ferro',AL,.15) for s in(-1,1) for k,(z,e) in enumerate(((.045,.55),(.0,.0),(-.045,-.6)))]
    for s in(-1,1):
        C=[(.045,.640),(.110,.655),(.130,.735),(.190,.800),(.232,.690),(.222,.585),(.165,.480),(.140,.545),(.095,.570),(.045,.560)]; asa_plana(g,[(s*x,z) for x,z in C],(0,.006,0),(1,0,0),(0,0,1),(0,1,0),'rubro','aco',AL,.010,.026)
        cadeia(g,[(s*.145,0,.535),(s*.150,-.004,.44),(s*.150,-.004,.36)],'aco',AL,.050,.0095); cristal(g,(s*.150,-.004,.325),.018,.040,'aco')
    V,F=tubo([(0,0,.690),(0,0,.735),(0,0,.755)],[.046,.056,.042],6); g.poe(V,vira_(V,F),'aco',AL); V,F=tubo([(0,0,.735),(0,0,.80),(0,0,.86),(0,0,.965)],[.024,.050,.044,.003],6); g.poe(V,vira_(V,F),'gema',AL,[(1.25,.75,1.05,.9,.7,1.15)[i%6] for i in range(len(F))])
def chama_lobo(g):
    """a chama desta skin tem forma de lobo uivando"""
    chama(g,(0,0,-.005),.26,seed=2); n=un(A(.62,-.62,.62)); o=A(-.005,.0,.205); T.cabeca_fera(g,o,n,(-.25,.25,1),.060,AR,'fogo2','fogo3','fogo4','fogo4',1,'fogo4',0,.42)
    for x,y,z,l_ in((-.045,.035,.20,.16),(-.055,.010,.15,.15),(-.030,.055,.14,.15),(.0,.055,.18,.13)): lingua(g,[(x*.5,y*.5,z-.06),(x,y,z),(x*1.9,y*1.9,z+l_*.35),(x*2.1,y*2.1,z+l_*.75)],.034,('fogo2','fogo1','fogo5'),AR,perfil=(.6,1.,.8,.05))
_N=('bru0','bru','brun','bruc','brue','brul','bruh')
SKINS={k:globals()[k] for k in _N if k in globals()}
