"""Interior das masmorras: python3 masmorra.py dg_<id> [t]. Cada masmorra tem a sua planta (PL); a última sala é sempre a do chefe. Paredes altas atrás e baixas na frente."""
import os,sys,json as _j
ID=sys.argv[1]; os.environ['TAM']=dict(minas='2700x1400',tecela='1944x1944',templo='1944x2160',abadia='1728x2592',forja='2700x1512',inverno='2160x2160',tumba='2160x2160',coral='2700x1512',colmeia='2160x1944',santuario='2160x2160',necropole='2592x1728',cidadela='2160x2376',covil='3456x2916',bastilha='2700x2376',observatorio='2700x2430',palacio='2700x2430',arena='2808x2430',frota='2700x2430',urso='2700x2430',oficina='2700x2430',ninho='2700x2430',cripta='2700x2430',portao='2700x2430',semaurora='3456x2916',topo='2376x2916')[ID[3:]]; os.environ['LEVE']='1'
E=1 if ID in('dg_covil','dg_semaurora','dg_topo') else float(os.environ.get('ESC','1')); os.environ['TAM']='x'.join(str(int(int(v)*E)//2*2) for v in os.environ['TAM'].split('x')); E>1 and os.environ.setdefault('SS_','1')   # ESC=2: masmorra com o dobro de cada lado
from kit import *
import modelos4 as M4,cen,random as R_
from modelos4 import tom,quieto
random.seed(sum(map(ord,ID))*13); K=ID[3:]; MU=_j.load(open('/home/claude/dallarian/aventura40/mundo.json'))
# piso 4 tons, junta, parede, topo, poça, enfeites
TM=dict(
 minas=dict(p=[(112,84,66),(130,98,74),(148,114,86),(166,130,98)],j=(84,62,54),w=(96,76,72),t=(62,50,56),liso=1,e=['escora','caixa','rocha','tocha','trilho']),tecela=dict(p=[(74,62,80),(88,74,92),(104,88,106),(120,104,120)],j=(52,42,62),w=(70,58,80),t=(44,36,56),liso=1,e=['teia','ovo','ossos','tocha','rocha']),
 templo=dict(p=[(72,98,88),(86,114,98),(102,132,112),(120,150,128)],j=(48,70,68),w=(76,104,98),t=(44,64,68),ag=[(40,96,92),(56,122,112),(96,164,146)],e=['coluna','junco','tocha','vaso']),abadia=dict(p=[(96,92,112),(112,108,128),(130,126,146),(148,146,164)],j=(68,64,84),w=(98,92,116),t=(58,52,76),e=['banco','vela','tumulo','coluna','tocha']),
 forja=dict(p=[(82,62,70),(98,74,80),(114,88,92),(130,104,104)],j=(56,42,52),w=(90,64,70),t=(52,38,48),ag=[(255,206,84),(255,146,44),(236,84,34)],e=['bigorna','tocha','corrente','rocha']),inverno=dict(p=[(158,186,214),(180,206,230),(204,226,242),(226,242,252)],j=(122,152,190),w=(140,176,214),t=(96,130,178),e=['cristal','cristal','coluna','tocha']),
 tumba=dict(p=[(190,152,98),(208,172,116),(224,190,134),(238,208,154)],j=(150,114,74),w=(198,160,106),t=(136,102,72),e=['estatua','vaso','coluna','tocha']),coral=dict(p=[(82,126,146),(98,146,162),(118,166,178),(140,188,194)],j=(58,96,122),w=(80,120,150),t=(50,80,114),ag=[(40,110,150),(60,146,180),(110,200,210)],e=['coral','coral','coluna','tocha']),
 colmeia=dict(p=[(92,70,110),(108,84,128),(126,100,146),(146,120,166)],j=(66,48,84),w=(94,66,110),t=(58,40,76),liso=1,e=['cogu','cogu','ovo','tocha']),santuario=dict(p=[(112,104,158),(130,122,178),(150,144,198),(174,170,216)],j=(80,72,124),w=(116,104,168),t=(74,62,122),e=['cristal','cristal','coluna','tocha']),
 necropole=dict(p=[(142,130,116),(160,148,132),(178,168,150),(196,188,170)],j=(108,96,90),w=(136,122,114),t=(84,72,78),e=['ossos','tumulo','vela','tocha']),cidadela=dict(p=[(92,104,148),(108,122,168),(128,144,190),(152,170,212)],j=(64,74,116),w=(98,112,164),t=(58,66,112),e=['estatua','coluna','cristal','tocha']),
 bastilha=dict(p=[(118,114,122),(136,132,140),(154,150,156),(174,170,172)],j=(84,80,92),w=(136,126,130),t=(84,74,88),e=['flamula','flamula','armas','coluna','caixa','mesa','tocha'],fl=[(46,78,164),(232,188,84)]),
 observatorio=dict(p=[(84,86,146),(100,104,166),(120,126,186),(146,156,208)],j=(58,58,110),w=(92,88,156),t=(56,50,108),ag=[(60,100,196),(96,156,236),(190,226,255)],e=['lua','lua','coluna','flamula','cristal','estante','tocha'],fl=[(96,76,190),(206,220,250)]),
 palacio=dict(p=[(206,176,140),(222,196,156),(236,214,176),(246,230,200)],j=(172,128,88),w=(214,170,118),t=(168,92,66),ag=[(60,150,176),(96,190,206),(190,240,236)],e=['sol','sol','coluna','flamula','vaso','estante','tocha'],fl=[(188,40,48),(248,196,84)]),
 arena=dict(p=[(136,92,66),(154,106,74),(172,122,84),(190,138,96)],j=(98,62,50),w=(116,70,54),t=(70,42,42),ag=[(255,206,84),(255,146,44),(236,84,34)],liso=1,e=['estaca','estaca','flamula','ossos','armas','rocha','tocha'],fl=[(150,38,36),(236,216,170)]),
 frota=dict(p=[(150,182,212),(176,204,230),(202,224,242),(228,242,252)],j=(116,148,190),w=(132,172,214),t=(92,130,182),ag=[(24,58,98),(38,80,122),(140,196,228)],liso=1,e=['barril_','canhao','caixa','ossos','cristal','bau','canhao','tocha']),
 oficina=dict(p=[(104,112,112),(122,130,128),(144,152,146),(168,176,166)],j=(66,70,78),w=(118,82,86),t=(62,46,58),ag=[(58,120,44),(104,190,62),(190,246,130)],e=['tanque','mesa_op','estante','barril_','caixa','ganchos','tocha']),
 urso=dict(p=[(98,104,124),(116,122,142),(136,142,162),(160,166,184)],j=(68,72,94),w=(112,96,92),t=(66,56,64),e=['barril_','flamula','armas','ossos','mesa','caixa','pele_','tocha'],fl=[(52,96,156),(238,240,246)]),
 ninho=dict(p=[(112,122,152),(136,148,180),(164,178,208),(196,210,234)],j=(76,84,116),w=(108,112,144),t=(64,68,100),ag=[(26,60,104),(40,86,136),(140,200,236)],liso=1,e=['ossos','ovo_s','cristal','rocha','ovo_s','ossos','tocha']),
 cripta=dict(p=[(120,124,156),(140,146,178),(162,168,200),(186,192,220)],j=(82,84,120),w=(96,92,140),t=(52,50,88),ag=[(60,120,190),(110,170,226),(206,234,252)],e=['vela','vaso','flamula','estatua_r','espelho','tocha'],fl=[(58,70,150),(214,182,110)]),
 portao=dict(p=[(104,112,142),(124,134,164),(148,158,186),(174,184,210)],j=(66,72,102),w=(86,92,126),t=(46,48,76),ag=[(40,84,136),(90,150,206),(206,236,252)],e=['flamula','armas','vela','estatua_r','elmos','caixa','juras','tocha'],fl=[(150,44,56),(222,180,96)]),
 semaurora=dict(p=[(86,92,126),(104,112,146),(126,134,168),(150,158,190)],j=(52,54,86),w=(70,72,112),t=(32,32,60),ag=[(40,84,136),(90,150,206),(206,236,252)],e=['vela','tocha'],fl=[(56,58,146),(202,206,226)]),
 topo=dict(p=[(96,102,140),(116,124,162),(140,150,186),(172,182,214)],j=(58,60,96),w=(78,82,124),t=(30,30,62),e=['espadao','tocha'],fl=[(56,58,146),(202,206,226)]),
 covil=dict(p=[(96,52,60),(114,62,68),(134,76,76),(154,92,86)],j=(66,34,46),w=(104,52,60),t=(56,28,42),ag=[(255,206,84),(255,146,44),(236,84,34)],fl=[(96,40,130),(240,190,90)],liso=1,e=['ovo','ossos','rocha','tocha']))[K]
# ---- plantas: formas ('r' reta, 'e' redonda, 'c' caverna, 'o' octógono, 'h' hexágono, 'l' corredor por pontos, 'x' buraco reto, 'y' buraco redondo)
def oval(a,b,w,h,n=28,i0=0,i1=1): return [(a+w*math.sin(i0*6.2832+(i1-i0)*6.2832*k/n),b-h*math.cos(i0*6.2832+(i1-i0)*6.2832*k/n)) for k in range(n+1)]
C_='c'; ROCHA=K in('minas','tecela','coral','colmeia','covil','arena','frota','ninho'); CEU=K=='cidadela'; ENT='s'; TRI=None; POC=[]; FAI=[]; CAR=[]
if K=='minas':   # rede de túneis com trilho; entra pelo oeste, chefe no fundo leste
    ENT='w'; TRI=[(-27,-7),(-18,-7),(-9,1),(0,-2),(8,3),(17,2)]; SALAS=[(-19,-7,3.8,4),(-12,12,6,4.6),(0,-2,5.4,5),(3,-14,6.4,4),(7,14,5.6,4),(17,1,7,9)]; F=[('l',TRI,2.0),('l',[(-9,1),(-13,7),(-12,12)],1.6),('l',[(0,-2),(1,-8),(3,-14)],1.6),('l',[(5,1),(8,8),(7,14)],1.6),('l',[(3,-14),(13,-14),(17,-8)],1.5)]+[('c',*q) for q in SALAS]
if K=='tecela':   # teia: anel em volta do ninho, que só abre pelo norte
    SALAS=[(0,-22,4.2,3.6),(-13,-9,4.4,5),(13,-9,4.4,5),(-13,12,4.4,5),(13,12,4.4,5),(0,1,7,8)]; F=[('l',oval(0,1,12.6,17.5),1.9),('l',[(0,-30),(0,-16)],1.8),('l',[(0,19),(0,6)],1.8)]+[('c',*q) for q in SALAS]
if K=='templo':   # praça alagada, travessia e altar
    SALAS=[(0,-26.5,4.6,3),(0,-13,12,8),(-14,5,3.4,4),(14,5,3.4,4),(0,5,9,3.4),(0,20,12.5,8.6)]; F=[('r',*q) for q in SALAS]+[('l',[(0,-32),(0,-18)],2),('l',[(0,-7),(0,3)],2),('l',[(-15,5),(15,5)],1.7),('l',[(0,5),(0,14)],2.2)]; POC=[(-6.2,-13,3.6,4.6),(6.2,-13,3.6,4.6),(-8.6,20,2.6,4.6),(8.6,20,2.6,4.6)]
if K=='abadia':   # igreja: nave comprida, braços e abside redonda
    SALAS=[(0,-32,5.6,3.4),(0,-17,6.6,9),(-11,-16,3.2,4.2),(11,6,4,4.6),(-11,6,4,4.6),(0,3,6.6,9),(0,24.5,9.4,9.6)]; F=[('r',0,-8,6.6,21),('r',*SALAS[0]),('l',[(0,-39),(0,-26)],2),('r',0,6,14,2.6),('o',*SALAS[2]),('l',[(-12,-16),(-5,-16)],1.5),('o',11,-16,3.2,4.2),('l',[(12,-16),(5,-16)],1.5),('r',*SALAS[3]),('r',*SALAS[4]),('l',[(0,10),(0,20)],3),('e',*SALAS[6])]; CAR=[(0,-34,30)]
if K=='forja':   # três plataformas cortadas por rios de lava, com pontes em zigue-zague
    SALAS=[(-18,-14.5,4.5,4.4),(4,-14.5,9,4.4),(16,-.5,6,3.6),(-6,-.5,9,3.6),(-17,12.5,5,4.6),(8,12.5,12,5.4)]; F=[('r',0,-.5,23.4,18.6),('l',[(-18,-24),(-18,-15)],2),('x',-23.4,-.5,1.6,3.2),('x',23.4,14,1.6,3.6)]; FAI=[(-7.6,1.7,16.5),(6.6,1.7,-17)]
if K=='inverno':   # palácio: salão, duas galerias e a sala do trono larga
    SALAS=[(0,-26,4.4,3),(0,-15,16.5,5.2),(-14,1,3.4,10),(14,1,3.4,10),(0,1,4.4,4.6),(0,18.5,17,8.6)]; F=[('r',*q) for q in SALAS]+[('l',[(0,-32),(0,-18)],2.2),('l',[(0,-12),(0,0)],1.8),('l',[(-14,-14),(-14,10)],1.8),('l',[(14,-14),(14,10)],1.8),('o',-16,-15,4,5),('o',16,-15,4,5)]; CAR=[(0,12.6,24)]
if K=='tumba':   # pirâmide: andares cada vez mais estreitos, subindo de um lado e do outro
    SALAS=[(0,-26,17.6,3),(0,-15.6,14.8,3.1),(0,-5.2,12,3.1),(0,5.2,9.2,3.1),(0,19.5,10,8.2)]; F=[('r',*q) for q in SALAS]+[('l',[(0,-32),(0,-25)],2),('l',[(13.4,-26),(13.4,-15.6)],1.5),('l',[(-10.6,-15.6),(-10.6,-5.2)],1.5),('l',[(7.8,-5.2),(7.8,5.2)],1.5),('l',[(-7,5.2),(-7,15)],1.5)]; CAR=[(0,14.4,25)]
if K=='coral':   # grutas redondas em curva, com poças
    CA=[(-19,-22),(-19,-14),(-9,-10),(-16,6),(-5,13),(4,0),(6,-14),(16,-10),(17,2)]; SALAS=[(-19,-14,4,4.6),(-9,-10,5,5.4),(-16,6,6,6),(-4.5,13.5,6,5),(4,0,5.2,5),(6,-14.5,5,4.6),(17,3.5,7,11)]; F=[('l',CA,1.7)]+[('c',*q) for q in SALAS]; POC=[(-17,8,2.4,1.8),(-3,15,2.2,1.6),(-10.5,-11.5,1.9,1.5),(5.6,1.6,1.8,1.5),(20,9,2.6,2.4),(14,-2,1.7,1.7)]
if K=='colmeia':   # favos
    q=(5.9,7.2); SALAS=[(0,-17,*q),(-11.6,-8.6,*q),(0,0,*q),(11.6,-8.6,*q),(-11.6,8.6,*q),(11.6,8.6,*q),(0,18.2,6.9,8)]; F=[('h',*q) for q in SALAS]+[('l',[(0,-29),(0,-18)],1.8)]+[('l',[SALAS[a][:2],SALAS[b][:2]],1.5) for a,b in((0,1),(1,2),(2,3),(3,5),(2,4),(4,6),(5,6))]
if K=='santuario':   # estrela: octógono no meio, quatro capelas nas pontas
    SALAS=[(0,-25.5,4,3.4),(0,-4,7.4,8.8),(-14,-16,4.6,5.6),(14,-16,4.6,5.6),(-14,8,4.6,5.6),(14,8,4.6,5.6),(0,20.5,9.4,9)]; F=[('o',*q) for q in SALAS]+[('l',[(0,-32),(0,-8)],1.9)]+[('l',[(0,-4),SALAS[i][:2]],2.1) for i in(2,3,4,5)]+[('l',[(0,-4),(0,17)],2.1)]
if K=='necropole':   # catacumbas: galerias em pente e o salão do lich atravessado no alto
    SALAS=[(-19,-18.5,3.6,3),(-19,-3,2.9,9.6),(-6.4,-5,2.9,8),(6.4,-5,2.9,8),(19,-3,2.9,9.6),(0,16.2,19,6.4)]; F=[('r',*q) for q in SALAS]+[('l',[(-19,-26),(-19,-18)],1.8),('l',[(-19,-17.5),(20,-17.5)],1.9),('l',[(-6.4,-17),(-6.4,-8)],1.5),('l',[(6.4,-17),(6.4,-8)],1.5),('l',[(19,-17),(19,14)],1.6),('l',[(-19,-16),(-19,14)],1.6)]
if K=='cidadela':   # plataformas redondas no céu, ligadas por pontes em espiral
    SALAS=[(0,-29,4.6,5),(13,-20.5,5.2,6),(14,-1,5,6),(5.4,18.5,5.4,6.4),(-10.5,18.5,5,6),(-13.8,-2,4.8,6),(.4,-2.2,6.8,8.6)]; F=[('e',*q) for q in SALAS]+[('l',[(0,-37),(0,-29)],1.6)]+[('l',[SALAS[i][:2],SALAS[i+1][:2]],1.85) for i in range(6)]
if K=='covil':   # caverna colossal: templo do culto a oeste, chocadeira a leste, a arena do campeão no meio da lava e o ninho do dragão
    SALAS=[(0,-36,6.4,4.4),(0,-23.5,9.4,6.2),(-19.5,-31.5,8.6,6.2),(-22.4,-12,8.2,9.2),(19.5,-31.5,8.6,6.2),(22.4,-12,8.2,9.2),(0,-7,9.6,7.6),(0,22,26,17.4)]
    F=[('c',*q) for q in SALAS]+[('l',[(0,-44),(0,-34)],2.6),('l',[(0,-36),(0,-22)],2.6),('l',[(-5,-25),(-12,-29),(-19,-31)],2.3),('l',[(5,-25),(12,-29),(19,-31)],2.3),('l',[(-21,-29),(-23.5,-20),(-22.5,-12)],2.3),('l',[(21,-29),(23.5,-20),(22.5,-12)],2.3),('l',[(0,-22),(0,-7)],2.6),('l',[(-21,-10),(-12,-7),(-2,-7)],2.3),('l',[(21,-10),(12,-7),(2,-7)],2.3),('l',[(0,-7),(0,10)],2.8)]
    POC=[(-19,25,4.8,5.4),(19,25,4.8,5.4),(-10.5,33.5,4.2,2.8),(10.5,33.5,4.2,2.8),(-15,13.4,2.6,2),(15,13.4,2.6,2),(-6.6,-10.4,1.9,2.3),(6.6,-10.4,1.9,2.3),(-6.4,-2.6,1.7,1.6),(6.4,-2.6,1.7,1.6),(-28,-9,1.7,3),(28,-9,1.7,3),(-25.6,-34,1.6,1.8),(25.6,-34,1.6,1.8)]
# ---- dungeons das raças (maiores que as outras)
if K=='bastilha':   # castelo humano: pátio com torres, alas, prisão, arsenal e sala do trono
    SALAS=[(0,-29,5,3),(0,-15.5,9.6,6),(-18.4,-17,3.6,7.4),(18.4,-17,3.6,7.4),(-16.5,3,6.4,6.6),(16.5,3,6.4,6.6),(0,3,6.2,6.6),(0,23,15.5,8.4)]; F=[('r',*q) for q in SALAS]+[('r',a*10,b,2.4,3.2) for a in(-1,1) for b in(-20.6,-10.4)]+[('r',a*15.6,b,2.6,3) for a in(-1,1) for b in(16,30)]+[('l',[(0,-36),(0,-20)],2.3),('l',[(-18,-15.5),(18,-15.5)],2.35),('l',[(-17.5,-14),(-17.5,2)],1.7),('l',[(17.5,-14),(17.5,2)],1.7),('l',[(-16,3),(16,3)],1.8),('l',[(0,-14),(0,18)],2.3)]; CAR=[(0,8,29),(0,-35,-24)]
if K=='observatorio':   # elfos lunares: salas redondas em lua crescente em volta do espelho d'água
    SALAS=[(0,-30,4.8,4),(0,-17.5,7,6.4),(-15.5,-14,5.8,6.6),(-18.6,4,5.4,7),(15.5,-14,5.8,6.6),(18.6,4,5.4,7),(0,2,6.6,7.4),(0,22.5,13.5,10)]; F=[('e',*q) for q in SALAS]+[('l',[(0,-37),(0,-17)],2),('l',oval(0,0,17.6,18.5,28,-.04,-.46),1.75),('l',oval(0,0,17.6,18.5,28,.04,.46),1.75),('l',[(-18,3),(18,3)],1.7),('l',[(0,-14),(0,18)],2.1)]; POC=[(-3.6,2,1.7,3.6),(3.6,2,1.7,3.6),(-8.6,23,2,4.4),(8.6,23,2,4.4),(-15.5,-15,2,2),(15.5,-15,2,2)]
if K=='palacio':   # elfos do sol: octógonos em raios em volta do salão do sol
    SALAS=[(0,-30,5,3.6),(0,-18,8.4,5),(-17,-20,5,6),(17,-20,5,6),(-18,-1,4.8,8.6),(18,-1,4.8,8.6),(0,0,8,8.4),(0,23,14.5,9.4)]; F=[('o',*q) for q in SALAS]+[('l',[(0,-37),(0,-18)],2.2),('l',[(-17,-19),(17,-19)],1.8),('l',[(-17.5,-18),(-17.5,0)],1.8),('l',[(17.5,-18),(17.5,0)],1.8),('l',[(-17,0),(17,0)],2.1),('l',[(0,-14),(0,20)],2.3),('l',[(-17,5),(-9,18)],1.7),('l',[(17,5),(9,18)],1.7)]; POC=[(-3.9,-3,1.35,1.7),(3.9,-3,1.35,1.7),(-3.9,3.2,1.35,1.7),(3.9,3.2,1.35,1.7),(-9.6,24,1.9,4),(9.6,24,1.9,4)]; CAR=[(0,10,30)]
if K=='arena':   # orcs: portões, jaulas, forja de guerra e a grande arena redonda
    SALAS=[(0,-30,5.6,3.8),(-13.5,-21,7,5.6),(13.5,-21,7,5.6),(-19,-3,5.4,8),(19,-3,5.4,8),(0,-9,7,6.6),(0,20.5,17.5,12.4)]; SALAS=SALAS[:5]+[SALAS[5]]+[SALAS[6]]; F=[('c',*q) for q in SALAS[:-1]]+[('e',*SALAS[-1]),('l',[(0,-37),(0,-28)],2.4),('l',[(0,-29),(-13,-21),(-19,-4)],2.1),('l',[(0,-29),(13,-21),(19,-4)],2.1),('l',[(-13,-20),(0,-10),(13,-20)],1.9),('l',[(-19,-3),(19,-3)],1.9),('l',[(0,-9),(0,14)],2.5),('l',[(-19,0),(-13,14)],2),('l',[(19,0),(13,14)],2)]; POC=[(-22,-5,1.6,3),(22,-5,1.6,3),(-16,-23,2.2,1.6),(16,-23,2.2,1.6)]
if K=='frota':   # Morgélia: três navios presos no gelo, ligados por trilhas, e o convés da nau capitânia
    SALAS=[(0,-30,5.4,3.8),(-12.4,-18.5,9.6,5.6),(12.4,-9.5,9.6,5.6),(-12,1.2,10,5.8),(15,6,6,5.4),(0,22,18.5,9.8)]; F=[('c',*SALAS[0]),('n',*SALAS[1]),('n',*SALAS[2],-1),('n',*SALAS[3]),('c',*SALAS[4]),('n',*SALAS[5]),('l',[(0,-37),(0,-29)],2.3),('l',[(0,-30),(-6,-25),(-12,-19)],1.9),('l',[(-11,-18),(2,-16),(12,-10)],1.9),('l',[(12,-9),(2,-4),(-11,1)],1.9),('l',[(12,-9),(16,-2),(15,6)],1.8),('l',[(-11,2),(-7,9),(-3,16)],2.0),('l',[(15,6),(12,12),(7,18)],2.0)]
if K=='urso':   # Morgélia: salão dos gigantes, com canil de ursos, fosso de luta e a mesa do banquete no fundo
    SALAS=[(0,-30,5.4,3.6),(-14.5,-19.5,8.4,5.4),(14.5,-19,8,6.4),(-18.8,-1.5,4.8,7.4),(18.8,-1.5,4.8,7.4),(0,-4,8.2,7.2),(0,21.5,17.6,10)]; F=[('r',*SALAS[0]),('r',*SALAS[1]),('c',*SALAS[2]),('r',*SALAS[3]),('o',*SALAS[4]),('e',*SALAS[5]),('r',0,21.5,15.6,10),('e',*SALAS[6]),('l',[(0,-37),(0,-28)],2.4),('l',[(-14,-20),(14,-20)],2.2),('l',[(0,-29),(0,-19)],2.2),('l',[(-18.4,-19),(-18.4,-3)],1.9),('l',[(18.4,-19),(18.4,-3)],1.9),('l',[(-18,-2),(18,-2)],2.0),('l',[(0,-6),(0,14)],2.6),('l',[(-18.6,2),(-13,15)],1.9),('l',[(18.6,2),(13,15)],1.9)]; CAR=[(0,8,28)]
if K=='oficina':   # Morgélia: a oficina do Costureiro, com canais de praga, tanques e mesas
    SALAS=[(0,-30,5.4,3.6),(-14,-20,8.4,5.4),(14,-20,8.4,5.4),(0,-5,8.8,6.2),(-19,-1.5,4.8,7.6),(19,-1.5,4.8,7.6),(0,21.5,16.4,10)]; F=[('r',*SALAS[0]),('r',*SALAS[1]),('r',*SALAS[2]),('r',*SALAS[3]),('o',*SALAS[4]),('o',*SALAS[5]),('o',*SALAS[6]),('l',[(0,-37),(0,-28)],2.4),('l',[(-14,-20),(14,-20)],2.2),('l',[(0,-29),(0,-19)],2.2),('l',[(-18.6,-19),(-18.6,-3)],1.9),('l',[(18.6,-19),(18.6,-3)],1.9),('l',[(-18,-2),(18,-2)],2.0),('l',[(0,-6),(0,14)],2.6),('l',[(-18.8,2),(-12,16)],2.0),('l',[(18.8,2),(12,16)],2.0)]; POC=[(-5.6,-6.0,1.5,3.0),(5.6,-6.0,1.5,3.0),(-11,22.8,1.7,3.6),(11,22.8,1.7,3.6)]
if K=='ninho':   # Morgélia: subida em zigue-zague por dentro da montanha, de ninho em ninho, até a cratera da matriarca
    SALAS=[(0,-30,5.6,3.9),(-15.5,-21.5,7.6,5.8),(14.5,-17,8.2,6.2),(-15,-5,8,6.4),(16.5,1.5,6.8,6.2),(0,21,18.5,11)]; F=[('c',*q) for q in SALAS]+[('l',[(0,-37),(0,-29)],2.4),('l',[(0,-30),(-8,-26),(-15,-22)],2.0),('l',[(-14,-21),(-2,-21),(13,-17)],2.1),('l',[(14,-16),(3,-9),(-14,-5)],2.1),('l',[(-14,-4),(0,1),(16,1)],2.1),('l',[(-15,-3),(-14,6),(-8,14)],2.0),('l',[(16,2),(14,10),(8,16)],2.0)]; POC=[(-19.6,-20,1.8,2.0),(19.4,-18.6,1.9,2.2),(-19.4,-7,1.7,2.2),(-4.6,-13.2,1.5,1.2)]
if K=='cripta':   # Morgélia: a cripta real, com galeria de estátuas, salão de baile, capelas dos filhos e a sala da rainha
    SALAS=[(0,-30,5.6,3.6),(0,-18.5,16.5,4.6),(-18.4,-3.5,5,8),(18.4,-3.5,5,8),(0,-2.6,9.4,8),(0,21.5,17,10)]; F=[('r',*SALAS[0]),('r',*SALAS[1]),('o',*SALAS[2]),('o',*SALAS[3]),('e',*SALAS[4]),('o',*SALAS[5]),('l',[(0,-37),(0,-28)],2.4),('l',[(0,-29),(0,-18)],2.3),('l',[(-15.5,-18),(-18,-6)],1.9),('l',[(15.5,-18),(18,-6)],1.9),('l',[(0,-16),(0,-6)],2.3),('l',[(-18,-3),(18,-3)],2.0),('l',[(0,-4),(0,14)],2.6),('l',[(-18.4,2),(-13,15)],1.9),('l',[(18.4,2),(13,15)],1.9)]; POC=[(-11.6,22,1.6,3.8),(11.6,22,1.6,3.8)]; CAR=[(0,-36,-23),(0,7,29)]
if K=='portao':   # Morgélia: fortaleza. Barbacã, torres redondas ligadas pela muralha, ponte sobre o fosso e o salão do portão
    SALAS=[(0,-30,6.6,3.8),(-17,-21.5,6.4,6.4),(-17.6,1.5,6.0,7.0),(0,-9,8.6,6.6),(17.6,-10,6.0,8.6),(0,21.5,17.6,10)]; F=[('r',*SALAS[0]),('e',*SALAS[1]),('o',*SALAS[2]),('r',*SALAS[3]),('e',*SALAS[4]),('o',*SALAS[5]),('l',[(0,-37),(0,-28)],2.5),('l',[(0,-30),(-16,-23)],2.3),('l',[(-17,-21),(-17.6,0)],2.2),('l',[(-17,-1),(-7,-8),(0,-9)],2.3),('l',[(0,-10),(17,-11)],2.3),('l',[(17.6,-9),(17.6,6),(11,15)],2.3),('l',[(-17.6,3),(-12,15)],2.2)]; POC=[(-5.8,-11.6,1.6,2.2),(5.8,-6.2,1.6,2.2),(-13.4,21.6,1.3,3.4),(12.2,22.6,1.3,3.2)]; CAR=[(0,-36,-26.5),(0,12.5,29)]
if K=='semaurora':   # raid de Morgélia, 1º andar: vestíbulo, salão, quatro alas (cada lacaio na sua) e a porta para o topo
    SALAS=[(0,-36,6.2,3.8),(0,-22.5,11,6.8),(-19,-32.5,7.6,4.6),(-24,-17,6.4,8.2),(19,-32.5,7.6,4.6),(24,-17,6.4,8.2),(0,2.5,10.5,9.4),(-20.5,1.6,5.6,5.2),(-22.2,21.5,8.0,9.6),(20.5,1.6,5.6,5.2),(22.4,21.5,8.0,9.6),(0,20,7.6,4.4),(0,33,10.5,5.8)]
    F=[('r',*SALAS[0]),('o',*SALAS[1]),('r',*SALAS[2]),('e',*SALAS[3]),('r',*SALAS[4]),('o',*SALAS[5]),('e',*SALAS[6]),('r',*SALAS[7]),('r',*SALAS[8]),('o',*SALAS[9]),('e',*SALAS[10]),('r',*SALAS[11]),('o',*SALAS[12]),
     ('l',[(0,-44),(0,-22)],2.5),('l',[(-9,-24),(-13,-31),(-19,-32.5)],2.1),('l',[(-23.5,-30),(-24.5,-18)],2.1),('l',[(9,-24),(13,-31),(19,-32.5)],2.1),('l',[(23.5,-30),(24.5,-18)],2.1),('l',[(0,-18),(0,2)],2.6),('l',[(-6,2),(-20,2)],2.2),('l',[(-21.5,4),(-22.5,16)],2.2),('l',[(6,2),(20,2)],2.2),('l',[(21.5,4),(22.5,16)],2.2),('l',[(0,8),(0,30)],2.6),('l',[(-24.5,-11),(-23.5,0)],1.7),('l',[(24.5,-11),(23.5,0)],1.7)]
    POC=[(27.8,-15.8,1.3,2.8),(20.6,-19.6,1.4,1.7),(13.6,-33.8,1.1,1.5),(-5.8,-1.6,1.6,1.8),(5.8,-1.6,1.6,1.8),(-5.8,6.6,1.6,1.8),(5.8,6.6,1.6,1.8)]; CAR=[(0,-43,-27),(0,14,37)]
if K=='topo':   # raid de Morgélia, 2º andar: ponte quebrada, patamares da guarda e o círculo do trono, a céu aberto
    SALAS=[(0,-35.5,5.4,4.2),(-9.5,-22.5,6.0,5.2),(8.6,-10.5,6.4,5.4),(0,16.5,18.4,17.6)]
    F=[('r',*SALAS[0]),('o',*SALAS[1]),('o',*SALAS[2]),('e',*SALAS[3]),('l',[(0,-44),(0,-34)],2.4),('l',[(0,-34),(-3,-28),(-9,-23)],2.2),('l',[(-9,-21),(0,-16),(8,-11)],2.2),('l',[(8,-9),(3,-3),(0,6)],2.4)]; CAR=[(0,24.4,33)]
PLA=SALAS
if E>1:   # do desenho da planta para o mundo: tudo longe o dobro, corredor só um pouco mais largo
    SALAS=[tuple(v*E for v in q) for q in SALAS]; F=[(q[0],[(a*E,b*E) for a,b in q[1]],q[2]*(1+(E-1)*.55)) if q[0]=='l' else (q[0],*[v*E for v in q[1:5]],*q[5:]) for q in F]
    POC=[tuple(v*E for v in q) for q in POC]; FAI=[(a*E,w*(1+(E-1)*.5),px*E) for a,w,px in FAI]; CAR=[tuple(v*E for v in q) for q in CAR]; TRI=[(a*E,b*E) for a,b in TRI] if TRI else None
NAUS=[(*SALAS[1],1),(*SALAS[2],-1),(*SALAS[3],1),(*SALAS[5],1)] if K=='frota' else []
NC=len(SALAS)-1; RACA=K in('bastilha','observatorio','palacio','arena','urso','oficina','cripta','portao','semaurora','topo')
def dep(q,x,y):
    k=q[0]
    if k=='l':
        m=9e9
        for (a,b),(c,d) in zip(q[1],q[1][1:]): u=max(0,min(1,((x-a)*(c-a)+(y-b)*(d-b))/max(1e-6,(c-a)**2+(d-b)**2))); m=min(m,math.hypot(x-a-(c-a)*u,y-b-(d-b)*u))
        return q[2]+(fbm(x,y,.5,6)*.7 if ROCHA else 0)-m
    a,b,w,h=q[1:5]; dx,dy=abs(x-a),abs(y-b)
    if k=='n': t=(x-a)/w*(q[5] if len(q)>5 else 1); return min(w-dx,h*(1-min(1,abs(t))**(2.6 if t>0 else 7))-dy)   # casco de navio: proa fina, popa larga
    if k in 'rx': return min(w-dx,h-dy)
    if k=='o': return min(w-dx,h-dy,(w*.72*h-dx*h*.72-dy*w*.72+w*h*.27)/math.hypot(w,h)*1.1)
    if k=='h': return min(h*.88-dy,(w-dx-dy*w/h*.52)*.88)
    return (1-math.hypot(dx/w,dy/h))*min(w,h)+(fbm(x,y,.45,3)*1.3 if k=='c' else 0)
AD=[q for q in F if q[0]!='x']; RE_=[q for q in F if q[0]=='x']
borda=lambda x,y:min(max(dep(q,x,y) for q in AD),*[-dep(q,x,y) for q in RE_],9e9) if RE_ else max(dep(q,x,y) for q in AD)
den=lambda x,y,f=0:borda(x,y)>-f
noc=lambda x,y,f=0:any(q[0]=='l' and dep(q,x,y)>-f for q in AD)
if TM.get('ag') and K=='templo': pass
def faixa(x,y):   # rio de lava atravessando, com uma ponte
    m=-9
    for yy,w,px in FAI:
        if abs(x-px)>2.6: m=max(m,(w-abs(y-yy-math.sin(x*.35)*.5))/w)
    return m
ag=lambda x,y:max([1-math.hypot((x-a)/w,(y-b)/h)+fbm(x,y,.8,4)*.3*(1 if ROCHA or K=='forja' else .15) for a,b,w,h in POC]+[faixa(x,y)] or [-9])
if os.environ.get('PLANTA'):   # só o desenho da planta, sem render
    from PIL import Image as Im; q=.3; W_=int(LX*2/q); H_=int(LY*2/q); I_=Im.new('RGB',(W_,H_),(30,26,40)); P_=I_.load()
    for i in range(W_):
        for j in range(H_):
            x,y=-LX+i*q,LY-j*q
            if den(x,y): P_[i,j]=(250,120,40) if ag(x,y)>-.05 else (170,160,190)
    for n,(a,b,w,h) in enumerate(SALAS):
        for d in range(-3,4): 
            for u in range(-3,4): P_[max(0,min(W_-1,int((a+LX)/q)+d)),max(0,min(H_-1,int((LY-b)/q)+u))]=(230,40,60) if n==NC else (60,200,90)
    I_.resize((W_*2,int(H_*2*.6428))).save(f'/tmp/pl_{K}.png'); sys.exit()
ALAS_=('semaurora','topo'); FIM_={}
def ala(x,y): return 0 if abs(x)<12.4 and not(y<-28 and abs(x)>9) else (1 if x<0 else 2) if y<-7.5 else (3 if x<0 else 4)
def ceu_noite(x,y):   # noite de Morgélia vista de cima: estrelas e uma aurora partida
    h=math.sin(math.floor(x*5.6)*127.1+math.floor(y*8.4)*311.7)*43758.5453; h-=math.floor(h)
    q=y*.13+math.sin(x*.11+.6)*1.15+math.sin(x*.27+y*.05)*.3+fbm(x*.5,y*.2,.12,21)*.35; k=(q/2.3)%1; v=math.floor(q/2.3)%2; ra=.5+.5*math.sin(x*.9+math.sin(x*.31)*3)   # duas cortinas de luz, largas e calmas
    if k<.05: return (52,140,122) if v else (92,66,142)
    if k<.05+.10*ra: return (36,92,104) if v else (62,48,108)
    if k<.12+.24*ra: return (28,58,86) if v else (44,38,86)
    if h>.9972: return (214,226,248)
    return (22,24,52) if fbm(x,y,.12,6)<.05 else (27,29,62)
def lua_chao(x,y,a,b,r):   # lua partida embutida no piso
    d1=math.hypot(x-a,y-b); d2=math.hypot(x-a-r*.42,y-b+r*.1)
    if r*1.16<d1<r*1.24 or r*1.34<d1<r*1.38: return (202,206,226)
    if d1<r and d2>r*.8: return None if abs((x-a)*.5+(y-b)*.9-math.sin(x*3)*.25)<.2 else (202,206,226) if fbm(x,y,.8,3)<.2 else (176,182,208)
def chao_ala(x,y,n):
    if K=='topo':
        if den(x,y,-.2) and math.hypot((x-0)/18.4,(y-16.5)/17.6)<1:
            v=lua_chao(x,y,0,15.5,7.4)
            if v: return v,0
            for k in range(17):
                a=(k+.5)*math.tau/17; p=math.hypot(x-math.sin(a)*14.2,y-15.8-math.cos(a)*13.4)
                if p<.34: return (64,176,140) if k%2 else (150,96,196),0
            q=math.atan2(x,y-15.8); d=math.hypot(x,y-15.8)
            if 10.6<d<10.85 or 12.2<d<12.36: return (202,206,226),0
            if d>10.85 and abs((q/math.tau*34)%1-.5)<.03 and d<12.2: return TM['j'],0
        return
    A=ala(x,y)
    if A==0:
        v=lua_chao(x,y,0,2.5,3.6)
        return (v,0) if v else None
    if A==1:   # sussurros: mármore verde-água em losangos
        u,v=(x+y)/1.7,(x-y)/1.7
        if u%1<.06 or v%1<.06: return (30,64,86),0
        h=(math.floor(u)*31+math.floor(v)*17)%7; return ((58,112,126),(74,134,146),(96,158,166))[1 if (math.floor(u)+math.floor(v))%2 else 0] if h<6 else (120,182,186),0
    if A==2:   # oficina: ladrilho cinza com manchas de praga
        if x%1.1<.08 or y%1.1<.09: return (70,78,82),0
        q=fbm(x,y,.5,14); return ((104,150,84) if q>.4 else (126,154,108) if q>.32 else ((124,132,134),(142,150,150),(158,166,162))[(math.floor(x/1.1)*7+math.floor(y/1.1)*3)%3]),0
    if A==3:   # guarnição: lajes escuras com tábuas nas beiras e passadeira vermelha
        if abs(x+22.2)<1.5 and 13<y<30: return ((222,180,96) if abs(x+22.2)>1.22 else (142,42,52)),0
        j=math.floor(y/1.3); u=x/1.7+(j%2)*.5
        if y%1.3<.09 or u%1<.055: return (52,48,62),0
        return ((92,88,104),(108,104,120),(124,118,132))[(math.floor(u)*7+j*13)%3],0
    j=math.floor(y/1.2); i=math.floor(x/1.2)   # enfermaria: azulejo branco e azul
    if y%1.2<.08 or x%1.2<.07: return (140,164,200),0
    d=math.hypot(x-22.4,y-21.5); q=math.atan2(x-22.4,y-21.5)   # sol dourado no piso da capela
    if d<1.7 or 2.0<d<2.2 or 2.2<=d<4.2-1.6*abs((q/math.tau*12)%1-.5)*2 and abs((q/math.tau*12)%1-.5)<.5-(d-2.2)*.24: return ((238,192,104) if fbm(x,y,.8,3)<.25 else (222,170,84)),0
    return ((226,234,248),(206,218,240))[(i+j)%2] if fbm(x,y,.5,8)<.38 else (172,206,240),0
PI_=TM['p']; TAP=(56,58,146) if K in('semaurora','topo') else (66,92,168) if K=='inverno' else (150,44,52)
def f(x,y,r):
    for yy,w,px in FAI:   # tabuleiro de ferro das pontes
        if abs(x-px)<2.45 and abs(y-yy)<w+.7: return ((58,48,60) if y%.7<.1 or abs(abs(x-px)-2.1)<.09 else (124,110,124) if math.floor(y/.7)%2 else (110,96,112)),.02
    if K=='topo' and not den(x,y,.75): return ceu_noite(x,y),-1.2
    if not den(x,y,.95 if CEU else .75 if RACA and not ROCHA else .1):
        if CEU: q=fbm(x*.6,y,.35,9); return ((222,232,250) if q>.34 else (176,196,236) if q>.2 else (116,144,214) if q>-.15 else (92,118,196)),-.8
        return TM['t'],0
    w=ag(x,y)
    if K=='semaurora' and w>0 and x>12: q=fbm(x,y*1.4,1.1,8); return ((58,120,44),(104,190,62),(190,246,130))[0 if q<0 else 2 if q>.34 else 1],-.3
    if w>0: q=fbm(x,y*1.4,1.1,8); return TM['ag'][0 if q<0 else 2 if q>.34 else 1],-.3
    if w>-.16: return TM['j'],0
    n=fbm(x,y,.4)*.7+fbm(x,y,1.6,5)*.3
    for a,y0,y1 in CAR:
        if abs(x-a)<1.25 and y0<y<y1:   # passadeira com losangos e barra dupla
            dx=abs(x-a); w_=abs(((y-y0)%1.8)-.9)
            if dx>=1.12 or .9<dx<1.0: return (226,176,76),0
            if dx>=1.0: return tuple(int(v*.7) for v in TAP),0
            z_=dx/.62+w_/.62; return ((226,176,76) if .84<z_<1.0 or z_<.26 else tuple(min(255,int(v*1.28)) for v in TAP) if z_<.84 else TAP),0
    for a_,b_,w_,h_,l_ in NAUS:   # convés de tábuas com neve por cima
        e_=dep(('n',a_,b_,w_,h_,l_),x,y)
        if e_>-.12:
            if e_<.42: return ((74,50,46) if e_>.3 else (106,76,60)),.05
            j=math.floor(y/.62); 
            if fbm(x,y,.45,31)>.24+.09*min(3,e_)-.05: return ((236,244,253) if n>-.05 else (212,226,244)),.03
            if y%.62<.085 or (x+j*1.7)%3.4<.085: return (70,48,46),0
            h=(j*7919+int((x+j*1.7)/3.4)*104729)%97; return ((112,80,64),(126,92,72),(138,102,80))[h%3],0
    if TRI:
        z=2.0+fbm(x,y,.5,6)*.7-dep(('l',TRI,2.0),x,y); 
        if abs(z-.42)<.07: return (150,150,164),.03
        if z<.72 and (x*1.3+y*.4)%.8<.24: return (96,64,48),.02
    if K in ALAS_: 
        v=chao_ala(x,y,n)
        if v: return v
    if TM.get('liso'): return PI_[max(0,min(3,int((n+.5)*4)))],.05*fbm(x,y,.6,2)
    j=math.floor(y/1.0); u=x/1.2+(j%2)*.5; h=(math.floor(u)*7919+j*104729)%97
    # linha mais larga que o passo da malha do chão, senão ela some
    if y%1.0<.087 or u%1<.067: return TM['j'],0
    return PI_[max(0,min(3,1+(h>40)+(h>85)-(n<-.3)))],0
WM=matr('pw',[tuple(int(v*k) for v in TM['w']) for k in(.86,1,1.14)],1.1); TP=mat('pt',TM['t']); TP2=mat('pt2',tuple(int(v*1.25) for v in TM['t']))
chao(f)
g=1.4; N=int(LX*2/g)+4; M_=int(LY*2/g)+4
CAPA=matr('pedcap',[tuple(int(v*k) for v in TM['t']) for k in(1.08,1.24,1.40)],1.2); FRI=matr('pedfri',[tuple(min(255,int(v*k)) for v in TM['w']) for k in(1.12,1.28,1.44)],1.2); MUSW=mat('muswD',tuple(int(a*.45+b*.55) for a,b in zip(TM['w'],(70,120,70)))); FL2=[mat('flw%d'%i,c) for i,c in enumerate(TM.get('fl') or [(120,44,54),(214,170,90)])]
def parede2(s,x,y,h,sul,i,j):   # bloco de parede v2: tijolo contínuo, capa com friso, pilastra e detalhe
    L=x-g/2; e=g/2+.012
    with quieto(i*131+j*7+3):
        s.c=(.31,.52,.71); Peca.QUINA=0; s.cx(x,y,h/2,g+.02,g+.02,h,WM); s.c=(.52,.33,.68); s.cx(x,y,h+.05,g+.05,g+.05,.12,CAPA); Peca.QUINA=1; s.c=None
        for a,b in((-1,0),(1,0),(0,-1),(0,1)):
            if den(x+a*g,y+b*g): s.c=(.8,.45,.3); s.cx(x+a*(g/2-.06),y+b*(g/2-.06),h+.12,.2 if a else g+.06,.2 if b else g+.06,.09,FRI); s.c=None
        if not sul: return
        yf=y-e; s.c=(.35,.7,.42); s.cx(x,yf-.05,.13,g+.02,.12,.28,FRI).cx(x,yf-.06,h-.14,g+.02,.14,.16,FRI); s.c=None
        if i%3==0: s.cx(x,yf-.07,h/2+.02,.42,.16,h-.42,FRI).cx(x,yf-.1,h-.32,.54,.22,.16,FRI).cx(x,yf-.1,.34,.54,.22,.18,FRI); return
        q=R_.random()
        if q<.16:   # tijolos soltos e buraco
            s.cx(x+rs(-.3,.3),yf-.0,rs(.7,1.4),.36,.03,.2,tom(WM,-2)); [s.cx(x+rs(-.5,.5),yf-rs(.14,.34),.06,.2,.13,.11,WM,rz=rs(0,3)) for _ in range(3)]
        elif q<.30:   # corrente com argola
            a=rs(-.3,.3); [s.pedra(x+a,yf-.05,h-.4-k*.12,(.035 if k%2 else .06,.03,.075),FER,0,1) for k in range(int(6+q*20))]; s.cil(x+a,yf-.03,h-.34,.08,.05,FER,.08,8,rx=math.pi/2)
        elif q<.44 and not CEU:   # musgo ou geada escorrendo
            [s.pedra(x+rs(-.55,.55),yf-.01,h-.3-abs(rs(-.7,.7)),(rs(.1,.24),.03,rs(.12,.34)),MUSW,.4,2) for _ in range(5)]
        elif q<.60 and TM.get('fl'):   # pano na parede
            s.cx(x,yf-.08,h-.36,.86,.06,.06,OURO); s.c=(.2,.8,.6); [s.add([(x-.36+k*.18,yf-.07-.02*(k%2),h-.38),(x-.18+k*.18,yf-.07-.02*((k+1)%2),h-.38),(x-.18+k*.18,yf-.07-.02*((k+1)%2),.62+.16*abs(k-1)),(x-.36+k*.18,yf-.07-.02*(k%2),.62+.16*abs(k-2))],[(0,3,2,1)],FL2[0] if k%2 else tom(FL2[0],-1)) for k in range(4)]; s.c=None; s.pedra(x,yf-.12,1.42,(.17,.03,.2),FL2[1],0,2)
        elif q<.72:   # nicho com vela
            s.cx(x,yf-.02,1.18,.52,.06,.62,FRI).cx(x,yf-.05,1.2,.34,.03,.46,ESCN).cx(x,yf-.12,.9,.5,.18,.07,FRI).cil(x,yf-.13,.93,.05,.14,VELW,.045,8).cil(x,yf-.13,1.07,.09,.16,FOGO,0,6)
ESCN=mat('escn',tuple(int(v*.45) for v in TM['t'])); VELW=mat('velw',(238,228,204))
if not TM.get('liso'):
    def _px(X,Y,ID_,pal,rg):   # laje com quina, lasca e rachadura, desenhada no pixel
        ok=np.array([min(sum(abs(int(a)-int(b)) for a,b in zip(c,p)) for p in PI_)<46 for c in pal])[ID_]; j=np.floor(Y); u=X/1.2+(j%2)*.5; k=np.floor(u); fy=Y-j; fu=u-k; h=np.mod(k*7919+j*104729,97); D=np.zeros(X.shape,np.int16); D[(fy<.055)|(fu<.045)]=-3; D[(fy>=.055)&(fy<.115)]=-1; D[(fu>.968)&(fy>=.055)]=-1; D[(fy>.94)&(fu>.06)]=1; D[(fu>=.045)&(fu<.082)&(fy>.115)]=1
        r=np.abs((fu-.5)*1.2*np.cos(h)+(fy-.5)*np.sin(h)+.05*np.sin(fu*17+h)+.04*np.sin(fy*23))<.016; D[r&(h<15)&(np.abs(fy-.5)<.42)&(np.abs(fu-.5)<.44)]=-2; q=(fu<.2)&(fy<.055+(.2-fu)*1.2)&(np.abs(h-40)<4); D[q]=-2; ok=ok&(np.abs(X)<12.4)&~((Y<-28)&(np.abs(X)>9)) if K=='semaurora' else ok; return np.where(ok,D,0)
    cen.PISO[0]=_px
for i in range(N):
    for j in range(M_):
        x,y=-LX-1.33+i*g,-LY-1+j*g
        if den(x,y): continue
        viz=[den(x+a*g,y+b*g) for a in(-1,0,1) for b in(-1,0,1)]
        if not any(viz): continue
        sul=den(x,y-g); nor=den(x,y+g); h=2.3 if sul else .55 if nor or not(den(x-g,y) or den(x+g,y) or sul or den(x-g,y-g) or den(x+g,y-g)) else 1.5
        s=Peca()
        if CEU: s.cx(x,y,-.3,g+.02,g+.02,.9,WM).cx(x,y,.2,g+.06,g+.06,.14,TP2); (i+j)%3==0 and s.cx(x,y,.5,.42,.42,.6,WM).cx(x,y,.84,.56,.56,.12,TP2)
        elif ROCHA: h*=rs(.85,1.2); s.pedra(x+rs(-.12,.12),y+rs(-.1,.1),h*.36,(g*.78,g*.74,h*.7),WM,.2); h>1 and s.pedra(x+rs(-.3,.3),y+.1,h*.86,(g*.5,g*.46,h*.26),TP2,.2)
        else:
            Peca().cx(x,y,h/2,g+.02,g+.02,h,WM).cx(x,y,h+.05,g+.06,g+.06,.12,TP2 if h>1 else TP)
            if sul: Peca().cx(x,y-g/2-.03,.12,g,.08,.24,TP2)
            parede2(s,x,y,h,sul,i,j)
        s.fecha('muro',y-g/2,['r',x-g/2,y-g/2,x+g/2,y+g/2])
for yy,w,px in FAI:   # pontes de ferro sobre a lava
    for l in(-1,1): Peca().cx(px+l*2.5,yy,.45,.2,w*2+1.4,.9,FER).fecha('ponte',yy-w,['r',px+l*2.5-.12,yy-w-.6,px+l*2.5+.12,yy+w+.6])
LON_=[mat('band',(150,44,52)),mat('teia',(226,226,236)),mat('ovo',(222,214,196))]
OURO_=mat('ouroR',(238,184,76)); LUZL=mat('luaR',(206,224,255)); ESC_=mat('escR',(34,28,42)); LIV=[mat('liv%d'%i,c) for i,c in enumerate(((170,60,56),(70,96,160),(92,140,96),(214,170,90)))]
PEDN=mat('nevD',(238,246,255)); GLO=mat('geloD',(150,212,248)); VELR=mat('velR',(150,160,186)); SALW=SALAS; bx_=lambda x,y:min(SALW,key=lambda q:math.hypot((q[0]-x)/q[2],(q[1]-y)/q[3]))[0]
import modelos4 as M4,cen
def tocha(x,y): braseiro(x,y)
def enf(k,x,y):
    if k=='barril_': s=Peca(); barril(s,x,y); barril(s,x+.55,y+.15); s.pedra(x,y,.72,(.26,.26,.07),PEDN,.02,1); s.fecha('barris',y-.25,['r',x-.3,y-.3,x+.85,y+.45])
    if k=='canhao':   # canhão de bordo coberto de geada
        l=1 if x<bx_(x,y) else -1; s=Peca().cx(x,y,.26,.95,.56,.2,MAD); [s.cil(x+a,y+b,.14,.15,.1,MAE,.15,10,rx=math.pi/2) for a in(-.3,.3) for b in(-.24,.34)]; s.cil(x-l*.45,y,.5,.23,1.25,FER,.17,12,ry=l*math.pi/2).cil(x+l*.72,y,.5,.21,.12,FER,.21,12,ry=l*math.pi/2).pedra(x-l*.1,y,.72,(.32,.14,.06),PEDN,.02,1); s.fecha('canhao',y-.3,['r',x-.62,y-.32,x+.62,y+.36])
    if k=='bau': s=Peca().cx(x,y,.24,.9,.55,.46,MAD).cil(x-.45,y,.47,.28,.9,MAD,.28,10,ry=math.pi/2); [s.cx(x+a,y,.42,.09,.6,.72,OURO_) for a in(-.32,.32)]; s.cx(x,y-.29,.46,.16,.06,.2,OURO_); [s.pedra(x+a,y-.42,.05,(.08,.08,.04),OURO_,.02,1) for a in(-.3,.1,.42)]; s.fecha('bau',y-.3,['r',x-.5,y-.3,x+.5,y+.32])
    if k=='mastro':   # mastro quebrado com vela rasgada e gelo
        h=rs(4.4,5.2); s=Peca().cil(x,y,0,.3,h,MAD,.2,10).cil(x,y,0,.42,.35,MAE,.4,10); [s.cil(x,y,z,.33,.1,FER,.33,10) for z in(1.1,2.2)]; s.linha([(x-1.9,y-.05,h*.78),(x+1.9,y-.05,h*.84)],.1,MAE,6); V=[(x-1.7,y-.12,h*.78),(x+1.6,y-.12,h*.83),(x+1.35,y-.3,h*.5),(x+.7,y-.3,h*.56),(x+.35,y-.32,h*.38),(x-.4,y-.32,h*.52),(x-.9,y-.32,h*.34),(x-1.5,y-.25,h*.46)]; s.add(V,[(7,6,5,4,3,2,1,0)],VELR); [s.cil(x-1.7+q*.48,y-.05,h*.79-.34-(q%3)*.1,0,.34+(q%3)*.1,GLO,.06,5) for q in range(8)]; s.pedra(x,y,.35,(.5,.45,.16),PEDN,.05,1); s.fecha('mastro',y-.4,['c',x,y,.46])
    if k=='leme': s=Peca().cx(x,y,.5,.3,.3,1.0,MAD).cil(x,y-.22,1.25,.52,.1,MAE,.52,14,rx=math.pi/2).cil(x,y-.26,1.25,.38,.12,PRE,.38,14,rx=math.pi/2); [s.linha([(x-math.cos(a)*.72,y-.3,1.25-math.sin(a)*.72),(x+math.cos(a)*.72,y-.3,1.25+math.sin(a)*.72)],.05,MAE,5) for a in[q*math.pi/4 for q in range(4)]]; s.pedra(x,y-.34,1.25,(.12,.08,.12),OURO_,.02,1); s.fecha('leme',y-.3,['r',x-.5,y-.35,x+.5,y+.3])
    if k=='tocha': braseiro(x,y)
    if k=='rocha': rocha(x,y,rs(.35,.6))
    if k=='escora': s=Peca(); [s.cx(x+l*.7,y,.95,.18,.18,1.9,MAE) for l in(-1,1)]; s.cx(x,y,1.95,1.9,.22,.2,MAD).cil(x,y-.12,1.5,.08,.16,FOGO,.05,7).fecha('escora',y-.1,['c',x-.7,y,.14]); COL.append(['c',x+.7,y,.14]); BR.append((x,y,1.5,'l'))
    if k=='caixa': s=Peca(); caixote(s,x,y); caixote(s,x+.5,y+.1,.45); barril(s,x-.55,y); s.fecha('caixas',y-.25,['r',x-.8,y-.25,x+.75,y+.3])
    if k=='trilho': s=Peca().cx(x,y,.42,.9,.6,.5,FER).cx(x,y,.7,.7,.45,.12,OURO if 'OURO' in globals() else PALHA); [s.cil(x+a,y+b,.0,.12,.24,TRO,.12,8) for a in(-.3,.3) for b in(-.3,.3)]; s.fecha('vagao',y-.3,['r',x-.5,y-.35,x+.5,y+.35])
    if k=='teia': s=Peca(); [s.linha([(x,y,.04),(x+math.cos(a)*1.3,y+math.sin(a)*1.1,.04)],.018,LON_[1],4) for a in[q*.785 for q in range(8)]]; [s.linha([(x+math.cos(a)*r,y+math.sin(a)*r*.85,.04) for a in[q*.785 for q in range(9)]],.014,LON_[1],4) for r in(.45,.8,1.15)]; s.fecha('teia')
    if k=='ovo': s=Peca(); [s.pedra(x+a,y+b,.2,(.17,.17,.24),LON_[2],.04) for a,b in((-.25,0),(.22,.08),(0,-.2))]; s.fecha('ovos',y-.3,['c',x,y,.4])
    if k=='ossos': costelas(x,y-.6,.55) if random.random()<.4 else [Peca().pedra(x,y,.13,(.15,.17,.14),LON_[2],.04).linha([(x-.4,y-.2,.05),(x-.05,y-.32,.05)],.04,LON_[2]).linha([(x+.2,y+.1,.05),(x+.5,y+.24,.05)],.04,LON_[2]).fecha('ossos')]
    if k=='coluna': coluna(x,y,rs(1.6,2.6))
    if k=='vaso': s=Peca(); [s.cil(x+a,y+b,0,.1,.18,PALHA,.18,10).cil(x+a,y+b,.18,.18,.2,PALHA,.09,10) for a,b in((0,0),(.4,.12))]; s.fecha('vasos',y-.2,['r',x-.2,y-.2,x+.6,y+.3])
    if k=='junco': junco(x,y)
    if k=='tumulo': tumulo(x,y,0)
    if k=='vela': s=Peca(); [s.cil(x+a,y+b,0,.05,h,PAR,.045,8).cil(x+a,y+b,h,.035,.09,FOGO,0,6) for a,b,h in((0,0,.35),(.16,.05,.22),(-.12,.08,.28))]; s.fecha('velas',y-.1,['c',x,y,.15]); BR.append((x,y,.4,'l'))
    if k=='banco': Peca().cx(x,y,.25,1.4,.26,.06,MAD).cx(x,y-.14,.42,1.4,.06,.36,MAD).cx(x-.6,y,.14,.06,.24,.28,MAE).cx(x+.6,y,.14,.06,.24,.28,MAE).fecha('banco',y-.16,['r',x-.7,y-.16,x+.7,y+.14])
    if k=='bigorna': Peca().cil(x,y,0,.24,.44,TRO,.24,10).cx(x,y,.54,.62,.24,.16,FER).cx(x,y,.45,.3,.2,.1,FER).fecha('bigorna',y-.2,['c',x,y,.28])
    if k=='corrente': Peca().cx(x,y,.3,.9,.6,.6,PED).cx(x,y,.63,.74,.46,.06,FOGO).fecha('braseira',y-.3,['r',x-.45,y-.3,x+.45,y+.3]); BR.append((x,y,.7,'b'))
    if k=='estatua': Peca().cx(x,y,.3,1.0,.9,.6,PED).cil(x,y,.6,.36,1.5,PED2,.26,10).pedra(x,y,2.3,(.28,.28,.3),PED2,.06).cx(x,y-.38,1.4,.1,.1,1.6,FER).fecha('estatua',y-.45,['r',x-.5,y-.5,x+.5,y+.5])
    if k=='cristal': cristal(x,y,rs(.7,1.1),random.choice(CRIS))
    if k=='coral': coral(x,y,rs(.8,1.2),random.choice(COR))
    if k=='cogu': gcogu(x,y,rs(.7,1.1),random.choice(CHAP))
    if k=='flamula': c=[mat('fl%d'%i,v) for i,v in enumerate(TM['fl'])]; Peca().cx(x,y,.08,.5,.4,.16,PED if K!='arena' else MAE).cil(x,y,.1,.05,2.7,FER if K!='arena' else MAE,.045,7).cx(x,y-.02,2.62,.95,.07,.08,c[1]).cx(x,y-.05,1.9,.82,.04,1.36,c[0]).cx(x,y-.08,1.95,.3,.03,.42,c[1]).cx(x,y-.075,1.27,.82,.04,.1,c[1]).pedra(x,y,2.82,(.09,.09,.13),c[1],.02).fecha('flamula',y-.2,['c',x,y,.22])
    if k=='armas': s=Peca().cx(x,y+.05,.35,1.5,.3,.1,MAE).cx(x,y+.16,1.05,1.5,.1,.1,MAE); [s.cx(x+a,y+.1,.6,.1,.1,1.2,MAE) for a in(-.72,.72)]; [s.linha([(x+a,y-.02,.35),(x+a+.05,y+.12,1.75)],.03,MAD).pedra(x+a+.055,y+.12,1.86,(.07,.04,.2),FER,.02) for a in(-.5,-.17,.17,.5)]; s.fecha('armas',y-.15,['r',x-.78,y-.15,x+.78,y+.25])
    if k=='mesa': s=Peca().cx(x,y,.52,1.7,.8,.09,MAD); [s.cx(x+a*.72,y+b*.3,.25,.1,.1,.5,MAE) for a in(-1,1) for b in(-1,1)]; s.cil(x-.4,y,.56,.05,.2,OURO_,.06,8).cil(x+.35,y+.1,.56,.16,.03,PED2,.16,10).cx(x,y-.1,.58,.34,.24,.03,PAR); s.fecha('mesa',y-.4,['r',x-.85,y-.42,x+.85,y+.42])
    if k=='estante': s=Peca().cx(x,y,.95,1.4,.36,1.9,MAE); [s.cx(x,y-.12,z,1.24,.2,.44,ESC_) for z in(.45,.98,1.5)]; [s.cx(x-.54+j*.12,y-.17,z-.05+(j%3)*.015,.09,.16,.3+(j*7%4)*.03,LIV[(j*5+int(z*9))%4]) for z in(.45,.98,1.5) for j in range(10)]; s.fecha('estante',y-.2,['r',x-.7,y-.2,x+.7,y+.2])
    if k=='lua':   # lua crescente de prata num pedestal
        s=Peca().cil(x,y,0,.42,.26,PED2,.36,12).cil(x,y,.26,.2,.7,PED2,.16,10); pa=[(math.sin(a)*.5,1.55-math.cos(a)*.52) for a in[-2.7+k*.45 for k in range(13)]]; pb=[(math.sin(a)*.36+.0,1.72-math.cos(a)*.42) for a in[-2.55+k*.425 for k in range(13)]]; n_=13; [s.add([(x+u,y+o_,v) for u,v in pa+pb],[(i_,i_+1,n_+i_+1,n_+i_) if o_<0 else (i_,n_+i_,n_+i_+1,i_+1) for i_ in range(n_-1)],LUZL) for o_ in(-.09,.09)]; [s.add([(x+u,y-.09,v) for u,v in L_]+[(x+u,y+.09,v) for u,v in L_],[(i_,i_+1,n_+i_+1,n_+i_) for i_ in range(n_-1)],LUZL) for L_ in(pa,pb)]; s.pedra(x,y,1.86,(.11,.1,.13),LUZL,.03); s.fecha('lua',y-.3,['c',x,y,.4]); BR.append((x,y,1.4,'l'))
    if k=='sol':   # disco de sol dourado com raios
        s=Peca().cil(x,y,0,.42,.26,PED2,.36,12).cil(x,y,.26,.18,.8,OURO_,.14,10).cil(x,y,1.0,.05,.2,OURO_,.05,8); s.pedra(x,y,1.62,(.34,.09,.34),OURO_,.0); [s.linha([(x+math.sin(a)*.36,y,1.62+math.cos(a)*.36),(x+math.sin(a)*.62,y,1.62+math.cos(a)*.62)],.05,OURO_,5) for a in[k*.785 for k in range(8)]]; s.pedra(x,y-.07,1.62,(.18,.06,.18),FOGO,.0); s.fecha('sol',y-.3,['c',x,y,.4]); BR.append((x,y,1.5,'l'))
    if k=='estaca':   # estacas com caveira
        s=Peca(); [s.linha([(x+a,y+b,0),(x+a*1.5,y+b-.12,h)],.07,MAE,6) for a,b,h in((-.32,.05,1.25),(.0,-.05,1.7),(.34,.08,1.15))]; s.pedra(x,y-.18,1.78,(.17,.18,.18),LON_[2],.03); [s.pedra(x+q*.07,y-.34,1.8,(.045,.03,.05),ESC_,.0) for q in(-1,1)]; [s.linha([(x+q*.1,y-.2,1.86),(x+q*.32,y-.2,1.98),(x+q*.34,y-.2,2.18)],.045,LON_[2],5) for q in(-1,1)]; s.fecha('estaca',y-.2,['c',x,y,.35])
    if k=='tanque':   # tanque de vidro com alguém dormindo dentro da praga
        VDR=mat('vdr',(150,226,120)); VD2=mat('vd2',(96,176,72)); PLE=mat('ple',(150,160,150)); s=Peca().cil(x,y,0,.72,.3,FER,.66,16).cil(x,y,.3,.55,1.75,VDR,.55,16).cil(x,y,2.05,.66,.22,FER,.7,16).cil(x,y,2.27,.4,.14,FER,.2,10); [s.cx(x+math.cos(a)*.57,y+math.sin(a)*.57,1.18,.08,.08,1.8,FER) for a in(-2.4,-.74,.8,2.3)]; s.pedra(x,y-.5,1.62,(.15,.07,.17),PLE,0,2).pedra(x,y-.49,1.15,(.2,.08,.32),PLE,0,2); [s.linha([(x+l*.18,y-.52,1.35),(x+l*.24,y-.54,1.0)],.05,PLE,5).linha([(x+l*.09,y-.52,.9),(x+l*.1,y-.53,.5)],.06,PLE,5) for l in(-1,1)]; [s.pedra(x+a,y-.555,b,(.045,.02,.045),VD2,0,1) for a,b in((-.32,.8),(.3,1.5),(.34,.6),(-.28,1.75))]; s.linha([(x+.6,y+.1,2.2),(x+.95,y+.1,2.0),(x+1.0,y+.1,.1)],.07,VD2,6); s.fecha('tanque',y-.66,['c',x,y,.72]); BR.append((x,y,1.2,'l'))
    if k=='mesa_op':   # mesa de operação, com lençol manchado, correias e bandeja
        LEN=mat('len',(206,204,190)); MNV=mat('mnv',(110,170,70)); s=Peca().cx(x,y,.55,2.1,.95,.12,FER); [s.cx(x+a*.9,y+b*.38,.27,.1,.1,.54,FER) for a in(-1,1) for b in(-1,1)]; s.cx(x-.05,y,.65,1.8,.8,.08,LEN).pedra(x-.15,y+.02,.78,(.62,.24,.16),LEN,.03,2).pedra(x+.72,y+.02,.8,(.17,.17,.14),LEN,.02,2); [s.cx(x+a,y,.8,.08,.98,.1,MAE) for a in(-.5,.12)]; s.pedra(x-.3,y-.36,.72,(.2,.09,.05),MNV,.02,1).pedra(x+.35,y-.39,.7,(.12,.06,.05),MNV,.02,1); s.cx(x-1.45,y-.1,.5,.6,.5,.06,FER).cx(x-1.45,y-.1,.25,.08,.08,.5,FER); [s.cx(x-1.62+q*.14,y-.12,.56,.04,.3,.03,PED2) for q in range(4)]; s.fecha('mesa_op',y-.5,['r',x-1.75,y-.5,x+1.05,y+.5])
    if k=='ganchos':   # trave com ganchos e peças prontas
        CRN=[mat('crn%d'%i,c) for i,c in enumerate(((170,150,146),(146,160,150),(132,142,166)))]; s=Peca(); [s.cx(x+a,y,1.15,.13,.13,2.3,MAE) for a in(-1.15,1.15)]; s.cx(x,y,2.3,2.5,.14,.14,MAE); [s.cil(x+a,y,1.75,.02,.5,FER,.02,5).cil(x+a,y,1.0,.13,.75,CRN[j%3],.09,8).pedra(x+a,y-.02,.95,(.1,.1,.12),CRN[j%3],.02,1) for j,a in enumerate((-.7,0,.7))]; s.fecha('ganchos',y-.15,['r',x-1.25,y-.15,x+1.25,y+.15])
    if k=='pele_': Peca().pedra(x,y,.03,(.75,.5,.05),LON_[2],.12,3).pedra(x,y-.5,.06,(.2,.17,.1),LON_[2],.04,2).pedra(x-.6,y+.3,.03,(.3,.16,.05),LON_[2],.08,2).pedra(x+.6,y+.3,.03,(.3,.16,.05),LON_[2],.08,2).pedra(x-.55,y-.3,.03,(.28,.15,.05),LON_[2],.08,2).pedra(x+.55,y-.3,.03,(.28,.15,.05),LON_[2],.08,2).fecha('pele')
    if k=='mesao':   # mesa comprida do banquete com canecas, pratos e velas
        s=Peca().cx(x,y,.6,1.5,3.8,.12,MAD); [s.cx(x+a*.55,y+b*1.5,.28,.16,.16,.56,MAE) for a in(-1,1) for b in(-1,0,1)]; [s.cx(x+a*1.12,y,.32,.36,3.6,.1,MAD).cx(x+a*1.12,y-1.4,.15,.3,.16,.3,MAE).cx(x+a*1.12,y+1.4,.15,.3,.16,.3,MAE) for a in(-1,1)]; [s.cil(x+a*.45,y+b,.66,.1,.22,MAE if (b*10)%3 else OURO_,.1,8) for a in(-1,1) for b in(-1.4,-.5,.5,1.3)]; [s.cil(x,y+b,.66,.3,.05,PED2,.3,12).pedra(x,y+b,.78,(.2,.17,.12),MAE,.03,2) for b in(-1,.9)]; s.cil(x,y,.66,.05,.3,PAR,.05,7).cil(x,y,.96,.04,.1,FOGO,0,6); s.fecha('mesao',y-1.95,['r',x-1.3,y-1.95,x+1.3,y+1.95]); BR.append((x,y,1.0,'l'))
    if k=='urso_e':   # urso de pedra sentado
        s=Peca().cx(x,y,.22,1.7,1.4,.44,PED2).pedra(x,y,1.25,(.62,.55,.85),PED,.04,3).pedra(x,y-.1,2.35,(.44,.42,.4),PED,.04,3).pedra(x,y-.52,2.26,(.2,.24,.17),PED,.03,2); [s.pedra(x+l*.3,y+.02,2.72,(.13,.1,.14),PED,.02,1).linha([(x+l*.45,y-.15,1.65),(x+l*.55,y-.55,1.15),(x+l*.28,y-.72,.75)],.17,PED,7).pedra(x+l*.34,y-.55,.52,(.24,.3,.16),PED,.03,2).pedra(x+l*.15,y-.5,2.42,(.05,.05,.05),CRIS[1],0,1) for l in(-1,1)]; s.fecha('urso',y-.75,['r',x-.85,y-.72,x+.85,y+.7])
    if k=='lareira': s=Peca().cx(x,y,.2,2.6,1.1,.4,PED).cx(x,y,.38,2.2,.7,.1,MAE); [s.linha([(x+a-.3,y-.15,.45),(x+a+.3,y+.15,.55)],.1,MAE,6) for a in(-.6,0,.6)]; [s.cil(x+a,y,.45,.22,.7+.2*(j%2),FOGO,0,7) for j,a in enumerate((-.7,-.25,.25,.7))]; s.fecha('lareira',y-.55,['r',x-1.3,y-.55,x+1.3,y+.55]); BR.append((x,y,.9,'b'))
    if k=='jaula': s=Peca().cx(x,y,.08,2.4,1.8,.16,MAE).cx(x,y,2.0,2.4,1.8,.14,MAE); [s.cil(x+a,y+b,.1,.05,1.9,FER,.05,6) for a in(-1.1,-.66,-.22,.22,.66,1.1) for b in(-.8,.8)]; [s.cil(x+a,y+b,.1,.05,1.9,FER,.05,6) for a in(-1.1,1.1) for b in(-.3,.3)]; s.fecha('jaula',y-.85,['r',x-1.2,y-.88,x+1.2,y+.88])
    if k=='ovo_s':   # ovos de serpe do tamanho de um homem, num punhado de galhos e ossos
        OVS=[mat('ovs%d'%i,c) for i,c in enumerate(((226,232,242),(196,210,230),(150,172,214)))]; s=Peca(); [s.linha([(x+math.cos(a)*.85,y+math.sin(a)*.68,.08+.1*(q%3)),(x+math.cos(a+.6)*.9,y+math.sin(a+.6)*.7,.16+.08*(q%2))],.06,LON_[2] if q%4==0 else (MAE if q%2 else MAD),5) for q,a in enumerate(i*math.tau/16 for i in range(16))]
        for i,(a,b,e) in enumerate(((-.32,.1,.85),(.3,.16,.95),(.0,-.26,.75))): s.pedra(x+a,y+b,.55*e,(.34*e,.34*e,.5*e),OVS[i%2],.02,3); [s.pedra(x+a+math.sin(q*2.1)*.24*e,y+b-.26*e,.42*e+.14*q*e,(.06,.04,.06),OVS[2],0,1) for q in range(3)]
        s.fecha('ovos',y-.7,['c',x,y,.86])
    if k=='costelao': costelas(x,y-1.2,rs(1.2,1.5))
    if k=='cranio_s':   # crânio de serpe antiga encostado na parede
        s=Peca().pedra(x,y+.3,.75,(.95,.8,.7),LON_[2],.03,3).pedra(x,y-.75,.45,(.52,.95,.34),LON_[2],.03,3); [s.pedra(x+l*.42,y-.42,.85,(.24,.2,.2),ESC_,0,2).pedra(x+l*.42,y-.58,.86,(.09,.07,.09),CRIS[1],0,1).pedra(x+l*.17,y-1.62,.62,(.07,.07,.08),ESC_,0,1).linha([(x+l*.6,y+.55,1.15),(x+l*1.15,y+.9,1.75),(x+l*1.35,y+.75,2.5)],.13,LON_[2],6) for l in(-1,1)]; [s.cil(x+a,y+b,.0,.02,.34,LON_[2],.07,5) for a,b in((-.36,-1.3),(.36,-1.3),(-.42,-.95),(.42,-.95),(-.16,-1.6),(.16,-1.6))]; s.fecha('cranio',y-1.65,['r',x-.95,y-1.6,x+.95,y+.95]); BR.append((x,y-.5,.9,'l'))
    if k=='sarcofago':   # túmulo de pedra com a figura deitada
        MRV=mat('mrvd',(196,202,224)); MR2=mat('mrvd2',(150,156,186)); s=Peca().cx(x,y,.12,1.35,2.5,.24,PED2).cx(x,y,.5,1.05,2.15,.55,MR2).cx(x,y,.83,1.25,2.35,.14,MRV); [s.cx(x+l*.54,y+q*.7,.5,.05,.3,.34,OURO_) for l in(-1,1) for q in(-1,0,1)]; s.cx(x,y-1.1,.5,.4,.05,.34,OURO_); s.pedra(x,y+.72,1.02,(.17,.19,.14),MRV,0,2).linha([(x,y+.42,.94),(x,y+.0,.94)],.23,MRV,8).linha([(x,y+.05,.92),(x,y-.95,.92)],.19,MRV,8).linha([(x-.2,y-.98,.93),(x+.2,y-.98,.93)],.09,MRV,6).cx(x,y+.8,.93,.55,.34,.08,LIV[1]).linha([(x-.2,y+.3,1.08),(x,y+.08,1.14),(x+.2,y+.3,1.08)],.06,MRV,5).cil(x,y+.93,1.02,.19,.05,OURO_,.19,8,rx=math.pi/2); s.fecha('sarcofago',y-1.2,['r',x-.7,y-1.22,x+.7,y+1.22])
    if k=='espelho':   # espelho de corpo inteiro, rachado
        ESP=mat('espv',(176,212,244)); ES2=mat('espv2',(226,242,255)); s=Peca().cx(x,y,.08,1.1,.5,.16,OURO_); ov=lambda a,b,y0,y1,m:s.add([(x+a*math.sin(q*.3927),yy,1.38+b*math.cos(q*.3927)) for yy in(y0,y1) for q in range(16)],[tuple(range(16)),tuple(range(31,15,-1))]+[(q,q+16,(q+1)%16+16,(q+1)%16) for q in range(16)],m); ov(.62,1.18,y-.08,y+.08,OURO_); ov(.49,1.03,y-.13,y-.06,ESP); RCH=mat('rch',(96,128,176)); s.linha([(x+.44,y-.15,1.7),(x+.2,y-.15,1.5),(x+.24,y-.15,1.2),(x-.02,y-.15,.95),(x+.04,y-.15,.62),(x-.12,y-.15,.42)],.016,RCH,4).linha([(x+.2,y-.15,1.5),(x-.06,y-.15,1.46),(x-.14,y-.15,1.24)],.014,RCH,4).linha([(x-.28,y-.15,1.3),(x+.1,y-.15,2.0)],.05,ES2,4).pedra(x,y,2.6,(.16,.1,.14),OURO_,0,1); s.fecha('espelho',y-.26,['r',x-.6,y-.26,x+.6,y+.24])
    if k=='estatua_r':   # estátua de marmóre sem rosto, com espada
        MRV=mat('mrvd',(196,202,224)); MR2=mat('mrvd2',(150,156,186)); s=Peca().cx(x,y,.26,1.05,.95,.52,PED2).cil(x,y,.52,.42,1.35,MR2,.24,12).pedra(x,y,1.95,(.36,.24,.32),MRV,.02,2).pedra(x,y,2.42,(.18,.18,.22),MRV,.0,2).cil(x,y,2.5,.2,.1,OURO_,.22,8); [s.linha([(x+l*.32,y,2.08),(x+l*.4,y-.25,1.75),(x+l*.06,y-.42,1.6)],.09,MRV,6) for l in(-1,1)]; s.cx(x,y-.46,1.12,.12,.06,1.15,FER).cx(x,y-.46,1.66,.42,.08,.07,OURO_); s.fecha('marmore',y-.5,['r',x-.55,y-.5,x+.55,y+.5])
    if k=='lustre':   # lustre caído, ainda aceso
        s=Peca(); [s.cil(x,y,z,r_,.07,OURO_,r_,16) for z,r_ in((.18,1.05),(.6,.6))]; s.cil(x,y,.05,.09,1.3,OURO_,.05,8); [s.linha([(x+math.cos(a)*1.0,y+math.sin(a)*.95,.24),(x,y,1.25)],.03,OURO_,4).cil(x+math.cos(a)*1.02,y+math.sin(a)*.97,.24,.05,.2,PAR,.05,6).cil(x+math.cos(a)*1.02,y+math.sin(a)*.97,.44,.04,.12,LUZL,0,6) for a in[i*math.tau/8 for i in range(8)]]; [s.pedra(x+math.cos(a)*.62,y+math.sin(a)*.6,.45,(.05,.05,.11),GLO,0,1) for a in[i*math.tau/9 for i in range(9)]]; s.fecha('lustre',y-1.05,['c',x,y,1.1]); BR.append((x,y,.9,'l'))
    if k=='trono_d':   # dois tronos: o dela aceso, o dele vazio
        for a,mt in((-1.25,LIV[1]),(1.25,MAE)): s=Peca().cx(x+a,y,.14,1.7,1.5,.28,PED2).cx(x+a,y,.62,1.05,.95,.7,OURO_).cx(x+a,y-.05,1.0,.85,.85,.1,mt).cx(x+a,y+.45,1.9,1.05,.18,2.0,OURO_).cx(x+a,y+.34,1.8,.78,.06,1.5,mt); [s.cx(x+a+l*.5,y-.02,1.2,.16,.95,.14,OURO_).cil(x+a+l*.46,y+.45,2.9,.1,.5,OURO_,0,6) for l in(-1,1)]; s.pedra(x+a,y+.45,3.15,(.2,.09,.26),LUZL if a<0 else FER,0,2).fecha('trono',y-.76,['r',x+a-.86,y-.76,x+a+.86,y+.76])
    if k=='elmos':   # elmos e escudos de quem disse sim, empilhados
        s=Peca(); [s.pedra(x+a,y+b,z,(.2,.2,.21),(FER,PED2)[q%2],.02,2).cx(x+a,y+b-.18,z-.01,.22,.05,.04,ESC_) for q,(a,b,z) in enumerate(((-.36,.05,.2),(.06,-.1,.2),(.42,.1,.2),(-.14,.12,.52),(.24,.06,.52),(.04,.06,.82)))]; s.cil(x+.62,y+.12,.36,.33,.07,FER,.33,14,rx=1.25).cil(x+.62,y+.08,.37,.26,.07,LIV[0],.26,14,rx=1.25).pedra(x+.04,y+.08,1.02,(.18,.16,.05),PEDN,.02,1).pedra(x-.4,y-.02,.4,(.16,.14,.05),PEDN,.02,1); s.fecha('elmos',y-.3,['r',x-.6,y-.32,x+.85,y+.36])
    if k=='juras':   # placa de pedra com uma jura gravada
        MRV=mat('mrvd',(196,202,224)); s=Peca().cx(x,y,.12,1.3,.7,.24,PED2).cx(x,y+.05,.95,1.0,.26,1.5,MRV).pedra(x,y+.05,1.7,(.5,.15,.22),MRV,.02,2); [s.cx(x+rs(-.05,.05),y-.095,.55+.2*q,rs(.5,.74),.02,.055,ESC_) for q in range(5)]; s.pedra(x,y-.1,1.66,(.13,.05,.13),OURO_,0,2).pedra(x+.2,y+.03,1.9,(.3,.13,.06),PEDN,.03,1); s.fecha('juras',y-.35,['r',x-.62,y-.36,x+.62,y+.32])
    if k=='grade':   # portão levadiço meio aberto entre dois pilares
        for l in(-1,1): Peca().cx(x+l*1.9,y,1.5,.7,.7,3.0,PED).cx(x+l*1.9,y,3.1,.86,.86,.24,PED2).pedra(x+l*1.9,y,3.24,(.4,.38,.08),PEDN,.03,1).fecha('pilar',y-.36,['r',x+l*1.9-.36,y-.38,x+l*1.9+.36,y+.36])
        s=Peca().cx(x,y,3.05,3.2,.4,.36,FER); [s.cil(x-1.35+q*.45,y,.1,.065,2.95,FER,.065,6) for q in range(7)]; [s.cx(x,y,z,3.0,.1,.1,FER) for z in(.75,1.5,2.25)]; s.fecha('levadica',y-.2)
    if k=='balista':   # balista de muralha com dardo de gelo
        l=1 if x<bx_(x,y) else -1; s=Peca().cx(x,y,.2,1.1,1.0,.16,MAE); [s.linha([(x+a*.45,y+b*.4,.1),(x,y,.8)],.07,MAD,6) for a in(-1,1) for b in(-1,1)]; s.linha([(x-l*.8,y,.86),(x+l*.95,y,1.08)],.1,MAD,6).linha([(x+l*.1,y-1.0,.98),(x+l*.62,y-.45,1.04),(x+l*.7,y,1.04),(x+l*.62,y+.45,1.04),(x+l*.1,y+1.0,.98)],.07,FER,6).linha([(x+l*.1,y-1.0,.98),(x-l*.4,y,.95),(x+l*.1,y+1.0,.98)],.02,PAR,4).linha([(x-l*.4,y,1.0),(x+l*1.0,y,1.18)],.05,GLO,5); s.pedra(x+l*1.12,y,1.2,(.16,.08,.08),PEDN,0,1); s.fecha('balista',y-.75,['r',x-.8,y-.7,x+.8,y+.7])
    if k=='brasao':   # estandarte enorme do Cavaleiro sem Nome: o escudo sem brasão
        s=Peca().cx(x,y,.12,1.2,.8,.24,PED2); [s.cil(x+a,y,.2,.08,3.4,FER,.07,7) for a in(-1.0,1.0)]; s.cx(x,y,3.55,2.5,.12,.14,OURO_); c=mat('fl0',TM['fl'][0]); V=[(x-.95,y-.08,3.5),(x+.95,y-.08,3.5),(x+.95,y-.08,1.0),(x+.45,y-.08,1.3),(x,y-.08,.75),(x-.45,y-.08,1.3),(x-.95,y-.08,1.0)]; s.add(V,[tuple(range(6,-1,-1))],c); s.add([(x+a,y-.14,z) for a,z in((-.42,2.95),(.42,2.95),(.42,2.2),(.24,1.82),(0,1.6),(-.24,1.82),(-.42,2.2))],[(6,5,4,3,2,1,0)],FER).cx(x,y-.18,2.5,.09,.03,1.1,OURO_).cx(x,y-.18,2.62,.8,.03,.09,OURO_); s.fecha('brasao',y-.42,['r',x-1.1,y-.4,x+1.1,y+.4])
    if k in('cortina','bandeiraV','estolaR'):   # pano comprido pendurado num varal de ferro
        c0,c1=dict(cortina=((38,122,136),(96,196,200)),bandeiraV=((140,40,50),(222,180,96)),estolaR=((236,238,248),(232,182,92)))[k]; a_,b_=mat('ct0'+k,c0),mat('ct1'+k,c1); s=Peca().cx(x,y,.1,1.7,.5,.2,PED); [s.cil(x+a,y,.1,.06,3.2,FER,.06,7) for a in(-.8,.8)]; s.cx(x,y,3.28,1.9,.1,.1,OURO_)
        for q in range(6): xx=x-.7+q*.28; s.cx(xx,y-.03-(q%2)*.07,2.05-.09*(q*5%4),.27,.05,2.3+.18*(q*5%4)*.0,a_ if q%2 else b_ if q==2 and k!='cortina' else a_)
        s.cx(x,y-.12,2.6,1.6,.03,.12,b_).cx(x,y-.12,1.2,1.6,.03,.1,b_); k=='estolaR' and s.cx(x,y-.13,1.95,.16,.03,.8,b_).cx(x,y-.13,2.05,.6,.03,.16,b_); s.fecha('cortina',y-.25,['r',x-.85,y-.28,x+.85,y+.26])
    if k=='espadao':   # espadão de pedra fincado, do tamanho de uma torre
        LAM=mat('lamE',(176,190,222)); LA2=mat('lamE2',(120,134,176)); s=Peca().pedra(x,y,.2,(.8,.7,.3),PED,.12,2); V=[(x-.34,y,.2),(x,y-.16,.2),(x+.34,y,.2),(x,y+.16,.2),(x-.36,y,2.7),(x,y-.17,2.7),(x+.36,y,2.7),(x,y+.17,2.7)]; s.add(V,[(0,1,5,4),(2,3,7,6)],LAM).add(V,[(1,2,6,5),(3,0,4,7),(4,5,6,7)],LA2); s.cx(x,y,2.8,1.5,.3,.22,OURO_).cil(x,y,2.9,.11,.85,ESC_,.1,8).pedra(x,y,3.85,(.19,.19,.19),OURO_,0,2).pedra(x,y-.2,2.82,(.13,.08,.13),GLO,0,1); s.fecha('espadao',y-.5,['c',x,y,.62])
    if k=='carretel':   # carretel de linha do Costureiro, com a agulha espetada
        LIN=mat('linh',(186,58,72)); s=Peca().cil(x,y,0,.75,.16,MAD,.75,16).cil(x,y,.16,.52,1.0,LIN,.52,16).cil(x,y,1.16,.75,.16,MAD,.75,16); [s.cil(x,y,.24+.2*q,.55,.07,mat('linh2',(142,36,54)),.55,16) for q in range(5)]; s.linha([(x+.5,y-.3,.2),(x+.2,y-.1,1.5),(x-.2,y+.15,2.7)],.05,PED2,6).pedra(x-.22,y+.16,2.78,(.09,.05,.16),PED2,0,1); s.fecha('carretel',y-.72,['c',x,y,.76])
    if k=='beliche':   # beliche da guarnição, com manta e gelo
        MNT=mat('mntB',(132,44,54)); s=Peca(); [s.cx(x+a*.98,y+b*.44,1.0,.12,.12,2.0,MAE) for a in(-1,1) for b in(-1,1)]
        for z in(.5,1.5): s.cx(x,y,z,2.0,.9,.12,MAD).cx(x+.2,y,z+.12,1.45,.86,.14,MNT).cx(x-.72,y,z+.13,.42,.7,.16,PAR)
        [s.cil(x-.8+q*.4,y-.46,1.42-.22-(q%3)*.05,0,.22+(q%3)*.05,GLO,.045,5) for q in range(5)]; s.fecha('beliche',y-.48,['r',x-1.05,y-.5,x+1.05,y+.5])
    if k=='leitoE':   # leito de enfermaria com alguém congelado de leve
        COB=mat('cobE',(190,56,70)); PLE=mat('pleE',(170,192,226)); s=Peca().cx(x,y,.42,.95,2.0,.14,FER).cx(x,y,.55,.86,1.9,.16,PAR).cx(x,y-.25,.68,.9,1.35,.12,COB).pedra(x,y-.2,.78,(.28,.6,.12),COB,.02,2).cx(x,y+.72,.68,.6,.4,.12,PEDN).pedra(x,y+.66,.86,(.15,.17,.13),PLE,0,2); [s.cil(x+a*.42,y+b*.9,.0,.05,1.0 if b<0 else 1.35,FER,.05,7) for a in(-1,1) for b in(-1,1)]; s.cx(x,y+.92,1.25,.9,.06,.08,FER).cx(x,y-.92,.9,.9,.06,.08,FER); [s.pedra(x+a,y+b,.86,(.13,.12,.16),GLO,.02,1) for a,b in((-.34,-.6),(.36,.1),(-.3,.3))]; s.fecha('leito',y-.95,['r',x-.5,y-.98,x+.5,y+.98])
    if k=='dormente':   # bloco de gelo em pé com alguém dormindo dentro
        GL2=mat('gel2',(196,230,252)); PLE=mat('pleE',(170,192,226)); RP=random.choice([mat('rpD%d'%q,c) for q,c in enumerate(((96,110,160),(150,96,88),(96,132,120)))]); s=Peca().cx(x,y,.14,1.3,1.0,.28,PED2).cx(x,y+.1,1.35,1.12,.6,2.2,GLO).pedra(x-.3,y+.1,2.5,(.3,.28,.34),GL2,.05,1).pedra(x+.28,y+.12,2.42,(.32,.28,.26),GLO,.05,1); s.pedra(x,y-.22,1.95,(.17,.09,.2),PLE,0,2).pedra(x,y-.22,1.35,(.26,.09,.42),RP,0,2).cx(x,y-.24,.75,.3,.1,.6,RP); [s.linha([(x+l*.24,y-.25,1.62),(x+l*.12,y-.32,1.32)],.06,RP,5) for l in(-1,1)]; s.linha([(x-.5,y-.22,2.3),(x-.3,y-.22,1.9)],.03,GL2,4).linha([(x+.5,y-.22,1.0),(x+.38,y-.22,.6)],.03,GL2,4); s.fecha('dormente',y-.5,['r',x-.66,y-.52,x+.66,y+.5])
    if k=='ajoelha':   # gente ajoelhada de costas para a entrada, de manto, coberta de neve, com uma vela na frente
        G_=random.choice([mat('mj%d'%q,c) for q,c in enumerate(((96,110,160),(120,92,110),(88,122,136),(132,116,104)))]); PLE=mat('pleE',(170,192,226)); s=Peca()
        [s.pedra(x+l*.17,y-.46,.1,(.11,.2,.1),MAE,.01,1) for l in(-1,1)]; s.cil(x,y-.12,.0,.46,.3,G_,.4,12).pedra(x,y-.1,.34,(.36,.4,.16),G_,.02,2).cil(x,y+.06,.34,.33,.55,G_,.24,10).pedra(x,y+.1,.92,(.31,.2,.15),G_,.02,2); s.pedra(x,y+.24,1.16,(.17,.19,.18),G_,.0,2).pedra(x,y+.36,1.12,(.1,.1,.12),PLE,.0,1); [s.linha([(x+l*.28,y+.12,.94),(x+l*.32,y+.42,.74),(x+l*.05,y+.6,.95)],.075,G_,6) for l in(-1,1)]
        s.pedra(x,y+.02,1.02,(.29,.16,.05),PEDN,.02,1).pedra(x,y+.24,1.33,(.13,.14,.04),PEDN,.02,1).pedra(x,y-.42,.24,(.26,.12,.05),PEDN,.02,1); [s.cil(x+a,y-.52,.0,.02,.16,GLO,.05,5) for a in(-.3,.3)]; s.cil(x+.02,y+.72,.0,.05,.42,PAR,.045,7).cil(x+.02,y+.72,.42,.035,.1,FOGO,0,6); s.fecha('ajoelha',y-.5,['c',x,y,.42])
    if k=='portaE':   # a porta preta do topo: duas folhas de ferro com a lua partida
        for l in(-1,1): Peca().cx(x+l*2.7,y,1.9,.95,.95,3.8,PED).cx(x+l*2.7,y,3.9,1.15,1.15,.26,PED2).cil(x+l*2.7,y,4.0,.3,.9,GLO,.02,6).fecha('pilarE',y-.5,['r',x+l*2.7-.5,y-.52,x+l*2.7+.5,y+.5])
        s=Peca().cx(x,y+.1,4.0,4.6,.6,.5,PED); [s.cx(x+l*1.1,y+.05,1.9,2.14,.22,3.6,ESC_) for l in(-1,1)]; [s.cx(x+l*1.1,y-.08,z,2.0,.08,.12,FER) for l in(-1,1) for z in(.5,1.6,2.7)]; [s.cx(x+l*q,y-.09,1.9,.09,.08,3.5,FER) for l in(-1,1) for q in(.12,1.1,2.05)]; pa=[(math.sin(a)*.95,1.95-math.cos(a)*.95) for a in[-2.7+q*.45 for q in range(13)]]; pb=[(math.sin(a)*.68,2.1-math.cos(a)*.74) for a in[-2.6+q*.433 for q in range(13)]]; s.add([(x+u,y-.16,v) for u,v in pa+pb],[(q,q+1,14+q,13+q) for q in range(12)],LUZL); s.fecha('portaE',y-.1,['r',x-2.2,y-.12,x+2.2,y+.4]); BR.append((x,y-.4,1.8,'b2'))
    if k=='tronoG':   # o trono: grande demais para qualquer homem
        s=Peca(); [s.cx(x,y-.5*q,.16+.0*q-.0,6.4-1.1*(2-q),2.6,.32+.36*(2-q),(PED,PED2,PED)[q]) for q in range(3)]
        s.cx(x,y+.3,1.9,2.3,1.9,1.2,PED2).cx(x,y-.1,2.55,1.9,1.4,.14,LIV[1]).cx(x,y+1.1,3.9,2.5,.5,4.0,PED2).cx(x,y+.82,3.7,1.8,.1,2.9,LIV[1]); [s.cx(x+l*1.25,y+.1,2.9,.42,1.7,1.0,PED).pedra(x+l*1.25,y-.72,3.5,(.28,.28,.28),GLO,0,1) for l in(-1,1)]
        LAM=mat('lamE',(176,190,222)); [s.add([(x+a-.16,y+1.1,5.4),(x+a+.16,y+1.1,5.4),(x+a*1.5+.13,y+1.15,5.4+h_*.8),(x+a*1.6,y+1.15,5.4+h_),(x+a*1.5-.13,y+1.15,5.4+h_*.8)],[(0,1,2,3,4)],LAM) for a,h_ in((-1.0,1.1),(-.5,1.8),(0,2.6),(.5,1.8),(1.0,1.1))]; s.pedra(x,y+.78,4.6,(.34,.1,.4),LUZL,0,2); s.fecha('tronoG',y-1.6,['r',x-3.0,y-1.75,x+3.0,y+1.5]); BR.append((x,y-.8,3.2,'b2'))
    if k=='fogoA':   # braseiro com um pedaço de aurora no lugar do fogo
        AU=[mat('aur%d'%q,c) for q,c in enumerate(((64,214,150),(170,96,226)))]; s=Peca().cil(x,y,0,.36,.24,PED2,.28,10).cil(x,y,.24,.14,.7,FER,.14,8).cil(x,y,.94,.24,.26,FER,.46,12); [s.linha([(x+a,y+b,1.15),(x+a*1.6,y+b,1.55),(x+a*.6,y+b,1.95+.2*(q%2))],.1,AU[q%2],5) for q,(a,b) in enumerate(((-.2,0),(.0,-.1),(.2,.02),(.05,.14)))]; s.fecha('fogoA',y-.35,['c',x,y,.42]); BR.append((x,y,1.4,'b2'))
    if k=='neve': s=Peca(); s.pedra(x,y,.05,(.7,.5,.16),PAR,.1); s.fecha('neve')
OC=[]; bx,by,bw,bh=SALAS[NC]; ALTY=by+bh*(.7 if not any(q[0]=='r' and q[1:5]==tuple(SALAS[NC]) for q in AD) else .6)
if RACA and K!='arena': OC+=[(bx+a,ALTY+b) for a in(-1.6,0,1.6) for b in(-1,.6)]
CSE={'estatua':(PED2,'pal'),'estatua_r':(None,'pal3')}
def enf2(k,x,y):   # desenho novo dos enfeites mais pobres
    if k=='trilho': M4.vagao(x,y)
    if k=='escora': M4.escora(x,y)
    if k=='flamula': M4.estand(x,y,FL2[0],FL2[1])
    if k in('estatua','estatua_r'):
        b=TM['w'] if k=='estatua' else (196,202,224); b=tuple(int(v*.55+w*.45) for v,w in zip(b,(214,212,220))); s=Peca(); m=matr('mr_p%d'%len(TM['p']),[tuple(int(v*q) for v in b) for q in(.74,.84,.94)],1.4); M4.pedestal(s,x,y,1.0,.55,m,OURO_); M4.corpo(s,'pal' if (int(abs(x*3+y))%2) else 'pal3',x,y,.53,.8,[b,b,b],luz=LUZL); [s.pedra(x+rs(-.5,.5),y-.48,.04,(.08,.06,.05),m,.3,1) for _ in range(3)]; s.fecha('estatua',y-.45)
    if k=='mesa':
        s=Peca(); [s.cx(x,y-.3+q*.2,.55,1.7,.19,.08,MAD) for q in range(4)]; s.cx(x,y,.47,1.5,.6,.08,MAE); [s.cx(x+a*.68,y+b*.28,.25,.12,.12,.5,MAE) for a in(-1,1) for b in(-1,1)]; s.cil(x-.55,y+.1,.59,.05,.22,VELW,.045,8).cil(x-.55,y+.1,.81,.1,.14,FOGO,0,6).cil(x-.55,y+.1,.585,.1,.02,FER,.1,10).cx(x+.05,y-.02,.6,.5,.34,.02,PAR,rz=.12).cx(x+.0,y-.04,.615,.3,.02,.005,ESC_,rz=.12).cx(x+.04,y+.05,.615,.3,.02,.005,ESC_,rz=.12).cil(x+.5,y+.1,.59,.07,.16,OURO_,.09,9).cil(x+.55,y-.18,.59,.13,.02,PED2,.13,12).pedra(x+.55,y-.18,.65,(.09,.08,.05),LIV[0],.05,2).cx(x-.25,y+.22,.63,.24,.18,.08,LIV[1],rz=-.2).cx(x-.24,y+.22,.7,.22,.17,.07,LIV[3],rz=.1); s.fecha('mesa',y-.4)
    if k=='banco': s=Peca(); [s.cx(x,y-.09+q*.13,.27,1.4,.12,.06,MAD) for q in range(2)]; [s.cx(x,y+.12,.42+q*.15,1.4,.05,.13,MAD) for q in range(2)]; [s.cx(x+l*.62,y,.14,.1,.28,.28,MAE).cx(x+l*.66,y+.12,.42,.08,.09,.7,MAE).pedra(x+l*.66,y+.12,.8,(.06,.06,.07),MAE,0,2) for l in(-1,1)]; s.fecha('banco',y-.16)
    if k=='vaso':
        s=Peca(); m=(M4.TIJ,LIV[1],PALHA)
        for q,(a,b,e) in enumerate(((0,0,1),(.4,.12,.8))): c_=m[(q+int(abs(x)))%3]; s.cil(x+a,y+b,0,.1*e,.16*e,c_,.19*e,12).cil(x+a,y+b,.16*e,.19*e,.2*e,c_,.1*e,12).cil(x+a,y+b,.36*e,.08*e,.08*e,c_,.13*e,12).cil(x+a,y+b,.2*e,.195*e,.04*e,OURO_,.185*e,12)
        [s.add([(x+.7+q*.1,y-.1,.0),(x+.82+q*.1,y-.08,.0),(x+.76+q*.1,y-.06,.08)],[(0,1,2)],m[0]) for q in range(2)]; s.fecha('vasos',y-.2)
    if k=='corrente':   # braseira de ferreiro com brasas
        s=Peca(); [s.cx(x-.36+q*.24+(z%2)*.1,y-.24,.12+z*.17,.23,.14,.16,PED if (q+z)%3 else PED2) for q in range(4) for z in range(3)]; s.cx(x,y+.03,.28,.9,.5,.56,PED).cx(x,y,.57,1.04,.76,.09,FER).cx(x,y,.6,.8,.52,.06,M4.CARV); [s.pedra(x+rs(-.34,.34),y+rs(-.2,.2),.64,(.08,.08,.05),M4.BRASA if q%3 else M4.CARV,.2,1) for q in range(18)]; M4.chama(s,x-.12,y,.62,.16,.36,5); M4.chama(s,x+.18,y-.05,.62,.12,.26,5); s.fecha('braseira',y-.3)
    if k=='bigorna': s=Peca().cil(x,y,0,.27,.4,TRO,.25,12).cil(x,y,.06,.28,.05,FER,.28,12).cx(x,y,.44,.34,.24,.08,FER).cx(x,y,.52,.22,.17,.1,FER).cx(x,y,.63,.56,.25,.13,FER).cil(x+.27,y,.64,.1,.26,FER,.01,8,ry=math.pi/2).linha([(x-.1,y-.06,.72),(x+.2,y-.02,.78)],.022,MAE,5).cx(x-.14,y-.07,.74,.12,.18,.1,FER); s.fecha('bigorna',y-.2)
_enf=enf; enf_=M4.troca(_enf,enf2); enf=lambda k,x,y:(enf_ if k in('trilho','escora','flamula','estatua','estatua_r','mesa','banco','vaso','bigorna','corrente') else _enf)(k,x,y)
if TRI:
    with quieto(3): M4.trilhos(TRI)
denW=den; enfW=enf; OCW=OC
red=lambda n:.62 if not any(q[0]=='r' and q[1:5]==tuple(SALW[n]) for q in AD) else None
folga=lambda x,y,k:not RACA or all(denW(x+a,y+b,-.25) for a in(-.75,0,.75) for b in(-1.25 if k!='tocha' else -1.0,0)) and ag(x,y+1.4)<-.15 and ag(x,y+.7)<-.3 and ag(x+.8,y+1.4)<-.15
def poe(k,x,y,f=2.0):
    lim=.7 if f==1 else 1.35
    if RACA:
        f=max(1.8,f*1.2)
        if k=='tocha':   # chega para dentro até a parede da frente não cobrir
            n_=min(SALW,key=lambda q:math.hypot((q[0]-x)/q[2],(q[1]-y)/q[3])); t_=0
            while t_<12 and not folga(x,y,k): x+=(n_[0]-x)*.07; y+=(n_[1]-y)*.07; t_+=1
        if not folga(x,y,k): return
        if K=='arena' and abs(x)<2.6 and y<SALW[NC][1]+SALW[NC][3]-4: return   # passagem do meio livre
    if denW(x,y,-(.7 if k=='tocha' else lim)) and ag(x,y)<-.5 and all(math.hypot(x-u,y-v)>f for u,v in OCW): OCW.append((x,y)); enfW(k,x,y); return 1
for n,(a,b,w,h) in enumerate(SALAS):
    for l in(-1,1): z=red(n); poe('tocha',a+l*(w*z if z else w-.9),b+(h*z if z else h-.9))
if E>1:
    for n,(a,b,w,h) in enumerate(SALAS):   # mais tochas nas salas grandes
        z=red(n) or 0
        for u,v in((-.38,1),(.38,1),(-1,0),(1,0)): q=.93 if z else 1; poe('tocha',a+u*(w*q-.9),b+v*(h*q-.9))
    # daqui até o recheio os números são os da planta: poe/enf/den multiplicam por E
    SALAS=PLA; NAUS_W=NAUS; NAUS=[(*[v/E for v in q[:4]],q[4]) for q in NAUS]; bx,by,bw,bh=PLA[NC][:4]; poeW=poe; poe=lambda k,x,y,f=2.0:poeW(k,x*E,y*E,f); enf=lambda k,x,y:enfW(k,x*E,y*E); den=lambda x,y,f=0:denW(x*E,y*E,f)
    class _OC:
        def extend(s,L): OCW.extend([(a*E+(0),b*E) for a,b in L])
    OC=_OC()
if K=='abadia':
    for y in range(-26,12,5): [poe('coluna',l*5.3,y,1) for l in(-1,1)]
    for y in(-22.5,-19,-15.5,-12,-8.5): [poe('banco',l*3.2,y,1) for l in(-1,1)]
if K=='templo': [poe('coluna',l*(2.2+k*3.6),y,1) for l in(-1,1) for k in(0,2) for y in(-19,13.4)]
if K=='forja': [poe('bigorna' if k%2 else 'corrente',x,y,1) for k,(x,y) in enumerate(((-3,12),(3,16),(13,16),(17,10),(-11,-1),(-1,1),(10,.5),(20,-1),(-9,-16),(1,-12.5),(9,-16.5),(16,-13)))]
if K=='necropole': [poe('tumulo',a+l*1.9,b-h+2.8+k*2.6,1) for a,b,w,h in SALAS[1:5] for l in(-1,1) for k in range(int((h*2-1.6)/2.6))]
if K=='inverno': [poe('coluna',l*4.2,y,1) for l in(-1,1) for y in(12.5,17,21.5)]; [poe('coluna',x,-15+l*3.4,1) for x in(-9,-4.5,4.5,9) for l in(-1,1)]
if K=='tumba': [poe('estatua',l*x,b+1.6,1) for (a,b,w,h) in SALAS[:4] for x in(w*.32,w*.66) for l in(-1,1)]; [poe('estatua',l*4,y,1) for l in(-1,1) for y in(15,19,23)]
if K=='santuario': [poe('cristal',a+l*w*.72,b+m*h*.34,1) for a,b,w,h in SALAS[1:] for l in(-1,1) for m in(-1,1)]
if K=='cidadela': [poe('estatua',bx+l*4.6,by+m*4,1) for l in(-1,1) for m in(-1,1)]
if K=='tecela': [poe('ovo',bx+math.cos(a)*5.2,by+math.sin(a)*6,1) for a in(.3,1,2.1,2.8,3.6,4.3,5.1,5.9)]
if K=='covil':   # cada ala com a sua cara: templo do Eclipse, arena com estacas e armas, ossadas na chocadeira
    P1=lambda k,L: [poe(k,x,y,1) for x,y in L]
    enf('lareira',-22.6,-6.4); OC.extend([(-22.6+q,-6.4) for q in(-1.4,0,1.4)]); P1('flamula',[(-25.6,-6),(-19.6,-6),(-27.4,-14.6),(-17.4,-14.6),(-24,-27.6),(-15.4,-27.8)]); P1('banco',[(-24.4,-11),(-20.8,-11),(-24.4,-13.4),(-20.8,-13.4)]); P1('estaca',[(-3.4,-13.2),(3.4,-13.2),(-8.6,-6.4),(8.6,-6.4),(-3.8,-1),(3.8,-1)]); P1('armas',[(-5.2,-20),(5.2,-20)]); P1('jaula',[(-6,-26),(6,-26)])
if K=='covil': [poe('ovo',bx+math.cos(a)*15,by+math.sin(a)*9,1) for a in(.4,.9,2.2,2.7,3.5,4.1,5.3,5.8)]; costelas(-7,16,1.4); costelas(8,14.6,1.2); costelas(-13.6,-31,1.0); [poe('ovo',22.4+math.cos(a)*5.4,-12+math.sin(a)*6.4,1) for a in(.3,.9,1.6,2.2,2.9,3.6,5.6)]; [poe('ovo',19.5+math.cos(a)*5.6,-31.5+math.sin(a)*3.8,1) for a in(.5,1.3,2.2,3.4,5.6)]; [poe('tocha',-22.4+math.cos(a)*5.6,-12+math.sin(a)*6.6,1) for a in(.6,1.4,2.2,3.6,5.6)]; [poe('tocha',math.cos(a)*7.4,-7+math.sin(a)*5.6,1) for a in(.8,2.3,3.9,5.5)]
if K=='bastilha': [poe('flamula',l*(bw-1.2),y,1) for l in(-1,1) for y in(17.5,22,26.5)]; [poe('coluna',l*4.6,y,1) for l in(-1,1) for y in(18,25.5)]; [poe('coluna',l*4.2,y,1) for l in(-1,1) for y in(-1,6.6)]; [poe('armas',16.5+a,8.2,1) for a in(-3.6,-1.2,1.2,3.6)]
if K=='observatorio': [poe('lua',bx+l*(3.6),by+m*5.4,1) for l in(-1,1) for m in(-1,1)]; [poe('lua',l*3.2,-17.5,1) for l in(-1,1)]
if K=='palacio': [poe('sol',bx+l*5.2,by+m*5,1) for l in(-1,1) for m in(-1,1)]; [poe('coluna',l*4.4,-18+m*2.6,1) for l in(-1,1) for m in(-1,1)]; [poe('flamula',l*3.4,y,1) for l in(-1,1) for y in(16.2,29)]
if K=='frota': [poe('mastro',a+q*w*.42,b+.6,1) for a,b,w,h,_ in NAUS[:3] for q in(-1,1)]; [poe('mastro',bx+q*11.5,by+1.5,1) for q in(-1,1)]; poe('leme',bx,by+bh*.66,1); [den(a+q*w*.62,b+m*h*.58,-1.5) and poe('canhao',a+q*w*.62,b+m*h*.58,1) for a,b,w,h,_ in NAUS for q in(-1,1) for m in(-1,1)]
if K=='oficina': [poe('tanque',l*x,b,1) for l in(-1,1) for x,b in((4.6,30),(8.2,29.2))]; [poe('mesa_op',l*7.4,17.4,1) for l in(-1,1)]; [poe('tanque',-20.6+q*3.0,-16.2,1) for q in range(5)]; [poe('mesa_op',x,-21.4,1) for x in(-17.5,-11.5)]; [poe('ganchos',9.5+q*4.0,-16.4,1) for q in range(3)]; poe('mesa_op',15.4,-21.6,1); [poe('jaula',19.2,y,1) for y in(3.2,)]; [poe('estante',-19-1.6+q*1.7,4.2,1) for q in range(3)]
if K=='ninho':
    poe('cranio_s',0,by+bh*.72,1)
    for a,b in((-6.4,by+bh*.62),(6.4,by+bh*.62),(-17.4,-19.6),(17.4,-14.6),(-17.6,-2.4),(18.6,3.6)): poe('costelao',a,b,1) and OC.extend([(a+u,b+v) for u in(-2.4,-1.2,1.2,2.4) for v in(-1.6,0,1.6)])
    [poe('ovo_s',bx+math.cos(a)*(bw*.76),by+math.sin(a)*(bh*.74),1) for a in(.05,.42,.74,2.4,2.72,3.1,3.5,5.9)];  [poe('cristal',bx+math.cos(a)*(bw*.86),by+math.sin(a)*(bh*.84),1) for a in(.3,.75,2.4,2.85,3.3)]
if K=='cripta':
    enf('trono_d',0,29.2); OC.extend([(a,29.2) for a in(-2.4,0,2.4)]); [poe('estatua_r',l*5.4,y,1) for l in(-1,1) for y in(15.4,21.5,27.2)]; [poe('flamula',l*x,30.2,1) for l in(-1,1) for x in(3.6,7.6)]; [poe('estatua_r',x,b,1) for x in(-13.6,-9.4,-5.2,5.2,9.4,13.6) for b in(-15.4,)]; [poe('vela',x,-21.6,1) for x in(-10.5,10.5)]; [poe('sarcofago',l*(18.4+2.3),b,1) for l in(-1,1) for b in(-7,-1.2)]; [poe('sarcofago',l*x,-20.4,1) for l in(-1,1) for x in(8.2,12.8)]; poe('lustre',-5.6,-.6,1); [poe('espelho',l*5.6,2.2,1) for l in(1,)]; [poe('espelho',l*3.4,3.6,1) for l in(-1,1)]; [poe('vaso',l*3.8,-28.6,1) for l in(-1,1)]
if K=='portao':
    [poe('brasao',l*4.6,29.2,1) for l in(-1,1)]; [poe('estatua_r',l*5.2,y,1) for l in(-1,1) for y in(14.6,20.2,25.6)]; [poe('flamula',l*x,30.0,1) for l in(-1,1) for x in(7.8,2.2)]; [poe('juras',l*9.4,y,1) for l in(-1,1) for y in(16.4,27.2)]
    enf('grade',0,-25.6); OC.extend([(-1.9,-25.6),(1.9,-25.6)]); [poe('balista',x,y,1) for x,y in((-21,-23.5),(-21,-18.5),(21,-13.6),(21,-6.6))]; [poe('armas',-17.6+a,6.4,1) for a in(-2.6,0,2.6)]; [poe('juras',a,-4.6,1) for a in(-5.4,-2.6,2.6)]; [poe('elmos',a,b,1) for a,b in((-13.4,-25),(14.6,-15.4),(-21.4,-1),(7.2,-13.6))]
if K=='semaurora':
    P1=lambda k,L: [poe(k,x,y,1) for x,y in L]
    enf('portaE',0,36.6); OC.extend([(a,36.6) for a in(-3,-1.5,0,1.5,3)])
    P1('espadao',[(l*8.4,y) for l in(-1,1) for y in(33.4,)]+[(l*4.4,16.9) for l in(-1,1)]+[(l*4.6,-34.4) for l in(-1,1)]); P1('ajoelha',[(l*x,y) for l in(-1,1) for y in(-24.6,-21.4,-18.6) for x in(3.6,5.4,7.2)]); P1('estatua_r',[(l*6.2,28.8) for l in(-1,1)]+[(l*6.6,19) for l in(-1,1)]); P1('fogoA',[(l*3.8,y) for l in(-1,1) for y in(31.4,22.6,-37.4,-4.8,9.6)])
    P1('espelho',[(-24+math.sin(a)*5,-17+math.cos(a)*6.3) for a in(-1.9,-1.1,-.4,.4,1.1,1.9)]+[(x,-29.6) for x in(-16.6,-19.4)]); P1('cortina',[(x,-29.3) for x in(-14.2,)]+[(-13.4,-34.6),(-18.2,-34.8)]); P1('vela',[(-24+math.sin(a)*3.4,-17+math.cos(a)*4.2) for a in(.8,2.3,3.9,5.5)]+[(-22,-35.2),(-15.6,-33.2)]); P1('vaso',[(-25,-34.8),(-12.6,-30.4)])
    P1('tanque',[(x,-29.6) for x in(14.4,17.4,20.2)]); P1('mesa_op',[(18.6,-34.6),(23.8,-34.4),(26.2,-21.4)]); P1('ganchos',[(26.4,-11.8),(21.6,-12)]); P1('carretel',[(29.2,-20.6),(19.6,-15.2),(25.2,-29.8)]); P1('estante',[(20,-10.9)]); P1('tanque',[(20.6,-13.2),(28.6,-10.9)])
    P1('beliche',[(-24.4,5.2),(-17.6,5.2),(-24.4,-1.8)]); P1('armas',[(x,29.4) for x in(-28.6,-26,-20,-17.4)]); P1('bandeiraV',[(-26.6,28.2),(-19.4,28.2),(-16.8,-2)]); P1('elmos',[(-28.6,14.2),(-16.2,14),(-17.4,2.8)]); P1('jaula',[(-28,18.6),(-28,24)]); P1('mesa',[(-17.2,18.4)]); P1('barril_',[(-16.4,24.8),(-28.6,27.6)]); P1('espadao',[(-18.6,22.6)])
    P1('leitoE',[(x,y) for x in(17.2,24) for y in(4.4,-1)]+[(22.4+math.sin(a)*6,21.5+math.cos(a)*7) for a in(1.0,1.75,-1.0,-1.75)]); P1('dormente',[(22.4+math.sin(a)*4.6,21.5+math.cos(a)*7.6) for a in(-.62,.62)]+[(19.4,5.6),(21.8,5.6)]); P1('estolaR',[(20.5,29.4),(24.3,29.4)]); P1('sol',[(22.4,30)]); P1('vela',[(18.6,17),(27.4,17),(18.8,26),(26,26)])
if K=='topo':
    P1=lambda k,L: [poe(k,x,y,1) for x,y in L]
    enf('tronoG',0,29.4); OC.extend([(a,29.4+b) for a in(-3,-1.5,0,1.5,3) for b in(-1,1)]); P1('espadao',[(math.sin(a)*16.4,16.2+math.cos(a)*15.4) for a in[(k+.5)*math.tau/17 for k in range(17)] if not(math.cos(a)<-.93 or math.cos(a)>.9)]); P1('fogoA',[(l*5.2,28.6) for l in(-1,1)]+[(l*3.6,2.2) for l in(-1,1)]+[(l*3.4,-33) for l in(-1,1)]+[(-13.2,-20.4),(-6,-25.4),(12.4,-13.4),(5.6,-7.4)]); P1('ajoelha',[(-12.6,-24.4),(-11,-25.4),(-13.4,-22.6),(12.4,-8.4),(11,-7.2)]); P1('estatua_r',[(-9.5,-18.8),(9.6,-14)])
if K=='urso': [poe('urso_e',l*4.4,29.2,1) for l in(-1,1)]; [poe('mesao',l*11.4,y,1) for l in(-1,1) for y in(17.6,24.4)]; [poe('lareira',l*6.6,29.6,1) for l in(-1,1)]; [poe('flamula',l*x,30.2,1) for l in(-1,1) for x in(2.2,9.6)]; [poe('jaula',x,y,1) for x,y in((10.6,-15.4),(17.2,-14.8),(19.6,-20.6))]; [poe('mesao',-11,-19.6,1),poe('mesao',-17.4,-19.6,1)]; [poe('lareira',-14.2,-15.6,1)]; [poe('urso_e',l*3.6,-28.4,1) for l in(-1,1)]
if K=='arena': [poe('estaca' if k%2 else 'tocha',bx+math.cos(a)*(bw-1.5),by+math.sin(a)*(bh-1.4),1) for k,a in enumerate(j*math.tau/18+.17 for j in range(18))]; costelas(-13.5*E,-22*E,1.1); costelas(12.6*E,-20.4*E,.9)
if E>1:
    SALAS=SALW; NAUS=NAUS_W; bx,by,bw,bh=SALW[NC][:4]; poe=poeW; enf=enfW; den=denW; OC=OCW
    for n,(a,b,w,h) in enumerate(SALAS):   # ilhas no meio da sala: dão cobertura e tiram o vazio
        L_=[e for e in TM['e'] if e not in('tocha','trilho','banco')]
        for _ in range(int(w*h/(34 if n<NC else 60))):
            for _t in range(50):
                x,y=a+rs(-w+2,w-2),b+rs(-h+2,h-2)
                if borda(x,y)>2.6 and not noc(x,y,1.2) and math.hypot(x-a,y-b)>(3 if n<NC else 8) and not any(abs(x-c[0])<2.4 and c[1]<y<c[2] for c in CAR) and poe(random.choice(L_),x,y,4.2):
                    for q in range(random.randint(0,2)): poe(random.choice(L_),x+rs(-2,2),y+rs(-1.4,1.4),1)
                    break
for n,(a,b,w,h) in enumerate(SALAS if K not in ALAS_ else []):
    for _ in range(int((3 if n==0 else 5 if n<NC else 10)*(1+(E-1)*2))):
        for _t in range(60):
            x,y=a+rs(-w+.8,w-.8),b+rs(-h+.8,h-.9)
            if borda(x,y)<2.1 and not noc(x,y,.9) and not any(abs(x-c[0])<2 and c[1]<y<c[2] for c in CAR) and poe(random.choice([e for e in TM['e'] if e!='tocha']),x,y,2.7): break
if K in('templo','abadia','forja','inverno','tumba','santuario','necropole','cidadela','colmeia','observatorio','palacio','bastilha'): altar(bx,by+bh*(.7 if red(NC) is None else .6))
anda=lambda x,y:borda(x,y)>.12 and den(x,y) and ag(x,y)<-.05
e={'s':(next((q[1][0][0] for q in F if q[0]=='l' and min(p[1] for p in q[1])<=-LY+1.5),0),-LY+1.7),'w':(-LX+1.6,TRI[0][1] if TRI else 0)}[ENT]; AG=[(rs(a-w,a+w),rs(b-h,b+h),-.3) for a,b,w,h in POC for _ in range(14)]+[(rs(-22,22),yy+rs(-w,w),-.3) for yy,w,px in FAI for _ in range(40)]
SD=saida(e[0]-1.9,-LY-2,e[0]+1.9,-LY+.7,'dg_semaurora' if K=='topo' else '@volta') if ENT=='s' else saida(-LX-2,e[1]-2.2,-LX+.7,e[1]+2.2,'@volta')
IN=(e[0],e[1]+1.4) if ENT=='s' else (e[0]+1.4,e[1])
viv=[(255,150,50),(236,92,98),(250,214,96),(108,200,226)]+([(112,78,58),(82,56,46),(146,106,78),(150,152,168),(118,120,138),(196,202,224)] if K=='portao' else [(112,78,58),(82,56,46),(146,106,78),(150,152,168),(118,120,138),(196,202,224),(142,42,52),(190,56,70),(222,180,96),(64,200,146),(166,96,220),(74,134,146),(58,112,126),(104,190,62),(190,246,130),(142,150,150),(226,234,248),(206,218,240),(56,58,146),(176,190,222)] if K in ALAS_ else [])+(TM.get('ag') or [])+([(34,28,42)] if K in('ninho','cripta','portao','semaurora','topo') else [])
if RACA and ROCHA or K=='covil':   # lava brilha: sombra em cima dela vira mancha verde
    import cen; _pi=cen.pintar
    def _pl(A,LZ,I,v,n): b=A[...,:3].astype(int); LZ=LZ.copy(); LZ[(b[...,0]>222)&(b[...,2]<100)&(b[...,1]>70)]=175; return _pi(A,LZ,I,v,n)
    cen.pintar=_pl
fecha(ID,anda,viv,IN,n=96 if K=='portao' else 128 if K in ALAS_ else 56,agua=AG,entradas={'*':[PX_(IN[0]),PY_(IN[1]),4 if ENT=='s' else 2],**({'dg_topo':[PX_(0),PY_(34.2),0]} if K=='semaurora' else {})},saidas=[SD],nome=ID,sub='',dg=1,
 salas=[[PX_(a),PY_(b),round(w*54),round(h*54*.643)] for a,b,w,h in SALAS],cor='#%02x%02x%02x'%((92,118,196) if CEU else (26,28,58) if K=='topo' else TM['t']),tipoagua='lava' if K in('forja','covil','arena') else 'rio')
