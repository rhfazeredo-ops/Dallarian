---
name: toca-jogo
description: Como trabalhar no jogo TOCA (mini extração PvE cooperativo, 2.5D papercraft isométrico, APK que se atualiza sozinho, contas e esquadrão no Supabase). Use em qualquer tarefa do TOCA — gameplay, arte, sprites, rede, publicação.
---

# TOCA — manual do projeto

## O jogo
- "Mini ARC Raiders" **só PvE**: as IAs tomaram a superfície; o jogador mora sozinho num bunker (**a toca**), sobe para
  saquear sucata/fios/baterias/núcleos, foge ou luta com robôs e **extrai** num elevador verde. Morreu = perde a mochila.
- Esquadrão é **sempre solo ou duo** (máximo 2; um convida o outro). O mapa tem até **10 sobreviventes** no total
  (outros esquadrões; bots completam). Expedição de **20 minutos**.
- Saque como no ARC Raiders: **casas com interior** (entra e o telhado some), **armários, baús e gavetas** com itens de
  sobrevivência (curativo, kit médico, comida, água), **armas** e **equipamentos** (colete, mochila, granada, peças).
- A toca melhora com o que se traz: bancada (armas), gerador (vida), mochila (espaço). Futuro: cidades subterrâneas
  com comércio entre NPCs e jogadores.
- Robôs da fatia 1: **Vigia** (drone, dá o alarme e chama cães), **Cão** (rápido, em bando), **Atirador** (blindado,
  escudo que recarrega, rajada de 3), **Colosso** (gigante 3D de papelão que anda pelo mapa e dispara artilharia em
  círculos vermelhos).
- Armas improvisadas-futuristas: **Rifle de pregos** (automático) e **Escopeta de sucata** (6 bolinhas). Próximas:
  pistola de plasma remendada, lança de arco voltaico.

## Visual (decidido com o dono)
- **2.5D**: mundo 3D de papelão colorido (Three.js r128) + personagens e robôs como **recortes 2D** em pé, virados
  para a câmera. Câmera **isométrica**: yaw 45°, inclinação 55°, distância ~16.
- Papercraft colorido: céu coral `#ff9f7a`, papelão kraft, turquesa `#2ec4b6`, mostarda `#ffbf3c`, magenta `#ff4f8b`,
  roxo `#7b5cff`, creme `#fff3dc`, contorno `#26182a`. Prédios com fachada pintada, bordas rasgadas, grão de papel.
- Referências de mistura: clima do ARC Raiders, skins exageradas do Borderlands, robôs limpos com luzes do Destiny,
  panos e deserto do Duna. Nunca copiar nomes, logos ou personagens desses jogos.
- Prédios na frente do jogador ficam transparentes (corte de casa de bonecas).

## Arquivos
- Jogo: `/home/claude/toca/index.html` (página única; `art/` com sprites; `rede.js` = contas/amigos/esquadrão).
- Publicação: pasta `toca/` neste repositório (cópia do jogo em `toca/jogo/`, launcher Capacitor em `toca/apk/`),
  bucket público `toca` no Supabase (projeto `vopbcslkjwumphjqmlbl`), edge function `publicar-toca`, workflows
  `toca-jogo.yml` e `toca-apk.yml`. APK: release `apk-toca` → `toca.apk`. O APK baixa a versão nova sozinho.
- Save local: `localStorage['toca-save-v1']` {est, nv, subidas, extr}.

## Arte e animação (plugins conectados)
- **Pixelwright** (grátis no plano do dono): estúdio de pixel art com **rig/esqueleto** e biblioteca de movimentos
  (`character_create` → `part_write` → `anim_write`). É o caminho principal para animação: o personagem não muda
  entre quadros. O dono assiste pelo link do `studio_open`.
- **SpriteCook**: gera sprites e anima por IA, mas **custa créditos** (plano grátis com 40; personagem 12, animação
  14–20). Usar só quando o dono aprovar o gasto.
- **Canva** `generate-image`: arte base/conceito; **CellCog**: gera modelos 3D GLB (props) se precisar.
- Skills de método no repositório: `2dimg2motion` (travar identidade, arma sempre na mesma mão, grade com espaço) e
  `ai-game-art-pipeline` (grade 2D, chroma, âncora nos pés, contact sheet). Ver `time-jogos-godot/ferramentas-sprites.md`.
- Formato que o jogo espera em `art/`: `<nome>.png` (folha) + `<nome>.json` {frameW, frameH, anims:{idle:{frames:[[x,y,w,h]...],fps}}, pivo nos pés}.
- O ChatGPT do dono é bom em imagem única e ruim em sequência: para animação, nunca pedir a sequência a ele.

## Testar (sempre no modo celular deitado, 844×390)
- Playwright com Chrome + swiftshader; servir o index.html por rota `https://test.local/` e trocar a linha
  `resize();montar(SUP);` por `window.DBG=c=>eval(c);resize();montar(SUP);` para comandar o jogo por dentro
  (`DBG('EU.x=..;IN.tiro=1')`). O script fica num bloco `{}` — sem isso as variáveis não são acessíveis.
- O `dt` do laço tem de ser `Math.max(0, ...)`: o primeiro quadro depois de um clique pode vir negativo e quebrar
  animações (bug real que deixou sprites brancos).
- Olhar os prints antes de dizer que funciona.

## Rede (etapas 2 e 3)
- Supabase Auth (convidado anônimo + e-mail; Google depois). Tabelas com prefixo `toca_` (perfis com apelido e código
  de amigo, amizades, convites), RLS ligado. Lobby/presença por Realtime `toca-lobby`; partida por canal
  `toca-raid-<id>`: cada celular manda a própria posição ~10x/s; o celular do líder simula os robôs e manda o estado.
- Detalhes no `REDE.md` ao lado do jogo.

## Rede ligada ao jogo (04/12)
- `index.html` carrega supabase-js 2.119.1 + `rede.js`; sem rede/sem Supabase cai no modo offline (só solo).
- Testar online sem servidor: `?rede=fake` troca o supabase-js por `teste/supabase-fake.js` (banco num **SharedWorker**,
  Realtime por **BroadcastChannel**; o rede.js real roda em cima). `node teste/teste-rede.js` = 2 abas no mesmo contexto
  do Playwright. Lições: banco fake no localStorage dá corrida entre abas (leitura atrasada) → SharedWorker; evento de
  postgres_changes só depois de gravar; `#hudJogo` tem tamanho zero (filhos fixed) → esperar por `#ficha`.
- Regra de autoridade: host simula robôs/bots/Colosso/caixas/drops; cliente manda tiros e `dano`; bala de robô e
  artilharia o próprio alvo calcula; mordida vem do host. Detalhes no `REDE.md` (seção 6).
- Sprites: `art/*.json` (quadro e pivô lidos do JSON, nada fixo), uma textura por quadro com NearestFilter e borda branca
  de 1 px feita ao carregar; altura do sobrevivente 2,3 (escala = 2,3 / altura do idle). Sem `art/` volta aos recortes em código.

## Saque estilo ARC Raiders (04/12)
- **8 casas com interior** (`casaInt` + `mobiliar`), 1 ou 2 cômodos, uma por quarteirão, porta virada para a rua
  alcançável (`s`/`e` = lados da câmera). Dentro: piso de tábuas, parede interna baixa, sofá/mesa/cama/estante.
  Jogador dentro → telhado e chaminé somem e as paredes da frente baixam para 14% (`h.fr`, `h.cut`); as outras casas
  seguem com a transparência antiga.
- **Colisão fina**: paredes e móveis são retângulos em `M.pw` (por célula); `bloqueado()` = grid antigo + `naParede()`.
  `M.res` marca o terreno das casas para barris/caixas/robôs não nascerem lá.
- **Contêineres** (`SUP.cont`, `contVis`): armário, geladeira (porta), cômoda (gaveta), baú, caixa de ferramentas,
  maleta médica, caixote militar (tampa). Tabela `TAB` (tempo 1–3 s, itens por tipo, militar com raridade melhor).
  REVISTAR = barra de progresso (mexer cancela) + barulho que atrai robôs → janela de itens (toque / Pegar tudo).
- **Itens** `ITD` com raridade `RAR` (comum/incomum/raro/épico, `RMULT` no dano). Armas são itens com `mun` no pente;
  munição é item (reserva); sem munição = recarga lenta improvisada. Colete com durabilidade, mochila +4/6/8/12.
- **Inventário** (botão MOCHILA, teclas i/q/g/r/Tab): 2 mãos, colete, mochila, grade; usar/equipar/largar. Atalhos CURA
  (vida baixa → kit) e GRANADA com contador. O jogo NÃO pausa.
- **Toca**: `SAVE.arm` (estoque) e `SAVE.load` (mãos, colete, mochila, 4 bolsos). Ao subir o loadout sai do save
  (fica em risco); extraiu → equipados voltam equipados, materiais para `SAVE.est`, resto para o estoque e bolsos;
  morreu → perde tudo. Sem arma → Rifle de pregos comum grátis.
- Rede: ver REDE.md seção 7 (conteúdo pela semente; host confirma `tira`).
- Testes: `node teste/teste-saque.js` (solo, prints 20–31) e `node teste/teste-rede.js` (inclui item disputado).
  Lição: no swiftshader o dt é cortado em 0,05 → o tempo do jogo anda mais devagar que o real; nos testes esperar por
  condição (`ateQue`) e não por milissegundos. Tiro de teste dentro de casa some na parede no mesmo quadro.
- Arte: o dono gostou de pixel art mais detalhada (personagens, armas, itens, robôs) — ícones atuais são recortes em
  canvas, provisórios.

## Tela da toca (menu estilo pixel, dez/2026)
- Modelo do dono: `toca/ref/toca_menu.png`. A toca agora é um MENU 2D por cima (o quarto 3D fica escondido): abas JOGAR/BANCADA/RAIDER/MERCADORES/RÁDIO/LOJA,
  moedas = materiais do estoque, nível + apelido, Missões da Toca (metas persistentes), Transmissão (esquadrão ou "sinal" = subir solo),
  personagem grande no centro (`art/ref/heroi.png`, `image-rendering:pixelated`), botões redondos, VOLTAR, INVENTÁRIO e INICIAR PARTIDA.
- IDs antigos mantidos (testes dependem): `aSubir`, `aBanc`, `aEquip`, `aAmg`, `aEsq`, `estq`, `conta`. Offline esconde RÁDIO/Esquadrão.
- Fundo: se existir `art/toca_fundo.png` (sala limpa, sem UI, sem personagem, 21:9) ele entra sozinho; senão usa gradiente.
- Recorte da folha de conceito do ChatGPT: `toca/tools/fatiar_ref.py` (máscara pela cor do fundo + componentes conectados) → `art/ref/*.png`.
- Testes: `teste-saque.js` tinha falha aleatória (pegava o 1º colete, que às vezes vinha do saque) — escolher sempre pelo id/raridade.

## Regra de entrada na partida (dono, dez/2026)
- O jogador entra SEMPRE sozinho — nunca com NPC aliado seguindo. Só entra acompanhado quando um amigo convida (duo, máx. 2).
- O mapa tem o jogador + 9 sobreviventes (bots ou jogadores), em grupos de 1 ou 2. Online, cada jogador do duo tira um bot.
- O dono quer poder escolher jogar com bots ou com jogadores (matchmaking público ainda não existe).
- Ids: atores criados localmente para EU/remotos usam id >= 1e6, para não colidir com os ids dos bots do host (bug em que o convidado via 9 sobreviventes).

## Herói em pixel art (dez/2026)
- Poses do ChatGPT (folha 3x2: frente 3/4, lado, costas 3/4, passo, tiro, dano) → `tools/fatiar_poses.py` (reduz para 96 px nativos, BOX + limiar de alfa)
  → `tools/montar_heroi.py` monta `art/heroi.png/json` (idle, costas, walk, run, shoot, hurt, death; frame 156x112, pivô 96,108, `contorno:false`).
- Aliados e bots usam o mesmo herói com hue-rotate (SPRPAL). Parado olhando para cima usa a anim `costas`.
- SpriteCook e downloads do Pixelwright são bloqueados pelo proxy deste ambiente: o upload/download falha (não gastar créditos).

## Mundo e efeitos em pixel art (dez/2026)
- Peças da superfície: folha 4x3 do ChatGPT → `tools/fatiar_sup.py` → `art/sup/*.png` (casas, carros, barris, árvore, moita, poste, elevador, armário, baú).
  No jogo viram cartazes virados para a câmera (`sprM`, mesmo giro dos personagens). Casas decorativas = cartaz + bloqueio do terreno + entram em `M.casas` (ficam transparentes na frente do jogador).
- Chão e rua: texturas pixel geradas em canvas (`chao()`, `rua()`, `texPix` com NearestFilter), ~40 px por metro.
- Casas com interior seguem 3D, mas com texturas pixel (`fachadaPix` tijolo/madeira, `rebocoPix`, `telhadoPix`, `tabuasPix`); cores vivas antigas passam por `mudo()` (paleta gasta).
- Robôs: `tools/montar_robos.py` monta cao/vigia/atirador a partir de UMA imagem cada (movimento mecânico por deslocamento). Colosso = robo_tripe gigante (cartaz).
- Efeitos: folha 4x3 com fundo preto → `tools/fatiar_fx.py` → `art/fx`. Luz (clarões, projétil, faíscas, explosão, raio, onda) usa blending aditivo, sem recorte;
  fumaça, peças, óleo e escudo ganham alfa. `fx(nome,x,y,z,largura,{t,cresce,sobe,chao,ang,cor,alvo})`. Projétil é deitado no chão e girado na direção do tiro.

## HUD limpo e roda de interação (dez/2026)
- Referência do dono: HUD do ARC Raiders — só vida, escudo (colete), arma/munição e poucos itens. Estilo: escuro translúcido, linhas finas, barras retas finas, bússola no topo com o tempo.
- Roda de interação (botão de balão, canto superior direito): Oi, Negociar?, Tchau, Cuidado. Mostra balão sobre o boneco, vai para o outro jogador pelo evento `fala`; bots perto respondem.
- Ideias do dono para depois: negociar de verdade entre jogadores; mapa bem maior com muitos pontos (referência: mapa interativo do Dam Battlegrounds).
- Mira (pedido do dono): segurar ATIRAR mostra a linha de mira no chão (branca = mira automática). Arrastar o dedo a partir do botão mira na mão (linha amarela);
  há uma ajuda leve: se um robô estiver num cone estreito (cos > .96) na direção, o tiro vai nele. `IN.mira` = direção na tela; `EU.alvo.falso` = ponto sem robô.

## Texturas do dono para envelopar (dez/2026)
- Ideia do dono: ele gera no ChatGPT folhas de TEXTURA chapada (vista de frente, sem perspectiva/sombra, grade 4x4 com linha preta) e eu faço as formas 3D e envelopo.
  `tools/fatiar_tex.py` → `art/tex/*.png` (128 px): paredes (tijolo, tábuas, metal, concreto), telhados, reboco/papel de parede, pisos, escada,
  decalques com alfa (portas, janelas) e faces de contêiner (militar, armário, geladeira, cômoda, baú, ferramentas, maleta, barril, estante, computador).
- `texArq(nome,rx,ry)` clona a textura com repetição própria; ATENÇÃO: clone feito antes do carregamento fica sem imagem — no onLoad copiar `c.image` para cada clone.
- `bxF(par,w,h,d,[+x,-x,topo,baixo,frente,trás],...)` para caixa com material por face.
- 2ª folha de poses do herói (passo B, passagem, corrida A/B, caído, recarregando) entra em `art/heroi_poses2` (escala pela pose de lado, índice 1).
- Pendente: casas de 2 andares com escada (o jogo hoje é todo em um plano; precisa de andar no y para jogador/robôs/colisão).

## PvPvE e extrações que fecham (dez/2026, pedido do dono)
- O jogo agora é PvPvE: os 9 outros sobreviventes (bots, em grupos de 1–2) atacam quem não é do grupo deles e brigam com os robôs. `grpDe(o)`: 'eu' para mim e o meu duo; bots = nome do grupo.
  Balas de sobrevivente (`nos`) acertam robôs e sobreviventes de outro grupo. Bot abatido morre de vez e larga saque (drop sincronizado). Tiro de bot vai ao convidado como código 12 (hostil).
- 3 elevadores (Oeste, Leste, Norte). Fecham na metade, aos 3/4 e no fim da expedição (`FECHA`), ordem sorteada pela semente (igual no duo). Aviso 1 min antes; fechado fica vermelho e cinza no minimapa.
  Linha "EXTRAÇÕES n · X fecha em m:ss" embaixo do tempo. O dono disse que pode ser "menos que 10/15/20 min" — ajustar `FECHA` se pedir.
- Câmera mais longe (DIST 22) e personagens menores; HUD menor: vida embaixo à esquerda (acima do controle), arma/munição acima dos botões, botões menores.
- Animação: âncora horizontal pelo centro da CABEÇA (corpo não pula de lado); andar usa a velocidade para o ritmo; correr só acima de 5.4 (adrenalina).
  O dono acha a animação ainda ruim: precisa de ciclos completos (6–8 poses) desenhados.
- Mira da granada (pedido do dono): segurar GRANADA mostra arco pontilhado (THREE.Points, tamanho fixo em pixels) e círculo do raio da explosão no chão;
  arrastar escolhe direção e distância (até 11 m); soltar lança; voltar o dedo ao centro depois de arrastar cancela. Tiro = linha reta (tipo red dot).
- Corrida: folha de 8 poses do dono (4x2) → `fatiar_poses.py ref/heroi_corrida.png art/heroi_corrida 89 1 4 2` (corrida desenhada um pouco menor que em pé).
  Na montagem a corrida alinha pela cabeça (x) e pelo TOPO (y) — os pés saem do chão sem o corpo pular. Corre a partir de 3.6 de velocidade; o ritmo segue a velocidade.
- Móveis: 3ª folha (`ref/tex_moveis.png`): sofá, cobertor, travesseiro, mesa, tapete, fogão, pia, bancada, TV, quadro, prateleira, pôster, porta aberta e cortina (decalques).
  Quadros/pôsteres/prateleiras vão nas paredes de dentro (norte e oeste); a moldura de porta aberta vai no vão da porta.

## Skins (dez/2026, decisão do dono)
- Skin = personagem INTEIRO (não troca peça por peça). O mesmo visual aparece grande na toca (retrato) e na partida.
- `VISUAIS` (lista de skins: id, nome, folha de sprites `arte`, retrato `ret`), `SAVE.skin`, `aplicarSkin()`; aba RAIDER abre o painel de skins. O botão INVENTÁRIO agora tem o id `aEquip`.
- Para uma skin nova em sprite: 3 folhas do ChatGPT (6 poses base, 6 poses passo/recarga, 8 poses corrida) → mesmos scripts do herói → `art/<skin>.png/json`.
- Primeira skin pedida: "Piloto" (capacete de astronauta retrô + jaqueta de aviador camuflada com gola de pelo), versão própria sem patches com texto nem personagens de terceiros.
- Boneco 3D: o dono trouxe um pacote de animações FPS de um colega (dono "kharma" no tar); aguardando confirmar que o colega é o autor. Alternativa sem dúvida de licença: Quaternius (CC0).

## Personagem 3D (dez/2026) — boneco com esqueleto e animações de rifle
- O dono pediu o boneco 3D "já". Fonte: pacote de animações FPS que ele disse ter recebido de um colega (FBX ASCII 7.3, esqueleto de 60 ossos, boneco "Human_Sample 2.0").
- Conversão SEM binário externo: `tools/conv.html` + `tools/conv.js` abrem os FBX no Chrome sem tela com o FBXLoader do three r128 (npm three@0.128.0),
  reagrupam os triângulos por material (senão o exportador gera ~90 partes = 90 draw calls), exportam `art/3d/boneco.glb` e salvam as animações reamostradas a 20 fps
  em `art/3d/anims.json` (só rotações + posição do quadril `spine1_loResSpine1`). Rodar o binário FBX2glTF baixado do npm foi barrado pela segurança — não insistir.
- No jogo: `lib/GLTFLoader.js` e `lib/SkeletonUtils.js` (examples/js do r128; o sincronizar copia `lib/`). `boneco3D()` clona com SkeletonUtils, cor por material
  (camisa = cor do time, pele, calça), mochila em caixa no osso das costas e rifle de caixas que a cada quadro fica na mão direita apontando para a esquerda (pegada de 2 mãos).
  `animar3D()` escolhe idle/walk/run/shoot/reload/hurt/death com crossfade e vira o corpo para onde anda ou mira (360°). Bots abatidos usam `a.morto` para tocar a queda.
- Filtro de pixel: o canvas inteiro desenha em `PIXEL=.62` da resolução e o CSS amplia com `image-rendering:pixelated`.
- A toca mostra o MESMO boneco 3D grande (vitrine com renderizador próprio; arrastar gira).
- O boneco de exemplo NÃO tem mapa UV aproveitável (UVs degenerados): textura pintada não encaixa. Próximo passo: gerar UV próprio por partes do corpo (projeção cilíndrica por osso) ou trocar por modelo com UV.
- UV próprio (`prepararUV`): cada vértice vai para a parte do osso de maior peso e é desenrolado como cilindro em volta do eixo da parte (frente do corpo no meio da célula).
  Atlas 256x256 `ATL` (tronco, cabeça, braços, antebraços, coxas, canelas). r128 não tem `getComponent` — ler `skinIndex.array[i*4+k]`.
- `pintarSkin(id,cor)` pinta em pixel art: Sobrevivente (jaqueta na cor do time, gola de pelo, rosto com barba e óculos, calça cinza, botas, luvas) e Piloto
  (jaqueta camuflada, broches de radiação e escudo, patch no braço, calça oliva). `capacete(o)` monta o capacete do Piloto no osso da cabeça
  (posição/rotação pela boneInverse, frente = +Z do corpo). Skin do jogador = `SAVE.skin`; bots usam Sobrevivente na cor do grupo.

## Boneco Synty + animações em camadas (dez/2026)
- Modelo: `PolygonSyntyCharacter` do ANIMATION Base Locomotion (pacote legítimo do dono, dono 0/0 no tar) → `art/3d/synty.glb` (texturas removidas no export: o GLTFExporter quebra com mapa sem imagem).
- Pernas: Base Locomotion (idle, walk, run, sprint, andar/correr para trás). Tronco/braços e corpo inteiro (mirar, atirar, recarregar, dano, morte, granada): pacote FPS do colega,
  RETARGET para o esqueleto da Synty em `tools/conv.html` (`retarget()`: rotação de mundo = fonte(t)·inv(fonte T-pose)·alvo T-pose, usando `T-Pose.fbx` do FPS e `A_TPose_Neut` da Synty; quadril só sobe/desce).
- Em jogo as animações tocam em 2 camadas ao mesmo tempo: `lo_*` só com trilhas de Hips/pernas, `up_*` só com o resto; dano/morte/granada são corpo inteiro e apagam as camadas.
  Andar para trás quando o movimento é contra a direção da mira. `tools/conv.js synty` refaz tudo.
- UV próprio e capacete usam os nomes de ossos da Synty (Head, Neck, Spine_03, Shoulder/Elbow/Hand_L/R, dedos da direita terminam em `_1`).

## Personagens em VOXEL (dez/2026)
- Fonte: avatar aberto do VoxEdit (Sandbox, "Seb's Avatar", licença de uso ilimitado inclusive comercial — o dono baixou o .zip). Só as PEÇAS DO CORPO são usadas;
  a cabeça é gerada por código (`voxCabeca`), porque a original é o rosto de uma pessoa real.
- `tools/vxm2json.py` lê .vxm (VXM até versão D/13, baseado no leitor do vengi, MIT) → `art/3d/vox_corpo.json` (tamanho, pivô, cores usadas, voxels).
- No jogo `vestirVox()`: esconde a malha da Synty e prende cada peça (origem no pivô do VoxEdit) no osso equivalente (`VOXB`), alinhando membros pelo osso filho (`VOXF`).
  Usa as MESMAS animações (Synty + FPS). Cores por parte via `corVox` (jaqueta camuflada ou da cor, calça, luva, bota). Cores de vértice precisam de `convertSRGBToLinear()`.
- Skins de teste: `piloto_vox` e `sobrevivente_vox` na aba RAIDER.
- O .zip também traz ~170 animações .vxa (Interact, Pick Up, Dodge, Crouch, Crawl, Death, Get Hit...) e o esqueleto .vxr — dá para converter depois (o vengi também lê VXA/VXR).
