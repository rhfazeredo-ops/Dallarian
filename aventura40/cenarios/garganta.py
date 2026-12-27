from kit import *
import kit,modelos4 as M4
random.seed(4)
sol.data.color=(1,.84,.6); sol.rotation_euler=(math.radians(44),math.radians(-46),0)
R1=[mat('r%d'%i,c) for i,c in enumerate(((176,84,54),(206,108,64),(150,66,48),(222,130,76)))]; TOPO=matr('topo',[(206,118,70),(226,142,86),(240,168,108)],.8); OSSO=matr('osso',[(196,180,150),(222,208,178),(240,230,206)],2); LONA=[mat('l%d'%i,c) for i,c in enumerate(((232,214,176),(214,190,148),(178,58,48),(198,74,54)))]; SEC=mat('sec',(150,110,66)); CACT=matr('cac',[(60,112,66),(84,142,76),(116,172,92)],5)
C=[(0,-16),(-.6,-8),(1.0,-2),(-.4,4),(.8,10),(.4,17)]; O=[(0.6,-1),(-6,-2.4),(-16,-3.4)]
via=lambda x,y:min(dist(C,x,y)/1.9,dist(O,x,y)/1.5)
S=[(214,132,80),(230,154,96),(242,178,118),(250,200,144)]; T=[(168,104,72),(190,124,86),(206,142,100)]
def f(x,y,r):
    n=fbm(x,y,.28)*.6+fbm(x,y,1.3,5)*.4; d=via(x,y)+fbm(x,y,.7,9)*.5; o=math.sin((y*.9+x*.35)+fbm(x,y,.35,2)*5)
    if d<.9: return (T[0] if abs(fbm(x,y,1.1,3))<.022 else T[1 if n<.12 else 2]),-.05
    if o>.93: return S[0],0
    return S[max(0,min(3,int((n+.55)*3.4+(r-.5)*.2)))],.1*fbm(x,y,.4,2)
chao(f)
def mesa(x,y,rx,ry,h,n=None,nome='mesa'):
    k=n or max(3,round(h/.42)); Peca().mesa(x,y,-.1,rx,ry,[h/k*rs(.8,1.2) for _ in range(k)],R1,.26,topo=TOPO,inc=.035).fecha(nome,y-ry*.9)
    m=6
    for i in range(m): a=i*math.tau/m; COL.append(['c',x+math.cos(a)*rx*.52,y+math.sin(a)*ry*.52,min(rx,ry)*.55])
    COL.append(['c',x,y,min(rx,ry)*.8])
for q in((-13.2,12.6,3.6,3.0,3.4),(-8.6,14.2,3.0,2.2,2.6),(-13.4,6.4,2.8,3.0,2.8),(-13.4,1.2,2.6,2.0,2.0),(-12.8,-8.0,3.2,2.6,2.8),(-12.2,-13.0,3.8,2.4,3.4),(-6.6,-12.8,2.4,1.8,2.0),(12.8,13.0,3.8,3.0,3.6),(7.6,13.6,2.8,2.4,2.6),(13.4,6.6,3.0,3.4,3.0),(13.6,-.4,2.6,2.8,2.6),(12.6,-7.0,3.2,2.8,3.0),(11.6,-13.0,3.6,2.4,3.4),(5.8,-13.0,2.4,1.8,2.2)): mesa(*q)
mesa(-7.2,8.2,1.5,1.2,3.4); mesa(6.6,8.0,1.3,1.0,2.6); mesa(5.6,-8.0,1.4,1.1,1.8); mesa(-5.6,-7.4,1.2,1.0,1.5)
def tenda(x,y,e,c,c2):   # cone de lona com varas e porta
    s=Peca(); n=10
    for k in range(n):
        a,b=k*math.tau/n,(k+1)*math.tau/n; r=1.7*e; h=2.7*e; s.add([(x+math.cos(a)*r,y+math.sin(a)*r,0),(x+math.cos(b)*r,y+math.sin(b)*r,0),(x+math.cos(b)*.14,y+math.sin(b)*.14,h),(x+math.cos(a)*.14,y+math.sin(a)*.14,h)],[(0,1,2,3)],LONA[c if k%2 else c2])
        a+=.3; s.linha([(x+math.cos(a)*r*1.02,y+math.sin(a)*r*1.02,0),(x-math.cos(a)*.24,y-math.sin(a)*.24,h+.55*e)],.05,MAE)
    s.add([(x-.5*e,y-1.66*e,0),(x+.5*e,y-1.66*e,0),(x,y-.95*e,1.35*e)],[(0,1,2)],mat('pre',(36,20,24))); s.linha([(x-.55*e,y-1.7*e,0),(x,y-.98*e,1.42*e),(x+.55*e,y-1.7*e,0)],.05,OSSO); s.fecha('tenda',y-1.5*e,['c',x,y,1.55*e])
tenda=troca(tenda,lambda x,y,e,c,c2:kit.tenda.des(x,y,e,LONA[c],LONA[c2])); tenda(-6.2,3.6,1.15,2,3); tenda(-9.6,3.2,.95,0,1); tenda(-3.6,6.6,.9,2,0); PB=PED; import nat; nat.PED=R1[2]; fogueira(-5.4,.2); nat.PED=PB
# crânio de dragão e costelas
s=Peca(); X,Y=6.6,2.9; PRE=mat('pre2',(44,26,30)); OSS2=matr('oss2',[(170,150,124),(196,178,148),(214,198,166)],2)
s.pedra(X,Y+.7,.8,(1.15,1.0,.8),OSSO,.12,3)
for k in range(5): e=1-k*.13; s.pedra(X,Y-.1-k*.5,.62-k*.06,(.78*e,.5,.5*e),OSSO if k%2==0 else OSS2,.1,3)   # focinho comprido
for k in range(4): s.cil(X,Y+1.1-k*.55,1.35-k*.2,.16,.5-k*.07,OSS2,0,6,rx=.5)   # crista
for l in(-1,1):
    s.add([(X+l*.25,Y-.3,1.12),(X+l*.95,Y+.15,1.3),(X+l*.98,Y-.2,.8),(X+l*.45,Y-.52,.78)],[(0,1,2,3)],PRE); s.linha([(X+l*.12,Y-.5,1.22),(X+l*1.1,Y+.2,1.55)],.15,OSSO,8)   # órbita rasgada e sobrancelha brava
    s.add([(X+l*.08,Y-2.42,.52),(X+l*.26,Y-2.3,.62),(X+l*.24,Y-2.45,.34)],[(0,1,2)],PRE)
    P=[(X+l*.8,Y+1.1,1.1),(X+l*1.7,Y+1.5,1.5),(X+l*2.4,Y+1.3,2.2),(X+l*2.5,Y+.9,3.1),(X+l*2.1,Y+.5,3.9),(X+l*1.6,Y+.3,4.3)]
    for q,(a,b) in enumerate(zip(P,P[1:])): s.linha([a,b],.36-.065*q,OSS2 if q%2 else OSSO,9)
    for k in range(6): s.cil(X+l*(.66-k*.07),Y-.35-k*.36,.42,.09,.42 if k<5 else .55,OSSO,0,6,rx=math.pi)
s.fecha('cranio',Y-1.9,[['c',X,Y+.6,1.25],['c',X,Y-.7,.8],['c',X,Y-1.7,.6]])
for i in range(5):
    y=5.0+i*.75+.4; s=Peca(); 
    for l in(-1,1): P=[(X+.4+l*.15,y,.25),(X+.4+l*(1.35-i*.12),y,1.0),(X+.4+l*(1.3-i*.12),y-.05,1.9-i*.15),(X+.4+l*.7,y-.1,2.5-i*.2)]; s.linha(P,.1,OSSO)
    i<3 and s.fecha('costela',y,['r',X-.7,y-.2,X+1.5,y+.2])
# paliçada, torre de vigia, carroça, caixotes
def estacas(P):
    s=Peca()
    for (a,b),(c,d) in zip(P,P[1:]):
        n=max(1,round(math.hypot(c-a,d-b)/.34))
        for k in range(n+1): x,y=a+(c-a)*k/n,b+(d-b)*k/n; s.cil(x,y,0,.14,rs(1.25,1.6),MAD if k%3 else MAE,.13,7).cil(x,y,1.5,.14,.35,MAE,0,7)
        s.linha([(a,b-.16,.8),(c,d-.16,.8)],.05,SEC); COL.append(['r',min(a,c)-.15,min(b,d)-.15,max(a,c)+.15,max(b,d)+.15])
    s.fecha('estacas',min(p[1] for p in P)-.15)
estacas([(-10.6,-1.0),(-8.6,-1.0)]); estacas([(-3.6,-.6),(-2.2,-.4)]); estacas([(3.0,9.4),(5.0,9.4)]); estacas([(-5.4,9.6),(-1.6,9.8)])
s=Peca(); X,Y=-2.9,3.0; X,Y=3.7,-3.4
for a in(-.8,.8):
    for b in(-.6,.6): s.linha([(X+a*1.15,Y+b*1.15,0),(X+a,Y+b,3.0)],.09,MAE)
for z in(.9,1.9): s.linha([(X-1,Y-.72,z-.5),(X+.9,Y-.68,z+.5)],.05,MAE)
for k in range(6): s.cx(X-.9+k*.36,Y,3.0,.34,1.6,.1,MAD)
for k in range(5): s.cx(X-.9+k*.45,Y-.78,3.35,.1,.08,.65,MAE)
s.cx(X,Y-.78,3.62,2.0,.1,.1,MAD)
for a in(-.85,.85): s.cx(X+a,Y+.6,3.9,.1,.1,1.7,MAE).cx(X+a,Y-.7,3.8,.1,.1,1.5,MAE)
for k in range(6): s.cx(X-1.05+k*.42,Y,4.7,.42,2.0,.07,LONA[2 if k%2 else 0],rx=.2)
for k in range(7): s.cx(X+1.25,Y-.75-.0,.35+k*.4,.5,.07,.07,MAD)
s.fecha('torre',Y-.8,['r',X-1,Y-.75,X+1,Y+.75])
s=Peca(); caixote(s,-8.0,.6); caixote(s,-7.4,.9,.5); caixote(s,-7.8,.7,.45,.6,.4); barril(s,-3.2,2.4); barril(s,-2.8,2.8,.9); s.fecha('tralha',.3,[['c',-7.7,.7,.6],['c',-3,2.6,.45]])
s=Peca().cil(8.0,-3.4,.75,.75,.12,MAE,.75,16,rx=math.pi/2-.25).cil(8.0,-3.5,.75,.6,.14,SEC,.6,16,rx=math.pi/2-.25)
for k in range(4): a=k*math.pi/4; s.linha([(8-math.cos(a)*.7,-3.66,.75-math.sin(a)*.7),(8+math.cos(a)*.7,-3.62,.75+math.sin(a)*.7)],.05,MAE)
s.fecha('roda',-3.6,['c',8,-3.5,.7])
def cacto(x,y,e):
    s=Peca().cil(x,y,0,.24*e,1.7*e,CACT,.2*e,9).pedra(x,y,1.7*e,(.22*e,.22*e,.2*e),CACT,.05)
    for l,z in((-1,.7),(1,1.0)): s.linha([(x,y,z*e),(x+l*.6*e,y,z*e+.1*e),(x+l*.62*e,y,(z+.7)*e)],.14*e,CACT,8)
    s.cx(x,y-.05,1.95*e,.16,.16,.14,FLO[0]).fecha('cacto',y,['c',x,y,.32*e])
cacto=troca(cacto,kit.cacto)
for q in((9.6,4.4,1.1),(-9.8,-5.4,1.0),(3.4,-9.8,.9),(9.4,-9.2,1.1),(-3.2,-10.2,.9),(9.9,9.8,1.0)): cacto(*q)
def espinho(x,y,e):
    s=Peca()
    for k in range(14): a=rs(0,6.28); h=rs(.3,.75)*e; s.linha([(x,y,0),(x+math.cos(a)*.45*e,y+math.sin(a)*.3*e,h)],.028,SEC,4)
    s.fecha('espinho',y)
espinho=troca(espinho,lambda x,y,e:kit.espinho.des(x,y,e,SEC))
for i in range(22):
    x,y=rs(-11,11),rs(-13,14)
    if via(x,y)>1.7: espinho(x,y,rs(.7,1.1))
for q in((-4.4,-4.6,.5),(9.4,.6,.6),(3.2,5.6,.45),(-10.0,-4.0,.4),(2.8,-6.6,.4),(-3.4,12.2,.5),(4.4,12.0,.45)): rocha(*q,m=R1[1])
s=Peca()
for i in range(120):
    x,y=rs(-13,13),rs(-13,15); s.pedra(x,y,.04,(rs(.06,.16),rs(.06,.14),.09),R1[i%4],.3,1)
for i in range(16):
    x,y=rs(-9,9),rs(-10,12); a=rs(0,3); s.linha([(x,y,.06),(x+math.cos(a)*.5,y+math.sin(a)*.4,.06)],.045,OSSO)
s.fecha('pedrinhas'); tufos(110,lambda x,y:via(x,y)>1.5,[(122,132,66),(150,158,78),(186,184,98)])
fecha('garganta',lambda x,y:abs(x)<13.9 and -13.6<y<15,[(255,150,50),(236,92,98),(250,214,96)],(0,-6),entradas=dict(cemiterio=[PX_(.6),PY_(13.6),0],planicie=[PX_(-12.8),PY_(-3.2),2]),saidas=[saida(-1.6,14.4,2.6,16,'cemiterio'),saida(-14.5,-5.2,-13.4,-1.2,'planicie')],nv=[4,6],nome='Garganta dos Saqueadores',sub='Níveis 4–6')
