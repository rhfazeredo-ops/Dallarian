// Montarias (dez/2026): estábulo do Rolan na frente do castelo de Aldren
(function () {
  Object.assign(ITEMS, {
    redea_castanho: { n: 'Rédeas do Cavalo Caramelo', ic: 'redea_castanho', type: 'mount', mt: 0, spd: .8, stack: 1, sell: 2000, q: 'u', req: 10, soul: 1, desc: 'Invoca um cavalo caramelo claro. Velocidade +80%. Toque no botão do cavalo para montar e desmontar.' },
    redea_alazao:   { n: 'Rédeas do Cavalo Alazão',   ic: 'redea_alazao',   type: 'mount', mt: 1, spd: .8, stack: 1, sell: 2000, q: 'u', req: 10, soul: 1, desc: 'Invoca um cavalo alazão de crina ruiva. Velocidade +80%.' },
    redea_negro:    { n: 'Rédeas do Corcel Negro',    ic: 'redea_negro',    type: 'mount', mt: 2, spd: .95, stack: 1, sell: 5000, q: 'r', req: 20, soul: 1, desc: 'Invoca um corcel negro de guerra. Velocidade +95%.' },
    redea_branco:   { n: 'Rédeas do Corcel Branco de Aldren', ic: 'redea_branco', type: 'mount', mt: 3, spd: 1.3, stack: 1, sell: 15000, q: 'e', req: 30, soul: 1, desc: 'O corcel dos cavaleiros do castelo, com manta rubra e dourada. Velocidade +130%.' },
  });
  NPCS.rolan = { n: 'Rolan', t: 'Mestre do Estábulo', row: 2, hi: 'Bom dia, paladino! Um bom cavalo vale mais que cem léguas a pé. Quer ver os meus?', shop: 'rolan' };
  SHOPS.rolan = [['redea_castanho', 8000], ['redea_alazao', 8000], ['redea_negro', 25000], ['redea_branco', 80000]];
})();
// Maga de Fogo (dez/2026): árvore própria. Usa os MESMOS ids de talento do paladino (o efeito no jogo é o mesmo),
// com nomes, textos e ícones de fogo.
const TALENTS_MAGA = {
  fogo: { n: 'Fogo', c: '#ff6a3a', list: [
    { id: 'braco',    n: 'Chama Intensa',      t: 0, max: 5, d: r => `+${3 * r}% de dano`, ic: 'seta_fogo' },
    { id: 'certeiro', n: 'Mira Ardente',       t: 0, max: 5, d: r => `+${2 * r}% de chance de crítico`, ic: 'critico' },
    { id: 'impeto',   n: 'Passo Flamejante',   t: 1, max: 3, d: r => `+${4 * r}% de velocidade de movimento`, ic: 'velocidade' },
    { id: 'furia',    n: 'Combustão',          t: 1, max: 2, d: r => `Críticos causam +${25 * r}% de dano`, ic: 'combustao' },
    { id: 'pesado',   n: 'Bola de Fogo Maior', t: 2, max: 3, d: r => `+${10 * r}% de dano da Bola de Fogo e das brasas`, ic: 'bola_fogo' },
    { id: 'julgamento', n: 'Ignição',          t: 3, max: 1, d: r => `As Setas de Fogo têm 15% de chance de explodir (+60% de dano)`, ic: 'combustao' },
  ] },
  arcano: { n: 'Arcano', c: '#b07cff', list: [
    { id: 'devocao',  n: 'Mente Arcana',       t: 0, max: 5, d: r => `+${5 * r}% de mana máxima`, ic: 'mente_arcana' },
    { id: 'luz',      n: 'Fogo Interior',      t: 0, max: 3, d: r => `+${6 * r}% de poder de habilidade`, ic: 'poder' },
    { id: 'meditacao',n: 'Meditação',          t: 1, max: 3, d: r => `+${20 * r}% de regeneração de mana`, ic: 'sabedoria' },
    { id: 'ampla',    n: 'Explosão Ampla',     t: 1, max: 2, d: r => `Explosão da Bola de Fogo ${15 * r}% maior`, ic: 'bola_fogo' },
    { id: 'rapida',   n: 'Conjuração Rápida',  t: 2, max: 3, d: r => `-${8 * r}% de recarga das habilidades`, ic: 'velocidade' },
    { id: 'graca',    n: 'Graça das Chamas',   t: 3, max: 1, d: r => `Habilidades custam 25% menos mana`, ic: 'mente_arcana' },
  ] },
  fenix: { n: 'Fênix', c: '#ffc23a', list: [
    { id: 'pele',     n: 'Pele de Brasa',      t: 0, max: 5, d: r => `+${4 * r}% de vida máxima`, ic: 'vigor' },
    { id: 'bastiao',  n: 'Calor Interno',      t: 0, max: 3, d: r => `-${2 * r}% de dano recebido`, ic: 'resistencia' },
    { id: 'muralha',  n: 'Muralha de Chamas',  t: 1, max: 2, d: r => `Escudo de Fogo dura +${r}s e absorve +${10 * r}%`, ic: 'escudo_fogo' },
    { id: 'resel',    n: 'Resistência Elemental', t: 1, max: 3, d: r => `+${10 * r}% de resistência a Fogo, Água, Veneno e Raio`, ic: 'elemental' },
    { id: 'folego',   n: 'Fôlego da Fênix',    t: 2, max: 3, d: r => `Regenera ${2 * r}% da vida por segundo fora de combate a mais`, ic: 'fenix' },
    { id: 'egide',    n: 'Coração de Fênix',   t: 3, max: 1, d: r => `O Escudo de Fogo também cura ${25 * r}% da vida`, ic: 'fenix' },
  ] },
};
// Arqueiro Élfico (dez/2026): árvore própria, mesmos ids da do paladino (os efeitos já existem), textos de arco.
const TALENTS_ARQ = {
  precisao: { n: 'Precisão', c: '#7fd06a', list: [
    { id: 'braco',    n: 'Arco Firme',         t: 0, max: 5, d: r => `+${3 * r}% de dano`, ic: 'flecha' },
    { id: 'certeiro', n: 'Olho de Águia',      t: 0, max: 5, d: r => `+${2 * r}% de chance de crítico`, ic: 'olho_aguia' },
    { id: 'impeto',   n: 'Passos Leves',       t: 1, max: 3, d: r => `+${4 * r}% de velocidade de movimento`, ic: 'velocidade' },
    { id: 'furia',    n: 'Ponta Afiada',       t: 1, max: 2, d: r => `Críticos causam +${25 * r}% de dano`, ic: 'critico' },
    { id: 'pesado',   n: 'Flecha Pesada',      t: 2, max: 3, d: r => `+${10 * r}% de dano da Rede Mágica e do Disparo Dourado`, ic: 'disparo_dourado' },
    { id: 'julgamento', n: 'Flecha do Sol',    t: 3, max: 1, d: r => `As flechas têm 15% de chance de soltar um raio dourado (+60% de dano)`, ic: 'disparo_dourado' },
  ] },
  natureza: { n: 'Natureza', c: '#e6c24a', list: [
    { id: 'devocao',  n: 'Fôlego da Floresta', t: 0, max: 5, d: r => `+${5 * r}% de mana máxima`, ic: 'folha_elfica' },
    { id: 'luz',      n: 'Seiva Antiga',       t: 0, max: 3, d: r => `+${6 * r}% de poder de habilidade`, ic: 'poder' },
    { id: 'meditacao',n: 'Canção do Bosque',   t: 1, max: 3, d: r => `+${20 * r}% de regeneração de mana`, ic: 'sabedoria' },
    { id: 'ampla',    n: 'Disparo Largo',      t: 1, max: 2, d: r => `Disparo Dourado ${15 * r}% mais largo`, ic: 'disparo_dourado' },
    { id: 'rapida',   n: 'Mãos Ligeiras',      t: 2, max: 3, d: r => `-${8 * r}% de recarga das habilidades`, ic: 'aljava' },
    { id: 'graca',    n: 'Graça Sanvari',      t: 3, max: 1, d: r => `Habilidades custam 25% menos mana`, ic: 'folha_elfica' },
  ] },
  sobrevivencia: { n: 'Sobrevivência', c: '#8cc8ff', list: [
    { id: 'pele',     n: 'Couro Élfico',       t: 0, max: 5, d: r => `+${4 * r}% de vida máxima`, ic: 'vigor' },
    { id: 'bastiao',  n: 'Esquiva',            t: 0, max: 3, d: r => `-${2 * r}% de dano recebido`, ic: 'resistencia' },
    { id: 'muralha',  n: 'Rede Reforçada',     t: 1, max: 2, d: r => `A Rede Mágica prende +${r}s`, ic: 'rede_magica' },
    { id: 'resel',    n: 'Resistência Elemental', t: 1, max: 3, d: r => `+${10 * r}% de resistência a Fogo, Água, Veneno e Raio`, ic: 'elemental' },
    { id: 'folego',   n: 'Descanso do Caçador', t: 2, max: 3, d: r => `Regenera ${2 * r}% da vida por segundo fora de combate a mais`, ic: 'folha_elfica' },
    { id: 'egide',    n: 'Fuga Élfica',        t: 3, max: 1, d: r => `O Disparo Dourado também cura ${25 * r}% da vida`, ic: 'olho_aguia' },
  ] },
};
