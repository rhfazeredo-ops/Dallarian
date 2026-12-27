# Pequena Aventura

Mini World of Warcraft de celular em pixel art, câmera de cima (90°). Herói: Dallarian, o paladino.

- **Jogar no Android:** instale o APK de https://github.com/rhfazeredo-ops/Dallarian/releases/download/apk-aventura/aventura.apk
  (uma vez só — depois o jogo se atualiza sozinho pelo Supabase ao abrir).
- **Jogar no iPhone:** https://rhfazeredo-ops.github.io/Dallarian/aventura/ no Safari > Compartilhar > Adicionar à Tela de Início. App da Apple: `ios/LEIAME.md`.
- `jogo/` — o jogo (HTML5 canvas): `index.html`, `front.js` (telas de início/heróis), `game.js` (motor), `data*.js` (itens, missões,
  facções, histórias), `img/world/<região>/<x>_<y>.png` (mapas em blocos de 2048 px) e `music/`.
- `apk/` — lançador Capacitor. Ao abrir confere `versao.json` no bucket público `aventura` do Supabase
  (projeto `vopbcslkjwumphjqmlbl`); se mudou, baixa o jogo novo. Sem internet abre a cópia que vem dentro do APK.
- Publicação automática: envio ao `main` que mexe em `aventura/jogo` → workflow `aventura-jogo.yml` chama a edge function
  `publicar-aventura`, que copia só os arquivos que mudaram (em lotes) e grava `versao.json`.
  Mexeu em `aventura/apk` → workflow `aventura-apk.yml` gera o APK novo no release `apk-aventura`.
- `sincronizar.sh` copia a pasta de trabalho do jogo para `aventura/jogo`.
- Teste rápido de eventos dinâmicos: abrir com `?ev=1` (o primeiro evento aparece em 2 s).

## Cidades desenhadas do zero (dez/2026)
- Vila de Aldren e Valsanthar são desenhadas POR CÓDIGO em pixel art (`ferramentas/pixelart.py` + `pixelcity.py`), sem nenhuma imagem pronta:
  a planta do dono (`ref/`) só dá o traçado (onde fica rua, canal, casa, árvore, muralha); o visual é do jogo.
- Resolução nativa = metade (1 pixel = 2 unidades), ampliada 2x sem suavizar. Telhados de quatro águas para qualquer formato
  (águas pela distância à borda, espigões dourados), torres cônicas, copas com volume, paralelepípedo voronoi, água com ondas, meio-fio.
- Camadas: base (chão + coisas baixas) e topo `img/world/<cidade>_top/` (telhados, copas, torres, toldos, lampiões) por cima do herói.
- NPCs: só os sprites novos do dono (humanos de função e povo, elfos, soldados); NPCs sem sprite próprio usam um novo por `ALIAS` em `npcs_build.py`.

## Ícones, montarias e estradas (dez/2026)
- Ícones novos estilo WoW feitos no Pixelwright (projeto "Dallarian"): `icones_habilidades`, `icones_artefatos`, `icones_itens`.
  O download do Pixelwright é barrado pelo proxy: a folha do jogo sai da prévia (`render_preview`/resposta do `pixels_write`, ampliada em
  número inteiro) lida de volta a 1 pixel por célula. Jogo: `img/hab.png`, `img/art.png` (14 formas x 5 gemas, recoloridas por código a
  partir da safira) e `img/ico2.png` (rédeas, comida, bebida, materiais). `newIc()` no `game.js` escolhe a folha; o resto usa `icones.png`.
- Chave de `pixels_write` não diferencia maiúscula de minúscula ('a' e 'A' na mesma escrita dá erro).
- Montarias: estábulo do Rolan na frente do castelo (NPC `rolan`, `horses` = cavalos amarrados com colisão). Itens `type:'mount'`
  (`mt` = linha de `img/montarias.png`, `spd`), botão do cavalo no HUD, 1,5 s para montar, desmonta ao atacar/levar dano/voar.
  Cavalo desenhado de cima (`montaria_cavalo` no Pixelwright, `ferramentas/icones/cavalo.py`), 4 pelagens recoloridas, desenhado a 1,5x.
- NPCs humanos e elfos do tamanho do herói (`MENOR` em `npcs_build.py`); Rakk e soldados continuam maiores.
- Vila: plantação recortada fora da muralha; cercas com colisão e porteira no meio de cada lado.
- `ferramentas/estradas.py 1|2`: refaz só imagem e colisões das regiões selvagens sem árvore/pedra em cima das trilhas
  (mesmas sementes; spawns, nós e NPCs ficam como estão). `teste` confere que sem filtro a imagem sai idêntica.

## Hub novo e Maga de Fogo (dez/2026)
- Tela inicial e "Seus heróis" com fundos pintados do dono (`jogo/img/ui/titulo.jpg`, `salao.jpg`; originais em `ref/ui/`).
  O herói aparece grande, de frente, sobre o pedestal do fundo (posição calculada pelo `cover` da imagem 1914x822, pedestal em x 655, chão em y 590).
  Retratos: `img/ui/<classe>_corpo.png` e `_busto.png`, recortados do verde chapado. Brasas/vagalumes por canvas.
- Classe `maga` (Maga de Fogo; heróis prontos: criar herói = escolher Dallarian (paladino) ou Ignara (maga), nome fixo, um de cada): `window.HERO.cls`; no jogo `MAGA` troca sprites (`maga_idle/walk/attack`, montados das 4 vistas de cima
  do dono, com pés só andando), A = Seta de Fogo (projétil teleguiado), B = Bola de Fogo (explosão + queimadura 3 s),
  X = Escudo de Fogo (absorve 35% da vida por 8 s e queima quem encosta). Ícones no Pixelwright `icones_maga` (fim de `img/ico2.png`).
- Árvore de talentos própria (`TALENTS_MAGA` em `data7.js`: Fogo, Arcano, Fênix) com os MESMOS ids da do paladino, então os efeitos já funcionam.
- Animações da Ignara (`ferramentas/maga_anim.py`): as mãos de fogo são recortadas das 4 vistas (pele + chama + ouro, longe do centro)
  e movidas: balançam ao andar, vão à frente ao conjurar com a bola de fogo crescendo entre elas; parado, as chamas "respiram".

## Colisões (dez/2026)
- Botão "Mostrar colisões" saiu do menu; para testar, abrir o jogo com `?col=1`. `window.DBG(código)` comanda o jogo nos testes.
- `ferramentas/auditoria/colisao.py`: procura entradas, NPCs, coletas e monstros sem acesso a pé (BFS a partir das saídas).
  `overlay.py vila:x0,y0,x1,y1:escala` desenha a colisão por cima da cidade. `soltar.py` move monstro/coleta presos.
  `passagens.py` abre passagens na máscara das cidades (Círculo Arcano de Valsanthar estava fechado pelas galerias) —
  rodar de novo depois de `build_city.py` + `roadgrid.py`.
- Barracas do mercado agora bloqueiam. Chegada por grifo/renascer cai sempre num ponto livre e alcançável (conferido no jogo).

## Arqueiro élfico, escudo de fogo em anel, cidades vivas (dez/2026)
- Classe `ARQ` (Elarion, nome provisório): ataque básico = flecha (`shootFire('arrow')`), B = Rede Mágica (`net`, prende o alvo com `m.root`
  por 3 s, 1,2 s em chefe, + talento muralha), X = Disparo Dourado (`gold`, atravessa vários alvos). Árvore própria `TALENTS_ARQ` (precisão/natureza/sobrevivência).
  Folhas `img/arq_*.png` feitas por `ferramentas/arq_anim.py` (âncora no cabelo); ícones `ferramentas/arq_ic.py` → `img/ico2.png`.
- Escudo de fogo da Ignara = anel contínuo de 44 chamas em volta dela (`drawFireShield`).
- Ataque básico: segurar o botão repete o ataque (`atkHold`); paladino vira para o inimigo mais perto antes do golpe.
- Mapa grande abre no toque (touchstart) e fecha no X ou tocando fora (guarda de 250 ms).
- Cidades: cada NPC de vida urbana ×3; o terceiro fica parado (`still`), olha em volta e conversa. Pássaros em bando (3–7) cruzam a tela a cada 18–43 s.
- Cavalos novos (dez/2026): folha do dono 3x4 com fundo verde (`ref_ui/cavalos.png`: linhas branco, negro, alazão, caramelo; colunas parado, passo, retrato)
  → `ferramentas/cavalos.py` gera `img/montarias.png` (passo B = passo espelhado; outras direções por rotação) e troca os ícones das rédeas (células 0–3 do `ico2.png`) pelo retrato na moldura.
- Portões leste e oeste na muralha da Vila de Aldren (dez/2026): vão entre torres em y 615 e 730 da planta (`mask.HUM_SEGS`/`HUM_TORRES`,
  usados também pelo `pixelcity.py`); a planta `city/human.png` ganhou piso de pedra no lugar da torre do meio e das árvores na frente do portão
  (original em `human_sem_portoes_laterais.png`); `build_city.py` liga cada portão à estrada de fora (y da planta 672).
- Flecha nasce na ponta do arco por direção (`shootFire`, só ARQ). Mapa grande: qualquer toque fecha (touchend + click), só "Continente" abre o continente.
- Pés andando: `ferramentas/pes.py` (bota com punho dourado; pé da frente sai da silhueta, o de trás aparece atrás) usado pelo arqueiro e pela maga.
  Maga encolhida (F 0,098; o cabelo é um bloco cheio e parecia maior que os outros). Arte do salão do arqueiro: `ferramentas/arq_hub.py`.

## Continente dobrado: Vila de Ribeira e 11 mapas novos (dez/2026)
- Herói novo começa na **Vila de Ribeira** (`aldeia`), longe do castelo: Odilon, Rosalva (taverna), Tonho (ferreiro, itens iniciais), Lia (poções),
  Zeca (mercado), Dimas, Juvêncio, Sargenta Iara, Nara e Bia (grifo). Montaria só no estábulo de Aldren; lojas de Aldren ficaram com itens de nível médio.
  Tudo em `jogo/data8.js` (NPCs, lojas, grifo, taverna, moradores e 24 missões: r1–r10 da vila e n1–n14 dos mapas novos).
- Grade do continente agora 6x6 (a antiga foi +1,+1). Mapas novos: campos (fazenda do dono), riacho (ruínas com rio do dono), trigais (encruzilhada do dono),
  cume (cânion do dono), lago, cervos, charco, praia, mata, geleira, caldeira (plantas geradas). Ligações em `ferramentas/plantas/novos_mapas.py` (LIGA);
  saídas novas dos mapas antigos em `worldgen.EXTRA_OPS` (refaz com `python3 estradas.py 1`).
- Pipeline: `plantas/classes.py` (planta do dono -> grade de classes por cor) ou `plantas/gerar.py` (planta gerada) -> `plantas/planta.py` (pixel art:
  lavouras em talhões, água com margem, ponte onde a trilha cruza água, penhascos com face e sombra, copas na camada de cima, casas pelos telhados da planta;
  nada fica em cima da trilha) -> `novos_mapas.py` grava no world.json -> `plantas/agua_mask.py` (água dos mapas antigos pela cor) -> `city/roadgrid.py` -> `tiles.py` -> `lights.py`.
- No jogo: `R.water` (células de 16, kind agua/gelo/lava) anima ondinhas, brilhos, bolhas de lava e sombras de peixe que fogem do herói (`drawWater`, `updFish`);
  bichinhos por região (`BICHOS`, `bichosDaRegiao`): coelho, esquilo, sapo, pato (na água), cervo, galinha (vila), raposa, lagartixa — andam, pulam e fogem.
- Vila de Ribeira com telhado de palha: `pixelart.palha(mask)` (volume com luz de cima-esquerda, fios descendo pela água, cumeeira amarrada, beiral desfiado).
- Velocidade a pé 115 (era 74); cavalos +80/+80/+95/+130%. Pés de código tirados do arqueiro e da maga (esperando folha de andar desenhada); passo deles a 10 fps.
- Chão caprichado (dez/2026): os 10 mapas selvagens antigos de Aldren foram redesenhados com o `planta.py` (`plantas/refazer_antigos.py`: tipos novos
  campo/savana/desfiladeiro/ruinas no `gerar.py`, biomas savana/seco). Monstros, chefes, recursos e NPCs mantidos (movidos para a célula livre mais perto;
  NPCs e chefes ganham clareira). NÃO usar mais o `estradas.py` nesses mapas. Estradas da planta refeitas pelo esqueleto (largura constante, sem pontas
  soltas), saídas ligadas à rede principal, ponte onde cruza água, ponte para a ilha do Lago Espelhado, casas nunca sobre água, manchas, tufos, sulcos de roda e espuma.
- Heróis com arte nova vista de cima a 90°: `arq_cortar.py` (folha 2x2 em fundo verde) e `maga_cortar.py` (4 vistas em fundo cinza; recorte pelo fundo
  ligado à borda + máscara das mãos de fogo em `ref_ui/maga_recorte.npz`) -> `arq_anim.py`/`maga_anim.py`. Pés pelo `pes.py` só com a ponta das botas
  (arqueiro mostra só o pé de trás; o da frente fica sob o arco).

## Folháurea, a vila élfica (dez/2026)
- O arqueiro (elfo) começa em **Folháurea** (`folhaurea`, grade 6,1; `WORLD.startElfo`), vila feita por regra em `plantas/classes.vila_elfica`
  (inspirada na planta do dono `ref/plantas/elfica.png`): praça redonda com fonte de cristal, anel de rua e avenidas de pedra creme, casas vinho
  (retângulo ou oval, friso dourado e gema verde), palácio ao norte, lago em lua crescente, riacho com ponte, bosque de outono em volta.
- Ao sul, **Bosque Dourado** (`bosque_dourado`, 6,2, níveis 1–5) liga a oeste em Valsanthar (Valsanthar ganhou saída leste; refeita pelo `city/build_city.py`).
  Monstros novos desenhados por código (`ferramentas/mobs_arcanos.py`): Enguia Arcana, Faísca de Mana (com elites) e o chefe Serpe Arcana Anciã no canto sudeste.
- `jogo/data9.js`: monstros, itens, NPCs élficos (raça sanvari: Liriel, Elowen, Thalor, Nym, Sael, Vaela, Kaelis, Orien, Ilya do grifo), lojas iniciais,
  taverna, missões e1–e8 e a **Língua Comum** (`FACTIONS.humano`): o elfo nasce fluente em Sanvarês e com 0% de Língua Comum; NPC sem raça fala Língua Comum
  para ele (`npcRace`). Cartilhas no chão (`LANG_NODES` h0–h7) e de monstros de Aldren; missão e7 do Orien. Humanos nascem com Língua Comum 100%.
- Herói novo: lar e grifo iniciais = Ribeira (humanos) ou Folháurea (elfo). Eventos de horda/baú mais leves (ondas 3/4/5, baú com 4 guardiões, intervalo 200–380 s).
- Sprites dos NPCs novos (Ribeira e Folháurea) por apelido em `gpt/build.py` ALIAS / `npcsheet.js` (Ilya do grifo usa o elfo Tarel). Missões élficas e1–e16.
- Missões especiais dos chefes (`jogo/data10.js`): NPC escondido no mapa de cada chefe (`ESCONDIDOS`, posto no chão livre mais perto ao entrar no mapa,
  `freeSpot`): Bartô (Lobo Rei), Faelwen (Serpe Anciã), Ilse (Golem Ancião), Durn (Kragmor), Zahir (Sahrûn), Silas (Rei Vorath), Morwen (Nyxalra), Nema (Tyrvax).
  Missões com `esp: true` mostram ! e ? em vermelho (`npcEsp`). Chefes de mundo e pergaminhos de língua também usam `freeSpot` (mapas redesenhados).
- Chão de tileset caprichado: `pixelart.grama2` (manchas em 3 tons com borda pontilhada, tufos em V, moitinhas, trevos) e `pixelart.trilha2` (terra em 3 tons, pedrinhas com luz e sombra) em todos os mapas do `planta.py`.
- Evento raro: sombra de um dragão enorme cruzando o céu (`updDragao`/`drawDragao`, 7–17 min fora da cidade, 55% de chance; teste: `DBG('soltarDragao()')`).
- Tileset v2 (pixelart.py): água (fundura em 3 tons com pontilhado Bayer, ondinhas e brilhos), areia com ondulação de vento e conchas,
  neve com montinhos sombreados e cristais (`neve2`), trigal de espigas inclinadas (`trigo2`), horta com alface/cenoura/abóbora (`horta2`),
  terra arada em leiras (`sulcos`), lajes com chanfro, rachaduras e musgo (`lajotas2`), calçamento com luz/sombra por pedra (`pedras2`), cinzas com brasas.
  Os nomes antigos (grama, agua, areia, terra, trigo, horta, lajotas, pedras) apontam para a v2, então cidades e vilas usam tudo.
- Sombra do dragão agora usa a folha `img/dragao_sombra.png` (3 poses do ChatGPT: planando, asas em cima, asas embaixo; ref em `ref/dragao_sombra.png`).
- REGRA: nada em cima de estrada. Casas da vila procuram a posição livre mais perto (ou encolhem) fora de trilha/ponte/água (`proib` em planta.py); moinho, quintais e o acampamento também respeitam.
- Acampamento dos Salteadores (`salteadores`, grade 6,3, nível 5-9, ao sul do Bosque Dourado e a leste da Praia): planta por regras `classes.acampamento()`
  (ref `ref/plantas/acampamento_bandidos.jpg`): clareira de terra, fogueira, barracas remendadas em roda, torres de vigia, estacas, caixotes. Monstros humanos
  salteador/salteadora/brutamontes (`gpt/mobs_bandidos.py`, feitos dos sprites de NPC + arma desenhada). `lang: 'humano'` no monstro = 30% (elite 55%)
  de cair Cartilha da Língua Comum. Missões e17–e19 (Orien, Kaelis, Vaela). Dados em `data11.js`.
- Depois de rodar novos_mapas.py, rodar `city/roadgrid.py` (é ele que copia o world.json para o jogo) e `audit/passagens.py`.
- Maga menor (F=0.095 em maga_anim.py): do tamanho dos NPCs.
- Referências guardadas para próximos mapas: `ref/plantas/ruinas_mata.jpg`, `encruzilhada_flores.jpg`, `ravina.jpg` (Aldren) e `deserto_canion.jpg` (Além, terra dos orcs).
- Herói novo: Vaelor, Mago Arcano (elfo sangrento, classe `arcano`, flag `ARC` em game.js; MAGA também fica verdadeiro, então usa a base da maga).
  A = Tiro Arcano roxo; B = 3 Mísseis Arcanos (cada um 1/3 do dano da Bola de Fogo, saem abertos e buscam o alvo); X = Teleporte Arcano
  (defensiva: até 170 à frente, nunca em parede/água). Começa em Folháurea como elfo. Sprites: `gpt/arcano_cortar.py` (1 vista de cima girada) + `gpt/arcano_anim.py`; salão: `gpt/arcano_hub.py`.
- Heróis com a mesma passada curta (pés de `pes.py` com so_tras) e o mesmo andar a 10 qps; paladino 15% maior (`gpt/pal_passada.py`, originais em ref_ui/pal_antigo).
- 12 bandidos do dono (`gpt/bandidos_folha.py`, ref `ref/herois/bandidos_cima.png`): ataque com investida + corte/pancada/estocada, passada de dois pés.
  Arqueiro e besteiro atiram flechas/virotes de verdade (`mshots`, podem errar). Capitão Rubro = raro no meio do acampamento.
- Alcance máximo: flechas 260 (`ALCANCE_FLECHA`, herói e inimigo), magias 300–320; depois disso o tiro some.
- CUIDADO: comentário // no meio de uma linha com várias declarações apaga o resto (bug que travou os tiros de todos em 10/12).
- Natureza do dono (ChatGPT, `ref/natureza/arvores.png` 4x2 e `props.png` 5x3): `city/natureza.py` recorta e reduz com contorno.
  `px.copa`/`px.rocha` agora usam essas peças (árvore escolhida pela paleta do bioma; oliva/marrom = mesma forma recolorida); planta.py espalha
  arbustos, capim, samambaias, flores, cogumelos, tocos e troncos (com colisão) longe das trilhas, e taboas na beira da água. Cidades também.
- Cidade humana: cada casa vira no máximo 2 retângulos (retângulo, L ou T) via casa_simples() em pixelcity.py; pedaços de telhado com menos de 320 px da planta somem.
- Talentos do Vaelor: TALENTS_ARCANO em data11.js (Arcano, Sangue Élfico, Fenda; mesmos ids da maga). Paladino agora K=0.88 (do tamanho dos outros heróis).
- NPCs da cidade espalhados: 2x por tipo (não 3x), nascem a 160+ de distância, conversa só a dois e longe de outros, quem fica apertado sai andando.
- Músicas novas (Suno, do dono): Vila de Ribeira = morning_in_the_village, Folháurea = golden_elven_forest, Bosque Dourado = sunlit_woodland_path.
  audio.js: chave 'reg:<mapa>' dá música própria a um mapa selvagem (SND.temTrack). Folháurea agora é zona segura (safe) como a Ribeira.
- Paladino novo do dono (`ref/herois/paladino_cima.png`, 4 vistas): `gpt/pal_novo.py 0.088` gera idle/walk/attack (martelada com estrela de impacto).
- Músicas por mapa: salteadores=bandit_camp_ostinato; geleira e picos=frozen_peak; charco e pantano=swamp_loop; mata e bosque (Sombrio)=whispers_in_the_pines.
- Fanfarra de vitória (SND 'vitoria', sintetizada, melodia própria, abaixa a música 2 s) ao matar chefe, chefe de mundo ou raro.
- Músicas: caldeira=magma_cavern_pulse, praia=island_exploration, luta contra chefe/raro perto (<700) = final_stand ('boss'/'world'), dragão = the_sky_beholds (SND.oneShot, 10 s, abaixa a música do mapa; sombra dura 9,5 s).
- Ao matar chefe/raro: toca music/victory_bell.mp3 (3,7 s, do dono) por cima; com música desligada, a fanfarra sintetizada.
- Dungeons: data12.js (12, nível, região, chefe). Portal no mapa (drawPortal: arco de pedras + redemoinho na cor da dificuldade para o nível do jogador, portalSpot acha clareira), ícone ◉ colorido no minimapa, mapa da região e do continente. openDungeon = por enquanto 'em preparação'.
- NPCs das dungeons (data12.js, ids dgn_*, sprites por alias): no mesmo mapa da dungeon, ! e ? AZUL-MARINHO (npcEsp devolve a cor; esp:'dg'). Missão dg_<id> = matar o chefe dgb_<id> (provisório, sem arte) e diz o canto do mapa onde fica o portal.
- Interior das dungeons: `plantas/dungeon.py <id>` (DG dict: salões, caminho, atalhos, becos, cores, monstros, chefe) -> região dg_<id> no world.json
  (cont do continente, sem grade, `dg`, `saida`, `luzes`). Depois: city/roadgrid.py (copia o world.json) + audit/passagens.py + tiles.py.
  ATENÇÃO: o dungeon.py grava o world.json de uma vez (json.dumps antes); um erro no meio do json.dump já apagou o arquivo uma vez (restaurado do dist).
- No jogo: portal de saída no começo (e no lugar do chefe depois que ele cai), escuro fixo (dayLight a=.6) com R.luzes, nada renasce lá dentro,
  chefe (dgBoss) marca SV.dgDone e tem 35% de soltar 1 dos 5 artefatos do conjunto. Menu ◉ Dungeons: só as concluídas entram de qualquer lugar.
- Minas Esquecidas pronta com monstros provisórios (lagarto-vela, salamandra, elemental, escaravelho; chefe com sprite do golem) até a arte do dono.
- Espírito (estilo WoW): morreu -> virarFantasma(): corpo fica no lugar (SV.corpo), espírito vai à estátua do anjo mais perto (mesmo mapa,
  ou o vizinho de nível parecido). Tela azulada, monstros ignoram, sem atacar. Reviver no corpo (50% vida) ou na estátua (75%, mas SV.fraco:
  vida e dano -25% por 5 min). Estátuas (img/anjo.png, arte do dono): cidades usam a da praça; mapas selvagens com (gx+gy) par; toda dungeon logo
  depois da entrada. lugarAnjo()/temAnjo() em game.js.
- Mísseis arcanos: saem um de cada vez (0 / 0,09 / 0,18 s), fazem um arco para fora (abre ±1,3 rad) e depois vão para a frente/alvo, cada um 16 px de lado (lado -1/0/1). Morte: tela azulada mais forte (azula já durante a queda) com vinheta.
- Heroína nova: Lyandra, Paladina (elfa de espada e escudo, classe `paladina`, flag PLD; começa em Folháurea). A = golpe de espada (corpo a corpo do paladino);
  B = Corte de Luz (fx 'corteluz': ergue a espada, lâmina vertical corre ~150 à frente, acerta a faixa de 30 de largura, dano do martelo);
  X = Escudo de Luz frontal (P.escudo 2,5 s +0,5/ponto de muralha): bloqueia golpes e flechas que vêm da frente, não anda enquanto ergue.
  Sprites: `gpt/paladina.py 0.05` (1 vista girada), salão: `gpt/paladina_hub.py`. Lista de heróis do salão agora rola.
- Arte do dono aplicada: kobolds + Capataz Grosk (`gpt/mobs_cima.py kobolds`), enguia/faísca/Serpe Anciã (`gpt/mobs_cima.py bosque`; pedaços que cruzam a grade
  ficam com o dono mais perto). Ícones novos no fim de img/ico2.png (mn_elmo, mn_picareta, mn_amuleto, mn_manoplas, mn_anel, coroa_serpe) + lista ICO2.
- Ataque corpo a corpo: pega tudo num leque à frente (até 64+raio, cos>.2) ou colado (26+raio); vira para o inimigo mais perto até 130.
- Corte de Luz da paladina: linha reta de 230 no chão, inteira de uma vez, brilho dourado e faíscas; acerta entre 0,12 e 0,3 s. Paladina F=0.06.

## Chefe de dungeon e dungeons fechadas (10/12)
- `dgBossAbilities` (game.js): chefe com `dgBoss` alterna **Salto Esmagador** (círculo vermelho crescendo em volta dele, salta e cai) e **Golpe Devastador** (cone vermelho grande à frente, ângulo travado no início).
  Barra de carga em cima dele (`m.cast`), parado durante a carga; `updCast`, `drawCasts`, `dentroCast`; tremor de câmera (`tremor`) na queda. Mais rápido abaixo de 40% de vida.
- Ataque dos mobs da DG mais marcado (`gpt/mobs_cima.py`): recuo, avanço forte, giro maior, clarão do tiro, rastro do bote.
- Só dungeons com `pronta` ficam no jogo (fim do data13.js remove as outras do mapa, menu, NPCs e missões).

## Sacerdotisa Aurélia (10/12)
- Classe `sacerdotisa` (flag `SAC`, sprites `sac_*`, humana, começa em Ribeira). Sprite: `gpt/sacerdotisa.py 0.06` (vista de cima do dono, base paladina.py, cores um pouco mais vivas); salão: `gpt/sacerdotisa_hub.py`.
- A = Luz Dourada: sem projétil, surge em cima do alvo (`fireTarget(ALCANCE_LUZ=280)`, fx `luzinha`).
- B = Clarão Sagrado: cone de luz à frente (R 200, meio-ângulo .62, dano igual à bola de fogo), fx `conefx` com `sac`.
- X = Clarão Restaurador: cura 35% (+8%/ponto de `muralha`, +20% com `egide`), fx `clarao`.
- Talentos `TALENTS_SAC` (Luz, Fé, Penitência) no fim do data11.js, mesmos ids de efeito.

## Habilidades de todos os chefes e raros (10/12)
- `BOSS_SK` (game.js): cada chefe/raro tem 2–3 habilidades do catálogo, com nome próprio, em rodízio (`dgBossAbilities`, `updCast`, `drawCasts`):
  `pulo` (círculo em volta + salto), `cone` (leque grande), `investida` (faixa reta + avanço rápido), `chuva` (4–5 círculos no jogador), `leque` (linhas e 5–7 projéteis `orbe` na cor do elemento).
- Raros usam a cada ~7 s, chefes ~5,5 s; abaixo de 40% de vida, mais rápido e mais círculos/tiros. Chefes de mundo seguem com `wbAbilities`.
- Arte nova (vista de cima do dono) de 16 chefes e raros: `gpt/mobs_cima.py chefes1|chefes2|chefes3` (centro pela caixa da figura, `CENTRO_CAIXA`). Células maiores no fim do data13.js
  (golem/Vorath 208, Tyrvax 240, hidra/Mãe-Musgo/yeti/escaravelho/colosso/lorde 192) para o golpe não cortar a figura. Referências em `ref/chefes`.
- Paladina v2 (`gpt/paladina.py 0.06`): placas das pernas cortadas da arte (pareciam pés parados); pés animados de `pes.py` com passada frente/trás;
  braço da espada em camada própria (pixels à esquerda de x 585 e abaixo de y 415 na arte), girado no ombro: ±7° no passo e ±2° parada.
- Paladina v3: arte nova vista de cima do dono (sem pernas, capa e cabelo ao vento) em `ref_ui/paladina_cima.png` → `gpt/paladina.py 0.044` (braço: x < 500, y > 425; ombro 465,440). A v1 ficou em `paladina_cima_v1.png`.
- Ícones grandes dos botões (arte do dono): `gpt/icones_hab.py <folha> nome1,nome2,...` recorta os quadros do fundo verde → `img/hab2.png` (96 px) + `hab2.json`;
  a lista `HAB2` no game.js tem de seguir a mesma ordem. Já tem sac_*, pld_*, arc_*, pal_*, mag_*, arq_* (A, B, X) — todos os 6 heróis; e as 6 poções (pocao_vida1-3, pocao_mana1-3), que valem em botões, mochila, loja e no chão (`icon()` lê o tamanho da tira).

## Sons das habilidades (11/12)
- audio.js FX novos (sintetizados): heróis luz/clarao/cura (sacerdotisa), espada/corteluz/escudoluz (paladina), arcano/misseis/teleporte (Vaelor), fogo/bolafogo/escudofogo (maga),
  flecha/rede/dourado (arqueiro), martelo (paladino B); chefes carga/investida/chuva/leque. Erro dentro de um som vai para `window.__fxErr`.

## Coleção, conquistas, dificuldade, conjuntos e diário (11/12)
- Bloco novo no fim do game.js (antes de `let last`): `CONQ` (15 conquistas, cada uma dá título; algumas dão skin), `SKINS` (filtros de cor no herói, `skinFiltro()`),
  `SETS` (bônus de conjunto por peças equipadas; entra em `bonus()` quando `window.__conjOk`), `registrarAbate` (chamado no `kill`), `openColecao(aba)` e `openDiario()`.
- Save: `SV.conq`, `SV.titulo` (desenhado em cima do herói), `SV.skin`, `SV.st {kills, mortes}`, `SV.diario {mob: vezes}`, `SV.colM`, `SV.dgHard`, `SV.dgDifAtual`, `SV.dgMorreu`.
- Dungeon Difícil (libera após o Normal): mobs +60% vida e +35% dano (`mkMob`), +50% XP, artefato 60% (Normal 35%).
- Menu ganhou 🏆 Coleção (Conquistas, Títulos, Skins, Montarias) e 📖 Diário (chefes e raros; não mortos aparecem como sombra).

## As 11 dungeons restantes (11/12)
- Interiores: `plantas/dungeon.py <ids>` com os temas de `plantas/dg_temas.py` (cada um: cor do chão/rocha/breu, desenho no piso — lajotas, lava, gelo, poças, teias, musgo, veios —
  e enfeites próprios com luz: teias e casulos, pilares e poças, bancos/túmulos/velas, cristais de gelo, bigornas e braseiros, corais, cogumelos gigantes, sarcófagos e ouro,
  cristais, ossos e lápides, para-raios). Salões gerados pela semente (`gerar_saloes`), chefe no salão da direita. Depois: city/roadgrid.py, audit/passagens.py e tiles só dos dg_.
- Conteúdo: `data14.js` (carrega depois do data13): 4 monstros + chefe exclusivo por dungeon (MOBS dg_*/dgb_*), saque próprio, elemento, 5 artefatos épicos (Normal, `artefatos`)
  e 5 lendários (Difícil, `artefatosH`, +50%) por dungeon — a Minas ganhou os lendários também —, conjuntos em `DG_SETS` (game.js junta em SETS) e habilidades dos chefes em
  `BOSS_SK_EXTRA` (junta em BOSS_SK). O bloco que esconde dungeon sem `pronta` saiu do data13 e foi para o fim do data14.
- Arte provisória: `gpt/dg_provisorio.py` recolore monstros existentes (chefes 1,5x, célula 168). Ícones dos artefatos provisórios: anel/amuleto/coroa/garra/totem
  (_ametista no Normal, _topazio no Difícil). Monstro com `shoot: 'orbe'` atira bolinha na cor `cor`.
- Templo Afundado: chefe renomeado para Naj'tess, a Afogada (a Hidra do Lodo é raro do mundo).

## Ícones novos de itens (11/12)
- Tiras de ícones 96 px: hab2 (habilidades e poções), hab3 (70 artefatos: 14 formatos do dono × 5 gemas, `gpt/artefatos_gemas.py` recolore a gema branca),
  hab4 (comidas, bebidas, bolsa, pergaminho, tábua de runas, pedra de regresso), hab5 (20 exclusivos de chefes e raros do mundo, ic ex_<item>), hab6/hab7 (119 itens de monstro + 9 de missão, ic dr_<item>, ordem em ref/herois/drops_ordem.json). Trocas de ic no fim do data14. `gpt/icones_hab.py <folha> nomes [tira]` corta e grava `dist/hab_listas.js`
  (window.HAB_TIRAS), que o `newIc` do game.js usa antes dos ícones antigos. habx = tira de trabalho (formatos brancos), fica fora do jogo.
- Inventário novo (`openBags`, painel `invw`): à esquerda a janela do item (ícone grande, nome, atributos, descrição e botões), no meio os 6 artefatos e a grade de itens
  com a contagem e o dinheiro (ouro, prata, cobre) embaixo, à direita a Mochila (16 fixos) e 4 vagas de bolsa: tocar numa vaga livre lista as bolsas da mochila para equipar;
  tocar numa bolsa mostra "Tirar bolsa" (só se os itens couberem; a grade é compactada). CSS .inv3/.invdet/.invmeio/.invgrid/.invbags no index.html.
- Animações das dungeons: `gpt/dg_anim.py` (depois do dg_provisorio.py) refaz as 55 folhas provisórias com `mobs_cima.folha` (andar, ataque por tipo — corte, pancada,
  estocada, tiro, bote, magia — e pés nos humanoides). mobs_cima.py agora só roda o principal com `__main__` (pode ser importado).
- Habilidades dos chefes com efeito: aura pulsando na cor do elemento durante a carga (`corEl`), bolinha crescendo na boca no leque, coisas caindo do céu nos círculos da chuva,
  rastro colorido na investida (fx `risco`), cone na cor do elemento. Mob que atira solta um clarão na cor do tiro.

## Sequências de missões, cores do ! e ?, estátuas e postos de grifo (11/12)
- Fim do data14: missões comuns do mesmo NPC com níveis próximos (até 8) viram corrente (`req` = a anterior, título "(parte/total)", `q.seq`).
  Ficam fora: chefes (`esp`), dungeons, facções (f_*), repetíveis. 167 missões → 28 sequências com 100 missões.
- Cores (`qCor`/`npcEsp` no game.js): secundária azul #4aa8ff, dungeon verde #4ade5a, chefe do mundo vermelha #ff3b3b, principal dourada #ffd23a (`esp: 'main'`, para as futuras).
- Estátua de reviver em TODO mapa selvagem (`temAnjo`), não só nos alternados; cidades usam a da praça.
- 12 postos de grifo novos em mapas selvagens (Trigais, Desfiladeiro, Pântano, Bosque Sombrio, Caldeira, Savana, Recife, Fungos, Deserto de Vidro, Floresta de Cristal,
  Vale dos Ossos, Trono da Tempestade): `FLIGHTS.p_<mapa>`, mestre em `ESCONDIDOS` com `gryph` (posição livre calculada pela máscara/colisões do mapa, longe do portal
  e da estátua), sprite do Garrik via `NPC_IDS_EXTRA` (o game.js junta em NPC_SHEET.ids).

## Aventuras das regiões (data15.js, dez/2026)
- Cada região de Aldren (23) tem uma cadeia de 11–12 missões `av_<regiao>_<n>` (marca azul), com chefe de história (`avb_*`, com skills).
  Mecânicas: pistas, rastro (só a próxima pegada aparece), usar (acender/queimar/tocar... nos pontos), escolta (NPC anda até o destino, emboscadas, pode morrer),
  vigília (ficar no círculo X segundos com inimigos chegando), ondas, notas legíveis e ESCOLHA no fim (`SV.escolhas`). Companheiro que segue só em 5 (riacho, ruínas, picos, geleira, caldeira).
- Formato: `AV(reg, {nome, lv, comp, compAte?, sai?, conq, premio, npcs, inimigos, notas, chefe, falas, passos})`; passos = `[giver, título, texto, obj, fim, {diz}]`,
  obj: mata / coleta / pistas / nota / onda / fala / chefe (ver topo do data15.js). Recompensa final = artefato épico `av_<reg>` + conquista com título.
- Motor no game.js (`avUpd`, `avPt`, `avAchar`, companheiro `comp`, ondas `onda`). Arte provisória dos chefes: `ferramentas/av_chefes.py` (recolore + 1.35x).
- Fio condutor: o Mestre Encapuzado aparece em várias regiões (campos, trigais, cinzas, caldeira) — gancho para a história principal (marca dourada).

## História principal "A Asa do Eclipse" e a primeira RAID (data16.js, dez/2026)
- 37 missões douradas (`hs_1`..`hs_37`, `esp: 'main'`) do nível 1 ao 30 por Aldren inteira: Ribeira → Campos → Vila (Aldric e o Conselheiro Maelor)
  → Floresta → Trigais → Desfiladeiro → Valsanthar → Savana → Porto → Pântano → Costa → Vila → Bosque → Ruínas → Picos → Geleira → Cinzas → Caldeira → RAID.
  Mesmo motor das aventuras (passo com `av` = região). `sombra: 1` faz a sombra do dragão passar ao aceitar. `vai` = quem recebe a missão (qTurnIn).
- Heróis da história (não jogáveis): Comandante Aldric Valmont, Lyssa Pena-Rubra, a Arquimaga Seraphine, Thorgar Barbaferro. Vilão: Conselheiro Maelor (Mestre Encapuzado).
  As aventuras regionais já soltam pistas dele (pó de sombra, vento engarrafado, coroa de Velmor, jaula de dragão).
- RAID `covil` (Covil de Nyxaros, `DUNGEONS.covil.raid`, região dg_covil 7200x4320, 12 salões): portal no norte dos Cumes de Cinza que só aparece com a missão hs_33;
  menu "Dungeons e Raids". ~147 inimigos da ninhada (rd_*: dragonete, cuspidor, draconato, guardião de escamas, ovo que choca dragonetes `choca`, oráculo, serpe, fanático), mini-chefes Maelor, Syrith e Ignarok e o dragão Nyxaros (`esc` = escala de desenho, `invoca` = reforços a 66% e 33%, `epico` = música de chefe de mundo).
  Relíquias do Eclipse (`rel_nyx_0..5`, 6 = espaços de artefato, conjunto `nyxaros`): primeira vitória dá uma com certeza (`SV.raidRel`), depois 8% por vitória.
- Mapa: `plantas/dungeon.py covil` (aceita `tam` e `minis` no DG; tema `covil` em dg_temas.py) → city/roadgrid.py → audit/passagens.py → tiles só do dg_covil.
- Arte provisória: `ferramentas/raid_provisorio.py` recolore folhas inteiras (mantém as animações).

## Heróis aliados (game.js `ALI`, dez/2026)
- Aldric (cruzado, tanque: provoca os inimigos perto dele a cada 1 s → `m.alvo`, recebe 50% do dano) e Seraphine (druida, cura você e o Aldric, raio de luz no seu alvo).
  Lutam do seu lado nas missões da história com `aliados: [...]` (só na região da missão) e sempre dentro da raid (missão da raid ativa ou raid já feita).
  Caem com 0 de vida e levantam quando a luta acaba. Habilidades dos chefes continuam mirando você. Missões de laço: "Fogueira no Acampamento", "Sob as Estrelas", "Antes da Batalha".

## Missões dos Sanvari pelo continente (data17.js)
- 8 elfos do sol (race 'sanvari') em Bosque Dourado, Savana, Salteadores, Costa, Pradaria, Cinzas e Bosque Sombrio, 18 missões com `fl: 80`.
- Regra: sem entender a língua no `fl` pedido, a missão NEM APARECE (o botão cinza "você não entende" foi tirado). Elfo jogável já fala Sanvarês (100%).

## Heroína Druida (Lunara, elfa noturna, dez/2026)
- Classe `druida` (front.js; game.js `DRU`, `HSPR 'dru'`): começa com os elfos (ARQ_SV: Folháurea, fala Sanvarês 100%, Língua Comum 0%).
- A = magia verde (tiro `bolt` com paleta verde). B = Brotar: 2 plantas (sprite mob_planta) nascem à esquerda e à direita dela e atacam o inimigo mais perto
  por 5 s (`plantas`, `plantUpd`, `drawPlanta`; metade do tamanho do monstro planta; atacam a cada 0,5 s com 60% do ataque básico). X = Clarão Verde: cura 32% da vida (fx `clarao` com `verde`).
- Arte: `ferramentas/druida.py` (vista de cima → dru_idle/walk/attack) e `druida_hub.py` (corpo e busto da tela de heróis). Talentos `TALENTS_DRU` (data17.js).
- Ícones das habilidades ainda provisórios (ícones de outras classes com filtro de cor).
- Arte de verdade da raid (dez/2026): `ferramentas/mobs_cima.py raid` (8 monstros da ninhada) e `mobs_cima.py chefes_raid` (Maelor, Syrith, Ignarok, Nyxaros em célula 288 + esc 1.7).
  `LIMIAR` = buracos verdes pequenos dentro do desenho (o rabo do Oráculo) também viram fundo. NÃO rodar mais o raid_provisorio.py.
- Ícones da Druida: `icones_hab.py ref/druida_icones.png dru_magia,dru_brotar,dru_cura hab2`.
- Druida v2 (dez/2026): braço do cajado e mão livre em camadas (balançam no passo; no ataque ela ergue e empurra o cajado com brilho verde na ponta).
  Sons próprios em audio.js: `folha` (magia), `brotar` (plantas), `curaverde`, `espinho` (ataque das plantas).

## Línguas desligadas (dez/2026)
- `const LINGUAS = false` no game.js: todo mundo entende todo mundo (sem texto embaralhado, sem % de fluência, sem `q.fl`, sem pergaminhos de língua;
  as missões de aprender língua somem e quem dependia delas passa a depender da missão anterior). `true` volta tudo como era.
- Druida no tamanho dos NPCs: druida.py F 0.054 (antes 0.075).

## NPCs e grifos no lugar certo (dez/2026)
- `arrumarNpcs()` (ao entrar na região): grifo, mestre de grifos e NPCs parados que caíram embaixo de telhado/copa (`underTop`), dentro de parede ou na água
  vão para o chão livre mais perto (`chaoLimpo`, `lugarLivre`, `grifoOk`). O pouso do voo usa a posição corrigida do grifo.
- Colisão do herói com NPC agora é uma elipse: 26 de lado, 40 quando o herói está ACIMA do NPC (os pés do NPC não passam mais por cima dele), 22 abaixo.

## Começo da história pelos elfos (dez/2026)
- Herói elfo (ARQ_SV: arqueiro, arcano, paladina, druida) nasce em Folháurea e a história principal começa lá: `HS_ELFO` (data16.js) troca hs_1..hs_4
  (Aerin em Folháurea → Lyssa no Bosque Dourado: bosque queimado, cultistas, a Ordem Selada) e a hs_5 passa a ser dada pela `lyssa_dourado`.
  Do hs_5 em diante (Vila de Aldren, Aldric) a história é a mesma para todos. Humano continua começando em Ribeira com a Elisa.
- Tarel Crina-de-Sol (Valsanthar) vende os mesmos cavalos do Rolan (`SHOPS.tarel`, data17.js) até chegarem montarias élficas.

## Missão rastreada e seta para o objetivo (dez/2026)
- Tocar numa missão do lado direito (até 3 aparecem) escolhe a missão (`SV.foco`, marcada com ➤). Sem escolha, rastreia a primeira.
- `alvoQ(q)` acha o objetivo: NPC de entrega/fala, próxima pista, escolta, vigília/onda, ponto de spawn da missão, região onde o monstro nasce
  (centro dos spawns), nós de coleta, portal da dungeon do chefe. Em outra região, `rotaAte` (busca pelas saídas) aponta a saída certa ("Vá para X", seta azul).
- `drawAlvo`: seta dourada em volta do herói apontando o objetivo + seta pulando e área tracejada em cima dele; estrela/seta no minimapa; ★ no mapa grande.

## Visual inicial dos heróis + visual de nível 30 (dez/2026)
- `VISUAL_INI` (data17.js): por classe, `spr` (folhas img/<spr>_idle/walk/attack) e `art` (img/ui/<art>_corpo/_busto). O herói usa o visual inicial
  até o nível 30; no 30 libera o visual atual ("Lendário (nível 30)"), troca sozinho e avisa. Coleção → Skins → "Visual do herói" troca entre os dois
  (`SV.visual` = 'inicial' | 'lv30'; `aplicarVisual()` troca IM.idle/walk/attack). A tela de heróis (front.js `artOf`) mostra o visual em uso.
- Druida: `ferramentas/druida.py 0.054 ini` (vista de cima ref/druida_ini_cima.png → dru0_*) e `druida_ini_hub.py ref/druida_ini_arte.png`.
- Para um herói novo: gerar as folhas com o script dele (prefixo novo), recortar corpo/busto e acrescentar a classe em VISUAL_INI.

## Cidade Real de Aldren — a capital (dez/2026)
- A região `vila` virou a capital (7040x6400): praça da fonte no centro, 4 avenidas até portões com torres, anel de ruas, castelo no nordeste
  (fosso, ponte levadiça, pátio), catedral e cemitério no noroeste, Grande Mercado (18 barracas) no sudoeste, Rio Prata ao sul com pontes,
  Círculo Arcano a leste, campo de treino no sudeste e ~400 casas com telhados tingidos por bairro (terracota, marrom, verde, ardósia, roxo, vinho).
- Gerador: `ferramentas/city/capital.py` (traçado + peças do dono em `assets/pecas` + texturas) → `integrar_capital.py` (grava no world.json e corta os tiles).
  Tiles da capital em **WebP** (`R.ext = 'webp'`) e chão embaixo dos telhados liso (`R.flat`): o voo de grifo desenha a camada de cima junto.
- Cidade viva (`R.vida` no world.json + `data18.js`): vendedores de barraca só conversam (gritam a mercadoria e negociam com fregueses),
  pares conversando pela cidade, moradores "viajantes" que atravessam a cidade pelas ruas (roadPath), guardas parados e 6 patrulhas.
- Itens de nível alto só na capital: Forja Real (Brann, incomuns 11–57), Botica da Irmã Elena (poções superiores/supremas) e o
  Joalheiro da Coroa (Mestre Valerian, raros 20–57). As vilas seguem com o básico.
- Brann e Valerian têm estoque sorteado que muda a cada 30 minutos (`SHOPS.brann/valerian` são getters em `data18.js`, semente = meia hora atual,
  igual para todos). Brann: 8 incomuns; Valerian: 7 raros e, às vezes, uma peça épica. A janela da loja mostra "Peças novas em X min".
- Moradores: 1 por casa (`R.vida.casas` = porta de cada casa, ~416 casas → ~320 moradores na rua; antes eram 2 por casa, o dono pediu metade). Para o celular aguentar,
  morador longe do herói (>1300 x 900) não é atualizado e NPC fora da tela não é desenhado nem ilumina.
- Cachorros e gatos na capital (~220, um em cada 2 de 3 casas): `img/pet_cao1-4` (lobo repintado) e `pet_gato1-4` (pantera repintada) pelo
  `ferramentas/bichos.py`. Cachorro passeia, senta, late e às vezes segue o herói; gato senta muito, mia e foge chiando se o herói chega perto.
- Paladino ganhou visual inicial (colete de couro, túnica azul, marreta): `ferramentas/pal0.py 0.054` (uma vista de cima girada nas 4 direções,
  martelada com estrela) → `img/pal0_*`; arte do salão por `ferramentas/heroi_ini_hub.py ref/herois/paladino_ini_arte.png paladino_ini`.
  `VISUAL_INI.paladino` em data17.js. A armadura dourada vira o visual "Lendário" no nível 30.
- Regra dos moradores da capital (pedido do dono): andam espalhados (nascem espalhados, quem fica colado sai andando, empurrão leve entre quem anda,
  desviam do herói em vez de parar). Conversa é de passagem: dupla se encontra, fala um diálogo curto de `VIDA_TALK.conversa` e cada um segue,
  sem conversar de novo por 45–100 s. Compras: morador escolhe uma barraca livre, vai até ela (estado `compra`), pechincha com o vendedor
  (`VIDA_TALK.negocio`) e vai embora. Não há mais pares nem fregueses fixos.
- Script único para visual inicial de herói a partir de UMA vista de cima: `ferramentas/heroi_ini.py <ref> <prefixo> <F> [martelo|magia x y]`
  (magia = orbe/mão no ponto x,y brilha roxo e acende no ataque). Paladino: `heroi_ini.py ref/herois/paladino_ini_cima.png pal0 0.054`;
  Mago Arcano: `heroi_ini.py ref/herois/arcano_ini_cima.png arc0 0.054 magia 412 760` + `heroi_ini_hub.py ref/herois/arcano_ini_arte.png arcano_ini`.
- Setas/Mísseis Arcanos teleguiados: saem para o inimigo mais perto (qualquer direção, até 360) e, se o alvo morrer no caminho, cada míssil
  procura sozinho o próximo inimigo mais perto (`maisPerto` em game.js).
- Paladina (Lyandra) com visual inicial (couro, túnica vermelha, escudo da fênix): `heroi_ini.py ref/herois/paladina_ini_cima.png pla0 0.054`
  + `heroi_ini_hub.py ref/herois/paladina_ini_arte.png paladina_ini`. Arqueiro (Elarion): `heroi_ini.py ref/herois/arqueiro_ini_cima.png arq0 0.05 arco`
  (modo arco = puxa a corda e solta, sem girar). Maga (Ignara): `heroi_ini.py ref/herois/maga_ini_cima.png mag0 0.054 fogo 485 800 1045 800`
  (modo fogo = as duas mãos com chama laranja). Falta: sacerdotisa.

## Guerreiro Gor — 8º herói (dez/2026)
- Classe `orc` (Thrakar, orc vermelho dos Gor). Arte do dono: vista de cima em fundo transparente com o espadão separado → espada encaixada
  no punho e colada em fundo verde (`ref/herois/orc_cima.png`) → `heroi_ini.py ref/herois/orc_cima.png orc 0.056` → `img/orc_*`;
  salão: `heroi_ini_hub.py ref/herois/orc_arte.png orc`. Sem visual de nível 30 (este é o visual dele).
- A = espadão (golpe em leque como o paladino). B = Pisão Gor (racha o chão em volta, dano e atordoa: 1,3 s; chefe 0,6; chefe de mundo 0,35;
  `m.stun` + estrelinhas girando). X = Golpe Sedento (golpe pesado à frente, 1,6x dano, cura 15% da vida +4% por inimigo, máx. 30%).
- Talentos `TALENTS_ORC` (data18.js), mesmos ids do paladino. Ícones do dono `ref/herois/orc_icones.png` → `icones_hab.py ref/herois/orc_icones.png orc_golpe,orc_pisao,orc_sede hab2` (o recorte agora tapa os buracos verdes de dentro do ícone, como o brilho verde do Golpe Sedento).
- Começa em Ribeira como os humanos (o continente dos Gor é do nível 31+), com reputação Gor 3000.

## Talentos próprios de cada herói (dez/2026)
- `data19.js` → `TAL_HEROI[classe]` (3 árvores x 6 talentos por herói, nomes e temas próprios). Base (vida, defesa, dano, crítico, mana, poder)
  com nome de cada herói; o resto mexe nas habilidades daquele herói. Efeitos no game.js ("talentos singulares": `dmgClasse`, `aoAcertar`,
  `aoMatar`, `sangra` = dano por tempo em `m.dot`, `curar`).
- Únicos: paladino (Vingança da Luz, Fé Inabalável, Martelada Atordoante, Chão Abençoado); paladina (Reflexo de Espada, Lâmina Restauradora,
  No Meio da Luta, Corte Longo, Juramento Sanvari); maga (Renascer da Fênix, Queimadura, Brasa Sem Fim); arqueiro (Rede de Espinhos, Flecha Dupla,
  Longo Alcance, Primeiro Tiro); arcano (Explosão de Partida, Fluxo de Mana, Alcance Arcano, Quarto Míssil); sacerdotisa (Aura de Cura, Fervor,
  Luz que Salta, Cegueira); druida (Pele de Árvore, Raízes, Espinhos Venenosos, Jardim); orc (Bebedor de Sangue, Fúria Ferida, Sangria, Chão Tremendo).
- Saves antigos: `SV.talv = 2` zera os talentos uma vez e avisa que os pontos voltaram.
- Lojas da capital (cada vendedor na porta da loja, `porta: 1` = não vai para a rua; ícone próprio no mapa grande via `NPCS.x.icone`):
  Taverna do Javali (Hilda 🍺), Forja Real (Brann ⚔️, incomuns de dano), Armaria da Guarda (Gunnar 🛡️, incomuns de vida),
  Torre da Arcanista (Ysabel 🔮, incomuns de mana), Joalheria da Coroa (Valerian 💍, raros 20–39), Antiquário (Lady Mirabel 💎, raros e épicos 40–57),
  Botica da Irmã Elena (🧪 poções fortes), Botica do Fenwick (🧪 poções do dia a dia), Padaria do Tomé (🍞 comida e bebida),
  Costureira Lina (👜 bolsas até 14 espaços), Estábulo (Rolan 🐴). Os de artefatos trocam o estoque a cada 30 min.
- Cavalo da montaria: o galope em cutout (cavalo_galope.py) ficou feio ("parece um alien") e foi tirado; agora a passada usa só as poses inteiras do dono (parado, passo, passo espelhado) em 8 quadros, com o cavalo avançando 1 px no meio do passo. Para um galope bom precisa de mais poses desenhadas.
  8 quadros de galope (cabeça balança, rabo abana, corpo estica) usando as poses de pata que existiam; `img/montarias.png` agora tem 9 colunas
  (0 parado, 1–8 galope, ~13 qps). Base das 3 poses: `ref/montarias_3q.png`.
- Ferramentas de cutout achadas (dez/2026): Bone 2D (editor de esqueleto 2D no navegador, MIT, exporta formato Spine — dá para usar no celular),
  Skeletor (extensão de ossos para o Pixelorama), COA Tools (Blender). No nosso fluxo o cutout é feito em Python (peças + giro/deslocamento por quadro).
- **Estúdio de Recorte** (artefato do dono, slug `568c7e06-5f56-4645-946e-174865b94278`, cópia em `ferramentas/estudio_recorte/`): editor de
  animação cutout para o celular — corta peças tocando cantos, pivô, peça presa em peça, movimentos de vai-e-volta (girar, lado, frente, escala)
  e gera a folha de sprites (N quadros x 4 direções girando a vista de cima, ordem baixo/esquerda/direita/cima). "Mandar para o Claude" grava a
  folha como asset e um documento em `envios/` no banco do artefato: ler com db_list (coleção `envios`) e baixar com read_asset.
- Voo de grifo: a folha `img/grifo2.png` tinha o paladino desenhado nos quadros de voo; o cavaleiro foi apagado (costas do grifo copiadas do
  quadro parado; original em `ref/grifo2_com_paladino.png`) e o herói atual é desenhado montado em todos os quadros.
- Bichos da capital: metade (1 em cada 3 casas, ~110). Cachorro fala "Auau", gato fala "Miau".
- Grifo maior e limpo: `ferramentas/grifo_hd.py` aumenta `img/grifo2.png` 2x com Scale2x (células de 320) e limpa a franja do recorte;
  no jogo ele é desenhado a 240 px (antes 160), suavizado ao girar no voo, e o mestre dos grifos fica 95 px ao lado.
- Referências de mapa guardadas para o futuro em `ref/mapas/`: `acampamento_rio_ponte_ref1.jpg` (clareira com acampamento de mercadores,
  estrada de terra em laço, riachos que se juntam num rio com ponte de madeira, estrada de pedra, rochedos e arbustos nas bordas). Só inspiração.
- Montarias élficas: 4 tigres-dente-de-sabre (neve, cinza, noite, dourado) vendidos pela Sylvara, Domadora de Sabres, em Folháurea
  (`SHOPS.sylvara`, mt 4..7 em `img/montarias.png`, ícones no fim de `img/ico2.png`). Sprite PROVISÓRIO = pantera repintada
  (`ferramentas/tigres_prov.py`); trocar pela arte do dono quando vier (inspiração em `ref/tigre_montaria_inspiracao.jpg`, só referência).
- Regra do mundo (dono): só a Cidade Real (capital) e a vila do porto têm várias raças juntas; as outras vilas são de uma raça só.
- NPCs novos sem sprite próprio usam o de outro via `NPC_IDS_EXTRA` (data18.js); `row` não escolhe sprite.

## Porto de Brumamar refeito (dez/2026)
- Gerado por `ferramentas/city/porto.py` (mesmo esquema da capital) → `integrar_capital.py porto` (tiles webp, mapa 6400x4000).
- Baía em ferradura aberta para o sul; Cais Redondo (rosa dos ventos) no meio da água ligado ao Largo do Cais por um passadiço; píeres com navios
  (peça `navio` recortada do porto antigo); Praça do Mercado com 10 barracas; Taverna da Âncora (Bento), Armazém do Nilo, Casa do Arqueólogo (Doran),
  Peixaria da Corina, Entreposto Gor (Grukk), Tenda Élfica de Elandra, Pouso dos Grifos (Lysa), Farol no braço leste, Capela no morro.
- É vila mista: moradores humanos, elfos e Gor (`data20.js`, TOWN_LIFE.porto). Grukk e Elandra trocam o estoque a cada 30 min.
- A vida da cidade (fregueses, conversas que se dispersam, bichos) agora vale para qualquer região com `R.vivo` (capital e porto).

## Grifo e tigres com a arte do dono (dez/2026)
- Grifo: faixa de 6 poses de voo (ref/montarias/grifo_voo_dono.png) → `ferramentas/grifo_voo.py` → img/grifo2.png (6 células de 320).
  0 asas fechadas (decolagem/pouso e o grifo parado da Lysa), batida [2,3,4,1], 5 planando.
- Tigres: folha 4x4 (ref/montarias/tigres_dono.png) → `ferramentas/tigres_arte.py` → montarias mt 4..7 (4 direções = a vista de cima girada)
  e ícones das rédeas (ico2 54..57, as cabeças).
- (dez/2026, pedido do dono) Peças pequenas no tamanho natural, sem esticar: lampião .27, arbustos/roseira/pedras ~40–55 px (`PEQ` no porto.py),
  com `bloq='pe'` (disco sólido na base que o herói não atravessa). Cavaleiro montado 1,25x (era 1,45x); soldado a pé (`gd_*`) 1,15x.

## NPCs 90° do dono (dez/2026)
- Folha de 12 moradores vistos exatamente de cima (ref/npcs/npcs90_1.png): `ferramentas/npc90.py <folha> <ids> [F=.145]` acrescenta os slots
  `n90_*` no fim de img/npcs.png (braço esticado cortado: fica só a mão na ponta da manga; andando = pés de pes.py + mãos balançando ao contrário + corpo sobe 1 px;
  4 direções = vista girada). `ferramentas/npc90_ids.py` aponta todos os cid_* para eles (humanos 6, elfos 4, Gor 2). NPCs com nome mantêm o sprite antigo.
- Para rodar de novo: restaurar npcs.png/npcsheet.js anteriores (o script acrescenta no fim).
- Vendedores segurando a mercadoria e aventureiros armados: `npc90.py <folha> <ids, '-' pula> <F> inteiro` (sem mexer nos braços; só pés + corpo subindo).
  F por folha: .145 nas folhas 4x3 (1448 px), .095 na 2x2, .05 no ferreiro Gor sozinho. O dono pediu para NÃO usar: o ferreiro orc da folha vend1
  (refeito sozinho em npc90_ferreiro_gor.png = Intendente Borga) e os 3 armados da folha vend2.
- `npc90_todos.py`: tirou TODOS os NPCs antigos — a folha só tem os n90_* e cada id antigo aponta para um deles (raça + função). Lojas em data21.js
  (NPC_IDS_EXTRA), barracas usam VEND_IDS, aventureiros (AVENTUREIROS) nascem em cidades (22 na capital/porto, 5 nas vilas) e 3 em cada área do mundo
  (`spawnAventureiros`, falas AVENT_FALA). A capital ganhou `vivo: true` no world.json (vida da cidade).
- Mais 48 moradores (npcs90_hum2/gor2/lun2/san2 → n90_h2_*, n90_g2_*, n90_l2_*, n90_s2_*). data21.js monta MORADORES (H 18, Gor 14, lunares 14, Sanvari 14)
  e troca as listas do TOWN_LIFE: cada cidade fica com a raça dela; capital e porto misturados. Os cid_* do npcsheet também foram espalhados nessas listas.

## Uma cidade grande só (dez/2026, decisão do dono)
- Só a Cidade Real de Aldren é cidade grande. `ferramentas/plantas/cidades_viram_mapas.py` (usa novos_mapas.construir/planta.py):
  - Valsanthar → **Floresta de Valsanthar** (mapa selvagem de outono, níveis 6-10, faísca de mana/aranha/enguia, saídas Savana e Bosque Dourado).
  - Rakk'Gor → acampamento Gor pequeno (planta `acampamento`, bioma savana, 4800x2880) com Thrakka, Grok, Borga, Mok'Tal e Uzra; segue no continente Além.
  - Folháurea vira a casa dos Sanvari (`faction: sanvari`): recebeu Velanis, Sylvaris, Lorien (taverna Chama Rubra), Seraphine, Tarel, Ithren, Faelan,
    Caelan (agora só tratador; o voo de Valsanthar saiu) e 2 guardas na saída sul. Lunária já era pequena e ficou como vilarejo.
- Textos das missões que mandavam ir a Valsanthar apontam para Folháurea; SV.cidv=1 manda quem estava nos mapas antigos para o início.
- Tiles só dessas regiões (NÃO rodar tiles.py inteiro: apagaria os .webp da capital e do porto). roadgrid.py agora só faz a 'vila'.
- Pés dos NPCs (pedido do dono): pernas juntas (lat 3); quem segura algo ou está armado tem os pés POR BAIXO do corpo (corpo de mentira pequeno no pes.fazer). A folha foi refeita do zero com todas as folhas na mesma ordem (/tmp/alvo_ids guardou para onde cada id antigo aponta).

## Continentes juntos (dez/2026, decisão do dono)
- `ferramentas/plantas/juntar_continentes.py`: um continente só (Aldren, níveis 1–60, grade 11x8). Aldren desceu 2 linhas; Além-Mar foi 5 colunas para a direita
  (fica ao norte-leste). Mapas antigos de Além guardam `zona: 'alem'` (música de Além continua: musicMode usa R.zona || R.cont).
- Ponte por terra: Caldeira de Brasa (28-30) → N **Passo das Brasas** (29-31, desfiladeiro seco, golem de magma/salamandra) → N **Orla Esmeralda** (30-32,
  floresta, pantera/planta) → L Selva Esmeralda (30-33). Selva e Caldeira foram redesenhadas no planta.py (refazer_antigos.py selva caldeira) para ganhar as saídas novas.
- Barco: o Estrela-do-Mar do Ivo agora vai para `ilha_perdida` (ainda não existe: botão "Ilha Perdida — em breve"). A Capitã Rosa continua levando de
  Amanhecer a Brumamar pela costa. Missão q28 manda atravessar por terra e falar com a Rosa. Mapa do continente com 9+ colunas encolhe para caber (.mapg.c9).

## Ajustes (dez/2026): DG pelo menu, tamanhos, grifo, montarias
- Menu Dungeons e Raids: liberado assim que a DG é descoberta (`dgPode`: pegou a missão do NPC ou já fez), não só depois de completar. Difícil continua pedindo o Normal feito.
- Tamanhos: todos os NPCs no tamanho do herói; `NPC_SHEET.sc` dá escala por slot (Gor 1.12, aventureiros Gor 1.06, ferreiro Gor .95). Guardas não ganham mais 1.15.
- Grifo bate as asas na ordem [1,4,3,2]. Tigre menor (L=80 no tigres_arte.py).
- `ferramentas/montaria_anim.py`: passada de cavalos e tigres com o corpo avançando, cabeça acenando, ginga e rabo balançando (rodar uma vez só, depois do tigres_arte.py).
- Coleção > Montarias: prévia da montaria (de lado) no lugar do ícone, nome curto, botão Montar compacto.

## Além-Mar redesenhado (dez/2026)
- `ferramentas/plantas/refazer_alem.py`: os 11 mapas selvagens da antiga Além-Mar redesenhados no planta.py (refazer_antigos.py com TIPO novo; Recife = lago com prainhas),
  Amanhecer, Sahrim (com oásis) e Lunária (casas élficas) viram vilarejos (mapa gerado + vilarejo carimbado: praça, anel de rua, 2 anéis de casas).
  Estradas novas para o continente antigo: Passo das Brasas ↔ Porto do Amanhecer e Caldeira de Brasa ↔ Deserto de Vidro. `python3 refazer_alem.py vilas` refaz só os vilarejos.
- Vilarejos com poucos civis (no máximo 8, uma passada só); a capital continua com moradores pelas casas.
- NPCs: `NPC_SHEET.scBase = .86` (todos um pouco menores, no tamanho do herói); Gor ~.96. Elandor (lunar) usa sprite de elfa lunar.
- Tigre do tamanho do cavalo (L=66). `montaria_anim.py` sem recorte: rabo entorta linha a linha (acabou a falha perto do rabo). Rodar a partir do montarias.png sem passada (ex.: depois do tigres_arte.py).
- (dez/2026) Orc (Thrakar): nova referência `ref/herois/orc_cima2.png` = corpo do orc_cima_orig + espadão girado para a frente, preso entre os dois punhos (empunhadura de duas mãos, 70% do tamanho) → `heroi_ini.py ref/herois/orc_cima2.png orc 0.056 martelo`. Arte do salão `img/ui/orc_corpo.png` sem o pedaço de outro herói na borda direita.
- Escala dos NPCs (`NPC_SHEET.sc`): vendedores e aventureiros .8, moradores .86, Gor .86–.96, ferreiro Gor .78.

## Efeitos pixelfx (dez/2026)
- Biblioteca **pixelfx** (MIT, github.com/patch-gg/pixelfx — licença e avisos em `ferramentas/pfx/`). `ferramentas/pfx/entrada.js` escolhe os efeitos e o esbuild gera
  `jogo/pixelfx.js` (IIFE, ~200 KB): `cd pixelfx && npx esbuild <entrada.js> --bundle --format=iife --minify --outfile=jogo/pixelfx.js` (clonar o pixelfx ao lado de `pal/`).
- `jogo/pfx_jogo.js` = `PFXJ`: roda cada efeito ao vivo no seu quadro de pixels, cor desenhada normal e luz somada ('lighter'), camadas atrás/na frente dos personagens.
  `PFXJ.add(id, x, y, { pal, flip, ang, sc, max, seg: () => [x, y] (segue alguém), loop: () => cond })`. Limpa ao trocar de mapa.
- Onde já está: bolha do Escudo de Luz, Pisão Gor (ground-slam), Golpe Sedento (heavy-cleave + heal), teleporte arcano (blink-out/in), Escudo de Fogo (fire-ring),
  Clarão Verde (healing-bloom), Brotar (summon-rise), Clarão Restaurador (heal), subir de nível (blessing), crítico (crit-hit), golpe comum (hit-spark às vezes),
  morte (poof; elite/raro soul-rise; chefe big-explosion), chefes: pulo (ground-slam), cone (fire/frost-breath na cor do elemento), chuva (small-explosion), investida (heavy-landing).
- Grifo: arte nova do dono (`ref/montarias/grifo_voo_dono2.png`), batida [1,2,3,4] na ordem da folha.
- Tamanhos: `NPC_SHEET.sc` agora é medido — largura dos ombros de cada NPC levada a 41 px (a média dos heróis), Gor ×1.08.
- (dez/2026) Druida: sprite nova do dono para o visual inicial (ref/druida_ini_cima2.png, cajado atravessado na frente) → `druida.py 0.062 ini` (F maior: ombros do tamanho dos outros heróis). O nível 30 continua com druida_cima.png.
- (dez/2026) Vistas de cima novas do dono → `heroi_ini.py` com F medido para ombros de 41 px (orc 44): orc `ref/herois/orc_cima3.png orc 0.0524 martelo`,
  maga `maga_ini_cima2.png mag0 0.0568 fogo 492 545 985 850`, arcano `arcano_ini_cima2.png arc0 0.0492 magia 490 530`, arqueiro `arqueiro_ini_cima2.png arq0 0.0569 arco`.
- (dez/2026) FX do orc: golpe básico melee/sword-slash (brasa) na direção do golpe; Pisão Gor = ground-slam + nature/quake + status/stunned em cima de quem ficou atordoado (some quando o atordoamento acaba; sem os círculos antigos); Golpe Sedento = heavy-cleave vermelho + shadow/life-steal (até 2 inimigos) + cura vermelha.
- (dez/2026) Sacerdotisa ganhou visual inicial (capuz branco, cajado de sol): `heroi_ini.py ref/herois/sacerdotisa_ini_cima.png sac0 0.0568 luz 830 1045` (modo luz = brilho dourado na ponta)
  + `heroi_ini_hub.py ref/herois/sacerdotisa_ini_arte.png sacerdotisa_ini`; `VISUAL_INI.sacerdotisa = {spr:'sac0'}`. O visual antigo (sac) virou o de nível 30.
  Paladina com pose nova: `heroi_ini.py ref/herois/paladina_ini_cima2.png pla0 0.0651`.
- (dez/2026) Animações novas para TODOS os heróis: `ferramentas/heroi_anim2.py <prefixo> <espada|martelo|magia|arco>` lê o quadro 0 do idle e refaz walk
  (12 quadros = uma passada inteira: pés contínuos por baixo do corpo, ombros girando, ginga e sobe-desce; PA_WALK2 a 12 fps) e attack
  (espada/martelo: preparo, golpe com rastro da ponta da arma, acompanhamento; magia/arco: o ataque antigo + inclinar, encolher e tranco).
  magia/arco usam o ataque original guardado em `ferramentas/base_atk/` (gpt/base_atk) — se refizer o herói com heroi_ini.py, apagar o arquivo dele lá antes.
  Rodado: pla0/pld/orc espada; paladino/pal0 martelo; sac/sac0/dru/dru0/arc/arc0/maga/mag0 magia; arq/arq0 arco.
- (dez/2026) Textos mais legíveis (pedido do dono): fonte Nunito (local em `fonts/`, sem depender do Google) no lugar da Pixelify/Alegreya; Cinzel só nos títulos.
  Letras abaixo de 11px subiram; texto do mundo 1–1,5 maior e com contorno mais grosso; balões de fala maiores.
  Números com rótulo: "+25 vida", "+40 mana", "-13 vida" (dano em você), "-42" e "CRÍTICO -258" (dano no inimigo), "+3 prata"; placa "Lobo Cinzento · Nv 4 · Elite";
  "iLvl" virou "Nível do item". A função publicar-aventura agora envia .woff2 (fonte) e .txt.
- (dez/2026) HUD: retrato redondo do herói (img/ui/<arte>_busto.png — visual inicial ou nível 30, com o filtro da skin) no canto de cima à esquerda,
  nível num círculo dourado no canto inferior direito do retrato, barras de vida/mana grudadas ao lado (`#pf .por`, `pfRk` em hudFrame).
- (dez/2026) Ícones próprios das 144 passivas: folha única do dono 12x12 (`ref/herois/talentos_icones.png`) → `ferramentas/talentos_icones.py` → `img/tal.png` + chave `tal`
  em hab_listas.js (ids `tal_<classe>_<talento>`, ordem do TAL_HEROI); o game.js troca o `ic` de cada talento. (Se rodar o icones_hab.py de novo, rodar este depois.)
- (dez/2026) Menos elites: ao carregar o world.json fica só 3 de cada 5 spawns marcados como elite (~11% dos monstros).
- (dez/2026) Efeitos dos eventos (pixelfx): monstros do evento surgem em fumaça, marca no chão ao começar, onda da horda com chão tremendo, brasas na borda da horda,
  baú amaldiçoado soltando sombra/explosão roxa ao chegar perto, fim com coluna de saque dourada + bênção no herói; viajante que morre sobe como alma.
- (dez/2026) Baús e entradas de DG do dono: `ferramentas/baus_entradas.py` (ref/baus.png 3x2, ref/dg_entradas.png 3 peças; dg_entradas_b.png = versão com escada para fora, não usada)
  → img/bau_<comum|maldito|dourado>_<fechado|aberto>.png, img/dg_entrada/raide/saida.png e props_dg.js (DG_PORTA: tamanho e centro da porta escura).
  drawPortal desenha a arte (base em p.y+34) com brilho da cor da dificuldade pulsando na porta, fagulhas subindo e tochas acesas na masmorra comum.
  Baú amaldiçoado do evento usa bau_maldito fechado/aberto. Baús comum e dourado já recortados, ainda sem uso.
- (dez/2026) Chefe da DG volta: dentro da DG nada vai para SV.resp (antes o chefe ganhava respawn de 1e9 s e sumia para sempre); ao entrar na DG os SV.resp dela são apagados (conserta saves antigos).
- (dez/2026) Baú dourado do chefe (`bauDG`): aparece onde o chefe morreu; ao chegar perto abre (arte aberta + coluna de saque) e solta o saque do chefe (artefato/relíquia + ouro).
- (dez/2026) Limite de DG estilo WoW: `DG_LIM = 4` entradas em `DG_JANELA = 12 min` (SV.dgEnt, só conta entrando de fora); o painel da DG mostra "Entradas seguidas n/4".
- (dez/2026) Cada raça nasce na sua vila (`CASA` em game.js): orc → Rakk'Gor, druida (elfa noturna) → Lunária, arqueiro/paladina/arcano → Folháurea, humanos → Ribeira.
  Orc e druida têm começo próprio da história (`HS_LESTE` em data16.js): hs_1 com Thrakka/Aelyra, hs_2..4 com a Lyssa no Bosque do Outono Eterno, hs_5 manda voar
  à capital (eles já conhecem a rota 'vila'; voo grátis até o nível 10). Rakk'Gor ganhou mestre de voo (Uzra). Boas-vindas dizem quem dá a primeira missão.
- (dez/2026) Níveis reequilibrados (`LV_NOVO` em game.js, aplicado ao carregar o world.json): canto nordeste vira terra de começo
  (Outono 1–5, Cristal 3–7, Cemitério 5–9); fim de jogo no meio de Além (Abismo 50–53, Terras Partidas 54–57, Trono 57–60).
  `lvShift` move monstros de nível fixo e o nível das missões dadas ali (menos a história principal). Dungeons e chefes de mundo ficam com o nível deles.
- (dez/2026) Mapa-múndi novo: `ferramentas/mapa_mundo.py` junta as miniaturas num continente pintado (litoral orgânico, mar com ondas, espuma, rosa dos ventos)
  → img/world/mundo.webp + data/mundo.json. openMap() abre em tela cheia com nomes, nível colorido (verde/laranja/vermelho pelo seu nível), ícones e você;
  "Aproximar" ou tocar no mapa amplia 2,2x; "Chefes" abre a lista de chefes de mundo e dungeons. Rodar o script de novo se mudar miniatura ou grid.
- (dez/2026) Montarias por vila (data22.js): cavalos só com o Rolan em Ribeira, sabres só com a Sylvara em Lunária, aves-do-sol (nova, 4 cores) só com o
  Aerion Plumadourada em Folháurea. Na Cidade Real não se compra montaria (o dono vai pôr outro tipo depois). `NPC_MUDA` move/cria esses NPCs ao carregar o world.json.
  Aves: `ferramentas/aves_sol.py` (ref/montarias/aves_sol.png) → linhas mt 8..11 de img/montarias.png (giro nas 4 direções, passada com ginga e asas) + ícones img/mtv.png.
- (dez/2026) Orcs: herói orc refeito em F .0548 (ombros 46 px, um pouco maior que os outros heróis: 40–41) + heroi_anim2 espada.
  Todo NPC Gor (slots n90_g*, cid_g*, *_g, *gor*) com `sc` medido pela área do corpo (sem arma) igual à do herói orc → mesmo tamanho dele.
- (dez/2026) Reputação desligada (`REPUTACAO = false` em game.js): ninguém recusa negócio, nada pede reputação, a linha de reputação some. Religar = true.
  Herói orc: os Gor falam com ele como do clã (`hiGor` em data22.js e falas dos moradores Gor).
- (dez/2026) Rakk'Gor: Thrakka, Grok, Borga, Mok'Tal e Uzra foram para dentro do acampamento (NPC_MUDA); moradores e aventureiros Gor nascem e andam só
  na clareira em volta da fogueira (centro 2640,1400), sem ir para as estradas.
- (dez/2026) Rakk'Gor refeito como acampamento orc: `ferramentas/rakkgor_acampamento.py` (peças do dono ref/orc_camp_cima.png, vista de cima;
  orc_camp_34.png = versão 3/4 não usada). Parte de px/world/rakkgor_orig.png e _top_orig.png: clareira grande de terra, paliçada de estacas em elipse
  com aberturas nas estradas e torres de vigia, salão do chefe, cabanas, tendas, fogueira do clã (chamas vivas + luz laranja em game.js), arena com entrada,
  totem, estandarte, tambores, ossos e armas. Refaz mask/top/statue/label no world.json; depois `tiles.py` só da região (top + one) e mapa_mundo.py.
  NPCs do clã reposicionados em NPC_MUDA (data22.js); orc nasce em 2640,1580 (abaixo da fogueira).
- (dez/2026) NPCs não se atravessam: em todo mapa (antes só na capital) quem anda é empurrado para fora de quem está a menos de 34 px
  (NPC de missão/vendedor parado não sai do lugar; par conversando fica junto), e ao andar desviam pelo lado de quem está na frente.
- (dez/2026) Lobos de guerra Gor (montaria só de Rakk'Gor, com o Kharn Presa-Velha, Mestre dos Lobos): Cinzento e Ruivo (8.000, nv 10), Negro (25.000, nv 20),
  da Neve (80.000, nv 30). `ferramentas/aves_sol.py ref/montarias/lobos_gor.png 12 mtl lobo_cinzento,lobo_negro,lobo_ruivo,lobo_neve 72 .42` → mt 12..15.
  O aves_sol.py agora serve para qualquer montaria vista de cima (argumentos). Rolan (humano) trocou o desenho de orc pelo de caçador humano.
- (dez/2026) Morte: caveira pulsando no minimapa onde está o corpo (presa na borda se estiver longe) e 💀 no mapa-múndi; chegando a 48 px do corpo
  o espírito revive sozinho (efeito de cura) e a caveira some. A estátua continua revivendo na hora (enfraquecido).
- (dez/2026) Folhas de herói com célula própria: game.js lê a célula da altura da folha (`celOf`), heroi_ini.py aceita `CELULA=176`.
  Orc maior: `CELULA=176 heroi_ini.py ref/herois/orc_cima3.png orc 0.0605` (ombros 51). Paladina inicial: `CELULA=160 ... pla0 0.0651`.
- (dez/2026) heroi_anim2.py modo `espadao`: separa a lâmina (aço cinza, peça mais comprida e fina — o aro do escudo não conta) e gira só a arma em volta
  da mão (preparo -56°, corte +75°) com rastro largo; o corpo torce pouco. Usado no orc e na pla0 (pld continua `espada`: a lâmina não é cinza).
- (dez/2026) Orc: tirados os efeitos pixelfx de visão lateral (sword-slash, heavy-cleave, ground-slam, quake, life-steal saíam de lado/tortos).
  Golpe básico alcança mais (92) e solta faísca no inimigo; Golpe Sedento = meia-lua vermelha à frente (fx 'orcsede') + gotas de vida voando do inimigo
  ('sangue') + cura; Pisão = onda de choque, rachaduras, poeira e pedrinhas vistas de cima ('orcpisao'). Corpo a corpo e tiros miram primeiro o P.target.
- (dez/2026) Arcano: setas arcanas miram primeiro quem você já ataca; abertura proporcional à distância (colado = reto na cara, longe = barriguinha pequena).
- (dez/2026) Paladina anda com o Escudo de Luz erguido (80% da velocidade); o escudo vira junto com ela.
- (dez/2026) espadao agora gira o BRAÇO INTEIRO com a espada em volta do ombro (pivô a 38% do caminho centro→mão; o braço é a faixa do corpo
  entre o ombro e a mão; o pedaço perto do ombro fica duplicado no corpo para não abrir buraco). Ângulos -46°/+62°, rastro contínuo.
- (dez/2026) espadao articulado: ombro (40% centro→mão) → cotovelo (72%) → punho (mão), cada junta com seu ângulo e atraso
  (ombro puxa, cotovelo segue, punho estala no fim). Camadas com sobra no ombro e no cotovelo para não abrir buraco; rastro segue o caminho real da ponta.
- (dez/2026) espadao com DOBRA SUAVE (como pele num esqueleto): cada pixel gira um pouco em cada junta (ombro/cotovelo/punho) com peso que cresce
  ao longo do braço (smoothstep) e cai para os lados; a espada tem peso total (rígida). Espalhamento com 8 amostras por pixel (não fura) e o braço
  por cima do corpo. Assim o braço curva e "entra" no corte sem se soltar.
- (dez/2026) Paladina inicial (pla0) com 3 ataques:
  · espada (pla0_attack): `LAMINA=longe heroi_anim2.py pla0 espadao` (escolhe a peça de aço que vai mais longe = espada);
  · batida de escudo (pla0_escudo): `heroi_anim2.py pla0 espadao` sem LAMINA (pega o aro do escudo) e renomear attack → escudo;
  · golpe vertical do Corte de Luz (pla0_golpe): `LAMINA=longe heroi_anim2.py pla0 golpe` — ergue a espada por cima da cabeça (para trás, encurtada
    como vista de cima), junta luz dourada na ponta e desce à frente com uma lâmina de energia.
  No jogo: golpe normal alterna espada/escudo ao acaso (`P.anim`), a habilidade usa o golpe vertical. Só no visual inicial (o de nível 30 segue igual).
- (dez/2026) Pisão Gor com o pé: `heroi_anim2.py orc pisao` → img/orc_pisao.png (o orc ergue a bota da frente — maior, perto da câmera, com sombra —,
  sobe e desce com tudo; a espada fica parada). No jogo P.anim = 'pisao'; dano, tremor e efeitos saem aos 230 ms (quando o pé bate).
  Rachaduras e cratera agora ficam NO CHÃO, por baixo de todo mundo (`drawChaoFx`): rachaduras retas e quebradas com borda clara e brilho quente que esfria; duram 2,4 s.
  Todo `P.st = 'attack'` zera P.anim (só a paladina e o Pisão usam folha extra).
- (dez/2026) Mantícora de viagem: `ferramentas/manticora_voo.py ref/montarias/manticora_voo.png` → img/mantic.png (mesmo formato do grifo2, sela no centro).
  Regra (`voaMant` em game.js): pontos de voo nas linhas 0–2 do mapa (Rakk'Gor, Lunária, Amanhecer, Sahrim… o norte) usam mantícora — parada ao lado do
  mestre e no voo —; o resto (humanos e o sul dos elfos, Folháurea incluída) continua com o grifo. Textos dizem "mantícora"/"grifo" conforme o lugar.
  Uzra (Rakk'Gor) ganhou lugar para o bicho: NPC_MUDA aceita um 4º item [x, y] da montaria de voo.
- (dez/2026) Colisão do bicho de voo parado (`bichoCorpo`): mantícora = elipse que cobre corpo e cauda (40×98, centro 6 px acima do ponto);
  grifo igual a antes. Vale para o herói e para os NPCs que andam. Pouso do herói na frente da cabeça (`POUSO_Y`: 118 mantícora, 76 grifo).
- (dez/2026) Arqueiro: o tiro dourado ('gold') agora é desenhado como flecha de luz (haste, ponta, penas, brilho e rastro curto), tamanho de flecha normal.
  Sacerdotisa: Clarão Sagrado em cone um pouco menor (raio 168, meia-abertura .54).
- (dez/2026) Tamanho de TODOS os NPCs não-Gor (aventureiros, moradores, vendedores) medido pela área do corpo = 32, a média dos heróis
  (os aventureiros estavam ~28, menores). Gor continuam iguais ao herói orc.
- (dez/2026) Orc: 2 skins novas de visual (mesmas animações). Folha do dono `ref/herois/orc_skins_cima_dono.png` (corpo e espada separados, fundo transparente com
  alfa ruim) → `ferramentas/orc_skins_compor.py` (alfa binário, tira os pontinhos do fundo, espada girada -106° presa no punho esquerdo, fundo verde)
  → `CELULA=176 heroi_ini.py ref/herois/orc_ferro_cima.png orcf 0.092 martelo` (e orc_ouro_cima → orcj) + `heroi_anim2.py orcf espadao` + `heroi_anim2.py orcf pisao`.
  Salão/retrato: `heroi_ini_hub2.py ref/herois/orc_ferro_arte.png orc_ferro` (com VMIN=0: tira todo verde; corpo = só a peça maior).
  `VISUAL_EXTRA` (data17.js) = skins extras por classe {id, n, spr, art, nv}; `SV.visual` pode ser o id; `aplicarVisual()` troca idle/walk/attack e o Pisão.
  Orc: Original, Couraça de Ferro (livre), Javali Dourado (nível 30, avisa ao subir). Coleção → Skins lista todas.
- (dez/2026) Paladino: vistas de cima novas do dono com o martelo nas duas mãos: inicial `heroi_ini.py ref/herois/paladino_ini_cima2.png pal0 0.0555 martelo`,
  nível 30 `heroi_ini.py ref/herois/paladino_cima2.png paladino 0.0555 martelo`; depois `heroi_anim2.py pal0 martelo` e `heroi_anim2.py paladino martelo`.
- (dez/2026) Paladina: skin "Guardiã da Estrela" (VISUAL_EXTRA.paladina, livre): `CELULA=160 heroi_ini.py ref/herois/paladina_estrela_cima.png pla1 0.062 martelo`
  + `LAMINA=longe heroi_anim2.py pla1 espadao` + `LAMINA=longe heroi_anim2.py pla1 golpe`; salão `heroi_ini_hub2.py ref/herois/paladina_estrela_arte.png paladina_estrela`
  (sem VMIN: mantém os olhos verdes). O escudo dela é azul/dourado (não cinza), então não há batida de escudo: o golpe normal usa a espada.
  Skins extras trocam também golpe0/escudo0 (`aplicarVisual`).
- (dez/2026) Skins livres novas: Arcano "Magistrado Rubro" (`VMIN=20 heroi_ini.py ref/herois/arcano_sangue_cima.png arc1 0.0492 magia 490 530 965 775`)
  e Sacerdotisa "Arauta do Sol" (`VMIN=20 heroi_ini.py ref/herois/sacerdotisa_sol_cima.png sac1 0.055 luz 825 1055`), depois `heroi_anim2.py <pre> magia`.
  heroi_ini.py aceita `VMIN` (tamanho mínimo da mancha verde tirada; 20 tira os vãos fechados do cajado/aro). Salão: `heroi_ini_hub2.py` (arcano sem VMIN por
  causa dos olhos verdes; depois tirados os pontinhos verdes que encostam na borda).
- (dez/2026) Hipogrifo de viagem (elfos noturnos): `ferramentas/hipogrifo_voo.py ref/montarias/hipogrifo_voo1.png ref/montarias/hipogrifo_voo2.png` → img/hipo.png
  (mesmo formato do grifo2/mantícora; a 2ª folha dá as asas descendo; o verde só sai da borda porque a sela é verde).
  Regra nova (`voaTipo` em game.js, substitui a das linhas 0–2): `VOO_MANT` (Rakk'Gor, Trono, Sahrim, Ossos, Vidro, Caldeira, Partidas, Abismo, Passo das Brasas) = mantícora;
  `VOO_HIPO` (Lunária, Cristal, Fungos, Recife, Amanhecer, Outono, Mangue, Selva, Orla, Cemitério) = hipogrifo; o resto (humanos) = grifo.
  Hipogrifo: colisão elipse [0,22,30,72], pouso 110. O título/fala dos mestres desses lugares troca "Grifos" pelo bicho certo.
- (dez/2026) Sacerdotisa: skin "Sacerdotisa Carmesim" (livre): `VMIN=20 heroi_ini.py ref/herois/sacerdotisa_carmesim_cima.png sac2 0.055 carmesim 830 1035`
  (modo carmesim = brilho vermelho na pedra do cajado) + `heroi_anim2.py sac2 magia`; salão `VMIN=0 heroi_ini_hub2.py ...` + tirar pixels esverdeados e despill.
  `VISUAL_EXTRA` aceita `cor: 'carmesim'`: com ela, raio, luz no alvo, Clarão Sagrado e Clarão Restaurador usam cores carmesim (`cc(ouro, carmesim)` no laço dos fx),
  números de dano em vermelho e o brilho de cura do pixelfx com pal 'blood'. (ctx.filter hue-rotate não serviu: no 'lighter' ficava rosa/amarelo.)
- (dez/2026) Números de dano no inimigo: sempre branco (tamanho 10); crítico em vermelho, "-N CRIT", tamanho 17 com pulinho ao aparecer, para todas as classes e skins (`hurt` ignora a cor da magia).

## Aventuras das terras novas — "O Sussurro da Fenda" (data23.js, dez/2026)
- 14 cadeias novas (marca azul, mesmo motor do data15 `AV`), 126 missões: Outono (1–5), Cristal (3–7), Cemitério Afogado (5–9), Passo das Brasas (29–31),
  Orla Esmeralda (30–32), Selva (31–34), Deserto de Vidro (33–36), Recife (35–38), Mangue (37–40), Vale dos Ossos (40–43), Fungos (43–46),
  Abismo Arcano (50–53), Terras Partidas (54–57) e Trono da Tempestade (57–60, fim do arco). Cada uma com 2 NPCs, escoltado, bilhete, chefe próprio e prêmio épico.
- Fio do leste: a Voz-Sem-Boca (olho violeta, "VSB") coleciona cristal, seiva, vozes, um ouvido (Fungos) e um exército (Ossos) para abrir a Fenda
  nas Terras Partidas com o raio de Tyrvax; termina no Trono (Aerin, Ozren e Rhaz como aliados de história). Gancho: o Sem-Nome do outro lado.
- As missões daqui têm `lvFixo` (nível já escrito no nível novo do mapa) e os chefes `lvNovo` (game.js não aplica o lvShift neles).
- Arte provisória dos 14 chefes: `ferramentas/av_chefes.py avb_raizmae avb_coral ...` (o script agora lê data.js…data23.js e aceita ids para fazer só alguns).
- Bases de inimigo: use ids de MOBS (ex.: `salteador` = encapuzado, `salteadora` = assassina); `bd_encapuzado`/`bd_assassina` não existem como MOBS.
- (dez/2026) Lobos refeitos (arte nova do dono, grade 2x2 de cima): `ferramentas/mobs_cima.py lobos` (ref/lobos_cima.png → ref_ui/) → mob_lobo, mob_lobo_sombrio,
  mob_lobo_gelo, mob_dg_lobo_inverno (bote, 88–94 px na célula 112). O Lobo Rei continua o mesmo.
- (dez/2026) Música bem mais baixa (fundo): faixas mp3 TVOL .45→.16, música sintetizada .32→.12, vinheta (oneShot) .9→.35. Efeitos sonoros iguais.
- (dez/2026) Montaria selecionada: Coleção → Montarias tem 'Selecionar' / '✓ Selecionada' (SV.mtSel). O botão de montaria (e bestMount) usa a selecionada; montar pela bolsa também a seleciona. Sem seleção válida, usa a mais rápida.
- (dez/2026) Orc: Couraça de Ferro libera no nível 15 (Javali Dourado continua no 30; o jogo avisa ao subir).
- (dez/2026) Heróis aliados ampliados (game.js `ALI_DEF`, papéis tanque / cura / dps / arco / magia, vida por papel em `ALI_HP`, posições em leque `slot`,
  frase de chegada `oi`). Novos: Lyssa (arco), Thorgar (machado, dps) na história principal (Emboscada, Tarde Demais, Lança Rubra, Exército da Asa e raid);
  arco do leste: Aerin (cura), Rhaz (tanque Gor), Ozren (magia), Sola (arco Sanvari) — entram nas lutas de chefe e defesas das 14 aventuras (fim do data23.js).
  NPCs `ali_*` só existem como aliados (sprites lysa, thorvald, sylvaris, thrakka, orivaldo, cid_s3).
- (dez/2026) Sprites próprios dos heróis aliados da história principal (arte do dono `ref/herois/aliados_historia_cima.png`, cortada em ali_<k>_cima.png):
  `heroi_ini.py ali_aldric 0.085 martelo` + `LAMINA=longe heroi_anim2.py ali_aldric espadao`; `ali_seraphine 0.077 natureza 223 602` (modo natureza = brilho verde) + magia;
  `VMIN=20 ... ali_lyssa 0.095 arco` + arco; `ali_thorgar 0.084 martelo` + martelo. No jogo `aliDraw` usa img/ali_<k>_* (lista `ALI_FOLHA`) com nome em cima;
  sem folha cai no desenho de NPC. Atacar/curar liga `A.atk` (anima o ataque).
- (dez/2026) NPCs da história aldric_*/seraphine_*/lyssa_*/thorgar_* desenhados com a folha própria do herói (aliImg) em drawNpc.
- (dez/2026) Arte da história principal (arte do dono, ref/historia_*.png):
  · inimigos `mobs_cima.py historia` (mob_hs_cultista/iniciado/oraculo/draconato/dragonete/cavaleiro) e chefes `mobs_cima.py chefes_historia` (mob_hs_arauto, mob_hs_guardiao, célula 208);
    os MOBS hs_* trocam de img no fim do data23.js (a raid continua com a arte rd_*).
  · ícones `itens_historia.py ref/historia_itens.png` → tira img/hsi.png (ids hsi_*; HAB_TIRAS.hsi). Relíquias do Eclipse e notas da história usam os novos.
  · itens que a história faz carregar: `q.leva` (ganha ao concluir) e `q.tira` (some ao concluir outra): escama, pó de sombra, bússola de osso, vento engarrafado,
    ovo, coroa de Velmor, Lança Rubra, Selo do Covil; no fim fica a Pena da Lyssa de lembrança.
  · cenário `props_historia.py ref/historia_props.png` → img/hsp_*: celeiro queimado (Campos), altar do culto (Trigais), esqueleto de dragão (Savana),
    túmulo da Ordem (Geleira), ninho (Costa) no ponto da missão (`HS_PROPS`, drawHsProps no chão); o portal da raid covil virou a boca de dragão (hsp_portao).
- (dez/2026) Botões novos (só CSS, fim do <style> do index.html): .btn com moldura dourada, relevo, brilho e aperto; .btn.gold dourado; menu/bolsa (.mic) com aro dourado; joystick maior (raio 44, curso 28) com aro, marcas e bola dourada, que fica 'fantasma' no canto de baixo à esquerda quando ninguém toca.
- (dez/2026) Montarias em alta: `ferramentas/montarias_hd.py` refaz cada montaria das artes do dono (cavalos.png, tigres_dono.png, aves_sol.png, lobos_gor.png)
  em img/mt/mt<N>.png (célula 192, desenhada 1:1, mesma posição/tamanho da folha antiga medida no montarias.png). `drawMt` usa a HD e cai na antiga se faltar.
  Montaria nova: gerar a linha no montarias.png como antes e rodar montarias_hd.py (acrescentar a fonte lá).
- (dez/2026) HUD: retrato do herói maior (48 px), botões de menu/bolsa mais afastados (y 14 e 43), ícone do botão de montaria redondo.

## Lunária no oeste + começo dos elfos noturnos (dez/2026, pedido do dono: vilas iniciais de cada raça longe umas das outras)
- `ferramentas/plantas/lunaria_nova.py`: Lunária (mesmos NPCs) foi para a grade (3,0), ao lado da Orla Esmeralda (saída L), com mapas novos de começo:
  Clareira da Lua Nova (2,0) 1-4 → S Bosque dos Vagalumes (2,1) 4-8 → S Bosque dos Cervos (ganhou saída N). Onde ela era (9,0) virou Ruínas da Vigia Lunar (5-9),
  ligando Cristal (O) e Outono (S). Orla e Cervos redesenhados com `refazer_antigos.py orla_esmeralda cervos`. Depois: city/roadgrid.py, audit/passagens.py,
  tiles só das 6 regiões, lights.py, mapa_mundo.py.
- Druida: `HS_LUNAR` (data23.js) troca hs_1..hs_4 para a Clareira (Lyssa = lyssa_lua); nasce na praça (estátua + 110). LV_VILA não liga mais Lunária ao Cristal.
- Aventuras novas: Clareira "A Lua Que Não Nasceu", Vagalumes "As Luzes Que Fogem", Vigia Lunar "A Vigia Abandonada" (chefes avb_mancha_lua, avb_tecela_luz, avb_guardiao_vigia).
- Hipogrifo também na Clareira, Vagalumes e Vigia Lunar (VOO_HIPO).
- Falta: arte da vila (casas, poço da lua etc.) no estilo dos elfos noturnos — peças do dono, como em Rakk'Gor.
- (dez/2026) Lunária refeita como vila dos elfos noturnos: `ferramentas/lunaria_vila.py` com as peças do dono (ref/lunaria_construcoes.png 3x2, ref/lunaria_decoracao.png 4x3).
  Parte de px/world/lunaria_orig.png/_top_orig.png/lunaria_orig.json (salvos antes); clareira de musgo noturno, ruas de calçada prateada, Poço da Lua no centro,
  Templo da Lua (Aelyra), casa-árvore = Salão do Luar (Lirien), 6 casas-folha, 2 tendas (Sylvara na da direita), torres e arcos nas entradas, estátua, bancos, pedra-lua,
  lanternas azuis, árvores lunares, flores e cogumelos; poleiro do hipogrifo do Elandor. Depois: roadgrid, passagens, tiles só da lunaria, lights.py, mapa_mundo.py.
- (dez/2026) Telas de início/heróis/criação refinadas (front.js + CSS no fim do index.html): logo com brilho passando, estrelas piscando e estrela cadente, divisórias douradas, botões com losangos e pulso no Iniciar, entradas animadas; painel com losangos no topo/base; cartões com nível no retrato e papel colorido; criação com grade de retratos (✓ = já criado), ficha (papel, distância, dificuldade em losangos, barras Ataque/Defesa/Magia) e as 3 habilidades com ícones (INFO em front.js); descrição na placa do herói. Cuidado: classe .sk é dos botões do HUD (usar .ski).
- (dez/2026) Ícone novo do app (escolha do dono): os 3 heróis (elfa noturna, paladino, orc) — ref/icone_opcoes.png (4 opções) → ref/icone_herois.png → apk/recursos/icone-*.png (cantos arredondados) e img/icone-192/512.png (favicon e atalho do navegador).
- (dez/2026) Botão de apagar herói: círculo vermelho com aro dourado e X desenhado em CSS (sempre centralizado), no lugar do ✕ de texto.
- (dez/2026) Placa do herói (np2) com z-index acima do herói: nome nunca fica atrás dos pés; descrição em até 3 linhas, letra menor.
- (dez/2026) Voltar do salão/criação = botão redondo com setinha (34 px, canto de baixo à esquerda); a placa do herói fica entre ele e o painel.

## Lendas de Dallarian — pergaminhos (dez/2026)
- `data24.js`: 78 pergaminhos (heróis, raças, vilas, chefes, elites, mundo) (`PERGAMINHOS`), séries de 2 a 4 partes + curiosidades soltas. `onde` = região (brilha no chão, posição fixa pelo id) ou `'bau'` (60% de chance no baú amaldiçoado dos eventos).
- Pegar → item `pg_<id>` (tipo `cronica`) na bolsa → "Ler" abre o texto, o item some e fica em Coleção → Lendas (`SV.pgAchou`, `SV.pgLido`).
- Todos lidos → conquista "Guardião do Saber" (título) + Rédeas do Lobo Espectral do Saber (mt 16, `gpt/montaria_saber.py` recolore o Lobo da Neve). Ícone do item na bolsa: `img/pgi.png` (provisório).
- Lobo Espectral do Saber agora usa a arte do dono (`aventura/ref/montarias/lobo_saber_dono.png`) → `gpt/montaria_saber_arte.py`: patas em diagonal alternadas + rabo balançando (3 poses), mesmo tamanho dos lobos (caixa do mt15), ícone `img/mtp.png` = cabeça.
- Coleção: skins e montarias bloqueadas aparecem com a imagem de verdade (um pouco apagada) e um cadeado branco translúcido por cima (`LOCK_SVG`, classe `.lkw`). Montaria de conquista mostra "Conquista: <nome>".
- (dez/2026) NITIDEZ (pedido do dono: nada borrado). Achado: os quadros de andar/atacar dos heróis e a passada das montarias saíam ~20% mais borrados que o parado
  (giro/escala bicúbico + redução BOX misturavam cores). Agora `heroi_anim2.py` usa `transf`/`nitido` só com vizinho mais próximo (grade 4x, pega a amostra
  opaca mais perto do centro de cada pixel) e `montarias_hd.py` faz a ginga só com deslocamento de pixel inteiro. Refeitos walk/attack/golpe/escudo/pisão de
  todos os heróis e aliados e todas as montarias HD (mt0–16): 96–99% das cores do andar agora são as mesmas do parado. Monstros já usavam vizinho mais próximo.
- (dez/2026) Barra de XP nova: 7 px com moldura dourada, roxo brilhante com ponta acesa, descanso listrado azul, marcas a cada 5% e plaquinha central
  "Nv N · % · xp/próximo · Zz descansado". Menu → ⚙️ Configurações: sliders 70–150% para o tamanho dos botões de ação (ataque, habilidades,
  poções, montaria, falar/pegar — crescem a partir do canto) e do joystick (`UIC`, salvo em `localStorage.pa_ui`, vale para todos os heróis).
- Ícones dos pergaminhos com a arte do dono (`ref/pergaminhos_dono.png` → `gpt/pergaminho_icones.py` → tira `pgi`: pg_item enrolado na bolsa, pg_aberto na aba Lendas e na leitura).
- (dez/2026) Seta de voltar das telas de herói: maior (40 px), mais longe da borda (fora da área de gesto do Android), área de toque +14 px, responde no `pointerup` com trava de 450 ms (o clique fantasma não volta duas telas). Helper `voltar(fn)` no front.js.
- (dez/2026) LUNÁRIA 2 (`gpt/lunaria_vila2.py`, parte de px/world/lunaria_orig*): tiradas TODAS as rochas cinzentas do mapa (platôs que bloqueavam o caminho viraram chão de floresta);
  clareira maior (RX 1250/RY 830) com trilhas curvas de pedra-lua (anel em volta da praça + espigões até cada porta, pedras irregulares voronoi) no lugar da cruz reta;
  Poço da Lua no centro, Templo ao norte, Salão do Luar (estalagem-árvore), 6 casas-folha, Acampamento das Sentinelas (4 tendas em roda da fogueira, `R.acamp`),
  Lago da Lua com ponte, poleiro do hipogrifo, torres e arcos nas entradas; só 8 lanternas (uma por porta); decoração menor; construções bloqueiam 92% (herói não sobe nas casas).
  Referências (inspiração, sem copiar): vilas kaldorei — poço da lua central, cidade na ilha do lago com pontes, aldeia druida à beira do lago.
- Gente de Lunária: `TOWN_LIFE.lunaria.race='lua'` → `spawnLua()`: 14 civis elfos da lua (folhas n90_l2/e3/e4, 14% menores), 6 aventureiros e 4 sentinelas no acampamento
  desenhados com as folhas dos heróis elfos noturnos (`n.hs` = dru0/dru/ali_lyssa, `folhaHeroi()`); nada de elfo do sol. Sylvara foi para o acampamento.
- Colisão com NPCs maior (28/32 x 26) e os NPCs que andam desviam do herói (50 px) em vez de passar por cima.
- Tela de herói: seta de voltar foi para o canto de cima à esquerda (a placa do título anda para o lado).
- (dez/2026, dono) Aventureiros de QUALQUER raça em todas as vilas (pool humanos+Sanvari+Gor+elfos noturnos `hs:`); civis sempre da raça do lugar (data21). Lunária: 6 aventureiros + 4 sentinelas fixas no acampamento.
- (dez/2026) Voadores de ambiente (`updVoa`/`drawVoaDia`/`drawVoaLuz`): vagalumes azul/lilás + fadas (brilho com asinhas e rastro) nas florestas da lua (Lunária, Clareira, Bosque dos
  Vagalumes, Vigia, Cristal); vagalumes verdes nas matas à noite; borboletas (6 cores, pixel 2x) nos campos abertos de dia; libélulas na água; fogo-fátuo nos pântanos/cemitério à noite;
  brasas subindo nas terras de fogo. Bichos de chão novos: cervo_lua e coelho_lua (base cervo/coelho, `BICHOS[t].base`).
- Dungeons fechadas (cavernas/salões) não têm pássaros, bichinhos, voadores nem sombra de dragão (`ceuAberto()`); só `DG_ABERTA` (Cidadela da Tempestade) tem céu.
- (dez/2026) Paladino: skin "Leão Negro" (VISUAL_EXTRA.paladino, livre): `heroi_ini.py ref/herois/paladino_leao_cima.png pal2 0.053 martelo` + `heroi_anim2.py pal2 martelo`;
  salão `heroi_ini_hub2.py ref/herois/paladino_leao_arte.png paladino_leao` (hub2 agora separa corpo e busto pelas PEÇAS — cada peça vai para o lado do seu centro —, então o martelo
  que passa da metade da imagem não é mais cortado; busto = quadrado em volta da peça da direita).
- Coleção → Skins: corrigido "Usando" aparecendo em todas as skins extras quando o herói usava o visual inicial.
- (dez/2026, dono) Heróis jogáveis e skins NUNCA aparecem no mundo: tirados os NPCs com folha de herói (aventureiros/sentinelas `hs`); sentinelas de Lunária usam folhas de elfos da lua.
- Vendedores de montaria da raça da vila: Ribeira = Rolan (humano, cavalos); Rakk'Gor = Kharn (Gor, lobos); Folháurea = Sylvara (elfa do sol, aves-do-sol, no lugar do Aerion,
  que saiu); Lunária = Shalanis Garra-da-Lua (elfa noturna `n90_e3`, sabres) na fogueira do acampamento. `NPC_FIXO` = NPCs que não são empurrados para a rua (settleOnRoads/arrumarNpcs).
- (dez/2026, dono) NPCs de loja/quest e bichos de voo SEMPRE acessíveis: `arrumarNpcs` calcula o alcance do herói (`calcAlcance`, inundação em células de 24 px a partir de onde
  ele entrou) e põe cada NPC num lugar `npcOk` = chão livre, fora de telhado/copa, fora da água, FORA DA RUA (na beira) e alcançável; grifo/hipogrifo/mantícora com `grifoOk`
  (corpo todo fora da rua, busca até 1800 px); estábulo move dono + cavalos juntos. Vendedores não vão mais para o meio da rua (settleOnRoads). Auditoria em todas as regiões
  (fora dungeons): 0 problemas, exceto o capitão Ivo no cais do porto (só tem cais por perto; fica livre e alcançável).
- (dez/2026) Acampamento das Sentinelas aberto: 3 tendas em arco + a 4ª no canto de baixo (a da lateral direita saiu), 1 banco, nada de enfeite solto dentro (`reservar`); Shalanis no lado leste, livre, de frente para a trilha (testado: herói chega e aparece "Falar").
- (dez/2026) Lunária: tiradas 429 colisões redondas invisíveis (R.cols) que sobraram do mapa original dentro da vila nova e onde ficavam as rochas — eram o "bloqueio invisível" na frente da Shalanis.
- (dez/2026) Passada de perna: `drawPes` desenha os dois pés alternando por baixo do corpo nos NPCs que andam (civis, aventureiros, vendedores) e nos inimigos bípedes quando andam (`BIPEDE`: salteadores/bandidos, esqueletos, golens, yetis, kobolds, cultistas/oráculos/draconatos/cavaleiros da história e da raide; ou `MOBS[k].bipede=true`). Cor das botas por tipo (`corPes`).
- (dez/2026, dono) Conversando com NPC (painel aberto por `openNpc`, `emConversa()`): monstro não bate (`playerHit`), não puxa briga e não renasce a menos de 700 px.
- Estátua de reviver dos mapas selvagens (`lugarAnjo`): procura chão livre FORA da estrada (até 1200 px), guardada em `R._anjo`. 41 mapas conferidos.
- Hipogrifo de viagem (`gpt/hipogrifo_voo.py`): mesma escala em todos os quadros e nenhum quadro cortado na borda da célula (antes a pose de asas descendo saía cortada embaixo e as asas abertas dos lados).
- Capital (`city/castelo_portao.py`, mexe direto no vila.png/top/world.json e recorta os tiles): portão do castelo 25% maior (passagem mais larga), bandeiras que boiavam no fosso tiradas;
  guardas que estavam dentro d'água foram para os cantos da ponte levadiça; Comandante Aldric no pátio, logo depois do portão (`NPC_FIXO` = pode ficar em praça calçada).
  Guarda nunca fica dentro d'água/parede (`arrumarNpcs`).
- Mapa grande da região: nomes menores (9,5 px) e sem encavalar — quem bate em outro sobe/desce um pouco ou some.
- (dez/2026) Talentos: a explicação do talento tocado aparece na LATERAL direita (`.tlado/.tdir`, como no inventário), com o botão Aprender; o talento escolhido fica com borda dourada.
- (dez/2026, dono) Sem missão principal ativa, o rastreador mostra a PRÓXIMA da história (`proxMain`: a continuação da cadeia começada vem antes de um começo novo): "História: <missão> — Fale com <NPC> em <região>" (ou "Chegue ao nível N") e a seta dourada aponta o caminho; tocar nela rastreia (`SV.foco="__prox"`).
- (dez/2026, dono) PORTÕES DA CAPITAL refeitos no `city/capital.py`: portão principal maior (sc .72 → .95), muralha encostada no meio das torres (cy, começa em ±.38 da largura),
  na camada de cima só as torres e o telhado azul do arco (`topo_sem_passagem`: a passagem fica embaixo do herói), área do lado de dentro reservada (sem árvore no pé do portão),
  sem lampião perto das torres, guardas no pé de cada torre do lado de dentro. Depois: `integrar_capital.py` e
  `city/castelo_portao2.py <vila.png> <vila_top.png> <world.json>` (castelo: portão 30% maior com a base no fosso, fosso contínuo por baixo de uma ponte levadiça que atravessa
  o fosso inteiro, passagem fora da camada de cima, bandeiras do fosso fora, guardas no pé da ponte e dos lados do portão, Comandante Aldric no pátio).
  Guardas nunca ficam dentro d'água, de parede ou embaixo de copa/telhado (`arrumarNpcs`).
- (dez/2026) Portões da capital: o muro passa POR BAIXO das torres (`redesenha_portao` desenha o portão de novo por cima do muro, no chão e na camada de cima).

## Xamã Gor (Kazhra) e missões pessoais (dez/2026)
- Classe `xama` (flag `XAM`; `GOR` = orc ou xamã: nasce em Rakk'Gor, reputação Gor). Arte do dono `ref/herois/xama_cima.png` e `xama_arte.png`.
  `ferramentas/xama.py [F=.052 = tronco do tamanho dos outros heróis]` → `xam_idle/walk/attack` (garra direita), `xam_garra` (esquerda, alterna a cada golpe) e `xam_raio` (magia); braços dobram no ombro e no cotovelo
  na resolução cheia e todos os quadros são reduzidos igual, com a mesma paleta (nítido). Salão: `heroi_ini_hub2.py ref/herois/xama_arte.png xama`. Sem visual inicial.
- A = garras (alcance 72). B = Relâmpago Saltador: alvo + 3 saltos (raio 190), 70% da força a cada salto (`fxs relampago`). X = Totem Ancestral (`totens`, raio 130, 8 s, cura 3,5% da vida por segundo, também aliados; arte = totem de crânios do acampamento, 13 px).
  Talentos em data19.js (Espíritos, Fera, Tempestade; singulares `xam_*`). Ícones das 3 habilidades: arte do dono `ref/herois/xama_icones.png` → `ferramentas/xama_icones.py` (tira `hab8`).
- Conversa em balões: `conversa(falas, fim, botoes)` no game.js (retratos `img/ui/ret_*.png`, nomes em `FALANTES`; 'H' = herói, '' = narração). O jogo fica parado (`conversando`). Toque avança, "Pular" encerra.
- Missões pessoais em `data25.js`: `q.cls` (só aquele herói), `esp: 'pessoal'` (! lilás), níveis 10/15/20/25/30, quem dá é NPC da MESMA RAÇA do herói (regra do dono). `conv`, `gritos`, `luta.escolha`, `aliSe`, `req2`, `daFim` explicados no topo do arquivo; momentos em `pdMomentos`.
- Dallarian: Teodora (Ribeira) → Desfiladeiro, Charco (Mosteiro do Leão), Mata, Cume (sino), Caldeira (Mestre Anselmo). Título "Último Leão". FALTA a skin exclusiva (dono vai mandar a arte): dar também a quem já concluiu `pd_paladino_5`.
  Arte: `ref/pessoais/` → `ferramentas/pessoais_dallarian.py` + `heroi_anim2.py` em cada `ali_*`. Pátio do mosteiro pintado no mapa por `ferramentas/mosteiro_charco.py` (rodar uma vez só; peças em `PD_CENA`).
- Histórias dos 9 heróis em `HISTORIAS` (data25.js), botão "Ver história" na tela de criar herói (grade de 5 colunas).
- (22/dez/2026, dono) Totem da Kazhra pela metade: 25 → 13 px (sombra, brilho, barrinha e efeito de surgir também); o círculo de cura continua com raio 130.
- (22/dez/2026, dono) Todos os orcs do tamanho da Kazhra. Thrakar original: `CELULA=176 heroi_ini.py ref/herois/orc_cima3.png orc 0.0585 martelo` + `heroi_anim2.py orc espadao` + `heroi_anim2.py orc pisao`
  (corpo 30, igual aos NPCs Gor, que já estavam certos). As skins `orcf`/`orcj` NÃO foram mexidas (corpo 40 e 47): o dono vai mandar sprites novos; ao recortar, mirar corpo ~31 no medir_arte.py.
  `build.py` importa um módulo `slice` que não está no repositório: para rodar o heroi_ini.py, criar um `slice.py` com `def cut(*a, **k): ...` e pôr a pasta no PYTHONPATH.

## Qualidade (dez/2026)
- Dois agentes em `.claude/agents/`: `qualidade-animacao` e `qualidade-arte`. Chamar o certo depois de mexer em animação ou arte e ANTES de publicar; eles só relatam.
- Ferramentas em `ferramentas/qualidade/`: `cena.py` (abre o jogo com um herói e tira print ou sequência; `--js` usa o `DBG` do jogo), `medir_animacao.py`, `medir_arte.py`.
- Biblioteca de repositórios livres para usar quando precisar: `/biblioteca/README.md` (FastNoiseLite já está lá).
