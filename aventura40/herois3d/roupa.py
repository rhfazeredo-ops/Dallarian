"""Guarda-roupa: tudo que se veste por cima de Gente. Ver exemplos em thrakar.py
 Cortes: passe em Gente(cortes=...) as linhas em que o pano muda (alt(z), braco(x), perna(z)).
 Ossos moles disponiveis (anim.molas): saiaF saiaT saiaE saiaD, tab1 tab2 (tabardo), capa1 capa2 capa3, cab1 cab2 (rabo/trancas), ..."""
from cabeca import *
S,Co=math.sin,math.cos
# ---- cortes do corpo
def alt(z,x=.30): return ((0,0,z),(0,0,1),lambda C:np.abs(C[:,0])<x)
def braco(x): return [((x,0,0),(1,0,0),lambda C:C[:,0]>.1),((-x,0,0),(1,0,0),lambda C:C[:,0]<-.1)]
def perna(z,inc=0.): return ((0,0,z),(0,S(rad(inc)),Co(rad(inc))),lambda C:np.abs(C[:,0])<.30)
def decote(z,c): return ((0,-.1,z),(0,-c,1),lambda C:(C[:,1]<0)&(np.abs(C[:,0])<.2))
# ---- aneis e cintos
def centro(g,z):
    """centro do tronco na altura z"""
    J=g.J; return A(0,float(np.interp(z,[J['pelvis'][2]-.1,J['spine_01'][2],J['spine_03'][2],J['neck_01'][2]],[.015,.008,.008,.012])),z)
def volta(g,o,d,larg,cl,esp=.010,off=.004,n=16,W=None,ang=None,inc=0.,mx=.45,tom=1.,uni=None):
    """faixa em volta de um eixo d passando por o (cinto, pulseira, barra). ang=(a0,a1) graus para meia volta; inc levanta um lado. uni = direcao do angulo 0"""
    d=un(d); x=un(np.cross(d,uni)) if uni is not None else (un(A(1,0,0)-d*d[0]) if abs(d[0])<.8 else un(A(0,-1,0)+d*d[1])); y=np.cross(d,x); a0,a1=ang or (0,360); T=np.radians(np.linspace(a0,a1,n+1)); T=T[:-1] if ang is None else T; D=[x*Co(t)+y*S(t) for t in T]; P=g.c.raio(np.array([A(*o)+d*inc*S(t) for t in T]),D,off,mx=mx); V,F=fita(P,D,[d]*len(D),larg,esp,fecha=ang is None); g.poe(V,F,cl,W,tom); return P,np.array(D)
def cinto(g,z,larg=.055,cl='couro',esp=.012,off=.010,n=20,inc=0.,W=None): return volta(g,centro(g,z),(0,0,1),larg,cl,esp,off,n,W,inc=inc)
def fivela(g,z,w=.036,h=.036,cl='metal',miolo='couro',off=.020,f=CHAPA,x=0.,gema=None):
    o=g.c.raio(centro(g,z)+A(0,0,0),(x*6,-1,0),off)[0]; placa(g,o,(x*3,-1,0),(0,0,1),w,h,miolo,cl,f,.010)
    if gema: joia(g,o+A(0,-.012,0),A(0,-1,0),w*.45,None,1.1,gema,cl)
    return o
def noC(g,o,d,off=0.): return g.c.raio(A(*o),A(*d),off)[0]
def correia(g,pts,larg,cl,esp=.008,off=.008,n=10,W=None,de=None,fecha=0):
    """tira que cruza o corpo: pts = pontos aproximados; cada um e projetado a partir do eixo do tronco"""
    P,_=curva(np.array(pts,float),n); Q=[];N=[]
    for p in P: c=centro(g,p[2]) if de is None else A(*de); d=p-c; d[2]*=.0 if de is None else 1; q=g.c.raio(c,d,off)[0]; Q.append(q); N.append(un(d))
    Q=np.array(Q); d=np.gradient(Q,axis=0); V,F=fita(Q,N,np.cross(np.array(N),d),larg,esp,fecha=fecha); g.poe(V,F,cl,W); return Q,np.array(N)
# ---- panos
def pesos_saia(g,V,z0,comp,coxa=.55,mole=('saiaF','saiaT','saiaE','saiaD'),canela=.0):
    """em cima preso ao quadril; embaixo reparte entre a coxa do lado e o osso mole do quadrante"""
    V=np.asarray(V); u=np.clip((z0-V[:,2])/comp,0,1); e=sm(u*1.25); a=np.arctan2(V[:,0],-V[:,1]); W={}; fe=np.clip(np.sin(a)*1.35,-1,1); le=np.clip(.5+fe*.9,0,1); fr=np.clip(np.cos(a),0,1)**1.; tr=np.clip(-np.cos(a),0,1); es=np.clip(np.sin(a),0,1); di=np.clip(-np.sin(a),0,1); s=fr+tr+es+di
    cx=coxa*(1-.55*tr)*e; W['pelvis']=1-e; W['thigh_l']=cx*le; W['thigh_r']=cx*(1-le); m=e-cx
    if canela: k=canela*np.clip((u-.55)/.45,0,1); q=(W['thigh_l']+W['thigh_r'])*k; W['calf_l']=q*le; W['calf_r']=q*(1-le); W['thigh_l']=W['thigh_l']*(1-k); W['thigh_r']=W['thigh_r']*(1-k)
    for b,x in zip(mole,(fr,tr,es,di)): W[b]=m*x/s
    return W
def saia(g,z0,comp,cl,barra=None,lb=.03,abre=.10,ang=(0,360),n=24,m=5,off=.014,coxa=.55,canela=0.,pregas=0.,np_=12,bicos=None,inc=0.,forro=None,tom=1.,esp=.006,oval=1.,mole=('saiaF','saiaT','saiaE','saiaD')):
    """pano em volta do quadril. ang: 0=frente, 90=esquerda dele, 180=costas. comp numero ou funcao(ang)->comprimento; bicos=(n,altura) ou funcao(ang)->dz (rasgos); abre = quanto sai embaixo"""
    fe=ang[1]-ang[0]>=359.9; T=np.linspace(ang[0],ang[1],n+(1)); T=T[:-1] if fe else T; cz=centro(g,z0); D=np.array([(S(rad(a)),-Co(rad(a)),0) for a in T]); P0=g.c.raio(cz,D,off); cf=comp if callable(comp) else (lambda a:comp); ab=abre if callable(abre) else (lambda a:abre); R=[]; cm=max(cf(a) for a in T)
    hq=g.c.raio(centro(g,max(z0-.10,g.J['pelvis'][2]-.06)),D,off)   # o pano passa por fora do quadril
    for i in range(m+1):
        u=i/m; L=[]
        for a,p,d,q in zip(T,P0,D,hq):
            c=cf(a); dz=(bicos(a) if callable(bicos) else (bicos[1]*(1 if int(round((a-ang[0])/(ang[1]-ang[0])*n))%2 else 0)) if bicos else 0)*u**3; r0=np.linalg.norm((p-cz)[:2]); r1=max(np.linalg.norm(q[:2]-cz[:2]),r0); z=c*u-dz; r=r0+(r1-r0)*min(1,z/.10)+ab(a)*(z/cm)**.85+pregas*S(rad(a*np_))*u; L.append(cz+d*A(1,oval,1)*r+A(0,0,-z+inc*S(rad(a)))) 
        R.append(L)
    R=np.array(R)
    if barra:   # ultima faixa na cor da barra
        d=R[-1]-R[-2]; l=np.linalg.norm(d,axis=1,keepdims=True); R=np.concatenate([R[:-1],[R[-1]-d/l*np.minimum(lb,l*.8)],R[-1:]])
    nl,nc=R.shape[:2]; c0=cz; V,F=grade(R,fe); nq=nc if fe else nc-1; f=F[0]; nn=np.cross(V[f[1]]-V[f[0]],V[f[2]]-V[f[0]]); F=F if nn@D[0]>0 else [x[::-1] for x in F]; cs=[]; to=[]
    for i in range(nl-1):
        for j in range(nq): cs.append(barra if barra and i==nl-2 else cl); to.append(tom*(1.06 if j%2 else .95)*(1-.05*i/nl))
    W=pesos_saia(g,V,z0,cm,coxa,mole,canela); g.poe(V,F,cs,W,to); N=np.repeat(D[None],nl,0).reshape(-1,3); Vi=V-N*esp   # sem forro: o motor desenha os dois lados, e um forro colado atravessa o pano quando a perna estica
    b=(nl-1)*nc; L=[(b+j,b+(j+1)%nc) for j in range(nq)]; E=np.vstack([V[b:],Vi[b:]]); EW={k:np.r_[v[b:],v[b:]] for k,v in W.items()}; Fb=[(j,(j+1)%nc,(j+1)%nc+nc,j+nc) for j in range(nq)]; g.poe(E,Fb,barra or cl,EW,.8); return R,W
def tabardo(g,z0,w0,w1,comp,cl,barra=None,lb=.022,tras=0,off=.022,m=6,ponta=0.,abre=.03,ossos=('tab1','tab2'),x0=0.,cola=None,tom=1.,esp=.008,curva_=.35):
    """tira que pende na frente (ou atras, tras=1) do cinto: w0 largura em cima, w1 embaixo, ponta = bico no fim. ossos moles (1 em cima, 2 embaixo)"""
    s=1 if tras else -1; c=centro(g,z0); R=[]; J=g.J; xs=(-1,-.55,0,.55,1); hz=min(z0,J['pelvis'][2]-.03)
    for i in range(m+1):
        u=i/m; w=(w0+(w1-w0)*u)/2; L=[]
        for x in xs:
            z=z0-comp*u-ponta*(1-abs(x))*u**4; X=x0+x*w; zr=max(z,J['pelvis'][2]-.07); q=g.c.raio(A(0,c[1],zr),(X*5,s,0),off)[0]; y=(g.c.raio(A(X,c[1],zr),(0,s,0),off)[0][1] if abs(X)<.12 else q[1]); y=s*max(s*y,s*(R[-1][2][1] if R and x==0 else y)); L.append((X,y+s*abre*u,z))
        R.append(L)
    R=np.array(R)
    Yc=np.array([max(s*r[:,1]) for r in R]); Yc=np.maximum.accumulate(Yc); R[:,:,1]=s*(Yc[:,None]-np.abs(np.array(xs))[None]*.012*(1+curva_))
    k=.0 if not barra else lb; V,F=grade(R); f=F[0]; nn=np.cross(V[f[1]]-V[f[0]],V[f[2]]-V[f[0]]); F=F if nn[1]*s>0 else [x[::-1] for x in F]; u=np.clip((z0-V[:,2])/comp,0,1.2); a=sm(u*2.2); b=sm((u-.42)*2.0); W={'pelvis':1-a,ossos[0]:a*(1-b),ossos[1]:a*b}; g.poe(V,F,cl,W,[tom*(1.05 if j%2 else .96) for i in range(m) for j in range(4)]); Vt=V-A(0,s*esp,0); g.poe(Vt,[x[::-1] for x in F],cl,W,tom*.6)
    if barra:   # moldura erguida
        nc=5; bd=[i*nc for i in range(m+1)]+[m*nc+j for j in range(1,nc)]+[i*nc+nc-1 for i in range(m-1,-1,-1)]; P=V[bd]; ce=R[:,2]; T_=np.gradient(P,axis=0); Nn=A(0,s,0); In=np.cross(T_,Nn); In/=np.linalg.norm(In,axis=1,keepdims=True); m0=P.mean(0); In*=np.sign(((m0-P)*In).sum(1)).mean() or 1; Q=np.stack([P-In*.004-Nn*esp,P-In*.004+Nn*.006,P+In*lb*.9+Nn*.006,P+In*lb+Nn*-.001],1); V2,F2=grade(Q); f=F2[1]; nn=np.cross(V2[f[1]]-V2[f[0]],V2[f[2]]-V2[f[0]]); F2=F2 if nn[1]*s>0 else [x[::-1] for x in F2]; W2={q_:np.repeat(v[bd],4) for q_,v in W.items()}; g.poe(V2,F2,barra,W2,[1.,1.08,.9]*(len(P)-1))
    return R,W
def capa(g,cl,comp,w0=.20,w1=.42,barra=None,lb=.03,forro=None,m=8,n=10,z0=None,off=.035,pregas=.018,ponta=0.,rasgo=None,abraca=.5,ossos=('capa1','capa2','capa3'),esp=.006,tom=1.,y0=None):
    """capa nas costas: w0/w1 meia largura em cima/embaixo; abraca = quanto envolve os ombros; 3 ossos moles em corrente"""
    J=g.J; z0=z0 or J['spine_03'][2]+.115; R=[]
    for i in range(m+1):
        u=i/m; z=z0-comp*u; w=w0+(w1-w0)*u**.8; L=[]
        for j in range(n+1):
            x=-1+2*j/n; X=x*w; zq=max(z,J['pelvis'][2]-.05); xr=np.clip(X,-.17,.17); y=g.c.raio(A(xr,0,min(zq,J['spine_03'][2]+.10)),(0,1,0),off)[0][1]; y=max(y,.10 if i else 0)-abraca*.10*abs(x)**2.2*(1-.6*u); dz=(ponta*(1-abs(x))*u**3)+(rasgo(x) if rasgo else 0)*u**4; L.append((X,y+.05*u+pregas*S(j*math.pi*1.0)*0+pregas*(1 if j%2 else -1)*min(1,u*2.5),z-dz+.02*(1-abs(x))*(1-u)))
        R.append(L)
    R=np.array(R); Y=np.maximum.accumulate(R[:,:,1]-pregas*0,0); R[:,:,1]=Y
    if barra: d=R[-1]-R[-2]; l=np.linalg.norm(d,axis=1,keepdims=True); R=np.concatenate([R[:-1],[R[-1]-d/l*np.minimum(lb,l*.8)],R[-1:]])
    nl,nc=R.shape[:2]; V,F=grade(R); f=F[0]; nn=np.cross(V[f[1]]-V[f[0]],V[f[2]]-V[f[0]]); F=F if nn[1]>0 else [x[::-1] for x in F]; u=np.clip((z0-V[:,2])/comp,0,1); a=sm(u*4); b=sm((u-.28)*3); c=sm((u-.60)*3); W={'spine_03':1-a,ossos[0]:a*(1-b),ossos[1]:a*b*(1-c),ossos[2]:a*b*c}; cs=[barra if barra and (i==nl-2) else cl for i in range(nl-1) for j in range(nc-1)]; to=[tom*(1.07 if j%2 else .93) for i in range(nl-1) for j in range(nc-1)]; g.poe(V,F,cs,W,to); g.poe(V-A(0,esp,0),[x[::-1] for x in F],forro or cl,W,[t*.7 for t in to]); return R,W
# ---- pecas de armadura
def casco(g,o,eixos_,raios,osso,cl,barra=None,th=(-100,100),ph=(0,95),n=9,m=4,e=.010,lb=.016,tom=1.,bico=0.,W=None,quina=1.):
    """meia-casca elipsoide (ombreira, joelheira, elmo). eixos_ = (X,Y,Z) com Z = para fora/cima; th varre em volta, ph desce do topo"""
    X,Y,Z=[un(a) for a in eixos_]; o=A(*o); W=W or ({osso:1.} if isinstance(osso,str) else osso); R=[]
    for i in range(m+1):
        f=rad(ph[0]+(ph[1]-ph[0])*i/m); L=[]
        for j in range(n+1): t=rad(th[0]+(th[1]-th[0])*j/n); k=1+bico*max(0,Co(t))**6*(i/m)**2; L.append(o+(X*Co(t)*S(f)**quina*raios[0]+Y*S(t)*S(f)**quina*raios[1])*k+Z*Co(f)*raios[2])
        R.append(L)
    R=np.array(R); 
    def pr(R,cl,tom,inv=0):
        V,F=grade(R); c=o
        ok=0
        for f in F[len(F)//2:len(F)//2+3]: q=V[list(f)]; ok+=np.cross(q[2]-q[0],q[3]-q[1])@(q.mean(0)-c)
        F=F if (ok>0)!=bool(inv) else [f[::-1] for f in F]; g.poe(V,F,cl,W,[tom*(1.05 if (i+j)%2 else .95) for i in range(len(R)-1) for j in range(len(R[0])-1)])
    pr(R,cl,tom); ctr=o; In=R+(ctr-R)*(e/np.maximum(np.linalg.norm(R-ctr,axis=2,keepdims=True),1e-6)); pr(In,cl,tom*.55,1)
    if barra:   # friso na borda de baixo e dos lados
        bd=[R[i,0] for i in range(1,m)]+[R[m,j] for j in range(n+1)]+[R[i,n] for i in range(m-1,0,-1)] if th[1]-th[0]<350 else [R[m,j] for j in range(n)]
        friso(g,np.array(bd),ctr,barra,lb,W,fecha=th[1]-th[0]>=350)
    return R
def friso(g,P,c,cl,larg=.016,W=None,fecha=0,h=.006,tom=1.):
    """cordao chanfrado por uma linha de pontos; c = centro (para saber o lado de fora)"""
    P=np.asarray(P,float); n=len(P); d=np.array([(P[(i+1)%n]-P[i-1]) if fecha else P[min(i+1,n-1)]-P[max(i-1,0)] for i in range(n)]); d/=np.maximum(np.linalg.norm(d,axis=1,keepdims=True),1e-9); N=P-A(*c); N=N-d*(N*d).sum(1,keepdims=True); N/=np.maximum(np.linalg.norm(N,axis=1,keepdims=True),1e-9); L=np.cross(N,d); Q=np.stack([P-L*larg/2-N*.006,P-L*larg*.3+N*h,P+L*larg*.3+N*h,P+L*larg/2-N*.006],1)
    if fecha: Q=np.concatenate([Q,Q[:1]])
    V,F=grade(Q,1); g.poe(V,_fora(V,F,P.mean(0) if fecha else None,N),cl,W,[tom*(.95,1.1,.92,.7)[i%4] for i in range(len(F))])
def _fora(V,F,c,N):
    f=F[1]; nn=np.cross(V[f[1]]-V[f[0]],V[f[2]]-V[f[0]]); return F if nn@N[0]>0 else [x[::-1] for x in F]
def ombreira(g,l,camadas=3,r=(.115,.105,.085),cl='ferro',barra='metal',off=(0,0,0),desce=.045,cresce=1.08,peso=(.45,.55),th=(-105,105),ph=(0,88),inc=18,bico=0.,lb=.016,cores=None):
    """ombreira em laminas: a de cima maior e por cima. inc = inclina para fora. peso=(clavicula,braco)"""
    s=1 if l=='l' else -1; m=g.B['m']**.6; o=g.J['upperarm_'+l]+A(s*.030,0,.014)+A(*off)*A(s,1,1); r=A(*r)*m; a=rad(inc); Z=A(s*S(a),0,Co(a)); X=A(s*Co(a),0,-S(a)); Rs=[]
    for i in range(camadas-1,-1,-1):
        k=cresce**-i; q=o+X*desce*i*m*.9-Z*desce*.55*i*m; w=peso[1]+(1-peso[1])*i/max(camadas,1)*.9; Rs.append(casco(g,q,(X,A(0,-s,0)*-1 if 0 else A(0,1,0),Z),r*k,None,(cores[i] if cores else cl),barra,th,ph,9,3,.008,lb,1.-.05*i,bico,{'clavicle_'+l:1-w,'upperarm_'+l:w}))
    return o,X,Z,Rs
def cano(g,l,parte,t0,t1,off,cl,barra=None,lb=.016,n=12,abre=0.,tom=1.,m=3,esp=.006):
    """bracadeira/greva: manga rigida no antebraco ('ante'), braco ('braco'), canela ('canela'), coxa ('coxa'); t0..t1 fracao do osso; abre = alarga no fim"""
    a,b,o1,o2={'ante':('lowerarm_','hand_','lowerarm_','lowerarm_'),'braco':('upperarm_','lowerarm_','upperarm_','upperarm_'),'canela':('calf_','foot_','calf_','calf_'),'coxa':('thigh_','calf_','thigh_','thigh_')}[parte]; a,b=g.J[a+l],g.J[b+l]; d=un(b-a); x=un(A(0,-1,0)-d*(A(0,-1,0)@d)); y=np.cross(d,x); R=[]; T=[TAU*j/n for j in range(n)]; W={o1+l:1.}
    for i in range(m+1):
        t=t0+(t1-t0)*i/m; c=a+(b-a)*t; D=np.array([x*Co(q)+y*S(q) for q in T]); R.append(g.c.raio(c,D,(off(t) if callable(off) else off)+abre*(1-i/m)**2,mx=.2))
    R=np.array(R); V,F=grade(R,1); F=vira_(V,F+[tuple(range(n))[::-1],tuple(m*n+j for j in range(n))])[:len(F)]; g.poe(V,F,cl,W,[tom*(1.05 if (i//n+i)%2 else .95) for i in range(len(F))])
    for k in(0,m):
        if barra: friso(g,R[k],a+(b-a)*(t0+(t1-t0)*k/m),barra,lb,W,1)
        else: c=a+(b-a)*(t0+(t1-t0)*k/m); V,F=grade([R[k],c+(R[k]-c)*.72],1); f=F[0]; nn=np.cross(V[f[1]]-V[f[0]],V[f[2]]-V[f[0]]); F=F if (nn@d>0)==(k>0) else [q[::-1] for q in F]; g.poe(V,F,cl,W,.7)
    return R
def bota(g,l,z1,cl,barra=None,sola=None,off=.012,lb=.020,dobra=0.,cadarco=None,tom=1.,bico=None):
    """bota: pe inteiro em casca + cano ate a altura z1 (corte perna(z1) nos cortes do corpo deixa a boca reta). dobra = altura da virola"""
    s=1 if l=='l' else -1; J=g.J; g.casca(lambda C:(C[:,2]<z1)&(C[:,0]*s>0),lambda V:off+.006*(V[:,2]<.06),cl,tom)
    if sola: q=J['foot_'+l]; e=g.B['pe']; P=[(x*s+q[0],y) for x,y in((-.040*e,.045),(-.052*e,-.03),(-.052*e,-.125*e),(-.030*e,-.215*e),(.022*e,-.222*e),(.058*e,-.150*e),(.056*e,-.03),(.040*e,.050))]; V=np.array([(x,y+.018*0,z) for z in(-.004,.018) for x,y in P]); n=len(P); ww=np.clip((-V[:,1]-.055)/.05,0,1); g.poe(V,vira_(V,[(i,(i+1)%n,(i+1)%n+n,i+n) for i in range(n)]+[tuple(range(n))[::-1],tuple(n+i for i in range(n))]),sola,{'foot_'+l:1-ww,'ball_'+l:ww},.9)
    if dobra or barra: a,b=J['calf_'+l],J['foot_'+l]; t=(a[2]-z1)/(a[2]-b[2]); cano(g,l,'canela',max(t-.01,0) if t>=0 else t,t+(dobra or lb)/(a[2]-b[2]),off+.010,barra or cl,None,abre=.010 if dobra else 0.,m=1 if not dobra else 2)
    if cadarco:
        a,b=J['calf_'+l],J['foot_'+l]; t0=(a[2]-z1)/(a[2]-b[2]); 
        for i in range(5): t=t0+.12+(.98-t0-.12)*i/4; volta(g,a+(b-a)*t,(0,0,1),.011,cadarco,.005,off+.002,10,{'calf_'+l:1.},inc=.010*(1 if i%2 else -1))
def pelego(g,o,d,n,cl,comp=.06,larg=.030,esp=.014,cai=.6,W=None,off=.0,cam=2,x=None,ang=(0,360),mx=.4,seed=1,abre=.5,tom=1.,P=None,N=None):
    """gola/punho de pelo: tufos em cam fileiras em volta do eixo d por o; ou passe P (pontos) e N (para fora). cai = quanto pende para -z (ou ao longo de -d)"""
    rg=np.random.default_rng(seed); d=un(d)
    if P is None: x=un(A(0,-1,0)-d*(A(0,-1,0)@d)) if x is None else x; y=np.cross(d,x); T=np.radians(np.linspace(ang[0],ang[1],n,endpoint=ang[1]-ang[0]<359)); N=np.array([x*Co(t)+y*S(t) for t in T]); P=g.c.raio(A(*o),N,off,mx=mx)
    P=np.asarray(P); N=np.asarray(N); m=len(P)
    for c in range(cam):
        for i in range(m):
            if c%2: j=(i+1)%m; p=(P[i]+P[j])/2 if (i+1<m or ang[1]-ang[0]>=359) else P[i]; nn=un(N[i]+N[j])
            else: p,nn=P[i],un(N[i])
            dd=un(-d*cai+nn*abre+rg.normal(0,.10,3)); q=p+d*(.016*c)-nn*.004; L=comp*(.85+.3*rg.random())*(1-.18*c); pts=np.array([q,q+un(nn*.9+dd)*L*.42,q+un(nn*.25+dd)*L]); Q,_=curva(pts,2); K,F=mecha(larg*(.9+.25*rg.random()),esp,len(Q),(.8,1.,.9,.55,.10)); lt=np.cross(d,nn); V=veste(K,Q,np.repeat(lt[None],len(Q),0),np.repeat(nn[None],len(Q),0)); F=vira_(V,F); t=tom*(.90+.22*rg.random())*(1.05 if c else .92); g.poe(V,F,cl,W or pesa(g,p),[t*(.9,1.1,1.,.7)[k%4]*(1-.12*(k//4)/4) for k in range(len(F)-2)]+[t*.7,t*.9])
def bolsa(g,ang,z,cl='couro',w=.038,h=.042,e=.030,tampa='couro2',bot='metal',off=.018):
    d=A(S(rad(ang)),-Co(rad(ang)),0); q=g.c.raio(centro(g,z),d,off)[0]; W={'pelvis':.8,'thigh_l' if d[0]>0 else 'thigh_r':.2}; bloco(g,q,d,(0,0,1),w,h,e,cl,BOLSO,W); bloco(g,q+A(0,0,h*.48)+d*.004,d,(0,0,1),w*1.06,h*.52,e*1.08,tampa,BOLSO,W); botao(g,q+d*(e*1.1+.004)+A(0,0,h*.12),d,.009,bot,W)
def livro(g,ang,z,capa_='couro',pag='papel',met='metal',w=.045,h=.058,off=.020,gema=None):
    d=A(S(rad(ang)),-Co(rad(ang)),0); q=g.c.raio(centro(g,z),d,off+.012)[0]; W={'pelvis':.75,'thigh_l' if d[0]>0 else 'thigh_r':.25}; x=un(np.cross((0,0,1),d)); u=un(A(0,0,1)+d*.10)
    for e,c,k in((.016,capa_,1.),(.011,pag,.0),(-.016,capa_,1.)): V,F=caixa6(q+d*(e if c!=pag else 0),x*(w if c!=pag else w*.93),u*(h if c!=pag else h*.94),d*(.0035 if c!=pag else .014)); g.poe(V,F,c,W)
    for a in(-1,1):
        for b in(-1,1): V,F=caixa6(q+d*.019+x*w*.82*a+u*h*.84*b,x*.010,u*.010,d*.003); g.poe(V,F,met,W)
    (joia(g,q+d*.020,d,.013,W,1.1,gema,met) if gema else botao(g,q+d*.020,d,.013,met,W))
def corrente(g,pts,cl='metal',r=.0045,elo=.020,W=None,folga=0.):
    """elos alternados por uma linha (com barriga = folga)"""
    P,_=curva(np.asarray(pts,float),8); P[:,2]-=folga*4*np.linspace(0,1,len(P))*(1-np.linspace(0,1,len(P))); c=np.r_[0,np.cumsum(np.linalg.norm(np.diff(P,axis=0),axis=1))]; n=max(2,int(c[-1]/(elo*.78))); Q=np.array([[np.interp(t,c,P[:,k]) for k in range(3)] for t in np.linspace(0,c[-1],n+1)])
    for i in range(n):
        a,b=Q[i],Q[i+1]; d=un(b-a); x=un(np.cross(d,(0,1,0) if abs(d[1])<.8 else (1,0,0))); y=np.cross(d,x); w=x if i%2 else y; m=(a+b)/2; V,F=tubo([m+d*elo*.62*Co(t)+w*elo*.36*S(t) for t in(TAU*k/6 for k in range(6))],r,3,1); ww=W(m) if callable(W) else (W or pesa(g,m)); g.poe(V,vira_(V,F),cl,ww)
def caveira(g,o,n,up=(0,0,1),k=.030,cl='osso',W=None,olho='pupila',chifre=0):
    """caveirinha de enfeite"""
    X,U,N=eixos_(n,up); o=A(*o); W=W or pesa(g,o); q=lambda x,y,z:o+(X*x+U*y+N*z)*k
    R=[[q(x*a,y*a*b+c,z) for x,y in((-.55,.8),(0,1.05),(.55,.8),(.95,.1),(.60,-.45),(.42,-1.),(-.42,-1.),(-.60,-.45),(-.95,.1))] for a,b,c,z in((1.,1.,0,-.3),(1.,1.,0,.25),(.72,.78,.04,.72))]; V,F=grade(R,1); F=vira_(V,F+[tuple(range(9))[::-1],tuple(18+j for j in range(9))]); g.poe(V,F,cl,W)
    for s in(-1,1): V=[q(s*.34+a*.24,.02+b*.24,.76) for a,b in((-1,0),(0,1),(1,0),(0,-1))]; V=np.array(V); g.poe(V,[(0,1,2,3) if np.cross(V[1]-V[0],V[2]-V[0])@N>0 else (3,2,1,0)],olho,W)
    V=np.array([q(-.10,-.38,.72),q(0,-.14,.78),q(.10,-.38,.72)]); g.poe(V,[(0,1,2) if np.cross(V[1]-V[0],V[2]-V[0])@N>0 else (2,1,0)],olho,W)
    if chifre:
        for s in(-1,1): espinho(g,q(s*.7,.55,.1),q(s*1.7*chifre,1.5*chifre,.3),.24*k,cl,W,5,q(s*1.9*chifre,.6*chifre,.2),.1)
def eixos_(n,up): n=un(n); up=A(*up); up=un(up-n*(up@n)); return un(np.cross(up,n)),up,n
def tranca(g,P,r,cl,W,n=9,amarra='metal',tom=1.):
    """tranca: gomos alternados por uma linha; W(u)->pesos por ponto"""
    Q,_=curva(np.asarray(P,float),max(2,n//(len(P)-1)+1)); c=np.r_[0,np.cumsum(np.linalg.norm(np.diff(Q,axis=0),axis=1))]; T=np.linspace(0,c[-1],n*2+1); Q=np.array([[np.interp(t,c,Q[:,k]) for k in range(3)] for t in T]); rr=[r*(1.15 if i%2 else .78)*(1-.35*i/(2*n)) for i in range(len(Q))]; V,F=tubo(Q,rr,5); u=np.repeat(np.linspace(0,1,len(Q)),5); g.poe(V,vira_(V,F),cl,W(u) if callable(W) else W,[tom*(1.1 if (i//5)%2 else .85) for i in range(len(F))])
    if amarra: a,b=Q[-3],Q[-2]; V,F=tubo([a,b],r*.95,6); g.poe(V,vira_(V,F),amarra,{k:np.full(len(V),float(np.ravel(v)[-1])) for k,v in (W(np.ones(1)) if callable(W) else W).items()})
# ---- armas (pegada na origem, cabo em +z, gume/face para -x... osso 'arma' ou 'arma_l')
def cabo(g,z0,z1,r,cl,osso='arma',n=6,voltas=None,torto=0.,rf=None,m=5):
    P=[(torto*S(i*1.9),torto*Co(i*2.3)*.7,z0+(z1-z0)*i/m) for i in range(m+1)]; R=[r*(rf(i/m) if rf else 1) for i in range(m+1)]; V,F=tubo(P,R,n); g.poe(V,vira_(V,F),cl,{osso:1.},[1.06 if i%2 else .92 for i in range(len(F))])
    if voltas:
        c,a,b,k=voltas
        for i in range(k): z=a+(b-a)*(i+.5)/k; V,F=tubo([(0,0,z-(b-a)/k*.36),(0,0,z+(b-a)/k*.36)],r*1.22,n); g.poe(V,vira_(V,F),c,{osso:1.},1.04 if i%2 else .90)
def lamina(g,frente,costas,esp,cl,fio=None,osso='arma',lf=.25,eixo=(1,0,0),tom=1.):
    """lamina plana: frente/costas = listas (x,z) do punho a ponta, mesmo numero de pontos; eixo = direcao x da lamina; fio = classe do gume (faixa lf da largura)"""
    f,c=[np.array(v,float) for v in(frente,costas)]; E=A(*eixo); Nn=np.cross(A(0,0,1),E); q=lambda p,y:E*p[0]+A(0,0,1)*p[1]+Nn*y; k=len(f); V=[]
    for a,b in zip(f,c): i=a+(b-a)*lf; w=np.linalg.norm(b-a); e=esp*min(1,w/.03+.15); V+=[q(a,0),q(i,e),q(b,e*.55),q(b,-e*.55),q(i,-e)]
    V=np.array(V); F=[]; cs=[]; t=[]
    for i in range(k-1):
        for j in range(5): F.append((i*5+j,i*5+(j+1)%5,(i+1)*5+(j+1)%5,(i+1)*5+j)); cs.append((fio or cl) if j in(0,4) else cl); t.append(tom*(1.12,1.,.8,1.,.95)[j])
    F+=[tuple(range(5))[::-1],tuple((k-1)*5+j for j in range(5))]; cs+=[cl,cl]; t+=[1,1]; G2=vira_(V,F); g.poe(V,G2,cs,{osso:1.},t)
def no_osso(osso): return {osso:1.}
# ---- cores: paletas usuais
BASE=dict(olho=(246,243,236),pupila=(22,20,26),cilio=(44,30,30),osso=(236,224,192),couro=(122,78,48),couro2=(92,58,38),metal=(222,176,72),ferro=(150,156,172),aco=(196,204,220),papel=(238,226,196),sola=(58,42,34),pelo=(226,214,190),brilho=(255,240,180))
METAL=dict(metal=.85,ferro=.8,aco=.9)
