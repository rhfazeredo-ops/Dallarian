// =====================================================================  DALLARIAN — Acampamento dos Salteadores (bandidos humanos, ao sul do Bosque Dourado)
// Os salteadores carregam Cartilhas da Língua Comum roubadas: é o lugar para o elfo aprender a língua dos humanos.
{
  const BL = (n, o) => Object.assign({ n, hpM: .95, dmgM: 1.0, spd: 56, range: 38, r: 12, aggro: 150, cell: 112, lang: 'humano', loot: [['bolsa_roubada', .45], ['lenco_salteador', .2]] }, o);
  Object.assign(MOBS, {
    salteador:   BL('Salteador Encapuzado', { img: 'mob_bd_encapuzado' }),
    salteadora:  BL('Assassina das Adagas', { img: 'mob_bd_assassina', hpM: .8, dmgM: 1.1, spd: 64, range: 34, r: 11, aggro: 160 }),
    brutamontes: BL('Brutamontes do Bando', { img: 'mob_bd_brutamontes', hpM: 1.5, dmgM: 1.25, spd: 46, range: 44, r: 15, aggro: 140, loot: [['bolsa_roubada', .6], ['lenco_salteador', .3]] }),
    bd_gemeo:    BL('Lâmina Gêmea', { img: 'mob_bd_gemeo', hpM: .85, dmgM: 1.1, spd: 62, range: 34 }),
    bd_arqueiro: BL('Arqueiro Salteador', { img: 'mob_bd_arqueiro', hpM: .75, dmgM: .95, spd: 50, range: 200, aggro: 220, shoot: 'flecha' }),
    bd_ruiva:    BL('Saqueadora da Machadinha', { img: 'mob_bd_ruiva', dmgM: 1.05 }),
    bd_veterano: BL('Veterano da Maça', { img: 'mob_bd_veterano', hpM: 1.35, dmgM: 1.15, spd: 48, range: 42, r: 13 }),
    bd_ladrao:   BL('Ladrão de Bolsas', { img: 'mob_bd_ladrao', hpM: .85, spd: 66, loot: [['bolsa_roubada', .8], ['lenco_salteador', .2]] }),
    bd_besteiro: BL('Besteira do Bando', { img: 'mob_bd_besteiro', hpM: .8, dmgM: 1.15, spd: 46, range: 210, aggro: 230, shoot: 'virote' }),
    bd_lenhador: BL('Lenhador Renegado', { img: 'mob_bd_lenhador', hpM: 1.2, dmgM: 1.15, spd: 50, range: 40, r: 13 }),
    bd_lanceiro: BL('Lanceiro Salteador', { img: 'mob_bd_lanceiro', hpM: 1.1, range: 52 }),
    bd_capitao:  BL('Capitão Rubro', { img: 'mob_bd_capitao', lv: 10, hpM: 5, dmgM: 1.5, spd: 58, range: 42, r: 14, aggro: 180, rare: 1, resp: 300, epic: [], loot: [['bolsa_roubada', 1], ['lenco_salteador', 1]] }),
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
// Mago Arcano (Vaelor, elfo sangrento): árvore própria com os mesmos ids da maga (os efeitos já existem), textos arcanos.
window.TALENTS_ARCANO = {
  arcano: { n: 'Arcano', c: '#b07cff', list: [
    { id: 'braco',    n: 'Foco Arcano',          t: 0, max: 5, d: r => `+${3 * r}% de dano`, ic: 'seta_fogo' },
    { id: 'certeiro', n: 'Olhar do Vazio',       t: 0, max: 5, d: r => `+${2 * r}% de chance de crítico`, ic: 'critico' },
    { id: 'impeto',   n: 'Passo Etéreo',         t: 1, max: 3, d: r => `+${4 * r}% de velocidade de movimento`, ic: 'velocidade' },
    { id: 'furia',    n: 'Ruptura Arcana',       t: 1, max: 2, d: r => `Críticos causam +${25 * r}% de dano`, ic: 'combustao' },
    { id: 'pesado',   n: 'Mísseis Maiores',      t: 2, max: 3, d: r => `+${10 * r}% de dano dos 3 Mísseis Arcanos`, ic: 'bola_fogo' },
    { id: 'julgamento', n: 'Sobrecarga',         t: 3, max: 1, d: r => `O Tiro Arcano tem 15% de chance de explodir (+60% de dano)`, ic: 'combustao' },
  ] },
  sangue: { n: 'Sangue Élfico', c: '#d0406a', list: [
    { id: 'devocao',  n: 'Poço de Mana',         t: 0, max: 5, d: r => `+${5 * r}% de mana máxima`, ic: 'mente_arcana' },
    { id: 'luz',      n: 'Sangue Antigo',        t: 0, max: 3, d: r => `+${6 * r}% de poder de habilidade`, ic: 'poder' },
    { id: 'meditacao',n: 'Sede de Mana',         t: 1, max: 3, d: r => `+${20 * r}% de regeneração de mana`, ic: 'sabedoria' },
    { id: 'ampla',    n: 'Mísseis Certeiros',    t: 1, max: 2, d: r => `Os Mísseis Arcanos acertam numa área ${15 * r}% maior`, ic: 'bola_fogo' },
    { id: 'rapida',   n: 'Conjuração Rápida',    t: 2, max: 3, d: r => `-${8 * r}% de recarga das habilidades`, ic: 'velocidade' },
    { id: 'graca',    n: 'Fluxo Infinito',       t: 3, max: 1, d: r => `Habilidades custam 25% menos mana`, ic: 'mente_arcana' },
  ] },
  fenda: { n: 'Fenda', c: '#7a8cff', list: [
    { id: 'pele',     n: 'Pele Encantada',       t: 0, max: 5, d: r => `+${4 * r}% de vida máxima`, ic: 'vigor' },
    { id: 'bastiao',  n: 'Véu Arcano',           t: 0, max: 3, d: r => `-${2 * r}% de dano recebido`, ic: 'resistencia' },
    { id: 'muralha',  n: 'Salto Distante',       t: 1, max: 2, d: r => `O Teleporte Arcano vai +${15 * r} mais longe`, ic: 'velocidade' },
    { id: 'resel',    n: 'Resistência Elemental', t: 1, max: 3, d: r => `+${10 * r}% de resistência a Fogo, Água, Veneno e Raio`, ic: 'elemental' },
    { id: 'folego',   n: 'Recuperação Élfica',   t: 2, max: 3, d: r => `Regenera ${2 * r}% da vida por segundo fora de combate a mais`, ic: 'fenix' },
    { id: 'egide',    n: 'Fenda Restauradora',   t: 3, max: 1, d: r => `O Teleporte Arcano também cura ${25 * r}% da vida`, ic: 'fenix' },
  ] },
};
// Sacerdotisa (humana do Sol): mesmos ids de efeito, nomes dela.
window.TALENTS_SAC = {
  luz: { n: 'Luz', c: '#ffd84a', list: [
    { id: 'braco',    n: 'Luz Concentrada',      t: 0, max: 5, d: r => `+${3 * r}% de dano`, ic: 'poder' },
    { id: 'certeiro', n: 'Olhar do Sol',         t: 0, max: 5, d: r => `+${2 * r}% de chance de crítico`, ic: 'critico' },
    { id: 'impeto',   n: 'Passos Leves',         t: 1, max: 3, d: r => `+${4 * r}% de velocidade de movimento`, ic: 'velocidade' },
    { id: 'furia',    n: 'Luz Ofuscante',        t: 1, max: 2, d: r => `Críticos causam +${25 * r}% de dano`, ic: 'poder' },
    { id: 'pesado',   n: 'Clarão Intenso',       t: 2, max: 3, d: r => `+${10 * r}% de dano do Clarão Sagrado`, ic: 'martelo_luz' },
    { id: 'julgamento', n: 'Julgamento Solar',   t: 3, max: 1, d: r => `A Luz Dourada tem 15% de chance de explodir (+60% de dano)`, ic: 'martelo_luz' },
  ] },
  fe: { n: 'Fé', c: '#7fb0ff', list: [
    { id: 'devocao',  n: 'Devoção',              t: 0, max: 5, d: r => `+${5 * r}% de mana máxima`, ic: 'sabedoria' },
    { id: 'luz',      n: 'Graça do Sol',         t: 0, max: 3, d: r => `+${6 * r}% de poder de habilidade (dano e cura)`, ic: 'bencao' },
    { id: 'meditacao',n: 'Oração',               t: 1, max: 3, d: r => `+${20 * r}% de regeneração de mana`, ic: 'sabedoria' },
    { id: 'ampla',    n: 'Clarão Amplo',         t: 1, max: 2, d: r => `O Clarão Sagrado vai ${15 * r}% mais longe`, ic: 'martelo_luz' },
    { id: 'rapida',   n: 'Prece Rápida',         t: 2, max: 3, d: r => `-${8 * r}% de recarga das habilidades`, ic: 'velocidade' },
    { id: 'graca',    n: 'Fonte Inesgotável',    t: 3, max: 1, d: r => `Habilidades custam 25% menos mana`, ic: 'sabedoria' },
  ] },
  penitencia: { n: 'Penitência', c: '#e8e0d0', list: [
    { id: 'pele',     n: 'Corpo Abençoado',      t: 0, max: 5, d: r => `+${4 * r}% de vida máxima`, ic: 'vigor' },
    { id: 'bastiao',  n: 'Manto Sagrado',        t: 0, max: 3, d: r => `-${2 * r}% de dano recebido`, ic: 'resistencia' },
    { id: 'muralha',  n: 'Cura Maior',           t: 1, max: 2, d: r => `O Clarão Restaurador cura +${8 * r}% da vida`, ic: 'bencao' },
    { id: 'resel',    n: 'Resistência Elemental', t: 1, max: 3, d: r => `+${10 * r}% de resistência a Fogo, Água, Veneno e Raio`, ic: 'elemental' },
    { id: 'folego',   n: 'Penitência',           t: 2, max: 3, d: r => `Regenera ${2 * r}% da vida por segundo fora de combate a mais`, ic: 'vigor' },
    { id: 'egide',    n: 'Milagre',              t: 3, max: 1, d: r => `O Clarão Restaurador cura +20% da vida`, ic: 'bencao' },
  ] },
};
