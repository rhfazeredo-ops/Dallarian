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
- `continente.py` → `continente.png`: o continente no estilo WoW (pedido do dono): litoral recortado, serras onde NÃO há passagem, estradas onde há, um clima por zona. Mudou `mundo.py`? Rodar de novo.
- **Cenários 2.5D** em `cenarios/` (página para andar por eles + mapa do continente). Ferramentas em `cenarios/ferramentas/`: `cen.py` (base: `Peca` monta caixas/cilindros/rochas com contorno por parte, chão, pintura e exportação), `nat.py` (árvore, casa de telhado azul, cerca, poste, fogueira, barril), e um arquivo por mapa (`ribeira.py`, `garganta.py`, `caldeira.py`). `python3 ribeira.py t` = rascunho em 40 s; sem `t` = versão final (~2 min).
  Mapa novo = copiar um desses, trocar chão (`f`), peças e `fecha(nome, onde_pode_andar, cores_vivas, início)`. Lembrar: peça alta perto do topo da tela sai cortada (y·0,643 + z·0,766 < 9,5).
- O dono pediu foco SÓ NO MUNDO por enquanto (mapas, ambientação, diversidade) usando a pasta "gor mapas".
- **ESCALA REAL (regra do dono, vale para o jogo inteiro):** 1 unidade = 1,7 m = 54 px. Pessoa 1,8 m (1,05 u); porta 2,4 m (1,4 u); casa 7,5 x 5 m (4,4 x 3 u); poste 3 m; árvore 7 a 8 m; rua de vila ~5 m (3 u); rua de cidade 6 m; avenida 11 m (6,4 u). Herói feito a 30 px/u próprios (`ferramentas/heroi.py`, célula 138, pé em 69,91). NPC, montaria e monstro seguem a mesma régua.
- Cada mapa guarda `portas` ([x, y, tipo]) no JSON: o dono quer ENTRAR em algumas casas depois; o interior tem que ter o tamanho da casa por fora.
- Mapas grandes: `TAM` e `CENTRO` no começo do arquivo (`cidade.py`, `porto.py`). Rodar um por vez (memória).
- **Roda DENTRO DO APP (pedido do dono, 22/dez/2026):** botão "Mundo novo 2.5D (teste)" na tela inicial (`front.js`, `mundo40()`), que abre `jogo/mundo40/` num iframe por cima; "Sair" volta. Mexeu em `cenarios/`? Copiar os .html/.json/.png para `aventura/jogo/mundo40/` (o `sincronizar.sh` também faz) e enviar ao main: o app se atualiza sozinho. Não entregar mais por link/artefato.
- Só recortes (`python3 cidade.py r`) reaproveita o fundo já pintado.
- **22/dez/2026: o 2.5D SUBSTITUIU o jogo 2D de cima** (decisão do dono: "n vai mais existir o 2d 90°"). "Iniciar jogo" abre `mundo40/jogo.html`. O 2D completo está na commit git `2716994` (última versão 2D); missões, itens, lore e arte de lá são a fonte para refazer aqui.
- **Jogo:** `jogo.html` (tela), `dados.js` (gente, monstros, missões, músicas, lugares) e `motor.js` (mapas, conversa, missões, combate, save `pa40_save`, seta de objetivo). Mapa novo: gerar com `cen.py` e acrescentar em `LUG`/`MUS`; o JSON leva `npcs`, `rondas`, `mobs`, `ervas`, `pontos`, `saidas`, `entradas`, `portal` (porta → interior).
- **Gente:** `gente.py` (um dicionário por morador: roupa, cabelo, barba, chapéu; ~1,5 min cada) e `variantes.py` (troca de cores). **Bichos de quatro patas:** `bicho.py`. **Interiores:** `dentro.py casa|taverna|capela`, no tamanho real da casa.
- Regra do golpe já programada: comum tira no máximo 30% da vida; elite, 40%.
- Teste automático: `ferramentas/tjogo.py <pasta>` joga o começo (missões, portas, troca de mapa, combate).


# Dezembro/2026: mundo completo (ler primeiro)

**Regras do dono:** orcs SEMPRE vermelhos e musculosos (alguns laranjas), nunca verdes. Tudo em escala real. Dá para andar pela plantação; cerca e casa são sólidas. Heróis por último.

**Pasta de trabalho:** `/home/claude/mundo40` (cópia das fontes em `aventura40/cenarios`). Publicar: `bash publica.sh` (monta `aventura/jogo/mundo40`), commit, push no `main`. NÃO usar `aventura/sincronizar.sh`.

| Arquivo | O que faz |
|---|---|
| `gera.py <id>` | qualquer mapa selvagem ou vila, pela receita `RE[id]` |
| `masmorra.py dg_<id>` | interior das 13 masmorras (temas em `TM`) |
| `dentro.py casa/taverna/capela/loja/botica/ferraria/catedral` | interiores; `vagas` = onde ficam as pessoas |
| `soltos.py` | estátua do anjo, porta de masmorra, baús |
| `ferramentas/fera.py <família> [g]` | bichos, montarias e voadores (`g` = chefe) |
| `ferramentas/bando.py mob/npc <id> [g]` | humanoides inimigos, guardas, elfos, orcs |
| `ferramentas/converte.cjs` | lê os dados do 2D e gera `base.js`: missões, lojas, NPCs, itens, monstros |
| `cores.py` | junta cores e tamanhos das folhas em `cores.js` |
| `confere.cjs` | confere passagens, portas e chão ligado de todos os mapas |

**No jogo:** `dados.js` (ligação), `sistemas.js` (bolsa, artefatos, lojas, taverna/lar, espírito, montaria, voo, missões especiais, fauna, troca de cores), `motor.js` (andar, combate, desenho).
- Os sprites são poucos (cerca de 100 folhas) e o jogo repinta na hora com a troca exata das cores (`folha(base, {roupa:[r,g,b]})`).
- Quem trabalha dentro de cada casa está em `DE`, no `converte.cjs`. Toda vila tem taberneiro, poções, artefatos simples e artefatos raros.
- Falta: os outros 8 heróis, idiomas, reputação.

## Monstros low poly (31/dez/2026)
Todos os monstros, chefes e bichos do campo estão no estilo liso: ver `aventura40/monstros/LEIAME.md`. Nome e barra de vida usam a altura real (`pmAlto`).

## Paladino: habilidades e talentos (`habil.js`)
- `HAB` = 7 habilidades (nível, recarga, mana, alcance, ícone). Golpe 1, Terra Santa 1, Escudo 3, Martelo Sagrado 5, Luz Curadora 8, Investida do Leão 12, Avatar da Luz 20.
- `TAL` = 3 árvores (Proteção, Retribuição, Sagrado), 5 linhas; `LINHA` = pontos exigidos para abrir cada linha. 1 ponto por nível a partir do 2, máximo 39. `tl('id')` = nível do talento; os efeitos estão em `habil.js` e `motor.js`.
- Botão "Testar tudo" (`S.teste`) libera tudo sem mudar o nível: tirar antes do lançamento.
- Arte: `ferramentas/hab.py` (poses, célula 160, pé 80,109), `luzes.py` (martelo dourado e asas), `efeitos.py` (círculo, bolha, anel, raio, cura em pixel exato), `icones.py`, leão = `fera.py leao g`.

## Telas de fora do jogo (`aventura/jogo/index.html` + `front.js`)
- Início → Seus heróis (seleção, com lixeira para deletar e "Desfazer" por 8 s) → Criar herói (escolhe a raça, aparecem os heróis dela). "Sair" do jogo volta para a seleção.
- `RACAS` e `HER` no `front.js`. Herói novo pronto no 2.5D: pôr `ok: 1` nele e fazer o `motor.js` ler o save dele (`pa40_save_<classe>`; Dallarian usa `pa40_save`).
- Fundo: `img/ui/salao_dia.jpg` (arte do dono, terraço de dia, 1914x822); `PE` = ponto onde o herói pisa (o leão no centro do palco) e `CHAF` = chafariz, em pixels da imagem.
- Peças em pixel (logo, brasões, molduras, ícones): `ferramentas/telas/pecas.py` e `logo.py` → `img/tela/`. Letra: Almendra (títulos) e Nunito.
- `index.html` não carrega mais os dados do 2D antigo. Som: `pa_audio` = [música, efeitos], vale também dentro do jogo.

## Heróis jogáveis: Dallarian e Kazhra (dez/2026)
- `dados.js`: `CLASSE` (vem de `pa40_ultimo`, gravado na tela de seleção), `KZ`, `HEROI` (nome, vila inicial, chave do save, folhas e retratos das duas roupas). Kazhra começa em Rakk'Gor e usa `pa40_save_xama`.
- **Roupas:** 0 = inicial, 1 = a do nível `NV_ROUPA` (20). Troca na Bolsa (`S.roupa`). `veste()` carrega `<folha>`, `_hab` e `_sela`; `SP()` diz qual está em uso.
- **Modelos:** `ferramentas/heroi.py` (HEROI=pal|pal0|kaz0|kaz) monta o corpo; `folha.py`, `hab.py` e `sela.py` desenham as três folhas; `fila.sh <herói>` faz tudo e retoma. Herói novo = mais um bloco em `heroi.py`.
- **`kazhra.js`:** 7 habilidades (Garras 1, Relâmpago Saltador 1, Totem 3, Tempestade 5, Escudo de Raios 8, Corrida do Lobo 12, Fúria dos Ancestrais 20) e 3 árvores (Tempestade, Garras, Espírito). Troca as funções do `habil.js` que mudam. Efeitos azuis = `fx_pal` com vermelho e azul trocados; lobos = folha do lobo repintada.
- Até o nível 10 a missão sugerida para ela é a mais perto de casa; as missões `pd_*` são só do Dallarian.
- Arte do dono em fundo verde → `ferramentas/telas/recorta.py` faz corpo e busto da tela de heróis.
- **Lunara (druida, `lunara.js`):** ataque de longe (`tiroBase`, tiros em `FLE`), Brotar (`PLA`), Clarão, Raízes (`RZ`), Casca, Passo do Cervo, Lua Cheia (`LUAR_`). Começa em Lunária, save `pa40_save_druida`. Modelo em `ferramentas/lunara.txt` (corpo, cajado, poses). Herói novo: entrada em `HEROIS` (`dados.js`), arquivo próprio como este, `ok: 1` no `front.js`. `FORA` = não é o paladino.
- **ANTES DE PUBLICAR, rodar `ferramentas/testa_apk.py`:** imita o APK (lançador num endereço, arquivos em outro). As imagens precisam de `crossOrigin="anonymous"`, senão o `getImageData` da troca de cores é bloqueado e o jogo não abre no celular.

## HUD "WoW com Zelda" (31/dez/2026) — `hud2.css`
- Pedido do dono: mistura de WoW (metal dourado, joias, cores de raridade) com Zelda (tela limpa). `mundo40/hud2.css` carrega depois do estilo do `jogo.html`; molduras lisas em `img/tela2/*.svg`. Mudança de visual vai no `hud2.css`.
- Bolsa em 3 partes: herói com os 6 artefatos em volta, itens, detalhe. Menu: Missões, Mapa e Talentos maiores. Poções maiores (`botoesHab`).

## HUD e menu (dez/2026) — `menu.js`, `perg.js`

- Pedido do dono: "praticamente como estava antes, só que mais bonita". Retrato com nível, vida e mana à esquerda; minimapa com o nome do lugar à direita e, ao lado, os 3 tracinhos (menu) e a bolsa; alvo no alto; missões sob o retrato; XP embaixo.
- Todo herói já começa com A (golpe) + **B e X**, as duas habilidades liberadas no nível 1 (`HAB[1]` e `HAB[2]`). As de 3 a 6 entram na volta de fora.
- Menu: Talentos, História, Coleção (Skins, Montarias), Conquistas, Missões, Mapa, som, câmera e trocar de herói. O que não tem fica em cinza com cadeado e diz onde conseguir.
- História: capítulos (missões com `p`), 78 pergaminhos (`PERG`: no chão do mapa indicado ou `bau` = baú de masmorra e chefes) e o passado do herói (`h` em `dados.js`). Lidos em `S.pg`.
- Conquistas em `CONQ`; contadores em `S.st`; título escolhido em `S.tit`.
- Teste: `ferramentas/testa_menu.py 844 390` e `667 375`; `testa_skill2.py` confere a segunda habilidade dos três heróis no nível 1.

## Thrakar, guerreiro Gor da fúria (dez/2026) — `thrakar.js`

- Classe `orc` (`GU`), save `pa40_save_orc`, começa em Rakk'Gor. Folhas `thr0` (inicial: a arte do espadão no ombro, `orc_ini`) e `thr` (nível 20: armadura escura com ouro, `orc`). A arte antiga parecida com a inicial, de espada para baixo, foi **descartada pelo dono**.
- A Espadão · B Punho Gor (soco no chão: pouco dano, atordoa 2 s em volta) · X Golpe Sedento (suga 12% do dano: o dono pediu porcentagem baixa). Depois: Salto Esmagador 5, Urro de Guerra 8, Redemoinho 12, Fúria de Sangue 20.
- A mana dele se chama **fúria** (`MANA`), barra laranja; cada acerto do Espadão devolve 4%.
- Modelo em `ferramentas/thrakar.txt`, poses das skills em `hab.py`. Teste: `ferramentas/testa_thrakar.py`.

## Montarias, voo, bolsas e sombra do dragão (23/dez/2026)

- O dono achou as montarias e os bichos de viagem feios: refeitos em `ferramentas/montaria.py` (corpo de volumes fundidos com `skimage`, pelagem em mechas, penas em camadas, arreios). `python3 montaria.py <nome> [t]`; todas: `filam.sh`. O `fera.py` continua valendo para os outros bichos.
- A montaria lendária dos pergaminhos é uma **raposa azul e branca** (`raposag`), não um lobo. O id `redea_lobo_saber` ficou igual por causa dos saves. Ela é entregue sozinha quando o jogador acha os 78 pergaminhos.
- Bolsas: `S.bls` (4 espaços), itens `ty:'bag'` com `vg` (4, 8, 12, 18); a mochila tem 40 (`VGM`), total em `VG()`. Vendidas por mercadores e deixadas por chefes.
- Sombra do dragão: `soltaDragao()` em `menu.js`; primeira em 1,5 a 3,5 min ao ar livre, depois a cada 5 a 11 min. A música `the_sky_beholds` é **só dela**; Lunária usa `whispers_in_the_pines`.
- Teste: `ferramentas/testa_montarias.py`.
- Cada montaria tem uma folha `<nome>_f` (direções 0, 1 e 7) só com o que fica na frente do cavaleiro; `cavaleiro()` desenha bicho, herói e depois ela. Encaixe nas 8 direções: `ferramentas/testa_encaixe.py`.

## Lista de músicas do dono (não trocar sem ele pedir) — `MUS` em `dados.js`

Morning in the Village = Vila de Ribeira · Pixel Capital = Cidade Real, Porto de Brumamar e Porto do Amanhecer · Golden Elven Forest = Folháurea (e Lunária, provisório: ele não definiu) · Ironwood Keep = Rakk'Gor · Vast Continent = mapas humanos · Sunlit Woodland Path = Bosque Dourado e florestas de elfos · Bandit Camp = salteadores · Frozen Peak = geleiras e neve · Swamp Loop = charco e pântano · Whispers in the Pines = Mata Sombria e Bosque Sombrio · Magma Cavern Pulse = Caldeira · Island Exploration = Praia das Conchas · Crimson and Gold = era a cidade dos elfos; hoje no deserto · **Final Stand = luta com chefe ou raro** · **Victory Bell = chefe morto** · **The Sky Beholds = sombra do dragão**. Confere todos os mapas: `ferramentas/testa_musicas.py`.

## Dungeons e Raids (23/dez/2026) — `masmorras.js`

- Pedido do dono: missão com ! **verde** no mapa descobre a masmorra (sem ela o portal fica selado); o primeiro chefe morto lá dentro libera no menu Dungeons e Raids (`S.dgl`), com abas Dungeons e Raids, foto à esquerda e, à direita, nome, descrição, entradas e Entrar.
- Limite: dungeon 5 por dia (renova à meia-noite), raid 2 por semana (segunda-feira), em `dgLim`/`S.dge`. Sair e voltar em até 30 min não gasta outra (`S.dgr`). Difícil abre depois de vencer: vida x1,9, dano x1,45 e artefatos `_h_`.
- Fotos em `img/dg/<id>.jpg` (640x360). As atuais são provisórias (`foto_dg.py`); o dono vai mandar as artes pelos prompts.
- Ninguém nasce atrás de prédio ou copa: `escondido()` em `sistemas.js`; confere com `testa_escondidos.py`.

## Masmorras com planta própria e chefes novos (23/dez/2026)
- `masmorra.py`: cada id tem a sua planta (listas `SALAS` e `F` com formas r/e/c/o/h/l e buracos x/y; `POC` poças, `FAI` rios de lava com ponte, `CAR` tapetes, `TRI` trilho) e tamanho próprio (`TAM`). **A última sala é sempre a do chefe** e a primeira é a entrada (sem monstros). Ver só o desenho: `PLANTA=1 python3 masmorra.py dg_x` -> `/tmp/pl_x.png`. Fila: `filad.sh`.
- `cena3d.py` usa `sensor_fit='HORIZONTAL'`: sem isso, mapa mais alto do que largo sai com a escala errada.
- Minas = túneis com trilho; Tecelã = teia em anel; Templo = praça alagada; Abadia = igreja com nave e abside; Forja = três pisos entre rios de lava; Inverno = palácio com sala do trono; Tumba = pirâmide em zigue-zague; Coral = grutas em curva; Colmeia = favos; Santuário = estrela; Necrópole = galerias em pente; Cidadela = ilhas em espiral no céu; Covil = três guardas e o ninho.
- Fotos do menu (`img/dg/<id>.jpg`) são as artes que o dono mandou em 23/dez.
- `ferramentas/chefes.py` (usa `montaria.py`): 16 chefes, cada um igual à arte do dono. `python3 chefes.py <nome> [p|t|cai|h3]`. Saídas `ch_<nome>.png` (11 colunas) e `ch_<nome>_h.png` (6 colunas da habilidade: 0-3 preparo, 4-5 golpe).
- `chefes.js`: `MAG[chefe]` = habilidades (nome, tempo, desenho). `ar()` cria área no chão (circ, anel, linha, cone; `fica` deixa poça, `pre` prende, `len` deixa lento, `puxa` puxa), `tiro()` cria projétil (`seg` persegue, `poca`, `onda`, `torn`, `bolha`). Cores por tema em `TE`. Eclipse (Nyxaros): ficar num círculo de luz.
- Teste: `ferramentas/testa_chefe.py <dg> <chefe>` fotografa cada habilidade em 4 momentos.

## Elarion, arqueiro Sanvari (23/dez/2026) — `elarion.js`

- Classe `arqueiro` (`AQ`), save `pa40_save_arqueiro`, começa em Folháurea. Folhas `ela0` (inicial: a arte verde do dono, `arqueiro_ini`) e `ela` (nível 20: carmesim e ouro, `arqueiro`).
- **As duas habilidades que o dono pediu**: B Flecha de Energia (atravessa todos em linha) · X Rede Mágica (prende 2,5 s). A Tiro de Arco. Depois: Chuva de Flechas 5, Olhar de Falcão 8, Salto Élfico 12, Espírito da Fênix 20.
- Modelo em `ferramentas/elarion.txt`: arco na mão esquerda, corda (`CO`) e flecha (`FL`, `FG` de energia) são curvas refeitas a cada quadro por `arco()`; a cambalhota gira a raiz (`ROLA` no `hab.py`).
- Recorte com olhos verdes: `OLHOS="x0,y0,x1,y1;..." python3 recorta.py ...` protege os olhos do corte do fundo.
- Teste: `ferramentas/testa_elarion.py` (telas) e `ferramentas/testa_elarion_combate.py` (cada habilidade passo a passo).

## Lyandra, paladina Sanvari (23/dez/2026) — `lyandra.js`

- Classe `paladina` (`LY`), save `pa40_save_paladina`, começa em Folháurea. Folhas `lya0` (inicial: couro e túnica vermelha, arte do dono, `paladina_ini`) e `lya` (nível 20: carmesim e ouro com capa, `paladina`).
- **Pedidas pelo dono**: A Golpe de Espada · B Corte Divino (lâmina de luz que atravessa) · X Escudo Divino (três escudos giram, absorvem e explodem no fim). Depois: Voo da Fênix 5 (ave que pula entre inimigos), Voto Solar 8 (cura, provoca, -30% de dano), Carga de Escudo 12, Renascer da Fênix 20.
- Modelo em `ferramentas/lyandra.txt`: `espada(p,z,plano)` na mão direita, `escudo(p,n)` na esquerda, `brilho(e)` acende a lâmina, `rastro(i,POSES,vert)` faz o risco de luz entre duas poses. Na sela, espada e escudo vão nas costas.
- Cabelo solto: em `rabo()` as mechas fecham (`fe`) quando balançam; abertas, de frente viram aba de chapéu. Orelha alta demais vira chifre de perfil (câmera de 40°).
- Talento de aparar: `aoApanhar` devolve `'aparou'` e o motor pula o dano. Asas de fogo = `asas_luz` tingida em `preparaHeroi`.
- Ícones 3 e 5 do `hab2` tiveram o cabelo loiro pintado de ruivo para combinar com ela.
- Testes: `ferramentas/testa_lyandra.py` (telas), `testa_lyandra_combate.py` (passo a passo), `testa_lyandra_talentos.py` (aparar, quebra, renascer, cura).

## Vaelor, mago arcano Sanvari (23/dez/2026) — `vaelor.js`

- Classe `arcano` (`AR`), save `pa40_save_arcano`, começa em Folháurea. Folhas `vae0` (inicial: manto vinho e capinha roxa, arte do dono, `arcano_ini`) e `vae` (nível 20: roxo, magenta e ouro, `arcano`).
- **Pedidas pelo dono**: A Tiro Arcano · B Mísseis Arcanos (setas que perseguem) · X Teleporte (para no primeiro obstáculo, nunca atravessa parede). Depois: Fenda do Vazio 5, Barreira de Prisma 8, Raio Arcano 12 (`hab_vae.png`), Ascensão Arcana 20.
- Modelo em `ferramentas/vaelor.txt`. **Manto comprido**: `manto(sw,on)` refaz a malha a cada quadro em volta das pernas (anéis; `lim_` limita quanto um anel cresce sobre o de cima, senão a barra pisca na corrida; montado = manto curto e aberto). Serve para qualquer herói de saia ou manto longo.
- De costas (direções 3, 4 e 5) o raio e as setas que acabaram de nascer são desenhados atrás dele (`costas()`).
- Testes: `ferramentas/testa_vaelor.py`, `testa_vaelor_combate.py`, `testa_vaelor_casos.py`.

## Vilas vivas, nomes, câmera e mapas (23/dez/2026, pedidos do dono)

- **Nenhum civil parado à toa, em nenhuma vila, cidade, taverna, loja ou casa** (`vida.js`): vendedor, estábulo e ponto de voo sempre têm um freguês negociando; os outros conversam de dois em dois (`pr` = parceiro, `tp` = tipo de conversa em `PROSA`) ou andam sem parar (`vidaNpc`). Balões em `vidaBaloes`. Quem passeia para quando o herói chega perto, para dar para falar.
- **Nomes** (`nomes.js`): todo NPC tem nome e sobrenome no jeito da raça (Corre-Luar, Alta-Terra, Quebra-Crânio). `SOBRE` = pessoas da história; `POVO` = moradores e guardas, sem repetir no mesmo mapa. NPC novo entra no `SOBRE`.
- **Câmera**: zoom 25% mais perto (`Z` em passos de 0,5; 2,5 na maioria dos celulares). Interiores mostram a sala inteira.
- **Botões de ação** a 78% (`#ac{transform:scale(.78)}`). Não diminuir mais: já estão no limite do dedo.
- **Minimapa** abre só a área atual (`local.js`: arrastar, pinça, saídas, casas, missões). **Menu > Mapa** abre o mapa-múndi, que arrasta com o dedo mesmo começando em cima de um lugar.
- Teste: `ferramentas/testa_vilas.py` (conta civis parados em todas as vilas).

## Estábulos (dez/2026)
- `cenarios/estabulos.py` gera `estabulos.png` (5 estilos: hum, sol, lua, orc, des) e `estabulos_i.json`. Posição em `ESTAB` (`sistemas.js`): um por vila, vendedor na frente e **uma** montaria ao lado (regra do dono).
- Árvores que atrapalhavam: `ESTAR` (tira a peça e abre a colisão) + `tira_arvore.py` (refaz o chão; originais em `antes_estabulo/`).
- Vendedores novos: Anselma (Brumamar), Nuno (Amanhecer), Karim (Sahrim). Em Folháurea, Sylvara vende aves e os cavalos que eram do Tarel. Teste: `ferramentas/testa_estabulos.py`.

## Monstros, versão 2 (dez/2026)
- Bichos: `ferramentas/fera_novo.py` (anatomia nova, lido pelo `fera.py`). Humanoides: função `trato()` do `ferramentas/bando.py`. Mesmas células, colunas e nomes de cor, então as variações por cor seguem valendo. `bando.py mob <id> [g] m` refaz só o quadro caído.
- Conferência: `ferramentas/testa_monstros.py` (os 309 monstros com a cor do jogo).
- Morte: `desfaz.js` faz o monstro caído virar pixels azul-turquesa (0,5 s caído, depois ~1 a 2,4 s). Poções: `bebe('v')` vermelho com cruzinhas, `bebe('m')` azul com gotas. Teste: `ferramentas/testa_desfaz.py`.

## Aurélia, sacerdotisa do Sol (23/dez/2026) — `aurelia.js`
- Classe `sacerdotisa` (`SA`), save `pa40_save_sacerdotisa`, começa em Ribeira. Quatro folhas: `aur0` (inicial creme e azul-marinho, arte do dono), `aur` (nível 20, branca e ouro, arte do dono), `aus` (Arauta do Sol) e `auc` (Sacerdotisa Carmesim: a luz dela fica vermelha, `tintaSA()`).
- **Skins de conquista**: `aus` e `auc` ficam trancadas até o dono escolher a conquista. É só pôr o id da conquista em `SKIN_CONQ` (`dados.js`). `podeSkin(i)`/`roupa()` aceitam qualquer número de skins em `HEROI.sp`; "Testar tudo" libera.
- Pedidas pelo dono: A Luz Dourada · B Clarão Sagrado (cone) · X Clarão Restaurador (cura). Depois: Juízo do Sol 5, Terra Santa 8, Asas da Aurora 12, Encarnação do Sol 20.
- Modelo `ferramentas/aurelia.txt` (`VA` = roupa), saia por `manto()`. Testes: `testa_aurelia.py`, `testa_aurelia_skins.py`.

## Ignara, maga de fogo (23/dez/2026) — `ignara.js`
- Classe `maga` (flag `MF`), save `pa40_save_maga`, começa em Ribeira. Roupas: `ign0` = Fagulha Errante (inicial, arte `maga_ini`), `ign` = Senhora das Chamas (nível 20, arte `maga`).
- A Seta de Fogo · B Bola de Fogo · X Escudo de Fogo · 5 Chuva de Meteoros · 8 Anel de Chamas · 12 Sopro de Dragão (segura e mira) · 20 Forma de Fênix. Árvores: Chama Protetora, Incêndio, Arcano do Fogo.
- Queimadura: `acende(m,t)` liga `m.qm`; morde a cada 0,8 s (talento `queima`). Quem cai queimando cura com `sangue`.
- Chamas, explosão, jato e bola são quadros gerados na carga por `quadros()` (pixel de verdade, sem PNG novo).
- Modelo `ferramentas/ignara.txt` (`EL` = roupa elevada): saia por `manto()`, chamas `FD`/`FE2` nas mãos, pele com sombra quente. No motor, só Kazhra e Lunara ficam transparentes na habilidade do nível 12.
- Testes: `testa_ignara.py`, `testa_ignara_sopro.py`.

## Skins de conquista do Vaelor, da Lyandra e do Dallarian (24/dez/2026)
- `vaer` = Magistrado Rubro (`arcano_sangue`), `lyae` = Paladina Estelar (`paladina_estrela`), `pal2` = Leão Carmesim (`paladino_leao`: vale a arte nova, olhos vermelhos e martelo plantado; a antiga foi trocada).
- Modelos nos mesmos textos dos heróis: `RB` em `vaelor.txt`, `ES_` em `lyandra.txt`, bloco `HR=='pal2'` em `heroi.py` (parado usa `plantado(i)`: martelo no chão, duas mãos no cabo).
- **Regra do dono:** skin Carmesim (vermelha) = vencer a raid com aquele herói (`raid`); skin Estelar (azul) = vencer as 12 dungeons com ele (`estelar`). `SKIN_CONQ` em `dados.js`, conquistas em `menu.js`; vale por herói (cada save é separado). A dos 10 capítulos fica para outra skin. Teste: `testa_conquistas_skin.py`.
- Recorte `arte_skins.py`: protege os olhos verdes (não são fundo). Teste: `testa_skins.py <classe> x x`.

## Murgash, o bruxo Gor (24/dez/2026) — `bruxo.js` + skin de ossos do Thrakar
- Classe `bruxo` (flag `BX`), save `pa40_save_bruxo`, começa em Rakk'Gor. Roupas: `bru0` Curandeiro Expulso (inicial), `bru` Senhor dos Cristais (nível 20), `brun` Arauto dos Ossos (skin de conquista). Nome e história são sugestão do Claude: o dono pode trocar.
- A Seta Sombria · B Orbe das Sombras (bola roxa) · X Dreno de Vida (canaliza ~3 s, cura por puxada, andar solta) · 5 Maldição da Agonia (pula ao matar) · 8 Almas Famintas · 12 Passo da Sombra · 20 Forma Demoníaca. Árvores: Pacto, Maldição, Almas.
- Dreno: `P.dr={m,t,k,mv,o}`; quadros 2-4 da folha `_hab` em laço (`habQuadro`). Corrupção `m.co`, maldição `m.mj`.
- `fogo.js`: `fogoKit(6 cores)` gera chama, explosão, novelo e bola em pixel (Ignara usa laranja, bruxo usa roxo).
- Thrakar `thro` = Caçador de Ossos (`orc_ossos`), marca `OS` em `thrakar.txt`. `SKIN_CONQ` de `orc_ossos` e `bruxo_negro` vazias até o dono escolher.
- Modelo `bruxo.txt` (`VA` 0/1/2): chama na mão direita, cajado na esquerda; chifres das costas presos no `CPV`. Recorte `arte_gor.py`. Teste `testa_bruxo.py`.

## Dungeons das raças, fragmentos e montarias novas (24/dez/2026)

- **4 dungeons grandes, uma por raça** (`B.dg[x].gr`), cada uma com missão verde no mapa do portal: `dg_bastilha` (humanos, Ruínas de Velmor, 18-21, Isaura), `dg_arena` (orcs, Passo das Brasas, 24-27, Drogha), `dg_observatorio` (elfos lunares, Orla Esmeralda, 27-30, Nyrelle), `dg_palacio` (elfos do sol, Mangue Assombrado, 38-41, Caerith). Dados: `ferramentas/poe_racas.py` escreve em `base.js` (pode rodar de novo). Planta e enfeites em `masmorra.py`; chefes em `ferramentas/chefes_racas.txt` (carregado por `chefes.py`): perjuro, quebracla, eclipsada, regente. Magias em `chefes.js`.
- Com elas, a skin **Estelar** pede as **16** dungeons.
- **Fragmentos** (`frag.js`): regra do dono (26/dez): quanto mais rara a peça, mais fragmentos (`FR_Q`: **10 rara, 15 épica, 20 lendária**), para skins e montarias. Caem do chefe final, **um só por entrada** (`S.dgr.fr`). Equilíbrio (26/dez, o dono deixou o Claude decidir): `FR_CH` 20% normal, 30% difícil, 60% raid; garantido na 5ª entrada seguida sem nada (`FR_SECO`, `S.frz`); até 3 por dia (`FR_DIA`, `S.frd`), para não valer a pena repetir dungeon fácil; quem já foi começado tem mais chance; na dungeon das montarias 70% é montaria. Simulação: `testa_drop.py`. Ficam em `S.fr` (não ocupam a bolsa) e aparecem na Coleção: selo "3/10" na miniatura, barra na plaquinha e botão Combinar. `migraFr()` passa saves antigos e entrega a peça a quem já tinha o total velho (10 skin, 15 montaria).
- `SKIN_CONQ` decide como cada roupa libera (`modoSkin`). O Thrakar não tem mais o Javali: a 2ª roupa dele é a Carmesim (raid) e ele ficou sem roupa de nível 20 (`NVS=0`; no `front.js`, `s20:1`).
- A Coleção sempre mostra **Como conseguir**, para skin e montaria (`comoSkin`, `comoMont`).
- **Montarias** `varano` (lagarto) e `galhado` (cervo), célula 200 px, 4 cores cada em `MONT`. A ponta acesa do chifre é a cor `brilho`; `aura()` põe a luz em volta.
- **Ignara azul** (`igna`): `corIgnara(1)` troca os quadros de fogo e as cores das magias; `tintaMF()` troca asas e efeitos.
- Dreno do Murgash gasta mana por segundo (`dreM`); acabou a mana, o raio solta.

**Aprendido com os fiscais (24/dez):**
- Capa de chefe: usar `capa()` de `chefes_racas.txt` (pregas presas ao tronco inclinado); chapa solta deixa a armadura furar o pano.
- `masmorra.py`: vão entre salas precisa ter mais que 1,4 (passo da grade), senão o muro não nasce e vira barreira invisível. Formas vizinhas devem se sobrepor, não só encostar.
- Nas dungeons de raça (`RACA`) os enfeites só entram com folga da parede da frente e da água (`folga`), e a lava não recebe sombra.
- Conferir mapa: montar fundo + peças e pintar a `mask` por cima em vermelho.
- Cartões `img/dg/dg_{bastilha,arena,observatorio,palacio}.jpg`: artes do dono (24/dez), 828x465. NÃO rodar `foto_dg.py` por cima delas.

**Rodada de 24/dez (manhã):**
- Thrakar: roupa do nível 20 `thrf` "Guarda de Ferro" (arte `orc_*`). Fica no índice 3 para não mexer na roupa salva de ninguém; `SKIN_CONQ.orc='nivel'` e `NVS` acha a roupa do nível 20 pelo tipo, não mais pela posição.
- Lunara: `lunl` "Rainha do Luar" (galhada, sem cajado, lua na mão) e `lunb` "Mãe do Bosque" (manto de folhas), as duas por fragmento. `frag_s.png` cresce 2 células por skin (`icones_frag.py`).
- Recorte de arte com roupa verde: usar `limpa()` de `arte_lun.py` (só mexe na beirada do fundo puro).
- Botões de luta menores e com folga mínima de 8 px na tela (`testa_botoes.py` mede); a área de toque passa 5 px do desenho.
- Magia Verde da Lunara: 0,95 → 0,82.

**Corrida (24/dez):** `corre.js`. Botão `#cr` acima do joystick (tecla Shift no PC): liga/desliga, +55% de velocidade, gasta a estamina em 3 s andando e enche em ~8 s; precisa de 25% para ligar. Barra `#be` embaixo da mana. Rastro com a folha `ALMA`, riscos de vento e poeira. Não vale montado nem como espírito.

## Sylveth, maga de gelo, e Fenric, druida feral (24/dez/2026) — `gelo.js`, `feral.js`
- Elfos lunares, os dois começam em Lunária. Modelos: `syl0`/`syl` em `lunara.txt`, `fen0`/`fen`/`fenl` em `fenric.txt`, feras em `gente/formas.py`. Ícones: `icones_lua.py`.
- **Sylveth** (`GL`): cada golpe deixa Frio; com 3 o inimigo congela e o próximo golpe estilhaça (dobro). Seta, Nova Gélida, Bloco de Gelo, Nevasca, Lança Glacial (triplo em congelado), Deslizar e Elemental (nv 20, folha `elemental_g` tingida em `ELZ`, entra na fila de desenho com k=11.5).
- **Fenric** (`FL`): `P.forma` 0 elfo, 1 tigre, 2 urso, 3 lobisomem. As formas trocam na hora (`viraForma`, interceptado em `golpe`), sem animação de conjurar. As habilidades 3, 4 e 5 mudam com a forma (`KIT`), cada forma guarda a própria recarga (`CDF`) e os próprios tempos (`TS`). Lobisomem só na Fúria da Lua Cheia (nv 20).
- **Feras sem roupa, sempre roxas como a pele dele** (pedido do dono; pantera preta com azul foi recusada). Folhas `fen_*`: célula 200, 12x16, 24 quadros por direção (0-3 parado, 4-9 corrida, 10-14 patada, 15-19 especial, 20-23 urro), pé em y=126.
- **Skin nova do Fenric:** cada skin tem feras próprias no estilo dela. Paleta nova em `PALS` de `formas.py` (`tigre_xxx`, `urso_xxx`), lobisomem novo em `fenric.txt`, e uma linha em `FERAS` no topo de `feral.js` com a chave da arte da roupa. Acrescentar as folhas em `publica.sh`.
- Ganchos em `habil.js` para outra classe que mude de forma: `viraForma, velForma, defForma, durAtk, desForma, fantForma, altoF`.
- Testes: `testa_heroi.py <classe> <roupa> <montaria>` e `testa_feral.py <roupa>`.

## Artefatos de herói, ícones de equipamento e moedas (24/dez/2026) — `heroart.js`, `equip.js`
- **Artefatos de herói:** 2 por classe (épico nv 12, lendário nv 20), definidos em `HA`. Só existem para o herói certo, crescem com o nível e mudam uma habilidade. O efeito mora no arquivo de cada herói, atrás de `AE()` (épico em uso) e `AL()` (lendário em uso).
- Queda: `HA_CH`, uma vez por entrada, do chefe final. Épico em qualquer dungeon ou raid; lendário só nas 4 dungeons das raças e nas raids. Cada tentativa sem sorte aumenta a chance seguinte. Aba Artefatos na Coleção; com `S.teste` tem botão de pegar.
- Ícones definitivos do dono: `icones_hart.py folha.png` gera `img/hart.png` (24, na ordem das chaves de `HA`, épico e lendário) e `img/bolsas.png` (pano, couro, reforçada, estrelas, mochila, moedas), com células de 192 px. O monte de moedas aparece ao lado do dinheiro por `dinJ()`.
- **Ícones de armas, luvas e elmos das dungeons:** `icones_equip.py` corta a folha do dono e gera `img/equip.png` + `equip.js` com clarão da cor da dungeon (raios na Difícil). `icones_dono.py` encaixa folhas em tiras já existentes.
- **Dinheiro:** `moeda()` devolve sinais (\ue001 ouro, \ue002 prata, \ue003 bronze); `rico()` troca por moedinha no HTML e `txtMo` no canvas. Nunca pôr `moeda()` direto em `textContent`.
- Testes: `testa_artefatos.py [classes]` (compara com e sem cada artefato), `testa_moedas.py`.

**Skins de fragmento da Sylveth e do Fenric (24/dez):** `sylg` Sacerdotisa da Lua Antiga, `sylp` Viajante das Neves (sem cajado, cristal na mão), `sylc` Dama dos Cristais (cristais nas duas mãos); `fenw` Lobo do Luar, `fenu` Guardião dos Ursos. Feras por skin em `FERAS`: `_lobo` (juba branca, marcas azuis; lobisomem `fenlw`) e `_mel` (juba castanha; `fenlu`). Skin nova também precisa entrar em `sk` do herói em `front.js` (tela Seus heróis), `SKIN_CONQ`, `FR_ART` e `icones_frag.py`.

## Cor das magias por skin, Elarion e Dallarian (24/dez/2026) — `corskin.js`
- **Regra do dono, vale para todo herói atual e futuro:** skin **Carmesim** = todas as magias em **vermelho vivo**; skin **Estelar** = todas em **azul-marinho vivo**. `corskin.js` decide por `SKIN_CONQ` (`raid`/`estelar`), então skin nova já sai certa sem código. Troca só a matiz do que o herói desenha (`desHabAr, desHabChao, leaoLuz, asas, quadroFx`) e das partículas dele; nada muda nos inimigos.
- O arco do golpe fica desenhado na folha: depois de `folha.py` rodar `luz_skin.py` (herói novo entra na lista dele).
- Elarion: `elac` Caçador Carmesim, `elae` Flecha Estelar, `elaf` Asa da Fênix e `elab` Alvorada Branca (as duas últimas por fragmento). Peças em `elarion.txt`.
- Dallarian: `pal3` Guardião das Estrelas (Estelar, capuz) e `pal4` Titã da Alvorada (fragmento). Peças em `dallarian.txt`.
- Manto comprido: `heroi.py` afasta do corpo de costas, encurta na corrida (para o pé aparecer) e recolhe na cambalhota. `DIRS=3,4,5 QF=c python3 folha.py` refaz só esses quadros (`QF` também em `hab.py`).
- Coleção: com 6 skins ou mais a lista rola de lado (`.sk4` em `jogo.html`).
- Teste: `testa_cores_skin.py classe:roupa ...`.

## Carmesim e Estelar da Kazhra, do Thrakar, do Vaelor e do bruxo (24/dez/2026) — `skins7.py`
- Kazhra `kazc`/`kaze`, Thrakar `thrv`/`thre`, Vaelor `vaen`/`vaee`, bruxo `bruc`/`brue`. `skins7.py` é lido pelo `heroi.py` logo antes de montar: parte da roupa que já existia, troca cores (`_cores`) e peças (`_troca`, `_entre`).
- As Carmesins antigas (Thrakar dos chifres vermelhos `thrc`, agora "Dente-de-Sabre"; Vaelor `vaer`, Magistrado Rubro) viraram skins de **fragmento**; a raid libera só as novas.
- Bruxo: a barra do manto sobe quando a passada abre, para as pernas aparecerem na corrida.
- Fogo na mão da Ignara Carmesim ficou vermelho vivo (`luz_skin.py`, cores chapadas).
- Artes: `arte_skins7.py` (devolve o verde dos olhos do Vaelor depois do recorte).


## Lunara Estelar e Lyandra Carmesim / Fênix Esmeralda (dez/2026) — `skins3.py`
- `lune` Guardiã Estelar (`druida_estrela`, Estelar: 16 dungeons), `lyac` Lâmina Carmesim (`paladina_carmesim`, Carmesim: raid), `lyaf` Fênix Esmeralda (`paladina_fenix`, 10 fragmentos, `FR_ART` 15).
- A roupa de nível 20 da Lyandra (`lya`) passou a se chamar **Fênix Escarlate**, para não confundir com a regra das Carmesins.
- Artes recortadas com `arte_skins3.py` (guarda olhos verdes e esmeraldas no recorte do fundo verde).

## Templos, vendedor de artefatos simples e estátuas novas (dez/2026) — `vilas.js`
- **Pedido do dono, vale para toda vila:** quem vende poção atende num **templo** bem diferente das casas (`TEMPLO`: um estilo por povo, `templos.py`), com placa de frasco. Na Cidade Real é a própria Catedral. Quem atendia em casa comum mudou para dentro do templo.
- **Toda vila tem barraca de artefatos simples na rua** (`BARRACA`, `bancas.py`), NPC `art_<vila>`, peças de nível 1, 4 e 8.
- **Estátuas** (`estatuas.py`): corpos dos heróis em pedra. `heroi30/pose_malha.py` exporta a pose (`HEROI=aur python3 pose_malha.py p 0 aur.npz`) para `mundo40/estatuas_malha/`. Anjo de renascer muda por povo (`anjoDe`); guardas nas ruínas/trono, chacal na tumba, forja na caldeira, rei e moça nas fontes. `ANJOF` = lugar fixo onde o mapa não tem estátua desenhada.
- As peças entram por cima do mapa pronto; `remenda.py` apaga a casa/estátua antiga do chão (originais em `mundo40/antes_vilas/`, só na máquina). **Renderizou um mapa de novo? Apagar o original dele em `antes_vilas/` e rodar `remenda.py <mapa>`.** `TIRA` = postes e enfeites que saíram da frente.
- `escondido()` agora lê também a transparência das folhas extras, e freguês/morador não é mais posto atrás de casa.


## Morgélia, o continente gelado (60 a 80) — começou em 25/dez/2026
História aprovada em `docs/CAMPANHA_GELIDA.md`. **Parte 1 no jogo:** navio (Capitã Yrsa, no Porto de Brumamar), vila Última Chama, Costa dos Ossos Brancos (60-62), Tundra do Longo Uivo (62-64), dungeon Frota Congelada, capítulos 1 e 2 (`mg_01` a `mg_14`), 10 secundárias, chefe do mundo Urgoth.
- **Dados:** `cenarios/morgelia.py` escreve mapas, gente, monstros, missões e artefatos dentro de `base.js` (pode rodar de novo à vontade; mexer nele, não no base.js). `mg:1` marca mapa/dungeon de Morgélia. Os mapas ficam em `mundo.json` na coluna 20 em diante (não rodar `mundo.py`, que apaga essa parte).
- **Regra do dono:** artefato `mg_*` e `dga_frota*` só cai em Morgélia, nunca é vendido, e lá não cai artefato velho (`ARTG` em `sistemas.js`). `NVMAX` = 80 em `dados.js`. A skin Estelar conta só as 16 dungeons de Aldren (`DG0`).
- **Código:** `morgelia.js` (golpe próprio de cada monstro, magias de chefe em `MAG`, viagem de navio). Mapa: `continente_gelo.py`. Capa de dungeon nova: `cenarios/capa_dg.py`.
- **Modelos:** `ferramentas/chefes_gelo.txt` (12 chefes) e `mobs_gelo.txt` (8 monstros), feitos por `chefes.py <nome> [mob]`. Se sair "cortado", aumentar o PX do nome.
- **Templo novo:** `templos.py norte` renderiza só ele e junta em `templos.png` (todos de uma vez estouram a memória).
- **Teste de ponta a ponta:** `ferramentas/testa_morgelia.py [missoes]`.
- **Ícones 60+:** `cenarios/icones_gelo.py folha.png` recorta a folha do dono em `img/gelo_ic.png` (30 células de 240, tamanho original).
- **Faltam:** 4 mapas (Vale da Aurora Morta em diante), 3 dungeons (Ninho das Serpes, Cripta da Rainha, Portão dos Juramentos), raid Cidadela Sem Aurora, capítulos 8 em diante.

### Parte 2 (25/dez/2026): Floresta de Vidro Frio (64-66), Campos da Geada (66-68), Lar dos Skarn, Salão do Urso Pálido (65-68)
- `cenarios/morgelia2.py` (executado por `morgelia.py`): capítulos 3 a 5 (`mg_15` a `mg_29`, com `dg_urso` no caminho da história), 10 secundárias (`mg_s11` a `mg_s20`), artefatos 64 e 66 e os conjuntos `dga_urso`. Lugares de gente e pontos de missão ficam em `morgelia_pos.json` (frações do mapa). Refez um mapa? Olhar com `ve_mapa.py <mapa>` (grade de 10%) e acertar esse arquivo.
- Ligações: tundra → vidrofrio → geada → skarn. As saídas para `aurora` e `lagofundo` já existem no desenho e ficam fechadas pela nevasca enquanto o mapa não estiver em `B.mapa` (`motor.js`); abrem sozinhas quando ele entrar.
- Gente que aparece ou vai embora com a história: `ap` e `ate` no NPC (id da missão), função `presente` em `sistemas.js`.
- Povo `skarn` (gigantes): corpos `skarn` e `skarna` (`chefes.py <nome> npc`, 12 colunas), falas e nomes próprios.
- Monstros em `ferramentas/mobs_gelo2.txt`: cervov, fiandeira, driade, ajoelhado, costurado, corvorei, skarnf, skarnx, ursop; `canta` e `ceifa` são chefes de missão. Prontos e ainda sem uso: ch_hroth, ch_elyra, ch_remendo, ch_vyrmira.
- Tundra: depois de `gera.py tundra`, rodar `congelados.py` (família congelada da `mg_12`).
- Morto virado para a esquerda ou direita usa o quadro da diagonal (parecia em pé); vale para todos os chefes. `rt` no monstro = ritmo da corrida.
- Ícones 64+: 2ª folha do dono, `icones_gelo.py folha.png gelo2_ic` -> `img/gelo2_ic.png` (células 0-15 em uso; 16-25 guardadas para o conjunto da Oficina do Costureiro, 26-29 para o Lago Sem Fundo).

### Parte 3 (25/dez/2026): Lago Sem Fundo (68-70), Penhascos das Serpes (70-72), Oficina do Costureiro (68-71)
- `cenarios/morgelia3.py`: capítulos 6 e 7 (`mg_30` a `mg_44`, com `dg_oficina` no caminho), secundárias `mg_s21` a `mg_s30`, artefatos 68 e 70, conjuntos `dga_oficina`, "A Trigésima Espada" (prêmio da `mg_35`). O Aldric fica segurando a passagem em `mg_44`: volta como Cavaleiro sem Nome no Portão dos Juramentos.
- Depois de `gera.py lagofundo` ou `gera.py serpes`, rodar `enfeites.py` (flores, caixote, bota e marcas de trenó que as missões citam).
- Monstros em `ferramentas/mobs_gelo3.txt`: lanterneiro, lanternao (chefe), carangelo, mergulha, serpeo, filhote, domador, mestre (chefe), aprendiz, caoret, pernalta.
- `testa_historia_morgelia.py`: confere se quem dá e quem recebe cada missão está presente naquele momento da história.

### Parte 4 (26/dez/2026): Vale da Aurora Morta (72-74), Ruínas da Velha Velmor (74-76), Ninho das Serpes de Osso (71-74), Cripta da Rainha (74-77)
- `cenarios/morgelia4.py`: capítulos 8 e 9 (`mg_45` a `mg_60`, com `dg_ninho` depois da 52 e `dg_cripta` depois da 59), secundárias `mg_s31` a `mg_s41`, artefatos 72 e 74, conjuntos `dga_ninho` e `dga_cripta`, prêmios `mg_apito` e `mg_chave`, 2º chefe do mundo: Lumis (`mg_lumis`, lendário `mg_lant_lumis`).
- História: os véus mostram o rei perdendo os filhos (Elin e Tor) na neve; a rainha Isaldra entrega metade da aliança e o segredo: ele só cai quando lembrar os dois nomes (usar na fase 3 da raid). Alwin conta que um cavaleiro sem nome fechou a estrada: é o Aldric (próxima parte, Portão dos Juramentos).
- Mesma pessoa em dois mapas (Seraphine, Eydis, Alwin): lista `MESMA` no fim de `morgelia.js`; quem estiver presente entrega e recebe as missões da outra.
- `gera.py`: água `aurora`, chão calçado da `velmor`, marcos novos observ, relogio, veu, casav, palacio, fonte, jardim, mesav. Depois de `gera.py velmor` rodar `enfeites.py` (cavalinho, laço, caderno). Material escuro sumindo (porta virando azul) = pôr a cor na lista `viv`.
- `masmorra.py`: ninho e cripta; enfeites ovo_s, cranio_s, costelao, sarcofago, espelho, estatua_r (peça `marmore`, senão o jogo troca pela estátua de guarda), lustre, trono_d.
- Monstros em `ferramentas/mobs_gelo4.txt`. Ícones: 3ª folha do dono, `gelo3_ic` (todos em uso).
- Prontos e ainda sem uso: ch_hroth, ch_elyra, ch_aldric, ch_ysmere, ch_malvek, ch_vharen, ch_vharen2.

## Sons de combate (25/dez/2026) — `sons.py`, `sons.js`

- `sons.py` cria os 116 sons por síntese (nada de terceiros) e grava `aventura/jogo/audio/sfx.ogg` + `sons_i.js` (início e duração de cada um). Mudou um som: rodar `python3 sons.py` e publicar.
- Nomes: `martelo/espada/machado/garras/arco` (golpe no ar), `h_*` (acerto), `t_*` (tiro), `c_*` (conjura), `b_*` (estouro), `n_*` (nota de magia), por elemento. Cada golpe tem 3 variações e muda um pouco de tom, para não repetir.
- `sfx(nome,{v,q,x,y,g})`: volume pela distância, lado esquerdo/direito e intervalo mínimo entre sons iguais. `som_()` traduz os bipes antigos dos heróis no som do elemento; em código novo usar `sfx` direto.
- `sons.js` carrega DEPOIS do `motor.js`. Teste: `testa_sons.py` (12 heróis, todas as habilidades; o contador de bipes tem que dar 0).

## Corrida firme (25/dez/2026) — `firma()` em `pala41.py`

- O dono reclamou que os heróis se jogavam para os lados correndo. Causa: o tronco inclinado para a frente girava com a passada (Z) e levava a cabeça ±0,15 m; e a cabeça ainda tombava 11° para cada lado.
- `firma()` agora prende o quadril no meio, corta o pulo pela metade, põe o topo da cabeça em cima do quadril (4 voltas de ajuste), deixa a cabeça de pé e aproxima os pés da linha do meio. Medido: topo da cabeça com 0,000 de desvio nos 8 quadros. Vale para todos os heróis, porque todos chamam `firma()`.
- Refazer só a corrida: `HEROI=x DIRS=0,1,2,3,4,5,6,7 QF=c python3 folha.py` e `QF=i python3 hab.py` (sem `DIRS` a folha sai em branco). Depois `junta.py` leva para `mundo40` só as células mudadas (as folhas de lá têm cores trocadas por `luz_skin.py`) e rodar `luz_skin.py` de novo.
- Sobrou (fiscal, 25/dez): a cabeça desce 4 a 8 px em q5 e q9 na frente. Se o dono achar que "cabeceia", em `firma()` usar a inclinação média do tronco com ~30% da variação e refazer (testar em thrv e elac).

- Ícones da parte 5 já recortados: `gelo4_ic` (30, ordem do prompt da parte 5), ainda sem uso.

## Tela de início e provador de skins (26/dez/2026)
- Início (`aventura/jogo/front.js`, `TELAS`): três imagens do dono. `titulo_aldren` desde o começo; `titulo_dragao` ao vencer a raid do dragão (conquista `raid`); `titulo_gelido` ao vencer a raid de Morgélia (conquista `raid_gelo`, CRIAR junto com a raid; e aí a conquista `raid` precisa olhar só a raid do dragão). Em Opções dá para trocar entre as ganhas (o "Testar tudo" libera a escolha). Nome em cima à esquerda, botões em fila embaixo. O dono NÃO quer heróis na frente da imagem. Botões: `cenarios/botoes_inicio.py`.
- Regra do dono: a história de cada continente leva até a raid, e o chefe final da história é o da raid.
- **61 montarias, cada uma com modelo próprio (26/dez/2026)**: `ferramentas/montarias.py <chave> [t]` (tabela `VAR`: espécie, cores e enfeites; uma função por espécie: cavalo com armaduras `manta/humano/orc/ouro/morto`, tigre, leao, lobo, raposa, urso, varano, raptor, ave, cervo, cervomago, aranha, vassoura). Fila: `filamt.sh` (~75 min). `cenarios/junta_mts.py` copia as folhas `mt_<chave>.png` e `_f` e escreve `mts.js` (`MTS`: célula, colunas, pé, altura da sela). Folha: 8 quadros de corrida + 3 de parado (respira), 8 direções. O antigo `MTIDX` com troca de cor saiu.
- **Como conseguir** (`haras.py` escreve em `base.js`; `haras.js` roda no jogo): castanho, sabres, aves e lobos nas vilas; lagartos e cervos por fragmento; **leões, aranhas, vassouras, ursos, raptores e cavalos do além** com vendedor escondido (`hr_*`): estábulo isolado e fechado no mapa, 2 missões que parecem bobas e aí o dono aparece (`ap`). Essas missões não entram na sugestão de próxima missão.
- **Reputação** (`POVOS`, `REP_NV` em `haras.js`, `S.rep`): 4 povos, cada um com a sua lista de mapas. Missão, chefe final (150), chefe (40), elite (10) e monstro (4) dão pontos. Amigo = 10% de desconto; Honrado = 2 cavalos encouraçados; Herói do Povo = os outros 2 e 20%. Save antigo recebe pelas missões já feitas (`repIni`). Tela em Menu, Reputação.
- **Montarias de conquista** (`MT_CONQ`): Corcel Encouraçado (16 dungeons no Difícil), Raposa da Mata (150 secundárias), Cervo do Crepúsculo (todos os chefes mundiais), Cervo do Coração do Mundo (Herói do Povo com os 4 povos), Raposa Espectral (pergaminhos).
- Depois de `morgelia.py`, rodar sempre `haras.py`. Testes: `testa_haras.py`, `testa_haras_mapas.py`, `testa_encaixe_montarias.py`.
- **Raridade das skins** (`rarSkin`, `SK_Q` em `frag.js`): inicial Comum, nível 20 Rara, Carmesim e Estelar Lendárias, as de fragmento pela lista (padrão Épica). A coluna do provador é agrupada por raridade. Montarias de fragmento: `MT_Q`.
- **Estábulo** (`menu.js`, `estabulo`): mesma ideia para as montarias: 17 famílias à esquerda, cores embaixo, montaria grande no palco. Artes do dono (26/dez): `img/ui/mt_<chave>.webp`, miniatura `_m.webp` e fundo `estabulo.jpg`, tudo saído de `recorta_montarias.py`. Montaria nova sem arte (`temArte`) usa o sprite do jogo ampliado sem borrar. Testes: `testa_estabulo.py`, `testa_fragmentos.py`.
- Skins (`menu.js`, função `provador`): skin em tamanho de tela no palco do salão, colorida mesmo bloqueada, rostos à esquerda, plaquinha curta à direita (o bonequinho "no jogo" foi tirado: o dono não gostou). Arrastar troca; tocar no herói esconde a interface. O dono reclamou de excesso de informação: não voltar a encher de texto.
- `paladino_corpo.png` refeito em 960 px a partir da arte original. Ainda em 640 px (sem original aqui): arcano, arqueiro, druida, maga, paladina, xama, orc_ferro, orc_ouro, sacerdotisa_carmesim, sacerdotisa_sol.

## Ajustes de 26/dez (manhã)
- **Tamanho das skins no provador:** todas têm a mesma altura do topo da cabeça ao pé, e os pés no mesmo ponto. `alinha_skins.py` tem a tabela (`T` = % da altura que é chifre, chapéu ou cajado acima da cabeça; `X` = largura) e escreve `skal.js`. **Skin nova: pôr a linha nela e rodar.** Conferir com `ferramentas/testa_skins_tamanho.py`.
- **Ícones das rédeas** (`img/mt/<chave>.png`) e **botões da tela** (`img/tela/hud_*.png`): `ferramentas/icones_montaria.py`. `hudIc(nome,tam)` desenha o botão. O de montar é sempre o mesmo ícone.
- **Dinheiro:** só o número com a moedinha de cada metal do lado; nada de quadrinho com monte de moedas.
- **Ribeira nova** (2160x1458): `TAM=2160x1458 CENTRO=.75 RAIO=.27 python3 ribeira.py`. Moita e flor não têm colisão. Não rodar `remenda.py`/`tira_arvore.py` de ribeira em cima dela.
- **Colisão:** `contorna()` (motor.js) escorrega nas quinas em vez de travar. Mapa com a colisão pintada: `ferramentas/mapa_colisao.py <mapa> <saida.png>`.
- **Comprar ou ganhar montaria:** recado no meio da tela com o nome na cor da raridade, não passa pela bolsa.

### Parte 5 (26/dez/2026): Estrada dos Joelhos Dobrados (76-78), Trono Branco (78-80), Portão dos Juramentos (77-80)
- `cenarios/morgelia5.py`: capítulos 10 e 11 (`mg_61` a `mg_80`, com `dg_portao` depois da 69), secundárias `mg_s42` a `mg_s54`, artefatos 76 e 78, conjuntos `dga_portao`, prêmios `mg_cachecol`, `mg_solcristal`, `mg_cavalinho`, 3º chefe do mundo: Hrimna (`mg_avalanche`, lendário `mg_lua_hrimna`).
- História: as juras foram assinadas pelo rei à revelia; o Aldric nunca disse sim. Vencido no portão, ele lembra pelo cachecol da Clara e volta (meio gelo, coração bate uma vez por minuto). A coroa ficou pronta com 17 espadas e um buraco. A Ilse guarda a cantiga de ninar do rei (usar na raid). O cavalinho do Tor e o laço da Elin foram deixados no trono. A porta da Cidadela abre na raid.
- `ap1:1` no NPC: ele já aparece quando a missão do `ap` está pronta para entregar (Aldric na saída da dungeon).
- `gera.py`: marcos novos muralhaj, romaria, laje18, correntao, carrocao, cidadela, tronao, molde, espadao, coro, bandeiras; `FIXO` põe marco em lugar certo; `romeiro()` ladeia a estrada; `crescente()` desenha lua limpa. Mapas novos com 96 cores (`n=96`): com 56, pedra e madeira puxam para ferrugem.
- `masmorra.py`: portao; enfeites elmos, juras, grade, balista, brasao.
- Monstros em `ferramentas/mobs_gelo5.txt`: penitente, cavalosem, joelhado, corista, titan, espadas, muralha, besteira, mastim; chefes de missão cobrador e fundidor; avalanche.
- Teste: `ferramentas/testa_parte5.py historia|golpes|chefes`.
- **Guardados para a raid:** ícones `gl_` capareal, cetrogelo, coroalaminas, foicereal, mascorista, olhoelyra, agulhamalvek, marteloforja, meiaalianca, lacoazul; modelos ch_hroth, ch_elyra, ch_ysmere, ch_malvek e **ch_vharen3** (`ferramentas/vharen3.txt`), feito pela arte do dono de 26/dez: rei guerreiro de armadura, coroa de espadas, espadão com a aurora. É ele o chefe final. `ch_vharen` e `ch_vharen2` (o velho de manto) ficam só para a fase do homem.

- **PRÓXIMO (pedido do dono, 26/dez):** as duas raids finais têm de ser **grandes**: aumentar o Covil do dragão (`dg_covil`: mais alas, caminho e lacaios antes da Nyxaros) e fazer a Cidadela Sem Aurora já grande (uma ala por lacaio, Vharen no topo). Vharen = `ch_vharen3`, arte SEM laço na espada; falta refazer com célula 544 (a 448 corta a espada erguida), lua do peito mais visível e mais pele na frente dos ombros.

## Raids grandes: Cidadela Sem Aurora e Covil ampliado (26/dez/2026)
- **`raid.js`** cuida das raids: andares, alas, chefes que ficam mortos na mesma entrada (`S.dgr.mt`, vale 3 h), porta que só abre com os lacaios caídos e as três fases do Vharen.
- Dados em `B.mapa[m]`: `sl` (uma linha por sala: `a` ala, `m` monstros, `n` quantos, `ch` chefe), `alas` (nomes), `sobe` (porta para o próximo andar), `raiz` (andar de cima aponta para a raid dona; `dgR(id)`), `sono` (guardiões que mantêm o dragão dormindo e protegido).
- Cidadela: `dg_semaurora` (3456x2916, 13 salas, alas Ysmere, Malvek, Hroth e Elyra) e `dg_topo` (2376x2916). Entrada pela porta preta do Trono Branco (`portas` no `tronob.json`; se refizer o mapa com gera.py, pôr de novo `[1134,528,"dg"]`).
- Vharen: fase 1 `dgb_vharen` (ch_vharen3), fase 2 `dgb_coroa` (ch_coroa_), fase 3 `dgb_homem` (ch_homem). Na fase 3 a vida trava em 75, 50 e 25% até usar as três lembranças. Quem cai recomeça na fase em que estava. Elyra libertada cura uma vez por fase.
- Missões mg_81 a mg_88 e mg_s55 a mg_s58 em `morgelia6.py`; `rqs` = lista de missões exigidas juntas. Monstros em `mobs_gelo6.txt`; testes em `ferramentas/testa_raid.py golpes|luta|historia|covil`.
- Conquista `raid` olha só o Covil (skins Carmesim); `raid_gelo` olha a Cidadela (tela de início gélida).
- Câmera sobe um pouco em luta com chefe de masmorra (`camB` no motor.js). Câmera 3D do gerador fica a 70 de distância (a 30, mapa alto saía com a parte de baixo preta).
- Capas de Morgélia no menu (`img/dg`) já são as artes do dono (26/dez/2026); os cartões alinham a imagem por cima para não cortar a cabeça do chefe. Não rodar `capa_dg.py` nelas.

## Montarias da Coleção do mesmo tamanho (26/dez/2026)
Pedido do dono: todas as montarias menores e padronizadas na aba Montarias. `alinha_montarias.py` mede a área pintada de cada `mt_*.webp` e escreve `mtal.js` (`MTAL[k]=[largura, altura]` em unidades de corpo; `MTAL_M` = maior largura e altura). O palco e os botões usam a mesma escala para todas (`mede` e `mini` no `menu.js`). **Montaria nova: rodar `alinha_montarias.py` de novo.**

## 18 skins novas (26/dez/2026)
Artes do dono, recortadas por `arte_skins18.py`. Folhas novas (sempre no fim das listas de `dados.js`, para não trocar a roupa salva de ninguém):
- Dallarian `palr` Rei de Ouro (lendária), `palv` Jarl do Norte (épica) · Kazhra `kazl` Loba Branca (rara) · Thrakar `thrl` Coração da Forja (lendária) · Lyandra `lyas` Lança da Aurora (épica), `lyax` Dama do Eclipse (lendária) · Vaelor `vaez` Senhor do Eclipse (lendária), `vaed` Arauto do Dragão (épica) · Aurélia `aui` Guardiã das Escrituras (épica), `aub` Valquíria de Cristal (lendária), `auk` Peregrina do Sol (rara) · Ignara `ignr` Rosa de Fogo (rara), `ignv` Feiticeira do Crepúsculo (épica) · Sylveth `sylo` Coruja da Meia-Noite (épica) · Murgash `brul` Xamã do Lobo Branco (épica) · Fenric `fene` Caçador das Constelações (**Estelar**, vencer as 16 dungeons), `fenp` Espreitador do Luar (rara), `fenx` Xamã da Geada (lendária).
- Todas por fragmento, menos a Estelar do Fenric. Ícones: `icones_frag.py` (`frag_s.png` agora tem 66 células; skin nova aumenta o 66 em `frag.js` e no script).
- Feras: `tigre|urso_estr|pant|gelo` em `formas.py` e lobisomens `fenls`, `fenlp`, `fenlx`, sempre roxos e sem roupa.
- **Como fazer a próxima skin:** uma linha em `BASE18` (`heroi.py`: folha nova → folha parecida) e uma receita em `skins18_pecas.py`: `cores` (troca a paleta), `tira` (some com peças), `pinta` (repinta), `cab` (peças da cabeça), `add` (peças novas; ajudantes `PQ`, `CV`, `HD`, `HC`, `Q`, `QC`, `pe`, `gola`, `faixa`, `estr`) e `fim` (depois de montar: `some`, `rabo_alto`, cores da saia). Ver as peças da base: `PECAS=1 HEROI=vaer python3 dump.py`. Prova rápida: `bash prova.sh a b c` → `/tmp/prova.png`. Corte na borda: `corte18.py`. Fila: `fila18.sh`.

## 15 skins novas (27/dez/2026)
Artes do dono recortadas por `arte_skins15.py` e depois `verde15.py` (sobras de verde); receitas em `skins15_pecas.py` (mesmo formato das 18, com peças prontas: `leao_`, `lobo_`, `asa_`, `cruz_`, `crista_`, `saiote_`, `troca_`).
- **Dos 10 capítulos da história** (`historia`, uma por herói, conjunto por raça): leão `palh` `ignh` `auh` · alcateia `bruh` `thrh` `kazh` · fênix `lyah` `vaeh` `elah` · lua antiga `fenh` `lunh` `sylh`.
- **Fragmentos:** `palx` Cruzado da Noite e `lyaz` Cruzada da Noite (épicas), `aum` Santa do Sol Partido (lendária). `frag_s.png` agora tem 72 células.
- Feras da Presa da Lua Antiga: `tigre|urso_luar` e `fenlh`, roxas com juba prateada e olhos turquesa.
- Cajado que encosta na borda da célula: `GS=.92 HEROI=x DIRS=3 QF=s python3 folha.py` refaz só aqueles quadros com a arma menor (o `auh` inteiro foi feito com `GS=.92`).

## Equilíbrio e desempenho (27/dez/2026) — `equil.js`, `equilibrio/`
**Regra do dono:** chefe final e conteúdo final têm que ser desafiadores mesmo com os melhores itens do jogo.
- `equil.js` guarda tudo que regula força: faixa de poder por raridade (os itens fora da curva são trazidos para perto na abertura, sem mexer em `base.js`), bônus de conjunto, poções (40 a 50% da vida, 18 s), dano e resistência por herói (`CLD`, `CLR`), vida e dano dos monstros por nível e tipo (`MVD`, `MDN`: n, e, m, f, r, R, w) e o Difícil (`DIFV`, `DIFD`).
- **Não ajustar no olho:** `equilibrio/sim.js` é um robô que joga no motor de verdade. `bash tudo.sh saida.json 14,30,80` roda os 12 heróis e `python3 ver.py saida.json` mostra tempo/dano sofrido (em vidas), `p` = poções, `+` = fração de derrotas. Mudar `cfg.json`, `poe.py` escreve no `equil.js`. `abl.py` mede quanto vale cada habilidade e talento; `xp.cjs`, a subida de nível.
- Alvos com equipamento típico: comum 2 a 4 s; chefe de dungeon ~55 a 80 s com 1 a 3 poções; Difícil pede equipamento bom; chefe final de raid ~85 s por fase com o melhor equipamento e ~135 s no Difícil.
- XP: missão de nível bem menor que o herói rende menos (15% por nível, a partir de 4) e o XP por nível subiu até 1,6 vez.
- Não dá para usar dois artefatos iguais.
- Desempenho: o brilho (`brilho.js`) só roda quando algo foi desenhado na camada e junta as duas luzes antes de ir para a tela; nome repetido vira figura pronta (`txt`); tela de 120 Hz roda a 60. No simulador o quadro caiu de 55 para 16 a 20 ms.
- Sombra do dragão: `sombra_dragao.py`, 6 quadros de 900 px em curvas (antes, 256 px esticados 8 vezes).

## Cenários v2 (26/dez/2026): todos os assets do mapa refeitos
- **O que mudou:** árvores com folhas em escama, telhados de telhinhas, pedra com tijolo/rejunte/rachadura, madeira com veio, chão com capim desenhado no pixel, sombra nos encontros (oclusão), paredes das dungeons com friso, pilastra, nicho, corrente e pano, interiores com cortina, quadro, colcha e tapete. Vale para todos os mapas, cidades, interiores, dungeons e raids, templos, estátuas, bancas e estábulos.
- **Arquivos:** `cen.py` (materiais por tipo em `matr`, quina chanfrada, `pintar` com 7 degraus de luz, `carimba`, `oclusao`), `modelos2.py` (natureza e casa), `modelos3.py` (objetos e prédios dos povos), `modelos4.py` (ganchos automáticos, fonte, estátua, torre, ponte…). Entram sozinhos por `from kit import *`.
- **Regra de ouro:** o modelo novo NUNCA muda o mapa. `@novo(velha)` roda a função antiga muda (`Peca.CAP`), que gasta o mesmo sorteio e registra colisão, luz e porta; depois desenha com sorteio próprio. Desenho extra vai em `with quieto():`. Trocar função local de um mapa: `f=troca(f,nova)`.
- **Refazer tudo:** `bash filav2.sh <mapas>` (2 por vez, retoma por `okv2_<mapa>`; usa `LEVE=1`). Depois: `congelados.py`, `enfeites.py`, `tira_arvore.py` (com os originais novos em `antes_estabulo/`), `remenda.py` (originais novos em `antes_vilas/`).
- **Conferir:** `python3 compara.py <mapas>` (máscara, portas e entradas iguais às de `v1/`) e `node casa_vilas.cjs` (templo, barraca e estátua acham as mesmas peças).

## Vida nova no jogo (26/dez/2026, noite): placas, pedra, descanso, balões, historinhas, segredos e brilho
- **Ordem da base:** `morgelia.py` → `haras.py` → **`historias.py`** → **`comidas.py`** → `cores.py` → `node confere.cjs`. Sempre as três primeiras juntas.
- **Plaquinhas e ícones** (`placas.py` → `placas.png`, `placas_i.json`; `placas.js`): a mesma placa para cada serviço (poção, ferreiro, artefato, taverna, mercado, estábulo, grifo) e o ícone igual no minimapa e no mapa do lugar. `serv.cjs` → `serv.json` diz o serviço de cada porta; os modelos de casa mudam conforme ele.
- **Cores das missões** (`corQ` em `motor.js`): vermelha chefe mundial (`ch===3`), amarela principal (`p`), verde dungeon (`v`), azul o resto.
- **Pedra de Retorno** (`pedra.js`, ícone `pedra_ic.py`): item fixo na bolsa, 6 s de carregar, 10 min para usar de novo, marca com o taverneiro (`S.lar`). `PEDRAS` + `S.pd` já esperam outras pedras na Coleção.
- **Descanso:** sentar no banquinho da taverna e sair do jogo. Conta a partir de 1 h, 8% do nível por hora, até 10 h; vira XP em dobro dos inimigos até acabar; o próximo só 12 h depois (`DESC`).
- **Balões do herói** (`falas.js`): `FALAH[herói][acontecimento]`; chamar `dizH('evento')`.
- **Historinhas** (`hist1.txt`, `hist2.txt` → `historias.py`): 50 cadeias de 5 missões (`hx_<mapa>_<n>`), a última com um elite de nome próprio (`MOBS.el`). Formato de cada linha no topo do script.
- **Segredos** (`segredos.txt` → `segredos.py` → `segtxt.js`; `seg.js`; desenhos `seg_arte.py`): 2 por mapa, sem marca nenhuma, brilham só de perto. O lugar é sorteado por mapa entre os pontos alcançáveis a pé.
- **Efeitos** (`brilho.js` + `heroi30/efeitos.py`): `camada(f)` desenha em pixel exato e espalha a luz por cima do escuro; `camadaChao(f)` deixa a luz por baixo das pessoas; `acende(f)` repete só a luz do que fica entre as pessoas. Desliga sozinho se o celular ficar lento. Efeito novo: desenhar dentro de um dos `des*` que já passam por aí. Teste: `fx.py` (folha com todas as habilidades de cada herói).
- **Pós-processo dos cenários:** `python3 fecha.py` (faz tudo o que falta dos `okv2_` novos).
- **Comidas típicas** (`comidas.py` depois de `historias.py`; `comidas.js`, `comidas2.js`; arte do dono em `img/comidas.png`): `tip_0` a `tip_19`, uma comida e uma bebida por taverna, 30 min de jogo, uma de cada ao mesmo tempo (`S.tip`). O efeito entra nas contas por `cm('dano')` etc.
- **Outras Pedras de Retorno** (`pedras.js`, ícones `pedra_moldura.py`): 11 no total, só enfeite, aba Pedras na Coleção. Pedra nova = uma entrada em `PEDRAS` com `c` (3 cores), `m.chao/ar/clar` e a origem (`cai`, `seg`, `mis` ou `nseg`), mais uma runa no script de ícones na mesma ordem.
- **Pistas de segredo** (`psiu.js`): morador perto chama "Ei, psiu!", botão Ouvir, e a pista fica no Diário até o segredo ser achado.

## Mapas 4 vezes maiores (27/dez/2026): dobro de largura e de altura
- **Receita (`S4=1 python3 gera.py <mapa>`)**: mapas feitos por receita crescem com trilhas sinuosas, clareiras com lugares, laguinhos, bosques e canteiros. Sai em `big/`.
- **Anel (`ANEL=1 python3 <mapa>.py`, `anel.py`)**: vila e mapa feito à mão ficam iguais no miolo e ganham campo novo em volta (`ANEL=sul` para quem tem mar). O json leva `off` (quanto o miolo andou) e `mio`; `off.js`/`OFFM` corrige lugar guardado no save e `desloca()` (vilas.js) corrige templo, banca, anjo e estábulo. **Ponto fixo novo em mapa com anel precisa somar `M.off`.**
- **Fila:** `(setsid bash fila5.sh a:<vila> <mapa> ... &)`, UM render por vez (até 6 GB). Marcas `okg_`/`oka_`/`posa_`; falha em `/tmp/run/g_falhas.txt`. Depois das vilas, `python3 fechag.py`.
- **Leve no celular:** `fatia.py` corta o chão em ladrilhos de 1134x1080 e troca o recorte das peças por uma máscara de 1 bit (a cor sai do próprio chão). `mapa.js` monta tudo. Um mapa grande fica com 4 a 6 MB, menos que o pequeno de antes.
- **`anjolivre.py`** (roda dentro do `fatia.py`): se uma árvore cobre a estátua onde o herói nasce, muda a estátua para a clareira livre mais perto.
- Monstros: 2,7 vezes mais em mapa com `M.tl`.

## Tela, dungeons, interiores e tesouros (27/dez/2026, manhã)
- **Estradas:** `gera.py` com `VIA=1` grava `estr/<mapa>.npy` (distância até a estrada); mapas feitos à mão têm as ruas desenhadas em `ruas.py`. `obst.py` acusa o que está em cima, `desobstrui.py` tira e remenda o chão, `anjolivre.py` muda a estátua e grava `rua` no json; no jogo, `naRua()` impede `vaga()` e os segredos de cair na estrada.
- **Dungeons (`ESC=2 python3 masmorra.py dg_x`)**: dobro de cada lado; a planta continua nos números antigos e `poe/enf/den` multiplicam por `E`. Monstros em **bandos de 3 a 5** conforme o tamanho da sala (`povoa`). Estátua de ressurreição na primeira sala (`anjoDG`). `saida.js`: botão **Sair** no alto, dourado quando o baú foi aberto, e baús novos (`tesouro.py`: comum, difícil, raid).
- **Interiores (`dentro.py`)**: ~1,6x maiores; `desl(dx,dy)` muda um grupo de móveis de lugar sem reescrever.
- **`pista.js`** marca o que é da missão (aro, luz fraca, lupa de perto); **`rola.js`** põe barrinha em texto maior que a caixa; `brSeg` (seg.js) é o brilho dos segredos.
- **Joystick fixo** no canto (só responde a até 84 px do centro); tocar na missão da tela segue a missão, tocar de novo abre o diário.
- **Ameaça pela cor do nome** (`corAm`): vermelho +4, laranja +2, amarelo ±2, verde -3 a -5, branco -6 ou menos (não ataca). A sombra do dragão não passa na Cidade Real nem em Morgélia e para depois da raid do Covil.

## Pontos de examinar, ambulante e paz perto de NPC (27/dez)
- `examinar.js`: `lugarBom()` escolhe o lugar (alcançável, aberto, longe de água, estrada, pessoas e nada tapando); `tipoP()` escolhe o objeto pelas palavras do texto; o objeto brilha como os itens de segredo e some assim que é examinado.
- `pistas_arte.py` gera `pistas.png` + `pistas_i.json` (49 objetos). Objeto novo: bloco `novo('nome')…fim(s,'nome')` + regra em `PISTR`.
- `ambulante.js`: Zé Mochila atravessa a estrada (`M.rua`) de ponta a ponta; 13% de chance por minuto, 10 min de descanso. Loja montada em `estoque()` pelo nível do herói. Testar com `poeAmb()`.
- Monstro nunca nasce a menos de 340 de quem dá/recebe missão da história (`PRQ` em `povoa`) nem a menos de 400 da entrada ou estátua das dungeons (`afasta`).

## Recheio de dungeons e interiores (27/dez)
- `decor.js`: `DECT` diz, por dungeon, o que vai no meio (`q`), na parede do fundo (`w`), os desenhos de piso (`p`, `c`), manchas (`m`) e tapetes (`t`). É sorteado com semente fixa: sempre igual. Só põe onde sobra passagem; testar com o script de alcance (casas alcançáveis antes e depois) sempre que mudar.
- Artes: `decor_arte.py` (52 conjuntos), `moveis_arte.py` (móveis), `pisos_arte.py` (entalhes, rachaduras, tapetes, em pixel puro com transparência, servem em qualquer cor de piso).
- Interiores: `dentro.py` desenha só a sala (parede, piso, lareira, balcão); os móveis vêm de `MOVT` em `decor.js`, em unidades a partir do meio (`o` no json). Casa tem 5 jeitos, escolhidos pela porta: família, tecelã, estudioso, cozinheira, caçador.
- `remendo.py`: apaga sombra órfã ou resto de objeto do chão com um trecho parecido do próprio mapa. Depois de mexer em `big/`, a peça da `_frente` tem de ter as mesmas cores do `_fundo`, senão `fatia.py` recusa.
- Chefe de mapa a mais de 520 de NPC da história; monstro de dungeon a mais de 400 de qualquer entrada ou saída (vale para a escada da Cidadela).
- Quem regravar um mapa com `fatia` à mão tem de rodar `anjolivre.py <mapa>` depois (estátua limpa e estrada).

## Personagem esculpido em alta definição (27/dez/2026, teste no Dallarian inicial)
- `heroi30/dall_hd.py` = corpo novo (malhas contínuas com peso nos ossos, dobras, matelassê, rosto, mechas, punhos que seguem o cabo). `heroi30/pix2.py` = pintura nova (6 tons, metal com reflexo, luz de borda).
- Gerar: `HEROI=paln python3 gera_hd.py folha|hab|sela` (cerca de 35 min) → `paln2*.png` (dobro) e `paln*.png` (tamanho antigo). Teste rápido: `python3 prova_hd.py` e `gera_hd.py hab t`.
- No jogo as folhas entram como `pal0*.png`; `hd.js` lista quem está no dobro e dobra os recortes, então o resto do código continua em 138/160.
- Folha em dobro pesa 4x na memória (cerca de 130 MB o herói): só o herói do jogador, nunca monstros e povo.
- `cores.py` copia `heroi30/pal0*.png` por cima do mundo40 a cada publicação: a folha nova tem de ficar lá (`cp paln2*.png pal0*.png`; a antiga é `pal0_v1*`).
- Cabeça nova do Dallarian (arte do dono em 4 vistas, cabelo em mechas finas, sem balanço a pedido dele) gerada e publicada em 27/dez; a cabeça anterior é `dall_hd_v1.py`. Próximo: outras 8 skins nesse nível.
- Toque: o clique que aperta o botão C não vale para botões que nascem embaixo do dedo (`toqC` em `motor.js`). Gente em casas fica a 64 px ou mais (`espalhaInt` em `vida.js`).
- Bolsa: cada item guarda o quadradinho em `s[2]` (`lugares()`); `moveItem('i:3','e:0')` decide a troca e `arrastaItem()` faz o segurar e arrastar (230 ms). A lista guarda a rolagem em `pinta.y`. Os scripts dividem o mesmo escopo: função com nome repetido apaga a outra sem avisar (`arrasta` já era do menu).
- Chefes de mapa: `clareira()` escolhe lugar sem copa por cima, longe de entrada/gente e perto de estrada; `chefesAVista()` confere de novo com o mapa montado (`sistemas.js`).

## Parado, falas e balões (30/dez/2026)
- **Parado:** todo monstro e bicho tem a folha `<nome>_i.png` (4 quadros × 8 direções, mesma célula e mesmo pé da folha normal). Gerar: `python3 fera.py raposa idle`, `bando.py X idle`, `chefes.py X idle` (lista em `fila_parado.txt`). `cores.py` copia só as que são usadas e repete a célula; `folha()` carrega a `_i` junto e o desenho usa `paradaI(o)` quando `!o.an`. Monstro novo: gerar a `_i` também (o `cores.py` avisa "sem parado").
- **Falas da missão:** `falamiss.js`. `FALAM[herói]` tem frases por tipo de pedido (k caçar, b chefe, i trazer, t recado, e escoltar, d defender, o investigar), `f` para a entrega e `t_` por assunto. `pecasM(q)` monta nome, plural, gênero, lugar e quem pediu. Frase com {X} precisa servir para masculino e feminino, um ou muitos.
- **Balões:** são HTML (`#bols .bol`), por cima do jogo, com letra de 14 px. Usar `bolha(dono,texto,x,y,opacidade,cor)` a cada quadro; `bolFim()` tira os que não foram pedidos. Nunca escrever fala com `fillText` no canvas do mundo: sai serrilhado.

## Heróis low poly dentro do jogo (30/dez)

Dallarian (`pal0`) e Lyandra (`lya0`) iniciais são modelos low poly lisos. As outras skins deles e o resto do jogo ainda são pixel.

- **Fazer os quadros:** `aventura40/lowpoly/jogo/gera.py` (`HERO=dal|lya`, retoma de onde parou; `ESC=41` px do jogo por metro, 2,5x). Poses em `poses.py`. Depois `junta.py`, que monta as folhas compactas (256 cores), as peças de luz (`fx3d/`) e a tabela `lpt.js`. Folha e tabela andam sempre juntas: não interromper o `junta.py`.
- **No jogo:** `lp.js` traduz os recortes antigos (138/160) para a folha compacta, escolhe o quadro certo (`lpAgora`), sorteia o golpe (`lpSorteia`: de lado ou de cima, no máximo 2 iguais seguidos), faz a volta à guarda (`vg1`, `vg2`, `vh2`, `vh4`, `vh6`) e desenha **todos os efeitos lisos** dos dois heróis, em qualquer skin.
- **Cores dos efeitos:** paleta `C0` no `lp.js`; Carmesim e Estelar trocam sozinhas (`tinge`).
- **Brilho:** `luz` e `facho` só pintam na tela; na passada do brilho (`BR_`) entram só as peças nítidas. Se um efeito estourar em branco, mexer ali.
- `cores.py` não copia mais `pal0`/`lya0` da pasta antiga.
- `S.lpv`: marca que o modelo novo já foi mostrado uma vez para quem usava outra roupa.
- Testes: `testes/lp.py paladino 10,11,1,2,3,4,5,6 <direção>` e `testes/lp2.py paladino` (parado, corrida, montaria, morte, espírito, sentado).


## Mapas lisos, "n3" (30/dez/2026): os 64 mapas do continente no estilo novo
Pedido do dono: refazer todo o cenário (chão, água, natureza, casas, objetos) sem mexer em monstros, dungeons, interiores, missões e personagens. **Colisão, portas, saídas, luzes e lugares são os mesmos**: só a arte mudou.
- **Por que não é mais uma foto do mapa:** o jogo amplia o mapa 2,5x no celular; foto lisa sairia borrada. Agora o chão é desenhado pela placa de vídeo (`chao3.js`, WebGL num canvas à parte que é copiado para o canvas do jogo) e as peças são folhas em 2,5x. Baixa 90 MB no total em vez de 262 MB.
- **Arquivos de cada mapa:** `n3_<m>_d.png` (distâncias: R terra/estrada, G água, B calçada; 128 = beirada), `_c.webp` (cores em 4 quadros: base, estrada, água, calçada), `_s.webp` (sombras, 3 un por ponto), `_z.webp` (flores, capim, pontes e o que fica deitado), `_0.webp`... (peças). No json: `n3:{b,q,fo,dz,de,ch}`; em `pecas`, `p[8]` = folha e `p[9]` = escala.
- **Folhas avulsas** (templos, estátuas, bancas, estábulos, soltos, placas, tesouro, pistas): `<folha>_h.webp` em 2,5x (`N3H` no `motor.js`), com o desenho e as medidas de sempre.
- **Refazer** (fontes em `continente/mapas_lisos/`, trabalho em `mundo40/n3/`): `node n3/tirados.cjs` → `bash n3/tudo.sh` (roda a receita antiga com `EXTRAI=3`: não fotografa o mapa, casa cada peça do json com o objeto 3D e fotografa só o que falta em `n3/lib/`) → `python3 n3/monta.py lista` → `PARTE=0/1 python3 mundo_lp/nat5.py` (natureza na paleta de cada região) → `python3 n3/monta.py <mapa>`. Folhas avulsas: script antigo com `EXTRAI=4` e depois `n3/soltas.py`. Um mapa só: apagar `n3/ped/<m>.json` e repetir.
- `n3/orig/` guarda o json de antes: é a entrada do `monta.py`. **Nunca apagar.** Memória: 2 Blender por vez; `AM=4 DEN=1` (poucas amostras + limpeza de ruído) é 4x mais rápido e mais limpo.
- **`modelos5.py` = arquitetura dos povos:** lunares (telhado que voa, lua, prata), solares (mármore, torre fina, ouro, sol), Gor (tora, couro, presas), deserto (barro, cúpula, azulejo), porto (cal, telha turquesa, cumeeira de proa). Torre de vigia também muda por povo (`GORM`, `LUAM`, `SOLM`, `DESM`, `NEVM`). Inspiração em MMO, desenho próprio.
- **Estátuas:** corpo dos heróis low poly (`exporta_lp.py` → `estatuas_malha/lp_*.npz`), manto `manto5`, asas `asas5`.
- **Erro que se aprendeu:** faces no mesmo plano ficam pretas (cada parte da `Peca` avança um fio); cor criada por `_mat0` tem de entrar no `CSM`, senão o tom claro/escuro sai cinza.
- **Testes:** `n3.py mapa:fx,fy/...` (fotos), `n3t.py` (abre os 64: erro, folha faltando, preso), `confere.cjs`.
- **Próxima etapa:** traçado das 9 vilas (a capital já foi, ver o fim deste arquivo); monstros no estilo novo; mapa-múndi do voo; dungeons e interiores.
- **O json do mapa liso TEM de guardar o `tl`**: o jogo usa esse campo para saber que o mapa é grande (quantidade de monstros, lugar do estábulo, zoom do mapa local). Sem ele nascem 37% dos monstros.
- O fiscal apontou e ficou para a etapa do traçado: pontes amontoadas (velmor, joelhos, abismo, mata, tronob), árvore ou rochedo na frente de porta (orla_esmeralda, lunaria, folhaurea, rakkgor), casa ou torre em cima de estrada, casas sem neve na geada.

## Capital nova (31/dez/2026): traçado do zero
O dono achou o reino pequeno. A Cidade Real agora ocupa o mapa inteiro (5616x5832): rio e ponte com quatro estátuas, portão sul, bairro do comércio, praça do rei, canal com três pontes, largo da catedral, palácio no fundo da avenida, bairro militar, portões norte, leste e oeste.
- **`cidade.py` é receita própria, sem `anel.py`.** `rep(chave,função,x,y)` repete a peça pronta em outro lugar com a mesma arte: é o que segura a memória (160 MB; não passar disso). Peça que se repete não pode ter nome de `VAR` do `pecas_n3.py` ('muro' virava outro muro qualquer): por isso 'muralha' e 'muralhav'.
- **Refazer:** `EXTRAI=J python3 cidade.py` (grava `n3/orig/cidade.json`, só lugares) → `node n3/tirados.cjs` → apagar `n3/ped/cidade.json` → `EXTRAI=3 AM=4 DEN=1 bash n3/ext.sh cidade` → `python3 n3/monta.py cidade`. Se mudar o desenho sem mudar medida nem cor, apagar a arte antiga em `n3/lib/`, senão ela é reaproveitada.
- **Gente:** `npcs` da capital têm lugar fixo (fração do mapa inteiro, `off` [0,0] e `mio` do tamanho do mapa); `bairros` (json) = onde os moradores passeiam; `postos` = guardas parados. `pedra.js` leva para a praça quem tinha casa ou volta marcada na cidade velha (`S.of.cidade2`).
- `pedra` da `Peca` gira ao acaso: para escudo ou vitral chato usar `cil` deitado.

## Moradores e guardas em low poly (31/dez/2026)
Os 26 tipos de gente (moradores, lojistas, guardas de cada raça, vendedor ambulante) são modelos low poly lisos. Fontes em `aventura40/povo/` (trabalho em `/home/claude/povo5`; precisa de `/home/claude/lowpoly` e `corpo50/mov.pkl`).
- **`povo.py`:** corpo único com medidas (altura, largura, braço, barriga) e peças de roupa; cada tipo é uma linha em `TIPOS`. Cada peça tem uma **classe** (pele, cab, roupa, sob...). Tipo novo = uma linha nova.
- **Refazer:** `QUEM=dimas PARTE=0/2 python3 gera.py` (~30 s por tipo; apagar `q/<tipo>` antes) → `python3 junta.py` **sem nomes** (grava as folhas `pv_<tipo>.webp` e a tabela `povo_t.js` de todos; com nomes só regrava a folha e a tabela fica velha). Prova: `python3 ver.py dimas,rosalva`.
- **No jogo (`povo.js`):** a folha guarda o número da cor (1 byte por ponto), não a cor. A paleta é pintada com a cor de cada personagem (`c` do `npc`, senão `CORES`), então valem todas as combinações antigas. Só os quadros usados viram imagem (420 no máximo, ~20 MB).
- Clipes: `p` parado (4), `a` andando (8), `f` falando (6, toca enquanto o balão está aberto; guarda não tem).
- Teste: `gente5.py cidade,porto` (foto e lista de quem ainda está no modelo velho).
- Ainda em pixel: Elyra (raide), bichos, montarias, monstros e os outros heróis.
- **Imagem que o código lê com `getImageData` precisa de `crossOrigin='anonymous'`**: no aplicativo os arquivos vêm de outro endereço e sem isso o jogo não entra (aconteceu em 31/dez). `ferramentas/onda.sh` agora roda o `testa_apk.py` antes de publicar e não publica se algum dos 5 falhar.

## Combate dinâmico e música (31/dez/2026)
- `esquiva.js`: o herói anda enquanto ataca (golpe comum 60% da velocidade, habilidade 42%) e esquiva desde o nível 1
  (botão `#R`, etiqueta Y, teclas C/L; recarga 1,8 s; 0,38 s invulnerável). Números no objeto `ESQ`.
  O `#R` fica colado no B até a 4ª habilidade abrir; o "Falar/Ouvir" (`#C`) vai sempre à esquerda dele.
- `musica.js`: passagem suave entre mapas, volume `MV`, luta comum `MCOMB` (`MCOMB2` nos mapas que já tocam a mesma faixa).
  `final_stand` só com chefe. No iPhone o volume passa por WebAudio.
- Testes: `cenarios/ferramentas/luta12.py` (12 heróis) e `mus5.py`.

## História nova (jan/2027)
- `hist.js`: dados do pacote (missões, gente, itens, bichos) e a conversão do progresso antigo (`histMigra`, cópia em `<save>_bk1`). Carrega antes de `dados.js`.
- `hist2.js`: mecânicas das cenas: aliados (`aliado`, `ALI`), perseguição, pegadas em sequência (`o.seq`), escolhas (`q.es`), noite/chuva, objetos de colher (`PROP`, `o.pc`), gente que aparece na hora certa (`HG`), página "O que está faltando" (`pistaF`).
- `din.js`: as 6 regras do jogo dinâmico, só nos mapas de `DINM`.
- `abertura.js`: abertura jogável em 5 cenas (`AB` = estado). Nada é salvo no meio; dá para rever em Menu, História.
- Objetivos novos: `fale` (conversas em corrente, `o.ps`) e `pega` (perseguir). Lugar maior que 1 = ponto exato do mapa em px.
- `q.nvm` = nível dos inimigos da missão quando for diferente de `q.lv`.
- Robô de teste que joga sozinho: `/aventura40/cenarios/ferramentas/robo.js`, com `joga_abertura.py` e `joga_missoes.py`.
