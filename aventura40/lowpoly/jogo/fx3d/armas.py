from luz import *
def placa(pts,y0,y1,k,a=1.,ch=0,k2=None):   # poligono em (x,z) puxado em y, com chanfro na frente (y1)
    c=np.mean(pts,0); q=[c+(np.array(p)-c)*(1-ch) for p in pts]; R=[[V(x,y0,z) for x,z in pts],[V(x,y1,z) for x,z in q]]; return aneis(R,[k if k2 is None else k2,k],[a,a])
FLOR=[[(0,1),(.20,.62),(.25,.30),(.13,-.06),(.10,-.22),(-.10,-.22),(-.13,-.06),(-.25,.30),(-.20,.62)],[(-.34,-.20),(.34,-.20),(.34,-.36),(-.34,-.36)],[(-.12,-.36),(.12,-.36),(.10,-.66),(0,-.92),(-.10,-.66)]]
PET=[[(.10,-.14),(.20,.16),(.40,.38),(.62,.36),(.76,.16),(.72,-.08),(.56,-.16),(.46,-.05),(.56,0),(.55,.13),(.44,.14),(.33,-.02),(.26,-.22)],[(.05,-.36),(.18,-.36),(.30,-.60),(.44,-.62),(.36,-.78),(.18,-.72)]]
def tri_poly(pts):   # triangula poligono concavo
    from mathutils.geometry import tessellate_polygon; return tessellate_polygon([[Vector((x,z,0)) for x,z in pts]])
def chapa(pts,fy,h,k,kl,a=1.,al=None):   # chapa em relevo de contorno livre sobre a superficie fy(x,z); h<0 = para a camera
    m=L(); al=a if al is None else al; F=[m.v(V(x,fy(x,z)+h,z),k,a) for x,z in pts]; T=[m.v(V(x,fy(x,z),z),kl,al) for x,z in pts]; n=len(pts)
    for t in tri_poly(pts): m.f(*[F[i] for i in t])
    for i in range(n): j=(i+1)%n; m.f(F[i],F[j],T[j],T[i])
    return m
def bloco(c,h,k,ch,kc=None):   # caixa chanfrada: 3 aneis de 8 lados em x
    c=np.array(c,float);R=[];K=[];X,Y,Z=h; kc=k if kc is None else kc
    for x,q in((-X,1),(-X+ch,0),(X-ch,0),(X,1)):
        y,z=Y-ch*q,Z-ch*q; e=ch*(1 if not q else .8); R.append([c+V(x,a,b) for a,b in((y-e,z),(y,z-e),(y,-z+e),(y-e,-z),(-y+e,-z),(-y,-z+e),(-y,z-e),(-y+e,z))]); K.append([kc if q else k]*8)
    return aneis(R,K,[1]*4)
def martelo():
    m=L(); Z=.45   # meia altura da cabeca; base em z=0
    zc=.44; m.junta(bloco((0,0,zc),(.52,.34,.37),.34,.09))
    for x in(-1,1):
        m.junta(bloco((x*.60,0,zc),(.115,.415,.44),.52,.075,.34)); m.junta(bloco((x*.43,0,zc),(.045,.375,.405),.06,.03)); m.junta(bloco((x*.715,0,zc),(.022,.31,.33),.30,.018)); m.junta(bloco((x*.735,0,zc),(.025,.22,.24),.90,.02,1.05))
    for i in range(len(m.P)): z=m.P[i][2]; m.K[i]+=.42*(z/.88-.5)   # luz desce pela cabeca: claro em cima, ambar embaixo
    for s in(1,-1):   # flor-de-lis em relevo nas duas faces, de pe para quem olha
        e=.345; f=lambda x,z:-.34*s
        for p in FLOR+PET+[[(-x,z) for x,z in q] for q in PET]: m.junta(chapa([(x*e*.98,zc+z*e*.82) for x,z in p],f,-.045*s,1.05,.55))
        m.junta(chapa([(-.38,.715),(.38,.715),(.38,.685),(-.38,.685)],f,-.03*s,.92,.5)); m.junta(chapa([(-.38,.195),(.38,.195),(.38,.165),(-.38,.165)],f,-.03*s,.92,.5))
    m.junta(tub([(0,0,.80),(0,0,.90),(0,0,.98),(0,0,1.04)],[.19,.185,.12,.09],8,[.35,.55,.5,.2],up=V(0,-1,0)))
    m.junta(tub([(0,0,1.0),(0,0,1.25),(0,0,1.7),(0,0,2.30)],[.066,.070,.066,.062],6,[.25,.35,.30,.25],[1,1,1,.95],up=V(0,-1,0)))
    for z in(1.30,1.42,1.54,1.86,1.98,2.10): m.junta(tub([(0,0,z-.03),(0,0,z),(0,0,z+.03)],[.070,.088,.070],6,[.45,.8,.45],up=V(0,-1,0)))
    m.junta(tub([(0,0,2.26),(0,0,2.32),(0,0,2.42),(0,0,2.52),(0,0,2.60)],[.075,.115,.125,.085,.03],6,[.3,.6,.8,.65,.5],[.95,.95,.95,.9,.8],up=V(0,-1,0))); return m
ESC=[(0,.335),(.105,.283),(.212,.205),(.216,.09),(.202,-.03),(.168,-.150),(.108,-.268),(0,-.385)]
FEN=[(535,508),(560,515),(585,540),(590,570),(582,600),(580,650),(588,720),(600,765),(622,775),(640,750),(648,700),(655,685),(690,660),(720,600),(728,540),(716,466),(745,510),(760,570),(752,620),(730,672),(708,694),(745,672),(770,640),(782,610),(788,650),(778,690),(750,725),(712,742),(700,768),(745,765),(780,742),(778,775),(755,805),(720,820),(672,826),(700,848),(738,852),(715,872),(680,876),(645,862),(660,880),(680,898),(650,898),(630,880),(618,856),(600,890),(598,930),(604,970),(625,1005),(658,1035),(628,1036),(632,1076),(612,1050),(604,1022),(606,1090),(598,1130),(584,1182),(562,1130),(552,1085),(554,1025),(544,1045),(524,1076),(522,1036),(490,1030),(525,1005),(550,970),(555,930),(550,890),(526,856),(505,885),(475,892),(440,886),(470,870),(492,838),(450,858),(400,860),(348,830),(395,828),(435,802),(380,800),(320,780),(285,740),(272,708),(320,738),(365,746),(405,742),(330,700),(275,650),(250,590),(250,540),(280,590),(330,635),(378,664),(330,600),(300,540),(296,480),(315,430),(346,405),(336,440),(338,490),(360,550),(405,615),(475,680),(484,730),(505,765),(530,772),(548,740),(553,690),(552,640),(545,612),(525,595),(510,588),(496,596),(490,588),(500,575),(478,566),(444,562),(490,542),(478,515),(454,476),(490,505),(508,528)]
def escudo():
    m=L(); C=ESC+[(-x,z) for x,z in ESC[1:-1][::-1]]; n=len(C); bo=lambda x,z=0:-.045*(1-(x/.216)**2); I=[]
    for x,z in C:   # aro macico
        q=.036/math.hypot(x,z+.01); xi,zi=x*(1-q),z-(z+.01)*q; b=bo(x); bi=bo(xi); xo,zo=x*1.03,z*1.03; I.append([m.v(p,k,a) for p,k,a in((V(xo,b,zo),.25,.92),(V((x+xi)/2,(b+bi)/2-.030,(z+zi)/2),.95,1),(V(xi,bi,zi),.40,1),(V((x+xi)/2,(b+bi)/2+.030,(z+zi)/2),.80,1))]); 
    for i in range(n):
        for j in range(4): a,b=(i+1)%n,(j+1)%4; m.f(I[i][j],I[a][j],I[a][b],I[i][b])
    inn=[tuple(m.P[q[2]][[0,2]]) for q in I]   # vidro de luz: leque unico, translucido, centro mais claro
    c1=[m.v(V(x*.55,bo(x*.55),z*.55),.42,.50) for x,z in inn]; c=m.v(V(0,bo(0)-.004,0),.62,.50)
    for i in range(n): j=(i+1)%n; m.f(I[i][2],I[j][2],c1[j],c1[i]); m.f(c1[i],c1[j],c)
    for q in I: m.K[q[2]]=.30
    P=[((a-572-(b-790)*.045)*.585*(1. if a<572 else 1.27)/512*.46,.345-((b-760)*.365+226)/512*.74) for a,b in FEN]
    for s in(1,-1): m.junta(chapa([(x*.90,z*.92) for x,z in P],lambda x,z:bo(x)-.002*s,-.016*s,1.0,.45))
    return m
if __name__=='__main__':
    if 'm' in sys.argv: folha('martelo',[martelo().move(rot('z',-24))],[0],OURO,96,luz=.26,ao=.45,dist=.12); sys.exit()
    folha('martelo',[martelo().move(rot('z',-24))],[0],OURO,96,luz=.26,ao=.45,dist=.12); E=escudo(); M=[E.__class__() for _ in range(16)]
    for i,m in enumerate(M): m.junta(E).move(rot('z',22.5*i))
    folha('escudo_luz',M,[0],OURO,96,ao=.12,dist=.06)
