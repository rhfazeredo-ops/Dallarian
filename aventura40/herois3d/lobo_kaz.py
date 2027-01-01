"""LOBO-ESPIRITO da Kazhra (fera). python3 lobo_kaz.py [malha|poses|prova]. Corpo partiu do canino6 (mont6), aqui esguio, em espirito e raio, sem sela.
Medidas em 'unidades do lobo'; KE leva para metros (cernelha .85 m). Poses: f_lobo. Malhas: lkz0 lkzr lkzc lkze lkzl lkzh."""
import os,sys
AQ=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[AQ,'/home/claude/mont6']
from quad6 import *
import fera
KE=1.20; SELA=.705; YS=-.03; EL0=-32.
G.SELA,G.YS,G.LARGO=SELA,YS,1.
# ---------------------------------------------------------------- juntas em descanso (y,z)
FR=G.FR=dict(esc=(-.205,.665),omb=(-.352,.495),cot=(-.222,.392),joe=(-.262,.170),bol=(-.286,.046)); XF=G.XF=.100; PF=G.PF=(-.322,0.)
TR=G.TR=dict(qua=(.300,.565),sol=(.182,.402),jar=(.402,.232),bol=(.346,.046)); XT=G.XT=.108; PT=G.PT=(.308,0.)
K=G.K=Cab((-.650,.815),7.,1.34); h3,FW,UP=K.h3,K.FW,K.UP
PESC=G.PESC=[(-.22,.575,.116,.175,.150),(-.36,.645,.128,.170,.150),(-.49,.725,.118,.145,.136),(-.572,.785,.098,.114,.112)]; G.LOM=((.095,.615),(.215,.610))
CAB=[
 K.loft([(-.125,-.004,.050,.060,.070),(-.066,.002,.084,.080,.098),(0,.004,.086,.078,.100),(.050,-.004,.070,.066,.082),(.086,-.012,.054,.052,.072),(.140,-.018,.049,.042,.064),(.190,-.022,.045,.036,.056),(.226,-.026,.032,.030,.042)],k=.016,pot=2.9,cap=.5),
 K.loft([(.060,.040,.012,.02,.026),(.120,.018,.014,.02,.030),(.185,.012,.013,.02,.029),(.226,.004,.008,.014,.024)],k=.010,pot=3,cap=.4),
 K.elip(.052,.066,.040,(.046,.030,.012),giro=-24,k=.014),K.elip(.086,.026,-.020,(.030,.060,.034),giro=-10,k=.012),K.elip(.074,-.036,-.050,(.036,.050,.040),k=.014),K.elip(.068,.094,.016,(.022,.024,.014),tira=1,k=.016)]
VOL=[
 Loft([(.452,.572,.036,.060,.055),(.405,.572,.088,.100,.105),(.318,.572,.108,.112,.140),(.215,.570,.096,.080,.120),(.100,.562,.104,.102,.126),(-.030,.550,.114,.172,.146),(-.160,.545,.132,.222,.160),(-.270,.548,.140,.220,.152),(-.365,.556,.118,.178,.126),(-.440,.566,.066,.110,.088)],['garupa',(2.4,1.1,'lombo'),(3.9,1.,'peito')],k=.03,pot=2.05,cap=.5),
 Loft(PESC,['peito',(.75,1.1,'pesc1'),(1.75,1.,'pesc2'),(2.75,.6,'cabeca')],k=.035,pot=2.1,cap=.6),
 *CAB,
 Loft([(-.180,.684,.028,.044,.030,.062),(-.258,.612,.052,.064,.042,.098),(-.350,.505,.050,.058,.048,.106)],['escap#'],k=.014,pot=2.2),
 Elip((.112,-.345,.492),(.056,.068,.086),{'umero#':.8,'peito':.2},giro=20,k=.014),
 Elip((.112,-.236,.465),(.050,.078,.088),{'umero#':.85,'peito':.15},giro=28,k=.012),
 Elip((.040,-.405,.505),(.050,.044,.092),{'peito':.8,'umero#':.2},giro=-8,k=.018),
 Loft([(-.330,.500,.050,.068,.044,.100),(-.240,.402,.058,.058,.048,XF),(-.238,.338,.056,.050,.048,XF),(-.252,.250,.042,.040,.040,XF),(-.262,.174,.040,.036,.040,XF),(-.274,.110,.036,.036,.038,XF),(-.286,.062,.038,.040,.044,XF)],['umero#',(.75,1.,'antebr#'),(4.05,.8,'canela#'),(5.6,.8,'pataf#')],k=.022,pot=2.4,cap=.4),
 Elip((XF,-.262,.178),(.043,.038,.030),{'antebr#':.5,'canela#':.5},k=.012),
 Elip((XF,-.294,.040),(.047,.054,.044),{'pataf#':1.},k=.012),
 Elip((.078,.312,.585),(.082,.128,.094),{'garupa':.75,'coxa#':.25},giro=-8,k=.018),
 Loft([(.325,.585,.090,.085,.052,.100),(.268,.505,.106,.108,.062,.112),(.216,.420,.074,.098,.056,.115),(.268,.345,.050,.058,.045,.112),(.350,.276,.034,.036,.032,XT),(.398,.226,.032,.036,.032,XT),(.382,.160,.030,.030,.031,XT),(.362,.098,.031,.032,.035,XT),(.346,.058,.036,.040,.042,XT)],['garupa',(.75,1.2,'coxa#'),(2.3,1.,'gaskin#'),(5.,.8,'metat#'),(7.4,.8,'patat#')],k=.026,pot=2.3,cap=.45),
 Elip((.108,.368,.480),(.055,.070,.125),{'coxa#':.7,'garupa':.3},giro=16,k=.016),
 Elip((XT,.430,.244),(.017,.022,.030),{'metat#':1.},giro=-25,k=.014),
 Elip((XT,.372,.300),(.050,.016,.050),tira=1,giro=38,k=.02),
 Elip((XT,.336,.040),(.045,.053,.043),{'patat#':1.},k=.012),
 Elip((.150,.170,.548),(.026,.050,.085),tira=1,giro=22,k=.05)]
for v in VOL:
    if isinstance(v,Loft):
        if 'antebr#' in str(v.ossos): engorda(v,-.3,1.06,1.04)
        elif 'gaskin#' in str(v.ossos): engorda(v,.6,1.10,1.08)
YC,ZC=K.HC
def ondedetalhe(P):
    if P is None: return 0
    return np.maximum(sm((YC+.12-P[:,1])/.06)*sm((P[:,2]-(ZC-.20))/.05)*.97,sm((.32-P[:,2])/.08)*.40)
# ---------------------------------------------------------------- tons do corpo: dorso fundo, flanco medio, ventre/rosto/pernas claros
def camadas(p):
    ax=lambda P:np.abs(P[:,0]); pc=VOL[1]; cb=K.abx; y_=lambda P:P[:,1]; z_=lambda P:P[:,2]
    def ventre(P):
        zb=np.interp(y_(P),[-.43,-.36,-.16,.10,.22,.33,.45],[.50,.45,.415,.475,.505,.50,.49])+.040*serra(y_(P)*11); v=zb-z_(P); v=np.where(y_(P)>.06,np.minimum(v,np.interp(y_(P),[.06,.12,.17],[.16,.085,.050])-ax(P)),v); return np.where(z_(P)<.34,-1,v)
    def garganta(P):
        I,h=pc.acha(P); t=pc.T[I]+h/4; L=pc.S[I]; v=((P[:,1:]-L[:,:2])*pc.N[I]).sum(1); r=np.where(t<.4,-1,np.where(y_(P)<-.28,-v/L[:,3]*.10-.030,-1)); return np.where(cb(P)[0]>-.02,-1,np.maximum(r,np.where((y_(P)<-.30)&(z_(P)<.60),.062-ax(P),-1)))
    def rosto(P):
        A_,B_,X=cb(P); m=np.maximum(np.where(A_>.075,-.018-B_,-1),.060-np.sqrt((X-.092)**2+(A_+.004)**2+(B_+.060)**2)); return np.where(A_<-.10,-1,m)
    def perna(P): f=np.where(y_(P)<0,.235,.235); return f+.055*serra(np.arctan2(P[:,0]-np.sign(P[:,0])*np.where(y_(P)<0,XF,XT),P[:,1]-np.where(y_(P)<0,-.27,.37))/TAU*5)-z_(P)
    def brasa(P): return .100+.045*serra(np.arctan2(P[:,0]-np.sign(P[:,0])*np.where(y_(P)<0,XF,XT),P[:,1]-np.where(y_(P)<0,-.29,.35))/TAU*5+.4)-z_(P)
    def dorso(P):
        top=np.interp(y_(P),[-.60,-.45,-.30,-.05,.15,.30,.45],[.10,.110,.140,.115,.095,.115,.07])+.045*serra(y_(P)*10,.75)-ax(P)-np.maximum(0,.62-z_(P))*2.; top=np.where((z_(P)>.52)&(y_(P)>-.62),top,-1); return np.where(cb(P)[0]>-.09,-1,top)
    def testa(P): A_,B_,X=cb(P); q=np.interp(A_,[-.14,-.04,.03,.075,.14,.23],[.095,.078,.040,.022,.016,.004]); return np.where((B_>-.01)&(A_>-.14)&(A_<.23),q-X,-1)
    def ceu(P): A_,B_,X=cb(P); return np.where((A_>.085)&(A_<.232)&(B_<-.046),.036-X,-1)
    return [('crina',dorso,None),('claro',lambda P:np.max([ventre(P),garganta(P),rosto(P),perna(P)],0),None),('brasa',brasa,None),('crina',testa,None),('goela',ceu,None),('risco',lambda P:.007-z_(P),None)]
# ---------------------------------------------------------------- pelo: blocos largos com a ponta acesa; 'osso' mole leva a ponta
def aceso(cl,n=5,pt='ponta'): return [cl]*(3*(n-2))+[pt]*3
def abre_m(p,i0,n):
    """tira o fundo e as tampas das mechas (ninguem ve): i0 = primeira face"""
    F=p.F[i0:]; C=p.C[i0:]; T=p.T[i0:]; k=4*(n-1)+2; m=[j for j in range(len(F)) if j%k<4*(n-1) and j%4!=3]; p.F[i0:]=[F[j] for j in m]; p.C[i0:]=[C[j] for j in m]; p.T[i0:]=[T[j] for j in m]; return len(m)
def solta(p,R,n=5):
    n0=len(p.W); f0=len(p.F); so=[r.pop('osso',None) for r in R]; cl=[c for r in R for c in aceso(r['cl'],n,r.pop('pt','ponta'))]; [r.update(pf=(.70,1.,1.04,.72,.04)) for r in R]; pelos(p,R,n); abre_m(p,f0,n); p.C[f0:]=cl
    for i,o in enumerate(so):
        if not o: continue
        W=p.W[n0+i]; t=np.repeat(np.linspace(0,1,n),4)**1.2; f=t*.92; W2={k:v*(1-f) for k,v in W.items()}; W2[o]=W2.get(o,0)+f; p.W[n0+i]=W2
def pelagem(p):
    g=np.random.default_rng(7); R=[]; N=VOL[1]; cr=(('crina','crina2','crina'),('crina2','pelo','crina'),('pelo','crina','pelo'))
    for c,(t,am,m,l,w,so,o) in enumerate(((.05,84,7,.27,.082,.060,'jubA'),(.85,112,9,.31,.080,.105,'jubB'),(1.65,132,9,.29,.074,.125,'jubB'),(2.35,142,9,.25,.066,.115,'jubC'))):
        for i in range(m):
            a=-am+2*am*i/(m-1)+(g.random()-.5)*9; s=1 if a>=0 else -1; aa=abs(a); q,n,D=anelp(p,N,t+(g.random()-.5)*.3,aa,s); baixo=sm((aa-80)/40); d=-D*(1-.45*baixo)+A(0,.10,-1)*(.30*sm(aa/60)+.75*baixo); cl=('claro','pelo')[(i+c)%2] if aa>95 else cr[0 if aa<40 else 1 if aa<70 else 2][(i+c)%3]; v=(1.,.74,1.16,.86)[(i*3+c)%4]
            li=(-.02-q[1])/max(un(d)[1],.2) if aa<62 else 9.
            R.append(dict(o=q,d=d,l=min(li,l*v)*(1-.28*baixo),w=w*(1.08-.16*(v<.9)),cl=cl,sobe=so*(1+.35*(aa<30)),cola=1-.5*baixo,e=.034,osso=o,pt='ponta' if c==0 or aa>118 or (c==1 and i%2) else 'meia'))
    for i in range(5): u=(i-2)/2; q=p.c.raio((0,-.30,.52),(u*.55,-1,-.10),0,mx=.3)[0]; R.append(dict(o=q,d=(u*.25,.10,-1),l=.19-.03*abs(u),w=.050,cl='claro',sobe=.034,cola=.5,osso='bib',e=.02))
    for i in range(3): u=i-1; q=p.c.raio((0,-.36,.60),(u*.30,-1,.10),0,mx=.3)[0]; R.append(dict(o=q,d=(u*.2,.02,-1),l=.20,w=.054,cl='pelo' if u==0 else 'claro',sobe=.042,cola=.45,osso='bib',e=.02))
    for s in(-1,1):
        for i,(a,b,l,dw,cl) in enumerate(((-.040,.022,.100,.10,'pelo'),(-.026,-.024,.125,-.35,'claro'),(-.004,-.068,.120,-.95,'claro'))): q,n=noface(p,(0,-.02,-.02),(s*.12,a,b)); R.append(dict(o=q,d=-FW+UP*dw+A(s*.60,0,0),l=l*K.HK,w=.032*K.HK,cl=cl,sobe=.036,cola=.45,W=dict(K1),e=.018))
        for i,(y,z,x,l) in enumerate(((.418,.555,.075,.150),(.425,.485,.085,.150),(.405,.415,.095,.125))): q=gruda(p,A(s*x,y,z)); R.append(dict(o=q,d=(s*.06,.36,-1),l=l,w=.056,cl=('crina','pelo','pelo')[i],sobe=.022,cola=.70,e=.020))
        for i,(z,l) in enumerate(((.400,.135),(.325,.115))): q=gruda(p,A(s*(XF+.004),-.165,z)); R.append(dict(o=q,d=(s*.10,.55,-1),l=l,w=.044,cl='pelo',sobe=.022,cola=.55,e=.018))
        for i,(y,z,l) in enumerate(((.400,.170,.105),)): q=gruda(p,A(s*XT,y,z)); R.append(dict(o=q,d=(0,.60,-1),l=l,w=.034,cl='claro',sobe=.022,cola=.5,e=.014))
        for i,(y,z,l) in enumerate(((-.300,.505,.150),(-.240,.470,.140))): R.append(dict(o=lado(p,y,z,s),d=(0,.50,-.90),l=l,w=.050,cl=('pelo','crina')[i],sobe=.020,e=.017))
        for i,y in enumerate((-.045,.055,.150)): q=p.c.raio((0,y,.52),(s*.45,0,-1),0)[0]; R.append(dict(o=q,d=(s*.10,.80,-.55),l=.110,w=.052,cl='claro',sobe=.022,cola=.6,e=.015))
    for i,(y,l) in enumerate(((.235,.15),(.315,.15))):
        for s in(-1,1): R.append(dict(o=p.c.raio((0,y,.58),(s*.40,0,1),0)[0],d=(s*.22,1,-.12),l=l,w=.046,cl='crina' if i else 'crina2',sobe=.026,e=.018))
    solta(p,R)
# ---------------------------------------------------------------- raio: fita em zigue-zague colada na pele, larga no meio, ponta fina
def raio(p,s,pts,w,x0=.0,off=.007):
    P=[];N=[]
    for y,z in pts:
        o=Vector((s*.45,y,z)); h=p.bvh.ray_cast(o,Vector((-s,0,0)),.5)
        if h[0] is None: continue
        P.append(A(*h[0])); n=p.c.normal(P[-1][None])[0]; N.append(un(n+A(s*.6,0,0)))
    P=np.array(P); m=len(P); n=np.array(N); D=np.gradient(P,axis=0); L=np.cross(n,D); L/=np.linalg.norm(L,axis=1,keepdims=True); k=np.interp(np.linspace(0,1,m),(0,.35,.7,1),(.15,1,.8,.05))*w; V=np.concatenate([P+n*off+L*k[:,None],P+n*(off+.004),P+n*off-L*k[:,None]]); F=[(i,i+1,m+i+1,m+i) for i in range(m-1)]+[(m+i,m+i+1,2*m+i+1,2*m+i) for i in range(m-1)]; p.poe(V,F,'raio',None)
def zig(a,b,n,amp,fase=0):
    a,b=A(*a),A(*b); d=b-a; q=A(-d[1],d[0]); q/=np.linalg.norm(q); R=[]
    for i in range(n+1):
        c=a+d*i/n+q*amp*(0 if i in(0,n) else (1 if (i+fase)%2 else -1)); R.append(c)
    o=[]                                             # pontos no meio de cada trecho: a fita acompanha a pele
    for i in range(n): o+=[R[i],(R[i]+R[i+1])/2]
    return o+[R[-1]]
def raios(p):
    for s in(-1,1):
        raio(p,s,zig((.375,.640),(-.120,.560),6,.032),.0170)
        raio(p,s,zig((.155,.575),(.030,.465),3,.018,1),.0125); raio(p,s,zig((.330,.600),(.255,.430),4,.022,1),.0140); raio(p,s,zig((-.255,.560),(-.235,.350),4,.018),.0130)
def cabeca(p,sk):
    for s in(-1,1):
        olho(p,s,.064,.094,.019,1.42,-.46,'crina2',pup=0)
        q,n=noface(p,(s*.02,-.03,.01),(s*.066,.040,.030)); q2,n2=noface(p,(0,-.03,.01),(s*.085,-.030,.050)); V=[q+n*.006+UP*.004,q+n*.006-UP*.009,q2+n2*.006]; p.poe(V,vira(V,[(0,1,2)],q-n),'raio',K1)
        An=[(-.30,.050,.030,'pelo','crina'),(.10,.058,.032,'pelo','crina'),(.45,.046,.024,'pelo','crina'),(.80,.020,.011,'meia','meia'),(1.,.003,.003,'ponta','ponta')]; orelha(p,s,h3(s*.066,-.044,.074),A(s*.34,0,0)+UP*.95-FW*.30,FW*.88+A(s*.40,0,0),.132*K.HK,An,(.0,),ct='claro')
        for a,l,r in((.196,.050,.0125),(.160,.024,.0085),(.126,.026,.0085)): q,n=noface(p,(0,.10,-.02),(s*.08,a,-.040)); dente(p,q-n*.006+UP*.006,-UP*l*K.HK*.9+n*.004,r*1.15)
    a0=.236; w=.034; V=[h3(*q) for q in((-w*.72,a0-.034,.004),(w*.72,a0-.034,.004),(-w,a0+.004,-.004),(w,a0+.004,-.004),(-w*.62,a0+.012,-.026),(w*.62,a0+.012,-.026),(-w*1.05,a0-.030,-.020),(w*1.05,a0-.030,-.020),(0,a0+.002,-.040))]; F=[(0,2,3,1),(2,4,5,3),(0,6,2),(6,4,2),(1,3,7),(3,5,7),(4,8,5),(6,8,4),(7,5,8)]; p.poe(V,vira(V,F,h3(0,a0-.02,-.014)),'nariz',K1,[1.25,1.05]+[.9]*7)
    # mandibula solta no osso da boca: casco em 5 estacoes, chao da boca, dentes
    M={'boca':1.}; R=[]
    for a,x,t,b in((-.050,.070,-.058,-.098),(.030,.066,-.058,-.118),(.090,.056,-.056,-.110),(.150,.050,-.054,-.102),(.192,.040,-.052,-.094),(.212,.022,-.054,-.080)): R.append([h3(x*u,a,t+(b-t)*v) for u,v in((-.80,0),(-1,.35),(-.55,1),(.55,1),(1,.35),(.80,0))])
    V,F=grade(R,1); F=F+[tuple(range(6)),tuple(range(30,36))]; c=np.array(R).mean((0,1)); p.poe(V,vira(V,F,c),[('goela' if i%6==5 else 'claro' if i%6 in(1,2,3) else 'pelo') for i in range(30)]+['claro']*2,M)
    for s in(-1,1):
        for a,l,r,x in((.184,.042,.0110,.034),(.145,.020,.0085,.042),(.108,.022,.0085,.046)): q=h3(s*x,a,-.056); dente(p,q,UP*l*K.HK+A(s*.004,0,0),r*1.1,W=M)
    V=[h3(x,a,b) for x,a,b in((-.022,.02,-.052),(.022,.02,-.052),(-.020,.12,-.047),(.020,.12,-.047),(0,.180,-.050),(0,.08,-.038))]; p.poe(V,vira(V,[(0,1,5),(1,3,5),(3,4,5),(4,2,5),(2,0,5)],h3(0,.08,-.09)),'lingua',M)
DED=dict(f=((-.032,.052,-.16),(-.011,.074,-.04),(.011,.074,.04),(.032,.052,.16)),t=((-.029,.050,-.16),(-.010,.068,-.04),(.010,.068,.04),(.029,.050,.16)))
def enfeite(p,sk):
    """um sinal da skin na testa e nos ombros"""
    c,n=noface(p,(0,-.02,0),(0,.030,.10))
    if sk=='lkzr':
        a,_=noface(p,(0,.13,-.05),(0,.150,.06)); espinho(p,a-UP*.012,a+UP*.185+FW*.030,.036,'osso',K1,6,a+UP*.090+FW*.085,.05); b,_=noface(p,(0,.06,-.03),(0,.070,.08)); espinho(p,b-UP*.010,b+UP*.085+FW*.014,.024,'osso',K1,6,b+UP*.045+FW*.040,.08)
    if sk=='lkze':
        u=A(1,0,0); w=np.cross(n,u); w*=np.sign(w@-FW); P=[c+n*.006+(u*S(a)+w*Co(a))*r for a,r in((TAU*k/8,(.066,.017,.046,.017)[k%4]) for k in range(8))]+[c+n*.022]; p.poe(P,vira(P,[(k,(k+1)%8,8) for k in range(8)],c-n*.05),'ponta',K1)
    if sk=='lkzh':
        R=[]
        for a_,w_,o_ in((-.030,.020,.006),(.004,.048,.013),(.034,.046,.015),(.078,.026,.015),(.150,.022,.014),(.172,.008,.005)): R.append([noface(p,(0,a_,-.03),(x*w_,a_,.10))[0]+UP*(o_+(.010 if x==0 else 0)) for x in(-1.1,0,1.1)])
        V,F=grade(R); p.poe(V,vira(V,F,h3(0,.08,-.06)),'aco',K1,[1.08 if i%2 else .95 for i in range(10)])
# ---------------------------------------------------------------- cauda: eixo reto em EL0, 5 ossos, blocos com ponta acesa
C0=A(0,.420,.625); LC=.60; DC=A(0,Co(rad(EL0)),S(rad(EL0))); UC=A(0,-S(rad(EL0)),Co(rad(EL0))); NC=5
def pcau(t):
    """peso por vertice ao longo da cauda"""
    t=np.clip(np.asarray(t,float),0,1.3); W={}; x=np.clip(t*NC-.5,-.5,NC-1)
    for i in range(NC): W[f'cau{i+1}']=np.clip(1-np.abs(x-i),0,1)
    W['cau1']=np.where(x<0,1-np.maximum(0,-x)*.9,W['cau1']); W['garupa']=np.where(x<0,np.maximum(0,-x)*.9,0); return W
def cauda_(p):
    r=lambda t:np.interp(t,(0,.12,.3,.6,.85,1),(.048,.060,.088,.100,.074,.030)); n=8; TT=np.linspace(0,1,8); R=[[C0+A(S(a)*r(t),0,0)+UC*Co(a)*r(t)+DC*LC*t for a in(TAU*(j+.5)/n for j in range(n))] for t in TT]; V,F=grade(R,1); F+=[tuple(range(n)),tuple(7*n+j for j in range(n))]; T=(V-C0)@DC/LC; F=vira2(V,F); p.poe(V,F,['crina' if Co(TAU*(j+1)/n)>.3 else 'pelo' for i in range(7) for j in range(n)]+['pelo','pelo'],pcau(T))
    C=('crina','pelo','crina2')
    for c,an in enumerate((dict(t0=.02,t1=.50,m=6,w=.060,r0=.050,r1=.115),dict(t0=.24,t1=.80,m=7,w=.070,r0=.080,r1=.150),dict(t0=.48,t1=1.06,m=7,w=.070,r0=.095,r1=.130),dict(t0=.74,t1=1.28,m=5,w=.060,r0=.075,r1=.035))):
        for i in range(an['m']):
            a_=TAU*(i+.5*(c%2))/an['m']; ns=5; u=np.linspace(0,1,ns); l=1+.20*S(i*5.1+c*2); t=an['t0']+(an['t1']*l-an['t0'])*u; pr=np.interp(u,(0,.25,.6,.85,1),(.55,1.,1.08,1.,.85))*(an['r0']+(an['r1']-an['r0'])*u); d=A(S(a_),0,0)+UC*Co(a_); lt=A(Co(a_),0,0)-UC*S(a_); P=C0+d*pr[:,None]+DC*LC*t[:,None]; Kk,F=mecha(an['w'],.028,ns,(.7,1.06,1.,.66,.05),0); V=veste(Kk,P,np.tile(lt,(ns,1)),np.tile(d,(ns,1))); f=F[5]
            if np.dot(np.cross(V[f[1]]-V[f[0]],V[f[2]]-V[f[0]]),d)<0: F=[x[::-1] for x in F]
            cl='claro' if Co(a_)<-.35 else C[(i+c)%3]; f0=len(p.F); p.poe(V,F,cl,pcau((V-C0)@DC/LC),[1.,.95,1.04][i%3]); abre_m(p,f0,ns); p.C[f0:]=aceso(cl,ns,'ponta' if c==3 or (c==2 and i%2) else 'meia')
def vira2(V,F):
    o=[]
    for f in F: c=V[list(f)].mean(0); n=np.cross(V[f[1]]-V[f[0]],V[f[2]]-V[f[0]]); e=c-(C0+DC*np.clip((c-C0)@DC,.02,LC-.02)); o.append(f if n@e>0 else tuple(f)[::-1])
    return o
OSSOS=['peito','lombo','garupa','pesc1','pesc2','cabeca','boca','orelhaE','orelhaD']+[a+l for l in 'ED' for a in('escap','umero','antebr','canela','pataf','dedof','coxa','gaskin','metat','patat','dedot')]+[f'cau{i+1}' for i in range(NC)]+['jubA','jubB','jubC','bib']
PAI=dict(peito=None,lombo='peito',garupa='lombo',pesc1='peito',pesc2='pesc1',cabeca='pesc2',boca='cabeca',orelhaE='cabeca',orelhaD='cabeca',jubA='peito',jubB='pesc1',jubC='pesc2',bib='pesc1',cau1='garupa',**{f'cau{i+1}':f'cau{i}' for i in range(1,NC)})
for l in 'ED': PAI|={'escap'+l:'peito','umero'+l:'escap'+l,'antebr'+l:'umero'+l,'canela'+l:'antebr'+l,'pataf'+l:'canela'+l,'dedof'+l:'pataf'+l,'coxa'+l:'garupa','gaskin'+l:'coxa'+l,'metat'+l:'gaskin'+l,'patat'+l:'metat'+l,'dedot'+l:'patat'+l}
J3=dict(peito=(0,YS,SELA),lombo=(0,*G.LOM[0]),garupa=(0,*G.LOM[1]),pesc1=(0,PESC[0][0]-.02,PESC[0][1]+.02),pesc2=(0,PESC[2][0],PESC[2][1]),cabeca=(0,PESC[3][0],PESC[3][1]),boca=tuple(h3(0,-.030,-.052)),jubA=(0,-.24,.690),jubB=(0,-.36,.700),jubC=(0,-.52,.790),bib=(0,-.44,.60))
for s,l in((1,'E'),(-1,'D')):
    J3|={'orelha'+l:tuple(h3(s*.066,-.044,.070))}
    for b,j in(('escap','esc'),('umero','omb'),('antebr','cot'),('canela','joe'),('pataf','bol')): J3[b+l]=(s*XF,*FR[j])
    for b,j in(('coxa','qua'),('gaskin','sol'),('metat','jar'),('patat','bol')): J3[b+l]=(s*XT,*TR[j])
    J3|={'dedof'+l:(s*XF,*PF),'dedot'+l:(s*XT,*PT)}
for i in range(NC): J3[f'cau{i+1}']=tuple(C0+DC*LC*i/NC)
# ---------------------------------------------------------------- cores
C_=dict(lkz0=dict(pelo=(104,178,242),claro=(184,230,252),crina=(62,124,220),crina2=(46,96,194),brasa=(200,242,255),meia=(138,208,250),ponta=(222,252,255),raio=(236,255,255),risco=(20,38,92),nariz=(24,40,92),goela=(26,48,120),lingua=(120,200,250),orelha=(36,70,150),garra=(240,252,255)),
 lkzr=dict(pelo=(138,142,150),claro=(192,194,194),crina=(92,98,110),crina2=(70,76,88),brasa=(110,214,206),meia=(92,206,200),ponta=(96,246,232),raio=(80,246,230),risco=(36,40,50),nariz=(40,44,54),goela=(24,66,72),lingua=(70,190,186),orelha=(74,70,80),garra=(226,214,186),osso=(228,212,178)),
 lkzc=dict(pelo=(196,40,42),claro=(244,120,84),crina=(118,18,30),crina2=(84,14,26),brasa=(255,150,70),meia=(250,110,50),ponta=(255,214,104),raio=(255,232,140),risco=(44,8,16),nariz=(40,12,20),goela=(70,8,16),lingua=(255,130,60),orelha=(90,14,24),garra=(255,226,150)),
 lkze=dict(pelo=(46,70,168),claro=(118,150,232),crina=(28,40,112),crina2=(20,28,82),brasa=(236,184,70),meia=(196,150,78),ponta=(255,214,96),raio=(255,220,104),risco=(12,16,48),nariz=(14,18,50),goela=(16,20,64),lingua=(230,170,70),orelha=(24,32,90),garra=(255,222,120)),
 lkzl=dict(pelo=(218,224,236),claro=(250,250,252),crina=(174,188,214),crina2=(146,162,196),brasa=(196,236,255),meia=(190,228,252),ponta=(140,222,255),raio=(84,196,255),risco=(64,74,104),nariz=(50,56,80),goela=(70,90,140),lingua=(160,210,250),orelha=(150,150,176),garra=(140,214,250)),
 lkzh=dict(pelo=(136,26,38),claro=(176,178,190),crina=(78,18,30),crina2=(56,14,24),brasa=(200,204,216),meia=(190,110,118),ponta=(232,236,248),raio=(255,96,80),risco=(26,10,16),nariz=(28,16,22),goela=(40,8,14),lingua=(214,60,60),orelha=(60,18,28),garra=(228,232,244),aco=(178,182,196)))
for k_,c_ in C_.items(): c_['meia']=(92,122,222) if k_=='lkze' else mis(c_['pelo'],c_['ponta'],.38)
BR=dict(pelo=.30,claro=.42,crina=.22,crina2=.16,brasa=.60,meia=.45,ponta=1.,raio=1.,olho=1.,garra=.6,lingua=.7,dente=.5)
def faz(sk):
    p,nf=corpo(PecasQ,VOL,2500,ondedetalhe,AQ+'/cachef/lobo'); cabeca(p,sk); patas(p,DED,dict(f=.0185,t=.0170),(.038,.014),cl='brasa',sola='risco'); pelagem(p); enfeite(p,sk); raios(p); cauda_(p); p.fecha(); p.recorta(nf,camadas(p),.075); p.sombra(n=24,r=.16,piso=.74)
    M=np.zeros((len(p.V),len(OSSOS))); [M.__setitem__((slice(None),OSSOS.index(k)),p.M[:,j]) for j,k in enumerate(p.ossos)]; p.M=M; p.ossos=OSSOS; p.V=p.V*KE; c=dict(C_[sk],olho=(255,255,255),dente=(250,250,244)); return fera.malha(sk,p,c,BR,dict(aco=.7) if sk=='lkzh' else {})
# ================================================================= MOVIMENTO
G.APOIO=dict(FE=(.165,.185),FD=(.285,.190),TE=(.655,.195),TD=(.755,.195)); G.CEN=(-.375,.140); G.PARA=dict(FE=-.026,FD=.030,TE=.045,TD=-.040); G.kjar=1.05; G.rola=(.52,.52); G.sai=(42,48)
G.ar=(lambda q:[(0,q,.0,42,0),(.10,q+.120,.060,86,44),(.24,q+.155,.150,120,92),(.42,q-.015,.210,126,116),(.60,-.130,.220,86,86),(.77,-q-.205,.185,24,22),(.90,-q-.145,.090,-6,-10),(1,-q,0,0,0)],lambda q:[(0,q,.0,48,0),(.10,q+.205,.085,92,52),(.24,q+.350,.225,132,112),(.42,q+.215,.245,130,120),(.60,-.060,.175,74,74),(.77,-q-.150,.112,26,22),(.91,-q-.110,.035,-6,-8),(1,-q,0,0,0)])
G.arv=(((.30,260,150),(-.45,40,60)),)*2
braco=lambda D,ld:[(0,2,13,-.020,-.020),(D*.5,2,0,0,.018),(D,8,-15,.016,.010),(D+.15*ld,52,-14,.016,-.002),(D+.38*ld,88,-4,.004,-.008),(D+.60*ld,72,10,-.012,-.008),(D+.80*ld,20,19,-.026,-.026)]
abret=lambda D,ld:[(0,.026),(D,.026),(D+.35*ld,.010),(D+.62*ld,.050),(D+.82*ld,.068)]
pronto(); LF,LT=G.LF,G.LT
def posa(q):
    """q: by bz pit gar tor rol | n1 n2 cb vira boca ore | pes {FE:(y,z,a,d,dob,es,dy,dz),TE:(y,z,a,d,kx)} no mundo | cau=f(t)->(el,az) | juba {osso:(rx,rz)}"""
    g=lambda k:q.get(k,0.); B={}; E=lambda b,M:em(J3[b],M)
    B['peito']=tr((g('bx'),g('by'),g('bz')))@E('peito',rx(-g('pit'))@ry(g('rol'))@rz(g('gira'))); B['lombo']=B['peito']@E('lombo',rx(g('gar')*.45)@rz(g('tor')*.5)@ry(-g('rol')*.5)); B['garupa']=B['lombo']@E('garupa',rx(g('gar')*.55)@rz(g('tor')*.5)@ry(g('anc')-g('rol')*.5))
    B['pesc1']=B['peito']@E('pesc1',rx(g('n1'))@rz(g('vira')*.3)@ry(-g('rol')*.6)); B['pesc2']=B['pesc1']@E('pesc2',rx(g('n2'))@rz(g('vira')*.3)); B['cabeca']=B['pesc2']@E('cabeca',rx(g('cb'))@rz(g('vira')*.4)@ry(g('incl'))); B['boca']=B['cabeca']@E('boca',rx(g('boca')))
    for s,l in((1,'E'),(-1,'D')):
        o=g('ore'); B['orelha'+l]=B['cabeca']@E('orelha'+l,rx(-o)@ry(s*o*.2)@rz(s*g('org')))
        y,z,a,d,dob,es,dy,dz=q['F'+l]; C=tr((0,y,z))@rx(a)@tr((0,-PF[0],-PF[1])); D=tr((0,y,z))@rx(d)@tr((0,-PF[0],-PF[1])); bol=yz(C,FR['bol']); E_=B['peito']@tr((0,dy,dz))@em((0,*FR['esc']),rx(-es)); om=yz(E_,FR['omb']); dob=max(1.5,float(dob)); l2=math.sqrt(LF[1]**2+LF[2]**2+2*LF[1]*LF[2]*Co(rad(dob))); co,_=dois(om,bol,LF[0],l2,1); v=bol-co; v=v/np.linalg.norm(v)*l2; h=math.atan2(LF[2]*S(rad(dob)),LF[1]+LF[2]*Co(rad(dob))); u=v/l2; n=A(-u[1],u[0]); n=n if n[0]<0 else -n; jo=co+(u*Co(h)+n*S(h))*LF[1]
        B['escap'+l]=E_; B['umero'+l]=liga(FR['omb'],FR['cot'],om,co); B['antebr'+l]=liga(FR['cot'],FR['joe'],co,jo); B['canela'+l]=liga(FR['joe'],FR['bol'],jo,bol); B['pataf'+l]=C; B['dedof'+l]=D; ox=(B['peito']@A(s*XF,-.25,.5,1))[0]-s*XF
        for k in('umero','antebr','canela','pataf','dedof'): B[k+l]=tr((ox*(1 if k=='umero' else .4),0,0))@B[k+l]
        y,z,a,d,kx=q['T'+l]; C=tr((0,y,z))@rx(a)@tr((0,-PT[0],-PT[1])); D=tr((0,y,z))@rx(d)@tr((0,-PT[0],-PT[1])); bol=yz(C,TR['bol']); qd=yz(B['garupa'],TR['qua']); P,_=tres(qd,bol,LT,G.AT,G.kjar,mx=172); R=em((s*XT,qd[0],qd[1]),ry(-s*math.degrees(math.atan(kx/.56))))
        for k,M in(('coxa',liga(TR['qua'],TR['sol'],P[0],P[1])),('gaskin',liga(TR['sol'],TR['jar'],P[1],P[2])),('metat',liga(TR['jar'],TR['bol'],P[2],bol)),('patat',C),('dedot',D)): B[k+l]=R@M
    for b,pa in(('jubA','peito'),('jubB','pesc1'),('jubC','pesc2'),('bib','pesc1')): x,zz=q['juba'][b]; B[b]=B[pa]@E(b,rx(x)@rz(zz))
    o=(B['garupa']@np.r_[C0,1])[:3]; n=20
    for i in range(NC):
        el=[q['cau']((i+(j+.5)/4)/NC) for j in range(4)]; e,a=np.mean(el,0); R=rz(-a)@rx(e-EL0); B[f'cau{i+1}']=tr(o)@R@tr(-A(*J3[f'cau{i+1}'])); o=o+(R[:3,:3]@DC)*LC/NC
    O={}
    for k in OSSOS: M=B[k].copy(); M[:3,3]*=KE; O[k]=M
    return O
PES0={'FE':(PF[0]+G.PARA['FE'],0,0,0,2,0,0,0),'FD':(PF[0]+G.PARA['FD'],0,0,0,2,0,0,0),'TE':(PT[0]+G.PARA['TE'],0,0,0,0),'TD':(PT[0]+G.PARA['TD'],0,0,0,0)}
def rabop(w,lev=0.,bal=1.,az0=0.): return lambda t:(-44-20*sm(t*2.5)+54*sm((t-.38)/.6)+8*S(w-1.)*sm((t-.3)/.6)+lev,az0+(6+16*S(w-1.5*t)*sm((t-.1)/.7))*bal)
def qparado(f):
    w=TAU*f; b=.010*S(w); return dict(bz=b,anc=1.4*S(w),pit=.6*S(w),n1=1.6*S(w),n2=.9*S(w-.5),cb=-2.2*S(w-.6),vira=7*S(w),ore=4*S(w)+6*max(0,S(2*w)),org=10*max(0,S(w)),boca=3+2*S(w),juba=dict(jubA=(4*S(w-.5),2*S(w)),jubB=(5*S(w-.9),3*S(w-.4)),jubC=(6*S(w-1.3),3*S(w-.8)),bib=(-3*S(w-.6),4*S(w-.5))),cau=rabop(w),**PES0)
def qcorre(f):
    w=TAU*f; est=Co(w-TAU*.077); b=.035*S(f*TAU*2+.6)+.01; pit=5.0*Co(w+.50); gar=-9+24*est; n1=pit*1.55+11+2*est+(b-.01)*115; n2=pit*.10+5+2*est; q=dict(bz=b,pit=pit,gar=gar,rol=1.2*S(w),n1=n1,n2=n2,cb=-2*est+pit-n1-n2+2,ore=34+6*S(w*2),boca=9+5*S(w-.5))
    for l in 'ED':
        t0,D=G.APOIO['F'+l]; p=(f-t0)%1; t=trilha(p,D,0); dob,es,dy,dz=per(braco(D,1-D),p); q['F'+l]=(G.CEN[0]+t[1],t[2],t[3],t[4],dob,es,dy,dz)
        t0,D=G.APOIO['T'+l]; p=(f-t0)%1; t=trilha(p,D,1); q['T'+l]=(G.CEN[1]+t[1],t[2],t[3],t[4],float(per(abret(D,1-D),p)[0]))
    q['juba']=dict(jubA=(5+7*S(2*w-.8),3*S(w)),jubB=(9+11*S(2*w-1.4),4*S(w-.5)),jubC=(12+13*S(2*w-2.),5*S(w-1.)),bib=(16+10*S(2*w-1.),6*S(w-.6)))
    at=lambda t:w-TAU*.077-2.6*t; q['cau']=lambda t:(-8-4*t-12*Co(at(t)-.5)*(.25+.85*t)-gar*.4*(1-sm(t*2)),15*S(w-2.4*t+.6)*t); return q
# ---- movimentos por quadros-chave: nome -> [(t,valor)...]; pes em deslocamento (y,z,calcanhar,dedo,dobra,ombro)
def chave(K_,t):
    from scipy.interpolate import PchipInterpolator
    k=np.array(K_,float); return float(PchipInterpolator(k[:,0],k[:,1])(np.clip(t,k[0,0],k[-1,0])))
def clipe(T,Kx,Pes,fps,w0=0.,lev=0.,mola=1.):
    n=int(round(T*fps))+1; L=[]; ant=None; M={b:np.zeros(2) for b in('jubA','jubB','jubC','bib')}; VV={b:np.zeros(2) for b in M}; ct=np.zeros(2); cv=np.zeros(2)
    for i in range(n):
        t=i/fps; q={k:chave(v,t) for k,v in Kx.items() if k not in('lev','az')}
        for l in('FE','FD','TE','TD'):
            b=list(PES0[l]); d=Pes.get(l,{})
            for j,nm in enumerate(('y','z','a','d','dob','es') if l[0]=='F' else ('y','z','a','d','kx')):
                if nm in d: b[j]+=chave(d[nm],t)
            b[1]=max(0,b[1]); q[l]=tuple(b)
        h=A(q.get('bz',0)*190+q.get('by',0)*-60-q.get('n1',0)*.9+q.get('pit',0),q.get('vira',0)+q.get('gira',0)*2+q.get('rol',0)*.8)
        vel=np.zeros(2) if ant is None else (h-ant)*fps; ant=h
        for b,(k,c,g) in dict(jubA=(420,22,.6),jubB=(340,19,.9),jubC=(280,17,1.1),bib=(300,18,.9)).items():
            for _ in range(8): dt=1/fps/8; VV[b]+=(-k*M[b]-c*VV[b]-g*mola*vel*A(8,6))*dt; M[b]+=VV[b]*dt
            M[b]=np.clip(M[b],-26,26)
        env=min(1,t/.06)*min(1,(T-t)/.06) if T<1 else 1; q['juba']={b:(float(M[b][0]),float(M[b][1])) for b in M}; q['cau']=rabop(w0+TAU*t/2.4*(0 if T<1 else 2),chave(Kx.get('lev',[(0,0),(T,0)]),t),1.,chave(Kx.get('az',[(0,0),(T,0)]),t)); L.append(posa(q))
    return L,fps,False
def clipes():
    C={}; n=36; C['parado']=([posa(qparado(i/n)) for i in range(n)],15,True); n=16; C['correr']=([posa(qcorre(i/n)) for i in range(n)],n/.46,True)
    # bote: encolhe, salta esticado de boca aberta, fecha em .18, sacode a presa e recua
    fr=dict(y=[(0,0),(.07,0),(.17,-.36),(.27,-.36),(.36,0),(.40,0)],z=[(0,0),(.075,0),(.125,.20),(.175,.0),(.28,0),(.32,.07),(.37,0),(.40,0)],a=[(0,0),(.07,6),(.11,60),(.17,0),(.40,0)],d=[(0,0),(.08,0),(.11,40),(.17,0),(.40,0)],dob=[(0,0),(.07,8),(.115,55),(.165,4),(.28,6),(.32,30),(.38,0),(.40,0)],es=[(0,0),(.07,-6),(.14,20),(.18,12),(.30,0),(.40,0)])
    tr_=dict(y=[(0,0),(.13,0),(.22,-.20),(.27,-.20),(.35,0),(.40,0)],z=[(0,0),(.13,0),(.175,.07),(.22,0),(.27,0),(.31,.05),(.35,0),(.40,0)],a=[(0,0),(.07,4),(.14,46),(.18,30),(.22,0),(.40,0)],d=[(0,0),(.13,0),(.17,20),(.22,0),(.40,0)])
    C['g1']=clipe(.40,dict(by=[(0,0),(.07,.075),(.13,-.14),(.18,-.33),(.26,-.31),(.35,-.05),(.40,0)],bz=[(0,0),(.07,-.100),(.13,.055),(.18,-.045),(.26,-.060),(.33,.01),(.40,0)],pit=[(0,0),(.07,-7),(.125,15),(.18,-7),(.27,-5),(.40,0)],gar=[(0,0),(.07,24),(.13,-16),(.18,-6),(.28,8),(.40,0)],n1=[(0,0),(.07,-16),(.13,-6),(.18,20),(.27,16),(.40,0)],n2=[(0,0),(.07,-8),(.13,4),(.18,8),(.40,0)],cb=[(0,0),(.07,16),(.13,-14),(.18,4),(.40,0)],boca=[(0,3),(.07,14),(.14,46),(.165,40),(.18,2),(.24,4),(.30,10),(.40,3)],ore=[(0,0),(.06,30),(.28,38),(.40,0)],vira=[(0,0),(.18,0),(.215,24),(.255,-22),(.295,12),(.34,0),(.40,0)],incl=[(0,0),(.18,0),(.215,-16),(.255,14),(.30,-5),(.40,0)],lev=[(0,0),(.07,-14),(.15,44),(.24,20),(.40,0)],az=[(0,0),(.18,0),(.24,-16),(.30,10),(.40,0)]),{'FE':fr,'FD':{k:[(t*.97+.012 if 0<t<.4 else t,v*.92) for t,v in x] for k,x in fr.items()},'TE':tr_,'TD':{k:[(t*.97+.014 if 0<t<.4 else t,v) for t,v in x] for k,x in tr_.items()}},40)
    # nasce: enrolado no chao, sobe e sacode
    fn=dict(y=[(0,-.02),(.5,0)],dob=[(0,46),(.12,30),(.24,0),(.5,0)],es=[(0,8),(.22,0),(.5,0)],kx=[(0,.05),(.24,.01),(.5,0)]); ft=dict(y=[(0,-.10),(.16,-.06),(.24,0),(.5,0)],kx=[(0,.05),(.24,.0),(.5,0)])
    C['nasce']=clipe(.5,dict(bz=[(0,-.265),(.05,-.268),(.20,.045),(.28,-.012),(.5,0)],pit=[(0,-6),(.12,6),(.22,4),(.5,0)],gar=[(0,30),(.20,-6),(.30,0),(.5,0)],n1=[(0,20),(.06,22),(.20,-26),(.30,-4),(.5,0)],n2=[(0,8),(.20,-10),(.30,0),(.5,0)],cb=[(0,-12),(.06,-14),(.20,8),(.5,0)],boca=[(0,0),(.18,26),(.32,6),(.5,3)],ore=[(0,44),(.20,30),(.34,0),(.5,0)],rol=[(0,0),(.20,0),(.255,13),(.315,-12),(.375,8),(.43,-3),(.5,0)],vira=[(0,46),(.06,46),(.20,0),(.245,-22),(.305,22),(.365,-14),(.42,5),(.5,0)],incl=[(0,0),(.20,0),(.25,16),(.31,-16),(.37,9),(.5,0)],lev=[(0,24),(.22,26),(.5,0)],az=[(0,62),(.20,10),(.29,-22),(.37,16),(.44,-6),(.5,0)]),dict(FE=fn,FD=fn,TE=ft,TD=ft),30)
    # uiva: afunda um tico, ergue o focinho ao ceu, segura tremendo, volta
    tm=lambda a,b,c,amp:[(a+(b-a)*i/8,c+(amp if i%2 else -amp)) for i in range(9)]
    C['uiva']=clipe(1.2,dict(bz=[(0,0),(.16,-.045),(.40,.012),(.95,.010),(1.2,0)],by=[(0,0),(.16,-.01),(.40,.040),(.95,.040),(1.2,0)],pit=[(0,0),(.16,-5),(.40,9),(.95,9),(1.2,0)],gar=[(0,0),(.16,6),(.40,-14),(.95,-13),(1.2,0)],n1=[(0,0),(.16,18),(.40,-34),(.95,-34),(1.2,0)],n2=[(0,0),(.16,8),(.42,-20),(.95,-20),(1.2,0)],cb=[(0,0),(.16,6)]+tm(.44,.92,-10,1.3)+[(1.2,0)],boca=[(0,3),(.16,2),(.38,20)]+tm(.44,.92,25,2)+[(1.04,6),(1.2,3)],ore=[(0,0),(.34,40),(.95,42),(1.2,0)],lev=[(0,0),(.16,12),(.42,14),(.95,14),(1.2,0)]),{},30)
    return C
SK=list(C_)
if __name__=='__main__':
    a=sys.argv[1:] or ['malha','poses']
    if 'poses' in a: fera.poses('f_lobo',{k:tuple(np.array(J3[k])*KE) for k in OSSOS},PAI,clipes())
    for k in SK:
        if 'malha' in a or k in a: faz(k)
    fera.testa('f_lobo',[k for k in SK if os.path.exists(fera.AQ+k+'.h3')],('parado','correr','g1','nasce','uiva'))
