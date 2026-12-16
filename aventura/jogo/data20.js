// =====================================================================  DALLARIAN — Porto de Brumamar refeito (dez/2026)
// O porto e a capital são os únicos lugares onde raças diferentes vivem juntas: humanos, elfos (Sanvari e Lunários) e Gor.
// Vendedores novos: Corina (peixaria), Grukk (mercador Gor, artefatos de dano e vida nível 9–24 que mudam a cada 30 min)
// e Elandra (mercadora élfica: poções e artefatos de mana). Nilo, Bento, Doran, Ivo, Lysa e Zahir mudaram de lugar.
(function () {
  const MEIA_HORA = 30 * 60 * 1000;
  function sorteio(seed) { let x = seed >>> 0 || 1; return () => { x ^= x << 13; x >>>= 0; x ^= x >> 17; x ^= x << 5; x >>>= 0; return x / 4294967296; }; }
  function estoque(chave, n, pega) {
    const slot = Math.floor(Date.now() / MEIA_HORA), r = sorteio(slot * 7919 + chave), pool = [];
    (window.ART_BANDS || []).forEach((b, i) => pega(b, i).forEach(id => pool.push(id)));
    const out = []; while (out.length < n && pool.length) out.push(pool.splice(Math.floor(r() * pool.length), 1)[0]);
    return out.sort((a, b) => ITEMS[a].req - ITEMS[b].req).map(id => [id, 0]);
  }
  const tipo = id => { const I = ITEMS[id]; return I.mp ? 'mana' : I.dmg ? 'dano' : 'vida'; };
  Object.defineProperty(SHOPS, 'grukk', { configurable: true, enumerable: true, get: () => estoque(41, 7, (b, i) => i >= 3 && i <= 7 ? b.u.filter(id => tipo(id) !== 'mana') : []) });
  Object.defineProperty(SHOPS, 'elandra', { configurable: true, enumerable: true, get: () => [['pocao2', 110], ['mana2', 110], ['pocao3', 420], ['mana3', 420]].concat(estoque(43, 4, (b, i) => i >= 3 && i <= 7 ? b.u.filter(id => tipo(id) === 'mana') : [])) });
  if (window.SHOP_TROCA) Object.assign(SHOP_TROCA, { grukk: 1, elandra: 1 });
  SHOPS.corina = [['peixe', 60], ['pao', 5], ['agua', 5], ['suco', 60], ['queijo', 28], ['torta', 200]];
  NPCS.corina = { n: 'Corina', t: 'Peixeira', row: 9, hi: 'Peixe fresco, saído do mar agora! Quem leva dois, leva com desconto de sorriso.', shop: 'corina', icone: '🐟' };
  NPCS.grukk = { n: 'Grukk', t: 'Mercador Gor', row: 28, race: 'gor', hi: 'Grukk veio de Rakkgor de barco. Aço Gor bate forte e aguenta pancada. Troca a cada meia hora.', shop: 'grukk', icone: '🪓' };
  NPCS.elandra = { n: 'Elandra', t: 'Mercadora Élfica', row: 16, hi: 'Trouxe de Valsanthar o que os humanos chamam de magia e nós chamamos de chá. Poções e cristais de mana.', shop: 'elandra', icone: '🌿' };
  Object.assign(NPCS.nilo, { icone: '⚓' }); Object.assign(NPCS.bento, { icone: '🍺' });
  Object.assign(window.NPC_IDS_EXTRA = window.NPC_IDS_EXTRA || {}, { corina: 'cid_d1', grukk: 'grok', elandra: 'selene' });
  // moradores misturados (humanos, elfos e Gor)
  if (window.TOWN_LIFE) TOWN_LIFE.porto = { ids: ['cid_h1', 'cid_h2', 'cid_s2', 'cid_h3', 'cid_g1', 'cid_h4', 'cid_l1', 'cid_h5', 'cid_d1', 'cid_s5', 'cid_h6', 'cid_g2', 'cid_h7', 'cid_d2', 'cid_h8', 'cid_s9', 'cid_h9', 'cid_l2', 'cid_h10', 'cid_g3', 'cid_h11', 'cid_s12', 'cid_h12', 'cid_h13'], talk: 'porto' };
  // o contrabandista Zahir agora fica no píer oeste do Cais Redondo
  (window.ESCONDIDOS || []).forEach(e => { if (e.id === 'hs_zahir') { e.x = 2700; e.y = 2660; } });
})();
