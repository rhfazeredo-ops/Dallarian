// =====================================================================  TERRAS DE ALÉM-MAR (níveis 30–60)
(function () {
  const J = (id, n, ic, sell, q = 'p', type = 'junk', stack = 20) => ITEMS[id] = { n, ic, type, stack, sell, q };
  const Q = (id, n, ic) => ITEMS[id] = { n, ic, type: 'quest', stack: 20 };

  // ---------------------------------------------------------------- monsters
  Object.assign(MOBS, {
    pantera:          { n: 'Pantera da Selva',      hpM: 1,   dmgM: 1.1, spd: 70, range: 36, r: 13, aggro: 170, cell: 112, img: 'mob_pantera',           loot: [['pele_pantera', .5], ['bigode_pantera', .12]] },
    planta:           { n: 'Boca-de-Cipó',          hpM: 1.2, dmgM: 1.1, spd: 18, range: 60, r: 18, aggro: 120, cell: 112, img: 'mob_planta',            loot: [['seiva', .5], ['semente_rubra', .12]] },
    caranguejo_coral: { n: 'Caranguejo de Coral',   hpM: 1.2, dmgM: 1,   spd: 44, range: 40, r: 15, aggro: 140, cell: 112, img: 'mob_caranguejo_coral',  loot: [['casca_coral', .5], ['perola_negra', .05]] },
    serpente:         { n: 'Serpente do Recife',    hpM: 1,   dmgM: 1.15,spd: 56, range: 42, r: 13, aggro: 160, cell: 112, img: 'mob_serpente',          loot: [['pele_serpente', .5], ['presa_veneno', .12]] },
    espectro:         { n: 'Espectro do Mangue',    hpM: .95, dmgM: 1.2, spd: 52, range: 40, r: 14, aggro: 170, cell: 112, img: 'mob_espectro',          loot: [['trapo', .5], ['ectoplasma', .12]] },
    pantera_sombria:  { n: 'Pantera Sombria',       hpM: 1,   dmgM: 1.15,spd: 72, range: 36, r: 13, aggro: 170, cell: 112, img: 'mob_pantera_sombria',   loot: [['pele_sombria2', .5], ['olho_sombra', .12]] },
    cogumelo:         { n: 'Cogumelo Andante',      hpM: 1.3, dmgM: 1,   spd: 40, range: 40, r: 18, aggro: 130, cell: 112, img: 'mob_cogumelo',          loot: [['chapeu_cogumelo', .5], ['esporo_dourado', .12]] },
    escaravelho:      { n: 'Escaravelho Verde',     hpM: 1.2, dmgM: 1.05,spd: 50, range: 40, r: 15, aggro: 150, cell: 112, img: 'mob_escaravelho',       loot: [['elitro', .5], ['chifre_escaravelho', .12]] },
    escaravelho_vidro:{ n: 'Escaravelho de Vidro',  hpM: 1.25,dmgM: 1.1, spd: 50, range: 40, r: 15, aggro: 150, cell: 112, img: 'mob_escaravelho_vidro', loot: [['caco_vidro', .5], ['lente_natural', .12]] },
    elemental_areia:  { n: 'Elemental de Areia',    hpM: 1.3, dmgM: 1.15,spd: 46, range: 46, r: 18, aggro: 150, cell: 112, img: 'mob_elemental_areia',   loot: [['areia_viva', .5], ['vidro_fundido', .12]] },
    elemental_vazio:  { n: 'Elemental do Vazio',    hpM: 1.3, dmgM: 1.2, spd: 46, range: 46, r: 18, aggro: 160, cell: 112, img: 'mob_elemental_vazio',   loot: [['po_vazio', .5], ['estilhaco_vazio', .12]] },
    espectro_vazio:   { n: 'Sussurrante do Vazio',  hpM: 1,   dmgM: 1.25,spd: 54, range: 40, r: 14, aggro: 170, cell: 112, img: 'mob_espectro_vazio',    loot: [['trapo_roxo', .5], ['eco_preso', .12]] },
    elemental_cristal:{ n: 'Elemental de Cristal',  hpM: 1.35,dmgM: 1.2, spd: 46, range: 46, r: 18, aggro: 150, cell: 112, img: 'mob_elemental_cristal', loot: [['lasca_cristal', .5], ['prisma', .12]] },
    cogumelo_cristal: { n: 'Cogumelo de Cristal',   hpM: 1.35,dmgM: 1.05,spd: 40, range: 40, r: 18, aggro: 130, cell: 112, img: 'mob_cogumelo_cristal',  loot: [['po_brilhante', .5], ['esporo_cristal', .12]] },
    planta_outono:    { n: 'Espinheiro Rubro',      hpM: 1.25,dmgM: 1.15,spd: 20, range: 60, r: 18, aggro: 120, cell: 112, img: 'mob_planta_outono',     loot: [['folha_rubra', .5], ['seiva_ambar', .12]] },
    escaravelho_ambar:{ n: 'Escaravelho de Âmbar',  hpM: 1.25,dmgM: 1.1, spd: 50, range: 40, r: 15, aggro: 150, cell: 112, img: 'mob_escaravelho_ambar', loot: [['elitro_ambar', .5], ['gota_ambar', .12]] },
    esqueleto:        { n: 'Guerreiro Esquelético', hpM: 1.1, dmgM: 1.25,spd: 50, range: 46, r: 14, aggro: 170, cell: 112, img: 'mob_esqueleto',         loot: [['osso_velho', .5], ['espada_enferrujada', .12]] },
    draco_osso:       { n: 'Draco de Ossos',        hpM: 1.4, dmgM: 1.3, spd: 56, range: 50, r: 18, aggro: 170, cell: 112, img: 'mob_draco_osso',        loot: [['osso_draco', .5], ['escama_fossil', .12]] },
    esqueleto_afogado:{ n: 'Afogado',               hpM: 1.15,dmgM: 1.25,spd: 46, range: 46, r: 14, aggro: 170, cell: 112, img: 'mob_esqueleto_afogado', loot: [['osso_limo', .5], ['anel_afogado', .1]] },
    espectro_afogado: { n: 'Lamento Afogado',       hpM: 1,   dmgM: 1.3, spd: 54, range: 40, r: 14, aggro: 170, cell: 112, img: 'mob_espectro_afogado',  loot: [['trapo_verde', .5], ['lagrima_fantasma', .12]] },
    fragmento_abismo: { n: 'Fragmento do Abismo',   hpM: 1.3, dmgM: 1.3, spd: 50, range: 48, r: 18, aggro: 170, cell: 112, img: 'mob_fragmento_abismo',  loot: [['nevoa_roxa', .5], ['runa_viva', .12]] },
    draco_abissal:    { n: 'Draco Abissal',         hpM: 1.4, dmgM: 1.35,spd: 58, range: 50, r: 18, aggro: 180, cell: 112, img: 'mob_draco_abissal',     loot: [['escama_abissal', .5], ['olho_draco', .12]] },
    tempestade:       { n: 'Elemental da Tempestade', hpM: 1.35, dmgM: 1.35, spd: 52, range: 50, r: 18, aggro: 170, cell: 112, img: 'mob_tempestade', loot: [['nuvem_presa', .5], ['raio_engarrafado', .12]] },
    draco_tempestade: { n: 'Draco da Tempestade',   hpM: 1.45,dmgM: 1.4, spd: 60, range: 50, r: 18, aggro: 180, cell: 112, img: 'mob_draco_tempestade',  loot: [['escama_azul', .5], ['coracao_trovao', .1]] },
    // bosses
    rei_vorath:       { n: 'Rei Vorath',            lv: 55, hpM: 10, dmgM: 1.7, spd: 44, range: 64, r: 30, aggro: 220, cell: 176, img: 'boss_rei_vorath', boss: 1, resp: 180, epic: ['coroa_vorath'], loot: [['coroa_partida', 1]] },
    tyrvax:           { n: 'Tyrvax, o Dragão da Tempestade', lv: 61, hpM: 13, dmgM: 1.8, spd: 56, range: 76, r: 36, aggro: 240, cell: 192, img: 'boss_tyrvax', boss: 1, resp: 240, epic: ['coracao_tempestade'], loot: [['escama_tyrvax', 1]] },
    // rares
    rainha_carnivora: { n: 'Rainha Carnívora',      hpM: 6,  dmgM: 1.6, spd: 22, range: 70, r: 28, aggro: 160, cell: 160, img: 'rare_rainha_carnivora',  rare: 1, epic: ['raro_rainha'],   loot: [['flor_rainha', 1]] },
    escaravelho_rei:  { n: 'Escaravelho-Rei',       hpM: 6,  dmgM: 1.6, spd: 48, range: 54, r: 26, aggro: 170, cell: 160, img: 'rare_escaravelho_rei',   rare: 1, epic: ['raro_escaravelho'], loot: [['chifre_dourado', 1]] },
    rei_pantera:      { n: 'Rei Pantera',           hpM: 5,  dmgM: 1.7, spd: 76, range: 50, r: 22, aggro: 190, cell: 160, img: 'rare_rei_pantera',       rare: 1, epic: ['raro_pantera'],  loot: [['pele_rei', 1]] },
    colosso_cristal:  { n: 'Colosso de Cristal',    hpM: 6.5,dmgM: 1.6, spd: 40, range: 60, r: 28, aggro: 170, cell: 160, img: 'rare_colosso_cristal',   rare: 1, epic: ['raro_colosso'],  loot: [['nucleo_prisma', 1]] },
    lorde_espectral:  { n: 'Lorde Espectral',       hpM: 5.5,dmgM: 1.8, spd: 54, range: 56, r: 24, aggro: 200, cell: 160, img: 'rare_lorde_espectral',   rare: 1, epic: ['raro_lorde'],    loot: [['corrente_lorde', 1]] },
    senhor_tempestade:{ n: 'Senhor da Tempestade',  hpM: 6,  dmgM: 1.8, spd: 50, range: 64, r: 28, aggro: 200, cell: 160, img: 'rare_senhor_tempestade', rare: 1, epic: ['raro_senhor'],   loot: [['olho_furacao', 1]] },
  });
  Object.assign(MOB_ELEM, { planta: 'veneno', serpente: 'veneno', caranguejo_coral: 'agua', espectro: 'agua', cogumelo: 'veneno', elemental_areia: 'fogo',
    elemental_vazio: 'raio', espectro_vazio: 'raio', elemental_cristal: 'agua', cogumelo_cristal: 'veneno', planta_outono: 'veneno', draco_osso: 'fogo',
    esqueleto_afogado: 'agua', espectro_afogado: 'agua', fragmento_abismo: 'raio', draco_abissal: 'fogo', tempestade: 'raio', draco_tempestade: 'raio',
    rainha_carnivora: 'veneno', colosso_cristal: 'agua', lorde_espectral: 'agua', senhor_tempestade: 'raio', tyrvax: 'raio', rei_pantera: 'veneno', escaravelho_rei: 'fogo' });

  // ---------------------------------------------------------------- loot (vendor items)
  [['pele_pantera', 'Pele de Pantera', 'pele', 150], ['seiva', 'Seiva Grudenta', 'lodo', 150], ['casca_coral', 'Casca Coralina', 'carapaca', 170], ['pele_serpente', 'Pele de Serpente', 'escama', 170],
   ['trapo', 'Trapo Encharcado', 'teia', 190], ['pele_sombria2', 'Pelagem Sombria', 'pele', 200], ['chapeu_cogumelo', 'Chapéu de Cogumelo', 'cogumelo', 220], ['elitro', 'Élitro Verde', 'carapaca', 230],
   ['caco_vidro', 'Caco de Vidro', 'cristal', 250], ['areia_viva', 'Punhado de Areia Viva', 'pedra', 260], ['po_vazio', 'Pó do Vazio', 'lodo', 290], ['trapo_roxo', 'Trapo Roxo', 'teia', 300],
   ['lasca_cristal', 'Lasca de Cristal', 'cristal', 330], ['po_brilhante', 'Pó Brilhante', 'erva', 340], ['folha_rubra', 'Folha Rubra Seca', 'erva', 370], ['elitro_ambar', 'Élitro de Âmbar', 'carapaca', 380],
   ['osso_velho', 'Osso Velho', 'presa', 400], ['osso_draco', 'Osso de Draco', 'presa', 430], ['osso_limo', 'Osso com Limo', 'presa', 450], ['trapo_verde', 'Mortalha Verde', 'teia', 460],
   ['nevoa_roxa', 'Névoa Roxa Engarrafada', 'pocao_mana1', 500], ['escama_abissal', 'Escama Abissal', 'escama', 520], ['nuvem_presa', 'Nuvem Presa', 'gelo', 560], ['escama_azul', 'Escama Azul', 'escama', 580]]
    .forEach(([id, n, ic, s]) => J(id, n, ic, s, 'p'));
  [['bigode_pantera', 'Bigode de Pantera', 'pena_esmeralda', 520], ['semente_rubra', 'Semente Rubra', 'orbe_rubi', 520], ['presa_veneno', 'Presa de Veneno', 'presa', 600],
   ['ectoplasma', 'Ectoplasma', 'lodo', 650], ['olho_sombra', 'Olho de Sombra', 'orbe_ametista', 680], ['esporo_dourado', 'Esporo Dourado', 'cogumelo', 760], ['chifre_escaravelho', 'Chifre de Escaravelho', 'presa', 780],
   ['lente_natural', 'Lente Natural', 'cristal', 860], ['vidro_fundido', 'Vidro Fundido', 'orbe_topazio', 880], ['estilhaco_vazio', 'Estilhaço do Vazio', 'runa_ametista', 980], ['eco_preso', 'Eco Preso', 'orbe_ametista', 1000],
   ['prisma', 'Prisma', 'cristal', 1100], ['esporo_cristal', 'Esporo de Cristal', 'cogumelo', 1120], ['seiva_ambar', 'Seiva de Âmbar', 'orbe_topazio', 1240], ['gota_ambar', 'Gota de Âmbar', 'orbe_topazio', 1260],
   ['espada_enferrujada', 'Espada Enferrujada', 'garra_topazio', 1340], ['escama_fossil', 'Escama Fóssil', 'escama', 1440], ['lagrima_fantasma', 'Lágrima Fantasma', 'cristal', 1520], ['runa_viva', 'Runa Viva', 'runa_ametista', 1680],
   ['olho_draco', 'Olho de Draco', 'orbe_rubi', 1760], ['raio_engarrafado', 'Raio Engarrafado', 'pocao_mana3', 1880]].forEach(([id, n, ic, s]) => J(id, n, ic, s, 'c'));
  [['perola_negra', 'Pérola Negra', 'orbe_ametista', 6000], ['anel_afogado', 'Anel de um Afogado', 'anel_esmeralda', 7000], ['coracao_trovao', 'Coração do Trovão', 'coracao', 9000],
   ['flor_rainha', 'Flor da Rainha Carnívora', 'orbe_rubi', 5000], ['chifre_dourado', 'Chifre Dourado', 'presa', 7000], ['pele_rei', 'Pele do Rei Pantera', 'pele', 8000], ['nucleo_prisma', 'Núcleo Prismático', 'orbe_safira', 9000],
   ['corrente_lorde', 'Corrente do Lorde', 'teia', 11000], ['olho_furacao', 'Olho do Furacão', 'orbe_safira', 12000]].forEach(([id, n, ic, s]) => J(id, n, ic, s, 'u', 'junk', 1));
  J('coroa_partida', 'Coroa Partida de Vorath', 'coroa_rubi', 15000, 'r', 'junk', 1); J('escama_tyrvax', 'Escama de Tyrvax', 'escama', 25000, 'r', 'junk', 1);
  // quest items
  [['petala', 'Pétala Venenosa', 'erva'], ['presa_pantera', 'Presa de Pantera', 'presa'], ['pinca_coral', 'Pinça de Coral', 'ferrao'], ['escama_serpente', 'Escama Brilhante', 'escama'],
   ['esporo', 'Esporo Raro', 'cogumelo'], ['nucleo_areia', 'Núcleo de Areia', 'pedra'], ['essencia_vazio', 'Essência do Vazio', 'orbe_ametista'], ['cristal_puro', 'Cristal Puro', 'cristal'], ['ambar', 'Âmbar Antigo', 'orbe_topazio']]
    .forEach(([id, n, ic]) => Q(id, n, ic));
  // consumables / food / bags
  Object.assign(ITEMS, {
    pocao4: { n: 'Poção de Cura Superior', ic: 'pocao_vida3', type: 'cons', heal: .85, stack: 20, sell: 200, q: 'c', req: 35, desc: 'Recupera 85% da vida na hora.' },
    pocao5: { n: 'Poção de Cura Suprema',  ic: 'pocao_vida3', type: 'cons', heal: 1,   stack: 20, sell: 400, q: 'u', req: 50, desc: 'Recupera toda a vida na hora.' },
    mana4:  { n: 'Poção de Mana Superior', ic: 'pocao_mana3', type: 'cons', mana: .85, stack: 20, sell: 200, q: 'c', req: 35, desc: 'Recupera 85% da mana na hora.' },
    mana5:  { n: 'Poção de Mana Suprema',  ic: 'pocao_mana3', type: 'cons', mana: 1,   stack: 20, sell: 400, q: 'u', req: 50, desc: 'Recupera toda a mana na hora.' },
    pao_elfico: { n: 'Pão Élfico',            ic: 'pao',   type: 'food',  hp: 1900, stack: 20, sell: 80,  q: 'c', req: 30 },
    fruta_estrela:{ n: 'Fruta-estrela',       ic: 'torta', type: 'food',  hp: 2700, stack: 20, sell: 120, q: 'c', req: 40 },
    banquete:   { n: 'Banquete de Sahrim',    ic: 'carne', type: 'food',  hp: 3800, stack: 20, sell: 180, q: 'c', req: 50 },
    nectar:     { n: 'Néctar de Lótus',       ic: 'suco',  type: 'drink', mp: 1500, stack: 20, sell: 80,  q: 'c', req: 30 },
    agua_lua:   { n: 'Água do Poço da Lua',   ic: 'agua',  type: 'drink', mp: 2100, stack: 20, sell: 120, q: 'c', req: 40 },
    elixir_lunar:{ n: 'Elixir Lunar',         ic: 'cha',   type: 'drink', mp: 2900, stack: 20, sell: 180, q: 'c', req: 50 },
    bolsa14: { n: 'Bolsa de Seda Élfica',     ic: 'bolsa', type: 'bag', slots: 14, sell: 1500, stack: 1, q: 'u' },
    bolsa16: { n: 'Bolsa do Mercador de Sahrim', ic: 'bolsa', type: 'bag', slots: 16, sell: 3500, stack: 1, q: 'r' },
    // epics: rares + bosses + final quests
    raro_rainha:     { n: 'Coração da Rainha Verde',  ic: 'idolo_esmeralda', type: 'art', ilvl: 42, req: 30, hp: 420, dmg: 28, mp: 160, sell: 5200, q: 'e' },
    raro_escaravelho:{ n: 'Carapaça do Rei Dourado',  ic: 'talisma_topazio', type: 'art', ilvl: 52, req: 39, hp: 620, dmg: 30, mp: 140, sell: 6800, q: 'e' },
    raro_pantera:    { n: 'Garra do Rei Pantera',     ic: 'garra_ametista',  type: 'art', ilvl: 56, req: 42, hp: 300, dmg: 52, mp: 120, sell: 7600, q: 'e' },
    raro_colosso:    { n: 'Núcleo do Colosso',        ic: 'orbe_safira',     type: 'art', ilvl: 60, req: 45, hp: 560, dmg: 34, mp: 420, sell: 8600, q: 'e' },
    raro_lorde:      { n: 'Grilhão do Lorde Espectral', ic: 'sinete_esmeralda', type: 'art', ilvl: 70, req: 54, hp: 700, dmg: 56, mp: 260, sell: 11000, q: 'e' },
    raro_senhor:     { n: 'Olho do Senhor da Tempestade', ic: 'orbe_ametista', type: 'art', ilvl: 76, req: 58, hp: 640, dmg: 64, mp: 480, sell: 13000, q: 'e' },
    coroa_vorath:    { n: 'Coroa de Vorath',          ic: 'coroa_rubi',      type: 'art', ilvl: 70, req: 51, hp: 900, dmg: 48, mp: 300, sell: 14000, q: 'e' },
    coracao_tempestade:{ n: 'Coração da Tempestade',  ic: 'orbe_topazio',    type: 'art', ilvl: 82, req: 58, hp: 1100, dmg: 72, mp: 600, sell: 20000, q: 'e' },
    selo_lunaria:    { n: 'Selo de Lunária',          ic: 'broche_ametista', type: 'art', ilvl: 58, req: 45, hp: 420, dmg: 30, mp: 320, sell: 6000, q: 'r' },
    insignia_selva:  { n: 'Insígnia do Desbravador',  ic: 'broche_esmeralda',type: 'art', ilvl: 40, req: 30, hp: 300, dmg: 20, mp: 100, sell: 3000, q: 'r' },
  });

  // ---------------------------------------------------------------- travel, NPCs, shops
  Object.assign(FLIGHTS, {
    amanhecer: { n: 'Porto do Amanhecer', region: 'amanhecer', npc: 'corvin' },
    sahrim:    { n: 'Oásis de Sahrim',    region: 'sahrim',    npc: 'nadira' },
    lunaria:   { n: 'Lunária',            region: 'lunaria',   npc: 'elandor' },
  });
  Object.assign(INNS, {
    amanhecer: { n: 'Taverna da Gaivota',  region: 'amanhecer', npc: 'maeva' },
    sahrim:    { n: 'Taverna da Palmeira', region: 'sahrim',    npc: 'jamal' },
    lunaria:   { n: 'Salão do Luar',       region: 'lunaria',   npc: 'lirien' },
  });
  NPCS.ivo.ship = 'ilha_perdida';   // continentes juntos (dez/2026): o Estrela-do-Mar vai para uma ilha perdida que ainda vai ser criada
  NPCS.ivo.hi = 'O Estrela-do-Mar vai procurar uma ilha que nenhum mapa mostra. Ainda estamos preparando o navio.';
  Object.assign(NPCS, {
    rosa:   { n: 'Capitã Rosa', t: 'Navio Estrela-do-Mar', row: 14, hi: 'Saudades do sul? Meu navio te leva a Brumamar pela costa sempre que quiser.', ship: 'porto' },
    kaya:   { n: 'Comandante Kaya', t: 'Guarda do Amanhecer', row: 0, hi: 'Mais um herói de Aldren! Ótimo. Esta terra come os despreparados.' },
    tavi:   { n: 'Tavi', t: 'Mercador do Porto', row: 5, hi: 'Tudo o que chega pelo mar passa por mim. E tudo o que sai também.', shop: 'tavi' },
    maeva:  { n: 'Maeva', t: 'Taverneira', row: 11, hi: 'Bem-vindo à Gaivota! Peixe fresco e cama seca — luxo por aqui.', inn: 'amanhecer', shop: 'inn3' },
    corvin: { n: 'Corvin', t: 'Mestre dos Grifos', row: 8, hi: 'Os grifos daqui são maiores. E mais mal-humorados.', flight: 'amanhecer' },
    iko:    { n: 'Iko', t: 'Desbravador da Selva', row: 4, hi: 'Pisa onde eu pisar. Aqui até as flores mordem.' },
    sahir:  { n: 'Sahir', t: 'Mercador do Oásis', row: 15, hi: 'Que os ventos te sejam leves, viajante. Água, seda, segredos — eu vendo de tudo.', shop: 'sahir' },
    ormund: { n: 'Sábio Ormund', t: 'Estudioso do Deserto', row: 6, hi: 'O deserto de vidro nasceu de um céu que caiu. Eu passei a vida tentando entender qual.' },
    jamal:  { n: 'Jamal', t: 'Taverneiro', row: 12, hi: 'Senta na sombra, amigo. A Palmeira tem a água mais gelada do deserto.', inn: 'sahrim', shop: 'inn4' },
    nadira: { n: 'Nadira', t: 'Mestra dos Grifos', row: 9, hi: 'Meus grifos voam acima das tempestades de areia.', flight: 'sahrim' },
    nyssa:  { n: 'Nyssa', t: 'Vigia das Fendas', row: 7, hi: 'Não olhe para baixo nas fendas. Às vezes alguma coisa olha de volta.' },
    aelyra: { n: 'Alta Sacerdotisa Aelyra', t: 'Guardiã de Lunária', row: 16, hi: 'A Lua te trouxe até nós, filho do sol. Lunária precisa de você.', shop: 'aelyra' },
    thalion:{ n: 'Thalion', t: 'Patrulheiro Élfico', row: 17, hi: 'Os humanos andam alto demais. Mas você... você luta bem.' },
    lirien: { n: 'Lirien', t: 'Anfitriã do Salão', row: 16, hi: 'O Salão do Luar acolhe todo viajante de coração limpo.', inn: 'lunaria', shop: 'inn5' },
    elandor:{ n: 'Elandor', t: 'Mestre dos Grifos', row: 17, hi: 'Nossos grifos têm penas prateadas. Voam como a luz da lua.', flight: 'lunaria' },
    selene: { n: 'Selene', t: 'Artesã Élfica', row: 16, hi: 'Cada artefato élfico leva um século para ficar pronto. Os meus, só dez anos.', shop: 'selene' },
    varek:  { n: 'Sentinela Varek', t: 'Último da Guarda dos Ossos', row: 0, hi: 'Eu vigio este vale há trinta anos. Os mortos nunca descansaram tão pouco.' },
  });
  Object.assign(SHOPS, {
    tavi:   [['pocao3', 400], ['pocao4', 900], ['mana3', 400], ['mana4', 900], ['art10c0', 0], ['art10c1', 0], ['art11c0', 0], ['bolsa12', 3000]],
    sahir:  [['pocao4', 900], ['mana4', 900], ['art12c0', 0], ['art13c0', 0], ['art13c1', 0], ['bolsa14', 6000], ['bolsa16', 14000]],
    aelyra: [['pocao4', 900], ['pocao5', 2000], ['mana4', 900], ['mana5', 2000], ['art15c0', 0], ['art16c0', 0]],
    selene: [['art15c1', 0], ['art15c2', 0], ['art16c1', 0], ['art17c0', 0], ['art18c0', 0], ['art19c0', 0], ['bolsa14', 6000]],
    inn3:   [['pao_elfico', 320], ['peixe', 70], ['nectar', 320], ['suco', 70]],
    inn4:   [['pao_elfico', 320], ['fruta_estrela', 480], ['banquete', 720], ['nectar', 320], ['agua_lua', 480], ['elixir_lunar', 720]],
    inn5:   [['fruta_estrela', 480], ['banquete', 720], ['agua_lua', 480], ['elixir_lunar', 720]],
  });

  // ---------------------------------------------------------------- quests 30–60
  QUESTS.push(
    { id: 'a1', giver: 'kaya', lv: 30, t: 'Terra Nova', txt: 'Bem-vindo às Terras de Além-Mar. As panteras da Selva Esmeralda, ao NORTE, atacam quem desce do navio. Mate 10.', obj: { type: 'kill', mob: 'pantera', n: 10 }, end: 'Você não veio a passeio. Ótimo.' },
    { id: 'a2', giver: 'tavi', lv: 30, t: 'Pétalas Venenosas', txt: 'As bocas-de-cipó da Selva (NORTE) têm pétalas que viram um veneno caríssimo. Traga 8.', obj: { type: 'loot', item: 'petala', mob: 'planta', chance: .5, n: 8 }, end: 'Cuidado pra não lamber os dedos.', give: [['pao_elfico', 5], ['nectar', 5]] },
    { id: 'a3', giver: 'kaya', req: 'a1', lv: 31, t: 'O Desbravador', txt: 'Iko, nosso desbravador, montou acampamento no meio da Selva Esmeralda. Ele precisa de ajuda.', obj: { type: 'talk', npc: 'iko' }, end: 'Ah, reforço! E de armadura. Vai suar.' },
    { id: 'a4', giver: 'iko', lv: 31, t: 'Bocas Famintas', txt: 'As bocas-de-cipó estão engolindo a trilha. Arranque 10 delas.', obj: { type: 'kill', mob: 'planta', n: 10 }, end: 'A trilha respira.' },
    { id: 'a5', giver: 'iko', lv: 32, t: 'Presas de Pantera', txt: 'Presa de pantera dá a melhor ponta de lança. Traga 8.', obj: { type: 'loot', item: 'presa_pantera', mob: 'pantera', chance: .5, n: 8 }, end: 'Agora sim, lanças de verdade.', art: 'insignia_selva' },
    { id: 'a6', giver: 'iko', req: 'a4', lv: 33, t: 'Caçada Noturna', txt: 'À noite as panteras caçam em bando. Mate 14 antes que cheguem ao porto.', obj: { type: 'kill', mob: 'pantera', n: 14 }, end: 'Hoje o porto dorme tranquilo.' },
    { id: 'a7', giver: 'tavi', lv: 33, t: 'Pinças de Coral', txt: 'No Recife de Coral, a LESTE do porto, os caranguejos têm pinças que viram joias. Traga 8.', obj: { type: 'loot', item: 'pinca_coral', mob: 'caranguejo_coral', chance: .5, n: 8 }, end: 'Lindas! Vão valer uma fortuna.' },
    { id: 'a8', giver: 'kaya', req: 'a3', lv: 34, t: 'Serpentes na Maré', txt: 'Serpentes do recife picaram três pescadores esta semana. Mate 12.', obj: { type: 'kill', mob: 'serpente', n: 12 }, end: 'Os pescadores te agradecem.' },
    { id: 'a9', giver: 'tavi', req: 'a7', lv: 35, t: 'Escamas Brilhantes', txt: 'As escamas das serpentes brilham no escuro. Os nobres de Sahrim pagam bem. Traga 8.', obj: { type: 'loot', item: 'escama_serpente', mob: 'serpente', chance: .5, n: 8 }, end: 'Brilham mesmo! Que beleza.' },
    { id: 'a10', giver: 'kaya', req: 'a8', lv: 35, t: 'Luzes no Mangue', txt: 'Luzes estranhas no Mangue Assombrado, a NORDESTE. Espectros. Acabe com 10.', obj: { type: 'kill', mob: 'espectro', n: 10 }, end: 'As luzes apagaram. Por enquanto.' },
    { id: 'a11', giver: 'rosa', lv: 36, t: 'Panteras das Sombras', txt: 'Panteras negras saem do mangue e atacam minha tripulação. Mate 12.', obj: { type: 'kill', mob: 'pantera_sombria', n: 12 }, end: 'Minha tripulação te paga uma rodada.' },
    { id: 'a12', giver: 'kaya', req: 'a10', lv: 37, t: 'Rumo a Sahrim', txt: 'O Oásis de Sahrim, no CENTRO das Terras, precisa de espadas. Procure Sahir, o mercador.', obj: { type: 'talk', npc: 'sahir' }, end: 'A Kaya te mandou? Então você vale o que come.' },
    { id: 'a13', giver: 'sahir', lv: 37, t: 'Esporos Raros', txt: 'Na Planície dos Fungos Gigantes (NORTE de Sahrim), os cogumelos andantes carregam esporos raros. Traga 8.', obj: { type: 'loot', item: 'esporo', mob: 'cogumelo', chance: .5, n: 8 }, end: 'Com isso eu faço o melhor tempero do deserto.' },
    { id: 'a14', giver: 'ormund', lv: 38, t: 'Cascos Verdes', txt: 'Escaravelhos verdes estão roendo os fungos que alimentam o oásis. Mate 12.', obj: { type: 'kill', mob: 'escaravelho', n: 12 }, end: 'O equilíbrio volta aos poucos.' },
    { id: 'a15', giver: 'sahir', req: 'a13', lv: 39, t: 'Gigantes de Chapéu', txt: 'Os cogumelos andantes estão marchando para o oásis. Derrube 14.', obj: { type: 'kill', mob: 'cogumelo', n: 14 }, end: 'Nunca pensei que diria isso, mas: obrigado por matar os cogumelos.', give: [['fruta_estrela', 5], ['agua_lua', 5]] },
    { id: 'a16', giver: 'ormund', lv: 40, t: 'O Deserto de Vidro', txt: 'No Deserto de Vidro, a SUDOESTE, escaravelhos de vidro guardam fragmentos do céu caído. Mate 12.', obj: { type: 'kill', mob: 'escaravelho_vidro', n: 12 }, end: 'Os fragmentos... cantam quando o vento passa.' },
    { id: 'a17', giver: 'sahir', lv: 41, t: 'Areia Viva', txt: 'Elementais de areia andam pelo Deserto de Vidro. Seus núcleos valem ouro. Traga 8.', obj: { type: 'loot', item: 'nucleo_areia', mob: 'elemental_areia', chance: .5, n: 8 }, end: 'Ainda quentes! Que maravilha.' },
    { id: 'a18', giver: 'ormund', req: 'a16', lv: 42, t: 'Terras Partidas', txt: 'A LESTE de Sahrim o chão se partiu em fendas sem fundo. Nyssa vigia o lugar. Vá até ela.', obj: { type: 'talk', npc: 'nyssa' }, end: 'Você veio pelo Ormund. Ele ainda acha que pode entender o vazio.' },
    { id: 'a19', giver: 'nyssa', lv: 42, t: 'Fendas do Vazio', txt: 'Elementais do vazio sobem pelas fendas. Mate 12.', obj: { type: 'kill', mob: 'elemental_vazio', n: 12 }, end: 'As fendas estão mais quietas.' },
    { id: 'a20', giver: 'nyssa', lv: 43, t: 'Sussurros', txt: 'Ouço sussurros à noite. São os sussurrantes do vazio. Mate 12.', obj: { type: 'kill', mob: 'espectro_vazio', n: 12 }, end: 'Silêncio. Finalmente.' },
    { id: 'a21', giver: 'nyssa', lv: 44, t: 'Essência do Vazio', txt: 'Preciso estudar a essência dos elementais do vazio. Traga 8.', obj: { type: 'loot', item: 'essencia_vazio', mob: 'elemental_vazio', chance: .5, n: 8 }, end: 'Fria como uma noite sem estrelas.' },
    { id: 'a22', giver: 'nyssa', req: 'a20', lv: 45, t: 'A Cidade dos Elfos', txt: 'No NORDESTE fica Lunária, a cidade dos elfos. A Alta Sacerdotisa Aelyra sabe mais sobre o vazio do que eu. Vá até ela.', obj: { type: 'talk', npc: 'aelyra' }, end: 'Um filho do sol em Lunária. A Lua avisou que você viria.' },
    { id: 'a23', giver: 'aelyra', lv: 45, t: 'Cristais Corrompidos', txt: 'Os elementais da Floresta de Cristal, a OESTE de Lunária, foram corrompidos. Liberte 12.', obj: { type: 'kill', mob: 'elemental_cristal', n: 12 }, end: 'Os cristais voltam a cantar.' },
    { id: 'a24', giver: 'thalion', lv: 46, t: 'Fungos de Cristal', txt: 'Cogumelos de cristal estão sufocando as árvores. Arranque 12.', obj: { type: 'kill', mob: 'cogumelo_cristal', n: 12 }, end: 'Nada mal, para um humano.' },
    { id: 'a25', giver: 'aelyra', lv: 47, t: 'Fragmentos Puros', txt: 'Preciso de cristais puros para o ritual da lua. Os elementais carregam alguns. Traga 8.', obj: { type: 'loot', item: 'cristal_puro', mob: 'elemental_cristal', chance: .5, n: 8 }, end: 'Puros como a primeira luz.', art: 'selo_lunaria' },
    { id: 'a26', giver: 'thalion', lv: 48, t: 'Espinhos de Outono', txt: 'O Bosque do Outono Eterno, ao SUL de Lunária, está tomado de espinheiros rubros. Corte 12.', obj: { type: 'kill', mob: 'planta_outono', n: 12 }, end: 'O bosque agradece. Eu também.' },
    { id: 'a27', giver: 'thalion', lv: 49, t: 'Âmbar Antigo', txt: 'Os escaravelhos de âmbar guardam âmbar com seiva de mil anos. Traga 8.', obj: { type: 'loot', item: 'ambar', mob: 'escaravelho_ambar', chance: .5, n: 8 }, end: 'Dá pra ver o passado dentro deles.', give: [['banquete', 5], ['elixir_lunar', 5]] },
    { id: 'a28', giver: 'aelyra', req: 'a26', lv: 50, t: 'O Vale dos Ossos', txt: 'No SUL das Terras fica o Vale dos Ossos. A Sentinela Varek luta sozinho contra os mortos. Ajude-o.', obj: { type: 'talk', npc: 'varek' }, end: 'Aelyra ainda lembra de mim? Bom. Pegue uma espada... ou um martelo.' },
    { id: 'a29', giver: 'varek', lv: 51, t: 'Os Mortos Andam', txt: 'Guerreiros esqueléticos marcham pelo vale. Mate 14.', obj: { type: 'kill', mob: 'esqueleto', n: 14 }, end: 'Eles vão voltar. Mas mais devagar.' },
    { id: 'a30', giver: 'varek', lv: 52, t: 'Ossos de Dragão', txt: 'Dracos de ossos voam sobre as costelas gigantes. Derrube 10.', obj: { type: 'kill', mob: 'draco_osso', n: 10 }, end: 'Nem a morte para esses dracos. Mas você parou.' },
    { id: 'a31', giver: 'varek', req: 'a29', lv: 54, t: 'O Rei Vorath', txt: 'Rei Vorath, o rei sem carne, comanda os mortos do SUDESTE do vale. É um chefe poderoso. Acabe com ele.', obj: { type: 'kill', mob: 'rei_vorath', n: 1 }, art: 'coroa_vorath', end: 'Trinta anos... e você fez em um dia. Leve a coroa dele.' },
    { id: 'a32', giver: 'aelyra', req: 'a28', lv: 54, t: 'Afogados', txt: 'No Cemitério Afogado, no SUDESTE das Terras, os mortos saem da água. Mate 14 Afogados.', obj: { type: 'kill', mob: 'esqueleto_afogado', n: 14 }, end: 'A água vai ficar parada por um tempo.' },
    { id: 'a33', giver: 'aelyra', lv: 55, t: 'Lamentos', txt: 'Os lamentos afogados choram a noite inteira. Dê descanso a 12.', obj: { type: 'kill', mob: 'espectro_afogado', n: 12 }, end: 'Que a Lua os receba.' },
    { id: 'a34', giver: 'thalion', req: 'a27', lv: 56, t: 'O Abismo Arcano', txt: 'O Abismo Arcano, ao SUL de Sahrim, cospe fragmentos de magia pura. Destrua 12.', obj: { type: 'kill', mob: 'fragmento_abismo', n: 12 }, end: 'A magia do abismo enfraquece.' },
    { id: 'a35', giver: 'thalion', lv: 57, t: 'Dracos do Vazio', txt: 'Dracos abissais caçam sobre as fendas. Derrube 10.', obj: { type: 'kill', mob: 'draco_abissal', n: 10 }, end: 'Os céus estão mais limpos.' },
    { id: 'a36', giver: 'aelyra', req: 'a34', lv: 58, t: 'O Trono da Tempestade', txt: 'A tempestade que nunca acaba vem do Trono, ao SUL de Terras Partidas. Elementais da tempestade guardam o caminho. Mate 14.', obj: { type: 'kill', mob: 'tempestade', n: 14 }, end: 'O vento diminuiu. Ele sabe que você está chegando.' },
    { id: 'a37', giver: 'aelyra', lv: 59, t: 'Asas da Tempestade', txt: 'Os dracos da tempestade são os filhos de Tyrvax. Derrube 10.', obj: { type: 'kill', mob: 'draco_tempestade', n: 10 }, end: 'Agora só resta o pai.' },
    { id: 'a38', giver: 'aelyra', req: 'a37', lv: 60, t: 'Tyrvax', txt: 'Tyrvax, o Dragão da Tempestade, dorme no círculo de pilares no NORDESTE do Trono. Ele é a origem de tudo. Leve aliados, poções e coragem.', obj: { type: 'kill', mob: 'tyrvax', n: 1 }, art: 'coracao_tempestade', end: 'O céu se abriu. Pela primeira vez em mil anos, Lunária vê o sol. Você é a lenda das duas terras, paladino.' },
  );
})();
