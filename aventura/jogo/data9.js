// =====================================================================  DALLARIAN — Folháurea (vila élfica onde os elfos começam), Bosque Dourado e a língua humana
{
  // ---- monstros do Bosque Dourado (desenhados por código: gpt/mobs_arcanos.py)
  Object.assign(MOBS, {
    enguia:      { n: 'Enguia Arcana',       hpM: .8, dmgM: .85, spd: 52, range: 40, r: 12, aggro: 130, cell: 112, img: 'mob_enguia',    loot: [['escama_arcana', .5], ['po_mana', .14]] },
    elemental:   { n: 'Faísca de Mana',      hpM: .9, dmgM: .95, spd: 44, range: 44, r: 13, aggro: 130, cell: 112, img: 'mob_elemental', loot: [['po_mana', .5], ['nucleo_mana', .12]] },
    serpe_ancia: { n: 'Serpe Arcana Anciã',  lv: 6, hpM: 9, dmgM: 1.6, spd: 50, range: 56, r: 24, aggro: 210, cell: 160, img: 'mob_serpe_ancia', boss: 1, resp: 120, epic: ['coroa_serpe'], loot: [['chifre_serpe', 1]] },
  });
  Object.assign(ITEMS, {
    escama_arcana: { n: 'Escama Arcana',         ic: 'escama',   type: 'junk', stack: 20, sell: 8,   q: 'p' },
    po_mana:       { n: 'Pó de Mana',            ic: 'cristal',  type: 'junk', stack: 20, sell: 10,  q: 'p' },
    nucleo_mana:   { n: 'Núcleo de Mana',        ic: 'fragmento', type: 'junk', stack: 20, sell: 30, q: 'c' },
    chifre_serpe:  { n: 'Chifre da Serpe Anciã', ic: 'presa',    type: 'junk', stack: 1,  sell: 500, q: 'u' },
    coroa_serpe:   { n: 'Coroa da Serpe Anciã',  ic: 'coroa_esmeralda', type: 'art', ilvl: 10, req: 4, hp: 26, dmg: 5, mp: 20, sell: 420, q: 'r' },
    perg_humano:   { n: 'Cartilha da Língua Comum', ic: 'bilhete', type: 'scroll', lang: 'humano', amt: 3, stack: 20, sell: 0, q: 'u', desc: 'Use para aprender palavras da língua dos humanos (+3% de fluência).' },
  });
  // ---- a língua dos humanos: os elfos já falam Sanvarês e precisam aprender a Língua Comum
  FACTIONS.humano = { n: 'Reino de Aldren', race: 'Humanos', lang: 'Língua Comum', city: 'vila', cont: 'aldren', start: 1000,
    killRegions: [], killRep: 0, killCap: 0, scroll: 'perg_humano',
    syl: ['bra', 'go', 'den', 'ter', 'mo', 'ka', 'ru', 'tal', 'ven', 'sor', 'pa', 'lim', 'dro', 'ga', 'nes', 'to', 'bur', 'fen', 'ho', 'gri', 'mal', 'que'],
    desc: 'Os humanos de Aldren: um reino de castelos, fazendas e estradas. Falam a Língua Comum — e quase nenhum deles fala Sanvarês.' };
  LANG_NODES.push(
    { id: 'h0', lang: 'humano', region: 'bosque_dourado', x: 3900, y: 640 }, { id: 'h1', lang: 'humano', region: 'pradaria', x: 1500, y: 900 },
    { id: 'h2', lang: 'humano', region: 'pradaria', x: 3300, y: 2100 }, { id: 'h3', lang: 'humano', region: 'campos', x: 1400, y: 1000 },
    { id: 'h4', lang: 'humano', region: 'trigais', x: 2600, y: 1900 }, { id: 'h5', lang: 'humano', region: 'floresta', x: 1700, y: 1500 },
    { id: 'h6', lang: 'humano', region: 'lago', x: 900, y: 1700 }, { id: 'h7', lang: 'humano', region: 'desfiladeiro', x: 2900, y: 900 });
  // ---- NPCs de Folháurea (todos Sanvari: o elfo entende, o humano não)
  Object.assign(NPCS, {
    liriel:  { n: 'Anciã Liriel', t: 'Guardiã de Folháurea', row: 18, race: 'sanvari', hi: 'Bem-vindo de volta à luz, filho do sol. As folhas douradas cantaram a sua chegada.' },
    elowen:  { n: 'Elowen', t: 'Taverneira', row: 21, race: 'sanvari', inn: 'folhaurea', shop: 'fol_taverna', hi: 'Néctar de outono e pão de mel. Descanse, a floresta espera.' },
    thalor:  { n: 'Thalor', t: 'Artesão de Arcos', row: 20, race: 'sanvari', shop: 'fol_artesao', hi: 'Arco de aprendiz, flecha de aprendiz. O resto você conquista em Valsanthar.' },
    nym:     { n: 'Nym', t: 'Alquimista', row: 22, race: 'sanvari', shop: 'fol_pocoes', hi: 'Gotas de mana e chá de folha-de-ouro. Cura quase tudo.' },
    sael:    { n: 'Sael', t: 'Mercadora', row: 16, race: 'sanvari', shop: 'fol_mercado', hi: 'Frutas, pães e bolsas costuradas à mão!' },
    vaela:   { n: 'Mestra Vaela', t: 'Mestra Arqueira', row: 19, race: 'sanvari', hi: 'Respire, mire, solte. O Bosque Dourado vai te ensinar o resto.' },
    kaelis:  { n: 'Sentinela Kaelis', t: 'Guarda de Folháurea', row: 19, race: 'sanvari', hi: 'As serpes de mana estão inquietas. Algo as atrai para o sul.' },
    orien:   { n: 'Orien', t: 'Estudioso de Línguas', row: 22, race: 'sanvari', hi: 'Os humanos falam rápido e sem música. Mas um dia você vai precisar entendê-los.' },
    ilya:    { n: 'Ilya', t: 'Mestra dos Grifos', row: 16, race: 'sanvari', flight: 'folhaurea', hi: 'Meu grifo dourado conhece o caminho para Valsanthar. Para onde?' },
  });
  FLIGHTS.folhaurea = { n: 'Folháurea', region: 'folhaurea', npc: 'ilya' };
  INNS.folhaurea = { n: 'Taverna da Folha de Ouro', region: 'folhaurea', npc: 'elowen' };
  Object.assign(SHOPS, {
    fol_artesao: [['art0c0', 0], ['art0c1', 0], ['art0c2', 0], ['art1c0', 0], ['art1c1', 0]],
    fol_pocoes:  [['pocao', 25], ['mana1', 25], ['cha', 140], ['bolsa6', 150]],
    fol_mercado: [['pao', 5], ['suco', 70], ['leite', 30], ['agua', 5], ['bolsa6', 150]],
    fol_taverna: [['pao', 5], ['suco', 70], ['agua', 5], ['cha', 140]],
  });
  if (window.TOWN_LIFE) TOWN_LIFE.folhaurea = { ids: ['cid_s1', 'cid_s3', 'cid_s5', 'cid_s7', 'cid_s9', 'cid_s11', 'cid_s13', 'cid_s15'], talk: 'sanvari', race: 'sanvari' };
  const Q = (id, giver, lv, t, txt, obj, end, extra) => ({ id, giver, lv, t, txt, obj, end, ...(extra || {}) });
  QUESTS.push(
    Q('e1', 'liriel', 1, 'O Bosque Inquieto', 'As Enguias Arcanas do Bosque Dourado, ao SUL da vila, estão bebendo a mana das árvores. Afaste 6 delas.', { type: 'kill', mob: 'enguia', n: 6 }, 'As árvores já brilham de novo. Obrigada, filho do sol.'),
    Q('e2', 'nym', 1, 'Pó de Mana', 'O pó que as Faíscas de Mana soltam vira poção. Traga 5 Pós de Mana do Bosque Dourado.', { type: 'loot', item: 'po_mana', mob: 'elemental', chance: .6, n: 5 }, 'Perfeito, ainda morno. Leve estas.', { give: [['pocao', 3], ['mana1', 2]] }),
    Q('e3', 'vaela', 2, 'Primeira Caçada', 'Arco na mão, flecha na corda. Derrube 8 Faíscas de Mana no Bosque Dourado.', { type: 'kill', mob: 'elemental', n: 8 }, 'Boa mira. Agora sim é um arqueiro de Folháurea.', { req: 'e1' }),
    Q('e4', 'elowen', 2, 'Escamas para a Lareira', 'Escamas arcanas acesas aquecem a taverna a noite toda. Traga 6 do Bosque Dourado.', { type: 'loot', item: 'escama_arcana', mob: 'enguia', chance: .6, n: 6 }, 'A lareira agradece. E eu também.', { give: [['pao', 5], ['suco', 2]] }),
    Q('e5', 'kaelis', 3, 'Patrulha do Sul', 'As enguias se juntam no fundo do Bosque Dourado. Mate 12 e veja o que as atrai.', { type: 'kill', mob: 'enguia', n: 12 }, 'Então é verdade... a Serpe Anciã acordou.', { req: 'e3' }),
    Q('e6', 'kaelis', 5, 'A Serpe Anciã', 'No canto SUDESTE do Bosque Dourado dorme a Serpe Arcana Anciã. Ela está drenando o bosque. Derrote-a (leve amigos, se puder).', { type: 'kill', mob: 'serpe_ancia', n: 1 }, 'Você derrotou a Serpe! Folháurea nunca vai esquecer.', { req: 'e5' }),
    Q('e7', 'orien', 4, 'A Língua dos Humanos', 'Os humanos de Aldren não falam Sanvarês. Cartilhas da Língua Comum aparecem no Bosque Dourado e nas terras humanas, e os monstros de lá às vezes carregam uma. Aprenda pelo menos 15% da Língua Comum.', { type: 'lang', lang: 'humano', n: 15 }, 'Hah! Já consegue pedir pão sem ofender ninguém.', { lng: ['humano', 5] }),
    Q('e9', 'thalor', 2, 'Cordas de Erva-Prata', 'Corda de arco boa se trança com erva-prata. Colha 5 no Bosque Dourado e eu faço uma para você.', { type: 'collect', item: 'erva', n: 5 }, 'Sinta a tensão dessa corda. Agora sim!', { give: [['pocao', 2]] }),
    Q('e10', 'sael', 3, 'Núcleos Brilhantes', 'Os Núcleos de Mana das Faíscas iluminam a feira à noite. Traga 4 do Bosque Dourado.', { type: 'loot', item: 'nucleo_mana', mob: 'elemental', chance: .4, n: 4 }, 'Que lindo! A feira vai brilhar a noite inteira.', { give: [['pao', 6], ['suco', 3]] }),
    Q('e11', 'vaela', 3, 'Tiro Certeiro', 'Enguias são rápidas e mudam de direção no ar. Derrube 10 sem perder a calma.', { type: 'kill', mob: 'enguia', n: 10 }, 'Mão firme, olho de águia. Estou orgulhosa.', { req: 'e3' }),
    Q('e12', 'ilya', 4, 'Asas Douradas', 'Todo filho de Folháurea precisa conhecer Valsanthar pelo céu. Voe (ou caminhe) até lá e fale com Caelan Asa-de-Sol, o mestre dos grifos.', { type: 'talk', npc: 'caelan' }, 'Ilya mandou você? Bem-vindo ao ninho dos grifos dourados.'),
    Q('e13', 'kaelis', 4, 'Faíscas Fora de Controle', 'As Faíscas de Mana estão chegando perto da vila. Apague 12 delas no Bosque Dourado.', { type: 'kill', mob: 'elemental', n: 12 }, 'A ronda está tranquila de novo. Obrigado.', { req: 'e3' }),
    Q('e14', 'orien', 5, 'Mais Palavras Humanas', 'Quinze por cento é pouco para negociar com um humano. Chegue a 30% da Língua Comum.', { type: 'lang', lang: 'humano', n: 30 }, 'Você já entende piadas humanas. Elas não são boas, mas você entende.', { req: 'e7', lng: ['humano', 5] }),
    Q('e15', 'thalor', 6, 'O Chifre da Serpe', 'O chifre da Serpe Anciã dá o melhor arco que um aprendiz pode ter. Se você a derrotar, traga o chifre para mim.', { type: 'loot', item: 'chifre_serpe', mob: 'serpe_ancia', chance: 1, n: 1 }, 'Lendário! Guarde isto, filho do sol.', { req: 'e6', give: [['art1c1', 1]] }),
    Q('e16', 'velanis', 7, 'Os Aliados Humanos', 'Os humanos de Aldren são nossos aliados, ainda que barulhentos. Vá ao castelo de Aldren e leve meus cumprimentos à Capitã Mirena.', { type: 'talk', npc: 'mirena' }, 'Um elfo de Folháurea! Seja bem-vindo a Aldren.', { req: 'e8', lng: ['humano', 5] }),
    Q('e8', 'liriel', 6, 'O Chamado de Valsanthar', 'Você cresceu, filho do sol. Vá a Valsanthar falar com a Magistra Velanis: siga para OESTE pelo Bosque Dourado, ou voe com a Ilya.', { type: 'talk', npc: 'velanis' }, 'Folháurea mandou você? Então o sol tem um novo guardião.', { req: 'e5' }),
  );
}
