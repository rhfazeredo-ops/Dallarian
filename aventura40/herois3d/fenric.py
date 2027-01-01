"""Fenric, druida feral elfo LUNAR (pele roxa), garras nas duas maos. python3 heroi.py fenric [fen0 fen fenw fenu fene fenp fenx fenh]
 As feras dele (tigre, urso, lobisomem) sao outro trabalho; aqui so a forma de elfo."""
from kazhra import *
import thrakar as TH
from lyandra_base import beira,_clip
RACA=dict(ELFO,m=1.26,om=.056,qd=.030,cab=1.13,mao=1.27,pe=1.17,cin=.95,bra=1.04,per=1.05,tor=1.02,pes=1.04)
PELE=dict(pele=(176,106,164),pele2=(128,68,122),labio=(146,76,128),iris=(255,206,40),cabelo=(20,29,68),mecha=(31,52,112),fundo=(15,20,48),barba=(18,24,54),risco=(20,18,34),cilio=(26,16,34),risca=(246,238,248),garra=(246,232,194),garra2=(208,176,126),ouro=(232,176,62),couro=(128,76,46),couro2=(88,52,34),luva=(74,46,34))
BR=dict(iris=.7)
def cores(**k): return dict(BASE,**{**PELE,**k})
VAR={'pelo':('pelo','pelo2','pelo','pelo3','pelo2')}; _nt=[0]
def tufo(g,p,n,d,L,larg,esp,cl,W=None,tom=1.,abre=.5,fundo=.006,ns=4):
    """lanca de pelo: larga no meio, ponta fina, levemente torta; 'pelo' sorteia entre tres tons"""
    _nt[0]+=1; i=_nt[0]; p,n,d=A(*p),un(n),un(d); lt=un(np.cross(d,n)); k=((i*37)%17)/16-.5; q=p-n*fundo; m=4 if ns>3 else 3; U=(0,.34,.70,1.) if m==4 else (0,.45,1.); Q=np.array([q+un(n*abre*(1-.75*u)+d)*L*u+lt*k*.16*L*u*u for u in U]); K,F=mecha(larg,esp,m,(.45,1.,.64,.05) if m==4 else (.55,1.,.05)); V=veste(K,Q,np.repeat(lt[None],m,0),np.repeat(n[None],m,0)); F=vira_(V,F)
    if isinstance(cl,str) and cl in VAR: cl=VAR[cl][(i*7)%5]
    ix=[j for j in range(len(F)-2) if j%4<3]; g.poe(V,[F[j] for j in ix],cl,W or pesa(g,p),[tom*(.90,1.12,1.)[j%4]*(1-.10*(j//4)/m) for j in ix])   # o lado de baixo nao aparece
import kazhra as _K; _K.tufo=tufo   # o pelo de manta, pelo_ombro, pelo_cinta, orla e pelo_perna tambem fica em lanca
CORPO_S={'spine_03':1.}
# ================================================ corpo
def medidas(): J=juntas(RACA); return J,J['spine_01'][2]+.005,J['spine_03'][2]   # juntas, cintura, peito
def base(cortes=(),nu=None):
    g=Kaz(RACA,cache='fen',cortes=list(cortes)); nu=nu or (lambda x,y,z:'pele'); g.nu(lambda C:[nu(*c) for c in C]); return g
def decalque(g,P2,sel,quads,cl,off=.0025):
    """tinta na pele: recorta cada quad 2D nos triangulos do corpo (P2 = corpo planificado) e cola por cima, com os mesmos pesos"""
    F=g.bF; T2=P2[F]; lo,hi=T2.min(1),T2.max(1); V=[];Fs=[];W=[]
    for q in quads:
        q=np.array(q,float); a,b=q.min(0),q.max(0)
        for i in np.where(sel&(lo<b).all(1)&(hi>a).all(1))[0]:
            t=T2[i]; d=np.linalg.det(np.c_[t[1]-t[0],t[2]-t[0]])
            if abs(d)<1e-9: continue
            P=_clip([tuple(p) for p in q],[tuple(p) for p in t])
            if len(P)<3: continue
            k=F[i]; n=un(np.cross(g.bV[k[1]]-g.bV[k[0]],g.bV[k[2]]-g.bV[k[0]])); n=n if n@g.bN[k[0]]>0 else -n; R=[]
            for p in P: uv=np.linalg.solve(np.c_[t[1]-t[0],t[2]-t[0]],A(*p)-t[0]); w=A(1-uv.sum(),*uv); R.append(w@g.bV[k]+n*off); W.append((k,w))
            m=len(V); V+=R; f=tuple(range(m,m+len(R))); Fs.append(f if np.cross(R[1]-R[0],R[2]-R[0])@n>0 else f[::-1])
    if V: g.poe(np.array(V),Fs,cl,{b:np.array([w@v[k] for k,w in W]) for b,v in g.bW.items()})
def traco_q(pts,w,n=6):
    """risco fino nas pontas, de borda quebrada -> quads 2D"""
    P,_=curva(np.array(pts,float),n); m=len(P); d=np.gradient(P,axis=0); d/=np.linalg.norm(d,axis=1,keepdims=True); k=[w*(.05+.95*S(math.pi*(i+.15)/(m-.7))**.7)*(1.15 if i%2 else .88) for i in range(m)]; N=np.c_[-d[:,1],d[:,0]]; a=P+N*np.array(k)[:,None]; b=P-N*np.array(k)[:,None]; return [(a[i],a[i+1],b[i+1],b[i]) for i in range(m-1)]
def rasgo(g,pts,w=.013,cl='risca'): C=g.bC; decalque(g,g.bV[:,[0,2]],(C[:,1]<-.02)&(np.abs(C[:,0])<.27)&(C[:,2]>1.05),traco_q(pts,w),cl)
def rasgo_braco(g,l,pts,w=.010,cl='risca'):
    """pts=(distancia do ombro, volta: 0 = frente, + sobe para fora) em metros"""
    s=lado_s(l); o=g.J['upperarm_'+l]; V=g.bV; C=g.bC; P2=np.c_[(V[:,0]-o[0])*s,np.arctan2(V[:,2]-o[2],-(V[:,1]-o[1]))*.080]; Q=P2[g.bF]; decalque(g,P2,(C[:,0]*s>o[0]*s-.03)&(C[:,0]*s<g.J['lowerarm_l'][0]+.02)&(np.ptp(Q[:,:,1],axis=1)<.2),traco_q(pts,w),cl)
def riscas_peito(g,z3,s=1,k=1.):
    """tres garradas no peito esquerdo dele"""
    for i in range(3): d=.036*(i-1); L=(.85,1.,.80)[i]; rasgo(g,[(s*(.060+.095*L+d)*k,z3+.030+.085*L-d),(s*(.060+d)*k,z3+.022-d),(s*(.060-.100*L+d)*k,z3+.030-.120*L-d)],(.011,.0145,.011)[i])
def riscas_braco(g,ls='lr',s0=.055,n=3):
    for l in ls:
        for i in range(n): rasgo_braco(g,l,[(s0+.046*i,-.030),(s0+.030+.046*i,.030),(s0+.062+.046*i,.105)],(.009,.0125,.0095)[i])
def dedos_pe(g,l,cl='pele',unha='risco'):
    """pe descalco: dedos em blocos"""
    s=lado_s(l); f=g.J['foot_'+l]; e=g.B['pe']; W={'ball_'+l:1.}
    for i,(dx,r,y) in enumerate(((-.030,.0185,-.196),(-.004,.0145,-.204),(.017,.0140,-.196),(.036,.0130,-.184),(.053,.0120,-.166))):
        o=A(f[0]+(dx+.004)*s*1.05,f[1]-.036+y*e+.055,.0); tuboo(g,[o+A(0,.060,.030),o+A(0,.018,.027),o+A(0,-.012,.020),o+A(0,-.026,.014)],[r*.9,r*1.15,r*1.08,r*.60],cl,W,6); caixa(g,o+A(0,-.018,.018+r*.72),A(r*.55,0,0),A(0,.010,-.003),A(0,0,.003),unha,W) if unha else None
# ================================================ rosto
def rosto(g):
    c=Cara(g,'elfo',0,larg=1.02,queixo=1.10,nariz=1.05)
    def barba(q):
        x,y,z=q
        if z<.013 and abs(x)<.026 and y<-.055: return 'barba'   # so o queixo: entre ele e o labio fica uma faixa de pele
    c.pele(labio=None,pint=barba); c.olhos(giro=.24,alto=.0098,larg=.0225,z=.1030,x=.0335); c.sobrancelha('risco',grossa=1.9,z=.1140,sobe=.006,x0=.008,x1=.058); c.orelhas(comp=.24,abre=.215,sobe=.055)
    for x,z0,z1,w in((0,.0135,-.030,.017),(-.015,.0135,-.016,.011),(.015,.0135,-.016,.011)): y=c.sup(x,.010)[1]; c.fio([(x,y+.005,z0),(x,y-.006,(z0+z1)/2+.002),(x*.5,y+.002,z1)],w,.012,'barba',fora=(0,-1,0),n=5,perfil=(.7,1.,1.,.8,.25))
    faixa=lambda L,cl,t=1.:(lambda V,F:c.poe(V,F,cl,t))(*grade([[c.sup(x*e,z,o) for e,x,z,o in l] for l in L]))   # boca fechada: labio claro e um risco fino
    X=((-1,.0190),(-1,.0090),(1,.0),(1,.0090),(1,.0190)); B=(.0440,.0430,.0424,.0430,.0440)
    faixa([[(e,x,z+.0045*(1-(x/.021)**2),.0012) for (e,x),z in zip(X,B)],[(e,x,z,.0034) for (e,x),z in zip(X,B)]],'labio',.94); faixa([[(e,x,z,.0034) for (e,x),z in zip(X,B)],[(e,x,z-.0072*(1-(x/.021)**2),.0012) for (e,x),z in zip(X,B)]],'labio',1.06); faixa([[(e,x,z+.0009,.0042) for (e,x),z in zip(X,B)],[(e,x,z-.0009,.0042) for (e,x),z in zip(X,B)]],'risco')
    for s in(-1,1):   # bigode curto, para no canto da boca
        P=[c.sup(x*s,z,.002) for x,z in((.003,.0590),(.014,.0580),(.0245,.0510),(.0275,.0430))]; c.fio(P,.0042,.0040,'barba',fora=(0,-1,0),n=6,perfil=(.6,1.,1.,.8,.3))
        q=c.sup(.0125*s,.0430,.0035); espinho(g,c.m(q+A(0,.001,.001)),c.m(q+A(0,-.0015,-.0075)),.0030*c.k,'dente',CABE,4,None,.1)   # pontinha da presa
    return c
# ================================================ cabelo
PF=(.50,1.,1.10,1.,1.06,.90,.16)
def _mane(u): u=np.asarray(u); a=sm((u-.26)/.40); b=sm((u-.58)/.40); return {'head':1-a,'cab2':a*(1-b),'cab3':a*b}
def _rab(u): u=np.asarray(u); p=sm(u/.18); a=sm((u-.30)/.35); b=sm((u-.60)/.38); return {'head':1-p,'cab1':p*(1-a),'cab2':p*a*(1-b),'cab3':p*a*b}
def _peito(s):
    """mecha do peito pende da cabeca (osso da tranca), sem grudar no tronco"""
    def W(u): u=np.asarray(u); k=sm((u-.22)/.45); return {'head':1-k,'tra_l' if s>0 else 'tra_r':k}
    return W
def mechas(c,L,T=(1.04,.90,1.10,.97)):
    """L=[(pontos do lado esquerdo, larg, esp, classe, pesos, n)] espelha com pequena diferenca"""
    for s in(-1,1):
        for i,(P,w,e,cl,W,n) in enumerate(L): c.fio([(x*s*(1+.03*s*(i%2)),y,z-(.008 if s>0 else 0)*(i%3)) for x,y,z in P],w,e,cl,n=n,perfil=PF if n>8 else (.55,1.,1.05,.95,.75),W=W(s) if W is _peito else W,tom=T[(i+(s>0))%4],topo=1.24)
def couro_cab(c): c.calota('fundo',lambda C:(C[:,2]>.166+.25*np.maximum(0,-C[:,1]-.04))&(C[:,1]<.02)|((C[:,1]>.010)&(C[:,2]>.045)),.009,1.)
def cabelo(c,modo='solto',comp=1.,peito=1):
    """juba azul-noite jogada para tras, ondas em blocos grandes. modo: solto | coque (no no alto, resto solto) | rabo (rabo alto comprido) | capuz (so a moldura do rosto)"""
    if modo!='capuz': couro_cab(c)
    z=lambda v:v if v>.0 else v*comp; L=[]
    alto=modo in('coque','rabo')
    if modo!='capuz':
        if alto: L+=[([(.004,-.070,.218),(.028,-.098,.246),(.066,-.070,.246),(.070,.000,.244),(.026,.078,.248)],.040,.020,'cabelo',None,8),([(.002,-.034,.238),(.022,-.050,.272),(.040,.010,.276),(.016,.070,.262)],.040,.018,'mecha',None,8),([(.062,-.084,.198),(.092,-.054,.204),(.104,.004,.196),(.084,.066,.206),(.026,.098,.238)],.038,.020,'mecha',None,8),([(.086,-.046,.158),(.108,-.006,.164),(.104,.056,.166),(.040,.108,.216)],.036,.018,'cabelo',None,8)]
        else:    L+=[([(.004,-.060,.220),(.028,-.088,.256),(.076,-.072,.256),(.110,-.008,.228),(.126,.055,.176),(.172,.095,.118)],.044,.020,'cabelo',None,9),([(.002,-.034,.240),(.030,-.046,.290),(.072,-.010,.288),(.108,.060,.246),(.150,.120,.196)],.046,.022,'mecha',None,9),([(.000,.000,.246),(.022,-.006,.286),(.052,.050,.280),(.066,.120,.240),(.078,.160,.180)],.048,.022,'cabelo',None,9),([(.088,-.046,.166),(.110,-.006,.168),(.124,.050,.126),(.172,.082,.062)],.040,.020,'cabelo',None,8)]
    if modo=='capuz': L+=[([(.066,-.070,.150),(.082,-.092,.120),(.078,-.088,.075),(.094,-.084,.030),(.082,-.082,-.010)],.018,.014,'mecha',None,9)]
    else: L+=[([(.006,-.066,.222),(.040,-.104,.236),(.092,-.098,.198),(.108,-.080,.140),(.100,-.076,.080),(.124,-.070,.030),(.110,-.072,-.005)],.025,.018,'mecha',None,11),([(.014,-.068,.226),(.034,-.116,.226),(.060,-.116,.196),(.082,-.100,.160)],.015,.012,'cabelo',None,8)]
    if peito: L+=[([(.092,.016,.140),(.116,.000,.070),(.108,-.030,.000),(.134,-.070,z(-.060)),(.118,-.110,z(-.125)),(.144,-.118,z(-.185)),(.120,-.124,z(-.235))],.030,.022,'cabelo',_peito,14),([(.090,.036,.130),(.124,.040,.055),(.120,.014,-.020),(.158,-.020,z(-.085)),(.146,-.050,z(-.150)),(.176,-.050,z(-.200))],.032,.024,'mecha',_peito,12)]
    mechas(c,L)
    if modo!='capuz':   # costas
        T=(1.04,.90,1.10,.97)
        for k,(n_,w,z0) in enumerate(((5,.044,.150),(4,.048,.175))):
            for i in range(n_):
                a=(i-(n_-1)/2)/((n_-1)/2); x=a*(.086 if k==0 else .066); q=.016*k; b=(-1)**i*.018; zf=(-.34+.06*abs(a)+.05*k+.03*(i%2))*comp
                c.fio([(x,.088-.02*abs(a)+q,z0),(x*1.2,.128-.03*abs(a)+q,.100),(x*1.35-b,.136-.02*abs(a)+q,.020),(x*1.55+b,.166-.02*abs(a)+q,zf*.28),(x*1.50-b,.164-.01*abs(a)+q,zf*.55),(x*1.75+b*1.4,.186+q,zf*.80),(x*1.85+b*1.8,.205+q,zf)],w,.026,('cabelo','mecha','cabelo','mecha','cabelo')[i] if k else ('cabelo','fundo')[i%2],n=13,tom=T[(i+2*k)%4],perfil=PF,W=_mane,topo=1.2)
    if modo=='solto':
        for i,(a,zf,y) in enumerate(((-1.,.00,.27),(-.5,-.06,.285),(.0,-.03,.29),(.5,-.08,.285),(1.,.02,.265))): c.fio([(a*.050,.030,.262),(a*.076,.104,.256),(a*.096,.156,.196),(a*.118,.182,.110),(a*.130+.012*(-1)**i,.192,.040),(a*.172,y-.03,zf)],.042,.028,('mecha','cabelo')[i%2],n=12,perfil=PF,W=_mane,topo=1.24)
def coque(c,laco='metal',k=1.):
    """no no alto: tufo em blocos"""
    g=c.g; W={'head':.8,'cab1':.2}; tuboo(g,[c.m((0,.040,.205)),c.m((0,.054,.236)),c.m((0,.066,.252))],[.082*c.k,.066*c.k,.046*c.k],'cabelo',CABE,9); tuboo(g,[c.m((0,.062,.240)),c.m((0,.072,.258)),c.m((0,.080,.274))],[.054*c.k,.060*c.k,.050*c.k],laco,W,8)
    tuboo(g,[c.m((0,.068,.246)),c.m((0,.076,.268)),c.m((0,.088,.292)),c.m((0,.098,.308))],[.046*c.k,.058*c.k*k,.044*c.k*k,.018*c.k],'cabelo',{'head':.5,'cab1':.5},8)   # miolo cheio: o tufo nasce da liga
    for i,(dx,dy,dz,w) in enumerate(((0,-.5,1.,.040),(-.75,-.1,1.,.040),(.75,-.1,1.,.040),(-.9,.7,.55,.042),(.9,.7,.55,.042),(0,1.,.9,.046),(-.45,1.3,.25,.040),(.45,1.3,.25,.040))): d=A(dx,dy,dz)*.060*k; p=A(0,.068,.244); c.fio([p,p+d*.75+A(0,0,.014),p+d*1.35+A(0,.010,-.004),p+d*1.55+A(0,.020,-.040)],w,.030,('mecha','cabelo')[i%2],n=7,fora=un(d)+A(0,0,.3),perfil=(.95,1.1,1.1,.9,.55,.16),W=lambda u:{'head':.8-.8*sm(u*3),'cab1':.2+.8*sm(u*3)},topo=1.24)
def rabo_alto(c,laco='metal',comp=1.):
    """rabo de cavalo alto e cheio, em ondas"""
    g=c.g; W={'head':.8,'cab1':.2}; tuboo(g,[c.m((0,.070,.246)),c.m((0,.090,.272)),c.m((0,.110,.296))],[.042*c.k,.048*c.k,.040*c.k],laco,W,8)
    for i,(x,y1,z1,x2,y2,z2,x3,zf,w) in enumerate(((0,.175,.350,.01,.250,.270,-.02,-.06,.044),(.050,.165,.335,.095,.220,.250,.080,-.02,.040),(-.050,.165,.335,-.098,.220,.246,-.090,-.04,.040),(.030,.195,.310,.050,.245,.200,.080,-.13,.042),(-.030,.195,.310,-.048,.243,.194,-.075,-.17,.042),(0,.20,.30,0,.235,.16,.01,-.26,.046),(.02,.150,.362,.060,.220,.320,.120,.12,.032),(-.02,.145,.358,-.085,.205,.315,-.140,.10,.032))):
        c.fio([(x*.35,.112,.284),(x*.8,y1-.022,z1),((x+x2)/2,(y1+y2)/2+.016,(z1+z2)/2+.014),(x2,y2,z2-.030),(x3,y2-.030,(z2+zf*comp)/2-.02),(x3*1.5,y2-.006,zf*comp)],w,.030,('mecha','cabelo')[i%2],n=12,tom=(1.04,.92,1.08,.98)[i%4],perfil=(.45,.95,1.12,1.10,.95,.16),W=_rab,topo=1.24)
def trancas(c,anel='metal',zf=-.27,x0=.092):
    """duas trancas na frente, com anel e ponta solta"""
    g=c.g; k=c.k
    for s,o in((1,'tra_l'),(-1,'tra_r')):
        P=[]
        for x,y,z in((x0,-.066,.130),(x0+.010,-.084,.055),(x0+.004,-.100,-.040),(x0-.004,-.128,-.120),(x0-.010,-.140,-.200),(x0-.012,-.140,zf)): P.append(c.m((x*s,y,z)))
        W=lambda u,o=o:{'head':1-sm(u*2.2),o:sm(u*2.2)*.62,'spine_03':sm(u*2.2)*.38}; tranca(g,P,.025*k,'cabelo',W,10,None); q=P[-1]; w={o:.62,'spine_03':.38}; tuboo(g,[q+Z_*.020,q-Z_*.016],[.027*k,.027*k],anel,w,7)
        for d in(-1,0,1): tufo(g,q+A(d*.008,0,-.010),A(d*.3,-1,0),-Z_,.080,.018,.014,'mecha',w,1+.15*d,.1)
# ================================================ cabeca de bicho (capuz, ombreira, fivela)
FERA=dict(pantera=dict(E=[(-.95,.05,.55,.55),(-.50,.14,.98,.86),(.05,.14,1.04,.84),(.40,.06,.84,.64),(.60,-.10,.56,.42),(.92,-.16,.50,.35),(1.06,-.17,.34,.24)],ore=(.74,.66,.30,.34)),
          urso=dict(E=[(-.95,.05,.70,.68),(-.45,.14,1.08,.96),(.10,.14,1.12,.92),(.44,.02,.82,.64),(.62,-.12,.48,.40),(1.06,-.16,.44,.34),(1.22,-.16,.30,.22)],ore=(.86,.72,.30,.40)),
          lobo=dict(E=[(-.90,.05,.50,.52),(-.45,.10,.86,.80),(.05,.10,.88,.74),(.38,.02,.60,.50),(.58,-.10,.38,.34),(1.16,-.16,.30,.26),(1.34,-.16,.20,.17)],ore=(.56,.60,.26,.80)))
def fera(g,o,D,U,k,W,cl,esc,olho='olhof',tipo='pantera',mand=0,dente='garra',nariz='pupila',goela='goela',abre=.45,canino=1.,chifre=None):
    """cabeca de bicho em planos: D = focinho, U = alto, k = meia largura do cranio. mand = boca aberta com mandibula"""
    q_=FERA[tipo]; D=un(D); U=un(A(*U)-D*(A(*U)@D)); X=np.cross(U,D); o=A(*o); q=lambda x,u,d:o+(X*x+U*u+D*d)*k; E=q_['E']; sec=((-.42,1),(.42,1),(.92,.52),(1,-.10),(.80,-.72),(-.80,-.72),(-1,-.10),(-.92,.52)); R=[[q(x*a,u0+u*b,d) for x,u in sec] for d,u0,a,b in E]
    V,F=grade(R,1); F=vira_(V,F+[tuple(range(8))[::-1],tuple(8*(len(E)-1)+i for i in range(8))]); g.poe(V,F,[goela if i%8==4 and i<8*(len(E)-1) else esc if i%8 in(3,5) else cl for i in range(len(F)-1)]+[esc],W,[(1.10,1.,.90,.82,.8,.82,.90,1.)[i%8]*(1.05 if (i//8)%2 else .97) for i in range(len(F))])
    d1,u1,a1,b1=E[-1]; d0,u0,a0,b0=E[-2]; caixa(g,q(0,u0+b0*.72,d1+.02),X*a1*.62*k,U*.10*k,D*.07*k,nariz,W)
    dz=E[3][0]; ue=E[3][1]+E[3][3]*.52; ae=E[3][2]
    for s in(-1,1):
        P=np.array([q(s*ae*.34,ue-.04,dz+.13),q(s*ae*.62,ue+.16,dz+.05),q(s*ae*.92,ue+.20,dz-.06),q(s*ae*.80,ue-.02,dz+.02),q(s*ae*.55,ue-.10,dz+.10)])+D*.05*k+X*s*.05*k; F=[(0,1,2,3,4)]; F=F if np.cross(P[1]-P[0],P[2]-P[0])@D>0 else [f[::-1] for f in F]; c_=P.mean(0); g.poe(c_+(P-c_)*1.28-D*.012*k,F,nariz,W); g.poe(P,F,olho,W)
        tuboo(g,[q(s*ae*.22,ue+.10,dz+.20),q(s*ae*.62,ue+.30,dz+.10),q(s*ae*1.05,ue+.36,dz-.12)],[.075*k,.115*k,.05*k],cl,W,5)   # testa franzida
        ox,ou,ol,oh=q_['ore']; b=q(s*ox,ou,-.20); up=un(U*1.+X*s*.42-D*.10); sd=un(np.cross(D,up)); H=oh*k; w=ol*k; an=[(-1,0),(-.92,.62),(-.40,1.08),(.40,1.08),(.92,.62),(1,0)] if tipo!='lobo' else [(-1,0),(-.72,.5),(-.16,1.06),(.16,1.06),(.72,.5),(1,0)]
        P=np.array([b+sd*a*w+up*(h*H*1.05)+D*.02*k for a,h in an]); Q=P-D*.16*k; m=b+up*H*.42-D*.05*k; n=len(an); g.poe(np.vstack([P,Q,m[None]]),vira_(np.vstack([P,Q,m[None]]),[(i,i+1,2*n) for i in range(n-1)]+[(n-1,0,2*n)]+[(i+1,i,i+n,i+1+n) for i in range(n-1)]+[tuple(range(n,2*n))]),[esc]*n+[cl]*n,W)
        cd=d0-.02; cu=u0-b0*.55; espinho(g,q(s*a0*.66,cu,cd),q(s*a0*.66,cu-.50*canino,cd-.06),.105*k,dente,W,5,None,.1); [espinho(g,q(s*a0*(.95),cu+.02,cd-.22-.17*j),q(s*a0*.95,cu-.20,cd-.24-.17*j),.060*k,dente,W,4,None,.1) for j in range(2)]; espinho(g,q(s*a0*.24,cu,cd+.08),q(s*a0*.24,cu-.16,cd+.07),.050*k,dente,W,4,None,.1)
    if mand:
        an=abre; R=[[q(x*a,-.42-an*d+u*h,d) for x,u in((-.9,1),(.9,1),(1,-.1),(.6,-1),(-.6,-1),(-1,-.1))] for d,a,h in((-.25,E[2][2]*.78,.20),(.35,E[4][2]*.95,.17),(d1-.14,a0*.84,.13))]; V,F=grade(R,1); g.poe(V,vira_(V,F+[tuple(range(6)),tuple(12+i for i in range(6))]),[goela if i%6==0 else esc if i%6 in(2,3,4) else cl for i in range(12)]+[cl,cl],W,1.); caixa(g,q(0,-.22-an*.20,.10),X*.55*k,U*.20*k,D*.30*k,goela,W)
        for s in(-1,1): d_=d1-.26; espinho(g,q(s*a0*.58,-.40-an*d_+.10,d_),q(s*a0*.56,-.02-an*d_*.9,d_+.05),.090*k,dente,W,5,None,.1)
    return q
def capuz(g,c,tipo,cl,esc,k=.132,o=(0,-.018,.214),D=(0,-1,-.16),mech=('pelo','pelo2'),cai=.16,canino=.74):
    """cabeca do bicho por cima da testa e o pelo que desce pela nuca ate os ombros"""
    kk=c.k; fera(g,c.m(o),D,Z_,k*kk,CABE,cl,esc,tipo=tipo,canino=canino); oo=c.m((0,.030,.110)); casco(g,oo,((0,-1,0),(1,0,0),(0,0,1)),(.128*kk,.132*kk,.165*kk),None,mech[1],None,(66,294),(0,124),12,5,.008,W=CABE,tom=.8); rg=np.random.default_rng(6); q=lambda x,u,d:c.m(o)+(A(1,0,0)*x+un(A(0,-D[2],1))*u+un(D)*d)*k*kk
    for d_,u0,n,L_ in((-.95,.05,7,1.25),(-.80,.55,6,1.15),(-.62,.92,5,1.0),(-.15,1.02,4,.9)):   # pelo no cranio da fera: sem cara de caixa
        for i in range(n): x=-1+2*i/(n-1); tufo(g,q(x*.92,u0-abs(x)**3*.45,d_),A(x*.5,.55 if d_<-.5 else .1,.7),A(x*.35,1.,-.9 if d_<-.7 else -.35)+rg.normal(0,.08,3),cai*L_*kk,.060,.022,mech[(i+int(d_*9))%2],CABE,.96+.12*rg.random(),.35)
    for f,n,L_,a0,a1 in((122,9,cai*1.15,66,294),(98,11,cai*1.05,60,300),(72,11,cai*.90,56,304),(50,8,cai*.7,70,290)):
        for i in range(n): t=rad(a0+(a1-a0)*i/(n-1)); ff=rad(min(f,118)); d=A(S(t)*S(ff),-Co(t)*S(ff),Co(ff)); p=oo+d*A(.136,.134,.162)*kk; tufo(g,p,d,A(S(t)*.55,-Co(t)*.45+.20,-.9)+rg.normal(0,.08,3),L_*kk,.052,.020,mech[(i+f//10)%2],CABE if f<100 else {'head':.6,'neck_01':.4},.94+.14*rg.random(),.55,ns=3)
# ================================================ garras
def garra3(g,l,perf,cl,esc=None,larg=.021,us=(-.036,0,.036),abre=.55,inl=None,anel=None,chato=.60,osso=0,tip=.02):
    """tres garras curvas saindo dos nos dos dedos. perf=[(frente,costas)]; inl = encaixe colorido nas faces; osso = secao redonda"""
    M,W,s=arm(l)
    for iu,u in enumerate(us):
        kf=1. if u==0 else .93; Q,_=curva(np.array([M(f*(kf if f>.06 else 1),h,u*(1+abre*max(f,0)*4*.5)) for f,h in perf]),2); n=len(Q); t=np.linspace(0,1,n); r=larg*np.interp(t,[0,.18,.45,.75,.92,1],[.95,1.08,.96,.66,.34,tip]); d=np.gradient(Q,axis=0); d/=np.linalg.norm(d,axis=1,keepdims=True); UU=A(0,0,1); R=[]; H=[]
        for p,dd,ww in zip(Q,d,r):
            h=un(np.cross(dd,UU)); h=h*np.sign(h@M(0,1,0) or 1); H.append(h); sec=[(Co(a),S(a)*.92) for a in(TAU*j/6 for j in range(6))] if osso else [(1.15,0),(.25,chato),(-1.,0),(.25,-chato)]; R.append([p+h*ww*a+UU*ww*b for a,b in sec])
        m=len(R[0]); V,F=grade(R,1); F=vira_(V,F+[tuple(range(m)),tuple(m*(n-1)+i for i in range(m))]); g.poe(V,F,[(esc if esc and (i//m<2 if osso else i%m in(1,2)) else cl) for i in range(len(F))],W,[((1.08,.94,.86,1.,.96,1.04) if osso else (1.12,.90,.84,1.04))[i%m] for i in range(len(F))])
        if inl:
            for e in(-1,1): a=[Q[i]+UU*e*(r[i]*chato*.98+.0022)+H[i]*r[i]*k_ for i in range(1,n-3) for k_ in(-.34,.52)]; V=np.array(a); F=[(2*i,2*i+1,2*i+3,2*i+2) for i in range(n-5)]; f=F[0]; F=F if np.cross(V[f[1]]-V[f[0]],V[f[2]]-V[f[0]])@(UU*e)>0 else [q[::-1] for q in F]; g.poe(V,F,inl,W)
        if anel: tuboo(g,[Q[0]-d[0]*.016,Q[0]+d[0]*.006,Q[0]+d[0]*.030],[larg*1.30,larg*1.52,larg*1.36],anel,W,7)
P_OSSO=((.020,.046),(.075,.060),(.140,.060),(.205,.040),(.255,.000),(.285,-.050)); P_ACO=((.020,.046),(.085,.060),(.165,.062),(.250,.040),(.325,-.008),(.375,-.072))
def soco(g,l,cl='couro',reb='ferro',n=4,borda=None):
    """faixa de couro nos nos dos dedos com rebites"""
    M,W,s=arm(l); R=[[M(f,h,u*w) for f,h in((-.046,.040),(-.030,.056),(.018,.058),(.042,.040),(.050,.012))] for u,w in((-.058,1),(-.050,1.0),(0,1),(.050,1.0),(.058,1))]; V,F=grade(R); q=V[list(F[5])]; F=F if np.cross(q[2]-q[0],q[3]-q[1])@M(0,1,0)>0 else [f[::-1] for f in F]; g.poe(V,F,cl,W,[1.05 if i%2 else .93 for i in range(len(F))]); E=[R[0],[M(.030,.0,-.056),]*5]; 
    for u in(-.058,.058): P=[M(f,h,u) for f,h in((-.046,.040),(-.030,.056),(.018,.058),(.042,.040),(.050,.012),(.0,.010))]; V=np.array(P); m=V.mean(0); F=[tuple(range(6))]; F=F if np.cross(V[1]-V[0],V[2]-V[0])@A(0,0,u)>0 else [f[::-1] for f in F]; g.poe(V,F,borda or cl,W,.8)
    for i in range(n if reb else 0): u=-.040+.080*i/max(n-1,1); botao(g,M(-.012,.058,u),M(0,1,0),.0115,reb,W)
    return M,W,s
def palma(g,l,luva=None): (punho(g,l,luva) if luva else mao(g,l,'punho','pele'))
# ================================================ pelo e panos
def saia_pelo(g,z0,comp,cls,fil=3,n=9,ang=(0,360),abre=.06,off=.012,L=.19,larg=.050,esp=.020,seed=2,fundo=None,coxa=.96,ns=3):
    """saia de pele: pano por baixo e lascas grandes em fileiras. comp numero ou funcao(ang)"""
    cf=comp if callable(comp) else (lambda a:comp); a0,a1=ang; R,W=saia(g,z0,lambda a:cf(a)*.84,fundo or cls[-1],None,abre=abre,ang=(a0,a1-.5 if a1-a0>359 else a1),n=max(6,int((a1-a0)/16)),m=5,off=off,coxa=coxa,tom=.8); P=Pano(R,W); rg=np.random.default_rng(seed); cm=max(cf(a) for a in np.linspace(a0,a1,40))
    for i in range(fil):
        m=int(round(n*(a1-a0)/360*(1+.14*i)*1.6))
        for j in range(m): v=(j+.5*(i%2)+.25)/m; u=(.90-.02*(i==0))*(1-(i)/fil)-.0; v=min(v,.995); u=float(np.clip(u+rg.uniform(-.09,.09)*(i>0),.02,.92)); a=a0+(a1-a0)*v; tufo(g,P.p(u*.86,v,.002),P.nor(u*.86,v),-Z_+rg.normal(0,.20,3)*A(1,.3,0),L*(.75+.55*rg.random())*(1.15 if i==0 else 1.)*(.7+.3*cf(a)/cm),larg*(.9+.25*rg.random()),esp,cls[(i+j)%len(cls)],P.w(u*.86,v),.92+.16*rg.random(),.30,ns=ns)
    return P
def ponta_pelo(g,z0,comp,cls,x0=0.,w0=.13,w1=.06,tras=0,off=.030,seed=3,L=.15,fil=5,abre=.05):
    """lingua de pele que pende na frente ou atras"""
    R,W=tabardo(g,z0,w0,w1,comp,cls[-1],None,x0=x0,off=off,abre=abre,ponta=.03,tras=tras,ossos=('tbt1','tbt2') if tras else ('tab1','tab2'),tom=.8); P=Pano(R,W); rg=np.random.default_rng(seed)
    for i in range(fil,-1,-1):
        u=.94*i/fil
        for v in((.14,.5,.86) if i%2==0 else (.3,.7)): tufo(g,P.p(u,v,.002),P.nor(u,v) if not tras else A(0,1,0),-Z_+A((v-.5)*-.25,0,0)+rg.normal(0,.08,3)*A(1,0,0),L*(.9+.3*rg.random()),.052,.016,cls[(i+int(v*9))%len(cls)],P.w(u,v),.92+.16*rg.random(),.25,ns=3)
    return P
def presas_cinto(g,z,angs,L=.085,cl='garra',r=.016,laco='couro2',off=.034):
    for a in angs: d=A(S(rad(a)),-Co(rad(a)),0); dente_pend(g,g.c.raio(centro(g,z),d,off)[0],L,cl,{'pelvis':.72,'thigh_l' if a>0 else 'thigh_r':.28},r,laco)
def enfaixa(g,l,ts,parte='canela',cl='couro',larg=.030,off=.008,inc=.045):
    """faixas em X na canela ou anel no antebraco"""
    o1,o2={'canela':('calf_','foot_'),'ante':('lowerarm_','hand_')}[parte]; a,b=g.J[o1+l],g.J[o2+l]
    for i,t in enumerate(ts): volta(g,a+(b-a)*t,b-a,larg,cl,.008,off+.002*(i%2),12,{o1+l:1.},inc=inc*(1 if i%2 else -1),tom=(.92,1.08)[i%2])
def calca_f(g,zb,cl='calca',folga=.016,tuf=.034,zt=None):
    J=g.J; zt=zt or J['spine_01'][2]-.02; g.casca(lambda C:(C[:,2]<zt)&(C[:,2]>zb-.03)&(np.abs(C[:,0])<.36),lambda V:folga+tuf*np.exp(-((V[:,2]-(zb+.09))/.065)**2)+.010*np.exp(-((V[:,2]-J['thigh_l'][2]+.20)/.10)**2),cl)
def peitoral(g,zc,zg,cl,off=.012,xb=None,cfun=None,fora=None):
    xb=xb or g.J['upperarm_l'][0]-.020; return g.casca(lambda C:(C[:,2]<zg)&(C[:,2]>zc-.05)&(np.abs(C[:,0])<xb)&(~fora(C) if fora else True),off,cfun or cl)
def chapa_lua(g,o,n,up,r,cl,W,h=.014,g0=0.,m=10):
    """lua crescente gorda com quilha; g0 = lado cheio (graus a partir da direita de quem olha)"""
    X,U,N=eixos_(n,up); o=A(*o); c,s=Co(rad(g0)),S(rad(g0)); q=lambda x,y,z:o+X*(x*c-y*s)*r+U*(x*s+y*c)*r+N*z; L=[]
    for i in range(m+1): t=-1+2*i/m; a,b=rad(145*t),rad(129*t); e=A(Co(a),S(a)); d=A(-.35+.741*Co(b),.741*S(b)); k=(e+d)/2; z=h*(1-abs(t)**3)+.002; L.append([q(*e,-.006),q(*e,z*.45),q(*k,z),q(*d,z*.45),q(*d,-.006)])
    V,F=grade(L); f=V[list(F[4*(m//2)+1])]; F=F if np.cross(f[2]-f[0],f[3]-f[1])@N>0 else [x[::-1] for x in F]; g.poe(V,F,cl,W,[(.75,1.12,.90,.70)[i%4] for i in range(len(F))])
# ================================================ 1. Filho da Mata
def fen0():
    J,zc,z3=medidas(); g=base([alt(zc-.05)],lambda x,y,z:'' if zc-.20<z<zc-.05 and abs(x)<.3 else 'pele'); c=rosto(g); cabelo(c); riscas_peito(g,z3); riscas_braco(g)
    TH.faixa_t(g,[(-.095,-.05,z3+.185),(-.055,-.12,z3+.115),(0,-.15,z3+.060)],'couro2',.012,.008,.006,5,1); q=noC(g,A(0,0,z3+.055),(0,-1,0),.016); tuboo(g,[q+Z_*.012,q-Z_*.020],[.019,.021],'couro',CORPO_S,7); espinho(g,q-Z_*.014,q+A(.012,-.016,-.120),.020,'garra',CORPO_S,6,q+A(-.014,-.020,-.060),.08)
    P=saia_pelo(g,zc-.005,lambda a:.37+.05*Co(rad(2*a))-.03*abs(S(rad(a))),('pelo','pelo2','pelo3'),3,11,L=.20,abre=lambda a:.078+.040*max(0,Co(rad(a))),off=.024); ponta_pelo(g,zc-.02,.50,('pelo','pelo3','pelo2'),.02,.16,.07,off=.050,L=.16); ponta_pelo(g,zc-.02,.50,('pelo','pelo3','pelo2'),0,.17,.08,1,.040,L=.16)
    pelo_cinta(g,zc+.030,24,'pelo2',.060,.044,.014,d=(0,0,.7),abre=.9); cinto(g,zc-.008,.046,'couro',.012,.030,inc=.004); cinto(g,zc-.034,.022,'couro2',.012,.036,inc=-.012); q=noC(g,centro(g,zc-.014),(-.30,-1,0),.052); pv={'pelvis':.9,'tab1':.1}
    bloco(g,q,(-.3,-1,0),Z_,.030,.034,.026,'couro',CHAPA,pv)
    for dx,w,L in((-.030,.030,.25),(.030,.032,.30)): tabardo(g,zc-.03,w*1.5,w*1.9,L,'couro' if dx>0 else 'couro2',None,x0=q[0]+dx*.9,off=.078,abre=.05,ponta=-.01)
    for l in 'lr': dedos_pe(g,l); enfaixa(g,l,(.20,.34,.50,.64,.80,.90),larg=.032); enfaixa(g,l,(.30,.44,.58,.72,.86),'ante',larg=.040,inc=.012); mao(g,l,'punho','pele'); soco(g,l); garra3(g,l,P_OSSO,'garra','garra2',.0205,osso=1)
    return g,cores(dente=(250,246,236),pelo=(150,134,132),pelo2=(174,160,156),pelo3=(118,102,104),ferro=(168,170,182)),dict(ferro=.7),BR

# ================================================ pecas das outras roupas
def medidas2(): J,zc,z3=medidas(); return J,zc,z3,z3+.125
def painel(g,z0,ang,la,comp,cl,barra,bico=.07,abre=.07,off=.02,lb=.014,n=4,m=5,tom=1.,coxa=.9):
    """aba de saia com moldura em toda a volta; bico > 0 = ponta no meio, < 0 = ponta nos lados"""
    R,W=saia(g,z0,lambda a:comp-bico*abs(a-ang)/la if bico>0 else comp+bico*(1-abs(a-ang)/la),cl,None,abre=abre,ang=(ang-la,ang+la),n=n,m=m,off=off,coxa=coxa,tom=tom); P=Pano(R,W)
    if barra: P.traco(g,[(u,.0) for u in np.linspace(.04,1,5)]+[(1.,v) for v in np.linspace(.0,1,n+1)[1:-1]]+[(u,1.) for u in np.linspace(1,.04,5)],barra,lb,.006)
    return P
def dorso_pelo(g,zs,cl='pelo',L=.17,larg=.058,ang=(112,248),n=7,off=.02,frente_=0,seed=5,x=.235,W=None):
    """pele sobre as costas (e beirada do peito com frente_): fileiras de baixo para cima"""
    rg=np.random.default_rng(seed)
    for k,z in enumerate(zs):
        T=list(np.linspace(ang[0]+(k%2)*6,ang[1]-(k%2)*6,n))+([a for a in(-62,-48,-34,34,48,62)] if frente_ and k>=frente_ else [])
        for a in T:
            d=A(S(rad(a)),-Co(rad(a)),0); p=g.c.raio(centro(g,min(z,g.J['neck_01'][2]-.02)),d,off,mx=.3)[0]; p=A(np.clip(p[0],-x,x),p[1],p[2]); tufo(g,p,d+Z_*.15,-Z_+A(d[0]*.25,d[1]*.15,0)+rg.normal(0,.12,3),L*(.8+.4*rg.random()),larg*(.85+.3*rg.random()),.022,cl,W or {'spine_03':1.} if z>g.J['spine_03'][2]-.06 else pesa(g,p),.92+.16*rg.random(),.35)
def ombro_pelo(g,ls='lr',cl='pelo',r=(.158,.156,.122),L=.145,off=(-.022,0,.006),seed=3): return {l:pelo_ombro(g,l,cl,r,L,.056,.022,((18,6),(40,8),(62,10),(86,12)),(-165,165),off,seed=seed) for l in ls}
def gola_pelo(g,cl='pelo',z=None,r=(.100,.275),ry=.74,fil=4,L=.13,larg=.056,cai=.075,ang=(24,336),y=.012,seed=4):
    """gola de pele larga: aneis em volta do pescoco descendo sobre os ombros"""
    z=z or g.J['neck_01'][2]+.020; rg=np.random.default_rng(seed); c=A(0,y,0)
    for k in range(fil):
        u=1-k/(fil-1) if fil>1 else 0; q=r[0]+(r[1]-r[0])*u*.80; n=int(11+9*u)
        for i in range(n):
            a=rad(ang[0]+(ang[1]-ang[0])*(i+.5*(k%2))/(n-.5)); d=A(S(a),-Co(a)*ry,0); x=abs(d[0])*q; w=float(sm((x-.14)/.12))*.55; p=c+d*q+Z_*(z-cai*u**1.4-.018*max(0,Co(a))*u); tufo(g,p,Z_+d*.5,d+Z_*(-.45-.35*u)+rg.normal(0,.12,3),L*(.8+.4*rg.random()),larg*(.85+.3*rg.random()),.024,cl,{'spine_03':1-w,('clavicle_l' if d[0]>0 else 'clavicle_r'):w},.92+.16*rg.random(),.45)
def capa_pelo(g,comp,w0,w1,cl='pelo',forro='forro',fil=8,L=.25,larg=.070,off=.055,z0=None,seed=8):
    """capa de pele inteira em lancas grandes"""
    R,W=capa(g,'pelo2',comp,w0,w1,None,forro=forro,m=7,n=9,z0=z0 or g.J['spine_03'][2]+.15,off=off,esp=.022,pregas=.012,abraca=.75); P=Pano(R,W); rg=np.random.default_rng(seed)
    for i in range(fil-1,-1,-1):
        u=.97*i/fil; n=6+i//2+(i%2)
        for j in range(n): v=(j+.5)/n; tufo(g,P.p(u,v,.0),P.nor(u,v),-Z_+rg.normal(0,.13,3)*A(1,.3,0),L*(.85+.35*rg.random()),larg*(.9+.3*rg.random()),.024,cl,P.w(u,v),(.94,1.06,1.)[(i+j)%3],.30)
    for s in(0,1):
        for i in range(fil): u=.03+.94*i/fil; tufo(g,P.p(u,s,.0),P.nor(u,s),A((2*s-1)*.55,-.15,-1),L*.85,larg,.020,cl,P.w(u,s),(1.05,.94)[i%2],.15)
    return P
def disco(g,o,n,r,cl,miolo=None,W=None,h=.014,aro=None,m=10):
    """medalha: disco chanfrado, aro e miolo"""
    X,U,N=eixos_(n,Z_); o=A(*o); W=W or pesa(g,o); R=[[o+(X*Co(a)+U*S(a))*r*k+N*z for a in(TAU*i/m for i in range(m))] for k,z in((1.,-.012),(1.02,h*.5),(.86,h),(.74,h*.62))]; V,F=grade(R,1); F=vira_(V,F+[tuple(range(m))[::-1],tuple(3*m+i for i in range(m))]); g.poe(V,F,[aro or cl]*(3*m)+[cl,miolo or cl],W,[1.08 if i%2 else .90 for i in range(3*m)]+[1,1]); return o+N*h*.62,N
def pata(g,o,n,k,cl,W,h=.006):
    """pegada: almofada e quatro dedos"""
    X,U,N=eixos_(n,Z_); ro=lambda a,b,m:[(a*Co(t),b*S(t)) for t in(TAU*i/m for i in range(m))]; chapa(g,o-U*k*.22,n,Z_,[(-.50*k,-.20*k),(-.30*k,.24*k),(0,.40*k),(.30*k,.24*k),(.50*k,-.20*k),(.24*k,-.36*k),(0,-.26*k),(-.24*k,-.36*k)],cl,h,W)
    for x,u in((-.58,.18),(-.22,.52),(.22,.52),(.58,.18)): chapa(g,o+X*x*k+U*u*k,n,Z_,ro(.15*k,.21*k,6),cl,h,W)
def fiv(g,z,w=.045,h=.038,cl='prata',off=.040,x=0.): 
    q=noC(g,centro(g,z),(x*5+1e-5,-1,0),off); n=un(A(x*5,-1,0)); X=un(np.cross(Z_,n)); W={'pelvis':1.}
    for a in(-1,1): caixa(g,q+X*a*w,X*.008,n*.008,Z_*h,cl,W); caixa(g,q+Z_*a*h,X*w,n*.008,Z_*.008,cl,W)
    caixa(g,q+X*w*.25,X*w*.7,n*.009,Z_*.006,cl,W)
def presas(g,z,angs,L=.11,r=.019,cl='garra',capu='couro2',off=.040,anel=None):
    """presas grandes penduradas no cinto, curvas para fora, com capuz de couro"""
    for a in angs: d=A(S(rad(a)),-Co(rad(a)),0); q=g.c.raio(centro(g,z),d,off)[0]; W={'pelvis':.72,'thigh_l' if a>0 else 'thigh_r':.28}; tuboo(g,[q+Z_*.014,q-Z_*.022],[r*1.05,r*1.25],capu,W,7); anel and tuboo(g,[q-Z_*.016,q-Z_*.026],[r*1.36,r*1.36],anel,W,7); t=un(np.cross(Z_,d)); espinho(g,q-Z_*.016,q-Z_*L+t*(.030 if a>0 else -.030)+d*.010,r,cl,W,6,q-Z_*L*.55+d*.016,.06)
def presas_ombro(g,l,pts,L=.10,r=.021,capu='couro',anel='prata'):
    """presas saindo da pele do ombro; pts=(x,y,z) do lado esquerdo"""
    s=lado_s(l)
    for i,(x,y,z) in enumerate(pts): q=A(x*s,y,z); w=float(np.clip((x-.16)/.16,0,1))*.45; W={'clavicle_'+l:1-w,'upperarm_'+l:w}; d=un(A(s*.30,-.45,-1)); tuboo(g,[q-d*.030,q+d*.016],[r*1.15,r*1.35],capu,W,7); tuboo(g,[q+d*.006,q+d*.018],[r*1.5,r*1.5],anel,W,7); espinho(g,q+d*.010,q+d*L+A(-s*.030,0,-.006),r,'garra',W,6,q+d*L*.6+A(s*.010,-.016,0),.06)
def bota_f(g,zb,cl,sola='sola',bico=None,off=.014):
    for l in 'lr': bota(g,l,zb,cl,None,None,off); solado(g,l,sola,off); bico and biqueira(g,l,bico)
def greva_placa(g,l,f,cl,barra,t=.42,e=.024,off=.018,esc=1.):
    """placa de canela de contorno livre; devolve ponto, normal e pesos"""
    a,b=g.J['calf_'+l],g.J['foot_'+l]; d=un(A(.14*lado_s(l),-1,.0)); W={'calf_'+l:1.}; q=g.c.raio(a+(b-a)*t,d,off,mx=.2)[0]; f=[(x*esc,y*esc) for x,y in f]; chapa(g,q,d,Z_,f,cl,e,W,base=.045); aro_(g,q+d*.002,d,Z_,f,barra,.016,.012,W); return q+d*e*.9,d,W
def arm_xz(l): s=lado_s(l); return s
def constel(g,P,u,v,L,cl='ouro',r=.012,lg=.005,k=1.):
    P.linha(g,u,v,[(x*k,z*k) for x,z in L],cl,lg,0,.003)
    for x,z in L: P.forma(g,*P.em(u,v,x*k,z*k),[(r*Co(a),r*S(a)) for a in(TAU*i/5 for i in range(5))],cl,.008)
def garra_base(g,l,cl,barra=None,w=.056,f0=-.062,f1=.046,h=.050,e=.012):
    """placa dura nas costas da mao"""
    M,W,s=arm(l); R=[[M(f,hh,u*w) for u,hh in((-1,h-.030),(-.62,h),(0,h+e),(.62,h),(1,h-.030))] for f in(f0,(f0+f1)/2,f1)]; V,F=grade(R); q=V[list(F[1])]; F=F if np.cross(q[2]-q[0],q[3]-q[1])@M(0,1,0)>0 else [x[::-1] for x in F]; g.poe(V,F,cl,W,[1.08 if i%2 else .90 for i in range(len(F))])
    if barra:
        for i in(0,2): friso(g,R[i],M(0,-.02,0),barra,.014,W)
    return M,W,s
def manga_f(g,cl,x1,off=.016,tufo_=.018):
    J=g.J; x0=.165; g.casca(lambda C:(np.abs(C[:,0])>x0)&(np.abs(C[:,0])<x1)&(C[:,2]>1.28),lambda V:off+tufo_*np.exp(-((np.abs(V[:,0])-(x1-.07))/.06)**2)+.006*np.sin(np.abs(V[:,0])*60),cl)
def colar_dentes(g,n,ab,z,L,cl='garra',fio_='couro2',r=.015,off=.016,cai=.060,meio=1.5):
    """fio e dentes pendurados"""
    P=[]
    for i in range(n): t=-1+2*i/(n-1); a=rad(ab*t); P.append(g.c.raio(A(0,.01,z-cai*(1-t*t)),A(S(a),-Co(a),0),off,mx=.3)[0])
    Q,_=curva(np.array([A(-.085,-.01,z+.085)]+P+[A(.085,-.01,z+.085)]),3); tuboo(g,Q,.0075,fio_,CORPO_S,5)
    for i,q in enumerate(P): t=-1+2*i/(n-1); k=meio+(1-meio)*abs(t); tuboo(g,[q+Z_*.008,q-Z_*.016],[r*k,r*1.15*k],fio_,CORPO_S,6); espinho(g,q-Z_*.010,q+A(t*.018,-.016,-L*k),r*k,cl,CORPO_S,6,q+A(t*.022,-.026,-L*.5*k),.05)
# ================================================ 2. Pantera Negra (arte feral)
def fen():
    J,zc,z3,zg=medidas2(); zb=.47; g=base([alt(zc),alt(zg),perna(zb)],lambda x,y,z:'' if z<zc or (abs(x)<.185 and z<zg-.04) else 'pele'); c=rosto(g); cabelo(c,'capuz',peito=1); capuz(g,c,'pantera','fera','fera2',mech=('pelo','pelo2'),cai=.17); riscas_braco(g,s0=.115)
    peitoral(g,zc,zg+.005,'colete',.014,.225); frente(g,[(0,zg-.03),(0,zc)],'colete2',.030,.016,.006,1)
    for s in(-1,1):
        frente(g,[(s*.018,zg),(s*.080,zg-.015),(s*.098,z3+.03),(s*.082,z3-.10),(s*.080,zc)],'prata2',.009,.016,.006,3)
        for i in range(4):
            z=z3+.005-.055*i; frente(g,[(s*.088,z-.004),(s*.165,z+.010)],'colete2',.024,.018,.008,2); q=noC(g,A(0,0,z),(s*.9,-1,0),.030); placa(g,q,(s*.9,-1,0),Z_,.015,.018,'colete','prata',CHAPA,.006)
    for i in range(4): botao(g,noC(g,A(0,0,z3-.040-.050*i),(0,-1,0),.022),(0,-1,0),.0095,'prata')
    chapa_lua(g,noC(g,A(0,0,z3+.060),(0,-1,0),.046),(0,-1,.16),Z_,.072,'lua',CORPO_S,.020,-135)
    dorso_pelo(g,[z3-.10,z3-.03,z3+.04,z3+.10,z3+.16],L=.20,frente_=3,off=.03); ombro_pelo(g,L=.165)
    for l in 'lr': presas_ombro(g,l,((.150,-.150,z3+.125),(.215,-.150,z3+.135),(.280,-.130,z3+.120)),.115,.022)
    # cinto, abas e pele
    calca_f(g,zb,'calca',.016,.030)
    saia_pelo(g,zc-.01,lambda a:.20+.05*abs(S(rad(a))),('pelo','pelo2','pelo3'),2,9,L=.17,abre=.050,ang=(26,334)); ponta_pelo(g,zc-.02,.56,('pelo','pelo3','pelo2'),0,.13,.07,0,.014,L=.18,abre=.03); ponta_pelo(g,zc-.02,.56,('pelo','pelo3','pelo2'),0,.19,.09,1,.040,L=.19)
    for s in(-1,1):
        for a,la,cp in((s*98,34,.34),(s*52,26,.30)): painel(g,zc-.02,a,la,cp,'couro','couro3',-.07,.095,.052,.013)
    R,W=tabardo(g,zc-.01,.125,.150,.36,'couro','couro3',.012,off=.066,abre=.085,ponta=.060); P=Pano(R,W)
    for u in(.34,.58,.82): P.linha(g,u,.5,[(-.050,.026),(0,-.026),(.050,.026)],'couro3',.011)
    pelo_cinta(g,zc+.034,22,'pelo',.060,.044,.018,d=(0,0,.5),abre=.9); cinto(g,zc,.060,'couro2',.014,.026); [cinto(g,zc+e,.008,'couro3',.018,.027) for e in(-.026,.026)]; fiv(g,zc,.046,.038,'prata',.048); presas(g,zc-.030,(-64,-46,-28,28,46,64),.150,.023,anel='prata',off=.078)
    bota_f(g,zb,'couro2',bico='aco2')
    for l in 'lr':
        s=lado_s(l); f=[(-.066,.150),(0,.195),(.066,.150),(.060,.060),(.034,-.030),(.040,-.130),(0,-.165),(-.040,-.130),(-.034,-.030),(-.060,.060)]; q,d,W=greva_placa(g,l,f,'aco2','aco',.36,.030); chapa_lua(g,q+Z_*.085+d*.004,d,Z_,.034,'lua',W,.010,-135); correia_bota(g,l,(.16,.58,.80),'couro',.026,.020); tira_pe(g,l,'couro',-.045,.028); tira_pe(g,l,'aco2',-.085,.030)
        cano(g,l,'ante',.16,.92,.014,'couro2',None); pelo_perna(g,l,.14,'pelo',10,.060,.040,1,.016,parte=('lowerarm_','hand_'),cai=-.6); a,b=J['lowerarm_'+l],J['hand_'+l]
        for t in(.34,.56,.78): volta(g,a+(b-a)*t,b-a,.030,'couro',.009,.018,10,{'lowerarm_'+l:1.}); placa(g,g.c.raio(a+(b-a)*t,A(0,-.5,1),.030,mx=.2)[0],A(0,-.5,1),b-a,.016,.019,'couro2','prata',CHAPA,.006,{'lowerarm_'+l:1.})
        punho(g,l,'luva'); M,W,s=garra_base(g,l,'aco2','aco',.060); caixa(g,M(-.110,.030,0),M(.036,.008,0),M(0,.010,0),M(0,0,.044),'aco2',W)
        for u in(-.034,0,.034): botao(g,M(-.022,.062,u),M(0,1,0),.014,'aco',W)
        garra3(g,l,P_ACO,'aco','aco2',.0235,(-.038,0,.038),.60,anel='aco2')
    return g,cores(dente=(250,246,236),fera=(52,50,60),fera2=(36,35,44),pelo=(54,51,62),pelo2=(41,39,50),pelo3=(74,70,84),olhof=(255,196,30),goela=(60,18,26),couro=(80,48,34),couro2=(64,40,30),colete=(78,48,34),colete2=(58,37,29),couro3=(124,80,50),prata=(176,178,190),prata2=(130,132,144),lua=(226,228,238),calca=(50,48,62),aco=(200,202,214),aco2=(132,134,148)),dict(METAL,prata=.7,prata2=.6,aco=.75,aco2=.6,lua=.5),dict(BR,olhof=.9)
# ================================================ 3. Alfa Prateado (arte feral_lobo)
def fenw():
    J,zc,z3,zg=medidas2(); zb=.50; g=base([alt(zc),perna(zb)],lambda x,y,z:'' if z<zc-.03 else 'pele'); c=rosto(g); cabelo(c,'coque',peito=0); coque(c,'prata',1.15); trancas(c,'prata',-.36); riscas_peito(g,z3-.04); riscas_braco(g,s0=.120)
    for s in(-1,1): correia(g,[(0,-.15,z3+.035),(s*.075,-.14,z3+.085),(s*.130,-.10,z3+.135)],.024,'negro',.009,.008,4); correia(g,[(0,-.15,z3+.035),(s*.080,-.14,z3-.010),(s*.160,-.06,z3-.055)],.024,'negro',.009,.008,4)
    q=noC(g,A(0,0,z3+.035),(0,-1,0),.020); aro_(g,q,(0,-1,.1),Z_,[(.034*Co(a),.034*S(a)) for a in(TAU*i/8 for i in range(8))],'prata',.014,.012,CORPO_S)
    dorso_pelo(g,[z3-.12,z3-.04,z3+.04,z3+.11,z3+.17],L=.20,off=.03); gola_pelo(g,'pelo',r=(.150,.265),ang=(56,304),fil=3,L=.13); ombro_pelo(g,L=.160,r=(.165,.160,.130))
    for l in 'lr':
        s=lado_s(l); W={'spine_03':.62,'clavicle_'+l:.38}; q=A(s*.205,-.182,z3+.120); n=A(s*.22,-1,-.10); q2,N=disco(g,q,n,.074,'prata2','prata3',W,.018,'prata'); fera(g,q2+N*.004,N+A(-s*.5,0,-.1),Z_,.034,W,'prata','prata2','pupila',tipo='lobo',dente='prata',nariz='prata2')
        for dx,L in((-.036,.085),(0,.105),(.036,.085)): p=q+A(dx,-.006,-.070); tuboo(g,[p+Z_*.010,p-Z_*.014],[.013,.016],'prata',W,6); espinho(g,p-Z_*.010,p-Z_*L+A(-s*.018,0,0),.0155,'osso2',W,6,p-Z_*L*.5+A(s*.006,-.012,0),.06)
        cano(g,l,'ante',.20,.95,.016,'prata2','prata',.018,abre=.006); a,b=J['lowerarm_'+l],J['hand_'+l]
        for t,e in((.42,.018),(.60,-.018),(.76,.014)): volta(g,a+(b-a)*t,b-a,.014,'prata',.008,.018,10,{'lowerarm_'+l:1.},inc=e)
        pelo_perna(g,l,.16,'pelo',12,.095,.044,2,.018,parte=('lowerarm_','hand_'),cai=-.25,abre=1.); pelo_perna(g,l,.86,'pelo',11,.065,.036,1,.016,parte=('lowerarm_','hand_'),cai=.5,abre=1.)
        mao(g,l,'punho','pele'); M,W,s=garra_base(g,l,'prata2','prata',.060); [botao(g,M(-.016,.064,u),M(0,1,0),.016,'prata',W) for u in(-.036,0,.036)]; garra3(g,l,P_ACO,'aco','prata2',.0250,(-.038,0,.038),.60,inl='azulb',anel='prata')
    calca_f(g,zb,'calca',.020,.046)
    for s in(-1,1):
        painel(g,zc-.03,s*142,38,.44,'roxo','prata',.06,.080,.016,.012); painel(g,zc-.03,s*86,34,.42,'roxo2','prata',.06,.090,.022,.012); painel(g,zc-.03,s*38,20,.36,'roxo2','prata',.06,.070,.026,.011)
        for a,la,cp in((s*118,32,.24),(s*62,28,.22)): P=painel(g,zc-.03,a,la,cp,'pano','prata',-.05,.095,.052,.013); [P.linha(g,.62,v,[(-.020,.018),(0,-.016),(.020,.018)],'prata',.007) for v in(.3,.7)]
    tabardo(g,zc-.02,.15,.12,.62,'roxo2','prata',.012,tras=1,off=.034,abre=.06,ponta=.08,ossos=('tbt1','tbt2')); R,W=tabardo(g,zc-.02,.17,.13,.66,'roxo','prata',.012,x0=.0,off=.046,abre=.06,ponta=.09); Pano(R,W).linha(g,.80,.5,losango(.022,.040),'prata',.009,1); R,W=tabardo(g,zc-.02,.110,.120,.44,'pano','prata',.014,off=.064,abre=.07,ponta=.08); P=Pano(R,W)
    for u in(.34,.62): P.linha(g,u,.5,[(0,.050),(.026,.014),(0,-.030),(-.026,.014)],'prata',.009,1)
    cinto(g,zc-.004,.074,'prata2',.014,.022); [cinto(g,zc+e,.014,'prata',.018,.024) for e in(-.040,.032)]
    for a in(-60,-36,36,60,100,-100,150,-150): d=A(S(rad(a)),-Co(rad(a)),0); chapa(g,g.c.raio(centro(g,zc-.004),d,.038)[0],d,Z_,losango(.020,.024),'prata',.010,{'pelvis':1.})
    pv={'pelvis':1.}; o=noC(g,centro(g,zc-.006),(0,-1,0),.046); q,N=disco(g,o,(0,-1,0),.070,'prata','azule',pv,.022,'prata',12); pata(g,q+N*.004,N,.046,'azulb',pv,.006)
    bota_f(g,zb-.02,'prata2',bico='prata')
    for l in 'lr':
        pelo_perna(g,l,.16,'pelo',13,.140,.060,2,.026,abre=.8); f=greva(g,l,'prata2','prata',.36,.84,.020,lb=.018); q,d,W=f(.56,6*lado_s(l),.030); chapa(g,q,d,Z_,[(-.046,.070),(0,.090),(.046,.070),(.030,-.060),(0,-.090),(-.030,-.060)],'prata',.018,W,base=.02); pelo_perna(g,l,.90,'pelo',11,.075,.044,1,.022,abre=.9); tira_pe(g,l,'prata',-.045,.030); tira_pe(g,l,'prata3',-.085,.030)
    return g,cores(dente=(250,246,236),pelo=(214,212,226),pelo2=(186,182,202),pelo3=(232,232,242),negro=(40,38,46),prata=(188,190,204),prata2=(124,126,142),prata3=(84,86,104),osso2=(214,214,224),roxo=(78,40,134),roxo2=(96,52,160),pano=(44,42,66),calca=(38,38,68),aco=(206,210,224),azule=(18,34,90),azulb=(60,140,255),goela=(70,72,86)),dict(METAL,prata=.75,prata2=.65,prata3=.6,aco=.75,osso2=.4),dict(BR,azulb=.85)
# ================================================ 4. Urso Ancestral (arte feral_urso)
def fenu():
    J,zc,z3,zg=medidas2(); zb=.43; g=base([alt(zc),perna(zb)],lambda x,y,z:'' if zc-.20<z<zc-.05 and abs(x)<.3 or z<zb-.06 else 'pele'); c=rosto(g); cabelo(c,'capuz'); capuz(g,c,'urso','pelo','pelo2',cai=.17); riscas_peito(g,z3+.01); riscas_braco(g,'l',.130)
    colar_dentes(g,5,30,z3+.140,.082,cai=.050,r=.0165,meio=1.35)
    Q,N=correia(g,[(-.150,-.11,z3+.120),(-.075,-.15,z3+.060),(.0,-.15,z3-.015),(.090,-.14,z3-.105),(.165,-.06,zc+.10)],.050,'couro2',.010,.010,8); correia(g,[(.160,.02,zc+.10),(.10,.12,z3-.08),(-.02,.16,z3+.02),(-.120,.12,z3+.12)],.050,'couro2',.010,.010,7)
    i=12; q=Q[i]+un(N[i])*.012; t=un(Q[i+2]-Q[i-2]); placa(g,q,N[i],t,.040,.040,'couro2','bronze',CHAPA,.010,CORPO_S,b=.62)
    capa_pelo(g,1.14,.24,.44,fil=8,L=.30,larg=.080,off=.06); dorso_pelo(g,[z3+.06,z3+.13,z3+.18],L=.22,off=.06); gola_pelo(g,'pelo',r=(.155,.270),ang=(70,290),fil=3,L=.15); ombro_pelo(g,L=.175,r=(.165,.160,.126))
    # ombreira de couro com pegada, folha e duas presas (lado direito)
    o,X,Zn,q,nn,W=ombro_placa(g,'r',(.205,.205,.164),'couro2','bronze',32,(.020,0,-.006),(-112,112),(6,80),.026); ombro_placa(g,'r',(.206,.204,.166),'couro6','bronze',24,(-.014,0,.022),(-110,110),(4,54),.024)
    p=q(50,-62)*1.0; n=nn(50,-62); q2,N2=disco(g,p+n*.020,n,.044,'bronze2','couro2',W,.012,'bronze'); pata(g,q2+N2*.003,N2,.030,'bronze',W,.005); [folha(g,q(34,-10)+nn(34,-10)*.022,X*a+Y_*b,nn(34,-10),.070,.020,'bronze',W,.1) for a,b in((.3,-1),(.9,-.5),(-.5,-.9))]
    for t,L in((-34,.24),(-4,.22)): a=q(66,t); d=un(nn(66,t)+A(-.2,-.5,.2)); tuboo(g,[a-d*.014,a+d*.022],[.042,.037],'bronze',W,7); espinho(g,a,a+d*L*.55+A(-.72,-.35,-.25)*L*.75,.035,'garra',W,7,a+d*L*.75+Z_*L*.10,.05)
    for t in(-88,-44,30,70): botao(g,q(76,t),nn(76,t),.012,'bronze',W)
    # saia de pele, avental de couro rasgado, cinto com cabeca de urso
    for a in(-150,-112,-74,-36,36,74,112,150): painel(g,zc-.02,a,22,.36+.04*((a//38)%2),'couro4',None,.13,.060,.012)
    saia_pelo(g,zc-.01,lambda a:.33+.06*abs(S(rad(a))),('pelo','pelo2','pelo3'),3,10,L=.21,larg=.056,abre=lambda a:.080+.030*max(0,Co(rad(a))),off=.022,ang=(24,336)); tabardo(g,zc-.02,.20,.24,.50,'pelo2',None,tras=1,off=.036,abre=.06,ponta=.10,ossos=('tbt1','tbt2'))
    for x,w,L,cl,of in((-.055,.085,.40,'couro4',.046),(.058,.090,.44,'couro4',.046),(0,.115,.47,'couro5',.060)): tabardo(g,zc-.03,w,w*1.25,L,cl,None,x0=x,off=of,abre=.06,ponta=.085)
    pelo_cinta(g,zc+.036,24,'pelob',.070,.046,.016,d=(0,0,.4),abre=1.); cinto(g,zc-.004,.060,'couro2',.014,.026); [cinto(g,zc+e,.010,'bronze2',.018,.027) for e in(-.032,.024)]
    for a in(-70,-48,48,70): d=A(S(rad(a)),-Co(rad(a)),0); botao(g,g.c.raio(centro(g,zc-.004),d,.042)[0],d,.012,'bronze',{'pelvis':1.})
    pv={'pelvis':1.}; o=noC(g,centro(g,zc),(0,-1,0),.050); fera(g,o+A(0,-.010,.006),(0,-1,-.10),Z_,.072,pv,'bronze3','bronze2','olhof',tipo='urso',mand=1,abre=.50)
    bota_f(g,zb,'bota',bico='couro2')
    for l in 'lr':
        pelo_perna(g,l,.30,'pelob',13,.110,.056,2,.022,cai=.5,abre=1.1); enfaixa(g,l,(.42,.52,.62),cl='couro',larg=.030,off=.022,inc=.040); enfaixa(g,l,(.78,),cl='couro',larg=.030,off=.022,inc=.0); [botao(g,g.c.raio(J['calf_'+l]+(J['foot_'+l]-J['calf_'+l])*t,A(0,-1,0),.032,mx=.2)[0],(0,-1,0),.011,'bronze',{'calf_'+l:1.}) for t in(.47,.57,.78)]; tira_pe(g,l,'couro',-.050,.032)
        cano(g,l,'ante',.20,.95,.014,'bota',None); enfaixa(g,l,(.34,.50,.66,.82),'ante','couro',.026,.020,.010); pelo_perna(g,l,.15,'pelob',12,.080,.044,2,.018,parte=('lowerarm_','hand_'),cai=-.2,abre=1.1)
        punho(g,l,'bota'); M,W,s=garra_base(g,l,'bronze2','bronze',.060); [botao(g,M(-.012,.064,u),M(0,1,0),.019,'bronze',W) for u in(-.038,0,.038)]; garra3(g,l,P_ACO,'garra','garra2',.0255,(-.040,0,.040),.60,osso=1)
    return g,cores(dente=(250,246,236),pelo=(104,66,43),pelo2=(82,50,33),pelo3=(126,83,54),pelob=(206,184,158),forro=(54,32,24),olhof=(255,190,40),goela=(70,20,22),couro2=(64,42,34),couro6=(88,56,40),bronze=(196,130,66),bronze2=(132,82,42),bronze3=(166,106,54),bota=(74,48,38),couro4=(128,62,36),couro5=(158,76,42)),dict(METAL,bronze=.6,bronze2=.5,bronze3=.5),dict(BR,olhof=.9)
# ================================================ 5. Vidente das Estrelas (arte feral_estrela)
def fene():
    J,zc,z3,zg=medidas2(); zb=.50; zk=J['calf_l'][2]; g=base([alt(zc),perna(.135)]+braco(J['lowerarm_l'][0]+.09),lambda x,y,z:'' if z>.16 and (z<zc+.02 or (abs(x)<.18 and z<zg-.07)) else 'pele'); c=rosto(g); cabelo(c,'rabo',peito=0); rabo_alto(c,'ouro'); joia(g,c.m((0,.046,.285)),(0,-.7,.7),.014*c.k,{'head':.8,'cab1':.2},1.3,'gema','ouro')
    # couraca azul-noite com estrela; barriga trancada
    peitoral(g,zc,z3-.045,'tranca',.012,.20); peitoral(g,z3-.110,zg-.005,'noite',.018,.215)
    for i in range(4): z=zc+.045+.040*i; [frente(g,[(x-.030*e,z-.022),(x+.030*e,z+.022)],'tranca2',.009,.017,.006,1) for x in(-.11,-.055,0,.055,.11) for e in(-1,1)]
    fio_=lambda P,w=.014,o=.024:(frente(g,P,'ouro',w,o,.008,3),frente(g,[(-x,z) for x,z in P],'ouro',w,o,.008,3))
    fio_([(0,z3-.100),(.060,z3-.072),(.120,z3-.060),(.175,z3-.040)],.018); fio_([(0,z3+.090),(.055,z3+.115),(.110,z3+.112)],.014); fio_([(.030,z3-.030),(.075,z3-.050),(.115,z3-.020),(.100,z3+.010),(.080,z3-.004)],.010)
    for L in([(-.145,.060),(-.110,.085),(-.090,.050),(-.120,.035),(-.145,.060)],[(.085,.030),(.115,.050),(.140,.035),(.125,.080)]):
        frente(g,[(x,z3+z) for x,z in L],'ouro',.005,.024,.004,1); [botao(g,noC(g,A(x*.55,.01,z3+z),(x*.45,-.11,0),.024),(x,-1,0),.0085,'ouro') for x,z in L]
    o=noC(g,A(0,0,z3+.040),(0,-1,0),.034); chapa(g,o,(0,-1,.1),Z_,estrela(.085,.026,4,0,1.1),'ouro',.016,CORPO_S); chapa(g,o+A(0,-.004,0),(0,-1,.1),Z_,estrela(.050,.018,4,45),'ouro',.014,CORPO_S); chapa(g,o+A(0,-.012,0),(0,-1,.1),Z_,estrela(.046,.020,4),'gema',.018,CORPO_S)
    # sobrecapa nos ombros, gola de pele, barra com medalhas
    for l in 'lr':
        s=lado_s(l); o,X,Zn,q,nn,W=ombro_placa(g,l,(.186,.168,.122),'roxo','ouro',24,(-.004,0,-.022),(-180,180),(0,90),.022,n=14,peso=(.70,.30)); P=[q(f,t)+nn(f,t)*.008 for f,t in((82,-60),(60,-46),(50,-64),(62,-78),(72,-66))]; friso(g,P,o,'ouro',.014,W); P=[q(f,t)+nn(f,t)*.008 for f,t in((80,10),(56,4),(50,-14),(62,-20))]; friso(g,P,o,'ouro',.012,W)
    manga_f(g,'vinho',J['lowerarm_l'][0]+.10)
    R,W=capa(g,'roxo',.30,.20,.25,'ouro',.022,m=3,n=7,z0=z3+.16,off=.05,abraca=.5,ossos=('sol1','sol1','sol2')); dorso_pelo(g,[z3+.12,z3+.17],L=.14,off=.05); gola_pelo(g,'pelo',z=J['neck_01'][2]+.060,r=(.110,.300),fil=5,L=.150,larg=.062,cai=.055,ang=(44,316))
    b=[A(x,-.178-.010*(abs(x)<.05),z3+.128) for x in(-.090,0,.090)]; tuboo(g,b,.013,'couro',CORPO_S,6)
    for s in(-1,1): q,N=disco(g,A(s*.100,-.196,z3+.128),(s*.12,-1,.05),.036,'ouro','ouro2',CORPO_S,.014); chapa(g,q+N*.002,N,Z_,estrela(.026,.009,8),'ouro',.008,CORPO_S)
    # calca, saias em camadas
    calca_f(g,zk-.06,'vinho',.022,.044)
    for s in(-1,1):
        painel(g,zc-.03,s*130,48,.50,'noite2','ouro',.06,.090,.014,.014,n=5); painel(g,zc-.03,s*66,34,.48,'roxo','ouro',-.05,.095,.020,.014,n=5); painel(g,zc-.03,s*104,46,.30,'roxo','ouro',.06,.085,.036,.014,n=5); P=painel(g,zc-.03,s*36,20,.40,'roxo2','ouro',-.04,.080,.034,.014)
        P.linha(g,.70,.5,[(-.030*s,-.050),(.020*s,-.030),(.030*s,.020),(0,.040),(-.016*s,.014)],'ouro',.009)
    tabardo(g,zc-.02,.20,.24,.56,'noite2','ouro',.016,tras=1,off=.040,abre=.06,ponta=.06,ossos=('tbt1','tbt2')); tabardo(g,zc-.02,.110,.130,.72,'roxo','ouro',.014,x0=.030,off=.060,abre=.07,ponta=.11); R,W=tabardo(g,zc-.0,.150,.185,.58,'noite','ouro',.016,off=.076,abre=.08,ponta=.10,m=7); P=Pano(R,W)
    constel(g,P,.34,.5,[(-.030,.085),(.010,.115),(.034,.060),(.016,.005),(-.026,-.030),(.030,-.060),(-.034,-.085)],r=.011,lg=.006); P.linha(g,.76,.5,[(-.050,-.060),(-.005,-.040),(.040,.0),(.030,.050),(-.005,.050),(-.010,.020),(.014,.016)],'ouro',.012)
    pelo_cinta(g,zc+.014,24,'pelo',.080,.050,.018,d=(0,0,-.5),abre=1.); pelo_cinta(g,zc+.036,22,'pelo',.065,.046,.018,d=(0,0,.5),abre=1.)
    for a in(-56,56): bolsa(g,a,zc-.085,'couro',.044,.046,.034,'couro2','ouro',.070)
    for l in 'lr':
        s=lado_s(l); enfaixa(g,l,(.30,.38,.46,.54,.62,.70,.78,.86,.94),cl='couro',larg=.040,inc=.030,off=.008); g.casca(lambda C,s=s:(C[:,2]<zk-.02)&(C[:,2]>.135)&(C[:,0]*s>0),.005,'couro2'); dedos_pe(g,l)
        pelo_perna(g,l,.14,'pelo',13,.110,.054,2,.030,cai=.2,abre=1.2); q,d,W=greva_placa(g,l,[(-.064,.020),(-.046,.100),(0,.150),(.046,.100),(.064,.020),(.044,-.070),(0,-.150),(-.044,-.070)],'roxo','ouro',.17,.030,.072); W={'calf_'+l:.8,'thigh_'+l:.2}; joia(g,q+d*.004,d,.026,W,1.7,'gema','ouro',8); [chapa(g,q+Z_*z+d*-.004,d,Z_,f,'ouro',.012,W) for z,f in((.108,[(-.030,-.016),(0,.040),(.030,-.016),(0,-.030)]),(-.100,[(-.028,.020),(0,.034),(.028,.020),(0,-.046)]))]
        cano(g,l,'ante',.36,.94,.016,'roxo','ouro',.020,abre=.010); P=[g.c.raio(J['lowerarm_'+l]+(J['hand_'+l]-J['lowerarm_'+l])*t,A(0,y,1),.022,mx=.2)[0] for t,y in((.84,-.9),(.70,-.2),(.56,-.3),(.52,-.9),(.62,-1.1),(.66,-.7))]; friso(g,P,J['lowerarm_'+l]*.4+J['hand_'+l]*.6,'ouro',.011,{'lowerarm_'+l:1.}); pelo_perna(g,l,.30,'pelo',12,.090,.046,2,.022,parte=('lowerarm_','hand_'),cai=-.1,abre=1.2)
        punho(g,l,'couro2'); M,W,s=garra_base(g,l,'couro2',None,.056); o=M(-.020,.066,0); chapa(g,o,M(0,1,0),M(1,0,0),estrela(.082,.050,8,0),'ouro',.016,W); chapa(g,o+M(0,.010,0),M(0,1,0),M(1,0,0),estrela(.044,.022,4),'gema',.022,W); garra3(g,l,P_ACO,'aco','noite',.0270,(-.040,0,.040),.60,inl='noite3',anel='ouro')
    return g,cores(dente=(250,246,236),pelo=(206,186,152),pelo2=(184,160,126),pelo3=(224,208,178),noite=(38,32,112),noite2=(48,30,100),noite3=(40,54,170),roxo=(72,36,122),roxo2=(88,48,146),vinho=(92,26,48),tranca=(74,44,34),tranca2=(118,76,50),gema=(40,130,255),ouro2=(150,100,40),aco=(212,216,230)),dict(METAL,ouro=.75,ouro2=.6,aco=.75),dict(BR,gema=.8,noite3=.3)
# ================================================ 6. Sombra da Pantera (arte feral_pantera)
def penas_(g,P,N,D,L,w,cls,W,seed=1,arco=.10):
    rg=np.random.default_rng(seed)
    for i,(p,n,d) in enumerate(zip(P,N,D)): folha(g,p,un(A(*d)+rg.normal(0,.05,3)),n,(L if np.isscalar(L) else L[i])*(.9+.2*rg.random()),w*(.9+.25*rg.random()),cls[i%len(cls)],W if isinstance(W,dict) or W is None else W[i],arco,(1.1,.9,1.)[i%3])
def saia_penas(g,z0,comp,cls,fil=3,n=14,L=.17,w=.030,abre=.07,off=.012,ang=(0,360),seed=3):
    """saia de penas em fileiras"""
    cf=comp if callable(comp) else (lambda a:comp); a0,a1=ang; R,W=saia(g,z0,lambda a:cf(a)*.80,cls[-1],None,abre=abre,ang=ang,n=max(6,int((a1-a0)/16)),m=5,off=off,coxa=.96,tom=.75); P=Pano(R,W)
    for i in range(fil):
        m=int(n*(1+.12*i)); u=.84*(1-i/fil); V=[(j+.5*(i%2)+.25)/m for j in range(m)]; penas_(g,[P.p(u,v,.003+.004*i) for v in V],[P.nor(u,v)+Z_*.1 for v in V],[-Z_+P.nor(u,v)*.18 for v in V],[L*(.7+.3*cf(a0+(a1-a0)*v)/max(cf(0),cf(90))) for v in V],w,cls,[P.w(u,v) for v in V],seed+i,.14)
    return P
def penas_membro(g,l,t,angs,L,w,cls,parte='canela',off=.02,cai=(0,0,-1),sai=.55):
    o1,o2={'canela':('calf_','foot_'),'ante':('lowerarm_','hand_'),'braco':('upperarm_','lowerarm_')}[parte]; a,b=g.J[o1+l],g.J[o2+l]; s=lado_s(l); D=[A(S(rad(x))*s,-Co(rad(x)),0) for x in angs]; P=[g.c.raio(a+(b-a)*(t+.06*(i%2)),d,off,mx=.2)[0] for i,d in enumerate(D)]; penas_(g,P,D,[A(*cai)+d*sai for d in D],L,w,cls,{o1+l:1.},5)
def fenp():
    J,zc,z3,zg=medidas2(); g=base([alt(zc-.05)],lambda x,y,z:'' if zc-.20<z<zc-.05 and abs(x)<.3 else 'pele'); c=rosto(g); cabelo(c,peito=0); riscas_peito(g,z3+.01); riscas_braco(g,'l',.130)
    # lenco no pescoco com presa
    zn=J['neck_01'][2]; W={'spine_03':.6,'neck_01':.4}
    for i,(dz,r,rx_,inc,ty) in enumerate(((-.020,.030,.128,-.012,-.014),(.012,.028,.112,.012,-.010),(.040,.022,.094,-.006,-.006))): P=[A(rx_*S(a),J['neck_01'][1]+ty-rx_*.90*Co(a),zn+dz-.040*(1-i*.3)*max(0,Co(a))+inc*S(a)) for a in(TAU*k/14 for k in range(14))]; V,F=tubo(P,r,6,1); F=vira_(V,F); g.poe(V,F,'lenco' if i%2==0 else 'lenco2',W,[(1.10,1.,.86,.80,.92,1.05)[k%6] for k in range(len(F))])
    for s in(-1,1): TH.faixa_t(g,[(s*.070,-.12,z3+.120),(s*.034,-.15,z3+.090),(0,-.15,z3+.060)],'couro2',.010,.010,.007,4,0)
    q=noC(g,A(0,0,z3+.060),(0,-1,0),.016); tuboo(g,[q+Z_*.014,q-Z_*.022],[.020,.023],'ouro',CORPO_S,7); espinho(g,q-Z_*.014,q+A(.010,-.014,-.115),.021,'garra',CORPO_S,6,q+A(-.014,-.020,-.055),.06)
    Q,N=correia(g,[(-.150,-.11,z3+.110),(-.075,-.15,z3+.045),(.0,-.15,z3-.035),(.090,-.14,z3-.125),(.165,-.06,zc+.08)],.046,'couro',.010,.010,8); correia(g,[(.160,.02,zc+.08),(.10,.12,z3-.09),(-.02,.16,z3+.0),(-.120,.12,z3+.12)],.046,'couro',.010,.010,7); q=Q[9]+un(N[9])*.014; aro_(g,q,N[9],Z_,[(.036*Co(a),.036*S(a)) for a in(TAU*i/9 for i in range(9))],'prata',.018,.014,CORPO_S)
    # ombreira direita: prata e turquesa com pantera, lua e penas
    l='r'; s=-1; o=J['upperarm_r']; Wb={'clavicle_r':.45,'upperarm_r':.55}
    for k,(x,L,n) in enumerate(((-.170,.24,7),(-.125,.22,7),(-.080,.19,7))): Y=np.linspace(-.110,.120,n); penas_(g,[o+A(x+.02*abs(y)*4,y,.030-.9*abs(x+.06)) for y in Y],[A(-.8,y*3,.5) for y in Y],[A(-.75,y*1.6,-.85) for y in Y],L,.036,('penar','penar2'),Wb,k)
    ombro_placa(g,l,(.172,.166,.134),'turq','prata',34,(.022,0,-.018),(-108,108),(6,88),.026); o_,X,Zn,q,nn,W=ombro_placa(g,l,(.178,.172,.142),'turq','prata',22,(-.012,0,.020),(-112,112),(4,66),.026)
    p=q(50,-56); n=nn(50,-56); fera(g,p+n*.012,un(n+A(.9,-.3,-.1)),Z_,.048,W,'prata','prata2','pupila',tipo='pantera',mand=1,dente='prata',nariz='prata2'); p=q(30,20); n=nn(30,20); joia(g,p+n*.016,n,.036,W,1.15,'gema','prata',8)
    for P,r in(([q(6,180),q(6,180)+A(.030,-.030,.085),q(6,180)+A(-.040,-.045,.165)],.030),([q(40,10)+Zn*.02,q(40,10)+A(-.100,-.02,.055),q(40,10)+A(-.185,-.02,.020)],.026)): espinho(g,P[0],P[2],r,'prata',W,6,P[1],.05)
    # bracelete no braco esquerdo
    a,b=J['upperarm_l'],J['lowerarm_l']; [volta(g,a+(b-a)*t,b-a,.014,'prata',.012,.006,12,{'upperarm_l':1.},inc=e) for t,e in((.50,.022),(.60,-.022))]
    # cinto de lua, saia de penas, abas roxas
    saia_penas(g,zc-.02,lambda a:.28+.05*abs(S(rad(a))),('penac','penac2','penac3'),3,16,.17,.034,ang=(30,330)); tabardo(g,zc-.02,.24,.28,.50,'pano2',None,tras=1,off=.030,abre=.06,ponta=.06,ossos=('tbt1','tbt2'))
    for s in(-1,1): painel(g,zc-.02,s*56,42,.50,'pano2',None,-.08,.060,.006,n=6); painel(g,zc-.02,s*118,44,.46,'pano2',None,.08,.066,.006,n=6); P=painel(g,zc-.06,s*84,36,.45,'pano','prata',.11,.105,.040,.016,n=5); P.linha(g,.60,.5,[(-.030*s,.040),(.004*s,.0),(-.014*s,-.014),(.024*s,-.060)],'prata',.012)
    R,W=tabardo(g,zc-.02,.150,.160,.52,'pano','prata',.018,off=.066,abre=.095,ponta=.10); P=Pano(R,W)
    for u,k in((.40,.9),(.80,1.1)): [P.forma(g,u,.5,[(x*k,z*k) for x,z in f],'prata',.006) for f in([(0,-.050),(.014,0),(0,.050),(-.014,0)],[(.010,-.040),(.052,.030),(.022,.008)],[(-.010,-.040),(-.022,.008),(-.052,.030)])]
    pelo_cinta(g,zc+.030,24,'pelob',.060,.044,.016,d=(0,0,.5),abre=1.); cinto(g,zc-.008,.060,'couro2',.014,.026); [cinto(g,zc+e,.008,'couro',.018,.027) for e in(-.034,.018)]; presas(g,zc-.035,(-48,-30,30,48),.140,.022,capu='prata',off=.070)
    for a in(-80,-60,60,80,120,-120,160,-160): d=A(S(rad(a)),-Co(rad(a)),0); botao(g,g.c.raio(centro(g,zc-.008),d,.040)[0],d,.012,'turq2',{'pelvis':1.})
    pv={'pelvis':1.}; o=noC(g,centro(g,zc-.006),(0,-1,0),.062); disco(g,o,(0,-1,0),.050,'couro2','couro2',pv,.008,'prata'); chapa_lua(g,o+A(0,-.018,0),(0,-1,0),Z_,.058,'prata',pv,.022,-135); q=o+A(.008,-.020,.006); chapa(g,q,(0,-1,0),Z_,[(.030*Co(a),.030*S(a)) for a in(TAU*i/7 for i in range(7))],'gema',.018,pv)
    for l in 'lr':
        s=lado_s(l); dedos_pe(g,l); enfaixa(g,l,(.30,.42,.54,.66,.78,.88),cl='couro2',larg=.036); enfaixa(g,l,(.80,.90),cl='prata',larg=.020,off=.014,inc=.03); penas_membro(g,l,.24,(60,84,108,132,156),.22,.034,('penar','penar2'),off=.020); f=[(-.070,.165),(-.020,.120),(.040,.135),(.074,.190),(.066,.060),(.040,-.060),(.016,-.150),(-.014,-.165),(-.034,-.070),(-.062,.040)]; f=f if s>0 else [(-x,z) for x,z in f[::-1]]; q,d,W=greva_placa(g,l,f,'prata','prata2',.36,.030,.022); x=un(np.cross(Z_,d)); chapa(g,q+x*.012*s+Z_*.050+d*.004,d,Z_,[(-.026,.050),(.012,.062),(.034,.010),(.014,-.060),(-.018,-.040)],'turq',.010,W); joia(g,q+x*.012*s+Z_*.050+d*.014,d,.017,W,1.7,'gema','prata')
        cano(g,l,'ante',.20,.93,.012,'couro2',None); enfaixa(g,l,(.34,.50,.66,.82),'ante','couro',.026,.018,.012); pelo_perna(g,l,.16,'pelob',12,.075,.042,2,.018,parte=('lowerarm_','hand_'),cai=-.2,abre=1.2); q,U,N,W=placa_braco(g,l,.52,.052,.090,'prata','prata2',((-.9,.3),(-.3,1.1),(.5,.7),(.9,.1),(.5,-.8),(-.1,-1.1),(-.7,-.6)),.024,.018); joia(g,q,N,.021,W,1.6,'gema','prata')
        punho(g,l,'couro2'); M,W,s=garra_base(g,l,'prata','prata2',.060); joia(g,M(-.020,.066,0),M(0,1,0),.022,W,1.3,'gema','prata',8); [joia(g,M(-.014,.058,u),M(0,1,0),.012,W,1.1,'gema','prata') for u in(-.042,.042)]; garra3(g,l,P_OSSO[:3]+((.215,.040),(.275,-.004),(.310,-.060)),'garra','garra2',.0235,(-.040,0,.040),.60,osso=1)
    return g,cores(dente=(250,246,236),pelo=(150,140,170),pelo2=(130,120,150),pelo3=(170,160,190),pelob=(216,212,214),lenco=(64,36,124),lenco2=(50,28,100),prata=(212,208,210),prata2=(150,146,152),turq=(26,112,124),turq2=(60,190,206),gema=(60,214,232),penar=(64,36,128),penar2=(44,26,92),penac=(104,96,126),penac2=(84,76,106),penac3=(62,54,84),pano=(62,36,128),pano2=(42,24,88),goela=(70,80,92)),dict(METAL,prata=.3,prata2=.3,ouro=.7,turq=.35),dict(BR,gema=.7)
# ================================================ 7. Xama do Inverno (arte feral_gelo)
def ossinho(g,a,b,r,W=None,cl='garra'):
    """osso simples de 5 lados, cabecas grossas"""
    a,b=A(*a),A(*b); tuboo(g,[a,a*.78+b*.22,a*.22+b*.78,b],[r*1.25,r*.80,r*.80,r*1.25],cl,W or pesa(g,(a+b)/2),5)
def pingente(g,p,L,r,W,cl='gelo'): tuboo(g,[A(*p)+Z_*.012,A(*p)-Z_*L*.35,A(*p)-Z_*L],[r,r*.85,r*.08],cl,W,5,[(1.15,.85,1.,.9,1.08)[i%5] for i in range(20)][:10]+[1,1])
def fenx():
    J,zc,z3,zg=medidas2(); zk=J['calf_l'][2]; g=base([alt(zc-.05)],lambda x,y,z:'' if zc-.24<z<zc-.05 and abs(x)<.3 else 'pele'); c=rosto(g); cabelo(c); riscas_peito(g,z3-.01); k=c.k
    # coroa de penas, ossos e gelo
    an=lambda a,z,r:c.m((S(a)*.098*r,.010-Co(a)*.106*r,z+.022*Co(a)*-.0)); V=[an(TAU*i/14,.176,1.06) for i in range(14)]; t_,F=tubo(V,.016*k,6,1); g.poe(t_,vira_(t_,F),'couro2',CABE)
    for i in range(11): a=rad(-100+20*i); p=an(a,.178,1.20); u=un(A(Co(a),S(a),0)); ossinho(g,p-u*.017,p+u*.017+Z_*.004*(-1)**i,.0115*k,CABE,'garra')
    F_=('azul1','azul2','pena_o','azul3','roxop')
    for k2,(n,L,z,r,ab) in enumerate(((13,.235,.180,1.02,.34),(12,.170,.184,1.16,.62))):
        for i in range(n): a=rad(-118+236*i/(n-1)); d=A(S(a),-Co(a)*.5,0); folha(g,an(a,z,r),Z_+d*ab+A(0,.20,0),A(S(a),-Co(a),.2),L*(1.-.22*abs(S(a)))*(.90+.16*((i*3)%4)/3)*k,.029*k,F_[(i*2+k2)%5],CABE,.06,(1.08,.92)[i%2])
    chapa(g,an(0,.180,1.26),(0,-1,.1),Z_,[(-.030*k,.006),(0,.046*k),(.030*k,.006),(0,-.034*k)],'garra',.010,CABE); joia(g,an(0,.184,1.36),(0,-1,.1),.0145*k,CABE,1.6,'gelo','garra')
    colar_dentes(g,7,44,z3+.155,.095,'gelo','couro2',.0185,.018,.070,1.45)
    # ombro direito: placas de couro/madeira com ossos, chifre de gelo e pingentes
    o_=J['upperarm_r']; Wb={'clavicle_r':.45,'upperarm_r':.55}; penas_(g,[o_+A(-.130,y,-.02) for y in np.linspace(-.09,.10,6)],[A(-.8,y,.3) for y in np.linspace(-.6,.6,6)],[A(-.55,y,-1) for y in np.linspace(-.5,.5,6)],.20,.034,('azul3','roxop'),Wb,2); pelo_ombro(g,'r','pelo',(.150,.148,.110),.120,.050,.020,((70,9),(88,11)),(-165,165),(-.0,0,-.02))
    ombro_placa(g,'r',(.176,.170,.134),'couro','couro2',38,(.030,0,-.034),(-108,108),(6,86),.026); o,X,Zn,q,nn,W=ombro_placa(g,'r',(.180,.174,.144),'couro','couro2',22,(-.010,0,.014),(-112,112),(4,70),.026)
    for f,t,L in((60,-70,.10),(60,-36,.12),(58,0,.13),(58,38,.11)): a=q(f,t); d=un(nn(f,t)+Z_*.5); tuboo(g,[a-d*.010,a+d*.012],[.030,.027],'couro2',W,6); espinho(g,a,a+d*L,.024,'garra',W,6,a+d*L*.5+Z_*.012,.05)
    b=[q(20,180)+A(.02,0,.01),q(4,0)+A(-.030,0,.060),q(4,0)+A(-.135,-.010,.090),q(4,0)+A(-.230,-.030,.050),q(4,0)+A(-.285,-.050,-.050)]; B,_=curva(np.array(b),3); n=len(B); tuboo(g,B,.046*np.interp(np.linspace(0,1,n),[0,.3,.7,1],[.9,1.,.62,.03]),'gelo',W,7); [tuboo(g,[B[i],B[i+1]],[.054,.052],'couro2',W,8) for i in(1,4)]; espinho(g,b[0]+A(.01,-.01,-.01),b[0]+A(.055,-.03,.090),.026,'garra',W,6,b[0]+A(.060,-.02,.02),.05)
    for t,L in((-84,.10),(-62,.13),(-34,.09),(10,.12),(44,.10)): a=q(70,t); tuboo(g,[a+nn(70,t)*.004-Z_*.004,a+nn(70,t)*.010+Z_*.012],[.024,.018],'gelo',W,5); pingente(g,a+nn(70,t)*.008,L,.018,W)
    # ombro esquerdo: leque de penas, osso e pingentes
    pelo_ombro(g,'l','pelo',(.150,.148,.112),.120,.050,.020,((24,6),(50,9),(74,11)),(-165,165),(-.010,0,.0)); o=J['upperarm_l']; Wl={'clavicle_l':.5,'upperarm_l':.5}
    for i,(x,y,L) in enumerate(((-.50,-.35,.17),(-.25,-.30,.23),(.02,-.25,.27),(.30,-.20,.29),(.58,-.10,.27),(.86,-.05,.23),(-.30,.25,.20),(.10,.30,.25),(.50,.35,.25),(.90,.30,.20))): folha(g,o+A(.030+x*.065,-.060+y*.14,.105-.03*x*x),A(x*.75+.1,y*.5,1),A(.1,-1,.1) if y<0 else A(.1,1,.1),L*1.15,.034,('azul1','azul2','pena_o','pena_o','pena_o','azul2','azul3','azul1','pena_o','azul2')[i],Wl,.05,(1.06,.92)[i%2])
    for i in range(6): a=rad(-80+32*i); p=o+A(.045+.125*Co(a)*.75,-.030+.150*S(a)*-1 if 0 else -.020-.145*Co(rad(-80+32*i-40)),.060); 
    P=[o+A(x,y,z) for x,y,z in((-.060,-.155,.070),(.010,-.172,.060),(.080,-.160,.040),(.135,-.105,.020),(.155,-.020,.010),(.140,.070,.015))]; [ossinho(g,a,b_,.017,Wl,'garra') for a,b_ in zip(P[:-1],P[1:])]; [pingente(g,(a+b_)/2+A(0,-.004,-.006),L,.017,Wl) for a,b_,L in zip(P[:-1],P[1:],(.09,.13,.10,.12,.09))]
    # calcao e saia de pele azul, cinto com gelo
    g.casca(lambda C:(C[:,2]<zc-.02)&(C[:,2]>zk+.16)&(np.abs(C[:,0])<.34),.016,'panoe')
    for l in 'lr': pelo_perna(g,l,.52,'pelo',13,.135,.064,1,.026,parte=('thigh_','calf_'),cai=1.); [volta(g,J['thigh_'+l]+(J['calf_'+l]-J['thigh_'+l])*t,Z_,.034,'couro',.012,.026,12,{'thigh_'+l:1.},mx=.25) for t in(.38,.50)]; [botao(g,g.c.raio(J['thigh_'+l]+(J['calf_'+l]-J['thigh_'+l])*t,(.2*lado_s(l),-1,0),.040,mx=.25)[0],(.2*lado_s(l),-1,0),.012,'garra',{'thigh_'+l:1.}) for t in(.38,.50)]
    saia_pelo(g,zc-.01,lambda a:.27+.08*abs(S(rad(a))),('pelo','pelo2','pelo3'),3,10,L=.20,larg=.056,abre=lambda a:.078+.040*max(0,Co(rad(a))),off=.030,ang=(20,340)); ponta_pelo(g,zc-.02,.60,('pelo','pelo3','pelo2'),0,.19,.09,1,.040,L=.22,fil=4); ponta_pelo(g,zc-.02,.62,('pelo','pelo3','pelo2'),0,.14,.08,0,.014,L=.22,fil=4,abre=.03)
    R,W=tabardo(g,zc-.02,.130,.150,.44,'azulp','branco',.018,off=.072,abre=.095,ponta=.09); P=Pano(R,W); P.forma(g,.52,.5,[(0,.150),(.022,0),(0,-.150),(-.022,0)],'azulp2',.008)
    pelo_cinta(g,zc+.046,24,'pelo',.080,.050,.018,d=(0,0,.4),abre=1.); [cinto(g,zc+dz,.038,cl,.014,o,20,i) for dz,cl,o,i in((.024,'couro',.022,.004),(-.022,'couro2',.026,-.005))]
    for i,a in enumerate((-78,-62,-46,-30,30,46,62,78)): d=A(S(rad(a)),-Co(rad(a)),0); q=g.c.raio(centro(g,zc-.002),d,.044)[0]; x=un(np.cross(Z_,d)); ossinho(g,q-x*.022-Z_*.018*(-1)**i,q+x*.022+Z_*.018*(-1)**i,.012,{'pelvis':1.},'garra')
    pv={'pelvis':1.}; o=noC(g,centro(g,zc),(0,-1,0),.056); q,N=disco(g,o,(0,-1,0),.062,'couro2','gelo',pv,.018,'garra',12); chapa(g,q-N*.002,N,Z_,[(.046*Co(a),.046*S(a)) for a in(TAU*i/8 for i in range(8))],'gelo',.022,pv); presas(g,zc-.040,(-40,40),.130,.020,off=.070)
    for l in 'lr':
        s=lado_s(l); dedos_pe(g,l); enfaixa(g,l,(.24,.36,.48,.60,.72,.92),cl='couro2',larg=.044); pelo_perna(g,l,.06,'pelo',12,.100,.060,1,.030,cai=.35,abre=1.1); pelo_perna(g,l,.80,'pelo',11,.085,.052,1,.022)
        for t,w in((.24,.088),(.44,.074),(.63,.060)): a,b=J['calf_'+l],J['foot_'+l]; d=un(A(.12*s,-1,0)); q=g.c.raio(a+(b-a)*t,d,.040,mx=.2)[0]; chapa(g,q,d,Z_,[(-w,.052),(-w*.45,.022),(0,.002),(w*.45,.022),(w,.052),(w*.80,-.012),(0,-.056),(-w*.80,-.012)],'garra' if t!=.44 else 'garra2',.020,{'calf_'+l:1.},base=.030)
        cano(g,l,'ante',.20,.93,.012,'couro2',None); enfaixa(g,l,(.32,.46,.60,.74,.88),'ante','couro',.030,.018,.010); pelo_perna(g,l,.16,'pelo',12,.080,.044,2,.018,parte=('lowerarm_','hand_'),cai=-.2,abre=1.2); a,b=J['lowerarm_'+l],J['hand_'+l]
        for t,L in((.26,.085),(.46,.080),(.66,.072)): p=g.c.raio(a+(b-a)*t,A(0,.35,1),.020,mx=.2)[0]; espinho(g,p,p+A(-.030*s,.020,L),.023,'garra',{'lowerarm_'+l:1.},6,p+A(.010*s,.006,L*.5),.05)
        punho(g,l,'couro2'); M,W,s=garra_base(g,l,'couro2',None,.058); [ossinho(g,M(-.040,.058,u),M(.030,.058,u),.015,W,'garra') for u in(-.040,-.013,.013,.040)]
        for i,(f,u,r) in enumerate(((-.060,-.026,.024),(-.056,.020,.028),(-.074,.0,.022))): tuboo(g,[M(f-.020,.046,u),M(f,.066,u),M(f+.026,.060,u)],[r*.4,r,r*.5],'gelo',W,5)
        garra3(g,l,P_ACO,'gelo','gelo2',.0255,(-.040,0,.040),.60)
    return g,cores(dente=(250,246,236),couro=(112,72,50),couro2=(78,50,38),pelo=(84,112,160),pelo2=(62,84,130),pelo3=(122,150,192),gelo=(96,214,246),gelo2=(40,150,214),azul1=(24,96,190),azul2=(30,150,190),azul3=(36,56,140),roxop=(72,44,140),pena_o=(222,136,40),panoe=(34,40,76),azulp=(30,62,160),azulp2=(20,40,118),branco=(214,216,226)),dict(METAL),dict(BR,gelo=.35,gelo2=.25)
# ================================================ 8. Luar Selvagem, heroica (arte feral_luarh)
def fenh():
    J,zc,z3,zg=medidas2(); zb=.50; zk=J['calf_l'][2]; mei=lambda z:.060+.040*float(np.clip((z-zc)/(zg-zc),0,1)); g=base([alt(zc),alt(zg),perna(zb)],lambda x,y,z:'' if z<zc-.03 or (abs(x)<.185 and z<zg-.05 and (y>0 or abs(x)>mei(z)+.05)) else 'pele'); c=rosto(g); cabelo(c,'coque'); coque(c,'prata',.9); chapa_lua(g,c.m((0,.014,.262)),(0,-1,.5),Z_,.030*c.k,'prata',{'head':.7,'cab1':.3},.010,90); riscas_peito(g,z3+.02,1,.62)
    # colete aberto de escamas
    dentro=lambda C:(C[:,1]<0)&(np.abs(C[:,0])<.060+.040*np.clip((C[:,2]-zc)/(zg-zc),0,1)); peitoral(g,zc,zg+.010,'roxo2',.014,.225,fora=dentro)
    for s in(-1,1):
        B=[(s*mei(z),z) for z in np.linspace(zc,zg-.01,7)]; frente(g,B,'prata',.020,.018,.010,2); frente(g,[(s*(mei(z3)+.05),z3+.10),(s*.150,z3+.03),(s*.140,z3-.04)],'prata',.012,.018,.006,3)
        for i in range(5):
            for j in range(3): x=s*(mei(zc)+.028+.034*j); z=zc+.040+.046*i+.023*(j%2); q=noC(g,A(x*.5,.01,z),(x*.5,-.11 if abs(x)<.14 else -.05,0),.018); n=un(A(x*6,-1,0)); escama(g,q,n,-Z_,.062,.040,.014,('prata3','escr')[(i+j)%2])
        # gola alta
        P=[A(s*.046,-.080,zg+.018),A(s*.095,-.050,zg+.050),A(s*.112,.020,zg+.075),A(s*.070,.090,zg+.085),A(0,.108,zg+.088)]; R=[P,[p*A(1.06,1.06,1)-Z_*.070 for p in P]]; V,F=grade(R); g.poe(V,F,'roxo',{'spine_03':.8,'neck_01':.2}); g.poe(V-A(0,0,0)+(V-A(0,.01,0)*1)*A(.02,.02,0),[f[::-1] for f in F],'roxo2',{'spine_03':.8,'neck_01':.2}); friso(g,P,A(0,.01,zg-.05),'prata',.016,{'spine_03':.8,'neck_01':.2})
    # ombreiras: cabeca de pantera em aco roxo, olhos e boca verdes, penas embaixo
    for l in 'lr':
        s=lado_s(l); o=J['upperarm_'+l]; W={'clavicle_'+l:.52,'upperarm_'+l:.48}
        for k_,(x,L,n) in enumerate(((.150,.19,8),(.105,.19,8),(.060,.17,7))): Y=np.linspace(-.130,.135,n); penas_(g,[o+A(s*(x-.10*abs(y)),y,.030-.55*abs(x-.04)) for y in Y],[A(s*.9,y*3,.4) for y in Y],[A(s*.50,y*1.3,-.95) for y in Y],L,.036,('roxo3','roxo2','roxo'),W,k_+3)
        ombro_placa(g,l,(.172,.168,.134),'roxo','prata',28,(.010,0,-.006),(-112,112),(6,84),.024); q=fera(g,o+A(s*.040,-.040,.095),(s*.62,-.78,-.16),(s*.10,.0,1),.112,W,'roxo','roxo2','verdeb',tipo='pantera',mand=1,dente='prata',nariz='prata',goela='verdeb',abre=.42)
        for a in(-1,1): espinho(g,q(a*.46,1.0,.10),q(a*.62,1.55,-.95),.026,'prata',W,5,q(a*.66,1.45,-.15),.05); tuboo(g,[q(a*.30,.62,.66),q(a*.74,.74,.36),q(a*1.06,.30,-.05),q(a*.92,-.28,.20)],[.011,.015,.015,.010],'prata',W,5)
        espinho(g,q(0,.98,.30),q(0,1.75,-.55),.034,'prata',W,5,q(0,1.70,.10),.04); tuboo(g,[q(0,.34,.98),q(0,.70,.56),q(0,1.0,.20)],[.010,.018,.020],'prata',W,5)
    # cinto, folhas roxas, penas de prata
    calca_f(g,zb,'calca',.014,.024)
    for s in(-1,1):
        for a,la,cp,cl,of,bi in((s*150,32,.34,'roxo3',.012,.12),(s*104,30,.36,'roxo2',.016,.13),(s*60,28,.34,'roxo3',.016,.12)): painel(g,zc-.02,a,la,cp,cl,None,bi,.075,of)
        Ta=[s*a for a in(38,54,70,86,102,118)]; penas_(g,[g.c.raio(centro(g,zc-.09),A(S(rad(a)),-Co(rad(a)),0),.046)[0] for a in Ta],[A(S(rad(a)),-Co(rad(a)),.1) for a in Ta],[A(S(rad(a))*.28,-Co(rad(a))*.28,-1) for a in Ta],(.16,.20,.23,.24,.22,.19),.036,('prata3','prata2'),[{'pelvis':.25,'thigh_'+('l' if s>0 else 'r'):.75}]*6,4)
        for a,la,cp in((s*126,32,.22),(s*78,30,.24),(s*40,22,.20)): painel(g,zc-.02,a,la,cp,'roxo','prata',.11,.085,.040,.015)
    tabardo(g,zc-.02,.16,.13,.60,'roxo3',None,off=.036,abre=.06,ponta=.10); tabardo(g,zc-.02,.20,.20,.56,'ameixa','prata',.016,tras=1,off=.036,abre=.06,ponta=.10,ossos=('tbt1','tbt2')); R,W=tabardo(g,zc-.02,.120,.135,.42,'ameixa','prata',.017,off=.060,abre=.07,ponta=.085); P=Pano(R,W); P.linha(g,.42,.5,losango(.022,.050),'rosa',.009,1); [P.linha(g,.72,.5,[(0,-.050),(e*.026,-.010),(e*.014,.014),(e*.034,.050)],'rosa',.010) for e in(-1,1)]
    cinto(g,zc-.002,.070,'roxo',.014,.024); [cinto(g,zc+e,.014,'prata',.018,.026) for e in(-.038,.034)]; pv={'pelvis':1.}; o=noC(g,centro(g,zc-.002),(0,-1,0),.050); chapa(g,o,(0,-1,0),Z_,[(-.092,.030),(-.050,.056),(.050,.056),(.092,.030),(.070,-.036),(0,-.076),(-.070,-.036)],'roxo2',.010,pv,base=.02); aro_(g,o,(0,-1,0),Z_,[(-.092,.030),(-.050,.056),(.050,.056),(.092,.030),(.070,-.036),(0,-.076),(-.070,-.036)],'prata',.016,.012,pv); chapa_lua(g,o+A(0,-.014,.004),(0,-1,0),Z_,.044,'lua',pv,.018,-135)
    bota_f(g,zb-.03,'roxo2',bico='roxo',sola='prata2')
    for l in 'lr':
        s=lado_s(l); f=greva(g,l,'roxo','prata',.14,.90,.020,lb=.020,abre=.014); q,d,W=greva_placa(g,l,[(-.078,.170),(-.036,.120),(0,.150),(.036,.120),(.078,.170),(.056,.020),(.030,-.090),(0,-.130),(-.030,-.090),(-.056,.020)],'roxo2','prata',.34,.022,.030); chapa(g,q+Z_*.030,d,Z_,losango(.036,.066),'prata',.008,W); chapa(g,q+Z_*.030+d*.006,d,Z_,losango(.024,.048),'verdeb',.016,W); [espinho(g,q+A(e*.066,.010,.150),q+A(e*.084,.030,.235),.016,'prata',W,5,None,.05) for e in(-1,1)]
        q,U,N,W=joelho(g,l,.078,.085,'roxo','prata',((-1,.2),(-.5,.5),(0,1),(.5,.5),(1,.2),(.7,-.7),(0,-.5),(-.7,-.7)),.024,.085); tira_pe(g,l,'prata',-.040,.018); tira_pe(g,l,'prata',-.085,.018); b=J['ball_'+l]; espinho(g,A(b[0],b[1]-.030,.070),A(b[0],b[1]-.135,.020),.022,'prata',{'ball_'+l:1.},5,None,.3)
        cano(g,l,'ante',.20,.94,.016,'roxo','prata',.020,abre=.012); a,b=J['lowerarm_'+l],J['hand_'+l]; [volta(g,a+(b-a)*t,b-a,.014,'prata',.008,.020,10,{'lowerarm_'+l:1.},inc=e) for t,e in((.50,.026),(.74,-.020))]; q,U,N,W=placa_braco(g,l,.44,.034,.062,'verdeb','prata',LOSANGO,.024,.018)
        for t,L in((.22,.110),(.50,.080)): p=g.c.raio(a+(b-a)*t,A(0,.55,1),.018,mx=.2)[0]; espinho(g,p,p+A(-s*.070,.030,L),.022,'prata',W,5,p+A(-s*.008,.012,L*.6),.04)
        punho(g,l,'roxo2'); M,W,s=garra_base(g,l,'roxo2','prata',.060); 
        for u in(-.040,0,.040): chapa(g,M(-.012,.066,u),M(0,1,0),M(1,0,0),losango(.022,.042),'prata',.006,W); chapa(g,M(-.012,.070,u),M(0,1,0),M(1,0,0),losango(.015,.032),'gemar',.016,W)
        garra3(g,l,P_ACO,'aco','prata2',.0270,(-.040,0,.040),.60,inl='verdeb',anel='prata')
    return g,cores(dente=(250,246,236),roxo=(80,48,118),roxo2=(60,36,92),roxo3=(50,28,80),escr=(92,80,122),ameixa=(104,38,92),rosa=(168,70,140),prata=(192,188,204),prata2=(132,128,148),prata3=(150,148,172),lua=(228,228,240),calca=(34,34,70),aco=(206,206,222),verdeb=(40,232,160),gemar=(128,60,190)),dict(METAL,prata=.7,prata2=.6,prata3=.45,roxo=.35,roxo2=.25,aco=.75,lua=.5),dict(BR,verdeb=.8)

SKINS={k:v for k,v in list(globals().items()) if k in('fen0','fen','fenw','fenu','fene','fenp','fenx','fenh') and callable(v)}
