"""ELEMENTAL DE GELO da Sylveth. python3 elem_syl.py [malha|poses|<skin>]. Gigante de blocos de gelo soltos no ar: punhos e ombros enormes, nucleo aceso, coroa de espigoes, corpo que afina num redemoinho de lascas.
Frente=-y, metros (1,9 m). Poses: f_elem. Malhas: gel0 gell gelc."""
import os,sys,math,numpy as np
AQ=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[AQ,'/home/claude/mont6']
from base6 import Pecas,grade,rx,ry,rz,tr,em,A,TAU,rad,sm
from totem_kaz import oct
import fera
S,Co=math.sin,math.cos; un=lambda v:np.asarray(v,float)/max(np.linalg.norm(v),1e-9)
# ---------------------------------------------------------------- esqueleto: cada bloco e um osso, com centro proprio
CE=dict(raiz=(0,.02,.80),abd=(0,.015,.965),torso=(0,.02,1.265),cabeca=(0,-.120,1.545),cor=(0,-.165,1.190),peiE=(.150,-.150,1.300),peiD=(-.150,-.150,1.300),dor=(0,.20,1.42),pon=(0,.02,.56),gir1=(0,.02,.56),gir2=(0,.02,.34),gir3=(0,.02,.14),
 ombE=(.455,.03,1.400),braE=(.545,.02,1.120),antE=(.590,-.040,.880),maoE=(.610,-.090,.580)); CE|={k[:-1]+'D':(-v[0],v[1],v[2]) for k,v in CE.items() if k[-1]=='E' and k!='raiz'}
J=dict(raiz=(0,.02,.80),abd=(0,.02,.87),torso=(0,.03,1.06),cabeca=(0,-.06,1.44),cor=CE['cor'],peiE=CE['peiE'],peiD=CE['peiD'],dor=(0,.12,1.30),pon=(0,.02,.70),gir1=CE['gir1'],gir2=CE['gir2'],gir3=CE['gir3'])
for s,l in((1,'E'),(-1,'D')): J|={'omb'+l:(s*.33,.03,1.38),'bra'+l:(s*.52,.03,1.27),'ant'+l:(s*.57,.0,1.01),'mao'+l:(s*.605,-.06,.73)}
OSSOS=list(J); PAI=dict(raiz=None,abd='raiz',torso='abd',cabeca='torso',cor='torso',peiE='torso',peiD='torso',dor='torso',pon='raiz',gir1='raiz',gir2='gir1',gir3='gir2')
PAI['gir2']=PAI['gir3']='raiz'
for l in 'ED': PAI|={'omb'+l:'torso','bra'+l:'omb'+l,'ant'+l:'bra'+l,'mao'+l:'ant'+l}
# ---------------------------------------------------------------- gelo lapidado
def talhado(pl):
    """poliedro das faces n.x<=d -> vertices e poligonos"""
    from scipy.spatial import HalfspaceIntersection
    N=np.array([un(n) for n,_ in pl]); D=np.array([d for _,d in pl]); X=HalfspaceIntersection(np.c_[N,-D],np.zeros(3)).intersections; V=[]
    for x in X:
        if not any(np.linalg.norm(x-v)<2e-3 for v in V): V.append(x)
    V=np.array(V); F=[]; NN=[]
    for n,d in zip(N,D):
        i=np.where(np.abs(V@n-d)<2.5e-3)[0]
        if len(i)<3: continue
        c=V[i].mean(0); u=un(V[i[0]]-c); w=np.cross(n,u); F.append(tuple(i[np.argsort(np.arctan2((V[i]-c)@w,(V[i]-c)@u))])); NN.append(n)
    return V,F,NN
class G_(Pecas):
    def __init__(s): super().__init__(None); s.g=np.random.default_rng(12)
    def gelo(s,c,e,W,M=None,seed=0,cuts=(),q=.80,bis=.16,borda=.011,cls=('g1','g2','g3','g4')):
        """bloco: caixa e com quinas cortadas ao acaso e cortes pedidos [(n,d)]; cada face tem beira clara e miolo"""
        g=np.random.default_rng(seed); e=A(*e); M=np.eye(3) if M is None else M[:3,:3]; c=A(*c); pl=[(A(*(sg*np.eye(3)[i]+g.normal(size=3)*.07)),e[i]) for i in range(3) for sg in(-1,1)]+[(A(*n),d) for n,d in cuts]
        for n in((1,1,0),(1,-1,0),(-1,1,0),(-1,-1,0),(1,0,1),(-1,0,1),(0,1,1),(0,-1,1),(1,0,-1),(-1,0,-1),(0,1,-1),(0,-1,-1),(1,1,1),(-1,-1,1),(1,-1,-1),(-1,1,-1)):
            if min(e)<.045 and all(n): continue      # dedo: sem corte de canto
            n=A(*n)/e; n=un(n)+g.normal(size=3)*.05; n=un(n); d=np.abs(n*e).sum()*(q-(.06 if np.count_nonzero(np.abs(n)>.2)>2 else 0)+bis*(g.random()-.5)); pl.append((n,d))
        V,F,NN=talhado(pl)
        for i,(f,n) in enumerate(zip(F,NN)):
            P=V[list(f)]; m=len(f); o=P.mean(0); n=M@n; r=np.sqrt(((P-o)**2).sum(1)).min(); cl=cls[0] if n[2]>.55 else cls[3] if n[2]<-.45 else cls[1] if (n[1]<-.1 or n[0]>.3)==(i%3>0) else cls[2]
            if r<.030: s.poe(P@M.T+c,[tuple(range(m))],'bd',W); continue
            k=1-min(.34,borda/r*1.15); Q=o+(P-o)*k; s.poe(np.vstack([P,Q])@M.T+c,[(j,(j+1)%m,m+(j+1)%m,m+j) for j in range(m)],'bd',W,.96+.06*(i%2)); s.poe(Q@M.T+c,[tuple(range(m))],cl,W,1.+.05*((i*5)%3-1))
    def espigao(s,a,b,r,W,cl=('c1','c2','c3'),n=6,ombro=.66,pt='ponta',lado=.25,seed=0):
        """cristal de quartzo: prisma que engorda e fecha em bico torto"""
        a,b=A(*a),A(*b); d=un(b-a); L=np.linalg.norm(b-a); x=un(np.cross(d,(0,1,0) if abs(d[1])<.8 else (1,0,0))); y=np.cross(d,x); g=np.random.default_rng(seed); R=[[a+d*L*t+(x*S(h)+y*Co(h))*r*k+d*L*(.10*S(h*1.+seed) if 0<t else 0) for h in(TAU*(j+.5)/n for j in range(n))] for t,k in((0,.72),(ombro,1.))]; V,F=grade(R,1); t=b+x*r*lado*(g.random()-.5); V=np.vstack([V,[t]]); m=len(V)-1; F+=[(n+j,n+(j+1)%n,m) for j in range(n)]; s.poe(V,F,[cl[j%2 if j%3 else 2] for j in range(n)]+[pt if j%2 else cl[0] for j in range(n)],W,[1.04 if j%2 else .96 for j in range(2*n)])
    def lasca(s,c,d,l,r,W,cl=('luz','c1'),n=4):
        """losango comprido de duas pontas"""
        c=A(*c); d=un(d); x=un(np.cross(d,(0,0,1) if abs(d[2])<.9 else (0,1,0))); y=np.cross(d,x); V=[c-d*l*.45]+[c+(x*S(h)+y*Co(h))*r for h in(TAU*j/n for j in range(n))]+[c+d*l*.55]; s.poe(V,[(0,1+(j+1)%n,1+j) for j in range(n)]+[(n+1,1+j,1+(j+1)%n) for j in range(n)],[cl[j%2] for j in range(n)]*2,W)
W1=lambda k:{k:1.}
def corpo(p):
    V_=[(( 1,0,-.42),.255),((-1,0,-.42),.255),((0,-1,-.30),.190),((0,1,-.35),.20)]      # peito em V
    p.gelo(CE['torso'],(.300,.185,.215),W1('torso'),seed=2,cuts=V_,q=.84)
    for s,l in((1,'E'),(-1,'D')): p.gelo(CE['pei'+l],(.136,.085,.128),W1('pei'+l),ry(-s*10)@rz(s*13)@rx(6),seed=5,q=.80,cuts=[((-s*.85,0,-.75),.105)])
    # nucleo: cristal aceso num vao escuro entre as placas
    p.gelo((0,-.120,1.185),(.100,.085,.110),W1('torso'),seed=9,cls=('g4','fundo','fundo','fundo'),borda=.006); c=A(*CE['cor'])+A(0,-.040,0); V=[c+A(0,0,.118),c-A(0,0,.130)]+[c+A(S(h)*.066,-Co(h)*.066,.010) for h in(TAU*(j+.5)/6 for j in range(6))]; p.poe(V,[(0,2+j,2+(j+1)%6) for j in range(6)]+[(1,2+(j+1)%6,2+j) for j in range(6)],['nuc','nuc2']*6,W1('cor'))
    for h in range(4): a=rad(45+90*h); p.lasca(c+A(S(a)*.105,.02,Co(a)*.125),(S(a),-.2,Co(a)),.060,.013,W1('cor'),('luz','luz'))
    p.gelo(CE['abd'],(.175,.130,.092),W1('abd'),seed=14,cuts=[((1,0,-.5),.155),((-1,0,-.5),.155)]); p.gelo(CE['raiz'],(.122,.100,.070),W1('raiz'),seed=21)
    p.espigao((0,.02,.715),(0,.02,.335),.088,W1('pon'),ombro=.22,seed=3); [p.espigao((S(a)*.055,.02-Co(a)*.05,.70),(S(a)*.115,.02-Co(a)*.10,.47-.03*(k%2)),.040,W1('pon'),ombro=.30,n=5,seed=k) for k,a in enumerate((.5,2.6,4.4))]
    for z,k in((.880,'raiz'),(1.065,'abd')):      # luz entre os blocos
        for j in range(5): a=TAU*(j+.3)/5; r=.105 if z<1 else .125; p.lasca((S(a)*r,.02-Co(a)*r*.8,z),(S(a)*.5,-Co(a)*.5,1),.075,.015,W1(k),('luz','luz2'))
    # costas: leque de espigoes
    for x,y,z,dx,dy,dz,r,L,sd in((0,.150,1.400,0,.55,1,.072,.430,1),(.120,.150,1.390,.38,.55,1,.060,.350,2),(-.120,.150,1.390,-.38,.55,1,.060,.350,4),(.060,.180,1.270,.20,1.,.60,.052,.270,5),(-.060,.180,1.270,-.20,1.,.60,.052,.270,6),(.205,.130,1.330,.85,.65,.75,.046,.240,7),(-.205,.130,1.330,-.85,.65,.75,.046,.240,8)): d=un(A(dx,dy,dz)); a=A(x,y,z); p.espigao(a-d*.06,a+d*L,r,W1('dor'),seed=sd)
def cabeca(p):
    K=W1('cabeca'); n0=len(p.V); c=CE['cabeca']; o=lambda z,x,yf,yb,ch=.36:oct(c[2]+z,x,yf,yb,ch,0,c[1]); R=[o(-.118,.046,.090,.050),o(-.084,.080,.120,.080),o(-.034,.106,.112,.105),o(.026,.110,.084,.112),o(.040,.122,.112,.115),o(.074,.112,.100,.110),o(.098,.070,.060,.075)]; V,F=grade(R,1); F+=[tuple(range(8)),tuple(48+j for j in range(8))]; CL=('g3','g2','fundo','fundo','g1','g2'); p.poe(V,F,[CL[i] if not(CL[i]=='fundo' and j in(3,4,5)) else 'g3' for i in range(6) for j in range(8)]+['g4','g1'],K,[1.04 if (i+j)%2 else .94 for i in range(6) for j in range(8)]+[1,1]); Y=c[1]
    for s in(-1,1):
        def na_cara(x,z,e=.008): yf=np.interp(z,(-.034,.026),(.112,.084)); xm=np.interp(z,(-.034,.026),(.106,.110)); return A(s*x,Y-yf*(1-.36*max(0,(x-.64*xm)/(.36*xm)))-e,c[2]+z)
        P=np.array([na_cara(x,z) for x,z in((.013,-.026),(.016,.000),(.069,.018),(.097,.034),(.101,-.006),(.069,-.031))]); p.poe(np.vstack([P,P+A(0,.03,0)]),[(0,1,2,5),(2,3,4,5)]+[(j,(j+1)%6,6+(j+1)%6,6+j) for j in range(6)],'olho',K)
        p.poe([A(s*.006,Y-.132,c[2]+.010),A(s*.118,Y-.076,c[2]+.056),A(s*.130,Y-.050,c[2]+.092),A(s*.010,Y-.104,c[2]+.066),A(s*.010,Y-.090,c[2]+.012),A(s*.112,Y-.040,c[2]+.050)],[(0,1,2,3),(0,4,5,1),(0,3,4),(1,5,2)],['bd','g3','g2','g2'],K)      # sobrolho
        p.espigao((s*.088,Y-.045,c[2]-.060),(s*.160,Y-.015,c[2]-.145),.030,K,n=5,seed=3); p.lasca((s*.034,Y-.096,c[2]-.108),(s*.1,-.1,-1),.095,.018,K,('c2','c1'))    # barba de pingentes
    p.lasca((0,Y-.104,c[2]-.118),(0,-.05,-1),.145,.023,K,('c2','c1'))
    # coroa: o do meio mais alto
    for a,L,r,t in((0,.290,.040,.02),(40,.235,.034,.30),(-40,.235,.034,.30),(80,.200,.031,.62),(-80,.200,.031,.62),(128,.165,.030,.70),(-128,.165,.030,.70),(180,.190,.032,.55)): d=A(S(rad(a)),-Co(rad(a))*.9,0); b=A(0,Y+.022,c[2]+.070)+d*.072; e=un(d*t+A(0,.10,1)); p.espigao(b-e*.02,b+e*L,r,K,n=5,seed=int(a)%7,ombro=.55)
    for k in range(n0,len(p.V)): p.V[k]=A(*J['cabeca'])+(p.V[k]-A(*J['cabeca']))*1.16@rx(-7)[:3,:3].T+A(0,-.015,0)
def bracos(p):
    for s,l in((1,'E'),(-1,'D')):
        o=CE['omb'+l]; M=ry(s*16)@rz(s*6); p.gelo(o,(.205,.190,.155),W1('omb'+l),M,seed=31,q=.82,cuts=[((s*.25,0,1),.135)])
        for x,y,d,L,r,sd in((.020,-.015,(.30,-.05,1),.330,.066,1),(.125,.040,(.80,.10,1),.285,.056,2),(-.085,.070,(.0,.30,1),.235,.050,3),(.090,-.105,(.70,-.60,1),.200,.044,4),(.100,.130,(.70,.70,1),.210,.044,5)): d=un(A(s*d[0],d[1],d[2])); a=A(*o)+A(s*x,y,.100-.30*max(0,x)); p.espigao(a-d*.05,a+d*L,r,W1('omb'+l),seed=sd)
        p.gelo(CE['bra'+l],(.088,.088,.105),W1('bra'+l),ry(-s*14),seed=41); p.gelo(CE['ant'+l],(.128,.125,.140),W1('ant'+l),ry(-s*6)@rx(-12),seed=44,cuts=[((s,0,-.45),.118),((0,0,1),.125)])
        for y,L,z in((-.02,.200,.03),(.055,.165,-.03)): a=A(*CE['ant'+l])+A(s*.095,y,z); p.espigao(a,a+un(A(s*1,.25,.55))*L,.042,W1('ant'+l),seed=6,n=5)
        for j in range(4): a=TAU*(j+.3)/4; p.lasca(A(*J['ant'+l])+A(S(a)*.060,-Co(a)*.060,-.005),(S(a)*.4,-Co(a)*.4,1),.085,.015,W1('ant'+l),('luz','luz2')); p.lasca(A(*J['mao'+l])+A(S(a)*.085,-Co(a)*.085,.005),(S(a)*.4,-Co(a)*.4,1),.080,.016,W1('mao'+l),('luz','luz2')); p.lasca(A(*J['bra'+l])+A(S(a)*.060,-Co(a)*.060,-.030),(S(a)*.4,-Co(a)*.4,1),.080,.014,W1('bra'+l),('luz','luz2'))
        # punho: costas da mao, quatro dedos dobrados e polegar
        m=A(*CE['mao'+l]); W=W1('mao'+l); p.gelo(m+A(0,.030,.035),(.165,.150,.135),W,rx(-8),seed=52,q=.84)
        for k in range(4): x=(k-1.5)*.082; p.gelo(m+A(x,-.130+.012*abs(k-1.5),-.020),(.0395,.070,.092),W,rx(-6),seed=60+k,q=.88,borda=.011); p.gelo(m+A(x,-.100,-.125),(.0385,.085,.038),W,seed=66+k,q=.88,borda=.010)
        p.gelo(m+A(-s*.172,-.090,-.035),(.046,.088,.055),W,rz(s*16)@rx(14),seed=71,q=.86,borda=.011)
        for k in(-1,0,1): a=m+A(k*.085,-.010,.145); p.espigao(a-A(0,0,.02),a+un(A(k*.25,-.35,1))*(.135-.02*abs(k)),.034,W,n=5,seed=k+3)
def redemoinho(p):
    """tres aneis de lascas que giram; estreitam ate o chao"""
    for k,(z,r,n,l,w) in enumerate(((.57,.270,5,.260,.064),(.34,.190,4,.215,.052),(.13,.100,4,.165,.040))):
        W=W1(f'gir{k+1}')
        for i in range(n):
            a=TAU*(i+.35*k)/n; d=A(S(a),-Co(a),0); t=A(Co(a),S(a),0); q=A(0,.02,z+.050*((i*2)%n)/n-.025)+d*r*(1+.14*(i%2)); p.espigao(q-(t*.9+A(0,0,.45)-d*.15)*l*.5,q+(t*.9+A(0,0,.45)-d*.15)*l*.55,w*(1.15 if i%2==0 else .8),W,n=5,seed=i+k,ombro=.52); a+=.62; d=A(S(a),-Co(a),0); t=A(Co(a),S(a),0); p.lasca(A(0,.02,z+.07-.05*(i%3))+d*r*1.18,t+A(0,0,.5),.075,.014,W,('luz','luz2'))
C_=dict(gel0=dict(g1=(150,210,250),g2=(92,166,244),g3=(62,126,222),g4=(38,80,174),bd=(206,240,255),c1=(178,230,255),c2=(98,178,248),c3=(66,136,226),ponta=(236,252,255),fundo=(22,46,112),luz=(150,246,255),luz2=(206,254,255),nuc=(160,250,255),nuc2=(240,255,255),olho=(236,255,255)),
 gell=dict(g1=(204,178,252),g2=(158,122,238),g3=(122,88,212),g4=(78,52,160),bd=(238,222,255),c1=(222,200,255),c2=(170,128,246),c3=(128,90,214),ponta=(255,246,255),fundo=(46,24,96),luz=(246,178,255),luz2=(255,222,255),nuc=(255,190,250),nuc2=(255,242,255),olho=(255,236,255)),
 gelc=dict(g1=(250,254,255),g2=(222,240,250),g3=(170,214,236),g4=(36,150,204),bd=(64,214,246),c1=(236,250,255),c2=(40,206,244),c3=(18,160,222),ponta=(255,255,255),fundo=(8,70,110),luz=(40,240,255),luz2=(190,255,255),nuc=(40,236,255),nuc2=(220,255,255),olho=(110,250,255)))
BR=dict(g1=.20,g2=.24,g3=.22,g4=.16,bd=.42,c1=.34,c2=.30,c3=.24,ponta=.6,luz=1.,luz2=1.,nuc=1.,nuc2=1.,olho=1.)
def faz(k):
    p=G_(); corpo(p); cabeca(p); bracos(p); redemoinho(p); p.fecha(); p.sombra(n=20,r=.16,piso=.72); M=np.zeros((len(p.V),len(OSSOS))); [M.__setitem__((slice(None),OSSOS.index(b)),p.M[:,j]) for j,b in enumerate(p.ossos)]; p.M=M; p.ossos=OSSOS; return fera.malha(k,p,C_[k],BR,{})
# ================================================================= MOVIMENTO
R_=lambda v:rz(v[2])@ry(v[1])@rx(v[0])
def posa(q):
    """q[osso] = ((rx,ry,rz) graus,(dx,dy,dz)) em relacao ao pai; gir = graus do redemoinho; 's' espelha o lado D: bracos usam (rx, abre, torce)"""
    B={}
    for b in OSSOS:
        r,d=q.get(b,((0,0,0),(0,0,0))); s=-1 if b[-1]=='D' and b!='raiz' else 1; r=(r[0],-s*r[1],s*r[2]) if b[:3] in('omb','bra','ant','mao','pei') else r; d=(s*d[0],d[1],d[2]) if b[:3] in('omb','bra','ant','mao','pei') else d
        M=tr(d)@em(J[b],R_(r)); pa=PAI[b]
        if b[:3]=='gir': M=M@em(J[b],rz(-q.get('gir',0)*(1 if b!='gir2' else -1)))
        B[b]=(B[pa] if pa else np.eye(4))@M
    return B
def qpar(f):
    w=TAU*f; u=lambda a,h:a*S(w-h); q=dict(raiz=((1.2*S(w),0,1.5*Co(w)),(0,0,.030*S(w)+.015)),abd=((1.5*S(w-.4),0,2*S(w-.5)),(0,0,u(.012,.5))),torso=((2.2*S(w-.8)-2,1.2*Co(w),3*S(w-.6)),(0,0,u(.018,.9))),cabeca=((3*S(w-1.4)-11,2.5*Co(w-.6),7*S(w-.9)),(0,0,u(.016,1.5))),cor=((0,0,0),(0,-.010*max(0,S(2*w)),u(.012,2.2))),dor=((-3*S(w-1.2),0,0),(0,u(.014,1.6),u(.012,1.3))),pon=((3*S(w-2.),2.5*Co(w-1.8),0),(0,0,u(.016,2.4))),gir=360*f)
    for k,(h,a) in enumerate(((2.3,.030),(2.9,.022),(3.5,.012))): q[f'gir{k+1}']=((4*S(w-h),4*Co(w-h),0),(a*S(w-h),a*Co(w-h),a*S(w-h)*.6+.01))
    for s,l in((1,'E'),(-1,'D')): h=.35*s; q|={'pei'+l:((0,0,2*S(w-1.)),(.006+.008*S(w-1.),-.006*S(w-1.),u(.010,1.2))),'omb'+l:((0,3*S(w-1.1+h),0),(.012*S(w-1.1),0,u(.024,1.2+h))),'bra'+l:((-7+3*S(w-1.5+h),5+2*S(w-1.3),0),(0,0,u(.014,1.9+h))),'ant'+l:((-12+4*S(w-1.9+h),3,0),(0,0,u(.016,2.4+h))),'mao'+l:((4+5*S(w-2.3+h),0,5*S(w-1.7+h)),(0,0,u(.020,2.9+h)))}
    return q
def qcor(f):
    """avanco pesado: inclinado, ombro e braco alternam, cada passada invisivel da um tranco; o redemoinho fica para tras"""
    w=TAU*f; tr_=S(2*w); q=dict(raiz=((15+2.5*S(2*w+.6),3.5*S(w),9*S(w)),(0,-.03,.035*S(2*w)-.02)),abd=((6+2*S(2*w+.2),0,4*S(w-.2)),(0,0,.010*S(2*w-.6))),torso=((9+3*S(2*w-.2),-4*S(w-.2),9*S(w-.3)),(0,0,.018*S(2*w-.9))),cabeca=((-30-4*S(2*w-.7),0,-17*S(w-.3)),(0,-.02,.014*S(2*w-1.3))),cor=((0,0,0),(0,0,.010*S(2*w-1.5))),dor=((8+4*S(2*w-1.2),0,0),(0,.02+.012*S(2*w-1.3),.012*S(2*w-1.))),pon=((10+6*S(2*w-1.5),4*S(w-1.),0),(0,.05,0)),gir=360*f)
    for k,(y,a) in enumerate(((.05,.018),(.12,.024),(.20,.028))): q[f'gir{k+1}']=((-14+4*S(2*w-1.8-k*.5),5*S(w-1.2-k*.4),0),(a*S(w-1.-k*.5),y+.5*a*S(2*w-1.5),.03+.5*a*S(2*w-2.)))
    for s,l in((1,'E'),(-1,'D')):
        v=w+(0 if s>0 else math.pi); q|={'pei'+l:((0,0,0),(.006,0,.010*S(2*w-1.2))),'omb'+l:((-10*S(v),4,0),(0,-.030*S(v),.022*S(2*w-1.1))),'bra'+l:((-22-30*S(v-.15),12,0),(0,0,.012*S(2*w-1.5))),'ant'+l:((-30-16*S(v-.5),2,0),(0,0,.014*S(2*w-1.9))),'mao'+l:((10+14*S(v-.9),0,6*S(v)),(0,0,.018*S(2*w-2.3)))}
    return q
def chave(K_,t):
    from scipy.interpolate import PchipInterpolator
    k=np.array(K_,float); return float(PchipInterpolator(k[:,0],k[:,1])(np.clip(t,k[0,0],k[-1,0])))
def golpe(T=.55,fps=40):
    """junta os punhos, sobe arqueado, segura, e desaba tudo em .27: blocos saltam com o tranco e voltam"""
    K_=dict(raizx=[(0,0),(.06,7),(.17,-9),(.20,-10),(.27,20),(.35,18),(.55,0)],raizY=[(0,0),(.06,.02),(.18,.10),(.27,-.20),(.36,-.18),(.55,0)],raizZ=[(0,0),(.06,-.07),(.18,.13),(.205,.14),(.27,-.20),(.31,-.17),(.37,-.18),(.55,0)],abdx=[(0,0),(.06,5),(.18,-9),(.27,15),(.36,13),(.55,0)],torsox=[(0,0),(.06,9),(.18,-17),(.205,-18),(.27,25),(.36,22),(.55,0)],cabecax=[(0,0),(.06,8),(.18,12),(.27,-32),(.36,-28),(.55,0)],
     ombx=[(0,0),(.06,8),(.18,-34),(.27,-12),(.36,-12),(.55,0)],omby=[(0,0),(.18,8),(.27,-4),(.55,0)],brax=[(0,0),(.06,14),(.17,-126),(.205,-132),(.27,-56),(.36,-58),(.55,0)],bray=[(0,0),(.06,7),(.17,10),(.205,12),(.27,-8),(.36,-7),(.55,0)],braz=[(0,0),(.17,-8),(.205,-10),(.27,-30),(.36,-28),(.55,0)],antz=[(0,0),(.20,-6),(.27,-14),(.36,-12),(.55,0)],antx=[(0,0),(.06,-18),(.17,-34),(.205,-38),(.27,-6),(.36,-8),(.55,0)],anty=[(0,0),(.17,-16),(.27,-12),(.55,0)],maox=[(0,0),(.06,-10),(.18,-26),(.265,14),(.30,6),(.55,0)],
     pul=[(0,0),(.265,0),(.295,1),(.35,.25),(.42,0),(.55,0)],ponx=[(0,0),(.18,16),(.27,-22),(.36,-10),(.55,0)],gir=[(0,0),(.18,70),(.27,190),(.55,360)]); L=[]; b=qpar(0)
    for i in range(int(round(T*fps))+1):
        t=i/fps; k=lambda n:chave(K_[n],t) if n in K_ else 0.; q={}; pu=k('pul')
        for o in OSSOS:
            r,d=b[o]; n=o[:-1] if o[-1] in 'ED' else o; r=(r[0]+k(n+'x'),r[1]+k(n+'y'),r[2]+k(n+'z')); d=A(*d)+A(0,k(n+'Y'),k(n+'Z')); c=un(A(*CE[o])-A(0,0,1.1)) if o not in('raiz',) else A(0,0,0); c=c*A(1 if o[-1]!='D' else -1,1,1); d=d+c*pu*(.055 if n in('omb','pei','dor','cabeca') else .022)
            if o[:3]=='gir': e=int(o[3]); d=d+A(0,-k('raizY')*.25*e,-k('raizZ')*.45-.0*e+(.05*pu)); r=(r[0]-k('raizx')*.8,r[1],r[2])
            q[o]=(r,tuple(d))
        q['gir']=k('gir'); L.append(posa(q))
    return L,fps,False
def nasce(T=.6,fps=40):
    """blocos caidos em roda; sobem de baixo para cima rodando, encaixam num estalo, o nucleo acende por ultimo"""
    from scipy.spatial.transform import Rotation as Ro,Slerp
    F=posa(qpar(0)); g=np.random.default_rng(6); O=dict(gir3=(0,.0),gir2=(0,.02),gir1=(0,.04),pon=(0,.05),raiz=(0,.07),abd=(0,.10),torso=(0,.13),peiE=(0,.17),peiD=(0,.17),dor=(0,.19),ombE=(0,.18),ombD=(0,.20),braE=(0,.20),braD=(0,.22),antE=(0,.215),antD=(0,.235),maoE=(0,.225),maoD=(0,.245),cabeca=(0,.245),cor=(0,.24)); P=dict(raiz=(.10,-.42,.07,55),abd=(-.30,-.46,.09,70),torso=(.02,.10,.20,24),cabeca=(-.10,-.62,.10,80),peiE=(.36,-.34,.09,80),peiD=(-.42,-.12,.09,-75),dor=(.05,.50,.12,60),cor=(0,-.25,.10,90),pon=(.28,.38,.07,95),ombE=(.58,.22,.16,40),ombD=(-.55,.30,.16,-40),braE=(.50,-.10,.09,85),braD=(-.62,.05,.09,-85),antE=(.74,-.06,.12,65),antD=(-.34,.56,.12,-65),maoE=(.50,-.52,.16,35),maoD=(-.60,-.38,.16,-35),gir1=(0,.0,.10,0),gir2=(0,.0,.07,0),gir3=(0,.0,.05,0)); L=[]; X={}; SOBE=dict(raiz=0.056,abd=0.074,torso=0.079,cabeca=0.125,peiE=0.043,peiD=0.062,dor=0.084,pon=0.036,gir1=0.013,gir2=0.041,gir3=0.05,ombE=0.059,braE=0.022,antE=0.036,maoE=0.029,ombD=0.062,braD=0.018,antD=0.051,maoD=0.082); P={k:(v[0],v[1],v[2]+SOBE.get(k,0),v[3]) for k,v in P.items()}      # SOBE: cada bloco pousa na terra
    for b in OSSOS: e=un(A(g.normal(),g.normal(),.3*g.normal())); X[b]=Ro.from_rotvec(e*rad(P[b][3]))*Ro.from_matrix(F[b][:3,:3]) if P[b][3] else Ro.from_matrix(F[b][:3,:3])
    for i in range(int(round(T*fps))+1):
        t=i/fps; B={}
        for b in OSSOS:
            v=np.clip((t-O[b][1])/.235,0,1); u=sm(v)**1.0; u=u+.10*S(math.pi*np.clip((v-.72)/.28,0,1))*(v<1); c1=(F[b]@A(*CE[b],1))[:3]; c0=A(*P[b][:3]); hv=S(math.pi*min(1,v)); rad_=(c0*(1-u)+c1*u)+A(0,0,.10*hv); R=Slerp([0,1],Ro.concatenate([X[b],Ro.from_matrix(F[b][:3,:3])]))([min(1,u)])[0].as_matrix()
            pu=S(math.pi*np.clip((t-.49)/.10,0,1)); rad_=rad_+un(c1-A(0,0,1.1))*.030*pu*(b[:3]!='gir')
            if b[:3]=='gir': R=R@rz(-360*(t/T)*(1 if b!='gir2' else -1))[:3,:3]
            M=np.eye(4); M[:3,:3]=R; M[:3,3]=rad_-R@A(*CE[b]); B[b]=M
        L.append(B)
    return L,fps,False
def clipes():
    C={}; n=36; C['parado']=([posa(qpar(i/n)) for i in range(n)],15,True); n=28; C['correr']=([posa(qcor(i/n)) for i in range(n)],40,True); C['g1']=golpe(); C['nasce']=nasce(); return C
SK=list(C_)
if __name__=='__main__':
    a=sys.argv[1:] or ['malha','poses']
    if 'poses' in a: fera.poses('f_elem',J,PAI,clipes())
    for k in SK:
        if 'malha' in a or k in a: faz(k)
    fera.testa('f_elem',[k for k in SK if os.path.exists(fera.AQ+k+'.h3')],('parado','correr','g1','nasce'))
