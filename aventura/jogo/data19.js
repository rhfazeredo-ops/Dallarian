// =====================================================================  DALLARIAN — árvores de talentos próprias de cada herói (dez/2026)
// Cada herói tem 3 árvores só dele. Os talentos de base (vida, dano, crítico, mana, poder) mudam de nome e de tema por herói;
// os do meio e os de ponta mexem nas habilidades daquele herói (efeitos no game.js, procure "talentos singulares").
(function () {
  const L = (id, n, t, max, d, ic) => ({ id, n, t, max, d, ic });
  const vida = (n) => L('pele', n, 0, 5, r => `+${4 * r}% de vida máxima`, 'vigor');
  const def = (n) => L('bastiao', n, 0, 3, r => `-${2 * r}% de dano recebido`, 'resistencia');
  const dano = (n) => L('braco', n, 0, 5, r => `+${3 * r}% de dano`, 'poder');
  const crit = (n) => L('certeiro', n, 0, 5, r => `+${2 * r}% de chance de crítico`, 'critico');
  const critD = (n) => L('furia', n, 1, 2, r => `Críticos causam +${25 * r}% de dano`, 'critico');
  const mana = (n) => L('devocao', n, 0, 5, r => `+${5 * r}% de mana máxima`, 'sabedoria');
  const poder = (n) => L('luz', n, 0, 3, r => `+${6 * r}% de poder de habilidade (dano e cura)`, 'bencao');
  const recarga = (n, t = 2) => L('rapida', n, t, 3, r => `-${8 * r}% de recarga das habilidades`, 'velocidade');
  const custo = (n) => L('graca', n, 3, 1, r => `Habilidades custam 25% menos mana`, 'sabedoria');
  const arv = (a, b, c) => ({ a: { n: a[0], c: a[1], list: a[2] }, b: { n: b[0], c: b[1], list: b[2] }, c: { n: c[0], c: c[1], list: c[2] } });

  window.TAL_HEROI = {
    paladino: arv(
      ['Proteção', '#5a96ff', [vida('Pele de Ferro'), def('Bastião'),
        L('muralha', 'Muralha Sagrada', 1, 2, r => `O Escudo de Luz dura +${r} s`, 'escudo_luz'),
        L('pal_vinganca', 'Vingança da Luz', 1, 1, r => `Depois do Escudo de Luz, o próximo golpe de martelo causa +100% de dano`, 'golpe'),
        L('pal_fe', 'Fé Inabalável', 2, 3, r => `Cada inimigo derrotado devolve ${3 * r}% da mana`, 'sabedoria'),
        L('egide', 'Égide', 3, 1, r => `O Escudo de Luz também cura 25% da vida`, 'bencao')]],
      ['Retribuição', '#ff6a5a', [dano('Braço Forte'), crit('Golpe Certeiro'), critD('Fúria Justa'),
        L('pal_atordoar', 'Martelada Atordoante', 1, 3, r => `Golpes de martelo têm ${8 * r}% de chance de atordoar por 0,6 s`, 'martelo_luz'),
        L('pesado', 'Martelo Pesado', 2, 3, r => `+${10 * r}% de dano do Martelo Sagrado e da Terra Santa`, 'martelo_luz'),
        L('julgamento', 'Julgamento', 3, 1, r => `Golpes básicos têm 15% de chance de chamar um raio sagrado (+60% de dano)`, 'golpe')]],
      ['Sagrado', '#f4d040', [mana('Devoção'), poder('Luz Interior'),
        L('ampla', 'Consagração Ampla', 1, 2, r => `Terra Santa ${15 * r}% maior`, 'terra_santa'),
        L('pal_eco', 'Chão Abençoado', 1, 2, r => `A Terra Santa dura +${r} s`, 'terra_santa'),
        recarga('Bênção Rápida'), custo('Graça Divina')]]),

    paladina: arv(
      ['Guarda', '#5a96ff', [vida('Armadura Élfica'), def('Postura Firme'),
        L('muralha', 'Escudo Erguido', 1, 2, r => `O Escudo de Luz frontal dura +${(r * .5).toString().replace('.', ',')} s`, 'escudo_luz'),
        L('pld_bloqueio', 'Reflexo de Espada', 1, 3, r => `${5 * r}% de chance de aparar qualquer golpe (sem dano)`, 'resistencia'),
        L('pld_investida', 'Lâmina Restauradora', 2, 2, r => `O Corte de Luz cura ${4 * r}% da vida por inimigo atingido`, 'bencao'),
        L('pld_juramento', 'Juramento Sanvari', 3, 1, r => `Com menos de 30% de vida, +25% de dano`, 'poder')]],
      ['Lâmina', '#ff6a5a', [dano('Fio Afiado'), crit('Ponto Fraco'), critD('Golpe Duplo'),
        L('pld_sentinela', 'No Meio da Luta', 1, 3, r => `+${4 * r}% de dano para cada inimigo perto (até 3)`, 'golpe'),
        L('pesado', 'Corte Poderoso', 2, 3, r => `+${10 * r}% de dano do Corte de Luz`, 'martelo_luz'),
        L('julgamento', 'Sol de Valsanthar', 3, 1, r => `Golpes de espada têm 15% de chance de um raio de luz (+60% de dano)`, 'golpe')]],
      ['Luz', '#f4d040', [mana('Chama Interior'), poder('Bênção do Sol'),
        L('pld_lamina', 'Corte Longo', 1, 2, r => `O Corte de Luz vai ${20 * r}% mais longe`, 'martelo_luz'),
        L('pal_fe', 'Fé Sanvari', 1, 3, r => `Cada inimigo derrotado devolve ${3 * r}% da mana`, 'sabedoria'),
        recarga('Passo Ligeiro'), custo('Graça do Sol')]]),

    maga: arv(
      ['Chama Protetora', '#ff9a3a', [vida('Pele de Salamandra'), def('Calor Interno'),
        L('muralha', 'Escudo Ardente', 1, 2, r => `O Escudo de Fogo dura +${r} s e absorve +${10 * r}% da vida`, 'escudo_luz'),
        L('resel', 'Sangue Quente', 1, 3, r => `+${10 * r}% de resistência a Fogo, Água, Veneno e Raio`, 'elemental'),
        L('mag_fenix', 'Renascer da Fênix', 2, 1, r => `Ao morrer, renasce na hora com 30% da vida (uma vez a cada 3 min)`, 'bencao'),
        L('egide', 'Brasa Viva', 3, 1, r => `O Escudo de Fogo também cura 25% da vida`, 'bencao')]],
      ['Incêndio', '#ff5a2a', [dano('Fagulha'), crit('Olho do Fogo'), critD('Fogo Cruel'),
        L('mag_queimar', 'Queimadura', 1, 2, r => `As Setas de Fogo deixam o alvo queimando (+${15 * r}% de dano em 3 s)`, 'poder'),
        L('pesado', 'Chama Pesada', 2, 3, r => `+${10 * r}% de dano da Bola de Fogo e da queimadura`, 'martelo_luz'),
        L('julgamento', 'Explosão', 3, 1, r => `As Setas de Fogo têm 15% de chance de explodir (+60% de dano)`, 'golpe')]],
      ['Arcano do Fogo', '#f4d040', [mana('Reserva de Mana'), poder('Fogo Concentrado'),
        L('ampla', 'Combustão', 1, 2, r => `A explosão da Bola de Fogo fica ${15 * r}% maior`, 'terra_santa'),
        L('mag_brasa', 'Brasa Sem Fim', 1, 3, r => `Cada inimigo derrotado tira ${r} s da recarga da Bola de Fogo`, 'velocidade'),
        recarga('Mãos Rápidas'), custo('Chama Eterna')]]),

    arqueiro: arv(
      ['Floresta', '#6fd060', [vida('Couro Élfico'), def('Esquiva'),
        L('muralha', 'Rede Forte', 1, 2, r => `A Rede Mágica prende +${r} s`, 'escudo_luz'),
        L('impeto', 'Passos Élficos', 1, 3, r => `+${4 * r}% de velocidade de movimento`, 'velocidade'),
        L('arq_espinhos', 'Rede de Espinhos', 2, 2, r => `Quem fica preso na Rede leva ${20 * r}% do seu dano por segundo`, 'poder'),
        L('egide', 'Brilho Dourado', 3, 1, r => `O Disparo Dourado também cura 25% da vida`, 'bencao')]],
      ['Pontaria', '#ff6a5a', [dano('Arco Forte'), crit('Olho de Falcão'), critD('Tiro Fatal'),
        L('arq_multi', 'Flecha Dupla', 1, 3, r => `${10 * r}% de chance de soltar uma segunda flecha`, 'golpe'),
        L('pesado', 'Pontas de Aço', 2, 3, r => `+${10 * r}% de dano da Rede e do Disparo Dourado`, 'martelo_luz'),
        L('julgamento', 'Flecha Sagrada', 3, 1, r => `Flechas têm 15% de chance de um golpe extra (+60% de dano)`, 'golpe')]],
      ['Caçada', '#f4d040', [mana('Fôlego do Caçador'), poder('Magia da Mata'),
        L('ampla', 'Raio Dourado', 1, 2, r => `O Disparo Dourado acerta numa faixa ${15 * r}% mais larga`, 'terra_santa'),
        L('arq_alcance', 'Longo Alcance', 1, 2, r => `As flechas vão ${12 * r}% mais longe`, 'velocidade'),
        L('arq_cacador', 'Primeiro Tiro', 2, 1, r => `+20% de dano em inimigos com mais de 80% da vida`, 'critico'), custo('Calma do Caçador')]]),

    arcano: arv(
      ['Véu Arcano', '#a64dff', [vida('Pele Encantada'), def('Barreira'),
        L('muralha', 'Salto Longo', 1, 2, r => `O Teleporte vai +${15 * r} passos mais longe`, 'velocidade'),
        L('arc_blink', 'Explosão de Partida', 1, 1, r => `O Teleporte explode onde você estava (dano em volta)`, 'poder'),
        L('meditacao', 'Mente Calma', 2, 3, r => `+${20 * r}% de regeneração de mana`, 'sabedoria'),
        L('egide', 'Reflexo Arcano', 3, 1, r => `O Teleporte também cura 25% da vida`, 'bencao')]],
      ['Destruição', '#ff6a9a', [dano('Poder Bruto'), crit('Foco'), critD('Sobrecarga'),
        L('arc_fluxo', 'Fluxo de Mana', 1, 3, r => `Cada Tiro Arcano que acerta devolve ${r}% da mana`, 'sabedoria'),
        L('pesado', 'Mísseis Pesados', 2, 3, r => `+${10 * r}% de dano dos Mísseis Arcanos`, 'martelo_luz'),
        L('julgamento', 'Ruptura', 3, 1, r => `O Tiro Arcano tem 15% de chance de explodir (+60% de dano)`, 'golpe')]],
      ['Sangue Élfico', '#f4d040', [mana('Poço de Mana'), poder('Sangue Arcano'),
        L('ampla', 'Mísseis Largos', 1, 2, r => `Os Mísseis Arcanos acertam numa área ${15 * r}% maior`, 'terra_santa'),
        L('arc_alcance', 'Alcance Arcano', 1, 2, r => `O Tiro Arcano vai ${10 * r}% mais longe`, 'velocidade'),
        L('arc_ressoar', 'Quarto Míssil', 2, 1, r => `Os Mísseis Arcanos soltam 4 mísseis em vez de 3`, 'poder'), custo('Eficiência Arcana')]]),

    sacerdotisa: arv(
      ['Fé', '#f4d040', [vida('Corpo Santo'), def('Proteção Divina'),
        L('muralha', 'Clarão Maior', 1, 2, r => `O Clarão Restaurador cura +${8 * r}% da vida`, 'bencao'),
        L('sac_aura', 'Aura de Cura', 1, 2, r => `Em combate, cura ${r}% da vida a cada 3 s`, 'vigor'),
        L('sac_fervor', 'Fervor', 2, 1, r => `Depois do Clarão Restaurador, +20% de dano por 6 s`, 'poder'),
        L('egide', 'Milagre', 3, 1, r => `O Clarão Restaurador cura +20% da vida`, 'bencao')]],
      ['Sol', '#ff9a3a', [dano('Raio de Sol'), crit('Olhar do Sol'), critD('Sol a Pino'),
        L('sac_raio', 'Luz que Salta', 1, 1, r => `A Luz Dourada salta para outro inimigo perto (35% do dano)`, 'golpe'),
        L('pesado', 'Clarão Pesado', 2, 3, r => `+${10 * r}% de dano do Clarão Sagrado`, 'martelo_luz'),
        L('julgamento', 'Juízo do Sol', 3, 1, r => `A Luz Dourada tem 15% de chance de explodir (+60% de dano)`, 'golpe')]],
      ['Luz Sagrada', '#5a96ff', [mana('Prece'), poder('Graça'),
        L('ampla', 'Leque Amplo', 1, 2, r => `O Clarão Sagrado alcança ${15 * r}% mais longe`, 'terra_santa'),
        L('sac_sol', 'Cegueira', 1, 1, r => `O Clarão Sagrado cega quem acerta (atordoa 0,5 s)`, 'critico'),
        recarga('Oração Rápida'), custo('Bênção do Templo')]]),

    druida: arv(
      ['Raiz', '#c8a070', [vida('Casca de Carvalho'), def('Pele de Casca'),
        L('muralha', 'Rejuvenescer', 1, 2, r => `O Clarão Verde cura +${8 * r}% da vida e as plantas duram +${r} s`, 'bencao'),
        L('dru_casca', 'Pele de Árvore', 1, 1, r => `Depois do Clarão Verde, -20% de dano recebido por 6 s`, 'resistencia'),
        L('folego', 'Repouso da Floresta', 2, 3, r => `Regenera ${2 * r}% da vida por segundo fora de combate a mais`, 'vigor'),
        L('egide', 'Florescer', 3, 1, r => `O Clarão Verde cura +20% da vida`, 'bencao')]],
      ['Natureza', '#6fe060', [dano('Seiva Forte'), crit('Olhos da Lua'), critD('Espinhos Afiados'),
        L('dru_raiz', 'Raízes', 1, 3, r => `A magia verde tem ${8 * r}% de chance de prender o alvo por 1 s`, 'escudo_luz'),
        L('pesado', 'Raízes Profundas', 2, 3, r => `+${10 * r}% de dano das plantas`, 'martelo_luz'),
        L('julgamento', 'Fúria da Floresta', 3, 1, r => `A magia verde tem 15% de chance de explodir (+60% de dano)`, 'golpe')]],
      ['Lua', '#9ab8ff', [mana('Luar'), poder('Bênção da Lua'),
        L('dru_veneno', 'Espinhos Venenosos', 1, 2, r => `As plantas envenenam (+${15 * r}% de dano em 4 s)`, 'poder'),
        L('dru_planta', 'Jardim', 2, 1, r => `Brotar faz nascer 3 plantas em vez de 2`, 'terra_santa'),
        recarga('Crescimento Rápido', 1), custo('Fonte da Lua')]]),

    orc: arv(
      ['Sangue', '#d8263a', [vida('Couro Grosso'), def('Pele de Pedra'),
        L('muralha', 'Sede de Sangue', 1, 2, r => `O Golpe Sedento cura +${5 * r}% da vida`, 'bencao'),
        L('orc_vampiro', 'Bebedor de Sangue', 1, 3, r => `Golpes de espadão curam ${2 * r}% do dano causado`, 'vigor'),
        L('orc_furia', 'Fúria Ferida', 2, 1, r => `+3% de dano para cada 10% de vida perdida`, 'poder'),
        L('egide', 'Fúria Ancestral', 3, 1, r => `O Golpe Sedento cura +20% da vida`, 'bencao')]],
      ['Fúria', '#ff8a2a', [dano('Braço de Gor'), crit('Olho de Caçador'), critD('Sangue Quente'),
        L('orc_sangria', 'Sangria', 1, 2, r => `Golpes de espadão fazem sangrar (+${20 * r}% de dano em 4 s)`, 'critico'),
        L('pesado', 'Pisão Pesado', 2, 3, r => `+${10 * r}% de dano do Pisão e do Golpe Sedento`, 'martelo_luz'),
        L('julgamento', 'Grito de Guerra', 3, 1, r => `Golpes básicos têm 15% de chance de um golpe extra (+60% de dano)`, 'golpe')]],
      ['Ancestrais', '#c8a070', [mana('Espírito Ancestral'), poder('Força dos Antigos'),
        L('ampla', 'Terremoto', 1, 2, r => `O Pisão Gor alcança ${15 * r}% mais longe`, 'terra_santa'),
        L('orc_tremor', 'Chão Tremendo', 1, 2, r => `O Pisão Gor atordoa +${(r * .3).toFixed(1).replace('.', ',')} s`, 'escudo_luz'),
        recarga('Sem Descanso'), custo('Honra do Clã')]]),

    xama: arv(
      ['Espíritos', '#5fd08a', [vida('Sangue dos Antigos'), def('Couro da Anciã'),
        L('muralha', 'Totem Firme', 1, 2, r => `O Totem Ancestral dura +${r} s`, 'tal_druida_muralha'),
        L('xam_pele', 'Abrigo do Totem', 1, 2, r => `Perto do totem, -${8 * r}% de dano recebido`, 'tal_druida_dru_casca'),
        L('folego', 'Sopro da Savana', 2, 3, r => `Regenera ${2 * r}% da vida por segundo fora de combate a mais`, 'tal_druida_folego'),
        L('egide', 'Voz dos Ancestrais', 3, 1, r => `O Totem Ancestral cura +50%`, 'tal_orc_egide')]],
      ['Fera', '#ff6a3a', [dano('Garras Afiadas'), crit('Instinto de Caça'),
        L('xam_garra', 'Garras Gêmeas', 1, 3, r => `Golpes de garra têm ${12 * r}% de chance de rasgar duas vezes (+50% de dano)`, 'tal_orc_orc_sangria'),
        L('xam_sede', 'Sangue e Trovão', 1, 3, r => `Cada inimigo atingido pelas garras reduz a recarga do relâmpago em ${(r * .3).toFixed(1).replace('.', ',')} s`, 'tal_orc_orc_vampiro'),
        L('furia', 'Dilacerar', 2, 2, r => `Críticos causam +${25 * r}% de dano`, 'critico'),
        L('julgamento', 'Garra do Trovão', 3, 1, r => `Golpes de garra têm 15% de chance de chamar um raio (+60% de dano)`, 'xam_garras')]],
      ['Tempestade', '#4ac8ff', [mana('Nuvem Carregada'), poder('Olho da Tempestade'),
        L('xam_salto', 'Salto do Raio', 1, 2, r => `O relâmpago salta para +${r} inimigo${r > 1 ? 's' : ''}`, 'xam_raio'),
        L('xam_carga', 'Carga Estática', 1, 2, r => `O relâmpago perde ${30 - 5 * r}% de força por salto (em vez de 30%)`, 'xam_raio'),
        L('pesado', 'Trovão Pesado', 2, 3, r => `+${10 * r}% de dano do relâmpago`, 'xam_raio'),
        custo('Coração da Nuvem')]]),
  };
})();
