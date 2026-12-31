"""URSOS de guerra: polar, pardo, negro e glacial. URS=<chave> (padrao urso_pardo). Mesma interface do cavalo6.py; base em quad6.py."""
import os
from quad6 import *
CHAVE=os.environ.get('URS','urso_pardo')
TAB=dict(
 urso_polar=dict(pelo=(224,228,242),claro=(246,248,255),crina=(190,196,220),olho=(60,40,36),aco=(86,86,104),metal=(170,172,190),couro=(140,84,50),manta=(104,104,82)),
 urso_pardo=dict(pelo=(164,96,58),claro=(200,132,86),crina=(128,72,46),olho=(255,196,70),aco=(180,116,62),metal=(226,168,84),couro=(112,68,50),manta=(52,104,70),pano=1),
 urso_negro=dict(pelo=(82,80,94),claro=(114,112,128),crina=(58,56,70),olho=(255,196,70),aco=(150,150,166),metal=(200,200,214),couro=(94,66,66),manta=(172,28,46),gema=(230,40,60),pano=1,ombro=1),
 urso_glacial=dict(pelo=(176,208,242),claro=(222,238,255),crina=(134,172,220),olho=(90,220,255),aco=(236,180,62),metal=(250,206,96),couro=(116,74,56),manta=(40,54,130),gema=(50,110,240),pano=1,borla=1,ombro=1))
VR=TAB[CHAVE]; PANO=VR.get('pano',0); BORLA=VR.get('borla',0); OMBRO=VR.get('ombro',0); POLAR=CHAVE=='urso_polar'; NEGRO=CHAVE=='urso_negro'; GLAC=CHAVE=='urso_glacial'
def cores(ch=CHAVE):
    v=TAB[ch]; p,cl,cr=v['pelo'],v['claro'],v['crina']; co=v['couro']; esc_=sum(p)<330
    C=dict(pelo=p,claro=cl,crina=cr,pelo2=mis(p,cr,.60),focinho=mis(cl,(214,176,136),.45) if ch in('urso_pardo','urso_negro') else cl,nariz=(44,36,44) if not esc_ else (34,28,36),risco=(38,30,38),olho=v['olho'],pupila=(24,16,20),brilho_olho=(255,252,240),orelha=mis(cr,(110,72,74),.45),garra=(62,54,64),dente=(250,240,216),sela=co,sela2=esc(co,.72),couro=esc(co,.80),manta=v['manta'],barra=v['metal'],aco=v['aco'],metal=v['metal'],lingua=(196,92,96))
    if 'gema' in v: C['gema']=v['gema']
    return C
CORES=cores(); SELA=.78; YS=-.03; LARGO=1.06; G.SELA,G.YS,G.LARGO=SELA,YS,LARGO; G.FS=.010
FR=G.FR=dict(esc=(-.220,.705),omb=(-.372,.515),cot=(-.232,.392),joe=(-.262,.165),bol=(-.284,.050)); XF=G.XF=.148; PF=G.PF=(-.330,0.)
TR=G.TR=dict(qua=(.295,.585),sol=(.198,.375),jar=(.382,.130),bol=(.340,.060)); XT=G.XT=.150; PT=G.PT=(.262,0.)      # plantigrado: calcanhar no chao
K=G.K=Cab((-.665,.655),10.,1.50); h3,FW,UP=K.h3,K.FW,K.UP
PESC=G.PESC=[(-.27,.600,.155,.195,.188),(-.39,.622,.158,.185,.182),(-.50,.645,.142,.165,.168),(-.580,.655,.118,.132,.146)]
G.LOM=((.100,.640),(.225,.635))
VOL=[
 Loft([(.500,.550,.050,.080,.070),(.455,.555,.120,.145,.150),(.360,.562,.166,.178,.202),(.235,.566,.164,.190,.212),(.100,.562,.170,.206,.218),(-.030,.562,.176,.216,.212),(-.160,.568,.196,.226,.208),(-.275,.578,.204,.222,.202),(-.370,.580,.168,.192,.178),(-.450,.576,.092,.122,.120)],['garupa',(2.4,1.1,'lombo'),(3.9,1.,'peito')],k=.035,pot=2.15,cap=.5),
 Loft(PESC,['peito',(.75,1.1,'pesc1'),(1.75,1.,'pesc2'),(2.75,.6,'cabeca')],k=.045,pot=2.15,cap=.6),
 K.loft([(-.110,-.002,.058,.066,.084),(-.055,.004,.088,.084,.118),(.005,.002,.090,.088,.124),(.052,-.010,.068,.082,.102),(.086,-.026,.046,.064,.070),(.135,-.034,.040,.054,.056),(.182,-.040,.033,.045,.047),(.212,-.046,.020,.032,.034)],k=.02,pot=2.8,cap=.5),
 K.loft([(.040,.044,.016,.03,.034),(.100,.014,.014,.02,.030),(.196,-.006,.010,.016,.026)],k=.012,pot=3,cap=.4),
 K.elip(.050,.054,.044,(.046,.032,.014),giro=-26,k=.016),K.elip(.096,.012,-.022,(.036,.060,.050),giro=-10,k=.014),K.elip(.082,-.034,-.060,(.046,.060,.050),k=.016),
 K.elip(.0,.150,-.088,(.036,.050,.022),k=.010),K.elip(.062,.088,.012,(.022,.022,.014),tira=1,k=.016),K.elip(.064,.120,-.036,(.012,.034,.012),tira=1,k=.016),
 Elip((0,-.255,.735),(.105,.140,.088),{'peito':1.},k=.05),                                   # corcova
 Loft([(-.185,.715,.034,.052,.040,.080),(-.270,.635,.070,.080,.058,.130),(-.370,.520,.066,.074,.064,.140)],['escap#'],k=.02,pot=2.2),
 Elip((.150,-.365,.510),(.070,.082,.105),{'umero#':.8,'peito':.2},giro=20,k=.018),
 Elip((.156,-.240,.480),(.066,.094,.108),{'umero#':.85,'peito':.15},giro=28,k=.016),
 Elip((0,-.475,.51),(.012,.030,.09),tira=1,k=.04),
 Loft([(-.345,.520,.066,.085,.062,.132),(-.240,.405,.086,.088,.076,XF),(-.238,.335,.084,.078,.078,XF),(-.250,.250,.070,.066,.072,XF),(-.262,.170,.062,.060,.068,XF),(-.274,.108,.060,.058,.068,XF),(-.288,.062,.060,.060,.072,XF)],['umero#',(.75,1.,'antebr#'),(4.05,.8,'canela#'),(5.6,.8,'pataf#')],k=.026,pot=2.4,cap=.4),
 Elip((XF,-.225,.330),(.080,.075,.085),{'antebr#':1.},k=.016),                                # antebraco grosso
 Elip((XF,-.306,.046),(.086,.086,.055),{'pataf#':1.},k=.014),
 Elip((.115,.320,.565),(.108,.155,.130),{'garupa':.75,'coxa#':.25},giro=-6,k=.022),
 Loft([(.330,.595,.110,.110,.066,.120),(.270,.500,.128,.132,.082,.145),(.226,.395,.092,.118,.080,.154),(.292,.270,.064,.076,.066,.152),(.352,.172,.052,.058,.058,XT),(.366,.112,.050,.052,.058,XT),(.348,.066,.050,.055,.060,XT)],['garupa',(.75,1.2,'coxa#'),(2.3,1.,'gaskin#'),(4.2,.7,'metat#'),(5.4,.7,'patat#')],k=.03,pot=2.3,cap=.45),
 Elip((.152,.360,.470),(.074,.090,.130),{'coxa#':.7,'garupa':.3},giro=14,k=.02),
 Elip((XT,.330,.044),(.076,.112,.052),{'patat#':1.},k=.014),Elip((XT,.272,.044),(.084,.080,.050),{'patat#':1.},k=.014),Elip((XT,.402,.040),(.054,.040,.042),{'patat#':1.},k=.014),
 Elip((.205,.165,.560),(.024,.046,.085),tira=1,giro=22,k=.05),Elip((.205,-.150,.610),(.012,.018,.11),tira=1,giro=30,k=.035)]
IFR=next(i for i,v in enumerate(VOL) if isinstance(v,Loft) and 'canela#' in str(v.ossos)); YC,ZC=K.HC
def ondedetalhe(P):
    if P is None: return 0
    cab=sm((YC+.14-P[:,1])/.06)*sm((P[:,2]-(ZC-.22))/.05); pe_=sm((.26-P[:,2])/.08); return np.maximum(cab*.97,pe_*.42)
def camadas(p):
    ax=lambda P:np.abs(P[:,0]); cb=K.abx; y_=lambda P:P[:,1]; z_=lambda P:P[:,2]
    def bola(P,x,a,b,r,e=(1,1,1)): A_,B_,X=cb(P); return r-np.sqrt(((X-x)/e[0])**2+((A_-a)/e[1])**2+((B_-b)/e[2])**2)
    az=lambda P:np.arctan2(P[:,0]-np.sign(P[:,0])*XF,P[:,1]-np.where(y_(P)<0,-.28,.34))/TAU
    def pernas_(P,k=0.): return np.where(y_(P)<0,.330,.290)+k+.070*serra(az(P)*6)-z_(P)
    def ventre(P): zb=np.interp(y_(P),[-.46,-.36,-.16,.10,.30,.45],[.44,.42,.40,.41,.43,.46])+.050*serra(y_(P)*13); v=zb-z_(P); return np.where(z_(P)<.33,-1,np.where(cb(P)[0]>-.09,-1,v))
    def manto(P):   # corcova e espadua grisalhas, borda em pontas
        top=np.interp(y_(P),[-.62,-.50,-.34,-.22,-.10,.02],[.09,.125,.185,.20,.13,.0])+.060*serra(y_(P)*13)-ax(P)-np.maximum(0,.70-z_(P))*.9; top=np.where((z_(P)>.52)&(y_(P)>-.66),top,-1); return np.where(cb(P)[0]>-.07,-1,top)
    def lombo_(P): return np.where((y_(P)>.0)&(z_(P)>.55),.060+.055*serra(y_(P)*12)+.05*sm((y_(P)-.2)/.2)-ax(P),-1)
    def foc(P): A_,B_,X=cb(P); return np.maximum(A_-.100-.024*serra(X*24)-.25*np.maximum(0,B_),np.where((A_>.0)&(B_<-.075),.4*(-.075-B_)+.004,-1))
    def cara(P): A_,B_,X=cb(P); return np.maximum(bola(P,.112,-.010,-.050,.056+.018*serra(B_*24),(1,1.15,1.05)),bola(P,.054,.054,.070,.013,(1.7,1.1,.8)))
    lac=[]
    for s in(-1,1): q=np.array([noface(p,(0,.05,-.02),(x*s,a,b))[0] for x,a,b in((.062,.084,.010),(.052,.104,-.006),(.050,.122,-.018))]); lac.append((q,A(.011,.007,.0)*K.HK))
    return [('pelo2',lambda P:np.maximum(pernas_(P),ventre(P)),None),('crina',lambda P:np.maximum(pernas_(P,-.115),lombo_(P) if not POLAR else -np.ones(len(P))),None),('claro',manto,None),('claro',cara,None),('focinho',foc,None),('risco',lambda P:risca(P,lac),None),('orelha',lambda P:.007-z_(P),None)]
# ---------------------------------------------------------------- pelo em blocos grandes nas bordas
def pelagem(p):
    g=np.random.default_rng(3); R=[]; N=VOL[1]; cr=(('claro','pelo','claro','crina'),('pelo','claro','pelo','crina'),('pelo','crina','pelo','claro'))
    for c,(t,am,m,l,w,so) in enumerate(((.0,150,13,.200,.064,.038),(.80,155,14,.205,.062,.048),(1.55,158,14,.190,.056,.052),(2.25,160,13,.160,.048,.048))):
        for i in range(m):
            a=-am+2*am*(i+.0)/(m-1)+(g.random()-.5)*8; s=1 if a>=0 else -1; aa=abs(a); q,n,D=anelp(p,N,t,aa,s,mx=.45); baixo=sm((aa-85)/45); d=-D*(1-.45*baixo)+A(0,.10,-1)*(.40*sm(aa/60)+.75*baixo); li=(-.215-q[1])/max(un(d)[1],.2) if aa<50 else 9.
            if li<.08: continue
            R.append(dict(o=q,d=d,l=min(li,l)*(1+.20*(g.random()-.5)),w=w,cl=('crina' if (i+c)%3 else 'pelo2') if aa>112 else cr[c%3][(i+c)%4],sobe=so*(1+.4*baixo),mole=.30,cola=1-.35*baixo,e=.022,pf=(.80,1.,1.04,.80,.16)))
    for r_,z0 in enumerate((.48,.56)):
        for i in range(5): u=(i-2)/2; q=p.c.raio((0,-.30-.05*r_,z0),(u*.75,-1,-.05),0,mx=.35)[0]; R.append(dict(o=q,d=(u*.25,.06,-1),l=.17-.03*abs(u),w=.058,cl=('pelo2','crina')[(i+r_)%2],sobe=.030,cola=.55,mole=.35,e=.020))
    for s in(-1,1):
        for i,(a,b,l,dw,cl) in enumerate(((-.040,.020,.075,.05,'pelo'),(-.034,-.024,.090,-.30,'claro'),(-.022,-.062,.095,-.7,'pelo'),(.004,-.092,.085,-1.2,'claro'))):
            q,n=noface(p,(0,-.02,-.02),(s*.14,a,b)); R.append(dict(o=q,d=-FW+UP*dw+A(s*.50,0,0),l=l*K.HK,w=.030*K.HK,cl=cl,sobe=.026,cola=.5,mole=.10,W=K1,e=.018))
        # espadua: tres fileiras largas deitadas
        for i,(y,z,l) in enumerate(((-.270,.640,.150),(-.345,.600,.145),(-.225,.555,.140),(-.315,.520,.145),(-.375,.475,.125),(-.255,.440,.110),(-.330,.415,.095))): R.append(dict(o=lado(p,y,z,s),d=(0,.45,-.9),l=l,w=.056,cl=('claro','pelo','pelo','claro','pelo2','pelo2','pelo2')[i],sobe=.016,mole=.12,e=.016))
        # atras do antebraco, em degraus
        for i,(z,l) in enumerate(((.400,.130),(.320,.120),(.240,.105),(.165,.085))):
            for dx in((-.030,.034) if i<2 else (-.030,)): q=gruda(p,A(s*(XF+dx),-.150,z)); R.append(dict(o=q,d=(s*dx*3,.30,-1),l=l,w=.044,cl=('pelo2','pelo2','crina','crina')[i],sobe=.020,cola=.6,mole=.14,e=.016))
        # frente do antebraco: franja sobre a pata
        for a in(-60,0,60): q=gruda(p,A(s*XF+.075*S(rad(a)),-.275-.07*Co(rad(a)),.135)); R.append(dict(o=q,d=(S(rad(a))*.3,-.25,-1),l=.085,w=.040,cl='crina',sobe=.014,cola=.8,mole=.06,e=.014))
        # garupa e coxa
        for i,(y,z,l) in enumerate(((.300,.640,.150),(.390,.610,.145),(.250,.560,.145),(.345,.530,.150),(.430,.500,.140),(.280,.450,.140),(.375,.420,.130))): R.append(dict(o=lado(p,y,z,s),d=(0,.55,-.85),l=l,w=.056,cl=('crina','pelo','pelo','pelo2','pelo','pelo2','pelo2')[i],sobe=.014,mole=.12,e=.016))
        for i,(y,z,x,l) in enumerate(((.455,.530,.100,.150),(.440,.450,.115,.140),(.400,.370,.130,.125),(.385,.285,.145,.105),(.390,.205,.150,.085))):
            for k,dx in enumerate((-.036,.038)): q=gruda(p,A(s*(x+dx),y,z)); R.append(dict(o=q,d=(s*dx*2,.28,-1),l=l,w=.052 if i<3 else .042,cl=('pelo','pelo2','pelo2','crina','crina')[i],sobe=.018,cola=.7,mole=.14,e=.018))
        for i,y in enumerate((-.10,-.02,.06,.14,.21)): q=p.c.raio((0,y,.55),(s*.62,0,-1),0)[0]; R.append(dict(o=q,d=(s*.10,.55,-.75),l=.110,w=.054,cl='crina' if i%2 else 'pelo2',sobe=.018,cola=.55,mole=.22,e=.016))
    pelos(p,R)
def cabeca(p):
    for s in(-1,1):
        olho(p,s,.066,.084,.012,.98 if not GLAC else 1.14,-.26,'pelo',pup=1)
        An=[(-.30,.040,.028,'pelo','crina'),(.10,.046,.028,'claro','crina'),(.50,.045,.024,'claro','crina'),(.82,.032,.016,'claro','crina'),(1.,.015,.009,'claro','crina')]; orelha(p,s,h3(s*.094,-.044,.070),A(s*.70,0,0)+UP*.75-FW*.16,FW*.86+A(s*.40,0,0),.056*K.HK,An,(-.36,.36),ct='claro')
        linha(p,((s*.012,.214,-.064),(s*.036,.198,-.074),(s*.054,.155,-.076),(s*.064,.115,-.068),(s*.078,.082,-.052)),h=.0056)
        for a,l,r in((.186,.040,.0125),(.128,.022,.0090),(.152,.018,.0080)): q,n=noface(p,(0,.10,-.05),(s*.08,a,-.070)); dente(p,q-n*.004+UP*.006,-UP*l*K.HK*.85+n*.006,r)
        q,n=noface(p,(0,.10,-.05),(s*.08,.168,-.084)); dente(p,q-n*.003-UP*.004,UP*.034*K.HK+n*.010,.0105)
    a0=.214; w=.034; b0=-.002; V=[h3(*q) for q in((-w*.74,a0-.036,b0+.006),(w*.74,a0-.036,b0+.006),(-w,a0+.002,b0-.004),(w,a0+.002,b0-.004),(-w*.62,a0+.012,b0-.026),(w*.62,a0+.012,b0-.026),(-w*1.04,a0-.030,b0-.022),(w*1.04,a0-.030,b0-.022),(0,a0+.002,b0-.042))]; F=[(0,2,3,1),(2,4,5,3),(0,6,2),(6,4,2),(1,3,7),(3,5,7),(4,8,5),(6,8,4),(7,5,8)]; p.poe(V,vira(V,F,h3(0,a0-.02,b0-.014)),'nariz',K1,[1.3,1.1]+[.9]*7)
DED=dict(f=((-.064,.072,-.20),(-.033,.090,-.08),(.0,.096,0),(.033,.090,.08),(.064,.072,.20)),t=((-.060,.068,-.18),(-.031,.084,-.08),(.0,.090,0),(.031,.084,.08),(.060,.068,.18)))
def punho(p,ts,cl,cb,off=.014):
    """bracadeira que acompanha o antebraco: aneis na pele, borda nas duas pontas"""
    L=VOL[IFR]
    for s in(-1,1):
        R=[]
        for t,o_ in ts:
            i=np.interp(t,L.T,np.arange(len(L.T))); k=int(min(i,len(L.S)-2)); h=i-k; E=L.S[k]*(1-h)+L.S[k+1]*h; N=L.N[k]; o=A(s*E[5],E[0],E[1]); D=[A(s*S(a),*(N*Co(a))) for a in(TAU*(j+.5)/10 for j in range(10))]; R.append(p.c.raio(o,D,o_,mx=.2))
        V,F=grade(R,1); F=vira(V,F,np.array(R).mean((0,1))) if 0 else F; f=F[3]; c=np.array(R[0]).mean(0)
        if np.dot(np.cross(V[f[1]]-V[f[0]],V[f[2]]-V[f[0]]),V[f[0]]-c)<0: F=[x[::-1] for x in F]
        m=len(ts)-1; p.poe(V,F,[cb if i in(0,1,m-1,m-2) else cl for i in range(m) for _ in range(10)],{'antebr'+('E' if s>0 else 'D'):1.},[1.03 if j%2 else .95 for i in range(m) for j in range(10)])
def arreio(p):
    zc=SELA-.155; an=[0,14,30,48,64,78,92.]; pq=lambda y,a,s,o:p.c.raio((0,y,zc),(s*S(rad(a)),0,Co(rad(a))),o)[0]; GM='gema' if 'gema' in CORES else 'metal'
    manta(p,(-.180,-.145,-.080,.010,.100,.200,.300,.390,.425) if PANO else (-.180,-.145,-.080,.010,.100,.205,.250),an,10,off=.016,botoes=((-.120,60),)); sela(p,1.22,1,('sela','sela2','metal'),1.15); cilha(p,-.105,.050,a0=92); cilha(p,.110,.044,a0=90)
    m,n=peitoral(p,.660,.120,.080,('barra','couro'),(2,3,5),y0=-.235)
    placa(p,m+A(0,-.010,.0),(0,-1,.05),(0,0,1),.070,.084,'aco','metal',ESCUDO,.024,W={'peito':1.},b=.80,curvo=.010); joia(p,m+A(0,-.046,.006),(0,-1,.05),.021,{'peito':1.},1.2,cl=GM)
    for s in(-1,1): pingente(p,pq(-.163,99,s,.018),None,'barra')
    # pega de ferro no arcao da frente
    PE={'peito':1.}; z0=SELA+.052
    for s in(-1,1):
        V,F=tubo([(s*.074,-.182,z0-.050),(s*.078,-.196,z0+.030),(s*.064,-.202,z0+.085)],[.0135,.0125,.0120],6); p.poe(V,F,'aco',PE); V,F=tubo([(s*.075,-.188,z0-.012),(s*.0765,-.191,z0+.006)],.019,6); p.poe(V,F,'metal',PE)
    V,F=tubo([(-.074,-.202,z0+.088),(-.030,-.206,z0+.098),(.030,-.206,z0+.098),(.074,-.202,z0+.088)],.0155,6); p.poe(V,F,'aco',PE); V,F=tubo([(-.028,-.206,z0+.098),(.028,-.206,z0+.098)],.021,6); p.poe(V,F,'couro',PE)
    if 'gema' in CORES: joia(p,A(0,-.212,z0+.036),(0,-1,.25),.026,PE,1.25); V,F=tubo([(-.070,-.198,z0+.030),(.070,-.198,z0+.030)],.009,5); p.poe(V,F,'aco',PE)
    # rolo de dormir atras do cavaleiro, alforjes grandes dos dois lados
    yr=.335; zr=p.c.raio((0,yr,.60),(0,0,1),0)[0][2]+.070; WG={'garupa':.45,'lombo':.55}; rolo(p,(0,yr,zr),(1,0,0),.205,.070,'manta',(-.56,.56),WG,'couro','barra' if PANO else 'claro',9)
    for s in(-1,1):
        P=[pq(yr-.028,a,s,.017) for a in(38,54,70,84)]; V,F=fita(P,p.c.normal(np.array(P)),[(0,1,0)]*4,.030,.008); p.poe(V,F,'couro',WG); V,F=caixa6(A(s*.115,yr-.074,zr+.006),(.017,0,0),(0,.006,0),(0,0,.020)); p.poe(V,F,'metal',WG)
        for y,z,k in((.150,.618,1.14),(.318,.615,1.00)): o=lado(p,y,z,s,.020); alforje(p,o,(s,.05 if y<.2 else .20,.16),k,('couro','sela','metal'),{'lombo':.7,'garupa':.3} if y<.2 else {'garupa':.75,'lombo':.25})
        P=[pq(.155,a,s,.016) for a in(30,46,62,74)]; V,F=fita(P,p.c.normal(np.array(P)),[(0,1,0)]*4,.032,.009); p.poe(V,F,'couro',None)
        # coxote: duas laminas e disco
        L='E' if s>0 else 'D'; W={'coxa'+L:.55,'garupa':.45}
        for k,(y,z,w,h) in enumerate(((.296,.352,.096,.076),(.314,.440,.110,.094))): o=lado(p,y,z,s,.022+.014*k); placa(p,o,(s,.06,.10+.12*k),(0,-.12,1),w,h,'aco','metal',HEXA,.028,W,.80,curvo=.020)
        o=lado(p,.314,.442,s,.066); botao(p,o,(s,.06,.2),.046,'metal',W); joia(p,o+un(A(s,.06,.2))*.012,(s,.06,.2),.021,W,1.,cl=GM,mb='aco') if GM=='gema' else botao(p,o+un(A(s,.06,.2))*.010,(s,.06,.2),.024,'aco',W)
        if PANO:
            ys=(-.165,-.110,-.070,-.030) ; saia(p,s,(.030,.085,.140,.195,.250,.300),88,[.150,.165,.170,.170,.165,.150],('manta','barra'),4,.022,orla=.042,bicos=.036,flare=.026,zc=zc)
            if BORLA: [pingente(p,pq(y,94,s,.050)-A(0,0,.165),None,'barra',1.25) for y in(.030,.140,.250)]
        if OMBRO:
            Wo={'umero'+L:.35,'escap'+L:.40,'peito':.25}
            for k,(y,z,w,h) in enumerate(((-.268,.455,.088,.066),(-.282,.530,.100,.072),(-.280,.608,.106,.074))): o=lado(p,y,z,s,.044+.012*k); placa(p,o,(s,-.14,.12+.12*k),(0,.10,1),w,h,'aco','metal',HEXA if GLAC else CHAPA,.028,Wo,.84,curvo=.026)
            o=lado(p,-.280,.612,s,.112); joia(p,o+A(s*.006,0,0),(s,-.14,.36),.019,Wo,1.1) if 'gema' in CORES else 0
    # bracadeiras de couro com cravo
    punho(p,((2.35,.001),(2.35,.016),(2.55,.018),(3.0,.014),(3.45,.018),(3.65,.016),(3.65,.001)),'couro','sela2')
    for s in(-1,1):
        q=p.c.raio((s*XF,-.254,.232),(s,0,0),.018,mx=.2)[0]; W={'antebr'+('E' if s>0 else 'D'):1.}; (joia if GM=='gema' else botao)(p,q,(s,0,.05),.020,**({'W':W} if GM=='gema' else {'W':W,'cl':'metal'}))
        for dz in(-.034,.034): q=p.c.raio((s*XF,-.254,.232+dz),(s*.7,-.7,0),.018,mx=.2)[0]; botao(p,q,(s*.7,-.7,0),.010,'metal',W)
    cabecada(p,.128,-.036,((.070,-.030),(.018,-.026),(-.030,-.006),(-.066,.020)),((-.62,.66,.020),(-.52,.70,.050),(-.43,.74,.050),(-.33,.80,.040)),larg=.022,nx=.14)
    # coleira larga de couro com cravos, no meio da juba
    if OMBRO:   # testeira
        R=[]
        for a_,w_,o_ in((-.010,.034,.004),(.006,.056,.014),(.036,.050,.016),(.076,.030,.016),(.112,.024,.013),(.126,.010,.004)): R.append([noface(p,(0,a_,-.03),(x*w_,a_,.10))[0]+UP*(o_+(.012 if x==0 else 0)) for x in(-1.15,-.88,0,.88,1.15)])
        V,F=grade(R); V=np.array(V); F=vira(V,F,h3(0,.06,-.06)); p.poe(V,F,['metal' if i%4 in(0,3) or i>15 else 'aco' for i in range(20)],K1,[1.08 if i%4==1 else .95 for i in range(20)]); q,nn=noface(p,(0,0,0),(0,.034,.09)); joia(p,q+nn*.030,nn,.015,K1,1.3)
def rabo_(p):
    r=lambda t:np.interp(t,(0,.5,1),(.052,.046,.018)); cauda(p,r,lambda i,j:'crina',[dict(t0=.0,t1=.75,m=6,w=.036,r0=.040,r1=.060,cl=('pelo','crina')),dict(t0=.25,t1=1.25,m=6,w=.036,r0=.045,r1=.020,cl=('crina','pelo2'))])
G.CAU0=A(0,.475,.600); G.LC=.130
def monta(det=1.):
    p,nf=corpo(PecasQ,VOL,int(2900*det),ondedetalhe,'/home/claude/mont6/cache_urso'); cabeca(p); patas(p,DED,dict(f=.0225,t=.0210),(.066,.024),cl='crina' if not POLAR else 'pelo'); pelagem(p); arreio(p); rabo_(p); p.fecha(); p.recorta(nf,camadas(p)); return p
# ================================================================= MOVIMENTO
# galope pesado: dianteiras batem quase juntas, as traseiras passam por perto e chegam na frente; corpo gangorra e rola
G.APOIO=dict(FE=(.152,.27),FD=(.208,.27),TE=(.640,.26),TD=(.705,.26)); G.CEN=(-.392,.196); G.PARA=dict(FE=-.024,FD=.028,TE=.036,TD=-.034); G.dob0=2; G.kjar=.55; G.abref=.0; G.rola=(.55,.50); G.sai=(38,40)
G.ar=(lambda q:[(0,q,.0,38,0),(.12,q+.080,.060,78,40),(.28,q+.080,.135,112,90),(.46,q-.110,.165,112,104),(.64,-.150,.165,70,72),(.80,-q-.120,.130,18,18),(.91,-q-.085,.060,-4,-8),(1,-q,0,0,0)],lambda q:[(0,q,.0,40,0),(.12,q+.100,.070,74,44),(.28,q+.130,.140,84,74),(.46,q-.050,.150,66,62),(.64,-.120,.125,34,32),(.80,-q-.105,.085,6,2),(.91,-q-.070,.036,-8,-10),(1,-q,0,0,0)])
G.arv=(((.30,230,130),(-.42,30,50)),((.30,200,130),(-.40,20,30)))
G.braco=lambda D,ld:[(0,2,11,-.018,-.026),(D*.5,2,0,0,.036),(D,8,-13,.014,.016),(D+.15*ld,44,-12,.014,.002),(D+.38*ld,72,-3,.004,-.010),(D+.60*ld,60,9,-.010,-.012),(D+.80*ld,18,16,-.022,-.030)]
G.abret=lambda D,ld:[(0,.012),(D,.012),(D+.35*ld,.010),(D+.62*ld,.030),(D+.82*ld,.036)]
def tronco(f,c):
    w=TAU*f; b=altura(f,'corre' if c else 'para'); est=Co(w-TAU*.06)
    if not c: return dict(pit=0,gar=0,anc=1.2,resp=1+.024*S(w),pesc=(1.6*S(w),1.*S(w-.5),-2.*S(w-.6)),vira=3*S(w-.4))
    pit=5.6*Co(w+.35); gar=-2+12*est; n1=pit*1.05+8+3*S(2*w-.8); n2=pit*.10+3+2*S(2*w-1.3); alvo=6-3*S(2*w-1.6); return dict(pit=pit,gar=gar,resp=1+.014*S(2*w),pesc=(n1,n2,alvo+pit*.70-n1-n2),rol=3.2*S(w-.9),tor=3.5*S(w-1.2),anc=-2.4*S(w-1.6))
G.tronco=tronco; G.ORE=lambda s:h3(s*.094,-.040,.074)
G.orelha=lambda f,c,s:(rx(-14-7*S(TAU*f*2+s*.4))@ry(s*7) if c else rx(4*S(TAU*f))@rz(s*(24*max(0,S(TAU*f)) if s>0 else 3*S(TAU*f)))); G.ponta=lambda f,c,s:np.eye(4)
G.rabo=lambda t,w,c,pg:((-38+14*S(2*w-t),12*S(w-t)) if c else (-58+3*S(w),5+10*S(w-t)))
def gordura(p,V0,f,c):
    """barriga, garupa, papada e corcova chegam atrasadas no impacto"""
    x,y,z=V0.T; w=TAU*f; am=1. if c else .22; pr=sm((z-.34)/.09)*sm((np.abs(x)-.05)/.10); bar=sm((.62-z)/.12)*np.exp(-((y-.08)/.20)**2); gar=np.exp(-((y-.40)/.13)**2)*sm((z-.42)/.10); pap=np.exp(-((y+.45)/.12)**2)*sm((.66-z)/.12)*sm((z-.36)/.08); cor=np.exp(-((y+.30)/.10)**2)*sm((z-.72)/.05); k=2 if c else 1; a=k*w-1.1; m=pr*(bar*1.+gar*.8)+pap*.9+cor*.5; m=np.minimum(m,1.2)*am; o=np.zeros((len(V0),3)); o[:,2]=.016*m*np.sin(a-1.6*y); o[:,0]=np.sign(x)*.009*m*np.sin(a-1.6*y-1.); o[:,1]=.008*m*np.sin(a-1.6*y-.6); return o
G.gordura=gordura; pronto(); SUSP=2; PROVA=(1.04,.60)
