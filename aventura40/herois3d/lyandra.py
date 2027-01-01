"""Lyandra, paladina elfa do sol. python3 heroi.py lyandra [skins]"""
from lyandra_base import *
def medidas(): J=juntas(RACA); return J,J['spine_01'][2]-.030   # altura do cinto
def membros(C,J):
    """parte do corpo por face: T tronco, B braco, A antebraco, P perna"""
    r=[]
    for x,y,z in C: a=abs(x); r.append('A' if a>J['lowerarm_l'][0] and z>1.3 else 'B' if a>J['upperarm_l'][0]-.03 and z>1.38 else 'T' if z>J['pelvis'][2]-.02 else 'P')
    return r
def lya0():
    J,zc=medidas(); zb=.47; zv=J['spine_03'][2]+.045; xm=J['upperarm_l'][0]+.155; zt=J['spine_03'][2]+.02
    g=GL(RACA,cache='lya',cortes=[alt(zc),alt(zc+.03),perna(zb)]+braco(xm)+vcorte(zv,1.9)+vcorte(zt-.02,1.10)+vcorte(zt+.03,.5,1)+braco(.150))
    V_=lambda C:(C[:,1]<.02)&(C[:,2]>zv+1.9*np.abs(C[:,0]))
    def cl(C):
        v=V_(C); return ['' if (p=='T' and z>zc-.02 and z<1.56 and not q) or (p=='B' and abs(x)<xm-.03) else 'pele' if p=='T' and z>zc else 'malha' for (x,y,z),p,q in zip(C,membros(C,J),v)]
    g.nu(cl); c=rosto_padrao(g); [mao(g,l,'punho','luva') for l in 'lr']
    # camisa vermelha: tronco de cima e mangas curtas
    R=g.casca(lambda C:(np.abs(C[:,0])<xm)&(C[:,2]>zt-.12)&(C[:,2]<J['neck_01'][2]+.012)&~V_(C),lambda V:.007+.016*sm((np.abs(V[:,0])-xm+.10)/.10),'pano')
    for l in 'lr':
        s=1 if l=='l' else -1; a=J['upperarm_'+l]
        for i in range(10): t=TAU*(i+.5)/10; d=A(0,Co(t),S(t)); p=g.c.raio(A(s*(xm-.020),a[1],a[2]),d,.0285,mx=.2)[0]; V,F=caixa6(p,np.cross(d,(1,0,0))*.012,A(.005,0,0),d*.002); g.poe(V,F,'linha',{'upperarm_'+l:1.})
    colar(g,(0,.010,J['neck_01'][2]+.018),(0,-.22,1),.062,'pano',.010,.010,14,{'spine_03':.5,'neck_01':.5},(-62,242),.066); colar(g,(0,.006,J['neck_01'][2]+.036),(0,-.22,1),.010,'linha',.014,.010,14,{'spine_03':.5,'neck_01':.5},(-60,240),.066)
    for s in(-1,1): P=[noC(g,(s*(.016+.50*(z-zv)),0,z),(s*.0001+s*.3*(z-zv),-1,0),.012) for z in np.linspace(zv+.005,zv+.115,4)]; V,F=fita(P,[(0,-1,.2)]*4,[(1,0,.3*s)]*4,.009,.003); g.poe(V,F,'linha')
    # corselete de couro com cadarco
    cor=lambda C:np.where(C[:,1]<.02,C[:,2]<zt-.02+1.10*np.abs(C[:,0]),C[:,2]<zt+.03+.5*np.abs(C[:,0]))&(np.abs(C[:,0])<.150)&(C[:,2]>zc)
    R=g.casca(cor,.017,lambda c:'couro' if abs(c[0])>.085 or c[1]>0 else 'couroc'); debrum(g,R,'bordac',.016,.006,lambda P:P[:,2]>zc+.05)
    Z=np.linspace(zt-.035,zc+.045,7); P=[noC(g,(0,0,z),(0,-1,0),.0165) for z in np.r_[Z[0]+.012,Z]]; V,F=fita(P,[(0,-1,0)]*8,[(1,0,0)]*8,.034,.004); g.poe(V,F,'escuro')
    for s in(-1,1): P=[noC(g,(s*.020,0,z),(s*.02,-1,0),.018) for z in np.linspace(zt+.00,zc+.03,8)]; V,F=fita(P,[(0,-1,0)]*8,[(1,0,0)]*8,.012,.006); g.poe(V,F,'bordac')
    for a,b in zip(Z[:-1],Z[1:]):
        for s in(-1,1): P=[noC(g,(x,0,a+(b-a)*t),(x*.2,-1,0),.025) for x,t in((-.022*s,.05),(0,.5),(.022*s,.95))]; V,F=fita(P,[(0,-1,0)]*3,[(0,0,1)]*3,.011,.005); g.poe(V,F,'bordac',None,1.1)
    # alcas e ombreiras com dois cravos
    for l in 'lr':
        s=1 if l=='l' else -1; correia(g,[(s*.085,-.13,zt+.075),(s*.095,-.09,1.555),(s*.100,.02,1.60),(s*.095,.10,1.54),(s*.085,.12,1.46)],.046,'couro',.010,.014,4,de=(s*.085,.01,1.44))
        o,X,Z_,Rs=ombreira(g,l,1,(.128,.120,.088),'couro','bordac',lb=.020,inc=22,ph=(0,86),off=(.0,-.004,.006)); m=RACA['m']**.6
        for t in(-62,-34): f=rad(46); q=o+X*Co(rad(t))*S(f)*.128*m+A(0,1,0)*S(rad(t))*S(f)*.120*m+Z_*Co(f)*.088*m; botao(g,q,q-o,.015,'metal',{'clavicle_'+l:.62,'upperarm_'+l:.38})
        a,b=J['lowerarm_'+l],J['hand_'+l]
        for i in range(4): t=.34+.165*i; volta(g,a+(b-a)*t,b-a,.050,'couroc' if i%2 else 'couro',.010+.003*(3-i)/3,.006+.003*(i==0),10,{'lowerarm_'+l:1.},inc=.008*(1 if i%2 else -1))
        # botas
        g.casca(lambda C:(C[:,2]<zb)&(C[:,2]>.12)&(C[:,0]*s>0),.013,'bota'); sapato_(g,l,'bota'); a,b=J['calf_'+l],J['foot_'+l]; cano(g,l,'canela',(a[2]-zb-.035)/(a[2]-b[2]),(a[2]-zb+.075)/(a[2]-b[2]),.024,'couroc','bordac',.012,abre=.010)
        volta(g,a+(b-a)*.80,(0,0,1),.024,'bota',.008,.014,10,{'calf_'+l:1.},inc=.008,tom=1.12); volta(g,a+(b-a)*.90,(0,.2,1),.022,'bota',.008,.016,10,{'calf_'+l:.7,'foot_'+l:.3},inc=-.006,tom=.9)
    # saia vermelha aberta na frente, abas de couro, cinto
    Rr,W=saia(g,zc+.005,lambda a:.285,'pano',None,abre=.075,ang=(7,353),n=22,m=4,off=.012,pregas=.004,np_=11); costura(g,Rr,W,.45,lados=((0,1),(-1,-2)))
    for an in(-64,64,180): R,W=saia(g,zc+.010,lambda a,an=an:.165-.02*(abs(a-an)>25),'couro',None,abre=.060,ang=(an-44,an+44),n=6,m=3,off=.026,coxa=.45); beira(g,R,W,'bordac',.018,.004)
    cinto(g,zc+.006,.050,'couroe',.013,.016); cinto(g,zc+.030,.010,'bordac',.015,.016); cinto(g,zc-.018,.010,'bordac',.015,.016)
    q=noC(g,centro(g,zc+.006),(0,-1,0),.034); W=pesa(g,q)
    for d,w,h in(((0,0,.034),.044,.008),((0,0,-.034),.044,.008),((-.037,0,0),.008,.038),((.037,0,0),.008,.038),((-.014,-.002,0),.022,.005)): g.poe(*caixa6(q+A(*d),(w,0,0),(0,.008,0),(0,0,h)),'metal',W)
    # espada simples e escudo da fenix
    e=Espada(g,[(.075,.044),(.50,.040),(.77,.033),(.92,.001)],.013); e.braco([(0,.070),(.050,.068),(.100,.086),(.124,.122)],[.018,.016,.013,.004],[.019,.016,.012,.004]); e.est((0,.072),losango(.026,.022),'metal',.012,.004)
    k=Escudo(g,[(0,.352),(.110,.300),(.222,.215),(.226,.090),(.210,-.035),(.175,-.160),(.112,-.285),(0,-.405)],'esc','ferro',.040,.050)
    for x in(-.15,-.10,-.05,.05,.10,.15): z0=.27-abs(x)*.55; z1=-.34+abs(x)*1.35; k.rel([(x-.0022,z0),(x+.0022,z0),(x+.0022,z1),(x-.0022,z1)],'escl',.0012)
    k.rel(FEN,'ouro',.010,k=1.10)
    for (x,z),(a,b) in zip(k.R,k.I): botao(g,k.M((x+a)/2,(z+b)/2,.020)[0],(0,1,0),.0125,'fio',AL)
    return g,cores(malha=(74,62,72),luva=(58,48,56),pano=(178,32,36),couro=(132,76,42),couroc=(160,94,52),couroe=(112,62,34),bordac=(196,122,66),escuro=(48,36,40),bota=(142,80,44),esc=(160,28,30),escl=(96,16,22),ouro=(246,178,44),ferro=(128,120,124)),dict(metal=.8,ferro=.55,aco=.75,fio=.8),{}
def corpo_g(cortes,classe):
    """corpo com a roupa de baixo pintada: classe(x,y,z,parte)->nome ou '' """
    J,zc=medidas(); g=GL(RACA,cache='lya',cortes=cortes); g.nu(lambda C:['' if y>.055 and .87<z<zc and abs(x)<.3 else 'pele' if p=='T' and z>J['neck_01'][2]+.012 and abs(x)<.09 else classe(x,y,z,p) for (x,y,z),p in zip(C,membros(C,J))]); return g
def asas_f(z): return dict(asas=z)
def coxa_placa(g,l,cl,barra,t0=.30,t1=.74): cano(g,l,'coxa',t0,t1,.014,cl,barra,.020,n=12,m=2)
def fralda(g,zc,an,la,cp,cl,barra='metal',off=.030,abre=.07,n=5,m=3,lb=.018,ponta=.03,coxa=.5,canela=0.):
    """aba rigida ou pano no quadril, com moldura"""
    R,W=saia(g,zc,lambda a:cp-ponta*(abs(a-an)/la)**2,cl,None,abre=abre,ang=(an-la,an+la),n=n,m=m,off=off,coxa=coxa,canela=canela); barra and beira(g,R,W,barra,lb,.005); return R,W
def penteado_preso(g,brinco=('metal','metal')):
    """cabelo puxado para o alto (eclipse e asa): coroa estreita embaixo"""
    c=Cabeca(g); c.rosto(); c.orelhas(brinco)
    def e(V): z=(V[:,2]-Z0)/S0; k=1-.34*sm((165-z)/130); V=V.copy(); V[:,0]*=k; V[:,1]=.016+(V[:,1]-.016)*k; return V
    c.solto(lambda n,P:n in(0,11,12),e)
    for s in(-1,1):
        c.fio([(s*12,92,214),(s*52,86,226),(s*88,52,204),(s*104,4,172),(s*92,-60,190),(s*30,-118,240)],[12,26,30,30,30,14],12); c.fio([(s*96,14,150),(s*92,-40,120),(s*70,-90,150),(s*24,-122,220)],[10,26,30,14],10,tons=(.84,1.,.9,.66))
        c.fio([(s*40,-104,60),(s*48,-122,130),(s*26,-126,230)],[16,34,16],10,tons=(.8,.98,.88,.64))
    return c
VERM=(176,28,38); OUROC=dict(metal=(232,176,58),ouro=(244,186,66))
def lya():
    """paladina do sol: placas vermelhas e douradas, tabardo preto com a fenix"""
    J,zc=medidas(); s3=J['spine_03'][2]; g=corpo_g([alt(zc),alt(s3+.095)]+braco(.158),lambda x,y,z,p:'' if p=='T' and zc+.03<z<1.50 else 'malha'); rosto_padrao(g); [mao(g,l,'punho','luva') for l in 'lr']
    torso(g,zc+.005,s3+.095,'verm',bico=.0); torso(g,s3+.06,1.60,'metal',None,.017,x=.115); gola(g,'metal','ouro',.070,20)
    for z,h in((s3-.105,.030),(s3-.165,.022)): volta(g,centro(g,z),(0,.0,1),h,'metal',.010,.017,20)
    M=no_peito(g,0,0,.020); relevo(g,[(-.058,s3-.045),(0,s3-.085),(.058,s3-.045),(.046,zc),(-.046,zc)],M,'rubro',.004,xs=(-.03,0,.03),zs=np.arange(zc+.04,s3-.03,.04)); relevo(g,[(-.045,s3-.058),(0,s3-.092),(.045,s3-.058),(.035,zc),(-.035,zc)],M,'preto',.008,xs=(-.02,0,.02),zs=np.arange(zc+.04,s3-.03,.04)); relevo(g,[(x*.30,z*.34+s3-.155) for x,z in FEN],M,'ouro',.013,xs=(0,),zs=(s3-.18,s3-.14))
    gema_corpo(g,0,s3+.035,.022,.030,'gema',off=.030)
    for l in 'lr':
        s=1 if l=='l' else -1; o,X,Z,Rs=ombreira(g,l,3,(.140,.128,.098),'verm','metal',desce=.046,lb=.026,inc=20,bico=.16,off=(0,0,.008)); W={'clavicle_'+l:.62,'upperarm_'+l:.38}
        for t,c in((-58,.10),(-20,.135),(20,.135),(58,.10)): a=rad(t); folha(g,o+Z*.070+(X*Co(a)*.8+A(0,1,0)*S(a))*.045,X*Co(a)*.75+A(0,1,0)*S(a)*.7+Z*.55,Z,c,.030,'metal',W,.02)
        braco_placa(g,l,'verm','metal',ponta_=('metal',.10),gema='gema'); coxa_placa(g,l,'verm','metal',.26,.72)
        a,b=J['thigh_'+l],J['calf_'+l]; volta(g,a+(b-a)*.50,(0,0,1),.022,'metal',.010,.018,12,{'thigh_'+l:1.}); perna_placa(g,l,.5,'verm','metal','metal','ouro',2,dict(cl='metal',barra='metal',gema='gema',w=.070,h=.100,asas=3),fr='metal',cll='verm')
    saia(g,zc-.01,lambda a:.80,'capa','metal',.016,.19,(68,292),16,6,.020,.45,.25,pregas=.012,np_=10)
    for an in(-62,62): fralda(g,zc,an,30,.20,'verm')
    for an in(-62,62): fralda(g,zc,an,27,.10,'metal',None,.040,.06)
    R,W=tabardo(g,zc-.01,.125,.150,.58,'preto','rubro',.020,ponta=.06,off=.034); M=no_pano(R,W); relevo(g,[(x*.50,z*.50+zc-.30) for x,z in FEN],M,'ouro',.006,xs=(0,),zs=np.arange(.5,1.1,.08))
    cinto(g,zc+.004,.050,'metal',.013,.022); gema_corpo(g,0,zc+.004,.030,.036,'gema',off=.046)
    e=Espada(g,[(.10,.052),(.16,.060),(.50,.054),(.74,.046),(.90,.001)],.015,lf=.30,volta_='rubro'); e.braco([(0,.085),(.055,.100),(.110,.082),(.150,.120)],[.026,.024,.020,.005],[.022,.019,.014,.004]); e.braco([(.030,.10),(.062,.145),(.058,.19)],[.018,.014,.004],[.018,.014,.004]); e.gema(.095,.026,.034)
    k=Escudo(g,[(0,.385),(.070,.325),(.215,.290),(.232,.110),(.200,-.060),(.195,-.160),(.085,-.290),(0,-.400)],'verm','metal',.046,.055); k.rel(FEN,'ouro',.012,k=.98,dz=-.015); k.gema(0,.300,.028,.040); k.gema(0,-.300,.022,.040)
    for s in(-1,1): k.est((s*.185,-.10),losango(.040,.070),'ouro',.030)
    return g,cores(malha=(58,46,54),luva=(52,42,48),verm=VERM,rubro=(206,34,40),preto=(40,34,40),capa=(162,22,46),gema=(255,196,70),**OUROC),dict(METAL,verm=.35,ouro=.8,fio=.8),dict(gema=.35)
def lyae():
    """guardia da estrela: azul-marinho, ouro e ciano"""
    J,zc=medidas(); s3=J['spine_03'][2]; g=corpo_g([alt(zc),alt(s3+.095)]+braco(.158),lambda x,y,z,p:'' if p=='T' and zc+.03<z<1.50 else 'malha'); rosto_padrao(g); [mao(g,l,'punho','luva') for l in 'lr']
    torso(g,zc+.005,s3+.095,'azul'); torso(g,s3+.06,1.60,'azul2',None,.017,x=.115); gola(g,'azul','metal',.078,26); M=no_peito(g,0,0,.020)
    for s in(-1,1):
        P=[noC(g,(s*x*.5,0,z),(s*x*.5,-.16,0),.020) for x,z in((.008,s3+.075),(.050,s3+.060),(.105,s3+.045),(.125,s3-.010),(.095,s3-.055),(.045,s3-.050),(.006,s3-.100))]; P=curva(np.array(P),2)[0]; V,F=fita(P,g.c.normal(P),np.cross(g.c.normal(P),np.gradient(P,axis=0)),.017,.008); g.poe(V,F,'metal')
        P=curva(np.array([noC(g,(s*x*.5,0,z),(s*x*.5,-.16,0),.020) for x,z in((.10,zc+.02),(.075,zc+.07),(.035,zc+.085),(.005,zc+.06))]),2)[0]; V,F=fita(P,g.c.normal(P),np.cross(g.c.normal(P),np.gradient(P,axis=0)),.014,.007); g.poe(V,F,'metal')
    volta(g,centro(g,s3-.125),(0,0,1),.020,'metal',.009,.017,20); gema_corpo(g,0,s3+.085,.024,.036,'gema',off=.026)
    for l in 'lr':
        s=1 if l=='l' else -1; W={'clavicle_'+l:.62,'upperarm_'+l:.38}; ombreira(g,l,2,(.128,.120,.088),'azul','metal',desce=.040,lb=.018,inc=18); asa_ombro(g,l,[(74,.150,5,-80,80,-.10),(50,.150,5,-72,72,.18),(26,.135,4,-58,58,.50)],'azul',.040,W,cls=['metal','metal','metal'],r=(.118,.110,.088)); asa_ombro(g,l,[(76,.128,5,-80,80,-.08),(52,.128,5,-72,72,.20),(28,.114,4,-58,58,.52)],'azul2',.029,W,r=(.130,.122,.099))
        q=g.J['upperarm_'+l]+A(-s*.055,-.090,.045); gema_corpo(g,0,0,.018,.026,'gema',W={'spine_03':.5,'clavicle_'+l:.5},o=q,d=(s*.25,-1,.25))
        braco_placa(g,l,'azul','metal',ponta_=('metal',.09)); perna_placa(g,l,.5,'azul','metal','azul','metal',2,dict(cl='azul2',barra='metal',gema=None,w=.066,h=.105),cll='metal',fr='metal')
        fralda(g,zc,s*112,45,.66,'azul','metal',.018,.17,7,6,.018,-.06,.45,.25)
        for i,(cp,an,la) in enumerate(((.34,66,34),(.235,64,33),(.125,62,32))): fralda(g,zc+.005,s*an,la,cp,'azul2' if i%2 else 'azul','metal',.024+.010*i,.085,5,3,.018,.075)
        gema_corpo(g,0,0,.018,.028,'gema',W={'pelvis':.7,'thigh_'+l:.3},o=g.c.raio(centro(g,zc-.055),(s*.95,-.75,0),.078)[0],d=(s*.95,-.75,.1))
    fralda(g,zc,180,26,.62,'azul2','metal',.016,.17,5,6,.018,-.06,.4,.25)
    R,W=tabardo(g,zc-.01,.120,.170,.64,'azul','metal',.018,ponta=.10,off=.046); M=no_pano(R,W); zs=np.arange(.4,1.1,.07)
    estrela(g,(0,zc-.24),pontas(8,.062,.020,alt=.038),M,'ouro',.010); relevo(g,[(-.006,zc-.28),(.006,zc-.28),(.003,zc-.50),(-.003,zc-.50)],M,'ouro',.005,zs=zs)
    for s in(-1,1): relevo(g,[(s*x,zc+z) for x,z in((.008,-.38),(.030,-.365),(.055,-.325),(.066,-.275),(.070,-.335),(.060,-.375),(.044,-.400),(.026,-.415),(.008,-.415))],M,'ouro',.006,zs=zs); relevo(g,[(s*x,zc+z) for x,z in((.006,-.60),(.030,-.575),(.055,-.53),(.050,-.575),(.030,-.615),(.006,-.645))],M,'ouro',.005,zs=zs)
    cinto(g,zc+.004,.042,'metal',.013,.030); gema_corpo(g,0,zc+.004,.032,.048,'gema',off=.054)
    e=Espada(g,[(.11,.058),(.17,.046),(.20,.066),(.62,.066),(.76,.062),(.93,.001)],.016,lf=.36); e.rel([(-.014,.20),(.014,.20),(.011,.72),(0,.76),(-.011,.72)],'ferro',.003); e.braco([(0,.080),(.060,.098),(.120,.088),(.170,.060),(.150,.030)],[.028,.026,.022,.015,.004],[.024,.020,.016,.010,.004]); e.est((0,.14),[(0,.10),(.050,.0),(.03,-.05),(-.03,-.05),(-.050,.0)],'metal',.020,.002); e.gema(.098,.026,.038)
    k=Escudo(g,[(0,.400),(.085,.365),(.170,.290),(.222,.180),(.232,.060),(.212,-.080),(.165,-.215),(.090,-.335),(0,-.430)],'azul','metal',.032,.065)
    for s in(-1,1): k.rel([(s*x,z) for x,z in((.006,-.10),(.050,-.03),(.110,.02),(.192,.045),(.192,.030),(.115,.0),(.058,-.055),(.014,-.14),(.014,-.30),(.004,-.30))],'ouro',.008); k.rel([(s*x,z) for x,z in((.04,.30),(.10,.24),(.16,.19),(.165,.175),(.10,.215),(.045,.265))],'ouro',.006)
    k.est((0,.095),pontas(8,.135,.040,alt=.095),'ouro',.026); k.gema(0,.318,.026,.046); k.gema(0,-.335,.020,.038)
    return g,cores(malha=(52,48,82),luva=(46,42,74),azul=(36,66,132),azul2=(48,84,160),gema=(60,216,240),**OUROC),dict(METAL,azul=.30,azul2=.35,ouro=.8,fio=.8),dict(gema=.45)
def lyac():
    """carmesim: preto, vermelho, barriga de fora, penas no ombro"""
    J,zc=medidas(); s3=J['spine_03'][2]; zu=s3-.100; zq=.80; B_=J['upperarm_l'][0]+.17
    g=corpo_g([alt(zc),alt(zu),alt(s3+.095),perna(zq)]+braco(.158)+braco(B_),lambda x,y,z,p:('' if zu+.03<z<1.50 else 'preto' if z>zu else 'pele' if z>zc-.01 else 'preto') if p=='T' else 'preto' if p=='B' and abs(x)<B_ else 'pele' if p in 'BA' else 'pele' if z>zq else 'preto'); rosto_padrao(g); [mao(g,l,'punho','luva') for l in 'lr']
    torso(g,zu,s3+.095,'preto',bico=.0,lb=.016); torso(g,s3+.06,1.60,'preto',None,.017,x=.115); gola(g,'preto','verm',.066,26); volta(g,centro(g,zu+.018),(0,0,1),.012,'verm',.010,.018,20)
    M=no_peito(g,0,0,.018); relevo(g,[(x*.44,z*.34+s3+.005) for x,z in FEN],M,'verm',.008,xs=(-.03,0,.03),zs=(s3-.03,s3+.02)); gema_corpo(g,0,s3+.090,.018,.028,'gema',off=.026)
    for l in 'lr':
        s=1 if l=='l' else -1; W={'clavicle_'+l:.62,'upperarm_'+l:.38}; volta(g,J['upperarm_'+l]+A(s*.155,0,0),(1,0,0),.030,'metal',.008,.010,12,{'upperarm_'+l:1.}); volta(g,J['upperarm_'+l]+A(s*.120,0,0),(1,0,0),.050,'preto',.010,.010,12,{'upperarm_'+l:1.})
        asa_ombro(g,l,[(84,.200,5,-75,75,-.35),(64,.250,5,-70,70,-.05),(42,.260,5,-62,62,.22)],'verm',.046,W,cls=['rubro','preto','verm'],r=(.108,.102,.082)); ombreira(g,l,1,(.120,.112,.096),'preto','metal',lb=.022,inc=16,ph=(0,62),off=(-.008,0,.008))
        braco_placa(g,l,'preto','verm',.24,.96,ponta_=('verm',.12)); a,b=J['lowerarm_'+l],J['hand_'+l]; volta(g,a+(b-a)*.60,(1,0,0),.024,'verm',.010,.014,10,{'lowerarm_'+l:1.},inc=.012)
        g.casca(lambda C:(C[:,2]<zq)&(C[:,2]>.14)&(C[:,0]*s>0)&(np.abs(C[:,0])<.34),.008,'preto'); a,b=J['thigh_'+l],J['calf_'+l]; WT={'thigh_'+l:1.}
        volta(g,(a[0],a[1],zq-.008),(0,0,1),.030,'verm',.010,.010,14,WT); volta(g,(a[0],a[1],zq-.030),(0,0,1),.012,'metal',.011,.010,14,WT)
        V,F=fita([g.c.raio((a[0],a[1],z),(x,-1,0),.011)[0] for x,z in((-1.2,zq-.06),(-.5,zq-.085),(0,zq-.125),(.5,zq-.085),(1.2,zq-.06))],[(x,-1,0) for x in(-1.2,-.5,0,.5,1.2)],[(0,0,1)]*5,.018,.008); g.poe(V,F,'metal',WT)
        perna_placa(g,l,.5,'preto','metal','verm','metal',2,dict(cl='preto',barra='metal',gema='gema',w=.074,h=.125),cll='preto',t0=.26); a,b=J['calf_'+l],J['foot_'+l]
        for t in(.44,.62): q=[g.c.raio(a+(b-a)*(t-.07*abs(x)),(x,-1,0),.020,mx=.2)[0] for x in(-1.1,-.5,0,.5,1.1)]; V,F=fita(q,[(x,-1,0) for x in(-1.1,-.5,0,.5,1.1)],[(0,0,1)]*5,.026,.009); g.poe(V,F,'verm',{'calf_'+l:1.})
        fralda(g,zc-.02,s*84,30,.80,'preto','verm',.016,.18,6,7,.022,-.02,.42,.25)
    saia(g,zc-.02,lambda a:.84,'vinho','metal',.018,.17,(112,248),12,7,.014,.35,.25,pregas=.012,np_=12)
    R,W=tabardo(g,zc-.03,.150,.190,.80,'vinho','metal',.014,ponta=.02,off=.020); R,W=tabardo(g,zc-.03,.130,.140,.50,'preto','metal',.014,ponta=.10,off=.034); M=no_pano(R,W); relevo(g,[(-.05,zc-.47),(.05,zc-.47),(0,zc-.58)],M,'verm',.006); R,W=tabardo(g,zc-.03,.070,.075,.24,'verm','metal',.012,ponta=.07,off=.052)
    R=[]; P=[];
    for dz,cl,lb,of in((.020,'preto',.060,.014),(.052,'metal',.014,.016),(-.014,'metal',.014,.022),(-.040,'verm',.030,.018)):
        D=np.radians(np.linspace(0,360,24,endpoint=False)); d=np.array([(S(a),-Co(a),0) for a in D]); o=np.array([A(0,.008,zc+dz-.040*max(0,Co(a))**3) for a in D]); P=g.c.raio(o,d,of); V,F=fita(P,d,[(0,0,1)]*24,lb,.012,1); g.poe(V,F,cl)
    gema_corpo(g,0,zc-.030,.034,.050,'gema',off=.044)
    e=Espada(g,[(.10,.050),(.16,.062),(.19,.046),(.30,.064),(.42,.066),(.45,.050),(.58,.066),(.66,.060),(.69,.046),(.93,.001)],.016,cl='preto',fio='aco',lf=.26,volta_='verm'); e.rel([(0,.14),(.016,.20),(.008,.30),(.022,.42),(.008,.52),(.014,.62),(0,.76),(-.010,.62),(-.016,.52),(-.006,.42),(-.020,.30),(-.008,.20)],'brasa',.004); e.rel([(0,.18),(.006,.30),(.008,.42),(.003,.52),(0,.68),(-.005,.52),(-.004,.42),(-.007,.30)],'brasa2',.007); e.braco([(0,.082),(.070,.092),(.130,.066),(.150,.010),(.125,-.020)],[.026,.028,.024,.014,.003],[.024,.020,.016,.010,.003]); e.braco([(.05,.09),(.125,.12),(.155,.18)],[.02,.014,.003],[.015,.012,.003]); e.gema(.098,.030,.042)
    k=Escudo(g,[(0,.235),(.055,.255),(.085,.300),(.080,.400),(.170,.315),(.222,.200),(.205,.030),(.190,-.050),(.170,-.160),(.100,-.300),(0,-.420)],'preto','metal',.026,.055,cz=-.01); k.rel(FEN,'verm',.012,k=1.06,dz=-.075); k.gema(0,.125,.030,.058)
    return g,cores(malha=(40,34,40),luva=(38,32,38),preto=(50,42,48),vinho=(70,40,44),verm=(204,26,34),rubro=(150,20,30),gema=(246,40,50),brasa=(226,44,26),brasa2=(255,170,60),**OUROC),dict(METAL,preto=.25,ouro=.8,fio=.8),dict(brasa=.8,brasa2=1.,gema=.25)
def lyaf():
    """fenix: asas de ouro, verde e vermelho, barriga de fora"""
    J,zc=medidas(); s3=J['spine_03'][2]; zu=s3-.095; zq=.80; B_=J['upperarm_l'][0]+.13
    g=corpo_g([alt(zc),alt(zu),alt(s3+.095),perna(zq)]+braco(.158)+braco(B_),lambda x,y,z,p:('' if zu+.03<z<1.50 else 'verm' if z>zu else 'pele') if p=='T' else 'verm' if p=='B' and abs(x)<B_ else 'pele' if p in 'BA' else 'pele' if z>zq else 'branco'); c=rosto_padrao(g); [mao(g,l,'punho','luva') for l in 'lr']
    torso(g,zu,s3+.095,'verde',lb=.018,classe=lambda c_:'verm' if c_[2]>s3-.01+.25*abs(c_[0]) else 'verde'); torso(g,s3+.06,1.60,'verm',None,.017,x=.115); gola(g,'verm','metal',.064,28)
    M=no_peito(g,0,0,.020)
    for s in(-1,1): relevo(g,[(s*x,s3+z) for x,z in((.006,-.06),(.030,-.030),(.062,-.020),(.095,.015),(.110,.060),(.118,.010),(.100,-.030),(.070,-.055),(.035,-.065),(.006,-.085))],M,'ouro',.008,xs=(s*.04,s*.08)); correia(g,[(s*.02,-.15,s3+.03),(s*.07,-.13,s3+.06),(s*.12,-.09,s3+.085)],.016,'metal',.009,.016,4)
    gema_corpo(g,0,s3-.045,.020,.034,'gema',off=.026)
    for l in 'lr':
        s=1 if l=='l' else -1; W={'clavicle_'+l:.62,'upperarm_'+l:.38}; ombreira(g,l,2,(.124,.116,.086),'verde','metal',desce=.046,lb=.020,inc=18); asa_ombro(g,l,[(72,.190,6,-78,78,-.02),(50,.215,6,-70,70,.24),(28,.195,5,-60,60,.50)],'metal',.034,W,cls=['metal','ouro','metal'],r=(.122,.114,.092)); q=J['upperarm_'+l]+A(-s*.020,-.075,.080); gema_corpo(g,0,0,.024,.020,'gema',W=W,o=q,d=(s*.1,-.8,.7)); q=J['upperarm_'+l]+A(-s*.060,-.098,.035); gema_corpo(g,0,0,.015,.024,'gema',W={'spine_03':.5,'clavicle_'+l:.5},o=q,d=(s*.2,-1,.25))
        braco_placa(g,l,'verm','metal',.26,.96,ponta_=('metal',.15)); a,b=J['lowerarm_'+l],J['hand_'+l]
        for i,t in enumerate((.50,.70)):
            for dz in((-.6,.0,.6) if l=='r' else ()): d=un(A(0,-dz,1)); p=g.c.raio(a+(b-a)*t,d,.016,mx=.2)[0]; folha(g,p,A(-s*.95,0,0)+d*.25,d,.095,.022,'ouro' if i else 'metal',{'lowerarm_'+l:1.},.0)
        g.casca(lambda C:(C[:,2]<zq)&(C[:,2]>.5)&(C[:,0]*s>0)&(np.abs(C[:,0])<.34),.008,'branco'); a=J['thigh_'+l]; volta(g,(a[0],a[1],zq-.010),(0,0,1),.040,'metal',.011,.010,14,{'thigh_'+l:1.}); volta(g,(a[0],a[1],zq-.034),(0,0,1),.012,'ouro',.014,.010,14,{'thigh_'+l:1.})
        perna_placa(g,l,.5,'metal','ouro','metal','ouro',2,dict(cl='metal',barra='ouro',gema='gema',w=.066,h=.110,asas=4,clasa='ouro'),cll='ouro'); a,b=J['calf_'+l],J['foot_'+l]; WC={'calf_'+l:1.}
        for i,t in enumerate((.82,.60,.38)):
            for an,cc in((0,.150),(38,.165),(-38,.165),(78,.175),(-78,.175),(118,.15),(-118,.15)): d=A(S(rad(an)),-Co(rad(an)),0); p=g.c.raio(a+(b-a)*t,d,.020,mx=.2)[0]; folha(g,p,A(0,0,1)+d*(.20+.14*(abs(an)>60)),d,cc*1.12,.036,('metal','ouro')[(i+abs(an)//38)%2],WC,.0,1.25)
        gema_corpo(g,0,0,.014,.022,'gema',W={'calf_'+l:.6,'foot_'+l:.4},o=g.c.raio(a+(b-a)*.90,(0,-1,0),.034,mx=.2)[0],d=(0,-1,0)); fralda(g,zc-.02,s*84,28,.82,'verm','metal',.016,.18,6,7,.016,-.02,.42,.25)
    saia(g,zc-.02,lambda a:.86,'verm','metal',.014,.18,(110,250),18,7,.014,.35,.25,pregas=.014,np_=27)
    R,W=tabardo(g,zc-.03,.170,.215,.80,'verm','metal',.012,ponta=.02,off=.020); R,W=tabardo(g,zc-.03,.130,.130,.52,'branco','metal',.014,ponta=.12,off=.033); M=no_pano(R,W); estrela(g,(0,zc-.58),losango(.020,.032),M,'gema',.014); relevo(g,[(-.055,zc-.50),(-.03,zc-.46),(0,zc-.50),(.03,zc-.46),(.055,zc-.50),(0,zc-.55)],M,'ouro',.006); R,W=tabardo(g,zc-.03,.145,.120,.34,'verde','metal',.016,ponta=.05,off=.046); R,W=tabardo(g,zc-.03,.075,.075,.30,'verm','metal',.012,ponta=.08,off=.058); M=no_pano(R,W); estrela(g,(0,zc-.31),losango(.020,.034),M,'gema',.016)
    for dz,cl,lb,of in((.008,'verde',.070,.014),(.046,'metal',.016,.018),(-.006,'ouro',.012,.024),(-.030,'metal',.018,.022)): volta(g,centro(g,zc+dz),(0,0,1),lb,cl,.012,of,22)
    o=noC(g,centro(g,zc),(0,-1,0),.036); WP=pesa(g,o)
    for an,cc in((0,.085),(32,.080),(-32,.080),(64,.072),(-64,.072)): folha(g,o+A(0,-.004,-.01),A(S(rad(an)),-.15,Co(rad(an))),(0,-1,0),cc,.018,'ouro',WP,.05)
    gema_corpo(g,0,zc-.012,.028,.044,'gema',off=.052)
    # asas de ouro atras e diadema solto
    WA={'spine_03':1.}
    for s in(-1,1):
        for i,(x,z,an,cc,w) in enumerate(((.10,1.46,16,.62,.060),(.13,1.47,30,.50,.056),(.155,1.47,45,.42,.052),(.17,1.46,60,.36,.048),(.18,1.44,76,.31,.044),(.18,1.42,92,.27,.040))):
            o=A(s*x,.165+.012*i,z); d=A(s*S(rad(an)),.16,Co(rad(an))); P=[o+d*cc*t+A(-s*.10*(1-an/95)*S(t*3.1)*-1,0,0)*t*.9 for t in(0,.25,.5,.75,1.)]; galho(g,P,[w*.5,w,w*.95,w*.62,.003],[.012,.014,.012,.008,.003],'metal' if i%2 else 'ouro',WA,(1,0,0),6)
        g.poe(*caixa6((s*.10,.140,1.455),(.075,0,0),(0,.014,0),(0,0,.040)),'metal',WA)
    q=c.m(0,40,372); k=c.m; estrela(g,(0,0),losango(.020,.034),lambda x,z,h:(q+A(x,-h-.008,z),CABE),'gema',.014); estrela(g,(0,0),losango(.032,.050),lambda x,z,h:(q+A(x,-h,z),CABE),'metal',.008); estrela(g,(0,0),losango(.032,.050),lambda x,z,h:(q+A(x,h,z),CABE),'metal',.012,n=(0,1,0))
    for s in(-1,1): galho(g,[q+A(s*x,0,z) for x,z in((.02,0),(.045,-.012),(.070,.004),(.088,.030))],[.011,.011,.009,.002],[.008,.008,.006,.002],'metal',CABE,(0,0,1),5); galho(g,[q+A(s*x,0,z) for x,z in((.028,.010),(.046,.016),(.052,.040))],[.009,.008,.002],[.007,.006,.002],'ouro',CABE,(0,0,1),5)
    e=Espada(g,[(.12,.060),(.66,.062),(.78,.060),(.94,.001)],.016,cl='ferro',fio='aco',lf=.34,volta_='verm'); e.rel([(-.005,.12),(.005,.12),(.004,.72),(0,.75),(-.004,.72)],'ouro',.004)
    for y in(-1,1):
        for s in(-1,1):
            for an,cc in((58,.16),(76,.185),(96,.175),(116,.14)): folha(g,(s*.018,y*.016,.090),A(s*S(rad(an)),y*.04,Co(rad(an))),(0,y,0),cc,.026,'metal' if an%3 else 'ouro',AR,.04)
    e.gema(.098,.028,.044)
    k=Escudo(g,[(0,.420),(.090,.360),(.165,.270),(.212,.160),(.222,.040),(.195,-.100),(.140,-.235),(.075,-.345),(0,-.440)],'verm','metal',.022,.065)
    for s in(-1,1):
        for x,z,dx,dz,cc in((.055,.325,.55,-1,.13),(.100,.265,.50,-1,.14),(.135,.190,.40,-1,.14),(.155,.105,.20,-1,.14),(.158,.020,.02,-1,.14),(.148,-.070,-.15,-1,.14),(.120,-.160,-.30,-1,.14),(.080,-.245,-.35,-1,.13)): k.pena((s*x*1.08,z),(s*dx,dz),cc*1.45,.046,'ouro' if int(abs(z)*100)%2 else 'metal')
    for s in(-1,1):
        for an,cc in((30,.20),(48,.19),(66,.17),(86,.145)): k.pena((s*.018,-.02),(s*S(rad(an)),Co(rad(an))),cc*.86,.032,'ouro' if an%4 else 'metal',h=.034)
    k.rel([(-.042,.05),(.042,.05),(.026,.13),(.034,.160),(.072,.162),(.096,.126),(.096,.178),(.060,.212),(.010,.222),(-.062,.246),(-.032,.205),(-.080,.200),(-.038,.168),(-.050,.12)],'ouro',.030,1.2)
    for an in(150,180,210): k.pena((0,-.07),(S(rad(an)),Co(rad(an))),.16,.032,'metal',h=.034)
    k.gema(0,.0,.045,.070,h=.024); k.rel([(-.05,.07),(.05,.07),(.03,.02),(-.03,.02)],'metal',.014)
    return g,cores(malha=(90,30,36),luva=(66,38,40),verm=(184,26,32),verde=(22,92,52),branco=(236,228,212),gema=(40,206,92),**OUROC),dict(METAL,ouro=.8,fio=.8,verde=.25),dict(gema=.35)
def lyas():
    """aurora: magenta, ouro polido e prata, sol no escudo"""
    J,zc=medidas(); s3=J['spine_03'][2]; zu=s3-.085; g=corpo_g([alt(zc),alt(zu),alt(s3+.075)]+braco(.158),lambda x,y,z,p:'' if p=='T' and zu+.03<z<s3+.05 else 'mag' if p!='P' else 'mag2'); c=Cabeca(g); c.rosto(); c.orelhas(so_brinco=1); c.solto(); [mao(g,l,'punho','metal') for l in 'lr']
    torso(g,zu,s3+.075,'ouro','prata',lb=.016,bico=.0); gola(g,'mag','metal',.066,16); gema_corpo(g,0,s3+.150,.018,.026,'gema',off=.040); o=noC(g,centro(g,s3+.0),(0,-1,0),.024); M=no_corpo(g,o,(0,-1,0)); estrela(g,(0,0),pontas(8,.070,.030,alt=.050),M,'metal',.014); V,F=tubo([o+A(Co(t)*.022,-.016,S(t)*.022) for t in np.linspace(0,TAU,10,endpoint=False)],.008,5,1); g.poe(V,F,'ouro',pesa(g,o))
    for s in(-1,1): P=[noC(g,(s*x,0,z),(s*x*2,-.3,0),.005) for x,z in((.030,zu-.01),(.036,zu-.07),(.030,zc+.02))]; V,F=fita(P,[(s*.1,-1,0)]*3,[(1,0,0)]*3,.008,.004); g.poe(V,F,'metal')
    for l in 'lr':
        s=1 if l=='l' else -1; ombreira(g,l,2,(.142,.134,.108),'metal','prata',desce=.045,lb=.026,inc=18,off=(0,0,.008),cores=['ouro','metal']); W={'clavicle_'+l:.62,'upperarm_'+l:.38}
        cano(g,l,'ante',.20,.62,.014,'metal','prata',.026,abre=.016,m=2); cano(g,l,'ante',.66,1.0,.014,'ouro','prata',.018,abre=.008,m=2); coxa=J['thigh_'+l]
        perna_placa(g,l,.5,'metal','ouro','metal','prata',1,None,cll='prata',fr='ouro'); joelho(g,l,'ouro','prata',None,.070,.125,z=.03); volta(g,J['calf_'+l]+(J['foot_'+l]-J['calf_'+l])*.88,(0,.1,1),.034,'prata',.012,.018,10,{'calf_'+l:.6,'foot_'+l:.4})
        q=centro(g,zc-.055); casco(g,g.c.raio(q,(s,-.35,0),.0)[0],((0,0,1),(.35*s,1,0),(s,-.35,0)),(.075,.095,.045),{'pelvis':.75,'thigh_'+l:.25},'prata','ferro',(0,360),(0,88),10,3,.006,.014)
        for an,la,cp in((66,18,.70),(101,20,.80),(138,20,.84)):
            R,W_=saia(g,zc-.01,lambda a,an=an,la=la,cp=cp:cp-.10*abs(abs(a)-an)/la,'ouro','prata',.11,.22,(s*an-la,s*an+la),4,6,.020,.42,.25,forro='bronze'); beira(g,R,W_,'metal',.014,.004,'ed')
    R,W_=saia(g,zc-.01,lambda a:.84-.08*abs(a-180)/26,'ouro','prata',.11,.20,(154,206),4,6,.020,.4,.25,forro='bronze'); beira(g,R,W_,'metal',.014,.004,'ed')
    R,W=tabardo(g,zc-.02,.120,.110,.56,'mag','metal',.012,ponta=.16,off=.040); M=no_pano(R,W); relevo(g,[(-.004,zc-.12),(.004,zc-.12),(.002,zc-.58),(-.002,zc-.58)],M,'metal',.004,zs=np.arange(.5,1.1,.08))
    cinto(g,zc+.008,.046,'prata',.014,.016); o=noC(g,centro(g,zc),(0,-1,0),.042); V,F=tubo([o+A(Co(t)*.042,-.004,S(t)*.042) for t in np.linspace(0,TAU,12,endpoint=False)],.014,6,1); g.poe(V,F,'ouro',pesa(g,o))
    # diadema alado
    coroa(c,'metal',26,.026); q=c.m(0,128,262); estrela(g,(0,0),[(0,.090),(.016,0),(0,-.05),(-.016,0)],lambda x,z,h:(q+A(x,-h,z),CABE),'ouro',.014)
    for s in(-1,1):
        q=c.m(s*126,8,150); V,F=tubo([q-A(s*.012,0,0),q+A(s*.014,0,0),q+A(s*.020,0,0)],[.036,.034,.016],10); g.poe(V,vira_(V,F),'metal',CABE)
        for an,cc in((-22,.13),(2,.155),(26,.145),(50,.12)): a=rad(an); folha(g,q+A(s*.012,0,0),A(s*.55,.75*Co(a),S(a)*.9+.15),(s,-.5,.1),cc,.024,'prata',CABE,.02)
    e=Espada(g,[(.13,.050),(.20,.056),(.26,.040),(.60,.042),(.80,.056),(.84,.054),(.95,.001)],.015,cl='mag',fio='metal',lf=.34,volta_='metal',pomo='gema',pr=.026)
    for y in(-1,1):
        V,F=tubo([A(Co(t)*.046,y*.010,.105+S(t)*.046) for t in np.linspace(0,TAU,12,endpoint=False)],.014,6,1); g.poe(V,F,'ouro',AR)
        for an in(0,180,-35,215,30,150): a=rad(an); folha(g,(Co(a)*.045,y*.006,.105+S(a)*.045),A(Co(a),0,S(a)),(0,y,0),.095 if an in(0,180) else .075,.018,'metal',AR,.02)
    k=Escudo(g,[(0,.410),(.060,.350),(.205,.290),(.190,.215),(.225,.170),(.215,-.010),(.180,-.160),(.110,-.300),(0,-.430)],'mag','metal',.036,.055)
    for i in range(8): a=rad(90-45*i); r=(.200,.140)[i%2]; u,v=A(Co(a),S(a)),A(-S(a),Co(a)); k.est(tuple(A(0,.02)+u*.045),[tuple(u*r*.86),tuple(u*.050-v*.038),tuple(-v*.022),tuple(v*.022),tuple(u*.050+v*.038)],'prata' if i%2==0 else 'ouro',.032)
    V,F=tubo([k.M(Co(t)*.060,.02+S(t)*.060,.016)[0] for t in np.linspace(0,TAU,14,endpoint=False)],.020,6,1); g.poe(V,F,'ouro',AL); k.rel([(Co(t)*.05,.02+S(t)*.05) for t in np.linspace(0,TAU,12,endpoint=False)],'bronze',.008)
    return g,cores(mag=(190,20,88),mag2=(140,20,70),bronze=(112,74,40),prata=(200,206,220),gema=(232,28,48),**OUROC),dict(METAL,ouro=.85,prata=.9,fio=.8,bronze=.4),dict(gema=.25)
def lyax():
    """eclipse: aco roxo-escuro, prata e luz violeta; rabo de cavalo com mecha branca"""
    J,zc=medidas(); s3=J['spine_03'][2]; g=corpo_g([alt(zc),alt(s3+.095)]+braco(.158),lambda x,y,z,p:'' if p=='T' and zc+.03<z<1.50 else 'aroxo2'); c=penteado_preso(g,('gema','prata')); [mao(g,l,'punho','aroxo2') for l in 'lr']
    def via(sx,l,f=1.): return [(sx*8,-112,262),(sx*26,-190,318),(sx*48,-262,290),(sx*64,-306,200),(sx*92,-322,80),(sx*96,-292,-50),(sx*130,-300,-150*f),(sx*190,-330,-200*f)]
    rabo(c,[via(0,0),via(-.9,0,.8),via(.9,0,.8),[(0,-120,258),(-30,-200,270),(-70,-262,190),(-96,-282,80),(-120,-290,0)],[(0,-120,258),(30,-200,270),(70,-262,190),(96,-282,80),(120,-290,0)],[(0,-112,276),(4,-196,340),(8,-280,306),(4,-334,200),(-6,-346,80),(6,-318,-40),(-20,-330,-130)]],['cabelo']*5+['mecha'],[[16,46,66,70,62,50,30,4],[14,42,58,62,56,44,26,4],[14,42,58,62,56,44,26,4],[14,38,46,36,5],[14,38,46,36,5],[10,24,30,30,26,18,4]],18)
    V,F=tubo([c.m(0,-106,250),c.m(0,-142,280)],[.036,.032],8); g.poe(V,vira_(V,F),'prata',CABE)
    for s,o in((1,'tra_l'),(-1,'tra_r')): P=[c.m(s*86,58,150),c.m(s*92,64,70),c.m(s*90,76,-20),c.m(s*84,90,-100)]; tranca(g,P,.0195,'cabelo',lambda u,o=o:{'head':1-sm(u*2),o:sm(u*2)},7,'prata'); q=P[-1]; espinho(g,q+A(0,0,.004),q-A(0,0,.050),.012,'prata',{o:1.},6,None,.2)
    coroa(c,'prata',20,.030); q=c.m(0,128,252); estrela(g,(0,0),[(0,.095),(.020,.02),(.034,-.010),(0,-.040),(-.034,-.010),(-.020,.02)],lambda x,z,h:(q+A(x,-h,z),CABE),'prata',.014); estrela(g,(0,-.004),losango(.014,.022),lambda x,z,h:(q+A(x,-h-.012,z),CABE),'gema',.010); [folha(g,c.m(s*62,106,232),A(s*.25,0,1),(s*.3,-1,0),.070,.016,'prata',CABE,0.) for s in(-1,1)]
    o=c.m(0,-96,262); hr=.150; V,F=tubo([o+A(Co(t)*hr,0,S(t)*hr) for t in np.linspace(0,TAU,20,endpoint=False)],.009,5,1); g.poe(V,F,'luz2',CABE); V,F=tubo([o+A(Co(t)*(hr-.014),.0,S(t)*(hr-.014)) for t in np.linspace(0,TAU,20,endpoint=False)],.006,4,1); g.poe(V,F,'luz',CABE)
    for i in range(12): a=rad(30*i+15); espinho(g,o+A(Co(a),0,S(a))*(hr+.002),o+A(Co(a),0,S(a))*(hr+.042),.008,'luz2',CABE,4,None,.05)
    torso(g,zc+.005,s3+.095,'aroxo','prata',lb=.014); torso(g,s3+.06,1.60,'aroxo2',None,.017,x=.115); gola(g,'aroxo','prata',.070,24)
    for z,h in((s3-.125,.026),(s3-.185,.018)): volta(g,centro(g,z),(0,.0,1),h,'prata' if h<.02 else 'aroxo2',.009,.017,20)
    o=noC(g,centro(g,s3+.015),(0,-1,0),.024); M=no_corpo(g,o,(0,-1,0)); estrela(g,(0,0),[(0,.050),(.012,.012),(.085,.024),(.014,-.010),(0,-.095),(-.014,-.010),(-.085,.024),(-.012,.012)],M,'luz2',.008); V,F=tubo([o+A(Co(t)*.026,-.012,S(t)*.026) for t in np.linspace(0,TAU,10,endpoint=False)],.007,5,1); g.poe(V,F,'luz',pesa(g,o)); estrela(g,(0,0),[(Co(t)*.021,S(t)*.021) for t in np.linspace(0,TAU,8,endpoint=False)],lambda x,z,h:M(x,z,h+.012),'negro',.004)
    for l in 'lr':
        s=1 if l=='l' else -1; W={'clavicle_'+l:.62,'upperarm_'+l:.38}; o,X,Z,Rs=ombreira(g,l,3,(.142,.130,.102),'aroxo','prata',desce=.046,lb=.018,inc=18,bico=.22,off=(0,0,.006)); folha(g,o+Z*.055-X*.05,-X*.35+Z,(0,-1,.2),.125,.030,'prata',W,0.); folha(g,o+Z*.075+X*.03,X*.55+Z*.7,Z,.115,.030,'prata',W,0.)
        braco_placa(g,l,'aroxo','prata',ponta_=('prata',.125)); volta(g,J['upperarm_'+l]+A(s*.20,0,0),(1,0,0),.026,'prata',.008,.008,12,{'upperarm_'+l:1.}); coxa_placa(g,l,'aroxo','prata',.34,.74); perna_placa(g,l,.5,'aroxo','prata','aroxo','prata',2,dict(cl='aroxo2',barra='prata',gema=None,w=.072,h=.120),cll='prata')
        a,b=J['calf_'+l],J['foot_'+l]; q=[g.c.raio(a+(b-a)*(.34-.10*abs(x)),(x,-1,0),.020,mx=.2)[0] for x in(-1.1,-.5,0,.5,1.1)]; V,F=fita(q,[(x,-1,0) for x in(-1.1,-.5,0,.5,1.1)],[(0,0,1)]*5,.030,.010); g.poe(V,F,'prata',{'calf_'+l:1.})
        for i,(cp,an,la) in enumerate(((.30,66,36),(.17,64,34))): fralda(g,zc+.005,s*an,la,cp,'aroxo' if i else 'aroxo2','prata',.026+.011*i,.085,5,3,.018,.08)
    saia(g,zc-.01,lambda a:.80,'roxo',None,.0,.20,(60,300),18,7,.016,.42,.25,pregas=.014,np_=9,bicos=lambda a:.16*abs(S(rad(a*4.5)))+.05*S(a*1.7),forro='roxo2')
    R,W=tabardo(g,zc-.01,.125,.160,.56,'roxo','prata',.020,ponta=.13,off=.044); M=no_pano(R,W)
    for s in(-1,1): relevo(g,[(s*.030,zc-.05),(s*.036,zc-.05),(s*.046,zc-.50),(s*.040,zc-.50)],M,'luz2',.004,zs=np.arange(.5,1.1,.08))
    cinto(g,zc+.006,.046,'aroxo2',.013,.022); cinto(g,zc+.026,.012,'prata',.016,.022); cinto(g,zc-.018,.012,'prata',.016,.024); o=noC(g,centro(g,zc),(0,-1,0),.050); placa(g,o,(0,-1,0),(0,0,1),.050,.055,'aroxo','prata',ESCUDO,.012)
    e=Espada(g,[(.15,.046),(.19,.064),(.23,.050),(.60,.060),(.78,.062),(.80,.030),(.86,.030),(.875,.040),(.99,.001)],.014,cl='lamr',fio='luz2',lf=.30,volta_='roxo',pomo='prata'); e.rel([(-.006,.17),(.006,.17),(.003,.70),(0,.74),(-.003,.70)],'luz',.005); e.braco([(0,.060),(.055,.072),(.085,.115),(.060,.170)],[.024,.026,.022,.006],[.022,.018,.016,.005],'prata'); e.braco([(.06,.075),(.105,.085),(.125,.050)],[.020,.014,.003],[.014,.010,.003],'prata')
    for y in(-1,1): V,F=tubo([A(Co(t)*.040,y*.012,.118+S(t)*.040) for t in np.linspace(0,TAU,12,endpoint=False)],.011,5,1); g.poe(V,F,'luz',AR)
    e.est((0,.118),[(Co(t)*.037,S(t)*.037) for t in np.linspace(0,TAU,10,endpoint=False)],'negro',.004,.006)
    k=Escudo(g,[(0,.445),(.060,.355),(.130,.340),(.215,.375),(.190,.270),(.225,.180),(.205,.110),(.235,.020),(.185,-.080),(.175,-.170),(.120,-.290),(.055,-.420),(0,-.520)],'aroxo','prata',.030,.065,cz=-.01)
    for s in(-1,1): k.rel([(s*x,z) for x,z in((.02,.30),(.10,.28),(.165,.20),(.150,.10),(.165,.02),(.10,-.02),(.02,.0))],'aroxo2',.006); k.rel([(s*x,z) for x,z in((.02,-.06),(.11,-.06),(.13,-.15),(.05,-.33),(.02,-.36))],'aroxo2',.006)
    k.est((0,.13),[(0,.17),(.030,.08),(.125,.0),(.030,-.07),(.012,-.14),(0,-.56),(-.012,-.14),(-.030,-.07),(-.125,.0),(-.030,.08)],'luz2',.016)
    V,F=tubo([k.M(Co(t)*.078,.13+S(t)*.090,.016)[0] for t in np.linspace(0,TAU,16,endpoint=False)],.013,5,1); g.poe(V,F,'luz',AL); k.rel([(Co(t)*.072,.13+S(t)*.084) for t in np.linspace(0,TAU,14,endpoint=False)],'negro',.018)
    return g,cores(aroxo=(74,62,116),aroxo2=(52,44,84),prata=(176,172,196),roxo=(104,34,140),roxo2=(60,22,84),lamr=(120,40,190),luz=(252,238,255),luz2=(206,84,255),gema=(178,70,240),negro=(16,8,24),mecha=(232,228,240),**OUROC),dict(METAL,aroxo=.6,aroxo2=.45,prata=.85,lamr=.3),dict(luz=1.,luz2=.9,gema=.5,negro=.3)
def lyah():
    """asa dourada: penas de ouro, vermelho e azul-noite; rabo de cavalo com concha"""
    J,zc=medidas(); s3=J['spine_03'][2]; zu=s3-.105; g=corpo_g([alt(zc),alt(zu),alt(s3+.095)]+braco(.158),lambda x,y,z,p:'' if p=='T' and zu+.03<z<1.50 else 'noite'); c=penteado_preso(g); [mao(g,l,'punho','luva') for l in 'lr']
    def via(sx,f=1.): return [(sx*10,-100,276),(sx*44,-176,338),(sx*76,-256,300),(sx*96,-300,200),(sx*84,-290,90),(sx*120,-316,-20),(sx*150,-300,-120*f),(sx*190,-320,-190*f)]
    rabo(c,[via(0),via(-.8,.9),via(.8,.9),via(-1.5,.5),via(1.5,.5),[(0,-100,290),(0,-180,366),(6,-280,340),(-6,-346,230),(8,-340,110),(-8,-360,10),(0,-350,-70)]],['cabelo']*6,[[16,50,70,74,70,64,46,6],[14,44,60,64,58,52,36,5],[14,44,60,64,58,52,36,5],[12,36,46,46,42,36,26,5],[12,36,46,46,42,36,26,5],[10,34,44,44,38,28,5]],20)
    for s in(-1,1): c.fio([(s*92,44,190),(s*112,20,110),(s*122,-6,40),(s*150,-24,-20),(s*146,-22,-80),(s*190,-30,-120)],[12,24,30,30,24,4],14,W=lambda V,u:c.pesoh(V))
    q=c.m(0,-96,286); WQ=CABE
    for y in(-1,1):
        for i,a in enumerate(np.linspace(-80,80,7)): folha(g,q+A(0,y*.006,0),A(S(rad(a)),.25,Co(rad(a))),(0,y,.3),.085,.018,'metal' if i%2 else 'ouro',WQ,.0)
    V,F=tubo([c.m(0,-92,258),c.m(0,-126,290)],[.040,.036],8); g.poe(V,vira_(V,F),'ouro',CABE)
    torso(g,zu,s3+.095,'verm',lb=.020); torso(g,s3+.06,1.60,'verm',None,.017,x=.115); gola(g,'verm','metal',.074,26); gema_corpo(g,0,s3+.100,.024,.034,'verde',off=.026); volta(g,centro(g,zu+.030),(0,0,1),.020,'ouro',.011,.018,20)
    for dz in(.075,.045): volta(g,centro(g,zc+dz),(0,0,1),.012,'metal',.007,.004,18)
    for l in 'lr':
        s=1 if l=='l' else -1; W={'clavicle_'+l:.62,'upperarm_'+l:.38}; ombreira(g,l,1,(.120,.112,.084),'metal','ouro',lb=.018,inc=18,ph=(0,84)); asa_ombro(g,l,[(84,.120,7,-85,85,-.35),(66,.150,7,-82,82,-.05),(48,.165,6,-72,72,.20),(28,.145,5,-60,60,.48)],'metal',.032,W,cls=['ouro','metal','ouro','metal'],r=(.124,.116,.090))
        q=J['upperarm_'+l]+A(-s*.045,-.096,.045); V,F=tubo([q,q+A(0,-.014,.003)],[.030,.026],9); g.poe(V,vira_(V,F),'metal',{'spine_03':.4,'clavicle_'+l:.6}); joia(g,q+A(0,-.016,.003),(0,-1,.2),.016,{'spine_03':.4,'clavicle_'+l:.6},1.1,'gema','ouro')
        volta(g,J['upperarm_'+l]+A(s*.19,0,0),(1,0,0),.022,'metal',.008,.006,12,{'upperarm_'+l:1.}); braco_placa(g,l,'metal','ouro',.24,.96,gema='gema'); a,b=J['lowerarm_'+l],J['hand_'+l]
        for i,t in enumerate((.74,.52)):
            for dz in((-1.2,-.4,.4,1.2) if l=='r' else ()): d=un(A(0,-dz,1)); p=g.c.raio(a+(b-a)*t,d,.016,mx=.2)[0]; folha(g,p,A(-s*.95,0,0)+d*.22,d,.10,.022,'ouro' if i else 'metal',{'lowerarm_'+l:1.},.0)
        a,b=J['thigh_'+l],J['calf_'+l]
        for t,w_ in((.34,.022),(.50,.030)): volta(g,a+(b-a)*t,(-.25*s,0,1),w_,'metal',.009,.006,13,{'thigh_'+l:1.})
        perna_placa(g,l,.5,'metal','ouro','metal','ouro',2,dict(cl='metal',barra='ouro',gema='gema',w=.062,h=.098,asas=4,clasa='metal'),cll='verm'); a,b=J['calf_'+l],J['foot_'+l]
        for i,t in enumerate((.80,.60,.40)):
            for an in(0,45,-45,92,-92): d=A(S(rad(an)),-Co(rad(an)),0); p=g.c.raio(a+(b-a)*t,d,.018,mx=.2)[0]; folha(g,p,A(0,0,1)+d*.14,d,.145,.032,('metal','ouro')[(i+abs(an)//45)%2],{'calf_'+l:1.},.0,1.22)
        # concha do quadril
        o=g.c.raio(centro(g,zc-.040),(s,-.45,0),.026)[0]; W={'pelvis':.75,'thigh_'+l:.25}; n=un((s,-.45,.05)); casco(g,o-n*.02,((0,0,1),np.cross(n,(0,0,1)),n),(.078,.090,.040),W,'metal','ouro',(0,360),(0,88),10,3,.006,.016); joia(g,o+n*.018,n,.022,W,1.4,'gema','ouro')
        for an,la,cp in((58,20,.62),(100,24,.80),(146,22,.74)): fralda(g,zc-.01,s*an,la,cp,'verm','metal',.016,.24,5,7,.020,-.08,.42,.25)
    fralda(g,zc-.01,180,16,.66,'verm','metal',.016,.18,4,7,.020,-.06,.40,.25)
    R,W=tabardo(g,zc-.01,.120,.190,.62,'verm','metal',.018,ponta=.11,off=.044); M=no_pano(R,W)
    for i in range(12): a=rad(30*i); u,v=A(S(a),Co(a)),A(Co(a),-S(a)); r=.075 if i%2 else .100; relevo(g,[tuple(A(0,zc-.42)+u*.045+v*.003),tuple(A(0,zc-.42)+u*min(r,.075/max(abs(u[0]),.3))),tuple(A(0,zc-.42)+u*.045-v*.003)],M,'ouro',.004)
    estrela(g,(0,zc-.42),pontas(4,.062,.018,alt=.045),M,'ouro',.014); estrela(g,(0,zc-.60),losango(.020,.026),M,'ouro',.010)
    cinto(g,zc+.006,.046,'metal',.014,.018); cinto(g,zc+.006,.018,'ouro',.018,.018); gema_corpo(g,0,zc+.004,.032,.042,'gema',off=.046)
    e=Espada(g,[(.13,.058),(.24,.040),(.34,.054),(.52,.058),(.78,.050),(.97,.001)],.015,cl='claro',fio='fio',lf=.34,volta_='verm',pomo='gema',pr=.024); e.rel([(0,.13),(.022,.19),(.006,.25),(.005,.52),(.020,.58),(0,.66),(-.020,.58),(-.005,.52),(-.006,.25),(-.022,.19)],'ouro',.004)
    for P in([(0,.085),(.070,.090),(.130,.070),(.185,.085)],[(0,.09),(.070,.110),(.130,.125),(.165,.175)],[(0,.075),(.060,.068),(.105,.035),(.140,.030)]): e.braco(P,[.020,.019,.014,.003],[.020,.015,.011,.003],'metal')
    e.gema(.095,.030,.040)
    def ov(t): return (.215*abs(Co(t))**.9*np.sign(Co(t)),.385*S(t))
    k=Escudo(g,[(0,.385)]+[ov(rad(a)) for a in(66,42,18,-6,-30,-54,-74)]+[(0,-.385)],'verm','metal',.030,.060)
    for s in(-1,1):
        for i,a in enumerate(np.linspace(80,-78,13)): x,z=ov(rad(a)); u=un(A(x/.215**2,z/.385**2)); t=A(u[1],-u[0]); up=-1 if z>-.10 else 1; d=(t if t[1]*up>0 else -t)*.9+u*.28; k.pena((s*x*.92,z*.94),(s*d[0],d[1]),.105,.030,'ouro' if i%2 else 'metal',h=.016)
    for i in range(8): a=rad(90-45*i); r=.215 if i%4==0 else .145 if i%2==0 else .125; u,v=A(Co(a),S(a)),A(-S(a),Co(a)); k.est((0,0),[tuple(u*r),tuple(u*.05-v*.020),(0,0),tuple(u*.05+v*.020)],'ouro',.014)
    k.gema(0,0,.034,.056,'verde'); k.gema(0,.330,.022,.032); k.gema(0,-.330,.022,.032)
    return g,cores(noite=(50,46,82),luva=(40,36,62),verm=(184,24,38),verde=(24,190,96),claro=(236,228,214),gema=(222,24,44),**OUROC),dict(METAL,ouro=.85,fio=.85,claro=.7,verm=.2),dict(verde=.3,gema=.2)
def lyaz():
    """cruz: capuz preto e ouro, cruz de prata, manto em camadas, tiras de pergaminho"""
    J,zc=medidas(); s3=J['spine_03'][2]; g=corpo_g([alt(zc),alt(s3+.095)]+braco(.158),lambda x,y,z,p:'' if p=='T' and zc+.03<z<1.50 else 'verm' if p in 'BAT' else 'preto'); c=Cabeca(g); c.rosto(); c.orelhas()
    c.solto(lambda n,P:n in(11,12),lambda V:V*A(.78,1,1)-A(0,-.004,.026)); [mao(g,l,'punho','luva') for l in 'lr']
    for s in(-1,1): c.fio([(s*10,90,212),(s*44,90,224),(s*78,66,200),(s*94,44,140),(s*98,36,80),(s*96,30,20)],[12,26,30,26,24,10],12)
    # cachos no ombro esquerdo
    WL=lambda V,u:{'head':(1-sm(u*1.6)),'spine_03':sm(u*1.6)}
    for P,L in(([(88,40,120),(112,58,40),(104,84,-30),(138,108,-100),(112,120,-170),(150,118,-215)],[14,34,42,44,32,5]),([(84,50,70),(80,76,-10),(72,104,-70),(98,120,-140),(76,124,-196)],[12,30,36,32,5]),([(98,20,90),(140,40,10),(150,64,-60),(176,84,-120),(160,90,-170),(196,86,-190)],[14,32,38,34,24,4])): c.fio(P,L,18,W=WL)
    # capuz
    def capuz(dx,cl,tom,fim=6):
        R=[]
        for d,w,t,b,dz in((92,114,312,-70,0),(50,134,330,-84,0),(-20,142,332,-96,0),(-90,132,306,-104,0),(-150,98,246,-108,0),(-184,54,170,-108,0))[:fim]:
            w+=dx; t+=dx; L=[]
            for i in range(11): a=math.pi*i/10; xx=-Co(a); zz=S(a); L.append((xx*w*(1.0 if zz<.9 else 1),d+(12*zz if d>0 else 0)+(0 if zz>.3 else -30*(1-zz/.3)*(d>40)),b+(t-b)*(zz**.62)))
            R.append([c.m(*p) for p in L])
        V,F=grade(R); f=F[5]; ce=c.m(0,0,120); nn=np.cross(V[f[1]]-V[f[0]],V[f[2]]-V[f[0]]); F=F if nn@(V[f[0]]-ce)>0 else [x[::-1] for x in F]; k=.34*sm((c.o[2]-.01-V[:,2])/.09)+.5*sm((c.o[2]-.05-V[:,2])/.06); k=np.clip(k,0,.85); W={'head':1-k,'spine_03':k}; g.poe(V,F,cl,W,[tom*(1.06 if (i+j)%2 else .94) for i in range(len(R)-1) for j in range(10)]); return np.array(R),W
    R,W=capuz(0,'preto',1.); capuz(-9,'verm',.8,4); P=R[0]; N=P-c.m(0,-60,120); T_=np.gradient(P,axis=0); V,F=fita(P,N,np.cross(N,T_),.030,.012); g.poe(V,F,'metal',{k:np.repeat(v[:11],4) for k,v in W.items()})
    V,F=grade([R[-1],[R[-1].mean(0)]*11]); g.poe(V,F,'preto',{k:np.r_[v[-11:],v[-11:]] for k,v in W.items()},.9)
    for cl,r,z,h in(('preto',.0,1.545,.10),): colar(g,(0,.018,1.575),(0,-.25,1),.080,'preto',.020,.022,18,{'spine_03':.7,'neck_01':.3},None,.085)
    torso(g,zc+.005,s3+.095,'preto','metal',lb=.016); torso(g,s3+.06,1.60,'preto',None,.017,x=.115)
    for z in(s3-.11,s3-.16): volta(g,centro(g,z),(0,0,1),.012,'couroe',.008,.016,20)
    def cruzp(o,d,k,W=None,cl='prata',h=.016): M=no_corpo(g,o,d,W=W); estrela(g,(0,0),cruz(.040*k,.055*k,.010*k,.018*k),M,cl,h,n=d)
    o=noC(g,centro(g,s3+.015),(0,-1,0),.026); placa(g,o,(0,-1,0),(0,0,1),.062,.074,'preto','metal',ESCUDO,.010,vinco=1.); cruzp(o+A(0,-.012,.004),(0,-1,0),1.05)
    for l in 'lr':
        s=1 if l=='l' else -1; W={'clavicle_'+l:.62,'upperarm_'+l:.38}; o,X,Z,Rs=ombreira(g,l,3,(.162,.148,.112),'preto','metal',desce=.050,lb=.026,inc=20,off=(.004,0,.014)); m=RACA['m']**.6; d=un(X*.75+A(0,-.55,0)+Z*.55); q=o+(X*.75*.162+A(0,-.55,0)*.148+Z*.55*.112)*m*1.02
        placa(g,q,d,Z,.062,.072,'verm','metal',LOSANGO,.016,W,vinco=1.); M=no_corpo(g,q+d*.016,d,Z,W); estrela(g,(0,0),cruz(.026,.034,.007,.012),M,'prata',.012,n=d); folha(g,o+Z*.085,Z+X*.1,(0,-1,0),.100,.030,'metal',W,0.); folha(g,o+Z*.070+X*.05,Z*.8+X*.5,(0,-1,0),.095,.028,'metal',W,0.)
        q=J['upperarm_'+l]+A(-s*.050,-.118,.030); WS={'spine_03':.6,'clavicle_'+l:.4}; V,F=tubo([q,q+A(0,-.014,0)],[.032,.028],9); g.poe(V,vira_(V,F),'metal',WS); joia(g,q+A(0,-.016,0),(0,-1,0),.018,WS,1.,'gema','ouro')
        for dx,cp in((-.022,.20),(.026,.165)) if l=='r' else ((.010,.175),):
            P=[q+A(s*dx,-.004,-.02-cp*t) for t in(0,.5,1)]; V,F=fita(P,[(0,-1,0)]*3,[(1,0,0)]*3,.040,.005); g.poe(V,F,'papel',WS); [g.poe(*caixa6(q+A(s*dx,-.011,-.045-cp*t),(.005,0,0),(0,.002,0),(0,0,.010)),'metal',WS) for t in(.1,.35,.6)]
        volta(g,J['upperarm_'+l]+A(s*.215,0,0),(1,0,0),.030,'metal',.008,.008,12,{'upperarm_'+l:1.}); braco_placa(g,l,'preto','metal',.26,.98,abre=.012); a,b=J['lowerarm_'+l],J['hand_'+l]; p=g.c.raio(a+(b-a)*.55,(0,0,1),.018,mx=.2)[0]; M=lambda x,z,h:(p+A(x*s,z,h),{'lowerarm_'+l:1.}); estrela(g,(0,0),cruz(.036,.026,.007,.011),M,'prata',.010,n=(0,0,1))
        perna_placa(g,l,.5,'preto','metal','metal','ouro',2,None,cll='ouro')
    # manto: saia vermelha com placas na barra, sobressaia preta aberta
    R,W=saia(g,zc-.02,.86,'verm','bronze',.10,.20,n=24,m=8,off=.012,coxa=.46,canela=.30,pregas=.010,np_=12); R_=np.array(R); 
    W2={k:np.asarray(v).reshape(R_.shape[:2]) for k,v in W.items()}
    for j in range(0,24,2): q=(R_[-2,j]+R_[-1,j])/2; d=un(q*A(1,1,0)); botao(g,q+d*.004,d+A(0,0,.2),.012,'ouro',{k:float((v[-2,j]+v[-1,j])/2) for k,v in W2.items()})
    for an,la,cp in((180,42,.70),(97,43,.66),(-97,43,.66),(36,20,.72),(-36,20,.72)): fralda(g,zc-.005,an,la,cp,'preto','metal',.022,.215,7 if la>30 else 4,7,.030,-.03 if la>30 else 0.,.46,.28)
    for s in(-1,1):
        for i,cp in enumerate((.17,.09)): fralda(g,zc+.008,s*72,42,cp,'preto','metal',.032+.01*i,.070,6,2,.016,.02)
    R,W=tabardo(g,zc-.01,.125,.165,.66,'preto','metal',.018,ponta=.10,off=.046); M=no_pano(R,W); gm=lambda M,z:(estrela(g,(0,z),losango(.040,.062),M,'metal',.008),estrela(g,(0,z),losango(.026,.044),lambda x,zz,h:M(x,zz,h+.006),'gema',.014)); gm(M,zc-.62); R,W=tabardo(g,zc-.01,.110,.130,.34,'preto','metal',.018,ponta=.08,off=.060); gm(no_pano(R,W),zc-.33)
    cinto(g,zc+.006,.056,'couroe',.014,.026); cinto(g,zc+.030,.012,'metal',.017,.026); cinto(g,zc-.018,.012,'metal',.017,.026); o=noC(g,centro(g,zc+.004),(0,-1,0),.062); placa(g,o,(0,-1,0),(0,0,1),.062,.062,'preto','metal',HEXA,.012,vinco=1.); cruzp(o+A(0,-.014,0),(0,-1,0),.95)
    for s in(-1,1):
        o=g.c.raio(centro(g,zc),(s*.62,-.9,0),.050)[0]; d=un((s*.62,-.9,0)); WP={'pelvis':.9,'thigh_l' if s>0 else 'thigh_r':.1}; V,F=tubo([o,o+d*.014],[.034,.030],9); g.poe(V,vira_(V,F),'metal',WP); joia(g,o+d*.016,d,.020,WP,1.,'gema','ouro'); x=un(np.cross((0,0,1),d)); P=[o+d*(.012+.10*t)-A(0,0,.02+.26*t) for t in(0,.5,1)]; V,F=fita(P,[d]*3,[x]*3,.050,.005); g.poe(V,F,'papel',{'pelvis':np.repeat([.9,.5,.3],4),'saiaF':np.repeat([.0,.2,.3],4),'thigh_l' if s>0 else 'thigh_r':np.repeat([.1,.3,.4],4)})
    e=Espada(g,[(.12,.046),(.20,.040),(.60,.040),(.80,.036),(.98,.001)],.014,lf=.36,volta_='verm',pomo='gema',pr=.024); e.rel([(-.004,.24),(.004,.24),(.003,.66),(-.003,.66)],'verm',.003); e.braco([(0,.080),(.060,.105),(.115,.095),(.160,.050),(.150,.015)],[.026,.024,.022,.014,.003],[.022,.018,.014,.010,.003]); e.braco([(.05,.10),(.12,.13),(.165,.10)],[.018,.014,.003],[.014,.011,.003]); e.est((0,.090),cruz(.032,.040,.008,.014),'prata',.016,.010); e.gema(.20,.018,.040); e.gema(.70,.015,.036)
    k=Escudo(g,[(0,.420),(.110,.330),(.215,.270),(.222,.130),(.212,-.020),(.175,-.190),(.100,-.330),(0,-.450)],'verm','metal',.030,.055)
    for x in(-.072,.072): k.rel([(x-.006,.33-abs(x)*.3),(x+.006,.33-abs(x)*.3),(x+.006,-.33),(x-.006,-.33)],'metal',.010)
    def arco(x0,x1,z,h,e=.011): m=(x0+x1)/2; k.rel([(x0,z),(x0+e,z),(m,z+h-e*1.6),(x1-e,z),(x1,z),(m,z+h)],'metal',.012)
    for z,h in((.17,.10),(-.20,.09)):
        arco(-.072,.072,z,h)
        for s in(-1,1): arco(min(s*.072,s*(.19 if z>0 else .150)),max(s*.072,s*(.19 if z>0 else .150)),z-(.02 if z>0 else -.0),h*.9)
    k.est((0,.05),cruz(.135,.180,.030,.050),'prata',.034); k.gema(0,.325,.022,.038); k.gema(0,-.285,.030,.060)
    for s in(-1,1): k.gema(s*.185,.07,.018,.030)
    return g,cores(preto=(58,50,52),couroe=(84,58,40),luva=(50,44,48),verm=(170,24,40),bronze=(206,152,60),prata=(206,210,222),gema=(220,24,44),**OUROC),dict(METAL,ouro=.85,prata=.85,fio=.85,preto=.12,bronze=.6),dict(gema=.2)
SKINS={k:v for k,v in globals().items() if k.startswith('lya') and callable(v)}
