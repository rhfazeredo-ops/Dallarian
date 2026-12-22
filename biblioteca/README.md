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

## Guardados, sem uso previsto
**ozz** (MIT, animação de esqueleto em C++), **bgfx** (BSD-2) e **wicked** (Wicked Engine, MIT): peças para quem escreve o próprio motor em C++.
