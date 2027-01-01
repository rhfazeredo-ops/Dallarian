"""Dallarian, paladino humano loiro, martelo de duas maos. python3 dallarian.py nao faz nada: use heroi.py dallarian [skins]"""
from roupa import *
RACA=dict(HOMEM,m=1.34,om=.072,qd=.034,cab=1.17,mao=1.30,pe=1.20,tor=1.03,bra=1.,cin=1.04,pes=1.12)
PELE=dict(pele=(236,178,136),pele2=(206,140,104),labio=(204,132,108),iris=(60,130,226),cabelo=(246,196,72),barba=(178,122,54),sobra=(150,100,44),cilio=(70,44,30))
ZC=1.065                       # altura da cintura
import roupa as _r
_ps=_r.pesos_saia
def _pesos_saia(g,V,z0,comp,coxa=.55,mole=('saiaF','saiaT','saiaE','saiaD'),canela=.0):
    """saia comprida anda com a perna tambem atras (a comum solta demais o pano de tras e o pe fura)"""
    if comp<.56: return _ps(g,V,z0,comp,coxa,mole,canela)
    W=_ps(g,V,z0,comp,.88,mole,0.); V=np.asarray(V); a=np.arctan2(V[:,0],-V[:,1]); tr=np.clip(-np.cos(a),0,1); u=np.clip((z0-V[:,2])/comp,0,1); q=W['thigh_l']+W['thigh_r']; al=(1-W['pelvis'])*.88; f=np.where(q>1e-6,al/np.maximum(q,1e-6),1); f=1+(f-1)*.85
    for l in 'lr': W['thigh_'+l]=W['thigh_'+l]*f
    m=sum(W[b] for b in mole); alvo=np.maximum(1-W['pelvis']-W['thigh_l']-W['thigh_r'],0)
    for b in mole: W[b]=W[b]*alvo/np.maximum(m,1e-6)
    k=(.45+.25*tr)*np.clip((u-.5)/.5,0,1)
    for l in 'lr': W['calf_'+l]=W['thigh_'+l]*k; W['thigh_'+l]=W['thigh_'+l]*(1-k)
    return W
_r.pesos_saia=_pesos_saia
# ================= rosto e cabelo (iguais em todas as skins)
def rosto(g,brilho=0):
    c=Cara(g,'humano',0,larg=1.03,queixo=1.14)
    def barba(q):   # cavanhaque e sombra rente no maxilar
        x,y,z=q; a=abs(x)
        if z<.030 and a<.030 and y<-.060: return 'barba'
        if y<-.082 and .0535<z<.060 and a<.026: return 'barba'
        if y<-.078 and .020<z<.050 and .024<a<.033: return 'barba'
    c.pele(pint=barba); c.olhos(giro=.03,brilho=brilho,alto=.0112,larg=.0190); c.sobrancelha('sobra',grossa=1.55,z=.1165,sobe=.0145,x0=.010); c.orelhas()
    for x,z0,z1,w in((0,.026,-.026,.017),(-.015,.026,-.014,.012),(.015,.026,-.014,.012)): y=c.sup(x,.020)[1]; c.fio([(x,y+.006,z0),(x,y-.007,(z0+z1)/2+.002),(x*.6,y+.004,z1)],w,.013,'barba',fora=(0,-1,0),n=5,perfil=(.7,1.,1.,.85,.5,.25))
    return c
def _sol(o):
    def f(u): a=sm(np.clip((u-.30)/.45,0,1)); b=sm(np.clip((u-.62)/.38,0,1)); return {'head':1-a,'cab2':a*(1-b),'cab3':a*b}
    return f
def cabelo(g,c,modo='solto',seed=4):
    """ondulado ate os ombros, puxado para tras, risca de lado, testa livre. modo: solto | capuz (so a moldura do rosto) | elmo (so atras) | coque"""
    T=(1.02,.90,1.08,.96)
    if modo!='elmo': c.calota('cabelo',lambda C:(C[:,2]>.178+.25*np.maximum(0,-C[:,1]-.04))&(C[:,1]<.02)|((C[:,1]>.020)&(C[:,2]>.055)),.010,.80)
    R=.020
    F=lambda P,w,e,**k:c.fio(P,w,e,'cabelo',**k)
    PF=(.50,1.,1.10,1.,1.10,.95,.20)
    def solta(k): return lambda u:{'head':1-k*sm(np.clip((u-.45)/.5,0,1)),'cab2':k*sm(np.clip((u-.45)/.5,0,1))}
    if modo=='capuz':   # franja para os lados e mechas ate o queixo
        for s,z_ in((-1,0.),(1,-.022)): F([(R,-.050,.226),(R+s*.030,-.106,.240),(s*.078,-.102,.204),(s*.102,-.074,.142),(s*.100,-.058,.080),(s*.118,-.066,.030),(s*.100,-.082,-.012+z_)],.030,.020,n=12,tom=1.04,perfil=PF); F([(R,-.020,.236),(R+s*.034,-.070,.256),(s*.092,-.064,.212),(s*.116,-.040,.130),(s*.114,-.034,.050),(s*.130,-.050,.000),(s*.112,-.070,-.050-z_)],.030,.018,n=11,tom=.90,perfil=PF)
        F([(R-.004,-.060,.230),(R-.030,-.120,.246),(-.056,-.124,.208),(-.078,-.108,.172)],.018,.013,n=7,tom=1.12,perfil=(.5,1.,1.,.8,.5,.12))
    if modo in('solto','coque'):
        for s in(-1,1):
            x0=R+s*.002
            L=[([(x0,-.064,.222),(x0+s*.030,-.106,.240),(s*.086,-.082,.222),(s*.110,-.030,.168),(s*.108,.018,.108),(s*.126,.030,.040),(s*.118,.014,-.026),(s*.158,-.002,-.066)],.030,.024,1.06,.3),
               ([(x0,-.036,.236),(x0+s*.040,-.070,.258),(s*.098,-.044,.228),(s*.122,.010,.160),(s*.118,.046,.090),(s*.144,.056,.018),(s*.128,.044,-.050),(s*.172,.034,-.108)],.036,.026,.92,.5),
               ([(x0,.000,.244),(x0+s*.040,-.026,.262),(s*.098,.000,.236),(s*.118,.048,.156),(s*.112,.084,.080),(s*.138,.092,.004),(s*.116,.084,-.066),(s*.156,.088,-.136)],.038,.026,1.04,.6)]
            if modo=='coque': L=[([(x0,-.064,.222),(x0+s*.030,-.104,.244),(s*.088,-.074,.216),(s*.100,.000,.196),(s*.050,.085,.206)],.032,.022,1.06,0),([(x0,-.030,.238),(x0+s*.036,-.060,.264),(s*.084,-.010,.240),(s*.050,.080,.222)],.034,.022,.95,0)]+L[2:]+[([(s*.096,.000,.150),(s*.112,.030,.090),(s*.124,.036,.020),(s*.116,.020,-.040),(s*.150,.014,-.090)],.030,.022,.9,.4)]
            for p,w,e,t,k in L: F(p,w,e,n=13 if len(p)>6 else 9,tom=t,perfil=PF if len(p)>5 else (.6,1.,1.,.9,.7),W=solta(k) if k else None)
        if modo=='solto': F([(R-.004,-.066,.226),(R-.030,-.120,.250),(-.060,-.126,.214),(-.088,-.104,.176),(-.100,-.078,.150)],.019,.014,n=8,tom=1.12,perfil=(.5,1.,1.,.8,.5,.12))
        rg=np.random.default_rng(seed)
        for k,(n_,y0,z0,w) in enumerate(((4,.075,.243,.042),(5,.040,.240,.038))):
            for i in range(n_):
                a=(i-(n_-1)/2)/((n_-1)/2); x=a*(.060 if k==0 else .080); q=.012*(1-k); b=(-1)**i*.014; zf=-.150-.03*rg.random()+(.045*k)
                F([(R+(x-R)*.35,y0-.05-.02*abs(a),z0+.010+.006*k),(R+(x-R)*.6,y0-.005,z0+.012),(x*.95,.116-.030*abs(a)-q,.208),(x*1.25,.134-.040*abs(a)-q,.110),(x*1.22+b,.118-.030*abs(a)-q,.030),(x*1.50-b,.144-.030*abs(a)-q,-.050),(x*1.40+b,.124-.026*abs(a)-q,-.105),(x*1.65,.160-.03*abs(a)-q,zf)],w,.022,n=12,tom=T[(i+k)%4]*(.92 if k==0 else 1.),perfil=PF,W=_sol(0))
    if modo=='coque':
        V,Fa=tubo([(0,.080,.205),(0,.125,.222)],[.024,.022],7); c.poe(V,vira_(V,Fa),'fita')
        for i in range(7): a=TAU*i/7; c.fio([(.010*Co(a),.118,.222+.010*S(a)),(.040*Co(a),.136,.230+.040*S(a)),(.034*Co(a),.176,.232+.034*S(a)),(.004*Co(a),.194,.232+.004*S(a))],.022,.015,'cabelo',fora=(Co(a),0,S(a)),n=6,tom=T[i%4],perfil=(.6,1.,1.,.8,.5,.3))
    if modo=='elmo':
        c.calota('cabelo',lambda C:(C[:,1]>.005)&(C[:,2]>.030),.006,.80)
        for i in range(7):
            a=(i-3)/3; b=(-1)**i*.014; F([(a*.074,.082-.02*abs(a),.165),(a*.098,.118-.035*abs(a),.110),(a*.104,.130-.03*abs(a),.050),(a*.110+b,.150-.02*abs(a),-.010),(a*.130-b,.165-.02*abs(a),-.065),(a*.160,.205-.03*abs(a),-.125+.03*(i%2))],.034,.022,n=10,tom=T[i%4],perfil=(.8,1.05,1.,1.,.8,.2),W=_sol(0))
# ================= relevos (emblemas)
def relevo(g,o,n,up,P,h,cl,W=None,b=.62,tom=1.,fundo=.014,alto=1.5,c0=(0,0)):
    """figura em forma de estrela/folha: contorno P (x,y) visto de frente, chanfro e crista"""
    X,U,N=eixos_(n,up); o=A(*o); P=np.array(P,float); k=len(P); c0=A(*c0); q=lambda p,z:o+X*p[0]+U*p[1]+N*z
    V=[q(p,-fundo) for p in P]+[q(p,h*.45) for p in P]+[q(c0+(p-c0)*b,h) for p in P]+[q(c0,h*alto)]
    F=[(r*k+j,r*k+(j+1)%k,(r+1)*k+(j+1)%k,(r+1)*k+j) for r in range(2) for j in range(k)]+[(2*k+j,2*k+(j+1)%k,3*k) for j in range(k)]; V=np.array(V); f=F[k]
    if np.cross(V[f[1]]-V[f[0]],V[f[2]]-V[f[0]])@N<0: F=[x[::-1] for x in F]
    g.poe(V,F,cl,W or pesa(g,o),[tom*.72]*k+[tom*(1.02 if i%2 else .90) for i in range(k)]+[tom*(1.12 if i%2 else .98) for i in range(k)])
def estrela(g,o,n,up,r,cl,W=None,m=4,ri=.30,h=.014,gira=0.,lon=1.):
    P=[]
    for i in range(2*m): a=TAU*i/(2*m)+gira; q=r*(1 if i%2==0 else ri)*(lon if i%m==0 and i%2==0 else 1); P.append((q*S(a),q*Co(a)))
    relevo(g,o,n,up,P,h,cl,W,b=.45)
def cruz(g,o,n,up,k,cl,W=None,lat=0,h=.012):
    """pata (bracos alargados) ou latina (lat=1, pe mais comprido, pontas em losango)"""
    if not lat: B=[(.10,.18),(.34,.92),(0,.80),(-.34,.92),(-.10,.18)]
    else: B=[(.13,.16),(.13,.62),(.30,.70),(0,1.),(-.30,.70),(-.13,.62),(-.13,.16)]
    for i in range(4):
        a=-TAU*i/4; P=[(x,y*(1.45 if lat and i==2 else 1)) for x,y in B]+[(0,0)]; P=[(k*(x*Co(a)-y*S(a)),k*(x*S(a)+y*Co(a))) for x,y in P]; m=np.mean(P,0); relevo(g,o,n,up,P,h,cl,W,b=.6,c0=m)
def lis(g,o,n,up,k,cl,W=None,h=.012,tom=1.):
    """flor-de-lis"""
    f=lambda P,c:relevo(g,o,n,up,[(x*k,y*k) for x,y in P],h,cl,W,c0=(c[0]*k,c[1]*k),tom=tom)
    f([(0,1.05),(.20,.62),(.24,.30),(.12,-.10),(-.12,-.10),(-.24,.30),(-.20,.62)],(0,.4))
    for s in(-1,1): f([(s*.14,-.12),(s*.20,.20),(s*.42,.56),(s*.72,.56),(s*.88,.28),(s*.80,.02),(s*.62,-.02),(s*.64,.22),(s*.50,.26),(s*.34,.02)],(s*.40,.28)); f([(s*.08,-.26),(s*.30,-.42),(s*.34,-.70),(s*.14,-.56)],(s*.2,-.48))
    f([(-.36,-.10),(.36,-.10),(.36,-.24),(-.36,-.24)],(0,-.17)); f([(-.10,-.24),(.10,-.24),(.13,-.60),(0,-.98),(-.13,-.60)],(0,-.5))
def leao(g,o,n,up,k,juba,cara='ouro2',olho='pupila',W=None,boca=0):
    """cabeca de leao de frente: juba em pontas, cara, focinho"""
    X,U,N=eixos_(n,up); W=W or pesa(g,o); P=[]; o=A(*o)
    R=[1.00,.74,1.02,.78,1.00,.76,.98,.72,1.06,.80,1.20,.80,1.06,.72,.98,.76,1.00,.78,1.02,.74]
    for i,r in enumerate(R): a=TAU*i/len(R); P.append((k*r*S(a)*.92,k*r*Co(a)*1.04))
    relevo(g,o,n,up,P,.022*k/.08,juba,W,b=.70,alto=1.); z=.022*k/.08
    f=lambda Q,h,cl,dz,c,t=1.:relevo(g,o+N*(z*dz),n,up,[(x*k,y*k) for x,y in Q],h*k/.08,cl,W,c0=(c[0]*k,c[1]*k),tom=t,fundo=.006)
    f([(-.34,.56),(0,.64),(.34,.56),(.56,.16),(.40,-.30),(.24,-.62),(0,-.74),(-.24,-.62),(-.40,-.30),(-.56,.16)],.012,cara,1.,(0,-.05),.92)
    f([(-.13,.50),(.13,.50),(.17,-.08),(.25,-.30),(0,-.46),(-.25,-.30),(-.17,-.08)],.014,cara,1.5,(0,-.12),1.1); f([(-.14,-.12),(.14,-.12),(0,-.27)],.007,olho if olho!='rubi' else 'pupila',2.5,(0,-.17))
    for s in(-1,1): f([(s*.16,.10),(s*.44,.24),(s*.38,.08),(s*.22,.02)],.006,olho,1.9,(s*.30,.11)); f([(s*.42,.58),(s*.66,.74),(s*.68,.46)],.010,cara,.9,(s*.58,.6))
# ================= pecas proprias
def frente(g,z,x=0.,off=0.): cy=centro(g,z)[1]; return g.c.raio(A(x,cy,z),(0,-1,0),off)[0]
def estica(x,y):
    """pano esticado: casco convexo do perfil (y menor = para fora)"""
    y=np.array(y); n=len(y); r=y.copy()
    for i in range(n):
        for a in range(i+1):
            for b in range(i,n):
                if b>a: r[i]=min(r[i],y[a]+(y[b]-y[a])*(x[i]-x[a])/(x[b]-x[a]))
    return r
def painel(g,zs,ws,cl,barra=None,off=.022,lb=.016,tras=0,tom=1.,x0=0.,nx=7):
    """pano/chapa esticado no peito: zs alturas, ws meia largura em cada altura. devolve a grade (use meio() para por emblema)"""
    s=1 if tras else -1; z=np.linspace(zs[0],zs[-1],8); w=np.interp(-z,-np.array(zs,float),ws); R=[]
    for a,b in zip(z,w): cy=centro(g,a)[1]; X=np.linspace(-1,1,nx)*b+x0; Y=np.array([g.c.raio(A(x,cy,a),(0,s,0),off)[0][1] for x in X]); Y=-s*estica(X,-s*Y); R.append([(x,y,a) for x,y in zip(X,Y)])
    R=np.array(R)
    for j in range(nx): R[:,j,1]=-s*estica(-z,-s*R[:,j,1])*.6+R[:,j,1]*.4
    V,F=grade(R); g.poe(V,F,cl,None,[tom*(1.04 if (i+j)%2 else .96) for i in range(7) for j in range(nx-1)])
    if barra:
        for P in(R[:,0],R[:,-1],R[0]): friso(g,P,centro(g,float(P[:,2].mean())),barra,lb,pesos_linha(g,P),h=.006)
    return R
def meio(R,z,off=.006,x=0.):
    """ponto do painel na altura z"""
    k=[np.array([np.interp(x,l[:,0],l[:,i]) for i in range(3)]) for l in R]; Z=-np.array([q[2] for q in k]); i=int(np.clip(np.searchsorted(Z,-z),1,len(k)-1)); t=(-z-Z[i-1])/(Z[i]-Z[i-1]); return k[i-1]*(1-t)+k[i]*t+A(0,-off,0)
def pesos_linha(g,P): W=g.c.pesos(np.asarray(P,float)); return {k:np.repeat(v,4) for k,v in W.items() if v.max()>1e-3}
def anelE(g,z,rx,ry,y=.008,n=18,inc=0.): return np.array([(rx*S(a),y-ry*Co(a),z-inc*Co(a)) for a in(TAU*i/n for i in range(n))])
def gola(g,cl,barra=None,R=((1.462,.150,.118),(1.500,.112,.098),(1.545,.098,.090)),inc=.018,W=None,lb=.016,n=16):
    """gola rigida ou de pano em aneis (z,rx,ry); aberta mais baixa na frente"""
    P=np.array([anelE(g,z,a,b,n=n,inc=inc) for z,a,b in R]); V,F=grade(P,1); W=W or {'spine_03':.8,'neck_01':.2}; g.poe(V,F,cl,W,[1.05 if (i+j)%2 else .93 for i in range(len(R)-1) for j in range(n)]); c=A(0,.008,1.5); I=c+(P-c)*A(.90,.90,1); V,F=grade(I,1); g.poe(V,F,cl,W,.6)
    if barra: friso(g,P[-1],c,barra,lb,W,1)
def cachecol(g,cl,ponta=None,z=1.478,grosso=.030):
    """lenco enrolado em tres voltas; ponta = lado em que cai uma ponta (1/-1)"""
    for i,(dz,a,b,r,inc,ph) in enumerate(((0,.140,.112,1.15,.050,.3),(.026,.120,.102,1.05,.030,1.2),(.054,.104,.096,.85,.016,0.))):
        P=[(a*S(t)*(1+.03*S(3*t+ph)),.006-b*Co(t),z+dz-inc*Co(t)+.006*S(2*t+ph)) for t in(TAU*j/16 for j in range(16))]; V,F=tubo(P,grosso*r,6,1); g.poe(V,F,cl,{'spine_03':.75,'neck_01':.25},[1.08 if (k+i)%2 else .9 for k in range(len(F))])
def tronco_(g,zc=None,gola_=1.50,cl='malha',off=.006):
    g.casca(lambda C:(C[:,2]>(zc or ZC)-.05)&((C[:,2]<gola_)|((np.abs(C[:,0])>.085)&(C[:,2]<1.58)))&(np.abs(C[:,0])<g.J['hand_l'][0]-.02),off,cl)
def couraca(g,cl,barra=None,off=.022,zb=None,zt=None,x=None):
    J=g.J; zt=zt or 1.462; x=x or J['upperarm_l'][0]-.045; g.casca(lambda C:(C[:,2]<zt)&(C[:,2]>(zb or ZC))&(np.abs(C[:,0])<x),off,cl)
def pernas_(g,zb,cl='calca',folga=.012,tufo=.018):
    J=g.J; g.casca(lambda C:(C[:,2]<ZC-.0)&(C[:,2]>zb-.03)&(np.abs(C[:,0])<.34),lambda V:folga+tufo*np.exp(-((V[:,2]-(zb+.09))/.07)**2),cl)
def perna_ferro(g,l,cl,barra,pe=None,coxa=1,calca='calca',t=(.17,.90),lb=.020,tiras=()):
    """perna toda de placa: coxote, greva e sapatao articulado"""
    s=1 if l=='l' else -1; J=g.J; pe=pe or cl; g.casca(lambda C:(C[:,2]<.60)&(C[:,2]>.10)&(C[:,0]*s>0),.006,calca)
    if coxa: cano(g,l,'coxa',.38,.84,.016,cl,barra,lb,abre=.006)
    cano(g,l,'canela',t[0],t[1],.020,cl,barra,lb,abre=.014)
    a,b=J['calf_'+l],J['foot_'+l]
    for q in tiras: volta(g,a+(b-a)*q,(0,0,1),.020,barra,.008,.022,12,{'calf_'+l:1.})
    sapato(g,l,pe,barra)
def sapato(g,l,cl,barra,ponteira=None):
    s=1 if l=='l' else -1; an=g.J['foot_'+l]; W={'foot_'+l:.8,'ball_'+l:.2}; x=an[0]+.005*s
    # tres laminas do peito do pe a ponta
    for i,(y,r,h,bk) in enumerate(((.010,(.085,.078,.135),0,0),(-.045,(.095,.082,.108),0,0),(-.110,(.118,.084,.078),0,1))):
        casco(g,A(x,an[1]+y-.01,-.002),((0,-1,0),(1,0,0),(0,0,1)),r,None,ponteira if (ponteira and bk) else cl,barra,(0,360),(0,90),12,3,.006,.014,W=W if i<2 else {'foot_'+l:.35,'ball_'+l:.65})
    V=np.array([(x+a*.088,an[1]+b,z) for z in(-.006,.014) for a,b in((-.7,.085),(.7,.085),(1.,-.02),(1.,-.14),(.6,-.235),(-.6,-.235),(-1.,-.14),(-1.,-.02))]); w=np.clip((-(V[:,1]-an[1])-.09)/.06,0,1); g.poe(V,vira_(V,[(i,(i+1)%8,(i+1)%8+8,i+8) for i in range(8)]+[tuple(range(8))[::-1],tuple(range(8,16))]),barra or 'sola',{'foot_'+l:1-w,'ball_'+l:w},.8)
def joelho(g,l,cl,barra,r=.100,h=.135,f=LOSANGO,gema=None,off=.066,W=None):
    """joelheira de placa pontuda"""
    k=g.J['calf_'+l]; W=W or {'calf_'+l:.6,'thigh_'+l:.4}; s=1 if l=='l' else -1; casco(g,k+A(0,-.008,.0),((0,0,1),(1,0,0),(0,-1,0)),(.098,.090,.082),None,cl,None,(0,360),(0,85),10,3,.008,W=W,tom=.92); o=k+A(0,-.008-off-.022,.006); placa(g,o,(0,-1,.0),(0,0,1),r,h,cl,barra,f,.020,W,b=.70,curvo=.030,vinco=2.0)
    if gema: joia(g,o+A(0,-.030,0),(0,-1,0),.026,W,1.2,gema,barra)
    return o,W
def braco_ferro(g,l,cl,barra,luva='luva',t=(.22,.97),forma='punho',alto=1,cot=1,abre=.016,dorso=None,lb=.020):
    s=1 if l=='l' else -1; J=g.J
    if alto: cano(g,l,'braco',.40,.84,.014,cl,barra,lb*.8)
    if cot: e=J['lowerarm_'+l]; casco(g,e+A(0,.012,0),((1,0,0),(0,0,1),(0,1,0)),(.072,.076,.070),None,cl,barra,(0,360),(0,80),10,3,.008,.014,W={'lowerarm_'+l:.6,'upperarm_'+l:.4})
    cano(g,l,'ante',t[0],t[1],.016,cl,barra,lb,abre=abre); mao(g,l,forma,luva)
    if dorso: o=J['hand_'+l]; k=g.B['mao']; W={'hand_'+l:1.}; bloco(g,o+A(s*.050*k,0,.014*k),(0,0,1),(s,0,0),.046*k,.040*k,.018*k,dorso,CHAPA,W); [espinho(g,o+A(s*.094*k,y*k,.006*k),o+A(s*.110*k,y*k,.012*k),.012*k,barra,W,5,None,.5) for y in(-.0315,-.0105,.0105,.0310)]
def disco(g,o,n,r,cl,miolo=None,W=None,f=None): n=un(n); joia(g,A(*o),n,r,W,1.,miolo or cl,cl,8)
def tassete(g,an,cl,barra,comp=.20,larg=27,z=None,off=.030,abre=.050,bico=.03,lb=.018,cam=1,coxa=.62,cores=None,passo=.085):
    """placa de quadril (pontuda) pendurada no cinto; cam laminas"""
    z=z or ZC-.02
    for c in range(cam-1,-1,-1):
        f=lambda a:comp+bico*(1-min(1,abs(a-an)/larg))-.012; saia(g,z-c*passo,f,(cores or [cl]*9)[c],barra,lb,abre*(1+.25*c),(an-larg,an+larg),6,3,off+.010*(cam-1-c)+.012*c,coxa=coxa,tom=1-.04*c)
        # beiradas laterais
def concha(g,o,X,Z,r,rin,cl,barra,W,ph=90,n=12,lb=.022,tom=1.,inv=.72,meia=0):
    """casca fechada em quatro planos, com aba virada embaixo: raio r para fora e rin para o lado do pescoco. meia=1 poe um friso no quebro de cima"""
    Y=A(0,1,0); R=[]
    for s_,c_ in((0,.97),(.52,.90),(.90,.52),(1.,.12),(1.09,-.10)): R.append([o+X*Co(t)*s_*(r[0] if Co(t)>0 else rin)+Y*S(t)*s_*r[1]+Z*c_*r[2] for t in(TAU*(j+.5)/n for j in range(n))])
    R=np.array(R); V,F=grade(R,1); m=len(R)-1; g.poe(V,F,cl,W,[tom*(1.05 if (i+j)%2 else .95) for i in range(m) for j in range(n)]); I=o+(R[-2:]-o)*.94; V,F=grade(I,1); g.poe(V,F,cl,W,inv)
    if barra: friso(g,R[-1],o,barra,lb,W,1,h=.009)
    if barra and meia: friso(g,R[2],o,barra,lb*.7,W,1,h=.007)
def ombro_ferro(g,l,cl,barra,n=3,r=(.185,.165,.135),desce=.050,inc=20,lb=.026,off=(.004,0,.014),th=None,cores=None,bico=0.,cresce=.97,peso=.30,meia=0):
    """ombreira em laminas: a de cima maior, as de baixo aparecem por dentro dela, descendo o braco"""
    s=1 if l=='l' else -1; m=g.B['m']**.6; o=g.J['upperarm_'+l]+A(s*.030,0,.014)+A(*off)*A(s,1,1); r=A(*r)*m; a=rad(inc); Z=A(s*S(a),0,Co(a)); X=A(s*Co(a),0,-S(a)); W={'clavicle_'+l:1-peso,'upperarm_'+l:peso}
    for i in range(n-1,-1,-1):
        k=cresce**i; w=peso+(.95-peso)*i/max(n-1,1)*.75; concha(g,o+X*desce*i*m*1.05-Z*desce*.55*i*m,X,Z,r*k,r[0]*(.62 if i==0 else .3),(cores[i] if cores else cl),barra,{'clavicle_'+l:1-w,'upperarm_'+l:w} if i else W,lb=lb*(1 if i==0 else .75),tom=1-.04*i,meia=meia and i==0)
    q=lambda f,t,k=1.:o+(X*Co(rad(t))*np.interp(f,(0,35,60,90),(0,.55,.91,1.05))*r[0]+A(0,1,0)*S(rad(t))*np.interp(f,(0,35,60,90),(0,.55,.91,1.05))*r[1]+Z*np.interp(f,(0,35,60,90),(.97,.90,.52,0))*r[2])*k
    return o,X,Z,W,q
def gorjal(g,l,cl,barra,W=None,alto=.085):
    """aba erguida da ombreira, perto do pescoco"""
    s=1 if l=='l' else -1; o=g.J['upperarm_'+l]; P=[]; Q=[]
    for a in np.linspace(-78,78,8): t=rad(a); p=A(o[0]-s*(.050+.050*Co(t)),.010+.135*S(t),1.492+.030*Co(t)); P.append(p); Q.append(p+A(-s*.006+s*.020,0,alto*(.35+.65*Co(t))))
    W={'spine_03':.5,'clavicle_'+l:.5}; V,F=grade([P,Q]); g.poe(V,F,cl,W,[1.04 if i%2 else .94 for i in range(7)]); V,F=grade([np.array(P)+A(s*.012,0,0),np.array(Q)+A(s*.012,0,0)]); g.poe(V,F,cl,W,.8); friso(g,np.array(Q)+A(s*.006,0,0),o+A(0,0,-.2),barra,.026,W,h=.008); friso(g,np.array(P)+A(s*.016,0,-.004),o+A(-s*.2,0,-.2),barra,.022,W,h=.010)
def gema4(g,o,n,k,cl,barra,W=None,h=.020): placa(g,o,n,(0,0,1),k*.95,k*1.2,cl,barra,LOSANGO,h,W,b=.66,vinco=1.8)
def capuz(g,c,cl,barra,forro,sobe=0.):
    """capuz com ponta macia, boca larga e manta nos ombros"""
    S_=[(-.052,.132,.276,0),(-.028,.142,.298,0),(.010,.146,.306+sobe,0),(.075,.142,.300+sobe,0),(.130,.118,.262+sobe,0),(.170,.078,.205,.3),(.188,.030,.140,.6)]; R=[]; zs=[-.200,-.110,-.020,.060,.130]
    for i,(y,w,h,q) in enumerate(S_):
        L=[]; 
        for sd in(1,):
            for z in zs: L.append((w*(1.55-.55*min(1,(z+.200)/.18)) if z<-.01 else w,y+(.030 if z<-.05 else 0)*(1 if i<3 else 0)-(.035*(i<2)*(z<-.10)),z))
        hh=h-.130; arc=[(w*Co(a),y,.130+hh*S(a)**.9) for a in np.radians((30,60))]+[(0,y-.012*(i==0),h+.012)]; L=L+arc; L=L+[(-x,yy,z) for x,yy,z in L[-2::-1]]; R.append(L)
    R=np.array(R); nl,nc=R.shape[:2]; P=c.m(R.reshape(-1,3)).reshape(R.shape); fe=P[-1].mean(0); V,F=grade(P); z=R.reshape(-1,3)[:,2]; a=np.clip((z+.125)/.15,0,1); W={'head':.15*(z>-9)*a+a*.85,'spine_03':1-a}; t=[1.07 if (i+j)%2 else .93 for i in range(nl-1) for j in range(nc-1)]; g.poe(V,F,cl,W,t)
    V2=c.m((R.reshape(-1,3)-A(0,.01,.10))*A(.93,.95,.95)+A(0,.01,.10)); g.poe(V2,F,forro,W,[q*.8 for q in t]); b=[(nl-1)*nc+j for j in range(nc)]; g.poe(V[b],[tuple(range(nc))],cl,{k:v[b] for k,v in W.items()},.85)
    if barra: friso(g,P[0]+A(0,-.004,0),c.m((0,.05,.08)),barra,.030,{k:np.repeat(v[:nc],4) for k,v in W.items()},h=.009)
def manta(g,cl,barra=None,z0=1.508,comp=.13,rx=(.150,.285),ry=(.120,.185),n=20,bicos=.02,frente_=.03):
    """murca: pano redondo por cima dos ombros, ate o comeco do braco"""
    R=[]
    for i in range(5): u=i/4; L=[((rx[0]+(rx[1]-rx[0])*u**.8)*S(a),.010-(ry[0]+(ry[1]-ry[0])*u**.9)*Co(a),z0-comp*u**1.5-frente_*max(0,Co(a))*(.3+u)+bicos*(j%2)*u*u) for j,a in enumerate(TAU*j/n for j in range(n))]; R.append(L)
    R=np.array(R); V,F=grade(R,1); x=np.abs(V[:,0]); a=np.clip((x-.16)/.14,0,1)*.55; W={'spine_03':1-a,'clavicle_l':a*.6*(V[:,0]>0),'clavicle_r':a*.6*(V[:,0]<=0),'upperarm_l':a*.4*(V[:,0]>0),'upperarm_r':a*.4*(V[:,0]<=0)}; g.poe(V,F,cl,W,[1.06 if j%2 else .92 for i in range(4) for j in range(n)]); g.poe(V-A(0,0,.008),F,cl,W,.6)
    if barra: friso(g,R[-1],(0,0,1.45),barra,.022,{k:np.repeat(v[-n:],4) for k,v in W.items()},1)
def trapo(g,x,z0,comp,cl,w=.06,barra=None,osso='clavicle_r',y=None,ponta=.03,selo=None,cor='ouro'):
    """tira de pano/fita que pende do ombro na frente do peito"""
    R=[]; 
    for i in range(5):
        u=i/4; z=z0-comp*u; cy=centro(g,max(z,ZC))[1]; yb=min(g.c.raio(A(x,cy,max(z,ZC)),(0,-1,0),.034)[0][1],R[-1][1][1] if R else 9); R.append([(x+k*w*.5*(1+.2*u),yb-.004*(k==0),z+(.0 if i<4 else ponta*(1 if k==0 else 0))) for k in(-1,0,1)])
    R=np.array(R); V,F=grade(R); W={'spine_03':1.}; g.poe(V,F,cl,W,[1.05,.93]*4); g.poe(V+A(0,.008,0),F,cl,W,.6)
    if barra: bd=[R[i,0] for i in range(5)]+[R[4,1]]+[R[i,2] for i in range(4,-1,-1)]; friso(g,np.array(bd)+A(0,-.002,0),(x,.2,z0-comp/2),barra,.012,W,h=.004)
    if selo:
        for z,k in((.30,.5),(.50,.9),(.70,.5)): estrela(g,A(x,np.interp(z,np.linspace(0,1,5),R[:,1,1])-.004,z0-comp*z),(0,-1,0),(0,0,1),w*.36*k+.004,cor,W,4,.3,.005)
def manto(g,cl,barra=None,forro=None,comp=1.18,w0=.245,w1=.45,lb=.05,off=.085,prega=.022,m=9,n=12,z0=None,bicos=None,y1=.015,enfeite=None):
    """capa pesada: cai reta dos ombros por fora das costas e do quadril, com pregas que abrem embaixo"""
    J=g.J; z0=z0 or J['spine_03'][2]+.135; zs=[z0-comp*(i/m) for i in range(m+1)]; zs=zs[:-1]+([zs[-1]+lb] if barra else [])+[zs[-1]]; hq=[]; R=[]
    for z in zs: q=[g.c.raio(A(x,0,max(z,J['pelvis'][2]-.06)),(0,1,0),off)[0][1] for x in(-.13,-.06,0,.06,.13)]; hq.append(max(q)); 
    y=-9
    for i,z in enumerate(zs):
        u=(z0-z)/comp; y=max(y,hq[i] if u>.08 else hq[i]-.035); w=w0+(w1-w0)*u**.85; L=[]
        for j in range(n+1): x=-1+2*j/n; L.append((x*w,y+y1*u-(.090*(1-u)+.02)*abs(x)**2.5+prega*(1 if j%2 else -1)*min(1,u*2+.25),z-(bicos(j) if bicos else 0)*u**4+.012*(1-abs(x))*(1-u)))
        R.append(L)
    R=np.array(R); V,F=grade(R); nl,nc=R.shape[:2]; u=np.clip((z0-V[:,2])/comp,0,1); a=sm(u*4); b=sm((u-.28)*3); c=sm((u-.60)*3); W={'spine_03':1-a,'capa1':a*(1-b),'capa2':a*b*(1-c),'capa3':a*b*c}; cs=[barra if barra and i==nl-2 else cl for i in range(nl-1) for j in range(nc-1)]; to=[1.07 if j%2 else .92 for i in range(nl-1) for j in range(nc-1)]; g.poe(V,F,cs,W,to); g.poe(V-A(0,.008,0),F,forro or cl,W,[t*.8 for t in to])
    for k in(0,nc-1): friso(g,R[:,k],(0,0,.8),barra or cl,.022 if barra else .012,{q:np.repeat(v.reshape(nl,nc)[:,k],4) for q,v in W.items()},h=.006)
    return R,W
def avental(g,la,comp,cl,barra,off,abre,ponta=0.,lb=.022,canela=.35,m=8,n=8,coxa=.55,an=0.):
    """pano da frente feito da mesma saia (anda junto com ela). devolve R (linhas x colunas) e peso(i,j)"""
    R,W=saia(g,ZC,lambda a:comp+ponta*(1-abs(a-an)/la),cl,barra,lb,abre,(an-la,an+la),n,m,off,canela=canela,coxa=coxa); nl,nc=R.shape[:2]; w=lambda i,j=n//2:{k:float(v[i*nc+j]) for k,v in W.items()}
    for j in(0,nc-1): friso(g,R[:,j],(0,0,ZC-.3),barra,lb*.85,{k:np.repeat(v.reshape(nl,nc)[:,j],4) for k,v in W.items()},h=.006)
    return R,w
# ================= martelo: pegada da mao direita na origem, cabeca em cima (ZM), ponta do cabo embaixo
ZM=.335; AR={'arma':1.}
def prisma(g,secs,ch=.28,zc=ZM,hy=.112,hz=.122,eixo='x'):
    """bloco de 8 lados ao longo de x: secs=[(x,escala,classe do trecho seguinte)]"""
    R=[]; f=((-1,-1+ch),(-1+ch,-1),(1-ch,-1),(1,-1+ch),(1,1-ch),(1-ch,1),(-1+ch,1),(-1,1-ch))
    for x,k,_ in secs: R.append([(x,a*hy*k,zc+b*hz*k) for a,b in f])
    V,F=grade(R,1); n=len(secs); cs=[secs[i][2] for i in range(n-1) for _ in range(8)]+[secs[0][2],secs[-1][2] or secs[-2][2]]; g.poe(V,F+[tuple(range(8)),tuple((n-1)*8+j for j in range(8))],cs,AR,[(1.,.9,1.,1.06,1.,1.12,1.,1.06)[j] for i in range(n-1) for j in range(8)]+[1.,1.])
def haste(g,z0,z1,cl,anel,volta_=None,r=.021,pomo=None,aneis=(.12,),n=7):
    """cabo com pomo embaixo e aneis"""
    cabo(g,z0,z1,r,cl,n=8,voltas=(volta_,z0+.06,z1-.10,n) if volta_ else None)
    V,F=tubo([(0,0,z) for z in(z0-.075,z0-.055,z0-.030,z0-.005,z0+.010)],[.012,.036,.040,.024,.030],8); g.poe(V,F,pomo or anel,AR,[1.1 if i%2 else .9 for i in range(len(F))])
    for z in aneis: V,F=tubo([(0,0,z-.018),(0,0,z-.010),(0,0,z+.010),(0,0,z+.018)],[r*1.15,r*1.6,r*1.6,r*1.15],8); g.poe(V,F,anel,AR)
def soquete(g,cl,zc=ZM,hz=.122,ponta=1,r=.05):
    V,F=tubo([(0,0,zc-hz-.085),(0,0,zc-hz-.070),(0,0,zc-hz-.050),(0,0,zc-hz-.030),(0,0,zc-hz+.006)],[r*.62,r*.92,r*.66,r,r*1.15],8); g.poe(V,F,cl,AR,[1.1 if i%2 else .92 for i in range(len(F))])
    if ponta: V,F=tubo([(0,0,zc+hz-.006),(0,0,zc+hz+.018),(0,0,zc+hz+.034),(0,0,zc+hz+.062)],[r,r*.95,r*.60,r*.12],8); g.poe(V,F,cl,AR,[1.1 if i%2 else .92 for i in range(len(F))])
def faces(f,y=.114):
    """repete um emblema nas duas faces da cabeca do martelo"""
    for s in(-1,1): f(A(0,s*y,ZM),A(0,s,0),(0,0,1))
# ================= skins
def base(cortes=(),cache='dall'):
    J=juntas(RACA); return Gente(RACA,tris=3200,cortes=list(cortes),cache=cache)
def nu_pescoco(g,z=1.44): g.nu(lambda C:['pele' if c[2]>z and abs(c[0])<.16 else '' for c in C])
def pal0():
    zb=.40; J=juntas(RACA); g=base([alt(ZC),perna(zb)]+braco(J['lowerarm_l'][0]-.02)); J=g.J; nu_pescoco(g); xe=J['lowerarm_l'][0]
    g._sub(np.where((np.abs(g.bC[:,0])>xe-.05)&(np.abs(g.bC[:,0])<J['hand_l'][0]))[0],'pele',0.)
    c=rosto(g); cabelo(g,c); g.casca(lambda C:(C[:,2]>ZC-.03)&((C[:,2]<1.50)|(np.abs(C[:,0])>.085)&(C[:,2]<1.58))&(np.abs(C[:,0])<xe-.14),.014,'azul')
    for s in(-1,1): g.casca(lambda C,s=s:(C[:,0]*s>.335)&(C[:,0]*s<xe+.02),lambda V:.020+.016*np.exp(-((np.abs(V[:,0])-xe+.05)/.06)**2)+.006*S(1)*np.sign(np.sin(V[:,0]*150)),'creme')
    saia(g,ZC-.005,.29,'azul','creme',.028,.085,(18,342),22,5,.028,pregas=.005); avental(g,24,.335,'azul2','creme',.040,.094,lb=.022,canela=0.,n=6,m=5,coxa=.55); P=painel(g,(1.47,1.30,1.14,ZC-.01),(.130,.128,.115,.105),'azul2','creme',.026,.022); lis(g,meio(P,1.335),(0,-1,.05),(0,0,1),.098,'ouro')
    cachecol(g,'creme',z=1.482,grosso=.031); cinto(g,ZC+.005,.052,'couro',.014,.030); fivela(g,ZC+.005,.040,.036,'metal','couro2',.046); bolsa(g,-72,ZC-.055,'couro',.062,.070,.040,'couro2',off=.055)
    for l in 'lr':
        s=1 if l=='l' else -1
        correia(g,[(.155*s,-.07,1.50),(.165*s,-.10,1.42),(.165*s,-.09,1.32),(.185*s,-.03,1.27)],.036,'couro',.008,.026,6); q=frente(g,1.455,.150*s,.040); botao(g,q,(0,-1,.2),.018,'metal')
        o,X,Z,W,q=ombro_ferro(g,l,'aco',None,2,(.165,.150,.118),.038,22,.020,cores=['aco','ferro2'])
        a,b=J['upperarm_'+l],J['lowerarm_'+l]
        for i,t in enumerate((.30,.37,.44)): volta(g,a+(b-a)*t,b-a,.026,'ferro2' if i%2 else 'ferro',.012,.032-.004*i,16,{'upperarm_'+l:1.},inc=.004*(1 if i%2 else -1))
        friso(g,[q(62,t) for t in range(-90,91,20)],o,'ferro',.020,W); [botao(g,q(50,t),q(50,t)-o,.010,'metal',W) for t in(-60,60)]
        cano(g,l,'ante',.34,1.0,.008,'couro',None,abre=.010); a,b=J['lowerarm_'+l],J['hand_'+l]
        for i,t in enumerate((.46,.62,.78,.92)): volta(g,a+(b-a)*t,b-a,.030,'couro2' if i%2 else 'couro',.007,.012,12,{'lowerarm_'+l:1.},inc=.008*(1 if i%2 else -1))
        mao(g,l,'punho','pele'); k=RACA['mao']; h=J['hand_'+l]; V,F=tubo([h+A(s*x*k,0,-.003*k) for x in(-.014,.02,.06,.090)],[.041*k,.044*k,.046*k,.040*k],8); V=(V-h)*A(1,1,.66)+h; g.poe(V,F,'couro2',{'hand_'+l:1.},[1.06 if i%2 else .94 for i in range(len(F))])
        pernas_(g,zb) if l=='l' else None
        bota(g,l,zb,'bota',None,'sola',.016,dobra=.075); k=J['calf_'+l]; volta(g,k+A(0,0,.0),(0,0,1),.032,'couro',.008,.018,12,{'calf_'+l:.6,'thigh_'+l:.4}); joelho(g,l,'aco','ferro2',.085,.105,((-.8,.55),(0,1),(.8,.55),(.85,-.35),(0,-1),(-.85,-.35)),off=.062)
    haste(g,-.66,.17,'pau','aco',None,.020,aneis=(-.60,)); soquete(g,'aco',ponta=0,r=.044); prisma(g,[(-.185,.80,'aco'),(-.155,1.,'ferro2'),(.155,1.,'aco'),(.185,.80,'aco')],hy=.105,hz=.112); faces(lambda o,n,u:lis(g,o,n,u,.066,'lisE',AR),.107)
    return g,dict(BASE,**PELE,azul=(38,66,158),azul2=(30,56,148),creme=(238,224,190),calca=(62,58,96),bota=(150,92,52),pau=(196,132,66),ouro=(250,200,70),ferro2=(134,140,156),lisE=(50,50,62)),dict(METAL,ferro2=.7),{}
def paladino():
    J=juntas(RACA); g=base([alt(ZC)]); J=g.J; nu_pescoco(g); c=rosto(g); cabelo(g,c); tronco_(g); pernas_(g,.55,tufo=0)
    couraca(g,'prata'); P=painel(g,(1.475,1.32,1.16,ZC),(.150,.135,.110,.095),'azul','ouro',.030,.022); leao(g,meio(P,1.34),(0,-1,.05),(0,0,1),.122,'juba','ouro2','lisE'); gola(g,'azul','ouro')
    manto(g,'azul','ouro','azul3',lb=.085)
    for an in(-70,70): tassete(g,an,'prata','ouro',.17,40,bico=.05)
    tassete(g,180,'prata','ouro',.17,60,bico=.02); tabardo(g,ZC,.155,.150,.40,'azul','ouro',off=.040,ponta=.075,abre=.05); cruz(g,frente(g,ZC-.10,0,.070)+A(0,-.032,-.120),(0,-1,.1),(0,0,1),.052,'ouro',{'tab1':.3,'tab2':.7},lat=1)
    cinto(g,ZC+.008,.052,'couro',.014,.034); o=noC(g,centro(g,ZC+.008),(0,-1,0),.050); gema4(g,o,(0,-1,0),.056,'ouro2','ouro',h=.022); [botao(g,noC(g,centro(g,ZC+.008),(x,-1,0),.050),(x,-1,0),.010,'ouro') for x in(-.9,-.55,.55,.9)]
    for l in 'lr':
        s=1 if l=='l' else -1; o,X,Z,W,q=ombro_ferro(g,l,'prata','ouro',2,(.195,.175,.140),.085,meia=1); gorjal(g,l,'prata','ouro'); gema4(g,q(66,-52,1.06)+A(0,-.004,0),q(66,-52)-o,.036,'gema','ouro',W); gema4(g,frente(g,1.43,.150*s,.056),(s*.35,-1,.15),.040,'gema','ouro')
        braco_ferro(g,l,'prata','ouro','pele',dorso='prata'); a,b=J['lowerarm_'+l],J['hand_'+l]; d=A(s*.1,-.45,1); gema4(g,g.c.raio(a+(b-a)*.40,(0,-.5,1),.030,mx=.2)[0],(0,-.5,1),.026,'gema','ouro',{'lowerarm_'+l:1.})
        perna_ferro(g,l,'prata','ouro',coxa=0); joelho(g,l,'prata','ouro')
    haste(g,-.66,.17,'couro','ouro','couro2',.021,aneis=(-.58,.10)); soquete(g,'ouro'); prisma(g,[(-.20,.82,'aco2'),(-.165,1.,'aco2'),(-.125,1.06,'ouro'),(-.075,1.06,'aco2'),(-.074,1.,'aco2'),(.074,1.,'aco2'),(.075,1.06,'ouro'),(.125,1.06,'aco2'),(.165,1.,'aco2'),(.20,.82,'aco2')],hy=.108); prisma(g,[(-.125,1.06,'ouro'),(-.075,1.06,'ouro')],hy=.108); prisma(g,[(.075,1.06,'ouro'),(.125,1.06,'ouro')],hy=.108); faces(lambda o,n,u:cruz(g,o,n,u,.094,'ouro',AR,lat=2 if 0 else 0,h=.020),.108)
    return g,dict(BASE,**PELE,juba=(224,150,36),lisE=(70,46,30),prata=(178,182,204),aco2=(136,138,162),ouro=(244,184,50),ouro2=(255,206,84),azul=(32,78,200),azul3=(22,46,130),gema=(40,150,255),malha=(86,88,110),calca=(84,86,110),luva=(120,74,46)),dict(METAL,prata=.5,aco2=.5,ouro=.45),dict(gema=.25)
def pal2():
    """leao negro: aco escuro, rubis, capa azul noite por fora e vinho por dentro"""
    J=juntas(RACA); g=base([alt(ZC)]); J=g.J; nu_pescoco(g); c=rosto(g,.5); cabelo(g,c); tronco_(g); pernas_(g,.55,tufo=0)
    couraca(g,'negro'); P=painel(g,(1.465,1.36,1.20,ZC+.02),(.165,.170,.140,.110),'negro2','ouro',.030,.018); leao(g,meio(P,1.315),(0,-1,.05),(0,0,1),.128,'juba','cinza','rubi'); gema4(g,meio(P,1.450,.012),(0,-1,.1),.046,'rubi','ouro'); gola(g,'noite',None); cachecol(g,'noite',z=1.482,grosso=.024)
    manto(g,'noite','ouro','vinho',lb=.06,comp=1.24,w0=.27,w1=.54,off=.090)
    for an in(-66,66): tassete(g,an,'negro','ouro',.17,40,bico=.06,cam=2)
    tassete(g,180,'negro','ouro',.17,60,bico=.02); tabardo(g,ZC,.150,.140,.36,'noite','ouro',off=.040,ponta=.05,abre=.05)
    cinto(g,ZC+.008,.056,'ouro',.014,.034); [gema4(g,noC(g,centro(g,ZC+.008),(x,-1,0),.050),(x,-1,0),.034,'rubi','ouro') for x in(-.55,.55)]; gema4(g,noC(g,centro(g,ZC+.008),(0,-1,0),.050),(0,-1,0),.050,'rubi','ouro')
    for l in 'lr':
        s=1 if l=='l' else -1; o,X,Z,W,q=ombro_ferro(g,l,'negro','ouro',3,(.190,.170,.135),.054); gorjal(g,l,'negro','ouro',alto=.070); gema4(g,frente(g,1.43,.165*s,.070),(s*.3,-1,.15),.050,'rubi','ouro')
        a=q(62,0); espinho(g,a-X*.04,a-X*.005+Z*.200,.052,'negro',W,5,a+X*.050+Z*.05,.05); a=q(56,-38); friso(g,[q(30,-20,1.02),q(50,-30,1.03),q(66,-10,1.03),q(50,10,1.03),q(66,34,1.03)],o,'ouro',.018,W)
        braco_ferro(g,l,'negro','ouro','negro',dorso='negro2'); perna_ferro(g,l,'negro','ouro',tiras=(.55,)); joelho(g,l,'negro2','ouro')
    haste(g,-.66,.17,'rubro','ouro','vinho',.022,aneis=(-.56,.10),n=9); soquete(g,'ouro'); prisma(g,[(-.215,.92,'negro2'),(-.190,1.08,'negro2'),(-.150,1.08,'noite2'),(-.149,.96,'noite2'),(.149,.96,'noite2'),(.150,1.08,'negro2'),(.190,1.08,'negro2'),(.215,.92,'negro2')]); [prisma(g,[(x-.016,1.11,'ouro'),(x+.016,1.11,'ouro')]) for x in(-.165,.165)]
    faces(lambda o,n,u:(estrela(g,o,n,u,.150,'ouro',AR,4,.42,.016),gema4(g,o+n*.018,n,.052,'rubi','ouro',AR,.018)),.112)
    return g,dict(BASE,**{**PELE,'iris':(255,40,40)},negro=(78,78,92),negro2=(58,58,72),noite=(40,46,92),noite2=(52,56,88),vinho=(150,24,48),rubro=(186,34,60),rubi=(255,42,84),ouro=(226,150,54),juba=(214,136,40),cinza=(112,112,128),malha=(44,44,56),calca=(46,46,58)),dict(METAL,negro=.75,negro2=.7,noite2=.4,ouro=.5),dict(rubi=.35,iris=.9)
def pal3():
    """estrela: capuz e sobretudo azul, aco escuro com ouro, constelacoes"""
    J=juntas(RACA); g=base([alt(ZC)]); J=g.J; nu_pescoco(g); c=rosto(g); cabelo(g,c,'capuz'); tronco_(g); pernas_(g,.55,tufo=0); capuz(g,c,'azul','ouro','azul3')
    g.casca(lambda C:(C[:,2]<1.47)&(C[:,2]>ZC-.03)&(np.abs(C[:,0])<J['upperarm_l'][0]-.045),.016,'azul'); P=painel(g,(1.44,1.32,1.16,ZC),(.155,.145,.115,.105),'azul2','ouro',.028,.022); estrela(g,meio(P,1.300),(0,-1,.05),(0,0,1),.098,'ouro2',None,4,.24,.014); [estrela(g,meio(P,z,.004,x),(0,-1,0),(0,0,1),.024,'ouro2',None,4,.3,.006) for x,z in((-.085,1.36),(.085,1.36),(-.080,1.24),(.075,1.235),(0,1.18))]
    cachecol(g,'azul',z=1.470,grosso=.034)
    saia(g,ZC,.60,'azul','ouro',.040,.145,(32,328),22,7,.026,canela=.35,pregas=.010); R,w=avental(g,30,.64,'azul2','ouro',.036,.155,.03)
    def no(i,x): L=R[i]; return A(x,np.interp(x,L[:,0],L[:,1])-.004,L[4][2])
    for s in(-1,1): L=[(2,.060*s),(3,.040*s),(4,.085*s),(5,.050*s),(6,.100*s),(7,.045*s)]; [estrela(g,no(i,x),(0,-1,.15),(0,0,1),.032 if i%2 else .024,'ouro2',w(i),4,.3,.006) for i,x in L]; [friso(g,[no(a[0],a[1])*(1-t)+no(b[0],b[1])*t+A(0,-.003,0) for t in(.15,.5,.85)],(0,.2,.8),'ouro2',.008,w(a[0]),h=.003) for a,b in zip(L,L[1:])]
    for an in(-72,72): tassete(g,an,'ferroE','ouro',.13,34,bico=.06,off=.040,abre=.075)
    cinto(g,ZC+.008,.052,'couro',.014,.036); o=noC(g,centro(g,ZC+.008),(0,-1,0),.050); disco(g,o,(0,-1,0),.040,'ouro','ferroE'); estrela(g,o+A(0,-.022,0),(0,-1,0),(0,0,1),.042,'ouro2',None,4,.3,.010)
    for l in 'lr':
        s=1 if l=='l' else -1; o,X,Z,W,q=ombro_ferro(g,l,'ferroE','ouro',3,(.190,.170,.130),.062); o=frente(g,1.425,.145*s,.062); disco(g,o,(s*.3,-1,.15),.040,'ouro','gema',{'spine_03':1.}); estrela(g,o+A(0,-.022,0),(s*.3,-1,.15),(0,0,1),.046,'gema',{'spine_03':1.},4,.3,.008)
        braco_ferro(g,l,'ferroE','ouro','ferroE',dorso='ferroE',abre=.026); perna_ferro(g,l,'ferroE','ouro',coxa=0,tiras=(.60,.75)); joelho(g,l,'ferroE','ouro')
    trapo(g,-.135,1.42,.26,'azul',.085,None,ponta=-.02)
    haste(g,-.66,.17,'noite','aco','ouro',.021,aneis=(-.52,.10),n=7); soquete(g,'ouro'); prisma(g,[(-.200,.90,'ouro'),(-.172,1.05,'ouro'),(-.135,1.05,'noite'),(-.134,.97,'noite'),(.134,.97,'noite'),(.135,1.05,'ouro'),(.172,1.05,'ouro'),(.200,.90,'ouro')]); faces(lambda o,n,u:(estrela(g,o,n,u,.118,'gema',AR,4,.24,.022),[estrela(g,o+A(x,0,z),n,u,.026,'ouro2',AR,4,.3,.008) for x,z in((-.10,.070),(.10,-.070),(.10,.070),(-.10,-.070))]),.112)
    return g,dict(BASE,**PELE,azul=(34,66,206),azul2=(38,44,142),azul3=(18,34,116),ferroE=(92,96,124),noite=(50,54,98),ouro=(238,176,62),ouro2=(255,214,96),gema=(90,214,255),malha=(56,58,78),calca=(66,68,88)),dict(METAL,ferroE=.7,noite=.4,ouro=.5),dict(gema=.7)
def pal4():
    """tita: pedra e bronze com placas de luz amarela"""
    J=juntas(RACA); g=base([alt(ZC)]); J=g.J; nu_pescoco(g); c=rosto(g); cabelo(g,c); tronco_(g); pernas_(g,.55,tufo=0); couraca(g,'pedra'); gola(g,'pedra','bronze',((1.455,.165,.130),(1.495,.135,.115),(1.560,.128,.112)),inc=.030)
    P=painel(g,(1.465,1.36,1.20,ZC+.02),(.165,.170,.135,.110),'pedra2','bronze',.030,.022); o=meio(P,1.345)
    for s in(-1,1): relevo(g,o,(0,-1,.05),(0,0,1),[(s*.015,.030),(s*.070,.062),(s*.165,.085),(s*.150,.035),(s*.080,.000),(s*.040,-.050),(s*.020,-.135),(0,-.150),(0,-.03)],.010,'luz',None,c0=(s*.055,.012))
    gema4(g,o+A(0,-.010,.014),(0,-1,.05),.066,'luz','bronze'); [cinto(g,z,.022,'bronze',.012,.026) for z in(1.155,1.105)]
    for an in(-62,62): tassete(g,an,'pedra','bronze',.20,36,bico=.06,cam=2,passo=.10)
    tassete(g,180,'pedra','bronze',.20,60,bico=.02); tabardo(g,ZC,.150,.235,.66,'panoC','bronze',off=.034,ponta=.05,abre=.05,m=8); cinto(g,ZC+.008,.052,'pedra2',.014,.036); gema4(g,noC(g,centro(g,ZC+.008),(0,-1,0),.050),(0,-1,0),.050,'luz','bronze')
    for l in 'lr':
        s=1 if l=='l' else -1; o,X,Z,W,q=ombro_ferro(g,l,'pedra','bronze',3,(.195,.170,.135),.062); gorjal(g,l,'pedra','bronze',alto=.075)
        # chifre de luz chato, com base em disco
        a=q(40,0,.95)+X*.02; B_=[(-.06,0),(-.02,.10),(.01,.19),(.0,.33)]; C_=[(.07,-.05),(.10,.06),(.10,.16),(.004,.33)]
        for e,cl,k in((.012,'luz',1.),): V=[]; [V.extend([a+X*x+Z*z+A(0,y*e,0) for x,z,y in((b[0]-.05,b[1],0),((b[0]+c_[0])/2-.05,(b[1]+c_[1])/2,-1.4),(c_[0]-.05,c_[1],0),((b[0]+c_[0])/2-.05,(b[1]+c_[1])/2,1.4))]) for b,c_ in zip(B_,C_)]; V=np.array(V); g.poe(V,[(i*4+j,i*4+(j+1)%4,(i+1)*4+(j+1)%4,(i+1)*4+j) for i in range(3) for j in range(4)],cl,W,[1.,.94]*6)
        friso(g,[a+X*(b[0]-.055)+Z*b[1] for b in B_],a+X*.3,'bronze',.020,W); d=q(52,-50,1.02); disco(g,d,d-o,.034,'bronze','luz',W)
        braco_ferro(g,l,'pedra','bronze','pedra2',dorso='pedra2',abre=.030); a,b=J['lowerarm_'+l],J['hand_'+l]; WA={'lowerarm_'+l:1.}; p=[g.c.raio(a+(b-a)*t,(0,-.25,1),.024,mx=.2)[0] for t in(.42,.66,.88)]; relevo(g,p[1],(0,-.25,1),b-a,[(-.014,-.085),(.014,-.085),(.032,-.02),(.016,.07),(0,.095),(-.016,.07),(-.032,-.02)],.008,'luz',WA); e=J['lowerarm_'+l]+A(-s*.002,.085,0); disco(g,e,(0,1,0),.036,'bronze','luz',{'lowerarm_'+l:.6,'upperarm_'+l:.4})
        perna_ferro(g,l,'pedra','bronze',tiras=(.78,),pe='pedra2'); o,Wk=joelho(g,l,'pedra','bronze',.098,.115,((-.8,.6),(0,1),(.8,.6),(.9,-.4),(0,-1),(-.9,-.4))); disco(g,o+A(0,-.034,.004),(0,-1,0),.036,'bronze','luz',Wk)
        a,b=J['calf_'+l],J['foot_'+l]; p=g.c.raio(a+(b-a)*.50,(0,-1,0),.030,mx=.2)[0]; relevo(g,p,(0,-1,0),a-b,[(0,-.120),(.022,-.05),(.030,.04),(.066,.110),(.022,.078),(0,.066),(-.022,.078),(-.066,.110),(-.030,.04),(-.022,-.05)],.012,'luz',{'calf_'+l:1.})
        a,b=J['thigh_'+l],J['calf_'+l]; d=A(s*.75,-1,0); p=g.c.raio(a+(b-a)*.25,d,.098,mx=.3)[0]; relevo(g,p,d,(0,0,1),[(0,-.10),(.030,-.02),(.040,.07),(.012,.045),(-.020,.085),(-.022,.0)],.010,'luz',{'thigh_'+l:.62,'pelvis':.38})
    haste(g,-.66,.17,'couroE','bronze','couro2',.024,aneis=(-.56,.0,.10)); soquete(g,'bronze'); prisma(g,[(-.215,.92,'bronze'),(-.190,1.08,'bronze'),(-.140,1.08,'bronze'),(-.139,.97,'pedraM'),(.139,.97,'bronze'),(.140,1.08,'bronze'),(.190,1.08,'bronze'),(.215,.92,'bronze')]); faces(lambda o,n,u:(cruz(g,o,n,u,.122,'bronze',AR,h=.014),gema4(g,o+n*.014,n,.068,'luz','bronze',AR,.020)),.112)
    return g,dict(BASE,**PELE,pedra=(122,118,132),pedra2=(100,98,114),pedraM=(128,124,136),bronze=(196,126,40),luz=(255,216,40),panoC=(116,112,118),couroE=(96,80,82),couro2=(70,58,62),malha=(54,52,64),calca=(60,58,72)),dict(METAL,pedra=.55,pedra2=.5,bronze=.45),dict(luz=.85)
def palr():
    """rei: elmo-coroa, couraca de ouro, gola de pele branca, capa dourada"""
    J=juntas(RACA); g=base([alt(ZC)]); J=g.J; nu_pescoco(g); c=rosto(g); cabelo(g,c,'elmo'); tronco_(g,cl='noite'); pernas_(g,.55,tufo=.010); k=c.k
    couraca(g,'ouro',off=.024); P=painel(g,(1.450,1.34,1.20,ZC+.02),(.160,.165,.135,.110),'ouro4','ouro',.034,.016)
    for z,w in((1.400,.150),(1.300,.145),(1.215,.120)): friso(g,[meio(P,z-.045+abs(x)*.45/1.,.004,x*w/.15) for x in(-.15,-.075,0,.075,.15)],(0,.2,z),'ouro3',.022,None or {'spine_03':.6,'spine_02':.4},h=.014)
    manto(g,'mostarda',None,'mostarda2',comp=1.22,w0=.27,w1=.53,off=.090,prega=.030); gola(g,'negro','ouro')
    N=14; an=np.linspace(-160,160,N)+0.; [pelego(g,None,A(0,0,1),0,'peloB',cm,.064,.034,.55,{'spine_03':.9,'neck_01':.1},P=np.array([(r1*S(rad(t)),.030-r2*Co(rad(t)),z-.050*max(0,Co(rad(t)))) for t in an]),N=np.array([(S(rad(t)),-Co(rad(t)),.55) for t in an]),cam=1,ang=(0,300),seed=3+int(z*50),abre=.9) for r1,r2,z,cm in((.215,.150,1.490,.150),(.180,.135,1.520,.130),(.145,.118,1.545,.105))]
    for an in(-60,60): tassete(g,an,'ferroE','ferroC',.13,38,bico=.04,cam=3,passo=.095)
    tassete(g,180,'ferroE','ouro',.17,60,bico=.02); [saia(g,ZC-.02,lambda a,s=s:.16+.10*(1-abs(a-s*20)/14),'ferroE','ouro',.020,.045,(s*20-14,s*20+14),5,3,.036) for s in(-1,1)]; cinto(g,ZC+.008,.052,'ouro',.014,.036); gema4(g,noC(g,centro(g,ZC+.008),(0,-1,0),.050),(0,-1,0),.046,'ouro2','ouro')
    for l in 'lr':
        s=1 if l=='l' else -1; o,X,Z,W,q=ombro_ferro(g,l,'ouro','ferroC',3,(.195,.170,.135),.060,cores=['ouro','negro','ferroE']); gorjal(g,l,'negro','ouro',alto=.060); o=frente(g,1.395,.160*s,.062); disco(g,o,(s*.3,-1,.1),.044,'ouro','ouro2',{'spine_03':1.}); lis(g,o+A(0,-.024,0),(s*.3,-1,.1),(0,0,1),.030,'ouroE',{'spine_03':1.},.006); trapo(g,.160*s,1.37,.20,'mostarda',.075,None,ponta=-.02)
        cano(g,l,'ante',.20,.40,.026,'ouro','ouro',.018,abre=.022); cano(g,l,'ante',.40,.97,.014,'ferroE','ferroC',.016); a,b=J['lowerarm_'+l],J['hand_'+l]; volta(g,a+(b-a)*.66,b-a,.040,'ouro',.012,.016,12,{'lowerarm_'+l:1.}); mao(g,l,'punho','ferroE'); cano(g,l,'braco',.45,.85,.010,'noite',None)
        perna_ferro(g,l,'ferroE','ferroC',coxa=0,tiras=(.72,)); o,Wk=joelho(g,l,'ferroE','ouro',.02,.02); estrela(g,o,(0,-1,0),(0,0,1),.125,'ouro2',Wk,4,.52,.026)
    # elmo-coroa
    casco(g,c.m((0,.014,.140)),((0,-1,0),(1,0,0),(0,0,1)),(.120*k,.106*k,.114*k),None,'ferroE',None,(0,360),(0,80),14,4,.006,W=CABE); R_=[c.m((.102*S(rad(t)),.014-.116*Co(rad(t)),.178+.010*Co(rad(t)))) for t in range(0,360,24)]; friso(g,R_,c.m((0,.014,.18)),'ouro',.036*k,CABE,1,h=.010)
    for s in(-1,1):
        Q=[[c.m((s*.104,-.062,.170)),c.m((s*.108,.050,.170))],[c.m((s*.102,-.078,.110)),c.m((s*.104,.040,.100))],[c.m((s*.096,-.086,.050)),c.m((s*.094,-.020,.040))],[c.m((s*.078,-.088,.006)),c.m((s*.084,-.050,.010))]]; V,F=grade(Q); g.poe(V,F,'ferroE',CABE); g.poe(V-A(s*.007,0,0),F,'negro',CABE); friso(g,[q[0] for q in Q],c.m((0,0,.1)),'ouro',.014,CABE)
    for t,h in((0,.150),(-52,.175),(52,.175),(-125,.10),(125,.10),(180,.09)):
        b=c.m((.106*S(rad(t)),.014-.120*Co(rad(t)),.180)); n=A(S(rad(t)),-Co(rad(t)),.0); relevo(g,b+n*.004,n+A(0,0,-.10),(0,0,1),[(-.040*k,-.020),(.040*k,-.020),(.030*k,h*.32*k),(0,h*k),(-.030*k,h*.32*k)],.014,'ouro2',CABE,c0=(0,.02))
    gema4(g,c.m((0,-.122,.196)),(0,-1,0),.026,'gema','ouro',CABE)
    haste(g,-.66,.17,'ferroC','ouro',None,.022,aneis=(-.40,.10)); soquete(g,'ouro',r=.056); prisma(g,[(-.230,.94,'ouro'),(-.205,1.10,'ouro'),(-.150,1.10,'ouro'),(-.149,1.,'ferroE'),(.149,1.,'ouro'),(.150,1.10,'ouro'),(.205,1.10,'ouro'),(.230,.94,'ouro')],hy=.116,hz=.126); faces(lambda o,n,u:(estrela(g,o,n,u,.160,'ouro2',AR,4,.46,.014),estrela(g,o+n*.010,n,u,.112,'gema',AR,4,.52,.020)),.116)
    return g,dict(BASE,**PELE,ouro=(236,166,38),ouro2=(255,200,70),ouro4=(255,214,96),ouro3=(214,136,32),ouroE=(160,96,24),negro=(48,50,66),ferroE=(86,94,116),ferroC=(140,150,174),noite=(56,52,82),mostarda=(240,160,30),mostarda2=(168,98,22),peloB=(226,226,240),gema=(40,140,255),malha=(48,46,64),calca=(62,54,84)),dict(METAL,ouro=.5,ferroE=.7,ferroC=.7,negro=.4),dict(gema=.35)
def palv():
    """barbaro: peito nu tatuado, manto de pele branca, ouro trancado, saiote rasgado"""
    J=juntas(RACA); zb=.47; g=base([alt(ZC),perna(zb)]+braco(J['hand_l'][0]-.02)); J=g.J; s3=J['spine_03'][2]
    def tatu(C):
        r=[]
        for x,y,z in C:
            q='pele'; a=abs(x)
            if z<ZC-.06 and a<.34: q=''
            elif y<0 and a<.21:   # faixas em V no peito
                for z0 in(1.405,1.365): 
                    if abs(z-(z0+(a-.10)*.55))<.011 and .02<a<.20: q='tinta'
                if abs(a-.0-(z-1.26)*.5)<.012 and 1.27<z<1.36: q='tinta'
            elif a>J['upperarm_l'][0]+.05 and a<J['lowerarm_l'][0]-.13:
                t=(a-J['upperarm_l'][0]); an=math.atan2(y-J['upperarm_l'][1],z-J['upperarm_l'][2]); k=(t*9.+.16*S(an*3))%1; q='tinta' if k<.33 else 'pele'
            r.append(q)
        return r
    g.nu(tatu); c=rosto(g); cabelo(g,c)
    for s,o in((1,'tra_l'),(-1,'tra_r')): P=[c.m((.086*s,-.070,.120)),c.m((.098*s,-.088,.050)),c.m((.096*s,-.096,-.030)),c.m((.088*s,-.105,-.090))]; tranca(g,P,.0150*c.k,'cabelo',lambda u,o=o:{'head':1-sm(u*2.2),o:sm(u*2.2)},6,'ouro'); q=P[-1]; [espinho(g,q+A(d*.005,0,.004),q+A(d*.014,-.004,-.050),.011,'cabelo',{o:1.},4,None,.2) for d in(-1,0,1)]
    pernas_(g,zb,tufo=.030); WS={'spine_03':.75}
    # manto de pele: capa com fileiras de tufos + gola grossa
    R,W=manto(g,'pelo2',None,'pelo3',comp=1.20,w0=.25,w1=.46,off=.080,prega=.010,m=8,n=10); nl,nc=R.shape[:2]; rg=np.random.default_rng(2)
    for i in range(0,nl,1):
        for j in range(nc-(i%2)):
            p=R[i,j] if not i%2 else (R[i,j]+R[i,j+1])/2; x=(p[0]/abs(R[i,-1,0])); n_=A(x*.35,1,0); f=i*nc+j; w={b:float(v[f]) for b,v in W.items()}; L=.19+.09*rg.random(); q=p+A(rg.normal(0,.014),.006,.02+rg.normal(0,.018)); pts=np.array([q,q+A(x*.03,.045,-L*.45),q+A(x*.05+rg.normal(0,.01),.022+.03*(i/nl),-L)]); Q,_=curva(pts,2); K,F=mecha((.046+.016*(i/nl))*(.8+.5*rg.random()),.024,len(Q),(.7,1.05,.95,.6,.10)); V=veste(K,Q,np.repeat(A(1,0,0)[None],len(Q),0),np.repeat(n_[None],len(Q),0)); t=.90+.14*rg.random(); g.poe(V,F,'pelo',w,[t*(.94,1.05,1.,.82)[z%4]*(1-.14*(z//4)/4) for z in range(len(F)-2)]+[t*.7,t*.9])
    an=np.linspace(38,322,15)   # gola e ombros de pele, peito aberto na frente
    for r1,r2,z,cm,sd,Wp in((.300,.165,1.475,.19,1,1),(.235,.150,1.515,.17,5,0),(.165,.125,1.545,.14,9,0)):
        for t in an:
            p=A(r1*S(rad(t)),.020-r2*Co(rad(t)),z-.03*max(0,Co(rad(t)))); nn=A(S(rad(t)),-Co(rad(t)),.5); sl='l' if p[0]>0 else 'r'; k=min(1,abs(p[0])/.28)*(.9 if Wp else .6); pelego(g,None,A(0,0,1),0,'pelo',cm,.062,.034,.75,{'spine_03':1-k,'clavicle_'+sl:k*.75,'upperarm_'+sl:k*.25},P=[p],N=[un(nn)],cam=1,ang=(0,1),seed=sd+int(t),abre=.8)
    for s in(-1,1): pelego(g,None,A(0,0,1),0,'pelo',.15,.058,.030,1.,{'spine_03':1.},P=[A(x*s,frente(g,z,x*s,.02)[1],z) for x,z in((.150,1.45),(.185,1.38),(.215,1.31))],N=[un((.5*s,-1,.1))]*3,cam=1,ang=(0,1),seed=40+s,abre=.5)
    o,X,Z,Wm,q=ombro_ferro(g,'r','ouro','couroE',2,(.200,.175,.140),.050,lb=.030); [friso(g,[q(f+8*S(a*2),-70+a*28,1.01) for a in np.linspace(0,5,14)],o,'ouroE',.012,Wm,h=.004) for f in(38,62)]; o=A(-.135,meio(np.array([[(-.2,-.17,z),(0,-.17,z),(.2,-.17,z)] for z in(1.5,1.3)]),1.40)[1],1.425); lis(g,o,(-.2,-1,.1),(0,0,1),.070,'ouro2',{'spine_03':1.},.016)
    # cinturao largo, saiotes, escamas
    for z,l_,cl,of in((1.135,.060,'couroE',.014),(1.085,.060,'couro2',.018),(1.035,.055,'couroE',.022)): cinto(g,z,l_,cl,.014,of)
    for z in(1.112,1.060): cinto(g,z,.014,'couroC',.012,.030)
    o=noC(g,centro(g,1.055),(-.75,-1,0),.055); disco(g,o,(-.75,-1,0),.060,'ouro','ouro2',{'pelvis':1.}); cruz(g,o+un((-.75,-1,0))*.018,(-.75,-1,0),(0,0,1),.050,'ouroE',{'pelvis':1.},h=.008); rs=np.random.default_rng(8); cm=[.33+.13*(i%2)+.06*rs.random() for i in range(40)]
    saia(g,ZC-.04,lambda a:cm[(int(round(a/15))+5)%24]+.06,'indigo',None,abre=.085,n=24,m=5,off=.016,tom=.9,pregas=.006); saia(g,ZC-.04,lambda a:cm[int(round(a/15))%24]-.02+(.10 if abs(a-180)>165 else 0),'vinho','vinho2',.035,abre=.100,n=24,m=5,off=.026,pregas=.008)
    for f,(z,n_,of) in enumerate(((ZC-.030,16,.050),(ZC-.095,17,.056),(ZC-.160,16,.062))):
        for i in range(n_):
            t=360*(i+.5*(f%2))/n_; d=A(S(rad(t)),-Co(rad(t)),0); p=g.c.raio(centro(g,max(z,.93)),d,of)[0]; p[2]=z; W={'pelvis':1-.5*f/2,('thigh_l' if d[0]>0 else 'thigh_r'):.5*f/2}; V,F=caixa6(p+d*(.010*f),un(np.cross((0,0,1),d))*.030,(0,0,.040+.006*(f==2)),d*.006); g.poe(V,F,'ouro' if (i+f)%2 else 'ouro2',W,1. if i%3 else .9)
    for l in 'lr':
        s=1 if l=='l' else -1; a,b=J['lowerarm_'+l],J['hand_'+l]
        for i,t in enumerate((.90,.70,.50)): cano(g,l,'ante',t-.20,t,.012+.005*i,'ouro' if i%2 else 'ouro2',None,abre=.012,m=1)
        pelego(g,a+(b-a)*.26,b-a,11,'pelo',.085,.040,.018,-.3,{'lowerarm_'+l:1.},.020,2,seed=3,abre=1.); mao(g,l,'punho','couroE')
        a,b=J['calf_'+l],J['foot_'+l]; g.casca(lambda C:(C[:,2]<zb)&(C[:,2]>.10)&(C[:,0]*s>0),.010,'couroE')
        for i,t in enumerate((.92,.74,.56,.38)): cano(g,l,'canela',t-.22,t,.018+.005*i,'ouro' if i%2 else 'ouro2',None,abre=.014,m=1)
        pelego(g,a+(b-a)*.17,(0,0,1),12,'pelo',.120,.050,.024,.8,{'calf_'+l:1.},.030,2,seed=7); sapato(g,l,'ouro','couroC',ponteira='ouro2')
    haste(g,-.66,.17,'couroE','ouro','couro2',.022,aneis=(-.56,.10)); soquete(g,'ouro',ponta=0); prisma(g,[(-.205,.92,'ouro'),(-.180,1.07,'ouro'),(-.135,1.07,'ouro'),(-.134,.98,'aco2'),(.134,.98,'ouro'),(.135,1.07,'ouro'),(.180,1.07,'ouro'),(.205,.92,'ouro')]); faces(lambda o,n,u:(lis(g,o,n,u,.088,'ouro2',AR,.016),[friso(g,[o+A(x*q*.112,0,z*.090) for q,z in((.72,1),(1,1),(1,.4))],o+n*-.2,'ouro',.010,AR,h=.005) for x in(-1,1)],[friso(g,[o+A(x*q*.112,0,-z*.090) for q,z in((.72,1),(1,1),(1,.4))],o+n*-.2,'ouro',.010,AR,h=.005) for x in(-1,1)]),.112)
    return g,dict(BASE,**PELE,tinta=(52,62,84),ouro=(226,158,46),ouro2=(252,196,72),ouroE=(148,92,28),pelo=(240,230,212),pelo2=(206,192,174),pelo3=(150,132,118),vinho=(142,34,52),vinho2=(206,112,48),indigo=(44,48,92),calca=(56,52,82),couroE=(96,62,52),couroC=(140,90,62),couro2=(74,46,40),aco2=(140,144,158)),dict(METAL,ouro=.45,ouro2=.35,aco2=.6),{}
def leaoO(g,l,W,q,o,X,Z):
    """cabeca de leao na ombreira, olhando para fora e para a frente, com focinho"""
    s=1 if l=='l' else -1; n=un(A(s*.80,-.55,.10)); p=q(62,-36,1.02); leao(g,p,n,(0,0,1),.150,'marfim2','marfim','pupila',W)
    V,F=tubo([p+n*.02+A(0,0,-.020),p+n*.072+A(0,0,-.022),p+n*.095+A(0,0,-.026)],[.044,.036,.022],7); g.poe(V,F,'marfim',W,[1.06 if i%2 else .92 for i in range(len(F))]); [espinho(g,p+n*.078+A(0,0,-.040)+un(np.cross(n,(0,0,1)))*d*.016,p+n*.082+A(0,0,-.072)+un(np.cross(n,(0,0,1)))*d*.016,.007,'osso',W,4) for d in(-1,1)]
def palh():
    """leal: placa marfim e ouro, leoes nos ombros, azul real"""
    J=juntas(RACA); g=base([alt(ZC)]); J=g.J; nu_pescoco(g); c=rosto(g); cabelo(g,c,'coque'); tronco_(g); pernas_(g,.55,tufo=0); couraca(g,'marfim'); gola(g,'marfim','ouro',((1.455,.160,.125),(1.495,.118,.102),(1.552,.110,.100)),inc=.026); cachecol(g,'azul',z=1.462,grosso=.028)
    P=painel(g,(1.440,1.34,1.20,ZC+.02),(.165,.165,.135,.110),'marfim','ouro',.028,.020); o=meio(P,1.315,.002); placa(g,o,(0,-1,.05),(0,0,1),.118,.125,'azul2','ouro',ESCUDO,.016,None,b=.84,vinco=1.1); leao(g,o+A(0,-.016,-.012),(0,-1,.05),(0,0,1),.072,'juba','ouro2','lisE'); [relevo(g,o+A(x,-.018,.078),(0,-1,.05),(0,0,1),[(-.012,-.010),(.012,-.010),(.010,.006),(0,.026),(-.010,.006)],.006,'ouro2') for x in(-.024,0,.024)]
    manto(g,'azul','ouro','azul3',comp=1.24,w0=.27,w1=.52,lb=.05,off=.110)
    saia(g,ZC-.03,.30,'azul2','ouro',.026,.075,(0,360),24,4,.020)
    for an in(-66,66): tassete(g,an,'marfim','ouro',.18,32,bico=.06,cam=1,abre=.085,off=.040)
    tassete(g,180,'marfim','ouro',.16,60,bico=.02,off=.036,abre=.06)
    for s,o_ in((1,1),(-1,-1)):
        R,W=saia(g,ZC,lambda a,s=s:.40-.05*(1 if (a-s*17)*s<0 else -1)*0,'marfim','ouro',.022,.095,(s*17-10,s*17+10),4,6,.050,coxa=.62); p=R[4][2]; n=un(A(S(rad(s*17)),-Co(rad(s*17)),.1)); wv={k:float(v[4*5+2]) for k,v in W.items()}; gema4(g,p+n*.006,n,.022,'safira','ouro',wv,.012); [friso(g,R[:,j],(0,0,ZC-.2),'ouro',.016,{k:np.repeat(v.reshape(R.shape[:2])[:,j],4) for k,v in W.items()},h=.005) for j in(0,4)]
    cinto(g,ZC+.008,.052,'couro',.014,.036); fivela(g,ZC+.008,.044,.038,'ouro','couro2',.052)
    for l in 'lr':
        s=1 if l=='l' else -1; o,X,Z,W,q=ombro_ferro(g,l,'marfim','ouro',2,(.200,.175,.145),.075); gorjal(g,l,'marfim','ouro',alto=.080); leaoO(g,l,W,q,o,X,Z); o=frente(g,1.405,.165*s,.062); disco(g,o,(s*.3,-1,.15),.042,'ouro','safira',{'spine_03':1.}); trapo(g,.165*s,1.38,.20,'azul',.060,None,ponta=-.02)
        braco_ferro(g,l,'marfim','ouro','couroE',dorso='couroE'); mao_dedos(g,l); a,b=J['lowerarm_'+l],J['hand_'+l]; volta(g,a+(b-a)*.62,b-a,.022,'ouro',.010,.018,12,{'lowerarm_'+l:1.})
        perna_ferro(g,l,'marfim','ouro',coxa=0,tiras=(.72,),pe='marfim'); o,Wk=joelho(g,l,'marfim','ouro',.105,.130,ESCUDO); [espinho(g,o+A(0,-.030,-.055),o+A(x*.050,-.026,.045-.02*abs(x)),.012,'marfim2',Wk,4,None,.3) for x in(-1,-.5,0,.5,1)]
    haste(g,-.66,.17,'azul','ouro','azul2',.022,aneis=(-.56,-.20,.06)); soquete(g,'ouro'); prisma(g,[(-.235,.90,'marfim'),(-.210,1.10,'marfim'),(-.150,1.10,'marfim'),(-.149,1.,'azul2'),(.149,1.,'marfim'),(.150,1.10,'marfim'),(.210,1.10,'marfim'),(.235,.90,'marfim')],hy=.114,hz=.124); [prisma(g,[(x-.014,1.06,'ouro'),(x+.014,1.06,'ouro')],hy=.114,hz=.124) for x in(-.136,.136)]; faces(lambda o,n,u:leao(g,o,n,u,.106,'juba','ouro2','lisE',AR),.114)
    return g,dict(BASE,**PELE,marfim=(190,188,200),marfim2=(168,166,182),ouro=(242,176,46),ouro2=(255,206,84),juba=(220,146,34),lisE=(90,56,24),azul=(32,62,186),azul2=(30,48,140),azul3=(18,32,104),safira=(30,90,255),malha=(74,70,82),calca=(58,54,70),couroE=(92,60,44),fita=(34,70,210)),dict(METAL,marfim=.5,marfim2=.3,ouro=.5),dict(safira=.3)
def mao_dedos(g,l):
    """luva sem dedos: pontas dos dedos de pele"""
    s=1 if l=='l' else -1; k=RACA['mao']; h=g.J['hand_'+l]; W={'hand_'+l:1.}
    for y in(-.0315,-.0105,.0105,.0310): V,F=caixa6(h+A(s*.094,y,-.046)*k,A(.024*k,0,0),A(0,.0100*k,0),A(0,0,.0145*k)); g.poe(V,F,'pele',W)
def palx():
    """cruzado: manto negro e vermelho com ouro, cruzes de prata, martelo-cajado de duas cabecas"""
    global ZM
    J=juntas(RACA); g=base([alt(ZC)]); J=g.J; nu_pescoco(g); c=rosto(g); cabelo(g,c,'capuz'); tronco_(g,cl='rubro'); pernas_(g,.55,tufo=0); capuz(g,c,'negro','ouro','rubro',sobe=.012); couraca(g,'negro2'); gola(g,'negro','ouro',((1.46,.150,.118),(1.50,.110,.098),(1.545,.100,.092)))
    P=painel(g,(1.440,1.32,1.18,ZC),(.160,.155,.125,.105),'negro','ouro',.030,.016); o=meio(P,1.345,.002); placa(g,o,(0,-1,.05),(0,0,1),.100,.118,'negro2','ouro',ESCUDO,.018,None,b=.80,vinco=1.1); cruz(g,o+A(0,-.018,0),(0,-1,.05),(0,0,1),.070,'prata')
    saia(g,ZC,.78,'rubro','rubro',.02,.20,(0,360),28,8,.018,canela=.45,pregas=.016,np_=14); 
    for i in range(14):   # placas de ouro na barra
        t=360*(i+.5)/14
        R,W=saia(g,ZC,.80,'ouro',None,abre=.205,ang=(t-7.5,t+7.5),n=2,m=8,off=.022,canela=.45) if 0 else (None,None)
    Rb,Wb=saia(g,ZC,.80,'rubro',None,abre=.205,ang=(0,360),n=28,m=8,off=.022,canela=.45); hb=Rb.shape[1]
    for i in range(14):
        j=2*i; a_=[Rb[6,j],Rb[6,(j+1)%hb],Rb[6,(j+2)%hb]]; b_=[Rb[8,j],Rb[8,(j+1)%hb],Rb[8,(j+2)%hb]]; ce=centro(g,ZC); out=lambda p:un((p-ce)*A(1,1,0)); ql=[]; 
        for kk,(tp,bt) in enumerate(zip(a_,b_)):
            u0=.52-(.22 if kk==1 else 0); ql.append([tp+(bt-tp)*u0+out(tp)*.014,bt+out(bt)*.016])
        ql=np.array(ql); m_=ql.mean(0); ql=m_+(ql-m_)*A(.74,.74,1); w0={q:np.array([v[6*hb+(j+kk)%hb]*.0+v[8*hb+(j+kk)%hb] for kk in range(3) for _ in(0,1)]) for q,v in Wb.items()}; V,F=grade(ql); g.poe(V,F,'ouro2',w0,[1.05,.92]); g.poe(V-np.array([out(p)*.008 for p in V]),F,'ouro',w0,.6)
    # panos negros por cima, com barra de ouro
    for an,cp,la in((-38,.56,17),(38,.56,17),(-88,.64,30),(88,.64,30),(180,.70,56)): R,W=saia(g,ZC,lambda a,cp=cp,an=an,la=la:cp+.05*abs(a-an)/la,'negro','ouro',.030,.215,(an-la,an+la),6 if la<40 else 10,7,.036,canela=.35,pregas=.006); [friso(g,R[:,j],(0,0,ZC-.3),'ouro',.018,{k:np.repeat(v.reshape(R.shape[:2])[:,j],4) for k,v in W.items()},h=.005) for j in(0,-1)]
    for an in(-74,74): tassete(g,an,'negro2','ouro',.16,34,bico=.05,cam=2,off=.060,abre=.11)
    R,w=avental(g,16,.64,'negro','ouro',.058,.235,.07,.026,n=4); p=R[4][2]; gema4(g,p+A(0,-.010,0),(0,-1,.25),.066,'rubi','ouro',w(4,2),.016); cruz(g,p+A(0,-.038,0),(0,-1,.25),(0,0,1),.034,'prata',w(4,2),h=.006); p=R[7][2]; lis(g,p+A(0,-.006,.02),(0,-1,.25),(0,0,-1),.060,'ouro2',w(7,2),.008)
    cinto(g,ZC+.008,.056,'couro',.014,.050); o=noC(g,centro(g,ZC+.010),(0,-1,0),.066); placa(g,o,(0,-1,0),(0,0,1),.084,.096,'negro2','ouro',ESCUDO,.018,{'pelvis':1.},b=.80,vinco=1.1); cruz(g,o+A(0,-.018,0),(0,-1,0),(0,0,1),.056,'prata',{'pelvis':1.})
    for l in 'lr':
        s=1 if l=='l' else -1; n=un(A(s*.45,-1,0)); q0=noC(g,centro(g,ZC),n,.075); disco(g,q0+A(0,0,-.010),n,.036,'ouro','rubi',{'pelvis':1.}); Rt,Wt=saia(g,ZC-.03,.34,'creme','ouro',.014,.150,(s*25-5.5,s*25+5.5),2,5,.075,coxa=.6)
        for i_,r_ in((2,.016),(3,.022),(4,.016)): p=(Rt[i_][1]); d=un(A(s*.45,-1,.3)); estrela(g,p+d*.004,d,(0,0,1),r_,'ouro2',{k:float(v[i_*3+1]) for k,v in Wt.items()},4,.3,.006)
        o,X,Z,W,q=ombro_ferro(g,l,'negro','ouro',3,(.195,.172,.135),.058); d=q(52,-48,1.06); nn=un(A(s*.55,-1,.35)); gema4(g,d,nn,.085,'rubi','ouro',W,.022); cruz(g,d+nn*.036,nn,(0,0,1),.048,'prata',W,h=.006); a=q(40,0); espinho(g,a-Z*.01,a+Z*.11+X*.03,.026,'ouro2',W,5,None,.05)
        o=frente(g,1.420,.160*s,.060); disco(g,o,(s*.3,-1,.15),.032,'ouro','rubi',{'spine_03':1.}); trapo(g,.160*s,1.400,.27,'creme',.060,'ouro',ponta=.03,selo=1,cor='ouro2')
        cano(g,l,'ante',.18,.44,.022,'negro2','ouro',.024,abre=.028); cano(g,l,'ante',.42,.78,.008,'rubro',None); cano(g,l,'ante',.76,1.,.016,'negro2','ouro',.022,abre=.010); mao(g,l,'punho','ouro'); perna_ferro(g,l,'negro2','ouro',coxa=0,pe='ouro')
    # martelo-cajado
    k=.36; cabo(g,-.64,.26,.021,'rubro',n=8)
    for z in(-.52,-.22,.02,.10): V,F=tubo([(0,0,z-.022),(0,0,z-.010),(0,0,z+.010),(0,0,z+.022)],[.024,.036,.036,.024],8); g.poe(V,F,'ouro',AR,[1.08 if i%2 else .92 for i in range(len(F))])
    for z in(-.37,): [gema4(g,A(0,y*.022,z),(0,y,0),.024,'rubi','ouro',AR,.014) for y in(-1,1)]
    V,F=tubo([(0,0,z) for z in(-.79,-.765,-.72,-.69,-.65,-.63)],[.014,.046,.060,.048,.034,.026],8); g.poe(V,F,'ouro',AR,[1.12 if i%2 else .86 for i in range(len(F))]); [gema4(g,A(x*.056,y*.056,-.72),(x,y,0),.020,'rubi','ouro',AR,.010) for x,y in((0,-1),(0,1))]
    soquete(g,'ouro',k,.095,0,.052); prisma(g,[(-.075,1.,'negro2'),(.075,1.,'negro2')],zc=k,hy=.075,hz=.090)
    for s in(-1,1): x0=min(s*.085,s*.235); prisma(g,[(x0,.96,'ouro'),(x0+.020,1.08,'ouro'),(x0+.130,1.08,'ouro'),(x0+.150,.96,'ouro')],zc=k,hy=.098,hz=.118); [(placa(g,A(s*.160,y*.104,k),(0,y,0),(0,0,1),.056,.090,'negro2','ouro',CHAPA,.010,AR,b=.86,vinco=1.),cruz(g,A(s*.160,y*.114,k),(0,y,0),(0,0,1),.046,'prata',AR,h=.008)) for y in(-1,1)]; cabo(g,k-.11,k+.12,.014,'ouro'); V,F=tubo([(s*.078,0,k-.10),(s*.078,0,k+.11),(s*.078,0,k+.13),(s*.078,0,k+.21)],[.018,.018,.026,.003],6); g.poe(V,F,'ouro2',AR)
    [gema4(g,A(0,y*.078,k),(0,y,0),.058,'rubi','ouro',AR,.020) for y in(-1,1)]; V,F=tubo([(0,0,k+.085),(0,0,k+.12),(0,0,k+.16),(0,0,k+.30)],[.060,.050,.034,.003],6); g.poe(V,F,'ouro2',AR,[1.1 if i%2 else .88 for i in range(len(F))])
    return g,dict(BASE,**PELE,negro=(58,54,62),negro2=(76,72,82),rubro=(176,20,46),rubi=(226,24,60),ouro=(230,160,34),ouro2=(255,204,72),prata=(226,228,238),creme=(246,234,208),malha=(44,40,48),calca=(48,42,50)),dict(METAL,negro2=.5,ouro=.45,ouro2=.3,prata=.3),dict(rubi=.25)
SKINS={k:globals()[k] for k in 'pal0 paladino pal2 pal3 pal4 palr palv palh palx'.split() if k in globals()}
