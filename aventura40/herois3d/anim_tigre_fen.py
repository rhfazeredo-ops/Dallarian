"""Movimentos da forma de tigre (f_tigre). Coluna e pescoco por angulo, pernas por alvo do pe no mundo, cauda e juba com atraso.
 Medidas no quadro do felino6 (antes de K); angulo + no pescoco/cabeca = para baixo; mand + = abre a boca."""
from tigre_fen import *
from scipy.interpolate import PchipInterpolator
HIP=A(0,.30,.565); CAU0=F6.CAU0; LC=F6.LC
JE={'peito':A(0,F6.YS,F6.SELA),'lombo':A(0,.095,.615),'garupa':A(0,.215,.610),'pesc1':A(0,PESC[0][0]-.02,PESC[0][1]+.02),'pesc2':A(0,*PESC[2][:2]),'cabeca':A(0,*PESC[3][:2]),'mand':A(0,*hl(*DOB))}
PAI={'peito':None,'lombo':'peito','garupa':'lombo','pesc1':'peito','pesc2':'pesc1','cabeca':'pesc2','mand':'cabeca'}
for s,L in((1,'E'),(-1,'D')):
    JE['orelha'+L]=h3(s*.088,-.034,.080); PAI['orelha'+L]='cabeca'
    for b,q,pa in(('escap','esc','peito'),('umero','omb','escap'),('antebr','cot','umero'),('canela','joe','antebr'),('pataf','bol','canela')): JE[b+L]=A(s*XF,*FR[q]); PAI[b+L]=pa+('' if pa=='peito' else L)
    JE['dedof'+L]=A(s*XF,*PF); PAI['dedof'+L]='pataf'+L
    for b,q,pa in(('coxa','qua','garupa'),('gaskin','sol','coxa'),('metat','jar','gaskin'),('patat','bol','metat')): JE[b+L]=A(s*XT,*TR[q]); PAI[b+L]=pa+('' if pa=='garupa' else L)
    JE['dedot'+L]=A(s*XT,*PT); PAI['dedot'+L]='patat'+L
JU_={'juT':A(0,-.43,.800),'juE':A(.17,-.43,.69),'juD':A(-.17,-.43,.69),'juB':A(0,-.46,.52)}
for b in JU_: JE[b]=JU_[b]; PAI[b]='pesc1'
for i in range(NC): JE[f'cau{i}']=CAU0-A(0,0,LC*max(0,i-.0)/NC); PAI[f'cau{i}']=f'cau{i-1}' if i else 'garupa'
JW={b:v*A(LG,1,1) for b,v in JE.items()}      # largura final
X0=XF*LG; X1=XT*LG
def gira(a,b,k=1.):
    """menor rotacao que leva a em b (4x4), fracao k"""
    a,b=un(a),un(b); x=np.cross(a,b); s=np.linalg.norm(x); t=math.atan2(s,a@b)*k; M=np.eye(4)
    if s>1e-9: x=x/s; Q=A((0,-x[2],x[1]),(x[2],0,-x[0]),(-x[1],x[0],0)); M[:3,:3]=np.eye(3)+S(t)*Q+(1-Co(t))*Q@Q
    return M
ap=lambda M,p:(M@np.r_[p,1])[:3]
BASE=dict(z=0,y=0,x=0,pit=0,rol=0,yaw=0,emp=0,lom=0,gar=0,lat=0,n1=0,n2=0,ny=0,cb=0,cy=0,cr=0,mand=9,ore=0,cau=0,cla=0)
# pe: x (para fora), y, z, palma (graus, + = calcanhar sobe), dedo, punho dobrado, espadua, solto (0 chao, 1 acompanha o braco)
PES=dict(FE=(X0,PF[0]-.030,0,0,0,2,0,0),FD=(X0,PF[0]+.035,0,0,0,2,0,0),TE=(X1,PT[0]+.050,0,0,0,0,0,0),TD=(X1,PT[0]-.045,0,0,0,0,0,0))
def posa(P,pes):
    """P = BASE com trocas; pes = dict FE.. -> tupla"""
    B={}; q=P; H=HIP+A(0,0,0)
    R0=tr((q['x'],q['y'],q['z']))@em(H,rx(-q['emp']))@em(JW['peito'],rz(q['yaw'])@rx(-q['pit'])@ry(q['rol'])); B['peito']=R0
    f=lambda b,M: B.__setitem__(b,B[PAI[b]]@em(JW[b],M))
    f('lombo',rx(q['lom'])@rz(q['lat']*.5)); f('garupa',rx(q['gar'])@rz(q['lat']*.5)@ry(-q['rol']*.5)); f('pesc1',rx(q['n1'])@rz(q['ny']*.5)); f('pesc2',rx(q['n2'])@rz(q['ny']*.5)); f('cabeca',rx(q['cb'])@rz(q['cy'])@ry(q['cr'])); f('mand',rx(max(0,q['mand'])))
    for s,L in((1,'E'),(-1,'D')): f('orelha'+L,rx(q['ore'])@ry(s*abs(q['ore'])*.5))
    for L in('FE','FD','TE','TD'):
        s=1 if L[1]=='E' else -1; k=L[1]; x,y,z,a,d,dob,es,sol=pes[L]; z=max(z,.125*S(rad(np.clip(d,0,90)))*(1 if L[0]=='F' else .95)); fr=L[0]=='F'; xr=s*(X0 if fr else X1); tq=A(s*x,y,z); pn=A(xr,*(PF if fr else PT)); J=FR if fr else TR
        if fr: dy,dz=q.get('dy'+k,0),q.get('dz'+k,0); E=B['peito']@tr((0,dy,dz))@em(JW['escap'+k],rx(-es)); B['escap'+k]=E; h=ap(E,A(xr,*FR['omb']))
        else: h=ap(B['garupa'],A(xr,*TR['qua']))
        RR=np.eye(4)
        for _ in range(3 if sol else 1):
            C_=tr(tq)@RR@rx(a)@tr(-pn); an=ap(C_,A(xr,*J['bol'])); v=an-h; mx=(.985*sum(LF) if fr else .965*sum(LT)); l=np.linalg.norm(v)
            if l>mx: tq=tq-v*(1-mx/l); C_=tr(tq)@RR@rx(a)@tr(-pn); an=ap(C_,A(xr,*J['bol'])); v=an-h; l=np.linalg.norm(v)
            r=math.hypot(v[1],v[2]); pl=A(0,v[1],v[2])*l/max(r,1e-6); G=gira(pl,v)
            if sol: RR=gira(pl,v,sol)
        D_=tr(tq)@RR@rx(d)@tr(-pn); o2=h[1:]; b2=o2+pl[1:]; tira=lambda M:tr(h)@G@tr(-A(xr,*o2))@M
        if fr:
            db=max(1.5,float(dob)); l2=math.sqrt(LF[1]**2+LF[2]**2+2*LF[1]*LF[2]*Co(rad(db))); co,_=dois(o2,b2,LF[0],l2,1); w=b2-co; w=w/np.linalg.norm(w)*l2; hh=math.atan2(LF[2]*S(rad(db)),LF[1]+LF[2]*Co(rad(db))); u=w/l2; n=A(-u[1],u[0]); ref=A(-1,0) if 1 else 0; n=n if n@(A(u[1],-u[0]) if u[1]<0 else A(-u[1],u[0]))>0 else -n
            # punho dobra para a frente do braco (lado contrario ao cotovelo)
            e=co-o2; lado=(b2-o2)[0]*e[1]-(b2-o2)[1]*e[0]; n=A(-u[1],u[0]); c_=u[0]*n[1]-u[1]*n[0]; n=n if c_*lado<0 else -n
            jo=co+(u*Co(hh)+n*S(hh))*LF[1]
            B['umero'+k]=tira(liga(FR['omb'],FR['cot'],o2,co)); B['antebr'+k]=tira(liga(FR['cot'],FR['joe'],co,jo)); B['canela'+k]=tira(liga(FR['joe'],FR['bol'],jo,b2)); B['pataf'+k]=C_; B['dedof'+k]=D_
        else:
            Q,_=tres(o2,b2,LT,AT,1.05,mx=172); B['coxa'+k]=tira(liga(TR['qua'],TR['sol'],Q[0],Q[1])); B['gaskin'+k]=tira(liga(TR['sol'],TR['jar'],Q[1],Q[2])); B['metat'+k]=tira(liga(TR['jar'],TR['bol'],Q[2],b2)); B['patat'+k]=C_; B['dedot'+k]=D_
    return B
LF,LT,AT=F6.LF,F6.LT,F6.AT
def segue(L,dt,la,onda,juba_=1.):
    """cauda e juba com atraso, depois do corpo pronto. onda(i,t)->(elevacao, lado) em graus na posicao t (0..1) da cauda"""
    n=len(L); ang=lambda b:np.unwrap([math.atan2(B[b][2,1],B[b][1,1]) for B in L]); pg=np.degrees(ang('garupa')); yg=np.degrees(np.unwrap([math.atan2(-B['garupa'][0,1],B['garupa'][1,1]) for B in L])); pn=np.degrees(ang('pesc1')); zn=np.array([ap(B['pesc1'],JW['pesc1'])[2] for B in L])
    def em_t(Z,i): 
        if la: i=i%n; a=int(i); return Z[a]*(1-i+a)+Z[(a+1)%n]*(i-a)
        return float(np.interp(i,np.arange(n),Z))
    dp=np.gradient(np.r_[pn[-2:],pn,pn[:2]] if la else np.r_[pn[:1]]*1. if n<2 else np.r_[pn,pn[-1]])[2:n+2] if la else np.gradient(pn); dz=np.gradient(np.r_[zn[-2:],zn,zn[:2]])[2:n+2] if la else np.gradient(zn)
    for i,B in enumerate(L):
        P=ap(B['garupa'],JW['cau0'])
        for k in range(NC):
            t=k/(NC-1); el,az=onda(i,t); el+=.75*em_t(pg,i-t*.11/dt)*(1-.35*t); az+=-.8*em_t(yg,i-t*.13/dt); el=np.clip(el,-88,80); R=rz(-az)@rx(el+90); B[f'cau{k}']=tr(P)@R@tr(-JW[f'cau{k}']); P=P+(R@A(0,0,-LC/NC,0))[:3]
        g=-np.clip(em_t(dp,i-.03/dt)*.030/dt*.05/.05,-15,15)*juba_; h=np.clip(-em_t(dz,i-.03/dt)/dt*14,-14,14)*juba_; w=TAU*i/max(n,1)
        B['juT']=B['pesc1']@em(JW['juT'],rx(np.clip(g+h,-5,20))); B['juB']=B['pesc1']@em(JW['juB'],rx(np.clip(-g*.6+h*.8,-8,16)))
        for s,b in((1,'juE'),(-1,'juD')): B[b]=B['pesc1']@em(JW[b],ry(-s*np.clip(abs(g)*.3+h*.5,-4,12))@rx(g*.6+h*.5))
    return L
def final(L):
    """tamanho do jogo"""
    o=[]
    for B in L:
        q={}
        for b in JW: m=B[b].copy(); m[:3,3]*=K; q[b]=m
        o.append(q)
    return o
def quadros(ch,dur,fps,onda,juba_=1.):
    """ch = [(tempo, dict do corpo, dict dos pes)] com PCHIP; o que nao vem repete o descanso"""
    T=[c[0] for c in ch]; ks=sorted({k for c in ch for k in c[1]}|set(BASE)); M=np.array([[c[1].get(k,BASE.get(k,0)) for k in ks] for c in ch],float); I=PchipInterpolator(T,M); Fp={L:PchipInterpolator(T,np.array([c[2].get(L,PES[L]) for c in ch],float)) for L in PES}; n=round(dur*fps)+1; L=[]
    for i in range(n): t=min(i/fps,dur); L.append(posa(dict(zip(ks,I(t))),{k:tuple(f(t)) for k,f in Fp.items()}))
    return final(segue(L,1/fps,0,onda,juba_))
# ------------------------------------------------ clipes
def galope(n,fps,baixo=0.,amp=1.,cab=0.,mand=10,ore=18,juba_=1.):
    L=[]
    for i in range(n):
        f=i/n; w=TAU*f; est=Co(w-TAU*.077); b=.040*S(f*TAU*2+.6)+.01-baixo; pit=6.5*Co(w+.50)*amp; gar=-12+29*est*amp; P=dict(BASE,z=b,y=-.022*est*amp,pit=pit,lom=gar*.5,gar=gar*.55,mand=mand+4*est,ore=ore+5*S(2*w))
        n1=pit*1.45-2+3*est+(b+baixo-.01)*110+cab*.6; n2=pit*.10+2*est+cab*.3; P.update(n1=n1,n2=n2,cb=1.5-2*est+pit-n1-n2+cab*.35); pes={}
        for L_ in('FE','FD','TE','TD'):
            fr=L_[0]=='F'; t0,D=F6.APOIO[L_]; p=(f-t0)%1; tri=F6.trilha(p,D,0 if fr else 1); ld=1-D; _,y,z,a,d,_a=tri
            if fr: dob,es,dy,dz=per([(0,2,13,-.020,-.020),(D*.5,2,0,0,.018),(D,8,-15,.016,.010),(D+.15*ld,52,-14,.016,-.002),(D+.38*ld,88,-4,.004,-.008),(D+.60*ld,72,10,-.012,-.008),(D+.80*ld,20,19,-.026,-.026)],p); P['dy'+L_[1]],P['dz'+L_[1]]=dy,dz; x=X0-.030
            else: dob=es=0; x=X1+.02+float(per([(0,.0),(D,.0),(D+.35*ld,-.01),(D+.62*ld,.030),(D+.82*ld,.040)],p)[0])-.02
            pes[L_]=(x,(CENF if fr else CENT)+y,z,a,d,dob,es,0)
        L.append(posa(P,pes))
    def onda(i,t): at=TAU*i/n-TAU*.077-2.6*t; return 6+26*t*(1-t)*2-20*Co(at-.5)*(.25+.75*t)+22*sm((t-.45)/.5)*(1 if not baixo else .2),14*S(TAU*i/n-2.4*t+.6)*t
    return final(segue(L,1/fps,1,onda,juba_))
CENF,CENT=F6.CENF,F6.CENT
def cai_cauda(lev=0.,bal=6.,fase=0.,vel=9.):
    return lambda i,t,fps=50:(-54-18*sm(t*2.2)+118*sm((t-.42)/.62)+lev,8+(bal*S(i/fps*vel-1.6*t+fase))*sm((t-.2)/.6)+10*t)
def f_parado(fps=30):
    n=72; L=[]
    for i in range(n):
        w=TAU*i/n; r=S(w); P=dict(BASE,z=-.006+.007*r,x=.006*S(w+1),pit=.9*S(w-.3),rol=.8*S(w+.8),lom=-.8*r,gar=-.8*r,n1=-3+1.8*S(w-.4),n2=-1+1.3*S(w-.9),ny=3*S(w),cb=-2-1.6*S(w-1.2),cy=5*S(w-.3)+2.5*S(2*w+.5),cr=2.5*S(w-.9),mand=9+5*max(0,S(w-.5)),ore=4*S(2*w)); L.append(posa(P,PES))
    def onda(i,t): w=TAU*i/n; return -56-18*sm(t*2.2)+122*sm((t-.42)/.62)+10*S(w-1.)*sm((t-.5)/.5)+2*S(w),8+26*S(w-1.5*t)*sm((t-.25)/.6)+8*S(2*w-2*t)*t
    return final(segue(L,1/fps,1,onda))
def patada(d,fps=60):
    """d=-1 pata direita, +1 esquerda"""
    G='FD' if d<0 else 'FE'; O='FE' if d<0 else 'FD'; h='TD' if d<0 else 'TE'; X=d
    b=lambda **k:{**k}
    c=[(0,{},{}),
     (.10,dict(z=-.030,y=.045,x=-.035*X,pit=5,rol=-5*X,yaw=-7*X,lom=-5,gar=-8,lat=6*X,n1=6,n2=3,cb=-8,ny=6*X,cy=5*X,mand=14,ore=16),{G:(X0+.07,-.40,.22,50,60,60,10,.6)}),
     (.17,dict(z=.030,y=.030,x=-.035*X,pit=19,rol=-10*X,yaw=-14*X,lom=-10,gar=-10,lat=8*X,n1=8,n2=5,cb=6,ny=12*X,cy=6*X,mand=26,ore=24),{G:(X0+.17,-.55,.66,-20,-25,42,24,.9)}),
     (.205,dict(z=.015,y=-.02,x=-.025*X,pit=14,rol=-5*X,yaw=-6*X,lom=-5,gar=-5,lat=2*X,n1=6,n2=4,cb=6,ny=5*X,cy=4*X,mand=32,ore=26),{G:(X0+.10,-.76,.60,-35,-45,14,28,.9)}),
     (.25,dict(z=-.010,y=-.085,x=.015*X,pit=5,rol=4*X,yaw=6*X,lom=6,gar=6,lat=-6*X,n1=-1,n2=-1,cb=-2,ny=-7*X,cy=-4*X,mand=38,ore=28),{G:(X0-.03,-.90,.43,-5,-10,3,28,.9),O:(X0,PES[O][1],0,10,0,2,-6,0)}),
     (.30,dict(z=-.045,y=-.085,x=.025*X,pit=-2,rol=8*X,yaw=12*X,lom=8,gar=7,lat=-9*X,n1=-2,n2=-1,cb=-3,ny=-12*X,cy=-6*X,mand=34,ore=24),{G:(-.14,-.80,.24,28,38,8,16,.8),O:(X0,PES[O][1],0,14,0,2,-8,0)}),
     (.37,dict(z=-.050,y=-.045,x=.02*X,pit=-5,rol=7*X,yaw=10*X,lom=5,gar=4,lat=-6*X,n1=1,n2=1,cb=0,ny=-8*X,cy=-3*X,mand=20,ore=12),{G:(-.02,-.54,.10,46,50,36,4,.5),O:(X0,PES[O][1],0,6,0,2,-4,0)}),
     (.5,{},{})]
    for q in c:
        for k in('rol','yaw','lat','ny','cy'):
            pass
    return quadros(c,.5,fps,cai_cauda(14,16,0 if d<0 else 2.,11))
def bote(fps=50):
    ab=.16
    c=[(0,{},{}),
     (.10,dict(z=-.155,y=.075,pit=-5,lom=-7,gar=-10,n1=10,n2=4,cb=-16,mand=12,ore=26),{'FE':(X0+.03,-.36,0,0,0,2,-4,0),'FD':(X0+.03,-.30,0,0,0,2,-4,0),'TE':(X1+.03,.29,0,8,0,0,0,0),'TD':(X1+.03,.21,0,8,0,0,0,0)}),
     (.17,dict(z=.01,y=-.06,pit=17,lom=14,gar=10,n1=9,n2=3,cb=2,mand=22,ore=30),{'FE':(X0,-.66,.40,10,10,40,22,.3),'FD':(X0,-.62,.36,20,20,50,22,.3),'TE':(X1,.44,.0,52,10,0,0,0),'TD':(X1,.36,.0,50,8,0,0,0)}),
     (.27,dict(z=.045,y=-.05,pit=7,lom=13,gar=10,n1=2,n2=0,cb=-4,mand=36,ore=32),{'FE':(X0+ab*.5,-.90,.50,-15,-25,6,26,.5),'FD':(X0+ab*.5,-.88,.45,-10,-20,8,26,.5),'TE':(X1,1.00,.44,98,74,0,0,.3),'TD':(X1,.97,.36,98,74,0,0,.3)}),
     (.36,dict(z=.005,y=-.03,pit=-9,lom=10,gar=6,n1=-5,n2=-2,cb=-2,mand=40,ore=32),{'FE':(X0+ab*.3,-.80,.17,-25,-40,4,24,.3),'FD':(X0+ab*.3,-.78,.13,-25,-40,4,24,.3),'TE':(X1+.03,.66,.42,96,84,0,0,.3),'TD':(X1+.03,.60,.36,96,84,0,0,.3)}),
     (.42,dict(z=-.115,y=-.06,pit=-19,lom=-6,gar=-10,n1=-2,n2=0,cb=10,mand=34,ore=26),{'FE':(X0+.045,-.68,0,0,0,2,8,0),'FD':(X0+.045,-.66,0,0,0,2,8,0),'TE':(X1+.04,.18,.20,50,50,0,0,.2),'TD':(X1+.04,.12,.16,48,48,0,0,.2)}),
     (.475,dict(z=-.135,y=-.035,pit=-9,lom=-12,gar=-14,n1=4,n2=3,cb=4,mand=24,ore=18),{'FE':(X0+.045,-.62,0,0,0,2,0,0),'FD':(X0+.045,-.58,0,0,0,2,0,0),'TE':(X1+.03,.16,0,6,0,0,0,0),'TD':(X1+.03,.08,0,6,0,0,0,0)}),
     (.58,{},{})]
    return quadros(c,.58,fps,cai_cauda(44,8,0,8))
def rasgar(fps=50):
    c=[(0,{},{}),
     (.055,dict(z=-.085,y=.05,pit=2,lom=-6,gar=-8,n1=8,n2=3,cb=-8,mand=14,ore=20),{}),
     (.13,dict(z=-.005,y=-.01,emp=40,pit=6,lom=-4,gar=-4,n1=20,n2=12,cb=10,mand=34,ore=28),{'FE':(X0+.14,-.52,1.12,-10,-20,46,20,.8),'FD':(X0+.16,-.50,1.18,-10,-20,50,22,.8)}),
     (.165,dict(z=.01,y=-.04,emp=44,pit=6,lom=3,gar=0,n1=22,n2=13,cb=9,mand=40,ore=30),{'FE':(X0+.12,-.66,1.16,-35,-45,16,28,.9),'FD':(X0+.14,-.64,1.22,-35,-45,18,28,.9)}),
     (.205,dict(z=-.01,y=-.075,emp=36,pit=-2,lom=6,gar=3,n1=18,n2=12,cb=6,mand=42,ore=30),{'FE':(.06,-.80,.78,15,25,4,24,.9),'FD':(.05,-.80,.72,15,25,4,24,.9)}),
     (.25,dict(z=-.03,y=-.075,emp=24,pit=-7,lom=4,gar=2,n1=14,n2=9,cb=3,mand=36,ore=26),{'FE':(-.02,-.66,.36,45,58,14,8,.7),'FD':(-.03,-.68,.30,45,58,14,8,.7)}),
     (.33,dict(z=-.085,y=-.04,emp=3,pit=-6,lom=-3,gar=-4,n1=6,n2=4,cb=0,mand=22,ore=14),{'FE':(X0,-.44,0,8,0,2,0,0),'FD':(X0,-.40,0,8,0,2,0,0)}),
     (.46,{},{})]
    return quadros(c,.46,fps,cai_cauda(10,14,1,12))
def rugido(fps=30):
    pe1={'FE':(X0+.02,PES['FE'][1]-.03,0,0,0,2,0,0),'FD':(X0+.02,PES['FD'][1],0,0,0,2,0,0)}
    al=lambda e,m:dict(z=.004+e,y=-.035,pit=9,lom=-5,gar=-9,n1=-20,n2=-13,cb=-15+e*200,mand=m,ore=30,cr=e*260)
    c=[(0,{},{}),(.12,dict(z=-.055,y=.035,pit=-5,lom=-4,gar=-4,n1=13,n2=7,cb=6,mand=4,ore=14),pe1),(.27,al(0,40),pe1),(.34,al(.006,46),pe1),(.41,al(-.005,43),pe1),(.48,al(.005,47),pe1),(.55,al(-.003,43),pe1),(.61,al(0,38),pe1),(.72,dict(z=-.01,pit=2,n1=-2,n2=-1,cb=-2,mand=16,ore=8),{}),(.8,{},{})]
    return quadros(c,.8,fps,cai_cauda(18,18,0,10),1.3)
def clipes():
    return dict(parado=(f_parado(),30,1),correr=(galope(20,40),40,1),g1=(patada(-1),60,0),g2=(patada(1),60,0),h3=(bote(),50,0),h4=(rasgar(),50,0),h5=(galope(19,50,.050,1.12,7,16,30,1.2),50,1),h6=(rugido(),30,0))
NOMES=('parado','correr','g1','g2','h3','h4','h5','h6')
def grava():
    fera.poses('f_tigre',{b:v*K for b,v in JW.items()},PAI,clipes())
def prova(sp='ftg0',g=90,saida='/tmp/tigre_mov.png',n=8,w=300,el=40,k=100,cls=NOMES):
    h,_=fera.abre(fera.AQ+'f_tigre.p3'); L=[]
    for c in cls: a,q,fps,la=h['c'][c]; L.append([dict(sp=sp,cl=c,f=(j*q/n if la else j*(q-1)/(n-1)),g=g,k=k,ay=.70,el=el) for j in range(n)])
    fera.folha([sp],'f_tigre',L,saida,w)
