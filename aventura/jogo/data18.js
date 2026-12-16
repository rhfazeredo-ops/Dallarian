// =====================================================================  DALLARIAN — Cidade Real de Aldren (a capital, dez/2026)
// Na capital se compra o que é de nível alto; nas vilas, o de nível baixo. A cidade é viva: vendedores de barraca que só
// conversam (gritam a mercadoria e negociam com fregueses), pares conversando, moradores andando de um bairro ao outro e guardas.
(function () {
  const bandas = q => (window.ART_BANDS || []).map((b, i) => [i, b]).filter(([i]) => i >= 3);
  // Forja Real (Brann): artefatos incomuns do nível 11 ao 57
  SHOPS.brann = bandas().filter(([i]) => i % 2 === 1).map(([i, b]) => [b.u[0], 0]).concat([['bolsa8', 450]]);
  // Botica da Irmã Elena: poções maiores, superiores e supremas
  SHOPS.elena = [['pocao3', 400], ['mana3', 400], ['pocao4', 900], ['mana4', 900], ['pocao5', 1800], ['mana5', 1800], ['elixir_lunar', 1200], ['bolsa8', 450]];
  // Joalheiro da Coroa: artefatos raros (azuis) do nível 20 ao 57 — só na capital
  SHOPS.valerian = bandas().filter(([i]) => i >= 6 && i % 2 === 0).map(([i, b]) => [b.r[0], 0]).concat(bandas().filter(([i]) => i >= 7 && i % 2 === 1).map(([i, b]) => [b.r[1], 0]));
  SHOPS.valerian.sort((a, b) => ITEMS[a[0]].req - ITEMS[b[0]].req);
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
