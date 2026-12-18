// =====================================================================  DALLARIAN — montarias por vila (dez/2026, pedido do dono)
// Cavalos só em Ribeira (vila dos humanos), sabres só em Lunária (elfos noturnos), aves-do-sol só em Folháurea (elfos do sol).
// Na Cidade Real não se compra montaria por enquanto (vem outro tipo "em breve").
// As aves usam as linhas mt 8..11 de img/montarias.png e os ícones da tira mtv (gpt/aves_sol.py).
(function () {
  const ave = (cor, mt, spd, sell, q, req, extra) => ({ n: 'Rédeas da Ave-do-Sol ' + cor, ic: 'ave_' + cor.toLowerCase(), type: 'mount', mt, spd, stack: 1, sell, q, req, soul: 1,
    desc: 'Invoca uma ave-do-sol ' + cor.toLowerCase() + ', criada pelos elfos de Folháurea. Corre leve como o vento quente do bosque.' + (extra || '') });
  Object.assign(ITEMS, {
    redea_ave_marfim: ave('Marfim', 8, .8, 2000, 'u', 10),
    redea_ave_rubra: ave('Rubra', 9, .8, 2000, 'u', 10),
    redea_ave_turquesa: ave('Turquesa', 10, .95, 5000, 'r', 20, ' Mais rápida que as comuns.'),
    redea_ave_violeta: ave('Violeta', 11, 1.3, 15000, 'e', 30, ' A ave dos guardiões reais de Folháurea — a mais rápida de todas.'),
  });
  // lobos de guerra Gor: só no acampamento de Rakk'Gor (aves_sol.py com ref lobos_gor.png → mt 12..15, ícones na tira mtl)
  const lobo = (cor, ic, mt, spd, sell, q, req, extra) => ({ n: 'Rédeas do Lobo ' + cor, ic, type: 'mount', mt, spd, stack: 1, sell, q, req, soul: 1,
    desc: 'Invoca um lobo de guerra ' + cor.toLowerCase() + ' criado pelo clã de Rakk\'Gor. Forte, rápido e de mau humor.' + (extra || '') });
  Object.assign(ITEMS, {
    redea_lobo_cinzento: lobo('Cinzento', 'lobo_cinzento', 12, .8, 2000, 'u', 10),
    redea_lobo_ruivo: lobo('Ruivo', 'lobo_ruivo', 14, .8, 2000, 'u', 10),
    redea_lobo_negro: lobo('Negro', 'lobo_negro', 13, .95, 5000, 'r', 20, ' Mais rápido que os comuns.'),
    redea_lobo_neve: lobo('da Neve', 'lobo_neve', 15, 1.3, 15000, 'e', 30, ' O lobo branco dos campeões do clã — o mais rápido de todos.'),
  });
  SHOPS.kharn = [['redea_lobo_cinzento', 8000], ['redea_lobo_ruivo', 8000], ['redea_lobo_negro', 25000], ['redea_lobo_neve', 80000]];
  NPCS.kharn = { n: 'Kharn Presa-Velha', t: 'Mestre dos Lobos', race: 'gor', hi: 'Lobo não é cavalo, estrangeiro. Ele morde quem não respeita. Quer um mesmo assim?', hiGor: 'Irmão! Os filhotes desta ninhada já aguentam um guerreiro. Escolha o seu.', shop: 'kharn', icone: '🐺' };
  NPC_IDS_EXTRA.kharn = 'n90_v_gor_sela'; NPC_IDS_EXTRA.rolan = 'n90_v_cacador';   // Rolan é humano: sai o desenho de orc
  SHOPS.aerion = [['redea_ave_marfim', 8000], ['redea_ave_rubra', 8000], ['redea_ave_turquesa', 25000], ['redea_ave_violeta', 80000]];
  NPCS.aerion = { n: 'Aerion Plumadourada', t: 'Criador de Aves-do-Sol', row: 21, hi: 'As aves-do-sol só deixam montar quem tem paciência. Escolha a sua.', shop: 'aerion', icone: '🦚', race: 'sanvari' };
  NPC_IDS_EXTRA.aerion = 'faelan';
  // quem vende montaria e onde fica (game.js move ao carregar o world.json)
  window.NPC_MUDA = { rolan: ['aldeia', 2620, 1560], sylvara: ['lunaria', 1840, 1850], aerion: ['folhaurea', 2900, 1700],
    // Rakk'Gor: o clã em volta da fogueira (antes ficavam na borda oeste, fora da paliçada)
    kharn: ['rakkgor', 2300, 1500], thrakka: ['rakkgor', 2880, 1170], grok: ['rakkgor', 2570, 1640], borga: ['rakkgor', 2470, 1395], moktal: ['rakkgor', 2370, 1225], uzra: ['rakkgor', 2060, 1440, [2120, 1426]] };   // 4º item = onde fica o bicho de voo (mantícora)   // acampamento novo (gpt/rakkgor_acampamento.py)
  NPCS.rolan.hi = 'Bom dia, viajante! Os melhores cavalos de Aldren nascem aqui em Ribeira. Quer ver os meus?';
  NPCS.sylvara.hi = 'Os sabres de Lunária escolhem o cavaleiro, não o contrário. Vamos ver se algum deles gosta de você.';
  // falas dos Gor para o herói orc (ele é do clã, não um humano)
  Object.assign(NPCS.thrakka, { hiGor: 'Sangue do clã! Rakk\'Gor é a sua casa e o meu fogo é o seu fogo. Fale, guerreiro.' });
  Object.assign(NPCS.uzra, { hiGor: 'Irmão de clã! O portão está sempre aberto para você. Quer voar de wyvern?' });
  Object.assign(NPCS.borga, { hiGor: 'Um dos nossos. Armas e amuletos do clã para quem tem sangue Gor. Escolha.' });
  Object.assign(NPCS.moktal, { hiGor: 'Os ancestrais conhecem o seu nome, filho de Rakk\'Gor. Escute, e eles vão falar com você.' });
  Object.assign(NPCS.grok, { hiGor: 'Senta aí, irmão. Carne assada, grogue forte e pele de lobo pra dormir. Para o clã sai mais barato... mentira, não sai.' });
  if (window.HERO && (window.HERO.cls === 'orc' || window.HERO.cls === 'xama') && window.TOWN_TALK && TOWN_TALK.gor) TOWN_TALK.gor.you = ['Força e honra, irmão!', 'Pelo clã! Bom te ver no acampamento.', 'Caçou bem hoje?', 'Os ancestrais estão contigo.', 'O Chefe Thrakka quer guerreiros como você.'];
})();
