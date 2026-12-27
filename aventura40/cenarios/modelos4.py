"""Ganchos automáticos (chama e florzinha nas peças antigas), troca de funções dos mapas próprios, fonte, praça, ponte, barco e outros."""
import modelos2 as M2, modelos3 as M3_
from modelos3 import *
from modelos3 import _barril
from modelos3 import _caixa
def _auto(des):
    def g(s,m,*a):
        [R_.random() for _ in range(3)]; e=R_.getstate(); R_.seed(int(abs(a[0]*971+a[1]*313+a[2]*77))%99991)
        try: des(s,m,*a)
        finally: R_.setstate(e)
        return s
    return g
_fl=_auto(lambda s,m,x,y,z,e,h: flor5(s,x,y,z,e*.86,m,FLO[2] if m.name==FLO[1].name else FLO[1]))
_ch=_auto(lambda s,m,x,y,z,r,h: chama(s,x,y,z,r*1.15,h*1.12,6 if r<.4 else 8))
for q in FLO: cen.GANCHO[q.name]=lambda s,m,x,y,z,e,h: _fl(s,m,x,y,z,e,h) if h==0 else s
cen.GANCHO[FOGO.name]=lambda s,m,x,y,z,r,h: _ch(s,m,x,y,z,r,h) if h else (s.pedra(x,y,z,(r/2,r/2,r/2),m,0,1))
def troca(velha,nova): return novo(velha)(nova.des if hasattr(nova,'des') else nova)
class quieto:   # desenho extra que não mexe no sorteio do mapa
    def __init__(s,sem=1): s.sem=sem
    def __enter__(s): s.e=R_.getstate(); R_.seed(s.sem)
    def __exit__(s,*a): R_.setstate(s.e)
def fonte(x,y,r=1.15,ag=None,m=None,h=1.0):
    """fonte de dois pratos com água caindo"""
    ag=ag or AGUAP; m=m or PED2; s=Peca(); n=int(r*13)
    s.cil(x,y,0,r*1.12,.12,PED,r*1.1,28).cil(x,y,.1,r*.98,.42,tom(m,-1),r*.96,28)
    for f in range(2):
        for k in range(n): a=(k+.5*f)*TAU/n; math.sin(a)<.4 and s.cx(x+math.cos(a)*r*.97,y+math.sin(a)*r*.97,.2+f*.2,TAU*r/n*.96,.12,.19,m if (k+f)%4 else PED,rz=a+math.pi/2)
    for k in range(n): a=k*TAU/n; s.cx(x+math.cos(a)*r*.95,y+math.sin(a)*r*.95,.55,TAU*r/n*.98,.24,.12,PED,rz=a+math.pi/2)
    s.cil(x,y,.5,r*.86,.05,ag,r*.86,28); [s.cil(x,y,.552+q*.002,r*(.70-.2*q),.003,tom(ag,1+q%2),r*(.70-.2*q),24).cil(x,y,.554+q*.002,r*(.64-.2*q),.003,ag,r*(.64-.2*q),24) for q in range(2)]
    s.cil(x,y,.4,.24*h,.2,PED,.2*h,12).cil(x,y,.6,.15*h,.55*h,m,.12*h,12).cil(x,y,.85,.2*h,.08,PED,.2*h,12); z=.6+.55*h; R=r*.54; s.cil(x,y,z,.16*h,.2,m,R,22).cil(x,y,z+.2,R*1.04,.07,PED,R*1.04,22).cil(x,y,z+.22,R*.9,.055,ag,R*.9,20); s.cil(x,y,z+.2,.1*h,.34*h,m,.08*h,10); R2=R*.46; z2=z+.2+.34*h; s.cil(x,y,z2,.07,.12,m,R2,14).cil(x,y,z2+.12,R2*1.05,.05,PED,R2*1.05,14).cil(x,y,z2+.13,R2*.86,.045,ag,R2*.86,12).pedra(x,y,z2+.3,(.09,.09,.14),LATAO,0,2)
    for RR,zt,zb,k_ in((R*1.03,z+.24,.48,9),(R2*1.04,z2+.14,z+.27,6)):
        with cor_unica(s):
            for k in range(k_):
                a=k*TAU/k_+.35; d=V3((math.cos(a),math.sin(a),0)); l=V3((-d.y,d.x,0)); c=V3((x,y,0)); P=[(RR,zt),(RR*1.16,zt-.05),(RR*1.24,(zt+zb)/2),(RR*1.27,zb)]
                for (r0,z0),(r1,z1) in zip(P,P[1:]): w=.05; p=c+d*r0+V3((0,0,z0)); q=c+d*r1+V3((0,0,z1)); s.add([p-l*w,p+l*w,q+l*w,q-l*w],[(0,1,2,3)],AGUA2 if k%2 else tom(AGUA2,-1))
                s.cil(*(c+d*P[-1][0]+V3((0,0,zb))),.1,.012,AGUA2,.1,8)
    return s
def casca(s,x,y,P,ms,larg=.27,frente=.5):   # telhinhas sobre um perfil redondo: P = [(raio,altura)...] de baixo para cima
    for i,((r0,z0),(r1,z1)) in enumerate(zip(P,P[1:])):
        L=math.hypot(r0-r1,z1-z0); R=max(r0,r1); n=max(5,int(R*TAU/larg)); t=V3((r0-r1,0,z1-z0)); nr,nz=(z1-z0)/L,(r0-r1)/L
        if L<.03: continue
        for k in range(n):
            a=(k+.5*(i%2))*TAU/n
            if math.sin(a)>frente: continue
            d=V3((math.cos(a),math.sin(a),0)); m=ms[(k*3+i*5+R_.randrange(2))%len(ms)]; telha(s,V3((x,y,z1+.01))+d*(r1+.015),V3((-d.y,d.x,0)),(d*nr+V3((0,0,nz))).normalized(),TAU*R/n*1.03,L*1.25,.035,tom(m,R_.choice((0,0,0,1,-1))))
def balde(s,x,y,m=None): s.cil(x,y,0,.12,.22,MAD,.16,10).cil(x,y,.08,.145,.03,FER,.148,10).cil(x,y,.2,.14,.01,m or AGUAP,.14,10).linha([(x-.15,y,.21),(x-.08,y,.36),(x+.08,y,.36),(x+.15,y,.21)],.012,FER,4)
def carroca(s,x,y,carga=None,w=1.9,d=1.0):
    s.cx(x,y,.52,w,d,.08,MAE); n=5; [s.cx(x,y-d/2+(k+.5)*d/n,.6,w,d/n*.94,.07,MAD) for k in range(n)]
    for l in(-1,1):
        for z in(.72,.92): s.cx(x,y+l*d/2,z,w,.06,.16,MAD)
        [s.cx(x-w/2+.12+k*(w-.24)/3,y+l*(d/2+.04),.82,.08,.06,.5,MAE) for k in range(4)]
    for z in(.72,.92): s.cx(x-w/2,y,z,.06,d,.16,MAD)
    for a in(-.55,.55):
        X,Y=x+a,y-d/2-.08
        with cor_unica(s): [s.cx(X+math.cos(q)*.37,Y,.42+math.sin(q)*.37,.09,.1,.21,MAE,ry=-q) for q in[k*TAU/12 for k in range(12)]]
        [s.cx(X,Y,.42,.7,.05,.05,MAD,ry=q) for q in(0,math.pi/4,math.pi/2,-math.pi/4)]; s.cil(X,Y-.02,.42,.1,.1,FER,.08,10,rx=math.pi/2)
    s.linha([(x+w/2-.1,y-.28,.58),(x+w/2+1.15,y-.3,.12)],.045,MAE,6).linha([(x+w/2-.1,y+.28,.58),(x+w/2+1.15,y+.2,.12)],.045,MAE,6).linha([(x+w/2+1.05,y-.32,.16),(x+w/2+1.05,y+.22,.16)],.04,MAE,6)
    if carga=='feno':
        s.pedra(x-.05,y,.85,(.82,.46,.4),PALHA,.22,3); palhas(s,x-.05,y,.85,.8,.44,.4,60)
def palhas(s,x,y,z,a,b,c,n):   # fiapos espetados no monte de palha
    T=[tom(PALHA,k) for k in(-1,0,1,2)]
    with cor_unica(s):
        for k in range(n):
            u=rs(0,TAU); w=rs(-.1,1); r=math.sqrt(max(0,1-w*w)); p=V3((x+a*r*math.cos(u),y+b*r*math.sin(u),z+c*w)); d=V3((rs(-1,1),rs(-1,.2),rs(-.6,.8))).normalized()*rs(.1,.2); l=V3((.014,0,.008)); s.add([p-d-l,p-d+l,p+d+l,p+d-l],[(0,1,2,3)],T[k%4])
def feno(x,y,e=1):
    s=Peca().cil(x,y-.4*e,.42*e,.42*e,.85*e,PALHA,.42*e,20,rx=-math.pi/2)
    for k,r in enumerate((.4,.32,.23,.13)): s.cil(x,y-.41*e-.006*k,.42*e,r*e,.01,tom(PALHA,(1,-1,1,-1)[k]),r*e,18,rx=-math.pi/2)
    for q in(-.2,.2): s.cil(x,y+(q-.0)*e,.42*e,.43*e,.04,CORDA,.43*e,20,rx=-math.pi/2)
    palhas(s,x,y,.44*e,.46*e,.46*e,.42*e,26); palhas(s,x,y-.45*e,.03,.5*e,.2*e,.05,16); s.fecha('feno',y-.4*e)
def espantalho(x,y):
    s=Peca().cx(x,y,.75,.09,.09,1.5,MAE).cx(x,y-.02,1.12,1.15,.08,.08,MAE); R=mat('esR',(150,72,60)); R2=mat('esR2',(92,104,150)); s.cil(x,y,.62,.27,.55,R,.17,10).cil(x,y,.8,.235,.06,MAE,.23,10); [s.cil(x+l*.2,y-.02,1.12,.1,.32,R,.12,8,ry=l*math.pi/2).cx(x+l*.12,y-.22,.92,.1,.03,.1,R2) for l in(-1,1)]; [palhas(s,x+l*.58,y-.02,1.1,.07,.05,.06,8) for l in(-1,1)]; palhas(s,x,y,.62,.24,.2,.05,14)
    s.pedra(x,y,1.46,(.17,.16,.18),PALHA,.04,2).cil(x,y,1.56,.33,.035,MAD,.31,14).cil(x,y,1.59,.18,.22,MAD,.09,12).cil(x,y,1.6,.185,.05,R,.18,12); [s.pedra(x+l*.06,y-.155,1.49,(.022,.02,.028),PRE,0,1) for l in(-1,1)]; s.linha([(x-.07,y-.16,1.4),(x,y-.17,1.38),(x+.07,y-.16,1.4)],.012,PRE,4); s.pedra(x+.42,y-.04,1.26,(.09,.07,.08),PRE,0,2).pedra(x+.5,y-.08,1.33,(.045,.05,.045),PRE,0,1); M2.pe(s,x,y,.14,4,.26); s.fecha('espantalho',y)
def placa(x,y):
    s=Peca().cx(x,y,.62,.12,.12,1.24,MAE).cil(x,y,1.24,.1,.08,MAE,.0,6)
    for z,w,l,c in((1.05,1.0,1,MAD),(.74,.82,-1,MAD)): X=x+l*.1; s.cx(X,y-.08,z,w*.82,.06,.24,c).add([(X+l*w*.41,y-.11,z-.12),(X+l*w*.6,y-.11,z),(X+l*w*.41,y-.11,z+.12),(X+l*w*.41,y-.05,z-.12),(X+l*w*.6,y-.05,z),(X+l*w*.41,y-.05,z+.12)],[(0,1,2) if l>0 else (2,1,0),(0,3,4,1),(1,4,5,2)],c); [s.cx(X-w*.22+k*.13,y-.118,z+rs(-.02,.02),.08,.01,.035,ESC3) for k in range(int(w*4))]; s.pedra(x,y-.12,z,(.025,.02,.025),FER,0,1)
    M2.pe(s,x,y,.14,4,.24); s.pedra(x+.16,y-.12,.04,(.12,.09,.08),PED,.3,1); s.fecha('placa',y)
def bancoj(x,y):   # banco de praça
    s=Peca(); [s.cx(x,y-.1+k*.13,.3,1.2,.11,.05,MAD) for k in range(3)]; [s.cx(x,y+.22,.46+k*.15,1.2,.05,.12,MAD,rx=-.12) for k in range(2)]; [s.linha([(x+l*.5,y-.16,0),(x+l*.5,y-.12,.28),(x+l*.5,y+.22,.3),(x+l*.5,y+.27,.74)],.032,FER,5).linha([(x+l*.5,y+.2,.3),(x+l*.5,y+.26,0)],.032,FER,5).linha([(x+l*.5,y-.14,.28),(x+l*.5,y-.14,.48),(x+l*.5,y+.24,.5)],.025,FER,5) for l in(-1,1)]; s.fecha('banco',y-.18)
def estand(x,y,b,o=None):
    o=o or LATAO; s=Peca().cil(x,y,0,.2,.12,PED,.16,10).cil(x,y,.1,.06,3.0,MAE,.05,8).cx(x,y,2.95,1.1,.07,.07,o); [s.pedra(x+l*.57,y,2.95,(.06,.06,.06),o,0,1) for l in(-1,1)]; s.cil(x,y,3.1,.09,.34,o,.0,6)
    with cor_unica(s): [s.add([(x-.45+k*.15,y-.07-.03*(k%2),2.92),(x-.3+k*.15,y-.07-.03*((k+1)%2),2.92),(x-.3+k*.15,y-.1-.03*((k+1)%2),1.5-.22*(1-abs(k-2)/2.6)),(x-.45+k*.15,y-.1-.03*(k%2),1.5-.22*(1-abs(k-3)/2.6))],[(0,3,2,1)],b if k%2 else tom(b,-1)) for k in range(6)]
    s.cx(x,y-.13,2.76,.92,.02,.07,o); s.pedra(x,y-.12,2.2,(.2,.03,.24),o,0,2).cx(x,y-.15,2.2,.05,.03,.36,tom(b,-2)).cx(x,y-.15,2.26,.26,.03,.05,tom(b,-2)); s.fecha('estandarte',y)
def canteiro(x,y,w,d,m,terra=None):
    s=Peca().cx(x,y,.1,w,d,.2,PED); n=int(w/.3); [s.cx(x-w/2+(k+.5)*w/n,y+l*d/2,.2,w/n*.96,.16,.3,m) for k in range(n) for l in(-1,1)]; k2=max(2,int(d/.3)); [s.cx(x+l*w/2,y-d/2+(k+.5)*d/k2,.2,.16,d/k2*.96,.3,m) for k in range(k2) for l in(-1,1)]; s.cx(x,y,.26,w-.2,d-.2,.08,SECA)
    for i in range(int(w*2.4)): X=x-w/2+.22+i*(w-.44)/max(1,int(w*2.4)-1); copa(s,X,y+rs(-.08,.1),.42,.24,.22,.2,FOL[i%2],.13)
    for i in range(int(w*d*13)): flor5(s,x+rs(-w/2+.18,w/2-.18),y+rs(-d/2+.02,d/2-.25),.58+rs(-.08,.1),.085,FLO[i%4],FLO[1] if i%4!=1 else FLO[2])
    s.fecha('canteiro',y-d/2)
def tora(x,y,e): pass

PDRE={}
def corpo(s,arq,x,y,z,e,cs,ouro=1,luz=None,gira=0):
    """corpo de herói em pedra (malha pronta em estatuas_malha/)"""
    import numpy as np
    k0=tuple(map(tuple,cs))
    if k0 not in PDRE: PDRE[k0]=[matr('mr_est%d_%d'%(len(PDRE),i),[tuple(min(255,int(v*q*w)) for v in cs[1]) for w in(.88,1,1.1)],1.6,tipo='liso') for i,q in enumerate((.66,1,1.22))]
    ms=PDRE[k0]; d=np.load('estatuas_malha/'+arq+'.npz'); V=d['V']; c,q=math.cos(gira),math.sin(gira); V=np.stack([V[:,0]*c-V[:,1]*q,V[:,0]*q+V[:,1]*c,V[:,2]],1); nm=list(d['nm']); L=d['cor']@np.array([.3,.59,.11])
    mt=[(luz or ms[2]) if n in('gema','luz','energia') else LATAO if n in('ouro','ouroc') and ouro else ms[2] if n in('pele','pele2') else ms[0 if L[i]<78 else 1 if L[i]<168 else 2] for i,n in enumerate(nm)]
    b=len(s.v); s.v+=[tuple(map(float,p)) for p in V*e+np.array([x,y,z])]; co={}
    for f,k,o in zip(d['F'],d['K'],d['O']): m=mt[k]; m in s.M or s.M.append(m); s.f.append(tuple(int(b+q) for q in f)); s.m.append(s.M.index(m)); s.i.append(co.setdefault(int(o),(R_.random(),R_.random(),R_.random()))); s.u.append(None)
def pedestal(s,x,y,w,h,m,o=None):
    s.cx(x,y,.08,w,w*.86,.16,tom(m,-1)).cx(x,y,.16+(h-.3)/2,w*.82,w*.68,h-.3,m).cx(x,y,h-.07,w*.94,w*.8,.14,tom(m,1)); o and s.cx(x,y-w*.34-.02,.16+(h-.3)/2,w*.46,.04,(h-.3)*.55,o)
def vagao(x,y,ouro=1):
    s=Peca().cx(x,y,.34,.86,.56,.1,FER)
    for q in range(5): s.cx(x-.4+q*.2,y-.31,.62,.19,.05,.44,MAD)
    s.cx(x,y+.3,.62,1.0,.05,.44,MAD); [s.cx(x+l*.5,y,.62,.05,.62,.44,MAD) for l in(-1,1)]; [s.cx(x+l*.5,y-.32,.62,.08,.07,.52,FER) for l in(-1,1)]; s.cx(x,y-.34,.82,1.06,.05,.07,FER).cx(x,y,.7,.9,.52,.2,CARV)
    for q in range(12): s.pedra(x+rs(-.36,.36),y+rs(-.2,.2),.84+rs(0,.08),(rs(.08,.14),rs(.08,.12),rs(.07,.11)),OURO if q%3==0 and ouro else PED if q%3 else PED2,.35,1)
    for a in(-.3,.3): s.cil(x+a,y-.3,.17,.17,.08,FER,.17,12,rx=math.pi/2).cil(x+a,y-.38,.17,.06,.03,tom(FER,2),.06,8,rx=math.pi/2)
    s.fecha('vagao',y-.36)
def escora(x,y):
    s=Peca()
    for l in(-1,1): s.cx(x+l*.7,y,.95,.2,.2,1.9,MAE).cx(x+l*.7,y,.08,.32,.32,.16,PED).linha([(x+l*.7,y-.04,1.4),(x+l*.3,y-.04,1.84)],.06,MAD,5).cx(x+l*.7,y,1.72,.24,.24,.06,FER)
    s.cx(x,y,1.98,1.95,.26,.22,MAD).cil(x,y-.14,1.66,.012,.24,FER,.012,4); lanterna(s,x,y-.14,1.46,.9); s.fecha('escora',y-.1)
def trilhos(P,a=.42):
    s=Peca(); T=0
    for (x0,y0),(x1,y1) in zip(P,P[1:]):
        L=math.hypot(x1-x0,y1-y0); d=V3(((x1-x0)/L,(y1-y0)/L,0)); n=V3((-d.y,d.x,0)); rz=math.atan2(d.y,d.x); k=int(L/.55)
        for i in range(k): p=V3((x0,y0,0))+d*(i+.5)*L/k; s.cx(p.x,p.y,.035,.2,1.25,.07,MAE if i%3 else MAD,rz=rz+rs(-.05,.05))
        for l in(-1,1): s.linha([V3((x0,y0,.12))+n*l*a,V3((x1,y1,.12))+n*l*a],.045,FER,5); [s.cx(*(V3((x0,y0,.09))+d*(i+.5)*L/k+n*l*a),.14,.14,.04,tom(FER,-1),rz=rz) for i in range(0,k,2)]
    s.fecha('trilhos')
def torre_vigia(x,y,m1=None,m2=None):
    m1=m1 or LON[1]; m2=m2 or LON[0]; s=Peca(); Q=lambda a,b,z:(x+a*(1.15-.15*z/3),y+b*(1.15-.15*z/3),z)
    for a in(-.8,.8):
        for b in(-.6,.6): s.linha([Q(a,b,0),Q(a,b,3.0)],.1,MAE,8).cil(*Q(a,b,0),.17,.14,PED,.14,8).cx(*Q(a,b,1.5),.24,.24,.07,CORDA)
    for z0,z1 in((.3,1.5),(1.55,2.8)): s.linha([Q(-.8,-.6,z0),Q(.8,-.6,z1)],.045,MAD,5).linha([Q(.8,-.6,z0),Q(-.8,-.6,z1)],.045,MAD,5).linha([Q(-.8,.6,z0),Q(-.8,-.6,z1)],.04,MAD,5).linha([Q(.8,.6,z0),Q(.8,-.6,z1)],.04,MAD,5)
    [s.cx(x-1.0+q*.25,y,3.0,.235,1.75,.09,MAD) for q in range(9)]; s.cx(x,y-.84,2.92,2.2,.1,.16,MAE)
    [s.cx(x+a,y+b,3.95,.1,.1,1.8,MAE) for a in(-.92,.92) for b in(-.76,.7)]; [s.cx(x-.92+q*.23,y-.8,3.32,.07,.05,.6,MAD) for q in range(9)]; s.cx(x,y-.81,3.64,2.0,.1,.08,MAE)
    for l in(-1,1):
        n=8; w=2.5/n
        for q in range(n): a=x-1.25+q*w; s.add([(a,y,5.55),(a+w,y,5.55),(a+w,y+l*1.15,4.72),(a,y+l*1.15,4.72)],[(0,3,2,1) if l<0 else (0,1,2,3)],m1 if q%2 else m2); l<0 and s.add([(a,y-1.15,4.72),(a+w,y-1.15,4.72),(a+w/2,y-1.16,4.5)],[(0,2,1)],m1 if q%2 else m2)
    s.linha([(x-1.32,y,5.56),(x+1.32,y,5.56)],.06,MAE,6).linha([(x,y,5.5),(x,y,6.3)],.03,MAE,5).add([(x+.02,y-.02,6.28),(x+.62,y-.05,6.1),(x+.02,y-.02,5.92)],[(0,2,1)],m1)
    [s.linha([(x+1.0+l*.16,y-1.05,0),(x+1.0+l*.16,y-.9,3.1)],.035,MAE,5) for l in(-1,1)]; [s.linha([(x+.84,y-1.05+q*.012,.3+q*.3),(x+1.16,y-1.05+q*.012,.3+q*.3)],.025,MAD,5) for q in range(9)]; lanterna(s,x-.6,y-.98,3.05,.9); M2.pe(s,x,y-.5,.8,4,.24); s.fecha('torre',y-.8)
def palafita(x,y):
    s=Peca(); [s.cil(x+a,y+b,-.4,.12,1.2,MAE,.1,8).cil(x+a,y+b,.0,.135,.06,CORDA,.135,8) for a in(-1.6,0,1.6) for b in(-1.1,1.1)]; [s.cx(x-1.9+q*.253,y,.75,.24,2.7,.1,MAD) for q in range(16)]; s.cx(x,y-1.36,.68,4.0,.08,.14,MAE)
    for q in range(11): s.cx(x-1.25+q*.25,y-.66,1.7,.235,.07,1.8,MAD)
    s.cx(x,y+.2,1.7,2.6,1.64,1.8,MAE); [s.cx(x+l*1.3,y-.64,1.7,.13,.16,1.85,MAE) for l in(-1,1)]
    T=[PALHA,tom(PALHA,-1),tom(PALHA,1)]
    for i in range(6):   # sapê em camadas
        u=i/6
        for j in range(16): X=x-1.75+(j+.5)*3.5/16; s.add([(X-.13,y-1.35*(1-u)-.02,2.34+u*1.35),(X+.13,y-1.35*(1-u)-.02,2.34+u*1.35),(X+.15+rs(-.03,.03),y-1.35*(1-u)-.2,2.05+u*1.35),(X+rs(-.06,.06),y-1.35*(1-u)-.24,1.94+u*1.35),(X-.15,y-1.35*(1-u)-.2,2.05+u*1.35)],[(0,4,3,2,1)],T[(j*5+i*3)%3])
    s.add([(x-1.75,y,3.72),(x+1.75,y,3.72),(x+1.75,y-1.4,2.2),(x-1.75,y-1.4,2.2)],[(0,3,2,1)],tom(PALHA,-2)).add([(x-1.75,y,3.72),(x+1.75,y,3.72),(x+1.75,y+1.5,2.2),(x-1.75,y+1.5,2.2)],[(0,1,2,3)],PALHA); s.linha([(x-1.85,y,3.74),(x+1.85,y,3.74)],.1,MAE,7); [s.linha([(x+l*1.7,y-.1,3.6),(x+l*1.95,y+.1,4.0)],.05,MAE,5) for l in(-1,1)]
    s.cx(x,y-.7,1.42,.86,.08,1.36,MAE).cx(x,y-.74,1.38,.68,.06,1.24,PRE); [s.add([(x-.34+k*.136,y-.79,1.98),(x-.204+k*.136,y-.79,1.98),(x-.21+k*.136,y-.8,.95+.1*(k%2)),(x-.33+k*.136,y-.8,.95+.1*(k%2))],[(0,3,2,1)],(LON[2],LON[0])[k%2]) for k in range(5)]; [M2.janela(s,x+l*.86,y-.68,1.6,.36,.4,flor=0) for l in(-1,1)]
    [s.linha([(x-1.8,y-1.3,.8+q*.32),(x-.7,y-1.3,.8+q*.32)],.03,MAE,5).linha([(x+1.8,y-1.3,.8+q*.32),(x+.7,y-1.3,.8+q*.32)],.03,MAE,5) for q in(1,2)]; [s.cx(x+a,y-1.3,1.1,.08,.08,.7,MAE) for a in(-1.8,-.7,.7,1.8)]; [s.linha([(x-.3,y-1.4-q*.12,.6-q*.17),(x+.3,y-1.4-q*.12,.6-q*.17)],.05,MAD,5) for q in range(4)]
    lanterna(s,x+.62,y-.86,1.7,.8); [s.cil(x+1.3,y-1.0,.8,.14,.24,PALHA,.17,9)]; s.fecha('palafita',y-1.2)
def menir(a,b,ang,h,runa):
    s=Peca(); m=PED; s.pedra(a,b,h*.42,(.36,.28,h*.62),m,.22,3).pedra(a+.05,b-.02,h*.86,(.26,.22,h*.2),m,.3,2)
    for k in range(3): z=h*(.3+.2*k); s.cx(a+rs(-.02,.02),b-.27,z,.05,.03,.17,runa).cx(a+rs(-.06,.06),b-.275,z+rs(-.04,.04),.16,.03,.045,runa)
    if cen.CAPIM: s.pedra(a-.06,b-.02,h*1.0,(.24,.2,.08),M2.MUSG_,.3,2)
    [s.pedra(a+q,b-.32,.04,(.1,.08,.07),m,.3,1) for q in(-.3,.26)]; M2.pe(s,a,b,.4,4,.24); s.fecha('menir',b-.2)
def estatua_solta(x,y,arq,b=None,o=None):
    b=b or (176,170,164); s=Peca(); m=matr('mr_psx%d'%int(sum(b)),[tuple(int(v*q) for v in b) for q in(.78,.9,1.0)],1.4); pedestal(s,x,y,1.15,.62,m,o or LATAO); corpo(s,arq,x,y,.6,.86,[b,b,b],ouro=0,luz=CRIS[1])
    if cen.CAPIM: M2.hera(s,x-.3,y-.5,.05,.9,.16,20); s.pedra(x+.3,y-.36,.62,(.2,.14,.05),M2.MUSG_,.3,2)
    M2.pe(s,x,y,.62,5,.24); s.fecha('estatua',y-.5)
def pontao(a,b,c,d,pedra=0):   # tabuleiro de ponte
    L=math.hypot(c-a,d-b); an=math.atan2(d-b,c-a); s=Peca(); n=int(L/.3); u=V3((math.cos(an),math.sin(an),0)); v=V3((-u.y,u.x,0))
    for t in range(n):
        p=V3((a,b,0))+u*(t+.5)*L/n
        if pedra: [s.cx(*(p+v*(q-1)*.86+V3((0,0,.05+rs(0,.02)))),L/n*.96,.84,.12,PED2 if (t+q)%4 else PED,rz=an) for q in range(3)]
        else: s.cx(p.x,p.y,.05+rs(0,.02),L/n*.94,2.6+rs(-.08,.08),.12,MAD,rz=an+rs(-.012,.012)); [s.pedra(*(p+v*l*1.1+V3((0,0,.13))),(.028,.028,.015),FER,0,1) for l in(-1,1)]
    s.fecha('ponte')
def guarda(a,b,c,d,l,pedra=0):
    L=math.hypot(c-a,d-b); an=math.atan2(d-b,c-a); ox,oy=-math.sin(an)*1.3*l,math.cos(an)*1.3*l; s=Peca(); n=max(2,int(L/1.1)); m=PED if pedra else MAE; m2=PED if pedra else MAD; P=lambda k:(a+ox+(c-a)*k/n,b+oy+(d-b)*k/n)
    for k in range(n+1): X,Y=P(k); s.cx(X,Y,.38,.17,.17,.95,m,rz=an).cx(X,Y,.88,.24,.24,.07,m2,rz=an).pedra(X,Y,.96,(.09,.09,.08),m,0,2)
    for k in range(n):
        A,B=V3((*P(k),0)),V3((*P(k+1),0))
        if pedra: s.linha([A+V3((0,0,.7)),B+V3((0,0,.7))],.1,m2,4)
        else: [s.linha([A+V3((0,0,z)),A.lerp(B,.5)+V3((0,0,z-.09)),B+V3((0,0,z))],.032,CORDA,5) for z in(.74,.46)]; s.linha([A+V3((0,0,.14)),B+V3((0,0,.14))],.05,m2,4)
    s.fecha('guarda',min(b,d)+oy)
