"""Objetos v2: cercas, barris, postes, fogueiras, barracas, poço, ruínas, tendas, casas élficas e de barro, entradas de masmorra."""
import modelos2 as M2
from modelos2 import *
from modelos2 import _rocha
from kit import OURO,PRE,OSSO,LON,NEVE,PIN,CRIS,CHAP,CAULE,SECA,COR,M3
ESC3=mat('esc3',(38,30,46)); COBRE=mat('cobre3',(188,112,72)); CARV=mat('carv3',(46,38,44)); BRASA=mat('brasa3',(255,96,44)); FOG2=mat('fog32',(255,206,96)); CORDA=mat('corda3',(186,150,100)); AGUAP=mat('aguap3',(82,164,204)); AGUA2=mat('aguap32',(168,222,238))
def chama(s,x,y,z,r,h,n=7):   # labareda em línguas, de fora (laranja) para dentro (amarela)
    for m,q,g,k0 in((BRASA,1,.8,0),(FOGO,.78,1,.5),(FOG2,.5,.72,.2)):
        with cor_unica(s):
            for k in range(n):
                a=(k+k0)*TAU/n; R=r*q; H=h*g*(.62+.38*((k*7+int(k0*10))%5)/4); p=V3((x+math.cos(a)*R*.62,y+math.sin(a)*R*.55-(1-q)*.12,z)); l=V3((1,0,0))*R*.42; s.add([p-l,p+l,p+l*.9+V3((0,-.02,H*.4)),p+V3((R*.22*(-1)**k,-.02,H)),p-l*.9+V3((0,-.02,H*.4))],[(0,1,2,3,4)],m)
def aro(s,x,y,z,r,h,m,n=14): s.cil(x,y,z,r,h,m,r,n)
def tabuas(s,x,y,z,w,h,m,eixo='x',n=None,e=.06,g=.02):   # painel de tábuas em pé
    n=n or max(2,round(w/.2))
    for k in range(n): q=-w/2+(k+.5)*w/n; s.cx(*((x+q,y,z+rs(-g,g)) if eixo=='x' else (x,y+q,z+rs(-g,g))),*((w/n*.96,e,h) if eixo=='x' else (e,w/n*.96,h)),tom(m,R_.choice((-1,0,0,1))) if m.name+'~0' in bpy.data.materials and 0 else m)
def pano(s,P,m,esp=.0): s.add([tuple(p) for p in P],[tuple(range(len(P)))],m)
def neve_em(s,x,y,z,a,b): s.pedra(x,y,z,(a,b,.07),NEVE,.05,2)
@novo(nat.cerca)
def cerca(P,m=None,h=.7):
    s=Peca(); m=m or MAD; m2=tom(m,1) if m is not MAD else m
    for (a,b),(c,d) in zip(P,P[1:]):
        L=math.hypot(c-a,d-b); n=max(1,round(L/1.1)); rz=math.atan2(d-b,c-a); hz=abs(c-a)>abs(d-b)
        for k in range(n+1): X=a+(c-a)*k/n; Y=b+(d-b)*k/n; q=rs(-.03,.05); s.cil(X,Y,0,.085,h+q,m,.075,8).cil(X,Y,h+q-.01,.085,.09,m,.012,8).cil(X,Y,h*.62,.094,.05,CORDA,.094,8); k%2 and s.pedra(X+.1,Y-.09,.03,(.09,.07,.06),PED,.3,1); M2.pe(s,X,Y,.1,2,.2)
        for z in(.28,.56):
            for k in range(n): A=(a+(c-a)*k/n,b+(d-b)*k/n); B=(a+(c-a)*(k+1)/n,b+(d-b)*(k+1)/n); s.cx((A[0]+B[0])/2,(A[1]+B[1])/2-(.07 if hz else 0),z*h/.7+rs(-.015,.015),L/n*1.04,.05,.13,m,rz=rz,ry=rs(-.025,.025))
    s.fecha('cerca',min(p[1] for p in P))
def _barril(s,x,y,z=0,e=1,m=None):
    m=m or MAD; n=12
    with cor_unica(s): [s.cil(x,y,z+h*e,r0*e,dh*e,m,r1*e,n) for h,dh,r0,r1 in((0,.16,.205,.25),(.16,.28,.25,.25),(.44,.16,.25,.205))]
    [s.cil(x,y,z+h*e,r*e,.05*e,FER,r*e,n) for h,r in((.06,.235),(.2,.262),(.36,.262),(.5,.235))]; s.cil(x,y,z+.585*e,.18*e,.02*e,MAE,.18*e,n).cx(x,y,z+.605*e,.34*e,.05*e,.02*e,MAD)
@novo(nat.barril,1)
def barril(s,x,y,e=1): _barril(s,x,y,0,e)
def _caixa(s,x,y,z,e,rz=0,m=None):
    m=m or MAD; c,q=math.cos(rz),math.sin(rz); R=lambda a,b:(x+a*c-b*q,y+a*q+b*c); s.cx(x,y,z+e/2,e*.92,e*.92,e*.94,MAE,rz=rz)
    for k in range(4): s.cx(*R(0,-e*.47),z+e*(.14+.24*k),e*.98,e*.07,e*.21,m,rz=rz)
    for k in range(4): s.cx(*R(e*(-.36+.24*k),0),z+e*.97,e*.22,e*.98,e*.06,m,rz=rz)
    for l in(-1,1): s.cx(*R(l*e*.44,-e*.5),z+e/2,e*.13,e*.09,e*1.0,tom(MAD,1) if 0 else MAE,rz=rz); s.cx(*R(l*e*.44,0),z+e*1.0,e*.13,e*1.02,e*.07,MAE,rz=rz); [s.pedra(*R(l*e*.44,-e*.555),z+e*h,(.022,.02,.022),FER,0,1) for h in(.1,.9)]; s.cx(*R(l*e*.485,0),z+e/2,e*.07,e*.98,e*.94,m,rz=rz)
    a,b=R(-e*.36,-e*.525),R(e*.36,-e*.525); s.linha([(a[0],a[1],z+e*.12),(b[0],b[1],z+e*.88)],e*.05,MAE,4)
@novo(nat.caixote,1)
def caixote(s,x,y,e=.6,z=0,rz=0): _caixa(s,x,y,z,e,rz)
def lanterna(s,x,y,z,e=1,m=None): s.cx(x,y,z,.2*e,.2*e,.25*e,m or VID).cx(x,y-.105*e,z,.03*e,.02*e,.25*e,FER).cil(x,y,z+.125*e,.2*e,.13*e,FER,.03*e,8).cil(x,y,z-.17*e,.15*e,.05*e,FER,.15*e,8).cil(x,y,z+.24*e,.03*e,.07*e,FER,.03*e,6); [s.cx(x+a*.1*e,y-.1*e,z,.03*e,.03*e,.26*e,FER) for a in(-1,1)]; s.pedra(x,y-.1*e,z-.02,(.05*e,.02,.07*e),M2.VDE,0,1)
@novo(nat.poste)
def poste(x,y):
    s=Peca().cx(x,y,.95,.14,.14,1.9,MAE).cx(x+.18,y,1.8,.66,.1,.1,MAE).linha([(x+.02,y-.02,1.4),(x+.3,y-.02,1.76)],.04,MAE,5).cil(x,y,1.88,.09,.12,MAE,.01,6).cil(x,y,1.05,.1,.07,FER,.1,8).cil(x,y,.0,.17,.2,PED,.12,8).cil(x+.4,y,1.66,.015,.12,FER,.015,4); lanterna(s,x+.4,y,1.45); M2.pe(s,x,y,.15,3,.2); s.fecha('poste',y)
@novo(kit.poste2)
def poste2(x,y,m=None):
    s=Peca().cil(x,y,0,.25,.1,PED,.24,10).cil(x,y,.1,.17,.22,FER,.1,10).cil(x,y,.3,.055,1.45,FER,.045,8); [s.cil(x,y,z,.085,.05,FER,.085,8) for z in(.42,1.1,1.68)]; [s.linha([(x+l*.02,y-.02,1.5),(x+l*.17,y-.02,1.56),(x+l*.2,y-.02,1.68)],.022,FER,5) for l in(-1,1)]; lanterna(s,x,y,1.95,1.25,m); M2.pe(s,x,y,.22,3,.2); s.fecha('poste',y)
@novo(nat.fogueira)
def fogueira(x,y):
    s=Peca().cil(x,y,.0,.5,.03,CARV,.46,14)
    for k in range(11): a=k*TAU/11; s.pedra(x+math.cos(a)*.56,y+math.sin(a)*.54,.09,(rs(.14,.2),rs(.13,.17),rs(.12,.17)),PED if k%3 else PED2,.3,2)
    for k in range(6): a=k*TAU/6+.3; s.linha([(x+math.cos(a)*.42,y+math.sin(a)*.4,.05),(x-math.cos(a)*.03,y-math.sin(a)*.03,.44)],.068,TRO if k%2 else CARV,7)
    for k in range(9): a=k*2.4; s.pedra(x+math.cos(a)*.24*(k%3)/2,y+math.sin(a)*.24*(k%3)/2,.07,(.07,.07,.05),BRASA if k%2 else CARV,.2,1)
    chama(s,x,y-.04,.1,.3,.86,6); s.fecha('fogueira',y-.3)
@novo(kit.braseiro)
def braseiro(x,y):
    s=Peca()
    for k in range(3): a=k*TAU/3-math.pi/2; s.linha([(x+math.cos(a)*.34,y+math.sin(a)*.3,0),(x+math.cos(a)*.1,y+math.sin(a)*.1,.5),(x+math.cos(a)*.3,y+math.sin(a)*.28,.86)],.04,FER,6).pedra(x+math.cos(a)*.34,y+math.sin(a)*.3,.04,(.07,.07,.05),FER,0,1)
    aro(s,x,y,.44,.13,.06,FER); s.cil(x,y,.72,.2,.26,FER,.43,14).cil(x,y,.96,.47,.08,tom(FER,2),.47,14).cil(x,y,1.02,.38,.04,CARV,.38,12); [s.pedra(x+math.cos(k*2.4)*.24,y+math.sin(k*2.4)*.22,1.07,(.08,.08,.05),BRASA if k%3 else CARV,.2,1) for k in range(7)]; chama(s,x,y-.02,1.06,.27,.62,6); s.fecha('braseiro',y)
@novo(nat.moinho)
def moinho(MX,MY):
    s=Peca().cil(MX,MY,0,1.62,.5,PED2,1.55,20).cil(MX,MY,.4,1.42,3.4,nat.PAR,1.0,20)
    for k in range(22): a=math.pi+(k+.5)*math.pi/22; s.pedra(MX+math.cos(a)*1.58,MY+math.sin(a)*1.58,.24,(.17,.12,.2),PED if k%3==0 else PED2,.16,2)
    for z in(1.5,2.75,3.72): r=1.42-(z-.4)*.1235; s.cil(MX,MY,z,r+.05,.14,MAE,r+.04,20)
    for k in range(9): a=math.pi+(k+.0)*math.pi/8; r=lambda z:1.44-(z-.4)*.1235; s.linha([(MX+math.cos(a)*r(.45),MY+math.sin(a)*r(.45),.45),(MX+math.cos(a)*r(3.75),MY+math.sin(a)*r(3.75),3.75)],.055,MAE,5)
    H0=1.62
    for i in range(6):   # chapéu de telhinhas
        r0=1.34*(1-i/6.4); r1=1.34*(1-(i+1)/6.4); zi=3.78+i*.26; n=max(6,int(r0*TAU/.32)); s.cil(MX,MY,zi,r0*.95,.27,tom(AZ[0],-2),r1*.95,20)
        for k in range(n): a=(k+.5*(i%2))*TAU/n; d=V3((math.cos(a),math.sin(a),0)); math.sin(a)<.35 and telha(s,V3((MX,MY,zi+.3))+d*r1*.98,V3((-d.y,d.x,0)),(d*.75+V3((0,0,.7))).normalized(),TAU*r0/n*1.0,.42,.05,tom(R_.choice(AZ),R_.choice((0,0,0,1,-1))))
    s.cil(MX,MY,5.3,.08,.5,LATAO,.02,6).pedra(MX,MY,5.34,(.13,.13,.13),LATAO,0,2)
    M2.porta(s,MX,MY-1.4,.72,1.2,.28); M2.degraus_(s,MX,MY-1.42); M2.janela(s,MX,MY-1.16,2.35,.5,.5); M2.lampiao(s,MX+.72,MY-1.5,1.4); H=V3((MX,MY-1.5,3.7)); s.cil(MX,MY-1.05,3.7,.17,.62,MAE,.15,10,rx=math.pi/2).cil(MX,MY-1.48,3.7,.2,.1,LATAO,.2,12,rx=math.pi/2)
    for k in range(4):
        a=k*math.pi/2+.5; d=V3((math.cos(a),0,math.sin(a))); p=V3((-d.z,0,d.x)); f=V3((0,-.035,0)); s.linha([H,H+d*2.72],.06,MAE,6).linha([H+d*.62+p*.66,H+d*2.66+p*.66],.03,MAE,5)
        with cor_unica(s): [s.add([H+d*(.7+j*.32)+p*.02,H+d*(1.0+j*.32)+p*.02,H+d*(1.0+j*.32)+p*.64+f*.6,H+d*(.7+j*.32)+p*.64+f*.6],[(0,1,2,3)],nat.VELA if j%2 else tom(nat.VELA,-1)) for j in range(6)]
        [s.linha([H+d*(.7+q*.325)+f*1.4,H+d*(.7+q*.325)+p*.66+f*1.4],.024,MAD,4) for q in range(7)]
    M2.hera(s,MX-1.0,MY-1.12,.3,2.4,.2,34); s.fecha('moinho',MY-1.5)
# ---------- ruínas
@novo(kit.coluna)
def coluna(x,y,h,m=None):
    m=m or PED2; n=16; s=Peca().cx(x,y,.07,1.0,1.0,.14,m).cx(x,y,.2,.86,.86,.13,m).cil(x,y,.26,.41,.09,m,.36,16)
    with cor_unica(s):   # fuste canelado
        q=[(x+math.cos(k*TAU/n)*.33*(1 if k%2 else .87),y+math.sin(k*TAU/n)*.33*(1 if k%2 else .87)) for k in range(n)]; z1=.34+h; T=[tom(m,k) for k in(-1,0,1)]; cj=max(1,round(h/.62))
        for j in range(cj):
            a,b=.34+h*j/cj,.34+h*(j+1)/cj-.03; g=1-.0*j
            for k in range(n): i=(k+1)%n; am=(k+.5)*TAU/n; c=max(0,min(2,int((luzf((math.cos(am),math.sin(am),.3))+.35)*2.8)))+(-1 if k%2 else 0); s.add([(*q[k],a),(*q[i],a),(*q[i],b),(*q[k],b)],[(0,1,2,3)],T[max(0,c)])
            s.cil(x,y,b,.31,.03,tom(m,-2),.31,12)
    if h>2: s.cil(x,y,z1-.02,.34,.12,m,.46,16).cx(x,y,z1+.18,.98,.98,.16,m)
    else:   # quebrada
        s.pedra(x+.05,y,z1,(.34,.34,.17),m,.45,2); [s.pedra(x+a,y+b,.12,(q_,q_*.9,q_*.75),m,.35,2) for a,b,q_ in((.72,-.3,.2),(-.66,-.42,.15),(.5,-.6,.1))]
    if cen.CAPIM: M2.hera(s,x-.12,y-.36,.2,.34+h*.75,.14,int(16*h)); M2.pe(s,x,y,.55,4,.24)
    s.fecha('coluna',y-.3)
def bloco(s,x,y,z,a,b,c,m,rz=0): s.cx(x,y,z,a*rs(.95,1.0),b*rs(.95,1.02),c*.97,m,rz=rz+rs(-.03,.03))
@novo(kit.arco)
def arco(x,y,m=None):
    m=m or PED2; s=Peca()
    for l in(-1,1):
        s.cx(x+l*1.4,y,.1,1.0,.9,.2,m).cx(x+l*1.4,y,.26,.84,.74,.14,m)
        for k in range(6): (bloco(s,x+l*1.4,y,.5+k*.36,.62,.56,.35,m) if k%2 else [bloco(s,x+l*1.4+q*.155,y,.5+k*.36,.31,.56,.35,m) for q in(-1,1)])
        s.cx(x+l*1.4,y,2.55,.82,.72,.16,m)
    for k in range(11): a=math.pi*(k+.5)/11; s.cx(x+math.cos(a)*1.4,y,2.6+math.sin(a)*1.02,.42 if k!=5 else .46,.62 if k!=5 else .72,.44 if k!=5 else .56,m,ry=-a+math.pi/2)
    s.pedra(x,y-.36,3.66,(.12,.05,.14),CRIS[1],0,1)
    if cen.CAPIM: M2.hera(s,x-1.5,y-.32,.2,2.5,.2,40); M2.hera(s,x+1.3,y-.32,1.2,2.8,.16,22); [M2.pe(s,x+l*1.4,y,.55,4,.24) for l in(-1,1)]; s.pedra(x-1.0,y-.1,3.35,(.4,.34,.1),M2.MUSG_,.3,2)
    [s.pedra(x+a,y-.6,.08,(q,q*.8,q*.7),m,.4,1) for a,q in((-.7,.12),(.75,.15),(2.1,.1))]; s.fecha('arco',y-.3)
@novo(kit.murete)
def murete(x,y,n,m=None):
    m=m or PED2; s=Peca()
    for k in range(n):
        for z in range(max(1,3-k//2)): bloco(s,x+k*.72+(z%2)*.3,y+.03*k,.24+z*.46,.7,.5,.45,m); z==max(1,3-k//2)-1 and cen.CAPIM and R_.random()<.6 and s.pedra(x+k*.72+(z%2)*.3,y+.02,.48+z*.46,(.26,.2,.06),M2.MUSG_,.3,2)
    for k in range(n+1): s.pedra(x+k*.7+rs(-.2,.2),y-rs(.32,.5),.05,(rs(.06,.13),rs(.05,.1),.08),m,.4,1)
    M2.pe(s,x+n*.36,y,.4*n,n+1,.22); cen.CAPIM and M2.hera(s,x+.1,y-.28,.1,1.2,.2,18); s.fecha('muro',y-.25)
@novo(kit.tumulo)
def tumulo(x,y,cruz=0):
    s=Peca(); elip(s,x,y-.45,.0,.34,.6,.17,SECA,12,6); [s.pedra(x+a,y+b,.06,(.07,.06,.05),PED,.3,1) for a,b in((-.36,-.2),(.36,-.3),(-.34,-.7),(.34,-.78),(0,-1.04),(.2,-.98),(-.2,-1.0))]
    if cruz: s.cx(x,y+.12,.09,.44,.3,.18,PED2).cx(x,y+.12,.62,.15,.14,1.1,PED).cx(x,y+.12,.82,.6,.13,.15,PED); [s.pedra(x+a,y+.12,z,(.1,.08,.1),PED,.05,1) for a,z in((-.31,.82),(.31,.82),(0,1.2))]
    else: s.cx(x,y+.12,.07,.78,.36,.14,PED2).cx(x,y+.12,.44,.6,.19,.62,PED).cil(x,y+.215,.74,.3,.19,PED,.3,16,rx=math.pi/2).cil(x,y+.025,.74,.21,.02,tom(PED,-1),.21,14,rx=math.pi/2); s.cx(x,y+.0,.76,.05,.03,.24,tom(PED,-2)).cx(x,y+.0,.8,.17,.03,.05,tom(PED,-2)); [s.cx(x,y+.015,z,.34-.06*k,.02,.035,tom(PED,-2)) for k,z in enumerate((.5,.4))]
    cen.CAPIM and s.pedra(x-.2,y+.04,1.0 if not cruz else .2,(.12,.1,.05),M2.MUSG_,.2,1); M2.flor5(s,x+.12,y-.18,.2,.07,FLO[2]); M2.flor5(s,x+.0,y-.22,.2,.06,FLO[3]); M2.pe(s,x,y,.4,3,.2); s.fecha('tumulo',y)
@novo(kit.altar)
def altar(x,y):
    s=Peca().cx(x,y,.1,3.2,2.4,.2,PED2).cx(x,y,.28,2.7,1.95,.18,PED).cx(x,y,.44,2.2,1.5,.16,PED2); [s.cx(x+a*.52,y,.74,.22,.62,.5,PED) for a in(-1,1)]; s.cx(x,y+.05,.72,.9,.5,.46,PED2).cx(x,y,1.04,1.6,.9,.14,PED); s.cx(x,y-.47,.9,.5,.02,.42,LON[1]).cx(x,y,1.12,.52,.94,.02,LON[1]).cx(x,y-.48,.72,.5,.02,.05,OURO)
    [s.cil(x+a,y+b,1.11,.05,h,nat.VELA,.045,8).cil(x+a,y+b,1.11+h,.035,.09,FOGO,0,6) for a,b,h in((-.62,.1,.26),(-.5,-.12,.16),(.62,.1,.24),(.5,-.14,.14))]; s.cil(x,y,1.12,.13,.05,OURO,.1,10).cil(x,y,1.17,.1,.12,OURO,.22,10); chama(s,x,y-.02,1.26,.15,.46,5)
    [s.cil(x+a*1.35,y-.95,.2,.06,.5,nat.VELA,.055,8).cil(x+a*1.35,y-.95,.7,.04,.12,FOGO,0,6).cil(x+a*1.18,y-1.0,.2,.05,.28,nat.VELA,.045,8).cil(x+a*1.18,y-1.0,.48,.035,.1,FOGO,0,6) for a in(-1,1)]; s.fecha('altar',y-1.1)
# ---------- acampamentos
@novo(kit.tenda)
def tenda(x,y,e,c,c2):
    s=Peca(); n=12; r=1.7*e; h=2.7*e; F=lambda k,t:(lambda a,R:(x+math.cos(a)*R,y+math.sin(a)*R,h*t))(k*TAU/n-math.pi/2,r*(1-t)**.86*(1-.02)+.13)
    for k in range(n):
        m=c if k%2 else c2
        if k in(0,n-1): lim=5
        with cor_unica(s):
            for j in range(6):
                t0,t1=j/6,(j+1)/6
                if k in(0,n-1) and j<3: continue
                s.add([F(k,t0),F(k+1,t0),F(k+1,t1),F(k,t1)],[(0,1,2,3)],m if j not in(4,) else tom(m,-1))
        if k not in(0,n-1): a,b=V3(F(k,.02)),V3(F(k+1,.02)); g=(a+b)/2; s.add([a,b,b+(g-b)*.3+V3((0,0,.24*e)),g+V3((0,0,.12*e)),a+(g-a)*.3+V3((0,0,.24*e))],[(0,1,2,3,4)],tom(m,-1))
        s.linha([V3(F(k,j/6))*1.0+V3((0,0,.01)) for j in range(0 if k!=0 else 3,7)],.028*e,SECA,4); a=k*TAU/n-math.pi/2+.0; s.linha([F(k,.93),(x-math.cos(a)*.26*e,y-math.sin(a)*.26*e,h+rs(.4,.62)*e)],.045*e,MAE,5)
        if k not in(0,1,n-1): q=V3(F(k,0)); d=V3((math.cos(a),math.sin(a),0)); s.linha([q+V3((0,0,.35*e)),q+d*.42*e+V3((0,0,.02))],.012,CORDA,3).cx(*(q+d*.44*e+V3((0,0,.06))),.05,.05,.16,MAE)
    # entrada: abas de couro abertas e forro escuro
    s.add([F(-1,0),F(1,0),F(1,.5),F(-1,.5)],[(0,1,2,3)],PRE); A,B,C_=V3(F(-1,0)),V3(F(1,0)),V3(F(0,.52)); o=V3((0,-.06,0))
    s.add([A+o,A.lerp(B,.26)+o*2,C_+o],[(0,1,2)],c2).add([B+o,B.lerp(A,.2)+o*2,C_+o],[(0,2,1)],c); s.linha([A+o*2,C_+o*2,B+o*2],.05*e,OSSO,6); s.pedra(*(C_+V3((0,-.14,.06))),(.16*e,.13*e,.15*e),OSSO,.05,2); [s.pedra(*(C_+V3((l*.06*e,-.14-.12*e,.08))),(.035*e,.02,.045*e),PRE,0,1).linha([C_+V3((l*.12*e,-.12,.12)),C_+V3((l*.36*e,-.16,.22)),C_+V3((l*.42*e,-.16,.46*e))],.04*e,OSSO,5) for l in(-1,1)]
    for k in range(3): q=V3(F(3+k*3 if k else 2,.45)); 
    s.pedra(x,y-r-.18,.02,(.62*e,.34*e,.03),c2,.12,3); s.fecha('tenda',y-1.5*e)
@novo(kit.barraca)
def barraca(x,y,c):
    s=Peca(); f=lambda q,t,l:V3((x+l*(1.06*(1-t)+.0-.10*math.sin(math.pi*t)),y+q,1.5*t))
    for l in(-1,1):
        for i in range(5):
            with cor_unica(s):
                for j in range(4): a,b=-.85+i*.34,-.85+(i+1)*.34; P=[f(a,j/4,l),f(b,j/4,l),f(b,(j+1)/4,l),f(a,(j+1)/4,l)]; s.add(P,[(0,1,2,3) if l>0 else (3,2,1,0)],c if i%2 else tom(c,1))
    s.add([(x-1,y+.8,0),(x+1,y+.8,0),(x,y+.8,1.48)],[(0,1,2)],PRE).add([(x-.95,y-.55,0),(x+.95,y-.55,0),(x,y-.55,1.45)],[(0,1,2)],PRE)
    for l in(-1,1): P=[f(-.86,t/4,l)+V3((0,-.02,0)) for t in range(5)]; s.add(P+[P[0].lerp(V3((x,y-.88,0)),.42),V3((x+l*.24,y-.92,.62)),V3((x+l*.04,y-.9,1.36))],[tuple(range(8)) if l>0 else tuple(range(7,-1,-1))],tom(c,-1)); s.linha([V3((x+l*.24,y-.96,.6)),V3((x+l*.6,y-.94,.66))],.025,CORDA,4)
    s.linha([(x,y-1.02,1.5),(x,y+.98,1.5)],.045,MAE,6); [s.linha([(x+l*.12,y+q,1.68),(x-l*.98,y+q,0)],.04,MAE,5) for q in(-.92,.86) for l in(-1,1)]; [s.linha([(x+l*.75,y+q,.5),(x+l*1.45,y+q-.05,.02)],.012,CORDA,3).cx(x+l*1.46,y+q-.05,.06,.05,.05,.16,MAE) for l in(-1,1) for q in(-.7,.7)]
    s.cx(x+.02,y-.95,.035,.72,.5,.05,LON[2] if c is not LON[2] else LON[1]).cil(x-.3,y-1.0,.12,.09,.62,LON[0],.09,8,ry=math.pi/2); M2.pe(s,x,y-.3,1.1,4,.22); s.fecha('barraca',y-.7)
@novo(kit.estacas)
def estacas(x,y,n):
    s=Peca()
    for k in range(n): X=x+k*.34; h=rs(1.3,1.62); q=rs(-.04,.04); s.cil(X,y+q,0,.155,h,MAD if k%3 else MAE,.14,8,ry=rs(-.03,.03)).cil(X+rs(-.01,.01),y+q,h-.02,.145,.36,tom(MAD,1),.0,8)
    for z in(.42,1.02): s.linha([(x-.1,y-.17,z),(x+(n-1)*.34+.1,y-.17,z)],.052,SECA,6); [s.cx(x+k*.34+.17,y-.18,z,.05,.1,.17,CORDA) for k in range(n-1)]
    s.linha([(x+.1,y-.2,.12),(x+(n-1)*.34-.1,y-.2,1.2)],.045,SECA,5); M2.pe(s,x+n*.17,y,.17*n,n//2+1,.22); s.fecha('estacas',y-.15)
@novo(kit.totem)
def totem(x,y):
    s=Peca().cil(x,y,0,.42,.18,PED,.36,10).cil(x,y,.1,.3,2.35,MAD,.27,12); TI=LON[1]
    for k,(z,m) in enumerate(((.5,TI),(1.2,MAE),(1.9,OURO))):
        s.cx(x,y-.08,z,.66,.56,.6,MAD if k!=1 else MAE); [s.pedra(x+l*.15,y-.37,z+.1,(.09,.04,.075),M2.VDE if k!=1 else CRIS[3],0,1).pedra(x+l*.15,y-.4,z+.1,(.035,.02,.045),PRE,0,1).cx(x+l*.16,y-.38,z+.2,.2,.06,.06,ESC3,ry=l*.35) for l in(-1,1)]; s.cx(x,y-.4,z-.03,.12,.12,.16,m).cx(x,y-.37,z-.18,.44,.06,.13,PRE); [s.cil(x+q*.09,y-.4,z-.26,.03,.12,OSSO,0,5) for q in(-2,-1,1,2)]; s.cx(x,y-.06,z+.32,.72,.62,.07,m)
    for l in(-1,1):
        with cor_unica(s): [s.add([(x+l*.3,y-.02,1.72+j*.09),(x+l*(.95-.1*j),y-.05,2.02+j*.17),(x+l*(.88-.1*j),y-.05,1.86+j*.17)],[(0,1,2)],(TI,LON[2],LON[0])[j%3]) for j in range(5)]
        s.linha([(x+l*.2,y,2.35),(x+l*.62,y,2.52),(x+l*.7,y,2.95)],.07,OSSO,6)
    [s.cx(x-.2+k*.13,y-.42,.93-.05*(k%2),.05,.03,.24,(LON[0],TI)[k%2]) for k in range(4)]; s.fecha('totem',y-.2)
# ---------- ossos, entradas, embarcação
@novo(kit.costelas)
def costelas(x,y,e=1):
    s=Peca(); T=[tom(OSSO,k) for k in(-1,0,1)]
    for i in range(7): s.pedra(x,y+i*.5*e-.1*e,.2*e,(.19*e,.23*e,.17*e),OSSO,.12,2).cil(x,y+i*.5*e-.1*e,.3*e,.06*e,.26*e,OSSO,.02,5)
    for i in range(5):
        v=y+i*.75*e
        for l in(-1,1):
            if i==3 and l>0: s.linha([(x+.15*e,v,.25*e),(x+1.0*e,v,.72*e)],.1*e,OSSO,7).pedra(x+1.05*e,v,.76*e,(.12*e,.1*e,.1*e),tom(OSSO,-1),.4,1); continue
            P=[V3((x+l*.15*e,v,.25*e)),V3((x+l*.8*e,v,.5*e)),V3((x+l*(1.35-i*.12)*e,v,1.0*e)),V3((x+l*(1.42-i*.12)*e,v-.03,1.5*e)),V3((x+l*(1.2-i*.12)*e,v-.06,(2.05-i*.17)*e)),V3((x+l*.7*e,v-.1,(2.5-i*.2)*e))]
            with cor_unica(s): [s.linha([a,b],(.125-.017*k)*e,OSSO,7) for k,(a,b) in enumerate(zip(P,P[1:]))]
    [s.pedra(x+a*e,y+b*e,.04,(.14*e,.08*e,.05*e),OSSO,.3,1) for a,b in((1.6,1.9),(-1.5,.4),(1.2,-.3))]; M2.pe(s,x,y,.5*e,3,.24); s.fecha('costelas',y)
@novo(kit.caveira)
def caveira(x,y,e=1):
    s=Peca(); elip(s,x,y+.75*e,.95*e,1.18*e,1.05*e,.85*e,OSSO,20,12); elip(s,x,y-.75*e,.62*e,.66*e,1.15*e,.46*e,OSSO,16,10); elip(s,x,y-.62*e,.2*e,.56*e,1.15*e,.2*e,tom(OSSO,-1),14,6)
    for l in(-1,1):
        elip(s,x+l*.6*e,y-.16*e,1.34*e,.44*e,.36*e,.17*e,OSSO,12,6); elip(s,x+l*.56*e,y-.36*e,1.08*e,.36*e,.26*e,.26*e,PRE,14,8); s.pedra(x+l*.56*e,y-.6*e,1.06*e,(.1*e,.05*e,.1*e),CRIS[1] if 0 else FOGO,0,2); elip(s,x+l*.2*e,y-1.72*e,.78*e,.1*e,.12*e,.09*e,PRE,8,5)
        for k in range(6): s.cil(x+l*(.3+.07*k-(.006*k*k))*e,y+(-1.72+k*.24)*e,.1*e,.02,.32*e,tom(OSSO,2),.085*e,7)
        P=[(x+l*.85*e,y+1.05*e,1.3*e),(x+l*1.45*e,y+1.45*e,1.4*e),(x+l*2.05*e,y+1.5*e,1.75*e),(x+l*2.42*e,y+1.25*e,2.35*e),(x+l*2.36*e,y+.85*e,3.3*e)]
        for i,(a,b) in enumerate(zip(P,P[1:])): s.linha([a,b],(.36-.085*i)*e,OSSO,10); s.linha([V3(a).lerp(V3(b),.45),V3(a).lerp(V3(b),.6)],(.385-.085*i)*e,tom(OSSO,-1),10)
    s.linha([(x-.1*e,y+.2*e,1.78*e),(x+.12*e,y-.05*e,1.74*e),(x+.0*e,y-.3*e,1.6*e),(x+.18*e,y-.5*e,1.35*e)],.02*e,tom(OSSO,-2),4); cen.CAPIM and s.pedra(x-.5*e,y+.9*e,1.68*e,(.4*e,.36*e,.1*e),M2.MUSG_,.3,2); M2.pe(s,x,y-.4*e,.95*e,6,.26); s.fecha('caveira',y-1.9*e)
@novo(kit.porta_dg)
def porta_dg(x,y,m=None,c=None):
    m=m or PED; c=c or CRIS[0]; s=Peca()
    for a in range(13): u=math.pi*a/12; s.pedra(x+math.cos(u)*1.85,y+.55,.45+math.sin(u)*2.05,(rs(.5,.68),.6,rs(.5,.66)),m,.38,2)
    [s.pedra(x+l*(2.1+.2*k),y+.2-.2*k,.2,(.42-.1*k,.4-.1*k,.38-.1*k),m,.4,2) for l in(-1,1) for k in range(3)]
    s.cx(x,y+.7,1.1,2.8,.3,2.4,PRE).cx(x,y+.2,1.05,2.2,.2,2.1,PRE); [s.cx(x,y+.09,.09+.12*k,1.9-.2*k,.02,.1,tom(m,-2)) for k in range(4)]
    for l in(-1,1):
        s.cx(x+l*1.15,y,.12,.56,.6,.24,PED2); [bloco(s,x+l*1.15,y,.42+k*.35,.4,.46,.35,PED2) for k in range(5)]; s.cx(x+l*1.15,y,2.12,.54,.58,.14,PED2); [s.cx(x+l*1.15,y-.24,.6+k*.4,.1,.03,.14,c) for k in range(3)]
        s.cil(x+l*1.72,y-.32,0,.16,.5,PED,.12,8).cil(x+l*1.72,y-.32,.5,.13,.16,FER,.2,9); chama(s,x+l*1.72,y-.34,.64,.13,.4,5)
        s.linha([(x+l*.95,y+.05,2.0),(x+l*.8,y+.04,1.55),(x+l*.86,y+.04,1.2)],.03,FER,4)
    for k in range(7): a=(k-3)/3; s.cx(x+a*1.12,y-.02,2.36+.34*(1-a*a),.36,.5,.36,PED2,ry=a*.45)
    s.cx(x,y-.26,2.72,.42,.12,.46,PED2); elip(s,x,y-.33,2.74,.15,.08,.18,c,8,6); [s.cx(x,y-.3-k*.35,.1-.03*k,2.4+k*.3,.4,.14,PED2) for k in range(2)]
    if cen.CAPIM: M2.hera(s,x-1.3,y-.24,.6,2.5,.2,36); s.pedra(x+.7,y+.3,2.62,(.5,.4,.12),M2.MUSG_,.3,2); s.pedra(x-1.5,y+.3,2.1,(.36,.34,.12),M2.MUSG_,.3,2)
    M2.pe(s,x-1.9,y,.5,3,.24); M2.pe(s,x+1.9,y,.5,3,.24); s.fecha('porta_dg',y-.2)
@novo(kit.naufragio)
def naufragio(x,y):
    s=Peca(); L=lambda t:.95*(1-t*t*.5)
    s.linha([(x-2.9,y,.34),(x-2.5,y,.12),(x+2.6,y,.12),(x+3.0,y,.7)],.13,MAE,7)
    for k in range(11): t=-1+k/5; q=rs(-.5,.15); [s.linha([(x+t*2.6,y,.1),(x+t*2.6,y+l*.62*L(t),.28),(x+t*2.6,y+l*L(t),.75),(x+t*2.6,y+l*1.04*L(t),1.3+q*(l<0)+.2)],.07,MAE,6) for l in(-1,1)]
    for l in(-1,1):
        for i,z in enumerate((.3,.52,.74,.96,1.18)):
            for j in range(5):
                if (l<0 and (i*3+j*5)%7 in(0,3)) or (l<0 and i==4 and j%2): continue
                t0,t1=-1+j*.4,-1+(j+1)*.4; f=.62+.38*min(1,z/.8); s.add([(x+t*2.6,y+l*(L(t)*f+.05),z+dz) for t,dz in((t0,-.1),(t1,-.1),(t1,.1),(t0,.1))],[(0,1,2,3) if l<0 else (3,2,1,0)],MAD if (i+j)%3 else MAE)
    s.linha([(x+.4,y,.2),(x+1.6,y+.3,3.2)],.11,MAE,8).linha([(x+.9,y-.25,2.0),(x+2.2,y+.55,2.3)],.05,MAD,6)
    V=[(x+.95,y-.2,1.95),(x+1.3,y+.1,1.2),(x+1.55,y+.2,1.5),(x+1.85,y+.35,1.0),(x+2.2,y+.5,2.25)]; s.add(V,[(0,1,2,3,4)],LON[0]).add([(x+1.35,y+.2,2.05),(x+1.62,y+.3,3.15),(x+2.0,y+.4,2.2)],[(0,1,2)],tom(LON[0],1)); s.linha([(x+1.6,y+.3,3.2),(x-1.6,y-.3,1.3)],.014,CORDA,3)
    _barril(s,x-1.0,y-1.25,0,.9); _caixa(s,x+1.5,y-1.35,0,.42,.4); [s.pedra(x+a,y-1.2,.04,(.11,.09,.07),PED,.35,1) for a in(-2,.2,.9)]; s.linha([(x-.5,y-1.5,.05),(x+.4,y-1.35,.06)],.05,MAD,5); s.fecha('naufragio',y-.9)
# ---------- casas de outros povos e vila
def cone_telhas(s,x,y,z,R,H,tel,n=7,curva=1.15,frente=.6):
    for i in range(n):
        r0=R*(1-i/n)**curva; r1=R*(1-(i+1)/n)**curva; zi=z+H*i/n; s.cil(x,y,zi,r0*.96,H/n,tom(tel[0],-2),max(.01,r1*.96),20); k_=max(5,int(r0*TAU/.3)); L=math.hypot(r0-r1,H/n); inc=math.atan2(H/n,r0-r1)
        for k in range(k_):
            a=(k+.5*(i%2))*TAU/k_
            if math.sin(a)>frente: continue
            d=V3((math.cos(a),math.sin(a),0)); telha(s,V3((x,y,zi+H/n+.02))+d*(r1+.01),V3((-d.y,d.x,0)),(d*math.sin(inc)+V3((0,0,math.cos(inc)))).normalized(),TAU*r0/k_*1.02,L*1.22,.05,tom(tel[(k*3+i*5+R_.randrange(2))%len(tel)],R_.choice((0,0,0,0,1,-1))))
@novo(kit.casa_elfa)
def casa_elfa(x,y,e,paredes,tel,nome='casa'):
    sv=M2.servico(nome); i_=sum(p[2]==nome for p in PORTAS)
    if M2.SERV:
        T_=M2.TELS; lun=CSM[tel[0].name][1][2]>CSM[tel[0].name][1][0]
        if sv in M2.SV_TEL: tel=dict(taverna=T_['laranja'] if not lun else T_['vinho'],artefato=T_['roxo'] if not lun else [cen._mat0('tl_mg%d'%i,c) for i,c in enumerate(((168,70,160),(190,88,180),(146,56,142),(208,112,198)))]).get(sv,T_[M2.SV_TEL[sv]])
        elif i_%3==1: tel=[cen._mat0('tl_e%d%d'%(lun,i),c) for i,c in enumerate(((70,120,178),(88,142,196),(58,102,156)) if lun else ((222,150,58),(238,172,78),(200,130,46)))]
        elif i_%3==2: tel=[cen._mat0('tl_f%d%d'%(lun,i),c) for i,c in enumerate(((112,132,190),(134,154,208),(94,112,170)) if lun else ((214,104,72),(232,126,90),(192,86,60)))]
    r=1.6*e; s=Peca().cil(x,y,0,r*1.16,.16,PED2,r*1.14,24).cil(x,y,.16,r*1.08,.18,PED,r*1.05,24).cil(x,y,.3,r,2.3,paredes,r*.94,24); s.cil(x,y,.34,r*1.03,.2,tom(paredes,-1),r*1.02,24).cil(x,y,2.36,r*1.02,.16,OURO,r*1.06,24)
    for k in range(7): a=math.pi+(k+.0)*math.pi/6; s.linha([(x+math.cos(a)*r*1.0,y+math.sin(a)*r*1.0,.3),(x+math.cos(a)*r*.96,y+math.sin(a)*r*.96,2.4)],.065,PED2 if 0 else tom(paredes,2),6).pedra(x+math.cos(a)*r*1.02,y+math.sin(a)*r*1.02,2.34,(.09,.09,.11),OURO,0,1)
    cone_telhas(s,x,y,2.42,r*1.4,2.65,tel,8); [s.linha([(x+math.cos(a)*r*1.4,y+math.sin(a)*r*1.4,2.46),(x+math.cos(a)*r*1.58,y+math.sin(a)*r*1.58,2.7)],.045,OURO,5) for a in[math.pi+k*math.pi/4 for k in range(5)]]
    s.cil(x,y,4.98,.12,.12,OURO,.1,8).cil(x,y,5.05,.05,.62,OURO,.01,6).pedra(x,y,5.3,(.1,.1,.13),CRIS[1],0,1)
    zt=3.15; yt=y-r*1.02; s.cil(x,yt+.35,zt-.2,.34,.62,paredes,.34,16).cil(x,yt+.42,zt+.42,.46,.12,OURO,.46,18); [s.linha([(x+l*.5,yt-.1,zt+.3),(x,yt-.14,zt+.86)],.06,OURO,6) for l in(-1,1)]; s.add([(x-.42,yt-.04,zt+.36),(x+.42,yt-.04,zt+.36),(x,yt-.04,zt+.84)],[(0,1,2)],paredes).cil(x,yt+.0,zt+.2,.23,.06,OURO,.23,16,rx=math.pi/2).cil(x,yt-.03,zt+.2,.17,.05,VID,.17,14,rx=math.pi/2).cx(x,yt-.09,zt+.2,.03,.02,.34,OURO).cx(x,yt-.09,zt+.2,.34,.02,.03,OURO).pedra(x,yt-.16,zt+.86,(.08,.06,.1),CRIS[1],0,1); BR.append((x,yt-.2,zt+.14,'l'))
    for a in(-1,1):
        X=x+a*r*.6; Y=y-r*.80; s.cx(X,Y-.03,1.42,.5,.14,.8,OURO).cil(X,Y+.04,1.82,.25,.14,OURO,.25,12,rx=math.pi/2).cx(X,Y-.08,1.42,.36,.12,.72,VID).cil(X,Y-.02,1.78,.18,.12,VID,.18,12,rx=math.pi/2).cx(X,Y-.15,1.5,.035,.02,.98,OURO).cx(X,Y-.15,1.5,.36,.02,.035,OURO); s.cx(X,Y-.18,.98,.6,.22,.12,tom(paredes,1)); copinha_(s,X,Y-.2,1.08,.3); [M2.flor5(s,X+rs(-.24,.24),Y-.34,1.06+rs(-.04,.08),.06,FLO[(3,2,1)[k%3]]) for k in range(5)]
    Y=y-r; s.cx(x,Y-.02,.98,.98,.2,1.42,OURO).cil(x,Y+.08,1.68,.49,.2,OURO,.49,16,rx=math.pi/2).cx(x,Y-.08,.95,.74,.14,1.3,MAD).cil(x,Y+.0,1.62,.37,.15,MAD,.37,14,rx=math.pi/2).cx(x,Y-.16,1.1,.03,.02,1.6,ESC3); [s.linha([(x+l*.08,Y-.17,.5),(x+l*.26,Y-.17,1.0),(x+l*.1,Y-.17,1.5)],.018,OURO,4).pedra(x+l*.1,Y-.18,1.0,(.04,.03,.05),OURO,0,1) for l in(-1,1)]; s.cx(x,Y-.32,.13,1.2,.5,.2,PED2).cx(x,Y-.62,.07,1.44,.36,.13,PED)
    for l in(-1,1): M2.lampiao(s,x+l*.68,Y-.26+.1,1.5); s.cil(x+l*.98,Y-.18,0,.15,.3,PED2,.2,10); copa(s,x+l*.98,Y-.18,.46,.24,.22,.22,FOL[0],.12); [M2.flor5(s,x+l*.98+rs(-.15,.15),Y-.37,.5+rs(-.08,.1),.06,FLO[3]) for _ in range(3)]
    sv and M2.enfeita(s,sv,x,y-r*.92,x,r*2.1,2.35,2.4)
    M2.hera(s,x-r*.93,y-r*.42,.3,2.3,.16,34); M2.pe(s,x,y,r*1.12,8,.22) if 0 else None; s.fecha(nome,y-r)
@novo(kit.casa_barro)
def casa_barro(x,y,w,d,h,m,nome='casa'):
    s=Peca(); yf=y-d/2; s.cx(x,y,h/2,w,d,h,m).cx(x,y,.12,w+.16,d+.16,.24,tom(m,-1)); s.cx(x,y,h-.02,w-.2,d-.2,.04,tom(m,1))
    for a,b,W,D in((0,-1,w+.1,.2),(0,1,w+.1,.2),(-1,0,.2,d+.1),(1,0,.2,d+.1)): s.cx(x+a*w/2,y+b*d/2,h+.13,W,D,.34,m)
    n=int(w/.42); [s.cx(x-w/2+(k+.5)*w/n,yf-.02,h+.35,w/n*.52,.2,.16,tom(m,1)) for k in range(n)]; s.cx(x,yf-.02,h-.18,w+.04,.08,.1,tom(m,-1)); [s.cx(x-w/2+(k+.5)*w/n,yf-.07,h-.18,.1,.02,.1,LON[2] if k%2 else LON[1],ry=.785) for k in range(n)]
    for a in(-1,1):
        for b in(-1,1): s.cx(x+a*(w/2),y+b*(d/2),h+.2,.36,.36,.56,m).cil(x+a*(w/2),y+b*(d/2),h+.48,.2,.2,tom(m,1),.03,8)
    [s.cil(x-w/2+.35+k*(w-.7)/5,yf+.02,h-.42,.07,.4,MAE,.06,8,rx=math.pi/2) for k in range(6)]
    s.cx(x,yf-.05,.95,1.12,.12,1.75,tom(m,1)).cil(x,yf+.01,1.62,.36,.14,PRE,.36,14,rx=math.pi/2).cx(x,yf-.09,.85,.72,.08,1.55,PRE).cx(x,yf-.12,.8,.74,.03,.06,MAD); [s.add([(x-.36+k*.12,yf-.15,1.75),(x-.25+k*.12,yf-.15,1.75),(x-.25+k*.12,yf-.17,.55+.12*(k%2)),(x-.36+k*.12,yf-.17,.55+.12*(k%2))],[(0,3,2,1)],(LON[1],LON[0],LON[2])[k%3]) for k in range(6)]; s.cx(x,yf-.4,.07,1.05,.56,.13,tom(m,-1))
    sv=M2.servico(nome); c=R_.choice(LON[1:]); n=9   # toldo listrado com babado
    if sv in M2.SV_TEL: c=M2.TELS[M2.SV_TEL[sv]][1]
    for k in range(n): a=x-.95+k*1.9/n; b=a+1.9/n; q=c if k%2 else LON[0]; s.add([(a,yf-.05,2.0),(b,yf-.05,2.0),(b,yf-1.0,1.6),(a,yf-1.0,1.6)],[(0,3,2,1)],q).add([(a,yf-1.0,1.6),(b,yf-1.0,1.6),((a+b)/2,yf-1.01,1.4)],[(0,2,1)],tom(q,-1))
    [s.cil(x+l*.9,yf-.96,0,.04,1.6,MAE,.035,6) for l in(-1,1)]
    for a in(-1,1):
        X=x+a*w*.32; s.cx(X,yf-.04,1.35,.62,.1,.72,tom(m,1)).cil(X,yf+.0,1.7,.31,.1,tom(m,1),.31,12,rx=math.pi/2).cx(X,yf-.08,1.35,.44,.08,.62,VID).cil(X,yf-.04,1.66,.22,.08,VID,.22,12,rx=math.pi/2); [s.linha([(X-.22,yf-.13,1.08+q),(X+.22,yf-.13,1.38+q)],.016,MAE,4).linha([(X+.22,yf-.13,1.08+q),(X-.22,yf-.13,1.38+q)],.016,MAE,4) for q in(0,.24,.46)]
        s.cil(X+a*.36,yf-.3,0,.1,.12,TIJ,.17,10).cil(X+a*.36,yf-.3,.12,.17,.18,TIJ,.1,10).cil(X+a*.36,yf-.3,.3,.1,.05,tom(TIJ,1),.12,10); s.cil(X-a*.16,yf-.34,0,.07,.08,TIJ,.12,9).cil(X-a*.16,yf-.34,.08,.12,.14,TIJ,.07,9)
    s.cx(x-w*.26,y+d*.12,h+.12,.9,.7,.16,LON[1]).cx(x-w*.26,y+d*.12,h+.21,.9,.14,.03,OURO).cil(x+w*.3,y+d*.1,h,.16,.26,TIJ,.12,10).cil(x+w*.18,y+d*.2,h,.12,.2,TIJ,.09,10); s.linha([(x+w*.1,y+d/2-.1,h),(x+w*.1,y+d/2-.1,h+.95)],.03,MAE,5).linha([(x-w*.4,y+d/2-.1,h+.95),(x+w*.1,y+d/2-.1,h+.95)],.012,CORDA,3); [s.cx(x-w*.34+k*.32,y+d/2-.12,h+.7,.24,.02,.42,(LON[2],LON[0],LON[1])[k%3]) for k in range(3) if x-w*.34+k*.32<x+w*.05]
    if sv: M2.enfeita(s,sv,x,yf-.02,x,w,h-.2,h)
    i_=sum(p[2]==nome for p in PORTAS)
    if sv in('artefato','taverna') or not sv and i_%3==1:   # cúpula colorida em algumas
        import modelos4; T=M2.TELS[M2.SV_TEL.get(sv,'verde')]; r=min(w,d)*.27; X_=x+w*.06; Y_=y+.1; s.cil(X_,Y_,h,r*1.05,.3,tom(m,1),r*1.05,18).cil(X_,Y_,h+.28,r*1.1,.08,OURO,r*1.1,18); elip(s,X_,Y_,h+.34,r*.97,r*.97,r*.93,tom(T[0],-2),18,10); modelos4.casca(s,X_,Y_,[(r*math.cos(k/6*math.pi/2)+.01,h+.34+math.sin(k/6*math.pi/2)*r*.96) for k in range(7)],T,.2); s.cil(X_,Y_,h+.3+r*.95,.05,.42,OURO,.01,6)
    s.fecha(nome,yf)
@novo(kit.poco)
def poco(x,y,m=None):
    m=m or CRIS[1]; s=Peca().cil(x,y,0,.8,.66,tom(PED2,-1),.78,18).cil(x,y,.5,.62,.12,PRE,.62,16)
    for f in range(3):
        for k in range(15): a=(k+.5*(f%2))*TAU/15; math.sin(a)<.45 and s.cx(x+math.cos(a)*.78,y+math.sin(a)*.78,.13+f*.215,.32,.16,.2,PED2 if (k+f)%4 else PED,rz=a+math.pi/2)
    for k in range(13): a=k*TAU/13; s.cx(x+math.cos(a)*.74,y+math.sin(a)*.74,.72,.36,.3,.11,PED,rz=a+math.pi/2)
    s.cil(x,y,.6,.58,.03,m,.58,18).cil(x-.12,y-.1,.632,.2,.005,tom(m,2),.2,10); [s.cx(x+l*.74,y,1.2,.13,.13,1.5,MAE).linha([(x+l*.72,y-.0,1.6),(x+l*.4,y,1.88)],.04,MAE,5) for l in(-1,1)]; s.linha([(x-.72,y,1.5),(x+.72,y,1.5)],.05,MAD,8).cil(x-.12,y,1.5,.09,.24,CORDA,.09,10,ry=math.pi/2).linha([(x+.72,y,1.5),(x+.92,y,1.5),(x+.92,y-.02,1.3)],.022,FER,5).linha([(x,y-.08,1.46),(x,y-.08,1.12)],.014,CORDA,4).cil(x,y-.08,.9,.1,.22,MAD,.13,10).cil(x,y-.08,1.0,.125,.03,FER,.128,10)
    telhado(s,x,y,1.86,1.7,.9,.6,VERM,.18,.1,.24); M2.pe(s,x,y,.86,6,.22); s.fecha('poco',y-.7)
FRU=[mat('fr3%d'%i,c) for i,c in enumerate(((214,62,56),(240,150,52),(248,206,84),(124,176,72),(150,90,170),(226,120,130)))]
@novo(kit.banca)
def banca(x,y,c1,c2=None):
    c2=c2 or LON[0]; s=Peca(); [s.cx(x+a,y+b,.95 if b>0 else .8,.1,.1,1.9 if b>0 else 1.6,MAE) for a in(-.95,.95) for b in(-.45,.45)]; n=9; W=2.4
    for k in range(n):
        a=x-W/2+k*W/n; b=a+W/n; m=(c1,c2)[k%2]; f=lambda t,X:(X,y+.62-1.4*t,1.92-.34*t-.10*math.sin(math.pi*t))
        with cor_unica(s): [s.add([f(t/4,a),f((t+1)/4,a),f((t+1)/4,b),f(t/4,b)],[(0,1,2,3)],m) for t in range(4)]
        q=y-.79; s.add([(a,q,1.58),(b,q,1.58),(b,q-.01,1.42),((a+b)/2,q-.01,1.34),(a,q-.01,1.42)],[(0,4,3,2,1)],tom(m,-1))
    s.cx(x,y+.4,.6,1.9,.06,1.2,MAD); s.cx(x,y-.1,.3,1.9,.62,.56,MAE); tabuas(s,x,y-.43,.3,1.9,.54,MAD,n=9); s.cx(x,y-.1,.6,2.06,.8,.08,MAD)
    for k in range(4):   # caixinhas de produto inclinadas
        X=x-.72+k*.48; s.cx(X,y-.2,.7,.42,.46,.1,MAE,rx=.22); m=R_.sample(FRU,1)[0]; [s.pedra(X-.12+(q%3)*.12,y-.36+(q//3)*.14,.76+(q//3)*.035,(.075,.075,.07),m if q%4 else tom(m,1),.05,2) for q in range(9)]
    [s.cil(x-.7+k*.34,y+.2,.64,.07,.2,(LON[2],TIJ,CRIS[3],LATAO,LON[1])[k],.06,8).cil(x-.7+k*.34,y+.2,.84,.035,.07,MAD,.035,6) for k in range(5)]; M2.lampiao(s,x+.95,y-.62,1.18); BR.pop(); _caixa(s,x-1.32,y-.12,0,.36,.2); s.cil(x+1.3,y-.1,0,.17,.3,PALHA,.2,10); [s.pedra(x+1.3+math.cos(k*1.3)*.1,y-.1+math.sin(k*1.3)*.09,.33,(.08,.08,.08),FRU[3 if k%2 else 1],.05,1) for k in range(5)]; s.fecha('banca',y-.45)
@novo(kit.lua)
def lua(x,y):
    s=Peca().cil(x,y,0,1.5,.14,PED,1.48,24).cil(x,y,.14,1.32,.14,PED2,1.3,24).cil(x,y,.28,1.1,.16,FER,1.05,24); [s.cx(x+math.cos(a)*1.2,y+math.sin(a)*1.2,.3,.16,.09,.04,CRIS[1],rz=a+math.pi/2) for a in[k*TAU/12 for k in range(12)]]; s.cil(x,y,.44,.56,.12,PED2,.5,14).cil(x,y,.56,.36,.75,PED,.26,12).cil(x,y,1.3,.42,.12,PED2,.44,12); [s.cil(x+math.cos(a)*1.25,y+math.sin(a)*1.2,.28,.09,.42,PED2,.07,8).pedra(x+math.cos(a)*1.25,y+math.sin(a)*1.2,.82,(.09,.09,.14),CRIS[1],0,1) for a in(math.pi*.8,math.pi*1.2,-math.pi*.2,math.pi*.2)]
    n=18; pa=[(math.sin(a)*.72,2.15-math.cos(a)*.74) for a in[-2.75+k*.324 for k in range(n)]]; pa=[(math.cos(a)*.74,2.16+math.sin(a)*.74) for a in[math.radians(50+k*260/(n-1)) for k in range(n)]]; pb=[(u*.62+.24*1.0*(1 if 1 else 0)*(.35 if abs(v-2.16)<9 else 0),2.16+(v-2.16)*.80) for u,v in pa]; T=CRIS[1]
    with cor_unica(s):
        for o,m in((-.1,tom(T,1)),(.1,T)): s.add([(x+u,y+o,v) for u,v in pa+pb],[(i,i+1,n+i+1,n+i) if o<0 else (i,n+i,n+i+1,i+1) for i in range(n-1)],m)
        for Q,m in((pa,tom(T,-1)),(pb,tom(T,2))): s.add([(x+u,y-.1,v) for u,v in Q]+[(x+u,y+.1,v) for u,v in Q],[(i,i+1,n+i+1,n+i) for i in range(n-1)],m)
    elip(s,x+.2,y,2.18,.14,.12,.16,tom(T,2),10,6); s.fecha('altar',y-1.2)
@novo(kit.anjo)
def anjo(x,y):
    B=PED2; C1=tom(B,1); s=Peca().cx(x,y,.1,1.56,1.34,.2,PED).cx(x,y,.28,1.32,1.12,.18,B).cx(x,y,.56,1.06,.88,.42,PED).cx(x,y,.8,1.2,1.0,.12,B).cx(x,y-.45,.56,.6,.03,.24,OURO)
    with cor_unica(s): s.cil(x,y,.86,.42,.5,B,.32,14).cil(x,y,1.36,.32,.45,B,.2,14); 
    for k in range(9): a=math.pi+(k+.5)*math.pi/9; s.linha([(x+math.cos(a)*.42,y+math.sin(a)*.42,.88),(x+math.cos(a)*.21,y+math.sin(a)*.21,1.78)],.035,C1 if k%2 else tom(B,-1),5)
    s.cil(x,y,1.76,.2,.09,OURO,.2,12).cil(x,y,1.84,.2,.42,B,.25,12).pedra(x,y,2.28,(.28,.18,.12),C1,0,2).cil(x,y,2.3,.08,.12,C1,.07,8); elip(s,x,y,2.55,.17,.17,.2,C1,12,8); elip(s,x,y+.05,2.6,.2,.18,.21,B,12,8); [s.cx(x+l*.16,y-.02,2.42,.08,.16,.34,B) for l in(-1,1)]; s.cil(x,y+.05,2.86,.2,.04,OURO,.2,16).cil(x,y+.05,2.865,.13,.04,PRE,.13,12)
    for l in(-1,1):
        s.linha([(x+l*.24,y,2.24),(x+l*.34,y-.16,1.98),(x+l*.08,y-.36,1.88)],.075,C1,7)
        for fila,(L,w,m,dy) in enumerate(((1.15,.11,tom(B,-1),.24),(.8,.1,B,.18),(.46,.09,C1,.12))):
            for k in range(8):
                t=k/7; p=V3((x+l*(.12+.72*t),y+dy,2.2+.72*math.sin(t*1.9))); a=-math.pi/2+(.05+1.05*t**1.4); d=V3((l*math.cos(a),0,math.sin(a))); q=V3((d.z,0,-d.x))*w*.55; LL=L*(.62+.42*t)
                s.add([p-q*.6,p+d*LL*.6-q,p+d*LL,p+d*LL*.6+q,p+q*.6],[(0,1,2,3,4)],m)
        s.linha([(x+l*.12,y+.1,2.2),(x+l*.45,y+.08,2.72),(x+l*.84,y+.08,2.9)],.06,C1,7)
    s.cil(x,y-.38,1.72,.1,.12,OURO,.18,10).cil(x,y-.38,1.84,.19,.05,OURO,.19,10); n=5
    with cor_unica(s): [s.add([(x-.12+k*.05,y-.4,1.88),(x-.03+k*.05,y-.4,1.88),(x-.07+k*.05+(.03*(-1)**k),y-.42,2.1+.12*((k*3)%4)/2)],[(0,1,2)],tom(CRIS[1],1 if k%2 else 0)) for k in range(5)]
    s.fecha('anjo',y-.6); return (x,y)
@novo(kit.piramide)
def piramide(x,y):
    s=Peca(); P2=PED2
    for k in range(6):
        W,D,z=8-k*1.25,6-k*.95,.45+k*.8; s.cx(x,y,z,W,D,.82,P2 if k%2 else MAD if 0 else PAR); s.cx(x,y,z+.36,W+.12,D+.12,.12,tom(PAR,1)); n=int(W/.8)
        for j in range(n): X=x-W/2+(j+.5)*W/n; abs(X-x)>1.0 and s.cx(X,y-D/2-.02,z-.04,W/n*.8,.05,.5,tom(PAR,-1 if (j+k)%3 else 0)).cx(X,y-D/2-.05,z-.04,.16,.03,.2,(LON[2],LON[1],OURO)[(j+k)%3])
    for k in range(18): s.cx(x,y-3.1+k*.165,.14+k*.27,1.6,.2,.3,PAR)
    [s.cx(x+l*.98,y-1.6,2.4,.3,.34,.3,P2,rx=1.02) for l in(-1,1)]; [s.linha([(x+l*.96,y-3.2,.35),(x+l*.96,y-.3,5.1)],.16,P2,4) for l in(-1,1)]; [s.cil(x+l*1.1,y-3.25,0,.24,.6,P2,.2,10) for l in(-1,1)]; [chama(s,x+l*1.1,y-3.27,.6,.17,.55,6) for l in(-1,1)]
    s.cx(x,y+.4,5.4,1.7,1.35,1.2,P2); [s.cil(x+a,y-.32,4.85,.11,1.1,PAR,.1,10) for a in(-.7,-.42,.42,.7)]; s.cx(x,y-.3,5.35,.6,.1,.95,PRE).cx(x,y+.3,6.1,2.1,1.75,.2,OURO).cx(x,y+.4,6.28,1.6,1.3,.18,P2).cil(x,y-.6,6.1,.26,.06,OURO,.26,16,rx=math.pi/2); elip(s,x,y-.68,6.1,.13,.05,.13,FOGO,10,6); s.fecha('piramide',y-3)
