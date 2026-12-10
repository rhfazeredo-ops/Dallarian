// =====================================================================  DALLARIAN — Vila de Ribeira (onde a aventura começa) e missões dos mapas novos
{
  Object.assign(NPCS, {
    odilon:   { n: 'Seu Odilon', t: 'Fazendeiro Ancião', row: 1, hi: 'Bem-vindo a Ribeira, filho. Aqui todo mundo se conhece... e todo mundo precisa de uma mão.' },
    rosalva:  { n: 'Rosalva', t: 'Taverneira', row: 11, hi: 'O Salgueiro tem sopa quente e cama macia. Senta, descansa.', inn: 'aldeia', shop: 'rib_taverna' },
    tonho:    { n: 'Tonho', t: 'Ferreiro da Vila', row: 2, hi: 'Ferro bom pra quem tá começando. Coisa fina mesmo, só lá no castelo de Aldren.', shop: 'rib_ferreiro' },
    lia:      { n: 'Lia', t: 'Curandeira', row: 3, hi: 'Machucou? Tenho poção, chá e conselho. O conselho é de graça.', shop: 'rib_pocoes' },
    zeca:     { n: 'Zeca', t: 'Mercador', row: 5, hi: 'Pão, queijo, peixe do rio e mochila pra carregar tudo!', shop: 'rib_mercado' },
    dimas:    { n: 'Dimas', t: 'Caçador', row: 4, hi: 'Os lobos andam rondando o moinho. Fica de olho na estrada.' },
    juvencio: { n: 'Juvêncio', t: 'Pescador', row: 12, hi: 'O Lago Espelhado, ao sul dos campos, tem o melhor peixe... e uns caranguejos mal-humorados.' },
    iara:     { n: 'Sargenta Iara', t: 'Guarda de Ribeira', row: 0, hi: 'Ribeira é pequena, mas é nossa. Se quer ser herói, comece por aqui.' },
    nara:     { n: 'Nara', t: 'Batedora', row: 7, hi: 'Já andei do moinho até o Desfiladeiro. Cada trigal esconde um bicho.' },
    bia:      { n: 'Bia', t: 'Mestra dos Grifos', row: 9, hi: 'Meu grifo leva você até o castelo de Aldren num instante. Pra onde vamos?', flight: 'aldeia' },
  });
  FLIGHTS.aldeia = { n: 'Vila de Ribeira', region: 'aldeia', npc: 'bia' };
  INNS.aldeia = { n: 'Taverna do Salgueiro', region: 'aldeia', npc: 'rosalva' };
  // vila = itens iniciais; castelo de Aldren = itens de nível médio (montaria só no estábulo de Aldren)
  Object.assign(SHOPS, {
    rib_ferreiro: [['art0c0', 0], ['art0c1', 0], ['art0c2', 0], ['art1c0', 0], ['art1c1', 0]],
    rib_pocoes:   [['pocao', 25], ['mana1', 25], ['bolsa6', 150]],
    rib_mercado:  [['pao', 5], ['queijo', 30], ['peixe', 70], ['agua', 5], ['leite', 30], ['suco', 70], ['bolsa6', 150]],
    rib_taverna:  [['pao', 5], ['queijo', 30], ['agua', 5], ['leite', 30], ['cha', 140]],
    brann:        [['art1c2', 0], ['art2c0', 0], ['art2c1', 0], ['art2c2', 0], ['art3c0', 0], ['art3c1', 0], ['bolsa8', 450]],
    elena:        [['pocao2', 120], ['pocao3', 400], ['mana2', 120], ['mana3', 400], ['bolsa8', 450]],
  });
  if (window.TOWN_LIFE) TOWN_LIFE.aldeia = { ids: ['cid_h1', 'cid_h3', 'cid_h5', 'cid_h7', 'cid_h9', 'cid_h11', 'cid_h13', 'cid_h15', 'cid_h17', 'cid_h19'], talk: 'humano' };
  const Q = (id, giver, lv, t, txt, obj, end, extra) => ({ id, giver, lv, t, txt, obj, end, ...(extra || {}) });
  QUESTS.push(
    // ---- Vila de Ribeira: o começo da aventura (níveis 1–7)
    Q('r1', 'odilon', 1, 'Javalis na Plantação', 'Os javalis estão revirando as lavouras dos Campos do Moinho, a LESTE da vila. Abata 6 Javalis da Mata.', { type: 'kill', mob: 'javali', n: 6 }, 'As batatas agradecem. E eu também!'),
    Q('r2', 'lia', 1, 'Erva para a Curandeira', 'A erva-prata brilha no meio do mato dos Campos do Moinho. Me traga 5 que eu faço chá pra vila inteira.', { type: 'collect', item: 'erva', n: 5 }, 'Que cheirinho bom. Leve estas poções.', { give: [['pocao', 3]] }),
    Q('r3', 'dimas', 2, 'Lobos do Moinho', 'Os lobos rondam o moinho à noite. Vá aos Campos do Moinho e mate 8 Lobos Cinzentos.', { type: 'kill', mob: 'lobo', n: 8 }, 'Agora o moleiro dorme em paz.', { req: 'r1' }),
    Q('r4', 'iara', 2, 'Patrulha do Riacho', 'Aranhas tomaram as Ruínas do Riacho, ao NORTE da vila. Limpe a trilha: 8 Aranhas de Musgo.', { type: 'kill', mob: 'aranha', n: 8 }, 'Belo trabalho, recruta. Você leva jeito.'),
    Q('r5', 'rosalva', 3, 'Sopa da Casa', 'Minha sopa de domingo leva banha de javali. Traga 5 Presas de Javali dos Campos (o açougueiro troca por banha).', { type: 'loot', item: 'presa_javali', mob: 'javali', chance: .55, n: 5 }, 'Domingo tem sopa pra você, de graça!', { give: [['pao', 5], ['leite', 3]] }),
    Q('r6', 'juvencio', 4, 'Caranguejos no Lago', 'Os caranguejos do Lago Espelhado (SUL dos Campos do Moinho) cortam minhas redes. Mate 8.', { type: 'kill', mob: 'caranguejo', n: 8 }, 'Minhas redes voltaram inteiras!', { give: [['peixe', 3]] }),
    Q('r7', 'juvencio', 5, 'Lodosos na Margem', 'Uns bichos de lodo saem da água do Lago Espelhado e roubam os peixes. Mate 8 Lodosos.', { type: 'kill', mob: 'lodoso', n: 8 }, 'Hah! O lago é dos pescadores de novo.', { req: 'r6' }),
    Q('r8', 'tonho', 5, 'Presas para o Ferreiro', 'Presa de javali dá cabo de faca. Os javalis dos Trigais da Encruzilhada (a leste dos Campos) são os maiores. Traga 6.', { type: 'loot', item: 'presa_javali', mob: 'javali', chance: .55, n: 6 }, 'Essas viram coisa bonita.'),
    Q('r9', 'nara', 5, 'Lagartos no Trigal', 'Lagartos-vela desceram do Desfiladeiro e se esconderam nos Trigais da Encruzilhada. Mate 8.', { type: 'kill', mob: 'lagarto', n: 8 }, 'O trigo agradece. Os lagartos, nem tanto.'),
    Q('r10', 'iara', 6, 'A Estrada para Aldren', 'Você já é maior que Ribeira. Vá ao castelo de Aldren falar com a Capitã Mirena: siga pelos Trigais e suba o Desfiladeiro — ou voe com a Bia.', { type: 'talk', npc: 'mirena' }, 'Então você é o herói de Ribeira! Bem-vindo a Aldren.', { req: 'r4' }),
    // ---- missões secundárias dos mapas novos
    Q('n1', 'yorik', 6, 'Javalis dos Cervos', 'Ao NORTE da Floresta fica o Bosque dos Cervos. Os javalis de lá estão espantando a caça. Mate 10.', { type: 'kill', mob: 'javali', n: 10 }, 'Os cervos voltaram a pastar. Que bonito.'),
    Q('n2', 'yorik', 7, 'Teias entre os Cervos', 'Aranhas tecem teias entre as árvores do Bosque dos Cervos. Mate 10 antes que peguem um filhote.', { type: 'kill', mob: 'aranha', n: 10 }, 'Bosque limpo. Obrigado, caçador.', { req: 'n1' }),
    Q('n3', 'tobias', 16, 'Cogumelos do Charco', 'Dizem que no Charco das Brumas, a OESTE do Pântano, o cogumelo-lume cresce em dobro. Traga 8.', { type: 'collect', item: 'cogumelo', n: 8 }, 'Com isso a Marta nunca mais adoece!'),
    Q('n4', 'mirena', 17, 'Sombras no Charco', 'Aranhas sombrias atravessam o Charco das Brumas rumo ao Pântano. Mate 10.', { type: 'kill', mob: 'aranha_sombria', n: 10 }, 'Menos sombra na estrada. Bom.'),
    Q('n5', 'marisa', 18, 'Conchas e Pinças', 'A LESTE da Costa fica a Praia das Conchas, cheia de caranguejos gigantes. Mate 12.', { type: 'kill', mob: 'caranguejo', n: 12 }, 'Agora dá pra catar concha em paz!'),
    Q('n6', 'marisa', 19, 'Lodo do Mar', 'Lodosos do mar se arrastam pela Praia das Conchas. Mate 10.', { type: 'kill', mob: 'lodoso_mar', n: 10 }, 'A areia voltou a ser branca.', { req: 'n5' }),
    Q('n7', 'mirena', 21, 'A Mata Sombria', 'Ao NORTE do Bosque Sombrio a mata fica ainda mais escura. Lobos sombrios saem de lá. Mate 12.', { type: 'kill', mob: 'lobo_sombrio', n: 12 }, 'Aldren deve mais essa a você.'),
    Q('n8', 'elena', 22, 'Veneno da Escuridão', 'As aranhas da Mata Sombria têm um veneno que vira remédio forte. Mate 10 para eu estudar.', { type: 'kill', mob: 'aranha_sombria', n: 10 }, 'A Luz te guarde. Leve estas poções.', { give: [['pocao3', 2]] }),
    Q('n9', 'doran', 25, 'Golems do Cume', 'No Cume dos Ventos, ao NORTE dos Picos, há golems de pedra iguais aos de Velmor. Derrube 10 e me conte tudo.', { type: 'kill', mob: 'golem', n: 10 }, 'Fascinante! Velmor era maior do que eu pensava.'),
    Q('n10', 'sigrid', 26, 'Escorpiões no Vento', 'Escorpiões rubros sobem o Cume dos Ventos. Mate 10 antes que cheguem ao Posto da Geada.', { type: 'kill', mob: 'escorpiao_rubro', n: 10 }, 'Hm. Você ainda está vivo. Impressionante.'),
    Q('n11', 'sigrid', 27, 'Lobos da Geleira', 'A OESTE dos Picos fica a Geleira Funda. A alcateia de gelo de lá é a mais feroz. Mate 12.', { type: 'kill', mob: 'lobo_gelo', n: 12 }, 'Vou contar essa história na fogueira.'),
    Q('n12', 'thorvald', 28, 'Cristais da Geleira', 'Os grifos adoram mastigar cristal de gelo. Traga 8 da Geleira Funda.', { type: 'collect', item: 'cristal', n: 8 }, 'Olha como eles ficam felizes!'),
    Q('n13', 'ysolda', 29, 'Salamandras da Caldeira', 'Ao NORTE dos Cumes de Cinza borbulha a Caldeira de Brasa. As salamandras de lá têm o melhor fogo. Mate 12.', { type: 'kill', mob: 'salamandra', n: 12 }, 'Esse fogo vai forjar maravilhas.'),
    Q('n14', 'ysolda', 30, 'Coração de Magma', 'Os golems de magma da Caldeira guardam o calor mais puro do vulcão. Derrube 8.', { type: 'kill', mob: 'golem_magma', n: 8 }, 'Você é mais duro que o meu aço.', { req: 'n13' }),
  );
}
