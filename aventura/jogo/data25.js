// =====================================================================  DALLARIAN — missões pessoais dos heróis + história de cada um (dez/2026)
// Cada herói tem 5 missões só dele (q.cls), dadas por um NPC da MESMA RAÇA (regra do dono), nos níveis 10, 15, 20, 25 e 30.
// conv = conversas em balões (função conversa() no game.js). Cada fala: [quem, texto]. 'H' = o herói; '' = narração.
//   ini: ao abrir a missão · fim: ao entregar · perto: ao chegar perto do mob k · pega: ao pegar o item · vig / vigFim: começo e fim da vigília
//   escIni / escMeio / escFim: escolta · cai: depois de derrotar o chefe (antes da escolha)
// gritos: [fração da vida, fala] do chefe durante a luta · luta: { escolha } decidida na hora, perto do chefe caído
window.FALANTES = {
  teodora: ['Teodora', 'teodora'], livia: ['Lívia', 'livia'], anselmo: ['Mestre Anselmo', 'anselmo'], anselmo2: ['Mestre Anselmo', 'anselmo_caido'],
  tome: ['Espírito de Tomé', 'tome'], beatriz: ['Espírito de Beatriz', 'beatriz'], caio: ['Espírito de Caio', 'caio'], corvo: ['Capitão Bruno Corvo', 'corvo'],
};
{
  const B = (base, o) => Object.assign({}, MOBS[base], { boss: 0, rare: 0, world: 0, lv: undefined, epic: [], loot: [], resp: 60 }, o);
  Object.assign(MOBS, {
    pd_corvo: B('bd_capitao', { n: 'Capitão Bruno Corvo', lv: 10, boss: 1, hpM: 5, dmgM: 1.35, aggro: 150, lugar: 'Desfiladeiro Seco' }),
    pd_besteiro: B('bd_besteiro', { n: 'Bandido do Corvo', aggro: 150 }),
    pd_cultista: B('hs_cultista', { n: 'Caçador da Asa Negra' }),
    pd_iniciado: B('hs_iniciado', { n: 'Iniciado da Asa Negra' }),
    pd_anselmo: B('hs_guardiao_lanca', { n: 'Mestre Anselmo, o Leão Caído', img: 'mob_pd_anselmo', cell: 208, lv: 30, boss: 1, hpM: 11, dmgM: 1.6, spd: 50, esc: 1, r: 26, range: 62, aggro: 210, bipede: true, lugar: 'Caldeira de Brasa' }),
  });
  window.BOSS_SK_EXTRA = window.BOSS_SK_EXTRA || {};
  Object.assign(BOSS_SK_EXTRA, { pd_corvo: [['investida', 'Carga do Corvo'], ['cone', 'Corte Traiçoeiro']],
    pd_anselmo: [['pulo', 'Martelo do Leão'], ['cone', 'Rugido de Brasa'], ['investida', 'Carga do Mestre'], ['chuva', 'Chuva de Cinzas']] });
  if (typeof MOB_ELEM !== 'undefined') MOB_ELEM.pd_anselmo = 'fogo';
  Object.assign(ITEMS, {
    pd_medalhao: { n: 'Medalhão do Leão de Prata', ic: 'pd_medalhao', type: 'quest', q: 'r', desc: 'Atrás, um nome gravado: Anselmo.' },
    pd_carta: { n: 'Carta Queimada', ic: 'pd_carta', type: 'nota', q: 'u', soul: 1, txt: "Anselmo, abra o portão e a Asa poupará Aldren por dez anos. Trinta vidas por um reino. Você sabe fazer contas. — M." },
  });
  NPCS.teodora_pd = { n: 'Teodora', t: 'Antiga cozinheira da Ordem do Leão', hi: 'Tem pão quente e conselho de graça. O pão é melhor.', sprite: 'hilda' };
  NPCS.livia_pd = { n: 'Lívia', t: 'Colhedora de ervas', hi: '', sprite: 'elena' };
  window.NPC_IDS_EXTRA = window.NPC_IDS_EXTRA || {}; NPC_IDS_EXTRA.teodora_pd = 'hilda'; NPC_IDS_EXTRA.livia_pd = 'elena';
  for (const [id, n] of [['tome', 'Irmão Tomé'], ['beatriz', 'Irmã Beatriz'], ['caio', 'Irmão Caio']]) { NPCS['ali_esp_' + id] = { n, t: 'Espírito da Ordem do Leão', hi: '', sprite: 'hilda' }; NPC_IDS_EXTRA['ali_esp_' + id] = 'hilda'; }
  window.ESCONDIDOS.push({ id: 'teodora_pd', region: 'aldeia', x: 2180, y: 1640 });
}
// cenário: [região, peça, x, y (centro, px do mapa), colisões [[dx, dy, raio]...]] — o Mosteiro do Leão (Charco) e o sino (Cume)
window.PD_POS = { mosteiro: [2310, 1515], sino: [2000, 1790] };
window.PD_CENA = () => { const [mx, my] = PD_POS.mosteiro, [sx, sy] = PD_POS.sino, L = [], par = (n, dx, dy, c, o) => L.push(['charco', n, mx + dx, my + dy, c, o]);
  const reta = [[-66, 0, 20], [-33, 0, 20], [0, 0, 20], [33, 0, 20], [66, 0, 20]], emPe = reta.map(([a, b, r]) => [b, a, r]);
  par('portao', 0, -160, [[-62, -30, 18], [62, -30, 18], [-38, 0, 8], [38, 0, 8], [-38, 28, 8], [38, 28, 8]]);   // portão ao norte, virado para a estrada
  for (const s of [-1, 1]) { par('parede', s * 158, -190, reta); par('parede', s * 238, -105, emPe, 1); par('parede', s * 238, 65, emPe, 1); par('parede', s * 160, 190, reta); }
  par('parede', 0, 190, reta);
  par('camas', -165, -70, [[-28, 0, 26], [28, 0, 26]]); par('camas', -165, 50, [[-28, 0, 26], [28, 0, 26]]);
  for (let i = 0; i < 8; i++) par('tumulo', -42 + (i % 4) * 64, 30 + Math.floor(i / 4) * 96, [[0, -14, 16], [0, 14, 16]]);
  par('armario', 162, -95, [[-26, -14, 22], [26, -14, 22]]);
  L.push(['cume', 'sino', sx, sy, [[-34, -22, 14], [34, -22, 14], [0, 0, 18]]]); return L; };
{
  const [mx, my] = PD_POS.mosteiro, s = PD_POS.sino;
  const Q = (cls, i, o) => QUESTS.push(Object.assign({ id: `pd_${cls}_${i}`, cls, esp: 'pessoal', lvFixo: 1, req: i > 1 ? `pd_${cls}_${i - 1}` : undefined }, o));
  const T = 'teodora_pd';
  Q('paladino', 1, { giver: T, lv: 10, req: 'hs_10', av: 'desfiladeiro', t: 'O Medalhão', txt: 'O capitão bandido do Desfiladeiro Seco usa um leão de prata no pescoço. Recupere o medalhão da Ordem.',
    end: 'O medalhão é do mestre Anselmo. Mas Teodora confessa: o corpo dele nunca foi encontrado.', obj: { type: 'loot', item: 'pd_medalhao', mob: 'pd_corvo', n: 1, chance: 1 }, spawns: [['pd_corvo', 1, [.62, .36]], ['pd_besteiro', 3, [.62, .36]]],
    conv: { ini: [['teodora', 'Você emagreceu. Senta. Não, primeiro me escuta, depois come.'], ['H', 'Teodora. O que aconteceu?'], ['teodora', 'Um mascate passou aqui contando de um capitão bandido no Desfiladeiro Seco. Ele usa no pescoço um leão de prata.'], ['H', 'Só trinta pessoas tiveram esse leão. E eu enterrei a Ordem com as minhas próprias mãos.'], ['teodora', 'Nós enterramos, menino. Vai buscar o que é nosso.']],
      perto: ['pd_corvo', [['corvo', 'Bonito, não é? Ganhei de um encapuzado, em troca de um serviço.'], ['H', 'Esse leão pertence a um morto. Tire do pescoço.'], ['corvo', 'Vem tirar.']]],
      pega: [['', 'O medalhão ainda está quente da mão dele.'], ['H', 'Tem um nome gravado atrás. "Anselmo." ... Mestre.']],
      fim: [['teodora', 'O medalhão do Anselmo. Ele não tirava isso nem para tomar banho.'], ['H', 'Então o culto roubou do corpo dele. Os encapuzados estavam lá naquela noite.'], ['teodora', 'Dallarian... eu nunca achei o corpo do Anselmo. Nunca tive coragem de te contar.'], ['H', 'O fogo não deixa tudo para trás. Foi isso. Só pode ter sido isso.']] } });
  Q('paladino', 2, { giver: T, lv: 15, av: 'charco', t: 'Vinte e Oito Túmulos', txt: 'Volte às ruínas do Mosteiro do Leão, no Charco das Brumas, e olhe tudo de novo.',
    end: 'O portão foi aberto por dentro, e o quarto do mestre está vazio. A capinha azul é da menina que bateu no portão naquela noite. É preciso encontrá-la.',
    obj: { type: 'inspect', verbo: 'Examinar', ic: '🔍', rot: 'Lugares examinados', tit: 'Mosteiro do Leão', cor: '#8cb8ff', n: 4, pts: [
      [mx, my - 108, [['', 'O portão. A tranca está inteira. Ninguém arrombou.'], ['H', 'Foi aberta por dentro.']]],
      [mx - 92, my - 10, [['', 'O dormitório. Vinte e oito camas queimadas, e os ferrolhos passados pelo lado de fora.'], ['H', 'Trancaram eles aqui. Nem tiveram chance de lutar.']]],
      [mx + 54, my - 26, [['', 'Os túmulos. Vinte e oito pedras cobertas de musgo.'], ['H', 'Tomé. Beatriz. Caio. Eu ainda sei todos os nomes.']]],
      [mx + 160, my - 28, [['', 'O quarto do mestre. O armário está vazio e não há sinal de fogo. No chão, uma capa azul de criança.'], ['H', 'Ele fez as malas.']]]] },
    conv: { ini: [['teodora', 'Não dormi. Fiquei contando. Éramos trinta na Ordem. Enterramos vinte e oito.'], ['H', 'Eu sou o vinte e nove.'], ['teodora', 'E o Anselmo é o trinta. Volta lá, menino. Olha de novo, agora com olhos de homem.'], ['H', 'Jurei que nunca mais pisaria naquele lugar.'], ['teodora', 'Você jura demais. Vai.']],
      fim: [['H', 'O portão foi aberto por dentro. O quarto dele está vazio.'], ['teodora', 'Deve haver outra explicação.'], ['H', 'Também procurei uma. O caminho inteiro de volta.'], ['teodora', 'E a capinha azul?'], ['H', 'Da menina que bateu no portão naquela noite. Estava guardada no quarto dele. Preciso encontrá-la.']] } });
  Q('paladino', 3, { giver: T, lv: 20, av: 'mata', t: 'A Menina do Portão', txt: 'Lívia, a menina daquela noite, colhe ervas na Mata Sombria. Os encapuzados também a procuram. Leve-a em segurança.',
    end: 'Foi o próprio Anselmo quem mandou Lívia bater no portão e chamar o mais novo. Ele sabia que Dallarian sairia. Ele queria que saísse.',
    obj: { type: 'escort', npc: 'livia_pd', de: [.44, .52], para: [.68, .36], emb: [['pd_cultista', 3], ['pd_iniciado', 3]], n: 1 },
    conv: { ini: [['teodora', 'Achei a menina. Lívia. Já é moça feita e colhe ervas na Mata Sombria.'], ['H', 'Ela tinha sete anos. Carreguei ela no colo até o amanhecer.'], ['teodora', 'Tem gente de capuz perguntando por ela também. Corre.']],
      escIni: [['livia', 'Fique longe! Eu tenho uma faca!'], ['H', 'Você segura ela do mesmo jeito que segurava a minha mão. Com força demais.'], ['livia', '... O moço do leão. Você voltou.'], ['H', 'Fique atrás de mim. Ninguém encosta em você. Tem a minha palavra.']],
      escMeio: [['livia', 'Todo ano eu acendo uma vela para você.'], ['H', 'Acenda para os outros. Eles é que precisavam de mim.'], ['livia', 'Eu também precisava.']],
      escFim: [['livia', 'Preciso te contar uma coisa. Naquela noite, não fui eu que tive a ideia de bater no portão.'], ['H', 'Quem foi?'], ['livia', 'Um velho de barba branca, com um leão no peito. Ele disse: "Peça ajuda ao mais novo. Só ele vai desobedecer." Depois pegou a minha capinha e me mandou correr.'], ['H', 'Ele sabia que eu sairia. Ele queria que eu saísse.']],
      fim: [['teodora', 'Então ele salvou você.'], ['H', 'E matou todos os outros. Não me peça para agradecer.'], ['teodora', 'Não peço. Peço que pare de se culpar. Dez anos, menino. Já chega.'], ['H', 'Ainda não sei como se faz isso.']] } });
  Q('paladino', 4, { giver: T, lv: 25, req2: 'hs_19', av: 'cume', t: 'O Sino do Leão', txt: 'Os monges do Cume dos Ventos guardaram o sino da capela. Toque o sino e defenda-o até que os irmãos respondam.',
    end: 'A carta tem a assinatura do Maelor: dez anos de paz em troca da Ordem. E Anselmo aceitou. Ele está na Caldeira de Brasa.', aliados: ['esp_tome', 'esp_beatriz', 'esp_caio'], aliSe: 'vigilia',
    obj: { type: 'hold', pt: [s[0], s[1] + 70], seg: 45, ks: ['pd_cultista', 'hs_sacerdote', 'pd_iniciado'], fim: 'O sino para de tocar. Os cultistas fogem.', n: 1 },
    conv: { ini: [['teodora', 'Lembra do sino pequeno da capela? Os monges do Cume dos Ventos guardaram ele depois do incêndio.'], ['H', 'O sino que chamava a Ordem.'], ['teodora', 'A Beatriz dizia que ele chama os nossos, vivos ou mortos. Se alguém viu para onde o Anselmo foi, são eles.'], ['H', 'E se eles não quiserem me ver?'], ['teodora', 'Aí você pede desculpa, come o pão que eu embrulhei e volta para casa.']],
      vig: [['', 'Você puxa a corda. O som é pequeno, mas a montanha inteira escuta.'], ['H', 'Irmãos. Sou eu. Cheguei atrasado.']],
      vigFim: [['H', 'Eu devia ter ficado com vocês.'], ['beatriz', 'Para ser o vinte e nove? Uma menina está viva porque você saiu por aquele portão.'], ['H', 'Vocês me perdoam?'], ['tome', 'Nunca houve o que perdoar, cabeça-dura.'], ['beatriz', 'O Anselmo foi para o fogo, na Caldeira de Brasa. Leve a nossa luz. E leve isto, que ele deixou cair ao fugir.'], ['', 'Carta queimada: "Anselmo, abra o portão e a Asa poupará Aldren por dez anos. Trinta vidas por um reino. Você sabe fazer contas. — M."']],
      fim: [['H', 'Foi o Maelor. Ele ofereceu dez anos de paz em troca da Ordem, e o mestre aceitou.'], ['teodora', 'Eu fazia o chá dele todas as noites. Todas as noites.'], ['H', 'Os dez anos acabaram. Vou buscá-lo.']] }, daFim: 'pd_carta' });
  Q('paladino', 5, { giver: T, lv: 30, av: 'caldeira', t: 'O Leão Caído', txt: 'Mestre Anselmo se esconde na Caldeira de Brasa. Enfrente o homem que abriu o portão.',
    end: 'A Ordem do Leão tinha trinta. Hoje tem um. Amanhã, quem sabe, dois. Você recebe o título "Último Leão". A skin exclusiva chega em breve.', aliados: ['esp_tome', 'esp_beatriz', 'esp_caio'], aliSe: 'furia', tira: ['pd_carta'],
    obj: { type: 'kill', mob: 'pd_anselmo', n: 1 }, spawns: [['pd_anselmo', 1, [.68, .46]]],
    gritos: [[.66, 'Fui eu que te ensinei esse golpe!'], [.33, 'Acabe logo com isto... por favor.']],
    luta: { escolha: [['Entregar à justiça', [['H', 'Você vai viver. E vai dizer o nome dos vinte e oito, em voz alta, diante do rei.'], ['', 'Anselmo confessou na Cidade Real e leu os vinte e oito nomes sem levantar os olhos. Hoje ele varre o mosteiro em ruínas. Toda semana, alguém deixa flores nos túmulos. Dallarian nunca perguntou se é ele.']]],
      ['Deixá-lo com os irmãos', [['H', 'Não cabe a mim julgar. Cabe a eles.'], ['', 'O sino tocou sem ninguém encostar nele. Anselmo fechou os olhos e chamou cada irmão pelo nome. Quando a luz sumiu, só restava o leão de prata no chão. Agora são vinte e nove túmulos.']]]] },
    conv: { ini: [['teodora', 'Costurei o leão de volta na sua capa. Ficou torto.'], ['H', 'Ficou perfeito.'], ['teodora', 'Não vou te dizer o que fazer com ele. Só volte. Eu já enterrei gente demais.'], ['H', 'Eu volto. E essa promessa eu cumpro.']],
      perto: ['pd_anselmo', [['anselmo', 'Você demorou, Dallarian. Contei cada dia destes dez anos.'], ['H', 'Eu também. Achando que a culpa era minha.'], ['anselmo', 'Eram trinta vidas ou um reino inteiro. Eu fiz as contas. Você teria feito as mesmas.'], ['H', 'Não. Eu teria acordado os trinta, e nós teríamos lutado.'], ['anselmo', 'Tirei você de lá porque era como um filho para mim.'], ['H', 'Os outros vinte e oito também eram seus filhos. Levante o martelo, mestre.']]],
      cai: [['anselmo2', 'Estou cansado, filho. Faça o que veio fazer.']],
      fim: [['teodora', 'Você voltou.'], ['H', 'Eu prometi.'], ['teodora', 'E agora, menino?'], ['H', 'A Ordem do Leão tinha trinta. Hoje tem um. Amanhã, quem sabe, dois.'], ['teodora', 'Dois, não. Três. Alguém tem que cozinhar.']] } });
  (window.CONQ_EXTRA = window.CONQ_EXTRA || []).push({ id: 'pd_paladino', n: 'A Ordem do Leão', d: 'Complete as missões pessoais do Dallarian.', tit: 'Último Leão', q: 'pd_paladino_5', cls: 'paladino' });
}
// ------------------------------------------------------------------ a história de cada herói (botão "História" na tela de criar herói)
window.HISTORIAS = {
  paladino: ['Era o mais novo da Ordem do Leão. O culto do dragão a destruiu na única noite em que ele desobedeceu e saiu para salvar uma família.', 'Bravo, altivo e compassivo. Promete demais e carrega culpa.'],
  maga: ['Queimou a própria casa sem querer quando criança, e a vila inteira a expulsou.', 'Sarcástica e impaciente. Defende qualquer um que seja rejeitado.'],
  arqueiro: ['Era guardião do Bosque Dourado. Viu a sombra do dragão antes de todos, avisou, e ninguém acreditou. A irmã foi atrás dela e não voltou.', 'Calado e desconfiado, com humor seco. Confia mais em bicho do que em gente.'],
  arcano: ['Aluno brilhante, traduziu um texto antigo por pura vaidade. Era um ritual de despertar.', 'Arrogante, irônico e elegante. Esconde a culpa atrás do deboche.'],
  paladina: ['Filha de família nobre, largou um casamento arranjado para jurar a espada. A família a trata como morta.', 'Orgulhosa, disciplinada e competitiva. Não aceita ser protegida.'],
  sacerdotisa: ['Foi criada no templo como "a menina do milagre". Numa peste, não conseguiu salvar a própria mãe, e nunca contou que duvidou da luz.', 'Doce e paciente, mas firme. Todos esperam que seja perfeita, e isso a cansa.'],
  druida: ['Foi achada bebê dentro de uma árvore antiga, sem ninguém saber de onde veio. Ouve as plantas desde pequena.', 'Curiosa, gentil e meio avoada. Fica assustadora quando ferem a mata.'],
  orc: ['Recusou a ordem de matar prisioneiros humanos e foi exilado como covarde. O irmão tomou seu lugar de chefe.', 'Direto, orgulhoso e engraçado sem querer. Leva tudo ao pé da letra.'],
  xama: ['Filha da grande xamã de Rakk\'Gor, nasceu na noite em que um raio partiu a pedra do clã. Quando a mãe entrou na tempestade e não voltou, as vozes dos ancestrais se calaram para Kazhra. Ela nunca contou a ninguém: o clã ainda pede conselhos aos espíritos, e é ela quem inventa as respostas.', 'Confiante, provocadora e protetora. Fala alto para ninguém notar que tem medo do silêncio.'],
};
