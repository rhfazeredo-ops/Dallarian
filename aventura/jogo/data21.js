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
