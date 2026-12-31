"""RAPTORES de guerra: RAP6=<chave> (padrao raptor_rubro). Mesma interface do cavalo6.py; base em bicho6.py.
Corredor bipede: corpo na horizontal, cauda dura de contrapeso (cau1..cau6), pescoco em S que segura a cabeca, tres dedos com foice erguida, bracos com garras."""
import os
from bicho6 import *
CHAVE=os.environ.get('RAP6','raptor_rubro'); SELVA=CHAVE=='raptor_selva'; COLAR=CHAVE in('raptor_mar','raptor_selva')
TAB=dict(
 raptor_roxo=dict(pelo=(146,84,190),claro=(242,222,190),lista=(206,144,236),pata=(116,62,152),manta=(180,56,42),aco=(92,92,108)),
 raptor_rubro=dict(pelo=(244,112,44),claro=(248,222,184),lista=(186,42,48),pata=(206,54,62),manta=(140,80,52),aco=(92,92,108)),
 raptor_mar=dict(pelo=(72,196,192),claro=(246,226,192),lista=(228,86,74),pata=(56,166,166),manta=(180,56,42),aco=(92,92,108)),
 raptor_selva=dict(pelo=(116,176,60),claro=(246,226,186),lista=(204,48,50),pata=(92,150,52),manta=(130,76,50),aco=(240,186,64),pena1=(200,36,52),pena2=(248,242,230),pena3=(30,130,140)))
def cores(ch=CHAVE):
    v=TAB[ch]; p=v['pelo']; C=dict(pelo=p,pelo2=esc(p,.80),claro=v['claro'],meio=mis(p,v['claro'],.5),lista=v['lista'],lista2=esc(v['lista'],.78),pata=v['pata'],crina=(74,70,90),crina2=(108,102,128),olho=(255,206,40),pupila=(26,18,22),brilho_olho=(255,252,240),osso=OSSO,garra=(72,64,72),risco=(44,28,38),lingua=(206,84,96),sela=v['manta'],sela2=esc(v['manta'],.72),couro=(92,56,42),metal=v['aco'],aco=esc(v['aco'],1.28) if ch!='raptor_selva' else esc(v['aco'],.86))
    for k in('pena1','pena2','pena3'):
        if k in v: C[k]=v[k]
    return C
CORES=cores(); SELA=.858; YS=-.03; LARGO=1.10; G.SELA,G.YS,G.LARGO=SELA,YS,LARGO
def altura(f,mo): return .05*S(f*TAU*2) if mo=='corre' else .010*S(f*TAU)      # a mesma do altoSela no jogo
# ---------------------------------------------------------------- juntas em descanso (y,z)
TR=G.TR=dict(qua=(.090,.735),sol=(-.060,.545),jar=(.172,.325),bol=(.082,.062)); XT=G.XT=.138; PT=(.052,0.)
G.FR=dict(omb=(0,0),cot=(0,1),joe=(0,2),bol=(0,3)); pronto()
BR=dict(omb=A(.112,-.262,.655),cot=A(.150,-.190,.530),pul=A(.146,-.318,.462))
K=G.K=Cab((-.552,1.112),9.,1.24); h3,FW,UP=K.h3,K.FW,K.UP
PESC=[(-.215,.690,.118,.150,.134),(-.322,.752,.104,.128,.110),(-.402,.850,.086,.104,.090),(-.440,.960,.074,.088,.078),(-.490,1.062,.066,.078,.074)]
CAB=[
 K.loft([(-.110,-.002,.036,.050,.056),(-.058,.006,.062,.066,.076),(.0,.010,.066,.066,.080),(.060,.004,.058,.058,.066),(.130,-.002,.050,.050,.053),(.210,-.006,.045,.046,.046),(.280,-.012,.034,.038,.038),(.318,-.020,.018,.024,.024)],k=.012,pot=2.7,cap=.5),
 K.loft([(-.062,-.052,.030,.034,.066),(.010,-.080,.022,.028,.060),(.090,-.102,.018,.026,.047),(.180,-.122,.016,.024,.040),(.258,-.140,.012,.020,.030)],k=.006,pot=2.8,cap=.4),        # mandibula aberta
 K.elip(.054,.036,.048,(.046,.030,.014),giro=-10,k=.010),     # crista sobre o olho
 K.elip(.070,-.040,-.030,(.028,.050,.046),k=.012),            # musculo da mandibula
 K.elip(.064,.060,.012,(.018,.026,.018),tira=1,k=.010),       # orbita
 K.elip(.052,.128,.004,(.012,.036,.018),tira=1,k=.010),       # janela do cranio
 K.elip(.020,.292,.004,(.014,.018,.014),k=.006),
 K.loft([(.040,.058,.008,.02,.014),(.110,.044,.012,.02,.013),(.200,.034,.012,.02,.012),(.270,.018,.006,.014,.010)],k=.008,pot=2.6,cap=.4)]     # quilha do focinho
CAB[1].ossos=['cabeca',(.55,.7,'mandib')]
TAIL=[(.215,.722,.135,.092,.140),(.360,.735,.110,.098,.114),(.500,.745,.093,.086,.094),(.640,.752,.077,.073,.076),(.780,.758,.062,.060,.060),(.920,.763,.047,.047,.045),(1.060,.768,.033,.033,.030),(1.200,.774,.010,.010,.009)]
kc=1.12
VOL=[
 Loft([(.315,.728,.085,.105,.090),(.230,.724,.096,.140,.128),(.125,.720,.096,.158,.152),(.015,.718,.095,.172,.166),(-.095,.712,.102,.186,.170),(-.195,.700,.116,.184,.156),(-.280,.690,.108,.152,.126),(-.340,.686,.06,.09,.08)],['garupa',(1.8,1.2,'lombo'),(3.3,1.,'peito')],k=.03,pot=2.2,cap=.5),
 Loft(PESC,['peito',(.7,1.1,'pesc1'),(2.0,1.,'pesc2'),(3.4,.7,'cabeca')],k=.035,pot=2.1,cap=.6),
 *CAB,
 Loft(TAIL,['garupa',(1.,.8,'cau1'),(2.,.8,'cau2'),(3.,.8,'cau3'),(4.,.8,'cau4'),(5.,.8,'cau5'),(6.,.8,'cau6')],k=.03,pot=2.1,cap=.6),
 Elip((.050,-.300,.650),(.060,.060,.085),{'peito':1.},giro=-10,k=.02),       # peitoral
 # braco dobrado, mao caida
 Cano([(.108,-.250,.670,.060,.050),(.132,-.226,.600,.050,.044),(.150,-.190,.530,.040,.038),(.150,-.250,.500,.040,.036),(.147,-.318,.465,.028,.027),(.145,-.352,.440,.026,.032)],['umero#',(2.05,.8,'antebr#'),(4.,.7,'mao#')],k=.014,ref=(0,-1,.2)),
 # coxa enorme, canela fina, metatarso erguido
 Elip((.114,.070,.690),(.094,.150,.140),{'garupa':.30,'coxa#':.70},giro=-14,k=.018),
 Loft([(.120,.750,.125,.130,.060,.108),(.045,.670,.150,.160,.084,.134),(-.015,.580,.108,.150,.080,.142),(.035,.475,.080,.112,.068,.142),(.114,.388,.052,.066,.049,XT),(.170,.322,.036*kc,.046*kc,.040,XT),(.144,.225,.033*kc,.036*kc,.036,XT),(.108,.130,.034*kc,.036*kc,.039,XT),(.076,.058,.036*kc,.040*kc,.050,XT)],['garupa',(.75,1.2,'coxa#'),(2.3,1.,'gaskin#'),(5.,.8,'metat#'),(7.4,.8,'patat#')],k=.026,pot=2.3,cap=.45),
 Elip((.142,.110,.480),(.046,.052,.090),{'gaskin#':1.},giro=26,k=.016),     # barriga da perna
 Elip((XT,.196,.340),(.018,.024,.034),{'metat#':1.},giro=-25,k=.014),
 Elip((XT,.054,.040),(.056,.050,.042),{'patat#':1.},k=.012),
 Elip((.168,-.075,.640),(.026,.016,.090),tira=1,giro=-24,k=.03),
 Elip((.092,-.305,.770),(.020,.013,.060),tira=1,giro=-44,k=.018)]
ITA=2+len(CAB); YC,ZC=K.HC
def ondedetalhe(P):
    if P is None: return 0
    cab=sm((YC+.12-P[:,1])/.06)*sm((P[:,2]-(ZC-.24))/.05); pe_=sm((.34-P[:,2])/.08); br=sm((-.16-P[:,1])/.04)*sm((np.abs(P[:,0])-.10)/.02)*sm((.62-P[:,2])/.05); return np.maximum(np.maximum(cab*.97,pe_*.45),br*.6)
# ---------------------------------------------------------------- cores
EIXO=lambda y:np.interp(y,[-.28,-.20,.0,.25,.5,.8,1.2],[.700,.705,.715,.725,.745,.758,.774])
def camadas(p):
    cb=K.abx; pc=VOL[1]; Y=lambda P:P[:,1]
    def perna(P): z0=np.interp(Y(P),[-.15,.0,.15,.28],[.56,.60,.62,.60]); return (np.abs(P[:,0])>.055)&(P[:,2]<z0)|(P[:,2]<.50)
    def pes_(P): I,h=pc.acha(P); t=pc.T[I]+h/4; L=pc.S[I]; v=((P[:,1:]-L[:,:2])*pc.N[I]).sum(1); return t,np.arctan2(np.abs(P[:,0]),v/L[:,2]*L[:,4])
    def vv(u_,th,lon,passo,hm=.34): f=u_/passo-.30*np.minimum(th,1.6); i=np.floor(f); u=np.abs(f-i-.5); lo=lon*np.where(np.mod(i,2)==0,1.,.66); return (hm*np.clip(1-(th/lo)**2.2,-1,1)-u)*passo
    def faixas(P):
        y=Y(P); th=np.arctan2(np.abs(P[:,0]),P[:,2]-EIXO(y)); r=np.where(perna(P)|(y<-.16),-1,vv(y,th,np.where(y>.30,2.0,1.55),.108)); t,tp=pes_(P); n=vv(t*.105+.02,tp,1.75,.088); fr=(y<-.18)&(P[:,2]>.70)&(cb(P)[0]<-.07); return np.where(fr,n,r)
    def nucleo(P): return faixas(P)-.013
    def ventre(P,q=0.):
        y=Y(P); th=np.arctan2(np.abs(P[:,0]),P[:,2]-EIXO(y)); lim=np.interp(y,[-.3,-.1,.2,.5,1.2],[1.75,2.0,2.2,2.35,2.7]); v=np.where(perna(P)|(y<-.22),-1,(th-lim)*.14+.006*np.cos(y*TAU/.046)); t,tp=pes_(P); g=np.where((y<-.18)&(cb(P)[0]<.0)&(P[:,2]>.55),(tp-np.interp(t,[0,1,4],[1.75,1.85,1.95]))*.10+.006*np.cos(t*TAU/.42),-1); return np.maximum(v,g)+q
    def coxa(P): return np.where((P[:,2]<.50)&(P[:,2]>.30)&(np.abs(P[:,0])<.115),.118-np.abs(P[:,0])-.3*np.abs(P[:,2]-.42),-1)
    def anel(P):       # aneis abertos na coxa, no lado de fora e atras
        x=np.abs(P[:,0]); f=(P[:,2]+.55*(P[:,1]-.05))/.075; u=np.abs(f-np.floor(f)-.5); tr=P[:,1]-np.interp(P[:,2],[.40,.55,.70],[.105,.045,.10]); return np.where((x>.09)&(P[:,2]>.40)&(P[:,2]<.735)&(Y(P)<.32),(.34*np.clip((tr+.02)/.11,-1,1)-u)*.075,-1)
    def bota(P): return np.where((P[:,2]<.62)&(P[:,1]>-.17),.400-.45*np.abs(P[:,1]-.12)-P[:,2],-1)
    def luva(P): return np.where((P[:,1]<-.17)&(P[:,2]<.60),.545+.30*(P[:,1]+.25)-P[:,2],-1)
    def cara(P): A_,B_,X=cb(P); return np.where((A_>-.12)&(B_>-.17)&((A_>.0)|(B_>-.085)),-.048-B_-np.interp(A_,[0,.1,.26],[.0,.004,.0])*1.-.010*np.cos(A_*TAU/.05)*(A_<.05)-.24*np.maximum(0,A_-.03)*(0 if 0 else 1)*0,-1)
    def mascara(P):    # mancha que sai do olho para a nuca e desce pelo focinho
        A_,B_,X=cb(P); a=np.where((A_<.075)&(A_>-.12),.024-np.abs(B_-.012+.25*(A_-.05))-.12*np.maximum(0,-.02-A_),-1); b=np.where((A_>.06)&(B_>.0),np.interp(A_,[.06,.12,.20,.31],[.034,.020,.026,.004])-X,-1); return np.where((X>.030)|(A_>.06),np.maximum(np.where(X>.03,a,-1),b),-1)
    lac=[]
    for s in(-1,1): q=np.array([noface(p,(0,.05,-.01),(x*s,a,b))[0] for x,a,b in((.062,.078,.006),(.052,.110,-.010),(.046,.140,-.020))]); lac.append((q,A(.011,.008,.0)*K.HK))
    return [('meio',lambda P:ventre(P,.018),None),('lista',lambda P:np.max([faixas(P),anel(P),mascara(P)],0),('pelo','meio')),('lista2',nucleo,('lista',)),('claro',lambda P:np.max([ventre(P),coxa(P),cara(P)],0),None),('pata',lambda P:np.maximum(bota(P),luva(P)),None),('risco',lambda P:risca(P,lac),None),('garra',lambda P:.006-P[:,2],None)]
# ---------------------------------------------------------------- cabeca
MJ=h3(0,-.040,-.052)      # dobradica da boca
def pena(p,o,d,n,l,w,c,W=None,ponta=None,arco=.22):
    folha(p,o,d,n,l,w,c,W,arco); d=un(d); n=un(np.asarray(n,float)-d*(np.asarray(n,float)@d)); o=np.asarray(o,float)
    if ponta: q=[o+d*l*t+n*(l*(h-arco*t*t)+w*.16+.003) for t,h in((.56,.10),(.80,.04))]; s=np.cross(d,n); V=[q[0]-s*w*.55-n*w*.14,q[0]+s*w*.55-n*w*.14,q[1]+s*w*.62-n*w*.30,o+d*l*1.04-n*(l*arco-.003),q[1]-s*w*.62-n*w*.30,q[0]+d*l*.10]; F=[(0,1,5),(1,2,5),(2,3,5),(3,4,5),(4,0,5)]; p.poe(V,vira(V,F,o+d*l*.7-n*.1),ponta,W or pesa(p,o),[1.,1.05,.95,1.05,.95])
def cabeca(p):
    MA={'mandib':1.}
    # ceu da boca, lingua e fundo escuro
    V=[h3(x,a,b) for x,a,b in((-.050,.0,-.058),(.050,.0,-.058),(.040,.120,-.058),(.032,.240,-.056),(.0,.292,-.052),(-.032,.240,-.056),(-.040,.120,-.058))]; p.poe(V,vira(V,[tuple(range(7))],h3(0,.1,.05)),'risco',K1)
    P=np.array([h3(0,a,b) for a,b in((-.02,-.074),(.06,-.078),(.140,-.086),(.205,-.094))]); galho(p,P,[.030,.032,.026,.010],[.010,.010,.008,.004],'lingua',MA)
    for s in(-1,1):
        olho(p,s,.060,.060,.014,1.06,-.30,'pelo2',lado_=.82,fr=.55)
        for a,l,r in((.286,.034,.0095),(.256,.046,.0108),(.224,.032,.0090),(.192,.042,.0100),(.160,.030,.0085),(.128,.036,.0090),(.096,.026,.0078),(.066,.024,.0072)): q=h3(s*np.interp(a,[.06,.2,.29],[.054,.040,.026]),a,np.interp(a,[.06,.29],[-.046,-.044])); dente(p,q,-UP*l*K.HK*.95-FW*.006,r,'osso')
        for a,l,r in((.246,.034,.0088),(.214,.028,.0080),(.180,.032,.0082),(.146,.024,.0075),(.112,.026,.0075),(.080,.020,.0068)): q=h3(s*np.interp(a,[.06,.26],[.046,.022]),a,np.interp(a,[.0,.09,.18,.258],[-.062,-.088,-.110,-.130])); dente(p,q,UP*l*K.HK*.95-FW*.004,r,'osso',MA)
        o,n=noface(p,(0,.17,-.0),(s*.050,.292,.004),.002); u=un(FW-n*(FW@n)); w=np.cross(n,u); V=[o+(u*a+w*b)*K.HK for a,b in((-.012,.0),(-.003,.0065),(.010,.003),(.007,-.004),(-.004,-.005))]; p.poe(V,vira(V,[tuple(range(5))],o-n*.05),'risco',K1)
        for x,a,b,l in((.052,.150,.04,.048),(.050,.195,.03,.044),(.074,-.020,.028,.046),(.076,-.060,.010,.050),(.070,-.055,-.030,.046)): q,n=noface(p,(0,a,0),(s*x,a,b)); escama(p,q,n,-FW,l*K.HK,l*.62*K.HK,.009,'pelo2',K1)
    # elmo: chapa na testa com chifre e pontas
    q,n=noface(p,(0,.03,0),(0,.040,.10),.004); placa(p,q-n*.002,n,-FW,.070,.074,'aco','metal',HEXA,.018,K1,.74,curvo=.030); espinho(p,q+n*.014,q+n*.165-FW*.105,.036,'osso',K1,6,curva=q+n*.120-FW*.004)
    for s in(-1,1):
        q,n=noface(p,(0,.0,0),(s*.070,.0,.060),.002); placa(p,q,n,-FW,.030,.040,'aco','metal',LOSANGO,.012,K1); espinho(p,q+n*.006,q+un(A(s*.9,0,0)+UP*.5-FW*.7)*.095,.019,'metal',K1,5,curva=q+un(A(s*1.,0,0)+UP*.35)*.060)
        P=[noface(p,(0,-.0,0),(s*x,a,b),.0) for x,a,b in((.050,.030,.07),(.075,.0,.040),(.078,-.050,.010),(.070,-.075,-.040))]; V,F=fita([r[0] for r in P],[r[1] for r in P],[FW]*4,.020,.007); p.poe(V,vira(V,F,h3(0,0,0)),'couro',K1)
        q,n=P[2]; botao(p,q+n*.006,n,.014,'metal',K1)
    # crista de quilhas da nuca: laminas escuras viradas para tras, em duas fileiras
    N=VOL[1]
    for i,t in enumerate(np.linspace(.15,3.75,9)):
        q,n,D=anelp(p,N,t,0,1); l=.175-.010*abs(i-5); W=pesa(p,q); c=-D
        for a,k,cl in((0,1.,'crina'),(26,.74,'crina2'),(-26,.74,'crina2')): q2,n2,_=anelp(p,N,min(t+.12*(a!=0),3.9),abs(a),1 if a>=0 else -1); d=un(n2*.62+c*.80); folha(p,q2-n2*.012,d,A(1.,0,0) if a==0 else un(n2*.4+A(np.sign(a),0,0)),l*k,.030*k,cl,W,.10,1.)
def pes(p):
    """dedo do meio e de fora no chao, o de dentro erguido com a foice; dedo curto atras; bracos com tres garras"""
    for s in(-1,1):
        L='E' if s>0 else 'D'; DD={'dedot'+L:1.}
        for i,(dx,fr,ab,r,al) in enumerate(((.004,.172,.06,.0265,.052),(.044,.150,.40,.0245,.050))):
            D=un(A(ab*s,-1,0)); T=A(-D[1],D[0],0); o=A(s*(XT+dx),PT[0]+.004,0); R=[]
            for t,h,w in((-.14*fr,al*.90,.90),(.10*fr,al*1.06,1.08),(.34*fr,al*.80,.94),(.60*fr,al*.88,1.02),(.84*fr,al*.62,.80),(1.02*fr,al*.40,.52)): R.append([o+D*t+T*r*w*x+A(0,0,z) for x,z in((-.85,.0),(-1.05,h*.45),(-.55,h),(.55,h),(1.05,h*.45),(.85,.0))])
            V,F=grade(R,1); F+=[tuple(range(30,36)),tuple(range(6))]; c=np.array(R).mean((0,1)); p.poe(V,vira(V,F,c),['pata' if k//6 in(0,1,3) else 'pata' for k in range(30)]+['pata','pata'],DD,[(.90 if (k//6)==2 else 1.03) for k in range(30)]+[1.,1.])
            e=o+D*fr*.94+A(0,0,al*.42); espinho(p,e,e+D*.070-A(0,0,al*.42-.003),.0165,'garra',DD,5,curva=e+D*.046+A(0,0,.016))
        # foice
        o=A(s*(XT-.040),PT[0]+.020,.030); a=o+A(-s*.014,-.040,.028); b=o+A(-s*.018,-.082,.052); V,F=tubo([o,a,b,b+A(0,-.018,-.004)],[.025,.0235,.022,.014],6); p.poe(V,F,'pata',DD); espinho(p,b+A(0,-.006,.0),b+A(0,-.066,-.046),.0205,'garra',DD,6,curva=b+A(0,-.082,.046),ponta=.06)
        o=A(s*(XT-.018),.100,.052); espinho(p,o,o+A(-s*.012,.066,-.034),.016,'garra',{'patat'+L:1.},5,curva=o+A(-s*.006,.050,.006))
        # maos
        M_=BR['pul']*A(s,1,1)+A(0,-.034,-.024); W={'mao'+L:1.}
        for i,(x,dy,dz,l) in enumerate(((-.020,-.052,-.018,.060),(.004,-.060,-.030,.072),(.026,-.046,-.036,.058))):
            o=M_+A(s*x*.7,.004,.0); a=o+A(s*x*.5,dy,dz); V,F=tubo([o,o*.5+a*.5+A(0,0,.006),a],[.0150,.0145,.0120],5); p.poe(V,F,'pata',W); espinho(p,a,a+A(s*x*.2,-l*.45,-l),.0125,'garra',W,5,curva=a+A(0,-l*.62,-l*.25))
def escamas(p):
    def fila(ys,a,l,w,h,cl):
        for i,y in enumerate(ys):
            k=float(np.interp(y,(.5,1.15),(1.,.42)))
            for s in((-1,1) if a else (1,)): q=p.c.raio((0,y,float(EIXO(y))),(s*S(rad(a)),0,Co(rad(a))),0)[0]; escama(p,q,p.c.normal(q[None])[0],(0,1,-.06),l*k,w*k,h*k,cl[i%len(cl)],None,1.03 if i%2 else .95)
    fila(np.arange(.245,1.12,.062),0,.074,.050,.030,('crina','crina2')); fila(np.arange(.280,1.05,.080),32,.078,.052,.014,('pelo2',)); fila(np.arange(.310,.95,.088),62,.076,.050,.012,('pelo2',))
    for s in(-1,1):
        for i,(y,z) in enumerate(((.115,.700),(.050,.690),(-.015,.660),(.160,.640),(.090,.625),(.025,.605),(-.040,.590),(.120,.565),(.050,.540),(-.010,.525))): q=lado(p,y,z,s); escama(p,q,p.c.normal(q[None])[0],(0,.55,-.8),.076,.058,.014,'pelo2',None,1.+.05*(i%2))
        for i,(y,z) in enumerate(((-.030,.470),(.010,.420),(.055,.375),(.100,.330))): q=gruda(p,A(s*XT,y-.03,z)); escama(p,q,p.c.normal(q[None])[0],(0,.4,-1),.062,.050,.014,'pelo2',None)
        for i in range(4): u=i/3; q=gruda(p,A(s*XT,.118-.050*u,.270-.155*u)); escama(p,q,p.c.normal(q[None])[0],(0,.2,-1),.050,.056,.010,'pata',{'metat'+('E' if s>0 else 'D'):1.},1.06 if i%2 else .94)
# ---------------------------------------------------------------- arreio
def arreio(p):
    zc=SELA-.155; n0=p.n; an=[0,14,28,42,55,67,78.]; PE={'peito':1.}
    manta(p,(-.180,-.152,-.080,.000,.075,.135,.162),an,3,cl=('sela2','metal')); p.capas=[(n0,p.n)]; sela(p,1.06,1); cilha(p,-.120,.046)
    for s in(-1,1):
        # quatro presas nos cantos da sela, com bocal de ferro
        for y,dy,l,r in((-.168,-.06,.150,.030),(.118,.07,.185,.034)):
            b=A(s*.108,y,SELA+(.020 if y<0 else .030)); d=un(A(s*.55,dy*4,1.)); V,F=tubo([b-d*.022,b+d*.012,b+d*.034],[r*1.15,r*1.30,r*1.12],7); p.poe(V,F,'metal',PE); espinho(p,b+d*.024,b+d*l+A(-s*.030,dy*.4,0),r,'osso',PE,6,curva=b+d*l*.62+A(s*.026,dy*.6,0),ponta=.06)
        # franja de presas na manta e fivelas
        for i,y in enumerate((-.135,-.085,-.035,.015,.065,.115)): q=p.c.raio((0,y,zc),(s*S(rad(79)),0,Co(rad(79))),.018)[0]; W=PE if y<.05 else {'lombo':1.}; espinho(p,q+A(0,0,.010),q+A(s*.012,.004,-.074+.012*(i%2)),.0150,'osso',W,5,curva=q+A(s*.026,.002,-.030)); botao(p,q+A(s*.004,0,.014),(s,0,.1),.015,'metal',W)
        o=lado(p,-.235,.735,s,.010); placa(p,o,(s,-.45,.30),(0,.1,1),.058,.070,'aco','metal',ESCUDO,.020,PE,.80,curvo=.014); espinho(p,o+un(A(s,-.45,.30))*.020,o+un(A(s,-.45,.40))*.085,.018,'osso',PE,5)
    # colar de couro no pe do pescoco
    o=A(0,-.275,.735); up=un(A(0,.55,.83)); fr=un(A(0,-.83,.55)); U=np.linspace(-1,1,15); P=[];N=[]
    for u in U: a=rad(170*u); d=A(S(a),0,0)+up*Co(a); P.append(p.c.raio(o,d,.004,mx=.4)[0]); N.append(un(d))
    P=np.array(P); V,F=fita(P,N,[fr]*15,.048,.011); p.poe(V,vira(V,F,o),'couro',None)
    for i in(1,3,5,9,11,13): V,F=caixa6(P[i]+N[i]*.013,un(np.cross(N[i],fr))*.014,fr*.015,N[i]*.004); p.poe(V,F,'metal',None)
    if COLAR:     # presas grandes e contas penduradas no peito
        for i in range(9):
            u=(i-4)/4; a=rad(72*u); q=p.c.raio((0,-.24,.705+.055*abs(u)**1.6),(S(a),-Co(a),-.10),.016,mx=.42)[0]; n=un(A(S(a),-Co(a),0)); W=pesa(p,q); espinho(p,q,q+n*.020-A(0,0,.115-.036*abs(u)),.0185,'osso',W,5,curva=q+n*.040-A(0,0,.050)); botao(p,q+n*.006,n,.017,'lista' if i%2 else 'metal',W)
    # argola de ferro na cauda, com pontas
    y0=.560; z0=float(EIXO(y0)); L=VOL[ITA]; W={'cau2':1.}; R=[]
    for dy,q in((-.046,.92),(-.040,1.12),(-.022,1.20),(.022,1.20),(.040,1.10),(.046,.92)): r=[p.c.raio((0,y0+dy,z0),(S(a),0,Co(a)),0)[0] for a in(TAU*(k+.5)/10 for k in range(10))]; R.append([A(0,y0+dy,z0)+(v-A(0,y0+dy,z0))*q for v in r])
    V,F=grade(R,1); p.poe(V,vira(V,F,A(0,y0,z0)),['metal' if i//10 in(0,1,3,4) else 'aco' for i in range(50)],W)
    for k in range(6): a=TAU*(k+.5)/6; d=A(S(a),0,Co(a)); q=p.c.raio((0,y0,z0),d,.014)[0]; espinho(p,q-d*.010,q+d*.082+A(0,.020,0),.022,'metal' if not SELVA else 'osso',W,5)
    cabecada(p,.176,-.004,((.110,-.012),(.040,-.030),(-.025,-.020),(-.058,.022)),((-.600,.955,.0),(-.520,.905,-.002),(-.420,.880,.020),(-.310,.880,.034)),larg=.018,nx=.12,meia=100)
    if SELVA:
        # leque de penas atras da sela e penas compridas na coxa
        q0=A(0,.150,SELA+.020); V,F=tubo([(-.080,.146,SELA+.008),(-.040,.146,SELA+.034),(.040,.146,SELA+.034),(.080,.146,SELA+.008)],.024,7); p.poe(V,F,'metal',PE)
        for r_,(l,w,n_,dy) in enumerate(((.330,.046,7,.020),(.225,.040,6,-.004))):
            for k in range(n_): a=rad(62*((k-(n_-1)/2)/((n_-1)/2))); d=un(A(S(a)*.95,.50-.05*r_,Co(a))); c=(('pena1','pena2','pena3')[k%3] if r_==0 else ('pena2','pena1')[k%2]); pena(p,q0+A(S(a)*.070,dy,Co(a)*.010),d,A(S(a)*.2,-1,.35),l*(1-.10*abs(S(a))),w,c,PE,'crina' if c!='pena2' else 'pena1',.10)
        R=[]
        for s in(-1,1):
            for j,(y,z,l) in enumerate(((.165,.775,.215),(.195,.745,.230),(.215,.708,.225),(.225,.668,.205))): R.append(dict(o=lado(p,y,z,s),d=(s*.20,.80,-.75),l=l,w=.034,cl=('pena1','pena2','pena3','pena2')[j],sobe=.034,cola=.55,mole=.30,e=.010,pf=(.35,.9,1.05,.95,.10),W={'garupa':1.})); botao(p,lado(p,y-.004,z+.004,s,.004),(s,0,.3),.018,'metal',{'garupa':1.})
            for j,(t,a) in enumerate(((2.2,70),(2.7,74),(3.2,78))): q,n,D=anelp(p,VOL[1],t,a,s); R.append(dict(o=q,d=(s*.45,.65,-.60),l=.125,w=.026,cl=('pena1','pena2','pena3')[j],sobe=.030,cola=.5,mole=.30,e=.009,pf=(.35,.9,1.05,.95,.10)))
        pelos(p,R)
    elif COLAR:   # raptor do mar: penas curtas atras da cabeca
        R=[]
        for s in(-1,1):
            for j,(t,a) in enumerate(((2.3,66),(2.8,72),(3.3,76))): q,n,D=anelp(p,VOL[1],t,a,s); R.append(dict(o=q,d=(s*.45,.65,-.55),l=.120,w=.025,cl=('lista','osso','lista')[j],sobe=.030,cola=.5,mole=.30,e=.009,pf=(.35,.9,1.05,.95,.10)))
        pelos(p,R)
def monta(det=1.):
    p,nf=corpo(PecasQ,VOL,int(3200*det),ondedetalhe,'/home/claude/mont6/cache_raptor'); cabeca(p); pes(p); escamas(p); arreio(p); p.fecha(); p.recorta(nf,camadas(p),.0105); return p
# ================================================================= MOVIMENTO: corrida de duas pernas, voo curto entre os passos
APOIO=dict(TE=(.215,.320),TD=(.715,.320)); CENT=-.020; SUSP=2; LEGS=('TE','TD'); _TR={}
def trilha_(p,D):
    """pivo na almofada dos dedos: y, z, planta (+ = calcanhar sobe), dedos (+ = ponta para baixo)"""
    A2=VEL*D/2; f0=.42*D
    if p<D: a=-6*(1-sm(p/(.18*D)))*0+(0 if p<f0 else 56*sm((p-f0)/(D-f0))); return ('chao',-A2+VEL*p,0.,a,0.)
    s=(p-D)/(1-D)
    if 0 not in _TR:
        from scipy.interpolate import CubicSpline
        k=np.array([(0,A2,.0,56,0),(.10,A2+.150,.095,100,62),(.25,A2+.190,.245,134,112),(.43,A2-.060,.330,124,112),(.60,-.170,.300,78,70),(.76,-A2-.125,.195,26,20),(.90,-A2-.110,.060,-8,-14),(1,-A2,0,0,0)],float); v0=np.array([VEL*(1-D),.35,220,150]); v1=np.array([VEL*(1-D),-.50,40,60]); _TR[0]=CubicSpline(k[:,0],k[:,1:],bc_type=((1,v0),(1,v1)))
    v=_TR[0](s); return ('ar',v[0],max(0.,v[1]),v[2],v[3])
P3=lambda M,q:(M@np.r_[q,1])[:3]; JT=[.360,.500,.640,.780,.920,1.060]
def pose(f,mo):
    c=mo=='corre'; b=altura(f,mo); w=TAU*f; B={}; inf={}; fi=w-TAU*.375      # fi=0: meio do apoio esquerdo
    if c: pit=-2.4*Co(2*w+.5); rol=-2.4*Co(fi); yaw=4.5*S(fi); gar=2.6*Co(2*w+.2)
    else: pit=0; rol=0; yaw=0; gar=.8*S(w)
    B['peito']=tr((0,0,b))@em((0,YS,SELA),rx(-pit)@ry(rol*.5)); B['lombo']=B['peito']@em((0,.060,.720),rx(gar*.4)@rz(yaw*.4)); B['garupa']=B['lombo']@em((0,.160,.720),rx(gar*.6)@rz(yaw*.6)@ry(rol*.5+(1.6 if not c else 0)))
    # cauda dura: desce quando o corpo sobe, balanca pouco e com atraso
    q=B['garupa']; pr=yaw if c else 0; pe_=gar-pit
    for k in range(6):
        if c: az=-(5+1.5*k)*S(fi-.35*k); el=2+1.0*k-(5.5+.9*k)*S(2*w-.35*(k+1))
        else: az=(3+2.2*k)*S(w-.40*k)+(0,2,4,6,8,10)[k]; el=(-3,-3,-1,3,7,11)[k]+1.8*S(w-.5*k)
        z=float(np.interp(JT[k],[e[0] for e in TAIL],[e[1] for e in TAIL])); q=q@em((0,JT[k],z),rz(az-pr)@rx(el-pe_)); B['cau%d'%(k+1)]=q; pr=az; pe_=el
    # pescoco anula o sobe e desce: a cabeca fica quase parada
    if c: n1=10+b*120-pit*.2; n2=5+b*120; cb=-9-b*240+pit*1.2+1.5*S(2*w); vz=-1.2*S(fi)
    else: n1=1.4*S(w); n2=1.2*S(w-.5); cb=-2.4*S(w-.6); vz=6*S(w-.3)
    B['pesc1']=B['peito']@em((0,-.255,.700),rx(n1)@rz(vz*.3)); B['pesc2']=B['pesc1']@em((0,-.405,.860),rx(n2)@rz(vz*.3)); B['cabeca']=B['pesc2']@em((0,-.492,1.060),rx(cb)@rz(vz*.6)); B['mandib']=B['cabeca']@em(MJ,rx((-2+4*S(2*w+.6)) if c else -13+9*max(0,S(w))))
    for s,L in((1,'E'),(-1,'D')):
        m=A(s,1,1); u=(8*S(fi)*s+4*S(2*w)) if c else 3*S(w+s*.5); B['umero'+L]=B['peito']@em(BR['omb']*m,rx(u)@ry(-s*2)); B['antebr'+L]=B['umero'+L]@em(BR['cot']*m,rx(-10+7*S(2*w-.6) if c else 4*S(w-.5))); B['mao'+L]=B['antebr'+L]@em(BR['pul']*m,rx(12-14*S(2*w-1.2) if c else 9*S(w-1.)))
        if c: t0,D=APOIO['T'+L]; p=(f-t0)%1; ld=1-D; tri=trilha_(p,D); ap=p<D; kx=float(per([(0,-.034),(D,-.034),(D+.35*ld,.004),(D+.65*ld,.012),(D+.85*ld,-.020)],p)[0]); cen=CENT
        else: tri=('chao',-.075 if s>0 else .070,0.,0.,0.); ap=1; p=0; kx=0; cen=PT[0]
        _,y,z,a,d=tri; o=A(cen+y,z); C_=tr((0,o[0],o[1]))@rx(a)@tr((0,-PT[0],0)); D_=tr((0,o[0],o[1]))@rx(d)@tr((0,-PT[0],0)); bol=yz(C_,TR['bol']); q=yz(B['garupa'],TR['qua']); P,falta=tres(q,bol,G.LT,G.AT,1.02,mx=168)
        B['coxa'+L]=liga(TR['qua'],TR['sol'],P[0],P[1]); B['gaskin'+L]=liga(TR['sol'],TR['jar'],P[1],P[2]); B['metat'+L]=liga(TR['jar'],TR['bol'],P[2],bol); B['patat'+L]=C_; B['dedot'+L]=D_; inf['T'+L]=dict(p=[*P[:3],bol],falta=falta,ap=ap,fase=p,tri=tri)
        for k in('coxa','gaskin','metat','patat','dedot'): B[k+L]=abre(B[k+L],s*kx,.72)
    B={k:np.diag([LARGO,1,1,1.])@v for k,v in B.items()}; B['_resp']=1+(.024*S(w) if not c else .008*S(2*w)); return B,inf
G.pose=pose; PROVA=(1.24,.70); LADO=2.75; LADOX=-.30; LGAL=2.75; GALX=-.30; LADOS=(3.1,(-.08,0,.80),2.9,(-.08,0,.68))
