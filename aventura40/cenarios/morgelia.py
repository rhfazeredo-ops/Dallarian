"""Morgélia, o continente gelado (níveis 60 a 80): mapas, gente, monstros, missões, artefatos e dungeons. Escreve tudo em base.js (pode rodar quantas vezes quiser).
Regra do dono: os artefatos mg_* e dga_frota* só caem em Morgélia (monstros, chefes, dungeons, raid); nunca são vendidos."""
import json,random,re
F='/home/claude/mundo40/base.js'; s=open(F).read(); B=json.loads(s[len('const B='):-1])
MEU=lambda k:bool(re.match(r'(mg_|dga_frota|dg_frota|dgb_frota|mgn_|rib_mg|frota|dga_urso|dg_urso|dgb_urso|urso|dga_oficina|dg_oficina|dgb_oficina|oficina|dga_ninho|dg_ninho|dgb_ninho|ninho|dga_cripta|dg_cripta|dgb_cripta|cripta|dga_portao|dg_portao|dgb_portao|portao|dga_semaurora|dg_semaurora|semaurora|dg_topo|dgb_(ysmere|malvek|hroth|elyra|vharen|coroa|homem)$)',k))
for t in('it','npc','loj','mob','dg','conj','voo'): B[t]={k:v for k,v in B[t].items() if not MEU(k)}
B['miss']=[q for q in B['miss'] if not MEU(q['id'])]; B['mapa']={k:v for k,v in B['mapa'].items() if not v.get('mg')}
CO=dict(pele=(236,196,164),ruivo=(196,84,48),loiro=(236,200,110),preto=(44,36,48),grisalho=(176,176,186),castanho=(110,72,48))
def npc(k,n,t,hi,b,roupa=None,cab=None,**x):
    c={}
    if roupa: c['roupa']=list(roupa)
    if cab: c['cab']=list(CO[cab])
    c.update({a:list(v) for a,v in x.pop('c',{}).items()}); B['npc'][k]=dict(n=n,t=t,hi=hi,b=b,**({'c':c} if c else {}),**x)
# ---- gente
npc('mgn_yrsa','Capitã Yrsa','Navio Quebra-Gelo','O Quebra-Gelo aguenta mar que nenhum outro casco aguenta. Para onde vamos?','lyssa',(74,96,128),'ruivo',nav=1)
npc('mgn_yrsa2','Capitã Yrsa','Navio Quebra-Gelo','O casco está inteiro e a tripulação também. Quer voltar para Aldren?','lyssa',(74,96,128),'ruivo',nav=1)
npc('mgn_halla','Matriarca Halla','Guardiã da Última Chama','Essa fogueira queima há mil anos. No dia em que ela apagar, não sobra ninguém vivo em Morgélia.','rosalva',(120,64,56),'grisalho')
npc('mgn_aldric','Comandante Aldric Valmont','Guarda de Aldren','A Clara me fez prometer que eu voltava. Então vamos fazer isso direito.','guarda',c=dict(roupa=(150,50,54),sob=(230,190,100)))
npc('mgn_seraphine','Seraphine','Druida-Anciã de Valsanthar','O frio daqui sussurra. Eu queria estar enganada.','elfa',c=dict(roupa=(240,220,170),sob=(214,90,70)))
npc('mgn_seraphine2','Seraphine','Druida-Anciã de Valsanthar','Eu também ouvi a voz. Sente aqui, antes que alguém escute.','elfa',c=dict(roupa=(240,220,170),sob=(214,90,70)))
npc('mgn_oddvar','Oddvar','Taverneiro','Bota seca, sopa quente e nenhuma pergunta. Essa é a casa.','taverneiro',(96,72,62),'loiro',lar='Taverna do Fôlego Quente')
npc('mgn_solveig','Irmã Solveig','Poções e Bênçãos','Beba devagar. Aqui a poção também esquenta por dentro.','irma')
npc('mgn_ragna','Ragna','Mestra do Estábulo','Bicho que corre na neve precisa de casco largo e coração quente. Os meus têm os dois.','lyssa',(104,74,60),'castanho',mt='cavalo')
npc('mgn_torvin','Torvin','Provisões do Norte','Compro presa, pele e história boa. História ruim eu já tenho.','dimas',(86,100,84),'preto')
npc('mgn_eirik','Velho Eirik','Construtor de Barcos','Eu fiz metade dos barcos que estão naufragados aí fora. A outra metade era pior.','odilon')
npc('mgn_freya','Freya','Caçadora de Morsas','Fale baixo. Morsa escuta melhor do que parece.','lia',(110,86,70),'loiro')
npc('mgn_nils','Nils','Marujo Perdido','Eu desci do navio para urinar. Foi isso que me salvou.','marujo')
npc('mgn_brynja','Brynja','Viúva da Frota','Minha mãe comandava aquela frota. Alguma coisa ainda comanda.','dama',(64,84,120),'preto')
npc('mgn_sigga','Sigga Pé-Leve','Batedora da Tundra','Se você enxergar olhos azuis no escuro, não conte quantos são. Só corra.','lia',(92,108,128),'grisalho')
npc('mgn_ulf','Ulf Sem-Orelha','Pastor de Mamutes','Mamute manso é igual a sogro: respeite a distância.','tonho',c=dict(cab=CO['ruivo'],sob=(104,82,66)))
npc('mgn_ingrun','Ingrun','Leitora de Pedras','As pedras em pé contavam os dias. Pararam no mesmo dia, todas.','rosalva',(88,76,116),'grisalho')
npc('mgn_kari','Kari','Aprendiz de Batedora','A Sigga diz que eu falo demais. Eu acho que ela escuta de menos.','elisa',(150,92,60),'loiro')
npc('mgn_caido','Escudeiro Alwin','Guarda de Aldren','Não me deixe aqui, por favor. Estou com um frio que não é de frio.','guarda',c=dict(roupa=(150,50,54),sob=(230,190,100)))
COM=[['pocao5',1800],['mana5',1800],['pocao4',900],['mana4',900],['pocao3',400],['mana3',400]]
B['loj'].update(mgn_solveig=COM,mgn_oddvar=[['peixe',70],['carne',140],['cha',140],['hidromel',240],['torta',220],['cerveja_escura',90],['pao_elfico',320],['nectar',320]],mgn_torvin=[['pao_elfico',320],['nectar',320],['pocao4',900],['mana4',900]])
B['loj']={k:[i for i in v if i[0] in B['it']] for k,v in B['loj'].items()}
# ---- mapas
def mapa(k,n,nv,xy,npcs,sp,viz,**x): B['mapa'][k]=dict(n=n,nv=nv,xy=xy,npcs=[[a,*(p or(None,None))] for a,p in npcs],sp=sp,viz=viz,mg=1,**x)
mapa('ultima_chama','Última Chama',None,[632,1352],[('mgn_halla',None),('mgn_aldric',None),('mgn_seraphine',None),('mgn_eirik',None),('mgn_yrsa2',(.529,.765,1)),('mgn_cavalos_',None)],[],['costa_ossos'],vila=1,raca='',
 portas=dict(taverna0=['i_taverna',['mgn_oddvar']],loja0=['i_loja',['mgn_torvin']],casa0=['i_casa',['mgn_brynja']],casa1=['i_casa',[]],casa2=['i_casa',[]],casa3=['i_casa',[]]))
B['mapa']['ultima_chama']['npcs'].pop()
mapa('costa_ossos','Costa dos Ossos Brancos',[60,62],[922,1382],[('mgn_freya',(.5,.71)),('mgn_nils',(.61,.57)),('mgn_ingvar_',None)],[['mg_afogado',44,9],['mg_arpoeiro',26,6],['mg_morsa',26,5]],['tundra','ultima_chama']); B['mapa']['costa_ossos']['npcs'].pop()
mapa('tundra','Tundra do Longo Uivo',[62,64],[912,1162],[('mgn_sigga',(.62,.47)),('mgn_ulf',(.77,.4)),('mgn_ingrun',(.2,.39)),('mgn_kari',(.44,.47))],[['mg_lobo',44,10],['mg_lamento',24,6],['mg_mamute',16,3],['mg_cavaleiro',22,5],['mg_urgoth',1,0,[.24,.71]]],['costa_ossos'])
B['mapa']['porto']['npcs']=[n for n in B['mapa']['porto']['npcs'] if not MEU(n[0])]+[['mgn_yrsa',.46,.715,1]]
B['mapa']['cidade']['npcs']=[n for n in B['mapa']['cidade']['npcs'] if not MEU(n[0])]+[['mgn_seraphine2',.72,.3]]
B['mapa']['dg_frota']=dict(n='Frota Congelada',nv=[60,63],dg=1,npcs=[],sp=[['mg_afogado',24,4],['mg_arpoeiro',22,4],['mg_contramestre',14,2],['mg_lamento',12,2],['dgb_frota',1,0]],viz=[],mg=1)
B['voo']['ultima_chama']=None; del B['voo']['ultima_chama']
# ---- monstros
def mob(k,n,f,hp,dm,v,ag,r,**x): B['mob'][k]=dict(n=n,f=f,hp=hp,dm=dm,v=v,ag=ag,r=r,lo=x.pop('lo',[]),**x)
mob('mg_afogado','Marujo Afogado','afogado',1.2,1.15,88,160,14,lo=[['mg_moeda',.35]])
mob('mg_arpoeiro','Arpoeiro da Frota','arpoeiro',1.1,1.2,78,200,15,ti='orbe',lo=[['mg_moeda',.35]])
mob('mg_contramestre','Contramestre Morto','afogado',2.3,1.45,84,180,18,c=dict(lenco=[40,44,60],camisa=[120,60,66],listra=[70,34,44],calca=[44,44,58]),lo=[['mg_moeda',.6]])
mob('mg_morsa','Morsa de Presa Longa','morsa',1.75,1.25,62,130,26,lo=[['mg_presa',.5]])
mob('mg_lobo','Lobo Sem Sono','lobop',1.15,1.25,118,190,20,rt=0.62,lo=[['mg_pele',.5]])
mob('mg_lamento','Lamento','lamento',1.05,1.25,84,180,15,ti='orbe',lo=[['mg_no',.4]])
mob('mg_cavaleiro','Cavaleiro da Geada','cavgeada',1.8,1.4,80,170,18,lo=[['mg_no',.5]])
mob('mg_mamute','Mamute Lanudo','mamute',3.2,1.5,66,120,42,rt=0.7,lo=[['mg_presa',.8],['mg_pele',.6]])
mob('mg_arauto','Arauto da Geada','cavgeada',7,1.6,88,200,24,c=dict(ferro=[40,44,64],ferro2=[150,160,190],capa=[120,36,52],capa2=[84,26,40]),ch=1,lo=[['mg_no',1]])
mob('mg_urgoth','Urgoth, a Manada Morta','ch_urgoth',60,2.0,74,190,70,ch=3,lo=[['mg_presa',1]],ep=['mg_presa_urgoth'])
mob('dgb_frota','Capitã Morwenna','ch_morwenna',19,2,84,200,34,ch=1,lo=[['mg_moeda',1]])
# ---- coisas que caem
def junk(k,n,ic,se,d=None): B['it'][k]=dict(n=n,ic=ic,ty='junk',q='c',se=se,**({'d':d} if d else {}))
junk('mg_moeda','Moeda Coberta de Gelo','dr_cristal',420); junk('mg_presa','Presa Longa','dr_presa_lobo',520); junk('mg_pele','Pelo que Não Esquenta','dr_pele_lobo',460); junk('mg_no','Nó de Geada','dr_cristal',560,'Continua frio mesmo dentro do fogo.')
# ---- artefatos 60+ (só em Morgélia)
R=random.Random(80); FAM=dict(anel='Anel',amuleto='Amuleto',broche='Broche',coroa='Coroa',garra='Garra',idolo='Ídolo',orbe='Orbe',pena='Pena',runa='Runa',sinete='Sinete',talisma='Talismã',tomo='Tomo',totem='Totem',calice='Cálice')
FEM={'coroa','garra','pena','runa'}
TEMA={60:['do Marujo Afogado','da Costa Branca','do Porto Sem Volta','da Maré Parada','do Casco Partido','da Lanterna Fria','do Sal Negro','da Âncora Perdida'],62:['do Longo Uivo','da Tundra','do Lobo Sem Sono','da Presa Longa','do Vento Mudo','da Pedra em Pé','do Lamento','da Trilha Apagada']}
QM=dict(u=1.0,r=1.4,e=2.0); PRM=dict(u=9800,r=33000,e=620000); SEM=dict(u=700,r=1500,e=15500)
def base(rq): return 1+(rq-60)*.045
# ícones do dono (img/gelo_ic.png, 30 células, feitos por icones_gelo.py)
GI='anel amuleto broche coroa garra idolo orbe pena runa sinete talisma tomo totem calice chapeu sabre medalhao ancora anelcorda tricornio sabre_l coracao ancora_l alianca presa cranio lanterna coroapresa machado estrela'.split()
B['ic']={k:v for k,v in B['ic'].items() if not k.startswith('gl_')}; B['ic'].update({'gl_'+k:['gelo_ic',i,30] for i,k in enumerate(GI)})
GI2='capuzurso machadogelo medurso presaurso anelruna cranurso machados coracaobrasa garraurso alianca_s lantflor coroavidro estrelavidro corvo foice pao mascouro agulha veneno tesoura carretel coracosturado mascpraga serra seringa luvagarra concha anelolho espadalua perola'.split()   # 2ª folha do dono (gelo2_ic)
B['ic'].update({'gl_'+k:['gelo2_ic',i,30] for i,k in enumerate(GI2)})
EPI={60:[('Lanterna do Último Vigia','lanterna'),('Machado de Osso e Gelo','machado'),('Estrela da Aurora Perdida','estrela')],62:[('Coroa de Presas','coroapresa'),('Crânio do Lobo Sem Sono','cranio'),('Totem da Manada Antiga','totem')]}
for rq in(60,62):
    L=[f for f in FAM if f!='totem']; R.shuffle(L); L+=R.sample(L[:8],2); tms=TEMA[rq]*2; R.shuffle(tms); k=0   # cada família aparece uma vez por faixa de nível (só duas repetem)
    for q,n in(('u',8),('r',7),('e',3)):
        for i in range(n):
            tp=i%5; g=base(rq)*QM[q]; hp,dm,mp=((400,0,0),(0,34,0),(210,17,0),(0,18,150),(120,8,200))[tp]
            if q=='e': nome,fam=EPI[rq][i]
            else: fam=L[k]; nome=f'{FAM[fam]} {tms[k]}'; k+=1
            B['it'][f'mg_{rq}{q}{i}']=dict(n=nome,ic='gl_'+fam,ty='art',q=q,il={60:80,62:84}[rq]+{'u':0,'r':5,'e':11}[q],rq=rq,hp=round(hp*g),dm=round(dm*g),mp=round(mp*g),se=SEM[q],pr=PRM[q])
def cj(st,h):
    n=[('Chapéu da Capitã','chapeu'),('Sabre de Abordagem','sabre'),('Medalhão do Último Porto','medalhao'),('Âncora de Bolso','ancora'),('Anel da Tripulação','anelcorda')] if not h else [('Tricórnio de Morwenna','tricornio'),('Sabre Que Não Enferruja','sabre_l'),('Coração da Frota','coracao'),('Âncora do Fim do Mar','ancora_l'),('Aliança da Capitã Morta','alianca')]
    v=[(520,24,0),(0,64,0),(290,0,340),(340,34,0),(0,30,310)]; m=1.5 if h else 1
    for i,((a,ic),(hp,dm,mp)) in enumerate(zip(n,v)): B['it'][f'dga_frota_{"h_" if h else ""}{i}']=dict(n=a,ic='gl_'+ic,ty='art',q='l' if h else 'e',il=100 if h else 92,rq=60,hp=round(hp*m),dm=round(dm*m),mp=round(mp*m),se=16000 if h else 5200,st=st,pr=640000 if h else 208000)
    B['conj'][st]=dict(n=('Conjunto Lendário' if h else 'Conjunto')+': Frota Congelada',b={'2':dict(hp=round(520*m)),'3':dict(dmg=round(60*m)),'5':dict(hp=round(1250*m),dmg=round(124*m),mp=round(330*m))})
cj('frota',0); cj('frota_h',1)
B['it']['mg_presa_urgoth']=dict(n='Presa de Urgoth',ic='gl_presa',ty='art',q='l',il=108,rq=62,hp=1900,dm=122,mp=980,se=70000,pr=6200000,d='Mil anos no gelo e ainda empurra.')
B['dg']['dg_frota']=dict(n='Frota Congelada',m='costa_ossos',nv=[60,63],ch='dgb_frota',cn='Capitã Morwenna',tema='Marujos mortos presos no gelo',art=[f'dga_frota_{i}' for i in range(5)]+[f'dga_frota_h_{i}' for i in range(5)],gr=1,mg=1)
# ---- história
M=[]
def mi(id,de,para,t,tx,f,o,lv,rq=None,p=0,v=0,**x):
    q=dict(id=id,de=de,para=para,t=t,tx=tx,f=f,o=o,lv=lv)
    if rq: q['rq']=rq
    if p: q['p']=1
    if v: q['v']=1
    q.update(x); M.append(q)
K=lambda b,n,r,m:dict(k='kill',n=n,b=b,r=r,m=m); T=lambda r,m:dict(k='talk',n=1,r='Fale com '+r,m=m); L_=lambda b,n,r,m,c=.6:dict(k='loot',n=n,b=b,c=c,r=r,m=m); IN=lambda pt,r,vb,m:dict(k='inspect',n=len(pt),pt=pt,r=r,vb=vb,m=m)
AL,SE,HA='mgn_aldric','mgn_seraphine','mgn_halla'
# capítulo 1: O último sopro do dragão
mi('mg_01','aldric_vila','mgn_seraphine2','O Último Sopro do Dragão','A cidade inteira comemora, mas a Seraphine não bebeu um gole. Ela diz que ouviu alguma coisa quando Nyxaros caiu. Vá falar com ela, aqui mesmo na cidade.','Então não fui só eu. Mil anos lutando contra ela, e no fim ela agradeceu. Um monstro não agradece. Um prisioneiro, sim.',T('Seraphine','cidade'),58,'hs_37',1,
 cf=[['mgn_seraphine2','Quando ela caiu, você estava mais perto do que eu. O que ela disse?'],['H','"Enfim... silêncio. Agora é a vocês que ele vai escutar."'],['mgn_seraphine2','Ele. Você tem certeza de que ela disse "ele"?'],['H','Tenho. E ela não parecia com raiva. Parecia aliviada.'],['mgn_seraphine2','Então nós não matamos o mal. Nós matamos a coleira dele.']])
mi('mg_02','mgn_seraphine2','mgn_seraphine2','Gelo Dentro do Fogo','Se havia uma voz dentro da cabeça dela, deixou marca. Volte aos Cumes de Cinza e procure em volta do portal do covil qualquer coisa que não deveria estar ali.','Gelo que não derrete encostado na lava. E você ouviu sussurros ao tocar? Eu conheço essa língua. É velmoriano, o idioma do reino que caiu há mil anos.',
 IN([[.5,.2,[['','Um caco de gelo azul no meio da lava. O fogo passa por cima dele e nada acontece.'],['H','Isso devia ter derretido em um piscar de olhos.']]],[.44,.24,[['','Escamas da Nyxaros. Por dentro, cada uma tem uma veia fina de geada.'],['H','O gelo estava dentro dela. Crescendo.']]],[.56,.24,[['','Uma coleira de cristal, do tamanho de uma torre, partida em três.'],['','... ajoelhe ... ninguém mais precisa sentir dor ... ajoelhe ...'],['H','Quem está aí?!']]]],'Marcas encontradas','Tocar','cinzas'),58,'mg_01',1,
 cf=[['mgn_seraphine2','Dê aqui. Não, não encoste. Enrole no pano.'],['H','A voz mandou eu me ajoelhar.'],['mgn_seraphine2','A última metade da coroa de Velmor prendia o dragão. A primeira metade, o rei derreteu para fazer espadas.'],['H','E o que a primeira metade prendia?'],['mgn_seraphine2','É isso que me tira o sono desde ontem.']])
mi('mg_03','mgn_seraphine2','aldric_vila','Os Que Ainda Escutam','Os seguidores da Asa Negra continuam nos Cumes de Cinza. Sem o dragão, eles deviam ter fugido, mas estão parados, olhando para o norte. Enfrente os oráculos e pegue os cristais que carregam. Depois leve tudo ao Aldric.','Todos olhando para o norte, você disse? Os corvos de Além do Mar também vieram de lá. Um deles trouxe isto na pata: um pedaço de vela de navio, dura de gelo. Em pleno verão.',
 L_('hs_sacerdote',5,'Cristal Sussurrante','cinzas',.8),59,'mg_02',1,sp=[['hs_sacerdote',5,[.46,.4]],['hs_draconato',3,[.54,.42]]])
mi('mg_04','aldric_vila','mgn_yrsa','O Navio para o Norte','Só existe um navio que volta inteiro daquele mar: o Quebra-Gelo, da Capitã Yrsa. Ele está atracado no Porto de Brumamar. Pergunte a ela o que está acontecendo lá em cima. Eu vou logo atrás, preciso me despedir da minha filha.','Morgélia. Faz tempo que ninguém fala esse nome sem cuspir depois. Metade da minha frota está parada naquele mar, e quem ficou a bordo ainda anda. Se você quer ir, eu levo. Mas só gente forte de verdade.',
 T('Capitã Yrsa','porto'),59,'mg_03',1,
 cf=[['mgn_yrsa','Você é quem derrubou o dragão? Eu esperava alguém mais alto.'],['H','Preciso chegar ao norte.'],['mgn_yrsa','Ninguém precisa chegar ao norte. O norte é que está chegando aqui. Meio palmo de gelo por noite.'],['H','Mais um motivo.'],['mgn_yrsa','Ha! Está bem. Chegue ao nível 60 e a prancha é sua.']])
mi('mg_05','mgn_yrsa',HA,'Morgélia','A bordo! Fale comigo e escolha embarcar. Do outro lado, procure a Matriarca Halla, na vila da fogueira. É a única luz daquela costa, não tem como errar.','Mais um que o mar não quis. Venha para perto do fogo. Esta é a Última Chama: queima desde o dia em que o velho rei morreu e não ficou morto.',
 T('Matriarca Halla','ultima_chama'),60,'mg_04',1,
 cf=[[HA,'Fique perto do fogo enquanto fala. Aqui o frio escuta.'],['H','Alguém controlava o dragão. A voz vinha de cá.'],[HA,'Vharen. O Rei Sem Aurora. Minha avó dizia o nome só durante o dia. Aqui faz dois anos que não amanhece direito.'],['H','O que ele quer?'],[HA,'Que ninguém mais morra. Parece bonito, não é? Espere até conhecer quem ele salvou.']])
# capítulo 2: A Geada Eterna
mi('mg_06',HA,HA,'Quem Ele Salvou','Toda noite eles saem do mar e andam em direção ao fogo. Eram nossos maridos, nossas filhas. Vá para o leste, até a Costa dos Ossos Brancos, e dê descanso a 10 deles.','Obrigada. Um deles usava lenço vermelho? Era o meu irmão. Não, não me conte.',K('mg_afogado',10,'Marujo Afogado','costa_ossos'),60,'mg_05',1)
mi('mg_07',AL,AL,'As Velas de Aldren','Cheguei no segundo navio. Escute: um dos naufrágios da costa tem as nossas cores. O rei mandou uma expedição para cá há dez anos e nunca contou a ninguém. Examine os destroços.','O selo é do Maelor. Ele não mandou os soldados explorarem nada. Mandou entregar uma coisa: a metade derretida da coroa, em espadas. Ele devolveu a arma ao dono.',
 IN([[.7,.36,[['','O casco tem o leão de Aldren. A madeira congelou por dentro e abriu como uma flor.']]],[.64,.55,[['','Trinta baús vazios, forrados de veludo. O formato é de espada.'],['H','Trinta espadas de prata da lua. Quem manda isso para o fim do mundo?']]],[.53,.8,[['','Um diário. A última página diz: "O conselheiro jurou que era um presente de paz. O homem que veio buscar não respirava."']]]],'Destroços examinados','Examinar','costa_ossos'),60,'mg_06',1,
 ci=[[AL,'A Clara mandou isto para você. É um cachecol. Ela tricotou, então finja que é um cachecol.'],['H','Como você está?'],[AL,'Com frio, com medo e sem café. Pronto para começar.']])
mi('mg_08',SE,SE,'O Frio que Levanta','Preciso ver com os meus olhos como ele faz. Leve este círculo de sal até o naufrágio maior e aguente firme enquanto eu olho pelo cristal. Eles vão vir.','Eu vi. Não é um feitiço que levanta os mortos. É uma promessa. Cada um deles, no último segundo, disse "sim". Ele se chama de rei, mas o que ele tem é uma coleção de gente que teve medo.',
 dict(k='hold',n=1,p=[.6,.6],s=45,ks=['mg_afogado','mg_arpoeiro','mg_afogado'],fim='O círculo de sal racha. Os marujos param, todos ao mesmo tempo, e voltam para o mar.',r='Defenda o círculo',m='costa_ossos'),61,'mg_07',1)
mi('mg_09',HA,'mgn_sigga','A Batedora','A Sigga subiu para a Tundra do Longo Uivo, ao norte da costa, e não mandou sinal. Ela sempre manda sinal. Encontre a menina.','Eu mandei sinal, sim! Três fogueiras! Alguém apagou as três. E não foi vento, porque vento não deixa pegada de bota de ferro.',T('Sigga Pé-Leve','tundra'),61,'mg_08',1)
mi('mg_10','mgn_sigga','mgn_sigga','O Longo Uivo','Os lobos daqui não dormem mais. Também não comem. Só correm atrás de quem ainda está quente. Derrube 10 e a gente consegue passar.','Ouviu? Silêncio. Fazia um ano que eu não ouvia silêncio. Pena que não vai durar.',K('mg_lobo',10,'Lobo Sem Sono','tundra'),62,'mg_09',1)
mi('mg_11','mgn_sigga','mgn_sigga','O Escudeiro','Achei um dos seus, um garoto de Aldren que veio no navio do comandante. Está escondido entre os túmulos e não consegue andar sozinho. Traga ele até aqui, e fique de olho nos cavaleiros.','O garoto está vivo. Mas olhe a mão dele. Está ficando azul, e ele diz que não dói. Isso é a pior parte: não dói.',
 dict(k='escort',n=1,q='mgn_caido',de=[.37,.59],pa=[.6,.49],em=[['mg_cavaleiro',2],['mg_lobo',3]],r='Leve Alwin em segurança',m='tundra'),62,'mg_10',1)
mi('mg_12','mgn_sigga','mgn_sigga','A Geada Eterna','Tem gente parada no caminho das pedras. Gente viva. Eu chamei e eles sorriram. Vá olhar, eu não tenho coragem.','Então é isso que ele oferece. Sem dor, sem fome, sem saudade. E eles aceitaram sorrindo. Eu preferia que fossem monstros.',
 IN([[.29,.465,[['','Uma família de mãos dadas, coberta de geada fina. Os olhos se mexem.'],['','Venha. Aqui não dói mais nada.'],['H','... Eles estão conscientes.']]],[.655,.31,[['','Um velho parado ao lado da ossada de um mamute. Sorri. Uma lágrima congelou no meio do rosto.']]],[.135,.545,[['','No alto da torre, uma batedora ainda segura a tocha apagada. No gelo, ela escreveu com a unha: NÃO DIGA SIM.']]]],'Pessoas congeladas','Olhar de perto','tundra'),63,'mg_11',1,
 cf=[['mgn_sigga','A da torre era a minha professora.'],['H','Ela avisou. "Não diga sim."'],['mgn_sigga','Então ninguém diz. Nem que ele prometa a mãe da gente de volta. Combinado?'],['H','Combinado.']])
mi('mg_13',SE,SE,'Nós de Geada','Os lamentos e os cavaleiros carregam nós de geada no peito, onde ficava o coração. Traga 8. Se eu entender o nó, talvez consiga salvar o Alwin.','Eu soltei um. O Alwin gritou de dor, e foi o som mais bonito que ouvi este mês. Ele voltou. Dá para trazer alguém de volta, se for rápido.',L_('mg_lamento',8,'Nó de Geada','tundra',.75),63,'mg_12',1)
mi('mg_14',AL,AL,'O Arauto','Um cavaleiro subiu a colina das pedras em pé e está chamando por você, pelo nome. Eu vou junto. Seja o que for que ele oferecer, a resposta é não.','Você ouviu a voz mudar no fim? Não era o cavaleiro que estava falando. Ele sabe quem você é, sabe quem eu sou. E sabe da Clara. A Halla diz que existe um povo a leste que não se ajoelha: os gigantes de Skarn. É para lá que a gente vai.',
 K('mg_arauto',1,'Arauto da Geada','tundra'),64,'mg_13',1,sp=[['mg_arauto',1,[.27,.36]],['mg_cavaleiro',2,[.27,.36]]],
 ci=[['mg_v','Matador do Eclipse. Você libertou a minha dragoa. Eu devia agradecer: ela dava trabalho.'],['H','Vharen.'],['mg_v','Você carrega tanta gente morta nas costas. Eu posso devolver todas. Basta uma palavra.'],[AL,'A palavra é "não". Quer que eu soletre?']],
 cf=[['mg_v','Comandante Valmont. A sua menina tosse à noite. Você sabia?'],[AL,'Não fale da minha filha.'],['mg_v','No meu reino, nenhuma criança tosse. Pense nisso. Eu tenho muito tempo.'],['H','Aldric. Olhe para mim. Ele mente.'],[AL,'Eu sei. É que ele mente tão bem...']])
# dungeon e secundárias
mi('dg_frota','mgn_brynja','mgn_brynja','A Frota Congelada','Minha mãe é a Capitã Morwenna. Ela comandava cinquenta navios, e o gelo prendeu todos na mesma noite. Ela ainda dá ordens, e eles ainda obedecem. Faça ela descansar. A entrada da dungeon fica na Costa dos Ossos Brancos.','',K('dgb_frota',1,'Capitã Morwenna','dg_frota'),60,None,0,1,g=[['pocao5',3]])
mi('mg_s1','mgn_freya','mgn_freya','Presas para o Inverno','Uma morsa alimenta a vila por uma semana, e a gordura mantém a chama acesa. Traga 6 presas, para eu saber que você sabe caçar.','Serve. Você tem o cheiro certo: medo e peixe.',L_('mg_morsa',6,'Presa Longa','costa_ossos',.7),60)
mi('mg_s2','mgn_nils','mgn_nils','O Último da Tripulação','Eu era do Alvorada, o terceiro navio. Meus amigos estão ali, andando de um lado para o outro. Os arpoeiros são os piores. Solte 6 deles por mim.','Olaf, Per, Sven... Eu vou dizer os nomes de todos na taverna hoje. Obrigado.',K('mg_arpoeiro',6,'Arpoeiro da Frota','costa_ossos'),60)
mi('mg_s3','mgn_nils','mgn_oddvar','Carta para Ninguém','O Olaf escrevia para a esposa toda semana. A carta estava no bolso dele. Ela trabalhava na taverna da Última Chama. Entregue ao Oddvar, por favor.','A Marit? Ela esperou no cais até o inverno passado. Deixe aqui. Eu leio para ela lá no cemitério. Sente, a sopa é por conta da casa.',T('Oddvar','ultima_chama'),60,'mg_s2',g=[['torta',3]])
mi('mg_s4','mgn_eirik','mgn_eirik','Madeira que Já Viajou','Vou construir um barco novo, mas não corto pinheiro vivo. Junte tábuas dos naufrágios. Madeira que já foi ao mar conhece o caminho.','Cheira a alcatrão e saudade. Perfeito.',dict(k='collect',n=7,r='Tábua de Naufrágio',m='costa_ossos'),60)
mi('mg_s5','mgn_eirik','mgn_eirik','Ferro do Fundo','Agora faltam pregos. Os marujos afogados carregam ferro bom nos bolsos, para não boiar. Traga 8 punhados.','O barco vai se chamar Teimoso. Combina com nós dois.',L_('mg_afogado',8,'Ferro de Bordo','costa_ossos',.7),61,'mg_s4',g=[['pocao5',2]])
mi('mg_s6','mgn_ulf','mgn_ulf','Manada Assustada','Os mamutes estão fugindo de alguma coisa e pisando em tudo. Eu amo esses bichos, mas alguém vai morrer. Afaste 4 dos mais bravos.','Doeu em mim também. Eles não fogem dos lobos. Fogem de um dos seus.',K('mg_mamute',4,'Mamute Lanudo','tundra'),62)
mi('mg_s7','mgn_ulf','mgn_ulf','A Manada Morta','Urgoth era o maior de todos. Meu avô montava nele. Agora ele anda com as costelas de fora e chama os vivos para seguir atrás. Derrube Urgoth. Leve amigos ou leve coragem.','Ouvi o chão tremer daqui. Meu avô ia chorar. Eu também vou, assim que você virar as costas.',K('mg_urgoth',1,'Urgoth, a Manada Morta','tundra'),63,'mg_s6',g=[['pocao5',5]])
mi('mg_s8','mgn_ingrun','mgn_ingrun','As Pedras Paradas','As pedras em pé marcavam o nascer do sol. Há dois anos a sombra delas não sai do lugar. Leia o que está gravado em cada uma.','"Quando a aurora faltar, procure a outra metade." Metade de quê, viajante? Você sabe de alguma coisa e está fazendo cara de quem sabe.',
 IN([[.125,.335,'A primeira pedra mostra um rei com uma coroa de lua inteira.'],[.153,.37,'A segunda mostra a coroa partida em duas.'],[.204,.37,'A terceira mostra um homem ajoelhado, sozinho, sem coroa nenhuma. Parece triste.']],'Pedras lidas','Ler','tundra'),62)
mi('mg_s9','mgn_kari','mgn_kari','A Prova da Batedora','A Sigga disse que só vira batedora quem buscar musgo-de-lobo no meio da tundra, sozinha. Mas ela não disse nada sobre pedir ajuda. Traga 6 punhados?','Se ela perguntar, fui eu. Se ela não acreditar, foi você, mas eu supervisionei.',dict(k='collect',n=6,r='Musgo-de-lobo',m='tundra'),62)
mi('mg_s10','mgn_kari','mgn_sigga','Três Fogueiras','Eu acendi as três fogueiras de sinal de novo! Só que agora tem cavaleiros subindo a colina. Muitos. Segure eles enquanto o fogo pega!','As três acesas. A Halla deve estar vendo lá da vila. A Kari é uma batedora, sim. Só não conte que eu disse.',dict(k='wave',n=1,p=[.46,.465],on=[['mg_lobo',3],['mg_cavaleiro',2],['mg_lamento',3]],fim='As três fogueiras sobem altas. Longe, no sul, a Última Chama responde.',r='Resista às ondas',m='tundra'),63,'mg_s9',g=[['pocao5',3],['mana5',3]])
POS=json.load(open('/home/claude/mundo40/morgelia_pos.json')); exec(open('/home/claude/mundo40/morgelia2.py').read()); exec(open('/home/claude/mundo40/morgelia3.py').read()); exec(open('/home/claude/mundo40/morgelia4.py').read()); exec(open('/home/claude/mundo40/morgelia5.py').read()); exec(open('/home/claude/mundo40/morgelia6.py').read())
B['miss']+=M
for q in B['miss']:   # última fala de Nyxaros e o gancho para o norte
    if q['id']=='hs_36': q['f']='Ela caiu. Nyxaros, o Eclipse Alado, caiu. Eu ouvi o grito dela daqui de fora, e depois uma voz calma, quase aliviada: "Enfim... silêncio. Agora é a vocês que ele vai escutar." Ele quem? ... Deixe para amanhã. Mil anos de medo acabaram hoje. Aldren te deve tudo.'
open(F,'w').write('const B='+json.dumps(B,ensure_ascii=False,separators=(',',':'))+';')
print(len(M),'missões',sum(1 for k in B['it'] if k.startswith('mg_')),'itens',len(B['mapa']),'mapas')
