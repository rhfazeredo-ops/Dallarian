from luz import *
from asas import asa
import asas
def fenix(f):
    """voando para -y; asas abertas na horizontal, 3 plumas de cauda"""
    w=TAU*f; m=L(); b=.035*math.sin(w+math.pi); G=lambda x,s,z:V(x,-s,z+b)
    m.junta(tub([G(0,-.20,.0),G(0,-.10,.01),G(0,.03,.015),G(0,.14,.03),G(0,.22,.075),G(0,.27,.12)],[(.035,.03),(.075,.065),(.098,.088),(.085,.080),(.056,.056),(.045,.046)],8,[.10,.30,.46,.58,.62,.62]))
    m.junta(tub([G(0,.25,.125),G(0,.29,.15),G(0,.345,.152),G(0,.385,.142)],[(.040,.040),(.062,.060),(.052,.048),(.030,.028)],6,[.62,.78,.85,.75]))   # cabeca
    m.junta(tub([G(0,.37,.142),G(0,.43,.135),G(0,.485,.098)],[(.030,.030),(.022,.026),(.004,.006)],6,[.25,.12,-.05]))   # bico curvo
    for x in(1,-1): m.junta(lam(G(x*.050,.325,.165),G(0,1,.1)-V(0,0,b),V(x,0,.5),.045,.026,.35,BLOCO,(-.45,-.45),0,(1,1)))
    for i,x in enumerate((0,1,-1)): m.junta(lam(G(x*.022,.29,.195),V(x*.42,.50-.1*abs(x),.80-.1*abs(x)),V(1,0,0) if 0 else V(0,-.6,.75),.25-.06*abs(x),.075,.25,CHAMA,(.95,.15),-.25,(1,.6),onda=.02,fase=w+i*2))   # crista
    for i in range(5): a=(i-2)*.42; m.junta(lam(G(.05*math.sin(a),.06,.02),V(math.sin(a)*.6,.9,-.12),V(0,.1,1),.24,.10,.18,CHAMA,(.85,.30),-.25,(1,.8)))   # manto das costas
    for i,(x,co) in enumerate(((0,.86),(1,.70),(-1,.70))):   # cauda: pluma longa em S, com gota de fogo na ponta
        n=9; C=[]; 
        for j in range(n+1): t=j/n; C.append(G(x*(.03+.20*t**1.2)+.055*t*math.sin(w-t*4.2+i*1.3),-.17-co*t,.0+.05*math.sin(w-t*4+1)*t-.05*t))
        W=[.030,.050,.056,.050,.044,.054,.070,.056,.030,.003]; k=[.70,.72,.66,.56,.50,.60,.66,.42,.18,.0]; al=[1,1,1,.98,.95,.93,.92,.85,.72,.5]; R=[];K=[];A=[]
        for j,c in enumerate(C): d=un(C[min(j+1,n)]-C[max(j-1,0)]); s=un(np.cross(d,V(0,0,1))); h=W[j]*.38; R.append([c-s*W[j],c+V(0,0,h),c+s*W[j],c-V(0,0,h)]); K.append([k[j]-.36,k[j]+.12,k[j]-.36,k[j]]); A.append([al[j]]*4)
        m.junta(aneis(R,K,A))
        for j,s in((1,1),(2,-1),(3,1),(4,-1),(5,1),(6,-1),(7,1)): d=un(C[j+1]-C[j]); q=np.cross(d,V(0,0,1)); m.junta(lam(C[j],d+q*s*.55,V(0,0,1),.20,.070,.2,CHAMA,(.52,.02),-.2,(.95,.5),onda=.02,fase=w+j))   # labaredas soltas da pluma
    # asas: a mesma asa de fogo deitada na horizontal
    e=.50; a=asa(f,fogo=True,esc=1.,base=V(0,0,0),amp=0); Q=L(); Q.K=a.K;Q.A=a.A;Q.F=a.F; fl=math.sin(w)
    for p in a.P:
        r=max(p[0],0)*e; up=-p[1]*e*.6; fw=(p[2]*.80-.22)*e; an=math.radians(6+30*fl)+math.radians(26)*min(r/.8,1)*math.sin(w-1.0); Q.P.append(V(.05+r*math.cos(an)-up*math.sin(an),-(.10+fw)+.0,.05+b+r*math.sin(an)+up*math.cos(an)))
    m.junta(Q); m.junta(Q.esp()); return m
if __name__=='__main__':
    t='t' in sys.argv; M=[fenix(i/6) for i in range(6)]; print('env',[round(2*max(p[0] for p in q.P),2) for q in M])
    # rumo r: angulo NA TELA de 22,5*r horario a partir da direita -> giro no chao
    gi=[]
    for r in range(16): a=math.radians(22.5*r); gi.append(90-math.degrees(math.atan2(math.sin(a)/SE,math.cos(a))))
    folha('fenix',M,gi,FOGO,24 if t else 48,ao=.25,dist=.05,luz=.18,frente=.14,so={(0,0),(1,1),(2,2),(4,0),(6,3),(8,4),(10,0),(12,0),(14,5),(0,2),(0,4),(4,4)} if t else None)
