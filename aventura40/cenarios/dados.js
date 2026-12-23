// Conteúdo do mundo 2.5D. Textos e missões vêm do jogo 2D (aventura/jogo/data*.js).
const LUG=[['ribeira','Ribeira',[268,1296]],['campos','Campos do Moinho',[442,1272]],['cidade','Cidade Real',[648,832]],['porto','Brumamar',[822,1032]],['garganta','Garganta',[1748,604]],['caldeira','Caldeira',[1032,494]]];
const MUS={ribeira:'morning_in_the_village',campos:'vast_continent',cidade:'pixel_capital',porto:'island_exploration',garganta:'bandit_camp_ostinato',caldeira:'magma_cavern_pulse'};
const GENTE={
 odilon:{n:'Seu Odilon',t:'Fazendeiro Ancião',hi:'Bem-vindo a Ribeira, filho. Aqui todo mundo se conhece... e todo mundo precisa de uma mão.'},
 rosalva:{n:'Rosalva',t:'Taverneira',hi:'O Salgueiro tem sopa quente e cama macia. Senta, descansa.',cura:1},
 tonho:{n:'Tonho',t:'Ferreiro da Vila',hi:'Ferro bom pra quem tá começando. Coisa fina mesmo, só lá no castelo de Aldren.'},
 lia:{n:'Lia',t:'Curandeira',hi:'Machucou? Tenho poção, chá e conselho. O conselho é de graça.',cura:1},
 zeca:{n:'Zeca',t:'Mercador',hi:'Pão, queijo, peixe do rio e mochila pra carregar tudo!'},
 dimas:{n:'Dimas',t:'Caçador',hi:'Os lobos andam rondando o moinho. Fica de olho na estrada.'},
 juvencio:{n:'Juvêncio',t:'Pescador',hi:'O Lago Espelhado, ao sul dos campos, tem o melhor peixe... e uns caranguejos mal-humorados.'},
 iara:{n:'Sargenta Iara',t:'Guarda de Ribeira',hi:'Ribeira é pequena, mas é nossa. Se quer ser herói, comece por aqui.'},
 elisa:{n:'Elisa',t:'Mensageira de Ribeira',hi:'Você viu a fumaça? Ninguém está falando de outra coisa.'},
 lyssa:{n:'Lyssa Pena-Rubra',t:'Batedora Real',hi:'Eu sigo essa sombra há três semanas. Ela nunca pousa duas vezes no mesmo lugar.'},
 irma:{n:'Irmã Celeste',t:'Guardiã da Capela',hi:'A porta da capela está sempre aberta. Que a luz do Sol te acompanhe.',cura:1},
 v1:{n:'Marta',t:'Moradora',hi:'Dia bonito, não é? Pena essa fumaça lá para o leste.'},v2:{n:'Bento',t:'Morador',hi:'Se for para os campos, leve o martelo na mão.'},v3:{n:'Joana',t:'Moradora',hi:'Vou buscar água no rio antes do almoço.'}};
const MOBS={javali:{n:'Javali da Mata',hp:1.05,dm:1,v:84,ag:120,r:17,lv:[1,2]},lobo:{n:'Lobo Cinzento',hp:.85,dm:.9,v:98,ag:140,r:15,lv:[2,3]},javali2:{n:'Javali Presa-Quebrada',hp:2.6,dm:1.4,v:88,ag:140,r:20,lv:[4,4],el:1},lobo2:{n:'Lobo da Sombra',hp:2.4,dm:1.4,v:104,ag:155,r:18,lv:[4,4],el:1}};
// tipo: talk (falar), kill (abater), loot (item de monstro), erva (colher), ver (examinar os pontos do mapa)
const MISS=[
 {id:'hs_1',p:1,de:'elisa',para:'lyssa',lv:1,t:'Fumaça no Horizonte',tx:'Viajante! Uma fazenda inteira dos Campos do Moinho queimou numa noite. Os que viram falam de uma sombra enorme no céu, maior que a igreja. A batedora real Lyssa foi para lá. Ajude-a. Ribeira precisa saber o que está acontecendo.',o:{k:'talk',n:1,r:'Fale com Lyssa nos Campos do Moinho',m:'campos'},f:'Você veio. Ótimo. Eu sou Lyssa, batedora do rei. Eu sigo essa sombra há três semanas, e hoje ela pousou aqui.'},
 {id:'hs_2',p:1,de:'lyssa',para:'lyssa',lv:1,rq:'hs_1',t:'Garras na Terra',tx:'Examine o que sobrou da fazenda. Eu quero saber o tamanho do que estamos caçando.',o:{k:'ver',n:3,r:'Marcas examinadas',m:'campos'},f:'Uma escama de dragão. Dragões estão extintos há mil anos... ou deveriam estar. Tem gente de capuz rondando as cinzas. Vou descobrir quem são. Fique por perto.'},
 {id:'r1',de:'odilon',para:'odilon',lv:1,t:'Javalis na Plantação',tx:'Os javalis estão revirando as lavouras dos Campos do Moinho, a LESTE da vila. Abata 6 Javalis da Mata.',o:{k:'kill',b:'javali',n:6,r:'Javalis abatidos',m:'campos'},f:'As batatas agradecem. E eu também!'},
 {id:'r2',de:'lia',para:'lia',lv:1,t:'Erva para a Curandeira',tx:'A erva-prata brilha no meio do mato dos Campos do Moinho. Me traga 5 que eu faço chá pra vila inteira.',o:{k:'erva',n:5,r:'Ervas-prata',m:'campos'},f:'Que cheirinho bom. Obrigada, de coração!'},
 {id:'r3',de:'dimas',para:'dimas',lv:2,rq:'r1',t:'Lobos do Moinho',tx:'Os lobos rondam o moinho à noite. Vá aos Campos do Moinho e mate 8 Lobos Cinzentos.',o:{k:'kill',b:'lobo',n:8,r:'Lobos abatidos',m:'campos'},f:'Agora o moleiro dorme em paz.'},
 {id:'r5',de:'rosalva',para:'rosalva',lv:3,t:'Sopa da Casa',tx:'Minha sopa de domingo leva banha de javali. Traga 5 Presas de Javali dos Campos (o açougueiro troca por banha).',o:{k:'loot',b:'javali',c:.55,n:5,r:'Presas de javali',m:'campos'},f:'Domingo tem sopa pra você, de graça!'}];
