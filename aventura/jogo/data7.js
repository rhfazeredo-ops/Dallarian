// Montarias (dez/2026): estábulo do Rolan na frente do castelo de Aldren
(function () {
  Object.assign(ITEMS, {
    redea_castanho: { n: 'Rédeas do Cavalo Castanho', ic: 'redea_castanho', type: 'mount', mt: 0, spd: .6, stack: 1, sell: 2000, q: 'u', req: 10, soul: 1, desc: 'Invoca um cavalo castanho. Velocidade +60%. Toque no botão do cavalo para montar e desmontar.' },
    redea_alazao:   { n: 'Rédeas do Cavalo Alazão',   ic: 'redea_alazao',   type: 'mount', mt: 1, spd: .6, stack: 1, sell: 2000, q: 'u', req: 10, soul: 1, desc: 'Invoca um cavalo alazão de crina ruiva. Velocidade +60%.' },
    redea_negro:    { n: 'Rédeas do Corcel Negro',    ic: 'redea_negro',    type: 'mount', mt: 2, spd: .7, stack: 1, sell: 5000, q: 'r', req: 20, soul: 1, desc: 'Invoca um corcel negro de guerra. Velocidade +70%.' },
    redea_branco:   { n: 'Rédeas do Corcel Branco de Aldren', ic: 'redea_branco', type: 'mount', mt: 3, spd: 1, stack: 1, sell: 15000, q: 'e', req: 30, soul: 1, desc: 'O corcel dos cavaleiros do castelo, com manta rubra e dourada. Velocidade +100%.' },
  });
  NPCS.rolan = { n: 'Rolan', t: 'Mestre do Estábulo', row: 2, hi: 'Bom dia, paladino! Um bom cavalo vale mais que cem léguas a pé. Quer ver os meus?', shop: 'rolan' };
  SHOPS.rolan = [['redea_castanho', 8000], ['redea_alazao', 8000], ['redea_negro', 25000], ['redea_branco', 80000]];
})();
