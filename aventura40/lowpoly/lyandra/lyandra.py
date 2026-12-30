# Lyandra low poly: paladina elfa do sol, espada longa e escudo. Mesma tecnica do Dallarian (malha.py + pinta_lp.py).
import sys; sys.path[:0]=['/home/claude/lyandra_lp']; sys.path.append('/home/claude/lowpoly')
from malha import *; from pinta_lp import *
J={'Root':(V(0,0,0),V(0,.1,0)),'pelvis':(V(0,.01,.98),V(0,.01,1.05)),'spine_01':(V(0,.01,1.05),V(0,.01,1.16)),'spine_02':(V(0,.01,1.16),V(0,.01,1.27)),'spine_03':(V(0,.01,1.27),V(0,.012,1.44)),'neck_01':(V(0,.012,1.45),V(0,.008,1.53)),'head':(V(0,.008,1.53),V(0,0,1.72))}
for s,k in(('l',1),('r',-1)):
    q=lambda x,y,z:V(k*x,y,z); om,co,pu,no=q(.192,.015,1.400),q(.292,.022,1.142),q(.370,-.018,.908),q(.398,-.034,.826)
    J.update({f'clavicle_{s}':(q(.03,.01,1.41),om),f'upperarm_{s}':(om,co),f'lowerarm_{s}':(co,pu),f'hand_{s}':(pu,no),f'middle_01_{s}':(no,no+(no-pu)*.6)})
    qd,jo,to=q(.094,.01,.955),q(.136,-.006,.545),q(.166,.030,.135); J.update({f'thigh_{s}':(qd,jo),f'calf_{s}':(jo,to),f'foot_{s}':(to,q(.174,-.085,.030)),f'ball_{s}':(q(.174,-.085,.030),q(.180,-.17,.030))})
BO=[b for b in J if not b.startswith('middle')]
CE=dict(rosto=0,frente=1,saia=2,braco=3,perna=4,bota=5,cabelo=6,ombro=7,bracel=8,mao=9,cinto=10,costas=11,escudo=12,escv=13,espada=14,misc=15)
OURO,ABA,SOLA,ACO=(0,0,.5,.5),(.5,0,1,.5),(0,.5,.5,1),(.5,.5,1,1)
PC={}
def add(nome,m): PC[nome]=m; return m
def dup(nome,m): add(nome+'_l',m); add(nome+'_r',m.esp())
def liga(a,b,d=.95):   # mistura dois ossos ao longo da junta
    return lambda p,i:[(a,.5),(b,.5)]
FX=lambda x:(.5+x/.40); FZ=lambda z:(1.50-z)/.54   # projecao do tronco: x e z do modelo -> celula
def sup(a,rx,rf,rb,q=2.4):   # ponto do contorno; a em graus a partir da frente, + = esquerda dela
    r=math.radians(a); s,c=math.sin(r),math.cos(r); e=2/q; return np.sign(s)*abs(s)**e*rx,-np.sign(c)*abs(c)**e*(rf if c>0 else rb)
def painel(A,R,n,osso,rec=(0,0,1,1),esp=.007,cy=.008,cai=None):   # chapa curva com espessura; A angulos, R (z,rx,rf,rb)
    m=M(); I=[];K=[]
    for i,(z,rx,rf,rb) in enumerate(R):
        a_,b_=[],[]
        for j,a in enumerate(A):
            for L,g in((a_,0),(b_,-esp)):
                x,y=sup(a,rx+g,rf+g,rb+g); p=V(x,y+cy,z+(cai(a,i/(len(R)-1)) if cai else 0)); L.append(m.v(p,osso(p,i)))
        I.append(a_);K.append(b_)
    T=lambda i,j:cel(n,j/(len(A)-1),i/(len(R)-1),*rec); nr,na=len(R),len(A)
    for i in range(nr-1):
        for j in range(na-1):
            m.f((I[i][j],I[i+1][j],I[i+1][j+1],I[i][j+1]),[T(i,j),T(i+1,j),T(i+1,j+1),T(i,j+1)])
            if i>=nr-2 or esp>.01: m.f((K[i][j],K[i][j+1],K[i+1][j+1],K[i+1][j]),[T(i,j),T(i,j+1),T(i+1,j+1),T(i+1,j)])
        for j,s in((0,1),(na-1,-1)): q=(I[i][j],K[i][j],K[i+1][j],I[i+1][j]); t=[T(i,j),T(i,j),T(i+1,j),T(i+1,j)]; m.f(q[::s],t[::s])
    for j in range(na-1): m.f((I[-1][j],K[-1][j],K[-1][j+1],I[-1][j+1]),[T(nr-1,j)]*2+[T(nr-1,j+1)]*2)
    return m
def cadeia(a,c,p,L1,L2,seg,n,osso,rec=(0,0,1,1),tampa=(0,0)):   # membro inteiro numa peca so, sem emenda na junta; L: (t,rx,ry,dy,v)
    R=[]; a,c,p=[np.array(q,float) for q in(a,c,p)]
    for u,w,L in((a,c,L1),(c,p,L2)):
        for q in L: X,Y=eixos((c-a)/np.linalg.norm(c-a)+(p-c)/np.linalg.norm(p-c) if (L is L2 and q[0]==0) else w-u); X=X*np.sign(X[0] or 1); R.append(dict(c=u+(w-u)*q[0]+Y*q[3],rx=q[1],ry=q[2],X=X,Y=Y,v=q[4]))
    return loft(R,seg,n,osso,rec,tampa)
def rebite(c,nv,r,osso,rec=OURO,h=.6):   # tachinha facetada
    X,Y=eixos(nv,V(0,0,1) if abs(nv[2])<.9 else V(1,0,0)); m=M(); b=[(osso,1.)] if isinstance(osso,str) else osso; I=[m.v(np.array(c)+X*math.cos(t)*r+Y*math.sin(t)*r,b) for t in np.arange(6)*TAU/6]; t_=m.v(np.array(c)+un(nv)*r*h,b)
    for i in range(6):
        a,d=I[i],I[(i+1)%6]; n=np.cross(m.P[d]-m.P[a],m.P[t_]-m.P[a]); f=(a,d,t_) if n@nv>0 else (d,a,t_); m.f(f,[cel(15,.2+.08*i,.10 if (m.P[a]+m.P[d])[2]>2*c[2] else .55,*rec)]*3)
    return m
def bt(p,i=0):
    z=p[2]; L=[('pelvis',1.0),('spine_01',1.08),('spine_02',1.19),('spine_03',1.31)]
    for (a,za),(b_,zb) in zip(L,L[1:]):
        if z<=zb: k=np.clip((z-za)/(zb-za),0,1); return [(a,1-k),(b_,k)]
    return [('spine_03',1.)]
# contorno do escudo (metade direita da imagem), x,z ; medido na arte e desvirado do 3/4
ESC=[(0,.335),(.105,.283),(.212,.205),(.216,.09),(.202,-.03),(.168,-.150),(.108,-.268),(0,-.385)]
def monta():
    import cabeca_lya; ca,o,br,cb=cabeca_lya.monta_cabeca(); add('cabeca',ca); dup('orelha',o); dup('brinco',br); add('cabelo',cb)
    # ---- tronco: camisa vermelha por cima, corselete de couro com busto e cintura fina ----
    R=[(1.462,.066,.062,.062),(1.440,.120,.074,.084),(1.404,.172,.098,.104),(1.352,.176,.128,.108),(1.302,.170,.150,.102),(1.248,.148,.122,.096),(1.180,.122,.098,.084),(1.110,.112,.090,.080),(1.050,.128,.100,.092)]
    def fb(P,i,u):   # busto: dois volumes, vale no meio
        a=(u-.5)*360; k=(0,0,.2,.8,1.,.35,0,0,0)[i]
        if abs(a)<8: P=P+V(0,.016*k,0)
        elif abs(abs(a)-36)<8: P=P+V(0,-.010*k,0)
        return P
    t=loft([dict(c=(0,.008,z),rx=a,rf=f,rb=b,p=2.4) for z,a,f,b in R],10,1,bt,tampa=(1,0),forma=fb)
    for j,f in enumerate(t.F):   # projecao plana: frente na celula 1, costas na 11
        P=np.array([t.P[i] for i in f]); fr=P[:,1].mean()<.006; t.UV[j]=[cel(1 if fr else 11,FX(p[0]*(1.10 if 1 else 1)),FZ(p[2])) for p in P]
    add('tronco',t)
    def bq(p,i): k=np.clip((.99-p[2])/.09,0,1)*.6; s=np.clip(.5+p[0]/.10,0,1); return [('pelvis',1-k),('thigh_l',k*s),('thigh_r',k*(1-s))]
    add('quadril',loft([dict(c=(0,.010,z),rx=a,rf=f,rb=b,p=2.4) for z,a,f,b in((1.055,.124,.096,.088),(.985,.156,.100,.110),(.93,.150,.092,.100),(.885,.075,.055,.060))],10,4,bq,rec=(0,0,1,.12),tampa=(0,1)))
    # gola alta aberta em V
    A=[24,60,105,150,180,210,255,300,336]; g=M(); I=[]
    for i,a in enumerate(A):
        ab=min(a,360-a); fr=max(0,1-ab/60)
        for z,r,rr in((1.442-.012*fr,.076,0),(1.503-.012*fr,.079,0),(1.501-.012*fr,.071,0),(1.450,.066,0)): x,y=sup(a if a<=180 else a-360,r*1.0,r*.94,r*.98,2.1); I.append(g.v(V(x,y+.004,z),[('spine_03',.55),('neck_01',.45)]))
    for i in range(len(A)-1):
        k=4*i; u=[(i/8,(i+1)/8)[q] for q in(0,1)]; T=lambda q,v:cel(3,u[q],v,0,.80,1,1.)
        g.f((I[k],I[k+4],I[k+5],I[k+1]),(T(0,.95),T(1,.95),T(1,.05),T(0,.05))); g.f((I[k+1],I[k+5],I[k+6],I[k+2]),(T(0,.05),T(1,.05),T(1,.0),T(0,.0))); g.f((I[k+2],I[k+6],I[k+7],I[k+3]),(T(0,.5),T(1,.5),T(1,.95),T(0,.95)))
    for k,s in((0,1),(32,-1)): g.f((I[k],I[k+1],I[k+2],I[k+3])[::s],[cel(3,.02,.9)]*4)
    add('gola',g)
    # ---- saia vermelha aberta na frente ----
    def bs(p,i): fr=np.clip(.5-p[1]/.16,0,1); u=np.clip((1.02-p[2])/.25,0,1)**(.62-.28*fr)*(.80+.18*fr); s=np.clip(.5+p[0]/(.16-.08*fr),0,1); return [('pelvis',1-u),('thigh_l',u*s),('thigh_r',u*(1-s))]
    A=[2,20,46,76,106,138,180,222,254,284,314,340,358]; A=[a-360 if a>180 else a for a in A]
    def cs(a,t): ab=abs(a); return (-.034*t if ab<21 else -.012*t if ab<50 else 0)+(-.022*t if ab>130 else 0)
    abre=[0,.4,1.6,3.0]; sa=painel(A,[(1.050,.128,.102,.096),(.975,.172,.134,.138),(.890,.202,.166,.164),(.795,.220,.186,.180)],2,bs,esp=.006,cai=cs)
    for i,p in enumerate(sa.P):   # fenda abre para baixo
        t=np.clip((1.05-p[2])/.27,0,1)
        if p[1]<-.05 and abs(p[0])<.05: sa.P[i]=p+V(np.sign(p[0])*.018*t,0,0)
    add('saia',sa)
    # ---- abas de couro no quadril (frente-lado, e uma atras) ----
    ba=lambda p,i:bs(p,i) if i else [('pelvis',1.)]
    RA=[(1.040,.138,.110,.104),(.975,.184,.146,.150),(.905,.212,.176,.176)]
    ab=painel([23,50,80,108],RA,15,ba,rec=ABA,esp=.011,cai=lambda a,t:-.018*t*(a<30)); dup('aba',ab)
    # ---- cinto e fivela ----
    ci=loft([dict(c=(0,.008,z),rx=a,rf=f,rb=b,v=v,p=2.4) for z,a,f,b,v in((1.080,.120,.096,.086,0),(1.078,.134,.110,.099,.08),(1.026,.150,.121,.113,.92),(1.022,.13,.10,.095,1.))],10,10,'pelvis')
    g=OURO; y=-.120; E=np.eye(3)
    for c,h_ in(((0,y,1.086),(.041,.010,.009)),((0,y-.007,1.018),(.041,.010,.009)),((-.033,y-.004,1.052),(.009,.010,.034)),((.033,y-.004,1.052),(.009,.010,.034)),((-.014,y-.006,1.052),(.013,.007,.005))): ci.junta(caixa(c,h_,15,'pelvis',.003,rec=g))
    add('cinto',ci)
    # ---- ombreiras: uma placa cada, dois rebites, tira ----
    om=J['upperarm_l'][0]; ob=[('clavicle_l',.40),('upperarm_l',.60)]; an=.52; Xo=V(math.cos(an),0,-math.sin(an)); Zo=V(math.sin(an),0,math.cos(an)); Yo=V(0,1,0); c0=om+Xo*.012-Zo*.012; L=[]
    for h_,q_,v in((.086,.36,.05),(.072,.68,.28),(.036,.95,.62),(-.016,1.06,.97)): L.append(dict(c=c0+Zo*h_+Xo*(.006 if h_<0 else 0),rx=.112*q_,ry=.108*q_,X=Xo,Y=Yo,v=v))
    omb=loft(L,8,7,lambda p,i:ob,rec=(0,0,.94,1),tampa=(1,0),p=2.5,fase=.5); u=L[-1]
    omb.junta(loft([dict(c=u['c'],rx=u['rx'],ry=u['ry'],X=Xo,Y=Yo,v=.97),dict(c=u['c']-Zo*.012,rx=u['rx']*1.03,ry=u['ry']*1.03,X=Xo,Y=Yo,v=.99),dict(c=u['c']-Zo*.012,rx=u['rx']*.90,ry=u['ry']*.90,X=Xo,Y=Yo,v=1.),dict(c=u['c']+Zo*.02,rx=u['rx']*.86,ry=u['ry']*.86,X=Xo,Y=Yo,v=1.)],8,7,lambda p,i:ob,rec=(0,0,.94,1),p=2.5,fase=.5))
    for x_ in(-.050,-.012): omb.junta(rebite(c0+Xo*x_-Yo*.098+Zo*.020,un(V(0,-1,.35)),.0125,ob))
    dup('ombreira',omb)
    cb_=lambda p,i:[('spine_03',.8),('clavicle_l',.2)]
    dup('tira',tubo([V(.078,-.114,1.362),V(.088,-.092,1.420),V(.094,-.040,1.462),V(.094,.030,1.466),V(.092,.086,1.430),V(.088,.112,1.372)],[.026,.028,.028,.028,.028,.026],4,10,cb_,ref=[V(0,-1,.2),V(0,-1,.6),V(0,-.4,1),V(0,.3,1),V(0,.9,.6),V(0,1,.2)],ach=.30))
    # ---- bracos: malha escura, manga vermelha curta, faixas de couro ----
    a,c,p=J['upperarm_l'][0],J['upperarm_l'][1],J['lowerarm_l'][1]; ju=[('upperarm_l',.5),('lowerarm_l',.5)]
    br=cadeia(a,c,p,[(.20,.049,.053,0,.44),(.45,.048,.052,0,.52),(.80,.041,.045,0,.62),(.93,.040,.044,0,.66)],[(0,.041,.045,0,.68),(.08,.042,.046,0,.70),(.30,.046,.050,.003,.75),(1.,.030,.032,0,.80)],6,3,lambda p,i:[('upperarm_l',1.)] if i<4 else ju if i==4 else [('lowerarm_l',1.)])
    mb=lambda p,i:[('upperarm_l',1.)]
    br.junta(membro(a-(c-a)*.10,a+(c-a)*.60,[(0,.056,.064,0,0),(.25,.070,.078,0,.08),(.60,.072,.080,0,.20),(1.,.084,.092,0,.36),(1.0,.074,.082,0,.375),(.86,.060,.066,0,.39)],6,3,mb,tampa=(1,0))); dup('braco',br)
    dup('bracelete',membro(c+(p-c)*.20,p+(p-c)*.02,[(0,.043,.047,.002,0),(.01,.054,.059,.002,.02),(.26,.054,.058,.002,.25),(.27,.050,.054,.002,.26),(.52,.050,.054,0,.50),(.53,.046,.050,0,.51),(.77,.045,.048,0,.75),(.78,.041,.045,0,.76),(.99,.040,.043,0,.98),(1.,.032,.034,0,1.)],6,8,'lowerarm_l'))
    # ---- maos fechadas, luva escura ----
    d=un(p-c); X,Y=eixos(d); X=X*np.sign(X[0]); E=np.stack([X,Y,-d],1); h0=J['hand_l'][0]; ma=caixa(h0+d*.044,(.034,.047,.046),9,'hand_l',.011,E,rec=(0,0,.5,1))
    for i in range(4): ma.junta(caixa(h0+d*.082-X*.022+Y*(-.0345+.023*i),(.031,.0112,.022),9,'hand_l',.004,E,rec=(.5,0,1,.5)))
    ma.junta(caixa(h0+d*.050-X*.030-Y*.048,(.016,.013,.030),9,'hand_l',.005,E,rec=(.5,0,1,.5))); dup('mao',ma); J['PEG_l']=h0+d*.074-X*.030; J['PEG_r']=J['PEG_l']*V(-1,1,1)
    # ---- pernas ----
    a,c,p=J['thigh_l'][0],J['calf_l'][0],J['calf_l'][1]; ju2=[('thigh_l',.5),('calf_l',.5)]
    pe=cadeia(a+V(0,0,.02),c,p,[(0,.076,.086,.002,0),(.22,.084,.092,.002,.14),(.50,.077,.084,-.002,.30),(.80,.060,.066,-.004,.46),(.93,.055,.061,-.004,.51)],[(0,.055,.061,-.003,.54),(.07,.055,.061,0,.57),(.20,.060,.068,.008,.64),(.40,.058,.066,.010,.72)],6,4,lambda p,i:[('thigh_l',1.)] if i<5 else ju2 if i==5 else [('calf_l',1.)],rec=(0,.12,1,1)); dup('perna',pe)
    # ---- botas altas de cano dobrado, folga no tornozelo e salto ----
    bo=membro(c+(p-c)*.16,p+V(0,0,-.03),[(0,.064,.070,.006,0),(.01,.078,.085,.006,.01),(.06,.084,.091,.006,.05),(.235,.080,.087,.008,.22),(.24,.066,.073,.008,.24),(.45,.064,.072,.008,.42),(.68,.052,.058,.004,.58),(.73,.060,.066,.002,.62),(.80,.050,.056,.002,.66),(.85,.058,.066,.000,.69),(.95,.051,.060,-.002,.72),(1.0,.050,.062,-.004,.74)],6,5,'calf_l')
    fo=J['foot_l'][0]; bf=lambda q,i:[('foot_l',1.)] if q[1]>-.085 else [('foot_l',.35),('ball_l',.65)]
    pf=[(.092,.034,.050,.112,0),(.066,.046,.042,.136,0),(.010,.050,.036,.150,.001),(-.045,.049,.022,.124,.004),(-.100,.056,.014,.092,.008),(-.155,.054,.014,.070,.011),(-.205,.036,.016,.050,.012)]
    bo.junta(loft([dict(c=(fo[0]+dx,y,(zt+zb)/2),rx=w,rf=(zt-zb)/2,rb=(zt-zb)/2,X=V(1,0,0),Y=V(0,0,-1),v=.75+.24*i/6,p=3.0) for i,(y,w,zb,zt,dx) in enumerate(pf)],6,5,bf,tampa=(1,1)))
    bo.junta(loft([dict(c=(fo[0]+dx,y,(zb+zt)/2),rx=w,rf=(zt-zb)/2,rb=(zt-zb)/2,X=V(1,0,0),Y=V(0,0,-1),v=i/4,p=6) for i,(y,w,zb,zt,dx) in enumerate(((.012,.050,.018,.040,.001),(-.045,.052,.004,.026,.004),(-.100,.060,0,.018,.008),(-.160,.058,0,.018,.011),(-.213,.038,.004,.022,.012)))],4,15,bf,rec=(.02,.5,.42,1),tampa=(1,1),fase=.5))
    bo.junta(caixa((fo[0],.058,.022),(.043,.040,.022),15,'foot_l',.004,rec=SOLA)); dup('bota',bo)
    # ---- espada: pegada em 0, lamina para +z, fio em +-x ----
    H='ESPADA'; es=membro((0,0,-.090),(0,0,.062),[(0,.0145,.0125),(.5,.0165,.014),(1,.0145,.0125)],6,14,H,rec=(.75,0,1,.55))
    Z=[(.075,.034,.0100),(.50,.030,.0085),(.735,.026,.0070),(.860,0,0)]; I=[]
    for z,w,e in Z[:3]: I.append([es.v(V(*q,z),[(H,1.)]) for q in((-w,0),(0,-e),(w,0),(0,e))])
    pt_=es.v(V(0,0,Z[3][0]),[(H,1.)])
    for i in range(3):
        for j in range(4):
            k=(j+1)%4; r=(0,0,.25,1) if j in(0,2) else (.25,0,.5,1); v0,v1=(1-(Z[i][0]-.075)/.785),(1-(Z[i+1][0]-.075)/.785); T=lambda u,v:cel(14,u,v,*r)
            if i<2: es.f((I[i][j],I[i][k],I[i+1][k],I[i+1][j]),(T(0,v0),T(1,v0),T(1,v1),T(0,v1)))
            else: es.f((I[i][j],I[i][k],pt_),(T(0,v0),T(1,v0),T(.5,v1)))
    es.junta(tubo([V(-.118,0,.112),V(-.100,0,.082),V(-.050,0,.066),V(0,0,.068),V(.050,0,.066),V(.100,0,.082),V(.118,0,.112)],[.005,.012,.0155,.0175,.0155,.012,.005],6,15,H,rec=OURO,ref=V(0,-1,0),ach=1.)); es.junta(caixa((0,0,.072),(.022,.019,.018),15,H,.006,rec=OURO))
    es.junta(membro((0,0,-.086),(0,0,-.138),[(0,.015,.015),(.25,.026,.026),(.70,.026,.026),(1,.012,.012)],6,15,H,rec=OURO,tampa=(1,1))); add('espada',es)
    # ---- escudo: frente para -y, z para cima, origem no antebraco ----
    H='ESCUDO'; b=[(H,1.)]; e=M(); C=ESC+[(-x,z) for x,z in ESC[1:-1][::-1]]; n=len(C); EU=lambda x,z:cel(12,.5+x/.46,(.345-z)/.74); bo_=lambda x:.040*(1-(x/.216)**2)
    cen=V(0,0,.0); f0=[];f1=[];f2=[];f3=[];tr=[]
    for x,z in C:
        dn=V(x,0,z+.01); q=.034/np.linalg.norm(dn); xi,zi=x*(1-q*1.05),z-dn[2]*q*(1.25 if abs(x)<.01 else 1.); y=-bo_(x)
        f0.append(e.v(V(x,y+.012,z),b)); f1.append(e.v(V(x*.985,y-.012,z*.99),b)); f2.append(e.v(V(xi,-bo_(xi)-.012,zi),b)); f3.append(e.v(V(xi,-bo_(xi)-.002,zi),b)); tr.append((xi,zi))
    for i in range(n):
        j=(i+1)%n
        for A_,B_,w in((f0,f1,1),(f1,f2,0),(f2,f3,1)): q=(A_[i],A_[j],B_[j],B_[i]); e.f(q,[EU(e.P[k][0],e.P[k][2]) if not w else EU(e.P[k][0]*.97,e.P[k][2]*.97) for k in q])
    esp=[e.v(V(0,-.044,z),b) for z in(.15,-.12)]   # nervura do meio
    def tri(*q): e.f(q,[EU(e.P[k][0],e.P[k][2]) for k in q])
    fr=len(e.F); up,dn=esp
    for i in range(3): tri(f3[i],up,f3[i+1]); tri(f3[-i],f3[-i-1],up)
    for s in(1,-1):
        g_=[f3[(s*i)%n] for i in range(8)]; T_=[(g_[3],up,dn),(g_[3],dn,g_[4]),(g_[4],dn,g_[5]),(g_[5],dn,g_[6]),(g_[6],dn,g_[7])]
        for t_ in T_: tri(*(t_ if s>0 else t_[::-1]))
    fb_=len(e.F); cb2=e.v(V(0,-.026,-.0),b)
    for i in range(n): j=(i+1)%n; q=(cb2,f0[i],f0[j]); e.f(q,[cel(13,.5+e.P[k][0]/.46,(.345-e.P[k][2])/.74) for k in q])
    for j in range(len(e.F)):
        P=np.array([e.P[i] for i in e.F[j]]); nn=np.cross(P[1]-P[0],P[2]-P[0]); ce=P.mean(0)
        if j<fr: k=(j%3); al=ce*V(1,0,1) if k==0 else V(0,-1,0) if k==1 else -ce*V(1,0,1)
        elif j<fb_: al=V(0,-1,0)
        else: al=V(0,1,0)
        if nn@al<0: e.F[j]=e.F[j][::-1]; e.UV[j]=e.UV[j][::-1]
    for i in range(n):   # rebites do aro
        x,z=(np.array(C[i])+tr[i])/2; e.junta(rebite(V(x,-bo_(x)-.012,z),V(0,-1,0),.0105,H,ACO,.7))
    e.junta(caixa((.0,.0,-.0),(.012,.012,.075),13,H,.004)) ; add('escudo',e)
    return PC
# ================= PINTURA =================
PE,VE,CO,CL,OU,MA,LU,ACO_=(240,170,124),(158,30,32),(124,68,38),(176,104,58),(222,164,52),(72,60,68),(58,48,54),(176,174,182)
def pesponto(c,pts,l=5,a=17,b=11,cor=(240,176,60)):   # costura dourada tracejada, com sombra
    def f(d,k):
        r=0; on=True; res=a
        for (x0,y0),(x1,y1) in zip(pts,pts[1:]):
            L=math.hypot(x1-x0,y1-y0); t=0
            while t<L:
                s=min(res,L-t)
                if on: d.line([((x0+(x1-x0)*t/L)*k,(y0+(y1-y0)*t/L)*k),((x0+(x1-x0)*(t+s)/L)*k,(y0+(y1-y0)*(t+s)/L)*k)],fill=255,width=int(l*k))
                t+=s; res-=s
                if res<=1e-6: on=not on; res=a if on else b
    m=mk(f); c=tom(c,1-.40*np.clip(np.roll(m,3,0)-m,0,1)); return mist(c,np.ones_like(c)*V3(*cor)/255,m*.95)
def planos(c,L,b=.6):   # placas de sombra/luz com borda dura, como na arte
    for pts,a in L: c=tom(c,1+a*mk(poli(pts),b=b))
    return c
def fenix(P):   # P(x,y): coordenadas do recorte da arte (px) -> celula
    def f(d,k):
        q=lambda L:d.polygon([tuple(v*k for v in P(*p)) for p in L],fill=255)
        q([(535,508),(560,515),(585,540),(590,570),(582,600),(580,650),(588,720),(600,765),(622,775),(640,750),(648,700),(655,685),(690,660),(720,600),(728,540),(716,466),(745,510),(760,570),(752,620),(730,672),(708,694),(745,672),(770,640),(782,610),(788,650),(778,690),(750,725),(712,742),(700,768),(745,765),(780,742),(778,775),(755,805),(720,820),(672,826),(700,848),(738,852),(715,872),(680,876),(645,862),(660,880),(680,898),(650,898),(630,880),(618,856),(600,890),(598,930),(604,970),(625,1005),(658,1035),(628,1036),(632,1076),(612,1050),(604,1022),(606,1090),(598,1130),(584,1182),(562,1130),(552,1085),(554,1025),(544,1045),(524,1076),(522,1036),(490,1030),(525,1005),(550,970),(555,930),(550,890),(526,856),(505,885),(475,892),(440,886),(470,870),(492,838),(450,858),(400,860),(348,830),(395,828),(435,802),(380,800),(320,780),(285,740),(272,708),(320,738),(365,746),(405,742),(330,700),(275,650),(250,590),(250,540),(280,590),(330,635),(378,664),(330,600),(300,540),(296,480),(315,430),(346,405),(336,440),(338,490),(360,550),(405,615),(475,680),(484,730),(505,765),(530,772),(548,740),(553,690),(552,640),(545,612),(525,595),(510,588),(496,596),(490,588),(500,575),(478,566),(444,562),(490,542),(478,515),(454,476),(490,505),(508,528)])
        q([(585,540),(620,525),(644,486),(636,530),(612,552),(650,576),(615,578),(612,598),(585,585)])
    return f
def atlas():
    X,Yy=np.meshgrid(np.arange(T),np.arange(T)); C=[None]*16; x=X/T; y=Yy/T; um=lambda c:np.ones((T,T,3))*V3(*c)/255
    bl=lambda a,b,sx,sy:np.exp(-((X-a)/sx)**2-((Yy-b)/sy)**2)
    # ---- rosto ----
    px=lambda a,z:(256+a*512/190,(235-z)*512/310); c=base(PE,cima=.03,baixo=.03,br=.008,sx=40,sy=16); c=mist(c,um((222,118,92)),.26*(bl(*px(56,94),44,26)+bl(*px(-56,94),44,26))); c=tom(c,1-.16*bl(*px(0,86),30,9)+.10*bl(*px(0,112),12,40)-.05*bl(*px(0,205),190,40))
    c=tom(c,1-.13*mk(poli([px(-14,47),px(14,47),px(9,40),px(-9,40)]),b=1.5))
    for k in(1,-1):
        q=lambda *L:[px(k*a,z) for a,z in L]; elx=lambda a,z,rx,rz:mk(lambda d,w:d.ellipse([(px(a,0)[0]-rx)*w,(px(0,z)[1]-rz)*w,(px(a,0)[0]+rx)*w,(px(0,z)[1]+rz)*w],fill=255),b=.4)
        c=mist(c,um((196,104,76)),.55*mk(poli(q((15,126),(24,139),(42,148),(60,146),(71,141),(60,134),(30,130))),b=3))   # sombra da palpebra
        ol=mk(poli(q((17,121),(24,127),(36,132),(48,133),(59,130.5),(63,127),(54,118),(40,115),(27,116))),b=.4); c=mist(c,um((250,244,232)),ol)
        c=mist(c,um((14,74,38)),elx(k*40,125,25,20)*ol); c=mist(c,um((40,176,70)),elx(k*40,124.5,21,17)*ol); c=mist(c,um((132,236,96)),elx(k*40,119.5,14,7)*ol); c=mist(c,um((10,26,16)),elx(k*40,125.5,8,9)*ol); c=mist(c,um((255,255,255)),elx(k*40-5,128.5,4.5,3.5)*ol)
        c=tom(c,1-.35*ol*np.clip((px(0,129.5)[1]-Yy)/8,0,1))
        c=mist(c,um((34,16,18)),mk(poli(q((13,118),(22,127.5),(35,135),(49,137),(60,134.5),(72,141),(68,132),(64,126),(57,129),(48,131),(36,129.5),(25,124.5),(18,119.5))),b=.5))   # delineado gatinho
        c=mist(c,um((34,16,18)),.75*mk(linha(q((64,126),(55,117.5),(43,114.5)),3),b=.6)); c=mist(c,um((150,74,54)),.6*mk(linha(q((20,133),(35,142),(51,144),(63,140)),3),b=.8))
        c=mist(c,um((66,30,20)),mk(poli(q((12,147),(13,154.5),(31,161.5),(52,171.5),(62,167),(75,154),(61,161.5),(51,165),(31,154.5))),b=.5))   # sobrancelha fina arqueada
        c=mist(c,um((128,52,40)),.85*elx(k*6,89.5,5.5,2.6))
    la=um((168,66,50)); c=mist(c,la,mk(poli([px(*p) for p in((-27,65),(-14,73),(-5,76.5),(0,74),(5,76.5),(14,73),(27,66),(12,62),(0,61),(-12,62))]),b=.5)); c=mist(c,um((204,92,72)),mk(poli([px(*p) for p in((-26,64.5),(-12,62),(0,61),(12,62),(26,65.5),(14,52),(5,49),(-5,49),(-14,52))]),b=.6)); c=mist(c,um((236,140,112)),.75*mk(poli([px(*p) for p in((-11,58.5),(0,59),(9,58.5),(5,54.5),(-6,54.5))]),b=1.2))
    c=mist(c,um((74,28,24)),mk(linha([px(*p) for p in((-33,68),(-27,64.5),(-12,62.5),(0,61.3),(12,62.5),(27,65.5),(34,70.5))],3.2),b=.5))
    for u0,l_,sal in((0,1.10,0),(.25,1.0,0),(.5,.94,1),(.75,.72,0)):
        m=((Yy>.905*T)&(x>=u0)&(x<u0+.25)).astype(float); c=mist(c,tom(um((230,128,98)) if sal else um(PE),np.ones((T,T))*l_),m)
    C[0]=c
    # ---- tronco frente / costas (projecao plana) ----
    P=lambda a,z:(FX(a*1.10)*T,FZ(z)*T); couro=lambda b_=.02:base(CO,cima=.10,baixo=.18,br=b_,sx=30,sy=10); verm=lambda:base(VE,cima=.10,baixo=.10,br=.02,sx=30,sy=12)
    def rebordo(c,L,l=9): m=mk(linha(L,l)); c=tom(c,1-.45*np.clip(G(np.roll(m,3,0),2.5)*1.3-m,0,1)); c=mist(c,tom(um(CL),1.05-.0*y),m); return tom(c,1-.35*np.clip(m-np.roll(m,-2,0),0,1))
    esp_=lambda L:[(-a,z) for a,z in L]
    c=couro(); so=[(-.2,1.31),(-.16,1.30),(-.105,1.285),(-.052,1.268),(-.03,1.24),(-.05,1.20),(-.10,1.18),(-.2,1.17)]
    for g in(1,-1):   # planos do couro, como na arte
        q=lambda L:[P(g*a,z) for a,z in L]; c=planos(c,[(q([(.02,1.300),(.06,1.312),(.11,1.300),(.17,1.31),(.17,1.36),(.10,1.37),(.03,1.345)]),.20),(q([(.012,1.262),(.05,1.246),(.09,1.255),(.2,1.27),(.2,1.20),(.08,1.215),(.012,1.225)]),-.22),(q([(.10,1.215),(.2,1.20),(.2,1.02),(.085,1.02),(.07,1.12)]),-.16)])
        c=tom(c,1-.38*mk(linha(q([(.078,1.375),(.088,1.30),(.066,1.20),(.052,1.12),(.060,1.03)]),4),b=.7)); c=tom(c,1+.22*mk(linha(q([(.083,1.375),(.093,1.30),(.071,1.20),(.057,1.12),(.065,1.03)]),3),b=.7))
    dec=[(-.128,1.52),(-.112,1.400),(-.066,1.366),(0,1.312),(.066,1.366),(.112,1.400),(.128,1.52)]; m=mk(poli([P(*p) for p in dec])); c=mist(c,tom(verm(),1-.25*np.exp(-((Yy-P(0,1.45)[1])/30.)**2)),m)
    pv=[(-.040,1.50),(-.034,1.44),(0,1.362),(.034,1.44),(.040,1.50)]; m=mk(poli([P(*p) for p in pv])); c=mist(c,tom(um(PE),.95-.10*(np.abs(X-256)<7)*(Yy>P(0,1.43)[1])),m); c=tom(c,1-.45*mk(linha([P(*p) for p in pv],4),b=.8))
    for g in(1,-1): c=pesponto(c,[P(g*a,z) for a,z in((.058,1.50),(.050,1.44),(.013,1.350),(.010,1.33))],4.5)
    c=rebordo(c,[P(*p) for p in dec],10)
    for g in(1,-1): c=rebordo(c,[P(g*a,z) for a,z in((.150,1.42),(.140,1.36),(.150,1.315),(.19,1.29))],8)
    m=mk(poli([P(*p) for p in((-.011,1.312),(.011,1.312),(.013,1.03),(-.013,1.03))])); c=mist(c,um((44,34,38)),m)
    for g in(1,-1): c=rebordo(c,[P(g*.020,1.318),P(g*.021,1.02)],8)
    for z in np.arange(1.292,1.06,-.0455):
        for g in(1,-1): c=rebordo(c,[P(-.027*g,z+.013),P(.027*g,z-.013)],9.5)
    C[1]=tom(c,1-.30*np.clip((Yy-.80*T)/(.12*T),0,1))
    c=couro(); m=mk(poli([P(*p) for p in((-.128,1.52),(-.112,1.41),(-.06,1.385),(.06,1.385),(.112,1.41),(.128,1.52))])); c=mist(c,verm(),m)
    for g in(1,-1):
        q=lambda L:[P(g*a,z) for a,z in L]; c=planos(c,[(q([(.0,1.36),(.10,1.37),(.17,1.33),(.13,1.27),(0,1.29)]),.16),(q([(0,1.20),(.08,1.22),(.2,1.20),(.2,1.03),(0,1.03)]),-.16)]); c=rebordo(c,q([(.150,1.42),(.140,1.36),(.150,1.315),(.19,1.29)]),8); c=tom(c,1-.36*mk(linha(q([(.07,1.385),(.085,1.30),(.055,1.12),(.06,1.03)]),4),b=.7))
    c=rebordo(c,[P(*p) for p in((-.128,1.52),(-.112,1.41),(-.06,1.385),(.06,1.385),(.112,1.41),(.128,1.52))],10); c=tom(c,1-.40*mk(linha([P(0,1.385),P(0,1.03)],4),b=.7)); C[11]=c
    # ---- saia: u ao longo da volta, 0 e 1 = fenda da frente ----
    c=base(VE,cima=.04,baixo=.12,br=.02,sx=12,sy=50); 
    for a,b_,w in((.13,.17,.022),(.30,.27,.03),(.43,.45,.03),(.57,.55,.03),(.70,.73,.03),(.87,.83,.022)): c=planos(c,[([(a*T,40),((b_-w)*T,520),((b_+w)*T,520)],-.20)]); c=planos(c,[([((a+.05)*T,120),((b_+w)*T,520),((b_+w*2.6)*T,520)],.10)])
    c=tom(c,1-.30*(Yy>497)); c=pesponto(c,[(15,0),(17,462),(495,462),(497,0)],7,20,13); C[2]=tom(c,1-.35*np.clip((190-Yy)/60,0,1))
    # ---- braco: 0-.375 manga, .40-.80 malha escura, .80-1 gola ----
    c=base(VE,cima=.10,baixo=.0,br=.02,sx=30,sy=14); c=planos(c,[([(120,40),(190,60),(170,200),(90,200)],.18),([(330,30),(400,30),(440,200),(300,200)],-.16)]); c=tom(c,1-.45*(y>.372)); c=pesponto(c,[(-5,158),(520,158)],7,24,15)
    ml=tom(base(MA,cima=0,baixo=0,br=.03,sx=30,sy=9),1+.10*np.cos((x-.5)*TAU)); ml=planos(ml,[([(150,215),(240,225),(210,330),(140,300)],.28),([(300,320),(400,335),(360,350),(290,342)],-.25),([(150,345),(260,338),(250,356),(160,362)],.22)]); c=mist(c,ml,G((y>.395).astype(float),.5))
    gl=base(VE,cima=0,baixo=0,br=.015); c=mist(c,tom(gl,1.08-.10*(y>.9)),G((y>.797).astype(float),.5)); c=pesponto(c,[(6,520),(9,425),(503,425),(506,520)],6,17,11); C[3]=c
    # ---- perna ----
    c=base(MA,cima=.05,baixo=.12,br=.03,sx=26,sy=12); c=tom(c,1+.10*np.cos((x-.5)*TAU)); c=planos(c,[([(150,70),(235,70),(215,300),(170,280)],.26),([(330,60),(420,60),(380,300),(330,290)],-.16),([(170,320),(250,300),(330,322),(260,336)],-.22),([(200,335),(262,342),(240,400),(195,385)],.22)]); C[4]=c
    # ---- bota ----
    c=base((134,76,42),cima=.05,baixo=.12,br=.03,sx=24,sy=10); c=tom(c,1+.10*np.cos((x-.5)*TAU)); du=G((y<.235).astype(float),.6); c=mist(c,tom(um((172,102,58)),1.06-.25*(y/.235)-.14*(np.abs(y-.13)<.012)),du); c=borda(c,du,(222,158,98),5,.8); c=tom(c,1-.45*np.clip((y-.235)/.01,0,1)*np.clip((.30-y)/.05,0,1))
    c=planos(c,[([(165,150),(250,150),(235,300),(180,300)],.20),([(150,322),(256,306),(370,322),(256,332)],.20),([(130,340),(256,330),(390,342),(256,350)],-.26),([(160,356),(256,346),(360,356),(256,362)],.16)]); c=tom(c,1-.30*mk(linha([(0,452),(140,446),(256,436),(372,446),(512,452)],4),b=.8)); C[5]=c
    # ---- cabelo ruivo: v 0 claro -> 1 escuro ----
    ks=[(0,(206,96,42)),(.22,(178,72,30)),(.42,(146,54,23)),(.64,(106,36,17)),(.88,(74,24,12)),(1,(60,19,10))]; C[6]=np.stack([np.interp(y,[k for k,_ in ks],[q[i]/255 for _,q in ks]) for i in range(3)],-1)
    # ---- ombreira: u=.5 frente ----
    c=base((144,84,46),cima=.16,baixo=.12,br=.03,sx=30,sy=12); c=planos(c,[([(-5,-5),(517,-5),(517,150),(380,190),(256,170),(120,200),(-5,170)],.14)]); c=tom(c,1-.38*mk(linha([(300,0),(300,260),(290,440)],4),b=.7)); c=tom(c,1+.2*mk(linha([(305,0),(305,260),(295,440)],3),b=.7)); e=G((y>.90).astype(float),.6); c=mist(c,um(CL),e); c=tom(c,1-.35*(np.abs(y-.895)<.006)); c=pesponto(c,[(-5,428),(520,428)],6,17,11,(224,150,72)); C[7]=c
    # ---- tiras do antebraco ----
    c=base((152,88,50),cima=0,baixo=0,br=.03,sx=26,sy=7); s=y%.25/.25; c=tom(c,1.14-.34*s+.10*np.cos((x-.5)*TAU)); c=tom(c,1-.42*(s>.93)); c=tom(c,1+.18*(s<.07)); c=tom(c,1-.22*mk(lambda d,k:[d.line([(0,(a+34)*k),(512*k,(a+6)*k)],fill=255,width=3*k) for a in(60,188,316,444)],b=.8)); C[8]=c
    # ---- luva ----
    c=base(LU,cima=.16,baixo=.20,br=.03,sx=14,sy=12); ln=np.clip(sum(np.exp(-((X-a)/3.)**2) for a in(66,128,190))*(X<256)*(Yy>230),0,1); c=tom(c,1-.35*ln+.25*mk(poli([(50,40),(200,40),(180,150),(70,150)]),b=1)); e=((X%256<9)|(X%256>247)|(Yy%256<9)).astype(float); c=tom(c,1+.35*G(e,2)); C[9]=c
    # ---- cinto ----
    c=base((118,66,36),cima=.08,baixo=.16,br=.03,sx=34,sy=8); e=((Yy<52)|(Yy>460)).astype(float); c=mist(c,um(CL),G(e,.8)*.9); c=tom(c,1-.35*np.exp(-((Yy-60)/6.)**2)+.0)
    for a in(300,340,380): c=tom(c,1-.6*mk(lambda d,k:d.ellipse([(a-5)*k,240*k,(a+5)*k,272*k],fill=255)))
    C[10]=c
    # ---- escudo ----
    P2=lambda a,z:((.5+a/.46)*T,(.345-z)/.74*T); c=base((156,28,28),cima=.12,baixo=.18,br=.03,sx=5,sy=60)
    for i,a in enumerate((-.15,-.10,-.05,0,.05,.10,.15)):
        X0=P2(a,0)[0]; c=tom(c,1+(.10,-.06,.04,-.08,.08,-.04,.06)[i]*((X>X0)&(X<X0+56))); c=tom(c,1-.55*mk(linha([(X0,0),(X0,512)],3.2),b=.5)); c=tom(c,1+.28*mk(linha([(X0+3.5,0),(X0+3.5,512)],2),b=.5))
    # fenix: recorte da arte (190 px = 950) com o centro em (575,790), desvirada do 3/4
    fe=mk(fenix(lambda a,b_:(256+(a-572-(b_-790)*.045)*.585*(1.0 if a<572 else 1.27),(b_-760)*.365+226)),b=.35); c=tom(c,1-.40*np.clip(np.roll(fe,4,0)-fe,0,1)); c=mist(c,tom(um((240,172,40)),1.10-.30*np.clip((Yy-130)/260,0,1)),fe); c=mist(c,um((60,20,16)),mk(lambda d,k:d.ellipse([(256-25)*k,(142.5)*k,(256-19)*k,147*k],fill=255)))
    aro=[(a,z) for a,z in ESC]; aro=aro+[(-a,z) for a,z in aro[1:-1][::-1]]; inn=[]
    for a,z in aro: n_=math.hypot(a,z+.01); q=.034/n_; inn.append(P2(a*(1-q*1.05),z-(z+.01)*q*(1.25 if abs(a)<.01 else 1)))
    di=mk(poli(inn),b=.4); ac=tom(base((122,112,114),cima=.18,baixo=.20,br=.04,sx=18,sy=18),np.ones((T,T))); c=tom(c,1-.45*np.clip(1-G(di,6),0,1)); c=mist(ac,c,di); c=mist(c,um((214,206,204)),mk(linha([P2(a*.955,z*.955+.0) for a,z in aro+aro[:1]],2.4),b=.5)*(1-di)*.8); C[12]=c
    c=base((112,70,42),cima=.05,baixo=.15,br=.05,sx=5,sy=60)
    for a in(-.15,-.10,-.05,0,.05,.10,.15): c=tom(c,1-.5*mk(linha([(P2(a,0)[0],0),(P2(a,0)[0],512)],3),b=.6))
    for z in(.13,-.10): c=mist(c,um((84,48,28)),mk(poli([P2(-.2,z+.022),P2(.2,z+.022),P2(.2,z-.022),P2(-.2,z-.022)])))
    C[13]=c
    # ---- espada: 0-.25 plano claro, .25-.5 plano escuro, .75-1 cabo ----
    c=base((206,206,214),cima=.0,baixo=.0,br=.012,sx=20,sy=60); dk=((x>=.25)&(x<.5)).astype(float); c=mist(c,base((140,138,150),cima=0,baixo=0,br=.012,sx=20,sy=60),dk)
    for i in range(6): a=20+i*84; c=planos(c,[([(0,a),(128,a-34),(128,a-6),(0,a+20)],.10),([(128,a+30),(256,a+4),(256,a+24),(128,a+60)],-.13)])
    c=mist(c,um((240,240,246)),.8*G(((x<.022)).astype(float),.8)); gr=tom(base((122,56,34),cima=0,baixo=0,br=.03),1.18-.5*((Yy+X*.25)%36/36)-.4*(((Yy+X*.25)%36/36)>.88)); c=mist(c,gr,(x>.74).astype(float)); C[14]=c
    # ---- ouro, aba de couro, sola, aco ----
    c=np.zeros((T,T,3)); h=T//2; yy=np.arange(h)[:,None]/h*np.ones((h,h)); o=tom(np.ones((h,h,3))*V3(*OU)/255,np.where(yy<.3,1.28,np.where(yy<.55,1.02,.70))); c[:h,:h]=o
    a_=base((138,78,44),h,h,cima=.08,baixo=.16,br=.03,sx=20,sy=9); fr=mk(linha([(6,0),(6,250),(250,250),(250,0)],16),h,h); a_=mist(a_,np.ones_like(a_)*V3(*CL)/255,fr); l2=mk(linha([(20,0),(20,234),(236,234),(236,0)],3),h,h); a_=tom(a_,1-.45*l2); a_=planos_h(a_,h); c[:h,h:]=a_
    c[h:,:h]=base((74,42,26),h,h,cima=.3,baixo=.2,br=.04); c[h:,h:]=tom(np.ones((h,h,3))*V3(*ACO_)/255,np.where(yy<.35,1.2,.72)); C[15]=c
    A=np.zeros((T*4,T*4,3))
    for i in range(16): A[(i//4)*T:(i//4+1)*T,(i%4)*T:(i%4+1)*T]=C[i]
    return A
def planos_h(a,h): return tom(a,1+.16*mk(poli([(30,0),(110,0),(90,234),(30,234)]),h,h)-.12*mk(poli([(170,0),(236,0),(236,234),(190,234)]),h,h))
if __name__=='__main__':
    P=monta(); print({k:sum(len(f)-2 for f in m.F) for k,m in P.items()},'triangulos',sum(sum(len(f)-2 for f in m.F) for m in P.values())); salva(atlas()).save('/home/claude/lyandra_lp/atlas.png')
