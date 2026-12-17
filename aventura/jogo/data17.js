// =====================================================================  DALLARIAN — MISSÕES DOS SANVARI PELO CONTINENTE (11/12)
// Elfos do sol (Sanvari de Valsanthar) espalhados por Aldren, mais perto de Valsanthar e de Folháurea.
// Eles só falam Sanvarês: quem não é Sanvari precisa entender pelo menos 80% da língua (fl: 80). Sem isso a missão
// nem aparece (o ! some). Usam o motor das aventuras (data15.js): mata, coleta, usar, rastro, nota, fala, escolta, vigília.
{
  const B = (base, o) => Object.assign({}, MOBS[base], { boss: 0, rare: 0, world: 0, lv: undefined, epic: [], loot: [] }, o);
  Object.assign(MOBS, {
    sv_desgarrado: B('bd_ruiva', { n: 'Desgarrado Faminto de Mana', range: 180, aggro: 210, shoot: 'orbe', cor: '#b070ff' }),
    sv_desgarrado2: B('salteadora', { n: 'Desgarrado Faminto de Mana' }),
    sv_wyrm: B('elemental', { n: 'Wyrm de Mana Solta', hpM: 1.4 }),
    sv_saqueador: B('salteador', { n: 'Saqueador de Cristais' }),
    sv_magister: B('bd_ruiva', { n: "Magíster Renegado Thal'dorin", boss: 1, hpM: 6, dmgM: 1.4, aggro: 230, range: 180, shoot: 'orbe', cor: '#ff60c0', lugar: 'Bosque Dourado' }),
  });
  Object.assign(BOSS_SK_EXTRA, { sv_magister: [['leque', 'Mísseis de Mana'], ['chuva', 'Chuva Arcana'], ['investida', 'Piscar']] });
  ITEMS.sv_cristal = { n: 'Cristal de Mana Roubado', ic: 'dr_lasca_cristal', type: 'quest' };
  ITEMS.sv_po = { n: 'Pó Arcano', ic: 'dr_po_mana', type: 'quest' };
  ITEMS.sv_carta = { n: 'Carta do Magíster', ic: 'bilhete', type: 'nota', q: 'u', soul: 1, txt: "Shorel'aran, irmãos desgarrados. A Fonte Solar nega mana a quem não é nobre. Eu dou de graça. Tragam os cristais das patrulhas para o bosque e bebam até a fome passar. Logo Valsanthar inteira vai ter sede, e só eu vou ter água. — Magíster Thal'dorin" };

  const N = {   // id: [nome, título, fala, sprite, região, x, y]
    sv_ilyana: ["Ilyana Brasaclara", 'Patrulheira do Sol', "Sha'lor, forasteiro. Se você entende o que eu digo, talvez possa ajudar.", 'cid_s3', 'bosque_dourado', .62, .7],
    sv_caelor: ["Caelor Fio-de-Sol", 'Magíster de Valsanthar', 'A mana do bosque está sangrando. Alguém está bebendo dela.', 'cid_s5', 'bosque_dourado', .28, .3],
    sv_lyra: ['Lyra Vento-Rubro', 'Caçadora Sanvari', 'As hienas da savana pegaram o cheiro de mana. Ficaram loucas.', 'cid_s7', 'savana', .7, .3],
    sv_dorel: ["Dorel Asafulgente", 'Mercador de Cristais', 'Meus cristais! Os humanos do acampamento levaram tudo!', 'cid_s9', 'salteadores', .7, .7],
    sv_seluna: ['Seluna Orvalho-de-Prata', 'Sacerdotisa do Sol', 'O mar trouxe um dos nossos navios. Vazio.', 'cid_s11', 'costa', .25, .3],
    sv_thalas: ["Thalas Rubrolume", 'Batedor Sanvari', 'Até aqui, longe de casa, a fome de mana chegou.', 'cid_s13', 'pradaria', .75, .25],
    sv_aenor: ['Aenor Chama-Viva', 'Guardião da Forja Solar', 'O fogo destes cumes é bom para forjar lâminas de sol.', 'cid_s4', 'cinzas', .65, .65],
    sv_nysa: ['Nysa Sombraluz', 'Arcanista Exilada', 'Eu fui expulsa de Valsanthar por estudar a sombra. Agora a sombra me estuda.', 'cid_s14', 'bosque', .7, .65],
  };
  for (const id in N) { const [n, t, hi, spr, region, fx, fy] = N[id];
    NPCS[id] = { n, t, hi, sprite: spr, race: 'sanvari' }; NPC_IDS_EXTRA[id] = spr; window.ESCONDIDOS.push({ id, region, fx, fy }); }

  const C = [   // [npc, região, nível, [passos: título, texto, objetivo, fim, (quem recebe)]]
    ['sv_ilyana', 'bosque_dourado', 3, [
      ['Os Desgarrados', "Elfos viciados em mana — nós chamamos de Desgarrados — estão atacando quem passa pelo bosque. Eles já foram dos nossos. Não são mais.", ['mata', 'sv_desgarrado', 6, [.7, .55]], "Eles tinham cristais de patrulha nos bolsos. Cristais que só os Patrulheiros do Sol carregam."],
      ['Cristais Roubados', "Recupere os cristais que os Desgarrados roubaram das nossas patrulhas.", ['coleta', 'sv_cristal', 'sv_desgarrado2', 5, .6, [.75, .45]], "Cinco cristais. Mas para quem eles estavam levando?"],
      ['Rastro de Mana', "Os cristais deixam um rastro brilhante para quem sabe ver. Siga-o.", ['rastro', [[.68, .4, "Gotas de mana no chão, como orvalho roxo."], [.6, .3, "Um Desgarrado caído, magro, com as mãos brilhando."], [.5, .22, "Um círculo arcano no chão, com o selo de um magíster."], [.42, .18, "Uma carta largada perto do círculo."]]], "Isto é coisa de um magíster. Leve ao Magíster Caelor, no noroeste do bosque.", 'sv_caelor'],
    ]],
    ['sv_caelor', 'bosque_dourado', 5, [
      ['A Carta', "Pegue a carta do líder dos Desgarrados, perto do círculo arcano.", ['nota', 'sv_carta', 'sv_desgarrado', [.42, .18], ['sv_desgarrado2', 3]], "Thal'dorin! Ele foi meu colega na academia. Ele está dando mana de graça para viciar os pobres de Valsanthar."],
      ['Wyrms Soltos', "A mana roubada escapa dos cristais e vira wyrms — serpentes de energia pura. Desfaça-os antes que cresçam.", ['mata', 'sv_wyrm', 7, [.35, .45]], "O bosque já respira melhor. Agora, Thal'dorin."],
      ["Thal'dorin", "Ele está no círculo do norte, bebendo dos cristais que sobraram. Pare-o — por Valsanthar.", ['chefe', 'sv_magister', [.45, .12], ['sv_desgarrado', 2]], "Antes de cair, ele disse: 'eu só queria que todos tivessem mana'. Às vezes os piores males começam com boas intenções. Shorel'aran, amigo."],
    ]],
    ['sv_lyra', 'savana', 12, [
      ['Hienas Famintas', "As hienas sentiram cheiro de mana nas nossas caravanas e atacam tudo. Afaste-as.", ['mata', 'hiena', 8, [.72, .4]], "Os dentes delas brilham roxo. Elas comeram mana."],
      ['Caixas Perdidas', "As caixas de cristal da caravana caíram pela savana. Recolha antes que outra hiena enlouqueça.", ['usar', 'Recolher', '📦', 'Caixas recolhidas', [[.6, .5, "Uma caixa amassada, ainda fechada."], [.78, .55, "Outra caixa, mordida pelos cantos."], [.82, .3, "A última caixa, aberta. Faltam dois cristais."]], ['hiena', 3]], "Faltam dois cristais. Que pena, mas a caravana segue. Leve meu agradecimento a Valsanthar."],
    ]],
    ['sv_dorel', 'salteadores', 7, [
      ['Os Ladrões de Cristal', "Os humanos do acampamento levaram meus cristais. Eu não posso entrar lá. Você pode.", ['coleta', 'sv_cristal', 'sv_saqueador', 4, .6, [.6, .55]], "Meus cristais! Thel'ra! Você é um amigo dos Sanvari."],
      ['Escolta Até o Bosque', "Me leve até a fronteira do Bosque Dourado. Os saqueadores vão querer os cristais de volta.", ['escolta', 'sv_dorel_esc', [.7, .7], [.2, .2], [['sv_saqueador', 3], ['sv_saqueador', 3]]], "Cheguei inteiro. Os Sanvari não esquecem quem ajuda."],
    ]],
    ['sv_seluna', 'costa', 18, [
      ['O Navio Vazio', "Um navio de Valsanthar chegou à costa sem ninguém a bordo. Examine o que sobrou.", ['usar', 'Examinar', '🔍', 'Pontos examinados', [[.3, .4, "O convés está limpo demais. Ninguém lutou."], [.35, .48, "No porão, frascos de mana vazios, centenas."], [.28, .5, "O diário do capitão: 'a tripulação não aguenta mais a sede. Vamos para a costa caçar'."]], ['caranguejo', 3]], "A tripulação inteira virou Desgarrada. Eles estão por aí."],
      ['Os Marinheiros Perdidos', "Eles eram meus irmãos de fé. Dê descanso a eles.", ['mata', 'sv_desgarrado2', 6, [.45, .6]], "Que o sol os receba. Eu vou rezar por cada nome."],
    ]],
    ['sv_thalas', 'pradaria', 3, [
      ['Longe de Casa', "Um Desgarrado fugiu de Valsanthar e se esconde na pradaria. Ele ataca os pastores à noite. Siga as pegadas.", ['rastro', [[.7, .3, "Uma pegada élfica, descalça."], [.62, .38, "Uma ovelha morta, com os olhos brilhando roxo."], [.55, .3, "Uma toca escavada com as mãos."]]], "Ele está na toca. Fraco, mas perigoso."],
      ['Misericórdia', "Acabe com o sofrimento dele. Eu não tenho coragem — ele era meu irmão.", ['mata', 'sv_desgarrado2', 1, [.55, .28]], "Obrigado. Eu vou levar o arco dele para nossa mãe. Ela merece saber que ele não morreu sozinho."],
    ]],
    ['sv_aenor', 'cinzas', 28, [
      ['Lâminas de Sol', "Preciso de fogo puro para temperar lâminas para os Patrulheiros. Acenda as forjas dos cumes — as salamandras não gostam de visita.", ['usar', 'Acender', '🔥', 'Forjas acesas', [[.6, .55, "A forja acende com um rugido dourado."], [.7, .6, "Outra forja. O fogo dança como uma bandeira."], [.65, .72, "A última forja. As salamandras recuam."]], ['salamandra', 4]], "As lâminas vão sair perfeitas. Leve meu respeito — e diga em Valsanthar que Aenor ainda forja."],
      ['A Sombra nos Cumes', "Os golens de magma ficaram agitados desde que a sombra do dragão passou aqui. Acalme-os do único jeito que eles entendem.", ['mata', 'golem_magma', 6, [.7, .4]], "Silêncio de novo. Mas o chão ainda está quente. Alguma coisa dorme embaixo destes cumes."],
    ]],
    ['sv_nysa', 'bosque', 21, [
      ['A Sombra Estuda', "As aranhas sombrias deste bosque carregam veios de sombra pura. Eu preciso do pó delas para minha pesquisa.", ['coleta', 'sv_po', 'aranha_sombria', 5, .55, [.75, .55]], "Perfeito. Com isso eu provo que a sombra deste bosque vem de algo vivo. Algo grande."],
      ['O Círculo Proibido', "Fique dentro do meu círculo enquanto eu leio a sombra. Ela vai reagir.", ['vigilia', [.7, .6], 35, ['lobo_sombrio', 'aranha_sombria'], "A sombra falou um nome: Nyxaros. E depois ficou muda."], "Nyxaros... Os anciões precisam saber. Mas eles nunca vão ouvir uma exilada. Talvez ouçam você."],
    ]],
  ];
  NPCS.sv_dorel_esc = { n: 'Dorel Asafulgente', t: 'Mercador de Cristais', hi: '', sprite: 'cid_s9', race: 'sanvari' }; NPC_IDS_EXTRA.sv_dorel_esc = 'cid_s9';
  for (const [npc, reg, lv0, passos] of C) passos.forEach((p, i) => {
    const [t, txt, ob, end, vai] = p, id = `sv_${npc.slice(3)}_${i + 1}`;
    const q = { id, giver: npc, lv: lv0 + i, t: passos.length > 1 ? `${t} (${i + 1}/${passos.length})` : t, txt, end, av: reg, fl: 80, req: i ? `sv_${npc.slice(3)}_${i}` : undefined, rep: ['sanvari', 250] };
    const [tp, a, b, c, d, e] = ob;
    if (tp === 'mata') { q.obj = { type: 'kill', mob: a, n: b }; q.spawns = [[a, Math.max(b, 4), c]]; }
    else if (tp === 'coleta') { q.obj = { type: 'loot', item: a, mob: b, n: c, chance: d }; q.spawns = [[b, 6, e]]; }
    else if (tp === 'rastro') q.obj = { type: 'inspect', pts: a, n: a.length, ordem: 1, verbo: 'Seguir', ic: '👣', rot: 'Rastro seguido', tit: 'Rastro', cor: '#b0e0ff' };
    else if (tp === 'usar') { q.obj = { type: 'inspect', verbo: a, ic: b, rot: c, pts: d, n: d.length, tit: a, cor: '#ffb04a' }; if (e) q.spawns = [[e[0], e[1], d[0]]]; }
    else if (tp === 'nota') { q.obj = { type: 'loot', item: a, mob: b, n: 1, chance: 1 }; q.spawns = [[b, 1, c]]; if (d) q.spawns.push([d[0], d[1], c]); }
    else if (tp === 'escolta') q.obj = { type: 'escort', npc: a, de: b, para: c, emb: d, n: 1 };
    else if (tp === 'vigilia') q.obj = { type: 'hold', pt: a, seg: b, ks: c, fim: d, n: 1 };
    else if (tp === 'chefe') { q.obj = { type: 'kill', mob: a, n: 1 }; q.spawns = [[a, 1, b]]; if (c) q.spawns.push([c[0], c[1], b]); }
    if (vai) q.vai = vai;
    QUESTS.push(q);
  });
  // a cadeia do Caelor começa quando a da Ilyana termina
  QUESTS.find(q => q.id === 'sv_caelor_1').req = 'sv_ilyana_3';
}

// ------------------------------------------------------------------ talentos da Druida (mesmas chaves dos outros: muralha, egide, pesado, julgamento, ampla...)
window.TALENTS_DRU = {
  natureza: { n: 'Natureza', c: '#6fe060', list: [
    { id: 'braco',    n: 'Seiva Forte',          t: 0, max: 5, d: r => `+${3 * r}% de dano`, ic: 'poder' },
    { id: 'certeiro', n: 'Olhos da Lua',         t: 0, max: 5, d: r => `+${2 * r}% de chance de crítico`, ic: 'critico' },
    { id: 'impeto',   n: 'Passo do Cervo',       t: 1, max: 3, d: r => `+${4 * r}% de velocidade de movimento`, ic: 'velocidade' },
    { id: 'furia',    n: 'Espinhos Afiados',     t: 1, max: 2, d: r => `Críticos causam +${25 * r}% de dano`, ic: 'poder' },
    { id: 'pesado',   n: 'Raízes Profundas',     t: 2, max: 3, d: r => `+${10 * r}% de dano das plantas`, ic: 'martelo_luz' },
    { id: 'julgamento', n: 'Fúria da Floresta',  t: 3, max: 1, d: r => `A magia verde tem 15% de chance de explodir (+60% de dano)`, ic: 'martelo_luz' },
  ] },
  lua: { n: 'Lua', c: '#9ab8ff', list: [
    { id: 'devocao',  n: 'Luar',                 t: 0, max: 5, d: r => `+${5 * r}% de mana máxima`, ic: 'sabedoria' },
    { id: 'luz',      n: 'Bênção de Elune',      t: 0, max: 3, d: r => `+${6 * r}% de poder de habilidade (dano e cura)`, ic: 'bencao' },
    { id: 'meditacao',n: 'Sonho Esmeralda',      t: 1, max: 3, d: r => `+${20 * r}% de regeneração de mana`, ic: 'sabedoria' },
    { id: 'ampla',    n: 'Jardim Selvagem',      t: 1, max: 2, d: r => `As plantas ficam um pouco mais (e acertam mais longe)`, ic: 'martelo_luz' },
    { id: 'rapida',   n: 'Crescimento Rápido',   t: 2, max: 3, d: r => `-${8 * r}% de recarga das habilidades`, ic: 'velocidade' },
    { id: 'graca',    n: 'Fonte da Lua',         t: 3, max: 1, d: r => `Habilidades custam 25% menos mana`, ic: 'sabedoria' },
  ] },
  raiz: { n: 'Raiz', c: '#c8a070', list: [
    { id: 'pele',     n: 'Casca de Carvalho',    t: 0, max: 5, d: r => `+${4 * r}% de vida máxima`, ic: 'vigor' },
    { id: 'bastiao',  n: 'Pele de Casca',        t: 0, max: 3, d: r => `-${2 * r}% de dano recebido`, ic: 'resistencia' },
    { id: 'muralha',  n: 'Rejuvenescer',         t: 1, max: 2, d: r => `O Clarão Verde cura +${8 * r}% da vida e as plantas duram +${r} s`, ic: 'bencao' },
    { id: 'resel',    n: 'Resistência Elemental', t: 1, max: 3, d: r => `+${10 * r}% de resistência a Fogo, Água, Veneno e Raio`, ic: 'elemental' },
    { id: 'folego',   n: 'Repouso da Floresta',  t: 2, max: 3, d: r => `Regenera ${2 * r}% da vida por segundo fora de combate a mais`, ic: 'vigor' },
    { id: 'egide',    n: 'Florescer',            t: 3, max: 1, d: r => `O Clarão Verde cura +20% da vida`, ic: 'bencao' },
  ] },
};

// ------------------------------------------------------------------ Tarel (Valsanthar) também vende os cavalos (por enquanto os mesmos do Rolan)
NPCS.tarel.shop = 'tarel';
NPCS.tarel.hi = 'Os falcões-de-sela ainda não estão prontos, mas os cavalos de Aldren servem bem. Escolha o seu.';
SHOPS.tarel = SHOPS.rolan.slice();

// ------------------------------------------------------------------ visual inicial dos heróis (dez/2026): roupa simples até o nível 30;
// no nível 30 libera o visual atual (o mais bonito), que vira "skin" na Coleção. spr = prefixo das folhas (img/<spr>_idle/walk/attack), art = img/ui/<art>_corpo/_busto
// skins extras de visual (mesmas animações do visual original): id, nome, folhas img/<spr>_*, arte img/ui/<art>_corpo/_busto, nível para liberar
window.VISUAL_EXTRA = { orc: [{ id: 'ferro', n: 'Couraça de Ferro', spr: 'orcf', art: 'orc_ferro', nv: 15 }, { id: 'javali', n: 'Javali Dourado', spr: 'orcj', art: 'orc_ouro', nv: 30 }],
  arcano: [{ id: 'sangue', n: 'Magistrado Rubro', spr: 'arc1', art: 'arcano_sangue', nv: 1 }],
  sacerdotisa: [{ id: 'sol', n: 'Arauta do Sol', spr: 'sac1', art: 'sacerdotisa_sol', nv: 1 }, { id: 'carmesim', n: 'Sacerdotisa Carmesim', spr: 'sac2', art: 'sacerdotisa_carmesim', nv: 1, cor: 'carmesim' }],
  paladina: [{ id: 'estrela', n: 'Guardiã da Estrela', spr: 'pla1', art: 'paladina_estrela', nv: 1 }],
  paladino: [{ id: 'leao', n: 'Leão Negro', spr: 'pal2', art: 'paladino_leao', nv: 1 }] };
window.VISUAL_INI = { sacerdotisa: { spr: 'sac0', art: 'sacerdotisa_ini' }, druida: { spr: 'dru0', art: 'druida_ini' }, paladino: { spr: 'pal0', art: 'paladino_ini' }, arcano: { spr: 'arc0', art: 'arcano_ini' }, paladina: { spr: 'pla0', art: 'paladina_ini' }, arqueiro: { spr: 'arq0', art: 'arqueiro_ini' }, maga: { spr: 'mag0', art: 'maga_ini' } };
