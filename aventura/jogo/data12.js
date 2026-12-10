// =====================================================================  DALLARIAN — Dungeons (12, niveladas, entrada por portal no mapa)
// Portal = arco de pedra com redemoinho na cor da dificuldade (verde fácil ... vermelho difícil, igual ao WoW).
// x, y = lugar aproximado da porta no mapa (o jogo procura chão livre por perto). Interior, missão de abertura e chefe vêm depois.
window.DUNGEONS = {
  minas:     { n: 'Minas Esquecidas',       lv: [6, 9],   region: 'trigais',     x: 4300, y: 600,  chefe: 'Capataz Grosk',            tema: 'Kobolds mineiros' },
  tecela:    { n: 'Ninho da Tecelã',        lv: [11, 14], region: 'desfiladeiro', x: 700, y: 2300, chefe: 'Rainha Aracna',             tema: 'Aranhas gigantes' },
  templo:    { n: 'Templo Afundado',        lv: [16, 19], region: 'pantano',     x: 4200, y: 2300, chefe: 'Hidra do Lodo',             tema: 'Homens-lodo e serpentes' },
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
