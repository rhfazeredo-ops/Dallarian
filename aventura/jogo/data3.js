// =====================================================================  DALLARIAN — chefes de mundo + tempos de renascimento
{
  // Respawn times (seconds, real time, keep counting while you are away or in another map)
  // normal mobs reset when you re-enter the map; elites, rares, bosses and world bosses do not.
  Object.assign(window, {
    RESPAWN: { normal: 25, elite: 180, rareMin: 1200, rareMax: 2400, boss: 300, world: 3600 },
  });

  Object.assign(MOBS, {
    kragmor: { n: 'Kragmor, o Colosso de Brasa', lv: 32, hpM: 55, dmgM: 1.8, spd: 40, range: 72, r: 38, aggro: 260, cell: 200, img: 'wb_kragmor', boss: 1, world: 1,
      epic: ['punho_kragmor'], loot: [['brasa_eterna', 1]], tele: 'Chuva de Magma', stomp: 'Pisão Vulcânico' },
    sahrun: { n: 'Sahrûn, a Mãe-Duna', lv: 44, hpM: 58, dmgM: 1.8, spd: 50, range: 72, r: 36, aggro: 260, cell: 200, img: 'wb_sahrun', boss: 1, world: 1,
      epic: ['glandula_sahrun'], loot: [['presa_sahrun', 1]], tele: 'Cuspe Ácido', stomp: 'Tremor da Duna' },
    nyxalra: { n: 'Nyxalra, a Devoradora do Vazio', lv: 62, hpM: 62, dmgM: 1.9, spd: 38, range: 78, r: 40, aggro: 280, cell: 200, img: 'wb_nyxalra', boss: 1, world: 1,
      epic: ['olho_nyxalra'], loot: [['tinta_vazio', 1]], tele: 'Maré do Vazio', stomp: 'Abraço dos Tentáculos' },
  });
  Object.assign(MOB_ELEM, { kragmor: 'fogo', sahrun: 'veneno', nyxalra: 'agua' });

  // where each world boss lives
  window.WBOSS = {
    kragmor: { region: 'cinzas', x: 3621, y: 1650, area: 'Cumes de Cinza' },
    sahrun:  { region: 'vidro',  x: 3366, y: 1645,  area: 'Deserto de Vidro' },
    nyxalra: { region: 'abismo', x: 3387, y: 1850,  area: 'Abismo Arcano' },
  };

  ICONS.push('punho_brasa', 'glandula_duna', 'olho_vazio_wb', 'brasa', 'presa_duna', 'tinta');
  Object.assign(ITEMS, {
    // legendary artifacts — each one drops ONLY from its own world boss
    punho_kragmor:   { n: 'Punho de Kragmor',      ic: 'punho_brasa',   type: 'art', ilvl: 48, req: 30, hp: 560, dmg: 48, mp: 200, sell: 24000, q: 'l', desc: 'Ainda arde por dentro. Só Kragmor carrega isto.' },
    glandula_sahrun: { n: 'Glândula da Mãe-Duna',  ic: 'glandula_duna', type: 'art', ilvl: 64, req: 42, hp: 760, dmg: 54, mp: 420, sell: 36000, q: 'l', desc: 'Pulsa com o veneno de mil anos de areia.' },
    olho_nyxalra:    { n: 'Olho de Nyxalra',       ic: 'olho_vazio_wb', type: 'art', ilvl: 92, req: 60, hp: 1450, dmg: 92, mp: 820, sell: 60000, q: 'l', desc: 'Ele ainda olha de volta para você.' },
    // trophies (sell for gold)
    brasa_eterna:  { n: 'Brasa Eterna',           ic: 'brasa',      type: 'junk', stack: 5, sell: 15000, q: 'e' },
    presa_sahrun:  { n: 'Presa da Mãe-Duna',      ic: 'presa_duna', type: 'junk', stack: 5, sell: 30000, q: 'e' },
    tinta_vazio:   { n: 'Tinta do Vazio',         ic: 'tinta',      type: 'junk', stack: 5, sell: 60000, q: 'e' },
  });
}
