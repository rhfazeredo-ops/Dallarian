"""CERVOS: nobres (musgo, aurora, brasa, lua) e druidas (crepusculo, selvagem). CER=<chave> (padrao cervo_aurora). Mesma interface do cavalo6.py; base em bicho6.py.
Casco fendido: a ponta das unhas e o pivo, quartela e boleto acompanham (como no cavalo)."""
import os
from bicho6 import *
CHAVE=os.environ.get('CER','cervo_aurora'); MAGO=CHAVE in('cervo_crepusculo','cervo_selvagem'); VERDE=CHAVE=='cervo_selvagem'; LUA=CHAVE=='cervo_lua'
TAB=dict(
 cervo_musgo=dict(pelo=(190,116,62),claro=(248,224,178),crina=(240,212,164),pata=(158,92,52),casco=(70,62,72),chifre=(226,194,144),brilho=(60,210,80),manta=(64,116,58),gema=(60,210,80)),
 cervo_aurora=dict(pelo=(220,94,56),claro=(252,222,196),crina=(246,206,176),pata=(178,70,46),casco=(70,62,72),chifre=(232,196,148),brilho=(250,150,186),manta=(134,34,60),gema=(250,150,190)),
 cervo_brasa=dict(pelo=(78,76,90),claro=(120,118,134),crina=(94,92,108),pata=(60,58,72),casco=(56,52,64),chifre=(222,190,144),brilho=(255,120,24),manta=(74,82,108),metal=PRATA,gema=(255,120,24)),
 cervo_lua=dict(pelo=(236,236,246),claro=(252,252,255),crina=(218,222,240),pata=(206,210,230),casco=(74,72,90),chifre=(222,222,236),brilho=(70,170,250),manta=(40,56,146),metal=PRATA,gema=(70,170,250)),
 cervo_crepusculo=dict(pelo=(204,188,240),claro=(232,222,252),crina=(40,82,150),folha=(28,54,112),pata=(134,54,214),casco=(82,40,126),chifre=(58,52,92),brilho=(60,200,255),manta=(74,34,130),metal=(140,124,146),couro=(120,70,52),flor=(190,150,250),papel=PERG,olho=(255,206,50),fogo=(190,40,255)),
 cervo_selvagem=dict(pelo=(110,146,104),claro=(200,214,170),crina=(110,190,50),folha=(46,122,46),pata=(128,206,46),casco=(74,64,62),chifre=(66,96,54),brilho=(180,255,60),manta=(36,92,58),metal=OURO,couro=(120,70,52),flor=(252,248,230),papel=PERG,olho=(255,220,60),fogo=(255,206,40)))
def cores(ch=CHAVE):
    v=TAB[ch]; p,cl=v['pelo'],v['claro']; me=v.get('metal',OURO); esc_=sum(p)<330; cl_=sum(p)>640
    C=dict(pelo=p,pelo2=esc(p,.80) if not cl_ else mis(esc(p,.84),(120,130,200),.12),claro=cl,meio=mis(p,cl,.5),crina=v['crina'],crina2=esc(v['crina'],.82) if ch!='cervo_brasa' else esc(v['crina'],1.24),pata=v['pata'],casco=v['casco'],chifre=v['chifre'],chifre2=esc(v['chifre'],.74) if sum(v['chifre'])>300 else esc(v['chifre'],1.45),brilho=v['brilho'],focinho=(62,48,56) if not VERDE else (54,62,52),olho=v.get('olho',(30,20,26)),brilho_olho=(255,252,240),orelha=mis(cl,(196,120,116),.42),sela=COURO,sela2=esc(COURO,.72),couro=v.get('couro',(92,56,42)),manta=v['manta'],metal=me)
    if ch in('cervo_crepusculo','cervo_selvagem'): C|=dict(folha=v['folha'],flor=v['flor'],papel=v['papel'],fogo=v['fogo'],risco=(34,28,44)); C.pop('meio'); C['sela']=v['manta'] if ch=='cervo_crepusculo' else COURO; C['sela2']=esc(C['sela'],.72)
    else: C|=dict(barra=me if ch!='cervo_lua' else (104,122,178),gema=v['gema'])
    return C
CORES=cores(); SELA=.839 if not MAGO else .858; YS=-.03; LARGO=1.22 if not MAGO else 1.24; G.SELA,G.YS,G.LARGO=SELA,YS,LARGO; Zm=SELA-.839
z_=lambda z:z+Zm*sm((z-.30)/.25)      # o druida e um dedo mais alto de perna
# ---------------------------------------------------------------- juntas em descanso (y,z)
FR=G.FR=dict(esc=(-.205,.815),omb=(-.338,.655),cot=(-.232,.545),joe=(-.252,.300),bol=(-.247,.106),cor=(-.284,.042)); XF=G.XF=.088
TR=G.TR=dict(qua=(.275,.715),sol=(.205,.550),jar=(.388,.362),bol=(.364,.110),cor=(.324,.042)); XT=G.XT=.094
for J in(FR,TR):
    for k in J: J[k]=(J[k][0],float(z_(J[k][1])))
CASCO=.060; PONTA_F=(FR['cor'][0]-CASCO,0.); PONTA_T=(TR['cor'][0]-CASCO,0.)
K=G.K=Cab((-.560,z_(1.150)),27.,1.23 if not MAGO else 1.27); h3,FW,UP=K.h3,K.FW,K.UP
PESC=G.PESC=[(-.215,.735,.118,.155,.104),(-.325,.822,.104,.128,.086),(-.412,.920,.088,.098,.068),(-.462,1.020,.072,.076,.057),(-.508,1.112,.055,.060,.052)]
PESC=G.PESC=[(a,z_(b),*[q*(1.08 if MAGO else 1.) for q in r]) for a,b,*r in PESC]; G.LOM=((.105,.735),(.205,.735))
CAB=[
 K.loft([(-.104,.004,.036,.050,.046),(-.058,.008,.064,.066,.066),(-.004,.006,.066,.074,.070),(.048,-.004,.052,.076,.060),(.104,-.018,.038,.060,.044),(.160,-.028,.030,.043,.034),(.206,-.034,.029,.036,.033),(.240,-.040,.020,.026,.026)],k=.014,pot=2.5,cap=.5),
 K.loft([(.030,.044,.010,.02,.024),(.100,.017,.011,.02,.020),(.190,-.006,.008,.014,.018)],k=.010,pot=2.8,cap=.4),   # cana do nariz
 K.elip(.052,.036,.030,(.030,.030,.013),giro=-20,k=.012),    # arco do olho
 K.elip(.050,.030,-.034,(.026,.060,.024),giro=-12,k=.012),   # maca do rosto
 K.elip(.044,-.020,-.050,(.030,.050,.044),k=.014),           # ganacha
 K.elip(.062,.052,.004,(.016,.024,.017),tira=1,k=.012),      # orbita
 K.elip(.050,.100,-.030,(.014,.040,.010),tira=1,giro=-10,k=.012),    # vao da face
 K.elip(.024,.222,-.030,(.014,.018,.018),k=.008)]            # aba da narina
fl=1.23 if not MAGO else 1.32
Z=lambda E:[(e[0],float(z_(e[1])))+tuple(e[2:]) for e in E]
VOL=[
 # tronco: nadegas, garupa redonda, ventre recolhido, peito fundo
 Loft(Z([(.432,.730,.030,.060,.048),(.388,.730,.088,.092,.090),(.300,.722,.118,.118,.126),(.195,.712,.106,.112,.130),(.080,.704,.094,.140,.132),(-.040,.696,.096,.174,.140),(-.150,.692,.124,.196,.136),(-.240,.694,.158,.184,.116),(-.325,.696,.134,.152,.100),(-.392,.690,.070,.098,.074)]),['garupa',(2.6,1.,'lombo'),(3.9,1.,'peito')],k=.03,pot=2.15,cap=.5),
 Loft(PESC,['peito',(.75,1.1,'pesc1'),(2.1,1.1,'pesc2'),(3.5,.7,'cabeca')],k=.035,pot=2.1,cap=.6),
 *CAB,
 Loft(Z([(-.02,.745,.050,.06,.05),(-.150,.782,.066,.06,.038),(-.235,.796,.070,.06,.032),(-.310,.800,.058,.06,.036)]),['peito'],k=.05,pot=2),          # cernelha
 Loft(Z([(-.190,.806,.040,.050,.024,.072),(-.262,.736,.056,.064,.036,.090),(-.332,.660,.046,.054,.042,.090)]),['escap#'],k=.014,pot=2.2),        # espadua
 Elip((.096,-.226,z_(.620)),(.044,.070,.082),{'umero#':.62,'peito':.38},giro=30,k=.014),
 Elip((.044,-.372,z_(.640)),(.044,.042,.074),{'peito':.75,'umero#':.25},giro=-12,k=.018),
 Elip((0,-.430,z_(.625)),(.010,.030,.08),tira=1,k=.03),
 Loft(Z([(-.300,.645,.046,.068,.041,.086),(-.248,.548,.052,.060,.044,XF),(-.250,.475,.046,.046,.040,XF),(-.253,.380,.031,.033,.031,XF),(-.252,.304,.034,.029,.032,XF),(-.249,.258,.024,.027,.0245,XF),(-.248,.182,.022,.027,.022,XF),(-.247,.108,.028,.032,.028,XF),(-.267,.070,.024,.025,.025,XF),(-.284,.040,.030,.030,.032,XF)]),['umero#',(.75,1.,'antebr#'),(4.05,.75,'canela#'),(7.05,.7,'quart#')],k=.025,pot=2.4,cap=.4),
 Elip((.076,.268,z_(.752)),(.078,.136,.088),{'garupa':.75,'coxa#':.25},giro=-14,k=.018),                                       # gluteo
 Loft(Z([(.292,.742,.092,.092,.048,.088),(.258,.642,.096,.096,.055,.100),(.226,.555,.062,.100,.053,.100),(.272,.472,.047,.062,.044,.097),(.336,.405,.032,.038,.032,XT),(.383,.356,.033,.040,.032,XT),(.382,.272,.026,.030,.025,XT),(.372,.178,.0235,.029,.0235,XT),(.364,.111,.029,.034,.029,XT),(.343,.071,.025,.026,.026,XT),(.324,.040,.031,.031,.033,XT)]),['garupa',(.75,1.3,'coxa#'),(2.35,1.,'gaskin#'),(5.,.8,'metat#'),(8.05,.7,'quartt#')],k=.03,pot=2.3,cap=.45),
 Elip((.090,.350,z_(.640)),(.046,.060,.112),{'coxa#':.65,'garupa':.35},giro=14,k=.016),
 Elip((XT,.414,z_(.384)),(.013,.020,.030),{'metat#':1.},giro=-20,k=.018),               # ponta do jarrete
 Elip((XT,.352,z_(.430)),(.046,.015,.050),tira=1,giro=40,k=.02),                        # vao do tendao
 Elip((.140,.140,z_(.700)),(.024,.050,.080),tira=1,giro=20,k=.05),                      # flanco
 Elip((.122,-.165,z_(.750)),(.010,.016,.10),tira=1,giro=28,k=.03)]                      # atras da espadua
for v in VOL:
    if isinstance(v,Loft):
        if 'antebr#' in str(v.ossos): engorda(v,.6,fl*1.08,fl*1.04)
        elif 'gaskin#' in str(v.ossos): engorda(v,1.6,fl*1.08,fl*1.04)
YC,ZC=K.HC
def ondedetalhe(P):
    if P is None: return 0
    cab=sm((YC+.10-P[:,1])/.06)*sm((P[:,2]-(ZC-.22))/.05); pe_=sm((.42-P[:,2])/.10); return np.maximum(cab*.97,pe_*.42)
# ---------------------------------------------------------------- cores cortadas na malha
def camadas(p):
    ax=lambda P:np.abs(P[:,0]); pc=VOL[1]; cb=K.abx; Y=lambda P:P[:,1]; H=lambda P:P[:,2]-Zm*sm((P[:,2]-.30)/.25)
    def bola(P,x,a,b,r,e=(1,1,1)): A_,B_,X=cb(P); return r-np.sqrt(((X-x)/e[0])**2+((A_-a)/e[1])**2+((B_-b)/e[2])**2)
    def ventre(P,q=0.): zb=np.interp(Y(P),[-.43,-.36,-.16,.10,.22,.33,.45],[.62,.58,.545,.600,.640,.65,.65])+q; v=zb-H(P); v=np.where(Y(P)>.20,np.minimum(v,.050+q-ax(P)),v); v=np.where(Y(P)<-.175,np.minimum(v,.066+q-ax(P)),v); return np.where(H(P)<.47,-1,v)
    def perna(P): x=np.where(Y(P)<0,XF,XT); return np.where((H(P)<.64)&(H(P)>.41),(x-.014)-ax(P)-.45*np.maximum(0,H(P)-.46)-.9*np.maximum(0,.47-H(P)),-1)
    def anca(P): return np.where((Y(P)>.30)&(H(P)>.52),.078-np.sqrt((ax(P)*.92)**2+(np.maximum(0,.700-H(P))*.42)**2+(np.maximum(0,H(P)-.700)*1.05)**2)+.45*np.minimum(0,Y(P)-.395),-1)
    def garganta(P):
        I,h=pc.acha(P); t=pc.T[I]+h/4; L=pc.S[I]; v=((P[:,1:]-L[:,:2])*pc.N[I]).sum(1); r=np.where(t<.4,-1,np.where(Y(P)<-.28,-v/L[:,3]*.08-.022,-1)); A_,B_,X=cb(P); return np.where((A_>.02)|((A_>-.13)&(B_>-.045)),-1,r)
    def cara(P):   # queixo, garganta da cabeca, anel do olho e anel atras do nariz
        A_,B_,X=cb(P); m=np.max([np.where((A_>-.04)&(A_<.30),-.052-B_-.10*A_,-1),bola(P,.060,.050,-.004,.027,(.9,1.25,.8)),np.where(np.abs(A_-.176)<.05,.018-np.abs(A_-.176+.25*(B_+.03)),-1)],0); return np.where((A_<-.06)|(P[:,2]<ZC-.32),-1,m)
    def focinho(P): A_,B_,X=cb(P); return np.where(P[:,2]>.80,A_-.196+.18*np.abs(B_+.030),-1)
    def dorso(P):
        q=np.interp(Y(P),[-.60,-.45,-.30,-.05,.15,.30,.42],[.026,.030,.036,.030,.032,.036,.026]); top=np.where((H(P)>.70)&(cb(P)[0]<-.06),q-ax(P),-1); return top
    def testa(P): A_,B_,X=cb(P); return np.where((B_>.0)&(A_>-.12),np.interp(A_,[-.10,.0,.05,.10,.17,.20],[.052,.044,.026,.014,.015,.0])-X,-1)
    def bota(P): J=np.where(Y(P)<0,.290,.330)-(.105 if MAGO else 0); return J-.55*np.abs(P[:,1]-np.where(Y(P)<0,-.250,.375))-P[:,2]
    pin=[]; g=np.random.default_rng(4)
    for s in(-1,1):
        for y,zz,r in((.150,.735,.0135),(.205,.768,.0125),(.205,.690,.0135),(.255,.728,.0150),(.262,.655,.0135),(.300,.690,.0125),(.305,.765,.0130),(.345,.728,.0125),(.350,.640,.0110),(.235,.600,.0110),(.130,.672,.0110),(.355,.795,.0100),(.255,.800,.0110)): pin.append((lado(p,y,float(z_(zz)),s),r))
    PN=np.array([q for q,_ in pin]); PR=np.array([r for _,r in pin])
    def pintas(P): o=np.full(len(P),-1.); m=(Y(P)>.10)&(P[:,2]>.55); d=np.linalg.norm((P[m][:,None]-PN[None])*A(.7,.82,1.),axis=2); o[m]=(PR[None]-d).max(1); return o
    lac=[];
    for s in(-1,1): q=np.array([noface(p,(0,.02,-.02),(x*s,a,b))[0] for x,a,b in((.062,.050,.002),(.054,.076,-.012),(.046,.100,-.022))]); lac.append((q,A(.0085,.0060,.0)*K.HK))
    sola=('casco',lambda P:.030-P[:,2],None)
    L=[('pelo2',lambda P:np.maximum(dorso(P),testa(P)),None),('pata',bota,None)]
    if not MAGO: L+=[('meio',lambda P:np.maximum(ventre(P,.022),pintas(P)*0-1),None),('claro',lambda P:np.max([ventre(P),perna(P),anca(P),garganta(P),cara(P)],0),None),('crina',pintas,('pelo','pelo2')),('focinho',lambda P:np.maximum(focinho(P),risca(P,lac)),None),sola]; return L
    # druida: runas acesas na anca e na espadua
    R=[]; c_=lambda y,z,s:lado(p,y,float(z_(z)),s)
    for s in(-1,1):
        a=np.linspace(0,TAU*1.35,26); r=.012+.050*(a/a[-1]); R.append((np.array([c_(.285+S(q+.6)*k,.715+Co(q+.6)*k,s) for q,k in zip(a,r)]),.0082*np.interp(np.linspace(0,1,26),(0,.15,.7,1),(.55,1.,1.,.3))))
        for Q,w in((((.225,.690),(.205,.650),(.225,.605),(.262,.600)),.0080),(((.340,.660),(.350,.610),(.325,.565)),.0080),(((.170,.755),(.195,.725),(.192,.690)),.0070)): q=curva(np.array(Q,float),5)[0]; R.append((np.array([c_(y,z,s) for y,z in q]),w*np.interp(np.linspace(0,1,len(q)),(0,.3,.7,1),(.4,1,1,.15))))
    return L+[('claro',lambda P:np.max([ventre(P),anca(P)*0-1 if VERDE else anca(P),garganta(P),cara(P)],0),None),('brilho',lambda P:risca(P,R),None),('focinho',lambda P:np.maximum(focinho(P),risca(P,lac)),None),sola]
# ---------------------------------------------------------------- cabeca
def cabeca(p):
    for s in(-1,1):
        # olho grande e escuro do lado da cabeca, com palpebra e dois pontos de luz
        o,_=noface(p,(0,.020,.0),(s*.062,.040,.010)); n=un(A(s*.90,0,0)+FW*.34+UP*.16); u=un(FW-n*(FW@n)); w=np.cross(n,u); w*=np.sign(w@UP); u=un(u*.97-w*.22); w=np.cross(n,u); w*=np.sign(w@UP); k=K.HK*(1.22 if not MAGO else 1.30); o=o+n*.001
        pt=((-.021,.002),(-.012,.0125),(.004,.0145),(.017,.006),(.023,-.005),(.007,-.0105),(-.012,-.009)); M_=lambda q,h:[o+(u*a+w*b)*q*k+n*h for a,b in pt]; aro='focinho' if not MAGO else 'risco'
        V,F=grade([M_(1.42,-.010),M_(1.26,.007),M_(.98,.011),M_(.55,.0145)],1); F.append(tuple(range(21,28))); p.poe(V,vira(V,F,o-n*.03),[aro]*14+['olho']*8,K1)
        if MAGO: V=[o+(u*(a+.001)+w*b)*k+n*.0155 for a,b in((-.0062,.0),(-.003,.0085),(.0045,.0085),(.0075,.0),(.004,-.007),(-.003,-.007))]; p.poe(V,vira(V,[tuple(range(6))],o),'risco',K1)
        for a,b,r in((-.004,.0065,.0046),(.0085,-.0035,.0026)): V,F=caixa6(o+(u*a+w*b)*k+n*.0150,u*r*k,w*r*k,n*.0016); p.poe(V,F,'brilho_olho',K1)
        V=[o+(u*a+w*b)*k+n*h for a,b,h in((-.032,.006,.001),(-.015,.0165,.013),(.005,.0190,.014),(.022,.0095,.011),(.031,-.004,.002),(-.034,.016,-.008),(-.014,.028,.002),(.007,.029,.003),(.026,.018,.000),(.036,.004,-.008))]; F=[(i,i+1,i+6,i+5) for i in range(4)]; p.poe(V,vira(V,F,o-n*.05-w*.03),'pelo',K1,1.05)
        # orelha comprida em folha, aberta para o lado e um pouco para tras
        An=[(-.10,.024,.022,'pelo','pelo'),(.10,.034,.026,'pelo','pelo'),(.36,.047,.024,'pelo','pelo2'),(.62,.042,.018,'pelo','pelo2'),(.84,.024,.010,'pelo2','pelo2'),(1.,.004,.003,'pelo2','pelo2')]
        orelha(p,s,h3(s*.054,-.052,.046),A(s*.90,0,0)+UP*.40-FW*.34,FW*.80+A(s*.30,0,0)-UP*.12,.205*K.HK,An,(-.40,.05,.45),ct='claro',encurva=lambda h,s=s:A(0,0,-.030*h*h),larg=1.08)
        # narina e boca
        o,n=noface(p,(0,.10,-.03),(s*.060,.226,-.024),.0022); u=un(UP*.8-FW*.3-n*((UP*.8-FW*.3)@n)); w=np.cross(n,u); V=[o+(u*a+w*b*s)*K.HK for a,b in((-.010,.000),(-.003,.0055),(.009,.004),(.011,-.002),(.0,-.005))]; p.poe(V,vira(V,[tuple(range(5))],o-n*.05),'casco' if not MAGO else 'risco',K1)
        linha(p,((s*.004,.262,-.056),(s*.022,.244,-.060),(s*.040,.200,-.060),(s*.050,.150,-.058),(s*.060,.105,-.050)),h=.0036,cl='focinho' if not MAGO else 'risco')
    (galhada if not MAGO else galhada_mago)(p)
def galhada(p):
    """haste que abre para tras e volta para a frente em lira; estogos da frente, do meio e coroa. A ponta de cada um e cristal"""
    kz=1.
    for s in(-1,1):
        B0=h3(s*.036,-.036,.050); q=lambda x,y,z:B0+A(s*x*.96,y,z*.90)
        L=curva(np.array([q(0,0,0),q(.036,.030,.068),q(.110,.066,.150),(q(.190,.062,.245)),q(.236,.008,.335),q(.236,-.058,.405)]),3)[0]; t=np.linspace(0,1,len(L)); r=np.interp(t,(0,.08,.4,.8,1),(.037,.030,.028,.023,.018))
        V,F=tubo([B0-A(s*.004,.0,.020),B0+A(s*.004,.002,.006),B0+A(s*.012,.008,.022)],[.034,.043,.030],7); p.poe(V,F,'chifre2',K1)    # roseta
        galho(p,L,r*np.where(np.arange(len(L))%3==0,1.10,.98),r*.92,['chifre2' if i<2 else 'chifre' for i in range(len(L)-1)],K1); P=lambda u:np.array([np.interp(u,t,L[:,i]) for i in range(3)])
        for u,c1,c2,r0 in((.055,(.022,-.090,-.004),(.036,-.150,.082),.0215),(.20,(.040,-.075,.010),(.066,-.128,.090),.0200),(.47,(.062,-.066,.020),(.092,-.108,.118),.0200),(.70,(.062,.050,.040),(.080,.062,.140),.0190),(.88,(.050,-.020,.060),(.076,-.020,.150),.0180),(1.,(-.020,-.030,.060),(-.048,-.022,.150),.0175),(.985,(.010,-.050,.036),(.020,-.110,.092),.0165)):
            o=P(u); a=o+A(s*c1[0],c1[1],c1[2]); b=o+A(s*c2[0],c2[1],c2[2]); Q=bez(o,a,b,7); W=np.array([1.05,1.,.92,.84,.98,.58,.08])*r0; galho(p,Q,W,W*.92,['chifre']*3+['brilho']*3,K1)
def galhada_mago(p):
    """laminas largas e afiadas viradas para tras, com veios acesos; fogo (crepusculo) ou folhas (selvagem) nas pontas"""
    for s in(-1,1):
        B0=h3(s*.036,-.034,.050); q=lambda x,y,z:B0+A(s*x*.96,y,z*.86); pl=(0,1,0)
        V,F=tubo([B0-A(s*.004,.0,.022),B0+A(s*.004,.002,.006),B0+A(s*.014,.008,.024)],[.038,.050,.036],7); p.poe(V,F,'chifre2',K1)
        L=curva(np.array([q(0,0,0),q(.045,.030,.070),q(.115,.062,.150),q(.185,.060,.245),q(.222,.015,.345),q(.215,-.045,.455)]),3)[0]; t=np.linspace(0,1,len(L)); w=np.interp(t,(0,.1,.35,.62,.85,1),(.038,.036,.052,.054,.034,.003)); e=np.interp(t,(0,.2,.7,1),(.034,.024,.019,.003)); galho(p,L,w,e,['chifre2' if i<1 else 'chifre' for i in range(len(L)-1)],K1,plano=pl)
        P=lambda u:np.array([np.interp(u,t,L[:,i]) for i in range(3)]); PT=[(1.,(0,-.02,.1))]
        for u,c1,c2,w0 in((.04,(.018,-.095,.000),(.026,-.155,.110),.030),(.24,(.040,-.080,.030),(.062,-.120,.140),.032),(.40,(.052,.070,.030),(.080,.090,.165),.040),(.60,(.056,.075,.050),(.074,.078,.190),.038),(.62,(.050,-.050,.050),(.075,-.105,.155),.034)):
            o=P(u); a=o+A(s*c1[0],c1[1],c1[2]); b=o+A(s*c2[0],c2[1],c2[2]); Q=bez(o,a,b,6); galho(p,Q,np.array([.95,1.06,1.,.78,.48,.04])*w0,np.array([.95,.85,.75,.6,.4,.05])*w0*.62,'chifre',K1,plano=pl); PT.append((Q[-1],Q[-1]-Q[-2]))
            Qv=Q[1:5]+A(s*w0*.44,0,0); galho(p,Qv,np.array([.2,.42,.34,.08])*w0,.010,'brilho',K1,plano=pl,n=4)
        Qv=L[3:15]+np.c_[s*np.interp(t[3:15],(0,.2,.7,1),(.034,.024,.019,.003))*.62,np.zeros(12),np.zeros(12)]; galho(p,Qv,np.interp(np.linspace(0,1,12),(0,.2,.7,1),(.004,.015,.014,.003)),.010,'brilho',K1,plano=pl,n=4)
        PT[0]=(L[-1],L[-1]-L[-3])
        if not VERDE:     # linguas de fogo nas pontas
            for o,d in PT:
                d=un(d);
                for j,(k,ab,cl) in enumerate(((1.,0,'fogo'),(.70,.5,'fogo'),(.62,-.5,'brilho'))): b=o-d*.040; x=un(np.cross(d,(1,0,0))); h=.105*k; m=b+d*h*.5+x*ab*.05; galho(p,bez(b,m,b+d*h+x*(ab*.012+.012),5),np.array([.010,.019,.017,.010,.002])*(k**.5),np.array([.010,.015,.013,.008,.002])*(k**.5),cl,K1,plano=x,n=5)
        else:             # brotos e folhas novas
            for i,(o,d) in enumerate(PT):
                d=un(d); joia(p,o-d*.012,d,.013,K1,1.2,'fogo','chifre2',5)
                for j,a in enumerate((-1,1)): x=un(np.cross(d,(1,0,0))); folha(p,o-d*(.045+.022*j),d*.5+x*a*.9+A(s*.25,0,0),A(s*1.,0,.2),.085,.028,('crina','folha')[(i+j)%2],K1)
            for u,a in((.18,1),(.33,-1),(.52,1),(.72,-1),(.84,1)): folha(p,P(u)+A(s*.012,a*.035,0),A(s*.35,a*.9,.35),A(s,0,.3),.095,.032,'crina' if a>0 else 'folha',K1)
def cascos(p):
    """casco fendido: duas unhas em cunha, coroa, unhas de tras; franja do boleto"""
    for s in(-1,1):
        L='E' if s>0 else 'D'
        for J,X,os_,cn,qn in((FR,XF,'cascof','canela','quart'),(TR,XT,'cascot','metat','quartt')):
            y0=J['cor'][0]; fk=1.08 if MAGO else 1.
            for u in(-1,1):
                R=[]      # aneis: sola, meia parede, coroa
                for z,fr,ba,wi,wo in((.0,-CASCO,.034,.0030,.036),(.012,-CASCO*.93,.035,.0030,.037),(.040,-.034,.031,.0020,.033),(.054,-.022,.026,.001,.028)):
                    R.append([(s*X+u*q[0]*fk,y0+q[1],z) for q in((wi,fr),(wi+(wo-wi)*.45,fr*.86),(wo,fr*.30),(wo*.97,ba*.45),(wo*.55,ba),(wi,ba*.8))])
                V,F=grade(R,1); F+=[tuple(range(6)),tuple(range(18,24))]; F=vira(V,F,np.array(R).mean((0,1))); p.poe(V,F,['casco']*12+['pata']*6+['casco','pata'],{os_+L:1.},[.88]*6+[1.02]*6+[1.]*6+[.8,1.])
                b=A(s*X+u*.017,J['bol'][0]+.026,J['bol'][1]-.006); V,F=tubo([b,b+A(u*.004,.013,-.016),b+A(u*.004,.012,-.034)],[.011,.010,.003],5); p.poe(V,F,'casco',{cn+L:.5,qn+L:.5})
            by,bz=J['bol']; n=8 if MAGO else 7
            for i in range(n):
                a=TAU*(i+.5)/n; d=A(S(a),Co(a),0); t=A(Co(a),-S(a),0); r=.027*fk; l=(.078+.018*Co(a))*(1.25 if MAGO else 1); b=A(s*X,by+.002,bz+.050)+d*r*.8; P=np.array([b,b+d*.016-A(0,0,l*.40),b+d*(.026 if MAGO else .018)-A(0,0,l*.78),b+d*(.030 if MAGO else .016)-A(0,0,l)]); Kk,F=mecha(.018*fk*(1.2 if MAGO else 1),.008,4,(.8,1.,.75,.06),0); V=veste(Kk,P,np.tile(t,(4,1)),np.tile(d,(4,1))); f=F[5]
                if np.dot(np.cross(V[f[1]]-V[f[0]],V[f[2]]-V[f[0]]),d)<0: F=[x[::-1] for x in F]
                p.poe(V,F,('claro' if not MAGO else ('pata','crina')[i%2] if VERDE else ('pata','brilho')[int(i%4==3)]),{cn+L:.55,qn+L:.45},.93 if i%2 else 1.04)
# ---------------------------------------------------------------- colar de pelo / juba de folhas
def pelagem(p):
    g=np.random.default_rng(7); R=[]; N=VOL[1]
    if not MAGO: LIN=((.05,150,15,.200,.046,.044),(.66,156,15,.215,.045,.052),(1.28,160,14,.205,.041,.052),(1.90,165,13,.185,.037,.046),(2.50,165,12,.155,.033,.040),(3.05,158,11,.120,.028,.030))
    else: LIN=((.0,150,13,.150,.060,.036),(.45,156,14,.150,.060,.044),(.92,160,14,.145,.057,.048),(1.40,165,13,.140,.054,.048),(1.88,165,12,.132,.050,.046),(2.36,165,11,.122,.045,.042),(2.85,160,10,.108,.040,.034))
    for c,(t,am,m,l,w,so) in enumerate(LIN):
        for i in range(m):
            a=-am+2*am*(i+.5*(c%2)*0)/(m-1)+(g.random()-.5)*8; s=1 if a>=0 else -1; aa=abs(a); q,n,D=anelp(p,N,t,aa,s); baixo=sm((aa-80)/50); d=-D*(1-.55*baixo)+A(0,.05,-1)*(.42*sm(aa/60)+.95*baixo)
            li=(-.172-q[1])/max(un(d)[1],.2) if aa<72 else 9.
            if li<.06: continue
            cl=(('claro' if (i+c)%3 else 'crina') if aa>70 else ('crina','claro','crina2')[(i+c)%3]) if not MAGO else ('claro' if aa>128 and c<4 and not VERDE and i%2 else ('folha','crina','folha')[(i+2*c)%3] if not VERDE else ('crina','folha','crina')[(i+2*c)%3])
            R.append(dict(o=q,d=d,l=min(li,l)*(1+.22*(g.random()-.5))*(1+(.12 if not MAGO else .10)*baixo),w=w*(1+.10*baixo),cl=cl,sobe=so*(1+.7*baixo),cola=1-.60*baixo,mole=.40 if not MAGO else .26,W={'peito':1.} if c==0 and baixo>.3 else None,e=.018 if not MAGO else .016,pf=(.74,1.,1.02,.70,.08) if not MAGO else (.40,.95,1.08,.72,.05)))
    for r_,(z0,n_,l) in enumerate(((.64,5,.13),(.71,5,.16),(.78,5,.17))):      # babado do peito
        for i in range(n_): u=(i-(n_-1)/2)/((n_-1)/2); q=p.c.raio((0,-.26-.04*r_,z_(z0)),(u*.75,-1,0),0,mx=.32)[0]; R.append(dict(o=q,d=(u*.35,-.08,-1),l=l*(1-.14*abs(u))*(1 if not MAGO else .8),w=.042 if not MAGO else .056,cl=('claro','crina')[(i+r_)%2] if not MAGO else ('claro','crina')[i%2] if not VERDE else ('crina','folha')[(i+r_)%2],sobe=.034+.010*r_,cola=.35,mole=.48 if not MAGO else .3,W={'peito':1.} if r_<2 else None,e=.018,pf=(.74,1.,1.02,.70,.08) if not MAGO else (.40,.95,1.08,.72,.05)))
    for s in(-1,1):
        for i,(a,b,l,dw) in enumerate(((-.060,.020,.075,-.10),(-.055,-.018,.090,-.45),(-.040,-.052,.095,-.95))): q,n=noface(p,(0,-.03,-.02),(s*.10,a,b)); R.append(dict(o=q,d=-FW+UP*dw+A(s*.40,0,0),l=l*K.HK,w=.024*K.HK if not MAGO else .034,cl=('claro','crina','claro')[i] if not MAGO else ('crina','folha','crina')[i],sobe=.020,cola=.5,mole=.12,W=K1,e=.012))
        # espelho da anca: franja clara em volta da cauda e franja atras da coxa
        for i,(x,z,l) in enumerate(((.052,.755,.10),(.060,.700,.11),(.062,.640,.11),(.070,.580,.10))): q=gruda(p,A(s*x,.46,z_(z))); R.append(dict(o=q,d=(s*.35,.28,-1),l=l,w=.034,cl=('claro','crina')[i%2] if not MAGO else ('claro','pelo')[i%2] if not VERDE else ('crina','folha')[i%2],sobe=.016,cola=.75,mole=.14,e=.012))
        for i,(z,l) in enumerate(((.565,.080),(.510,.072))): q=gruda(p,A(s*XF,-.175,z_(z))); R.append(dict(o=q,d=(s*.08,.35,-1),l=l,w=.028,cl='pelo' if i else 'claro',sobe=.012,cola=.6,mole=.12,e=.011))
        if VERDE:    # folhas que crescem na coxa e na espadua
            for i,(y,z) in enumerate(((.330,.760),(.350,.700),(.345,.640),(.335,.580))):
                for j in(0,1): q=lado(p,y-.030*j,float(z_(z+.012*j)),s); R.append(dict(o=q,d=(s*.2,.55,-.8),l=.105,w=.036,cl=('crina','folha')[(i+j)%2],sobe=.022,cola=.7,mole=.16,e=.012,pf=(.4,.95,1.08,.7,.05)))
    pelos(p,R)
# ---------------------------------------------------------------- arreio
def cor_colar(p,u,zt,cai,off,y=-.30):   # linha do colar por cima do pelo: u -1..1
    a=rad(92*u); return p.c.raio((0,y-.02*(1-abs(u)),z_(zt-cai*sm((1-abs(u))*1.05))),(S(a),-Co(a),0) if abs(u)>.001 else (0,-1,0),off,mx=.45)[0]
def arreio(p):
    zc=SELA-.155; an=[0,16,34,54,72,88,104.]
    if not MAGO:
        n0=p.n; manta(p,(-.190,-.160,-.085,.010,.095,.185,.222),an,14,botoes=((-.135,70),(.150,70))); p.capas=[(n0,p.n)]; sela(p); cilha(p,-.100,.040)
        for s in(-1,1):
            flor(p,lado(p,.300,.792,s,.010),(s,.05,.45),.052,'metal','gema',pt=6)      # roseta de metal na anca
            for y in(-.166,.182): pingente(p,p.c.raio((0,y,zc),(s*S(rad(104)),0,Co(rad(104))),.016)[0],k=1.05)
            P=[p.c.raio((0,y,zc),(s*S(rad(a)),0,Co(rad(a))),0)[0] for y,a in((.150,32),(.200,38),(.250,41),(.296,42))]; V,F=fita(P,p.c.normal(np.array(P)),[(s*.3,0,-1)]*4,.026,.009); p.poe(V,F,'couro',None)       # retranca ate a cauda
            q=p.c.raio((0,-.030,zc),(s*S(rad(84)),0,Co(rad(84))),.018)[0]
            if LUA: saia(p,s,(-.186,-.12,-.055,.015,.080,.140,.190),105,[.115,.13,.135,.130,.120,.100,.075],('manta','barra'),3,.022,orla=.030,bicos=.030)
            if LUA:
                for y in(-.12,.015,.150): o=p.c.raio((0,y,zc),(s*S(rad(88)),0,Co(rad(88))),.016)[0]; placa(p,o,(s,0,.15),(0,0,1),.020,.028,'gema','metal',LOSANGO,.008)
        # colar de ouro por cima do pelo do peito, com pedra
        U=np.linspace(-1,1,13); P=np.array([cor_colar(p,u,.840,.140,.052) for u in U]); N=np.array([un(A(q[0],q[1]+.26,.02)) for q in P]); V,F=fita(P,N,[(0,0,1)]*13,.036 if not LUA else .044,.012); p.poe(V,vira(V,F,A(0,-.26,z_(.76))),'metal' if not LUA else 'manta',None)
        for i in(2,4,8,10): placa(p,P[i]+N[i]*.006,N[i],(0,0,1),.030,.040,'metal','metal',LOSANGO,.012)
        q=P[6]+A(0,-.012,-.004); placa(p,q+A(0,.004,.004),(0,-1,.1),(0,0,1),.066,.080,'metal','metal',ESCUDO,.014); joia(p,q+A(0,-.014,.002),(0,-1,.1),.034,alto=1.25); pingente(p,q-A(0,0,.074),k=1.1)
        # testeira com pedra
        q,n=noface(p,(0,.02,0),(0,.048,.10),.004); placa(p,q,n,-FW,.026,.046,'metal','metal',LOSANGO,.010,K1); joia(p,q+n*.006,n,.013,K1,1.3)
        for s in(-1,1): P=[noface(p,(0,-.01,0),(s*x,a,b),.0) for x,a,b in((.012,.040,.10),(.045,.010,.075),(.068,-.030,.030))]; V,F=fita([r[0] for r in P],[r[1] for r in P],[FW]*3,.014,.006); p.poe(V,F,'metal',K1)
        cabecada(p,.146,-.032,((.090,-.028),(.030,-.034),(-.030,-.018),(-.064,.018)),((-.62,z_(1.0),.0),(-.52,z_(.955),-.002),(-.42,z_(.925),.058),(-.31,z_(.905),.050)),larg=.017,cl='couro')
        return
    # ------- druida
    n0=p.n; manta(p,(-.185,-.155,-.085,.010,.095,.175,.205),[0,16,34,50,66,80,94.],8,cl=('manta','metal')); p.capas=[(n0,p.n)]; sela(p,1.,1,alto=1.35,C=('sela','sela2','metal'),aba=1); cilha(p,-.040,.040); cilha(p,.110,.036)
    for i,(dy,dz) in enumerate(((0,0),(.076,-.004),(.038,.060))): q=p.c.raio((0,.215,zc),(0,0,1),.040)[0]; rolo(p,q+A(0,dy,dz),(1,0,0),.150-.012*(i==2),.036,'papel',W={'lombo':.7,'garupa':.3},pt='couro',ties=(-.50,.50))
    for x in(-.075,.075): V,F=fita([A(x,.176,z_(.800)),A(x,.172,z_(.880)),A(x,.214,z_(.950)),A(x,.292,z_(.950)),A(x,.334,z_(.880)),A(x,.332,z_(.800))],[(0,-1,0),(0,-1,.3),(0,-.4,1),(0,.4,1),(0,1,.3),(0,1,0)],[(1,0,0)]*6,.022,.006); p.poe(V,F,'couro',{'lombo':.7,'garupa':.3})
    for s in(-1,1):
        o=lado(p,.010,z_(.745),s,.020); placa(p,o,(s,0,.22),(0,0,1),.128,.108,'manta','metal',PONTA,.018,W={'peito':1.},b=.82,curvo=.014); joia(p,o+un(A(s,0,.22))*.022+A(0,0,.020),(s,0,.22),.020,{'peito':1.},1.2,'brilho')
        if not VERDE:
            for k in range(4): y=-.100+.070*k; q=p.c.raio((0,y,zc),(s*S(rad(101)),0,Co(rad(101))),.020)[0]; rolo(p,q-A(0,0,.030),(0,.12,1),.040,.014,'papel',ties=(.0,),W={'peito':.8,'lombo':.2},n=6)       # pergaminhos pequenos pendurados
            q=lado(p,.320,float(z_(.785)),s,.012); placa(p,q,(s,.25,.65),(0,1,.1),.050,.090,'metal','metal',LOSANGO,.018); joia(p,q+un(A(s,.25,.65))*.022,(s,.25,.65),.016,None,1.3,'brilho')
        else:
            for y,z,r in((.315,.795,.042),(.262,.762,.032),(.345,.690,.034)): flor(p,lado(p,y,float(z_(z)),s,.018),(s,.1,.45),r)
            for k in range(3): y=-.095+.080*k; q=p.c.raio((0,y,zc),(s*S(rad(98)),0,Co(rad(98))),.016)[0]; folha(p,q,(s*.12,.1,-1),(s,0,.1),.085,.030,('crina','folha')[k%2],{'peito':1.})
        # flores na juba
        for t,aa,r in((.55,62,.036),(.95,100,.040),(1.55,70,.036),(1.70,118,.032),(2.35,84,.032),(.35,112,.034),(1.15,38,.030)): q,n,D=anelp(p,VOL[1],t,aa,s,.052); flor(p,q,un(n)+A(0,-.15,.25),r,gira=t)
    # colar: aro de galho com folhas e medalhao
    U=np.linspace(-1,1,13); P=np.array([cor_colar(p,u,.850,.150,.056) for u in U]); galho(p,P,.021,.021,'chifre2' if not VERDE else 'couro',pesa(p,A(0,-.36,z_(.75))),plano=(0,0,1))
    for i in(1,3,4,8,9,11): n=un(A(P[i][0],P[i][1]+.26,0)); folha(p,P[i],n*.4+A(0,0,-1),n,.090,.032,('folha','crina')[i%2]);
    for i in(2,10): n=un(A(P[i][0],P[i][1]+.26,0)); joia(p,P[i]+n*.018,n,.022,None,1.1,'brilho')
    q=P[6]+A(0,-.018,-.030); placa(p,q,(0,-1,.1),(0,0,1),.080,.086,'metal','metal',HEXA,.018); joia(p,q+A(0,-.018,.004),(0,-1,.1),.042,None,1.1,'brilho')
    q,n=noface(p,(0,.02,0),(0,.052,.10),.004); placa(p,q,n,-FW,.026,.050,'metal','metal',LOSANGO,.010,K1); joia(p,q+n*.006,n,.013,K1,1.3,'brilho')
    cabecada(p,.146,-.032,((.090,-.028),(.030,-.034),(-.030,-.018),(-.064,.018)),((-.62,z_(1.0),.0),(-.52,z_(.955),-.002),(-.42,z_(.925),.062),(-.31,z_(.905),.056)),larg=.018,cl='couro')
def rabo_(p):
    """nucleo solido e cheio ate a ponta; as mechas deitam em cima dele e fecham em bico (nada de oco visto por tras)"""
    if not MAGO:
        r=lambda t:np.interp(t,(0,.15,.40,.70,.90,1),(.032,.042,.050,.042,.026,.008)); cauda(p,r,lambda i,j:'pelo' if i<7 and j in(0,7) else 'claro',[dict(t0=.04,t1=.58,m=8,w=.030,r0=.030,r1=.056,cl=lambda i,c:'pelo' if c>.2 else 'claro',e=.016),dict(t0=.30,t1=.92,m=8,w=.032,r0=.040,r1=.034,cl=lambda i,c:'pelo2' if c>.6 else ('claro','crina')[i%2],e=.016),dict(t0=.58,t1=1.20,m=6,w=.032,r0=.040,r1=.003,cl=lambda i,c:'pelo2' if c>.6 else ('crina','claro')[i%2],e=.017)])
    else:
        r=lambda t:np.interp(t,(0,.12,.35,.62,.85,1),(.036,.040,.066,.074,.046,.010)); cl=('crina','folha') if VERDE else ('crina','brilho','folha'); nu='crina' if VERDE else 'claro'
        cauda(p,r,lambda i,j:'pelo' if i<2 else nu,[dict(t0=.16,t1=.66,m=8,w=.044,r0=.032,r1=.086,cl=('folha','crina'),e=.018),dict(t0=.38,t1=.95,m=8,w=.048,r0=.058,r1=.062,cl=cl,e=.018),dict(t0=.62,t1=1.24,m=7,w=.048,r0=.062,r1=.003,cl=cl[::-1],e=.020)])
G.CAU0=A(0,.418,z_(.790)); G.LC=.185 if not MAGO else .27
def monta(det=1.):
    p,nf=corpo(PecasQ,VOL,int(2700*det),ondedetalhe,'/home/claude/mont6/cache_cervo'); cabeca(p); cascos(p); pelagem(p); arreio(p); rabo_(p); p.fecha(); p.recorta(nf,camadas(p)); return p
# ================================================================= MOVIMENTO: galope saltado, com voo esticado (0,06) e voo recolhido (0,56)
APOIO=G.APOIO=dict(FE=(.175,.180),FD=(.280,.185),TE=(.655,.180),TD=(.735,.190)); CENF,CENT=-.335,.175
pronto(); d_=lambda J,a,b:float(np.linalg.norm(A(*J[a])-A(*J[b]))); SUSP=2
_TR={}
def trilha_(p,D,t):
    """ponta das unhas: y relativo ao meio do passo, z, giro do casco (+ = ponta para baixo), quartela (graus da vertical, + = boleto atras do casco)"""
    A2=VEL*D/2; f0=.62*D
    if p<D: a=0 if p<f0 else 46*sm((p-f0)/(D-f0)); return ('chao',-A2+VEL*p,0.,a,34+22*S(math.pi*min(1,p/(D*.92)))-22*sm((p-f0)/(D-f0)))
    s=(p-D)/(1-D)
    if ('a',t) not in _TR:
        from scipy.interpolate import CubicSpline
        if t: K_=[(0,A2,.0,46,12),(.11,A2+.225,.085,96,-26),(.26,A2+.365,.215,118,-46),(.44,A2+.165,.300,118,-56),(.62,-.110,.225,74,-22),(.78,-A2-.150,.125,20,16),(.91,-A2-.105,.035,-8,34),(1,-A2,0,0,34)]
        else: K_=[(0,A2,.0,46,12),(.11,A2+.095,.105,104,-36),(.27,A2+.070,.225,136,-64),(.44,-.085,.300,128,-60),(.60,-.250,.310,70,-20),(.76,-A2-.300,.225,10,18),(.90,-A2-.165,.085,-10,34),(1,-A2,0,0,34)]
        k=np.array(K_,float); v0=np.array([VEL*(1-D),.30,190,-190.]); v1=np.array([VEL*(1-D),-.45,60,10.]); _TR[('a',t)]=CubicSpline(k[:,0],k[:,1:],bc_type=((1,v0),(1,v1)))
    v=_TR[('a',t)](s); return ('ar',v[0],max(0,v[1]),v[2],v[3])
def pe_c(tri,cen,J,pn):
    _,y,z,a,q=tri; ponta=A(cen+y,z); m=lambda v:ponta+(rx(a)[1:3,1:3]@(A(*v)-A(*pn))); cor=m(J['cor']); l=d_(J,'bol','cor'); bol=cor+l*A(S(rad(q)),Co(rad(q))); return tr((0,ponta[0],ponta[1]))@rx(a)@tr((0,-pn[0],-pn[1])),cor,bol
QF=math.degrees(math.atan2(FR['bol'][0]-FR['cor'][0],FR['bol'][1]-FR['cor'][1])); QT=math.degrees(math.atan2(TR['bol'][0]-TR['cor'][0],TR['bol'][1]-TR['cor'][1]))
def tronco(f,c):
    w=TAU*f; est=Co(w-TAU*.06); b=altura(f,'corre')
    if not c: return dict(pit=0,gar=0,anc=1.8,resp=1+.020*S(w),pesc=(1.0*S(w),.8*S(w-.5),-1.6*S(w-.6)),vira=0)
    pit=5.2*Co(w+.82); gar=-5+15*est; n1=pit*1.1+10+3*est+(b-.01)*90; n2=pit*.2+4+2*est; return dict(pit=pit,gar=gar,resp=1+.012*est,pesc=(n1,n2,1.5-2*est+pit-n1-n2),anc=0)
def pose(f,mo):
    c=mo=='corre'; b=altura(f,mo); w=TAU*f; B={}; inf={}; t=tronco(f,c); LF,LT=G.LF,G.LT
    B['peito']=tr((0,0,b))@em((0,YS,SELA),rx(-t['pit'])); lo,ga=G.LOM; B['lombo']=B['peito']@em((0,*lo),rx(t['gar']*.45)); B['garupa']=B['lombo']@em((0,*ga),rx(t['gar']*.55)@ry(t['anc'])); n1,n2,cb=t['pesc']
    B['pesc1']=B['peito']@em((0,PESC[0][0]-.02,PESC[0][1]+.02),rx(n1)); B['pesc2']=B['pesc1']@em((0,PESC[2][0],PESC[2][1]),rx(n2)); B['cabeca']=B['pesc2']@em((0,PESC[4][0],PESC[4][1]),rx(cb))
    for s,L in((1,'E'),(-1,'D')):
        if c: O=ry(s*(6+4*S(w*2+s*.3)))@rz(s*(26+5*S(w*2+.8)))      # orelha para tras no vento
        else: O=rz(s*(24*max(0,S(w)) if s>0 else 5*S(w+.8)))@ry(s*(10*max(0,S(w)) if s>0 else 10*max(0,-S(w))))
        B['orelha'+L]=B['cabeca']@em(h3(s*.054,-.052,.046),O)
        # frente
        if c: t0,D=APOIO['F'+L]; p=(f-t0)%1; ld=1-D; tri=trilha_(p,D,0); dob,es=per([(0,2,15),(D*.5,2,1),(D,7,-14),(D+.14*ld,60,-13),(D+.32*ld,106,-4),(D+.52*ld,104,9),(D+.70*ld,48,19),(D+.86*ld,9,19)],p); ap_=p<D
        else: tri=('chao',-.018 if s>0 else .024,0.,0,QF); dob,es=2,0; ap_=1; p=0
        cen=CENF if c else PONTA_F[0]; C_,cor,bol=pe_c(tri,cen,FR,PONTA_F); E=B['peito']@em((0,*FR['esc']),rx(-es*.9)); B['escap'+L]=E; om=yz(E,FR['omb']); dob=max(1.5,float(dob)); l2=math.sqrt(LF[1]**2+LF[2]**2+2*LF[1]*LF[2]*Co(rad(dob))); co,falta=dois(om,bol,LF[0],l2,1); v=bol-co; v=v/np.linalg.norm(v)*l2; h=math.atan2(LF[2]*S(rad(dob)),LF[1]+LF[2]*Co(rad(dob))); u=v/l2; n=A(-u[1],u[0]); n=n if n[0]<0 else -n; jo=co+(u*Co(h)+n*S(h))*LF[1]
        B['umero'+L]=liga(FR['omb'],FR['cot'],om,co); B['antebr'+L]=liga(FR['cot'],FR['joe'],co,jo); B['canela'+L]=liga(FR['joe'],FR['bol'],jo,bol); B['quart'+L]=liga(FR['bol'],FR['cor'],bol,cor); B['cascof'+L]=C_; inf['F'+L]=dict(p=[om,co,jo,bol,cor],falta=falta,ap=ap_,fase=p,tri=tri)
        # tras
        if c: t0,D=APOIO['T'+L]; p=(f-t0)%1; ld=1-D; tri=trilha_(p,D,1); ap_=p<D; kx=float(per([(0,.030),(D,.030),(D+.3*ld,.008),(D+.62*ld,.040),(D+.82*ld,.056)],p)[0])
        else: tri=('chao',.026 if s>0 else -.044,0.,0,QT); ap_=1; p=0; kx=0
        cen=CENT if c else PONTA_T[0]; C_,cor,bol=pe_c(tri,cen,TR,PONTA_T); q=yz(B['garupa'],TR['qua']); P,falta=tres(q,bol,LT,G.AT,1.05,mx=170); B['coxa'+L]=liga(TR['qua'],TR['sol'],P[0],P[1]); B['gaskin'+L]=liga(TR['sol'],TR['jar'],P[1],P[2]); B['metat'+L]=liga(TR['jar'],TR['bol'],P[2],bol); B['quartt'+L]=liga(TR['bol'],TR['cor'],bol,cor); B['cascot'+L]=C_; inf['T'+L]=dict(p=[*P[:3],bol,cor],falta=falta,ap=ap_,fase=p,tri=tri)
        for k in('coxa','gaskin','metat','quartt','cascot'): B[k+L]=abre(B[k+L],s*kx,.70)
    B={k:np.diag([LARGO,1,1,1.])@v for k,v in B.items()}; B['cauda']=B['garupa']; B['_resp']=t['resp']; return B,inf
def rabo(t,w,c,pg):
    if not MAGO: return (62-26*t+12*S(w*2-2*t),8*S(w-2*t)*t) if c else (-40-22*t+(34*max(0,S(w))**2),7*S(w*1.-t))
    return (34+12*t-14*Co(w-2.2*t)*(.3+.7*t),12*S(w-2.2*t)*t) if c else (6+26*t+7*S(w-1.2*t)*t,6+12*S(w-1.2*t)*t)
G.pose=pose; G.rabo=rabo; PROVA=(1.62,1.02); LGAL=2.44; LADOS=(3.1,(.04,0,1.03),2.9,(.10,0,.86))
CASCOS=1
