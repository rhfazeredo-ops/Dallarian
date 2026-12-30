# Biblioteca de repositórios dos jogos (dez/2026)

Lista que o dono mandou (dois vídeos do Instagram), conferida em 22/12/2026: todos existem, estão ativos e têm licença livre.
**Baixar só quando for usar:** `bash biblioteca/baixar.sh <nome>` traz a versão conferida para fora do projeto. Nada daqui pesa no APK até ser usado.
Quem usar algo num jogo publicado inclui a licença junto.

## Para a Pequena Aventura (2D, canvas, câmera de cima)
| Nome | Serve para | Situação |
|---|---|---|
| **fastnoise** (FastNoiseLite, MIT) | ruído para chão variado, manchas de grama, neblina, água, nuvens, terreno de mapas novos | **já no projeto**: `biblioteca/fastnoiselite/FastNoiseLite.js` (módulo ES; testado: 400 mil pontos em ~40 ms). O jogo ainda não carrega. |
| **material-maker** (MIT) | texturas de chão, pedra, madeira por nós | programa com tela, de computador; no celular não abre. Serve de fonte de ideias/receitas. |
| **recast-js** (MIT) | inimigos e NPCs desviando de obstáculos | é navegação 3D; para mapa em grade um A* próprio é menor e mais simples. Só se o A* não der conta. |
| **effekseer-web** (MIT) | efeitos de magia | precisa de WebGL numa camada separada, e o jogo é canvas 2D (já usa pixelfx). Só se um dia a tela virar WebGL. |

| **nb3-pixel-character-craft** (scripts MIT, artes CC0) | skill pedida pelo dono (22/12/2026): folha de sprites 2D com guia de pose, 12 estilos, 14 ações de NPC e bicho de 4 patas ajustável | instalada em `.claude/skills/` (v3.0.0, commit 519beae); ferramentas testadas. Imagem é gerada pelo dono no Gemini (Modo B). **Câmera inclinada, não de cima a 90°**: não usar os bonecos dela na Pequena Aventura; serve para jogo novo de plataforma, top-down estilo Zelda ou isométrico. |

## Para o Dallarian 3D (Godot 4.5, `godot/`)
| Nome | Serve para | Situação |
|---|---|---|
| **jolt** (MIT) | física | o Godot já traz: Projeto → Física 3D → motor "Jolt Physics". Não baixar. |
| **recast** (zlib) | caminho de NPCs | o Godot já usa por dentro (NavigationServer/NavigationRegion3D). Não baixar. |
| **meshoptimizer** (MIT) | reduzir triângulos | o Godot já usa para o LOD ao importar; o `gltfpack` dele serve para GLB do Tripo. |
| **fastnoise** (MIT) | ruído | o Godot já traz (`FastNoiseLite`). |
| **terrain3d** (MIT) | terreno editável grande | funciona no renderizador Compatibility (o nosso); no Android o próprio projeto chama de experimental. Testar pequeno antes. |
| **effekseer** (MIT) | efeitos de magia 3D | existe extensão para Godot 4 (effekseer/EffekseerForGodot4); editor é de computador. |
| **voxel** (MIT) | mundo de blocos/cavernas escaváveis | só se o jogo passar a ter terreno destrutível. |
| **humanoit** (código MIT; bonecos com licença à parte) | editor de personagem 3D no navegador: corpo, rosto, cabelo, roupa, pose; exporta GLB com esqueleto | pedido do dono (22/12/2026). Só Chrome/Edge de computador. Antes de publicar algo exportado, conferir `LICENSES.md` dele: os corpos seguem os termos da Epic/MetaHuman, não a MIT. |

## Kit 3D (caso o jogo mude para 3D, pedido do dono em 22/12/2026)
| Nome | Serve para | Situação |
|---|---|---|
| **animacoes-humanoides** (Quaternius, CC0) | 84 movimentos: andar, correr, espada, magia, escudo, plantar, zumbi… | **arquivos já no projeto** (`biblioteca/animacoes-humanoides/`), convertidos para GLB. |
| **kaykit-aventureiros** / **kaykit-esqueletos** (CC0) | 5 aventureiros (cavaleiro, bárbaro, mago, ladino, ladino de capuz; 76 animações) e 4 esqueletos (95 animações), com armas | GLB leves, estilo low poly; baixam pelo script. |
| **blender-mcp** (GPL-3 desde a 2.4.0) | o Claude comandar um Blender aberto num computador | o dono não tem PC. Não precisa: o Blender roda sem tela no ambiente do Claude (`pip install bpy`, testado). |
| **unirig** (MIT) | pôr esqueleto sozinho num modelo parado | precisa de placa NVIDIA com 8 GB; o ambiente do Claude não tem. Até lá, usar o rig do time (tecnicas.md). |
| **hunyuan3d** (licença própria da Tencent) | foto → modelo 3D com textura | placa com 6 GB (forma) ou 16 GB (com textura). A licença exclui União Europeia, Reino Unido e Coreia do Sul: ler antes de publicar. Hoje usamos o Tripo. |
| **mapanything** (código Apache-2.0) | fotos/vídeo → cena 3D | precisa de placa forte. Usar o modelo `facebook/map-anything-apache`; o outro tem licença diferente. Pouco útil para jogo de fantasia. |
| **polyhaven** (complemento do Blender, GPL-3; texturas e luzes do site são CC0) | texturas de pedra, madeira, chão e céu | o site é bloqueado no ambiente do Claude: o dono baixa em polyhaven.com e anexa. |
| **effekseer-godot** (MIT) | efeitos do Effekseer dentro do Godot 4 | tem compilação para Android; não testado. |

## Guardados, sem uso previsto
**ozz** (MIT, animação de esqueleto em C++), **bgfx** (BSD-2) e **wicked** (Wicked Engine, MIT): peças para quem escreve o próprio motor em C++.
**raylib** (zlib, C99, exporta para Android e web): base para programar um jogo do zero em C. Só vale se um dia trocarmos de motor; o jogo atual já é JavaScript no canvas.
