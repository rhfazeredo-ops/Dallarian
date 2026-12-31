"""Gera um mapa selvagem ou vila a partir da receita: python3 gera.py <id> [t]. Vizinhos, níveis e nomes vêm de aventura40/mundo.json."""
import os,sys,json as _j
ID=sys.argv[1]; MU=_j.load(open('/home/claude/dallarian/aventura40/mundo.json')); MP=MU['mapas'][ID]; S4=2 if os.environ.get('S4') else 1; S4>1 and os.environ.setdefault('SS_','1'); os.environ['TAM']=f'{2268*S4}x{1620*S4}'; os.environ['LEVE']='1'   # S4=1: mapa com o dobro de largura e de altura
from kit import *
import kit,modelos4 as M4
random.seed(sum(map(ord,ID))*7+dict(abismo=5).get(ID,0))
gx,gy=MP['grade']; LADO={}
for v in MP['vizinhos']: a,b=MU['mapas'][v]['grade']; LADO['E' if a>gx else 'W' if a<gx else 'S' if b>gy else 'N']=v
# (chão 4 tons, estrada 3 tons)
CH=dict(grama=[(62,116,60),(82,142,64),(108,166,70),(134,186,80)],mata=[(44,88,54),(58,110,58),(80,134,62),(104,156,70)],lua=[(46,72,96),(58,92,112),(76,116,128),(100,142,146)],ouro=[(150,122,58),(178,146,66),(204,170,78),(226,194,98)],outono=[(140,96,52),(170,118,58),(196,144,66),(216,172,84)],savana=[(172,146,74),(196,170,86),(216,192,102),(232,210,124)],
 seco=[(198,118,74),(218,140,88),(234,164,106),(246,188,132)],neve=[(188,206,230),(212,226,242),(232,240,250),(248,252,255)],brejo=[(56,76,54),(72,94,60),(92,114,66),(114,134,76)],areia=[(214,180,120),(230,200,140),(242,218,160),(250,232,184)],vidro=[(196,176,170),(214,198,190),(232,218,206),(244,236,226)],cinza=[(70,52,62),(86,64,72),(104,80,86),(124,96,98)],magia=[(70,52,100),(86,66,122),(108,84,146),(132,106,168)],
 gelol=[(120,166,206),(158,200,230),(200,226,244),(236,248,255)], branco=[(176,196,226),(208,222,242),(232,240,252),(250,253,255)], romeiro=[(132,136,158),(170,178,200),(208,216,234),(238,243,252)],
 penha=[(108,114,138),(142,150,174),(186,198,220),(234,242,252)],
 auroram=[(82,88,138),(102,112,164),(136,150,200),(194,206,238)], velm=[(122,130,154),(160,170,192),(202,212,230),(240,246,254)],
 vidrof=[(112,140,178),(146,172,206),(186,206,230),(222,234,248)],geadac=[(158,164,178),(194,202,214),(224,232,242),(246,250,255)],
 tundra=[(142,150,152),(178,190,202),(216,226,240),(240,246,255)],
 morto=[(66,80,82),(82,98,96),(100,116,108),(120,134,120)],osso=[(180,160,130),(200,180,148),(218,200,168),(234,220,190)],raio=[(64,68,98),(80,86,120),(100,108,144),(124,134,168)],selva=[(34,84,52),(46,108,56),(66,136,60),(92,160,68)],rubro=[(176,84,56),(200,104,66),(220,128,80),(236,154,100)])
ES=dict(terra=[(142,106,70),(172,132,86),(198,160,106)],clara=[(186,156,112),(208,180,134),(226,202,158)],lua=[(118,130,160),(144,156,184),(172,184,206)],neve=[(150,164,190),(172,186,208),(196,208,226)],escura=[(98,74,78),(124,98,96),(150,122,116)],rubra=[(150,74,54),(176,94,68),(200,118,88)],roxa=[(120,92,150),(146,116,174),(174,146,198)])
AGU=dict(rio=[(40,104,150),(58,134,176),(92,170,200)],brejo=[(48,78,72),(62,100,86),(90,130,104)],mar=[(46,116,164),(66,150,186),(104,190,204)],gelo=[(120,176,214),(160,206,234),(206,234,248)],frio=[(30,66,108),(46,90,134),(150,204,232)],lava=[(255,214,90),(255,150,40),(236,88,30)],arcano=[(110,60,190),(146,92,224),(190,140,250)],aurora=[(34,150,156),(92,216,190),(150,116,238)])
R1=lambda:[mat('ra%d'%i,c) for i,c in enumerate(((176,84,54),(206,108,64),(150,66,48),(222,130,76)))]; PR=lambda:[mat('rp%d'%i,c) for i,c in enumerate(((96,98,116),(118,120,138),(82,84,102),(134,136,152)))]; RB=lambda:[mat('rb%d'%i,c) for i,c in enumerate(((78,56,66),(98,70,76),(60,44,56),(116,82,82)))]; RX=lambda:[mat('rx%d'%i,c) for i,c in enumerate(((84,60,122),(106,78,148),(66,46,100),(128,98,172)))]; RD=lambda:[mat('rd%d'%i,c) for i,c in enumerate(((190,150,100),(212,174,122),(170,130,88),(228,196,146)))]
FO=lambda n,a,b,c:matr(n,[a,b,c],3.2)
AR=lambda *k:(lambda x,y,e:arvore(x,y,e,random.choice(k)))
def AM(*ms): return lambda x,y,e:arvore(x,y,e,0,random.choice(ms))
PI=lambda x,y,e:pinheiro(x,y,e); PN=lambda x,y,e:pinheiro(x,y,e,1); PA=lambda x,y,e:palma(x,y,e*1.1); MO=lambda x,y,e:morta(x,y,e)
LV=dict(lua=lambda:[FO('l1',(60,58,130),(84,80,164),(120,116,200)),FO('l2',(44,84,120),(62,112,146),(96,150,176))],ouro=lambda:[FO('o1',(196,128,40),(226,160,56),(248,196,92)),FO('o2',(178,84,44),(208,110,52),(234,146,76))],out=lambda:[FO('u1',(168,58,44),(200,82,50),(226,120,66)),FO('u2',(196,110,36),(224,146,48),(246,184,84)),FO('u3',(150,120,50),(182,150,60),(210,182,88))],som=lambda:[FO('s1',(22,52,54),(32,72,66),(50,96,80)),FO('s2',(36,48,66),(50,66,84),(72,92,108))],arc=lambda:[FO('a1',(110,60,160),(146,90,196),(186,136,226)),FO('a2',(60,90,170),(84,124,200),(126,168,226))],vid=lambda:[FO('g1',(84,150,206),(130,196,232),(196,232,248)),FO('g2',(126,120,204),(166,156,230),(212,204,250)),FO('g3',(150,186,214),(190,218,236),(232,244,252))],sel=lambda:[FO('v1',(18,84,48),(28,112,52),(56,146,62)),FO('v2',(34,98,40),(56,130,46),(98,168,62))])
# receita: chão, estrada, árvores (função), nº borda, nº meio, rochas, paredão nas bordas fechadas, água, enfeites, marcos, capim, flores
D=dict(arv=lambda:AR(0,1),nb=34,nm=22,roc=9,roM=None,par=None,agua=None,extra=[],marco=[],tuf=520,flor=1,tcor=[(66,130,60),(96,160,66),(150,200,86)],ch='grama',es='terra')
def r(**k): q=dict(D); q.update(k); return q
RE=dict(
 riacho=r(agua=('rio','V'),marco=['ruina','arco','ruina'],nm=16),lago=r(agua=('rio','L'),extra=[('junco',12)],marco=['pesca','ruina'],nm=14),trigais=r(marco=['trigo','trigo','trigo','casa','trigo','dg','feno'],nm=8,flor=1),
 desfiladeiro=r(ch='seco',es='terra',par='rubro',arv=lambda:MO,nb=6,nm=6,roM='rubro',extra=[('cacto',9),('espinho',16)],marco=['torre','dg','caveira','acamp'],flor=0,tuf=120,tcor=[(122,132,66),(150,158,78),(186,184,98)]),
 floresta=r(ch='mata',arv=lambda:AR(0,0,1),nb=44,nm=36,extra=[('cogu',10),('moita',10)],marco=['ruina','acamp','altar'],agua=('rio','V')),cervos=r(ch='mata',arv=lambda:AR(0,1),nb=40,nm=24,extra=[('moita',12)],marco=['lua','ruina'],agua=('rio','L')),
 vagalumes=r(ch='lua',es='lua',arv=lambda:AM(*LV['lua']()),nb=42,nm=26,extra=[('gcogu',8),('cogu',12)],marco=['lua','ruina'],tcor=[(56,96,116),(80,126,138),(126,170,170)]),clareira_lua=r(ch='lua',es='lua',arv=lambda:AM(*LV['lua']()),nb=40,nm=16,extra=[('cogu',12),('moita',6)],marco=['lua','lua'],agua=('rio','L'),tcor=[(56,96,116),(80,126,138),(126,170,170)]),
 vigia_lunar=r(ch='lua',es='lua',arv=lambda:AM(*LV['lua']()),nb=34,nm=14,extra=[('cristal',4)],marco=['lua','ruina','arco','ruina'],tcor=[(56,96,116),(80,126,138),(126,170,170)]),
 bosque_dourado=r(ch='ouro',es='clara',arv=lambda:AM(*LV['ouro']()),nb=40,nm=24,extra=[('moita',8)],marco=['altar','arco'],tcor=[(170,140,60),(204,172,76),(236,208,116)]),valsanthar=r(ch='outono',es='clara',arv=lambda:AM(*LV['out']()),nb=42,nm=28,marco=['ruina','arco','acamp'],agua=('rio','V'),tcor=[(150,110,50),(186,140,62),(222,184,96)]),
 outono=r(ch='outono',es='terra',arv=lambda:AM(*LV['out']()),nb=42,nm=26,extra=[('cogu',8)],marco=['totem','acamp','ruina'],agua=('rio','L'),tcor=[(150,110,50),(186,140,62),(222,184,96)]),salteadores=r(ch='grama',arv=lambda:AR(0,1),nb=36,nm=14,marco=['acamp','acamp','torre','acamp','fogo'],extra=[('moita',6)]),
 savana=r(ch='savana',es='clara',arv=lambda:AR(1),nb=16,nm=10,extra=[('espinho',18)],marco=['piramide','fogo','acamp'],agua=('rio','V'),tcor=[(150,150,66),(182,176,82),(214,204,112)]),pradaria=r(nb=20,nm=8,extra=[('moita',10)],marco=['pedras','casa','feno'],agua=('rio','L'),tuf=1100),
 cemiterio=r(ch='morto',es='escura',arv=lambda:MO,nb=20,nm=12,marco=['tumbas','tumbas','ruina','tumbas'],agua=('brejo','L'),extra=[('cogu',6)],flor=0,tcor=[(76,96,84),(100,122,100),(140,156,120)]),
 garganta=None,planicie=r(ch='rubro',es='rubra',par='rubro',arv=lambda:MO,nb=5,nm=5,roM='rubro',roc=14,extra=[('cacto',12),('espinho',18)],marco=['caveira','totem','acamp'],flor=0,tuf=120,tcor=[(122,132,66),(150,158,78),(186,184,98)]),oasis=r(ch='seco',es='clara',par='rubro',arv=lambda:PA,nb=10,nm=16,roM='rubro',agua=('rio','L'),extra=[('junco',10),('cacto',5)],marco=['acamp','poco'],tuf=300,tcor=[(96,150,70),(130,180,84),(180,206,110)]),
 pantano=r(ch='brejo',es='escura',arv=lambda:AM(*LV['som']()),nb=30,nm=20,agua=('brejo','P'),extra=[('junco',22),('cogu',10),('morta',8)],marco=['ruina','dg','palafita'],flor=0,tcor=[(70,96,60),(94,120,70),(136,156,92)]),charco=r(ch='brejo',es='escura',arv=lambda:MO,nb=26,nm=16,agua=('brejo','P'),extra=[('junco',26),('cogu',8)],marco=['ruina','palafita','tumbas'],flor=0,tcor=[(70,96,60),(94,120,70),(136,156,92)]),
 costa=r(ch='savana',es='clara',arv=lambda:PA,nb=12,nm=12,agua=('mar','S'),marco=['naufragio','naufragio','acamp','caveira'],extra=[('estrela',12)],roc=12,tuf=260,tcor=[(150,150,66),(182,176,82),(214,204,112)]),praia=r(ch='areia',es='clara',arv=lambda:PA,nb=14,nm=16,agua=('mar','S'),marco=['naufragio','barraca','fogo'],extra=[('estrela',20),('coral',5)],tuf=160,flor=0,tcor=[(140,160,80),(170,186,96),(206,212,130)]),
 ruinas=r(ch='ouro',es='clara',arv=lambda:AR(1),nb=16,nm=8,roc=12,marco=['ruina','arco','ruina','altar','ruina','estatuas'],tcor=[(150,150,66),(182,176,82),(214,204,112)]),bosque=r(ch='mata',es='escura',arv=lambda:AM(*LV['som']()),nb=44,nm=34,extra=[('teia',0),('cogu',10),('morta',6)],marco=['tumbas','dg','altar'],flor=0,tcor=[(46,84,60),(64,106,70),(96,134,90)]),mata=r(ch='mata',es='escura',arv=lambda:AM(*LV['som']()),nb=46,nm=38,extra=[('gcogu',5),('morta',6)],marco=['altar','ruina'],agua=('rio','V'),flor=0,tcor=[(46,84,60),(64,106,70),(96,134,90)]),
 geleira=r(ch='neve',es='neve',par='pedra',arv=lambda:PN,nb=26,nm=14,agua=('gelo','L'),extra=[('cristal',7)],marco=['caveira','tumbas','acamp'],flor=0,tuf=0,roc=12),picos=r(ch='neve',es='neve',par='pedra',arv=lambda:PN,nb=30,nm=20,marco=['dg','torre','acamp'],flor=0,tuf=0,roc=14),cume=r(ch='neve',es='neve',par='pedra',arv=lambda:PN,nb=18,nm=10,marco=['altar','ruina','caveira'],extra=[('cristal',4)],flor=0,tuf=0,roc=16),
 passo_brasas=r(ch='rubro',es='escura',par='basalto',arv=lambda:MO,nb=8,nm=10,roM='basalto',agua=('lava','V'),marco=['torre','caveira'],extra=[('espinho',10)],flor=0,tuf=0),cinzas=r(ch='cinza',es='escura',par='basalto',arv=lambda:MO,nb=12,nm=14,roM='basalto',agua=('lava','P'),marco=['raide','acamp','caveira','fogo'],flor=0,tuf=0),
 orla_esmeralda=r(ch='selva',arv=lambda:AM(*LV['sel']()),nb=44,nm=26,extra=[('moita',14)],marco=['ruina','acamp'],agua=('mar','N'),tcor=[(46,120,54),(70,152,60),(120,196,80)]),selva=r(ch='selva',arv=lambda:AM(*LV['sel']()),nb=46,nm=36,extra=[('moita',16),('gcogu',4)],marco=['piramide','ruina','totem'],agua=('rio','V'),tcor=[(46,120,54),(70,152,60),(120,196,80)]),mangue=r(ch='brejo',es='escura',arv=lambda:AM(*LV['sel']()),nb=36,nm=26,agua=('brejo','P'),extra=[('junco',26)],marco=['palafita','naufragio','tumbas'],flor=0,tcor=[(60,110,60),(84,136,68),(130,170,90)]),
 vidro=r(ch='vidro',es='clara',par='areia',arv=lambda:MO,nb=4,nm=4,roM='areia',extra=[('cristal',14),('cacto',6)],marco=['dg','acamp','ruina','caveira'],flor=0,tuf=0),recife=r(ch='areia',es='clara',arv=lambda:PA,nb=8,nm=10,agua=('mar','P'),extra=[('coral',26),('estrela',18)],marco=['dg','naufragio','ruina'],flor=0,tuf=80,tcor=[(90,170,130),(120,196,150),(170,220,180)]),
 fungos=r(ch='magia',es='roxa',arv=lambda:(lambda x,y,e:gcogu(x,y,e*1.35,random.choice(CHAP))),nb=30,nm=26,extra=[('cogu',18)],marco=['dg','altar'],agua=('arcano','P'),tcor=[(96,80,150),(130,108,184),(176,150,220)]),cristal=r(ch='lua',es='roxa',arv=lambda:AM(*LV['arc']()),nb=30,nm=16,extra=[('cristal',26)],marco=['dg','lua','arco'],tcor=[(80,96,150),(110,130,184),(160,180,220)]),
 abismo=r(ch='magia',es='roxa',par='arcano',arv=lambda:MO,nb=10,nm=12,roM='arcano',agua=('arcano','V'),extra=[('cristal',14)],marco=['altar','arco','caveira'],flor=0,tuf=0),partidas=r(ch='raio',es='roxa',par='arcano',arv=lambda:MO,nb=10,nm=12,roM='arcano',agua=('arcano','P'),extra=[('cristal',10)],marco=['ruina','arco','torre'],flor=0,tuf=0),
 trono=r(ch='raio',es='lua',par='pedra',arv=lambda:MO,nb=6,nm=8,extra=[('cristal',12)],marco=['dg','altar','estatuas','arco'],roc=14,flor=0,tuf=0),ossos=r(ch='osso',es='clara',par='areia',arv=lambda:MO,nb=6,nm=8,roM='areia',extra=[('espinho',14)],marco=['caveira','costelas','dg','caveira','costelas','tumbas'],flor=0,tuf=0),
 lunaria=r(ch='lua',es='lua',arv=lambda:AM(*LV['lua']()),nb=40,nm=0,vila='lua',agua=('rio','L'),extra=[('cogu',10)],tcor=[(56,96,116),(80,126,138),(126,170,170)]),folhaurea=r(ch='ouro',es='clara',arv=lambda:AM(*LV['ouro']()),nb=40,nm=0,vila='sol',extra=[('moita',8)],tcor=[(170,140,60),(204,172,76),(236,208,116)]),rakkgor=r(ch='rubro',es='rubra',par='rubro',arv=lambda:MO,nb=5,nm=0,roM='rubro',vila='orc',extra=[('cacto',6),('espinho',12)],flor=0,tuf=100,tcor=[(122,132,66),(150,158,78),(186,184,98)]),
 amanhecer=r(ch='areia',es='clara',arv=lambda:PA,nb=12,nm=0,vila='mar',agua=('mar','N'),extra=[('estrela',8)],flor=0,tuf=80,tcor=[(140,160,80),(170,186,96),(206,212,130)]),sahrim=r(ch='areia',es='clara',par='areia',arv=lambda:PA,nb=16,nm=0,vila='deserto',roM='areia',agua=('rio','L'),flor=0,tuf=80,tcor=[(140,160,80),(170,186,96),(206,212,130)]))
RE.update(
 vidrofrio=r(ch='vidrof',es='neve',par='pedra',arv=lambda:AM(*LV['vid']()),nb=44,nm=30,agua=('gelo','V'),marco=['altar','ruina','arco','acamp','tumbas'],extra=[('cristal',20),('gcogu_',0)],flor=0,tuf=420,tcor=[(96,150,196),(140,186,222),(196,220,244)],roc=9),
 geada=r(ch='geadac',es='neve',par='pedra',arv=lambda:MO,nb=26,nm=9,agua=('gelo','L'),marco=['dg','casa','trigo','trigo','casa','trigo','trigo','feno','tumbas','torre','acamp'],extra=[('espinho',10),('cristal',2)],flor=0,tuf=560,tcor=[(170,150,110),(200,184,146),(226,220,204)],roc=8),
 lagofundo=r(ch='gelol',es='neve',par='pedra',arv=lambda:PN,nb=22,nm=6,agua=('frio','L'),marco=['dg','sino','naufragio','pesca','sino','acamp','costelas'],extra=[('cristal',9),('ossada',5)],flor=0,tuf=0,roc=9),
 serpes=r(ch='penha',es='neve',par='pedra',arv=lambda:(lambda x,y,e:random.choice((PN,MO))(x,y,e)),nb=16,nm=6,mesas=11,marco=['ninho','torre','ninho','acamp','caveira','ninho','costelas','estatuas'],extra=[('espinho',14),('cristal',4),('ossada',9)],flor=0,tuf=160,tcor=[(120,132,120),(150,160,140),(188,196,182)],roc=18),
 aurora=r(ch='auroram',es='neve',par='pedra',arv=lambda:(lambda x,y,e:random.choice((MO,PN,PN))(x,y,e)),nb=22,nm=8,agua=('aurora','V'),marco=['dg','observ','veu','relogio','veu','acamp','pedras','veu','tumbas','veu'],extra=[('cristal',12),('espinho',6)],flor=0,tuf=260,tcor=[(84,150,160),(120,196,190),(176,170,240)],roc=11),
 velmor=r(ch='velm',es='neve',par='pedra',arv=lambda:MO,nb=22,nm=5,agua=('gelo','L'),marco=['dg','palacio','casav','fonte','casav','jardim','mesav','casav','estatuas','arco','casav','tumbas','ruina'],extra=[('espinho',6)],flor=0,tuf=140,tcor=[(120,132,140),(150,160,164),(188,196,206)],roc=6),
 joelhos=r(ch='romeiro',es='neve',par='pedra',arv=lambda:(lambda x,y,e:random.choice((MO,MO,PN))(x,y,e)),nb=22,nm=5,agua=('gelo','L'),marco=['muralhaj','romaria','romaria','laje18','romaria','acamp','correntao','romaria','tumbas','carrocao','estatuas','fogo'],extra=[('espinho',10),('ossada',6),('velinha',14)],flor=0,tuf=150,tcor=[(120,128,136),(150,156,166),(186,192,206)],roc=9),
 tronob=r(ch='branco',es='neve',par='pedra',arv=lambda:PN,nb=12,nm=2,agua=('gelo','L'),marco=['cidadela','tronao','molde','espadao','coro','bandeiras','acamp','costelas','coro','fogo'],extra=[('cristal',16),('ossada',4)],flor=0,tuf=0,roc=12),
 skarn=r(ch='tundra',es='neve',par='pedra',arv=lambda:PN,nb=26,nm=0,vila='skarn',agua=('gelo','L'),extra=[('cristal',3)],flor=0,tuf=120,tcor=[(120,132,120),(150,160,140),(188,196,182)],roc=12),
 ultima_chama=r(ch='neve',es='neve',par='pedra',arv=lambda:PN,nb=30,nm=0,vila='gelo',agua=('frio','S'),extra=[('estrela',0)],flor=0,tuf=0,roc=6),
 costa_ossos=r(ch='neve',es='neve',par='pedra',arv=lambda:PN,nb=16,nm=9,agua=('frio','S'),marco=['dg','naufragio','caveira','costelas','naufragio','costelas','acamp'],extra=[('cristal',5),('ossada',7)],flor=0,tuf=0,roc=12),
 tundra=r(ch='tundra',es='neve',par='pedra',arv=lambda:(lambda x,y,e:random.choice((PN,PN,MO))(x,y,e)),nb=26,nm=14,agua=('gelo','L'),marco=['pedras','costelas','torre','tumbas','acamp','totem'],extra=[('espinho',16),('cristal',3)],flor=0,tuf=230,tcor=[(120,132,120),(150,160,140),(188,196,182)],roc=14))
r_=RE[ID]; VILA=r_.get('vila')
# estradas até o centro
HUB=(rs(-2,2)*S4,rs(-3,1)*S4) if not VILA else (0,-1.0); PT={'N':(rs(-7,7)*S4,LY),'S':(rs(-7,7)*S4,-LY),'W':(-LX,rs(-6,4)*S4),'E':(LX,rs(-6,4)*S4)}
if VILA=='mar' : PT['N']=(-13.5,LY)
AGT=r_['agua']; TR=[]
for l,(x,y) in PT.items():
    if l not in LADO: continue
    fx,fy=(x*1.25,y*1.25); m=((x+HUB[0])/2+rs(-3,3)*S4*(l in 'NS'),(y+HUB[1])/2+rs(-3,3)*S4*(l in 'EW')); TR.append([(fx,fy),(x,y),(x*.86,y*.86),m,HUB])
TOCO=len(TR)<2 or bool(VILA)
if TOCO: a=rs(0,6.28); TR.append([HUB,(HUB[0]+math.cos(a)*6,HUB[1]+math.sin(a)*7)])
if S4>1 and not VILA:   # trilhas novas: quatro clareiras longe do centro, ligadas entre si
    CL=[(sx*LX*rs(.5,.68),sy*LY*rs(.46,.66)) for sx,sy in((1,1),(-1,1),(-1,-1),(1,-1))]; k0=random.randrange(4)
    for k in range(4):
        a_,b_=CL[(k0+k)%4],CL[(k0+k+1)%4]
        if k<3: TR.append([a_,((a_[0]+b_[0])/2+rs(-4,4),(a_[1]+b_[1])/2+rs(-4,4)),b_])
    for k in(k0,(k0+2)%4): c_=CL[k]; TR.append([HUB,((c_[0]+HUB[0])/2+rs(-3,3),(c_[1]+HUB[1])/2+rs(-3,3)),c_])
def ondula_(P):   # estrada longa nunca é reta
    o=[P[0]]
    for a,b in zip(P,P[1:]):
        L=math.hypot(b[0]-a[0],b[1]-a[1]); n=int(L/6.5)
        for k in range(1,n+1): t=k/(n+1); z=rs(1.1,2.5)*(1 if k%2 else -1)*(.5 if abs(a[0]+(b[0]-a[0])*t)>LX-4 or abs(a[1]+(b[1]-a[1])*t)>LY-4 else 1); o.append((a[0]+(b[0]-a[0])*t-(b[1]-a[1])/L*z,a[1]+(b[1]-a[1])*t+(b[0]-a[0])/L*z))
        o.append(b)
    return o
if S4>1: TR=[P[:2]+ondula_(P[1:])[1:] if len(P)>4 else ondula_(P) for P in TR]
def curva(P):
    o=[]; Q=[P[0]]+P+[P[-1]]
    for i in range(1,len(Q)-2):
        a,b,c,d=Q[i-1:i+3]
        for k in range(5): t=k/5; o.append(tuple(.5*((2*b[j])+(-a[j]+c[j])*t+(2*a[j]-5*b[j]+4*c[j]-d[j])*t*t+(-a[j]+3*b[j]-3*c[j]+d[j])*t**3) for j in(0,1)))
    return o+[P[-1]]
TR=[curva(P) if len(P)>2 else P for P in TR]; _SG=[]; _GR={}
def via(x,y):   # distância até a estrada mais perto (com grade, para não olhar todos os trechos)
    if not _SG or len(_SG)!=sum(len(P)-1 for P in TR): _SG[:]=[(a,b) for P in TR for a,b in zip(P,P[1:])]; _GR.clear()
    k=(math.floor(x/2),math.floor(y/2)); L=_GR.get(k)
    if L is None: c=(k[0]*2+1,k[1]*2+1); D_=[dist(s,*c) for s in _SG]; m=min(D_); L=_GR[k]=[s for s,d in zip(_SG,D_) if d<=m+2.9]
    return min(dist(s,x,y) for s in L)
# água
POC=[(rs(-15,15)*S4,rs(-15,16)*S4,rs(1.6,3.4)*(1.25 if S4>1 else 1)) for _ in range(12*S4*S4)]; LG=(random.choice((-1,1))*rs(10,13)*S4*(.72 if S4>1 else 1),random.choice((-1,1))*rs(9,13)*S4*(.72 if S4>1 else 1),rs(4.2,5.6)*(1.75 if S4>1 else 1)); RX_=random.choice((-1,1))*rs(9,12)*S4*(.8 if S4>1 else 1)
if VILA=='lua': LG=(13.5,-16.8,3.7)
if ID=='joelhos': LG=(-12.8,-13.6,3.6)
if ID=='tronob': LG=(13.2,-13.6,4.2)
if ID=='velmor': LG=(random.choice((-1,1))*12.6,-13.4,4.0)
if ID=='lagofundo': LG=(10.4,-8.6,7.0)
if VILA=='skarn': LG=(-14.5,-15.5,3.8)
if VILA=='deserto': LG=(-15,16.5,3.6)
if S4>1 and not VILA and ID in('joelhos','tronob','velmor','lagofundo'): LG=(LG[0]*1.7,LG[1]*1.7,LG[2]*1.6)
PO_=[]
def agua(x,y):
    w=agua_(x,y)
    if LAGOA: w=max(w,max(q*.95-math.hypot(x-a,(y-b)*1.15) for a,b,q in LAGOA)+fbm(x,y,.5,4)*.7)
    return w
LAGOA=[]
def agua_(x,y):   # >0 = dentro da água (distância até a margem)
    if not AGT: return -9
    k=AGT[1]; n=fbm(x,y,.35,4)*1.1
    if k=='V': return (1.7 if S4<2 else 2.3)-abs(x-(RX_+1.8*S4*math.sin(y*.21/S4)+.6*math.sin(y*.6)))+n*.35
    if k=='L': return LG[2]-math.hypot(x-LG[0],(y-LG[1])*1.1)+n
    if k=='P': return max(q-math.hypot(x-a,(y-b)*1.1) for a,b,q in POC if via_(a,b)>q+1.4 or 0)+n*.8 if PO_ else -9
    if k in 'NS': s=1 if k=='N' else -1; return (y*s-(LY-7.2*(1.7 if S4>1 else 1))+1.5*math.sin(x*.24)+n) if not VILA else (y*s-(LY-12.4)+.9*math.sin(x*.3)+n*.7) if VILA=='gelo' else (y*s-(LY-13)+1.0*math.sin(x*.24)+n-max(0,(-9-x))*1.4)
if ID=='tronob': HUB=(0,-2.0); TR[0][-1]=HUB; TR[0]=TR[0][:1] if 0 else TR[0]; TR[-1]=[HUB,(.6,2.6),(0,7.6)]; TOCO=False
if TOCO:   # o ramal que não leva a outro mapa nunca entra na água
    for k in range(16):
        Q_=TR[-1]
        if all(agua(HUB[0]+(Q_[-1][0]-HUB[0])*t*1.2,HUB[1]+(Q_[-1][1]-HUB[1])*t*1.2)<-1 for t in(.3,.6,.8,1)) : break
        a+=.4; TR[-1]=[HUB,(HUB[0]+math.cos(a)*6,HUB[1]+math.sin(a)*7)]
via_=via; PO_=[p for p in POC if via(p[0],p[1])>p[2]+1.4]; PONTES=[]
if os.environ.get('VIA'):   # só a distância até a estrada, em células de 8 px (estrada.py usa)
    import numpy as _n; a_=PY_(0); b_=PY_(0)-PY_(1); _n.save(f"estr/{ID}.npy",_n.array([[via_((i*8+4-PX_(0))/54,(a_-j*8-4)/b_) for i in range(IW//8)] for j in range(IH//8)],dtype=_n.float16)); print('VIA',ID); sys.exit()
if S4>1 and not VILA and AGT and AGT[1] in'VL' and AGT[0] in('rio','brejo','gelo','lava'):   # laguinhos soltos, longe do rio e uns dos outros
    for a,b,q in PO_:
        if len(LAGOA)<5 and abs(a)<LX-4 and abs(b)<LY-5 and agua_(a,b)<-q-3.5 and via(a,b)>q+2.4 and all(math.hypot(a-c,b-d)>q+e+7 for c,d,e in LAGOA): LAGOA.append((a,b,q))
C_,E_=CH[r_['ch']],ES[r_['es']]; W_=AGU[AGT[0]] if AGT else None; PRAIA=AGT and AGT[0] in('mar','rio'); LAVA=AGT and AGT[0]=='lava'; ANC=[]; TRG=[]
def praca(x,y): return VILA and math.hypot(x-HUB[0],(y-HUB[1])*1.05)<4.6
def f(x,y,r):
    n=fbm(x,y,.3)*.6+fbm(x,y,1.5,5)*.4; d=via(x,y)*.62+fbm(x,y,1.0,9)*.3; w=agua(x,y)
    if w>0 and AGT[0]=='frio' and w>.9:   # placas de gelo soltas no mar
        q=fbm(x*.8,y*1.25,.8,21)
        if q>.26: return ((236,246,255) if q>.36 else (196,226,246)),-.36
    if w>0 and AGT[0]=='frio' and w<.35: return (222,240,252),-.4
    if w>0:
        q=fbm(x*(1.5 if AGT[1]=='V' else .7),y*(.5 if AGT[1]=='V' else 1.4),1.1,8); return (W_[0] if (q<-.08 if LAVA else w>.8 and q<.12) else W_[2] if q>.3 or w<.2 else W_[1]),-.42
    if w>-.55 and AGT: return ((52,36,44) if LAVA else (E_[2] if VILA=='lua' or r_['ch'] in('lua','ouro','outono','magia') else (214,190,140)) if n>-.1 and PRAIA else tuple(int(v*.72) for v in C_[0])),-.42*(1+w/.55)
    if AGT and AGT[0]=='frio' and w>-2.6+n*2: return ((128,140,164) if n<-.12 else (152,166,190) if n<.16 else (180,194,214)),0
    if AGT and AGT[0]=='mar' and w>-3.4+n*2: return (AREIA_[0] if w>-1.2 else AREIA_[1] if n<.1 else AREIA_[2]),0
    if praca(x,y): 
        R_=math.hypot(x-HUB[0],(y-HUB[1])*1.05); k=int(R_/.6); u=(math.atan2(y-HUB[1],x-HUB[0])/math.tau%1)*max(6,k*9); h=(k*7919+int(u)*104729)%97; b=E_[0] if (R_/.6)%1<.13 or u%1<.12 else E_[1+(h>50)]; return b,0
    for a,b,c,e in TRG:
        if a<x<c and b<y<e: return (164,126,64),0
    if d<.85: return E_[0 if d>.72 or n<-.2 else 1 if n<.22 else 2],-.03
    if ID=='velmor' and fbm(x,y,.34,12)<.16 and w<-.9:   # calçamento da cidade velha aparecendo na neve
        j=math.floor(y/.95); u=x/1.25+(j%2)*.5
        if y%.95<.1 or u%1<.08: return (104,110,134),0
        h=(math.floor(u)*7919+j*104729)%97; return ((146,152,174),(158,166,188),(172,180,202),(136,142,166))[h%4],.01
    return C_[max(0,min(3,int((n+.55)*3.3+(r-.5)*.2)))],.08*fbm(x,y,.4,2)
AREIA_=[(214,186,128),(232,206,148),(244,222,170)]; OCU=[]
def cabe(x,y,rr,mar=1.0): return abs(x)<LX+1 and via(x,y)>rr+1.9 and agua(x,y)<-rr-.4 and not(praca(x,y)) and all(math.hypot(x-a,y-b)>rr+q+mar for a,b,q in OCU)
def acha(rr,x0=-17*S4,x1=17*S4,y0=-17*S4,y1=16*S4,mar=1.0,ok=None):
    for _ in range(900*S4):
        x,y=rs(x0,x1),rs(y0,y1)
        if cabe(x,y,rr,mar) and(not ok or ok(x,y)): OCU.append((x,y,rr)); return x,y
    return None
# marcos
PONTOS=[]; FZ=[]
def crescente(s,x,y,z,r,m,e=.06):   # lua crescente em pé, de frente, com contorno limpo
    n=15; pa=[(math.sin(a)*r-r*.1,-math.cos(a)*r) for a in[-.35-2.45*0+(-2.5+k*(5.0/(n-1)))+math.pi*1.5 for k in range(n)]]; A0=[math.pi*.28+k*(math.pi*1.44)/(n-1) for k in range(n)]
    ex=[(math.cos(a)*r,math.sin(a)*r) for a in A0]; c=r*.42; q=math.hypot(ex[0][0]-c,ex[0][1]); a0=math.atan2(ex[0][1],ex[0][0]-c); a1=math.atan2(ex[-1][1],ex[-1][0]-c)%math.tau; a0%=math.tau; ii=[(c+math.cos(a0+(a1-a0)*k/(n-1))*q,math.sin(a0+(a1-a0)*k/(n-1))*q) for k in range(n)]
    V=[(x+u,y-e,z+v) for u,v in ex+ii]+[(x+u,y+e,z+v) for u,v in ex+ii]; N=2*n; F=[(k,k+1,n+k+1,n+k) for k in range(n-1)]; F=[t[::-1] for t in F]+F+[(N+k,N+k+1,k+1,k) for k in range(n-1)]+[(n+k,n+k+1,N+n+k+1,N+n+k) for k in range(n-1)]; s.add(V,F,m)
def romeiro(a,b,q,vela=0):   # alguém que ajoelhou há mil anos e virou gelo e pedra
    PE_=[mat('rom%d'%i,c) for i,c in enumerate(((128,138,168),(150,162,192),(108,116,146)))]; GL=mat('romg',(150,212,248)); VE_=mat('romv',(244,234,206))
    m_=PE_[q%3]; l=1 if q%2 else -1; s=Peca().cx(a,b,.09,.62,.95,.18,m_).pedra(a,b+.16,.42,(.27,.34,.32),m_,.05,2).pedra(a,b,.82,(.24,.22,.34),m_,.04,2).pedra(a,b-.2,1.2,(.16,.17,.18),m_,.02,2).pedra(a,b-.12,1.27,(.18,.19,.14),PE_[(q+1)%3],.03,2); [s.linha([(a+z*.2,b-.02,.98),(a+z*.17,b-.32,.82),(a+z*.03,b-.42,.98)],.07,m_,6) for z in(-1,1)]; s.pedra(a,b+.05,1.4,(.13,.12,.05),NEVE,.03,1).pedra(a+l*.2,b+.1,1.02,(.12,.14,.05),NEVE,.03,1); [s.cil(a+z*.22,b-.1,.62-.02*z,0,.24,GL,.045,5) for z in(-1,1)]
    s.fecha('romeiro',b-.45,['r',a-.32,b-.42,a+.32,b+.48])
    if vela: u,v=a+l*.5,b-.45; Peca().cil(u,v,0,.07,.16+.08*(q%3),VE_,.065,7).cil(u,v,.16+.08*(q%3),.045,.12,FOGO,0,6).fecha('velar',v-.08); BR.append((u,v,.35,'l'))
FIXO=dict(tronob=dict(cidadela=[(HUB[0],9.8)],tronao=[(-13.2,.8)],molde=[(12.0,5.6)],espadao=[(9.6,-3.2)],coro=[(-13.0,14.4),(12.6,14.4)],bandeiras=[(-8.2,-9.6)]),joelhos=dict()).get(ID,{})
def marco(k):
    R_=dict(muralhaj=4.9,romaria=2.7,laje18=2.2,correntao=2.8,carrocao=2.4,cidadela=5.4,tronao=3.6,molde=2.7,espadao=2.7,coro=3.3,bandeiras=3.0,observ=3.0,relogio=2.6,veu=1.9,palacio=4.6,casav=2.9,fonte=2.3,jardim=2.8,mesav=2.5,sino=1.9,ninho=2.5,ruina=2.6,arco=2.2,acamp=3.4,altar=2.2,lua=2.0,dg=2.8,raide=3.2,caveira=2.8,costelas=2.2,totem=.8,tumbas=2.8,torre=1.6,piramide=5.4,naufragio=3.2,casa=3.2,trigo=3.4,feno=2.0,palafita=2.6,estatuas=2.4,pedras=2.4,poco=1.2,fogo=1.2,barraca=1.8,pesca=2)[k]; p=FIXO[k].pop(0) if FIXO.get(k) else None; (OCU.append((*p,R_)) if p else 0); p=p or acha(R_,y1=12 if k in('piramide','torre','casa','palacio','observ','muralhaj','cidadela','tronao') else 15)
    if not p: return
    x,y=p; m=PED2
    if k=='romaria':
        for q in range(7): romeiro(x-1.9+(q%4)*1.25+(q//4)*.6,y+.9-(q//4)*1.5+rs(-.12,.12),q,q%2==0)
    if k=='laje18':   # laje das dezoito juras: nomes riscados e uma marca de mão
        MR=matr('mrj',[(146,154,184),(172,180,206),(198,206,228)],1.2); GR=mat('grv',(58,66,92)); s=Peca().cx(x,y,.14,3.3,1.5,.28,PED2).cx(x,y+.1,1.55,2.7,.42,2.7,MR).pedra(x,y+.1,2.95,(1.36,.24,.36),MR,.03,3); [s.cx(x-.62+(q%2)*1.24+rs(-.08,.08),y-.13,.62+.27*(q//2),rs(.7,.98),.03,.075,GR) for q in range(16)]; s.cx(x,y-.13,2.86,.5,.03,.12,OURO).pedra(x+.5,y+.05,3.2,(.7,.22,.1),NEVE,.05,2).pedra(x-1.1,y-.4,.3,(.5,.3,.12),NEVE,.05,2); s.fecha('laje18',y-.72,['r',x-1.65,y-.75,x+1.65,y+.75]); [braseiro(x+l*2.0,y-.7) for l in(-1,1)]
    if k=='correntao':   # corrente gigante saindo da neve, presa num gancho
        s=Peca(); n=9
        for q in range(n):
            t=q/(n-1); a,b,z=x-2.4+4.8*t,y+.7*math.sin(t*5),.28+.95*abs(math.sin(t*math.pi*1.5)); g=.42; P=[(a+math.cos(c)*g,b+(0 if q%2 else math.sin(c)*g*.55),z+(math.sin(c)*g*.55 if q%2 else 0)) for c in[i*math.tau/10 for i in range(11)]]; s.linha(P,.115,FER if q%2 else PED2,6)
        [s.pedra(x-2.4+4.8*t,y+.7*math.sin(t*5)-.1,.1,(.55,.4,.14),NEVE,.05,2) for t in(0,.34,.68,1)]; s.fecha('correntao',y-.9,['r',x-2.6,y-.85,x+2.6,y+.8])
    if k=='carrocao':   # carroça de romeiro, tombada, com baú e trouxas
        LO=mat('lonj',(206,196,184)); s=Peca().cx(x,y,.75,2.5,1.25,.14,MAD,ry=.24).cx(x,y-.6,1.02,2.5,.08,.42,MAD,ry=.24).cx(x,y+.6,1.02,2.5,.08,.42,MAE,ry=.24); [s.cil(x-.8,y+b,.62,.58,.12,MAE,.58,14,rx=math.pi/2).cil(x-.8,y+b-.02,.62,.16,.16,FER,.16,8,rx=math.pi/2) for b in(-.72,.84)]; s.cil(x+1.5,y-1.05,.06,.56,.12,MAE,.56,14); [s.linha([(x-.9+q*.7,y-.62,1.35-.16*q),(x-.9+q*.7,y,2.1-.16*q),(x-.9+q*.7,y+.62,1.35-.16*q)],.05,MAE,5) for q in range(3)]; V=[(x-.9,y+.62,1.4),(x+.5,y+.62,1.1),(x+.5,y,1.82),(x-.9,y,2.14)]; s.add(V,[(0,1,2,3),(3,2,1,0)],LO); caixote(s,x-1.9,y-.9,.5); s.pedra(x+.7,y-1.2,.22,(.32,.26,.24),LO,.06,2).pedra(x+.2,y-1.35,.16,(.24,.2,.18),mat('trx',(130,70,80)),.06,2); s.fecha('carrocao',y-.95,['r',x-1.5,y-.75,x+1.5,y+.8]); COL.append(['r',x-2.2,y-1.2,x-1.6,y-.6])
    if k=='muralhaj':   # Portão dos Juramentos: muralha de gelo e ferro com a entrada da dungeon no meio
        MR=matr('mrm',[(86,94,126),(106,116,150),(128,138,172)],1.2); NVB=mat('nvb',(240,247,255)); GL=mat('glf',(150,212,248)); PRV=mat('prv',(38,30,50)); PNJ=mat('pnj',(150,44,56)); s=Peca().cx(x,y+1.6,1.9,9.0,1.0,3.8,MR); [s.cx(x-4.2+q*.93,y+1.6,4.05,.55,1.05,.5,MR).cx(x-4.2+q*.93,y+1.6,4.34,.6,1.1,.1,NVB) for q in range(10)]
        for l in(-1,1):
            a=x+l*3.7; s.cil(a,y+1.2,0,1.12,5.0,MR,1.0,14).cil(a,y+1.2,5.0,1.22,.35,MR,1.22,14); [s.cx(a+math.cos(c)*1.05,y+1.2+math.sin(c)*1.05,5.55,.36,.3,.42,MR,rz=c) for c in[i*math.tau/7 for i in range(7)]]; s.cil(a,y+1.2,5.36,1.05,.1,NVB,1.05,14).cx(a,y+.1,2.6,.95,.05,2.4,PNJ).cx(a,y+.06,2.8,.12,.04,1.1,OURO).cx(a,y+.06,3.0,.55,.04,.12,OURO).cx(a,y+.1,3.86,1.1,.12,.1,FER); [s.cil(a-.4+q*.2,y+.1,1.0-(q%2)*.12,0,.3+(q%2)*.12,GL,.05,5) for q in range(5)]
        s.cx(x,y+1.0,1.75,2.9,.3,3.3,PRV); [s.cx(x+l*1.6,y+.85,1.8,.5,.55,3.6,MR) for l in(-1,1)]; [s.pedra(x+math.cos(c)*1.6,y+.85,3.3+math.sin(c)*.85,(.36,.32,.34),MR,.06,1) for c in[i*math.pi/8 for i in range(9)]]; [s.cil(x-1.2+q*.4,y+.72,2.2-(q%2)*.14,.06,1.6+(q%2)*.14,FER,.06,6) for q in range(7)]; [s.cx(x,y+.72,z,2.9,.08,.1,FER) for z in(2.6,3.2)]; crescente(s,x,y+.42,4.2,.42,OURO)
        s.fecha('muralhaj',y+.5,['r',x-4.7,y+.4,x-1.35,y+2.3]); COL.append(['r',x+1.35,y+.4,x+4.7,y+2.3]); COL.append(['r',x-1.4,y+.75,x+1.4,y+2.3]); PORTAS.append((x,y+.35,'dg')); [braseiro(x+l*1.75,y-1.5) for l in(-1,1)]; BR.append((x,y+.3,1.4,'b2'))
        for l in(-1,1): s=Peca().cx(x+l*3.3,y-.5,.3,1.1,1,.6,PED).cil(x+l*3.3,y-.5,.6,.4,1.5,MR,.28,10).pedra(x+l*3.3,y-.5,2.3,(.28,.28,.3),MR,.06).cx(x+l*3.3,y-.9,1.3,.7,.1,1.3,FER).cx(x+l*3.3,y-.96,1.3,.1,.04,1.1,OURO); s.fecha('estatua',y-1.0,['r',x+l*3.3-.55,y-1.05,x+l*3.3+.55,y])
    if k=='cidadela':   # porta da Cidadela Sem Aurora: fechada, preta, do tamanho de uma montanha
        MR=matr('mrc',[(58,60,96),(76,80,122),(98,104,150)],1.2); NVB=mat('nvb',(240,247,255)); GL=mat('glf',(150,212,248)); PRV=mat('prv',(38,30,50)); PR2=mat('prc',(74,66,106)); LU=mat('luc',(150,220,255)); w=4.6; s=Peca(); [s.cx(x,y-1.7+q*.5,.12+.18*q,7.4-q*.7,1.5,.24,MR) for q in range(4)]; s.cx(x,y+1.9,3.0,w*2,1.2,6.0,MR)
        for l in(-1,1):
            for q,(o,h,r_) in enumerate(((4.6,7.6,.95),(3.0,8.8,.7),(1.9,6.9,.42))): a=x+l*o; s.cil(a,y+1.3-.1*q,0,r_,h,MR,r_*.72,10).cil(a,y+1.3-.1*q,h,r_*.95,1.9-.3*q,MR,0,10); s.pedra(a,y+1.0-.1*q,h+.05,(r_*.9,r_*.5,.14),NVB,.04,2); [s.cx(a,y+1.3-.1*q-r_*.82,h*u,.16,.08,.62,LU) for u in(.55,.75)]
        s.cx(x,y+1.24,2.3,3.0,.14,4.1,PRV); s.cil(x,y+1.31,4.3,1.5,.14,PRV,1.5,20,rx=math.pi/2); [s.cx(x+l*.72,y+1.14,2.25,1.3,.1,3.9,PR2) for l in(-1,1)]; [s.cx(x+l*.72,y+1.06,z,1.2,.06,.12,FER) for l in(-1,1) for z in(1.0,2.2,3.4)]; [s.pedra(x+l*.24,y+1.0,2.2,(.12,.08,.12),LU,0,1) for l in(-1,1)]
        n=13; [s.linha([(x+math.cos(math.pi*q/(n-1))*1.72,y+1.05,4.3+math.sin(math.pi*q/(n-1))*1.72),(x+math.cos(math.pi*q/(n-1))*(2.05+.35*(q%2)),y+.95,4.3+math.sin(math.pi*q/(n-1))*(2.05+.35*(q%2)))],.09,GL,5) for q in range(n)]
        crescente(s,x,y+1.0,6.45,.6,LU); [s.cil(x-4.2+q*.6,y+1.2,5.75-.1*(q%3),0,.45+.2*(q%3),GL,.07,5) for q in range(15) if abs(q-7)>3]; s.fecha('cidadela',y+.4,['r',x-5.5,y+.45,x+5.5,y+2.6]); [braseiro(x+l*3.2,y-1.0) for l in(-1,1)]; BR.append((x,y+.2,1.6,'b2')); COL.append(['r',x-1.6,y+.1,x+1.6,y+.7])
    if k=='tronao':   # o trono de um gigante: mármore, gelo e degraus gastos de joelho
        MR=matr('mrt',[(176,188,220),(204,214,238),(232,238,252)],1.2); GL=mat('glf',(150,212,248)); GL2=mat('glf2',(222,244,255)); AZV=mat('azv',(52,72,142)); s=Peca(); [s.cx(x,y-1.6+q*.42,.13+.24*q,6.0-q*.7,2.0-.1*q,.26,MR) for q in range(4)]; s.cx(x,y+.5,1.35,2.9,2.0,.9,MR).cx(x,y+.35,1.86,2.2,1.6,.12,AZV); [s.cx(x+l*1.45,y+.4,2.05,.5,1.9,.7,MR).pedra(x+l*1.45,y-.6,2.2,(.3,.24,.34),MR,.02,2) for l in(-1,1)]; s.cx(x,y+1.4,3.6,3.0,.5,4.4,MR).cx(x,y+1.12,3.6,2.1,.06,3.4,AZV)
        for q,(a,h) in enumerate(((-1.5,1.4),(-.95,2.0),(-.4,2.7),(.4,2.7),(.95,2.0),(1.5,1.4))): s.cil(x+a,y+1.4,5.7,.24,h*.62,GL2 if q%2 else GL,0,6)
        crescente(s,x,y+1.02,4.75,.5,MR); [s.cil(x-1.2+q*.4,y+1.1,1.84-.02*q,0,.3+.12*(q%3),GL,.05,5) for q in range(7)]; [s.pedra(x+a,y+b,z,(.7,.4,.12),NEVE,.05,2) for a,b,z in((-2.2,-1.2,.36),(2.0,-.9,.6),(.6,-1.7,.3))]; s.fecha('tronao',y-1.9,['r',x-2.6,y-1.1,x+2.6,y+1.7]); COL.append(['r',x-3.0,y-2.2,x+3.0,y-1.1]); BR.append((x,y-.4,1.4,'l'))
    if k=='molde':   # o molde da coroa, com a prata da lua ainda acesa, e a forja fria
        LUZV=mat('luzv',(206,224,255)); PV_=mat('prat',(150,196,250)); GRV=mat('grm',(70,64,92)); s=Peca().cil(x,y,0,2.0,.5,PED2,1.9,22).cil(x,y,.5,1.7,.14,GRV,1.7,22); P=[(x+math.cos(a)*1.25,y+math.sin(a)*1.2,.68) for a in[q*math.tau/18 for q in range(19)]]; s.linha(P,.16,LUZV,7); [s.linha([(x+math.cos(a)*1.25,y+math.sin(a)*1.2,.68),(x+math.cos(a)*(1.62 if q%2 else 1.75),y+math.sin(a)*(1.56 if q%2 else 1.68),.68)],.1,PV_ if q%2 else LUZV,5) for q,a in enumerate(i*math.tau/9+.17 for i in range(9))]; s.cil(x,y,.6,.5,.2,PED,.4,12); s.fecha('molde',y-1.7,['c',x,y,2.0]); BR.append((x,y-.4,1.5,'b2'))
        s=Peca().cil(x+2.4,y+.9,0,.3,1.1,FER,.3,8).cx(x+2.4,y+.9,1.2,1.0,.4,.3,FER).cil(x+1.95,y+.9,1.18,.05,.5,FER,.16,8,ry=-math.pi/2); s.fecha('bigorna',y+.6,['r',x+1.9,y+.55,x+2.9,y+1.2]); BR.append((x,y,.9,'l'))
    if k=='espadao':   # dezoito espadas fincadas em círculo: doze já foram levadas
        LUZV=mat('luzv',(206,224,255)); PV_=mat('prat2',(176,192,226)); s=Peca().cil(x,y,0,2.4,.12,PED2,2.3,24); s.fecha('chaoesp',y+9)
        for q in range(18):
            a=q*math.tau/18; u,v=x+math.cos(a)*2.05,y+math.sin(a)*1.95
            if q%3: Peca().cx(u,v,.14,.24,.1,.04,PRE).fecha('fenda',v+9); continue
            t=rs(-.16,.16); s=Peca().cx(u+t*.5,v,.62,.17,.05,1.0,PV_,ry=t).cx(u+t*.5,v-.03,.62,.05,.05,1.0,LUZV,ry=t).cx(u+t*1.12,v,1.17,.56,.1,.09,OURO,ry=t).cil(u+t*1.16,v,1.2,.045,.34,MAE,.045,6).pedra(u+t*1.4,v,1.6,(.08,.07,.08),OURO,0,1); s.fecha('espadaf',v-.1,['c',u,v,.2]); BR.append((u,v,.35,'l'))
    if k=='coro':   # arquibancada do coro: bancos em degrau e estantes de música
        MR=matr('mrt',[(176,188,220),(204,214,238),(232,238,252)],1.2); PAP=mat('papc',(240,232,210)); s=Peca(); [s.cx(x,y+.2+q*.75,.2+.3*q,4.2-q*.3,.72,.4+.6*q,MR) for q in range(3)]; [s.pedra(x-1.6+q*1.6,y+.4+.3*(q%2),.55+.25*(q%2),(.6,.24,.1),NEVE,.05,2) for q in range(3)]; [s.cx(x+l*2.05,y+.95,1.1,.2,2.0,2.2,MR).pedra(x+l*2.05,y+.0,2.3,(.18,.18,.24),CRIS[1],0,2) for l in(-1,1)]; s.fecha('coro',y-.2,['r',x-2.2,y-.18,x+2.2,y+2.0])
        for a in(-1.2,0,1.2): s=Peca().cil(x+a,y-1.2,0,.2,.08,FER,.2,8).cil(x+a,y-1.2,.08,.04,.85,FER,.04,6).cx(x+a,y-1.2,1.05,.56,.06,.42,FER,rx=-.5).cx(x+a,y-1.27,1.07,.46,.03,.34,PAP,rx=-.5); s.fecha('estante',y-1.35,['c',x+a,y-1.2,.2])
    if k=='bandeiras':   # as bandeiras dos povos que subiram até aqui
        for q,(a,b,c) in enumerate(((-1.8,.3,(150,50,54)),(-.6,.8,(70,110,160)),(.6,.8,(236,150,60)),(1.8,.3,(96,150,110)))): m_=mat('bnd%d'%q,c); s=Peca().cil(x+a,y+b,0,.06,3.0,MAE,.05,7).cx(x+a,y+b,.12,.5,.4,.24,PED2).pedra(x+a,y+b,3.08,(.09,.09,.13),OURO,.02,1); V=[(x+a+.04,y+b-.03,2.9),(x+a+1.05,y+b-.12,2.75),(x+a+.85,y+b-.06,2.35),(x+a+1.1,y+b-.12,1.95),(x+a+.04,y+b-.03,1.85)]; s.add(V,[(0,1,2,3,4),(4,3,2,1,0)],m_); s.cx(x+a+.42,y+b-.14,2.38,.26,.04,.26,OURO,ry=.78); s.fecha('bandeira',y+b-.2,['c',x+a,y+b,.24])
    if k=='ruina': coluna(x-1.6,y+1,rs(1,2.4)); coluna(x+1.5,y+1.1,rs(1,2.4)); murete(x-1.7,y-.6,random.randint(3,5)); rocha(x+1.7,y-1,.35)
    if k=='arco': arco(x,y); rocha(x+2.4,y-.5,.35)
    if k=='acamp': c=LON[random.randint(0,3)]; tenda(x-1.5,y+.8,.8,c,LON[0]); barraca(x+1.7,y+.9,c); fogueira(x+.2,y-1.3); s=Peca(); caixote(s,x-2.4,y-1.2); caixote(s,x-1.9,y-1.5,.45); barril(s,x+2.4,y-.9); s.fecha('tralha',y-1.5,[['c',x-2.2,y-1.3,.5],['c',x+2.4,y-.9,.28]])
    if k=='altar': altar(x,y); braseiro(x-2,y-.6); braseiro(x+2,y-.6)
    if k=='lua': lua(x,y)
    if k in('dg','raide'): porta_dg(x,y,None,CRIS[0] if k=='dg' else FOGO); braseiro(x-2.5,y-.6); braseiro(x+2.5,y-.6)
    if k=='caveira': caveira(x,y,rs(.8,1.05))
    if k=='costelas': costelas(x,y-1.4,rs(.9,1.1))
    if k=='totem': totem(x,y)
    if k=='tumbas': [tumulo(x-1.8+i*1.2,y+.9-j*1.7,(i+j)%3==0) for i in range(4) for j in range(2) if random.random()<.88]; morta(x+2.3,y+1.2,.8)
    if k=='torre':
        s=Peca(); [s.linha([(x+a*1.15,y+b*1.15,0),(x+a,y+b,3.0)],.09,MAE) for a in(-.8,.8) for b in(-.6,.6)]; [s.cx(x-.9+q*.36,y,3.0,.34,1.6,.1,MAD) for q in range(6)]; s.cx(x,y-.78,3.62,2,.1,.1,MAD); [s.cx(x+a,y+b,3.85,.1,.1,1.6,MAE) for a in(-.85,.85) for b in(-.7,.6)]; [s.cx(x-1.05+q*.42,y,4.7,.42,2,.07,LON[1 if q%2 else 0],rx=.2) for q in range(6)]; s.fecha('torre',y-.8,[['c',x+a,y+b,.14] for a in(-.85,.85) for b in(-.65,.65)])
    if k=='piramide': piramide(x,y)
    if k=='naufragio': naufragio(x,y)
    if k=='casa':
        import nat; q_=random.choice(((178,72,58),(206,158,62),(122,120,132),(96,132,84),None)); casa(x,y,4.4,3.0,porta=rs(-1,1),tel=[nat.mat('tc%d%d'%(sum(q_),i),tuple(max(0,min(255,int(c*f))) for c in q_)) for i,f in enumerate((1,1.12,.88,1.22))] if q_ else None); OCU.append((x,y-3,1.2))
    if k=='trigo': trigal(x-2.7,y-2.2,x+2.7,y+2.2); cerca([(x-3,y+2.5),(x+3,y+2.5)]); cerca([(x-3,y-2.5),(x-.8,y-2.5)])
    if k=='feno': [Peca().cil(a,b-.4,.42,.42,.85,PALHA,.42,16,rx=-math.pi/2).fecha('feno',b-.4,['r',a-.42,b-.4,a+.42,b+.45]) for a,b in((x-1,y),(x+.2,y-.7),(x+1.2,y+.4))]
    if k=='sino':   # sino de mergulho no tripé, em cima do buraco no gelo
        COB=mat('cob',(196,118,60)); COE=mat('coe',(146,84,48)); AGF=mat('agf',(26,58,98)); s=Peca().cil(x,y,-.05,1.05,.1,AGF,1.0,20); [s.pedra(x+math.cos(a)*1.12,y+math.sin(a)*1.05,.06,(.24,.2,.12),NEVE,.05,1) for a in[q*math.tau/11 for q in range(11)]]
        T=[(x+math.cos(a)*1.75,y+math.sin(a)*1.3) for a in(.52,2.62,4.71)]; [s.linha([(a,b,0),(x,y,3.5)],.11,MAE,7) for a,b in T]; s.cil(x,y,3.4,.2,.26,FER,.16,8); s.cil(x,y,2.5,.04,.95,FER,.04,5); s.cil(x,y,1.0,.62,.95,COB,.56,16).cil(x,y,1.95,.56,.36,COB,.24,16).cil(x,y,.94,.68,.12,COE,.68,16).cil(x,y,1.7,.6,.08,COE,.6,16).cil(x,y,2.3,.12,.2,COE,.08,8); [s.pedra(x+q*.22,y-.57,1.42,(.13,.05,.15),VID,0,1) for q in(-1,1)]; s.fecha('sino',y-1.35,[['c',a,b,.2] for a,b in T]+[['c',x,y,1.0]]); caixote(s2:=Peca(),x+2.1,y-.5,.5); barril(s2,x+2.1,y+.3); s2.fecha('tralha',y-.8,['r',x+1.8,y-.8,x+2.4,y+.6])
    if k=='observ':   # observatório: torre redonda, cúpula partida e a luneta de latão ainda apontada para o céu vazio
        LAT=mat('lat',(206,154,74)); LAE=mat('lae',(150,104,54)); CUP=[mat('cup%d'%i,c) for i,c in enumerate(((60,110,120),(78,136,142),(46,88,100)))]; NVB=mat('nvb',(240,247,255)); PRV=mat('prv',(38,30,50)); s=Peca().cil(x,y,0,2.35,.3,PED2,2.3,22).cil(x,y,.3,2.0,2.3,PED,1.95,22).cil(x,y,2.6,2.15,.22,PED2,2.15,22)
        [s.cx(x+math.sin(a)*2.0,y-math.cos(a)*2.0,1.5,.34,.16,1.0,VID,rz=a) for a in(-1.0,1.0)]; s.cx(x,y-1.98,1.05,.95,.2,1.5,PRV).cx(x,y-2.03,1.86,1.2,.2,.16,PED2)
        n=18; ro=(2.0,1.78,1.3,.62); zo=(2.82,3.6,4.25,4.62)
        for j in range(3):
            for q in range(n):
                a,b=q*math.tau/n,(q+1)*math.tau/n; m=(a+b)/2
                if math.cos(m-3.5)>.2-.16*j and True: continue   # lado da frente caído
                V=[(x+math.cos(c)*ro[i],y+math.sin(c)*ro[i],zo[i]) for i,c in((j,a),(j,b),(j+1,b),(j+1,a))]; V+=[(u*.94+x*.06,v*.94+y*.06,w-.06) for u,v,w in V]; s.add(V,[(0,1,2,3),(7,6,5,4),(0,4,5,1),(1,5,6,2),(2,6,7,3),(3,7,4,0)],CUP[(q+j)%3])
        s.linha([(x+.35,y+.3,2.75),(x+.1,y+.1,3.6)],.2,LAE,8); [s.linha([(x+.55-(a+.0)*1.0,y+.45-a*1.05,3.25+a*.78),(x+.55-b*1.0,y+.45-b*1.05,3.25+b*.78)],e,m_,12) for a,b,e,m_ in((0,.8,.2,LAT),(.75,1.5,.27,LAT),(1.42,1.62,.33,LAE),(.7,.8,.3,LAE))]; s.pedra(x-1.08,y-1.27,4.53,(.24,.22,.24),VID,0,2)
        [s.pedra(x+math.cos(a)*2.05,y+math.sin(a)*2.0,2.86,(.36,.3,.1),NVB,.05,1) for a in(.2,1.0,1.9,2.8,5.6)]; s.fecha('observ',y-2.05,['c',x,y,2.3]); [Peca().pedra(x+a,y+b,.18,(.42,.3,.2),CUP[i],.15,2).fecha('caco',y+b,['c',x+a,y+b,.34]) for i,(a,b) in enumerate(((-2.5,-1.5),(2.6,-1.1),(1.7,-2.6)))]; BR.append((x,y-2,1.4,'l'))
    if k=='relogio':   # relógio de sol gigante, parado
        LAT=mat('lat',(206,154,74)); GR=mat('grv',(58,66,92)); s=Peca().cil(x,y,0,2.5,.26,PED2,2.4,26).cil(x,y,.26,2.15,.12,PED,2.15,26); [s.cx(x+math.cos(a)*1.78,y+math.sin(a)*1.78,.41,.5 if q%3==0 else .34,.12,.05,LAT if q%3==0 else GR,rz=a) for q,a in enumerate(i*math.tau/12 for i in range(12))]; s.cil(x,y,.38,.3,.05,LAT,.3,14)
        V=[(x-.09,y-.75,.4),(x-.09,y+1.15,.4),(x-.09,y+1.15,2.6),(x+.09,y-.75,.4),(x+.09,y+1.15,.4),(x+.09,y+1.15,2.6)]; s.add(V,[(0,2,1),(3,4,5),(0,3,5,2),(1,2,5,4),(0,1,4,3)],LAT); s.pedra(x-1.2,y+1.2,.42,(.6,.4,.08),NEVE,.06,2).pedra(x+1.4,y-1.1,.42,(.45,.3,.07),NEVE,.06,2); s.fecha('relogio',y-.8,[['c',x,y+.2,.8]]); [Peca().cx(x+math.cos(a)*2.9,y+math.sin(a)*2.7,.5,.42,.36,1.0+.4*(i%2),PED2,rx=.06*(i-1)).fecha('marco',y+math.sin(a)*2.7-.18,['c',x+math.cos(a)*2.9,y+math.sin(a)*2.7,.28]) for i,a in enumerate((.5,1.57,2.64))]
    if k=='veu':   # pedaço da aurora caído no chão, em pé como cortina
        VE=[[mat('ve%d%d'%(i,j),c) for j,c in enumerate(cs)] for i,cs in enumerate((((40,170,160),(96,226,190),(196,255,232)),((78,96,216),(112,150,246),(190,226,255)),((132,84,220),(176,132,250),(232,206,255))))]; n=22; an=rs(-.35,.35); L_=1.9; s=Peca(); H_=[1.7+.5*math.sin(q*.7+x)+.35*math.sin(q*1.9+y) for q in range(n+1)]
        X_=lambda q,e:(x+(q/n-.5)*2*L_*math.cos(an)-math.sin(q*.95+x)*.34*math.sin(an),y+(q/n-.5)*2*L_*math.sin(an)+math.sin(q*.95+x)*.34+e)
        for q in range(n):
            for j,(u,v) in enumerate(((0,.34),(.34,.7),(.7,1))):
                a,b=X_(q,0),X_(q+1,0); m=VE[2-(q*3//n if j else (q+4)*3//(n+8))][j if (q%4) else min(2,j+1)]; V=[(*a,H_[q]*u),(*b,H_[q+1]*u),(*b,H_[q+1]*v),(*a,H_[q]*v)]; V+=[(p,o+.07,w) for p,o,w in V]; s.add(V,[(0,1,2,3),(7,6,5,4),(3,2,6,7),(0,3,7,4),(1,5,6,2)],m)
        [s.pedra(x+rs(-2,2),y+rs(-.7,.2),.08,(rs(.08,.2),rs(.07,.14),rs(.08,.2)),VE[q%3][1],.2,1) for q in range(9)]; s.fecha('veu',y-.45,[['c',x+(q/6-.5)*2*L_*math.cos(an),y+(q/6-.5)*2*L_*math.sin(an),.36] for q in range(7)]); BR.append((x-.8,y-.5,1.0,'l')); BR.append((x+.8,y-.5,1.0,'l'))
    if k=='casav':   # casa rica sem telhado: paredes quebradas, vigas e neve lá dentro
        w,d=2.35,1.8; PV=matr('pv',[(148,142,152),(170,164,172),(192,188,196)],1.6); NVB=mat('nvb',(240,247,255)); TL=mat('tlv',(58,76,128)); alt=lambda u:max(.35,1.9+.7*math.sin(u*2.1+x)+.4*math.sin(u*4.7+y))
        def mur(x0,y0,x1,y1,jan=()):
            L=math.hypot(x1-x0,y1-y0); n=max(2,int(L/.42)); s=Peca(); hz=abs(x1-x0)>abs(y1-y0)
            for q in range(n):
                t=(q+.5)/n; a,b=x0+(x1-x0)*t,y0+(y1-y0)*t; h=alt(a+b); W=L/n+.01; j=any(abs(t-c)<.09 for c in jan)
                if j and h>1.5: s.cx(a,b,.4,W if hz else .32,.32 if hz else W,.8,PV).cx(a,b,(h+1.6)/2,W if hz else .32,.32 if hz else W,h-1.6,PV) if h>1.7 else s.cx(a,b,.4,W if hz else .32,.32 if hz else W,.8,PV)
                else: s.cx(a,b,h/2,W if hz else .32,.32 if hz else W,h,PV)
                if q%2==0 or h>2.2: s.cx(a,b,h+.03,(W if hz else .36),(.36 if hz else W),.09,NVB)
            s.fecha('parede',min(y0,y1)-.16,['r',min(x0,x1)-.16,min(y0,y1)-.16,max(x0,x1)+.16,max(y0,y1)+.16])
        mur(x-w,y+d,x+w,y+d,(.25,.72)); mur(x-w,y-d,x-w,y+d-.2); mur(x+w,y-d+.9,x+w,y+d-.2); mur(x-w,y-d,x-.75,y-d,(.5,)); s=Peca(); [s.linha([(x-w+.3+q*1.2,y+d-.1,2.2-.3*q),(x-w+.9+q*1.1,y-.5-.3*q,.12)],.09,MAE,6) for q in range(3)]; s.pedra(x+.9,y+.4,.1,(.9,.6,.22),NVB,.06,2); [s.cx(x+a,y+b,.12,.5,.34,.07,TL,rz=c,rx=.2) for a,b,c in((-1.2,-.4,.4),(.2,-.9,1.1),(1.5,-.8,2.0))]; s.fecha('viga',y-.8,['r',x-w+.4,y-.6,x+.9,y+.9])
    if k=='palacio':   # fachada do palácio: escadaria, seis colunas, frontão com a lua e as asas quebradas
        MR=matr('mrv',[(150,156,182),(176,184,206),(204,212,230)],1.2); AZV=mat('azv',(52,72,142)); NVB=mat('nvb',(240,247,255)); LUZV=mat('luzv',(206,224,255)); PRV=mat('prv',(38,30,50)); w=3.7; s=Peca(); [s.cx(x,y-1.5+q*.36,.1+q*.16,(w*2+.5)-q*.35,1.7,.2,MR) for q in range(4)]; s.cx(x,y+.75,.35,w*2+.2,2.7,.7,MR)
        s.cx(x,y+1.75,2.2,w*2,.4,3.2,MR).cx(x,y+1.5,1.75,1.5,.2,2.3,PRV).cx(x,y+1.44,3.0,1.8,.2,.2,OURO); [s.cx(x+l*2.3,y+1.52,2.1,.75,.12,1.5,VID).cx(x+l*2.3,y+1.48,1.28,.95,.2,.12,MR) for l in(-1,1)]
        for q in range(6):
            a=x+(q-2.5)*1.36; h=(3.0,3.0,3.0,3.0,1.2,2.1)[q]; s.cx(a,y-.3,.8,.6,.6,.2,MR).cil(a,y-.3,.88,.23,h,MR,.2,12); s.cx(a,y-.3,.9+h,.6,.6,.18,MR) if h>2.9 else s.pedra(a,y-.3,.92+h,(.24,.22,.1),NVB,.05,1)
        s.cx(x-1.36,y-.3,4.15,5.0,.7,.36,MR).cx(x-1.36,y-.3,4.36,5.2,.8,.12,NVB); V=[(x-3.9,y-.6,4.4),(x+1.1,y-.6,4.4),(x+.2,y-.6,5.0),(x-1.36,y-.6,5.75)]; V+=[(a,y+.0,c) for a,b,c in V]; s.add(V,[(0,1,2,3),(7,6,5,4),(0,3,7,4),(3,2,6,7),(2,1,5,6)],MR); s.pedra(x-1.36,y-.68,4.95,(.34,.07,.34),LUZV,0,3).pedra(x-1.22,y-.74,5.02,(.27,.06,.27),MR,0,3)
        [s.cx(x+l*1.36,y-.36+(l>0)*.02,2.6,.62,.05,1.9,AZV).cx(x+l*1.36,y-.4,2.7,.2,.04,.8,OURO) for l in(-1,)]; [s.pedra(x+a,y-.9+b,.5+c,(.8,.4,.12),NVB,.06,2) for a,b,c in((-2.4,-.6,.0),(1.9,-.3,.1),(.4,-1.1,-.15))]; s.fecha('palacio',y-.7,['r',x-w-.1,y-.62,x+w+.1,y+1.95]); s2=Peca().cil(x+2.2,y-2.9,.24,.23,1.5,MR,.2,12,ry=math.pi/2); s2.fecha('coluna',y-3.1,['r',x+2.1,y-3.15,x+3.8,y-2.7]); [braseiro(x+l*3.2,y-2.75) for l in(-1,)]; BR.append((x-1.4,y-1,4.9,'l'))
    if k=='fonte':   # fonte congelada no meio do jorro, com a dama que segura a jarra
        MR=matr('mrv',[(150,156,182),(176,184,206),(204,212,230)],1.2); GL=mat('glf',(150,212,248)); GL2=mat('glf2',(222,244,255)); s=Peca().cil(x,y,0,2.1,.55,MR,2.0,24).cil(x,y,.56,1.75,.05,GL,1.75,24).cil(x,y,.4,.42,1.1,MR,.32,12).cil(x,y,1.5,.4,.3,MR,1.05,18).cil(x,y,1.8,.95,.05,GL,.95,18); s.cil(x,y,1.8,.32,.75,MR,.2,10).pedra(x,y,2.72,(.22,.18,.28),MR,.02,2).pedra(x,y,3.12,(.14,.15,.17),MR,.02,2).linha([(x+.18,y,2.85),(x+.42,y-.12,2.95),(x+.5,y-.2,3.2)],.07,MR,6).cil(x+.5,y-.2,3.1,.1,.26,MR,.13,8)
        [s.linha([(x+math.cos(a)*.95,y+math.sin(a)*.95,1.82),(x+math.cos(a)*1.25,y+math.sin(a)*1.2,1.55),(x+math.cos(a)*1.36,y+math.sin(a)*1.3,.6)],.075,GL2 if q%2 else GL,6) for q,a in enumerate(i*math.tau/11 for i in range(11))]; s.linha([(x+.55,y-.25,3.3),(x+.8,y-.45,3.1),(x+.86,y-.5,1.85)],.06,GL2,6); [s.pedra(x+math.cos(a)*2.05,y+math.sin(a)*2.0,.58,(.36,.26,.09),NEVE,.05,1) for a in(.3,1.4,2.7,3.9)]; s.fecha('gelofonte',y-2.0,['c',x,y,2.12])
    if k=='jardim':   # jardim da rainha: canteiros de rosas azuis de gelo, em volta de um banco
        FOL=mat('folj',(48,112,88)); FO2=mat('folj2',(78,148,108)); RSA=[mat('rsa%d'%i,c) for i,c in enumerate(((92,140,240),(150,190,255),(222,238,255)))]
        for a,b,c,d in((-1.75,1.2,1.3,.42),(1.75,1.2,1.3,.42),(-1.75,-1.2,1.3,.42),(1.75,-1.2,1.3,.42)):
            s=Peca().cx(x+a,y+b,.12,c*2,d*2,.24,PED2); [s.pedra(x+a+rs(-c+.25,c-.25),y+b+rs(-.2,.2),.42,(.3,.24,.28),(FOL,FO2)[q%2],.12,1) for q in range(7)]
            for q in range(9): u,v,z=x+a+rs(-c+.15,c-.15),y+b+rs(-.36,.1),rs(.55,.85); s.pedra(u,v,z,(.13,.12,.11),RSA[q%2],.05,1).pedra(u,v-.07,z+.05,(.06,.05,.05),RSA[2],0,1)
            s.fecha('canteiro',y+b-d,['r',x+a-c,y+b-d,x+a+c,y+b+d])
        Peca().cx(x,y+1.5,.42,1.3,.42,.1,PED2).cx(x-.5,y+1.5,.2,.16,.36,.4,PED2).cx(x+.5,y+1.5,.2,.16,.36,.4,PED2).cx(x,y+1.72,.75,1.3,.1,.55,PED2).fecha('banco',y+1.28,['r',x-.65,y+1.28,x+.65,y+1.78])
    if k=='mesav':   # a última ceia: mesa comprida servida, coberta de geada
        TOA=mat('toa',(206,212,232)); TO2=mat('toa2',(120,44,64)); s=Peca().cx(x,y,.68,4.4,1.15,.1,TOA).cx(x,y-.56,.5,4.4,.06,.36,TOA).cx(x,y,.735,4.42,.36,.02,TO2).cx(x,y-.6,.5,.4,.03,.36,TO2); [s.cx(x+a,y+b,.32,.16,.16,.64,MAE) for a in(-1.9,0,1.9) for b in(-.35,.35)]; [s.cil(x+a,y+b,.74,.17,.03,PED2,.17,10) for a in(-1.8,-1.08,-.36,.36,1.08,1.8) for b in(-.36,.36)]; [s.cil(x+a,y+b,.74,.04,.2,OURO,.07,7) for a in(-1.5,-.7,.7,1.5) for b in(-.3,.3)]; [s.cil(x+a,y,.74,.05,.3,OURO,.04,7).cil(x+a,y,1.04,.03,.12,VID,0,6) for a in(-1.2,1.2)]; s.pedra(x,y,.92,(.3,.2,.16),MAE,.04,2).pedra(x,y,1.04,(.24,.16,.06),NEVE,.05,1); s.fecha('mesav',y-.62,['r',x-2.25,y-.62,x+2.25,y+.62]); BR.append((x-1.2,y,1.1,'l')); BR.append((x+1.2,y,1.1,'l'))
        for q,a in enumerate((-1.8,-.6,.6,1.8)):
            for l in(-1,1):
                if q==3 and l<0: continue
                s=Peca().cx(x+a,y+l*1.05,.42,.46,.44,.08,TO2); [s.cx(x+a+u,y+l*1.05+v,.2,.07,.07,.4,MAE) for u in(-.18,.18) for v in(-.17,.17)]; s.cx(x+a,y+l*1.25,.86,.46,.07,.85,MAE).pedra(x+a,y+l*1.05,.48,(.2,.18,.05),NEVE,.05,1); s.fecha('cadeira',y+l*1.05-.24,['r',x+a-.24,y+l*1.05-.28,x+a+.24,y+l*1.05+.28])
    if k=='ninho':   # ninho de serpe: galhos, ossos e ovos do tamanho de um homem
        OVO=[mat('ovo%d'%i,c) for i,c in enumerate(((226,232,242),(196,210,230),(170,190,220)))]; OSN=mat('osn',(232,224,200)); s=Peca(); n=30
        for r_ in range(3):
            for q in range(n): a=q*math.tau/n+r_*.1; R=1.95-.14*r_; b=a+rs(.35,.55); s.linha([(x+math.cos(a)*R,y+math.sin(a)*R*.82,.08+.2*r_+rs(0,.08)),(x+math.cos(b)*(R+rs(-.2,.2)),y+math.sin(b)*(R+rs(-.2,.2))*.82,.16+.22*r_+rs(0,.12))],.075,OSN if (q+r_)%6==0 else (MAE if q%2 else MAD),5)
        [s.linha([(x+math.cos(a)*1.9,y+math.sin(a)*1.55,.3),(x+math.cos(a)*2.4,y+math.sin(a)*1.95,.95),(x+math.cos(a)*2.3,y+math.sin(a)*1.9,1.5)],.09,OSN,6) for a in(.3,1.2,2.0,2.9)]; s.cil(x,y,0,1.7,.12,mat('palhn',(150,140,130)),1.7,18)
        for i,(a,b,e) in enumerate(((-.62,.25,1.0),(.55,.38,1.1),(.02,-.4,.92))): s.pedra(x+a,y+b,.62*e,(.4*e,.4*e,.58*e),OVO[i],.02,3); [s.pedra(x+a+math.sin(q*2.1)*.3*e,y+b-.27*e,.5*e+.16*q*e,(.07,.05,.07),OVO[(i+1)%3],0,1) for q in range(4)]
        s.fecha('ninho',y-1.7,['c',x,y,1.75])
    if k=='palafita':
        s=Peca(); [s.cil(x+a,y+b,-.4,.1,1.2,MAE,.1,7) for a in(-1.6,0,1.6) for b in(-1.1,1.1)]; [s.cx(x-1.8+q*.36,y,.75,.34,2.6,.1,MAD) for q in range(11)]; s.cx(x,y+.2,1.7,2.6,1.7,1.8,MAD); [s.cx(x+l*.8,y+.2,3.0,2.0,2.4,.12,PALHA,ry=l*.75) for l in(-1,1)]; s.cx(x,y-.68,1.45,.7,.08,1.3,PRE).fecha('palafita',y-1.2,['r',x-2,y-1.3,x+2,y+1.3])
    if k=='estatuas':
        for l in(-1.4,1.4): Peca().cx(x+l,y,.3,1.1,1,.6,PED).cil(x+l,y,.6,.4,1.6,PED2,.28,10).pedra(x+l,y,2.45,(.3,.3,.32),PED2,.06).cx(x+l,y-.42,1.4,.12,.12,1.7,FER).fecha('estatua',y-.5,['r',x+l-.6,y-.55,x+l+.6,y+.55])
    if k=='pedras': [Peca().cx(x+math.cos(a)*2,y+math.sin(a)*1.8,.8,.6,.45,rs(1.4,2.2),PED,rz=a,rx=rs(-.1,.1)).fecha('menir',y+math.sin(a)*1.8-.2,['c',x+math.cos(a)*2,y+math.sin(a)*1.8,.32]) for a in[q*1.047 for q in range(6)]]
    if k=='poco': poco(x,y)
    if k=='fogo': fogueira(x,y)
    if k=='barraca': barraca(x,y,random.choice(LON[1:]))
    if k=='pesca': barraca(x,y,LON[2]); s=Peca(); barril(s,x+1.6,y-.8); s.fecha('barril',y-1,['c',x+1.6,y-.8,.28])
if VILA:
    AZM=[mat('m%d'%i,c) for i,c in enumerate(((78,72,150),(96,88,176),(66,60,130)))]; DOU=[mat('d%d'%i,c) for i,c in enumerate(((196,60,48),(216,80,58),(176,48,44)))]; MARF=matr('marf',[(224,206,180),(238,224,200),(248,238,220)],1.4); PRATA=matr('prata',[(170,180,204),(192,202,222),(214,222,238)],1.4); BARRO=matr('barro',[(196,150,100),(214,170,118),(230,190,140)],1.2)
    if VILA=='gelo':
        import re as _re; PNO=mat('pno',(92,62,50)); BR_=[mat('nv%d'%i,c) for i,c in enumerate(((236,244,255),(222,234,250),(246,250,255),(200,216,238)))]; TAB=[mat('tb%d'%i,c) for i,c in enumerate(((74,84,112),(88,98,128),(64,72,98)))]
        def casa_norte(x,y,nm,w=4.4,d=3.2):   # casa comprida de madeira, neve no telhado e cabeças de dragão nas pontas
            global PAR; g_=globals(); import nat; o=nat.PAR; nat.PAR=MAD; casa(x,y,w,d,h=2.0,porta=0,tel=TAB,cham=1,rot=nm); nat.PAR=o; ta=math.tan(.72); zt=2.3+(d/2)*ta+.2; s=Peca()
            for lado in(-1,1):   # manta de neve com a borda irregular, grossa em cima
                n=15; W=w+.86; q=[.60+.16*math.sin(k*1.7+x)+.11*math.sin(k*3.1+y) for k in range(n+1)]; X_=lambda k:x-W/2+k*W/n; P_=lambda k,u,e:(X_(k),y+lado*(d/2+.42)*u,2.3-.42*ta+(d/2+.42)*ta*(1-u)+.2+e)
                V=[P_(k,u,e) for k in range(n+1) for u,e in((0,.14),(q[k]*.5,.17),(q[k],.07),(q[k],-.06))]; F_=[(4*k+c,4*k+4+c,4*k+5+c,4*k+1+c) for k in range(n) for c in(0,1)]
                s.add(V,F_ if lado>0 else [t[::-1] for t in F_],NEVE); s.add(V,[(4*k+2,4*k+6,4*k+7,4*k+3) for k in range(n)],BR_[3])
            for l in(-1,1): X=x+l*(w/2+.42); s.linha([(X-l*.3,y,zt),(X+l*.12,y,zt+.35),(X+l*.3,y,zt+.85),(X+l*.62,y,zt+.92)],.09,OURO,6); [s.linha([(X-l*.06,y-q*.55,zt-.45),(X-l*.06,y+q*.12,zt+.3)],.07,MAE,5) for q in(-1,1)]
            [s.cil(x-w/2+.3+k*(w-.6)/7,y-d/2-.42,1.72-(k%3)*.06,.0,.3+(k%3)*.1,CRIS[1],.05,5) for k in range(8)]; s.fecha('empena',y-d/2-.05)
        def pira(x,y):   # a Última Chama: a fogueira que nunca apagou
            s=Peca().cil(x,y,0,2.3,.28,PED2,2.2,20).cil(x,y,.28,1.7,.26,PED,1.6,20).cil(x,y,.54,.75,.8,PED2,.6,12).cil(x,y,1.3,.7,.5,FER,1.25,14); [s.cx(x+math.cos(a)*1.16,y+math.sin(a)*1.16,1.86,.14,.14,.5,OURO) for a in[k*math.tau/8 for k in range(8)]]
            [s.linha([(x+math.cos(a)*.7,y+math.sin(a)*.6,1.75),(x-math.cos(a)*.2,y-math.sin(a)*.2,2.5)],.13,MAE,6) for a in[k*1.05 for k in range(6)]]; F2=mat('fg2',(255,226,120)); F3=mat('fg3',(236,92,48))
            for k in range(7): a=k*.9; s.cil(x+math.cos(a)*.55,y+math.sin(a)*.5,1.7,.42,1.5+.35*(k%3),F3 if k%2 else FOGO,0,7)
            s.cil(x,y-.1,1.8,.62,2.6,FOGO,0,8).cil(x,y-.3,1.8,.42,1.8,F2,0,7); s.fecha('pira',y-2.0,['c',x,y,2.25]); [BR.append((x+a,y-.6,2.2,'b')) for a in(-.5,.5)]; BR.append((x,y,3.2,'b'))
        _t=open('porto.py').read(); VELA=mat('vela',(226,232,240)); VELS=mat('vels',(196,208,226)); CAS=matr('cas',[(84,60,52),(102,74,60),(122,92,72)],2); BAN=mat('ban',(206,84,48)); CORD=mat('cord',(196,160,104)); exec(_t[_t.index('def barco('):_t.index('barco(NAVIO')])
    if VILA=='skarn':
        import nat; COUR=[mat('ck%d'%i,c) for i,c in enumerate(((118,88,72),(138,104,84),(100,74,64),(152,120,98)))]; OSS=mat('oss',(236,228,206)); OSE=mat('ose',(196,184,160)); PDR=matr('pdr',[(108,116,138),(130,138,160),(156,164,184)],1.5); NV_=mat('nvk',(240,246,255)); AZF=mat('azf',(70,110,160))
        def casa_skarn(x,y,nm,w=5.8,d=3.8):   # salão de gigante: parede de pedra, telhado de couro e costelas de baleia por cima
            o=nat.PAR; nat.PAR=PDR; casa(x,y,w,d,h=2.5,porta=0,tel=COUR,cham=1,rot=nm); nat.PAR=o; ta=math.tan(.72); zt=2.8+(d/2)*ta+.2; yf=y-d/2; s=Peca()
            for k in range(6):   # costelas
                X=x-w/2-.1+k*(w+.2)/5
                for l in(-1,1): P=[(X,y+l*(d/2+.75),1.7),(X,y+l*(d/2+.62),2.7),(X,y+l*(d/2-.2),zt-.75),(X,y+l*.3,zt+.32)]; s.linha(P,.11,OSS if k%2 else OSE,6)
            s.linha([(x-w/2-.7,y,zt+.3),(x+w/2+.7,y,zt+.3)],.13,OSE,6)
            for l in(-1,1):   # neve grossa na cumeeira
                n=16; W=w+.8; q=[.34+.13*math.sin(k*1.7+x)+.1*math.sin(k*3.1+y) for k in range(n+1)]; V=[(x-W/2+k*W/n,y+l*(d/2+.42)*u,2.8-.42*ta+(d/2+.42)*ta*(1-u)+.2+e) for k in range(n+1) for u,e in((0,.12),(q[k]*.6,.15),(q[k],.02))]; Q=[(3*k+c,3*k+3+c,3*k+4+c,3*k+1+c) for k in range(n) for c in(0,1)]; s.add(V,Q if l>0 else [t[::-1] for t in Q],NV_)
            # crânio de urso em cima da porta e flâmulas
            s.pedra(x,yf-.5,2.75,(.42,.4,.36),OSS,.03,2).pedra(x,yf-.86,2.6,(.22,.3,.18),OSS,.02,2); [s.pedra(x+l*.17,yf-.86,2.86,(.08,.06,.09),MAE,0,1) for l in(-1,1)]; [s.cil(x+l*.12,yf-1.02,2.34,.05,.2,OSE,0,5) for l in(-1,1)]
            [s.cx(x+l*1.05,yf-.2,1.5,.5,.05,1.3,AZF).cx(x+l*1.05,yf-.23,1.5,.12,.04,1.0,NV_) for l in(-1,1)]; s.fecha('empena',y-d/2-.05)
        def fogo_conselho(x,y):   # fogueira do conselho: círculo de pedras em pé e um urso de pedra guardando
            s=Peca().cil(x,y,0,1.5,.3,PED2,1.35,18).cil(x,y,.3,1.15,.12,ESCU if 'ESCU' in globals() else MAE,1.0,16); [s.pedra(x+math.cos(a)*1.3,y+math.sin(a)*1.2,.38,(.24,.22,.2),PED,.05,1) for a in[k*math.tau/10 for k in range(10)]]; [s.linha([(x+math.cos(a)*.75,y+math.sin(a)*.65,.4),(x-math.cos(a)*.1,y-math.sin(a)*.1,1.2)],.1,MAE,6) for a in[k*1.05 for k in range(6)]]; F2=mat('fg2',(255,226,120)); F3=mat('fg3',(236,92,48))
            [s.cil(x+math.cos(k*.9)*.36,y+math.sin(k*.9)*.32,.5,.3,1.0+.25*(k%3),F3 if k%2 else FOGO,0,7) for k in range(7)]; s.cil(x,y-.1,.55,.42,1.7,FOGO,0,8).cil(x,y-.25,.55,.28,1.15,F2,0,7); s.fecha('fogueira',y-1.4,['c',x,y,1.45]); BR.append((x,y,1.6,'b')); BR.append((x+.4,y-.5,1.0,'b'))
        def laje_skarn(x,y):   # pedra gravada: um gigante e um homem pequeno segurando a mesma coroa
            GR=mat('grv',(58,66,92)); s=Peca().pedra(x,y,.12,(1.25,.95,.16),PDR,.05,3); [s.cx(x+a,y+b,.27,w,d,.05,GR) for a,b,w,d in((-.42,-.1,.3,.6),(-.42,.34,.24,.2),(-.62,-.5,.1,.3),(-.24,-.5,.1,.3),(.46,-.26,.18,.36),(.46,.02,.15,.14),(-.08,.12,.44,.08),(.22,.06,.24,.08))]; s.cx(x+.12,y+.34,.28,.4,.09,.05,OURO); [s.cx(x+.12+q*.15,y+.44,.28,.07,.13,.05,OURO) for q in(-1,0,1)]; s.fecha('laje')
        def urso_pedra(x,y):
            s=Peca().cx(x,y,.22,1.7,1.4,.44,PED2).pedra(x,y,1.25,(.62,.55,.85),PDR,.04,3).pedra(x,y-.1,2.35,(.44,.42,.4),PDR,.04,3).pedra(x,y-.52,2.26,(.2,.24,.17),PDR,.03,2); [s.pedra(x+l*.3,y+.02,2.72,(.13,.1,.14),PDR,.02,1).linha([(x+l*.45,y-.15,1.65),(x+l*.55,y-.55,1.15),(x+l*.28,y-.72,.75)],.17,PDR,7).pedra(x+l*.34,y-.55,.52,(.24,.3,.16),PDR,.03,2).pedra(x+l*.15,y-.5,2.42,(.05,.05,.05),CRIS[1],0,1) for l in(-1,1)]; s.pedra(x,y+.05,2.78,(.34,.3,.1),NV_,.04,2); s.fecha('urso',y-.75,['r',x-.85,y-.72,x+.85,y+.7])
    L=[(-10.4,3.8),(0.2,8.6),(10.2,4.0),(-10.6,-6.8),(10.4,-7.0),(-4.4,-11.4),(5.0,-11.8),(-17,-1.2),(16.6,-1.6),(-7.2,14.4),(8.0,14.8)] if VILA not in('gelo','skarn') else [(-10.6,5.0),(-.2,9.4),(7.4,-14.4),(16.2,-7.6),(-9.6,14.6)] if VILA=='skarn' else [(-10.4,4.6),(0.2,9.0),(-16.4,-3.4),(16.4,-3.0),(-8.0,15.0),(8.4,15.2),(-16.8,11.4),(16.8,11.6)]; n=0
    if VILA in('gelo','skarn'): OCU+=[(10.6,5.2,3.6),(8.2,-6.2,3.0)]   # lugar do templo e do estábulo (folhas próprias)
    for x,y in L:
        ok=[(x+dx,y+dy) for dy in(0,1.4,-1.4,2.8,-2.8,4.2,-4.2,5.4,-5.4) for dx in(0,1.2,-1.2) if min(via(x+dx+q,y+dy+z) for q in(-2,0,2) for z in(1.4,0,-2.4))>1.3 and agua(x+dx,y+dy)<-2.8 and not praca(x+dx,y+dy-1.5) and abs(x+dx)<18.2 and all(abs(x+dx-u)>5.4 or abs(y+dy-v)>6.4 for u,v,w in OCU if w==2.5)]
        if not ok: continue
        x,y=ok[0]
        nm=['taverna','casa','casa','loja','casa','casa','casa','casa','casa','casa','casa'][n]; n+=1; OCU.append((x,y,2.5)); OCU.append((x,y-2.6,1.0))
        if VILA=='lua': casa_elfa(x,y,rs(1,1.15),PRATA,AZM,nm)
        if VILA=='sol': casa_elfa(x,y,rs(1,1.15),MARF,DOU,nm)
        if VILA=='orc' and os.environ.get('EXTRAI'): import modelos5; modelos5.casa_orc(x,y,nm); PORTAS.append((x,y-2.3,nm))
        elif VILA=='orc': sv_=M4.M2.servico(nm,0); tenda(x,y,1.2,LON[1],dict(artefato=M4.M2.TELS['roxo'][1],ferreiro=M4.M2.TELS['ardosia'][1],taverna=M4.M2.TELS['laranja'][1]).get(sv_,(MAD,OSSO,SECA)[len(PORTAS)%3])); PORTAS.append((x,y-2.3,nm))
        if VILA=='skarn': casa_skarn(x,y,nm); OCU.append((x,y-2.6,3.4))
        if VILA=='gelo': casa_norte(x,y,nm); OCU.append((x,y-2.4,3.2))
        if VILA in('mar','deserto'): casa_barro(x,y,4.2,3.0,rs(2.2,3.2),BARRO if VILA=='deserto' else PAR,nm)
    (lua(HUB[0],HUB[1]) if VILA=='lua' else fogueira(*HUB) if VILA=='orc' else fogo_conselho(*HUB) if VILA=='skarn' else pira(*HUB) if VILA=='gelo' else poco(HUB[0],HUB[1])); [((braseiro if VILA=='orc' else poste2)(HUB[0]+math.cos(a)*5.0,HUB[1]+math.sin(a)*4.8)) for a in[k*math.tau/6+.4 for k in range(6)]]
    for a,b in((-3.4,3.2),(3.4,3.3))[:1 if VILA in('gelo','skarn') else 2]: a*=1.55 if VILA in('mar','deserto','orc','gelo','skarn') else 1; banca(HUB[0]+a,HUB[1]+b+2.2-(1.6 if VILA in('mar','deserto','orc','gelo','skarn') else 0),random.choice(LON[1:])); OCU.append((HUB[0]+a,HUB[1]+b+2.2,1.2))
    if VILA=='skarn': urso_pedra(0,3.4); OCU.append((0,3.4,1.4)); costelas(-14.8,11.0,1.0); OCU.append((-14.8,11.0,2.4)); [estacas(x,y,7) for x,y in((13.5,-15.8),(-6.5,-16.5))]; laje_skarn(-2.0,-7.3); OCU.append((-2.0,-7.3,1.5)); s=Peca(); barril(s,14.2,12.6,1.5); barril(s,15.0,12.9,1.5); caixote(s,15.9,12.7,.95); s.fecha('barris',12.1,['r',13.7,12.15,16.5,13.2]); OCU.append((15.1,12.7,2.0))
    if VILA=='orc': totem(-6.6,-2.2); totem(6.6,-2.4); OCU.extend([(-6.6,-2.2,.6),(6.6,-2.4,.6)]); caveira(13.8,9.4,.9); OCU.append((13.8,9.4,2.6)); [estacas(x,y,8) for x,y in((-19,3.4),(-13,15.6),(6,15.8))]
    if VILA=='gelo':
        PIER=[(1.2,-9.2,1.2,-18.6)]; barco(8.4,-18.2,1.02,((-.5,4.4),(.02,5.2),(.52,4.0)),1,BAN); OCU.append((1.2,-9.6,2.6))
        for x,y in((-2.6,-8.6),(5.2,-8.4)): s=Peca(); caixote(s,x,y); caixote(s,x+.6,y+.1,.45); barril(s,x-.6,y-.1); s.fecha('tralha',y-.3,['r',x-.9,y-.35,x+.9,y+.35]); OCU.append((x,y,1.2))
    if VILA=='mar': naufragio(-15.6,-12); OCU.append((-15.6,-12,3))
_marco=marco
def marco2(k):   # desenho novo dos marcos mais simples, no mesmo lugar
    if not marco_.cap: return
    x,y=OCU[-1][:2]
    if k=='torre': M4.torre_vigia(x,y)
    if k=='feno': [M4.feno(a,b) for a,b in((x-1,y),(x+.2,y-.7),(x+1.2,y+.4))]
    if k=='palafita': M4.palafita(x,y)
    if k=='estatuas': [M4.estatua_solta(x+l,y,('pal','aur0')[i]) for i,l in enumerate((-1.4,1.4))]
    if k=='pedras': [M4.menir(x+math.cos(a)*2,y+math.sin(a)*1.8,a,M4.rs(1.5,2.2),CRIS[1]) for a in[q*1.047 for q in range(6)]]
marco_=M4.troca(_marco,marco2); marco=lambda k:(marco_ if k in('torre','feno','palafita','estatuas','pedras') else _marco)(k)
AJ=acha(1.2,-8,8,-9,9) or acha(1.2); AJ and S4<2 and anjo(*AJ); AJ and S4>1 and (COL.append(['r',AJ[0]-.75,AJ[1]-.65,AJ[0]+.75,AJ[1]+.65]),BR.append((AJ[0],AJ[1]-.36,1.8,'b2')))   # no mapa grande a estátua entra pelo jogo
if ID=='geada':
    import nat as _n; _n.PALHA=globals()['PALHA']=matr('palhag',[(196,176,132),(222,208,176),(240,238,230)],1.6); _n.AZ=globals()['AZ']=[mat('azg%d'%i,c) for i,c in enumerate(((238,246,255),(224,236,250),(120,148,196),(248,252,255),(206,220,240)))]
NM_=len(OCU); ESTB=None
if S4>1 and not VILA:   # o mapa grande ganha mais lugares: repete os que podem repetir e soma outros do mesmo clima
    if ID in('savana','bosque','charco','cume','selva','ossos'): ESTB=acha(3.6,ok=lambda x,y:3.4<via(x,y)<6.5)
    UM=('dg','raide','cidadela','tronao','molde','espadao','muralhaj','palacio','observ','relogio','estatuas'); FR=[k for k in r_['marco'] if k not in UM]
    AM_=dict(neve=['costelas','pedras','ruina','acamp','fogo'],tundra=['costelas','pedras','totem','acamp'],ouro=['altar','arco','ruina','acamp','lua'],outono=['totem','ruina','arco','altar'],lua=['lua','arco','ruina','altar','pedras'],magia=['lua','altar','pedras','arco'],seco=['caveira','torre','acamp','costelas','ruina'],rubro=['caveira','totem','acamp','torre'],savana=['fogo','acamp','caveira','totem','pedras'],areia=['ruina','caveira','acamp','costelas','piramide'],brejo=['palafita','ruina','tumbas','totem'],morto=['tumbas','ruina','arco','fogo'],osso=['costelas','caveira','tumbas','ruina']).get(r_['ch'],['ruina','arco','acamp','altar','torre','pesca' if AGT else 'fogo'])
    ru=list(dict.fromkeys(FR)); L_=AM_+[k for k in ru if k not in AM_]+random.sample(AM_,min(len(AM_),4))+ru[:3]; UNI=[k for k in r_['marco'] if k in UM]
    r_['marco']=UNI+ru+[k for k in L_ if (ru+L_).count(k)<9]; PRX=list(CL)
for i_,k in enumerate(r_['marco']):
    if S4>1 and not VILA and k not in UM and PRX:   # cada clareira no fim das trilhas ganha um lugar
        c_=PRX.pop(0); _ac=acha; acha=lambda rr,*a,**q:(_ac(rr,max(-LX+3,c_[0]-8),min(LX-3,c_[0]+8),max(-LY+4,c_[1]-8),min(LY-4,c_[1]+8)) or _ac(rr,*a,**q)); marco(k); acha=_ac
    else: marco(k)
if ID=='joelhos':   # a estrada inteira ladeada de gente ajoelhada
    q=0
    for P in TR:
        d=0
        for (a,b),(c,e) in zip(P,P[1:]):
            L=math.hypot(c-a,e-b); d+=L
            if d<2.3: continue
            d=0; nx,ny=-(e-b)/max(L,.01),(c-a)/max(L,.01)
            for l in(-1,1):
                u,v=a+nx*l*2.35+rs(-.1,.1),b+ny*l*2.35+rs(-.1,.1)
                if abs(u)<LX-1 and abs(v)<LY-1.5 and via(u,v)>1.75 and agua(u,v)<-1 and all(math.hypot(u-x,v-y)>w+.45 for x,y,w in OCU) and rs(0,1)<.86: OCU.append((u,v,.42)); romeiro(u,v,q,q%3==0); q+=1
MARC=OCU[NM_:]
TRG+=[]
# pontes onde a estrada cruza a água
if AGT:
    for P in TR:
        on=[p for p in P if abs(p[0])<LX+1 and abs(p[1])<LY+1]; seg=[]
        for a,b in zip(on,on[1:]):
            for t in np.linspace(0,1,8): x,y=a[0]+(b[0]-a[0])*t,a[1]+(b[1]-a[1])*t; seg.append((x,y,math.atan2(b[1]-a[1],b[0]-a[0]),agua(x,y)>-.6))
        i=0
        while i<len(seg):
            if seg[i][3]:
                j=i
                while j+1<len(seg) and seg[j+1][3]: j+=1
                A_,B_=seg[max(0,i-2)],seg[min(len(seg)-1,j+2)]; PONTES.append((A_[0],A_[1],B_[0],B_[1])); i=j
            i+=1
    if VILA=='gelo': PONTES+=PIER
    for a,b,c,d in PONTES:
        L=math.hypot(c-a,d-b); an=math.atan2(d-b,c-a); s=Peca(); [s.cx(a+(c-a)*t,b+(d-b)*t,.05+rs(0,.02),.33,2.6,.12,PED2 if LAVA else MAD,rz=an) for t in[(k+.5)/max(1,int(L/.35)) for k in range(int(L/.35))]]
        with M4.quieto(int(abs(a*9+b))): M4.pontao(a,b,c,d,LAVA)
        for l in(-1,1):
            ox,oy=-math.sin(an)*1.3*l,math.cos(an)*1.3*l; s=Peca(); n=max(2,int(L/1.1)); [s.cx(a+ox+(c-a)*k/n,b+oy+(d-b)*k/n,.35,.15,.15,.9,PED if LAVA else MAE) for k in range(n+1)]; s.cx((a+c)/2+ox,(b+d)/2+oy,.72,L,.1,.12,PED if LAVA else MAD,rz=an).cx((a+c)/2+ox,(b+d)/2+oy,.4,L,.08,.09,PED if LAVA else MAD,rz=an)
            with M4.quieto(int(abs(a*9+b)+l)): M4.guarda(a,b,c,d,l,LAVA)
            [COL.append(['c',a+ox+(c-a)*k/(n*3),b+oy+(d-b)*k/(n*3),.1]) for k in range(n*3+1)]
sobre=lambda x,y:any(dist([(a,b),(c,d)],x,y)<1.12 for a,b,c,d in PONTES)
chao(f)
# bordas: paredão nos lados fechados, árvores no resto
_ar=r_['arv'](); arvf=lambda x,y,e:_ar(x,y,e) if via(x,y+1.8)>1.5 and via(x,y+3.0)>1.5 and not any(abs(x-a)<w+.6 and 0<b-y<w+3 for a,b,w in MARC) else None; PAM=dict(rubro=R1,pedra=PR,basalto=RB,arcano=RX,areia=RD); TOP=dict(rubro=[(206,118,70),(226,142,86),(240,168,108)],pedra=[(186,200,222),(214,226,242),(240,246,255)] if r_['ch'] in('neve','tundra','vidrof','geadac','gelol','penha','auroram','velm','branco','romeiro') else [(110,112,128),(132,134,150),(156,158,172)],basalto=[(96,74,82),(118,92,96),(142,112,110)],arcano=[(104,78,146),(128,98,170),(156,126,196)],areia=[(212,176,124),(230,198,148),(244,220,176)])
if r_['par']:
    ms=PAM[r_['par']](); tp=matr('topo',TOP[r_['par']],.8)
    for i in range(46*(S4 if S4<2 else 2)+(10 if S4>1 else 0)):
        l=i%4; q=rs(-1,1); x,y=((q*LX,LY-rs(0,2)),(LX-rs(0,1.6),q*LY),(q*LX,-LY+rs(0,1.2)),(-LX+rs(0,1.6),q*LY))[l]; a=rs(1.6,3.0)
        if via(x,y)>a+2.0 and agua(x,y)<-a-.3 and all(math.hypot(x-u,y-v)>a*.75+w for u,v,w in OCU): OCU.append((x,y,a*.8)); mesa(x,y,a,a*.8,rs(1.4,3.2)*(0.7 if l==2 else 1),ms,tp)
if S4>1 and r_.get('mesas'): r_['mesas']*=4
if S4>1: r_['nb']=int(r_['nb']*2.1); r_['roc']=int(r_['roc']*3.6); r_['extra']=[(k,int(n*3.4)) for k,n in r_['extra']]; r_['tuf']=int(r_['tuf']*3.8)
for _ in range(r_.get('mesas',0)*6):   # paredões soltos no meio do mapa
    if r_['mesas']<=0: break
    x,y,a=rs(-LX+4,LX-4),rs(-LY+5,LY-4),rs(1.5,2.4)
    if cabe(x,y,a,1.6) and via(x,y+3)>a+1: r_['mesas']-=1; OCU.append((x,y,a)); mesa(x,y,a,a*.8,rs(1.3,2.3),PAM['pedra'](),matr('topo2',TOP['pedra'],.8))
for i in range(r_['nb']*5):
    if r_['nb']<=0: break
    l=i%4; q=rs(-1,1); x,y=((q*LX,LY+1-rs(0,4.4)),(LX-rs(-.6,3),q*LY),(q*LX,-LY+rs(-1.4,2.4)),(-LX+rs(-.6,3),q*LY))[l]
    if cabe(x,y,.7,.55): OCU.append((x,y,.7)); arvf(x,y,rs(.85,1.2)); r_['nb']-=1
def espalha(n,rr,fn,mar=.8):
    for _ in range(n): p=acha(rr,-19.5*S4,19.5*S4,-20*S4,19*S4,mar); p and fn(*p)
if S4>1 and r_['nm']>5 and not VILA:   # bosques fechados, com clareira em volta
    for _ in range(max(3,r_['nm']//3)):
        c_=acha(3.4,mar=.6)
        if not c_: break
        OCU.pop()
        for _q in range(26):
            a_,d_=rs(0,6.28),3.6*math.sqrt(rs(0,1)); x,y=c_[0]+math.cos(a_)*d_*1.2,c_[1]+math.sin(a_)*d_
            if cabe(x,y,.7,.35): OCU.append((x,y,.7)); arvf(x,y,rs(.85,1.2))
espalha(int(r_['nm']*(1 if S4<2 else 2.6)),.8,lambda x,y:arvf(x,y,rs(.8,1.15)),1.6); RM_=PAM[r_['roM']]()[1] if r_['roM'] else (NEVE if r_['ch']=='neve' and 0 else None); espalha(r_['roc'],.6,lambda x,y:rocha(x,y,rs(.32,.62),RM_))
MIUD=Peca()
for k,n in r_['extra']:
    if k=='cogu': 
        for _ in range(n):
            p=acha(.3,-19*S4,19*S4,-19*S4,18*S4,.2)
            if p: [MIUD.linha([(u,v,0),(u,v,h)],.035,CAULE,5).pedra(u,v,h,(.13,.13,.08),(CRIS[1] if r_['ch'] in('lua','magia') else VERM[1]),.05,1) for u,v,h in[(p[0]+rs(-.25,.25),p[1]+rs(-.2,.2),rs(.14,.3)) for _ in range(3)]]
    if k=='estrela':
        for _ in range(n):
            x,y=rs(-19,19)*S4,rs(-20,18)*S4
            if agua(x,y)<-.7 and via(x,y)>1.6: [MIUD.linha([(x,y,.05),(x+math.cos(a)*.17,y+math.sin(a)*.14,.04)],.045,VERM[1],5) for a in[q*1.257 for q in range(5)]]
    fn=dict(junco=lambda x,y:junco(x,y),moita=lambda x,y:moita(x,y,rs(.6,.85),None if r_['ch'] in('grama','mata','selva') else random.choice(LV['ouro']()) if r_['ch'] in('ouro',) else None,random.choice(FLO)),cacto=lambda x,y:cacto(x,y,rs(.8,1.1)),espinho=lambda x,y:espinho(x,y,rs(.7,1.1)),ossada=lambda x,y:costelas(x,y-.5,rs(.4,.6)),gcogu=lambda x,y:gcogu(x,y,rs(.8,1.3),random.choice(CHAP)),cristal=lambda x,y:cristal(x,y,rs(.8,1.3),random.choice(CRIS)),coral=lambda x,y:coral(x,y,rs(.8,1.3),random.choice(COR)),morta=lambda x,y:morta(x,y,rs(.8,1.1))).get(k)
    if fn and k=='junco' and AGT:   # na margem
        c=0
        for _ in range(4000*S4*S4):
            x,y=rs(-20,20)*S4,rs(-20,19)*S4; w=agua(x,y)
            if -.6<w<.3 and via(x,y)>2: junco(x,y); c+=1
            if c>=n: break
    elif fn: espalha(n,.5,fn)
for _ in range(110*S4*S4):
    x,y=rs(-20,20)*S4,rs(-22,22)*S4
    if agua(x,y)<-.5 and via(x,y)>1.2: MIUD.pedra(x,y,.04,(rs(.05,.15),rs(.05,.12),.08),RM_ or PED,.3,1)
MIUD.fecha('miudezas')
if r_['tuf']: tufos(r_['tuf'],lambda x,y:via(x,y)>1.6 and agua(x,y)<-.8 and not praca(x,y) and not(AGT and AGT[0]=='mar' and agua(x,y)>-3.4),r_['tcor'])
if r_['flor']:
    s=Peca()
    for i in range(170*S4*S4):
        x,y=rs(-20,20)*S4,rs(-21,20)*S4
        if via(x,y)>1.7 and agua(x,y)<-.8 and not praca(x,y): [s.cx(x+rs(-.3,.3),y+rs(-.2,.2),.13,.09,.09,.09,FLO[i%4]) for _ in range(3)]
    if S4>1 and r_['flor']>=1:   # canteiros selvagens
        for q in range(16):
            u,v=rs(-LX+3,LX-3),rs(-LY+3,LY-3); c_=FLO[q%4]; c2=FLO[(q+1)%4]
            for _ in range(46):
                a_,d_=rs(0,6.28),2.6*math.sqrt(rs(0,1)); x,y=u+math.cos(a_)*d_*1.3,v+math.sin(a_)*d_
                if via(x,y)>1.5 and agua(x,y)<-.8: s.cx(x,y,.13,.1,.1,.1,c_ if rs(0,1)<.8 else c2)
    s.fecha('flores')
anda=lambda x,y:abs(x)<LX-.05 and -LY+.3<y<LY-.3 and (agua(x,y)<-.3 or ID=='vidrofrio' or sobre(x,y) and not(VILA=='gelo' and y<-18.6))
ini=(AJ[0],AJ[1]-1.3) if AJ else HUB
if not anda(*ini): ini=HUB if not VILA else (HUB[0],HUB[1]-3)
sd=[]; en={}
for l,v in LADO.items():
    x,y=PT[l]; o=dict(N=(0,-1.6),S=(0,1.6),W=(1.5,0),E=(-1.5,0))[l]; en[v]=[PX_(x+o[0]),PY_(y+o[1]),dict(N=0,S=4,W=2,E=6)[l]]; w=2.1; sd.append(saida(*dict(N=(x-w,LY-.75,x+w,LY+1),S=(x-w,-LY-1,x+w,-LY+.75),W=(-LX-1,y-w,-LX+.55,y+w),E=(LX-.55,y-w,LX+1,y+w))[l],v))
AG=[]
for _ in range(9000*S4):
    if not AGT or len(AG)>=260*S4: break
    x,y=rs(-LX,LX),rs(-LY,LY)
    if agua(x,y)>.45 and not sobre(x,y): AG.append((x,y,-.42))
viv=[(255,150,50),(236,92,98),(250,214,96),(108,200,226)]
if ID=='aurora': viv+=AGU['aurora']+[(196,255,232),(112,150,246),(176,132,250),(38,30,50)]
if ID in('joelhos','tronob'): viv+=[(112,78,58),(82,56,46),(146,106,78),(150,152,168),(118,120,138),(96,98,116),(38,30,50),(206,224,255),(150,196,250),(150,220,255),(150,44,56),(74,66,106)]
if ID=='velmor': viv+=[(92,140,240),(150,190,255),(48,112,88),(78,148,108),(120,44,64),(52,72,142),(38,30,50)]
if LAVA: viv=AGU['lava']+[(255,96,60)]
if any(k=='cristal' for k,_ in r_['extra']) or r_['ch'] in('magia','lua'): viv+= [(186,130,255),(110,220,235)]
fecha(ID,anda,viv,ini,n=96 if ID in('joelhos','tronob') else 56,agua=AG,entradas=en,saidas=sd,nome=MP['nome'],sub=('Níveis %d–%d'%tuple(MP['nivel'])) if MP['nivel'] else 'Cidade segura',estab=[PX_(ESTB[0]),PY_(ESTB[1])] if ESTB else None,nv=MP['nivel'],seguro=int(bool(VILA)),anjo=[PX_(AJ[0]),PY_(AJ[1])] if AJ else None,tipoagua=AGT and ('arcano' if AGT[0]=='aurora' else AGT[0]))
