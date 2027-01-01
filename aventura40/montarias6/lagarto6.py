"""VARANOS de guerra: LAG=<chave> (padrao varano_safira). Mesma interface do cavalo6.py; base em bicho6.py.
Membros abertos para o lado: cotovelo e joelho resolvidos no espaco (ik3), corpo e cauda serpenteiam, patas em diagonal. A cauda faz parte da malha do corpo (cau1..cau7)."""
import os
from bicho6 import *
CHAVE=os.environ.get('LAG','varano_safira'); ARM=CHAVE=='varano_safira'; ESP_=CHAVE=='varano_rubro'
TAB=dict(
 varano_areia=dict(pelo=(220,192,152),claro=(248,230,196),crina=(40,196,184),lista=(172,132,94),crista=(236,222,190),olho=(255,206,40),manta=(44,92,206)),
 varano_folha=dict(pelo=(128,156,62),claro=(236,214,160),crina=(240,122,36),lista=(80,108,44),crista=(246,206,150),olho=(255,206,40),manta=(150,86,52)),
 varano_rubro=dict(pelo=(204,50,74),claro=(242,206,152),crina=(248,204,44),lista=(134,28,54),crista=(250,232,170),olho=(255,206,40),manta=(66,64,78),aco=(196,200,216)),
 varano_safira=dict(pelo=(54,116,220),claro=(224,220,222),crina=(248,200,48),lista=(32,68,156),crista=(250,232,170),olho=(255,206,40),manta=(42,52,150),aco=(242,188,64),metal=(250,206,96)))
def cores(ch=CHAVE):
    v=TAB[ch]; p=v['pelo']; C=dict(pelo=p,pelo2=esc(p,.82),claro=v['claro'],meio=mis(p,v['claro'],.5),lista=v['lista'],crina=v['crina'],crina2=mis(esc(v['crina'],.74),v['lista'],.18),crista=v['crista'],pata=esc(p,.90),olho=v['olho'],pupila=(26,18,22),brilho_olho=(255,252,240),osso=OSSO,garra=(228,214,184),risco=(40,30,42),sela=COURO,sela2=esc(COURO,.72),couro=(92,56,42),manta=v['manta'],barra=v.get('metal',OURO),metal=v.get('metal',OURO))
    if 'aco' in v: C['aco']=v['aco']
    return C
CORES=cores(); SELA=.722; YS=-.03; LARGO=1.; G.SELA,G.YS,G.LARGO=SELA,YS,LARGO
# ---------------------------------------------------------------- juntas em descanso, lado E (x,y,z)
F3=dict(omb=A(.150,-.285,.500),cot=A(.325,-.200,.405),pul=A(.345,-.262,.110)); T3=dict(omb=A(.125,.315,.500),cot=A(.335,.165,.420),pul=A(.345,.312,.120))
XF=G.XF=.350; XT=G.XT=.352; PF=G.PF=(-.330,0.); PT=G.PT=(.238,0.); G.TR=dict(qua=(.315,.500))
K=G.K=Cab((-.615,.795),12.,1.30); h3,FW,UP=K.h3,K.FW,K.UP
NECK=[(-.270,.530,.125,.140,.145),(-.375,.598,.112,.130,.124),(-.465,.675,.100,.116,.108),(-.535,.745,.086,.098,.096),(-.585,.785,.070,.080,.088)]
CAB=[
 K.loft([(-.115,.000,.040,.050,.078),(-.060,.004,.062,.066,.104),(.0,.004,.062,.070,.104),(.055,-.004,.050,.066,.086),(.120,-.014,.040,.056,.066),(.190,-.022,.034,.048,.053),(.250,-.027,.030,.040,.043),(.288,-.032,.018,.028,.030)],k=.014,pot=3.,cap=.5),
 K.loft([(-.030,-.080,.018,.024,.082),(.080,-.078,.018,.022,.062),(.180,-.074,.016,.020,.046),(.262,-.068,.012,.016,.032)],k=.008,pot=2.8,cap=.4),    # mandibula
 K.elip(.062,.052,.042,(.050,.028,.013),giro=-14,k=.010),        # quina da testa sobre o olho
 K.elip(.096,-.030,-.036,(.032,.062,.046),k=.012),               # musculo da mandibula
 K.elip(.076,.074,.010,(.020,.026,.016),tira=1,k=.012),          # orbita
 K.loft([(.090,.028,.010,.016,.020),(.180,.012,.010,.014,.018),(.262,.004,.008,.012,.018)],k=.008,pot=2.8,cap=.4),   # quilha do focinho
 K.elip(.024,.262,-.004,(.015,.020,.014),k=.006)]                # aba da narina
TAIL=[(.360,.515,.125,.120,.140),(.500,.508,.122,.118,.124),(.640,.494,.104,.106,.102),(.780,.478,.087,.094,.080),(.920,.462,.070,.080,.061),(1.060,.448,.054,.066,.045),(1.200,.438,.039,.050,.031),(1.320,.434,.024,.032,.019),(1.420,.436,.008,.011,.008)]
VOL=[
 # tronco baixo e largo, barriga achatada
 Loft([(.465,.515,.085,.090,.098),(.400,.515,.120,.126,.148),(.300,.508,.138,.152,.182),(.180,.502,.152,.174,.212),(.050,.500,.160,.188,.226),(-.060,.500,.166,.190,.222),(-.170,.502,.164,.184,.206),(-.270,.508,.150,.166,.180),(-.360,.520,.115,.130,.140),(-.420,.532,.06,.07,.08)],['garupa',(2.,1.2,'lombo'),(3.7,1.,'peito'),(6.5,1.3,'ombro')],k=.03,pot=2.4,cap=.5),
 Loft(NECK,['ombro',(.8,1.1,'pesc1'),(2.1,1.,'pesc2'),(3.4,.7,'cabeca')],k=.035,pot=2.15,cap=.6),
 *CAB,
 Loft(TAIL,['garupa',(1.,.8,'cau1'),(2.,.8,'cau2'),(3.,.8,'cau3'),(4.,.8,'cau4'),(5.,.8,'cau5'),(6.,.8,'cau6'),(7.,.8,'cau7')],k=.03,pot=2.1,cap=.6),
 # braco: sai do ombro para o lado, antebraco desce
 Elip((.150,-.275,.520),(.082,.105,.110),{'ombro':.55,'umero#':.45},giro=20,k=.018),
 Cano([(.140,-.290,.505,.092,.090),(.240,-.245,.460,.082,.080),(.322,-.200,.402,.064,.062),(.338,-.212,.310,.064,.058),(.346,-.240,.205,.050,.046),(.348,-.262,.115,.046,.044),(.350,-.285,.060,.046,.052)],['umero#',(2.05,.9,'antebr#'),(5.,.7,'pataf#')],k=.022,ref=(0,-1,.2)),
 Elip((XF,-.298,.042),(.064,.066,.046),{'pataf#':1.},k=.012),
 # perna: coxa grossa para o lado e para a frente
 Elip((.128,.310,.520),(.088,.125,.108),{'garupa':.6,'coxa#':.4},k=.018),
 Cano([(.120,.320,.505,.112,.104),(.235,.240,.470,.100,.092),(.330,.170,.415,.070,.068),(.342,.205,.310,.070,.062),(.348,.262,.205,.052,.047),(.350,.312,.120,.046,.044),(.352,.290,.060,.046,.052)],['coxa#',(2.05,.9,'gaskin#'),(5.,.7,'patat#')],k=.022,ref=(0,-1,.2)),
 Elip((XT,.268,.042),(.066,.072,.046),{'patat#':1.},k=.012),
 # pregas da pele: atras do braco, na frente da coxa, na garganta
 Elip((.205,-.150,.455),(.030,.013,.085),tira=1,giro=16,k=.022),Elip((.208,-.110,.430),(.026,.010,.070),tira=1,giro=16,k=.018),Elip((.205,.150,.450),(.028,.013,.080),tira=1,giro=-20,k=.022),
 Elip((.118,-.420,.560),(.022,.011,.055),tira=1,giro=-46,k=.018),Elip((.108,-.480,.610),(.020,.010,.050),tira=1,giro=-46,k=.016)]
IBR=next(i for i,v in enumerate(VOL) if isinstance(v,Cano)); IPE=IBR+3; ITA=2+len(CAB)
YC,ZC=K.HC
def ondedetalhe(P):
    if P is None: return 0
    cab=sm((YC+.12-P[:,1])/.06)*sm((P[:,2]-(ZC-.20))/.05); pe_=sm((.30-P[:,2])/.08)*sm((np.abs(P[:,0])-.2)/.06); ra=sm((P[:,1]-.85)/.2)*1.; return np.maximum(np.maximum(cab*.97,pe_*.45),ra*.35)
# ---------------------------------------------------------------- cores
EIXO=lambda y:np.interp(y,[-.60,-.53,-.46,-.37,-.28,-.17,.05,.30,.50,.78,1.06,1.42],[.79,.745,.675,.60,.53,.50,.50,.508,.508,.478,.448,.436])
def camadas(p):
    cb=K.abx; braco,perna=VOL[IBR],VOL[IPE]
    def membro(P): return (np.abs(P[:,0])>np.interp(P[:,2],[.0,.40,.50,.62],[.2,.2,.218,.26]))&(P[:,1]<.45)
    def ang_(P): y=P[:,1]; return np.arctan2(np.abs(P[:,0]),(P[:,2]-EIXO(y))*np.interp(y,[-.5,.4],[1.,1.]))
    def faixas(P):   # faixas em V no dorso e na cauda: largas em cima, em ponta no flanco; uma longa, uma curta
        y=P[:,1]; th=ang_(P); f=y/.098-.28*np.minimum(th,1.6); i=np.floor(f); u=np.abs(f-i-.5); lon=np.where(np.mod(i,2)==0,1.95,1.25)+.10*np.sin(i*2.7); lon=np.where(y>.45,lon+.25,lon); hw=.33*np.clip(1-(th/lon)**2.2,-1,1); r=(hw-u)*.098; r=np.where(cb(P)[0]>-.10,-1,r); return np.where(membro(P),-1,r)
    def miolo(P):    # dentro da faixa longa, um olho claro no flanco
        y=P[:,1]; th=ang_(P); f=y/.098-.28*np.minimum(th,1.6); i=np.floor(f); u=f-i-.5; r=.018-np.sqrt((u*.098)**2+((th-1.02)*.14)**2)*1.; r=np.where((np.mod(i,2)==0)&(y>-.30)&(y<.95),r,-1); return np.where(membro(P)|(cb(P)[0]>-.10),-1,r)
    def ventre(P,q=0.):
        y=P[:,1]; th=ang_(P); lim=np.interp(y,[-.60,-.45,-.30,.0,.35,.55,.9,1.4],[1.75,1.80,1.95,2.10,2.15,2.20,2.35,2.7]); v=(th-lim)*.16+.007*np.cos(y*TAU/.049)+q; return np.where(membro(P)|(cb(P)[0]>-.06),-1,v)
    def baixo(P):    # parte de dentro dos membros
        x=np.abs(P[:,0]); return np.where(membro(P)&(P[:,2]>.18),np.minimum(.322-x,(.425-P[:,2])*.8),-1)
    def faixa_m(P):  # aneis abertos nos membros, na face de fora
        o=np.full(len(P),-1.)
        for v,sg in((braco,-1),(perna,1)):
            m=membro(P)&(P[:,1]*sg>-.02 if sg>0 else P[:,1]<-.05); Q=P[m].copy(); Q[:,0]=np.abs(Q[:,0]); I,h=v.acha(Q); t=v.T[I]+h/4; f=t*1.9+.3; u=np.abs(f-np.floor(f)-.5); L=v.S[I]*(1-h[:,None])+v.S[I+1]*h[:,None]; q=Q-L[:,:3]; fora=np.where(t<2.2,q[:,2],q[:,0])/L[:,3]; o[m]=np.where((t>.9)&(t<5.),(.30*np.clip((fora+.15)/.8,-1,1)-u)*.055,-1)
        return o
    def cara(P): A_,B_,X=cb(P); return np.where((A_>-.13)&(P[:,2]>.55),-.052-B_-.012*np.cos(A_*TAU/.042)*(A_<.05),-1)
    def capuz(P): A_,B_,X=cb(P); return np.where((B_>.005)&(A_>-.13),np.minimum(np.interp(A_,[-.12,-.05,.02,.10,.16,.27],[.052,.060,.048,.022,.026,.004])-X,.02),-1)
    lac=[]
    for s in(-1,1):
        q=np.array([noface(p,(0,-.02,-.01),(x*s,a,b))[0] for x,a,b in((.080,.060,.006),(.100,.010,-.008),(.112,-.045,-.022),(.108,-.095,-.030))]); lac.append((q,A(.013,.016,.012,.0)*K.HK*.8)); q=np.array([noface(p,(0,.05,-.02),(x*s,a,b))[0] for x,a,b in((.070,.096,.004),(.058,.140,-.012),(.050,.180,-.022))]); lac.append((q,A(.010,.007,.0)*K.HK))
    return [('meio',lambda P:np.maximum(ventre(P,.018),baixo(P)+.012),None),('lista',lambda P:np.max([faixas(P),faixa_m(P),capuz(P),risca(P,lac)],0),('pelo','meio')),('pelo',miolo,('lista',)),('claro',lambda P:np.max([ventre(P),baixo(P),cara(P)],0),None),('pata',lambda P:.070-P[:,2]-.35*np.maximum(0,.30-np.abs(P[:,0])),None),('lista',lambda P:.007-P[:,2],None)]
# ---------------------------------------------------------------- cabeca
GOLA=h3(0,-.090,-.012)
def cabeca(p):
    for s in(-1,1):
        olho(p,s,.074,.074,.012,1.06,-.26,'lista',lado_=.80,fr=.58)
        # chifres: um maior atras do olho e serrilha na quina da testa
        for (x,a,b),d,l,r in(((.066,.010,.052),(.55,.30,-.72),.105,.020),((.074,.046,.054),(.60,.42,-.52),.058,.014),((.088,-.045,.030),(.95,.20,-.60),.075,.016),((.100,-.075,-.010),(1.,-.05,-.55),.062,.014)):
            q,n=noface(p,(0,a,0),(s*x,a,b),-.004); d=A(s*d[0],0,0)+UP*d[1]+FW*d[2]; espinho(p,q,q+un(d)*l,r,'crista',K1,5,curva=q+un(d*.6+n*.6)*l*.55)
        # boca com dentes
        linha(p,((s*.006,.300,-.060),(s*.030,.284,-.062),(s*.048,.230,-.062),(s*.060,.170,-.060),(s*.078,.100,-.055),(s*.098,.030,-.046),(s*.106,-.012,-.030)),h=.0050)
        for a,l,r in((.268,.028,.0085),(.240,.036,.0095),(.206,.026,.0080),(.172,.032,.0090),(.138,.024,.0075),(.106,.024,.0075)): q,n=noface(p,(0,a,-.045),(s*.11,a,-.056)); dente(p,q-n*.003+UP*.004,-UP*l*K.HK*.95+n*.005,r,'osso')
        for a,l,r in((.254,.022,.0070),(.188,.020,.0070),(.122,.018,.0065)): q,n=noface(p,(0,a,-.060),(s*.11,a,-.070)); dente(p,q-n*.003-UP*.004,UP*l*K.HK+n*.005,r,'osso')
        o,n=noface(p,(0,.16,-.02),(s*.052,.270,-.004),.002); u=un(FW-n*(FW@n)); w=np.cross(n,u); V=[o+(u*a+w*b)*K.HK for a,b in((-.011,.0),(-.003,.006),(.010,.003),(.007,-.004),(-.004,-.005))]; p.poe(V,vira(V,[tuple(range(5))],o-n*.05),'risco',K1)
        # placas grandes da testa e do focinho
        for x,a,b,l,w_ in((.020,.150,.05,.052,.030),(.020,.200,.05,.046,.026),(.024,.095,.06,.056,.034),(.028,.030,.08,.066,.040),(.030,-.035,.09,.060,.042)): q,n=noface(p,(0,a,0),(s*x,a,b)); escama(p,q,n,-FW,l*K.HK,w_*K.HK,.010,'pelo2' if a>0.0 else 'lista',K1)
        for i in range(4): a=.02-.045*i; q,n=noface(p,(0,a,-.02),(s*.12,a,-.012-.004*i)); escama(p,q,n,-FW,.046*K.HK,.034*K.HK,.010,'pelo2',K1,1.+.05*(i%2))
    # gola em leque: nervuras de osso e membrana plissada
    L=[]; n_=15; R_=.335
    for i in range(n_): a=rad(-134+268*i/(n_-1)); u=A(S(a),0,0)*1.06+UP*Co(a); r=R_*(1-.10*abs(i/(n_-1)-.5)*2-.05*(i%2)); d=un(u-FW*.46); L.append((GOLA+u*.070*K.HK,GOLA+d*r,un(FW+u*.46)))
    def W(q,f): x=(f-.5)*2; k=float(sm(abs(x)/.5)); m='golaE' if x>0 else 'golaD'; return {'cabeca':1-k*.95,m:k*.95} if k>.01 else {'cabeca':1.}
    leque(p,L,('crina2','crina','crina2'),'crista',W,esp=.0105,faixas=(0,.34,.86,1.),prega=.020)
def dorso_(p):
    # vela das costas: comeca atras da sela e morre na cauda
    Z=[(.245,.055),(.310,.125),(.375,.165),(.440,.178),(.505,.165),(.570,.138),(.635,.102),(.700,.062)]; L=[]
    for y,h in Z: q=p.c.raio((0,y,float(EIXO(y))),(0,0,1),-.012)[0]; L.append((q,q+A(0,.075,h+.012),A(1,0,0)))
    leque(p,L,('crina2','crina','crina2'),'crista',lambda q,f:pesa(p,q),esp=.0100,faixas=(0,.32,.86,1.),prega=.012)
    # fileiras de escamas com quilha: espinhaco da cauda, dois lados do dorso, nuca, ombro e coxa
    def fila(ys,a,l,w,h,cl):
        for i,y in enumerate(ys):
            k=float(np.interp(y,(.5,1.40),(1.,.34)));
            for s in((-1,1) if a else (1,)): q=p.c.raio((0,y,float(EIXO(y))),(s*S(rad(a)),0,Co(rad(a))),0)[0]; n=p.c.normal(q[None])[0]; escama(p,q,n,(0,1,-.10),l*k,w*k,h*k,cl if isinstance(cl,str) else cl[i%len(cl)],None,1.03 if i%2 else .95)
    fila(np.arange(.755,1.38,.052),0,.066,.044,.036,('lista','pelo2')); fila(np.arange(.260,1.30,.066),24,.074,.052,.018,('pelo2','lista')); fila(np.arange(.270,1.10,.074),50,.076,.052,.015,('pelo2','pelo')); fila(np.arange(-.215,-.40,-.056),30,.066,.050,.018,('pelo2','lista'))
    for s in(-1,1):
        N=VOL[1]
        for t in(.9,1.4,1.9,2.4):
            for a in(0,38,72):
                if a==0 and s<0: continue
                q,n,D=anelp(p,N,t,a,s); escama(p,q,p.c.normal(q[None])[0],-D,.062,.048,.022 if a==0 else .013,'lista' if a==0 else 'pelo2',None,1.04 if a else 1.)
        # placas do ombro e da coxa, em telha
        for v,ts,cl,k in((VOL[IBR],((.55,0),(1.05,0),(1.55,0),(.80,1),(1.30,1),(.80,-1),(1.30,-1),(2.65,0),(3.25,0)),('pelo2','lista'),1.),(VOL[IPE],((.45,0),(.95,0),(1.45,0),(.70,1),(1.20,1),(.70,-1),(1.20,-1),(2.65,0),(3.25,0)),('pelo2','lista'),1.15)):
            for i,(t,l_) in enumerate(ts):
                j=int(round(t*4)); E=v.S[j]; D=v.D[j]*A(s,1,1); up=A(0,0,1) if t<2.2 else A(s*1.,0,.0); d=un(up-D*(up@D)); b=np.cross(D,d); d=un(d+b*l_*.75); q=p.c.raio(E[:3]*A(s,1,1),d,0,mx=.2)[0]; escama(p,q,p.c.normal(q[None])[0],D,.070*k,.054*k,.015,cl[i%2],None,1.+.04*(i%2))
        # papada: dobras claras
        for i,(y,z) in enumerate(((-.40,.50),(-.46,.555),(-.52,.62))): q=p.c.raio((0,y,z+.06),(s*.35,-.55,-.75),0)[0]; escama(p,q,p.c.normal(q[None])[0],(s*.5,.6,-.5),.070,.050,.010,'claro')
DED=dict(f=((-.050,.074,-.42),(-.022,.098,-.16),(.010,.106,.08),(.040,.092,.34),(.052,.056,.95)),t=((-.050,.070,-.40),(-.022,.100,-.14),(.010,.114,.10),(.042,.100,.38),(.052,.056,1.0)))
# ---------------------------------------------------------------- arreio
def arreio(p):
    zc=SELA-.155; an=[0,16,34,52,70,84,97.]; n0=p.n
    manta(p,(-.158,-.132,-.075,-.005,.058,.110,.134),an,4,botoes=((-.112,70),(.088,70)),cl=('manta','metal')); sela(p,1.10); cilha(p,-.100,.044)
    for s in(-1,1):
        # alforje atras da perna do cavaleiro
        o=p.c.raio((0,.205,zc),(s*S(rad(80)),0,Co(rad(80))),.012)[0]; alforje(p,o+A(0,0,.005),(s,.05,.12),1.08,W={'lombo':.85,'garupa':.15}); P=[p.c.raio((0,.205,zc),(s*S(rad(a)),0,Co(rad(a))),0)[0] for a in(0,22,46,66,80)]; V,F=fita(P,p.c.normal(np.array(P)),[(0,1,0)]*5,.030,.017); p.poe(V,F,'couro',None)
        # ossos amarrados na frente da sela
        for y,z0,z1,r in((-.170,.625,.500,.0135),(-.132,.605,.520,.0110)): a=p.c.raio((0,y,z0),(s,0,0),.030)[0]; b=p.c.raio((0,y+.010,z1),(s,0,0),.030)[0]; ossinho(p,a,b,r,{'peito':1.}); V,F=caixa6(a*.7+b*.3,(.017,0,0),(0,.018,0),(0,0,.007)); p.poe(V,F,'couro',{'peito':1.})
        if ESP_:     # rubro: bardas de aco com espinhos
            for i,y in enumerate((-.135,-.080,-.020,.045,.105)): q=p.c.raio((0,y,zc),(s*S(rad(96)),0,Co(rad(96))),.018)[0]; placa(p,q,(s,0,.05),(0,0,1),.030,.036,'aco','manta',ESCUDO,.012,{'peito':1.} if y<.06 else {'lombo':1.}); espinho(p,q+A(s*.012,0,-.004),q+A(s*.058,0,-.050),.015,'aco',{'peito':1.} if y<.06 else {'lombo':1.},4)
            for t,a,l in((.35,52,.085),(.75,50,.080),(1.15,48,.070)): q,n,D=anelp(p,VOL[1],t,a,s,.004); placa(p,q,p.c.normal(q[None])[0],-D,.036,.040,'aco','manta',LOSANGO,.012); espinho(p,q+n*.008,q+n*l-D*l*.55,.017,'aco',None,4)
            o=p.c.raio((0,-.285,.53),(s,-.10,.42),.012)[0]; W={'ombro':.45,'umero'+('E' if s>0 else 'D'):.55}; placa(p,o,(s,-.15,.55),(0,.1,1),.098,.086,'aco','manta',HEXA,.024,W,.84,curvo=.026); espinho(p,o+un(A(s,-.15,.55))*.022,o+un(A(s,-.1,.75))*.125,.026,'aco',W,5)
        if ARM:      # safira: ombreiras de ouro em laminas e pingentes
            L='E' if s>0 else 'D'
            for k,(x,y,z,w_,h_,nz) in enumerate(((.300,-.232,.470,.074,.052,.75),(.245,-.255,.520,.088,.060,.90),(.175,-.280,.580,.100,.066,1.25))):
                q=p.c.raio((x*s*.75,y,z-.10),(s*.55,-.05,1.),.012+.010*k)[0]; W={'umero'+L:.75-.25*k,'ombro':.25+.25*k}; n=A(s*1.,-.18,nz); placa(p,q,n,(-s*1.,0,1.),w_,h_,'aco','metal',CHAPA,.022,W,.84,curvo=.026); joia(p,q+un(n)*.026,n,.013 if k<2 else .018,W,1.2,'manta')
            for y in(-.140,-.076,-.012,.052,.112): pingente(p,p.c.raio((0,y,zc),(s*S(rad(96)),0,Co(rad(96))),.018)[0],{'peito':1.} if y<.06 else {'lombo':1.},k=1.15)
    # colar no pe do pescoco
    U=np.linspace(-1,1,15); o=A(0,-.330,.585); up=un(A(0,.62,.78)); fr=un(A(0,-.78,.62)); P=[];N=[]
    for u in U: a=rad(168*u); d=A(S(a),0,0)+(up*Co(a)); P.append(p.c.raio(o,d,.004,mx=.4)[0]); N.append(un(d))
    P=np.array(P); V,F=fita(P,N,[fr]*15,.046,.010); p.poe(V,vira(V,F,o),'couro',None)
    for i in(2,4,6,8,10,12): V,F=caixa6(P[i]+N[i]*.012,un(np.cross(N[i],fr))*.014,fr*.013,N[i]*.004); p.poe(V,F,'metal',None)
    q=p.c.raio((0,-.300,.56),(0,-1,-.22),.004)[0]; W=pesa(p,q); nq=un(p.c.normal(q[None])[0]+A(0,-.5,0))
    if ARM: placa(p,q-nq*.004,nq,(0,0,1),.112,.118,'aco','metal',ESCUDO,.026,W,.84,curvo=.036); joia(p,q+nq*.040+A(0,0,.006),nq,.028,W,1.25,'manta')
    elif ESP_: placa(p,q-nq*.003,nq,(0,0,1),.092,.100,'aco','manta',ESCUDO,.024,W,.82,curvo=.026); espinho(p,q+nq*.030,q+nq*.135+A(0,0,.02),.030,'aco',W,5)
    else:
        placa(p,q,nq,(0,0,1),.052,.060,'metal','couro',HEXA,.016,W)
        for x,l in((-.050,.075),(-.026,.095),(.026,.095),(.050,.075)): a=q+A(x,-.002,-.036); espinho(p,a,a+A(x*.2,-.014,-l),.013,'osso',W,5,curva=a+A(x*.4,-.030,-l*.45))
    cabecada(p,.168,-.030,((.100,-.030),(.040,-.030),(-.020,-.012),(-.052,.024)),((-.56,.700,.012),(-.47,.700,.030),(-.38,.700,.040),(-.29,.690,.040)),larg=.020,nx=.14)
def monta(det=1.):
    p,nf=corpo(PecasQ,VOL,int(3500*det),ondedetalhe,'/home/claude/mont6/cache_varano'); cabeca(p); patas(p,DED,dict(f=.0190,t=.0200),(.052,.022),cl='pata',sola='lista',alt=.046); dorso_(p); arreio(p); p.fecha(); p.recorta(nf,camadas(p),.0115); return p
# ================================================================= MOVIMENTO: diagonais, corpo e cauda em onda que corre da cabeca para a ponta
APOIO=dict(FE=(.165,.315),TD=(.155,.330),FD=(.665,.315),TE=(.655,.330)); CEN=(-.318,.225); FI=TAU*.157; SUSP=2; TRI=1; _TR={}
def trilha_(p,D,t):
    A2=VEL*D/2; f0=.55*D
    if p<D: a=0 if p<f0 else 50*sm((p-f0)/(D-f0)); return ('chao',-A2+VEL*p,0.,a,0.,0.)
    s=(p-D)/(1-D)
    if t not in _TR:
        from scipy.interpolate import CubicSpline
        k=np.array([(0,A2,.0,50,0,0),(.14,A2+.055,.075,88,44,.022),(.34,A2-.090,.150,84,70,.052),(.58,-.085,.165,46,44,.055),(.78,-A2-.035,.110,8,6,.030),(.92,-A2-.050,.035,-8,-10,.008),(1,-A2,0,0,0,0)],float); v0=np.array([VEL*(1-D),.30,150,60,.05]); v1=np.array([VEL*(1-D),-.45,40,30,-.05]); _TR[t]=CubicSpline(k[:,0],k[:,1:],bc_type=((1,v0),(1,v1)))
    v=_TR[t](s); return ('ar',v[0],max(0.,v[1]),v[2],v[3],v[4])
P3=lambda M,q:(M@np.r_[q,1])[:3]; JT=[.50,.64,.78,.92,1.06,1.20,1.32]
LM={k:(float(np.linalg.norm(J['cot']-J['omb'])),float(np.linalg.norm(J['pul']-J['cot']))) for k,J in(('F',F3),('T',T3))}
def pose(f,mo):
    c=mo=='corre'; b=altura(f,mo); w=TAU*f; fi=w-FI; B={}; inf={}; on=lambda a,d=0:a*Co(fi-d)
    if c: pit=1.6*Co(2*w+.4); rol=1.6*S(fi); om=-8.; lo=6.; ga=9.; el0=2.5*Co(2*w+.6)
    else: pit=rol=0; om=lo=0; ga=0; el0=0
    B['peito']=tr((0,0,b))@em((0,YS,SELA),rx(-pit)@ry(rol)); B['ombro']=B['peito']@em((0,-.215,.52),rz(on(om))@ry(-rol*.5)); B['lombo']=B['peito']@em((0,.105,.52),rz(on(lo))); B['garupa']=B['lombo']@em((0,.245,.52),rz(on(ga) if c else 1.5)@ry(-rol*2.2 if c else 1.2))
    # cauda: direcao absoluta de cada gomo, com atraso
    ya=lo*Co(fi)+ga*Co(fi) if c else 1.5; q=B['garupa']; pr=ya; pe_=0.
    for k in range(7):
        if c: az=(15+2.6*k)*Co(fi-.62*(k+1)); el=6-1.2*k+3*S(2*w-.5*k)+(-pit)
        else: az=(-3,-7,-10,-9,0,14,30)[k]*1.+(2+3*k)*S(w-.45*k); el=(-7,-8,-6,1,11,22,34)[k]+1.5*S(w-.4*k)
        q=q@em((0,JT[k],float(np.interp(JT[k],[e[0] for e in TAIL],[e[1] for e in TAIL]))),rz(az-pr)@rx(el-pe_)); B['cau%d'%(k+1)]=q; pr=az; pe_=el
    if c: n1=(4+1.5*Co(2*w),4.5*Co(fi)); n2=(3-1.5*Co(2*w),3.5*Co(fi+.3)); cb=(-6+pit,1.5*Co(fi+.6))
    else: n1=(1.2*S(w),1.5*S(w-.4)); n2=(1.0*S(w-.5),3*S(w-.6)); cb=(-1.8*S(w-.7),4*S(w-.8))
    B['pesc1']=B['ombro']@em((0,-.300,.545),rx(n1[0])@rz(n1[1])); B['pesc2']=B['pesc1']@em((0,-.470,.680),rx(n2[0])@rz(n2[1])); B['cabeca']=B['pesc2']@em((0,-.590,.785),rx(cb[0])@rz(cb[1]))
    for s,L in((1,'E'),(-1,'D')):
        ab=(13+6*S(2*w+.5)) if c else 5-9*S(w); d=np.eye(4); u,fz=UP,FW; R=np.eye(4); an=rad(s*ab); ax=UP; kx=A((0,-ax[2],ax[1]),(ax[2],0,-ax[0]),(-ax[1],ax[0],0)); R[:3,:3]=np.eye(3)+kx*S(an)+kx@kx*(1-Co(an)); B['gola'+L]=B['cabeca']@em(GOLA,R)
        for q,J,pai,n_ in(('F',F3,'ombro',('umero','antebr','pataf','dedof')),('T',T3,'garupa',('coxa','gaskin','patat','dedot'))):
            m=A(s,1,1); X=XF if q=='F' else XT; pv=PF if q=='F' else PT
            if c: t0,D=APOIO[q+L]; ph=(f-t0)%1; tri=trilha_(ph,D,q); cen=CEN[0 if q=='F' else 1]; ap=ph<D
            else: tri=('chao',{'FE':-.030,'FD':.040,'TE':.045,'TD':-.035}[q+L],0.,0.,0.,0.); ph=0; ap=1; cen=pv[0]
            _,y,z,a,dd,xo=tri; o=A(s*X,pv[0],0.); alvo=A(s*(X+xo),cen+y,z); C_=tr(alvo)@rx(a)@tr(-o); D_=tr(alvo)@rx(dd)@tr(-o); ab0=1+(.10 if ap and c else .0); H=P3(B[pai],J['omb']*m); W=P3(C_,J['pul']*m)
            polo=A(s*1.6,.75,.60) if q=='F' else A(s*1.3,-.85,.60); l1,l2=LM[q]; E_,falta=ik3(H,W,l1,l2,polo); r0,r1,r2=J['omb']*m,J['cot']*m,J['pul']*m; n0=un(r1-(r0+r2)/2); n1_=un(E_-(H+W)/2)
            B[n_[0]+L]=osso3(r0,r1,n0,H,E_,n1_); B[n_[1]+L]=osso3(r1,r2,n0,E_,W,n1_); B[n_[2]+L]=C_; B[n_[3]+L]=D_; v=E_-H; v=v-un(W-H)*(v@un(W-H)); inf[q+L]=dict(p=[H[1:],E_[1:],W[1:],W[1:]],falta=falta,ap=ap,fase=ph,tri=tri,jun=(float(v[0]*s),float(v[2]),float(v[1]*(1 if q=='F' else -1))))
    B['_resp']=1+(.024*S(w) if not c else .010*S(2*w)); return B,inf
def junta(i): return i['jun']      # cotovelo: para fora, para cima e para tras; joelho: para fora, para cima e para a frente
G.pose=pose; PROVA=(1.24,.56); LADO=2.75; LADOX=-.42; LGAL=2.75; GALX=-.42; LADOS=(3.3,(-.24,0,.62),3.0,(-.15,0,.55))
