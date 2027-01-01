"""Poses: movimentos CC0 (UAL) no esqueleto do heroi + mao na arma + ossos extras (capa, saia, cabelo) com atraso. clip -> matrizes por osso (4x4, do descanso para a pose)."""
from corpo import *
un=lambda v:np.asarray(v,float)/max(np.linalg.norm(v),1e-9)
def gr(e,g): return {'x':rx,'y':ry,'z':rz}[e](g)[:3,:3]
def eixo(ax,an):
    ax=un(ax); K=A((0,-ax[2],ax[1]),(ax[2],0,-ax[0]),(-ax[1],ax[0],0)); return np.eye(3)+math.sin(an)*K+(1-math.cos(an))*K@K
def rot(a,b):
    a,b=un(a),un(b); v=np.cross(a,b); c=a@b
    if c<-.9999: return eixo(np.cross(a,(1,0,0)) if abs(a[0])<.9 else np.cross(a,(0,1,0)),math.pi)
    K=A((0,-v[2],v[1]),(v[2],0,-v[0]),(-v[1],v[0],0)); return np.eye(3)+K+K@K/(1+c)
ORD=list(PAI)
class Rig:
    def __init__(s,B,J=None): s.B=B; s.J=J or juntas(B); s.ex={}; s.T={}
    # ---- base
    def pose(s,ac,f,solto=True):
        """f em quadros do movimento (pode ser fracao)"""
        L=MOV[ac]; n=len(L); lp='Loop' in ac or ac.endswith('_Idle'); f=f%(n-1) if lp else min(max(f,0),n-1); i=int(f); g=f-i; q0,q1=L[i],L[min(i+1,n-1)]; J=s.J; k=(J['pelvis'][2])/RE['pelvis'][1][2]
        for b in ORD:
            m='Head' if b=='head' else b; M=q0[m][0]*(1-g)+q1[m][0]*g; U,_,Vt=np.linalg.svd(M.astype(float)); R=(U@Vt)@RE[m][0].T; h=J[b]; p=PAI[b]
            c=h+((q0['pelvis'][1]*(1-g)+q1['pelvis'][1]*g)-RE['pelvis'][1])*k if p is None else s.T[p][0]@h+s.T[p][1]; s.T[b]=(R,c-R@h)
        return s
    def mistura(s,T2,w,ossos=None):
        """mistura com outra pose T2 (dict) nos ossos dados; refaz a corrente"""
        W=w if callable(w) else (lambda b:w if ossos is None or b in ossos else 0.); N={}
        for b in ORD:
            a=W(b); R=s.T[b][0]
            if a>0: q=T2[b][0]@R.T; w_=math.acos(np.clip((np.trace(q)-1)/2,-1,1)); ax=A(q[2,1]-q[1,2],q[0,2]-q[2,0],q[1,0]-q[0,1]); R=(eixo(ax,w_*a) if np.linalg.norm(ax)>1e-6 else np.eye(3))@R
            h=s.J[b]; p=PAI[b]; c=(s.p(b)*(1-a)+(T2[b][0]@h+T2[b][1])*a) if p is None else N[p][0]@h+N[p][1]; N[b]=(R,c-R@h)
        s.T=N; return s
    def p(s,b,x=None): R,t=s.T[b]; return R@(s.J[b] if x is None else A(*x))+t
    def filhos(s,b): return [x for x in ORD if x==b or s._pende(x,b)]
    def _pende(s,x,b):
        while PAI[x]:
            x=PAI[x]
            if x==b: return True
        return False
    def gira(s,b,R,d=None):
        p=s.p(b)
        for x in s.filhos(b): M,t=s.T[x]; s.T[x]=(R@M,R@(t-p)+p+(0 if d is None else A(*d)))
        return s
    def move(s,d): s.T={b:(M,t+A(*d)) for b,(M,t) in s.T.items()}; return s
    def tronco(s,x=0,y=0,z=0,cab=.6):
        """inclina (x+ = para a frente) e torce (z+ = para a esquerda dele) repartindo na coluna; a cabeca compensa"""
        for b in('spine_01','spine_02','spine_03'): s.gira(b,gr('z',z/3)@gr('x',x/3)@gr('y',y/3))
        if cab: s.gira('neck_01',gr('x',-x*cab*.5)@gr('z',-z*cab*.5)); s.gira('head',gr('x',-x*cab*.5)@gr('z',-z*cab*.5))
        return s
    # ---- maos e pes
    def ik(s,ca,alvo,po):
        a,e,h=[s.p(b) for b in ca]; l1,l2=np.linalg.norm(e-a),np.linalg.norm(h-e); d=A(*alvo)-a; D=min(np.linalg.norm(d),(l1+l2)*.995); d=un(d); x=(l1*l1-l2*l2+D*D)/(2*D); r=math.sqrt(max(0,l1*l1-x*x)); q=un(A(*po)-d*(A(*po)@d)); e2=a+d*x+q*r
        s.gira(ca[0],rot(e-a,e2-a)); e,h=s.p(ca[1]),s.p(ca[2]); s.gira(ca[1],rot(h-e,a+d*D-e)); return s
    def peito(s,v): return s.p('spine_03')+s.T['spine_03'][0]@A(*v)
    def dpeito(s,v): return un(s.T['spine_03'][0]@A(*v))
    def punho(s,l): g=1 if l=='l' else -1; return s.J['hand_'+l]+A(g*.085*s.B['mao'],-.018,-.030*s.B['mao'])   # centro do punho fechado, no descanso
    def mao(s,l,c,z=None,palma=None,po=None,t=1.):
        """leva o centro do punho a c (mundo); z = para onde aponta o cabo (lado do polegar); palma = direcao dos dedos quando nao ha cabo"""
        g=1 if l=='l' else -1; ca=['upperarm_'+l,'lowerarm_'+l,'hand_'+l]; po=s.dpeito((g*.75,.45,-.75)) if po is None else po; c=A(*c)
        for _ in range(7):
            s.ik(ca,s.p('hand_'+l)+(c-s.p('hand_'+l,s.punho(l))),po)
            M=s.T['hand_'+l][0]; fa=un(s.p('hand_'+l)-s.p('lowerarm_'+l))
            if z is not None:
                zz=un(z); x=un(fa-zz*(fa@zz)*.85); x=un(x-zz*(x@zz)); D=np.stack([x,np.cross(zz,x)*1.,zz],1)   # no descanso: dedos em g*x, cabo ao longo de -y(polegar)
                R0=np.stack([A(g,0,0),np.cross(A(0,-1,0),A(g,0,0)),A(0,-1,0)],1); R=D@R0.T; s.gira('hand_'+l,R@M.T)
            elif palma is not None:
                x=un(palma[0]); n=un(A(*palma[1])-x*(x@A(*palma[1]))); D=np.stack([x,np.cross(n,x),n],1); R0=np.stack([A(g,0,0),np.cross(A(0,0,-1),A(g,0,0)),A(0,0,-1)],1); s.gira('hand_'+l,D@R0.T@M.T)   # n = para onde a palma olha
        return s
    def arma(s,nome,l,topo=None):
        """osso da arma: no descanso a arma fica com a pegada na origem e o cabo em +z; aqui segue a mao l"""
        g=1 if l=='l' else -1; M=s.T['hand_'+l][0]; z=M@A(0,-1,0); x=M@A(g,0,0); R=np.stack([x,np.cross(z,x),z],1); s.ex[nome]=(R,s.p('hand_'+l,s.punho(l))); return s
    def pes(s):
        return {l:(s.p('foot_'+l),s.T['foot_'+l][0].copy()) for l in 'lr'}
    def perna(s,l,alvo,R=None,jo=None):
        g=1 if l=='l' else -1; R=s.T['foot_'+l][0] if R is None else R; fr=R@A(0,-1,0); fr=un(A(fr[0],fr[1],.0)+A(g*.25,-.3,.15)) if jo is None else jo; s.ik(['thigh_'+l,'calf_'+l,'foot_'+l],alvo,fr); s.gira('foot_'+l,R@s.T['foot_'+l][0].T); return s
    def quadril(s,d=(0,0,0),x=0,z=0,y=0):
        """mexe o quadril com os pes presos no chao"""
        q=s.pes(); s.gira('pelvis',gr('z',z)@gr('x',x)@gr('y',y),d)
        for l in 'lr': s.perna(l,*q[l])
        return s
    def copia(s): return {b:(M.copy(),t.copy()) for b,(M,t) in s.T.items()}
    def mat(s):
        r={}
        for b,(M,t) in {**s.T,**s.ex}.items(): m=np.eye(4); m[:3,:3]=M; m[:3,3]=t; r[b]=m
        return r
# ------- ossos moles: pendulos presos a um osso; rodam depois, sobre o clipe inteiro (o ciclo fecha)
def _corpo(quadros,J):
    """por quadro: funcao empurra(a,x,p0,d0,L) que tira o pano de dentro das costas e das pernas. Tudo medido no corpo em descanso, onde a roupa assenta certa"""
    N=('pelvis','spine_01','spine_02','spine_03'); z=[J[b][2] for b in N]; sc=J['pelvis'][2]/.95; r=.085*sc; F=[]
    for M in quadros:
        P=M['pelvis']; iP=np.linalg.inv(P); b=un(P[:3,:3]@A(0,1,0)); legs=[]
        for l in 'lr':
            K=[(iP@M[o]@np.r_[J[q],1])[:3] for o,q in(('thigh_'+l,'thigh_'+l),('thigh_'+l,'calf_'+l),('calf_'+l,'foot_'+l))]; legs.append(K)
        def f(a,x,p0,d0,L,M=M,iP=iP,b=b,legs=legs):
            for _ in range(7):
                mx=0.; ms=1.
                for s in(.35,.7,1.):
                    q=p0+d0*L*s; X=a+(x-a)*s; zq=q[2]
                    if zq>=z[3]: B=(M['spine_03']@np.r_[q,1])[:3]; bb=M['spine_03'][:3,:3]@A(0,1,0)
                    else:
                        i=max(0,min(2,int(np.searchsorted(z,zq))-1)); t=np.clip((zq-z[i])/(z[i+1]-z[i]),0,1); B=(M[N[i]]@np.r_[q,1])[:3]*(1-t)+(M[N[i+1]]@np.r_[q,1])[:3]*t; bb=un(M[N[i]][:3,:3]@A(0,1,0)*(1-t)+M[N[i+1]][:3,:3]@A(0,1,0)*t)
                    if zq>z[0]-.10*sc:
                        e=(B-X)@bb
                        if e/s>mx/ms and e>0: mx,ms,dr=e,s,bb
                    Y=(iP@np.r_[X,1])[:3]
                    for K in legs:
                        for u,v in((K[0],K[1]),(K[1],K[2])):
                            lo,hi=min(u[2],v[2]),max(u[2],v[2])
                            if lo<=Y[2]<=hi and hi-lo>1e-4:
                                t=(Y[2]-u[2])/(v[2]-u[2]); y=u[1]+(v[1]-u[1])*t; e=y+r/max(.45,abs(v[2]-u[2])/max(1e-4,np.linalg.norm(v-u)))-Y[1]
                                if e/s>mx/ms and e>0: mx,ms,dr=e,s,b
                if mx<=.002: break
                x=a+un(x+dr*(mx/ms)*1.02-a)*L
            return x
        F.append(f)
    return F
def molas(quadros,defs,fps=24,laco=True,vento=0.):
    """quadros: lista de dict osso->4x4. defs: nome -> dict(pai, p=(ancora descanso), d=(direcao descanso unit), L=comprimento, k=rigidez, am=amortec, cai=quanto a gravidade puxa, lim=graus, fora=(ponto,raio) nao usado). Filho pode ter pai mole."""
    Jc=next((q['J'] for q in defs.values() if q.get('J') is not None),None); Fc=_corpo(quadros,Jc) if Jc is not None else None
    n=len(quadros); voltas=4 if laco else 1; dt=1/fps
    for nome,q in defs.items():
        p0,d0=A(*q['p']),un(q['d']); x=None; v=np.zeros(3); res=[None]*n
        for i in range(-6 if not laco else 0,n*voltas):
            M=quadros[max(i,0)%n][q['pai']]; a=(M@np.r_[p0,1])[:3]; d=M[:3,:3]@d0; alvo=un(d*(1-q.get('cai',.3))+A(0,0,-1)*q.get('cai',.3)); al=a+alvo*q['L']
            if x is None: x=al.copy()
            for _ in range(4): f=(al-x)*q.get('k',90.)-v*q.get('am',11.)+A(0,vento,0); v=v+f*dt/4; x=x+v*dt/4; x=a+un(x-a)*q['L']
            u=un(x-a); c=np.clip(u@d,-1,1); an=math.acos(c); lim=rad(q.get('lim',60))
            if an>lim: w=un(u-d*(u@d)); u=d*math.cos(lim)+w*math.sin(lim); x=a+u*q['L']; v*=.6
            if Fc is not None and q.get('J') is not None:
                x2=Fc[max(i,0)%n](a,x,p0,d0,q['L'])
                if np.linalg.norm(x2-x)>1e-4: w=un(x2-x); v=v-w*min(0,v@w); x=x2; u=un(x-a)
            if i>=0:
                R=rot(d,u)@M[:3,:3]; m=np.eye(4); m[:3,:3]=R; m[:3,3]=a-R@p0; res[i%n]=m
        for i in range(n): quadros[i][nome]=res[i]
    return quadros
