// =====================================================================  DALLARIAN — as 11 dungeons restantes (11/12)
// Cada dungeon: 4 monstros próprios + chefe exclusivo (não existe no mundo), Normal e Difícil, 5 artefatos épicos (Normal)
// e 5 lendários (Difícil, mais fortes), cada conjunto com bônus. Arte provisória: sprites recoloridos (gpt/dg_provisorio.py)
// até chegar a arte do dono. Habilidades dos chefes em BOSS_SK_EXTRA (game.js junta com BOSS_SK).
{
  const B = (base, o) => Object.assign({}, MOBS[base], { boss: 0, rare: 0, world: 0, lv: undefined, epic: [], loot: [] }, o);
  const DGM = {   // id da dungeon: [monstros [chave, base, nome, extras], chefe [base, nome, extras], elemento, item de saque]
    tecela:    { el: 'veneno', junk: ['seda_tecela', 'Seda de Tecelã', 'teia'],
      mobs: [['dg_aranha_tecela', 'aranha_sombria', 'Aranha Tecelã', {}], ['dg_aranha_cuspidora', 'aranha', 'Aranha Cuspidora', { range: 190, aggro: 220, shoot: 'orbe', cor: '#8ee04a' }],
             ['dg_aranha_filhote', 'aranha', 'Filhote de Aracna', { hpM: .6, spd: 70, r: 10 }], ['dg_escorpiao_caverna', 'escorpiao', 'Escorpião da Caverna', {}]],
      boss: ['aranha_sombria', 'Rainha Aracna', { hpM: 15, dmgM: 1.75 }] },
    templo:    { el: 'agua', junk: ['escama_templo', 'Escama do Templo', 'escama'],
      mobs: [['dg_lodo_templo', 'lodoso', 'Homem-Lodo do Templo', {}], ['dg_serpente_templo', 'serpente', 'Serpente Afogada', {}],
             ['dg_sacerdote_lodo', 'lodoso_mar', 'Sacerdote do Lodo', { range: 190, aggro: 220, shoot: 'orbe', cor: '#6cc6ff' }], ['dg_enguia_templo', 'enguia', 'Enguia do Templo', {}]],
      boss: ['serpente', "Naj'tess, a Afogada", { hpM: 15, dmgM: 1.8 }] },
    abadia:    { el: null, junk: ['rosario_partido', 'Rosário Partido', 'amuleto_old'],
      mobs: [['dg_cultista', 'salteador', 'Cultista da Abadia', {}], ['dg_conjurador', 'salteadora', 'Conjuradora Profana', { range: 190, aggro: 220, shoot: 'orbe', cor: '#c070ff' }],
             ['dg_monge_esqueleto', 'esqueleto', 'Monge Esqueleto', {}], ['dg_espectro_abadia', 'espectro', 'Espectro do Claustro', {}]],
      boss: ['bd_veterano', 'Abade Morvane', { hpM: 15, dmgM: 1.8 }] },
    inverno:   { el: 'agua', junk: ['gelo_eterno', 'Gelo Eterno', 'gelo'],
      mobs: [['dg_elemental_gelo', 'elemental', 'Elemental de Gelo', {}], ['dg_golem_inverno', 'golem_gelo', 'Golem do Inverno', {}],
             ['dg_lobo_inverno', 'lobo_gelo', 'Lobo do Rei', {}], ['dg_espirito_gelo', 'espectro', 'Espírito da Nevasca', { range: 190, aggro: 220, shoot: 'orbe', cor: '#bfe8ff' }]],
      boss: ['golem_gelo', 'Rei do Inverno', { hpM: 16, dmgM: 1.8 }] },
    forja:     { el: 'fogo', junk: ['escoria', 'Escória da Forja', 'pedra'],
      mobs: [['dg_ferreiro', 'brutamontes', 'Ferreiro de Brasa', {}], ['dg_golem_brasa', 'golem_magma', 'Golem de Brasa', {}],
             ['dg_salamandra_forja', 'salamandra', 'Salamandra da Fornalha', {}], ['dg_atirador_brasa', 'bd_besteiro', 'Besteiro da Forja', { shoot: 'orbe', cor: '#ff8a3a' }]],
      boss: ['golem_magma', 'Senhor da Forja Ignaroth', { hpM: 16, dmgM: 1.85 }] },
    coral:     { el: 'agua', junk: ['perola_negra', 'Pérola Negra', 'cristal'],
      mobs: [['dg_naga', 'serpente', 'Naga Guerreira', {}], ['dg_naga_feiticeira', 'serpente', 'Naga Feiticeira', { range: 190, aggro: 220, shoot: 'orbe', cor: '#6cc6ff' }],
             ['dg_caranguejo_abissal', 'caranguejo_coral', 'Caranguejo Abissal', {}], ['dg_enguia_coral', 'enguia', 'Enguia de Coral', {}]],
      boss: ['serpente', 'Maré Negra', { hpM: 16, dmgM: 1.85 }] },
    colmeia:   { el: 'veneno', junk: ['esporo_vivo', 'Esporo Vivo', 'cogumelo'],
      mobs: [['dg_fungoide', 'cogumelo', 'Fungoide', {}], ['dg_fungoide_cristal', 'cogumelo_cristal', 'Fungoide Cristalino', {}],
             ['dg_planta_esporo', 'planta', 'Flor de Esporos', { range: 190, aggro: 220, shoot: 'orbe', cor: '#8ee04a' }], ['dg_lodo_esporo', 'lodoso', 'Lodo de Esporos', {}]],
      boss: ['cogumelo', 'Mãe-Esporo', { hpM: 17, dmgM: 1.85 }] },
    tumba:     { el: null, junk: ['bandagem_antiga', 'Bandagem Antiga', 'pele'],
      mobs: [['dg_mumia', 'esqueleto', 'Múmia', {}], ['dg_escaravelho_tumba', 'escaravelho_vidro', 'Escaravelho da Tumba', {}],
             ['dg_guardiao_areia', 'elemental_areia', 'Guardião de Areia', {}], ['dg_sacerdote_tumba', 'espectro', 'Sacerdote Mumificado', { range: 190, aggro: 220, shoot: 'orbe', cor: '#ffd84a' }]],
      boss: ['esqueleto', 'Faraó Sahrek', { hpM: 17, dmgM: 1.9 }] },
    santuario: { el: null, junk: ['prisma_partido', 'Prisma Partido', 'cristal'],
      mobs: [['dg_golem_cristal', 'golem', 'Golem de Cristal', {}], ['dg_elemental_prisma', 'elemental_cristal', 'Elemental Prismático', { range: 190, aggro: 220, shoot: 'orbe', cor: '#d8a8ff' }],
             ['dg_cogumelo_prisma', 'cogumelo_cristal', 'Broto Prismático', {}], ['dg_escaravelho_prisma', 'escaravelho_ambar', 'Escaravelho Prismático', {}]],
      boss: ['elemental_cristal', 'Guardiã Prismática', { hpM: 17, dmgM: 1.9 }] },
    necropole: { el: null, junk: ['osso_antigo', 'Osso Antigo', 'presa'],
      mobs: [['dg_esqueleto_guerreiro', 'esqueleto', 'Esqueleto Guerreiro', {}], ['dg_esqueleto_arqueiro', 'esqueleto_afogado', 'Esqueleto Arqueiro', { range: 210, aggro: 230, shoot: 'flecha' }],
             ['dg_draco_ossos', 'draco_osso', 'Draco de Ossos', {}], ['dg_espectro_osso', 'espectro_vazio', 'Alma Penada', {}]],
      boss: ['espectro_vazio', 'Lich Vorgath', { hpM: 18, dmgM: 1.95 }] },
    cidadela:  { el: 'raio', junk: ['nucleo_raio', 'Núcleo de Raio', 'cristal'],
      mobs: [['dg_elemental_raio', 'tempestade', 'Elemental de Raio', {}], ['dg_draco_raio', 'draco_tempestade', 'Draco do Trovão', {}],
             ['dg_fragmento_raio', 'fragmento_abismo', 'Fragmento da Tempestade', {}], ['dg_espectro_raio', 'elemental', 'Arauto Celeste', { range: 190, aggro: 220, shoot: 'orbe', cor: '#f4f080' }]],
      boss: ['tempestade', 'Tirano Celeste', { hpM: 19, dmgM: 2 }] },
  };
  // nomes dos artefatos: [Normal (épicos)], [Difícil (lendários)] — ordem: elmo, arma, amuleto, manoplas, anel
  const ART = {
    minas:     [null, ['Coroa do Capataz Eterno', 'Picareta do Veio Rubro', 'Coração da Montanha', 'Punhos de Ferro-Fundo', 'Selo do Primeiro Mineiro']],
    tecela:    [['Diadema de Quitina', 'Presa da Rainha', 'Amuleto do Casulo', 'Luvas de Seda', 'Anel da Teia'], ['Coroa de Aracna', 'Ferrão da Tecelã Eterna', 'Olho da Rainha-Mãe', 'Garras de Seda Negra', 'Anel dos Mil Fios']],
    templo:    [['Elmo da Maré', 'Lança do Templo', 'Amuleto das Escamas', 'Braceletes Afogados', 'Anel de Coral Morto'], ["Coroa de Naj'tess", 'Tridente das Profundezas', 'Lágrima do Abismo', 'Manoplas da Serpente-Mãe', 'Anel da Água Negra']],
    abadia:    [['Capuz do Penitente', 'Cetro Profano', 'Rosário Sombrio', 'Luvas do Coveiro', 'Anel do Claustro'], ['Mitra de Morvane', 'Báculo da Heresia', 'Relicário Maldito', 'Manoplas do Inquisidor', 'Sinete do Abade']],
    inverno:   [['Elmo de Gelo', 'Lâmina da Nevasca', 'Amuleto do Inverno', 'Manoplas Congeladas', 'Anel da Geada'], ['Coroa do Rei do Inverno', 'Espada do Inverno Eterno', 'Coração Congelado', 'Punhos da Avalanche', 'Anel do Zero Absoluto']],
    forja:     [['Elmo de Brasa', 'Martelo da Fornalha', 'Amuleto de Escória', 'Luvas do Ferreiro', 'Anel de Ferro Quente'], ['Elmo de Ignaroth', 'Martelo do Senhor da Forja', 'Núcleo da Fornalha', 'Manoplas de Magma', 'Anel da Primeira Chama']],
    coral:     [['Elmo de Concha', 'Tridente de Coral', 'Amuleto da Pérola', 'Luvas da Correnteza', 'Anel do Recife'], ['Coroa da Maré Negra', 'Tridente Abissal', 'Pérola do Abismo', 'Manoplas da Ressaca', 'Anel do Leviatã']],
    colmeia:   [['Capuz de Micélio', 'Cajado Esporífero', 'Amuleto do Fungo', 'Luvas de Musgo', 'Anel de Esporos'], ['Coroa da Mãe-Esporo', 'Cajado da Colmeia Viva', 'Coração de Micélio', 'Garras Fúngicas', 'Anel da Praga Verde']],
    tumba:     [['Máscara Funerária', 'Khopesh da Tumba', 'Escaravelho de Ouro', 'Bandagens Rituais', 'Anel do Embalsamador'], ['Máscara de Sahrek', 'Cetro do Faraó', 'Olho do Sol Eterno', 'Braceletes Dinásticos', 'Selo Real de Vidro']],
    santuario: [['Tiara Prismática', 'Lâmina de Cristal', 'Amuleto do Prisma', 'Manoplas Facetadas', 'Anel Refratário'], ['Coroa da Guardiã', 'Lâmina da Luz Partida', 'Coração Prismático', 'Manoplas do Arco-Íris', 'Anel do Espectro Puro']],
    necropole: [['Elmo de Ossos', 'Foice Sepulcral', 'Amuleto da Cripta', 'Luvas Descarnadas', 'Anel do Ossuário'], ['Coroa de Vorgath', 'Foice do Lich', 'Filactério Partido', 'Manoplas da Não-Vida', 'Anel da Morte Eterna']],
    cidadela:  [['Elmo do Trovão', 'Lança do Relâmpago', 'Amuleto da Tempestade', 'Manoplas Elétricas', 'Anel do Céu'], ['Coroa do Tirano Celeste', 'Lança dos Mil Raios', 'Coração da Tempestade', 'Manoplas do Trovão Vivo', 'Anel do Olho do Furacão']],
  };
  const SLOTS = [['coroa', 1, .2, 0], ['garra', 0, .55, 0], ['amuleto', .55, 0, .7], ['totem', .65, .3, 0], ['anel', 0, .25, .6]];   // ícone, vida, dano, mana (fator)
  window.DG_SETS = window.DG_SETS || {};
  for (const id in ART) {
    const D = DUNGEONS[id]; if (!D) continue; const L = D.lv[1], lista = { n: [], h: [] };
    for (const [modo, i] of [['n', 0], ['h', 1]]) { const nomes = ART[id][i]; if (!nomes) continue;
      const f = L / 9 * (modo === 'h' ? 1.5 : 1), q = modo === 'h' ? 'l' : 'e', ilvl = L + (modo === 'h' ? 10 : 3), set = id + (modo === 'h' ? '_h' : '');
      nomes.forEach((nm, k) => { const [ic, hp, dmg, mp] = SLOTS[k], key = 'dga_' + set + '_' + k;
        ITEMS[key] = { n: nm, ic: ic + (modo === 'h' ? '_topazio' : '_ametista'), type: 'art', ilvl, req: D.lv[0], q, set, sell: Math.round(40 * L * (modo === 'h' ? 2 : 1)),
          hp: Math.round(40 * hp * f) || undefined, dmg: Math.round(9 * dmg * f) || undefined, mp: Math.round(40 * mp * f) || undefined };
        lista[modo].push(key); });
      DG_SETS[set] = { n: (modo === 'h' ? 'Conjunto Lendário: ' : 'Conjunto: ') + D.n, b: { 2: { hp: Math.round(6 * L * (modo === 'h' ? 1.5 : 1)) }, 3: { dmg: Math.round(.7 * L * (modo === 'h' ? 1.5 : 1)) },
        5: { hp: Math.round(15 * L * (modo === 'h' ? 1.6 : 1)), dmg: Math.round(1.5 * L * (modo === 'h' ? 1.6 : 1)), mp: Math.round(4 * L * (modo === 'h' ? 1.6 : 1)) } } };
    }
    if (lista.n.length) D.artefatos = lista.n;
    if (lista.h.length) D.artefatosH = lista.h;
  }
  for (const id in DGM) {
    const G = DGM[id], D = DUNGEONS[id]; if (!D) continue; const [jk, jn, jic] = G.junk;
    ITEMS[jk] = { n: jn, ic: jic, type: 'junk', stack: 20, sell: Math.round(D.lv[1] * 2.5), q: 'p' };
    for (const [k, base, n, o] of G.mobs) { MOBS[k] = B(base, Object.assign({ n, img: 'mob_' + k, dg: id, loot: [[jk, .4]] }, o)); if (G.el) MOB_ELEM[k] = G.el; }
    const [bb, bn, bo] = G.boss, bk = 'dgb_' + id;
    MOBS[bk] = B(bb, Object.assign({ n: bn, lv: D.lv[1] + 1, img: 'mob_' + bk, cell: 168, r: Math.round((MOBS[bb].r || 14) * 1.6), range: Math.max(56, (MOBS[bb].range || 40) + 16), aggro: 260, spd: 44,
      boss: 1, dgBoss: id, resp: 1e9, shoot: undefined, loot: [[jk, 1]] }, bo));
    if (G.el) MOB_ELEM[bk] = G.el;
    D.boss = bk; D.chefe = bn; D.pronta = true;
  }
  window.BOSS_SK_EXTRA = {
    dgb_tecela: [['leque', 'Cuspe de Teia'], ['chuva', 'Chuva de Ovos'], ['investida', 'Bote da Rainha']],
    dgb_templo: [['chuva', 'Maré Venenosa'], ['leque', "Lâminas d'Água"], ['cone', 'Onda Afogadora']],
    dgb_abadia: [['chuva', 'Fogo Profano'], ['cone', 'Sermão Sombrio'], ['leque', 'Velas Amaldiçoadas']],
    dgb_inverno: [['pulo', 'Queda de Gelo'], ['leque', 'Estilhaços de Gelo'], ['chuva', 'Nevasca']],
    dgb_forja: [['pulo', 'Martelo da Forja'], ['cone', 'Sopro da Fornalha'], ['chuva', 'Chuva de Brasas']],
    dgb_coral: [['investida', 'Corrente Abissal'], ['leque', 'Tridente'], ['chuva', 'Redemoinhos']],
    dgb_colmeia: [['chuva', 'Nuvem de Esporos'], ['leque', 'Sementes Ácidas'], ['pulo', 'Raiz Esmagadora']],
    dgb_tumba: [['chuva', 'Pragas do Deserto'], ['cone', 'Maldição do Faraó'], ['investida', 'Tempestade de Areia']],
    dgb_santuario: [['leque', 'Raios Prismáticos'], ['pulo', 'Fragmentar'], ['chuva', 'Chuva de Cristais']],
    dgb_necropole: [['chuva', 'Sepulturas Abertas'], ['leque', 'Rajada de Ossos'], ['cone', 'Toque da Morte']],
    dgb_cidadela: [['chuva', 'Fúria dos Raios'], ['investida', 'Relâmpago Vivo'], ['leque', 'Cadeia de Raios'], ['pulo', 'Trovão']],
  };
}
// Dungeon sem interior (pronta=false) não aparece no jogo
for (const id of Object.keys(DUNGEONS)) { const D = DUNGEONS[id]; if (D.pronta) continue;
  window.ESCONDIDOS = window.ESCONDIDOS.filter(e => e.id !== D.npc);
  for (let i = QUESTS.length - 1; i >= 0; i--) if (QUESTS[i].id === D.quest) QUESTS.splice(i, 1);
  delete DUNGEONS[id]; }
// ícones novos de comida/bebida/itens gerais (tira hab4): os que tinham ícone repetido ganham o próprio
for (const [n, ic] of [['Pão Élfico', 'pao_elfico'], ['Vinho de Sol', 'vinho'], ['Banquete de Sahrim', 'banquete'], ['Tábua de Runas Gor', 'tabua_runas']])
  for (const k in ITEMS) if (ITEMS[k].n === n) ITEMS[k].ic = ic;
// ícones próprios dos 20 artefatos exclusivos de chefes e raros do mundo (tira hab5, nome ex_<item>)
for (const k of ['presa_rei', 'coracao_velmor', 'raro_chifre', 'raro_musgo', 'raro_areia', 'raro_hidra', 'raro_olho', 'raro_yeti', 'coroa_vorath', 'coracao_tempestade',
  'raro_rainha', 'raro_escaravelho', 'raro_pantera', 'raro_colosso', 'raro_lorde', 'raro_senhor', 'punho_kragmor', 'glandula_sahrun', 'olho_nyxalra', 'coroa_serpe']) if (ITEMS[k]) ITEMS[k].ic = 'ex_' + k;
// ícones próprios dos 119 itens de monstro e dos primeiros itens de missão (tiras hab6/hab7, nome dr_<item>)
for (const k of ["bilhete", "pele_lobo", "presa_lobo", "escama_rach", "espinho_vela", "teia_seca", "olho_aranha", "couro_javali", "banha", "carapaca", "pinca", "pele_hiena", "dente_hiena", "lodo", "nadadeira", "casca_carang", "perola", "alga", "coral", "teia_negra", "olho_roxo", "pele_sombria", "garra_sombria", "pedra_runa", "gema_bruta", "carapaca_rub", "ferrao_rubro", "pele_gelo", "presa_gelo", "gelo_eterno", "nucleo_gelo", "obsidiana", "nucleo_fogo", "escama_fogo", "glandula_fogo", "juba_rei", "nucleo_antigo", "chifre_raio", "casco_florido", "dente_verme", "escama_hidra", "lagrima_vazio", "pelo_yeti", "pele_pantera", "seiva", "casca_coral", "pele_serpente", "trapo", "pele_sombria2", "chapeu_cogumelo", "elitro", "caco_vidro", "areia_viva", "po_vazio", "trapo_roxo", "lasca_cristal", "po_brilhante", "folha_rubra", "elitro_ambar", "osso_velho", "osso_draco", "osso_limo", "trapo_verde", "nevoa_roxa", "escama_abissal", "nuvem_presa", "escama_azul", "bigode_pantera", "semente_rubra", "presa_veneno", "ectoplasma", "olho_sombra", "esporo_dourado", "chifre_escaravelho", "lente_natural", "vidro_fundido", "estilhaco_vazio", "eco_preso", "prisma", "esporo_cristal", "seiva_ambar", "gota_ambar", "espada_enferrujada", "escama_fossil", "lagrima_fantasma", "runa_viva", "olho_draco", "raio_engarrafado", "perola_negra", "anel_afogado", "coracao_trovao", "flor_rainha", "chifre_dourado", "pele_rei", "nucleo_prisma", "corrente_lorde", "olho_furacao", "coroa_partida", "escama_tyrvax", "brasa_eterna", "presa_sahrun", "tinta_vazio", "escama_arcana", "po_mana", "nucleo_mana", "chifre_serpe", "bolsa_roubada", "lenco_salteador", "minerio_bruto", "vela_kobold", "seda_tecela", "escama_templo", "rosario_partido", "escoria", "esporo_vivo", "bandagem_antiga", "prisma_partido", "osso_antigo", "nucleo_raio", "erva", "cogumelo", "cristal", "rede", "presa_javali", "ferrao", "escama", "fragmento", "bolsa_veneno"]) if (ITEMS[k]) ITEMS[k].ic = 'dr_' + k;
// Sequências de missões: as missões comuns do mesmo NPC viram uma corrente (a próxima só aparece depois de entregar a anterior)
// quando os níveis são próximos (até 8). Título ganha "(parte/total)". Fora: chefes (esp), dungeons, facções (f_*), repetíveis e quem já tem requisito de outro NPC.
{
  const por = {};
  QUESTS.forEach((q, i) => { if (q.esp || q.rpt || /^f_/.test(q.id) || /^dg_/.test(q.id)) return; (por[q.giver] = por[q.giver] || []).push([q, i]); });
  for (const g in por) {
    const L = por[g].sort((a, b) => a[0].lv - b[0].lv || a[1] - b[1]).map(x => x[0]); let cad = [L[0]];
    const fecha = () => { if (cad.length > 1) cad.forEach((q, k) => { q.seq = [k + 1, cad.length]; q.t += ` (${k + 1}/${cad.length})`; }); };
    for (let i = 1; i < L.length; i++) { const q = L[i], p = cad[cad.length - 1];
      const ok = q.lv - p.lv <= 8 && (!q.req || q.req === p.id || (QUESTS.find(x => x.id === q.req) || {}).giver === g);
      if (ok) { q.req = p.id; cad.push(q); } else { fecha(); cad = [q]; } }
    fecha();
  }
}
// Postos de grifo nos mapas selvagens (perto das dungeons e no meio dos caminhos longos): mestre + grifo, posição livre calculada pela máscara do mapa
window.NPC_IDS_EXTRA = window.NPC_IDS_EXTRA || {};
NPCS.rolf = { n: "Rolf", t: 'Mestre dos Grifos', hi: "Meu grifo conhece cada clareira daqui. Pra onde vamos?", flight: 'p_trigais' }; NPC_IDS_EXTRA.rolf = 5;
FLIGHTS.p_trigais = { n: 'Posto de ' + ({ trigais: 'Trigais', desfiladeiro: 'Desfiladeiro', pantano: 'Pântano', bosque: 'Bosque Sombrio', caldeira: 'Caldeira', savana: 'Savana', recife: 'Recife', fungos: 'Fungos Gigantes', vidro: 'Deserto de Vidro', cristal: 'Floresta de Cristal', ossos: 'Vale dos Ossos', trono: 'Trono da Tempestade' })['trigais'], region: 'trigais', npc: 'rolf' };
window.ESCONDIDOS.push({ id: 'rolf', region: 'trigais', x: 1964, y: 1638, gryph: [2024, 1624] });
NPCS.dara = { n: "Dara", t: 'Mestre dos Grifos', hi: "Posto de voo no meio do mato, mas o grifo é dos bons!", flight: 'p_desfiladeiro' }; NPC_IDS_EXTRA.dara = 5;
FLIGHTS.p_desfiladeiro = { n: 'Posto de ' + ({ trigais: 'Trigais', desfiladeiro: 'Desfiladeiro', pantano: 'Pântano', bosque: 'Bosque Sombrio', caldeira: 'Caldeira', savana: 'Savana', recife: 'Recife', fungos: 'Fungos Gigantes', vidro: 'Deserto de Vidro', cristal: 'Floresta de Cristal', ossos: 'Vale dos Ossos', trono: 'Trono da Tempestade' })['desfiladeiro'], region: 'desfiladeiro', npc: 'dara' };
window.ESCONDIDOS.push({ id: 'dara', region: 'desfiladeiro', x: 2028, y: 1574, gryph: [2088, 1560] });
NPCS.hugo_grifo = { n: "Hugo", t: 'Mestre dos Grifos', hi: "Daqui o grifo leva você longe. É só pagar a ração dele.", flight: 'p_pantano' }; NPC_IDS_EXTRA.hugo_grifo = 5;
FLIGHTS.p_pantano = { n: 'Posto de ' + ({ trigais: 'Trigais', desfiladeiro: 'Desfiladeiro', pantano: 'Pântano', bosque: 'Bosque Sombrio', caldeira: 'Caldeira', savana: 'Savana', recife: 'Recife', fungos: 'Fungos Gigantes', vidro: 'Deserto de Vidro', cristal: 'Floresta de Cristal', ossos: 'Vale dos Ossos', trono: 'Trono da Tempestade' })['pantano'], region: 'pantano', npc: 'hugo_grifo' };
window.ESCONDIDOS.push({ id: 'hugo_grifo', region: 'pantano', x: 2012, y: 1510, gryph: [2072, 1496] });
NPCS.sorrel = { n: "Sorrel", t: 'Mestre dos Grifos', hi: "Meu grifo conhece cada clareira daqui. Pra onde vamos?", flight: 'p_bosque' }; NPC_IDS_EXTRA.sorrel = 5;
FLIGHTS.p_bosque = { n: 'Posto de ' + ({ trigais: 'Trigais', desfiladeiro: 'Desfiladeiro', pantano: 'Pântano', bosque: 'Bosque Sombrio', caldeira: 'Caldeira', savana: 'Savana', recife: 'Recife', fungos: 'Fungos Gigantes', vidro: 'Deserto de Vidro', cristal: 'Floresta de Cristal', ossos: 'Vale dos Ossos', trono: 'Trono da Tempestade' })['bosque'], region: 'bosque', npc: 'sorrel' };
window.ESCONDIDOS.push({ id: 'sorrel', region: 'bosque', x: 2252, y: 1638, gryph: [2312, 1624] });
NPCS.brasil = { n: "Bruno, o Chamuscado", t: 'Mestre dos Grifos', hi: "Posto de voo no meio do mato, mas o grifo é dos bons!", flight: 'p_caldeira' }; NPC_IDS_EXTRA.brasil = 5;
FLIGHTS.p_caldeira = { n: 'Posto de ' + ({ trigais: 'Trigais', desfiladeiro: 'Desfiladeiro', pantano: 'Pântano', bosque: 'Bosque Sombrio', caldeira: 'Caldeira', savana: 'Savana', recife: 'Recife', fungos: 'Fungos Gigantes', vidro: 'Deserto de Vidro', cristal: 'Floresta de Cristal', ossos: 'Vale dos Ossos', trono: 'Trono da Tempestade' })['caldeira'], region: 'caldeira', npc: 'brasil' };
window.ESCONDIDOS.push({ id: 'brasil', region: 'caldeira', x: 1964, y: 1638, gryph: [2024, 1624] });
NPCS.ama = { n: "Ama", t: 'Mestre dos Grifos', hi: "Daqui o grifo leva você longe. É só pagar a ração dele.", flight: 'p_savana' }; NPC_IDS_EXTRA.ama = 5;
FLIGHTS.p_savana = { n: 'Posto de ' + ({ trigais: 'Trigais', desfiladeiro: 'Desfiladeiro', pantano: 'Pântano', bosque: 'Bosque Sombrio', caldeira: 'Caldeira', savana: 'Savana', recife: 'Recife', fungos: 'Fungos Gigantes', vidro: 'Deserto de Vidro', cristal: 'Floresta de Cristal', ossos: 'Vale dos Ossos', trono: 'Trono da Tempestade' })['savana'], region: 'savana', npc: 'ama' };
window.ESCONDIDOS.push({ id: 'ama', region: 'savana', x: 1900, y: 1542, gryph: [1960, 1528] });
NPCS.coral_grifo = { n: "Maré", t: 'Mestre dos Grifos', hi: "Meu grifo conhece cada clareira daqui. Pra onde vamos?", flight: 'p_recife' }; NPC_IDS_EXTRA.coral_grifo = 5;
FLIGHTS.p_recife = { n: 'Posto de ' + ({ trigais: 'Trigais', desfiladeiro: 'Desfiladeiro', pantano: 'Pântano', bosque: 'Bosque Sombrio', caldeira: 'Caldeira', savana: 'Savana', recife: 'Recife', fungos: 'Fungos Gigantes', vidro: 'Deserto de Vidro', cristal: 'Floresta de Cristal', ossos: 'Vale dos Ossos', trono: 'Trono da Tempestade' })['recife'], region: 'recife', npc: 'coral_grifo' };
window.ESCONDIDOS.push({ id: 'coral_grifo', region: 'recife', x: 1964, y: 1526, gryph: [2024, 1512] });
NPCS.fenno = { n: "Fenno", t: 'Mestre dos Grifos', hi: "Posto de voo no meio do mato, mas o grifo é dos bons!", flight: 'p_fungos' }; NPC_IDS_EXTRA.fenno = 5;
FLIGHTS.p_fungos = { n: 'Posto de ' + ({ trigais: 'Trigais', desfiladeiro: 'Desfiladeiro', pantano: 'Pântano', bosque: 'Bosque Sombrio', caldeira: 'Caldeira', savana: 'Savana', recife: 'Recife', fungos: 'Fungos Gigantes', vidro: 'Deserto de Vidro', cristal: 'Floresta de Cristal', ossos: 'Vale dos Ossos', trono: 'Trono da Tempestade' })['fungos'], region: 'fungos', npc: 'fenno' };
window.ESCONDIDOS.push({ id: 'fenno', region: 'fungos', x: 2044, y: 1542, gryph: [2104, 1528] });
NPCS.samira = { n: "Samira", t: 'Mestre dos Grifos', hi: "Daqui o grifo leva você longe. É só pagar a ração dele.", flight: 'p_vidro' }; NPC_IDS_EXTRA.samira = 5;
FLIGHTS.p_vidro = { n: 'Posto de ' + ({ trigais: 'Trigais', desfiladeiro: 'Desfiladeiro', pantano: 'Pântano', bosque: 'Bosque Sombrio', caldeira: 'Caldeira', savana: 'Savana', recife: 'Recife', fungos: 'Fungos Gigantes', vidro: 'Deserto de Vidro', cristal: 'Floresta de Cristal', ossos: 'Vale dos Ossos', trono: 'Trono da Tempestade' })['vidro'], region: 'vidro', npc: 'samira' };
window.ESCONDIDOS.push({ id: 'samira', region: 'vidro', x: 2140, y: 1718, gryph: [2200, 1704] });
NPCS.lirio = { n: "Lírio", t: 'Mestre dos Grifos', hi: "Meu grifo conhece cada clareira daqui. Pra onde vamos?", flight: 'p_cristal' }; NPC_IDS_EXTRA.lirio = 5;
FLIGHTS.p_cristal = { n: 'Posto de ' + ({ trigais: 'Trigais', desfiladeiro: 'Desfiladeiro', pantano: 'Pântano', bosque: 'Bosque Sombrio', caldeira: 'Caldeira', savana: 'Savana', recife: 'Recife', fungos: 'Fungos Gigantes', vidro: 'Deserto de Vidro', cristal: 'Floresta de Cristal', ossos: 'Vale dos Ossos', trono: 'Trono da Tempestade' })['cristal'], region: 'cristal', npc: 'lirio' };
window.ESCONDIDOS.push({ id: 'lirio', region: 'cristal', x: 1916, y: 1446, gryph: [1976, 1432] });
NPCS.greta = { n: "Greta", t: 'Mestre dos Grifos', hi: "Posto de voo no meio do mato, mas o grifo é dos bons!", flight: 'p_ossos' }; NPC_IDS_EXTRA.greta = 5;
FLIGHTS.p_ossos = { n: 'Posto de ' + ({ trigais: 'Trigais', desfiladeiro: 'Desfiladeiro', pantano: 'Pântano', bosque: 'Bosque Sombrio', caldeira: 'Caldeira', savana: 'Savana', recife: 'Recife', fungos: 'Fungos Gigantes', vidro: 'Deserto de Vidro', cristal: 'Floresta de Cristal', ossos: 'Vale dos Ossos', trono: 'Trono da Tempestade' })['ossos'], region: 'ossos', npc: 'greta' };
window.ESCONDIDOS.push({ id: 'greta', region: 'ossos', x: 2028, y: 1590, gryph: [2088, 1576] });
NPCS.aurek = { n: "Aurek", t: 'Mestre dos Grifos', hi: "Daqui o grifo leva você longe. É só pagar a ração dele.", flight: 'p_trono' }; NPC_IDS_EXTRA.aurek = 5;
FLIGHTS.p_trono = { n: 'Posto de ' + ({ trigais: 'Trigais', desfiladeiro: 'Desfiladeiro', pantano: 'Pântano', bosque: 'Bosque Sombrio', caldeira: 'Caldeira', savana: 'Savana', recife: 'Recife', fungos: 'Fungos Gigantes', vidro: 'Deserto de Vidro', cristal: 'Floresta de Cristal', ossos: 'Vale dos Ossos', trono: 'Trono da Tempestade' })['trono'], region: 'trono', npc: 'aurek' };
window.ESCONDIDOS.push({ id: 'aurek', region: 'trono', x: 2124, y: 1718, gryph: [2184, 1704] });
