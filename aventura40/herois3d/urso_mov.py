"""Movimento da forma de urso: esqueleto em 3D (coluna a partir do quadril, patas por alvo), passada do urso6 e pelo/barriga com atraso de mola.
Graus: + levanta o nariz; guinada + vira para a esquerda do urso (E). Medidas em unidades do bicho (x ES = metros).
Pata no chao: fx fora, fy tras, fz alto, fa calcanhar sobe. Pata no ar (fw=1): ax fora, ay frente, az alto, a partir do ombro; fl dobra a mao para a palma; ft palma para dentro; co = cotovelo para fora."""
import numpy as np,math
from scipy.spatial.transform import Rotation as Ro
from scipy.interpolate import PchipInterpolator
import urso_fen as u, urso_base as ub
from urso_base import *
import fera
G=ub.G; J=u.JM; ES=u.ES; S3=A(ES,ES,ES); Un=lambda v:np.asarray(v,float)/max(np.linalg.norm(v),1e-9)
G.APOIO=dict(FE=(.152,.27),FD=(.208,.27),TE=(.640,.26),TD=(.705,.26)); G.CEN=(-.392,.196); G.rola=(.55,.50); G.sai=(38,40)
G.ar=(lambda q:[(0,q,.0,38,0),(.12,q+.080,.060,78,40),(.28,q+.080,.135,112,90),(.46,q-.110,.165,112,104),(.64,-.150,.165,70,72),(.80,-q-.120,.130,18,18),(.91,-q-.085,.060,-4,-8),(1,-q,0,0,0)],lambda q:[(0,q,.0,40,0),(.12,q+.100,.070,74,44),(.28,q+.130,.140,84,74),(.46,q-.050,.150,66,62),(.64,-.120,.125,34,32),(.80,-q-.105,.085,6,2),(.91,-q-.070,.036,-8,-10),(1,-q,0,0,0)])
G.arv=(((.30,230,130),(-.42,30,50)),((.30,200,130),(-.40,20,30)))
BRA=lambda D,ld:[(0,2,11,-.018,-.026),(D*.5,2,0,0,.036),(D,8,-13,.014,.016),(D+.15*ld,44,-12,.014,.002),(D+.38*ld,72,-3,.004,-.010),(D+.60*ld,60,9,-.010,-.012),(D+.80*ld,18,16,-.022,-.030)]
ZERO=dict(x=0,y=0,z=0,pit=0,rol=0,yaw=0,anc=0,lom=0,pei=0,peiy=0,peir=0,n1=0,n2=0,cb=0,cy=0,cr=0,jaw=0,ore=0,rab=0)
PAT=dict(fx=0,fy=0,fz=0,fa=0,fd=2,fg=0,fw=0,ax=.1,ay=.2,az=-.3,fl=0,ft=0,co=0,es=0,ey=0,ez=0,hx=0,hy=0,hz=0,ha=0,hg=0)
for k,v in PAT.items():
    for L in 'ED': ZERO[k+L]=v
def abre_(d):
    """chave sem lado vale para os dois"""
    o={}
    for k,v in d.items():
        if k in ZERO: o[k]=v
        else: assert k in PAT,k; o[k+'E']=v; o[k+'D']=v
    return o
def quadro_(d): t=np.linalg.norm; x=Un(d[0]); z=Un(np.cross(x,d[1])); return np.stack([x,np.cross(z,x),z],1)
def osso(a,b,n,A_,B_,N_):
    """gira o osso a->b (normal n do plano da dobra) para A_->B_ (normal N_)"""
    R=quadro_((b-a,n))@quadro_((B_-A_,N_)).T; R=quadro_((B_-A_,N_))@quadro_((b-a,n)).T; M=np.eye(4); M[:3,:3]=R; M[:3,3]=A_-R@a; return M
pt=lambda M,p:M[:3,:3]@p+M[:3,3]
def so(R): return Ro.from_matrix(R)
def gira(w,Ra,Rb): a=so(Ra); return (a*Ro.from_rotvec((a.inv()*so(Rb)).as_rotvec()*w)).as_matrix()
FALTA=[0]
def pose(p):
    p={**ZERO,**p}; B={}; P=rz(p['yaw'])@ry(p['rol'])@rx(-p['pit']); B['garupa']=em(J['garupa'],P); B['lombo']=B['garupa']@em(J['lombo'],rx(-p['lom'])); B['peito']=B['lombo']@em(J['peito'],rx(-p['pei'])@rz(p['peiy'])@ry(p['peir']))
    an=A(0,-.03,.60)*ES; d=(an-pt(B['peito'],an))*p['anc']+A(p['x'],p['y'],p['z'])*ES
    for k in('garupa','lombo','peito'): B[k]=tr(d)@B[k]
    B['pesc1']=B['peito']@em(J['pesc1'],rx(-p['n1'])@rz(p['cy']*.3)); B['pesc2']=B['pesc1']@em(J['pesc2'],rx(-p['n2'])@rz(p['cy']*.3)); B['cabeca']=B['pesc2']@em(J['cabeca'],rx(-p['cb'])@rz(p['cy']*.4)@ry(p['cr'])); B['queixo']=B['cabeca']@em(J['queixo'],rx(p['jaw']))
    for s,L in((1,'E'),(-1,'D')):
        B['orelha'+L]=B['cabeca']@em(J['orelha'+L],rx(p['ore'])@ry(-s*p['ore']*.4)); g=lambda k:p[k+L]
        # ---- dianteira
        E=B['peito']@tr(A(0,g('ey'),g('ez'))*ES)@em(J['escap'+L],rx(-g('es'))); B['escap'+L]=E; o0,c0,j0,b0=[J[k+L] for k in('umero','antebr','canela','pataf')]; om=pt(E,o0); pad=A(s*u.XF*u.LX,u.PF[0]*ES,0); q=pad+A(s*g('fx'),g('fy'),g('fz')+.165*max(0,S(rad(g('fa')+g('fg')))))*ES; Rg=rx(g('fa'))[:3,:3]; w=g('fw'); alvo=(q+Rg@(b0-pad))*(1-w)+(om+A(s*g('ax'),-g('ay'),g('az'))*ES)*w
        l1=np.linalg.norm(c0-o0); a1=np.linalg.norm(j0-c0); a2=np.linalg.norm(b0-j0); db=rad(max(1.5,g('fd'))); l2=math.sqrt(a1*a1+a2*a2+2*a1*a2*Co(db)); v=alvo-om; D=np.linalg.norm(v); mx=(l1+l2)*.997
        if D>mx: FALTA[0]=max(FALTA[0],(D-mx)*(1-w)); alvo=om+v/D*mx; D=mx
        if D<abs(l1-l2)*1.05+.02: D=abs(l1-l2)*1.05+.02; alvo=om+Un(v)*D
        r=Un(alvo-om); po=Un(A(0,1,0)*(1-w)+A(s*(.35+g('co')),.45,-.75)*w+A(s*g('co')*(1-w),0,0)); N=Un(np.cross(r,po)); f=np.cross(N,r); ca=(l1*l1+D*D-l2*l2)/(2*l1*D); ca=np.clip(ca,-1,1); co=om+(r*ca+f*math.sqrt(1-ca*ca))*l1; uu=Un(alvo-co); h=math.atan2(a2*S(db),a1+a2*Co(db)); nf=np.cross(N,uu); jo=co+(uu*Co(h)-nf*S(h))*a1; X=A(1,0,0)
        B['umero'+L]=osso(o0,c0,X,om,co,N); B['antebr'+L]=osso(c0,j0,X,co,jo,N); B['canela'+L]=osso(j0,b0,X,jo,alvo,N)
        Ra=B['canela'+L][:3,:3]@(rz(s*g('ft'))@rx(g('fl')))[:3,:3]; R=gira(w,Rg,Ra); M=np.eye(4); M[:3,:3]=R; M[:3,3]=alvo-R@b0; B['pataf'+L]=M; Mg=tr(q)@rx(g('fa')+g('fg'))@tr(-pad)
        if w<.001: B['dedof'+L]=Mg
        else: dj=J['dedof'+L]; B['dedof'+L]=M@em(dj,rx(g('fg')))
        # ---- traseira (calcanhar no chao)
        o0,c0,j0,b0=[J[k+L] for k in('coxa','gaskin','metat','patat')]; om=pt(B['garupa'],o0); pad=A(s*u.XT*u.LX,u.PT[0]*ES,0); q=pad+A(s*g('hx'),g('hy'),g('hz')+.118*max(0,S(rad(g('ha')+g('hg')))))*ES; Rg=rx(g('ha'))[:3,:3]; bo=q+Rg@(b0-pad); ja=bo+rx(g('ha')*.80)[:3,:3]@(j0-b0); l1=np.linalg.norm(c0-o0); l2=np.linalg.norm(j0-c0); v=ja-om; D=np.linalg.norm(v); mx=(l1+l2)*.997
        if D>mx: FALTA[0]=max(FALTA[0],D-mx); ja=om+v/D*mx; D=mx
        r=Un(ja-om); po=Un(A(s*.20,-1,.15)); N=Un(np.cross(po,r)); f=np.cross(r,N); f=f if f@po>0 else -f; ca=np.clip((l1*l1+D*D-l2*l2)/(2*l1*D),-1,1); so_=om+(r*ca+f*math.sqrt(1-ca*ca))*l1
        B['coxa'+L]=osso(o0,c0,X,om,so_,N); B['gaskin'+L]=osso(c0,j0,X,so_,ja,N); B['metat'+L]=osso(j0,b0,X,ja,bo,X); M=tr(q)@rx(g('ha'))@tr(-pad); B['patat'+L]=M; B['dedot'+L]=tr(q)@rx(g('ha')+g('hg'))@tr(-pad)
    B['cauda']=B['garupa']@em(J['cauda'],rx(-p['rab'])); return B
def molas(Q,dt,laco):
    """pelo do manto, papada, barriga e cauda: mola puxada pelo corpo, chega atrasada"""
    CF=dict(mantoC=(3.0,.42,9),mantoE=(2.5,.38,13),mantoD=(2.5,.38,13),nuca=(3.2,.42,8),papada=(2.6,.40,10),barriga=(2.8,.30,.045),cauda=(3.2,.3,30)); n=len(Q); sub=6; h=dt/sub
    for k,(pa,j,t) in u.MOLES.items():
        fr,ze,lim=CF[k]; w0=TAU*fr; pj=J[k]; tp=A(*t)*u.K3 if t else pj; B0=[q[k] if k=='cauda' else q[pa] for q in Q]; T=np.array([pt(b,tp) for b in B0]); x=T[0].copy(); v=np.zeros(3); O=[None]*n
        for volta in range(4 if laco else 1):
            for i in range(n):
                a=T[i-1] if (i or laco) else T[0]
                for s in range(sub): al=a+(T[i]-a)*(s+1)/sub; v+=((al-x)*w0*w0-v*2*ze*w0)*h; x=x+v*h
                O[i]=x.copy()
        for i in range(n):
            b=B0[i]
            if not t: d=O[i]-T[i]; l=np.linalg.norm(d); Q[i][k]=tr(d*min(1,lim/max(l,1e-9)) if 1 else d)@b; continue
            o=pt(b,pj); a=Un(T[i]-o); c=Un(O[i]-o); e=np.cross(a,c); g=math.degrees(math.asin(min(1,np.linalg.norm(e)))); g=lim*math.tanh(g/lim); R=np.eye(4); R[:3,:3]=Ro.from_rotvec(Un(e)*rad(g)).as_matrix() if g>1e-4 else np.eye(3); Q[i][k]=em(o,R)@b
def chaves(K,laco=0,T=None):
    """K=[(t,dict)] cada chave parte da anterior; curva sem passar do ponto"""
    ks=[]; at=dict(ZERO); C=sorted({k for _,d in K for k in abre_(d)}|set())
    for t,d in K: at={**at,**abre_(d)}; ks.append((t,dict(at)))
    t=np.array([k[0] for k in ks]); I={k:PchipInterpolator(t,[q[1][k] for q in ks]) for k in C}; a,b=t[0],t[-1]; return lambda x:{k:float(f(np.clip(x,a,b))) for k,f in I.items()}
def passada(f,at=0.):
    """galope pesado: maos quase juntas, pes passam por perto; coluna fecha e abre, corpo rola"""
    w=TAU*f; est=Co(w-TAU*.06); pit=5.6*Co(w+.35); gar=-2+13*est; p=dict(anc=1,z=.036*S(2*w+.6)+.010,pit=pit-gar,lom=gar*.45,pei=gar*.55,rol=3.2*S(w-.9),peiy=3.5*S(w-1.2)*.5,yaw=-1.8*S(w-1.2)); n1=pit*1.05+8+3*S(2*w-.8); n2=pit*.10+3+2*S(2*w-1.3); al=6-3*S(2*w-1.6); p.update(n1=-n1+4,n2=-n2+2,cb=-(al+pit*.70-n1-n2)-3,jaw=5+4*S(2*w-1.),ore=14+7*S(2*w),rab=-10+12*S(2*w-1))
    for L in 'ED':
        t0,D=G.APOIO['F'+L]; q=(f-t0)%1; tri=trilha(q,D,0); db,es,dy,dz=per(BRA(D,1-D),q); p.update({'fy'+L:G.CEN[0]+tri[1]-u.PF[0],'fz'+L:tri[2],'fa'+L:tri[3],'fg'+L:tri[4]-tri[3],'fd'+L:float(db),'es'+L:float(es),'ey'+L:float(dy),'ez'+L:float(dz)})
        t0,D=G.APOIO['T'+L]; q=(f-t0)%1; tri=trilha(q,D,1); p.update({'hy'+L:G.CEN[1]+tri[1]-u.PT[0],'hz'+L:tri[2],'ha'+L:tri[3],'hg'+L:tri[4]-tri[3],'hx'+L:.012})
    return p
def parado(f):
    """respira fundo; o peso vai de um lado para o outro e uma pata levanta e pisa de novo"""
    w=TAU*f; r=S(w); l=S(w-.5); b=lambda a,c:float(max(0,S(math.pi*np.clip((f-a)/(c-a),0,1)))**1.3)
    lv=b(.10,.30); lp=b(.60,.80); return dict(anc=.6,z=-.012+.011*r,x=.030*-S(w-.25),rol=1.8*S(w-.25),pit=1.2*r,pei=.8*S(w+.2),lom=-.6*r,n1=-3-1.8*S(w-.5),n2=-1-1.2*S(w-.8),cb=7+2.2*S(w-.9),cy=8*S(w-.9),cr=2.5*S(w-.6),jaw=3.5+3*S(w-.3),ore=5*S(w*2),rab=6*S(w),
        fyE=-.030+.02*0,fyD=.030,hyE=.036,hyD=-.034,fzE=.045*lp,faE=34*lp,fdE=2+30*lp,fzD=.045*lv,faD=34*lv,fdD=2+30*lv)
PE0=dict(fyE=-.030,fyD=.030,hyE=.036,hyD=-.034,anc=.6,n1=-3,cb=7)
def patada(D):
    """ergue o peito, torce, e a pata larga varre de fora para dentro; o outro lado apoia o corpo"""
    o='E' if D=='D' else 'D'; m=1 if D=='D' else -1      # m: torcer para o lado da pata = -m
    def k(**q): return {(a[:-1]+{'A':D,'B':o}[a[-1]] if a[-1] in 'AB' else a):v for a,v in q.items()}
    return chaves([(0,{**PE0}),
     (.10,k(anc=.2,pit=8,z=-.03,y=.03,jaw=8,fwA=.35,axA=.20,ayA=.12,azA=-.30,flA=40,fdB=6,peiy=-8*m,yaw=-4*m)),
     (.22,k(anc=0,pit=33,lom=5,pei=3,z=-.045,y=.05,x=-.03*m,peiy=-24*m,yaw=-9*m,rol=4*m,peir=6*m,n1=-14,n2=-9,cb=-6,cy=20*m,jaw=22,ore=26,fwA=1,axA=.36,ayA=.06,azA=.20,flA=-20,ftA=40,coA=.7,esA=14,fwB=1,axB=.06,ayB=.26,azB=-.26,flB=42,coB=.1,hyA=.06,hyB=-.06,rab=14)),
     (.28,k(pit=35,peiy=-27*m,axA=.37,ayA=.03,azA=.23,jaw=26)),
     (.36,k(pit=17,lom=-2,pei=-3,z=-.060,y=-.12,x=.02*m,peiy=15*m,yaw=5*m,rol=-4*m,peir=-7*m,n1=-6,n2=-4,cb=0,cy=-8*m,jaw=34,axA=-.02,ayA=.46,azA=-.10,flA=38,ftA=78,coA=.45,esA=10,axB=.10,ayB=.16,azB=-.36,flB=30,hyA=.10,haA=18,hyB=-.10)),
     (.44,k(pit=10,z=-.060,y=-.13,peiy=29*m,yaw=9*m,axA=-.28,ayA=.32,azA=-.22,flA=52,ftA=86,cy=-16*m,jaw=26,fwB=.4)),
     (.54,k(pit=6,peiy=22*m,yaw=7*m,axA=-.18,ayA=.26,azA=-.33,jaw=14,fwB=0,fwA=.9,ftA=50)),
     (.76,k(**{'pit':1,'lom':0,'pei':0,'z':-.012,'y':0,'x':0,'peiy':0,'yaw':0,'rol':0,'peir':0,'n1':-3,'n2':-1,'cb':7,'cy':0,'jaw':4,'ore':0,'fwA':0,'flA':0,'ftA':0,'esA':0,'coA':0,'coB':0,'haA':0,'rab':0,'hyE':.036,'hyD':-.034,'anc':.6}))])
# de pe: quadril sobre os pes, costas arqueadas, cabeca para a frente
PE=dict(anc=0,pit=66,lom=8,pei=5,z=-.060,y=-.02,n1=-26,n2=-22,cb=-18,fw=1,hy=-.01,hx=.075,rab=20)
SIS=[(0,{**PE0}),
 (.09,dict(anc=.3,z=-.060,y=.035,pit=-3,n1=-8,jaw=6,fd=6)),
 (.25,{**PE,'pit':60,'ax':.20,'ay':.20,'az':.22,'fl':-10,'co':.5,'jaw':20,'es':16,'ore':20,'y':0}),
 (.35,dict(pit=71,pei=9,lom=10,ax=.17,ay=.22,az=.43,fl=-26,co=.35,es=24,n1=-22,n2=-20,cb=-16,jaw=34,z=-.01,ha=4)),
 (.40,dict(pit=69,az=.44,jaw=38)),
 (.48,dict(pit=-7,lom=-6,pei=-5,z=-.070,y=-.10,ax=.03,ay=.22,az=-.36,fw=0,fx=.03,fy=-.10,fl=0,co=.25,es=6,fd=3,n1=8,n2=8,cb=10,jaw=34,ha=0,hx=.05,hy=0,rab=-10)),
 (.53,dict(pit=-4,z=-.098,pei=-6,n1=12,n2=10)),
 (.60,dict(pit=-3,z=-.075,pei=-4,jaw=26,n1=5,n2=5,cb=9)),
 (.78,dict(pit=0,lom=0,pei=0,z=-.030,y=-.04,fx=.01,fy=-.04,hx=.02,co=0,n1=-3,n2=-1,cb=7,jaw=8,ore=0,rab=0,es=0))]
RUG=[(0,{**PE0}),
 (.05,dict(anc=.2,z=-.040,pit=4,jaw=6)),
 (.20,{**PE,'pit':66,'pei':10,'lom':10,'ax':.42,'ay':.16,'az':.16,'fl':-22,'ft':25,'co':.5,'es':10,'jaw':46,'n1':-22,'n2':-22,'cb':-14,'ore':30}),
 (.27,dict(pit=70,ax=.45,ay=.12,az=.19,jaw=50,z=-.045)),
 (.46,dict(pit=69,ax=.44,az=.15,jaw=48,cb=-17)),
 (.72,dict(pit=66,ax=.42,ay=.15,az=.11,jaw=42,cb=-19))]
ERG=[(0,{**PE0}),
 (.12,dict(anc=.2,z=-.075,y=.03,pit=-4,n1=-16,cb=-4,jaw=2,fd=8)),
 (.34,{**PE,'pit':64,'pei':8,'ax':.20,'ay':.24,'az':-.20,'fl':34,'ft':20,'co':.55,'jaw':14,'n1':-28,'n2':-26,'cb':-18,'hyE':.03,'hyD':-.06}),
 (.44,dict(pit=71,pei=13,lom=12,ax=.28,ay=.16,az=-.16,jaw=46,n1=-10,n2=-6,cb=2,ore=32)),
 (.58,dict(pit=73,ax=.31,az=-.10,jaw=50,n1=-8,cb=4)),
 (.80,dict(pit=68,jaw=40,ax=.28,az=-.16,n1=-20,n2=-16,cb=-10))]
def invest(f):
    p=passada(f); w=TAU*f; p.update(pit=p['pit']-5,z=p['z']-.035,n1=p['n1']-9,n2=p['n2']-6,cb=p['cb']+3,jaw=7,ore=34); return p
def treme(c,a,b,g=1.):
    """tremor do rugido"""
    def f(t):
        p=c(t); k=sm((t-a)/.06)*sm((b-t)/.10)*g; p['cr']=p.get('cr',0)+3*k*S(t*62); p['jaw']+=3*k*S(t*88); p['peir']=p.get('peir',0)+1.4*k*S(t*55); p['cy']=p.get('cy',0)+6*k*S(t*11); return p
    return f
def clipes():
    L={}; arr={}
    for n,T,fn in(('parado',2.4,parado),('correr',.62,passada),('h5',.50,invest)): N=round(T*30) if n=='parado' else 24 if n=='correr' else 20; L[n]=([pose(fn(i/N)) for i in range(N)],N/T,1,T/N)
    for n,T,fn in(('g1',.76,patada('D')),('g2',.76,patada('E')),('h3',.78,treme(chaves(SIS),.25,.46,.6)),('h4',.72,treme(chaves(RUG),.18,.80)),('h6',.8,treme(chaves(ERG),.40,.90))): N=round(T*50); L[n]=([pose(fn(i*T/N)) for i in range(N+1)],50,0,T/N)
    R={}
    for n,(Q,fps,la,dt) in L.items(): molas(Q,dt,la); R[n]=(Q,round(fps,3),la)
    return R
def grava():
    FALTA[0]=0; c=clipes(); print('pata que nao alcanca (m):',round(FALTA[0],3)); fera.poses('f_urso',{k:J[k] for k in u.JU},u.PAI,c); return c
CL=('parado','correr','g1','g2','h3','h4','h5','h6')
