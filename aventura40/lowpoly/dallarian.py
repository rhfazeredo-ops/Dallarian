# Dallarian low poly, estilo MMORPG pintado a mao: geometria simples + atlas pintado em codigo
from malha import *; import pinta_lp as pt; from pinta_lp import *
J={'Root':(V(0,0,0),V(0,.1,0)),'pelvis':(V(0,.01,.88),V(0,.01,.96)),'spine_01':(V(0,.01,.96),V(0,.01,1.06)),'spine_02':(V(0,.01,1.06),V(0,.01,1.18)),'spine_03':(V(0,.01,1.18),V(0,.015,1.36)),'neck_01':(V(0,.01,1.37),V(0,0,1.44)),'head':(V(0,0,1.44),V(0,0,1.62))}
for s,k in(('l',1),('r',-1)):
    q=lambda x,y,z:V(k*x,y,z); om,co,pu,no=q(.235,.015,1.315),q(.335,.02,1.085),q(.415,-.02,.885),q(.448,-.035,.795)
    J.update({f'clavicle_{s}':(q(.04,.01,1.33),om),f'upperarm_{s}':(om,co),f'lowerarm_{s}':(co,pu),f'hand_{s}':(pu,no),f'middle_01_{s}':(no,no+(no-pu)*.6)})
    qd,jo,to=q(.105,.01,.86),q(.13,-.005,.49),q(.145,.025,.115); J.update({f'thigh_{s}':(qd,jo),f'calf_{s}':(jo,to),f'foot_{s}':(to,q(.15,-.10,.035)),f'ball_{s}':(q(.15,-.10,.035),q(.155,-.18,.035))})
BO=[b for b in J if not b.startswith('middle')]
CE=dict(rosto=0,tunica=1,saia=2,braco=3,perna=4,bota=5,cabelo=6,ombro=7,bracel=8,mao=9,cinto=10,cachecol=11,mart=12,martl=13,cabo=14,misc=15)
Q4=lambda i:((i%2)/2,(i//2)/2,(i%2+1)/2,(i//2+1)/2)   # quadrante do misc: 0 ouro 1 bolsa 2 joelheira 3 sola/escuro
PC={}
def add(nome,m): PC[nome]=m; return m
def dup(nome,m): add(nome+'_l',m); add(nome+'_r',m.esp())
def monta():
    # ---- cabeca ----
    A=[(1.700,.045,.030,.060,.03),(1.690,.082,.070,.098,.06),(1.655,.104,.102,.120,.16),(1.610,.110,.113,.124,.30),(1.575,.108,.106,.122,.42),(1.545,.106,.109,.116,.52),(1.510,.100,.114,.104,.63),(1.478,.090,.116,.085,.74),(1.448,.070,.113,.062,.85),(1.428,.040,.094,.040,.93),(1.424,.018,.060,.02,1.)]
    ca=loft([dict(c=(0,0,z),rx=a,rf=f,rb=b,v=v,p=2.25) for z,a,f,b,v in A],16,CE['rosto'],'head',tampa=(1,1))
    n=M(); b=[('head',1.)]; T=lambda u,v:cel(0,u,v); I=[n.v(p,b) for p in((0,-.107,1.592),(-.017,-.106,1.52),(0,-.139,1.518),(.017,-.106,1.52),(0,-.108,1.500),(-.024,-.104,1.512),(.024,-.104,1.512))]
    for f,uv in(((0,5,2),((.5,.36),(.455,.62),(.5,.60))),((0,2,6),((.5,.36),(.5,.60),(.545,.62))),((5,4,2),((.455,.62),(.5,.67),(.5,.61))),((4,6,2),((.5,.67),(.545,.62),(.5,.61)))): n.f([I[i] for i in f],[T(*t) for t in uv])
    ca.junta(n)
    pes=membro((0,.018,1.45),(0,.022,1.33),[(0,.062,.064),(.5,.066,.068),(1,.085,.080)],10,CE['rosto'],'neck_01',rec=(0,.90,1,1.)); ca.junta(pes); add('cabeca',ca)
    o=membro((.100,.012,1.545),(.150,.030,1.578),[(0,.020,.026),(.5,.018,.026),(1,.004,.007)],6,CE['rosto'],'head',rec=(.03,.03,.16,.10),tampa=(0,1),ref=V(0,0,-1)); dup('orelha',o)
    # ---- cabelo: touca + mechas grandes ----
    C=[(1.752,.030,.030,.040,0),(1.742,.078,.080,.090,.1),(1.712,.112,.114,.128,.25),(1.672,.126,.112,.142,.4),(1.625,.128,.070,.146,.55),(1.57,.124,.045,.142,.7),(1.50,.112,.010,.126,.85),(1.44,.092,-.015,.108,1.)]
    cb=loft([dict(c=(0,.004,z),rx=a,rf=f,rb=b,v=v,p=2.1) for z,a,f,b,v in C],14,CE['cabelo'],'head',rec=(0,0,1,.45),tampa=(1,0))
    def mecha(P,r,ach=.55,pes=None,c0=V(0,.01,1.60)):
        C_=np.array(P,float); t=np.linspace(0,1,len(C_)); tt=np.linspace(0,1,7); from scipy.interpolate import make_interp_spline as sp; C2=sp(t,C_,k=min(3,len(C_)-1))(tt); rr=r*np.array([.55,.95,1.08,1.0,.80,.48,.05]); ref=[un(c-c0) for c in C2]; k=len(cb.P)
        os=lambda p,i:[('head',1.)] if p[2]>1.46 else [('head',.55),('spine_03',.45)]
        cb.junta(tubo(C2,rr,6,CE['cabelo'],os,rec=(mecha.i%4/4,.5,(mecha.i%4+1)/4,1),ref=ref,ach=ach)); mecha.i+=1
    mecha.i=0
    for k in(1,-1):
        x=lambda *p:V(k*p[0],p[1],p[2])
        mecha([x(.018,-.108,1.695),x(.042,-.126,1.738),x(.070,-.050,1.768),x(.088,.060,1.745),x(.095,.130,1.690)],.046)           # topete para tras
        mecha([x(.060,-.100,1.690),x(.108,-.092,1.722),x(.138,-.020,1.700),x(.150,.065,1.640),x(.150,.110,1.560)],.043)
        mecha([x(.090,-.085,1.672),x(.128,-.074,1.655),x(.142,-.050,1.590),x(.150,-.030,1.510),x(.168,-.045,1.440)],.034)            # lateral do rosto
        mecha([x(.112,-.030,1.700),x(.148,.000,1.650),x(.156,.030,1.560),x(.158,.045,1.470),x(.185,.040,1.395)],.044)
        mecha([x(.095,.060,1.725),x(.138,.090,1.650),x(.146,.115,1.550),x(.135,.130,1.450),x(.150,.150,1.370)],.048)
        mecha([x(.045,.080,1.755),x(.075,.142,1.670),x(.080,.160,1.560),x(.070,.160,1.450),x(.082,.185,1.350)],.050)
        mecha([x(.030,-.02,1.758),x(.050,.090,1.755),x(.045,.155,1.690),x(.040,.170,1.590),x(.050,.180,1.500)],.046)
    mecha([V(0,-.095,1.715),V(-.012,-.118,1.752),V(0,-.03,1.784),V(.005,.08,1.768),V(0,.150,1.715)],.044)
    mecha([V(0,.110,1.735),V(.0,.160,1.640),V(0,.172,1.530),V(-.01,.165,1.430),V(.01,.195,1.325)],.052)
    add('cabelo',cb)
    # ---- cachecol ----
    co=lambda p:[('spine_03',.75),('neck_01',.25)]
    ch=anel((0,.004,1.372),.105,.100,.036,14,6,CE['cachecol'],co,rec=(0,0,1,.5),gz=.034,onda=lambda t:.020*math.cos(TAU*t)); ch.junta(anel((0,-.012,1.342),.132,.130,.040,14,6,CE['cachecol'],co,rec=(0,0,1,.5),gz=.040,onda=lambda t:.030*math.cos(TAU*t)-.006*math.sin(2*TAU*t)))
    ch.junta(tubo([V(.055,.125,1.35),V(.075,.165,1.25),V(.070,.180,1.12),V(.085,.200,.98)],[.045,.062,.070,.060],6,CE['cachecol'],lambda p,i:[('spine_03',1.)],rec=(0,.5,1,1),ref=V(0,1,0),ach=.22)); add('cachecol',ch)
    # ---- tronco ----
    R=[(1.385,.085,.080,.085,0,'spine_03'),(1.350,.165,.108,.112,.10,'spine_03'),(1.300,.200,.135,.130,.22,'spine_03'),(1.225,.198,.150,.136,.40,'spine_03'),(1.140,.172,.134,.122,.60,'spine_02'),(1.050,.148,.112,.110,.80,'spine_01'),(.965,.146,.108,.112,1.,'pelvis')]
    def bt(p,i):
        z=p[2]; L=[('pelvis',.93),('spine_01',1.03),('spine_02',1.12),('spine_03',1.24)]
        for (a,za),(b_,zb) in zip(L,L[1:]):
            if z<=zb: k=np.clip((z-za)/(zb-za),0,1); return [(a,1-k),(b_,k)]
        return [('spine_03',1.)]
    add('tronco',loft([dict(c=(0,.008,z),rx=a,rf=f,rb=b,v=v,p=2.5) for z,a,f,b,v,_ in R],16,CE['tunica'],bt,tampa=(1,0)))
    # ---- saia ----
    def bs(p,i):
        fr=np.clip(.5-p[1]/.16,0,1); u=np.clip((.955-p[2])/.27,0,1)**(.60-.28*fr)*(.80+.18*fr); s_=np.clip(.5+p[0]/(.20-.09*fr),0,1); return [('pelvis',1-u),('thigh_l',u*s_),('thigh_r',u*(1-s_))]
    def fs(P,i,u):
        k=i/4; a=TAU*u; w=math.cos(a*8)*.010*k; o=un(V(P[0],P[1],0)); P=P+o*w
        if abs(u-.5)<.10: P=P+V(0,-.010*k,-.055*k)
        if min(u,1-u)<.10: P=P+V(0,.008*k,-.03*k)
        return P
    add('saia',loft([dict(c=(0,.008,z),rx=a,rf=f,rb=b,v=v,p=2.4) for z,a,f,b,v in((.965,.154,.118,.122,0),(.90,.200,.172,.160,.25),(.83,.232,.204,.186,.5),(.755,.250,.218,.202,.78),(.690,.258,.222,.210,1.))],20,CE['saia'],bs,forma=fs))
    # ---- cinto, fivela, bolsa ----
    ci=loft([dict(c=(0,.008,z),rx=a,rf=f,rb=b,v=v,p=2.5) for z,a,f,b,v in((1.002,.150,.113,.115,0),(.998,.163,.128,.130,.08),(.938,.170,.134,.136,.92),(.934,.155,.12,.12,1.))],16,CE['cinto'],'pelvis')
    g=(0,0,.5,.5); y=-.132
    for c,h in(((0,y,1.000),(.052,.011,.011)),((0,y,.936),(.052,.011,.011)),((-.043,y,.968),(.010,.011,.036)),((.043,y,.968),(.010,.011,.036)),((.004,y-.006,.968),(.040,.007,.007))): ci.junta(caixa(c,h,CE['misc'],'pelvis',.004,rec=g))
    E=np.array([[math.cos(.5),-math.sin(.5),0],[math.sin(.5),math.cos(.5),0],[0,0,1]]).T; ci.junta(caixa((-.182,-.088,.905),(.056,.036,.062),CE['misc'],[('pelvis',.7),('thigh_r',.3)],.014,E,rec=(.5,0,1,.5))); add('cinto',ci)
    # ---- ombreiras ----
    om=J['upperarm_l'][0]; ob=[('clavicle_l',.62),('upperarm_l',.38)]; ang=.55; Xo=V(math.cos(ang),0,-math.sin(ang)); Zo=V(math.sin(ang),0,math.cos(ang)); Yo=V(0,1,0); omb=M()
    for c0,rx,ry,h,a0,rec in((om+Xo*.055-Zo*.030,.104,.116,.075,.26,(0,.5,1,1)),(om+Xo*.012+Zo*.012,.118,.132,.098,.10,(0,0,1,.5))):
        L=[]
        for i,t in enumerate((.12,.42,.75,1.02,1.25,1.42)): a=t*math.pi/2.9; L.append(dict(c=c0+Zo*(h*math.cos(a)*1.0),rx=rx*math.sin(a)/math.sin(1.42*math.pi/2.9),ry=ry*math.sin(a)/math.sin(1.42*math.pi/2.9),X=Xo,Y=Yo,v=i/5))
        L[-1]['rx']*=1.05; L[-1]['ry']*=1.05
        omb.junta(loft(L,12,CE['ombro'],lambda p,i:ob,rec=rec,tampa=(1,0),p=2.3)); u=L[-1]; omb.junta(anel(u['c'],u['rx'],u['ry'],.013,14,5,CE['misc'],ob,rec=g,X=Xo,Y=Yo))
    # crista
    dup('ombreira',omb)
    # ---- bracos ----
    a,c,p=J['upperarm_l'][0],J['upperarm_l'][1],J['lowerarm_l'][1]
    br=membro(a-(c-a)*.12,c+(c-a)*.02,[(0,.066,.070,0,0),(.22,.080,.084,0,.10),(.45,.078,.082,0,.24),(.60,.082,.084,0,.33),(.62,.092,.096,0,.35),(.72,.090,.094,0,.42),(.74,.082,.086,0,.44),(.76,.092,.096,0,.46),(.90,.088,.092,0,.56),(.98,.068,.072,0,.62),(1.05,.056,.060,0,.64)],10,CE['braco'],'upperarm_l',tampa=(1,1))
    br.junta(membro(c-(p-c)*.10,p,[(0,.056,.060,0,.64),(.16,.072,.076,.006,.70),(.38,.080,.082,.006,.80),(.60,.070,.072,0,.92),(1.,.050,.052,0,1.)],10,CE['braco'],'lowerarm_l',tampa=(1,0))); dup('braco',br)
    bc=membro(c+(p-c)*.36,p+(p-c)*.06,[(0,.080,.082,0,0),(.02,.102,.104,0,.04),(.12,.100,.102,0,.14),(.60,.082,.084,0,.62),(.92,.073,.075,0,.92),(1.,.060,.062,0,1.)],10,CE['bracel'],'lowerarm_l'); dup('bracelete',bc)
    # ---- maos fechadas ----
    d=un(p-c); X,Y=eixos(d); X=X*np.sign(X[0]); E=np.stack([X,Y,-d],1); h0=J['hand_l'][0]; ma=caixa(h0+d*.056,(.047,.064,.058),CE['mao'],'hand_l',.016,E,rec=(0,0,.5,1))
    for i in range(4): ma.junta(caixa(h0+d*(.102)-X*.032+Y*(-.047+.031*i),(.042,.0152,.029),CE['mao'],'hand_l',.006,E,rec=(.5,0,1,.5)))
    ma.junta(caixa(h0+d*.064-X*.040-Y*.064,(.022,.017,.040),CE['mao'],'hand_l',.007,E,rec=(.5,0,1,.5))); dup('mao',ma); J['PEG_l']=h0+d*.092-X*.046; J['PEG_r']=J['PEG_l']*V(-1,1,1)
    # ---- pernas ----
    a,c,p=J['thigh_l'][0],J['calf_l'][0],J['calf_l'][1]
    pe=membro(a+V(0,0,.05),c-(c-a)*.02,[(0,.080,.088,0,0),(.25,.084,.090,0,.14),(.55,.092,.098,-.004,.30),(.85,.088,.094,-.004,.46),(1.0,.076,.080,0,.52)],10,CE['perna'],'thigh_l')
    pe.junta(membro(c-(p-c)*.05,p,[(0,.070,.074,0,.50),(.10,.082,.086,0,.56),(.32,.092,.100,.012,.70),(.6,.078,.082,.006,.86),(1,.05,.05,0,1.)],10,CE['perna'],'calf_l',tampa=(1,0))); dup('perna',pe)
    jl=[('thigh_l',.45),('calf_l',.55)]; F=V(0,-1,0); jo_=c+V(.002,-.100,.006); m=M(); rg=(0,.5,.5,1); T=lambda u,v:cel(CE['misc'],u,v,*rg)
    cont=[(0,.120),(.066,.084),(.088,.012),(.062,-.070),(0,-.124),(-.062,-.070),(-.088,.012),(-.066,.084)]; dentro=[(0,.062),(.034,.042),(.044,.004),(.030,-.040),(0,-.070),(-.030,-.040),(-.044,.004),(-.034,.042)]
    I0=[m.v(jo_+V(x,.014+.0*abs(x)+(x/.088)**2*.030,z),jl) for x,z in cont]; I1=[m.v(jo_+V(x,-.030+(x/.088)**2*.018,z),jl) for x,z in dentro]; ce=m.v(jo_+V(0,-.046,.004),jl); uv=lambda x,z:T(.5+x/.195,.5-z/.262)
    for i in range(8): j=(i+1)%8; m.f((I0[i],I0[j],I1[j],I1[i]),[uv(*cont[i]),uv(*cont[j]),uv(*dentro[j]),uv(*dentro[i])]); m.f((I1[i],I1[j],ce),[uv(*dentro[i]),uv(*dentro[j]),uv(0,.004)])
    m.junta(membro(c+V(0,0,.028),c-V(0,0,.014),[(0,.084,.088),(.1,.089,.093),(.9,.089,.093),(1,.084,.088)],10,CE['cinto'],jl,rec=(0,0,1,1))); dup('joelheira',m)
    # ---- botas ----
    bo=membro(c+(p-c)*.40,p+V(0,.004,-.03),[(0,.080,.088,.010,0),(.03,.106,.112,.010,.03),(.10,.110,.116,.010,.10),(.30,.102,.108,.010,.24),(.33,.082,.088,.008,.27),(.62,.074,.080,.004,.50),(.86,.074,.084,0,.66),(1.0,.074,.088,0,.72)],12,CE['bota'],'calf_l')
    fo=J['foot_l'][0]; px=fo[0]+.004; bf=lambda q,i:[('foot_l',1.)] if q[1]>-.11 else [('foot_l',.35),('ball_l',.65)]
    pf=[(.100,.052,.030,.070,.050),(.070,.074,.030,.108,.068),(.010,.080,.030,.140,.080),(-.055,.082,.030,.118,.076),(-.115,.092,.030,.092,.066),(-.165,.088,.030,.074,.056),(-.205,.062,.032,.056,.048)]
    bo.junta(loft([dict(c=(px+(.006 if y<-.1 else 0),y,(zt+zb)/2),rx=w,rf=(zt-zb)/2,rb=(zt-zb)/2,X=V(1,0,0),Y=V(0,0,-1),v=.74+.26*i/6,p=2.7) for i,(y,w,zb,zt,_) in enumerate(pf)],10,CE['bota'],bf,tampa=(1,1)))
    so=loft([dict(c=(px+(.006 if y<-.1 else 0),y,.017),rx=w*1.07,rf=.017,rb=.017,X=V(1,0,0),Y=V(0,0,-1),v=i/6,p=5)|dict(c=(px+(.006 if y<-.1 else 0),y,.017+(.016 if y<-.2 else .004 if y<-.15 else 0))) for i,(y,w,*_) in enumerate(((.112,.058),(.072,.078),(.01,.082),(-.055,.084),(-.115,.094),(-.168,.090),(-.214,.060)))],8,CE['misc'],bf,rec=(.55,.55,.90,.95),tampa=(1,1),fase=.5); bo.junta(so)
    bo.junta(anel(p+V(0,.008,.020),.077,.086,.010,12,5,CE['cinto'],'calf_l',rec=(0,0,1,1))); dup('bota',bo)
    # ---- martelo: cabo em z, pegada em 0 ----
    H=('MART'); ma=membro((0,0,.62),(0,0,-.40),[(0,.021,.021),(.5,.022,.022),(1,.021,.021)],8,CE['cabo'],H); y0=.68
    ff={'y-':(CE['mart'],(0,0,1,1)),'y+':(CE['mart'],(0,0,1,1)),'x+':(CE['martl'],(0,0,.5,1)),'x-':(CE['martl'],(0,0,.5,1)),'z+':(CE['martl'],(.5,0,1,1)),'z-':(CE['martl'],(.5,0,1,1))}
    ma.junta(caixa((0,0,y0),(.168,.100,.108),CE['mart'],H,.024,faces=ff))
    for k in(1,-1): ma.junta(caixa((k*.178,0,y0),(.024,.112,.120),CE['martl'],H,.016,rec=(0,0,.5,1),faces={'y-':(CE['misc'],(0,0,.5,.5)),'y+':(CE['misc'],(0,0,.5,.5)),'z+':(CE['misc'],(0,0,.5,.5)),'z-':(CE['misc'],(0,0,.5,.5))}))
    ma.junta(membro((0,0,y0+.145),(0,0,y0+.10),[(0,.018,.018),(.5,.044,.044),(1,.05,.05)],8,CE['misc'],H,rec=g,tampa=(1,0))); ma.junta(membro((0,0,y0-.10),(0,0,y0-.18),[(0,.052,.052),(.35,.050,.050),(.5,.034,.034),(.8,.036,.036),(1,.026,.026)],8,CE['misc'],H,rec=g)); ma.junta(membro((0,0,-.37),(0,0,-.46),[(0,.026,.026),(.3,.036,.036),(.7,.036,.036),(1,.016,.016)],8,CE['misc'],H,rec=g,tampa=(1,1))); add('martelo',ma)
    return PC
# ================= PINTURA =================
AZ,CR,OU,AC,CO,PE,CA,EC=(44,72,124),(200,184,150),(190,142,62),(128,132,142),(110,72,46),(214,152,112),(190,140,74),(58,54,66)
def atlas():
    X,Yy=np.meshgrid(np.arange(T),np.arange(T)); C=[None]*16
    # rosto (u .5 = frente)
    c=base(PE,cima=.10,baixo=.20,br=.03,sx=30,sy=12); bl=lambda x,y,sx,sy:np.exp(-((X-x)/sx)**2-((Yy-y)/sy)**2)
    lz=1+.10*bl(256,150,60,45)+.10*bl(256,262,14,40)+.08*(bl(205,300,26,16)+bl(307,300,26,16))-.22*(bl(212,246,34,14)+bl(300,246,34,14))-.18*(bl(180,372,22,60)+bl(332,372,22,60))-.16*bl(256,350,40,8)-.30*np.clip((Yy-452)/60,0,1); c=tom(c,lz); c=mist(c,np.ones_like(c)*V3(.86,.42,.32),.28*(bl(198,322,26,20)+bl(314,322,26,20)+.6*bl(256,322,14,12)))
    for k in(1,-1):
        x=lambda a:256+k*a; ol=mk(poli([(x(20),250),(x(32),236),(x(52),234),(x(70),246),(x(52),258),(x(32),259)]),b=.6); c=mist(c,np.ones_like(c)*V3(.93,.92,.90),ol); ir=mk(lambda d,q:d.ellipse([(x(43)-11)*q,235*q,(x(43)+11)*q,259*q],fill=255))*ol; c=mist(c,np.ones_like(c)*V3(.13,.36,.74),ir); c=mist(c,np.ones_like(c)*V3(.35,.68,.95),mk(lambda d,q:d.ellipse([(x(43)-7)*q,247*q,(x(43)+7)*q,258*q],fill=255),b=1.5)*ol); c=mist(c,np.zeros_like(c)+.04,mk(lambda d,q:d.ellipse([(x(43)-5)*q,241*q,(x(43)+5)*q,252*q],fill=255))*ol); c=mist(c,np.ones_like(c),mk(lambda d,q:d.ellipse([(x(43)-6)*q,239*q,(x(43)-1)*q,244*q],fill=255)))
        c=mist(c,np.ones_like(c)*V3(.20,.09,.06),mk(linha([(x(17),250),(x(31),235),(x(52),232),(x(73),245)],5.5),b=.5)); c=mist(c,np.ones_like(c)*V3(.55,.28,.18),.7*mk(linha([(x(30),262),(x(52),262),(x(66),253)],2.5),b=.8))
        c=mist(c,np.ones_like(c)*V3(.42,.23,.09),mk(poli([(x(13),226),(x(18),212),(x(48),202),(x(80),214),(x(84),224),(x(50),215),(x(20),230)]),b=.7)); c=mist(c,np.ones_like(c)*V3(.70,.44,.18),.7*mk(linha([(x(22),214),(x(48),206),(x(72),213)],3),b=1))
        c=mist(c,np.ones_like(c)*V3(.45,.20,.13),.9*mk(lambda d,q:d.ellipse([(x(8)-4)*q,326*q,(x(8)+4)*q,331*q],fill=255),b=.8))
    c=mist(c,np.ones_like(c)*V3(.40,.16,.12),mk(linha([(222,370),(240,366),(256,369),(272,366),(290,370)],4.5),b=.6)); c=mist(c,np.ones_like(c)*V3(.82,.46,.36),.75*mk(poli([(232,374),(280,374),(268,385),(244,385)]),b=1.5))
    bb=mk(poli([(226,402),(238,394),(256,398),(274,394),(286,402),(280,436),(256,456),(232,436)]),b=2); c=mist(c,base((178,116,46),br=.16,sx=3,sy=16),bb*.95); c=mist(c,np.ones_like(c)*V3(.62,.38,.15),.8*mk(poli([(212,356),(256,346),(300,356),(296,363),(256,354),(216,363)]),b=1.4))
    som=np.clip((np.abs(X-256)-90)/70,0,1); c=mist(c,c*V3(.84,.77,.76),som*.8); C[0]=c
    # tunica
    c=base(AZ,cima=.22,baixo=.30); XX=X*2.25; q=np.abs(((XX+Yy)%72)-36)<2.6; q2=np.abs(((XX-Yy)%72)-36)<2.6; ls=G((q|q2).astype(float),.9); al=((XX+Yy)%72-36)/36*((XX-Yy)%72-36)/36; c=tom(c,1-.38*ls+.10*np.roll(ls,3,0)+.06*(1-np.abs(al)))
    pa=[(178,-9),(334,-9),(318,300),(312,520),(200,520),(194,300)]; m=mk(poli(pa)); fr=base((50,82,140),cima=.26,baixo=.30); fr=tom(fr,1+.14*bl(256,190,50,110)-.10*mk(linha([(230,300),(236,512)],10),b=7)-.12*mk(linha([(286,330),(278,512)],10),b=7)); c=mist(c,fr,m); tr=mk(linha([(178,-9),(194,300),(200,520)],19))+mk(linha([(334,-9),(318,300),(312,520)],19)); tr=np.clip(tr,0,1); c=tom(c,1-.45*np.clip(G(tr,5)*1.4-tr,0,1)); c=mist(c,base(CR,cima=.12,baixo=.35,br=.09,sx=6,sy=14),tr); c=relevo(c,tr,.25,.0)
    fl=mk(flor(256,252,104,.46)); c=tom(c,1-.45*np.clip(np.roll(G(fl,3),5,0)-fl,0,1)); c=mist(c,base(OU,cima=.0,baixo=.0,br=.10,sx=10,sy=8)*(1.25-.55*((Yy-150)/220)[...,None].clip(0,1)),fl); c=borda(c,fl,(255,236,150),4,.9); c=relevo(c,fl,.5,.0)
    for z in((0,30),(512,-30)):   # correias nas costas em X e na frente do ombro
        L=mk(linha([(z[0]+(60 if z[0]==0 else -60),-5),(z[0]+(70 if z[0]==0 else -70),520)],24)); c=tom(c,1-.35*np.clip(np.roll(G(L,4),4,1)-L,0,1)); c=mist(c,base(CO,cima=.2,baixo=.3,br=.1),L); c=borda(c,L,(214,150,92),3,.7)
    for xx in(150,362):
        L=mk(linha([(xx,-5),(xx+(4 if xx<256 else -4),520)],26)); c=tom(c,1-.35*np.clip(G(L,5)*1.3-L,0,1)); c=mist(c,base(CO,cima=.2,baixo=.3,br=.1),L); c=borda(c,L,(214,150,92),3,.7)
        r=mk(lambda d,q:d.ellipse([(xx-11)*q,96*q,(xx+11)*q,118*q],fill=255)); c=mist(c,base(OU,br=.03)*1.0,r); c=borda(c,r,(255,240,170),4,1)
    C[1]=tom(c,1-.30*np.clip((60-Yy)/60,0,1))
    # saia
    c=base(AZ,cima=.05,baixo=.32); c=tom(c,1-.36*ls+.10*np.roll(ls,3,0)); do=.5+.5*np.cos(TAU*X/T*8); c=tom(c,1+.16*(do-.5)*np.clip(Yy/250,0,1)); m=((X>202)&(X<310)).astype(float); c=mist(c,tom(base((50,82,140),cima=.05,baixo=.30),1-.16*mk(linha([(236,60),(228,512)],14),b=9)+.12*mk(linha([(262,60),(268,512)],14),b=9)),G(m,.6)); tr=np.clip(mk(linha([(200,0),(198,512)],17))+mk(linha([(312,0),(314,512)],17)),0,1); ba=G((Yy>470).astype(float),.8); tr=np.maximum(tr,ba); c=tom(c,1-.45*np.clip(G(tr,6)*1.4-tr,0,1)); c=mist(c,base(CR,cima=.12,baixo=.12,br=.10,sx=16,sy=8),tr); c=relevo(c,tr,.25,.25); c=tom(c,1-.45*np.clip((70-Yy)/70,0,1)); C[2]=c
    # braco: v 0-.33 manga azul, .35-.42 malha, .46-.60 punho creme, .64+ pele
    c=base(AZ,cima=.25,baixo=.0); c=tom(c,1-.36*ls+.10*np.roll(ls,3,0)); y=Yy/T
    mal=base((112,118,134),cima=.1,baixo=.0,br=.03); an=np.sin(X/T*TAU*26+(Yy//11%2)*math.pi)*np.sin(Yy/11*math.pi); mal=tom(mal,1+.55*an-.15); c=mist(c,mal,G(((y>.335)&(y<.45)).astype(float),.7)); cr=tom(base(CR,cima=.0,baixo=.0,br=.10,sx=40,sy=5),1.08-.5*np.abs((y-.52)/.10)**2-.28*mk(linha([(0,262),(160,276),(340,258),(512,268)],7),b=3)-.22*mk(linha([(0,292),(200,284),(512,298)],6),b=3)); c=mist(c,cr,G(((y>.445)&(y<.615)).astype(float),.7)); pl=tom(base(PE,cima=0,baixo=0,br=.035,sx=8,sy=30),1.02+.14*np.cos((X/T-.5)*TAU)-.30*np.clip((y-.86)/.14,0,1)-.42*np.clip((.68-y)/.06,0,1)-.16*mk(linha([(190,350),(214,470)],8),b=5)-.16*mk(linha([(330,350),(300,470)],8),b=5)); c=mist(c,pl,G((y>.615).astype(float),.7)); C[3]=c
    # perna
    c=base(EC,cima=.25,baixo=.25,br=.07,sx=20,sy=9); c=tom(c,1+.20*np.cos((X/T-.5)*TAU))
    for y0,s in((40,1),(90,-1),(215,1),(245,-1),(262,1),(300,1),(420,-1)): c=tom(c,1-.30*mk(linha([(150,y0),(250,y0+14*s),(380,y0-6*s)],6),b=3)+.18*mk(linha([(160,y0+8),(250,y0+22*s),(370,y0+3)],4),b=3))
    C[4]=c
    # bota
    c=base((132,78,40),cima=.18,baixo=.25,br=.10,sx=14,sy=10); c=tom(c,1+.18*np.cos((X/T-.5)*TAU)); du=G((y<.255).astype(float),.8); c=mist(c,tom(base((160,100,54),cima=.0,baixo=.0,br=.10,sx=26,sy=5),1.12-.35*(y/.25)),du); c=borda(c,du,(236,178,112),6,.9); c=tom(c,1-.5*np.clip((y-.25)/.03,0,1)*np.clip((.33-y)/.06,0,1))
    pts=mk(lambda d,k:[d.line([(x*k,112*k),((x+9)*k,112*k)],fill=255,width=3*k) for x in range(4,512,18)]); c=tom(c,1+.5*pts); 
    for y0 in(190,232,268,306,336): c=tom(c,1-.34*mk(linha([(120,y0+8),(200,y0-4),(256,y0+7),(330,y0-5),(400,y0+6)],6),b=2.5)+.22*mk(linha([(130,y0+17),(200,y0+5),(256,y0+16),(330,y0+4),(390,y0+14)],4),b=2.5))
    pt_=G((y>.90).astype(float),1.2); c=mist(c,tom(base((104,58,30),cima=0,baixo=0,br=.08),1.1),pt_*.0+G(((y>.905)).astype(float),1)); c=borda(c,G((y>.905).astype(float),.8),(226,164,100),4,.8); C[5]=c
    # cabelo: topo touca, embaixo 4 mechas
    f=pinc(sx=2.2,sy=70); c=tom(np.ones((T,T,3))*V3(*CA)/255,1+.09*np.clip(f,-1.4,1.4)); vt=np.where(Yy<256,Yy/230,(Yy-256)/256); c=tom(c,np.where(Yy<256,.84+.08*np.cos(X/T*TAU),.74+.42*np.exp(-((vt-.30)/.20)**2)+.16*np.exp(-((vt-.68)/.10)**2)-.22*np.clip(vt-.8,0,.2)*5)); 
    lx=(X%128)/128; c=tom(c,np.where(Yy>=256,1+.16*np.cos((lx-.0)*TAU),1)); 
    for i in range(4):
        for x0,l,s in((14,4,-1),(34,3,1),(50,5,-1),(70,3,1),(92,4,-1),(112,3,1)): c=tom(c,1+.20*s*mk(linha([(i*128+x0,262),(i*128+x0+5,350),(i*128+x0-3,430),(i*128+x0+4,508)],l),b=1.1))
    C[6]=c
    # ombreira: 2 metades
    c=base(AC,cima=0,baixo=0,br=.022,sx=30,sy=6); w=(Yy%256)/256; c=tom(c,1.30-.62*w-.20*np.cos((X/T)*TAU*2+.6)*w); br_=np.exp(-((w-.34+.05*np.cos(X/T*TAU*3))/.07)**2); c=mist(c,np.ones_like(c)*V3(.93,.95,1.),.50*br_*(.6+.4*np.clip(pinc(sx=22,sy=3),-1,1))); 
    ris=mk(lambda d,k:[d.line([(x*k,y_*k),((x+a)*k,(y_+b)*k)],fill=255,width=int(1.6*k)) for x,y_,a,b in [(rng.randint(0,500),rng.randint(20,500),rng.randint(-26,26),rng.randint(4,20)) for _ in range(34)]]); c=tom(c,1-.35*ris+.35*np.roll(ris,2,0)); fx=np.exp(-((w-.80)/.018)**2)+np.exp(-((w-.72)/.012)**2); c=tom(c,1-.5*np.exp(-((w-.77)/.022)**2)+.25*np.exp(-((w-.735)/.014)**2)+.3*np.clip((w-.95)*20,0,1))
    rb=mk(lambda d,k:[d.ellipse([(x-8)*k,(y_-8)*k,(x+8)*k,(y_+8)*k],fill=255) for y_ in(226,482) for x in range(21,512,43)]); c=tom(c,1-.5*np.clip(np.roll(G(rb,2),4,0)-rb,0,1)); c=mist(c,base(OU,cima=0,baixo=0,br=.04)*1.05,rb); c=borda(c,rb,(255,244,190),4,1); C[7]=c
    # bracelete
    c=base((112,66,36),cima=.12,baixo=.25,br=.10,sx=12,sy=12); c=tom(c,1+.14*np.cos((X/T-.5)*TAU)); pl=mk(lambda d,k:d.polygon([(a*k,b*k) for a,b in((186,70),(326,70),(336,250),(256,452),(176,250))],fill=255)); c=tom(c,1-.5*np.clip(G(pl,7)*1.5-pl,0,1)); c=mist(c,tom(base(AC,cima=.35,baixo=.35,br=.05),1+.25*(X<256)-.10),pl); c=borda(c,pl,(240,244,255),7,.9); c=tom(c,1-.35*mk(linha([(256,80),(256,440)],4),b=1)+.3*mk(linha([(261,80),(261,440)],3),b=1))
    for y0 in(150,330,440):
        L=np.exp(-((Yy-y0)/17.)**8)*(1-pl); c=mist(c,base((82,46,26),cima=0,baixo=0,br=.08),L); c=borda(c,L,(206,142,84),4,.8); r=mk(lambda d,k:[d.ellipse([(x-9)*k,(y0-9)*k,(x+9)*k,(y0+9)*k],fill=255) for x in(60,130,382,452)])*(1-pl); c=mist(c,base(OU,cima=0,baixo=0,br=.03),r); c=borda(c,r,(255,244,190),4,1)
    e=G((y<.13).astype(float),.8); c=mist(c,tom(base((150,94,52),cima=0,baixo=0,br=.08),1.1),e); c=borda(c,e,(236,180,116),5,.9); C[8]=c
    # mao: esquerda palma/dorso couro, direita dedos (couro no topo, pele na ponta)
    c=base((104,60,34),cima=.2,baixo=.35,br=.10,sx=12,sy=12); D=np.clip((X-256)/256,0,1); pd=tom(base(PE,cima=0,baixo=0,br=.04),1.1-.35*(Yy%256)/256); mk_=G(((X>256)&((Yy%256)>104)).astype(float),1.2); c=mist(c,pd,mk_); c=tom(c,1-.45*np.exp(-(((Yy%256)-104)/7.)**2)*(X>256)); 
    ln=np.clip(sum(np.exp(-((X-a)/3.)**2) for a in(66,128,190))*(X<256)*(Yy>200),0,1); c=tom(c,1-.4*ln); c=tom(c,1+.35*(np.exp(-((X-128)/90.)**2)*np.exp(-((Yy-120)/60.)**2))*(X<256)); e=((X%256<9)|(X%256>247)|(Yy%256<9)).astype(float); c=tom(c,1+.30*G(e,2)); C[9]=c
    # cinto
    c=base((116,66,34),cima=.15,baixo=.35,br=.10,sx=34,sy=6); e=((Yy<40)|(Yy>472)).astype(float); c=tom(c,1-.35*np.exp(-((Yy-52)/6.)**2)-.35*np.exp(-((Yy-460)/6.)**2)); c=mist(c,tom(base((160,100,54),cima=0,baixo=0,br=.1),1.1),G(e,1)*.8)
    pts=mk(lambda d,k:[d.line([(x*k,yy*k),((x+11)*k,yy*k)],fill=255,width=6*k) for yy in(84,428) for x in range(4,512,24)]); c=mist(c,np.ones_like(c)*V3(.90,.70,.42),pts*.8); C[10]=c
    # cachecol
    c=base(CR,cima=.0,baixo=.0,br=.08,sx=34,sy=6); w=(Yy%256)/256; c=tom(c,np.where(Yy<256,1.02+.20*np.cos(w*TAU),1.06-.22*w))
    for i in range(9): y0=14+i*28; c=tom(c,1-.26*mk(linha([(0,y0),(130,y0+16),(270,y0-6),(400,y0+14),(512,y0)],6),b=2.5)+.18*mk(linha([(0,y0+9),(130,y0+25),(270,y0+3),(400,y0+23),(512,y0+9)],5),b=2.5))
    e=G((Yy>478).astype(float),1); c=mist(c,tom(base(AZ,cima=0,baixo=0),1.05),G(((Yy>440)&(Yy<466)).astype(float),1)); c=tom(c,1-.3*e*(np.sin(X/T*TAU*24)>0)); C[11]=c
    # martelo face e lados
    c=base((132,136,150),cima=.22,baixo=.34,br=.07,sx=24,sy=8); qd=mk(lambda d,k:d.rounded_rectangle([44*k,44*k,468*k,468*k],radius=26*k,fill=255)); fr=c; c=tom(c,1.10-.22*G(qd,1)); g_=G(qd,3); c=tom(c,1+.9*np.clip(np.roll(g_,5,0)-np.roll(g_,-5,0),-.5,.0)*-1-.9*np.clip(np.roll(g_,5,0)-np.roll(g_,-5,0),0,.5)*-0); c=tom(c,1-.55*np.clip(np.roll(G(1-qd,3),6,0)*qd,0,1))
    ris=mk(lambda d,k:[d.line([(x*k,y_*k),((x+a)*k,(y_+b)*k)],fill=255,width=int(2.2*k)) for x,y_,a,b in [(rng.randint(20,480),rng.randint(20,480),rng.randint(-34,34),rng.randint(-20,20)) for _ in range(22)]]); c=tom(c,1-.4*ris+.4*np.roll(ris,2,0)); fl=mk(flor(256,262,136)); c=tom(c,1+.6*np.clip(fl-np.roll(G(fl,1.5),-5,0),0,1)*0); c=tom(c,1-.5*np.clip(np.roll(G(fl,3),6,0)-fl,0,1)); c=mist(c,base(OU,cima=.25,baixo=.35,br=.08,sx=12,sy=8),fl); c=borda(c,fl,(255,240,170),6,1.); e=1-mk(lambda d,k:d.rounded_rectangle([9*k,9*k,503*k,503*k],radius=8*k,fill=255),b=3); c=mist(c,np.ones_like(c)*V3(.90,.93,1.),e*.75); C[12]=c
    c=base((126,130,146),cima=.2,baixo=.35,br=.08,sx=20,sy=8); xm=X%256; qd=G(((xm>30)&(xm<226)&(Yy>36)&(Yy<476)).astype(float),1.5); c=tom(c,1.12-.24*qd); c=tom(c,1-.5*np.clip(np.roll(G(1-qd,4),7,0)*qd,0,1)); 
    for a in(70,128,186):
        for b in(110,256,402): r=mk(lambda d,k:[d.polygon([((a+o)*k,(b-26)*k),((a+o+20)*k,b*k),((a+o)*k,(b+26)*k),((a+o-20)*k,b*k)],fill=255) for o in(0,)]); c=tom(c,1+.5*np.clip(np.roll(G(r,1.5),-3,0)-np.roll(G(r,1.5),3,0),0,1)*r*2-.4*np.clip(np.roll(G(r,2),5,0)-r,0,1))
    e=((xm<10)|(xm>246)|(Yy<14)|(Yy>498)).astype(float); c=mist(c,np.ones_like(c)*V3(.90,.93,1.),G(e,2.5)*.7); C[13]=c
    # cabo
    c=base((140,88,46),cima=.0,baixo=.0,br=.16,sx=5,sy=60); c=tom(c,1+.20*np.cos((X/T-.5)*TAU)); 
    for a,b in((.44,.80),(.94,1.)):
        m=G(((y>a)&(y<b)).astype(float),1); cr=base((84,44,26),cima=0,baixo=0,br=.06); dg=((Yy+X*.18)%34)/34; cr=tom(cr,1.25-.65*dg-.5*(dg>.90)); c=mist(c,cr,m)
    C[14]=c
    # misc
    c=np.zeros((T,T,3)); h=T//2; o=base(OU,h,h,cima=.25,baixo=.45,br=.10,sx=16,sy=5); o=tom(o,1+.22*np.exp(-((np.arange(h)[:,None]-60)/18.)**2)*np.ones((h,h))); c[:h,:h]=o
    b_=base((134,82,44),h,h,cima=.22,baixo=.35,br=.10,sx=12,sy=9); ab=mk(poli([(0,0),(256,0),(256,96),(150,132),(106,132),(0,96)]),h,h); b_=tom(b_,1-.55*np.clip(np.roll(G(ab,4),7,0)-ab,0,1)); b_=mist(b_,base((164,104,58),h,h,cima=.2,baixo=.2,br=.1),ab); b_=borda(b_,ab,(240,186,120),5,.9); r=mk(lambda d,k:d.ellipse([112*k,96*k,144*k,128*k],fill=255),h,h); b_=mist(b_,base(OU,h,h,cima=0,baixo=0),r); b_=borda(b_,r,(255,244,190),5,1); c[:h,h:]=b_
    a_=base(AC,h,h,cima=.32,baixo=.42,br=.06,sx=14,sy=6); xx,yy=np.meshgrid(np.arange(h),np.arange(h)); a_=tom(a_,1+.22*(xx<128)-.12); e=(np.abs((xx-128)/112.)**1.7+np.abs((yy-128)/122.)**1.7); a_=mist(a_,np.ones_like(a_)*V3(.90,.68,.24),G((e>.80).astype(float),1.5)*.95); a_=tom(a_,1-.4*np.exp(-((e-.76)/.05)**2)+.4*np.exp(-((xx-128)/4.)**2)*(e<.7)); c[h:,:h]=a_
    c[h:,h:]=base((64,38,24),h,h,cima=.4,baixo=.2,br=.10); C[15]=c
    A=np.zeros((T*4,T*4,3))
    for i in range(16): A[(i//4)*T:(i//4+1)*T,(i%4)*T:(i%4+1)*T]=C[i]
    return A
if __name__=='__main__':
    P=monta(); print({k:len(m.F) for k,m in P.items()},'triangulos',sum(sum(len(f)-2 for f in m.F) for m in P.values())); salva(atlas()).save('atlas.png')
