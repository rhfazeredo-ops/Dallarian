"""PLANTA GUARDIA da Lunara. python3 planta_lun.py [malha|poses|<skin>]. Flor-carnivora: raizes que agarram a terra, caule grosso de espinhos, dois bracos de folha, gola de petalas e boca com dentes de seiva.
Frente=-y, metros (1,0 m). Poses: f_planta. Malhas: lpl0 lple lpll."""
import os,sys,math,numpy as np
AQ=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[AQ,'/home/claude/mont6']
from base6 import Pecas,grade,tubo,rx,ry,rz,tr,em,A,TAU,rad,sm
from totem_kaz import cone,pedra
import fera
S,Co=math.sin,math.cos; un=lambda v:np.asarray(v,float)/max(np.linalg.norm(v),1e-9)
def rot(e,g):
    """giro de g graus em volta do eixo e"""
    e=un(e); c,s=Co(rad(g)),S(rad(g)); K=A((0,-e[2],e[1]),(e[2],0,-e[0]),(-e[1],e[0],0)); M=np.eye(4); M[:3,:3]=np.eye(3)+s*K+(1-c)*K@K; return M
# ---------------------------------------------------------------- medidas
NP=8; NR=7
CAULE=A((0,.035,.02),(0,.085,.17),(0,.105,.33),(0,.070,.48),(0,.036,.585)); RC=(.135,.098,.084,.080,.070); KE=1.05
INC=24.; HC=A(0,-.045,.665); FW=A(0,-Co(rad(INC)),S(rad(INC))); UP=A(0,S(rad(INC)),Co(rad(INC))); EX=A(1,0,0); HK=1.0
h3=lambda x,a,b:HC+EX*x*HK+FW*a*HK+UP*b*HK        # quadro da cabeca: a para a frente, b para cima
rd_=lambda i:(lambda a:EX*S(a)+UP*Co(a))(TAU*i/NP)
ang_r=[TAU*(i+.5)/NR+(.12 if i%2 else -.10) for i in range(NR)]; dr=lambda i:A(S(ang_r[i]),-Co(ang_r[i]),0)
OSSOS=['base','cau1','cau2','cau3','cabeca','cima','baixo','lingua']+[f'pet{i}' for i in range(NP)]+[f'raiz{i}' for i in range(NR)]+[a+l for l in 'ED' for a in('bra','ant','mao')]
J=dict(base=(0,0,0),cau1=CAULE[0],cau2=CAULE[1]*.4+CAULE[2]*.6,cau3=CAULE[3]*.9+CAULE[2]*.1,cabeca=CAULE[4],cima=h3(0,-.085,.0),baixo=h3(0,-.085,.0),lingua=h3(0,-.02,-.05))
PAI=dict(base=None,cau1='base',cau2='cau1',cau3='cau2',cabeca='cau3',cima='cabeca',baixo='cabeca',lingua='baixo')
for i in range(NP): J[f'pet{i}']=h3(0,-.055,0)+rd_(i)*.105; PAI[f'pet{i}']='cabeca'
for i in range(NR): J[f'raiz{i}']=dr(i)*.085+A(0,.01,.085); PAI[f'raiz{i}']='base'
BR_=lambda s:(A(s*.060,.085,.335),A(s*.215,.045,.475),A(s*.335,-.070,.415))
for s,l in((1,'E'),(-1,'D')): J['bra'+l],J['ant'+l],J['mao'+l]=BR_(s); PAI|={'bra'+l:'cau2','ant'+l:'bra'+l,'mao'+l:'ant'+l}
J={k:tuple(np.asarray(v,float)) for k,v in J.items()}
def pcaule(V):
    z=np.asarray(V)[:,2]; e=[J['cau1'][2],J['cau2'][2],J['cau3'][2],J['cabeca'][2]]; b=[sm((z-e[1])/.10+.5),sm((z-e[2])/.09+.5),sm((z-e[3])/.06+.3)]; return {'cau1':1-b[0],'cau2':b[0]*(1-b[1]),'cau3':b[1]*(1-b[2]),'cabeca':b[2]}
class P_(Pecas):
    def __init__(s): super().__init__(None); s.g=np.random.default_rng(8)
    def q(s,V,F,cl,W,tom=None,v=.05): s.poe(V,F,cl,W,tom if tom is not None else [1+v*(s.g.random()*2-1) for _ in F])
# ---------------------------------------------------------------- pecas
def petala(p,o,d,n,l,w,cl,W,arco=.20,cava=.22,pf=((0,.34),(.22,.78),(.50,1.),(.76,.80),(.92,.42),(1.,.05)),borda=None,nerv=None,beira=None):
    """petala ou folha larga: 5 colunas, nervura funda e beira dobrada; cl = (miolo, resto); borda = cor da ponta/beira"""
    o=A(*o); d=un(d); n=un(np.asarray(n,float)-d*(np.asarray(n,float)@d)); s=np.cross(d,n); R=[]
    for t,k in pf: c=o+d*l*t*(1-.10*t)+n*l*(-arco*t*t); R.append([c+s*w*k*x+n*w*k*cava*abs(x)**1.5 for x in(-1,-.55,0,.55,1)])
    V,F=grade(R); m=len(pf)-1; C=[];T=[]
    for i in range(m):
        for j in range(4): C.append((borda if borda and i>=m-1 else (beira or borda) if borda and j in(0,3) and i>=1 else nerv if nerv and i<m-2 and j in(1,2) and i<2 else cl)); T.append((1.06,.96,1.04,.90)[j]*(1.-.03*(i%2)))
    p.q(V,F,C,W,T)
def raizes(p):
    for i in range(NR):
        d=dr(i); l=A(d[1],-d[0],0); W={f'raiz{i}':1.}; k=(1.,.86,1.10,.92,1.05,.88,1.)[i]; o=A(0,.01,0); cur=(.05,-.06,.04,-.05,.06,-.04,.05)[i]
        Q=[o+d*.050+A(0,0,.120),o+d*.135*k+A(0,0,.135)+l*cur*.2,o+d*.225*k+A(0,0,.098)+l*cur*.6,o+d*.315*k+A(0,0,.040)+l*cur*1.1,o+d*.405*k+A(0,0,.004)+l*cur*1.9]; V,F=tubo(Q,[.062,.054,.042,.030,.004],6); p.q(V,F,['raiz2' if j<6 else 'raiz' for j in range(len(F))],W,[1.06 if j%2 else .90 for j in range(len(F))])
        a=Q[2]; b=a+d*.090+l*(-cur)*2.4; b[2]=.003; cone(p,a,b,.026,'raiz2',W,5,c=(a+b)/2+A(0,0,.035))
        if i%2==0: e=Q[1]; cone(p,e,e+d*.01+A(0,0,.058)+l*.02,.014,'espinho',W,5)
    for i in range(9): a=TAU*(i+.2)/9+.2; r=(.27,.34,.22)[i%3]; pedra(p,(S(a)*r,-Co(a)*r,.010),(.050+.018*(i%2),.045,.036+.012*(i%3)),('terra','terra2')[i%2],{'base':1.},i+5)
    pedra(p,(0,.01,.02),(.175,.170,.060),'terra2',{'base':1.},33)
    for i in range(6): a=TAU*(i+.5)/6+.25; d=A(S(a),-Co(a),.42); petala(p,A(0,.01,.060)+d*.07,d,A(-S(a)*.5,Co(a)*.5,1),.255,.070,('folha','folha2','folha3')[i%3],{'base':1.},arco=.42,borda=None,nerv='folha2' if i%3==0 else None)
def caule(p):
    from base6 import curva
    L=curva(np.c_[CAULE,RC],3)[0]; n=8; V,F=tubo(L[:,:3],L[:,3]*np.where(np.arange(len(L))%3==0,1.07,.97),n); C=[('cauleb' if j in(1,2,5,6) else 'caule') for i in range(len(L)-1) for j in range(n)]+['caule','caule']; p.q(V,F,C,pcaule(V),[1.06 if (i+j)%2 else .95 for i in range(len(L)-1) for j in range(n)]+[1,1])
    at=lambda z:np.array([np.interp(z,L[:,2],L[:,i]) for i in(0,1,2,3)])
    for z,a in((.20,20),(.235,-95),(.225,150),(.30,-30),(.315,80),(.345,195),(.40,-85),(.405,35),(.44,130),(.475,-45),(.51,95),(.515,200)):
        c=at(z); d=A(S(rad(a)),-Co(rad(a)),0); b=c[:3]+d*c[3]*.85; W={k:float(v[0]) for k,v in pcaule(b[None]).items()}; cone(p,b,b+d*.062+A(0,0,.030),.021,'espinho',W,5)
    for z,a in((.30,160),(.46,20),(.47,-150)): c=at(z); d=A(S(rad(a)),-Co(rad(a)),.25); W={k:float(v[0]) for k,v in pcaule(c[None,:3]).items()}; petala(p,c[:3]+d*c[3]*.8,d,A(-d[0]*.5,-d[1]*.5,1),.150,.042,'folha3',W,arco=.45)
def bracos(p):
    for s,l in((1,'E'),(-1,'D')):
        a,b,c=BR_(s); Wb=lambda V,A1,A2,j,w:(lambda t:{A1:1-t,A2:t})(sm(((np.asarray(V)-j)@un(w))/.07+.5))
        m=(a+b)/2+A(0,.01,.030); V,F=tubo([a-A(s*.03,0,.01),m,b,(b+c)/2+A(s*.012,0,.018),c],[.044,.037,.038,.031,.030],6); W=Wb(V,'bra'+l,'ant'+l,b,c-a); p.q(V,F,'caule',W,[1.05 if j%2 else .93 for j in range(len(F))])
        for q,d,w in((m,(s*.2,.3,1),'bra'),(b,(s*1,.4,.7),'ant'),((b+c)/2,(s*1,.5,.5),'ant')): d=un(d); cone(p,q+d*.022,q+d*.082,.018,'espinho',{w+l:1.},5)
        # folha-mao: palma larga em concha, duas folhas menores por tras e tres garras de seiva
        W={'mao'+l:1.}; d=un(A(s*.52,-.80,-.02)); n=un(A(-s*.22,.10,1.)); o=c-d*.025; petala(p,o,d,n,.300,.105,'folha',W,arco=.16,cava=.30,borda='folha3',nerv='miolo')
        x=np.cross(d,n)
        for k in(-1,1): petala(p,o,d*.62+x*k*.75,n,.185,.055,'folha2',W,arco=.22,cava=.30,borda='folha')
        for k,t in((-1,.30),(1,.30),(-1,.62),(1,.62)): q=o+d*.300*t*.95+x*k*.100*(.96 if t<.5 else .88)+n*.018; cone(p,q-x*k*.02,q+x*k*.038+d*.030+n*.014,.013,'espinho',W,5)
PF=((0,.36),(.20,.80),(.42,1.),(.66,.82),(.86,.40),(1.,.02))
def cabeca(p):
    K={'cabeca':1.}
    # calice verde atras, ligando no caule
    R=[[h3(S(x)*r,a,Co(x)*r) for x in(TAU*(j+.5)/10 for j in range(10))] for a,r in((-.195,.060),(-.165,.110),(-.105,.140),(-.060,.118))]; V,F=grade(R,1); F+=[tuple(range(10))]; p.q(V,F,['caule']*10+['folha2']*20+['caule'],K,[1.05 if j%2 else .92 for j in range(31)])
    for i in range(6): a=TAU*(i+.5)/6; d=EX*S(a)+UP*Co(a); petala(p,h3(0,-.150,0)+d*.085,d*.75+FW*.35,d*.4-FW,.185,.058,('folha','folha3')[i%2],K,arco=-.10,cava=.15)
    # gola: oito petalas grandes e oito escuras no vao
    for i in range(NP):
        W={f'pet{i}':1.}; d=rd_(i); b=1.-.16*(Co(TAU*i/NP)<-.3); d2=un(rd_(i)+rd_(i+1)); o=h3(0,-.055,0); petala(p,o+d*.070,d-FW*.10,FW,.350*b,.120,'pet',W,arco=.16,cava=.24,pf=PF,borda='petb',beira='petl',nerv='miolo'); petala(p,o+d2*.085-FW*.022,d2-FW*.16,FW,.300*b,.092,'pet2',W,arco=.10,cava=.15,pf=PF,borda='pet2b')
    # miolo dourado em volta da boca
    R=[[h3(S(x)*r,a,Co(x)*r) for x in(TAU*(j+.5)/12 for j in range(12))] for a,r in((-.070,.155),(-.030,.160),(-.005,.135),(-.030,.110))]; V,F=grade(R,1); p.q(V,F,'miolo',K,[(1.06,.90)[j%2] for j in range(len(F))])
    # queixadas: conchas em arco, com labio dourado, papo escuro por dentro
    ST=((-.075,.120,.120),(-.020,.148,.148),(.055,.150,.146),(.120,.126,.118),(.172,.086,.080),(.205,.036,.040))
    for nm,sg,hh in(('cima',1,1.),('baixo',-1,.74)):
        W={nm:1.}; n=8; E_=[[h3(w*Co(math.pi*j/n),a,sg*(h*hh*S(math.pi*j/n)+.004)) for j in range(n+1)] for a,w,h in ST]; I_=[[h3(w*.84*Co(math.pi*j/n),a-.006,sg*(h*hh*.82*S(math.pi*j/n)+.004)) for j in range(n+1)] for a,w,h in ST]
        V,F=grade(E_); F.append(tuple(5*(n+1)+j for j in range(n+1))); p.q(V,F,[('labio' if j in(0,n-1) else 'boca2' if j in(3,4) and sg>0 else 'boca') for i in range(5) for j in range(n)]+['labio'],W,[(1.07,.94)[(i+j)%2] for i in range(5) for j in range(n)]+[1.])
        V,F=grade(I_); F.append(tuple(5*(n+1)+j for j in range(n+1))); p.q(V,F,'goela',W,v=.03)
        for s in(0,n):    # beira do labio
            V,F=grade([[E_[i][s]+UP*sg*.012+(E_[i][s]-HC)*.005,E_[i][s]-UP*sg*.004+(E_[i][s]-HC)*.050,I_[i][s]-UP*sg*.004] for i in range(6)]); p.q(V,F,'labio',W)
        for s in(-1,1):   # dentes de seiva, tortos para a frente
            for i,(a,w,l) in enumerate(((.168,.078,.062),(.128,.112,.075 if sg<0 else .056),(.078,.134,.052),(.030,.140,.046),(-.016,.137,.036))):
                if sg<0: a-=.018
                q=h3(s*w*.93,a,sg*.012); cone(p,q,q-UP*sg*l+FW*.014-EX*s*.010,.0165,'seiva',W,5,c=q-UP*sg*l*.55+FW*.000+EX*s*.010,pt=.04)
        q=h3(0,.196,sg*.014); cone(p,q,q-UP*sg*.056+FW*.006,.0165,'seiva',W,5)
    for x,a,b,r in((0,.065,.147,.026),(.062,.020,.134,.019),(-.062,.020,.134,.019),(.050,.105,.100,.014),(-.050,.105,.100,.014)):   # pintas que brilham no alto
        o=h3(x,a,b); n=un(o-h3(0,a-.03,-.02)); t=un(np.cross(n,EX)); w=np.cross(n,t); V=[o+n*.003+(t*S(k)+w*Co(k))*r for k in(TAU*j/6 for j in range(6))]+[o+n*(.006+r*.5)]; p.q(V,[(j,(j+1)%6,6) for j in range(6)],'pinta',{'cima':1.})
    R=[[h3(S(x)*r_,a,Co(x)*r_) for x in(TAU*(j+.5)/10 for j in range(10))] for a,r_ in((-.045,.128),(-.060,.060))]; V,F=grade(R,1); F.append(tuple(10+j for j in range(10))); p.q(V,F,'goela',K,v=.03)
    # olho de brilho la dentro: bola e pupila em fenda
    o=h3(0,.005,.006); R=[[o+FW*a+(EX*S(x)+UP*Co(x))*r for x in(TAU*(j+.5)/8 for j in range(8))] for a,r in((-.03,.050),(.018,.056),(.042,.040),(.054,.018))]; V,F=grade(R,1); F.append(tuple(24+j for j in range(8))); p.q(V,F,['seiva']*8+['olho']*17,K,v=0); V=[o+FW*.060+EX*x+UP*y for x,y in((0,.034),(.011,0),(0,-.034),(-.011,0))]; p.q(V,[(0,1,2,3)],'goela',K,v=0)
    Q=[h3(0,-.01,-.055),h3(0,.06,-.050),h3(0,.115,-.040),h3(0,.160,-.012)]; V=[]; [V.extend([q-EX*w,q+UP*.012,q+EX*w]) for q,w in zip(Q,(.040,.038,.028,.004))]; F=[(3*i+j,3*i+j+1,3*i+j+4,3*i+j+3) for i in range(3) for j in(0,1)]; p.q(V,F,'lingua',{'lingua':1.})
C_=dict(lpl0=dict(pet=(176,82,222),petb=(222,142,248),petl=(222,142,248),pet2=(118,48,176),pet2b=(150,68,206),miolo=(250,192,70),boca=(132,50,176),boca2=(160,66,204),labio=(244,124,186),goela=(74,18,66),lingua=(232,96,150),folha=(84,178,76),folha2=(48,128,62),folha3=(142,214,86),caule=(74,146,66),cauleb=(104,178,76),espinho=(250,232,160),raiz=(138,96,68),raiz2=(104,70,54),terra=(118,90,66),terra2=(92,68,54),seiva=(255,238,150),olho=(255,232,90),pinta=(255,214,90)),
 lple=dict(pet=(42,60,166),petb=(246,194,84),petl=(66,92,206),pet2=(24,32,104),pet2b=(54,76,184),miolo=(250,196,76),boca=(34,46,136),boca2=(52,72,184),labio=(104,140,246),goela=(16,16,52),lingua=(240,170,80),folha=(48,128,140),folha2=(30,84,108),folha3=(98,184,176),caule=(44,98,118),cauleb=(64,132,142),espinho=(252,216,120),raiz=(92,84,112),raiz2=(66,60,88),terra=(88,82,100),terra2=(66,62,80),seiva=(255,230,140),olho=(255,222,100),pinta=(255,224,120)),
 lpll=dict(pet=(220,196,252),petl=(250,244,255),petb=(255,252,255),pet2=(178,146,232),pet2b=(206,182,246),miolo=(168,172,210),boca=(170,136,226),boca2=(200,172,244),labio=(140,100,206),goela=(66,44,108),lingua=(214,150,226),folha=(126,176,170),folha2=(86,130,142),folha3=(184,220,206),caule=(104,148,152),cauleb=(138,184,178),espinho=(244,246,255),raiz=(140,128,148),raiz2=(106,96,120),terra=(116,108,124),terra2=(90,84,102),seiva=(240,232,255),olho=(196,150,255),pinta=(214,180,255)))
BR=dict(seiva=.75,olho=1.,pinta=1.,petb=.25,petl=.25,pet=.12,lingua=.2,miolo=.25,labio=.25); ME={}
def faz(k):
    p=P_(); raizes(p); caule(p); bracos(p); cabeca(p); p.fecha(); p.V=p.V*KE; p.sombra(n=28,r=.16,piso=.66); M=np.zeros((len(p.V),len(OSSOS))); [M.__setitem__((slice(None),OSSOS.index(b)),p.M[:,j]) for j,b in enumerate(p.ossos)]; p.M=M; p.ossos=OSSOS; return fera.malha(k,p,C_[k],BR,ME)
# ================================================================= MOVIMENTO
def posa(q):
    """q: c1 c2 c3 cb = (frente,lado,torce) graus; alto 0..1 (caule encaixado no chao..esticado); cima baixo ling; pet=f(i) graus (+ abre para tras); br=f(s)->((cima,abre),(cima,abre),(cima,abre)); rz_=f(i)->(levanta,z); z"""
    B={}; J_={k:A(*v) for k,v in J.items()}; E=lambda b,M:em(J_[b],M); R=lambda v:rz(v[2])@ry(v[1])@rx(v[0]); alto=q.get('alto',1.)
    B['base']=tr((0,0,q.get('z',0)))
    for b,pa,k in(('cau1','base','c1'),('cau2','cau1','c2'),('cau3','cau2','c3'),('cabeca','cau3','cb')): B[b]=B[pa]@tr(-(J_[b]-J_[pa])*(1-alto)*(b!='cau1'))@E(b,R(q.get(k,(0,0,0))))
    B['cima']=B['cabeca']@E('cima',rx(-q.get('cima',0))); B['baixo']=B['cabeca']@E('baixo',rx(q.get('baixo',0))); B['lingua']=B['baixo']@E('lingua',rx(-q.get('ling',0)))
    for i in range(NP): B[f'pet{i}']=B['cabeca']@E(f'pet{i}',rot(np.cross(rd_(i),-FW),q['pet'](i)))
    for i in range(NR): a,z=q['raiz'](i); B[f'raiz{i}']=tr((0,0,z))@E(f'raiz{i}',rot(np.cross(dr(i),(0,0,1)),a))
    for s,l in((1,'E'),(-1,'D')):
        pa='cau2'
        for b,(c,a,t) in zip(('bra','ant','mao'),q['br'](s)): B[b+l]=B[pa]@tr(-(J_[b+l]-J_[pa])*(1-alto)*.75*(b=='bra'))@E(b+l,rz(s*a)@ry(-s*c)@rx(t)); pa=b+l
    for M in B.values(): M[:3,3]*=KE
    return B
def qpar(f):
    w=TAU*f; return dict(c1=(2.0*S(w),2.6*Co(w),0),c2=(3.0*S(w-.5),3.4*Co(w-.5),3*S(w)),c3=(3.0*S(w-1.),3.0*Co(w-1.),0),cb=(-2-5.5*S(w-1.5),4*Co(w-1.4),7*S(w-.3)),cima=14+4*S(w),baixo=17+7*S(w-.3)+3*S(2*w),ling=6*S(2*w),pet=lambda i:3+7*S(w-.9+.35*Co(TAU*i/NP))+2*S(2*w+i*2.4),raiz=lambda i:(1.5*S(w+i*1.7),0),br=lambda s:((6*S(w-.4+.6*s),5*S(w+.5*s),0),(8*S(w-.9+.6*s),4*S(w),0),(11*S(w-1.5+.6*s),0,6*S(w-1.2))))
def mist(a,b,t): return tuple(x+(y-x)*t for x,y in zip(a,b))
def chave(K_,t):
    from scipy.interpolate import PchipInterpolator
    k=np.array(K_,float); return float(PchipInterpolator(k[:,0],k[:,1])(np.clip(t,k[0,0],k[-1,0])))
def clipe(T,K_,fps=40):
    """curvas somadas ao quadro 0 do parado; 'alto' e 'z' absolutos"""
    L=[]; b=qpar(0)
    for i in range(int(round(T*fps))+1):
        t=i/fps; k=lambda n,d=0.:chave(K_[n],t) if n in K_ else d; q=dict(b); so=lambda n:tuple(b[n][j]+k(n+'xyz'[j]) for j in range(3)); q|={n:so(n) for n in('c1','c2','c3','cb')}; q|=dict(alto=k('alto',1.),z=k('z'),cima=b['cima']+k('cima'),baixo=b['baixo']+k('baixo'),ling=b['ling']+k('ling'))
        q['pet']=lambda i:b['pet'](i)+chave(K_.get('pet',((0,0),(T,0))),t-.006*(i*3%NP)*(0<t<T-.05)); q['raiz']=lambda i:(b['raiz'](i)[0]+chave(K_.get('raiz',((0,0),(T,0))),t-.005*(i*3%NR)*(0<t<T-.05)),0.); q['br']=lambda s:tuple(tuple(v+k(n+c) for v,c in zip(x,'cat')) for x,n in zip(b['br'](s),('b1','b2','b3'))); L.append(posa(q))
    return L,fps,False
def clipes():
    C={}; n=36; C['parado']=([posa(qpar(i/n)) for i in range(n)],15,True)
    # cuspe: o caule encolhe em S para tras, petalas fecham; chicoteia para a frente de boca escancarada em .14, treme e volta
    C['g1']=clipe(.40,dict(c1x=[(0,0),(.085,-15),(.14,21),(.19,18),(.27,-3),(.40,0)],c2x=[(0,0),(.085,-22),(.14,26),(.19,21),(.27,-4),(.40,0)],c3x=[(0,0),(.085,16),(.14,12),(.19,10),(.28,-3),(.40,0)],cbx=[(0,0),(.085,26),(.125,-4),(.15,-46),(.20,-36),(.30,4),(.40,0)],alto=[(0,1),(.085,.80),(.14,1.10),(.20,1.05),(.30,.98),(.40,1)],cima=[(0,0),(.08,-13),(.105,-8),(.14,36),(.20,30),(.30,-5),(.40,0)],baixo=[(0,0),(.08,-16),(.105,-10),(.14,40),(.20,36),(.30,-8),(.40,0)],ling=[(0,0),(.10,0),(.15,-22),(.22,-10),(.40,0)],pet=[(0,0),(.085,-44),(.10,-38),(.130,8),(.15,26),(.20,20),(.28,-8),(.40,0)],
      b1c=[(0,0),(.085,10),(.15,-22),(.22,-16),(.40,0)],b1a=[(0,0),(.085,-16),(.15,30),(.22,24),(.40,0)],b2c=[(0,0),(.085,12),(.15,-14),(.40,0)],b2a=[(0,0),(.085,-10),(.15,22),(.40,0)],b3c=[(0,0),(.085,14),(.16,-26),(.25,8),(.40,0)],raiz=[(0,0),(.085,5),(.14,-4),(.22,2),(.40,0)]))
    # nasce: botao fechado rente ao chao; o caule dispara, a flor tomba para a frente e abre num estalo
    C['nasce']=clipe(.45,dict(alto=[(0,.02),(.04,.05),(.16,1.16),(.22,.94),(.29,1.03),(.45,1)],cbx=[(0,-46),(.05,-50),(.15,-44),(.24,14),(.31,-5),(.45,0)],c1x=[(0,0),(.16,-4),(.24,7),(.32,-2),(.45,0)],c2x=[(0,0),(.16,-5),(.24,8),(.32,-3),(.45,0)],c1z=[(0,-70),(.17,10),(.45,0)],cima=[(0,-14),(.19,-14),(.26,26),(.33,-4),(.45,0)],baixo=[(0,-17),(.19,-17),(.26,30),(.33,-6),(.45,0)],pet=[(0,-82),(.15,-80),(.25,24),(.32,-8),(.45,0)],
      b1c=[(0,62),(.14,60),(.25,-16),(.33,6),(.45,0)],b1a=[(0,20),(.14,16),(.45,0)],b2c=[(0,50),(.14,52),(.26,-14),(.45,0)],b3c=[(0,40),(.15,44),(.27,-22),(.35,6),(.45,0)],raiz=[(0,62),(.05,58),(.19,-7),(.26,3),(.45,0)]))
    return C
SK=list(C_)
if __name__=='__main__':
    a=sys.argv[1:] or ['malha','poses']
    if 'poses' in a: fera.poses('f_planta',{k:tuple(np.array(v)*KE) for k,v in J.items()},PAI,clipes())
    for k in SK:
        if 'malha' in a or k in a: faz(k)
    fera.testa('f_planta',[k for k in SK if os.path.exists(fera.AQ+k+'.h3')],('parado','g1','nasce'))
