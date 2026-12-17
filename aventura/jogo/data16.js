// =====================================================================  DALLARIAN — HISTÓRIA PRINCIPAL: "A ASA DO ECLIPSE" (11/12)
// Sequência dourada (esp 'main') que atravessa Aldren inteira, do nível 1 ao 30, e termina na primeira RAID do jogo:
// o Covil de Nyxaros (3 mini-chefes + o dragão). Usa o mesmo motor das aventuras (data15.js): pistas, rastro, usar,
// escolta, vigília, notas, ondas e chefes. Passo: [região, quem dá, título, texto, objetivo, fim, { sombra, vai }]
//   sombra: 1 = a sombra do dragão passa quando você aceita a missão; vai: NPC que recebe (senão, quem deu).
// Heróis da história (não jogáveis): Comandante Aldric Valmont, a batedora Lyssa Pena-Rubra, a maga Seraphine,
// e Thorgar Barbaferro, o último matador de dragões. Vilão: o Conselheiro Maelor, o Mestre Encapuzado.
// Arte de tudo isto é provisória (gpt/raid_provisorio.py recolore folhas que já existem).

// ------------------------------------------------------------------ inimigos da história e da raid
{
  const B = (base, img, o) => Object.assign({}, MOBS[base], { boss: 0, rare: 0, world: 0, lv: undefined, epic: [], loot: [], img }, o);
  Object.assign(MOBS, {
    // seguidores e crias de Nyxaros na história
    hs_cultista:  B('dg_cultista', 'mob_rd_cultista', { n: 'Seguidor da Asa Negra' }),
    hs_iniciado:  B('dg_cultista', 'mob_rd_cultista', { n: 'Iniciado da Asa', hpM: 2 }),
    hs_sacerdote: B('dg_naga_feiticeira', 'mob_rd_oraculo', { n: 'Oráculo Escamado', range: 190, aggro: 220, shoot: 'orbe', cor: '#ff7a3a' }),
    hs_draconato: B('lagarto', 'mob_rd_draconato', { n: 'Draconato da Ninhada', cell: 112 }),
    hs_dragonete: B('draco_tempestade', 'mob_rd_dragonete', { n: 'Dragonete do Eclipse', spd: 95, cell: 112 }),
    hs_cavaleiro: B('esqueleto', MOBS.esqueleto.img, { n: 'Cavaleiro do Escudo Rubro' }),
    hs_arauto:    B('dg_naga_feiticeira', 'mob_rd_oraculo', { n: 'Arauto do Eclipse', boss: 1, hpM: 7, dmgM: 1.5, esc: 1.6, r: 22, aggro: 230, shoot: 'orbe', cor: '#ff7a3a', range: 180, lugar: 'Ruínas de Velmor' }),
    hs_guardiao_lanca: B('golem_gelo', MOBS.golem_gelo.img, { n: 'Guardião da Lança Rubra', boss: 1, hpM: 8, dmgM: 1.5, esc: 1.4, r: 24, aggro: 230, lugar: 'Geleira Funda' }),
    // raid: a ninhada inteira
    rd_cultista:  B('dg_cultista', 'mob_rd_cultista', { n: 'Fanático do Eclipse' }),
    rd_dragonete: B('draco_tempestade', 'mob_rd_dragonete', { n: 'Dragonete do Eclipse', spd: 100, hpM: .7, cell: 112 }),
    rd_cuspidor:  B('draco_tempestade', 'mob_rd_cuspidor', { n: 'Cuspidor de Brasa', range: 200, aggro: 230, shoot: 'orbe', cor: '#ff8a2a', hpM: .8 }),
    rd_draconato: B('lagarto', 'mob_rd_draconato', { n: 'Draconato da Ninhada', hpM: 1.3, cell: 112 }),
    rd_guardiao:  B('draco_abissal', 'mob_rd_guardiao', { n: 'Guardião de Escamas', hpM: 2.4, dmgM: 1.4, cell: 144, esc: 1.15, r: 22, spd: 45 }),
    rd_ovo:       B('cogumelo', 'mob_rd_ovo', { n: 'Ovo do Eclipse', hpM: 1.6, spd: 0, range: 30, aggro: 260, choca: ['rd_dragonete', 6] }),
    rd_oraculo:   B('dg_naga_feiticeira', 'mob_rd_oraculo', { n: 'Oráculo Escamado', range: 190, aggro: 220, shoot: 'orbe', cor: '#ff7a3a' }),
    rd_serpe:     B('dg_naga', 'mob_rd_serpe', { n: 'Serpe da Ninhada', hpM: 1.2 }),
  });
  Object.assign(MOBS, {
    rdb_maelor:  B('dgb_abadia', 'mob_rdb_maelor', { n: 'Maelor, o Escamado', lv: 31, boss: 1, hpM: 12, dmgM: 1.7, cell: 192, esc: 1.1, r: 22, aggro: 260, lugar: 'Covil de Nyxaros', invoca: ['rd_cultista', 4] }),
    rdb_syrith:  B('serpe_ancia', 'mob_rdb_syrith', { n: 'Syrith, a Mãe da Ninhada', lv: 31, boss: 1, hpM: 13, dmgM: 1.7, cell: 208, esc: 1.15, r: 28, aggro: 260, lugar: 'Covil de Nyxaros', invoca: ['rd_dragonete', 5] }),
    rdb_ignarok: B('dgb_necropole', 'mob_rdb_ignarok', { n: 'Ignarok, o Campeão Escamado', lv: 32, boss: 1, hpM: 15, dmgM: 1.9, cell: 208, esc: 1.15, r: 30, aggro: 260, spd: 48, lugar: 'Covil de Nyxaros', invoca: ['rd_draconato', 3] }),
    rdb_nyxaros: B('tyrvax', 'mob_rdb_nyxaros', { n: 'Nyxaros, o Eclipse Alado', lv: 33, boss: 1, hpM: 28, dmgM: 2.3, cell: 288, esc: 1.7, r: 70, range: 120, aggro: 420, spd: 52, dgBoss: 'covil', epico: 1, lugar: 'Covil de Nyxaros', invoca: ['rd_dragonete', 6] }),
  });
  Object.assign(BOSS_SK_EXTRA, {
    hs_arauto: [['leque', 'Estilhaços do Eclipse'], ['chuva', 'Chuva de Cinzas'], ['cone', 'Grito do Arauto']],
    hs_guardiao_lanca: [['pulo', 'Avalanche'], ['cone', 'Sopro Gelado'], ['investida', 'Carga de Gelo']],
    rdb_maelor: [['leque', 'Lâminas de Sombra'], ['chuva', 'Pó de Sombra'], ['cone', 'Palavra do Eclipse'], ['investida', 'Passo das Trevas']],
    rdb_syrith: [['cone', 'Cuspe de Fogo'], ['investida', 'Bote da Mãe'], ['chuva', 'Ovos Flamejantes'], ['leque', 'Escamas Lançadas']],
    rdb_ignarok: [['pulo', 'Salto do Campeão'], ['cone', 'Machado em Brasa'], ['investida', 'Carga Escamada'], ['chuva', 'Chuva de Obsidiana']],
    rdb_nyxaros: [['cone', 'Sopro do Eclipse'], ['chuva', 'Meteoros'], ['pulo', 'Pouso Esmagador'], ['leque', 'Escamas Afiadas'], ['investida', 'Rasante'], ['cone', 'Chamas Negras']],
  });
  window.ELEM_EXTRA = { rdb_nyxaros: 'fogo', rd_cuspidor: 'fogo', rd_oraculo: 'fogo', rdb_syrith: 'fogo', rdb_ignarok: 'fogo', hs_sacerdote: 'fogo', hs_arauto: 'fogo' };
  if (window.MOB_ELEM) Object.assign(MOB_ELEM, ELEM_EXTRA);
}

// ------------------------------------------------------------------ a raid
DUNGEONS.covil = { n: 'Covil de Nyxaros', lv: [30, 32], region: 'cinzas', x: 2400, y: 420, chefe: 'Nyxaros, o Eclipse Alado', tema: 'RAID · a ninhada e os seguidores do dragão', raid: true, pronta: true, boss: 'rdb_nyxaros',
  minis: ['rdb_maelor', 'rdb_syrith', 'rdb_ignarok'] };
// Relíquias do Eclipse: os 6 artefatos mais fortes de Aldren (um por espaço de artefato). Só o Nyxaros deixa cair:
// a primeira vitória dá uma com certeza; depois, 8% por vitória (sempre uma que você ainda não tem).
{
  const R = [['Coroa do Eclipse', 'coroa_rubi', 1, .3, .3], ['Garra de Nyxaros', 'garra_rubi', 0, 1, 0], ['Coração de Brasa Negra', 'amuleto_rubi', .7, 0, .9],
             ['Talismã da Asa', 'talisma_rubi', .8, .5, 0], ['Anel do Último Sopro', 'anel_rubi', 0, .5, .8], ['Olho do Dragão', 'orbe_rubi', .5, .7, .5]];
  DUNGEONS.covil.reliquias = R.map(([n, ic, hp, dmg, mp], k) => { const id = 'rel_nyx_' + k;
    ITEMS[id] = { n, ic, type: 'art', ilvl: 42, req: 28, q: 'l', set: 'nyxaros', soul: 1, sell: 2500, hp: Math.round(520 * hp) || undefined, dmg: Math.round(120 * dmg) || undefined, mp: Math.round(420 * mp) || undefined };
    return id; });
  window.DG_SETS = window.DG_SETS || {};
  DG_SETS.nyxaros = { n: 'Relíquias do Eclipse', b: { 2: { hp: 300 }, 4: { dmg: 60 }, 6: { hp: 800, dmg: 120, mp: 400 } } };
}

// ------------------------------------------------------------------ NPCs da história
{
  const N = {   // id: [nome, título, fala, sprite, região, x, y]
    hs_elisa: ['Elisa', 'Mensageira de Ribeira', 'Você viu a fumaça? Ninguém está falando de outra coisa.', 'mirena', 'aldeia', 2480, 1500],
    lyssa_campos: ['Lyssa Pena-Rubra', 'Batedora Real', 'Eu sigo essa sombra há três semanas. Ela nunca pousa duas vezes no mesmo lugar.', 'lysa', 'campos', .68, .62],
    aldric_vila: ['Comandante Aldric Valmont', 'Guarda de Aldren', 'Fale baixo. Nem todos no palácio querem ouvir o que você tem a dizer.', 'gd_h3', 'vila', 5130, 1560],
    maelor_vila: ['Conselheiro Maelor', 'Conselheiro do Rei', 'Dragões? Meu jovem, dragões são histórias de ninar.', 'corvin', 'vila', 5820, 1330],
    lyssa_floresta: ['Lyssa Pena-Rubra', 'Batedora Real', 'Ela pousou aqui. Olhe o tamanho disso.', 'lysa', 'floresta', .3, .45],
    hs_dimas: ['Dimas', 'Cultista Arrependido', 'Eu só queria pertencer a alguma coisa...', 'dimas', 'trigais', .3, .7],
    aldric_desf: ['Comandante Aldric Valmont', 'Guarda de Aldren', 'A caravana real passa hoje. Não pode chegar atrasada.', 'gd_h3', 'desfiladeiro', .3, .55],
    seraphine_vals: ['Seraphine', 'Druida-Anciã de Valsanthar', 'Nyxaros. Faz mil anos que ninguém tem coragem de dizer esse nome.', 'saelis', 'folhaurea', 2150, 1640],
    seraphine_savana: ['Seraphine', 'Druida-Anciã de Valsanthar', 'Os ossos lembram de quem foram. Vamos perguntar a eles.', 'saelis', 'savana', .45, .4],
    hs_zahir: ['Zahir', 'Contrabandista', 'Eu vendo de tudo. Até o que não devia.', 'zahir', 'porto', 2390, 1360],
    lyssa_pantano: ['Lyssa Pena-Rubra', 'Batedora Real', 'O pântano inteiro está fedendo a enxofre.', 'lysa', 'pantano', .6, .7],
    lyssa_costa: ['Lyssa Pena-Rubra', 'Batedora Real', 'Ela está comendo. Cada ataque é uma refeição. E ela está ficando maior.', 'lysa', 'costa', .45, .45],
    lyssa_bosque: ['Lyssa Pena-Rubra', 'Batedora Real', 'O Maelor passou por aqui. Ele não sabe esconder rastro.', 'lysa', 'bosque', .3, .6],
    seraphine_ruinas: ['Seraphine', 'Druida-Anciã de Valsanthar', 'A coroa é a tranca. Se ela partir, nada mais segura o Eclipse.', 'saelis', 'ruinas', .35, .6],
    thorgar_picos: ['Thorgar Barbaferro', 'Último Matador de Dragões', 'Mil anos atrás, cem de nós entraram no covil. Um saiu. Meu avô.', 'thorvald', 'picos', .35, .7],
    thorgar_geleira: ['Thorgar Barbaferro', 'Último Matador de Dragões', 'Aqui dormem os cavaleiros da Ordem. Pise com respeito.', 'thorvald', 'geleira', .3, .5],
    aldric_cinzas: ['Comandante Aldric Valmont', 'Guarda de Aldren', 'Toda a guarda de Aldren está aqui. Se cairmos, não sobra ninguém.', 'gd_h3', 'cinzas', .35, .45],
    lyssa_caldeira: ['Lyssa Pena-Rubra', 'Batedora Real', 'Achei. Depois de tanto tempo... achei onde ela dorme.', 'lysa', 'caldeira', .35, .6],
  };
  for (const id in N) { const [n, t, hi, spr, region, fx, fy] = N[id];
    NPCS[id] = { n, t, hi, sprite: spr }; NPC_IDS_EXTRA[id] = spr; window.ESCONDIDOS.push(fx > 1 ? { id, region, x: fx, y: fy } : { id, region, fx, fy }); }
  Object.assign(ITEMS, {
    nota_hs1: { n: 'Ordem Selada', ic: 'bilhete', type: 'nota', q: 'u', soul: 1, txt: "Iniciado: queime os celeiros dos que não se curvam e recolha o pó de sombra dos moinhos. A Asa Negra desperta, e ela tem fome. Quando a coroa cair, Aldren inteira será pasto. Não falhe. — M." },
    nota_hs2: { n: 'Carta do Mestre', ic: 'bilhete', type: 'nota', q: 'u', soul: 1, txt: "Irmãos do pântano: o veneno é para os que não servirem à Asa. Mandem o pó, o vento engarrafado e o sangue para os Cumes de Cinza. A herdeira de Velmor já está nas ruínas. Eu continuo ao lado do rei, e o rei não vê nada. — M., Conselheiro" },
    hs_osso: { n: 'Osso de Dragão Antigo', ic: 'dr_osso_draco', type: 'quest' },
  });
}

// ------------------------------------------------------------------ a história (37 missões)
{
  const P = [
    // ---- Capítulo 1: A Sombra (1–8)
    ['aldeia', 'hs_elisa', 'Fumaça no Horizonte', "Viajante! Uma fazenda inteira dos Campos do Moinho queimou numa noite. Os que viram falam de uma sombra enorme no céu, maior que a igreja. A batedora real Lyssa foi para lá. Ajude-a — Ribeira precisa saber o que está acontecendo.", ['fala', 'lyssa_campos'], "Você veio. Ótimo. Eu sou Lyssa, batedora do rei. Eu sigo essa sombra há três semanas — e hoje ela pousou aqui."],
    ['campos', 'lyssa_campos', 'Garras na Terra', "Examine o que sobrou da fazenda. Eu quero saber o tamanho do que estamos caçando.", ['usar', 'Examinar', '🔍', 'Marcas examinadas', [[.62, .55, "Um celeiro partido ao meio, como se tivesse sido pisado."], [.72, .5, "Uma marca de garra no chão, do tamanho de uma carroça. A terra virou vidro."], [.66, .45, "Uma escama preta e dourada, quente ainda. Maior que um escudo."]]], "Uma escama de dragão. Dragões estão extintos há mil anos... ou deveriam estar."],
    ['campos', 'lyssa_campos', 'Os Encapuzados', "Tem gente de capuz rondando as cinzas, recolhendo alguma coisa. Ninguém normal vem a um incêndio para colher. Afaste-os.", ['mata', 'hs_cultista', 6, [.78, .35]], "Eles gritavam 'a Asa voltará' enquanto lutavam. Que Asa é essa?"],
    ['campos', 'lyssa_campos', 'A Ordem Selada', "O líder deles fugiu para o norte com uma carta. Pegue essa carta.", ['nota', 'nota_hs1', 'hs_iniciado', [.82, .18], ['hs_cultista', 3]], "'Quando a coroa cair, Aldren inteira será pasto.' Isto é um culto. E eles estão alimentando o dragão. Leve isto ao Comandante Aldric, na Cidade Real de Aldren."],
    ['vila', 'lyssa_campos', 'Notícias Para a Capital', "Leve a escama e a carta ao Comandante Aldric Valmont, na Cidade Real de Aldren. Ele é o único no palácio em quem eu confio.", ['fala', 'aldric_vila'], "Uma escama de dragão. E um culto. ... O rei precisa saber. Mas tudo passa pelo Conselheiro Maelor. Vá até ele — eu não posso, ele me proíbe de falar com o rei sem ser chamado."],
    ['vila', 'aldric_vila', 'O Conselheiro do Rei', "Mostre a escama ao Conselheiro Maelor. Ele está no palácio, sempre perto do trono.", ['fala', 'maelor_vila'], "Uma escama? Pode ser de qualquer lagarto grande do pântano, meu jovem. Dragões são histórias de ninar. Deixe isso comigo. Eu guardo... com cuidado. Volte aos seus lobos."],
    ['vila', 'maelor_vila', 'Em Segredo', "Volte ao Comandante e diga que o caso está encerrado. Ordem do Conselho.", ['fala', 'aldric_vila'], "Encerrado? Ele pegou a escama e mandou você embora? ... Eu conheço o Maelor há vinte anos. Ele nunca sorriu assim. Lyssa me mandou um corvo: a sombra pousou na Floresta de Aldren. Vá, e não conte a ninguém do palácio."],
    ['floresta', 'lyssa_floresta', 'Onde a Sombra Pousou', "Ela pousou na floresta ontem. Siga as marcas — e respire pela boca.", ['rastro', [[.36, .4, "Árvores deitadas em círculo, como trigo depois do vento."], [.42, .32, "Uma pegada funda com cinco dedos. Dentro dela cabem três homens."], [.5, .28, "Um grifo morto, meio comido. Os ossos estão pretos."], [.56, .22, "Um círculo de pedras com velas apagadas. Alguém fez um ritual aqui, para chamá-la."]]], "O culto a chama. Eles fazem rituais e ela vem comer. Como um cachorro que volta ao prato."],
    ['trigais', 'lyssa_floresta', 'O Ritual no Trigal', "Meus olhos no céu viram fogueiras nos Trigais da Encruzilhada. Outro ritual. Interrompa antes que ela venha.", ['usar', 'Interromper', '🕯️', 'Altares derrubados', [[.62, .3, "Você chuta o altar. As velas rolam no trigo."], [.7, .38, "Outro altar derrubado. Um cultista grita 'tarde demais!'."], [.66, .24, "O último altar. No céu, um rugido. A sombra passa por cima de você."]], ['hs_cultista', 4]], "Ela veio. Passou por cima, olhou para baixo... e foi embora. Como se soubesse que ainda não é hora.", { sombra: 1 }],
    ['trigais', 'lyssa_floresta', 'O Cultista Arrependido', "Um dos cultistas largou a túnica e se escondeu no sul do trigal. Ele quer falar. Escute.", ['fala', 'hs_dimas'], "O nome dela é Nyxaros. O Eclipse Alado. O primeiro rei de Velmor prendeu ela embaixo da terra com uma coroa mágica. O Mestre Encapuzado prometeu que, quando ela voltar, quem serviu vai mandar em Aldren. Eu... eu só queria pertencer a alguma coisa. Me perdoa."],
    // ---- Capítulo 2: O Culto da Asa Negra (8–17)
    ['desfiladeiro', 'aldric_desf', 'A Caravana Real', "Saí da capital escondido. A caravana real atravessa o desfiladeiro hoje levando o ouro dos impostos — o culto quer esse ouro para comprar pó de sombra. Escolte o emissário Odilon até o acampamento!", ['escolta', 'hs_odilon', [.25, .5], [.7, .45], [['hs_cultista', 4], ['hs_iniciado', 1]]], "O emissário chegou! Ele trouxe uma notícia: o selo do culto foi visto em cartas que saíram do palácio.", { aliados: ['aldric'] }],
    ['desfiladeiro', 'aldric_desf', 'Ataque do Céu', "Ela está vindo! Proteja o acampamento — as crias dela vêm na frente!", ['vigilia', [.7, .45], 35, ['hs_dragonete', 'hs_draconato'], "A sombra mergulhou, queimou três carroças e subiu de novo. Os draconatos fugiram atrás dela."], "Draconatos. Ela já tem crias. Isto vai ficar muito pior. Procure a druida Seraphine em Valsanthar — os elfos lembram de tudo.", { sombra: 1 , aliados: ['aldric'] }],
    ['desfiladeiro', 'aldric_desf', 'Fogueira no Acampamento', "Sente aqui comigo um pouco, perto do fogo. Depois de hoje, a gente merece.", ['fala', 'aldric_desf'], "Eu tenho uma filha, a Clara. Doze anos. Ela treina com uma espada de pau no quintal, dizendo que vai ser guarda como o pai. Eu entrei para a guarda para que ela nunca precisasse. ... Você luta bem. Quando chegar a hora de enfrentar essa coisa, me chame. Eu quero estar do seu lado, segurando o escudo."],
    ['folhaurea', 'aldric_desf', 'A Druida-Anciã', "Os elfos Sanvari guardam os livros mais antigos de Aldren. Fale com a druida Seraphine, a curandeira mais velha deles — ela vive em Folháurea, a vila élfica.", ['fala', 'seraphine_vals'], "Nyxaros. Faz mil anos que ninguém diz esse nome em voz alta. Ela não dorme numa caverna comum — o covil se esconde, muda de lugar. Precisamos de uma bússola feita com osso de dragão. Há um esqueleto antigo na Savana Dourada. Me encontre lá."],
    ['savana', 'seraphine_savana', 'Ossos de Dragão', "Este esqueleto é de um dragão que lutou ao lado do primeiro rei contra Nyxaros. Desenterre os ossos — com cuidado.", ['usar', 'Escavar', '⛏️', 'Ossos desenterrados', [[.4, .45, "Uma costela do tamanho de uma ponte."], [.48, .52, "Um dente comprido como uma espada."], [.36, .55, "Um pedaço do crânio, com uma runa élfica gravada."], [.45, .6, "O osso do coração. Ainda está quente."]], ['hs_cultista', 3]], "O osso do coração. É com ele que faço a bússola.", { aliados: ['seraphine'] }],
    ['savana', 'seraphine_savana', 'A Bússola de Osso', "O encantamento é longo. Fique comigo dentro do círculo — o culto sentiu a magia e vai vir.", ['vigilia', [.42, .4], 40, ['hs_cultista', 'hs_sacerdote', 'hs_draconato'], "A bússola girou, girou... e apontou para o sul. Para o Porto de Brumamar."], "Brumamar? Ela não está lá. Mas alguém ligado a ela está. A bússola aponta para o que é dela — o pó de sombra, talvez.", { aliados: ['seraphine'] }],
    ['savana', 'seraphine_savana', 'Sob as Estrelas', "A savana tem o céu mais bonito de Aldren. Fique um pouco. Faz tempo que ninguém conversa comigo sem pedir uma cura.", ['fala', 'seraphine_savana'], "Eu tinha uma irmã, Elyra. Mil anos atrás, ela entrou no covil com a Ordem do Escudo Rubro como curandeira. Não voltou. Eu era jovem demais para ir junto. Passei a vida inteira aprendendo a curar, esperando o dia de terminar o que ela começou. ... Quando você for ao covil, eu vou junto. Ninguém mais vai entrar lá sem alguém para cuidar das feridas."],
    ['porto', 'seraphine_savana', 'O Mercado Negro', "No Porto de Brumamar há um contrabandista chamado Zahir. Se tem pó de sombra passando por lá, ele sabe.", ['fala', 'hs_zahir'], "Pó de sombra? Garrafas de vento? Muita coisa passou por aqui, amigo. Tudo pago com ouro do palácio, com selo de um tal 'M.'. Tudo indo para o Pântano dos Lodosos, para um laboratório. Não fui eu que te disse."],
    ['pantano', 'lyssa_pantano', 'O Laboratório da Asa', "Achei o laboratório. Eles fazem pó de sombra e veneno lá dentro. Entre e pegue o que puder.", ['nota', 'nota_hs2', 'hs_sacerdote', [.58, .3], ['hs_cultista', 4]], "'Eu continuo ao lado do rei.' M., Conselheiro. É o Maelor! O Mestre Encapuzado é o conselheiro do rei!"],
    ['pantano', 'lyssa_pantano', 'Fogo no Pântano', "Ela está atacando as palafitas! O culto avisou que fomos descobertos. Apague o fogo e salve quem puder!", ['usar', 'Apagar', '💧', 'Palafitas salvas', [[.3, .6, "A palafita do pescador. Você apaga as chamas e tira duas crianças lá de dentro."], [.38, .7, "Outra casa em chamas. O teto cai logo depois que você sai."], [.25, .72, "Uma velha que não queria sair. Você a carrega."], [.35, .52, "A última palafita. No céu, a sombra dá uma volta e vai embora."]], ['hs_draconato', 3]], "Todos vivos. Por pouco. Ela está ficando mais ousada.", { sombra: 1 }],
    // ---- Capítulo 3: A Coroa Partida (17–26)
    ['costa', 'lyssa_pantano', 'Os Navios Queimados', "Lyssa foi para a Costa dos Naufrágios: Nyxaros queimou a frota inteira. Ajude os sobreviventes.", ['usar', 'Socorrer', '🩹', 'Marinheiros salvos', [[.4, .7, "Um marinheiro queimado, agarrado a um mastro."], [.5, .75, "Uma capitã com o braço quebrado. Ela diz que a sombra mergulhou três vezes."], [.35, .8, "Um menino grumete escondido num barril."], [.45, .62, "Um velho cozinheiro, que não para de rezar."]]], "Ela está comendo. Cada ataque é uma refeição. E ela está maior que da última vez.", { vai: 'lyssa_costa' }],
    ['costa', 'lyssa_costa', 'O Ninho do Penhasco', "Os dragonetes, filhotes dela, fizeram ninho nos penhascos. Se crescerem, viram dragões. Acabe com eles.", ['mata', 'hs_dragonete', 8, [.72, .25]], "O ninho caiu. Agora volte para a capital e conte ao Aldric sobre o Maelor. Eu sigo a sombra."],
    ['vila', 'lyssa_costa', 'Traição no Conselho', "Leve a carta do Maelor ao Comandante Aldric. Discretamente.", ['fala', 'aldric_vila'], "Maelor... vinte anos ao lado do rei. Eu vou distrair os guardas do palácio. Você entra no gabinete dele e procura provas. Rápido."],
    ['vila', 'aldric_vila', 'O Gabinete do Conselheiro', "O gabinete do Maelor fica no palácio. Revire tudo. Se ele é o Mestre Encapuzado, alguma coisa ficou para trás.", ['usar', 'Revirar', '📦', 'Lugares revirados', [[.715, .235, "Na escrivaninha, desenhos da Coroa de Velmor, partida em três."], [.75, .24, "No baú, um capuz preto com a asa bordada em dourado."], [.785, .235, "Na lareira, cinzas de cartas. Uma ainda legível: 'a herdeira está pronta. Partirei para o Bosque Sombrio'."]]], "É ele. E fugiu para o Bosque Sombrio. O rei vai saber hoje — e Lyssa já está no rastro dele."],
    ['bosque', 'lyssa_bosque', 'A Fuga do Mestre', "O Maelor passou por aqui com uma escolta. Ele não sabe esconder rastro. Siga.", ['rastro', [[.36, .55, "Marcas de cavalo, galopando."], [.42, .45, "Um anel do Conselho do Rei, jogado no chão. Ele não precisa mais fingir."], [.5, .38, "Um acampamento abandonado. A fogueira ainda está quente."], [.56, .3, "Um bilhete pregado numa árvore: 'Para quem me segue: tarde demais. — M.'"]]], "É uma armadilha. Olha em volta!"],
    ['bosque', 'lyssa_bosque', 'A Emboscada', "Estamos cercados! Fique comigo no centro da clareira!", ['vigilia', [.56, .32], 40, ['hs_cultista', 'hs_sacerdote', 'hs_draconato'], "Os cultistas recuaram. Mas um deles gritou antes de fugir: 'a herdeira já está com a coroa!'"], "A herdeira de Velmor... Seraphine disse que a coroa é a tranca do dragão. Vá às Ruínas de Velmor, agora!", { sombra: 1 }],
    ['ruinas', 'seraphine_ruinas', 'As Palavras do Selo', "Cheguei antes de você. Leia as inscrições do salão comigo — preciso saber se ainda dá para fortalecer o selo.", ['usar', 'Decifrar', '📜', 'Inscrições lidas', [[.4, .4, "'A coroa prende a Asa enquanto estiver inteira.'"], [.48, .35, "'Se partir em três, a Asa acorda, mas fraca e faminta.'"], [.55, .42, "'Só a lança da Ordem do Escudo Rubro atravessa as escamas do Eclipse.'"]]], "A lança da Ordem... Thorgar, o anão dos Picos Gelados, é o último da Ordem. Mas primeiro: alguém está no altar. Sinto magia escura.", { aliados: ['seraphine'] }],
    ['ruinas', 'seraphine_ruinas', 'Tarde Demais', "O Arauto do Eclipse está no altar, quebrando o que resta do selo. Pare-o!", ['chefe', 'hs_arauto', [.5, .3], ['hs_cultista', 3]], "O Arauto caiu, mas a coroa já estava em três pedaços. Ouça... a terra está tremendo. Em toda Aldren. Ela acordou de verdade.", { sombra: 1 , aliados: ['seraphine'] }],
    // ---- Capítulo 4: O Despertar (26–30)
    ['picos', 'seraphine_ruinas', 'O Último Matador de Dragões', "Thorgar Barbaferro vive nos Picos Gelados. Ele é o último da Ordem do Escudo Rubro. Sem ele, ninguém sabe onde está a lança.", ['fala', 'thorgar_picos'], "Nyxaros acordou? ... Mil anos atrás, cem de nós entraram no covil. Um saiu, meu avô, e ele deixou a lança no túmulo da Ordem, na Geleira Funda. Eu vou com você. Já estou velho para morrer na cama."],
    ['geleira', 'thorgar_geleira', 'O Túmulo da Ordem', "Os cavaleiros da Ordem não descansam: o despertar do dragão acordou os mortos também. Procure a sepultura do meu avô.", ['usar', 'Procurar', '🪦', 'Sepulturas vistas', [[.4, .4, "'Sir Halvar, que segurou a porta.'"], [.48, .32, "'Dama Ingrid, a última flecha.'"], [.55, .45, "'Borin Barbaferro, que saiu do covil para contar.' A pedra está aberta. A lança sumiu."]], ['hs_cavaleiro', 4]], "Sumiu... não. Olha lá — o guardião de gelo da Ordem está segurando a lança. Ele não reconhece mais ninguém."],
    ['geleira', 'thorgar_geleira', 'A Lança Rubra', "O guardião foi feito para proteger a lança de ladrões. Para ele, agora, todos são ladrões. Derrube-o. Com respeito.", ['chefe', 'hs_guardiao_lanca', [.6, .3], ['hs_cavaleiro', 3]], "A Lança Rubra! Ela ainda brilha. Meu avô ficaria orgulhoso. Agora, para os Cumes de Cinza — o Comandante Aldric está reunindo a guarda inteira lá."],
    ['cinzas', 'aldric_cinzas', 'O Exército da Asa', "O culto inteiro desceu dos cumes, com draconatos e dragonetes. Toda a guarda de Aldren está neste acampamento. Segure a linha comigo!", ['vigilia', [.35, .45], 45, ['hs_cultista', 'hs_sacerdote', 'hs_draconato'], "A linha segurou! O culto recuou para dentro da montanha. Lyssa mandou um corvo da Caldeira de Brasa: ela achou alguma coisa."], "Vá até a Lyssa, na Caldeira de Brasa. Eu seguro o acampamento.", { sombra: 1 , aliados: ['aldric', 'seraphine'] }],
    ['caldeira', 'aldric_cinzas', 'Rastro de Fogo', "Lyssa achou o rastro de Nyxaros na Caldeira de Brasa. Siga-a.", ['rastro', [[.4, .55, "Lava esfriada em forma de pegada."], [.48, .45, "Escamas negras caídas, cada uma do tamanho de uma porta."], [.56, .38, "Ossos de gado, centenas, empilhados."], [.62, .3, "Um túnel de lava que sobe por dentro da montanha... até os Cumes de Cinza."]]], "O covil fica embaixo dos Cumes de Cinza. Bem embaixo do acampamento do Aldric. Ela estava lá o tempo todo.", { vai: 'lyssa_caldeira' }],
    ['cinzas', 'lyssa_caldeira', 'O Portão do Covil', "A entrada do covil fica no norte dos Cumes de Cinza, fechada por três selos do culto. Use a Lança Rubra para quebrar os selos.", ['usar', 'Quebrar selo', '🔱', 'Selos quebrados', [[.5, .18, "A lança atravessa o primeiro selo. Um grito sai de dentro da pedra."], [.45, .15, "O segundo selo racha em luz vermelha."], [.55, .15, "O terceiro selo cai. Um portal se abre: o Covil de Nyxaros."]], ['hs_cultista', 4]], "O covil está aberto. Ele aparece agora no menu de Dungeons, como RAID. Lá dentro estão o Maelor, a Mãe da Ninhada Syrith, o campeão Ignarok... e ela.", { vai: 'aldric_cinzas' }],
    ['cinzas', 'aldric_cinzas', 'Antes da Batalha', "Seraphine chegou ao acampamento. Antes de entrarmos, venha falar com a gente.", ['fala', 'aldric_cinzas'], "A Seraphine diz que a irmã dela vai finalmente descansar. Eu escrevi uma carta para a Clara, caso eu não volte. ... Escute: lá dentro, eu vou na frente com o escudo e seguro tudo o que vier. A Seraphine fica atrás de você e cura nós dois. Você só precisa fazer uma coisa: acabar com ela. Vamos juntos."],
    ['cinzas', 'aldric_cinzas', 'Nyxaros, o Eclipse Alado', "Este é o fim, de um jeito ou de outro. Entre no Covil de Nyxaros (portal no norte dos Cumes de Cinza, ou pelo menu de Dungeons e Raids). Derrote o Maelor, a Syrith e o Ignarok, e acabe com o Eclipse Alado. Eu e a Seraphine vamos com você: eu seguro os monstros, ela cura.", ['matagr', 'rdb_nyxaros'], "Ela caiu. Nyxaros, o Eclipse Alado, caiu. Eu ouvi o grito dela daqui de fora — e depois, silêncio. Mil anos de medo acabaram hoje. Aldren te deve tudo.", { raid: 1 }],
    ['vila', 'aldric_cinzas', 'O Herói de Aldren', "O rei quer ver você. Volte à Cidade Real de Aldren.", ['fala', 'aldric_vila'], "O rei ajoelhou. Ele, o rei, ajoelhou diante de você. Lyssa voltou a caçar sombras, Seraphine voltou para os livros, e Thorgar bebeu tanto que dormiu dois dias. E você... você agora é o Matador do Eclipse. Mas escute: os corvos de Além do Mar estão trazendo notícias estranhas. Isto é só o começo."],
  ];
  P.forEach((p, i) => {
    const LV = [1, 2, 3, 3, 4, 4, 5, 6, 7, 8, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 20, 21, 22, 23, 24, 26, 27, 28, 29, 29, 30, 30, 30];
    const [reg, giver, t, txt, ob, end, ex] = p, id = 'hs_' + (i + 1), lv = LV[Math.round(i * (LV.length - 1) / (P.length - 1))];
    const q = { id, giver, lv, t, txt, end, esp: 'main', av: reg, req: i ? 'hs_' + i : undefined, sombra: ex && ex.sombra, aliados: ex && ex.aliados };
    if (ex && ex.raid) DUNGEONS.covil.quest = id;
    const [tp, a, b, c, d, e] = ob;
    if (tp === 'mata') { q.obj = { type: 'kill', mob: a, n: b }; q.spawns = [[a, Math.max(b, 5), c]]; }
    else if (tp === 'matagr') { q.obj = { type: 'kill', mob: a, n: 1 }; delete q.av; }
    else if (tp === 'rastro') q.obj = { type: 'inspect', pts: a, n: a.length, ordem: 1, verbo: 'Seguir', ic: '👣', rot: 'Rastro seguido', tit: 'Rastro', cor: '#b0e0ff' };
    else if (tp === 'usar') { q.obj = { type: 'inspect', verbo: a, ic: b, rot: c, pts: d, n: d.length, tit: a, cor: '#ffb04a' }; if (e) q.spawns = [[e[0], e[1], d[0]]]; }
    else if (tp === 'escolta') q.obj = { type: 'escort', npc: a, de: b, para: c, emb: d, n: 1 };
    else if (tp === 'vigilia') q.obj = { type: 'hold', pt: a, seg: b, ks: c, fim: d, n: 1 };
    else if (tp === 'nota') { q.obj = { type: 'loot', item: a, mob: b, n: 1, chance: 1 }; q.spawns = [[b, 1, c]]; if (d) q.spawns.push([d[0], d[1], c]); }
    else if (tp === 'fala') q.obj = { type: 'talk', npc: a };
    else if (tp === 'chefe') { q.obj = { type: 'kill', mob: a, n: 1 }; q.spawns = [[a, 1, b]]; if (c) q.spawns.push([c[0], c[1], b]); }
    if (ex && ex.vai) q.vai = ex.vai;
    QUESTS.push(q);
  });
  NPCS.ali_aldric = { n: 'Aldric', t: 'Cruzado · Tanque', hi: '', sprite: 'gd_h3' }; NPC_IDS_EXTRA.ali_aldric = 'gd_h3';
  NPCS.ali_seraphine = { n: 'Seraphine', t: 'Druida · Cura', hi: '', sprite: 'saelis' }; NPC_IDS_EXTRA.ali_seraphine = 'saelis';
  NPCS.hs_odilon = { n: 'Emissário Odilon', t: 'Emissário Real', hi: '', sprite: 'odilon' }; NPC_IDS_EXTRA.hs_odilon = 'odilon';
  const ULT = 'hs_' + P.length;
  // ---- começo alternativo para quem nasce entre os elfos (Folháurea): as 4 primeiras missões trocam, o resto é igual.
  // game.js troca hs_1..hs_4 por estas quando o herói é elfo (ARQ_SV) e a hs_5 passa a ser dada pela Lyssa no Bosque Dourado.
  NPCS.hs_aerin = { n: 'Aerin Folhaprata', t: 'Sentinela de Folháurea', hi: 'O céu escureceu sobre o Bosque Dourado. Os anciões estão com medo.', sprite: 'cid_s6', race: 'sanvari' }; NPC_IDS_EXTRA.hs_aerin = 'cid_s6';
  NPCS.lyssa_dourado = { n: 'Lyssa Pena-Rubra', t: 'Batedora Real', hi: 'Meio-elfa, meio-humana, cem por cento cansada de correr atrás dessa sombra.', sprite: 'lysa' }; NPC_IDS_EXTRA.lyssa_dourado = 'lysa';
  window.ESCONDIDOS.push({ id: 'hs_aerin', region: 'folhaurea', fx: .5, fy: .55 }, { id: 'lyssa_dourado', region: 'bosque_dourado', fx: .55, fy: .62 });
  window.HS_ELFO = [
    { id: 'hs_1', giver: 'hs_aerin', lv: 1, esp: 'main', av: 'folhaurea', t: 'Fumaça Sobre o Bosque', txt: "Você viu, criança? Esta noite uma sombra enorme passou sobre Folháurea, e de manhã um bosque inteiro do Bosque Dourado tinha virado cinza. Uma batedora humana, Lyssa, chegou correndo atrás dessa sombra. Vá até ela no Bosque Dourado — os anciões querem saber o que está acontecendo.", obj: { type: 'talk', npc: 'lyssa_dourado' }, end: "Você é de Folháurea? Ótimo, conhece a floresta. Eu sou Lyssa, batedora do rei humano. Sigo essa sombra há três semanas — e esta noite ela pousou aqui, no coração do seu bosque." },
    { id: 'hs_2', giver: 'lyssa_dourado', lv: 2, esp: 'main', av: 'bosque_dourado', req: 'hs_1', t: 'Garras no Bosque Dourado', txt: "Examine o que sobrou do bosque queimado. Quero saber o tamanho do que estamos caçando.", obj: { type: 'inspect', verbo: 'Examinar', ic: '🔍', rot: 'Marcas examinadas', tit: 'Examinar', cor: '#ffb04a', n: 3, pts: [[.58, .55, "Árvores douradas de mil anos partidas ao meio, como se tivessem sido pisadas."], [.66, .5, "Uma marca de garra no chão, do tamanho de uma carroça. A terra virou vidro."], [.6, .45, "Uma escama preta e dourada, quente ainda. Maior que um escudo."]] }, end: "Uma escama de dragão. Os anciões diziam que os dragões tinham acabado há mil anos... pelo jeito, não todos." },
    { id: 'hs_3', giver: 'lyssa_dourado', lv: 3, esp: 'main', av: 'bosque_dourado', req: 'hs_2', t: 'Os Encapuzados', txt: "Tem gente de capuz rondando as cinzas, recolhendo alguma coisa. Ninguém normal vem a um incêndio para colher. Afaste-os.", obj: { type: 'kill', mob: 'hs_cultista', n: 6 }, spawns: [['hs_cultista', 6, [.4, .62]]], end: "Eles gritavam 'a Asa voltará' enquanto lutavam. Que Asa é essa?" },
    { id: 'hs_4', giver: 'lyssa_dourado', lv: 3, esp: 'main', av: 'bosque_dourado', req: 'hs_3', t: 'A Ordem Selada', txt: "O líder deles fugiu para o norte do bosque com uma carta. Pegue essa carta.", obj: { type: 'loot', item: 'nota_hs1', mob: 'hs_iniciado', n: 1, chance: 1 }, spawns: [['hs_iniciado', 1, [.32, .2]], ['hs_cultista', 3, [.32, .2]]], end: "'Quando a coroa cair, Aldren inteira será pasto.' Isto é um culto. E eles estão alimentando o dragão. Isto é maior que Folháurea: precisamos levar ao Comandante Aldric, na Cidade Real de Aldren, a capital dos humanos. Os anciões vão entender." },
  ];
  // ---- começo de quem nasce no nordeste (orc em Rakk'Gor, elfa noturna em Lunária): hs_1..hs_4 no Bosque do Outono Eterno,
  // a hs_5 manda voar até a capital (voo grátis até o nível 10). game.js escolhe quem dá a hs_1 (Thrakka ou Aelyra).
  NPCS.lyssa_outono = { n: 'Lyssa Pena-Rubra', t: 'Batedora Real', hi: 'Atravessei meio mundo atrás dessa sombra. E ela veio parar aqui, no fim do mapa.', sprite: 'lysa' }; NPC_IDS_EXTRA.lyssa_outono = 'lysa';
  window.ESCONDIDOS.push({ id: 'lyssa_outono', region: 'outono', fx: .5, fy: .58 });
  window.HS_LESTE = [
    { id: 'hs_1', giver: 'thrakka', lv: 1, esp: 'main', av: 'outono', t: 'Fumaça Sobre o Outono', txt: "Esta noite uma sombra enorme passou sobre a nossa casa, e de manhã metade do Bosque do Outono Eterno tinha virado cinza. Uma batedora humana, Lyssa, chegou correndo atrás dessa sombra. Vá até ela no Bosque do Outono — quero saber o que está acontecendo.", obj: { type: 'talk', npc: 'lyssa_outono' }, end: "Você é daqui? Ótimo, conhece essas terras. Eu sou Lyssa, batedora do rei humano. Sigo essa sombra há três semanas — e esta noite ela pousou aqui." },
    { id: 'hs_2', giver: 'lyssa_outono', lv: 2, esp: 'main', av: 'outono', req: 'hs_1', t: 'Garras no Outono', txt: "Examine o que sobrou do bosque queimado. Quero saber o tamanho do que estamos caçando.", obj: { type: 'inspect', verbo: 'Examinar', ic: '🔍', rot: 'Marcas examinadas', tit: 'Examinar', cor: '#ffb04a', n: 3, pts: [[.58, .55, "Árvores vermelhas de mil anos partidas ao meio, como se tivessem sido pisadas."], [.66, .5, "Uma marca de garra no chão, do tamanho de uma carroça. A terra virou vidro."], [.6, .45, "Uma escama preta e dourada, quente ainda. Maior que um escudo."]] }, end: "Uma escama de dragão. Diziam que os dragões tinham acabado há mil anos... pelo jeito, não todos." },
    { id: 'hs_3', giver: 'lyssa_outono', lv: 3, esp: 'main', av: 'outono', req: 'hs_2', t: 'Os Encapuzados', txt: "Tem gente de capuz rondando as cinzas, recolhendo alguma coisa. Ninguém normal vem a um incêndio para colher. Afaste-os.", obj: { type: 'kill', mob: 'hs_cultista', n: 6 }, spawns: [['hs_cultista', 6, [.4, .62]]], end: "Eles gritavam 'a Asa voltará' enquanto lutavam. Que Asa é essa?" },
    { id: 'hs_4', giver: 'lyssa_outono', lv: 3, esp: 'main', av: 'outono', req: 'hs_3', t: 'A Ordem Selada', txt: "O líder deles fugiu para o norte do bosque com uma carta. Pegue essa carta.", obj: { type: 'loot', item: 'nota_hs1', mob: 'hs_iniciado', n: 1, chance: 1 }, spawns: [['hs_iniciado', 1, [.32, .2]], ['hs_cultista', 3, [.32, .2]]], end: "'Quando a coroa cair, Aldren inteira será pasto.' Isto é um culto, e eles estão alimentando o dragão. Precisamos levar isto ao Comandante Aldric, na Cidade Real de Aldren. Fale com o mestre de voo da sua vila: eu já paguei o seu grifo." },
  ];
  CONQ_EXTRA.push({ id: 'hs_fim', n: 'O Eclipse Caiu', d: 'Complete a história principal "A Asa do Eclipse".', tit: 'Matador do Eclipse', q: ULT });
  CONQ_EXTRA.push({ id: 'hs_raid', n: 'Relíquias do Eclipse', d: 'Junte as 6 Relíquias do Eclipse.', tit: 'Herdeiro de Nyxaros', q: ULT, reliq: 1 });
}
