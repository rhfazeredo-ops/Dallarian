# Natureza e cenario low poly (linha Albion). Cada peca = funcao que devolve Malha (metros, z para cima, base em 0,0,0)
import numpy as np, math
from scipy.spatial import ConvexHull
V=lambda *a:np.array(a,float); un=lambda v:v/(np.linalg.norm(v)+1e-9)
class Malha:
    def __init__(s): s.v=[]; s.f=[]; s.c=[]; s.n=0
    def junta(s,P,F,C):
        s.v.append(np.asarray(P,float)); s.f+= [tuple(i+s.n for i in f) for f in F]; s.c+=[tuple(c) for c in C]; s.n+=len(P)
    def mais(s,m,t=(0,0,0),r=0,e=1):
        P=np.vstack(m.v)*e; c,q=math.cos(r),math.sin(r); P=P@np.array([[c,q,0],[-q,c,0],[0,0,1]])+np.array(t,float); s.junta(P,m.f,m.c); return s
rgb=lambda h:np.array([int(h[i:i+2],16) for i in(1,3,5)],float)
mix=lambda a,b,t:np.array(a)*(1-t)+np.array(b)*t
def tubo(m,pts,rs,lados,cor,R,cor2=None,torce=0,var=.10,topo=True):
    # galho/tronco facetado por uma linha de pontos
    pts=[np.array(p,float) for p in pts]; P=[]; 
    for i,(p,r) in enumerate(zip(pts,rs)):
        d=un(pts[min(i+1,len(pts)-1)]-pts[max(i-1,0)]); a=un(np.cross(d,V(.3,1,.1))); b=np.cross(d,a)
        for k in range(lados): t=2*math.pi*(k/lados)+torce*i; P.append(p+(a*math.cos(t)+b*math.sin(t))*r*(1+(R.rand()-.5)*.22))
    F=[];C=[]
    for i in range(len(pts)-1):
        for k in range(lados):
            a,b=i*lados+k,i*lados+(k+1)%lados; F.append((a,b,b+lados,a+lados)); c=mix(cor,cor2 if cor2 is not None else cor,i/max(1,len(pts)-2)); C.append(c*(1+(R.rand()-.5)*2*var))
    if topo: F.append(tuple(range((len(pts)-1)*lados,len(pts)*lados))); C.append(mix(cor2 if cor2 is not None else cor,(255,235,190),.35))
    m.junta(P,F,C)
def pedra(m,c,r,cor,R,n=26,musgo=None,lim=.74,ach=.75,corte=None):
    q=R.normal(size=(n,3)); q/=np.linalg.norm(q,axis=1)[:,None]; q*=(.82+.3*R.rand(n))[:,None]; q=np.sign(q)*np.abs(q)**.78; q*=np.array([r[0],r[1],r[2]]); q[:,2]=np.maximum(q[:,2],-r[2]*.25)
    h=ConvexHull(q); ce=q.mean(0); F=[];C=[]
    for s,e in zip(h.simplices,h.equations):
        a,b,d=q[s]; s=s if np.dot(np.cross(b-a,d-a),e[:3])>0 else s[::-1]; F.append(tuple(s)); z=e[2]; k=np.array(cor)*(1+(R.rand()-.5)*.14)*(.90+.14*z)
        if musgo is not None and z>lim-R.rand()*.14: k=np.array(musgo)*(1+(R.rand()-.5)*.16)
        C.append(k)
    m.junta(q+np.array(c,float),F,C)
def folhas(m,c,r,cores,R,n,tam,baixo=.35,abre=.5,nucleo=True):
    # copa: nucleo escuro + tufos de folha em losango dobrado virados para fora; cor clara em cima
    esc,med,cla=[np.array(x) for x in cores]; c=np.array(c,float); r=np.array(r if np.ndim(r) else (r,r,r),float)
    if nucleo:
        q=R.normal(size=(34,3)); q/=np.linalg.norm(q,axis=1)[:,None]; q=q*r*.90; h=ConvexHull(q); m.junta(q+c,[tuple(s if np.dot(np.cross(q[s[1]]-q[s[0]],q[s[2]]-q[s[0]]),e[:3])>0 else s[::-1]) for s,e in zip(h.simplices,h.equations)],[mix(esc*.95,med,.15+.75*max(0,e[2])) for e in h.equations])
    n=int(n*1.45); i=np.arange(n)+.5; z=1-2*i/n; z=z[z>-baixo-.15]; t=math.pi*(1+5**.5)*np.arange(len(z)); 
    for zz,tt in zip(z,t):
        zz+=(R.rand()-.5)*.12; zz=max(-1,min(1,zz)); s=math.sqrt(1-zz*zz); nn=V(s*math.cos(tt),s*math.sin(tt),zz); p=c+nn*r*(.93+.13*R.rand())
        up=un(nn*abre+V(R.rand()-.5,R.rand()-.5,.45+.3*R.rand())*.9); a=un(up-nn*np.dot(up,nn)*.55); b=un(np.cross(a,nn)); L=tam*(.80+.45*R.rand()); w=L*(.42+.14*R.rand())
        o=p-a*L*.45; P=[o,p+b*w+nn*L*.10,p+a*L*.62-nn*L*.06,p-b*w+nn*L*.10,p+nn*L*.26]; k=.5+.5*nn[2]; k=.62*k+.38*np.clip((p[2]-c[2]+r[2])/(2*r[2]),0,1); k=np.clip(k+(R.rand()-.5)*.16,0,1); cc=mix(esc,med,k*2) if k<.5 else mix(med,cla,k*2-1)
        m.junta(P,[(0,1,4),(1,2,4),(2,3,4),(3,0,4)],[cc*.97,cc*1.03,cc*.99,cc*.93])
VERDE=[rgb('#2f5a35'),rgb('#477a3c'),rgb('#7fa84c')]; VERDE2=[rgb('#2a5240'),rgb('#3b6e46'),rgb('#6a9a50')]; VERDE3=[rgb('#4a6a38'),rgb('#6f9040'),rgb('#a6b858')]; PIN=[rgb('#234840'),rgb('#33604c'),rgb('#5c8a5a')]
TR,TR2=rgb('#6b4a32'),rgb('#8a6340'); MUS=rgb('#66803f'); PED=rgb('#8b8d92')
def raizes(m,R,r,cor,n=6,alc=1.9):
    for k in range(n):
        t=2*math.pi*k/n+R.rand()*.6; d=V(math.cos(t),math.sin(t),0); L=r*alc*(.8+.5*R.rand()); tubo(m,[d*r*.35+V(0,0,r*1.5),d*r*.95+V(0,0,r*.55),d*L+V(0,0,r*.12),d*L*1.35+V(0,0,-.05)],[r*.5,r*.42,r*.26,r*.08],5,cor,R,topo=False)
def carvalho(s,alt=8.2,larg=1.0,cores=VERDE,nb=6,tr=.42):
    R=np.random.RandomState(s); m=Malha(); a=(R.rand()-.5)*.8; h0=alt*.44
    P=[V(0,0,-.1),V(a*.1,0,h0*.3),V(a*.35,.1,h0*.65),V(a*.6,0,h0),V(a*.7,.1,alt*.62)]; tubo(m,P,[tr*1.28,tr*.95,tr*.80,tr*.72,tr*.34],7,TR*.92,R,TR2); raizes(m,R,tr,TR*.95)
    L=[(V(a*.7,0,alt*.76),alt*.235*larg)]
    for k in range(nb): t=2*math.pi*k/nb+R.rand()*.5; q=alt*.27*larg*(.85+.3*R.rand()); L.append((V(a*.6+math.cos(t)*q,math.sin(t)*q,alt*(.56+.13*R.rand())),alt*.165*larg*(.88+.3*R.rand())))
    for c,r in L[1:]: tubo(m,[P[3]*.9,mix(P[3],c,.55)+V(0,0,-.1),c],[tr*.42,tr*.28,tr*.12],5,TR,R)
    for c,r in sorted(L,key=lambda q:q[0][2]): folhas(m,c,(r*1.12,r*1.12,r*.86),cores,R,int(150*(r/1.3)**1.2),.52+.05*r)
    return m
def pinheiro(s,alt=9.5,cores=PIN,cam=7):
    R=np.random.RandomState(s); m=Malha(); tubo(m,[V(0,0,-.1),V(.05,0,alt*.3),V(0,0,alt*.94)],[.30,.22,.04],6,TR*.85,R,TR); raizes(m,R,.24,TR*.85,5,1.6)
    for i in range(cam):
        k=i/(cam-1); z=alt*(.17+.70*k); r=alt*.245*(1-k)**.82+.28; h=alt*.20*(1-.35*k); n=11 if k<.6 else 8; ph=R.rand()*6
        P=[V(0,0,z+h)]; 
        for j in range(n*2): t=ph+math.pi*j/n; q=r*((1.0+.16*R.rand()) if j%2==0 else .66); P.append(V(math.cos(t)*q,math.sin(t)*q,z-(.30*r if j%2==0 else .06*r)))
        P.append(V(0,0,z+h*.18)); F=[];C=[]
        for j in range(n*2): a,b=1+j,1+(j+1)%(n*2); F.append((0,a,b)); q=np.clip(.25+.55*k+(R.rand()-.5)*.35,0,1); C.append(mix(cores[0],cores[1],q*2) if q<.5 else mix(cores[1],cores[2],q*2-1)); F.append((b,a,n*2+1)); C.append(cores[0]*.72)
        m.junta(P,F,C)
        for j in range(n): # pontas claras
            t=ph+2*math.pi*j/n+.05; d=V(math.cos(t),math.sin(t),0); o=V(0,0,z+h*.5)+d*r*.42; b=V(-d[1],d[0],0); m.junta([o,o+d*r*.42+b*r*.13-V(0,0,h*.36),o+d*r*.66-V(0,0,h*.66),o+d*r*.42-b*r*.13-V(0,0,h*.36)],[(0,1,2),(0,2,3)],[mix(cores[1],cores[2],.35+.5*k)*1.04,mix(cores[1],cores[2],.2+.5*k)*.95])
    return m
def betula(s,alt=7.6):
    R=np.random.RandomState(s); m=Malha(); a=(R.rand()-.5)*1.0; B=rgb('#e6e0cf'); pts=[V(a*k*k,.05*k,alt*.86*k) for k in np.linspace(0,1,9)]; pts[0][2]=-.1; tubo(m,pts,np.linspace(.19,.05,9),6,B,R,B*.96,var=.05)
    for k in range(9): z=.4+alt*.6*R.rand(); u=z/(alt*.86); t=R.rand()*6; p=V(a*u*u,.05*u,z); r=.19-.14*u; d=V(math.cos(t),math.sin(t),0); b=V(-d[1],d[0],0); m.junta([p+d*r*1.04-b*.09,p+d*r*1.07+V(0,0,.035),p+d*r*1.04+b*.09,p+d*r*1.07-V(0,0,.035)],[(0,1,2),(0,2,3)],[rgb('#3c3630')]*2)
    for i in range(8):
        k=.42+.56*i/7; p=V(a*k*k,0,alt*.86*k); t=i*2.4+R.rand(); q=(1.15-.75*(k-.42)/.56)*(.8+.4*R.rand()); c=p+V(math.cos(t)*q,math.sin(t)*q,.35); tubo(m,[p,c],[.06,.025],4,B*.8,R); folhas(m,c,(.92,.92,.72),VERDE3,R,64,.40)
    folhas(m,V(a,0,alt*.93),(.85,.85,.85),VERDE3,R,64,.40); return m
def anciao(s=3):
    R=np.random.RandomState(s); m=Malha(); P=[V(0,0,-.2),V(.1,0,1.6),V(-.25,.1,3.3),V(-.1,0,5.0),V(.1,0,6.6)]; tubo(m,P,[1.55,1.12,.98,.86,.4],9,TR*.86,R,TR2*.95,torce=.12); raizes(m,R,1.15,TR*.9,8,2.0)
    L=[]
    for k in range(9): t=2*math.pi*k/9+R.rand()*.4; q=3.3+R.rand()*.8; L.append((V(math.cos(t)*q,math.sin(t)*q,6.2+R.rand()*1.6),1.85+R.rand()*.4))
    for k in range(5): t=2*math.pi*k/5+.3; L.append((V(math.cos(t)*1.7,math.sin(t)*1.7,8.6+R.rand()*.6),1.95))
    L.append((V(0,0,9.9),1.8))
    for c,r in L[:9]: tubo(m,[P[3],mix(P[3],c,.5)+V(0,0,.25),c],[.42,.27,.10],6,TR,R)
    for c,r in sorted(L,key=lambda q:q[0][2]): folhas(m,c,(r*1.12,r*1.12,r*.82),VERDE2,R,int(150*(r/1.3)**1.25),.62)
    for k in range(16): t=R.rand()*6.28; z=.3+R.rand()*2.4; r=1.2-.12*z; pedra(m,V(math.cos(t)*r,math.sin(t)*r,z),(.22,.22,.12),MUS,R,10)
    return m
def morta(s,alt=5.5):
    R=np.random.RandomState(s); m=Malha(); c=rgb('#7d6d5e'); P=[V(0,0,-.1),V(.1,0,1.4),V(-.15,0,2.8),V(.1,0,4.0),V(.0,.1,alt)]; tubo(m,P,[.42,.30,.25,.17,.04],7,c*.9,R,c*1.1); raizes(m,R,.32,c*.88,6)
    for k in range(7): z=1.7+k*.48; t=k*2.3+R.rand(); d=V(math.cos(t),math.sin(t),.55); L=1.5*(1-k*.09); o=V(0,0,z); a=o+d*L*.55+V(0,0,.1); b=o+d*L+V(0,0,.35); tubo(m,[o,a,b],[.12,.075,.02],5,c,R); tubo(m,[a,a+V(d[1],-d[0],.8)*L*.4],[.05,.012],4,c,R)
    return m
def toco(s):
    R=np.random.RandomState(s); m=Malha(); tubo(m,[V(0,0,-.05),V(0,0,.32),V(.02,0,.62)],[.62,.46,.44],9,TR*.95,R,TR2); raizes(m,R,.44,TR*.95,6,1.7); n=9
    for r,c in((.30,rgb('#c99f66')),(.15,rgb('#a87c48'))): m.junta([V(math.cos(6.283*k/n)*r+.02,math.sin(6.283*k/n)*r,.632+(.30-r)*.03) for k in range(n)],[tuple(range(n))],[c])
    for k in range(4): t=R.rand()*6.28; pedra(m,V(math.cos(t)*.42,math.sin(t)*.42,.28+R.rand()*.25),(.16,.16,.08),MUS,R,10)
    return m
def tronco_caido(s):
    R=np.random.RandomState(s); m=Malha(); a=V(-1.9,.25,.36); b=V(1.9,-.2,.30); tubo(m,[a,mix(a,b,.35)+V(0,0,.03),mix(a,b,.7),b],[.40,.38,.34,.30],8,TR*.92,R,TR2)
    tubo(m,[b+V(-.02,0,0),b+V(.03,0,0)],[.24,.24],8,rgb('#c99f66'),R); d=un(a-b); tubo(m,[a-d*.02,a+d*.03],[.31,.30],8,rgb('#c99f66'),R); tubo(m,[mix(a,b,.45),mix(a,b,.42)+V(0,-.35,.62)],[.12,.05],5,TR,R)
    for k in range(9): u=.08+.84*R.rand(); p=mix(a,b,u)+V(0,(R.rand()-.6)*.3,.33); pedra(m,p,(.32,.2,.07),MUS*(.9+.2*R.rand()),R,12)
    for k in range(4): cogu(m,mix(a,b,.2+.17*k)+V(0,-.34,.08),.16+.05*R.rand(),R,rgb('#d9a55c'))
    return m
def cogu(m,p,r,R,cor):
    tubo(m,[p,p+V(0,0,r*1.25)],[r*.30,r*.24],6,rgb('#efe4cc'),R,topo=False); n=8; o=p+V(0,0,r*1.1); P=[o+V(0,0,r*.85)]+[o+V(math.cos(6.283*k/n)*r*.62,math.sin(6.283*k/n)*r*.62,r*.55) for k in range(n)]+[o+V(math.cos(6.283*k/n)*r,math.sin(6.283*k/n)*r,0) for k in range(n)]+[o+V(0,0,r*.12)]; F=[];C=[]
    for k in range(n): j=(k+1)%n; F+=[(0,1+k,1+j),(1+k,1+n+k,1+n+j,1+j),(1+n+j,1+n+k,1+2*n)]; q=1+(R.rand()-.5)*.12; C+=[cor*1.12*q,cor*q,rgb('#d8c8a4')]
    m.junta(P,F,C)
def cogumelos(s,cor='#c2442f'):
    R=np.random.RandomState(s); m=Malha()
    for k in range(6): t=k*1.9; q=.12+.12*k*.6; cogu(m,V(math.cos(t)*q,math.sin(t)*q,-.02),.24-.028*k,R,rgb(cor))
    return m
def arbusto(s,cores=VERDE,fl=None,e=1.0):
    R=np.random.RandomState(s); m=Malha(); L=[(V(0,0,.52*e),.62*e)]+[(V(math.cos(t)*.62*e,math.sin(t)*.5*e,.36*e),(.40+.14*R.rand())*e) for t in np.arange(5)*1.257+R.rand()]
    for c,r in L: folhas(m,c,(r*1.1,r*1.1,r*.85),cores,R,int(62*r/.5),.30)
    if fl:
        for k in range(16 if fl!='baga' else 22): t=R.rand()*6.28; z=.3+.7*R.rand(); q=(.95-.45*z)*e; p=V(math.cos(t)*q,math.sin(t)*q*.9,(.25+.80*z)*e); flor(m,p,.12 if fl!='baga' else .055,R,rgb('#d23b46' if fl=='baga' else fl),un(V(math.cos(t),math.sin(t),1)),baga=fl=='baga')
    return m
def flor(m,p,r,R,cor,n=V(0,0,1),baga=False):
    if baga: pedra(m,p,(r,r,r),cor,R,10); return
    a=un(np.cross(n,V(.2,1,.1))); b=np.cross(n,a); t0=R.rand()*6
    for k in range(5): t=t0+k*1.2566; d=a*math.cos(t)+b*math.sin(t); e=np.cross(n,d); m.junta([p,p+d*r*.6+e*r*.36+n*r*.25,p+d*r+n*r*.18,p+d*r*.6-e*r*.36+n*r*.25],[(0,1,2),(0,2,3)],[cor*1.05,cor*.93])
    m.junta([p+n*r*.32]+[p+(a*math.cos(k*1.2566)+b*math.sin(k*1.2566))*r*.24+n*r*.18 for k in range(5)],[(0,1+k,1+(k+1)%5) for k in range(5)],[rgb('#f5c542')]*5)
def lamina(m,p,d,h,w,cor,cla,dob=.4):
    b=V(-d[1],d[0],0); q=p+V(0,0,h*.55)+d*h*dob*.35; t=p+V(0,0,h)+d*h*dob; m.junta([p-b*w,p+b*w,q+b*w*.75,q-b*w*.75,t],[(0,1,2,3),(3,2,4)],[cor,cla])
def capim(s,h=.42,n=13,c=('#4d8433','#8fbe48'),r=.20,fl=None):
    R=np.random.RandomState(s); m=Malha(); a,b=rgb(c[0]),rgb(c[1])
    for k in range(n): t=R.rand()*6.28; q=r*R.rand()**.6; d=V(math.cos(t),math.sin(t),0); lamina(m,d*q-V(0,0,.02),d,h*(.65+.6*R.rand()),.045,a*(.9+.2*R.rand()),b*(.92+.16*R.rand()),.25+.5*R.rand())
    if fl:
        for k in range(5): t=R.rand()*6.28; q=r*1.3*R.rand(); p=V(math.cos(t)*q,math.sin(t)*q,0); H=h*(.95+.5*R.rand()); tubo(m,[p,p+V(0,0,H)],[.016,.012],4,a,R,topo=False); flor(m,p+V(0,0,H),.105,R,rgb(fl),un(V(0,-.5,1)))
    return m
def samambaia(s,c=('#2f6a38','#6aa845')):
    R=np.random.RandomState(s); m=Malha(); a,b=rgb(c[0]),rgb(c[1])
    for k in range(9):
        t=k*.698+R.rand()*.3; d=V(math.cos(t),math.sin(t),0); e=V(-d[1],d[0],0); L=.72*(.8+.35*R.rand()); N=6; pt=lambda u:d*L*u+V(0,0,L*(.95*u-.88*u*u)+.02)
        for i in range(N):
            u=(i+.6)/N; p=pt(u); w=L*.30*math.sin(math.pi*min(1,u*.86+.12)); q=pt(min(1,u+.20))
            for sg in(1,-1): m.junta([p,p+e*sg*w+d*w*.45-V(0,0,w*.16),q],[(0,1,2) if sg>0 else (2,1,0)],[mix(a,b,u*.8+R.rand()*.2)*(1.05 if sg>0 else .88)])
    return m
def rocha(s,r,n=30,cor=PED,musgo=MUS,extra=0):
    R=np.random.RandomState(s); m=Malha(); pedra(m,V(0,0,r[2]*.25),r,cor,R,n,musgo)
    for k in range(extra): t=k*2.2+R.rand(); q=.8+.25*R.rand(); f=.28+.22*R.rand(); pedra(m,V(math.cos(t)*r[0]*q,math.sin(t)*r[1]*q-.1,r[2]*f*.2),(r[0]*f,r[1]*f,r[2]*f),cor*(.92+.14*R.rand()),R,18,musgo if k%2 else None)
    return m
def bloco(m,c,rx,ry,h,cor,R,topo,lados=7,tomba=0):
    # coluna larga de pedra: base mais aberta, quina no meio e topo quase plano com relva
    P=[];ph=R.rand()*6; J=[(1+(R.rand()-.5)*.26) for _ in range(lados)]
    for z,e in((-.1,1.10),(h*(.34+.1*R.rand()),1.02),(h*(.72+.08*R.rand()),.95),(h,.80)):
        for k in range(lados): t=ph+6.2832*k/lados; q=e*J[k]*(1+(R.rand()-.5)*.09); P.append(np.array(c)+V(math.cos(t)*rx*q+tomba*z,math.sin(t)*ry*q,z+(R.rand()-.5)*.12*(z>0)*h*.18))
    P.append(np.mean(P[-lados:],0)+V(0,0,.10)); F=[];C=[]
    for a in range(3):
        for k in range(lados): u,v=a*lados+k,a*lados+(k+1)%lados; F+=[(u,v,v+lados),(u,v+lados,u+lados)]; q=cor*(.90+.18*R.rand())*(.90+.06*a); C+=[q,q*(.95+.08*R.rand())]
        if a==2:
            for k in range(lados): F.append((a*lados+lados+k,a*lados+lados+(k+1)%lados,4*lados)); C.append(topo*(.92+.16*R.rand()))
    m.junta(P,F,C)
def paredao(s,L=5.2,H=4.4):
    R=np.random.RandomState(s); m=Malha(); C_=rgb('#85827f'); G_=rgb('#5f8440')
    for k in range(3): x=-L/2+L*(k+.5)/3; bloco(m,(x+(R.rand()-.5)*.3,.75+R.rand()*.4,0),L*.24,1.25,H*(.84+.3*R.rand()),C_,R,G_,7)
    for k in range(3): x=-L/2+L*(k+.35+.3*R.rand())/3; bloco(m,(x,-.35-R.rand()*.35,0),L*(.13+.05*R.rand()),.80,H*(.34+.26*R.rand()),C_*1.05,R,G_,6)
    for k in range(5): x=-L/2+L*R.rand(); q=.22+.3*R.rand(); pedra(m,V(x,-1.15-R.rand()*.4,q*.2),(q*1.2,q,q*.8),C_*(1+.1*R.rand()),R,16,MUS)
    return m
def junco(s):
    R=np.random.RandomState(s); m=Malha(); 
    for k in range(15): t=R.rand()*6.28; q=.30*R.rand()**.5; d=V(math.cos(t),math.sin(t),0); lamina(m,d*q,d,1.0*(.7+.6*R.rand()),.04,rgb('#4c7a3a'),rgb('#8fb450'),.25)
    for k in range(4): t=R.rand()*6.28; p=V(math.cos(t)*.18,math.sin(t)*.18,0); h=1.05+.35*R.rand(); tubo(m,[p,p+V(0,0,h)],[.02,.015],4,rgb('#5c7f3c'),R); tubo(m,[p+V(0,0,h*.80),p+V(0,0,h*.83),p+V(0,0,h*.98),p+V(0,0,h)],[.03,.055,.055,.02],6,rgb('#7a4a28'),R)
    return m
def ninfeia(s):
    R=np.random.RandomState(s); m=Malha()
    for k in range(5):
        t=k*1.3; p=V(math.cos(t)*.48*(k>0),math.sin(t)*.42*(k>0),.01+.004*k); r=.30-.03*k; n=9; a0=R.rand()*6; m.junta([p]+[p+V(math.cos(a0+.35+5.6*i/n)*r,math.sin(a0+.35+5.6*i/n)*r,.02) for i in range(n+1)],[(0,1+i,2+i) for i in range(n)],[mix(rgb('#3f7f3c'),rgb('#86b84a'),R.rand()) for i in range(n)])
    flor(m,V(.05,-.05,.07),.17,R,rgb('#f3b6cf'),V(0,0,1)); flor(m,V(.05,-.05,.10),.11,R,rgb('#ffe3ee'),V(0,0,1)); return m
def tabua(m,a,b,w,h,cor,R):
    a,b=np.array(a,float),np.array(b,float); d=un(b-a); e=un(np.cross(d,V(0,0,1)) if abs(d[2])<.9 else V(1,0,0)); u=np.cross(e,d); P=[p+e*x*w/2+u*y*h/2 for p in(a,b) for x,y in((-1,-1),(1,-1),(1,1),(-1,1))]; m.junta(P,[(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7),(3,2,1,0),(4,5,6,7)],[np.array(cor)*(1+(R.rand()-.5)*.16) for _ in range(6)])
MAD=rgb('#8a5f3a'); MAD2=rgb('#a87a4c')
def cerca(s):
    R=np.random.RandomState(s); m=Malha(); 
    for x in(-1.1,1.1): tubo(m,[V(x,0,-.1),V(x+.02,0,1.05)],[.105,.085],6,MAD,R)
    for z in(.42,.80): tabua(m,(-1.35,-.05+R.rand()*.03,z),(1.35,-.05,z+(R.rand()-.5)*.12),.05,.13,MAD2,R)
    return m
def placa(s):
    R=np.random.RandomState(s); m=Malha(); tubo(m,[V(0,0,-.1),V(.04,0,2.2)],[.10,.075],6,MAD,R)
    for z,x0,x1 in((1.85,-.25,1.05),(1.45,-1.0,.25)): tabua(m,(x0,-.10,z),(x1,-.10,z+.05),.05,.28,MAD2,R); e=x1 if x1>.5 else x0; g=1 if x1>.5 else -1; m.junta([V(e,-.125,z-.13),V(e+g*.24,-.10,z+.03),V(e,-.125,z+.19),V(e,-.07,z+.03)],[(0,1,2),(2,1,3),(3,1,0)],[MAD2*1.05]*3)
    pedra(m,V(.12,-.1,.02),(.22,.18,.14),PED,R,14,MUS); return m
def lampiao(s):
    R=np.random.RandomState(s); m=Malha(); tubo(m,[V(0,0,-.1),V(0,0,2.45)],[.10,.07],6,MAD*.85,R); tubo(m,[V(0,0,2.25),V(.62,0,2.42)],[.05,.04],5,MAD*.85,R); tubo(m,[V(0,0,1.85),V(.36,0,2.33)],[.035,.03],4,MAD*.85,R)
    p=V(.55,0,1.86); f=rgb('#3b3a42'); tubo(m,[p+V(0,0,.50),p+V(0,0,.40),p+V(0,0,.36)],[.03,.17,.18],6,f,R); tubo(m,[p,p+V(0,0,.04)],[.15,.15],6,f,R); tubo(m,[p+V(0,0,.04),p+V(0,0,.36)],[.115,.125],6,rgb('#ffd772')*1.0,R,var=.04); pedra(m,V(.1,-.12,.02),(.2,.18,.15),PED,R,14,MUS); return m
def lenha(s):
    R=np.random.RandomState(s); m=Malha()
    for z,n in((0,5),(1,4),(2,3)):
        for k in range(n): x=(k-(n-1)/2)*.36; y=(R.rand()-.5)*.1; c=V(x,0,.17+z*.31); tubo(m,[c+V(0,-.75+y,0),c+V(0,.75+y,0)],[.17,.165],7,TR,R); tubo(m,[c+V(0,-.765+y,0),c+V(0,-.755+y,0)],[.12,.12],7,rgb('#d0a468'),R)
    return m
def ruina(s):
    R=np.random.RandomState(s); m=Malha(); c=rgb('#a5a39a')
    def bl(x,y,z,a,b,h,g=0): P=np.array([(i*a/2,j*b/2,k*h) for k in(0,1) for i,j in((-1,-1),(1,-1),(1,1),(-1,1))])*(1+(R.rand(8,3)-.5)*.07); q,w=math.cos(g),math.sin(g); P=P@np.array([[q,w,0],[-w,q,0],[0,0,1]])+V(x,y,z); k=c*(.90+.18*R.rand()); m.junta(P,[(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7),(4,5,6,7)],[k,k*.94,k*.9,k*.92,mix(k,MUS,.55 if R.rand()<.5 else .1)])
    for x,H in((-1.35,6),(1.35,4)):
        for k in range(H): bl(x+(R.rand()-.5)*.05,0,k*.5,.78-.02*k,.78-.02*k,.49,(R.rand()-.5)*.12)
    bl(-1.35,0,3.0,1.0,1.0,.26); 
    for k in range(1): t=math.radians(150-k*23); bl(-.05+math.cos(t)*1.35,0,3.05+math.sin(t)*1.0-.35,.5,.66,.42)
    bl(.9,-.95,0,.8,.6,.42,.5); bl(-.4,-.8,0,.5,.45,.34,1.1); bl(1.9,-.5,0,.45,.5,.3,.3); bl(0,.1,-.12,3.8,1.3,.2)
    return m
def ponte(L=6.4,W=3.0):
    R=np.random.RandomState(5); m=Malha(); n=17   # ponte de madeira no eixo x
    arc=lambda u:.42*math.sin(math.pi*u)
    for k in range(n): u=(k+.5)/n; x=-L/2+L*u; tabua(m,(x,-W/2,.16+arc(u)),(x,W/2,.16+arc(u)),L/n*.93,.10,MAD2*(.92+.16*R.rand()),R)
    for y in(-W/2,W/2):
        for k in range(5): u=k/4; x=-L/2+.2+(L-.4)*u; tubo(m,[V(x,y,-.4),V(x,y,1.12+arc(u))],[.11,.09],6,MAD,R)
        for z in(.62,.98):
            for k in range(4): u0,u1=k/4,(k+1)/4; tabua(m,(-L/2+.2+(L-.4)*u0,y,z+arc(u0)),(-L/2+.2+(L-.4)*u1,y,z+arc(u1)),.07,.10,MAD2,R)
    return m
PECAS=dict(
 carv1=lambda:carvalho(1),carv2=lambda:carvalho(2,7.2,1.12,VERDE2,5),carv3=lambda:carvalho(5,9.4,.95,VERDE,7,.5),carv4=lambda:carvalho(8,6.2,1.0,VERDE3,5,.34),anciao=anciao,
 pin1=lambda:pinheiro(1),pin2=lambda:pinheiro(4,11.5,PIN,8),pin3=lambda:pinheiro(7,6.8,PIN,6),bet1=lambda:betula(2),bet2=lambda:betula(6,6.6),
 morta1=lambda:morta(1),toco1=lambda:toco(2),tronco1=lambda:tronco_caido(3),
 arb1=lambda:arbusto(1),arb2=lambda:arbusto(2,VERDE2,'baga',1.15),arb3=lambda:arbusto(3,VERDE3,'#f2f0ff',.9),arb4=lambda:arbusto(4,VERDE,'#c58be8',1.0),
 sam1=lambda:samambaia(1),sam2=lambda:samambaia(2,('#3d7a35','#94bd4a')),
 cap1=lambda:capim(1),cap2=lambda:capim(2,.34,10),cap3=lambda:capim(3,.52,17),cap4=lambda:capim(4,.40,12,('#58863a','#b0c653')),
 flo1=lambda:capim(5,.32,8,fl='#ffffff'),flo2=lambda:capim(6,.34,8,fl='#ffd84a'),flo3=lambda:capim(7,.34,8,fl='#7f9cff'),flo4=lambda:capim(8,.34,8,fl='#ee6d8f'),
 cogu1=lambda:cogumelos(1),cogu2=lambda:cogumelos(4,'#c99349'),
 roc1=lambda:rocha(1,(.95,.75,.75),extra=3),roc2=lambda:rocha(2,(1.5,1.1,1.35),36,extra=4),roc3=lambda:rocha(3,(.5,.42,.36)),roc4=lambda:rocha(4,(2.3,1.6,2.1),44,extra=6),roc5=lambda:rocha(6,(.26,.22,.17),16,musgo=None),
 par1=lambda:paredao(1),par2=lambda:paredao(2,5.2,5.4),par3=lambda:paredao(4,4.6,3.4),
 junco1=lambda:junco(1),ninf1=lambda:ninfeia(1),cerca1=lambda:cerca(1),placa1=lambda:placa(1),lamp1=lambda:lampiao(1),lenha1=lambda:lenha(1),ruina1=lambda:ruina(2),**{f'ponte{k+1}':(lambda a=a:Malha().mais(ponte(5.6,3.2),r=math.radians(a))) for k,a in enumerate(__import__('angulos').ANG)})
