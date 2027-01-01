"""VASSOURAS voadoras: VAS=<chave> (padrao vassoura_palha). Mesma interface do raptor6.py; base em bichoa6.py (asas em asas6.py).
Cabo de galho torto com nos, selim estofado, piacava em camadas amarrada com corda; cada palha ondula (p.mec), lanterna e pendentes balancam com atraso."""
import os
from asas6 import *
CHAVE=os.environ.get('VAS','vassoura_palha'); PAL,MAT,NOI,ASA=[CHAVE=='vassoura_'+k for k in('palha','mata','noite','asa')]
TAB=dict(
 vassoura_palha=dict(pelo=(238,200,120),claro=(250,226,164),crina=(200,152,84),pau=(130,82,58),sela=(196,36,50),manta=(44,62,110),metal=(240,184,62),aco=(86,86,100),brilho=(170,240,50),luz2=(112,178,40),couro=(140,86,58),faixa=(240,226,204)),
 vassoura_mata=dict(pelo=(200,122,68),claro=(226,156,100),crina=(158,86,48),pau=(130,82,58),sela=(34,100,64),manta=(40,82,56),metal=(212,140,84),aco=(86,86,100),brilho=(255,190,40),luz2=(226,134,34),couro=(140,86,58),faixa=(240,226,204),folha=(92,164,62),folha2=(52,118,58),cogu=(206,64,48)),
 vassoura_noite=dict(pelo=(118,96,154),claro=(150,130,190),crina=(80,64,112),pau=(82,72,90),sela=(130,48,170),manta=(66,52,108),metal=PRATA,aco=(86,86,100),brilho=(200,80,255),luz2=(140,56,200),couro=(110,84,96),faixa=(232,224,232),estrela=(255,214,96)),
 vassoura_asa=dict(pelo=(250,240,214),claro=(255,252,240),crina=(236,192,96),pau=(140,86,58),sela=(36,70,180),manta=(38,50,120),metal=(246,190,64),aco=(230,176,60),brilho=(70,170,255),luz2=(42,112,206),couro=(140,86,58),faixa=(240,226,204)))
v=TAB[CHAVE]; CORES={**v,'pau2':esc(v['pau'],.76),'pau3':esc(v['pau'],1.26),'crina2':esc(v['crina'],.74),'sela2':esc(v['sela'],.70),'metal2':esc(v['metal'],.74)}
SELA=.73; YS=-.03; LARGO=1.; K0=1.24; VEL=1.64; G.SELA,G.YS,G.LARGO=SELA,YS,LARGO; PE={'peito':1.}; Z3=A(0,0,1); VC=.47
P3=lambda M,q:(M@np.r_[q,1])[:3]
def altura(f,mo): return (.045 if mo=='corre' else .035)*S(f*TAU)      # a mesma do altoSela no jogo
VOL=[Loft([(.215,.590,.060,.080,.062),(.150,.588,.088,.140,.086),(.040,.580,.084,.156,.088),(-.080,.580,.084,.156,.086),(-.180,.590,.082,.120,.076),(-.235,.600,.050,.062,.052)],['peito'],k=.02,pot=2.4,cap=.4)]
def camadas(p): return [('sela2',lambda P:np.full(len(P),1.),None),('metal',lambda P:np.maximum(P[:,1]-.178,-.200-P[:,1]),None)]
# ---------------------------------------------------------------- cabo
CURV=[(0,.420,.598),(.004,.200,.590),(-.004,-.10,.590),(.006,-.270,.606),(.026,-.420,.624),(.004,-.560,.606),(-.024,-.690,.620),(-.004,-.810,.672)]
PONTA_=dict(vassoura_palha=[(.012,-.905,.760),(.010,-.930,.870),(.0,-.865,.945),(-.012,-.780,.925),(-.014,-.755,.850),(-.006,-.800,.812)],vassoura_mata=[(.016,-.900,.752),(-.004,-.960,.850),(.030,-.960,.950)],vassoura_noite=[(.0,-.880,.720)],vassoura_asa=[(.0,-.885,.730)])[CHAVE]
LC=CURV+PONTA_; RC=([.050,.052,.052,.049,.046,.044,.043,.041]+dict(vassoura_palha=[.039,.037,.035,.033,.030,.024],vassoura_mata=[.037,.030,.018],vassoura_noite=[.036],vassoura_asa=[.036])[CHAVE])
def cabo(p):
    Q,T=curva(LC,3); r=np.interp(T,np.arange(len(RC)),RC); n=len(Q); g=np.random.default_rng(8); r=r*(1+.10*np.array([S(i*2.1)*.6+g.random()*.5-.2 for i in range(n)]))
    for t in(3.6,5.3,7.1): r*=1+.30*np.exp(-((T-t)/.22)**2)      # nos da madeira
    galho(p,Q,r*1.02,r*.98,[('pau','pau','pau3','pau','pau2')[i%5] for i in range(n-1)],PE,(1,0,0),8,(1.07,.90))
    P=lambda t:np.array([np.interp(t,T,Q[:,k]) for k in range(3)])
    for t,a,l,rr in((3.62,70,.066,.024),(5.30,-58,.060,.022),(7.05,48,.050,.019),(4.55,-120,.040,.018)):   # tocos de galho serrados, miolo claro
        o=P(t); d=un(A(S(rad(a)),-.45,Co(rad(a)))); V,F=tubo([o,o+d*(.040+l*.5),o+d*(.040+l)],[rr*1.35,rr*1.05,rr],6); p.poe(V,F,'pau',PE); V,F=tubo([o+d*(.040+l),o+d*(.043+l)],rr*.70,6); p.poe(V,F,'faixa',PE)
    d_=lambda t:un(P(t+.05)-P(t-.05))
    for i,t in enumerate((4.02,4.24,4.46,4.68)):      # tira enrolada onde a mao segura
        o=P(t); d=un(d_(t)+A(.16*(-1)**i,0,.10)); V,F=tubo([o-d*.018,o-d*.012,o+d*.012,o+d*.018],[.047,.056,.056,.047],8); p.poe(V,F,'faixa',PE,(1.,.92)[i%2])
    for t in(3.72,6.35): o=P(t); d=d_(t); V,F=tubo([o-d*.016,o-d*.011,o+d*.011,o+d*.016],[.046,.057,.057,.046],8); p.poe(V,F,'metal',PE,[1.06 if k%2 else .93 for k in range(len(F))])
    return P
def lanterna(p,o,W,k=1.):
    """argola, telhado, vidro facetado, grade e fundo"""
    Z=lambda h:o-Z3*h*k; V,F=tubo([o+A(0,S(a),Co(a))*.017*k-Z3*.012*k for a in(TAU*i/8 for i in range(8))],.0055*k,4,1); p.poe(V,F,'metal',W); t2='aco' if not ASA else 'metal2'
    V,F=tubo([Z(.026),Z(.034),Z(.052),Z(.078),Z(.088)],[.010*k,.022*k,.030*k,.066*k,.060*k],6); p.poe(V,F,t2,W,[1.08 if i%2 else .92 for i in range(len(F))]); V,F=tubo([Z(.086),Z(.120),Z(.172),Z(.190)],[.040*k,.050*k,.043*k,.034*k],6); p.poe(V,F,['brilho' if i%3 else 'luz2' for i in range(len(F))],W)
    for i in range(6): a=TAU*i/6; c=A(Co(a),S(a),0); V,F=tubo([Z(.084)+c*.053*k,Z(.125)+c*.059*k,Z(.192)+c*.048*k],.0062*k,4); p.poe(V,F,t2,W)
    V,F=tubo([Z(.186),Z(.194),Z(.208),Z(.226)],[.050*k,.054*k,.044*k,.012*k],6); p.poe(V,F,t2,W,[1.05 if i%2 else .92 for i in range(len(F))]); V,F=tubo([Z(.222),Z(.244)],[.010*k,.004*k],5); p.poe(V,F,'metal',W)
# ---------------------------------------------------------------- piacava
ZP=.598; RT=lambda t:np.interp(t,(0,.10,.26,.34,.55,.80,1.),(.074,.098,.112,.118,.158,.172,.158))
def palhas(p):
    y0=.395; CE={'cerda':1.}; n=10
    R=[[A(Co(a)*q,y,ZP+S(a)*q) for a in(TAU*(k+.5)/n for k in range(n))] for y,q in((.36,.070),(.46,.088),(.60,.100),(.74,.128),(.88,.120),(.98,.060))]; V,F=grade(R,1); F.append(tuple(range(5*n,6*n))); p.poe(V,vira(V,F,A(0,.65,ZP)),'crina2',CE)      # miolo escuro
    def fio_(a,t0,l,rk,w,e,cl,mole,abre=0.,nn=7,tom=1.,cur=0.):
        u=np.linspace(0,1,nn); t=t0+l*u; d=A(S(a),0,Co(a)); la=A(Co(a),0,-S(a)); rr=RT(np.minimum(t/.66,1.))*rk+abre*u**2; P=A(0,y0,ZP)+A(0,1,0)*t[:,None]+d*rr[:,None]+la*(cur*u**2)[:,None]; N=np.tile(d,(nn,1)); L=np.tile(la,(nn,1)); Kk,F=mecha(w,e,nn,(.62,.90,1.05,1.05,.90,.10),0); V=veste(Kk,P,L,N); f=F[1+4]
        if np.dot(np.cross(V[f[1]]-V[f[0]],V[f[2]]-V[f[0]]),d)<0: F=[x[::-1] for x in F]
        a_,b_=p.poe(V,F,cl,CE,tom); p.mec.append(dict(a=a_,b=b_,K=Kk,P=P,L=L,N=N,lon=l,mole=mole,fase=1.1*S(a)+.6*Co(2*a),ba=0.))
    g=np.random.default_rng(3); cs=dict(vassoura_palha=('pelo','claro','pelo','crina'),vassoura_mata=('pelo','crina','claro','pelo'),vassoura_noite=('pelo','claro','crina','pelo'),vassoura_asa=('crina','claro','crina','pelo'))[CHAVE]
    for k in range(13): a=TAU*(k+.3)/13; fio_(a,.02,.70+.10*g.random(),.52,.040,.017,cs[(k*3+1)%4],.085,-.02,7,(1.,.93)[k%2],.03*(g.random()-.5))      # meio, mais comprida
    for k in range(9): a=TAU*(k+.1)/9; fio_(a,.10,.56+.12*g.random(),.24,.044,.018,cs[(k*2+1)%4],.07,0.,6,(.97,.90)[k%2],.03*(g.random()-.5))
    for k in range(12): a=TAU*(k+.7)/12; fio_(a,.06,.60+.12*g.random(),.76,.042,.018,cs[(k*3+2)%4],.085,0.,6,(.98,.91)[k%2],.04*(g.random()-.5))
    for k in range(17): a=TAU*k/17; fio_(a,-.005,.56+.13*g.random(),1.,.036,.019,cs[k%4],.10,.018*g.random(),7,(1.03,.94,1.)[k%3],.05*(g.random()-.5))
    for k in range(13): a=TAU*(k+.5)/13; fio_(a,-.01,.34+.13*g.random(),1.07,.034,.016,cs[(k+2)%4],.06,.018+.016*g.random(),6,(1.05,.97)[k%2],.03*(g.random()-.5))
    for k in range(5): a=TAU*(k+.2)/5+.4; fio_(a,.20,.50+.08*g.random(),.95,.015,.010,cs[1],.16,.055+.02*g.random(),6,1.,.07*(g.random()-.5))      # fios soltos
    # gola de pano, aneis e cordas
    def aro(y,r,l,cl,W=PE,m=12,c=.88): V,F=tubo([(0,y-l,ZP),(0,y-l*.7,ZP),(0,y+l*.7,ZP),(0,y+l,ZP)],[r*c,r,r,r*c],m); p.poe(V,F,cl,W,[1.06 if k%2 else .92 for k in range(len(F))])
    V,F=tubo([(0,.235,ZP),(0,.262,ZP),(0,.330,ZP),(0,.395,ZP),(0,.432,ZP)],[.062,.084,.094,.112,.112],10); p.poe(V,F,'manta',PE,[1.06 if k%2 else .92 for k in range(len(F))]); aro(.262,.096,.014,'metal'); aro(.424,.126,.017,'metal')
    for k in range(5): a=TAU*(k+.5)/5+(.0); q=A(Co(a)*.101,.335,ZP+S(a)*.101); nn=A(Co(a),-.10,S(a)); botao(p,q,nn,.018,'metal',PE)
    for y,r in((.530,.139),(.556,.143),(.582,.147)): aro(y,r,.0125,'faixa' if not NOI else 'metal',CE,12,.93)
    q=A(0,.556,ZP+.150); V,F=caixa6(q+A(0,0,.006),(.016,0,0),(0,.017,0),(0,0,.013)); p.poe(V,F,'faixa' if not NOI else 'metal',CE)
    for x,yy,l in((1,-.25,.075),(-1,-.25,.075),(.55,1,.085),(-.55,1,.085)): folha(p,q+A(0,0,.006),(x,yy,.25),(0,0,1),l,.022,'faixa' if not NOI else 'metal',CE,.35)
    for k in range(7):      # bicos da gola por cima da palha
        a=TAU*(k+.5)/7; d=A(S(a),0,Co(a)); folha(p,A(0,.425,ZP)+d*.118,A(0,1,0)+d*.20,d,.115,.040,'metal' if not MAT else 'folha2',CE,.06,1.)
    if MAT:
        for k in range(11): a=TAU*k/11+.2; d=A(S(a),0,Co(a)); t=.60+.24*((k*5)%7)/7; folha(p,A(0,t+.06,ZP)+d*(RT((t-.33)/.66)*1.0+.012),A(S(a)*.5+.3*S(k*2.),1,Co(a)*.5+.1),d,.100,.036,('folha','folha2')[k%2],CE,.20,1.)
    if NOI:
        for a,t,r in((.55,.64,.036),(-.8,.74,.030),(-.1,.80,.040),(1.5,.72,.028),(-1.7,.66,.032),(2.6,.70,.030)): d=A(S(a),0,Co(a)); estrela(p,A(0,t,ZP)+d*(RT((t-.395)/.66)+.022),d,r,'estrela',CE)
def estrela(p,o,n,r,cl,W,gi=.2,up=None,e=.34):
    """estrela de cinco pontas em telhado, dos dois lados"""
    n=un(n); u=un(np.cross(n,Z3 if abs(n[2])<.9 else A(0,1,0))); w=np.cross(u,n); V=[o+(u*S(a)+w*Co(a))*(r if k%2==0 else r*.46) for k,a in((k,TAU*k/10+gi) for k in range(10))]+[o+n*r*e,o-n*r*e]; F=[(k,(k+1)%10,10) for k in range(10)]+[(k,(k+1)%10,11) for k in range(10)]; p.poe(V,vira(V,F,o),cl,W,[1.08 if k%2 else .90 for k in range(20)])
# ---------------------------------------------------------------- selim e arreio
def arreio(p):
    sela(p,.92,1,alto=1.25,C=('sela','sela2','metal'))
    for y in(-.155,.150): anel_c(p,(0,y,.580),[A(S(a),0,Co(a)) for a in np.linspace(0,TAU,14,endpoint=False)],(0,1,0),.026,'couro',.008,1,PE)
    for s in(-1,1):
        # corrimao de metal do arcao da frente ate atras, com joia
        R=curva([(s*.044,-.170,.800),(s*.100,-.205,.680),(s*.128,-.120,.520),(s*.130,.040,.488),(s*.124,.160,.540),(s*.084,.238,.625)],2)[0]; V,F=tubo(R,.0125,6); p.poe(V,F,'metal',PE); joia(p,A(s*.118,.150,.548),(s,.25,.0),.030,PE,1.2,'brilho')
        # flamula
        ys=np.linspace(.085,.190,4); saia(p,s,ys,100,np.array([.20,.265,.265,.20]),C=('manta' if not PAL else 'sela','metal'),seg=3,off=.020,orla=.030,bicos=0,flare=.045,fase=.5*s,vento=1.)
        q=A(s*.122,-.235,.628); W={'pend':1.}; pingente(p,q,W,'sela' if not PAL else 'manta',1.35)
    o=A(0,.184,.712); rolo(p,o,(1,0,0),.120,.042,'manta',(-.5,.5),PE,'couro','faixa')
# ---------------------------------------------------------------- o que so cada chave tem
HL=dict(vassoura_palha=A(.012,-.925,.720),vassoura_mata=A(-.012,-.985,.800),vassoura_noite=A(0,-.800,.620),vassoura_asa=A(0,-.800,.622))[CHAVE]      # gancho da lanterna
def enfeites(p,P):
    W={'lant':1.}; o=HL-Z3*.060; V,F=tubo([HL+Z3*.030,HL-Z3*.010,HL-Z3*.050],.0070,5); p.poe(V,F,'metal',PE); lanterna(p,o,W,1.12)
    if PAL:
        # espigas e girassol presos na gola
        for s in(-1,1):
            for j,(dx,dz) in enumerate(((.55,.35),(.25,.60))):
                a=A(s*.070,.300,.690); d=un(A(s*dx,.65,dz)); b=a+d*.150; V,F=tubo([a,b],.008,4); p.poe(V,F,'crina',PE)
                for k in range(4):
                    for m in(-1,1): folha(p,b+d*(.026*k-.02),d+un(np.cross(d,Z3))*m*.55,un(np.cross(d,Z3))*m+Z3*.3,.046,.015,'metal' if k%2 else 'claro',PE,.1)
                folha(p,b+d*.080,d,Z3,.055,.014,'claro',PE,.05)
        q=A(0,.318,.700); flor(p,q,(0,-.35,1),.066,'metal','couro',PE,8)
        for s in(-1,1): q=A(s*.094,.330,.640); flor(p,q,(s,-.2,.5),.040,'faixa','metal',PE,6)
    if MAT:
        # galhada com folhas, trepadeira no cabo, cogumelos
        for a,b,c,r in(((-.004,-.950,.840),(-.120,-.985,.900),(-.170,-1.000,1.010),.022),((.010,-.935,.800),(.120,-.960,.830),(.200,-.950,.920),.021),((-.110,-.980,.890),(-.170,-.960,.900),(-.235,-.930,.950),.013),((.130,-.955,.845),(.150,-1.000,.910),(.140,-1.040,.980),.012)):
            B_=bez(a,b,c,5); V,F=tubo(B_,r*(1-np.linspace(0,1,5)*.72),6); p.poe(V,F,['pau' if i%2 else 'pau3' for i in range(len(F))],PE)
        for o,d,l,c in(((-.170,-1.,1.0),(-.5,-.1,1),.120,0),((-.165,-.998,.985),(.5,.4,.9),.105,1),((-.235,-.93,.945),(-1,.3,.3),.110,0),((-.220,-.94,.935),(-.4,.5,1),.090,1),((.200,-.95,.915),(.7,0,.9),.120,0),((.190,-.95,.905),(1,.4,-.1),.100,1),((.140,-1.04,.975),(.1,-.5,1),.105,0),((.030,-.96,.945),(.1,-.2,1),.120,1),((.026,-.96,.935),(-.5,.5,.9),.100,0),((.030,-.96,.93),(.6,.4,.7),.095,0),((-.07,-.97,.875),(-.3,.6,.6),.085,1),((.09,-.95,.825),(.2,.7,.5),.085,0)): folha(p,A(*o),d,un(A(0,.6,.8)),l*1.22,.044,('folha','folha2')[c],PE,.22)
        V3_=[]; 
        for t in np.linspace(3.9,8.4,26): a=t*3.4; r=float(np.interp(t,np.arange(len(RC)),RC))+.012; V3_.append(P(t)+A(S(a)*r,0,Co(a)*r))
        V,F=tubo(V3_,.0095,5); p.poe(V,F,'folha2',PE)
        for i in range(1,26,3): o=V3_[i]; c=P(np.linspace(3.9,8.4,26)[i]); n_=un(o-c); folha(p,o,n_*.8+A(.2*S(i),-.6 if i%2 else .6,.2),n_,.070,.026,('folha','folha2')[(i//3)%2],PE,.22)
        for t,a,k in((3.45,-18,1.),(3.78,26,.72),(5.05,-30,.85),(5.95,20,1.05),(6.22,-26,.66)):
            o=P(t)+A(S(rad(a)),0,Co(rad(a)))*.040; d=un(A(S(rad(a))*.8,-.12,1)); V,F=tubo([o,o+d*.040*k,o+d*.056*k],[.015*k,.011*k,.012*k],6); p.poe(V,F,'faixa',PE); h=o+d*.050*k; V,F=tubo([h-d*.006*k,h,h+d*.022*k,h+d*.038*k],[.026*k,.044*k,.034*k,.012*k],7); p.poe(V,F,['faixa']*7+['cogu']*14+['faixa','cogu'],PE,[1.06 if i%2 else .92 for i in range(23)]); x=un(np.cross(d,(0,1,0))); y=np.cross(d,x)
            for b in(.3,2.3,4.4): q=h+d*.024*k+(x*Co(b)+y*S(b))*.030*k; botao(p,q,(x*Co(b)+y*S(b))*.8+d,.0095*k,'faixa',PE)
        for s in(-1,1): flor(p,A(s*.088,.332,.668),(s,-.3,.7),.044,'faixa','brilho',PE,6)
    if NOI:
        # lua crescente na ponta, estrela pendurada no meio, correntinhas
        c=A(0,-.985,.800); n=18; R=[]
        for i in range(n+1):
            u=i/n; a=rad(-62+u*284)+rad(180-80); w=.058*S(math.pi*u)**.8+.002; d=A(0,-Co(a),S(a)); m=c+d*(.150-w*.9); R.append([m+d*w+A(.006,0,0),m+A(.030*S(math.pi*u)+.002,0,0),m-d*w+A(.006,0,0),m-d*w-A(.006,0,0),m-A(.030*S(math.pi*u)+.002,0,0),m+d*w-A(.006,0,0)])
        V,F=grade(R,1); f=F[9*6]; q=V[list(f)].mean(0)-np.array(R[9]).mean(0)
        if np.dot(np.cross(V[f[1]]-V[f[0]],V[f[2]]-V[f[0]]),q)<0: F=[x[::-1] for x in F]
        p.poe(V,F,['metal' if j in(0,1,2,3,4) else 'metal2' for i in range(n) for j in range(6)],PE,[(1.08,.90,.85,.90,1.08,1.)[j] for i in range(n) for j in range(6)]); V,F=tubo([P(8)-A(0,-.03,0),c+A(0,.085,-.055),c+A(0,.120,-.062)][:2],[.046,.030],8); p.poe(V,F,'metal2',PE)
        h=c+A(0,.005,.070); V,F=tubo([h+A(0,-.0,.060),h],.0045,4); p.poe(V,F,'metal',PE); estrela(p,c+A(0,.005,.010),(1,0,0),.062,'estrela',PE,0.,e=.30)
        for s in(-1,1):
            for j,(y,l) in enumerate(((-.300,.090),(-.390,.125),(-.480,.080))): q=P(np.interp(-y,(.27,.42,.56),(3,4,5)))+A(s*.050,0,-.020); V,F=tubo([q,q-Z3*l],.0042,4); p.poe(V,F,'metal',{'pend':1.}); estrela(p,q-Z3*(l+.024),(s,-.2,0),.030,'estrela' if j%2==0 else 'metal',{'pend':1.},0.)
        for a,t in((-.9,.305),(.9,.305)): estrela(p,A(S(a)*.108,t+.02,ZP+Co(a)*.108),(S(a),-.1,Co(a)),.040,'estrela',PE,0.)
    if ASA:
        # ponteira: cabeca de passaro de ouro com crista e joia, e as asas que batem
        V,F=tubo([(0,-.855,.700),(0,-.885,.735),(0,-.915,.790),(0,-.940,.850),(0,-.975,.890),(0,-1.020,.895),(0,-1.050,.880)],[.048,.056,.046,.050,.058,.044,.026],8); p.poe(V,F,['metal' if (i//8)%2 or i>24 else 'metal2' for i in range(len(F))],PE,[1.07 if i%2 else .92 for i in range(len(F))])
        espinho(p,(0,-1.035,.886),(0,-1.120,.815),.030,'metal2',PE,6,curva=(0,-1.120,.895),ponta=.06)
        for s in(-1,1):
            joia(p,A(s*.046,-.985,.902),(s,-.3,.25),.015,PE,1.,'brilho')
            for j,(z_,l) in enumerate(((.925,.130),(.900,.115),(.868,.100))): folha(p,A(s*.030,-.965+.012*j,z_),(s*(.25+.22*j),.95,.55-.28*j),(s,0,.4),l,.026,('claro','metal','pelo')[j],PE,.10)
        folha(p,A(0,-.985,.930),(0,.75,.75),(0,-.7,.7),.150,.030,'claro',PE,.12); joia(p,A(0,-.945,.800),(0,-1,-.15),.024,PE,1.25,'brilho')
        cor=dict(prim='claro',prim2='crina',sec='claro',sec2='crina',cob='pelo',cob2='crina',med='metal',med2='metal',peq='metal',baixo='pelo',baixo2='crina',braco='metal')
        for s in(-1,1):
            def raiz(B,s=s): q=A(s*.100,.165,.640); return P3(B['peito'],q) if B else q
            def par(f,mo,s=s):
                w=TAU*f
                if mo=='corre': return dict(a1=30+30*S(w+2.),a2=14+36*S(w+1.5),a3=4+42*S(w+1.),fe=.16-.16*Co(w+.5),tw=8+10*Co(w+.4),sw=16,arc=-.05-.10*Co(w+.2),bal=0,k=VC)
                return dict(a1=34+7*S(w+2.),a2=26+9*S(w+1.5),a3=18+11*S(w+1.),fe=.34,tw=10,sw=18,arc=-.06,bal=0,k=VC)
            asa_pena(p,s,raiz,par,cor)
def monta(det=1.):
    p,nf=corpo(PecasQ,VOL,420,None,'/home/claude/mont6/cache_vassoura'); P=cabo(p); arreio(p); palhas(p); enfeites(p,P); p.fecha(); p.recorta(nf,camadas(p),.011); return p
# ================================================================= MOVIMENTO
def pose(f,mo):
    c=mo=='corre'; w=TAU*f; b=altura(f,mo); B={}; k=1. if c else .55
    pit=(-3.0 if c else 0)+4.2*k*Co(w-.1); rol=3.0*k*S(w+.9); yaw=1.8*k*S(w-.4)      # nariz sobe antes do corpo subir
    B['peito']=tr((0,0,b))@em((0,YS,SELA),rx(-pit)@ry(rol)@rz(yaw)); B['cerda']=B['peito']@em((0,.400,ZP),rx((3.5 if c else 0)+4.5*k*Co(w-1.1))@rz(-3.8*k*S(w-1.2))@ry(-rol*.7))
    sw=(20+9*S(w-1.0)) if c else 7*S(w-.9); B['lant']=B['peito']@em(HL-Z3*.060,rx(pit+sw)@ry(-rol*.9+(5 if c else 3)*S(w-1.3))); B['pend']=B['peito']@em((0,-.30,.610),rx((pit+(13+7*S(w-1.6)) if c else pit+4*S(w-1.2))*.9)); B['_resp']=1.; return B,{}
G.pose=pose
FOTO=(216,.66); m_='corre'; VISTAS=[(.06,m_,90,4,3.25,(-.02,0,.80)),(.06,m_,0,8,2.3,(0,0,.86)),(.06,m_,48,14,3.1,(0,0,.78)),(.06,m_,180,16,2.3,(0,0,.86)),(.06,m_,222,22,3.1,(0,0,.78)),(.06,m_,45,40,3.1,(0,0,.72))]; VTAM=(700,460,3)
ANIM=[(f,m,90,4,2.9,(0,0,.72)) for f,m in lista()[:8]]+[(f,m,45,40,2.8,(0,0,.5)) for f,m in lista()[:8:2]]; ATAM=(520,340,4)
CABV=[(0,'para',90,4,1.2,(1.05,0,.92)),(0,'para',45,25,1.2,(.72,0,.60)),(0,'para',230,25,1.5,(-.65,0,.55))]
