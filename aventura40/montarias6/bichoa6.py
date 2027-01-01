"""COPIA PROPRIA do bicho6.py para alados, aves, aranhas e vassouras (um nao quebra o outro). A mais: modo voa (pernas recolhidas), casco traseiro rigido, p.vivos (pecas refeitas por funcao em cada quadro: asas, cauda de penas, ferrao)."""
"""COPIA do quad6 para cervo6/lagarto6/raptor6 (G.pose troca a passada; folhas, flor, galho). Original: BASE DOS CANINOS E URSOS: o que lobo, raposa e urso tem em comum (cabeca, cores cortadas na malha, pelo em mechas, arreio, patas, passada).
O bicho (canino6.py, urso6.py) preenche o espaco G com medidas e chama estas funcoes. Partiu das ideias do felino6 (copia propria, para um nao quebrar o outro)."""
from types import SimpleNamespace
from base6 import *
S,Co=math.sin,math.cos
OURO=(240,184,62); PRATA=(188,194,216); COURO=(118,72,50); OSSO=(236,224,190); PERG=(236,206,150)
G=SimpleNamespace()
mis=lambda a,b,t:tuple(round(x+(y-x)*t) for x,y in zip(a,b)); esc=lambda c,k:tuple(min(255,round(x*k)) for x in c); un=lambda v:np.asarray(v,float)/max(np.linalg.norm(v),1e-9)
K1={'cabeca':1.}
# ---------------------------------------------------------------- cabeca: quadro proprio (a = para o focinho, b = para cima)
class Cab:
    def __init__(s,HC,HP,HK): s.HC=A(*HC); s.HP=HP; s.HK=HK; s.f=A(-Co(rad(HP)),-S(rad(HP))); s.u=A(-S(rad(HP)),Co(rad(HP))); s.FW=A(0,*s.f); s.UP=A(0,*s.u)
    def hl(s,a,b): q=s.HC+(s.f*a+s.u*b)*s.HK; return float(q[0]),float(q[1])
    def h3(s,x,a,b): return A(x*s.HK,*s.hl(a,b))
    def loft(s,E,**k): K=s.HK; return Loft([(*s.hl(e[0],e[1]),e[2]*K,e[3]*K,e[4]*K)+((e[5]*K,) if len(e)>5 else ()) for e in E],['cabeca'],**k)
    def elip(s,x,a,b,e,giro=0,k=.012,tira=0,yaw=0): return Elip((x*s.HK,*s.hl(a,b)),A(*e)*s.HK,None if tira else dict(K1),giro=s.HP+giro,k=k,tira=tira,yaw=yaw)
    def abx(s,P): return (P[:,1:]-s.HC)@s.f/s.HK,(P[:,1:]-s.HC)@s.u/s.HK,np.abs(P[:,0])/s.HK
def engorda(v,i0,fr,w): v.S[:,2:4]*=1+(fr-1)*sm((v.T-i0)/1.)[:,None]; v.S[:,4]*=1+(w-1)*sm((v.T-i0)/1.); m=v.S[:,2:5].max(); v.lo=np.minimum(v.lo,np.r_[v.S[:,5].min()-m,v.S[:,:2].min(0)-m]); v.hi=np.maximum(v.hi,np.r_[v.S[:,5].max()+m,v.S[:,:2].max(0)+m])
# ---------------------------------------------------------------- recorte das cores (a mancha fica plana e presa na malha)
class PecasQ(Pecas):
    def recorta(s,nf,camadas,passo=.0085):
        s.base=(s.V.copy(),list(s.F)); V=s.V; tri=np.array(s.F[:nf]); L=np.max([np.linalg.norm(V[tri[:,i]]-V[tri[:,(i+1)%3]],axis=1) for i in range(3)],0); par=[];lam=[]
        for n in range(1,40):
            q=np.where(np.clip(np.ceil(L/passo),1,39)==n)[0]
            if not len(q): continue
            g=lambda i,j:(1-(i+j)/n,i/n,j/n); T=[(g(i,j),g(i+1,j),g(i,j+1)) for i in range(n) for j in range(n-i)]+[(g(i+1,j),g(i+1,j+1),g(i,j+1)) for i in range(n) for j in range(n-i-1)]; T=np.array(T); par.append(np.repeat(q,len(T))); lam.append(np.tile(T,(len(q),1,1)))
        par=np.concatenate(par); lam=np.concatenate(lam); cl=np.array([s.C[i] for i in par],object); on=lambda par,lam:np.einsum('nij,njk->nik',lam,V[tri[par]])
        for nome,f,so in camadas:
            P=on(par,lam); u,iv=np.unique(np.round(P.reshape(-1,3),6),axis=0,return_inverse=True); v=f(u)[iv.ravel()].reshape(-1,3); v=np.where(np.abs(v)<1e-7,1e-7,v); pode=np.ones(len(par),bool) if so is None else np.isin(cl.astype(str),so); d=(v>0).sum(1); cl[(d==3)&pode]=nome; novo=[]
            for lado in(1,2):
                i=np.where((d==lado)&pode)[0]
                if not len(i): continue
                so_=(v[i]>0) if lado==1 else (v[i]<=0); k=so_.argmax(1); o=(k[:,None]+np.arange(3))%3; l=lam[i][np.arange(len(i))[:,None],o]; w=v[i][np.arange(len(i))[:,None],o]; a=(w[:,0]/(w[:,0]-w[:,1]))[:,None]; b=(w[:,0]/(w[:,0]-w[:,2]))[:,None]; p=l[:,0]+(l[:,1]-l[:,0])*a; q=l[:,0]+(l[:,2]-l[:,0])*b
                T1=np.stack([l[:,0],p,q],1); T2=np.stack([p,l[:,1],l[:,2]],1); T3=np.stack([p,l[:,2],q],1); c0=cl[i]; n_=np.full(len(i),nome,object); den,fo=(n_,c0) if lado==1 else (c0,n_); novo+=[(par[i],T1,den),(par[i],T2,fo),(par[i],T3,fo)]
            if novo: m=~(((d==1)|(d==2))&pode); par=np.concatenate([par[m]]+[x[0] for x in novo]); lam=np.concatenate([lam[m]]+[x[1] for x in novo]); cl=np.concatenate([cl[m]]+[x[2] for x in novo])
        F=[];C=[];pai=[]; o=np.argsort(par,kind='stable'); par,lam,cl=par[o],lam[o],cl[o]; ini=np.r_[0,np.where(np.diff(par))[0]+1,len(par)]; ex=[]; exl=[]; n0=s.n; ne=0
        for a,b in zip(ini[:-1],ini[1:]):
            q=par[a]; cs=set(cl[a:b])
            if len(cs)==1: F.append(tuple(tri[q])); C.append(cl[a]); pai.append(q); continue
            for j in range(a,b): F.append((n0+ne,n0+ne+1,n0+ne+2)); ne+=3; C.append(cl[j]); pai.append(q); ex.append(tri[q]); exl.append(lam[j])
        s.ex=np.repeat(np.array(ex),3,0); s.exl=np.array(exl).reshape(-1,3); s.pai=np.array(pai+list(range(nf,len(s.F)))); s.F=F+s.F[nf:]; s.C=C+s.C[nf:]; s.Tb=s.T; s.T=s.T[s.pai]; s.nb=s.n; s.V=s.enche(s.V); s.n=len(s.V); s.M=np.vstack([s.M,np.einsum('nj,njk->nk',s.exl,s.M[s.ex])])
    def enche(s,V): return np.vstack([V[:s.nb],np.einsum('nj,njk->nk',s.exl,V[s.ex])])
    def sombra(s,**k): q=Pecas(s.c); q.V,q.F=s.base; q.T=s.Tb.copy(); q.sombra(**k); s.T=q.T[s.pai]
def risca(P,riscos):
    o=np.full(len(P),-1.)
    for Q,W in riscos:
        lo,hi=Q.min(0)-.05,Q.max(0)+.05; m=np.where(np.all((P>lo)&(P<hi),1))[0]
        if not len(m): continue
        p=P[m]; b=np.full(len(m),-1.)
        for i in range(len(Q)-1): ab=Q[i+1]-Q[i]; h=np.clip((p-Q[i])@ab/(ab@ab+1e-12),0,1); b=np.maximum(b,W[i]+(W[i+1]-W[i])*h-np.linalg.norm(p-Q[i]-h[:,None]*ab,axis=1))
        o[m]=np.maximum(o[m],b)
    return o
def serra(t,a=.72):
    """borda de pelo: dente de serra 0..1, sobe devagar e cai rapido"""
    x=np.mod(t,1.); return np.where(x<a,x/a,(1-x)/(1-a))
# ---------------------------------------------------------------- superficie
def noface(p,de,q,e=0.):
    """ponto da malha na direcao q (quadro da cabeca), visto de 'de'"""
    h3=G.K.h3; o=h3(*de); d=un(h3(*q)-o); h=p.bvh.ray_cast(Vector(o+d*.5),Vector(-d),.5)
    if h[0] is None: return h3(*q)+d*e,d
    n=A(*h[1]); return A(*h[0])+n*e,n
def lado(p,y,z,s,off=0.): return p.c.raio((0,y,z),(s,0,0),off)[0]
def gruda(p,q):
    """traz o ponto para a pele"""
    for _ in range(4): q=q-p.c.normal(q[None])[0]*p.c.campo(q[None])[0]
    return q
def vira(V,F,c0):
    """todas as faces para fora de c0"""
    V=np.asarray(V,float); return [f if np.dot(np.cross(V[f[1]]-V[f[0]],V[f[2]]-V[f[0]]),V[list(f)].mean(0)-c0)>0 else tuple(f)[::-1] for f in F]
def pesa(p,o): return {k:float(v[0]) for k,v in p.c.pesos(np.asarray(o,float)[None]).items() if v[0]>1e-3}
# ---------------------------------------------------------------- pelo: cada mecha anda sobre a pele e so a ponta solta
def pelos(p,R,n=5):
    """R = [dict(o raiz, d direcao, l comprimento, w largura, cl cor, sobe ponta fora da pele, cola 1 = segue a pele, 0 = cai reta, e grossura, mole)]"""
    if not R: return
    O=np.array([r['o'] for r in R],float); D=np.array([un(r['d']) for r in R]); g=lambda k,v:np.array([r.get(k,v) for r in R],float)
    l=g('l',.1); so=g('sobe',.02); co=g('cola',1.)[:,None]; N0=p.c.normal(O); fu=g('fundo',.010); O=O-N0*(p.c.campo(O)+fu)[:,None]; P=[O]; N=[N0]; q=O.copy(); nn=N0
    for k in range(1,n):
        t=k/(n-1); d=D-nn*((D*nn).sum(1)[:,None])*co; d/=np.maximum(np.linalg.norm(d,axis=1,keepdims=True),1e-6); q=q+d*(l/(n-1))[:,None]; al=-fu+(fu+so)*t**.8
        for _ in range(2): nk=p.c.normal(q); q=q-nk*((p.c.campo(q)-al)[:,None])*co
        nn=nn*(1-co)+p.c.normal(q)*co; nn/=np.linalg.norm(nn,axis=1,keepdims=True); P.append(q); N.append(nn)
    P=np.stack(P,1); N=np.stack(N,1)
    for i,r in enumerate(R):
        T=np.gradient(P[i],axis=0); L=np.cross(N[i],T); Kk,F=mecha(r.get('w',.03),r.get('e',.014),n,r.get('pf',(.74,1.,1.02,.70,.08)),0); V=veste(Kk,P[i],L,N[i]); f=F[1]
        if np.dot(np.cross(V[f[1]]-V[f[0]],V[f[2]]-V[f[0]]),N[i][0])<0: F=[x[::-1] for x in F]
        a,b=p.poe(V,F,r.get('cl','pelo'),r.get('W') or pesa(p,O[i]),r.get('tom',(1.,.94,1.05,.98)[i%4])); p.mec.append(dict(a=a,b=b,K=Kk,P=P[i],L=L,N=N[i],lon=r['l'],mole=r.get('mole',.35),fase=r.get('fase',float(-P[i][0][1]*2.2)),ba=1-float(co[i,0])))
def anelp(p,L,t,a,s,off=0.,mx=.4):
    """ponto na pele em volta da estacao t do loft L; a = graus (0 em cima)"""
    i=np.interp(t,L.T,np.arange(len(L.T))); k=int(min(i,len(L.S)-2)); h=i-k; E=L.S[k]*(1-h)+L.S[k+1]*h; N=L.N[k]*(1-h)+L.N[k+1]*h; D=L.D[k]; N=N if N[1]>-.2 else -N; o=A(0,E[0],E[1]); d=A(s*S(rad(a)),*(N*Co(rad(a)))); return p.c.raio(o,d,off,mx=mx)[0],un(d),A(0,*D)
# ---------------------------------------------------------------- rosto
def olho(p,s,x,a,b,k=1.,gi=-.30,palp='pelo',lado_=.62,fr=.76,pup=1,aro='risco'):
    h=G.K; HK=h.HK*k; o,_=noface(p,(s*.02,-.03,.01),(s*x,a,b)); n=un(A(s*lado_,0,0)+h.FW*fr+h.UP*.16); u=np.cross(h.UP,n); u=un(u*np.sign(u@h.FW)); w=np.cross(n,u); w*=np.sign(w@h.UP); u=un(u*.95+w*gi); w=np.cross(n,u); w*=np.sign(w@h.UP)
    pt=[(-.026,.004),(-.012,.012),(.008,.011),(.025,-.002),(.010,-.009),(-.012,-.008)]; o=o+n*.003; M_=lambda k_,h_:[o+(u*a_+w*b_)*k_*HK+n*h_ for a_,b_ in pt]
    V,F=grade([M_(1.50,-.012),M_(1.36,.006),M_(.94,.009)],1); F.append(tuple(range(12,18))); p.poe(V,vira(V,F,o-n*.03),[aro]*12+['olho'],K1)
    if pup: V=[o+(u*(a_+.002)+w*b_)*HK+n*.0105 for a_,b_ in((-.0065,.0),(-.003,.0095),(.0045,.0095),(.008,.0),(.004,-.008),(-.003,-.008))]; p.poe(V,vira(V,[tuple(range(6))],o),'pupila',K1); V,F=caixa6(o+(u*-.005+w*.0055)*HK+n*.011,u*.0036,w*.0032,n*.0015); p.poe(V,F,'brilho_olho',K1)
    V=[o+(u*a_+w*b_)*HK+n*h_ for a_,b_,h_ in((-.040,.010,.003),(-.014,.0165,.015),(.012,.0140,.015),(.038,-.002,.003),(-.038,.024,-.008),(-.010,.032,.003),(.016,.027,.003),(.038,.008,-.008))]; F=[(0,1,5,4),(1,2,6,5),(2,3,7,6)]; p.poe(V,vira(V,F,o-n*.05-w*.03),palp,K1,1.04)
def orelha(p,s,b,ei,fr,H,An,Tufo=(-.4,.35),ct='claro',ponta=None,encurva=None,larg=1.):
    """concha facetada. An = [(altura 0..1, largura, fundo, cor da borda, cor de fora)]; ponta = altura onde comeca o osso da ponta; encurva(h) desloca o eixo"""
    HK=G.K.HK*larg; L='E' if s>0 else 'D'; ei=un(ei); fr=un(fr-ei*(fr@ei)); la=np.cross(ei,fr); R=[]; ec=encurva or (lambda h:0); hs=[a[0] for a in An]
    for h,w_,t_,_,_2 in An: c=b+ei*H*h+ec(max(h,0)); R.append([c+la*w_*HK*a+fr*t_*HK*q for a,q in((-.86,.95),(-1.05,-.05),(-.50,-.95),(.50,-.95),(1.05,-.05),(.86,.95),(.0,-.42))])
    V,F=grade(R,1); C=[]
    for i in range(len(An)-1): b_,o_=An[i][3],An[i][4]; C+=[b_,o_,o_,o_,b_,'orelha','orelha']
    F.append(tuple(7*(len(An)-1)+j for j in range(7))); C.append(An[-1][4]); f=F[2]
    if np.dot(np.cross(V[f[1]]-V[f[0]],V[f[2]]-V[f[0]]),-fr)<0: F=[x[::-1] for x in F]
    h=np.repeat(hs,7); w=sm((h-ponta[0])/ponta[1]) if ponta else h*0; W={'orelha'+L:1-w}
    if ponta: W['ponta'+L]=w
    p.poe(V,F,C,W)
    for q in Tufo:
        hh=(-.06,.22,.46); P=np.array([b+la*q*.034*HK+fr*.010+ei*H*h_+ec(max(h_,0)) for h_ in hh]); Kk,F=mecha(.013*HK,.006,3,(1.,.8,.12)); p.poe(veste(Kk,P,np.tile(la,(3,1)),np.tile(fr,(3,1))),F,ct,{'orelha'+L:1.})
def linha(p,pts,de=(0,.10,-.05),e=.0025,h=.0045,cl='risco'):
    """fio colado no rosto"""
    P=[noface(p,de,q,e) for q in pts]; V=[]; [V.extend([q-G.K.UP*h*G.K.HK,q+G.K.UP*h*G.K.HK]) for q,_ in P]; F=[(2*i,2*i+1,2*i+3,2*i+2) for i in range(len(P)-1)]; p.poe(V,F+[f[::-1] for f in F],cl,K1)
def dente(p,q,d,r,cl='dente',W=None,cur=None,n=5):
    a=np.asarray(q,float); b=a+np.asarray(d,float); espinho(p,a,b,r,cl,W or K1,n,cur)
# ---------------------------------------------------------------- patas com dedos
def patas(p,ded,rd,cg,cl='claro',sola='orelha',alt=.054,comp=1.):
    """ded[nm] = [(desvio, frente, abre)]; rd[nm] = raio do dedo; cg = (comprimento da garra, cai)"""
    for s in(-1,1):
        L='E' if s>0 else 'D'
        for X,pv,nm in((G.XF,G.PF,'f'),(G.XT,G.PT,'t')):
            for i,(dx,fr,ab) in enumerate(ded[nm]):
                r=rd[nm]; k=r/.0195; D=un(A(ab*s,-1,0)); T=A(D[1],-D[0],0); T=T*np.sign(T[0]); o=A(s*(X+dx),pv[0],0); R=[]
                for t,h,w in((-.55*fr,alt*.96,.95),(.10*fr,alt*1.04,1.08),(.58*fr,alt*.86,1.08),(.92*fr,alt*.46,.78)): R.append([o+D*t+T*r*w*x+A(0,0,z) for x,z in((-.85,.0),(-1.05,h*.45),(-.55,h),(.55,h),(1.05,h*.45),(.85,.0))])
                V,F=grade(R,1); F+=[tuple(range(18,24)),tuple(range(6))]; F=vira(V,F,np.array(R).mean((0,1))); p.poe(V,F,[cl if len(f)==6 or V[list(f)].mean(0)[2]>.004 else sola for f in F],{'dedo'+nm+L:1.},[1.,.95,1.04,.98,.93][i])
                e=o+D*(fr*.80)+A(0,0,alt*.52); gl,gc=cg; w=.0066*k**.5; q=[e+D*gl*t-A(0,0,gc*t**1.7-.006*S(math.pi*t)) for t in(0,.5,1)]; V=[q[j]+T*x*w*z_+A(0,0,y*w*1.25*z_) for j,z_ in((0,1.),(1,.72)) for x,y in((-1,-.7),(1,-.7),(.55,.9),(-.55,.9))]+[q[2]]; F=[(j,(j+1)%4,4+(j+1)%4,4+j) for j in range(4)]+[(4+j,4+(j+1)%4,8) for j in range(4)]; p.poe(V,vira(V,F,(q[0]+q[1])/2),'garra',{'dedo'+nm+L:1.})
# ---------------------------------------------------------------- arreio
def anel_c(p,o,ds,L,larg,cl,esp=.007,fecha=0,W=None,off=.0,mx=.45):
    O=np.array([o]*len(ds) if np.ndim(o)==1 else o,float); P=p.c.raio(O,ds,off,mx=mx); N=p.c.normal(P); V,F=fita(P,N,[L]*len(P) if np.ndim(L)==1 else L,larg,esp,fecha); p.poe(V,F,cl,W); return P,N
def pingente(p,q,W=None,cl='barra',k=1.): V,F=tubo([q,q-A(0,0,.018*k),q-A(0,0,.030*k),q-A(0,0,.064*k)],[.006*k,.011*k,.009*k,.017*k],6); p.poe(V,F,['metal']*12+[cl]*(len(F)-12),W or pesa(p,q))
def joia(p,q,n,r,W=None,alto=1.2,cl='gema',mb='metal',m=6):
    n=un(n); t=un(np.cross(n,(0,0,1) if abs(n[2])<.9 else (0,1,0))); w=np.cross(t,n); W=W or pesa(p,q); R=lambda T:grade([[q+n*h+(t*S(a)+w*Co(a)*alto)*k*r for a in(TAU*(j+.5)/m for j in range(m))] for h,k in T],1)
    V,F=R(((-.008,1.45),(.007,1.38),(.009,1.02))); p.poe(V,vira(V,F,q-n*.05),mb,W); V,F=R(((.008,1.),(.018,.62))); F.append(tuple(range(m,2*m))); p.poe(V,vira(V,F,q-n*.05),cl,W,[1.]*m+[1.1])
def espinho(p,a,b,r,cl='osso',W=None,n=5,curva=None,ponta=.12):
    a,b=np.asarray(a,float),np.asarray(b,float); m=(a+b)/2 if curva is None else np.asarray(curva,float); k=3 if curva is None else 6; T=np.linspace(0,1,k); P=np.array([a*(1-t)**2+2*m*t*(1-t)+b*t*t for t in T]); V,F=tubo(P,r*(1-T*(1-ponta)),n); p.poe(V,vira(V,F,P.mean(0)) if curva is None else F,cl,W or pesa(p,a),[1.03 if i%2 else .92 for i in range(len(F))])
ESCUDO=((-.72,.86),(0,1),(.72,.86),(.92,.18),(.55,-.55),(0,-1.1),(-.55,-.55),(-.92,.18)); HEXA=((-.8,.6),(0,1),(.8,.6),(.8,-.55),(0,-1),(-.8,-.55)); LOSANGO=((0,1),(.7,0),(0,-1),(-.7,0)); CHAPA=((-.90,.70),(-.62,1),(.62,1),(.90,.70),(.90,-.62),(.50,-1),(-.50,-1),(-.90,-.62)); BOLSO=((-.86,.74),(-.60,.98),(.60,.98),(.86,.74),(1.,-.55),(.70,-1),(-.70,-1),(-1.,-.55)); PONTA=((-.9,1),(.9,1),(.8,-.1),(0,-1),(-.8,-.1))
def eixos(n,up): n=un(n); up=np.asarray(up,float); up=un(up-n*(up@n)); return un(np.cross(up,n)),up,n
def placa(p,o,n,up,w,h,m,mb,f=ESCUDO,e=.02,W=None,b=.76,tom=1.,vinco=1.7,curvo=0.):
    """chapa com moldura chanfrada, miolo erguido e vinco; curvo = as beiradas recuam (abraca o corpo)"""
    o=np.asarray(o,float); s,up,n=eixos(n,up); k=len(f); f=np.array(f)*A(w,h); V=[(x,y,-e*.6) for x,y in f]+[(x,y,e*.55) for x,y in f]+[(x*b,y*b,e) for x,y in f]+[(x*b*.93,y*b*.93,e*.72) for x,y in f]+[(0,h*.05,e*vinco)]; F=[(r*k+j,r*k+(j+1)%k,(r+1)*k+(j+1)%k,(r+1)*k+j) for r in range(3) for j in range(k)]+[(3*k+j,3*k+(j+1)%k,4*k) for j in range(k)]
    V=np.array(V,float); V[:,2]-=curvo*(V[:,0]/w)**2; V=o+V[:,:1]*s+V[:,1:2]*up+V[:,2:]*n; f0=F[k]
    if np.dot(np.cross(V[f0[1]]-V[f0[0]],V[f0[2]]-V[f0[0]]),n)<0: F=[x[::-1] for x in F]
    p.poe(V,F,[mb]*(3*k)+[m]*k,W or pesa(p,o),[tom*.86]*k+[tom]*k+[tom*.9]*k+[tom*(1.05 if i%2 else .95) for i in range(k)]); return s,up,n
def bloco(p,o,n,up,w,h,e,cl,f=BOLSO,W=None,tom=1.,barr=1.10):
    """volume macio de couro: contorno em tres aneis, tampo menor"""
    o=np.asarray(o,float); s,up,n=eixos(n,up); f=np.array(f); k=len(f); R=[[o+s*x*w*q+up*y*h*q+n*e*z for x,y in f] for z,q in((0,.92),(.35,barr),(.78,1.02),(1.,.76))]; V,F=grade(R,1); F.append(tuple(range(3*k,4*k))); F=vira(V,F,np.array(R).mean((0,1))); p.poe(V,F,cl,W or pesa(p,o),[tom*(.94 if i%2 else 1.) for i in range(3*k)]+[tom*1.04])
def alforje(p,o,n,k=1.,cl=('couro','sela','metal'),W=None,up=(0,0,1)):
    """bolsa: corpo bojudo, aba por cima com ponta, correia e fivela"""
    s,up,n=eixos(n,up); W=W or pesa(p,o); bloco(p,o-up*.012*k,n,up,.066*k,.070*k,.062*k,cl[0],W=W); f=((-1.,.55),(-.72,1.),(.72,1.),(1.,.55),(1.,-.05),(.46,-.42),(0,-.62),(-.46,-.42),(-1.,-.05)); bloco(p,o+n*.030*k+up*.012*k,n,up,.072*k,.066*k,.043*k,cl[1],f,W,barr=1.02)
    V,F=caixa6(o+n*.076*k-up*.020*k,s*.011*k,up*.034*k,n*.004); p.poe(V,F,cl[0],W); V,F=caixa6(o+n*.081*k-up*.032*k,s*.017*k,up*.014*k,n*.005); p.poe(V,F,cl[2],W)
def ossinho(p,a,b,r,W=None,cl='osso'):
    """osso com as duas cabecas"""
    a,b=np.asarray(a,float),np.asarray(b,float); d=un(b-a); l=un(np.cross(d,(1,0,.2))); W=W or pesa(p,(a+b)/2); V,F=tubo([a,a*.7+b*.3,a*.3+b*.7,b],[r*1.05,r*.80,r*.80,r*1.05],6); p.poe(V,F,cl,W)
    for q,sg in((a,-1),(b,1)):
        for x in(-1,1): c=q+d*sg*r*.55+l*x*r*.95; V,F=tubo([c-d*r*1.3,c-d*r*.5,c+d*r*.6,c+d*r*1.35],[r*.55,r*1.15,r*1.12,r*.45],6); p.poe(V,F,cl,W,[1.04 if i%2 else .95 for i in range(len(F))])
def rolo(p,o,d,L_,r,cl,ties=(-.55,.55),W=None,tira='couro',pt=None,n=8):
    """rolo de pano ou pergaminho com espiral na ponta e correias"""
    o=np.asarray(o,float); d=un(d); W=W or pesa(p,o); V,F=tubo([o-d*L_,o-d*L_*.94,o+d*L_*.94,o+d*L_],[r*.90,r,r,r*.90],n); p.poe(V,F,cl,W,[1.03 if i%2 else .95 for i in range(len(F))])
    for x in(-1,1): V,F=tubo([o+d*x*L_*.97,o+d*x*(L_+.006)],r*.52,n); p.poe(V,F,pt or tira,W)
    for t in ties: V,F=tubo([o+d*(L_*t-.010),o+d*(L_*t+.010)],r*1.12,n); p.poe(V,F,tira,W)
def saia(p,s,ys,ang,comp,C=('manta','barra'),seg=3,off=.016,orla=.034,bicos=.028,zc=None,flare=.02,fase=0.,vento=1.,tom=1.):
    """pano solto que cai do angulo ang; cada coluna balanca com atraso (p.panos)"""
    zc=zc if zc is not None else G.SELA-.155; n=len(ys); comp=np.broadcast_to(comp,(n,)); T=np.array([p.c.raio((0,y,zc),(s*S(rad(ang)),0,Co(rad(ang))),off)[0] for y in ys]); R=[T]; bi=np.array([bicos if j%2 else 0 for j in range(n)])
    for k in range(1,seg+1): u=k/seg; R.append(T+np.c_[np.full(n,s*flare*u),np.zeros(n),-(comp-orla)*u])
    R.append(T+np.c_[np.full(n,s*(flare+.004)),np.zeros(n),-comp-bi]); V,F=grade(R); f=F[0]
    if np.cross(V[f[1]]-V[f[0]],V[f[2]]-V[f[0]])[0]*s<0: F=[x[::-1] for x in F]
    W={k:np.tile(v,seg+2) for k,v in p.c.pesos(T).items()}; a,b=p.poe(V,F,[C[1] if i==seg else C[0] for i in range(seg+1) for j in range(n-1)],W,[tom*(1. if j%2 else .92) for i in range(seg+1) for j in range(n-1)]); p.panos.append(dict(a=a,b=b,n=n,m=seg+2,s=s,H=float(comp.mean()),fase=fase,vento=vento)); return R
def manta(p,ys,an,desce=9,off=.013,botoes=(),cl=('manta','barra'),seg=None):
    zc=G.SELA-.155; ys=np.array(ys,float); an=np.array(an,float); m=(ys[0]+ys[-1])/2; hw=(ys[-1]-ys[0])/2
    for s in(-1,1):
        def pt(o):
            P=[]
            for y in ys:
                r=[]
                for j,a in enumerate(an): a_=a+(desce*max(0,1-abs(y-m)/hw))*max(0,(j-(len(an)-4))/3); r.append(p.c.raio((0,y,zc),A(s*S(rad(a_)),0,Co(rad(a_))),o)[0])
                P.append(r)
            return np.array(P)
        E_=pt(off); I_=pt(.0005); V,F=grade(E_); a,b=E_.shape[:2]; C=[cl[1] if i in(0,a-2) or j==b-2 else cl[0] for i in range(a-1) for j in range(b-1)]; T=[(1.03 if (i+j)%2 else .96) for i in range(a-1) for j in range(b-1)]
        n=len(V); per=[(0,j) for j in range(b)]+[(i,b-1) for i in range(1,a)]+[(a-1,j) for j in range(b-2,-1,-1)]; V=np.vstack([V,[I_[q] for q in per]]); F+=[(per[k][0]*b+per[k][1],per[k+1][0]*b+per[k+1][1],n+k+1,n+k) for k in range(len(per)-1)]; C+=[cl[1]]*(len(per)-1); T+=[.85]*(len(per)-1)
        f=F[0]
        if np.cross(V[f[1]]-V[f[0]],V[f[2]]-V[f[0]])[2]<0: F=[x[::-1] for x in F]
        p.poe(V,F,C,None,T)
        for y,a_ in botoes:
            q=p.c.raio((0,y,zc),(s*S(rad(a_)),0,Co(rad(a_))),off)[0]; botao(p,q,p.c.normal(q[None])[0],.019)
def botao(p,q,n,r,cl='metal',W=None): n=un(n); t=un(np.cross(n,(0,.1,1))); w=np.cross(n,t); R=[[q+n*h+(t*S(a)+w*Co(a))*x*r for a in(TAU*k/6 for k in range(6))] for h,x in((-.004,1.),(.007,.85),(.011,.34))]; V,F=grade(R,1); F.append(tuple(range(12,18))); p.poe(V,vira(V,F,q-n*.05),cl,W or pesa(p,q))
def sela(p,larg=1.,estribo=1,C=('sela','sela2','metal'),alto=1.,aba=1):
    """assento cavado, dois arcoes com friso, aba, loro e estribo"""
    PE={'peito':1.}; c=p.c; DZ=G.SELA-.765; zc=G.SELA-.155; z=lambda v:v+DZ+(max(0,v-.80)*(alto-1)); st=[(-.168,z(.836),.034,.050),(-.150,z(.842),.040,.066),(-.118,z(.800),.050,.082),(-.060,z(.770),.066,.098),(.010,z(.768),.078,.110),(.066,z(.792),.084,.116),(.100,z(.838),.082,.118),(.118,z(.846),.074,.112)]; esx=lambda y,zz,s,o=.0:c.raio((0,y,zz),(s,0,0),o)[0]
    for s in(-1,1):
        R=[]
        for y,zz,w0,w1 in st: e=c.raio((0,y,zc),(s*.80,0,.60),.026)[0]; w0*=larg; w1*=larg; R.append([(0,y,zz-.006),(s*w0*.6,y,zz),(s*w0,y,zz-.004),(s*w1,y,(zz-.004+e[2])/2+.012),e])
        V,F=grade(R); Cc=[C[0] if j<2 else C[1] if i in(0,1,5,6) else C[0] for i in range(7) for j in range(4)]; T=[1.06 if j<2 and 2<=i<=4 else 1. for i in range(7) for j in range(4)]; n=len(V); V=np.vstack([V,[(0,-.160,z(.70))],[(0,.112,z(.70))]]); F+=[(j,j+1,n) for j in range(4)]+[(35+j,35+j+1,n+1) for j in range(4)]; Cc+=[C[1]]*8; T+=[.9]*8; F=vira(V,F,A(0,-.03,z(.70))); p.poe(V,F,Cc,PE,T)
        for i in(0,7): q=np.array(R[i],float)[:4]+A(0,-.003 if i==0 else .003,.004); V,F=tubo(q,[.0092,.0092,.0092,.007],5); p.poe(V,F,C[2],PE)
        ya=[(-.135,z(.625)),(-.112,z(.535)),(-.045,z(.495)),(.035,z(.515)),(.072,z(.605))]; top=[(-.150,z(.755)),(-.112,z(.745)),(-.04,z(.735)),(.035,z(.735)),(.092,z(.755))]
        if aba:
            R=[[esx(y0*(1-t)+y1*t,z0*(1-t)+z1*t,s,.026 if t<1 else .022) for (y0,z0),(y1,z1) in zip(top,ya)] for t in(0,.5,1)]; R.append([esx(y,zz,s,.008) for y,zz in ya]); V,F=grade(R); F=vira(V,F,A(0,-.03,z(.62))); p.poe(V,F,[C[0]]*8+[C[1]]*4,PE,[1.]*4+[.94]*4+[.9]*4)
        if estribo:
            a0=esx(-.045,z(.68),s,.033); a1=esx(-.050,z(.57),s,.033); a2=A(s*(abs(a1[0])+.006),-.052,z(.492)); P=[a0,a1,a2]; V,F=fita(P,[(s,0,0)]*3,[(0,1,0)]*3,.024,.006); p.poe(V,F,'couro',PE); V,F=caixa6(a1+A(s*.006,0,.035),(.005,0,0),(0,.017,0),(0,0,.013)); p.poe(V,F,'metal',PE)
            e=a2-A(0,0,.002); R=[e+A(s*.004,y,zz) for y,zz in((0,.0),(-.030,-.024),(-.036,-.064),(.0,-.070),(.036,-.064),(.030,-.024))]; V,F=tubo(R,.0085,5,1); p.poe(V,F,'metal',PE); V,F=caixa6(e+A(s*.004,0,-.070),(.022,0,0),(0,.034,0),(0,0,.007)); p.poe(V,F,'metal',PE)
def cilha(p,y,larg=.042,cl='couro',a0=94): anel_c(p,(0,y,G.SELA-.155),[A(S(rad(a)),0,Co(rad(a))) for a in np.linspace(a0,360-a0,13)],A(0,1,0),larg,cl,.008)
def peitoral(p,z0,cai,larg=.070,cl=('barra','couro'),fiv=(2,4,5),desce=1,y0=-.215,recuo=.03):
    fi=np.linspace(0,1,8)
    for s in(-1,1):
        O=[(0,y0-recuo*u,z0-cai*sm(u*1.05)) for u in fi]; D=[(s*S(rad(88*(1-u))),-Co(rad(88*(1-u))),0) if u<1 else (0,-1,0) for u in fi]; P=p.c.raio(O,D,.0,mx=.42); N=p.c.normal(P); N[-1]=A(0,-1,.1); V,F=fita(P,N,[(0,0,1)]*8,larg,.008); p.poe(V,F,cl[0],None); V,F=fita(P,N,[(0,0,1)]*8,larg*.63,.013); p.poe(V,F,cl[1],None)
        for i in fiv: t=un(np.cross(N[i],(0,0,1))); w=np.cross(t,N[i]); V,F=caixa6(P[i]+N[i]*.012,t*.013,w*larg*.25,N[i]*.004); p.poe(V,F,'metal',None)
    return P[-1]+N[-1]*.012,N[-1]
def cabecada(p,af,b0,cam,redea,larg=.020,nx=.12,cl='couro',argola=1,meia=0):
    """focinheira em a=af, faceira pelos pontos cam ate a nuca, argola e redea ate o arcao"""
    h=G.K; vo=np.linspace(0,360,12,endpoint=False) if not meia else np.linspace(-meia,meia,9); R=[noface(p,(0,af,b0),(S(rad(a))*nx,af,b0+Co(rad(a))*nx)) for a in vo]; V,F=fita([r[0] for r in R],[r[1] for r in R],[h.FW]*len(vo),larg,.006,0 if meia else 1); p.poe(V,F,cl,K1)
    for s in(-1,1):
        P=[noface(p,(0,a,b),(s*.2,a,b)) for a,b in((af,b0),*cam)]; n=len(P); V,F=fita([r[0] for r in P],[r[1] for r in P],[h.UP]*n,larg*.9,.006); p.poe(V,F,cl,K1); q,nn=P[0]; R=[q+nn*.006-h.UP*.010+(h.FW*S(a)+h.UP*Co(a))*.017 for a in(TAU*k/8 for k in range(8))]
        if argola: V,F=tubo(R,.0052,4,1); p.poe(V,F,'metal',K1)
        q2,n2=P[2]; V,F=caixa6(q2+n2*.007,h.FW*.011,np.cross(h.FW,n2)*.012,n2*.004); p.poe(V,F,'metal',K1); DZ=G.SELA-.765
        P=[q+A(s*.008,.012,-.004)]
        for y,zz,o in redea: P.append(p.c.raio((0,y,zz),(s,0,0),o)[0] if p.c.campo(A((0,y,zz)))[0]<0 else A(s*(.10+o),y,zz))
        P+=[A(s*.080,-.225,.835+DZ),A(s*.030,-.166,.850+DZ)]; P=np.array(P); n=len(P); V,F=fita(P,np.tile(A(s,0,.15),(n,1)),[(0,-.3,1)]*n,.016,.005); u=np.repeat(np.linspace(0,1,n),4); w0=np.clip(1-u*1.9,0,1); wp=np.clip((u-.45)/.5,0,1); wn=1-w0-wp; p.poe(V,F,cl,{'cabeca':w0,'pesc2':wn*.5,'pesc1':wn*.5,'peito':wp})
# ---------------------------------------------------------------- cauda: Q = (t ao longo, x, y) em volta de uma linha que ondula
def cauda(p,r,cores,aneis,n=8):
    """miolo r(t), cores(i,j) por face, aneis = [dict(t0,t1,m,w,r0,r1,cl,fase)] de mechas"""
    LC,C0=G.LC,G.CAU0; TT=np.linspace(0,1,13); R=[[C0+A(S(a)*r(t),Co(a)*r(t),-LC*t) for a in(TAU*(j+.5)/n for j in range(n))] for t in TT]; V,F=grade(R,1); F+=[tuple(range(n)),tuple(12*n+j for j in range(n))]; F=[f if np.dot(np.cross(V[f[1]]-V[f[0]],V[f[2]]-V[f[0]]),V[list(f)].mean(0)-A(C0[0],C0[1],V[list(f)].mean(0)[2]) if i<12*n else (A(0,0,1) if i==12*n else A(0,0,-1)))>0 else f[::-1] for i,f in enumerate(F)]
    a,b=p.poe(V,F,[cores(i//n,i%n) for i in range(12*n)]+[cores(0,0),cores(11,0)],{'cauda':1.}); p.cau=dict(mio=(a,b),mec=[])
    for c,an in enumerate(aneis):
        for i in range(an['m']):
            a_=TAU*(i+an.get('fase',.5*(c%2)))/an['m']+an.get('jit',.0)*S(i*7.3+c); ns=6; u=np.linspace(0,1,ns); l=1+.12*S(i*5.1+c*2); t=an['t0']+(an['t1']*l-an['t0'])*u; pr=np.interp(u,(0,.25,.6,.85,1),(.55,1.,1.08,1.,.82))*(an['r0']+(an['r1']-an['r0'])*u); Q=np.stack([t,S(a_)*pr,Co(a_)*pr],1); Kk,F=mecha(an['w'],an.get('e',.022),ns,(.7,1.,1.08,.96,.62,.06),0); P=C0+np.stack([Q[:,1],Q[:,2],-LC*Q[:,0]],1); l_=A(Co(a_),-S(a_),0); d=A(S(a_),Co(a_),0); V=veste(Kk,P,np.tile(l_,(ns,1)),np.tile(d,(ns,1))); f=F[5]
            if np.dot(np.cross(V[f[1]]-V[f[0]],V[f[2]]-V[f[0]]),d)<0: F=[x[::-1] for x in F]
            cl=an['cl']; cl=cl(i,Co(a_)) if callable(cl) else cl[i%len(cl)]; a,b=p.poe(V,F,cl,{'cauda':1.},[1.,.95,1.04][i%3]); p.cau['mec'].append(dict(a=a,b=b,K=Kk,Q=Q,l=l_,d=d))
# ================================================================= MOVIMENTO
VEL=1.64
def altura(f,mo): return .05*S(f*TAU) if mo=='voa' else .035*S(f*TAU*2+.6)+.01 if mo=='corre' else .011*S(f*TAU)
def per(ch,p):
    from scipy.interpolate import PchipInterpolator
    k=np.array(ch,float); k=np.vstack([k[-2:]-np.r_[1,np.zeros(k.shape[1]-1)],k,k[:2]+np.r_[1,np.zeros(k.shape[1]-1)]]); return PchipInterpolator(k[:,0],k[:,1:])(p)
_TR={}
def trilha(p,D,tr):
    """pivo do dedo: y relativo ao meio do passo, z, palma (graus, + = calcanhar sobe), dedo, abre"""
    A2=VEL*D/2; f0=G.rola[tr]*D; am=G.sai[tr]
    if p<D: a=0 if p<f0 else am*sm((p-f0)/(D-f0)); return ('chao',-A2+VEL*p,0.,a,0.,1.)
    s=(p-D)/(1-D)
    if tr not in _TR:
        from scipy.interpolate import CubicSpline
        k=np.array(G.ar[tr](A2),float); ld=1-D; v=G.arv[tr]; _TR[tr]=CubicSpline(k[:,0],k[:,1:],bc_type=((1,A(VEL*ld,*v[0])),(1,A(VEL*ld,*v[1]))))
    v=_TR[tr](s); return ('ar',v[0],max(0.,v[1]),v[2],v[3],0.)
def ang(a,b,c): u,v=A(*a)-A(*b),A(*c)-A(*b); return math.degrees(math.acos(np.clip(u@v/np.linalg.norm(u)/np.linalg.norm(v),-1,1)))
yz=lambda M,p:(M@np.r_[0,p[0],p[1],1])[1:3]
def pronto():
    """contas que dependem das medidas do bicho"""
    d=lambda J,a,b:float(np.linalg.norm(A(*J[a])-A(*J[b]))); T,F=G.TR,G.FR; G.AT=(ang(T['qua'],T['sol'],T['jar']),ang(T['sol'],T['jar'],T['bol'])); G.LT=[d(T,a,b) for a,b in(('qua','sol'),('sol','jar'),('jar','bol'))]; G.LF=[d(F,a,b) for a,b in(('omb','cot'),('cot','joe'),('joe','bol'))]
def pe(tri,cen,J,pn): _,y,z,a,d,_a=tri; q=A(cen+y,z); C_=tr((0,q[0],q[1]))@rx(a)@tr((0,-pn[0],-pn[1])); D_=tr((0,q[0],q[1]))@rx(d)@tr((0,-pn[0],-pn[1])); return C_,D_,yz(C_,J['bol'])
def abre(M,kx,zq): Sh=np.eye(4); Sh[0,2]=-kx/zq; Sh[0,3]=kx; return Sh@M
def pose(f,mo):
    voa=mo=='voa'; c=mo=='corre'; b=G.altura(f,mo) if hasattr(G,'altura') else altura(f,mo); w=TAU*f; B={}; inf={}; t=G.tronco(f,mo); FR,TR,XF,XT,PF,PT,PESC=G.FR,G.TR,G.XF,G.XT,G.PF,G.PT,G.PESC; LF,LT=G.LF,G.LT; YS,SELA=G.YS,G.SELA; pit,gar=t['pit'],t['gar']
    B['peito']=tr((0,0,b))@em((0,YS,SELA),rx(-pit)@ry(t.get('rol',0))); lo,ga=G.LOM; B['lombo']=B['peito']@em((0,*lo),rx(gar*.45)@rz(t.get('tor',0)*.5)); B['garupa']=B['lombo']@em((0,*ga),rx(gar*.55)@rz(t.get('tor',0)*.5)@ry(t.get('anc',0)))
    n1,n2,cb=t['pesc']; B['pesc1']=B['peito']@em((0,PESC[0][0]-.02,PESC[0][1]+.02),rx(n1)@ry(-t.get('rol',0)*.6)); B['pesc2']=B['pesc1']@em((0,PESC[2][0],PESC[2][1]),rx(n2)); B['cabeca']=B['pesc2']@em((0,PESC[3][0],PESC[3][1]),rx(cb)@rz(t.get('vira',0)))
    for s,L in((1,'E'),(-1,'D')): B['orelha'+L]=B['cabeca']@em(G.ORE(s),G.orelha(f,c,s)); B['ponta'+L]=B['orelha'+L]@em(G.ORP(s),G.ponta(f,c,s)) if hasattr(G,'ORP') else B['orelha'+L]
    for s,L in((1,'E'),(-1,'D')):
        if c: t0,D=G.APOIO['F'+L]; p=(f-t0)%1; tri=trilha(p,D,0); ld=1-D; dob,es,dy,dz=per(G.braco(D,ld),p); ap_=p<D; cen=G.CEN[0]
        elif voa: tri=G.voaF(f,s); dob,es,dy,dz=G.voaB(f,s); ap_=0; p=0; cen=0
        else: tri=('chao',G.PARA['F'+L],0.,0,0,1.); dob,es,dy,dz=G.dob0,0,0,0; ap_=1; p=0; cen=PF[0]
        C_,D_,bol=pe(tri,cen,FR,PF); E=B['peito']@tr((0,dy,dz))@em((0,*FR['esc']),rx(-es)); B['escap'+L]=E; om=yz(E,FR['omb']); dob=max(1.5,float(dob)); l2=math.sqrt(LF[1]**2+LF[2]**2+2*LF[1]*LF[2]*Co(rad(dob))); co,falta=dois(om,bol,LF[0],l2,1); v=bol-co; v=v/np.linalg.norm(v)*l2; h=math.atan2(LF[2]*S(rad(dob)),LF[1]+LF[2]*Co(rad(dob))); u=v/l2; n=A(-u[1],u[0]); n=n if n[0]<0 else -n; jo=co+(u*Co(h)+n*S(h))*LF[1]
        B['umero'+L]=liga(FR['omb'],FR['cot'],om,co); B['antebr'+L]=liga(FR['cot'],FR['joe'],co,jo); B['canela'+L]=liga(FR['joe'],FR['bol'],jo,bol); X=lambda x:tr((s*x,0,0))@np.diag([1+(.10*tri[5] if c else .05),1,1,1])@tr((-s*x,0,0)); B['pataf'+L]=C_@X(XF); B['dedof'+L]=D_@X(XF); inf['F'+L]=dict(p=[om,co,jo,bol],falta=falta,ap=ap_,fase=p,tri=tri); kx=G.abref if c else 0
        for k in('antebr','canela','pataf','dedof'): B[k+L]=abre(B[k+L],s*kx,.40)
        if c: t0,D=G.APOIO['T'+L]; p=(f-t0)%1; tri=trilha(p,D,1); ap_=p<D; ld=1-D; kx=float(per(G.abret(D,ld),p)[0]); cen=G.CEN[1]
        elif voa: tri=G.voaT(f,s); ap_=0; p=0; kx=G.voak; cen=0
        else: tri=('chao',G.PARA['T'+L],0.,0,0,1.); ap_=1; p=0; kx=0; cen=PT[0]
        C_,D_,bol=pe(tri,cen,TR,PT); q=yz(B['garupa'],TR['qua']); P,falta=tres(q,bol,LT,G.AT,G.kjar,mx=172); D_=C_ if getattr(G,'CASCOT',0) else D_; B['coxa'+L]=liga(TR['qua'],TR['sol'],P[0],P[1]); B['gaskin'+L]=liga(TR['sol'],TR['jar'],P[1],P[2]); B['metat'+L]=liga(TR['jar'],TR['bol'],P[2],bol); B['patat'+L]=C_@X(XT); B['dedot'+L]=D_@X(XT); inf['T'+L]=dict(p=[*P[:3],bol],falta=falta,ap=ap_,fase=p,tri=tri)
        for k in('coxa','gaskin','metat','patat','dedot'): B[k+L]=abre(B[k+L],s*kx,.56)
    B={k:np.diag([G.LARGO,1,1,1.])@v for k,v in B.items()}; B['cauda']=B['garupa']; B['_resp']=t.get('resp',1.); return B,inf
def _cauda(p,B,V,V0,w,c,T):
    LC,C0=G.LC,G.CAU0; r=T(B['garupa'],C0[None])[0]; n0=33; n=48; P=[r]; l=LC/(n0-1); pg=math.degrees(math.atan2(B['garupa'][2,1],B['garupa'][1,1]))
    for k in range(n): el,az=G.rabo(k/(n0-1),w,c,pg); P.append(P[-1]+l*A(S(rad(az)),Co(rad(az))*Co(rad(el)),S(rad(el))))
    P=np.array(P); D=np.gradient(P,axis=0); D/=np.linalg.norm(D,axis=1,keepdims=True); X=A(1,0,0)-D*D[:,:1]; X/=np.linalg.norm(X,axis=1,keepdims=True); Y=np.cross(X,D)
    if np.dot(np.cross(X[0],Y[0]),-D[0])<0: Y=-Y
    def em_(t): i=np.clip(np.asarray(t)*(n0-1),0,n-.01); j=i.astype(int); h=(i-j)[:,None]; q=lambda Z:Z[j]*(1-h)+Z[np.minimum(j+1,n)]*h; return q(P),q(X),q(Y)
    a,b=p.cau['mio']; v=V0[a:b]-C0; o,x_,y_=em_(-v[:,2]/LC); V[a:b]=o+x_*v[:,:1]+y_*v[:,1:2]
    for m in p.cau['mec']: Q=m['Q']; pu=1+.07*S(w*2-3*Q[-1,0])*(1 if c else 0); o,x_,y_=em_(Q[:,0]); V[m['a']:m['b']]=veste(m['K'],o+x_*Q[:,1:2]*pu+y_*Q[:,2:3]*pu,x_*m['l'][0]+y_*m['l'][1],x_*m['d'][0]+y_*m['d'][1])
def quadro(p,f,mo):
    B,inf=G.pose(f,mo); c=mo in('corre','voa'); w=TAU*f; nb=p.nb; H=np.c_[p.V[:nb],np.ones(nb)]; V=np.zeros((nb,3)); V0=p.V[:nb]
    for j,k in enumerate(p.ossos):
        m=p.M[:nb,j]>1e-5
        if m.any(): V[m]+=p.M[:nb][m,j:j+1]*(H[m]@B[k][:3].T)
    iy=p.ossos.index('peito'); g=p.M[:nb,iy]*np.exp(-((V0[:,1]+.02)/.17)**2)*np.clip((V0[:,2]-.30)/.08,0,1)*(V0[:,2]<G.SELA-.03); V[:,0]*=1+g*(B['_resp']-1)
    if hasattr(G,'gordura'): V+=G.gordura(p,V0,f,c)
    T=lambda M,P:np.c_[P,np.ones(len(P))]@M[:3].T
    for m in p.mec:
        P0=m['P']; u=np.linspace(0,1,len(P0)); W=p.M[m['a']]; M=sum(W[j]*B[k] for j,k in enumerate(p.ossos) if W[j]>1e-4); Q=T(M,P0); Lt=m['L']@M[:3,:3].T; N=m['N']@M[:3,:3].T; k=(u**1.4*m['lon']*m['mole'])[:,None]; at=w-1.3*u-m['fase']
        if hasattr(G,'gordura'): Q=Q+G.gordura(p,P0,f,c)
        if c: Q+=k*(A(0,.50,.16)+N*(.22+.40*np.sin(2*at)[:,None])+A(0,.16,.22)*np.sin(at)[:,None]+m['ba']*(A(0,.55,.35)+A(0,.10,.30)*np.sin(2*at-.6)[:,None]))
        else: Q+=k*(N*(.12*np.sin(at)[:,None])+A(.10,.0,0)*np.sin(at+.8)[:,None])
        d=np.diff(Q,axis=0); l=np.linalg.norm(np.diff(P0,axis=0),axis=1); d*=(l/np.maximum(np.linalg.norm(d,axis=1),1e-9))[:,None]; Q=np.vstack([Q[:1],Q[:1]+np.cumsum(d,0)]); V[m['a']:m['b']]=veste(m['K'],Q,Lt,N)
    for m in p.panos:      # pano solto: abre, vai para tras e a barra chega atrasada
        q=V[m['a']:m['b']].reshape(m['m'],m['n'],3); u=np.linspace(0,1,m['m'])[:,None]; j=np.arange(m['n'])[None]; at=w*(2 if c else 1)-1.6*u-.55*j-m['fase']; k=u*m['H']*m['vento']; q[...,0]+=m['s']*k*((.10+.16*np.sin(at)) if c else .04*np.sin(at)); q[...,1]+=k*(.26+.08*np.sin(at-.7) if c else .02*np.sin(at)); q[...,2]+=k*((.07+.05*np.sin(at)) if c else 0); V[m['a']:m['b']]=q.reshape(-1,3)
    if hasattr(p,'cau'): _cauda(p,B,V,V0,w,c,T)
    p.agora=V
    for a_,b_,fn in p.vivos: V[a_:b_]=fn(B,f,mo)
    pe_=p.M[:nb,[j for j,k in enumerate(p.ossos) if k[:4] in('pata','dedo','casc')]].sum(1)>.3; V[pe_,2]=np.maximum(V[pe_,2],0)
    abre_pano(p,V); return p.enche(V),B,inf
def lista(n=8): return [((i+.25)/n,'corre') for i in range(n)]+[(0,'para'),(.25,'para'),(.75,'para')]
def corpo(p_cls,vol,tris,det,cache,cor=('pelo',),sig=.46):
    c=Corpo(vol); V,F=c.malha(.0072,tris,det,sig=sig,it=22,cache=cache); p=p_cls(c); g=np.random.default_rng(5); V=np.array(V); V[:,2]=np.maximum(V[:,2],0); F=[tuple(f) for f in F]; nf=len(F); p.poe(V,F,['pelo']*nf,None,[1+.030*(g.random()-.5)*2 for _ in F]); p.bvh=BVHTree.FromPolygons([tuple(v) for v in V],F); p.nm=len(V); p.mec=[]; p.panos=[]; return p,nf

G.pose=pose
# ---------------------------------------------------------------- pecas novas
def galho(p,P,w,e,cl,W=None,plano=(1,0,0),n=6,tom=(1.05,.93),fecha=1):
    """haste de galhada: secao de n lados, larga w no 'plano' e grossa e na outra direcao; P linha, w/e por ponto; cl nome ou lista por segmento"""
    P=np.asarray(P,float); m=len(P); w=np.broadcast_to(w,(m,)); e=np.broadcast_to(e,(m,)); D=np.gradient(P,axis=0); D/=np.linalg.norm(D,axis=1,keepdims=True); R=[]; X=np.asarray(plano,float)
    for i in range(m): X=un(X-D[i]*(X@D[i])); Y=np.cross(D[i],X); R.append([P[i]+X*Co(a)*w[i]+Y*S(a)*e[i] for a in(TAU*k/n for k in range(n))])
    V,F=grade(R,1); F+=[tuple(range(n))[::-1],tuple((m-1)*n+k for k in range(n))]; F=[f for f in F]; c=[cl]*(m-1) if isinstance(cl,str) else list(cl); C=[c[i] for i in range(m-1) for _ in range(n)]+[c[0],c[-1]]
    f=F[0]; q=V[list(f)].mean(0)-P[:2].mean(0)
    if np.dot(np.cross(V[f[1]]-V[f[0]],V[f[2]]-V[f[0]]),q)<0: F=[x[::-1] for x in F]
    p.poe(V,F,C,W or K1,[tom[k%2] for i in range(m-1) for k in range(n)]+[1.,1.])
def bez(a,b,c,n=5): t=np.linspace(0,1,n)[:,None]; a,b,c=[np.asarray(v,float) for v in(a,b,c)]; return a*(1-t)**2+2*b*t*(1-t)+c*t*t
def folha(p,o,d,n,l,w,cl,W=None,arco=.25,tom=1.):
    """folha com nervura: duas aguas e ponta; d = direcao, n = para fora"""
    o=np.asarray(o,float); d=un(d); n=un(np.asarray(n,float)-d*(np.asarray(n,float)@d)); s=np.cross(d,n); V=[]
    for t,k,h in((0,.18,0),(.22,.80,.06),(.52,1.,.10),(.80,.60,.04)): c=o+d*l*t+n*l*(h-arco*t*t); V+=[c-s*w*k-n*w*.28,c+n*w*.16,c+s*w*k-n*w*.28]
    V.append(o+d*l-n*l*arco); F=[(3*i+j,3*i+j+1,3*i+j+4,3*i+j+3) for i in range(3) for j in(0,1)]+[(9,10,12),(10,11,12)]; V=np.array(V); f=F[0]
    if np.dot(np.cross(V[f[1]]-V[f[0]],V[f[2]]-V[f[0]]),n)<0: F=[x[::-1] for x in F]
    p.poe(V,F,cl,W or pesa(p,o),[tom*(1.06 if i%2 else .92) for i in range(8)])
def flor(p,o,n,r=.034,cl='flor',mi='metal',W=None,pt=5,gira=0.):
    """flor facetada: petalas em telhado e miolo erguido"""
    o=np.asarray(o,float); n=un(n); u=un(np.cross(n,(0,0,1) if abs(n[2])<.9 else (0,1,0))); v=np.cross(n,u); W=W or pesa(p,o)
    for k in range(pt):
        a=TAU*k/pt+gira; d=u*S(a)+v*Co(a); s=np.cross(n,d); q=[o+n*.004,o+d*r*.55-s*r*.40+n*r*.18,o+d*r*.62+n*r*.42,o+d*r*.55+s*r*.40+n*r*.18,o+d*r*1.05-s*r*.20+n*r*.30,o+d*r*1.12+n*r*.44,o+d*r*1.05+s*r*.20+n*r*.30]; F=[(0,1,2),(0,2,3),(1,4,5,2),(2,5,6,3)]; q=np.array(q); f=F[0]
        if np.dot(np.cross(q[f[1]]-q[f[0]],q[f[2]]-q[f[0]]),n)<0: F=[x[::-1] for x in F]
        p.poe(q,F,cl,W,[1.05,.94,1.08,.97])
    R=[[o+n*h*r+(u*S(a)+v*Co(a))*x*r for a in(TAU*(k+.5)/5 for k in range(5))] for h,x in((.05,.30),(.34,.26))]; V,F=grade(R,1); F.append(tuple(range(5,10))); p.poe(V,vira(V,F,o-n*.02),mi,W)

def abre_pano(p,V):
    """manta e saiote abrem quando a coxa ou o cotovelo passa por baixo: nunca furam"""
    R=[(a,b,.012) for a,b in getattr(p,'capas',[])]+[(m['a'],m['b'],.014) for m in p.panos]
    if not R: return
    from scipy.spatial import cKDTree
    if not hasattr(p,'_pern'): p._pern=np.where(p.M[:p.nm,[j for j,k in enumerate(p.ossos) if k[:-1] in('coxa','gaskin','umero','antebr','escap')]].sum(1)>.25)[0]
    C=V[p._pern]; T={s:cKDTree(C[C[:,0]*s>0][:,1:3]) for s in(-1,1)}; X={s:np.abs(C[C[:,0]*s>0][:,0]) for s in(-1,1)}
    for a,b,fo in R:
        Q=V[a:b]; q=np.abs(Q[:,0]); n=q.copy()
        for i in np.where(q>.085)[0]:
            s=1 if Q[i,0]>0 else -1; h=T[s].query_ball_point(Q[i,1:3],.050)
            if h: d=np.linalg.norm(T[s].data[h]-Q[i,1:3],axis=1); n[i]=max(q[i],(X[s][h]-d*1.1).max()+fo+.008)
        V[a:b,0]=np.sign(Q[:,0])*np.minimum(n,q+.055)

# ---------------------------------------------------------------- membro em 3D (lagarto e braco do raptor)
class Cano:
    """volume ao longo de uma linha no espaco: estacoes (x,y,z, raio no plano da dobra, raio de lado); ossos como no Loft"""
    def __init__(s,est,ossos,k=.02,pot=2.3,cap=.5,n=4,tau=1.,ref=(0,0,1)):
        s.S,s.T=curva(est,n); s.S[:,3:5]=np.maximum(s.S[:,3:5],.004); s.ossos=ossos; s.k=k; s.p=pot; s.cap=cap; s.tira=0; s.tau=tau; D=np.gradient(s.S[:,:3],axis=0); D/=np.linalg.norm(D,axis=1,keepdims=True); r=A(*ref); N=r-D*(D@r)[:,None]; N/=np.maximum(np.linalg.norm(N,axis=1,keepdims=True),1e-6); s.D=D; s.N=N; s.B=np.cross(D,N); m=s.S[:,3:5].max(); s.lo=s.S[:,:3].min(0)-m; s.hi=s.S[:,:3].max(0)+m
    def acha(s,P):
        B=np.full(len(P),9e9); T=np.zeros(len(P)); I=np.zeros(len(P),int)
        for i in range(len(s.S)-1): a=s.S[i,:3]; ab=s.S[i+1,:3]-a; h=np.clip((P-a)@ab/(ab@ab),0,1); q=((P-a-h[:,None]*ab)**2).sum(1); m=q<B; B[m]=q[m]; T[m]=h[m]; I[m]=i
        return I,T
    def __call__(s,P):
        I,h=s.acha(P); h=h[:,None]; L=s.S[I]*(1-h)+s.S[I+1]*h; q=P-L[:,:3]; N=s.N[I]*(1-h)+s.N[I+1]*h; B=s.B[I]*(1-h)+s.B[I+1]*h; D=s.D[I]*(1-h)+s.D[I+1]*h; u,v,a=(q*N).sum(1),(q*B).sum(1),(q*D).sum(1); c=s.cap*np.minimum(L[:,3],L[:,4]); k=((np.abs(u)/L[:,3])**s.p+(np.abs(v)/L[:,4])**s.p+(np.abs(a)/c)**s.p)**(1/s.p); n=np.sqrt(u*u+v*v+a*a); return np.where(k>1e-3,n*(1-1/np.maximum(k,1e-3)),-np.minimum(L[:,3],L[:,4]))
    def w(s,P):
        I,h=s.acha(P); t=s.T[I]+h*(s.T[I+1]-s.T[I]); r={s.ossos[0]:np.ones(len(P))}
        for q,l,n in s.ossos[1:]: b=sm((t-q)/l+.5); r={m:v*(1-b) for m,v in r.items()}; r[n]=r.get(n,0)+b
        return r
def ik3(a,c,l1,l2,polo):
    """cotovelo/joelho no espaco, dobrado para o lado do 'polo'"""
    v=c-a; D=np.linalg.norm(v); D2=min(D,(l1+l2)*.998); u=v/D; n=un(polo-u*(polo@u)); k=np.clip((l1*l1+D2*D2-l2*l2)/(2*l1*D2),-1,1); return a+u*l1*k+n*l1*math.sqrt(1-k*k),max(0,D-D2)
def osso3(a,b,n,A_,B_,N_):
    """matriz que leva o segmento a-b (com a direcao n de referencia) para A_-B_ (N_)"""
    def q(p,r,m): x=un(r-p); z=un(np.cross(x,m)); return np.stack([x,np.cross(z,x),z],1)
    M=np.eye(4); M[:3,:3]=q(A_,B_,N_)@q(a,b,n).T; return tr(A_)@M@tr(-np.asarray(a,float))
def poe_w(p,V,F,cl,Ws,tom=1.):
    """pecas com um peso por vertice: Ws = lista de dict"""
    ks={k for w in Ws for k in w}; p.poe(V,F,cl,{k:np.array([w.get(k,0.) for w in Ws]) for k in ks},tom)
def escama(p,q,n,d,l,w,h,cl,W=None,tom=1.):
    """placa de escama com quilha: losango alongado, alto atras"""
    q=np.asarray(q,float); n=un(n); d=un(np.asarray(d,float)-n*(np.asarray(d,float)@n)); s=np.cross(n,d); V=np.array([q-d*l*.5-n*.006,q+s*w*.5-n*.006-d*l*.05,q+d*l*.5-n*.004,q-s*w*.5-n*.006-d*l*.05,q+d*l*.16+n*h]); p.poe(V,vira(V,[(0,1,4),(1,2,4),(2,3,4),(3,0,4)],q-n*.03),cl,W or pesa(p,q),[tom*1.05,tom*.90,tom*.96,tom*1.08])
def leque(p,L,cl,nerv,Wf,esp=.010,faixas=(0,.38,.80,1.),recorte=.86,prega=.018,ponta=1.07):
    """membrana plissada entre nervuras: L = [(raiz, ponta, normal)]; cl = cor por faixa; Wf(ponto da raiz, fracao 0..1 ao longo do leque) -> pesos"""
    m=len(L); R=[];Ws=[]
    for i in range(2*m-1):
        j=i//2
        if i%2==0: a,b,n=L[j]; q=[a+(b-a)*t for t in faixas]
        else: a=(L[j][0]+L[j+1][0])/2; b=(L[j][1]+L[j+1][1])/2; n=un(L[j][2]+L[j+1][2]); b=a+(b-a)*recorte; q=[a+(b-a)*t-n*prega*math.sin(math.pi*min(1,t*.75+.1)) for t in faixas]
        R.append(q); Ws+=[Wf(a,i/(2*m-2))]*len(faixas)
    V,F=grade(R); k=len(faixas)-1; poe_w(p,V,F,[cl[j] for i in range(2*m-2) for j in range(k)],Ws,[1.07 if i%2 else .90 for i in range(2*m-2) for j in range(k)])
    for i,(a,b,n) in enumerate(L): V,F=tubo([a,a*.45+b*.55+n*.004,a+(b-a)*ponta],[esp,esp*.72,esp*.18],5); poe_w(p,V,F,nerv,[Wf(a,i/(m-1))]*len(V),[1.04 if x%2 else .94 for x in range(len(F))])
