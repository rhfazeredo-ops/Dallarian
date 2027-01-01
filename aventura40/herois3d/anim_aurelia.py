"""Aurelia: cajado na direita, mao esquerda aberta (cura, bencao, livro). Tabela ANH: h2 .58/.28 cura, h3 .66/.33 juizo do sol, h4 .58/.21 crava o cajado, h5 .38 asas (laco), h6 1.0/.32; golpes e m1 .64, a luz sai em .30
 m = mao direita no espaco do peito; z = direcao do cajado no MUNDO; e = mao esquerda no peito; ed/en = para onde vao os dedos e a palma esquerda (mundo)."""
import sys; from acao import *; import aurelia,heroi
from aurelia import peso_pano,raio_saia,ZS
r=Rig(aurelia.RACA); S_,C_=math.sin,math.cos; J=r.J
MO=moles(J,saia=.85,capa=1.15,cab=.42,tra=.26); [MO[k].update(k=120,am=14,cai=.35,lim=25) for k in('saiaF','saiaT','saiaE','saiaD')]; MO['capa1'].update(cai=.70,lim=75,k=75); MO['capa2'].update(cai=.62,lim=45); MO['capa3'].update(cai=.55,lim=45)
[MO[k].update(k=90,am=12,cai=.35,lim=30) for k in('cab2','cab3','tra_l','tra_r')]; MO['cab1'].update(k=110,am=10,cai=.2,lim=40)
# ---------------------------------------- saia que nunca deixa a perna furar: saia de referencia x pontos da perna, no quadro do quadril
AN_=np.radians(np.arange(0,360,20)); ZV=np.linspace(1.03,.10,10); _r=lambda z:.168+.02*min(1,(ZS-z)/.2)+float(raio_saia(z,.185))
PV=np.array([[(_r(z)*S_(a),.008-_r(z)*C_(a)*.94,z) for z in ZV] for a in AN_]); PW=peso_pano(PV.reshape(-1,3)); OS_=list(PW); PWm=np.stack([PW[k] for k in OS_],1)
PE_=[]
for l in 'lr':
    a,b,c,d=[J[k+l] for k in('thigh_','calf_','foot_','ball_')]
    PE_+=[('thigh_'+l,a+(b-a)*.55,.088),('thigh_'+l,a+(b-a)*.80,.076),('calf_'+l,b+A(0,-.01,0),.072),('calf_'+l,b+(c-b)*.30+A(0,.02,0),.074),('calf_'+l,b+(c-b)*.62+A(0,.01,0),.062),('calf_'+l,c,.060),('foot_'+l,c+A(0,.045,-.06),.040),('foot_'+l,d+A(0,.02,.03),.050),('ball_'+l,d+A(0,-.09,.02),.038)]
EIX=dict(saiaF=(-1,0,0),saiaT=(1,0,0),saiaE=(0,-1,0),saiaD=(0,1,0)); DIR=dict(saiaF=(0,-1),saiaT=(0,1),saiaE=(1,0),saiaD=(-1,0)); MX=rad(82)
def gira_m(M,p,R): N=np.eye(4); N[:3,:3]=R; N[:3,3]=p-R@p; return N@M
def abre_saia(L,laco,forca=1.):
    n=len(L); th=np.zeros((n,4)); BS=list(EIX); MM=[]
    for i,m in enumerate(L):
        iv=np.linalg.inv(m['pelvis']); B={k:iv@m[k] for k in OS_}; Q=[((iv@m[b]@np.r_[p,1])[:3],q) for b,p,q in PE_]; t=np.zeros(4); H=np.c_[PV.reshape(-1,3),np.ones(PV.shape[0]*PV.shape[1])]
        for it in range(16):
            C={k:(B[k] if k not in EIX else gira_m(B[k],A(*MO[k]['p']),eixo(EIX[k],t[BS.index(k)]))) for k in OS_}; X=sum(PWm[:,j:j+1]*(H@C[k].T)[:,:3] for j,k in enumerate(OS_)).reshape(PV.shape); pior=0; dt=np.zeros(4)
            for q,rr in Q:
                an=np.zeros(len(AN_)); R_=np.zeros(len(AN_)); ok=0
                for c in range(len(AN_)):
                    zc=X[c,:,2]; 
                    if q[2]<zc.min()-.03: R_[c]=np.nan; continue
                    o=np.argsort(zc); x,y=np.interp(q[2],zc[o],X[c,o,0]),np.interp(q[2],zc[o],X[c,o,1]); an[c]=math.atan2(x,-(y-.008)); R_[c]=math.hypot(x,y-.008)
                k_=~np.isnan(R_)
                if k_.sum()<3: continue
                f=math.atan2(q[0],-(q[1]-.008)); df=np.abs((an-f+math.pi)%TAU-math.pi); df[~k_]=9
                if df.min()>.45: continue
                w=1/(df[k_]+.05)**3; Rs=float((w*R_[k_]).sum()/w.sum()); e=math.hypot(q[0],q[1]-.008)+rr+.012-Rs
                if e>0:
                    pior=max(pior,e); d=A(S_(f),-C_(f)); 
                    for j,b in enumerate(BS): dt[j]=max(dt[j],e*max(0,d@A(*DIR[b]))**1.2/max(.30,1.05-q[2]))
            if pior<.004: break
            t=np.minimum(t+dt*1.5,MX)
        th[i]=t; MM.append(iv)
    ix=(lambda i:i%n) if laco else (lambda i:min(max(i,0),n-1)); mxx=np.array([np.max([th[ix(i+k)] for k in(-1,0,1)],0) for i in range(n)]); ss=forca*np.array([.25*mxx[ix(i-1)]+.5*mxx[i]+.25*mxx[ix(i+1)] for i in range(n)])
    for i,m in enumerate(L):
        R0=m['pelvis'][:3,:3]
        for j,b in enumerate(BS): p=(m['pelvis']@np.r_[A(*MO[b]['p']),1])[:3]; m[b]=gira_m(m[b],p,eixo(R0@A(*EIX[b]),ss[i,j]))
    return ss
def capa_fora(L):
    """capa sempre por fora da saia"""
    for m in L:
        iv=np.linalg.inv(m['pelvis']); X=sum(PWm[:,j:j+1]*(np.c_[PV.reshape(-1,3),np.ones(len(PWm))]@(iv@m[k]).T)[:,:3] for j,k in enumerate(OS_)); X=X[np.abs(X[:,0])<.28]; X=X[X[:,1]>0]
        for k in range(1,4):
            q=MO[f'capa{k}']; a=(iv@m[f'capa{k}']@np.r_[A(*q['p']),1])[:3]
            for _ in range(3):
                e=(iv@m[f'capa{k}']@np.r_[A(*q['p'])+un(q['d'])*q['L'],1])[:3]; w=np.exp(-((X[:,2]-e[2])/.10)**2); ne=(X[:,1]*(w>.3)).max()+.075 if (w>.3).any() else -9; f=ne-e[1]
                if f<=0: break
                R=m['pelvis'][:3,:3]; G=eixo(R@A(1,0,0),min(.5,f/max(.12,abs(a[2]-e[2])))); p=(m['pelvis']@np.r_[a,1])[:3]
                for j in range(k,4): m[f'capa{j}']=gira_m(m[f'capa{j}'],p,G)
class Ac(Acao):
    def clipe(s,nome,f,dur,laco=0,vento=0.):
        L=super().clipe(nome,f,dur,laco,vento); t=abre_saia(L,laco,dict(sela=.50,senta=.50,cai=.55).get(nome,1.)); capa_fora(L); print(nome,len(L),'saia ate',np.degrees(t.max(0)).round().astype(int)); return L
a=Ac(r,MO,heroi.OSSOS)
# ---------------------------------------- pose por chaves
BL={l:J['foot_'+l]-J['ball_'+l] for l in 'lr'}
def limpa():
    for b in ORD: M,t=r.T[b]; U,_,V=np.linalg.svd(M); R=U@V; h=J[b]; r.T[b]=(R,M@h+t-R@h)
def pe(l,v):
    """v=(x para fora,y,z,giro para fora,calcanhar) na bola do pe"""
    g=1 if l=='l' else -1; x,y,z,gz,cal=v; R=gr('z',g*gz)@gr('x',cal); al=A(x*g,y,z+J['ball_'+l][2])+R@BL[l]; r.perna(l,al,R); r.gira('ball_'+l,gr('z',g*gz)@gr('x',cal*.25)@r.T['ball_'+l][0].T)
def cajado(m,z,po=None,mundo=0):
    r.mao('r',A(*m) if mundo else r.peito(m),un(z),po=None if po is None else r.dpeito(po)); limpa(); r.arma('arma','r')
def esq(e,ed,en,po=(.85,.35,-.6)): r.mao('l',r.peito(e),palma=(un(ed),un(en)),po=r.dpeito(po)); limpa(); r.arma('arma_l','l')
P0=dict(q=(.0,0,-.018),qz=6,qx=0,tz=-4,tx=-2,ty=0,pl=(.120,-.145,0,14,0),pr=(.125,-.060,0,24,0),hx=-9,hz=4,hy=-3,m=(-.330,-.265,-.195),z=(-.03,.02,1),po=(-.8,.35,-.6),e=(.235,-.330,-.215),ed=(.30,-.92,.10),en=(-.10,.12,1),pe_=(.85,.35,-.6))
def chave(q,b=0.):
    a.mo('Idle_Loop',0); r.move((0,0,J['pelvis'][2]-r.p('pelvis')[2])); r.move((-r.p('pelvis')[0],-r.p('pelvis')[1]+.02,0)); r.gira('pelvis',gr('z',q['qz'])@gr('x',q['qx']),A(*q['q'])+A(0,0,-.004*b)); pe('l',q['pl']); pe('r',q['pr'])
    r.tronco(q['tx']+.8*b,q['ty'],q['tz'],.6); r.gira('head',gr('z',q['hz'])@gr('x',q['hx'])@gr('y',q['hy'])); cajado(A(*q['m'])+A(0,0,.004*b),q['z'],q['po']); esq(A(*q['e'])+A(0,0,.010*b),q['ed'],q['en'],q['pe_'])
def golpe(tab): T=[(t,{**(P0 if i==0 else {}),**d}) for i,(t,d) in enumerate(tab)]; return lambda t:chave(chaves(T,t))
def parado(t):
    w=t/2.4*TAU; b=S_(w); q=dict(P0); q.update(hz=P0['hz']+3*S_(w+.8),q=(.006*S_(w+1),0,-.018),ed=(.30+.05*S_(w),-.92,.10+.08*b)); chave(q,b)
def correr(t):
    """passada curta de quem corre de vestido; cajado deitado ao lado do corpo, uma mao no meio"""
    u=t/.62; w=u*TAU; a.mo('Jog_Fwd_Loop',u*23); pv=r.p('pelvis'); P=r.pes()
    for l in 'lr': p,R=P[l]; y=(p[1]-pv[1]); d=p[2]-.104; r.perna(l,A(p[0]*.92,pv[1]+y*(.72 if y<0 else .66),.104+d*(.60 if d>0 else 1)),R)
    r.tronco(1,0,2.5*S_(w),1.); c=r.p('spine_03'); cajado(c+A(-.370,-.02-.04*S_(w),-.345+.012*S_(2*w)),(.17,-.95,.27+.03*S_(w)),(-.8,.5,-.3),1); r.gira('head',gr('x',-13)); r.arma('arma_l','l'); limpa()
# a luz sai em .30
ABRE=dict(e=(.400,-.200,-.060),ed=(.75,-.55,.35),en=(.1,-.45,.9))
g1=golpe([(0,{}),(.12,dict(q=(-.01,.045,-.035),qz=-10,tz=-26,tx=-6,pl=(.12,-.16,.02,10,0),m=(-.36,-.05,.02),z=(-.10,.42,.90),e=(.10,-.42,-.02),ed=(-.1,-.85,.5),en=(-.6,-.5,.3),hz=18)),(.19,dict(qz=-12,tz=-30,m=(-.36,-.01,.05),z=(-.10,.50,.86),pl=(.12,-.24,.03,10,0))),
 (.26,dict(q=(.0,-.06,-.055),qz=6,tz=8,tx=6,pl=(.12,-.30,0,8,0),pr=(.13,.0,0,26,20),m=(-.24,-.42,.10),z=(-.02,-.38,.92),hz=-2)),(.30,dict(q=(.0,-.085,-.065),qz=12,tz=20,tx=9,pr=(.13,.0,0,26,30),m=(-.15,-.53,.10),z=(.02,-.74,.67),hz=-8,**ABRE)),(.37,dict(q=(.0,-.09,-.065),m=(-.15,-.54,.06),z=(.02,-.84,.54))),(.46,dict(m=(-.16,-.52,.05),z=(.02,-.80,.60))),(.64,dict(q=(0,-.03,-.03),qz=7,tz=2,tx=1,pl=(.12,-.20,0,12,0),pr=(.125,-.03,0,24,8),m=(-.30,-.34,-.12),z=(-.02,-.20,.98),hz=2,**{k:P0[k] for k in('e','ed','en')}))])
# 2: varre de fora para dentro, a cabeca do cajado desenha um arco
g2=golpe([(0,{}),(.12,dict(q=(-.03,.02,-.03),qz=-18,tz=-44,tx=-2,m=(-.44,-.02,.04),z=(-.62,.30,.72),e=(.06,-.38,-.10),ed=(-.6,-.6,.3),en=(-.3,-.3,.9),hz=30,pr=(.14,-.02,0,30,0))),(.19,dict(qz=-20,tz=-50,m=(-.45,.02,.07),z=(-.66,.38,.66),pl=(.12,-.22,.02,10,0))),
 (.26,dict(q=(.0,-.05,-.05),qz=0,tz=-4,tx=6,pl=(.12,-.27,0,8,0),pr=(.14,-.02,0,26,16),m=(-.30,-.42,.10),z=(-.42,-.62,.66),hz=4)),(.30,dict(q=(.015,-.07,-.058),qz=12,tz=24,tx=8,m=(-.10,-.50,.09),z=(.02,-.78,.62),pr=(.14,-.02,0,26,28),hz=-12,**ABRE)),(.38,dict(q=(.025,-.07,-.055),qz=18,tz=42,m=(.02,-.44,.06),z=(.52,-.60,.62),hz=-26)),(.46,dict(m=(.03,-.42,.05),z=(.56,-.54,.64))),(.64,dict(q=(0,-.02,-.03),qz=8,tz=6,tx=1,pl=(.12,-.19,0,12,0),pr=(.125,-.04,0,24,6),m=(-.25,-.34,-.12),z=(.10,-.18,.97),hz=-2,**{k:P0[k] for k in('e','ed','en')}))])
# 3: ergue o cajado ao ceu e chama o raio, batendo a ponta no chao
g3=golpe([(0,{}),(.12,dict(q=(0,.02,.0),qz=-2,tz=-8,tx=-9,m=(-.26,-.24,.34),z=(-.08,.10,.99),e=(.34,-.18,.16),ed=(.45,-.25,.85),en=(-.3,-.9,.2),hx=-18,pl=(.12,-.15,0,12,14),pr=(.125,-.05,0,22,16))),(.21,dict(q=(0,.03,.012),tx=-12,m=(-.24,-.22,.42),z=(-.06,.14,.98),hx=-22)),
 (.27,dict(q=(0,-.03,-.05),tx=6,tz=6,qz=6,m=(-.24,-.38,.10),z=(-.04,-.16,.98),hx=-10,pl=(.125,-.22,0,12,0),pr=(.13,-.02,0,24,12))),(.30,dict(q=(0,-.045,-.080),tx=12,tz=10,m=(-.24,-.42,-.12),z=(-.02,-.26,.96),e=(.36,-.36,-.04),ed=(.35,-.80,.30),en=(.0,-.35,.95),hx=-6)),(.35,dict(q=(0,-.045,-.085),m=(-.24,-.42,-.14),z=(-.02,-.30,.95))),(.46,dict(tx=10)),(.64,dict(q=(0,-.02,-.03),tx=0,tz=0,qz=6,m=(-.31,-.30,-.18),z=(-.02,-.06,1),hx=-9,pl=(.12,-.16,0,13,0),pr=(.125,-.05,0,24,0),**{k:P0[k] for k in('e','ed','en')}))])
# Clarao Sagrado: recolhe o cajado no peito e empurra o cone de luz com o corpo todo
m1=golpe([(0,{}),(.11,dict(q=(-.01,.05,-.07),qz=-14,tz=-34,tx=4,m=(-.20,-.20,-.04),z=(-.20,.30,.93),e=(.02,-.34,.02),ed=(-.3,-.5,.8),en=(-.3,-.8,.2),hz=22,pl=(.12,-.18,.03,10,0))),(.21,dict(q=(-.01,.065,-.075),qz=-16,tz=-40,m=(-.24,-.12,-.02),z=(-.16,.40,.90))),
 (.27,dict(q=(.0,-.06,-.09),qz=4,tz=6,tx=10,pl=(.125,-.36,0,8,0),pr=(.14,.04,0,24,22),m=(-.20,-.44,.0),z=(.0,-.72,.69),hz=0)),(.30,dict(q=(.0,-.11,-.11),qz=12,tz=20,tx=13,pr=(.14,.04,0,24,34),m=(-.10,-.55,-.02),z=(.05,-.95,.30),e=(.18,-.50,.02),ed=(.1,-.5,.86),en=(0,-.9,-.1),hz=-8,hx=-14)),(.40,dict(q=(.0,-.12,-.115),m=(-.10,-.56,-.01),z=(.05,-.96,.28),e=(.24,-.50,.04))),(.49,dict(m=(-.11,-.53,.0),z=(.05,-.93,.36))),(.64,dict(q=(0,-.04,-.04),qz=7,tz=4,tx=3,pl=(.12,-.22,0,12,0),pr=(.125,-.03,0,24,8),m=(-.28,-.36,-.12),z=(-.02,-.30,.95),hz=2,hx=-9,**{k:P0[k] for k in('e','ed','en')}))])
# Clarao Restaurador: junta a luz no peito e abre as duas maos ao alto
h2=golpe([(0,{}),(.10,dict(q=(0,-.01,-.065),tx=12,tz=0,qz=2,m=(-.22,-.34,-.16),z=(.10,-.12,.98),e=(.06,-.30,-.12),ed=(-.5,-.4,.3),en=(0,.3,.9),hx=8,hz=0)),(.20,dict(q=(0,.0,-.01),tx=-4,m=(-.30,-.28,.22),z=(-.10,-.04,.99),e=(.28,-.28,.20),ed=(.25,-.35,.9),en=(-.2,.3,.9),hx=-12)),
 (.28,dict(q=(0,.015,.030),tx=-14,tz=0,m=(-.36,-.12,.46),z=(-.24,.02,.97),e=(.37,-.12,.46),ed=(.42,-.10,.9),en=(-.3,-.55,.75),hx=-22,hy=0,pl=(.12,-.13,0,14,22),pr=(.125,-.06,0,22,22))),(.40,dict(tx=-15,m=(-.38,-.10,.47),z=(-.28,.03,.96),e=(.39,-.10,.47))),(.58,dict(q=(0,0,-.01),tx=-5,m=(-.35,-.24,.05),z=(-.08,.02,1),e=(.32,-.26,.02),hx=-11,pl=(.12,-.145,0,14,4),pr=(.125,-.06,0,24,4),ed=(.4,-.7,.5),en=(-.2,-.1,.95)))])
# Juizo do Sol: ergue a mao e o cajado, e faz o sol descer sobre o inimigo
h3=golpe([(0,{}),(.11,dict(q=(0,.03,-.03),qz=-6,tz=-14,tx=-8,m=(-.28,-.18,.28),z=(-.10,.12,.98),e=(.26,-.24,.24),ed=(.1,-.3,.95),en=(-.1,-.9,.2),hx=-18,hz=8)),(.22,dict(q=(0,.035,.01),tx=-13,m=(-.28,-.10,.44),z=(-.06,.16,.98),e=(.28,-.14,.45),ed=(.1,-.1,1),en=(-.1,-1,.1),hx=-24,pl=(.12,-.20,0,12,16),pr=(.125,-.04,0,24,14))),
 (.29,dict(q=(0,-.05,-.05),qz=2,tz=2,tx=4,m=(-.24,-.40,.30),z=(-.02,-.34,.94),e=(.24,-.44,.26),ed=(.1,-.6,.8),en=(0,-.8,.55),hx=-10,hz=0,pl=(.12,-.30,0,10,0),pr=(.13,.0,0,26,20))),(.33,dict(q=(0,-.08,-.075),qz=6,tz=8,tx=11,m=(-.18,-.52,.10),z=(.02,-.66,.75),e=(.24,-.52,.06),ed=(.1,-.88,.45),en=(0,-.45,.9),hx=-8,pr=(.13,.0,0,26,30))),(.43,dict(m=(-.18,-.52,.07),z=(.02,-.70,.71),e=(.24,-.52,.03))),(.66,dict(q=(0,-.02,-.03),qz=6,tz=0,tx=0,m=(-.31,-.30,-.16),z=(-.02,-.08,1),hx=-9,hz=3,pl=(.12,-.17,0,13,0),pr=(.125,-.05,0,24,2),**{k:P0[k] for k in('e','ed','en')}))])
# Terra Santa: oracao com o cajado junto ao peito, sobe e crava no chao de joelho dobrado
h4=golpe([(0,{}),(.10,dict(q=(0,.01,.01),tx=-7,tz=-4,m=(-.17,-.33,.22),z=(-.02,.03,1),e=(.12,-.35,.04),ed=(-.45,-.5,.75),en=(-.2,.75,.6),hx=-14,hz=0,pl=(.12,-.16,0,12,12),pr=(.125,-.04,0,22,14))),(.15,dict(q=(0,.01,.018),tx=-9,m=(-.17,-.33,.27))),
 (.21,dict(q=(0,-.05,-.22),tx=14,tz=0,qz=2,m=(-.27,-.38,.05),z=(-.13,-.05,1),e=(.20,-.38,-.10),ed=(-.25,-.9,.3),en=(-.2,.3,.95),hx=-4,pl=(.13,-.27,0,10,0),pr=(.13,.13,0,16,42))),(.25,dict(q=(0,-.05,-.235),tx=16,m=(-.27,-.39,.035))),(.40,dict(q=(0,-.05,-.22),tx=11,hx=-12)),(.58,dict(q=(0,-.01,-.04),tx=0,tz=-2,qz=5,m=(-.28,-.31,-.17),z=(-.02,.0,1),e=(.19,-.34,-.19),ed=(.1,-.9,.25),en=(-.1,.2,1),hx=-9,hz=3,pl=(.12,-.17,0,13,0),pr=(.125,-.03,0,24,6)))])
def voa(t):
    """Asas da Aurora: desliza no ar, peito a frente, bracos abertos para tras, pernas juntas"""
    u=t/.38; b=S_(u*TAU); a.mo('Idle_Loop',0); r.move((0,0,J['pelvis'][2]+.07+.012*b-r.p('pelvis')[2])); p=r.p('pelvis'); r.move((-p[0],-p[1],0)); r.gira('pelvis',r.T['pelvis'][0].T); r.gira('pelvis',gr('x',24)); r.move((0,0,0)); p=r.p('pelvis')
    for l,g,y,z in(('l',1,.20+.01*b,-.76),('r',-1,.36-.01*b,-.62)): r.perna(l,p+A(g*.085,y,z),gr('z',g*6)@gr('x',48 if l=='l' else 62),jo=(g*.15,-1,-.2))
    r.tronco(-10,0,0,.3); r.gira('head',gr('x',-20)); cajado((-.46,-.08,-.06+.02*b),(-.30,-.72,.62),(-.6,.6,-.5)); esq((.50,-.06,.04+.03*b),(.90,-.10,.35),(-.25,-.45,.85),(.4,.7,-.5))
# Encarnacao do Sol: abraca o cajado, encolhe e se abre inteira no ar
h6=golpe([(0,{}),(.14,dict(q=(0,-.01,-.16),tx=24,tz=0,qz=0,m=(-.14,-.32,-.06),z=(.06,-.06,1),e=(.05,-.32,-.02),ed=(-.75,-.2,.55),en=(-.2,.95,0),hx=14,hz=0,hy=0,pl=(.12,-.14,0,12,10),pr=(.12,-.02,0,16,26))),(.22,dict(q=(0,0,-.06),tx=4,m=(-.22,-.30,.12),z=(-.06,.0,1),e=(.18,-.34,.10),ed=(.0,-.5,.8),en=(-.2,.3,.8),hx=-8)),
 (.32,dict(q=(0,.03,.075),tx=-17,m=(-.45,-.05,.36),z=(-.36,.05,.93),e=(.50,-.04,.33),ed=(.80,-.10,.58),en=(-.25,-.70,.65),hx=-24,pl=(.10,-.10,.035,10,34),pr=(.10,.02,.05,12,44))),(.50,dict(q=(0,.03,.095),tx=-19,m=(-.46,-.03,.38),e=(.51,-.02,.35),pl=(.10,-.10,.055,10,36),pr=(.10,.02,.07,12,46))),(.74,dict(q=(0,.02,.06),tx=-14,m=(-.45,-.06,.30),e=(.49,-.06,.26),pl=(.10,-.11,.02,11,30),pr=(.10,.0,.035,14,38))),(1.,P0)])
def rola(t):
    """esquiva: de vestido nao rola no chao, rodopia baixo com o cajado junto ao corpo e a saia abrindo"""
    u=t/.44; k=S_(math.pi*min(1,u*1.05)); q=dict(P0); q.update(q=(0,-.04*k,-.018-.20*k),tx=-2+20*k,qz=6*(1-k),tz=-4*(1-k),m=tuple(A(*P0['m'])*(1-k)+A(-.24,-.34,-.02)*k),z=(-.03-.40*k,.02-.25*k,1),e=tuple(A(*P0['e'])*(1-k)+A(.30,-.26,-.10)*k),pl=(.120-.02*k,-.145-.06*k,0,14,20*k),pr=(.125-.02*k,-.060+.10*k,0,24,34*k)); chave(q)
    R=gr('z',-360*(.5*u+.5*float(sm(u)))); r.T={b:(R@M,R@c) for b,(M,c) in r.T.items()}; r.ex={b:(R@M,R@c) for b,(M,c) in r.ex.items()}
def sela(t):
    b=S_(t/2.4*TAU); a.mo('Idle_Loop',t/2.4*60); pernas_sela(r); r.tronco(4); cajado((-.48,-.20,-.10+.004*b),(-.02,-.10,1),(-.8,.35,-.5)); esq((.05,-.38,-.26),(-.35,-.85,-.1),(-.4,.1,-.9),(.9,.3,-.5)); r.gira('head',gr('x',-12))
def senta(t): b=S_(t/2.4*TAU); a.mo('Sitting_Idle_Loop',t/2.4*40); cajado((-.45,-.26,.04+.004*b),(-.04,-.06,1),(-.8,.35,-.5)); esq((.14,-.34,-.34),(-.2,-.95,-.1),(0,0,-1))
def cai(t): a.mo('Death01',min(57,t*38),.35); r.arma('arma','r'); r.arma('arma_l','l')
CL=dict(parado=(parado,2.4,1),correr=(correr,.62,1),g1=(g1,.64,0),g2=(g2,.64,0),g3=(g3,.64,0),m1=(m1,.64,0),h2=(h2,.58,0),h3=(h3,.66,0),h4=(h4,.58,0),h5=(voa,.38,1),h6=(h6,1.,0),rola=(rola,.44,0),cai=(cai,1.5,0),sela=(sela,2.4,1),senta=(senta,2.4,1))
if __name__=='__main__':
    for n,v in CL.items(): a.clipe(n,*v)
    print('quadros, bytes',a.grava(heroi.M_+'aurelia.p3'))
