# Dallarian low poly, estilo MMORPG pintado a mao: geometria simples + atlas pintado em codigo
from malha import *; import pinta_lp as pt; from pinta_lp import *
J={'Root':(V(0,0,0),V(0,.1,0)),'pelvis':(V(0,.01,.88),V(0,.01,.96)),'spine_01':(V(0,.01,.96),V(0,.01,1.06)),'spine_02':(V(0,.01,1.06),V(0,.01,1.18)),'spine_03':(V(0,.01,1.18),V(0,.015,1.36)),'neck_01':(V(0,.01,1.37),V(0,0,1.44)),'head':(V(0,0,1.44),V(0,0,1.62))}
for s,k in(('l',1),('r',-1)):
    q=lambda x,y,z:V(k*x,y,z); om,co,pu,no=q(.256,.015,1.318),q(.372,.022,1.092),q(.462,-.022,.886),q(.496,-.038,.796)
    J.update({f'clavicle_{s}':(q(.04,.01,1.33),om),f'upperarm_{s}':(om,co),f'lowerarm_{s}':(co,pu),f'hand_{s}':(pu,no),f'middle_01_{s}':(no,no+(no-pu)*.6)})
    qd,jo,to=q(.112,.01,.86),q(.158,-.010,.49),q(.188,.025,.125); J.update({f'thigh_{s}':(qd,jo),f'calf_{s}':(jo,to),f'foot_{s}':(to,q(.196,-.10,.035)),f'ball_{s}':(q(.196,-.10,.035),q(.202,-.18,.035))})
BO=[b for b in J if not b.startswith('middle')]
CE=dict(rosto=0,tunica=1,saia=2,braco=3,perna=4,bota=5,cabelo=6,ombro=7,bracel=8,mao=9,cinto=10,cachecol=11,mart=12,martl=13,cabo=14,misc=15)
Q4=lambda i:((i%2)/2,(i//2)/2,(i%2+1)/2,(i//2+1)/2)   # quadrante do misc: 0 ouro 1 bolsa 2 joelheira 3 sola/escuro
PC={}
def add(nome,m): PC[nome]=m; return m
def dup(nome,m): add(nome+'_l',m); add(nome+'_r',m.esp())
def monta():
    # ---- cabeca e cabelo: cabeca.py ----
    import cabeca; ca,o,cb=cabeca.monta_cabeca(); add('cabeca',ca); dup('orelha',o); add('cabelo',cb)
    # ---- cachecol ----
    co=lambda p:[('spine_03',.75),('neck_01',.25)]
    ch=anel((0,.004,1.372),.105,.100,.036,14,6,CE['cachecol'],co,rec=(0,0,1,.5),gz=.034,onda=lambda t:.020*math.cos(TAU*t)); ch.junta(anel((0,-.012,1.342),.132,.130,.040,14,6,CE['cachecol'],co,rec=(0,0,1,.5),gz=.040,onda=lambda t:.034*math.cos(TAU*t)-.026*max(0,1-abs(t-.5)/.12)-.008*math.sin(2*TAU*t)))
    add('cachecol',ch)
    # ---- tronco ----
    R=[(1.400,.092,.082,.088,0,'spine_03'),(1.362,.176,.116,.122,.09,'spine_03'),(1.310,.222,.148,.142,.20,'spine_03'),(1.225,.222,.172,.148,.40,'spine_03'),(1.140,.186,.146,.132,.60,'spine_02'),(1.050,.150,.112,.112,.80,'spine_01'),(.965,.146,.108,.112,1.,'pelvis')]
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
    add('saia',loft([dict(c=(0,.008,z),rx=a,rf=f,rb=b,v=v,p=2.4) for z,a,f,b,v in((.965,.154,.118,.122,0),(.90,.206,.164,.158,.25),(.83,.226,.190,.178,.5),(.765,.234,.200,.182,.78),(.705,.236,.206,.188,1.))],20,CE['saia'],bs,forma=fs))
    # ---- cinto, fivela, bolsa ----
    ci=loft([dict(c=(0,.008,z),rx=a,rf=f,rb=b,v=v,p=2.5) for z,a,f,b,v in((1.002,.150,.113,.115,0),(.998,.163,.128,.130,.08),(.938,.170,.134,.136,.92),(.934,.155,.12,.12,1.))],16,CE['cinto'],'pelvis')
    g=(0,0,.5,.5); y=-.132
    for c,h in(((0,y,1.000),(.052,.011,.011)),((0,y,.936),(.052,.011,.011)),((-.043,y,.968),(.010,.011,.036)),((.043,y,.968),(.010,.011,.036))): ci.junta(caixa(c,h,CE['misc'],'pelvis',.004,rec=g))
    E=np.array([[math.cos(.5),-math.sin(.5),0],[math.sin(.5),math.cos(.5),0],[0,0,1]]).T; ci.junta(caixa((-.182,-.088,.905),(.056,.036,.062),CE['misc'],[('pelvis',.7),('thigh_r',.3)],.014,E,rec=(.5,0,1,.5))); add('cinto',ci)
    # ---- ombreiras ----
    om=J['upperarm_l'][0]; ob=[('clavicle_l',.36),('upperarm_l',.64)]; ang=.62; Xo=V(math.cos(ang),0,-math.sin(ang)); Zo=V(math.sin(ang),0,math.cos(ang)); Yo=V(0,1,0); omb=M(); c0=om+Xo*.028-Zo*.020; L=[]
    def fo_(P,i,u): return P
    for i,(t,kx) in enumerate(((.16,1),(.46,1),(.78,1),(1.05,1),(1.28,1),(1.42,1.03))): q_=t*math.pi/2.9; e_=math.sin(1.42*math.pi/2.9); L.append(dict(c=c0+Zo*.136*math.cos(q_)+Xo*.018*(i/5)**2,rx=.152*math.sin(q_)/e_*kx,ry=.156*math.sin(q_)/e_*kx,X=Xo,Y=Yo,v=i/5))
    omb.junta(loft(L,12,CE['ombro'],lambda p,i:ob,rec=(0,0,1,.5),tampa=(1,0),p=2.5)); u=L[-1]; omb.junta(anel(u['c'],u['rx']*1.0,u['ry']*1.0,.013,14,5,CE['ombro'],ob,rec=(0,.55,1,.95),X=Xo,Y=Yo,gz=.017)); dup('ombreira',omb)
    # ---- correias de couro por cima do ombro, com botao ----
    cb_=lambda p,i:[('spine_03',.75),('clavicle_l',.25)] if p[2]>1.24 else [('spine_03',1.)]
    co_=tubo([V(.150,-.166,1.258),V(.148,-.160,1.292),V(.144,-.140,1.342),V(.140,-.066,1.390),V(.140,.030,1.400),V(.142,.122,1.348),V(.140,.156,1.25),V(.122,.144,1.13),V(.100,.122,1.00)],[.022,.030,.031,.030,.030,.029,.026,.024,.022],6,CE['cinto'],cb_,rec=(0,0,1,1),ref=[V(0,-1,.0),V(0,-1,.3),V(0,-.7,.7),V(0,-.3,1),V(0,.3,1),V(0,.8,.6),V(0,1,.1),V(0,1,0),V(0,1,0)],ach=.36)
    co_.junta(tubo([V(.147,-.156,1.300),V(.147,-.176,1.305)],[.016,.012],8,CE['misc'],[('spine_03',.75),('clavicle_l',.25)],rec=(.12,.04,.34,.14),ref=V(0,0,1))); dup('correia',co_)
    # ---- bracos ----
    a,c,p=J['upperarm_l'][0],J['upperarm_l'][1],J['lowerarm_l'][1]
    br=membro(a-(c-a)*.12,c+(c-a)*.02,[(0,0.076,0.080,0,0),(.22,0.093,0.099,0,.10),(.45,0.097,0.102,0,.24),(.60,0.102,0.105,0,.33),(.62,0.112,0.116,0,.35),(.71,0.110,0.113,0,.42),(.73,0.097,0.102,0,.44),(.76,0.110,0.114,0,.46),(.86,0.114,0.119,0,.52),(.96,0.108,0.112,0,.58),(1.0,0.086,0.091,0,.62),(1.05,0.071,0.076,0,.64)],10,CE['braco'],'upperarm_l',tampa=(1,1))
    br.junta(membro(c-(p-c)*.10,p,[(0,0.075,0.080,0,.64),(.16,0.096,0.103,.006,.70),(.38,0.103,0.107,.006,.80),(.60,0.084,0.089,0,.92),(1.,0.057,0.059,0,1.)],10,CE['braco'],'lowerarm_l',tampa=(1,0))); dup('braco',br)
    bc=membro(c+(p-c)*.50,p+(p-c)*.10,[(0,0.082,0.087,0,0),(.02,0.103,0.108,0,.04),(.34,0.094,0.098,0,.34),(.36,0.105,0.110,0,.38),(.50,0.103,0.108,0,.50),(.52,0.089,0.094,0,.54),(.92,0.082,0.087,0,.92),(1.,0.068,0.073,0,1.)],10,CE['bracel'],'lowerarm_l'); dup('bracelete',bc)
    # ---- maos fechadas ----
    d=un(p-c); X,Y=eixos(d); X=X*np.sign(X[0]); E=np.stack([X,Y,-d],1); h0=J['hand_l'][0]; ma=caixa(h0+d*.062,(.055,.076,.066),CE['mao'],'hand_l',.016,E,rec=(0,0,.5,1))
    for i in range(4): ma.junta(caixa(h0+d*(.116)-X*.036+Y*(-.056+.037*i),(.049,.0182,.034),CE['mao'],'hand_l',.006,E,rec=(.5,0,1,.5)))
    ma.junta(caixa(h0+d*.070-X*.046-Y*.076,(.026,.020,.046),CE['mao'],'hand_l',.007,E,rec=(.5,0,1,.5))); dup('mao',ma); J['PEG_l']=h0+d*.104-X*.052; J['PEG_r']=J['PEG_l']*V(-1,1,1)
    # ---- pernas ----
    a,c,p=J['thigh_l'][0],J['calf_l'][0],J['calf_l'][1]
    pe=membro(a+V(0,0,.05),c-(c-a)*.02,[(0,.070,.080,0,0),(.25,.080,.088,0,.14),(.55,0.101,0.108,-.004,.30),(.85,0.097,0.103,-.004,.46),(1.0,0.084,0.088,0,.52)],10,CE['perna'],'thigh_l')
    pe.junta(membro(c-(p-c)*.05,p,[(0,0.078,0.083,0,.50),(.10,0.092,0.096,0,.56),(.32,0.103,0.112,.012,.70),(.6,0.087,0.092,.006,.86),(1,0.056,0.056,0,1.)],10,CE['perna'],'calf_l',tampa=(1,0))); dup('perna',pe)
    jl=[('thigh_l',.45),('calf_l',.55)]; F=V(0,-1,0); jo_=c+V(.004,-.110,.006); m=M(); rg=(0,.5,.5,1); T=lambda u,v:cel(CE['misc'],u,v,*rg)
    cont=[(0,.120),(.066,.084),(.088,.012),(.062,-.070),(0,-.124),(-.062,-.070),(-.088,.012),(-.066,.084)]; dentro=[(0,.062),(.034,.042),(.044,.004),(.030,-.040),(0,-.070),(-.030,-.040),(-.044,.004),(-.034,.042)]
    I0=[m.v(jo_+V(x,.014+.0*abs(x)+(x/.088)**2*.030,z),jl) for x,z in cont]; I1=[m.v(jo_+V(x,-.030+(x/.088)**2*.018,z),jl) for x,z in dentro]; ce=m.v(jo_+V(0,-.046,.004),jl); uv=lambda x,z:T(.5+x/.195,.5-z/.262)
    for i in range(8): j=(i+1)%8; m.f((I0[i],I0[j],I1[j],I1[i]),[uv(*cont[i]),uv(*cont[j]),uv(*dentro[j]),uv(*dentro[i])]); m.f((I1[i],I1[j],ce),[uv(*dentro[i]),uv(*dentro[j]),uv(0,.004)])
    m.junta(membro(c+V(0,0,.028),c-V(0,0,.014),[(0,.093,.097),(.1,.098,.102),(.9,.098,.102),(1,.093,.097)],10,CE['cinto'],jl,rec=(0,0,1,1))); dup('joelheira',m)
    # ---- botas ----
    bo=membro(c+(p-c)*.40,p+V(0,.004,-.03),[(0,0.091,0.100,.010,0),(.03,0.121,0.128,.010,.03),(.10,0.125,0.132,.010,.10),(.30,0.116,0.123,.010,.24),(.33,0.093,0.100,.008,.27),(.62,0.084,0.091,.004,.50),(.86,0.084,0.096,0,.66),(1.0,0.084,0.100,0,.72)],12,CE['bota'],'calf_l')
    fo=J['foot_l'][0]; px=fo[0]+.004; bf=lambda q,i:[('foot_l',1.)] if q[1]>-.11 else [('foot_l',.35),('ball_l',.65)]
    pf=[(.112,.060,.030,.078,.050),(.080,.084,.030,.118,.068),(.010,.090,.030,.152,.080),(-.058,.092,.030,.130,.076),(-.125,.104,.030,.104,.066),(-.182,.100,.030,.086,.056),(-.228,.072,.034,.066,.048)]
    bo.junta(loft([dict(c=(px+(.006 if y<-.1 else 0),y,(zt+zb)/2),rx=w,rf=(zt-zb)/2,rb=(zt-zb)/2,X=V(1,0,0),Y=V(0,0,-1),v=.74+.26*i/6,p=2.7) for i,(y,w,zb,zt,_) in enumerate(pf)],10,CE['bota'],bf,tampa=(1,1)))
    so=loft([dict(c=(px+(.006 if y<-.1 else 0),y,.017),rx=w*1.07,rf=.017,rb=.017,X=V(1,0,0),Y=V(0,0,-1),v=i/6,p=5)|dict(c=(px+(.006 if y<-.1 else 0),y,.017+(.016 if y<-.2 else .004 if y<-.15 else 0))) for i,(y,w,*_) in enumerate(((.124,.066),(.082,.088),(.01,.092),(-.058,.094),(-.125,.106),(-.186,.102),(-.238,.070)))],8,CE['misc'],bf,rec=(.55,.55,.90,.95),tampa=(1,1),fase=.5); bo.junta(so)
    bo.junta(anel(p+V(0,.008,.020),.090,.100,.011,12,5,CE['cinto'],'calf_l',rec=(0,0,1,1))); dup('bota',bo)
    # ---- martelo: cabo em z, pegada em 0 ----
    H=('MART'); ma=membro((0,0,.62),(0,0,-.40),[(0,.021,.021),(.5,.022,.022),(1,.021,.021)],8,CE['cabo'],H); y0=.68
    ff={'y-':(CE['mart'],(0,0,1,1)),'y+':(CE['mart'],(0,0,1,1)),'x+':(CE['martl'],(0,0,.5,1)),'x-':(CE['martl'],(0,0,.5,1)),'z+':(CE['martl'],(.5,0,1,1)),'z-':(CE['martl'],(.5,0,1,1))}
    ma.junta(caixa((0,0,y0),(.168,.100,.108),CE['mart'],H,.024,faces=ff))
    for k in(1,-1): ma.junta(caixa((k*.178,0,y0),(.024,.112,.120),CE['martl'],H,.016,rec=(0,0,.5,1),faces={'y-':(CE['misc'],(0,0,.5,.5)),'y+':(CE['misc'],(0,0,.5,.5)),'z+':(CE['misc'],(0,0,.5,.5)),'z-':(CE['misc'],(0,0,.5,.5))}))
    ma.junta(membro((0,0,y0+.145),(0,0,y0+.10),[(0,.018,.018),(.5,.044,.044),(1,.05,.05)],8,CE['misc'],H,rec=g,tampa=(1,0))); ma.junta(membro((0,0,y0-.10),(0,0,y0-.18),[(0,.052,.052),(.35,.050,.050),(.5,.034,.034),(.8,.036,.036),(1,.026,.026)],8,CE['misc'],H,rec=g)); ma.junta(membro((0,0,-.37),(0,0,-.46),[(0,.026,.026),(.3,.036,.036),(.7,.036,.036),(1,.016,.016)],8,CE['misc'],H,rec=g,tampa=(1,1))); add('martelo',ma)
    return PC
# ================= PINTURA =================
AZ,CR,OU,AC,CO,PE,CA,EC=(42,72,138),(214,198,166),(214,152,54),(142,144,152),(112,70,44),(226,152,108),(190,140,74),(58,54,66)
def atlas():
    X,Yy=np.meshgrid(np.arange(T),np.arange(T)); C=[None]*16
    # rosto: projetado de frente (cabeca.py): px = 256+x*1.707 ; py = (275-z)*1.28
    bl=lambda x,y,sx,sy:np.exp(-((X-x)/sx)**2-((Yy-y)/sy)**2)
    c=base((234,156,110),cima=.06,baixo=.06,br=.018,sx=40,sy=16); px=lambda x,z:(256+x*1.707,(275-z)*1.28); c=tom(c,1-.10*bl(*px(0,40),190,40)); c=mist(c,np.ones_like(c)*V3(.86,.42,.32),.14*(bl(*px(62,150),34,22)+bl(*px(-62,150),34,22)))
    for k in(1,-1):
        q=lambda *P:[px(k*x,z) for x,z in P]; ol=mk(poli(q((24,188),(34,200),(60,202),(72,194),(62,184),(34,183))),b=.5); c=mist(c,np.ones_like(c)*V3(.95,.95,.94),ol); cx,cy=px(k*48,193); el=lambda r,dx=0,dy=0:mk(lambda d,w:d.ellipse([(cx+dx-r)*w,(cy+dy-r)*w,(cx+dx+r)*w,(cy+dy+r)*w],fill=255),b=.4)
        c=mist(c,np.ones_like(c)*V3(.06,.34,.74),el(15.5)*ol); c=mist(c,np.ones_like(c)*V3(.16,.60,.95),el(8,0,6)*ol); c=mist(c,np.zeros_like(c)+.03,el(6.5)*ol); c=mist(c,np.ones_like(c),el(2.6,-5,-5)*ol)
        c=mist(c,np.ones_like(c)*V3(.13,.07,.05),mk(linha(q((22,187),(34,201),(60,203),(76,193)),5.5),b=.4)); c=mist(c,np.ones_like(c)*V3(.52,.26,.17),.8*mk(linha(q((30,181),(60,182),(72,190)),3),b=.7))
    bo=[(-52,117),(-46,111),(-24,111),(0,108),(24,111),(46,111),(52,117)]; c=mist(c,np.ones_like(c)*V3(.36,.15,.10),mk(linha([px(*p) for p in bo],4.6),b=.5)); c=mist(c,np.ones_like(c)*V3(.80,.44,.34),.55*mk(poli([px(*p) for p in((-26,108),(26,108),(18,98),(-18,98))]),b=2))
    c=tom(c,np.where(Yy>.89*T,.74+.26*np.clip((Yy/T-.89)/.09,0,1),1.)); C[0]=c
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
    # cabelo: paleta de tons por inclinacao da face (v 0 claro -> 1 escuro)
    v=(Yy/T)[...,None]; ks=[(0,(250,186,72)),(.25,(240,170,56)),(.5,(204,136,38)),(.75,(150,92,24)),(1,(84,48,18))]; c=np.stack([np.interp(v[...,0],[k for k,_ in ks],[q[i]/255 for _,q in ks]) for i in range(3)],-1); fio=np.ones((T,T)); x0=4
    while x0<T*.93:   # poucas mechas largas: sulco suave com luz ao lado, levemente onduladas
        lg=rng.randint(34,64); q_=rng.uniform(.6,1.); xo=x0+5*np.sin(Yy/T*TAU*2+x0); fio+=-.22*q_*np.exp(-((X-xo)/3.4)**2)+.13*q_*np.exp(-((X-xo-10)/7.)**2); x0+=lg
    c=tom(c,fio); C[6]=c
    # ombreira: 2 metades
    c=base((150,151,158),cima=0,baixo=0,br=.018,sx=30,sy=6); w=(Yy%256)/256; c=tom(c,np.where(Yy<256,1.26-.56*w-.12*np.cos((X/T)*TAU*2+.6)*w,1.16-.34*w)); lu=np.exp(-((w-.42+.10*np.cos(X/T*TAU*2))/.10)**2)*(Yy<256)*(.55+.45*np.cos(X/T*TAU*2-.7)); c=mist(c,np.ones_like(c)*V3(.95,.95,.98),.42*np.clip(lu,0,1)); c=tom(c,1-.38*np.exp(-((w-.86)/.05)**2)*(Yy<256))
    ris=mk(lambda d,k:[d.line([(x*k,y_*k),((x+a)*k,(y_+b)*k)],fill=255,width=int(1.5*k)) for x,y_,a,b in [(rng.randint(0,500),rng.randint(20,220),rng.randint(-26,26),rng.randint(4,16)) for _ in range(12)]]); c=tom(c,1-.22*ris+.22*np.roll(ris,2,0)); C[7]=c
    # bracelete
    c=base((116,70,42),cima=.16,baixo=.22,br=.08,sx=26,sy=7); c=tom(c,1+.16*np.cos((X/T-.5)*TAU))
    for y0 in(18,176,196,262): c=tom(c,1-.40*mk(linha([(0,y0),(170,y0+5),(340,y0-3),(512,y0)],7),b=2)+.26*mk(linha([(0,y0+9),(170,y0+14),(340,y0+6),(512,y0+9)],5),b=1.5))
    for y0,s_ in((300,1),(352,-1),(410,1)): c=tom(c,1-.34*mk(linha([(0,y0),(256,y0+34*s_),(512,y0)],7),b=2.2)+.20*mk(linha([(0,y0+10),(256,y0+10+34*s_),(512,y0+10)],5),b=2))
    C[8]=c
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
    a_=base(AC,h,h,cima=.32,baixo=.42,br=.06,sx=14,sy=6); xx,yy=np.meshgrid(np.arange(h),np.arange(h)); a_=tom(a_,1+.22*(xx<128)-.12); e=(np.abs((xx-128)/112.)**1.7+np.abs((yy-128)/122.)**1.7); a_=mist(a_,np.ones_like(a_)*V3(.62,.62,.66),G((e>.80).astype(float),1.5)*.95); a_=tom(a_,1-.4*np.exp(-((e-.76)/.05)**2)+.4*np.exp(-((xx-128)/4.)**2)*(e<.7)); c[h:,:h]=a_
    c[h:,h:]=base((64,38,24),h,h,cima=.4,baixo=.2,br=.10); C[15]=c
    A=np.zeros((T*4,T*4,3))
    for i in range(16): A[(i//4)*T:(i//4+1)*T,(i%4)*T:(i%4+1)*T]=C[i]
    return A
if __name__=='__main__':
    P=monta(); print({k:len(m.F) for k,m in P.items()},'triangulos',sum(sum(len(f)-2 for f in m.F) for m in P.values())); salva(atlas()).save('atlas.png')
