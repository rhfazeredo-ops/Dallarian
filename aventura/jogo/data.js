// =====================================================================  DALLARIAN — game data
// Continente de Aldren: níveis 1–30. As Terras de Além-Mar (31–60) virão pelo navio do Porto de Brumamar.
const LEVEL_CAP = 60;
const ZONE_CAP = 30;
const ICONS = ['pocao','presa','ferrao','escama','fragmento','erva','cogumelo','cristal','rede','pele','carapaca','teia','lodo','pedra','amuleto_old','anel_old','bolsa','moeda','talisma_old','coracao','gelo','juba',
  ...['anel','amuleto','talisma','tomo','broche','sinete','orbe','totem','pena','calice','coroa','runa','idolo','garra'].flatMap(s => ['rubi','safira','esmeralda','ametista','topazio'].map(g => s + '_' + g)),
  'pocao_vida1','pocao_vida2','pocao_vida3','pocao_mana1','pocao_mana2','pocao_mana3','pao','queijo','carne','torta','peixe','agua','suco','leite','cha','pedra_regresso','bilhete'];

// ------------------------------------------------------------------ monsters
// level comes from the region; hpM / dmgM scale the base curve (see game.js)
// loot: up to 2 own vendor items [id, chance]
const MOBS = {
  lobo:           { n: 'Lobo Cinzento',        hpM: .85, dmgM: .9,  spd: 58, range: 34, r: 12, aggro: 140, cell: 112, img: 'mob_lobo',            loot: [['pele_lobo', .5], ['presa_lobo', .12]] },
  lagarto:        { n: 'Lagarto-vela',         hpM: 1.1, dmgM: 1.1, spd: 40, range: 44, r: 16, aggro: 150, cell: 112, img: 'mob_lagarto_vela',    loot: [['escama_rach', .5], ['espinho_vela', .12]] },
  aranha:         { n: 'Aranha de Musgo',      hpM: .9,  dmgM: 1,   spd: 58, range: 36, r: 13, aggro: 150, cell: 112, img: 'mob_aranha',          loot: [['teia_seca', .5], ['olho_aranha', .12]] },
  javali:         { n: 'Javali da Mata',       hpM: 1.05,dmgM: 1,   spd: 54, range: 36, r: 15, aggro: 140, cell: 112, img: 'mob_javali',          loot: [['couro_javali', .5], ['banha', .14]] },
  escorpiao:      { n: 'Escorpião do Desfiladeiro', hpM: 1, dmgM: 1.05, spd: 52, range: 40, r: 14, aggro: 150, cell: 112, img: 'mob_escorpiao', loot: [['carapaca', .5], ['pinca', .12]] },
  hiena:          { n: 'Hiena Malhada',        hpM: .95, dmgM: 1.05,spd: 66, range: 34, r: 12, aggro: 160, cell: 112, img: 'mob_hiena',           loot: [['pele_hiena', .5], ['dente_hiena', .12]] },
  lodoso:         { n: 'Lodoso',               hpM: 1.1, dmgM: 1,   spd: 46, range: 38, r: 15, aggro: 150, cell: 112, img: 'mob_lodoso',          loot: [['lodo', .5], ['nadadeira', .12]] },
  caranguejo:     { n: 'Caranguejo-Pinça',     hpM: 1.2, dmgM: 1,   spd: 44, range: 40, r: 15, aggro: 140, cell: 112, img: 'mob_caranguejo',      loot: [['casca_carang', .5], ['perola', .06]] },
  lodoso_mar:     { n: 'Lodoso do Mar',        hpM: 1.1, dmgM: 1.05,spd: 48, range: 38, r: 15, aggro: 150, cell: 112, img: 'mob_lodoso_mar',      loot: [['alga', .5], ['coral', .12]] },
  aranha_sombria: { n: 'Aranha Sombria',       hpM: 1,   dmgM: 1.1, spd: 62, range: 36, r: 13, aggro: 170, cell: 112, img: 'mob_aranha_sombria',  loot: [['teia_negra', .5], ['olho_roxo', .12]] },
  lobo_sombrio:   { n: 'Lobo Sombrio',         hpM: 1,   dmgM: 1.1, spd: 64, range: 36, r: 12, aggro: 170, cell: 112, img: 'mob_lobo_sombrio',    loot: [['pele_sombria', .5], ['garra_sombria', .12]] },
  golem:          { n: 'Golem de Pedra',       hpM: 1.6, dmgM: 1.25,spd: 34, range: 48, r: 20, aggro: 140, cell: 112, img: 'mob_golem',           loot: [['pedra_runa', .5], ['gema_bruta', .1]] },
  escorpiao_rubro:{ n: 'Escorpião Rubro',      hpM: 1.1, dmgM: 1.1, spd: 56, range: 40, r: 14, aggro: 160, cell: 112, img: 'mob_escorpiao_rubro', loot: [['carapaca_rub', .5], ['ferrao_rubro', .12]] },
  lobo_gelo:      { n: 'Lobo do Gelo',         hpM: 1,   dmgM: 1.1, spd: 66, range: 36, r: 12, aggro: 170, cell: 112, img: 'mob_lobo_gelo',       loot: [['pele_gelo', .5], ['presa_gelo', .12]] },
  golem_gelo:     { n: 'Golem de Gelo',        hpM: 1.6, dmgM: 1.25,spd: 34, range: 48, r: 20, aggro: 140, cell: 112, img: 'mob_golem_gelo',      loot: [['gelo_eterno', .5], ['nucleo_gelo', .1]] },
  golem_magma:    { n: 'Golem de Magma',       hpM: 1.7, dmgM: 1.3, spd: 34, range: 48, r: 20, aggro: 140, cell: 112, img: 'mob_golem_magma',     loot: [['obsidiana', .5], ['nucleo_fogo', .1]] },
  salamandra:     { n: 'Salamandra de Cinza',  hpM: 1.1, dmgM: 1.15,spd: 46, range: 44, r: 16, aggro: 160, cell: 112, img: 'mob_salamandra',      loot: [['escama_fogo', .5], ['glandula_fogo', .12]] },
  // bosses
  lobo_rei:       { n: 'Lobo Rei',             lv: 5,  hpM: 9,  dmgM: 1.6, spd: 64, range: 48, r: 22, aggro: 210, cell: 160, img: 'mob_lobo_rei', boss: 1, resp: 120, epic: ['presa_rei'], loot: [['juba_rei', 1]] },
  golem_anciao:   { n: 'Golem Ancião',         lv: 27, hpM: 10, dmgM: 1.7, spd: 36, range: 60, r: 30, aggro: 220, cell: 176, img: 'mob_golem_anciao', boss: 1, resp: 180, epic: ['coracao_velmor'], loot: [['nucleo_antigo', 1]] },
  // rares: unique creatures, long respawn, high artifact chance from the RARE pool
  cervo_trovao:   { n: 'Chifre-de-Trovão',     hpM: 5,  dmgM: 1.5, spd: 70, range: 54, r: 22, aggro: 180, cell: 160, img: 'rare_cervo_trovao', rare: 1, epic: ['raro_chifre'], loot: [['chifre_raio', 1]] },
  mae_musgo:      { n: 'Mãe-Musgo',            hpM: 6,  dmgM: 1.4, spd: 26, range: 56, r: 30, aggro: 140, cell: 160, img: 'rare_mae_musgo',    rare: 1, epic: ['raro_musgo'],  loot: [['casco_florido', 1]] },
  rasga_areia:    { n: 'Rasga-Areia',          hpM: 5,  dmgM: 1.6, spd: 58, range: 56, r: 22, aggro: 180, cell: 160, img: 'rare_rasga_areia',  rare: 1, epic: ['raro_areia'],  loot: [['dente_verme', 1]] },
  hidra_lodo:     { n: 'Hidra do Lodo',        hpM: 5.5,dmgM: 1.6, spd: 44, range: 64, r: 26, aggro: 180, cell: 160, img: 'rare_hidra_lodo',   rare: 1, epic: ['raro_hidra'],  loot: [['escama_hidra', 1]] },
  olho_vazio:     { n: 'Olho do Vazio',        hpM: 5,  dmgM: 1.7, spd: 48, range: 60, r: 22, aggro: 200, cell: 160, img: 'rare_olho_vazio',   rare: 1, epic: ['raro_olho'],   loot: [['lagrima_vazio', 1]] },
  yeti:           { n: 'Yeti Ancestral',       hpM: 6,  dmgM: 1.7, spd: 50, range: 58, r: 26, aggro: 180, cell: 160, img: 'rare_yeti',         rare: 1, epic: ['raro_yeti'],   loot: [['pelo_yeti', 1]] },
};

// ------------------------------------------------------------------ items
// quality q: p cinza (lixo) · c branco · u verde · r azul · e roxo · q item de missão
const ITEMS = {
  // consumables
  pocao:  { n: 'Poção de Cura Menor', ic: 'pocao_vida1', type: 'cons', heal: .5,  stack: 20, sell: 6,  q: 'c', req: 1,  desc: 'Recupera 50% da vida na hora.' },
  pocao2: { n: 'Poção de Cura',       ic: 'pocao_vida2', type: 'cons', heal: .6,  stack: 20, sell: 30, q: 'c', req: 10, desc: 'Recupera 60% da vida na hora.' },
  pocao3: { n: 'Poção de Cura Maior', ic: 'pocao_vida3', type: 'cons', heal: .75, stack: 20, sell: 90, q: 'c', req: 20, desc: 'Recupera 75% da vida na hora.' },
  mana1:  { n: 'Poção de Mana Menor', ic: 'pocao_mana1', type: 'cons', mana: .5,  stack: 20, sell: 6,  q: 'c', req: 1,  desc: 'Recupera 50% da mana na hora.' },
  mana2:  { n: 'Poção de Mana',       ic: 'pocao_mana2', type: 'cons', mana: .6,  stack: 20, sell: 30, q: 'c', req: 10, desc: 'Recupera 60% da mana na hora.' },
  mana3:  { n: 'Poção de Mana Maior', ic: 'pocao_mana3', type: 'cons', mana: .75, stack: 20, sell: 90, q: 'c', req: 20, desc: 'Recupera 75% da mana na hora.' },
  // food / drink (sit 10s)
  pao:    { n: 'Pão de Centeio',             ic: 'pao',    type: 'food',  hp: 70,   stack: 20, sell: 1,  q: 'c', req: 1 },
  queijo: { n: 'Queijo Curado',              ic: 'queijo', type: 'food',  hp: 260,  stack: 20, sell: 6,  q: 'c', req: 8 },
  peixe:  { n: 'Peixe Assado de Brumamar',   ic: 'peixe',  type: 'food',  hp: 520,  stack: 20, sell: 15, q: 'c', req: 15 },
  carne:  { n: 'Pernil de Javali',           ic: 'carne',  type: 'food',  hp: 860,  stack: 20, sell: 30, q: 'c', req: 20 },
  torta:  { n: 'Torta de Frutas Vermelhas',  ic: 'torta',  type: 'food',  hp: 1300, stack: 20, sell: 50, q: 'c', req: 25 },
  agua:   { n: 'Água da Fonte',              ic: 'agua',   type: 'drink', mp: 80,   stack: 20, sell: 1,  q: 'c', req: 1 },
  leite:  { n: 'Leite Fresco',               ic: 'leite',  type: 'drink', mp: 240,  stack: 20, sell: 6,  q: 'c', req: 8 },
  suco:   { n: 'Suco de Laranja-do-Mar',     ic: 'suco',   type: 'drink', mp: 460,  stack: 20, sell: 15, q: 'c', req: 15 },
  cha:    { n: 'Chá de Erva-prata',          ic: 'cha',    type: 'drink', mp: 720,  stack: 20, sell: 30, q: 'c', req: 20 },
  agua2:  { n: 'Água Cristalina dos Picos',  ic: 'agua',   type: 'drink', mp: 1000, stack: 20, sell: 50, q: 'c', req: 25 },
  pedra_regresso: { n: 'Pedra de Regresso', ic: 'pedra_regresso', type: 'hearth', stack: 1, q: 'c', soul: 1, desc: 'Leva você de volta à taverna que é o seu lar. 6s para usar · recarga de 10 min.' },
  bilhete: { n: 'Bilhete do Estrela-do-Mar', ic: 'bilhete', type: 'junk', stack: 1, sell: 0, q: 'c', soul: 1, desc: 'Passagem para as Terras de Além-Mar. Guarde bem.' },
  // monster loot — grey (p) is cheap trash, white (c) is a better trade good
  pele_lobo:    { n: 'Pele de Lobo Rasgada',      ic: 'pele',     type: 'junk', stack: 20, sell: 9,    q: 'p' },
  presa_lobo:   { n: 'Presa de Lobo Afiada',      ic: 'presa',    type: 'junk', stack: 20, sell: 35,   q: 'c' },
  escama_rach:  { n: 'Escama Rachada',            ic: 'escama',   type: 'junk', stack: 20, sell: 22,   q: 'p' },
  espinho_vela: { n: 'Espinho de Vela',           ic: 'presa',    type: 'junk', stack: 20, sell: 80,   q: 'c' },
  teia_seca:    { n: 'Fio de Teia Seca',          ic: 'teia',     type: 'junk', stack: 20, sell: 16,   q: 'p' },
  olho_aranha:  { n: 'Olho de Aranha',            ic: 'cristal',  type: 'junk', stack: 20, sell: 60,   q: 'c' },
  couro_javali: { n: 'Couro Grosso de Javali',    ic: 'pele',     type: 'junk', stack: 20, sell: 20,   q: 'p' },
  banha:        { n: 'Banha de Javali',           ic: 'lodo',     type: 'junk', stack: 20, sell: 70,   q: 'c' },
  carapaca:     { n: 'Carapaça de Escorpião',     ic: 'carapaca', type: 'junk', stack: 20, sell: 32,   q: 'p' },
  pinca:        { n: 'Pinça Serrilhada',          ic: 'ferrao',   type: 'junk', stack: 20, sell: 110,  q: 'c' },
  pele_hiena:   { n: 'Pele Malhada',              ic: 'pele',     type: 'junk', stack: 20, sell: 42,   q: 'p' },
  dente_hiena:  { n: 'Dente de Hiena',            ic: 'presa',    type: 'junk', stack: 20, sell: 140,  q: 'c' },
  lodo:         { n: 'Lodo Viscoso',              ic: 'lodo',     type: 'junk', stack: 20, sell: 50,   q: 'p' },
  nadadeira:    { n: 'Nadadeira Translúcida',     ic: 'escama',   type: 'junk', stack: 20, sell: 170,  q: 'c' },
  casca_carang: { n: 'Casca de Caranguejo',       ic: 'carapaca', type: 'junk', stack: 20, sell: 60,   q: 'p' },
  perola:       { n: 'Pérola Rosada',             ic: 'moeda',    type: 'junk', stack: 20, sell: 900,  q: 'u' },
  alga:         { n: 'Alga Salgada',              ic: 'erva',     type: 'junk', stack: 20, sell: 58,   q: 'p' },
  coral:        { n: 'Coral Vermelho',            ic: 'fragmento',type: 'junk', stack: 20, sell: 210,  q: 'c' },
  teia_negra:   { n: 'Teia Negra',                ic: 'teia',     type: 'junk', stack: 20, sell: 70,   q: 'p' },
  olho_roxo:    { n: 'Olho Roxo Leitoso',         ic: 'cristal',  type: 'junk', stack: 20, sell: 250,  q: 'c' },
  pele_sombria: { n: 'Pele Sombria',              ic: 'pele',     type: 'junk', stack: 20, sell: 74,   q: 'p' },
  garra_sombria:{ n: 'Garra Sombria',             ic: 'presa',    type: 'junk', stack: 20, sell: 260,  q: 'c' },
  pedra_runa:   { n: 'Lasca de Pedra Rúnica',     ic: 'pedra',    type: 'junk', stack: 20, sell: 90,   q: 'p' },
  gema_bruta:   { n: 'Gema Bruta',                ic: 'cristal',  type: 'junk', stack: 20, sell: 1200, q: 'u' },
  carapaca_rub: { n: 'Carapaça Rubra',            ic: 'carapaca', type: 'junk', stack: 20, sell: 96,   q: 'p' },
  ferrao_rubro: { n: 'Ferrão Rubro',              ic: 'ferrao',   type: 'junk', stack: 20, sell: 320,  q: 'c' },
  pele_gelo:    { n: 'Pele Gelada',               ic: 'pele',     type: 'junk', stack: 20, sell: 110,  q: 'p' },
  presa_gelo:   { n: 'Presa de Gelo',             ic: 'presa',    type: 'junk', stack: 20, sell: 380,  q: 'c' },
  gelo_eterno:  { n: 'Gelo Eterno',               ic: 'gelo',     type: 'junk', stack: 20, sell: 130,  q: 'p' },
  nucleo_gelo:  { n: 'Núcleo de Gelo',            ic: 'gelo',     type: 'junk', stack: 20, sell: 1800, q: 'u' },
  obsidiana:    { n: 'Lasca de Obsidiana',        ic: 'pedra',    type: 'junk', stack: 20, sell: 140,  q: 'p' },
  nucleo_fogo:  { n: 'Núcleo de Magma',           ic: 'coracao',  type: 'junk', stack: 20, sell: 2200, q: 'u' },
  escama_fogo:  { n: 'Escama Chamuscada',         ic: 'escama',   type: 'junk', stack: 20, sell: 120,  q: 'p' },
  glandula_fogo:{ n: 'Glândula de Fogo',          ic: 'lodo',     type: 'junk', stack: 20, sell: 420,  q: 'c' },
  juba_rei:     { n: 'Juba Branca do Lobo Rei',   ic: 'juba',     type: 'junk', stack: 1,  sell: 600,  q: 'u' },
  nucleo_antigo:{ n: 'Núcleo Antigo de Velmor',   ic: 'coracao',  type: 'junk', stack: 1,  sell: 6000, q: 'r' },
  chifre_raio:  { n: 'Ponta de Chifre Faiscante', ic: 'presa',    type: 'junk', stack: 1,  sell: 800,  q: 'u' },
  casco_florido:{ n: 'Lasca de Casco Florido',    ic: 'escama',   type: 'junk', stack: 1,  sell: 1400, q: 'u' },
  dente_verme:  { n: 'Dente de Verme Gigante',    ic: 'presa',    type: 'junk', stack: 1,  sell: 2000, q: 'u' },
  escama_hidra: { n: 'Escama de Hidra',           ic: 'escama',   type: 'junk', stack: 1,  sell: 2600, q: 'u' },
  lagrima_vazio:{ n: 'Lágrima do Vazio',          ic: 'cristal',  type: 'junk', stack: 1,  sell: 3200, q: 'u' },
  pelo_yeti:    { n: 'Tufo de Pelo de Yeti',      ic: 'pele',     type: 'junk', stack: 1,  sell: 4000, q: 'u' },
  // quest items
  erva:         { n: 'Erva-prata',          ic: 'erva',     type: 'quest', stack: 20 },
  cogumelo:     { n: 'Cogumelo-lume',       ic: 'cogumelo', type: 'quest', stack: 20 },
  cristal:      { n: 'Cristal de Gelo',     ic: 'cristal',  type: 'quest', stack: 20 },
  rede:         { n: 'Rede de Nilo',        ic: 'rede',     type: 'quest', stack: 1 },
  presa_javali: { n: 'Presa de Javali',     ic: 'presa',    type: 'quest', stack: 20 },
  ferrao:       { n: 'Ferrão de Escorpião', ic: 'ferrao',   type: 'quest', stack: 20 },
  escama:       { n: 'Escama de Lagarto',   ic: 'escama',   type: 'quest', stack: 20 },
  fragmento:    { n: 'Fragmento Rúnico',    ic: 'fragmento',type: 'quest', stack: 20 },
  bolsa_veneno: { n: 'Glândula de Veneno',  ic: 'lodo',     type: 'quest', stack: 20 },
  seda_negra:   { n: 'Seda Negra Intacta',  ic: 'teia',     type: 'quest', stack: 20 },
  pele_branca:  { n: 'Pele Branca Perfeita',ic: 'pele',     type: 'quest', stack: 20 },
  crina_hiena:  { n: 'Crina de Hiena',      ic: 'juba',     type: 'quest', stack: 20 },
  pinca_grande: { n: 'Pinça Gigante',       ic: 'ferrao',   type: 'quest', stack: 20 },
  brasa_viva:   { n: 'Brasa Viva',          ic: 'coracao',  type: 'quest', stack: 20 },
  // bags
  bolsa6:  { n: 'Bolsa de Linho',      ic: 'bolsa', type: 'bag', slots: 6,  sell: 40,  stack: 1, q: 'c' },
  bolsa8:  { n: 'Bolsa de Couro',      ic: 'bolsa', type: 'bag', slots: 8,  sell: 100, stack: 1, q: 'c' },
  bolsa10: { n: 'Bolsa de Lã',         ic: 'bolsa', type: 'bag', slots: 10, sell: 250, stack: 1, q: 'c' },
  bolsa12: { n: 'Bolsa de Seda Negra', ic: 'bolsa', type: 'bag', slots: 12, sell: 600, stack: 1, q: 'u' },
  // hand-named epics/blues: quest rewards, bosses, rares
  presa_rei:      { n: 'Presa do Lobo Rei',        ic: 'garra_rubi',      type: 'art', ilvl: 10, req: 4,  hp: 30,  dmg: 6,  mp: 0,   sell: 400,  q: 'r' },
  manto_gelo:     { n: 'Fragmento do Inverno',     ic: 'runa_safira',     type: 'art', ilvl: 34, req: 26, hp: 260, dmg: 12, mp: 120, sell: 2600, q: 'r' },
  coracao_velmor: { n: 'Coração de Velmor',        ic: 'orbe_topazio',    type: 'art', ilvl: 38, req: 25, hp: 340, dmg: 24, mp: 160, sell: 4000, q: 'e' },
  raro_chifre:    { n: 'Chifre-de-Trovão',         ic: 'pena_safira',     type: 'art', ilvl: 12, req: 3,  hp: 50,  dmg: 9,  mp: 40,  sell: 700,  q: 'e' },
  raro_musgo:     { n: 'Semente da Mãe-Musgo',     ic: 'idolo_esmeralda', type: 'art', ilvl: 16, req: 6,  hp: 160, dmg: 6,  mp: 50,  sell: 1000, q: 'e' },
  raro_areia:     { n: 'Olho de Areia Viva',       ic: 'orbe_topazio',    type: 'art', ilvl: 20, req: 9,  hp: 110, dmg: 16, mp: 60,  sell: 1400, q: 'e' },
  raro_hidra:     { n: 'Tridente de Escamas',      ic: 'garra_esmeralda', type: 'art', ilvl: 26, req: 15, hp: 180, dmg: 18, mp: 80,  sell: 1800, q: 'e' },
  raro_olho:      { n: 'Íris do Vazio',            ic: 'orbe_ametista',   type: 'art', ilvl: 31, req: 21, hp: 120, dmg: 24, mp: 200, sell: 2300, q: 'e' },
  raro_yeti:      { n: 'Coroa do Yeti Ancestral',  ic: 'coroa_safira',    type: 'art', ilvl: 38, req: 27, hp: 380, dmg: 26, mp: 180, sell: 5000, q: 'e' },
};

// --- generated artifact catalogue -------------------------------------------------------------
// Per level band: COMMON pool (white/green/blue) drops from normal mobs and elites (low chance);
// RARE pool (blue/purple, ~25% stronger, distinct names) drops only from rare monsters and bosses.
// Later: DUNGEON pool (exclusive to DGs).
(function () {
  let seed = 1337; const rnd = () => (seed = (seed * 16807) % 2147483647) / 2147483647;
  const pick = a => a[Math.floor(rnd() * a.length)];
  const BASES = [['anel', 'Anel'], ['amuleto', 'Amuleto'], ['talisma', 'Talismã'], ['tomo', 'Tomo'], ['broche', 'Broche'], ['sinete', 'Sinete'], ['orbe', 'Orbe'],
    ['totem', 'Totem'], ['pena', 'Pena'], ['calice', 'Cálice'], ['coroa', 'Diadema'], ['runa', 'Runa'], ['idolo', 'Ídolo'], ['garra', 'Garra']];
  const GEM = { rubi: 'dmg', safira: 'mp', esmeralda: 'hp', ametista: 'mpdmg', topazio: 'hpdmg' };
  const FLAV = { dmg: 'Afiado', hp: 'Resistente', mp: 'Sereno', mpdmg: 'Arcano', hpdmg: 'Firme' };
  const RARE_PRE = ['Relíquia', 'Herança', 'Eco', 'Juramento', 'Sinal', 'Lamento', 'Bênção', 'Fúria', 'Segredo', 'Promessa'];
  const BANDS = [
    [1, 4, ['da Pradaria', 'do Lobo Cinzento', 'de Aldren', 'do Viajante', 'do Recruta', 'da Colheita', 'do Pastor'], 'do Uivo Primeiro'],
    [4, 8, ['da Floresta', 'do Javali', 'do Caçador', 'do Musgo', 'das Teias', 'do Lenhador', 'da Trilha Verde'], 'da Raiz Antiga'],
    [8, 11, ['do Desfiladeiro', 'do Escorpião', 'da Areia Rubra', 'do Sol Seco', 'do Andarilho', 'do Ferrão', 'da Escama'], 'do Sol Partido'],
    [11, 14, ['da Savana', 'da Hiena', 'do Capim Dourado', 'da Acácia', 'do Rastreador', 'do Cupinzeiro', 'do Horizonte'], 'do Leão sem Nome'],
    [14, 17, ['do Pântano', 'dos Lodosos', 'da Névoa', 'do Brejo', 'da Maré Baixa', 'do Pescador', 'de Brumamar'], 'da Água Parada'],
    [17, 20, ['da Costa', 'dos Naufrágios', 'do Coral', 'da Maré Alta', 'do Marujo', 'da Pérola', 'do Farol'], 'do Navio Perdido'],
    [20, 23, ['do Bosque Sombrio', 'da Sombra', 'do Luar Roxo', 'do Vazio', 'da Teia Negra', 'do Uivo', 'da Noite Longa'], 'do Olho Fechado'],
    [23, 26, ['de Velmor', 'das Runas', 'do Guardião', 'dos Antigos', 'da Pedra Viva', 'do Arqueólogo', 'do Pilar Partido'], 'do Rei de Pedra'],
    [26, 28, ['dos Picos', 'do Inverno', 'da Geada', 'do Yeti', 'do Norte Eterno', 'da Batedora', 'da Avalanche'], 'da Primeira Neve'],
    [28, 30, ['das Cinzas', 'do Magma', 'da Brasa', 'da Obsidiana', 'da Forja', 'do Vulcão', 'da Fumaça'], 'do Coração do Vulcão'],
    // --- Terras de Além-Mar
    [30, 33, ['da Selva', 'da Pantera', 'do Cipó', 'da Orquídea', 'do Desbravador', 'da Copa Alta', 'do Amanhecer'], 'da Rainha Verde'],
    [33, 36, ['do Recife', 'do Coral Vivo', 'da Serpente', 'da Espuma', 'do Mergulhador', 'da Concha', 'da Maré Turquesa'], 'do Leviatã'],
    [36, 39, ['do Mangue', 'da Raiz Afogada', 'do Espectro', 'da Lanterna', 'do Lamento', 'da Sombra Úmida', 'do Barqueiro'], 'da Noite sem Lua'],
    [39, 42, ['dos Fungos', 'do Esporo', 'de Sahrim', 'do Oásis', 'do Vidro', 'da Duna', 'do Mercador'], 'do Sol Vítreo'],
    [42, 45, ['das Terras Partidas', 'da Fenda', 'do Vazio', 'da Queda', 'da Ponte Quebrada', 'do Eco', 'da Rachadura'], 'do Céu Partido'],
    [45, 48, ['do Cristal', 'de Lunária', 'do Luar', 'do Poço da Lua', 'da Sacerdotisa', 'do Prisma', 'da Aurora'], 'da Lua Cheia'],
    [48, 51, ['do Outono', 'da Folha Rubra', 'do Âmbar', 'do Patrulheiro', 'da Colheita Eterna', 'do Galho Velho', 'do Vento Frio'], 'da Última Folha'],
    [51, 54, ['dos Ossos', 'do Draco', 'de Vorath', 'do Sepulcro', 'da Medula', 'da Sentinela', 'do Crânio'], 'do Rei sem Carne'],
    [54, 57, ['do Cemitério', 'dos Afogados', 'da Lápide', 'do Abismo', 'da Runa Roxa', 'do Arcano', 'do Sussurro'], 'do Último Suspiro'],
    [57, 60, ['da Tempestade', 'do Trovão', 'de Tyrvax', 'do Relâmpago', 'do Trono', 'do Céu Ferido', 'do Furacão'], 'do Olho da Tempestade'],
  ];
  const QM = { c: .7, u: 1, r: 1.35, e: 1.8 };
  window.ART_BANDS = [];
  function mk(id, name, bk, gem, ilvl, req, q, boost) {
    const bud = ilvl * QM[q] * (boost || 1), f = GEM[gem]; let hp = 0, dmg = 0, mp = 0;
    if (f === 'dmg') dmg = Math.round(bud * .36); if (f === 'hp') hp = Math.round(bud * 4.2); if (f === 'mp') mp = Math.round(bud * 3.2);
    if (f === 'mpdmg') { dmg = Math.round(bud * .2); mp = Math.round(bud * 1.6); } if (f === 'hpdmg') { hp = Math.round(bud * 2.2); dmg = Math.round(bud * .18); }
    ITEMS[id] = { n: name, ic: `${bk}_${gem}`, type: 'art', ilvl, req, hp, dmg, mp, sell: Math.round(ilvl * ({ c: 4, u: 9, r: 18, e: 36 })[q] * (boost || 1)), q, stack: 1 };
    return id;
  }
  BANDS.forEach(([a, b, sufs, rareSuf], bi) => {
    const band = { min: a, max: b, c: [], u: [], r: [], rare: [] };
    const mid = (a + b) / 2 * 1.25;
    for (const [q, n] of [['c', 3], ['u', 10], ['r', 6]]) for (let i = 0; i < n; i++) {
      const [bk, bn] = pick(BASES), gem = pick(Object.keys(GEM)), suf = sufs[(i + (q === 'r' ? 3 : 0)) % sufs.length];
      const ilvl = Math.round(mid + (q === 'r' ? 3 : q === 'c' ? -2 : 0) + rnd() * 2);
      band[q].push(mk(`art${bi}${q}${i}`, q === 'c' ? `${bn} ${FLAV[GEM[gem]]}` : `${bn} ${suf}`, bk, gem, ilvl, a, q));
    }
    // rare-monster pool: 3 blue + 2 purple, stronger and with their own naming
    for (let i = 0; i < 5; i++) {
      const q = i < 3 ? 'r' : 'e', [bk, bn] = pick(BASES), gem = pick(Object.keys(GEM));
      const ilvl = Math.round(mid + (q === 'e' ? 7 : 5));
      band.rare.push(mk(`rara${bi}${i}`, `${pick(RARE_PRE)} ${rareSuf}`, bk, gem, ilvl, a, q, 1.25));
    }
    ART_BANDS.push(band);
  });
})();
function bandFor(lv) { for (let i = ART_BANDS.length - 1; i >= 0; i--) if (lv >= ART_BANDS[i].min) return ART_BANDS[i]; return ART_BANDS[0]; }
// Drop chances for artifacts (very low on normal mobs)
const DROP = {
  normal: { chance: .012, q: [['c', .45], ['u', .50], ['r', .05]] },
  elite:  { chance: .06,  q: [['u', .80], ['r', .20]] },
  rare:   { chance: .60 },   // + the creature's own epic chance below
  rareEpic: .20,
  boss:   { chance: 1 },
};

// ------------------------------------------------------------------ travel
const FLIGHTS = {
  vila:  { n: 'Cidade Real de Aldren',    region: 'vila',  npc: 'garrik' },
  porto: { n: 'Porto de Brumamar', region: 'porto', npc: 'lysa' },
  picos: { n: 'Posto da Geada',    region: 'picos', npc: 'thorvald' },
};
const INNS = {
  vila:  { n: 'Taverna do Javali Dourado', region: 'vila',  npc: 'hilda' },
  porto: { n: 'Taverna da Âncora',         region: 'porto', npc: 'bento' },
};

// ------------------------------------------------------------------ NPCs  (row = sprite row in npcs.png)
const NPCS = {
  mirena: { n: 'Capitã Mirena', t: 'Guarda de Aldren', row: 0, hi: 'Paladino! Aldren precisa de braços fortes. Os ermos estão cada vez mais perigosos.' },
  tobias: { n: 'Tobias', t: 'Fazendeiro', row: 1, hi: 'Ah, que bom ver um rosto amigo. A colheita não espera, mas a febre da minha Marta também não.' },
  brann:  { n: 'Brann', t: 'Ferreiro', row: 2, hi: 'Martelo bonito esse seu. Se quiser algo que brilhe no pescoço, tenho uns artefatos.', shop: 'brann' },
  elena:  { n: 'Irmã Elena', t: 'Poções e Bênçãos', row: 3, hi: 'Que a Luz te guarde, paladino. Precisa de poções?', shop: 'elena' },
  yorik:  { n: 'Yorik', t: 'Caçador', row: 4, hi: 'Shh... dá pra ouvir as aranhas daqui. A floresta ao norte anda inquieta.' },
  nilo:   { n: 'Nilo', t: 'Pescador e Mercador', row: 5, hi: 'Bem-vindo a Brumamar! O mar anda calmo... é a terra que me preocupa.', shop: 'nilo' },
  doran:  { n: 'Mestre Doran', t: 'Arqueólogo', row: 6, hi: 'Velmor! Uma cidade inteira engolida pelo tempo, a oeste daqui. E guardada por pedras que andam.' },
  sigrid: { n: 'Sigrid', t: 'Batedora do Norte', row: 7, hi: 'Pouca gente sobe até os Picos. Os que sobem, eu costumo enterrar.', shop: 'sigrid' },
  garrik: { n: 'Garrik', t: 'Mestre dos Grifos', row: 8, hi: 'Os grifos estão descansados. Para onde vamos?', flight: 'vila' },
  lysa:   { n: 'Lysa', t: 'Mestra dos Grifos', row: 9, hi: 'Vento bom hoje! Quer voar?', flight: 'porto' },
  thorvald:{ n: 'Thorvald', t: 'Mestre dos Grifos', row: 10, hi: 'Aqui em cima o ar corta. Mas os grifos adoram.', flight: 'picos', shop: 'thorvald' },
  hilda:  { n: 'Hilda', t: 'Taverneira', row: 11, hi: 'Bem-vindo ao Javali Dourado! Cama quente, pão fresco e cerveja gelada.', inn: 'vila', shop: 'inn1' },
  bento:  { n: 'Bento', t: 'Taverneiro', row: 12, hi: 'A Âncora nunca fecha, marinheiro. Senta, come alguma coisa.', inn: 'porto', shop: 'inn2' },
  ivo:    { n: 'Capitão Ivo', t: 'Navio Estrela-do-Mar', row: 13, hi: 'O Estrela-do-Mar cruza o oceano até as Terras de Além-Mar. Do outro lado só vai quem já é lenda por aqui.', ship: 1 },
  kael:   { n: 'Kael', t: 'Rastreador da Savana', row: 4, hi: 'Na savana, quem corre é presa. Quem espera... também. Fica esperto.', shop: 'kael' },
  marisa: { n: 'Marisa', t: 'Catadora de Naufrágios', row: 9, hi: 'Cada navio afundado aqui tem uma história. E um baú, se você tiver sorte.', shop: 'marisa' },
  ysolda: { n: 'Ysolda', t: 'Forjadora das Cinzas', row: 11, hi: 'O fogo do vulcão forja o melhor aço do continente. Se você sobreviver ao calor.', shop: 'ysolda' },
};
const SHOPS = {
  brann:    [['art0c0', 0], ['art0c1', 0], ['art0c2', 0], ['art1c0', 0], ['art1c1', 0], ['art2c0', 0], ['bolsa8', 450]],
  elena:    [['pocao', 25], ['pocao2', 120], ['pocao3', 400], ['mana1', 25], ['mana2', 120], ['mana3', 400], ['bolsa6', 150]],
  nilo:     [['pocao', 25], ['pocao2', 120], ['mana1', 25], ['mana2', 120], ['peixe', 70], ['suco', 70], ['bolsa8', 450], ['bolsa10', 1200], ['art4c0', 0], ['art4c1', 0], ['art5c0', 0]],
  kael:     [['pocao2', 120], ['mana2', 120], ['queijo', 30], ['leite', 30], ['art3c0', 0], ['art3c1', 0], ['art3c2', 0]],
  marisa:   [['pocao2', 120], ['mana2', 120], ['peixe', 70], ['suco', 70], ['art5c1', 0], ['art5c2', 0], ['bolsa10', 1200]],
  sigrid:   [['pocao3', 400], ['mana3', 400], ['torta', 220], ['agua2', 220], ['art8c0', 0], ['art8c1', 0]],
  thorvald: [['carne', 140], ['cha', 140], ['bolsa12', 3000], ['art7c0', 0], ['art7c1', 0]],
  ysolda:   [['pocao3', 400], ['mana3', 400], ['torta', 220], ['agua2', 220], ['art9c0', 0], ['art9c1', 0], ['art9c2', 0]],
  inn1:     [['pao', 5], ['queijo', 30], ['carne', 140], ['agua', 5], ['leite', 30], ['cha', 140]],
  inn2:     [['pao', 5], ['queijo', 30], ['peixe', 70], ['torta', 220], ['agua', 5], ['leite', 30], ['suco', 70], ['agua2', 220]],
};

// ------------------------------------------------------------------ quests (xp/money computed from the level in game.js)
// type: kill | loot (drop from mob) | collect (node on the ground) | talk (go speak with npc)
const QUESTS = [
  { id: 'q1', giver: 'mirena', lv: 1, t: 'Ameaça na Pradaria', txt: 'Os lobos da Pradaria estão atacando as carroças que vêm para a vila. Siga a estrada para o LESTE e abata 6 Lobos Cinzentos.', obj: { type: 'kill', mob: 'lobo', n: 6 }, end: 'Ótimo trabalho. As carroças já voltaram a passar.' },
  { id: 'q2', giver: 'tobias', lv: 2, t: 'Erva-prata', txt: 'O chá de erva-prata baixa a febre. Ela brilha prateada no meio do mato, na Pradaria (leste) e na Floresta (norte). Me traga 5.', obj: { type: 'collect', item: 'erva', n: 5 }, end: 'Que a Luz te pague! A Marta vai melhorar.' },
  { id: 'q20', giver: 'hilda', lv: 2, t: 'Ensopado da Casa', txt: 'Meu ensopado leva pele de lobo pra dar gosto — não pergunta. Traga 5 Peles de Lobo Rasgadas da Pradaria.', obj: { type: 'loot', item: 'pele_lobo', mob: 'lobo', chance: .5, n: 5 }, end: 'Hm! Vai ficar uma delícia. Leve uns pães.', give: [['pao', 5], ['agua', 5]] },
  { id: 'q3', giver: 'mirena', req: 'q1', lv: 4, t: 'O Lobo Rei', txt: 'Os lobos têm um líder: uma fera negra de juba branca. Ele vive num covil de pedras no NORDESTE da Pradaria. É um chefe — leve poções. Acabe com ele.', obj: { type: 'kill', mob: 'lobo_rei', n: 1 }, art: 'presa_rei', end: 'A Pradaria respira de novo. Fique com a presa dele — você mereceu.' },
  { id: 'q4', giver: 'yorik', lv: 4, t: 'Teias na Floresta', txt: 'Aranhas de musgo cobriram as trilhas de caça na Floresta de Aldren, ao NORTE. Mate 8 delas.', obj: { type: 'kill', mob: 'aranha', n: 8 }, end: 'As trilhas estão limpas. Belo serviço.' },
  { id: 'q5', giver: 'brann', lv: 5, t: 'Presas de Javali', txt: 'Presa de javali dá o melhor cabo de faca. Os javalis da Floresta (NORTE) têm presas boas — me traga 6.', obj: { type: 'loot', item: 'presa_javali', mob: 'javali', chance: .6, n: 6 }, end: 'Hah! Essas vão virar coisa bonita.' },
  { id: 'q21', giver: 'yorik', req: 'q4', lv: 6, t: 'O Javali Grande', txt: 'Os javalis estão derrubando as armadilhas. Mate 10 Javalis da Mata pra eu poder trabalhar.', obj: { type: 'kill', mob: 'javali', n: 10 }, end: 'Agora sim, as armadilhas ficam de pé.' },
  { id: 'q6', giver: 'elena', lv: 8, t: 'Ferrões para Antídoto', txt: 'Preciso de ferrões de escorpião para preparar antídotos. Os escorpiões vivem no Desfiladeiro Seco, ao SUL. Traga 6.', obj: { type: 'loot', item: 'ferrao', mob: 'escorpiao', chance: .55, n: 6 }, end: 'Abençoado seja. Leve estas poções.', give: [['pocao2', 3]] },
  { id: 'q7', giver: 'yorik', req: 'q4', lv: 9, t: 'Escamas de Lagarto', txt: 'Os lagartos-vela do Desfiladeiro (SUL) têm escamas duras como couro curtido. Traga 6 escamas.', obj: { type: 'loot', item: 'escama', mob: 'lagarto', chance: .6, n: 6 }, end: 'Isso vai virar uma armadura de primeira.' },
  { id: 'q22', giver: 'mirena', req: 'q3', lv: 10, t: 'Ninho no Desfiladeiro', txt: 'Os escorpiões estão se multiplicando no Desfiladeiro, ao SUL. Mate 12 antes que cheguem às fazendas.', obj: { type: 'kill', mob: 'escorpiao', n: 12 }, end: 'Bom. O Tobias vai dormir melhor.' },
  { id: 'q23', giver: 'brann', req: 'q5', lv: 10, t: 'Carapaças para Escudos', txt: 'Carapaça de escorpião aguenta pancada. Traga 8 do Desfiladeiro.', obj: { type: 'loot', item: 'carapaca', mob: 'escorpiao', chance: .55, n: 8 }, end: 'Vou fazer escudos pra guarda inteira.' },
  { id: 'q30', giver: 'mirena', req: 'q22', lv: 11, t: 'Rumo à Savana', txt: 'Um rastreador chamado Kael pediu reforços na Savana Dourada, a LESTE da Pradaria. Vá até o acampamento dele.', obj: { type: 'talk', npc: 'kael' }, end: 'Finalmente alguém de armadura! Bem-vindo à savana.' },
  { id: 'q31', giver: 'kael', lv: 11, t: 'Risadas na Noite', txt: 'As hienas malhadas atacam o acampamento toda noite. Mate 12.', obj: { type: 'kill', mob: 'hiena', n: 12 }, end: 'Silêncio... que coisa boa.' },
  { id: 'q32', giver: 'kael', lv: 12, t: 'Crina de Hiena', txt: 'A crina das hienas faz as melhores cordas de arco. Traga 8.', obj: { type: 'loot', item: 'crina_hiena', mob: 'hiena', chance: .5, n: 8 }, end: 'Cordas para um ano inteiro!', give: [['queijo', 5], ['leite', 5]] },
  { id: 'q33', giver: 'kael', req: 'q31', lv: 13, t: 'Lagartos no Capim', txt: 'Lagartos-vela vieram do Desfiladeiro e tomaram o capim alto. Mate 10.', obj: { type: 'kill', mob: 'lagarto', n: 10 }, end: 'A savana é das hienas e minha. Não de lagarto.' },
  { id: 'q8', giver: 'tobias', req: 'q2', lv: 14, t: 'Cogumelo-lume', txt: 'O curandeiro disse que cogumelo-lume cura de vez. Ele brilha verde no Pântano dos Lodosos, a OESTE da vila. Traga 7.', obj: { type: 'collect', item: 'cogumelo', n: 7 }, end: 'Nunca vou esquecer isso, paladino.' },
  { id: 'q9', giver: 'mirena', req: 'q22', lv: 14, t: 'Os Lodosos', txt: 'Criaturas meio sapo, meio peixe saíram do Pântano (OESTE) e estão roubando redes e ovelhas. Mate 12 Lodosos.', obj: { type: 'kill', mob: 'lodoso', n: 12 }, end: 'O pântano vai pensar duas vezes antes de vir aqui.' },
  { id: 'q24', giver: 'elena', req: 'q6', lv: 15, t: 'Veneno do Brejo', txt: 'As glândulas dos lodosos dão um veneno que, bem destilado, vira remédio. Traga 8.', obj: { type: 'loot', item: 'bolsa_veneno', mob: 'lodoso', chance: .55, n: 8 }, end: 'Perfeitas. Quase nenhuma estourou!', give: [['mana2', 3]] },
  { id: 'q9b', giver: 'mirena', req: 'q9', lv: 16, t: 'Rumo a Brumamar', txt: 'Chegou um pedido de ajuda do Porto de Brumamar, no SUDESTE. Procure Nilo, o pescador.', obj: { type: 'talk', npc: 'nilo' }, end: 'Então Mirena te mandou! Graças à Luz.' },
  { id: 'q10', giver: 'nilo', lv: 16, t: 'A Rede Perdida', txt: 'Os lodosos roubaram minha rede da família. Ela está no acampamento deles, no SUDOESTE do Pântano. Traga ela de volta.', obj: { type: 'collect', item: 'rede', n: 1 }, end: 'Minha rede! Era do meu avô...', art: 'art4u0' },
  { id: 'q34', giver: 'nilo', lv: 17, t: 'A Costa dos Naufrágios', txt: 'A Marisa cata destroços na costa a LESTE daqui. Ela precisa de proteção. Vá falar com ela.', obj: { type: 'talk', npc: 'marisa' }, end: 'O Nilo te mandou? Ele é um amor. Tenho serviço.' },
  { id: 'q35', giver: 'marisa', lv: 17, t: 'Pinças Gigantes', txt: 'Os caranguejos-pinça protegem os baús dos naufrágios. Traga 8 pinças gigantes.', obj: { type: 'loot', item: 'pinca_grande', mob: 'caranguejo', chance: .5, n: 8 }, end: 'Ótimo! Dá pra abrir até baú enferrujado com isso.' },
  { id: 'q36', giver: 'marisa', lv: 18, t: 'Maré de Lodo', txt: 'Lodosos do mar sobem a praia na maré cheia. Mate 12.', obj: { type: 'kill', mob: 'lodoso_mar', n: 12 }, end: 'A praia é nossa de novo.', give: [['peixe', 5], ['suco', 5]] },
  { id: 'q37', giver: 'marisa', req: 'q35', lv: 19, t: 'Caranguejos Demais', txt: 'Eles não param de nascer! Mate 14 Caranguejos-Pinça.', obj: { type: 'kill', mob: 'caranguejo', n: 14 }, end: 'Ufa. Já dá pra andar na areia.' },
  { id: 'q11', giver: 'nilo', req: 'q10', lv: 20, t: 'Sombras no Bosque', txt: 'Algo escuro cresce no Bosque Sombrio, ao NORTE da Pradaria. Aranhas roxas descem até a estrada. Mate 10.', obj: { type: 'kill', mob: 'aranha_sombria', n: 10 }, end: 'Sombrio mesmo... obrigado.' },
  { id: 'q25', giver: 'nilo', req: 'q11', lv: 21, t: 'Seda Negra', txt: 'A seda das aranhas sombrias vale ouro nos mercados de Além-Mar. Traga 8 fios intactos.', obj: { type: 'loot', item: 'seda_negra', mob: 'aranha_sombria', chance: .5, n: 8 }, end: 'Isso paga uma viagem inteira!', give: [['bolsa12', 1]] },
  { id: 'q12', giver: 'nilo', req: 'q11', lv: 22, t: 'Uivos Sombrios', txt: 'E os lobos do Bosque mudaram de cor. Ficaram roxos, de olhar vazio. Mate 10 Lobos Sombrios.', obj: { type: 'kill', mob: 'lobo_sombrio', n: 10 }, end: 'Isso não é natural. Fale com o Doran sobre isso.' },
  { id: 'q13', giver: 'doran', lv: 23, t: 'Pedras que Andam', txt: 'As Ruínas de Velmor ficam no SUDOESTE do continente. Golens de pedra guardam tudo. Derrube 8 para eu poder estudar o lugar.', obj: { type: 'kill', mob: 'golem', n: 8 }, end: 'Fascinante! As runas ainda brilham...' },
  { id: 'q26', giver: 'doran', lv: 24, t: 'Ferrões Rubros', txt: 'Escorpiões rubros fizeram ninho entre as colunas de Velmor. Mate 12 — eles atrapalham a escavação.', obj: { type: 'kill', mob: 'escorpiao_rubro', n: 12 }, end: 'Finalmente posso cavar em paz.' },
  { id: 'q14', giver: 'doran', req: 'q13', lv: 24, t: 'Fragmentos Rúnicos', txt: 'Os golens carregam fragmentos rúnicos no peito. Traga 8 e eu descubro quem os acordou.', obj: { type: 'loot', item: 'fragmento', mob: 'golem', chance: .5, n: 8 }, end: 'Estas runas... são de um guardião antigo.' },
  { id: 'q16', giver: 'yorik', req: 'q7', lv: 25, t: 'Rumo aos Picos', txt: 'Minha velha amiga Sigrid vigia os Picos Gelados, no NOROESTE. Ela mandou um corvo pedindo ajuda. Vá até ela.', obj: { type: 'talk', npc: 'sigrid' }, end: 'O Yorik ainda lembra de mim? Ótimo. Preciso de alguém forte.' },
  { id: 'q15', giver: 'doran', req: 'q14', lv: 26, t: 'O Golem Ancião', txt: 'Um Golem Ancião dorme no círculo de pilares no NOROESTE das Ruínas. É ele que acorda os outros. Precisa ser destruído.', obj: { type: 'kill', mob: 'golem_anciao', n: 1 }, art: 'coracao_velmor', end: 'Você fez história, paladino. Leve o coração dele — ainda pulsa com luz.' },
  { id: 'q17', giver: 'sigrid', lv: 26, t: 'Uivos no Gelo', txt: 'Os lobos do gelo cercam meu acampamento à noite. Mate 12.', obj: { type: 'kill', mob: 'lobo_gelo', n: 12 }, end: 'Hoje eu durmo.' },
  { id: 'q18', giver: 'sigrid', lv: 26, t: 'Cristais de Gelo', txt: 'Cristais de gelo mantêm o fogo azul dos templos aceso. Junte 6 pelos Picos.', obj: { type: 'collect', item: 'cristal', n: 6 }, end: 'Perfeitos. Nem uma rachadura.' },
  { id: 'q27', giver: 'thorvald', lv: 27, t: 'Pele para os Grifos', txt: 'Os grifos sentem frio nas rotas do norte. Preciso de 8 Peles Brancas Perfeitas dos lobos do gelo.', obj: { type: 'loot', item: 'pele_branca', mob: 'lobo_gelo', chance: .5, n: 8 }, end: 'Os grifos agradecem. Eu também.' },
  { id: 'q19', giver: 'sigrid', req: 'q17', lv: 27, t: 'Gigantes de Gelo', txt: 'Golens de gelo desceram das montanhas. Algo os está chamando. Derrube 8.', obj: { type: 'kill', mob: 'golem_gelo', n: 8 }, art: 'manto_gelo', end: 'Leve este fragmento do inverno. Que ele te proteja.' },
  { id: 'q38', giver: 'sigrid', req: 'q19', lv: 28, t: 'Fumaça no Leste', txt: 'Há fumaça subindo dos Cumes de Cinza, a LESTE do Bosque Sombrio. Uma forjadora chamada Ysolda vive lá. Vá ver o que está acontecendo.', obj: { type: 'talk', npc: 'ysolda' }, end: 'A Sigrid te mandou? O vulcão acordou, e trouxe filhos.' },
  { id: 'q39', giver: 'ysolda', lv: 28, t: 'Salamandras', txt: 'As salamandras de cinza estão invadindo a forja. Mate 14.', obj: { type: 'kill', mob: 'salamandra', n: 14 }, end: 'A forja voltou a ser minha.' },
  { id: 'q40', giver: 'ysolda', lv: 29, t: 'Brasas Vivas', txt: 'Os golens de magma guardam brasas vivas no peito. Com elas eu forjo coisa que nem o Brann sonha. Traga 6.', obj: { type: 'loot', item: 'brasa_viva', mob: 'golem_magma', chance: .5, n: 6 }, end: 'Ainda quentes! Que beleza.', give: [['torta', 5], ['agua2', 5]] },
  { id: 'q41', giver: 'ysolda', req: 'q39', lv: 30, t: 'O Coração do Vulcão', txt: 'Mate 10 Golens de Magma. Só assim o vulcão volta a dormir.', obj: { type: 'kill', mob: 'golem_magma', n: 10 }, end: 'O chão parou de tremer. Você é uma lenda, paladino.' },
  { id: 'q28', giver: 'ysolda', req: 'q41', lv: 30, t: 'Além do Mar', txt: 'Lendas não ficam paradas. Ao NORTE da Caldeira de Brasa, o Passo das Brasas sobe até a Orla Esmeralda e as Terras de Além-Mar. Atravesse e fale com a Capitã Rosa no Porto do Amanhecer.', obj: { type: 'talk', npc: 'rosa' }, end: 'A forjadora mandou você por terra? Corajoso. Bem-vindo às Terras de Além-Mar. Guarde este bilhete: meu navio leva você de volta a Brumamar quando quiser.', give: [['bilhete', 1]] },
];

// ------------------------------------------------------------------ elements: part of a monster's hit is elemental (resist reduces it)
const ELEM = { fogo: { n: 'Fogo', c: '#ff8a3a' }, agua: { n: 'Água', c: '#6cc6ff' }, veneno: { n: 'Veneno', c: '#8ee04a' }, raio: { n: 'Raio', c: '#f4f080' } };
const MOB_ELEM = { aranha: 'veneno', escorpiao: 'veneno', escorpiao_rubro: 'veneno', lodoso: 'veneno', hidra_lodo: 'veneno', aranha_sombria: 'veneno',
  lodoso_mar: 'agua', lobo_gelo: 'agua', golem_gelo: 'agua', yeti: 'agua', caranguejo: 'agua',
  salamandra: 'fogo', golem_magma: 'fogo', rasga_areia: 'fogo', cervo_trovao: 'raio', olho_vazio: 'raio' };

// ------------------------------------------------------------------ talent tree (short, WoW-style): 1 point per level from 10
// tier t needs 3*t points spent in that branch
const TALENTS = {
  protecao: { n: 'Proteção', c: '#5a96ff', list: [
    { id: 'pele',     n: 'Pele de Ferro',          t: 0, max: 5, d: r => `+${4 * r}% de vida máxima`, ic: 'vigor' },
    { id: 'bastiao',  n: 'Bastião',                t: 0, max: 3, d: r => `-${2 * r}% de dano recebido`, ic: 'resistencia' },
    { id: 'muralha',  n: 'Muralha Sagrada',        t: 1, max: 2, d: r => `Escudo de Luz dura +${r}s`, ic: 'escudo_luz' },
    { id: 'resel',    n: 'Resistência Elemental',  t: 1, max: 3, d: r => `+${10 * r}% de resistência a Fogo, Água, Veneno e Raio`, ic: 'elemental' },
    { id: 'folego',   n: 'Fôlego Inabalável',      t: 2, max: 3, d: r => `Regenera ${2 * r}% da vida por segundo fora de combate a mais`, ic: 'vigor' },
    { id: 'egide',    n: 'Égide',                  t: 3, max: 1, d: r => `O Escudo de Luz também cura ${25 * r}% da vida`, ic: 'bencao' },
  ] },
  retribuicao: { n: 'Retribuição', c: '#ff6a5a', list: [
    { id: 'braco',    n: 'Braço Forte',            t: 0, max: 5, d: r => `+${3 * r}% de dano`, ic: 'poder' },
    { id: 'certeiro', n: 'Golpe Certeiro',         t: 0, max: 5, d: r => `+${2 * r}% de chance de crítico`, ic: 'critico' },
    { id: 'impeto',   n: 'Ímpeto',                 t: 1, max: 3, d: r => `+${4 * r}% de velocidade de movimento`, ic: 'velocidade' },
    { id: 'furia',    n: 'Fúria Justa',            t: 1, max: 2, d: r => `Críticos causam +${25 * r}% de dano`, ic: 'critico' },
    { id: 'pesado',   n: 'Martelo Pesado',         t: 2, max: 3, d: r => `+${10 * r}% de dano do Martelo Sagrado e da Terra Santa`, ic: 'martelo_luz' },
    { id: 'julgamento', n: 'Julgamento',           t: 3, max: 1, d: r => `Ataques básicos têm 15% de chance de chamar um raio sagrado (+60% dano)`, ic: 'golpe' },
  ] },
  sagrado: { n: 'Sagrado', c: '#f4d040', list: [
    { id: 'devocao',  n: 'Devoção',                t: 0, max: 5, d: r => `+${5 * r}% de mana máxima`, ic: 'sabedoria' },
    { id: 'luz',      n: 'Luz Interior',           t: 0, max: 3, d: r => `+${6 * r}% de poder de habilidade`, ic: 'bencao' },
    { id: 'meditacao',n: 'Meditação',              t: 1, max: 3, d: r => `+${20 * r}% de regeneração de mana`, ic: 'sabedoria' },
    { id: 'ampla',    n: 'Consagração Ampla',      t: 1, max: 2, d: r => `Terra Santa ${15 * r}% maior`, ic: 'terra_santa' },
    { id: 'rapida',   n: 'Bênção Rápida',          t: 2, max: 3, d: r => `-${8 * r}% de recarga das habilidades`, ic: 'velocidade' },
    { id: 'graca',    n: 'Graça Divina',           t: 3, max: 1, d: r => `Habilidades custam 25% menos mana`, ic: 'bencao' },
  ] },
};
