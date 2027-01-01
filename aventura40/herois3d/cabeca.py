"""Cabeca facetada + cabelo em blocos + maos. Medidas locais com origem na junta 'head' e escala B['cab'].
 cabeca(g,**rosto) ; cabelo com mecha(g,...) ; mao(g,l,forma)"""
from corpo import *
from bicho6 import placa,bloco,joia,espinho,folha,flor,botao,galho,escama,leque,ossinho,rolo,vira,bez,ESCUDO,HEXA,LOSANGO,CHAPA,BOLSO,PONTA,un,pesa
CABE={'head':1.}
class Cara:
    """rosto: larg, queixo(largura), maca, nariz, boca, sobr(altura do osso da testa), fem, raca='humano|elfo|orc'"""
    def __init__(s,g,raca='humano',fem=0,larg=1.,queixo=1.,nariz=1.,labio=1.,velho=0,tris=760,cache=None):
        s.g=g; s.o=g.J['head']; s.k=g.B['cab']; s.raca=raca; s.fem=fem; f=fem; e=raca=='elfo'; o=raca=='orc'; L=larg*(1-.06*f+.06*o); q=queixo*(1-.20*f-.08*e+.22*o); n=nariz*(1-.25*f+.12*o)
        V=[Elip((0,.014,.142),(.082*L,.100,.096+.006*e),{'head':1},k=.03),
           Loft([(-.022,.175,.066,.06,.068*L),(-.028,.120,.066,.06,.070*L),(-.030,.080,.064,.055,.066*L),(-.032,.045,.062+.004*o,.05,.054*q),(-.034,.016,.056+.008*o,.04,.040*q),(-.036,.002,.046+.008*o,.03,.030*q)],['head'],k=.03,pot=2.6,cap=.3),
           Elip((.030*L,-.086,.126),(.036,.016+.004*(1-f)+.005*o,.012+.003*o),{'head':1},k=.014,giro=-6,yaw=-14),
           Elip((.046*L,-.072,.082+.006*e),(.026,.022,.020),{'head':1},k=.022,yaw=-25),
           Elip((.048*q*L,-.012,.034),(.018,.038,.026),{'head':1},k=.025),
           Mem([(0,-.088,.120),(0,-.099-.003*n,.095),(0,-.103-.005*n,.074)],[(.010,.009*n),(.011,.011*n),(.012,.015*n)],(0,-1,0),['head'],k=.012,cap=.9),
           Elip((.012*n,-.094,.070),(.010*n,.012,.008),{'head':1},k=.008),
           Elip((.031*L,-.108,.104),(.021,.018,.0125),None,k=.010,tira=1),
           Elip((0,-.094-.002*o,.046),(.023*(1-.12*f),.013,.0068*labio*(1+.35*f)),{'head':1},k=.006),Elip((0,-.091-.003*o,.0345),(.019*(1-.10*f),.013,.0068*labio*(1+.4*f)),{'head':1},k=.006),
           Elip((0,-.084-.008*o,.010),(.020*q,.018,.016),{'head':1},k=.018)]
        if f: V.append(Elip((.038*L,-.060,.052),(.024,.030,.026),{'head':1},k=.022))
        if velho: V.append(Elip((.050*L,-.078,.060),(.012,.014,.022),None,k=.014,tira=1))
        s.c=CorpoH(V); pe=lambda P:.25+.65*((P[:,1]<-.055)&(P[:,2]>.0)&(P[:,2]<.145)&(np.abs(P[:,0])<.07)); v,F=s.c.malha(.0036,tris,pe,sig=.38,it=6,cache='/home/claude/her6/cache_cara'); s.V,s.F=v,F
    def m(s,P): return s.o+np.asarray(P,float)*s.k
    def poe(s,V,F,cl,tom=1.,W=None): return s.g.poe(s.m(V),F,cl,W or CABE,tom)
    def pele(s,cl='pele',labio='labio',pint=None,sem=None):
        """pint(C)->nome ou None por face (barba curta, pintura de guerra); sem(C)->mascara das faces que somem"""
        C=s.V[s.F].mean(1); k=np.ones(len(C),bool) if sem is None else ~sem(C); cs=[]
        for c in C:
            n=cl
            if c[1]<-.088 and abs(c[0])<.022 and .0285<c[2]<.0515 and labio: n=labio
            if pint:
                for q in np.atleast_1d(pint(c) or []): n=q
            cs.append(n)
        i=np.where(k)[0]; s.poe(s.V,[tuple(f) for f in s.F[i]],[cs[j] for j in i])
    def sup(s,x,z,off=0.,de=(0,0)): return s.c.raio((x,de[0],z),(0,-1,0),off,mx=.2)[0]
    def olhos(s,iris='iris',larg=.0185,alto=.0105,giro=None,x=.0325,z=.1035,cilio='cilio',branco='olho',brilho=0):
        """olho = placa de 3 camadas encostada na orbita: cilio, branco, iris"""
        e=s.raca=='elfo'; gi=(.12 if e else .05)+(.03 if s.fem else 0) if giro is None else giro; 
        for g in(-1,1):
            q=s.c.raio((x*g,.0,z),(0,-1,0),.0,mx=.2)[0]; y=q[1]-.0035; 
            def ol(a,b,dy,dz=0,n=8,corta=1.,dx=0): return [(q[0]+g*(dx+a*math.cos(t)),y-dy+.55*abs(a*math.cos(t)+dx)*(1 if math.cos(t)>0 else -.15)*.7,z+dz+b*math.sin(t)*(1. if math.sin(t)>0 else corta)+gi*a*math.cos(t)) for t in(TAU*i/n for i in range(n))]
            def chapa(P,cl,tom=1.): s.poe(P,[tuple(range(len(P))) if g<0 else tuple(range(len(P)))[::-1]],cl,tom)
            chapa(ol(larg*1.16,alto*1.34,0,.0016,corta=.75),cilio); 
            if brilho: chapa(ol(larg*.98,alto,.0008,0,corta=.85),iris); continue
            chapa(ol(larg,alto,.0008,0,corta=.85),branco); chapa(ol(larg*.50,alto*.98,.0016,.0,8,.9,-.0012),iris); chapa(ol(larg*.22,alto*.50,.0022,.0,6,1,-.0012),'pupila')
    def sobrancelha(s,cl='cabelo',h=.0062,sobe=.006,x0=.011,x1=.056,z=.1215,grossa=1.):
        for g in(-1,1):
            P=[]
            for i,t in enumerate(np.linspace(0,1,4)): xx=x0+(x1-x0)*t; zz=z+sobe*math.sin(t*2.3)+(.0 if s.raca!='orc' else .006*t-.003)+(.012*t*t if s.raca=='elfo' else 0); q=s.c.raio((xx*g,0,zz),(0,-1,.0),.0,mx=.2)[0]; P.append(q)
            w=[.7,1.,.8,.25]; a=[(p[0],p[1]-.0022,p[2]+h*grossa*k*.6) for p,k in zip(P,w)]; b=[(p[0],p[1]-.0030,p[2]-h*grossa*k*.5) for p,k in zip(P,w)]; V,F=grade([a,b]); V=np.array(V); F=[f if g>0 else f[::-1] for f in F]; s.poe(V,F,cl); 
            if s.raca=='elfo' and s.fem==0 and grossa>1.3: pass
    def orelhas(s,cl='pele',dentro='pele2',comp=None,abre=None,sobe=None):
        """elfo: comprida; orc: media pontuda; humano: curta"""
        r=s.raca; comp=comp or dict(humano=.055,elfo=.175,orc=.105)[r]; sobe=dict(humano=.030,elfo=.085,orc=.050)[r] if sobe is None else sobe; abre=dict(humano=.016,elfo=.145,orc=.085)[r] if abre is None else abre; h=.030 if r=='humano' else .027
        for g in(-1,1):
            b=A(.073*g,.012,.098); pt=b+A(g*abre,.030 if r!='humano' else .022,sobe if r!='humano' else .030); d=pt-b; up=un(A(0,0,1)-un(d)*un(d)[2]); n=un(np.cross(d,up))*g; n=n if n[1]<0 else -n
            if r=='humano': L=[(0,-.020,.0),(.25,.002,.007),(.75,.018,.009),(1.1,.014,.008),(1.0,-.010,.006),(.35,-.026,.003)]
            else: L=[(-.02,.017,.0),(.22,.022,.006),(.55,.014,.005),(1.,.0,.0),(.60,-.011,.004),(.25,-.019,.006),(-.02,-.022,.0)]
            P=[b+d*t+up*u for t,u,_ in L]; m=len(P); F_=[p+n*.005 for p in P]; B_=[p-n*.007 for p in P]; ce=b+d*(.45 if r!='humano' else .55)+n*-.001+up*.002; V=np.array(F_+B_+[ce,b+d*.4-n*.012]); F=[(i,(i+1)%m,2*m) for i in range(m)]+[((i+1)%m+m,i+m,2*m+1) for i in range(m)]+[((i+1)%m,i,i+m,(i+1)%m+m) for i in range(m)]
            c0=V[F[0][0]]; nn=np.cross(V[F[0][1]]-c0,V[F[0][2]]-c0); F=F if nn@n>0 else [f[::-1] for f in F]; s.poe(V,F,[dentro]*m+[cl]*(2*m))
    def presas(s,cl='osso',h=.030,x=.021,r=.0062,fora=.006):
        for g in(-1,1): q=s.sup(x*g,.036,-.002); a,b=s.m(q-A(0,0,.010)),s.m(q+A(g*fora,-.010,h)); espinho(s.g,a,b,r*s.k,cl,CABE,5,s.m(q+A(g*fora*1.5,-.013,h*.35)),.15)
    def fio(s,P,larg,esp,cl,fora=None,perfil=(.75,1.,1.,.9,.62,.14),tom=None,W=None,n=None,topo=1.12,lado=None):
        """bloco de cabelo: P pontos locais (curva), largura e espessura; secao em telhado com 2 tons (claro na crista). fora = direcao para fora; W pesos ou nome do osso mole da ponta"""
        P=np.asarray(P,float); n=n or max(5,len(P)*2); Q,_=curva(P,max(2,int(math.ceil(n/(len(P)-1))))); Q=Q[np.linspace(0,len(Q)-1,n).round().astype(int)]; fo=Q-A(0,.01,.09) if fora is None else np.broadcast_to(A(*fora),Q.shape).copy(); d=np.gradient(Q,axis=0); L=np.cross(d,fo) if lado is None else np.broadcast_to(A(*lado),Q.shape); K,F=mecha(larg,esp,n,perfil); V=veste(K,Q,L,fo); k=(n-1)*4
        tons=[(.90,topo,1.,.66)[i%4]*(1.03 if (i//4)%2 else .97)*(1-.10*(i//4)/(n-1)) for i in range(k)]+[.9,.8]; V,F=V,vira_(V,F); ww=CABE
        if W is not None:
            if isinstance(W,str): u=np.repeat(np.linspace(0,1,n),4); a=np.clip((u-.25)/.6,0,1); ww={'head':1-a,W:a}
            else: ww=W(np.repeat(np.linspace(0,1,n),4)) if callable(W) else W
        s.g.poe(s.m(V),F,cl,ww,tons if tom is None else [t*tom for t in tons])
    def calota(s,cl,cond,off=.012,tom=1.):
        """couro cabeludo: faces da cabeca onde cond(C), afastadas"""
        C=s.V[s.F].mean(1); i=np.where(cond(C))[0]; u,j=np.unique(s.F[i],return_inverse=True); j=j.reshape(-1,3); N=s.c.normal(s.V[u]); V=s.V[u]+N*off; e={(a,b) for t in j for a,b in((t[0],t[1]),(t[1],t[2]),(t[2],t[0]))}; L=[(a,b) for a,b in e if (b,a) not in e]; s.poe(V,[tuple(t) for t in j],cl,[tom*(1.06 if q%3 else .94) for q in range(len(j))]); q=sorted({x for ab in L for x in ab}); ix={x:k for k,x in enumerate(q)}; n=len(q); s.poe(np.vstack([V[q],s.V[u][q]-N[q]*.003]),[(ix[b],ix[a],ix[a]+n,ix[b]+n) for a,b in L],cl,.72)
def vira_(V,F):
    """garante faces para fora num tubo/mecha fechado (volume assinado)"""
    V=np.asarray(V); v=0
    for f in F:
        a=V[f[0]]
        for i in range(1,len(f)-1): v+=np.dot(a,np.cross(V[f[i]],V[f[i+1]]))
    return F if v>0 else [f[::-1] for f in F]
def mao(g,l,forma='punho',cl='pele',unha=None,luva=None,esp=0.,garra=None):
    """mao em blocos. forma: 'punho' (segura cabo), 'aberta' (magia), 'solta' (meio fechada). cl = pele/luva; garra=(classe,comp) poe garras"""
    s=1 if l=='l' else -1; k=g.B['mao']*(1+esp); o=g.J['hand_'+l]; W={'hand_'+l:1.}; M=lambda P:o+np.asarray(P,float)*A(s,1,1)*k
    def poe(V,F,c,t=1.): V=M(V); g.poe(V,vira_(V,F) ,c,W,t)
    def seg(P,w,h,c,t=1.):   # dedo: secao quadrada chanfrada ao longo de P
        P=np.asarray(P,float); n=len(P); d=np.gradient(P,axis=0); d/=np.linalg.norm(d,axis=1,keepdims=True); Y=A(0,1,0); R=[]
        for i in range(n): b=un(Y-d[i]*(Y@d[i])); u=np.cross(b,d[i]); ww,hh=w[i],h[i]; R.append([P[i]+b*ww*a+u*hh*q for a,q in((-1,-.55),(-.55,-1),(.55,-1),(1,-.55),(1,.5),(.6,1),(-.6,1),(-1,.5))])
        V,F=grade(R,1); F=F+[tuple(range(8))[::-1],tuple((n-1)*8+j for j in range(8))]; poe(V,F,c,t)
    # palma
    V,F=grade([[(x,y*a,z*b+zc) for a,b in((-1,-.6),(-.7,-1),(.7,-1),(1,-.6),(1,.6),(.75,1),(-.75,1),(-1,.6))] for x,y,z,zc in((-.010,.030,.022,0),(.020,.036,.021,-.002),(.060,.041,.019,-.004),(.084,.040,.016,-.004))],1); F=F+[tuple(range(8))[::-1],tuple(24+j for j in range(8))]; poe(V,F,cl)
    if forma=='punho': D=[(.080,.004),(.110,-.006),(.116,-.032),(.098,-.056),(.072,-.050)]; PO=[(.022,-.036,-.012),(.046,-.052,-.030),(.074,-.050,-.050),(.096,-.040,-.055)]
    elif forma=='solta': D=[(.080,.002),(.112,-.006),(.136,-.024),(.142,-.048),(.134,-.062)]; PO=[(.020,-.034,-.010),(.048,-.056,-.022),(.078,-.062,-.036),(.100,-.060,-.046)]
    else: D=[(.080,.0),(.114,-.001),(.146,-.006),(.170,-.014),(.180,-.018)]; PO=[(.018,-.034,-.008),(.042,-.062,-.012),(.066,-.084,-.014),(.086,-.098,-.012)]
    for i,y in enumerate((-.0315,-.0105,.0105,.0310)):
        c=(.94,1.06,1.,.84)[i]; ab=(0 if forma=='punho' else (y*(.55 if forma=='aberta' else .15))); P=[(.080+(x-.080)*c,y+ab*(x-.080)/.1,z+(.002 if i in(1,2) else -.002)+(0 if forma!='aberta' else (.0,.004,.002,-.006)[i]*(x-.08)*10)) for x,z in D]; w=.0098*(.9 if i==3 else 1); seg(P,[w,w*1.02,w*.96,w*.9,w*.62],[.0105,.0110,.0100,.0090,.006],cl,1.03 if i%2 else .96)
        if garra: p=M(P[-2 if forma=='punho' else -1]); q=M(np.array(P[-1])+A(.055 if forma!='punho' else .10,0,-.03)*garra[1]/.06); espinho(g,p,q,.0095*k,garra[0],W,5,(p+q)/2+A(0,0,.016)*k,.1)
    seg(PO,[.013,.0125,.0115,.007],[.014,.0125,.011,.007],cl,.98)
