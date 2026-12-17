// =====================================================================  DALLARIAN — facções (Sanvari e Gor), línguas e reputação
{
  window.REP_TIERS = [
    { n: 'Desconfiado', at: 0, c: '#ff7a5c' }, { n: 'Neutro', at: 1000, c: '#ffd23a' }, { n: 'Amistoso', at: 3000, c: '#7fe07f' },
    { n: 'Honrado', at: 6000, c: '#3fdc4a' }, { n: 'Reverenciado', at: 10000, c: '#4a8cff' }, { n: 'Exaltado', at: 16000, c: '#b768f0' },
  ];
  window.FACTIONS = {
    sanvari: { n: 'Sanvari de Valsanthar', race: 'Sanvari', lang: 'Sanvarês', city: 'folhaurea', cont: 'aldren', start: 1000,
      killRegions: ['savana', 'costa', 'bosque', 'ruinas', 'cinzas'], killRep: 5, killCap: 6000, scroll: 'perg_sanvari',
      syl: ['sha', 'lor', 'an', 'thel', 'ra', 'quel', 'dor', 'ei', 'na', 'sil', 'ash', 'vel', 'ae', 'rin', 'dal', 'ith', 'sor', 'el', 'mar', 'nae', 'thas', 'bel'],
      desc: 'Elfos do sol de pele clara e olhos verdes como chama. Hoje vivem em Folháurea, a vila élfica ao norte do Bosque Dourado (a velha Valsanthar virou floresta). Orgulhosos, mas aliados dos humanos — se você falar a língua deles.' },
    gor: { n: "Clãs Gor de Rakk'Gor", race: 'Gor', lang: 'Gorak', city: 'rakkgor', cont: 'aldren', start: 0,
      killRegions: ['outono', 'partidas', 'cristal', 'ossos', 'cemiterio'], killRep: 8, killCap: 6000, scroll: 'tabua_gor',
      syl: ['gor', 'rak', 'zug', 'ka', 'thra', 'mok', 'ur', 'grom', 'dak', 'ash', 'nak', 'tor', 'gul', 'zak', 'ruk', 'ba', 'lok', 'ogg', 'kra', 'tuk', 'mag', 'ar'],
      desc: "Guerreiros de pele rubra, presas e honra de clã. A fortaleza de Rakk'Gor fica a leste do Bosque do Outono Eterno. Não gostam de humanos — mas respeitam quem prova o seu valor." },
  };
  window.LANG_NODES = [{"id": "s0", "lang": "sanvari", "region": "savana", "x": 2543, "y": 1147}, {"id": "s1", "lang": "sanvari", "region": "savana", "x": 549, "y": 1295}, {"id": "s2", "lang": "sanvari", "region": "costa", "x": 679, "y": 547}, {"id": "s3", "lang": "sanvari", "region": "costa", "x": 2098, "y": 2152}, {"id": "s4", "lang": "sanvari", "region": "bosque", "x": 895, "y": 836}, {"id": "s5", "lang": "sanvari", "region": "bosque", "x": 2909, "y": 2416}, {"id": "s6", "lang": "sanvari", "region": "ruinas", "x": 2708, "y": 1214}, {"id": "s7", "lang": "sanvari", "region": "ruinas", "x": 4305, "y": 451}, {"id": "s8", "lang": "sanvari", "region": "ruinas", "x": 977, "y": 606}, {"id": "s9", "lang": "sanvari", "region": "pantano", "x": 1633, "y": 2129}, {"id": "s10", "lang": "sanvari", "region": "desfiladeiro", "x": 1122, "y": 1617}, {"id": "s11", "lang": "sanvari", "region": "cinzas", "x": 2590, "y": 486}, {"id": "g0", "lang": "gor", "region": "outono", "x": 638, "y": 798}, {"id": "g1", "lang": "gor", "region": "outono", "x": 2500, "y": 2257}, {"id": "g2", "lang": "gor", "region": "partidas", "x": 3317, "y": 977}, {"id": "g3", "lang": "gor", "region": "partidas", "x": 556, "y": 1806}, {"id": "g4", "lang": "gor", "region": "cristal", "x": 2296, "y": 1797}, {"id": "g5", "lang": "gor", "region": "cristal", "x": 3687, "y": 970}, {"id": "g6", "lang": "gor", "region": "ossos", "x": 490, "y": 1356}, {"id": "g7", "lang": "gor", "region": "ossos", "x": 1072, "y": 605}, {"id": "g8", "lang": "gor", "region": "cemiterio", "x": 416, "y": 1263}, {"id": "g9", "lang": "gor", "region": "cemiterio", "x": 1877, "y": 1584}, {"id": "g10", "lang": "gor", "region": "vidro", "x": 3104, "y": 467}, {"id": "g11", "lang": "gor", "region": "trono", "x": 3998, "y": 2050}]
;

  // ---------------------------------------------------------------- NPCs
  Object.assign(NPCS, {
    orivaldo: { n: 'Mestre Orivaldo', t: 'Estudioso de Línguas', row: 23, hi: 'Línguas antigas, meu jovem! A leste da Savana vivem os Sanvari, e eles não falam uma palavra da nossa língua.' },
    velanis:  { n: 'Magistra Velanis Sóldrel', t: 'Regente de Valsanthar', row: 18, race: 'sanvari', hi: 'O sol nunca se põe sobre Valsanthar, humano. Fale com respeito ou não fale.' },
    faelan:   { n: 'Capitão Faelan Brasaluz', t: 'Guarda Rubra', row: 19, race: 'sanvari', hi: 'Mais um humano. Se veio ajudar, a fronteira precisa de espadas. Se veio olhar, saia do caminho.' },
    sylvaris: { n: 'Intendente Sylvaris', t: 'Intendente Sanvari', row: 20, race: 'sanvari', shop: 'sanvari_qm', hi: 'Nossos artefatos são só para amigos de Valsanthar. Prove o seu valor e eu abro o cofre.' },
    lorien:   { n: 'Lorien Cintilar', t: 'Taverneira', row: 21, race: 'sanvari', inn: 'valsanthar', shop: 'inn_sanvari', hi: 'Bem-vindo à Chama Rubra. Vinho de sol, pão de mel e uma cama macia.' },
    saelis:   { n: 'Alquimista Saelis', t: 'Poções Sanvari', race: 'sanvari', shop: 'pocoes_sanvari', hi: 'Elixires destilados ao sol do meio-dia. Os seus, humano, parecem água de poço.' },
    tarel:    { n: 'Tarel Crina-de-Sol', t: 'Mestre das Montarias', race: 'sanvari', hi: 'Meus falcões-de-sela ainda estão sendo domados. Quando estiverem prontos, só os amigos de Valsanthar montarão um deles.' },
    ithren:   { n: 'Arcanista Ithren', t: 'Guardião dos Pergaminhos', row: 22, race: 'sanvari', hi: 'Cada palavra que você aprende é uma porta que se abre. Traga-me o que pedi e eu ensino mais.' },
    caelan:   { n: 'Caelan Asa-de-Sol', t: 'Tratador de Grifos', race: 'sanvari', hi: 'Nossos grifos dourados voam mais alto que os de vocês, humano. Para onde?' },
    cassiano: { n: 'Explorador Cassiano', t: 'Cartógrafo', row: 29, hi: 'Passei três anos tentando falar com os Gor. Eles riem de mim... mas nunca me mataram. Isso já é alguma coisa.' },
    thrakka:  { n: 'Chefe Thrakka Punho-Rubro', t: "Chefe de Rakk'Gor", row: 24, race: 'gor', hi: 'Humano pequeno. Fraco. Mas você veio até aqui sozinho. Isso tem algum valor.' },
    uzra:     { n: 'Batedora Uzra', t: 'Guarda do Portão', row: 25, race: 'gor', hi: 'Pare, humano! Ninguém entra no clã sem provar força. Mostre que sua lâmina corta.' },
    moktal:   { n: "Xamã Mok'Tal", t: 'Voz dos Ancestrais', row: 26, race: 'gor', hi: 'Os ancestrais sussurram sobre você, filho da terra fria. Escute, e talvez eles falem com você também.' },
    borga:    { n: 'Intendente Borga', t: 'Intendente do Clã', row: 27, race: 'gor', shop: 'gor_qm', hi: 'Armas e amuletos do clã não são para estrangeiros. Ganhe o respeito do clã e eu vendo.' },
    grok:     { n: 'Grok', t: 'Taverneiro', row: 28, race: 'gor', inn: 'rakkgor', shop: 'inn_gor', hi: 'Carne assada, grogue forte, pele de lobo pra dormir. Paga e não reclama.' },
  });
  Object.assign(INNS, {
    valsanthar: { n: 'Taverna Chama Rubra', region: 'folhaurea', npc: 'lorien' },
    rakkgor:    { n: 'Toca do Grok', region: 'rakkgor', npc: 'grok' },
  });
FLIGHTS.rakkgor = { n: "Rakk'Gor", region: 'rakkgor', npc: 'uzra' }; NPCS.uzra.flight = 'rakkgor';   // orc nasce aqui: precisa de wyvern

  // ---------------------------------------------------------------- items
  Object.assign(ITEMS, {
    perg_sanvari: { n: 'Pergaminho Sanvari', ic: 'bilhete', type: 'scroll', lang: 'sanvari', amt: 3, stack: 20, sell: 0, q: 'u', desc: 'Use para aprender palavras do Sanvarês (+3% de fluência).' },
    tabua_gor:    { n: 'Tábua de Runas Gor', ic: 'runa_rubi', type: 'scroll', lang: 'gor', amt: 3, stack: 20, sell: 0, q: 'u', desc: 'Use para aprender palavras do Gorak (+3% de fluência).' },
    // quest items
    escama_sol:     { n: 'Escama Dourada de Lagarto', ic: 'escama', type: 'quest', stack: 20 },
    cristal_mare:   { n: 'Cristal de Maré', ic: 'cristal', type: 'quest', stack: 20 },
    runa_velmor:    { n: 'Runa de Velmor', ic: 'runa_esmeralda', type: 'quest', stack: 20 },
    ambar_gor:      { n: 'Âmbar Vivo', ic: 'idolo_topazio', type: 'quest', stack: 20 },
    osso_draco_gor: { n: 'Osso de Draco', ic: 'presa', type: 'quest', stack: 20 },
    cinza_ancestral:{ n: 'Cinza Ancestral', ic: 'fragmento', type: 'quest', stack: 20 },
    // food at the faction inns
    vinho_sol:  { n: 'Vinho de Sol',     ic: 'suco',  type: 'drink', mp: 1400, req: 15, stack: 20, sell: 40, q: 'c' },
    pao_mel:    { n: 'Pão de Mel Sanvari', ic: 'torta', type: 'food', hp: 1500, req: 15, stack: 20, sell: 40, q: 'c' },
    carne_gor:  { n: 'Costela Assada Gor', ic: 'carne', type: 'food', hp: 4200, req: 45, stack: 20, sell: 90, q: 'c' },
    grogue:     { n: 'Grogue Rubro',     ic: 'cha',   type: 'drink', mp: 3600, req: 45, stack: 20, sell: 90, q: 'c' },
    // Sanvari artifacts (only from the faction)
    sv_broche: { n: 'Broche da Chama Verde',    ic: 'broche_esmeralda', type: 'art', ilvl: 22, req: 14, hp: 130, dmg: 9,  mp: 90,  sell: 800,  q: 'r' },
    sv_anel:   { n: 'Anel do Sol Rubro',        ic: 'anel_rubi',        type: 'art', ilvl: 26, req: 18, hp: 160, dmg: 13, mp: 70,  sell: 1100, q: 'r' },
    sv_sinete: { n: 'Sinete de Valsanthar',     ic: 'sinete_rubi',      type: 'art', ilvl: 31, req: 22, hp: 210, dmg: 15, mp: 130, sell: 2000, q: 'r' },
    sv_tomo:   { n: 'Tomo do Magíster',         ic: 'tomo_esmeralda',   type: 'art', ilvl: 34, req: 25, hp: 230, dmg: 17, mp: 270, sell: 3000, q: 'e' },
    sv_orbe:   { n: 'Orbe do Sol Eterno',       ic: 'orbe_topazio',     type: 'art', ilvl: 38, req: 28, hp: 310, dmg: 23, mp: 310, sell: 5000, q: 'e' },
    sv_coroa:  { n: 'Coroa da Fênix Rubra',     ic: 'coroa_rubi',       type: 'art', ilvl: 44, req: 30, hp: 440, dmg: 34, mp: 380, sell: 10000, q: 'e', desc: 'Só os Exaltados de Valsanthar a usam.' },
    sv_selo:   { n: 'Selo da Magistra',         ic: 'sinete_esmeralda', type: 'art', ilvl: 34, req: 25, hp: 250, dmg: 17, mp: 210, sell: 2600, q: 'r' },
    // Gor artifacts
    gor_presa:   { n: 'Presa de Rakk',           ic: 'garra_rubi',    type: 'art', ilvl: 56, req: 44, hp: 400, dmg: 32, mp: 70,  sell: 3000, q: 'r' },
    gor_totem:   { n: 'Totem do Clã Rubro',      ic: 'totem_rubi',    type: 'art', ilvl: 60, req: 47, hp: 480, dmg: 28, mp: 210, sell: 3500, q: 'r' },
    gor_garra:   { n: 'Garra do Batedor',        ic: 'garra_topazio', type: 'art', ilvl: 64, req: 50, hp: 540, dmg: 46, mp: 130, sell: 5500, q: 'e' },
    gor_idolo:   { n: 'Ídolo dos Ancestrais',    ic: 'idolo_rubi',    type: 'art', ilvl: 68, req: 53, hp: 580, dmg: 38, mp: 400, sell: 6500, q: 'e' },
    gor_talisma: { n: 'Talismã de Sangue',       ic: 'talisma_rubi',  type: 'art', ilvl: 74, req: 56, hp: 720, dmg: 54, mp: 270, sell: 9000, q: 'e' },
    gor_coroa:   { n: 'Coroa do Chefe Guerreiro', ic: 'coroa_topazio', type: 'art', ilvl: 84, req: 60, hp: 1040, dmg: 72, mp: 440, sell: 15000, q: 'e', desc: 'Só os Exaltados do clã podem usá-la.' },
    gor_machado: { n: 'Machado-Totem de Thrakka', ic: 'totem_topazio', type: 'art', ilvl: 76, req: 56, hp: 780, dmg: 62, mp: 230, sell: 9000, q: 'e' },
  });
  // vendor entries: [item, price, reputation tier needed]
  Object.assign(SHOPS, {
    pocoes_sanvari: [['pocao', 30], ['pocao2', 140], ['pocao3', 460], ['mana1', 30], ['mana2', 140], ['mana3', 460]],
    sanvari_qm: [['sv_broche', 3000, 2], ['sv_anel', 4500, 2], ['sv_sinete', 8000, 3], ['sv_tomo', 12000, 3], ['sv_orbe', 20000, 4], ['sv_coroa', 40000, 5], ['perg_sanvari', 600, 2]],
    inn_sanvari: [['pao_mel', 300], ['vinho_sol', 300], ['torta', 220], ['agua2', 220], ['pocao3', 400], ['mana3', 400]],
    gor_qm: [['gor_presa', 12000, 2], ['gor_totem', 14000, 2], ['gor_garra', 22000, 3], ['gor_idolo', 26000, 3], ['gor_talisma', 36000, 4], ['gor_coroa', 60000, 5], ['tabua_gor', 1500, 2]],
    inn_gor: [['carne_gor', 900], ['grogue', 900], ['pocao5', 0], ['mana5', 0]],
  });

  // ---------------------------------------------------------------- quests  (fl = fluência mínima, rep = [facção, pontos], lng = [língua, %], rpt = repetível)
  QUESTS.push(
    { id: 'f_s0', giver: 'orivaldo', lv: 11, t: 'A Língua do Sol', txt: 'Os Sanvari de Folháurea, a vila élfica no NORDESTE (passando pela Floresta de Valsanthar e pelo Bosque Dourado), não falam a nossa língua. Pergaminhos Sanvari brilham pelo chão da Savana, da Costa, do Bosque e das Ruínas de Velmor — e alguns monstros carregam. Use-os e aprenda pelo menos 15% do Sanvarês.', obj: { type: 'lang', lang: 'sanvari', n: 15 }, lng: ['sanvari', 5], end: 'Esplêndido! Já consegue entender um cumprimento sem ofender ninguém. Quase.' },
    { id: 'f_s1', giver: 'orivaldo', req: 'f_s0', lv: 11, t: 'Embaixada em Valsanthar', txt: 'Leve meus cumprimentos ao Capitão Faelan Brasaluz, em Folháurea (a leste da Savana, passando pela Floresta de Valsanthar e pelo Bosque Dourado). E, por favor, não fale do sol de forma desrespeitosa.', obj: { type: 'talk', npc: 'faelan' }, rep: ['sanvari', 250], end: 'Um humano que fala Sanvarês? Que coisa rara. A Magistra vai querer saber disso. Talvez você seja útil, afinal.' },
    { id: 'f_s2', giver: 'faelan', req: 'f_s1', lv: 12, fl: 15, t: 'Hienas na Fronteira', txt: 'Hienas da Savana atacam nossas caravanas na estrada do oeste. Mate 12 delas e mostre que humanos sabem lutar.', obj: { type: 'kill', mob: 'hiena', n: 12 }, rep: ['sanvari', 250], lng: ['sanvari', 3], end: 'Doze. Nada mal. A Guarda Rubra vai lembrar do seu nome.' },
    { id: 'f_s3', giver: 'ithren', req: 'f_s1', lv: 13, fl: 20, t: 'Escamas para o Arcano', txt: 'As escamas dos Lagartos-vela da Savana guardam luz do sol. Traga 8 Escamas Douradas e eu ensino mais palavras do nosso idioma.', obj: { type: 'loot', mob: 'lagarto', item: 'escama_sol', n: 8, chance: .5 }, rep: ['sanvari', 250], lng: ['sanvari', 6], end: 'Perfeitas. Repita comigo: "Shal’ana thel." Significa "o sol lembra". Bom.' },
    { id: 'f_s4', giver: 'faelan', req: 'f_s2', lv: 17, fl: 30, t: 'Maré de Lodo', txt: 'Lodosos do Mar sobem da Costa dos Naufrágios e envenenam nossos poços. Mate 12 deles.', obj: { type: 'kill', mob: 'lodoso_mar', n: 12 }, rep: ['sanvari', 300], end: 'A água voltou a brilhar. Você tem a minha confiança, humano.' },
    { id: 'f_s5', giver: 'ithren', req: 'f_s3', lv: 18, fl: 35, t: 'Cristais de Maré', txt: 'Os caranguejos da Costa carregam Cristais de Maré presos na carapaça. Preciso de 8 para recarregar as runas da cidade.', obj: { type: 'loot', mob: 'caranguejo', item: 'cristal_mare', n: 8, chance: .45 }, rep: ['sanvari', 300], lng: ['sanvari', 6], end: 'As runas cantam de novo. E você já fala melhor que muito aprendiz meu.' },
    { id: 'f_s6', giver: 'velanis', req: 'f_s4', lv: 20, fl: 45, t: 'Sombras no Bosque', txt: 'Aranhas Sombrias tecem teias nas estradas do Bosque Sombrio, ao norte da Pradaria. Mate 14 delas. Valsanthar não esquece quem a serve.', obj: { type: 'kill', mob: 'aranha_sombria', n: 14 }, rep: ['sanvari', 350], end: 'Você serve bem. Melhor do que eu esperava de um humano.' },
    { id: 'f_s7', giver: 'velanis', req: 'f_s6', lv: 22, fl: 50, t: 'Lobos da Escuridão', txt: 'Os Lobos Sombrios do Bosque caçam nossos batedores. Mate 14 deles e traga paz às estradas.', obj: { type: 'kill', mob: 'lobo_sombrio', n: 14 }, rep: ['sanvari', 350], end: 'Meus batedores voltaram vivos. Isso vale mais que ouro.' },
    { id: 'f_s8', giver: 'ithren', req: 'f_s5', lv: 24, fl: 60, t: 'As Runas de Velmor', txt: 'Velmor foi uma cidade Sanvari antes de ser ruína. Os Golens de Pedra carregam nossas runas antigas. Traga 8 Runas de Velmor de volta para casa.', obj: { type: 'loot', mob: 'golem', item: 'runa_velmor', n: 8, chance: .45 }, rep: ['sanvari', 400], lng: ['sanvari', 6], end: 'Nossa história... de volta. Você não imagina o que isso significa para nós.' },
    { id: 'f_s9', giver: 'velanis', req: 'f_s7', lv: 26, fl: 70, t: 'O Coração de Velmor', txt: 'O Golem Ancião das Ruínas de Velmor guarda o coração da antiga cidade. Destrua-o, e Velmor poderá descansar.', obj: { type: 'kill', mob: 'golem_anciao', n: 1 }, rep: ['sanvari', 500], art: 'sv_selo', end: 'Velmor descansa. Leve o meu selo. Poucos humanos já o tocaram.' },
    { id: 'f_s10', giver: 'velanis', req: 'f_s9', lv: 28, fl: 80, t: 'A Chama Verde', txt: 'Os Golens de Magma dos Cumes de Cinza roubam a chama do nosso sol. Mate 12 deles. Depois disso, Valsanthar chamará você de amigo.', obj: { type: 'kill', mob: 'golem_magma', n: 12 }, rep: ['sanvari', 600], lng: ['sanvari', 5], end: 'Shal’ana thel, amigo de Valsanthar. O sol lembra de você.' },
    { id: 'f_sr1', giver: 'ithren', req: 'f_s3', lv: 12, fl: 25, rpt: 1, t: '[Repetível] Peles para os Curtidores', txt: 'Nossos curtidores sempre precisam de Peles de Hiena. Traga 10 e a cidade agradece.', obj: { type: 'collect', item: 'pele_hiena', n: 10 }, rep: ['sanvari', 150], end: 'Mais peles. A cidade agradece, humano.' },
    { id: 'f_sr2', giver: 'faelan', req: 'f_s6', lv: 20, fl: 40, rpt: 1, t: '[Repetível] Patrulha do Bosque', txt: 'Patrulhe o Bosque Sombrio e mate 10 Lobos Sombrios. Sempre há mais.', obj: { type: 'kill', mob: 'lobo_sombrio', n: 10 }, rep: ['sanvari', 150], end: 'Patrulha concluída. A Guarda Rubra agradece.' },

    { id: 'f_g0', giver: 'cassiano', lv: 44, t: 'A Língua dos Gor', txt: "Os Gor de Rakk'Gor ficam a LESTE do Bosque do Outono Eterno. Ninguém entra lá sem falar Gorak. Tábuas de Runas Gor aparecem no Outono, nas Terras Partidas, na Floresta de Cristal, no Vale dos Ossos e no Cemitério — e caem de monstros. Aprenda 15% do Gorak.", obj: { type: 'lang', lang: 'gor', n: 15 }, lng: ['gor', 5], end: 'Quinze por cento! Já dá pra eles não rirem de você. Muito.' },
    { id: 'f_g1', giver: 'cassiano', req: 'f_g0', lv: 44, t: "Os Portões de Rakk'Gor", txt: "Vá até os portões de Rakk'Gor e fale com a Batedora Uzra. Não toque na arma. Sério.", obj: { type: 'talk', npc: 'uzra' }, rep: ['gor', 400], end: 'Humano fala Gorak? Hah! Fala mal. Mas fala. Uzra escuta.' },
    { id: 'f_g2', giver: 'uzra', req: 'f_g1', lv: 46, fl: 15, t: 'Prova de Força', txt: 'Força primeiro, palavras depois. Mate 12 Espinheiros Rubros no Bosque do Outono. Aí Uzra acredita.', obj: { type: 'kill', mob: 'planta_outono', n: 12 }, rep: ['gor', 300], lng: ['gor', 3], end: 'Lâmina boa. Braço fraco, mas lâmina boa. Uzra abre o portão.' },
    { id: 'f_g3', giver: 'moktal', req: 'f_g1', lv: 47, fl: 25, t: 'Âmbar para o Xamã', txt: 'Os escaravelhos de âmbar guardam a seiva viva do Outono. Traga 8 pedaços de Âmbar Vivo e eu ensino a fala dos ancestrais.', obj: { type: 'loot', mob: 'escaravelho_ambar', item: 'ambar_gor', n: 8, chance: .45 }, rep: ['gor', 300], lng: ['gor', 6], end: 'Os ancestrais sentem o cheiro do âmbar. Eles gostam de você... um pouco.' },
    { id: 'f_g4', giver: 'uzra', req: 'f_g2', lv: 49, fl: 35, t: 'Os Mortos que Andam', txt: 'Mortos-que-andam no Vale dos Ossos desonram nossos guerreiros caídos. Mate 14 Guerreiros Esqueléticos.', obj: { type: 'kill', mob: 'esqueleto', n: 14 }, rep: ['gor', 350], end: 'Os ossos descansam. Você luta como Gor, humano.' },
    { id: 'f_g5', giver: 'moktal', req: 'f_g3', lv: 50, fl: 40, t: 'Ossos de Dragão', txt: 'Os Dracos de Osso do Vale carregam ossos sagrados. Traga 6 para o totem do clã.', obj: { type: 'loot', mob: 'draco_osso', item: 'osso_draco_gor', n: 6, chance: .4 }, rep: ['gor', 350], lng: ['gor', 6], end: 'O totem fala mais alto agora. E você entende mais do que antes, não é?' },
    { id: 'f_g6', giver: 'thrakka', req: 'f_g4', lv: 52, fl: 50, t: 'Honra do Clã', txt: 'O Rei Vorath matou meu pai no Vale dos Ossos. Mate o rei sem carne. Traga honra ao clã.', obj: { type: 'kill', mob: 'rei_vorath', n: 1 }, rep: ['gor', 600], end: 'Meu pai pode descansar. Você é Gor-de-sangue-frio, humano. Isso é um elogio.' },
    { id: 'f_g7', giver: 'thrakka', req: 'f_g6', lv: 54, fl: 60, t: 'Lamentos no Cemitério', txt: 'Lamentos Afogados no Cemitério gritam a noite toda. Os filhotes do clã não dormem. Mate 14.', obj: { type: 'kill', mob: 'espectro_afogado', n: 14 }, rep: ['gor', 400], end: 'Silêncio. Bom silêncio. Os filhotes dormem.' },
    { id: 'f_g8', giver: 'moktal', req: 'f_g5', lv: 55, fl: 65, t: 'Cinzas dos Ancestrais', txt: 'Os Afogados do Cemitério carregam cinzas de guerreiros Gor. Traga 8 Cinzas Ancestrais para a fogueira sagrada.', obj: { type: 'loot', mob: 'esqueleto_afogado', item: 'cinza_ancestral', n: 8, chance: .45 }, rep: ['gor', 450], lng: ['gor', 6], end: 'Os ancestrais voltaram ao fogo. Eles dizem o seu nome agora, humano.' },
    { id: 'f_g9', giver: 'thrakka', req: 'f_g7', lv: 58, fl: 80, t: 'O Trovão Rubro', txt: 'Os Dracos da Tempestade do Trono roubam o céu do clã. Mate 12. Depois disso, você não é mais estrangeiro.', obj: { type: 'kill', mob: 'draco_tempestade', n: 12 }, rep: ['gor', 700], art: 'gor_machado', end: 'Pegue meu machado-totem. De hoje em diante, você é sangue do clã.' },
    { id: 'f_gr1', giver: 'borga', req: 'f_g2', lv: 46, fl: 25, rpt: 1, t: '[Repetível] Folhas Rubras', txt: 'Borga faz tinta de guerra com Folhas Rubras. Traga 10.', obj: { type: 'collect', item: 'folha_rubra', n: 10 }, rep: ['gor', 200], end: 'Tinta boa. Clã agradece.' },
    { id: 'f_gr2', giver: 'uzra', req: 'f_g4', lv: 49, fl: 40, rpt: 1, t: '[Repetível] Caçada no Outono', txt: 'Caçada de sempre: mate 10 Escaravelhos de Âmbar no Outono.', obj: { type: 'kill', mob: 'escaravelho_ambar', n: 10 }, rep: ['gor', 200], end: 'Boa caçada. Uzra conta pro chefe.' },
  );
}
