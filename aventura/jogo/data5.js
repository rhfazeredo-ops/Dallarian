// =====================================================================  DALLARIAN — moradores das cidades (andam e conversam)
{
  window.TOWN_LIFE = {
    vila:       { ids: ['cid_h1', 'cid_h2', 'cid_h3', 'cid_h4', 'cid_h5', 'cid_h6', 'cid_h7', 'cid_h8', 'cid_h9', 'cid_h10', 'cid_h11', 'cid_h12', 'cid_h13', 'cid_h14', 'cid_h15', 'cid_h16', 'cid_h17', 'cid_h18', 'cid_h19', 'cid_h20', 'cid_h21', 'cid_h22', 'cid_h23', 'cid_h24', 'cid_h25', 'cid_h26'], talk: 'humano' },
    porto:      { ids: ['cid_h1', 'cid_h2', 'cid_h3', 'cid_h4', 'cid_h5', 'cid_h6', 'cid_h7', 'cid_h8', 'cid_h9', 'cid_h10'], talk: 'porto' },
    amanhecer:  { ids: ['cid_h11', 'cid_h12', 'cid_h13', 'cid_h14', 'cid_h15', 'cid_h16', 'cid_h17', 'cid_h18', 'cid_h19', 'cid_h20'], talk: 'porto' },
    sahrim:     { ids: ['cid_d1', 'cid_d2', 'cid_d1', 'cid_d2', 'cid_h21', 'cid_d1', 'cid_d2'], talk: 'deserto' },
    lunaria:    { ids: ['cid_l1', 'cid_l2', 'cid_l1', 'cid_l2', 'cid_l1', 'cid_l2', 'cid_l1'], talk: 'lua' },
    valsanthar: { ids: ['cid_s1', 'cid_s2', 'cid_s3', 'cid_s4', 'cid_s5', 'cid_s6', 'cid_s7', 'cid_s8', 'cid_s9', 'cid_s10', 'cid_s11', 'cid_s12', 'cid_s13', 'cid_s14', 'cid_s15'], talk: 'sanvari', race: 'sanvari' },
    rakkgor:    { ids: ['cid_g1', 'cid_g2', 'cid_g3', 'cid_g1', 'cid_g2', 'cid_g3', 'cid_g1', 'cid_g2', 'cid_g3'], talk: 'gor', race: 'gor' },
  };
  window.TOWN_TALK = {
    guarda: { chat: ['Tudo em ordem.'], you: ['Circulando, cidadão.', 'Aldren está segura enquanto eu estiver aqui.', 'Viu algo estranho na estrada? Avise a Capitã Mirena.', 'Mantenha a espada na bainha dentro da cidade.', 'Pela Coroa de Aldren!', 'A patrulha da estrada passa a cada hora.'] },
    guarda_e: { chat: ['O sol vigia.'], you: ['O sol vigia Valsanthar, humano.', 'Não se aproxime da Fonte com armas sacadas.', 'Circule. A Magistra não gosta de multidões.', 'Os portões fecham ao anoitecer... para estrangeiros.', 'Hmm. Um humano armado. Estou de olho.'] },
    humano: { chat: ['Viu o preço do pão?', 'Dizem que tem lobos na estrada.', 'Meu filho quer ser aventureiro!', 'Choveu a semana toda.', 'A colheita vai ser boa.', 'Cuidado com a floresta à noite.', 'Vai à taverna hoje?', 'Hah! Essa é boa.', 'Verdade?', 'Nem me fale...', 'A Capitã Mirena não dorme nunca.', 'Bom dia, vizinho!', 'Sumiu outra galinha.'],
      you: ['Bom dia, aventureiro!', 'Que armadura bonita!', 'Precisa de algo? Fala com os mercadores.', 'Fica de olho nos lobos.', 'Obrigado por proteger a vila!'] },
    porto: { chat: ['O mar tá agitado hoje.', 'Chegou carga de Além-Mar!', 'Peixe fresco, peixe fresco!', 'Meu barco precisa de reparo.', 'Viu as velas no horizonte?', 'Dizem que tem serpentes no recife.', 'Mais uma rodada?', 'Esse vento não é bom sinal.', 'Hah! Marinheiro de primeira viagem.'],
      you: ['Vai embarcar, viajante?', 'Cuidado com as gaivotas, roubam tudo.', 'O Capitão é gente boa, pode confiar.', 'Bons ventos pra você!'] },
    deserto: { chat: ['Que calor...', 'A caravana chega amanhã.', 'A água do oásis é sagrada.', 'Areia em tudo, até no pão.', 'Os escorpiões estão maiores este ano.', 'Tâmaras doces hoje!', 'O vento vai virar.', 'Sahir cobra caro demais!'],
      you: ['Que o oásis te refresque.', 'Beba água, estrangeiro.', 'Cuidado com a areia viva.'] },
    lua: { chat: ['A lua guia nossos passos.', 'As estrelas estão inquietas.', 'Lunária nunca dorme de verdade.', 'Você ouviu o canto da floresta?', 'A Alta Sacerdotisa está preocupada.', 'Que noite bonita.', 'Os humanos estão por toda parte.'],
      you: ['Que a lua te proteja, viajante.', 'Ande em silêncio aqui.', 'Raramente vemos humanos tão longe.'] },
    sanvari: { chat: ['O sol lembra.', 'Humanos sempre com pressa.', 'A Fonte do Sol brilha forte hoje.', 'Velmor ainda nos chama.', 'Você viu a Magistra?', 'Os cristais estão fracos.', 'Que vinho excelente!', 'Minha magia está mais forte.', 'A guarda está nervosa.', 'Que elegância, querida!'],
      you: ['Mais um humano...', 'Saia do meu caminho, por favor.', 'O sol brilha para você também, estrangeiro.', 'Não toque nos cristais.'] },
    gor: { chat: ['Força e honra!', 'Humano fede a medo.', 'Carne hoje à noite!', 'Meu machado tem sede.', 'O chefe está de mau humor.', 'Os ancestrais estão olhando.', 'Hah! Fraco!', 'Grok fez grogue novo!', 'Vamos caçar amanhã.', 'Gor-thak!'],
      you: ['O que olha, humano?', 'Sai da frente, pele-pálida.', 'Hah! Humano pequeno.', 'Você caça bem? Prova.'] },
  };
}
