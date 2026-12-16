// =====================================================================  DALLARIAN — Cidade Real de Aldren (a capital, dez/2026)
// Na capital se compra o que é de nível alto; nas vilas, o de nível baixo. A cidade é viva: vendedores de barraca que só
// conversam (gritam a mercadoria e negociam com fregueses), pares conversando, moradores andando de um bairro ao outro e guardas.
(function () {
  const bandas = q => (window.ART_BANDS || []).map((b, i) => [i, b]).filter(([i]) => i >= 3);
  // Forja Real (Brann) e Joalheiro da Coroa (Valerian): estoque sorteado que muda a cada 30 minutos (igual para todos no mesmo horário)
  const MEIA_HORA = 30 * 60 * 1000;
  function sorteio(seed) { let x = seed >>> 0 || 1; return () => { x ^= x << 13; x >>>= 0; x ^= x >> 17; x ^= x << 5; x >>>= 0; return x / 4294967296; }; }
  function estoque(chave, n, pega) {
    const slot = Math.floor(Date.now() / MEIA_HORA), r = sorteio(slot * 7919 + chave), pool = [];
    bandas().forEach(([i, b]) => pega(b, i).forEach(id => pool.push(id)));
    const out = []; while (out.length < n && pool.length) out.push(pool.splice(Math.floor(r() * pool.length), 1)[0]);
    return out.sort((a, b) => ITEMS[a].req - ITEMS[b].req).map(id => [id, 0]);
  }
  window.SHOP_TROCA = { brann: 1, valerian: 1, gunnar: 1, ysabel: 1, mirabel: 1 };
  window.shopTrocaMin = () => Math.ceil((MEIA_HORA - Date.now() % MEIA_HORA) / 60000);
  // tipo do artefato pelo status: dano (só dano, ou dano+vida), vida (só vida), mana (mana, ou mana+dano)
  const tipo = id => { const I = ITEMS[id]; return I.mp ? 'mana' : I.dmg ? 'dano' : 'vida'; };
  const so = (lista, t) => lista.filter(id => tipo(id) === t);
  Object.defineProperty(SHOPS, 'brann', { configurable: true, enumerable: true, get: () => estoque(11, 7, b => so(b.u, 'dano')) });            // armas: artefatos de dano
  Object.defineProperty(SHOPS, 'gunnar', { configurable: true, enumerable: true, get: () => estoque(13, 7, b => so(b.u, 'vida')) });           // armaduras: artefatos de vida
  Object.defineProperty(SHOPS, 'ysabel', { configurable: true, enumerable: true, get: () => estoque(17, 7, b => so(b.u, 'mana')) });           // arcanista: artefatos de mana
  Object.defineProperty(SHOPS, 'mirabel', { configurable: true, enumerable: true, get: () => estoque(29, 7, (b, i) => i >= 13 ? b.r.concat(b.rare.slice(3, 5)) : []) });   // antiquária: raros e épicos 40–57
  SHOPS.fenwick = [['pocao', 30], ['pocao2', 120], ['mana1', 30], ['mana2', 120], ['pocao3', 400], ['mana3', 400]];
  SHOPS.tome = [['pao', 5], ['queijo', 30], ['peixe', 70], ['carne', 140], ['torta', 220], ['pao_mel', 260], ['banquete', 900], ['agua', 5], ['leite', 30], ['suco', 70], ['cha', 140], ['agua2', 220]];
  SHOPS.lina = [['bolsa8', 450], ['bolsa10', 1100], ['bolsa12', 2600], ['bolsa14', 6000]];
  // Botica da Irmã Elena: poções maiores, superiores e supremas
  SHOPS.elena = [['pocao3', 400], ['mana3', 400], ['pocao4', 900], ['mana4', 900], ['pocao5', 1800], ['mana5', 1800], ['elixir_lunar', 1200], ['bolsa8', 450]];
  // Joalheiro: artefatos raros (azuis) do nível 20 ao 57, e às vezes uma peça épica (roxa) — só na capital
  Object.defineProperty(SHOPS, 'valerian', { configurable: true, enumerable: true, get: () => estoque(23, 7, (b, i) => i >= 6 && i <= 12 ? b.r : []) });   // joalheiro: raros 20–39
  NPCS.gunnar = { n: 'Gunnar', t: 'Armeiro da Guarda', row: 2, hi: 'Proteção primeiro, glória depois. Peças que seguram o golpe — vida e couro grosso.', shop: 'gunnar', icone: '🛡️' };
  NPCS.ysabel = { n: 'Mestra Ysabel', t: 'Arcanista', row: 22, hi: 'Mana é paciência guardada num cristal. Quer um pouco da minha?', shop: 'ysabel', icone: '🔮' };
  NPCS.mirabel = { n: 'Lady Mirabel', t: 'Antiquária', row: 16, hi: 'Relíquias raras para veteranos. Nada aqui é para iniciantes, meu bem.', shop: 'mirabel', icone: '💎' };
  NPCS.fenwick = { n: 'Fenwick', t: 'Boticário', row: 3, hi: 'Poções para o dia a dia! As fortes de verdade só a Irmã Elena faz.', shop: 'fenwick', icone: '🧪' };
  NPCS.tome = { n: 'Tomé', t: 'Padeiro', row: 1, hi: 'Pão quente, torta de maçã e banquete para quem vai longe!', shop: 'tome', icone: '🍞' };
  NPCS.lina = { n: 'Lina', t: 'Costureira', row: 9, hi: 'Bolsa pequena é aventura curta. Vamos aumentar essa mochila?', shop: 'lina', icone: '👜' };
  Object.assign(NPCS.brann, { icone: '⚔️', t: 'Ferreiro Real', hi: 'Armas de verdade, para quem bate forte. Artefatos de dano, peças novas a cada meia hora.' });
  Object.assign(NPCS.elena, { icone: '🧪' }); Object.assign(NPCS.hilda, { icone: '🍺' }); Object.assign(NPCS.rolan, { icone: '🐴' });
  NPCS.valerian = { n: 'Mestre Valerian', t: 'Joalheiro da Coroa', row: 15, hi: 'Peças raras para quem já provou o seu valor (nível 20 a 39). As mais antigas ficam com a Lady Mirabel.', shop: 'valerian', icone: '💍' };
})();

window.VIDA_TALK = {
  // o que cada barraca grita para quem passa
  grito: {
    frutas: ['Maçãs de Ribeira, docinhas!', 'Peras maduras! Leva três, paga duas!', 'Uvas do vale, fresquinhas!'],
    peixe: ['Peixe do Rio Prata, pescado hoje!', 'Truta! Truta fresca!', 'Olha o salmão, freguesa!'],
    tecidos: ['Seda de Sahrim! Linho de Aldren!', 'Tecido para capa de herói!', 'Veludo azul, cor da Coroa!'],
    especiarias: ['Pimenta do deserto! Canela! Cravo!', 'Tempero que esquenta até a alma!', 'Açafrão verdadeiro, nada de falso!'],
    joias: ['Anéis de prata! Colares de pedra-lua!', 'Brincos para a dama, broche para o cavalheiro!', 'Ouro de verdade, pode morder!'],
    pao: ['Pão quentinho saindo do forno!', 'Broa de milho! Pão de mel!', 'Olha o bolo de nozes!'],
    flores: ['Rosas para quem você ama!', 'Lírios brancos do jardim real!', 'Flores frescas, alegram a casa!'],
    tapetes: ['Tapetes do oásis, tecidos à mão!', 'Um tapete desses dura cem anos!', 'Cores que não desbotam!'],
    ervas: ['Ervas para chá e para dor!', 'Folha-de-prata, cura resfriado!', 'Raiz-forte! Hortelã! Camomila!'],
    queijos: ['Queijo curado das montanhas!', 'Prove antes de levar!', 'Manteiga fresca, freguês!'],
    ceramica: ['Potes, jarros e canecas!', 'Barro do rio, queimado no forno!', 'Caneca para a taverna, só uma prata!'],
    brinquedos: ['Espadinhas de madeira para os pequenos!', 'Grifo de pano! Cavalinho de pau!', 'Pião que gira até amanhã!'],
  },
  // fregueses negociando com o vendedor (freguês, vendedor, freguês, vendedor...)
  negocio: [
    ['Quanto custa esse aqui?', 'Para você, cinco pratas.', 'Cinco?! Dou três.', 'Quatro, e não se fala mais nisso.'],
    ['Está fresco mesmo?', 'Chegou hoje de manhã, juro pela Coroa!', 'Então me vê dois.'],
    ['Ontem estava mais barato...', 'Ontem não tinha dragão rondando as estradas.', 'Hmpf. Está bem, eu levo.'],
    ['Faz um desconto pra freguesa antiga?', 'Para a senhora, sempre! Uma prata a menos.', 'Que os deuses te abençoem!'],
    ['Isso é ouro de verdade?', 'Pode morder, senhor.', '...Tá, parece ouro.'],
    ['Tem troco para uma moeda de ouro?', 'Moeda de ouro? Vou ter que buscar lá dentro!', 'Eu espero.'],
    ['Me vê meia dúzia.', 'Meia dúzia saindo! Mais alguma coisa?', 'Só isso, obrigado.'],
    ['O vizinho ali vende mais barato.', 'Mas o meu é melhor, freguês. Prove!', '...Hum. É melhor mesmo.'],
  ],
  // pares conversando pela cidade (um, outro, um, outro...)
  conversa: [
    ['Ouviu falar do herói que chegou ontem?', 'Dizem que enfrentou um lobo do tamanho de um cavalo!', 'Exagero... ou não.'],
    ['O rei não sai mais do castelo.', 'Dizem que o Conselheiro Maelor manda em tudo agora.', 'Fala baixo! Os guardas escutam.'],
    ['Viu a sombra no céu semana passada?', 'Era uma nuvem.', 'Nuvem não tem asa.'],
    ['O preço do pão subiu de novo.', 'Culpa dos bandidos na estrada da pradaria.', 'Tomara que alguém dê um jeito neles.'],
    ['Vai na Taverna do Javali hoje?', 'Só se a Hilda fizer aquele ensopado.', 'Ela sempre faz às sextas!'],
    ['Meu filho quer entrar para a guarda.', 'A Capitã Mirena é dura, mas é justa.', 'É disso que ele precisa.'],
    ['A torre do Círculo Arcano brilhou a noite toda.', 'Esses magos não dormem nunca.', 'Nem deixam a gente dormir.'],
    ['O Rio Prata subiu com a chuva.', 'Ainda bem que as pontes são de pedra.', 'As de madeira o rio já levou.'],
    ['Comprei um anel do Mestre Valerian!', 'Quanto pagou?', 'Não quero falar sobre isso.'],
    ['Os elfos mandaram uma comitiva ao rei.', 'Elfos? Aqui na capital?', 'Tempos estranhos, amigo.'],
    ['Bonita a fonte hoje, não?', 'Limparam por causa da visita do embaixador.', 'Devia ter embaixador toda semana.'],
    ['Dizem que tem um dragão dormindo nos picos.', 'Dragão é história de ninar.', 'Foi o que o Maelor disse também...'],
  ],
  // quando o herói toca num vendedor de barraca ou num morador parado
  voceVend: ['Só olhando? Fique à vontade!', 'Para você, preço de herói!', 'Volte quando tiver mais moedas, aventureiro!', 'Hoje não tenho nada para heróis... só para a barriga!'],
  voceCid: ['Bem-vindo à capital, aventureiro!', 'Já viu o castelo? É lindo de perto.', 'Cuidado com os batedores de carteira no mercado.', 'A Catedral da Luz fica no noroeste.', 'Os melhores equipamentos de Aldren estão aqui na capital.'],
};

// cachorros e gatos da capital (img/pet_*.png, feitos pelo gpt/bichos.py)
window.PETS = ['cao1', 'cao2', 'cao3', 'cao4', 'gato1', 'gato2', 'gato3', 'gato4'];

// ------------------------------------------------------------------ Guerreiro Gor (orc vermelho): talentos com os mesmos efeitos do paladino, nomes dos Gor
window.TALENTS_ORC = {
  sangue: { n: 'Sangue', c: '#d8263a', list: [
    { id: 'pele',     n: 'Couro Grosso',        t: 0, max: 5, d: r => `+${4 * r}% de vida máxima`, ic: 'vigor' },
    { id: 'bastiao',  n: 'Pele de Pedra',       t: 0, max: 3, d: r => `-${2 * r}% de dano recebido`, ic: 'resistencia' },
    { id: 'muralha',  n: 'Sede de Sangue',      t: 1, max: 2, d: r => `O Golpe Sedento cura +${5 * r}% da vida`, ic: 'bencao' },
    { id: 'resel',    n: 'Resistência Elemental', t: 1, max: 3, d: r => `+${10 * r}% de resistência a Fogo, Água, Veneno e Raio`, ic: 'elemental' },
    { id: 'folego',   n: 'Fôlego de Guerra',    t: 2, max: 3, d: r => `Regenera ${2 * r}% da vida por segundo fora de combate a mais`, ic: 'vigor' },
    { id: 'egide',    n: 'Fúria Ancestral',     t: 3, max: 1, d: r => `O Golpe Sedento cura +20% da vida`, ic: 'bencao' },
  ] },
  furia: { n: 'Fúria', c: '#ff8a2a', list: [
    { id: 'braco',    n: 'Braço de Gor',        t: 0, max: 5, d: r => `+${3 * r}% de dano`, ic: 'poder' },
    { id: 'certeiro', n: 'Olho de Caçador',     t: 0, max: 5, d: r => `+${2 * r}% de chance de crítico`, ic: 'critico' },
    { id: 'impeto',   n: 'Investida',           t: 1, max: 3, d: r => `+${4 * r}% de velocidade de movimento`, ic: 'velocidade' },
    { id: 'furia',    n: 'Sangue Quente',       t: 1, max: 2, d: r => `Críticos causam +${25 * r}% de dano`, ic: 'critico' },
    { id: 'pesado',   n: 'Pisão Pesado',        t: 2, max: 3, d: r => `+${10 * r}% de dano do Pisão e do Golpe Sedento`, ic: 'martelo_luz' },
    { id: 'julgamento', n: 'Grito de Guerra',   t: 3, max: 1, d: r => `Ataques básicos têm 15% de chance de um golpe extra (+60% de dano)`, ic: 'golpe' },
  ] },
  ancestrais: { n: 'Ancestrais', c: '#c8a070', list: [
    { id: 'devocao',  n: 'Espírito Ancestral',  t: 0, max: 5, d: r => `+${5 * r}% de mana máxima`, ic: 'sabedoria' },
    { id: 'luz',      n: 'Força dos Antigos',   t: 0, max: 3, d: r => `+${6 * r}% de poder de habilidade`, ic: 'bencao' },
    { id: 'meditacao',n: 'Tambores',            t: 1, max: 3, d: r => `+${20 * r}% de regeneração de mana`, ic: 'sabedoria' },
    { id: 'ampla',    n: 'Terremoto',           t: 1, max: 2, d: r => `Pisão Gor ${15 * r}% maior`, ic: 'terra_santa' },
    { id: 'rapida',   n: 'Sem Descanso',        t: 2, max: 3, d: r => `-${8 * r}% de recarga das habilidades`, ic: 'velocidade' },
    { id: 'graca',    n: 'Honra do Clã',        t: 3, max: 1, d: r => `Habilidades custam 25% menos mana`, ic: 'bencao' },
  ] },
};

// ------------------------------------------------------------------ tigres-dente-de-sabre élficos (montarias de Folháurea; sprite provisório = pantera repintada)
Object.assign(ITEMS, {
  redea_tigre_cinza:   { n: 'Rédeas do Sabre Cinzento', ic: 'redea_tigre_cinza', type: 'mount', mt: 5, spd: .8, stack: 1, sell: 2000, q: 'u', req: 10, soul: 1, desc: 'Invoca um tigre-dente-de-sabre cinzento, criado pelos elfos de Folháurea. Velocidade +80%.' },
  redea_tigre_dourado: { n: 'Rédeas do Sabre Dourado', ic: 'redea_tigre_dourado', type: 'mount', mt: 7, spd: .8, stack: 1, sell: 2000, q: 'u', req: 10, soul: 1, desc: 'Invoca um tigre-dente-de-sabre de pelo dourado. Velocidade +80%.' },
  redea_tigre_negro:   { n: 'Rédeas do Sabre da Noite', ic: 'redea_tigre_negro', type: 'mount', mt: 6, spd: .95, stack: 1, sell: 5000, q: 'r', req: 20, soul: 1, desc: 'Invoca um tigre-dente-de-sabre negro, caçador da noite élfica. Velocidade +95%.' },
  redea_tigre_neve:    { n: 'Rédeas do Sabre das Neves', ic: 'redea_tigre_neve', type: 'mount', mt: 4, spd: 1.3, stack: 1, sell: 15000, q: 'e', req: 30, soul: 1, desc: 'O sabre branco dos guardiões de Folháurea, de sela vinho e folhas de ouro. Velocidade +130%.' },
});
SHOPS.sylvara = [['redea_tigre_cinza', 8000], ['redea_tigre_dourado', 8000], ['redea_tigre_negro', 25000], ['redea_tigre_neve', 80000]];
NPCS.sylvara = { n: 'Sylvara', t: 'Domadora de Sabres', row: 21, hi: 'Os sabres escolhem o cavaleiro, não o contrário. Vamos ver se algum deles gosta de você.', shop: 'sylvara', icone: '🐯' };

// aparência dos vendedores novos (usam sprites de NPCs que já existem)
Object.assign(window.NPC_IDS_EXTRA = window.NPC_IDS_EXTRA || {}, { valerian: 'nilo', gunnar: 'gd_h1', ysabel: 'nyssa', mirabel: 'cid_d2', fenwick: 'cassiano', tome: 'bento', lina: 'cid_h6', sylvara: 'tarel' });
