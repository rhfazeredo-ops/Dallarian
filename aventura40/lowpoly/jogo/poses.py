# poses de jogo dos herois low poly: HERO=dal|lya. clip(nome,t 0..1) devolve as matrizes. Clipes: parado correr g1 g2 h2 h3 h4 h5 h6 sela
import os,sys,math,numpy as np
HERO=os.environ.get('HERO','dal')
from scipy.interpolate import PchipInterpolator as PI
def campos(L,CA,G0):
    v=PI([k for k,_ in L],np.array([np.concatenate([np.atleast_1d(np.array(d.get(c,G0[c]),float)) for c in CA]) for _,d in L]))
    def f(x):
        a=v(x); r={}; i=0
        for c in CA: n=np.size(G0[c]); r[c]=a[i:i+n] if n>1 else float(a[i]); i+=n
        return r
    return f
if HERO=='dal':
    os.chdir('/home/claude/lowpoly'); sys.path.insert(0,'/home/claude/lowpoly'); import cena_lp as CB; from cena_lp import *
    G0=dict(q=(0,0,0),gq=0,gp=0,inc=0,lado=0,pe=(0,0,0),c=(-.20,-.30,.03),z=(-.74,-.10,.66),ab=.54,le=(.30,-.30,-.05),lw=0,mu=0); CA=list(G0)
    HAB={
     'h2':[(0,{}),(2.2,dict(q=(0,.03,-.02),inc=-5,gp=-10,c=(-.17,-.36,.24),z=(-.93,-.20,.30),ab=.46)),(4.2,dict(q=(0,.02,.01),inc=-9,gp=-4,c=(-.10,-.44,.22),z=(-.38,-.12,-.92),ab=.32)),(5.6,dict(q=(0,-.05,-.10),inc=16,c=(-.02,-.47,-.08),z=(0,-.36,-.93),ab=.25)),(6.4,dict(q=(0,-.045,-.085),inc=12,c=(-.02,-.46,-.06),z=(0,-.30,-.95),ab=.25)),(9,dict(q=(0,-.04,-.08),inc=9,c=(-.02,-.45,-.07),z=(0,-.24,-.97),ab=.25))],
     'h3':[(0,{}),(2.4,dict(q=(0,.02,-.08),inc=10,gp=-14,c=(-.20,-.36,.02),z=(-.60,-.25,.74),ab=.50)),(5.4,dict(q=(0,.04,.02),inc=-15,gp=-4,c=(-.05,-.27,.52),z=(-.03,.03,1),ab=.34)),(8,dict(q=(0,.04,.02),inc=-17,gp=-4,c=(-.05,-.25,.54),z=(-.02,.06,1),ab=.34)),(10,dict(q=(0,-.04,-.07),inc=16,gp=4,pe=(0,-.10,0),c=(-.08,-.44,.18),z=(-.12,-.86,.48),ab=.34)),(12,dict(q=(0,-.02,-.05),inc=9,pe=(0,-.05,0),c=(-.14,-.40,.10),z=(-.40,-.62,.66),ab=.42))],
     'h4':[(0,{}),(2.5,dict(q=(0,0,-.06),inc=9,c=(-.34,-.24,.02),z=(-.45,-.25,-.85),ab=.20,le=(.16,-.36,-.02),lw=1)),(5,dict(q=(0,.02,.0),inc=-9,gp=-8,c=(-.40,-.24,-.02),z=(-.08,.08,-1),ab=.02,le=(.46,-.08,.50),lw=1)),(10,dict(q=(0,.025,.0),inc=-11,gp=-8,c=(-.40,-.24,-.02),z=(-.08,.08,-1),ab=.02,le=(.48,-.03,.51),lw=1))],
     'h6':[(0,{}),(3,dict(q=(0,.0,-.15),inc=24,c=(-.16,-.40,-.04),z=(-.45,-.30,.82),ab=.40)),(5.2,dict(q=(0,.02,.0),inc=-2,c=(-.34,-.28,.22),z=(-.30,-.05,.95),ab=.4,le=(.34,-.30,.16),lw=1)),(7.5,dict(q=(0,.03,.05),inc=-15,pe=(0,.04,.05),c=(-.46,-.13,.32),z=(-.40,.05,.92),ab=.4,le=(.50,-.12,.24),lw=1)),(12,dict(q=(0,.03,.05),inc=-13,pe=(0,.04,.05),c=(-.46,-.14,.30),z=(-.40,.04,.92),ab=.4,le=(.50,-.13,.22),lw=1))]}
    HAB.update({'v'+k:[(0,HAB[k][-1][1]),(10,{})] for k in('h2','h4','h6')})   # volta a guarda depois do golpe
    FU={k:campos(v,CA,G0) for k,v in HAB.items()}; FH={k:v[-1][0] for k,v in HAB.items()}
    P=D.monta(); h=Heroi(D.J); h.prep()
    def mao_livre(p): s=h; o=s.p('spine_03',s.J['spine_03'][0]); s.ik('l',o+s.tr@np.array(p,float))
    def segura(c,z,ab,lw=0,le=None,junta=.37):   # c,z no peito
        s=h; s.tr=s.T['spine_03'][0]; A=s.tr; o=s.p('spine_03',s.J['spine_03'][0]); alt=min(max((c[2]-.15)/.4,0),1)
        for l,g in(('l',-1),('r',1)):
            if l=='r' or lw<.5: s.gira('clavicle_'+l,A@giro('y',g*24*alt)@A.T)
        c=o+A@np.array(c,float); z=un(A@np.array(z,float)); s.leva('r',c,z)
        if lw<.99:
            s.leva('l',c-z*ab,z)
            if lw>.01: T1={k:(v[0].copy(),v[1].copy()) for k,v in s.T.items()}
        if lw>.01: mao_livre(le)
        c,_=s.peg('r'); X=s.T['hand_r'][0]@V(-1,0,0); X=un(X-z*(X@z)); Y=np.cross(z,X); s.T['MART']=(np.stack([X,Y,z],1),c-z*(ab-junta))
    def hab(n,x):
        q=FU[n](x*FH[n]); h.corpo_golpe('GolpeCima',[q['q'],q['gq'],q['gp'],q['inc'],q['lado'],q['pe']]); segura(q['c'],q['z'],q['ab'],q['lw'],q['le']); return h.T
    def corre5(x):
        h.pose('Sprint_Loop',x*len(MOV['Sprint_Loop'])); [h.gira(b,giro('x',8)) for b in('spine_01','spine_02')]; h.gira('neck_01',giro('x',-22)); segura((-.24,-.30,-.06),(-.80,.34,.50),.46); return h.T
    def sela():
        h.pose('Idle_Loop',0); pernas_sela(h); h.gira('spine_01',giro('x',6)); h.tr=h.T['spine_03'][0]; segura((-.10,-.36,-.16),(-.2,-.3,.9),.2)
        for l,g in(('l',1),('r',-1)): o=h.p('spine_03',h.J['spine_03'][0]); h.ik(l,o+h.tr@V(g*.09,-.36,-.18))
        A=h.tr; o=h.p('spine_03',h.J['spine_03'][0]); z=un(A@V(-.62,.05,.78)); X=un(A@V(0,1,0)-z*((A@V(0,1,0))@z)); X=np.cross(X,z); h.T['MART']=(np.stack([X,np.cross(z,X),z],1),o+A@V(.10,.27,-.06)); return h.T
    BL=lambda:blender(P)
    TG={'g1':('GolpeLado',[(0,2),(.16,9),(.25,10.5),(.33,14),(.40,17),(.52,20),(.64,29)]),'g2':('GolpeCima',[(0,3),(.14,13),(.24,18),(.33,22),(.38,23),(.52,28),(.64,35)])}
    par=lambda x:h.quadro('Idle_Loop',x*60); cor=lambda x:h.quadro('Jog_Fwd_Loop',x*24); gol=lambda n,f:h.quadro(n,f)
else:
    sys.path[:0]=['/home/claude/lyandra_lp']; sys.path.append('/home/claude/lowpoly'); os.chdir('/home/claude/lowpoly'); import cena_lya as CL; from cena_lya import *
    P,h=CL.monta(); G_=CL.G_; K=lambda f,**k:(f,{**G_,**k})
    BX=dict(m=(-.40,-.02,-.22),z=(-.46,.62,-.64),e=(-.3,-.6,-.6))
    HAB={
     'h2':[K(0),K(3,q=(0,.02,-.09),inc=12,gp=-12,pu=(.14,-.36,-.02),n=(.15,-.98,.1),**BX),K(6,q=(0,-.02,-.02),inc=-5,gp=6,pe=(.02,-.08,0),pu=(.12,-.42,.27),n=(-.02,-.97,.22),**BX),K(8,q=(0,-.02,-.015),inc=-7,gp=8,pe=(.02,-.08,0),pu=(.11,-.41,.30),n=(-.02,-.96,.26),**BX),K(12,q=(0,-.015,-.02),inc=-4,gp=6,pe=(.02,-.08,0),pu=(.12,-.40,.24),n=(0,-.97,.2),**BX)],
     'h3':[K(0),K(3.5,q=(-.02,.04,-.07),inc=-2,gq=12,gp=34,pu=(.36,-.12,.02),n=(.86,-.44,.1),m=(-.36,-.24,-.12),z=(-.35,-.62,.64),e=(-.1,-.8,-.5)),K(5,q=(-.02,.05,-.075),inc=-4,gq=14,gp=40,pu=(.38,-.09,.06),n=(.92,-.32,.12),m=(-.34,-.28,-.10),z=(-.35,-.62,.64),e=(-.1,-.8,-.5)),K(7.4,q=(.01,-.08,-.09),inc=17,gq=-6,gp=-26,pe=(.03,-.20,0),calc=24,pu=(-.05,-.43,.12),n=(.02,-.98,.16),**BX),K(9,q=(.01,-.085,-.09),inc=18,gq=-8,gp=-30,pe=(.03,-.20,0),calc=26,pu=(-.07,-.43,.11),n=(.04,-.98,.14),**BX),K(13,q=(0,-.03,-.05),inc=8,gp=-12,pe=(.02,-.10,0),calc=6)],
     'h4':[K(0),K(3,q=(0,.0,-.10),inc=13,gp=0,m=(-.24,-.46,.05),z=(-.16,-.42,-.89),e=(0,-.99,.1),pu=(.22,-.30,-.08),n=(.4,-.9,0)),K(5,q=(0,.01,-.05),inc=3,gp=-4,m=(-.20,-.38,.28),z=(-.10,-.45,.88),e=(0,-.88,-.45),pu=(.22,-.30,-.05),n=(.45,-.88,.02)),K(7.4,q=(0,.03,.01),inc=-13,gp=-6,m=(-.18,-.16,.56),z=(.02,.02,1),e=(0,-1,.02),pu=(.26,-.27,.0),n=(.5,-.86,.05)),K(14,q=(0,.03,.01),inc=-14,gp=-6,m=(-.18,-.15,.565),z=(.02,.03,1),e=(0,-1,.03),pu=(.26,-.27,.0),n=(.5,-.86,.05))],
     'h6':[K(0),K(3.4,q=(0,.0,-.16),inc=25,m=(-.20,-.38,-.05),z=(-.20,-.45,.87),e=(0,-.87,-.45),pu=(.18,-.34,-.04),n=(.2,-.97,.1)),K(5.4,q=(0,.02,-.01),inc=0,m=(-.36,-.27,.20),z=(-.28,-.1,.95),e=(-.2,-.95,-.1),pu=(.32,-.26,.08),n=(.4,-.9,.1)),K(8,q=(0,.03,.05),inc=-14,pe=(.0,.05,.05),m=(-.48,-.10,.34),z=(-.44,.02,.90),e=(-.3,-.9,-.1),pu=(.42,-.16,.20),n=(.45,-.86,.16)),K(14,q=(0,.03,.05),inc=-12,pe=(.0,.05,.05),m=(-.48,-.11,.32),z=(-.44,.0,.90),e=(-.3,-.9,-.1),pu=(.42,-.17,.18),n=(.45,-.86,.16))]}
    HAB.update({'v'+k:[(0,HAB[k][-1][1]),K(10)] for k in('h2','h4','h6')})
    CL.GOLPES.update(HAB)
    for k,v in HAB.items(): F_=v[-1][0]; CL.FIM[k]=F_; CL.IMP[k]=(7,99)
    h.CV={}
    def hab(n,x): return h.quadro(n,x*CL.FIM[n])
    def armas(m,z,e0,pu,n):   # igual ao fim de quadro(), para poses com base propria
        k=dict(G_,m=m,z=z,e=e0,pu=pu,n=n); s=h; A=s.tr=s.T['spine_03'][0]; o=s.p('spine_03',s.J['spine_03'][0]); W=lambda v:o+A@np.array(v,float); D_=lambda v:un(A@np.array(v,float)); J=s.J; c,z=W(m),D_(z); e=un(A@np.array(e0,float)); e=un(e-z*(e@z)); h0,h1=J['hand_r']; zl=V(0,-1,0); dl=un(h1-h0); dl=un(dl-zl*(dl@zl)); Bl=np.stack([zl,dl,np.cross(zl,dl)],1)
        for _ in range(4): Rh=np.stack([z,e,np.cross(z,e)],1)@Bl.T; e2,pq=s.braco('r',c-Rh@(J['PEG_r']-h0),(-.75,.45,-.70)); fa=un(pq-e2); e=un(fa-z*(fa@z))
        Rh=np.stack([z,e,np.cross(z,e)],1)@Bl.T; T=s.T; t=pq-Rh@h0; T['hand_r']=(Rh,t); T['ESPADA']=(np.stack([e,np.cross(z,e),z],1),Rh@J['PEG_r']+t)
        e2,pq=s.braco('l',W(pu),(.95,.25,-.45)); fa=un(pq-e2); n=D_(n); n=un(n-fa*(n@fa)); hh=np.cross(fa,n); ph=math.radians(4); Z=math.sin(ph)*fa+math.cos(ph)*hh; X=-(math.cos(ph)*fa-math.sin(ph)*hh); T['ESCUDO']=(np.stack([X,-n,Z],1),e2+fa*.165+n*.070-Z*.02)
    def corre5(x):
        h.pose('Sprint_Loop',x*len(MOV['Sprint_Loop'])); [h.gira(b,giro('x',7)) for b in('spine_01','spine_02')]; h.gira('neck_01',giro('x',-24)); armas((-.40,-.04,-.16),(-.42,.80,.10),(-.3,-.3,-.9),(-.06,-.40,.10),(.05,-.96,.28)); return h.T
    def sela():
        h.pose('Idle_Loop',0); pernas_sela(h); h.gira('spine_01',giro('x',5)); armas((-.10,-.36,-.18),(-.2,-.5,.8),(0,-.8,-.5),(.10,-.36,-.18),(.4,-.9,0)); A=h.T['spine_03'][0]; o=h.p('spine_03',h.J['spine_03'][0])
        z=un(A@V(.50,.04,-.86)); n=A@V(0,1,0); X=un(np.cross(n,z)); h.T['ESPADA']=(np.stack([X,np.cross(z,X),z],1),o+A@V(-.25,.27,.30)); Z=A@V(0,.05,1); h.T['ESCUDO']=(np.stack([np.cross(-n,un(Z)),-n,un(Z)],1),o+A@V(.03,.31,-.10)); return h.T
    BL=lambda:CL.blender(P)
    TG={'g1':('GolpeLado',[(0,2),(.15,9.5),(.25,13),(.33,16.5),(.40,19.5),(.52,23),(.64,30)]),'g2':('GolpeCima',[(0,2),(.14,12),(.24,18),(.33,22.5),(.40,24.5),(.52,28),(.64,35)])}
    par=lambda x:h.quadro('Parado',x*60); cor=lambda x:h.quadro('Correr',x*24); gol=lambda n,f:h.quadro(n,f)
def pernas_sela(h):
    for l,g in(('l',1),('r',-1)):
        bs=['thigh_'+l,'calf_'+l,'foot_'+l]; a,e,f=[h.p(b,h.J[b][0]) for b in bs]; L1,L2=np.linalg.norm(e-a),np.linalg.norm(f-e); al=V(g*.33,-.10,.40); d=al-a; D_=min(np.linalg.norm(d),(L1+L2)*.99); d=un(d); x=(L1*L1-L2*L2+D_*D_)/(2*D_); r=math.sqrt(max(0,L1*L1-x*x)); po=V(g*.75,-1.1,.55); po=un(po-d*(po@d)); e2=a+d*x+po*r
        def vira(b,ax): q0=h.T[b][0]@V(0,-1,0); q0=un(q0-ax*(q0@ax)); q=un(po-ax*(po@ax)); an=math.atan2(np.cross(q0,q)@ax,q0@q); K_=np.array([[0,-ax[2],ax[1]],[ax[2],0,-ax[0]],[-ax[1],ax[0],0]]); h.gira(b,np.eye(3)+math.sin(an)*K_+(1-math.cos(an))*K_@K_)
        h.gira(bs[0],rot(e-a,e2-a)); vira(bs[0],un(e2-a)); e,f=[h.p(b,h.J[b][0]) for b in bs[1:]]; h.gira(bs[1],rot(f-e,a+d*D_-e)); vira(bs[1],un(a+d*D_-e)); h.gira(bs[2],giro('z',g*16)@giro('x',-8)@h.T[bs[2]][0].T)
FG={'GolpeLado':34,'GolpeCima':42} if HERO=='dal' else CL.FIM
CABECA=dict(dal=11,lya=15)[HERO]
def clip(n,x):
    T=clip0(n,x); A=T['head'][0]; h.gira('head',A@giro('x',-CABECA)@A.T); return h.T   # rosto para a camera de cima
def clip0(n,x):
    if n=='parado': return par(x)
    if n=='correr': return cor(x)
    if n in TG: nm,K_=TG[n]; t=x*.64; return gol(nm,float(np.interp(t,[a for a,_ in K_],[b for _,b in K_])))
    if n in('vg1','vg2'): nm,K_=TG[n[1:]]; a=K_[-1][1]; return gol(nm,a+x*(FG[nm]-a))
    if n=='h5': return corre5(x)
    if n=='sela': return sela()
    return hab(n,x)
