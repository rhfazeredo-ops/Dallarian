"""Modelos v2 (dez/2026): cada função antiga roda 'muda' (mesmo sorteio, mesma colisão, mesmas luzes e portas) e o desenho novo entra no lugar, com sorteio próprio."""
import nat,kit,cen,random as R_
from cen import *
from nat import *
RAPIDO={'arvore','pinheiro','moita','rocha','morta','tufos'} if cen.EXT_ else set()
def novo(velha,estilo=0):
    """estilo 0: desenha peças próprias; 1: função que recebe a Peca já aberta"""
    def deco(des):
        def f(*a,**k):
            if RAPIDO and des.__name__ in RAPIDO:   # mapa novo: natureza vem pronta (nat5.py), aqui só o lugar dela
                ant=Peca.CAP; Peca.CAP=[]
                try: velha(*a,**k)
                finally: cap=Peca.CAP; Peca.CAP=ant
                f.cap=cap
                for nome,y,s_ in cap: s_.fecha(nome,y) if y is not None else None
                return
            est0=None
            if estilo: velha(Peca(),*a[1:],**k)
            else:
                ant=Peca.CAP; Peca.CAP=[]
                try: velha(*a,**k)
                finally: cap=Peca.CAP; Peca.CAP=ant
                f.cap=cap
            est0=R_.getstate(); p=[q for q in a if isinstance(q,(int,float))]; R_.seed(int(abs(hash(tuple(round(q*97) for q in p[:3])))%(1<<30)))
            try: r=des(*a,**k)
            finally: R_.setstate(est0)
            return r
        f.des=des
        return f
    return deco
V3=Vector; TAU=math.tau
def luzf(n): return .5*n[2]-.30*n[0]-.36*n[1]   # de onde vem a luz: do alto, da esquerda e da frente
class cor_unica:   # tudo o que entrar aqui tem um contorno só
    def __init__(s,p): s.p=p
    def __enter__(s): s.v=s.p.c; s.p.c=s.v or (R_.random(),R_.random(),R_.random())
    def __exit__(s,*a): s.p.c=s.v
def elip(s,x,y,z,a,b,c,m,n=10,nl=6):
    P=[(math.sin(math.pi*i/nl),-math.cos(math.pi*i/nl)) for i in range(nl+1)]; v=[(x+a*r*math.cos(k*TAU/n),y+b*r*math.sin(k*TAU/n),z+c*h) for r,h in P for k in range(n)]; return s.add(v,[(i*n+k,i*n+(k+1)%n,(i+1)*n+(k+1)%n,(i+1)*n+k) for i in range(nl) for k in range(n)],m)
def copa(s,x,y,z,a,b,c,m,t=.24,cheio=1,alto=0,ponta=.5):
    """tufo de copa: miolo escuro e folhas em escama por fora, claras onde a luz bate"""
    with cor_unica(s):
        elip(s,x,y,z,a*.93,b*.93,c*.93,tom(m,-2)); T=[tom(m,k) for k in(-2,-1,0,1,2)]; B=[([],[]) for _ in T]; N=int(TAU*2*((a*b+a*c+b*c)/3)/(t*t*.34)*cheio); g=math.pi*(3-5**.5); f0=R_.random()*6
        for i in range(N):
            w=1-2*(i+.5)/N; r=math.sqrt(1-w*w); q=i*g+f0; n=V3((r*math.cos(q),r*math.sin(q),w))
            if n.y*-CO+n.z*SE<-.2: continue
            nr=V3((n.x/a,n.y/b,n.z/c)).normalized(); d=V3((nr.x*nr.z,nr.y*nr.z,-(1-nr.z**2)))+V3((rs(-.7,.7),rs(-.7,.7),rs(-.2,.2))); d-=nr*d.dot(nr); d=d.normalized() if d.length>.01 else V3((0,-1,0)); l=d.cross(nr); e=t*rs(.75,1.3); p=V3((x+n.x*a,y+n.y*b,z+n.z*c))+nr*rs(-.03,.05); A,F=B[max(0,min(4,int((luzf(nr)+.27+alto*.42+rs(-.17,.17))*4.4)))]; k=len(A)
            A+=[p-d*e*.5,p-l*e*.36+nr*.03,p+d*e*ponta+nr*e*.26,p+l*e*.36+nr*.03]; F.append((k,k+1,k+2,k+3))
        for m_,(A,F) in zip(T,B): F and s.add(A,F,m_)
    return s
def flor5(s,x,y,z,e,m,mi=None):   # florzinha virada para a câmera
    with cor_unica(s):
        u,v=V3((1,0,0)),V3((0,SE,CO)); p=V3((x,y,z)); a0=R_.random()*6
        for k in range(5): a=a0+k*TAU/5; d=u*math.cos(a)+v*math.sin(a); l=u*-math.sin(a)+v*math.cos(a); s.add([p,p+d*e*.7-l*e*.42,p+d*e*1.12,p+d*e*.7+l*e*.42],[(0,1,2,3)],m)
        q=p+V3((0,-CO,SE))*.02; s.add([q+(u*math.cos(k*TAU/6)+v*math.sin(k*TAU/6))*e*.36 for k in range(6)],[tuple(range(6))],mi or FLO[1])
def capim_m(): 
    C=cen.CAPIM or [(62,116,60),(82,142,64),(108,166,70),(134,186,80)]; n='cap%d_%d_%d'%C[-1][:3]
    return [bpy.data.materials.get(n+str(i)) or cen._mat0(n+str(i),tuple(min(255,int(v*k)) for v in c)) for i,(c,k) in enumerate(((C[0],.86),(C[len(C)//2],1.0),(C[-1],1.10)))]
def touceira(s,x,y,h=.3,n=6,ms=None,ab=1.):   # tufo de capim: lâminas dobradas
    ms=ms or capim_m()
    with cor_unica(s):
        for k in range(n):
            t=(k+.5)/n*2-1; w=.032+.012*R_.random(); q=h*(1.12-.45*abs(t))*rs(.8,1.15); dx=t*.62*h*ab; bx=x+t*.09; by=y+rs(-.03,.03); s.add([(bx-w,by,0),(bx+w,by,0),(bx+dx*.45+w*.8,by-.02,q*.62),(bx+dx,by-.05,q),(bx+dx*.45-w*.8,by-.02,q*.62)],[(0,1,2,3,4)],ms[(k*2+int(abs(x)*7))%3])
def pe(s,x,y,r,n=5,h=.24):   # capim e pedrinhas no pé das coisas (só onde o chão é capim)
    if not cen.CAPIM: return
    for k in range(n): a=-math.pi*(k+.5+rs(-.3,.3))/n; touceira(s,x+math.cos(a)*r,y+math.sin(a)*r*.8,h*rs(.8,1.25),5)
MUSG_=matr('musgo2',[(58,98,52),(84,130,60),(116,162,74)],5); CASCA=TRO; LIQ=mat('liquen',(150,170,120))
@novo(nat.arvore)
def arvore(x,y,e,f,m=None):
    e*=1.32; m=m or FOL[f]; jeito=R_.choice((0,0,1,2)); s=Peca()
    tr=[(x,y,0),(x+rs(-.07,.07)*e,y,.8*e),(x+rs(-.12,.12)*e,y,1.7*e)]
    for i,(a,b) in enumerate(zip(tr,tr[1:])): s.cil(*[(p+q)/2*0+p for p,q in zip(a,b)],.23*e-.05*e*i,b[2]-a[2]+.05,TRO,.17*e-.03*e*i,9)
    for k in range(6): a=k*TAU/6+rs(-.2,.4); L=rs(.42,.6)*e; s.linha([(x+math.cos(a)*.1*e,y+math.sin(a)*.1*e,.34*e),(x+math.cos(a)*L*.55,y+math.sin(a)*L*.5,.12*e),(x+math.cos(a)*L,y+math.sin(a)*L*.85,-.02)],.085*e,TRO,6)
    for l in(-1,1): s.linha([(x,y-.03,1.05*e),(x+l*.45*e,y-.1,1.65*e)],.07*e,TRO,6)
    # copa: saia larga embaixo, miolo, topo; os de trás primeiro
    J=((1.0,1.95,.70,7),(.62,2.5,.62,5),(.12,3.02,.60,2)) if jeito==0 else ((.86,1.9,.66,6),(.62,2.45,.6,5),(.36,2.95,.5,4),(.0,3.32,.42,1)) if jeito==1 else ((1.08,2.05,.62,8),(.7,2.42,.62,5),(.2,2.72,.62,3))
    s.pedra(x,y+.1,2.2*e,(.9*e,.85*e,.62*e),tom(m,-2),.2,2)
    for ia,(rr,zz,q,n) in enumerate(J):
        for k in range(n): a=k*TAU/n+ia*.5+rs(-.15,.15); w=q*rs(.86,1.14)*e; copa(s,x+math.cos(a)*rr*e,y+math.sin(a)*rr*.9*e,(zz+rs(-.1,.1))*e,w,w*.95,w*.78,m,.25,1,(ia-.8)*.5)
    pe(s,x,y,.5*e,4,.26); s.fecha('arv',y)
def copinha(s,x,y,e,m,n=5,z=.26,t=.17): 
    for k in range(n): a=k*TAU/n+rs(-.3,.3); r=(.32 if n>2 else .16)*e; q=rs(.27,.36)*e; copa(s,x+math.cos(a)*r,y+math.sin(a)*r*.7,z*e,q,q*.95,q*.95,m,t,1,-.2)
    copa(s,x+rs(-.05,.05),y+.02,(z+.2)*e,.34*e,.32*e,.3*e,m,t,1,.4)
@novo(nat.moita)
def moita(x,y,e,m=None,flor=None):
    s=Peca(); m=m or FOL[1]; copinha(s,x,y,e,m)
    if flor:
        for k in range(8): a=rs(math.pi*1.02,TAU*.99); r=rs(.1,.52)*e; flor5(s,x+math.cos(a)*r,y-.24*e+math.sin(a)*r*.5,(.62-r*.55)*e+.12,.085,flor if k%5 else FLO[2])
    pe(s,x,y,.5*e,3,.2); s.fecha('moita',y)
def _rocha(s,x,y,e,m):
    mm=m or PED; s.pedra(x,y,e*.36,(e,e*.85,e*.78),mm,.42,2).pedra(x+e*.92,y-.2*e,e*.2,(e*.46,e*.4,e*.4),mm,.4,2).pedra(x-e*.72,y-.36*e,e*.12,(e*.3,e*.26,e*.24),mm,.35,2).pedra(x-e*.16,y+.1*e,e*.66,(e*.62,e*.5,e*.5),mm,.42,2)
    if cen.CAPIM and mm in(PED,PED2):
        elip(s,x-e*.22,y-.02*e,e*1.0,e*.40,e*.30,e*.13,MUSG_); s.pedra(x+e*.35,y-.28*e,e*.74,(e*.3,e*.2,e*.13),MUSG_,.3,2)
    for k in range(5): a=rs(math.pi,TAU); s.pedra(x+math.cos(a)*e*rs(1.0,1.45),y+math.sin(a)*e*rs(.8,1.1),.03,(rs(.05,.11),rs(.05,.09),.07),mm,.3,1)
    pe(s,x,y,.95*e,5,.22)
@novo(nat.rocha)
def rocha(x,y,e,m=None): s=Peca(); _rocha(s,x,y,e,m); s.fecha('rocha',y)
@novo(kit.pinheiro)
def pinheiro(x,y,e,neve=0):
    e*=1.25; P=kit.PIN; s=Peca().cil(x,y,0,.2*e,.9*e,TRO,.14*e,9); [s.linha([(x,y,.2*e),(x+math.cos(a)*.38*e,y+math.sin(a)*.34*e,-.02)],.07*e,TRO,6) for a in[k*1.256+.3 for k in range(5)]]; nl=8; T=[tom(P,k) for k in(-2,-1,0,1,2)]; NV=[tom(kit.NEVE,k) for k in(-1,0,1)]
    for k in range(nl):
        u=k/(nl-1); r=(1.12-1.0*u)*e; z=(.62+2.55*u)*e; h=.62*e*(1-.25*u)
        with cor_unica(s):
            s.cil(x,y,z,r*.86,h,T[0],.05*e,12); n=max(6,int(17-10*u))
            for fila in(0,1):
                for j in range(n):
                    a=(j+.5*fila+.5*(k%2))*TAU/n+rs(-.06,.06); d=V3((math.cos(a),math.sin(a),0)); l=V3((-d.y,d.x,0)); q=r*(1-.36*fila)*rs(.92,1.12); w=TAU*q/n*.58; zb=z+h*(.10+.34*fila); p0=V3((x,y,zb+h*.42))+d*q*.38; p1=V3((x,y,zb+h*.02))+d*q*.8; p2=V3((x,y,zb-h*.2))+d*q*1.04; nn=V3((d.x*.7,d.y*.7,.7)); c=max(0,min(4,int((luzf(nn)+.2+u*.12+fila*.12+rs(-.1,.1))*4.6))); s.add([p0,p1-l*w,p2,p1+l*w],[(0,1,2,3)],T[c])
                    if neve and R_.random()<.8: o=V3((0,-.015,.035)); s.add([p0+o,p0.lerp(p1-l*w,.8)+o,p0.lerp(p2,.72)+o,p0.lerp(p1+l*w,.8)+o],[(0,1,2,3)],NV[min(2,c//2+(c>2))])
    s.cil(x,y,(.62+2.55)*e+.3*e,.07*e,.42*e,kit.NEVE if neve else T[3],0,6); pe(s,x,y,.36*e,3,.22); s.fecha('arv',y)
@novo(kit.palma)
def palma(x,y,e):
    s=Peca(); P=[(x+.032*e*k*k*1.0,y,.44*e*k) for k in range(8)]; P=[(x+.05*e*(k*.714)**2,y,.393*e*k) for k in range(8)]
    for i,(a,b) in enumerate(zip(P,P[1:])): s.linha([a,b],(.17-.009*i)*e,TRO if i%2 else MAD,9); s.linha([V3(b)-V3((0,0,.03)),V3(b)+V3((.01,0,.05))],(.185-.009*i)*e,MAE,9)
    T=V3(P[-1]); M=[tom(FOL[1],k) for k in(-1,0,1,2)]+[tom(FOL[0],k) for k in(0,1)]
    for k in range(5): a=k*1.25; s.pedra(T.x+math.cos(a)*.17*e,T.y+math.sin(a)*.15*e-.03,T.z-.1*e,(.11*e,.11*e,.12*e),MAE if k%2 else MAD,.05,2)
    for k in range(11):
        a=k*TAU/11+rs(-.12,.12); d=V3((math.cos(a),math.sin(a)*.95,0)); q=V3((-d.y,d.x,0)); L=rs(1.55,1.9)*e; pt=lambda t:T+d*L*t+V3((0,0,(.62*t-1.05*t*t)*L*.62))
        with cor_unica(s):
            n=9; s.linha([pt(i/5) for i in range(6)],.025*e,M[2],4)
            for i in range(n):
                t=(i+.8)/n; p=pt(t); g=.34*e*math.sin(math.pi*min(1,t*.86+.12))+.06*e; dd=(pt(min(1,t+.05))-p).normalized()
                for l in(-1,1): u=(q*l*.86+dd*.62-V3((0,0,.42))).normalized()*g; w=dd*.075*e; s.add([p-w,p+u*.6-w*.6,p+u,p+u*.6+w*.9,p+w],[(0,1,2,3,4)],M[(1 if l*q.x-q.y*l*.6<0 else 0)+(i%2)+(1 if d.z+.0>=0 and t<.5 else 0)])
    pe(s,x,y,.32*e,3,.22); s.fecha('palmeira',y)
@novo(kit.morta)
def morta(x,y,e,m=None):
    m=m or kit.SECA; s=Peca(); s.linha([(x,y,0),(x+.1*e,y,e)],.18*e,m,9).linha([(x+.1*e,y,.95*e),(x-.1*e,y,2*e)],.14*e,m,8).linha([(x-.1*e,y,1.95*e),(x+.2*e,y,2.9*e)],.09*e,m,7)
    for k in range(5): a=k*TAU/5+.4; s.linha([(x,y,.26*e),(x+math.cos(a)*.3*e,y+math.sin(a)*.26*e,.08*e),(x+math.cos(a)*.52*e,y+math.sin(a)*.44*e,-.02)],.075*e,m,6)
    def galho(p,d,L,r,n):
        q=p+d*L; s.linha([p,p+d*L*.5+V3((0,0,-.05*L)),q],r,m,5)
        if n>0:
            for j in range(2): a=(1 if j else -1)*rs(.45,.85); c_,s_=math.cos(a),math.sin(a); galho(q,V3((d.x*c_-d.z*s_,d.y+rs(-.25,.25),d.x*s_+d.z*c_+.12)).normalized(),L*rs(.5,.68),r*.62,n-1)
    for z,dx,dz in((1.2,.9,.6),(1.6,-1,.6),(2.1,.8,.7),(2.35,-.6,.8),(2.8,.3,1.)): galho(V3((x+(.06 if z<1.3 else -.05)*e,y-.03,z*e)),V3((dx,rs(-.3,.1),dz)).normalized(),rs(.55,.72)*e,.06*e,2 if z<2.6 else 1)
    s.pedra(x+.08*e,y-.16*e,.7*e,(.06*e,.03,.1*e),kit.PRE,0,1); pe(s,x,y,.34*e,3,.2); s.fecha('tronco',y)
@novo(kit.junco)
def junco(x,y):
    s=Peca(); ms=[tom(FOL[1],k) for k in(-1,0,1)]
    for k in range(4): touceira(s,x+(k-1.5)*.17,y+rs(-.12,.12),rs(.7,1.05),5,ms,.5)
    for k in range(4): X=x+rs(-.3,.3); Y=y+rs(-.1,.1); h=rs(.85,1.2); s.linha([(X,Y,0),(X+.03,Y,h)],.018,ms[2],4).cil(X+.03,Y,h-.12,.052,.28,TRO,.045,7).cil(X+.03,Y,h+.16,.014,.12,PALHA,.0,4)
    s.fecha('junco',y)
@novo(cen.tufos)
def tufos(n,ok,cs,hh=(.16,.34)):
    v=tufos_.cap[0][2].v; s=Peca(); ms=[cen._mat0('tf%d_%d'%(i,int(sum(c))),tuple(c)) for i,c in enumerate(cs)]
    for i in range(0,len(v),12):
        q=v[i:i+12]; x=sum((q[k][0]+q[k+1][0])/2 for k in(0,3,6,9))/4; y=sum(q[k][1] for k in(0,3,6,9))/4; h=max(p[2] for p in q); touceira(s,x,y,h*1.12,R_.choice((5,6,7)),ms)
        if R_.random()<.45: touceira(s,x+rs(.12,.24)*R_.choice((-1,1)),y+rs(-.1,.05),h*.8,4,ms)
    s.fecha('tufos')
tufos_=tufos
@novo(kit.gcogu)
def gcogu(x,y,e,m):
    C=kit.CAULE; s=Peca().cil(x,y,0,.34*e,.5*e,C,.24*e,12).cil(x,y,.45*e,.24*e,1.25*e,C,.2*e,12).cil(x,y,1.25*e,.34*e,.1*e,tom(C,2),.24*e,14).cil(x,y,1.16*e,.36*e,.1*e,C,.35*e,14)
    with cor_unica(s): s.cil(x,y,1.62*e,.3*e,.12*e,tom(C,-1),1.1*e,22)
    with cor_unica(s):
        P=[(1.18,1.66),(1.2,1.74),(1.14,1.86),(.98,2.02),(.74,2.16),(.44,2.26),(.0,2.3)]
        for (a,h),(b,g) in zip(P,P[1:]): s.cil(x,y,h*e,a*e,(g-h)*e,m,max(.001,b*e),22)
    for k in range(13):
        a=k*2.4; r=.98*math.sqrt((k+.4)/13)*e; zz=1.66*e+.62*e*math.sqrt(max(0,1-(r/(1.2*e))**2)); q=rs(.08,.17)*e; elip(s,x+math.cos(a)*r,y+math.sin(a)*r,zz,q,q,.045*e,tom(C,2),9,4)
    [gcg_(s,x+math.cos(a)*.5*e,y+math.sin(a)*.42*e,rs(.18,.28)*e,m) for a in(3.7,4.6,5.6)]; pe(s,x,y,.36*e,2,.2); s.fecha('gcogu',y)
def gcg_(s,x,y,e,m): s.cil(x,y,0,.32*e,1.5*e,kit.CAULE,.24*e,8).cil(x,y,1.4*e,1.05*e,.4*e,m,.9*e,12).cil(x,y,1.8*e,.9*e,.5*e,m,.2*e,12).pedra(x-.3*e,y-.4*e,2.05*e,(.2*e,.2*e,.1*e),kit.CAULE,.0,1)
@novo(kit.cristal)
def cristal(x,y,e,m):
    s=Peca(); T=[tom(m,k) for k in(-2,-1,0,1,2)]
    for k in range(9):
        a=k*2.4+.3; r=.25*e*math.sqrt(k); h=(rs(1.5,1.9) if k==0 else rs(.55,1.35)*(1-.05*k))*e; w=(.21 if k<4 else .14)*e; d=V3((math.cos(a)*.34*min(1,k),math.sin(a)*.22*min(1,k)-.04,1)).normalized(); p=V3((x+math.cos(a)*r,y+math.sin(a)*r*.8,-.05)); u=d.cross(V3((0,1,0))).normalized(); v=d.cross(u).normalized(); n=6; f0=rs(0,1)
        A=[p+(u*math.cos(f0+j*TAU/n)+v*math.sin(f0+j*TAU/n))*w*.8 for j in range(n)]; B=[p+d*h*.72+(u*math.cos(f0+j*TAU/n)+v*math.sin(f0+j*TAU/n))*w for j in range(n)]; C=p+d*h+u*w*.2
        with cor_unica(s):
            for j in range(n):
                i=(j+1)%n; nn=((A[j]+A[i])/2-p).normalized(); c=max(0,min(4,int((luzf(nn)+.5)*4.2))); s.add([A[j],A[i],B[i],B[j]],[(0,1,2,3)],T[c]).add([B[j],B[i],C],[(0,1,2)],T[min(4,c+1)])
                if nn.y<-.2 and nn.x<.3: q=A[j].lerp(A[i],.5); g=B[j].lerp(B[i],.5); o=nn*.01; s.add([q.lerp(g,.45)+o,q.lerp(g,.5)+(A[i]-A[j])*.16+o,q.lerp(g,.92)+(A[i]-A[j])*.1+o,q.lerp(g,.9)+o],[(0,1,2,3)],T[4])
    for k in range(6): a=k*1.05; s.pedra(x+math.cos(a)*.52*e,y+math.sin(a)*.42*e,.05,(.14*e,.12*e,.1*e),PED,.35,2)
    s.fecha('cristal',y)
@novo(kit.coral)
def coral(x,y,e,m):
    s=Peca()
    for k in range(4): a=k*1.6; s.pedra(x+math.cos(a)*.25*e,y+math.sin(a)*.2*e,.06,(.26*e,.22*e,.14*e),PED,.3,2)
    def g(p,d,L,r,n):
        q=p+d*L; s.linha([p,q],r,m,7).pedra(q.x,q.y,q.z,(r*1.25,)*3,tom(m,1 if n else 2),.0,1)
        if n: [g(q,(d+V3((rs(-.75,.75),rs(-.4,.4),rs(.1,.6)))).normalized(),L*.72,r*.76,n-1) for _ in range(2 if n<3 else 3)]
    for k in range(3): g(V3((x+(k-1)*.18*e,y,.05)),V3(((k-1)*.5,rs(-.2,.1),1)).normalized(),.42*e,.1*e,3 if k==1 else 2)
    for k in range(3): X=x+(k-1)*.42*e; s.cil(X,y-.3*e,0,.09*e,rs(.2,.36)*e,kit.COR[(k+1)%3],.12*e,9).cil(X,y-.3*e,.2*e,.07*e,.14*e,kit.PRE,.08*e,8)
    s.fecha('coral',y)
@novo(kit.espinho)
def espinho(x,y,e,m=None):
    m=m or kit.SECA; s=Peca()
    for k in range(9):
        a=k*TAU/9+rs(-.3,.3); h=rs(.35,.8)*e; P=[V3((x,y,0)),V3((x+math.cos(a)*.22*e,y+math.sin(a)*.16*e,h*.7)),V3((x+math.cos(a)*.46*e,y+math.sin(a)*.3*e,h)),V3((x+math.cos(a)*.62*e,y+math.sin(a)*.4*e,h*.72))]; s.linha(P,.026,m if k%2 else tom(m,1),4)
        for j in range(4): p=P[1].lerp(P[2],j/3); s.linha([p,p+V3((rs(-.09,.09),-.02,rs(.05,.11)))],.012,tom(m,2),3)
    s.fecha('espinho',y)
@novo(kit.cacto)
def cacto(x,y,e):
    G=FOL[1]; T=[tom(G,k) for k in(-1,0,1,2)]; s=Peca()
    def gomo(P,r):   # coluna com gomos e espinhos claros
        n=12
        with cor_unica(s):
            for a,b in zip(P,P[1:]):
                a,b=V3(a),V3(b); d=(b-a).normalized(); u=d.cross(V3((0,1,.01))).normalized(); v=d.cross(u); R=lambda c,j:c+(u*math.cos(j*TAU/n)+v*math.sin(j*TAU/n))*r*(1 if j%2 else .8)
                for j in range(n): i=j+1; nn=(u*math.cos((j+.5)*TAU/n)+v*math.sin((j+.5)*TAU/n)); s.add([R(a,j),R(a,i),R(b,i),R(b,j)],[(0,1,2,3)],T[max(0,min(3,int((luzf(nn)+.45)*3.4)+(j%2)*0))])
            elip(s,*P[-1],r*.93,r*.93,r*.8,T[2],10,5)
        for a,b in zip(P,P[1:]):
            a,b=V3(a),V3(b); L=(b-a).length
            for q in range(max(1,int(L/(.2*e)))):
                for o in(-.55,0,.55): p=a.lerp(b,(q+.5)/max(1,int(L/(.2*e))))+V3((o*r*1.5,-r*(1.02-abs(o)*.6),0)); s.add([p,p+V3((.045*e,-.02,.05*e)),p+V3((-.045*e,-.02,.05*e))],[(0,1,2)],kit.OSSO)
    gomo([(x,y,0),(x,y,1.7*e)],.24*e); gomo([(x-.2*e,y,.7*e),(x-.56*e,y,.82*e),(x-.62*e,y,1.4*e)],.14*e); gomo([(x+.2*e,y,1.0*e),(x+.56*e,y,1.12*e),(x+.62*e,y,1.7*e)],.14*e)
    flor5(s,x-.03,y-.1,1.95*e,.13*e,FLO[0]); flor5(s,x+.62*e,y-.06,1.88*e,.09*e,FLO[0]); [s.pedra(x+a*e,y-.24*e,.04,(.1*e,.08*e,.06*e),PED2,.3,1) for a in(-.32,.2,.36)]; s.fecha('cacto',y)
TIJ=matr('tijo',[(150,82,66),(176,100,78),(198,122,94)],1,tipo='tijolo'); LATAO=mat('latao',(214,164,84)); VDE=mat('vidE',(255,238,170)); FO_=mat('fol_j',(70,122,58)); HERA=matr('hera',[(44,92,54),(66,122,60),(98,156,72)],4)
def telha(s,p,u,n,w,h,g,m):   # telha com a beira arredondada: p = meio de cima, u = largura, n = para fora
    d=n.cross(u).normalized(); d=d if d.z<0 else -d; P=[p-u*w*.48,p-u*w*.48+d*h*.72,p-u*w*.28+d*h*.94,p+d*h,p+u*w*.28+d*h*.94,p+u*w*.48+d*h*.72,p+u*w*.48]; k=len(P); q=n*g
    s.add([a+q*(1 if 0<i<6 else .3) for i,a in enumerate(P)]+[a-q*.4 for a in P],[tuple(range(k)),*[(i,(i+1)%k,k+(i+1)%k,k+i) for i in range(1,5)]],m)
def chama_(s,x,y,z): import modelos3; modelos3.chama(s,x,y,z,.16,.42,5)
def telhado(s,x,y,z0,w,d,a,tel,of=.42,fr=.35,passo=.3,cume=MAE,lados=(-1,1),teto=None):
    """duas águas com telhas em fiadas desencontradas; z0 = altura da parede"""
    L=(d/2+of)/math.cos(a); nf=max(4,round(L/passo)); W=w+2*fr; nt=max(5,round(W/.3)); wt=W/nt; hx=L/nf; X0=x-W/2
    for l in lados:
        n=V3((0,l*math.sin(a),math.cos(a))); u=V3((1,0,0)); dn=V3((0,l*math.cos(a),-math.sin(a))); topo=V3((x,y,z0+(d/2)*math.tan(a)+.1))
        s.add([topo+V3((q*W/2,0,-.06))+dn*k for q,k in((-1,0),(1,0),(1,L),(-1,L))],[(0,1,2,3)] if l<0 else [(3,2,1,0)],tom(tel[0],-2))
        for i in range(nf):
            for j in range(nt+(i%2)):
                xx=X0+(j+.5-(i%2)*.5)*wt; ww=wt
                if i%2 and j in(0,nt): xx=X0+wt*.25 if j==0 else X0+W-wt*.25; ww=wt*.5
                m=R_.choice(tel); r=R_.random(); m=tom(m,-1) if r<.13 else tom(m,1) if r<.24 else m
                telha(s,topo+dn*hx*i*1.0+V3((xx-x,0,0))+n*.02,u,n,ww,hx*1.24,.055+.012*rs(-1,1),m)
        for q in(-1,1): s.linha([topo+V3((q*(W/2+.02),0,.02)),topo+V3((q*(W/2+.02),0,.0))+dn*(L+.05)],.06,cume,6)
    zc=z0+(d/2)*math.tan(a)+.16
    nk=max(4,round(W/.42)); [s.cil(X0+(k)*W/nk,y,zc-.02,.12,W/nk*1.02,tom(tel[0],-1) if k%2 else tel[0],.135,9,ry=math.pi/2) for k in range(nk)]
    return zc
def janela(s,X,yf,z,w=.66,h=.66,vid=None,mad=None,flor=1,folha=None):
    mad=mad or MAE; v=vid or VID; s.cx(X,yf-.03,z,w+.2,.12,h+.2,mad).cx(X,yf-.075,z,w,.08,h,v).cx(X-w*.2,yf-.118,z+h*.18,w*.3,.01,h*.26,VDE); s.cx(X,yf-.12,z,.05,.04,h,mad).cx(X,yf-.12,z+.02,w,.04,.05,mad).cx(X,yf-.09,z+h/2+.13,w+.34,.18,.08,mad)
    if folha: [s.cx(X+l*(w/2+.19),yf-.08,z,.24,.06,h+.1,folha).cx(X+l*(w/2+.19),yf-.115,z+h*.25,.2,.03,.05,tom(folha,-1)).cx(X+l*(w/2+.19),yf-.115,z-h*.25,.2,.03,.05,tom(folha,-1)) for l in(-1,1)]
    if flor:
        s.cx(X,yf-.2,z-h/2-.17,w+.22,.24,.17,MAD); copinha_(s,X,yf-.22,z-h/2-.06,w/2+.06)
        for k in range(6): flor5(s,X-w/2+(k+.5)*w/6+rs(-.03,.03),yf-.36,z-h/2+rs(-.05,.07),.062,R_.choice((FLO[0],FLO[1],FLO[2],FLO[3])),FLO[1] if k%2 else FLO[2])
def copinha_(s,x,y,z,r): [copa(s,x+(k-1)*r*.68,y,z,r*.42,.12,.12,FOL[1],.11,1) for k in range(3)]
def lampiao(s,x,y,z,l=1): s.linha([(x-l*.16,y+.12,z+.2),(x,y,z+.24),(x,y,z+.12)],.022,FER,5).cx(x,y,z,.15,.15,.2,VID).cil(x,y,z+.1,.13,.1,FER,.02,6).cil(x,y,z-.13,.09,.04,FER,.09,6); BR.append((x,y,z,'l'))
def porta(s,X,yf,w=.72,h=1.24,z=.28,mad=None,mold=None):
    mad=mad or MAD; mold=mold or MAE; s.cx(X,yf-.05,z+h/2+.04,w+.26,.14,h+.14,mold); n=4
    [s.cx(X-w/2+(k+.5)*w/n,yf-.12,z+h/2,w/n*.97,.06,h,mad if k%2 else tom(mad,1) if 0 else mad) for k in range(n)]; [s.cx(X-.06,yf-.16,z+h*q,w*.78,.03,.07,FER) for q in(.22,.78)]; s.pedra(X+w*.33,yf-.18,z+h*.48,(.045,.04,.045),LATAO,0,1).cx(X,yf-.1,z+h+.13,w+.36,.2,.1,mold)
def degraus_(s,X,yf,m=PED2): s.cx(X,yf-.28,.13,1.0,.42,.26,m).cx(X,yf-.55,.065,1.24,.36,.13,m)
def hera(s,x,y,z0,z1,w,n=26):   # trepadeira na parede
    with cor_unica(s):
        for k in range(n): t=k/n; px=x+math.sin(t*7+x)*w*(1-t*.5)+rs(-.1,.1); z=z0+(z1-z0)*t; e=rs(.08,.14); a=rs(-.9,.9); d=V3((math.sin(a),-.15,-math.cos(a))); l=V3((math.cos(a),0,math.sin(a))); p=V3((px,y-rs(.02,.07),z)); s.add([p-d*e*.6,p-l*e*.6,p+d*e*.8,p+l*e*.6],[(0,1,2,3)],tom(HERA,R_.choice((-1,0,0,1,2))))
def chamine(s,x,y,z,h,m=None):
    m=m or TIJ; s.cx(x,y,z,.52,.52,h,m).cx(x,y,z+h/2+.03,.66,.66,.12,PED2).cx(x,y,z+h/2+.12,.4,.4,.1,kit.PRE); [s.cil(x+a,y,z+h/2+.06,.09,.26,TIJ,.075,8) for a in(-.13,.13)]
import json,sys,os
MAPA=(sys.argv[1] if len(sys.argv)>1 and 'gera' in sys.argv[0] else os.path.basename(sys.argv[0])[:-3]); SERV=json.load(open('serv.json')).get(MAPA,{}) if os.path.exists('serv.json') else {}
NCASA=[]
def servico(rot,soma=-1): return SERV.get(rot+str(sum(p[2]==rot for p in PORTAS)+soma),'')
def _tel(n,*cs): return [cen._mat0('tl_%s%d'%(n,i),c) for i,c in enumerate(cs)]
TELS=dict(verde=_tel('vd',(62,124,84),(78,146,96),(50,106,74),(98,166,108)),marrom=_tel('mr',(128,82,58),(148,98,68),(110,70,52),(166,114,80)),roxo=_tel('rx',(108,72,172),(128,90,196),(90,58,148),(150,112,214)),ardosia=_tel('ar',(70,76,98),(86,92,116),(58,62,84),(104,110,134)),laranja=_tel('lj',(214,124,54),(232,146,68),(192,104,46),(244,168,90)),vinho=_tel('vn',(146,48,58),(168,62,68),(124,40,52),(188,80,82)),palha=_tel('ph',(202,164,84),(218,184,102),(182,142,70),(232,204,126)))
PAREDES=dict(pedra=matr('pedcasa',[(150,142,136),(174,166,156),(196,188,176)],1.4),tabua=matr('madcasa',[(150,108,72),(174,130,88),(196,152,108)],4),tijolo=matr('tijcasa',[(166,98,78),(186,114,90),(204,132,106)],1,tipo='tijolo'),rosado=matr('parcr',[(222,186,160),(236,204,178),(246,220,196)],1.4),azulado=matr('parca',[(196,206,214),(212,222,228),(228,236,240)],1.4),lilas=matr('parcl',[(204,190,220),(220,208,234),(234,226,244)],1.4),verdoso=matr('parcv',[(204,212,176),(218,226,192),(232,238,210)],1.4))
SV_TEL=dict(taverna='vinho',ferreiro='ardosia',artefato='roxo',pocao='verde',mercado='laranja'); SV_PAR=dict(taverna=None,ferreiro='pedra',artefato='lilas',pocao='verdoso',mercado='rosado')
CRQ=[cen._mat0('crq%d'%i,c) for i,c in enumerate(((186,120,255),(120,214,240),(255,214,110)))]; MAC_=[cen._mat0('mcq%d'%i,c) for i,c in enumerate(((220,64,56),(240,160,54),(112,180,76)))]
def enfeita(s,sv,x,yf,X,w,h,z0):   # o que mostra de longe que loja é aquela
    l=1 if X<=x else -1; e0=x+l*(w/2-.42); e1=x-l*(w/2-.42); OUQ=LATAO
    if sv=='taverna':
        for q,(a,b,z) in enumerate(((0,0,0),(-l*.44,.0,0),(-l*.22,.02,.46))): s.cil(e0+a,yf-.34+b,z,.2,.46,MAD,.2,12); [s.cil(e0+a,yf-.34+b,z+u,.215,.04,FER,.215,12) for u in(.08,.34)]
        s.linha([(x-w/2,yf-.42,h+.02),(x,yf-.46,h-.16),(x+w/2,yf-.42,h+.02)],.014,CSTR,3); [(s.cx(x-w/2+(k+.5)*w/6,yf-.45,h-.16-.10*(1-abs(k-2.5)/2.5),.1,.1,.15,VID),BR.append((x-w/2+(k+.5)*w/6,yf-.45,h-.2,'l'))) for k in range(6)]
    if sv=='ferreiro':
        s.cil(e0,yf-.42,0,.17,.3,TRO,.16,10).cx(e0,yf-.42,.4,.44,.2,.12,FER).cil(e0+.2,yf-.42,.41,.08,.2,FER,.01,8,ry=math.pi/2).cx(e0-.04,yf-.5,.5,.1,.16,.09,FER).linha([(e0-.02,yf-.46,.5),(e0+.24,yf-.4,.56)],.02,MAE,4)
        q=x-l*(w/2-.9); s.cx(e1,yf-.12,1.02,.8,.06,.06,MAE).cx(e1,yf-.12,.5,.8,.08,.08,MAE)
        for k in range(3): a=e1-.26+k*.26; s.cx(a,yf-.17,.86,.055,.03,.62,cen._mat0('acoq',(196,206,226))).cx(a,yf-.18,.56,.2,.04,.045,OUQ).cx(a,yf-.18,.47,.045,.04,.14,MAE)
        s.cx(x+l*.0+w*.28,yf-.0,h*.0+.0,.01,.01,.01,FER)
    if sv=='artefato':
        for a in(e0,e1):
            s.cil(a,yf-.34,0,.2,.12,PED,.18,10).cil(a,yf-.34,.12,.1,.34,PED2,.09,8).cil(a,yf-.34,.44,.17,.08,OUQ,.19,10); s.pedra(a,yf-.34,.74,(.13,.13,.24),CRQ[0 if a==e0 else 1],.0,1); BR.append((a,yf-.34,.74,'l'))
        for k in range(5): a=x-w/2+.35+k*(w-.7)/4; s.add([(a-.09,yf-.3,h+.1),(a+.09,yf-.3,h+.1),(a,yf-.31,h-.2)],[(0,2,1)],TELS['roxo'][3] if k%2 else OUQ)
    if sv=='pocao':
        s.linha([(x-w/2+.2,yf-.3,h-.02),(x+w/2-.2,yf-.3,h-.02)],.02,MAE,4)
        for k in range(8): a=x-w/2+.35+k*(w-.7)/7; abs(a-X)>.55 and copa(s,a,yf-.32,h-.2,.09,.08,.17,FOL[k%2],.09)
        for i,(a,m) in enumerate(((e0-.2,(232,60,84)),(e0+.02,(80,140,240)),(e0+.22,(96,196,110)))): v=cen._mat0('frq%d'%i,m); s.cil(a,yf-.34,0,.1,.14,v,.1,10).cil(a,yf-.34,.14,.1,.07,v,.035,10).cil(a,yf-.34,.2,.035,.08,cen._mat0('vdq',(220,240,248)),.035,8).cil(a,yf-.34,.28,.045,.05,MAD,.045,8)
    if sv=='mercado':
        for i,a in enumerate((e0,e1)):
            s.cx(a,yf-.36,.16,.62,.4,.3,MAD).cx(a,yf-.36,.31,.54,.32,.05,MAE); [s.pedra(a-.2+(q%4)*.13,yf-.46+(q//4)*.14,.37,(.075,.075,.07),MAC_[(i+q//4)%3],.03,2) for q in range(8)]
CSTR=cen._mat0('cstr',(120,96,70))
@novo(nat.casa)
def casa(x,y,w,d,h=2.0,porta=0,tel=None,cham=1,rot='casa'):
    sv=servico(rot); hum=tel is None or tel is AZ or tel is VERM; vr=len(NCASA)%6; not sv and hum and NCASA.append(1); par0=None
    if sv in SV_TEL:
        tel=TELS[SV_TEL[sv]] if hum else [cen._mat0(t.name+sv,tuple(int(a*.55+b*.45) for a,b in zip(CSM[t.name][1],CSM[u.name][1]))) if t.name in CSM and u.name in CSM else t for t,u in zip(tel,TELS[SV_TEL[sv]])]; par0=SV_PAR[sv] if hum else None
    elif hum and SERV: tel=[AZ,VERM,TELS['palha'],TELS['marrom'],AZ,VERM][vr]; par0=[None,'pedra','tabua','azulado','tijolo',None][vr]
    tel=tel or AZ; par=PAREDES[par0] if par0 else nat.PAR; s=Peca(); a=.72; z0=h+.3; yf=y-d/2; X=x+porta; pd=PED2; est=int(abs(x*7+y*13))%3
    s.cx(x,y,.17,w+.22,d+.22,.34,pd).cx(x,y,.3+h/2,w,d,h,par)
    nq=int((w+.2)/.42)   # alicerce de pedra aparente
    for k in range(nq): q=x-(w+.2)/2+(k+.5)*(w+.2)/nq; abs(q-X)>.6 and s.pedra(q,yf-.12,.17+rs(-.02,.03),(.235,.09,.17),PED if k%3==1 else PED2,.16,2)
    vao=[x-w/2+.09,x+w/2-.09,X-.62,X+.62]; [s.cx(q,yf-.035,.3+h/2,.17,.13,h,MAE) for q in vao]; [s.cx(x+l*(w/2+.02),y+q,.3+h/2,.1,.16,h,MAE) for l in(-1,1) for q in(-d/2+.08,0,d/2-.08)]
    s.cx(x,yf-.04,.4,w+.1,.13,.15,MAE).cx(x,yf-.05,h+.2,w+.14,.16,.18,MAE)
    js=[x+q for q in((-w*.3,w*.3) if abs(porta)<.3 else(-porta,))]
    for q in(-1,1):   # escoras em diagonal no enxaimel
        q0=x+q*(w/2-.12); jv=min(js,key=lambda j:abs(j-q0)); g=q*min(.55,max(.2,abs(q0-jv)-.62)); abs(q0-jv)>.8 and s.linha([(q0,yf-.05,1.1),(q0-g,yf-.05,.48)],.055,MAE,4).linha([(q0,yf-.05,1.25),(q0-g,yf-.05,h+.1)],.055,MAE,4)
    s.tri(x-w/2+.06,y,z0,d,.12,(d/2)*math.tan(a),par,math.pi/2).tri(x+w/2-.06,y,z0,d,.12,(d/2)*math.tan(a),par,math.pi/2)
    zc=telhado(s,x,y,z0,w,d,a,tel)
    cor=dict(taverna=VERM[2],ferraria=FER).get(rot,(AZ[3] if tel is not AZ else VERM[2],FOL[0],MAD)[est]); fl=cor if cor in(MAD,FER) else cen._mat0('folj%s'%cor.name,tuple(int(v) for v in CSM[cor.name][1]))
    for q in js: janela(s,q,yf,1.36,.64,.62,folha=fl)
    globals()['porta'](s,X,yf); degraus_(s,X,yf); lampiao(s,X+(.62 if porta<=0 else -.62),yf-.26,1.5,1 if porta<=0 else -1)
    # alpendre com telhinhas sobre a porta
    n=V3((0,-.5,.866)); [telha(s,V3((X-.6+(j+.5)*.2,yf-.06-.27*i*.866,1.98-.27*i*.5)),V3((1,0,0)),n,.2,.33,.04,tom(R_.choice(tel),R_.choice((0,0,-1)))) for i in range(3) for j in range(6)]; [s.linha([(X+l*.52,yf-.06,1.42),(X+l*.52,yf-.6,1.68)],.04,MAE,5) for l in(-1,1)]
    if w>3.4 and rot not in('ferraria',):   # trapeira: janela no telhado
        xt=x-w*.22 if cham and porta<=.3 or porta>=0 else x-w*.05; dy=d/2*.52; yt=y-dy; zb=z0+(d/2-dy)*math.tan(a); wt=1.0; ht=.72; yF=yt-.34
        s.cx(xt,yt+.25,zb+.18,wt,1.15,ht+.1,par); [s.cx(xt+l*(wt/2-.04),yF-.0,zb+.16,.1,.12,ht,MAE) for l in(-1,1)]; s.cx(xt,yF-.02,zb-.16,wt+.12,.14,.1,MAE); janela(s,xt,yF+.02,zb+.2,.44,.42,flor=0); hh=.5; s.add([(xt-wt/2,yF-.02,zb+ht/2+.14),(xt+wt/2,yF-.02,zb+ht/2+.14),(xt,yF-.02,zb+ht/2+.14+hh)],[(0,1,2)],par); BR.append((xt,yF,zb+.2,'l'))
        for l in(-1,1):
            u=V3((0,1,0)); nn=V3((l*hh,0,wt/2+.12)).normalized(); tp=V3((xt,0,zb+ht/2+.24+hh)); dn=V3((l*(wt/2+.12),0,-hh-.1)).normalized(); LL=math.hypot(wt/2+.12,hh+.1)
            s.add([tp+V3((0,yF-.06,-.03)),tp+dn*LL+V3((0,yF-.06,-.03)),tp+dn*LL+V3((0,yF+1.35,-.03)),tp+V3((0,yF+1.35,-.03))],[(0,1,2,3)],tom(tel[0],-2))
            for i in range(3):
                for j in range(5): telha(s,tp+dn*LL*i/3+V3((0,yF-.08+(j+.5)*.28,0)),u,nn,.28,LL/3*1.3,.045,tom(R_.choice(tel),R_.choice((0,0,0,-1,1))))
            s.linha([(xt,yF-.13,zb+ht/2+.26+hh),(xt+l*(wt/2+.14),yF-.13,zb+ht/2+.12)],.055,MAE,5)
        s.cil(xt,yF-.1,zb+ht/2+.28+hh,.09,1.4,tel[0],.09,8,rx=-math.pi/2)
    if cham: chamine(s,x+w*.28,y+.3,z0+d*.5-.02,1.5 if sv!='ferreiro' else 1.9,None if sv!='ferreiro' else PAREDES['pedra']); sv=='ferreiro' and (chama_(s,x+w*.28,y+.3,z0+d*.5+1.05),BR.append((x+w*.28,y+.3,z0+d*.5+1.1,'b')))
    if est!=1 and sv not in('ferreiro','artefato'): hera(s,x-w/2+.16 if porta>=0 else x+w/2-.16,yf-.09,.3,h+.35,.16,30)
    # vida em volta: vaso e tufos no pé da parede
    if sv: enfeita(s,sv,x,yf,X,w,h,z0)
    for l in(-1,1) if not sv else ():
        q=x+l*(w/2-.28)
        if abs(q-X)>.95: s.cil(q,yf-.32,0,.13,.26,TIJ,.18,10); copa(s,q,yf-.32,.38,.21,.2,.18,FOL[1],.12); [flor5(s,q+rs(-.13,.13),yf-.5,.4+rs(-.05,.13),.06,FLO[(est+k)%4]) for k in range(3)]
    if cen.CAPIM: [touceira(s,q,yf-.24+rs(-.05,.03),rs(.18,.3),5) for q in[x-w/2+rs(0,w) for _ in range(int(w*1.6))] if abs(q-X)>.75]
    s.fecha(rot,yf)

@novo(nat.trigal)
def trigal(x0,y0,x1,y1,h=.62):
    y=y0; T=[tom(PALHA,k) for k in(-1,0,1,2)]; n_=0
    while y<y1:
        x=x0; s=Peca()
        while x<x1:
            with cor_unica(s):
                for j in range(3):
                    X=x+rs(-.07,.07); q=rs(-.1,.1); H=h*rs(.86,1.12); s.add([(X-.016,y,0),(X+.016,y,0),(X+q+.012,y-.02,H),(X+q-.012,y-.02,H)],[(0,1,2,3)],T[0]); p=V3((X+q,y-.025,H-.04)); d=V3((q*1.4,-.03,1)).normalized(); l=V3((1,0,0)); t=T[(j+n_)%3+1]
                    for g in range(4): c=p+d*g*.055; s.add([c-l*.012,c-l*.055+d*.05,c+d*.1,c+l*.055+d*.05,c+l*.012],[(0,1,2,3,4)],t)
                    s.add([p+d*.24,p+d*.36+l*.03,p+d*.27+l*.01],[(0,1,2)],T[3])
            x+=.21; n_+=1
        s.fecha('trigo',y); y+=.36
