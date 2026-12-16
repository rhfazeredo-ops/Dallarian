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
  window.SHOP_TROCA = { brann: 1, valerian: 1 };
  window.shopTrocaMin = () => Math.ceil((MEIA_HORA - Date.now() % MEIA_HORA) / 60000);
  Object.defineProperty(SHOPS, 'brann', { configurable: true, enumerable: true, get: () => estoque(11, 8, b => b.u).concat([['bolsa8', 450]]) });
  // Botica da Irmã Elena: poções maiores, superiores e supremas
  SHOPS.elena = [['pocao3', 400], ['mana3', 400], ['pocao4', 900], ['mana4', 900], ['pocao5', 1800], ['mana5', 1800], ['elixir_lunar', 1200], ['bolsa8', 450]];
  // Joalheiro: artefatos raros (azuis) do nível 20 ao 57, e às vezes uma peça épica (roxa) — só na capital
  Object.defineProperty(SHOPS, 'valerian', { configurable: true, enumerable: true, get: () => estoque(23, 7, (b, i) => i >= 6 ? b.r.concat(Math.floor(Date.now() / MEIA_HORA) % 3 === i % 3 ? b.rare.slice(3, 4) : []) : []) });
  NPCS.valerian = { n: 'Mestre Valerian', t: 'Joalheiro da Coroa', row: 15, hi: 'Só o melhor de Aldren passa por esta porta. Peças raras, para quem já provou o seu valor.', shop: 'valerian' };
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
