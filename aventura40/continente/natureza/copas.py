# Arvores e arbustos v2: nuvens de folha em telha sobre galhos bifurcados. Normal da folha = normal da nuvem (luz macia); a cor vem pintada em faixas.
import numpy as np, math
from pecas import Malha, V, un, rgb, mix, flor, pedra
LUZ=un(V(-.50,-.38,.78))
class M2(Malha):
    def __init__(s): super().__init__(); s.nn=[]
    def junta(s,P,F,C,N=None): super().junta(P,F,C); s.nn+= list(N) if N is not None else [None]*len(F)
def rampa(cs,t):
    t=min(.9999,max(0,t))*(len(cs)-1); i=int(t); return mix(cs[i],cs[i+1],t-i)
P_=lambda *h:[rgb(x) for x in h]
CARV=P_('#1f3f4a','#255a45','#357a3c','#5a9c3a','#8cc046','#c3dc62'); CARV2=P_('#1d3a4c','#1f5449','#2c7046','#48914a','#74b256','#a9d070'); LIMA=P_('#2c4a3c','#3b6a38','#5c8c34','#86ae3c','#b4cf4e','#dfe678')
OUT=P_('#5a1f3a','#8c2a34','#c2432a','#e66a28','#f79238','#ffc45e'); OURO=P_('#6b3a24','#9c5a1e','#cc861e','#ecae28','#fbcf44','#ffe988'); ROSA=P_('#5b2f5c','#8a4378','#bb6295','#dd8aae','#f2b2c8','#fddde6'); TEAL=P_('#173a48','#1b5352','#237060','#35906c','#5ab283','#92d3a0')
CAS=P_('#4a2c34','#6d4035','#8f5a3e','#b07a52','#cda070')
def galho(m,pts,rs,cas,R,lados=9,raiz=0,nz=5,man=1.0):
    from scipy.interpolate import CubicSpline
    pts=np.array(pts,float); t=np.r_[0,np.cumsum(np.linalg.norm(np.diff(pts,axis=0),axis=1))]; n=max(4,int(t[-1]/.16)); u=np.linspace(0,t[-1],n); C_=CubicSpline(t,pts)(u) if len(pts)>2 else np.stack([np.interp(u,t,pts[:,k]) for k in range(3)],1); r_=np.interp(u,t,rs); T=np.gradient(C_,axis=0); a=un(np.cross(T[0],V(.2,1,.1))); ph=R.rand()*6; P=[];Nn=[]
    for i in range(n):
        d=un(T[i]); a=un(a-d*(a@d)); b=np.cross(d,a)
        for k in range(lados):
            w=2*math.pi*k/lados; q=r_[i]
            if raiz: z=max(0,C_[i][2]); q*=1+raiz*math.exp(-z/.34)*max(0,math.cos(nz*w/1+ph))**1.0+.55*raiz*math.exp(-z/.22)*.35
            q*=1+.05*math.sin(3*w+i*.8+ph); e=a*math.cos(w)+b*math.sin(w); P.append(C_[i]+e*q); Nn.append(un(e+V(0,0,.12)))
    F=[];C=[];N=[]
    for i in range(n-1):
        for k in range(lados):
            j=(k+1)%lados; q=[i*lados+k,i*lados+j,(i+1)*lados+j,(i+1)*lados+k]; e=Nn[q[0]]+Nn[q[2]]; e=un(e); F.append(tuple(q)); N.append([Nn[x] for x in q]); C.append(rampa(cas,.22+.55*(.5+.5*float(e@LUZ))+.10*math.sin(k*2.1+i*.23+ph)))
    m.junta(P,F,C,N)
    for _ in range(int(t[-1]*7*man*max(.4,rs[0]/.3))):   # pinceladas claras na casca
        i=R.randint(1,n-2); w=R.rand()*6.28; k=int(w/6.28*lados)%lados; p=np.array(P[i*lados+k]); e=Nn[i*lados+k]; d=un(T[i]); s=np.cross(d,e); L=.14+.20*R.rand(); g=.024+.022*R.rand(); o=p+e*.012; cl=rampa(cas,.62+.26*R.rand()) if e@LUZ>.1 else rampa(cas,.42); m.junta([o-d*L,o-d*L*.2+s*g,o+d*L,o+d*L*.1-s*g],[(0,1,2),(0,2,3)],[cl]*2,[e]*2)
    return C_
def nuvem(m,c,r,cores,R,tam=.30,dens=1.0,outros=(),agulha=False,franja=True,claro=0):
    # nuvem de folhas: cupula ondulada, fundo achatado
    c=np.array(c,float); r=np.array(r,float); f=R.rand(6)*6.28
    def sup(n): k=1+.13*math.sin(3*math.atan2(n[1],n[0])+f[0])+.09*math.sin(5*math.atan2(n[1],n[0])+f[1]+n[2]*3)+.05*math.sin(7*n[2]+f[2]); e=r*k*np.array([1,1,1 if n[2]>0 else .50]); return c+n*e
    def cor(n,p,j=0):
        a=0
        for oc,o_r in outros: q=np.linalg.norm((p-oc)/o_r); a=max(a,min(1,max(0,1.32-q)/.42)*(1 if oc[2]>c[2]-.1 else .45))
        t=.10+.56*max(0,float(n@LUZ)*.62+.38)+.30*max(0,(p[2]-c[2])/r[2])+claro; return rampa(cores,1.08*t-.05-.36*a+j)
    # miolo
    U,W=16,9; P=[];
    for i in range(W+1):
        for k in range(U): a,b=math.pi*i/W,2*math.pi*k/U; n=V(math.sin(a)*math.cos(b),math.sin(a)*math.sin(b),math.cos(a)); P.append(c+(sup(n)-c)*.90)
    F=[];C=[];N=[]
    for i in range(W):
        for k in range(U): q=(i*U+k,(i+1)*U+k,(i+1)*U+(k+1)%U,i*U+(k+1)%U); g=np.mean([P[x] for x in q],0); n=un((g-c)/r); F.append(q); N.append([un((P[x]-c)/r) for x in q]); C.append(cor(n,g,-.10))
    m.junta(P,F,C,N)
    area=4*math.pi*((r[0]*r[1])**1.6+(r[0]*r[2])**1.6+(r[1]*r[2])**1.6)**(1/1.6)/3**(1/1.6); nf=int(area/(tam*tam)*2.5*dens); LS=[]
    for i in range(nf):
        z=1-2*(i+.5)/nf; w=i*2.39996+R.rand()*.5; z=max(-1,min(1,z+(R.rand()-.5)*.06)); 
        if z<-.62: continue
        s=math.sqrt(max(0,1-z*z)); n=V(s*math.cos(w),s*math.sin(w),z); LS.append((n,1.0))
    if franja:
        for k in range(int(2*math.pi*max(r[0],r[1])/tam*3.2)): w=R.rand()*6.28; z=-.30-.34*R.rand(); s=math.sqrt(1-z*z); LS.append((V(s*math.cos(w),s*math.sin(w),z),1.15))
    for n,e in LS:
        p=sup(n); nl=un((p-c)/r); g=V(0,0,-1); ba=g-nl*(g@nl); nb=np.linalg.norm(ba); w=R.rand()*6.28; al=un(np.cross(nl,V(math.cos(w),math.sin(w),.3))); ba=un(ba/(nb+1e-6)*min(1,nb*1.6+.15)+al*(.42+.7*max(0,1-nb*1.7))); s=np.cross(nl,ba); L=tam*e*(.78+.5*R.rand()); W_=L*(.30 if not agulha else .10)*(.85+.3*R.rand()); o=p-ba*L*.45+nl*(.02+.05*R.rand()); lev=.16+.16*R.rand(); k=cor(nl,p,(R.rand()-.5)*.17); k2=k*.94
        pt=lambda u,v,h=0:o+ba*L*u+s*W_*v+nl*L*(lev*u*u+h)
        m.junta([pt(0,0),pt(.30,1),pt(.66,.80),pt(1.05,0),pt(.66,-.80),pt(.30,-1),pt(.45,0,.07)],[(0,1,6),(1,2,6),(2,3,6),(3,4,6),(4,5,6),(5,0,6)],[k,k,k,k2,k2,k2],[un(nl+s*.22)]*3+[un(nl-s*.22)]*3)
def arvore(s,alt,forma,cores,cas=CAS,tr=.44,tam=.30,fruta=None,agulha=False,torto=.55,claro=0,lobos=2,dens=1.0):
    # forma: lista de nuvens (x,y,z em fracao da altura, raio em fracao, achatado)
    R=np.random.RandomState(s); m=M2(); N=[(V(x+(R.rand()-.5)*.05,y,z+(R.rand()-.5)*.03)*alt,V(r*(1+.16*R.rand()),r*.96,r*a)*alt) for x,y,z,r,a in forma]; sg=1 if R.rand()<.5 else -1; j=V(sg*torto*(.35+.3*R.rand()),(R.rand()-.5)*torto*.4,alt*.27)
    galho(m,[V(0,0,-.12),V(-sg*torto*.12,0,alt*.09),V(j[0]*.45,j[1]*.5,alt*.18),j],[tr*1.10,tr*.90,tr*.80,tr*.76],cas,R,16,raiz=.95)
    for i,(c,r) in enumerate(N): d=c-j; lat=V(-d[1],d[0],0)*(R.rand()-.5)*.35; p1=j+d*V(.42,.42,.24)+lat; p2=j+d*V(.80,.80,.62)+lat*.5; galho(m,[j-V(0,0,tr*.5),p1,p2,c-V(0,0,r[2]*.15)],[tr*.64,tr*.45,tr*.31,tr*.14],cas,R,9)
    T_=list(N)
    for i,(c,r) in enumerate(N):
        for k in range(lobos): w=R.rand()*6.28; q=.62+.18*R.rand(); T_.append((c+V(math.cos(w)*r[0]*q,math.sin(w)*r[1]*q,-r[2]*(.02+.30*R.rand())),r*(.50+.16*R.rand())))
    for i,(c,r) in enumerate(T_): nuvem(m,c,r,cores,R,tam,dens,[o for k,o in enumerate(T_) if k!=i],agulha,claro=claro+(R.rand()-.5)*.08)
    if fruta:
        for c,r in N:
            for k in range(max(2,int(r[0]*4))): w=-math.pi*R.rand(); p=c+V(math.cos(w)*r[0]*.98,math.sin(w)*r[1]*.98,-r[2]*(.05+.35*R.rand())); bola(m,p,.14,rgb(fruta),R)
    return m
def bola(m,p,r,cor,R):
    U,W=8,5; P=[];F=[];C=[];N=[]
    for i in range(W+1):
        for k in range(U): a,b=math.pi*i/W,2*math.pi*k/U; P.append(p+r*V(math.sin(a)*math.cos(b),math.sin(a)*math.sin(b),math.cos(a)))
    for i in range(W):
        for k in range(U): q=(i*U+k,(i+1)*U+k,(i+1)*U+(k+1)%U,i*U+(k+1)%U); n=un(np.mean([P[x] for x in q],0)-p); F.append(q); N.append(n); C.append(cor*(.72+.42*max(0,float(n@LUZ)))+V(60,50,40)*max(0,float(n@LUZ)-.82)*3)
    m.junta(P,F,C,N)
F1=[(0,.05,.84,.205,.72),(-.27,.02,.66,.175,.70),(.27,0,.70,.170,.70),(.05,-.20,.60,.150,.68),(-.05,.22,.70,.17,.7)]
F2=[(-.10,.06,.86,.18,.70),(.16,.03,.76,.165,.70),(-.31,-.02,.62,.150,.66),(.33,-.03,.58,.140,.66),(.02,-.18,.58,.130,.66)]
F3=[(.03,.04,.80,.27,.66),(-.28,0,.62,.19,.62),(.30,.01,.63,.185,.62),(.02,-.19,.585,.16,.62)]
F4=[(.02,.03,.80,.24,.80),(-.20,-.02,.60,.17,.72),(.21,-.03,.62,.17,.72)]
FT=[(.02,.02,.90,.15,.52),(-.22,.02,.74,.135,.48),(.24,.0,.79,.13,.48),(-.30,-.02,.52,.12,.46),(.28,-.04,.55,.125,.46),(.02,-.12,.64,.12,.46)]
def pinho(s,alt=9.6,cores=TEAL,andares=7):
    # conifera: andares de ramos com agulhas em telha, tronco aparecendo entre eles
    R=np.random.RandomState(s); m=M2(); galho(m,[V(0,0,-.1),V(.06,0,alt*.3),V(-.03,0,alt*.65),V(0,0,alt*.97)],[.36,.26,.14,.03],CAS,R,11,raiz=.9)
    for a in range(andares):
        k=a/(andares-1); z=alt*(.17+.745*k); L=alt*.235*(1-k)**.85+.38; n=int(9-3*k); f0=R.rand()*6
        for i in range(n):
            w=f0+6.283*i/n+(R.rand()-.5)*.2; d=V(math.cos(w),math.sin(w),0); e=V(-d[1],d[0],0); Lk=L*(.88+.24*R.rand()); pt=lambda u:V(0,0,z)+d*Lk*u+V(0,0,Lk*(.16*u-.46*u*u)); nf=int(34*Lk/1.6)+10
            for q in range(nf):
                u=.10+.92*q/nf; larg=Lk*.33*math.sin(math.pi*min(1,.18+u*.74))**.8
                for v in (-1,-.5,0,.5,1):
                    vv=v+(R.rand()-.5)*.3; p=pt(u)+e*larg*vv-V(0,0,abs(vv)*larg*.38); nl=un(V(0,0,1)+d*.45*u+e*vv*.55); ba=un(d*(.75)+e*vv*.75-V(0,0,.42)); ss=np.cross(nl,ba); Lf=(.34+.14*R.rand())*(1-.25*k); W_=Lf*.17; t=.16+.40*max(0,float(nl@LUZ))+.26*u+.12*k-.10*abs(vv)+(R.rand()-.5)*.14; c=rampa(cores,t); o=p+nl*.03*R.rand(); m.junta([o,o+ba*Lf*.4+ss*W_,o+ba*Lf-V(0,0,.03),o+ba*Lf*.4-ss*W_],[(0,1,2),(0,2,3)],[c,c*.93],[nl,nl])
    for zz,rr,hh in ((.80,.66,.60),(.885,.47,.58),(.965,.28,.56)): nuvem(m,V(0,0,alt*zz),(rr,rr,hh),cores,R,.30,1.5,agulha=True,franja=False,claro=.04)
    return m
def arb(s,cores,e=1.0,fl=None,fr=None):
    R=np.random.RandomState(s); m=M2(); N=[(V(0,.12,.50)*e,V(.66,.60,.50)*e),(V(-.56,-.04,.34)*e,V(.44,.42,.36)*e),(V(.55,-.02,.36)*e,V(.46,.42,.37)*e),(V(.06,-.36,.28)*e,V(.42,.36,.31)*e)]
    for i,(c,r) in enumerate(N): nuvem(m,c,r,cores,R,.185,.95,[o for k,o in enumerate(N) if k!=i])
    for c,r in N:
        for k in range(5 if fl else 6 if fr else 0): w=-2.9*R.rand()-.1; z=.15+.6*R.rand(); q=math.sqrt(1-z*z); n=V(math.cos(w)*q,math.sin(w)*q,z); p=c+n*r*1.06; (flor(m,p,.115*e,R,rgb(fl),un(n+V(0,-.2,.3))) if fl else bola(m,p,.055*e,rgb(fr),R))
    return m
def betu(s,alt=7.8):
    B=P_('#6d6a78','#a9a6aa','#d6d2c8','#efebdf','#fffdf4'); m=arvore(s,alt,[(-.02,.04,.86,.155,.85),(.15,0,.72,.135,.75),(-.17,.02,.68,.135,.75),(.02,-.12,.60,.115,.72)],LIMA,B,.21,.25,torto=.6,lobos=1); R=np.random.RandomState(s)
    for k in range(13): z=.35+alt*.36*R.rand(); w=-math.pi*R.rand(); n=V(math.cos(w),math.sin(w),0); r=.225-.018*z; b=V(-n[1],n[0],0); p=n*r+V(0,0,z)+V(0,0,0); m.junta([p-b*.10+n*.01,p+V(0,0,.035)+n*.02,p+b*.10+n*.01,p-V(0,0,.035)+n*.02],[(0,1,2),(0,2,3)],[rgb('#3a3440')]*2,[n]*2)
    return m
GRANDE=[(0,.10,.86,.17,.68),(-.22,.10,.78,.16,.66),(.23,.08,.80,.16,.66),(-.38,0,.62,.145,.62),(.39,-.01,.63,.145,.62),(-.17,-.16,.63,.135,.62),(.17,-.17,.62,.135,.62),(0,.24,.72,.16,.64)]

VPIN=P_('#17343f','#1f4c48','#2b6a50','#418a56','#6bab62','#a2cc78')

PECAS_V2=dict(carv1=lambda:arvore(11,7.6,F1,CARV),carv2=lambda:arvore(5,7.2,F2,CARV2),carv3=lambda:arvore(23,8.4,F3,CARV,tr=.52),carv4=lambda:arvore(8,6.4,F3,CARV2,fruta='#d8322e'),anciao=lambda:arvore(4,12.5,GRANDE,CARV2,tr=1.05,tam=.36,torto=.6),
 pin1=lambda:pinho(2,9.6,VPIN),pin2=lambda:pinho(5,11.2,VPIN,8),pin3=lambda:pinho(9,7.0,VPIN,6),bet1=lambda:betu(2),bet2=lambda:betu(6,6.9),
 arb1=lambda:arb(1,CARV),arb2=lambda:arb(2,CARV2,1.12,fr='#d8323a'),arb3=lambda:arb(3,LIMA,.95,fl='#ffffff'),arb4=lambda:arb(4,CARV,1.05,fl='#f08ac0'),
 am_outono=lambda:arvore(5,7.2,F2,OUT),am_ouro=lambda:arvore(31,6.8,F1,OURO,P_('#5a3346','#7d4a58','#9f6a72','#c08f90','#dcb4aa')),am_rosa=lambda:arvore(14,7.0,F3,ROSA,P_('#3f2836','#5c3a44','#7c5254','#9c706a','#bf9486')),am_teal=lambda:arvore(7,7.4,FT,TEAL,tam=.26,agulha=True,lobos=1,dens=1.9))
