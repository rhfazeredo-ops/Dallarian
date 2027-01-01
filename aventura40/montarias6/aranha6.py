"""ARANHAS: ARA=<chave> (padrao aranha_zebra). Mesma interface do raptor6.py; base em bichoa6.py.
Carapaca e abdomen sao uma malha so, com cintura fina; cada perna e uma corrente de gomos rigidos como na aranha real
(coxa, femur, patela, tibia, metatarso, tarso com duas garras). Andar: L1 R2 L3 R4 / R1 L2 R3 L4, com atraso em onda de tras para a frente.
Duas passadas por volta de 8 quadros: a perna nao alcanca os 1,64 de uma volta num passo so sem cruzar com a vizinha."""
import os
from bichoa6 import *
CHAVE=os.environ.get('ARA','aranha_zebra'); ZEB,RUI,VIO,REAL=[CHAVE=='aranha_'+k for k in('zebra','ruiva','violeta','real')]
TAB=dict(
 aranha_zebra=dict(pelo=(236,230,234),claro=(250,246,248),crina=(62,58,70),abd=(76,70,84),lista=(255,150,50),sela=(168,118,74),metal=(240,184,62),papel=(240,220,176),pau=(142,104,72),brilho=(170,70,240),iris=(164,92,228),manta=(98,58,140)),
 aranha_ruiva=dict(pelo=(204,110,62),claro=(244,216,180),crina=(92,56,48),abd=(136,66,42),lista=(255,200,60),sela=(50,104,62),metal=(240,184,62),papel=(240,220,176),pau=(132,84,56),brilho=(60,220,80),iris=(84,176,92),manta=(112,66,46)),
 aranha_violeta=dict(pelo=(142,92,220),claro=(164,152,190),crina=(60,54,74),abd=(66,58,82),lista=(190,90,255),sela=(86,64,122),metal=PRATA,papel=(240,220,176),pau=(120,114,128),brilho=(70,200,250),iris=(70,176,222),manta=(38,96,128)),
 aranha_real=dict(pelo=(248,202,120),claro=(170,196,246),crina=(44,72,170),abd=(40,64,150),lista=(255,200,60),sela=(170,32,48),metal=(240,184,62),papel=(240,220,176),pau=(236,176,60),brilho=(240,50,60),iris=(206,52,66),manta=(140,26,44)))
v=TAB[CHAVE]; CORES={**v,'crina2':esc(v['crina'],1.38),'abd2':esc(v['abd'],1.32),'lista2':esc(v['lista'],.78),'sela2':esc(v['sela'],.70),'couro':(96,60,46),'olhao':(38,30,40),'brilho_olho':(255,252,246),'risco':(40,30,38),'garra':(58,48,58)}
SELA=.71; YS=-.03; LARGO=1.; K0=1.24; G.SELA,G.YS,G.LARGO=SELA,YS,LARGO; PE={'peito':1.}; Z3=A(0,0,1)
def altura(f,mo): return .02*S(f*TAU*2) if mo=='corre' else .012*S(f*TAU)      # a mesma do altoSela no jogo
# ---------------------------------------------------------------- pernas: quadril, ponta do pe em descanso, comprimentos (femur, patela, tibia, metatarso)
PER=[dict(h=A(.140,-.315,.462),t=A(.50,-.86,0),l=(.360,.135,.310,.250)),dict(h=A(.180,-.185,.455),t=A(.81,-.43,0),l=(.320,.125,.275,.235)),dict(h=A(.180,-.010,.455),t=A(.83,.19,0),l=(.320,.125,.275,.235)),dict(h=A(.145,.100,.462),t=A(.62,.68,0),l=(.380,.140,.340,.270))]
TC,TA=.120,.058       # tarso: comprimento e altura do tornozelo
def cadeia(H,W,l,d0):
    """quadril H, tornozelo W -> joelhos; femur, patela e tibia dobram juntos para cima, metatarso inclinado para fora"""
    h=(W-H)*A(1,1,0); D=np.linalg.norm(h); u=h/D; ti=rad(16+55*(D-d0)); J=W-u*l[3]*S(ti)+Z3*l[3]*Co(ti); v=J-H; d=np.linalg.norm(v)
    def R(t): a=(0,-t,-2*t); return A(sum(q*Co(x) for q,x in zip(l,a)),sum(q*S(x) for q,x in zip(l,a)))
    lo,hi=0.,rad(125)
    for _ in range(40):
        m=(lo+hi)/2
        if np.linalg.norm(R(m))>d: lo=m
        else: hi=m
    r=R(lo); fi=math.atan2(v[2],v@u)-math.atan2(r[1],r[0]); P=[H]
    for q,a in zip(l,(0,-lo,-2*lo)): P.append(P[-1]+q*(u*Co(fi+a)+Z3*S(fi+a)))
    P[3]=J; return [*P,W],np.cross(u,Z3),max(0.,d-sum(l[:3]))
for q in PER:
    q['u']=un((q['t']-q['h'])*A(1,1,0)); q['w']=q['t']-q['u']*TC+Z3*TA; q['d0']=float(np.linalg.norm((q['w']-q['h'])*A(1,1,0))); q['P'],q['n'],_=cadeia(q['h'],q['w'],q['l'],q['d0'])
# ---------------------------------------------------------------- corpo
AB=[(.875,.560,.045,.040,.050),(.815,.572,.118,.100,.135),(.715,.590,.180,.160,.214),(.600,.604,.214,.204,.262),(.480,.606,.220,.216,.270),(.365,.594,.190,.198,.238),(.270,.570,.130,.140,.165),(.205,.545,.060,.060,.070)]
FY=A(0,-.060,0)      # a cabeca sai para a frente, para aparecer no jogo
PRO=[(.155,.520,.060,.050,.080),(.105,.512,.108,.090,.150),(.02,.506,.140,.115,.196),(-.10,.502,.146,.120,.214),(-.21,.502,.142,.115,.200),(-.31,.512,.152,.110,.176),(-.420,.522,.158,.108,.182),(-.505,.524,.130,.094,.158)]
LA=Loft(AB,['abd2',(3.2,3.,'abd')],k=.02,pot=2.1,cap=.6); LP=Loft(PRO,['peito'],k=.02,pot=2.3,cap=.45)
VOL=[LP,Loft([(.255,.548,.050,.050,.056),(.200,.535,.046,.046,.052),(.120,.515,.050,.050,.060)],['abd',(1.,.9,'peito')],k=.02),LA,
 *[Elip(q['h']*A(.90,1,1),(.066,.066,.062),dict(PE),k=.022) for q in PER],
 Elip((.118,-.262,.640),(.105,.016,.030),tira=1,yaw=24,k=.03),Elip((.165,-.100,.600),(.060,.012,.030),tira=1,yaw=8,k=.02),Elip((.158,.010,.590),(.060,.012,.030),tira=1,yaw=-12,k=.02)]
def ondedetalhe(P): return 0 if P is None else sm((-.24-P[:,1])/.06)*.8
def lat(P):      # distancia ate o meio das costas, medida por cima do abdomen
    y=P[:,1]; zc=np.interp(y,[e[0] for e in AB[::-1]],[e[1] for e in AB[::-1]]); return np.arctan2(np.abs(P[:,0]),P[:,2]-zc)*np.interp(y,(.25,.45,.62,.85),(.17,.245,.235,.09))
def camadas(p):
    Y=lambda P:P[:,1]; ab=lambda P,v:np.where(Y(P)>.235,v,-1); cf=lambda P,v:np.where(Y(P)<.16,v,-1); tri=lambda x:1-np.abs(2*(x-np.floor(x))-1)
    def banda(P,per_,q,esp,mx,mn=0.): l=lat(P); return np.where(l<mx+.02,np.minimum(np.minimum(esp-np.abs((Y(P)+q*l)/per_-np.floor((Y(P)+q*l)/per_)-.5),(mx-l)/per_)*per_,l-mn),-1)
    ventre=lambda P:cf(P,.455-P[:,2]+.008*np.cos(P[:,1]*TAU/.05)); L=[('abd',lambda P:ab(P,np.full(len(P),1.)),None),('abd2',lambda P:ab(P,(lat(P)-.385)+.012*np.cos(P[:,1]*TAU/.06)),None)]
    mask=lambda P:np.where((Y(P)<-.30)&(P[:,2]>.47),np.minimum(.046-np.abs(P[:,2]-.556),.5),-1)      # faixa escura dos olhos
    testa=lambda P:np.where((Y(P)<-.24)&(P[:,2]>.55),.030+.12*np.maximum(0,-Y(P)-.30)-np.abs(P[:,0]),-1)
    L+=[('claro',ventre,None)]
    if ZEB: L+=[('pelo',lambda P:ab(P,banda(P,.118,-.62,.27,.30,.030)),('abd','abd2')),('lista',lambda P:ab(P,np.where((Y(P)>.30)&(Y(P)<.80),.012+.040*tri(Y(P)/.118+.25)*np.interp(Y(P),(.3,.6,.8),(1.,.9,.45))-lat(P),-1)),None),('lista',testa,None)]
    if RUI: L+=[('crina',lambda P:ab(P,np.interp(Y(P),(.24,.45,.62,.82),(.10,.155,.13,.02))+.016*np.cos(Y(P)*TAU/.085)-lat(P)),None),('lista',lambda P:ab(P,banda(P,.085,-.75,.21,.118)),('crina',)),('pelo',lambda P:ab(P,.026-np.abs(lat(P)-.255-.02*np.cos(Y(P)*TAU/.085))),None),('crina',mask,None),('claro',testa,None)]
    if VIO:
        ram=lambda P:np.minimum(banda(P,.105,-.95,.17,.225),np.interp(Y(P),(.25,.42,.60,.82),(.10,.23,.20,.02))-lat(P))
        L+=[('lista',lambda P:ab(P,np.maximum(ram(P),np.where(Y(P)<.82,.016-lat(P),-1))),None),('lista2',lambda P:ab(P,.011-np.abs(lat(P)-np.interp(Y(P),(.24,.45,.62,.84),(.17,.275,.25,.06)))),None),('crina',mask,None),('lista',testa,None)]
    if REAL:
        w=lambda P:np.interp(Y(P),(.24,.45,.62,.84),(.15,.240,.21,.04))+.016*np.cos(Y(P)*TAU/.098)
        L+=[('crina',lambda P:ab(P,w(P)-lat(P)),None),('lista',lambda P:ab(P,.0125-np.abs(lat(P)-w(P))),None),('claro',lambda P:ab(P,np.where(Y(P)<.80,.088*tri(Y(P)/.140+.1)*np.interp(Y(P),(.3,.5,.8),(1.,1.,.5))-lat(P),-1)),('crina',)),('lista',lambda P:ab(P,np.where(Y(P)<.80,.052*tri(Y(P)/.140+.1)*np.interp(Y(P),(.3,.5,.8),(1.,1.,.5))-lat(P),-1)),('claro',)),('lista',lambda P:ab(P,banda(P,.049,0,.24,.345,.322)),('abd','abd2')),('claro',mask,None),('lista',testa,None)]
    return L
# ---------------------------------------------------------------- gomos e punhos de pelo
def gomo(p,a,b,n,prof,cl,W,lados=7):
    """um gomo da perna: prof = [(t, raio)], cl = cor por faixa"""
    a,b=np.asarray(a,float),np.asarray(b,float); R=[x[1] for x in prof]; galho(p,[a+(b-a)*t for t,_ in prof],np.array(R)*.94,np.array(R)*1.05,cl,W,n,lados,(1.05,.94))
def punho(p,o,d,lat_,r,l,cl,W,fl=1.30,n=8,fase=0.,cima=None):
    """gola de pelo em lascas largas, uma peca so: nasce colada no gomo e abre na borda"""
    d=un(d); x=un(lat_-d*(lat_@d)); y=np.cross(d,x); V=[];F=[]; C=lambda a:x*Co(a)+y*S(a)
    for k in range(n): V.append(o+C(TAU*(k+fase)/n)*r*.90)
    for k in range(n): V.append(o+d*l*.50+C(TAU*(k+fase)/n)*r*fl)
    for k in range(n):
        a=TAU*(k+fase+.5)/n; c=C(a); q=1. if cima is None else 1+.14*max(0,c@cima); V.append(o+d*l*(1. if k%2 else .78)*q+c*r*(fl+.10*q))
    for k in range(n): j=(k+1)%n; F+=[(k,j,n+j,n+k),(n+k,n+j,2*n+k)]
    V=np.array(V); p.poe(V,vira(V,F,o+d*l*.3),cl,W,[t for k in range(n) for t in((.96,1.06) if k%2 else (1.02,.95))])
def pernas(p):
    for i,q in enumerate(PER):
        for s in(-1,1):
            L=('E' if s>0 else 'D'); m=A(s,1,1); P=[x*m for x in q['P']]; n=q['n']*A(1,s,1); nm=lambda b:{b+str(i+1)+L:1.}; up=lambda a,b:(lambda d:un(Z3-d*(Z3@d))+0*d)(un(b-a)); H,K1_,K2,J,W=P; k=(1.03,.98,.98,1.04)[i]; a,c,e='pelo','crina','claro'
            if ZEB: cf,cp,ct,cm,cr=(a,a,c,c),(c,a,c),(a,a,c,a),(a,c,c),(a,c); pu=(a,c,a,c)
            elif RUI: cf,cp,ct,cm,cr=(c,c,c,a),(a,a,e),(c,c,a,a),(c,c,e),(c,c); pu=(c,a,a,c)
            elif VIO: cf,cp,ct,cm,cr=(c,c,a,a),(a,a,c),(c,a,a,c),(c,c,a),(c,c); pu=(a,a,c,c)
            else: cf,cp,ct,cm,cr=(a,a,c,c),(c,c,a),(a,c,c,a),(a,c,c),(a,c); pu=(a,c,a,c)
            gomo(p,H-un(K1_-H)*.045,K1_,n,[(0,.050*k),(.14,.064*k),(.45,.072*k),(.82,.064*k),(1.,.048*k)],cf,nm('femur'))
            gomo(p,K1_-un(K2-K1_)*.018,K2+un(K2-K1_)*.014,n,[(0,.046*k),(.24,.065*k),(.76,.063*k),(1,.045*k)],cp,nm('patela'))
            gomo(p,K2,J,n,[(0,.043*k),(.14,.058*k),(.50,.060*k),(.86,.052*k),(1,.041*k)],ct,nm('tibia'))
            gomo(p,J-un(W-J)*.010,W,n,[(0,.039*k),(.14,.050*k),(.66,.043*k),(1,.033*k)],cm,nm('metat'),6)
            T=q['t']*m; u=q['u']*m; tp=nm('pata'); R=[]      # tarso achatado, sola de escova, duas garras
            for t,h0,h1,w in((-.12,.030,.085,.028),(.16,.006,.078,.037),(.60,.0,.056,.036),(.90,.0,.036,.024)): o=(W*A(1,1,0))+u*TC*t; R.append([o+n*w*x+Z3*(h0+(h1-h0)*z) for x,z in((-.8,0),(-1.05,.5),(-.55,1),(.55,1),(1.05,.5),(.8,0))])
            V,F=grade(R,1); F+=[tuple(range(6)),tuple(range(18,24))]; F=vira(V,F,np.array(R).mean((0,1))); p.poe(V,F,['risco' if np.array(R).reshape(-1,3)[list(f)][:,2].max()<.045 and len(f)==4 and V[list(f)].mean(0)[2]<.02 else cr[0] if f[0]<12 and max(f)<18 else cr[1] for f in F],tp,[1.04 if x%2 else .95 for x in range(len(F))])
            for x in(-1,1): o=W*A(1,1,0)+u*TC*.84+n*x*.015+Z3*.022; espinho(p,o,o+u*.066+n*x*.020-Z3*.0215,.0125,'garra',tp,5,curva=o+u*.046+n*x*.016+Z3*.022)
            # pelo: golas que cobrem as juntas
            d1,d2,d3,d4=un(K1_-H),un(K2-K1_),un(J-K2),un(W-J); f_=.25*i
            punho(p,H+(K1_-H)*.62,d1,n,.066*k,.120,pu[0],nm('femur'),1.26,8,f_,up(H,K1_)); punho(p,K1_+(K2-K1_)*.30,d2,n,.061*k,.095,pu[1],nm('patela'),1.24,8,f_+.5,up(K1_,K2))
            punho(p,K2+(J-K2)*.34,d3,n,.059*k,.110,pu[2],nm('tibia'),1.28,8,f_); punho(p,K2+(J-K2)*.70,d3,n,.053*k,.100,pu[3],nm('tibia'),1.30,8,f_+.5)
            punho(p,J+(W-J)*.42,d4,n,.045*k,.105,pu[2],nm('metat'),1.32,7,f_); punho(p,J+(W-J)*.78,d4,n,.037*k,.070,pu[3],nm('metat'),1.35,7,f_+.5)
            if REAL:     # joelheira e caneleira de ouro
                g=up(K1_,K2); placa(p,(K1_+K2)/2+g*.064,g,d2,.064,.092,'metal','lista2',HEXA,.020,nm('patela'),.74,curvo=.034); joia(p,(K1_+K2)/2+g*.098,g,.018,nm('patela'),1.25,'brilho','metal')
                o=(K2+J)/2-d3*.03; g=un(up(K2,J)+u*.9-d3*((up(K2,J)+u*.9)@d3)); placa(p,o+g*.060,g,-d3,.050,.088,'metal','lista2',ESCUDO,.016,nm('tibia'),.76,curvo=.026)
# ---------------------------------------------------------------- cara
OC=A(0,-.38,.540)
def olhoa(p,q,r,ir=1,aro='claro'):
    """olho redondo de vidro: aro, cupula escura, meia lua de cor embaixo e brilho"""
    d=un(q-OC); o=p.c.raio(OC,d,0)[0]; n=un(p.c.normal(o[None])[0]*.45+d*.55+Z3*.14); u=un(np.cross(Z3,n)); w=np.cross(n,u); m=8 if r>.03 else 6; R=[[o+n*h*r+(u*Co(a)+w*S(a))*k*r for a in(TAU*(j+.5)/m for j in range(m))] for h,k in((-.5,1.40),(.12,1.22),(.10,1.),(.50,.88),(.84,.50))]
    V,F=grade(R,1); F.append(tuple(range(4*m,5*m))); C=[aro]*m+['risco']*m+['iris' if ir and S(TAU*(j+1)/m)<(.1 if i==0 else -.5) else 'olhao' for i in(0,1) for j in range(m)]+['olhao']; p.poe(V,vira(V,F,o-n*.1),C,PE,[1.]*(2*m)+[1.15]*(2*m)+[1.2])
    c=o+n*r*.74+(w*.42-u*.34)*r; V=[c+(u*a+w*b)*r for a,b in((-.20,-.02),(-.04,.20),(.20,.08),(.06,-.16))]; p.poe(V,vira(V,[(0,1,2,3)],o-n),'brilho_olho',PE)
def cara(p):
    for s in(-1,1):
        L='E' if s>0 else 'D'; m=A(s,1,1)
        for q,r in((A(.078,-.56,.566),.066),(A(.185,-.500,.604),.043),(A(.160,-.400,.700),.028),(A(.185,-.300,.680),.031)): olhoa(p,q*m,r,1,'claro' if not (VIO or RUI) else 'pelo')
        # queliceras: base forte, sulco e presa curva
        W={'quel'+L:1.}; P=np.array([(.060,-.405,.470),(.066,-.480,.440),(.068,-.512,.370),(.062,-.508,.302),(.056,-.492,.268)])*A(1.12,1,1)*m+FY; cq=dict(aranha_zebra=('claro','claro','crina','crina'),aranha_ruiva=('crina','pelo','pelo','crina'),aranha_violeta=('lista','lista','crina','crina'),aranha_real=('crina','claro','claro','lista'))[CHAVE]
        galho(p,P,[.046,.058,.057,.045,.030],[.052,.060,.056,.046,.030],cq,W,(1,0,0),7); a=P[-1]+A(-s*.002,-.008,-.006); espinho(p,a,a+A(-s*.022,.050,-.118),.0225,'garra',{'presa'+L:1.},6,curva=a+A(s*.016,-.046,-.066),ponta=.08)
        for x,y,z,l in((.034,-.520,.345,.088),(.066,-.548,.350,.098),(.098,-.515,.350,.085)): folha(p,A(s*x*1.12,y,z)+FY,(s*(x-.066)*2,-.16,-1),(s*(x-.066)*9,-1,.1),l,.021,'claro' if not VIO else 'lista',W,.12,1.02)
        # pedipalpos: bracinhos dobrados com a ponta grossa
        H,Kp,M_,T=[A(*q)*A(1.14,1,1)*m+FY for q in((.118,-.385,.445),(.176,-.545,.535),(.172,-.665,.420),(.150,-.690,.275))]; n=un(np.cross(Kp-H,T-Kp)); n=n*np.sign(n[0]); c1,c2=('pelo','crina') if not VIO else ('crina','pelo')
        gomo(p,H,Kp,n,[(0,.034),(.25,.043),(.8,.043),(1,.032)],(c1,c1,c2),{'palpa'+L:1.},6); gomo(p,Kp,M_,n,[(0,.031),(.2,.042),(.8,.040),(1,.030)],(c2,c1,c1),{'palpb'+L:1.},6); gomo(p,M_,T,n,[(0,.029),(.25,.044),(.62,.048),(.92,.032),(1,.014)],(c2,c2,c1,'claro'),{'palpc'+L:1.},6)
        punho(p,H+(Kp-H)*.50,Kp-H,n,.042,.085,c1,{'palpa'+L:1.},1.25,7); punho(p,Kp+(M_-Kp)*.42,M_-Kp,n,.041,.090,'claro',{'palpb'+L:1.},1.30,7,.5); punho(p,M_+(T-M_)*.20,T-M_,n,.040,.085,c1,{'palpc'+L:1.},1.35,7)
    # topete: seis plumas viradas para tras, a marca da montaria atual
    for x,l in((.026,.135),(.080,.120),(.128,.095)):
        for s in(-1,1): q=p.c.raio((s*x,-.420,.53),(s*x*.8,-.02,1),0)[0]; folha(p,q-A(0,0,.008),(s*x*3.2,.62,1),(s*x*2,-1,.5),l*.86,.024,'lista' if not REAL else 'claro',PE,.16,1.04); folha(p,q+A(s*.012,.030,-.008),(s*x*3.8,1.0,1),(s*x*2,-1,.8),l*.70,.024,'lista2' if not REAL else 'crina',PE,.16)
def pelagem(p):
    R=[]; g=np.random.default_rng(4)
    # saia do abdomen: lascas grandes do lado para tras, as costas ficam limpas para o desenho
    for j,(a,l,w) in enumerate(((88,.120,.040),(112,.125,.042),(138,.110,.040))):
        for i,y in enumerate(np.linspace(.335,.745,6)):
            for s in(-1,1):
                y_=y+.030*(j%2); zc=float(np.interp(y_,[e[0] for e in AB[::-1]],[e[1] for e in AB[::-1]])); q=p.c.raio((0,y_,zc),(s*S(rad(a)),0,Co(rad(a))),0)[0]; R.append(dict(o=q,d=(s*.10,.80,-.55+.15*j),l=l,w=w,e=.016,cl=('abd2','abd','pelo')[(i+j)%3] if not REAL else ('abd2','abd','lista')[(i+j)%3],sobe=.034,cola=.8,mole=.16,pf=(.60,1.,1.02,.66,.08)))
    for j,(y,a0,l) in enumerate(((.800,0,.125),(.850,20,.115))):     # tufo de tras, em volta das fiandeiras
        for i in range(9): a=rad(a0+40*i); q=p.c.raio((0,y-.03,.568),(S(a),.55+.5*j,Co(a)),0)[0]; R.append(dict(o=q,d=(S(a)*.55,1.,Co(a)*.45-.12),l=l,w=.034,e=.015,cl=('abd2','abd','crina')[i%3],sobe=.030,cola=.55,mole=.18,pf=(.60,1.,1.02,.66,.08)))
    # juba curta entre cabeca e carapaca e barba embaixo do olho
    for i,a in enumerate((34,56,78,100)):
        for s in(-1,1): q=p.c.raio((0,-.300,.515),(s*S(rad(a)),0,Co(rad(a))),0)[0]; R.append(dict(o=q,d=(s*.35,1.,.10-.006*a),l=.110,w=.036,e=.015,cl=('claro','pelo')[i%2] if not VIO else ('lista','pelo')[i%2],sobe=.030,cola=.7,mole=.10,pf=(.60,1.,1.02,.66,.08)))
    pelos(p,R)
    for s in(-1,1):       # fiandeiras
        o=A(s*.026,.862,.548); V,F=tubo([o,o+A(s*.006,.034,-.014),o+A(s*.010,.062,-.032)],[.022,.020,.010],6); p.poe(V,F,'crina',{'abd2':1.})
# ---------------------------------------------------------------- arreio
AW={'abd':1.}
def zt(y,x=0.,off=0.): return p_.c.raio((x,y,.58),(0,0,1),off)[0]
def arreio(p):
    global p_; p_=p; zc=SELA-.155; an=[0,15,30,45,59,71,82.]; manta(p,(-.190,-.160,-.085,-.005,.065,.105,.132),an,4,cl=('manta','metal'),botoes=((-.085,50),)); sela(p,1.02,1,alto=1.25); cilha(p,-.098,.040)
    for s in(-1,1): q=lado(p,-.205,.600,s,.012); botao(p,q,p.c.normal(q[None])[0],.020)
    # redea: tira atras dos olhos, argola na quelicera, fio frouxo ate o arcao
    o=A(0,-.345,.515); d=[A(S(rad(a)),.10,Co(rad(a))) for a in np.linspace(-112,112,13)]; P,N=anel_c(p,o,d,A(0,1,0),.030,'couro',.008,0,PE)
    for i in(1,3,9,11): V,F=caixa6(P[i]+N[i]*.010,un(np.cross(N[i],(0,1,0)))*.013,A(0,.016,0),N[i]*.004); p.poe(V,F,'metal',PE)
    for s in(-1,1):
        q=P[-1] if s>0 else P[0]; L='E' if s>0 else 'D'; q=A(s*.138,-.462,.405)+FY; W={'quel'+L:1.}; V,F=tubo([q+(A(0,1,0)*S(a)+Z3*Co(a))*.020 for a in(TAU*k/8 for k in range(8))],.0062,5,1); p.poe(V,F,'metal',W); e=P[-1] if s>0 else P[0]; V,F=fita([e,(e+q)/2+A(s*.010,0,0),q+Z3*.016],[(s,0,0)]*3,[(0,1,0)]*3,.022,.006); p.poe(V,F,'couro',PE)
        R=np.array([q,(s*.205,-.445,.500),(s*.218,-.340,.610),(s*.150,-.245,.735),(s*.040,-.176,.818)]); R=curva(R,2)[0]; n=len(R); V,F=fita(R,np.tile(A(s,0,.35),(n,1)),[(0,-.3,1)]*n,.018,.006); u=np.repeat(np.linspace(0,1,n),4); p.poe(V,F,'couro',{'quel'+L:np.clip(1-u*3,0,1),'peito':1-np.clip(1-u*3,0,1)})
    # bagagem presa no abdomen: rolo, pergaminhos, cinta
    y0=.305; z0=zt(y0)[2]; rolo(p,A(0,y0,z0+.050),(1,0,0),.165,.056,'manta' if not REAL else 'sela',(-.55,.55),AW,'couro','papel')
    O=A(0,.385,.595); ds=[A(S(rad(a)),0,Co(rad(a))) for a in np.linspace(0,360,18,endpoint=False)]; anel_c(p,O,ds,A(0,1,0),.032,'couro',.009,1,AW,.002); q=p.c.raio(O,(0,0,1),.012)[0]
    for s in(-1,1):
        o=p.c.raio((0,.385,.595),(s*S(rad(74)),0,Co(rad(74))),.014)[0]; n=un(A(s,0,.28))
        if not REAL: alforje(p,o,n,.92,('couro','sela','metal'),AW)
        for k,(dy,dz) in enumerate(((.0,.0),)): rolo(p,A(s*.200,.312,z0-.030),(s*.18,1,-.06),.105,.034,'papel',(0.,),AW,'sela','pau',7)
    bagulho(p)
def cristal(p,a,d,r,l,W,cl='brilho'):
    """ponta de cristal de seis lados, com engaste"""
    d=un(d); V,F=tubo([a-d*.05,a,a+d*.014],[r*.55,r*.80,r*.55],6); p.poe(V,F,'metal',W); V,F=tubo([a+d*.008,a+d*l*.42,a+d*l],[r*.52,r,r*.05],6); p.poe(V,F,[cl if i%3 else 'iris' for i in range(len(F))],W,[1.15,.92,1.05,.85,1.1,.95]*2+[1,1])
    x=un(np.cross(d,(1,0,.1))); y=np.cross(d,x)
    for k in range(3): c=x*Co(TAU*k/3)+y*S(TAU*k/3); espinho(p,a+c*r*.6,a+c*r*.85+d*l*.50,r*.24,'metal',W,4,curva=a+c*r*1.5+d*l*.20)
def bagulho(p):
    """o que so cada chave tem"""
    a,b=A(.232,.300,.690),A(.205,-.330,.880)
    if not REAL:      # cajado ao lado da sela
        P=np.array([a,a*.66+b*.34+A(.006,0,.008),a*.33+b*.67-A(.006,0,.006),b]); V,F=tubo(P,[.016,.019,.017,.021],6); p.poe(V,F,'pau',PE); d=un(b-a); cristal(p,b,d,.050,.175,PE)
        for t in(.28,.52): c=a*(1-t)+b*t; V,F=tubo([c-d*.018,c+d*.018],.026,6); p.poe(V,F,'couro',PE)
    if ZEB:
        for s in(-1,1): q=p.c.raio((0,-.215,.52),(s*.9,0,.35),.010)[0]; pingente(p,q+A(s*.012,0,.0),PE,'manta',1.35)
    if RUI:           # folhas e frascos verdes
        for s in(-1,1):
            for j,(dx,dy,l) in enumerate(((0,.1,.105),(.25,.5,.090),(.25,-.4,.090))): q=zt(.330,s*.150,.01); folha(p,A(s*.175,.300+.02*j,q[2]+.030),(s*(.9+dx),dy,.25),(0,.1,1),l,.032,'sela',AW,.25,(1.,1.1,.92)[j])
        for s in(-1,1): q=p.c.raio((0,-.215,.52),(s*.9,0,.35),.022)[0]; V,F=tubo([q,q-Z3*.012,q-Z3*.030,q-Z3*.075,q-Z3*.088],[.012,.012,.026,.028,.016],6); p.poe(V,F,['metal']*12+['brilho']*12+['metal']*(len(F)-24),PE)
    if VIO:           # cristais que nascem nas costas e correntinha
        for x,y,h,r,dx in((0,.560,.150,.032,0),(-.070,.600,.105,.025,-.5),(.072,.590,.115,.026,.5),(.02,.660,.095,.023,.1),(-.045,.505,.085,.020,-.4)): q=zt(y,x,-.006); W=pesa(p,q); d=un(A(dx,.45,1)); V,F=tubo([q,q+d*h*.55,q+d*h],[r,r*1.05,r*.06],5); p.poe(V,F,['brilho','iris','brilho','iris','brilho']*2+['iris']*2,W,[1.3,1.,1.,.85,1.05]*2+[1,1]); V,F=tubo([q-d*.006,q+d*.018],[r*1.5,r*1.15],6); p.poe(V,F,'crina2',W)
    if REAL:
        # coroa na testa, peitoral de ouro, manta do abdomen com franja e borlas, estandarte de pluma
        o=p.c.raio((0,-.300,.50),(0,0,1),.004)[0]
        for k in range(7): a_=rad((k-3)*27); q=p.c.raio((0,-.300,.515),(S(a_),0,Co(a_)),.010)[0]; n=p.c.normal(q[None])[0]; placa(p,q,n,(0,1,.1),.036,.030,'metal','lista2',CHAPA,.014,PE); espinho(p,q+n*.010,q+n*(.115-.012*abs(k-3))+A(0,.030,0),.021,'metal',PE,5); (joia(p,q+n*.016-A(0,.020,0),un(n-A(0,.5,0)),.014 if k-3 else .020,PE,1.2,'brilho') if k%2 else None)
        n0=p.n; ys=np.linspace(.420,.640,5); an=[0,20,40,58,76.]; M=[]
        for s in(-1,1):
            R=[[p.c.raio((0,y,.600),(s*S(rad(a)),0,Co(rad(a))),.012)[0] for y in ys] for a in an]; R.append([r+A(s*.010,0,-.055-.030*(j%2)) for j,r in enumerate(R[-1])]); V,F=grade(R); F=vira(V,F,A(0,.53,.5)); p.poe(V,F,['metal' if i==4 else ('metal' if j in(0,3) and i<0 else 'sela') for i in range(5) for j in range(4)],AW,[1.04 if (i+j)%2 else .95 for i in range(5) for j in range(4)])
            for y in(ys[0],ys[-1]): r=[p.c.raio((0,y,.600),(s*S(rad(a)),0,Co(rad(a))),.012)[0] for a in an]; V,F=fita(r,[un(A(s*S(rad(a)),0,Co(rad(a)))) for a in an],[(0,1,0)]*5,.030,.008); p.poe(V,F,'metal',AW)
            for j in(0,2,4): r=A(*R[-2][j])+A(s*.016,0,-.060); pingente(p,r,AW,'sela',1.25)
            q=p.c.raio((0,.53,.600),(s*S(rad(56)),0,Co(rad(56))),.016)[0]; placa(p,q,p.c.normal(q[None])[0],(0,0,1),.048,.062,'metal','lista2',LOSANGO,.018,AW); joia(p,q+p.c.normal(q[None])[0]*.022,p.c.normal(q[None])[0],.018,AW,1.3,'brilho')
            q=lado(p,-.245,.560,s,.010); placa(p,q,(s,-.25,.30),(0,.1,1),.052,.062,'metal','lista2',ESCUDO,.020,PE,curvo=.012); joia(p,q+un(A(s,-.25,.3))*.022,(s,-.25,.3),.018,PE,1.3,'brilho')
def monta(det=1.):
    p,nf=corpo(PecasQ,VOL,int(2100*det),ondedetalhe,'/home/claude/mont6/cache_aranha'); cara(p); pelagem(p); pernas(p); arreio(p); p.fecha(); p.recorta(nf,camadas(p),.0105); return p
# ================================================================= MOVIMENTO
VEL=1.64; VP=VEL/2; D=.57; LEGS=[a+str(i) for i in(1,2,3,4) for a in 'ED']; T0={('E' if s>0 else 'D')+str(i+1):(.5*((i+(s<0))%2)+.045*(3-i))%1 for i in range(4) for s in(-1,1)}; LIFT=(.150,.120,.115,.125)
PARA=dict(E1=-.04,D1=.05,E2=.03,D2=-.03,E3=-.02,D3=.04,E4=.03,D4=-.02); _TR={}
def trilha_(ph):
    """ponta do pe: y, altura (0..1), inclinacao do tarso; no apoio anda junto com o chao"""
    A2=VP*D/2
    if ph<D: return -A2+VP*ph,0.,0.
    if 0 not in _TR:
        from scipy.interpolate import CubicSpline
        k=np.array([(0,A2,0,0),(.20,A2+.010,.52,30),(.48,-.005,1.,34),(.78,-A2-.030,.55,8),(1,-A2,0,0)],float); ld=1-D; _TR[0]=CubicSpline(k[:,0],k[:,1:],bc_type=((1,A(VP*ld,1.6,120)),(1,A(VP*ld,-2.2,-20))))
    v=_TR[0]((ph-D)/(1-D)); return v[0],max(0.,v[1]),v[2]
def gira(ax,g): a=un(ax); g=rad(g); K=A((0,-a[2],a[1]),(a[2],0,-a[0]),(-a[1],a[0],0)); M=np.eye(4); M[:3,:3]=np.eye(3)+K*S(g)+K@K*(1-Co(g)); return M
P3=lambda M,q:(M@np.r_[q,1])[:3]
def pose(f,mo):
    c=mo=='corre'; w=TAU*f; b=altura(f,mo); B={}; inf={}
    if c: pit=1.5*Co(2*w+.3); rol=1.5*S(2*w+1.2); yaw=1.6*S(2*w+.4)
    else: pit=.5*S(w); rol=0; yaw=0
    B['peito']=tr((0,0,b))@em((0,YS,SELA),rx(-pit)@ry(rol)@rz(yaw)); pv=(0,.205,.545)
    # abdomen: pesado, chega atrasado; parado, respira
    if c: ab=(4.0*S(2*w-1.3)+1.5,-3.2*S(2*w-.8)+2.2*S(w-.6)); a2=(3.2*S(2*w-2.1),-3.0*S(2*w-1.7)+2.*S(w-1.3)); k=1.
    else: ab=(1.8*S(w-.5),1.6*S(w-1.)); a2=(1.6*S(w-1.1),2.*S(w-1.5)); k=1+.016*S(w)
    B['abd']=B['peito']@em(pv,rx(ab[0])@rz(ab[1])@ry(-rol*1.3)@np.diag([k,k,k,1.])); B['abd2']=B['abd']@em((0,.520,.590),rx(a2[0])@rz(a2[1]))
    for s,L in((1,'E'),(-1,'D')):
        m=A(s,1,1); x=(1.5*S(2*w+s*.5)) if c else 3*max(0,S(w*1.+s*1.2)); B['quel'+L]=B['peito']@em(A(.060,-.400,.480)*m+FY,rx(x)@rz(s*(x*.5))); B['presa'+L]=B['quel'+L]@em(A(.063,-.500,.262)*m+FY,rx((-4+5*S(2*w+s*.4)) if c else -12*max(0,S(w+s*.6))))
        u=s*1.57; q=(8*S(2*w+u),9*S(2*w+u-.9),9*S(2*w+u-1.7)) if c else (7*S(w+u*.8),8*S(w+u*.8-.9),6*S(w+u*.8-1.6)); B['palpa'+L]=B['peito']@em(A(.1345,-.385,.445)*m+FY,rx(-q[0]*.8)@rz(s*q[0]*.4)); B['palpb'+L]=B['palpa'+L]@em(A(.2006,-.545,.535)*m+FY,rx(q[1])); B['palpc'+L]=B['palpb'+L]@em(A(.196,-.665,.420)*m+FY,rx(q[2]))
        for i,Q in enumerate(PER):
            n_=L+str(i+1); n0=Q['n']*A(1,s,1); u0=Q['u']*m
            if c: ph=(2*f-T0[n_])%1; y,z,a=trilha_(ph); x=(-.045 if i in(1,2) else -.02)*z; z*=LIFT[i]; ap=ph<D
            else: y=PARA[n_]; z=a=x=0.; ap=1; ph=0
            if not c and n_=='E1': g=max(0.,S(w)); z=.11*g; y-=.05*g; a=26*g      # parada, apalpa o chao com a pata da frente
            tp=Q['t']*m+A(s*x,y,z); ax=np.cross(Z3,u0); C_=tr(tp)@gira(ax,a)@tr(-Q['t']*m); Wn=P3(C_,Q['w']*m); H=P3(B['peito'],Q['h']*m); P,n1,falta=cadeia(H,Wn,Q['l'],Q['d0']); n1=n1*1.; R=[r*m for r in Q['P']]; n0=np.cross(un((R[4]-R[0])*A(1,1,0)),Z3)
            for k_,nm in enumerate(('femur','patela','tibia','metat')): B[nm+str(i+1)+L]=osso3(R[k_],R[k_+1],n0,P[k_],P[k_+1],n1)
            B['pata'+str(i+1)+L]=C_; h=un(P[3]-P[0]); g=(P[1]+P[2])/2-P[0]; g=g-h*(g@h); inf[n_]=dict(p=P,falta=falta,ap=ap,fase=ph,jun=(float(g[2]),float((P[3]-P[0])@un((Wn-H)*A(1,1,0))),float(P[3][2]-Wn[2])))
    B['_resp']=1.; return B,inf
G.pose=pose
def junta(inf,L): return inf['jun']       # joelho para cima, perna para fora, metatarso em pe
def ponta(p,L): a=p.M[:p.nb,p.ossos.index('pata'+L[1]+L[0])]>.99; return a&(p.V[:p.nb,2]<.004),a
FOTO=(216,.66); VISTAS=[(0,'para',g,e,l,al) for g,e,l,al in((90,4,2.9,(.02,0,.58)),(0,4,2.6,(0,0,.60)),(48,14,2.9,(0,0,.50)),(180,12,2.6,(0,0,.58)),(222,20,2.9,(0,0,.50)),(45,40,3.3,(0,0,.40)))]; VTAM=(700,500,3)
ANIM=[(f,m,45,40,2.9,(0,0,.45)) for f,m in lista()[:4]]+[(f,m,90,3,2.9,(0,0,.55)) for f,m in lista()[:4]]+[(f,m,0,40,2.7,(0,0,.45)) for f,m in lista()[4:8]]; ATAM=(520,380,4)
CABV=[(.25,'para',90,4,1.25,(.62,0,.60)),(0,'para',0,6,1.10,(0,0,.56)),(0,'para',42,20,1.25,(.40,0,.58))]
