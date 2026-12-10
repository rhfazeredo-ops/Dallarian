// =====================================================================  DALLARIAN — conteúdo das dungeons (monstros, chefes e os 5 artefatos de cada)
// Monstros e chefes só existem dentro da dungeon. Arte provisória (sprites de monstros parecidos) até chegar a do dono.
Object.assign(MOBS, {
  dg_kobold:          { n: 'Kobold Mineiro',       hpM: 1.0,  dmgM: 1.0,  spd: 52, range: 40, r: 13, aggro: 160, cell: 112, img: 'mob_dg_kobold', dg: 'minas', loot: [['minerio_bruto', .45], ['vela_kobold', .2]] },
  dg_kobold_cavador:  { n: 'Kobold Cavador',       hpM: 1.25, dmgM: .95,  spd: 46, range: 42, r: 14, aggro: 150, cell: 112, img: 'mob_dg_kobold_cavador', dg: 'minas', loot: [['minerio_bruto', .6]] },
  dg_kobold_furtivo:  { n: 'Kobold Furtivo',       hpM: .8,   dmgM: 1.2,  spd: 66, range: 36, r: 12, aggro: 180, cell: 112, img: 'mob_dg_kobold_furtivo', dg: 'minas', loot: [['vela_kobold', .35]] },
  dg_kobold_xama:     { n: 'Xamã Kobold',          hpM: .85,  dmgM: 1.1,  spd: 44, range: 190, r: 12, aggro: 220, cell: 112, img: 'mob_dg_kobold_xama', dg: 'minas', shoot: 'virote', loot: [['vela_kobold', .4]] },
  dg_besouro:         { n: 'Besouro de Túnel',     hpM: 1.6,  dmgM: 1.05, spd: 40, range: 42, r: 16, aggro: 140, cell: 112, img: 'mob_dg_besouro', dg: 'minas', loot: [['carapaca', .4]] },
});
Object.assign(MOBS.dgb_minas, { n: 'Capataz Grosk', lv: 10, hpM: 14, dmgM: 1.7, spd: 44, range: 62, r: 30, aggro: 260, cell: 176, img: 'mob_dgb_minas', boss: 1, dgBoss: 'minas', resp: 1e9, epic: [], loot: [['minerio_bruto', 1], ['vela_kobold', 1]] });
Object.assign(ITEMS, {
  minerio_bruto: { n: 'Minério Bruto',  ic: 'pedra', type: 'junk', stack: 20, sell: 18, q: 'p' },
  vela_kobold:   { n: 'Vela de Kobold', ic: 'cristal', type: 'junk', stack: 20, sell: 10, q: 'p' },
  // os 5 artefatos da Minas Esquecidas (só caem do Capataz Grosk)
  mn_elmo:   { n: 'Elmo-Lanterna de Grosk',     ic: 'mn_elmo', type: 'art', ilvl: 12, req: 6, hp: 40, dmg: 3, sell: 380, q: 'e', set: 'minas' },
  mn_picareta: { n: 'Picareta das Profundezas', ic: 'mn_picareta', type: 'art', ilvl: 12, req: 6, dmg: 9, sell: 380, q: 'e', set: 'minas' },
  mn_amuleto: { n: 'Amuleto Coração-de-Minério', ic: 'mn_amuleto', type: 'art', ilvl: 12, req: 6, hp: 22, mp: 30, sell: 380, q: 'e', set: 'minas' },
  mn_manoplas: { n: 'Manoplas do Capataz',      ic: 'mn_manoplas', type: 'art', ilvl: 12, req: 6, hp: 26, dmg: 5, sell: 380, q: 'e', set: 'minas' },
  mn_anel:   { n: 'Anel do Veio Perdido',       ic: 'mn_anel', type: 'art', ilvl: 12, req: 6, dmg: 4, mp: 24, sell: 380, q: 'e', set: 'minas' },
});
DUNGEONS.minas.artefatos = ['mn_elmo', 'mn_picareta', 'mn_amuleto', 'mn_manoplas', 'mn_anel'];
DUNGEONS.minas.boss = 'dgb_minas'; DUNGEONS.minas.pronta = true;
// Por enquanto só a dungeon pronta fica aberta: as outras saem do mapa, do menu, dos NPCs e das missões até ganharem arte e interior.
{
  for (const id of Object.keys(DUNGEONS)) { const D = DUNGEONS[id]; if (D.pronta) continue;
    window.ESCONDIDOS = window.ESCONDIDOS.filter(e => e.id !== D.npc);
    for (let i = QUESTS.length - 1; i >= 0; i--) if (QUESTS[i].id === D.quest) QUESTS.splice(i, 1);
    delete DUNGEONS[id]; }
}
// Arte nova dos chefes e raros (vista de cima do dono): células maiores para o corpo inteiro caber no golpe.
for (const [k, c] of [['golem_anciao', 208], ['rei_vorath', 208], ['tyrvax', 240], ['hidra_lodo', 192], ['mae_musgo', 192], ['yeti', 192], ['escaravelho_rei', 192], ['colosso_cristal', 192], ['lorde_espectral', 192]]) if (MOBS[k]) MOBS[k].cell = c;
