# Pequena Aventura 2.5D (40°) — versão separada
O jogo atual (`aventura/`) continua no ar até esta ficar melhor. Estilo, herói, aranhas e ferramentas de arte: `prototipos/2.5d-40graus/`.
- `mundo.py`: níveis, ligações, dungeons e referência visual de cada mapa. Rodar depois de qualquer mudança: ele CONFERE as regras e refaz `mundo.json` e `mundo.png`.
- **Regras do dono (22/dez/2026):** toda raça chega a pé à Cidade Real farmando (rota só com mapas até o nível 10); nada acima de nível 3 inicial encostado em vila inicial; salto máximo de 4 níveis entre vizinhos; todo nível de 1 a 60 tem mapa.
- **Sem morte instantânea:** no mundo aberto um golpe comum tira no máximo 30% da vida (`golpe_max`); golpe de chefe marcado no chão, até 60%. Placa de aviso na saída para mapa acima do nível do jogador. (Ainda por programar.)
- 3 mapas novos fazem a estrada a pé dos orcs (Garganta dos Saqueadores, Planície Rubra, Oásis do Cânion) até Folháurea.
- 13 passagens perigosas fecham (`FECHA`): ex. Lunária → Orla Esmeralda, Outono → Terras Partidas.
- Missões e monstros de nível fixo precisam acompanhar os níveis novos quando cada mapa for refeito.
- Referências do dono em `aventura/ref/mapas/40graus/`: são de artistas (Patreon); servem de INSPIRAÇÃO de clima e desenho, nunca copiar.
- As imagens de referência ficam FORA do repositório (ele é público e elas são de artistas do Patreon). Originais: pasta do dono no Pinterest "gor mapas" (266 imagens, https://pin.it/3jnkpIrSm; sem conta só aparecem as ~25 primeiras).
- Vistas na pasta e onde usar: vila de casas de madeira com hortas e moinho azul → Ribeira/Campos do Moinho; mata com encruzilhada → Floresta de Aldren; acampamento com paliçada → Salteadores; cais de madeira com barcos e cidade costeira → Brumamar/Amanhecer; telhados azuis e vermelhos com praça → Cidade Real; taverna e padaria por dentro → interiores; montanha com masmorra → entradas de dungeon; pedras rúnicas com musgo → Ruínas; folhas de capim, moitas e copas → vegetação. Também há anões (raça que ainda não existe no jogo: perguntar antes de usar).
