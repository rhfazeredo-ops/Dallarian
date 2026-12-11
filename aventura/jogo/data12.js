// =====================================================================  DALLARIAN — Dungeons (12, niveladas, entrada por portal no mapa)
// Portal = arco de pedra com redemoinho na cor da dificuldade (verde fácil ... vermelho difícil, igual ao WoW).
// x, y = lugar aproximado da porta no mapa (o jogo procura chão livre por perto). Interior, missão de abertura e chefe vêm depois.
window.DUNGEONS = {
  minas:     { n: 'Minas Esquecidas',       lv: [6, 9],   region: 'trigais',     x: 4300, y: 600,  chefe: 'Capataz Grosk',            tema: 'Kobolds mineiros' },
  tecela:    { n: 'Ninho da Tecelã',        lv: [11, 14], region: 'desfiladeiro', x: 700, y: 2300, chefe: 'Rainha Aracna',             tema: 'Aranhas gigantes' },
  templo:    { n: 'Templo Afundado',        lv: [16, 19], region: 'pantano',     x: 4200, y: 2300, chefe: "Naj'tess, a Afogada",          tema: 'Homens-lodo e serpentes' },
  abadia:    { n: 'Abadia Profanada',       lv: [21, 24], region: 'bosque',      x: 2400, y: 500,  chefe: 'Abade Morvane',             tema: 'Cultistas e mortos-vivos' },
  inverno:   { n: 'Salões do Inverno',      lv: [26, 29], region: 'picos',       x: 4200, y: 500,  chefe: 'Rei do Inverno',            tema: 'Elementais de gelo' },
  forja:     { n: 'Forja de Brasa',         lv: [28, 31], region: 'caldeira',    x: 2400, y: 2400, chefe: 'Senhor da Forja Ignaroth',  tema: 'Ferreiros de fogo' },
  coral:     { n: 'Grutas de Coral',        lv: [33, 36], region: 'recife',      x: 4100, y: 2300, chefe: 'Maré Negra',                tema: 'Nagas' },
  colmeia:   { n: 'Colmeia dos Esporos',    lv: [38, 41], region: 'fungos',      x: 800,  y: 600,  chefe: 'Mãe-Esporo',                tema: 'Fungoides' },
  tumba:     { n: 'Tumba de Vidro',         lv: [42, 45], region: 'vidro',       x: 4200, y: 2300, chefe: 'Faraó Sahrek',              tema: 'Múmias e escaravelhos' },
  santuario: { n: 'Santuário de Cristal',   lv: [46, 49], region: 'cristal',     x: 2400, y: 500,  chefe: 'Guardiã Prismática',        tema: 'Golens de cristal' },
  necropole: { n: 'Necrópole dos Ossos',    lv: [52, 55], region: 'ossos',       x: 4200, y: 600,  chefe: 'Lich Vorgath',              tema: 'Esqueletos' },
  cidadela:  { n: 'Cidadela da Tempestade', lv: [58, 60], region: 'trono',       x: 2400, y: 2400, chefe: 'Tirano Celeste',            tema: 'Elementais de raio' },
};
// NPC de cada dungeon: fica no mesmo mapa da dungeon, com ! e ? em AZUL-MARINHO. A missão abre a dungeon (só na primeira vez).
{
  const G = [   // id da dungeon, id do NPC, sprite, nome, título, fala, x, y (o jogo procura chão livre perto)
    ['minas', 'dgn_gaspar', 'yorik', 'Gaspar', 'Mineiro Ferido', 'Eles saíram das paredes... kobolds! Tomaram as minas e o Capataz Grosk manda em todos.', 1500, 1800],
    ['tecela', 'dgn_lyra', 'cid_h12', 'Lyra', 'Caçadora de Aranhas', 'Teias do tamanho de casas. A Rainha Aracna está botando ovos no desfiladeiro.', 3600, 900],
    ['templo', 'dgn_odo', 'cid_h3', 'Irmão Odo', 'Monge Sobrevivente', 'O templo afundou numa noite. A Hidra do Lodo dorme no altar.', 1200, 900],
    ['abadia', 'dgn_celina', 'hilda', 'Irmã Celina', 'Freira Fugida', 'O Abade Morvane trocou as orações por sangue. Os irmãos não morrem mais... levantam.', 2500, 2300],
    ['inverno', 'dgn_bjorn', 'cid_h10', 'Bjorn', 'Batedor do Norte', 'O Rei do Inverno acordou. Cada dia o gelo desce mais um palmo.', 1300, 2200],
    ['forja', 'dgn_kael', 'brann', 'Mestre Kael', 'Ferreiro Renegado', 'Ignaroth acendeu a forja proibida. Ele forja armas com almas.', 2400, 600],
    ['coral', 'dgn_nerissa', 'cid_h8', 'Nerissa', 'Mergulhadora', 'Nas grutas de coral, as nagas cantam para a Maré Negra.', 1200, 900],
    ['colmeia', 'dgn_mirto', 'elena', 'Mirto', 'Alquimista', 'Os esporos da Mãe-Esporo fazem as pessoas plantarem a si mesmas. Horrível.', 3600, 2200],
    ['tumba', 'dgn_zafira', 'jamal', 'Zafira', 'Saqueadora de Tumbas', 'Eu só queria o ouro! Agora o Faraó Sahrek está de pé.', 1200, 900],
    ['santuario', 'dgn_lumen', 'cid_s9', 'Lúmen', 'Sábio do Cristal', 'A Guardiã Prismática enlouqueceu. Ela quebra a luz e a mente de quem entra.', 2400, 2300],
    ['necropole', 'dgn_anselmo', 'cid_h14', 'Padre Anselmo', 'Exorcista', 'O Lich Vorgath ergue um exército por noite. A necrópole não pode crescer mais.', 1200, 2200],
    ['cidadela', 'dgn_tora', 'gd_h2', 'Tora', 'Cavaleira da Tempestade', 'O Tirano Celeste prende raios nas torres. Quando soltar todos, o céu cai.', 2400, 600],
  ];
  const lado = D => { const v = D.y < 960 ? 'N' : D.y > 1920 ? 'S' : '', h = D.x < 1600 ? 'O' : D.x > 3200 ? 'L' : ''; return { N: 'NORTE', S: 'SUL', O: 'OESTE', L: 'LESTE', NO: 'NOROESTE', NL: 'NORDESTE', SO: 'SUDOESTE', SL: 'SUDESTE', '': 'CENTRO' }[v + h]; };
  for (const [dg, id, spr, n, t, hi, x, y] of G) {
    const D = DUNGEONS[dg]; D.npc = id; D.quest = 'dg_' + dg; D.boss = 'dgb_' + dg;
    window.ESCONDIDOS.push({ id, region: D.region, x, y });
    NPCS[id] = { n, t, hi, sprite: spr };
    MOBS[D.boss] = { n: D.chefe, lv: D.lv[1] + 1, boss: true, hpM: 6, dmgM: 1.6, spd: 50, range: 44, r: 18, aggro: 200, cell: 160, img: 'mob_bd_capitao', epic: [], loot: [] };   // provisório até a arte chegar
    QUESTS.push({ id: D.quest, giver: id, lv: D.lv[0], t: D.n, esp: 'dg',
      txt: `${hi} A entrada da dungeon ${D.n} fica no canto ${lado(D)} deste mapa: um portal de pedras com um redemoinho. Entre e derrote ${D.chefe}. (Dungeon de níveis ${D.lv[0]}–${D.lv[1]}.)`,
      obj: { type: 'kill', mob: D.boss, n: 1 }, end: `Você derrotou ${D.chefe}! A ${D.n} agora aparece no menu Dungeons: pode voltar quando quiser.`, give: [['pocao', 5]] });
  }
}
