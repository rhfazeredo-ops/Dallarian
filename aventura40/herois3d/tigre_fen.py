"""Forma de tigre do Fenric (druida feral). python3 tigre_fen.py [0 w u e p x h] [poses]
 Corpo de felino do mont6 (felino6, so leitura) refeito: cabeca com boca que abre (osso mand), juba em mechas, garras claras, lua no flanco.
 malhas ftg0 ftgw ftgu ftge ftgp ftgx ftgh; poses f_tigre (ver anim_tigre_fen.py)"""
import sys,os
for q in('/home/claude/mont6','/home/claude/her6'):
    if q not in sys.path: sys.path.append(q)
os.environ['FEL']='tigre_cinza'
import felino6 as F6
from felino6 import *
import fera
K=1.40; LG=1.22                      # tamanho final (cernelha 1,0 m) e largura
un=lambda v:np.asarray(v,float)/max(np.linalg.norm(v),1e-9)
M1={'mand':1.}; K1={'cabeca':1.}
DOB=(-.030,-.058)                    # dobradica da boca (quadro da cabeca a,b)
# ================================================ volumes: cabeca sem o queixo
CAB=[
 hloft([(-.115,.000,.060,.060,.078),(-.060,.002,.092,.085,.112),(.000,.004,.098,.092,.120),(.050,.000,.078,.074,.106),(.092,-.010,.054,.050,.084),(.140,-.018,.044,.038,.070),(.184,-.022,.032,.030,.056)],k=.02,pot=3.,cap=.5),
 hloft([(.040,.064,.014,.02,.040),(.100,.034,.016,.02,.033),(.168,.014,.013,.02,.030),(.194,.004,.008,.014,.025)],k=.010,pot=3,cap=.4),
 helip(.038,.158,-.030,(.042,.046,.032),k=.010),
 helip(.0,.176,-.030,(.020,.016,.022),k=.008),
 helip(.052,.072,.058,(.046,.034,.014),giro=-26,k=.014),
 helip(.096,.030,-.014,(.038,.056,.038),giro=-10,k=.012),
 helip(.084,-.018,-.066,(.040,.060,.044),k=.014),
 helip(.074,.100,.030,(.027,.020,.015),tira=1,k=.016),
 helip(.066,.112,-.030,(.012,.030,.014),tira=1,k=.014),
 helip(.0,.100,-.088,(.056,.085,.030),tira=1,k=.008)]
F6.VOL[2:12]=CAB
F6.VOL.append(Elip((.128,-.300,.545),(.070,.085,.105),{'umero#':.6,'escap#':.4},giro=24,k=.016))      # ombro
F6.VOL.append(Elip((.060,-.395,.455),(.066,.060,.085),{'peito':.85,'umero#':.15},k=.016))            # peito
F6.VOL.append(Elip((.128,.300,.500),(.060,.085,.110),{'coxa#':.9,'garupa':.1},giro=-20,k=.016))      # coxa
VOL=F6.VOL; F6.IFR=next(i for i,v in enumerate(VOL) if isinstance(v,Loft) and 'canela#' in str(v.ossos)); F6.ITR=next(i for i,v in enumerate(VOL) if isinstance(v,Loft) and 'gaskin#' in str(v.ossos))
LUA=(.315,.565,.072)                 # lua da anca: y, z, raio
_lis=F6.listras
def listras(c,bvh):
    """tira as listras do pescoco (juba) e abre lugar para a lua; no flanco ficam so as pontas que descem do espinhaco"""
    R=[]
    for P,W in _lis(c,bvh):
        m=P.mean(0)
        if m[1]<-.20 and m[2]>.47 and P[:,1].min()>-.50: continue
        if P[:,1].min()<-.40 and P[:,1].max()>-.47: continue
        if -.13<m[1]<.17 and m[2]>.34 and P[:,2].max()>.42:
            if m[2]<.47: continue
            k=P[:,2]>.640; W=np.where(k,W,0); n=int(k.sum())
            if n<3: continue
            P=P[:n+1]; W=np.r_[W[:n]*np.linspace(1,.35,n),0]
        W=np.where(np.hypot(P[:,1]-LUA[0]+.005,(P[:,2]-.61)*.80)>.096,W,-.02) if m[2]>.47 and m[1]>.1 else W      # clareira da lua
        g=np.split(np.arange(len(W)),np.where(np.diff((W>.003).astype(int)))[0]+1); [W.__setitem__(i,-.02) for i in g if W[i[0]]>.003 and len(i)<9]; W=np.where(W<.0042,-.01,W)
        R.append((P,W*1.08))
    return R
F6.listras=listras
def estrelas(p):
    """constelacao em relevo no flanco e na anca: estrelas de quatro pontas ligadas por fios de ouro"""
    E=[(-.040,.640,.020),(.020,.585,.034),(.085,.625,.022),(.140,.570,.024),(.205,.630,.026),(.290,.590,.046),(.375,.625,.024),(.345,.500,.026)]; LK=[(0,1),(1,2),(2,3),(3,4),(4,5),(5,6),(5,7)]; c=p.c
    for s in(-1,1):
        P=[c.raio((0,y,z-.10),(s,0,.55),.002)[0] for y,z,_ in E]; N=c.normal(np.array(P))
        for q,n,(_,_,r) in zip(P,N,E):
            h=un(A(0,0,1)-n*n[2]); t=np.cross(h,n); R=[q+n*.011]+[q+(h*Co(TAU*k/8)+t*S(TAU*k/8))*r*(1.25 if k%4==0 else .95 if k%2==0 else .30)+n*.003 for k in range(8)]; p.poe(R,[(0,1+k,1+(k+1)%8) for k in range(8)],'lua',None,[1.,.86]*4)
        for i,j in LK:
            Q=[c.raio((0,*(A(*E[i][:2])*(1-t)+A(*E[j][:2])*t-A(0,.10))),(s,0,.55),.002)[0] for t in np.linspace(.12,.88,5)]; n=c.normal(np.array(Q)); d=un(Q[-1]-Q[0]); V,F=fita(Q,n,[np.cross(d,m) for m in n],.0085,.004); p.poe(V,F,'metal')
def camadas(c,bvh,sk):
    L=F6.camadas(c,bvh); cb=lambda P:((P[:,1:]-HC)@F6._f/HK,(P[:,1:]-HC)@F6._u/HK,np.abs(P[:,0])/HK)
    def boca(P): a,b,x=cb(P); return np.min([.052-x,a-.015,.172-a,-.040-b-.10*np.maximum(0,x-.030)],0)
    y,z,r=LUA; o0=c.raio((0,y,z),(1,0,.42),0)[0]; n0=un(A(1,0,.40)); e1=un(np.cross((0,0,1),n0)); e2=np.cross(n0,e1)
    def plano(P,o,a,b): v=np.abs(P*A(1,0,0))+P*A(0,1,1)-o; return v@a,v@b
    def lua(P):
        h,v=plano(P,o0,e1,e2); h=-h; d=np.hypot(h,v); e=np.hypot(h+.030,v-.014); q=np.minimum(r-d,e-r*.80); o=np.maximum(q,.0135-np.hypot(h+.036,v-.014)); return np.where(np.abs(P[:,0])>.05,o,-1)
    o1=c.raio((0,.075,.565),(1,0,.42),0)[0]
    def riscos(P):   # tres garradas claras no flanco
        h,v=plano(P,o1,e1,e2); o=np.full(len(P),-1.)
        for i in range(3):
            a=A(.040-.036*i,.050-.004*i); b=A(.006-.036*i,-.050+.006*i); ab=b-a; q=np.stack([h,v],1); k=np.clip((q-a)@ab/(ab@ab),0,1); o=np.maximum(o,.0095*np.sin(np.pi*np.clip(k*.9+.06,0,1))-np.linalg.norm(q-a-k[:,None]*ab,axis=1))
        return np.where(np.abs(P[:,0])>.05,o,-1)
    L=[l for l in L]
    if sk=='e':
        L=[l for l in L if l[0]!='listra']
    else: L+=[('lua',lua,None),('lua',riscos,None)]
    return L+[('goela',boca,None)]
# ================================================ cabeca
def cabeca(p):
    for s in(-1,1):
        o,_=noface(p,(s*.03,-.02,.02),(s*.068,.110,.030)); n=un(A(s*.62,0,0)+FW*.76+UP*.16); u=un(np.cross(UP,n)); u*=np.sign(u@FW); w=np.cross(n,u); w*=np.sign(w@UP); u=un(u*.93-w*.34); w=np.cross(n,u); w*=np.sign(w@UP)
        pt=[(-.028,.006),(-.012,.013),(.008,.011),(.027,-.003),(.010,-.010),(-.012,-.008)]; o=o+n*.002; M_=lambda k,h:[o+(u*a+w*b)*k*1.34*HK+n*h for a,b in pt]
        V,F=grade([M_(1.46,-.010),M_(1.32,.006),M_(.94,.009)],1); F.append(tuple(range(12,18))); p.poe(V,F,['risco']*12+['olho'],K1)
        q=[(-.0042,.0),(-.002,.0105),(.0040,.0100),(.0058,.0),(.0036,-.0085),(-.002,-.0080)]; V=[o+(u*(a+.003)+w*b)*1.15*HK+n*.0105 for a,b in q]; p.poe(V,[tuple(range(6))],'pupila',K1)
        # sobrancelha: laje pesada inclinada para o nariz (bravo)
        V=[o+(u*a+w*b)*HK+n*h for a,b,h in((-.042,.016,.000),(-.014,.0175,.016),(.014,.0125,.020),(.042,-.006,.012),(-.040,.030,-.010),(-.014,.034,.004),(.016,.029,.010),(.044,.010,.004))]; F=[(0,1,5,4),(1,2,6,5),(2,3,7,6)]; p.poe(V,F,'pelo2',K1,[.9,1.,1.05])
        V=[o+(u*a+w*b)*HK+n*h for a,b,h in((-.030,.0300,-.002),(-.004,.0365,.009),(.018,.0300,.012),(-.006,.0270,.014))]; p.poe(V,[(0,1,3),(1,2,3)],'claro',K1)
        # orelha
        b=h3(s*.088,-.036,.076); ei=un(A(s*.70,0,0)+UP*.80-FW*.22); fr=FW*.86+A(s*.42,0,0); fr=un(fr-ei*(fr@ei)); la=np.cross(ei,fr); H=.070*HK; R=[]
        for h,w_,t_ in((-.35,.036,.026),(.10,.043,.025),(.50,.041,.020),(.82,.026,.013),(1.05,.009,.006)): R.append([b+ei*H*h+la*w_*HK*a+fr*t_*HK*q for a,q in((-.80,.80),(-1.05,-.05),(-.50,-.95),(.50,-.95),(1.05,-.05),(.80,.80),(.0,-.30))])
        V,F=grade(R,1); C=[]
        for i in range(4): C+=['meio',*(['pelo','listra','pelo2','listra'][i],)*3,'meio','orelha','orelha']
        F.append(tuple(28+j for j in range(7))); C.append('listra'); WO={'orelha'+('E' if s>0 else 'D'):1.}; p.poe(V,F,C,WO)
        for q in(-.4,.35): P=np.array([b+la*q*.03*HK+fr*.012+ei*H*h for h in(-.10,.22,.50)]); Kk,F=mecha(.010*HK,.005,3,(1.,.8,.15)); p.poe(veste(Kk,P,np.tile(la,(3,1)),np.tile(fr,(3,1))),F,'meio',WO)
        for a,b_ in((.178,-.022),(.156,-.034),(.158,-.018)):      # pintas dos bigodes
            q,n=noface(p,(0,.10,-.03),(s*.07,a,b_),e=.002); t=un(np.cross(n,UP)); r=np.cross(t,n); p.poe([q+t*.0036*HK*x+r*.0036*HK*y for x,y in((-1,0),(0,-1),(1,0),(0,1))],[(0,1,2,3)],'risco',K1)
        # presa de sabre, com gengiva
        r0=h3(s*.041,.170,-.036); R=[]
        for t,rr in((0,.029),(.20,.028),(.45,.0235),(.72,.0155),(.90,.0075),(1.,.0012)): q=r0-UP*.172*t*HK+FW*(.022*S(math.pi*t*.8)-.036*t*t)*HK+A(s*.010*t,0,0); R.append([q+A(Co(a)*rr*.78,0,0)+FW*S(a)*rr*1.28 for a in(TAU*(k+.5)/6 for k in range(6))])
        V,F=grade(R,1); p.poe(V,F,'dente',K1,[(1.,.93)[i%2]*(.94+.02*(i//6)) for i in range(len(F))]); q=r0-UP*.024*HK; V,F=tubo([q+UP*.018,q-UP*.010],[.034,.031],6); p.poe(V,F,'gengiva',K1)
        for a,x,l in((.120,.050,.018),(.092,.054,.022),(.066,.056,.018)): q=h3(s*x,a,-.048); p.poe([q+FW*.011,q-FW*.011+A(s*.006,0,0),q-FW*.006-A(s*.010,0,0),q-UP*l*HK],[(0,1,3),(1,2,3),(2,0,3)],'dente',K1)
    for x in(-.018,-.006,.006,.018): q=h3(x,.182,-.044); p.poe([q+A(.0070,0,0),q-A(.0070,0,0),q-FW*.012,q-UP*.020],[(0,1,3),(1,2,3),(2,0,3)],'dente',K1)
    # bigodes: tres pares de riscos claros
    for s in(-1,1):
        for a,b_,dz,l in((.160,-.018,.24,.15),(.158,-.030,-.06,.17),(.152,-.040,-.36,.14)):
            q,n=noface(p,(0,.10,-.03),(s*.07,a,b_)); d=un(A(s*.95,.30,0)+UP*dz); p.poe([q-UP*.0035,q+UP*.0035,q+d*l],[(0,1,2)],'bigode',K1)
    a0=.198; V=[h3(*q) for q in((-.024,a0-.020,.012),(.024,a0-.020,.012),(-.031,a0+.004,-.001),(.031,a0+.004,-.001),(-.015,a0+.012,-.018),(.015,a0+.012,-.018),(-.034,a0-.026,-.004),(.034,a0-.026,-.004),(0,a0+.006,-.036))]
    p.poe(V,[(0,2,3,1),(2,4,5,3),(0,6,2),(6,4,2),(1,3,7),(3,5,7),(4,8,5),(6,8,4),(7,5,8)],['nariz']*2+['risco']*4+['risco']*3,K1)
    # ---- mandibula: malha propria, lingua, dentes de baixo
    c=Corpo([hloft([(-.050,-.074,.030,.030,.084),(.010,-.086,.022,.030,.076),(.070,-.092,.018,.026,.056),(.125,-.093,.018,.026,.039),(.164,-.088,.016,.026,.027)],k=.01,pot=2.8,cap=.5),helip(0,.148,-.106,(.026,.026,.018),k=.01)]); V,F=c.malha(.0060,360,None,sig=.5,it=16,cache='cache_tig_mand'); V=np.array(V); Cc=[]
    for f in F:
        q=V[list(f)]; n=un(np.cross(q[1]-q[0],q[2]-q[0])); m=q.mean(0); b=(m[1:]-HC)@F6._u/HK; Cc.append('goela' if n@UP>.55 else 'pelo' if (m[1:]-HC)@F6._f/HK<.055 and n@UP>-.5 else 'claro')
    p.poe(V,[tuple(f) for f in F],Cc,M1)
    R=[[h3(x*w,a,b+.010*(1-x*x)) for x in(-1,-.45,.45,1)] for a,b,w in((-.02,-.064,.034),(.050,-.069,.030),(.105,-.070,.025),(.140,-.071,.012))]; V,F=grade(R); p.poe(V,F,'lingua',M1)
    for s in(-1,1):
        for a,x,l,r in((.152,.022,.040,.011),(.108,.034,.016,.009),(.078,.042,.019,.010),(.048,.050,.017,.010)): q=h3(s*x,a,-.080); p.poe([q+FW*r,q-FW*r*.6+A(s*r,0,0),q-FW*r*.6-A(s*r,0,0),q+UP*l*HK-FW*.006],[(0,1,3),(1,2,3),(2,0,3)],'dente',M1)
def barbas(p):
    """suicas: blocos atras do rosto, abrem para fora e para tras"""
    for s in(-1,1):
        for i,(a,b,l,dw,cl) in enumerate(((.000,.020,.085,.10,'pelo'),(-.006,-.018,.105,-.25,'claro'),(-.002,-.050,.120,-.60,'claro'),(.006,-.080,.120,-1.05,'claro'))):
            q,n=noface(p,(0,-.02,-.02),(s*.13,a,b),e=-.010); d=un(-FW+UP*dw+A(s*.75,0,0)); P=np.array([q,q+d*l*.34*HK+n*.012,q+d*l*.70*HK+n*.012,q+d*l*HK]); la=np.cross(d,n); Kk,F=mecha(.031*HK,.016,4,(.9,1.,.72,.06)); p.poe(veste(Kk,P,np.tile(la,(4,1)),np.tile(n,(4,1))),F,cl,K1,[1.,.95,1.03,.92][i])
        # barbicha da mandibula
        q=h3(s*.030,.030,-.112); d=un(-FW*.55-UP*.9+A(s*.35,0,0)); P=np.array([q,q+d*.045*HK,q+d*.100*HK]); Kk,F=mecha(.024*HK,.014,3,(1.,.9,.08)); p.poe(veste(Kk,P,np.tile(FW,(3,1)),np.tile(A(s,0,-.3),(3,1))),F,'claro',M1,.96)
# ================================================ patas
def patas(p):
    for s in(-1,1):
        L='E' if s>0 else 'D'
        for X,pv,nm in((XF,PF,'f'),(XT,PT,'t')):
            k=1.38 if nm=='f' else 1.24; W={'dedo'+nm+L:1.}
            for i,(dx,fr,ab) in enumerate(((-.046,.040,-.20),(-.016,.058,-.05),(.016,.058,.05),(.046,.040,.20))):
                D=un(A(ab*s,-1,0)); T=A(D[1],-D[0],0); T=T*np.sign(T[0]); o=A(s*(X+dx*k),pv[0],0); r=.0195*k; R=[]
                for t,h,w in((-.020,.052,.95),(.008,.058,1.08),(.034,.048,1.08),(.052,.028,.80)):
                    t_=t+(fr-.052)*(1 if t>0 else .5); R.append([o+D*t_*k+T*r*w*x+A(0,0,z) for x,z in((-.85,.0),(-1.05,h*k*.45),(-.55,h*k),(.55,h*k),(1.05,h*k*.45),(.85,.0))])
                V,F=grade(R,1); F+=[tuple(range(18,24)),tuple(range(6))]; C=['claro' if len(f)==6 or V[list(f)].mean(0)[2]>.004 else 'orelha' for f in F]; p.poe(V,F,C,W,[1.,.95,1.03,.97][i])
                # garra em gancho, clara
                e=o+D*(fr-.008)*k+A(0,0,.038); g=1.15 if nm=='f' else .95; Q=[e,e+(D*.030+A(0,0,.006))*g,e+(D*.056-A(0,0,.010))*g,e+(D*.070-A(0,0,.034))*g]; R=[[q+T*x*w+A(0,0,z*w*1.25)-D*z*w*.5*(j/3) for x,z in((-1,-.6),(1,-.6),(0,1))] for j,(q,w) in enumerate(zip(Q,(.0115,.0098,.0066,.0006)))]; V,F=grade(R,1); p.poe(V,F,'garra',W,[1.,.9,.95]*3)
# ================================================ juba
JU=[(*hl(-.020,.006),.118,.118,.138),(*hl(-.085,-.008),.142,.160,.176),(-.470,.690,.142,.190,.196),(-.385,.648,.146,.205,.204),(-.300,.620,.142,.205,.205),(-.215,.600,.126,.17,.188)]
JS,JT=curva(JU,6); JD=np.gradient(JS[:,:2],axis=0); JD/=np.linalg.norm(JD,axis=1,keepdims=True); JN=np.stack([-JD[:,1],JD[:,0]],1); JN*=np.sign(JN[:,1:2]); JL=np.r_[0,np.cumsum(np.linalg.norm(np.diff(JS[:,:2],axis=0),axis=1))]; LJ=JL[-1]; JL/=LJ
F6.JS,F6.JL,F6.JN,F6.JD=JS,JL,JN,JD
pju=F6.pju
def wju(u): c0=sm((.34-u)/.34); pe=sm((u-.55)/.40); m=max(0,1-c0-pe); return {'cabeca':c0,'pesc2':m*.55,'pesc1':m*.45,'peito':pe}
def wmole(u0,a,k):
    """peso da raiz passando para o osso mole da juba ao longo da mecha (k 0..1)"""
    w=wju(u0); k=np.asarray(k,float); o={b:v*(1-k) for b,v in w.items() if v>1e-3}; t=sm((70-abs(a))/40); b=sm((abs(a)-115)/40); l=max(0,1-t-b); o['juT']=k*t; o['juB']=k*b; o['juE' if a>0 else 'juD']=k*l; return o
COL=.50      # lugar da coleira
def juba(p):
    g=np.random.default_rng(4); na=14; us=np.linspace(0.02,.96,9); R=[[pju(u,360*j/na)[0] for j in range(na)] for u in us]; V,F=grade(R,1); W=[wju(u) for u in us for _ in range(na)]; p.poe(V,F,['crina3']*len(F),{k:np.array([w[k] for w in W]) for k in W[0]})
    # (u da raiz, comprimento, quantas, largura, abre, cores)
    for cam,(u0,l0,n,wd,ab,cls) in enumerate(((.76,.250,13,.056,.034,('crina3','crina2')),(.55,.265,14,.060,.042,('crina2','crina','crina3')),(.27,.245,15,.054,.046,('crina','crina2','crina0')),(.10,.215,15,.050,.050,('crina2','crina','crina0')),(.0,.135,17,.038,.046,('crina','crina0','crina')))):
        for i in range(n):
            a=360*(i+.5*(cam%2))/n+(g.random()-.5)*8; a=(a+180)%360-180; ba=sm((abs(a)-105)/60); l=l0*(1+.10*ba)*(1+.34*(g.random()-.5)); ns=5; P=[];N=[];L=[]
            if cam==4 and (abs(a)>92 or abs(abs(a)-44)<12): continue
            topo=sm((42-abs(a))/30)
            if cam==2: l=(COL-.005-u0)*LJ*(1+.10*(g.random()-.5))/(1-.45*ba)
            if cam==3: l=(COL-.08-u0)*LJ*(1+.30*(g.random()-.5))/(1-.45*ba)
            if cam==4: l=min(l,(COL-.03)*LJ/(1-.45*ba))
            if cam<=1: l*=1+.30*topo          # crista comprida sobre a cernelha
            if cam==0 and abs(a)>150: l*=.7
            for k in range(ns):
                t=k/(ns-1); u=u0+l*t/LJ*(1-.45*ba); aa=a+np.sign(a)*t*12*(1-ba)*min(1,abs(a)/40); q,nn,D=pju(min(u,.99),aa,0); of=(-.012 if k==0 else .012+.003*cam+ab*(1+.35*topo)*t**1.5); of=min(of,.030+.06*max(0,COL-.06-u)) if u0<COL-.02 else of
                q=q+nn*of+D*max(0,u-.99)*LJ-A(0,-.20,1)*ba*l*t*.42*t**.3-A(0,0,1)*max(0,u-.99)*LJ*(.30+.5*min(1,abs(a)/90)); P.append(q); N.append(nn); L.append(np.cross(nn,D))
            P=np.array(P); N=np.array(N); L=np.array(L); Kk,F=mecha(wd*(1+.30*(g.random()-.5)),.022,ns,(.72,1.,1.04,.74,.05)); V=veste(Kk,P,L,N); F=[f for j,f in enumerate(F) if j%4!=3 or j>=4*(ns-1)][:3*(ns-1)+0]; k=np.repeat(np.linspace(0,1,ns)**1.3*(.8 if u0>COL else .25),4); t0=[1.,.94,1.06,.98][(i*3+cam)%4]; p.poe(V,F,cls[i%len(cls)],wmole(u0+.05,a,k),[t0*(.92,1.08,1.)[j%3] for j in range(len(F))])
# ================================================ cauda em 7 ossos
NC=7
def cauda(p):
    n=8; A0=F6.CAU0; LC=F6.LC; ANE=F6.ANE; r=lambda t:np.interp(t,(0,.10,.35,.8,.93,1),(.064,.054,.048,.046,.042,.012)); R=[[A0+A(S(a)*r(t),Co(a)*r(t),-LC*t) for a in(TAU*(j+.5)/n for j in range(n))] for t in ANE]; V,F=grade(R,1); C=[]
    for i in range(len(ANE)-1):
        an=i in(2,4,6,8,10) or i>=12
        for j in range(n): C.append('listra' if an else 'claro' if Co(TAU*(j+1)/n)<-.5 else 'pelo')
    F=F+[tuple((len(ANE)-1)*n+j for j in range(n))]; C.append('listra'); T=np.repeat(ANE,n)*NC; W={f'cau{k}':np.clip(1-np.abs(T-k-.15),0,1) if k else np.clip(1.15-T,0,1) for k in range(NC)}; W[f'cau{NC-1}']=np.clip(T-(NC-2)-.15,0,1); t=sum(W.values()); p.poe(V,F,C,{k:v/t for k,v in W.items()})
# ================================================ enfeites
def coleira(p,cl,borda=None,larg=.050,off=.034,u=COL,n=20):
    P=[pju(u,360*i/n,off) for i in range(n)]; w=wju(u); D=[q[2] for q in P]
    larg*=1.25
    if borda: V,F=fita([q[0]-q[1]*.004 for q in P],[q[1] for q in P],D,larg*1.45,.008,1); p.poe(V,F,borda,w)
    V,F=fita([q[0] for q in P],[q[1] for q in P],D,larg,.013,1); p.poe(V,F,cl,w,[1.,.94,1.05]*n)
def na_col(a,off=.036,u=COL): q,n,D=pju(u,a,off+.012); return q,n,D,wju(u)
def pino(p,q,d,l,r,cl,W,n=5,cur=A(0,0,0),tom=1.):
    d=un(d); P=[q-d*r*.5,q+d*l*.35+cur*.10,q+d*l*.72+cur*.5,q+d*l+cur]; V,F=tubo(P,[r,r*.95,r*.6,r*.06],n); p.poe(V,F,cl,W,[tom*(1.05 if i%2 else .90) for i in range(len(F))])
def lamina(p,q,d,tr,l,w,e,cl,W,cur=A(0,0,0),fio=None):
    """lamina chata em losango: d ponta, tr largura"""
    d=un(d); tr=un(tr-d*(tr@d)); n=np.cross(d,tr); R=[[c+tr*w*k,c+n*e*k,c-tr*w*k,c-n*e*k] for c,k in((q,.75),(q+d*l*.35+cur*.12,1.),(q+d*l*.72+cur*.5,.66),(q+d*l+cur,.03))]; V,F=grade(R,1); C=[cl if not fio or i%4 in(0,3) else fio for i in range(len(F))]; p.poe(V,F,C,W,[1.06 if i%4 in(0,1) else .88 for i in range(len(F))])
def gema(p,q,n,r,W,cl='gema',mb='metal',alto=1.2):
    n=un(n); t=un(np.cross(n,(0,.1,1))); w=np.cross(t,n); R=lambda T:grade([[q+n*h*r/.02+(t*S(a)+w*Co(a)*alto)*k*r for a in(TAU*(j+.5)/6 for j in range(6))] for h,k in T],1); V,F=R(((-.006,1.5),(.008,1.42),(.010,1.02))); p.poe(V,F,mb,W); V,F=R(((.008,1.),(.022,.55))); F.append(tuple(range(6,12))); p.poe(V,F,cl,W,[1.,.92]*3+[1.1])
def crescente(p,q,n,up,r,cl,W,e=.012):
    n=un(n); up=un(up-n*(up@n)); t=np.cross(up,n); m=10; R=[]
    for i in range(m+1):
        a=rad(38+284*i/m); g=S(math.pi*i/m)**.7*.40+.02; c=t*S(a)+up*Co(a); R.append([q+c*r*(1+g*.25),q+c*r*(1-g*.35)+n*e,q+c*r*(1-g*1.1)]); 
    V,F=grade(R); p.poe(V,F,cl,W,[1.,.88]*m)
def pulseira(p,cl,borda=None,z=.155,larg=.046,tras=1,gem=None):
    for s in(-1,1):
        L='E' if s>0 else 'D'
        for X,y,zz,b in((XF,-.272,z,'canela'),)+(((XT,.372,z+.005,'metat'),) if tras else ()):
            o=A(s*X,y,zz); ds=[A(S(a),Co(a),0) for a in(TAU*i/10 for i in range(10))]
            if borda: F6.anel_c(p,o,ds,A(0,0,1),larg*1.5,borda,.008,1,{b+L:1.},.002,.2)
            P,N=F6.anel_c(p,o,ds,A(0,0,1),larg,cl,.014,1,{b+L:1.},.003,.2)
            if gem: q=p.c.raio(o,A(s*.5,-1,0) if b=='canela' else A(s,-.3,0),.016,mx=.2)[0]; gema(p,q,A(s*.5,-1,0) if b=='canela' else A(s,-.3,0),.019,{b+L:1.},gem,borda or 'metal')
def punho_pelo(p,cl,z=.150,tras=1):
    """pelo farto em volta do pulso"""
    for s in(-1,1):
        L='E' if s>0 else 'D'
        for X,y,b in((XF,-.272,'canela'),)+(((XT,.372,'metat'),) if tras else ()):
            for cam in(0,1):
                for i in range(9):
                    a=TAU*(i+.5*cam)/9; d=A(S(a),Co(a),0); q=p.c.raio(A(s*X,y,z+.030-.030*cam),d,-.004,mx=.2)[0]; P=np.array([q,q+d*.022-A(0,0,.024),q+d*.030-A(0,0,.066)]); Kk,F=mecha(.021,.011,3,(.8,1.,.08)); p.poe(veste(Kk,P,np.tile(np.cross(d,(0,0,1)),(3,1)),np.tile(d,(3,1))),F,(cl,'branco2')[(i+cam)%2],{b+L:1.})
def pena(p,q,d,lat,l,w,cl,pt,W,dobra=.18):
    d=un(d); lat=un(lat-d*(lat@d)); n=un(np.cross(d,lat)); R=[]
    for t,k in((0,.16),(.18,.62),(.50,1.),(.80,.72),(1.,.04)): c=q+d*l*t+n*l*dobra*t*t; R.append([c-lat*w*k-n*w*.16,c+n*w*.10,c+lat*w*k-n*w*.16])
    V,F=grade(R); p.poe(V,F,[cl]*4+[cl]*2+[pt]*2,W,[1.06,.88]*4)
FL={'peito':1.}
def enfeita(p,sk):
    NU=A(0,0,1)
    if sk=='0':      # couro cru, dentes de osso e um cordao nos pulsos
        coleira(p,'couro',None,.046)
        for i,a in enumerate((-172,-140,-112,-86,-60,60,86,112,140,172)): q,n,D,W=na_col(a,.030); pino(p,q,-NU*1.+n*.30-A(0,.1,0),.095 if abs(a)>130 else .075,.0155,'osso',W,5,-n*.02); V,F=tubo([q+NU*.020,q-NU*.012],.019,6); p.poe(V,F,'couro2',W)
        pulseira(p,'couro',None,.150,.034)
    if sk=='w':      # coleira de prata com medalhao azul, pelo branco nos pulsos
        coleira(p,'prata','prata2',.046); q,n,D,W=na_col(180,.046); gema(p,q,n,.044,W,'gema','prata',1.)
        for a in(-62,62): q,n,D,W=na_col(a,.034); gema(p,q,n,.030,W,'gema','prata',1.)
        for a in(-145,-118,118,145): q,n,D,W=na_col(a,.030); pino(p,q,-NU+n*.3,.080,.015,'dente',W)
        punho_pelo(p,'branco')
    if sk=='u':      # couro largo com chapas de ouro e garras de urso; braceletes de ouro
        coleira(p,'couro','metal',.050)
        for a in(-96,-34,34,96): q,n,D,W=na_col(a,.030); gema(p,q,n,.026,W,'ambar','metal',1.)
        for a in(-168,-140,140,168,-116,116): q,n,D,W=na_col(a,.030); pino(p,q,-NU+n*.45,.115,.019,'osso',W,5,-n*.03)
        pulseira(p,'couro','metal',.150,.040)
    if sk=='e':      # coleira de ouro com a estrela azul e joia da testa
        coleira(p,'noite','metal',.046); estrelas(p)
        for a in(0,180,-90,90): 
            q,n,D,W=na_col(a,.032); u=un(np.cross(n,D)); R=[q+n*.020]+[q+(D*Co(t)+u*S(t))*(.066 if i%2==0 else .026)+n*.004 for i,t in enumerate(TAU*k/16 for k in range(0,16,1)) if i%1==0]; R=[q+n*.026]+[q+(D*Co(TAU*k/16)+u*S(TAU*k/16))*((.070 if k%4==0 else .046) if k%2==0 else .022)+n*.004 for k in range(16)]; p.poe(R,[(0,1+k,1+(k+1)%16) for k in range(16)],'metal',W,[1.08,.86]*8); gema(p,q+n*.016,n,.019,W,'gema','metal',1.)
        q,n=noface(p,(0,0,0),(0,.040,.105)); gema(p,q+n*.004,n,.022,K1,'gema','metal',1.5); pulseira(p,'noite','metal',.150,.036)
    if sk=='p':      # prata antiga com turquesas; lua crescente no peito e na testa
        coleira(p,'turq','prata',.048)
        for a in(-62,62,-118,118): q,n,D,W=na_col(a,.030); gema(p,q,n,.025,W,'gema','prata',1.)
        q,n,D,W=na_col(180,.030); crescente(p,q-NU*.050+n*.010,n,NU,.058,'prata',W,.018); gema(p,q-NU*.050+n*.010,n,.020,W,'gema','prata',1.)
        q,n=noface(p,(0,0,0),(0,.046,.105)); crescente(p,q+n*.010,n,UP-FW,.040,'prata',K1,.016); pulseira(p,'turq','prata',.150,.038,1)
    if sk=='x':      # cocar de penas atras da cabeca e cristais de gelo nos ombros
        coleira(p,'couro',None,.044)
        for a in(-170,-146,-122,-98,98,122,146,170): q,n,D,W=na_col(a,.030); pino(p,q,-NU+n*.35,.090,.016,'gelo',W,4)
        for i,x in enumerate((-4,-3,-2,-1,0,1,2,3,4)):
            a=x*17; q=h3(.098*S(rad(a)),-.052,.060+.040*Co(rad(a))); d=UP*Co(rad(a))+A(S(rad(a))*1.05,0,0)-FW*.55; pena(p,q,d,np.cross(d,FW),(.30-.016*abs(x))*(1.06 if x%2==0 else .88),.032,('pena1','pena3','pena2')[abs(x)%3],('pena2','pena1','pena3')[abs(x)%3],K1,.10*1)
        q,n=noface(p,(0,0,0),(0,.040,.105)); gema(p,q+n*.004,n,.020,K1,'gelo','osso',1.5)
        for s in(-1,1):
            for (y,z,l,r,ab) in((-.300,.700,.155,.030,.75),(-.245,.690,.120,.025,.95),(-.350,.680,.105,.023,1.05)): q,n,D=pju(.70+(y+.30)*-1.2,s*34+s*(ab-.75)*50,.020); pino(p,q,n*1.+A(s*.25,.45,.35),l,r,'gelo' if r>.024 else 'gelo2',{'peito':.6,'escapE' if s>0 else 'escapD':.4},5)
        punho_pelo(p,'branco',tras=0)
    if sk=='h':      # laminas de prata nos ombros e no dorso, gemas verdes
        coleira(p,'roxo','prata',.048); q,n,D,W=na_col(180,.040); gema(p,q,n,.034,W,'gema','prata',1.3)
        for a in(-98,98,-52,52): q,n,D,W=na_col(a,.030); gema(p,q,n,.022,W,'gema','prata',1.3)
        for s in(-1,1):
            WS={'peito':.55,'escapE' if s>0 else 'escapD':.45}
            for u,a,l in((.58,38,.185),(.74,46,.205),(.90,56,.170)): q,n,D=pju(u,s*a,.006); lamina(p,q,n*.55+D*.85+A(s*.15,0,.25),D,l,.030,.010,'prata',WS,NU*.045,'prata2')
        for y,l,w in((-.085,.120,{'peito':1.}),(.010,.110,{'peito':.6,'lombo':.4}),(.105,.100,{'lombo':1.}),(.200,.085,{'garupa':.7,'lombo':.3})): q=p.c.raio((0,y,.56),(0,0,1),-.004)[0]; lamina(p,q,A(0,.55,1),A(0,1,0),l,.026,.011,'prata',w,A(0,.03,0),'prata2')
        pulseira(p,'roxo','prata',.150,.040,1)
        for s in(-1,1): q=h3(s*.052,.062,.082); lamina(p,q-UP*.01,-FW*.9+UP*.55+A(s*.35,0,0),UP,.150,.024,.010,'prata',K1,UP*.03,'prata2')
# ================================================ cores
def paleta(pelo,claro,crina,olho,lua,listra=None,garra=(246,236,208),**k):
    cr=A(*crina); d=dict(pelo=pelo,pelo2=mis(pelo,crina,.38),meio=mis(pelo,claro,.48),claro=claro,listra=listra or mis(crina,(20,14,30),.25),crina=crina,crina0=k.pop('crina0',tuple(int(x) for x in np.minimum(255,cr*1.25+10))),crina2=tuple(int(x) for x in cr*.80),crina3=tuple(int(x) for x in cr*.58),olho=olho,lua=lua,garra=garra,nariz=(62,38,58),risco=(28,20,34),pupila=(18,12,20),orelha=mis(pelo,(110,50,70),.55),dente=(252,244,222),goela=(92,26,42),gengiva=(150,62,84),lingua=(206,96,112),bigode=(240,234,244),
      couro=(122,76,46),couro2=(84,52,34),osso=(240,226,188),metal=(232,178,64),prata=(198,202,216),prata2=(128,130,150),branco=(236,234,242),branco2=(206,202,218),gema=(60,150,255),ambar=(255,170,50),noite=(40,34,122),turq=(28,124,136),roxo=(84,48,128),gelo=(120,222,250),gelo2=(70,172,226),pena1=(34,84,196),pena2=(236,150,46),pena3=(40,170,206)); d.update(k); return d
BR=dict(olho=.95,lua=.55); MT=dict(metal=.75,prata=.75,prata2=.65)
SK={
 '0':(paleta((138,92,172),(218,196,230),(66,52,128),(255,206,50),(244,232,255)),{}),
 'w':(paleta((56,54,66),(120,118,134),(34,33,42),(255,214,40),(206,220,255),listra=(26,25,32),crina0=(74,72,88)),dict(gema=.8)),
 'u':(paleta((150,94,54),(226,190,140),(88,50,28),(255,190,50),(255,206,96),crina0=(128,78,42),garra=(240,222,180)),dict(ambar=.6)),
 'e':(paleta((72,62,168),(168,160,226),(42,32,112),(255,216,90),(255,214,96),crina0=(92,64,180)),dict(gema=.8)),
 'p':(paleta((42,52,84),(92,118,150),(24,30,56),(70,246,226),(70,236,216),listra=(20,26,46),crina0=(40,72,104),gema=(64,226,222)),dict(gema=.7,turq=.1)),
 'x':(paleta((184,204,228),(228,236,248),(96,142,194),(60,214,255),(96,206,246),listra=(104,146,196),crina0=(160,200,234),garra=(150,226,250),nariz=(70,92,130)),dict(gelo=.35,gelo2=.25)),
 'h':(paleta((88,56,122),(168,148,190),(48,32,76),(60,250,170),(214,206,240),crina0=(112,70,148),garra=(214,216,232),gema=(50,236,160)),dict(gema=.8))}
def enxuga(p,nf,ang=15.):
    """junta os pedacos do recorte das cores: dentro de cada face mae sobra um poligono por cor"""
    fc=[i for i,q in enumerate(p.pai) if q<nf]; ou=[i for i,q in enumerate(p.pai) if q>=nf]; usa=np.unique(np.array([v for i in fc for v in p.F[i]])); _,prim,inv=np.unique(np.round(p.V[usa]/2e-5).astype(np.int64),axis=0,return_index=True,return_inverse=True); mp=dict(zip(usa.tolist(),inv.ravel().tolist())); bm=bmesh.new(); lv=bm.verts.layers.int.new('v'); VS=[bm.verts.new(p.V[usa[j]]) for j in prim]; cod={}
    for j,v in zip(prim,VS): v[lv]=int(usa[j])
    for i in fc:
        t=[mp[v] for v in p.F[i]]
        if len(set(t))<3: continue
        try: f=bm.faces.new([VS[k] for k in t])
        except ValueError: continue
        k=(int(p.pai[i]),p.C[i]); f.material_index=cod.setdefault(k,len(cod))
    bm.normal_update(); bmesh.ops.dissolve_limit(bm,angle_limit=rad(ang),use_dissolve_boundaries=False,verts=bm.verts[:],edges=bm.edges[:],delimit={'MATERIAL'}); cs=list(cod); bmesh.ops.triangulate(bm,faces=bm.faces[:]); bm.verts.index_update(); iv=[v[lv] for v in bm.verts]; n0=len(iv); oo=np.unique(np.array([v for i in ou for v in p.F[i]])); mo={int(v):n0+k for k,v in enumerate(oo)}
    ti={int(q):p.T[i] for i,q in enumerate(p.pai)}; F=[];C=[];T=[]
    for f in bm.faces: q,c=cs[f.material_index]; F.append(tuple(v.index for v in f.verts)); C.append(c); T.append(ti[q])
    for i in ou: F.append(tuple(mo[int(v)] for v in p.F[i])); C.append(p.C[i]); T.append(p.T[i])
    V=np.array([v.co for v in bm.verts]); bm.free(); p.V=np.vstack([V,p.V[oo]]); p.M=p.M[np.r_[np.array(iv,int),oo]]; p.F=F; p.C=C; p.T=np.array(T)
def monta(sk='0',sombra=1):
    c=Corpo(VOL); V,F=c.malha(.0072,2700,F6.ondedetalhe,sig=.46,it=22,cache='cache_tig'); p=PecasF(c); g=np.random.default_rng(5); V=np.array(V); V[:,2]=np.maximum(V[:,2],0); F=[tuple(f) for f in F]; nf=len(F); p.poe(V,F,['pelo']*nf,None,[1+.035*(g.random()-.5)*2 for _ in F]); p.bvh=BVHTree.FromPolygons([tuple(v) for v in V],F)
    cabeca(p); barbas(p); patas(p); juba(p); cauda(p); enfeita(p,sk); p.fecha(); p.recorta(nf,camadas(c,p.bvh,sk),passo=.0115)
    if sombra: p.sombra(n=28,r=.20,piso=.72)
    enxuga(p,nf); p.V=p.V*A(LG,1,1)*K; return p
def prova(sks,saida='/tmp/tigre_skins.png',graus=(0,45,90,180),w=440,cl='parado',f=0,el=40,k=165,ay=.66):
    fera.folha(['ftg'+s for s in sks],'f_tigre',[[dict(sp='ftg'+s,cl=cl,f=f,g=g,k=k,ay=ay,el=el) for g in graus] for s in sks],saida,w)
if __name__=='__main__':
    a=[x for x in sys.argv[1:] if x in SK] or ([] if 'poses' in sys.argv else list(SK)); P=None
    for s in a: P=monta(s); C,b=SK[s]; fera.malha('ftg'+s,P,C,{**BR,**b},MT)
    if 'poses' in sys.argv: import anim_tigre_fen as AN; AN.grava()
