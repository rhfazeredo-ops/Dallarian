"""Lunara, druida elfa lunar: pele roxa, cabelo verde-azul comprido, cajado na direita, mao esquerda aberta. python3 heroi.py lunara [lun0 lun lunl lunb lune lunh]"""
from lyandra_base import *
import lyandra_base as LB
import kazhra as K
from kazhra import tuboo,chapa,chapa_lua,aro_,risco3,Pano,tufo,frente,joia_,atadura
RACA=dict(ELFA,bus=.76,cab=1.12,om=-.004,qd=.022,mao=1.08,pe=.98,per=1.11)
PELE=dict(pele=(214,150,220),pele2=(166,98,180),labio=(176,52,92),risco=(74,26,60),iris=(214,250,255),cilio=(40,20,52),sobr=(9,58,58),tatu=(126,48,150),cabelo=(13,80,77),mecha=(17,95,88),fundo=(12,56,70),fita=(224,176,84),lua=(232,236,244),folhinha=(132,196,60))
X_,Y_,Z_=A(1,0,0),A(0,1,0),A(0,0,1)
def _longa(g,V,z0,comp,coxa=.55,mole=('saiaF','saiaT','saiaE','saiaD'),canela=.0):
    """saia comprida dela: a passagem da coxa para a canela e espalhada (sem vinco na altura do joelho)"""
    if comp<.5: return LB._ps(g,V,z0,comp,coxa,mole,canela)
    V=np.asarray(V); u=np.clip((z0-V[:,2])/comp,0,1); e=sm(u*1.25); a=np.arctan2(V[:,0],-V[:,1]); W={}; fe=np.clip(np.sin(a)*1.35,-1,1); le=sm(.5+fe*.9); fr=np.clip(np.cos(a),0,1); tr=np.clip(-np.cos(a),0,1); es=np.clip(np.sin(a),0,1); di=np.clip(-np.sin(a),0,1); s=fr+tr+es+di
    cx=(.90*fr+.66*tr+.84*(es+di))/s*e; k=.72*sm((g.J['calf_l'][2]+.24-V[:,2])/.52); W['pelvis']=1-e
    for l,q in(('l',le),('r',1-le)): W['thigh_'+l]=cx*q*(1-k); W['calf_'+l]=cx*q*k
    for b,x in zip(mole,(fr,tr,es,di)): W[b]=(e-cx)*x/s
    return W
LB._pesos_longa=_longa
# ------------------------------------------------ medidas e corpo
def medidas(): J=juntas(RACA); return J,J['spine_01'][2]+.015,J['spine_03'][2]   # juntas, cintura, peito
def membros(C,J):
    r=[]
    for x,y,z in C: a=abs(x); r.append('A' if a>J['lowerarm_l'][0] and z>1.3 else 'B' if a>J['upperarm_l'][0]-.03 and z>1.38 else 'T' if z>J['pelvis'][2]-.02 else 'P')
    return r
def corpo_g(cortes,classe):
    J=medidas()[0]; g=GL(RACA,cache='lun',cortes=cortes); g.nu(lambda C:['pele' if p=='T' and z>J['neck_01'][2]-.02 and abs(x)<.085 else classe(x,y,z,p) for (x,y,z),p in zip(C,membros(C,J))]); return g
def maos(g,cl='pele'): mao(g,'r','punho',cl); mao(g,'l','aberta',cl)
# ------------------------------------------------ cabeca
def _desce(P,mole):
    """pesos ao longo da mecha pela altura do ponto: cabeca -> nuca -> costas (ou tranca)"""
    Q,_=curva(np.asarray(P,float),8)
    def W(u):
        q=np.array([[np.interp(t,np.linspace(0,1,len(Q)),Q[:,k]) for k in range(3)] for t in np.atleast_1d(u)]); z=q[:,2]
        if mole=='costas': a=sm((.03-z)/.17); b=sm((-.20-z)/.22); return {'head':1-a,'sol1':a*(1-b),'sol2':a*b}
        a=sm((.06-z)/.16); b=.55*sm((-.10-z)/.14); return {'head':1-a,mole:a*(1-b),'spine_03':a*b}
    return W
def olhos(c):
    """amendoados, acesos, sem pupila; cada ponto assenta na face. palpebra de cima calma"""
    C0=[(-.0215,-.0035),(-.014,.0052),(-.002,.0098),(.011,.0092),(.0215,.0030),(.014,-.0050),(.001,-.0078),(-.013,-.0072)]
    for s in(-1,1):
        f=lambda k,kz,o,dz=0.,m=.0045:[c.sup((.0345+x*k)*s,.1030+z*kz+dz,o) for x,z in C0]+[c.sup(.0345*s,.1030+dz,o+m)]
        F=[(i,(i+1)%8,8) for i in range(8)]; F=F if s>0 else [q[::-1] for q in F]; P=f(1.20,1.42,.0012,.0012,.001); c.poe(P,F,'cilio'); c.poe(f(1.,1.,.0042,0.,.0030),F,'iris')
        V,G=grade([[c.sup((.0345+x*1.12)*s,.1030+z*1.05+dz,o) for x,z in ((-.0215,-.0015),(-.014,.0062),(-.002,.0106),(.011,.0102),(.0235,.0052))] for dz,o in((-.0012,.0062),(.0042,.0034))]); c.poe(V,G if s<0 else [q[::-1] for q in G],'cilio')
def rosto(g,enfeite=1):
    """sereno: olhos grandes acesos sem pupila, sobrancelha comprida que passa da testa, folhas roxas na face"""
    c=Cara(g,'elfo',1,larg=.98,queixo=.90,nariz=.80); c.pele(labio=None); olhos(c); K.boca(c); c.orelhas(comp=.20,abre=.165,sobe=.070)
    for s in(-1,1):
        P=[c.sup(x*s,z,.003) for x,z in((.0125,.1300),(.032,.1372),(.054,.1365))]+[A(.084*s,-.054,.143),A(.124*s,-.034,.160)]; P=curva(np.array(P),2)[0]; n=len(P); w=np.interp(np.linspace(0,1,n),[0,.3,.7,1],[.0045,.0062,.0052,.0012]); N=np.tile(un((.35*s,-1,.1)),(n,1)); V=np.vstack([np.stack([p+Z_*a,p+A(.0,-.004,0),p-Z_*a]) for p,a in zip(P,w)]); F=[(i*3+j,i*3+j+1,i*3+j+4,i*3+j+3) for i in range(n-1) for j in(0,1)]; c.poe(V,F if s<0 else [f[::-1] for f in F],'sobr')
    # tatuagem de folhas debaixo do olho esquerdo dela e pontinhos do outro lado
    for s in(1,-1):
        for a,l,w in((-78,.026,.0062),(-38,.024,.0056),(-118,.022,.0052),(4,.017,.0042)):
            o=A(.049,.0885); q=[(0,0),(l*.45,w),(l,0),(l*.45,-w)]; r=rad(a); P=[c.sup((o[0]+x*Co(r)-y*S(r))*s,o[1]-.004+x*S(r)+y*Co(r),.0016) for x,y in q]; c.poe(P,[(0,1,2,3) if s<0 else (3,2,1,0)],'tatu')
    return c
COST=lambda P:_desce(P,'costas')
def _tras(c,P,off):
    """pontos abaixo da nuca passam por fora das costas (roupa com espessura off)"""
    o=[]
    for x,y,z in P:
        if z<-.03: w=c.m((x,0,z)); b=c.g.c.raio(A(np.clip(w[0],-.13,.13),0,max(w[2],1.10)),(0,1,0),off,mx=.35)[0][1]; y=max(y,(b-c.o[1])/c.k)
        o.append((x,y,z))
    return o
def cabelo(c,off=.045,trancas=1,frente_=.02,solto=1,comp=1.,anel='fita'):
    """risca no alto, mechas largas onduladas ate a cintura, duas trancas na frente com aneis"""
    c.calota('cabelo',lambda C:(C[:,2]>.158+.30*np.maximum(0,-C[:,1]-.03)-.30*np.maximum(0,np.abs(C[:,0])-.030))|((C[:,1]>.030)&(C[:,2]>.045))|((C[:,1]>-.028)&(C[:,2]>.112)),.006,.82)
    pf=(.50,.95,1.05,1.,.85,.42)
    if solto:
        for s in(-1,1):
            # moldura do rosto: nasce na risca, desce pela testa e vai para tras da orelha
            f=lambda P,w,e,cl,n=8,W=None,pf=pf,t=1.18: c.fio([(x*s,y,z) for x,y,z in P],w,e,cl,n=n,perfil=pf,W=W,topo=t)
            f([(.002,-.074,.226),(.038,-.100,.208),(.076,-.088,.170),(.094,-.060,.112),(.106,-.050,.052),(.094,-.066,-.010),(.106,-.060,-.060)],.027,.019,'mecha',12,W=COST([(.1,-.06,.03)]*2),pf=(.45,.9,1.05,1.,.9,.30)); f([(.000,-.044,.254),(.046,-.066,.244),(.088,-.052,.196),(.110,-.022,.138),(.116,.006,.085)],.037,.022,'cabelo',9,pf=(.45,.95,1.05,1.,.7)); f([(-.002,.006,.264),(.050,-.004,.254),(.096,.018,.200),(.114,.044,.130)],.042,.022,'mecha',8); f([(-.002,.050,.258),(.050,.066,.234),(.092,.082,.165),(.106,.088,.085)],.044,.022,'cabelo',8)
            # lados atras da orelha: volume ondulado que cai por cima do ombro para as costas
            for P,w,cl in(([(.066,-.004,.224),(.116,.040,.150),(.138,.056,.070),(.126,.064,.005),(.168,.074,-.060),(.158,.095,-.140),(.196,.105,-.220),(.172,.120,-.290),(.204,.130,-.345)],.044,'cabelo'),([(.040,.050,.246),(.096,.092,.150),(.112,.106,.050),(.096,.114,-.040),(.136,.120,-.140),(.112,.130,-.250),(.156,.138,-.350),(.134,.150,-.430),(.160,.170,-.480)],.050,'mecha'),([(.016,.064,.248),(.042,.122,.150),(.050,.132,.040),(.066,.138,-.080),(.044,.142,-.210),(.080,.148,-.340),(.050,.154,-.470),(.078,.175,-.550)],.052,'cabelo'),([(.080,.030,.160),(.134,.034,.085),(.152,.044,.020),(.140,.056,-.030),(.196,.072,-.085),(.184,.092,-.150),(.222,.100,-.205)],.034,'mecha')): P=_tras(c,[(x,y,.06+(z-.06)*comp if z<.06 else z) for x,y,z in P],off); f(P,w,.028,cl,len(P)*2-2,COST([(x*s,y,z) for x,y,z in P]),(.5,1.,1.08,1.,.95,.80,.30))
        P=_tras(c,[(0,.055,.246),(0,.122,.160),(.006,.134,.040),(-.008,.138,-.080),(.010,.140,-.220),(-.008,.145,-.360),(.006,.150,-.500*comp),(0,.17,-.570*comp)],off+.012); c.fio(P,.050,.028,'mecha',n=14,perfil=(.5,1.,1.08,1.,.95,.8,.30),W=COST(P),topo=1.2)
        for x in(-.10,-.035,.035,.10): P=_tras(c,[(x*.8,.088,.10),(x,.105,-.02),(x*1.1,.11,-.18),(x*1.05,.12,-.34*comp)],off-.018); c.fio(P,.050,.018,'fundo',n=8,perfil=(.8,1.,1.,.9,.5),W=COST(P),topo=1.)
    if trancas: trancas_(c,frente_,anel)
    return c
def trancas_(c,frente_=.02,anel='fita',x0=.088,zf=-.30):
    g=c.g
    for s,l in((1,'l'),(-1,'r')):
        P=[((x0+.004)*s,-.070,.118),((x0+.010)*s,-.080,.055)]
        for z,x in((-.02,.094),(-.09,.090),(-.16,.084),(-.23,.080),(zf,.078)):
            w=c.m((x*s,0,z)); y=(g.c.raio(A(w[0]*.9,0,min(w[2],1.53)),(0,-1,0),frente_+.022,mx=.3)[0][1]-c.o[1])/c.k; P.append((x*s,min(y,-.082),z))
        W=_desce(P,'tra_'+l); Q,_=curva(np.array(P),8); cc=np.r_[0,np.cumsum(np.linalg.norm(np.diff(Q,axis=0),axis=1))]; n=10; ps=lambda u:c.m(np.array([np.interp(u*cc[-1],cc,Q[:,k]) for k in range(3)]))
        # gomos em V alternados, dois por passo
        for i in range(n):
            u0,u1=(i-.15)/n*.93,(i+1.75)/n*.93; u0=max(u0,0); r=.0225*c.k*(1.06-.25*i/n)
            for e in(-1,1):
                a,b=ps(u0),ps(min(u1,1)); m=(a+b)/2; w=W(np.array([(u0+u1)/2])); w={k:float(v[0]) for k,v in w.items()}; d=b-a; tuboo(g,[a+X_*e*r*.95,m+X_*e*r*.55+A(0,-r*.35,0),b-X_*e*r*.25],[r*.30,r*.74,r*.34],('cabelo','mecha')[e>0],w,5,[(1.12,1.,.85,.78,.95)[k%5] for k in range(12)])
        for u in(.10,.44,.90): w={k:float(v[0]) for k,v in W(np.array([u])).items()}; a,b=ps(u-.016),ps(u+.016); tuboo(g,[a,(a+b)/2,b],[.0200*c.k,.0235*c.k,.0200*c.k],anel,w,7)
        w={k:float(v[0]) for k,v in W(np.array([1.])).items()}; a,b=ps(.90),ps(1.); d=un(b-a); tuboo(g,[a,a+d*.030,a+d*.080],[.013,.019,.004],'mecha',w,5)
def enfeite_lua(c,lado=-1,r=.036):
    """lua de prata e folhas presas na lateral do cabelo"""
    o=c.m((.072*lado,-.072,.216)); n=un((.55*lado,-.9,.35)); o=o+n*.030; chapa_lua(c.g,o+n*.012,n,Z_,r,'lua',CABE,.010,180 if lado>0 else 0)
    for a,l in((150,.060),(185,.052),(115,.050)): d=A(S(rad(a))*0+Co(rad(a))*-lado*-.8,.35,S(rad(a))*.8); folha(c.g,o+d*.018,d,n,l,.015,'folhinha',CABE,.10)
# ------------------------------------------------ folhas e panos
def petala(g,zc,an,la,cp,cl,barra='metal',off=.030,abre=.09,n=6,m=4,lb=.020,ponta=.12,coxa=.5,canela=0.,nerv=None,tom=1.,pot=1.):
    """pano em folha: termina em bico no meio, com debrum; nerv = classe da nervura central"""
    R,W=saia(g,zc,lambda a:cp-ponta*min(1,abs(a-an)/la)**pot,cl,None,abre=abre,ang=(an-la,an+la),n=n,m=m,off=off,coxa=coxa,canela=canela,tom=tom); barra and beira(g,R,W,barra,lb,.005)
    if nerv: P=Pano(R,W); P.traco(g,[(u,.5) for u in np.linspace(.10,.88,5)],nerv,.011,.004); [P.traco(g,[(u,.5),(u+.13,.5+e*.27)],nerv,.008,.003) for u in(.30,.52) for e in(-1,1)]
    return R,W
fralda=petala
def fo(g,o,d,n,l,w,cl,W=None,tom=1.,arco=.12,barra=None):
    """folha com debrum: a de tras, maior, aparece em volta"""
    if barra: nn=un(A(*n)-un(d)*(A(*n)@un(d))); folha(g,A(*o)-nn*.007,d,n,l*1.12,w*1.26,barra,W,arco,tom*.95); o=A(*o)+nn*.007
    folha(g,o,d,n,l,w,cl,W,arco,tom)
def ombro(g,l,r=(.122,.116,.096),off=(.006,0,.004),inc=-8,peso=(.60,.40)):
    s=1 if l=='l' else -1; o=g.J['upperarm_'+l]+A(s*.020,0,.006)+A(*off)*A(s,1,1); a=rad(inc); Zn=A(s*S(a),0,Co(a)); X=A(s*Co(a),0,-S(a)); r=A(*r); W={'clavicle_'+l:peso[0],'upperarm_'+l:peso[1]}
    q=lambda f,t,h=0.:o+X*Co(rad(t))*S(rad(f))*(r[0]+h)+Y_*S(rad(t))*S(rad(f))*(r[1]+h)+Zn*Co(rad(f))*(r[2]+h); nn=lambda f,t:un(X*Co(rad(t))*S(rad(f))/r[0]+Y_*S(rad(t))*S(rad(f))/r[1]+Zn*Co(rad(f))/r[2])
    return o,X,Zn,q,nn,W,r
def ombro_folhas(g,l,filas,base=None,th=100,cai=.55,**k):
    """ombreira de folhas: filas = [(ph, n, comprimento, largura, classe, barra)] de baixo para cima"""
    o,X,Zn,q,nn,W,r=ombro(g,l,**k); s=1 if l=='l' else -1
    if base: casco(g,o,(X,Y_,Zn),r*.95,None,base,None,(0,360),(0,88),10,3,.006,W=W)
    for i,(f,n,L,w,cl,ba) in enumerate(filas):
        for j,t in enumerate(np.linspace(-th,th,n)+(0 if i%2==0 else 0)): p=q(f,t,.004*i); N=nn(f,t); T=un(X*Co(rad(t))+Y_*S(rad(t))*.85); d=un(T-N*(T@N)*.55-Zn*cai*.35); fo(g,p,d,N,L*(1-.15*abs(t)/100),w,cl if isinstance(cl,str) else cl[j%len(cl)],W,(1.06,.94)[j%2],.16,ba)
    return o,X,Zn,q,nn,W
def manga(g,x0,cl='linho',x1=None,fofo=1.):
    """manga bufante: aneis em volta do braco, franzida embaixo do cotovelo"""
    J=g.J; x1=x1 or J['lowerarm_l'][0]+.085; n=10
    for s in(-1,1):
        R=[]
        for i,(t,r) in enumerate(((0,.058),(.18,.070),(.42,.079),(.66,.088),(.84,.088),(.95,.070),(1.,.052))): x=x0+(x1-x0)*t; c=A(s*x,J['upperarm_l'][1]+.004,J['upperarm_l'][2]-.010*S(math.pi*t)); R.append([c+A(0,Co(a),S(a))*r*fofo*(1.06 if k%2 else .95) for k,a in enumerate(TAU*(k+.5)/n for k in range(n))])
        V,F=grade(R,1); F=vira_(V,F+[tuple(range(n)),tuple(6*n+k for k in range(n))[::-1]])[:6*n]; W=pesos_braco(g,V,s); g.poe(V,F,cl,W,[(1.05 if k%2 else .93)*(1.-.03*(k//n)) for k in range(6*n)])
def pesos_braco(g,V,s):
    l='l' if s>0 else 'r'; x=np.abs(V[:,0]); J=g.J; a=sm((x-J['upperarm_l'][0]+.01)/.09); b=sm((x-J['lowerarm_l'][0]+.055)/.11); return {'clavicle_'+l:1-a,'upperarm_'+l:a*(1-b),'lowerarm_'+l:a*b}
def tronco(g,z0,z1,cl,off=.012,x=.175,cfun=None): return g.casca(lambda C:(C[:,2]<z1)&(C[:,2]>z0)&(np.abs(C[:,0])<x),off,cfun or cl)
def bota_salto(g,l,zb,cl,cll='sola',bico=None,dobra=None,off=.014,lam=(),cll2='metal'):
    s=1 if l=='l' else -1; J=g.J; g.casca(lambda C:(C[:,2]<zb)&(C[:,2]>.115)&(C[:,0]*s>0),off,cl); sapato_(g,l,cl,bico,cll,lam,cll2); a,b=J['calf_'+l],J['foot_'+l]; t=(a[2]-zb)/(a[2]-b[2])
    if dobra: cano(g,l,'canela',t-.02,t+.17,off+.012,dobra,None,abre=.014,m=2)
    return a,b,t
def sandalia(g,l,cl,sola='sola'):
    """pe descalco com tiras: deixa a pele do corpo aparecer"""
    K.solado(g,l,sola,.010,.022); [K.tira_pe(g,l,cl,dy,w,.008,.008) for dy,w in((-.045,.030),(-.108,.026))]
def unhas(g,l):
    """dedos do pe em blocos"""
    s=1 if l=='l' else -1; f=g.J['foot_'+l]; e=g.B['pe']
    for i,(dx,r,y) in enumerate(((-.030,.0150,-.212),(-.008,.0120,-.214),(.010,.0115,-.206),(.027,.0110,-.194),(.043,.0105,-.178))): o=A(f[0]+(dx+.006)*s,f[1]-.036+y*e+.02,.030); tuboo(g,[o+A(0,.05,.006),o+A(0,.015,.002),o+A(0,-.014,-.004)],[r,r*1.08,r*.66],'pele',{'ball_'+l:1.},5)
# ------------------------------------------------ cajado (osso arma: pegada na origem)
def haste(g,z0,z1,cl='pau',r=.0195,torto=.007,seed=1,n=15,nos=.22,cl2=None):
    rg=np.random.default_rng(seed); Z=np.linspace(z0,z1,n); m=np.clip((np.abs(Z)-.07)/.10,0,1); P=np.c_[rg.normal(0,torto,n)*m,rg.normal(0,torto,n)*m,Z]; R=r*(1+nos*(rg.random(n)*2-1)*m); P[0,:2]*=.3; R[0]*=.8; V,F=tubo(P,R,6); F=vira_(V,F); k=len(F); g.poe(V,F,[cl if not cl2 or (i//6+i%6)%3 else cl2 for i in range(k)],AR,[(1.10,.96,.86,.98,1.05,.90)[i%6]*(1.05 if (i//6)%2 else .95) for i in range(k)]); return P
def ramo(g,P,r0,r1,cl='pau',n=5,m=3,W=AR,meio=None):
    Q,_=curva(np.asarray(P,float),m); k=len(Q); R=np.interp(np.linspace(0,1,k),[0,.5,1],[r0,meio or (r0+r1)/2,r1]); tuboo(g,Q,R,cl,W,n,[(1.10,.95,.82,.92,1.05)[i%5]*(1.04 if (i//n)%2 else .96) for i in range((k-1)*n+2)]); return Q
def vinha(g,z0,z1,voltas,cl,r=.008,R=.026,fase=0.,folhas=(),clf='folhinha',lf=.075,wf=.022,n=8,pula=None,mb=None):
    N=int(voltas*n)+1; T=np.linspace(0,1,N); q=lambda t,k=1.:A(Co(fase+t*voltas*TAU)*R*k,S(fase+t*voltas*TAU)*R*k,z0+(z1-z0)*t); tuboo(g,[q(t) for t in T],r*np.interp(T,[0,.1,.9,1],[.4,1,1,.3]),cl,AR,4)
    for t in folhas: a=q(t); d=un(A(a[0],a[1],0)); folha(g,a,un(d+A(0,0,.75)),un(Z_-d*.6),lf,wf,clf,AR,.12); mb and None
def amarra(g,z,n,cl,r=.027,h=.011):
    for i in range(n): tuboo(g,[(0,0,z+h*(i-.45)),(0,0,z+h*i),(0,0,z+h*(i+.45))],[r*.86,r,r*.86],cl,AR,7)
def chapa2(g,o,pts,cl,h=.012,W=AR,tom=1.):
    """chapa dupla no plano xz do cajado"""
    for y in(-1,1): chapa(g,A(*o),(0,y,0),Z_,pts,cl,h,W,tom,0.)
def cristal(g,o,r,h0,h1,cl,W=AR,n=6): o=A(*o); tuboo(g,[o-Z_*h0,o-Z_*h0*.15,o+Z_*h1*.30,o+Z_*h1],[r*.06,r,r*.92,r*.05],cl,W,n,[(1.15,.80,1.,.86,1.08,.74)[i%6] for i in range(20)])
def lua3(g,o,r,cl,W=AR,esp=.016,g0=0.,ab=300,larg=.36,n=12):
    """crescente macico no plano xz; abertura virada para g0"""
    o=A(*o); R=[]
    for i in range(n+1):
        a=rad(g0+180-ab/2+ab*i/n); k=S(math.pi*i/n)**.75; w=larg*r*k+.012*r; e=esp*(.25+.75*k); d=A(Co(a),0,S(a)); R.append([o+d*r,o+d*(r-w*.5)-Y_*e,o+d*(r-w),o+d*(r-w*.5)+Y_*e])
    V,F=grade(R,1); F=vira_(V,F+[(0,1,2,3),tuple(n*4+j for j in(3,2,1,0))]); g.poe(V,F,cl,W,[(1.12,.94,.86,1.04)[i%4] for i in range(len(F))])
def chifre(g,P,r,cl,pc,W,galhos=(),m=3):
    """galhada: haste com pontas claras; galhos = [(t, direcao, comprimento)]"""
    Q,_=curva(np.asarray(P,float),m); k=len(Q); T=np.linspace(0,1,k); R=r*(1-.72*T); cs=[pc if T[i]>.70 else cl for i in range(k-1) for _ in range(5)]+[cl,pc]; V,F=tubo(Q,R,5); g.poe(V,vira_(V,F),cs,W,[(1.1,.95,.82,.92,1.04)[i%5] for i in range(len(F))])
    for t,d,L in galhos:
        i=int(t*(k-1)); a=Q[i]; d=un(d); b=a+d*L*.55+Z_*L*.05; e=a+d*L+Z_*L*.28; tuboo(g,[a,(a+b)/2,b,e],[R[i]*.80,R[i]*.68,R[i]*.55,.002],[cl]*10+[pc]*7,W,5)
# ------------------------------------------------ 1. Aprendiz da Mata
def lun0():
    J,zc,z3=medidas(); zb=.47; xs=J['upperarm_l'][0]; xp=.365; zp=z3-.015
    g=corpo_g([alt(zc),perna(zb),alt(zp,.21)]+braco(xp)+braco(J['lowerarm_l'][0]+.075),lambda x,y,z,p:'' if (p=='T' and z>zc-.02) or p=='B' else 'calca' if p in 'TP' else 'pele'); maos(g)
    c=rosto(g); cabelo(c,.060,frente_=.040); enfeite_lua(c)
    tronco(g,zc-.05,zp+.06,'mato',.012,.17); manga(g,.20)
    frente(g,[(-.030,z3-.005),(-.012,z3-.060),(0,z3-.115)],'broto',.012,.016,.004,2); frente(g,[(.030,z3-.005),(.012,z3-.060),(0,z3-.115)],'broto',.012,.016,.004,2)
    # capinha com gola de capuz e barra de folhas
    R=g.casca(lambda C:(C[:,2]>zp)&(np.abs(C[:,0])<xp)&(C[:,2]<J['neck_01'][2]+.02),lambda V:.030+.022*sm((np.abs(V[:,0])-xs)/.16)*(V[:,2]>1.4),'musgo'); K.cachecol(g,'musgo','musgo2')
    for l in 'lr':
        s=1 if l=='l' else -1; a=J['upperarm_'+l]; W={'upperarm_'+l:1.}
        for k,(x,L,cl,o_,m) in enumerate(((xp-.012,.085,'broto',.048,9),(xp-.060,.085,'musgo2',.056,9))):
            for i in range(m): t=TAU*(i+.5*k)/m; d=A(0,Co(t),S(t)); p=g.c.raio(A(s*x,a[1],a[2]),d,o_,mx=.25)[0]; folha(g,p,un(A(s,0,0)+d*.22),d,L*(1.+.25*max(0,S(t))),.040,cl,W,.05,(1.06,.94)[i%2])
    for k,(z,L,cl,o_) in enumerate(((zp+.018,.085,'broto',.034),(zp+.062,.080,'musgo2',.044))):
        for f in(-1,1):
            for x in np.linspace(-.165,.165,7)+(.024 if k else 0): p=g.c.raio(A(x,.01,z),(x*1.2,f,0),o_,mx=.35)[0]; folha(g,p,A(x*.5,f*.22,-1),(x*2,f,.1),L,.036,cl,None,.05,(1.05,.95)[int(round(x*18))%2])
    q=noC(g,A(0,0,z3+.095),(0,-1,0),.070); fo(g,q+A(0,0,.050),(.15,-.10,-1),(0,-1,.15),.095,.034,'couro2',{'spine_03':1.},1.15,.1,'metal')
    # vestido em panos
    saia(g,zc+.005,lambda a:.50+.05*Co(rad(a*5)),'mato','broto',.030,.100,(38,322),20,5,.012,pregas=.006,np_=10)
    R,W=fralda(g,zc+.008,0,46,.56,'mato','broto',.026,.100,8,5,.026,.13); P=Pano(R,W); [P.forma(g,.80,v,[(0,.10),(.014,.02),(0,-.05),(-.014,.02)],'broto',.004) for v in(.16,.84)]
    for a,cp in((98,.46),(-98,.46)): fralda(g,zc+.006,a,40,cp,'mato2','broto',.020,.105,6,4,.024,.10)
    cinto(g,zc+.014,.040,'couro2',.013,.022); cinto(g,zc-.020,.034,'couro',.013,.034,inc=.022); fivela(g,zc+.008,.034,.032,'metal','couro2',.044)
    q,d,x,W=K.bolsa_xama(g,-46,zc-.115,1,'bolsa',1.05,'fita'); [folha(g,q+Z_*.06+x*e*.022,x*e*.6+Z_,d,.075,.013,'lilas',W,.1) for e in(-1.6,-.5,.5)]
    for l in 'lr':
        t0=.30; cano(g,l,'ante',.30,.98,.011,'couro2',None); atadura(g,l,.33,.97,'couro2','couro',5,.010,lg=.020)
        a,b,t=bota_salto(g,l,zb,'bota',dobra='couro'); [volta(g,a+(b-a)*t_,(0,0,1),.026,'bota',.009,.014,10,{'calf_'+l:.8,'foot_'+l:.2},inc=i_,tom=k_) for t_,i_,k_ in((.66,.012,1.15),(.84,-.010,.85))]
    # cajado: galho torto com forquilha, corda e duas folhas
    haste(g,-1.13,.62,'pau',.021,.008,3); ramo(g,[(0,0,.58),(-.020,0,.66),(-.078,0,.74),(-.088,0,.84),(-.062,0,.93)],.024,.007); ramo(g,[(0,0,.58),(.020,0,.66),(.072,0,.73),(.088,0,.82),(.066,0,.92)],.024,.007); ramo(g,[(-.080,0,.77),(-.110,0,.80),(-.118,0,.84)],.010,.004); amarra(g,.555,4,'fita',.030)
    for d,l,w in(((-1,-.15,.35),.170,.046),((-.75,.2,-.55),.140,.040),((-.9,-.3,.9),.110,.032)): folha(g,(-.020,0,.60),d,(0,-1,.4),l,w,'folhinha',AR,.10)
    return g,dict(BASE,**PELE,mato=(46,92,50),mato2=(38,78,46),musgo=(84,112,44),musgo2=(64,92,40),broto=(168,194,62),linho=(226,208,180),calca=(74,46,38),bota=(128,78,52),bolsa=(132,84,50),erva=(104,172,60),lilas=(160,110,214),corda=(206,166,98),pau=(152,100,54),**{k:v for k,v in dict(couro=(150,92,58),couro2=(100,60,40)).items() if 0}),dict(metal=.7,fita=.45,lua=.5),dict(iris=.9)
# ------------------------------------------------ pecas das outras roupas
def gema3(g,o,n,w,h,cl,mb='metal',W=None,e=.012):
    """losango com moldura"""
    o=A(*o); n=un(n); W=W or pesa(g,o); chapa(g,o,n,Z_,losango(w*1.45,h*1.38),mb,e*.7,W); chapa(g,o+n*e*.5,n,Z_,losango(w,h),cl,e,W)
def joia3(g,o,n,w,h,cl,mb='metal',W=None,e=.014,k=8):
    """oval com moldura"""
    o=A(*o); n=un(n); W=W or pesa(g,o); f=lambda q:[(w*q*S(TAU*i/k),h*q*Co(TAU*i/k)) for i in range(k)]; chapa(g,o,n,Z_,f(1.36),mb,e*.6,W); chapa(g,o+n*e*.45,n,Z_,f(1.),cl,e,W)
def risca(g,pts,cl,larg=.012,off=.016,esp=.005,n=3):
    """filete espelhado no peito"""
    for s in(-1,1): frente(g,[(s*x,z) for x,z in pts],cl,larg,off,esp,n)
def espiral(r,v=1.25,n=11,g0=0.,s=1): return [(s*r*(1-.80*t)*Co(rad(g0)+t*v*TAU),r*(1-.80*t)*S(rad(g0)+t*v*TAU)) for t in np.linspace(0,1,n)]
def bracadeira(g,l,cl,barra,gema=None,t0=.28,t1=.97,abre=.012,linhas=0,cll=None):
    s=1 if l=='l' else -1; cano(g,l,'ante',t0,t1,.013,cl,barra,.018,abre=abre,m=3); a,b=g.J['lowerarm_'+l],g.J['hand_'+l]; W={'lowerarm_'+l:1.}
    if linhas: P=[g.c.raio(a+(b-a)*t,(0,y,1),.018,mx=.2)[0] for t,y in((.36,.5),(.50,.12),(.66,-.30),(.84,.10),(.92,.45))]; P=curva(np.array(P),2)[0]; V,F=fita(P,[(0,0,1)]*len(P),np.cross((0,0,1),np.gradient(P,axis=0)),.014,.006); g.poe(V,F,cll or barra,W)
    for t in(gema[1] if gema else ()): p=g.c.raio(a+(b-a)*t,(0,-.25,1),.018,mx=.2)[0]; joia3(g,p,(0,-.25,1),.020,.026,gema[0],barra,W)
penas_ombro=ombro_folhas
def frasco(g,ang,z,cl='agua',k=1.,off=.04): d=A(S(rad(ang)),-Co(rad(ang)),0); q=g.c.raio(centro(g,z),d,off)[0]; W={'pelvis':.8,'thigh_l' if d[0]>0 else 'thigh_r':.2}; tuboo(g,[q-Z_*.045*k,q-Z_*.035*k,q+Z_*.020*k,q+Z_*.036*k],[.012*k,.021*k,.021*k,.011*k],cl,W,6); tuboo(g,[q+Z_*.030*k,q+Z_*.056*k],[.013*k,.013*k],'couro2',W,6)
def alforje(g,ang,z,cl='couro',tampa='couro2',k=1.35,off=.030): bolsa(g,ang,z,cl,.046*k,.046*k,.030*k,tampa,'metal',off)
def raminho(g,ang,z,cl='lilas',n=3,k=1.,off=.05):
    """ervas penduradas de cabeca para baixo"""
    d=A(S(rad(ang)),-Co(rad(ang)),0); q=g.c.raio(centro(g,z),d,off)[0]; x=un(np.cross(Z_,d)); W={'pelvis':.6,'thigh_l' if d[0]>0 else 'thigh_r':.4}; tuboo(g,[q+Z_*.03,q-Z_*.0],[.014,.017],'fita',W,5)
    for i in range(n): e=(i-(n-1)/2); b=q+x*e*.018; c_=b+x*e*.030*k-Z_*.075*k+d*.012; tuboo(g,[b,c_],[.005,.005],'erva',W,4); tuboo(g,[c_+Z_*.01,c_-Z_*.022*k,c_+x*e*.012-Z_*.066*k],[.009*k,.015*k,.004],cl,W,5)
def joelheira(g,l,cl,barra,gema,w=.058,h=.095,bico=1,clg=None):
    s=1 if l=='l' else -1; p=joelho(g,l,cl,barra,None,w,h,off=.030,z=-.012); W={'calf_'+l:.65,'thigh_'+l:.35}; gema3(g,p+A(0,-.026,0),(0,-1,0),w*.42,h*.42,gema,clg or barra,W)
    if bico: [espinho(g,p+A(e*w*.72,.004,h*.30),p+A(e*w*1.35,.022,h*(.95)),.013,barra,W,4) for e in(-1,1)]
    return p
def so_perna(z1): return lambda x,y,z,p:z<z1
# ------------------------------------------------ 2. Guardia do Luar
def lun():
    J,zc,z3=medidas(); zb=.56; xs=.30; zt=J['neck_01'][2]-.005
    g=corpo_g([alt(zc),perna(zb),alt(zt,.16)]+braco(xs)+braco(J['lowerarm_l'][0]+.075),lambda x,y,z,p:'' if (p=='T' and z>zc-.02) or p=='B' else 'calca' if p in 'TP' else 'pele'); maos(g)
    c=rosto(g); cabelo(c,.050,frente_=.030); enfeite_lua(c); manga(g,.19)
    m_=lambda z:.030+.040*np.clip((z-zc)/(z3-zc+.05),0,1)
    tronco(g,zc-.05,zt,'mato',.012,.19,lambda c_:'couro' if c_[1]<.0 and abs(c_[0])<m_(c_[2]) and c_[2]<z3+.03 else 'couro' if c_[1]<.0 and abs(c_[0])>.115 and c_[2]<z3-.06 else 'folhaC' if c_[1]<-.05 and z3-.05<c_[2]<z3+.065 and abs(c_[0])<.14 else 'mato')
    risca(g,[(.030,zc+.03),(.040,z3-.11),(.064,z3-.035),(.030,z3+.05),(.0,z3+.09)],'metal',.013,.016); risca(g,[(.118,zc+.04),(.108,z3-.10),(.130,z3-.045)],'metal',.012,.016); risca(g,[(.064,z3-.045),(.110,z3-.055),(.140,z3-.01)],'metal',.011,.016)
    for i in range(3): z=zc+.06+i*.040; risca(g,[(.0,z-.018),(.030,z+.012)],'couro2',.012,.014,.004,1)
    gola(g,'mato','metal',.074,24); q=noC(g,A(0,0,z3+.118),(0,-1,0),.046); W={'spine_03':.8,'neck_01':.2}; chapa_lua(g,q,(0,-1,.12),Z_,.042,'lua',W,.016,90); chapa(g,q+A(0,-.004,.020),(0,-1,.1),Z_,losango(.010,.016),'gema',.012,W)
    for l in 'lr':
        s=1 if l=='l' else -1; o,X,Zn,Q,nn,W=ombro_folhas(g,l,[(86,7,.175,.042,'folhaC','metal'),(62,6,.165,.042,'mato','metal'),(36,5,.145,.042,'folhaC','metal')],'mato2',100,.60,r=(.116,.118,.090))
        b=Q(22,-20); chifre(g,[b-X*.05+A(0,-.02,-.012),b+X*.010+Zn*.022,b+X*.085+Zn*.030,b+X*.135+Zn*.085,b+X*.130+Zn*.150],.027,'pau','pau2',W,[(.45,X*.7-Zn*.1+A(0,-.3,0),.060),(.20,Zn+A(0,-.5,0),.055)]); gema3(g,Q(34,-62,.018),nn(34,-62),.018,.026,'gema','metal',W); folha(g,b-X*.03+Zn*.02,Zn+X*.3+A(0,.4,0),(0,-1,.2),.075,.020,'folhinha',W,.1)
        cano(g,l,'ante',.32,.97,.012,'couro2','metal',.013); atadura(g,l,.38,.92,'couro2','couro',4,.012,lg=.024)
    # saias de folhas em camadas: curtas por cima, compridas por baixo
    saia(g,zc-.02,lambda a:.80+.05*(int(abs(a)/18)%2),'claro',None,.0,.150,(118,242),8,6,.018,coxa=.45,canela=.25)
    petala(g,zc,180,36,.84,'mato2','metal',.026,.160,8,6,.022,.16,.45,.25)
    for s in(-1,1):
        for an,la,cp,cl,of,ab in((132,34,.74,'mato',.030,.165),(96,32,.68,'folhaC',.034,.160),(62,30,.60,'mato',.038,.145),(112,34,.46,'folhaC',.046,.130),(70,32,.40,'mato2',.050,.115),(92,34,.24,'mato',.058,.080)): petala(g,zc+.004,s*an,la,cp,cl,'metal',of,ab,6,4,.018,.13 if cp>.3 else .08,.55,.2 if cp>.5 else 0.)
        petala(g,zc+.002,s*26,16,.33,'folhaC','metal',.046,.085,4,3,.014,.08)
    R,W=petala(g,zc+.004,0,19,.66,'mato','metal',.060,.100,6,6,.024,.11,.55,.1); P=Pano(R,W); P.traco(g,[(u,.5) for u in np.linspace(.34,.80,5)],'folhinha',.010,.005)
    for u,e,l_ in((.34,0,.075),(.44,-1,.075),(.44,1,.075),(.56,-1,.070),(.56,1,.070),(.68,-1,.050),(.68,1,.050)): dx,dz=(e*.85,.55) if e else (0,1.); n_=(-dz,dx); P.forma(g,*P.em(u,.5,dx*l_*.5,dz*l_*.5),[(dx*l_*a+n_[0]*b,dz*l_*a+n_[1]*b) for a,b in((-.5,0),(0,.014),(.5,0),(0,-.014))],'folhinha',.007)
    for an in(-26,-10,10,26): d=A(S(rad(an)),-Co(rad(an)),0); q=g.c.raio(centro(g,zc),d,.080)[0]; folha(g,q-Z_*.01,A(d[0]*.3,-.10,-1),d,.115,.028,'folhinha' if abs(an)<20 else 'folhaC',{'pelvis':.7,'tab1':.3},.05)
    cinto(g,zc+.040,.018,'metal',.016,.030); cinto(g,zc+.014,.046,'couro',.016,.048); cinto(g,zc-.018,.018,'metal',.016,.062,inc=.004); cinto(g,zc-.040,.032,'couro2',.014,.070,inc=.026); q=noC(g,centro(g,zc+.014),(0,-1,0),.086); gema3(g,q,(0,-1,0),.034,.046,'lua','metal',{'pelvis':1.},.016); chapa(g,q+A(0,-.018,0),(0,-1,0),Z_,losango(.016,.024),'gema',.012,{'pelvis':1.})
    alforje(g,-52,zc-.110,'couro','couro2',1.5,.115); frasco(g,-26,zc-.090,'agua',1.25,.110); raminho(g,38,zc-.06,'lilas',4,1.4,.110)
    for l in 'lr':
        a,b,t=bota_salto(g,l,zb,'couro',lam=()); atadura(g,l,t+.10,.96,'couro','couro2',5,.016,('calf_','foot_'),.026); joelheira(g,l,'metal','metal','gema',.056,.090,0,'lua'); cano(g,l,'canela',t-.02,t+.07,.030,'couro2','metal',.014,abre=.006,m=1); q=g.c.raio(a+(b-a)*.80,(0,-1,0),.030,mx=.2)[0]; gema3(g,q,(0,-1,.1),.017,.024,'gema','metal',{'calf_'+l:1.})
    # cajado: galhada viva, lua de prata e cristal
    haste(g,-1.13,.58,'pau',.022,.007,5); vinha(g,-1.05,.50,5.5,'broto',.0085,.027,.4,(.05,.22,.40,.60,.80,.95),'folhinha',.085,.026); coroa_galhos(g,.54,'pau','pau2','folhinha'); lua3(g,(0,0,.76),.072,'lua',esp=.020,g0=90,ab=290,larg=.42); cristal(g,(0,0,.795),.034,.060,.075,'cristal'); chapa2(g,(0,0,.80),losango(.014,.026),'gema',.040)
    return g,dict(BASE,**PELE,mato=(40,86,46),mato2=(30,68,40),folhaC=(86,136,54),broto=(146,182,60),claro=(176,186,120),linho=(226,208,180),calca=(74,48,40),erva=(104,160,60),lilas=(158,112,212),pau=(146,96,54),pau2=(206,160,96),gema=(34,150,76),cristal=(226,246,236),agua=(196,232,216)),dict(metal=.8,fita=.45,lua=.55),dict(iris=.9,cristal=.35)
def coroa_galhos(g,z,cl,pc,fl=None,k=1.,W=AR):
    """dois galhos em taca com esporoes, no alto do cajado"""
    for s in(-1,1):
        Q=ramo(g,[(0,0,z-.04),(s*.050*k,0,z+.045*k),(s*.125*k,0,z+.120*k),(s*.140*k,0,z+.230*k),(s*.095*k,0,z+.330*k),(s*.060*k,0,z+.385*k)],.025,.006,cl,5,3)
        for i,(d,L) in {5:((s*1.,-.1,.10),.085),8:((s*.9,.15,.55),.095),11:((s*.7,-.1,.9),.085)}.items(): e=Q[i]+un(d)*L*k; ramo(g,[Q[i],(Q[i]+e)/2-Z_*.008,e+Z_*.022],.014,.004,pc,4,2)
        if fl: [folha(g,Q[i],d,(0,-1,.3),.090*k,.026*k,fl,W,.10) for i,d in((3,(s*.9,-.3,.5)),(7,(s*1.,.2,-.3)),(10,(s*.8,-.2,.7)),(13,(-s*.1,-.3,1.)))]
# ------------------------------------------------ 3. Rainha do Luar
def lunl():
    J,zc,z3=medidas(); zt=J['neck_01'][2]-.005
    g=corpo_g([alt(zc),alt(zt,.16),perna(.155)],lambda x,y,z,p:'' if p=='T' and z>zc-.02 and abs(x)<.15 else 'pele' if z<.155 else 'negro'); maos(g,'negro')
    c=rosto(g); cabelo(c,.045,frente_=.030)
    tronco(g,zc-.05,zt,'negro2',.010,.175,lambda c_:'mato' if c_[1]<0 and abs(c_[0])<.066+.25*max(0,c_[2]-zc-.05) else 'negro2'); risca(g,[(.064,zc+.03),(.072,z3-.10),(.104,z3-.02),(.130,z3+.04),(.100,z3+.11),(.052,z3+.145)],'cobre',.018,.016,.007); gola(g,'mato','cobre',.074,20); q=noC(g,A(0,0,z3+.125),(0,-1,0),.036); joia3(g,q,(0,-1,.1),.017,.024,'gema','cobre',{'spine_03':.8,'neck_01':.2})
    # arvore bordada
    frente(g,[(0,zc+.05),(0,z3-.10),(0,z3+.01)],'cobre',.024,.015,.007,3); risca(g,[(0,z3-.07),(.030,z3-.045),(.052,z3+.0),(.048,z3+.045)],'cobre',.013,.015,.006); risca(g,[(0,z3-.02),(.020,z3+.02),(.018,z3+.075)],'cobre',.011,.015,.006); risca(g,[(.030,z3-.045),(.064,z3-.045),(.082,z3-.012)],'cobre',.010,.015,.006); risca(g,[(0,z3-.12),(.022,z3-.145),(.050,z3-.140)],'cobre',.011,.015,.006); risca(g,[(0,zc+.08),(.020,zc+.055),(.045,zc+.06)],'cobre',.011,.015,.006)
    for l in 'lr':
        s=1 if l=='l' else -1; o,X,Zn,Q,nn,W=penas_ombro(g,l,[(88,8,.200,.032,('pena','pena2'),None),(72,7,.165,.032,'pena',None)],'creme',100,.75,r=(.122,.122,.096)); casco(g,o,(X,Y_,Zn),(.138,.136,.108),None,'creme','cobre',(-110,110),(0,76),9,3,.008,.024,1.,W=W)
        for t,e in((-50,1),(50,-1)): a=Q(46,t,.022); N=nn(46,t); risco3(g,a,N,Zn,espiral(.030,1.1,9,90,e),'cobre',.011,.008,W)
        b=Q(18,-35,.030)+Zn*.055; oo=b; n=un(A(s*.15,-1,.10)); R=[]; m=10
        for i in range(m+1):   # lua grande em pe sobre o ombro
            a=rad(95+s*-20-145+290*i/m); k=S(math.pi*i/m)**.75; w=.036*k+.002; Ux=un(np.cross(Z_,n)); d=Ux*-Co(a)+Z_*-S(a); R.append([oo+d*.088,oo+d*(.088-w)+n*(.020*k+.003),oo+d*(.088-2*w),oo+d*(.088-w)-n*(.020*k+.003)])
        V,F=grade(R,1); F=vira_(V,F+[(0,1,2,3),tuple(m*4+j for j in(3,2,1,0))]); g.poe(V,F,'ouro',W,[(1.1,1.,.86,.9)[i%4] for i in range(len(F))])
        a,b=J['upperarm_'+l],J['lowerarm_'+l]
        for t,i_ in((.60,.016),(.76,-.014)): volta(g,a+(b-a)*t,b-a,.016,'creme',.005,.004,10,{'upperarm_'+l:1.},inc=i_)
        bracadeira(g,l,'creme','cobre',('gema',(.34,.86)),.16,.95,.022,1); 
        # coxas rasgadas em tiras, grevas de marfim, sandalia
        a,b=J['thigh_'+l],J['calf_'+l]
        for t,i_ in((.46,.022),(.60,-.018)): volta(g,a+(b-a)*t,(0,0,1),.022,'creme',.005,.004,12,{'thigh_'+l:1.},inc=i_)
        cano(g,l,'canela',.10,.88,.016,'creme','cobre',.022,abre=.014,m=4); a,b=J['calf_'+l],J['foot_'+l]; W={'calf_'+l:1.}
        for t,r_ in((.46,.019),(.60,.019),(.74,.017)): q=g.c.raio(a+(b-a)*t,(0,-1,0),.024,mx=.2)[0]; aro_(g,q,(0,-1,0),Z_,losango(r_*.8,r_*1.5),'cobre',.011,.008,W)
        p=g.c.raio(a+A(0,0,-.005),(0,-1,0),.030)[0]; W={'calf_'+l:.65,'thigh_'+l:.35}; joia3(g,p+A(0,-.010,0),(0,-1,0),.026,.036,'gema','cobre',W)
        for e in(-1,1): risco3(g,p+A(e*.048,.006,.040),(e*.35,-1,0),Z_,[(0*e,-.080),(-.020*e*-1,-.035)]+[(x+.0,z+.02) for x,z in espiral(.030,1.0,8,-60,e)],'cobre',.015,.010,W)
        sandalia(g,l,'cobre','sola2'); unhas(g,l); volta(g,b+A(0,0,.030),(0,0,1),.030,'cobre',.008,.012,10,{'calf_'+l:.5,'foot_'+l:.5}); q=J['foot_'+l]; V,F=fita([(q[0],q[1]-.06,.098),(q[0],q[1]-.105,.078),(q[0],q[1]-.155,.058)],[(0,-.4,1)]*3,[X_]*3,.020,.008); g.poe(V,F,'cobre',{'foot_'+l:1.})
    # pano palha comprido atras, abas de escama nos quadris, faixa verde comprida
    saia(g,zc-.01,lambda a:.90-.10*abs(a-180)/80,'palha',None,.0,.150,(100,260),12,7,.016,coxa=.45,canela=.30,pregas=.008,np_=14)
    for s in(-1,1):
        saia(g,zc-.01,lambda a:.34,'palha',None,.0,.045,(8,50) if s>0 else (-50,-8),5,3,.014)
        for an,la,cp,of,ab in((84,58,.44,.026,.085),(66,46,.31,.040,.075),(54,38,.18,.052,.055)):
            R,W=petala(g,zc,s*an,la,cp,'escama','cobre',of,ab,8,4,.024,.10,.55); P=Pano(R,W)
            for i in range(5): v=.10+.16*i; P.traco(g,[(.12,v),(.50,v+.10),(.86,min(v+.20,.95))],'escama2',.008,.003,.002); P.traco(g,[(.12,1-v),(.50,.90-v),(.86,max(.80-v,.05))],'escama2',.008,.003,.002)
    R,W=tabardo(g,zc-.005,.120,.150,.90,'mato','cobre',.020,off=.058,abre=.060,ponta=.0,m=9); P=Pano(R,W); P.linha(g,.13,.5,[(-.034,.030),(-.012,-.015),(0,.020),(.012,-.015),(.034,.030)],'cobre',.012); P.traco(g,[(u,.5) for u in np.linspace(.20,.42,4)],'cobre',.011,.006); [P.forma(g,u,.5,losango(.014,.040),'cobre',.009) for u in(.28,.38)]; P.traco(g,[(u,.5) for u in np.linspace(.52,.97,5)],'cobre',.018,.006)
    for e in(-1,1): [P.linha(g,u,.5,[(0,-.03),(e*.026,.0),(e*.030,.045)],'cobre',.011) for u in(.62,.74,.87)]
    cinto(g,zc+.036,.016,'cobre',.016,.022); cinto(g,zc+.008,.048,'creme',.014,.026); cinto(g,zc-.022,.018,'cobre',.016,.030); q=noC(g,centro(g,zc+.004),(0,-1,0),.066); pv={'pelvis':1.}; chapa(g,q,(0,-1,0),Z_,[(-.085,.050),(-.030,.045),(0,.060),(.030,.045),(.085,.050),(.050,-.020),(0,-.085),(-.050,-.020)],'creme',.012,pv); aro_(g,q,(0,-1,0),Z_,[(-.085,.050),(-.030,.045),(0,.060),(.030,.045),(.085,.050),(.050,-.020),(0,-.085),(-.050,-.020)],'cobre',.014,.010,pv); joia3(g,q+A(0,-.012,-.002),(0,-1,0),.024,.038,'gema','cobre',pv)
    # diadema e galhada com pontas de ouro
    coroa3(c,'cobre',.020); o=c.m((0,-.118,.205)); m=10; R=[]
    for i in range(m+1): a=rad(90+35+290*i/m); k=S(math.pi*i/m)**.75; w=.017*k+.001; d=A(Co(a),0,S(a)); R.append([o+d*.044,o+d*(.044-w)-Y_*(.012*k+.002),o+d*(.044-2*w),o+d*(.044-w)+Y_*(.012*k+.002)])
    V,F=grade(R,1); g.poe(V,vira_(V,F+[(0,1,2,3),tuple(m*4+j for j in(3,2,1,0))]),'ouro',CABE)
    for s in(-1,1):
        f=lambda *L:[c.m((x*s,y,z)) for x,y,z in L]; chifre(g,f((.055,-.060,.205),(.085,-.045,.262),(.160,-.010,.300),(.235,.015,.350),(.262,.020,.440),(.235,.010,.520)),.024,'chifre','ouro',CABE,[(.30,(s*.1,-.45,1),.110),(.52,(s*.05,-.25,1),.140),(.52,(s*1.,-.1,-.05),.080),(.72,(s*1.,.05,.35),.105)])
        for x,z,L in((.150,.292,.055),(.225,.338,.075)): q=c.m((x*s,-.004,z)); tuboo(g,[q,q-Z_*L],[.0035,.0035],'ouro',CABE,4); joia_(g,q-Z_*(L+.014),.016,'ouro')
    for a_,l_ in((150,.075),(185,.065),(110,.070)): folha(g,c.m((-.088,-.060,.205)),A(Co(rad(a_)),-.3,S(rad(a_))),(-.5,-1,.3),l_,.022,'folhinha',CABE,.1)
    # cajado (a arte nao mostra): mesmo desenho da galhada e da lua dela
    haste(g,-1.13,.60,'chifre',.021,.006,7); amarra(g,-1.02,4,'ouro',.027); amarra(g,.44,5,'ouro',.029,.013); amarra(g,-.14,2,'cobre',.028); galhada_cajado(g,.60); lua3(g,(0,0,.81),.098,'ouro',esp=.026,g0=90,ab=295,larg=.42); cristal(g,(0,0,.815),.030,.060,.075,'gema')
    for s in(-1,1): q=A(s*.150,0,.79); tuboo(g,[q,q-Z_*.060],[.0035,.0035],'ouro',AR,4); joia_(g,q-Z_*.075,.016,'ouro',AR)
    return g,dict(BASE,**PELE,negro=(40,36,42),negro2=(52,42,42),mato=(34,84,48),creme=(232,212,172),cobre=(164,98,54),escama=(122,74,42),escama2=(84,48,30),palha=(232,204,112),pena=(244,238,226),pena2=(214,204,196),ouro=(252,208,64),gema=(255,214,40),chifre=(112,68,40),sola2=(150,92,52)),dict(metal=.8,fita=.45,ouro=.55,cobre=.35),dict(iris=.9,gema=.55)
def coroa3(c,cl,larg=.020):
    T=np.radians(np.linspace(-82,82,13)); P=np.array([c.m((.106*S(t),-.112*Co(t)+.012,.196-.030*abs(S(t))**1.5)) for t in T]); N=np.array([(S(t),-Co(t),.25) for t in T]); V,F=fita(P,N,[Z_]*13,larg*c.k,.008); c.g.poe(V,F,cl,CABE); return P
def galhada_cajado(g,z):
    for s in(-1,1): chifre(g,[(0,0,z-.05),(s*.055,0,z+.04),(s*.135,0,z+.100),(s*.160,0,z+.200),(s*.128,0,z+.310),(s*.100,0,z+.370)],.024,'chifre','ouro',AR,[(.40,(s*1.,-.1,.15),.080),(.62,(s*1.,.1,.45),.085)])
# ------------------------------------------------ 4. Mae do Bosque
def lunb():
    J,zc,z3=medidas(); xs=.30; zt=z3+.095
    g=corpo_g([alt(zc),alt(zt,.17),perna(.155)]+braco(xs)+braco(J['lowerarm_l'][0]+.075),lambda x,y,z,p:'' if (p=='T' and zc-.02<z<zt-.03 and abs(x)<.16) or (p=='B' and abs(x)>.24) or (.30<z<zc and p in 'TP') else 'pele'); maos(g)
    c=rosto(g); cabelo(c,.095,frente_=.040); manga(g,.20)
    tronco(g,zc-.05,zt,'ameixa',.012,.175,lambda c_:'ameixa2' if c_[1]<0 and c_[2]<z3-.05+abs(c_[0])*.4 else 'ameixa'); risca(g,[(.0,z3-.090),(.050,z3-.060),(.120,z3-.050)],'madeira',.014,.016); risca(g,[(.050,z3-.065),(.060,zc+.03)],'madeira',.010,.015)
    # colar: contas, dentes e opala
    K.colar(g,5,44,z3+.155,.070,'osso','contas',.0135,1.25,.022,.060); q=noC(g,A(0,0,z3+.062),(0,-1,0),.050); joia3(g,q,(0,-1,.15),.030,.030,'opala','madeira',{'spine_03':1.},.016)
    for l in 'lr':
        s=1 if l=='l' else -1; o,X,Zn,Q,nn,W=penas_ombro(g,l,[(92,8,.215,.034,('lilas','lilas2'),None),(76,7,.180,.034,('lilas2','lilas'),None),(58,5,.090,.030,'musgo','broto')],'madeira',105,.50,r=(.124,.124,.098)); casco(g,o,(X,Y_,Zn),(.136,.134,.112),None,'madeira','musgo',(-110,110),(0,66),9,3,.008,.024,1.,W=W)
        joia3(g,Q(28,-40,.026),nn(28,-40),.030,.036,'gema','broto',W,.020)
        for t,e in((-85,1),(25,-1)): a=Q(50,t,.024); risco3(g,a,nn(50,t),Zn,espiral(.036,1.15,9,90,e),'broto',.014,.011,W)
        flor(g,Q(48,-10,.026),nn(48,-10),.038,'flor','metal',W); cano(g,l,'ante',.24,.97,.014,'madeira','couro2',.016,abre=.010); volta(g,J['lowerarm_'+l]+(J['hand_'+l]-J['lowerarm_'+l])*.58,X_,.014,'couro2',.006,.018,10,{'lowerarm_'+l:1.})
    # saia longa de linho, tabuas de casca dos lados, faixa verde com volutas
    R,W=saia(g,zc-.01,.985,'linhoE','linhoE',.03,.160,(0,360),24,9,.016,coxa=.55,canela=.45,pregas=.008,np_=12); P=Pano(np.concatenate([R,R[:,:1]],1),{k:np.concatenate([v.reshape(R.shape[:2]),v.reshape(R.shape[:2])[:,:1]],1) for k,v in W.items()}); m=P
    for v0,e in((.045,1),(.955,-1)): P.linha(g,.885,v0,[(-.07*e,-.060),(.0,-.040),(.030*e,.030),(-.005*e,.090)],'dobra',.016); P.linha(g,.90,v0+.030*e,espiral(.032,1.1,9,200,e),'dobra',.016)
    for s in(-1,1):
        R,W=saia(g,zc-.01,.925,'casca2',None,.0,.170,(28,100) if s>0 else (-100,-28),8,6,.028,coxa=.55,canela=.40); P=Pano(R,W); k=0
        for iu in range(6):
            for iv in range(7):
                v=(iv+.5+.25*(iu%2))/7.5; u=.10+.155*iu; p0=P.p(u,v,.006); p1=P.p(min(u+.19,1),v,.008); d=p1-p0; n_=P.nor(u,v); x=un(np.cross(n_,d)); w=.030; L=1.04; Vv=np.array([p0-x*w,p0+x*w,p0+d*L+x*w*.80,p0+d*(L+.10)-x*w*.5])+n_*.004*(iv%2); g.poe(Vv,[(0,1,2,3) if np.cross(Vv[1]-Vv[0],Vv[2]-Vv[0])@n_>0 else (3,2,1,0)],('casca','madeira','casca2')[(iu*2+iv)%3],P.w(min(u+.08,1),v),(1.08,.94,1.,.88)[(iu+iv)%4])
    R,W=petala(g,zc+.004,0,25,.52,'verde','verde2',.052,.085,6,6,.020,.10); P=Pano(R,W); P.linha(g,.52,.5,[(x,z) for x,z in((-.050,.02),(-.045,-.10),(0,-.155),(.045,-.10),(.050,.02))],'verde2',.010)
    for e in(-1,1): P.linha(g,.40,.5+.20*e,espiral(.026,1.1,9,90,e),'verde2',.011); P.linha(g,.68,.5+.16*e,espiral(.026,1.1,9,-90,-e),'verde2',.011); P.linha(g,.54,.5,[(e*.006,-.055),(e*.020,.0),(e*.012,.055)],'verde2',.010)
    # manto de folhas
    R,W=capa(g,'mata',1.29,.215,.56,None,m=9,n=10,z0=z3+.120,off=.050,pregas=.004,abraca=.55,tom=.8); P=Pano(R,W); CL=('mato','folhaC','mato2','mata')
    nl=12
    for i in range(nl):
        u=.035+.925*i/nl; n=int(7+i*.55)
        for j in range(n): v=(j+.5+.0)/n if i%2 else j/(n-1); lad=abs(v-.5)*2; cl=CL[1] if lad>.72 and (i+j)%3 else CL[(i*2+j)%3 if lad>.4 else (0,2,3)[(i+j)%3]]; folha(g,P.p(u,min(max(v,.01),.99),.010),-Z_+A((v-.5)*.9,.10,0),P.nor(u,v)+A((v-.5)*.5,0,0),.165,.044,cl,P.w(min(u+.05,1),v),.02,(.92,1.06,1.)[(i+j)%3])
    for i in range(9):   # avesso: folhas nas beiradas, que aparecem de frente
        for v in((.04,.16,.28,.72,.84,.96) if i>2 else (.05,.18,.82,.95)): u=.20+.085*i; folha(g,P.p(u,v,-.016),-Z_+A((v-.5)*.9,.06,0),-P.nor(u,v),.17,.046,CL[(i+int(v*10))%3],P.w(min(u+.05,1),v),.02,(1.06,1.18)[i%2])
    for s in(-1,1):   # folhas que descem dos ombros pela frente do quadril
        for i in range(5):
            for j in range(3): an=s*(44+18*j+5*(i%2)); d=A(S(rad(an)),-Co(rad(an)),0); z=zc-.01-.062*i; q=g.c.raio(centro(g,max(z,J['pelvis'][2]-.05)),d,.060+.014*i)[0]; q[2]=z; folha(g,q,A(d[0]*.45,d[1]*.25,-1),d,.125,.036,('folhaC','broto','mato')[(i+j)%3],pesos_saia(g,q[None],zc,.9,.5),.04,(1.05,.94)[(i+j)%2])
    # cinto de madeira com disco e gema
    cinto(g,zc+.006,.074,'madeira',.016,.026); cinto(g,zc+.044,.014,'couro2',.018,.028); cinto(g,zc-.032,.014,'couro2',.018,.030); pv={'pelvis':1.}; q=noC(g,centro(g,zc+.012),(0,-1,0),.062)
    for a in range(-60,61,24): folha(g,q+A(.045*S(rad(a)),.012,.045*Co(rad(a))),A(S(rad(a)),0,Co(rad(a))),(0,-1,0),.070,.022,'folhinha',pv,.05)
    for r_,cl,dy in((.074,'couro2',0),(.062,'madeira',-.008),(.040,'couro2',-.014)): chapa(g,q+A(0,dy,0),(0,-1,0),Z_,[(r_*Co(TAU*i/12),r_*S(TAU*i/12)) for i in range(12)],cl,.010,pv)
    joia3(g,q+A(0,-.024,0),(0,-1,0),.022,.032,'gema','broto',pv,.016)
    alforje(g,-46,zc-.105,'couro','couro2',1.55,.060); d=A(S(rad(-46)),-Co(rad(-46)),0); q=g.c.raio(centro(g,zc-.04),d,.090)[0]; x=un(np.cross(Z_,d)); Wb={'pelvis':.8,'thigh_r':.2}; 
    for e,cl,k_ in((.016,'livro',1.),(.0,'papel',.90),(-.016,'livro',1.)): g.poe(*caixa6(q+d*e-x*.014+Z_*.01,x*.040*k_,d*(.004 if cl=='livro' else .012),un(Z_+x*.15)*.060*k_),cl,Wb)
    joia_(g,q+d*.024-x*.014+Z_*.03,.014,'metal',Wb); tuboo(g,[q+x*.046,q+x*.046+Z_*.045,q+x*.046+Z_*.060],[.018,.018,.010],'agua',Wb,6); tuboo(g,[q+x*.046+Z_*.056,q+x*.046+Z_*.080],[.013,.013],'couro',Wb,6)
    for l in 'lr': sandalia(g,l,'couro2'); unhas(g,l); [volta(g,J['foot_'+l]+A(0,0,dz),(0,i_,1),.020,'couro2',.008,.008,10,{'calf_'+l:.5,'foot_'+l:.5}) for dz,i_ in((.02,.2),(.055,-.2))]
    # coroa de galhos com gema rosa e louro
    coroa3(c,'couro2',.018); o=c.m((0,-.114,.208)); gema3(g,o,(0,-1,.2),.020,.032,'gema','couro2',CABE,.014)
    for s in(-1,1):
        f=lambda *L:[c.m((x*s,y,z)) for x,y,z in L]; chifre(g,f((.018,-.112,.206),(.040,-.110,.240),(.058,-.100,.290),(.046,-.096,.335)),.013,'couro2','madeira',CABE,[(.45,(s*1.,0,.7),.055)])
        for i,t in enumerate((28,44,60,76)): t=rad(t); q=c.m((.112*S(t)*s,-.118*Co(t)+.010,.200-.026*S(t))); n=A(S(t)*s,-Co(t),.3); [folha(g,q,A(s*.8*Co(t),S(t)*.8,e),n,.072,.021,'folhinha' if e>0 else 'broto',CABE,.10) for e in(.9,-.35)]
    # cajado: bordao em gancho, lua verde com gemas rosa, fitas e o cervo branco
    haste(g,-1.13,.50,'pau',.023,.007,9); Q=ramo(g,[(0,0,.46),(-.012,0,.56),(-.050,0,.68),(-.040,0,.80),(.040,0,.865),(.125,0,.835),(.150,0,.760),(.115,0,.715),(.082,0,.735)],.026,.012,'pau',6,3,meio=.026); lua3(g,(.020,0,.800),.185,'jade',esp=.026,g0=-45,ab=215,larg=.34,n=14)
    for a in(75,115,160,200): d=A(Co(rad(a+20)),0,S(rad(a+20))); chapa2(g,A(.020,0,.800)+d*.155,losango(.019,.028),'gema',.034)
    for a in(50,97,140,182): d=A(Co(rad(a+18)),0,S(rad(a+18))); chapa2(g,A(.020,0,.800)+d*.155,[(.016*Co(TAU*i/6),.016*S(TAU*i/6)) for i in range(6)],'verde2',.030)
    for z,i_ in((.60,1),(.64,-1),(.50,1)): tuboo(g,[(-.02-.25*(z-.5),0,z-.014),(-.02-.25*(z-.5),0,z+.014)],[.031,.031],'verde',AR,7)
    for dx,L,y in((-.055,.34,-.018),(-.030,.27,.018)): P=curva(np.array([(-.03,y,.60),(-.03+dx*1.3,y*1.5,.52),(-.03+dx*.7,y*2.,.60-L*.62),(-.03+dx*1.5,y*2.,.60-L)]),3)[0]; V,F=fita(P,[(0,-1,0)]*len(P),np.cross((0,-1,0),np.gradient(P,axis=0)),.040,.004); g.poe(V,F,'verde',AR,[1.08 if (i//3)%2 else .9 for i in range(len(F))])
    cervo3(g,A(-.155,0,.52),.82); tuboo(g,[(-.150,0,.69),(-.155,0,.615)],[.003,.003],'osso',AR,4)
    return g,dict(BASE,**PELE,ameixa=(96,40,70),ameixa2=(122,54,86),madeira=(142,90,52),musgo=(96,118,40),broto=(150,178,56),lilas=(178,96,196),lilas2=(138,70,164),flor=(232,112,206),gema=(250,70,200),opala=(196,232,248),contas=(40,160,130),linho=(226,208,180),linhoE=(192,152,88),dobra=(232,200,132),casca=(130,78,46),casca2=(104,58,38),verde=(18,106,78),verde2=(72,176,96),mata=(14,70,58),mato=(44,120,56),mato2=(24,90,62),folhaC=(112,172,60),jade=(28,122,80),ouro=(222,176,72),livro=(140,60,150),agua=(70,190,220),pau=(160,108,58)),dict(metal=.8,fita=.45,jade=.25),dict(iris=.9,gema=.55,opala=.15)
def cervo3(g,o,k=1.,cl='osso',W=AR):
    """cervinho branco empinado, pendurado"""
    q=lambda x,z,y=0.:o+A(x,y,z)*k; tuboo(g,[q(.050,-.040),q(.030,-.022),q(-.015,.014),q(-.040,.036)],[.014*k,.026*k,.024*k,.014*k],cl,W,6); tuboo(g,[q(-.034,.030),q(-.046,.060),q(-.050,.078)],[.015*k,.010*k,.008*k],cl,W,5); tuboo(g,[q(-.044,.080),q(-.060,.082),q(-.080,.070)],[.007*k,.012*k,.005*k],cl,W,5)
    for y in(-.010,.010):
        tuboo(g,[q(.044,-.040,y),q(.060,-.070,y),q(.044,-.092,y),q(.056,-.120,y)],[.012*k,.008*k,.006*k,.006*k],cl,W,4); tuboo(g,[q(-.034,.012,y),q(-.070,.010,y),q(-.072,-.018,y)],[.009*k,.006*k,.005*k],cl,W,4); tuboo(g,[q(-.048,.088,y),q(-.036,.115,y*2),q(-.050,.145,y*2.4)],[.005*k,.004*k,.002*k],cl,W,4); tuboo(g,[q(-.040,.108,y*1.8),q(-.062,.128,y*2.4)],[.004*k,.002*k],cl,W,4)
# ------------------------------------------------ 5. Guardia Estelar
def constela(P,g,u,v,e=1,cl='metal',k=1.):
    L=[(-.050*k,.10*k),(.012*k,.065*k),(-.022*k,.010*k),(.038*k,-.030*k),(.010*k,-.090*k)]; P.linha(g,u,v,[(x*e,z) for x,z in L],cl,.0065,0,.003)
    for i,(x,z) in enumerate(L): P.forma(g,*P.em(u,v,x*e,z),K.estrela(.020 if i%2 else .014,.006),'ouro',.007)
def lune():
    J,zc,z3=medidas(); zb=.60; zt=J['neck_01'][2]-.005; g=corpo_g([alt(zc),alt(zt,.16),perna(zb)],lambda x,y,z,p:'' if p=='T' and z>zc-.02 and abs(x)<.15 else 'noite' if p!='A' or abs(x)<J['hand_l'][0]-.02 else 'pele'); maos(g)
    c=rosto(g); cabelo(c,.050,frente_=.030); enfeite_lua(c)
    tronco(g,zc-.05,zt,'azul2',.012,.19,lambda c_:'azul' if c_[1]<-.04 and z3-.055<c_[2]<z3+.07 and abs(c_[0])<.14 else 'azul2'); gola(g,'azul2','metal',.082,26)
    for L,w in((((.0,z3+.115),(.050,z3+.085),(.100,z3+.075),(.140,z3+.040)),.014),(((.0,z3-.085),(.040,z3-.050),(.090,z3-.055),(.140,z3-.030)),.014),(((.010,z3-.075),(.030,zc+.10),(.014,zc+.03)),.011),(((.060,z3-.060),(.080,zc+.10),(.055,zc+.03)),.011),(((.115,z3-.055),(.124,zc+.09),(.110,zc+.03)),.011),(((.028,z3+.02),(.060,z3+.010),(.085,z3+.045)),.010)): risca(g,L,'metal',w,.017)
    q=noC(g,A(0,0,z3+.052),(0,-1,0),.040); W={'spine_03':1.}; chapa(g,q,(0,-1,.12),Z_,losango(.050,.074),'metal',.012,W); chapa(g,q+A(0,-.012,0),(0,-1,.12),Z_,K.estrela(.066,.020,4,0,1.15),'gema',.018,W)
    for l in 'lr':
        s=1 if l=='l' else -1; o,X,Zn,Q,nn,W=penas_ombro(g,l,[(94,8,.200,.032,('pena','pena2'),None),(80,7,.160,.032,'pena',None)],'noite',105,.60,r=(.120,.122,.094))
        for r_,ph,lb in(((.150,.142,.104),84,.020),((.128,.126,.116),64,.020)): casco(g,o+X*(.006 if ph>70 else -.012),(X,Y_,Zn),r_,None,'azul','metal',(-108,108),(0,ph),9,3,.008,lb,1.,.18,W=W)
        espinho(g,Q(30,0,.026)-X*.02,Q(30,0,.026)+Zn*.110+X*.070,.022,'metal',W,4,Q(30,0,.026)+Zn*.020+X*.075); gema3(g,Q(44,-70,.040),nn(44,-70),.016,.026,'gema','metal',W)
        bracadeira(g,l,'azul','metal',None,.22,.97,.018,1); a,b=J['upperarm_'+l],J['lowerarm_'+l]; volta(g,a+(b-a)*.82,b-a,.016,'metal',.006,.008,10,{'upperarm_'+l:1.},inc=.012)
    petala(g,zc,180,34,.92,'azul2','metal',.026,.180,8,7,.022,.20,.45,.30)
    for s in(-1,1):
        for i,(an,la,cp,cl,of,ab) in enumerate(((136,32,.86,'azul',.030,.185),(100,32,.78,'azul2',.034,.175),(64,28,.66,'azul',.038,.150),(118,34,.50,'azul2',.046,.135),(76,32,.43,'azul',.050,.118),(94,34,.24,'azul2',.058,.082))):
            R,W=petala(g,zc+.004,s*an,la,cp,cl,'metal',of,ab,6,5,.020,.17 if cp>.3 else .09,.55,.25 if cp>.6 else 0.)
            if cp>.4: P=Pano(R,W); constela(P,g,.62,.5,s if i%2 else -s,k=.95)
        petala(g,zc+.002,s*25,15,.26,'azul2','metal',.054,.075,4,3,.014,.08)
    R,W=petala(g,zc+.004,0,19,.60,'azul','metal',.060,.095,6,6,.024,.10); P=Pano(R,W); constela(P,g,.62,.5,1,k=1.05)
    cinto(g,zc+.042,.018,'metal',.016,.032); cinto(g,zc+.014,.044,'azul2',.016,.050); cinto(g,zc-.016,.020,'metal',.016,.064); pv={'pelvis':1.}; q=noC(g,centro(g,zc+.010),(0,-1,0),.096); chapa(g,q+A(0,.006,-.055),(0,-1,0),Z_,[(-.050,.045),(.050,.045),(.030,-.030),(0,-.100),(-.030,-.030)],'metal',.014,{'pelvis':.8,'tab1':.2}); chapa(g,q+A(0,-.004,-.055),(0,-1,0),Z_,[(-.032,.030),(.032,.030),(.018,-.022),(0,-.070),(-.018,-.022)],'azul2',.014,{'pelvis':.8,'tab1':.2}); chapa_lua(g,q+A(0,-.010,.004),(0,-1,0),Z_,.060,'ouro',pv,.020,0)
    for s in(-1,1):
        for i in range(5): an=s*(20+13*i); d=A(S(rad(an)),-Co(rad(an)),0); q=g.c.raio(centro(g,zc+.006),d,.072)[0]; t_=A(Co(rad(an))*s,S(rad(an))*s*1.,0); [folha(g,q,t_*.9+Z_*e,d,.062,.018,'metal',pesa(g,q),.10) for e in(.55,-.55)]
    for l in 'lr':
        s=1 if l=='l' else -1; a,b,t=bota_salto(g,l,zb,'azul2',bico='metal',lam=LAM); cano(g,l,'canela',.16,.62,.018,'azul','metal',.016,abre=.006); cano(g,l,'canela',.74,.90,.022,'azul','metal',.016,abre=.010,m=2); [volta(g,J['thigh_'+l]+(J['calf_'+l]-J['thigh_'+l])*t_,(0,0,1),.014,'metal',.006,.006,12,{'thigh_'+l:1.},inc=.030*s_) for t_,s_ in((.52,1),(.66,-1))]
        p=joelho(g,l,'azul','metal',None,.070,.120,off=.030); W={'calf_'+l:.65,'thigh_'+l:.35}; chapa(g,p+A(0,-.026,.008),(0,-1,0),Z_,losango(.044,.060),'metal',.010,W); chapa(g,p+A(0,-.034,.008),(0,-1,0),Z_,K.estrela(.050,.014,4,0,1.15),'gema',.016,W)
        q=J['foot_'+l]; g.poe(*fita([(q[0]+s*.003,q[1]-.10,.128),(q[0]+s*.006,q[1]-.16,.112),(q[0]+s*.010,q[1]-.235,.076)],[(0,-.5,1)]*3,[X_]*3,.022,.010),'metal',{'foot_'+l:.5,'ball_'+l:.5})
    # cajado: madeira da noite, trepadeira de ouro, lua aberta com estrela azul
    haste(g,-1.13,.58,'noiteP',.022,.008,11); vinha(g,-1.02,.56,5.,'metal',.010,.028,1.2,(.14,.33,.56,.74),'metal',.100,.028); lua3(g,(0,0,.775),.150,'ouro',esp=.028,g0=25,ab=285,larg=.36,n=14); chapa2(g,(.022,0,.785),K.estrela(.105,.028,4,0,1.12),'gema',.030)
    ramo(g,[(0,0,.54),(-.060,0,.60),(-.150,0,.66),(-.185,0,.76),(-.165,0,.86)],.022,.006,'noiteP'); ramo(g,[(0,0,.54),(.045,0,.585),(.120,0,.625),(.170,0,.70)],.018,.005,'noiteP'); ramo(g,[(-.10,0,.625),(-.17,0,.62),(-.215,0,.645)],.012,.004,'noiteP')
    for o,d in(((-.165,0,.85),(-.3,0,1)),((-.18,0,.76),(-1,0,.35)),((-.215,0,.645),(-1,0,-.1)),((-.13,0,.64),(-.5,0,-1)),((.165,0,.69),(.6,0,1)),((.11,0,.62),(.9,0,-.25))): folha(g,o,d,(0,-1,0),.105,.030,'metal',AR,.05)
    return g,dict(BASE,**PELE,noite=(50,38,74),noiteP=(66,54,96),azul=(44,54,158),azul2=(34,34,104),pena=(240,238,246),pena2=(206,202,222),gema=(70,180,255),**{'ouro':(250,196,82)}),dict(metal=.8,fita=.45,lua=.5,ouro=.7,azul=.25,azul2=.2),dict(iris=.9,gema=.65)
# ------------------------------------------------ 6. Folha da Lua Antiga
def lua_frente(g,o,r,W,cl='lua',larg=.42,g0=90,ab=290,m=10):
    """crescente macico de frente"""
    R=[]
    for i in range(m+1): a=rad(g0+180-ab/2+ab*i/m); k=S(math.pi*i/m)**.75; w=larg*r*k+.02*r; e=.30*r*k+.003; d=A(Co(a),0,S(a)); R.append([o+d*r,o+d*(r-w*.5)-Y_*e,o+d*(r-w),o+d*(r-w*.5)+Y_*e])
    V,F=grade(R,1); g.poe(V,vira_(V,F+[(0,1,2,3),tuple(m*4+j for j in(3,2,1,0))]),cl,W)
def rabo3(c,off=.05):
    """tudo puxado para um rabo alto preso numa lua de prata, com ondas ate a cintura"""
    c.calota('cabelo',lambda C:(C[:,2]>.158+.30*np.maximum(0,-C[:,1]-.03)-.30*np.maximum(0,np.abs(C[:,0])-.030))|((C[:,1]>.030)&(C[:,2]>.045))|((C[:,1]>-.028)&(C[:,2]>.112)),.006,.82); g=c.g
    for s in(-1,1):
        f=lambda P,w,e,cl,n=8,pf=(.50,1.,1.05,1.,.80,.5):c.fio([(x*s,y,z) for x,y,z in P],w,e,cl,n=n,perfil=pf,topo=1.2)
        f([(.002,-.086,.204),(.018,-.050,.250),(.014,.020,.272),(.004,.080,.256)],.026,.018,'mecha'); f([(.030,-.090,.196),(.056,-.050,.232),(.050,.020,.258),(.014,.085,.252)],.030,.018,'cabelo'); f([(.066,-.070,.166),(.088,-.030,.196),(.076,.030,.226),(.020,.088,.246)],.030,.018,'mecha'); f([(.086,-.034,.122),(.100,.020,.160),(.078,.066,.196),(.020,.094,.238)],.030,.018,'cabelo'); f([(.082,.040,.070),(.082,.080,.120),(.050,.100,.180),(.014,.100,.235)],.030,.016,'mecha'); f([(.034,.100,.040),(.040,.116,.110),(.024,.112,.190),(.006,.104,.235)],.032,.016,'cabelo'); f([(.006,-.084,.206),(.046,-.104,.190),(.078,-.080,.146),(.096,-.060,.095),(.100,-.066,.030)],.020,.016,'cabelo',9,(.4,.9,1.,1.,.8))
    W={'head':.85,'cab1':.15}; tuboo(g,[c.m((0,.064,.232)),c.m((0,.086,.262)),c.m((0,.104,.286))],[.040*c.k,.044*c.k,.036*c.k],'lua',W,8); o=c.m((.0,.030,.292)); 
    lua_frente(g,c.m((0,.026,.306)),.070,W)
    L=[(0,.050,0,.29,.058,1,0),(-1,.045,.062,.27,.056,0,1),(1,.045,.062,.27,.056,0,1),(-1,.020,.118,.20,.050,1,0),(1,.020,.118,.20,.050,1,0),(-1,.010,.045,.17,.056,0,1),(1,.010,.045,.17,.056,0,1),(-1,.000,.140,.13,.036,0,1),(1,.000,.140,.13,.036,0,1)]
    for i,(s,alto_,x,y,w,m,fa) in enumerate(L):
        o=.026*(1 if fa else -1); fx=lambda a:s*(x+a) if s else a*.7; cu=.80 if x>.13 else 1.
        P=[(s*.012,.092,.270),(s*(x*.55+.008),.125,.325+alto_*.5),(fx(0),y*.55+.05,.318),(fx(o),y*.62+.050,.215),(fx(-o*.7),y*.60+.050,.090),(fx(o*1.2),y*.58+.050,-.050),(fx(-o),y*.55+.055,-.190),(fx(o*1.2),y*.52+.065,-.320*cu),(fx(-o*.8),y*.50+.080,-.430*cu),(fx(o*1.3),y*.50+.110,-.500*cu)]
        P=_tras(c,P,off+.03+.02*(y-.18)*5); c.fio(P,w,.032,('cabelo','mecha')[m],n=17,fora=(s*.8,.75,.25),perfil=(.50,1.,1.1,1.05,.98,.80,.30),W=K._rabo(P,(0,.10,.24)),topo=1.25)
def lunh():
    J,zc,z3=medidas(); zb=.60; zt=J['neck_01'][2]-.005; g=corpo_g([alt(zc),perna(zb),alt(zt,.16)]+braco(.30)+braco(J['lowerarm_l'][0]+.075),lambda x,y,z,p:'' if (p=='T' and z>zc-.02) or p=='B' else 'malva' if p in 'TP' else 'pele'); maos(g)
    c=rosto(g); rabo3(c); trancas_(c,.030,'lua'); manga(g,.19)
    tronco(g,zc-.05,zt,'roxo',.012,.19,lambda c_:'roxo2' if c_[1]<-.03 and (abs(c_[0])>.075 and c_[2]<z3-.06) else 'roxoC' if c_[1]<-.04 and z3-.055<c_[2]<z3+.07 and abs(c_[0])<.14 else 'roxo'); gola(g,'roxo','prata',.074,24); q=noC(g,A(0,0,z3+.122),(0,-1,0),.040); gema3(g,q,(0,-1,.1),.016,.026,'gema','prata',{'spine_03':.8,'neck_01':.2})
    for L,w in((((.0,zc+.05),(.016,z3-.08),(.060,z3-.030),(.120,z3+.010)),.013),(((.0,z3-.06),(.022,z3+.000),(.060,z3+.050),(.110,z3+.070)),.012),(((.010,zc+.09),(.050,z3-.095),(.100,z3-.070),(.140,z3-.050)),.011),(((.012,zc+.05),(.050,zc+.09),(.085,z3-.10)),.010),(((.0,z3+.02),(.014,z3+.060),(.006,z3+.095)),.011)): risca(g,L,'prata',w,.017)
    for l in 'lr':
        s=1 if l=='l' else -1; o,X,Zn,Q,nn,W=penas_ombro(g,l,[(92,8,.200,.036,('roxo2','roxo'),None),(74,7,.170,.036,('roxo','roxo2'),None),(56,6,.120,.036,'roxo2',None)],'roxo2',105,.70,r=(.122,.122,.096)); casco(g,o,(X,Y_,Zn),(.136,.134,.112),None,'roxoC','prata',(-108,108),(0,66),9,3,.008,.024,1.,.15,W=W)
        for t in(-62,10): b=Q(46,t,.024); espinho(g,b-Zn*.01,b+X*.050*Co(rad(t))+Y_*.06*S(rad(t))+Zn*.100,.019,'prata',W,4,b+X*.075*Co(rad(t))+Y_*.09*S(rad(t))+Zn*.010); risco3(g,Q(48,t-22,.020),nn(48,t-22),Zn,espiral(.030,1.1,9,90,s),'prata',.012,.010,W)
        gema3(g,Q(42,-34,.024),nn(42,-34),.019,.030,'gema','prata',W); bracadeira(g,l,'roxoC','prata',None,.24,.97,.016,1)
    petala(g,zc,180,34,.92,'roxo2','prata',.026,.175,8,7,.020,.20,.45,.30,'prata')
    for s in(-1,1):
        for i,(an,la,cp,cl,of,ab) in enumerate(((138,30,.88,'roxo2',.030,.185),(106,30,.80,'roxo',.033,.180),(72,28,.72,'roxoC',.037,.160),(42,20,.56,'roxo',.041,.120),(122,32,.54,'roxo',.046,.140),(88,30,.48,'roxoC',.050,.130),(56,26,.38,'roxo',.053,.100),(100,34,.26,'roxoC',.060,.085))): petala(g,zc+.004,s*an,la,cp,cl,'prata',of,ab,6,5,.018,.17 if cp>.3 else .09,.55,.25 if cp>.6 else 0.,'prata' if cp>.45 else None)
    petala(g,zc+.004,0,22,.42,'roxoC','prata',.062,.090,6,5,.022,.13,.5,0.,'prata')
    for s in(-1,1): petala(g,zc+.004,s*24,15,.27,'roxo','prata',.066,.075,4,3,.014,.09)
    cinto(g,zc+.032,.036,'couro2',.016,.036); cinto(g,zc-.006,.034,'couro',.016,.066,inc=.020); pv={'pelvis':1.}; q=noC(g,centro(g,zc+.012),(0,-1,0),.096); chapa_lua(g,q,(0,-1,0),Z_,.062,'lua',pv,.022,0)
    q,d,x,W=K.bolsa_xama(g,-44,zc-.105,1,'couro',1.2,'fita'); [folha(g,q+Z_*.06+x*e*.022,x*e*.6+Z_,d,.085,.022,'erva',W,.1) for e in(-1.5,0,1.5)]; [tuboo(g,[q+Z_*.06+x*e*.020+d*.018,q+Z_*.10+x*e*.030+d*.022,q+Z_*.135+x*e*.034+d*.022],[.008,.013,.004],'lilas',W,5) for e in(-1,.3,1.3)]; chapa_lua(g,q+d*.066-Z_*.030,d,Z_,.026,'lua',W,.010,0)
    d=A(S(rad(-18)),-Co(rad(-18)),0); q=g.c.raio(centro(g,zc-.03),d,.112)[0]; W={'pelvis':.5,'tab1':.3,'thigh_r':.2}; tuboo(g,[q+Z_*.02,q-Z_*.075],[.007,.007],'fita',W,5); gema3(g,q-Z_*.115,d,.020,.036,'gema','prata',W)
    for l in 'lr':
        s=1 if l=='l' else -1; a,b,t=bota_salto(g,l,zb,'roxo2',lam=LAM,cll2='prata'); cano(g,l,'canela',.10,.66,.018,'roxoC','prata',.018,abre=.012); cano(g,l,'canela',.74,.91,.022,'roxo','prata',.016,abre=.008,m=2); joelheira(g,l,'roxoC','prata','gema',.064,.105,1)
        for e in(-1,1): P=[g.c.raio(a+(b-a)*t_,(e*x_,-1,0),.026,mx=.2)[0] for t_,x_ in((.22,.55),(.38,.15),(.54,.45))]; P=curva(np.array(P),2)[0]; N=g.c.normal(P); V,F=fita(P,N,np.cross(N,np.gradient(P,axis=0)),.011,.006); g.poe(V,F,'prata',{'calf_'+l:1.})
        q=J['foot_'+l]; folha(g,(q[0]+s*.008,q[1]-.235,.075),(0,1,.38),(0,-.4,1),.110,.030,'prata',{'foot_'+l:.5,'ball_'+l:.5},-.02)
    # cajado: madeira escura, trepadeira e galhos de prata em roda, folha de luz
    haste(g,-1.08,.58,'pauE',.022,.008,13); haste(g,-.95,.50,'pauE2',.012,.016,17,n=18); vinha(g,-1.02,.55,4.,'prata',.009,.029,2.2,(.30,.70),'folhaP',.100,.028); g.poe(*K_losango(-1.08,.036,.075),'prata',AR); gema3(g,(0,-.020,-1.045),(0,-1,0),.016,.030,'gema','prata',AR); gema3(g,(0,.020,-1.045),(0,1,0),.016,.030,'gema','prata',AR)
    for s in(-1,1):
        gema3(g,(0,s*.026,.52),(0,s,0),.020,.040,'gema','prata',AR); Q=ramo(g,[(-s*.014,0,.50),(s*.020,0,.585),(s*.095,0,.650),(s*.150,0,.740),(s*.140,0,.850),(s*.085,0,.925),(s*.050,0,.950)],.022,.005,'prata',5,3)
        for i,d in((5,(s*1.,0,-.45)),(8,(s*1.,0,.25)),(10,(s*1.,0,.6)),(12,(s*.8,0,1.)),(14,(s*.5,0,1.)),(16,(s*.1,0,1.))): folha(g,Q[i],d,(0,-1,.0),.120,.028,'folhaP',AR,.03)
        folha(g,(0,s*.006,.665),(0,0,1),(0,s,0),.190,.062,'gema',AR,.02); [folha(g,(0,s*.004,.690),(e*.55,0,1),(0,s,0),.120,.036,'gema2',AR,.02) for e in(-1,1)]
    return g,dict(BASE,**PELE,roxo=(98,58,124),roxo2=(70,42,94),roxoC=(130,78,152),malva=(64,46,80),linho=(228,210,190),prata=(214,206,224),folhaP=(222,222,232),gema=(50,232,196),gema2=(30,188,164),erva=(96,164,64),lilas=(160,112,220),pauE=(92,60,50),pauE2=(70,44,40)),dict(metal=.8,fita=.45,lua=.5,prata=.55,folhaP=.35),dict(iris=.9,gema=.6,gema2=.4)
def K_losango(z,r,h):
    V,F=tubo([(0,0,z-h*.65),(0,0,z),(0,0,z+h),(0,0,z+h*1.25)],[.002,r,r*.9,.018],4); return V,vira_(V,F)
SKINS={k:v for k,v in list(globals().items()) if k in('lun0','lun','lunl','lunb','lune','lunh') and callable(v)}
