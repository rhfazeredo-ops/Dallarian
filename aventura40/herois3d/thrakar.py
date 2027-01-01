"""Thrakar, orc guerreiro vermelho, espadao de duas maos. python3 heroi.py thrakar [skin] -> modelos/<skin>.h3
 thr0 inicial, thro ossos, thrf ferro e pele de fera, thrv furia (preto e ouro), thrc carmesim, thre estrela, thrl lava, thrh alcateia
 Ombreiras ficam no osso 'asa_l/asa_r' (rigidas; anim_thrakar.py as gira junto com o braco). Modele-as com o braco caido: ombro()/assenta()."""
from roupa import *; import leva
RACA=ORC
PELE=dict(pele=(204,50,38),pele2=(150,34,30),labio=(112,22,24),iris=(255,190,50),cabelo=(240,222,186),tatu=(250,178,138),olho=(250,226,170))
# ================================================================ ferramentas do Thrakar
class Sup:
    """superficie de triangulos onde se apoiam pecas: raio(de dentro, direcao) -> ponto, direcao, pesos"""
    def __init__(s,V,F,W=None): s.V=np.asarray(V,float); s.F=[(f[0],f[i],f[i+1]) for f in F for i in range(1,len(f)-1)]; s.t=BVHTree.FromPolygons([tuple(v) for v in s.V],s.F); s.W=W
    def raio(s,o,d,off=0.):
        d=un(d); h=s.t.ray_cast(Vector(A(*o)),Vector(d),3.)
        if h[0] is None: h=s.t.find_nearest(Vector(A(*o)+d*.1))
        p=A(*h[0]); w=None
        if s.W is not None:
            a,b,c=s.V[list(s.F[h[2]])]; u,v,q=b-a,c-a,p-a; uu,uv,vv,qu,qv=u@u,u@v,v@v,q@u,q@v; D=max(uu*vv-uv*uv,1e-14); j=(vv*qu-uv*qv)/D; k=(uu*qv-uv*qu)/D; w=np.clip([1-j-k,j,k],0,1); w={n:float(x[list(s.F[h[2]])]@w) for n,x in s.W.items()}
        return p+d*off,d,w
def pele_sup(g):
    if not hasattr(g,'_sup'): g._sup=Sup(g.bV,g.bF,g.bW)
    return g._sup
def junta_w(L):
    k={n for w in L for n in w if w[n]>1e-4}; return {n:np.array([w.get(n,0.) for w in L]) for n in k}
def chapa(g,R,c,cl,barra=None,W=None,lb=.018,e=.010,tom=1.,h=.006,lados=1):
    """placa com espessura: R[i][j] = pontos do lado de fora, c = ponto do lado de dentro; barra = moldura em toda a volta"""
    R=np.asarray(R,float); a,b=R.shape[:2]; c=A(*c); V,F=grade(R); k=F[len(F)//2]; q=V[list(k)]; F=F if np.cross(q[2]-q[0],q[3]-q[1])@(q.mean(0)-c)>0 else [f[::-1] for f in F]
    nn=np.zeros_like(V)
    for f in F:
        q=V[list(f)]; m=np.cross(q[2]-q[0],q[3]-q[1])
        for i in f: nn[i]+=m
    nn/=np.maximum(np.linalg.norm(nn,axis=1,keepdims=True),1e-9); W=W or pesa(g,V.mean(0)); W=W if all(np.isscalar(v) for v in W.values()) else {n:np.ravel(v) for n,v in W.items()}
    g.poe(V,F,cl,W,[tom*(1.05 if (i//(b-1)+i%(b-1))%2 else .95) for i in range(len(F))]); Vi=V-nn*e; g.poe(Vi,[f[::-1] for f in F],cl,W,tom*.5)
    bd=[j for j in range(b)]+[i*b+b-1 for i in range(1,a)]+[(a-1)*b+j for j in range(b-2,-1,-1)]+[i*b for i in range(a-2,0,-1)]; n=len(bd); E=np.vstack([V[bd],Vi[bd]]); fw={k_:(v if np.isscalar(v) else np.r_[v[bd],v[bd]]) for k_,v in W.items()}; fb=[(i,(i+1)%n,(i+1)%n+n,i+n) for i in range(n)]; f=fb[n//3]; q=E[list(f)]; fb=fb if np.cross(q[2]-q[0],q[3]-q[1])@(q.mean(0)-V.mean(0))>0 else [x[::-1] for x in fb]; g.poe(E,fb,barra or cl,fw,.8)
    if barra: moldura(g,V[bd],nn[bd],barra,lb,{k_:(v if np.isscalar(v) else v[bd]) for k_,v in W.items()},h)
    return V,nn
def moldura(g,P,N,cl,lb=.018,W=None,h=.006,fecha=1,tom=1.):
    """friso chanfrado por uma linha fechada, com a normal dada"""
    P,N=np.asarray(P,float),np.asarray(N,float); n=len(P); d=np.array([(P[(i+1)%n]-P[i-1]) if fecha else P[min(i+1,n-1)]-P[max(i-1,0)] for i in range(n)]); d/=np.maximum(np.linalg.norm(d,axis=1,keepdims=True),1e-9); L=np.cross(N,d); L/=np.maximum(np.linalg.norm(L,axis=1,keepdims=True),1e-9); Q=np.stack([P-L*lb/2-N*.006,P-L*lb*.28+N*h,P+L*lb*.28+N*h,P+L*lb/2-N*.006],1); W={k:(v if np.isscalar(v) else np.repeat(v,4)) for k,v in (W or pesa(g,P.mean(0))).items()}
    V,F=grade(Q,1)
    if fecha: F+=[((n-1)*4+j,(n-1)*4+(j+1)%4,(j+1)%4,j) for j in range(4)]
    f=F[1]; q=V[list(f)]; F=F if np.cross(q[2]-q[0],q[3]-q[1])@N[0]>0 else [x[::-1] for x in F]; g.poe(V,F,cl,W,[tom*(.94,1.1,.90,.7)[i%4] for i in range(len(F))])
OSSO_=dict(ante=('lowerarm_','hand_'),braco=('upperarm_','lowerarm_'),canela=('calf_','foot_'),coxa=('thigh_','calf_'))
def no_membro(g,l,parte,t,ang,off,sup=None):
    """ponto em volta de um osso: t 0..1, ang 0 = frente, 90 = lado de fora (braco caido ou perna)"""
    s=1 if l=='l' else -1; a,b=[g.J[x+l] for x in OSSO_[parte]]; d=un(b-a); x=un(A(0,-1,0)-d*(A(0,-1,0)@d)); y=A(0,0,1) if parte in('ante','braco') else A(s,0,0); y=un(y-d*(y@d)); q=x*Co(rad(ang))+y*S(rad(ang)); p=g.c.raio(a+(b-a)*t,q,off,mx=.25)[0]; return p,q
def placa_m(g,l,parte,ts,ws,off,cl,barra=None,ang=0,v0=0.,v1=0.,n=4,lb=.018,W=None,e=.010,tom=1.,abre=0.,h=.006,quina=0.):
    """placa que abraca o membro: ts alturas, ws meia abertura em graus por altura, v0/v1 = bico em cima/embaixo (fracao do osso), off numero ou lista; quina = vinco no meio"""
    a,b=[g.J[x+l] for x in OSSO_[parte]]; R=[]; m=len(ts); of=off if np.ndim(off) else [off]*m
    for i,(t,w) in enumerate(zip(ts,ws)):
        L=[]
        for j in range(n+1): x=-1+2*j/n; tt=t+(v0*(1-abs(x)) if i==0 else v1*(1-abs(x)) if i==m-1 else (v0*(1-i/(m-1))+v1*i/(m-1))*(1-abs(x))*.6); L.append(no_membro(g,l,parte,tt,ang+w*x,of[i]+quina*(1-abs(x))+abre*abs(x))[0])
        R.append(L)
    return chapa(g,R,a+(b-a)*np.mean(ts),cl,barra,W or {OSSO_[parte][0]+l:1.},lb,e,tom,h)
def chifre(g,P,r,cl,W,cl2=None,u2=.7,n=7,aneis=None,m=9,fim=.05,pot=.8,gomos=0,tom=1.):
    """chifre por uma curva; cl2 a partir de u2; aneis = (classe,[u...],folga); gomos = serrilhado"""
    Q,_=curva(np.asarray(P,float),6); Q=Q[np.linspace(0,len(Q)-1,m).round().astype(int)]; u=np.linspace(0,1,m); R=r*np.maximum((1-u)**pot,fim)
    if gomos: R=R*np.where(np.arange(m)%2,1.14,.90)
    V,F=tubo(Q,R,n); cs=[(cl2 if cl2 and (i//n+.5)/(m-1)>u2 else cl) for i in range((m-1)*n)]+[cl,cl2 or cl]; g.poe(V,vira_(V,F),cs,W,[tom*((1.06 if i%2 else .92)) for i in range(len(F))])
    for uu in (aneis[1] if aneis else ()): x=uu*(m-1); i=min(int(x),m-2); p=Q[i]+(Q[i+1]-Q[i])*(x-i); rr=(R[i]+(R[i+1]-R[i])*(x-i))*1.0+aneis[2]; d=un(Q[i+1]-Q[i]); V,F=tubo([p-d*.007,p+d*.007],rr,n); g.poe(V,vira_(V,F),aneis[0],W)
    return Q
def bola(g,o,n,r,cl,W=None,alto=.7,m=8,cl2=None):
    """meia bola facetada (rebite grande, disco)"""
    n=un(n); t=un(np.cross(n,(0,.1,1))); w=np.cross(n,t); R=[[A(*o)+n*h*r*alto+(t*S(a)+w*Co(a))*x*r for a in(TAU*(k+.5)/m for k in range(m))] for h,x in((-.15,1.),(.45,.90),(.85,.55),(1.,.16))]; V,F=grade(R,1); F.append(tuple(range(3*m,4*m))); g.poe(V,vira(V,F,A(*o)-n*.05),cl,W or pesa(g,A(*o)),[1.05 if i%2 else .93 for i in range(len(F))])
def cravo(g,o,n,r,h,cl='aco',W=None,m=5): espinho(g,A(*o)-un(n)*.008,A(*o)+un(n)*h,r,cl,W,m,None,.05)
def estrela(g,o,n,up,k,cl='metal',W=None,gema=None,alt=1.35):
    """estrela de 4 pontas em relevo"""
    X,U,N=eixos_(n,up); o=A(*o); V=[o+(X*S(a)*(1 if i%4==0 or i%4==2 else 1)+U*Co(a)*(alt if i%8 in(0,4) else 1))*k*(1. if i%2==0 else .30) for i,a in enumerate(TAU*q/8 for q in range(8))]; V=np.array(V+[o+N*k*.26]); F=[(i,(i+1)%8,8) for i in range(8)]; F=F if np.cross(V[1]-V[0],V[8]-V[0])@N>0 else [f[::-1] for f in F]; g.poe(V,F,cl,W or pesa(g,o),[1.12 if i%2 else .90 for i in range(8)])
    if gema: joia(g,o+N*k*.16,N,k*.34,W,1.3,gema,cl)
def espiral(g,o,n,up,r,cl,W=None,larg=.012,voltas=1.35,giro=0.,h=.003,sup=None,m=15,off=.002):
    """espiral achatada (faixa), colada em sup se houver"""
    X,U,N=eixos_(n,up); o=A(*o); P=[]; w=[]
    for i in range(m):
        u=i/(m-1); a=giro+u*voltas*TAU; q=o+(X*S(a)+U*Co(a))*r*(1-.80*u)
        if sup: q=sup.raio(q-N*.10,N,off)[0]
        P.append(q); w.append(larg*(.25+.75*S(math.pi*min(1,u*1.25+.10))))
    P=np.array(P); d=np.gradient(P,axis=0); L=np.cross(N,d); L/=np.linalg.norm(L,axis=1,keepdims=True); w=np.array(w)[:,None]; V,F=grade(np.stack([P-L*w/2,P+N*h,P+L*w/2],1)); q=V[list(F[0])]; F=F if np.cross(q[2]-q[0],q[3]-q[1])@N>0 else [f[::-1] for f in F]; g.poe(V,F,cl,W or pesa(g,o))
def tinta(g,l,curvas,cl='tatu'):
    """tatuagem no braco: curvas de (ao longo do braco, em volta a partir da frente para fora, meia largura) em metros, recortadas na pele"""
    a,b=g.J['upperarm_'+l],g.J['lowerarm_'+l]; L=np.linalg.norm(b-a); sp=pele_sup(g)
    for C in curvas:
        C=np.array(C,float); d=np.gradient(C[:,:2],axis=0); n=np.stack([-d[:,1],d[:,0]],1); n/=np.maximum(np.linalg.norm(n,axis=1,keepdims=True),1e-9); R=[]; Wt=[]
        for c,q in zip(C,n):
            r=[]
            for k in(-1,0,1): s,w=c[:2]+q*c[2]*k; an=w/.080; p,_,ww=sp.raio(a+(b-a)*s/L,A(0,-Co(an),S(an)),.0035); r.append(p); Wt.append(ww)
            R.append(r)
        V,F=grade(R); q=V[list(F[len(F)//2])]; m=q.mean(0); F=F if np.cross(q[2]-q[0],q[3]-q[1])@(m-(a+(b-a)*((m-a)@(b-a)/L**2)))>0 else [f[::-1] for f in F]; g.poe(V,F,cl,junta_w(Wt))
def arco(s,w,r,a0,a1,larg,n=9): return [(s+r*Co(rad(a)),w+r*S(rad(a)),larg*(.10+.90*S(math.pi*u)**.8)) for u,a in((i/(n-1),a0+(a1-a0)*i/(n-1)) for i in range(n))]
def caracol(s,w,r,a0,voltas,larg,n=14): return [(s+r*(1-.78*u)*Co(rad(a0)+voltas*TAU*u),w+r*(1-.78*u)*S(rad(a0)+voltas*TAU*u),larg*(.15+.85*S(math.pi*min(1,.12+u)))) for u in np.linspace(0,1,n)]
def tatuagem_(g,ombro=1,l='l'):
    """desenho da arte: caracol no ombro e duas luas no braco"""
    c=[arco(.235,.055,.095,118,238,.0165),arco(.245,.050,.055,112,252,.0125)]
    tinta(g,l,([caracol(.030,.062,.040,-60,1.15,.0115)] if ombro else [])+c)
# ---------------------------------------------------------------- cabeca
class CaraOrc(Cara):
    """rosto do Thrakar: testa pesada, queixo quadrado, nariz largo, boca fechada para baixo"""
    def __init__(s,g,tris=900):
        s.g=g; s.o=g.J['head']; s.k=g.B['cab']; s.raca='orc'; s.fem=0
        V=[Elip((0,.016,.145),(.085,.100,.092),{'head':1},k=.03),
           Loft([(-.020,.180,.064,.06,.072),(-.026,.125,.066,.06,.076),(-.030,.085,.066,.055,.076),(-.033,.045,.067,.05,.074),(-.035,.012,.064,.04,.062),(-.034,-.008,.052,.03,.042)],['head'],k=.03,pot=2.8,cap=.3),
           Elip((.016,-.099,.1185),(.022,.019,.0125),{'head':1},k=.012),Elip((.046,-.084,.128),(.030,.020,.0135),{'head':1},k=.014,yaw=-28),
           Elip((.055,-.070,.080),(.024,.024,.019),{'head':1},k=.022,yaw=-25),Elip((.060,-.014,.024),(.020,.040,.032),{'head':1},k=.025),
           Mem([(0,-.096,.112),(0,-.106,.092),(0,-.116,.074)],[(.011,.010),(.014,.012),(.018,.014)],(0,-1,0),['head'],k=.012,cap=.9),Elip((.018,-.103,.070),(.012,.015,.0105),{'head':1},k=.008),
           Elip((.033,-.112,.1035),(.022,.018,.0115),None,k=.010,tira=1),
           Elip((0,-.090,.050),(.042,.022,.018),{'head':1},k=.018),Elip((0,-.098,.027),(.036,.019,.0125),{'head':1},k=.010),
           Elip((0,-.122,.0425),(.028,.014,.0035),None,k=.006,tira=1),Elip((.033,-.110,.0375),(.014,.016,.0035),None,k=.006,tira=1),
           Elip((0,-.100,.004),(.028,.020,.017),{'head':1},k=.018),Elip((0,-.124,.010),(.004,.010,.014),None,k=.010,tira=1)]
        s.c=CorpoH(V); pe=lambda P:.25+.65*((P[:,1]<-.055)&(P[:,2]>.0)&(P[:,2]<.145)&(np.abs(P[:,0])<.07)); v,F=s.c.malha(.0036,tris,pe,sig=.38,it=6,cache='/home/claude/her6/cache_cara'); s.V,s.F=v,F; s.t=Sup(v,[tuple(f) for f in F])
    def traco(s,pts,cl,off=.0022,n=3,tom=1.):
        """faixa colada no rosto: pts = (x,z,meia largura) vistos de frente; espelha"""
        Q,_=curva(np.array(pts,float),n)
        for e in(-1,1):
            d=np.gradient(Q[:,:2],axis=0); m=np.stack([-d[:,1],d[:,0]],1); m/=np.maximum(np.linalg.norm(m,axis=1,keepdims=True),1e-9); R=[[s.t.raio((e*(x+a*w*k),-.03,z+b*w*k),(0,-1,0),off)[0] for k in(-1,0,1)] for (x,z,w),(a,b) in zip(Q,m)]; V,F=grade(R); q=V[list(F[0])]; F=F if np.cross(q[2]-q[0],q[3]-q[1])[1]<0 else [f[::-1] for f in F]; s.poe(V,F,cl,tom)
    def sup(s,x,z,off=0.,de=(0,0)): return s.t.raio((x,de[0],z),(0,-1,0),off)[0]
def rosto(g,cab='',presa=1,iris=None,pinta=None):
    c=CaraOrc(g); c.pele(labio=None); c.olhos(giro=.20,larg=.0190,alto=.0105,x=.0335,z=.1035); c.traco([(.0065,.1120,.0045),(.022,.1185,.0068),(.044,.1290,.0062),(.062,.1330,.0020)],'cilio',.0026); c.traco([(0,.0430,.0026),(.018,.0418,.0028),(.036,.0355,.0026),(.046,.0285,.0010)],'labio',.0018); c.orelhas(comp=.10)
    for e in(-1,1): q=c.sup(.027*e,.030,-.004); espinho(g,c.m(q-A(0,0,.012)),c.m(q+A(e*.006,-.012,.038)),.0098*c.k,'osso',CABE,6,c.m(q+A(e*.011,-.016,.012)),.10)
    if pinta: pinta(c)
    return c
NO=A(0,.082,.222)          # onde o rabo e amarrado (medida da cabeca)
LINHA=((0,.206),(30,.203),(55,.186),(78,.150),(98,.128),(118,.085),(145,.052),(180,.046))   # contorno do cabelo: angulo a partir da frente -> altura
def puxado(g,c,cl='cabelo',n=6,de=0,ate=180,no=None,larg=.0270,couro=1):
    """cabelo puxado para tras: placas largas do contorno ate o no"""
    no=NO if no is None else no; c0=A(0,.014,.128); L=np.array(LINHA,float); hz=lambda a:np.interp(a,L[:,0],L[:,1]); az=lambda C:np.degrees(np.abs(np.arctan2(C[...,0],-(C[...,1]-.014))))
    if couro: c.calota(cl,lambda C:(C[:,2]>hz(az(C))+.004)&(az(C)>=de-8),.004,.66)
    A_=[0.]+[x for i in range(1,n) for x in(180*i/n,-180*i/n)]+[180.]
    for k,a in enumerate(A_):
        if abs(a)<de or abs(a)>ate: continue
        h=hz(abs(a))-.004+(.009 if k%4 in(1,2) else -.004)*(abs(a)<75); r=.09; P=[]; w=[]; p0=c.t.raio((0,.014,h),(S(rad(a)),-Co(rad(a)),0))[0]; d0=un(p0-c0); d1=un(no-c0); an=math.acos(np.clip(d0@d1,-1,1))
        for u in np.linspace(0,1,7): d=(S((1-u)*an)*d0+S(u*an)*d1)/S(an); P.append(c.t.raio(c0,d,-.0005+.007*S(math.pi*min(1,u*.9+.04))+.005*u)[0])
        t=(.86,1.06,.96)[(k*7)%3]; c.fio(P,larg,.0105,cl,n=7,perfil=(.50,.96,1.06,.96,.74,.48),tom=t)
def coque(g,c,cl='cabelo',amarra='couro',no=None,dirs=None,k=1.,aro=1,W='cab1'):
    """tufo que sai do no: placas largas que abrem para cima e para tras, mais duas que caem na nuca"""
    no=NO if no is None else no; d=un(A(0,.55,.83)); 
    if amarra:
        for i in range(aro): q=no+d*(.004+.016*i); V,F=tubo([q-d*.010,q+d*.010],[.0270-.001*i,.0262-.001*i],8); c.poe(V,vira_(V,F),amarra,.95+.1*(i%2))
    b=no+d*(.012+.016*(aro-1)); T=dirs or ((0,-.35,1.,.135),(-.62,-.10,.92,.125),(.62,-.10,.92,.125),(-.35,.35,1.,.150),(.35,.35,1.,.150),(0,.62,.95,.155),(-.80,.55,.50,.120),(.80,.55,.50,.120),(-.30,.95,.35,.150),(.30,.95,.35,.150),(0,1.05,.0,.140))
    for i,(x,y,z,l) in enumerate(T):
        v=un((x,y,z)); l=l*k; c.fio([b-d*.006+A(x*.010,0,0),b+d*.030*k+v*l*.30,b+d*.026*k+v*l*.72+A(0,.012,-.004),b+d*.012*k+v*l+A(0,.026,-.026-.02*abs(x))],.0285*k**.5,.0165,cl,fora=un(v*.5+A(0,-.2,.5)) if z>.4 else (0,.3,1),n=7,perfil=(.55,.95,1.06,.95,.66,.14),W=W,tom=1.+.05*((i*5)%3-1))
def nuca(g,c,cl='cabelo',L_=.085,n=3):
    for i in range(n): x=(i-(n-1)/2)*.034; p=c.t.raio((x,.03,.075),(0,1,0),.010)[0]; c.fio([p+A(0,-.006,.030),p+A(0,.008,-.005),p+A(x*.1,.012,-.045),p+A(x*.25,.024,-L_)],.024,.013,cl,fora=(0,1,.1),n=6,perfil=(.7,1.,1.,.9,.6,.14),W={'head':.7,'neck_01':.3})
def trancas_(g,c,cl='cabelo',amarra='couro',r=.0195,ini=(.078,-.034,.140)):
    for s,o in((1,'tra_l'),(-1,'tra_r')):
        P=[c.m((ini[0]*s,*ini[1:])),c.m((.093*s,-.052,.070)),c.m((.092*s,-.088,-.020)),c.m((.088*s,-.112,-.118))]; tranca(g,P,r*c.k,cl,lambda u,o=o:{'head':1-sm(u*2.2),o:sm(u*2.2)},8,None); q=P[-1]; V,F=tubo([q+A(0,.002,.016),q-A(0,0,.012)],[.019,.019],7); g.poe(V,vira_(V,F),amarra,{o:1.})
        for d,y in((-1,0),(1,0),(0,-1)): g_=q+A(d*.007,y*.006,-.006); c.fio([(x-c.o)/c.k for x in(g_,g_+A(d*.012,-.002+y*.008,-.030),g_+A(d*.004,-.002,-.075))],.0135,.010,cl,fora=(d*.6,-1,0),n=5,perfil=(.7,1.1,1.,.7,.12),W={o:1.})
def cabelo_base(g,c,rabo=1,trancas=1,topo=1,amarra='couro'):
    if topo: puxado(g,c); coque(g,c,amarra=amarra); nuca(g,c)
    if trancas: trancas_(g,c,amarra=amarra)
# ---------------------------------------------------------------- pernas e pes
def calca(g,z_bota,cl='calca',folga=.014,nu=('pele',),bufa=1.): 
    J=g.J; g.casca(lambda C:(C[:,2]<J['spine_01'][2]-.02)&(C[:,2]>z_bota-.03)&(np.abs(C[:,0])<.34),lambda V:folga+bufa*(.026*np.exp(-((V[:,2]-(z_bota+.09))/.07)**2)+.012*np.exp(-((V[:,2]-J['thigh_l'][2]+.20)/.10)**2)),cl)
PE_Y=(.112,.074,.014,-.050,-.108,-.158,-.190,-.206); PE_L=(.044,.066,.075,.080,.090,.090,.072,.044); PE_A=(.088,.130,.146,.128,.108,.088,.064,.042)
def pe_w(l,y): u=np.clip((-np.asarray(y)-.078)/.05,0,1); return {'foot_'+l:1-u,'ball_'+l:u}
def sapato(g,l,cl,sola='sola',cl2=None,larg=1.,alt=1.,dentes=0,tom=1.):
    """pe de bota largo e redondo. Devolve Sup (peito do pe) para pregar garras e cravos. cl2 = biqueira"""
    s=1 if l=='l' else -1; x0=g.J['foot_'+l][0]; z0=.020; PF=((-1,0),(-1.04,.42),(-.80,.80),(-.34,1),(.34,1),(.80,.80),(1.04,.42),(1,0)); R=[[(x0+s*(.004-.07*min(0,y+.02))+x*w*larg,y,z0+(h*alt-z0)*z) for x,z in PF] for y,w,h in zip(PE_Y,PE_L,PE_A)]; V,F=grade(R); m=len(PE_Y); F=F+[tuple(range(8)),tuple((m-1)*8+j for j in range(8))]; F=vira(V,F,V.mean(0)*A(1,1,0)+A(0,0,.03)); cs=[(cl2 if cl2 and i//7>=4 else cl) for i in range((m-1)*7)]+[cl,cl2 or cl]; g.poe(V,F,cs,pe_w(l,V[:,1]),[tom*(1.05 if (i//7+i)%2 else .94) for i in range(len(F))])
    if sola:
        c=[(r[7][0]+.007 if r[7][0]>r[0][0] else r[7][0]-.007,r[7][1]) for r in R]; c2=[(r[0][0]-.007 if r[7][0]>r[0][0] else r[0][0]+.007,r[0][1]) for r in R]; c=[(c[0][0],c[0][1]+.008)]+c[1:-1]+[(c[-1][0],c[-1][1]-.010)]; c2=[(c2[0][0],c2[0][1]+.008)]+c2[1:-1]+[(c2[-1][0],c2[-1][1]-.010)]; P=c+c2[::-1]; n=len(P); V2=np.array([(x,y,z) for z in(0.,.024) for x,y in P]); g.poe(V2,vira_(V2,[(i,(i+1)%n,(i+1)%n+n,i+n) for i in range(n)]+[tuple(range(n))[::-1],tuple(n+i for i in range(n))]),sola,pe_w(l,V2[:,1]),.95)
        if dentes:
            for i in range(n):
                a,b=A(*P[i],0),A(*P[(i+1)%n],0); L=np.linalg.norm(b-a); k=max(1,int(L/.034)); d=un(b-a); q=un(A(d[1],-d[0],0)); q=q if q@(a-V2[:n].mean(0))>0 else -q
                for j in range(k): p=a+(b-a)*(j+.5)/k; V3,F3=caixa6(p+A(0,0,.011),d*L/k*.30,q*.006,A(0,0,.011)); g.poe(V3,F3,sola,pe_w(l,[p[1]]*8),.66)
    return Sup(V,F)
def no_pe(g,sp,l,dx,y,off=0.):
    """ponto no peito do pe: dx para fora"""
    s=1 if l=='l' else -1; p,_,_=sp.raio((g.J['foot_'+l][0]+s*(.004-.07*min(0,y+.02)+dx),y,.022),(0,0,1),off); return p
def garras(g,sp,l,cl='osso',r=.031,comp=.105,xs=(-.056,0,.056),rebite=None,y=-.140):
    for i,dx in enumerate(xs):
        s=1 if l=='l' else -1; k=1. if i==1 else .90; p=no_pe(g,sp,l,dx,y+abs(dx)*.35,-.014); d=un(A(s*dx*4,-1,0)); W=pe_w(l,[-.2]); W={k_:float(np.ravel(v)[0]) for k_,v in W.items()}; chifre(g,[p-d*.018,p+d*comp*.45*k+A(0,0,.008),p+d*comp*k*.95-A(0,0,p[2]*.62),p+d*comp*k*1.02-A(0,0,p[2]-.006)],r*k,cl,W,m=7,n=7,pot=.62)
        if rebite: bola(g,p+d*.012+A(0,0,r*.92*k),(0,-.3,1),.0085,rebite,W,m=6)
def cano_bota(g,z1,cl,off=.014,tom=1.,bufa=0.):
    g.casca(lambda C:(C[:,2]<z1)&(C[:,2]>.085)&(np.abs(C[:,0])<.34),lambda V:off+bufa*np.exp(-((V[:,2]-.16)/.05)**2),cl,tom)
def descalca(zc,ante=None): 
    """pele que aparece: some com o que fica debaixo de calca e bota"""
    return lambda C:['' if z<zc-.06 and abs(x)<.36 else 'pele' for x,y,z in C]
def faixas(g,l,t0,t1,n,cl='faixa',parte='ante',off=.007):
    a,b=[g.J[x+l] for x in OSSO_[parte]]
    for i in range(n): t=t0+(t1-t0)*(i+.5)/n; volta(g,a+(b-a)*t,b-a,(t1-t0)/n*np.linalg.norm(b-a)*1.25,cl,off+.002*(i%2),.003,10,{OSSO_[parte][0]+l:1.},inc=.006*(1 if i%2 else -1),tom=1.04 if i%2 else .92)
def pelo_volta(g,o,cl,n=14,comp=.075,larg=.040,esp=.016,cai=.8,W=None,off=.014,cam=1,seed=1,tom=1.,inv=0,**k): pelego(g,o,(0,0,1),n,cl,comp,larg,esp,cai,W,off,cam,seed=seed,tom=tom,**k)
def pelego(g,o,d,n,cl,comp=.06,larg=.030,esp=.014,cai=.6,W=None,off=.0,cam=2,x=None,ang=(0,360),mx=.4,seed=1,abre=.5,tom=1.,P=None,N=None):
    """pelo em mechas chatas que se cobrem (duas alturas alternadas): le como franja, nao como dentes. Mesma chamada do roupa.pelego"""
    rg=np.random.default_rng(seed); d=un(d); roda=ang[1]-ang[0]>=359
    if P is None: n=int(n*1.3); x=un(A(0,-1,0)-d*(A(0,-1,0)@d)) if x is None else x; y=np.cross(d,x); T=np.radians(np.linspace(ang[0],ang[1],n,endpoint=not roda)); N=np.array([x*Co(t)+y*S(t) for t in T]); P=g.c.raio(A(*o),N,off,mx=mx)
    P=np.asarray(P); N=np.asarray(N); m=len(P)
    for c in range(cam):
        for i in range(m):
            j=(i+1)%m; meio=c%2 and (j>0 or roda); p=(P[i]+P[j])/2 if meio else P[i]; nn=un(N[i]+N[j]) if meio else un(N[i]); lt=un(np.cross(d,nn)); dd=un(-d*cai+nn*abre*.7+lt*rg.normal(0,.13)+rg.normal(0,.05,3)); q=p+d*(.014+.016*c)-nn*(.006 if i%2 else .002); L=comp*((1.12 if i%2 else .84)+.16*rg.random()); Q,_=curva(np.array([q,q+un(nn*.30+dd)*L*.45,q+un(nn*.02+dd)*L]),2); K,F=mecha(larg*(.95+.2*rg.random()),esp*.75,len(Q),(.85,1.05,.92,.58,.08)); V=veste(K,Q,np.repeat(lt[None],len(Q),0),np.repeat(nn[None],len(Q),0)); t=tom*(1.08 if i%2 else .86)*(.95+.1*rg.random()); g.poe(V,vira_(V,F),cl,W or pesa(g,p),[t*(.94,1.06,1.,.7)[k%4]*(1.04-.16*(k//4)/4) for k in range(len(F)-2)]+[t*.7,t*.9])
# ---------------------------------------------------------------- ombro: modela com o braco caido, depois assenta
GIRO_O=34
def ombro(g,l):
    """quadro da ombreira com o braco caido: o = junta, X = para fora, Z = cima; termine com assenta(g,n0,l)"""
    s=1 if l=='l' else -1; return len(g.V),g.J['upperarm_'+l].copy(),A(s,0,0),{'asa_'+l:1.}
def assenta(g,n0,l,giro=GIRO_O):
    s=1 if l=='l' else -1; M=ry(-giro*s)[:3,:3]; o=g.J['upperarm_'+l]
    for i in range(n0,len(g.V)): g.V[i]=(g.V[i]-o)@M.T+o
def cupula(g,l,r,cl,barra,inc=24,off=(0,0,0),ph=(0,84),n=12,m=3,lb=.022,th=(0,360),tom=1.,bico=0.,W=None,quina=1.):
    """calota fechada em volta (nao mostra o avesso). Devolve q(f,t,folga) = ponto na casca (f graus do topo; t 0 fora, -90 frente, 90 costas), eixos e centro"""
    s=1 if l=='l' else -1; a=rad(inc); Z=A(s*S(a),0,Co(a)); X=A(s*Co(a),0,-S(a)); Y=A(0,1,0); o=g.J['upperarm_'+l]+A(*off)*A(s,1,1); R=casco(g,o,(X,Y,Z),r,None,cl,barra,th,ph,n,m,.010,lb,tom,bico,W or {'asa_'+l:1.},quina)
    def q(f,t,k=0.): v=X*Co(rad(t))*S(rad(f))*r[0]+Y*S(rad(t))*S(rad(f))*r[1]+Z*Co(rad(f))*r[2]; return o+v+un(v)*k
    q.sup=Sup(*grade(R)); return q,o,X,Z
# ---------------------------------------------------------------- tronco
def faixa_t(g,pts,cl,larg=.016,off=.016,h=.006,n=5,espelha=0,W=None):
    """friso colado no tronco pelos pontos dados"""
    for e in((1,-1) if espelha else (1,)): P=[A(*p)*A(e,1,1) for p in pts]; correia(g,P,larg,cl,h,off,n,W)
def colar(g,cl='osso',n=9,comp=.060,z=.118,larg=.5,fio='couro2',r=.0135):
    J=g.J; z=J['spine_03'][2]+z; volta(g,A(0,0,z),(0,-.35,1),.012,fio,.006,.006,14)
    for i in range(n): u=(i-(n-1)/2)/((n-1)/2); a=rad(54*u); p=g.c.raio(A(0,0,z-.018),A(S(a),-Co(a),-.22),.010)[0]; l=comp*(1-.35*abs(u)); espinho(g,p+A(0,0,.010),p+A(S(a)*.016,-.022,-l),r*(1-.2*abs(u)),cl,None,5,p+A(0,-.018,-l*.35),.10)
def tira_pe(g,sp,l,y,cl,larg=.024,dy=.0,h=.008):
    """correia por cima do peito do pe"""
    P=np.array([no_pe(g,sp,l,dx,y-dy*(1-abs(dx)/.07),.002) for dx in(-.074,-.058,-.030,0,.030,.058,.074)]); friso(g,P,P.mean(0)-A(0,0,.09),cl,larg,{k:float(np.ravel(v)[0]) for k,v in pe_w(l,[y]).items()},h=h)
def gola(g,cl,barra=None,z=.165,abre=0.):
    """gola rigida em volta do pescoco: fecha a armadura em cima (anel proprio; raio nao serve, acha o ombro)"""
    c=A(0,.012,g.J['spine_03'][2]+z); T=np.linspace(0,TAU,15)[:-1]; W={'spine_03':.75,'neck_01':.25}; an=lambda rx_,ry_,h:[c+A(rx_*S(t),-ry_*Co(t),h-.034*Co(t)) for t in T]
    V,F=grade([an(.178+abre,.160+abre,-.050),an(.158+abre,.146+abre,-.006),an(.130+abre,.124+abre,.044)],1); F=F if np.cross(V[F[0][1]]-V[F[0][0]],V[F[0][2]]-V[F[0][0]])@(V[F[0][0]]-c)>0 else [f[::-1] for f in F]; g.poe(V,F,cl,W,[1.05 if i%2 else .93 for i in range(len(F))]); Vi=c+(V-c)*A(.93,.93,1); g.poe(Vi,[f[::-1] for f in F],cl,W,.5)
    P=np.array(an(.127+abre,.121+abre,.046)); moldura(g,P,np.array([un((p-c)*A(1,1,0)+A(0,0,.10)) for p in P]),barra or cl,.022,W,.008)
def greva_atras(g,l,cl,barra,t0=.28,t1=.84,off=.020): cano(g,l,'canela',t0,t1,off,cl,barra,.016,abre=.006)
import roupa as _ro
def saia(g,z0,comp,cl,*a,coxa=.9,**k):
    """saia do roupa.py com a frente presa mais cedo a coxa (perna erguida nao fura o pano)"""
    n0=len(g.W); R,W=_ro.saia(g,z0,comp,cl,*a,coxa=coxa,**k); cm=.24
    for i in range(n0,len(g.W)):
        V=g.V[i]; e=sm(np.clip((z0-V[:,2]+.02)/cm,0,1)*1.35); x=np.arctan2(V[:,0],-V[:,1]); le=np.clip(.5+np.clip(np.sin(x)*1.5,-1,1)*.9,0,1); fr,tr=np.clip(np.cos(x),0,1),np.clip(-np.cos(x),0,1); es,di=np.clip(np.sin(x),0,1),np.clip(-np.sin(x),0,1); s=fr+tr+es+di; cx=(.97*(1-.55*tr))*e; m=e-cx
        g.W[i]={'pelvis':1-e,'thigh_l':cx*le,'thigh_r':cx*(1-le),'saiaF':m*fr/s,'saiaT':m*tr/s,'saiaE':m*es/s,'saiaD':m*di/s}
    return R,{q:np.ravel(v)[:R.shape[0]*R.shape[1]] for q,v in g.W[n0].items()}
# ================================================================ armas (gume para +x)
AR={'arma':1.}
def espiral2(g,c,r,cl,y,larg=.014,giro=0.,voltas=1.35):
    for s in(-1,1): espiral(g,(c[0],y*s,c[1]),(0,s,0),(0,0,1),r,cl,AR,larg,voltas,giro*s)
def risca_lamina(g,pts,cl,y,larg=.018):
    """veio colado nas duas faces da lamina: pts (x,z) e larguras opcionais (x,z,l)"""
    for s in(-1,1):
        P=np.array([(p[0],y*s,p[1]) for p in pts]); l=np.array([(p[2] if len(p)>2 else larg)/2 for p in pts])[:,None]; d=np.gradient(P,axis=0); L=np.cross(A(0,s,0),d); L/=np.linalg.norm(L,axis=1,keepdims=True); V,F=grade(np.stack([P-L*l,P+A(0,s*.003,0),P+L*l],1)); q=V[list(F[0])]; F=F if np.cross(q[2]-q[0],q[3]-q[1])[1]*s>0 else [f[::-1] for f in F]; g.poe(V,F,cl,AR)
def cutelo(g):
    """cutelo de osso e pedra (arma inicial), duas maos"""
    cabo(g,-.34,.24,.021,'couro2',voltas=('couro',-.28,.16,8)); V,F=tubo([(0,0,-.42),(0,0,-.40),(0,0,-.345),(0,0,-.325)],[.022,.040,.038,.024],7); g.poe(V,vira_(V,F),'osso',AR)
    lamina(g,[(-.030,.26),(-.030,.50),(-.030,.75),(-.030,.98),(-.030,1.12),(.035,1.20),(.200,1.43)],[(.125,.25),(.150,.48),(.140,.72),(.155,.94),(.205,1.02),(.225,1.20),(.215,1.425)],.021,'lasca','pedra',lf=.74)
    for z,w in((.37,.143),(.60,.147),(.83,.150)): V,F=caixa6((w,0,z),(.016,0,.014),(0,.011,0),(-.010,0,.020)); g.poe(V,F,'lasca',AR,.9)
    V,F=tubo([(-.050,0,.22),(-.060,0,.45),(-.052,0,.80),(-.046,0,1.08)],[.033,.030,.029,.020],7); g.poe(V,vira_(V,F),'osso',AR,[1.05 if i%2 else .9 for i in range(len(F))])
    for z in(.30,.350,.60,.635,.90,.935,1.02): k=z<.4; V,F=caixa6((.012+.018*k,0,z),(.086+.036*k,0,.012*(1 if z<.33 or not k else -1)),(0,.033,0),(0,0,.0145)); g.poe(V,F,'couro',AR,1.06 if int(z*200)%2 else .88)
    for z,h in((.72,.085),(.80,.080),(.985,.075)): chifre(g,[(-.060,0,z),(-.060-h*.75,0,z+.012),(-.060-h,0,z-.045)],.019,'osso',AR,m=6,n=6)
    for s in(-1,1): chifre(g,[(0,0,.225),(.085*s,0,.235),(.150*s,0,.310),(.145*s,0,.400)],.034,'osso',AR,m=7,n=7)
    espiral2(g,(.118,1.16),.056,'ouro',.0235,.017,giro=.6)
def espadao_carmesim(g,cabo_='couro',cl='pedra',fio='aco',runa='runa',guarda='ferro'):
    cabo(g,-.30,.20,.021,cabo_,voltas=('couro2',-.26,.14,9)); V,F=tubo([(0,0,-.37),(0,0,-.30)],[.020,.030],7); g.poe(V,vira_(V,F),guarda,AR)
    for s in(-1,1): chifre(g,[(0,0,-.365),(.045*s,0,-.378),(.076*s,0,-.415),(.066*s,0,-.475)],.022,'osso',AR,m=7,n=6)
    V,F=caixa6((0,0,.215),(.118,0,0),(0,.036,0),(0,0,.040)); g.poe(V,F,guarda,AR); V,F=caixa6((0,0,.215),(.070,0,0),(0,.042,0),(0,0,.018)); g.poe(V,F,runa,AR)
    for s in(-1,1): chifre(g,[(.095*s,0,.215),(.165*s,0,.225),(.215*s,0,.165),(.205*s,0,.085)],.034,'osso',AR,m=8,n=7)
    zs=[.245,.35,.42,.53,.60,.71,.78,.88,.95,1.08,1.34]; w=[.100,.140,.112,.136,.108,.130,.104,.122,.096,.088,.004]
    for s in(-1,1): lamina(g,[(s*x,z) for x,z in zip(w,zs)],[(0,z) for z in zs],.018,cl,fio,lf=.30)
    risca_lamina(g,[(0,.28,.006),(-.012,.36,.030),(.026,.46,.034),(-.022,.57,.036),(.020,.68,.034),(.012,.76,.026)],runa,.0195); espiral2(g,(-.002,.815),.050,runa,.0195,.022,giro=1.2); risca_lamina(g,[(.006,.92,.004),(-.008,.98,.024),(.006,1.10,.004)],runa,.0190)
# ================================================================ skins
def base_(cortes_z,zb,cache='orc',manga_=None):
    """corpo com os cortes de roupa"""
    g=Gente(RACA,cache=cache,cortes=[alt(z) for z in cortes_z]+([perna(zb)] if zb else [])+braco(juntas(RACA)['hand_l'][0]-.02)+(braco(manga_) if manga_ else [])); return g,g.J
def thr0():
    J=juntas(RACA); zb=.315; zc=J['spine_01'][2]+.02; g,J=base_([zc],zb); s3=J['spine_03'][2]
    g.nu(descalca(zc)); tatuagem_(g); c=rosto(g); cabelo_base(g,c); [mao(g,l) for l in 'lr']; calca(g,zb); cano_bota(g,zb,'bota',.016)
    for l in 'lr':
        sp=sapato(g,l,'bota',dentes=1); a,b=J['calf_'+l],J['foot_'+l]; tira_pe(g,sp,l,-.045,'tira',.026,.03); tira_pe(g,sp,l,-.105,'tira',.022,-.03)
        for i,t in enumerate((.46,.58,.70)): volta(g,a+(b-a)*t,(0,0,1),.018,'tira',.006,.020,10,{'calf_'+l:1.},inc=.020*(1 if i%2 else -1))
        pelo_volta(g,a+(b-a)*.44,'peles',13,.085,.040,.018,.9,{'calf_'+l:1.},.020,1,3); pelo_volta(g,a+(b-a)*.80,'peles',11,.070,.036,.016,1.,{'calf_'+l:1.},.022,1,4); faixas(g,l,.55,.98,5)
    rg=np.random.default_rng(5); cm=[.22+.13*(i%2)+.06*rg.random() for i in range(40)]
    for k,(of,ab,tm,ks) in enumerate(((.016,.085,.78,7),(.026,.115,1.,0))): saia(g,zc-.03,lambda a,ks=ks,k=k:cm[(int(round(a/15))+ks)%24]+(.09 if abs(a-180)>150 else 0)-(.03*k),'saiote',None,abre=ab,n=24,m=4,off=of,tom=tm,pregas=.006,coxa=.80)
    for dz,o,i in((.014,.022,.006),(-.018,.026,-.010),(-.050,.026,.004)): cinto(g,zc+dz,.038,'corda',.012,o,18,i)
    q=noC(g,centro(g,zc-.014),(.18,-1,0),.034); bola(g,q,(.18,-1,0),.036,'corda',alto=.8); tabardo(g,zc-.02,.055,.072,.22,'corda',None,x0=q[0],off=.046,m=4,ponta=-.02); tabardo(g,zc-.02,.045,.055,.14,'corda',None,x0=q[0]-.045,off=.042,m=3,ponta=-.02,tom=.85)
    correia(g,[(-.22,-.10,s3+.115),(-.07,-.16,s3+.03),(.06,-.15,s3-.08),(.17,-.06,s3-.17),(.14,.08,s3-.18),(0,.13,s3-.06),(-.16,.10,s3+.10)],.066,'couro',.011,.008); p=noC(g,centro(g,s3-.075),(.45,-1,0),.022)
    for e in(-1,1): V,F=caixa6(p,A(.026,.006,.026*e),A(.004,-.010,0),A(-.007*e,0,.007)); g.poe(V,F,'corda')
    n0,o,X,W=ombro(g,'r'); k,o,X,Z=cupula(g,'r',(.152,.150,.098),'couro','couro2',26,(-.012,0,.018),(0,86),n=10); tt=np.linspace(0,360,15)[:-1]; pelego(g,None,A(0,0,1),0,'peles',.085,.046,.018,.9,W,P=[k(84,t,-.004) for t in tt],N=[un((k(84,t)-o)*A(1,1,0)) for t in tt],cam=1,seed=6)
    d=un(k(52,-38)-o); espiral(g,k(52,-38),d,(0,0,1),.066,'tatu2',W,.030,sup=k.sup); assenta(g,n0,'r'); 
    cutelo(g)
    return g,dict(BASE,**PELE,calca=(92,56,40),bota=(122,62,38),tira=(186,122,62),peles=(196,146,84),faixa=(222,204,176),saiote=(176,30,36),corda=(196,148,82),pedra=(66,68,78),lasca=(176,180,190),ouro=(232,160,64),tatu2=(238,176,96)),dict(metal=.8,lasca=.35),{}
def placa_ombro(g,l,cl='verm',barra='ferro',r=(.175,.165,.130),inc=30,camadas=2,off=(-.005,0,.020),lb=.030,desce=.055,ph=82):
    """ombreira em laminas: a de cima por cima. devolve k(f,t,folga) da de cima"""
    for i in range(camadas-1,-1,-1): k,o,X,Z=cupula(g,l,A(*r)*(1-.05*i),cl,barra,inc+10*i,A(*off)+A(desce*i*.7,0,-desce*i),(0,ph),n=10,m=3,lb=lb*(1-.1*i),tom=1-.06*i,quina=.82)
    return k,o,X,Z
def luva_dorso(g,l,cl,barra,gema=None): s=1 if l=='l' else -1; h=g.J['hand_'+l]; placa(g,h+A(s*.085,-.004,.040),(0,0,1),(s,0,0),.036,.034,cl,barra,CHAPA,.010,{'hand_'+l:1.}); gema and cravo(g,h+A(s*.085,-.004,.050),(0,0,1),.014,.022,gema,{'hand_'+l:1.})
def thrc():
    J=juntas(RACA); zc=J['spine_01'][2]+.02; zb=J['calf_l'][2]+.02; zg=J['spine_03'][2]+.170; g,J=base_([zc,zg],zb); s3=J['spine_03'][2]; s2=J['spine_02'][2]
    g.nu(lambda C:['' if (z<zc-.06 and abs(x)<.36) or abs(x)>J['hand_l'][0]+.01 else 'pele' for x,y,z in C]); tatuagem_(g); c=rosto(g); trancas_(g,c); nuca(g,c,L_=.07)
    g.casca(lambda C:(C[:,2]<zg)&(C[:,2]>zc-.04)&(np.abs(C[:,0])<J['upperarm_l'][0]-.015),.010,'colete')
    for s in(-1,1): correia(g,[(.19*s,-.10,s3+.10),(.10*s,-.16,s3+.02),(-.02*s,-.16,s2+.05),(-.14*s,-.10,s2-.05),(-.17*s,.06,s2-.05),(0,.14,s3-.03),(.16*s,.11,s3+.10)],.052,'couro',.010,.012,8)
    q=noC(g,centro(g,s3-.055),(0,-1,0),.024); placa(g,q,(0,-1,0),(0,0,1),.060,.066,'couro2','ferro',LOSANGO,.014); colar(g,comp=.066,z=.150); gola(g,'couro2')
    calca(g,zb,'calca')
    for an,cp in((-58,.21),(58,.21),(-112,.21),(112,.21),(180,.23)):
        R,W=saia(g,zc-.045,cp,'couro','ferro',.018,.062,(an-25,an+25),6,3,.036,pregas=0.,coxa=.75); D=np.array([(S(rad(a)),-Co(rad(a)),0) for a in np.linspace(an-25,an+25,len(R[-1]))]); pelego(g,None,A(0,0,1),0,'pelo',.085,.048,.018,.95,None,P=R[-1]-D*.008,N=D,cam=1,ang=(0,50),seed=an%7)
    tabardo(g,zc-.06,.095,.085,.32,'couro2','couro',ponta=.040,off=.040)
    cinto(g,zc-.014,.080,'couro2',.014,.016); cinto(g,zc+.034,.024,'couro',.016,.018); pelo_volta(g,centro(g,zc-.045),'pelo',16,.080,.050,.018,.9,None,.022,1,2); pelo_volta(g,centro(g,zc+.055),'pelo',16,.050,.046,.016,-.6,None,.010,1,5)
    o=noC(g,centro(g,zc-.010),(0,-1,0),.038); placa(g,o+A(0,0,.030),(0,-1,0),(0,0,1),.105,.060,'verm','ferro',CHAPA,.016); caveira(g,o+A(0,-.024,-.012),(0,-1,.1),(0,0,1),.064)
    for s in(-1,1): pelego(g,None,A(0,0,1),0,'pelo',.14,.050,.020,1.,{'pelvis':.6,'tab1':.4},P=[o+A(.030*s,-.020,-.050)],N=[A(0,-1,0)],cam=1,ang=(0,10),seed=3,abre=.1)
    for l in 'lr':
        cano(g,l,'ante',.34,.98,.014,'verm','ferro',.030,abre=.012); a,b=J['lowerarm_'+l],J['hand_'+l]
        for t in(.66,):
            for an in(-20,30,80,130): p,d=no_membro(g,l,'ante',t,an,.016); cravo(g,p,d,.026,.026,'aco',{'lowerarm_'+l:1.},4)
        mao(g,l,'punho','luva'); luva_dorso(g,l,'couro2','ferro','aco')
    n0,o,X,W=ombro(g,'l'); k,o,X,Z=placa_ombro(g,'l'); 
    for t in(-62,-20,62): a=k(56,t); cravo(g,a,a-o,.022,.028,'aco',W,4)
    a=k(20,-10); chifre(g,[a-Z*.01,a+Z*.07+X*.004,a+Z*.14-X*.004,a+Z*.17-X*.030],.036,'osso',W); a=k(56,8); chifre(g,[a-X*.02,a+X*.065,a+X*.135+A(0,0,.045),a+X*.155+A(0,0,.120)],.042,'osso',W); assenta(g,n0,'l')
    n0,o,X,W=ombro(g,'r'); k,o,X,Z=placa_ombro(g,'r','couro','ferro',(.160,.150,.120)); tt=np.linspace(0,360,13)[:-1]
    for f,cp in((50,.10),(26,.09)): pelego(g,None,A(0,0,1),0,'pelo',cp,.056,.020,.8,W,P=[k(f,t,.002) for t in tt],N=[un(k(f,t)-o) for t in tt],cam=1,seed=8)
    for t,f in((-60,42),(0,22),(60,42)): a=k(f,t); cravo(g,a,a-o+A(0,0,.05),.032,.110,'aco',W,6)
    a=k(64,-70); chifre(g,[a,a+A(0,-.045,-.01),a+A(0,-.055,-.07),a+A(0,-.035,-.13)],.030,'osso',W); assenta(g,n0,'r')
    for l in 'lr': greva_chifre(g,l); greva_atras(g,l,'verm','ferro'); sp=sapato(g,l,'ferro','ferro2',dentes=0); cravos_pe(g,sp,l)
    g.casca(lambda C:(C[:,2]<zb)&(C[:,2]>.10)&(np.abs(C[:,0])<.34),.010,'couro2')
    elmo(g,c); espadao_carmesim(g)
    return g,dict(BASE,**PELE,colete=(74,58,50),calca=(70,54,48),verm=(158,22,34),ferro=(148,142,146),ferro2=(112,106,112),aco=(206,204,210),luva=(112,44,38),pedra=(64,58,62),runa=(236,44,32),pelo=(232,216,178)),dict(METAL,verm=.35,ferro=.75,ferro2=.7,pedra=.3),dict(runa=.9)
def cravos_pe(g,sp,l,cl='aco',L=((0,-.175,.075),(.046,-.140,.062),(-.046,-.140,.062),(0,-.110,.088),(.062,-.080,.05),(-.062,-.080,.05))):
    s=1 if l=='l' else -1
    for dx,y,h in L: p=no_pe(g,sp,l,dx,y); cravo(g,p,A(s*dx*6,(y+.11)*6,1.),.023,h,cl,{k:float(np.ravel(v)[0]) for k,v in pe_w(l,[y]).items()},5)
def joelheira(g,l,cl,barra,r=(.110,.104,.090),W=None,lb=.022,ph=82):
    """concha redonda no joelho"""
    k=g.J['calf_'+l]; W=W or {'calf_'+l:.6,'thigh_'+l:.4}; casco(g,k+A(0,-.026,.004),((0,0,1),(1,0,0),(0,-1,0)),r,None,cl,barra,(0,360),(0,ph),10,3,.008,lb,W=W); return k+A(0,-.026-r[2],.004),W
def greva_chifre(g,l):
    placa_m(g,l,'canela',(.20,.40,.62,.86),(74,70,64,72),(.034,.026,.024,.030),'verm','ferro',0,v0=-.05,v1=.06,lb=.030,quina=.010); p,W=joelheira(g,l,'verm','ferro',lb=.028)
    chifre(g,[p+A(0,.012,-.008),p+A(0,-.045,-.004),p+A(0,-.075,.045),p+A(0,-.066,.125)],.038,'osso',W); q,d=no_membro(g,l,'canela',.56,0,.036); cravo(g,q,d,.018,.020,'aco',{'calf_'+l:1.},4)
def elmo(g,c,cl='verm',barra='ferro',chifres=1):
    """elmo aberto carmesim com chifres e penacho"""
    k=c.k; casco(g,c.m((0,.014,.128)),((0,-1,0),(1,0,0),(0,0,1)),(.126*k,.112*k,.124*k),None,cl,barra,(0,360),(0,80),14,4,.006,.026*k,W=CABE)
    R=[[c.m((.1135*S(rad(a)),.014+.1255*-Co(rad(a)),z)) for a in np.linspace(118,242,7)] for z in(.140,.095,.045)]; chapa(g,R,c.m((0,0,.10)),cl,barra,CABE,.020*k,.008)
    for s in(-1,1):
        R=[[c.m((.106*s,-.030,.140)),c.m((.094*s,-.080,.138))],[c.m((.103*s,-.032,.085)),c.m((.092*s,-.082,.078))],[c.m((.095*s,-.034,.035)),c.m((.088*s,-.070,.022))]]; chapa(g,R,c.m((0,0,.08)),barra,barra,CABE,.014*k,.008)
        if chifres: V,F=tubo([c.m((.088*s,.012,.168)),c.m((.130*s,.012,.172))],[.040*k,.036*k],8); g.poe(V,vira_(V,F),'couro2',CABE); chifre(g,[c.m((x*s,y,z)) for x,y,z in((.120,.012,.170),(.190,.006,.178),(.238,-.004,.245),(.205,-.012,.335))],.038*k,'osso',CABE,n=8,m=10)
    V=np.array([c.m(p) for p in((0,-.142,.245),(-.040,-.122,.190),(0,-.130,.085),(.040,-.122,.190),(0,-.158,.178))]); g.poe(V,[(0,1,4),(1,2,4),(2,3,4),(3,0,4)],'aco',CABE,[1.05,.9,.8,1.])
    if chifres:
        no=A(0,.040,.245); d=un(A(0,.25,1)); coque(g,c,no=no,aro=2,k=1.35,dirs=((0,-.30,1.,.10),(-.55,.0,1.,.11),(.55,.0,1.,.11),(-.30,.60,.95,.16),(.30,.60,.95,.16),(0,.95,.70,.20),(-.55,.95,.45,.19),(.55,.95,.45,.19),(-.25,1.15,.15,.24),(.25,1.15,.15,.24),(0,1.1,-.05,.28)))
def cabeca_fera(g,o,n,up,k,W,cl='ferro',cl2='ferro2',boca='boca',olho='olho_f',orelha=1,presa='osso',presas=0,abre=.30):
    """cabeca de lobo/fera em blocos: k = meia largura. presas>0 = dois colmilhos grandes curvos"""
    X,U,N=eixos_(n,up); o=A(*o); q=lambda x,y,z:o+(X*x+U*y+N*z)*k; PF=((-1.,-.25),(-.92,.35),(-.45,.85),(.45,.85),(.92,.35),(1.,-.25),(.55,-.55),(-.55,-.55))
    R=[[q(x*w,c+y*h,z) for x,y in PF] for w,h,c,z in((.95,.95,.10,-.35),(1.05,1.,.10,.10),(.88,.80,.08,.55),(.50,.46,-.06,.80),(.42,.38,-.14,1.20),(.26,.24,-.16,1.38))]; V,F=grade(R,1); m=len(R); F=vira_(V,F+[tuple(range(8))[::-1],tuple((m-1)*8+j for j in range(8))]); g.poe(V,F,[(cl2 if i//8>=5 or i%8 in(5,6,7) else cl) for i in range(len(F)-2)]+[cl,cl2],W,[1.06 if i%2 else .92 for i in range(len(F))])
    a=abre; R=[[q(x*w,-.42+y*h-a*z*.9,z) for x,y in((-1,.3),(1,.3),(.7,-.6),(-.7,-.6))] for w,h,z in((.70,.40,.0),(.50,.34,.55),(.30,.26,1.12))]; V,F=grade(R,1); g.poe(V,vira_(V,F+[(3,2,1,0),(8,9,10,11)]),[cl]*8+[cl,cl],W,.9); V,F=caixa6(q(0,-.34-a*.25,.45),X*.42*k,(N-U*a*.9)*.50*k,U*.10*k); g.poe(V,F,boca,W)
    for s in(-1,1):
        V=np.array([q(s*.78,.16,.50),q(s*.46,.10,.72),q(s*.36,.28,.72),q(s*.66,.42,.54),q(s*.56,.24,.70)]); F=[(0,1,4),(1,2,4),(2,3,4),(3,0,4)]; F=F if np.cross(V[1]-V[0],V[4]-V[0])@(N+X*s*.5)>0 else [f[::-1] for f in F]; g.poe(V+N*.06*k+X*s*.05*k,F,olho,W); b=[q(s*.95,.46,.48),q(s*.34,.20,.86),q(s*.30,.44,.80),q(s*.85,.72,.40)]; V=np.array(b+[x-N*.25*k for x in b]); g.poe(V,vira_(V,[(0,1,2,3),(7,6,5,4),(0,4,5,1),(1,5,6,2),(2,6,7,3),(3,7,4,0)]),cl,W,1.1)
        if orelha: espinho(g,q(s*.62,.70,.05),q(s*.95,1.95,-.20),.40*k,cl,W,4,q(s*.95,1.25,.0),.05)
        for z,l_ in((1.12,.34),(.72,.24)): espinho(g,q(s*.28,-.28,z),q(s*.28,-.28-l_,z+.05),.085*k,presa,W,4,None,.1)
        espinho(g,q(s*.20,-.50-a*.7,1.0),q(s*.22,-.20-a*.6,1.05),.07*k,presa,W,4,None,.1)
        if presas: chifre(g,[q(s*.55,-.30,.45),q(s*1.25,-.55,.85),q(s*1.65*presas,.05,1.30),q(s*1.50*presas,.75,1.35)],.30*k,presa,W,n=6,m=8)
    V,F=caixa6(q(0,.02,1.38),X*.16*k,U*.10*k,N*.10*k); g.poe(V,F,'pupila',W)
def penduricalho(g,p,W,tipo,cl='osso',fio='couro2'):
    """caveira ou osso pendurado num fio"""
    p=A(*p); V,F=tubo([p,p-A(0,0,.055)],.006,4); g.poe(V,vira_(V,F),fio,W); q=p-A(0,0,.085)
    if tipo=='osso': ossinho(g,q+A(0,0,.03),q-A(0,0,.16),.017,W,cl)
    else:
        caveira(g,q,(0,-1,0),(0,0,1),.036,cl,W)
        if tipo=='dupla': V,F=tubo([q-A(0,0,.03),q-A(0,0,.07)],.006,4); g.poe(V,vira_(V,F),fio,W); caveira(g,q-A(0,0,.090),(0,-1,0),(0,0,1),.032,cl,W)
def tasseta(g,l,ang,ts,ws,cl,barra,off=.040,lb=.022,v1=.04,v0=0.,W=None,quina=.008,tom=1.): return placa_m(g,l,'coxa',ts,ws,off,cl,barra,ang,v0=v0,v1=v1,lb=lb,W=W or {'thigh_'+l:.62,'pelvis':.38},quina=quina,tom=tom)
def malha_(g,cond,cl='malha',off=.012): g.casca(cond,off,cl)
def manga(g,l,x1,cl='malha',off=.012,cb=None): s=1 if l=='l' else -1; J=g.J; g.casca(lambda C:(C[:,0]*s>J['upperarm_l'][0]-.045)&(C[:,0]*s<x1),off,cl,cb=cb)
def tronco_(g,zc,zg,cl,off=.014): g.casca(lambda C:(C[:,2]<zg)&(C[:,2]>zc-.05)&(np.abs(C[:,0])<g.J['upperarm_l'][0]-.010),off,cl)
def manopla(g,l,cl='ferro',barra='ferro2'):
    mao(g,l,'punho',cl); s=1 if l=='l' else -1; h=g.J['hand_'+l]; W={'hand_'+l:1.}; placa(g,h+A(s*.085,-.004,.036),(0,0,1),(s,0,0),.050,.050,cl,barra,CHAPA,.012,W)
    for y in(-.045,-.015,.015,.045): V,F=caixa6(h+A(s*.155,y*1.0,-.010),A(s*.014,0,-.010),A(0,.0125,0),A(.012*s,0,.014)); g.poe(V,F,cl,W,1.08 if y in(-.045,.015) else .92)
# ---------------------------------------------------------------- ossos
def glaive_osso(g):
    """foice-cutelo de osso: cabo comprido, lamina curva de pedra com dorso de osso e ponta vermelha"""
    cabo(g,-.40,.28,.022,'couro2',voltas=('couro',-.06,.06,4)); W=AR
    for z,cl,r,h in((-.34,'osso',.036,.016),(-.31,'osso',.040,.016),(.085,'ferro',.030,.016),(.115,'ferro2',.033,.012),(-.085,'ferro',.030,.016)): V,F=tubo([(0,0,z-h),(0,0,z+h)],r,8); g.poe(V,vira_(V,F),cl,W)
    V,F=tubo([(0,0,-.28),(0,0,-.26),(0,0,-.13),(0,0,-.11)],[.030,.037,.037,.030],7); g.poe(V,vira_(V,F),'osso',W,[1.05 if i%2 else .9 for i in range(len(F))])
    for z in(-.24,-.195,-.15):
        for a in(0,90,180,270): d=A(Co(rad(a)),S(rad(a)),0); cravo(g,d*.034+A(0,0,z),d,.014,.018,'osso',W,4)
    chifre(g,[(0,0,-.355),(-.004,0,-.42),(.030,0,-.50),(.085,0,-.545)],.034,'osso',W,'laranja',.35,m=8)
    zf=[.20,.36,.55,.75,.95,1.12,1.27,1.37]; f=[-.025,-.028,-.035,-.055,-.095,-.155,-.235,-.315]; b=[.235,.262,.262,.235,.180,.095,-.045,-.300]; zb=[.08,.26,.50,.73,.96,1.14,1.29,1.375]; i=5; e=.020; lamina(g,list(zip(f[:i+1],zf)),list(zip(b[:i+1],zb)),e,'pedra','pedra',lf=.60); lamina(g,list(zip(f[i:],zf[i:])),list(zip(b[i:],zb[i:])),e*.9,'rubro','rubro',lf=.6)
    for s in(-1,1): risca_lamina(g,[(b[j]-.030*(1-j*.10),zb[j]+.004*(j<2),.050*(1-j*.09)) for j in range(7)],'lasca',.0125) if s>0 else None
    V,F=tubo([(-.028,0,.16),(-.036,0,.20),(-.044,0,.50),(-.066,0,.76),(-.100,0,.94)],[.034,.044,.044,.038,.020],7); g.poe(V,vira_(V,F),'osso',W,[1.05 if i%2 else .9 for i in range(len(F))])
    for z,x in((.26,-.038),(.40,-.041),(.54,-.046),(.68,-.056)):
        for s in(-1,1): bola(g,(x,.042*s,z),(0,s,0),.016,'ferro',W,m=6)
        espinho(g,(x-.025,0,z+.06),(x-.088,0,z+.085),.026,'osso',W,5,None,.1)
def thro():
    J=juntas(RACA); zb=.335; zc=J['spine_01'][2]+.02; g,J=base_([zc],zb); s3=J['spine_03'][2]
    g.nu(descalca(zc)); tatuagem_(g,0); c=rosto(g); puxado(g,c,de=85); nuca(g,c,L_=.12); trancas_(g,c); coque(g,c,amarra='couro2',k=1.05); [mao(g,l) for l in 'lr']; mascara_osso(g,c); calca(g,zb,bufa=1.2); cano_bota(g,zb,'bota',.020,bufa=.008)
    for l in 'lr':
        s=1 if l=='l' else -1; sp=sapato(g,l,'bota',dentes=0); garras(g,sp,l,r=.040,comp=.115,rebite='ferro2'); a,b=J['calf_'+l],J['foot_'+l]
        for t in(.58,.76):
            volta(g,a+(b-a)*t,(0,0,1),.034,'couro',.010,.022,12,{'calf_'+l:1.})
            for an in(-25,35): p,d=no_membro(g,l,'canela',t,an,.032); placa(g,p,d,(0,0,1),.017,.026,'bronze','bronze',CHAPA,.008,{'calf_'+l:1.})
        pelo_volta(g,a+(b-a)*.40,'negro',12,.088,.046,.020,.9,{'calf_'+l:1.},.026,2,3); pelo_volta(g,a+(b-a)*.98,'negro',9,.065,.040,.016,.9,{'foot_'+l:1.},.030,1,4)
        faixas(g,l,.66,.96,3,'couro2',off=.012); faixas(g,l,.34,.50,2,'faixa',off=.014); R=placa_m(g,l,'ante',(.36,.55,.80,.99),(36,54,50,40),(.034,.030,.028,.034),'osso',None,70,v0=-.22,v1=.06,e=.014,quina=.012)
        for t in(.52,.68,.84): p,d=no_membro(g,l,'ante',t,58,.040); bola(g,p,d,.017,'ferro2',{'lowerarm_'+l:1.},m=6)
        for t,an in((.42,112),(.62,120),(.42,28)): p,d=no_membro(g,l,'ante',t,an,.030); espinho(g,p,p+d*.045-A(s*.055,0,0),.020,'osso',{'lowerarm_'+l:1.},5,None,.08)
    # saiote de penas marrons e pelo negro
    rg=np.random.default_rng(7); cm=[.22+.14*(i%2)+.05*rg.random() for i in range(40)]
    saia(g,zc-.03,lambda a:.30+.06*(int(round(a/15))%2),'negro',None,abre=.085,n=24,m=4,off=.016,tom=.9,pregas=.008,coxa=.80); saia(g,zc-.03,lambda a:cm[int(round(a/15))%24]+(.10*max(0,1-abs((a+180)%360-180)/40) if abs(a-180)>90 else .05 if abs(a-180)<30 else -.02),'pena',None,abre=.115,n=24,m=4,off=.026,pregas=.008,coxa=.80)
    pelo_volta(g,centro(g,zc-.085),'pena',15,.15,.055,.016,.95,None,.045,1,5); pelo_volta(g,centro(g,zc+.030),'negro',16,.060,.046,.016,-.5,None,.012,1,2); cinto(g,zc-.010,.060,'couro',.014,.020)
    for an in(-62,-44,-27,27,44,62): d=A(S(rad(an)),-Co(rad(an)),0); p=g.c.raio(centro(g,zc-.04),d,.045)[0]; espinho(g,p+A(0,0,.014),p-A(0,0,.085-.0004*abs(an))+d*.018,.024,'osso',None,6,p+d*.022-A(0,0,.03),.1)
    o=noC(g,centro(g,zc-.005),(0,-1,0),.050); caveira(g,o+A(0,0,.030),(0,-1,.1),(0,0,1),.074,chifre=.7); espinho(g,o+A(0,-.048,-.005),o+A(0,-.050,-.185),.034,'osso',{'pelvis':.7,'tab1':.3},6,o+A(0,-.095,-.07),.06)
    correia(g,[(-.22,-.10,s3+.115),(-.07,-.16,s3+.03),(.06,-.15,s3-.08),(.17,-.06,s3-.17),(.14,.08,s3-.18),(0,.13,s3-.06),(-.16,.10,s3+.10)],.060,'couro',.011,.008); p=noC(g,centro(g,s3-.055),(.25,-1,0),.022); placa(g,p,(.25,-1,0),(.5,0,1),.036,.036,'couro2','ouro',CHAPA,.010); colar(g,n=7,comp=.085,r=.021)
    for l in 'lr':
        n0,o,X,W=ombro(g,l); tt=np.linspace(0,360,14)[:-1]; k,o,X,Z=cupula(g,l,(.140,.140,.095),'couro2',None,30,(.0,0,.010),(0,88),n=10); pelego(g,None,A(0,0,1),0,'pena',.125,.056,.018,1.,W,P=[k(72,t,-.004) for t in tt],N=[un((k(84,t)-o)*A(1,1,0)) for t in tt],cam=1,seed=6); 
        f=lambda t:1.+.16*(1 if int(round(t/30))%2 else -.25); R=[[o+(k(a,t)-o)*(1.13 if a<80 else 1.10*f(t)) for t in range(0,361,30)] for a in(4,32,60,84)]; chapa(g,R,o,'osso',None,W,e=.018)
        a=k(58,0,.012); Q=chifre(g,[a-X*.03,a+X*.11+A(0,0,.014),a+X*.215+A(0,0,.070),a+X*.265+A(0,0,.190)],.060,'osso',W,'rubro',.58,m=10,aneis=('couro2',(.28,.34,.40),.006)); 
        for t,f_ in((70,30),(105,48),(20,18)): a=k(f_,t,.010); chifre(g,[a-Z*.02,a+Z*.05+X*.012,a+Z*.13-X*.004],.027,'rubro',W,m=6,n=6)
        for t,f_ in((-50,46),(-85,40),(-25,66)): a=k(f_,t); d=un(a-o); a=o+(a-o)*1.13; bola(g,a,d,.016,'couro2',W,alto=.25,m=6)
        pq=Q[5]-A(0,0,.030); penduricalho(g,pq,W,'dupla' if l=='r' else 'osso'); 
        if l=='l': penduricalho(g,Q[3]-A(0,.01,.042),W,'caveira','osso')
        assenta(g,n0,l)
    glaive_osso(g)
    return g,dict(BASE,**PELE,calca=(88,56,42),bota=(96,60,42),bronze=(206,146,70),negro=(66,62,70),pena=(118,68,38),faixa=(200,186,170),rubro=(190,40,34),laranja=(226,120,44),osso=(232,200,140),osso2=(200,160,100),pedra=(84,86,94),lasca=(190,184,186),ouro=(222,172,72),ferro=(132,134,146),ferro2=(86,84,92)),dict(METAL,lasca=.5,pedra=.2,bronze=.5),{}
def mascara_osso(g,c):
    """caveira sobre a testa com dois chifres grandes e dois pequenos vermelhos"""
    k=c.k; T=c.t; f=lambda x,z,o:c.m(T.raio((x*.55,.0,z*.5+.055),un(A(x*.45,-.10,(z-.055)*.5)),o)[0]); 
    def pt(a,z,o): return c.m(T.raio((0,.014,z),(S(rad(a)),-Co(rad(a)),0),o)[0])
    AN=(-92,-62,-36,-14,0,14,36,62,92); R=[[pt(a,z0,o) for a,z0 in zip(AN,zs)] for zs,o in(((.190,.204,.214,.218,.219,.218,.214,.204,.190),.010),((.165,.172,.178,.182,.184,.182,.178,.172,.165),.016),((.128,.134,.136,.124,.112,.124,.136,.134,.128),.018))]; chapa(g,R,c.m((0,0,.12)),'osso',None,CABE,e=.010,lb=.01); faixa_=[pt(a,.198,.018) for a in(-8,0,8)]
    V=np.array([c.m(p) for p in((-.016,-.116,.130),(.016,-.116,.130),(.011,-.136,.088),(-.011,-.136,.088),(0,-.140,.122))]); g.poe(V,[(0,1,4),(1,2,4),(2,3,4),(3,0,4)],'osso',CABE,[1.05,.95,.85,.95])
    for s in(-1,1):
        R=[[pt(a*s,z,o) for a in(52,74,98)] for z,o in((.140,.016),(.112,.014),(.088,.010))]; chapa(g,R,c.m((0,0,.10)),'osso',None,CABE,e=.008)
        V=np.array([pt(a*s,z,.021) for a,z in((6,.196),(10,.184),(5,.158),(1,.170))]); q=[(0,1,2,3)]; q=q if np.cross(V[1]-V[0],V[2]-V[0])[1]<0 else [(3,2,1,0)]; g.poe(V,q,'rubro',CABE)
        a=c.m(A(.040*s,-.060,.205)); chifre(g,[a-A(0,-.01,.01),a+A(.006*s,-.030,.045)*k,a+A(.016*s,-.022,.105)*k],.021*k,'rubro',CABE,m=6,n=6)
        a=c.m((.080*s,.012,.170)); chifre(g,[a,a+A(.105*s,-.004,-.004),a+A(.205*s,-.014,.075),a+A(.180*s,-.030,.235)],.050*k,'osso',CABE,'rubro',.52,n=8,m=11,aneis=('couro2',(.10,.16,.50,.55),.005))
# ---------------------------------------------------------------- ferro e pele de fera (orc)
def placa_ferro(g):
    """espadao-prancha: metade de baixo tinta de vermelho, cabo de osso"""
    W=AR; cabo(g,-.34,.18,.024,'osso',voltas=None,rf=lambda u:1.12-.2*S(math.pi*u)); 
    for s in(-1,1): bola(g,(.020*s,0,-.345),(s*.6,0,-1),.030,'osso',W,alto=1.1,m=7)
    V,F=tubo([(0,0,-.345),(0,0,-.315)],[.036,.028],7); g.poe(V,vira_(V,F),'osso',W)
    for z,i in((-.265,.012),(-.262,-.012),(-.225,.0)): V,F=tubo([(0,0,z-.006),(0,0,z+.006)],.031,7); g.poe(V,vira_(V,F),'couro2',W)
    V=np.array([(x*w,y*d,z) for z,w,d in((.165,.125,.050),(.205,.165,.062),(.225,.150,.056)) for x,y in((-1,-1),(1,-1),(1,1),(-1,1))]); F=[(i*4+j,i*4+(j+1)%4,(i+1)*4+(j+1)%4,(i+1)*4+j) for i in range(2) for j in range(4)]+[(3,2,1,0),(8,9,10,11)]; g.poe(V,vira_(V,F),'aco',W)
    zs=[.215,.40,.43,.46,.66]; zr=[.66,.80,.83,.86,1.02,1.05,1.08,1.34]; wd=[.128,.126,.112,.125,.120]; wr=[.120,.117,.100,.115,.112,.096,.110,.100]
    for s in(-1,1): lamina(g,[(s*x,z) for x,z in zip(wd,zs)],[(0,z) for z in zs],.026,'ferro','aco',lf=.14); lamina(g,[(s*x,z) for x,z in zip(wr,zr)],[(0,z) for z in zr],.026,'rubro','rubro2',lf=.14)
    risca_lamina(g,[(.060,.66,.05),(.066,.60,.045),(.060,.56,.004)],'rubro',.0245); risca_lamina(g,[(-.055,.66,.07),(-.05,.62,.05),(-.052,.585,.004)],'rubro',.0245); espiral2(g,(.060,.66),.046,'ouro',.027,.018,giro=.8)
def thrf():
    J=juntas(RACA); zb=.36; zc=J['spine_01'][2]+.02; g,J=base_([zc],zb); s3=J['spine_03'][2]; s2=J['spine_02'][2]
    g.nu(lambda C:['' if (z<zc-.06 and abs(x)<.36) or x<-J['hand_l'][0]-.01 else 'pele' for x,y,z in C]); tatuagem_(g,0); c=rosto(g,pinta=lambda c:c.traco([(.050,.084,.002),(.060,.074,.004),(.066,.060,.002)],'tatu',.003)); cabelo_base(g,c,amarra='couro2'); mao(g,'l'); manopla(g,'r','aco','ferro'); calca(g,zb,bufa=.7); cano_bota(g,zb,'bota',.014)
    # peitoral de ferro atravessado, do ombro direito ao lado esquerdo
    R=[]
    for u in np.linspace(0,1,7): x=-.20+.38*u; t=s3+.115-.095*u; b=s3-.020-.095*u; R.append([noC(g,centro(g,z),(x*3.,-1 if abs(x)<.17 else -.6,0),.024) for z in(t,(t+b)/2,b)])
    chapa(g,np.array(R).transpose(1,0,2),centro(g,s3),'ferro','aco',None,.022,.012)
    correia(g,[(-.20,-.10,s3+.10),(0,-.16,s3-.055),(.18,-.06,s3-.155),(.12,.10,s3-.16),(0,.13,s3-.06),(-.16,.10,s3+.10)],.060,'couro',.010,.010)
    colar(g,n=9,comp=.052)
    # pernas
    for l in 'lr':
        s=1 if l=='l' else -1; sp=sapato(g,l,'ferro','aco',dentes=0); garras(g,sp,l,'aco2',r=.026,comp=.100); a,b=J['calf_'+l],J['foot_'+l]
        tasseta(g,l,20,(.44,.60,.78),(62,68,60),'ferro','aco',.030,.018,.05,-.05,{'thigh_'+l:1.}); placa_m(g,l,'canela',(-.06,.06,.17),(74,70,60),(.045,.042,.034),'ferro','aco',12,v1=.05,lb=.016,W={'calf_'+l:.65,'thigh_'+l:.35},quina=.010)
        for i,t in enumerate((.30,.38,.46,.54)): volta(g,a+(b-a)*t,(0,0,1),.040,'faixa',.008,.020,12,{'calf_'+l:1.},inc=.014*(1 if i%2 else -1),tom=1.05 if i%2 else .88)
        placa_m(g,l,'canela',(.62,.78,.95),(60,72,78),(.030,.030,.044),'ferro','aco',0,v0=-.07,v1=.02,lb=.018,quina=.012); [bola(g,p,d,.011,'aco',{'calf_'+l:1.},m=6) for p,d in(no_membro(g,l,'canela',.84,an,.040) for an in(-52,52))]
    rg=np.random.default_rng(3); cm=[.25+.07*(i%2)+.05*rg.random() for i in range(30)]; saia(g,zc-.05,lambda a:cm[int(round(a/15))%24]+(.06 if abs(a-180)>150 else 0),'pena',None,abre=.085,n=24,m=4,off=.018,pregas=.008,coxa=.80)
    for z,cp,sd in((zc-.17,.15,3),(zc-.07,.16,5)): pelo_volta(g,centro(g,z),'pena',15,cp,.056,.018,.95,None,.066 if sd==3 else .040,1,sd)
    cinto(g,zc+.030,.040,'couro2',.012,.014); cinto(g,zc-.014,.058,'couro',.014,.022,20,.034); cinto(g,zc-.014,.058,'couro',.014,.020,20,-.034)
    o=noC(g,centro(g,zc-.014),(0,-1,0),.040); bola(g,o,(0,-1,0),.088,'ferro',alto=.25,m=12); bola(g,o-A(0,.016,0),(0,-1,0),.056,'aco',alto=.6,m=9); [bola(g,o+A(.073*Co(a),-.018,.073*S(a)),(0,-1,0),.009,'aco',m=5) for a in np.linspace(0,TAU,9)[:-1]]
    for an in(-58,-38,38,58): p=g.c.raio(centro(g,zc-.014),A(S(rad(an)),-Co(rad(an)),0),.036)[0]+A(0,0,.018*(1 if an<0 else -1)); bola(g,p,(S(rad(an)),-Co(rad(an)),0),.011,'aco',m=5)
    # punhal na direita, chicote enrolado na esquerda do cinto
    p=noC(g,centro(g,zc-.05),(-1,-.35,0),.075); W={'pelvis':.8,'thigh_r':.2}; V,F=tubo([p+A(0,0,.02),p+A(-.02,-.02,-.17)],[.026,.014],6); g.poe(V,vira_(V,F),'couro2',W); V,F=tubo([p+A(0,0,.02),p+A(.012,.012,.11)],.014,6); g.poe(V,vira_(V,F),'couro',W); bola(g,p+A(.013,.013,.108),(0,0,1),.020,'aco',W,m=6); V,F=caixa6(p+A(0,0,.026),(.030,0,0),(0,.016,0),(0,0,.008)); g.poe(V,F,'aco',W)
    p=noC(g,centro(g,zc-.05),(1,-.55,0),.075); W={'pelvis':.55,'thigh_l':.45}; n_=un(A(1,-.55,0)); t_=un(A(.55,1,0))
    for i,r in enumerate((.072,.090,.082)): V,F=tubo([p+n_*(.006+.012*i)+t_*r*.72*Co(a)+A(0,0,r*S(a)-.085) for a in np.linspace(0,TAU,11)[:-1]],.0115,5,1); g.poe(V,vira_(V,F),'chicote',W,[1.1 if (j//5)%2 else .85 for j in range(len(F))])
    V,F=tubo([p+n_*.02+A(0,0,.02),p+n_*.03-A(0,0,.10)],[.016,.013],6); g.poe(V,vira_(V,F),'aco',W)
    # braco direito de ferro, pulseira de garras na esquerda
    for i,(t0,t1) in enumerate(((.20,.52),(.44,.76),(.68,.98))): cano(g,'r','ante',t0,t1,.014+.004*(2-i),'ferro','aco',.016,abre=.010,tom=1.05-.07*i)
    for i,t in enumerate((.68,.76,.84)): a,b=J['lowerarm_l'],J['hand_l']; volta(g,a+(b-a)*t,(1,0,0),.026,'corda',.010,.008,12,{'lowerarm_l':1.},tom=1.05 if i%2 else .9)
    for an in(-40,10,60,110): p,d=no_membro(g,'l','ante',.78,an,.018); espinho(g,p-A(.02,0,0),p+A(.085,0,0)+d*.012,.021,'osso',{'lowerarm_l':1.},5,p+d*.030+A(.03,0,0),.08)
    # ombreira de laminas (direita)
    n0,o,X,W=ombro(g,'r')
    for i in(3,2,1,0): k,o1,X,Z=cupula(g,'r',A(.155,.155,.110)*(1-.02*i),'ferro','aco',18+13*i,(.0+.030*i,0,.020-.030*i),(0,80),n=10,lb=.018,tom=1.06-.07*i,quina=.85)
    for t in(-60,-20,20,60): a=k(66,t); bola(g,a,a-o1,.011,'aco',W,m=5)
    R=[[o+A(.115+.006*i,y,z_) for y,z_ in((-.13,.070),(-.06,.150),(.06,.150),(.13,.070))] for i in(0,1)]; 
    assenta(g,n0,'r'); p=noC(g,A(0,0,s3+.095),(-.75,-1,0),.040); d=un(A(-.6,-1,.1)); bola(g,p,d,.070,'aco',None,alto=.25,m=12); bola(g,p+d*.012,d,.042,'ferro',None,alto=.7,m=8)
    for i,x in enumerate((-.9,-.3,.3,.9)): q=p+A(x*.036,0,-.055)+d*.006; pelego(g,None,A(0,0,1),0,'rubro',.150,.030,.012,1.,None,P=[q],N=[d],cam=1,ang=(0,10),seed=i,abre=.15,tom=.9+.12*(i%2))
    manto_pele(g); placa_ferro(g)
    return g,dict(BASE,**PELE,calca=(92,58,42),bota=(96,62,44),faixa=(112,68,42),ferro=(112,114,124),aco=(150,152,162),aco2=(196,190,186),pena=(138,74,36),pele_f=(150,82,38),forro=(84,46,30),corda=(214,178,116),chicote=(74,64,58),rubro=(188,30,26),rubro2=(150,24,22),ouro=(240,160,80)),dict(METAL,ferro=.7,aco=.75,rubro=.25,rubro2=.25),{}
def manto_pele(g):
    """pele de fera: cobre o ombro esquerdo e desce em capa de pelo"""
    J=g.J; s3=J['spine_03'][2]; comp=1.02; R,Wc=capa(g,'pele_f',comp,.225,.40,None,forro='forro',m=7,n=8,off=.050,pregas=.006,abraca=.3,ponta=.10,rasgo=lambda x:.05*(1 if int(round((x+1)*4))%2 else 0)); g.V[-1]=g.V[-1]-A(0,.014,0); nc=R.shape[1]; W0={k:np.asarray(v).reshape(R.shape[:2]) for k,v in Wc.items()}
    for i in range(0,7):
        n=11 if i%2 else 10; xs=np.linspace(.15,nc-1.15,n)
        for j,x in enumerate(xs): a=int(x); f=x-a; p=R[i][a]*(1-f)+R[i][min(a+1,nc-1)]*f; w={k:float(v[i][a]) for k,v in W0.items() if v[i][a]>.001}; e=x/(nc-1)-.5; lt=.10*e; pelego(g,None,A(-lt*1.5,0,1),0,'pele_f',.27 if (i+j)%2 else .23,.050,.020,1.,w,P=[p+A(0,.006+.006*(j%2),-.01)],N=[un(A(e*.9,1,.05))],cam=1,ang=(0,10),seed=i*9+j,abre=.16,tom=(.90,1.04,1.12)[(i*2+j)%3])
    n0,o,X,W=ombro(g,'l'); k,o,X,Z=cupula(g,'l',(.165,.165,.115),'pele_f',None,26,(-.010,0,.018),(0,86),n=10)
    for f,cp,m in((84,.15,11),(58,.15,10),(32,.14,7),(10,.13,4)): tt=np.linspace(0,360,m+1)[:-1]+f; pelego(g,None,A(0,0,1),0,'pele_f',cp,.066,.022,.85,W,P=[k(f,t,.0) for t in tt],N=[un(k(f,t)-o+A(0,0,-.02)) for t in tt],cam=1,seed=int(f))
    assenta(g,n0,'l')
    for z,cp,ang,sd,of in((s3+.125,.15,(38,245),4,.022),(s3+.160,.13,(12,250),9,.014)): pelego(g,A(0,.01,z),(0,-.15,1),15,'pele_f',cp,.056,.022,.70,{'spine_03':1.},of,1,ang=ang,seed=sd,abre=.9)
# ---------------------------------------------------------------- furia e lava: o mesmo sabre de cabeca de fera
def sabre_fera(g,corpo='preto',fio='fio',dorso='ouro',veio='veio',cab='ferro2',pega='couro2',anel='ouro'):
    W=AR; cabo(g,-.32,.17,.022,pega,voltas=(pega,-.26,.12,9)); V,F=tubo([(0,0,-.35),(0,0,-.325),(0,0,-.300),(0,0,-.285)],[.030,.036,.036,.028],8); g.poe(V,vira_(V,F),anel,W); cravo(g,(0,0,-.35),(0,0,-1),.026,.085,'aco',W,5)
    for a in range(0,360,72): d=A(Co(rad(a)),S(rad(a)),-.25); cravo(g,A(0,0,-.355)+d*.014,d,.015,.055,'aco',W,4)
    zf=[.24,.42,.62,.82,1.00,1.16,1.29,1.44]; f=[-.055,-.062,-.066,-.072,-.082,-.094,-.070,.120]; b=[.085,.108,.118,.116,.112,.126,.166,.235]; zb=[.24,.42,.62,.82,1.00,1.16,1.30,1.455]; lamina(g,list(zip(f,zf)),list(zip(b,zb)),.020,fio,corpo,lf=.74)
    lamina(g,[(x-.030,z) for x,z in zip(f[:6],zf)],[(x+.026,z) for x,z in zip(f[:6],zf)],.030,dorso,lf=.5)
    for z,h in((.50,.105),(.72,.110),(.94,.120),(1.17,.185)): x=np.interp(z,zf,f)-.012; lamina(g,[(x,z-.085),(x-h*.72,z-.040),(x-h,z+.030),(x-h*.80,z+.085)],[(x,z+.055),(x-h*.22,z+.030),(x-h*.52,z+.045),(x-h*.78,z+.087)],.024,dorso,lf=.5)
    for z in(.38,.61,.83,1.05):
        for s in(-1,1): bola(g,(np.interp(z,zf,f)-.004,.022*s,z),(0,s,0),.011,'aco',W,m=5)
    P=[(.0,.34,.012),(.030,.42,.026),(-.005,.50,.020),(.040,.60,.028),(.010,.70,.018),(.050,.80,.026),(.018,.91,.018),(.055,1.02,.022),(.040,1.12,.014),(.085,1.24,.003)]; risca_lamina(g,P,veio,.0205); risca_lamina(g,[(.030,.60,.012),(.070,.66,.012),(.078,.74,.003)],veio,.0195); risca_lamina(g,[(.018,.91,.012),(-.025,.97,.010),(-.030,1.04,.003)],veio,.0195)
    cabeca_fera(g,(-.030,0,.245),(1,0,.10),(0,0,1),.066,W,cab,cab,'boca',veio,0,'osso',1.05,.25)
def escama_ombro(g,l,cl,barra,risco,espinhos=1,corr=1):
    """ombreira de furia: tres laminas pretas com ouro, risco vermelho e dois cravos"""
    n0,o0,X,W=ombro(g,l)
    for i in(2,1,0): k,o,X,Z=cupula(g,l,A(.180,.170,.120)*(1-.04*i),cl,barra,24+12*i,(-.004+.036*i,0,.024-.044*i),(0,80),n=10,lb=.026,tom=1.-.05*i,quina=.82)
    for a,b in((-70,-10),(10,70)): tt=np.linspace(a,b,5); friso(g,np.array([k(62,t,.002) for t in tt]),o,risco,.010,W,h=.004)
    for t in(-62,62): a=k(44,t); bola(g,a,a-o,.014,barra,W,m=6)
    if espinhos:
        for t,f,h in((180,8,.125),(0,38,.140)): a=k(f,t); cravo(g,a,(a-o)*A(1,.3,1)+Z*.05,.040,h,'aco',W,6)
    # gola da ombreira: aba alta junto do pescoco
    R=[[o0+A(0,0,.055+.085*u)+A(0,1,0)*.135*S(rad(t))-X*(.085+.018*u)*(.35+.65*Co(rad(t))) for t in np.linspace(-78,78,7)] for u in(0,1)]; chapa(g,R,o0-X*.0+A(0,0,.05),cl,barra,W,.018,.010)
    assenta(g,n0,l)
def corrente_(g,a,b,cl='aco',folga=.04,elo=.030,r=.0062,W=None): corrente(g,[a,(A(*a)+A(*b))/2,b],cl,r,elo,W,folga)
def corrente_cai(g,x,z0,comp,cl='aco',elo=.040,r=.0085,W=None,off=.060):
    p=noC(g,centro(g,z0),(x*6,-1,0),off); p[0]=x; wf=lambda m:{'pelvis':1-sm((z0-m[2])/comp),'saiaF':sm((z0-m[2])/comp)} ; corrente(g,[p,p-A(0,.02,comp/2),p-A(0,.035,comp)],cl,r,elo,W or wf); q=p-A(0,.035,comp); espinho(g,q,q-A(0,0,.05),.014,cl,W or {'saiaF':1.},4,None,.1)
def thrv():
    J=juntas(RACA); zc=J['spine_01'][2]+.02; zb=.30; zg=J['spine_03'][2]+.175; xm=J['lowerarm_l'][0]-.055; g,J=base_([zc,zg],zb,manga_=xm); s3=J['spine_03'][2]; s2=J['spine_02'][2]
    g.nu(lambda C:['' if (z<zc-.06 and abs(x)<.36) or (z<zg-.03 and abs(x)<.20) else 'pele' for x,y,z in C]); c=rosto(g); trancas_(g,c,amarra='ouro'); nuca(g,c,L_=.07); [mao(g,l) for l in 'lr']
    tronco_(g,zc,zg,'negro',.016); g.casca(lambda C:(C[:,2]<zc)&(C[:,2]>zb-.03)&(np.abs(C[:,0])<.34),.012,'malha'); cano_bota(g,zb+.02,'negro',.016)
    for i,z in enumerate((s3+.085,s3+.030,s3-.030,s3-.090,s3-.150)): w=.155-.012*i; faixa_t(g,[(w,-.10,z+.040),(w*.5,-.15,z+.005),(0,-.16,z-.035),(-w*.5,-.15,z+.005),(-w,-.10,z+.040)],'ouro',.020,.020,.009); i in(1,3) and faixa_t(g,[(w*.8,-.12,z+.002),(0,-.16,z-.060),(-w*.8,-.12,z+.002)],'rubro',.011,.020,.006)
    for z in(s3+.03,s3-.07): faixa_t(g,[(.17,.08,z+.03),(0,.14,z-.03),(-.17,.08,z+.03)],'ouro',.018,.020,.008)
    gola(g,'negro','ouro')
    for l in 'lr':
        s=1 if l=='l' else -1; manga(g,l,xm,'malha',.014); escama_ombro(g,l,'negro','ouro','rubro'); cano(g,l,'ante',.34,.97,.016,'negro','ouro',.020,abre=.008); placa_m(g,l,'ante',(.18,.42,.70,1.0),(40,58,48,30),(.036,.030,.030,.040),'negro','ouro',75,v0=-.10,v1=.08,quina=.012,lb=.022); 
        for t in(.36,.56,.76): p,d=no_membro(g,l,'ante',t,75,.040); cravo(g,p,d,.024,.075,'aco',{'lowerarm_'+l:1.},5)
        for i,(t0,t1,w) in enumerate(((.20,.52,50),(.02,.34,46))): tasseta(g,l,52,(t0,(t0+t1)/2,t1),(w-6,w+4,w),'negro','ouro',(.034+.014*i,.040+.014*i,.046+.014*i),.022,.05)
        p,d=no_membro(g,l,'coxa',.15,58,.056); cravo(g,p,d,.030,.085,'aco',{'thigh_'+l:.62,'pelvis':.38},5)
        placa_m(g,l,'coxa',(.66,.82,.98),(70,72,60),(.026,.030,.040),'negro','ouro',0,v0=-.08,lb=.022); placa_m(g,l,'canela',(-.10,.06,.24),(60,66,40),(.052,.056,.040),'negro','ouro',0,v0=-.06,v1=.10,lb=.026,W={'calf_'+l:.65,'thigh_'+l:.35},quina=.014); p,d=no_membro(g,l,'canela',.04,0,.070); cravo(g,p,d+A(0,0,.3),.042,.085,'aco',{'calf_'+l:.65,'thigh_'+l:.35},4)
        placa_m(g,l,'canela',(.24,.50,.84),(56,76,60),(.034,.026,.036),'negro','ouro',0,v0=.05,v1=.08,lb=.024,quina=.012)
        for a,b in((-34,0),(0,34)): P=[no_membro(g,l,'canela',.46+.10*(1-abs(a+(b-a)*u)/34),a+(b-a)*u,.040)[0] for u in np.linspace(0,1,4)]; friso(g,np.array(P),J['calf_'+l]*.5+J['foot_'+l]*.5,'rubro',.012,{'calf_'+l:1.},h=.004)
        placa_m(g,l,'canela',(.86,.98),(80,84),(.034,.050),'negro','ouro',0,v1=.03,lb=.018)
        for t,h in((.02,.085),(.28,.080),(.50,.068),(.70,.058)): p,d=no_membro(g,l,'canela',t,88,.030); cravo(g,p,d+A(0,0,.25),.026,h,'aco',{'calf_'+l:1.},5)
        sp=sapato(g,l,'couro2',dentes=1,tom=1.); tira_pe(g,sp,l,-.060,'negro',.040,.02); tira_pe(g,sp,l,-.110,'negro',.034,.02); greva_atras(g,l,'negro','ouro')
    for x in(-.085,.085): tabardo(g,zc-.07,.060,.050,.44,'negro','rubro',lb=.010,x0=x,off=.030,m=5,ponta=.05,tom=.85)
    tabardo(g,zc-.06,.120,.115,.50,'negro','rubro',lb=.018,off=.050,m=6,ponta=.06); tabardo(g,zc-.06,.20,.22,.42,'negro','rubro',tras=1,off=.030,ponta=.06); faixa=None
    cinto(g,zc-.006,.070,'couro2',.014,.018); cinto(g,zc+.032,.014,'ouro',.014,.020); cinto(g,zc-.044,.014,'ouro',.014,.024)
    for an in(-70,-50,50,70,110,-110,150,-150): p=g.c.raio(centro(g,zc-.006),A(S(rad(an)),-Co(rad(an)),0),.032)[0]; bola(g,p,(S(rad(an)),-Co(rad(an)),0),.013,'ouro',m=6)
    o=noC(g,centro(g,zc-.006),(0,-1,0),.044); placa(g,o-A(0,0,.010),(0,-1,0),(0,0,1),.100,.120,'negro','ouro',ESCUDO,.020); joia(g,o+A(0,-.030,.060),(0,-1,0),.016,None,1.3,'gema','ouro')
    for s in(-1,1): friso(g,np.array([o+A(x*s,-.036,z) for x,z in((.002,-.080),(.022,-.040),(.045,-.005),(.040,.028),(.016,.030),(.008,.008))]),o+A(0,.1,0),'ouro',.013,None,h=.005); corrente_cai(g,.105*s,zc-.05,.30); corrente_(g,noC(g,A(0,0,s3+.10),(.75*s,-1,0),.055),noC(g,A(0,0,s3+.07),(1.3*s,-.85,0),.085),folga=.035)
    elmo_furia(g,c); sabre_fera(g)
    return g,dict(BASE,**PELE,preto=(36,34,40),fio=(206,208,220),negro=(50,48,56),malha=(84,84,94),ouro=(222,164,62),rubro=(206,28,34),gema=(232,24,40),ferro2=(70,70,80),couro2=(46,42,48),aco=(188,190,202),veio=(255,52,30),boca=(60,14,16),chif=(104,84,74)),dict(METAL,negro=.35,ouro=.8,malha=.55,ferro2=.6),dict(veio=.95)
def elmo_furia(g,c):
    k=c.k; casco(g,c.m((0,.014,.128)),((0,-1,0),(1,0,0),(0,0,1)),(.126*k,.112*k,.120*k),None,'negro','ouro',(0,360),(0,80),14,4,.006,.020*k,W=CABE)
    R=[[c.m((.1135*S(rad(a)),.014+.1255*-Co(rad(a)),z)) for a in np.linspace(118,242,7)] for z in(.140,.095,.045)]; chapa(g,R,c.m((0,0,.10)),'negro','ouro',CABE,.016*k,.008); cravo(g,c.m((0,-.050,.235)),(0,-.35,1),.026*k,.095,'aco',CABE,6)
    V=np.array([c.m(p) for p in((0,-.140,.225),(-.030,-.126,.185),(-.012,-.132,.120),(0,-.134,.080),(.012,-.132,.120),(.030,-.126,.185),(0,-.152,.165))]); g.poe(V,[(i,(i+1)%6,6) for i in range(6)],'ouro',CABE,[1.05,.9,.8,.8,.95,1.1])
    for s in(-1,1):
        R=[[c.m((.108*s,-.028,.145)),c.m((.095*s,-.084,.142))],[c.m((.104*s,-.030,.085)),c.m((.093*s,-.084,.082))],[c.m((.095*s,-.034,.032)),c.m((.085*s,-.074,.016))]]; chapa(g,R,c.m((0,0,.08)),'negro','ouro',CABE,.011*k,.008)
        V,F=tubo([c.m((.086*s,.010,.176)),c.m((.122*s,.010,.184)),c.m((.136*s,.010,.188))],[.044*k,.046*k,.038*k],9); g.poe(V,vira_(V,F),'ouro',CABE); chifre(g,[c.m((x*s,y,z)) for x,y,z in((.122,.010,.184),(.196,.004,.190),(.226,-.010,.262),(.170,-.020,.345))],.040*k,'chif',CABE,n=8,m=14,gomos=1)
    coque(g,c,no=A(0,.085,.215),aro=1,k=.95)
# ---------------------------------------------------------------- estrela
def sabre_estrela(g):
    W=AR; cabo(g,-.30,.16,.022,'couro2',voltas=('noite',-.26,.12,8)); joia(g,(0,0,-.350),(0,0,-1),.040,W,1.,'gema','ouro',6); V,F=tubo([(0,0,-.355),(0,0,-.33),(0,0,-.30)],[.030,.050,.028],6); g.poe(V,vira_(V,F),'ouro',W)
    zf=[.24,.42,.62,.82,1.02,1.20,1.36,1.50]; f=[-.050,-.040,-.036,-.046,-.078,-.130,-.200,-.285]; zb=[.24,.42,.62,.82,1.03,1.23,1.39,1.502]; b=[.090,.118,.130,.126,.098,.040,-.070,-.280]; lamina(g,list(zip(f,zf)),list(zip(b,zb)),.020,'fio','azul',lf=.68)
    lamina(g,[(x-.024,z) for x,z in zip(f,zf)],[(x+.022,z) for x,z in zip(f,zf)],.027,'ouro',lf=.5); lamina(g,[(-.05,.36),(-.115,.41),(-.135,.50)],[(-.04,.56),(-.085,.50),(-.133,.505)],.022,'ouro',lf=.5)
    for s in(-1,1):
        for (x,z,k) in((.030,.58,.040),(.010,.86,.036),(-.060,1.12,.026)): estrela(g,(x,.019*s,z),(0,s,0),(0,0,1),k,'ouro',W)
        estrela(g,(.010,.034*s,.235),(0,s,0),(0,0,1),.150,'gema2',W,alt=1.); estrela(g,(.010,.050*s,.235),(0,s,0),(0,0,1),.085,'gema',W,alt=1.)
    risca_lamina(g,[(.030,.58,.006),(.055,.70,.006),(.010,.86,.006),(.020,1.00,.006),(-.060,1.12,.006)],'ouro',.0200)
    for z,x in((.235,.0),): V=np.array([(x+.010+Co(a)*r,y,z+S(a)*r) for y in(-.030,.030) for a,r in((TAU*i/8,.175 if i%2==0 else .085) for i in range(8))]); g.poe(V,vira_(V,[tuple(range(8))[::-1],tuple(range(8,16))]+[(i,(i+1)%8,(i+1)%8+8,i+8) for i in range(8)]),'ouro',W)
    lamina(g,[(-.055,.20),(-.150,.20),(-.215,.28),(-.235,.40),(-.200,.52)],[(-.055,.30),(-.120,.30),(-.160,.34),(-.180,.42),(-.198,.522)],.028,'ouro',lf=.5); lamina(g,[(.075,.20),(.150,.16),(.190,.09),(.185,.0),(.140,-.085)],[(.075,.29),(.190,.24),(.245,.13),(.235,.01),(.142,-.087)],.028,'ouro',lf=.5); lamina(g,[(-.050,.17),(-.105,.14),(-.135,.09),(-.13,.03)],[(-.05,.24),(-.150,.20),(-.180,.11),(-.132,.028)],.026,'ouro',lf=.5)
def thre():
    J=juntas(RACA); zc=J['spine_01'][2]+.02; zb=J['calf_l'][2]+.01; zg=J['spine_03'][2]+.175; xm=J['upperarm_l'][0]+.05; g,J=base_([zc,zg],zb); s3=J['spine_03'][2]; s2=J['spine_02'][2]
    g.nu(lambda C:['' if (z<zc-.06 and abs(x)<.36) or (z<zg-.03 and abs(x)<.20) else 'pele' for x,y,z in C]); tatuagem_(g,0); c=rosto(g); cabelo_base(g,c,amarra='ouro'); [mao(g,l) for l in 'lr']
    tronco_(g,zc,zg,'azul',.016); g.casca(lambda C:(C[:,2]<zc)&(C[:,2]>zb-.03)&(np.abs(C[:,0])<.34),.014,'noite'); cano_bota(g,zb+.01,'azul',.016)
    faixa_t(g,[(.19,-.08,s3+.045),(.13,-.14,s3-.005),(.05,-.16,s3-.055),(0,-.16,s3-.115)],'ouro',.030,.020,.011,espelha=1); faixa_t(g,[(.10,-.13,s3+.125),(.065,-.15,s3+.060),(0,-.16,s3+.0)],'ouro',.018,.020,.009,espelha=1); faixa_t(g,[(.17,-.08,s2+.02),(.09,-.14,s2+.045),(.03,-.16,s2+.0),(0,-.16,s2-.06)],'ouro',.020,.018,.009,espelha=1); faixa_t(g,[(.18,.08,s3+.03),(0,.14,s3-.06),(-.18,.08,s3+.03)],'ouro',.024,.018,.009); gola(g,'azul','ouro')
    q=noC(g,centro(g,s3+.025),(0,-1,0),.030); estrela(g,q,(0,-1,.1),(0,0,1),.066,'ouro',None,'gema',1.25)
    R,Wc=capa(g,'azul2',1.17,.185,.46,'ouro',.040,'noite',m=7,n=10,off=.082,pregas=.020,abraca=.5,z0=J['spine_03'][2]+.10); g.V[-1]=g.V[-1]-A(0,.014,0)
    for i,j in((4,2),(4,8),(5,5),(6,1),(6,9),(3,5),(5,3),(5,7)): estrela(g,R[i][j]+A(0,.012,0),(0,1,.1),(0,0,1),.036 if (i+j)%2 else .050,'ouro',{k:float(np.asarray(v).reshape(R.shape[:2])[i][j]) for k,v in Wc.items() if np.asarray(v).reshape(R.shape[:2])[i][j]>.001})
    n=R.shape[1]
    for j in(0,n-1): P=R[:,j]; W={k:np.asarray(v).reshape(R.shape[:2])[:,j] for k,v in Wc.items()}; moldura(g,P,np.tile(A(0,1,0),(len(P),1)),'ouro',.034,W,.008,0); moldura(g,P-A(0,.008,0),np.tile(A(0,-1,0),(len(P),1)),'ouro',.034,W,.006,0)
    for l in 'lr':
        s=1 if l=='l' else -1; n0,o0,X,W=ombro(g,l); m=3 if l=='l' else 2; e=1. if l=='l' else .90
        for i in range(m,-1,-1): k,o,X,Z=cupula(g,l,A(.172,.165,.112)*(1-.02*i)*e,'azul','ouro',14+15*i,(-.014+.050*i,0,.030-.046*i),(0,80),n=10,lb=.030,tom=1.-.04*i,quina=.84)
        for t in(-60,-20,20,60): friso(g,np.array([k(f,t*(.5+f/160),.001) for f in(8,32,56,78)]),o,'ouro',.016,W,h=.007)
        assenta(g,n0,l); q=noC(g,A(0,0,s3+.085),(.95*s,-1,0),.052); d=un(A(.7*s,-1,0)); bola(g,q,d,.046,'ouro',None,alto=.35,m=10); joia(g,q+d*.014,d,.024,None,1.,'gema','ouro',8)
        cano(g,l,'ante',.30,.97,.014,'azul','ouro',.030,abre=.016); a,b=J['lowerarm_'+l],J['hand_'+l]; P=[no_membro(g,l,'ante',t,an,.022)[0] for t,an in((.34,10),(.20,45),(.10,75),(.20,105),(.34,140))]; placa_m(g,l,'ante',(.14,.34,.44),(18,54,50),(.030,.026,.022),'azul','ouro',75,v0=-.04,lb=.022); p,d=no_membro(g,l,'ante',.66,65,.020); estrela(g,p,d,(s,0,0),.062,'ouro',{'lowerarm_'+l:1.}); p,d=no_membro(g,l,'ante',.66,-35,.020); estrela(g,p,d,(s,0,0),.045,'ouro',{'lowerarm_'+l:1.})
        for i,(t0,t1,w) in enumerate(((.24,.60,54),(.0,.36,50))): tasseta(g,l,50,(t0,t0+(t1-t0)*.5,t1),(w-10,w+2,w),'escama','ouro',(.034+.014*i,.040+.014*i,.046+.014*i),.026,.07)
        for an in(20,50,80):
            for t in(.14,.24,.40,.50): p,d=no_membro(g,l,'coxa',t,an+(10 if t in(.24,.50) else -5),.062 if t<.3 else .050); placa(g,p,d,(0,0,1),.030,.034,'escama','noite',ESCUDO,.006,{'thigh_'+l:.62,'pelvis':.38},tom=1.12)
        placa_m(g,l,'canela',(.22,.44,.66,.84),(58,60,46,62),(.034,.028,.026,.032),'azul','ouro',0,v0=-.04,v1=.08,lb=.028,quina=.012); placa_m(g,l,'canela',(-.12,.04,.22),(40,72,40),(.050,.052,.042),'azul','ouro',0,v0=-.06,v1=.08,lb=.032,W={'calf_'+l:.65,'thigh_'+l:.35},quina=.016); p,d=no_membro(g,l,'canela',.06,0,.070); placa(g,p,d,(0,0,1),.046,.066,'gema','ouro',LOSANGO,.016,{'calf_'+l:.65,'thigh_'+l:.35}); greva_atras(g,l,'azul','ouro')
        for t,o_ in((.90,.030),(.99,.040)): volta(g,J['calf_'+l]+(J['foot_'+l]-J['calf_'+l])*t,(0,0,1),.026,'ouro',.010,o_,12,{'calf_'+l:.5,'foot_'+l:.5})
        sp=sapato(g,l,'azul','sola','ouro2',dentes=0); P=np.array([no_pe(g,sp,l,dx,-.070-.02*(1-abs(dx)/.06),.002) for dx in(-.070,-.055,-.028,0,.028,.055,.070)]); friso(g,P,P.mean(0)-A(0,0,.08),'ouro',.024,{'foot_'+l:1.},h=.008)
    tabardo(g,zc-.06,.155,.190,.52,'azul','ouro',lb=.024,off=.056,m=6,ponta=.085); y=lambda z:0
    o=noC(g,centro(g,zc-.30),(0,-1,0),.0); pano=[(.040,.18),(-.045,.24),(.010,.31),(.050,.38),(-.040,.42)]; f=lambda x,dz:A(x,Y_tab(g,zc-dz)-.008,zc-dz); P=[f(*p) for p in pano]; wt=lambda dz:(lambda u:{'tab1':1-sm((u-.42)*2.),'tab2':sm((u-.42)*2.)})((dz-.06)/.52)
    for i in range(len(P)-1): V,F=tubo([P[i],P[i+1]],.0042,4); g.poe(V,vira_(V,F),'ouro',wt(pano[i][1]))
    for p,(x,dz) in zip(P,pano): bola(g,p,(0,-1,0),.0115,'ouro',wt(dz),m=6)
    estrela(g,f(0,.50),(0,-1,0),(0,0,1),.050,'ouro',wt(.50)); tabardo(g,zc-.06,.20,.24,.40,'azul','ouro',tras=1,off=.025,ponta=.06)
    cinto(g,zc+.005,.070,'noite',.014,.018); cinto(g,zc+.044,.018,'ouro',.014,.020); cinto(g,zc-.034,.018,'ouro',.014,.024); o=noC(g,centro(g,zc+.0),(0,-1,0),.044); estrela(g,o,(0,-1,0),(0,0,1),.088,'ouro',{'pelvis':1.},None,1.); estrela(g,o-A(0,.006,0),(0,-1,0),(1,0,1),.072,'ouro',{'pelvis':1.},None,1.); bola(g,o-A(0,.010,0),(0,-1,0),.040,'ouro',{'pelvis':1.},alto=.5,m=8); joia(g,o-A(0,.026,0),(0,-1,0),.026,{'pelvis':1.},1.2,'gema','ouro',6)
    P=[o+A(x,-.016-.03*(1-(x/.13)**2),-.030-.085*(1-(x/.13)**2)) for x in np.linspace(-.13,.13,9)]; tranca(g,P,.0135,'ouro',{'pelvis':.8,'tab1':.2},10,None)
    sabre_estrela(g)
    return g,dict(BASE,**PELE,azul=(40,66,176),azul2=(30,50,150),noite=(38,42,86),escama=(66,76,128),ouro=(222,160,56),gema=(70,160,255),gema2=(30,96,220),ouro2=(158,104,36),fio=(206,220,246),couro2=(40,46,92)),dict(METAL,ouro=.85,azul=.2,escama=.45,fio=.8),dict(gema=.6,gema2=.35)
def Y_tab(g,z):
    """y da frente do tabardo ja posto (ultima peca com osso tab1)"""
    m=9.
    for V,W in zip(g.V,g.W):
        if 'tab1' in W and len(V)>20:
            q=np.abs(V[:,2]-z)<.07
            if q.any(): m=min(m,V[q][:,1].min())
    return m
# ---------------------------------------------------------------- lava
def furos(g,pts,cl,W,r=.014):
    for p,d in pts: bola(g,p-un(d)*.004,d,r*1.45,'ferro2',W,alto=.35,m=7); bola(g,p,d,r,cl,W,alto=.55,m=7)
def thrl():
    J=juntas(RACA); zc=J['spine_01'][2]+.02; zb=.30; xm=J['lowerarm_l'][0]+.075; g,J=base_([zc,J['spine_03'][2]+.175],zb,manga_=xm); s3=J['spine_03'][2]; s2=J['spine_02'][2]; zt=s3+.175
    g.nu(descalca(zc)); c=rosto(g); trancas_(g,c,amarra='ouro'); [mao(g,l) for l in 'lr']
    b=A(0,.026,.228)
    for i,(h,r) in enumerate(((.000,.034),(.022,.031),(.043,.029),(.063,.027))): V,F=tubo([c.m(b+A(0,0,h-.009)),c.m(b+A(0,0,h+.010))],[r*c.k,r*c.k*.96],9); g.poe(V,vira_(V,F),'negro' if i%2 else 'ferro2',CABE)
    coque(g,c,no=b+A(0,0,.060),amarra=None,k=1.15,dirs=tuple((S(rad(a))*.9,.10+.25*(a%40>0),.9 if abs(a)<50 else .55,.150) for a in(-100,-62,-25,25,62,100))+((0,-.5,1.,.110),(-.5,.8,.6,.13),(.5,.8,.6,.13),(0,.9,.8,.14),(0,1.,.1,.13)))
    # casaco de couro escuro: cobre tudo menos o peito esquerdo dele
    nu_=lambda C:(C[:,0]>.015)&(C[:,1]<.02)&(C[:,2]>s2-.03)&(C[:,2]<s3+.075)
    g.casca(lambda C:(C[:,2]<zt)&(C[:,2]>zc-.05)&(np.abs(C[:,0])<J['upperarm_l'][0]-.01)&~nu_(C),.012,'couro2'); g.casca(lambda C:(C[:,2]<zc)&(C[:,2]>zb-.03)&(np.abs(C[:,0])<.34),.012,'couro'); cano_bota(g,zb+.02,'couro',.018,bufa=.01)
    for i,(z0,z1) in enumerate(((s2-.055,s2+.035),(s2+.025,s3-.020),(s3-.030,s3+.085))):
        R=[[noC(g,centro(g,z+.030*(1-u)),A(-1+1.02*u,-.35-.9*u,0),.024) for u in np.linspace(0,1,6)] for z in(z1,(z0+z1)/2,z0)]; chapa(g,R,centro(g,(z0+z1)/2),'ferro','aco',None,.018,.010,1.-.05*(i%2))
    for i,(z0,z1) in enumerate(((s2-.055,s2+.045),(s2+.035,s3-.020),(s3-.030,s3+.085))): R=[[noC(g,centro(g,z-.02*(1-abs(x))),(x*1.1,1,0),.024) for x in np.linspace(-1,1,6)] for z in(z1,(z0+z1)/2,z0)]; chapa(g,R,centro(g,(z0+z1)/2),'ferro','aco',None,.018,.010,1.-.05*(i%2))
    correia(g,[(.0,-.17,s3+.10),(.02,-.17,s3+.03),(.02,-.17,s3-.06),(.01,-.17,s2+.02),(.01,-.17,s2-.07)],.034,'aco',.012,.016,5)
    gola(g,'ferro','aco',z=.150,abre=.022)
    for a in range(-150,181,40): t=rad(a); bola(g,A(.192*S(t),.012-.174*Co(t),s3+.122-.034*Co(t)),(S(t),-Co(t),.3),.011,'aco',{'spine_03':.8,'neck_01':.2},m=5)
    # ombro direito: cabeca de fera que baba lava
    n0,o,X,W=ombro(g,'r'); k,o,X,Z=cupula(g,'r',(.160,.155,.115),'ferro','aco',28,(-.008,0,.020),(0,86),n=10,lb=.026,quina=.85); cabeca_fera(g,o+X*.055+A(0,-.055,.035),X*.55+A(0,-1,-.15),(0,0,1),.092,W,'ferro','ferro2','lava','lava2',0,'aco',1.0,.34)
    a=o+X*.06+A(0,-.03,.10); [chifre(g,[a+A(0,.05*i,0),a+A(0,.05*i,0)+X*.03+A(0,.01,.06),a+A(0,.05*i,0)+X*.02+A(0,.02,.12)],.026,'ferro',W,m=6,n=5) for i in(0,1.3)]
    bo=o+X*.055+A(0,-.055,.035)+(X*.48+A(0,-.87,-.13))*.085
    for dx,l_,r in((-.030,.110,.013),(0,.190,.016),(.030,.085,.012)): p=bo+X*dx+A(0,-.012,-.065); V,F=tubo([p+A(0,0,.03),p-A(0,0,l_*.6),p-A(0,0,l_*.9),p-A(0,0,l_)],[r,r*.55,r*.95,r*.3],6); g.poe(V,vira_(V,F),'lava2',W)
    assenta(g,n0,'r')
    # ombro esquerdo: placa quadrada com furos de brasa e dois cravos
    n0,o,X,W=ombro(g,'l'); cupula(g,'l',(.150,.155,.105),'couro','couro2',46,(.045,0,-.035),(0,84),n=10,quina=.85); k,o,X,Z=cupula(g,'l',(.180,.172,.115),'ferro','aco',24,(-.006,0,.026),(0,82),n=8,m=3,lb=.034,quina=.72); furos(g,[(k(f,t),k(f,t)-o) for f,t in((38,-62),(58,-76),(58,-48),(40,-30),(60,-22))],'lava',W,.0155)
    for f,t,h in((12,60,.17),(44,12,.17)): a=k(f,t); cravo(g,a,(a-o)+Z*.05,.046,h,'aco',W,6)
    assenta(g,n0,'l')
    for l in 'lr':
        s=1 if l=='l' else -1; manga(g,l,xm,'couro',.012); a,b=J['lowerarm_'+l],J['hand_'+l]; cano(g,l,'ante',.02,.98,.012,'couro',None)
        if l=='l':
            cano(g,l,'ante',.04,.22,.026,'ferro','aco',.020); cano(g,l,'ante',.74,.97,.026,'ferro','aco',.022); faixas(g,l,.28,.70,3,'couro2',off=.018); p,d=no_membro(g,l,'ante',.48,60,.030); placa(g,p,d,(1,0,0),.036,.050,'ferro','aco',CHAPA,.012,{'lowerarm_l':1.}); furos(g,[(p+d*.014+A(x,0,0),d) for x in(-.020,.020)],'lava',{'lowerarm_l':1.},.013)
        else:
            placa_m(g,l,'ante',(.12,.40,.70,.97),(60,76,70,60),(.030,.026,.026,.034),'ferro','aco',60,lb=.024,quina=.008); [cravo(g,*no_membro(g,l,'ante',t,an,.036),.022,.065,'ferro',{'lowerarm_r':1.},5) for t in(.30,.55,.80) for an in(95,)]; P=[no_membro(g,l,'ante',t,an,.040)[0] for t,an in((.25,42),(.42,54),(.58,40),(.80,50))]; friso(g,np.array(P),a*.5+b*.5,'lava',.016,{'lowerarm_r':1.},h=.004)
        greva_atras(g,l,'couro2',None,.20,.40); cano(g,l,'canela',.66,.86,.030,'ferro','aco',.018); sp=sapato(g,l,'ferro','sola','ferro2',dentes=1); cravos_pe(g,sp,l,'aco',((0,-.165,.045),(.044,-.135,.042),(-.044,-.135,.042),(.064,-.085,.040),(-.064,-.085,.040)))
        for i,(t0,t1,w) in enumerate(((.38,.64,64),(.06,.40,66))): placa_m(g,l,'coxa',(t0,(t0+t1)/2,t1),(w-8,w,w-4),(.030+.012*i,.034+.012*i,.040+.012*i),'ferro','aco',18,v1=.03,lb=.026,W={'thigh_'+l:.9 if i==0 else .7,'pelvis':.1 if i==0 else .3},quina=.010)
        p,d=no_membro(g,l,'coxa',.18,72,.050); cravo(g,p,d+A(0,0,.2),.034,.085,'aco',{'thigh_'+l:.7,'pelvis':.3},5); placa_m(g,l,'coxa',(.68,.80,.92),(56,66,64),(.024,.030,.040),'ferro','aco',0,v0=-.05,lb=.018); furos(g,[no_membro(g,l,'coxa',t,an,.046) for t,an in((.80,-26),(.80,26),(.87,0))],'lava',{'thigh_'+l:1.},.0145)
        W={'calf_'+l:.7,'thigh_'+l:.3}; placa_m(g,l,'canela',(-.06,.08,.20),(52,72,70),(.050,.056,.050),'ferro','aco',0,v0=-.10,v1=.10,lb=.022,W=W,quina=.014); p,d=no_membro(g,l,'canela',.12,0,.066); chifre(g,[p-d*.01,p+d*.045-A(0,0,.008),p+d*.070+A(0,0,.045),p+d*.055+A(0,0,.120)],.042,'aco',W); 
        for an in(-80,80): p,d=no_membro(g,l,'canela',.08,an,.040); chifre(g,[p,p+d*.045+A(0,0,.006),p+d*.055+A(0,0,.085)],.030,'aco',W,m=6,n=6)
        placa_m(g,l,'canela',(.18,.27,.38),(84,88,84),(.050,.060,.048),'ferro','aco',0,v0=.13,v1=.13,lb=.030,W={'calf_'+l:1.},quina=.020); placa_m(g,l,'canela',(.66,.76,.86),(80,86,84),(.036,.040,.046),'ferro','aco',0,v0=-.05,v1=-.03,lb=.024,quina=.008)
        for i,t in enumerate((.46,.54,.62)): volta(g,J['calf_'+l]+(J['foot_'+l]-J['calf_'+l])*t,(0,0,1),.036,'couro',.008,.022,12,{'calf_'+l:1.},inc=.010*(1 if i%2 else -1),tom=1.12 if i%2 else .9)
        p,d=no_membro(g,l,'canela',.54,76,.034); placa(g,p,d,(0,0,1),.024,.046,'lava','ferro',CHAPA,.012,{'calf_'+l:1.})
    cinto(g,zc-.006,.070,'couro2',.014,.016)
    for an in(-62,62,-100,100,140,-140,180): d=A(S(rad(an)),-Co(rad(an)),0); p=g.c.raio(centro(g,zc-.006),d,.032)[0]; placa(g,p,d,(0,0,1),.034,.044,'ferro','aco',CHAPA,.012)
    o=noC(g,centro(g,zc-.010),(0,-1,0),.042); HX=((-1,0),(-.55,1),(.55,1),(1,0),(.55,-1),(-.55,-1)); placa(g,o,(0,-1,0),(0,0,1),.125,.090,'ferro2','aco',HX,.024); 
    for x in(-.046,0,.046): placa(g,o+A(x,-.030,0),(0,-1,0),(0,0,1),.0155,.050,'lava','ferro',HEXA,.008)
    R=[[noC(g,centro(g,z),(x*6,-1,0),.030) for x in(-w,0,w)] for z,w in((zc-.08,.070),(zc-.14,.055),(zc-.19,.020))]; chapa(g,R,centro(g,zc-.12)+A(0,.05,0),'ferro2','ferro',{'pelvis':1.},.016)
    sabre_fera(g,'pedra','fio','bronze','lava','ferro2','negro','ferro')
    return g,dict(BASE,**PELE,negro=(44,42,48),couro=(128,84,48),couro2=(72,58,52),ferro=(96,96,106),ferro2=(64,64,74),aco=(140,140,150),pedra=(66,62,68),bronze=(142,122,110),fio=(176,176,186),lava=(255,122,24),lava2=(255,190,40),boca=(255,110,20),ouro=(222,170,60),olho_f=(255,160,30)),dict(METAL,ferro=.55,ferro2=.45,aco=.65,bronze=.5),dict(lava=.9,lava2=1.,boca=.9,olho_f=1.)
# ---------------------------------------------------------------- alcateia
def espadao_lobo(g):
    W=AR; cabo(g,-.30,.16,.022,'couro',voltas=('couro2',-.24,.10,8)); V,F=tubo([(0,0,-.40),(0,0,-.345),(0,0,-.295)],[.006,.046,.020],4); g.poe(V,vira_(V,F),'aco',W); [placa(g,(0,.034*s,-.345),(0,s,0),(0,0,1),.018,.024,'verm','aco',LOSANGO,.006,W) for s in(-1,1)]
    for s in(-1,1): lamina(g,[(0,.175),(s*.10,.185),(s*.185,.165),(s*.235,.085)],[(0,.265),(s*.10,.265),(s*.215,.225),(s*.237,.083)],.034,'aco',lf=.5); lamina(g,[(s*.05,.198),(s*.10,.203),(s*.175,.184)],[(s*.05,.246),(s*.10,.246),(s*.190,.206)],.038,'verm',lf=.5); cabeca_fera(g,(0,.030*s,.235),(0,s,.05),(0,0,1),.064,W,'ferro','ferro2','boca')
    zs=[.25,.34,.40,.47,.62,.80,.97,1.03,1.12,1.40]; w=[.092,.135,.140,.106,.098,.112,.138,.120,.112,.004]
    for s in(-1,1): lamina(g,[(s*x,z) for x,z in zip(w,zs)],[(0,z) for z in zs],.020,'pedra','aco',lf=.34)
    risca_lamina(g,[(0,.30,.11),(0,.45,.066),(0,.62,.056),(0,.84,.060),(0,.90,.086),(0,1.03,.004)],'aco',.0190); risca_lamina(g,[(0,.30,.085),(0,.45,.044),(0,.62,.036),(0,.84,.040),(0,.89,.058),(0,1.005,.003)],'verm',.0235)
def thrh():
    J=juntas(RACA); zc=J['spine_01'][2]+.02; zb=.30; zg=J['spine_03'][2]+.175; xm=J['lowerarm_l'][0]+.075; g,J=base_([zc,J['spine_03'][2]-.14,zg],zb,manga_=xm); s3=J['spine_03'][2]; s2=J['spine_02'][2]
    g.nu(lambda C:['' if (z<zc-.06 and abs(x)<.36) or (z<zg-.03 and abs(x)<.20) else 'pele' for x,y,z in C]); c=rosto(g); cabelo_base(g,c); [mao(g,l) for l in 'lr']
    tronco_(g,zc,zg,'malha',.014); g.casca(lambda C:(C[:,2]<zg)&(C[:,2]>s3-.14)&(np.abs(C[:,0])<.235),.022,'verm'); g.casca(lambda C:(C[:,2]<zc)&(C[:,2]>zb-.03)&(np.abs(C[:,0])<.34),.014,'malha'); cano_bota(g,zb+.02,'malha',.018)
    faixa_t(g,[(.19,-.08,s3+.0),(.11,-.14,s3-.075),(0,-.16,s3-.125)],'aco',.036,.028,.012,espelha=1); faixa_t(g,[(.13,-.10,s3+.125),(.07,-.15,s3+.085),(0,-.16,s3+.055)],'aco',.026,.028,.010,espelha=1); faixa_t(g,[(.19,.08,s3-.02),(0,.14,s3-.10),(-.19,.08,s3-.02)],'aco',.034,.026,.011); faixa_t(g,[(.15,-.10,s2+.0),(0,-.16,s2-.035),(-.15,-.10,s2+.0)],'verm',.050,.018,.010); gola(g,'verm','aco',abre=.006)
    q=noC(g,centro(g,s3-.005),(0,-1,0),.030); cabeca_fera(g,q,(0,-1,.05),(0,0,1),.084,{'spine_03':.8,'spine_02':.2},'ferro','ferro2','boca')
    for l in 'lr':
        s=1 if l=='l' else -1; manga(g,l,xm,'malha',.014); n0,o0,X,W=ombro(g,l); tt=np.linspace(0,360,14)[:-1]
        k,o,X,Z=cupula(g,l,A(.165,.165,.11),'verm','aco',42,(.034,0,-.030),(0,82),n=10,lb=.026,tom=.92,quina=.82); pelego(g,None,A(0,0,1),0,'pelo',.130,.054,.018,.9,W,P=[k(76,t,-.008) for t in tt],N=[un((k(84,t)-o)*A(1,1,0)) for t in tt],cam=1,seed=6)
        k,o,X,Z=cupula(g,l,A(.188,.180,.125),'verm','aco',22,(-.006,0,.026),(0,80),n=10,lb=.036,quina=.80); friso(g,np.array([k(40,t,.001) for t in range(0,360,30)]),o,'aco',.026,W,1,.010)
        for f,t,h in((60,0,.095),(56,-46,.085),(56,46,.085)): a=k(f,t); cravo(g,a,a-o+A(0,0,.03),.034,h,'aco',W,5)
        a=k(84,0); chifre(g,[a-X*.02,a+X*.04+A(0,0,.005),a+X*.075+A(0,0,.055)],.036,'aco',W,m=6,n=5)
        # asa de aco atras do ombro
        b=o0-X*.045+A(0,.085,.090); R=[[b+X*(.010*0+x0)+A(0,y,z) for x0,y,z in L] for L in(((-.030,0,0),(.030,.0,-.01)),((-.045,.010,.085),(.040,.010,.075)),((-.030,.018,.165),(.075,.018,.150)),((.010,.022,.235),(.135,.022,.245)))]; 
        for e in(-.010,.010): chapa(g,np.array(R)+A(0,e,0),b+A(0,-e*9,.1),'verm','aco',W,.026,.008)
        assenta(g,n0,l); q=noC(g,A(0,0,s3+.085),(.95*s,-1,0),.060); d=un(A(.6*s,-1,0)); placa(g,q,d,(0,0,1),.030,.038,'verm','aco',LOSANGO,.014); corrente(g,[q-A(0,-.004,.030),q-A(-.006*s,-.014,.10),q-A(-.010*s,-.026,.20)],'aco',.0080,.038,{'spine_03':1.})
        cano(g,l,'ante',.16,.97,.014,'ferro2',None); placa_m(g,l,'ante',(.10,.36,.62),(56,66,58),(.032,.028,.032),'verm','aco',70,v0=-.06,lb=.026,quina=.010); cano(g,l,'ante',.66,.80,.026,'aco',None); cano(g,l,'ante',.84,.97,.022,'aco',None,tom=.9); [bola(g,*no_membro(g,l,'ante',.36,an,.038),.016,'aco',{'lowerarm_'+l:1.},m=6) for an in(45,95)]; [cravo(g,*no_membro(g,l,'ante',.20,an,.034),.020,.055,'aco',{'lowerarm_'+l:1.},5) for an in(70,)]
        tt_=np.linspace(-46,46,6); P=[no_membro(g,l,'coxa',.30,62+a,.040) for a in tt_]; pelego(g,None,A(0,0,1),0,'pelo',.120,.050,.018,.95,{'thigh_'+l:.62,'pelvis':.38},P=[p for p,_ in P],N=[d for _,d in P],cam=1,ang=(0,50),seed=3); tasseta(g,l,58,(.02,.18,.36),(40,52,50),'verm','aco',(.046,.052,.060),.032,.03); [bola(g,*no_membro(g,l,'coxa',t,an,.060),.015,'aco',{'thigh_'+l:.62,'pelvis':.38},m=6) for t,an in((.15,40),(.24,42),(.15,76),(.24,78))]
        p,W=joelheira(g,l,'verm','aco',(.120,.112,.095),lb=.036); cravo(g,p+A(0,.006,0),(0,-1,.12),.050,.075,'aco',W,4); placa_m(g,l,'canela',(.20,.44,.68,.88),(78,66,60,80),(.040,.028,.030,.040),'verm','aco',0,v0=.04,v1=-.05,lb=.034,quina=.014); P=[no_membro(g,l,'canela',.44+.08*(1-abs(a)/36),a,.042)[0] for a in(-36,-18,0,18,36)]; friso(g,np.array(P),J['calf_'+l]*.5+J['foot_'+l]*.5,'aco',.020,{'calf_'+l:1.},h=.006)
        for t,an in((.26,104),(.26,-104),(.70,104),(.70,-104)): p,d=no_membro(g,l,'canela',t,an,.022); pelego(g,None,A(0,0,1),0,'pelo',.095,.040,.016,.9,{'calf_'+l:1.},P=[p],N=[d],cam=1,ang=(0,10),seed=5)
        sp=sapato(g,l,'ferro2','sola2',dentes=0); garras(g,sp,l,'aco',r=.030,comp=.085); tira_pe(g,sp,l,-.050,'aco',.034,.02); greva_atras(g,l,'ferro2','aco')
    for z,cp,sd in((zc-.13,.20,3),): saia(g,zc-.05,lambda a:.15 if abs(a-180)>40 else .30,'malha',None,abre=.05,n=20,m=3,off=.018,coxa=.8)
    tabardo(g,zc-.06,.140,.120,.46,'verm',None,off=.052,m=6,curva_=1.); tabardo(g,zc-.06,.20,.20,.38,'verm','aco',tras=1,off=.030,ponta=.05); y=Y_tab(g,zc-.50); cabeca_fera(g,(0,y+.012,zc-.515),(0,-1,0),(0,0,1),.056,{'tab2':1.},'ferro','ferro2','boca')
    cinto(g,zc+.012,.032,'couro',.012,.018); cinto(g,zc-.028,.032,'couro',.012,.022,tom_=None) if 0 else cinto(g,zc-.028,.032,'couro',.012,.022); pelego(g,centro(g,zc-.0),(0,0,1),9,'pelo',.085,.046,.016,.3,None,.034,1,ang=(-34,34),seed=2,abre=1.); pelego(g,centro(g,zc-.05),(0,0,1),8,'pelo',.085,.046,.016,1.,None,.034,1,ang=(-34,34),seed=4)
    o=noC(g,centro(g,zc-.008),(0,-1,0),.050); placa(g,o,(0,-1,0),(0,0,1),.088,.100,'couro2','aco',((-.55,1),(.55,1),(1,.55),(.75,0),(1,-.6),(.5,-1),(-.5,-1),(-1,-.6),(-.75,0),(-1,.55)),.022,b=.66); placa(g,o-A(0,.022,0),(0,-1,0),(0,0,1),.026,.046,'aco','aco',LOSANGO,.012)
    for s in(-1,1): corrente_cai(g,.108*s,zc-.06,.28,off=.070)
    espadao_lobo(g)
    return g,dict(BASE,**PELE,verm=(168,26,32),malha=(70,66,74),aco=(178,178,188),ferro=(140,142,154),ferro2=(92,92,102),pedra=(60,58,64),pelo=(226,176,84),couro=(124,76,46),sola2=(110,110,120),boca=(140,20,22),olho_f=(255,200,40)),dict(METAL,verm=.3,ferro=.65,ferro2=.5,malha=.3,sola2=.5),dict(olho_f=.9)
_N=('thr0','thro','thrf','thrv','thrc','thre','thrl','thrh')
SKINS={k:globals()[k] for k in _N if k in globals()}
