# cabeca facetada, medida na folha do dono: x = px-411 (frente), z = 387-py (0 = queixo), d = px-410 (lado, + = nariz)
from malha import *
S=.00098; Z0=1.425; W=lambda x,d,z:V(x*S,-d*S+.012,Z0+z*S)
def uvr(p): x=p[0]/S; z=(p[2]-Z0)/S; return cel(0,min(max(.5+x/300,0),1),min(max((275-z)/400,0),1))
def cab(P,F,osso=[('head',1.)],esp=True,uv=uvr):   # P meio rosto (x>=0); espelha
    m=M()
    for k in((1,-1) if esp else (1,)):
        I={n:m.v(W(p[0]*k,p[1],p[2]),osso) for n,p in P.items()}
        for f in F: f=f.split() if k==1 else f.split()[::-1]; ids=[I[n] for n in f]; m.f(ids,[uv(m.P[i]) for i in ids])
    return m
def cabelo_uv(m,i0,ton=0):   # cor por inclinacao da face: em cima clara, embaixo escura
    for j in range(i0,len(m.F)):
        P=np.array([m.P[i] for i in m.F[j]]); n=np.cross(P[1]-P[0],P[2]-P[0]); n=n/max(np.linalg.norm(n),1e-12); e=float(np.clip(.44-.46*n[2]+.10*n[1]+ton,.04,.93)); c=P.mean(0); m.UV[j]=[cel(6,((q[0]*2.1+q[1]*1.7)*1.3)%1*.0+.5+(q-c)[0]*1.6+(q-c)[1]*1.4,float(np.clip(e-(q-c)[2]*1.1,.02,.97))) for q in P]
def orienta(m,i0,c):
    c=np.array(c)
    for j in range(i0,len(m.F)):
        P=np.array([m.P[i] for i in m.F[j]]); n=np.cross(P[1]-P[0],P[2]-P[0])
        if n@(P.mean(0)-c)<0: m.F[j]=m.F[j][::-1]
TOM=dict(c=.10,m=.30,e=.62,x=.82)   # claro, medio, escuro, bem escuro
def placa(m,P,F,osso,k=1):   # F: 'tom centro v v v...' ; centro = letra do dicionario de centros para virar a face para fora
    I={}
    for l in F:
        t,cn,*f=l.split(); q=[V(P[n][0]*k,*P[n][1:]) for n in f]; c=V(*CEN[cn])*V(k,1,1); n_=np.cross(q[1]-q[0],q[2]-q[0]); nn=V(n_[0],-n_[1],n_[2])
        w=[W(*p) for p in q]; n_=np.cross(w[1]-w[0],w[2]-w[0]); ce=W(*c)
        if n_@(np.mean(w,0)-ce)<0: w=w[::-1]
        for p in w:
            h=tuple(np.round(p,6)); I.setdefault(h,None)
            if I[h] is None: I[h]=m.v(p,osso)
        ct=np.mean(w,0); g=cn
        if cn=='h' and f[0][0]=='A' and f[-1][0] in'A': g='A'
        if cn=='h' and sum(x[0]=='L' for x in f)>=3: g='L'
        nn_=un(np.cross(w[1]-w[0],w[2]-w[0])); dv=W(*DIR[g])-W(0,0,0); dv=un(dv*V(k,1,1)); e=un(dv-nn_*(dv@nn_)); pp=np.cross(nn_,e); pp=pp*(1 if pp[2]+.3*pp[0]*k>=0 else -1); u0=(len(m.F)*.173)%.45+.22
        m.f([I[tuple(np.round(p,6))] for p in w],[cel(6,float(np.clip(u0+(p-ct)@pp*1.25,.01,.99)),float(np.clip(TOM[t]+(p-ct)@e*1.0,.02,.97))) for p in w])
DIR=dict(A=(-150,-300,-190),L=(110,-250,-170),D=(-110,-170,-120),E=(-75,-110,-90),F=(0,-20,-200),T=(20,-90,-110),h=(0,-160,-230))   # fios de cada mecha
CEN=dict(h=(0,-40,190),A=(-120,-50,205),L=(105,-60,190),D=(-140,-140,40),E=(-125,-130,-30),F=(0,-160,10),T=(0,60,300))
def brow(m):
    n=len(m.F)//2
    for a,b,x in((0,n,46),(n,2*n,-46)):
        for j in range(a,b):
            P=np.array([m.P[i] for i in m.F[j]]); q=np.cross(P[1]-P[0],P[2]-P[0])
            if q@(P.mean(0)-W(x,104,208))<0: m.F[j]=m.F[j][::-1]
    for j in range(len(m.F)): m.UV[j]=[cel(6,.3,.78+.02*i) for i in range(len(m.F[j]))]
def solta(m,E,osso,k=1,ton=.16):   # E: (x,d,z,meia largura); ultima = ponta. Quina para fora
    C=[W(e[0]*k,*e[1:3]) for e in E]; cen=W(0,-40,190); R=[]
    for i,e in enumerate(E[:-1]):
        t=un(C[i+1]-C[max(i-1,0)]); o=un(C[i]-cen); o=un(o-t*(o@t)); b=np.cross(t,o); h=e[3]*S*1.45; R.append([m.v(q,osso) for q in(C[i]+b*h,C[i]+o*h*.75,C[i]-b*h,C[i]-o*h*.5)])
    tp=m.v(C[-1],osso); n=len(R)
    for i in range(n):
        for q in range(4):
            a,b=R[i][q],R[i][(q+1)%4]; c=[a,b,tp] if i==n-1 else [a,b,R[i+1][(q+1)%4],R[i+1][q]]; P=np.array([m.P[z] for z in c]); nn=np.cross(P[1]-P[0],P[2]-P[0]); fora=P.mean(0)-(np.mean([m.P[z] for z in R[i]],0)+(m.P[tp] if i==n-1 else np.mean([m.P[z] for z in R[i+1]],0)))/2
            v0=ton+(.0 if q==0 else .20 if q==1 else .6); uv=[(.965,v0+i*.10),(.975,v0+i*.10)]+([(.97,v0+.16+i*.1)] if i==n-1 else [(.975,v0+.1+i*.1),(.965,v0+.1+i*.1)]); uv=[cel(6,a_,min(b_,.95)) for a_,b_ in uv]
            m.f(c if nn@fora>0 else c[::-1],uv if nn@fora>0 else uv[::-1])
def monta_cabeca():
    P=dict(h0=(0,86,268),h1=(40,84,266),h2=(76,62,262),t1=(86,46,215),
      g0=(0,122,212),b0=(9,120,212),b1=(48,116,216),b2=(84,84,208),
      n0=(0,130,192),n1=(10,124,192),e1=(26,112,204),e2=(72,98,204),e3=(76,92,184),e4=(26,108,182),
      n2=(0,166,144),n3=(20,146,146),n4=(23,126,138),n5=(0,136,134),
      c1=(44,116,160),c2=(80,86,168),c3=(98,30,172),ea=(100,0,176),
      m0=(0,148,116),m1=(26,142,114),m2=(52,124,116),l0=(0,146,104),l1=(26,140,103),
      q0=(0,140,80),q1=(40,130,78),c4=(66,112,112),
      j1=(92,58,96),j2=(97,4,96),j3=(95,6,46),j4=(62,98,24),j5=(24,136,14),j6=(0,138,14),
      p1=(0,60,8),p2=(62,30,30),tt=(98,-40,176),tn=(92,-60,90),ts=(84,20,262),tb=(70,-70,250))
    F=['h0 g0 b0 h1','h1 b0 b1','h1 b1 b2 h2','h2 b2 t1','g0 n0 n1 b0','b0 n1 e1','b0 e1 b1','b1 e1 e2 b2','e1 e4 e3 e2','n1 e4 e1','b2 e2 e3 c2','n0 n2 n3','n0 n3 n1','n1 n3 n4 e4','n2 n5 n4','n2 n4 n3','e4 n4 c1','e4 c1 e3','e3 c1 c2','b2 c2 c3 t1','t1 c3 ea','n5 m0 m1 n4','n4 m1 m2 c1','c1 m2 c4 c2','m0 l0 l1 m1','m1 l1 m2','l0 q0 q1 l1','l1 q1 c4 m2','c2 c4 j1 c3','c3 j1 j2 ea','j1 j3 j2','c4 q1 j4','c4 j4 j1','j1 j4 j3','q0 j6 j5 q1','q1 j5 j4','j6 p1 j5','j5 p1 p2 j4','j4 p2 j3','j3 p2 j2','ea j2 tn tt','t1 ea tt ts','h2 t1 ts','ts tt tb','j2 p2 tn']
    ca=cab(P,F)
    # nariz, queixo etc. ja facetados; pescoco de 8 lados
    pes=loft([dict(c=W(0,d,z),rx=rx*S,rf=rf*S,rb=rb*S,v=v,p=2.6) for z,d,rx,rf,rb,v in((70,-12,84,44,60,0),(-20,4,92,64,84,.4),(-110,-4,106,78,100,1.))],8,0,[('neck_01',.6),('head',.4)],rec=(0,.90,1,1.),fase=.5); ca.junta(pes); q0=len(ca.F)
    # barbicha
    B=dict(a=(0,148,78),b=(19,147,58),c=(42,138,36),d=(40,122,18),e=(0,152,-2),f=(0,170,32),g=(0,116,6)); m=cab(B,['a f b','b f c','c f e','c e d','a b c d g','d e g'],uv=lambda p:(0,0)); orienta(m,0,W(0,140,34)); cabelo_uv(m,0,.50); ca.junta(m)
    # sobrancelhas e costeleta
    B=dict(a=(7,133,194),b=(8,134,208),c=(64,118,224),d=(88,86,204),e=(68,110,205),ai=(7,112,194),bi=(8,112,208),ci=(64,100,224),ei=(68,92,205)); m=cab(B,['a e d c b','b c ci bi','a ai ei e','e ei d','c d ci','a b bi ai'],uv=lambda p:(0,0)); brow(m); ca.junta(m)
    B=dict(a=(99,28,212),b=(101,-14,214),c=(106,10,128),d=(105,30,128),e=(107,8,190)); m=cab(B,['a b e','a e c d','b c e'],uv=lambda p:(0,0)); cabelo_uv(m,0,.42); ca.junta(m)
    # orelha
    o=M(); b=[('head',1.)]; E=[(98,6,166),(118,-2,184),(140,-30,182),(144,-46,150),(130,-44,112),(108,-22,96),(98,2,104)]; I=[o.v(W(*p),b) for p in E]; c=o.v(W(112,-8,142),b); K=[o.v(W(p[0]-14,p[1]-22,p[2]),b) for p in E]
    for i in range(7): j=(i+1)%7; j0=len(o.F); o.f((I[i],I[j],c),[uvr(o.P[q]) for q in(I[i],I[j],c)]); o.f((I[i],K[i],K[j],I[j]),[uvr(o.P[q]) for q in(I[i],K[i],K[j],I[j])])
    # ---- cabelo: planos medidos na folha ----
    h=M(); hb=[('head',1.)]; bx=[('head',.8),('spine_03',.2)]
    cl=loft([dict(c=W(0,d,z),rx=rx*S,rf=rf*S,rb=rb*S,p=2.4) for z,rx,rf,rb,d in[(335,40,60,40,-10),(300,78,86,100,-20),(262,92,102,130,-30),(190,100,-24,140,-26),(110,86,-50,118,-26)]],8,6,'head',tampa=(1,1),fase=.5); cabelo_uv(cl,0,.30); h.junta(cl)
    P=dict(A1=(-30,43,368),A2=(0,117,345),A3=(39,60,357),V=(-11,108,317),A4=(-38,98,277),A5=(-91,55,212),A5u=(-89,66,240),A6=(-162,-92,192),A7=(-219,-160,158),A8=(-188,-227,104),A9=(-140,-137,86),A10=(-196,-167,116),A11=(-86,10,320),A12=(-192,-138,238),
      B1=(-134,-134,318),B2=(-129,-172,253),B3=(-140,-120,272),K1=(43,-10,357),K2=(-17,-10,362),K3=(66,-70,334),K4=(96,-130,308),K5=(-27,-62,344),K6=(-87,-172,268),K7=(70,-200,223),K8=(-49,-207,195),K9=(-132,-196,188),K10=(-39,-176,98),K11=(36,-176,106),K12=(107,-172,165),
      L2=(66,66,300),L3=(56,92,272),L4=(26,108,340),M=(1,96,264),L5=(103,22,312),L6=(119,10,269),L7=(128,-8,238),L8=(76,72,257),L9=(163,-110,205),L10=(178,-186,149),L11=(136,-70,172),L12=(88,48,222),L13=(147,-196,98),L14=(116,-74,112),i1=(-84,-40,150),i2=(86,0,190))
    placa(h,P,['c T A1 A2 A3','c h A1 A11 A5u A2','c h A11 A12 A6 A5u','c A A12 A7 A6','c A A12 A8 A7','m A A6 A7 A10','m A A7 A8 A10','e A A2 A5u A4','e A A5u A5 A4','e A A5u A6 A5','e A A6 A9 A5','e A A6 A10 A9','x A A10 A8 A9','x T A2 A4 V','x A A5 A9 i1',
      'c h A1 B1 A11','c h A1 K5 B1','c h A1 K2 K5','c h A1 A3 K1 K2','e h A11 B1 B3','e h A11 B3 A12','e h B1 B2 B3','e h B3 B2 A12','m h K5 K6 B1','e h B1 K6 B2',
      'c h K1 K3 K5 K2','c h K3 K4 K6 K5','c h K4 K7 K8 K6','m h K7 K12 K11 K8','m h K8 K11 K10','e h K8 K10 K9 K6','e h K4 K12 K7','c h B2 K6 K9 A12','c h A12 K9 A8','x h K9 K10 A9 A8',
      'c T A2 A3 L2 L4','c T L4 L2 L3','e T A2 L4 V','e T V L4 L3 M','x T V M A4',
      'c h A3 K1 K3 L5 L2','c h L2 L5 L6 L3','m h L3 L6 L7 L8','c h L5 K3 K4 L6','c h L6 K4 L9 L7','c h L8 L7 L9 L11 L12','c L L9 L10 L11','m h K4 L9 K12','m h K12 L9 L10','e L L11 L10 L13','e L L11 L13 L14','e L L12 L11 L14','x L L12 L14 i2','x h K12 L10 L13 K11'],hb)
    D=dict(D1=(-104,-45,122),D2=(-160,-130,92),D3=(-205,-188,70),D4=(-224,-238,-2),D5=(-195,-214,-37),D6=(-158,-122,44),D7=(-116,-80,22),D8=(-104,-56,70),D9=(-70,-172,112),D10=(-134,-224,-46),D11=(-103,-214,45),D12=(-64,-168,16))
    E_=dict(E1=(-92,-72,18),E2=(-172,-176,-14),E3=(-166,-192,-84),E4=(-98,-84,-34),E5=(-140,-128,-28),E6=(-98,-150,-72),E7=(-70,-150,24))
    for k in(1,-1):
        placa(h,D,['c D D1 D2 D6 D8','c D D2 D3 D4 D6','e D D6 D4 D5','e D D6 D5 D7 D8','c D D1 D9 D2','c D D2 D9 D3','c D D9 D11 D4 D3','m D D11 D10 D4','x D D4 D10 D5','e D D9 D12 D11','e D D11 D12 D10','x D D5 D10 D12 D7'],bx,k)
        placa(h,E_,['m E E1 E2 E5','m E E2 E3 E5','e E E1 E5 E4','e E E5 E3 E6 E4','e E E2 E7 E6 E3','m E E1 E7 E2'],bx,k)
    F=dict(a=(38,-174,112),b=(-40,-174,106),c=(-57,-206,0),d=(0,-212,-52),e=(55,-206,-2),f=(0,-188,-92),g=(-67,-180,-30),h=(67,-180,-30),i=(52,-130,60),j=(-52,-130,60),u=(0,-124,-10))
    placa(h,F,['c F a e d c b','e F e h f d','e F d f g c','m F a i h e','m F b c g j','x F h u f','x F f u g','x F i u h','x F j g u'],bx)
    # mechas soltas por cima dos blocos
    solta(h,[(-34,98,296,7),(-84,78,246,17),(-140,8,196,17),(-190,-86,146,13),(-232,-150,120,0)],hb)
    solta(h,[(46,82,296,6),(96,44,252,16),(146,-30,206,16),(182,-120,160,12),(212,-176,138,0)],hb)
    solta(h,[(-12,-60,344,8),(-24,-136,300,18),(-30,-198,226,18),(-16,-196,150,14),(-34,-212,92,0)],hb)
    for k in(1,-1):
        solta(h,[(112,-64,116,6),(166,-134,88,15),(206,-196,48,12),(246,-226,34,0)],bx,k)
        solta(h,[(84,-176,92,8),(118,-206,46,16),(142,-222,2,12),(140,-232,-60,0)],bx,k)
        solta(h,[(96,-66,26,5),(136,-110,0,13),(168,-160,-46,10),(196,-190,-58,0)],bx,k)
    solta(h,[(22,-178,84,8),(24,-200,30,15),(12,-206,-28,12),(26,-200,-88,0)],bx)
    return ca,o,h
