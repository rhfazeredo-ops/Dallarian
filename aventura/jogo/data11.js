// =====================================================================  DALLARIAN — Acampamento dos Salteadores (bandidos humanos, ao sul do Bosque Dourado)
// Os salteadores carregam Cartilhas da Língua Comum roubadas: é o lugar para o elfo aprender a língua dos humanos.
{
  Object.assign(MOBS, {
    salteador:   { n: 'Salteador',           hpM: .95, dmgM: 1.0, spd: 56, range: 38, r: 12, aggro: 150, cell: 112, img: 'mob_salteador',   lang: 'humano', loot: [['bolsa_roubada', .45], ['lenco_salteador', .2]] },
    salteadora:  { n: 'Salteadora das Adagas', hpM: .8, dmgM: 1.1, spd: 64, range: 34, r: 11, aggro: 160, cell: 112, img: 'mob_salteadora', lang: 'humano', loot: [['bolsa_roubada', .45], ['lenco_salteador', .25]] },
    brutamontes: { n: 'Brutamontes do Bando', hpM: 1.5, dmgM: 1.25, spd: 46, range: 44, r: 15, aggro: 140, cell: 112, img: 'mob_brutamontes', lang: 'humano', loot: [['bolsa_roubada', .6], ['lenco_salteador', .3]] },
  });
  Object.assign(ITEMS, {
    bolsa_roubada:   { n: 'Bolsa Roubada',        ic: 'bolsa', type: 'junk', stack: 20, sell: 22, q: 'p' },
    lenco_salteador: { n: 'Lenço de Salteador',   ic: 'pele',  type: 'junk', stack: 20, sell: 12, q: 'p' },
  });
  const Q = (id, giver, lv, t, txt, obj, end, extra) => ({ id, giver, lv, t, txt, obj, end, ...(extra || {}) });
  QUESTS.push(
    Q('e17', 'orien', 5, 'Cartilhas Roubadas', 'Salteadores humanos acamparam ao SUL do Bosque Dourado. Eles roubam carroças de mercadores — e as carroças levavam cartilhas da Língua Comum! Derrote 10 Salteadores e fique com o que eles carregam.', { type: 'kill', mob: 'salteador', n: 10 }, 'Viu? Os humanos até escrevem as palavras que xingam. Continue estudando.', { req: 'e7', lng: ['humano', 5] }),
    Q('e18', 'kaelis', 6, 'As Adagas da Noite', 'As Salteadoras das Adagas atacam nossas patrulhas na estrada do sul. Derrote 8 delas.', { type: 'kill', mob: 'salteadora', n: 8 }, 'A estrada do sul está mais segura. Bom trabalho.', { req: 'e17' }),
    Q('e19', 'vaela', 7, 'O Brutamontes do Bando', 'Os brutamontes do bando guardam o que foi roubado. Tome deles 6 Bolsas Roubadas para devolvermos aos mercadores.', { type: 'loot', item: 'bolsa_roubada', mob: 'brutamontes', chance: .6, n: 6 }, 'Os mercadores humanos vão gostar de saber que um elfo devolveu o dinheiro deles.', { req: 'e18' }),
  );
}
