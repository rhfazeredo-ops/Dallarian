"""AVES corredoras: AVE6=ave_marfim|ave_rubra|ave_turquesa|ave_violeta. Mesma interface do raptor6.py; base em bichoa6.py e asas6.py (Folhas).
Corredora de bico fundo: pescoco em S que segura a cabeca parada, coxa emplumada, canela de escamas com tornozelo alto, tres dedos na frente e um atras, asas dobradas que abrem na corrida e cauda de plumas com atraso.
Cada chave tem crista, cauda, pescoco e arreio proprios."""
import os
from asas6 import *
CHAVE=os.environ.get('AVE6','ave_marfim'); MAR,RUB,TUR,VIO=[CHAVE=='ave_'+k for k in('marfim','rubra','turquesa','violeta')]
TAB=dict(
 ave_marfim=dict(pelo=(240,226,196),claro=(252,244,226),crina=(250,240,216),asa=(214,192,154),asa2=(146,112,88),membr=(248,236,210),ponta=(206,150,84),face=(224,116,78),sela=(170,34,46),manta=(178,40,48),gema=(232,64,72)),
 ave_rubra=dict(pelo=(226,56,46),claro=(246,96,72),crina=(250,206,70),asa=(196,38,42),asa2=(122,24,38),membr=(250,204,72),ponta=(248,138,44),face=(250,196,110),sela=(158,98,62),manta=(112,66,48),gema=(250,206,70)),
 ave_turquesa=dict(pelo=(34,174,204),claro=(90,210,226),crina=(250,206,84),asa=(20,126,162),asa2=(16,78,116),membr=(250,204,82),ponta=(60,214,176),face=(246,226,178),sela=(130,72,50),manta=(232,104,72),gema=(44,58,142)),
 ave_violeta=dict(pelo=(154,70,200),claro=(186,112,226),crina=(236,234,246),asa=(112,44,162),asa2=(70,30,112),membr=(238,234,246),ponta=(220,150,238),face=(240,188,206),sela=(242,226,190),manta=(246,240,230),gema=(150,60,240)))
CORES=dict(pata=(230,170,72),pata2=(186,124,50),bico=(238,184,76),bico2=(190,112,42),olho=(255,200,40),pupila=(26,18,22),brilho_olho=(255,252,240),risco=(48,32,38),garra=(72,64,72),couro=(92,54,42) if not VIO else (126,82,62),metal=OURO)|TAB[CHAVE]; CORES['sela2']=esc(CORES['sela'],.74)
SELA=.897; YS=-.03; LARGO=1.10; G.SELA,G.YS,G.LARGO=SELA,YS,LARGO; K0=1.24; FOTO=(216,.66)
def altura(f,mo): return .045*S(f*TAU*2) if mo=='corre' else .010*S(f*TAU)      # a mesma do altoSela no jogo
# ---------------------------------------------------------------- juntas em descanso (y,z)
TR=G.TR=dict(qua=(.075,.765),sol=(-.105,.598),jar=(.184,.382),bol=(.064,.062)); XT=G.XT=.122; PT=(.036,0.)
G.FR=dict(omb=(0,0),cot=(0,1),joe=(0,2),bol=(0,3)); pronto()
K=G.K=Cab((-.462,1.212),7.,1.24); h3,FW,UP=K.h3,K.FW,K.UP
PESC=[(-.215,.745,.125,.150,.142),(-.325,.800,.108,.122,.116),(-.398,.895,.082,.090,.088),(-.410,1.010,.066,.070,.071),(-.446,1.130,.062,.066,.066)]
PJ=((-.238,.765),(-.418,.935),(-.440,1.140))       # base, meio e topo do pescoco
CAB=[
 K.loft([(-.112,-.014,.046,.054,.052),(-.062,.006,.070,.074,.072),(.0,.014,.078,.080,.080),(.048,.010,.070,.072,.071),(.088,.004,.056,.062,.054)],k=.014,pot=2.5,cap=.55),
 K.elip(.050,.036,.052,(.030,.054,.014),giro=-12,k=.010),K.elip(.050,.006,-.040,(.034,.054,.038),k=.014),K.elip(.080,.048,.012,(.020,.028,.018),tira=1,k=.012)]
VOL=[
 Loft([(.405,.815,.050,.062,.062),(.320,.795,.082,.100,.108),(.215,.775,.096,.140,.142),(.100,.762,.098,.170,.162),(-.020,.754,.102,.188,.172),(-.130,.750,.106,.204,.176),(-.225,.744,.114,.196,.160),(-.300,.738,.104,.160,.126),(-.350,.735,.06,.09,.08)],['garupa',(1.9,1.2,'lombo'),(3.4,1.,'peito')],k=.03,pot=2.2,cap=.5),
 Loft(PESC,['peito',(.7,1.1,'pesc1'),(1.95,1.,'pesc2'),(3.5,.7,'cabeca')],k=.035,pot=2.1,cap=.6),
 *CAB,
 Elip((.046,-.300,.690),(.060,.062,.095),{'peito':1.},giro=-8,k=.02),
 Elip((.094,.055,.720),(.072,.140,.126),{'garupa':.35,'coxa#':.65},giro=-16,k=.018),
 Loft([(.110,.785,.115,.120,.054,.092),(.026,.710,.132,.142,.068,.108),(-.050,.630,.096,.138,.066,.118),(.010,.545,.080,.106,.062,.122),(.096,.464,.058,.070,.052,XT),(.180,.392,.042,.046,.045,XT),(.152,.290,.030,.031,.032,XT),(.110,.180,.029,.031,.032,XT),(.072,.085,.037,.038,.042,XT)],['garupa',(.75,1.2,'coxa#'),(2.3,1.,'gaskin#'),(5.,.8,'metat#'),(7.4,.8,'patat#')],k=.024,pot=2.3,cap=.45),
 Elip((.122,.068,.535),(.042,.050,.086),{'gaskin#':1.},giro=30,k=.016),Elip((XT,.206,.394),(.020,.022,.030),{'metat#':1.},giro=-25,k=.014),
 Elip((XT,.054,.048),(.047,.054,.050),{'patat#':1.},k=.022)]
YC,ZC=K.HC
def ondedetalhe(P):
    if P is None: return 0
    cab=sm((YC+.12-P[:,1])/.06)*sm((P[:,2]-(ZC-.20))/.05); pe_=sm((.38-P[:,2])/.08); return np.maximum(cab*.97,pe_*.5)
# ---------------------------------------------------------------- cores na malha
def camadas(p):
    cb=K.abx; ax=lambda P:np.abs(P[:,0]); ang_=lambda P,x0,y0:np.arctan2(P[:,0]-np.sign(P[:,0])*x0,P[:,1]-y0)/TAU
    def ventre(P): return np.where((P[:,2]<.62)&(ax(P)<.16)&(P[:,2]>.50),.600+.020*serra(P[:,1]*14)-P[:,2],-1)
    def canela(P): return .425+.030*serra(ang_(P,XT,.14)*6)-P[:,2]
    def rosto(P):      # pele nua em volta do olho, termina em gota para tras
        a,b,x=cb(P); r=np.sqrt(((a-.042)/1.25)**2+((b-.006)/1.)**2); ca=np.where(a<.02,.046*np.clip(1-(.02-a)/.085,0,1)-np.abs(b-.002+.25*(a-.02)),.050-r); return np.where(x>.028,ca,-1)
    lac=[(np.array([noface(p,(0,.0,.0),(x*s,a,b))[0] for x,a,b in((.070,.078,.006),(.066,.050,-.008),(.076,.018,-.004))]),A(.009,.007,.0)*K.HK) for s in(-1,1)]
    return [('claro',ventre,None),('pata',canela,None),('face',rosto,None),('risco',lambda P:risca(P,lac),None),('garra',lambda P:.005-P[:,2],None)]
# ---------------------------------------------------------------- plumas que ondulam
class Plumas(Folhas):
    """como Folhas, com penas compridas (p), de olho na ponta (o), de raquete (r) e uma onda que corre pela haste"""
    ST=Folhas.ST|{'p':((0,.28),(.16,.68),(.36,.95),(.58,1.05),(.80,1.02),(.93,.74)),'o':((0,.20),(.30,.34),(.54,.50),(.66,1.02),(.80,1.28),(.93,.84)),'r':((0,.34),(.45,.24),(.66,.30),(.76,1.),(.90,.96)),'s':((0,.30),(.30,.85),(.62,1.),(.86,.66))}
    def pontos(s,L):
        o=[]
        for Kk,q in zip(s.K,L):
            b,d,n,l,w,h,arc=q[:7]; on,fa=q[7:9] if len(q)>7 else (0.,0.); la=q[9] if len(q)>9 else 0.; d=un(d); n=un(n-d*(n@d)); sd=np.cross(d,n); t=Kk[:,:1]; o.append(b+d*l*t+sd*(w*Kk[:,1:2]+la*l*t*t)+n*(h*Kk[:,2:3]+l*(arc*t*t+on*t*np.sin(4.*t-fa))))
        return np.vstack(o)
# ---------------------------------------------------------------- cabeca
def bico_(p):
    cu=[(.060,.056),(.100,.066),(.142,.062),(.184,.042),(.216,.002),(.223,-.070)]; to=[(.048,-.036),(.098,-.032),(.146,-.035),(.186,-.041),(.207,-.053),(.219,-.082)]; w=[.053,.045,.037,.029,.018,.0025]; R=[]
    for (a,b),(a2,b2),x in zip(cu,to,w): m=lambda t:(a+(a2-a)*t,b+(b2-b)*t); R.append([h3(q*x,*m(t)) for q,t in((0,0),(.44,.08),(.94,.42),(.92,1.),(.35,1.04),(-.35,1.04),(-.92,1.),(-.94,.42),(-.44,.08))])
    V,F=grade(R,1); F=vira(V,F,h3(0,.14,.0)); p.poe(V,F,['bico2' if i<9 or i>=36 else 'bico' for i in range(len(F))],K1,[(1.06,1.,.92,.76,.7,.76,.92,1.,1.06)[i%9] for i in range(len(F))])
    R=[[h3(q*x,a,b0+(b1-b0)*t) for q,t in((-.9,0),(.9,0),(.8,.6),(.3,1),(-.3,1),(-.8,.6))] for a,b0,b1,x in((.036,-.038,-.082,.046),(.094,-.036,-.078,.038),(.146,-.040,-.070,.028),(.188,-.046,-.060,.012))]; V,F=grade(R,1); F.append(tuple(range(18,24))); p.poe(V,vira(V,F,h3(0,.10,-.05)),['bico']*12+['bico2']*7,{'mandib':1.},.88)
    for s in(-1,1):
        q=[h3(s*x,a,b)+A(s*.004,0,0) for x,a,b in((.0435,.094,.030),(.0410,.114,.036),(.0395,.120,.026),(.0425,.102,.020))]; p.poe(q,[(0,1,2,3),(3,2,1,0)],'risco',K1)
        V=[]; [V.extend([v+A(s*.0035,0,.0045),v+A(s*.0035,0,-.0050)]) for v in(h3(s*x,a,b) for x,a,b in((.050,.050,-.037),(.0415,.098,-.033),(.034,.146,-.036),(.026,.186,-.042)))]; F=[(2*i,2*i+1,2*i+3,2*i+2) for i in range(3)]; p.poe(V,F+[f[::-1] for f in F],'risco',K1)
PF_=(.62,1.02,1.08,.84,.12)
def cabeca(p):
    bico_(p); cr=dict(ave_marfim=('claro','crina','pelo'),ave_rubra=('pelo','claro','pelo'),ave_turquesa=('pelo','claro','asa'),ave_violeta=('pelo','asa','claro'))[CHAVE]
    for s in(-1,1):
        olho(p,s,.080,.044,.010,1.62,-.16,cr[0],lado_=.90,fr=.46)
        for j,(a,b,l) in enumerate(((.082,.044,.120),(.046,.058,.125),(.008,.064,.115))): q,n=noface(p,(0,0,0),(s*.060,a,b),-.004); folha(p,q,-FW+UP*(.12+.12*j)+A(s*.20,0,0),n,l*K.HK,.019*K.HK,cr[j%2],K1,.10,1.)
    R=[]      # touca de penas da testa para a nuca; o rosto fica nu
    for r_,(a,m,am,l) in enumerate(((-.090,11,125,.120),(-.050,11,118,.110),(-.012,9,112,.090),(.030,5,38,.085))):
        for i in range(m):
            g_=-am+2*am*(i+.5*(r_%2)*(i<m-1))/(m-1); ag=abs(g_)
            if 48<ag<100 and r_==2: continue
            q,n=noface(p,(0,a,.0),(S(rad(g_))*.13,a,Co(rad(g_))*.12)); R.append(dict(o=q,d=-FW-UP*.30*sm((ag-60)/50),l=l*K.HK,w=.027*K.HK,cl=cr[(i+r_)%3],sobe=.013,cola=.9,mole=.05,e=.010,pf=PF_,W=K1))
    for s in(-1,1):       # bochecha: penas curtas que fecham embaixo do olho
        for j,(a,b) in enumerate(((.030,-.056),(.0,-.052),(-.030,-.044))): q,n=noface(p,(0,a,0),(s*.09,a,b)); R.append(dict(o=q,d=-FW-UP*.7,l=.085*K.HK,w=.024*K.HK,cl=cr[j%2],sobe=.014,cola=.8,mole=.05,e=.010,pf=PF_,W=K1))
    pelos(p,R); crista(p)
def crista(p):
    """penas da nuca: (x, a, b, elevacao, lado, comprimento, largura, tipo, cores, arco)"""
    N=[]
    if MAR:    # leque largo de cacatua: duas fileiras
        for r_,(m,l0,w,e0) in enumerate(((7,.34,.040,78),(6,.27,.038,48),(5,.20,.034,22))):
            for k in range(m): u=(k-(m-1)/2)/((m-1)/2); N.append((u*.030,.010-.040*r_,.066-.012*r_,e0-abs(u)*10,u*40,l0*(1-.14*abs(u)),w,'g',('crina','crina','asa','ponta') if k%2==0 else ('claro','claro','claro','ponta'),.30))
    if RUB:    # labareda deitada para tras: vermelho, laranja e ponta de ouro
        for r_,(m,l0,w,e0) in enumerate(((3,.40,.042,50),(5,.42,.042,32),(6,.35,.038,12),(5,.27,.034,-10))):
            for k in range(m): u=(k-(m-1)/2)/((m-1)/2); N.append((u*.036,.040-.034*r_,.070-.012*r_,e0-abs(u)*8,u*26,l0*(1-.20*abs(u)),w,'p',('asa','pelo','pelo','claro','ponta','crina') if (k+r_)%2==0 else ('pelo','claro','ponta','ponta','crina','crina'),.20))
    if TUR:    # capacete de osso na testa e coroa de raquetes
        R=[]
        for a,b,h,w in((.150,.062,.016,.012),(.104,.060,.058,.024),(.046,.060,.100,.033),(-.016,.056,.120,.034),(-.066,.050,.096,.024),(-.100,.040,.050,.010)): R.append([h3(x*w,a-.16*t*h*3*(t>.5),b+h*t) for x,t in((-1.,0),(-.86,.55),(-.30,1.),(.30,1.),(.86,.55),(1.,0))])
        V,F=grade(R); F+=[tuple(range(6)),tuple(range(30,36))]; p.poe(V,vira(V,F,h3(0,.02,.05)),['bico2' if i<5 else 'crina' if i<15 else 'bico' for i in range(len(F))],K1,[(.90,1.04,1.08,1.0,.90)[i%5] for i in range(len(F))])
        for r_,(m,l0,e0) in enumerate(((5,.33,56),(6,.30,30),(5,.22,8))):
            for k in range(m): u=(k-(m-1)/2)/((m-1)/2); N.append((u*.040,-.062-.018*r_,.060-.022*r_,e0-abs(u)*8,u*44,l0*(1-.10*abs(u)),.032 if r_<2 else .028,'r' if r_<2 else 'g',('asa','asa','claro','crina','crina') if r_<2 else ('pelo','pelo','claro','claro'),.14))
    if VIO:    # topete branco curto e duas fitas compridas que correm pelo pescoco
        for r_,(m,l0,w,e0) in enumerate(((5,.22,.034,46),(6,.24,.034,18),(5,.20,.032,-8))):
            for k in range(m): u=(k-(m-1)/2)/((m-1)/2); N.append((u*.040,.020-.046*r_,.068-.014*r_,e0-abs(u)*8,u*34,l0*(1-.12*abs(u)),w,'g',('crina','crina','membr','ponta') if (k+r_)%2==0 else ('claro','claro','ponta','ponta'),.26))
        for s in(-1,1):
            for j,(l,e) in enumerate(((.46,-4),(.36,-20))): N.append((s*.046,-.070-.01*j,.030-.02*j,e,s*(13+7*j),l,.036,'p',('crina','crina','membr','membr','ponta','ponta'),.34))
    G_=Plumas(p); [G_.nova(t,c,(1.,.94)[i%2]) for i,(_,_,_,_,_,_,_,t,c,_) in enumerate(N)]
    def fn(B,f,mo):
        M=B['cabeca'] if B else np.eye(4); R=M[:3,:3]; w=TAU*f; c=mo=='corre'; o=[]
        for i,(x,a,b,e,z,l,wd,t,_,ar) in enumerate(N):
            lon=l/.35; e_=e+((-9*lon+5*lon*S(2*w-1.1-.9*lon)) if c else 2.*S(w-.8-.4*i%1)); z_=z*(.86 if c else 1.)+(4*lon*S(w-TAU*.375-.8) if c else 1.5*S(w-.5)); d=-FW*Co(rad(e_))*Co(rad(z_))+A(S(rad(z_))*Co(rad(e_)*.6),0,0)+UP*S(rad(e_)); n=UP*Co(rad(e_))+FW*S(rad(e_)); o.append((P3(M,h3(x,a,b)),R@d,R@n,l,wd,.011,-ar*(.55 if c and l>.3 else 1.),.045*lon*(1 if c else .25),2*w-.4 if c else w))
        return o
    G_.poe(fn,K1)
# ---------------------------------------------------------------- pes
def pes(p):
    """tres dedos na frente e um atras: juntas, escudos de escama e garra curva; placas na canela"""
    for s in(-1,1):
        L='E' if s>0 else 'D'; W={'dedot'+L:1.}
        for j,(ab,l,dx,r,W_) in enumerate(((-.46,.128,-.022,.0235,W),(0.,.168,.0,.0265,W),(.50,.136,.022,.0240,W),(2.85,.078,-.004,.0205,{'patat'+L:1.}))):
            o=A(s*(XT+dx),PT[0]+(.004 if j<3 else .040),0); D=A(s*S(ab),-Co(ab),0); T=A(D[1],-D[0],0); al=r*2.05; R=[]
            for t,h,w in((-.20,.96,.92),(.14,1.,1.10),(.36,.72,.88),(.60,.84,1.04),(.84,.58,.80),(1.0,.42,.58)): R.append([o+D*l*t+T*r*w*x+A(0,0,z*al) for x,z in((-.85,.0),(-1.05,h*.45),(-.50,h),(.50,h),(1.05,h*.45),(.85,.0))])
            V,F=grade(R,1); F+=[tuple(range(30,36)),tuple(range(6))]; p.poe(V,vira(V,F,np.array(R).mean((0,1))),['pata2' if (i//6) in(0,2) and i%6 in(1,2,3) else 'pata' for i in range(30)]+['pata']*2,W_,[1.03]*32); e=o+D*l*.90+A(0,0,al*.40); espinho(p,e,e+D*.084-A(0,0,al*.40-.003),.0185,'garra',W_,6,curva=e+D*.060+A(0,0,.026),ponta=.06)
        for i in range(7):     # escudos da canela
            u=i/6; z=.335-.245*u; y=np.interp(z,[.085,.18,.29,.392],[.072,.110,.152,.180]); q=p.c.raio(A(s*XT,y,z),(0,-1,.25),0,mx=.12)[0]; escama(p,q,A(0,-1,.25),(0,.25,-1),.050,.068,.012,('pata','pata2')[i%2],{'metat'+L:1.} if i<6 else {'patat'+L:1.})
        q=gruda(p,A(s*XT,.226,.392)); espinho(p,q-A(0,.01,0),q+A(0,.050,.020),.017,'pata2',{'metat'+L:1.},5)
        for i in range(3): q=gruda(p,A(s*(XT+.03),.178-.026*i,.360-.060*i)); escama(p,q,A(s,0,.1),(0,.25,-1),.046,.036,.008,'pata2',{'metat'+L:1.})
# ---------------------------------------------------------------- plumagem do corpo
def plumagem(p):
    g=np.random.default_rng(7); R=[]; N=VOL[1]
    cs=dict(ave_marfim=(('claro','pelo','asa'),('claro','pelo','claro'),('pelo','claro','claro'),('claro','crina','pelo'),('claro','pelo','claro')),
            ave_rubra=(('pelo','claro','pelo'),('asa','pelo','ponta'),('ponta','crina','pelo'),('crina','ponta','crina'),('pelo','ponta','claro')),
            ave_turquesa=(('claro','pelo','claro'),('pelo','claro','ponta'),('membr','claro','membr'),('pelo','asa','pelo'),('asa','pelo','claro')),
            ave_violeta=(('claro','pelo','claro'),('crina','membr','crina'),('pelo','claro','pelo'),('asa','pelo','pelo'),('pelo','asa','claro')))[CHAVE]
    LN=[(.15,160,15,.165,.037,.020,0),(.66,164,16,.170,.036,.024,0),(1.16,168,15,.160,.034,.028,1),(1.66,168,14,.150,.031,.028,2),(2.14,168,13,.140,.029,.028,2),(2.62,168,12,.130,.027,.030,3),(3.08,168,11,.120,.025,.030,3),(3.50,166,10,.105,.024,.030,4)]
    for c,(t,am,m,l,w,so,ci) in enumerate(LN):
        k=1.
        if VIO and c==2: l,w,so,k=.215,.042,.085,.55       # gola branca aberta
        if RUB and c in(3,4,5): l*=1.28; w*=.90            # penas de ouro compridas no pescoco
        for i in range(m):
            a=-am+2*am*(i+.5*(c%2)*(i<m-1))/(m-1)+(g.random()-.5)*4; s=1 if a>=0 else -1; aa=abs(a); q,n,D=anelp(p,N,t,aa,s); baixo=sm((aa-80)/50); li=(-.175-q[1])/.78 if aa<62 else 9.
            if li<.05: continue
            R.append(dict(o=q,d=-D*(1-.30*baixo)+A(0,.04,-1)*(.25*sm(aa/60)+.45*baixo),l=min(li,l)*(1+.14*(g.random()-.5)),w=w,cl=cs[ci][(i+c)%3],sobe=so*(1+.5*baixo),cola=k*(1-.25*baixo),mole=.13,e=.012,pf=PF_))
    for r_,(z0,n,l) in enumerate(((.580,5,.120),(.640,7,.135),(.705,9,.145),(.765,9,.140))):      # peito
        for i in range(n): u=(i-(n-1)/2)/((n-1)/2); q=p.c.raio((0,-.24,z0),(u*1.15,-1,0),0,mx=.34)[0]; R.append(dict(o=q,d=(u*.18,.16,-1),l=l*(1-.10*abs(u)),w=.040,cl=cs[0][(i+r_)%3],sobe=.020,cola=.78,mole=.10,e=.012,pf=PF_))
    cx=dict(ave_marfim=('pelo','claro','asa'),ave_rubra=('pelo','asa','claro'),ave_turquesa=('pelo','claro','asa'),ave_violeta=('pelo','asa','claro'))[CHAVE]; bar=dict(ave_marfim=('ponta','asa'),ave_rubra=('crina','ponta'),ave_turquesa=('crina','claro'),ave_violeta=('crina','membr'))[CHAVE]
    for s in(-1,1):      # calcao: da coxa ate o tornozelo, a barra com outra cor
        for r_,(z,n,l) in enumerate(((.452,8,.085),(.500,9,.095),(.552,9,.105),(.608,8,.115),(.664,7,.120),(.716,6,.120))):
            y0=np.interp(z,[.452,.50,.552,.608,.664,.716],[.108,.058,.012,-.028,-.005,.030])
            for i in range(n):
                a=(360*(i+.5*(r_%2))/n) if r_<2 else (-85+185*(i+.3*(r_%2))/(n-1)); d=A(s*Co(rad(a)),S(rad(a)),0); q=p.c.raio(A(s*(XT+.002),y0,z),d,0,mx=.2)[0]
                if q[0]*s<.030: continue
                inc=np.interp(z,[.43,.54,.60,.72],[.62,.66,.20,-.35]); R.append(dict(o=q,d=(d[0]*.10,inc+d[1]*.08,-1),l=l,w=.034,cl=bar[i%2] if r_==0 else cx[(i+r_)%3],sobe=.014+.010*(r_==0),cola=.88,mole=.10,e=.011,pf=PF_))
        if RUB or VIO:     # tornozeleira de plumas
            for k in range(8): a=TAU*(k+.5)/8; q=gruda(p,A(s*XT+S(a)*.034,.172+Co(a)*.036,.378)); R.append(dict(o=q,d=(S(a)*.55,Co(a)*.5-.15,-1),l=.095+.02*Co(a),w=.024,cl=bar[k%2],sobe=.030,cola=.30,mole=.18,e=.011,W={'metat'+('E' if s>0 else 'D'):1.}))
    for r_,(y,n,am,l) in enumerate(((.205,9,112,.125),(.262,9,120,.130),(.318,8,128,.130),(.365,7,140,.125))):      # garupa
        for i in range(n): a=-am+2*am*(i+.5*(r_%2)*(i<n-1))/(n-1); q=p.c.raio((0,y,.785),(S(rad(a)),0,Co(rad(a))),0)[0]; R.append(dict(o=q,d=(0,1,-.10),l=l,w=.040,cl=cx[(i+r_)%3],sobe=.016,cola=.9,mole=.08,e=.012,pf=PF_))
    for r_,(y,n) in enumerate(((.20,5),(.27,5),(.33,4))):       # penugem de baixo da cauda
        for i in range(n): u=(i-(n-1)/2)/((n-1)/2); q=p.c.raio((0,y,.77),(u*.7,0,-1),0)[0]; R.append(dict(o=q,d=(u*.2,1,-.35),l=.135,w=.038,cl=('claro','pelo')[(i+r_)%2],sobe=.030,cola=.6,mole=.14,e=.012,pf=PF_))
    pelos(p,R)
# ---------------------------------------------------------------- asas dobradas que abrem na corrida
def asas(p):
    C_=dict(ave_marfim=dict(prim=[['asa','asa','asa','asa2'],['membr','asa','asa','asa2']],sec=[['asa','asa','asa','ponta'],['membr','asa','asa','ponta']],cob=[['membr','membr','ponta']],med=[['claro','claro','asa']],peq=[['claro']*3,['pelo']*3]),
            ave_rubra=dict(prim=[['asa2','asa2','asa2','asa2'],['asa','asa','asa2','asa2']],sec=[['asa','asa','asa','ponta']],cob=[['ponta','ponta','membr']],med=[['pelo','pelo','asa'],['pelo']*3],peq=[['pelo']*3,['claro']*3]),
            ave_turquesa=dict(prim=[['asa2']*4],sec=[['asa','asa','asa','ponta'],['asa','asa','asa2','ponta']],cob=[['pelo','pelo','membr']],med=[['claro','claro','asa'],['pelo','pelo','asa']],peq=[['pelo']*3,['asa']*3]),
            ave_violeta=dict(prim=[['asa2','asa2','asa2','ponta']],sec=[['asa','asa','asa','membr']],cob=[['claro','claro','membr']],med=[['pelo','pelo','asa']],peq=[['pelo']*3,['claro']*3]))[CHAVE]
    p._ro={-1:0.,1:0.}
    for s in(-1,1): asa_(p,s,C_)
def asa_(p,s,cor,top=.778,alt=.245,y0=-.300,off=.016,yq=.32):
    """escudo de coberteiras no ombro, secundarias e primarias em leque; cada camada abre um pouco depois da de cima"""
    G_=Plumas(p); L=[]; c=p.c; t,h=top,alt
    X_=np.linspace(0,.34,69)
    def fora(y,z): P=np.c_[X_,np.full(69,y),np.full(69,z)]; i=np.where(c.campo(P)<0)[0]; return X_[i[-1]] if len(i) else .10
    def xb(y,z,o): y=min(y,yq); return A(s*(max(fora(y_,z_) for z_ in(z,z-.03) for y_ in(y-.05,y))+o),y,z)
    def linha(n,yr,yc,zt,zb,l,lt,zf,w,cam,cls,tipo,at,j=0):
        for i in range(n):
            v=i/max(n-1,1); yy=yr+yc*(2*v-1)**2; z=zt+(zb-zt)*v; le=l+(lt-l)*v; a=xb(yy,z,off+cam); zp=zf(v); x_=xb(yy+le,min(z,zp),off+cam+.004); b=A(x_[0],yy+le,zp); G_.nova(tipo,cls[(i+j)%len(cls)],(1.,.93)[i%2]); L.append((a,un(b-a),float(np.linalg.norm(b-a)),w,cam,v,at))
    linha(8,y0+.290,.015,t-.30*h,t-.78*h,.62,.40,lambda v:t+.10*h-1.05*h*v,.038,.000,cor['prim'],'q',1.)
    linha(9,y0+.195,.020,t-.02*h,t-.88*h,.48,.33,lambda v:t+.06*h-.98*h*v,.042,.010,cor['sec'],'g',.7)
    linha(9,y0+.128,.030,t+.00*h,t-.93*h,.29,.23,lambda v:t+.0*h-.98*h*v,.038,.034,cor['cob'],'c',.45)
    linha(8,y0+.075,.030,t+.01*h,t-.96*h,.20,.17,lambda v:t+.0*h-1.0*h*v,.037,.050,cor['med'],'c',.25,1)
    linha(7,y0+.030,.030,t+.00*h,t-.96*h,.135,.12,lambda v:t-.01*h-.99*h*v,.036,.060,cor['peq'],'c',.1)
    linha(6,y0-.005,.030,t-.05*h,t-.88*h,.105,.10,lambda v:t-.07*h-.86*h*v,.034,.062,cor['peq'],'c',0.,1)
    guarda={}
    def folga(corre):
        if corre not in guarda:
            from scipy.spatial import cKDTree
            m=np.where(p.M[:p.nm,[j for j,k in enumerate(p.ossos) if k[:-1] in('coxa','gaskin')]].sum(1)>.25)[0]; m=m[p.V[m,0]*s>0]; th=0.; H=np.c_[p.V[m],np.ones(len(m))]
            for f in([i/16 for i in range(16)] if corre else (0.,.25,.75)):
                B,_=pose(f,'corre' if corre else 'para'); X=sum(p.M[m,j:j+1]*(H@B[k][:3].T) for j,k in enumerate(p.ossos)); T=cKDTree(X[:,1:3]); M=B['peito']
                for q,d,l,wd,cam,v,at in L:
                    for t_ in(.3,.5,.7,.9,1.):
                        r=P3(M,q+d*l*t_); hh=T.query_ball_point(r[1:3],.035); dy=q[1]+d[1]*l*t_-y0
                        if hh and dy>.15: th=max(th,math.atan2(np.abs(X[hh,0]).max()+.014-abs(r[0]),dy))
            guarda[corre]=th; print('folga da asa',corre,round(math.degrees(th),1))
        return guarda[corre]
    def fn(B,f,mo):
        M=B['peito'] if B else np.eye(4); w=TAU*f; g_=mo=='corre'; o=[]; pv=A(0,y0,0); abre_=(8.5+5.0*S(2*w-1.)) if g_ else 1.+.6*S(w) if B else 0.; base=rad(abre_)
        if B is not None: base=max(base,folga(g_)+(rad(2.+2.*S(2*w-1.)) if g_ else 0))
        p._ro[s]=base
        for q,d,l,wd,cam,v,at in L:
            ex=(rad(3.5*at)+rad(3.5*at)*S(2*w-1.-1.3*at)) if g_ else rad(.5*at)*S(w-at) if B else 0.; ro=-s*(base+max(0,ex)); co,si=Co(ro),S(ro); q=q-pv; q=A(q[0]*co-q[1]*si,q[0]*si+q[1]*co,q[2])+pv
            if g_: cai=rad((2.5+6.*S(2*w-1.4-at))*at*(.3+.7*v)); d=un(A(d[0],d[1],d[2]-S(cai)))       # o leque abre para baixo e fecha
            d=A(d[0]*co-d[1]*si,d[0]*si+d[1]*co,d[2]); n=A(s,0,.26+.25*(1-v)); ar=-.03+((.06*S(2*w-1.9-2*l)) if g_ else .008*S(w-1)); o.append((P3(M,q),M[:3,:3]@d,M[:3,:3]@n,l,wd,.010,ar))
        return o
    G_.poe(fn,{'peito':1.})
# ---------------------------------------------------------------- cauda
def cauda_(p):
    """N = (u -1..1 no leque, x da raiz, fileira, elevacao, comprimento, largura, tipo, cores, arco, curva de lado)"""
    N=[]; LQ=38
    if MAR:       # leque alto de tres fileiras, barra parda e ponta dourada
        for r_,(m,l,w,e,cl) in enumerate(((9,.60,.050,30,(('membr','membr','claro','asa','asa','ponta'),('claro','claro','asa','asa','asa2','ponta'))),(8,.52,.050,14,(('claro','claro','membr','asa','ponta','ponta'),('asa','asa','asa','asa2','asa2','ponta'))),(6,.36,.046,38,(('claro','claro','claro','claro','asa','asa'),)))):
            for k in range(m): u=(k-(m-1)/2)/((m-1)/2); N.append((u*(1.,1.1,.7)[r_],.046,r_,e-17*abs(u)**1.5,l*(1-.14*abs(u)),w*1.18,'p',cl[k%len(cl)],(-.20,-.20,-.30)[r_],0.))
    if RUB:       # foices de galo: sobem e caem, duas bem compridas
        LQ=30
        for r_,(m,l,w,e,ar) in enumerate(((7,.64,.052,52,-.62),(8,.58,.052,34,-.46),(7,.48,.050,14,-.28),(5,.30,.046,46,-.35))):
            for k in range(m): u=(k-(m-1)/2)/((m-1)/2); lo=1.20 if r_==0 and k in(2,4) else 1.; N.append((u*(.8,1.,1.1,.7)[r_],.042,r_,e-8*abs(u),l*lo*(1-.14*abs(u)),w,'p',((('pelo','claro','ponta','ponta','crina','crina'),('asa','pelo','pelo','claro','ponta','crina')),(('asa','asa','pelo','pelo','ponta','ponta'),('asa2','asa','asa','asa','pelo','crina')),(('asa2','asa2','asa','asa','pelo','ponta'),),(('pelo','pelo','claro','claro','ponta','ponta'),))[r_][k%(2 if r_<2 else 1)],ar,u*.10))
    if TUR:       # manto comprido com olho na ponta de cada pluma
        LQ=34
        for r_,(m,l,w,e) in enumerate(((8,.76,.046,15),(7,.60,.044,23),(6,.44,.038,31),(7,.30,.042,37))):
            for k in range(m): u=(k-(m-1)/2)/((m-1)/2); N.append((u*(1.,.95,.8,.9)[r_],.044,r_,e-9*abs(u),l*(1-.16*abs(u)),w,'o' if r_<3 else 'p',(('asa','asa','pelo','ponta','gema','ponta'),('asa2','asa','pelo','crina','gema','crina'),('asa','pelo','claro','claro','asa2','claro'))[r_] if r_<3 else ('pelo','pelo','claro','claro','asa','asa'),-.20,0.))
    if VIO:       # lira: duas plumas brancas que abrem para fora, leque roxo no meio
        LQ=34
        for s in(-1,1):
            for j,(l,e,u,cu) in enumerate(((.74,31,.34,.22),(.60,24,.66,.20))): N.append((s*u,.046,0,e,l,.064,'p',('crina','crina','membr','membr','crina','ponta'),-.34,-s*cu if 0 else s*cu))
        for r_,(m,l,w,e) in enumerate(((7,.56,.052,26),(8,.48,.054,10),(6,.32,.048,36))):
            for k in range(m): u=(k-(m-1)/2)/((m-1)/2); N.append((u*(.8,1.1,.8)[r_],.044,r_+1,e-9*abs(u),l*(1-.14*abs(u)),w,'p',(('asa','pelo','pelo','claro','ponta','membr') if k%2==0 else ('asa2','asa','asa','pelo','claro','membr')) if r_<2 else ('crina','crina','membr','membr','ponta','ponta'),-.20,0.))
    G_=Plumas(p); [G_.nova(q[6],q[7],(1.,.93)[i%2]) for i,q in enumerate(N)]
    def fn(B,f,mo):
        M=B['garupa'] if B else np.eye(4); w=TAU*f; c=mo=='corre'; fi=w-TAU*.375; R=M[:3,:3]@np.diag([1/LARGO if B else 1,1,1]); o=[]
        for i,(u,x0,r_,e,l,wd,_,_,ar,cu) in enumerate(N):
            at=1.3*l+.25*r_; el=e+((-7-8*S(2*w-.9-at)) if c else 1.8*S(w-.6-at)); lq=LQ*((.80+.10*S(2*w-1.6-at)) if c else 1.+.03*S(w-1.)); az=u*lq+(-7*S(fi-.5-at) if c else 2.2*S(w-.3-at)); a,e_=rad(az),rad(el); d=A(S(a)*Co(e_),Co(a)*Co(e_),S(e_)); n=un(A(-S(a)*S(e_)*.6-S(a)*.12,-S(e_),Co(e_))); z0=(.030,.018,.006,.034)[r_]
            o.append((P3(M,A(u*x0,.385-.012*(r_==3),.815+z0-.014*abs(u))),R@d,R@n,l,wd,.012,ar*(.62 if c else 1.),(.055 if c else .012)*(l/.6),(2*w if c else w)-.8-.3*r_,cu+(-.07*S(fi-1.-at) if c else .02*S(w-1.))*np.sign(Co(0))))
        return o
    G_.poe(fn,{'garupa':1.})
# ---------------------------------------------------------------- arreio
def redea_(p):
    vo=np.linspace(-126,126,13); Rr=[noface(p,(0,-.024,0),(S(rad(a))*.14,-.024,Co(rad(a))*.13),.013) for a in vo]; V,F=fita([r[0] for r in Rr],[r[1] for r in Rr],[FW]*13,.024,.010); p.poe(V,F,'couro' if not MAR else 'metal',K1)
    if MAR: q,n=noface(p,(0,-.0,0),(0,.040,.12),.008); placa(p,q,n,-FW,.040,.050,'metal','metal',ESCUDO,.014,K1,.80,curvo=.012); joia(p,q+n*.012,n,.017,K1,1.3)
    if VIO:    # testeira de metal que desce pela raiz do bico
        q,n=noface(p,(0,.03,0),(0,.046,.10),.010); placa(p,q,n,-FW,.046,.064,'sela','metal',ESCUDO,.016,K1,.78,curvo=.016); joia(p,q+n*.014,n,.022,K1,1.3)
    for s in(-1,1):
        P=[noface(p,(0,a,b),(s*.2,a,b),.012) for a,b in((.054,-.052),(.018,-.060),(-.020,-.056))]; V,F=fita([r[0] for r in P],[r[1] for r in P],[UP]*3,.018,.007); p.poe(V,F,'couro',K1); q,nn=P[0]; V,F=tubo([q+nn*.006+(FW*S(a)+UP*Co(a))*.019 for a in(TAU*k/8 for k in range(8))],.0060,4,1); p.poe(V,F,'metal',K1); botao(p,P[2][0]+nn*.008,P[2][1],.018,'metal',K1)
        DZ=SELA-.765; Q=[q+A(s*.008,.012,-.004)]+[p.c.raio((0,y,z),(s,0,0),o,mx=.5)[0] for y,z,o in((-.425,1.075,.036),(-.395,.985,.046),(-.330,.930,.050))]+[A(s*.080,-.225,.835+DZ),A(s*.030,-.166,.850+DZ)]; n=6; u=np.repeat(np.linspace(0,1,n),4); w0=np.clip(1-u*2.2,0,1); wp=np.clip((u-.45)/.45,0,1); wn=1-w0-wp; V,F=fita(Q,[A(s,0,.15)]*n,[(0,-.3,1)]*n,.017,.005); p.poe(V,F,'couro',{'cabeca':w0,'pesc2':wn*.6,'pesc1':wn*.4,'peito':wp})
def coleira(p,larg,cl,chapas,off=.034):
    """tira em volta do pe do pescoco, por cima das penas"""
    o=A(0,-.262,.775); up=un(A(0,.50,.86)); fr=un(A(0,-.86,.50)); U=np.linspace(-1,1,17); P=[];N=[]
    for u in U: a=rad(168*u); d=A(S(a),0,0)+(up*Co(a)); P.append(p.c.raio(o,d,off,mx=.45)[0]); N.append(un(d))
    P=np.array(P); ps={'peito':1.}; V,F=fita(P,N,[fr]*17,larg,.010); p.poe(V,vira(V,F,o),cl,ps)
    for i in chapas: t=un(np.cross(N[i],fr)); V,F=caixa6(P[i]+N[i]*.012,t*.017,fr*larg*.58,N[i]*.005); p.poe(V,F,'metal',ps)
    return P,N,fr,ps
def medalha(p,z=.700,off=.046): q=p.c.raio((0,-.24,z),(0,-1,0),off,mx=.36)[0]; return q,A(0,-1,.12)
def estribos(p):
    """loro por fora da asa: acompanha a abertura dela"""
    zc=SELA-.155
    for s in(-1,1):
        T=[p.c.raio((0,y,zc),(s*S(rad(a)),0,Co(rad(a))),.030)[0] for y,a in((-.045,38),(-.046,56))]; x1=p.c.raio((0,-.05,.70),(s,0,0),.0)[0][0]; T+=[A(x1+s*.074,-.048,.740),A(x1+s*.084,-.050,.650),A(x1+s*.084,-.052,.590)]
        Q,F1=fita(T,[un(A(s,0,1)),un(A(s,0,.6)),(s,0,0),(s,0,0),(s,0,0)],[(0,1,0)]*5,.026,.007); e=T[-1]; Rr=[e+A(s*.004,y,zz) for y,zz in((0,.004),(-.032,-.024),(-.038,-.066),(.0,-.072),(.038,-.066),(.032,-.024))]; V2,F2=tubo(Rr,.0090,5,1); V3,F3=caixa6(e+A(s*.004,0,-.072),(.024,0,0),(0,.036,0),(0,0,.007)); V4,F4=caixa6(T[3]+A(s*.007,0,.030),(.005,0,0),(0,.019,0),(0,0,.014)); V=np.vstack([Q,V2,V3,V4]); a,b=len(Q),len(Q)+len(V2); F=list(F1)+[tuple(i+a for i in f) for f in F2]+[tuple(i+b for i in f) for f in F3]+[tuple(i+b+len(V3) for i in f) for f in F4]; C=['couro']*len(F1)+['metal']*(len(F)-len(F1)); so=np.clip((np.abs(V[:,0])-abs(T[1][0]))/.05,0,1)
        def fn(B,f,mo,V=V,s=s,so=so):
            if not B: return V
            x=V.copy(); x[:,0]+=s*so*(.26*math.tan(p._ro[s])+.004); w=TAU*f; k=so*np.clip((.66-V[:,2])/.12,0,1); x[:,1]+=k*(.018*S(2*w-1.8) if mo=='corre' else 0); return np.c_[x,np.ones(len(x))]@B['peito'][:3].T
        i,j=p.poe(V,F,C,{'peito':1.}); p.vivos.append((i,j,fn))
def arreio(p):
    zc=SELA-.155; n0=p.n; PE={'peito':1.}; GAR={'garupa':1.}; an=[0,14,28,42,54,64,72.]; bm=dict(ave_marfim=('manta','metal'),ave_rubra=('manta','crina'),ave_turquesa=('manta','membr'),ave_violeta=('manta','metal'))[CHAVE]
    manta(p,(-.188,-.158,-.080,.010,.090,.160,.192),an,5,off=.018,cl=bm); sela(p,1.06,0,aba=0); cilha(p,-.120,.046); redea_(p)
    if MAR:
        P,N,fr,ps=coleira(p,.060,'manta',(2,4,6,10,12,14)); q,n=medalha(p); placa(p,q,n,(0,0,1),.058,.072,'manta','metal',ESCUDO,.022,ps,.74); joia(p,q+n*.020,n,.026,ps,1.2)
        for s in(-1,1): pingente(p,p.c.raio((0,-.24,.735),(s*.50,-1,0),.040,mx=.4)[0],ps,'manta',1.05)
        for s in(-1,1): q=A(s*.085,.140,SELA+.060); V,F=tubo([q-A(0,0,.05),q+A(0,0,.014)],.011,6); p.poe(V,F,'metal',PE); joia(p,q+A(0,0,.018),(0,.2,1),.016,PE,1.)
    if RUB:
        P,N,fr,ps=coleira(p,.050,'couro',(5,11)); rolo(p,A(0,.190,SELA+.028),(1,0,0),.150,.046,'crina',(-.55,.55),PE,'couro','ponta')
        for j,u in enumerate((-2,-1,0,1,2)): q=p.c.raio((0,-.24,.745+.016*abs(u)),(u*.26,-1,0),.040,mx=.4)[0]; l=.125-.022*abs(u); espinho(p,q,q+A(0,-.012,-l),.019,'bico2' if u%2 else 'garra',ps,5,curva=q+A(0,-.040,-l*.45)); botao(p,q,(u*.26,-1,0),.019,'metal',ps)
    if TUR:
        P,N,fr,ps=coleira(p,.040,'couro',())
        for j in range(9): u=(j-4)/4; q=p.c.raio((0,-.24,.735+.045*abs(u)**1.6),(u*1.1,-1,0),.040,mx=.4)[0]; joia(p,q,un(A(u*1.1,-1,.1)),.026 if j%2==0 else .020,ps,1.5 if j%2==0 else 1.,'manta' if j%2==0 else 'ponta',m=6)
        for s in(-1,1): alforje(p,p.c.raio((0,.215,zc),(s*S(rad(52)),0,Co(rad(52))),.050)[0],un(A(s,.1,.45)),.92,('couro','sela','metal'),PE)
    if VIO:
        P,N,fr,ps=coleira(p,.058,'sela',(1,3,5,11,13,15)); q,n=medalha(p); joia(p,q,n,.042,ps,1.35)
        for s in(-1,1):
            for u in(.30,.62): pingente(p,p.c.raio((0,-.24,.735+.03*u),(s*u,-1,0),.040,mx=.4)[0],ps,'gema',1.15)
            for y,a in((.196,18),(.198,40),(.198,60)): q=p.c.raio((0,y,zc),(s*S(rad(a)),0,Co(rad(a))),.040)[0]; pingente(p,q,PE,'gema',1.15); botao(p,q,(s*S(rad(a)),.3,Co(rad(a))),.014,'metal',PE)
def monta(det=1.):
    p,nf=corpo(PecasQ,VOL,int(2500*det),ondedetalhe,'/home/claude/mont6/cache_ave'); cabeca(p); pes(p); plumagem(p); arreio(p); cauda_(p); asas(p); estribos(p); p.fecha(); p.recorta(nf,camadas(p)); return p
# ================================================================= MOVIMENTO: corrida de duas pernas com voo curto entre os passos
APOIO=dict(TE=(.215,.320),TD=(.715,.320)); CENT=-.030; _TRA={}
def trilha_(p,D):
    """pivo na almofada dos dedos: y, z, planta (+ = calcanhar sobe), dedos (+ = ponta para baixo)"""
    A2=VEL*D/2; f0=.42*D
    if p<D: return ('chao',-A2+VEL*p,0.,0 if p<f0 else 56*sm((p-f0)/(D-f0)),0.)
    s=(p-D)/(1-D)
    if 0 not in _TRA:
        from scipy.interpolate import CubicSpline
        k=np.array([(0,A2,.0,56,0),(.10,A2+.150,.095,100,66),(.25,A2+.185,.250,134,122),(.43,A2-.060,.345,126,128),(.60,-.170,.320,82,88),(.76,-A2-.125,.205,28,24),(.90,-A2-.110,.064,-8,-14),(1,-A2,0,0,0)],float); v0=np.array([VEL*(1-D),.35,220,150]); v1=np.array([VEL*(1-D),-.50,40,60]); _TRA[0]=CubicSpline(k[:,0],k[:,1:],bc_type=((1,v0),(1,v1)))
    v=_TRA[0](s); return ('ar',v[0],max(0.,v[1]),v[2],v[3])
LP=[float(np.linalg.norm(A(*PJ[i+1])-A(*PJ[i]))) for i in(0,1)]
def pose(f,mo):
    c=mo=='corre'; b=altura(f,mo); w=TAU*f; B={}; inf={}; fi=w-TAU*.375      # fi=0: meio do apoio esquerdo
    if c: pit=-2.2*Co(2*w+.5); rol=-2.6*Co(fi); yaw=4.*S(fi); gar=2.6*Co(2*w+.2)
    else: pit=0; rol=0; yaw=0; gar=.8*S(w)
    B['peito']=tr((0,0,b))@em((0,YS,SELA),rx(-pit)@ry(rol*.5)); B['lombo']=B['peito']@em((0,.060,.760),rx(gar*.4)@rz(yaw*.4)); B['garupa']=B['lombo']@em((0,.160,.765),rx(gar*.6)@rz(yaw*.6)@ry(rol*.5+(1.6 if not c else 0)))
    # a cabeca fica firme no mundo; o pescoco dobra e estica para absorver o sobe e desce
    j0=yz(B['peito'],PJ[0])
    if c: al=A(*PJ[2])+A(-.060+.012*S(2*w-.6),-.068+.16*b); cb=3.+1.6*S(2*w-.4); vz=-1.5*S(fi); tomb=.8*S(fi)
    else: al=A(*PJ[2])+A(.006*S(w-.4),-.012+.5*b); cb=-1.5*S(w-.6); vz=13*S(w-.15); tomb=5*S(w-.15)
    meio,_=dois(j0,al,LP[0],LP[1],-1); B['pesc1']=liga(PJ[0],PJ[1],j0,meio); B['pesc2']=liga(PJ[1],PJ[2],meio,al)@em((0,*PJ[1]),rz(vz*.35)); topo=(B['pesc2']@A(0,*PJ[2],1))[:3]; B['cabeca']=tr(topo)@rx(cb)@rz(vz)@ry(tomb)@tr((0,-PJ[2][0],-PJ[2][1]))
    B['mandib']=B['cabeca']@em(h3(0,.0,-.045),rx(7+4*S(2*w+.6) if c else 1.5+1.5*S(w)))
    for s,L in((1,'E'),(-1,'D')):
        if c: t0,D=APOIO['T'+L]; p=(f-t0)%1; ld=1-D; tri=trilha_(p,D); ap=p<D; kx=float(per([(0,-.036),(D,-.036),(D+.35*ld,.004),(D+.65*ld,.014),(D+.85*ld,-.020)],p)[0]); cen=CENT
        else: tri=('chao',-.060 if s>0 else .060,0.,0.,0.); ap=1; p=0; kx=0; cen=PT[0]
        _,y,z,a,d=tri; o=A(cen+y,z); C_=tr((0,o[0],o[1]))@rx(a)@tr((0,-PT[0],0)); D_=tr((0,o[0],o[1]))@rx(d)@tr((0,-PT[0],0)); bol=yz(C_,TR['bol']); q=yz(B['garupa'],TR['qua']); P,falta=tres(q,bol,G.LT,G.AT,1.02,mx=168)
        B['coxa'+L]=liga(TR['qua'],TR['sol'],P[0],P[1]); B['gaskin'+L]=liga(TR['sol'],TR['jar'],P[1],P[2]); B['metat'+L]=liga(TR['jar'],TR['bol'],P[2],bol); B['patat'+L]=C_; B['dedot'+L]=D_; inf['T'+L]=dict(p=[*P[:3],bol],falta=falta,ap=ap,fase=p,tri=tri)
        for k in('coxa','gaskin','metat','patat','dedot'): B[k+L]=abre(B[k+L],s*kx,.72)
    B={k:np.diag([LARGO,1,1,1.])@v for k,v in B.items()}; B['_resp']=1+(.024*S(w) if not c else .008*S(2*w)); return B,inf
G.pose=pose; G.altura=altura
LISTA=lista()
def _alvo(g,k=K0): a=rad(g); y=(K.HC[0]-.04)*k; return (-y*S(a),y*Co(a),(K.HC[1]+.05)*k)
VISTAS=[(0,'para',g,e,l,al) for g,e,l,al in((90,4,3.1,(-.16,0,.82)),(0,4,2.5,(0,0,.90)),(48,12,2.9,(-.1,0,.82)),(180,10,2.5,(0,0,.84)),(222,18,2.9,(0,0,.80)),(48,40,2.9,(-.1,0,.72)))]; VTAM=(700,560,3); ANIM=[(f,'corre',90,3,3.3,(-.16,0,.82)) for f,m in LISTA[:8]]; ATAM=(520,400,4)
CABV=[(0,'para',g,e,1.15,_alvo(g)) for g,e in((90,4),(0,8),(42,18))]
def ponta(p,L): ix=lambda k:p.ossos.index(k+L[1]); a=p.M[:p.nb,ix('dedot')]>.99; return a,a|(p.M[:p.nb,ix('patat')]>.5)
_c=lambda a,b,d:(b[0]-a[0])*(d[1]-b[1])-(b[1]-a[1])*(d[0]-b[0]); _J=[TR[k] for k in('qua','sol','jar','bol')]; _S=(np.sign(_c(*_J[:3])),np.sign(_c(*_J[1:4])))
def junta(inf,L): P=inf['p']; return _c(*P[:3])*_S[0],_c(*P[1:4])*_S[1]
