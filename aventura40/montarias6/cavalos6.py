"""Todas as montarias de CAVALO alem do castanho. Escolha por VAR6=<chave> (alazao, negro, branco, real_*, gor_*, corcel_ouro, morto_*).
Mesma anatomia, esqueleto e movimento do cavalo6; aqui ficam cor, arreio, armadura, pano e o corpo do morto-vivo."""
import cavalo6 as C
from cavalo6 import *
OURO=(236,184,72); PRATA=(188,194,216); COURO=(118,72,50); OSSO=(236,224,190); AZ=(44,74,190); VM=(196,56,40)
TAB=dict(
 alazao=dict(pelo=(178,76,46),claro=(214,116,78),crina=(104,56,44),pata=(112,46,36),meia=(238,226,208),casco=(112,104,116),manta=(124,78,52),barra=(226,176,96),sela=(92,56,42),metal=OURO),
 negro=dict(pelo=(74,66,84),claro=(104,96,122),crina=(50,46,68),pata=(52,47,62),meia=(214,216,232),casco=(120,120,142),manta=(54,72,128),barra=PRATA,metal=PRATA,gema=(120,180,240),sela=(84,70,92)),
 branco=dict(pelo=(236,232,240),claro=(252,250,252),crina=(204,216,240),pata=(212,208,222),meia=(250,250,255),casco=(122,122,146),manta=(196,38,58),barra=OURO,gema=(236,44,72),sela=(150,40,50),metal=OURO,focinho=(150,130,142)),
 real_branco=dict(pelo=(240,232,222),claro=(252,246,238),crina=(238,204,132),pata=(222,208,192),casco=(66,60,72),manta=AZ,aco=(196,202,218),couro=(110,66,48),focinho=(140,120,122)),
 real_negro=dict(pelo=(80,74,84),claro=(112,104,114),crina=(62,56,68),pata=(62,56,66),casco=(50,46,56),manta=AZ,aco=(196,202,218),couro=(110,66,48),meia=(150,142,154)),
 real_ruivo=dict(pelo=(190,102,66),claro=(222,140,98),crina=(150,74,48),pata=(150,76,50),casco=(66,60,72),manta=AZ,aco=(196,202,218),couro=(98,56,44),meia=(240,222,200)),
 real_dourado=dict(pelo=(232,178,98),claro=(250,216,158),crina=(250,230,186),pata=(206,148,80),casco=(66,60,72),manta=AZ,aco=(196,202,218),couro=(110,66,48),meia=(250,240,222)),
 gor_negro=dict(pelo=(74,72,86),claro=(104,102,118),crina=(54,52,66),pata=(56,54,68),casco=(124,124,138),manta=VM,aco=(150,150,164),couro=(124,80,58)),
 gor_claro=dict(pelo=(232,216,188),claro=(250,240,218),crina=(226,176,102),pata=(206,186,154),casco=(124,124,138),manta=VM,aco=(150,150,164),couro=(124,80,58),focinho=(120,98,96)),
 gor_rubro=dict(pelo=(172,72,48),claro=(208,106,74),crina=(98,42,38),pata=(120,48,38),casco=(124,124,138),manta=(214,58,42),aco=(150,150,164),couro=(112,76,60)),
 gor_dourado=dict(pelo=(228,164,68),claro=(250,206,120),crina=(246,226,184),pata=(188,122,50),casco=(124,124,138),manta=VM,aco=(150,150,164),couro=(124,80,58)),
 corcel_ouro=dict(pelo=(72,66,78),claro=(98,92,104),crina=(50,46,60),pata=(56,50,62),casco=(226,164,50),manta=(190,32,50),barra=(246,196,84),aco=(244,190,72),metal=(206,138,48),couro=(98,62,54),brilho=(255,150,40),meia=(150,28,44)),
 morto_roxo=dict(pelo=(72,60,88),claro=(98,84,112),crina=(38,122,142),casco=(150,136,134),manta=(134,74,176),aco=(160,154,184),couro=(96,64,58),brilho=(70,220,250),chifre=(124,116,122)),
 morto_verde=dict(pelo=(64,66,66),claro=(90,94,88),crina=(48,126,70),casco=(150,136,134),manta=(116,138,62),aco=(116,122,118),couro=(96,64,58),brilho=(150,246,50),chifre=(124,116,122)),
 morto_azul=dict(pelo=(58,62,88),claro=(86,92,120),crina=(168,196,232),casco=(150,136,134),manta=(48,98,196),aco=(166,176,212),couro=(96,64,58),brilho=(60,206,250),chifre=(124,116,122)),
 morto_rubro=dict(pelo=(66,52,60),claro=(94,74,82),crina=(164,36,52),casco=(150,136,134),manta=(170,32,52),aco=(236,180,72),couro=(96,64,58),brilho=(255,60,60),chifre=(124,116,122)))
ESTILO=lambda k:k if k in('alazao','negro','branco') else 'ouro' if k=='corcel_ouro' else k.split('_')[0]
TODAS=list(TAB)
def cores(k):
    e=lambda c,q:tuple(int(v*q) for v in c); t=TAB[k]; c=dict(pata=OSSO,focinho=(58,48,58),narina=(30,24,30),olho=(34,22,26),brilho_olho=(255,250,240),orelha=(92,64,66),metal=OURO,osso=OSSO,meia=t['claro'],couro=(88,54,42)); c.update(t); c.setdefault('barra',c['metal']); c.setdefault('sela',c['couro']); c['sela2']=e(c['sela'],.72); c['pelo2']=e(c['pelo'],.76); c['crina2']=e(c['crina'],.76 if sum(c['crina'])>300 else 1.34); c['osso2']=e(c['osso'],.74); c['vao']=(34,26,40); return c
VAR=os.environ.get('VAR6','alazao'); EST=ESTILO(VAR); CORES=cores(VAR)
# ---------------------------------------------------------------- pecas de armadura
ESCUDO=((-.72,.86),(0,1),(.72,.86),(.92,.18),(.55,-.55),(0,-1.1),(-.55,-.55),(-.92,.18)); HEXA=((-.8,.6),(0,1),(.8,.6),(.8,-.55),(0,-1),(-.8,-.55)); LOSANGO=((0,1),(.7,0),(0,-1),(-.7,0)); LAMINA=((-.95,.75),(0,1),(.95,.75),(.8,-.3),(0,-1),(-.8,-.3))
def forma_(f,w,h,e,b=.76):
    """placa de borda chanfrada em coordenadas (lado, cima, fora): moldura, miolo erguido e vinco no centro"""
    n=len(f); f=np.array(f)*A(w,h); V=[(x,y,-e*.5) for x,y in f]+[(x,y,e*.55) for x,y in f]+[(x*b,y*b,e) for x,y in f]+[(x*b*.93,y*b*.93,e*.72) for x,y in f]+[(0,h*.05,e*1.7)]; F=[(r*n+k,r*n+(k+1)%n,(r+1)*n+(k+1)%n,(r+1)*n+k) for r in range(3) for k in range(n)]+[(3*n+k,3*n+(k+1)%n,4*n) for k in range(n)]; return np.array(V,float),F,n
def placa(p,o,n,up,w,h,m,mb,f=ESCUDO,e=.02,W=None,b=.76,tom=1.):
    o,n,up=[np.asarray(v,float) for v in(o,n,up)]; n=n/np.linalg.norm(n); up=up-n*(up@n); up/=np.linalg.norm(up); s=np.cross(up,n); V,F,k=forma_(f,w,h,e,b); V=o+V[:,:1]*s+V[:,1:2]*up+V[:,2:]*n
    if W is None: W={a:float(b_[0]) for a,b_ in p.c.pesos(o[None]).items()}
    p.poe(V,F,[mb]*(3*k)+[m]*k,W,[tom*.86]*k+[tom]*k+[tom*.9]*k+[tom*(1.04 if i%2 else .97) for i in range(k)]); return s,up,n
def espinho(p,a,b,r,cl='osso',W=None,n=5,curva=None,ponta=.12,aneis=0):
    """chifre, presa ou espinho: cone facetado, curvo se der o ponto do meio"""
    a,b=np.asarray(a,float),np.asarray(b,float); m=(a+b)/2 if curva is None else np.asarray(curva,float); k=3 if curva is None else 7; T=np.linspace(0,1,k); P=np.array([a*(1-t)**2+2*m*t*(1-t)+b*t*t for t in T]); r_=r*(1-T*(1-ponta))
    if aneis: r_=r_*np.where(np.arange(k)%2,1.12,.92)
    V,F=tubo(P,r_,n); W=W or {q:float(v[0]) for q,v in p.c.pesos(a[None]).items()}; p.poe(V,F,cl,W,[1.03 if i%2 else .92 for i in range(len(F))])
def gema(p,o,n,r,cl='gema',mb='metal',W=None):
    o,n=np.asarray(o,float),np.asarray(n,float); n=n/np.linalg.norm(n); u=np.cross(n,(0,0,1) if abs(n[2])<.9 else (0,1,0)); u/=np.linalg.norm(u); v=np.cross(n,u); an=lambda q,h,k=6:[o+n*h+(u*S(a)+v*Co(a))*q for a in(TAU*(i+.5)/k for i in range(k))]; W=W or {q:float(z[0]) for q,z in p.c.pesos(o[None]).items()}
    V,F=grade([an(r*1.4,-.004),an(r*1.4,.006),an(r*1.02,.011),an(r*.62,.011+r*.55)],1); F.append(tuple(range(18,24))); p.poe(V,F,[mb]*12+[cl]*7,W)
def borla(p,o,k=1.,W=None,cl='metal'):
    o=np.asarray(o,float); W=W or {q:float(v[0]) for q,v in p.c.pesos(o[None]).items()}; V,F=tubo([o,o-A(0,0,.012)*k,o-A(0,0,.022)*k,o-A(0,0,.062)*k],[.008*k,.014*k,.009*k,.019*k],6); p.poe(V,F,cl,W)
def lado(p,y,z,s,off): return p.c.raio((0,y,z),(s,0,0),off)[0]
def capa(p,s,ys,am,off=.016,C_=('manta','barra'),orla=(1,1),ang0=0,nz=6,z0=.60):
    """pano justo ao corpo, do dorso ate o angulo am(y); devolve a beirada de baixo para pendurar o pano solto"""
    c=p.c; P=[]
    for y in ys: a1=am(y) if callable(am) else am; P.append([c.raio((0,y,z0),(s*S(rad(a)),0,Co(rad(a))),off)[0] for a in np.linspace(ang0,a1,nz)])
    V,F=grade(P); m=len(ys); cl=[C_[1] if (i==0 and orla[0]) or (i==m-2 and orla[1]) else C_[0] for i in range(m-1) for j in range(nz-1)]; ab=p.poe(V,F,cl,None,[1.+.03*((i+j)%2) for i in range(m-1) for j in range(nz-1)])
    if EST!='branco': p.capas=getattr(p,'capas',[])+[(*ab,s)]
    return np.array([q[-1] for q in P])
NK=lambda u:(lambda L,i:(L.S[int(i)],L.N[int(i)],L.D[int(i)]))(C.VOL_[2],round(u*(len(C.VOL_[2].S)-1)))
def pescoceira(p,n,m,mb,am=78,off=.022,sobe=.016,u0=.10,u1=.84,esp=0,crista=1):
    """laminas sobrepostas da nuca a cernelha, cada uma monta na de baixo"""
    c=p.c
    for i in range(n):
        ua=u1-(u1-u0)*i/n; ub=ua-(u1-u0)/n*1.35; R=[]
        for h,(u,o_) in enumerate(((ua,off),(ua-.02,off+.004),((ua+ub)/2,off+sobe*.75),(ub+.025,off+sobe),(ub,off+sobe),(ub+.01,off-.002))):
            q,N,D=NK(np.clip(u,0,1)); o=A(0,q[0],q[1]); r=[]
            for a in np.linspace(-am,am,9): r.append(c.raio(o,A(S(rad(a)),0,0)+A(0,*N)*Co(rad(a)),o_)[0]+(A(0,*N)*(.010*max(0,1-abs(a)/25)) if crista else 0))
            R.append(r)
        V,F=grade(R); W=c.pesos(V); w={k:np.repeat(v.reshape(6,9).mean(0)[None],6,0).ravel()*.7+v*.3 for k,v in W.items()}; p.poe(V,F,[mb if g in(3,4) or j in(0,7) else m for g in range(5) for j in range(8)],w,[(1.05 if j%2 else .95) for g in range(5) for j in range(8)])
        if esp: q,N,D=NK(np.clip(ub+.03,0,1)); o=c.raio((0,q[0],q[1]),A(0,*N),off+sobe)[0]; L_=esp*(1.15-.55*i/n); espinho(p,o-A(0,*N)*.01,o+A(0,*N)*L_-A(0,*D)*L_*.45,.019,'aco' if m=='aco' else 'osso',n=4)
HD=A(0,-.66,-.75)/np.linalg.norm(A(0,-.66,-.75)); UP=A(0,-.75,.66)/np.linalg.norm(A(0,-.75,.66)); LIN=lambda t:A(0,-.590,1.022)+HD*t
def testeira(p,m,mb,off=.011,t1=.235):
    """chanfro: chapa no rosto com vinco no meio, deixa os olhos livres"""
    c=p.c; R=[]; K={'cabeca':1.}
    for t,a1,e in((-.045,46,-.004),(-.040,46,0),(.0,50,.0),(.055,46,.004),(.11,58,.004),(.165,60,.002),(t1-.02,46,.001),(t1,30,-.002)):
        R.append([c.raio(LIN(t),A(S(rad(a)),0,0)+UP*Co(rad(a)),off+e)[0]+UP*(.010 if a==0 else 0) for a in np.linspace(-a1,a1,7)])
    V,F=grade(R); p.poe(V,F,[mb if i in(0,6) or j in(0,5) else m for i in range(7) for j in range(6)],K,[1.05 if j in(2,4) else .95 for i in range(7) for j in range(6)])
def caneleira(p,z0,z1,cl,cb,tr=(0,1),fr=(0,1),laminas=2):
    for s in(-1,1):
        L='E' if s>0 else 'D'
        for on,J,X,os_ in((fr,FR,XF,'canela'),(tr,TR,XT,'metat')):
            for i in range(laminas):
                a=z0+(z1-z0)*i/laminas; b=z0+(z1-z0)*(i+1.12)/laminas; R=[]
                for z,q in((a,.94),(a,1.10),(a+.007,1.12),(b-.004,1.),(b,.9)):
                    u=(z-J['bol'][1])/(J['joe' if J is FR else 'jar'][1]-J['bol'][1]); y=J['bol'][0]+(J['joe' if J is FR else 'jar'][0]-J['bol'][0])*u; R.append([(s*X+S(g)*.0365*q,y-.002+Co(g)*.050*q,z) for g in(TAU*(k+.5)/8 for k in range(8))])
                V,F=grade(R,1); p.poe(V,F,[cb if r in(0,1) else cl for r in range(4) for k in range(8)],{os_+L:1.})
def rolo(p,y,z,cl,r=.034,L_=.13): V,F=tubo([(-L_,y,z),(-L_*.5,y,z+.004),(L_*.5,y,z+.004),(L_,y,z)],[r*.94,r,r,r*.94],8); p.poe(V,F,cl,{'peito':.4,'lombo':.6}); [p.poe(*tubo([(x-.009,y,z+.003),(x+.009,y,z+.003)],r*1.12,8),'couro',{'peito':.4,'lombo':.6}) for x in(-.07,.07)]
def panelo(p,s,ys,ang,comp,seg=4,off=.018,cor=('manta','barra'),bicos=.03,fase=0.,orla=.045,z0=.60,vento=1.,tom=1.):
    P=[p.c.raio((0,y,z0),(s*S(rad(ang)),0,Co(rad(ang))),off)[0] for y in ys]; n=len(ys); return pano(p,s,P,cor,comp,seg,fase,vento,orla,[bicos if j%2 else 0 for j in range(n)] if np.isscalar(bicos) else bicos,None,tom)
def sol8(r0,r1,k=8): V=[(0,0,.012)]+[((r1 if i%2==0 else r0)*S(TAU*i/(2*k)),-(r1 if i%2==0 else r0)*Co(TAU*i/(2*k)),.004) for i in range(2*k)]; return V,[(0,1+i,1+(i+1)%(2*k)) for i in range(2*k)]
def brasao(p,d,u,v,r):
    """brasao proprio: escudo com sol de oito pontas e martelo no meio"""
    V,F,k=forma_(ESCUDO,r,r*1.18,.010,.80); V[:,1]*=-1; prega(p,d,u,v,V,F,['metal']*(3*k)+['manta']*k); V,F=sol8(r*.30,r*.62); V=np.array(V)+A(0,0,.012); prega(p,d,u,v,V,F,'metal')
    for c_,X,Y in(((0,-.12*r,.030),(.24*r,0,0),(0,.12*r,0)),((0,.16*r,.028),(.055*r,0,0),(0,.30*r,0))): V,F=caixa6(c_,X,Y,(0,0,.006)); prega(p,d,u,v,V,F,'aco')
# ---------------------------------------------------------------- vestes por estilo
YC=(-.205,-.185,-.10,.0,.10,.20,.29,.36,.395,.412)
def v_alazao(p):
    cabeca(p); cascos(p); manta(p,-.215,.215,104,10); sela(p); peitoral(p); cabecada(p); mechas(p)
    for s in(-1,1):   # couro trabalhado: tachas na barra e estrela de sela na anca; alforje pequeno
        for y in np.linspace(-.17,.17,6): o=p.c.raio((0,y,.60),(s*S(rad(88)),0,Co(rad(88))),.016)[0]; gema(p,o,(s,0,.1),.0085,'metal','metal')
        o=p.c.raio((0,.225,.60),(s*.86,0,.50),.012)[0]; W={'lombo':.75,'garupa':.25}
        for dz,hz,x,cl in((0,.055,.030,'sela'),(.026,.036,.035,'sela2')): V,F=caixa6(o+A(s*.012,.0,-.055+dz),(x,0,0),(0,.058+.004*(cl=='sela2'),0),(0,0,hz)); V=np.array(V); V[:,1]+=np.where(V[:,2]<o[2]-.055,-np.sign(V[:,1]-o[1])*.012,0); p.poe(V,F,cl,W)
        V,F=caixa6(o+A(s*.048,0,-.052),(.004,0,0),(0,.010,0),(0,0,.013)); p.poe(V,F,'metal',W)
    rolo(p,.195,.795,'manta')
def v_negro(p):
    cabeca(p); cascos(p); manta(p,-.215,.235,108,14); sela(p); peitoral(p,0); cabecada(p); mechas(p)
    for s in(-1,1):
        for y in np.linspace(-.17,.185,5): o=p.c.raio((0,y,.60),(s*S(rad(78)),0,Co(rad(78))),.015)[0]; placa(p,o,(s,0,.2),(0,0,1),.016,.022,'metal','metal',LOSANGO,.006)
    q=p.c.raio((0,-.25,.548),(0,-1,0),.0)[0]; placa(p,q+A(0,-.010,0),(0,-1,.1),(0,0,1),.046,.060,'manta','metal',ESCUDO,.012); gema(p,q+A(0,-.028,.004),(0,-1,.1),.020)
    t=p.c.raio(LIN(.010),UP,.006)[0]; placa(p,t,UP,-HD,.024,.040,'metal','metal',LOSANGO,.008,{'cabeca':1.}); gema(p,t+UP*.010,UP,.010,W={'cabeca':1.})
def v_branco(p):
    cabeca(p); cascos(p); manta(p,-.215,.215,100,4); cabecada(p); mechas(p); sela(p)
    # peitoral de placas douradas com rubis
    for s in(-1,1):
        for u,w in((.0,.050),(.42,.046),(.80,.042)): a=rad(6+80*u); q=p.c.raio((0,-.24,.552+.075*u),(s*S(a),-Co(a),0),.010,mx=.4)[0]; n=A(s*S(a),-Co(a),.1); placa(p,q,n,(0,0,1),w,.052,'barra','metal',ESCUDO,.013); gema(p,q+n*.018,n,.013); borla(p,q+n*.012-A(0,0,.056),.9)
        a=rad(50)
    P=[]; 
    for s in(-1,1):
        g=p.c.raio([(0,-.235-.02*u,.660-.085*sm(u)) for u in np.linspace(0,1,8)],[(s*S(rad(90*(1-u))),-Co(rad(90*(1-u))),0) if u<1 else (0,-1,0) for u in np.linspace(0,1,8)],0,mx=.4); g[-1][1]=min(g[-1][1],g[-2][1]-.006); V,F=fita(g,p.c.normal(g),[(0,0,1)]*8,.034,.007); p.poe(V,F,'manta',None)
        ys=np.linspace(.20,.40,6); e=capa(p,s,(.19,*ys),62,.013,nz=5); d=panelo(p,s,ys,62,[.13,.14,.15,.15,.14,.12],3,.013,bicos=.022,orla=.035)
        for u in(.1,.3,.5,.7,.9): V,F=tubo([(0,0,0),(0,.014,0),(0,.05,0)],[.006,.012,.017],5); prega(p,d,u,1.,V-A(0,0,0),F,'metal')
        for y in(-.16,-.05,.08): borla(p,p.c.raio((0,y,.60),(s*S(rad(101)),0,Co(rad(101))),.016)[0],1.1)
    t=p.c.raio(LIN(.012),UP,.006)[0]; placa(p,t,UP,-HD,.028,.048,'barra','metal',ESCUDO,.009,{'cabeca':1.}); gema(p,t+UP*.012,UP,.013,W={'cabeca':1.})
def cabeca_so(p): return cabeca(p)
def v_real(p):
    cabeca(p); cascos(p); mechas(p,0,1,2,.026)
    for s in(-1,1):
        e=capa(p,s,YC,lambda y:80,.013); ys=(.195,.24,.285,.33,.375,.41); d=panelo(p,s,ys,80,[.17,.18,.185,.18,.17,.15],4,.013,bicos=.034,orla=.040,fase=.3); brasao(p,d,.5,.47,.078)
        for u in(.1,.5,.9): V,F=tubo([(0,0,.0),(0,.016,.0),(0,.055,0)],[.006,.013,.018],5); prega(p,d,u,1.,V,F,'metal')
        d2=panelo(p,s,(-.20,-.155,-.11),80,[.19,.20,.19],4,.013,bicos=.04,orla=.045,fase=1.2,vento=.8); d3=panelo(p,s,(.055,.10,.145),80,[.21,.22,.21],4,.013,bicos=.04,orla=.045,fase=2.,vento=.8)
        for dd in(d2,d3): V,F=sol8(.010,.024); prega(p,dd,.5,.62,np.array(V),F,'metal')
    sela(p,.004); cabecada(p); testeira(p,'aco','metal'); pescoceira(p,6,'aco','metal')
    # penacho baixo da testeira e colar de escudos no peito
    t=p.c.raio(LIN(.012),UP,.016)[0]; V,F=sol8(.013,.027); V=np.array(V); sx=A(1,0,0); p.poe([t+sx*a+HD*b+UP*c for a,b,c in V],F,'metal',{'cabeca':1.})
    fi=np.linspace(-86,86,7); q0=[]
    for i,a in enumerate(fi): a=rad(a); q=p.c.raio((0,-.25,.575+.085*(abs(a)/1.5)**1.5),(S(a),-Co(a),0),.010,mx=.4)[0]; q[1]=min(q[1],-.36) if abs(a)<.2 else q[1]; n=A(S(a),-Co(a),.12); placa(p,q,n,(0,0,1),.045,.058,'manta','metal',HEXA,.014); borla(p,q+n*.010-A(0,0,.058),1.1); q0.append(q)
    g=np.array(q0)+A(0,0,.030); 
    # crina trançada: gomos cruzados do lado cheio
    for s in(-1,1):
        G_=[]
        for k in range(12): q,N,D=NK(.80-.66*k/11); o=p.c.raio((0,q[0],q[1]),A(s*S(rad(96)),0,0)+A(0,*N)*Co(rad(96)),.012)[0]; G_.append(o)
        G_=np.array(G_)
        for k in range(12):
            d=G_[min(k+1,11)]-G_[max(k-1,0)]; d/=np.linalg.norm(d); n=p.c.normal(G_[k][None])[0]; l=np.cross(n,d)
            for sg in(-1,1): ax=d*.85+l*sg*.60; ax/=np.linalg.norm(ax); bx=np.cross(n,ax); V,F=caixa6(G_[k]+l*sg*.012+n*.004*((k+(sg>0))%2),ax*.030,bx*.0145,n*.013); V=np.array(V); m=V.mean(0); V=m+(V-m)*(1-.35*(((V-m)@n)>0))[:,None]; p.poe(V,F,'crina' if sg>0 else 'crina2',None)
    # garupeira de aço
    for i,(y,w) in enumerate(((.235,.115),(.300,.105),(.360,.085))): q=p.c.raio((0,y,.62),(0,0,1),.018+.004*(2-i))[0]; placa(p,q,(0,.18+.25*i,1),(0,-1,0),w,.056,'aco','metal',HEXA,.014)
def v_gor(p):
    cabeca(p); cascos(p); mechas(p,0,0,1,.050)
    for s in(-1,1):   # manta de couro cru com beirada de retalhos
        capa(p,s,(-.17,-.15,-.08,.0,.10,.19,.205),lambda y:96 if y>-.1 else 88,.018,('couro','sela2')); d=panelo(p,s,np.linspace(-.17,.205,8),96,[.05,.085,.06,.10,.055,.09,.065,.05],2,.014,('couro','sela2'),orla=.02,vento=.5,bicos=[.0,.03,.0,.035,0,.03,0,.02])
        o=lado(p,.325,.62,s,.020); n=A(s,.12,.12); placa(p,o,n,(0,0,1),.088,.130,'manta','aco',ESCUDO,.026); espinho(p,o+n*.03,o+n*.030+A(s*.105,.01,.035),.022)
        for dy,dz in((-.050,.080),(.050,.080),(0,-.108)): gema(p,o+A(s*.014,dy,dz),n,.0075,'aco','aco',W={k:float(v[0]) for k,v in p.c.pesos(o[None]).items()})
        o=lado(p,-.285,.600,s,.020); n=A(s,-.25,.10); placa(p,o,n,(0,0,1),.074,.112,'manta','aco',ESCUDO,.024)
        for dy,dz in((-.040,.070),(.040,.070)): espinho(p,o+A(s*.012,dy,dz),o+A(s*.050,dy*1.3,dz+.022),.011,n=4)
        # espinhos de osso na garupa, dois de cada lado, amarrados
        for y,x,l in((.225,.060,.235),(.300,.075,.190)): b=p.c.raio((x*s*.0,y,.62),(s*.38,0,1),.004)[0]; espinho(p,b-A(0,0,.012),b+A(s*.075,l*.86,l*.66),.024,curva=b+A(s*.045,l*.30,l*.58),aneis=0); V,F=tubo([b+A(0,-.004,.0),b+A(s*.006,.010,.022)],.029,6); p.poe(V,F,'couro',{k:float(v[0]) for k,v in p.c.pesos(b[None]).items()})
        # presas de ferro ao lado da boca e chifres nas temporas
        b=p.c.raio(LIN(.10),(s,0,0)-UP*.35,.004)[0]; espinho(p,b,b+HD*.135+A(s*.030,0,0)+UP*.050,.017,'osso',{'cabeca':1.},curva=b+HD*.085+A(s*.050,0,0)-UP*.030); b=p.c.raio(LIN(-.020),(s,0,0)+UP*.55,.004)[0]; espinho(p,b,b+A(s*.075,.0,.060),.017,'osso',{'cabeca':1.},curva=b+A(s*.060,-.01,.0))
    sela(p,.004); cabecada(p); pescoceira(p,4,'manta','aco',72,.024,.022,esp=.085)
    testeira(p,'manta','aco',t1=.19); t=p.c.raio(LIN(.02),UP,.012)[0]; espinho(p,t,t+UP*.150-HD*.105,.026,'osso',{'cabeca':1.},curva=t+UP*.105-HD*.010)
    # peitoral: placa de ferro com caveira pequena
    peitoral(p,0); q=p.c.raio((0,-.25,.545),(0,-1,0),.0)[0]; o=q+A(0,-.012,0); placa(p,o,(0,-1,.1),(0,0,1),.075,.092,'couro','aco',ESCUDO,.020)
    caveira(p,o+A(0,-.030,.010),A(0,-1,.05),.042)
    caneleira(p,.120,.205,'couro','sela2',laminas=2)
def caveira(p,o,n,r,W=None,olho='vao'):
    """caveira pequena facetada: cranio, maxilar, orbitas"""
    n=n/np.linalg.norm(n); up=A(0,0,1)-n*n[2]; up/=np.linalg.norm(up); s=np.cross(up,n); W=W or {k:float(v[0]) for k,v in p.c.pesos((o-n*.03)[None]).items()}; R=[]
    for z,w,d in((-.95,.34,.30),(-.55,.46,.52),(-.18,.62,.66),(.25,.86,.88),(.70,.72,.78),(1.0,.34,.40)): R.append([o+up*z*r+s*S(g)*w*r+n*max(-.2,Co(g))*d*r for g in(TAU*(k+.5)/8 for k in range(8))])
    V,F=grade(R,1); F+=[tuple(range(8))[::-1],tuple(range(40,48))]; p.poe(V,F,['osso2' if i<8 else 'osso' for i in range(len(F))],W)
    for x in(-1,1): c=o+up*.18*r+s*x*.32*r+n*.70*r; V,F=caixa6(c,s*.17*r,up*.15*r,n*.10*r); p.poe(V,F,olho,W)
    V,F=caixa6(o-up*.22*r+n*.60*r,s*.07*r,up*.10*r,n*.08*r); p.poe(V,F,'vao',W)
def v_ouro(p):
    cabeca(p); cascos(p); mechas(p,0,0,1,.022)
    Y=(-.335,-.315,-.25,-.17,-.08,.01,.10,.19,.28,.35,.395,.412)
    for s in(-1,1):
        capa(p,s,Y,76,.014); d=panelo(p,s,Y[1:],76,.0+np.array([.33,.345,.355,.36,.36,.36,.36,.36,.355,.345,.33]),6,.014,bicos=.032,orla=.050,fase=.2,vento=.62)
        for u in np.linspace(.1,.9,5): V,F=forma_(LOSANGO,.020,.030,.007)[:2]; prega(p,d,u,.60,V,F,'barra')
        for u in np.linspace(.05,.95,10): V,F=forma_(LOSANGO,.009,.011,.005)[:2]; prega(p,d,u,.955,V,F,'metal')
        V=[(x,y,z) for x in np.linspace(-.36,.36,9) for y,z in((-.013,.0),(-.010,.010),(.010,.010),(.013,.0))]; F=[(4*i+j,4*i+j+1,4*i+j+5,4*i+j+4) for i in range(8) for j in range(3)]; prega(p,d,.5,.30,V,F,'couro'); V,F,k=forma_(LOSANGO,.055,.030,.012); prega(p,d,.62,.30,V+A(0,0,.008),F,['metal']*3*k+['aco']*k)
        o=lado(p,-.285,.610,s,.030); n=A(s,-.28,.15); W={'peito':.5,'escap'+('E' if s>0 else 'D'):.5}; placa(p,o,n,(0,0,1),.088,.128,'aco','metal',ESCUDO,.034,W); placa(p,o+n*.034+A(0,0,.010),n,(0,0,1),.044,.066,'aco','metal',LOSANGO,.014,W); gema(p,o+n*.055+A(0,0,.012),n,.014,'brilho','metal',W)
        t=p.c.raio(LIN(-.01),(s,0,0)+UP*.75,.010)[0]; espinho(p,t,t+A(s*.040,.095,.085),.016,'aco',{'cabeca':1.},n=4); t=p.c.raio(LIN(.115),(s,0,0)-UP*.10,.008)[0]; placa(p,t,A(s,0,0),-HD,.036,.060,'aco','metal',HEXA,.010,{'cabeca':1.})
        # olho em brasa
        o=p.c.raio((0,-.606,1.018),(s,-.18,.06),.008)[0]; V,F=caixa6(o,HD*.012,UP*.006,A(s*.008,0,0)); p.poe(V,F,'brilho',{'cabeca':1.})
    sela(p,.006); cabecada(p); testeira(p,'aco','metal',.012); pescoceira(p,6,'aco','metal',84,.024,.020,esp=.135)
    t=p.c.raio(LIN(.0),UP,.014)[0]; espinho(p,t,t+UP*.115-HD*.245,.024,'aco',{'cabeca':1.},n=4,ponta=.03); t=p.c.raio(LIN(.075),UP,.016)[0]; espinho(p,t,t+UP*.075-HD*.085,.015,'aco',{'cabeca':1.},n=4,ponta=.05)
    q=p.c.raio((0,-.25,.555),(0,-1,0),.0)[0]; o=q+A(0,-.020,0)
    for s in(-1,1): a=rad(46*s); r=p.c.raio((0,-.24,.590),(S(a),-Co(a),0),.016,mx=.4)[0]; placa(p,r,A(S(a),-Co(a),.1),(0,0,1),.062,.092,'aco','metal',ESCUDO,.022)
    placa(p,o,(0,-1,.1),(0,0,1),.090,.120,'aco','metal',ESCUDO,.030); gema(p,o+A(0,-.045,.008),(0,-1,.1),.022,'brilho')
    for i,(y,w) in enumerate(((.225,.125),(.290,.118),(.355,.098))): q=p.c.raio((0,y,.62),(0,0,1),.020+.004*(2-i))[0]; placa(p,q,(0,.15+.25*i,1),(0,-1,0),w,.056,'aco','metal',HEXA,.018)
    caneleira(p,.100,.215,'aco','metal',laminas=3)
# ---------------------------------------------------------------- morto-vivo: outra anatomia
def vol_morto():
    import copy
    V=copy.deepcopy(VOL_BASE); o=[]
    for v in V:
        n=str(v.ossos)
        if isinstance(v,Elip):
            if not v.tira and v.ossos.get('cabeca') and tuple(np.round(v.c,3)) in((.041,-.583,.972),(.033,-.796,.785)): v.e=v.e*A(.6,.62,.62)
            o.append(v); continue
        fino=lambda i0,i1,k:setattr(v,'S',np.c_[v.S[:,:2],v.S[:,2:5]*(1-(1-k)*sm((v.T-i0)/.8)*sm((i1-v.T)/.8))[:,None],v.S[:,5:]])
        if 'antebr#' in n: fino(1.9,4.0,.62); fino(4.2,7.1,.58)
        elif 'gaskin#' in n: fino(2.9,5.1,.62); fino(5.4,8.1,.58)
        elif 'pesc1' in n: v.S[:,2:5]*=np.array([.90,.80,.80])
        elif 'garupa' in n: v.S[:,3]*=1-.17*np.exp(-((v.T-2.7)/1.1)**2); v.S[:,4]*=1-.10*np.exp(-((v.T-2.9)/1.)**2)
        elif v.S[0,1]>1.0 and 'cabeca' in n and v.p>2.4: v.S[:,3]*=.90; v.S[:,4]*=.93
        o.append(v)
    o+=[Elip((.056,-.606,1.018),(.024,.024,.020),tira=1,giro=-40,k=.010),   # orbita
        Elip((.052,-.690,.905),(.022,.060,.013),tira=1,giro=-46,k=.012),     # vao da face
        Elip((.020,-.800,.812),(.012,.020,.026),tira=1,giro=-42,k=.008),     # narina de osso
        Elip((.034,-.745,.780),(.040,.055,.0055),tira=1,giro=-34,k=.006)]    # fresta da boca
    return o
def pinta_morto(m,ax,y,z,n,hs,fr):
    if hs is not None:
        e=((y+.606)/.026)**2+((z-1.018)/.024)**2
        if y<-.545 and z>.70:
            if e<1.05 and ax>.030: return 'vao'
            if ((y+.690)*.66+(z-.905)*.75)**2/.050**2+(-(y+.690)*.75+(z-.905)*.66)**2/.012**2<1. and ax>.020: return 'vao'
            if abs((y+.800)*.75-(z-.812)*.66)<.028 and y<-.775 and z>.785 and .006<ax<.030: return 'vao'
            return 'osso2' if n.z<-.35 else 'osso'
    if z<.275 and abs(y)>.1: return 'osso2' if (n.z<-.3 or .20<z<.225) else 'osso'
    if .10<y<.255 and .40<z<.665 and ax>.055: return 'vao'
    return {'meia':'osso','pata':'osso','focinho':'osso'}.get(m,m)
def v_morto(p):
    c=p.c; K={'cabeca':1.}
    n0=len(p.V); cabeca(p); fora={'olho','brilho_olho','narina'}   # tira olho, narina e boca do cavalo vivo
    k=0; 
    # faces da cabeca viva que nao servem viram degeneradas fora da lista
    F=[];Cc=[];T=[]; nb=len(p.F_b)
    for i,(f,cl,t) in enumerate(zip(p.F,p.C,p.T)):
        if i>=nb and (cl in fora or cl=='pelo2' and p.V[1] is not None and i<nb+0): continue
        F.append(f);Cc.append(cl);T.append(t)
    p.F,p.C,p.T=F,Cc,T
    cascos(p); mechas(p,0,0,1,.020)
    for s in(-1,1):
        o=c.raio((0,-.606,1.018),(s,-.18,.06),.006)[0]; V=[o+A(s*.010,0,0)]+[o+HD*.0165*S(a)+UP*.0140*Co(a)-A(s*.004,0,0) for a in(TAU*i/6 for i in range(6))]; p.poe(V,[(0,1+i,1+(i+1)%6) for i in range(6)],'brilho',K)
        # dentes
        for j in range(5):
            q=LIN(.215+.020*j)-UP*(.020+.002*j); w=c.raio(q,(s,0,0),.0)[0]; x=max(abs(w[0]),.018)
            for sg,dz in((1,.006),(-1,-.010)): V,F=caixa6(A(s*(x-.002),w[1],w[2])+UP*dz,(.004,0,0),HD*.0075,UP*.0065); p.poe(V,F,'osso',K)
        # chifres longos com aneis
        b=c.raio(LIN(-.030),(s,0,0)*1+UP*1.3,-.004)[0]; espinho(p,b,b+A(s*.075,.175,.330),.027,'chifre',K,6,b+A(s*.110,-.02,.150),.08,1)
        # costelas: arcos de osso sobre o vao escuro
        for i,y in enumerate((.118,.152,.186,.220)):
            P=[];N=[]
            for u in np.linspace(0,1,7): a=52+(76-6*i)*u; yy=y+.030*S(math.pi*u*.5)-.020*u; d=A(s*S(rad(a)),0,Co(rad(a))); P.append(c.raio((0,yy,.585),d,.006+.012*S(math.pi*(.15+.7*u)))[0]); N.append(d)
            V,F=tubo(P,[.012,.0135,.0135,.013,.012,.011,.007],5); p.poe(V,F,['osso' if j%5 in(0,1,4) else 'osso2' for j in range(len(F))],{'peito':.30,'lombo':.70} if i<2 else {'lombo':.75,'garupa':.25})
        # juntas de osso
        for J,X,q,os_ in((FR,XF,'joe','antebr'),(FR,XF,'bol','canela'),(TR,XT,'jar','gaskin'),(TR,XT,'bol','metat')):
            o=A(s*X,J[q][0],J[q][1]+.004); R=[[o+A(S(a)*r_*.95,Co(a)*r_*1.1,z) for a in(TAU*(k+.5)/7 for k in range(7))] for z,r_ in((-.026,.022),(-.011,.036),(.012,.036),(.027,.022))]; V,F=grade(R,1); p.poe(V,F,['osso2']*7+['osso']*14,{os_+('E' if s>0 else 'D'):1.})
        # crina espectral: poucos blocos caidos na frente das vertebras
    # vertebras do pescoco e do lombo
    for i in range(8):
        u=.06+.80*i/7; q,N,D=NK(u); N=A(0,*N); D=A(0,*D); o=c.raio((0,q[0],q[1]),N,.010)[0]; r=.034-.0012*i; W={k:float(v[0]) for k,v in c.pesos(o[None]).items()}
        V,F=caixa6(o,A(r*.85,0,0),D*r*.62,N*r*.62); V=np.array(V); m=V.mean(0); V=m+(V-m)*(1-.30*(((V-m)@N)>0))[:,None]; p.poe(V,F,'osso',W); espinho(p,o+N*.010,o+N*(.062)-D*.030,.013,'osso2',W,4)
        for s in(-1,1): espinho(p,o+A(s*r*.6,0,0),o+A(s*(r+.030),0,0)-N*.022-D*.010,.010,'osso',W,4)
    for y in(.235,.285,.335,.385): o=c.raio((0,y,.62),(0,0,1),-.004)[0]; W={k:float(v[0]) for k,v in c.pesos(o[None]).items()}; espinho(p,o-A(0,0,.006),o+A(0,.030,.042),.020,'osso',W,4)
    crina_morta(p)
    # manta de couro gasto e panos rasgados
    g=np.random.default_rng(4)
    for s in(-1,1):
        capa(p,s,(-.20,-.18,-.10,-.02,.06,.098,.115),92,.013,('couro','sela2')); P_=dict(orla=.03,cor=('manta','manta'))
        for ys,ang,L_,seg,f_ in((np.linspace(-.375,-.215,6),84,.20,4,.0),(np.linspace(-.195,.105,9),92,.17,4,1.),(np.linspace(.275,.405,6),72,.23,4,2.)):
            n=len(ys); rag=[(.030 if j%2 else -.030)*(1+g.random()) for j in range(n)]; d=panelo(p,s,ys,ang,[L_*(.8+.35*g.random()) for j in ys],seg,.016,bicos=rag,fase=f_,vento=1.1,**P_)
            V,F=grade([[A(x,y_,z_) for x in np.linspace(-(ys[-1]-ys[0])/2,(ys[-1]-ys[0])/2,n)] for y_,z_ in((-.004,.0),(.0,.009),(.020,.009),(.024,.0))]); prega(p,d,.5,0.,V,F,'aco')
            for a_,b_ in((.30,.55),(.72,.70)): V=[(-.010,-.028,.002),(.004,-.010,.002),(.010,.030,.002),(-.004,.012,.002)]; prega(p,d,a_,b_,V,[(0,1,2,3)],'vao')
            if f_==1.: V,F,k=forma_(ESCUDO,.075,.095,.018); V[:,1]*=-1; prega(p,d,.42,.42,V,F,['aco']*3*k+['manta']*k); prega_caveira(p,d,.42,.40,.040)
        o=lado(p,.335,.655,s,.022); placa(p,o,(s,.15,.5),(0,.2,1),.066,.082,'manta','aco',LOSANGO,.018)
        # lanternas de alma no peito
        a=rad(34*s); q=c.raio((0,-.24,.595),(S(a),-Co(a),0),.014,mx=.4)[0]; n=A(S(a),-Co(a),.1); placa(p,q,n,(0,0,1),.056,.076,'manta','aco',ESCUDO,.018); gema(p,q+n*.022,n,.024,'brilho','aco')
    sela(p,.004); cabecada(p); peitoral(p,0); q=c.raio((0,-.25,.53),(0,-1,0),.0)[0]; caveira(p,q+A(0,-.024,-.006),A(0,-1,.05),.036,olho='brilho')
def prega_caveira(p,d,u,v,r):
    R=[]
    for z,w,e in((-.95,.34,.30),(-.55,.46,.52),(-.18,.62,.66),(.25,.86,.88),(.70,.72,.78),(1.0,.34,.40)): R.append([(S(g)*w*r,-z*r,.020+max(-.1,Co(g))*e*r) for g in(TAU*(k+.5)/8 for k in range(8))])
    V,F=grade(R,1); F+=[tuple(range(8)),tuple(range(40,48))]; prega(p,d,u,v,V,F,'osso')
    for x in(-1,1): V,F=caixa6((x*.32*r,-.18*r,.020+.72*r),(.17*r,0,0),(0,.15*r,0),(0,0,.10*r)); prega(p,d,u,v,V,F,'brilho')
def crina_morta(p):
    """crina rala e comprida, em blocos largos caidos dos dois lados, por baixo das vertebras"""
    c=p.c; g=np.random.default_rng(8); CR=C.CRISTA; pc=lambda u:C.pcr(u)
    for s,n,l0 in((1,6,.26),(-1,6,.24)):
        for i in range(n):
            u=(i+.5)/n*.86+.04; y,z=pc(u); d_=A(*(pc(min(1,u+.03))-pc(max(0,u-.03)))); d_/=np.linalg.norm(d_); lad=A(0,*d_); q=A(0,y,z-.012); L_=l0*(.75+.5*g.random()); P=[]; ns=6; f=0.
            for k in range(ns):
                t=k/(ns-1); o=q+A(0,.10,-1.)*L_*t
                if k==0: P.append(q+A(s*.020,0,.002)); continue
                x=abs(c.raio(o,(s,0,0),0)[0][0]) if c.campo(o[None])[0]<0 else 0; x=max(x+.012,.030,f-.004); f=x; P.append(o+A(s*x,0,0))
            P=np.array(P); N=np.tile(A(s,0,.25),(ns,1)); Kk,F=mecha(.048,.013,ns,(.9,1.,.95,.8,.55,.2)); lt=np.array([lad*(1-t)+A(0,1,.12)*t for t in np.linspace(0,1,ns)**.6]); V=veste(Kk,P,lt,N); a,b=p.poe(V,F,'crina2' if i%2 else 'crina',None); p.mec.append(dict(a=a,b=b,K=Kk,P=P,L=lt,N=N,tipo='crina',fase=u,s=s,lon=L_,vz=.8+.3*g.random(),sl=g.random()-.4))
VOL_BASE=C.VOL; VOL_=vol_morto() if EST=='morto' else VOL_BASE; C.VOL_=VOL_; C.VOL=VOL_
VESTE=dict(alazao=v_alazao,negro=v_negro,branco=v_branco,real=v_real,gor=v_gor,ouro=v_ouro,morto=v_morto)
def pinta_viva(m,ax,y,z,n,hs,fr):
    if EST=='ouro' and m=='meia' and z<.3: return 'pata'
    if EST in('ouro','gor','real') and m=='meia' and hs is not None: return 'claro'
    if VAR=='negro' and m=='meia' and z<.3: return 'pata'
    if VAR=='negro' and m=='meia' and hs is not None and hs>-.10: return 'pelo'   # so a estrela na testa
    if EST in('branco','real') and m=='pata' : return 'pelo2' if z>.2 else 'pata'
    return m
def monta(det=1.):
    def v(p): p.F_b=list(p.F); VESTE[EST](p); nb=len(p.F_b); p.C=[('pata' if i>=nb and q=='meia' and (VAR=='negro' or EST=='ouro') else 'osso' if EST=='morto' and q in('meia','pata') else q) for i,q in enumerate(p.C)]
    p=C.monta(det,VOL_,pinta_morto if EST=='morto' else pinta_viva,v)
    # vertices soltos de faces tiradas nao atrapalham: ficam onde estavam
    return p
quadro,pose,lista,altura=C.quadro,C.pose,C.lista,C.altura
