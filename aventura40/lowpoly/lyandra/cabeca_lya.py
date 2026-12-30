# cabeca da Lyandra, medida no busto da arte: x = px-1132, z = 425-py (0 = queixo), d = profundidade em px (+ = nariz)
import sys; sys.path.append('/home/claude/lowpoly')
from malha import *
S=.00112; Z0=1.552; W=lambda x,d,z:V(x*S,-d*S+.006,Z0+z*S)
def uvr(p): return cel(0,min(max(.5+p[0]/S/190,0),1),min(max((235-(p[2]-Z0)/S)/310,0),.9))
def pele(q): u0=(.02,.27,.52,.77)[q]; return (u0,.93,u0+.2,.99)   # faixa lisa: 0 clara 1 pele 2 orelha por dentro 3 sombra
def cab(P,F,osso=[('head',1.)]):
    m=M()
    for k in(1,-1):
        I={n:m.v(W(p[0]*k,p[1],p[2]),osso) for n,p in P.items()}
        for f in F: f=f.split() if k==1 else f.split()[::-1]; ids=[I[n] for n in f]; m.f(ids,[uvr(m.P[i]) for i in ids])
    return m
TOM=dict(l=.05,c=.22,m=.42,e=.64,x=.88)   # luz, claro, medio, escuro, fundo
def pesoc(p):   # em cima segue a cabeca; embaixo segue o peito
    z=(p[2]-Z0)/S; k=float(np.clip((40-z)/170,0,1)); k=k*k*(3-2*k); return [('head',1-k),('spine_03',k)] if k>0 else [('head',1.)]
def bloco(m,C,L,H,tons='cme',fora=None,cr=.5,fr=('e','x'),barr=.45):
    """bloco largo de cabelo: C caminho (x,d,z), L meia largura, H altura; 3 planos por fora (tons) e 2 por dentro/frente (fr)"""
    C=[np.array(c,float) for c in C]; n=len(C); H=H if isinstance(H,(list,tuple)) else [H*(.40,.45,.62,.85)[i] if n>=11 and i<4 else H for i in range(n)]; tons=tons if isinstance(tons,list) else [tons]*(n-1); fr=fr if isinstance(fr,list) else [fr]*(n-1); fo=fora or (lambda c:c-V(0,-15,165)); T=[]; j0=len(m.F)
    for i,c in enumerate(C):
        t=un(C[min(i+1,n-1)]-C[max(i-1,0)]); o=V(*fo[i]) if isinstance(fo,list) else fo(c); o=un(o-t*(o@t)); s=un(np.cross(t,o)); l,h=L[i],H[i]*min(1,L[i]/14)
        T.append([c-s*l,c-s*l*cr+o*h,c+s*l*cr*.8+o*h*.9,c+s*l,c+s*l*.15-o*h*barr])
    I=[[m.v(W(*p),pesoc(W(*p))) for p in q] for q in T]
    def face(ids,t):
        P=[m.P[i] for i in ids]; ct=np.mean(P,0); m.f(ids,[cel(6,float(np.clip(.5+(p-ct)[0]*2+(p-ct)[1]*2,.02,.98)),float(np.clip(TOM[t]-(p-ct)[2]*.7,.02,.97))) for p in P])
    for i in range(n-1):
        a,b=I[i],I[i+1]
        for j in range(5): k=(j+1)%5; face((a[j],b[j],b[k],a[k]),tons[i][j] if j<3 else fr[i][j-3])
    face(I[0],'c'); face(I[-1][::-1],'e')
    vol=sum(np.dot(m.P[f[0]]-m.P[I[0][0]],np.cross(m.P[f[k]]-m.P[I[0][0]],m.P[f[k+1]]-m.P[I[0][0]])) for f in m.F[j0:] for k in range(1,len(f)-1))
    if vol<0:
        for j in range(j0,len(m.F)): m.F[j]=m.F[j][::-1]; m.UV[j]=m.UV[j][::-1]
def orienta(m,j0,c):
    for j in range(j0,len(m.F)):
        P=np.array([m.P[i] for i in m.F[j]]); n=np.cross(P[1]-P[0],P[2]-P[0])
        if n@(P.mean(0)-c)<0: m.F[j]=m.F[j][::-1]; m.UV[j]=m.UV[j][::-1]
def monta_cabeca():
    P=dict(h0=(0,82,222),h1=(38,76,218),h2=(66,46,208),t1=(79,18,160),
      g0=(0,99,160),b0=(8,99,158),b1=(40,94,162),b2=(67,64,156),
      n0=(0,102,132),n1=(8,96,130),e1=(19,90,139),e2=(63,70,140),e3=(63,69,117),e4=(22,90,112),
      n2=(0,124,102),n3=(11,111,93),n4=(14,99,92),n5=(0,112,88),
      c1=(37,92,94),c2=(66,64,100),c3=(78,14,108),
      m0=(0,108,75),m1=(12,107,76),m2=(30,92,64),l0=(0,108,63),l1=(12,106,62),
      q0=(0,107,50),q1=(13,103,50),c4=(54,71,58),
      j2=(74,-4,66),j3=(66,-4,36),j4=(45,61,12),j5=(19,96,1),j6=(0,99,-1),k0=(0,107,20),k1=(21,101,20),
      p1=(0,44,-2),p2=(48,20,14),tt=(80,-40,170),tn=(72,-50,60),ts=(66,0,235))
    F=['h0 g0 b0 h1','h1 b0 b1','h1 b1 b2 h2','h2 b2 t1','g0 n0 n1 b0','b0 n1 e1','b0 e1 b1','b1 e1 e2 b2','e1 e4 e3 e2','n1 e4 e1','b2 e2 e3 c2','n0 n2 n3 n1','n1 n3 n4 e4','n2 n5 n3','n5 n4 n3','e4 n4 c1','e4 c1 e3','e3 c1 c2','b2 c2 c3 t1',
       'n5 m0 m1 n4','n4 m1 m2 c1','c1 m2 c4 c2','m0 l0 l1 m1','m1 l1 m2','l0 q0 q1 l1','l1 q1 m2','q1 k1 j4','m2 q1 c4','q1 j4 c4','q0 k0 k1 q1','k0 j6 j5 k1','k1 j5 j4','c2 c4 j2 c3','c4 j4 j3','c4 j3 j2','j6 p1 j5','j5 p1 p2 j4','j4 p2 j3','j3 p2 tn j2','c3 j2 tn tt','t1 c3 tt','t1 tt ts','h2 t1 ts']
    ca=cab(P,F)
    ca.junta(loft([dict(c=W(0,d,z),rx=rx*S,rf=rf*S,rb=rb*S,v=v,p=2.4) for z,d,rx,rf,rb,v in((60,-12,50,30,46,0),(10,0,46,40,52,.3),(-60,-6,47,42,50,.7),(-112,-8,58,46,48,1.))],8,0,lambda p,i:[('head',.6),('neck_01',.4)] if i<2 else [('neck_01',.7),('spine_03',.3)],rec=pele(1),fase=.5))
    # orelha comprida: folha com borda clara e concha por dentro
    o=M(); b=[('head',1.)]; R=[(76,4,132),(100,2,146),(150,-18,166),(222,-52,192),(172,-32,134),(132,-14,92),(104,2,60),(88,8,46),(78,8,60)]; I=[o.v(W(*p),b) for p in R]
    In=[(86,-2,120),(104,-7,128),(150,-25,149),None,(160,-30,136),(124,-18,96),(100,-7,70)]; D={i:o.v(W(*p),b) for i,p in enumerate(In) if p}; K=[o.v(W(p[0]+(0 if i!=3 else -2),p[1]-(20 if i not in(3,) else 3),p[2]),b) for i,p in enumerate(R)]
    def f(ids,q): r=pele(q); o.f(ids,[cel(0,.2+.6*(i%2),.2+.3*(i//2),*r) for i in range(len(ids))])
    for q in((0,1),(1,2)): f((I[q[0]],D[q[0]],D[q[1]],I[q[1]]),0)
    f((I[2],D[2],I[3]),0); f((I[3],D[2],D[4]),1); f((I[3],D[4],I[4]),1); f((I[4],D[4],D[5],I[5]),1); f((I[5],D[5],D[6],I[6]),1); f((I[6],D[6],I[7]),1); f((I[7],D[6],I[8]),1); f((I[8],D[6],D[0],I[0]),1)
    f((D[0],D[6],D[1]),2); f((D[1],D[6],D[5]),2); f((D[1],D[5],D[2]),2); f((D[2],D[5],D[4]),2)
    for i in range(9): j=(i+1)%9; f((I[i],I[j],K[j],K[i]),1)
    f((K[0],K[1],K[5],K[6]),1); f((K[1],K[2],K[4],K[5]),1); f((K[2],K[3],K[4]),1); f((K[0],K[6],K[7],K[8]),1)
    # brinco losango
    c=W(100,16,14); g=(0,0,.5,.5); br=M(); e=[br.v(c+V(x*S,y*S,z*S),b) for x,y,z in((0,0,29),(13,0,2),(0,-9,2),(-13,0,2),(0,9,2),(0,0,-31))]
    for i in range(4): a,d=e[1+i],e[1+(i+1)%4]; t=(.12,.45,.25,.6)[i]; br.f((e[0],d,a),[cel(15,.3,t,*g)]*3); br.f((e[5],a,d),[cel(15,.3,min(t+.32,.95),*g)]*3)
    orienta(br,0,c); br.junta(caixa(W(94,12,46),(.0022,.0022,.006),15,'head',rec=(.1,.1,.2,.2)))
    # ---- cabelo: coroa inteirica + poucos blocos largos ----
    h=M(); cl=loft([dict(c=W(0,d,z),rx=rx*S,rf=rf*S,rb=rb*S,p=2.3) for z,rx,rf,rb,d in((294,26,34,40,-10),(274,74,78,88,-14),(226,108,98,120,-14),(166,120,30,136,-18),(100,120,-10,144,-22),(36,104,-20,128,-30))],12,6,lambda p,i:pesoc(p),tampa=(1,1),fase=.5)
    for j,f in enumerate(cl.F):   # tom quase igual entre planos vizinhos: so a altura escurece
        P_=np.array([cl.P[i] for i in f]); ct=P_.mean(0); zc=(ct[2]-Z0)/S; e=.24+.06*(j%2)+.02*float(np.clip((200-zc)/160,0,1)); cl.UV[j]=[cel(6,.5,float(np.clip(e-(p-ct)[2]*.7,.02,.97))) for p in P_]
    h.junta(cl)
    cu=loft([dict(c=W(0,d,z),rx=rx*S,rf=rf*S,rb=rb*S,p=2.6) for z,rx,rf,rb,d in((60,88,20,50,-80),(-20,140,20,52,-108),(-110,190,14,46,-140),(-200,180,14,42,-152),(-280,130,12,30,-152))],10,6,lambda p,i:pesoc(p),tampa=(1,1),fase=.5)
    for j in range(len(cu.F)): cu.UV[j]=[cel(6,.5,.74)]*len(cu.F[j])
    h.junta(cu); B=lambda *a,**k:bloco(h,*a,**k)
    fo=lambda c:(lambda k:(c-V(0,-15,165))*(1-k)+V(c[0]*.55,c[1]+40,18)*k)(float(np.clip((90-c[2])/90,0,1)))
    # atras: 5 blocos largos que saem de dentro da coroa e so se separam nas pontas
    B([(0,-112,190),(0,-160,104),(-4,-184,12),(6,-206,-85),(12,-210,-180),(-16,-198,-268),(-8,-188,-322),(46,-192,-366)],[36,64,78,90,94,78,50,6],[4,12,20,24,24,22,18,10],['ccm','ccm','lcm','lcm','lcm','cme','cme'],fora=fo,fr=('m','e'))
    for k,v in((-1,0),(1,1)):
        q=lambda *L:[(k*x,d,z) for x,d,z in L]; tt=lambda L:[t if k<0 else t[::-1] for t in L]
        B(q((70,-84,196),(100,-122,108),(118,-144,18),(150,-174,-70),(172,-180,-160),(152,-172,-240),(172,-164,-290),(232,-160,-312 if v else -324)),[34,60,76,88,92,76,50,6],[4,12,20,24,24,22,18,10],tt(['ccm','ccm','lcm','lcm','lcm','cme','cme']),fora=fo,fr=tt(['cm','cm','cm','em','cm','em','me']))
        B(q((100,-34,196),(126,-66,112),(166,-98,36),(222,-122,-40),(258,-128,-114),(256,-124,-172),(292,-118,-206),(348,-112,-190 if v else -202),(362,-110,-156)),[30,52,70,82,82,66,46,24,4],[4,12,20,24,24,22,18,14,8],tt(['ccm','ccm','lcm','lcm','lcm','cme','cme','mme']),fora=fo,fr=tt(['cm','cm','cc','cm','mc','cm','mc','mm']))
        B(q((74,-50,64),(108,-70,0),(150,-86,-60),(170,-100,-130),(150,-110,-190)),[34,48,56,50,20],16,tt(['mme']*4),fora=fo,fr=tt(['me','em','me','em']))   # enche o lado do pescoco
        # frente: do repartido abre em arco por fora do olho, passa na raiz da orelha e sai em S
        B(q((12,90,214),(44,88,230),(82,64,206),(104,38,156),(110,18,102),(146,-8,66),(206,-30,48 if v else 56),(254 if v else 262,-42,10),(280 if v else 292,-44,-44),(312 if v else 326,-42,-74),(344 if v else 358,-40,-58),(350 if v else 364,-38,-14)),[13,28,33,30,30,42,56,58,54,46,30,5],[8,13,14,14,14,16,18,18,17,14,11,6],tt(['mcc','mcl','mcl','mcc','mcc','mcl','mcl','mcc','mcc','mcm','mme']),fora=fo,fr=tt(['mm','mm','em','em','em','cm','cc','cc','cm','mc','mm']))
    # topete: sobe do repartido e deita sobre a coroa; do outro lado um volume menor
    B([(6,96,196),(8,102,226),(-4,92,262),(-46,60,288),(-92,10,266),(-108,-40,222),(-108,-70,172)],[4,16,33,48,50,42,14],[6,10,14,16,15,12,6],['mcm','ccm','lcc','lcc','ccm','ccm'],fr=('c','m'),fora=[(0,1,.2),(0,1,.4),(0,.8,1),(0,.2,1),(-.5,0,1),(-.8,-.3,.8),(-1,-.3,.4)])
    B([(18,88,238),(56,58,270),(90,6,248),(108,-42,204),(108,-72,156)],[8,38,46,38,12],[4,12,14,12,6],['ccm','ccm','ccm','cmm'],fr=('m','c'),fora=[(0,1,.6),(.2,.5,1),(.6,0,1),(1,-.2,.6),(1,-.3,.3)])
    return ca,o,br,h
