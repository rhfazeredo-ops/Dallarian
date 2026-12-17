// =====================================================================  PERGAMINHOS DE DALLARIAN (dez/2026, pedido do dono)
// 78 pergaminhos espalhados pelo mundo: curiosidades, lendas e histórias. Alguns são séries (parte 1..4).
// onde = região (fica no chão, brilhando) ou 'bau' (só sai de baú amaldiçoado dos eventos de mapa).
// Lidos ficam guardados em Coleção → Lendas. Todos encontrados = conquista "Guardião do Saber" + montaria Lobo Espectral do Saber.
(function () {
  const L = window.PERGAMINHOS = [];
  const P = (id, serie, parte, total, t, txt, onde) => L.push({ id, serie, parte, total, t, txt, onde });
  // ---------------------------------------------------------------- A Queda de Velmor (4)
  P('velmor1', 'A Queda de Velmor', 1, 4, 'O Reino Prateado', "Antes de Aldren existir, havia Velmor: um reino de torres prateadas e reis que usavam uma coroa feita de luz da lua. Diziam que enquanto a coroa brilhasse, nenhum dragão voaria sobre o reino.", 'ruinas');
  P('velmor2', 'A Queda de Velmor', 2, 4, 'O Rei Que Duvidou', "O último rei de Velmor achou que os dragões eram lenda. Mandou derreter metade da coroa para pagar uma guerra contra os vizinhos. Naquela mesma noite, as estrelas do norte se apagaram uma a uma.", 'campos');
  P('velmor3', 'A Queda de Velmor', 3, 4, 'A Noite da Asa', "Nyxaros veio com o eclipse. Em uma noite, Velmor queimou do palácio ao último moinho. Os sobreviventes fugiram para o sul e fundaram uma vila pequena às margens de um rio. Chamaram-na Aldren: 'o que restou'.", 'bau');
  P('velmor4', 'A Queda de Velmor', 4, 4, 'A Coroa Partida', "Os cavaleiros da Ordem esconderam o que sobrou da coroa nas ruínas, como tranca contra o dragão. Juraram que um dia alguém voltaria para fechar o que o rei abriu. A pedra do juramento ainda está lá, coberta de musgo.", 'cinzas');
  // ---------------------------------------------------------------- Crônica da Primeira Asa (4)
  P('asa1', 'Crônica da Primeira Asa', 1, 4, 'O Ovo de Obsidiana', "Os Gor contam que Nyxaros nasceu de um ovo de pedra negra achado no fundo de um vulcão. O xamã que o achou ouviu o ovo cantar e o levou para casa. A aldeia dele não existe mais.", 'caldeira');
  P('asa2', 'Crônica da Primeira Asa', 2, 4, 'Escamas Que Bebem Luz', "As escamas de Nyxaros não refletem nada. Elas bebem a luz. Por isso, quando ele voa, o dia fica cinza por baixo dele, como um eclipse que anda.", 'bau');
  P('asa3', 'Crônica da Primeira Asa', 3, 4, 'Os Cem Matadores', "Mil anos atrás, cem matadores de dragão entraram no covil dos Cumes de Cinza. Um só saiu, com a Lança Rubra quebrada nas mãos. Ele nunca contou o que viu lá dentro. Só pediu que forjassem a lança de novo.", 'picos');
  P('asa4', 'Crônica da Primeira Asa', 4, 4, 'O Sono do Dragão', "Ferido pela Lança Rubra, Nyxaros dormiu. Mas dragão não morre de sono: ele espera. A Ordem deixou escrito em todas as suas portas: 'Quando o pó de sombra voltar aos moinhos, a Asa está acordando'.", 'geleira');
  // ---------------------------------------------------------------- O Pacto das Três Raças (3)
  P('pacto1', 'O Pacto das Três Raças', 1, 3, 'A Fronteira Dividida', "Gor, elfos lunares e Sanvari brigaram por séculos pela mesma floresta. Cada povo dizia que as árvores eram suas. As árvores, dizem os druidas, achavam graça.", 'outono');
  P('pacto2', 'O Pacto das Três Raças', 2, 3, 'A Noite Sem Lua', "Numa noite sem lua, uma coisa sem forma saiu da Fenda e engoliu três aldeias, uma de cada povo. No dia seguinte, os três chefes se encontraram pela primeira vez sem espadas.", 'bau');
  P('pacto3', 'O Pacto das Três Raças', 3, 3, 'O Juramento do Farol', "Eles juraram vigiar juntos a fronteira do nordeste e acenderam um farol que nunca podia apagar. O juramento foi escrito em três línguas na base da torre. A torre ainda está de pé — o farol, nem sempre.", 'vigia_lunar');
  // ---------------------------------------------------------------- Diário de um Mestre de Grifos (3)
  P('grifo1', 'Diário de um Mestre de Grifos', 1, 3, 'Primeiro Voo', "Dia 1. O grifo me mordeu três vezes antes de aceitar a sela. Na quarta, me levou até as nuvens e me soltou lá em cima. Pegou de volta antes do chão. Acho que foi brincadeira.", 'pradaria');
  P('grifo2', 'Diário de um Mestre de Grifos', 2, 3, 'Ração de Grifo', "Dia 40. Grifo não come pão. Grifo não come cenoura. Grifo come peixe, carne seca e, aparentemente, o meu chapéu favorito.", 'costa');
  P('grifo3', 'Diário de um Mestre de Grifos', 3, 3, 'O Grifo Velho', "Dia 3.000. Meu grifo está velho demais para voar longe. Hoje ele me levou só até a colina e ficamos vendo o pôr do sol. Foi o melhor voo de todos.", 'bau');
  // ---------------------------------------------------------------- Canções de Rakk'Gor (2)
  P('gor1', "Canções de Rakk'Gor", 1, 2, 'Canção do Tambor', "Os Gor tocam o tambor do clã quando alguém nasce, quando alguém morre e quando o jantar está pronto. Visitantes costumam ficar muito confusos.", 'passo_brasas');
  P('gor2', "Canções de Rakk'Gor", 2, 2, 'Por Que os Gor São Vermelhos', "Diz a lenda que os primeiros Gor se banharam na lava de um vulcão para provar coragem. Os mais velhos juram que é verdade. Os mais novos juram que é só sol demais.", 'bau');
  // ---------------------------------------------------------------- O Sono do Sem-Nome (4)
  P('semnome1', 'O Sono do Sem-Nome', 1, 4, 'O Que Come Nomes', "Antes do mundo ter mapas, existia uma coisa que comia nomes. Tudo o que ela tocava deixava de ter sido. Ninguém sabe como ela era, porque ninguém que a viu sobrou para contar.", 'abismo');
  P('semnome2', 'O Sono do Sem-Nome', 2, 4, 'O Nome Tirado', "Os antigos não conseguiram vencê-la. Então fizeram o único truque possível: tiraram o nome dela. Sem nome, ninguém podia chamá-la — e o que não é chamado não volta.", 'bau');
  P('semnome3', 'O Sono do Sem-Nome', 3, 4, 'A Cicatriz', "As Terras Partidas são a cicatriz da prisão. Os vigias dizem que, nas noites mais frias, dá para ouvir alguém tentando lembrar o próprio nome do outro lado.", 'partidas');
  P('semnome4', 'O Sono do Sem-Nome', 4, 4, 'Um Aviso', "Se um dia você ouvir alguém dizer uma palavra que não existe, não repita. Não escreva. Não pense nela de novo. Algumas portas abrem por dentro.", 'bau');
  // ---------------------------------------------------------------- Receitas da Taverna (2)
  P('taverna1', 'Receitas da Taverna', 1, 2, 'Ensopado do Aventureiro', "Um javali, três cenouras, uma cebola e o que sobrou na mochila de quem pediu. Ferver até alguém reclamar. Servir com pão duro e uma história exagerada.", 'trigais');
  P('taverna2', 'Receitas da Taverna', 2, 2, 'Cerveja de Mel dos Anões', "Mel das abelhas da montanha, água da geleira e uma pitada de paciência. A receita original pede 'um barril de coragem', mas ninguém sabe o que isso significa.", 'bau');
  // ---------------------------------------------------------------- Lendas de Brumamar (3)
  P('mar1', 'Lendas de Brumamar', 1, 3, 'A Ilha Que Some', "Os pescadores juram que existe uma ilha que só aparece na neblina. Quem desembarca lá volta anos depois, sem envelhecer um dia, e não lembra de nada.", 'praia');
  P('mar2', 'Lendas de Brumamar', 2, 3, 'A Sereia do Recife', "Quando a sereia do recife canta, os barcos acham o caminho entre os corais. Os capitães deixam uma concha no cais antes de cada viagem, como agradecimento.", 'recife');
  P('mar3', 'Lendas de Brumamar', 3, 3, 'O Mapa do Capitão Ivo', "O velho Ivo diz que tem o mapa da Ilha Perdida. Quando perguntam por que não vai até lá, ele responde: 'Porque ainda não é a hora'. Ninguém sabe que hora é essa.", 'bau');
  // ---------------------------------------------------------------- curiosidades (29)
  P('c_lobos', null, 1, 1, 'Por Que os Lobos Uivam', "Os pastores da pradaria dizem que os lobos uivam para contar à lua onde estão os filhotes. Por isso nunca se deve imitar um uivo: a lua pode se confundir.", 'campos');
  P('c_moinho', null, 1, 1, 'O Moinho Mais Velho', "O moinho dos Campos tem mais de trezentos anos. As pás foram trocadas onze vezes, as paredes nove, o telhado vinte. Mesmo assim, todo mundo concorda que é o mesmo moinho.", 'riacho');
  P('c_javali', null, 1, 1, 'Javalis Não Sobem Árvores', "Um ditado de Ribeira: 'Na dúvida, suba numa árvore'. Os javalis da mata nunca aprenderam a escalar. Os aventureiros espertos aprenderam rápido.", 'lago');
  P('c_aranha', null, 1, 1, 'Seda de Aranha de Musgo', "A seda das aranhas de musgo é tão forte que os elfos fazem cordas de arco com ela. O difícil é convencer a aranha a emprestar.", 'cervos');
  P('c_dourado', null, 1, 1, 'A Fonte Dourada', "No Bosque Dourado existe uma fonte que guarda séculos de luz do sol. Os Sanvari dizem que quem beber dela nunca mais sente frio — nem saudade.", 'bosque_dourado');
  P('c_sanvari', null, 1, 1, 'Os Elfos do Sol', "Os Sanvari dormem pouco e acordam antes do sol, para cumprimentá-lo. Um Sanvari atrasado é visto como alguém muito, muito triste.", 'valsanthar');
  P('c_salteador', null, 1, 1, 'Código dos Salteadores', "Até os salteadores têm regras: nunca roubar de quem não tem nada, nunca atacar na lua cheia e nunca, jamais, comer o último pedaço de pão sem perguntar.", 'salteadores');
  P('c_escorpiao', null, 1, 1, 'A Escorpiã-Mãe', "No desfiladeiro mora uma escorpiã do tamanho de uma carroça. Os viajantes deixam pedras brilhantes na beira do caminho para ela. Dizem que ela gosta de coisas que brilham.", 'desfiladeiro');
  P('c_hiena', null, 1, 1, 'A Risada da Savana', "As hienas da savana riem quando estão com medo, não quando estão felizes. Se você ouvir muitas risadas juntas, é melhor ter medo também.", 'savana');
  P('c_brumas', null, 1, 1, 'O Charco das Brumas', "A neblina do charco tem cheiro de chuva e de pão quente. Ninguém sabe por quê. Os moradores dizem que é a bruma tentando convencer as pessoas a entrar.", 'charco');
  P('c_lodoso', null, 1, 1, 'Do Que São Feitos os Lodosos', "Os lodosos são feitos de lama, folha podre e o que mais cair no pântano. Já acharam um com uma bota inteira dentro. A bota estava em ótimo estado.", 'pantano');
  P('c_lobisomem', null, 1, 1, 'O Bosque Sombrio', "No Bosque Sombrio a lua cheia dura três noites, não uma. Os caçadores de lá carregam balas de prata, sinos e, por garantia, um pouco de alho.", 'bosque');
  P('c_mata', null, 1, 1, 'Olhos na Mata', "Na Mata Sombria, se você contar os olhos brilhando no escuro e o número for ímpar, alguém está piscando. Se for par, corra.", 'mata');
  P('c_vento', null, 1, 1, 'O Ladrão de Ventos', "Dizem que no Cume dos Ventos um homem engarrafava o vento para vender nas cidades sem ar fresco. Até hoje, quando o vento para de repente, os moradores trancam as garrafas.", 'cume');
  P('c_golem', null, 1, 1, 'Golens Não Dormem', "Os golens de pedra não dormem, não comem e não esquecem. Um golem das ruínas ainda guarda uma porta que não existe mais há cem anos.", 'ruinas');
  P('c_lunar', null, 1, 1, 'O Poço da Lua', "Os elfos lunares dizem que o Poço da Lua de Lunária guarda o reflexo de todas as luas que já existiram. Quem olhar fundo demais pode ver uma lua que ainda vai nascer.", 'clareira_lua');
  P('c_vagalume', null, 1, 1, 'Vagalumes São Estrelas Pequenas', "As crianças lunares aprendem que os vagalumes são estrelas que caíram cedo demais e estão treinando para voltar ao céu.", 'vagalumes');
  P('c_cristal', null, 1, 1, 'Cristais Que Cantam', "Na Floresta de Cristal, cada pedra canta uma nota. Os elfos afinam a floresta inteira uma vez por ano. Leva três dias e ninguém pode espirrar.", 'cristal');
  P('c_afogado', null, 1, 1, 'Os Sinos do Lago', "No Cemitério Afogado, os sinos da igreja afundada às vezes tocam sozinhos. Os pescadores contam as badaladas: três significa tempestade; sete, que alguém vai casar.", 'cemiterio');
  P('c_brasas', null, 1, 1, 'O Passo das Brasas', "A estrada do Passo das Brasas é quente o ano inteiro. Os mercadores assam pão nas pedras do caminho e vendem do outro lado ainda quentinho.", 'orla_esmeralda');
  P('c_selva', null, 1, 1, 'O Ídolo de Jade', "Na Selva Esmeralda, um ídolo de pedra olha para o leste há mil anos. Ninguém sabe o que ele está esperando. Os macacos fazem silêncio quando passam perto dele.", 'selva');
  P('c_vidro', null, 1, 1, 'Por Que o Deserto É de Vidro', "Dizem que o Deserto de Vidro era um deserto comum até um raio de Tyrvax cair nele. A areia virou vidro, e o vidro guardou o raio. Por isso as miragens de lá faíscam.", 'vidro');
  P('c_mangue', null, 1, 1, 'Vozes no Mangue', "No Mangue Assombrado, nunca responda quando chamarem seu nome. Os barqueiros de lá têm apelidos falsos — por precaução.", 'mangue');
  P('c_ossos', null, 1, 1, 'O Rei Que Protegeu o Vale', "O Vale dos Ossos tem esse nome por causa de uma batalha antiga em que um rei enfrentou um dragão de ossos para salvar as crianças do vale. O rei venceu. Ninguém sabe o nome dele.", 'ossos');
  P('c_fungos', null, 1, 1, 'Cogumelos Que Conversam', "Os cogumelos gigantes da planície se comunicam pelas raízes. Um druida passou um ano ouvindo e descobriu que eles falam, quase sempre, sobre a chuva.", 'fungos');
  P('c_trono', null, 1, 1, 'Tyrvax, o Dragão do Raio', "Tyrvax não é mau: só não gosta de visitas. Ele dorme no Trono da Tempestade e acorda cada vez que alguém grita o nome dele. Por isso, por lá, ninguém grita.", 'trono');
  P('c_mapas', null, 1, 1, 'O Cartógrafo Perdido', "Um cartógrafo de Aldren passou a vida desenhando o mundo inteiro. No último mapa dele há uma ilha no meio do mar com uma única palavra escrita: 'casa'.", 'bau');
  P('c_estatuas', null, 1, 1, 'As Estátuas de Reviver', "As estátuas aladas espalhadas pelo mundo foram feitas pela Ordem para que nenhum herói morresse longe de casa. Ninguém sabe como funcionam. Elas também não explicam.", 'bau');
  P('c_aventureiro', null, 1, 1, 'Conselho de um Velho Aventureiro', "Nunca entre numa dungeon de estômago vazio, nunca abra um baú que sussurra e nunca, em hipótese alguma, empreste dinheiro a um goblin.", 'bau');

  // ---------------------------------------------------------------- Heróis: Os Quatro do Juramento (4)
  P('her1', 'Os Quatro do Juramento', 1, 4, 'Aldric, o Escudo de Aldren', "Aldric era ferreiro antes de ser cavaleiro. Diz que aprendeu a lutar consertando as armaduras dos outros e vendo onde elas quebravam. Seu escudo tem trinta e sete amassados, e ele sabe a história de cada um.", 'floresta');
  P('her2', 'Os Quatro do Juramento', 2, 4, 'Seraphine, a Luz Teimosa', "Seraphine foi expulsa do templo por curar um ladrão ferido sem pedir permissão ao sumo-sacerdote. Até hoje ela diz que faria de novo. O ladrão virou o cozinheiro do templo.", 'aldeia');
  P('her3', 'Os Quatro do Juramento', 3, 4, 'Lyssa, Pena de Lua', "Lyssa nasceu numa noite de lua nova, o que entre os elfos lunares é sinal de alguém que enxerga no escuro do coração dos outros. Ela fala pouco, erra pouco e nunca esquece um favor.", 'vagalumes');
  P('her4', 'Os Quatro do Juramento', 4, 4, 'Thorgar, Punho de Rakk', "Thorgar perdeu a luta pela chefia do clã de propósito, para não ter que ficar parado num trono. 'Chefe não viaja', explicou. Os Gor ainda discutem se isso foi sabedoria ou preguiça.", 'bau');
  // ---------------------------------------------------------------- Heróis do Leste (4)
  P('les1', 'Os Viajantes do Leste', 1, 4, 'Aerin, Lâmina do Vento', "Aerin cruzou o Deserto de Vidro descalça para provar que o vento a guiava. Chegou com os pés cortados e um sorriso enorme. Desde então ninguém aposta contra ela.", 'sahrim');
  P('les2', 'Os Viajantes do Leste', 2, 4, 'Rhaz, o Colosso Manso', "Rhaz é o maior guerreiro do leste e tem medo de galinhas. Ele jura que foi atacado por uma quando criança. Ninguém tem coragem de rir na frente dele.", 'amanhecer');
  P('les3', 'Os Viajantes do Leste', 3, 4, 'Ozren, Que Lê as Estrelas', "Ozren mapeou cada estrela do céu do leste e descobriu que uma delas se move contra as outras. Ele não conta para ninguém o que acha que ela é.", 'bau');
  P('les4', 'Os Viajantes do Leste', 4, 4, 'Sola, a Chama do Amanhecer', "Sola acende uma vela toda manhã por cada vila que a Fenda engoliu. No ano passado eram onze velas. Este ano, ela comprou uma caixa nova.", 'abismo');
  // ---------------------------------------------------------------- Raças de Dallarian (4)
  P('raca1', 'Povos de Dallarian', 1, 4, 'Os Humanos de Aldren', "Os humanos não têm a magia dos elfos nem a força dos Gor. O que têm é teimosia: reconstruíram Aldren quatro vezes, e quatro vezes chamaram de 'a última'.", 'vila');
  P('raca2', 'Povos de Dallarian', 2, 4, 'Os Sanvari, Elfos do Sol', "Os Sanvari guardam a memória das árvores. Cada criança ganha uma semente ao nascer, e a árvore cresce junto com ela. Quando um Sanvari morre, a árvore floresce uma última vez.", 'folhaurea');
  P('raca3', 'Povos de Dallarian', 3, 4, 'Os Elfos da Lua', "Os elfos lunares dormem de dia e cantam de noite. Seus druidas podem virar lobo, urso ou coruja, mas dizem que o difícil não é virar bicho: é lembrar de voltar.", 'lunaria');
  P('raca4', 'Povos de Dallarian', 4, 4, 'Os Gor', "Os Gor contam a idade pelas cicatrizes, não pelos anos. Um Gor sem cicatriz é chamado de 'ovo'. Um Gor com cicatriz demais é chamado de 'tio'.", 'rakkgor');
  // ---------------------------------------------------------------- Vilarejos (4)
  P('vil1', 'Vilas e Cidades', 1, 4, 'Ribeira, Onde Tudo Começa', "Ribeira tem um poço, uma taverna e um velho que diz ter treinado todos os heróis da região. Ninguém confirma, mas ninguém desmente: ele faz o melhor pão da vila.", 'aldeia');
  P('vil2', 'Vilas e Cidades', 2, 4, 'Brumamar, a Cidade das Velas', "Em Brumamar cada casa deixa uma vela na janela para os barcos que ainda não voltaram. Em noites de tempestade, a cidade inteira brilha como um farol.", 'porto');
  P('vil3', 'Vilas e Cidades', 3, 4, "Rakk'Gor, a Fortaleza Vermelha", "As muralhas de Rakk'Gor foram feitas com as pedras de cada inimigo que tentou invadir. Os Gor dizem que a muralha cresce sozinha — basta alguém ser burro o bastante.", 'bau');
  P('vil4', 'Vilas e Cidades', 4, 4, 'Sahrim, o Oásis Que Anda', "O Oásis de Sahrim muda de lugar a cada cem anos, seguindo uma água que corre debaixo da areia. Os mercadores levam tendas, camelos e, por precaução, a vila inteira junto.", 'sahrim');
  // ---------------------------------------------------------------- Chefes e elites (6)
  P('che1', 'Bestiário dos Chefes', 1, 4, 'O Lobo Rei', "O Lobo Rei não nasceu grande: cresceu comendo os lobos que desafiaram a matilha dele. Os caçadores dizem que ele ainda guarda os dentes de cada um no covil.", 'pradaria');
  P('che2', 'Bestiário dos Chefes', 2, 4, 'Kragmor, o Colosso de Brasa', "Kragmor foi feito pelos ferreiros anões para proteger a Forja. Os ferreiros sumiram. Kragmor continua protegendo — só que agora de todo mundo.", 'caldeira');
  P('che3', 'Bestiário dos Chefes', 3, 4, 'Sahrûn, a Mãe-Duna', "Sahrûn dorme debaixo do deserto, e as dunas são as costas dela respirando. Quando o chão treme no Deserto de Vidro, os guias param e esperam em silêncio.", 'bau');
  P('che4', 'Bestiário dos Chefes', 4, 4, 'Nyxalra, a Devoradora do Vazio', "Nyxalra é irmã de Nyxaros, mas nasceu do lado de lá da Fenda. Onde ela passa, as sombras ficam com fome. Alguns estudiosos acham que ela escuta o Sem-Nome.", 'bau');
  P('eli1', 'Elites Temidas', 1, 2, 'O Capataz Grosk', "Grosk era o maior minerador das Minas Esquecidas, até que achou um veio de ouro e decidiu que todo mundo que entrasse era ladrão. Já faz trinta anos que ele não sai de lá.", 'riacho');
  P('eli2', 'Elites Temidas', 2, 2, 'O Golem Ancião', "O Golem Ancião é o primeiro golem de Velmor. Tem musgo nos ombros, ninhos de passarinho na cabeça e uma única ordem gravada no peito, que ninguém mais consegue ler.", 'bau');
  // ---------------------------------------------------------------- Lendas do mundo (2)
  P('mun1', 'A Criação de Dallarian', 1, 2, 'O Continente Que Sonha', "Os anciões dizem que Dallarian é um gigante dormindo, e que as montanhas são os joelhos dele. Quando há terremoto, é só ele se ajeitando na cama.", 'cume');
  P('mun2', 'A Criação de Dallarian', 2, 2, 'As Duas Luas', "No começo havia duas luas: uma de prata e uma de ouro. A de ouro caiu e virou o sol dos Sanvari. A de prata ficou sozinha, e por isso os elfos lunares cantam para ela todas as noites.", 'bau');
  // ---------------------------------------------------------------- itens/montaria/conquista
  for (const G of L) ITEMS['pg_' + G.id] = { n: 'Pergaminho: ' + G.t, ic: 'pg_item', type: 'cronica', pg: G.id, q: G.serie ? 'e' : 'r', soul: 1,
    desc: (G.serie ? `${G.serie}, parte ${G.parte} de ${G.total}. ` : 'Um pergaminho antigo. ') + 'Leia para guardá-lo em Coleção → Lendas.' };
  window.PERG_TOTAL = L.length;
  const lobo = { n: 'Rédeas do Lobo Espectral do Saber', ic: 'lobo_saber', type: 'mount', mt: 16, spd: 1.3, stack: 1, sell: 0, q: 'l', req: 1, soul: 1,
    desc: 'Um lobo feito de luz e tinta antiga, que só aparece para quem leu todos os pergaminhos de Dallarian. Corre em silêncio e nunca se perde.' };
  ITEMS.redea_lobo_saber = lobo;
})();

// ---------------------------------------------------------------- Lunária 2 (dez/2026): só elfos da lua, civis um pouco menores e mais gente
(function () {
  const L = window.TOWN_LIFE && TOWN_LIFE.lunaria; if (L) { L.race = 'lua'; L.max = 14; }
  const S = window.NPC_SHEET; if (S && S.sc) for (const id in S.ids) if (/^n90_(l2_|e3$|e4$)/.test(id)) { const k = S.ids[id]; S.sc[k] = (S.sc[k] || 1) * .86; }
})();

// ---------------------------------------------------------------- vendedores de montaria da raça de cada vila (dono, dez/2026)
// Folháurea (elfos do sol): Sylvara vende as aves-do-sol (no lugar do Aerion). Lunária (elfos noturnos): Shalanis, elfa noturna, vende os sabres.
// Rakk'Gor: Kharn (Gor) com os lobos. Ribeira: Rolan (humano) com os cavalos.
(function () {
  const tigres = SHOPS.sylvara;
  SHOPS.sylvara = SHOPS.aerion; Object.assign(NPCS.sylvara, { t: 'Criadora de Aves-do-Sol', race: 'sanvari', icone: '🦚',
    hi: 'As aves-do-sol de Folháurea só deixam montar quem tem paciência. Quer ver as minhas?' });
  SHOPS.shalanis = tigres;
  NPCS.shalanis = { n: 'Shalanis Garra-da-Lua', t: 'Domadora de Sabres', icone: '🐯', shop: 'shalanis',
    hi: 'Os sabres de Lunária escolhem o cavaleiro, não o contrário. Chegue devagar... e veja se algum deles gosta de você.' };
  NPC_IDS_EXTRA.shalanis = 'n90_e3'; (window.NPC_FIXO = window.NPC_FIXO || []).push('shalanis');   // fica onde eu pus (entre as tendas, fora dos telhados)
  Object.assign(NPC_MUDA, { sylvara: ['folhaurea', 2900, 1700], aerion: ['__nenhum', 0, 0], shalanis: ['lunaria', 2010, 1960] });
})();

(window.NPC_FIXO = window.NPC_FIXO || []).push('aldric_vila');   // pátio do castelo, logo depois do portão (dono, dez/2026)
