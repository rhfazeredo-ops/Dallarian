"""Forma suprema do Fenric: lobisomem lunar. Corpo proprio modelado JA curvado (bracos abertos em A, pernas de lobo), cabeca do canino6 refeita com mandibula solta.
 python3 lobis_fen.py [flb0 flbw flbu flbe flbp flbx flbh]   ;   anim_lobis.py gera modelos/f_lobis.p3"""
import sys; sys.path.insert(0,'/home/claude/her6'); import fera; from corpo import *
import bicho6 as Q6; from bicho6 import *
from quad6 import PecasQ
import quad6
Z_=A(0,0,1); X_=A(1,0,0); Y_=A(0,1,0)
# ------------------------------------------------ esqueleto (metros)
J={'pelvis':(0,.12,1.18),'spine_01':(0,.10,1.32),'spine_02':(0,.04,1.52),'spine_03':(0,-.05,1.74),'neck_01':(0,-.22,1.99),'head':(0,-.40,2.11)}
PAI=dict(pelvis=None,spine_01='pelvis',spine_02='spine_01',spine_03='spine_02',neck_01='spine_03',head='neck_01',mandi='head')
for l,s in(('l',1),('r',-1)):
    J|={'clav_'+l:(.10*s,-.08,1.88),'upperarm_'+l:(.43*s,-.10,1.90),'lowerarm_'+l:(.79*s,-.06,1.55),'hand_'+l:(.86*s,-.32,1.16),'thigh_'+l:(.18*s,.10,1.14),'calf_'+l:(.275*s,-.16,.74),'foot_'+l:(.275*s,.24,.40),'ball_'+l:(.275*s,.03,.075)}
    PAI|={'clav_'+l:'spine_03','upperarm_'+l:'clav_'+l,'lowerarm_'+l:'upperarm_'+l,'hand_'+l:'lowerarm_'+l,'thigh_'+l:'pelvis','calf_'+l:'thigh_'+l,'foot_'+l:'calf_'+l,'ball_'+l:'foot_'+l}
J={k:A(*v) for k,v in J.items()}
K=Cab((-.48,2.14),9.,2.06); G.K=K; quad6.G.K=K; h3,FW,UP=K.h3,K.FW,K.UP
J['mandi']=h3(0,.020,-.050)
for l,s in(('l',1),('r',-1)): J['ore_'+l]=h3(.062*s,-.035,.075); PAI['ore_'+l]='head'
# mao: D dedos, N costas da mao, U lado do polegar
MAO={}
for l,s in(('l',1),('r',-1)):
    D=un(un(J['hand_'+l]-J['lowerarm_'+l])+A(0,.10,-.35)); N=A(.72*s,-.55,.25); N=un(N-D*(N@D)); U=np.cross(D,N); U=U*np.sign(U@A(-.5*s,-1,0)); MAO[l]=(D,N,U)
    for i,(u,d) in enumerate(((.060,.130),(.021,.145),(-.021,.140),(-.060,.125))): J[f'ded{i}_{l}']=J['hand_'+l]+D*d+U*u+N*.006; PAI[f'ded{i}_{l}']='hand_'+l
    J['pol_'+l]=J['hand_'+l]+D*.045+U*.062-N*.012; PAI['pol_'+l]='hand_'+l
CAU=[A(0,.25,1.20),A(0,.47,1.10),A(0,.68,.94),A(0,.88,.82),A(0,1.10,.80)]
for i in range(4): J[f'cauda{i+1}']=CAU[i]; PAI[f'cauda{i+1}']='pelvis' if i==0 else f'cauda{i}'
J|={'juba_t':A(0,-.10,2.20),'juba_b':A(0,.16,1.90),'juba_l':A(.20,-.16,2.08),'juba_r':A(-.20,-.16,2.08),'peito':A(0,-.38,1.86),'tab1':A(0,-.06,1.24),'tab2':A(0,-.08,1.00),'tbt1':A(0,.28,1.22),'tbt2':A(0,.31,.98)}
PAI|=dict(juba_t='neck_01',juba_b='spine_03',juba_l='spine_03',juba_r='spine_03',peito='spine_03',tab1='pelvis',tab2='tab1',tbt1='pelvis',tbt2='tbt1')
REN={'cabeca':'head','orelhaE':'ore_l','orelhaD':'ore_r'}
# ------------------------------------------------ volumes
CAB=[
 K.loft([(-.130,-.004,.055,.060,.074),(-.066,.004,.086,.080,.100),(0,.006,.086,.076,.102),(.050,.000,.074,.066,.090),(.088,-.008,.058,.050,.076),(.138,-.016,.050,.040,.063),(.198,-.022,.045,.034,.055),(.246,-.026,.032,.028,.042)],k=.02,pot=2.9,cap=.5),
 K.loft([(.060,.046,.014,.02,.032),(.125,.026,.016,.02,.031),(.198,.018,.015,.02,.028),(.245,.008,.010,.014,.024)],k=.014,pot=3,cap=.4),
 K.elip(.050,.068,.042,(.050,.032,.014),giro=-26,k=.018),K.elip(.088,.022,-.018,(.030,.062,.034),giro=-10,k=.018),K.elip(.076,-.040,-.050,(.040,.056,.044),k=.02),
 K.elip(.066,.096,.014,(.022,.024,.013),tira=1,k=.022),K.elip(.060,.165,-.034,(.014,.066,.008),tira=1,k=.016)]
TRO=Loft([(-.24,2.03,.16,.16,.19),(-.13,1.95,.23,.24,.34),(-.06,1.80,.265,.27,.40),(.00,1.62,.215,.225,.345),(.05,1.46,.160,.17,.255),(.09,1.32,.140,.145,.205),(.11,1.21,.150,.165,.225),(.12,1.10,.13,.17,.22),(.12,1.00,.08,.11,.15)],['spine_03',(2.9,1.1,'spine_02'),(4.3,1.,'spine_01'),(5.5,1.1,'pelvis')],k=.05,pot=2.4,cap=.5)
PES=Loft([(-.04,1.94,.17,.17,.17),(-.18,2.02,.185,.17,.172),(-.30,2.08,.170,.16,.160),(-.42,2.12,.14,.14,.140)],['spine_03',(.9,1.,'neck_01'),(2.3,.8,'head')],k=.05,pot=2.2,cap=.5)
sh,el,ha=J['upperarm_l'],J['lowerarm_l'],J['hand_l']; lp=lambda a,b,t,d=(0,0,0):a+(b-a)*t+A(*d); ou=un(A(.66,0,.72))
VOL=[TRO,PES,*CAB,
 Elip((.155,-.285,1.845),(.170,.085,.125),{'spine_03':1},k=.035,yaw=-16,giro=12),                                  # peito
 Elip((.16,.17,1.72),(.14,.10,.20),{'spine_03':.75,'spine_02':.25},k=.05),Elip((.27,.05,1.60),(.11,.14,.19),{'spine_03':.6,'spine_02':.4},k=.05),   # dorsais
 Elip((.20,-.01,2.00),(.19,.13,.11),{'spine_03':.6,'clav_#':.4},k=.05),                                               # trapezio
 *[Elip((.062,y,z),(w,.040,.050),{'spine_02':.5,'spine_01':.5},k=.016) for y,z,w in((-.165,1.60,.058),(-.105,1.49,.054),(-.055,1.385,.050))],
 Elip((.165,-.035,1.46),(.055,.09,.12),{'spine_02':.5,'spine_01':.5},k=.03),
 Elip((0,-.385,1.84),(.014,.05,.11),None,k=.03,tira=1),Elip((0,-.13,1.49),(.010,.05,.20),None,k=.02,tira=1),
 Mem([lp(sh,el,-.28),lp(sh,el,0),lp(sh,el,.35),lp(sh,el,.75),el],[(.12,.13),(.135,.135),(.115,.118),(.092,.096),(.088,.090)],ou,['clav_#',(.8,.9,'upperarm_#'),(4.,.8,'lowerarm_#')],k=.045),
 Elip(lp(sh,el,.06,(.02,0,.01)),(.175,.165,.155),{'upperarm_#':.72,'clav_#':.28},k=.03),
 Elip(lp(sh,el,.52,(-.03,-.060,-.02)),(.12,.07,.12),{'upperarm_#':1},k=.022),Elip(lp(sh,el,.55,(.03,.065,.02)),(.12,.065,.13),{'upperarm_#':1},k=.022),
 Mem([el,lp(el,ha,.28),lp(el,ha,.62),ha,lp(el,ha,1.10)],[(.092,.092),(.118,.122),(.095,.098),(.066,.072),(.060,.066)],ou,['lowerarm_#',(3.,.7,'hand_#')],k=.03),
 Elip(lp(el,ha,.26,(.035,-.02,.02)),(.07,.10,.13),{'lowerarm_#':1},k=.025),
 Elip((.12,.215,1.13),(.13,.12,.14),{'pelvis':.55,'thigh_#':.45},k=.035),
 Loft([(.10,1.20,.16,.18,.12,.16),(.03,1.06,.20,.235,.162,.205),(-.05,.92,.18,.205,.152,.24),(-.12,.80,.130,.145,.118,.262),(-.145,.735,.112,.125,.108,.275),(-.05,.64,.095,.145,.106,.275),(.06,.55,.082,.118,.092,.275),(.17,.455,.064,.078,.072,.275),(.235,.395,.066,.064,.066,.275),(.17,.28,.064,.060,.068,.275),(.09,.165,.064,.066,.076,.275),(.03,.085,.072,.070,.092,.275)],['pelvis',(.6,1.2,'thigh_#'),(4,1.1,'calf_#'),(8,.8,'foot_#'),(10.4,.9,'ball_#')],k=.04,pot=2.3,cap=.45),
 Elip((.245,-.10,.95),(.09,.085,.17),{'thigh_#':1},giro=-28,k=.025),Elip((.255,.13,.96),(.085,.095,.19),{'thigh_#':1},giro=-20,k=.03),
 Elip((.275,.03,.66),(.072,.07,.13),{'calf_#':1},giro=-45,k=.025),Elip((.275,.29,.43),(.030,.032,.05),{'foot_#':1},k=.02),
 Elip((.275,-.050,.060),(.112,.140,.062),{'ball_#':1},k=.02)]
ICAB=range(2,2+len(CAB))
def area(P): a,b,x=K.abx(P); return np.clip(.95*((a>-.10)&(x<.15)&(b>-.13))+.25*(P[:,2]<.12)+.35*(np.abs(P[:,1]+.20)<.25)*(np.abs(P[:,2]-1.7)<.35)*(np.abs(P[:,0])<.35),0,1)
class Lobo(PecasQ):
    def __init__(s):
        zera_(); super().__init__(CorpoH(VOL)); s.mec=[]; s.panos=[]; s.J=J; V,F=s.c.malha(.0115,4650,area,sig=.34,it=12,cache='/home/claude/her6/cache_lobis'); s.bV,s.bF=V,F; s.poe(V,F,'pelo'); s.bvh=BVHTree.FromPolygons([tuple(v) for v in V],[tuple(int(i) for i in f) for f in F]); s.nf=len(F)
    def acaba(s,cam):
        s.fecha(); s.recorta(s.nf,cam,.060); s.sombra(n=26,r=.34,piso=.60); s.ossos=[REN.get(b,b) for b in s.ossos]; s.F=[tuple(int(i) for i in f) for f in s.F]
        for b in s.ossos: assert b in J,b
        _,i,v=np.unique(np.round(np.c_[s.V*8000,s.M*255]).astype(int),axis=0,return_index=True,return_inverse=True); v=v.ravel(); s.V=s.V[i]; s.M=s.M[i]; F=[tuple(int(v[j]) for j in f) for f in s.F]; k=[j for j,f in enumerate(F) if len(set(f))==len(f)]; s.F=[F[j] for j in k]; s.C=[s.C[j] for j in k]; s.T=s.T[k]   # solda os pontos repetidos do recorte
# ------------------------------------------------ manchas
cy=lambda z:np.interp(z,[1.0,1.21,1.32,1.46,1.62,1.80,1.95,2.03],[.12,.11,.09,.05,0,-.06,-.13,-.24])
def noraio(p,o,d,mx=.4): return p.c.raio(A(*o),A(*d),0,mx=mx)[0]
def risco_(p,pts,w,pf=((0,.15),(.3,1),(.65,1),(1,.05))): P=np.array(pts); P=curva(P,4)[0]; P=np.array([gruda(p,q) for q in P]); return P,w*np.interp(np.linspace(0,1,len(P)),*zip(*pf))
def marcas(p,modo):
    """tinta de lua acesa: crescente no ombro, tres garradas no braco, na coxa e no peito, lua na testa"""
    R=[]
    def arco(o,nn,up,r,w,a0,a1):
        nn=un(nn); up=un(A(*up)-nn*(A(*up)@nn)); x=np.cross(up,nn); T=np.radians(np.linspace(a0,a1,11)); P=[noraio(p,o,nn*.9+ (x*Co(t)+up*S(t))*r*5.,.45) for t in T]; return np.array(P),w*np.interp(np.linspace(0,1,11),(0,.5,1),(.10,1,.10))
    for s in(-1,1):
        E=lambda q:A(*q)*A(s,1,1); 
        R.append(arco(E(lp(sh,el,.36)),E((.66,-.66,.30)),(0,0,1),.100,.030,115,345))
        ax_=un(el-sh); v1=un(A(0,-1,0)-ax_*(A(0,-1,0)@ax_)); v2=un(np.cross(ax_,v1)); v2=v2*np.sign(v2[0])
        for i in range(3):
            t=.72+.13*i; P=[]
            for k_,w_ in enumerate((-50,-15,25,60)): P.append(noraio(p,E(lp(sh,el,t+.20*(k_-1.5)/3)),E(v1*Co(rad(w_))+v2*S(rad(w_)))))
            R.append(risco_(p,P,(.012,.016,.012)[i]))
        for i in range(3): z=1.00-.085*i; R.append(risco_(p,[noraio(p,E((.20,.02-.03*i,z+.03)),E((.7,-1,.25))),noraio(p,E((.20,.02-.03*i,z)),E((1,-.35,0))),noraio(p,E((.20,.02-.03*i,z-.05)),E((1,.35,-.2)))],(.012,.016,.012)[i]))
    a=np.radians(np.linspace(200,340,9)); q=[noface(p,(0,-.02,0),(.036*Co(t),.082+.034*S(t),.12))[0] for t in a]; R.append((np.array(q),.0150*np.interp(np.linspace(0,1,9),(0,.5,1),(.12,1,.12))))
    if modo=='estrela':
        for s in(-1,1):
            for o,d in(((.20,.02,1.06),(1,.1,.3)),((.20,.05,.93),(1,.5,0))): q=noraio(p,A(*o)*A(s,1,1),A(*d)*A(s,1,1)); R+=[(np.array([q-A(0,.03,0),q+A(0,.03,0)]),A(.006,.006)),(np.array([q-A(0,0,.04),q+A(0,0,.04)]),A(.006,.006))]
    return R
def pinta(p,modo):
    """fita fina colada na malha: borda nitida com poucos triangulos"""
    for P,w in marcas(p,modo):
        if len(P)<3: P=np.array([P[0],(P[0]+P[1])/2,P[1]]); w=np.full(3,w[0])
        B=[];N=[]
        for q in P: h=p.bvh.find_nearest(Vector(q)); B.append(A(*h[0])); N.append(A(*h[1]))
        B=np.array(B); N=np.array([un(N[max(i-1,0)]+N[i]+N[min(i+1,len(N)-1)]) for i in range(len(N))]); d=np.gradient(B,axis=0); L=np.cross(N,d); L/=np.linalg.norm(L,axis=1,keepdims=True); V=[]
        for q,n,l,k in zip(B,N,L,w):
            for e in(-1,0,1): h=p.bvh.ray_cast(Vector(q+l*k*e+n*.05),Vector(-n),.12); V.append((A(*h[0]) if h[0] is not None else q+l*k*e)+n*(.014 if q[1]<-.5 and q[2]>1.9 and abs(q[0])<.12 else .006))
        V=np.array(V); m=len(B); F=[(3*i+j,3*i+j+1,3*i+4+j,3*i+3+j) for i in range(m-1) for j in(0,1)]; f=F[0]; F=F if np.cross(V[f[1]]-V[f[0]],V[f[2]]-V[f[0]])@N[0]>0 else [x[::-1] for x in F]; p.poe(V,F,'marca',None)
def camadas(p,modo):
    ax=lambda P:np.abs(P[:,0]); y_=lambda P:P[:,1]; z_=lambda P:P[:,2]; cb=K.abx
    br=lambda P:(P-sh*A(1,1,1)) ; bm=p.c; tron=lambda P:np.clip(1-np.maximum(0,ax(P)-.33)/.06,0,1)
    def eb(P):   # quanto andou no antebraco (0 cotovelo, 1 punho); -1 fora
        Q=P*A(0,1,1)+ax(P)[:,None]*A(1,0,0); d=ha-el; t=(Q-el)@d/(d@d); r=np.linalg.norm(Q-el-np.clip(t,0,1.3)[:,None]*d,axis=1); return np.where(r<.20,t,-1),Q
    def dorso(P):
        v=y_(P)-cy(z_(P))-.02-.05*serra(ax(P)*9+z_(P)*2.3)-.25*np.maximum(0,ax(P)-.20); v=np.where((z_(P)>1.0)&(ax(P)<.46),v,-1); return np.where(cb(P)[0]>-.09,-1,v)
    def luva(P): t,Q=eb(P); a=np.arctan2(Q[:,1]-el[1],Q[:,0]-el[0]); return np.where(t>0,(t-.50-.16*serra(a/TAU*9+Q[:,2]*1.0))*.45,-1)
    def meia(P): return np.where((z_(P)<.60),.34+.09*serra(np.arctan2(ax(P)-.275,y_(P)-.15)/TAU*7)-z_(P)+.35*(y_(P)-.1)*(z_(P)>.3),-1)
    def ventre(P):
        z=z_(P); w=np.interp(z,[1.05,1.25,1.45,1.62,1.80,1.95,2.05],[.08,.10,.115,.13,.19,.20,.12])+.035*serra(z*11); v=np.minimum(w-ax(P),(cy(z)-.05-y_(P))); v=np.where((z>1.02)&(z<2.1),v,-1); return np.where(cb(P)[0]>-.02,-1,v)
    def interna(P): return np.where((z_(P)<1.08)&(z_(P)>.55),.215-.05*(1.0-z_(P))+.018*serra(z_(P)*12)-ax(P)-.2*np.abs(y_(P)),-1)
    def rosto(P):
        a,b,x=cb(P); lab=np.minimum(np.where(a>.05,-.020-b+.012*serra(a*16),-1),1); m=np.sqrt(((x-.096)/1)**2+((a+.005)/1.15)**2+((b+.062)/.95)**2); m=.062+.018*serra(b*24)-m; o=.016-np.sqrt(((x-.050)/1.6)**2+((a-.050)/1.3)**2+((b-.076)/.8)**2); return np.where(a<-.10,-1,np.max([lab,m,o],0))
    def capuz(P):
        a,b,x=cb(P); q=np.interp(a,[-.14,-.04,.03,.09,.16,.215,.24],[.10,.085,.046,.022,.016,.008,-.01])+.008*serra(a*18); return np.where((b>-.012)&(a>-.15)&(a<.25),q-x,-1)
    def goela(P): a,b,x=cb(P); return np.where((a>.045)&(a<.245)&(b<-.02),np.minimum(-.0505+.012*sm((a-.15)/.1)-b-(a<.1)*.006,np.interp(a,[.04,.1,.18,.245],[.052,.062,.052,.034])-x),-1)
    sola=lambda P:.010-z_(P)
    return [('pelo2',lambda P:dorso(P),None),('pelo3',luva,None),('pelo3',meia,None),('claro',lambda P:np.max([ventre(P),interna(P),rosto(P)],0),None),('pelo3',capuz,None),('goela',goela,None),('pelo3',sola,None)]
# ------------------------------------------------ pelo
def wm(base,mole,i=.15,f=1.,n=4,gr=4):
    """peso da raiz (base) passando ao osso mole na ponta"""
    a=np.repeat(f*sm((np.linspace(0,1,n)-i)/(1-i)),gr); return {**{k:v*(1-a) for k,v in base.items()},mole:a}
PFM=(.80,1.06,1.06,.74,.06)
def pelagem(p):
    g=np.random.default_rng(11); R=[]; r_=lambda k:k*(g.random()-.5)
    def add(o,d,l,w,cl,sobe=.03,cola=.8,W=None,e=.022,mole=None,**k):
        W=W or pesa(p,o)
        if mole: W=wm(W,mole)
        R.append(dict(o=o,d=d,l=l,w=w,cl=cl,sobe=sobe,cola=cola,W=W,e=e,pf=PFM,**k))
    # juba do pescoco: aneis da base para a nuca
    for c,(t,am,m,l,w,so) in enumerate(((.55,96,10,.42,.098,.10),(1.25,142,13,.42,.094,.14),(1.95,150,13,.40,.090,.17),(2.50,150,13,.34,.084,.19))):
        for i in range(m):
            a=-am+2*am*i/(m-1)+r_(7); s=1 if a>=0 else -1; aa=abs(a); q,n,D=anelp(p,PES,t,aa,s)
            if np.linalg.norm(q-A(0,*[np.interp(t,PES.T,PES.S[:,j]) for j in(0,1)]))<.05: continue
            bx=sm((aa-80)/50); d=-D*(1-.55*bx)+A(s*.25*sm((aa-20)/50)*(1-bx),.12,-1)*(.30*sm(aa/60)+1.0*bx)
            cl=('claro','claro2','claro')[(i+c)%3] if aa>116 else ('pelo3','crina','pelo3','crina2')[(i*3+c)%4] if aa<50 else ('crina','pelo2','crina2')[(i+c)%3]
            m_='juba_t' if aa<40 else 'peito' if aa>116 else ('juba_l' if s>0 else 'juba_r'); add(q,d,l*(1+r_(.24))*(1-.18*bx),w*(1+r_(.2)),cl,so*(1+.5*bx),1-.45*bx,mole=m_)
    # dorso: fileiras do alto das costas ate a cintura, larga no ombro
    for c,(z,n_,am,l,w,so) in enumerate(((1.34,5,48,.22,.066,.030),(1.44,6,54,.25,.072,.036),(1.56,7,60,.30,.080,.045),(1.69,8,66,.34,.088,.055),(1.83,8,66,.38,.092,.070),(1.96,7,58,.40,.094,.085))):
        for i in range(n_):
            a=-am+2*am*i/(n_-1)+r_(6); d=A(S(rad(a)),Co(rad(a)),.12); q=noraio(p,(0,cy(z),z),d,.5); add(q,A(d[0]*.45,.30,-1),l*(1+r_(.26)),w*(1+r_(.18)),('pelo3','crina','crina2') [(i+c)%3] if abs(a)<34 else ('crina','pelo2')[(i+c)%2],so,.72,mole='juba_b' if c>2 else None)
    for s,L in((1,'l'),(-1,'r')):
        E=lambda q:A(*q)*A(s,1,1)
        # ombreira natural de pelo: duas fileiras sobre o deltoide
        for c,(t,hs,l,w) in enumerate(((-.02,(-78,-48,-16,16,48,80),.25,.080),(-.24,(-70,-36,0,36,72),.29,.088))):
            for i,h in enumerate(hs): c0=lp(sh,el,t); d=A(.42,-S(rad(-h))*-1*.95*-1,.75+.15*Co(rad(h))); d=A(.45,S(rad(h)),.35+.75*Co(rad(h))); q=noraio(p,E(c0),E(d),.4); add(q,E((.95,.42*S(rad(h)),-.62)),l*(1+r_(.24)),w*(1+r_(.15)),('crina','pelo2','crina2')[(i+c)%3],.045,.72,mole=None,e=.024)
        # franja do cotovelo e de fora do antebraco (aponta para tras e para cima do cotovelo)
        for i,(t,dx,l) in enumerate(((.02,0,.20),(.16,.5,.20),(.16,-.5,.18),(.34,.35,.19),(.34,-.35,.17),(.52,0,.17))): q=noraio(p,E(lp(el,ha,t)),E((.35+dx*.6,1,.15)),.3); add(q,E((.25+.3*dx,.75,-.25+.5*(t<.1))),l,.058,('pelo3','pelo2','crina')[i%3],.060,.45)
        # triceps
        for i,(t,l) in enumerate(((.45,.17),(.68,.17),(.88,.16))): q=noraio(p,E(lp(sh,el,t)),E((.2,1,.0)),.3); add(q,E((.55,.45,-.8)),l,.056,('pelo2','crina')[i%2],.030,.7)
        # coxa: recorte do pelo atras e do lado; jarrete
        for i,(y,z,dx,dy,l,w) in enumerate(((.10,1.08,1,.55,.22,.072),(.02,1.02,1,0,.21,.070),(.12,.96,.8,1,.22,.072),(.05,.92,1,.5,.20,.068),(.10,.84,.5,1,.20,.064),(.0,.80,.9,.6,.18,.058),(.02,.74,.3,1,.16,.054))): q=noraio(p,E((.22,y-.04,z)),E((dx,dy,0)),.35); add(q,E((.12*dx,.42,-1)),l*(1+r_(.2)),w,('pelo','pelo2','crina')[i%3],.022,.82,e=.020)
        for i,(y,z,l) in enumerate(((.07,.60,.15),(.15,.52,.14),(.22,.45,.13))): q=noraio(p,E((.275,y,z)),E((.15*(i-1),1,.25)),.2); add(q,E((.05,.55,-1)),l,.044,('pelo2','pelo3','pelo3')[i],.030,.55,e=.016)
        # bochecha em leque
        for i,(a,b,l,dw,cl) in enumerate(((-.045,.030,.105,.22,'pelo2'),(-.035,-.012,.135,-.10,'claro'),(-.022,-.048,.145,-.45,'claro2'),(.002,-.076,.130,-.95,'claro'),(-.075,-.030,.14,-.30,'pelo2'))): q,n=noface(p,(0,-.02,-.02),(s*.12,a,b)); R.append(dict(o=q,d=-FW+UP*dw+A(s*.60,0,0),l=l*K.HK,w=.030*K.HK,cl=cl,sobe=.055,cola=.40,W=K1,e=.022,pf=PFM))
    # peito: V de pelo claro
    for c,(z,xs,l) in enumerate(((1.66,(-.06,.06),.20),(1.78,(-.13,0,.13),.23),(1.90,(-.17,-.06,.06,.17),.25))):
        for i,x in enumerate(xs): q=noraio(p,(x*.6,cy(z),z),(x*1.6,-1,.05),.5); add(q,A(-x*.6,-.05,-1),l*(1+r_(.2)),.080,('claro','claro2')[(i+c)%2],.045,.60,mole='peito')
    # crista entre as orelhas
    for i,(a,x,l) in enumerate(((.008,0,.10),(-.010,-.026,.12),(-.005,.026,.12),(-.045,0,.14),(-.060,-.045,.14),(-.060,.045,.14),(-.090,0,.15))): q,n=noface(p,(0,a,0),(x,a-.01,.12)); R.append(dict(o=q,d=-FW+UP*.35+A(x*5,0,0),l=l*K.HK,w=.030*K.HK,cl=('pelo3','crina','crina2')[i%3],sobe=.050,cola=.6,W=K1,e=.020,pf=PFM))
    R=[x for x in R if x is not None]; f0=len(p.F); pelos(p,R,4); limpa_(p,f0,4)
def limpa_(p,f0,n):
    """o lado de baixo da mecha nunca aparece: fora"""
    k=4*(n-1)+2; ix=[i for i in range(f0,len(p.F)) if (i-f0)%k<k-2 and ((i-f0)%k)%4!=3]; p.F=p.F[:f0]+[p.F[i] for i in ix]; p.C=p.C[:f0]+[p.C[i] for i in ix]; p.T=p.T[:f0]+[p.T[i] for i in ix]
def fio(p,P,larg,esp,cl,fora,W,perfil=PFM,tom=1.,n=None):
    """mecha solta por pontos no espaco"""
    P=np.asarray(P,float); n=n or 6; Q=curva(P,6)[0]; Q=Q[np.linspace(0,len(Q)-1,n).round().astype(int)]; d=np.gradient(Q,axis=0); N=np.tile(A(*fora),(n,1)); L=np.cross(d,N); Kk,F=mecha(larg,esp,n,perfil); V=veste(Kk,Q,L,N); v=sum(np.dot(V[f[0]],np.cross(V[f[i]],V[f[i+1]])) for f in F for i in range(1,len(f)-1)); F=F if v>0 else [f[::-1] for f in F]; p.poe(V,F,cl,W(np.repeat(np.linspace(0,1,n),4)) if callable(W) else W,[tom*(.92,1.10,1.,.84)[j%4] for j in range(len(F))])
def wcauda(t):
    """t em 0..4 ao longo da cauda -> pesos"""
    t=np.atleast_1d(t); W={}; b=[sm((t-i+.25)/.5) for i in range(1,4)]; W['cauda1']=1-b[0]; W['cauda2']=b[0]*(1-b[1]); W['cauda3']=b[1]*(1-b[2]); W['cauda4']=b[2]; return W
def cauda(p):
    C,T=curva(np.array(CAU),8); pt=lambda t:A(*[np.interp(t,T,C[:,k]) for k in range(3)]); di=lambda t:un(pt(min(t+.1,4))-pt(max(t-.1,0))); ra=lambda t:float(np.interp(t,(0,.5,1.5,2.6,3.4,4),(.055,.065,.085,.090,.070,.03)))
    V,F=tubo([pt(t) for t in np.linspace(-.0,3.9,9)],[ra(t)*.80 for t in np.linspace(0,3.9,9)],7); n=9; W={k:np.repeat(v,7) for k,v in wcauda(np.linspace(0,3.9,9)).items()}; p.poe(V,vira(V,F,C.mean(0)) if 0 else F,'pelo2',W)
    g=np.random.default_rng(4)
    for c,(t,m,l) in enumerate(((.05,5,1.2),(.55,6,1.35),(1.05,7,1.5),(1.6,7,1.6),(2.15,7,1.6),(2.7,7,1.5),(3.2,6,1.3))):
        for i in range(m):
            a=TAU*(i+.5*(c%2))/m+g.random()*.3; D=di(t); x=X_; y=np.cross(D,x); n_=x*Co(a)+y*S(a); up=n_[2]; o=pt(t); r=ra(t); t2=min(t+l,4.); k=l/max(t2-t,.01) if t+l>4 else 1; e=pt(t2)+di(t2)*max(0,t+l-4)*.22
            fu=1+.5*g.random()+.35*(c>1); P=[o+n_*r*.55,o*.62+e*.38+n_*(r*1.10),e*.72+o*.28+n_*(r*1.45*fu*.8),e+n_*r*1.55*fu]; cl=('pelo3','crina','pelo3')[i%3] if up>.35 else ('claro','claro2')[i%2] if up<-.45 else ('pelo2','crina2')[i%2]
            fio(p,P,.072*(1+.3*g.random()),.026,'claro' if t>3.2 and i%2 else cl,n_,lambda u,t=t,t2=t2:wcauda(t+(t2-t)*u))
# ------------------------------------------------ cabeca
def olho2(p,s):
    """olho aceso: lasca grande inclinada, virada tambem para cima (a camera do jogo olha de cima), com contorno escuro e palpebra bravo"""
    k=K.HK; o,_=noface(p,(0,.0,.0),(s*.062,.088,.030)); n=un(A(s*.62,0,0)+FW*.62+UP*.48); u=FW-A(s*.34,0,0)-UP*.34; u=un(u-n*(u@n)); w=np.cross(n,u); w*=np.sign(w@UP); o=o+n*.010; pt=[(-.034,.008),(-.014,.0165),(.012,.012),(.034,-.006),(.012,-.011),(-.016,-.009)]
    M_=lambda q,h:[o+(u*a+w*b)*q*k+n*h for a,b in pt]; V,F=grade([M_(1.42,-.030),M_(1.34,.004),M_(.98,.010)],1); F.append(tuple(range(12,18))); p.poe(V,vira(V,F,o-n*.05),['risco']*12+['olho'],K1)
    V=[o+(u*a+w*b)*k+n*h for a,b,h in((-.046,.010,.004),(-.014,.0185,.018),(.016,.0125,.022),(.044,-.008,.012),(-.044,.026,-.014),(-.012,.034,.004),(.020,.027,.008),(.046,.004,.0))]; p.poe(V,vira(V,[(0,1,5,4),(1,2,6,5),(2,3,7,6)],o-n*.05-w*.03),'pelo3',K1,1.05)
def cabeca(p,olhop=1):
    for s in(-1,1):
        olho2(p,s)
        An=[(-.25,.042,.030,'pelo2','pelo3'),(.10,.050,.032,'pelo2','pelo3'),(.38,.045,.026,'pelo3','pelo3'),(.72,.026,.014,'pelo3','crina2'),(1.,.004,.003,'pelo3','crina2')]
        orelha(p,s,h3(s*.064,-.040,.070),A(s*.42,0,0)+UP*.92-FW*.55,FW*.80+A(s*.55,0,0),.170*K.HK,An,ct='claro')
        for a,l,r in((.214,.064,.0140),(.112,.032,.0105),(.142,.028,.0100),(.170,.028,.0095),(.082,.026,.0090)): q,n=noface(p,(0,.10,-.03),(s*.08,a,-.046)); dente(p,q-n*.006+UP*.010,-UP*l*K.HK*.95+n*.006,r*1.45)
        q=h3(s*.016,.242,-.046); dente(p,q+UP*.01,-UP*.026*K.HK,.011)
    # mandibula: peca propria no osso mandi
    WM={'mandi':1.}; R=[]
    for a,b,w,h in((-.035,-.070,.050,.034),(.030,-.078,.050,.030),(.090,-.080,.050,.025),(.155,-.075,.042,.021),(.205,-.072,.033,.019),(.228,-.071,.018,.012)): R.append([h3(x*w,a,b+y*h) for x,y in((-.72,.75),(.72,.75),(1.,.35),(.80,-.60),(0,-1.1),(-.80,-.60),(-1.,.35))])
    V,F=grade(R,1); k=7; F+=[tuple(range(k)),tuple(5*k+j for j in range(k))]; F=vira(V,F,h3(0,.10,-.076)); p.poe(V,F,['goela' if j%k==0 else 'pelo3' if j%k in(1,6) else 'claro2' for j in range(5*k)]+['claro2','claro2'],WM)
    L=[]
    for a,b,w in((.02,-.050,.030),(.08,-.050,.036),(.145,-.050,.032),(.198,-.046,.020)): L.append([h3(-w,a,b-.004),h3(0,a,b+.004),h3(w,a,b-.004)])
    V,F=grade(L); f=F[0]; nn=np.cross(V[f[1]]-V[f[0]],V[f[2]]-V[f[0]]); p.poe(V,F if nn@UP>0 else [f[::-1] for f in F],'lingua',WM)
    for s in(-1,1):
        q=h3(s*.027,.204,-.066); dente(p,q,UP*.050*K.HK+A(s*.010,0,0),.0165,W=WM)
        for a,x in((.168,.035),(.136,.040),(.102,.045)): dente(p,h3(s*x,a,-.066),UP*.024*K.HK,.0125,W=WM)
        q=h3(s*.010,.220,-.066); dente(p,q,UP*.020*K.HK,.010,W=WM)
    for i,x in enumerate((-.018,.018,0)): P=[h3(x,.10-.03*(i==2),-.096),h3(x*1.2,.055,-.120),h3(x*1.4,.005,-.150-.02*(i==2))]; fio(p,P,.022*K.HK,.018,('claro','claro','claro2')[i],-UP,WM,(.8,1.,.9,.5,.06),n=5)
    a0=.258; w=.040; V=[h3(*q) for q in((-w*.72,a0-.036,.006),(w*.72,a0-.036,.006),(-w,a0+.004,-.002),(w,a0+.004,-.002),(-w*.62,a0+.012,-.026),(w*.62,a0+.012,-.026),(-w*1.05,a0-.030,-.022),(w*1.05,a0-.030,-.022),(0,a0+.000,-.044))]; F=[(0,2,3,1),(2,4,5,3),(0,6,2),(6,4,2),(1,3,7),(3,5,7),(4,8,5),(6,8,4),(7,5,8)]; p.poe(V,vira(V,F,h3(0,a0-.02,-.014)),'nariz',K1,[1.35,1.1]+[.9]*7)
# ------------------------------------------------ maos e pes
def lamina_(p,Q,r,cl,esc_,W,N):
    """garra de lamina: secao em losango, dorso grosso e fio claro por dentro"""
    Q=curva(np.array(Q,float),3)[0]; n=len(Q); d=np.gradient(Q,axis=0); d/=np.linalg.norm(d,axis=1,keepdims=True); t=np.linspace(0,1,n); k=r*np.interp(t,(0,.25,.7,1),(.85,1.08,.70,.04)); R=[]
    for q,dd,w in zip(Q,d,k): u=un(A(*N)-dd*(A(*N)@dd)); l=np.cross(dd,u); R.append([q+u*w,q+l*w*.55-u*w*.05,q-u*w*1.15,q-l*w*.55-u*w*.05])
    V,F=grade(R,1); F+=[(0,1,2,3)]; v=sum(np.dot(V[f[0]]-Q[0],np.cross(V[f[i]]-Q[0],V[f[i+1]]-Q[0])) for f in F for i in range(1,len(f)-1)); F=F if v>0 else [f[::-1] for f in F]; p.poe(V,F,[esc_ if j%4 in(0,3) else cl for j in range(4*(n-1))]+[esc_],W,[(1.,.95,1.10,1.02)[j%4] for j in range(len(F))])
def maos(p,comp=1.,esc_='garra2'):
    for l,s in(('l',1),('r',-1)):
        D,N,U=MAO[l]; o=J['hand_'+l]; W={'hand_'+l:1.}; M=lambda d,n,u:o+D*d+N*n+U*u; R=[]
        for d,w,h,z in((-.035,.066,.056,0),(.03,.078,.052,.002),(.09,.090,.046,.004),(.145,.084,.036,.006)): R.append([M(d,z+h*b,w*a) for a,b in((-1,-.35),(-.72,-1),(.72,-1),(1,-.35),(.95,.45),(.62,1),(-.62,1),(-.95,.45))])
        V,F=grade(R,1); F+=[tuple(range(8)),tuple(24+j for j in range(8))]; p.poe(V,vira(V,F,M(.05,0,0)),'pelo3',W,[1.05 if i%2 else .94 for i in range(len(F))]); caixaq=[M(.10,-.046,0)+D*a*.040+U*b*.055-N*(.012 if a*a+b*b<.1 else 0) for a,b in((-1,-.5),(-.6,1),(.6,1),(1,0),(.6,-1),(-.6,-1),(0,0))]; V=np.array(caixaq); p.poe(V,vira(V,[(i,(i+1)%6,6) for i in range(6)],M(.10,0,0)),'almo',W)
        for i in range(4):
            b=J[f'ded{i}_{l}']; w={f'ded{i}_{l}':1.}; ab=(.16,.05,-.05,-.17)[i]; d=un(D+U*ab); c=(.95,1.06,1.03,.90)[i]; r=.030*(.94 if i in(0,3) else 1); P=[b-d*.030,b+d*.045*c+N*.006,b+d*.100*c-N*.008,b+d*.140*c-N*.032]; V,F=tubo(P,[r*1.05,r*1.16,r*1.05,r*.80],6); p.poe(V,vira(V,F,(P[1]+P[2])/2),'pelo3' if i%2 else 'pelo2',w,[1.05 if k%2 else .94 for k in range(len(F))])
            a=P[3]; lamina_(p,[a-d*.020+N*.014,a+d*.060*comp+N*.016,a+d*.140*comp-N*.010,a+d*.205*comp-N*.070],.0235,'garra',esc_,w,N)
        b=J['pol_'+l]; w={'pol_'+l:1.}; d=un(D*.62+U*.75-N*.25); P=[b-d*.03,b+d*.045,b+d*.095-N*.014]; V,F=tubo(P,[.032,.033,.024],6); p.poe(V,vira(V,F,P[1]),'pelo3',w); a=P[2]; lamina_(p,[a-d*.015+N*.01,a+d*.050+N*.006,a+d*.100-N*.014,a+d*.140-N*.050],.020,'garra',esc_,w,N)
def pes(p):
    for l,s in(('l',1),('r',-1)):
        W={'ball_'+l:1.}
        for i,(dx,y,ab) in enumerate(((-.074,-.150,-.20),(-.026,-.190,-.06),(.026,-.190,.06),(.074,-.150,.20))):
            d=un(A(ab*s,-1,0)); T=A(-d[1],d[0],0); o=A((.275+dx)*s,y+.10,0); R=[]
            for t,h,w in((-.02,.100,.9),(.045,.104,1.1),(.095,.085,1.08),(.135,.046,.80)): R.append([o+d*t+T*.034*w*x+Z_*z for x,z in((-.85,.0),(-1.05,h*.45),(-.55,h),(.55,h),(1.05,h*.45),(.85,.0))])
            V,F=grade(R,1); F+=[tuple(range(6)),tuple(18+j for j in range(6))]; p.poe(V,vira(V,F,np.array(R).mean((0,1))),'pelo3' if i%2 else 'pelo2',W,[1.06 if k%2 else .95 for k in range(len(F))]); a=o+d*.115+Z_*.046; lamina_(p,[a,a+d*.055+Z_*.016,a+d*.105-Z_*.002,a+d*.130-Z_*.040],.0205,'garra','garra2',W,Z_)
# ------------------------------------------------ pano, cinto e enfeites
def cintura(p,z,a,off,inc=0.): return noraio_off(p,(0,float(cy(z)),z),(S(rad(a)),-Co(rad(a)),0),off)
def noraio_off(p,o,d,off): return p.c.raio(A(*o),A(*d),off,mx=.5)[0]
def cinto(p,z=1.265,larg=.075,cl='couro',e=.014,off=.030,inc=.02):
    T=np.linspace(0,360,21)[:-1]; P=np.array([noraio_off(p,(0,float(cy(z)),z),(S(rad(a)),-Co(rad(a)),0),off)+Z_*inc*-Co(rad(a)) for a in T]); N=np.array([(S(rad(a)),-Co(rad(a)),0) for a in T]); V,F=fita(P,N,[Z_]*20,larg,e,1); p.poe(V,F,cl,{'pelvis':.6,'spine_01':.4})
def pano(p,a0,a1,comp,cl,barra=None,osso=None,z0=1.25,off=.05,abre=.06,n=6,m=5,seed=1,rasg=.10,tom=1.,bico=.0,coxa=.55):
    """tira de pano rasgado do cinto, do angulo a0 a a1 (0 = frente, 180 = costas)"""
    g=np.random.default_rng(seed); T=np.linspace(a0,a1,n+1); R=[]; dz=[(rasg*(1 if j%2 else -.25)+g.random()*rasg*.5)-bico*(1-abs(2*j/n-1)) for j in range(n+1)]
    for i in range(m+1):
        u=i/m; L=[]
        for j,a in enumerate(T): d=A(S(rad(a)),-Co(rad(a)),0); z=z0-(comp-dz[j])*u if i else z0; zq=max(z,1.06); q=noraio_off(p,(0,float(cy(zq)),zq),d,off); q0=noraio_off(p,(0,float(cy(z0)),z0),d,off); r=max((q-A(0,.1,0))@d,(q0-A(0,.1,0))@d); L.append(A(0,.1,z)+d*(r+abre*u)+A(0,0,0)+d*(.012 if j%2 else -.006)*u)
        R.append(L)
    R=np.array(R); V,F=grade(R); f=F[0]; md=rad((a0+a1)/2); F=F if np.cross(V[f[1]]-V[f[0]],V[f[2]]-V[f[0]])@A(S(md),-Co(md),0)>0 else [x[::-1] for x in F]; u=np.repeat(np.linspace(0,1,m+1),n+1); k=sm(u*1.9); k2=sm((u-.40)*2.2)
    if osso: W={'pelvis':1-k,osso+'1':k*(1-k2),osso+'2':k*k2}
    else: e='l' if (a0+a1)/2%360<180 else 'r'; W={'pelvis':1-k*coxa,'thigh_'+e:k*coxa}
    p.poe(V,F,[barra if barra and i==m-1 else cl for i in range(m) for j in range(n)],W,[tom*(1.07 if j%2 else .92)*(1-.06*i/m) for i in range(m) for j in range(n)])
    if barra:
        for j in(0,n): P=R[:,j]; d=A(S(rad(T[j])),-Co(rad(T[j])),0); V,F=fita(P,[d]*(m+1),[np.cross(Z_,d)]*(m+1),.022,.008); i_=np.repeat(np.arange(m+1)*(n+1)+j,4); p.poe(V,F,barra,{q:np.asarray(v)[i_] for q,v in W.items()})
    return R,W
def tanga(p,cl,cl2,barra=None,pele=('tpele','tpele2')):
    """tanga rasgada: pele de bicho por baixo, panos na frente, atras e nos lados"""
    for s in(-1,1): pano(p,s*62,s*122,.30,cl2,barra,None,off=.040,seed=5+s,abre=.07)
    pano(p,148,212,.52,cl,barra,'tbt',off=.055,seed=8,bico=.06,abre=.05); pano(p,-30,30,.50,cl,barra,'tab',off=.050,seed=3,bico=.10,abre=.045)
    g=np.random.default_rng(6)
    for i in range(22):
        a=360*i/22+g.random()*6; d=A(S(rad(a)),-Co(rad(a)),0); q=noraio_off(p,(0,float(cy(1.24)),1.24),d,.035); e='l' if a<180 else 'r'; l=.15+.05*g.random(); fio(p,[q+Z_*.03,q+d*.028-Z_*l*.4,q+d*.030-Z_*l],.044,.018,pele[i%2],d,{'pelvis':.8,'thigh_'+e:.2},n=4,perfil=(.8,1.,.7,.08))
def faixas(p,l,parte,ts,cl,larg=.040,e=.012,inc=.0):
    a,b=(J['lowerarm_'+l],J['hand_'+l]) if parte=='ante' else (J['foot_'+l],J['ball_'+l]) if parte=='meta' else (J['upperarm_'+l],J['lowerarm_'+l]); W={{'ante':'lowerarm_','meta':'foot_','braco':'upperarm_'}[parte]+l:1.}; d=un(b-a); x=un(np.cross(d,(0,1,.1))); y=np.cross(d,x)
    for i,t in enumerate(ts):
        D_=[x*Co(q)+y*S(q) for q in(TAU*j/12 for j in range(12))]; P=np.array([p.c.raio(a+(b-a)*t+d*inc*(-1)**i*S(TAU*j/12),v,.006,mx=.3)[0] for j,v in enumerate(D_)]); V,F=fita(P,D_,[d]*12,larg,e,1); p.poe(V,F,cl,W)
def bracel(p,l,cl,barra,gema=None,t0=.42,t1=.92):
    """bracadeira de metal facetada com duas bordas"""
    a,b=J['lowerarm_'+l],J['hand_'+l]; d=un(b-a); W={'lowerarm_'+l:1.}; s=1 if l=='l' else -1; n0=un(A(.6*s,-.6,.35)-d*(A(.6*s,-.6,.35)@d)); y=np.cross(d,n0); D_=[n0*Co(q)+y*S(q) for q in(TAU*j/10 for j in range(10))]; R=[[p.c.raio(a+(b-a)*t,v,o,mx=.3)[0] for v in D_] for t,o in((t0,.004),(t0+.02,.016),((t0+t1)/2,.015),(t1-.02,.017),(t1,.002))]; V,F=grade(R,1); F=vira(V,F,a+(b-a)*(t0+t1)/2); p.poe(V,F,cl,W,[1.06 if i%2 else .92 for i in range(len(F))])
    faixas(p,l,'ante',(t0+.02,t1-.02),barra,.028,.020)
    if gema: q=p.c.raio(a+(b-a)*(t0+t1)/2,n0,.018,mx=.3)[0]; joia(p,q,n0,.030,W,1.4,gema,barra)
def correias(p,pts,larg,cl,off=.030,e=.014,W=None):
    """tira pelo tronco: pts=(angulo,z)"""
    Q=curva(np.array(pts,float),4)[0]; P=[];N=[]
    for a,z in Q: d=A(S(rad(a)),-Co(rad(a)),0); P.append(noraio_off(p,(0,float(cy(z)),z),d,off)); N.append(d)
    P=np.array(P); V,F=fita(P,N,np.cross(np.array(N),np.gradient(P,axis=0)),larg,e); p.poe(V,F,cl,W)
def colar(p,cl_fio,dentes,cl,r=.022,L=.12,meio=1.5,z=1.83,ab=48,cai=.10,off=.085,W={'peito':.5,'spine_03':.5}):
    P=[]; n=dentes
    for i in range(max(n,7)): t=-1+2*i/(max(n,7)-1); a=ab*t; zz=z-cai*(1-t*t)+.10*abs(t)**3; d=A(S(rad(a)),-Co(rad(a)),0); P.append(noraio_off(p,(0,float(cy(zz)),zz),d,off))
    P=np.array(P); V,F=tubo([P[0]+A(-.05,.12,.12)]+list(curva(P,2)[0])+[P[-1]+A(.05,.12,.12)],.012,5); p.poe(V,F,cl_fio,W); ix=range(len(P)) if n>=7 else range((7-n)//2,(7-n)//2+n)
    for i in ix: t=-1+2*i/(len(P)-1); k=meio+(1-meio)*min(1,abs(t)*1.4); q=P[i]; V,F=tubo([q+Z_*.010,q-Z_*.022],[r*k*1.1,r*k*1.2],6); p.poe(V,F,cl_fio,W); espinho(p,q-Z_*.012,q+A(t*.02,-.02,-L*k),r*k,cl,W,6,q+A(t*.03,-.035,-L*.5*k),.06)
    return P
def meialua(p,o,n,r,cl,W,h=.022,g0=-90.,up=Z_):
    """lua crescente com quilha; g0 = lado cheio"""
    X,U,N=eixos(n,up); o=A(*o); c,s=Co(rad(g0)),S(rad(g0)); f=lambda x,y,z:o+X*(x*c-y*s)*r+U*(x*s+y*c)*r+N*z; L=[]; m=10
    for i in range(m+1): t=-1+2*i/m; a,b=rad(145*t),rad(129*t); e=A(Co(a),S(a)); d=A(-.35+.741*Co(b),.741*S(b)); k=(e+d)/2; z=h*(1-abs(t)**3)+.002; L.append([f(*e,-.008),f(*e,z*.45),f(*k,z),f(*d,z*.45),f(*d,-.008)])
    V,F=grade(L); q=V[list(F[4*(m//2)+1])]; F=F if np.cross(q[2]-q[0],q[3]-q[1])@N>0 else [x[::-1] for x in F]; p.poe(V,F,cl,W,[(.78,1.12,.92,.72)[i%4] for i in range(len(F))])
def disco(p,o,n,r,cl,miolo,W,h=.020,m=10):
    X,U,N=eixos(n,Z_); o=A(*o); R=[[o+(X*Co(a)+U*S(a))*r*k+N*z for a in(TAU*i/m for i in range(m))] for k,z in((1.,-.02),(1.03,h*.5),(.86,h),(.74,h*.55))]; V,F=grade(R,1); F.append(tuple(3*m+i for i in range(m))); F=vira(V,F,o-N*.06); p.poe(V,F,[cl]*(3*m)+[miolo],W,[1.08 if i%2 else .90 for i in range(3*m)]+[1.]); return o+N*h*.6,X,U,N
def pata(p,o,n,k,cl,W):
    X,U,N=eixos(n,Z_); ro=lambda cx,cu,a,b,m=6:[o+X*(cx+a*Co(t))*k+U*(cu+b*S(t))*k for t in(TAU*i/m for i in range(m))]
    for c in((0,-.22,.42,.32),(-.56,.22,.15,.2),(-.20,.52,.15,.2),(.20,.52,.15,.2),(.56,.22,.15,.2)): P=ro(*c); q=np.mean(P,0)+N*.012; V=np.array(P+[q]); p.poe(V,vira(V,[(i,(i+1)%6,6) for i in range(6)],q-N*.05),cl,W)
def estrela(p,o,n,r,cl,miolo,W,h=.03,pts=4):
    X,U,N=eixos(n,Z_); k=2*pts; P=[o+(X*S(math.pi*i/pts)+U*Co(math.pi*i/pts))*r*(1 if i%2==0 else .34) for i in range(k)]; V=np.array(P+[q-N*.012 for q in P]+[o+N*h]); F=[(i,(i+1)%k,2*k) for i in range(k)]+[(i,(i+1)%k,(i+1)%k+k,i+k) for i in range(k)]; p.poe(V,vira(V,F,o-N*.05),cl,W,[1.10 if i%2 else .88 for i in range(2*k)])
    if miolo: joia(p,o+N*h*.45,N,r*.20,W,1.2,miolo,cl)
def cristal(p,o,d,L,r,W,cl='gelo',cl2='gelo2'):
    d=un(d); a=o-d*.05; x=un(np.cross(d,(0,1,.3))); y=np.cross(d,x); R=[[a+d*t+(x*Co(q)+y*S(q))*r*k for q in(TAU*j/5 for j in range(5))] for t,k in((0,.75),(L*.62,1.),(L+.05,.05))]; V,F=grade(R,1); p.poe(V,vira(V,F,a+d*L*.5),[cl if i%2 else cl2 for i in range(len(F))],W,[1.08 if i%3 else .92 for i in range(len(F))])
def frente(p,x,z,off=.0): return noraio_off(p,(x*.5,float(cy(z)),z),(x,-.45,0) if x else (0,-1,0),off)
def ombreira_(p,l,m,mb,f=ESCUDO,ks=((.26,.050,.105,.090),(.02,.075,.125,.105))):
    """duas laminas sobre o pelo do ombro; devolve o alto, a normal e o peso"""
    s=1 if l=='l' else -1; n=un(A(.62*s,-.30,.75))
    for k,(t,o_,w,h) in enumerate(ks): d=n-A(0,0,.35*(len(ks)-1-k)); q=p.c.raio(lp(sh,el,t)*A(s,1,1),d,o_,mx=.35)[0]; placa(p,q,d,(-.6*s,0,1),w,h,m,mb,f,.030,OMB(l,.62-.12*k),b=.84,curvo=.050)
    return q+n*.034,n,OMB(l,.5)
# ------------------------------------------------ skins
OMB=lambda l,w=.5:{'clav_'+l:1-w,'upperarm_'+l:w}; CIN={'pelvis':.7,'spine_01':.3}; fiv=lambda p,off=.060:noraio_off(p,(0,float(cy(1.245)),1.245),(0,-1,0),off)
def base(modo='',comp=1.,g2='garra2'): p=Lobo(); pinta(p,modo); cabeca(p); pelagem(p); cauda(p); maos(p,comp,g2); pes(p); p.modo=modo; return p
def cor(pelo,pelo2,pelo3,crina,crina2,claro,claro2,marca,olho,**k):
    c=dict(pelo=pelo,pelo2=pelo2,pelo3=pelo3,crina=crina,crina2=crina2,claro=claro,claro2=claro2,marca=marca,olho=olho,orelha=mis(pelo2,(190,110,130),.5),almo=mis(pelo3,(40,26,36),.5),nariz=(30,24,34),risco=(24,16,28),goela=(122,26,44),lingua=(214,92,106),dente=(250,244,228),garra=(246,234,204),garra2=(206,178,134),couro=(122,76,48),couro2=(84,50,36),osso=(244,230,194),prata=(196,200,214),prata2=(132,136,154),ouro=(240,184,66),ouro2=(178,122,44),tpele=(146,128,122),tpele2=(112,96,98),pano=(132,104,92),pano2=(104,82,78)); c.update(k); return c
BR=dict(marca=.85,olho=1.); MET=dict(prata=.55,prata2=.5,ouro=.5,ouro2=.45)
def flb0():
    p=base(); tanga(p,'pano','pano2'); cinto(p,cl='couro'); cinto(p,1.235,.028,'couro2',.016,.040,.045); q=fiv(p); bloco(p,q,(0,-1,0),Z_,.045,.050,.030,'couro2',CHAPA,CIN); meialua(p,q+A(0,-.032,0),(0,-1,.1),.036,'osso',CIN,.014)
    colar(p,'couro2',3,'osso',.024,.13,1.5); [faixas(p,l,'ante',(.50,.62,.74,.86),'couro',.048,.014,.012) for l in 'lr']; [faixas(p,l,'meta',(.35,.52,.69),'couro',.040,.012,.010) for l in 'lr']
    return p,cor((140,86,168),(108,62,140),(70,40,104),(84,50,124),(54,32,88),(206,164,216),(178,132,196),(232,214,255),(255,214,70)),{},{}
def flbw():
    p=base(comp=1.05); tanga(p,'roxo','pano2','prata2',('tpele','tpele2')); cinto(p,cl='prata2',e=.018); q=fiv(p); disco(p,q,(0,-1,.05),.072,'prata','azul',CIN); pata(p,q+A(0,-.016,0),(0,-1,.05),.040,'azulc',CIN)
    for s,l in((1,'l'),(-1,'r')):
        bracel(p,l,'prata2','prata','azulc'); q=frente(p,s*.19,1.90,.075); disco(p,q,(s*.35,-1,.1),.085,'prata','prata2',{'spine_03':.7,'clav_'+l:.3}); 
        for dx in(-.045,0,.045): a=q+A(dx,-.012,-.075); espinho(p,a,a+A(dx*.3,-.01,-.11),.018,'osso',{'spine_03':.7,'peito':.3},5,None,.06)
        q,n,w_=ombreira_(p,l,'prata2','prata',HEXA,((.04,.070,.115,.110),)); disco(p,q-n*.006,n,.070,'prata','azul',w_,.016); pata(p,q+n*.012,n,.040,'azulc',w_)
        for x in(-.060,0,.060): a=q+A(.055*s,x*1.1,-.075); espinho(p,a,a+A(.05*s,-.02+x*.3,-.13),.021,'osso',w_,5,a+A(.06*s,-.02,-.05),.06)
    return p,cor((66,64,78),(48,46,60),(32,31,42),(44,42,56),(26,25,36),(176,176,190),(138,138,154),(255,214,80),(255,206,36),pano=(70,52,110),roxo=(98,66,160),pano2=(66,48,112),tpele=(206,204,214),tpele2=(166,164,180),azul=(38,70,190),azulc=(96,170,255),couro2=(70,52,48),garra=(236,240,250),garra2=(150,158,184)),dict(MET,garra=.35,garra2=.35),dict(azulc=.7)
def flbu():
    p=base(); tanga(p,'pano','pano2','ouro2',('tpele','tpele2')); cinto(p,cl='couro2',e=.018); [cinto(p,1.265+e,.014,'ouro',.024,.032) for e in(-.034,.034)]; q=fiv(p); disco(p,q,(0,-1,.05),.078,'ouro','couro2',CIN); pata(p,q+A(0,-.016,0),(0,-1,.05),.046,'ouro',CIN)
    correias(p,[(-44,1.99),(-24,1.86),(0,1.70),(28,1.54),(60,1.40),(95,1.30)],.060,'couro',.050); q=frente(p,-.15,1.90,.085); disco(p,q,(-.3,-1,.15),.082,'ouro','ouro2',{'spine_03':1.}); pata(p,q+un(A(-.3,-1,.15))*.014,(-.3,-1,.15),.046,'couro2',{'spine_03':1.})
    colar(p,'couro2',5,'osso',.022,.10,1.4,ab=46)
    for l in 'lr': bracel(p,l,'couro','ouro','mel'); faixas(p,l,'meta',(.45,.65),'couro',.044,.012,.010)
    q,n,w_=ombreira_(p,'r','couro','ouro'); disco(p,q-n*.006,n,.066,'ouro','couro2',w_,.016); pata(p,q+n*.012,n,.042,'ouro',w_)
    for x in(-.085,-.01,.065): a=q+A(-.075,x,-.060); espinho(p,a,a+A(-.10,-.03+x*.3,-.15),.030,'osso',w_,6,a+A(-.10,-.02,-.05),.06)
    return p,cor((150,92,52),(118,68,38),(80,46,30),(104,60,34),(66,38,26),(232,190,132),(204,156,98),(255,206,90),(255,196,50),pano=(150,86,42),pano2=(118,64,34),tpele=(178,112,58),tpele2=(134,80,42),mel=(255,178,40),orelha=(196,120,90)),MET,dict(mel=.6)
def flbe():
    p=base('estrela',1.05); tanga(p,'pano','pano2','ouro',('tpele','tpele2')); cinto(p,cl='couro2',e=.018); cinto(p,1.265,.030,'ouro',.026,.034); q=fiv(p,.070); estrela(p,q,(0,-1,.05),.100,'ouro','safira',CIN,.034)
    colar(p,'ouro',0,'ouro',z=1.86,ab=50); q=noraio_off(p,(0,float(cy(1.77)),1.77),(0,-1,0),.110); estrela(p,q,(0,-1,.15),.135,'ouro','safira',{'peito':.5,'spine_03':.5},.045)
    for l,s in(('l',1),('r',-1)): bracel(p,l,'pano','ouro','safira'); q,n,w_=ombreira_(p,l,'pano','ouro'); estrela(p,q-n*.004,n,.098,'ouro','safira',w_,.030)
    for i,(a,z) in enumerate(((-14,1.10),(6,.99),(-8,.88))): d=A(S(rad(a)),-Co(rad(a)),0); q=noraio_off(p,(0,float(cy(1.1)),1.10),d,.086+.03*i)+Z_*(z-1.10); k=i/2; estrela(p,q,d,.034,'ouro',None,{'pelvis':.3-.3*min(1,k*2),'tab1':.7-.4*k,'tab2':.0+.4*k+.3*min(1,k*2)},.010)
    return p,cor((88,74,178),(62,52,146),(40,34,104),(52,46,138),(34,30,92),(188,182,240),(150,142,218),(255,218,110),(255,226,120),pano=(84,44,140),pano2=(62,34,112),tpele=(232,208,170),tpele2=(198,170,132),safira=(70,130,255),garra=(230,234,250),garra2=(104,112,190)),dict(MET,garra=.35),dict(safira=.7)
def penas(p,o,n,d,cls,L,w,W,m=7,ab=70):
    X,U,N=eixos(n,-un(d)); 
    for i in range(m): t=-1+2*i/(m-1); D=-U*Co(rad(ab*t))+X*S(rad(ab*t))+N*.25; l=L*(1-.25*abs(t)); fio(p,[o+N*.01*(i%2),o+D*l*.5+N*.03,o+D*l],w,.010,cls[i%len(cls)],N,W,(.5,1.,1.,.6,.05),n=5)
def flbp():
    p=base(); tanga(p,'pano','pano2','prata',('tpele','tpele2')); cinto(p,cl='couro2',e=.018); q=fiv(p); disco(p,q,(0,-1,.05),.066,'prata','couro2',CIN); meialua(p,q+A(0,-.014,0),(0,-1,.05),.050,'agua',CIN,.018)
    for s in(-1,1):
        for a in(26,46): q=noraio_off(p,(0,float(cy(1.24)),1.24),(S(rad(a*s)),-Co(rad(a)),0),.062); espinho(p,q,q+A(s*.03,-.01,-.15),.022,'osso',{'pelvis':.8,('thigh_l' if s>0 else 'thigh_r'):.2},6,q+A(s*.035,-.03,-.07),.06)
    P=colar(p,'couro2',0,'osso',z=1.86,ab=50); q=noraio_off(p,(0,float(cy(1.755)),1.755),(0,-1,0),.110); meialua(p,q,(0,-1,.15),.095,'prata',{'peito':.5,'spine_03':.5},.028); joia(p,q+A(0,-.01,.01),(0,-1,.15),.030,{'peito':.5,'spine_03':.5},1.2,'agua','prata')
    for l,s in(('l',1),('r',-1)):
        bracel(p,l,'prata2','prata','agua'); (None if s<0 else (lambda q:(penas(p,q-A(.01,0,0),(.8,-.25,.45),(.55,.30,-.75),('pena','pena2'),.30,.040,OMB('l',.6),6,48),joia(p,q,(.8,-.35,.45),.034,OMB('l',.6),1.3,'agua','prata')))(p.c.raio(lp(sh,el,.12),A(.8,-.30,.50),.055,mx=.35)[0]))
    q,n,w_=ombreira_(p,'r','agua2','prata'); joia(p,q,n,.036,w_,1.3,'agua','prata'); penas(p,q+A(-.02,.06,-.05)-n*.02,(-.55,.25,.80),(-.95,.35,-.10),('pena','pena2'),.36,.042,w_,7,62)
    for dy,L in((-.05,.16),(.04,.24)): a=q+A(.03,dy,.03); lamina_(p,[a-Z_*.03,a+A(-.05,dy*.3,.08)*L/.2,a+A(-.10,dy*.7,.20)*L/.2,a+A(-.08,dy*1.2,.33)*L/.2],.034,'prata','prata2',w_,A(-1,0,.1))
    return p,cor((44,52,86),(32,38,68),(22,26,48),(28,34,62),(18,21,42),(120,138,172),(90,106,142),(70,240,220),(96,255,228),pano=(76,46,140),pano2=(56,34,108),tpele=(74,72,92),tpele2=(54,52,72),agua=(60,220,208),agua2=(40,128,138),pena=(92,52,168),pena2=(60,34,120)),MET,dict(agua=.75)
def flbx():
    p=base(comp=1.10); tanga(p,'pano','pano2','prata',('tpele','tpele2')); cinto(p,cl='couro',e=.018); q=fiv(p); disco(p,q,(0,-1,.05),.076,'osso','couro2',CIN); joia(p,q+A(0,-.010,0),(0,-1,.05),.046,CIN,1.1,'gelo','osso')
    colar(p,'couro2',7,'gelo',.024,.13,1.5,ab=48)
    for l,s in(('l',1),('r',-1)):
        for i,(x,y,z,d,L,r) in enumerate(((.40,-.02,2.00,(.45,.25,1),.27,.050),(.49,-.10,1.98,(.80,-.10,.9),.23,.044),(.34,.08,2.02,(.25,.55,1),.22,.042),(.50,.05,1.94,(.95,.45,.55),.20,.038))): cristal(p,A(x*s,y,z),A(*d)*A(s,1,1),L,r,OMB(l,.45))
        bracel(p,l,'couro','osso','gelo')
        for t,L in((.50,.13),(.66,.15),(.82,.12)): a,b=J['lowerarm_'+l],J['hand_'+l]; d=A(.8*s,.35,.35); q=p.c.raio(a+(b-a)*t,d,.02,mx=.3)[0]; cristal(p,q,d-un(b-a)*.5,L,.026,{'lowerarm_'+l:1.})
    for y,z,L in((.20,1.90,.24),(.25,1.74,.21),(.24,1.58,.17)):
        q=noraio(p,(0,float(cy(z)),z),(0,1,.1),.5); cristal(p,q,(0,.75,.75),L+.05,.046,{'spine_03':.8,'spine_02':.2} if z>1.6 else {'spine_02':1.})
    return p,cor((196,216,240),(160,188,224),(112,144,194),(142,172,214),(98,130,186),(248,252,255),(220,234,250),(96,214,255),(110,232,255),gelo=(140,232,255),gelo2=(84,186,240),garra=(168,238,255),garra2=(84,180,236),pano=(44,84,184),pano2=(34,64,146),tpele=(102,130,176),tpele2=(76,100,148),orelha=(190,170,200),osso=(236,232,220)),dict(MET,gelo=.15),dict(gelo=.35,gelo2=.30,garra=.35,garra2=.25)
def flbh():
    p=base(comp=1.18); tanga(p,'pano','pano2','prata',('tpele','tpele2')); cinto(p,cl='prata2',e=.020); q=fiv(p); placa(p,q,(0,-1,.05),Z_,.075,.070,'prata2','prata',HEXA,.018,CIN); meialua(p,q+A(0,-.030,0),(0,-1,.05),.050,'prata',CIN,.020)
    q=noraio_off(p,(0,float(cy(1.80)),1.80),(0,-1,0),.095); colar(p,'prata',0,'prata',z=1.88,ab=50); W={'peito':.4,'spine_03':.6}; meialua(p,q-Z_*.02,(0,-1,.15),.110,'prata',W,.030); joia(p,q+A(0,-.012,-.02),(0,-1,.15),.034,W,1.5,'jade','prata')
    for l,s in(('l',1),('r',-1)):
        q,n,w_=ombreira_(p,l,'aco','prata'); joia(p,q,n,.032,w_,1.4,'jade','prata'); q=q-n*.034
        for dy,L in((-.07,.20),(.0,.27),(.07,.21)): a=q+A(.0,dy,.02)+n*.01; lamina_(p,[a-Z_*.02,a+A(.07*s,dy*.3,.10)*L/.2,a+A(.09*s,dy*.7,.24)*L/.2,a+A(.04*s,dy*1.2,.36)*L/.2],.034,'prata','prata2',OMB(l,.5),A(s,0,.1))
        bracel(p,l,'aco','prata','jade'); a,b=J['lowerarm_'+l],J['hand_'+l]; d=A(.75*s,.55,.2); q=p.c.raio(a+(b-a)*.62,d,.02,mx=.3)[0]; u=un(a-b); lamina_(p,[q,q+d*.06+u*.07,q+d*.10+u*.17,q+d*.09+u*.27],.030,'prata','prata2',{'lowerarm_'+l:1.},d)
    return p,cor((90,54,124),(64,38,94),(42,26,66),(54,32,84),(32,20,54),(164,132,192),(130,100,162),(190,255,226),(120,255,190),aco=(112,74,150),jade=(60,232,160),pano=(96,40,120),pano2=(66,32,92),tpele=(118,112,142),tpele2=(84,78,110),garra=(232,236,248),garra2=(150,156,182)),dict(MET,garra=.45,garra2=.4,aco=.3),dict(jade=.8)
SKINS={k:globals()[k] for k in('flb0','flbw','flbu','flbe','flbp','flbx','flbh')}
def gera(k): p,co,me,br=SKINS[k](); p.acaba(camadas(p,p.modo)); return fera.malha(k,p,co,dict(BR,**br),me)
if __name__=='__main__':
    import time
    for k in sys.argv[1:] or SKINS: t=time.time(); gera(k); print(round(time.time()-t,1),'s',flush=True)
