"""CANINOS: lobos de guerra e raposas magicas. CAN=<chave> (padrao lobo_cinzento). Mesma interface do cavalo6.py; base em quad6.py."""
import os
from quad6 import *
import quad6 as Q6
CHAVE=os.environ.get('CAN','lobo_cinzento'); RAP=CHAVE in('lobo_saber','raposa_verde'); NEVE=CHAVE=='lobo_neve'; VERDE=CHAVE=='raposa_verde'; SABER=CHAVE=='lobo_saber'
TAB=dict(
 lobo_cinzento=dict(pelo=(136,136,154),claro=(222,214,212),crina=(94,94,114),manta=(48,96,196)),
 lobo_ruivo=dict(pelo=(184,84,52),claro=(246,212,164),crina=(136,56,40),manta=(48,96,196)),
 lobo_negro=dict(pelo=(74,70,84),claro=(146,140,152),crina=(48,46,58),manta=(48,96,196)),
 lobo_neve=dict(pelo=(232,232,244),claro=(252,252,255),crina=(184,190,212),manta=(48,96,196),manta2=(206,44,48),aco=(132,134,150)),
 lobo_saber=dict(pelo=(70,196,236),claro=(238,244,255),crina=(26,104,186),pata=(44,132,206),olho=(255,255,255),nariz=(44,46,60),metal=PRATA,sela=(74,120,196),couro=(130,134,160),brilho=(190,246,255),papel=PERG),
 raposa_verde=dict(pelo=(86,184,54),claro=(244,236,228),crina=(20,98,76),pata=(26,112,88),olho=(230,250,255),nariz=(96,62,52),metal=OURO,sela=(24,104,74),couro=(112,66,48),brilho=(206,250,150),gema=(150,226,255)))
def cores(ch=CHAVE):
    v=TAB[ch]; p,cl,cr=v['pelo'],v['claro'],v['crina']; me=v.get('metal',OURO); se=v.get('sela',COURO)
    C=dict(pelo=p,claro=cl,crina=cr,crina2=esc(cr,.76) if ch!='lobo_neve' else esc(cr,.84),meio=mis(p,cl,.52),claro2=mis(esc(cl,.90 if RAP else .87),cr,.07),nariz=v.get('nariz',(50,44,56)),risco=(38,32,42),olho=v.get('olho',(255,206,60)),pupila=(26,18,22),brilho_olho=(255,252,240),orelha=mis(p,(120,80,86),.55),garra=(66,58,68),dente=(250,240,216),sela=se,sela2=esc(se,.72),couro=v.get('couro',(92,56,42)),metal=me)
    if 'brilho' in v: C|=dict(pata=v['pata'],brilho=v['brilho'],couro=v['couro'],gema=v.get('gema',(150,236,255))); C.pop('pupila'); C.pop('brilho_olho')
    else: C|=dict(manta=v['manta'],barra=me,osso=OSSO)
    if 'papel' in v: C['papel']=v['papel']
    if ch=='lobo_neve': C|=dict(manta2=v['manta2'],aco=v['aco']); C.pop('meio')
    return C
CORES=cores(); SELA=.705; YS=-.03; LARGO=1.25 if not RAP else 1.18
G.SELA,G.YS,G.LARGO=SELA,YS,LARGO
# ---------------------------------------------------------------- juntas em descanso (y,z)
FR=G.FR=dict(esc=(-.205,.665),omb=(-.352,.495),cot=(-.222,.392),joe=(-.262,.170),bol=(-.286,.046)); XF=G.XF=.100 if not RAP else .092; PF=G.PF=(-.322,0.)
TR=G.TR=dict(qua=(.300,.565),sol=(.182,.402),jar=(.402,.232),bol=(.346,.046)); XT=G.XT=.112 if not RAP else .100; PT=G.PT=(.308,0.)
K=G.K=Cab((-.655,.795),9.,1.36) if not RAP else Cab((-.575,.900),13.,1.22); h3,FW,UP=K.h3,K.FW,K.UP
PESC=G.PESC=[(-.22,.575,.116,.175,.158),(-.36,.640,.134,.176,.164),(-.49,.712,.128,.158,.152),(-.575,.765,.104,.122,.124)] if not RAP else [(-.21,.580,.104,.165,.132),(-.32,.665,.112,.155,.130),(-.42,.765,.106,.130,.116),(-.495,.850,.082,.095,.095)]
G.LOM=((.095,.615),(.215,.610))
if not RAP: CAB=[
 K.loft([(-.125,-.004,.050,.060,.070),(-.066,.002,.084,.080,.098),(0,.004,.086,.084,.100),(.050,-.004,.070,.080,.082),(.086,-.016,.050,.068,.066),(.140,-.024,.043,.058,.055),(.200,-.029,.039,.051,.048),(.246,-.033,.027,.040,.037)],k=.016,pot=2.9,cap=.5),
 K.loft([(.060,.040,.012,.02,.026),(.120,.012,.014,.02,.025),(.200,.004,.013,.02,.024),(.246,-.002,.008,.014,.020)],k=.010,pot=3,cap=.4),   # ponte do focinho
 K.loft([(.010,-.080,.020,.026,.050),(.080,-.084,.020,.024,.040),(.160,-.082,.018,.022,.032),(.222,-.078,.014,.018,.024)],k=.008,pot=2.8,cap=.4),   # mandibula
 K.elip(.052,.066,.040,(.046,.030,.012),giro=-24,k=.014),     # sobrancelha
 K.elip(.086,.026,-.020,(.030,.060,.034),giro=-10,k=.012),    # maca do rosto
 K.elip(.074,-.036,-.054,(.040,.056,.046),k=.014),            # musculo da mandibula
 K.elip(.068,.094,.016,(.022,.024,.014),tira=1,k=.016),       # orbita
 K.elip(.062,.150,-.040,(.014,.060,.008),tira=1,k=.012)]      # sulco entre labio e cana
else: CAB=[
 K.loft([(-.110,-.006,.044,.055,.064),(-.060,-.002,.074,.074,.094),(0,-.002,.076,.080,.100),(.050,-.010,.062,.074,.080),(.090,-.022,.047,.058,.058),(.145,-.033,.035,.045,.042),(.200,-.040,.027,.035,.031),(.240,-.043,.019,.026,.023)],k=.016,pot=2.7,cap=.5),
 K.loft([(.050,.040,.012,.03,.026),(.120,.004,.013,.02,.021),(.232,-.022,.007,.014,.014)],k=.010,pot=3,cap=.4),
 K.elip(.050,.062,.034,(.040,.028,.010),giro=-20,k=.014),K.elip(.082,.018,-.026,(.032,.056,.036),giro=-10,k=.012),
 K.elip(.066,.090,.006,(.020,.024,.015),tira=1,k=.016)]
fl=.90 if RAP else 1.
VOL=[
 Loft([(.452,.572,.036,.060,.055),(.405,.572,.088,.100,.105),(.318,.572,.110,.112,.142),(.215,.568,.100,.092,.132),(.100,.557,.108,.126,.148),(-.030,.548,.116,.180,.162),(-.160,.545,.132,.222,.170),(-.270,.548,.140,.222,.158),(-.365,.556,.118,.180,.130),(-.440,.566,.066,.110,.090)],['garupa',(2.4,1.1,'lombo'),(3.9,1.,'peito')],k=.03,pot=2.05,cap=.5),
 Loft(PESC,['peito',(.75,1.1,'pesc1'),(1.75,1.,'pesc2'),(2.75,.6,'cabeca')],k=.035,pot=2.1,cap=.6),
 *CAB,
 Loft([(-.180,.684,.028,.044,.030,.062),(-.258,.612,.052,.064,.042,.098),(-.350,.505,.050,.058,.048,.106)],['escap#'],k=.014,pot=2.2),        # espadua em angulo
 Elip((.112,-.345,.492),(.056,.068,.086),{'umero#':.8,'peito':.2},giro=20,k=.014),
 Elip((.112,-.236,.465),(.050,.078,.088),{'umero#':.85,'peito':.15},giro=28,k=.012),
 Elip((.040,-.405,.505),(.050,.044,.092),{'peito':.8,'umero#':.2},giro=-8,k=.018),
 Elip((0,-.462,.49),(.010,.028,.09),tira=1,k=.03),
 Loft([(-.330,.500,.050,.068,.044,.100),(-.240,.402,.058,.058,.048,XF),(-.238,.338,.056,.050,.048,XF),(-.252,.250,.042,.040,.040,XF),(-.262,.174,.040,.036,.040,XF),(-.274,.110,.036,.036,.038,XF),(-.286,.062,.038,.040,.044,XF)],['umero#',(.75,1.,'antebr#'),(4.05,.8,'canela#'),(5.6,.8,'pataf#')],k=.022,pot=2.4,cap=.4),
 Elip((XF,-.262,.178),(.043,.038,.030),{'antebr#':.5,'canela#':.5},k=.012),          # carpo
 Elip((XF,-.296,.040),(.060,.062,.048),{'pataf#':1.},k=.012),
 Elip((.078,.312,.585),(.082,.128,.094),{'garupa':.75,'coxa#':.25},giro=-8,k=.018),
 Loft([(.325,.585,.090,.085,.052,.100),(.268,.505,.106,.108,.062,.114),(.216,.420,.074,.098,.056,.118),(.268,.345,.050,.058,.045,.116),(.350,.276,.034,.036,.032,XT),(.398,.226,.032,.036,.032,XT),(.382,.160,.030,.030,.031,XT),(.362,.098,.031,.032,.035,XT),(.346,.058,.036,.040,.042,XT)],['garupa',(.75,1.2,'coxa#'),(2.3,1.,'gaskin#'),(5.,.8,'metat#'),(7.4,.8,'patat#')],k=.026,pot=2.3,cap=.45),
 Elip((.108,.368,.480),(.055,.070,.125),{'coxa#':.7,'garupa':.3},giro=16,k=.016),
 Elip((XT,.430,.244),(.017,.022,.030),{'metat#':1.},giro=-25,k=.014),               # ponta do jarrete
 Elip((XT,.372,.300),(.050,.016,.050),tira=1,giro=38,k=.02),                         # vao do tendao
 Elip((XT,.334,.040),(.057,.060,.047),{'patat#':1.},k=.012),
 Elip((.150,.170,.548),(.026,.050,.085),tira=1,giro=22,k=.05),
 Elip((.146,-.160,.600),(.010,.016,.10),tira=1,giro=32,k=.03),
 Elip((.0,-.205,.695),(.014,.080,.018),tira=1,k=.03)]
for v in VOL:
    if isinstance(v,Loft):
        if 'antebr#' in str(v.ossos): engorda(v,-.3,1.34*fl,1.32*fl)
        elif 'gaskin#' in str(v.ossos): engorda(v,.6,1.34*fl,1.32*fl)
IFR=next(i for i,v in enumerate(VOL) if isinstance(v,Loft) and 'canela#' in str(v.ossos)); ITR=next(i for i,v in enumerate(VOL) if isinstance(v,Loft) and 'gaskin#' in str(v.ossos))
YC,ZC=K.HC
def ondedetalhe(P):
    if P is None: return 0
    cab=sm((YC+.12-P[:,1])/.06)*sm((P[:,2]-(ZC-.20))/.05); pe_=sm((.32-P[:,2])/.08); return np.maximum(cab*.97,pe_*.45)
# ---------------------------------------------------------------- manchas do pelo
def espiral(p,y,z,s,r0,r1,volta,a0,w,x0=.0):
    a=np.linspace(0,TAU*volta,34); r=r0+(r1-r0)*(a/a[-1]); P=np.array([p.c.raio((s*x0,y+S(a0+q)*k,z+Co(a0+q)*k),(s,0,0),0,mx=.4)[0] for q,k in zip(a,r)]); t=np.linspace(0,1,34); return P,w*np.interp(t,(0,.15,.7,1),(.55,1.,1.,.25))
def traco(p,s,pts,w,x0=0.,pf=((0,.4),(.3,1),(.7,1),(1,.2)),n=6): Q=curva(np.array(pts,float),n)[0]; P=np.array([p.c.raio((s*x0,y,z),(s,0,0),0,mx=.4)[0] for y,z in Q]); return P,w*np.interp(np.linspace(0,1,len(P)),*zip(*pf))
def camadas(p):
    ax=lambda P:np.abs(P[:,0]); pc=VOL[1]; cb=K.abx
    def bola(P,x,a,b,r,e=(1,1,1)): A_,B_,X=cb(P); return r-np.sqrt(((X-x)/e[0])**2+((A_-a)/e[1])**2+((B_-b)/e[2])**2)
    y_=lambda P:P[:,1]; z_=lambda P:P[:,2]; rec=lambda P,f,a=.72:serra(y_(P)*f+np.sin(z_(P)*9)*.3,a)
    def ventre(P):
        zb=np.interp(y_(P),[-.43,-.36,-.16,.10,.22,.33,.45],[.50,.44,.400,.440,.480,.49,.49])+.045*rec(P,17); v=zb-z_(P); v=np.where(y_(P)>.06,np.minimum(v,np.interp(y_(P),[.06,.12,.17],[.16,.085,.050])-ax(P)),v); v=np.where(y_(P)<-.175,np.minimum(v,.078-ax(P)),v); return np.where(z_(P)<.33,-1,v)
    def perna(P): x=np.where(y_(P)<0,XF,XT); return np.where(z_(P)<.50,(x-.026+.010*serra(z_(P)*24))-ax(P)-.45*np.maximum(0,z_(P)-.34)-1.1*np.maximum(0,z_(P)-.33)*sm((.30-y_(P))/.06)*(y_(P)>0),-1)
    def nadega(P): return np.where((y_(P)>.36)&(z_(P)>.36)&(z_(P)<.62),.050+.022*serra(z_(P)*19)-ax(P)+.5*(y_(P)-.42),-1)
    def garganta(P):
        I,h=pc.acha(P); t=pc.T[I]+h/4; L=pc.S[I]; v=((P[:,1:]-L[:,:2])*pc.N[I]).sum(1); r=np.where(t<.4,-1,np.where(y_(P)<-.28,-v/L[:,3]*.10-.030,-1)); r=np.where(cb(P)[0]>-.02,-1,r); return np.maximum(r,np.where((y_(P)<-.30)&(z_(P)<.60),.062-ax(P),-1))
    def rosto(P):
        A_,B_,X=cb(P)
        if RAP: m=np.max([bola(P,.092,-.004,-.066,.058+.016*serra(B_*26),(1,1.2,.9)),bola(P,.050,.080,.044,.016,(1.5,1.1,.75)),np.where(A_>.02,-.058-B_+.0*A_,-1)],0); return np.where(A_<-.10,-1,m)
        lab=np.maximum(np.where(A_>.07,-.036-B_,-1),A_-.104-.022*serra(X*30)-.30*np.maximum(0,B_)); m=np.max([lab,bola(P,.090,-.010,-.064,.062+.018*serra(B_*28),(1,1.15,.95)),bola(P,.050,.052,.076,.012,(1.6,1.2,.8)),bola(P,.066,.066,-.034,.030,(1,1.2,.8))],0); return np.where(A_<-.10,-1,m)
    def meia(P): return .118+.050*serra(np.arctan2(P[:,0]-np.sign(P[:,0])*XF,P[:,1]-np.where(y_(P)<0,-.29,.35))/TAU*7)-z_(P)
    def dorso(P,k=0.):
        top=np.interp(y_(P),[-.60,-.45,-.30,-.05,.15,.30,.45],[.10,.110,.150,.125,.105,.130,.075])+k+.050*serra(y_(P)*15+.35*np.sign(P[:,0])*0,.75)-ax(P)-np.maximum(0,.60-z_(P))*2.; top=np.where((z_(P)>.50)&(y_(P)>-.62),top,-1); return np.where(cb(P)[0]>-.09,-1,top)
    def testa(P):   # capuz escuro: cai em bico entre os olhos e desce pela cana
        A_,B_,X=cb(P); q=np.interp(A_,[-.14,-.04,.03,.075,.10,.112],[.095,.080,.044,.020,.010,.0])+.008*serra(A_*22); return np.where((B_>-.01)&(A_>-.14)&(A_<.20),q-X,-1)
    lac=[]
    for s in(-1,1): q=np.array([noface(p,(0,.05,-.02),(x*s,a,b))[0] for x,a,b in((.060,.092,.012),(.050,.112,-.004),(.046,.135,-.020))]) ; lac.append((q,A(.0105,.007,.0)*K.HK))
    boca=[]; sola=('orelha',lambda P:.007-z_(P),None)
    if not RAP:
        L=[('crina',dorso,None)]
        L+=[('claro2',lambda P:np.max([ventre(P)+.024,nadega(P)+.018],0),None)] if 1 else []
        L+=[('claro',lambda P:np.max([ventre(P),perna(P),nadega(P),garganta(P),rosto(P),meia(P)],0),None),('crina',testa,None),('risco',lambda P:risca(P,lac),None),sola]
        if not NEVE: L.insert(1,('crina2',lambda P:dorso(P,-.062),None))
        return L
    # raposa: meias escuras com borda recortada, pes claros, runas acesas
    def bota(P): t=np.where(y_(P)<0,.300,.250); return t+.065*serra(np.arctan2(P[:,0]-np.sign(P[:,0])*XF,P[:,1]-np.where(y_(P)<0,-.27,.36))/TAU*6)-z_(P)
    def pes(P): return .080+.030*serra(np.arctan2(P[:,0]-np.sign(P[:,0])*XF,P[:,1]-np.where(y_(P)<0,-.29,.35))/TAU*6+.5)-z_(P)
    R=[]
    for s in(-1,1):
        if VERDE:   # arabescos de vento
            R+=[espiral(p,.300,.560,s,.012,.075,1.45,.4,.0115),traco(p,s,((.255,.500),(.225,.455),(.250,.415),(.300,.420)),.010),traco(p,s,((.390,.540),(.400,.480),(.370,.430)),.010),espiral(p,-.232,.500,s,.008,.046,1.3,2.6,.0100),traco(p,s,((.150,.640),(.190,.600),(.185,.545)),.010),traco(p,s,((-.250,.430),(-.215,.385),(-.235,.340)),.0085)]
        else:       # runas talhadas: losango, seta e raios
            R+=[(np.vstack([q,q[:1]]),np.full(5,.0078)) for q in[np.array([lado(p,y,z,s) for y,z in((.300,.640),(.352,.560),(.300,.480),(.248,.560))])]]; g=((0,1),(1,1))
            R+=[traco(p,s,((.300,.600),(.300,.520)),.0085,pf=g,n=3),traco(p,s,((.205,.640),(.232,.610)),.0075,pf=g,n=3),traco(p,s,((.196,.590),(.230,.560)),.0075,pf=g,n=3),traco(p,s,((.205,.505),(.236,.520)),.0075,pf=g,n=3),traco(p,s,((.372,.640),(.408,.590)),.0075,pf=g,n=3),traco(p,s,((.300,.455),(.262,.400),(.300,.350)),.0080,pf=g,n=1),traco(p,s,((-.215,.470),(-.262,.420),(-.215,.370)),.0080,pf=g,n=1),traco(p,s,((-.250,.480),(-.300,.430)),.0075,pf=g,n=2)]
    for s in(-1,1): R.append((np.array([noface(p,(0,-.02,.0),q)[0] for q in((s*.0,.072,.070),(s*.026,.048,.088),(s*.0,.016,.098))]),A(.0075,.0075,.0075)))   # losango na testa
    return [('meio',lambda P:ventre(P),None),('pata',bota,None),('claro',lambda P:np.max([pes(P),garganta(P),rosto(P)],0),None),('brilho',lambda P:risca(P,R),None),('risco',lambda P:risca(P,lac),None),sola]
# ---------------------------------------------------------------- peles
def pelagem(p):
    g=np.random.default_rng(7); R=[]; N=VOL[1]; T=VOL[0]; BR=A(0,.62,-.42)
    if not RAP:
        cr=(('crina','crina2','crina'),('crina','pelo','crina2'),('pelo','meio','crina')) if not NEVE else (('claro','crina','claro'),('claro','claro2','claro'),('claro','crina','claro2'))
        # juba: da base para a nuca; as da frente cobrem as de tras. Na espadua, manto comprido
        for c,(t,am,m,l,w,so) in enumerate(((.16,96,11,.170,.056,.036),(.75,125,13,.210,.060,.070),(1.38,140,13,.225,.058,.084),(2.0,150,13,.210,.053,.086),(2.55,150,13,.180,.047,.076))):
            for i in range(m):
                a=-am+2*am*(i+.5*(c%2)*0)/(m-1)+(g.random()-.5)*7; s=1 if a>=0 else -1; q,n,D=anelp(p,N,t,abs(a),s); aa=abs(a); baixo=sm((aa-85)/45)
                d=-D*(1-.45*baixo)+A(0,.10,-1)*(.38*sm(aa/60)+.75*baixo); cl=('claro' if (i+c)%3 else 'claro2') if aa>98 else cr[0 if aa<42 else 1 if aa<72 else 2][(i+c)%3]
                li=(-.180-q[1])/max(un(d)[1],.2) if aa<62 else 9.
                if li<.07: continue
                R.append(dict(o=q,d=d,l=min(li,l)*(1+.22*(g.random()-.5))*(1 if aa>25 or c else .72),w=w,cl=cl,sobe=so*(1+.5*baixo),mole=.40,cola=1-.45*baixo,e=.026))
        for i in range(5): u=(i-2)/2; q=p.c.raio((0,-.30,.52),(u*.55,-1,-.10),0,mx=.3)[0]; R.append(dict(o=q,d=(u*.25,.10,-1),l=.17-.03*abs(u),w=.042,cl='claro' if i%2 else 'claro2',sobe=.030,cola=.5,mole=.45))      # peito
        for i in range(3): u=i-1; q=p.c.raio((0,-.36,.60),(u*.30,-1,.10),0,mx=.3)[0]; R.append(dict(o=q,d=(u*.2,.02,-1),l=.18,w=.046,cl='claro',sobe=.036,cola=.45,mole=.45))
    else:
        for c,(t,am,m,l,w,so) in enumerate(((.0,150,14,.215,.048,.040),(.62,158,15,.225,.048,.054),(1.22,165,15,.215,.045,.060),(1.80,168,14,.190,.042,.058),(2.35,168,13,.160,.037,.052),(2.85,150,11,.135,.034,.036))):
            for i in range(m):
                a=-am+2*am*i/(m-1)+(g.random()-.5)*7; s=1 if a>=0 else -1; aa=abs(a); q,n,D=anelp(p,N,t,aa,s); baixo=sm((aa-80)/50); d=-D*(1-.55*baixo)+A(0,.05,-1)*(.45*sm(aa/60)+.95*baixo)
                li=(-.180-q[1])/max(un(d)[1],.2) if aa<68 else 9.
                if li<.07: continue
                R.append(dict(o=q,d=d,l=min(li,l)*(1+.20*(g.random()-.5))*(1+.45*baixo)*(.62 if aa<35 and c==0 else 1),w=w*(1+.12*baixo),cl=('claro','claro2','claro')[(i+c)%3],sobe=so*(1+.8*baixo),cola=1-.65*baixo,mole=.42-.16*baixo,e=.020))
        for r_,(z0,n,l) in enumerate(((.50,5,.19),(.58,5,.23),(.66,5,.24))):      # babado do peito
            for i in range(n): u=(i-(n-1)/2)/((n-1)/2); q=p.c.raio((0,-.28-.05*r_,z0),(u*.75,-1,0),0,mx=.32)[0]; R.append(dict(o=q,d=(u*.35,-.10,-1),l=l*(1-.12*abs(u)),w=.044,cl=('claro','claro2')[(i+r_)%2],sobe=.040+.012*r_,cola=.35,mole=.26,e=.020))
    esc_='crina' if not RAP else 'pata'; cla='claro' if not RAP else 'meio'; pc='pelo' if not NEVE else 'claro2'
    for s in(-1,1):
        # bochecha em leque
        for i,(a,b,l,dw,cl) in enumerate(((-.040,.022,.085,.10,'pelo'),(-.030,-.018,.105,-.25,'claro'),(-.018,-.052,.115,-.62,'claro'),(.004,-.082,.105,-1.1,'claro'))):
            q,n=noface(p,(0,-.02,-.02),(s*.12,a,b)); R.append(dict(o=q,d=-FW+UP*dw+A(s*.55,0,0),l=l*K.HK*(1.1 if RAP else 1),w=.026*K.HK,cl=cl if not RAP else ('claro','claro2')[i%2],sobe=.030,cola=.45,mole=.12,W=K1,e=.015))
        # calca da coxa: franja que cai atras, em duas filas
        for i,(y,z,x,l) in enumerate(((.418,.555,.070,.135),(.425,.490,.080,.135),(.405,.420,.092,.115))):
            for k,dx in enumerate((-.030,.030)): q=gruda(p,A(s*(x+dx),y,z)); R.append(dict(o=q,d=(s*(.05+dx),.22,-1),l=l*(1-.12*k),w=.046,cl=(cla if k==0 else pc) if i<4 else pc,sobe=.014,cola=.80,mole=.14,e=.016))
        # franja atras do cotovelo e do antebraco
        for i,(z,l) in enumerate(((.405,.105),(.345,.095),(.285,.080))): q=gruda(p,A(s*(XF+.008),-.165,z)); R.append(dict(o=q,d=(s*.10,.35,-1),l=l,w=.040,cl=(pc,cla,pc)[i] if not RAP else ('pelo','pata','pata')[i],sobe=.016,cola=.6,mole=.16,e=.014))
        # lado da anca: mechas largas quase deitadas, dao o recorte do pelo
        for i,(y,z,l) in enumerate(((.235,.560,.115),(.300,.600,.120),(.300,.500,.115),(.365,.560,.105))): R.append(dict(o=lado(p,y,z,s),d=(0,.75,-.70),l=l,w=.042,cl=pc,sobe=.007,mole=.12,e=.012)) if not RAP else None
        # espadua sobre o braco
        for i,(y,z,l) in enumerate(((-.300,.500,.125),(-.255,.470,.115),(-.330,.440,.110))): R.append(dict(o=lado(p,y,z,s),d=(0,.50,-.90),l=l,w=.040,cl=(pc,'claro2' if not RAP else 'pelo',pc)[i],sobe=.014,mole=.16,e=.013)) if not RAP else None
        # franja do ventre
        for i,y in enumerate((-.045,.045,.120,.185)): q=p.c.raio((0,y,.52),(s*.45,0,-1),0)[0]; R.append(dict(o=q,d=(s*.10,.80,-.55),l=.085,w=.044,cl=cla if y<.1 else pc if not RAP else 'pelo',sobe=.014,cola=.6,mole=.14,e=.012))
    for i,(y,l) in enumerate(((.245,.12),(.305,.12),(.365,.11))):      # crista do lombo ate a cauda
        for s in(-1,1): R.append(dict(o=p.c.raio((0,y,.58),(s*.40,0,1),0)[0],d=(s*.22,1,-.12),l=l,w=.036,cl=('crina' if i%2 else 'crina2') if not RAP and not NEVE else 'crina' if NEVE else 'pelo',sobe=.018,mole=.15,e=.013))
    pelos(p,R)
def cabeca(p):
    nz='crina' if not RAP else 'pelo'
    for s in(-1,1):
        if not RAP: olho(p,s,.062,.094,.018,1.14,-.42,'crina2' if not NEVE else 'crina')
        else: olho(p,s,.062,.088,.012,1.26,-.50,'crina',pup=0,aro='risco')
        if not RAP:
            An=[(-.30,.042,.030,'pelo','crina'),(.10,.047,.030,'pelo','crina'),(.40,.041,.024,'crina','crina'),(.72,.022,.013,'crina','crina2' if not NEVE else 'crina'),(1.,.004,.003,'crina','crina2' if not NEVE else 'crina')]
            orelha(p,s,h3(s*.066,-.044,.074),A(s*.24,0,0)+UP*.95-FW*.20,FW*.88+A(s*.40,0,0),.136*K.HK,An,ct='claro')
        else:
            H=.34*K.HK; cv=(lambda h:A(s*.060*h*h,.075*h*h+(-.10*max(0,h-.80)*5*(1 if VERDE else 0)),.0)); m='brilho' if SABER else 'crina2'
            An=[(-.12,.036,.030,'crina','crina'),(.06,.048,.032,'crina','crina'),(.22,.054,.030,'crina','crina'),(.45,.049,.024,'crina','crina'),(.66,.036,.018,'crina',m),(.84,.020,.011,'crina2',m),(1.,.003,.003,'crina2',m)]
            orelha(p,s,h3(s*.064,-.040,.070),A(s*.42,0,0)+UP*.92-FW*.22,FW*.84+A(s*.42,0,0),H,An,(-.42,.0,.40),ponta=(.52,.42),encurva=cv)
        # boca e dentes
        if not RAP:
            linha(p,((s*.010,.262,-.062),(s*.032,.244,-.064),(s*.044,.205,-.064),(s*.052,.150,-.062),(s*.064,.095,-.056),(s*.074,.066,-.046)),h=.0055)
            for a,l,r in((.222,.050,.0115),(.112,.026,.0088),(.146,.022,.0082),(.176,.020,.0076)): q,n=noface(p,(0,.10,-.05),(s*.08,a,-.060)); dente(p,q-n*.004+UP*.006,-UP*l*K.HK*.9+n*.006,r*1.15)
            q,n=noface(p,(0,.10,-.05),(s*.08,.202,-.072)); dente(p,q-n*.003-UP*.004,UP*.040*K.HK+n*.010,.0098)
        else:
            linha(p,((s*.006,.246,-.058),(s*.026,.220,-.062),(s*.040,.160,-.064),(s*.056,.100,-.056),(s*.070,.062,-.040)),h=.0042); q,n=noface(p,(0,.10,-.05),(s*.06,.196,-.060)); dente(p,q-n*.003+UP*.004,-UP*.032*K.HK+n*.004,.0085)
    # nariz: trufa em bloco
    a0=.254 if not RAP else .246; w=.030 if not RAP else .022; b0=0. if not RAP else -.020; V=[h3(*q) for q in((-w*.72,a0-.034,b0+.004),(w*.72,a0-.034,b0+.004),(-w,a0+.004,b0-.004),(w,a0+.004,b0-.004),(-w*.62,a0+.012,b0-.026),(w*.62,a0+.012,b0-.026),(-w*1.05,a0-.030,b0-.020),(w*1.05,a0-.030,b0-.020),(0,a0+.002,b0-.040))]; F=[(0,2,3,1),(2,4,5,3),(0,6,2),(6,4,2),(1,3,7),(3,5,7),(4,8,5),(6,8,4),(7,5,8)]; p.poe(V,vira(V,F,h3(0,a0-.02,b0-.014)),'nariz',K1,[1.25,1.05]+[.9]*7)
    if VERDE:   # folhas compridas saindo das sobrancelhas para tras
        for s in(-1,1): q,n=noface(p,(0,0,0),(s*.040,.066,.07)); P=np.array([q-n*.004,q+n*.030-FW*.030+A(s*.018,0,0),q+n*.052-FW*.085+A(s*.046,0,0),q+n*.040-FW*.150+A(s*.080,0,0)]); Kk,F=mecha(.022,.009,4,(.5,1.,.8,.06)); L=np.tile(np.cross(n,FW),(4,1)); p.poe(veste(Kk,P,L,np.tile(n,(4,1))),F,'claro',K1)
DED=dict(f=((-.040,.066,-.16),(-.014,.088,-.04),(.014,.088,.04),(.040,.066,.16)),t=((-.036,.062,-.16),(-.013,.082,-.04),(.013,.082,.04),(.036,.062,.16)))
def arreio(p):
    an=[0,16,34,54,72,86,100.]; Z=lambda v:v+SELA-.765
    if not RAP:
        manta(p,(-.185,-.150,-.080,.010,.090,.180,.222),an,16,botoes=((-.125,64),(.140,64))); sela(p); cilha(p,-.100); m,n=peitoral(p,.625,.110,.062); 
        if not NEVE: joia(p,m,n,.026,W=None,alto=1.2,cl='metal',mb='couro')
        zc=SELA-.155
        for s in(-1,1):
            # segunda correia do peito, das costas ao medalhao, com argola na espadua
            for y,a_,r in((-.166,99,.0),(.182,99,.0)): pingente(p,p.c.raio((0,y,zc),(s*S(rad(a_)),0,Co(rad(a_))),.016)[0])
            # alforje atras da perna do cavaleiro
            o=p.c.raio((0,.205,zc),(s*S(rad(80)),0,Co(rad(80))),.012)[0]; alforje(p,o-A(0,0,.040),(s,.10,.12),1.12,W={'lombo':.8,'garupa':.2}); P=[p.c.raio((0,.205,zc),(s*S(rad(a)),0,Co(rad(a))),0)[0] for a in(0,20,42,62,78)]; V,F=fita(P,p.c.normal(np.array(P)),[(0,1,0)]*5,.030,.017); p.poe(V,F,'couro',None)
            # trofeus de osso amarrados na manta e na garupa
            for y,z0,z1,r in((-.158,.640,.500,.0125),(-.122,.625,.525,.0105)): a=p.c.raio((0,y,z0),(s,0,0),.034)[0]; b=p.c.raio((0,y+.012,z1),(s,0,0),.026)[0]; ossinho(p,a,b,r,{'peito':1.}); V,F=caixa6((a*.75+b*.25),(.016,0,0),(0,.017,0),(0,0,.007)); p.poe(V,F,'couro',{'peito':1.})
            a=p.c.raio((0,.246,.58),(s*.16,0,1),.013)[0]; b=p.c.raio((0,.272,.58),(s*1.1,0,1),.012)[0]; ossinho(p,a,b,.0125); V,F=caixa6((a+b)/2,(.013,0,0),(0,.018,0),(0,0,.018)); p.poe(V,F,'couro',None)
        cabecada(p,.150,-.030,((.080,-.030),(.026,-.026),(-.024,-.010),(-.070,.020)),((-.62,.74,.012),(-.52,.76,.034),(-.42,.755,.040),(-.32,.725,.036)))
        # colar de presas por baixo da juba do peito
        for i in range(7): u=(i-3)/3; q=p.c.raio((0,-.24,.555+.045*abs(u)**1.5),(S(rad(62*u)),-Co(rad(62*u)),0),.014,mx=.42)[0]; espinho(p,q,q+A(S(rad(62*u))*.012,-.016,-.052+.014*abs(u)),.0115,'osso',curva=q+A(S(rad(62*u))*.022,-.026,-.024))
        if NEVE: armadura(p,m,n)
    else:
        sela(p,.92,1,alto=1.25,C=('sela','sela2','metal'),aba=0); cilha(p,-.040,.040); cilha(p,.060,.034)
        zc=SELA-.155
        for s in(-1,1):
            # baixeiro de couro em bico, com moldura
            o=p.c.raio((0,-.030,.590),(s,0,0),.012)[0]; placa(p,o,(s,0,.30),(0,0,1),.150,.100,'couro','metal',PONTA,.018,W={'peito':1.},b=.80,curvo=.012); botao(p,o+A(s*.026,0,.040),(s,0,.3),.018)
            a1=p.c.raio((0,-.045,.545),(s,0,0),.030)[0]; e=A(s*(abs(a1[0])+.004),-.050,.470); V,F=fita([a1+A(0,0,.05),a1,e],[(s,0,0)]*3,[(0,1,0)]*3,.022,.006); p.poe(V,F,'couro',{'peito':1.}); V,F=tubo([e+A(s*.004,y,z) for y,z in((0,0),(-.028,-.022),(-.034,-.058),(0,-.064),(.034,-.058),(.028,-.022))],.0080,5,1); p.poe(V,F,'metal',{'peito':1.})
            if SABER:   # pergaminhos amarrados em dois andares
                for z,x in((.600,.034),(.533,.030)): o=p.c.raio((0,.150,z),(s,0,0),x)[0]; rolo(p,o,(0,1,0),.088,.034,'papel',W={'lombo':.85,'peito':.15},pt='claro2')
                o=p.c.raio((0,.150,.600),(s*.7,0,.7),.004)[0]
                for y in(.105,.195): P=[p.c.raio((0,y,zc),(s*S(rad(a)),0,Co(rad(a))),0)[0] for a in(0,24,48,70)]; V,F=fita(P,p.c.normal(np.array(P)),[(0,1,0)]*4,.022,.008); p.poe(V,F,'couro',None)
            else:
                o=p.c.raio((0,.170,.585),(s,0,0),.012)[0]; alforje(p,o,(s,.08,.15),1.05,('couro','sela','metal'),W={'lombo':.9,'garupa':.1}); P=[p.c.raio((0,.170,zc),(s*S(rad(a)),0,Co(rad(a))),0)[0] for a in(0,24,48,66)]; V,F=fita(P,p.c.normal(np.array(P)),[(0,1,0)]*4,.026,.010); p.poe(V,F,'couro',None)
        cabecada(p,.150,-.036,((.076,-.030),(.020,-.024),(-.028,-.006),(-.064,.022)),((-.52,.84,.012),(-.44,.84,.045),(-.35,.80,.060),(-.28,.76,.050)),larg=.017)
        # medalhao no babado do peito, preso ao pescoco
        for s in(-1,1):
            P=[]; 
            for u in np.linspace(0,1,6): q=p.c.raio((0,-.33-.03*u,.735-.085*u),(s*S(rad(95*(1-u)))*1.,-Co(rad(95*(1-u))),0) if u<1 else (0,-1,0),.052,mx=.4)[0]; P.append(q)
            V,F=fita(P,[un(q-A(0,-.33,q[2])) for q in P],[(0,0,1)]*6,.030,.010); p.poe(V,F,'couro',None)
            q=P[3]; placa(p,q+un(q-A(0,-.33,q[2]))*.006,q-A(0,-.33,q[2]),(0,0,1),.034,.050,'couro' if VERDE else 'metal','metal',LOSANGO,.012)
        q=P[-1]+A(0,-.018,-.006); joia(p,q,(0,-1,.08),.034,alto=1.15); placa(p,q+A(0,.012,.0),(0,-1,.08),(0,0,1),.066,.076,'metal','metal',HEXA,.010)
        if VERDE:
            for s in(-1,1): pingente(p,q+A(s*.040,.012,-.052),None,'gema',.9)
def armadura(p,m,n):
    """lobo da neve: espadua em laminas, peitoral com espigao, testeira e saiote vermelho"""
    for s in(-1,1):
        L='E' if s>0 else 'D'; W={'umero'+L:.45,'escap'+L:.30,'peito':.25}
        for k,(y,z,w,h) in enumerate(((-.262,.420,.082,.062),(-.274,.492,.092,.066),(-.270,.566,.098,.066))):
            o=lado(p,y,z,s,.064+.012*k); placa(p,o,(s,-.16,.16+.10*k),(0,.10,1),w,h,'aco','couro',CHAPA,.026,W,.90,curvo=.020); 
            for dy in(-.066,.066): botao(p,o+A(s*(.018-.010),dy*w/.098,.010),(s,0,.2),.010,'metal',W)
        saia(p,s,(-.055,-.015,.025,.065,.105,.145),88,[.115,.122,.122,.115,.105,.092],('manta2','metal'),3,.022,bicos=.024,vento=.75)
        o=lado(p,.330,.600,s,.026); placa(p,o,(s,.10,.45),(0,.10,1),.078,.074,'aco','couro',HEXA,.022,b=.88,curvo=.012); botao(p,o+un(A(s,.10,.45))*.034,(s,.1,.45),.014)
    q=m+A(0,-.062,-.006); placa(p,q,(0,-1,.02),(0,0,1),.092,.105,'aco','couro',ESCUDO,.028,W={'peito':1.},b=.86,curvo=.022); espinho(p,q+A(0,-.030,.006),q+A(0,-.135,.016),.032,'aco',{'peito':1.},n=4)
    c=p.c; R=[]      # testeira de aco com vinco
    for a_,w_,o_ in((-.012,.030,.004),(.004,.050,.013),(.034,.046,.016),(.078,.026,.016),(.128,.024,.014),(.146,.010,.004)): R.append([noface(p,(0,a_,-.03),(x*w_,a_,.10))[0]+UP*(o_+(.010 if x==0 else 0)) for x in(-1.15,-.9,0,.9,1.15)])
    V,F=grade(R); V=np.array(V); F=vira(V,F,h3(0,.08,-.06)); p.poe(V,F,['couro' if i%4 in(0,3) or i>15 else 'aco' for i in range(20)],K1,[1.10 if i%4==1 else .98 for i in range(20)])
def rabo_(p):
    if not RAP:
        r=lambda t:np.interp(t,(0,.12,.3,.6,.85,1),(.050,.060,.086,.096,.070,.030)); C=('crina','pelo','crina') if not NEVE else ('claro','claro2','claro')
        co=lambda i,j:('claro' if i>9 else 'pelo') if not NEVE else 'claro2'; base='crina2' if not NEVE else 'crina'
        cauda(p,r,co,[dict(t0=.02,t1=.38,m=8,w=.040,r0=.052,r1=.104,cl=lambda i,c:C[i%3] if c>-.2 else 'claro2'),dict(t0=.22,t1=.60,m=9,w=.046,r0=.080,r1=.134,cl=lambda i,c:(base if c>.3 else C[i%3]) if c>-.3 else 'claro'),dict(t0=.42,t1=.82,m=9,w=.048,r0=.098,r1=.134,cl=lambda i,c:C[(i+1)%3] if c>-.3 else 'claro'),dict(t0=.60,t1=1.02,m=9,w=.050,r0=.098,r1=.092,cl=('claro','claro2') if not NEVE else ('crina','claro')),dict(t0=.78,t1=1.14,m=7,w=.044,r0=.064,r1=.024,cl=(base,'crina') if not NEVE else ('crina','claro2'))])
    else:
        r=lambda t:np.interp(t,(0,.10,.22,.45,.75,.90,1),(.040,.044,.074,.140,.150,.118,.06)); co=lambda i,j:'pelo' if i<2 else 'claro2'; cc=('claro','claro2','claro'); po='brilho' if SABER else 'crina'
        cauda(p,r,co,[dict(t0=.10,t1=.34,m=8,w=.044,r0=.048,r1=.105,cl=('pelo','claro'),e=.026),dict(t0=.20,t1=.50,m=10,w=.054,r0=.072,r1=.158,cl=cc,e=.028),dict(t0=.34,t1=.66,m=11,w=.060,r0=.112,r1=.180,cl=cc,e=.030),dict(t0=.50,t1=.83,m=11,w=.062,r0=.130,r1=.178,cl=cc,e=.030),dict(t0=.66,t1=.99,m=11,w=.060,r0=.126,r1=.145,cl=cc,e=.030),dict(t0=.78,t1=1.10,m=10,w=.056,r0=.118,r1=.085,cl=('claro','pelo','claro'),e=.028),dict(t0=.86,t1=1.17,m=8,w=.050,r0=.080,r1=.045,cl=('claro','claro2'),e=.026),dict(t0=.92,t1=1.24,m=6,w=.040,r0=.050,r1=.012,cl=(po,'crina'),e=.022)])
G.CAU0=A(0,.425,.625); G.LC=.56 if not RAP else .74
def monta(det=1.):
    p,nf=corpo(PecasQ,VOL,int(2900*det),ondedetalhe,'/home/claude/mont6/cache_'+('raposa' if RAP else 'lobo')); cabeca(p); patas(p,DED,dict(f=.0225,t=.0205),(.040,.016)); pelagem(p); arreio(p); rabo_(p); p.fecha(); p.recorta(nf,camadas(p)); return p
# ================================================================= MOVIMENTO
# galope de lobo: esticado no ar, dianteiras, recolhido no ar, traseiras
G.APOIO=dict(FE=(.165,.185),FD=(.285,.190),TE=(.655,.195),TD=(.755,.195)); G.CEN=(-.375,.140); G.PARA=dict(FE=-.026,FD=.030,TE=.045,TD=-.040); G.dob0=2; G.kjar=1.05; G.abref=-.010; G.rola=(.52,.52); G.sai=(42,48)
G.ar=(lambda q:[(0,q,.0,42,0),(.10,q+.120,.060,86,44),(.24,q+.155,.150,120,92),(.42,q-.015,.210,126,116),(.60,-.130,.220,86,86),(.77,-q-.205,.185,24,22),(.90,-q-.145,.090,-6,-10),(1,-q,0,0,0)],lambda q:[(0,q,.0,48,0),(.10,q+.205,.085,92,52),(.24,q+.350,.225,132,112),(.42,q+.215,.245,130,120),(.60,-.060,.175,74,74),(.77,-q-.150,.112,26,22),(.91,-q-.110,.035,-6,-8),(1,-q,0,0,0)])
G.arv=(((.30,260,150),(-.45,40,60)),)*2
G.braco=lambda D,ld:[(0,2,13,-.020,-.020),(D*.5,2,0,0,.018),(D,8,-15,.016,.010),(D+.15*ld,52,-14,.016,-.002),(D+.38*ld,88,-4,.004,-.008),(D+.60*ld,72,10,-.012,-.008),(D+.80*ld,20,19,-.026,-.026)]
G.abret=lambda D,ld:[(0,.026),(D,.026),(D+.35*ld,.010),(D+.62*ld,.050),(D+.82*ld,.068)]
def tronco(f,c):
    w=TAU*f; b=altura(f,'corre' if c else 'para'); est=Co(w-TAU*.077)
    if not c: return dict(pit=0,gar=0,anc=1.6,resp=1+.022*S(w),pesc=(1.2*S(w),.9*S(w-.5),-1.7*S(w-.6)),vira=0)
    pit=5.0*Co(w+.50); gar=-9+24*est; n1=pit*1.55+(13 if not RAP else 9)+2*est+(b-.01)*115; n2=pit*.10+(5 if not RAP else 7)+2*est; alvo=(3 if not RAP else 5)-2*est; return dict(pit=pit,gar=gar,resp=1+.012*est,pesc=(n1,n2,alvo+pit-n1-n2),rol=1.2*S(w))
G.tronco=tronco
G.ORE=lambda s:h3(s*.066,-.044,.070)
if RAP: G.ORP=lambda s:h3(s*.064,-.040,.070)+un(A(s*.42,0,0)+UP*.92-FW*.22)*.34*K.HK*.50
def orelha_(f,c,s):
    w=TAU*f
    if c: return rx(-(34 if not RAP else 38)-6*S(w*2+s*.4))@ry(s*(-6))
    return rx(4*S(w)+(10*max(0,S(w)) if s<0 else 0))@rz(s*(26*max(0,S(w)) if s>0 else 3*S(w)))
G.orelha=orelha_; G.ponta=lambda f,c,s:rx(-20-13*S(TAU*f*2-.9+s*.3)) if c else rx(5*S(TAU*f-1.)+(9*S(TAU*f) if s>0 else 0))
def rabo(t,w,c,pg):
    at=w-TAU*.077-2.6*t
    if RAP:
        if c: return .5*pg*(1-sm(t*2))+10+18*sm(t/.5)-24*sm((t-.5)/.6)-15*Co(at-.5)*(.25+.75*t),13*S(w-2.4*t+.6)*t
        return 6+44*sm(t/.40)-30*sm((t-.55)/.5)+5*S(w-1.2-t)*t, 8+13*S(w-1.4*t)*sm((t-.2)/.7)
    if c: return .5*pg*(1-sm(t*2))-3-2*t-11*Co(at-.5)*(.25+.75*t),15*S(w-2.4*t+.6)*t
    return -46-22*sm(t*2.5)+52*sm((t-.40)/.6)+8*S(w-1.)*sm((t-.4)/.6),7+15*S(w-1.4*t)*sm((t-.25)/.7)
G.rabo=rabo
pronto(); SUSP=2
PROVA=(1.,.62) if not RAP else (1.18,.70)
