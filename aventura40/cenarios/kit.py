"""Peças para os mapas gerados (gera.py). Escala real: 1 u = 1,7 m."""
from nat import *
def M3(n,a,b,c,e=2): return matr(n,[a,b,c],e)
OURO=mat('ouro',(236,182,76)); PRE=mat('pre',(30,20,30)); OSSO=M3('osso',(196,180,150),(222,208,178),(240,230,206)); LON=[mat('lo%d'%i,c) for i,c in enumerate(((232,214,176),(178,58,48),(74,110,160),(96,132,78)))]; NEVE=M3('neve',(196,212,232),(224,234,246),(246,250,255),1.4); PIN=M3('pin',(24,66,62),(34,88,78),(52,112,92),4)
CRIS=[mat('cr%d'%i,c) for i,c in enumerate(((186,130,255),(110,220,235),(255,150,220),(140,240,190)))]; CHAP=[M3('ch0',(150,50,70),(190,70,80),(222,104,96)),M3('ch1',(60,110,150),(80,150,180),(120,196,206)),M3('ch2',(120,70,150),(156,96,186),(190,134,216))]; CAULE=M3('caule',(196,186,170),(220,212,196),(240,234,222)); SECA=M3('seca',(74,60,58),(100,82,74),(126,106,92),4); COR=[M3('co%d'%i,*c) for i,c in enumerate((((196,70,90),(226,98,104),(246,140,126)),((214,130,60),(240,160,80),(255,196,120)),((130,80,170),(166,110,200),(200,150,226))))]
def leste(n): return OC[n]
def pinheiro(x,y,e,neve=0):
    e*=1.25; s=Peca().cil(x,y,0,.16*e,.8*e,TRO,.13*e,8)
    for k in range(5): r=(1.05-.19*k)*e; z=(.55+.55*k)*e; s.cil(x,y,z,r,.85*e,PIN,.12*e,11,rz=k); neve and s.cil(x,y,z+.3*e,r*.72,.58*e,NEVE,.08*e,11,rz=k)
    s.fecha('arv',y,['c',x,y,.26*e])
def palma(x,y,e):
    s=Peca(); P=[(x+.05*e*k*k,y,.55*e*k) for k in range(6)]; [s.linha([a,b],.15*e-.012*i,TRO if i%2 else MAD,8) for i,(a,b) in enumerate(zip(P,P[1:]))]; T=Vector(P[-1])
    for k in range(9):
        a=k*math.tau/9; d=Vector((math.cos(a),math.sin(a)*.9,0)); q=Vector((-d.y,d.x,0))*.22*e; p=[T,T+d*.7*e+Vector((0,0,.32*e)),T+d*1.3*e+Vector((0,0,.12*e)),T+d*1.75*e-Vector((0,0,.45*e))]
        for i,(u,v) in enumerate(zip(p,p[1:])): w0,w1=(.3,1)[min(i,1)],(1,.8,.05)[i]; s.add([u-q*w0,v-q*w1,v+q*w1,u+q*w0],[(0,1,2,3)],FOL[k%2])
    s.fecha('palmeira',y,['c',x,y,.2*e])
def morta(x,y,e,m=None):
    m=m or SECA; s=Peca().linha([(x,y,0),(x+.1*e,y,e),(x-.1*e,y,2*e),(x+.2*e,y,2.9*e)],.14*e,m,7)
    for z,dx,dz in((1.2,.9,.8),(1.6,-1,.7),(2.1,.6,.7),(2.3,-.5,.6)): s.linha([(x,y,z*e),(x+dx*.6*e,y-.1,(z+dz*.4)*e),(x+dx*e,y-.15,(z+dz)*e)],.06*e,m,5)
    s.fecha('tronco',y,['c',x,y,.26*e])
def mesa(x,y,rx,ry,h,ms,topo):
    k=max(3,round(h/.45)); Peca().mesa(x,y,-.1,rx,ry,[h/k*rs(.8,1.2) for _ in range(k)],ms,.26,topo=topo,inc=.035,n=28).fecha('mesa',y-ry*.9)
    for i in range(6): a=i*math.tau/6; COL.append(['c',x+math.cos(a)*rx*.52,y+math.sin(a)*ry*.52,min(rx,ry)*.55])
    COL.append(['c',x,y,min(rx,ry)*.8])
def gcogu(x,y,e,m):
    s=Peca().cil(x,y,0,.3*e,1.7*e,CAULE,.2*e,10); s.cil(x,y,1.55*e,1.15*e,.3*e,m,1.0*e,18).cil(x,y,1.85*e,1.0*e,.3*e,m,.62*e,18).cil(x,y,2.15*e,.62*e,.18*e,m,.2*e,18)
    for k in range(7): a=k*.9; s.pedra(x+math.cos(a)*.66*e,y+math.sin(a)*.6*e,1.98*e,(.13*e,.13*e,.07*e),CAULE,.05,1)
    s.fecha('gcogu',y,['c',x,y,.3*e])
def cristal(x,y,e,m):
    s=Peca()
    for k in range(6): a=k*2.4; r=.24*e*math.sqrt(k); h=rs(.7,1.8)*e*(1-.09*k); s.cil(x+math.cos(a)*r,y+math.sin(a)*r,-.05,.2*e,h*.7,m,.24*e,6,rx=rs(-.25,.25),ry=math.cos(a)*.3).cil(x+math.cos(a)*r*1.1+math.sin(math.cos(a)*.3)*h*.66,y+math.sin(a)*r,h*.64,.24*e,h*.4,m,0,6,ry=math.cos(a)*.3)
    s.fecha('cristal',y,['c',x,y,.42*e]); BR.append((x,y,.6*e,'l'))
def coral(x,y,e,m):
    s=Peca()
    for k in range(7): a=k*.9; d=.5*e*rs(.5,1); s.linha([(x,y,0),(x+math.cos(a)*d*.5,y+math.sin(a)*d*.4,.5*e),(x+math.cos(a)*d,y+math.sin(a)*d*.7,rs(.8,1.3)*e)],.1*e,m,6)
    s.fecha('coral',y,['c',x,y,.3*e])
def junco(x,y): s=Peca(); [s.linha([(x+rs(-.3,.3),y+rs(-.15,.15),0),(x+rs(-.4,.4),y,rs(.6,1.1))],.025,FOL[1],4) for _ in range(9)]; [s.cil(x+rs(-.3,.3),y,.75,.05,.25,TRO,.05,6) for _ in range(3)]; s.fecha('junco',y)
def coluna(x,y,h,m=None):
    m=m or PED2; s=Peca().cx(x,y,.14,.95,.95,.28,m).cil(x,y,.28,.34,h,m,.31,12); [s.cil(x,y,.5+k*.6,.37,.07,m,None,12) for k in range(int(h/.6))]
    (h>2 and s.cx(x,y,.36+h,.9,.9,.24,m)) or s.pedra(x+.05,y,.3+h,(.33,.33,.16),m,.4); s.fecha('coluna',y-.3,['c',x,y,.5])
def arco(x,y,m=None):
    m=m or PED2; s=Peca()
    for l in(-1,1): s.cx(x+l*1.4,y,.15,.9,.8,.3,m); [s.cx(x+l*1.4,y,.5+k*.44,.62,.55,.42,m,rz=rs(-.05,.05)) for k in range(5)]
    for k in range(7): a=math.pi*(k+.5)/7; s.cx(x+math.cos(a)*1.4,y,2.55+math.sin(a)*1.0,.6,.55,.46,m,ry=-a+math.pi/2)
    s.fecha('arco',y-.3,[['r',x-1.8,y-.35,x-1.0,y+.35],['r',x+1,y-.35,x+1.8,y+.35]])
def murete(x,y,n,m=None):
    m=m or PED2; s=Peca()
    for k in range(n):
        for z in range(max(1,3-k//2)): s.cx(x+k*.72+(z%2)*.3,y+.03*k,.24+z*.46,.7,.5,.44,m,rz=rs(-.04,.04))
    s.fecha('muro',y-.25,['r',x-.4,y-.3,x+n*.72,y+.35])
def tumulo(x,y,cruz=0):
    s=Peca().cx(x,y-.45,.05,.62,1.1,.1,SECA)
    (s.cx(x,y+.12,.5,.14,.14,1.0,PED).cx(x,y+.12,.72,.55,.14,.14,PED)) if cruz else (s.cx(x,y+.12,.36,.6,.18,.72,PED).cil(x,y+.21,.7,.3,.18,PED,.3,12,rx=math.pi/2)); s.fecha('tumulo',y,['r',x-.3,y,x+.3,y+.25])
def tenda(x,y,e,c,c2):
    s=Peca(); n=10
    for k in range(n):
        a,b=k*math.tau/n,(k+1)*math.tau/n; r=1.7*e; h=2.7*e; s.add([(x+math.cos(a)*r,y+math.sin(a)*r,0),(x+math.cos(b)*r,y+math.sin(b)*r,0),(x+math.cos(b)*.14,y+math.sin(b)*.14,h),(x+math.cos(a)*.14,y+math.sin(a)*.14,h)],[(0,1,2,3)],c if k%2 else c2); a+=.3; s.linha([(x+math.cos(a)*r*1.02,y+math.sin(a)*r*1.02,0),(x-math.cos(a)*.24,y-math.sin(a)*.24,h+.55*e)],.05,MAE,5)
    s.add([(x-.5*e,y-1.66*e,0),(x+.5*e,y-1.66*e,0),(x,y-.95*e,1.35*e)],[(0,1,2)],PRE).linha([(x-.55*e,y-1.7*e,0),(x,y-.98*e,1.42*e),(x+.55*e,y-1.7*e,0)],.05,OSSO); s.fecha('tenda',y-1.5*e,['c',x,y,1.55*e])
def barraca(x,y,c): s=Peca().add([(x-1,y-.8,0),(x-1,y+.8,0),(x,y+.8,1.5),(x,y-.8,1.5)],[(0,1,2,3)],c).add([(x+1,y-.8,0),(x+1,y+.8,0),(x,y+.8,1.5),(x,y-.8,1.5)],[(0,3,2,1)],c).add([(x-1,y+.8,0),(x+1,y+.8,0),(x,y+.8,1.5)],[(0,1,2)],PRE).linha([(x,y-.95,1.5),(x,y+.95,1.5)],.05,MAE).linha([(x-1.05,y-.82,0),(x,y-.82,1.6),(x+1.05,y-.82,0)],.045,MAE); s.fecha('barraca',y-.7,['r',x-1,y-.75,x+1,y+.8])
def estacas(x,y,n):
    s=Peca(); [s.cil(x+k*.34,y,0,.14,rs(1.25,1.6),MAD if k%3 else MAE,.13,7).cil(x+k*.34,y,1.5,.14,.35,MAE,0,7) for k in range(n)]; s.linha([(x,y-.16,.8),(x+(n-1)*.34,y-.16,.8)],.05,SECA).fecha('estacas',y-.15,['r',x-.15,y-.15,x+n*.34-.2,y+.15])
def braseiro(x,y): s=Peca().cil(x,y,0,.34,.14,FER,.3).cil(x,y,.1,.1,.75,FER).cil(x,y,.8,.2,.3,FER,.44).cil(x,y,1.06,.36,.1,FOGO,.3).cil(x,y,1.1,.2,.42,FOGO,0,7); s.fecha('braseiro',y,['c',x,y,.36]); BR.append((x,y,1.15,'b'))
def caveira(x,y,e=1):
    s=Peca().pedra(x,y+.7*e,.8*e,(1.15*e,e,.8*e),OSSO,.12,3)
    for k in range(5): q=1-k*.13; s.pedra(x,y+(-.1-k*.5)*e,(.62-k*.06)*e,(.78*q*e,.5*e,.5*q*e),OSSO,.1,2)
    for l in(-1,1):
        s.add([(x+l*.25*e,y-.3*e,1.12*e),(x+l*.95*e,y+.15*e,1.3*e),(x+l*.98*e,y-.2*e,.8*e),(x+l*.45*e,y-.52*e,.78*e)],[(0,1,2,3)],PRE); P=[(x+l*.8*e,y+1.1*e,1.1*e),(x+l*1.7*e,y+1.5*e,1.5*e),(x+l*2.4*e,y+1.3*e,2.2*e),(x+l*2.3*e,y+.8*e,3.4*e)]; [s.linha([a,b],(.36-.08*i)*e,OSSO,8) for i,(a,b) in enumerate(zip(P,P[1:]))]
    s.fecha('caveira',y-1.9*e,[['c',x,y+.6*e,1.25*e],['c',x,y-.7*e,.8*e],['c',x,y-1.7*e,.6*e]])
def costelas(x,y,e=1):
    s=Peca()
    for i in range(5):
        v=y+i*.75*e
        for l in(-1,1): s.linha([(x+l*.15*e,v,.25*e),(x+l*(1.35-i*.12)*e,v,e),(x+l*(1.3-i*.12)*e,v-.05,(1.9-i*.15)*e),(x+l*.7*e,v-.1,(2.5-i*.2)*e)],.1*e,OSSO,6)
    s.fecha('costelas',y,['r',x-.4*e,y,x+.4*e,y+3*e])
def lua(x,y):   # altar da lua
    s=Peca().cil(x,y,0,1.5,.25,PED,1.4,16).cil(x,y,.25,1.1,.2,FER,1.05,16).cil(x,y,.45,.5,1.0,PED,.35,8)
    P=[(x+math.cos(a)*.62,y,2.2+math.sin(a)*.62) for a in[math.radians(d) for d in range(50,311,20)]]; s.linha(P,.13,CRIS[1],7).fecha('altar',y-1.2,['c',x,y,1.4]); BR.append((x,y,2.2,'b2'))
def anjo(x,y):   # estátua de renascer
    B=PED2; s=Peca().cx(x,y,.2,1.5,1.3,.4,PED).cx(x,y,.55,1.1,.95,.3,B).cil(x,y,.7,.4,1.4,B,.2,12).cil(x,y,1.7,.26,.6,B,.22,10).pedra(x,y,2.5,(.2,.2,.22),B,.05)
    for l in(-1,1): [s.add([(x+l*.12,y+.2,2.1-k*.15),(x+l*(.95-k*.12),y+.3,2.9-k*.4),(x+l*(.85-k*.1),y+.3,2.45-k*.42),(x+l*.12,y+.2,1.9-k*.2)],[(0,1,2,3)],B) for k in range(3)]
    s.cil(x,y-.36,1.65,.13,.1,OURO,.2,9).cil(x,y-.36,1.75,.12,.32,CRIS[1],0,7).fecha('anjo',y-.6,['r',x-.75,y-.65,x+.75,y+.65]); BR.append((x,y-.36,1.8,'b2')); return (x,y)
def porta_dg(x,y,m=None,c=None):   # entrada de masmorra
    m=m or PED; s=Peca()
    for a in range(11): u=math.pi*a/10; s.pedra(x+math.cos(u)*1.75,y+.5,.5+math.sin(u)*2.0,(.62,.6,.58),m,.35)
    s.cx(x,y+.7,1.1,2.8,.3,2.4,PRE).cx(x,y+.2,1.05,2.2,.2,2.1,PRE)
    for l in(-1,1): s.cx(x+l*1.15,y,1.1,.34,.4,2.2,PED2)
    s.cx(x,y,2.3,2.9,.46,.36,PED2).pedra(x,y-.25,2.32,(.2,.12,.2),c or CRIS[0],.05); [s.cx(x,y-.3-k*.35,.1-.03*k,2.4+k*.3,.4,.14,PED2) for k in range(2)]; s.fecha('porta_dg',y-.2,['r',x-2.1,y-.1,x+2.1,y+1.1]); PORTAS.append((x,y-.55,'dg')); BR.append((x,y-.3,1.2,'b2'))
def naufragio(x,y):
    s=Peca()
    for k in range(9): t=-1+k/4; [s.linha([(x+t*2.6,y,.1),(x+t*2.6,y+l*.8*(1-t*t*.5),.6),(x+t*2.6,y+l*.95*(1-t*t*.5),1.3+rs(-.5,.2))],.08,MAE,5) for l in(-1,1)]
    for z in(.35,.75): s.cx(x,y-.86,z,4.2,.08,.32,MAD,rz=.04)
    s.linha([(x-2.8,y,.12),(x+2.8,y,.12)],.12,MAE).linha([(x+.4,y,.2),(x+1.6,y+.3,3.2)],.1,MAE).add([(x+1.0,y+.1,1.8),(x+1.6,y+.3,3.1),(x+2.7,y,2.0)],[(0,1,2)],LON[0]).fecha('naufragio',y-.9,['r',x-2.6,y-.9,x+2.6,y+.8])
def totem(x,y): s=Peca().cil(x,y,0,.3,2.2,MAD,.26,8); [s.cx(x,y-.2,.5+k*.7,.62,.3,.5,(LON[1],MAE,OURO)[k]) for k in range(3)]; [s.linha([(x+l*.2,y,2.1),(x+l*.8,y,2.6)],.07,OSSO) for l in(-1,1)]; s.fecha('totem',y-.2,['c',x,y,.32])
def casa_elfa(x,y,e,paredes,tel,nome='casa'):   # torre redonda com telhado em cone curvo
    r=1.6*e; s=Peca().cil(x,y,0,r*1.12,.3,PED2,r*1.08,18).cil(x,y,.3,r,2.3,paredes,r*.94,18)
    for k in range(6): q=r*1.35*(1-k/6.6)**1.15; s.cil(x,y,2.45+k*.42,q,.46,tel[k%len(tel)],r*1.35*max(0,1-(k+1)/6.6)**1.15,18)
    s.cil(x,y,4.95,.08,.8,OURO,.02,6)
    for a in(-1,1): X=x+a*r*.6; s.cx(X,y-r*.82,1.5,.42,.2,.8,MAE).cx(X,y-r*.86,1.5,.28,.2,.62,VID); BR.append((X,y-r*.86,1.5,'l'))
    s.cx(x,y-r*.98,.98,.9,.2,1.5,MAE).cil(x,y-r*.9,1.7,.45,.2,MAE,.45,12,rx=math.pi/2).cx(x,y-r*1.04,.92,.68,.14,1.3,MAD).cx(x,y-r*1.15,.1,1.1,.6,.2,PED2); PORTAS.append((x,y-r*1.15-.35,nome)); s.fecha(nome,y-r,['c',x,y,r*1.08])
def casa_barro(x,y,w,d,h,m,nome='casa'):
    s=Peca().cx(x,y,h/2,w,d,h,m).cx(x,y,h+.06,w+.16,d+.16,.12,MAD); [s.cx(x+a*(w/2),y+b*(d/2),h+.2,.3,.3,.5,m) for a in(-1,1) for b in(-1,1)]; yf=y-d/2; [s.cil(x-w/2+.4+k*(w-.8)/4,yf,h-.35,.08,.45,MAE,.08,7,rx=math.pi/2) for k in range(5)]
    s.cx(x,yf-.04,.85,.95,.1,1.6,MAE).cx(x,yf-.08,.8,.72,.1,1.4,PRE).add([(x-.8,yf-.05,1.9),(x+.8,yf-.05,1.9),(x+.9,yf-.95,1.55),(x-.9,yf-.95,1.55)],[(0,1,2,3)],random.choice(LON[1:]))
    for a in(-1,1): s.cx(x+a*w*.32,yf-.04,1.3,.5,.1,.6,VID).cx(x+a*w*.32,yf-.07,1.3,.06,.1,.6,MAE); BR.append((x+a*w*.32,yf,1.3,'l'))
    PORTAS.append((x,yf-.45,nome)); s.fecha(nome,yf,['r',x-w/2,yf-.05,x+w/2,y+d/2])
def poco(x,y,m=None): s=Peca().cil(x,y,0,.8,.7,PED2,.8,14).cil(x,y,.55,.62,.12,m or CRIS[1],.62,14); [s.cx(x+l*.7,y,1.1,.12,.12,1.5,MAE) for l in(-1,1)]; s.cx(x,y,1.9,1.9,1.1,.12,MAD).fecha('poco',y-.7,['c',x,y,.85])
def banca(x,y,c1,c2=None):
    c2=c2 or LON[0]; s=Peca(); [s.cx(x+a,y+b,.85 if b>0 else .75,.1,.1,1.7 if b>0 else 1.5,MAE) for a in(-.9,.9) for b in(-.45,.45)]; [s.cx(x-1.05+k*.42,y-.05,1.62,.42,1.35,.07,(c1,c2)[k%2],rx=.18) for k in range(6)]; s.cx(x,y-.1,.55,1.9,.7,.12,MAD).cx(x,y-.42,.28,1.9,.06,.5,MAE); [s.pedra(x-.75+(k%6)*.3,y-.28+(k//6)*.28,.68,(.11,.11,.1),random.choice(FLO+[OURO]),.1,1) for k in range(12)]; s.fecha('banca',y-.45,['r',x-1.05,y-.5,x+1.05,y+.45])
def poste2(x,y,m=None): Peca().cil(x,y,0,.2,.25,PED,.14,8).cil(x,y,.2,.06,1.6,FER).cx(x,y,1.95,.26,.26,.36,m or VID).cil(x,y,2.13,.24,.2,FER,0,8).fecha('poste',y,['c',x,y,.14]); BR.append((x,y,1.95,'l'))
def espinho(x,y,e,m=None): s=Peca(); [s.linha([(x,y,0),(x+math.cos(a)*.45*e,y+math.sin(a)*.3*e,rs(.3,.75)*e)],.028,m or SECA,4) for a in[rs(0,6.28) for _ in range(12)]]; s.fecha('espinho',y)
def cacto(x,y,e):
    G=FOL[1]; s=Peca().cil(x,y,0,.24*e,1.7*e,G,.2*e,9).pedra(x,y,1.7*e,(.22*e,.22*e,.2*e),G,.05); [s.linha([(x,y,z*e),(x+l*.6*e,y,z*e+.1*e),(x+l*.62*e,y,(z+.7)*e)],.14*e,G,8) for l,z in((-1,.7),(1,1.0))]; s.cx(x,y-.05,1.95*e,.16,.16,.14,FLO[0]).fecha('cacto',y,['c',x,y,.32*e])
def altar(x,y): s=Peca().cx(x,y,.12,3.2,2.4,.24,PED2).cx(x,y,.34,2.4,1.7,.22,PED2).cx(x,y,.7,1.3,.7,.6,PED).cx(x,y,1.03,1.5,.85,.12,PED2).cil(x,y,1.1,.16,.4,FOGO,0,7); s.fecha('altar',y-1.1,['r',x-1.6,y-1.2,x+1.6,y+1.2]); BR.append((x,y,1.3,'b'))
def piramide(x,y):
    s=Peca()
    for k in range(6): s.cx(x,y,.45+k*.8,8-k*1.25,6-k*.95,.82,PED2 if k%2 else MAD)
    for k in range(12): s.cx(x,y-3.1+k*.24,.2+k*.4,1.6,.34,.42,PAR)
    s.cx(x,y+.4,5.4,1.6,1.3,1.2,PED2).cx(x,y-.3,5.35,.8,.1,.9,PRE).cx(x,y+.4,6.1,2,1.6,.24,OURO).fecha('piramide',y-3,['r',x-4,y-3,x+4,y+3])
from modelos2 import *
from modelos3 import *
from modelos4 import *

import os as _o5
if _o5.environ.get('EXTRAI'): from modelos5 import casa_elfa,casa_barro,torre_vigia
