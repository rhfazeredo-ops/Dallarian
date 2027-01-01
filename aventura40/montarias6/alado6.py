"""ALADOS: ALA=grifo|hipogrifo|manticora, VOA=1 = folha _v (asas abertas, voando com o cavaleiro). Mesma interface do cavalo6.py; base em bichoa6.py e asas6.py.
No chao: asas fechadas, galope de 6 quadros + 1 parado. No ar: 6 quadros de batida."""
import os
from asas6 import *
CHAVE=os.environ.get('ALA','grifo'); VOA=int(os.environ.get('VOA','0')); GRI=CHAVE=='grifo'; HIP=CHAVE=='hipogrifo'; MAN=CHAVE=='manticora'; AVE=not MAN
def cores():
    b=dict(pupila=(26,18,22),brilho_olho=(255,252,240),risco=(40,30,38),garra=(56,50,62))
    if GRI: return b|dict(pelo=(140,80,54),claro=(188,126,84),cara=(240,232,214),crina=(212,198,174),pata=(222,154,58),bico=(244,176,56),bico2=(196,116,42),cera=(255,214,110),asa=(98,56,48),asa2=(66,38,40),membr=(166,132,100),membr2=(206,176,138),olho=(120,220,230),sela=(110,66,48),sela2=(80,46,38),couro=(86,50,40),manta=(52,92,176),metal=(228,176,76),gema=(90,190,255))
    if HIP: return b|dict(pelo=(120,104,106),claro=(170,152,144),cara=(74,164,104),crina=(214,100,44),crina2=(238,142,62),pata=(84,68,72),casco=(58,46,50),bico=(96,78,74),asa=(36,112,88),membr=(132,202,104),ponta=(206,122,52),ponta2=(150,72,40),chifre=(204,164,118),olho=(255,196,60),sela=(104,66,52),sela2=(76,48,40),couro=(80,50,42),manta=(92,62,132),metal=(120,214,220))
    return b|dict(pelo=(206,108,52),claro=(214,182,160),crina=(140,66,34),juba=(176,90,44),juba2=(100,46,32),lista=(66,40,40),orelha=(150,82,62),dente=(248,238,214),chifre=(58,58,72),asa=(172,152,138),membr=(94,70,64),membr2=(70,50,52),ferr=(92,104,128),ferr2=(62,72,96),ponta=(168,84,186),olho=(255,70,70),sela=(76,54,56),couro=(56,40,44),manta=(128,34,46),metal=(196,152,92))
CORES=cores()
if MAN: SELA2='couro'
else: SELA2='sela2'
SELA=.765 if HIP else .725; YS=-.03; LARGO=1.16 if not HIP else 1.18; G.SELA,G.YS,G.LARGO=SELA,YS,LARGO; KZ=.683/.663 if not HIP else 1.; z_=lambda z:z*KZ
if not HIP:
    FR=G.FR=dict(esc=(-.215,z_(.660)),omb=(-.350,z_(.500)),cot=(-.232,z_(.372)),joe=(-.270,z_(.160)),bol=(-.292,.046)); PF=G.PF=(-.330,0.)
    TR=G.TR=dict(qua=(.300,z_(.565)),sol=(.192,z_(.395)),jar=(.388,z_(.208)),bol=(.338,.046)); PT=G.PT=(.300,0.); XT=G.XT=.122; XF=G.XF=.112
else:
    FR=G.FR=dict(esc=(-.215,.690),omb=(-.345,.535),cot=(-.235,.400),joe=(-.268,.175),bol=(-.290,.050)); PF=G.PF=(-.322,0.); XF=G.XF=.106
    TR=G.TR=dict(qua=(.290,.615),sol=(.205,.455),jar=(.386,.282),bol=(.366,.100)); PT=G.PT=(.284,0.); XT=G.XT=.108; G.CASCOT=1
if GRI: K=G.K=Cab((-.560,1.005),6.,1.30); PESC=G.PESC=[(-.23,.590,.110,.180,.142),(-.345,.690,.116,.165,.134),(-.435,.805,.102,.138,.116),(-.490,.915,.086,.108,.098)]
elif HIP: K=G.K=Cab((-.550,1.008),10.,1.24); PESC=G.PESC=[(-.23,.625,.110,.180,.134),(-.345,.730,.112,.160,.122),(-.435,.835,.096,.130,.102),(-.486,.930,.080,.100,.088)]
else: K=G.K=Cab((-.610,.850),9.,1.30); PESC=G.PESC=[(-.23,.595,.112,.178,.150),(-.35,.660,.120,.162,.142),(-.45,.735,.112,.138,.126),(-.525,.805,.096,.112,.110)]
G.LOM=((.095,z_(.615)),(.215,z_(.610))) if not HIP else ((.095,.655),(.215,.660)); h3,FW,UP=K.h3,K.FW,K.UP
# ---------------------------------------------------------------- volumes
FL_=1.13; Z=lambda E:[(e[0],z_(e[1]),e[2]*KZ,e[3]*KZ)+tuple(e[4:]) for e in E]
if AVE: CAB=[
 K.loft([(-.112,-.008,.050,.058,.056),(-.062,.006,.074,.076,.080),(.0,.012,.080,.082,.088),(.048,.006,.070,.074,.078),(.082,-.004,.054,.060,.060)],k=.016,pot=2.5,cap=.55),
 K.elip(.054,.036,.046,(.030,.056,.015),giro=-16,k=.010),      # testeira de aguia: o olhar bravo
 K.elip(.056,.010,-.040,(.036,.056,.040),k=.014),
 K.elip(.080,.050,.012,(.020,.028,.018),tira=1,k=.012)]
else: CAB=[
 K.loft([(-.115,.000,.060,.060,.075),(-.060,.002,.092,.085,.108),(.000,.004,.100,.094,.116),(.050,.000,.082,.094,.104),(.092*FL_,-.012,.056,.086,.082),(.140*FL_,-.022,.044,.072,.068),(.180*FL_,-.026,.032,.056,.054)],k=.02,pot=3.,cap=.5),
 K.loft([(.040,.066,.014,.02,.036),(.100*FL_,.032,.016,.02,.029),(.168*FL_,.012,.013,.02,.027),(.192*FL_,.002,.008,.014,.022)],k=.010,pot=3,cap=.4),
 K.elip(.040,.156*FL_,-.042,(.042,.046,.038),k=.010),K.elip(.0,.150*FL_,-.088,(.034,.036,.022),k=.010),K.elip(.052,.070,.056,(.042,.032,.014),giro=-24,k=.016),K.elip(.092,.030,-.018,(.036,.054,.042),giro=-10,k=.012),K.elip(.080,-.006,-.074,(.040,.066,.040),k=.014),
 K.elip(.074,.098,.030,(.026,.020,.015),tira=1,k=.018),K.elip(.066,.108,-.040,(.012,.030,.016),tira=1,k=.016)]
rf=.80 if AVE else 1.
if not HIP: TRO=[Loft(Z([(.462,.568,.040,.070,.060),(.420,.570,.090,.110,.115),(.330,.570,.114,.128,.154),(.225,.562,.106,.118,.148),(.105,.548,.112,.148,.156),(-.030,.543,.120,.186,.170),(-.160,.540,.130,.214,.182),(-.270,.540,.134,.208,.176),(-.365,.542,.116,.172,.154),(-.445,.550,.072,.112,.112)]),['garupa',(2.4,1.1,'lombo'),(3.9,1.,'peito')],k=.03,pot=2.2,cap=.5)]
else: TRO=[Loft([(.470,.620,.045,.080,.062),(.425,.624,.094,.120,.118),(.335,.626,.114,.135,.150),(.225,.616,.106,.130,.148),(.105,.598,.112,.156,.156),(-.030,.588,.126,.190,.168),(-.160,.584,.138,.212,.174),(-.270,.584,.138,.206,.164),(-.365,.588,.116,.168,.142),(-.440,.596,.070,.110,.104)],['garupa',(2.4,1.1,'lombo'),(3.9,1.,'peito')],k=.03,pot=2.2,cap=.5)]
VOL=TRO+[Loft(PESC,['peito',(.75,1.1,'pesc1'),(1.75,1.,'pesc2'),(2.75,.6,'cabeca')],k=.035,pot=2.15,cap=.6),*CAB,
 Loft(Z([(-.190,.676,.030,.046,.030,.070),(-.262,.606,.054,.066,.042,.104),(-.345,.505,.052,.060,.050,.112)]) if not HIP else [(-.195,.715,.034,.046,.030,.070),(-.265,.645,.054,.066,.042,.100),(-.342,.545,.052,.060,.050,.106)],['escap#'],k=.014,pot=2.2),
 Elip((.118,-.342,FR['omb'][1]-.010),(.062,.074,.090),{'umero#':.8,'peito':.2},giro=20,k=.014),Elip((.118,-.240,FR['cot'][1]+.085),(.054,.082,.094),{'umero#':.85,'peito':.15},giro=28,k=.012),Elip((.048,-.410,z_(.500) if not HIP else .545),(.054,.044,.090),{'peito':.8,'umero#':.2},giro=-8,k=.018),
 Elip((0,-.462,z_(.49) if not HIP else .53),(.010,.028,.09),tira=1,k=.03)]
c_,j_,b_=FR['cot'][1],FR['joe'][1],FR['bol'][1]
if AVE:   # braco emplumado e canela de aguia
    VOL+=[Loft([(FR['omb'][0]+.020,FR['omb'][1],.064,.092,.052,XF),(-.248,c_+.016,.080,.080,.062,XF),(-.250,c_-.05,.070,.064,.058,XF),(-.260,c_*.42+j_*.58+.02,.048,.044,.044,XF),(-.268,j_+.020,.036,.036,.036,XF),(-.276,j_-.040,.033,.034,.034,XF),(-.288,b_+.030,.036,.038,.040,XF),(-.294,b_-.006,.034,.036,.042,XF)],['umero#',(.75,1.,'antebr#'),(4.05,.8,'canela#'),(6.1,.7,'pataf#')],k=.022,pot=2.4,cap=.4)]
else: VOL+=[Loft(Z([(-.330,.500,.066,.092,.058,.108),(-.248,.388,.082,.082,.066,XF),(-.250,.322,.078,.070,.068,XF),(-.262,.240,.062,.058,.058,XF),(-.271,.165,.056,.056,.056,XF),(-.281,.108,.056,.056,.060,XF),(-.292,.064,.056,.062,.066,XF)]),['umero#',(.75,1.,'antebr#'),(4.05,.8,'canela#'),(5.6,.8,'pataf#')],k=.022,pot=2.4,cap=.4),Elip((XF,-.304,.042),(.074,.066,.050),{'pataf#':1.},k=.012)]
if not HIP: VOL+=[Elip((.085,.305,z_(.585)),(.090,.135,.098),{'garupa':.75,'coxa#':.25},giro=-8,k=.018),
 Loft(Z([(.325,.585,.090,.090,.055,.108),(.272,.500,.112,.120,.074,.124),(.222,.412,.092,.140,.078,.128),(.272,.330,.070,.092,.068,.126),(.345,.254,.053,.062,.052,XT),(.386,.200,.049,.056,.049,XT),(.373,.145,.047,.047,.048,XT),(.354,.090,.050,.050,.056,XT),(.340,.056,.054,.060,.062,XT)]),['garupa',(.75,1.2,'coxa#'),(2.3,1.,'gaskin#'),(5.,.8,'metat#'),(7.4,.8,'patat#')],k=.026,pot=2.3,cap=.45),
 Elip((.118,.362,z_(.470)),(.062,.078,.125),{'coxa#':.7,'garupa':.3},giro=16,k=.016),Elip((XT,.420,z_(.222)),(.016,.022,.028),{'metat#':1.},giro=-20,k=.018),Elip((XT,.326,.042),(.071,.064,.050),{'patat#':1.},k=.012),
 Elip((.158,.170,z_(.545)),(.026,.050,.085),tira=1,giro=22,k=.05)]
else: VOL+=[Elip((.084,.290,.628),(.088,.145,.098),{'garupa':.75,'coxa#':.25},giro=-12,k=.018),
 Loft([(.300,.630,.10,.10,.055,.100),(.265,.545,.112,.112,.066,.110),(.238,.462,.086,.134,.066,.112),(.278,.392,.068,.090,.060,.108),(.340,.332,.050,.060,.044,XT),(.388,.282,.047,.056,.044,XT),(.390,.215,.038,.043,.036,XT),(.380,.150,.034,.041,.033,XT),(.366,.100,.040,.046,.041,XT),(.340,.066,.036,.038,.036,XT)],['garupa',(.75,1.3,'coxa#'),(2.35,1.,'gaskin#'),(5.,.8,'metat#'),(8.05,.7,'patat#')],k=.024,pot=2.3,cap=.45),
 Elip((.098,.360,.535),(.052,.066,.118),{'coxa#':.65,'garupa':.35},giro=14,k=.016),Elip((XT,.424,.308),(.016,.024,.032),{'metat#':1.},giro=-20,k=.018),Elip((.152,.155,.590),(.024,.050,.080),tira=1,giro=20,k=.05)]
VOL+=[Elip((.148,-.165,z_(.600)),(.010,.016,.10),tira=1,giro=32,k=.03)]
YC,ZC=K.HC
def ondedetalhe(P):
    if P is None: return 0
    cab=sm((YC+.12-P[:,1])/.06)*sm((P[:,2]-(ZC-.20))/.05); pe_=sm((.30-P[:,2])/.08); return np.maximum(cab*.97,pe_*.45)
# ---------------------------------------------------------------- cores na malha
def camadas(p):
    ax=lambda P:np.abs(P[:,0]); y_=lambda P:P[:,1]; zz=lambda P:P[:,2]; cb=K.abx
    zb=lambda P:np.interp(y_(P),[-.43,-.36,-.16,.10,.22,.33,.45],[.50,.44,.400,.436,.475,.48,.48])*(KZ if not HIP else 1.07)
    def ventre(P): v=zb(P)+.020*serra(y_(P)*15)-zz(P); v=np.where(y_(P)>.12,np.minimum(v,.060-ax(P)),v); return np.where((zz(P)<.35)|(y_(P)<-.34),-1,v)
    def dentro(P,q=0.): t=y_(P)>0; x=np.where(t,XT,XF); return np.where((zz(P)<z_(.50))&(t|MAN),(x-.036+q)-ax(P)-.7*np.maximum(0,zz(P)-.30),-1)
    L=[]
    if AVE:
        def capuz(P): a=np.arctan2(P[:,0],.8-zz(P)); return .66*(-y_(P)-.300)+.42*(zz(P)-.60)+.030*serra(a/TAU*13)+.028
        def canela(P): a=np.arctan2(P[:,0]-np.sign(P[:,0])*XF,y_(P)+.262); return np.where(y_(P)<-.08,j_+.085+.045*serra(a/TAU*6)-zz(P),-1)
        L=[('claro',lambda P:np.maximum(ventre(P),dentro(P)),None),('cara' if GRI else 'crina',capuz,None),('pata',canela,None)]
        if HIP:
            def bota(P): return np.where(y_(P)>.12,.235+.055*serra(np.arctan2(P[:,0]-np.sign(P[:,0])*XT,y_(P)-.378)/TAU*6)-zz(P),-1)
            L+=[('pata',bota,None),('cara',lambda P:np.where(zz(P)<.82,-1,cb(P)[0]+.085+.02*serra(np.arctan2(P[:,0],cb(P)[1])/TAU*11)),None)]
        else: L+=[('claro',lambda P:np.where(y_(P)>.12,.090+.035*serra(np.arctan2(P[:,0]-np.sign(P[:,0])*XT,y_(P)-.345)/TAU*7)-zz(P),-1),None)]
        lac=[(np.array([noface(p,(0,.0,.0),(x*s,a,b))[0] for x,a,b in((.070,.080,.008),(.066,.050,-.006),(.076,.020,-.004))]),A(.010,.007,.0)*K.HK) for s in(-1,1)]
        L+=[('risco',lambda P:risca(P,lac),None)]
    else:
        def bola(P,x,a,b,r,e=(1,1,1)): A_,B_,X=cb(P); return r-np.sqrt(((X-x)/e[0])**2+((A_-a)/e[1])**2+((B_-b)/e[2])**2)
        def rosto(P): A_,B_,X=cb(P); m=np.max([bola(P,.036,.165*FL_,-.046,.052),bola(P,0,.150*FL_,-.09,.056,(1.2,1,1)),bola(P,.100,-.005,-.070,.052,(1,1.1,.9)),bola(P,.056,.090,.066,.014,(1.7,1.2,.7))],0); return np.where(A_<-.10,-1,m)
        def meia(P): t=y_(P)>0; return .100+.045*serra(np.arctan2(P[:,0]-np.sign(P[:,0])*np.where(t,XT,XF),y_(P)-np.where(t,.345,-.29))/TAU*7)-zz(P)
        R=[]
        for s in(-1,1):
            for (y0,z0),(y1,z1),(y2,z2),W in(((.170,.700),(.150,.600),(.140,.520),.0115),((.232,.700),(.215,.610),(.190,.520),.0125),((.294,.700),(.280,.610),(.245,.510),.0135),((.354,.690),(.348,.610),(.305,.495),.0135),((.408,.670),(.412,.590),(.365,.480),.0125)):
                t=np.linspace(0,1,9)[:,None]; q=A(y0,z0)*(1-t)**2+2*A(y1,z1)*t*(1-t)+A(y2,z2)*t*t; P=[]
                for k,(y,z) in enumerate(q): P.append(p.c.raio(A(0,y,z_(.56)),A(s*(.10+1.2*(k/8)**1.1),0,(z_(z)-z_(.56))/.14*(1 if k<5 else .8)) if k<6 else A(s,0,(z_(z)-z_(.56))/.16),0)[0])
                R.append((np.array(P),W*np.interp(np.linspace(0,1,9),(0,.12,.4,.75,1),(.3,.8,1.,.75,0))))
            for q in(((.402,.470),(.360,.432),(.306,.420),(.262,.430),.0110),((.392,.408),(.346,.380),(.292,.368),(.246,.380),.0105),((.420,.275),(.380,.262),(.335,.275),(.318,.300),.0095)):
                P=[p.c.raio((s*.10,y,z_(a)),(s,0,0),0,mx=.2)[0] for y,a in curva(np.array(q[:4]),4)[0]]; R.append((np.array(P),q[4]*np.interp(np.linspace(0,1,len(P)),(0,.3,.7,1),(.4,1,.8,0))))
        lac=[(np.array([noface(p,(0,.05,-.02),(x*s,a,b))[0] for x,a,b in((.044,.116,.018),(.040,.130,-.004),(.046,.142,-.022))]),A(.009,.006,.0)*K.HK) for s in(-1,1)]
        L=[('lista',lambda P:risca(P,R),None),('claro',lambda P:np.max([ventre(P),dentro(P,-.004),rosto(P),meia(P)],0),None),('risco',lambda P:risca(P,lac),None)]
    return L+[('garra',lambda P:.006-zz(P),None)]
# ---------------------------------------------------------------- cabecas
def bico_(p):
    HK=K.HK; k=1.06 if GRI else .98; cu=[(.066,.046),(.108,.056),(.148,.048),(.182,.020),(.200,-.022),(.199,-.074)]; to=[(.052,-.034),(.100,-.032),(.138,-.032),(.163,-.034),(.182,-.048),(.196,-.078)]; w=[.054,.044,.034,.025,.015,.0025]; R=[]
    for (a,b),(a2,b2),x in zip(cu,to,w): m=lambda t:(a+(a2-a)*t,b+(b2-b)*t); R.append([h3(q*x,.066+(m(t)[0]-.066)*k,m(t)[1]) for q,t in((0,0),(.46,.10),(.98,.48),(.86,1.),(.35,1.03),(-.35,1.03),(-.86,1.),(-.98,.48),(-.46,.10))])
    V,F=grade(R,1); F=vira(V,F,h3(0,.12,.0)); n=9; cera='cera' if GRI else 'crina2'; p.poe(V,F,[cera if i<n else ('bico' if i<4*n or HIP else 'bico2') for i in range(len(F))],K1,[(1.06,1.,.90,.74,.7,.74,.90,1.,1.06)[i%n] for i in range(len(F))])
    R=[[h3(q*x,a,b0+(b1-b0)*t) for q,t in((-.9,0),(.9,0),(.8,.6),(.3,1),(-.3,1),(-.8,.6))] for a,b0,b1,x in((.046,-.036,-.076,.047),(.098,-.034,-.072,.038),(.140,-.036,-.062,.025),(.164,-.040,-.052,.010))]; V,F=grade(R,1); F.append(tuple(range(18,24))); p.poe(V,vira(V,F,h3(0,.10,-.05)),'bico',K1,.86)
    for s in(-1,1):
        q=[h3(s*x,a,b) for x,a,b in((.0485,.098,.018),(.0455,.112,.024),(.0445,.120,.014),(.0480,.106,.006))]; q=[v+A(s*.004,0,0) for v in q]; p.poe(q,[(0,1,2,3),(3,2,1,0)],'risco',K1)
        V=[]; pts=[h3(s*x,a,b) for x,a,b in((.052,.052,-.036),(.0445,.100,-.033),(.034,.140,-.034),(.024,.166,-.038))]; [V.extend([v+A(s*.0035,0,.0045),v+A(s*.0035,0,-.0055)]) for v in pts]; F=[(2*i,2*i+1,2*i+3,2*i+2) for i in range(3)]; p.poe(V,F+[f[::-1] for f in F],'risco',K1)
def cabeca(p):
    if AVE:
        bico_(p); cr=('cara','crina') if GRI else ('cara','membr')
        for s in(-1,1):
            olho(p,s,.080,.046,.012,1.55,-.30,'cara',lado_=.90,fr=.46)
            # sobrancelha: tres penas curtas por cima do olho e as 'orelhas' de pena
            for j,(a,b,l) in enumerate(((.074,.040,.125),(.040,.056,.130),(.004,.062,.125))): q,n=noface(p,(0,0,0),(s*.062,a,b),-.004); folha(p,q,-FW*1.+UP*(.20+.16*j)+A(s*.22,0,0),n,l*K.HK*1.05,.019*K.HK,cr[j%2],K1,.10,1.)
            L='E' if s>0 else 'D'; b=h3(s*.056,-.026,.066)
            for j,(l,w,ab,up,cl) in enumerate(((.24,.036,.42,.56,cr[1]),(.28,.032,.24,.36,cr[0]),(.20,.028,.62,.26,cr[1]),(.15,.026,.44,.80,cr[0]))): folha(p,b+A(s*.008*j,0,0),-FW+UP*up+A(s*ab,0,0),UP*1.+FW*.35+A(s*.35,0,0),l,w,cl,{'orelha'+L:1.},.10,(1.,.95,1.03,.98)[j])
        # capacete de penas: fileiras deitadas da testa para a nuca e nas faces
        R=[]
        for r_,(a,m,am,l) in enumerate(((-.085,11,118,.125),(-.045,10,112,.115),(-.004,9,104,.105),(.036,5,40,.090))):
            for i in range(m):
                g_=-am+2*am*(i+.5*(r_%2)*(i<m-1))/(m-1); q,n=noface(p,(a,-.0,0) if 0 else (0,a,.0),(S(rad(g_))*.13,a,Co(rad(g_))*.12))
                if abs(g_)>50 and r_==2 and abs(g_)<88: continue
                R.append(dict(o=q,d=-FW-UP*.25*sm((abs(g_)-60)/50),l=l*K.HK,w=.028*K.HK,cl=cr[(i+r_)%2] if GRI else ('cara','cara','membr')[(i+r_)%3],sobe=.014+.006*(3-r_)*0,cola=.9,mole=.05,e=.011,pf=(.62,1.02,1.08,.84,.12),W=K1))
        pelos(p,R)
        if HIP: galhada(p)
        return
    for s in(-1,1):
        olho(p,s,.066,.106,.028,1.42,-.36,'crina',lado_=.62,fr=.76)
        b=h3(s*.098,-.028,.086); orelha(p,s,b,A(s*.86,0,0)+UP*.62-FW*.10,FW*.86+A(s*.42,0,0),.078*K.HK,[(-.35,.036,.026,'pelo','pelo'),(.10,.043,.025,'pelo','crina'),(.50,.042,.020,'crina','crina'),(.82,.030,.013,'crina','juba2'),(1.0,.013,.007,'juba2','juba2')])
        linha(p,[(s*x,a*FL_,b_) for x,a,b_ in((.010,.205,-.066),(.034,.196,-.074),(.060,.150,-.070),(.072,.105,-.052))],de=(0,.10*FL_,-.055))
        for x,a,l,r in((.038,.180,.075,.0145),(.024,.196,.030,.008),(.056,.140,.036,.009)): q=h3(s*x,a*FL_,-.056); espinho(p,q,q-UP*l*K.HK*1.05-FW*.012*(l>.05),r*K.HK,'dente',K1,6,curva=q-UP*l*.6*K.HK+FW*.016 if l>.05 else None)
        for x,l,r in((.034,.050,.011),): q=h3(s*x,.160*FL_,-.092); espinho(p,q,q+UP*l*K.HK+A(s*.018,0,0),r*K.HK,'dente',K1,5)
        # chifre anelado: sobe, abre e volta a ponta para a frente
        b=h3(s*.070,-.012,.090); C=np.array([b,b+A(s*.055,.030,.070),b+A(s*.118,.045,.150),b+A(s*.150,.010,.236),b+A(s*.125,-.060,.290),b+A(s*.085,-.115,.296)]); P,_=curva(C,3); t=np.linspace(0,1,len(P)); r=.047*(1-t)**.75+.003; r=r*(1+.10*(np.arange(len(P))%2)*(t<.8)); V,F=tubo(P,r,7); p.poe(V,F,['ferr' if i//7%2 and t[min(i//7,len(t)-1)]<.75 else 'chifre' for i in range(len(F))],K1,[1.05 if i%2 else .92 for i in range(len(F))])
    a0=.196*FL_; V=[h3(*q) for q in((-.021,a0-.018,.010),(.021,a0-.018,.010),(-.028,a0+.004,-.001),(.028,a0+.004,-.001),(-.014,a0+.012,-.018),(.014,a0+.012,-.018),(-.032,a0-.026,-.004),(.032,a0-.026,-.004),(0,a0+.006,-.036))]; p.poe(V,vira(V,[(0,2,3,1),(2,4,5,3),(0,6,2),(6,4,2),(1,3,7),(3,5,7),(4,8,5),(6,8,4),(7,5,8)],h3(0,a0-.05,-.01)),['chifre']*2+['risco']*7,K1)
def galhada(p):
    for s in(-1,1):
        b=h3(s*.044,-.018,.080); P,_=curva(np.array([b-A(0,0,.02),b+A(s*.045,.050,.060),b+A(s*.125,.070,.100),b+A(s*.190,.045,.150),b+A(s*.210,-.020,.200)]),3); t=np.linspace(0,1,len(P)); w=np.interp(t,(0,.1,.5,.9,1),(.032,.024,.019,.012,.004)); galho(p,P,w,w*.86,'chifre',K1,(0,1,0)); i=lambda u:P[int(round(u*(len(P)-1)))]
        for u,d,c,r in((.17,A(s*.020,-.140,.070),A(s*.02,-.08,.0),.0165),(.50,A(s*.035,-.125,.090),A(s*.03,-.08,.02),.0145),(.58,A(s*.130,.020,.060),A(s*.09,.02,.01),.0145),(.83,A(-s*.055,-.080,.080),A(-s*.02,-.05,.03),.0115),(.80,A(s*.080,.025,.075),A(s*.06,.02,.03),.0110)):
            a=i(u); Q=bez(a,a+c,a+d,5); galho(p,Q,r*np.linspace(1,.18,5),r*.85*np.linspace(1,.18,5),['chifre']*3+['ponta'],K1,(0,1,0),5)
# ---------------------------------------------------------------- pes de aguia e casco
def garras(p):
    """tres dedos na frente e um atras: juntas marcadas, escamas em cima e garra curva"""
    for s in(-1,1):
        L='E' if s>0 else 'D'; W={'dedof'+L:1.}
        for j,(ab,l,dx,W_) in enumerate(((-.42,.105,-.020,W),(0.,.125,.0,W),(.42,.105,.020,W),(3.0,.070,.0,{'pataf'+L:1.}))):
            o=A(s*(XF+dx),PF[0]+(.012 if j<3 else .050),0); D=A(s*S(ab),-Co(ab),0); T=A(D[1],-D[0],0); r=.0225; R=[]
            for t,h,w in((-.25,.052,.95),(.12,.050,1.08),(.38,.036,.86),(.62,.042,1.0),(.86,.030,.80),(1.0,.022,.60)): R.append([o+D*l*t+T*r*w*x+A(0,0,z) for x,z in((-.85,.0),(-1.05,h*.45),(-.50,h),(.50,h),(1.05,h*.45),(.85,.0))])
            V,F=grade(R,1); F+=[tuple(range(30,36)),tuple(range(6))]; p.poe(V,vira(V,F,np.array(R).mean((0,1))),'pata',W_,[(.88 if (i//6)%2 else 1.04) for i in range(32)]); e=o+D*l*.92+A(0,0,.020); espinho(p,e,e+D*.066-A(0,0,.017),.0165,'garra',W_,6,curva=e+D*.050+A(0,0,.024),ponta=.06)
        for i in range(4): u=i/3; q=gruda(p,A(s*XF,-.310+.012*u,j_-.01-(j_-.075)*u)); escama(p,q,A(0,-1,.1),(0,0,-1),.046,.054,.009,'pata',{'canela'+L:1.},1.05 if i%2 else .92)
        if HIP:   # casco de tras
            y0=PT[0]+.050; R=[]
            for z,fr,ba,w in((0,-.052,.040,.050),(.014,-.049,.040,.050),(.050,-.030,.040,.043),(.070,-.018,.034,.037)): R.append([(s*XT+w*x,y0+(fr if v<0 else ba)*abs(v),z) for x,v in((-.62,-.86),(0,-1.04),(.62,-.86),(1.,-.05),(.80,.85),(-.80,.85),(-1.,-.05))])
            V,F=grade(R,1); F+=[tuple(range(7)),tuple(range(21,28))]; p.poe(V,vira(V,F,np.array(R).mean((0,1))),['casco']*14+['garra']*7+['casco','pata'],{'dedot'+L:1.},[.88]*7+[1.05]*7+[1.]*7+[.8,1.])
# ---------------------------------------------------------------- penas e pelos do corpo
def plumagem(p):
    g=np.random.default_rng(7); R=[]; N=VOL[1]; PF_=(.62,1.02,1.08,.84,.12)
    if AVE:
        cs=(('cara','crina'),)*5 if GRI else (('crina','ponta2'),('crina','crina2'),('crina2','crina'),('cara','crina'),('cara','membr'))
        for c,(t,am,m,l,w,so) in enumerate(((.10,165,17,.165,.036,.020),(.62,168,17,.170,.035,.026),(1.15,170,16,.165,.033,.030),(1.70,170,15,.155,.031,.032),(2.25,170,14,.140,.028,.034),(2.75,168,12,.120,.025,.034))):
            for i in range(m):
                a=-am+2*am*(i+.5*(c%2)*(i<m-1))/(m-1)+(g.random()-.5)*4; s=1 if a>=0 else -1; aa=abs(a); q,n,D=anelp(p,N,t,aa,s); baixo=sm((aa-80)/50); li=(-.185-q[1])/.75 if aa<62 else 9.
                if li<.05: continue
                cc=cs[min(c,4)]; R.append(dict(o=q,d=-D*(1-.35*baixo)+A(0,.02,-1)*(.25*sm(aa/60)+.45*baixo),l=min(li,l)*(1+.14*(g.random()-.5)),w=w,cl=cc[(i+c)%2],sobe=so*(1+.5*baixo),cola=1-.25*baixo,mole=.13,e=.012,pf=PF_,W=None if c<5 else K1))
        for r_,(z0,n,l) in enumerate(((.500,5,.13),(.575,7,.14),(.650,7,.14))):
            z0+=0 if GRI else .035
            for i in range(n): u=(i-(n-1)/2)/((n-1)/2); q=p.c.raio((0,-.27-.03*r_,z0),(u*.95,-1,0),0,mx=.34)[0]; R.append(dict(o=q,d=(u*.18,.10,-1),l=l*(1-.10*abs(u)),w=.040,cl=cs[0][(i+r_)%2],sobe=.020,cola=.75,mole=.10,e=.012,pf=PF_))
        cx=('pelo','claro') if GRI else ('crina','crina2')
        for s in(-1,1):   # calcao de penas: ombro, braco e barra sobre a canela
            for r_,(z,n,l,y0) in enumerate(((.255,7,.085,-.255),(.315,7,.095,-.250),(.375,6,.100,-.245),(.440,5,.105,-.275),(.505,4,.105,-.300))):
                z*=KZ if GRI else 1.05
                for i in range(n):
                    a=(-75+(330 if r_<2 else 210)*i/(n-1)) if r_<3 else (-60+140*i/(n-1)); d=A(s*Co(rad(a)),S(rad(a)),0); q=p.c.raio(A(s*(XF+.004),y0,z),d,0,mx=.2)[0]
                    if q[0]*s<.035: continue
                    R.append(dict(o=q,d=(d[0]*.14,.12+d[1]*.12,-1),l=l,w=.032,cl=cx[(i+r_)%2] if r_ else cx[0],sobe=.014,cola=.85,mole=.08,e=.011,pf=PF_))
        if HIP:   # franja verde no boleto e atras do jarrete
            for s in(-1,1):
                for k in range(8): a=TAU*(k+.5)/8; q=gruda(p,A(s*XT+S(a)*.034,.374+Co(a)*.040,.150)); R.append(dict(o=q,d=(S(a)*.45,Co(a)*.45+.1,-1),l=.110+.02*Co(a),w=.026,cl=('asa','membr')[k%2],sobe=.026,cola=.35,mole=.15,e=.012,W={'metat'+('E' if s>0 else 'D'):1.}))
                for k,(y,z) in enumerate(((.425,.330),(.420,.395),(.420,.460))): q=gruda(p,A(s*XT,y,z)); R.append(dict(o=q,d=(0,.6,-1),l=.100,w=.030,cl=('membr','asa','cara')[k],sobe=.030,cola=.4,mole=.15,e=.012))
    else:
        cs=(('crina','juba2'),('crina','juba'),('juba','crina'),('juba','crina'),('juba','pelo'))
        for c,(t,am,m,l,w,so) in enumerate(((.0,150,13,.225,.052,.075),(.55,160,15,.245,.050,.105),(1.15,166,15,.245,.049,.115),(1.75,168,15,.225,.046,.112),(2.35,168,14,.200,.042,.105),(2.85,150,13,.185,.042,.095))):
            for i in range(m):
                a=-am+2*am*(i+.5*(c%2)*(i<m-1))/(m-1)+(g.random()-.5)*7; s=1 if a>=0 else -1; aa=abs(a); q,n,D=anelp(p,N,t,aa,s); baixo=sm((aa-85)/50); li=(-.175-q[1])/.80 if aa<62 else 9.
                if li<.06: continue
                R.append(dict(o=q,d=-D*(1-.35*baixo)+A(0,.03,-1)*(.35*sm(aa/60)+.75*baixo),l=min(li,l)*(1+.24*(g.random()-.5))*(1+.30*baixo),w=w,cl=cs[min(c,4)][(i+c)%2] if g.random()>.12 else 'juba2',sobe=so*(1+.5*baixo)*(.55 if aa<30 and c<2 else 1),cola=1-.45*baixo,mole=.24,e=.026))
        for c,(a0,m,l,w,so,fo) in enumerate(((-.108,15,.200,.054,.085,1.05),(-.075,19,.230,.054,.105,.90),(-.030,17,.205,.052,.105,.55))):      # moldura do rosto: duas coroas que abrem para fora e para tras
            for i in range(m):
                a=-168+336*(i+.5*c*(i<m-1))/(m-1)+(g.random()-.5)*6; aa=abs(a)
                if 24<aa<58 and c==2 or 30<aa<52: continue
                q,n=noface(p,(0,a0,0),(S(rad(a))*.13,a0,Co(rad(a))*.12),-.012); R.append(dict(o=q,d=-FW*(fo if aa<100 else .35)+(UP*Co(rad(a))+A(S(rad(a)),0,0))*.75-UP*.45*(aa>100),l=l*(1+.2*(g.random()-.5))*(1.15 if aa>110 else .72 if aa<30 else 1),w=w,cl=(('juba','crina','juba') if c<2 else ('pelo','juba','crina'))[i%3],sobe=so*(.7 if aa<30 else 1),cola=.35,mole=.14,e=.026,W=K1))
        for r_,(b_,m) in enumerate(((.045,7),(.0,8),(-.045,7))):      # nuca
            for i in range(m): x=(i-(m-1)/2)/((m-1)/2)*.105; q,n=noface(p,(0,-.03,b_*.5),(x,-.17,b_),-.012); R.append(dict(o=q,d=-UP-FW*.85+A(x*4,0,0),l=.20,w=.050,cl=('juba','crina','juba')[(i+r_)%3],sobe=.070,cola=.4,mole=.16,e=.024,W={'cabeca':.6,'pesc2':.4}))
        for i in range(5): u=(i-2)/2; q=h3(u*.044,.165-.02*abs(u),-.090); R.append(dict(o=q,d=-UP-FW*.12+A(u*.25,0,0),l=.150-.045*abs(u),w=.030,cl=('juba','crina')[i%2],sobe=.0,cola=.0,mole=.20,e=.022,W=K1))     # barba
        for s in(-1,1):
            for i,(z,l) in enumerate(((.415,.105),(.350,.095),(.285,.080))): q=gruda(p,A(s*(XF+.008),-.160,z)); R.append(dict(o=q,d=(s*.10,.45,-1),l=l,w=.036,cl=('crina','juba','crina')[i],sobe=.022,cola=.5,mole=.18,e=.014))
        for i,y in enumerate((.190,.250,.312,.372,.425)): q=p.c.raio((0,y,.56),(0,0,1),0)[0]; espinho(p,q-A(0,0,.015),q+A(0,.050,.085-.008*i),.024,'ferr2',None,5,curva=q+A(0,.0,.055))     # espinhos do lombo
    pelos(p,R)
# ---------------------------------------------------------------- arreio
def rede(p):
    '''cabecada de aguia: testeira atras dos olhos, faceira ate a argola na raiz do bico e redea'''
    vo=np.linspace(-128,128,13); R=[noface(p,(0,-.022,0),(S(rad(a))*.14,-.022+.030*(abs(a)>100),Co(rad(a))*.13),.010) for a in vo]; V,F=fita([r[0] for r in R],[r[1] for r in R],[FW]*13,.026,.010); p.poe(V,F,'couro',K1)
    q,n=noface(p,(0,-.022,0),(0,-.022,.12),.016); joia(p,q,n,.017,K1,1.3,cl='gema' if GRI else 'manta')
    for s in(-1,1):
        P=[noface(p,(0,a,b),(s*.2,a,b),.006) for a,b in((.056,-.044),(.022,-.052),(-.016,-.050))]; V,F=fita([r[0] for r in P],[r[1] for r in P],[UP]*3,.018,.007); p.poe(V,F,'couro',K1); q,nn=P[0]; V,F=tubo([q+nn*.006+(FW*S(a)+UP*Co(a))*.017 for a in(TAU*k/8 for k in range(8))],.0055,4,1); p.poe(V,F,'metal',K1); botao(p,P[2][0]+nn*.010,P[2][1],.015,'metal',K1)
        DZ=SELA-.765; Q=[q+A(s*.008,.012,-.004)]+[p.c.raio((0,y,z),(s,0,0),o,mx=.5)[0] for y,z,o in((PESC[3][0],PESC[3][1]-.01,.030),(PESC[2][0],PESC[2][1],.046),(-.330,PESC[1][1]+.03,.058))]+[A(s*.080,-.225,.835+DZ),A(s*.030,-.166,.850+DZ)]; n=6; u=np.repeat(np.linspace(0,1,n),4); w0=np.clip(1-u*1.9,0,1); wp=np.clip((u-.45)/.5,0,1); wn=1-w0-wp; V,F=fita(Q,[A(s,0,.15)]*n,[(0,-.3,1)]*n,.016,.005); p.poe(V,F,'couro',{'cabeca':w0,'pesc2':wn*.5,'pesc1':wn*.5,'peito':wp})
def arreio(p):
    zc=SELA-.155; n0=p.n; PE={'peito':1.}; an=[0,16,32,48,62,74,85.] if AVE else [0,16,34,52,68,82,94.]
    manta(p,(-.190,-.158,-.080,.010,.090,.152,.186),an,7,cl=('manta','metal'),botoes=((-.120,50),(.122,50))); p.capas=[(n0,p.n)]; sela(p,1.04,1,C=('sela',SELA2,'metal')); cilha(p,-.105,.046)
    if AVE: m,n=peitoral(p,.600 if GRI else .635,.085,.064,cl=('metal','couro'),fiv=(2,4),y0=-.215,recuo=.03); m=m+n*.006; joia(p,m,n,.030,None,1.25,cl='gema' if GRI else 'manta')
    else:
        m,n=peitoral(p,.590,.10,.070,cl=('metal','couro'),fiv=(2,4,5)); placa(p,m,n,(0,0,1),.050,.064,'manta','metal',ESCUDO,.020)
    # rolo atras da sela e bolsas
    o=A(0,.215,SELA+.030); rolo(p,o,(1,0,0),.150,.050,'manta',(-.55,.55),{'lombo':1.} if 0 else PE,'couro','metal' if GRI else 'couro')
    if AVE: rede(p)
    else: cabecada(p,.140*FL_,-.030,((.075,-.028),(.022,-.018),(-.026,-.004),(-.066,.020)),((-.62,.76,.004),(-.52,.72,.006),(-.43,.73,.010),(-.330,.74,.020)))
    if HIP:
        for s in(-1,1): q=lado(p,-.245,.690,s,.012); placa(p,q,(s,-.35,.25),(0,.1,1),.044,.054,'manta','metal',LOSANGO,.018,PE)
# ---------------------------------------------------------------- caudas
def rabo_(p):
    if GRI:
        r=lambda t:np.interp(t,(0,.12,.5,.85,1),(.052,.040,.031,.027,.020)); cauda(p,r,lambda i,j:'pelo',[dict(t0=.74,t1=1.26,m=6,w=.036,r0=.028,r1=.060,cl=('asa','asa2'),fase=0),dict(t0=.74,t1=1.06,m=6,w=.036,r0=.034,r1=.075,cl=('asa2','asa'),fase=.5)]); return
    if HIP:   # leque de plumas compridas, verdes e laranja
        G_=Folhas(p); N=[(-1.0,.40,0),(-.72,.50,1),(-.45,.58,2),(-.20,.64,0),(0.,.68,1),(.20,.64,2),(.45,.58,0),(.72,.50,1),(1.0,.40,2)]+[(x,.30,3) for x in(-.75,-.45,-.15,.15,.45,.75)]
        CL=(('asa','asa','membr','ponta'),('cara','cara','ponta','ponta2'),('membr','membr','asa','ponta'),('crina','crina','crina2'))
        for i,(u,l,c) in enumerate(N): G_.nova('q' if c<3 else 'c',CL[c],(1.,.94)[i%2])
        def fn(B,f,mo):
            M=B['garupa'] if B else np.eye(4); w=TAU*f; g_=mo is None or mo=='para'; o=[]; R=M[:3,:3]@np.diag([1/LARGO if B else 1,1,1])
            el=-52+3*S(w) if g_ else (-22+13*S(2*w-1.2) if mo=='corre' else -6-14*S(w-.9)); lq=.42 if g_ else .50 if mo=='corre' else .62+.16*S(w-.9); az=(0 if g_ else 7)*S(w-.6)+(4*S(w) if g_ else 0)
            for i,(u,l,c) in enumerate(N): a=rad(u*62*lq+az); e=rad(el+(10 if c==3 else 0)-6*abs(u)+(3*S(w-abs(u)) )); d=A(S(a)*Co(e),Co(a)*Co(e),S(e)); q=P3(M,A(u*.030,.450+(-.02 if c==3 else 0),.650+(.020 if c==3 else .0)-.010*abs(u))); n=un(A(-S(a)*.25,-S(e),Co(e))); ar=(.20 if g_ else .10*S(w*(2 if mo=='corre' else 1)-2.)-.02)-(.0 if g_ else .06); o.append((q,R@d,R@n,l,.043 if c<3 else .038,.012,ar if not g_ else -.24))
            return o
        G_.poe(fn,{'garupa':1.}); return
    # ferrao: gomos de couraca, cada um uma peca rigida; arqueia por cima do lombo
    NG=8; RA=(.066,.062,.058,.054,.050,.047,.044,.042); LG=(.088,.088,.088,.088,.084,.080,.076,.070)
    def linha(B,f,mo):
        M=B['garupa'] if B else np.eye(4); w=TAU*f; q=P3(M,A(0,.440,z_(.600))); pg=math.degrees(math.atan2(M[2,1],M[1,1])); P=[q]; E=[]
        for k in range(NG+2):
            c=mo in('corre','voa'); el=(14,40,64,88,112,136,160,184,214,262)[k]+(0 if not c else (-12*min(1,k/3)+4*S(2*w-.5*k) if mo=='corre' else -26*min(1,k/2)+9*S(w-.45*k-.8)))+(3*S(w-.5*k) if not c else 0)+pg*max(0,.6-k*.2); az=(9 if c else 6)*S(w-.42*k)*min(1,.3+k*.15); l=LG[k] if k<NG else (.110,.150)[k-NG]; d=A(S(rad(az)),Co(rad(az))*Co(rad(el)),Co(rad(az))*S(rad(el))); E.append(d); P.append(P[-1]+d*l)
        return P,E
    def base(d): x=un(A(1,0,0)-d*d[0]); return x,np.cross(d,x)     # y = para fora da curva
    SEG=[]
    for k in range(NG):
        r=RA[k]; r2=RA[min(k+1,NG-1)]; Q=[]
        for t,q in((-.10,.66),(.05,1.02),(.55,1.12),(.86,1.10),(1.0,.78)): Q+=[(Co(a)*r*q*1.08,S(a)*r*q,t*LG[k]) for a in(TAU*(j+.5)/8 for j in range(8))]
        F=[(i*8+j,i*8+(j+1)%8,(i+1)*8+(j+1)%8,(i+1)*8+j) for i in range(4) for j in range(8)]+[tuple(range(8))[::-1],tuple(range(32,40))]; C=['ferr2']*8+['ferr' if k%2==0 else 'ferr2']*8+['ferr']*8+['ferr2']*8+['ferr2','ferr2']; n=40
        Q+=[(-r*.30,-r*.95,LG[k]*.42),(r*.30,-r*.95,LG[k]*.42),(0,-r*.95,LG[k]*.86),(0,-r*1.85,LG[k]*1.02)]; F+=[(n,n+1,n+3),(n+1,n+2,n+3),(n+2,n,n+3)]; C+=['ferr2']*3; SEG.append((np.array(Q),F,C))
    Q=[]; r=.074
    for t,q in((-.06,.45),(.10,.90),(.36,1.12),(.66,.98),(.90,.55),(1.0,.36)): Q+=[(Co(a)*r*q,S(a)*r*q*1.06,t*.125) for a in(TAU*(j+.5)/8 for j in range(8))]
    F=[(i*8+j,i*8+(j+1)%8,(i+1)*8+(j+1)%8,(i+1)*8+j) for i in range(5) for j in range(8)]+[tuple(range(8))[::-1],tuple(range(40,48))]; SEG.append((np.array(Q),F,['ferr2']*8+['ferr']*16+['ponta']*16+['ferr2','ponta']))
    Q=[]; n=6
    for t,q,y in((0,.030,0),(.30,.026,-.010),(.60,.018,-.034),(.84,.010,-.066),(1.0,.0015,-.100)): Q+=[(Co(a)*q,y*-1+S(a)*q,t*.150) for a in(TAU*(j+.5)/n for j in range(n))]
    F=[(i*n+j,i*n+(j+1)%n,(i+1)*n+(j+1)%n,(i+1)*n+j) for i in range(4) for j in range(n)]; SEG.append((np.array(Q),F,['ponta']*24))
    def fn(B,f,mo):
        P,E=linha(B,f,mo); o=[]
        for k,(Q,_,_) in enumerate(SEG): d=E[k]; x,y=base(d); o.append(P[k]+x*Q[:,:1]+y*Q[:,1:2]+d*Q[:,2:3])
        return np.vstack(o)
    F=[];C=[];n=0
    for Q,f_,c in SEG: F+=[tuple(i+n for i in f) for f in f_]; C+=c; n+=len(Q)
    V=fn(None,0,None); f=F[8]; c0=V[:40].mean(0)
    if np.dot(np.cross(V[f[1]]-V[f[0]],V[f[2]]-V[f[0]]),V[list(f)].mean(0)-c0)<0: F=[x[::-1] for x in F]
    a,b=p.poe(V,F,C,{'garupa':1.},[1.05 if i%2 else .93 for i in range(len(F))]); p.vivos.append((a,b,fn))
# ---------------------------------------------------------------- asas
P3=lambda M,q:(M@np.r_[q,1])[:3]
def asas(p):
    for s in(-1,1):
        def raiz(B,s=s):
            q=A(s*(.105 if VOA else .150)*(1 if B else LARGO),-.215,(.690 if VOA else .665)+(0 if not HIP else .035)); return P3(B['peito'],q) if B else q
        if AVE:
            def par(f,mo,s=s):
                if VOA: return batida(f if mo else .85,1.03)
                w=TAU*f; q=dict(a1=-66,a2=-76,a3=-82,fe=1.,tw=7,sw=2,arc=-.02,bal=0,k=.86)
                if mo=='corre': q['a1']+=5*S(2*w); q['a2']+=4*S(2*w-.5); q['a3']+=4*S(2*w-1.); q['tw']+=3+3*S(2*w-1.)
                elif mo: q['a1']+=1.5*S(w); q['a2']+=1.5*S(w-.5)
                return q
            cor=dict(prim='asa',prim2='asa2',sec='asa',sec2='membr',cob='membr',cob2='membr2',med='asa',med2='membr',peq='pelo',baixo='membr',baixo2='claro',braco='pelo') if GRI else dict(prim='ponta',prim2='ponta2',sec='ponta',sec2='ponta2',cob='membr',cob2='membr',med='asa',med2='cara',peq='asa',baixo='membr',baixo2='crina2',braco='asa')
            if not VOA:
                C_=dict(prim=[['asa','asa','asa','asa2']],sec=[['asa','asa','asa2','membr']],cob=[['membr','membr','membr2']],med=[['asa']*3,['asa','asa','membr']],peq=[['pelo']*3,['claro']*3]) if GRI else dict(prim=[['ponta','ponta','ponta','ponta2'],['crina','crina','ponta','ponta2']],sec=[['asa','asa','cara','ponta'],['asa','asa','asa','ponta']],cob=[['membr','membr','cara']],med=[['asa']*3,['asa','asa','cara']],peq=[['asa']*3,['cara']*3])
                asa_fechada(p,s,C_,top=z_(.690) if not HIP else .735,alt=.245,y0=-.300,sobe=.035); continue
            asa_pena(p,s,raiz,par,cor,FE=dict(b1=66,b2=-64,b3=80),fechab=(97,90),raio=(.062,.054,.046,.034,.012))
        else:
            def quad(B,s=s): q=A(s*(.080 if VOA else .172)*(1 if B else LARGO),.250,.700 if VOA else .600); return P3(B['lombo'],q) if B else q
            def par(f,mo,s=s):
                if VOA: return batida(f if mo else .85,1.03)
                w=TAU*f; q=dict(a1=6,a2=-56,a3=-72,fe=1.,tw=5,sw=0,arc=-.05,bal=0,k=1.)
                if mo=='corre': q['a1']+=6*S(2*w); q['a2']+=5*S(2*w-.5); q['a3']+=4*S(2*w-1.); q['tw']+=3+3*S(2*w-1.)
                elif mo: q['a1']+=2*S(w); q['a2']+=1.5*S(w-.5)
                return q
            asa_couro(p,s,raiz,quad,par,dict(osso='asa',pele='membr',pele2='membr2',garra='chifre'),L=(.30,.46,.05) if VOA else (.26,.33,.04),FE=dict(b1=66,b2=-84,b3=60),FD=(64,77,90,103) if not VOA else (30,52,70,90))
DED=dict(f=((-.056,.052,-.20),(-.020,.074,-.05),(.020,.074,.05),(.056,.052,.20)),t=((-.052,.050,-.20),(-.018,.070,-.05),(.018,.070,.05),(.052,.050,.20)))
def monta(det=1.):
    G.CAU0=A(0,.425,z_(.610)); G.LC=.47 if GRI else .62
    p,nf=corpo(PecasQ,VOL,int(2900*det),ondedetalhe,'/home/claude/mont6/cache_'+CHAVE); cabeca(p)
    if AVE: garras(p)
    if not HIP:
        x=(DED,dict(f=.0255,t=.0240),(.042,.018))
        if GRI: G.XF0=G.XF; patas_t(p,*x)
        else: patas(p,*x,cl='claro',sola='garra')
    plumagem(p); arreio(p); rabo_(p); asas(p); p.fecha(); p.recorta(nf,camadas(p)); return p
def patas_t(p,ded,rd,cg):    # so as de tras
    q0=p.poe; so=[0]
    def poe(V,F,cl,W=None,tom=1.): return q0(V,F,cl,W,tom) if any(k.startswith('dedot') for k in W) else (0,0)
    p.poe=poe; patas(p,ded,rd,cg,cl='claro',sola='garra'); p.poe=q0
# ================================================================= MOVIMENTO
VEL=1.64; G.altura=altura
G.APOIO=dict(FE=(.165,.185),FD=(.285,.190),TE=(.655,.195),TD=(.755,.195)); G.CEN=(-.375,.135); G.PARA=dict(FE=-.026,FD=.030,TE=.045,TD=-.040); G.dob0=2; G.kjar=1.05; G.abref=-.012; G.rola=(.52,.52); G.sai=(40,46); G.voak=.030
_ar=[lambda q:[(0,q,.0,40,0),(.10,q+.125,.055,82,42),(.24,q+.165,.140,116,88),(.42,q-.010,.200,122,112),(.60,-.130,.215,84,84),(.77,-q-.215,.185,24,22),(.90,-q-.150,.090,-6,-10),(1,-q,0,0,0)],lambda q:[(0,q,.0,46,0),(.10,q+.215,.080,88,50),(.24,q+.370,.215,128,108),(.42,q+.225,.235,126,116),(.60,-.060,.170,72,72),(.77,-q-.150,.110,26,22),(.91,-q-.110,.035,-6,-8),(1,-q,0,0,0)]]
G.arv=[((.30,260,150),(-.45,40,60))]*2
if HIP:
    G.CEN=(-.365,.165); _ar[1]=lambda q:[(0,q,.0,42,0),(.10,q+.140,.080,86,0),(.24,q+.220,.200,112,0),(.42,q+.080,.240,112,0),(.60,-.090,.190,72,0),(.77,-q-.150,.120,26,0),(.90,-q-.115,.045,2,0),(1,-q,0,0,0)]
G.ar=tuple(_ar)
G.braco=lambda D,ld:[(0,2,13,-.020,-.020),(D*.5,2,0,0,.018),(D,8,-15,.016,.010),(D+.15*ld,52,-14,.016,-.002),(D+.38*ld,88,-4,.004,-.008),(D+.60*ld,72,10,-.012,-.008),(D+.80*ld,20,19,-.026,-.026)]
G.abret=lambda D,ld:[(0,.028),(D,.028),(D+.35*ld,.010),(D+.62*ld,.048),(D+.82*ld,.068)]
def tronco(f,mo):
    w=TAU*f; b=altura(f,mo); est=Co(w-TAU*.077); lea=MAN
    if mo=='para': return dict(pit=0,gar=0,anc=1.7,resp=1+.022*S(w),pesc=(1.1*S(w),.9*S(w-.5),-1.6*S(w-.6)),vira=0)
    if mo=='voa':   # sobe na descida da asa: peito puxa, garupa e cabeca chegam depois
        pit=-3.0+3.0*Co(w+.3); gar=5+5*S(w-1.); n1=12+3*S(w+2.6); n2=6+2.5*S(w+2.2); alvo=(9 if AVE else 6); return dict(pit=pit,gar=gar,resp=1.+.012*S(w),pesc=(n1,n2,alvo+pit-n1-n2),vira=0)
    pit=5.0*Co(w+.50); gar=-9+22*est; n1=pit*1.55+(9 if AVE else 6)+2*est+(b-.01)*115; n2=pit*.10+4+2*est; alvo=(4 if AVE else 2)-2*est; return dict(pit=pit,gar=gar,resp=1+.012*est,pesc=(n1,n2,alvo+pit-n1-n2),rol=1.2*S(w))
G.tronco=tronco
G.ORE=(lambda s:h3(s*.056,-.026,.066)) if AVE else (lambda s:h3(s*.088,-.030,.080))
G.orelha=lambda f,c,s:rx((-8 if VOA or c else 0)+4*S(TAU*f*(2 if c else 1)+s*.4))@ry(s*(3*S(TAU*f)))
# patas recolhidas no voo: (tipo, y, z, palma, dedo, 0) do ponto do pe
if AVE: G.voaF=lambda f,s:('ar',-.395+.012*S(TAU*f-1.2+s*.2),.315+(.04 if HIP else 0)+.018*S(TAU*f-1.4),78+6*S(TAU*f-1.6),112+8*S(TAU*f-1.8),0.)
else: G.voaF=lambda f,s:('ar',-.392+.014*S(TAU*f-1.2+s*.3),.262+.018*S(TAU*f-1.4),62+6*S(TAU*f-1.6),84+8*S(TAU*f-1.8),0.)
G.voaB=lambda f,s:(84+5*S(TAU*f-1.2),4,-.004,-.006)
G.voaT=lambda f,s:('ar',(.560 if not HIP else .520)+s*.020+.016*S(TAU*f-1.3),(.300 if not HIP else .345)-s*.012+.022*S(TAU*f-1.6),(118 if not HIP else 104)+7*S(TAU*f-1.8),(136 if not HIP else 104)+9*S(TAU*f-2.),0.)
def rabo(t,w,c,pg):
    if VOA: return .4*pg*(1-sm(t*2))+4-10*t-13*S(w-1.3-1.8*t)*(.3+.7*t),11*S(w-.6-2.*t)*t
    at=w-TAU*.077-2.6*t
    if c: return .5*pg*(1-sm(t*2))-6+10*t*(1-t)*2-17*Co(at-.5)*(.25+.75*t),14*S(w-2.4*t+.6)*t
    return -58-18*sm(t*2.2)+96*sm((t-.46)/.55)+10*S(w-1.)*sm((t-.6)/.4),8+16*S(w-1.4*t)*sm((t-.35)/.6)
G.rabo=rabo; pronto()
LISTA=[((i+.5)/6,'voa') for i in range(6)] if VOA else [((i+.25)/6,'corre') for i in range(6)]+[(0.,'para')]
def lista(n=6): return LISTA
K0=1.2
if VOA: VISTAS=[(.80,'voa',90,8,3.3,(0,0,.85)),(.75,'voa',0,10,4.2,(0,0,.85)),(.75,'voa',45,40,4.2,(0,0,.75)),(.2,'voa',0,10,4.2,(0,0,.85)),(.75,'voa',180,40,4.2,(0,0,.75)),(.42,'voa',45,40,4.2,(0,0,.75))]; VTAM=(700,560,3); ANIM=[(f,'voa',25,14,4.2,(0,0,.85)) for f,_ in LISTA]+[(f,'voa',90,40,4.2,(0,0,.75)) for f,_ in LISTA]; ATAM=(480,400,6)
else: VISTAS=[(0,'para',g,e,l,al) for g,e,l,al in((90,4,2.7,(.02,0,.70)),(0,4,2.2,(0,0,.76)),(48,12,2.5,(0,0,.70)),(180,10,2.2,(0,0,.72)),(222,18,2.6,(0,0,.70)),(48,40,2.6,(0,0,.60)))]; VTAM=(700,560,3); ANIM=[(f,'corre',90,3,3.0,(-.05,0,.70)) for f,m in LISTA[:6]]; ATAM=(640,440,3)
CABV=[(0,'para' if not VOA else 'voa',g,e,1.05,None) for g,e in((90,4),(0,8),(42,18))]
def _alvo(g,k=1.2): a=rad(g); y=(K.HC[0]-.03)*k; return (-y*S(a)*1.,y*Co(a),(K.HC[1]+.03)*k)
CABV=[(f,m,g,e,l,_alvo(g)) for f,m,g,e,l,_ in CABV]
FOTO=(240,.6) if VOA else (150,.5)
def ponta(p,L):
    """vertices da ponta (nao pode deslizar) e do pe todo (nao pode furar)"""
    n='f' if L[0]=='F' else 't'; ix=lambda k:p.ossos.index(k+n+L[1]); a=p.M[:p.nb,ix('dedo')]>.99
    if HIP and n=='t': i=np.where(a&(p.V[:p.nb,2]<.003))[0]; i=i[p.V[i,1]<p.V[i,1].min()+.012]; return i,a
    return a,a|(p.M[:p.nb,ix('pata')]>.5)
def junta(inf,L):
    P=inf['p']; c=lambda a,b,d:(b[0]-a[0])*(d[1]-b[1])-(b[1]-a[1])*(d[0]-b[0]); s=1 if L[0]=='T' else -1; return -s*c(*P[:3])*JS[L[0]][0],-s*c(*P[1:4])*JS[L[0]][1]
_c=lambda a,b,d:(b[0]-a[0])*(d[1]-b[1])-(b[1]-a[1])*(d[0]-b[0])
JS={q:(np.sign(-(1 if q=='T' else -1)*_c(J[a[0]],J[a[1]],J[a[2]])),np.sign(-(1 if q=='T' else -1)*_c(J[a[1]],J[a[2]],J[a[3]]))) for q,J,a in(('F',FR,('omb','cot','joe','bol')),('T',TR,('qua','sol','jar','bol')))}
JS['F']=(JS['F'][0],-JS['F'][1])      # punho: dobra levando o pe para tras
