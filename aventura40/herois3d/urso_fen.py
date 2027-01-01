"""FORMA DE URSO do Fenric (druida feral). Uso: python3 urso_fen.py [malha] [poses] [testa] [prova]
Partiu do corpo de mont6/urso6.py (copia em urso_base.py), sem sela. Malhas fur0 furw furu fure furp furx furh; poses f_urso.
Medidas em unidades do bicho; na saida tudo vira metros (x LX, y e z ES). Frente = -y, E = +x (esquerda do urso), D = -x."""
import sys,os
from urso_base import *
import fera
AQUI=os.path.dirname(os.path.abspath(__file__)); ES=1.52; LX=1.20*ES; K3=A(LX,ES,ES); CE=COURO
FR=dict(esc=(-.220,.705),omb=(-.372,.515),cot=(-.232,.392),joe=(-.262,.165),bol=(-.284,.050)); XF=G.XF=.158; PF=G.PF=(-.330,0.)
TR=dict(qua=(.295,.585),sol=(.198,.375),jar=(.382,.130),bol=(.340,.060)); XT=G.XT=.150; PT=G.PT=(.262,0.)
K=G.K=Cab((-.668,.622),9.,1.62); h3,FW,UP=K.h3,K.FW,K.UP
PESC=[(-.27,.600,.170,.195,.204),(-.39,.614,.172,.190,.204),(-.50,.622,.156,.170,.186),(-.585,.626,.128,.136,.158)]
LOM=((.100,.640),(.225,.635)); QJ=(-.652,.574); CAU0=(.475,.600)
VOL=[
 Loft([(.500,.550,.050,.080,.070),(.455,.555,.120,.145,.150),(.360,.562,.166,.178,.202),(.235,.566,.164,.190,.212),(.100,.562,.170,.206,.218),(-.030,.562,.176,.216,.214),(-.160,.568,.200,.226,.218),(-.275,.578,.212,.226,.214),(-.370,.580,.176,.196,.190),(-.450,.576,.092,.122,.120)],['garupa',(2.4,1.3,'lombo'),(3.9,1.2,'peito')],k=.035,pot=2.15,cap=.5),
 Loft(PESC,['peito',(.75,1.1,'pesc1'),(1.75,1.,'pesc2'),(2.75,.6,'cabeca')],k=.045,pot=2.15,cap=.6),
 # cranio e focinho de CIMA (a mandibula e peca propria, para a boca abrir)
 K.loft([(-.110,-.002,.058,.066,.084),(-.055,.004,.088,.084,.118),(.005,.002,.090,.082,.124),(.052,-.010,.068,.058,.102),(.084,-.024,.050,.040,.080),(.126,-.032,.045,.031,.068),(.166,-.038,.038,.027,.060),(.194,-.044,.024,.020,.046)],k=.02,pot=2.8,cap=.5),
 K.loft([(.040,.044,.016,.03,.034),(.100,.014,.014,.02,.030),(.196,-.006,.010,.016,.026)],k=.012,pot=3,cap=.4),
 K.elip(.050,.054,.046,(.046,.034,.017),giro=-26,k=.014),K.elip(.100,.000,-.026,(.036,.056,.052),giro=-10,k=.014),
 K.elip(.062,.090,.012,(.022,.022,.014),tira=1,k=.014),
 Elip((0,-.225,.772),(.140,.172,.118),{'peito':1.},k=.05),                                   # corcova de musculo
 Elip((.090,-.290,.745),(.084,.115,.090),{'peito':.6,'escap#':.4},k=.03,giro=16),
 Loft([(-.185,.715,.034,.052,.044,.080),(-.270,.635,.074,.084,.064,.132),(-.370,.520,.070,.078,.070,.148)],['escap#'],k=.02,pot=2.2),
 Elip((.160,-.365,.515),(.078,.088,.112),{'umero#':.8,'peito':.2},giro=20,k=.018),
 Elip((.166,-.240,.480),(.072,.098,.112),{'umero#':.85,'peito':.15},giro=28,k=.016),
 Elip((0,-.475,.51),(.012,.030,.09),tira=1,k=.04),
 Loft([(-.345,.520,.070,.088,.066,.136),(-.240,.405,.090,.092,.082,XF),(-.238,.335,.088,.082,.084,XF),(-.250,.250,.082,.078,.084,XF),(-.262,.170,.074,.072,.080,XF),(-.274,.108,.072,.068,.080,XF),(-.288,.062,.068,.066,.080,XF)],['umero#',(.75,1.,'antebr#'),(4.05,.8,'canela#'),(5.6,.8,'pataf#')],k=.026,pot=2.4,cap=.4),
 Elip((XF,-.225,.330),(.086,.082,.090),{'antebr#':1.},k=.016),
 Elip((XF,-.310,.052),(.104,.098,.064),{'pataf#':1.},k=.014),
 Elip((.115,.320,.565),(.112,.160,.135),{'garupa':.75,'coxa#':.25},giro=-6,k=.022),
 Loft([(.330,.595,.110,.110,.066,.120),(.270,.500,.132,.136,.086,.145),(.226,.395,.096,.120,.084,.154),(.290,.270,.082,.094,.082,.152),(.350,.172,.068,.074,.074,XT),(.364,.112,.064,.066,.072,XT),(.348,.066,.054,.058,.064,XT)],['garupa',(.75,1.2,'coxa#'),(2.3,1.,'gaskin#'),(4.2,.7,'metat#'),(5.4,.7,'patat#')],k=.03,pot=2.3,cap=.45),
 Elip((.154,.360,.470),(.078,.094,.134),{'coxa#':.7,'garupa':.3},giro=14,k=.02),
 Elip((XT,.330,.044),(.080,.112,.052),{'patat#':1.},k=.014),Elip((XT,.272,.044),(.090,.082,.052),{'patat#':1.},k=.014),Elip((XT,.402,.040),(.056,.042,.042),{'patat#':1.},k=.014),
 Elip((.208,.165,.560),(.022,.046,.085),tira=1,giro=22,k=.05)]
MAND=[K.loft([(-.020,-.060,.030,.034,.082),(.050,-.082,.022,.032,.078),(.105,-.090,.020,.028,.062),(.150,-.092,.017,.025,.052),(.180,-.090,.012,.018,.040)],k=.02,pot=2.8,cap=.5)]
YC,ZC=K.HC
def onde(P):
    if P is None: return 0
    cab=sm((YC+.14-P[:,1])/.06)*sm((P[:,2]-(ZC-.22))/.05); pe_=sm((.26-P[:,2])/.08); return np.maximum(cab*.97,pe_*.35)
def camadas(p):
    ax=lambda P:np.abs(P[:,0]); cb=K.abx; y_=lambda P:P[:,1]; z_=lambda P:P[:,2]; az=lambda P:np.arctan2(P[:,0]-np.sign(P[:,0])*XF,P[:,1]-np.where(y_(P)<0,-.28,.34))/TAU
    def bola(P,x,a,b,r,e=(1,1,1)): A_,B_,X=cb(P); return r-np.sqrt(((X-x)/e[0])**2+((A_-a)/e[1])**2+((B_-b)/e[2])**2)
    def pernas_(P,k=0.): return np.where(y_(P)<0,.300,.270)+k+.05*serra(az(P)*5)-z_(P)
    def ventre(P): v=np.interp(y_(P),[-.46,-.36,-.16,.10,.30,.45],[.45,.43,.41,.42,.44,.47])-z_(P); return np.where((z_(P)<.33)|(cb(P)[0]>-.09),-1,v)
    def manto(P): top=np.interp(y_(P),[-.66,-.50,-.34,-.20,-.04,.08],[.14,.20,.26,.27,.18,.0])-ax(P); return np.where((z_(P)>.50)&(cb(P)[0]<-.04),top,-1)
    def foc(P): A_,B_,X=cb(P); return A_-.088-.3*np.maximum(0,B_)-.15*X
    def cara(P): return np.maximum(bola(P,.116,-.010,-.045,.060,(1,1.1,1.)),bola(P,.054,.054,.074,.016,(1.7,1.1,.8)))
    def ceu(P): A_,B_,X=cb(P); return np.where(B_<-.045,np.minimum(.050-X+.10*np.maximum(0,.05-A_),A_-.03),-1)
    return [('pelo2',lambda P:np.maximum(pernas_(P),ventre(P)),None),('crina',lambda P:pernas_(P,-.13),None),('juba2',manto,None),('claro',cara,None),('focinho',foc,None),('goela',ceu,None),('sola',lambda P:.006-z_(P),None)]
# ---------------------------------------------------------------- manto: as pontas pesam nos ossos moles
def mechas(p,R,osso=None,mx=.85,n=4):
    i0=len(p.W); pelos(p,R,n)
    if osso is None: return
    for q,(w,r) in enumerate(zip(p.W[i0:],R)):
        N=len(next(iter(w.values()))); u=np.repeat(np.linspace(0,1,n),4)[:N]; k=mx*u**1.1; o=osso(r) if callable(osso) else osso; p.W[i0+q]={**{a:np.asarray(v)*(1-k) for a,v in w.items()},o:k}
def pelagem(p):
    g=np.random.default_rng(7); N=VOL[1]; lad=lambda r:'mantoC' if abs(r['o'][0])<.075 else 'mantoE' if r['o'][0]>0 else 'mantoD'; cr=('juba','juba3','juba2','juba','juba3','juba2')
    # lombo para a frente: a fileira da frente cobre a raiz da de tras
    for c,(y,am,m,l,w,so) in enumerate(((.215,54,4,.200,.082,.016),(.095,76,5,.270,.100,.030),(-.045,88,6,.320,.108,.044),(-.180,90,7,.330,.110,.054),(-.310,94,7,.300,.104,.054))):
        R=[]
        for i in range(m):
            a=-am+2*am*(i+.5*(c%2)*0)/(m-1)+(g.random()-.5)*9; s=1 if a>=0 else -1; aa=abs(a); q=p.c.raio((0,y,.60),(s*S(rad(aa)),0,Co(rad(aa))),0,mx=.45)[0]; lat=sm((aa-25)/65); R.append(dict(o=q,d=(s*.12*lat,1-.62*lat,-.15-.75*lat),l=l*(1-.50*lat)*(1+.40*(g.random()-.5)),w=w*(1+.34*(g.random()-.5)),cl=(('pelo','pelo2')[i%2] if c==0 else ('juba2','juba','pelo2','juba','juba2')[i%5] if c==1 else cr[(i*2+c*3+int(g.random()*2))%6]),sobe=so,cola=.90,mole=0,e=.034,pf=(.66,1.,.84,.08)))
        mechas(p,R,lad)
    for c,(t,am,m,l,w,so) in enumerate(((.45,158,10,.270,.090,.054),(1.30,160,10,.250,.084,.060),(2.15,160,10,.185,.070,.054))):
        R=[]; B_=[]
        for i in range(m):
            a=-am+2*am*i/(m-1)+(g.random()-.5)*8; s=1 if a>=0 else -1; aa=abs(a); q,n,D=anelp(p,N,t,aa,s,mx=.45); baixo=sm((aa-85)/45); d=-D*(1-.45*baixo)+A(0,.10,-1)*(.40*sm(aa/60)+.75*baixo); (B_ if aa>118 else R).append(dict(o=q,d=d,l=l*(1+.30*(g.random()-.5)),w=w*(1+.2*(g.random()-.5)),cl=('juba3' if (i+c)%3 else 'crina') if aa>118 else cr[(i*2+c*3+1)%6],sobe=so*(1+.3*baixo),cola=1-.35*baixo,e=.030,mole=0,pf=(.70,1.,.86,.08)))
        mechas(p,R,lad if c<2 else 'nuca',.97); mechas(p,B_,'papada',.8)
    R=[]
    for r_,z0 in enumerate((.47,.55)):
        for i in range(5): u=(i-2)/2; q=p.c.raio((0,-.30-.05*r_,z0),(u*.75,-1,-.05),0,mx=.35)[0]; R.append(dict(o=q,d=(u*.25,.06,-1),l=.18-.03*abs(u),w=.060,cl=('pelo2','juba3')[(i+r_)%2],sobe=.030,cola=.55,e=.020,pf=(.76,1.,.94,.14)))
    mechas(p,R,'papada',.7); R=[]
    for s in(-1,1):
        for i,(a,b,l,dw,cl) in enumerate(((-.040,.020,.085,.05,'juba'),(-.030,-.026,.100,-.35,'claro'),(-.016,-.058,.095,-.8,'juba2'))):
            q,n=noface(p,(0,-.02,-.02),(s*.14,a,b)); R.append(dict(o=q,d=-FW+UP*dw+A(s*.55,0,0),l=l*K.HK,w=.034*K.HK,cl=cl,sobe=.028,cola=.5,W=K1,e=.020))
        for i,(z,l) in enumerate(((.390,.130),(.300,.120),(.205,.100))): q=gruda(p,A(s*XF,-.150,z)); R.append(dict(o=q,d=(s*.05,.34,-1),l=l,w=.052,cl=('pelo2','pelo2','crina')[i],sobe=.024,cola=.6,e=.018))
        for a in(-62,0,62): q=gruda(p,A(s*XF+.08*S(rad(a)),-.275-.075*Co(rad(a)),.135)); R.append(dict(o=q,d=(S(rad(a))*.3,-.25,-1),l=.080,w=.044,cl='crina',sobe=.014,cola=.8,e=.014))
        for i,(y,z,x,l) in enumerate(((.455,.530,.100,.155),(.440,.440,.120,.140),(.400,.350,.135,.120),(.385,.240,.150,.100))):
            for k,dx in enumerate((-.036,.040)): q=gruda(p,A(s*(x+dx),y,z)); R.append(dict(o=q,d=(s*dx*2,.28,-1),l=l,w=.056 if i<3 else .044,cl=('pelo','pelo2','pelo2','crina')[i],sobe=.020,cola=.7,e=.018))
    mechas(p,R); R=[]
    for s in(-1,1):
        for i,y in enumerate((-.11,-.01,.09)): q=p.c.raio((0,y,.55),(s*1.5,0,-1),0)[0]; R.append(dict(o=q,d=(s*.10,.55,-.75),l=.120,w=.062,cl='crina' if i%2 else 'pelo2',sobe=.018,cola=.55,e=.016,W={'lombo':1.}))
    mechas(p,R,'barriga',.6)
# ---------------------------------------------------------------- cabeca
def ponta(p,a,b,r,cl,W,n=5,cur=None): espinho(p,a,b,r,cl,W,n,cur,.06)
def cabeca(p):
    QW={'queixo':1.}
    for s in(-1,1):
        olho(p,s,.066,.086,.014,1.62,-.30,'juba2',pup=0,aro='risco')
        An=[(-.30,.040,.028,'pelo','juba2'),(.10,.050,.028,'pelo','juba2'),(.55,.048,.024,'pelo','juba2'),(.86,.032,.016,'pelo','juba2'),(1.,.014,.009,'pelo','juba2')]; orelha(p,s,h3(s*.094,-.046,.070),A(s*.70,0,0)+UP*.75-FW*.16,FW*.86+A(s*.40,0,0),.062*K.HK,An,(-.36,.36),ct='claro')
        dente(p,h3(s*.046,.160,-.056),-UP*.070*K.HK+A(s*.004,0,0),.0165); dente(p,h3(s*.060,.112,-.056),-UP*.026*K.HK,.0110); dente(p,h3(s*.066,.086,-.056),-UP*.022*K.HK,.0105)
        for x in(.010,): dente(p,h3(s*x,.184,-.060),-UP*.017*K.HK,.0080)
    w=.042; a0=.212; b0=-.006; V=[h3(*q) for q in((-w*.74,a0-.040,b0+.008),(w*.74,a0-.040,b0+.008),(-w,a0+.002,b0-.004),(w,a0+.002,b0-.004),(-w*.62,a0+.012,b0-.028),(w*.62,a0+.012,b0-.028),(-w*1.04,a0-.030,b0-.022),(w*1.04,a0-.030,b0-.022),(0,a0+.002,b0-.046))]; F=[(0,2,3,1),(2,4,5,3),(0,6,2),(6,4,2),(1,3,7),(3,5,7),(4,8,5),(6,8,4),(7,5,8)]; p.poe(V,vira(V,F,h3(0,a0-.02,b0-.014)),'nariz',K1,[1.5,1.2]+[.9]*7)
    # mandibula
    c=Corpo(MAND); V,F=c.malha(.0085,300,None,sig=.46,it=14,cache=AQUI+'/cache_ursomand'); V=np.array(V); C=[]
    for f in F: q=V[list(f)]; n=np.cross(q[1]-q[0],q[2]-q[0]); n/=max(np.linalg.norm(n),1e-9); C.append('goela' if n@UP>.55 else 'focinho' if (q.mean(0)[1:]-K.HC)@K.f/K.HK>.10 else 'claro')
    p.poe(V,[tuple(f) for f in F],C,QW)
    R=[[h3(x*wd,a,b+(-.006 if x==0 else 0)) for x in(-1,0,1)] for a,b,wd in((.0,-.060,.026),(.080,-.058,.028),(.135,-.062,.024),(.160,-.072,.014))]; V,F=grade(R); V=np.vstack([V,V-UP*.014]); m=12; F=[f for f in F]+[(i+m for i in f) for f in F]; F=[tuple(f) for f in F]; p.poe(V,F,'lingua',QW)
    for s in(-1,1):
        dente(p,h3(s*.036,.168,-.084),UP*.058*K.HK+A(s*.004,0,0),.0150,W=QW)
        for a,l in((.124,.024),(.096,.022)): dente(p,h3(s*.054,a,-.082),UP*l*K.HK,.0105,W=QW)
        dente(p,h3(s*.012,.180,-.084),UP*.016*K.HK,.0080,W=QW)
DED=dict(f=((-.072,.078,-.24),(-.037,.098,-.10),(.0,.104,0),(.037,.098,.10),(.072,.078,.24)),t=((-.064,.070,-.18),(-.033,.086,-.08),(.0,.092,0),(.033,.086,.08),(.064,.070,.18)))
def garras(p):
    """garras grandes e claras, curvas, saindo por cima do dedo"""
    for s in(-1,1):
        L='E' if s>0 else 'D'
        for X,pv,nm,gl,w in((XF,PF,'f',.112,.0150),(XT,PT,'t',.066,.0112)):
            for dx,fr,ab in DED[nm]:
                D=un(A(ab*s*1.15,-1,0)); T=A(D[1],-D[0],0); o=A(s*(X+dx),pv[0],0)+D*fr*.66+A(0,0,.040); R=[]
                for t,k,z in((0,1.,0),(.34,.92,.010),(.70,.60,-.006),(1.,.06,-.036)): R.append([o+D*gl*t+T*x*w*k*.80+A(0,0,z+y*w*k*1.35) for x,y in((-1,-.55),(1,-.55),(.62,.75),(-.62,.75))])
                V,F=grade(R,1); F.append((0,1,2,3)); p.poe(V,vira(V,F,np.array(R).mean((0,1))) ,['garra' if i//4<2 else 'garra2' for i in range(len(F)-1)]+['garra'],{'dedo'+nm+L:1.},[1.06,1.,.94,1.][0])
def rabo(p):
    R=[]; C=A(0,*CAU0); W={'cauda':1.}
    for i in range(8): a=TAU*i/8; d=A(S(a)*.5,.75,-.9+.35*Co(a)); o=C+A(S(a)*.045,.0,Co(a)*.040); P=np.array([o,o+un(d)*.07+A(S(a)*.022,.01,0),o+un(d)*.135]); Kk,F=mecha(.046,.024,3,(.8,1.,.10)); p.poe(veste(Kk,P,np.tile(A(Co(a),0,-S(a)),(3,1)),np.tile(A(S(a),.2,Co(a)),(3,1))),F,('pelo','pelo2','crina')[i%3],{'cauda':.9,'garupa':.1} if i else W)
# ---------------------------------------------------------------- decalque na pele: marcas de lua
def faixa(p,E,I,proj,cl,off=.007,W=None):
    """faixa entre duas linhas de pontos (u,v); proj(u,v) -> origem, direcao do raio"""
    n=len(E); P=[]
    for q in(E,I): O=[proj(*x) for x in q]; P.append(np.array([p.c.raio(o,d,off,mx=.5)[0] for o,d in O]))
    V=np.vstack(P); F=[(i,i+1,n+i+1,n+i) for i in range(n-1)]; f=F[n//2-1 if n>2 else 0]; c=V[list(f)].mean(0); nn=p.c.normal(c[None])[0]; F=F if np.dot(np.cross(V[f[1]]-V[f[0]],V[f[2]]-V[f[0]]),nn)>0 else [x[::-1] for x in F]; p.poe(V,F,cl,W)
def lua_(r,g0=0.,n=9,fina=.62,x=.42):
    """crescente: linha de fora e de dentro, r raio; abre para g0"""
    E=[];I=[]
    for i in range(n): t=-1+2*i/(n-1); a=rad(g0+180+t*128); E.append((r*S(a),r*Co(a))); q=(r*x*S(rad(g0)),r*x*Co(rad(g0))); a2=rad(g0+180+t*152); r2=r*.80; I.append((q[0]+r2*S(a2)*.98,q[1]+r2*Co(a2)*.98)) if 0<i<n-1 else I.append(E[-1])
    return E,I
def no_lado(s,y,z): return lambda u,v:((0,y+u,z+v),(s,0,0))
def traco(p,pts,w,proj,cl,off=.007):
    P=np.array(pts,float); d=np.gradient(P,axis=0); d/=np.linalg.norm(d,axis=1,keepdims=True); N=np.c_[-d[:,1],d[:,0]]; u=np.linspace(0,1,len(P)); k=(w*(.12+.88*np.sin(np.pi*np.clip(u*.94+.03,0,1))))[:,None]; faixa(p,P+N*k,P-N*k,proj,cl,off)
def marcas(p,lua=1,cortes=1,testa=1):
    for s in(-1,1):
        if lua: E,I=lua_(.082,55); faixa(p,E,I,no_lado(s,.315,.560),'lua'); traco(p,[(-.020,.055),(.008,.046),(.030,.055)],.010,no_lado(s,.335,.520),'lua') if 0 else 0
        if cortes:
            for i in range(3): traco(p,[(-.055+.0*i,.050-.046*i),(-.005,.030-.046*i),(.050,-.005-.046*i)],.0095,no_lado(s,-.262,.330),'lua')
    if 1: E,I=lua_(.110,0,11); faixa(p,E,I,lambda a,b:((a*.95,-.035-b,.55),(0,0,-1)),'lua',.014); p.W[-1]=barriga_(p.V[-1],p.W[-1])   # lua do peito: aparece quando fica de pe
    if testa:   # crescente na testa
        E,I=lua_(.036,0,7); V=[]; 
        for L in(E,I): V+=[(lambda q,n:q+n*.006)(*noface(p,(0,.02,-.03),(u,.026+v,.085))) for u,v in L]
        n=len(E); F=[(i,i+1,n+i+1,n+i) for i in range(n-1)]; V=np.array(V); f=F[2]; F=F if np.cross(V[f[1]]-V[f[0]],V[f[2]]-V[f[0]])@UP>0 else [x[::-1] for x in F]; p.poe(V,F,'lua',K1)
# ---------------------------------------------------------------- enfeites
def pt_colar(p,t,a,off=.035): s=1 if a>=0 else -1; return anelp(p,VOL[1],t,abs(a),s,off,mx=.5)
def colar(p,cl,borda,t=1.05,larg=.066,n=18,off=.034,am=180):
    """coleira que aparece por cima do manto"""
    an=np.linspace(-am,am,n+1); P=[];N=[];L=[]
    for a in an: q,d,D=pt_colar(p,t,a,off+.010*Co(rad(a))); P.append(q);N.append(d);L.append(D)
    fz=.5; W={'pesc1':.6,'pesc2':.1,'peito':.3}
    V,F=fita(P,N,L,larg,.012); p.poe(V,F,cl,W)
    if borda:
        for k in(-1,1): V,F=fita(np.array(P)+np.array(L)*larg*.42*k,N,L,larg*.26,.018); p.poe(V,F,borda,W)
    return W
def presas(p,an,t,L,r,W,cl='osso',capu='couro',off=.040,frente=.02):
    for i,a in enumerate(an):
        q,d,D=pt_colar(p,t,a,off); l=L*(1-.0035*abs(180-abs(a))); e=un(A(0,0,-1)+d*.35); 
        if capu: V,F=tubo([q-e*.022,q+e*.022],r*1.25,6); p.poe(V,F,capu,W)
        ponta(p,q+e*.010,q+e*l+A(0,-.010,0),r,cl,W,5,q+e*l*.55+d*.030)
def enfaixa(p,cl,zs=(.215,.185,.155),W=None,borda=None,e=.014):
    for s in(-1,1):
        L='E' if s>0 else 'D'
        for i,z in enumerate(zs):
            P=[];N=[]
            for k in range(11): a=TAU*k/10; d=A(S(a),Co(a),0); P.append(p.c.raio((s*XF,np.interp(z,(.05,.165,.40),(-.285,-.262,-.235)),z+.012*S(a+i*2.2)),d,.002,mx=.2)[0]); N.append(d)
            V,F=fita(P,N,[(0,0,1)]*11,.034 if not borda else .030,e); p.poe(V,F,cl if not borda or i%2==0 else borda,{'antebr'+L:1.},[(.92,1.04)[(k+i)%2] for k in range(10) for _ in range(3)])
def estrela(p,q,n,r,cl,W=None,up=(0,0,1),m=4,mi=.34,h=.010):
    s_,u,n=eixos(n,up); V=[q+(s_*S(TAU*k/(2*m))+u*Co(TAU*k/(2*m)))*(r if k%2==0 else r*mi)*(1 if k%4==0 or m>4 else .72 if k%2==0 else 1) for k in range(2*m)]+[q+n*h*1.6]; V=[v+n*.004 for v in V[:-1]]+[V[-1]]; p.poe(V,vira(V,[(k,(k+1)%(2*m),2*m) for k in range(2*m)],q-n*.1),cl,W or pesa(p,q),[1.08 if k%2 else .94 for k in range(2*m)])
def disco(p,q,n,r,cl,borda,W,m=10,h=.018):
    s_,u,n=eixos(n,(0,0,1)); A_=[(s_*S(TAU*(k+.5)/m)+u*Co(TAU*(k+.5)/m))*r for k in range(m)]; R=[[q+a*x+n*z for a in A_] for x,z in((1.,-.012),(1.04,h*.6),(.84,h),(.78,h*.5))]; V,F=grade(R,1); F.append(tuple(range(3*m,4*m))); F=vira(V,F,q-n*.2); p.poe(V,F,[borda]*(3*m)+[cl],W); return s_,u,n
def lua_solida(p,q,n,r,cl,W,g0=90,h=.012):
    s_,u,n=eixos(n,(0,0,1)); E,I=lua_(r,g0,8); V=[q+s_*a+u*b+n*h for a,b in E+I]; k=len(E); F=[(i,i+1,k+i+1,k+i) for i in range(k-1)]; p.poe(V,vira(V,F,q-n*.3),cl,W)
def pena(p,o,d,l,w,cl,W,nor,pt=None):
    """pena de tres planos; osso mole leva a ponta"""
    d=un(d); P=np.array([o,o+d*l*.4+nor*.02,o+d*l*.78+nor*.02,o+d*l]); Kk,F=mecha(w,.010,4,(.45,1.,.90,.10)); L=np.cross(nor,d); V=veste(Kk,P,np.tile(L,(4,1)),np.tile(nor,(4,1))); p.poe(V,F,[cl]*8+[pt or cl]*(len(F)-8),W)
def cristal(p,o,d,l,r,cl,W,n=5):
    d=un(d); V,F=tubo([o-d*l*.15,o+d*l*.62,o+d*l],[r*.80,r,r*.05],n); p.poe(V,F,cl,W,[(1.12,.84,1.,.92,1.05)[i%5] for i in range(len(F))])
def lamina(p,o,pts,w,cl,fio,W,lat):
    """lamina curva chata: dorso e fio"""
    P=np.array(pts,float); n=len(P); V=[]
    for i in range(n): k=w*(1-i/(n-1))**.7+.002; t=un(P[min(i+1,n-1)]-P[max(i-1,0)]); b=un(np.cross(t,lat)); V+=[P[i]-b*k,P[i]+lat*.012*(1-i/n),P[i]+b*k,P[i]-lat*.012*(1-i/n)]
    F=[(i*4+j,i*4+(j+1)%4,i*4+4+(j+1)%4,i*4+4+j) for i in range(n-1) for j in range(4)]+[(0,1,2,3)]; p.poe(V,vira(V,F,P.mean(0)) if 0 else F,[cl,fio,fio,cl]*(n-1)+[cl],W)
def ombro(p,s,y=-.250,z=.700,off=.055): q=lado(p,y,z,s,0); n=p.c.normal(q[None])[0]; return q+n*off,n,{'escap'+('E' if s>0 else 'D'):.7,'peito':.3}
def enf0(p):
    W=colar(p,'couro','couro2'); presas(p,(-135,-155,155,135),1.02,.105,.021,W,'osso'); presas(p,(180,),1.02,.15,.030,W,'osso'); ossos_colar(p,W); enfaixa(p,'couro')
def ossos_colar(p,W):
    for a in(-62,-96,62,96): q,d,D=pt_colar(p,1.05,a,.056); e=un(A(0,.3,-1)) if 0 else un(D*1.+A(0,0,.15)); ossinho(p,q-e*.048,q+e*.048,.0125,W)
def enfw(p):
    W=colar(p,'couro','couro2'); presas(p,(-130,-150,150,130),1.02,.11,.022,W,'osso','prata'); q,d,D=pt_colar(p,1.05,180,.050); n=un(A(0,-1,-.15)); q=q+A(0,-.02,.0); disco(p,q,n,.074,'prata2','prata',W); lua_solida(p,q,n,.052,'lua',W,90,.020)
    for s in(-1,1): q,n,Wo=ombro(p,s,-.265,.665); disco(p,q,n,.066,'prata2','prata',Wo); lua_solida(p,q,n,.046,'lua',Wo,90*s,.020); [ponta(p,q+A(0,dy,-.055),q+A(s*.030,dy*1.3-.01,-.165+abs(dy)*.5),.018,'osso',Wo,5,q+A(s*.045,dy*1.2,-.10)) for dy in(-.040,0,.040)]
def enfu(p):
    W=colar(p,'couro','ouro2',larg=.064); presas(p,(-128,-150,150,128),1.02,.12,.024,W,'osso','ouro')
    q,d,D=pt_colar(p,1.05,180,.052); n=un(A(0,-1,-.15)); q=q+A(0,-.02,0); disco(p,q,n,.072,'ouro2','ouro',W); pata_(p,q,n,.050,W)
    for s in(-1,1): q,n,Wo=ombro(p,s,-.262,.668); disco(p,q,n,.090,'ouro2','ouro',Wo,8,.024); pata_(p,q+n*.004,n,.060,Wo)
    enfaixa(p,'couro',(.222,.188,.154),borda='ouro')
def pata_(p,q,n,r,W,cl='escuro'):
    s_,u,n=eixos(n,(0,0,1))
    for x,y,k in((0,-.30,.52),(-.62,.28,.24),(-.22,.62,.26),(.22,.62,.26),(.62,.28,.24)): V=[q+n*.022+(s_*(x+k*S(TAU*i/6))+u*(y+k*.9*Co(TAU*i/6)))*r for i in range(6)]; p.poe(V,vira(V,[tuple(range(6))],q-n),cl,W)
def enfe(p):
    W=colar(p,'noite','ouro',larg=.066); q,d,D=pt_colar(p,1.05,180,.055); n=un(A(0,-1,-.1)); q=q+A(0,-.02,-.01); estrela(p,q,n,.120,'ouro',W,m=4,h=.022); joia(p,q+n*.022,n,.026,W,1.2)
    for a in(-60,-95,-130,60,95,130): q,d,D=pt_colar(p,1.05,a,.046); estrela(p,q,d,.030,'ouro',W,D,4,.4,.012)
    for s in(-1,1):   # constelacao no flanco e na garupa: estrelas ligadas por fio dourado
        C=[((.235,.455),.034),((.300,.520),.026),((.275,.610),.046),((.365,.630),.028),((.400,.545),.036),((.370,.440),.026)]
        for (a,_),(b,_2) in zip(C[:-1],C[1:]): traco(p,[(a[0]+(b[0]-a[0])*t,a[1]+(b[1]-a[1])*t) for t in(.16,.5,.84)],.0060,no_lado(s,0,0),'estrela',.008)
        for (y,z),r in C: q=lado(p,y,z,s); estrela(p,q,p.c.normal(q[None])[0],r*1.25,'estrela')
        for y,z,r in((-.060,.600,.046),(.055,.545,.034),(-.110,.480,.032),(.080,.665,.030)): q=lado(p,y,z,s,.046); estrela(p,q,p.c.normal(q[None])[0],r*1.2,'estrela')
        q,n,Wo=ombro(p,s,-.262,.668); estrela(p,q-n*.02,n,.112,'ouro',Wo,m=4,h=.026); joia(p,q+n*.006,n,.026,Wo,1.)
    for x,y,r in((.0,.330,.046),(.095,.235,.032),(-.085,.215,.036),(.070,.390,.028),(-.095,.365,.030),(.03,.06,.050),(-.11,-.03,.034),(.12,-.06,.038),(-.03,-.17,.044)): q=p.c.raio((x,y,.6),(0,0,1),.030 if y>.2 else .055)[0]; estrela(p,q,p.c.normal(q[None])[0],r*1.2,'estrela',None,(0,-1,0))
def enfp(p):
    W=colar(p,'lenco','lenco2',larg=.074); presas(p,(-150,150),1.02,.10,.021,W,'osso','prata'); q,d,D=pt_colar(p,1.05,180,.055); n=un(A(0,-1,-.1)); q=q+A(0,-.02,0); disco(p,q,n,.070,'turq','prata',W); lua_solida(p,q,n,.050,'lua',W,90,.020)
    for s in(-1,1):
        q,n,Wo=ombro(p,s,-.262,.668); M='mantoE' if s>0 else 'mantoD'
        for i,(dy,dz,l) in enumerate(((.045,-.030,.25),(.060,.030,.27),(.015,-.055,.22),(.050,.0,.20))): pena(p,q+A(-s*.01,dy*.5,dz),A(s*(.38+.08*i),.85,-.30+.14*i),l,.036,'pena' if i%2 else 'pena2',{**{k:v*.45 for k,v in Wo.items()},M:.55},un(n+A(0,0,.3)),'turq2' if i%2 else None)
        placa(p,q,n,(0,.25,1),.088,.104,'turq','prata',ESCUDO,.030,Wo,.78,curvo=.020); joia(p,q+n*.044,n,.030,Wo,1.1,mb='prata'); ponta(p,q+A(0,-.045,.080),q+A(s*.045,-.02,.215),.024,'prata',Wo,5,q+A(s*.060,-.055,.150))
def enfx(p):
    W=colar(p,'couro','couro2',larg=.056)
    for a,l in((180,.16),(-158,.13),(158,.13),(-136,.105),(136,.105)): q,d,D=pt_colar(p,1.02,a,.045); e=un(A(0,0,-1)+d*.35); V,F=tubo([q-e*.02,q+e*.018],.026,6); p.poe(V,F,'osso',W); cristal(p,q+e*.015,e,l,.024,'gelo',W)
    for s in(-1,1):   # cristais na espadua
        q,n,Wo=ombro(p,s,-.262,.690,.0)
        for dy,dz,d,l,r in((0,0,(s*.75,.15,.9),.235,.038),(-.060,-.035,(s*1.1,-.35,.55),.165,.029),(.065,-.025,(s*.9,.75,.55),.175,.030),(.01,-.085,(s*1.2,.1,.05),.135,.026)): cristal(p,q+A(0,dy,dz),d,l,r,'gelo' if dy<=0 else 'gelo2',Wo)
    # leque de penas na nuca
    for i,(x,l,c,pt) in enumerate(((0,.225,'penaa','pena_o'),(-.34,.215,'pena_o','penaa'),(.34,.215,'pena_o','penaa'),(-.68,.195,'penab','gelo2'),(.68,.195,'penab','gelo2'),(-1.05,.17,'penaa','pena_o'),(1.05,.17,'penaa','pena_o'))): o=h3(x*.055,-.085,.060); pena(p,o,A(x*.62,.62,.95-.35*abs(x)),l,.033,c,{'cabeca':.65,'nuca':.35},un(A(x*.2,-.85,.55)),pt)
    for s in(-1,1): q=h3(s*.0,-.030,.100)
    V,F=fita([noface(p,(0,-.03,-.02),(S(rad(a))*.12,-.045+.01*Co(rad(a)),.02+Co(rad(a))*.12),.012)[0] for a in(-70,-45,-20,0,20,45,70)],[noface(p,(0,-.03,-.02),(S(rad(a))*.12,-.045,.02+Co(rad(a))*.12))[1] for a in(-70,-45,-20,0,20,45,70)],[FW]*7,.040,.012); p.poe(V,F,'couro',K1); q,n=noface(p,(0,-.03,-.02),(0,-.035,.10)); joia(p,q+n*.018,un(n+FW*.6),.027,K1,1.1,cl='gelo',mb='osso')
def enfh(p):
    W=colar(p,'roxo2','prata',larg=.066); q,d,D=pt_colar(p,1.05,180,.055); n=un(A(0,-1,-.1)); q=q+A(0,-.02,0); lua_solida(p,q,n,.082,'prata',W,0,.016); joia(p,q+n*.006+A(0,0,-.005),n,.028,W,1.3,mb='prata'); presas(p,(-135,135,-155,155),1.02,.12,.022,W,'prata','roxo2')
    for s in(-1,1):
        q,n,Wo=ombro(p,s,-.255,.665,.060); lat=un(A(.25*s,1,0))
        for i,(dy,l,sb) in enumerate(((-.055,.19,.20),(.010,.26,.27),(.075,.22,.20))): o=q+A(-s*.01,dy,.03); lamina(p,o,[o,o+A(s*.085,.035,sb*.40),o+A(s*.105,.095,sb*.80),o+A(s*.080,.165+.1*dy,sb*1.15)],.036,'prata','prata3',Wo,un(A(.3*s,1,-.35)) )
        placa(p,q,n,(0,.2,1),.092,.108,'roxo','prata',ESCUDO,.032,Wo,.76,curvo=.022); joia(p,q+n*.046,n,.030,Wo,1.4,mb='prata')
    enfaixa(p,'roxo',(.222,.188,.154),borda='prata')
# ---------------------------------------------------------------- skins
B0=dict(metal=(244,186,66),risco=(34,24,40),nariz=(44,32,50),sola=(70,48,70),goela=(112,30,52),lingua=(214,96,110),dente=(250,244,226),osso=(240,226,190),garra=(250,238,206),garra2=(232,210,164),couro=(124,74,46),couro2=(84,48,34),escuro=(70,38,26),gema=(70,190,255))
def sk(pelo,pelo2,crina,claro,foc,juba,juba2,juba3,olho,lua,**k): return dict(B0,pelo=pelo,pelo2=pelo2,crina=crina,claro=claro,focinho=foc,juba=juba,juba2=juba2,juba3=juba3,orelha=mis(crina,(150,90,120),.4),olho=olho,lua=lua,**k)
SK={
 'fur0':(sk((158,98,178),(128,76,152),(98,58,124),(192,136,206),(214,176,222),(70,54,136),(54,42,112),(92,72,164),(255,206,50),(250,240,255)),enf0),
 'furw':(sk((62,60,72),(48,46,58),(36,34,46),(92,90,104),(122,118,130),(40,38,50),(29,28,39),(92,92,110),(255,206,30),(226,232,250),prata=(186,188,202),prata2=(104,106,124)),enfw),
 'furu':(sk((150,90,52),(118,68,42),(86,50,36),(196,136,80),(232,190,128),(92,48,34),(70,37,28),(136,80,42),(255,214,60),(255,206,96),ouro=(238,178,62),ouro2=(168,108,48)),enfu),
 'fure':(sk((84,78,186),(64,58,150),(46,40,110),(112,98,196),(160,146,222),(48,36,112),(36,28,88),(84,58,160),(255,222,90),(255,226,120),ouro=(244,186,66),noite=(46,34,100),estrela=(255,220,110),gema=(70,160,255)),enfe),
 'furp':(sk((42,58,92),(32,44,74),(24,32,56),(62,92,128),(96,136,164),(28,38,70),(21,28,54),(38,80,108),(70,250,225),(90,240,220),prata=(206,208,216),turq=(24,112,126),turq2=(64,206,214),pena=(78,48,158),pena2=(56,34,118),lenco=(82,46,150),lenco2=(58,32,112),gema=(70,240,235)),enfp),
 'furx':(sk((186,212,238),(154,184,220),(118,150,198),(218,234,250),(238,246,255),(236,244,255),(208,224,246),(170,198,234),(60,220,255),(70,190,250),gelo=(110,222,250),gelo2=(56,164,226),penaa=(34,92,196),penab=(40,160,196),pena_o=(240,150,46),nariz=(50,60,92)),enfx),
 'furh':(sk((116,78,166),(90,58,134),(62,40,98),(128,90,172),(168,136,206),(58,34,98),(42,26,76),(82,52,128),(60,255,180),(214,216,255),prata=(206,204,220),prata3=(150,148,176),roxo=(96,56,140),roxo2=(62,36,100),gema=(40,236,160),garra=(236,236,248),garra2=(190,190,214)),enfh)}
BR=dict(olho=.95,lua=.62,estrela=.75,gema=.75,gelo=.35,gelo2=.25); ME=dict(metal=.6,prata=.6,prata2=.5,prata3=.6,ouro=.6,ouro2=.45,turq=.3)
MOLES=dict(mantoC=('peito',(0,-.20,.84),(0,.06,.80)),mantoE=('peito',(.17,-.22,.72),(.24,.02,.56)),mantoD=('peito',(-.17,-.22,.72),(-.24,.02,.56)),nuca=('pesc1',(0,-.50,.79),(0,-.30,.80)),papada=('pesc1',(0,-.46,.47),(0,-.42,.30)),barriga=('lombo',(0,.06,.42),None),cauda=('garupa',(0,.475,.600),(0,.54,.47)))
JU=dict(garupa=(0,.295,.605),lombo=(0,*LOM[1]),peito=(0,*LOM[0]),pesc1=(0,PESC[0][0]-.02,PESC[0][1]+.02),pesc2=(0,*PESC[2][:2]),cabeca=(0,*PESC[3][:2]),queixo=(0,*QJ)); PAI=dict(garupa=None,lombo='garupa',peito='lombo',pesc1='peito',pesc2='pesc1',cabeca='pesc2',queixo='cabeca')
for s,L in((1,'E'),(-1,'D')):
    JU['orelha'+L]=tuple(h3(s*.094,-.040,.074)); PAI['orelha'+L]='cabeca'; X=s*XF
    for o,q,pa in(('escap','esc','peito'),('umero','omb','escap'),('antebr','cot','umero'),('canela','joe','antebr'),('pataf','bol','canela')): JU[o+L]=(X,*FR[q]); PAI[o+L]=pa+('' if pa=='peito' else L)
    JU['dedof'+L]=(X,PF[0]-.03,.03); PAI['dedof'+L]='pataf'+L; X=s*XT
    for o,q,pa in(('coxa','qua','garupa'),('gaskin','sol','coxa'),('metat','jar','gaskin'),('patat','bol','metat')): JU[o+L]=(X,*TR[q]); PAI[o+L]=pa+('' if pa=='garupa' else L)
    JU['dedot'+L]=(X,PT[0]-.03,.03); PAI['dedot'+L]='patat'+L
for k,(pa,j,_) in MOLES.items(): JU[k]=j; PAI[k]=pa
JM={k:A(*v)*K3 for k,v in JU.items()}
def barriga_(V,W):
    b=.55*np.exp(-((V[:,1]-.06)/.17)**2)*sm((.60-V[:,2])/.16)*sm((V[:,2]-.33)/.07)*(np.abs(V[:,0])<.26)*(1-np.minimum(1,sum(W.get(k+L,0) for k in('coxa','gaskin','umero','antebr') for L in 'ED')*2)); return {**{k:v*(1-b) for k,v in W.items()},'barriga':b}
def monta(enf,det=1.):
    p,nf=corpo_(int(5200*det)); V=p.V[0]; W=p.W[0]   # barriga solta
    p.W[0]=barriga_(V,W)
    cabeca(p); patas(p,DED,dict(f=.0285,t=.0245),(.02,.006),cl='crina',sola='sola',alt=.060)
    garras(p); pelagem(p); rabo(p); marcas(p,lua=enf is not enfe); enf(p); p.fecha(); p.recorta(nf,camadas(p),9.); p.sombra(n=26,r=.20,piso=.66); p.V=p.V*K3; return p
def corpo_(tris):
    c=Corpo(VOL); V,F=c.malha(.0072,tris,onde,sig=.50,it=24,cache=AQUI+'/cache_urso_fen'); p=PecasQ(c); g=np.random.default_rng(5); V=np.array(V); V[:,2]=np.maximum(V[:,2],0); F=[tuple(f) for f in F]; p.poe(V,F,['pelo']*len(F),None,[1+.035*(g.random()-.5)*2 for _ in F]); p.bvh=BVHTree.FromPolygons([tuple(v) for v in V],F); p.nm=len(V); p.mec=[]; p.panos=[]; return p,len(F)
def malhas(q):
    for k in q: c,e=SK[k]; fera.malha(k,monta(e),c,BR,ME)
if __name__=='__main__':
    a=sys.argv[1:]; q=[x for x in a if x in SK] or list(SK)
    if 'malha' in a: malhas(q)
    import urso_mov as m
    if 'poses' in a: m.grava()
    if 'testa' in a: fera.testa('f_urso',list(SK),m.CL)
