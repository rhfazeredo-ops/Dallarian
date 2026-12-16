// =====================================================================  DALLARIAN — NPCs 90° do dono (dez/2026): vendedores e aventureiros
// Vendedores segurando a mercadoria (folhas ref/npcs/npcs90_vend*.png) vestem os NPCs de loja; barracas usam VEND_IDS.
// Aventureiros armados (ref/npcs/npcs90_avent*.png) andam pelas cidades e pelo mundo (spawnAventureiros no game.js).
(function () {
  Object.assign(window.NPC_IDS_EXTRA = window.NPC_IDS_EXTRA || {}, {
    grukk: 'n90_v_gor_saco', valerian: 'n90_v_joias_anao', mirabel: 'n90_v_elfa_colar', selene: 'n90_v_elfa_anel', orivaldo: 'n90_v_mago_livro',
    elena: 'n90_v_irma', elandra: 'n90_v_elfa_pocoes', brann: 'n90_v_ferreiro', yorik: 'n90_v_cacador', ysabel: 'n90_v_elfa_orbe', aelyra: 'n90_v_elfa_lua',
    bento: 'n90_v_cervejeiro', tome: 'n90_v_padeiro', rolan: 'n90_v_gor_sela', ivo: 'n90_v_capitao', lina: 'n90_v_costureira', nilo: 'n90_v_escriba',
  });
  window.VEND_IDS = ['n90_v_maca', 'n90_v_elfa_bolsa', 'n90_v_florista', 'n90_v_escriba', 'n90_v_maca', 'n90_v_florista', 'n90_v_elfa_bolsa'];
  window.AVENTUREIROS = {
    h: ['n90_a_arq_h', 'n90_a_cav_h', 'n90_a_anao_mach', 'n90_a_mag_h', 'n90_a_maga_anao', 'n90_a_cav2_h'],
    e: ['n90_a_arq_e1', 'n90_a_arq_e2', 'n90_a_pal_e', 'n90_a_mag_e', 'n90_a_arq2_e'],
    g: ['n90_a_arq_g', 'n90_a_guer_g', 'n90_a_xama_g', 'n90_a_mach_g'],
  };
  window.AVENT_FALA = ['Dizem que tem um chefe novo na floresta.', 'Alguém sabe onde fica a próxima masmorra?', 'Mais um dia, mais uma aventura.', 'Cuidado na estrada, viajante.',
    'Minha espada precisa de um ferreiro.', 'Procurando grupo!', 'Ouvi falar de um tesouro perto da costa.', 'Voltei agora das ruínas. Que lugar sinistro!'];
})();
// moradores: todas as folhas 90° do dono (humanos, Gor, elfos lunares de pele roxa e elfos Sanvari), cada cidade com a sua raça;
// a capital e o porto são as únicas cidades misturadas (regra do dono)
(function () {
  const seq = (p, n) => Array.from({ length: n }, (_, i) => p + String(i).padStart(2, '0'));
  const H = ['n90_h1', 'n90_h2', 'n90_h3', 'n90_h4', 'n90_h5', 'n90_h6'].concat(seq('n90_h2_', 12)), G = ['n90_g1', 'n90_g2'].concat(seq('n90_g2_', 12));
  const LU = ['n90_e3', 'n90_e4'].concat(seq('n90_l2_', 12)), SA = ['n90_e1', 'n90_e2'].concat(seq('n90_s2_', 12));
  window.MORADORES = { H, G, LU, SA };
  const T = window.TOWN_LIFE || {}, mist = [];
  for (let i = 0; i < 18; i++) { mist.push(H[i]); if (i % 2 === 0) mist.push(SA[(i / 2) % SA.length]); if (i % 3 === 0) mist.push(G[(i / 3) % G.length]); if (i % 3 === 1) mist.push(LU[(i / 3 | 0) % LU.length]); }
  for (const id in T) {
    const L = T[id], ids = L.ids || []; if (!ids.length) continue;
    if (id === 'vila' || id === 'porto') { L.ids = mist.slice(); continue; }
    const c = { h: 0, g: 0, l: 0, s: 0 }; ids.forEach(k => { const m = /^cid_([hdgls])/.exec(k); if (m) c[m[1] === 'd' ? 'h' : m[1]]++; });
    const top = Object.keys(c).sort((a, b) => c[b] - c[a])[0];
    L.ids = { h: H, g: G, l: LU, s: SA }[top].slice();
  }
})();
