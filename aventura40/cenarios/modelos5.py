"""Arquitetura de cada povo (30/dez/2026): lunares, solares, Gor, deserto e porto ganham casa e torre próprias. Mesma medida e mesma porta das antigas (o @novo roda a antiga muda). Só entra no mapa novo (EXTRAI)."""
import modelos2 as M2, modelos3 as M3_, modelos4 as M4, kit, nat, cen, random as R_
from modelos4 import *
from modelos3 import tabuas,chama,cone_telhas
from modelos2 import telhado,chamine,TELS,SV_TEL,enfeita,TIJ
from kit import OURO,PRE,OSSO,LON,NEVE,CRIS,SECA,M3
V3=Vector; TAU=math.tau; MAPA=M2.MAPA
_=lambda n,*cs:[cen._mat0('%s%d'%(n,i),c) for i,c in enumerate(cs)]
# ---- cores dos povos
LUA_R=_('lur',(74,72,158),(92,90,184),(60,58,134),(112,112,206)); LUA_T=_('lut',(44,112,140),(58,134,160),(36,92,120),(82,160,182)); LUA_V=_('luv',(112,66,152),(134,84,176),(92,52,128),(156,106,198))
SOL_R=_('sor',(196,62,48),(218,84,60),(168,48,44),(236,112,76)); SOL_L=_('sol_l',(222,132,46),(240,156,64),(196,108,38),(250,182,92)); SOL_V=_('sov',(150,46,70),(174,62,84),(126,36,58),(196,84,100))
PALE=matr('pale',[(214,200,178),(234,222,200),(248,240,222)],2,tipo='pedra'); PRAT=matr('prat5',[(150,160,190),(178,188,214),(206,214,234)],2,tipo='pedra'); ROXM=matr('roxm',[(58,44,78),(76,58,100),(98,78,124)],3,tipo='madeira'); PRATA5=cen._mat0('prata5',(206,220,240))
TORA=matr('tora5',[(78,50,42),(102,68,52),(128,88,64)],3,tipo='madeira'); COURO=_('cou',(146,92,60),(168,110,72),(122,76,54),(186,130,88)); RUBR=_('rub',(158,44,40),(182,58,48),(134,36,38)); FERR=cen._mat0('fer5',(66,62,76))
AZUL=_('azd',(40,104,184),(58,128,208),(34,86,158),(86,154,226)); TURQ=_('tqd',(36,142,150),(54,166,170),(28,118,130),(92,190,188)); CAL=matr('cal5',[(214,216,214),(232,234,230),(246,248,244)],2,tipo='pedra'); BARR=matr('barr5',[(206,158,106),(226,180,124),(240,200,148)],2,tipo='pedra'); LUZC=cen._mat0('luzc5',(150,236,246)); VID5=cen._mat0('vid5',(255,216,120))
def escolhe(nome,L,so=-1):   # cor do telhado pelo serviço da casa; sem serviço, alterna
    sv=M2.servico(nome,so); i=sum(p[2]==nome for p in PORTAS); return sv,({'taverna':L[-1],'artefato':L[1],'mercado':L[1],'pocao':L[1]}.get(sv,L[0]) if sv else L[i%2 if len(L)<3 else i%3])
# ---- ferramentas
def pele(s,f,nu,nv,ms,lift=.035,quina=.35,som=.06):
    """telhas sobre uma superfície f(u,v): u de lado, v de baixo (0) para cima (1); fiadas desencontradas"""
    with cor_unica(s):
        N=lambda u,v:(lambda a,b:(lambda c:(c if c.z>0 else -c).normalized() if c.length>1e-7 else V3((0,0,1)))(a.cross(b)))(f(min(1,u+.01),v)-f(max(0,u-.01),v),f(u,min(1,v+.01))-f(u,max(0,v-.01)))
        G=[[f(i/nu,j/nv) for i in range(nu+1)] for j in range(nv+1)]; s.add([p-N(i/nu,j/nv)*som for j,L in enumerate(G) for i,p in enumerate(L)],[(j*(nu+1)+i,j*(nu+1)+i+1,(j+1)*(nu+1)+i+1,(j+1)*(nu+1)+i) for j in range(nv) for i in range(nu)],tom(ms[0],-2))
    for j in range(nv):
        d=.5*(j%2)
        for i in range(-1,nu+1):
            u0,u1=(i+d)/nu,(i+1+d)/nu; a,b=max(0,u0),min(1,u1)
            if b-a<.15/nu: continue
            m=(a+b)/2; v0,v1=j/nv,(j+1)/nv; vb=max(-.02,v0-.42/nv); n=N(m,(v0+v1)/2); q=lambda u,v,h:f(u,max(0,v))+(f(u,0)-f(u,.02))*max(0,-v)/.02+n*h
            c=ms[(i*3+j*5+R_.randrange(2))%len(ms)]; w=(b-a)*quina; P=[q(a,v1,.008),q(a,v0+.10/nv,lift),q(a+w,vb+.06/nv,lift),q(m,vb,lift),q(b-w,vb+.06/nv,lift),q(b,v0+.10/nv,lift),q(b,v1,.008)]
            s.add(P,[tuple(range(7))],tom(c,R_.choice((0,0,0,1,-1))) if hasattr(c,'name') else c); s.add([P[2],P[3],P[4]]+[p-n*lift*1.3 for p in(P[2],P[3],P[4])],[(0,3,4,1),(1,4,5,2)],tom(c,-2))
def asa(x,y,z,R,H,k=1.7,bico=.42,fim=1.0,ry=None):
    """telhado de quatro águas em curva, com as pontas viradas para cima. Devolve as águas (frente, esquerda, direita, fundo) como f(u,v)"""
    ry=ry or R; q=lambda v:(1-v*fim)**k; h=lambda v:H*v
    def L(ax,l):
        def f(u,v):
            t=u*2-1; e=q(v); lev=bico*abs(t)**5*(1-v)**4+0*v; a=t*e*(1+.06*abs(t)**6*(1-v)**4)
            return V3((x+a*R,y+l*e*ry,z+h(v)+lev)) if ax==0 else V3((x+l*e*R,y+a*ry,z+h(v)+lev))
        return f
    return L(0,-1),L(1,-1),L(1,1),L(0,1)
def espinha(s,F,ms,r=.05,n=9,r2=None):   # cumeeira nas quinas do telhado
    for f,u in((F[0],0),(F[0],1)): s.linha([f(u,i/n)+V3((0,0,.05)) for i in range(n+1)],r,ms,6)
def porta_arco(s,x,yf,w,h,z,moldura,folha,ferro,luz=None):
    s.cx(x,yf-.02,z+h*.42,w+.30,.2,h*.84,moldura); arc(s,x,yf-.12,z+h*.84,w/2+.15,.2,moldura); s.cx(x,yf-.10,z+h*.42,w,.16,h*.84,folha); arc(s,x,yf-.18,z+h*.84,w/2,.12,folha); s.cx(x,yf-.19,z+h*.5,.03,.03,h,PRE)
    for l in(-1,1): s.pedra(x+l*.09,yf-.2,z+h*.45,(.045,.04,.055),ferro,0,1); [s.cx(x+l*w*.27,yf-.195,z+h*k,w*.40,.02,.055,ferro) for k in(.2,.7)]
    if luz: s.cil(x,yf-.21,z+h*.98,.09,.05,luz,.09,10,rx=math.pi/2)
def arc(s,x,y,z,r,d,m,n=14):   # meio disco em pé
    P=[(x+math.cos(math.pi*k/n)*r,z+math.sin(math.pi*k/n)*r) for k in range(n+1)]; k=n+1; s.add([(a,y,b) for a,b in P]+[(a,y+d,b) for a,b in P],[tuple(range(k))[::-1],*[(i,i+1,k+i+1,k+i) for i in range(n)]],m)
def janela_arco(s,x,yf,z,w,h,mold,vid,cruz=1):
    s.cx(x,yf-.02,z+h*.35,w+.18,.12,h*.7+.06,mold); arc(s,x,yf-.08,z+h*.7,w/2+.09,.1,mold); s.cx(x,yf-.09,z+h*.36,w,.04,h*.68,vid); arc(s,x,yf-.115,z+h*.7,w/2,.03,vid); s.cx(x,yf-.13,z+h*.45,.035,.03,h*.95,mold); cruz and s.cx(x,yf-.13,z+h*.42,w,.03,.035,mold); s.cx(x,yf-.1,z-.03,w+.3,.2,.08,mold)
def crescente(s,x,y,z,r,m,esp=.09,ab=50,inc=0):   # lua crescente em pé
    n=16; P=[(math.cos(math.radians(ab+90+k*(360-2*ab)/n)),math.sin(math.radians(ab+90+k*(360-2*ab)/n))) for k in range(n+1)]; Q=[]
    for k,(a,b) in enumerate(P): t=math.sin(math.pi*k/n); Q.append(((a*(1-.42*t)),b*(1-.42*t)+.10*t))
    for o in(-1,1): s.add([(x+a*r,y+o*esp,z+b*r) for a,b in P+Q],[(i,i+1,n+1+i+1,n+1+i)[::o] for i in range(n)],m if o<0 else tom(m,-1))
    for S in(P,Q): s.add([(x+a*r,y-esp,z+b*r) for a,b in S]+[(x+a*r,y+esp,z+b*r) for a,b in S],[(i,i+1,n+2+i,n+1+i) for i in range(n)],tom(m,-1))
def lanterna5(s,x,y,z,cord,m,luz,e=1): s.linha([(x,y,z+cord),(x,y,z)],.014*e,m,4).cil(x,y,z-.02,.10*e,.08*e,m,.02,8).cil(x,y,z-.22*e,.075*e,.2*e,luz,.09*e,8).cil(x,y,z-.27*e,.04*e,.06*e,m,.09*e,8); BR.append((x,y,z-.12,'l'))
def banner(s,x,y,z,w,h,m,o,sim=None):
    s.linha([(x-w*.62,y,z),(x+w*.62,y,z)],.03,o,5); s.add([(x-w/2,y-.02,z),(x+w/2,y-.02,z),(x+w/2,y-.05,z-h*.8),(x,y-.05,z-h),(x-w/2,y-.05,z-h*.8)],[(0,4,3,2,1)],m); s.add([(x-w/2,y-.055,z-h*.80),(x,y-.055,z-h),(x+w/2,y-.055,z-h*.80),(x+w/2,y-.055,z-h*.72),(x,y-.055,z-h*.92),(x-w/2,y-.055,z-h*.72)],[(0,5,4,1),(1,4,3,2)],o); sim and s.cil(x,y-.05,z-h*.42,w*.26,.03,o,w*.26,8 if sim=='s' else 14,rx=math.pi/2)
def raios(s,x,y,z,r,m,n=12):   # sol de parede
    s.cil(x,y,z,r*.62,.07,m,r*.62,18,rx=math.pi/2)
    for k in range(n): a=k*TAU/n; b=TAU/n*.36; L=r*(1.12 if k%2 else .92); s.add([(x+math.cos(a-b)*r*.66,y-.03,z+math.sin(a-b)*r*.66),(x+math.cos(a+b)*r*.66,y-.03,z+math.sin(a+b)*r*.66),(x+math.cos(a)*L,y-.03,z+math.sin(a)*L)],[(0,2,1)],m)
def cone_curvo(s,x,y,z,R,H,ms,k=1.8,aba=.0,larg=.26,n=9): casca(s,x,y,[(max(.01,R*(1-i/n)**k),z+H*i/n) for i in range(n+1)],ms,larg); s.cil(x,y,z+.02,R*.93,H*.25,tom(ms[0],-2),R*(1-.25)**k*.93,20); [s.cil(x,y,z+H*i/n,R*(1-i/n)**k*.95,H/n,tom(ms[0],-2),max(.01,R*(1-(i+1)/n)**k*.95),18) for i in range(n)]
# ---- LUNARES: telhado largo que voa, pontas para cima, madeira escura, prata e luz azul
def casa_lua(x,y,e,nome):
    sv,T=escolhe(nome,[LUA_R,LUA_T,LUA_V]); a=1.36*e; s=Peca(); z=.34
    s.cx(x,y,.1,a*2+.62,a*2+.5,.2,tom(PED,-1)).cx(x,y,.26,a*2+.34,a*2+.24,.18,PRAT); s.cx(x,y,z+.95,a*2,a*2,1.9,PRAT)
    yf=y-a
    for l in(-1,1):   # pilares que nascem do chão como tronco e se abrem em galho
        X=x+l*(a+.02); s.linha([(X,yf-.05,.1),(X,yf-.06,1.5),(X+l*.10,yf-.12,2.1)],.13,ROXM,8); s.linha([(X+l*.02,yf-.08,1.35),(X+l*.34,yf-.30,2.22)],.07,ROXM,6).linha([(X-l*.02,yf-.08,1.35),(X-l*.40,yf-.20,2.2)],.07,ROXM,6); s.cil(X,yf-.05,.05,.24,.22,ROXM,.15,8); s.cx(X,yf-.18,1.12,.06,.05,.5,PRATA5)
        s.linha([(X,y+a,.1),(X,y+a,2.1)],.12,ROXM,7)
    s.cx(x,yf-.05,2.12,a*2+.3,.16,.16,ROXM).cx(x,yf-.04,.46,a*2,.1,.14,ROXM); [s.pedra(x+k*a*.33,yf-.15,2.12,(.05,.04,.05),PRATA5,0,1) for k in(-2,-1,0,1,2)]
    porta_arco(s,x,yf,.82,1.62,.32,ROXM,tom(T[0],-1),PRATA5); crescente(s,x,yf-.26,2.02,.17,PRATA5,.03)
    for l in(-1,1): janela_arco(s,x+l*a*.64,yf,.92,.42,.9,ROXM,LUZC,0); BR.append((x+l*a*.64,yf-.1,1.3,'l'))
    s.cx(x,yf-.40,.17,1.3,.5,.2,PRAT).cx(x,yf-.74,.08,1.6,.4,.14,PED2)
    F=asa(x,y,2.12,a*1.62,2.0,1.45,.5,.62); [pele(s,F[i],13 if i in(0,3) else 12,7,T) for i in(1,2,0)]; espinha(s,F,ROXM,.055)
    for l in(-1,1): p=F[0](0 if l<0 else 1,0); s.linha([p,p+V3((l*.12,-.06,.22)),p+V3((l*.10,-.04,.42))],.045,PRATA5,6); lanterna5(s,p.x-l*.10,p.y+.05,p.z-.42,.36,PRATA5,LUZC,1.25)
    b=a*1.62*(1-.62)**1.45*.92; zt=2.12+2.0; s.cx(x,y,zt+.12,b*2,b*2,.5,PRAT); [janela_arco(s,x+l*b*.5,y-b,zt+.02,.16,.3,ROXM,LUZC,0) for l in(-1,1)]
    G=asa(x,y,zt+.36,b*1.95,1.75,1.75,.34,1.0); [pele(s,G[i],6,6,T) for i in(1,2,0)]; espinha(s,G,ROXM,.04); zz=zt+.36+1.75; s.cil(x,y,zz-.12,.09,.16,PRATA5,.07,8).cil(x,y,zz,.035,.3,PRATA5,.03,6); crescente(s,x,y,zz+.52,.30,PRATA5,.05)
    for l in(-1,1): s.cil(x+l*.98,yf-.52,0,.17,.3,PRAT,.22,10); M2.copa(s,x+l*.98,yf-.52,.48,.26,.24,.24,FOL[0],.12); [M2.flor5(s,x+l*.98+rs(-.16,.16),yf-.74,.5+rs(-.08,.12),.06,CRIS[k%2]) for k in range(4)]
    sv and enfeita(s,sv,x,yf-.12,x,a*2+.5,2.0,2.1); M2.hera(s,x-a*.98,yf-.14,.3,1.9,.12,20); s.fecha(nome,y-1.6*e)
# ---- SOLARES: mármore claro, torre fina com telhado de chama, ouro e sol
def casa_sol(x,y,e,nome):
    sv,T=escolhe(nome,[SOL_R,SOL_L,SOL_V]); a=1.28*e; s=Peca(); yf=y-a; h=2.35
    s.cx(x,y,.1,a*2+.7,a*2+.56,.2,PALE).cx(x,y,.28,a*2+.4,a*2+.3,.2,tom(PALE,1)); s.cx(x,y,.3+h/2,a*2,a*2,h,PALE); s.cx(x,yf-.03,.3+h-.12,a*2+.16,.14,.2,OURO).cx(x,yf-.02,.52,a*2+.06,.1,.12,OURO)
    tx,ty,r=x+a*.42,y+a*.35,a*.52   # torre atrás, à direita
    s.cil(tx,ty,1.2,r,4.0,PALE,r*.86,16).cil(tx,ty,4.05,r*.98,.14,OURO,r*.98,16).cil(tx,ty,5.1,r*.96,.18,OURO,r*1.12,16); [janela_arco(s,tx+math.sin(q)*r*.88,ty-math.cos(q)*r*.88,4.28,.24,.62,OURO,VID5,0) for q in(-.62,0,.62)]
    cone_curvo(s,tx,ty,5.24,r*1.5,2.5,T,1.9,larg=.24,n=9); s.cil(tx,ty,7.66,.07,.1,OURO,.05,8).cil(tx,ty,7.7,.035,.5,OURO,.005,6).pedra(tx,ty,7.86,(.09,.09,.09),OURO,0,1)
    s.linha([(tx,ty,7.95),(tx,ty,8.3)],.015,OURO,4).add([(tx+.02,ty,8.3),(tx+.62,ty-.03,8.16),(tx+.02,ty,8.02)],[(0,2,1)],T[1])
    for l in(-1,1):
        X=x+l*(a-.03); s.cx(X,yf-.06,1.3,.34,.24,2.2,tom(PALE,1)).cx(X,yf-.09,.42,.44,.32,.26,PALE).cx(X,yf-.09,2.42,.44,.32,.16,OURO); s.cx(X,yf-.19,1.35,.1,.03,1.5,OURO)
        janela_arco(s,x+l*a*.56,yf,.95,.36,1.0,OURO,VID5); BR.append((x+l*a*.56,yf-.1,1.4,'l'))
    porta_arco(s,x,yf,.84,1.66,.36,OURO,tom(T[0],0),OURO); s.cx(x,yf-.42,.2,1.36,.52,.2,PALE).cx(x,yf-.78,.09,1.7,.4,.16,PALE)
    F=asa(x-.0,y,.3+h,a*1.36,1.95,1.55,.30,.80); [pele(s,F[i],12,8,T) for i in(1,2,0)]; espinha(s,F,OURO,.06); zt=.3+h+1.95; b=a*1.36*(.2)**1.55; s.cx(x,y,zt,b*2+.24,b*2+.24,.1,OURO).cil(x,y,zt,.08,.5,OURO,.01,7)
    for l in(-1,1): p=F[0](0 if l<0 else 1,0); s.linha([p,p+V3((l*.10,-.05,.16)),p+V3((l*.26,-.08,.24)),p+V3((l*.24,-.08,.44))],.045,OURO,6)
    # frontão com o sol
    zf=.3+h+.10; s.add([(x-.86,yf-.30,zf),(x+.86,yf-.30,zf),(x+.62,yf-.30,zf+.62),(x,yf-.30,zf+1.12),(x-.62,yf-.30,zf+.62)],[(0,1,2,3,4)],tom(PALE,1)); s.add([(x-.86,yf-.3,zf),(x+.86,yf-.3,zf),(x+.62,yf-.3,zf+.62),(x,yf-.3,zf+1.12),(x-.62,yf-.3,zf+.62)]+[(x-.86,y,zf),(x+.86,y,zf),(x+.62,y,zf+.62),(x,y,zf+1.12),(x-.62,y,zf+.62)],[(1,6,7,2),(2,7,8,3),(3,8,9,4),(4,9,5,0)],T[0]); P=[V3((x+u,yf-.34,zf+v)) for u,v in((-.92,-.02),(-.66,.64),(0,1.18),(.66,.64),(.92,-.02))]; s.linha(P,.065,OURO,6); raios(s,x,yf-.34,zf+.46,.36,OURO,12)
    for l in(-1,1): banner(s,x+l*a*.98,yf-.24,2.2,.28,.95,T[0],OURO,'s')
    for l in(-1,1): s.cil(x+l*1.04,yf-.58,0,.18,.16,PALE,.12,10).cil(x+l*1.04,yf-.58,.16,.12,.2,OURO,.24,10); M2.copa(s,x+l*1.04,yf-.58,.54,.24,.22,.28,FOL[1],.12); [M2.flor5(s,x+l*1.04+rs(-.16,.16),yf-.8,.56+rs(-.1,.14),.06,FLO[2]) for k in range(4)]
    sv and enfeita(s,sv,x,yf-.12,x,a*2+.5,2.2,2.3); s.fecha(nome,y-1.6*e)
# ---- GOR: tora grossa, couro costurado, presas e espinhos
def presa(s,p,q,meio,r,m=None,n=7):   # presa curva de p a q, saindo por 'meio'
    p,q,c=V3(p),V3(q),V3(meio); pt=lambda t:p*(1-t)**2+c*2*t*(1-t)+q*t*t; m=m or OSSO
    for i in range(n): a,b=pt(i/n),pt((i+1)/n); d=b-a; mt=Matrix.Translation(a)@V3((0,0,1)).rotation_difference(d.normalized()).to_matrix().to_4x4(); r0,r1=r*(1-i/n)**.7,max(.006,r*(1-(i+1)/n)**.7); s.add([(math.cos(k*TAU/8)*(r0 if w==0 else r1),math.sin(k*TAU/8)*(r0 if w==0 else r1),w) for w in(0,d.length*1.04) for k in range(8)],[(k,(k+1)%8,8+(k+1)%8,8+k) for k in range(8)],m,mt)
def cranio(s,x,y,z,e,m=None):   # caveira de fera com chifres
    m=m or OSSO; s.pedra(x,y,z,(.30*e,.26*e,.25*e),m,.04,2).pedra(x,y-.22*e,z-.16*e,(.17*e,.24*e,.15*e),m,.04,2); [s.pedra(x+l*.13*e,y-.20*e,z+.0*e,(.075*e,.07*e,.07*e),PRE,0,1).pedra(x+l*.05*e,y-.43*e,z-.13*e,(.025*e,.03*e,.035*e),PRE,0,1).cil(x+l*.09*e,y-.36*e,z-.40*e,.0,.14*e,tom(m,1),.03*e,6) for l in(-1,1)]
    for l in(-1,1): presa(s,(x+l*.22*e,y,z+.08*e),(x+l*.62*e,y-.12*e,z+.62*e),(x+l*.85*e,y-.02*e,z+.12*e),.085*e,tom(m,-1))
def casa_gor(x,y,e,nome):
    sv,_t=escolhe(nome,[COURO,COURO],0); s=Peca(); r=1.72*e; h=1.35; yf=y-r
    s.cil(x,y,0,r*1.14,.14,PED,r*1.08,20)
    for k in range(26):   # paliçada
        a=k*TAU/26; 
        if abs(math.atan2(math.sin(a+math.pi/2),math.cos(a+math.pi/2)))<.30: continue
        X,Y=x+math.cos(a)*r,y+math.sin(a)*r; H=h+rs(-.04,.10); s.cil(X,Y,.05,.215,H,TORA,.20,8).cil(X,Y,.05+H,.20,.02,tom(TORA,2),.18,8)
    for z in(.42,1.12):
        for k in range(24): a0,a1=k*TAU/24,(k+1)*TAU/24; am=(a0+a1)/2; abs(math.atan2(math.sin(am+math.pi/2),math.cos(am+math.pi/2)))>.34 and s.linha([(x+math.cos(a0)*r*1.12,y+math.sin(a0)*r*1.12,z),(x+math.cos(a1)*r*1.12,y+math.sin(a1)*r*1.12,z)],.05,CORDA,6)
    R0=r*1.34; f=lambda u,v:(lambda a,q:V3((x+math.cos(a)*q,y+math.sin(a)*q,h-.05+2.35*v+.10*math.sin(a*8)*(1-v)*0)))(u*TAU+math.pi/2,R0*((1-v)**.92*.86+.14))   # couro em painéis
    n=14
    for k in range(n):
        m=(RUBR[k//2%2] if k%4==0 else COURO[(k*3)%4]); 
        with cor_unica(s):
            for j in range(5): v0,v1=j/5,(j+1)/5; u0,u1=k/n,(k+1)/n; q=lambda u,v:f(u,v); g=(q(u0,v0)+q(u1,v0))/2; s.add([q(u0,v0),q(u1,v0),q(u1,v1),q(u0,v1)],[(0,1,2,3)],tom(m,-1) if j==0 else m)
            a,b=f(k/n,0),f((k+1)/n,0); c=(a+b)/2; [s.add([a.lerp(b,i/3),a.lerp(b,(i+1)/3),a.lerp(b,(i+.5)/3)-V3((0,0,.22))],[(0,2,1)],m) for i in range(3)]
        s.linha([f(k/n,j/8)+V3((0,0,.03)) for j in range(9)],.055,TORA,6); p=f(k/n,0); d=V3((p.x-x,p.y-y,0)).normalized(); s.cil(*(p+d*.02),.0,.0,TORA,.0,4) if 0 else presa(s,p+V3((0,0,.02)),p+d*.52+V3((0,0,.42)),p+d*.46+V3((0,0,.02)),.075)
        for j in(1,2,3): 
            v=j/5; q=f((k+.5)/n,v)
            if k%3==0: s.linha([q+V3((-.12,-.03,.05)),q+V3((.12,-.03,-.05))],.014,tom(OSSO,0),3).linha([q+V3((-.12,-.03,-.05)),q+V3((.12,-.03,.05))],.014,tom(OSSO,0),3)
    zt=h+2.28; s.cil(x,y,zt-.06,r*.24,.14,FERR,r*.22,12).cil(x,y,zt+.02,r*.17,.06,PRE,r*.17,10)
    for k in range(6): a=k*TAU/6+.3; presa(s,(x+math.cos(a)*r*.21,y+math.sin(a)*r*.21,zt),(x+math.cos(a)*r*.34,y+math.sin(a)*r*.34,zt+.95),(x+math.cos(a)*r*.62,y+math.sin(a)*r*.62,zt+.45),.085)
    # entrada: pórtico de toras, presas de mamute e caveira
    Y=yf-.42; s.cx(x,yf-.02,.85,1.1,.3,1.6,PRE); [s.linha([(x+l*.66,Y,0),(x+l*.60,Y,2.02)],.15,TORA,8).cil(x+l*.66,Y,0,.24,.2,PED,.18,8) for l in(-1,1)]; s.linha([(x-1.0,Y,2.0),(x+1.0,Y,2.0)],.15,TORA,8); [s.cil(x+l*.62,Y,1.88,.19,.2,CORDA,.19,8) for l in(-1,1)]
    s.add([(x-.52,Y+.08,1.9),(x-.03,Y+.08,1.9),(x-.30,Y+.0,.95),(x-.55,Y+.02,.3)],[(0,3,2,1)],RUBR[0]).add([(x+.52,Y+.08,1.9),(x+.03,Y+.08,1.9),(x+.30,Y,.95),(x+.55,Y+.02,.3)],[(0,1,2,3)],RUBR[1])
    [presa(s,(x+l*.92,Y-.12,.02),(x+l*.30,Y-.22,2.75),(x+l*1.75,Y-.3,1.65),.17) for l in(-1,1)]; cranio(s,x,Y-.2,2.18,1.05)
    for l in(-1,1): banner(s,x+l*1.36,yf-.02,1.72,.42,1.05,RUBR[0],FERR); s.pedra(x+l*1.36,yf-.12,1.28,(.09,.03,.10),OSSO,0,1)
    for l in(-1,1): X=x+l*1.28; s.cil(X,Y-.18,0,.12,.55,FERR,.09,8).cil(X,Y-.18,.52,.1,.2,FERR,.24,10); M3_.chama(s,X,Y-.18,.70,.17,.42,5); BR.append((X,Y-.18,.95,'b'))
    s.cx(x,Y-.36,.05,1.0,.62,.05,COURO[2]); sv and enfeita(s,sv,x,Y+.12,x,r*2+.1,1.7,1.8); s.fecha('tenda',y-2.05)
# ---- DESERTO: barro em dois andares, cúpula azul, arcos de azulejo; PORTO: cal branca, telha turquesa, madeira de barco
def cupula(s,x,y,z,r,ms,base,o=None,bulbo=1.0):
    o=o or OURO; s.cil(x,y,z,r*1.02,.3,base,r*1.02,20).cil(x,y,z+.28,r*1.08,.08,o,r*1.08,20); z+=.34; n=9; P=[]
    for i in range(n+1): t=i/n; q=math.cos(t*math.pi/2)**.8*(1+.10*bulbo*math.sin(t*math.pi)); P.append((max(.01,r*q),z+r*1.12*math.sin(t*math.pi/2)**.95*(1+.16*t*bulbo)))
    casca(s,x,y,P,ms,.22); [s.cil(x,y,a[1],a[0]*.96,b[1]-a[1]+.001,tom(ms[0],-2),b[0]*.96,18) for a,b in zip(P,P[1:])]; zt=P[-1][1]; s.cil(x,y,zt-.04,.09,.12,o,.05,8).cil(x,y,zt+.05,.03,.34,o,.008,6).pedra(x,y,zt+.14,(.08,.08,.08),o,0,1)
def toldo(s,x,yf,w,z,c,c2,prof=.95,n=9):
    for k in range(n):
        a=x-w/2+k*w/n; b=a+w/n; q=c if k%2 else c2
        with cor_unica(s): s.add([(a,yf-.02,z),(b,yf-.02,z),(b,yf-prof*.55,z-.16),(a,yf-prof*.55,z-.16),(b,yf-prof,z-.42),(a,yf-prof,z-.42)],[(0,3,2,1),(3,5,4,2)],q); s.add([(a,yf-prof,z-.42),(b,yf-prof,z-.42),(b,yf-prof-.01,z-.56),((a+b)/2,yf-prof-.01,z-.64),(a,yf-prof-.01,z-.56)],[(0,4,3,2,1)],tom(q,-1))
    [s.linha([(x+l*w*.47,yf-prof+.03,0),(x+l*w*.47,yf-prof+.03,z-.42)],.045,MAE,6) for l in(-1,1)]
def casa_deserto(x,y,w,d,nome):
    sv=M2.servico(nome); i=sum(p[2]==nome for p in PORTAS); T=[AZUL,TURQ,_('ard',(206,118,58),(226,142,76),(180,96,50),(240,170,104))][(i%3) if not sv else (dict(artefato=0,pocao=1).get(sv,i%3))]; h=2.25; yf=y-d/2; s=Peca(); m=BARR; c=tom(m,1)
    s.cx(x,y,.12,w+.24,d+.24,.24,tom(m,-1)).cx(x,y,h/2,w,d,h,m); s.cx(x,y,h+.02,w-.1,d-.1,.06,c)
    for a,b,W,D in((0,-1,w+.14,.2),(0,1,w+.14,.2),(-1,0,.2,d+.14),(1,0,.2,d+.14)): s.cx(x+a*w/2,y+b*d/2,h+.12,W,D,.30,m).cx(x+a*w/2,y+b*d/2,h+.30,W+.06,D+.06,.09,c)
    n=11; [s.cx(x-w/2+(k+.5)*w/n,yf-.125,h+.1,w/n*.5,.03,.16,T[k%2],ry=.785) for k in range(n)]; [s.cil(x-w/2+.3+k*(w-.6)/6,yf+.05,h-.34,.065,.34,MAE,.06,8,rx=math.pi/2) for k in range(7)]
    l=-1 if i%2 else 1; X2=x+l*w*.22; w2=w*.5; y2=y+d*.14; d2=d*.62; h2=h+1.35; yf2=y2-d2/2   # segundo andar
    s.cx(X2,y2,(h+h2)/2,w2,d2,h2-h,c).cx(X2,y2,h2+.06,w2+.14,d2+.14,.16,m); [s.cx(X2-w2/2+(k+.5)*w2/5,yf2-.02,h2+.24,w2/5*.55,.18,.22,m) for k in range(5)]; [janela_arco(s,X2+q*w2*.27,yf2,h+.46,.26,.56,T[0],VID5,0) for q in(-1,1)]
    cupula(s,x-l*w*.25,y+d*.08,h+.05,min(w,d)*.30,T,c); cupula(s,X2,y2+.05,h2+.12,min(w2,d2)*.30,T,c,bulbo=.6)
    # porta com arco de azulejo
    s.cx(x,yf-.05,.98,1.36,.14,1.95,c); [s.cx(x+q*.58,yf-.13,.34+k*.27,.15,.03,.15,T[(k+(q>0))%2],ry=.785) for q in(-1,1) for k in range(6)]; porta_arco(s,x,yf-.10,.76,1.5,.1,T[0],MAD,OURO); s.cx(x,yf-.5,.06,1.15,.62,.12,c)
    toldo(s,x,yf-.14,1.95,2.18,LON[1] if sv!='pocao' else LON[3],LON[0],.92)
    for q in(-1,1): janela_arco(s,x+q*w*.345,yf,.95,.4,.78,T[0],VID5); BR.append((x+q*w*.345,yf-.1,1.3,'l')); X=x+q*(w/2-.12); s.cil(X,yf-.34,0,.12,.12,TIJ,.2,10).cil(X,yf-.34,.12,.2,.2,TIJ,.12,10).cil(X,yf-.34,.32,.12,.05,tom(TIJ,1),.14,10); [s.linha([(X,yf-.34,.36),(X+math.cos(k)*.16,yf-.36+math.sin(k)*.1,.62),(X+math.cos(k)*.34,yf-.38+math.sin(k)*.16,.60)],.022,FOL[k%2],4) for k in range(7)]
    s.cx(x-l*w*.02,y-d*.30,h+.08,.8,.5,.05,LON[1]).cx(x-l*w*.02,y-d*.30,h+.09,.8,.1,.06,OURO); s.cil(X2+l*.0,yf+.24,h,.0,.0,m,.0,4)
    sv and enfeita(s,sv,x,yf-.02,x,w,h-.2,h); s.fecha(nome,yf)
def casa_mar(x,y,w,d,nome):
    sv=M2.servico(nome); i=sum(p[2]==nome for p in PORTAS); T=[TURQ,_('cor5',(222,104,78),(238,128,98),(196,84,66),(248,156,124)),AZUL][i%3 if not sv else dict(artefato=2,taverna=1).get(sv,0)]; h=2.1; yf=y-d/2; s=Peca(); m=CAL
    s.cx(x,y,.13,w+.2,d+.2,.26,PED2).cx(x,y,h/2+.1,w,d,h,m); s.cx(x,yf-.03,h-.02,w+.04,.1,.16,MAD); [s.cx(x+l*(w/2-.02),yf-.04,h/2+.1,.16,.12,h,MAD) for l in(-1,1)]
    zc=telhado(s,x,y,h+.1,w,d,.70,T,.42,.34,.3); s.linha([(x-w/2-.42,y,zc+.04),(x+w/2+.42,y,zc+.04)],.08,MAD,7)
    for l in(-1,1): s.linha([(x+l*(w/2+.42),y,zc+.04),(x+l*(w/2+.72),y-.02,zc+.22),(x+l*(w/2+.80),y-.02,zc+.52)],.075,MAD,7).pedra(x+l*(w/2+.78),y-.03,zc+.58,(.1,.1,.1),OURO,0,1)   # cumeeira como proa de barco
    X=x+(w*.24 if i%2 else -w*.24); zd=h+.72; s.cx(X,yf+.28,zd,.92,.9,.62,m); s.cil(X,yf-.19,zd+.02,.27,.1,MAD,.27,16,rx=math.pi/2).cil(X,yf-.25,zd+.02,.19,.06,VID5,.19,16,rx=math.pi/2).cx(X,yf-.33,zd+.02,.03,.02,.38,MAD).cx(X,yf-.33,zd+.02,.38,.02,.03,MAD); g=lambda l:(lambda u,v:V3((X+l*(.66*(1-v)),yf-.36+u*1.25,zd+.26+.52*v)))
    [pele(s,(lambda f,l:(lambda u,v:f(1-u if l>0 else u,v)))(g(l),l),4,3,T) for l in(-1,1)]; s.add([(X-.46,yf-.18,zd+.31),(X+.46,yf-.18,zd+.31),(X,yf-.18,zd+.70)],[(0,1,2)],m); s.linha([(X-.66,yf-.36,zd+.24),(X,yf-.36,zd+.80),(X+.66,yf-.36,zd+.24)],.05,MAD,6)
    porta_arco(s,x,yf,.80,1.5,.2,MAD,T[0],LATAO); s.cx(x,yf-.42,.12,1.25,.5,.2,PED2); toldo(s,x,yf-.1,1.7,2.12,T[1],LON[0],.72,7)
    for q in(-1,1): Xj=x+q*w*.335; janela_arco(s,Xj,yf,.92,.46,.78,MAD,VID5); BR.append((Xj,yf-.1,1.25,'l')); [s.cx(Xj+k*.40,yf-.06,1.2,.18,.06,.62,T[0]) for k in(-1,1)]; s.cx(Xj,yf-.2,.74,.74,.24,.16,MAD); M2.copinha_(s,Xj,yf-.22,.84,.36); [M2.flor5(s,Xj-.3+k*.15,yf-.38,.86+rs(-.04,.07),.06,FLO[k%3]) for k in range(5)]
    q=1 if i%2 else -1; X=x+q*(w/2-.05); s.cil(X,yf-.36,0,.2,.46,MAD,.2,12); [s.cil(X,yf-.36,u,.213,.04,FER,.213,12) for u in(.08,.34)]; s.linha([(X-q*.5,yf-.10,.1),(X-q*.42,yf-.06,1.75)],.03,MAD,5).cx(X-q*.42,yf-.06,1.8,.14,.03,.36,MAD)   # remo encostado
    a=[(math.cos(k*TAU/16),math.sin(k*TAU/16)) for k in range(17)]; X=x-q*(w/2-.42); 
    sv and enfeita(s,sv,x,yf-.02,x,w,h-.2,h); s.fecha(nome,yf)
# ---- torres de vigia
def torre_hum(x,y,neve=0):
    s=Peca(); s.cil(x,y,0,1.02,.3,PED,.96,18).cil(x,y,.28,.86,2.75,PED2,.74,18).cil(x,y,2.98,.84,.14,PED,1.02,18); [s.linha([(x+math.cos(a)*.74,y+math.sin(a)*.74,2.62),(x+math.cos(a)*1.02,y+math.sin(a)*1.02,3.08)],.07,MAE,5) for a in[k*TAU/10+.2 for k in range(10)]]
    s.cil(x,y,3.1,1.04,.10,MAD,1.04,18); [s.cx(x+math.cos(a)*1.0,y+math.sin(a)*1.0,3.4,.30,.07,.56,MAD if k%2 else tom(MAD,-1),rz=a+math.pi/2) for k,a in enumerate([k*TAU/20 for k in range(20)])]; s.cil(x,y,3.66,1.04,.07,MAE,1.04,20); [s.linha([(x+math.cos(a)*.92,y+math.sin(a)*.92,3.1),(x+math.cos(a)*.92,y+math.sin(a)*.92,4.45)],.055,MAE,6) for a in[k*TAU/8+TAU/16 for k in range(8)]]; s.cil(x,y,3.12,.5,1.3,PRE,.5,10); BR.append((x,y-.7,4.0,'l')); s.cil(x,y-.72,3.86,.08,.22,VID5,.08,8)
    T=AZ if not neve else TELS['ardosia']; cone_curvo(s,x,y,4.42,1.42,1.75,T,1.25,larg=.27,n=7)
    if neve: s.cil(x,y,5.15,.86,.62,NEVE,.30,14).cil(x,y,5.75,.31,.44,NEVE,.02,12); [s.pedra(x+math.cos(a)*.80,y+math.sin(a)*.80,5.16,(.24,.2,.09),NEVE,.1,2) for a in[k*TAU/9 for k in range(9)]]
    s.linha([(x,y,6.1),(x,y,6.8)],.03,MAE,5).add([(x+.02,y-.02,6.78),(x+.66,y-.05,6.6),(x+.02,y-.02,6.4)],[(0,2,1)],T[1] if neve else VERM[0]); porta_arco(s,x,y-.82,.56,1.15,.12,PED,MAD,FER); s.cx(x,y-1.12,.07,.9,.4,.14,PED); janela_arco(s,x,y-.74,1.82,.2,.5,PED,VID5,0); M2.hera(s,x-.62,y-.62,.3,2.4,.14,26); M2.pe(s,x,y,1.02,6,.24); s.fecha('torre',y-.8)
def torre_gor(x,y):
    s=Peca(); Q=lambda a,b,z:(x+a*(1.18-.12*z/3),y+b*(1.18-.12*z/3),z)
    for a in(-.8,.8):
        for b in(-.6,.6): s.linha([Q(a,b,0),Q(a,b,3.0)],.15,TORA,8).cil(*Q(a,b,0),.24,.18,PED,.2,8).cil(*Q(a,b,1.5),.18,.12,CORDA,.18,8)
    for z0,z1 in((.3,1.5),(1.55,2.8)): s.linha([Q(-.8,-.6,z0),Q(.8,-.6,z1)],.065,TORA,6).linha([Q(.8,-.6,z0),Q(-.8,-.6,z1)],.065,TORA,6)
    [s.cil(x-1.16+k*.29,y+.95,3.0,.145,1.9,TORA,.145,8,rx=math.pi/2) for k in range(9)]
    for k in range(9): X=x-1.16+k*.29; H=.62+.10*(k%2); s.cil(X,y-.92,3.0,.13,H,TORA,.125,7).cil(X,y-.92,3.0+H,.125,.26,tom(TORA,1),.0,7)
    s.linha([(x-1.3,y-1.06,3.3),(x+1.3,y-1.06,3.3)],.05,CORDA,6); [s.linha([(x+a,y+b,3.0),(x+a*.8,y+b*.8,4.7)],.09,TORA,7) for a in(-1.0,1.0) for b in(-.7,.7)]
    f=lambda u,v:(lambda a,q:V3((x+math.cos(a)*q,y+math.sin(a)*q,4.5+1.5*v)))(u*TAU+math.pi/2,1.62*((1-v)**.95*.9+.1)); n=10
    for k in range(n):
        m=RUBR[0] if k%3==0 else COURO[k%4]; a,b=f(k/n,0),f((k+1)/n,0); s.add([a,b,f((k+1)/n,1),f(k/n,1)],[(0,1,2,3)],m); [s.add([a.lerp(b,i/3),a.lerp(b,(i+1)/3),a.lerp(b,(i+.5)/3)-V3((0,0,.2))],[(0,2,1)],tom(m,-1)) for i in range(3)]; s.linha([f(k/n,0),f(k/n,1)],.05,TORA,6); d=V3((a.x-x,a.y-y,0)).normalized(); presa(s,a,a+d*.42+V3((0,0,.36)),a+d*.40,.065)
    [presa(s,(x+math.cos(a)*.1,y+math.sin(a)*.1,5.9),(x+math.cos(a)*.32,y+math.sin(a)*.32,6.7),(x+math.cos(a)*.55,y+math.sin(a)*.55,6.25),.07) for a in(.4,2.5,4.7)]; cranio(s,x,y-1.12,3.55,.9); banner(s,x,y-1.02,2.92,.72,1.35,RUBR[0],FERR); s.pedra(x,y-1.1,2.35,(.14,.03,.16),OSSO,0,1)
    [s.linha([(x+1.02+l*.17,y-1.1,0),(x+1.02+l*.17,y-.98,3.0)],.045,TORA,5) for l in(-1,1)]; [s.linha([(x+.84,y-1.1+q*.012,.3+q*.3),(x+1.2,y-1.1+q*.012,.3+q*.3)],.03,TORA,5) for q in range(9)]; M2.pe(s,x,y-.5,.9,4,.24); s.fecha('torre',y-.8)
def torre_elfa(x,y,lua=1):
    s=Peca(); P,O,L,T=(PRAT,PRATA5,LUZC,LUA_R) if lua else (PALE,OURO,VID5,SOL_R); s.cil(x,y,0,.98,.2,PED2 if not lua else PED,.94,16).cil(x,y,.2,.80,.24,P,.72,16); casca_=[(.70,.4),(.52,1.4),(.46,2.6),(.52,3.5),(.70,4.0)]; [s.cil(x,y,b[1],b[0],c[1]-b[1],P,c[0],16) for b,c in zip(casca_,casca_[1:])]
    for k in range(3):   # faixas em espiral
        pt=lambda t:(lambda z,a:(lambda r:(x+math.cos(a)*r,y+math.sin(a)*r,z))(float(np.interp(z,[q[1] for q in casca_],[q[0] for q in casca_]))+.03))(.42+3.5*t,k*TAU/3+t*5.2); s.linha([pt(i/22) for i in range(23)],.055,ROXM if lua else O,6)
    s.cil(x,y,3.98,1.0,.12,P,1.08,18).cil(x,y,4.08,1.1,.05,O,1.1,18); [s.linha([(x+math.cos(a)*1.0,y+math.sin(a)*1.0,4.1),(x+math.cos(a)*1.02,y+math.sin(a)*1.02,4.42)],.03,O,5) for a in[k*TAU/14 for k in range(14)]]; s.linha([(x+math.cos(k*TAU/20)*1.02,y+math.sin(k*TAU/20)*1.02,4.44) for k in range(21)],.035,O,5)
    [s.linha([(x+math.cos(a)*.62,y+math.sin(a)*.62,4.1),(x+math.cos(a)*.66,y+math.sin(a)*.66,5.1)],.05,ROXM if lua else P,6) for a in[k*TAU/6+TAU/12 for k in range(6)]]; s.pedra(x,y,4.62,(.26,.26,.42),L,0,1).cil(x,y,4.1,.2,.16,O,.14,10); BR.append((x,y-.2,4.7,'l'))
    cone_curvo(s,x,y,5.05,1.22,2.0,T,1.75,larg=.23,n=8); [s.linha([(x+math.cos(a)*1.18,y+math.sin(a)*1.18,5.08),(x+math.cos(a)*1.42,y+math.sin(a)*1.42,5.20),(x+math.cos(a)*1.46,y+math.sin(a)*1.46,5.42)],.04,O,5) for a in[math.pi+k*math.pi/4 for k in range(5)]]; zt=7.02; s.cil(x,y,zt-.06,.07,.12,O,.05,8).cil(x,y,zt,.03,.3,O,.02,6); crescente(s,x,y,zt+.42,.22,O,.04) if lua else raios(s,x,y,zt+.40,.26,O,10)
    porta_arco(s,x,y-.66,.5,1.1,.22,ROXM if lua else O,tom(T[0],-1),O); s.cx(x,y-.98,.1,.86,.4,.2,P); janela_arco(s,x,y-.47,2.2,.18,.5,ROXM if lua else O,L,0); M2.pe(s,x,y,.98,5,.22); s.fecha('torre',y-.8)
def torre_des(x,y):
    s=Peca(); m=BARR; s.cx(x,y,.2,1.9,1.7,.4,tom(m,-1)).cx(x,y,1.35,1.6,1.4,2.3,m).cx(x,y,2.52,1.78,1.58,.14,tom(m,1)); s.cil(x,y,2.58,.66,1.6,m,.56,16).cil(x,y,3.5,.66,.12,AZUL[0],.66,16).cil(x,y,4.12,.6,.16,tom(m,1),.92,18).cil(x,y,4.28,.92,.08,m,.92,18); [s.cx(x+math.cos(a)*.88,y+math.sin(a)*.88,4.46,.2,.1,.26,m,rz=a+math.pi/2) for a in[k*TAU/12 for k in range(12)]]
    [s.cil(x+math.cos(a)*.5,y+math.sin(a)*.5,4.34,.07,.72,CAL,.06,8) for a in[k*TAU/6+TAU/12 for k in range(6)]]; s.cil(x,y,4.4,.2,.4,VID5,.2,8); BR.append((x,y-.2,4.6,'l')); cupula(s,x,y,5.0,.60,AZUL,tom(m,1)); [s.cx(x-.66+k*.22,y-.74,2.3,.15,.03,.15,AZUL[k%2],ry=.785) for k in range(7)]
    porta_arco(s,x,y-.70,.6,1.25,.14,AZUL[0],MAD,OURO); [janela_arco(s,x+l*.56,y-.70,1.3,.2,.5,AZUL[0],VID5,0) for l in(-1,1)]; janela_arco(s,x,y-.60,2.85,.2,.44,AZUL[0],VID5,0); s.cx(x,y-1.0,.07,1.0,.5,.14,tom(m,1)); s.fecha('torre',y-.8)
GORM={'rakkgor','garganta','planicie','savana','desfiladeiro','passo_brasas','outono','caldeira','cinzas','salteadores','ossos'}; LUAM={'lunaria','clareira_lua','vagalumes','vigia_lunar','mata','abismo','cristal','partidas'}; SOLM={'folhaurea','bosque_dourado','valsanthar','orla_esmeralda','ruinas'}; DESM={'sahrim','oasis','vidro','amanhecer','selva'}; NEVM={'geleira','picos','cume','geada','serpes','tundra','ultima_chama','skarn','costa_ossos','aurora','vidrofrio','lagofundo','velmor','joelhos','tronob'}
NM=os.environ.get('ANEL_N') or MAPA
@novo(M4.torre_vigia)
def torre_vigia(x,y,m1=None,m2=None): torre_gor(x,y) if NM in GORM else torre_elfa(x,y,1) if NM in LUAM else torre_elfa(x,y,0) if NM in SOLM else torre_des(x,y) if NM in DESM else torre_hum(x,y,NM in NEVM)
@novo(kit.casa_elfa)
def casa_elfa(x,y,e,paredes,tel,nome='casa'): (casa_lua if NM=='lunaria' else casa_sol)(x,y,e,nome)
@novo(kit.casa_barro)
def casa_barro(x,y,w,d,h,m,nome='casa'): (casa_deserto if NM=='sahrim' else casa_mar)(x,y,w,d,nome)
_tenda0=kit.tenda
@novo(kit.tenda)
def tenda(x,y,e,c,c2): _tenda0.des(x,y,e,c,c2)
M4.torre_vigia=torre_vigia
def casa_orc(x,y,nm):
    global _nm; _nm=nm; _orc(x,y,1.2,LON[1],LON[0])
@novo(kit.tenda)
def _orc(x,y,e,c,c2): casa_gor(x,y+.25,1.1,_nm)
