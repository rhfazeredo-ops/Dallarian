"""Clipes do heroi em tempo real (segundos). Cada clipe = funcao(t)-> deixa a pose no Rig r. Nomes que o jogo pede:
 parado correr andar? g1 g2 g3 (golpe comum, .64 s, acerto em .33) m1 (1a habilidade de longe, .64 s, sai em .30-.34) h2..h6 (duracao e instante da tabela ANH do heroi)
 rola (.44 s) cai (1.6 s) sela senta flutua"""
from anim import *
def tempo(tab,t):
    """tabela [(t,quadro),...] -> quadro; passagem suave sem parar nas chaves"""
    from scipy.interpolate import PchipInterpolator as PI
    a=np.array(tab,float); return float(PI(a[:,0],a[:,1])(np.clip(t,a[0,0],a[-1,0])))
def chaves(tab,t):
    """tabela [(t,dict(nome=valor ou tupla)),...] -> dict interpolado (valor que falta herda do anterior)"""
    from scipy.interpolate import PchipInterpolator as PI
    nm=list(dict.fromkeys(k for _,d in tab for k in d)); at={k:next(d[k] for _,d in tab if k in d) for k in nm}; L=[]
    for _,d in tab: at={**at,**d}; L.append(dict(at))
    T=[a for a,_ in tab]; t=np.clip(t,T[0],T[-1]); r={}
    for k in nm: v=np.array([np.atleast_1d(np.array(l[k],float)) for l in L]); q=PI(T,v)(t); r[k]=q if len(q)>1 else float(q[0])
    return r
class Acao:
    def __init__(s,r,defs,ossos,fps=30): s.r=r; s.defs=defs; s.os=ossos; s.fps=fps; s.C={}
    def mo(s,ac,f,fica=1.,z=1.):
        """pose de captura sem sair do lugar: fica=1 prende o quadril no meio (0 = deixa andar)"""
        r=s.r; r.ex={}; r.pose(ac,f); p=r.p('pelvis'); q=r.J['pelvis']; return r.move((-(p[0]-q[0])*fica,-(p[1]-q[1])*fica,(p[2]-q[2])*(z-1)))
    def chao(s,min_=0.):
        """encosta o pe mais baixo no chao"""
        r=s.r; z=min(min(r.p('ball_'+l,r.J['ball_'+l]+A(0,-.05,0))[2],r.p('foot_'+l,r.J['foot_'+l]+A(0,.03,-.085))[2]) for l in 'lr'); return r.move((0,0,-z+.012+min_))
    def clipe(s,nome,f,dur,laco=0,vento=0.):
        n=max(1,int(round(dur*s.fps))) if laco else max(2,int(round(dur*s.fps))+1); L=[]
        for i in range(n): s.r.ex={}; f(i/s.fps if not laco else i/n*dur); m=s.r.mat(); L.append(m)
        molas(L,s.defs,n/dur if laco else s.fps,bool(laco),vento)
        for m in L:
            for b in s.os:
                if b not in m: m[b]=m['spine_03']
        s.C[nome]=(L,n/dur if laco else s.fps,laco); return L
    def grava(s,arq): import leva; q=leva.poses({k:(L,round(f,3),l) for k,(L,f,l) in s.C.items()},s.os,arq,dict(j={b:[round(float(x),4) for x in s.r.J[b]] for b in('thigh_l','thigh_r')})); import subprocess; subprocess.run(['python3','/home/claude/her6/junta.py',str(arq)],check=True); return q
def moles(J,saia=.42,capa=1.0,cab=.28,tra=.25):
    """ossos moles padrao; ancoras no descanso"""
    pv,s3,hd=J['pelvis'],J['spine_03'],J['head']; z=pv[2]+.09; d=A(0,0,-1); D={}
    for n,o in(('saiaF',(0,-.12,z)),('saiaT',(0,.12,z)),('saiaE',(.15,0,z)),('saiaD',(-.15,0,z))): D[n]=dict(pai='pelvis',p=o,d=d,L=saia,k=75,am=9,cai=.55,lim=48)
    for p,y in(('tab',-.14),('tbt',.14)): D[p+'1']=dict(pai='pelvis',p=(0,y,z),d=d,L=saia*.5,k=85,am=9,cai=.6,lim=50); D[p+'2']=dict(pai=p+'1',p=(0,y,z-saia*.5),d=d,L=saia*.5,k=60,am=7,cai=.5,lim=40)
    zc=s3[2]+.10; y=.13; l=capa/3
    for i in range(3): D[f'capa{i+1}']=dict(pai='spine_03' if i==0 else f'capa{i}',p=(0,y,zc-l*i),d=d,L=l,k=(60,45,38)[i],am=(8,6.5,5.5)[i],cai=(.62,.45,.35)[i],lim=(62,34,34)[i])
    D['cab1']=dict(pai='head',p=(0,.06,hd[2]+.27),d=un((0,.35,.9)),L=.14,k=130,am=10,cai=.12,lim=40); D['cab2']=dict(pai='head',p=(0,.10,hd[2]+.10),d=d,L=cab*.5,k=70,am=8,cai=.55,lim=55); D['cab3']=dict(pai='cab2',p=(0,.10,hd[2]+.10-cab*.5),d=d,L=cab*.5,k=50,am=6.5,cai=.4,lim=40)
    for n,s in(('tra_l',1),('tra_r',-1)): D[n]=dict(pai='head',p=(.09*s,-.05,hd[2]+.06),d=d,L=tra,k=70,am=8,cai=.6,lim=50)
    D['sol1']=dict(pai='spine_03',p=(0,.10,zc),d=d,L=.3,k=70,am=8,cai=.5,lim=50); D['sol2']=dict(pai='sol1',p=(0,.10,zc-.3),d=d,L=.3,k=50,am=7,cai=.4,lim=40)
    for n in('capa1','capa2','capa3','tbt1','tbt2'): D[n]['J']=J   # estes batem no corpo (ver _corpo em anim.py)
    return D
def cai_(a): 
    def f(t): a.mo('Death01',min(58,t*30),.3)
    return f
def pernas_sela(r,abre=.30,y=-.16,z=.44):
    """sentado de pernas abertas (montaria): pes nos estribos"""
    pv=r.p('pelvis')
    for l,g in(('l',1),('r',-1)): r.ik(['thigh_'+l,'calf_'+l,'foot_'+l],(g*abre,pv[1]+y,pv[2]-z),(g*.55,-1,.35)); r.gira('foot_'+l,gr('z',g*18)@gr('x',-6)@r.T['foot_'+l][0].T)
