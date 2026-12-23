import os; os.environ['TAM']='540x432'; os.environ['CENTRO']='.95'
import sys; QUAL=sys.argv[1]
from nat import *
random.seed(3); sol.data.energy=2.6; sol.rotation_euler=(math.radians(34),math.radians(-20),0)
ESCURO=mat('escuro',(24,18,30)); OURO=mat('ouro',(236,182,76)); VERM_=matr('verm',[(140,40,48),(166,52,56),(186,70,66)],3); VERM2=mat('verm2',(214,150,72)); LEN=mat('len',(238,232,220)); COB=mat('cob',(74,112,176)); VIT=mat('vit',(120,200,240)); GAR=[mat('g%d'%i,c) for i,c in enumerate(((92,160,96),(196,84,70),(96,130,200),(226,180,90)))]
W,D,Hh=dict(casa=(4.4,3.0,2.1),capela=(3.4,3.6,2.8),taverna=(3.8,2.8,2.1))[QUAL]; PO=dict(casa=0,capela=0,taverna=.9)[QUAL]
s=Peca()   # piso
if QUAL=='capela':
    for i in range(8):
        for j in range(8): s.cx(-W/2+.21+i*.425,-D/2+.225+j*.45,-.05,.41,.435,.1,PED2 if (i+j)%2 else PED)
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
if QUAL=='taverna':
    lareira(-.95); estante(.95,1.5,GAR,1); janela(-1.75+.0,1.4) if 0 else None
    s=Peca().cx(.95,.42,.36,1.7,.36,.7,MAD).cx(.95,.42,.74,1.84,.46,.08,MAE)
    for q in(.4,.7,1.3): s.cil(q,.4,.78,.055,.13,PALHA,.055,8).cil(q,.4,.9,.05,.02,LEN,.05,8)
    s.fecha('balcao',.2,['r',.03,.2,1.88,.64]); s=Peca(); barril(s,1.62,-.28,.7); barril(s,-1.62,.75,.8); s.fecha('barril',-.45,['c',1.62,-.28,.19]); COL.append(['c',-1.62,.75,.2])
    for x,y in((-1.05,-.05),(-.75,-.95)):
        s=Peca().cil(x,y,0,.06,.44,MAE,.06,8).cil(x,y,.42,.34,.06,MAD,.34,16).cil(x-.1,y,.48,.05,.12,PALHA,.05,8).cil(x+.12,y+.05,.48,.09,.04,PAR,.11,9); s.fecha('mesa',y-.3,['c',x,y,.32])
        for a in(.4,2.6,4.6): u,v=x+math.cos(a)*.52,y+math.sin(a)*.46; Peca().cil(u,v,0,.1,.26,MAE,.12,8).fecha('banquinho',v-.1,['c',u,v,.1])
if QUAL=='capela':
    for x in(-1.15,1.15): janela(x,1.6,VIT)
    y=D/2-.42; s=Peca().cx(0,y,.08,2.0,.8,.16,PED2).cx(0,y,.42,1.1,.4,.55,LEN).cx(0,y-.02,.71,1.24,.5,.07,OURO).cx(0,y-.22,.45,.34,.03,.4,COB).cx(0,y-.24,.47,.16,.03,.2,OURO).cil(0,D/2-.06,1.75,.34,.06,OURO,.34,16,rx=math.pi/2).cil(0,D/2-.1,1.75,.2,.06,VID,.2,12,rx=math.pi/2)
    for k in range(8): a=k*math.tau/8; s.linha([(math.cos(a)*.38,D/2-.08,1.75+math.sin(a)*.38),(math.cos(a)*.56,D/2-.08,1.75+math.sin(a)*.56)],.035,OURO,5)
    for l in(-1,1): s.cil(l*.45,y,.74,.045,.2,LEN,.045,8).cil(l*.45,y,.94,.035,.09,FOGO,0,6); BR.append((l*.45,y,1,'l'))
    s.fecha('altar',y-.4,['r',-1.0,y-.42,1.0,D/2])
    for y in(.45,-.2,-.85):
        for x in(-1.05,1.05): Peca().cx(x,y,.25,.92,.24,.05,MAD).cx(x,y-.13,.38,.92,.05,.34,MAD).cx(x-.43,y,.14,.05,.24,.28,MAE).cx(x+.43,y,.14,.05,.24,.28,MAE).fecha('banco',y-.16,['r',x-.46,y-.16,x+.46,y+.13])
    for x in(-1.45,1.45): Peca().cil(x,1.05,0,.12,.06,OURO,.1,8).cil(x,1.05,.05,.03,.9,OURO).cil(x,1.05,.95,.05,.18,LEN,.05,8).cil(x,1.05,1.13,.035,.1,FOGO,0,6).fecha('castical',1.0,['c',x,1.05,.1]); BR.append((x,1.05,1.2,'l'))
NP=dict(casa=[],taverna=[(1.0,.82,'rosalva',0)],capela=[(.0,.62,'irma',0)])[QUAL]
fecha('i_'+QUAL,lambda x,y:abs(x)<W/2-.1 and -D/2-.36<y<D/2-.08 and (y>-D/2+.05 or abs(x-PO)<.36),[(255,150,50),(255,214,110),(120,200,240),(236,182,76)],(PO,-D/2+.35),n=44,int=1,
 entradas={'*':[PX_(PO),PY_(-D/2+.3),4]},npcs=pp(NP),saidas=[saida(PO-.5,-D/2-.6,PO+.5,-D/2-.12,'@volta')],nome=dict(casa='Casa da Vila',taverna='Taverna Salgueiro',capela='Capela do Sol')[QUAL],sub='')

if not TESTE:
    j=json.load(open('i_'+QUAL+'.json')); j['cor']='#%02x%02x%02x'%Image.open('i_'+QUAL+'_fundo.png').convert('RGB').getpixel((3,3)); json.dump(j,open('i_'+QUAL+'.json','w'))   # cor em volta da sala
