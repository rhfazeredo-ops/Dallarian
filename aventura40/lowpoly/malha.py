# ferramenta de modelagem low poly com UV: lofts, caixas chanfradas, mechas. Tudo cai num atlas unico 4x4.
import numpy as np, math
TAU=2*math.pi; V=lambda *a: np.array(a,float); un=lambda v:v/max(np.linalg.norm(v),1e-9)
class M:   # malha com uv por canto
    def __init__(s): s.P=[];s.F=[];s.UV=[];s.B=[]   # B: lista de (osso,peso) por vertice
    def v(s,p,b): s.P.append(np.array(p,float)); s.B.append(b); return len(s.P)-1
    def f(s,i,uv): s.F.append(list(i)); s.UV.append([tuple(u) for u in uv])
    def junta(s,o):
        k=len(s.P); s.P+=o.P; s.B+=o.B; s.F+=[[i+k for i in f] for f in o.F]; s.UV+=o.UV; return s
    def esp(s,troca=True):   # espelha em x e troca _l por _r
        o=M(); o.P=[p*V(-1,1,1) for p in s.P]; tr=lambda b:b[:-2]+'_r' if b.endswith('_l') else b; o.B=[[(tr(b),w) for b,w in q] for q in s.B]; o.F=[f[::-1] for f in s.F]; o.UV=[u[::-1] for u in s.UV]; return o
def cel(n,u,v,x0=0,y0=0,x1=1,y1=1):   # uv local -> atlas (v de cima para baixo)
    e=.006; u=x0+(x1-x0)*u; v=y0+(y1-y0)*v; u=e+(1-2*e)*u; v=e+(1-2*e)*v; return ((n%4+u)/4,1-(n//4+v)/4)
def loft(R,seg,n,osso,rec=(0,0,1,1),tampa=(0,0),p=2.0,fase=0,forma=None,volta=1):
    """R: aneis dict(c=centro, rx, ry | rf frente rb tras, X, Y eixos, v). angulo 0 = costas; u=.5 = frente (-Y)."""
    m=M(); ids=[]; L=[np.array(r['c'],float) for r in R]; d=[0]+list(np.cumsum([np.linalg.norm(b-a) for a,b in zip(L,L[1:])])); D=max(d[-1],1e-6)
    for i,r in enumerate(R):
        X,Y=r.get('X',V(1,0,0)),r.get('Y',V(0,1,0)); lin=[]
        for k in range(seg):
            a=TAU*(k+fase)/seg; c,s_=math.cos(a),math.sin(a); q=2/r.get('p',p); x=-np.sign(s_)*abs(s_)**q*r['rx']; y=np.sign(c)*abs(c)**q*(r.get('rb',r.get('ry')) if c>0 else r.get('rf',r.get('ry')))
            P=L[i]+X*x+Y*y
            if forma: P=forma(P,i,k/seg)
            b=osso(P,i) if callable(osso) else r.get('b',osso); lin.append(m.v(P,b if isinstance(b,list) else [(b,1.)]))
        ids.append(lin)
    T=lambda u,v:cel(n,u,v,*rec); vv=[r.get('v',d[i]/D) for i,r in enumerate(R)]
    for i in range(len(R)-1):
        for k in range(seg): j=(k+1)%seg; u0,u1=(k+fase)/seg,(k+1+fase)/seg; m.f((ids[i][k],ids[i+1][k],ids[i+1][j],ids[i][j]),(T(u0,vv[i]),T(u0,vv[i+1]),T(u1,vv[i+1]),T(u1,vv[i])))
    for t,i in((0,0),(1,len(R)-1)):
        if tampa[t]:
            c=m.v(L[i]+(tampa[t] if isinstance(tampa[t],np.ndarray) else 0),m.B[ids[i][0]]); vc=vv[i]
            for k in range(seg): j=(k+1)%seg; a,b=(ids[i][k],ids[i][j]) if t==0 else (ids[i][j],ids[i][k]); ua,ub=(k/seg,(k+1)/seg) if t==0 else ((k+1)/seg,k/seg); m.f((c,a,b),(T((k+.5)/seg,vc),T(ua,vc),T(ub,vc)))
    return m
def eixos(d,ref=V(0,-1,0)):   # eixos do anel perpendicular a d, com Y apontando para tras
    d=un(d); Y=-(ref-d*(ref@d)); Y=un(Y); X=np.cross(Y,d); X=un(X); return X,Y
def membro(a,b,L,seg,n,osso,rec=(0,0,1,1),tampa=(0,0),ref=V(0,-1,0),**k):   # L: (t, rx, ry[, dy, v])
    a,b=np.array(a,float),np.array(b,float); X,Y=eixos(b-a,ref); X=X*np.sign(X[0] or 1); R=[]
    for q in L: r=dict(c=a+(b-a)*q[0]+Y*(q[3] if len(q)>3 else 0),rx=q[1],ry=q[2],X=X,Y=Y); r.update(v=q[4]) if len(q)>4 else 0; R.append(r)
    return loft(R,seg,n,osso,rec,tampa,**k)
def caixa(c,h,n,osso,ch=.0,E=np.eye(3),faces=None,rec=(0,0,1,1)):   # caixa chanfrada; faces: {eixo+sinal:(celula,rec)}
    m=M(); c=np.array(c,float); h=np.array(h,float); b=[(osso,1.)] if isinstance(osso,str) else osso; ch=min(ch,min(h)*.95)
    fc=lambda ax,s:(faces or {}).get('xyz'[ax]+('+' if s>0 else '-'),(n,rec)); Q={}
    for ax in range(3):
        for s in(1,-1):
            u,w=[(1,2),(0,2),(0,1)][ax]; o=[]
            for a,d in((-1,-1),(1,-1),(1,1),(-1,1)):
                p=np.zeros(3); p[ax]=s*h[ax]; p[u]=a*(h[u]-ch); p[w]=d*(h[w]-ch); i=m.v(c+E@p,b); Q[ax,s,a,d]=i; o.append(i)
            nn,rc=fc(ax,s); fl=-1 if (ax==0 and s<0) or (ax==1 and s>0) else 1; g=ch/(2*h[u]) if ch else 0; gw=ch/(2*h[w]); tt=[cel(nn,.5+fl*(.5-g)*a,.5-(.5-gw)*d,*rc) for a,d in((-1,-1),(1,-1),(1,1),(-1,1))]
            nrm=np.cross(m.P[o[1]]-m.P[o[0]],m.P[o[2]]-m.P[o[0]]); ok=nrm@(E@np.eye(3)[ax]*s)>0; m.f(o if ok else o[::-1],tt if ok else tt[::-1])
    if ch:
        def quad(ids,cen):
            P=np.array([m.P[i] for i in ids]); n_=np.cross(P[1]-P[0],P[2]-P[0]); ids=ids if n_@(P.mean(0)-c)>0 else ids[::-1]; m.f(ids,cen[:len(ids)])
        for ax1 in range(3):
            for ax2 in range(ax1+1,3):
                ax3=3-ax1-ax2
                for s1 in(1,-1):
                    for s2 in(1,-1):
                        def id_(ax,s,vals): u,w=[(1,2),(0,2),(0,1)][ax]; return Q[ax,s,vals[u],vals[w]]
                        i=[id_(ax1,s1,{ax2:s2,ax3:-1}),id_(ax1,s1,{ax2:s2,ax3:1}),id_(ax2,s2,{ax1:s1,ax3:1}),id_(ax2,s2,{ax1:s1,ax3:-1})]; nn,rc=fc(ax1,s1); quad(i,[cel(nn,*q,*rc) for q in((0.01,.02),(.99,.02),(.99,.0),(.01,.0))])
        for s in[(a,b_,d) for a in(1,-1) for b_ in(1,-1) for d in(1,-1)]: nn,rc=fc(0,s[0]); quad([Q[0,s[0],s[1],s[2]],Q[1,s[1],s[0],s[2]],Q[2,s[2],s[0],s[1]]],[cel(nn,.01,.01,*rc)]*3)
    return m
def tubo(C,rr,seg,n,osso,rec=(0,0,1,1),ref=None,ach=1.0,ponta=(1,1)):   # tubo por uma curva; rr raio por ponto; ach achata
    C=[np.array(c,float) for c in C]; R=[]
    for i,c in enumerate(C):
        d=un(C[min(i+1,len(C)-1)]-C[max(i-1,0)]); rf=ref[i] if isinstance(ref,list) else (ref if ref is not None else V(0,0,1)); Y=un(rf-d*(rf@d)); X=np.cross(d,Y); R.append(dict(c=c,rx=rr[i],ry=rr[i]*ach,X=X,Y=Y))
    return loft(R,seg,n,osso,rec,ponta)
def anel(c,rx,ry,g,seg,m2,n,osso,rec=(0,0,1,1),X=V(1,0,0),Y=V(0,1,0),gz=None,onda=None):   # aro fechado
    m=M(); c=np.array(c,float); Z=np.cross(X,Y); b=[(osso,1.)] if isinstance(osso,str) else osso; I=[]
    for i in range(seg):
        a=TAU*i/seg; o=X*math.sin(a)*-1+Y*math.cos(a); p=c+X*-math.sin(a)*rx+Y*math.cos(a)*ry+(Z*onda(i/seg) if onda else 0); I.append([m.v(p+o*math.cos(TAU*j/m2)*g+Z*math.sin(TAU*j/m2)*(gz or g),b(p) if callable(b) else b) for j in range(m2)])
    for i in range(seg):
        for j in range(m2):
            a,k=(i+1)%seg,(j+1)%m2; q=(I[i][j],I[a][j],I[a][k],I[i][k]); m.f(q,[cel(n,*t,*rec) for t in((i/seg,j/m2),((i+1)/seg,j/m2),((i+1)/seg,(j+1)/m2),(i/seg,(j+1)/m2))])
    return m
