// =====================================================================  PERGAMINHOS DE DALLARIAN (dez/2026, pedido do dono)
// 54 pergaminhos espalhados pelo mundo: curiosidades, lendas e histórias. Alguns são séries (parte 1..4).
// onde = região (fica no chão, brilhando) ou 'bau' (só sai de baú amaldiçoado dos eventos de mapa).
// Lidos ficam guardados em Coleção → Pergaminhos. Todos encontrados = conquista "Guardião do Saber" + montaria Lobo Espectral do Saber.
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
  // ---------------------------------------------------------------- itens/montaria/conquista
  for (const G of L) ITEMS['pg_' + G.id] = { n: 'Pergaminho: ' + G.t, ic: 'pg_item', type: 'cronica', pg: G.id, q: G.serie ? 'e' : 'r', soul: 1,
    desc: (G.serie ? `${G.serie}, parte ${G.parte} de ${G.total}. ` : 'Um pergaminho antigo. ') + 'Leia para guardá-lo em Coleção → Crônicas.' };
  window.PERG_TOTAL = L.length;
  const lobo = { n: 'Rédeas do Lobo Espectral do Saber', ic: 'lobo_saber', type: 'mount', mt: 16, spd: 1.3, stack: 1, sell: 0, q: 'l', req: 1, soul: 1,
    desc: 'Um lobo feito de luz e tinta antiga, que só aparece para quem leu todos os pergaminhos de Dallarian. Corre em silêncio e nunca se perde.' };
  ITEMS.redea_lobo_saber = lobo;
})();
