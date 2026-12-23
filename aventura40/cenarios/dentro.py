import os,sys; QUAL=sys.argv[1]; os.environ['TAM']='756x648' if QUAL=='catedral' else '540x432'; os.environ['CENTRO']='1.3' if QUAL=='catedral' else '.95'
from nat import *
random.seed(3); sol.data.energy=2.6; sol.rotation_euler=(math.radians(34),math.radians(-20),0)
ESCURO=mat('escuro',(24,18,30)); OURO=mat('ouro',(236,182,76)); VERM_=matr('verm',[(140,40,48),(166,52,56),(186,70,66)],3); VERM2=mat('verm2',(214,150,72)); LEN=mat('len',(238,232,220)); COB=mat('cob',(74,112,176)); VIT=mat('vit',(120,200,240)); GAR=[mat('g%d'%i,c) for i,c in enumerate(((92,160,96),(196,84,70),(96,130,200),(226,180,90)))]
W,D,Hh=dict(casa=(4.4,3.0,2.1),capela=(3.4,3.6,2.8),taverna=(5.2,3.4,2.1),loja=(4.4,2.9,2.1),botica=(3.8,2.9,2.1),ferraria=(4.8,3.2,2.2),catedral=(6.6,6.4,3.2))[QUAL]; PO=dict(casa=0,capela=0,taverna=1.4,loja=0,botica=0,ferraria=0,catedral=0)[QUAL]; IGR=QUAL in('capela','catedral')
s=Peca()   # piso
if QUAL=='ferraria':
    for i in range(10):
        for j in range(7): s.cx(-W/2+.24+i*.48,-D/2+.23+j*.457,-.05,.46,.44,.1,PED if (i*7+j*3)%5 else PED2)
elif IGR:
    for i in range(math.ceil(W/.425-1e-6)):
        for j in range(math.ceil(D/.45-1e-6)): s.cx(-W/2+.21+i*.425,-D/2+.225+j*.45,-.05,.41,.435,.1,PED2 if (i+j)%2 else PED)
    s.cx(0,-.15,.01,.8,D-.4,.03,VERM_); [s.cx(l*.36,-.15,.02,.05,D-.4,.03,OURO) for l in(-1,1)]
else:
    for j in range(int(D/.25)): 
        x=-W/2
        while x<W/2-.01: L=min(rs(.9,1.6),W/2-x); s.cx(x+L/2,-D/2+.125+j*.25,-.05,L-.015,.24,.1,MAD); x+=L
s.cx(PO,-D/2-.2,-.05,.9,.45,.1,PED2); s.fecha('piso')
s=Peca().cx(0,D/2+.08,Hh/2,W+.3,.16,Hh,PAR).cx(0,D/2-.01,.12,W,.05,.24,MAE).cx(0,D/2-.01,Hh-.08,W+.3,.08,.16,MAE).cx(0,D/2+.08,Hh+.04,W+.34,.2,.1,MAE)
for k in range(4): s.cx(-W/2+.06+k*(W-.12)/3,D/2-.02,Hh/2,.11,.06,Hh,MAE)
s.fecha('parede')
for l in(-1,1): Peca().cx(l*(W/2+.08),0,Hh/2-.02,.16,D+.2,Hh,PAR).cx(l*(W/2+.08),0,Hh+.04,.2,D+.3,.1,MAE).fecha('lado',-D/2-.1)
for a,b in((-W/2-.16,PO-.48),(PO+.48,W/2+.16)): Peca().cx((a+b)/2,-D/2-.08,.13,b-a,.16,.26,PED2).cx((a+b)/2,-D/2-.08,.29,b-a,.2,.07,MAE).fecha('frente',-D/2-.1); COL.append(['r',a,-D/2-.2,b,-D/2+.02])
def janela(x,z=1.35,m=VID): Peca().cx(x,D/2-.04,z,.74,.06,.7,MAE).cx(x,D/2-.07,z,.58,.06,.54,m).cx(x,D/2-.1,z,.05,.04,.54,MAE).cx(x,D/2-.1,z,.58,.04,.05,MAE).fecha('janela'); BR.append((x,D/2,z,'l'))
def mesa(x,y,w=.8,d=.5,h=.46,nome='mesa',cima=None):
    s=Peca().cx(x,y,h,w,d,.06,MAD); [s.cx(x+a*(w/2-.07),y+b*(d/2-.07),h/2,.07,.07,h,MAE) for a in(-1,1) for b in(-1,1)]; cima and cima(s,x,y,h+.03); s.fecha(nome,y-d/2,['r',x-w/2,y-d/2,x+w/2,y+d/2])
def cadeira(x,y,enc=1): s=Peca().cx(x,y,.26,.28,.28,.05,MAD); [s.cx(x+a*.11,y+b*.11,.13,.05,.05,.26,MAE) for a in(-1,1) for b in(-1,1)]; enc and s.cx(x,y+.12*enc,.45,.28,.05,.34,MAD); s.fecha('cadeira',y-.14,['c',x,y,.15])
def lareira(x):
    y=D/2-.24; s=Peca().cx(x,y,.55,1.05,.46,1.1,PED).cx(x,y+.05,1.6,.7,.36,1.1,PED).cx(x,y-.04,1.12,1.2,.52,.1,MAE).cx(x,y-.2,.36,.6,.12,.6,ESCURO).cil(x,y-.24,.08,.16,.4,FOGO,0,7).linha([(x-.2,y-.26,.08),(x+.2,y-.26,.08)],.05,TRO); s.fecha('lareira',y-.26,['r',x-.55,y-.26,x+.55,D/2]); BR.append((x,y-.26,.25,'b'))
def estante(x,w=.9,cor=GAR,vidro=0):
    y=D/2-.12; s=Peca().cx(x,y+.06,.75,w,.06,1.5,MAE); [s.cx(x,y,z,w,.24,.05,MAD) for z in(.05,.5,.95,1.42)]; [s.cx(x+l*w/2,y,.75,.05,.24,1.5,MAE) for l in(-1,1)]
    for z in(.07,.52,.97):
        q=x-w/2+.08
        while q<x+w/2-.06: h=rs(.18,.32); (s.cil(q,y-.02,z,.04,h,random.choice(cor),.025,7) if vidro else s.cx(q,y-.02,z+h/2,.06,.16,h,random.choice(cor))); q+=rs(.08,.13)
    s.fecha('estante',y-.14,['r',x-w/2,y-.14,x+w/2,D/2])
if QUAL=='casa':
    s=Peca()   # tapete
    for k in range(4): s.cil(-.2,-.25,.0+k*.006,.95-k*.2,.02,(VERM_,VERM2,COB,VERM2)[k],None,20)
    s.fecha('tapete'); lareira(.2); janela(-1.35); estante(1.35,.9)
    s=Peca().cx(-1.72,.55,.18,.78,1.4,.26,MAE).cx(-1.72,.5,.34,.7,1.26,.14,LEN).cx(-1.72,.32,.4,.74,.95,.1,COB).cx(-1.72,1.05,.45,.5,.26,.12,LEN).cx(-1.72,1.25,.45,.8,.08,.8,MAD); s.fecha('cama',-.16,['r',-2.12,-.16,-1.32,1.4])
    def c(s,x,y,h): s.cil(x-.15,y,h,.1,.06,PAR,.13,10).pedra(x-.15,y,h+.09,(.07,.07,.05),GAR[1],.1,1).cil(x+.2,y+.05,h,.05,.12,PAR,.05,8).cx(x+.05,y-.12,h+.03,.24,.12,.07,PALHA)
    mesa(1.15,-.2,.9,.55,cima=c); cadeira(1.15,.32,1); cadeira(1.9,-.2,1); cadeira(1.15,-.72,0)
    s=Peca().cx(-1.7,-.95,.2,.72,.42,.4,MAD).cx(-1.7,-.95,.42,.76,.46,.08,MAE).cx(-1.7,-1.18,.32,.1,.04,.14,OURO); s.fecha('bau',-1.16,['r',-2.06,-1.17,-1.34,-.72]); s=Peca(); barril(s,1.9,1.0,.75); s.fecha('barril',.85,['c',1.9,1.0,.2])
def balcao(x,y,w,cima=None):
    s=Peca().cx(x,y,.36,w,.36,.7,MAD).cx(x,y,.74,w+.14,.46,.08,MAE); [s.cx(x-w/2+.2+k*.42,y-.19,.36,.05,.03,.6,MAE) for k in range(int(w/.42))]; cima and cima(s,x,y,.78); s.fecha('balcao',y-.22,['r',x-w/2-.06,y-.22,x+w/2+.06,y+.22])
def tapete(x,y,r=.95): s=Peca(); [s.cil(x,y,k*.006,r-k*.2*r,.02,(VERM_,VERM2,COB,VERM2)[k],None,20) for k in range(4)]; s.fecha('tapete')
if QUAL=='taverna':
    lareira(-1.75); estante(.75,1.9,GAR,1); janela(-.72)
    def c(s,x,y,h): [s.cil(x+q,y-.02,h,.055,.13,PALHA,.055,8).cil(x+q,y-.02,h+.12,.05,.03,LEN,.05,8) for q in(-.8,-.55,.2,.7)]
    balcao(.75,.62,2.1,c); s=Peca(); barril(s,2.3,1.2,.85); barril(s,2.3,.7,.8); barril(s,-2.35,.55,.8); s.fecha('barril',.4,['r',2.05,.5,2.6,1.7]); COL.append(['c',-2.35,.55,.2])
    for x,y in((-1.55,.05),(-.35,-.55),(-1.75,-1.05)):
        s=Peca().cil(x,y,0,.06,.44,MAE,.06,8).cil(x,y,.42,.36,.06,MAD,.36,16).cil(x-.12,y,.48,.05,.12,PALHA,.05,8).cil(x+.12,y+.05,.48,.09,.04,PAR,.11,9); s.fecha('mesa',y-.3,['c',x,y,.32])
        for a in(.4,2.6,4.6): u,v=x+math.cos(a)*.54,y+math.sin(a)*.47; Peca().cil(u,v,0,.1,.26,MAE,.12,8).fecha('banquinho',v-.1,['c',u,v,.1])
    for x in(-.35,2.0): s=Peca().linha([(x,-.2,2.1),(x,-.2,1.75)],.02,MAE).cil(x,-.2,1.62,.09,.14,FOGO,.06,8).fecha('lamp',-1.5); BR.append((x,-.2,1.6,'l'))
if QUAL in('loja','botica'):
    b=QUAL=='botica'; tapete(0,-.55,.8); estante(-1.2 if b else -1.45,1.1,GAR,int(b)); estante(1.2 if b else 1.45,1.1,GAR,int(b)); janela(0)
    def c(s,x,y,h):
        if b: [s.cil(x+q,y-.02,h,.06,.1,m,.06,8).cil(x+q,y-.02,h+.1,.025,.07,m,.025,6) for q,m in((-.7,GAR[1]),(-.5,GAR[2]),(-.3,GAR[0]),(.6,GAR[1]))]; s.cil(x+.25,y,h,.12,.09,PED2,.16,10).linha([(x+.25,y,h+.05),(x+.38,y,h+.24)],.025,PED,6)
        else: s.cx(x-.55,y,h+.03,.5,.3,.05,VERM_).pedra(x-.65,y,h+.1,(.06,.06,.07),GAR[2],.1,1).pedra(x-.45,y,h+.1,(.06,.06,.07),GAR[1],.1,1).cil(x+.5,y,h,.03,.22,OURO,.03,8).cx(x+.5,y,h+.24,.44,.04,.03,OURO); [s.cil(x+.5+q,y,h+.1,.09,.02,OURO,.09,9) for q in(-.2,.2)]
    balcao(0,.32,1.9,c)
    if b:
        s=Peca().cil(-1.45,-.5,.05,.26,.36,FER,.3,14).cil(-1.45,-.5,.4,.26,.03,GAR[0],.26,14).linha([(-1.45,-.5,.4),(-1.2,-.4,.85)],.03,MAE,6); s.fecha('caldeirao',-.75,['c',-1.45,-.5,.3]); BR.append((-1.45,-.5,.5,'l'))
        s=Peca(); [s.linha([(x,.9,2.0),(x+.04,.88,1.7)],.05,GAR[0],5) for x in(-.5,-.2,.2,.5)]; s.fecha('ervas',.8)
    else:
        for x,m in((-1.7,COB),(1.7,VERM2)): Peca().cil(x,-.45,0,.16,.06,MAE,.16,10).cil(x,-.45,.05,.035,.6,MAE).pedra(x,-.45,.85,(.2,.13,.24),m,.06).cil(x,-.45,1.05,.05,.1,MAD,.05,8).fecha('manequim',-.6,['c',x,-.45,.17])
        s=Peca().cx(-1.55,-1.05,.2,.7,.4,.4,MAD).cx(-1.55,-1.05,.42,.74,.44,.08,MAE).cx(-1.55,-1.27,.32,.1,.04,.14,OURO); s.fecha('bau',-1.26,['r',-1.92,-1.27,-1.18,-.82])
if QUAL=='ferraria':
    lareira(-1.4); s=Peca().cx(-.35,.95,.3,.55,.5,.6,PED).cx(-.35,.95,.62,.45,.4,.06,FOGO); s.fecha('forja',.68,['r',-.65,.68,-.05,1.6]); BR.append((-.35,.95,.7,'b'))
    s=Peca().cil(-.9,-.15,0,.2,.4,TRO,.2,10).cx(-.9,-.15,.5,.5,.2,.14,FER).cx(-.9,-.15,.42,.24,.16,.1,FER); s.pedra(-.62,-.15,.5,(.12,.07,.06),FER,.05); s.fecha('bigorna',-.35,['c',-.9,-.15,.24])
    s=Peca().cx(1.5,D/2-.05,1.15,1.7,.06,1.0,MAD)
    for k,x in enumerate((.85,1.15,1.45,1.75,2.1)): s.cx(x,D/2-.1,1.2,.07,.03,.62,FER).cx(x,D/2-.11,.9,.2,.04,.05,OURO) if k%2==0 else s.cx(x,D/2-.1,1.1,.04,.04,.75,MAE).cx(x,D/2-.12,1.42,.22,.05,.2,FER)
    s.fecha('armas',D/2-.1); balcao(1.5,.35,1.5,lambda s,x,y,h:s.cx(x-.3,y,h+.03,.5,.1,.04,FER).cx(x+.4,y,h+.06,.16,.16,.1,OURO)); s=Peca(); barril(s,-2.05,.2,.85); s.fecha('barril',0,['c',-2.05,.2,.2]); s=Peca(); [s.cx(-1.9+q*.05,-.95+q*.12,.06+q*.09,.6,.12,.08,FER) for q in range(3)]; s.fecha('barras',-1.0,['r',-2.25,-1.05,-1.5,-.65])
if QUAL=='catedral':
    for x in(-2.3,-1.3,1.3,2.3): janela(x,1.9,VIT)
    y=D/2-.5; s=Peca().cx(0,y-.1,.08,3.4,1.1,.16,PED2).cx(0,y,.22,2.4,.8,.14,PED).cx(0,y,.58,1.3,.45,.6,LEN).cx(0,y-.02,.9,1.5,.56,.07,OURO).cx(0,y-.24,.6,.4,.03,.44,COB).cil(0,D/2-.06,2.2,.55,.06,OURO,.55,18,rx=math.pi/2).cil(0,D/2-.1,2.2,.34,.06,VID,.34,14,rx=math.pi/2)
    for k in range(10): a=k*math.tau/10; s.linha([(math.cos(a)*.6,D/2-.08,2.2+math.sin(a)*.6),(math.cos(a)*.9,D/2-.08,2.2+math.sin(a)*.9)],.05,OURO,5)
    for l in(-1,1): s.cil(l*.55,y,.93,.05,.24,LEN,.05,8).cil(l*.55,y,1.17,.04,.1,FOGO,0,6); BR.append((l*.55,y,1.2,'l'))
    s.fecha('altar',y-.6,['r',-1.75,y-.66,1.75,D/2])
    for l in(-1,1):
        for y in((1.4,-.2,-1.8) if l<0 else (1.9,-1.2,-2.2)): Peca().cil(l*2.55,y,0,.26,.16,PED,.26,14).cil(l*2.55,y,.15,.18,2.5,PED2,.18,14).cil(l*2.55,y,2.6,.2,.16,PED,.28,14).cx(l*2.55,y-.2,1.6,.3,.03,.9,(COB,VERM_)[l>0]).fecha('coluna',y-.2,['c',l*2.55,y,.26])
        for y in(.75,.1,-.55,-1.2,-1.85): Peca().cx(l*1.35,y,.25,1.4,.24,.05,MAD).cx(l*1.35,y-.13,.4,1.4,.05,.38,MAD).cx(l*.68,y,.16,.05,.26,.32,MAE).cx(l*2.02,y,.16,.05,.26,.32,MAE).fecha('banco',y-.16,['r',l*1.35-.7,y-.16,l*1.35+.7,y+.13])
        Peca().cil(l*2.0,1.75,0,.14,.06,OURO,.12,8).cil(l*2.0,1.75,.05,.035,1.0,OURO).cil(l*2.0,1.75,1.05,.06,.2,LEN,.06,8).cil(l*2.0,1.75,1.25,.04,.1,FOGO,0,6).fecha('castical',1.68,['c',l*2.0,1.75,.12]); BR.append((l*2.0,1.75,1.3,'l'))
    s=Peca().cx(2.55,.62,.36,.9,.36,.7,MAD).cx(2.55,.62,.74,1.0,.46,.08,OURO); [s.cil(2.25+k*.2,.6,.78,.05,.1,GAR[k%3],.05,8).cil(2.25+k*.2,.6,.88,.022,.07,GAR[k%3],.022,6) for k in range(4)]; s.fecha('mesa_pocoes',.4,['r',2.05,.4,3.1,.85])
if QUAL=='capela':
    for x in(-1.15,1.15): janela(x,1.6,VIT)
    y=D/2-.42; s=Peca().cx(0,y,.08,2.0,.8,.16,PED2).cx(0,y,.42,1.1,.4,.55,LEN).cx(0,y-.02,.71,1.24,.5,.07,OURO).cx(0,y-.22,.45,.34,.03,.4,COB).cx(0,y-.24,.47,.16,.03,.2,OURO).cil(0,D/2-.06,1.75,.34,.06,OURO,.34,16,rx=math.pi/2).cil(0,D/2-.1,1.75,.2,.06,VID,.2,12,rx=math.pi/2)
    for k in range(8): a=k*math.tau/8; s.linha([(math.cos(a)*.38,D/2-.08,1.75+math.sin(a)*.38),(math.cos(a)*.56,D/2-.08,1.75+math.sin(a)*.56)],.035,OURO,5)
    for l in(-1,1): s.cil(l*.45,y,.74,.045,.2,LEN,.045,8).cil(l*.45,y,.94,.035,.09,FOGO,0,6); BR.append((l*.45,y,1,'l'))
    s.fecha('altar',y-.4,['r',-1.0,y-.42,1.0,D/2])
    for y in(.45,-.2,-.85):
        for x in(-1.05,1.05): Peca().cx(x,y,.25,.92,.24,.05,MAD).cx(x,y-.13,.38,.92,.05,.34,MAD).cx(x-.43,y,.14,.05,.24,.28,MAE).cx(x+.43,y,.14,.05,.24,.28,MAE).fecha('banco',y-.16,['r',x-.46,y-.16,x+.46,y+.13])
    for x in(-1.45,1.45): Peca().cil(x,1.05,0,.12,.06,OURO,.1,8).cil(x,1.05,.05,.03,.9,OURO).cil(x,1.05,.95,.05,.18,LEN,.05,8).cil(x,1.05,1.13,.035,.1,FOGO,0,6).fecha('castical',1.0,['c',x,1.05,.1]); BR.append((x,1.05,1.2,'l'))
VG=dict(casa=[(.55,.55),(-.9,-.1)],taverna=[(.75,1.0),(-1.0,.5),(-.95,-1.2),(.45,-.2)],capela=[(.0,.62),(.6,.3)],loja=[(0,.72),(1.0,-.7)],botica=[(0,.72),(.9,-.6)],ferraria=[(1.5,.78),(-.4,-.55)],catedral=[(2.45,1.15),(-.95,1.75),(.0,1.7)])[QUAL]
fecha('i_'+QUAL,lambda x,y:abs(x)<W/2-.1 and -D/2-.36<y<D/2-.08 and (y>-D/2+.05 or abs(x-PO)<.36),[(255,150,50),(255,214,110),(120,200,240),(236,182,76)],(PO,-D/2+.35),n=44,int=1,
 entradas={'*':[PX_(PO),PY_(-D/2+.3),4]},vagas=[[PX_(x),PY_(y)] for x,y in VG],saidas=[saida(PO-.5,-D/2-.6,PO+.5,-D/2-.12,'@volta')],nome=dict(casa='Casa',taverna='Taverna',capela='Capela',loja='Loja de Artefatos',botica='Boticário',ferraria='Ferraria',catedral='Catedral do Sol')[QUAL],sub='')

if not TESTE:
    j=json.load(open('i_'+QUAL+'.json')); j['cor']='#%02x%02x%02x'%Image.open('i_'+QUAL+'_fundo.png').convert('RGB').getpixel((3,3)); json.dump(j,open('i_'+QUAL+'.json','w'))   # cor em volta da sala
