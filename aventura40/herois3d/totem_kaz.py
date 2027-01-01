"""TOTEM ANCESTRAL da Kazhra. python3 totem_kaz.py [malha|poses|<skin>]. Tres cabecas entalhadas (lobo, urso, ave de asas de tabua), pedras na base, chama-espirito no topo.
Frente=-y, metros. Poses: f_totem. Malhas: tkz0 tkz1 tkzr tkzc tkze tkzl tkzh (OP diz o que cada skin tem)."""
import os,sys,math,numpy as np
AQ=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[AQ,'/home/claude/mont6']
from base6 import Pecas,grade,tubo,caixa6,rx,ry,rz,tr,em,A,TAU,rad,sm
import fera
S,Co=math.sin,math.cos; un=lambda v:np.asarray(v,float)/max(np.linalg.norm(v),1e-9); CO={'corpo':1.}
OSSOS=['corpo','asaE','asaD','penaE','penaD','chama','chamaT','pedF','pedT','pedE','pedD']
J=dict(corpo=(0,0,0),asaE=(.19,.03,.50),asaD=(-.19,.03,.50),penaE=(.262,-.09,1.085),penaD=(-.262,-.09,1.085),chama=(0,.03,1.50),chamaT=(0,.03,1.68),pedF=(0,-.34,0),pedT=(0,.34,0),pedE=(.34,0,0),pedD=(-.34,0,0))
PAI=dict(corpo=None,asaE='corpo',asaD='corpo',penaE='corpo',penaD='corpo',chama='corpo',chamaT='chama',pedF='corpo',pedT='corpo',pedE='corpo',pedD='corpo')
class T(Pecas):
    def __init__(s): super().__init__(None); s.g=np.random.default_rng(4)
    def q(s,V,F,cl,W=CO,tom=None,v=.05): s.poe(V,F,cl,W,tom if tom is not None else [1+v*(s.g.random()*2-1) for _ in F])
# ---------------------------------------------------------------- pecas
def oct(z,x,yf,yb,ch=.34,cx=0.,cy=0.):
    """contorno de 8 lados: meia largura x, frente yf, costas yb"""
    a=1-ch; return np.array([(cx+u,cy+v,z) for u,v in((-x*a,-yf),(x*a,-yf),(x,-yf*a),(x,yb*a),(x*a,yb),(-x*a,yb),(-x,yb*a),(-x,-yf*a))])
def octp(z,R,u,ch=.34):
    """ponto e normal do contorno de 8 lados no angulo u (0 = frente)"""
    Q=oct(z,R,R,R,ch)[:,:2]; d=np.array([S(u),-Co(u)]); best=None
    for i in range(8):
        a,b=Q[i],Q[(i+1)%8]; e=b-a; den=d[0]*e[1]-d[1]*e[0]
        if abs(den)<1e-9: continue
        t=(a[0]*e[1]-a[1]*e[0])/den; k=(a[0]*d[1]-a[1]*d[0])/den
        if t>0 and -1e-6<=k<=1+1e-6: best=(t,(e[1],-e[0]))
    return A(*(d*best[0]),z),best[1]
def pilha(p,R,cl,W=CO,tampas=1,**k):
    V,F=grade(R,1); n=len(R[0]); m=len(R); F=F+([tuple(range(n)),tuple((m-1)*n+i for i in range(n))] if tampas else []); p.q(V,F,cl if isinstance(cl,str) else [c for c in cl for _ in range(n)]+[cl[0],cl[-1]][:2*tampas],W,**k)
def barra(p,P,w,h,cl,up=(0,0,1),W=CO,ch=.3,**k):
    """viga chanfrada ao longo de P; w = meia largura, h = meia altura (na direcao up)"""
    P=np.asarray(P,float); m=len(P); w=np.broadcast_to(w,(m,)); h=np.broadcast_to(h,(m,)); D=np.gradient(P,axis=0); R=[]; a=1-ch
    for i in range(m): d=un(D[i]); u=un(np.asarray(up,float)-d*(np.asarray(up,float)@d)); l=np.cross(d,u); R.append([P[i]+l*w[i]*x+u*h[i]*y for x,y in((-a,-1),(a,-1),(1,-a),(1,a),(a,1),(-a,1),(-1,a),(-1,-a))])
    pilha(p,R,cl,W,**k)
def laje(p,f,o,n,up,e,cl,W=CO,bord=None,be=.78,**k):
    """placa recortada: contorno f=[(x,y)], normal n, espessura e; bord = cor da moldura (miolo afundado)"""
    o,n=np.asarray(o,float),un(n); up=np.asarray(up,float); up=un(up-n*(up@n)); l=np.cross(up,n); q=lambda K,h:np.array([o+l*x*K+up*y*K+n*h for x,y in f]); m=len(f); R=[q(1,-e),q(1,e*.6),q(.93,e)]
    if bord: R+=[q(be,e),q(be*.97,e*.55)]
    V,F=grade(R,1); F+=[tuple(range(m)),tuple((len(R)-1)*m+i for i in range(m))]; c=([bord]*(4*m) if bord else [cl]*(2*m))+[bord or cl,cl]; p.q(V,F,c,W,**k)
def pint(p,f,o,n,up,cl,W=CO,off=.004): o,n=np.asarray(o,float),un(n); up=np.asarray(up,float); up=un(up-n*(up@n)); l=np.cross(up,n); p.q([o+l*x+up*y+n*off for x,y in f],[tuple(range(len(f)))],cl,W,v=0)
def cone(p,a,b,r,cl,W=CO,n=5,c=None,pt=.05):
    """chifre, presa, espinho: a base, b ponta, c ponto de curva"""
    a,b=A(*a),A(*b); c=(a+b)/2 if c is None else A(*c); k=3 if np.allclose(c,(a+b)/2) else 6; t=np.linspace(0,1,k)[:,None]; V,F=tubo(a*(1-t)**2+2*c*t*(1-t)+b*t*t,r*(1-np.linspace(0,1,k)*(1-pt)),n); p.q(V,F,cl,W,v=.07)
def pedra(p,o,r,cl,W,seed,alto=1.):
    from scipy.spatial import ConvexHull
    g=np.random.default_rng(seed); P=g.normal(size=(13,3)); P/=np.linalg.norm(P,axis=1,keepdims=True); P=P*A(*r)*(.88+.24*g.random((13,1)))+A(*o); P[:,2]=np.maximum(P[:,2],0); h=ConvexHull(P); ix={v:i for i,v in enumerate(h.vertices)}; V=P[h.vertices]; p.q(V,[tuple(ix[v] for v in f) for f in h.simplices],cl,W,v=.08)
def corda(p,z,x,y,r,cl,ch=.34,nos=1,cy=0.,W=CO):
    Q=oct(z,x,y,y,ch,0,cy); V,F=tubo(np.array([q+A(0,0,.006*(-1)**i) for i,q in enumerate(Q)]),r,5,1); p.q(V,F,cl,W,[1.06 if (i//5+i)%2 else .88 for i in range(len(F))])
def pena(p,o,L,w,c1,c2,W,d=(0,0,-1),n=(0,-1,0)):
    """pena de duas aguas, ponta colorida"""
    o=A(*o); d=un(d); n=un(n); l=np.cross(n,d); R=[]
    for t,k in((0,.16),(.18,.8),(.55,1.),(.72,.9),(1.,.06)): c=o+d*L*t; R.append([c-l*w*k,c+n*w*.28,c+l*w*k])
    V,F=grade(R); p.q(V,F,[c1]*4+[c2]*4,W,[1.05,.9]*4)
def conta(p,o,r,cl,W): o=A(*o); V,F=tubo([o+A(0,0,r),o+A(0,0,r*.5),o-A(0,0,r*.5),o-A(0,0,r)],[r*.55,r,r,r*.55],6); p.q(V,F,cl,W)
def pelego(p,z,x,y,L,cl,cy=0.,seed=1,n=15,W=CO,sai=.05,frente=1.):
    """gola de pele: blocos largos em duas filas desencontradas"""
    g=np.random.default_rng(seed)
    for f in(1,0):
        for i in range(n):
            a=TAU*(i+.5*f)/n; d=A(S(a),Co(a),0); k=.82+.36*((i*7+f*3)%5)/4; l=L*k*(1 if f else .68)*(frente if Co(a)<-.5 else 1); q=A(d[0]*x,cy+d[1]*y,z+.018*(1-f)); s=A(Co(a),-S(a),0); w=TAU*(x+y)/2/n*.66; R=[]
            for t,ww,o in((0,.75,-.015),(.30,1.,sai*.9+.016*(1-f)),(.68,.74,sai*1.05+.012*(1-f)),(1.,.05,sai*.75)): c=q+d*o-A(0,0,l*t); R.append([c-s*w*ww-d*.014,c+d*.012,c+s*w*ww-d*.014])
            V,F=grade(R); p.q(V,F,(cl if isinstance(cl,str) else cl[(i+f)%len(cl)]),W,[1.05,.93]*3)
def runa(p,o,n,up,k,t,cl='runa'):
    """runas de traco grosso"""
    R=dict(raio=[((-.2,1),(.25,.2)),((.25,.2),(-.2,-.1)),((-.2,-.1),(.2,-1))],lua=[((.45,.9),(-.35,.4)),((-.35,.4),(-.35,-.4)),((-.35,-.4),(.45,-.9))],olho=[((-.8,0),(0,.5)),((0,.5),(.8,0)),((.8,0),(0,-.5)),((0,-.5),(-.8,0))],seta=[((0,-1),(0,.9)),((-.55,.3),(0,.95)),((.55,.3),(0,.95)),((-.45,-.4),(.45,-.4))],esp=[((.7,-.8),(-.7,-.8)),((-.7,-.8),(-.7,.8)),((-.7,.8),(.7,.8)),((.7,.8),(.7,-.15)),((.7,-.15),(-.1,-.15)),((-.1,-.15),(-.1,.25))])[t]; n=un(n); up=np.asarray(up,float); up=un(up-n*(up@n)); l=np.cross(up,n); o=A(*o)
    for a,b in R: a,b=[o+l*x*k+up*y*k for x,y in(a,b)]; d=un(b-a); s=np.cross(n,d)*k*.15; a=a-d*k*.10; b=b+d*k*.10; p.q([a-s+n*.005,b-s+n*.005,b+s+n*.005,a+s+n*.005],[(0,1,2,3)],cl,CO,v=0)
# ---------------------------------------------------------------- cabecas
def olhos(p,z,y,x,w,h,gi,n=(.38,-1,.10),cv='fundo'):
    for s in(-1,1):
        N=A(s*n[0],n[1],n[2]); o=A(s*x,-y,z); f=[(-w,-h*.2),(-w*.2,h*.75),(w,h),(w*.9,-h*.3),(w*.1,-h)]; f=[(s*a,b+a*gi) for a,b in f]; pint(p,[(a*1.42,b*1.5) for a,b in f],o,N,(0,0,1),cv,off=.004); pint(p,f,o,N,(0,0,1),'olho',off=.010)
def boca(p,y0,y1,z,w0,w1,hs,hi,ab,cs,ci,nariz='nariz',topo=.0):
    """focinho: maxilar de cima, queixo e vao escuro com presas"""
    barra(p,[(0,-y0,z+hs+topo),(0,-(y0*.45+y1*.55),z+hs+topo*.35),(0,-y1,z+hs*.85)],[w0,(w0+w1)/2*1.02,w1],[hs*1.15,hs,hs*.78],cs,ch=.36); barra(p,[(0,-y0,z-ab-hi),(0,-y1+.035,z-ab-hi*.75)],[w0*.92,w1*.86],[hi,hi*.72],ci,ch=.34); V,F=caixa6((0,-(y0+y1)/2+.03,z-ab/2),(w1*.80,0,0),(0,(y1-y0)/2-.01,0),(0,0,ab*.62)); p.q(V,F,'goela',CO); barra(p,[(0,-y1+.030,z+hs*1.35),(0,-y1-.016,z+hs*1.15)],[w1*.66,w1*.52],[hs*.50,hs*.38],nariz,ch=.3)
def lobo(p,o):
    R=[oct(1.085,.185,.185,.185),oct(1.13,.215,.215,.215),oct(1.26,.232,.232,.228),oct(1.38,.222,.215,.222),oct(1.46,.180,.160,.190),oct(1.50,.120,.09,.135)]; pilha(p,R,['mad2','mad','mad','mad','topo'],tampas=1)
    boca(p,.18,.455,1.225,.118,.080,.052,.030,.052,'foc','mad',topo=.022)
    for s in(-1,1):
        for y,l,r in((.425,.060,.017),(.355,.032,.012),(.300,.032,.012)): cone(p,(s*.066,-y,1.232),(s*.068,-y-.004,1.232-l),r,'osso',pt=.1)
        cone(p,(s*.056,-.385,1.168),(s*.058,-.388,1.216),.013,'osso',pt=.1)
        # testa em v, pintada
        barra(p,[(s*.018,-.238,1.305),(s*.120,-.236,1.358),(s*.222,-.150,1.412)],[.030,.034,.022],[.024,.030,.018],'tinta',up=(0,-.25,1))
        # bochechas entalhadas em tres cunhas
        for z0,x,dz,w in((1.335,.300,.045,.040),(1.255,.315,-.010,.044),(1.175,.285,-.065,.040)): barra(p,[(s*.185,-.10,z0),(s*.255,-.060,z0+dz*.3),(s*x,.020,z0+dz)],[.060,.046,.006],[w,w*.8,.006],'mad' if w<.044 else 'mad3',up=(0,0,1),W=CO)
        # orelhas
        b=A(s*.135,.015,1.435); t=A(s*.185,.030,1.655); R=[[b+A(x*.078,y*.050,0) for x,y in((-1,-.7),(1,-.7),(1.05,.5),(0,1.1),(-1.05,.5))],[b*.5+t*.5+A(x*.056,y*.040,0) for x,y in((-1,-.7),(1,-.7),(1.05,.5),(0,1.1),(-1.05,.5))],[t+A(x*.008,y*.010,0) for x,y in((-1,-.7),(1,-.7),(1.05,.5),(0,1.1),(-1.05,.5))]]; pilha(p,R,['mad','tinta2']); q=[b+A(-.046,-.038,.03),b+A(.046,-.038,.03),b*.35+t*.65+A(0,-.032,0)]; p.q(q,[(0,1,2)],'fundo',v=0)
    olhos(p,1.292,.250,.128,.060,.031,.42,(.38,-1,.12))
    pint(p,[(-.020,-.10),(.020,-.10),(.040,.03),(0,.12),(-.040,.03)],(0,-.300,1.343),(0,-.20,1),(0,1,.2),'tinta2',off=.006)
def urso(p,o):
    R=[oct(.665,.185,.185,.185),oct(.715,.235,.235,.220),oct(.830,.262,.255,.240),oct(.950,.255,.245,.240),oct(1.030,.215,.205,.215),oct(1.065,.185,.185,.185)]; pilha(p,R,['mad3','mad2','mad2','mad2','mad3'],tampas=0)
    boca(p,.215,.400,.825,.125,.108,.054,.032,.072,'foc','mad2',topo=.006)
    for s in(-1,1):
        cone(p,(s*.088,-.375,.832),(s*.090,-.380,.765),.019,'osso',pt=.1); cone(p,(s*.074,-.345,.745),(s*.076,-.350,.800),.016,'osso',pt=.1)
        for x in(.028,): cone(p,(s*x,-.385,.826),(s*x,-.388,.796),.014,'osso',pt=.3)
        barra(p,[(s*.020,-.262,.925),(s*.125,-.264,.962),(s*.235,-.190,.968)],[.030,.036,.026],[.026,.032,.022],'tinta2',up=(0,-.25,1))
        h=[(Co(a)*.072,S(a)*.072) for a in(TAU*(i+.5)/7 for i in range(7))]; laje(p,h,(s*.262,-.015,1.015),(s*.42,-1,.25),(0,0,1),.034,'fundo',bord='mad2',be=.60)
        for i,(dz,l) in enumerate(((.052,.050),(.000,.062),(-.052,.050))): N=A(s*.94,-.34,0); pint(p,[(-l*1.1,-.013),(l,-.017),(l*1.15,.0),(l,.017),(-l*1.1,.013)],A(s*.2535,-.115,.830+dz),(s,-.14,-.02 if dz<0 else .02),(0,0,1),'tinta' if i!=1 else 'tinta3',off=.010)
    olhos(p,.893,.268,.138,.056,.029,.25,(.30,-1,.0))
def ave(p,o):
    R=[oct(.130,.200,.200,.200),oct(.260,.190,.190,.190),oct(.300,.225,.220,.215),oct(.420,.240,.235,.225),oct(.540,.232,.225,.222),oct(.620,.200,.195,.200),oct(.655,.185,.185,.185)]; pilha(p,R,['mad3','mad','mad','mad','mad','mad3'],tampas=0)
    # bico adunco
    P=[(0,-.205,.470),(0,-.320,.474),(0,-.415,.432),(0,-.462,.345),(0,-.452,.285)]; barra(p,P,[.098,.082,.058,.032,.006],[.064,.062,.050,.032,.008],'bico',up=(0,-.3,1),ch=.42); barra(p,[(0,-.205,.380),(0,-.330,.372),(0,-.395,.345)],[.080,.056,.012],[.034,.026,.008],'bico2',ch=.35)
    for s in(-1,1):
        barra(p,[(s*.030,-.238,.560),(s*.140,-.236,.578),(s*.262,-.120,.640)],[.030,.034,.010],[.024,.030,.012],'tinta3',up=(0,-.25,1))
        h=[(Co(a)*.074,S(a)*.074) for a in(TAU*(i+.5)/8 for i in range(8))]; N=(s*.55,-1,0); laje(p,h,(s*.158,-.232,.485),N,(0,0,1),.030,'fundo',bord='tinta',be=.66); pint(p,[(x*.52,y*.52) for x,y in h],A(s*.158,-.232,.485)+un(N)*.018,N,(0,0,1),'olho',off=.004)
        for i in range(3): laje(p,[(-.034,.05),(.034,.05),(.030,-.025),(0,-.065),(-.030,-.025)],(s*(.070+.0*i) if i<1 else s*(.165 if i==1 else .232),-.222 if i<1 else (-.186 if i==1 else -.060),.300),(s*(.0 if i<1 else .8 if i==1 else 1),-1 if i<2 else -.1,-.1),(0,0,1),.012,('tinta2','tinta','tinta2')[i])
    # cauda em leque nas costas
    for i,a in enumerate((-32,0,32)): d=A(S(rad(a)),0,-Co(rad(a))); laje(p,[(-.040,.10),(.040,.10),(.052,-.10),(0,-.17),(-.052,-.10)],A(0,.232,.500)+d*.13+A(0,.014*(i==1),0),(0,1,.12),-d,.014,'mad2' if i!=1 else 'mad3',bord=None); q=A(0,.232+.014*(i==1),.500)+d*.13; pint(p,[(-.049,-.055),(.049,-.055),(.052,-.10),(0,-.168),(-.052,-.10)],q,(0,1,.12),-d,'tinta' if i==1 else 'tinta2',off=.016)
def asas(p,o):
    n=o.get('penas',5)
    for s,l in((1,'E'),(-1,'D')):
        W={'asa'+l:1.}; b=A(s*.205,.030,.500); W0={'asa'+l:1.}
        for i in range(n):
            u=i/(n-1); a=rad(58-74*u); L=.56-.20*u; d=A(s*Co(a),.10-.05*u,S(a)); y=.030+.022*(n-1-i)/n*1.6-.02; o_=b+A(s*.02,y,.07-.16*u); w=.060-.006*u; f=[(-w*.62,0),(w*.62,0),(w,L*.45),(w,L*.84),(w*.25,L),(-w*.45,L*.95),(-w,L*.80),(-w,L*.45)]; N=un(A(-s*.10,-1,.18)); laje(p,f,o_,N,d,.014,'mad2' if i%2 else 'mad',W)
            for t0,t1,cl in((.84,1.,'tinta' if i%2==0 else 'tinta2'),(.66,.74,'tinta3')):
                g=[(-w*.99,L*t0),(w*.99,L*t0),(w*.99,L*t1),(-w*.99,L*t1)] if t1<1 else [(-w*.99,L*.80),(w,L*.84),(w*.25,L*.995),(-w*.45,L*.945)]
                for e in(1,-1): pint(p,[(e*x,y) for x,y in g],o_,N*e,d,cl,W,off=.0165)
        barra(p,[b+A(-s*.07,-.005,-.03),b+A(s*.06,-.035,.035),b+A(s*.16,-.030,.135),b+A(s*.235,-.018,.265)],[.050,.056,.046,.018],[.034,.038,.030,.014],'mad3',up=(0,-1,0),W=W); q=b+A(s*.055,-.075,.035); laje(p,[(Co(x)*.036,S(x)*.036) for x in(TAU*(i+.5)/6 for i in range(6))],q,(s*.1,-1,.1),(0,0,1),.012,'runa' if o.get('runas') else 'tinta',W,bord=o.get('friso','corda'),be=.62)
def chama(p,o):
    k=o.get('fogo',1.); c=A(0,.03,1.50); R=[oct(z,x,x,x,.34,0,.03) for z,x in((1.475,.100),(1.500,.128),(1.545,.140),(1.545,.112),(1.515,.085))]; pilha(p,R,[o.get('friso','pedra')]*3+['fundo'])
    def lin(b,H,r,cl,dx=0,dy=0,n=6,tor=50,ba=0.):
        R=[];w=[]
        for t,x in((0,.55),(.16,.95),(.34,1.),(.56,.70),(.78,.36),(1.,.02)): a0=rad(tor)*t; q=b+A(dx*t*t+.030*S(t*5+ba)*k,dy*t*t,H*t); R.append([q+A(S(a0+TAU*i/n),Co(a0+TAU*i/n),0)*r*x for i in range(n)]); w+=[float(sm((q[2]-1.56)/.20))]*n
        V,F=grade(R,1); w=np.array(w); p.q(V,F,cl,{'chama':1-w,'chamaT':w},v=0)
    lin(c+A(0,0,.01),.42*k,.098*k,['fogo2']*6+['fogo2']*6+['fogo1']*6+['fogo1']*6+['fogo1']*6); lin(c+A(0,-.060*k,.02),.26*k,.056*k,'fogo3',0,.02,5,40,1.)
    for s in(-1,1): lin(c+A(s*.068*k,0,.0),.25*k,.052*k,'fogo1' if s>0 else 'fogo2',s*.045*k,0,5,-60*s,s)
def base(p,o):
    cs=('ped','ped2','ped'); g=np.random.default_rng(11)
    for i in range(10):
        a=TAU*(i+.3*g.random())/10; r=.315+.03*g.random(); k=(1.,.78,1.18,.86,1.05)[i%5]; x,y=S(a)*r,-Co(a)*r; W={('pedF' if y<-.2 else 'pedT' if y>.2 else 'pedE' if x>0 else 'pedD'):1.}; pedra(p,(x,y,.060*k),(.120*k,.110*k,.125*k),cs[i%3],W,i+3)
        if i%2==0: a+=.33; r=.43; pedra(p,(S(a)*r,-Co(a)*r,.02),(.075,.065,.060),cs[(i//2)%2],W,i+40)
    for i in range(6): a=TAU*(i+.5)/6; pedra(p,(S(a)*.20,-Co(a)*.20,.13),(.105,.10,.100),'ped2' if i%2 else 'ped',CO,i+20)
def enfeites(p,o):
    fr=o.get('friso'); m=o.get('metal')
    # amarras entre as cabecas
    for z in((.660,1.075)):
        if fr and m: pilha(p,[oct(z-.030,.200,.200,.200),oct(z-.026,.218,.218,.218),oct(z+.026,.218,.218,.218),oct(z+.030,.200,.200,.200)],fr); [cone(p,(S(a)*.205,-Co(a)*.205,z),(S(a)*.232,-Co(a)*.232,z),.016,fr,n=6,pt=.6) for a in(TAU*i/8 for i in range(8))]
        else: corda(p,z-.014,.205,.205,.019,'corda'); corda(p,z+.018,.205,.205,.019,'corda')
    # penas e contas penduradas do lado
    for s,l in((1,'E'),(-1,'D')):
        j=A(*J['pena'+l]); W={'pena'+l:1.}; barra(p,[(s*.19,-.07,1.085),(s*.275,-.095,1.088)],[.016,.014],[.016,.014],fr or 'corda',W=CO); c=('tinta','tinta2')
        for i,(dx,dy,L) in enumerate(((0,.0,.27),(-.038,.030,.21),(.034,.036,.19))[:o.get('npena',3)]):
            q=j+A(s*dx,dy,-.01); V,F=tubo([q,q-A(0,0,.075)],.007,4); p.q(V,F,'corda',W); conta(p,q-A(0,0,.055),.020,'conta' if i!=1 else 'osso',W); pena(p,q-A(0,0,.070),L,.040,'pena',c[i%2],W,d=(s*.10,.02*i,-1),n=(s*.45,-1,0))
    for i,(x,L) in enumerate(((-.060,.05),(0,.075),(.060,.05))): z=1.050-.010*(i==1); cone(p,(x,-.215,z),(x*1.05,-.242,z-L),.017,'osso',pt=.05,n=5)     # colar de presas sob o lobo
    # costas: runas acesas / pintura
    for z,y,t in((1.27,.229,o.get('rc','raio')),(.86,.241,'olho')): runa(p,(0,y,z),(0,1,0),(0,0,1),.095,t,'runa' if o.get('runas') else 'tinta') if not(o.get('crista') and z>1) else 0
    for z,R_,cl,h in((1.392,.224,'tinta',.040),(.745,.238,'tinta3',.036),(.345,.229,'tinta2',.036)):   # friso pintado de dentes, lados e costas
        for a in range(75,300,15):
            for i in(0,):
                u=rad(a); q=octp(z,R_,u); n=un(A(*q[1],0)); pint(p,[(-.026,-h*.6),(.026,-h*.6),(0,h)],q[0],n,(0,0,1),cl,off=.007)
    if o.get('runas'):
        for s in(-1,1): runa(p,(s*.262,.06,.86),(s,0,.0),(0,0,1),.055,'esp')
    if o.get('crista'):           # crista de tabuas na nuca do lobo
        for i in range(4): z=1.46-.085*i; laje(p,[(-.045,0),(.045,0),(.030,.10),(0,.15),(-.030,.10)],(0,.20+.012*i,z-.03),(0,1,1.1),(0,1,-.35),.013,('tinta','tinta2')[i%2])
    if o.get('placas'):           # ombreiras de pedra com runa (xama)
        for s in(-1,1): N=un(A(s*.86,-.30,.38)); q=A(s*.262,.03,.965); laje(p,[(-.085,-.06),(-.070,.05),(0,.085),(.070,.05),(.085,-.06),(0,-.095)],q,N,(0,0,1),.022,o['placas'],bord=fr,be=.80); runa(p,q+N*.016,N,(0,0,1),.038,'esp'); [cone(p,q+A(s*.02,y,.02),q+A(s*.105,y*1.9,.115),.020,'osso',c=q+A(s*.10,y*1.6,.03)) for y in(-.055,.055)]
    if o.get('pano'):             # faixa pendurada na frente-lado e nas costas
        for x,y,n,L in((-.155,-.245,(-.35,-1,0),.30),(.155,-.245,(.35,-1,0),.25)) if 0 else ((0,.245,(0,1,0),.34),):
            laje(p,[(-.085,.0),(.085,.0),(.090,-L*.75),(0,-L),(-.090,-L*.75)],(x,y+.012,.655),n,(0,0,1),.010,o['pano'],bord=fr or 'corda',be=.80)
    if o.get('pele'): pelego(p,1.100,.205,.205,.165,o['pele'],seed=2,sai=.080,frente=.60)
    if o.get('pele2'): pelego(p,.665,.205,.205,.120,o['pele2'],seed=5,sai=.058,n=14,frente=.6)
    if o.get('chifre'):           # rino
        cone(p,(0,-.395,1.300),(0,-.560,1.590),.052,'chif',n=7,c=(0,-.540,1.380),pt=.03); cone(p,(0,-.285,1.355),(0,-.325,1.480),.036,'chif',n=6,c=(0,-.330,1.400),pt=.05); [cone(p,(s*.215,-.05,1.395),(s*.300,-.15,1.600),.032,'chif',n=6,c=(s*.345,-.05,1.440)) for s in()]
        for s in(-1,1): cone(p,(s*.235,-.10,.770),(s*.330,-.370,.900),.045,'chif',n=6,c=(s*.440,-.170,.740),pt=.04); corda(p,0,.001,.001,.0005,'corda') if 0 else None
        laje(p,[(-.085,-.05),(-.060,.06),(0,.085),(.060,.06),(.085,-.05),(0,-.07)],(0,-.222,1.385),(0,-1,.75),(0,0,1),.016,'ferro',bord='ferro2',be=.82)
    if o.get('espinhos'):
        for s in(-1,1):
            for q,d,r in(((.215,.02,.985),(.14,.0,.10),.034),((.250,.02,.845),(.13,.0,.03),.030),((.215,.05,1.40),(.10,.03,.09),.028)): a=A(s*q[0],q[1],q[2]); cone(p,a,a+A(s*d[0],d[1],d[2]),r,'ferro',n=6); V,F=tubo([a-A(s*.01,0,0),a+A(s*.022,0,.008)],r*1.45,7); p.q(V,F,fr)
    if o.get('mascara'):          # placas de metal na testa do lobo e do urso
        M=o['mascara']
        for z,y,k in((1.385,.222,1.),(.985,.246,1.05)): laje(p,[(-.090*k,.045),(0,.070*k),(.090*k,.045),(.062*k,-.018),(.030,-.030),(0,-.098*k),(-.030,-.030),(-.062*k,-.018)],(0,-y-.016,z),(0,-1,.42),(0,0,1),.018,M,bord=fr,be=.80); q=A(0,-y-.016,z+.012)+un(A(0,-1,.42))*.014; pint(p,[(0,.030),(.019,0),(0,-.034),(-.019,0)],q,(0,-1,.42),(0,0,1),'runa',off=.006)
    if o.get('lua'):              # lua crescente de ouro atras da chama, estrelas
        f=[(Co(a)*.255,S(a)*.255) for a in np.radians(np.linspace(152,388,13))]+[(Co(a)*.205,S(a)*.205+.075) for a in np.radians(np.linspace(372,168,11))]; p_=A(0,.120,1.735)
        V=[p_+A(x,-.020,y) for x,y in f]+[p_+A(x,.020,y) for x,y in f]; n=len(f); h=n//2; F=[(i,i+1,n+i+1,n+i) for i in range(n-1)]+[(n-1,0,n,2*n-1)]
        for i in range(12):
            a,b=i,i+1; c,d=min(n-1,n-1-round(i*10/12)),max(13,n-1-round((i+1)*10/12)); F+=[(a,b,d,c),(n+a,n+b,n+d,n+c)]
        p.q(V,F,fr); barra(p,[(0,.120,1.42),(0,.120,1.50)],[.04,.030],[.02,.018],fr,up=(0,1,0))
        est=lambda r:[(S(a)*r_,Co(a)*r_) for a,r_ in((TAU*i/8,(r,r*.30,r*.72,r*.30)[i%4]) for i in range(8))]
        for q,n,r in(((0,-.262,1.005),(0,-1,.5),.062),((.262,.02,.86),(1,0,0),.060),((-.262,.02,.86),(-1,0,0),.060),((0,.240,1.02),(0,1,0),.060)): laje(p,est(r),q,n,(0,0,1),.010,'tinta')
    if o.get('ossos'):            # costelas dos lados, cranio de lobo na frente da ave, ossos cruzados atras
        for s in(-1,1):
            for z,L in((.735,.13),(.675,.11)): cone(p,(s*.20,.06,z),(s*.215,-.300+(.13-L),z-.045),.022,'osso',n=5,c=(s*.415,-.10,z+.02),pt=.1)
            a,b=A(s*.17,.262,.640),A(-s*.17,.262,.960); V,F=tubo([a,a*.7+b*.3,a*.3+b*.7,b],[.024,.017,.017,.024],6); p.q(V,F,'osso'); [conta(p,q+A(dx,0,dz),.028,'osso',CO) for q,g in((a,-1),(b,1)) for dx,dz in((.018,.012*g),(-.018,.012*g))]
        for x,L in((-.135,.085),(-.070,.110),(0,.135),(.070,.110),(.135,.085)): y=.262 if abs(x)<.1 else .235; cone(p,(x,-y,1.072),(x*1.04,-y-.030,1.072-L),.026,'osso',n=5,c=(x,-y-.045,1.072-L*.5))
    if o.get('corrente'):
        for s in(-1,1):
            P=[(s*.205*Co(rad(a))*1.16,-.205*S(rad(a))*1.18,.655-.075*S(rad(a)*1)) for a in np.linspace(0,90,7)]
            for i in range(6):
                a,b=A(*P[i]),A(*P[i+1]); d=(b-a)*.62; c=(a+b)/2; u=A(0,0,1) if i%2 else un(np.cross(d,(0,0,1))); Q=[c-d,c-d*.6+u*.020,c+d*.6+u*.020,c+d,c+d*.6-u*.020,c-d*.6-u*.020]; V,F=tubo(Q,.0075,4,1); p.q(V,F,fr)
# ---------------------------------------------------------------- skins: madeira e cores saem da arte de cada uma
AZ=dict(olho=(150,244,255),runa=(110,232,246),fogo1=(84,190,255),fogo2=(60,140,246),fogo3=(214,250,255))
B=dict(osso=(236,222,186),corda=(196,148,92),goela=(52,24,26),fundo=(40,26,28),nariz=(44,32,36),ped=(122,122,134),ped2=(96,96,110),pena=(238,226,202),conta=(40,196,190))
def cor(**k): return {**B,**AZ,**k}
OP=dict(
 tkz0=(dict(penas=4,npena=2,fogo=.80),cor(mad=(164,108,64),mad2=(140,88,52),mad3=(118,72,44),topo=(184,128,80),tinta=(196,66,44),tinta2=(232,160,64),tinta3=(226,208,170),bico=(226,166,72),bico2=(176,112,52),pedra=(122,122,134))),
 tkz1=(dict(runas=1,placas='pedp',friso='ouro',pele2=('pele','peleb'),crista=1,pano='tinta',rc='esp'),cor(mad=(134,80,48),mad2=(112,66,42),mad3=(86,52,38),topo=(156,98,60),tinta=(194,62,38),tinta2=(28,126,106),tinta3=(238,160,66),bico=(232,166,66),bico2=(170,106,46),ouro=(214,152,70),pedp=(84,92,108),pele=(228,202,158),peleb=(204,172,126),runa=(50,234,224),olho=(110,250,240),fogo1=(56,216,214),fogo2=(36,164,186),fogo3=(206,255,248))),
 tkzr=(dict(runas=1,chifre=1,pele=('pele','peleb','pele'),pele2=('pele','peleb'),friso='ferro2',crista=0,rc='lua'),cor(mad=(146,122,104),mad2=(126,102,88),mad3=(100,80,72),topo=(170,146,124),tinta=(190,66,48),tinta2=(216,200,172),tinta3=(176,126,74),bico=(214,190,146),bico2=(160,132,100),ferro=(150,152,160),ferro2=(112,114,126),chif=(226,204,162),pele=(238,228,210),peleb=(206,194,178),runa=(70,232,220),olho=(120,250,240),fogo1=(60,214,208),fogo2=(44,160,176),fogo3=(210,255,248))),
 tkzc=(dict(runas=1,espinhos=1,mascara='negro',friso='ouro',metal=1,corrente=1,pele2=('pele',),rc='seta'),cor(mad=(66,58,66),mad2=(54,48,56),mad3=(42,38,46),topo=(86,76,84),tinta=(186,28,36),tinta2=(232,172,58),tinta3=(124,18,28),bico=(232,172,58),bico2=(170,112,38),ouro=(236,178,62),negro=(50,48,58),ferro=(120,124,140),pele=(226,208,178),conta=(220,36,44),pena=(206,40,44),runa=(255,64,58),olho=(255,84,66),fogo1=(255,122,40),fogo2=(232,48,36),fogo3=(255,226,120),ped=(84,80,92),ped2=(66,62,74),corda=(150,40,42))),
 tkze=(dict(runas=1,lua=1,friso='ouro',metal=1,pele=('pele','peleb'),pano='tinta3',rc='lua',crista=1),cor(mad=(50,76,168),mad2=(40,60,142),mad3=(30,44,112),topo=(70,98,194),tinta=(246,192,70),tinta2=(206,216,244),tinta3=(28,40,104),bico=(246,192,70),bico2=(190,136,48),ouro=(246,190,66),pele=(244,232,214),peleb=(216,200,184),conta=(84,166,255),runa=(255,218,110),olho=(255,232,140),fogo1=(96,166,255),fogo2=(64,104,240),fogo3=(255,240,180),ped=(104,112,150),ped2=(80,88,128),corda=(222,168,66))),
 tkzl=(dict(runas=1,ossos=1,pele=('pele','peleb','pele'),pele2=('pele','peleb'),pano='verde',rc='raio'),cor(mad=(226,214,198),mad2=(200,186,170),mad3=(162,142,126),topo=(240,232,220),tinta=(206,58,42),tinta2=(100,148,88),tinta3=(112,40,52),bico=(168,116,72),bico2=(120,80,54),verde=(104,150,92),pele=(246,242,236),peleb=(214,208,206),osso=(250,240,212),runa=(64,178,240),olho=(70,196,255),nariz=(52,46,52),fogo1=(140,216,255),fogo2=(92,172,246),fogo3=(244,254,255),ped=(140,142,152),ped2=(114,116,128),pedra=(140,142,152))),
 tkzh=(dict(runas=1,espinhos=1,mascara='verm',friso='aco',metal=1,corrente=1,pele=('pele','peleb'),pele2=('pele','peleb'),pano='verm',rc='lua'),cor(mad=(104,72,60),mad2=(88,60,52),mad3=(68,48,44),topo=(126,90,74),tinta=(182,30,42),tinta2=(186,188,200),tinta3=(226,190,136),bico=(178,178,192),bico2=(128,128,142),aco=(180,180,194),ferro=(196,196,208),verm=(166,26,40),pele=(226,196,146),peleb=(196,162,112),olho=(255,214,70),runa=(255,92,74),fogo1=(255,104,66),fogo2=(206,38,48),fogo3=(255,224,150),pena=(214,206,200),ped=(104,102,112),ped2=(82,80,90))))
BR=dict(olho=1.,runa=.95,fogo1=.9,fogo2=.75,fogo3=1.); ME=dict(ouro=.65,aco=.7,ferro=.65,ferro2=.55,negro=.3,verm=.15)
def faz(k):
    o,c=OP[k]; c.setdefault('foc',tuple(min(255,round(x*1.12)) for x in c['topo'])); p=T(); base(p,o); ave(p,o); urso(p,o); lobo(p,o); asas(p,o); enfeites(p,o); chama(p,o); p.fecha(); m=np.array([not x.startswith('fogo') for x in p.C]); F=p.F; p.sombra(n=28,r=.20,piso=.62); M=np.zeros((len(p.V),len(OSSOS))); [M.__setitem__((slice(None),OSSOS.index(b)),p.M[:,j]) for j,b in enumerate(p.ossos)]; p.M=M; p.ossos=OSSOS; return fera.malha(k,p,c,BR,{a:b for a,b in ME.items() if a in c})
# ================================================================= MOVIMENTO
def posa(z=0.,inc=(0,0),asa=0.,ab=0.,pen=((0,0),(0,0)),ch=(0,0,0),ct=(0,0,0),ped=0.,pr=0.):
    O={}; E=lambda b,M:em(J[b],M); C=tr((0,0,z))@rx(inc[0])@ry(inc[1]); O['corpo']=C
    for s,l in((1,'E'),(-1,'D')): O['asa'+l]=C@E('asa'+l,ry(-s*asa)@rz(s*ab)); a,b=pen[0 if s>0 else 1]; O['pena'+l]=C@E('pena'+l,rx(a)@ry(-s*b))
    O['chama']=C@tr((0,0,ch[2]))@E('chama',rx(ch[0])@ry(ch[1])); O['chamaT']=O['chama']@tr((0,0,ct[2]))@E('chamaT',rx(ct[0])@ry(ct[1]))
    for b,d in(('pedF',(0,-1)),('pedT',(0,1)),('pedE',(1,0)),('pedD',(-1,0))): O[b]=tr((d[0]*pr,d[1]*pr,z+ped))@E(b,rx(-d[1]*ped*260)@ry(d[0]*ped*260))
    return O
def clipes():
    C={}; n=36; L=[]
    for i in range(n):
        w=TAU*i/n; L.append(posa(asa=3.2*S(w),ab=2.2*S(w-.6),pen=((7*S(w)+3*S(2*w),5*S(w-.8)),(7*S(w-.9)+3*S(2*w+1),5*S(w-1.9))),ch=(4*S(2*w),6*S(3*w),.008*S(4*w)),ct=(8*S(2*w-1),13*S(3*w-1.1),.022*S(4*w-.8))))
    C['parado']=(L,15,True); L=[]; fps=40; N=18
    for i in range(N+1):
        t=i/fps; q=.15; u=min(1,t/q); z=1.9*(1-u**2.); d=max(0,t-q); e=math.exp(-d*13)*(d>0)*(1-sm((t-.36)/.09)); tre=lambda f,a,ph=0:a*e*S(TAU*f*d+ph); k=sm((t-.17)/.14); bo=.026*S(math.pi*min(1,d/.075)) if 0<d<.075 else 0
        L.append(posa(z=z+bo,inc=(tre(11,6.5),tre(9,5,.8)),asa=(34*(1-u) if 0 else 30*u*(d==0)+(38*math.exp(-d*9)*Co(TAU*6*d))*(d>0)*(1-sm((t-.38)/.07))),pen=((-38*e*Co(TAU*4*d) if d else -52*u,0),)*2 if 1 else 0,ch=(0,0,-.40*(1-k)+.06*S(math.pi*k)),ct=(tre(7,14),tre(6,12),-.06*(1-k)+.05*S(math.pi*k)),ped=.13*S(math.pi*min(1,d/.17)) if d else 0,pr=-.03*(1-sm(d/.17))))
    L[-1]=posa(); C['nasce']=(L,fps,False); return C
SK=list(OP)
if __name__=='__main__':
    a=sys.argv[1:] or ['malha','poses']
    if 'poses' in a: fera.poses('f_totem',J,PAI,clipes())
    for k in SK:
        if 'malha' in a or k in a: faz(k)
    fera.testa('f_totem',[k for k in SK if os.path.exists(fera.AQ+k+'.h3')],('parado','nasce'))
