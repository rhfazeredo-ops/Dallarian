// =====================================================================  DALLARIAN — missões especiais dos chefes (NPC escondido no mapa do chefe, ! e ? em vermelho)
{
  // onde cada NPC escondido fica (o jogo procura o chão livre mais perto desse ponto ao entrar no mapa)
  window.ESCONDIDOS = [
    { id: 'barto',   region: 'pradaria',       x: 560,  y: 2420 },
    { id: 'faelwen', region: 'bosque_dourado', x: 4300, y: 420 },
    { id: 'ilse',    region: 'ruinas',         x: 4300, y: 2450 },
    { id: 'durn',    region: 'cinzas',         x: 520,  y: 2400 },
    { id: 'zahir',   region: 'vidro',          x: 520,  y: 420 },
    { id: 'silas',   region: 'ossos',          x: 500,  y: 420 },
    { id: 'morwen',  region: 'abismo',         x: 520,  y: 2420 },
    { id: 'nema',    region: 'trono',          x: 520,  y: 2420 },
  ];
  Object.assign(NPCS, {
    barto:   { n: 'Ermitão Bartô', t: 'Caçador Aposentado', hi: 'Psiu! Fala baixo. Ele escuta tudo daqui... o Lobo Rei.' },
    faelwen: { n: 'Faelwen', t: 'Eremita do Bosque', race: 'sanvari', hi: 'Você me achou. Poucos acham. A Serpe também não gosta de visitas.' },
    ilse:    { n: 'Ilse', t: 'Arqueóloga Perdida', hi: 'Não pise nas runas! Eu passei três anos decifrando... e acordei o Golem Ancião.' },
    durn:    { n: 'Brasa-Velha Durn', t: 'Ferreiro Exilado', hi: 'Eu forjei o coração dele. Agora ele queima as montanhas. Me ajude a apagar esse erro.' },
    zahir:   { n: 'Zahir', t: 'Nômade das Dunas', hi: 'O vidro canta quando a Mãe-Duna se mexe. Hoje ele está cantando muito.' },
    silas:   { n: 'Silas', t: 'Coveiro do Vale', hi: 'Enterrei mil ossos neste vale. O Rei Vorath desenterrou todos.' },
    morwen:  { n: 'Morwen', t: 'Arcanista Caída', hi: 'Eu abri a fenda. Eu sei. Agora feche a boca dela por mim.' },
    nema:    { n: 'Nema', t: 'Vidente da Tempestade', hi: 'Eu vi o seu rosto num raio. Você é quem derruba o dragão.' },
  });
  const Q = (id, giver, lv, t, txt, mob, end, give) => ({ id, giver, lv, t, txt, obj: { type: 'kill', mob, n: 1 }, end, esp: true, give });
  QUESTS.push(
    Q('x1', 'barto', 4, 'Caçada ao Lobo Rei', 'O Lobo Rei comanda as alcateias da Pradaria do canto LESTE. Derrube-o e as fazendas respiram. (Missão especial: leve amigos se puder.)', 'lobo_rei', 'Hah! Eu sabia que esse dia chegava. Leve isto, caçador.', [['pocao', 5], ['bolsa6', 1]]),
    Q('x2', 'faelwen', 5, 'O Sono da Serpe', 'A Serpe Arcana Anciã dorme no canto SUDESTE do Bosque Dourado e bebe a mana das árvores. Faça ela dormir para sempre.', 'serpe_ancia', 'O bosque suspira aliviado. Que o sol te guarde.', [['pocao', 5], ['mana1', 5]]),
    Q('x3', 'ilse', 26, 'O Guardião de Velmor', 'O Golem Ancião protege o canto NOROESTE das Ruínas de Velmor. Derrube-o para que eu termine meu estudo.', 'golem_anciao', 'As runas se apagaram. Finalmente posso ler em paz!', [['pocao3', 4]]),
    Q('x4', 'durn', 32, 'O Coração de Brasa', 'Kragmor, o Colosso de Brasa, desperta nos Cumes de Cinza de tempos em tempos (CHEFE DE MUNDO). Junte um grupo e derrube-o.', 'kragmor', 'O fogo dele se apagou. O meu erro também. Obrigado.', [['pocao3', 6]]),
    Q('x5', 'zahir', 44, 'A Mãe-Duna', 'Sahrûn, a Mãe-Duna, emerge do Deserto de Vidro (CHEFE DE MUNDO). Quando ela aparecer, esteja pronto.', 'sahrun', 'As dunas silenciaram. Você é lenda entre os nômades agora.', [['pocao3', 8]]),
    Q('x6', 'silas', 54, 'A Coroa de Ossos', 'O Rei Vorath reina no canto SUDESTE do Vale dos Ossos. Devolva-o à terra.', 'rei_vorath', 'Finalmente posso enterrar alguém que fica enterrado.', [['pocao3', 8]]),
    Q('x7', 'morwen', 62, 'A Boca do Vazio', 'Nyxalra, a Devoradora do Vazio, sai da fenda do Abismo Arcano (CHEFE DE MUNDO). Feche a fenda derrotando-a.', 'nyxalra', 'A fenda fechou. Talvez eu possa voltar para casa.', [['pocao3', 10]]),
    Q('x8', 'nema', 60, 'O Dragão da Tempestade', 'Tyrvax, o Dragão da Tempestade, voa sobre o canto NORDESTE do Trono da Tempestade. Derrube o dragão.', 'tyrvax', 'O céu limpou. Eu vi isso num raio, sabia?', [['pocao3', 10]]),
  );
}
