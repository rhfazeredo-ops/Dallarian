# Estátuas do jogo: corpo dos heróis em pedra (malhas exportadas por heroi30/pose_malha.py) sobre pedestais. Gera estatuas.png + estatuas_i.json {nome:[x,w,h,ax,ay]}
import os,sys; MODO=[a for a in sys.argv[1:] if a in('t','r')]; os.environ['TAM']='1500x1000'; sys.argv=['estatuas.py']+MODO
from kit import *
import numpy as np
random.seed(7); chao(lambda x,y,r:((90,120,80),0)); COL.clear(); BR.clear()
S3=lambda n,cs:[M3('%s%d'%(n,i),*c,1.6) for i,c in enumerate(cs)]
PEDR=dict(marmore=S3('mar',[[(92,96,122),(106,112,138),(120,126,152)],[(142,146,168),(158,162,182),(172,176,194)],[(182,184,200),(196,198,210),(210,210,218)]]),
 lua=S3('lua',[[(92,96,150),(106,112,166),(120,128,180)],[(140,150,200),(156,168,214),(172,184,226)],[(172,188,228),(186,200,236),(200,212,242)]]),
 sol=S3('sol',[[(150,120,96),(168,136,106),(184,152,118)],[(204,178,140),(218,194,154),(230,208,170)],[(218,200,164),(228,212,178),(238,224,194)]]),
 orc=S3('orc',[[(92,58,54),(108,68,60),(124,80,68)],[(136,92,76),(154,106,86),(170,120,96)],[(186,140,112),(202,156,126),(216,172,140)]]),
 areia=S3('are',[[(142,106,70),(158,120,80),(172,134,92)],[(188,150,102),(204,166,116),(218,182,130)],[(222,190,140),(234,204,156),(244,218,174)]]),
 gelo=S3('gel',[[(78,90,132),(90,104,148),(104,118,164)],[(118,134,180),(134,150,196),(150,166,210)],[(170,186,224),(180,196,232),(194,208,238)]]),
 basalto=S3('bas',[[(58,50,60),(70,60,70),(82,72,82)],[(94,84,96),(108,96,108),(122,110,122)],[(136,124,134),(152,140,148),(168,156,162)]]))
OU=mat('ouroe',(236,182,76)); OUC=mat('ouroec',(255,216,118)); LZA=mat('luza',(130,226,255)); LZO=mat('luzo',(255,190,70)); LZV=mat('luzv',(255,110,60)); MUS=M3('musg',(58,104,58),(80,132,66),(108,160,80),4)
def corpo(s,arq,x,y,z,e,pd,gira=0,ouro=1,luz=None,corta=None,fora=()):
    d=np.load('/tmp/est/'+arq+'.npz') if os.path.exists('/tmp/est/'+arq+'.npz') else np.load('estatuas_malha/'+arq+'.npz'); V=d['V'].copy(); c,q=math.cos(gira),math.sin(gira); V=np.stack([V[:,0]*c-V[:,1]*q,V[:,0]*q+V[:,1]*c,V[:,2]],1); nm=list(d['nm']); L=d['cor']@np.array([.3,.59,.11]); ms=PEDR[pd]
    def cor(k):
        n=nm[k]
        if n in('gema','luz','energia') : return luz or ms[2]
        if n in('ouro','ouroc') and ouro: return OU if n=='ouro' else OUC
        if n in('pele','pele2'): return ms[1] if pd in('orc','basalto') else ms[2]
        return ms[0 if L[k]<78 else 1 if L[k]<168 else 2]
    mt=[cor(k) for k in range(len(nm))]; b=len(s.v); W=V*e+np.array([x,y,z]); s.v+=[tuple(map(float,p)) for p in W]; cs={}
    for f,k,o in zip(d['F'],d['K'],d['O']):
        if nm[k] in fora or corta and max(V[f,2])>corta and abs(V[f,0]).max()<.32: continue
        m=mt[k]; m in s.M or s.M.append(m); s.f.append(tuple(int(b+q) for q in f)); s.m.append(s.M.index(m)); s.i.append(cs.setdefault(int(o),tuple(random.random() for _ in range(3)))); s.u.append(None)
def pena(s,p,d,L,w,m,n=(0,-1,0)):   # uma pena: folha com quilha
    p,d=Vector(p),Vector(d).normalized(); n=Vector(n); l=d.cross(n).normalized()*w; q=n*.035; s.add([p-l*.5,p+d*L*.55-l,p+d*L,p+d*L*.55+l,p+l*.5,p+d*L*.3+q*1.6,p+d*L*.75+q],[(0,1,5),(1,6,5),(1,2,6),(2,3,6),(3,5,6),(3,4,5),(4,0,5)],m)
def asas(s,x,y,z,e,pd,abre=1,ouro=0):   # três fileiras de penas em leque
    ms=PEDR[pd]
    for l in(-1,1):
        B=[Vector((x+l*(.1+.95*t*abre)*e,y+.12+.1*t,z+(.75*math.sin(t*2.0))*e)) for t in[k/9 for k in range(10)]]
        for fila,(L,w,m,dy) in enumerate(((1.25,.105,ms[0],.09),(.85,.1,ms[1],.03),(.48,.085,ms[2],-.03))):
            for k,p in enumerate(B):
                t=k/9; a=-math.pi/2+(.05+1.0*t**1.5)*1; pena(s,(p.x,p.y+dy,p.z),(l*math.cos(a),0,math.sin(a)),L*e*(.62+.5*t),w*e,m)
        for a,b in zip(B,B[1:]): s.linha([(a.x,a.y-.04,a.z),(b.x,b.y-.04,b.z)],.075*e,OU if ouro else ms[2],8)
def base(s,x,y,pd,w=1.55,h=.62,ouro=1,redonda=0):   # pedestal com degrau, moldura e friso
    ms=PEDR[pd]
    if redonda: s.cil(x,y,0,w*.56,.16,ms[0],w*.54,18).cil(x,y,.16,w*.46,h-.28,ms[1],w*.44,18).cil(x,y,h-.12,w*.5,.12,ms[2],w*.5,18); ouro and s.cil(x,y,h-.2,w*.47,.07,OU,w*.47,18); return h
    s.cx(x,y,.09,w,w*.8,.18,ms[0]).cx(x,y,.18+(h-.32)/2,w*.82,w*.64,h-.32,ms[1]).cx(x,y,h-.07,w*.94,w*.74,.14,ms[2]); yf=y-w*.32
    ouro and s.cx(x,yf-.02,.18+(h-.32)/2,w*.5,.04,(h-.32)*.62,OU).cx(x,yf-.04,.18+(h-.32)/2,w*.44,.04,(h-.32)*.42,ms[0]); [s.cx(x+l*w*.4,yf-.02,.18+(h-.32)/2,.12,.08,h-.32,ms[2]) for l in(-1,1)]; return h
def musgo(s,x,y,w,n=5): [s.pedra(x+rs(-w/2,w/2),y-w*.4+rs(-.03,.03),rs(.02,.2),(rs(.08,.16),.06,.06),MUS,.4,1) for _ in range(n)]
LUZ_=mat('luaz',(214,232,255))
def orbe(s,x,y,z,c,r=.13): s.pedra(x,y,z,(r,r,r),c,.02,2)
Z=[]
def fim(s,n,x,y): s.fecha('E_'+n,y); Z.append((n,x,y))
# ---- 30/dez/2026: figuras lisas (heróis low poly em pedra), manto com dobras e asas novas
def corpo5(s,arq,x,y,z,e,pd,fora=(),gira=0,ouro=1,luz=None,so=None):
    d=np.load('estatuas_malha/lp_'+arq+'.npz'); V=d['V'].copy(); c,q=math.cos(gira),math.sin(gira); V=np.stack([V[:,0]*c-V[:,1]*q,V[:,0]*q+V[:,1]*c,V[:,2]],1)*e+np.array([x,y,z]); ms=PEDR[pd]; b=len(s.v); s.v+=[tuple(map(float,p)) for p in V]
    for f,k,g in zip(d['F'],d['C'],d['G']):
        if g in fora or any(g.startswith(q) for q in fora) or so and g not in so: continue
        L=float(k@np.array([.3,.59,.11])); sat=(k.max()-k.min())/(k.max()+1e-6); au=sat>.55 and k[0]>.55 and k[1]>.38 and k[2]<.45 and g[:3] not in('cab','ros','mao','ore','olh','bra'); az=k[2]>k[0]*1.8 and k[2]>.55 and k[1]>.5
        m=OU if au and ouro else luz if az and luz else ms[0 if L<.24 else 1 if L<.50 else 2]; m in s.M or s.M.append(m); f=[int(t) for t in f if t>=0]; s.f.append(tuple(b+t for t in f)); s.m.append(s.M.index(m)); s.i.append((0,0,0)); s.u.append(None)
def manto5(s,x,y,z0,z1,r0,r1,pd,n=30,k=9,ab=.32):   # saia de pedra com dobras fundas, aberta na frente do chão
    ms=PEDR[pd]; H=9; P=[]
    for j in range(H+1):
        t=j/H; z=z1+(z0-z1)*t; r=r1+(r0-r1)*t**.8
        for i in range(n): a=i*math.tau/n; q=r*(1+ab*t*(.5*math.cos(a*k)+.18*math.cos(a*k*2+1)))+.02*t; P.append((x+math.cos(a)*q*1.06,y+math.sin(a)*q*.86-.05*t,z))
    for j in range(H):
        for i in range(n):
            a=(i+.5)*math.tau/n; d=math.cos(a*k); m=ms[2] if d>.25 else ms[1] if d>-.45 else ms[0]; s.add([P[j*n+i],P[j*n+(i+1)%n],P[(j+1)*n+(i+1)%n],P[(j+1)*n+i]],[(0,3,2,1)],m)
def pena5(s,p,d,L,w,m,m2,n):   # pena larga com ponta redonda e quilha
    p,d=Vector(p),Vector(d).normalized(); n=Vector(n).normalized(); l=d.cross(n).normalized(); q=n*(w*.32); A=[(-.34,.0),(-.52,.35),(-.50,.72),(-.30,.93),(0,1.0),(.30,.93),(.50,.72),(.52,.35),(.34,.0)]; V=[p+l*w*a+d*L*b for a,b in A]+[p+q,p+d*L*.5+q*1.25,p+d*L*.9+q*.7]; s.add(V,[(0,1,10,9),(1,2,10),(2,3,11,10),(3,4,11)],m).add(V,[(8,9,10,7),(7,10,6),(6,10,11,5),(5,11,4)],m2)
def asas5(s,x,y,z,e,pd,ouro=1,ab=1.0):   # asa erguida: braço sobe em arco e as penas compridas caem em leque
    ms=PEDR[pd]
    for l in(-1,1):
        arc_=lambda t:Vector((x+l*(.10+1.02*t*ab)*e,y+.10+.20*t,z+(1.05*math.sin(min(1,t*1.12)*math.pi*.56)+.05)*e))
        for fila,(n,L,w,dy,t0,ma,mb) in enumerate(((11,1.55,.175,.10,.04,ms[1],ms[0]),(10,1.02,.165,.03,.02,ms[2],ms[1]),(9,.60,.15,-.04,.0,ms[2],ms[2]))):
            for k in range(n):
                t=t0+(1-t0)*k/(n-1); p=arc_(t); a=-math.pi/2+(-.10+1.02*t**1.6); LL=L*e*(.62+.46*math.sin(min(1,t*1.05)*math.pi*.62)); pena5(s,(p.x,p.y+dy,p.z+.02),(l*math.cos(a),.10,math.sin(a)),LL,w*e,ma if l<0 else mb,mb if l<0 else ma,(-l*.22,-1,.18))
        Q=[arc_(k/10) for k in range(11)]
        for i,(a,b) in enumerate(zip(Q,Q[1:])): s.linha([(a.x,a.y-.09,a.z+.02),(b.x,b.y-.09,b.z+.02)],(.10-.005*i)*e,ms[2],8)
        if ouro: [s.linha([(a.x,a.y-.165,a.z+.03),(b.x,b.y-.165,b.z+.03)],.028*e,OU,6) for a,b in zip(Q,Q[1:])]; s.pedra(Q[-1].x,Q[-1].y-.08,Q[-1].z+.03,(.11*e,.09*e,.11*e),OU,.02,2)
def base5(s,x,y,pd,w=1.75,h=.86,ouro=1):   # pedestal oitavado em três degraus, com placa
    ms=PEDR[pd]; T=math.pi/8; r=w/2; s.cil(x,y,0,r*1.16,.14,ms[0],r*1.12,8,rz=T).cil(x,y,.14,r*1.0,.14,ms[1],r*.96,8,rz=T).cil(x,y,.28,r*.80,h-.46,ms[1],r*.76,8,rz=T).cil(x,y,h-.20,r*.80,.08,OU if ouro else ms[0],r*.90,8,rz=T).cil(x,y,h-.12,r*.94,.12,ms[2],r*.90,8,rz=T)
    yf=y-r*.76; s.cx(x,yf+.0,.28+(h-.46)/2,r*.50,.05,(h-.46)*.62,OU if ouro else ms[0]).cx(x,yf-.03,.28+(h-.46)/2,r*.42,.05,(h-.46)*.42,ms[0]); return h
def halo5(s,x,y,z,r,m): Q=[(x+math.cos(k*math.tau/20)*r,y+math.sin(k*math.tau/20)*r*.8,z+math.sin(k*math.tau/20)*r*.35) for k in range(21)]; s.linha(Q,.035,m,7)
def anjo5(n,x,y,pd,tipo):
    s=Peca(); h=base5(s,x,y,pd,ouro=tipo!='orc'); e=1.16; z=h-.02; ms=PEDR[pd]
    if tipo=='orc': ex_orc(s,x,y,h); corpo(s,'thr',x,y,z,.95,pd,luz=LZV,ouro=0)
    else:
        asas5(s,x,y+.18,z+1.42*e,1.06,pd); f=('escudo','capa') if tipo!='sol' else ('capa',); f+=() if tipo!='luz' else ('orelha',)
        if tipo!='sol': f+=('perna','pe_','bota','saia','joelheira','quadril','canela','coxa'); manto5(s,x,y,z,z+.98*e,.56,.17,pd); s.cil(x,y+.01,z+.93*e,.20,.09,OU,.19,14)
        corpo5(s,'lya',x,y,z,e,pd,f,luz=LZA if tipo!='sol' else LZO); zc=z+1.72*e
        if tipo=='luz': halo5(s,x,y+.06,zc+.24,.27,OUC)
        if tipo=='lua': c=(x,y+.02,zc+.62); n_=18; P=[math.radians(-215+k*250/n_) for k in range(n_+1)]; R_l=lambda q:.66-.26*math.sin(math.pi*(q-P[0])/(P[-1]-P[0])); [s.add([(c[0]+math.cos(q)*r,c[1]+w,c[2]+math.sin(q)*r) for w in(0,.11) for q,r in((a,R_l(a)),(a,.66),(b,.66),(b,R_l(b)))],[(0,1,2,3),(1,5,6,2),(0,3,7,4)],LUZ_) for a,b in zip(P,P[1:])]; orbe(s,c[0],c[1],c[2]+.44,LZA,.14)
        if tipo=='sol':
            c=(x,y+.40,zc-.10); s.cil(c[0],c[1]+.06,c[2],.56,.08,OU,.56,24,rx=math.pi/2)
            for k in range(20): a=k*math.tau/20; L=1.04 if k%2==0 else .82; s.add([(c[0]+math.cos(a-.11)*.54,c[1],c[2]+math.sin(a-.11)*.54),(c[0]+math.cos(a+.11)*.54,c[1],c[2]+math.sin(a+.11)*.54),(c[0]+math.cos(a)*L,c[1]-.02,c[2]+math.sin(a)*L)],[(0,1,2)],OUC)
    musgo(s,x,y,1.5,4) if tipo in('luz','orc') else None; fim(s,n,x,y)
def anjo_(n,x,y,arq,pd,extra=None,e=.86,**k):
    s=Peca(); h=base(s,x,y,pd); extra and extra(s,x,y,h); corpo(s,arq,x,y,h-.02,e,pd,**k); musgo(s,x,y,1.4,4); fim(s,n,x,y)
def ex_luz(s,x,y,h): asas(s,x,y+.1,h+1.22,.95,'marmore',ouro=1); s.linha([(x+math.cos(a)*.3,y+.05,h+2.02+math.sin(a)*.09) for a in[k*math.tau/14 for k in range(15)]],.035,OUC,6)
def ex_lua(s,x,y,h):
    asas(s,x,y+.15,h+1.12,.85,'lua'); c=(x,y+.45,h+2.42); n=18; P=[math.radians(-215+k*250/n) for k in range(n+1)]   # crescente deitado atrás da cabeça
    for a,b in zip(P,P[1:]):
        ra,rb=[.62-.24*math.sin(math.pi*(q-P[0])/(P[-1]-P[0])) for q in(a,b)]; s.add([(c[0]+math.cos(q)*r,c[1]+w,c[2]+math.sin(q)*r) for w in(0,.1) for q,r in((a,ra),(a,.6),(b,.6),(b,rb))],[(0,1,2,3),(1,5,6,2),(0,3,7,4)],LUZ_)
    orbe(s,c[0],c[1],c[2]+.42,LZA,.13)
def ex_sol(s,x,y,h):
    asas(s,x,y+.1,h+1.18,.85,'sol'); c=(x,y+.4,h+1.75); s.cil(c[0],c[1]+.06,c[2],.52,.08,OU,.52,20,rx=math.pi/2)
    for k in range(16): a=k*math.tau/16; L=.95 if k%2==0 else .76; s.add([(c[0]+math.cos(a-.13)*.5,c[1],c[2]+math.sin(a-.13)*.5),(c[0]+math.cos(a+.13)*.5,c[1],c[2]+math.sin(a+.13)*.5),(c[0]+math.cos(a)*L,c[1],c[2]+math.sin(a)*L)],[(0,1,2)],OUC)
def ex_orc(s,x,y,h):   # asas de osso e presas do ancestral
    for l in(-1,1):
        for k in range(4): a=1.2-.42*k; L=1.35-.16*k; P=[(x+l*(.2+math.cos(a)*L*t),y+.35,h+1.05+math.sin(a)*L*t-(.35*t*t if k>1 else 0)) for t in(0,.35,.7,1)]; [s.linha([p,q],.085-.022*i,OSSO,7) for i,(p,q) in enumerate(zip(P,P[1:]))]
        s.linha([(x+l*.75,y-.45,.1),(x+l*.98,y-.5,.45),(x+l*.86,y-.55,.85)],.09,OSSO,7)
anjo5('anjo',-10.0,5.0,'marmore','luz'); anjo5('anjo_lua',-5.2,5.0,'lua','lua'); anjo5('anjo_sol',-.4,5.0,'sol','sol'); anjo5('anjo_orc',4.0,5.0,'orc','orc')
def guard(n,x,y,arq,pd,**k): s=Peca(); h=base(s,x,y,pd,1.35,.6,ouro=k.pop('fr',1)); corpo(s,arq,x,y,h-.02,k.pop('e',.82),pd,**k); musgo(s,x,y,1.2,3) if pd=='marmore' else None; fim(s,n,x,y)
def guard5(n,x,y,pd): s=Peca(); h=base5(s,x,y,pd,1.5,.7); corpo5(s,'dal',x,y,h-.02,1.06,pd,('capa',),luz=LZA); fim(s,n,x,y)
guard5('guarda',7.6,5.2,'marmore'); guard5('guarda_gelo',11.0,5.2,'gelo')
# tumba: guardião com cabeça de chacal
x,y=-10.4,-1.4; s=Peca(); h=base(s,x,y,'areia',1.3,.55); corpo(s,'lyae','','','') if 0 else corpo(s,'pal3',x,y,h-.02,.8,'areia',luz=LZO,corta=1.52) if os.path.exists('/tmp/est/pal3.npz') else None; A=PEDR['areia']; q=h+1.36
s.cil(x,y,q-.16,.15,.3,A[1],.13,10).pedra(x,y+.02,q+.24,(.2,.22,.2),A[2],.03).linha([(x,y-.08,q+.22),(x,y-.42,q+.12)],.1,A[2],8).pedra(x,y-.44,q+.12,(.07,.06,.06),A[0],.03)
for l in(-1,1): s.cil(x+l*.12,y+.06,q+.34,.085,.42,A[2],.01,6).cx(x+l*.2,y+.06,q-.02,.16,.24,.5,OU).cx(x+l*.2,y-.07,q-.02,.17,.03,.08,A[0]).cx(x+l*.2,y-.07,q-.17,.17,.03,.08,A[0]).pedra(x+l*.1,y-.17,q+.29,(.04,.03,.03),LZO,.02)
fim(s,'chacal',x,y)
guard('forja',-6.6,-1.4,'thr_a2','basalto',luz=LZV,fr=1,e=.8)
# rei da fonte de Aldren e a moça da fonte de Ribeira (só a figura e a coluna; a bacia já está no mapa)
AGM=mat('agm',(108,200,226)); ESP=mat('espu',(206,240,250)); m0,m1,m2=PEDR['marmore']
def jato(s,x,y,z,dx,dy,h,n=6): s.linha([(x+dx*t,y+dy*t,z+h*4*t*(1-t)-z*.55*t*t) for t in[k/n for k in range(n+1)]],.045,ESP,5)
x,y=-.4,-1.6; s=Peca(); s.cil(x,y,0,2.5,.55,m0,2.5,24).cil(x,y,.5,2.5,.1,m2,2.42,24).cil(x,y,.52,2.16,.1,AGM,2.16,24)
for k in range(8): a=k*math.tau/8+.39; s.cx(x+math.cos(a)*2.46,y+math.sin(a)*2.46,.42,.42,.42,.84,m1,rz=a).pedra(x+math.cos(a)*2.46,y+math.sin(a)*2.46,.96,(.17,.17,.17),OU,.02,2)
s.cil(x,y,.45,1.12,.2,m0,1.05,8).cil(x,y,.6,.95,.8,m1,.85,8).cil(x,y,1.38,1.06,.16,OU,1.02,8).cil(x,y,1.54,.86,.14,m2,.82,16)
for a in(-2.35,-1.57,-.79,.0,3.14): jato(s,x+math.cos(a)*.95,y+math.sin(a)*.95,1.1,math.cos(a)*.75,math.sin(a)*.75,.28)
corpo(s,'pal3',x,y,1.66,1.05,'marmore',luz=LZA); s.fecha('E_rei',y-2.4); Z.append(('rei',x,y))
x,y=5.2,-1.6; s=Peca(); s.cil(x,y,0,1.17,.5,PED2,1.17,18).cil(x,y,.46,1.17,.1,m2,1.12,18).cil(x,y,.47,.96,.1,AGM,.96,18).cil(x,y,.3,.42,.55,m1,.34,12).cil(x,y,.82,.5,.12,m2,.5,14); [jato(s,x+math.cos(a)*.42,y+math.sin(a)*.42,.86,math.cos(a)*.36,math.sin(a)*.36,.12) for a in(-2.6,-1.57,-.54)]
corpo(s,'aur0',x,y,.92,.62,'marmore',luz=LZA); s.fecha('E_moca',y-1.0); Z.append(('moca',x,y))
fecha('estatuas',lambda x,y:1,[(255,190,70),(130,226,255),(255,110,60),(236,182,76)],(8,-8),n=110)
if not TESTE:
    j=json.load(open('estatuas.json')); F=Image.open('estatuas_frente.png'); O={}; X=0; ims=[]
    for sx,sy,x,y,w,h,by,nm in j['pecas']:
        if nm[:2]!='E_': continue
        n,cx_,cy_=[q for q in Z if 'E_'+q[0]==nm][0]; ims.append(F.crop((sx,sy,sx+w,sy+h))); O[n]=[X,w,h,round(PX_(cx_)-x),round(PY_(cy_)-y)]; X+=w+2
    W=Image.new('RGBA',(X,max(i.height for i in ims))); X=0
    for i in ims: W.paste(i,(X,0)); X+=i.width+2
    W.save('estatuas.png'); json.dump(O,open('estatuas_i.json','w')); print(O,W.size)
