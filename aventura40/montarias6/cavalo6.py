"""CAVALO: volumes, arreio, mechas e movimento (galope e parado). Usa base6.py."""
from base6 import *
S,Co=math.sin,math.cos
CORES=dict(pelo=(214,138,66),pelo2=(176,102,48),claro=(236,178,104),pata=(150,84,44),focinho=(74,58,62),narina=(38,28,34),olho=(34,22,22),brilho_olho=(255,250,240),orelha=(120,74,60),meia=(244,234,214),crina=(255,243,212),crina2=(214,176,122),casco=(104,92,96),sela=(126,72,44),sela2=(88,50,36),manta=(152,48,44),barra=(232,190,104),couro=(96,56,38),metal=(222,178,84))
SELA=.765; YS=-.03          # altura do assento e lugar do cavaleiro (iguais aos do jogo)
# --- juntas em descanso (y,z)
FR=dict(esc=(-.205,.735),omb=(-.362,.575),cot=(-.245,.465),joe=(-.262,.255),bol=(-.256,.092),cor=(-.292,.038)); XF=.092
TR=dict(qua=(.285,.635),sol=(.222,.480),jar=(.390,.305),bol=(.371,.098),cor=(.333,.038)); XT=.098
CASCO=1.24; PONTA_F=(-.292-.056*CASCO,0.); PONTA_T=(.333-.056*CASCO,0.)
PEITO={'peito':1.}
VOL=[
 # tronco: das nadegas ao peito
 Loft([(.445,.625,.03,.07,.05),(.40,.63,.095,.095,.095),(.31,.632,.138,.115,.134),(.20,.625,.137,.130,.144),(.08,.615,.112,.160,.143),(-.04,.605,.112,.186,.152),(-.15,.60,.150,.196,.146),(-.24,.60,.188,.192,.126),(-.33,.60,.155,.165,.112),(-.40,.585,.08,.105,.085)],['garupa',(2.6,1.,'lombo'),(3.9,1.,'peito')],k=.03,pot=2.15,cap=.5),
 Loft([(-.02,.66,.052,.06,.05),(-.15,.70,.075,.06,.042),(-.235,.715,.082,.06,.036),(-.32,.72,.07,.06,.04)],['peito'],k=.05,pot=2),                                   # cernelha
 # pescoco: crista (frente/cima) e garganta
 Loft([(-.235,.655,.13,.165,.104),(-.345,.755,.125,.140,.088),(-.440,.875,.112,.100,.066),(-.510,.985,.088,.074,.054),(-.548,1.055,.055,.056,.048)],['peito',(.75,1.1,'pesc1'),(2.1,1.1,'pesc2'),(3.45,.7,'cabeca')],k=.035,pot=2.1,cap=.6),
 # cabeca em cunha
 Loft([(-.528,1.075,.03,.04,.044),(-.575,1.045,.047,.075,.057),(-.632,.982,.046,.098,.060),(-.690,.905,.041,.066,.043),(-.742,.835,.037,.044,.036),(-.782,.782,.037,.040,.041),(-.806,.745,.024,.028,.032)],['cabeca'],k=.02,pot=2.5,cap=.55),
 Elip((.041,-.583,.972),(.022,.058,.066),{'cabeca':1},giro=-35,k=.012),        # ganacha
 Loft([(-.590,1.030,.012,.014,.014,.050),(-.640,.970,.011,.012,.012,.050),(-.700,.895,.008,.008,.008,.036)],['cabeca'],k=.012),   # crista da face
 Elip((.050,-.600,1.040),(.017,.026,.014),{'cabeca':1},giro=-40,k=.012),       # arco do olho
 Elip((.033,-.796,.785),(.015,.021,.024),{'cabeca':1},giro=-45,k=.012),        # narina
 Elip((.0,-.776,.738),(.028,.026,.018),{'cabeca':1},giro=-20,k=.012),          # beico de baixo
 Elip((.066,-.675,.925),(.02,.05,.016),tira=1,giro=-48,k=.02),                 # cova da face
 # ombro inclinado, triceps, peitoral
 Loft([(-.200,.725,.05,.055,.026,.082),(-.275,.660,.062,.070,.040,.100),(-.352,.580,.050,.058,.046,.098)],['escap#'],k=.014,pot=2.2),
 Elip((.106,-.235,.545),(.050,.078,.088),{'umero#':.62,'peito':.38},giro=30,k=.014),
 Elip((.050,-.395,.545),(.050,.046,.078),{'peito':.75,'umero#':.25},giro=-12,k=.018),
 Elip((.0,-.452,.53),(.010,.030,.08),tira=1,k=.03),
 # perna da frente
 Loft([(-.315,.560,.05,.075,.045,.092),(-.262,.468,.056,.066,.047,XF),(-.262,.400,.051,.050,.043,XF),(-.263,.320,.036,.036,.034,XF),(-.262,.258,.038,.033,.035,XF),(-.259,.215,.027,.030,.025,XF),(-.257,.150,.024,.030,.0225,XF),(-.256,.094,.030,.035,.030,XF),(-.274,.062,.026,.027,.026,XF),(-.292,.034,.034,.034,.034,XF)],['umero#',(.75,1.,'antebr#'),(4.05,.75,'canela#'),(7.05,.7,'quart#')],k=.025,pot=2.4,cap=.4),
 # traseira: gluteo, coxa, nadega
 Elip((.080,.270,.668),(.084,.145,.092),{'garupa':.75,'coxa#':.25},giro=-14,k=.018),
 Loft([(.300,.660,.10,.10,.05,.095),(.265,.565,.100,.100,.056,.106),(.243,.480,.066,.105,.055,.106),(.282,.410,.052,.068,.047,.102),(.340,.350,.037,.043,.034,XT),(.385,.298,.036,.043,.034,XT),(.386,.225,.029,.033,.027,XT),(.378,.152,.026,.031,.0245,XT),(.371,.099,.031,.036,.031,XT),(.352,.064,.027,.028,.027,XT),(.333,.034,.035,.035,.035,XT)],['garupa',(.75,1.3,'coxa#'),(2.35,1.,'gaskin#'),(5.,.8,'metat#'),(8.05,.7,'quartt#')],k=.03,pot=2.3,cap=.45),
 Elip((.094,.362,.565),(.050,.064,.118),{'coxa#':.65,'garupa':.35},giro=14,k=.016),
 Elip((.098,.419,.325),(.014,.022,.030),{'metat#':1.},giro=-20,k=.02),        # ponta do jarrete
 Elip((.150,.145,.625),(.024,.050,.080),tira=1,giro=20,k=.05),                # flanco
 Elip((.128,-.175,.665),(.010,.016,.10),tira=1,giro=28,k=.03),                # sulco atras da espadua
 Elip((.120,-.375,.700),(.014,.018,.085),tira=1,giro=-38,k=.03),              # sulco pescoco-ombro
]
# robustez (o cavaleiro do jogo e largo): engrossa pescoco e membros na tabela; largura geral e cabeca entram nos ossos
LARGO,CABECA=1.20,1.09
def engorda(v,i0,fr,w): v.S[:,2:4]*=1+(fr-1)*sm((v.T-i0)/1.)[:,None]; v.S[:,4]*=1+(w-1)*sm((v.T-i0)/1.); m=v.S[:,2:5].max(); v.lo=np.minimum(v.lo,np.r_[v.S[:,5].min()-m,v.S[:,:2].min(0)-m]); v.hi=np.maximum(v.hi,np.r_[v.S[:,5].max()+m,v.S[:,:2].max(0)+m])
for v in VOL:
    if isinstance(v,Loft):
        if 'antebr#' in str(v.ossos): engorda(v,.8,1.27,1.07)
        elif 'gaskin#' in str(v.ossos): engorda(v,1.8,1.27,1.07)
        elif 'pesc1' in str(v.ossos): engorda(v,-1,1.12,1.04)
        elif 'garupa' in str(v.ossos): v.S[:,3]*=1.05   # tronco mais fundo
def ondedetalhe(P):
    cab=sm((-.50-P[:,1])/.06)*sm((P[:,2]-.70)/.05); pe=sm((.33-P[:,2])/.08); return np.maximum(cab*.96,pe*.35)
def monta(det=1.,vol=None,pinta=None,veste_=None):
    """vol: outra anatomia; pinta(classe,|x|,y,z,n,hs,fr): troca a classe da face; veste_(p): arreio, crina e enfeites da variante"""
    c=Corpo(vol or VOL); V,F=c.malha(.0072,int(2150*det),ondedetalhe,sig=.48,it=24,cache='/home/claude/mont6/cache'); p=Pecas(c)
    # corta a malha onde a cor muda, para a borda sair reta
    bm=bmesh.new(); vs=[bm.verts.new(q) for q in V]; [bm.faces.new([vs[i] for i in f]) for f in F]
    def corta(co,no,reg): g=[f for f in bm.faces if reg(f.calc_center_median())]; e={x for f in g for x in f.edges}; v={x for f in g for x in f.verts}; bmesh.ops.bisect_plane(bm,geom=list(v)+list(e)+g,plane_co=co,plane_no=no)
    hd=A(0,-.66,-.75); hd/=np.linalg.norm(hd); foc=A(0,-.742,.835); corta(foc,hd,lambda q:q.y<-.6 and q.z>.6)
    for s in(-1,1): corta((0,-.60,1.06),(1,0,.0),lambda q:0); corta((s*.017,0,0),(1,0,0),lambda q:q.y<-.57 and q.z>.7 and q.x*s>0 and (q.y+.62)*.75-(q.z-1.)*.66<.02)
    for y0,z in((-1,.165),(1,.200)):
        for s in(-1,1): corta((0,0,z),(0,0,1),lambda q:q.y*y0>0 and q.x*s>0 and q.z<.32 and abs(q.y)>.1)
    corta((0,0,.036),(0,0,1),lambda q:q.z<.1)
    bmesh.ops.delete(bm,geom=[f for f in bm.faces if f.calc_center_median().z<.036],context='FACES'); bmesh.ops.triangulate(bm,faces=[f for f in bm.faces if len(f.verts)>4]); bm.verts.index_update(); bm.normal_update()
    V=np.array([v.co for v in bm.verts]); F=[tuple(v.index for v in f.verts) for f in bm.faces]; C=[]; T=[]
    for f in bm.faces:
        q=f.calc_center_median(); n=f.normal; x,y,z=q; ax=abs(x); m='pelo'; t=1.; emc=y<-.52 and z>.70
        hs=(A(0,y,z)-foc)@hd; fr=(y+.742)*-.75+(z-.835)*.66   # ao longo da cabeca; distancia para a frente da face
        if emc:
            if hs>0: m='focinho'
            elif ax<.017 and fr>.012 and hs>-.30: m='meia'
            elif n.z<-.45: m='pelo2'
            elif ax<.05 and fr>.03: m='claro'
        elif z<.34 and abs(y)>.1:
            tras=y>0
            if tras and z<.200 or (not tras and x>0 and z<.165): m='meia'
            elif z<.255 if not tras else z<.27: m='pata'
            else: m='pelo2' if n.z<-.2 else 'pelo'
        else:
            if n.z<-.50 or (z<.47 and n.z<-.25): m='pelo2'
            elif n.z>.80 and y>.02: m='claro'
            elif ax<.055 and z<.56 and abs(y)<.34: m='pelo2'
            elif y>.40 and ax<.05: m='pelo2'
        if pinta: m=pinta(m,ax,y,z,n,hs if emc else None,fr)
        C.append(m); T.append(t)
    # tom por plano: leve variacao fixa, como pincelada de cada face
    g=np.random.default_rng(5); V_=V; T=[t*(1+.028*(g.random()-.5)*2) for t in T]; p.poe(V,F,C,None,T); p.V0=V; bm.free()
    p.pan=[]; (veste_ or (lambda p:(cabeca(p),cascos(p),arreio(p),mechas(p))))(p); p.fecha(); return p
# ---------------------------------------------------------------- cabeca
def cabeca(p):
    K={'cabeca':1.}; c=p.c; t=BVHTree.FromPolygons([tuple(v) for v in p.V[0]],p.F)
    def cola(q,n,e=.002): h=t.ray_cast(Vector(q+n*.03),Vector(-n),.08); return np.array(h[0])+n*e if h[0] is not None else q
    for s in(-1,1):
        # olho: amendoa facetada com palpebra escura e ponto de luz
        o=c.raio((0,-.606,1.018),(s,-.18,.06),-.001)[0]; n=A(s*.93,-.30,.12); n/=np.linalg.norm(n); u=A(0,-.66,-.75); u-=n*(u@n); u/=np.linalg.norm(u); w=np.cross(n,u); w*=np.sign(w[2]); pt=[(-.021,.001),(-.011,.012),(.006,.0125),(.019,.001),(.008,-.010),(-.010,-.010)]
        R=[[o+u*a*1.35+w*b*1.45-n*.006 for a,b in pt],[o+u*a*1.12+w*b*1.15+n*.007 for a,b in pt],[o+u*a*.72+w*b*.72+n*.012 for a,b in pt]]; V,F=grade(R,1); F.append(tuple(range(12,18))); p.poe(V,F,['pelo2']*6+['olho']*7,K)
        b=o+u*-.003+w*.0045+n*.0125; V,F=caixa6(b,u*.0042,w*.0036,n*.002); p.poe(V,F,'brilho_olho',K)
        # narina
        o=c.raio((0,-.768,.792),(s,-.50,.10),0)[0]; n=c.normal(o[None])[0]; u=A(0,-.45,.8); u-=n*(u@n); u/=np.linalg.norm(u); w=np.cross(n,u); V=[cola(o+u*a+w*b*s,n) for a,b in((-.012,.0),(-.004,.007),(.010,.005),(.012,-.002),(.0,-.006))]; p.poe(V,[(0,1,2,3,4)],'narina',K)
        # boca: risco escuro no lado do beico
        P=[c.raio((0,y,z),(s,-.1,-.05),.0)[0] for y,z in((-.803,.757),(-.782,.762),(-.755,.775))]; N=c.normal(np.array(P)); V=[]; [V.extend([cola(q+A(0,-.3,.9)*d,n) for d in(-.0035,.0035)]) for q,n in zip(P,N)]; p.poe(V,[(0,1,3,2),(2,3,5,4)],'narina',K)
        # orelha em concha: fora no pelo, dentro escura
        b=A(s*.034,-.545,1.098); ei=A(s*.30,-.10,1.); ei/=np.linalg.norm(ei); fr=A(s*.35,-1,.05); fr-=ei*(fr@ei); fr/=np.linalg.norm(fr); la=np.cross(ei,fr); H=.112; R=[]
        for h,w_,t_ in((-.02,.022,.020),(.28,.031,.024),(.62,.025,.018),(.86,.012,.009)): R.append([b+ei*H*h+la*w_*a+fr*t_*q for a,q in((-.75,.75),(-1,-.1),(-.45,-.95),(.45,-.95),(1,-.1),(.75,.75),(.0,-.25))])
        V,F=grade(R,1); C=['pelo','pelo2','pelo2','pelo2','pelo','orelha','orelha']*3; n0=len(V); V=np.vstack([V,[b+ei*H*1.03]]); m=21; F+=[(m+j,m+(j+1)%7,n0) for j in range(7)]; C+=['pelo','pelo2','pelo2','pelo2','pelo','orelha','orelha']; p.poe(V,F,C,{'orelha'+('E' if s>0 else 'D'):1.})
def cascos(p):
    """casco com pinça inclinada, talao e coroa; mais o pelo comprido do boleto"""
    for s in(-1,1):
        for J,X,os_,cn in((FR,XF,'cascof','canela'),(TR,XT,'cascot','metat')):
            y0=J['cor'][0]; L='E' if s>0 else 'D'; R=[]
            for z,fr,ba,w in((.0,-.056,.040,.047),(.012,-.054,.040,.047),(.040,-.036,.036,.039),(.047,-.032,.034,.036)):
                R.append([(s*X+w*1.12*a,y0+(fr*CASCO if b<0 else ba*1.28)*abs(b),z) for a,b in((-.42,-1),(.42,-1),(.95,-.42),(1,.35),(.55,1),(-.55,1),(-1,.35),(-.95,-.42))])
            V,F=grade(R,1); F+=[tuple(range(8))[::-1],tuple(range(24,32))]; p.poe(V,F,['casco']*16+['pelo2']*8+['casco','pelo2'],{os_+L:1.},[.86]*8+[1.]*16+[.8,1.])
            # franja curta: 5 blocos atras do boleto
            by,bz=J['bol']; qn='quart' if J is FR else 'quartt'; cl='meia' if (J is TR or s>0) else 'pata'
            for i,a in enumerate((-62,0,62)):
                d=A(S(rad(a)),Co(rad(a)),0); t=A(Co(rad(a)),-S(rad(a)),0); b=A(s*X,by+.002,bz+.026)+d*.032; l=.058 if a else .068; P=np.array([b,b+d*.020-A(0,0,l*.45),b+d*.024-A(0,0,l)]); Kk,F=mecha(.022,.009,3,(1.,.95,.35)); V=veste(Kk,P,np.tile(t,(3,1)),np.tile(d,(3,1))); p.poe(V,F,cl,{cn+L:.45,qn+L:.55},.94 if i%2 else 1.)
# ---------------------------------------------------------------- arreio
def anel_c(p,o,ds,L,larg,cl,esp=.007,fecha=0,W=None,off=.0,o2=None):
    """correia projetada no corpo: raios de o nas direcoes ds"""
    O=np.array(o2 if o2 is not None else [o]*len(ds),float); P=p.c.raio(O,ds,off); N=p.c.normal(P); V,F=fita(P,N,[L]*len(P) if np.ndim(L)==1 else L,larg,esp,fecha); p.poe(V,F,cl,W); return P,N
def arreio(p): manta(p); sela(p); peitoral(p); cabecada(p)
def manta(p,y0=-.205,y1=.200,am=98.,ponta=6.,meio='manta',orla='barra'):
    c=p.c
    # ---- manta: grade projetada, com barra e ponta caida atras
    ys=np.array([y0,y0+.022,*(y0+(y1-y0)*np.array([.284,.531,.753])),y1-.022,y1]); an=np.array([0,16,34,56,76,92,98.])*am/98
    for s in(-1,1):
        def pt(off):
            P=[]
            for i,y in enumerate(ys):
                r=[]
                for j,a in enumerate(an):
                    a_=a+(ponta*(y+.2)/.4 if j>4 else 0); d=A(s*S(rad(a_)),.0,Co(rad(a_))); r.append(c.raio((0,y,.60),d,off)[0])
                P.append(r)
            return np.array(P)
        E_=pt(.014); I_=pt(.002); V,F=grade(E_); C=[]; T=[]
        for i in range(6):
            for j in range(6): C.append(orla if i in(0,5) or j==5 else meio); T.append(.93 if j in(3,) else 1.)
        a,b=E_.shape[:2]; bd=[(i,b-1) for i in range(a)]; n=len(V); per=[(0,j) for j in range(b)]+[(i,b-1) for i in range(1,a)]+[(a-1,j) for j in range(b-2,-1,-1)]; V=np.vstack([V,[I_[q] for q in per]]); F+=[(per[k][0]*b+per[k][1],per[k+1][0]*b+per[k+1][1],n+k+1,n+k) for k in range(len(per)-1)]; C+=[orla]*(len(per)-1); T+=[.85]*(len(per)-1); p.poe(V,F,C,None,T)
        for y,a_ in((y1-.012,am-3),): q=c.raio((0,y,.60),(s*S(rad(a_)),0,Co(rad(a_))),.016)[0]; V,F=tubo([q,q-A(0,0,.02),q-A(0,0,.055)],[.007,.011,.015],5); p.poe(V,F,'barra',None)
def sela(p,fora=0.):
    c=p.c
    # ---- sela: abas, assento cavado, arcao na frente e atras
    st=[(-.168,.836,.030,.046),(-.150,.842,.036,.060),(-.118,.800,.044,.074),(-.060,.770,.060,.088),(.010,.768,.070,.098),(.066,.792,.076,.104),(.100,.838,.074,.106),(.118,.846,.066,.100)]
    for s in(-1,1):
        R=[]
        for y,z,w0,w1 in st: e=c.raio((0,y,.60),(s*.88,0,.48),.033+fora)[0]; R.append([(0,y,z-.006),(s*w0*.6,y,z+.0),(s*w0,y,z-.004),(s*w1,y,(z-.004+e[2])/2+.012),e])
        V,F=grade(R); C=['sela' if j<2 else 'sela2' if i in(0,1,5,6) else 'sela' for i in range(7) for j in range(4)]; T=[1.06 if j<2 and 2<=i<=4 else 1. for i in range(7) for j in range(4)]
        n=len(V); V=np.vstack([V,[(0,-.160,.70)],[(0,.112,.70)]]); F+=[(j,j+1,n) for j in range(4)]+[(35+j,35+j+1,n+1) for j in range(4)]; C+=['sela2']*8; T+=[.9]*8; p.poe(V,F,C,PEITO,T)
        # vivo claro na borda dos arcoes
        for i in(0,7): q=np.array(R[i],float); q=q[:4]+A(0,-.003 if i==0 else .003,.004); V,F=tubo(q,[.0085,.0085,.0085,.007],5); p.poe(V,F,'metal',PEITO)
        # aba (saia da sela): placa que acompanha a costela
        ya=[(-.140,.62),(-.118,.52),(-.045,.475),(.035,.50),(.072,.60)]; top=[(-.150,.755),(-.112,.745),(-.04,.735),(.035,.735),(.092,.755)]; R=[]
        for t in(0,.5,1): R.append([c.raio((0,y0*(1-t)+y1*t,z0*(1-t)+z1*t),(s,0,0),.027+fora if t<1 else .023+fora)[0] for (y0,z0),(y1,z1) in zip(top,ya)])
        I_=[c.raio((0,y,z),(s,0,0),.008)[0] for y,z in ya]; R.append(I_); V,F=grade(R); p.poe(V,F,['sela']*8+['sela2']*4,PEITO,[1.,1.,1.,1.,.94,.94,.94,.94]+[.9]*4)
        # loro e estribo
        a0=c.raio((0,-.045,.68),(s,0,0),.034+fora)[0]; a1=c.raio((0,-.050,.56),(s,0,0),.034+fora)[0]; a2=A(s*(abs(a1[0])+.008),-.052,.470); P=[a0,a1,a2]; V,F=fita(P,[(s,0,0)]*3,[(0,1,0)]*3,.024,.006); p.poe(V,F,'couro',PEITO); V,F=caixa6(a1+A(s*.006,0,.035),(.005,0,0),(0,.017,0),(0,0,.013)); p.poe(V,F,'metal',PEITO)
        e=a2-A(0,0,.002); R=[e+A(s*.004,y,z) for y,z in((0,.0),(-.030,-.026),(-.036,-.070),(.0,-.076),(.036,-.070),(.030,-.026))]; V,F=tubo(R,.0085,5,1); p.poe(V,F,'metal',PEITO); V,F=caixa6(e+A(s*.004,0,-.076),(.022,0,0),(0,.034,0),(0,0,.007)); p.poe(V,F,'metal',PEITO)
        # argola e correia de atras da sela
        q=c.raio((0,.128,.60),(s*.72,0,.70),.020)[0]; V,F=caixa6(q,(.010,0,0),(0,.012,0),(0,0,.010)); p.poe(V,F,'metal',PEITO)
    # ---- barrigueira por baixo
    ds=[A(S(rad(a)),0,Co(rad(a))) for a in np.linspace(96,264,13)]; anel_c(p,(0,-.105,.60),ds,A(0,1,0),.044,'couro',.007)
def peitoral(p,medalha=1):
    c=p.c
    # ---- peitoral: da sela para a frente do peito, medalha e correia do meio
    fi=np.linspace(0,1,8); 
    for s in(-1,1):
        O=[];D=[]
        for u in fi: a=rad(88*(1-u)); z=.648-.098*sm(u*1.05); O.append((0,-.235-.02*u,z)); D.append((s*S(a),-Co(a),0) if u<1 else (0,-1,0))
        P=c.raio(O,D,.0,mx=.40); N=c.normal(P); P[-1][1]=min(P[-1][1],P[-2][1]-.006); N[-1]=A(0,-1,.1); V,F=fita(P,N,[(0,0,1)]*8,.036,.008); p.poe(V,F,'couro',None)
        for i in(2,5): V,F=caixa6(P[i]+N[i]*.009,np.cross(N[i],(0,0,1))*.012,A(0,0,.012),N[i]*.004); p.poe(V,F,'metal',None)
    if medalha: m=P[-1]+A(0,-.006,-.004); n=N[-1]; R=[[m+n*h+A(S(a),0,Co(a))*r*A(1,1,1.25) for a in(TAU*k/6 for k in range(6))] for h,r in((.002,.034),(.014,.030),(.020,.014))]; V,F=grade(R,1); F.append(tuple(range(12,18))); p.poe(V,F,['metal']*6+['barra']*6+['metal'],None)
    P=c.raio([(0,-.25,z) for z in(.53,.50,.47,.45)],[(0,-1,z) for z in(0,-.25,-.6,-1.2)],0,mx=.4); V,F=fita(P,c.normal(P),[(1,0,0)]*4,.028,.007); p.poe(V,F,'couro',None)
def cabecada(p,redea=1):
    c=p.c; K={'cabeca':1.}
    # ---- cabecada
    hd=A(0,-.66,-.75); hd/=np.linalg.norm(hd); up=A(0,-.75,.66); up/=np.linalg.norm(up); lin=lambda t:A(0,-.590,1.022)+hd*t
    volta=lambda a:A(S(rad(a)),0,0)+up*Co(rad(a))
    anel_c(p,lin(.175),[volta(a) for a in np.arange(0,360,30)],hd,.020,'couro',.006,1,K)                 # focinheira
    anel_c(p,A(0,-.566,1.030),[A(S(rad(a)),0,0)+A(0,-.80,.60)*Co(rad(a)) for a in np.linspace(-92,92,9)],A(0,-.60,-.80),.019,'couro',.006,0,K)               # testeira
    ds=[volta(a) for a in np.arange(0,360,30)]; nh=A(0,-.93,-.36); nh/=np.linalg.norm(nh); cu=A(0,-.36,.93)
    anel_c(p,A(0,-.560,1.020),[A(S(rad(a)),0,0)+cu*Co(rad(a)) for a in np.arange(0,360,30)],nh,.018,'couro',.006,1,K)   # nuca e garganta
    for s in(-1,1):
        P=c.raio([(0,y,z) for y,z in((-.560,1.052),(-.582,.985),(-.622,.940),(-.672,.890),(-.705,.835))],[(s,0,0)]*5,0); V,F=fita(P,c.normal(P),[up]*5,.017,.006); p.poe(V,F,'couro',K)
        for q in(P[0],P[3]): n=c.normal(q[None])[0]; V,F=caixa6(q+n*.007,up*.011,np.cross(up,n)*.011,n*.004); p.poe(V,F,'metal',K)
        b=c.raio(lin(.225),A(s,0,0)-up*.42,.006)[0]; R=[b+A(s*.002,0,0)+(hd*S(a)+up*Co(a))*.019 for a in(TAU*k/8 for k in range(8))]; V,F=tubo(R,.0055,4,1); p.poe(V,F,'metal',K)
        if not redea: continue
        # redea: da argola ao arcao, por fora do pescoco
        P=[b-up*.018+A(s*.004,0,0)]
        for y,z in((-.655,.775),(-.545,.765),(-.430,.790),(-.330,.825)): r=c.raio((0,y,z),(s,0,0),.012)[0] if c.campo(A((0,y,z)))[0]<0 else A(s*.066,y,z); r=r if abs(r[0])>.05 else A(s*.066,y,z); P.append(r)
        P+=[A(s*.062,-.225,.856),A(s*.022,-.172,.872)]; P=np.array(P); n=len(P); N=np.tile(A(s,0,.15),(n,1)); V,F=fita(P,N,[(0,-.3,1)]*n,.016,.005); u=np.repeat(np.linspace(0,1,n),4); w0=np.clip(1-u*1.9,0,1); wp=np.clip((u-.45)/.5,0,1); wn=1-w0-wp; p.poe(V,F,'couro',{'cabeca':w0,'pesc2':wn*.5,'pesc1':wn*.5,'peito':wp})
# ---------------------------------------------------------------- crina e cauda
CRISTA=curva([(-.560,1.112),(-.520,1.088),(-.462,1.016),(-.385,.930),(-.300,.850),(-.215,.803)],6)[0]
def pcr(u): i=u*(len(CRISTA)-1); j=int(min(i,len(CRISTA)-2)); return CRISTA[j]+(CRISTA[j+1]-CRISTA[j])*(i-j)
CAU0=A(0,.408,.720); NC=9; LC=.60   # raiz, estacoes e comprimento da cauda
def mechas(p,crina=1,topete=1,cauda=1,crista=.034):
    """crina 1 solta, 0 so o bloco da crista; cauda 1 solta, 2 presa com aneis"""
    global CRISTA
    c=p.c; p.mec=[]; g=np.random.default_rng(11); L=VOL[2]; q=c.raio([(0,*L.S[i,:2]) for i in(2,5,8,11,14)],[(0,*L.N[i]) for i in(2,5,8,11,14)],.004); CRISTA=curva([(-.566,1.108)]+[tuple(x[1:]) for x in q[::-1]]+[(-.205,.805)],6)[0]
    def cria(P,Lt,N,larg,esp,cl,tipo,perfil=None,W=None,tom=1.,**k):
        n=len(P); Kk,F=mecha(larg,esp,n,perfil or (.92,1.,1.,.92,.70,.22)); V=veste(Kk,P,Lt,N); a,b=p.poe(V,F,cl,W,tom); p.mec.append(dict(a=a,b=b,K=Kk,P=np.array(P),L=np.array(Lt),N=np.array(N),tipo=tipo,**k))
    # crista: bloco inteiro que da corpo a crina e fecha a raiz das mechas
    R=[]; m=9
    for i in range(m): u=i/(m-1)*.97+.015; y,z=pcr(u); y2,z2=pcr(min(1,u+.02)); y1,z1=pcr(max(0,u-.02)); d=A(y2-y1,z2-z1); d/=np.linalg.norm(d); n=A(-d[1],d[0]); n=n if n[1]>0 else -n; h=crista*min(1,(i+.6)/2,(m-i-.3)/2.4); q=lambda x,a:(x,y+n[0]*a,z+n[1]*a); R.append([q(-.052,-.034),q(-.030,h*.55),q(0,h),q(.030,h*.55),q(.052,-.034)])
    V,F=grade(R); p.poe(V,F,['crina2' if j in(0,3) else 'crina' for i in range(m-1) for j in range(4)],None)
    # duas camadas de blocos largos de cada lado: a de baixo mais longa e escura. A E e o lado cheio
    for s,cam,n,l0,cl in((1,0,6,.300,'crina2'),(-1,0,6,.215,'crina2'),(1,1,6,.235,'crina'),(-1,1,6,.155,'crina')):
        if not crina: break
        for i in range(n):
            u=(i+.30+.4*cam)/n*.96+.01; y,z=pcr(u); d_=A(*(pcr(min(1,u+.03))-pcr(max(0,u-.03)))); d_/=np.linalg.norm(d_); lado=A(0,d_[0],d_[1]); q=A(0,y,z); L_=l0*(.70+.42*S(math.pi*min(1,u*.85+.15)))*(1+.42*(g.random()-.5))*(1-.42*sm((u-.70)/.28)); P=[]; ns=6; fora=0.
            for k in range(ns):
                t=k/(ns-1); des=A(0,.16*Co(math.pi*t*.9),-1.); o=q+des*L_*t+A(0,0,.010*(1-t))
                if k==0: P.append(q+A(s*.012,0,.010+.012*cam)); continue
                dentro=c.campo(o[None])[0]<0; x=abs(c.raio(o,(s,0,0),0)[0][0]) if dentro else 0; x=max(x+.010+.021*cam,.034,fora-.004); fora=x; P.append(o+A(s*(x+.008*S(math.pi*t)),0,0))
            P=np.array(P); N=np.tile(A(s,0,.25),(ns,1)); N[0]=A(s*.4,0,1); lt=np.array([lado*(1-t)+A(0,1,.12)*t for t in np.linspace(0,1,ns)**.6]); w=np.linalg.norm(CRISTA[0]-CRISTA[-1])/n*.66; cria(P,lt,N,w,.016,cl,'crina',(1.,1.,.94,.80,.56,.20),fase=u+.22*(g.random()-.5),s=s,tom=[1.,.95,1.05,.97][(i*3+cam)%4],lon=L_,vz=(.72 if cam==0 else .92)+.46*(g.random()-.25),sl=g.random()-.35)
    # topete: tres blocos sobre a testa
    for x,l,cl in() if not topete else((-.019,.115,'crina2'),(.021,.125,'crina2'),(.003,.150,'crina')):
        P=[]; 
        for k in range(5): t=k/4; y=-.548-.70*l*t*1.0; z=1.120-.74*l*t+.012*S(math.pi*t); P.append((x*(1+.8*t),y-.012,z+.002))
        cria(np.array(P),np.tile(A(1,0,0),(5,1)),np.tile(A(0,-.75,.66),(5,1)),.024,.013,cl,'topete',(.8,1.,.95,.7,.2),{'cabeca':1.},fase=0,s=np.sign(x),lon=l)
    # cauda: miolo grosso e camadas de blocos presos a mesma linha
    lin=np.array([CAU0+A(0,.0,-LC*k/(NC-1)) for k in range(NC)]); p.cau=dict(P=lin)
    def raio_c(t): return np.interp(t,(0,.1,.3,.6,.85,1),(.030,.036,.054,.060,.034,.010))
    if cauda==2: solta_=raio_c; raio_c=lambda t:solta_(t)*np.interp(t,(0,.15,.62,.80,1),(1,.72,.66,1.05,1.))
    R=[[lin[k]+A(S(a),Co(a),0)*raio_c(k/(NC-1))*A(.92,.72,1) for a in(TAU*(j+.5)/7 for j in range(7))] for k in range(NC)]; V,F=grade(R,1); F+=[tuple(range(7))[::-1],tuple((NC-1)*7+j for j in range(7))]; a,b=p.poe(V,F,['crina' if (i//7+i%7)%2 else 'crina2' for i in range(len(F))],{'cauda':1.},.96); p.cau['mio']=(a,b); p.cau['mec']=[]
    if cauda==2:   # presa: raiz trançada com dois aneis de metal e a ponta solta
        for t in(.20,.42): r_=raio_c(t)*1.02+.032; V,F=grade([[CAU0+A(S(a)*r_*q*.92,Co(a)*r_*q*.72,-LC*(t+dt)) for a in(TAU*(j+.5)/8 for j in range(8))] for dt,q in((-.026,.9),(-.018,1.12),(.018,1.12),(.026,.9))],1); a,b=p.poe(V,F,'metal',{'cauda':1.}); p.cau.setdefault('anel',[]).append((a,b))
    for cam,(n,t0,t1,wd,cl) in enumerate(((6,.02,.60,.032,0),(8,.16,.86,.030,1),(8,.36,1.12,.030,0))):
        for i in range(n):
            a_=TAU*(i+.5*(cam%2))/n; ns=6; Q=[]
            for k in range(ns): t=t0+(t1-t0)*k/(ns-1); tt=min(t,1); r=raio_c(tt)*(1.02 if k else .7)+.010*S(math.pi*k/(ns-1)); Q.append((t,S(a_)*r*.92,Co(a_)*r*.72))
            Q=np.array(Q); Q[:,0]*=1+(.10*((i*2+cam)%3-1))*np.linspace(0,1,ns)**2; Q[:,1:]*=1+(.9*np.linspace(0,1,ns)**3)[:,None]*(cam>0); P=CAU0+np.stack([Q[:,1],Q[:,2],-LC*Q[:,0]],1); d=A(S(a_),Co(a_),0); l=A(Co(a_),-S(a_),0); Kk,F=mecha(wd,.014,ns,(.7,1.,1.,.92,.70,.24)); cl='crina2' if (i+cam)%2 else 'crina'; V=veste(Kk,P,np.tile(l,(ns,1)),np.tile(d,(ns,1))); a,b=p.poe(V,F,cl,{'cauda':1.},[1.,.95,1.04][i%3]); p.cau['mec'].append(dict(a=a,b=b,K=Kk,Q=Q,l=l,d=d))
# ================================================================= MOVIMENTO
VEL=1.64          # quanto o chao anda por ciclo (238 px/s, 17,3 quadros/s, 67 px por unidade)
APOIO=dict(TE=(.00,.27),TD=(.15,.27),FE=(.22,.255),FD=(.42,.255))   # inicio do apoio e duracao: traseira de fora, traseira de dentro + dianteira diagonal, dianteira lider, suspensao
def altura(f,mo): return .035*S(f*TAU*2+.6)+.01 if mo=='corre' else .011*S(f*TAU)   # a mesma do altoSela no jogo
def per(ch,p):
    """curva periodica suave por chaves (fase, valor...)"""
    from scipy.interpolate import CubicSpline
    k=np.array(ch,float); k=np.vstack([k,k[:1]+np.r_[1,np.zeros(k.shape[1]-1)]]); return CubicSpline(k[:,0],k[:,1:],bc_type='periodic')((p-k[0,0])%1+k[0,0])
def ap(p,D): return p<D
# trilha do casco: ponta (pinça) y relativo ao meio do passo, z da coroa, inclinacao do casco (graus, + = pinça para baixo), quartela (graus da vertical, + = boleto atras do casco)
def trilha(p,D,tr):
    A2=VEL*D/2; f0=.70*D
    if p<D:   # apoiado: anda junto com o chao, sem deslizar; no fim o casco rola sobre a pinça
        y=-A2+VEL*p; a=0 if p<f0 else (48 if tr else 42)*sm((p-f0)/(D-f0))*1.; q=35+26*S(math.pi*min(1,p/(D*.92)))-22*sm((p-f0)/(D-f0)); return ('chao',y,0.,a,q)
    s=(p-D)/(1-D)
    if tr: K=[(0,A2,.0,48,14),(.13,A2+.120,.085,92,-24),(.33,A2+.02,.165,104,-48),(.56,-.04,.150,66,-34),(.77,-A2-.075,.085,16,12),(.91,-A2-.075,.030,-8,34),(1,-A2,0,0,35)]
    else:  K=[(0,A2,.0,42,14),(.14,A2+.050,.120,98,-34),(.36,A2-.085,.215,128,-60),(.58,-.085,.215,92,-48),(.78,-A2-.075,.125,22,6),(.91,-A2-.060,.035,-10,34),(1,-A2,0,0,35)]
    from scipy.interpolate import CubicSpline
    k=np.array(K,float); k[:,0]=k[:,0]; b0=np.array([VEL*(1-D),.25,120,-160.]); b1=np.array([VEL*(1-D),-.30,60,10.]); v=CubicSpline(k[:,0],k[:,1:],bc_type=((1,b0),(1,b1)))(s); return ('ar',v[0],max(0,v[1]),v[2],v[3])
def pe(tri,cen,J,pn):
    """do casco para cima: devolve matriz do casco, coroa e boleto (y,z)"""
    _,y,z,a,q=tri; ponta=A(cen+y,z); m=lambda v:ponta+(rx(a)[1:3,1:3]@(A(*v)-A(*pn))); cor=m(J['cor']); l=np.linalg.norm(A(*J['bol'])-A(*J['cor'])); bol=cor+l*A(S(rad(q)),Co(rad(q))); C_=tr((0,ponta[0],ponta[1]))@rx(a)@tr((0,-pn[0],-pn[1])); return C_,cor,bol
def ang(a,b,c): u,v=A(*a)-A(*b),A(*c)-A(*b); return math.degrees(math.acos(np.clip(u@v/np.linalg.norm(u)/np.linalg.norm(v),-1,1)))
AT=(ang(TR['qua'],TR['sol'],TR['jar']),ang(TR['sol'],TR['jar'],TR['bol'])); LT=[float(np.linalg.norm(A(*TR[a])-A(*TR[b]))) for a,b in(('qua','sol'),('sol','jar'),('jar','bol'))]
LF=[float(np.linalg.norm(A(*FR[a])-A(*FR[b]))) for a,b in(('omb','cot'),('cot','joe'),('joe','bol'))]
def yz(M,p): return (M@np.r_[0,p[0],p[1],1])[1:3]
CENF,CENT=-.345,.285     # meio do passo da frente e de tras
def pose(f,mo):
    """ossos do quadro: f = fase 0..1. Devolve (matrizes, info para os testes)"""
    c=mo=='corre'; b=altura(f,mo); w=TAU*f; B={}; inf={}
    pit=6.2*Co(w-.10) if c else 0; gar=(-9*Co(w+.75)+1.) if c else 0      # frente sobe quando a traseira chega; garupa engaja (- = nadega para baixo e para a frente)
    B['peito']=tr((0,0,b))@em((0,YS,SELA),rx(-pit)); re=1+(.018*S(w) if not c else .012*S(w)); 
    B['lombo']=B['peito']@em((0,.12,.66),rx(gar*.45)); B['garupa']=B['lombo']@em((0,.21,.66),rx(gar*.55))
    if not c: B['garupa']=B['garupa']@em((0,.25,.70),ry(2.2))
    n1=(13+7.5*Co(w-math.pi+.15)) if c else 1.2*S(w); n2=(3+3.5*Co(w-math.pi-.35)) if c else 1.0*S(w-.5); cb=(-13-7*Co(w-math.pi-.75)) if c else -1.8*S(w-.6)
    B['pesc1']=B['peito']@em((0,-.255,.68),rx(n1)); B['pesc2']=B['pesc1']@em((0,-.415,.86),rx(n2)); B['cabeca']=B['pesc2']@em((0,-.540,1.035),rx(cb)@np.diag([.95,CABECA,CABECA,1.]))
    for s,L in((1,'E'),(-1,'D')): B['orelha'+L]=B['cabeca']@em((s*.034,-.545,1.098),(rx(-24+5*S(w*2)) if c else rx(-(3 if s>0 else 9)*S(w+s*.9))@rz(s*(14*S(w+.4) if s>0 else 5*S(w)))))
    for s,L in((1,'E'),(-1,'D')):
        # frente
        if c: t0,D=APOIO['F'+L]; p=(f-t0)%1; tri=trilha(p,D,0); dob=float(per([(0,2),(D*.5,2),(D*.92,6),(D+.16*(1-D),58),(D+.36*(1-D),98),(D+.58*(1-D),82),(D+.80*(1-D),24),(.975,3)],p)[0]); es=-11*Co(TAU*(p-D-.0)+math.pi*(1-D)*0) ; es=float(per([(0,13),(D*.5,0),(D,-13),(D+.36*(1-D),-4),(D+.75*(1-D),13)],p)[0]); ap_=p<D
        else: tri=('chao',-.018 if s>0 else .022,0.,0,35); dob=2; es=0; ap_=1; p=0
        cen=CENF if c else PONTA_F[0]; C_,cor,bol=pe(tri,cen,FR,PONTA_F); E=B['peito']@em((0,*FR['esc']),rx(-es*.9)); B['escap'+L]=E; om=yz(E,FR['omb']); dob=max(1.5,dob); l2=math.sqrt(LF[1]**2+LF[2]**2+2*LF[1]*LF[2]*Co(rad(dob)))
        co,falta=dois(om,bol,LF[0],l2,1); v=bol-co; v=v/np.linalg.norm(v)*l2; bo=co+v; h=math.atan2(LF[2]*S(rad(dob)),LF[1]+LF[2]*Co(rad(dob))); u=v/l2; n=A(-u[1],u[0]); n=n if n[0]<0 else -n; jo=co+(u*Co(h)+n*S(h))*LF[1]
        B['umero'+L]=liga(FR['omb'],FR['cot'],om,co); B['antebr'+L]=liga(FR['cot'],FR['joe'],co,jo); B['canela'+L]=liga(FR['joe'],FR['bol'],jo,bol); B['quart'+L]=liga(FR['bol'],FR['cor'],bol,cor); B['cascof'+L]=C_; inf['F'+L]=dict(p=[om,co,jo,bol,cor],falta=falta,ap=ap_,fase=p,C=C_,tri=tri)
        # tras
        if c: t0,D=APOIO['T'+L]; p=(f-t0)%1; tri=trilha(p,D,1); ap_=p<D
        else: tri=('chao',.030,0.,0,35) if L=='E' else ('ar',-.045,.004,34,8); ap_=1; p=0
        cen=CENT if c else PONTA_T[0]; C_,cor,bol=pe(tri,cen,TR,PONTA_T); q=yz(B['garupa'],TR['qua']); P,falta=tres(q,bol,LT,AT,1.05); B['coxa'+L]=liga(TR['qua'],TR['sol'],P[0],P[1]); B['gaskin'+L]=liga(TR['sol'],TR['jar'],P[1],P[2]); B['metat'+L]=liga(TR['jar'],TR['bol'],P[2],bol); B['quartt'+L]=liga(TR['bol'],TR['cor'],bol,cor); B['cascot'+L]=C_; inf['T'+L]=dict(p=[*P[:3],bol,cor],falta=falta,ap=ap_,fase=p,C=C_,tri=tri)
    B={k:np.diag([LARGO,1,1,1.])@v for k,v in B.items()}; B['cauda']=B['garupa']; B['_resp']=re; return B,inf
def pano(p,s,P,C,comp,seg,fase=0.,vento=1.,orla=.05,bico=None,W=None,T=1.):
    """pano longo: P (n,3) = beirada de cima, ja no corpo; cai comp[j] em seg fileiras + a barra. Cada coluna e uma corrente com atraso"""
    P=np.asarray(P,float); n=len(P); comp=np.broadcast_to(np.asarray(comp,float),(n,)); bico=np.zeros(n) if bico is None else np.asarray(bico,float); G=[P]
    for k in range(1,seg+1): G.append(P-np.c_[np.zeros((n,2)),(comp-orla)*k/seg])
    G.append(P-np.c_[np.zeros((n,2)),comp+bico]); G=np.array(G); V,F=grade(G); cl=[(C[1] if i==seg else C[0]) for i in range(seg+1) for j in range(n-1)]; tm=[T*(1. if j%2 else .92) for i in range(seg+1) for j in range(n-1)]
    a,b=p.poe(V,F,cl,W,tm); d=dict(a=a,b=b,G=G,s=s,fase=fase,vento=vento,itens=[]); p.pan.append(d); return d
def prega(p,d,u,v,V,F,cl,tom=1.):
    """enfeite preso ao pano: V = (ao longo, para baixo, para fora) em volta do ponto u (coluna 0..1), v (altura 0..1)"""
    V=np.asarray(V,float); a,b=p.poe(np.zeros((len(V),3)),F,cl,{'peito':1.},tom); d['itens'].append((a,b,u,v,V)); Vr=_noPano(d['G'],d['s'],u,v,V); p.V[-1][:]=Vr
def _noPano(G,s,u,v,V):
    m,n=G.shape[:2]; L=np.linalg.norm(G[0,-1]-G[0,0]); H=np.linalg.norm(G[-1]-G[0],axis=1).mean(); x=np.clip(u+V[:,0]/L,0,1)*(n-1); y=np.clip(v+V[:,1]/H,0,1)*(m-1); i=np.minimum(y.astype(int),m-2); j=np.minimum(x.astype(int),n-2); a=(y-i)[:,None]; b=(x-j)[:,None]; q=(G[i,j]*(1-b)+G[i,j+1]*b)*(1-a)+(G[i+1,j]*(1-b)+G[i+1,j+1]*b)*a
    c=np.cross(G[-1,-1]-G[0,0],G[-1,0]-G[0,-1]); c/=np.linalg.norm(c); c=c if c[0]*s>0 else -c; return q+c*(V[:,2:3]+.004)
def panos(p,V,f,corre):
    from scipy.spatial import cKDTree
    w=TAU*f
    if not hasattr(p,'_kc'): nc=len(p.V0); p._kc=nc
    nc=p._kc; B_=V[:nc]; t=cKDTree(B_[:,1:3])
    def afasta(q,s,r=.05,lim=.10):   # beirada presa ao corpo: abre quando a soldra ou o cotovelo passa por baixo
        for k in range(len(q)):
            if q[k,0]*s<lim: continue
            h=t.query_ball_point(q[k,1:3],r); l=B_[h,0]*s if h else np.zeros(0)
            if len(l) and q[k,0]*s<l.max()+.010: q[k,0]=s*(l.max()+.010)
        return q
    for a,b,s in getattr(p,'capas',[]): V[a:b]=afasta(V[a:b].copy(),s)
    for d in p.pan:
        G=d['G']; m,n=G.shape[:2]; Q=V[d['a']:d['b']].reshape(m,n,3).copy(); s=d['s']; top=afasta(Q[0].copy(),s) if getattr(p,'capas',None) else Q[0]; L=np.linalg.norm(np.diff(G,axis=0),axis=2); O=[top]
        for i in range(m-1):
            u=(i+1)/(m-1); j=np.arange(n)/max(n-1,1); on=w*(2 if corre else 1)-1.6*u-2.2*j-d['fase']
            if corre: ty=(.30+.26*np.sin(on))*d['vento']*(.35+.65*u); tx=(.16+.16*np.sin(on*1.+.8))*u*d['vento']
            else: ty=.05*np.sin(on)*u; tx=.04+.03*np.sin(on+.9)*u
            v=np.stack([s*tx,ty,-np.ones(n)],1); v/=np.linalg.norm(v,axis=1,keepdims=True); q=O[-1]+v*L[i][:,None]
            for k in range(n):   # nunca encosta: fica por fora do que houver de corpo e pata ali
                h=t.query_ball_point(q[k,1:3],.072); lado=B_[h,0]*s if h else np.zeros(0); lim=(lado.max()+.016) if len(lado) else 0
                if q[k,0]*s<lim: q[k,0]=s*lim
            if n>2: e=q[:,0]*s; e2=e.copy(); e2[1:-1]=np.maximum(e[1:-1],(e[:-2]+e[2:])/2); q[:,0]=s*e2
            O.append(q)
        O=np.array(O); V[d['a']:d['b']]=O.reshape(-1,3)
        for a,b,u,v,I in d['itens']: V[a:b]=_noPano(O,s,u,v,I)
def quadro(p,f,mo):
    """vertices do quadro (mesma lista sempre)"""
    B,inf=pose(f,mo); V=p.pele({k:v for k,v in B.items() if k!='_resp'}); c=mo=='corre'; w=TAU*f
    # respiracao: so a costela
    iy=p.ossos.index('peito'); g=p.M[:,iy]*np.exp(-((p.V[:,1]+.02)/.17)**2)*np.clip((p.V[:,2]-.36)/.08,0,1)*(p.V[:,2]<.76); V[:,0]*=1+g*(B['_resp']-1)
    H=lambda M,P:np.c_[P,np.ones(len(P))]@M[:3].T
    for m in p.mec:   # crina: segue o pescoco e a ponta chega atrasada
        P0=m['P']; u=np.linspace(0,1,len(P0)); W=p.M[m['a']:m['a']+4].mean(0); M=sum(W[j]*B[k] for j,k in enumerate(p.ossos) if W[j]>1e-4); Q=H(M,P0); Lt=m['L']@M[:3,:3].T; N=m['N']@M[:3,:3].T; k=u**1.4*m['lon']; at=w-1.5*u-.9*m['fase']*3
        if m['tipo']=='crina':
            if c: Q+=np.stack([m['s']*k*(.05+.07*np.sin(at+.6)+.20*m['sl']*u),k*m['vz']*(1.0+.20*np.sin(at)),k*m['vz']*(.92+.38*np.sin(at-.5)+.45*m['sl'])],1)
            else: Q+=np.stack([k*.05*np.sin(at)*1.,k*.05*np.sin(at+.7),k*0],1)
        else:
            if c: Q+=np.stack([m['s']*k*.55,k*(.35+.15*np.sin(at)),k*(.42+.22*np.sin(at-.4))],1)
            else: Q+=np.stack([k*.05*np.sin(at),k*0,k*0],1)
        # conserva o comprimento
        d=np.diff(Q,axis=0); l=np.linalg.norm(np.diff(P0,axis=0),axis=1); d*=(l/np.maximum(np.linalg.norm(d,axis=1),1e-9))[:,None]; Q=np.vstack([Q[:1],Q[:1]+np.cumsum(d,0)]); V[m['a']:m['b']]=veste(m['K'],Q,Lt,N)
    # cauda: corrente que sai da garupa, com onda atrasada da raiz para a ponta
    r=(B['garupa']@np.r_[CAU0,1])[:3]; n0=33; n=40; P=[r]; l=LC/(n0-1); La=[]
    for k in range(n):
        t=k/(n0-1)
        if c: el=34-62*t**.8+20*S(w-3.6*t+.3)*(.35+.65*t)+5*S(2*w-4*t); az=9*S(w-2.6*t+1.)*t
        else: el=-18-72*sm(t*2.3)+5*S(w-1.2*t)*t+13*sm((t-.62)/.4); az=13*S(w-1.7*t)*(.25+t)
        d=A(S(rad(az)),Co(rad(az))*Co(rad(el)),S(rad(el))); P.append(P[-1]+d*l)
    P=np.array(P); D=np.gradient(P,axis=0); D/=np.linalg.norm(D,axis=1,keepdims=True); X=A(1,0,0)-D*D[:,:1]; X/=np.linalg.norm(X,axis=1,keepdims=True); Y=np.cross(X,D); Y*=-1
    def em_(t): i=np.clip(np.asarray(t)*(n0-1),0,n-.01); j=i.astype(int); h=(i-j)[:,None]; q=lambda Z:Z[j]*(1-h)+Z[np.minimum(j+1,n)]*h; return q(P),q(X),q(Y),q(D)
    # no descanso a cauda pende reta (-z): x->X, y->Y (para tras/cima), z->-D
    if np.dot(np.cross(X[0],Y[0]),-D[0])<0: Y=-Y
    for a,b in [p.cau['mio']]+p.cau.get('anel',[]): v=p.V[a:b]-CAU0; o,x_,y_,_=em_(-v[:,2]/LC); V[a:b]=o+x_*v[:,:1]+y_*v[:,1:2]
    for m in p.cau['mec']:
        Q=m['Q']; o,x_,y_,_=em_(np.minimum(Q[:,0],1.2)); ab=1+(.30*Q[:,0]*(1 if c else .15)); C_=o+x_*(Q[:,1]*ab)[:,None]+y_*(Q[:,2]*ab)[:,None]; V[m['a']:m['b']]=veste(m['K'],C_,x_*m['l'][0]+y_*m['l'][1],x_*m['d'][0]+y_*m['d'][1])
    if p.pan: panos(p,V,f,c)
    return V,B,inf
def lista(n=8): return [((i+.25)/n,'corre') for i in range(n)]+[(0,'para'),(.25,'para'),(.75,'para')]
