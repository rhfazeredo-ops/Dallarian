"""Ignara: dancarina do fogo. Quadril solto, bracos largos, palmas para cima com as chamas (ossos arma e arma_l). Tabela ANH: h2 escudo .56/.33, h3 meteoros .66/.33, h4 anel .58/.33, h5 sopro 1.55 (laco), h6 fenix 1.0/.32; golpes e m1 .64, o fogo sai em .30
 d/e = mao direita/esquerda no espaco do peito; dd/ed = para onde vao os dedos; dn/en = para onde a palma olha (mundo). A chama pende para tras do movimento da mao sozinha (fogo())."""
import sys; from acao import *; import ignara,heroi
from ignara import peso_pano,raio_saia,ZS
r=Rig(ignara.RACA); S_,C_=math.sin,math.cos; J=r.J
MO=moles(J,saia=.85,capa=1.15,cab=.40,tra=.26); [MO[k].update(k=120,am=14,cai=.35,lim=25) for k in('saiaF','saiaT','saiaE','saiaD')]; MO['capa1'].update(cai=.70,lim=75,k=75); MO['capa2'].update(cai=.62,lim=45); MO['capa3'].update(cai=.55,lim=45)
[MO[k].update(k=78,am=8.5,cai=.35,lim=34) for k in('cab2','cab3')]; MO['cab1'].update(k=110,am=9,cai=.2,lim=40)
# ---------------------------------------- saia que nunca deixa a perna furar (conta de anim_aurelia.py): saia de referencia x pontos da perna, no quadro do quadril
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
# ---------------------------------------- chamas
def fogo(L,laco,fps,vento=(0,0,0),solta=(),apaga=0):
    """a chama nasce na palma, sobe, e fica para tras quando a mao corre; solta = (mao,instante): no disparo ela salta a frente da palma"""
    n=len(L); ix=(lambda i:i%n) if laco else (lambda i:min(max(i,0),n-1))
    for l,o,g in(('r','arma','r'),('l','arma_l','l')):
        P=np.array([(m['hand_'+l]@np.r_[r.punho(l),1])[:3] for m in L]); N=np.array([m['hand_'+l][:3,:3]@A(0,0,-1) for m in L]); V=np.array([(P[ix(i+1)]-P[ix(i-1)])*fps/2 for i in range(n)]); V=np.array([V[ix(i-1)]*.3+V[i]*.45+V[ix(i+1)]*.25 for i in range(n)]); sg=1 if l=='r' else -1
        for i,m in enumerate(L):
            w=TAU*(i/n*(max(1,round(n/fps*1.7)) if laco else n/fps*1.7)); u=A(0,0,1.)-np.clip(V[i]*.20,-1.1,1.1)+A(*vento)+A(.07*S_(w+sg),.06*C_(w*1.0+2*sg),0)+N[i]*.22; u[2]=max(u[2],.35); z=un(u); x=un(A(1,0,0)-z*z[0]); R=np.stack([x,np.cross(z,x),z],1)@gr('z',16*S_(w+1.3*sg)); d=N[i]*.004
            for q,t in solta:
                if q==l: d=d+A(0,-.16,.02)*math.exp(-(((i/fps)-t-.02)/.035)**2)
            if apaga and i/fps>apaga:   # caiu: o fogo se apaga (recolhe para dentro do tronco)
                Q=m['spine_03'][:3,:3]; R=np.stack([Q@A(1,0,0),Q@A(0,1,0),Q@A(0,0,1)],1); m[o]=np.eye(4); m[o][:3,:3]=R; m[o][:3,3]=(m['spine_03']@np.r_[A(-sg*.030,.012,J['spine_03'][2]-.05),1])[:3]; continue
            M=np.eye(4); M[:3,:3]=R; M[:3,3]=P[i]+d; m[o]=M
EX=dict(correr=dict(vento=(0,.55,0)),g1=dict(solta=(('r',.30),)),g2=dict(solta=(('l',.30),)),g3=dict(solta=(('r',.30),('l',.30))),m1=dict(solta=(('r',.30),('l',.30))),h5=dict(vento=(0,-.55,0)),cai=dict(apaga=.40))
class Ac(Acao):
    def clipe(s,nome,f,dur,laco=0,vento=0.):
        L=super().clipe(nome,f,dur,laco,vento); t=abre_saia(L,laco,dict(sela=.50,senta=.50,cai=.55).get(nome,1.)); capa_fora(L); fogo(L,laco,s.C[nome][1],**EX.get(nome,{})); print(nome,len(L),'saia ate',np.degrees(t.max(0)).round().astype(int)); return L
a=Ac(r,MO,heroi.OSSOS)
# ---------------------------------------- pose por chaves
BL={l:J['foot_'+l]-J['ball_'+l] for l in 'lr'}
def limpa():
    for b in ORD: M,t=r.T[b]; U,_,V=np.linalg.svd(M); R=U@V; h=J[b]; r.T[b]=(R,M@h+t-R@h)
def pe(l,v):
    """v=(x para fora,y,z,giro para fora,calcanhar) na bola do pe"""
    g=1 if l=='l' else -1; x,y,z,gz,cal=v; R=gr('z',g*gz)@gr('x',cal); al=A(x*g,y,z+J['ball_'+l][2])+R@BL[l]; r.perna(l,al,R); r.gira('ball_'+l,gr('z',g*gz)@gr('x',cal*.25)@r.T['ball_'+l][0].T)
def maos(d,dd,dn,e,ed,en,pd=(-.55,.55,-.75),pe_=(.55,.55,-.75)):
    r.mao('r',r.peito(d),palma=(un(dd),un(dn)),po=r.dpeito(pd)); limpa(); r.mao('l',r.peito(e),palma=(un(ed),un(en)),po=r.dpeito(pe_)); limpa(); r.arma('arma','r'); r.arma('arma_l','l')
UP=(0,0,1); DP=dict(d=(-.485,-.225,-.040),dd=(-.84,-.52,.16),dn=(.10,-.06,1),pd=(-.45,.60,-.75),e=(.495,-.205,.015),ed=(.84,-.50,.18),en=(-.10,-.06,1),pe_=(.45,.60,-.75))
P0=dict(q=(-.040,.0,-.030),qz=-10,qx=0,qy=-7,tz=7,tx=-5,ty=6,pl=(.170,-.170,0,26,14),pr=(.105,.030,0,20,0),hx=-15,hz=5,hy=4,g=0.,**DP)   # peso na perna direita, quadril para o lado, pe esquerdo na ponta
MD=lambda *k:{n:P0[n] for n in k}; VD=MD('d','dd','dn','pd'); VE=MD('e','ed','en','pe_')
def chave(q,b=0.,c=0.):
    a.mo('Idle_Loop',0); r.move((0,0,J['pelvis'][2]-r.p('pelvis')[2])); r.move((-r.p('pelvis')[0],-r.p('pelvis')[1]+.02,0)); r.gira('pelvis',r.T['pelvis'][0].T); r.gira('pelvis',gr('z',q['qz'])@gr('x',q['qx'])@gr('y',q['qy']),A(*q['q'])+A(0,0,-.004*b)); pe('l',q['pl']); pe('r',q['pr'])
    r.tronco(q['tx']+.8*b,q['ty'],q['tz'],.6); r.gira('head',gr('z',q['hz'])@gr('x',q['hx'])@gr('y',q['hy'])); maos(A(*q['d'])+A(0,0,.012*b),q['dd'],q['dn'],A(*q['e'])+A(0,0,.012*c),q['ed'],q['en'],q['pd'],q['pe_'])
    if q['g']: R=gr('z',q['g']); r.T={k:(R@M,R@t) for k,(M,t) in r.T.items()}; r.ex={k:(R@M,R@t) for k,(M,t) in r.ex.items()}
def golpe(tab): T=[(t,{**(P0 if i==0 else {}),**d}) for i,(t,d) in enumerate(tab)]; return lambda t:chave(chaves(T,t))
def parado(t):
    """balanca o quadril de um lado para o outro, as maos sobem uma de cada vez"""
    w=t/2.4*TAU; b=S_(w); c=C_(w); q=dict(P0); q.update(q=(-.040+.016*b,0,-.030-.004*c),qy=-7+3*b,qz=-10+2.5*c,ty=6-3*b,tz=7-2*c,hz=5+4*S_(w+.9),hy=4-2*b,pl=(.170,-.170,0,26,14+4*b)); chave(q,1.6*b,-1.6*b)
def correr(t):
    """corre leve e larga: quadril rebola, bracos abertos atras, as chamas ficam para tras"""
    u=t/.62; w=u*TAU; a.mo('Jog_Fwd_Loop',u*23); pv=r.p('pelvis'); P=r.pes(); r.gira('pelvis',gr('y',4*S_(w))@gr('z',4*S_(w)))
    for l in 'lr': p,R=P[l]; y=(p[1]-pv[1]); d=p[2]-.104; r.perna(l,A(p[0]*.92,pv[1]+y*(.80 if y<0 else .74),.104+d*(.72 if d>0 else 1)),R)
    r.tronco(4,-4*S_(w),-5*S_(w),.9); s=S_(w); q2=S_(2*w); r.gira('head',gr('x',-17)); maos((-.455,-.02-.085*s,-.150+.020*q2),(-.80,-.52,.10),(.05,-.15,1),(.455,-.02+.085*s,-.150+.020*q2),(.80,-.52,.10),(-.05,-.15,1),(-.4,.8,-.5),(.4,.8,-.5))
FR=dict(dd=(.05,-.45,.89),dn=(0,-1,.25)); FE=dict(ed=(-.05,-.45,.89),en=(0,-1,.25))   # palma para a frente
# golpe 1: lanca por cima do ombro com a direita, a esquerda abre para tras e o pe de tras sobe
g1=golpe([(0,{}),(.11,dict(q=(-.03,.07,-.035),qz=-34,qy=-5,tz=-28,tx=-9,ty=3,pl=(.13,-.20,.05,14,0),pr=(.12,.07,0,34,0),d=(-.44,.08,.17),dd=(-.35,.55,.75),dn=(.2,-.1,1),pd=(-.9,.2,-.2),e=(.24,-.50,.05),ed=(.25,-.95,.1),hz=34,hy=0)),(.19,dict(q=(-.03,.085,-.03),qz=-38,tz=-34,d=(-.42,.12,.22),pl=(.13,-.28,.07,10,0))),
 (.25,dict(q=(0,-.03,-.06),qz=-4,qy=0,tz=-2,tx=4,pl=(.13,-.33,0,8,0),pr=(.13,.06,0,28,18),d=(-.27,-.22,.30),dd=(-.05,-.1,1),dn=(0,-1,.35),e=(.40,-.28,.0),hz=4)),(.30,dict(q=(.01,-.11,-.085),qz=20,tz=26,tx=14,ty=-4,pr=(.14,.07,0,24,40),d=(-.10,-.58,.09),**FR,pd=(-.7,.4,-.4),e=(.50,.05,-.02),ed=(.85,.35,.2),hz=-16,hx=-12)),(.37,dict(q=(.01,-.115,-.085),qz=24,tz=32,d=(-.04,-.58,.01),dd=(.1,-.75,.65),dn=(0,-.75,-.6))),(.46,dict(d=(-.08,-.52,-.05),dd=(.0,-.9,.3),dn=(0,-.3,-.2))),(.64,dict(q=(-.02,-.03,-.035),qz=-2,qy=-4,tz=4,tx=-1,ty=2,pl=(.15,-.22,0,20,4),pr=(.11,.03,0,22,8),hz=2,hx=-15,**VD,**VE))])
# golpe 2: esquerda em chicote, de fora para dentro, o quadril puxa
g2=golpe([(0,{}),(.11,dict(q=(.02,.04,-.055),qz=34,qy=6,tz=34,tx=2,ty=-4,pr=(.13,-.19,.04,14,0),pl=(.14,.08,0,34,0),e=(.55,.04,.05),ed=(.85,.35,.35),en=(-.2,-.3,1),pe_=(.3,.9,-.3),d=(-.20,-.46,-.04),dd=(-.15,-.95,.1),hz=-38,hy=0)),(.19,dict(q=(.02,.055,-.06),qz=39,tz=40,e=(.54,.10,.08),pr=(.13,-.27,.05,10,0))),
 (.25,dict(q=(.0,-.03,-.07),qz=6,qy=0,tz=4,tx=6,pr=(.13,-.31,0,8,0),pl=(.14,.07,0,28,18),e=(.42,-.38,.12),ed=(.45,-.75,.45),en=(-.5,-.6,.6),d=(-.42,-.24,-.02),hz=-6)),(.30,dict(q=(-.01,-.09,-.085),qz=-20,tz=-24,tx=10,ty=4,pl=(.15,.08,0,24,38),e=(.10,-.58,.08),**FE,pe_=(.7,.4,-.4),d=(-.50,.06,.02),dd=(-.85,.35,.25),hz=14,hx=-12)),(.38,dict(qz=-27,tz=-40,e=(-.06,-.54,.06),ed=(-.6,-.7,.3),en=(-.4,-.3,.7),hz=26)),(.47,dict(qz=-26,tz=-38,e=(-.05,-.50,.02))),(.64,dict(q=(-.03,-.02,-.035),qz=-12,qy=-5,tz=2,tx=-2,ty=4,pr=(.11,-.08,0,20,0),pl=(.16,-.02,0,26,12),hz=8,hx=-15,**VD,**VE))])
# golpe 3: rodopio inteiro e as duas maos empurram
g3=golpe([(0,{}),(.09,dict(q=(0,.0,-.085),qz=22,qy=0,tz=24,tx=8,ty=0,g=20,pl=(.10,-.08,0,10,20),pr=(.10,.02,0,10,24),d=(-.14,-.36,-.02),dd=(.4,-.7,.4),dn=(.3,.1,1),e=(.18,-.34,-.06),ed=(-.4,-.7,.4),en=(-.3,.1,1),hz=-20,hy=0)),
 (.16,dict(q=(0,0,-.02),qz=0,tz=-12,tx=-4,g=-120,pl=(.09,-.05,.02,6,30),pr=(.09,.05,.04,10,36),d=(-.50,.0,.10),dd=(-.95,-.1,.3),e=(.50,.0,.10),ed=(.95,-.1,.3),hz=10)),(.24,dict(q=(0,-.01,-.03),g=-290,tz=-6,tx=2,pl=(.12,-.20,.03,6,4),pr=(.12,.06,0,18,16),d=(-.36,-.24,.16),e=(.36,-.24,.16),hz=4)),
 (.30,dict(q=(0,-.11,-.095),g=-360,qz=0,tz=0,tx=16,pl=(.13,-.33,0,8,0),pr=(.13,.09,0,20,42),d=(-.13,-.56,.09),e=(.13,-.56,.09),**FR,**FE,hz=0,hx=-14)),(.37,dict(tx=18,d=(-.15,-.57,.05),e=(.15,-.57,.05))),(.46,dict(d=(-.24,-.50,.02),e=(.24,-.50,.02))),(.64,dict(q=(-.02,-.03,-.035),g=-360,qz=-6,qy=-4,tz=3,tx=-1,ty=3,pl=(.15,-.21,0,20,6),pr=(.11,.03,0,20,6),hz=4,hx=-15,**VD,**VE))])
# Bola de Fogo: junta as duas chamas no quadril direito, gira o corpo e empurra
m1=golpe([(0,{}),(.12,dict(q=(-.03,.06,-.10),qz=-34,qy=-4,tz=-38,tx=8,ty=4,pl=(.14,-.20,.03,12,0),pr=(.14,.08,0,36,0),d=(-.25,-.10,-.20),dd=(.1,-.6,-.75),dn=(.75,-.6,.2),pd=(-.9,.5,.2),e=(-.10,-.27,-.06),ed=(-.55,-.2,.8),en=(-.5,-.5,-.7),pe_=(.7,-.2,-.5),hz=42,hy=0)),(.21,dict(q=(-.03,.075,-.115),qz=-38,tz=-44,d=(-.27,-.06,-.19),e=(-.13,-.24,-.05),pl=(.14,-.30,.04,10,0))),
 (.26,dict(q=(0,-.05,-.10),qz=-6,tz=-6,tx=12,pl=(.14,-.38,0,8,0),pr=(.14,.09,0,28,18),d=(-.16,-.40,-.05),e=(.02,-.42,.03),dd=(.1,-.6,-.5),dn=(.3,-1,.0),ed=(-.2,-.4,.85),en=(0,-1,0),hz=6)),(.30,dict(q=(.0,-.13,-.12),qz=10,tz=12,tx=18,ty=0,pr=(.15,.10,0,24,42),d=(-.06,-.58,-.02),dd=(-.25,-.35,-.9),dn=(0,-1,.2),e=(.07,-.58,.08),ed=(.15,-.35,.92),en=(0,-1,.1),hz=-6,hx=-16)),(.38,dict(q=(0,-.14,-.12),tx=20,d=(-.07,-.59,-.02),e=(.08,-.59,.08))),(.48,dict(d=(-.16,-.54,-.02),dd=(-.5,-.7,-.2),dn=(0,-.6,.8),e=(.18,-.53,.04),ed=(.4,-.75,.5),en=(0,-.5,.8))),(.64,dict(q=(-.02,-.04,-.04),qz=-4,qy=-4,tz=4,tx=0,ty=3,pl=(.15,-.24,0,20,2),pr=(.12,.04,0,22,8),hz=2,hx=-15,**VD,**VE))])
# Escudo de Fogo: encolhe, rodopia na ponta do pe e abre os bracos, o fogo fica em roda
h2=golpe([(0,{}),(.10,dict(q=(0,-.01,-.12),qz=20,qy=0,tz=26,tx=14,ty=0,g=22,pl=(.10,-.10,0,12,18),pr=(.10,.02,0,14,22),d=(.10,-.33,-.02),dd=(.75,-.4,.5),dn=(.2,.2,1),pd=(-.7,-.1,-.6),e=(-.10,-.37,.05),ed=(-.75,-.4,.5),en=(-.2,.2,1),pe_=(.7,-.1,-.6),hx=4,hz=-10,hy=0)),
 (.20,dict(q=(0,0,.02),qz=0,tz=-16,tx=-3,g=-130,pl=(.07,-.07,.05,6,36),pr=(.07,.03,.02,8,40),d=(-.44,-.12,.08),dd=(-.95,-.2,.3),dn=(.1,-.1,1),pd=(-.45,.6,-.7),e=(.44,-.12,.08),ed=(.95,-.2,.3),en=(-.1,-.1,1),pe_=(.45,.6,-.7),hx=-10,hz=14)),(.33,dict(q=(0,0,.035),g=-330,tz=-4,tx=-9,pl=(.08,-.09,.04,8,36),d=(-.56,-.03,.20),dd=(-.92,-.05,.45),e=(.56,-.03,.20),ed=(.92,-.05,.45),hx=-16,hz=0)),(.42,dict(q=(0,0,-.01),g=-360,tz=0,tx=-7,pl=(.14,-.13,0,16,16),pr=(.10,.03,0,18,12),d=(-.55,-.07,.14),e=(.55,-.07,.14))),(.56,dict(P0,g=-360))])
# Chuva de Meteoros: arqueia com as maos no ceu e puxa o ceu para baixo
h3=golpe([(0,{}),(.10,dict(q=(-.01,.01,-.07),qz=-6,qy=0,tz=-4,tx=10,ty=0,d=(-.30,-.34,-.20),dd=(-.4,-.85,.2),e=(.30,-.34,-.20),ed=(.4,-.85,.2),hx=4,hz=0,hy=0)),(.19,dict(q=(0,.03,.015),tx=-17,tz=2,pl=(.14,-.22,.02,14,22),pr=(.12,.03,0,20,20),d=(-.27,-.10,.50),dd=(-.25,.1,1),dn=(.15,-.4,.9),pd=(-.95,.2,-.1),e=(.27,-.10,.50),ed=(.25,.1,1),en=(-.15,-.4,.9),pe_=(.95,.2,-.1),hx=-26)),(.25,dict(q=(0,.035,.02),tx=-19,d=(-.28,-.06,.52),e=(.28,-.06,.52))),
 (.33,dict(q=(0,-.10,-.14),qz=0,tx=24,tz=0,pl=(.15,-.34,0,10,0),pr=(.14,.10,0,22,40),d=(-.24,-.52,-.10),dd=(-.1,-.8,-.55),dn=(.1,-.55,-.8),pd=(-.8,.4,-.2),e=(.24,-.52,-.10),ed=(.1,-.8,-.55),en=(-.1,-.55,-.8),pe_=(.8,.4,-.2),hx=-20)),(.38,dict(q=(0,-.105,-.155),tx=27,d=(-.25,-.50,-.17),e=(.25,-.50,-.17))),(.48,dict(q=(0,-.08,-.11),tx=16,d=(-.34,-.44,-.12),dd=(-.4,-.85,.1),dn=(.1,-.2,.9),e=(.34,-.44,-.12),ed=(.4,-.85,.1),en=(-.1,-.2,.9))),(.66,dict(P0))])
# Anel de Chamas: gira baixo com a perna esticada varrendo o chao e as maos batem
h4=golpe([(0,{}),(.10,dict(q=(0,.0,.03),qz=14,qy=0,tz=16,tx=-10,ty=0,g=20,pl=(.10,-.10,.05,10,34),pr=(.10,.02,.04,10,36),d=(-.30,-.14,.44),dd=(-.3,0,1),dn=(.2,-.5,.8),pd=(-.9,.2,-.2),e=(.30,-.14,.44),ed=(.3,0,1),en=(-.2,-.5,.8),pe_=(.9,.2,-.2),hx=-18,hz=-8,hy=0)),
 (.22,dict(q=(0,-.02,-.30),qz=0,tz=-6,tx=20,g=-170,pl=(.40,-.20,0,46,0),pr=(.10,.04,0,26,26),d=(-.46,-.20,.0),dd=(-.9,-.3,.1),dn=(.1,-.3,-.9),e=(.46,-.20,.0),ed=(.9,-.3,.1),en=(-.1,-.3,-.9),hx=-8,hz=0)),(.33,dict(q=(-.03,-.03,-.43),g=-360,tz=0,tx=30,ty=-4,pl=(.50,-.26,0,50,0),pr=(.11,.02,0,28,40),d=(-.36,-.46,-.26),dd=(-.55,-.7,-.3),dn=(0,-.1,-1),pd=(-.8,.5,.3),e=(.40,-.42,-.27),ed=(.6,-.65,-.3),en=(0,-.1,-1),pe_=(.8,.5,.3),hx=-22)),(.41,dict(q=(-.03,-.03,-.42),d=(-.42,-.42,-.24),e=(.46,-.38,-.25))),(.58,dict(P0,g=-360))])
def sopro(t):
    """Sopro de Dragao: base larga, as duas palmas juntas a frente, o corpo treme com o recuo e balanca o jato"""
    w=t/1.55*TAU; s=S_(w); v=S_(w*9); q=dict(P0); q.update(q=(.018*s,-.075+.010*v,-.135+.006*S_(w*3)),qz=5*s,qx=0,qy=2*s,tz=7*s,tx=11+1.2*v,ty=-2*s,pl=(.19,-.33,0,16,0),pr=(.17,.17,0,26,30),hx=-13,hz=-6*s,hy=0,d=(-.065,-.585+.010*v,.005+.010*s),dd=(-.55,-.35,.70),dn=(.10,-1,.05),pd=(-.75,.4,-.45),e=(.070,-.585+.010*v,.035-.010*s),ed=(.55,-.35,.70),en=(-.10,-1,.05),pe_=(.75,.4,-.45)); chave(q)
# Forma de Fenix: abaixa, salta de braco aberto como asa, paira arqueada e pousa na ponta do pe
h6=golpe([(0,{}),(.14,dict(q=(0,-.01,-.24),qz=0,qy=0,tz=0,tx=28,ty=0,pl=(.13,-.16,0,16,14),pr=(.13,.06,0,18,32),d=(.08,-.38,-.10),dd=(.7,-.5,.3),dn=(.1,.2,1),pd=(-.8,-.1,-.5),e=(-.08,-.42,-.04),ed=(-.7,-.5,.3),en=(-.1,.2,1),pe_=(.8,-.1,-.5),hx=12,hz=0,hy=0)),(.23,dict(q=(0,0,.0),tx=2,pl=(.10,-.12,.02,10,34),pr=(.10,.05,.02,12,42),d=(-.40,-.22,-.04),dd=(-.85,-.4,-.2),dn=(.3,-.3,.9),pd=(-.5,.5,-.7),e=(.40,-.22,-.04),ed=(.85,-.4,-.2),en=(-.3,-.3,.9),pe_=(.5,.5,-.7),hx=-10)),
 (.32,dict(q=(0,.03,.17),tx=-20,pl=(.07,-.08,.15,6,46),pr=(.07,.11,.24,10,66),d=(-.53,.02,.34),dd=(-.88,.10,.5),dn=(.35,-.25,.9),e=(.53,.02,.34),ed=(.88,.10,.5),en=(-.35,-.25,.9),hx=-22)),(.50,dict(q=(0,.03,.215),tx=-22,pl=(.07,-.08,.20,6,48),pr=(.07,.12,.29,10,70),d=(-.55,.05,.30),e=(.55,.05,.30))),(.74,dict(q=(0,.02,.11),tx=-15,pl=(.08,-.09,.09,8,44),pr=(.08,.08,.14,12,56),d=(-.55,.0,.14),dd=(-.95,0,.2),e=(.55,.0,.14),ed=(.95,0,.2),hx=-16)),(1.,P0)])
def rola(t):
    """esquiva: desliza num giro baixo, de bracos abertos"""
    u=t/.44; k=S_(math.pi*min(1,u*1.04)); m=lambda p,q:tuple(A(*p)*(1-k)+A(*q)*k); q=dict(P0); q.update(q=m(P0['q'],(0,-.05,-.27)),tx=-5+27*k,qz=-10*(1-k),qy=-7*(1-k),ty=6*(1-k),tz=7*(1-k),pl=m(P0['pl'],(.17,-.22,0,20,14)),pr=m(P0['pr'],(.12,.12,0,16,44)),d=m(P0['d'],(-.46,.02,.02)),dd=m(P0['dd'],(-.9,.3,.2)),e=m(P0['e'],(.46,.02,.02)),ed=m(P0['ed'],(.9,.3,.2)),hx=-8-8*k,g=-360*(.5*u+.5*float(sm(u)))); chave(q)
def sela(t):
    w=t/2.4*TAU; b=S_(w); a.mo('Idle_Loop',t/2.4*60); pernas_sela(r); r.tronco(1,2*b); r.gira('head',gr('x',-15)@gr('z',4*C_(w))); maos((-.47,-.22,.0+.012*b),(-.80,-.55,.12),(.1,-.06,1),(.40,-.34,-.13-.010*b),(.60,-.78,.08),(-.1,-.06,1),(-.45,.6,-.75),(.5,.6,-.7))
def senta(t): w=t/2.4*TAU; b=S_(w); a.mo('Sitting_Idle_Loop',t/2.4*40); r.tronco(-3); maos((-.42,-.25,-.04+.012*b),(-.75,-.62,.1),(.1,-.06,1),(.42,-.25,-.06-.012*b),(.75,-.62,.1),(-.1,-.06,1))
def cai(t): a.mo('Death01',min(57,t*38),.35); limpa(); r.arma('arma','r'); r.arma('arma_l','l')
CL=dict(parado=(parado,2.4,1),correr=(correr,.62,1),g1=(g1,.64,0),g2=(g2,.64,0),g3=(g3,.64,0),m1=(m1,.64,0),h2=(h2,.56,0),h3=(h3,.66,0),h4=(h4,.58,0),h5=(sopro,1.55,1),h6=(h6,1.,0),rola=(rola,.44,0),cai=(cai,1.5,0),sela=(sela,2.4,1),senta=(senta,2.4,1))
if __name__=='__main__':
    for n,v in CL.items(): a.clipe(n,*v)
    print('quadros, bytes',a.grava(heroi.M_+'ignara.p3'))
