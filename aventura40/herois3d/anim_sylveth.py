"""Sylveth: calma e ereta, astronoma. Cajado plantado na direita, palma esquerda para cima (a neve pousa nela). Nada brusco: o corpo gira antes, a mao chega depois, e para numa linha limpa.
 ANH: g e m1 .64/.30; m1 Nova Gelida (bate o cajado no chao), h2 Bloco de Gelo 2.1 (fechada, abracada ao cajado), h3 Nevasca .68/.31, h4 Lanca Glacial .58/.30, h5 Deslizar .40 (patina), h6 Elemental 1.0/.32
 m/e = mao direita/esquerda no espaco do peito; z = direcao do cajado no MUNDO; k=1 apoia a ponta no chao. osso arma_l = o que paira na palma esquerda."""
import sys; from acao import *; import sylveth,heroi
from sylveth import peso_pano,raio_saia,ZS,ZP
r=Rig(sylveth.RACA); S_,C_=math.sin,math.cos; J=r.J; PAU=-ZP; hd=J['head'][2]; k_=r.B['cab']
MO=moles(J,saia=.90,capa=1.25,cab=.42,tra=.34); [MO[k].update(k=110,am=14,cai=.30,lim=22) for k in('saiaF','saiaT','saiaE','saiaD')]; MO['capa1'].update(cai=.80,lim=46,k=85); MO['capa2'].update(cai=.72,lim=22); MO['capa3'].update(cai=.65,lim=20)
for n,q in (('sol1',dict(k=78,am=9.5,cai=.40,lim=30)),('sol2',dict(k=50,am=7,cai=.36,lim=32)),('tra_l',dict(cai=.30,lim=22,k=85)),('tra_r',dict(cai=.30,lim=22,k=85))): MO[n].update(q)
MO['cab1']=dict(pai='head',p=(0,.10*k_,hd+.245*k_),d=un((0,.85,.35)),L=.13,k=150,am=11,cai=.08,lim=24)
MO['cab2']=dict(pai='cab1',p=(0,.19*k_,hd+.20*k_),d=A(0,0,-1),L=.28,k=66,am=7.5,cai=.30,lim=32)
MO['cab3']=dict(pai='cab2',p=(0,.20*k_,hd-.08*k_),d=A(0,0,-1),L=.34,k=44,am=6,cai=.25,lim=34)
# ---------------------------------------- saia que nao deixa a perna furar (de anim_ignara.py), com as medidas dela
AN_=np.radians(np.arange(0,360,20)); ZV=np.linspace(1.03,.10,10); _r=lambda z:.168+.02*min(1,(ZS-z)/.2)+float(raio_saia(z,.215))
PV=np.array([[(_r(z)*S_(a),.008-_r(z)*C_(a)*.94,z) for z in ZV] for a in AN_]); PW=peso_pano(PV.reshape(-1,3)); OS_=list(PW); PWm=np.stack([PW[k] for k in OS_],1)
PE_=[]
for l in 'lr':
    a,b,c,d=[J[k+l] for k in('thigh_','calf_','foot_','ball_')]
    PE_+=[('thigh_'+l,a+(b-a)*.30,.100),('thigh_'+l,a+(b-a)*.55,.092),('thigh_'+l,a+(b-a)*.80,.076),('calf_'+l,b+A(0,-.01,0),.072),('calf_'+l,b+(c-b)*.30+A(0,.02,0),.074),('calf_'+l,b+(c-b)*.62+A(0,.01,0),.062),('calf_'+l,c,.060),('foot_'+l,c+A(0,.045,-.06),.040),('foot_'+l,d+A(0,.02,.03),.050),('ball_'+l,d+A(0,-.09,.02),.038)]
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
                e=(iv@m[f'capa{k}']@np.r_[A(*q['p'])+un(q['d'])*q['L'],1])[:3]; w=np.exp(-((X[:,2]-e[2])/.10)**2); ne=(X[:,1]*(w>.3)).max()+.085 if (w>.3).any() else -9; f=ne-e[1]
                if f<=0: break
                R=m['pelvis'][:3,:3]; G=eixo(R@A(1,0,0),min(.5,f/max(.12,abs(a[2]-e[2])))); p=(m['pelvis']@np.r_[a,1])[:3]
                for j in range(k,4): m[f'capa{j}']=gira_m(m[f'capa{j}'],p,G)
# ---------------------------------------- o que paira na palma esquerda
def paira(L,laco,fps,some=0):
    """segue a palma com atraso e fica em pe; some = instante em que ela cai e a luz se recolhe no peito"""
    n=len(L); ix=(lambda i:i%n) if laco else (lambda i:min(max(i,0),n-1)); P=np.array([(m['hand_l']@np.r_[r.punho('l'),1])[:3] for m in L]); N=np.array([m['hand_l'][:3,:3]@A(0,0,-1) for m in L])
    for i,m in enumerate(L):
        w=TAU*(i/n if laco else i/fps/1.2); z=un(N[i]*.9+A(0,0,1)*.75); x=A(1,0,0); x=un(x-z*(x@z)); R=np.stack([x,np.cross(z,x),z],1)@gr('z',18*S_(w)); M=np.eye(4)
        if some and i/fps>some: R=m['spine_03'][:3,:3]; M[:3,:3]=R; M[:3,3]=(m['spine_03']@np.r_[A(.0,.02,J['spine_03'][2]-.17),1])[:3]
        else: M[:3,:3]=R; M[:3,3]=P[i]*.7+P[ix(i-1)]*.3+N[i]*.02+A(0,0,.008*S_(w))
        m['arma_l']=M
def cabelo_fora(L):
    """cabelo solto nunca fica por baixo da capa levantada pela corrida"""
    an=lambda R,m:(lambda d:math.atan2(d[1],-d[2]))(R.T@(m[:3,:3]@A(0,0,-1)))
    for m in L:
        R=m['spine_03'][:3,:3]; f=min(an(R,m['capa1']),rad(70))-an(R,m['sol1'])-rad(2)
        if f>0: p=(m['sol1']@np.r_[A(*MO['sol1']['p']),1])[:3]; G=eixo(R@A(1,0,0),f); m['sol1']=gira_m(m['sol1'],p,G); m['sol2']=gira_m(m['sol2'],p,G)
        f=an(R,m['capa2'])-an(R,m['sol2'])-rad(2); 
        if f>0: p=(m['sol1']@np.r_[A(*MO['sol2']['p']),1])[:3]; m['sol2']=gira_m(m['sol2'],p,eixo(R@A(1,0,0),f))
class Ac(Acao):
    def clipe(s,nome,f,dur,laco=0,vento=0.):
        L=super().clipe(nome,f,dur,laco,vento); t=abre_saia(L,laco,dict(sela=1.,senta=1.,cai=.55,correr=.85).get(nome,1.)); capa_fora(L); cabelo_fora(L); paira(L,laco,s.C[nome][1],.45 if nome=='cai' else 0); print(nome,len(L),'saia ate',np.degrees(t.max(0)).round().astype(int)); return L
a=Ac(r,MO,heroi.OSSOS)
def limpa():
    for b in ORD: M,t=r.T[b]; U,_,V=np.linalg.svd(M); R=U@V; h=J[b]; r.T[b]=(R,M@h+t-R@h)
def cajado(c,z,desl=0.,k=0.,po=None,mundo=0):
    """mao direita em c, haste na direcao z (mundo). desl = quanto a haste escorrega para cima na mao; k=1 apoia a ponta no chao"""
    z=un(z); r.mao('r',A(*c) if mundo else r.peito(c),z,po=r.dpeito((-.75,.45,-.75) if po is None else po)); limpa(); r.arma('arma','r'); M,p=r.ex['arma']; y=un(np.cross(z,un(A(1,0,0)-z*z[0]))); x=np.cross(y,z); d=(.006-p[2])/max(z[2],.3)+PAU; desl=max(desl,d) if z[2]>.3 else desl; r.ex['arma']=(np.stack([x,y,z],1),p+z*(desl*(1-k)+d*k))
def esquerda(c,dd,n,po=None): r.mao('l',r.peito(c),palma=(un(dd),un(n)),po=r.dpeito((.75,.45,-.75) if po is None else po)); limpa()
# pose dela: coluna reta, peso na perna esquerda, pe direito um pouco a frente (arte), queixo alto, palma oferecida
P0=dict(q=(.016,.0,.030),gq=8,gp=6,ri=-2,inc=-3,lado=2,pe=(.0,.035,0),pd=(-.045,-.095,0),ce=0,cd=0,ve=22,vd=-20,hx=-11,hz=-8,ht=-3,m=(-.500,-.300,-.175),z=(.02,-.02,1),d=0,k=1,e=(.370,-.330,-.165),ed=(.62,-.78,.12),en=(-.10,-.10,1),po=(.70,.45,-.80))
def chave(q,t=0.,onda=0.,resp=1.):
    b=S_(onda*TAU)*resp; c=C_(onda*TAU)*resp; a.mo('Idle_Loop',0); F={}
    for l,n,cc,v,s in(('l','pe','ce','ve',1),('r','pd','cd','vd',-1)):
        R=gr('z',q[v])@gr('x',q[cc]); e=gr('z',q[v])@(gr('x',q[cc])@A(0,.15,.08)-A(0,.15,.08)); F[l]=(A(*q[n])+A(s*.115,0,.104)+e,R)
    pv=r.p('pelvis'); alvo=A(q['q'][0],q['q'][1]+.02,pv[2]+q['q'][2]-.005*b); r.move(alvo-pv); r.gira('pelvis',gr('z',q['gq'])@gr('y',q['ri']))
    for l in 'lr': r.perna(l,F[l][0],F[l][1]); cc=q['c'+('e' if l=='l' else 'd')]; cc>0 and q['p'+('e' if l=='l' else 'd')][2]<.05 and r.gira('ball_'+l,gr('z',q['v'+('e' if l=='l' else 'd')])@gr('x',-cc)@gr('z',-q['v'+('e' if l=='l' else 'd')]))
    r.tronco(q['inc']-1.1*b,q['lado']+.5*c,q['gp']-q['gq'],.5); r.gira('head',gr('x',q['hx']+.6*b)@gr('z',q['hz']+2*S_(onda*TAU+.8)*resp)@gr('y',q['ht'])); limpa()
    cajado(A(*q['m'])+A(0,0,.004*b),q['z'],q['d'],q['k']); esquerda(A(*q['e'])+A(.008*c,0,.024*b),q['ed'],q['en'],q['po'])
def golpe(tab):
    T=[(t,{**(P0 if i==0 else {}),**d}) for i,(t,d) in enumerate(tab)]; return lambda t:chave(chaves(T,t))
V=lambda *k:{n:P0[n] for n in k}; VE=V('e','ed','en','po')
FRENTE=dict(ed=(.03,-.42,.90),en=(0,-1,-.12))   # palma para a frente
def parado(t): chave(P0,t,t/2.4)
def correr(t):
    """corrida leve, tronco ereto: cajado deitado ao lado, so a direita segura pelo meio; a esquerda balanca solta"""
    u=t/.62; q=S_(u*TAU); a.mo('Jog_Fwd_Loop',u*23); pv=r.p('pelvis'); P=r.pes()
    for l in 'lr': p,R=P[l]; y=p[1]-pv[1]; d=p[2]-.104; r.perna(l,A(p[0]*.95,pv[1]+y*(.66 if y<0 else .56),.104+d*(.52 if d>0 else 1)),R)
    r.tronco(-9,0,3*q,.7); r.move((0,0,.012)); limpa(); v=r.p('pelvis'); cajado((-.40,v[1]-.050-.075*q,v[2]+.075+.018*q),(.15,-.93,.35+.03*q),.12,0,(-.75,.75,-.3),1); esquerda((.345,-.170+.105*q,-.290+.030*q),(.30,-.90,-.25),(-.75,-.15,-.55),(.75,.75,-.5)); r.gira('head',gr('x',-4))
# ---------------------------------------- Seta de Gelo: 1 o cajado desce e aponta; 2 a palma esquerda lanca; 3 volta inteira do cajado e estocada
AP=dict(m=(-.53,-.36,.0),z=(.12,-.93,.35),k=0,d=.28)
g1=golpe([(0,{}),(.11,dict(q=(.0,.045,-.03),gq=-18,gp=-32,ri=0,inc=-5,lado=0,pe=(.0,-.06,.03),pd=(-.03,.06,0),vd=-34,k=0,d=.10,m=(-.52,-.20,.10),z=(.06,.20,.97),e=(.22,-.44,-.05),**FRENTE,hz=22,ht=0)),(.18,dict(q=(.0,.055,-.03),gq=-21,gp=-37,m=(-.52,-.17,.15),z=(.06,.30,.95),pe=(.0,-.15,.04))),
 (.24,dict(q=(.0,-.03,-.05),gq=-3,gp=-4,inc=3,pe=(.0,-.22,0),cd=14,m=(-.49,-.27,.14),z=(.10,-.45,.89),e=(.33,-.32,-.12),hz=4)),(.30,dict(q=(.0,-.095,-.07),gq=10,gp=10,inc=8,cd=32,**AP,e=(.44,-.06,-.12),ed=(.88,.0,.25),en=(.0,-.15,1),hz=-16,hx=-13)),(.37,dict(gq=12,gp=12,m=(-.53,-.37,-.02),z=(.12,-.96,.26))),(.47,dict(gq=11,gp=11,m=(-.53,-.35,-.01),z=(.12,-.94,.32))),(.64,dict(q=(.01,-.03,-.03),gq=5,gp=6,ri=-1,inc=0,lado=1,cd=8,pe=(.0,-.12,0),vd=-26,d=.10,m=(-.50,-.29,-.12),z=(.08,-.24,.97),**VE,hz=-6,hx=-11,ht=-2))])
g2=golpe([(0,{}),(.11,dict(q=(.01,.05,-.04),gq=18,gp=25,ri=0,inc=0,lado=0,pd=(-.03,-.10,.03),pe=(.0,.08,0),ve=36,vd=-10,k=1,m=(-.57,-.16,-.10),z=(.04,-.02,1),e=(.44,-.02,.10),ed=(.25,.10,.96),en=(.2,-.7,.7),po=(.9,.3,-.3),hz=-30,ht=0)),(.18,dict(q=(.01,.065,-.04),gq=21,gp=29,e=(.43,.04,.15),pd=(-.03,-.20,.04))),
 (.24,dict(q=(.0,-.03,-.055),gq=4,gp=6,inc=4,pd=(-.02,-.26,0),ce=14,m=(-.50,-.24,-.12),e=(.30,-.34,.16),ed=(.05,-.20,.98),en=(0,-1,.1),hz=-4)),(.30,dict(q=(.0,-.10,-.07),gq=-16,gp=-26,inc=9,ce=34,k=.8,m=(-.50,-.18,-.10),z=(.03,.04,1),e=(.10,-.57,.05),**FRENTE,hz=17,hx=-14)),(.37,dict(gq=-19,gp=-31,e=(.08,-.58,.0),ed=(.03,-.80,.60),en=(0,-.7,-.7))),(.47,dict(gq=-17,gp=-28,e=(.11,-.55,-.05),ed=(.1,-.97,.15),en=(0,-.2,-.1))),(.64,dict(q=(.01,-.03,-.03),gq=2,gp=2,ri=-1,inc=-1,lado=1,ce=8,pd=(-.04,-.16,0),ve=26,vd=-16,k=1,m=(-.50,-.28,-.19),z=(.02,-.02,1),**VE,hz=-4,hx=-11,ht=-2))])
g3=golpe([(0,{}),(.08,dict(q=(.0,.02,-.05),gq=-8,gp=-14,ri=0,inc=6,lado=0,k=0,d=.05,m=(-.40,-.28,.06),z=(-.35,-.55,.76),e=(.20,-.36,-.16),ed=(-.3,-.8,.2),hz=8,ht=0)),(.15,dict(q=(.0,.045,.0),gq=-16,gp=-26,inc=-7,pe=(.0,-.06,.05),ce=6,cd=8,d=.0,m=(-.36,-.12,.42),z=(-.72,.10,.69),e=(.30,-.34,.06),**FRENTE,hz=16)),(.20,dict(q=(.0,.055,.01),inc=-10,pe=(.0,-.17,.07),m=(-.32,-.08,.47),z=(-.12,.80,.58))),
 (.25,dict(q=(.0,-.04,-.04),gq=-4,gp=-4,inc=2,pe=(.0,-.29,.02),ce=0,cd=18,m=(-.40,-.28,.34),z=(.12,-.20,.97),e=(.34,-.26,-.02),hz=2)),(.30,dict(q=(.0,-.13,-.10),gq=10,gp=9,inc=13,pe=(.0,-.34,0),cd=38,d=.30,m=(-.50,-.39,.04),z=(.12,-.95,.30),e=(.46,.02,.0),ed=(.92,.15,.25),en=(0,-.1,1),hz=-14,hx=-16)),(.37,dict(inc=14,m=(-.50,-.40,.0),z=(.12,-.98,.18))),(.47,dict(inc=13,m=(-.50,-.38,.01),z=(.12,-.96,.25))),(.64,dict(q=(.0,-.05,-.04),gq=5,gp=6,ri=-1,inc=3,lado=1,pe=(.0,-.20,0),cd=12,vd=-26,d=.10,m=(-.50,-.29,-.12),z=(.08,-.24,.97),**VE,hz=-6,hx=-11,ht=-2))])
# Nova Gelida: ergue o cajado a prumo, finca no chao e a mao esquerda espalha o frio em volta
m1=golpe([(0,{}),(.13,dict(q=(.0,.02,.015),gq=-4,gp=-8,ri=0,inc=-8,lado=0,ce=18,cd=18,k=0,d=-.02,m=(-.46,-.28,.24),z=(.03,.0,1),e=(.10,-.36,.16),ed=(-.60,-.20,.75),en=(-.1,-.3,.9),hx=-16,hz=4,ht=0)),(.21,dict(q=(.0,.03,.025),inc=-11,m=(-.46,-.27,.28),e=(.06,-.35,.20))),
 (.27,dict(q=(.0,-.02,-.10),inc=8,ce=4,cd=10,m=(-.50,-.34,.10),z=(.03,.0,1),e=(.24,-.44,.0),ed=(.2,-.9,.1),en=(0,-.3,-1))),(.30,dict(q=(.0,-.04,-.20),gq=2,gp=3,inc=16,pe=(.05,.10,0),pd=(-.07,-.18,0),ce=26,cd=0,k=1,m=(-.52,-.38,.04),z=(.03,.0,1),e=(.47,-.30,-.20),ed=(.85,-.45,-.15),en=(.1,-.1,-1),hx=-6,hz=-6)),(.36,dict(q=(.0,-.04,-.225),inc=18,e=(.52,-.20,-.22),ed=(.95,-.25,-.1))),(.47,dict(q=(.0,-.03,-.18),inc=13,e=(.52,-.14,-.16),hx=-10)),(.64,dict(P0))])
# Bloco de Gelo: fecha os bracos no cajado, baixa a cabeca e dorme em pe; no fim abre de uma vez
BL=dict(q=(.0,-.005,-.035),gq=0,gp=0,ri=0,inc=9,lado=0,pe=(-.040,.010,0),pd=(.040,-.010,0),ce=0,cd=0,ve=8,vd=-8,k=1,m=(-.085,-.345,.060),z=(.02,.16,1),d=0,e=(.055,-.385,-.065),ed=(-.88,-.25,.35),en=(.25,.95,.05),po=(.80,.15,-.65),hx=14,hz=0,ht=0)
def h2(t):
    T=[(0,P0),(.10,dict(BL,hx=6,q=(0,0,-.015))),(.22,BL),(1.80,BL),(1.90,dict(BL,q=(0,0,-.10),inc=16,hx=16,pe=(-.01,.03,0),pd=(.0,-.04,0))),(1.99,dict(P0,q=(.0,.0,.015),inc=-11,ce=14,cd=14,gq=0,gp=0,k=.9,m=(-.53,-.28,.02),z=(.04,-.02,1),e=(.47,-.14,.18),ed=(.75,-.15,.60),en=(-.3,-.3,.9),hx=-18,hz=0)),(2.10,dict(P0,inc=-5,e=(.42,-.25,-.06)))]; q=chaves(T,t); chave(q,t,t/1.05,.5*float(sm((t-.2)/.2)*sm((1.85-t)/.2)))
# Nevasca: desenha um circulo no ceu com o cajado, a palma colhe a neve, e o cajado manda a tempestade para a frente
h3=golpe([(0,{}),(.09,dict(q=(.0,.02,-.06),gq=-10,gp=-18,ri=0,inc=5,lado=0,k=0,d=-.02,m=(-.52,-.32,.04),z=(.05,-.25,.97),e=(.28,-.40,-.10),ed=(.2,-.9,.3),en=(0,0,1),hx=-4,hz=8,ht=0)),(.18,dict(q=(.0,.045,.02),gq=-16,gp=-28,inc=-12,ce=14,cd=16,pe=(.0,-.05,.0),m=(-.46,-.16,.40),z=(.06,.25,.96),e=(.38,-.20,.40),ed=(.35,-.15,.92),en=(-.3,-.5,.8),po=(.95,.2,-.1),hx=-22,hz=14)),(.24,dict(q=(.0,.05,.025),gq=-10,gp=-16,inc=-13,pe=(.0,-.16,.05),m=(-.46,-.16,.42),z=(.10,.12,.99),e=(.40,-.16,.42))),
 (.31,dict(q=(.0,-.11,-.11),gq=9,gp=8,inc=14,pe=(.0,-.33,0),ce=0,cd=36,d=.22,m=(-.50,-.38,.10),z=(.12,-.86,.52),e=(.26,-.50,-.02),ed=(.15,-.90,-.35),en=(0,-.35,-.9),po=(.75,.4,-.4),hx=-16,hz=-12)),(.38,dict(q=(.0,-.115,-.125),inc=17,m=(-.50,-.39,.04),z=(.12,-.93,.36),e=(.27,-.48,-.10))),(.50,dict(q=(.0,-.09,-.09),inc=12,m=(-.51,-.35,.03),z=(.12,-.88,.46),e=(.30,-.43,-.10),ed=(.3,-.9,.1),en=(0,-.2,.6))),(.68,dict(P0))])
# Lanca Glacial: recolhe o cajado junto ao ombro, a esquerda mira, e estoca comprido com o passo inteiro
h4=golpe([(0,{}),(.10,dict(q=(.0,.05,-.07),gq=-30,gp=-52,ri=0,inc=2,lado=0,pe=(.0,-.12,.02),pd=(-.04,.10,0),vd=-50,ve=6,k=0,d=.02,m=(-.45,-.05,.0),z=(.0,-.95,.30),e=(.10,-.52,.06),**FRENTE,po=(.8,.3,-.4),hz=40,ht=0)),(.19,dict(q=(.0,.085,-.085),gq=-36,gp=-62,m=(-.46,.04,.02),z=(.0,-.98,.18),pe=(.0,-.22,.04),e=(.12,-.54,.08),hz=46)),
 (.25,dict(q=(.0,-.05,-.10),gq=-8,gp=-12,inc=8,pe=(.0,-.38,0),cd=20,m=(-.40,-.30,.03),z=(.0,-.99,.15),e=(.30,-.34,.0),hz=10)),(.30,dict(q=(.0,-.19,-.155),gq=14,gp=24,inc=15,pe=(.0,-.44,0),cd=44,vd=-36,d=.34,m=(-.46,-.46,.06),z=(.06,-.99,.14),e=(.44,.10,-.04),ed=(.80,.50,.20),en=(.1,-.2,1),hz=-24,hx=-16)),(.37,dict(q=(.0,-.20,-.16),gq=16,gp=27,inc=16,m=(-.46,-.47,.04),d=.36)),(.45,dict(q=(.0,-.18,-.14),m=(-.46,-.43,.05),d=.32)),(.58,dict(P0))])
def patina(t):
    """Deslizar: um pe no gelo, a outra perna esticada para tras, bracos abertos como patinadora"""
    q=chaves([(0,dict(z=-.10,y=-.02,inc=18,pe=(.0,-.16,.0),ce=0,pd=(-.02,.20,.02),cd=40,e=(.46,-.16,-.02),m=(-.44,-.10,-.10),zz=-.10)),(.10,dict(z=-.15,y=-.05,inc=24,pe=(.0,-.10,.0),ce=0,pd=(-.03,.50,.12),cd=66,e=(.54,-.06,.10),m=(-.52,-.02,.02),zz=.06)),(.28,dict(z=-.16,y=-.06,inc=26,pe=(.0,-.06,.0),ce=0,pd=(-.03,.56,.17),cd=74,e=(.55,-.03,.13),m=(-.52,.0,.04),zz=.10)),(.40,dict(z=-.10,y=-.03,inc=18,pe=(.0,-.16,.0),ce=0,pd=(-.03,.34,.06),cd=48,e=(.48,-.16,.02),m=(-.45,-.10,-.06),zz=-.05))],t)
    a.mo('Idle_Loop',0); pv=r.p('pelvis'); r.move(A(.03,.02+q['y'],pv[2]+q['z'])-pv); r.gira('pelvis',gr('x',q['inc']*.6)@gr('y',-4))
    for l,n,c,s in(('l','pe','ce',1),('r','pd','cd',-1)): r.perna(l,A(*q[n])+A(s*.07,0,.104),gr('z',s*6)@gr('x',q[c]),A(s*.20,-1,.3 if l=='l' else -.35))
    r.tronco(q['inc']*.55,0,4,1.1); limpa(); cajado(q['m'],(-.55,.80,.22+q['zz']),.05,0,(-.6,.75,-.3)); esquerda(q['e'],(.95,-.05,.18),(-.05,-.25,-.95)); r.gira('head',gr('x',-15))
# Elemental: abaixa e toca o gelo, puxa o gigante do chao com o braco inteiro e segura a mao no alto
h6=golpe([(0,{}),(.15,dict(q=(.0,-.01,-.28),gq=2,gp=4,ri=0,inc=24,lado=0,pe=(.03,.13,0),pd=(-.04,-.16,0),ce=34,k=1,m=(-.54,-.36,.14),z=(.03,-.03,1),e=(.24,-.46,-.42),ed=(.15,-.90,-.40),en=(0,-.3,-1),hx=4,hz=-10,ht=0)),(.21,dict(q=(.0,-.01,-.29),e=(.22,-.47,-.44),ed=(.10,-.85,.2),en=(0,-.2,1))),
 (.32,dict(q=(.0,.0,.03),gq=-4,gp=-8,inc=-10,pe=(.0,.05,0),pd=(-.04,-.11,0),ce=20,cd=10,m=(-.52,-.30,.02),z=(.03,-.02,1),e=(.32,-.34,.46),ed=(.20,-.25,.95),en=(-.10,-.60,.75),po=(.95,.2,-.2),hx=-22,hz=8)),(.42,dict(q=(.0,.005,.04),inc=-14,ce=24,e=(.34,-.27,.52),en=(-.1,-.45,.9))),(.62,dict(q=(.0,.005,.03),inc=-13,ce=20,e=(.35,-.28,.50))),(.80,dict(q=(.0,.0,-.01),inc=-6,ce=6,cd=2,e=(.40,-.34,.16),ed=(.45,-.75,.45),en=(-.1,-.3,.9),po=(.75,.4,-.7),hx=-15,hz=0)),(1.0,dict(P0))])
def rola(t):
    """esquiva: com vestido comprido ela nao da cambalhota; desliza num giro baixo, cajado junto ao corpo, braco livre aberto"""
    u=t/.44; k=S_(math.pi*min(1,u*1.03)); B=dict(P0,q=(0,-.04,-.25),gq=0,gp=0,ri=0,inc=20,lado=0,pe=(.03,-.16,0),pd=(-.03,.16,0),ce=10,cd=38,k=0,d=.0,m=(-.33,-.40,-.05),z=(.20,-.55,.81),e=(.50,-.02,-.02),ed=(.92,.25,.25),hx=-18,hz=0,ht=0); chave(chaves([(0,P0),(1,B)],k)); R=gr('z',-360*(.5*u+.5*float(sm(u)))); r.T={b:(R@M,R@v) for b,(M,v) in r.T.items()}; r.ex={b:(R@M,R@v) for b,(M,v) in r.ex.items()}
def cai(t):
    """a mao abre e o cajado tomba do lado dela"""
    a.mo('Death01',min(57,t*38),.35); limpa(); k=float(sm((t-.14)/.60)); z=un(A(-.07,-.03,1)*(1-k)+un((-.30,-1,.02))*k); ini=A(-.58,-.28,PAU); fim=A(-1.02,-.10,.035); q=ini*(1-k)+fim*k; w=float(1-sm((t-.10)/.22))
    if w>0: h=r.p('hand_r',r.punho('r')); r.mao('r',h*(1-w)+ini*w,z if w>.4 else None); limpa()
    x=un(A(1,0,0)-z*z[0]); y=np.cross(z,x); q=q+A(0,0,max(0,.045-min((q-z*PAU)[2],(q+z*.95)[2]))); r.ex['arma']=(np.stack([x,y,z],1),q)
def sela(t):
    b=S_(t/2.4*TAU); a.mo('Idle_Loop',t/2.4*60); pernas_sela(r); r.tronco(1); limpa(); cajado((-.50,-.26,-.02+.004*b),(.03,-.12,.99),.86,0); r.mao('l',r.peito((.12,-.38,-.26)),r.dpeito((.2,-.3,.9))); limpa(); r.gira('head',gr('x',-12))
def senta(t): b=S_(t/2.4*TAU); a.mo('Sitting_Idle_Loop',t/2.4*40); limpa(); cajado((-.50,-.24,-.02),(.03,-.10,1),.86,0); esquerda((.25,-.36,-.26+.010*b),(.15,-.95,.10),(0,0,1))
CL=dict(parado=(parado,2.4,1),correr=(correr,.62,1),g1=(g1,.64,0),g2=(g2,.64,0),g3=(g3,.64,0),m1=(m1,.64,0),h2=(h2,2.1,0),h3=(h3,.68,0),h4=(h4,.58,0),h5=(patina,.40,0),h6=(h6,1.,0),rola=(rola,.44,0),cai=(cai,1.5,0),sela=(sela,2.4,1),senta=(senta,2.4,1))
def confere():
    """a haste nao pode entrar no tronco, nas coxas nem na cabeca; nem furar o chao"""
    def dist(a0,a1,b0,b1):
        T=np.linspace(0,1,40)[:,None]; P=a0+(a1-a0)*T; Q=b0+(b1-b0)*T; return np.linalg.norm(P[:,None]-Q[None],axis=2).min()
    J=r.J; HS=np.c_[PV.reshape(-1,3),np.ones(len(PWm))]
    for n,(L,f,la) in a.C.items():
        W=[]; SA=[]
        for i,m in enumerate(L):
            p=lambda b,x:(m[b]@np.r_[x,1])[:3]; A0,A1=p('arma',(0,0,-PAU)),p('arma',(0,0,.62)); 
            for nm,(u,ju,v,jv,R) in dict(tronco=('pelvis',J['pelvis'],'spine_03',J['spine_03'],.155),coxaE=('thigh_l',J['thigh_l'],'calf_l',J['calf_l'],.095),coxaD=('thigh_r',J['thigh_r'],'calf_r',J['calf_r'],.095),cabeca=('head',J['head']+A(0,0,.05),'head',J['head']+A(0,0,.2),.12),canela=('calf_r',J['calf_r'],'foot_r',J['foot_r'],.065)).items():
                d=dist(A0,A1,p(u,ju),p(v,jv)); d<R and W.append((i,nm,round(R-d,3)))
            iv=np.linalg.inv(m['pelvis']); X=sum(PWm[:,j:j+1]*(HS@(iv@m[k]).T)[:,:3] for j,k in enumerate(OS_)).reshape(PV.shape); ma=-9
            for u in np.linspace(0,1,30):
                q=(iv@np.r_[A0+(A1-A0)*u,1])[:3]
                if q[2]>.98: continue
                w=[(abs((math.atan2(np.interp(q[2],X[c,::-1,2],X[c,::-1,0]),-np.interp(q[2],X[c,::-1,2],X[c,::-1,1]))-math.atan2(q[0],-q[1])+math.pi)%TAU-math.pi),math.hypot(np.interp(q[2],X[c,::-1,2],X[c,::-1,0]),np.interp(q[2],X[c,::-1,2],X[c,::-1,1]))) for c in range(len(AN_))]
                if q[2]>X[:,-1,2].min()-.05: d_,R_=min(w); ma=max(ma,R_+.045-math.hypot(q[0],q[1]))
            ma>.01 and SA.append((i,round(ma,2)))
            A0[2]<-.03 and W.append((i,'chao',round(float(A0[2]),2)))
        W and print('  cajado',n,[(x,y,float(z)) for x,y,z in W[:6]],len(W)); SA and print('  saia  ',n,SA[:12],len(SA))
if __name__=='__main__':
    for n,v in CL.items(): a.clipe(n,*v)
    confere(); print('quadros, bytes',a.grava(heroi.M_+'sylveth.p3'))
