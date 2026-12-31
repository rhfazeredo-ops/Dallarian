"""FELINOS: tigre dente de sabre e leao. Mesma interface do cavalo6.py. A montaria vem de FEL=<chave> (padrao tigre_cinza).
Corpo = uma malha talhada (base6). As cores (ventre, listra, testa) sao CORTADAS na malha de descanso (recorta): cada pedaco guarda
as coordenadas dentro da face mae, entao a listra fica presa e plana em todo quadro."""
import os
from base6 import *
S,Co=math.sin,math.cos
CHAVE=os.environ.get('FEL','tigre_cinza'); LEAO=CHAVE.startswith('leao')
OURO=(240,184,62); PRATA=(188,194,216); COURO=(118,72,50)
TAB=dict(
 tigre_cinza=dict(pelo=(166,158,164),claro=(238,230,222),crina=(68,64,80),olho=(255,196,60),manta=(136,78,48)),
 tigre_dourado=dict(pelo=(244,160,42),claro=(250,230,190),crina=(78,46,38),olho=(255,214,60),manta=(150,74,50),metal=(170,104,64)),
 tigre_negro=dict(pelo=(66,62,74),claro=(176,170,180),crina=(132,128,150),olho=(255,196,60),manta=(74,72,96),metal=PRATA,sela=(72,66,84),gema=(200,210,240)),
 tigre_neve=dict(pelo=(238,238,248),claro=(252,250,250),crina=(54,120,210),olho=(255,200,60),manta=(178,32,44),gema=(230,40,60),borla=1),
 leao_cinza=dict(pelo=(182,174,176),claro=(212,206,208),crina=(212,206,210),crina2=(140,134,142),olho=(220,170,70),manta=(120,78,56),metal=(206,150,84),gema=(60,130,230)),
 leao_dourado=dict(pelo=(232,176,96),claro=(250,220,166),crina=(186,88,44),crina2=(134,58,36),olho=(255,206,70),manta=(58,108,66),metal=(214,150,74),gema=(50,200,100)),
 leao_negro=dict(pelo=(78,74,90),claro=(108,102,122),crina=(72,68,108),crina2=(48,44,72),olho=(255,200,60),manta=(104,58,164),metal=PRATA,gema=(170,80,240),sela=(74,60,84)),
 leao_branco=dict(pelo=(238,232,236),claro=(252,248,248),crina=(252,238,204),crina2=(222,190,130),olho=(255,196,60),manta=(180,32,46),metal=OURO,gema=(230,40,60),borla=1))
VR=TAB[CHAVE]; BORLA=VR.get('borla',0); NEVE=CHAVE=='tigre_neve'
mis=lambda a,b,t:tuple(round(x+(y-x)*t) for x,y in zip(a,b)); esc=lambda c,k:tuple(min(255,round(x*k)) for x in c)
def cores(v=VR,ch=CHAVE):
    p,cl=v['pelo'],v['claro']; me=v.get('metal',OURO); se=v.get('sela',COURO); ne=ch=='tigre_neve'; esc_=sum(p)<330
    C=dict(pelo=p,pelo2=mis(esc(p,.84),(150,96,70) if sum(p)>330 and not ne and ch!='leao_branco' else (90,96,140),.10),meio=mis(p,cl,.50),claro=cl,nariz=(196,112,108) if not esc_ else (96,74,88),risco=(44,34,42),olho=v['olho'],pupila=(26,18,22),brilho_olho=(255,252,240),orelha=mis(p,(120,70,70),.55),garra=(72,64,72),
      sela=se,sela2=esc(se,.72),manta=v['manta'],barra=me if not ne else (250,214,120),couro=esc(se,.80) if not ne else (206,150,56),metal=me,gema=v.get('gema',esc(me,1.12)))
    if ch.startswith('leao'):
        c1,c2=v['crina'],v['crina2']; C|=dict(crina0=dict(leao_dourado=(222,140,62),leao_negro=(108,102,156),leao_branco=(255,249,230),leao_cinza=(236,232,232))[ch],crina=c1,crina2=c2,crina3=esc(c2,.80))
    else: C|=dict(listra=v['crina'],dente=(250,240,216))
    return C
CORES=cores()
SELA=.745 if LEAO else .705; YS=-.03; DZ=SELA-.765     # assento igual ao do jogo (tigre 12, leao 14 na tabela MTS)
KZ=.705/.665 if LEAO else 1.                           # o leao e mais alto de perna; o desenho do corpo e o mesmo
z_=lambda z:z*KZ
# ---------------------------------------------------------------- juntas em descanso (y,z)
FR=dict(esc=(-.215,z_(.660)),omb=(-.350,z_(.500)),cot=(-.232,z_(.372)),joe=(-.270,z_(.160)),bol=(-.292,.046)); XF=.112; PF=(-.330,0.)
TR=dict(qua=(.300,z_(.565)),sol=(.192,z_(.395)),jar=(.388,z_(.208)),bol=(.338,.046)); XT=.122; PT=(.300,0.)
# ---------------------------------------------------------------- cabeca: quadro proprio (a para a frente do focinho, b para cima)
HC=A(-.590,.900) if LEAO else A(-.610,.735); HP=10.; HK=1.28 if LEAO else 1.36     # centro, inclinacao para baixo, tamanho
_f=A(-Co(rad(HP)),-S(rad(HP))); _u=A(-S(rad(HP)),Co(rad(HP))); 
def hl(a,b): q=HC+(_f*a+_u*b)*HK; return float(q[0]),float(q[1])
def h3(x,a,b): return A(x*HK,*hl(a,b))
FW,UP=A(0,*_f),A(0,*_u)
def hloft(E,ossos=('cabeca',),**k): return Loft([(*hl(e[0],e[1]),e[2]*HK,e[3]*HK,e[4]*HK)+((e[5]*HK,) if len(e)>5 else ()) for e in E],list(ossos),**k)
def helip(x,a,b,e,giro=0,k=.012,**q): return Elip((x*HK,*hl(a,b)),A(*e)*HK,None if q.get('tira') else {'cabeca':1},giro=HP+giro,k=k,**q)
FL_=1.13 if LEAO else 1.     # focinho do leao mais comprido
CAB=[
 hloft([(-.115,.000,.060,.060,.075),(-.060,.002,.092,.085,.108),(.000,.004,.100,.094,.116),(.050,.000,.082,.094,.104),(.092*FL_,-.012,.056,.086,.082),(.140*FL_,-.022,.044,.072,.068),(.180*FL_,-.026,.032,.056,.054)],k=.02,pot=3.,cap=.5),
 hloft([(.040,.066,.014,.02,.036),(.100*FL_,.032,.016,.02,.029),(.168*FL_,.012,.013,.02,.027),(.192*FL_,.002,.008,.014,.022)],k=.010,pot=3,cap=.4),       # cana do nariz
 helip(.040,.156*FL_,-.042,(.042,.046,.038),k=.010),     # almofada dos bigodes
 helip(.0,.150*FL_,-.088,(.034,.036,.022),k=.010),       # queixo
 helip(.052,.070,.056,(.042,.032,.012),giro=-24,k=.016), # sobrancelha pesada
 helip(.092,.030,-.018,(.036,.054,.042),giro=-10,k=.012),# maca do rosto
 helip(.080,-.006,-.074,(.040,.066,.040),k=.014),        # mandibula
 helip(.074,.098,.030,(.026,.020,.015),tira=1,k=.018),   # orbita
 helip(.066,.108,-.040,(.012,.030,.016),tira=1,k=.016),  # entre a maca e o focinho
]
PESC=[(-.23,.575,.118,.180,.158),(-.34,.615,.124,.172,.152),(-.44,.662,.118,.152,.142),(-.52,.705,.104,.124,.124)] if not LEAO else [(-.23,.610,.105,.170,.138),(-.34,.680,.112,.150,.128),(-.43,.770,.105,.125,.114),(-.50,.855,.090,.100,.102)]
Z=lambda E:[(e[0],z_(e[1]),e[2]*KZ,e[3]*KZ)+tuple(e[4:]) for e in E]
VOL=[
 # tronco: das nadegas ao peito. Peito fundo, lombo comprido, ventre recolhido
 Loft(Z([(.462,.568,.040,.070,.060),(.420,.570,.090,.110,.115),(.330,.570,.114,.128,.154),(.225,.562,.106,.118,.148),(.105,.548,.112,.148,.156),(-.030,.543,.120,.186,.170),(-.160,.540,.130,.214,.182),(-.270,.540,.134,.208,.174),(-.365,.542,.116,.172,.152),(-.445,.550,.072,.112,.112)]),['garupa',(2.4,1.1,'lombo'),(3.9,1.,'peito')],k=.03,pot=2.2,cap=.5),
 Loft(PESC,['peito',(.75,1.1,'pesc1'),(1.75,1.,'pesc2'),(2.75,.6,'cabeca')],k=.035,pot=2.15,cap=.6),
 *CAB,
 # espadua: a ponta da escapula passa da linha do dorso
 Loft(Z([(-.190,.676,.030,.046,.030,.070),(-.262,.606,.054,.066,.042,.104),(-.345,.505,.052,.060,.050,.112)]),['escap#'],k=.014,pot=2.2),
 Elip((.120,-.342,z_(.490)),(.062,.074,.090),{'umero#':.8,'peito':.2},giro=20,k=.014),
 Elip((.122,-.240,z_(.455)),(.056,.082,.094),{'umero#':.85,'peito':.15},giro=28,k=.012),
 Elip((.048,-.410,z_(.500)),(.054,.044,.090),{'peito':.8,'umero#':.2},giro=-8,k=.018),
 Elip((0,-.462,z_(.49)),(.010,.028,.09),tira=1,k=.03),
 # braco
 Loft(Z([(-.330,.500,.050,.070,.046,.108),(-.248,.388,.060,.060,.050,XF),(-.250,.322,.056,.050,.050,XF),(-.262,.240,.044,.042,.043,XF),(-.271,.165,.040,.040,.041,XF),(-.281,.108,.040,.040,.044,XF),(-.292,.064,.040,.044,.050,XF)]),['umero#',(.75,1.,'antebr#'),(4.05,.8,'canela#'),(5.6,.8,'pataf#')],k=.022,pot=2.4,cap=.4),
 Elip((XF,-.304,.042),(.074,.066,.050),{'pataf#':1.},k=.012),
 # traseira
 Elip((.085,.305,z_(.585)),(.090,.135,.098),{'garupa':.75,'coxa#':.25},giro=-8,k=.018),
 Loft(Z([(.325,.585,.090,.090,.055,.108),(.272,.500,.104,.112,.066,.124),(.222,.412,.070,.106,.060,.128),(.272,.330,.050,.066,.050,.126),(.345,.254,.038,.044,.038,XT),(.386,.200,.035,.040,.036,XT),(.373,.145,.034,.034,.036,XT),(.354,.090,.036,.036,.042,XT),(.340,.056,.040,.044,.048,XT)]),['garupa',(.75,1.2,'coxa#'),(2.3,1.,'gaskin#'),(5.,.8,'metat#'),(7.4,.8,'patat#')],k=.026,pot=2.3,cap=.45),
 Elip((.118,.362,z_(.470)),(.062,.078,.125),{'coxa#':.7,'garupa':.3},giro=16,k=.016),
 Elip((XT,.420,z_(.222)),(.016,.022,.028),{'metat#':1.},giro=-20,k=.018),
 Elip((XT,.326,.042),(.071,.064,.050),{'patat#':1.},k=.012),
 Elip((.158,.170,z_(.545)),(.026,.050,.085),tira=1,giro=22,k=.05),        # flanco
 Elip((.150,-.165,z_(.600)),(.010,.016,.10),tira=1,giro=32,k=.03),        # atras da espadua
 Elip((.0,-.205,z_(.690)),(.016,.090,.020),tira=1,k=.03),                 # vale entre as escapulas
]
LARGO=1.18
def engorda(v,i0,fr,w): v.S[:,2:4]*=1+(fr-1)*sm((v.T-i0)/1.)[:,None]; v.S[:,4]*=1+(w-1)*sm((v.T-i0)/1.); m=v.S[:,2:5].max(); v.lo=np.minimum(v.lo,np.r_[v.S[:,5].min()-m,v.S[:,:2].min(0)-m]); v.hi=np.maximum(v.hi,np.r_[v.S[:,5].max()+m,v.S[:,:2].max(0)+m])
for v in VOL:
    if isinstance(v,Loft):
        if 'antebr#' in str(v.ossos): engorda(v,-.3,1.42,1.36)
        elif 'gaskin#' in str(v.ossos): engorda(v,.6,1.42,1.36)
def ondedetalhe(P):
    if P is None: return 0
    cab=sm((-.47-P[:,1])/.06)*sm((P[:,2]-.56)/.05); pe=sm((.30-P[:,2])/.08); return np.maximum(cab*.97,pe*.40)
# ---------------------------------------------------------------- recorte das cores
class PecasF(Pecas):
    """depois de fecha(): recorta(camadas) parte as faces do corpo pelo contorno das cores; os pontos novos sao coordenadas da face mae"""
    def recorta(s,nf,camadas,passo=.0085):
        s.base=(s.V.copy(),list(s.F)); V=s.V; tri=np.array(s.F[:nf]); L=np.max([np.linalg.norm(V[tri[:,i]]-V[tri[:,(i+1)%3]],axis=1) for i in range(3)],0); par=[];lam=[]
        for n in range(1,40):
            q=np.where(np.clip(np.ceil(L/passo),1,39)==n)[0]
            if not len(q): continue
            g=lambda i,j:(1-(i+j)/n,i/n,j/n); T=[(g(i,j),g(i+1,j),g(i,j+1)) for i in range(n) for j in range(n-i)]+[(g(i+1,j),g(i+1,j+1),g(i,j+1)) for i in range(n) for j in range(n-i-1)]; T=np.array(T); par.append(np.repeat(q,len(T))); lam.append(np.tile(T,(len(q),1,1)))
        par=np.concatenate(par); lam=np.concatenate(lam); cl=np.array([s.C[i] for i in par],object); on=lambda par,lam:np.einsum('nij,njk->nik',lam,V[tri[par]])
        for nome,f,so in camadas:
            P=on(par,lam); u,iv=np.unique(np.round(P.reshape(-1,3),6),axis=0,return_inverse=True); v=f(u)[iv.ravel()].reshape(-1,3); v=np.where(np.abs(v)<1e-7,1e-7,v); pode=np.ones(len(par),bool) if so is None else np.isin(cl.astype(str),so); d=(v>0).sum(1); cl[(d==3)&pode]=nome
            novo=[]
            for lado in(1,2):   # um ou dois cantos dentro: gira para o canto sozinho ficar em 0
                i=np.where((d==lado)&pode)[0]
                if not len(i): continue
                so_=(v[i]>0) if lado==1 else (v[i]<=0); k=so_.argmax(1); o=(k[:,None]+np.arange(3))%3; l=lam[i][np.arange(len(i))[:,None],o]; w=v[i][np.arange(len(i))[:,None],o]; a=(w[:,0]/(w[:,0]-w[:,1]))[:,None]; b=(w[:,0]/(w[:,0]-w[:,2]))[:,None]; p=l[:,0]+(l[:,1]-l[:,0])*a; q=l[:,0]+(l[:,2]-l[:,0])*b
                T1=np.stack([l[:,0],p,q],1); T2=np.stack([p,l[:,1],l[:,2]],1); T3=np.stack([p,l[:,2],q],1); c0=cl[i]; n_=np.full(len(i),nome,object); den,fo=(n_,c0) if lado==1 else (c0,n_); novo.append((par[i],T1,den)); novo+=[(par[i],T2,fo),(par[i],T3,fo)]
            if novo: m=~(((d==1)|(d==2))&pode); par=np.concatenate([par[m]]+[x[0] for x in novo]); lam=np.concatenate([lam[m]]+[x[1] for x in novo]); cl=np.concatenate([cl[m]]+[x[2] for x in novo])
        # face mae inteira de uma cor so volta a ser uma face
        F=[];C=[];pai=[]; o=np.argsort(par,kind='stable'); par,lam,cl=par[o],lam[o],cl[o]; ini=np.r_[0,np.where(np.diff(par))[0]+1,len(par)]; ex=[]; exl=[]; n0=s.n; ne=0
        for a,b in zip(ini[:-1],ini[1:]):
            q=par[a]; cs=set(cl[a:b])
            if len(cs)==1: F.append(tuple(tri[q])); C.append(cl[a]); pai.append(q); continue
            for j in range(a,b): F.append((n0+ne,n0+ne+1,n0+ne+2)); ne+=3; C.append(cl[j]); pai.append(q); ex.append(tri[q]); exl.append(lam[j])
        s.ex=np.repeat(np.array(ex),3,0); s.exl=np.array(exl).reshape(-1,3); s.pai=np.array(pai+list(range(nf,len(s.F)))); s.F=F+s.F[nf:]; s.C=C+s.C[nf:]; s.Tb=s.T; s.T=s.T[s.pai]; s.nb=s.n; s.V=s.enche(s.V); s.n=len(s.V)
        s.M=np.vstack([s.M,np.einsum('nj,njk->nk',s.exl,s.M[s.ex])])
    def enche(s,V): return np.vstack([V[:s.nb],np.einsum('nj,njk->nk',s.exl,V[s.ex])])
    def sombra(s,**k):
        q=Pecas(s.c); q.V,q.F=s.base; q.T=s.Tb.copy(); q.sombra(**k); s.T=q.T[s.pai]
def risca(P,riscos):
    """riscos = [(pontos (n,3), larguras (n))]; campo > 0 dentro da listra"""
    o=np.full(len(P),-1.)
    for Q,W in riscos:
        lo,hi=Q.min(0)-.05,Q.max(0)+.05; m=np.where(np.all((P>lo)&(P<hi),1))[0]
        if not len(m): continue
        p=P[m]; b=np.full(len(m),-1.)
        for i in range(len(Q)-1): ab=Q[i+1]-Q[i]; h=np.clip((p-Q[i])@ab/(ab@ab+1e-12),0,1); b=np.maximum(b,W[i]+(W[i+1]-W[i])*h-np.maximum(0,np.linalg.norm(p-Q[i]-h[:,None]*ab,axis=1)-.0028))
        o[m]=np.maximum(o[m],b)
    return o
LEN=((0,.12),(.10,.62),(.34,1.),(.62,.74),(1,.0))      # perfil: engorda depois da raiz e acaba em ponta
PON=((0,0),(.28,.8),(.5,1.),(.75,.7),(1,.0))           # ponta dos dois lados
def listras(c,bvh):
    g=np.random.default_rng(8); R=[]
    def poe(P,W,pf=LEN,liso=1):
        P=np.array(P); P=curva(P,5)[0]; P=np.array([np.array(bvh.find_nearest(Vector(p))[0]) for p in P]); W=np.maximum(0,W*1.55-.0022); t=np.linspace(0,1,len(P)); W_=W*np.interp(t,*zip(*pf)); R.append((P,W_))
    j=lambda a:(g.random()-.5)*2*a
    for s in(-1,1):
        # dorso e flanco: descem do espinhaco e afinam; entre elas, curtas que sobem do ventre
        for y,a1,sl,W in((-.255,96,-.030,.0125),(-.200,120,-.020,.0125),(-.142,132,-.012,.0130),(-.082,128,-.004,.0130),(-.022,136,.004,.0130),(.038,126,.010,.0130),(.096,112,.016,.0130),(.152,84,.020,.0130),(.206,76,.026,.0125)):
            a0=-3 if s>0 else 2; n=9; aa=np.linspace(a0,a1+j(7),n); yy=y+j(.007)+sl*np.linspace(0,1,n)+.010*np.sin(np.linspace(0,1,n)*5+j(2)); P=[c.raio((0,q,z_(.545)),(s*S(rad(a)),0,Co(rad(a))),0)[0] for a,q in zip(aa,yy)]; poe(P,W)
        for y in(-.112,-.050,.010):
            aa=np.linspace(150,96+j(8),6); P=[c.raio((0,y+j(.003)-.012*t,z_(.52)),(s*S(rad(a)),0,Co(rad(a))),0)[0] for t,a in zip(np.linspace(0,1,6),aa)]; poe(P,.0085,PON)
        # garupa: abrem em leque sobre a anca e a coxa, para tras
        for (y0,z0),(y1,z1),(y2,z2),W in(((.262,.700),(.232,.600),(.205,.520),.0125),((.318,.700),(.292,.600),(.250,.500),.0135),((.374,.690),(.360,.600),(.312,.490),.0130),((.424,.660),(.430,.580),(.385,.480),.0120)):
            t=np.linspace(0,1,8)[:,None]; q=A(y0,z0)*(1-t)**2+2*A(y1,z1)*t*(1-t)+A(y2,z2)*t*t; P=[]
            for k,(y,z) in enumerate(q):
                o=A(0,y*.8+.30*.2,z_(.56)); d=A(s*(.03+.42*(k/7)**.7),y-o[1],z_(z)-o[2]); P.append(c.raio(A(0,y,z_(.56)) if k<3 else A(0,y,z_(z)),A(s*(.02+.10*k),0,z_(z)-z_(.56)) if k<3 else A(s,0,0),0)[0])
            poe(P,W)
        # coxa e perna de tras: meias-luas que saem de tras e afinam para a frente
        L=VOL[ITR]; LFr=VOL[IFR]
        def anel(Lf,t,a0,a1,sobe,W,pf=LEN,n=7):
            i=np.interp(t,Lf.T,np.arange(len(Lf.T))); k=int(min(i,len(Lf.S)-2)); h=i-k; E=Lf.S[k]*(1-h)+Lf.S[k+1]*h; N=Lf.N[k]*(1-h)+Lf.N[k+1]*h; D=Lf.D[k]; P=[]
            for u in np.linspace(0,1,n): a=rad(a0+(a1-a0)*u); o=A(s*E[5],E[0],E[1])-A(0,*D)*sobe*u; d=A(s*S(a),*(-N*Co(a))); P.append(c.raio(o,d,0,mx=.24)[0])
            poe(P,W,pf)
        for q in(((.402,.494),(.360,.452),(.306,.436),(.258,.444),.0115),((.386,.432),(.346,.396),(.292,.382),(.236,.392),.0110),((.362,.368),(.328,.340),(.280,.332),(.236,.348),.0100)):
            Q=np.array(q[:4]); P=[c.raio((s*.10,y,z_(zz)),(s,0,0),0,mx=.2)[0] for y,zz in Q]; poe(P,q[4])
        for t,a0,a1,so,W in((3.30,-30,120,.004,.0095),(3.95,-40,115,.0,.0085),(4.6,-40,110,.0,.0075),(6.0,-60,100,.0,.0070),(6.7,-60,95,.0,.0065)): anel(L,t,a0,a1,so,W)
        for t,a0,a1,so,W in((.62,30,140,.016,.0110),(1.15,10,135,.012,.0110),(1.75,-20,128,.010,.0100),(2.45,-30,122,.004,.0090),(3.15,-35,118,.0,.0080),(3.85,-40,112,.0,.0070)): anel(LFr,t,a0,a1,so,W)
        # espadua: duas diagonais que acompanham a escapula
        for (y0,z0),(y1,z1),(y2,z2),W in(((-.245,.700),(-.292,.620),(-.300,.540),.0120),((-.305,.690),(-.352,.600),(-.350,.520),.0110)):
            t=np.linspace(0,1,8); P=[c.raio(A(0,(1-u)**2*y0+2*u*(1-u)*y1+u*u*y2,z_(.55) if u<.25 else z_((1-u)**2*z0+2*u*(1-u)*z1+u*u*z2)),A(s*(.10 if u<.12 else .6 if u<.25 else 1),0,1 if u<.12 else .8 if u<.25 else 0),0)[0] for u in t]; poe(P,W)
        # pescoco: colares abertos embaixo
        N=VOL[1]
        for t,a1,W in((1.35,104,.0110),(1.85,112,.0110),(2.35,108,.0100)):
            k=int(t*4); E=N.S[k]; P=[c.raio((0,E[0]-.0*u,E[1]),A(s*S(rad(a1*u)),*(N.N[k]*Co(rad(a1*u))+N.D[k]*-.25*u)),0)[0] for u in np.linspace(-.02,1,8)]; poe(P,W)
        # cabeca: testa, sobrancelha, bochecha
        def face(q,W,pf=PON,de=(0,-.02,0)): P=[c.raio(h3(*de),h3(x*s,a,b)-h3(*de),0,mx=.3)[0] for x,a,b in q]; poe(P,W*HK,pf)
        face([(.012,.066,.090),(.020,.040,.104),(.018,.010,.112),(.030,-.020,.112)],.0062)
        face([(.034,.066,.088),(.050,.046,.096),(.058,.016,.100),(.076,-.012,.092)],.0070)
        face([(.064,.056,.082),(.080,.036,.080),(.094,.006,.072)],.0062)
        face([(.000,.036,.110),(.000,.010,.115),(.000,-.030,.110)],.0050)
        face([(.080,.078,.018),(.100,.040,.012),(.118,-.004,.004),(.112,-.050,.004)],.0066)
        face([(.090,.052,-.030),(.110,.018,-.036),(.118,-.022,-.040),(.108,-.062,-.040)],.0066)
        face([(.082,.032,-.072),(.100,.000,-.082),(.104,-.040,-.084)],.0062)
        face([(.030,-.050,.105),(.060,-.056,.095),(.095,-.058,.062)],.0070)
    return R
IFR=next(i for i,v in enumerate(VOL) if isinstance(v,Loft) and 'canela#' in str(v.ossos)); ITR=next(i for i,v in enumerate(VOL) if isinstance(v,Loft) and 'gaskin#' in str(v.ossos))
def camadas(c,bvh):
    ax=lambda P:np.abs(P[:,0]); tr=VOL[0]; pe=VOL[1]; cb=lambda P:((P[:,1:]-HC)@_f/HK,(P[:,1:]-HC)@_u/HK,ax(P)/HK)
    def bola(P,x,a,b,r,e=(1,1,1)): A_,B_,X=cb(P); return r-np.sqrt(((X-x)/e[0])**2+((A_-a)/e[1])**2+((B_-b)/e[2])**2)
    def tronco(P,q):
        zb=np.interp(P[:,1],[-.43,-.36,-.16,.10,.22,.33,.45],[z_(v) for v in(.50,.44,.400,.436,.475,.48,.48)]); v=zb+q-P[:,2]; v=np.where(P[:,1]>-.02,np.minimum(v,np.interp(P[:,1],[-.02,.10],[.150,.052])+q*.5-ax(P)),v); v=np.where(P[:,1]<-.175,np.minimum(v,(.080+q-ax(P))),v); return np.where(P[:,2]<z_(.33),-1,v)
    def perna(P,q):
        x=np.where(P[:,1]<0,XF,XT); tr_=P[:,1]>0; return np.where(P[:,2]<z_(.50),(x-np.where(tr_,.042,.030)+q*np.where(tr_,.6,1))-ax(P)-np.where(tr_,.9,.45)*np.maximum(0,P[:,2]-z_(.30 if 1 else 0)-np.where(tr_,0,z_(.04))),-1)
    def garganta(P,q):   # embaixo do pescoco e frente do peito
        I,h=pe.acha(P); t=pe.T[I]+h/4; L=pe.S[I]; v=((P[:,1:]-L[:,:2])*pe.N[I]).sum(1); r=np.where(t<.4,-1,np.where(P[:,1]<-.28,-v/L[:,3]*.10-.050+q,-1)); r=np.where(cb(P)[0]>-.02,-1,r); peito=np.where((P[:,1]<-.30)&(P[:,2]<z_(.60)),(.062+q-ax(P)),-1); return np.maximum(r,peito)
    def rosto(P,q):
        A_,B_,X=cb(P); m=np.max([bola(P,.036,.165*FL_,-.046,.050+q),bola(P,0,.150*FL_,-.09,.055+q,(1.2,1,1)),bola(P,.100,-.005,-.070,.054+q,(1,1.1,.9)),bola(P,.056,.090,.066,.015+q*.5,(1.7,1.2,.7)),bola(P,.078,.092,-.012,.016+q,(1.3,1.3,.7))],0); return np.where(A_<-.10,-1,m)
    def baixo(P): A_,B_,X=cb(P); return np.where((A_>-.09),-.075-B_,-1)
    claro=lambda q:lambda P:np.max([tronco(P,q),perna(P,q),garganta(P,q),rosto(P,q*.18),np.where(P[:,2]<.105,.062+q*.6-P[:,2],-1)*(0 if 0 else 1),baixo(P)+q*.3],0)
    def dorso(P):
        d=.052*(1+.35*np.sin(P[:,1]*31))-ax(P); top=np.where((P[:,2]>z_(.60))&(P[:,1]>-.50),d,-1); A_,B_,X=cb(P); return np.maximum(top,np.where((B_>.05)&(A_<.075)&(A_>-.14),np.minimum(.034,.030*(1-A_/.075))-X,-1))
    L=[('pelo2',dorso,None),('meio',claro(.022),None),('claro',claro(0.),None)]
    if not LEAO: R=listras(c,bvh); L.append(('listra',lambda P:risca(P,R),None))
    # contorno do olho e lacrimal
    lac=[]
    for s in(-1,1): Q=np.array([h3(x*s,a,b) for x,a,b in((.044,.112*(1+.3*(FL_-1)),.018),(.040,.126,-.004),(.046,.138,-.022))]); Q=np.array([np.array(bvh.find_nearest(Vector(q))[0]) for q in Q]); lac.append((Q,A(.008,.005,.0)*HK))
    L+=[('risco',lambda P:risca(P,lac),None),('orelha',lambda P:.007-P[:,2],None)]; return L
def monta(det=1.):
    c=Corpo(VOL); V,F=c.malha(.0072,int(2700*det),ondedetalhe,sig=.46,it=22,cache='/home/claude/mont6/cache_'+('leao' if LEAO else 'tigre')); p=PecasF(c); g=np.random.default_rng(5)
    V=np.array(V); V[:,2]=np.maximum(V[:,2],0); F=[tuple(f) for f in F]; nf=len(F); p.poe(V,F,['pelo']*nf,None,[1+.030*(g.random()-.5)*2 for _ in F]); bvh=BVHTree.FromPolygons([tuple(v) for v in V],F); p.bvh=bvh; p.nm=len(V)
    cabeca(p); patas(p); arreio(p); p.mec=[]
    if LEAO: juba(p)
    else: bochecha(p)
    cauda(p); p.fecha(); p.recorta(nf,camadas(c,bvh)); return p
# ---------------------------------------------------------------- cabeca
K1={'cabeca':1.}
def noface(p,de,q,n_=None,e=0.):
    """ponto da malha na direcao q (quadro da cabeca), visto de 'de'"""
    o=h3(*de); d=h3(*q)-o; d/=np.linalg.norm(d); h=p.bvh.ray_cast(Vector(o+d*.4),Vector(-d),.4); P=np.array(h[0]) if h[0] is not None else h3(*q); n=np.array(h[1]) if h[0] is not None else d; return P+n*e,n
def cabeca(p):
    for s in(-1,1):
        # olho: contorno escuro, iris ambar, pupila e luz
        o,_=noface(p,(s*.03,-.02,.02),(s*.066,.108,.030)); n=A(s*.62,0,0)+FW*.76+UP*.10; n/=np.linalg.norm(n); u=np.cross(UP,n); u/=np.linalg.norm(u); u*=np.sign(u@FW) ; w=np.cross(n,u); w*=np.sign(w@UP); u=u*.95-w*.24; u/=np.linalg.norm(u); w=np.cross(n,u); w*=np.sign(w@UP)
        pt=[(-.026,.004),(-.012,.013),(.008,.012),(.025,-.002),(.010,-.010),(-.012,-.009)]; o=o+n*.002; M_=lambda k,h:[o+(u*a+w*b)*k*1.10*HK+n*h for a,b in pt]
        V,F=grade([M_(1.42,-.010),M_(1.30,.006),M_(.92,.009)],1); F.append(tuple(range(12,18))); p.poe(V,F,['risco']*12+['olho'],K1)
        q=[(-.0045,.0),(-.002,.0105),(.0045,.0105),(.0065,.0),(.004,-.0085),(-.002,-.0085)]; V=[o+(u*(a+.002)+w*b)*HK+n*.0105 for a,b in q]; p.poe(V,[tuple(range(6)),tuple(range(6))[::-1]],'pupila',K1)
        V,F=caixa6(o+(u*-.006+w*.0062)*HK+n*.011,u*.0036,w*.0032,n*.0015); p.poe(V,F,'brilho_olho',K1)
        # palpebra de cima: laje que da o olhar bravo
        V=[o+(u*a+w*b)*HK+n*h for a,b,h in((-.036,.012,.003),(-.012,.0175,.014),(.012,.0150,.014),(.036,.000,.003),(-.034,.022,-.006),(-.010,.029,.004),(.014,.026,.004),(.034,.010,-.006))]; F=[(0,1,5,4),(1,2,6,5),(2,3,7,6)]; F=F if np.dot(np.cross(V[1]-V[0],V[4]-V[0]),n)>0 else [f[::-1] for f in F]; p.poe(V,F,'claro' if not LEAO else 'meio',K1)
        # orelha arredondada em concha; no tigre, a mancha clara atras
        b=h3(s*.084,-.034,.078) if not LEAO else h3(s*.098,-.028,.094); ei=A(s*.66,0,0)+UP*.80-FW*.18; ei/=np.linalg.norm(ei); fr=FW*.86+A(s*.42,0,0); fr-=ei*(fr@ei); fr/=np.linalg.norm(fr); la=np.cross(ei,fr); H=.064*HK*(1. if not LEAO else 1.22); R=[]
        for h,w_,t_ in((-.35,.036,.026),(.10,.043,.025),(.50,.042,.020),(.82,.030,.013),(1.0,.015,.007)): R.append([b+ei*H*h+la*w_*HK*a+fr*t_*HK*q for a,q in((-.80,.80),(-1.05,-.05),(-.50,-.95),(.50,-.95),(1.05,-.05),(.80,.80),(.0,-.30))])
        V,F=grade(R,1); T_='listra' if not LEAO else 'crina2'; C=[]
        for i in range(4): C+=[['meio','pelo','pelo','pelo','meio','orelha','orelha'],['meio','pelo2','claro' if not LEAO else 'pelo2','claro' if not LEAO else 'pelo2','meio','orelha','orelha'],['meio',T_,T_,T_,'meio','orelha','orelha'],['meio',T_,T_,T_,'meio','orelha','orelha']][i]
        F.append(tuple(28+j for j in range(7))); C.append(T_); p.poe(V,F,C,{'orelha'+('E' if s>0 else 'D'):1.})
        # tufo claro dentro da orelha
        for q in(-.4,.35): P=np.array([b+la*q*.03*HK+fr*.012+ei*H*h for h in(-.10,.22,.50)]); Kk,F=mecha(.010*HK,.005,3,(1.,.8,.15)); p.poe(veste(Kk,P,np.tile(la,(3,1)),np.tile(fr,(3,1))),F,'meio',{'orelha'+('E' if s>0 else 'D'):1.})
        # boca
        P=[noface(p,(0,.10*FL_,-.055),(s*x,a*FL_,b_),e=.0025) for x,a,b_ in((.010,.205,-.066),(.034,.196,-.074),(.060,.150,-.070),(.072,.105,-.052))]; V=[]; [V.extend([q+UP*d*HK for d in(-.0042,.0042)]) for q,_ in P]; F=[(2*i,2*i+1,2*i+3,2*i+2) for i in range(3)]; p.poe(V,F+[f[::-1] for f in F],'risco',K1)
        # pintas dos bigodes
        for a,b_ in((.178,-.036),(.158,-.046),(.160,-.030)):
            q,n=noface(p,(0,.10*FL_,-.04),(s*.07,a*FL_,b_),e=.002); t=np.cross(n,UP); t/=np.linalg.norm(t); r=np.cross(t,n); V=[q+t*.0036*HK*x+r*.0036*HK*y for x,y in((-1,0),(0,-1),(1,0),(0,1))]; p.poe(V,[(0,1,2,3),(3,2,1,0)],'risco',K1)
        if not LEAO:   # dente de sabre: lamina curva para tras
            r0=h3(s*.037,.176,-.052); R=[]
            for t,rr in((0,.026),(.22,.026),(.5,.0215),(.78,.0130),(1.,.0018)): q=r0-UP*.168*t*HK+FW*(.020*S(math.pi*t*.8)-.030*t*t)*HK+A(s*.010*t,0,0); R.append([q+A(Co(a)*rr*.80,0,0)+FW*S(a)*rr*1.25 for a in(TAU*(k+.5)/6 for k in range(6))])
            V,F=grade(R,1); F=F if np.dot(np.cross(V[F[0][1]]-V[F[0][0]],V[F[0][3]]-V[F[0][0]]),V[F[0][0]]-r0)>0 else [f[::-1] for f in F]; p.poe(V,F,'dente',K1)
        else:
            q=h3(s*.036,.178*FL_,-.064); V=[q+A(x,0,0)+FW*y for x,y in((-.008,-.007),(.008,-.007),(.0,.010))]+[q-UP*.034]; p.poe(V,[(0,1,3),(1,2,3),(2,0,3)],'claro',K1)
    # nariz: cunha larga em cima
    a0=.196*FL_; V=[h3(*q) for q in((-.021,a0-.018,.010),(.021,a0-.018,.010),(-.028,a0+.004,-.001),(.028,a0+.004,-.001),(-.014,a0+.012,-.018),(.014,a0+.012,-.018),(-.032,a0-.026,-.004),(.032,a0-.026,-.004),(0,a0+.006,-.036))]
    p.poe(V,[(0,2,3,1),(2,4,5,3),(0,6,2),(6,4,2),(1,3,7),(3,5,7),(4,8,5),(6,8,4),(7,5,8)][:],['nariz']*2+['risco']*4+['risco']*3,K1)
def bochecha(p):
    """suicas do tigre: blocos claros com ponta escura atras do rosto"""
    for s in(-1,1):
        for i,(a,b,l,dw,cl) in enumerate(((-.020,-.018,.080,-.35,'pelo'),(-.012,-.052,.100,-.70,'claro'),(.000,-.084,.110,-1.1,'claro'),(.030,-.104,.085,-1.9,'claro'))):
            q,n=noface(p,(0,-.02,-.02),(s*.12,a,b),e=-.008); d=-FW+UP*dw+A(s*.42,0,0); d/=np.linalg.norm(d); P=np.array([q,q+d*l*.45*HK+n*.012,q+d*l*HK+n*.004]); la=np.cross(d,n); Kk,F=mecha(.026*HK,.014,3,(1.,.92,.12)); p.poe(veste(Kk,P,np.tile(la,(3,1)),np.tile(n,(3,1))),F,cl,K1,[1.,.95,1.03,.97][i])
# ---------------------------------------------------------------- patas: quatro dedos grossos, garra e almofada
def patas(p):
    for s in(-1,1):
        L='E' if s>0 else 'D'
        for X,pv,nm in((XF,PF,'f'),(XT,PT,'t')):
            k=1.32 if nm=='f' else 1.24
            for i,(dx,fr,ab) in enumerate(((-.046,.040,-.20),(-.016,.058,-.05),(.016,.058,.05),(.046,.040,.20))):
                D=A(ab*s,-1,0); D/=np.linalg.norm(D); T=A(D[1],-D[0],0); T=T*np.sign(T[0]); o=A(s*(X+dx*k),pv[0],0); r=.0195*k; R=[]
                for t,h,w in((-.020,.052,.95),(.008,.056,1.08),(.034,.046,1.08),(.052,.026,.80)):
                    t_=t+(fr-.052)*(1 if t>0 else .5); R.append([o+D*t_*k+T*r*w*x+A(0,0,z) for x,z in((-.85,.0),(-1.05,h*k*.45),(-.55,h*k),(.55,h*k),(1.05,h*k*.45),(.85,.0))])
                V,F=grade(R,1); F+=[tuple(range(18,24)),tuple(range(6))]; c0=np.array(R).mean((0,1)); F=[f if np.dot(np.cross(V[f[1]]-V[f[0]],V[f[2]]-V[f[0]]),V[list(f)].mean(0)-c0)>0 else f[::-1] for f in F]
                C=['claro' if len(f)==6 or V[list(f)].mean(0)[2]>.004 else 'orelha' for f in F]; p.poe(V,F,C,{'dedo'+nm+L:1.},[1.,.96,1.03,.98][i])
                e=o+D*(fr-.004)*k+A(0,0,.030); G=[e+T*x*.0085+A(0,0,z*.0100) for x,z in((-1,-.6),(1,-.6),(0,1))]+[e+D*.040-A(0,0,.022)]; p.poe(G,[(0,1,3),(1,2,3),(2,0,3)] if s>0 or 1 else 0,'garra',{'dedo'+nm+L:1.}); 
# ---------------------------------------------------------------- arreio
def anel_c(p,o,ds,L,larg,cl,esp=.007,fecha=0,W=None,off=.0,mx=.45):
    O=np.array([o]*len(ds) if np.ndim(o)==1 else o,float); P=p.c.raio(O,ds,off,mx=mx); N=p.c.normal(P); V,F=fita(P,N,[L]*len(P) if np.ndim(L)==1 else L,larg,esp,fecha); p.poe(V,F,cl,W); return P,N
def pingente(p,q,W,cl='barra',k=1.):
    V,F=tubo([q,q-A(0,0,.018*k),q-A(0,0,.030*k),q-A(0,0,.064*k)],[.006*k,.011*k,.009*k,.016*k],6); p.poe(V,F,['metal']*12+[cl]*(len(F)-12),W)
def joia(p,q,n,r,W,alto=1.2):
    n=A(*n); n/=np.linalg.norm(n); t=np.cross(n,(0,0,1)); t/=np.linalg.norm(t); w=np.cross(t,n); R=[[q+n*h+(t*S(a)+w*Co(a)*alto)*k*r for a in(TAU*(j+.5)/6 for j in range(6))] for h,k in((-.006,1.45),(.007,1.38),(.009,1.02))]; V,F=grade(R,1); F=F if np.dot(np.cross(V[F[0][1]]-V[F[0][0]],V[F[0][3]]-V[F[0][0]]),V[0]-q)>0 else [f[::-1] for f in F]; p.poe(V,F,'metal',W)
    R=[[q+n*h+(t*S(a)+w*Co(a)*alto)*k*r for a in(TAU*(j+.5)/6 for j in range(6))] for h,k in((.008,1.),(.018,.62))]; V,F=grade(R,1); F.append(tuple(range(6,12))); F=F if np.dot(np.cross(V[F[0][1]]-V[F[0][0]],V[F[0][3]]-V[F[0][0]]),V[0]-q)>0 else [f[::-1] for f in F]; p.poe(V,F,'gema',W)
def arreio(p):
    c=p.c; PE={'peito':1.}; zc=SELA-.155; z=lambda v:v+DZ
    # ---- manta com barra em volta e bico atras
    ys=np.array([-.190,-.154,-.080,.010,.090,.148,.184]); an=np.array([0,16,34,54,72,86,100.])
    for s in(-1,1):
        def pt(off):
            P=[]
            for i,y in enumerate(ys):
                r=[]
                for j,a in enumerate(an): a_=a+(9*max(0,1-abs(y-.0)/.17) if j>3 else 0)*(j-3)/3; d=A(s*S(rad(a_)),0,Co(rad(a_))); r.append(c.raio((0,y,zc),d,off)[0])
                P.append(r)
            return np.array(P)
        E_=pt(.013); I_=pt(.001); V,F=grade(E_); C=[]; T=[]
        for i in range(6):
            for j in range(6): C.append('barra' if i in(0,5) or j==5 else 'manta'); T.append(.93 if j==3 else 1.)
        a,b=E_.shape[:2]; n=len(V); per=[(0,j) for j in range(b)]+[(i,b-1) for i in range(1,a)]+[(a-1,j) for j in range(b-2,-1,-1)]; V=np.vstack([V,[I_[q] for q in per]]); F+=[(per[k][0]*b+per[k][1],per[k+1][0]*b+per[k+1][1],n+k+1,n+k) for k in range(len(per)-1)]; C+=['barra']*(len(per)-1); T+=[.85]*(len(per)-1); p.poe(V,F,C,None,T)
        for y in((-.166,-.085,.010,.095,.160) if BORLA else (.160,)):
            a_=99+(9*max(0,1-abs(y)/.17)); q=c.raio((0,y,zc),(s*S(rad(a_)),0,Co(rad(a_))),.016)[0]; pingente(p,q,None,'gema' if 0 else 'barra')
        # medalhoes da manta (tigre: botoes; leao: gema com pingente)
        if LEAO: q=c.raio((0,.128,zc),(s*S(rad(66)),0,Co(rad(66))),.012)[0]; joia(p,q,(s,0,.35),.017,None,1.25)
        else:
            for y in(-.128,.128):
                q=c.raio((0,y,zc),(s*S(rad(66)),0,Co(rad(66))),.013)[0]; n=c.normal(q[None])[0]; t=A(0,1,0); w=np.cross(n,t); R=[[q+n*h+(t*S(a)+w*Co(a))*r for a in(TAU*k/6 for k in range(6))] for h,r in((-.004,.019),(.007,.016),(.010,.006))]; V,F=grade(R,1); F.append(tuple(range(12,18))); F=F if np.dot(np.cross(V[F[0][1]]-V[F[0][0]],V[F[0][3]]-V[F[0][0]]),V[0]-q)>0 else [f[::-1] for f in F]; p.poe(V,F,'metal',None)
    # ---- sela: assento cavado e dois arcoes
    st=[(-.168,z(.836),.034,.050),(-.150,z(.842),.040,.066),(-.118,z(.800),.050,.082),(-.060,z(.770),.066,.098),(.010,z(.768),.078,.110),(.066,z(.792),.084,.116),(.100,z(.838),.082,.118),(.118,z(.846),.074,.112)]
    for s in(-1,1):
        R=[]
        for y,zz,w0,w1 in st: e=c.raio((0,y,zc),(s*.80,0,.60),.026)[0]; R.append([(0,y,zz-.006),(s*w0*.6,y,zz),(s*w0,y,zz-.004),(s*w1,y,(zz-.004+e[2])/2+.012),e])
        V,F=grade(R); C=['sela' if j<2 else 'sela2' if i in(0,1,5,6) else 'sela' for i in range(7) for j in range(4)]; T=[1.06 if j<2 and 2<=i<=4 else 1. for i in range(7) for j in range(4)]
        n=len(V); V=np.vstack([V,[(0,-.160,z(.70))],[(0,.112,z(.70))]]); F+=[(j,j+1,n) for j in range(4)]+[(35+j,35+j+1,n+1) for j in range(4)]; C+=['sela2']*8; T+=[.9]*8; p.poe(V,F,C,PE,T)
        for i in(0,7): q=np.array(R[i],float)[:4]+A(0,-.003 if i==0 else .003,.004); V,F=tubo(q,[.0092,.0092,.0092,.007],5); p.poe(V,F,'metal',PE)
        ya=[(-.135,z(.625)),(-.112,z(.535)),(-.045,z(.495)),(.035,z(.515)),(.072,z(.605))]; top=[(-.150,z(.755)),(-.112,z(.745)),(-.04,z(.735)),(.035,z(.735)),(.092,z(.755))]; R=[]
        for t in(0,.5,1): R.append([c.raio((0,y0*(1-t)+y1*t,z0*(1-t)+z1*t),(s,0,0),.026 if t<1 else .022)[0] for (y0,z0),(y1,z1) in zip(top,ya)])
        I_=[c.raio((0,y,zz),(s,0,0),.008)[0] for y,zz in ya]; R.append(I_); V,F=grade(R); p.poe(V,F,['sela']*8+['sela2']*4,PE,[1.]*4+[.94]*4+[.9]*4)
        a0=c.raio((0,-.045,z(.68)),(s,0,0),.033)[0]; a1=c.raio((0,-.050,z(.57)),(s,0,0),.033)[0]; a2=A(s*(abs(a1[0])+.006),-.052,z(.492)); P=[a0,a1,a2]; V,F=fita(P,[(s,0,0)]*3,[(0,1,0)]*3,.024,.006); p.poe(V,F,'couro',PE); V,F=caixa6(a1+A(s*.006,0,.035),(.005,0,0),(0,.017,0),(0,0,.013)); p.poe(V,F,'metal',PE)
        e=a2-A(0,0,.002); R=[e+A(s*.004,y,zz) for y,zz in((0,.0),(-.030,-.024),(-.036,-.064),(.0,-.070),(.036,-.064),(.030,-.024))]; V,F=tubo(R,.0085,5,1); p.poe(V,F,'metal',PE); V,F=caixa6(e+A(s*.004,0,-.070),(.022,0,0),(0,.034,0),(0,0,.007)); p.poe(V,F,'metal',PE)
        q=c.raio((0,.128,zc),(s*.72,0,.70),.020)[0]; V,F=caixa6(q,(.010,0,0),(0,.012,0),(0,0,.010)); p.poe(V,F,'metal',PE)
    # ---- barrigueira
    anel_c(p,(0,-.100,zc),[A(S(rad(a)),0,Co(rad(a))) for a in np.linspace(94,266,13)],A(0,1,0),.042,'couro',.007)
    # ---- peitoral com placas e medalha
    fi=np.linspace(0,1,8)
    for s in(-1,1):
        O=[];D=[]
        for u in fi: a=rad(88*(1-u)); zz=z_(.610)-.105*sm(u*1.05); O.append((0,-.215-.03*u,zz)); D.append((s*S(a),-Co(a),0) if u<1 else (0,-1,0))
        P=c.raio(O,D,.0,mx=.40); N=c.normal(P); N[-1]=A(0,-1,.1); V,F=fita(P,N,[(0,0,1)]*8,.070,.007); p.poe(V,F,'barra',None); V,F=fita(P,N,[(0,0,1)]*8,.044,.012); p.poe(V,F,'couro',None)
        for i in((2,4,5) if not NEVE else (2,)): t=np.cross(N[i],(0,0,1)); w=np.cross(t,N[i]); V,F=caixa6(P[i]+N[i]*.011,t*.013,w*.017,N[i]*.004); p.poe(V,F,'metal',None)
        if NEVE:   # duas placas em losango no peito
            for i in(4,5): t=np.cross(N[i],(0,0,1)); t/=np.linalg.norm(t); w=np.cross(t,N[i]); q=P[i]-A(0,0,.008); R=[[q+N[i]*h+t*x*k+w*y*k for x,y in((0,.050),(.030,0),(0,-.050),(-.030,0))] for h,k in((.004,1.),(.017,.94),(.019,.62))]; V,F=grade(R,1); F.append((8,9,10,11)); F=F if np.dot(np.cross(V[F[0][1]]-V[F[0][0]],V[F[0][3]]-V[F[0][0]]),V[0]-q)>0 else [f[::-1] for f in F]; p.poe(V,F,['metal']*4+['barra']*4+['metal'],None)
    m=P[-1]+N[-1]*.012; joia(p,m,N[-1],.026,None,1.25)
    if BORLA: pingente(p,m-A(0,.0,.040),None,'barra',1.2); 
    P=c.raio([(0,-.25,z_(v)) for v in(.49,.46,.43,.41)],[(0,-1,v) for v in(0,-.25,-.6,-1.2)],0,mx=.4); V,F=fita(P,c.normal(P),[(1,0,0)]*4,.028,.007); p.poe(V,F,'couro',None)
    # ---- cabecada
    anf=lambda n:np.linspace(0,360,n,endpoint=False); vo=lambda a:A(S(rad(a)),0,0)+UP*Co(rad(a)); af=.140*FL_
    R=[noface(p,(0,af,-.030),(S(rad(a))*.12,af,-.030+Co(rad(a))*.12)) for a in anf(12)]; V,F=fita([r[0] for r in R],[r[1] for r in R],[FW]*12,.020,.006,1); p.poe(V,F,'couro',K1)
    for s in(-1,1):
        P=[noface(p,(0,a,b),(s*.2,a,b)) for a,b in((af,-.030),(.075,-.028),(.022,-.018),(-.026,-.004),(-.066,.020))]; V,F=fita([r[0] for r in P],[r[1] for r in P],[UP]*5,.018,.006); p.poe(V,F,'couro',K1)
        q,n=P[0]; R=[q+n*.006-UP*.012+(FW*S(a)+UP*Co(a))*.017 for a in(TAU*k/8 for k in range(8))]; V,F=tubo(R,.0052,4,1); p.poe(V,F,'metal',K1); q,n=P[2]; V,F=caixa6(q+n*.007,FW*.011,np.cross(FW,n)*.012,n*.004); p.poe(V,F,'metal',K1); b0=P[0][0]
        # redea: do focinho ao arcao
        P=[b0+A(s*.008,.012,-.004)]
        if not LEAO: G=((-.655,.655),(-.545,.655),(-.430,.690),(-.330,.725))
        else: G=((-.62,.80),(-.52,.79),(-.43,.80),(-.330,.80))
        for y,zz in G: r=c.raio((0,y,zz),(s,0,0),.014)[0] if c.campo(A((0,y,zz)))[0]<0 else A(s*.12,y,zz); P.append(r)
        P+=[A(s*.080,-.225,z(.835)),A(s*.030,-.166,z(.850))]; P=np.array(P); n=len(P); V,F=fita(P,np.tile(A(s,0,.15),(n,1)),[(0,-.3,1)]*n,.016,.005); u=np.repeat(np.linspace(0,1,n),4); w0=np.clip(1-u*1.9,0,1); wp=np.clip((u-.45)/.5,0,1); wn=1-w0-wp; p.poe(V,F,'couro',{'cabeca':w0,'pesc2':wn*.5,'pesc1':wn*.5,'peito':wp})
    if LEAO:   # diadema: aro de metal na testa, tres pontas e a gema
        Q=[(-.118,.030,.040),(-.092,.056,.074),(-.046,.078,.088),(0,.084,.094),(.046,.078,.088),(.092,.056,.074),(.118,.030,.040)]; R=[noface(p,(0,0,0),q) for q in Q]; V,F=fita([r[0] for r in R],[r[1] for r in R],[UP-FW*.6]*7,.024,.011); p.poe(V,F,'metal',K1)
        for x,a,b,h in((0,.070,.100,.070),(-.062,.062,.088,.050),(.062,.062,.088,.050)):
            q,n=noface(p,(0,0,0),(x,a,b)); d=UP*.95-FW*.35+A(x*3.2,0,0); d/=np.linalg.norm(d); t=np.cross(d,FW); t/=np.linalg.norm(t); V=[q+n*.004+t*.015,q+n*.016,q+n*.004-t*.015,q-n*.010,q+d*h*HK]; F=[(0,1,4),(1,2,4),(2,3,4),(3,0,4)]; F=F if np.dot(np.cross(V[1]-V[0],V[4]-V[0]),V[0]+V[1]-2*q)>0 else [f[::-1] for f in F]; p.poe(V,F,'metal',K1)
        q,n=noface(p,(0,0,0),(0,.086,.090)); joia(p,q+n*.010,n,.017,K1,1.3)
# ---------------------------------------------------------------- juba
JU=[(*hl(-.012,.000),.124,.130,.126),(*hl(-.080,-.004),.152,.182,.200),(-.445,.825,.156,.215,.225),(-.350,.750,.150,.245,.225),(-.262,.675,.125,.235,.205),(-.200,.640,.100,.185,.175)] if LEAO else None
if LEAO: JS,JT=curva(JU,6); JD=np.gradient(JS[:,:2],axis=0); JD/=np.linalg.norm(JD,axis=1,keepdims=True); JN=np.stack([-JD[:,1],JD[:,0]],1); JN*=np.sign(JN[:,1:2]); JL=np.r_[0,np.cumsum(np.linalg.norm(np.diff(JS[:,:2],axis=0),axis=1))]; JL/=JL[-1]
def pju(u,a,off=0.):
    """ponto e normal da juba: u 0..1 do rosto ao ombro, a graus (0 em cima, 180 embaixo)"""
    i=np.interp(u,JL,np.arange(len(JL))); k=int(min(i,len(JL)-2)); h=i-k; m=lambda Z:Z[k]*(1-h)+Z[k+1]*h; E=m(JS); N=m(JN); D=m(JD); c_,s_=Co(rad(a)),S(rad(a)); r=E[2] if c_>0 else E[3]; n=A(s_/E[4],*(N*c_/r)); n/=np.linalg.norm(n); return A(s_*E[4],*(E[:2]+N*c_*r))+n*off,n,A(0,*D)
def wju(u): c0=sm((.42-u)/.40); pe=sm((u-.62)/.36); m=max(0,1-c0-pe); return {'cabeca':c0,'pesc2':m*.55,'pesc1':m*.45,'peito':pe}
def juba(p):
    g=np.random.default_rng(4); na=14; us=np.linspace(0.02,.97,9); R=[[pju(u,TAU and 360*j/na)[0] for j in range(na)] for u in us]; V,F=grade(R,1); V=np.array(V); c0=A(0,-.40,.76); q=F[na*4]; F=F if np.dot(np.cross(V[q[1]]-V[q[0]],V[q[2]]-V[q[0]]),V[q[0]]-c0)>0 else [f[::-1] for f in F]; W=[wju(u) for u in us for _ in range(na)]; p.poe(V,F,['crina2' if (i//na)<3 else 'crina3' for i in range(len(F))],{k:np.array([w[k] for w in W]) for k in W[0]})
    # camadas: (u da raiz, comprimento, quantas, largura, abre, cores)
    for cam,(u0,l0,n,wd,ab,cls) in enumerate(((.80,.21,13,.060,.030,('crina3','crina2')),(.56,.24,14,.062,.036,('crina2','crina3','crina2')),(.34,.24,14,.060,.042,('crina2','crina2','crina')),(.15,.22,14,.054,.046,('crina','crina','crina2')),(.0,.135,19,.036,.050,('crina0','crina0','crina')))):
        for i in range(n):
            a=360*(i+.5*(cam%2))/n+(g.random()-.5)*8; a=(a+180)%360-180; ba=sm((abs(a)-95)/70); l=l0*(1+.30*ba)*(1+.20*(g.random()-.5)); ns=6; P=[];N=[];L=[]
            to=sm((abs(a)-35)/50)
            if cam==4 and abs(a)>104: continue      # embaixo do queixo mandam as mechas compridas
            if cam==4: ba=0.; l*=.80+.20*to
            if cam==4 and abs(abs(a)-46)<11: continue      # lugar da orelha
            if cam==0 and abs(a)<50: l*=.62      # em cima, curta: ali comeca a sela
            for k in range(ns):
                t=k/(ns-1); u=u0+l*t/.52*(1-.55*ba); aa=a+np.sign(a)*t*16*(1-ba)*min(1,abs(a)/40); q,nn,D=pju(min(u,.995),aa,-.012 if k==0 else .010+.004*cam+(.020*to if cam==4 else 0)+ab*(.30+.70*to if cam==4 else 1)*t**1.6); q=q+D*max(0,u-.995)*.52-A(0,-.30,1)*ba*l*t*.62*t**.3
                if cam==4 and ba>0:      # queixo e bochecha: caem retas na frente das outras camadas
                    q0,n0_,_=pju(.0,a); bb=sm(ba*1.6); q=q*(1-bb)+bb*(q0+n0_*(-.014 if k==0 else .046+.034*t)+A(0,-.030-.030*t,-l*1.05*t)); nn=nn*(1-bb)+bb*(n0_+A(0,-.9,0)); nn/=np.linalg.norm(nn); D=D*(1-bb)+bb*A(0,.05,-1)
                P.append(q); N.append(nn); L.append(np.cross(nn,D))
            P=np.array(P); N=np.array(N); L=np.array(L); Kk,F=mecha(wd*(1+.12*(g.random()-.5)),.024,ns,(.80,1.,1.06,.96,.66,.10)); V=veste(Kk,P,L,N); w=wju(u0+.06); q=F[0]; ce=P.mean(0)
            f=F[2]; F=F if np.dot(np.cross(V[f[1]]-V[f[0]],V[f[2]]-V[f[0]]),N[0]+N[1])>0 or 1 else F
            a_,b_=p.poe(V,F,cls[i%len(cls)],w,[1.,.94,1.05,.98][(i*3+cam)%4]); p.mec.append(dict(a=a_,b=b_,K=Kk,P=P,L=L,N=N,lon=l,fase=u0,ba=float(ba),ang=a,cam=cam,to=float(to) if cam==4 else 1.))
# ---------------------------------------------------------------- cauda
CAU0=A(0,.425,z_(.610)); LC=.62 if LEAO else .66; ANE=(.0,.10,.19,.27,.345,.42,.49,.56,.625,.69,.75,.81,.865,.91,.96,1.)
def cauda(p):
    n=8; r=(lambda t:np.interp(t,(0,.12,.5,.85,1),(.050,.038,.030,.026,.020))) if LEAO else (lambda t:np.interp(t,(0,.10,.35,.8,.95,1),(.062,.052,.047,.043,.036,.016))); R=[[CAU0+A(S(a)*r(t),Co(a)*r(t),-LC*t) for a in(TAU*(j+.5)/n for j in range(n))] for t in ANE]; V,F=grade(R,1); F+=[tuple(range(n))[::-1],tuple((len(ANE)-1)*n+j for j in range(n))]
    if LEAO: C=['pelo']*len(F)
    else:
        C=[]
        for i in range(len(ANE)-1):
            anel=i in(2,4,6,8,10) or i>=12
            for j in range(n): baixo=Co(TAU*(j+1)/n)<-.5; C.append('listra' if anel else 'claro' if baixo else 'pelo')
        C+=['pelo','listra']
    c0=V.mean(0); f=F[8*5]; F=F if np.dot(np.cross(V[f[1]]-V[f[0]],V[f[2]]-V[f[0]]),(V[list(f)].mean(0)-c0)*A(1,1,0))>0 else [f[::-1] for f in F]
    a,b=p.poe(V,F,C,{'cauda':1.}); p.cau=dict(mio=(a,b),mec=[])
    if LEAO:
        for cam,(m,t0,t1,wd,rr) in enumerate(((6,.76,1.34,.040,.028),(6,.82,1.16,.036,.038))):
            for i in range(m):
                a_=TAU*(i+.5*cam)/m; ns=5; t=np.linspace(t0,t1,ns); pr=np.interp(np.linspace(0,1,ns),(0,.32,.65,1),(.7,1.45,.95,.04))*rr; Q=np.stack([t,S(a_)*pr,Co(a_)*pr],1); Kk,F=mecha(wd,.016,ns,(.7,1.,.86,.48,.04)); P=CAU0+np.stack([Q[:,1],Q[:,2],-LC*Q[:,0]],1); l=A(Co(a_),-S(a_),0); d=A(S(a_),Co(a_),0); a,b=p.poe(veste(Kk,P,np.tile(l,(ns,1)),np.tile(d,(ns,1))),F,'crina2' if cam==0 else ('crina','crina2')[i%2],{'cauda':1.},[1.,.95,1.04][i%3]); p.cau['mec'].append(dict(a=a,b=b,K=Kk,Q=Q,l=l,d=d))
# ================================================================= MOVIMENTO
VEL=1.64      # chao por ciclo, igual ao do cavalo
# galope de felino: esticado no ar (0-.16), dianteiras (.16-.48), recolhido no ar (.48-.65), traseiras (.65-.96)
APOIO=dict(FE=(.165,.185),FD=(.285,.190),TE=(.655,.195),TD=(.755,.195))
def altura(f,mo): return .035*S(f*TAU*2+.6)+.01 if mo=='corre' else .011*S(f*TAU)
def per(ch,p):
    from scipy.interpolate import PchipInterpolator
    k=np.array(ch,float); k=np.vstack([k[-2:]-np.r_[1,np.zeros(k.shape[1]-1)],k,k[:2]+np.r_[1,np.zeros(k.shape[1]-1)]]); return PchipInterpolator(k[:,0],k[:,1:])(p)
_TR={}
def trilha(p,D,tr):
    """pivo do dedo: y relativo ao meio do passo, z, palma (graus, + = calcanhar sobe), dedo (graus), abre 0..1"""
    A2=VEL*D/2; f0=.52*D
    if p<D: a=0 if p<f0 else (46 if tr else 40)*sm((p-f0)/(D-f0)); return ('chao',-A2+VEL*p,0.,a,0.,1.)
    s=(p-D)/(1-D)
    if tr not in _TR:
        from scipy.interpolate import CubicSpline
        K=[(0,A2,.0,46,0),(.10,A2+.215,.080,88,50),(.24,A2+.370,.215,128,108),(.42,A2+.225,.235,126,116),(.60,-.060,.170,72,72),(.77,-A2-.150,.110,26,22),(.91,-A2-.110,.035,-6,-8),(1,-A2,0,0,0)] if tr else [(0,A2,.0,40,0),(.10,A2+.125,.055,82,42),(.24,A2+.165,.140,116,88),(.42,A2-.010,.200,122,112),(.60,-.130,.215,84,84),(.77,-A2-.215,.185,24,22),(.90,-A2-.150,.090,-6,-10),(1,-A2,0,0,0)]
        k=np.array(K,float); ld=1-D; _TR[tr]=CubicSpline(k[:,0],k[:,1:],bc_type=((1,A(VEL*ld,.30,260,150)),(1,A(VEL*ld,-.45,40,60))))
    v=_TR[tr](s); return ('ar',v[0],max(0.,v[1]),v[2],v[3],0.)
def ang(a,b,c): u,v=A(*a)-A(*b),A(*c)-A(*b); return math.degrees(math.acos(np.clip(u@v/np.linalg.norm(u)/np.linalg.norm(v),-1,1)))
AT=(ang(TR['qua'],TR['sol'],TR['jar']),ang(TR['sol'],TR['jar'],TR['bol'])); dist=lambda J,a,b:float(np.linalg.norm(A(*J[a])-A(*J[b]))); LT=[dist(TR,a,b) for a,b in(('qua','sol'),('sol','jar'),('jar','bol'))]; LF=[dist(FR,a,b) for a,b in(('omb','cot'),('cot','joe'),('joe','bol'))]
yz=lambda M,p:(M@np.r_[0,p[0],p[1],1])[1:3]
CENF,CENT=-.375,.135
def pe(tri,cen,J,pn):
    _,y,z,a,d,_a=tri; q=A(cen+y,z); C_=tr((0,q[0],q[1]))@rx(a)@tr((0,-pn[0],-pn[1])); D_=tr((0,q[0],q[1]))@rx(d)@tr((0,-pn[0],-pn[1])); return C_,D_,yz(C_,J['bol'])
def pose(f,mo):
    c=mo=='corre'; b=altura(f,mo); w=TAU*f; B={}; inf={}; est=Co(w-TAU*.077)     # est: +1 esticado, -1 recolhido
    pit=5.6*Co(w+.50) if c else 0; gar=(-10+25*est) if c else 0
    B['peito']=tr((0,0,b))@em((0,YS,SELA),rx(-pit)); re=1+(.020*S(w) if not c else .012*est)
    B['lombo']=B['peito']@em((0,.095,z_(.615)),rx(gar*.45)); B['garupa']=B['lombo']@em((0,.215,z_(.610)),rx(gar*.55))
    if not c: B['garupa']=B['garupa']@em((0,.28,z_(.62)),ry(1.8))
    # pescoco compensa o tronco: a cabeca fica quase parada
    n1=pit*1.55-2.5+2.*est+(b-.01)*115 if c else 1.1*S(w); n2=pit*.10+2*est if c else .9*S(w-.5); alvo=(1.5-2.*est) if c else 1.2*S(w-.7); cb=alvo+pit-n1-n2 if c else -1.6*S(w-.6)
    if LEAO and c: n1+=7; cb-=7      # leao abaixa o pescoco para correr
    B['pesc1']=B['peito']@em((0,PESC[0][0]-.02,PESC[0][1]+.02),rx(n1)); B['pesc2']=B['pesc1']@em((0,PESC[2][0],PESC[2][1]),rx(n2)); B['cabeca']=B['pesc2']@em((0,PESC[3][0],PESC[3][1]),rx(cb))
    for s,L in((1,'E'),(-1,'D')): q=h3(s*.086,-.030,.082); B['orelha'+L]=B['cabeca']@em(q,(rx(18+5*S(w*2+s*.4))@ry(s*10) if c else rx(4*S(w))@rz(s*(24*max(0,S(w)) if s>0 else 3*S(w)))))
    for s,L in((1,'E'),(-1,'D')):
        if c: t0,D=APOIO['F'+L]; p=(f-t0)%1; tri=trilha(p,D,0); ld=1-D; dob,es,dy,dz=per([(0,2,13,-.020,-.020),(D*.5,2,0,0,.018),(D,8,-15,.016,.010),(D+.15*ld,52,-14,.016,-.002),(D+.38*ld,88,-4,.004,-.008),(D+.60*ld,72,10,-.012,-.008),(D+.80*ld,20,19,-.026,-.026)],p); ap_=p<D
        else: tri=('chao',-.026 if s>0 else .030,0.,0,0,1.); dob,es,dy,dz=2,0,0,0; ap_=1; p=0
        cen=CENF if c else PF[0]; C_,D_,bol=pe(tri,cen,FR,PF); E=B['peito']@tr((0,dy,dz))@em((0,*FR['esc']),rx(-es)); B['escap'+L]=E; om=yz(E,FR['omb']); dob=max(1.5,float(dob)); l2=math.sqrt(LF[1]**2+LF[2]**2+2*LF[1]*LF[2]*Co(rad(dob)))
        co,falta=dois(om,bol,LF[0],l2,1); v=bol-co; v=v/np.linalg.norm(v)*l2; h=math.atan2(LF[2]*S(rad(dob)),LF[1]+LF[2]*Co(rad(dob))); u=v/l2; n=A(-u[1],u[0]); n=n if n[0]<0 else -n; jo=co+(u*Co(h)+n*S(h))*LF[1]
        # estica um pouco em vez de soltar a pata
        B['umero'+L]=liga(FR['omb'],FR['cot'],om,co); B['antebr'+L]=liga(FR['cot'],FR['joe'],co,jo); B['canela'+L]=liga(FR['joe'],FR['bol'],jo,bol)
        sp=np.diag([1+(.10*tri[5] if c else .05),1,1,1]); X=tr((s*XF,0,0))@sp@tr((-s*XF,0,0)); B['pataf'+L]=C_@X; B['dedof'+L]=D_@X; inf['F'+L]=dict(p=[om,co,jo,bol],falta=falta,ap=ap_,fase=p,tri=tri)
        kx=-.012 if c else .0
        for k in('antebr','canela','pataf','dedof'): B[k+L]=abre(B[k+L],s*kx,z_(.40))
        # tras
        if c: t0,D=APOIO['T'+L]; p=(f-t0)%1; tri=trilha(p,D,1); ap_=p<D; ld=1-D; kx=float(per([(0,.030),(D,.030),(D+.35*ld,.010),(D+.62*ld,.050),(D+.82*ld,.072)],p)[0])
        else: tri=('chao',.045 if s>0 else -.040,0.,0,0,1.); ap_=1; p=0; kx=0
        cen=CENT if c else PT[0]; C_,D_,bol=pe(tri,cen,TR,PT); q=yz(B['garupa'],TR['qua']); P,falta=tres(q,bol,LT,AT,1.05,mx=172); X=tr((s*XT,0,0))@sp@tr((-s*XT,0,0)) if 0 else tr((s*XT,0,0))@np.diag([1+(.10*tri[5] if c else .05),1,1,1])@tr((-s*XT,0,0))
        B['coxa'+L]=liga(TR['qua'],TR['sol'],P[0],P[1]); B['gaskin'+L]=liga(TR['sol'],TR['jar'],P[1],P[2]); B['metat'+L]=liga(TR['jar'],TR['bol'],P[2],bol); B['patat'+L]=C_@X; B['dedot'+L]=D_@X; inf['T'+L]=dict(p=[*P[:3],bol],falta=falta,ap=ap_,fase=p,tri=tri)
        for k in('coxa','gaskin','metat','patat','dedot'): B[k+L]=abre(B[k+L],s*kx,z_(.56))
    B={k:np.diag([LARGO,1,1,1.])@v for k,v in B.items()}; B['cauda']=B['garupa']; B['_resp']=re; return B,inf
def abre(M,kx,zq): Sh=np.eye(4); Sh[0,2]=-kx/zq; Sh[0,3]=kx; return Sh@M     # empurra o pe para fora; no quadril nao mexe
def quadro(p,f,mo):
    B,inf=pose(f,mo); c=mo=='corre'; w=TAU*f; nb=p.nb; H=np.c_[p.V[:nb],np.ones(nb)]; V=np.zeros((nb,3))
    for j,k in enumerate(p.ossos):
        m=p.M[:nb,j]>1e-5
        if m.any(): V[m]+=p.M[:nb][m,j:j+1]*(H[m]@B[k][:3].T)
    iy=p.ossos.index('peito'); g=p.M[:nb,iy]*np.exp(-((p.V[:nb,1]+.02)/.17)**2)*np.clip((p.V[:nb,2]-.30)/.08,0,1)*(p.V[:nb,2]<SELA-.03); V[:,0]*=1+g*(B['_resp']-1)
    T=lambda M,P:np.c_[P,np.ones(len(P))]@M[:3].T
    for m in p.mec:      # juba: cada mecha segue a raiz e a ponta chega atrasada
        P0=m['P']; u=np.linspace(0,1,len(P0)); W=p.M[m['a']]; M=sum(W[j]*B[k] for j,k in enumerate(p.ossos) if W[j]>1e-4); Q=T(M,P0); Lt=m['L']@M[:3,:3].T; N=m['N']@M[:3,:3].T; k=(u**1.5*m['lon'])[:,None]; at=w-1.2*u-2.0*m['fase']+.25*S(m['ang']*.06)
        if c: Q+=k*(A(0,.42,.10)+N*(.10+.20*np.sin(2*at)[:,None])*m['to']-N*.16*(1-m['to'])+A(0,.16,.13)*np.sin(at)[:,None]+m['ba']*(A(0,.55,.42)+A(0,.10,.22)*np.sin(2*at-.6)[:,None]))
        else: Q+=k*(N*(.05*np.sin(at)[:,None])+A(.05,.0,0)*np.sin(at+.8)[:,None])
        d=np.diff(Q,axis=0); l=np.linalg.norm(np.diff(P0,axis=0),axis=1); d*=(l/np.maximum(np.linalg.norm(d,axis=1),1e-9))[:,None]; Q=np.vstack([Q[:1],Q[:1]+np.cumsum(d,0)]); V[m['a']:m['b']]=veste(m['K'],Q,Lt,N)
    # cauda: contrapeso, onda atrasada da raiz para a ponta
    r=T(B['garupa'],CAU0[None])[0]; n0=33; n=44; P=[r]; l=LC/(n0-1); pg=math.degrees(math.atan2(B['garupa'][2,1],B['garupa'][1,1]))
    for k in range(n):
        t=k/(n0-1); at=w-TAU*.077-2.6*t
        if c: el=.55*pg*(1-sm(t*2))+(6+26*t*(1-t)*2-22*Co(at-.5)*(.25+.75*t)+(26*sm((t-.45)/.5) if not LEAO else -10*t)); az=16*S(w-2.4*t+.6)*t
        else: el=(-58-20*sm(t*2.2)+(126*sm((t-.42)/.62) if not LEAO else 70*sm((t-.50)/.55))+(12*S(w-1.)*sm((t-.6)/.4))); az=8+(18*S(w-1.4*t))*sm((t-.35)/.6)
        P.append(P[-1]+l*A(S(rad(az)),Co(rad(az))*Co(rad(el)),S(rad(el))))
    P=np.array(P); D=np.gradient(P,axis=0); D/=np.linalg.norm(D,axis=1,keepdims=True); X=A(1,0,0)-D*D[:,:1]; X/=np.linalg.norm(X,axis=1,keepdims=True); Y=np.cross(X,D); Y*=-1
    def em_(t): i=np.clip(np.asarray(t)*(n0-1),0,n-.01); j=i.astype(int); h=(i-j)[:,None]; q=lambda Z:Z[j]*(1-h)+Z[np.minimum(j+1,n)]*h; return q(P),q(X),q(Y)
    if np.dot(np.cross(X[0],Y[0]),-D[0])<0: Y=-Y
    a,b=p.cau['mio']; v=p.V[a:b]-CAU0; o,x_,y_=em_(-v[:,2]/LC); V[a:b]=o+x_*v[:,:1]+y_*v[:,1:2]
    for m in p.cau['mec']: Q=m['Q']; o,x_,y_=em_(Q[:,0]); V[m['a']:m['b']]=veste(m['K'],o+x_*Q[:,1:2]+y_*Q[:,2:3],x_*m['l'][0]+y_*m['l'][1],x_*m['d'][0]+y_*m['d'][1])
    pe_=p.M[:nb,[j for j,k in enumerate(p.ossos) if k[:4] in('pata','dedo')]].sum(1)>.3; V[pe_,2]=np.maximum(V[pe_,2],0)      # a sola amassa no chao em vez de furar
    return p.enche(V),B,inf
def lista(n=8): return [((i+.25)/n,'corre') for i in range(n)]+[(0,'para'),(.25,'para'),(.75,'para')]
