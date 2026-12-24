// =====================================================================  Telas de fora do jogo: início, seleção de herói e criação por raça (dez/2026)
// O jogo é a pasta mundo40/ (2.5D). Cada herói tem o próprio save no aparelho; Dallarian usa a chave de sempre (pa40_save).
(() => {
  const box = document.getElementById('g'), T = document.createElement('div'); T.id = 't'; box.appendChild(T);
  const $ = s => T.querySelector(s), $$ = s => [...T.querySelectorAll(s)], U = 'img/ui/', E = 'img/tela/';
  const ler = (k, d) => { try { const v = localStorage.getItem(k); return v ? JSON.parse(v) : d; } catch (e) { return d; } };
  const por = (k, v) => { try { localStorage.setItem(k, v); } catch (e) {} }, tira = k => { try { localStorage.removeItem(k); } catch (e) {} };
  const LUGAR = {"picos":"Picos Gelados","floresta":"Floresta de Aldren","bosque":"Bosque Sombrio","cinzas":"Cumes de Cinza","pantano":"Pântano dos Lodosos","cidade":"Cidade Real de Aldren","pradaria":"Pradaria dos Lobos","savana":"Savana Dourada","ruinas":"Ruínas de Velmor","desfiladeiro":"Desfiladeiro Seco","porto":"Porto de Brumamar","costa":"Costa dos Naufrágios","selva":"Selva Esmeralda","mangue":"Mangue Assombrado","fungos":"Planície dos Fungos Gigantes","cristal":"Floresta de Cristal","amanhecer":"Porto do Amanhecer","recife":"Recife de Coral","sahrim":"Oásis de Sahrim","partidas":"Terras Partidas","outono":"Bosque do Outono Eterno","vidro":"Deserto de Vidro","ossos":"Vale dos Ossos","abismo":"Abismo Arcano","trono":"Trono da Tempestade","cemiterio":"Cemitério Afogado","valsanthar":"Floresta de Valsanthar","rakkgor":"Rakk'Gor","ribeira":"Vila de Ribeira","campos":"Campos do Moinho","riacho":"Ruínas do Riacho","trigais":"Trigais da Encruzilhada","lago":"Lago Espelhado","cervos":"Bosque dos Cervos","charco":"Charco das Brumas","praia":"Praia das Conchas","mata":"Mata Sombria","cume":"Cume dos Ventos","geleira":"Geleira Funda","caldeira":"Caldeira de Brasa","folhaurea":"Folháurea","bosque_dourado":"Bosque Dourado","salteadores":"Acampamento dos Salteadores","passo_brasas":"Passo das Brasas","orla_esmeralda":"Orla Esmeralda","lunaria":"Lunária","clareira_lua":"Clareira da Lua Nova","vagalumes":"Bosque dos Vagalumes","vigia_lunar":"Ruínas da Vigia Lunar","garganta":"Garganta dos Saqueadores","planicie":"Planície Rubra","oasis":"Oásis do Cânion","dg_minas":"Minas Esquecidas","dg_bastilha":"Bastilha dos Perjuros","dg_observatorio":"Observatório da Lua Partida","dg_palacio":"Palácio do Meio-Dia","dg_arena":"Arena dos Crânios","dg_tecela":"Ninho da Tecelã","dg_templo":"Templo Afundado","dg_abadia":"Abadia Profanada","dg_inverno":"Salões do Inverno","dg_forja":"Forja de Brasa","dg_coral":"Grutas de Coral","dg_colmeia":"Colmeia dos Esporos","dg_tumba":"Tumba de Vidro","dg_santuario":"Santuário de Cristal","dg_necropole":"Necrópole dos Ossos","dg_cidadela":"Cidadela da Tempestade","dg_covil":"Covil de Nyxaros"};
  const COR = { Tanque: '#6cb0ff', Dano: '#ff8a5a', Cura: '#86e07c' };
  // raça: [nome curto, nome completo, heróis]
  const RACAS = {
    humano: ['Humanos', 'Humanos de Aldren', ['paladino', 'maga', 'sacerdotisa']],
    sol: ['Elfos do Sol', 'Elfos do Sol, os Sanvari', ['arqueiro', 'paladina', 'arcano']],
    lua: ['Elfos Lunares', 'Elfos Lunares de Lunária', ['druida', 'gelo', 'feral']],
    gor: ['Orcs Gor', 'Orcs Gor de Rakk\'Gor', ['orc', 'xama', 'bruxo']],
  };
  // ok = já dá para jogar no 2.5D. bar = ataque, defesa, magia (1 a 5). hab = [tira, posição, total, nome, texto]
  const h2 = (i, n, d) => ['hab2', i, 30, n, d], h8 = (i, n, d) => ['hab8', i, 5, n, d];
  const HER = {
    paladino: { n: 'Dallarian', c: 'Paladino', p: 'Tanque', a: 'Corpo a corpo', bar: [3, 5, 3], alt: 1, fx: ['#fff2b0', '#ffd45a'], ok: 1, ini: 'ribeira', sk: { 2: '_leao', 3: '_estrela', 4: '_tita' }, d: 'Martelo de duas mãos e luz sagrada. Aguenta pancada como ninguém.',
      hab: [h2(9, 'Golpe de Martelo', 'Martelada em arco que acerta todos à frente. Nível 1.'), ['tal', 14, 144, 'Terra Santa', 'Círculo de luz no chão que queima os inimigos. Nível 1.'], h2(11, 'Escudo de Luz', 'Bolha dourada que segura o dano. Nível 1.'), h2(10, 'Martelo Sagrado', 'Um martelo gigante cai do céu e atordoa. Nível 5.'), ['tal', 16, 144, 'Luz Curadora', 'Recupera a sua vida. Nível 8.'], ['hab_pal', 0, 2, 'Investida do Leão', 'Avança dentro de um leão de luz. Nível 12.'], ['hab_pal', 1, 2, 'Avatar da Luz', 'Ganha asas e bate 30% mais forte. Nível 20.']],
      h: ["Era o mais novo da Ordem do Leão. O culto do dragão a destruiu na única noite em que ele desobedeceu e saiu para salvar uma família.", "Bravo, altivo e compassivo. Promete demais e carrega culpa."] },
    maga: { n: 'Ignara', c: 'Maga de Fogo', p: 'Dano', a: 'Distância', bar: [5, 2, 5], alt: .97, fx: ['#ffd27a', '#ff7a2a'], ok: 1, ini: 'ribeira', sk: { 2: '_azul', 3: '_carmesim' }, d: 'Queima de longe e explode grupos inteiros.',
      hab: [h2(12, 'Seta de Fogo', 'Dardo de fogo, rápido e de longe, que deixa queimando. Nível 1.'), h2(13, 'Bola de Fogo', 'Explode, joga longe e incendeia todos em volta. Nível 1.'), h2(14, 'Escudo de Fogo', 'Chamas em volta dela que protegem e queimam. Nível 1.'), ['tal', 46, 144, 'Chuva de Meteoros', 'Pedras em chamas caem do céu. Nível 5.'], ['tal', 53, 144, 'Anel de Chamas', 'Empurra todos e deixa um anel de fogo no chão. Nível 8.'], ['tal', 52, 144, 'Sopro de Dragão', 'Jato de fogo contínuo, que dá para mirar. Nível 12.'], ['tal', 40, 144, 'Forma de Fênix', 'Asas de fogo, e cada seta explode. Nível 20.']], h: ["Queimou a própria casa sem querer quando criança, e a vila inteira a expulsou.", "Sarcástica e impaciente. Defende qualquer um que seja rejeitado."] },
    sacerdotisa: { n: 'Aurélia', c: 'Sacerdotisa do Sol', p: 'Cura', a: 'Distância', bar: [3, 3, 5], alt: .97, fx: ['#fffbe0', '#ffe07a'], ok: 1, ini: 'ribeira', sk: { 2: '_sol', 3: '_carmesim' }, d: 'Luz que fere o inimigo e fecha feridas.',
      hab: [h2(0, 'Luz Dourada', 'Um raio de sol cai no inimigo, de longe. Nível 1.'), h2(1, 'Clarão Sagrado', 'Cone de luz que fere e empurra quem está na frente. Nível 1.'), h2(2, 'Clarão Restaurador', 'Clarão que cura a própria Aurélia. Nível 1.'), ['tal', 98, 144, 'Juízo do Sol', 'Um pequeno sol queima os inimigos e desaba. Nível 5.'], ['tal', 14, 144, 'Terra Santa', 'Chão abençoado: cura ela e queima os inimigos. Nível 8.'], ['tal', 17, 144, 'Asas da Aurora', 'Desliza com asas de luz, sem levar dano. Nível 12.'], ['tal', 35, 144, 'Encarnação do Sol', 'Vira o próprio sol e chama raios de luz. Nível 20.']], h: ["Foi criada no templo como \"a menina do milagre\". Numa peste, não conseguiu salvar a própria mãe, e nunca contou que duvidou da luz.", "Doce e paciente, mas firme. Todos esperam que seja perfeita, e isso a cansa."] },
    arqueiro: { n: 'Elarion', c: 'Arqueiro', p: 'Dano', a: 'Distância', bar: [4, 2, 3], alt: 1, fx: ['#fff0a0', '#e8b03a'], ok: 1, sk: { 2: '_carmesim', 3: '_estrela', 4: '_fenix', 5: '_branco' }, ini: 'folhaurea', d: 'Flechas certeiras e a rede mágica para nunca ser alcançado.',
      hab: [h2(15, 'Tiro de Arco', 'Flecha certeira, de longe. Nível 1.'), h2(17, 'Flecha de Energia', 'Flecha de luz que atravessa todos em linha. Nível 1.'), h2(16, 'Rede Mágica', 'Prende os inimigos no lugar. Nível 1.'), ['hab_ela', 0, 1, 'Chuva de Flechas', 'As flechas caem do céu sobre os inimigos. Nível 5.'], ['tal', 61, 144, 'Olhar de Falcão', 'Mais dano, e as flechas perseguem o alvo. Nível 8.'], ['tal', 57, 144, 'Salto Élfico', 'Cambalhota que desvia de tudo e dispara três flechas. Nível 12.'], ['tal', 40, 144, 'Espírito da Fênix', 'Cada flecha vira uma ave de fogo que explode. Nível 20.']], h: ["Era guardião do Bosque Dourado. Viu a sombra do dragão antes de todos, avisou, e ninguém acreditou. A irmã foi atrás dela e não voltou.", "Calado e desconfiado, com humor seco. Confia mais em bicho do que em gente."] },
    paladina: { n: 'Lyandra', c: 'Paladina', p: 'Tanque', a: 'Corpo a corpo', bar: [3, 5, 2], alt: .98, fx: ['#ffe0a0', '#ff9a4a'], ok: 1, ini: 'folhaurea', sk: { 2: '_estrela', 3: '_carmesim', 4: '_fenix' }, d: 'Espada, escudo e disciplina. Aguenta tudo na linha de frente.',
      hab: [h2(3, 'Golpe de Espada', 'Corte largo, de perto. Nível 1.'), h2(4, 'Corte Divino', 'Lâmina de luz que corre para a frente e atravessa todos. Nível 1.'), h2(5, 'Escudo Divino', 'Três escudos de luz absorvem o dano e explodem no fim. Nível 1.'), ['tal', 17, 144, 'Voo da Fênix', 'A ave do escudo pula de inimigo em inimigo. Nível 5.'], ['tal', 101, 144, 'Voto Solar', 'Cura, chama os inimigos para ela e reduz o dano. Nível 8.'], ['tal', 42, 144, 'Carga de Escudo', 'Avança atrás do escudo, empurrando e atordoando. Nível 12.'], ['tal', 40, 144, 'Renascer da Fênix', 'Asas de fogo, e cada espadada solta um corte de fogo. Nível 20.']], h: ["Filha de família nobre, largou um casamento arranjado para jurar a espada. A família a trata como morta.", "Orgulhosa, disciplinada e competitiva. Não aceita ser protegida."] },
    arcano: { n: 'Vaelor', c: 'Mago Arcano', p: 'Dano', a: 'Distância', bar: [4, 2, 5], alt: 1, fx: ['#e6b8ff', '#a45cf0'], ok: 1, ini: 'folhaurea', sk: { 2: '_sangue', 3: '_carmesim', 4: '_estrela' }, d: 'Setas que perseguem o alvo e um teleporte para sair de apuros.',
      hab: [h2(6, 'Tiro Arcano', 'Raio de energia, de longe. Nível 1.'), h2(7, 'Mísseis Arcanos', 'Três setas arcanas que perseguem os inimigos. Nível 1.'), h2(8, 'Teleporte', 'Some e aparece mais à frente, sem levar dano. Nível 1.'), ['tal', 83, 144, 'Fenda do Vazio', 'Um buraco no espaço que puxa os inimigos e explode. Nível 5.'], ['tal', 73, 144, 'Barreira de Prisma', 'Cristais absorvem o dano e devolvem setas. Nível 8.'], ['hab_vae', 0, 1, 'Raio Arcano', 'Feixe contínuo que atravessa todos. Nível 12.'], ['tal', 90, 144, 'Ascensão Arcana', 'Flutua, e três orbes atiram sozinhos. Nível 20.']], h: ["Aluno brilhante, traduziu um texto antigo por pura vaidade. Era um ritual de despertar.", "Arrogante, irônico e elegante. Esconde a culpa atrás do deboche."] },
    druida: { n: 'Lunara', c: 'Druida', p: 'Cura', a: 'Distância', bar: [3, 3, 4], alt: .98, fx: ['#d8ff9a', '#6cc84a'], ok: 1, ini: 'lunaria', sk: { 2: '_lua', 3: '_bosque', 4: '_estrela' }, d: 'A mata luta ao lado dela, e a cura também.',
      hab: [h2(24, 'Magia Verde', 'Folhas que perseguem o inimigo, de longe. Nível 1.'), h2(25, 'Brotar', 'Duas plantas nascem e atacam ao lado dela. Nível 1.'), h2(26, 'Clarão Verde', 'Recupera a sua vida. Nível 1.'), ['tal', 117, 144, 'Raízes Vivas', 'Prendem e ferem os inimigos. Nível 5.'], ['tal', 108, 144, 'Casca de Árvore', 'Menos dano, e espinhos em quem bater. Nível 8.'], ['hab_lun', 0, 1, 'Passo do Cervo', 'Dispara como um cervo-espírito. Nível 12.'], ['tal', 121, 144, 'Lua Cheia', 'Raios de luar caem nos inimigos. Nível 20.']], h: ["Foi achada bebê dentro de uma árvore antiga, sem ninguém saber de onde veio. Ouve as plantas desde pequena.", "Curiosa, gentil e meio avoada. Fica assustadora quando ferem a mata."] },
    gelo: { n: 'Sylveth', c: 'Maga de Gelo', p: 'Dano', a: 'Distância', bar: [4, 3, 5], alt: .98, fx: ['#e4f8ff', '#5ab4ff'], ok: 1, sk: { 2: '_lua', 3: '_neve', 4: '_cristal' }, ini: 'lunaria', d: 'Esfria, congela e estilhaça. Quem chega perto não sai do lugar.',
      hab: [['hab_gelo', 0, 7, 'Seta de Gelo', 'Estilhaço de longe que esfria. Com 3 de Frio, congela. Nível 1.'], ['hab_gelo', 1, 7, 'Nova Gélida', 'Onda de gelo que prende todos em volta. Nível 1.'], ['hab_gelo', 2, 7, 'Bloco de Gelo', 'Fecha-se no gelo: nada a fere e ela se cura. Nível 1.'], ['hab_gelo', 3, 7, 'Nevasca', 'Tempestade de gelo sobre o inimigo. Nível 5.'], ['hab_gelo', 4, 7, 'Lança Glacial', 'Atravessa todos. Dano triplo em congelados. Nível 8.'], ['hab_gelo', 5, 7, 'Deslizar', 'Dispara e deixa uma trilha de gelo. Nível 12.'], ['hab_gelo', 6, 7, 'Elemental de Gelo', 'Um elemental luta ao lado dela. Nível 20.']],
      h: ['Era astrônoma do Observatório da Lua Partida. Na noite do eclipse, congelou a própria sala para sobreviver. Quando o gelo derreteu, cem anos tinham passado.', 'Calma, educada e perdida no tempo.'] },
    feral: { n: 'Fenric', c: 'Druida Feral', p: 'Dano', a: 'Corpo a corpo', bar: [5, 4, 2], alt: 1.04, fx: ['#f0d8ff', '#a45cd8'], ok: 1, sk: { 2: '_lobo', 3: '_urso' }, ini: 'lunaria', d: 'Vira tigre para caçar e urso para aguentar. Cada forma tem as próprias habilidades.',
      hab: [['hab_feral', 0, 13, 'Garras', 'Rasga tudo à frente, em qualquer forma. Nível 1.'], ['hab_feral', 1, 13, 'Forma de Tigre', 'Rápido, faz sangrar, salta no inimigo. Nível 1.'], ['hab_feral', 2, 13, 'Forma de Urso', 'Aguenta muito e bate em volta. Nível 1.'], ['hab_feral', 6, 13, 'Bote · Patada · Luar', 'Muda com a forma: salto do tigre, patada do urso ou raio de luar. Nível 5.'], ['hab_feral', 7, 13, 'Rasgar · Rugido · Cura', 'Muda com a forma. Nível 8.'], ['hab_feral', 8, 13, 'Disparada · Investida', 'Muda com a forma. Nível 12.'], ['hab_feral', 12, 13, 'Fúria da Lua Cheia', 'Vira um lobisomem lunar gigante. Nível 20.']],
      h: ['Irmão de criação de Lunara. Ficou tempo demais na forma de fera e esqueceu o próprio nome. Foi ela quem o chamou de volta.', 'Poucas palavras, leal e faminto.'] },
    orc: { n: 'Thrakar', c: 'Guerreiro', p: 'Dano', a: 'Corpo a corpo', bar: [5, 4, 1], alt: 1.05, fx: ['#ffb08a', '#e04a34'], ok: 1, ini: 'rakkgor', sk: { 1: '_carmesim', 2: '_ossos', 4: '_furia', 5: '_estrela' }, d: 'Guerreiro da fúria. Espadão, força bruta e nenhuma sutileza.',
      hab: [h2(27, 'Espadão', 'Corte largo que acerta todos à frente. Nível 1.'), h2(28, 'Punho Gor', 'Soca e racha o chão e atordoa em volta. Nível 1.'), h2(29, 'Golpe Sedento', 'Suga um pouco da vida do inimigo. Nível 1.'), ['tal', 136, 144, 'Salto Esmagador', 'Salta sobre o inimigo e atordoa. Nível 5.'], ['hab_thr', 0, 1, 'Urro de Guerra', 'Mais dano e menos pancada por um tempo. Nível 8.'], ['tal', 28, 144, 'Redemoinho', 'Gira cortando tudo em volta. Nível 12.'], ['tal', 130, 144, 'Fúria de Sangue', 'Bate 30% mais forte e recupera vida. Nível 20.']], h: ["Recusou a ordem de matar prisioneiros humanos e foi exilado como covarde. O irmão tomou seu lugar de chefe.", "Direto, orgulhoso e engraçado sem querer. Leva tudo ao pé da letra."] },
    bruxo: { n: 'Murgash', c: 'Bruxo', p: 'Dano', a: 'Distância', bar: [4, 3, 5], alt: 1.04, fx: ['#e0b0ff', '#8a3ce0'], ok: 1, ini: 'rakkgor', sk: { 2: '_negro', 3: '_carmesim', 4: '_estrela' }, d: 'Sombras que ferem de longe e um raio que rouba a vida do inimigo.',
      hab: [['tal', 82, 144, 'Seta Sombria', 'Dardo de sombra que deixa o inimigo apodrecendo. Nível 1.'], ['tal', 80, 144, 'Orbe das Sombras', 'Bola roxa de energia que explode em volta. Nível 1.'], ['tal', 85, 144, 'Dreno de Vida', 'Raio roxo que puxa a vida do inimigo por alguns segundos. Nível 1.'], ['tal', 44, 144, 'Maldição da Agonia', 'Dor que cresce e pula de inimigo em inimigo. Nível 5.'], ['tal', 131, 144, 'Almas Famintas', 'Almas que caçam os inimigos e curam você. Nível 8.'], ['tal', 74, 144, 'Passo da Sombra', 'Atravessa tudo como sombra, sem levar dano. Nível 12.'], ['tal', 90, 144, 'Forma Demoníaca', 'Asas de sombra, e a Seta sai em dobro. Nível 20.']], h: ["Era o curandeiro mais velho do clã. Quando a febre levou as crianças, ele trocou a própria sombra com uma voz que mora debaixo da terra. Salvou todas, e o clã o expulsou assim mesmo.", "Paciente, sombrio e engraçado sem sorrir. Fala com os mortos porque, segundo ele, reclamam menos."] },
    xama: { n: 'Kazhra', c: 'Xamã', p: 'Dano', a: 'Corpo a corpo', bar: [4, 3, 4], alt: 1.02, fx: ['#b8f6ff', '#3cc4d8'], ok: 1, ini: 'rakkgor', sk: { 2: '_rino', 3: '_carmesim', 4: '_estrela' }, d: 'Garras, relâmpagos e a voz dos ancestrais.',
      hab: [h8(2, 'Garras', 'Rasga tudo à frente. Nível 1.'), h8(3, 'Relâmpago Saltador', 'Raio que pula de inimigo em inimigo. Nível 1.'), h8(4, 'Totem Ancestral', 'Cura quem fica perto dele. Nível 1.'), ['hab_kaz', 0, 4, 'Tempestade', 'Raios caem do céu sobre os inimigos. Nível 5.'], ['hab_kaz', 1, 4, 'Escudo de Raios', 'Menos dano, e choque em quem bater. Nível 8.'], ['hab_kaz', 2, 4, 'Corrida do Lobo', 'Vira lobo-espírito e atravessa os inimigos. Nível 12.'], ['hab_kaz', 3, 4, 'Fúria dos Ancestrais', 'Dois lobos-espírito lutam ao seu lado. Nível 20.']], h: ["Filha da grande xamã de Rakk'Gor, nasceu na noite em que um raio partiu a pedra do clã. Quando a mãe entrou na tempestade e não voltou, as vozes dos ancestrais se calaram para Kazhra. Ela nunca contou a ninguém: o clã ainda pede conselhos aos espíritos, e é ela quem inventa as respostas.", "Confiante, provocadora e protetora. Fala alto para ninguém notar que tem medo do silêncio."] },
  };
  // roupa inicial até o nível 20; depois a elevada, ou a que o jogador escolheu na Bolsa (igual ao habil.js do jogo)
  const arte = (c, v) => v && HER[c].sk && HER[c].sk[v.roupa] && (v.teste || (v.skok || {})[v.roupa]) ? c + HER[c].sk[v.roupa] : c + (HER[c].ok && !(v && v.lv >= 20 && (v.roupa === undefined || v.roupa)) ? '_ini' : '');
  const ORD = Object.values(RACAS).flatMap(r => r[2]), racaDe = c => Object.keys(RACAS).find(r => RACAS[r][2].includes(c));
  const chave = c => 'pa40_save' + (c === 'paladino' ? '' : '_' + c), save = c => ler(chave(c), null), meus = () => ORD.filter(c => HER[c].ok && (save(c) || {}).lv);

  // ---- tela deitada: 320 de altura (ou mais, em tela quadrada)
  let S = 1, VW = 0, VH = 320, poe = null;
  function mede() {
    const w = innerWidth, h = innerHeight, r = h > w, W = r ? h : w, H = r ? w : h;
    box.style.width = W + 'px'; box.style.height = H + 'px'; box.style.transform = r ? 'rotate(90deg) translateY(-100%)' : 'none';
    S = Math.min(H / 320, W / 560); VW = W / S; VH = H / S; T.style.width = VW + 'px'; T.style.height = VH + 'px'; T.style.transform = `scale(${S})`; poe && poe();
  }
  addEventListener('resize', mede);

  // ---- música
  let mu = null; const som = () => ler('pa_audio', [1, 1]);
  function musica(liga) { if (!liga || !som()[0]) { mu && mu.pause(); return; } if (!mu) { mu = new Audio('music/pixel_capital.mp3'); mu.loop = true; mu.volume = .2; } mu.play().catch(() => {}); }
  addEventListener('pointerup', () => { if (!jogando && (!mu || mu.paused)) musica(true); });
  document.addEventListener('visibilitychange', () => { if (document.hidden) mu && mu.pause(); else if (!jogando && mu) musica(true); });

  // ---- fagulhas: vagalumes no campo; no terraço, pétalas ao vento, brilho no chafariz e a energia do herói no palco
  let raf = 0; const CHAF = [100, 445];
  function fagulhas(tipo, geo, cor) {
    cancelAnimationFrame(raf); const c = document.createElement('canvas'); c.className = 'fx'; ($('.her') || $('.veu')).after(c); const W = c.width = Math.ceil(VW), H = c.height = Math.ceil(VH), g = c.getContext('2d'), L = [], R = Math.random;
    const nova = () => { if (tipo === 'campo') return { x: R() * W, y: H * (.68 + R() * .3), vx: R() * 8 - 4, vy: -3 - R() * 6, f: 3 + R() * 3, k: '#fff2a0', s: 1 }; const G = geo();
      if (cor && R() < .5) { const a = R() * 6.28; return { x: G.px + Math.cos(a) * 62, y: G.py - 4 + Math.sin(a) * 14, vx: 0, vy: -14 - R() * 22, f: 1.4 + R() * 1.6, k: cor[R() < .5 ? 0 : 1], s: R() < .3 ? 2 : 1 }; }
      if (R() < .45) return { x: G.x + (CHAF[0] + R() * 120 - 60) * G.k, y: G.y + (CHAF[1] + R() * 60 - 30) * G.k, vx: 0, vy: 12 + R() * 14, f: .5 + R() * .7, k: R() < .5 ? '#ffffff' : '#bfe8ff', s: 1 };
      return { x: R() * G.px * 1.6 - 20, y: R() * H * .7, vx: 9 + R() * 12, vy: 5 + R() * 9, f: 4 + R() * 4, k: R() < .6 ? '#ffffff' : '#ffd6e4', s: R() < .5 ? 2 : 1 }; };
    for (let i = 0; i < 38; i++) { const p = nova(); p.t = R() * p.f; p.x += p.vx * p.t; p.y += p.vy * p.t; L.push(p); }
    let u = performance.now(); const passo = n => { if (!c.isConnected) return; const d = Math.min(.05, (n - u) / 1000); u = n; g.clearRect(0, 0, W, H);
      L.forEach((p, i) => { p.t += d; if (p.t > p.f) { L[i] = nova(); L[i].t = 0; return; } p.x += p.vx * d; p.y += p.vy * d; g.globalAlpha = Math.sin(Math.PI * p.t / p.f); g.fillStyle = p.k; g.fillRect(Math.round(p.x), Math.round(p.y), p.s, p.s); }); raf = requestAnimationFrame(passo); };
    raf = requestAnimationFrame(passo);
  }

  // ---- cena do salão: o fundo desliza para o pedestal ficar no meio do espaço livre
  const PE = [619, 606];   // onde o herói pisa na imagem do salão (1914x822): centro do topo do pedestal. Trocou o fundo? Ajustar aqui e em CHAF (chafariz).
  function salao(cls, esq) {
    let G = {}; poe = () => {
      const k = Math.max(VW / 1914, VH / 822), lado = $('.lado').offsetLeft, quer = (esq + lado) / 2, x = Math.max(VW - 1914 * k, Math.min(0, quer - PE[0] * k)), y = (VH - 822 * k) / 2;
      G = { k, x, y, px: x + PE[0] * k, py: y + PE[1] * k }; const f = $('.fundo'); f.style.cssText = `width:${1914 * k}px;height:${822 * k}px;left:${x}px;top:${y}px`;
      const b = $('.brilho'), i = $('.her'), n = $('.nm'); if (b) b.style.cssText = `left:${G.px}px;top:${G.py - 7}px;width:210px;height:62px;background:radial-gradient(${HER[cls].fx[1]}aa,transparent 68%)`;
      const o = $('.pisa'); if (o) o.style.cssText = `left:${G.px}px;top:${G.py - 5}px`; if (i) { const h = Math.min(VH * .62, G.py - 50) * HER[cls].alt; i.style.height = h + 'px'; i.style.top = G.py - h + 'px'; i.style.left = G.px + 'px'; i.style.translate = '0'; i.style.transform = 'translateX(-50%)'; }
      if (n) n.style.left = Math.min(lado - 8 - n.offsetWidth / 2, Math.max(esq - 8 + n.offsetWidth / 2, G.px)) + 'px';
    }; poe(); fagulhas('salao', () => G, cls && HER[cls].fx);
  }
  const cena = (cls, x, v) => `<img class="fundo px" src="${U}salao_dia.jpg" alt=""><div class="veu ${x}"></div>` + (cls ? `<div class="brilho"></div><div class="pisa"></div><img class="her" src="${U}${arte(cls, v)}_corpo.png" alt="${HER[cls].n}">` : '');
  const cab = t => `<div class="cab"><button class="bt" id="vt" aria-label="Voltar"><img class="px" src="${E}seta.png" alt=""></button><h2>${t}</h2></div>`;
  function janela(h, r) { const d = document.createElement('div'); d.className = 'fd'; d.innerHTML = `<div class="pn">${h}</div>`; T.appendChild(d); d.onclick = e => { const b = e.target.closest('[data-r]'); if (b || e.target === d) { d.remove(); b && r && r(b.dataset.r); } }; return d; }

  // =====================  INÍCIO
  function inicio() {
    T.innerHTML = `<img class="fundo px" src="${U}titulo.jpg" alt=""><div class="veu ti"></div><img class="logo px" src="${E}logo.png" alt="Pequena Aventura">
      <div class="menu"><button class="bt ouro gr" id="go">Iniciar jogo</button><button class="bt" id="cf">Configurações</button></div><div class="ver">versão de teste</div>`;
    poe = () => { const k = Math.max(VW / 1828, VH / 860), w = 1828 * k, h = 860 * k; $('.fundo').style.cssText = `width:${w}px;height:${h}px;left:${(VW - w) * .3}px;top:${(VH - h) * .8}px`; $('.logo').style.width = Math.min(350, VW * .5) + 'px'; }; poe(); fagulhas('campo');
    $('#go').onclick = () => meus().length ? lista() : cria(); $('#cf').onclick = opcoes;
  }
  function opcoes() {
    const a = som(), d = janela(`<h2>Configurações</h2><button class="bt" id="o0">Música: ${a[0] ? 'ligada' : 'desligada'}</button><button class="bt" id="o1">Efeitos: ${a[1] ? 'ligados' : 'desligados'}</button><button class="bt" id="o2">Tela cheia</button><button class="bt ouro" data-r="f">Pronto</button>`);
    [0, 1].forEach(i => d.querySelector('#o' + i).onclick = () => { a[i] = a[i] ? 0 : 1; por('pa_audio', JSON.stringify(a)); musica(true); d.remove(); opcoes(); });
    d.querySelector('#o2').onclick = () => { const e = document.documentElement; if (document.fullscreenElement) document.exitFullscreen(); else (e.requestFullscreen || e.webkitRequestFullscreen || (() => {})).call(e); try { screen.orientation.lock('landscape').catch(() => {}); } catch (x) {} };
  }

  // =====================  SELEÇÃO
  let sel = ler('pa40_ultimo', null);
  const moeda = o => { o = Math.floor(o || 0); const a = Math.floor(o / 10000), p = Math.floor(o / 100) % 100, b = o % 100; const m = (n, k, t) => n ? `${n}<i class="mo_ ${k}" aria-label="${t}"></i>` : ''; return [m(a, 'mo', 'ouro'), m(p, 'mp', 'prata'), m(b, 'mb', 'bronze') || (a || p ? '' : '0<i class="mo_ mb" aria-label="bronze"></i>')].filter(Boolean).join(' '); };
  const horas = s => !s ? '< 1 min' : s < 60 ? '< 1 min' : s < 3600 ? Math.floor(s / 60) + ' min' : Math.floor(s / 3600) + ' h ' + Math.floor(s % 3600 / 60) + ' min';
  function lista(aviso) {
    const L = meus(); if (!L.includes(sel)) sel = L[0] || null; const c = sel, s = c && save(c), H = HER[c];
    T.innerHTML = cena(c, 'sa', s) + cab('Seus heróis') + (c ? `<div class="nm"><h1>${H.n}</h1><span>${H.c} de nível ${s.lv}</span></div>` : '') +
      `<div class="lado"><div class="pn"><div class="rola">${L.map(k => { const v = save(k); return `<button class="ca hc ${k === c ? 'on' : ''}" data-k="${k}"><img src="${U}${arte(k, v)}_busto.png" alt=""><div><b>${HER[k].n}</b><small>${HER[k].c}</small><small>${LUGAR[v.mapa || HER[k].ini] || 'Aldren'}</small></div><em><i>nível</i>${v.lv}</em></button>`; }).join('')}
        ${c ? `<div class="dados ${L.length > 1 ? 'fi' : ''}"><span>Dinheiro<b>${moeda(s.ou)}</b></span><span>Tempo<b>${horas(s.tp)}</b></span><span>Missões<b>${Object.values(s.q || {}).filter(q => q && q.s === 'd').length}</b></span><span>Raça<b>${RACAS[racaDe(c)][0]}</b></span></div>` : '<p style="text-align:center;margin:auto 10px">Você ainda não tem nenhum herói. Crie o primeiro para começar a aventura.</p>'}
        </div><button class="ca hc novo" id="nv">+ Criar novo herói</button></div>
        ${c ? `<div class="fim"><button class="bt verm lx" id="lx" aria-label="Deletar ${H.n}"><img class="px" src="${E}lixo.png" alt=""></button><button class="bt ouro gr" id="jg">Jogar</button></div>` : ''}</div>`;
    salao(c, 12); $('#vt').onclick = inicio; $('#nv').onclick = () => cria();
    $$('[data-k]').forEach(b => b.onclick = () => { if (b.dataset.k === sel) return; sel = b.dataset.k; lista(); });
    if (c) { $('#jg').onclick = () => joga(c); $('#lx').onclick = () => janela(`<h2>Deletar ${H.n}?</h2><p>${H.c} de nível ${s.lv}. Tudo o que ele conquistou será apagado: nível, artefatos, dinheiro, montarias e missões.</p><div class="r"><button class="bt" data-r="n">Cancelar</button><button class="bt verm" data-r="s">Deletar</button></div>`, r => { if (r !== 's') return; const g = localStorage.getItem(chave(c)); tira(chave(c)); sel = null; lista([c, g]); }); }
    if (aviso) { const [k, g] = aviso, a = document.createElement('div'); a.className = 'pn av'; a.innerHTML = `<span>${HER[k].n} foi deletado.</span><button class="bt">Desfazer</button>`; T.appendChild(a); a.querySelector('button').onclick = () => { if (!save(k)) por(chave(k), g); sel = k; lista(); }; setTimeout(() => a.remove(), 8000); }
  }

  // =====================  CRIAÇÃO: primeiro a raça, depois os heróis dela
  function cria(raca = 'humano', c = RACAS[raca][2].find(k => HER[k].ok) || RACAS[raca][2][0], hb = -1) {
    const R = RACAS[raca], H = HER[c], z = H.hab.length > 4 ? 26 : 34, ja = meus().includes(c), rol = $('.lado .rola') && $('.lado').dataset.c === c ? $('.lado .rola').scrollTop : 0;
    T.innerHTML = cena(c, 'cr') + cab('Criar herói') +
      `<div class="racas">${Object.entries(RACAS).map(([k, r]) => `<button class="rc ${k === raca ? 'on' : ''}" data-r="${k}" aria-pressed="${k === raca}"><img class="px" src="${E}brasao_${k}.png" alt=""><span>${r[0]}</span></button>`).join('')}</div>
      <div class="nm"><h1>${H.n}</h1><span>${H.c} · <b style="color:${COR[H.p]}">${H.p}</b> · ${H.a}</span></div>
      <div class="lado" data-c="${c}"><div class="pn"><div class="rola"><h3>${R[1]}</h3>
        <div class="hs">${R[2].map(k => `<button class="ca hb ${k === c ? 'on' : ''} ${HER[k].ok ? '' : 'br'}" data-h="${k}" aria-pressed="${k === c}"><img class="f" src="${U}${arte(k)}_busto.png" alt=""><span>${HER[k].n}</span>${HER[k].ok ? '' : `<img class="cd px" src="${E}cadeado.png" alt="Em breve">`}</button>`).join('')}</div>
        <div class="ba" style="--c:${COR[H.p]}">${['Ataque', 'Defesa', 'Magia'].map((n, i) => `<div>${n}<i>${[1, 2, 3, 4, 5].map(v => `<u class="${v <= H.bar[i] ? 'c' : ''}"></u>`).join('')}</i></div>`).join('')}</div>
        <div class="sk">${H.hab.map((q, i) => `<button data-i="${i}" class="${i === hb ? 'on' : ''}" aria-label="${q[3]}" style="background-image:url(img/${q[0]}.png);width:${z + 4}px;height:${z + 4}px;background-size:${q[2] * z}px ${z}px;background-position:-${q[1] * z}px 0"></button>`).join('')}</div>
        <p id="tx">${hb < 0 ? H.d + '' : `<b>${H.hab[hb][3]}.</b> ${H.hab[hb][4]}`}</p></div></div>
        <div class="fim cf"><button class="bt" id="hi">História</button><button class="bt gr ${H.ok ? 'ouro' : 'cz'}" id="mk" ${H.ok ? '' : 'disabled'}>${!H.ok ? 'Chega em breve' : ja ? 'Já criado: ver' : 'Criar ' + H.n}</button></div></div>`;
    $('.lado .rola').scrollTop = rol; salao(c, 104);
    $('#vt').onclick = () => meus().length ? lista() : inicio(); $$('[data-r]').forEach(b => b.onclick = () => b.dataset.r !== raca && cria(b.dataset.r)); $$('[data-h]').forEach(b => b.onclick = () => b.dataset.h !== c && cria(raca, b.dataset.h));
    $$('.sk button').forEach(b => b.onclick = () => { const q = H.hab[b.dataset.i]; $$('.sk button').forEach(x => x.classList.toggle('on', x === b)); $('#tx').innerHTML = `<b>${q[3]}.</b> ${q[4]}`; });
    $('#hi').onclick = () => janela(`<h2>${H.n}</h2><div class="rola"><p>${H.h[0]}</p><p>${H.h[1]}</p></div><button class="bt ouro" data-r="f">Fechar</button>`);
    if (H.ok) $('#mk').onclick = () => { if (!ja) por(chave(c), JSON.stringify({ lv: 1 })); sel = c; por('pa40_ultimo', JSON.stringify(c)); lista(); };
  }

  // =====================  ENTRAR NO JOGO (pasta mundo40/, num quadro por cima)
  let jogando = false; const DICA = ['Toda vila tem um taberneiro: peça para fazer dali o seu lar.', 'Você ganha 1 ponto de talento por nível a partir do 2.', 'Dá para atravessar a plantação. Cerca e casa, não.', 'Caiu em combate? A estátua do anjo mais próxima traz você de volta.', 'Os artefatos mais fortes estão dentro das masmorras.'];
  function joga(c) {
    if (jogando) return; jogando = true; por('pa40_ultimo', JSON.stringify(c)); const v = save(c);
    const d = document.createElement('div'); d.className = 'car fd'; d.innerHTML = `<h1 style="font-size:26px">Entrando em ${LUGAR[v.mapa || HER[c].ini] || 'Aldren'}…</h1><p>${DICA[Math.floor(Math.random() * DICA.length)]}</p>`; T.appendChild(d);
    const base = new URL('mundo40/', document.baseURI).href, q = '?v=' + (window.PA_VER || Date.now());
    fetch(base + 'jogo.html' + q).then(r => { if (!r.ok) throw new Error(r.status); return r.text(); }).then(h => {
      const f = document.createElement('iframe'); f.id = 'fm40'; f.allow = 'fullscreen; screen-wake-lock; autoplay'; f.title = 'Pequena Aventura';
      f.style.cssText = 'position:fixed;inset:0;width:100%;height:100%;border:0;z-index:99999;background:#120a1c';
      f.srcdoc = h.replace(/<head>/i, '<head><base href="' + base + '">').replace(/(src="[^"]+\.js)"/g, '$1' + q + '"');   // o Supabase entrega .html como texto: por isso srcdoc
      const sai = e => { if (e.source !== f.contentWindow || e.data !== 'mundo40-sair') return; removeEventListener('message', sai); f.remove(); T.style.display = ''; jogando = false; lista(); musica(true); };
      addEventListener('message', sai); document.body.appendChild(f); f.focus(); musica(false); f.onload = () => { cancelAnimationFrame(raf); T.style.display = 'none'; };
    }).catch(() => { jogando = false; d.innerHTML = '<h1 style="font-size:24px">Sem internet</h1><p>Confira a conexão e tente de novo.</p><button class="bt ouro">Fechar</button>'; d.querySelector('button').onclick = () => d.remove(); });
  }
  mede(); inicio(); ORD.forEach(c => { new Image().src = U + arte(c) + '_corpo.png'; new Image().src = U + arte(c) + '_busto.png'; }); new Image().src = U + 'salao_dia.jpg';
})();
