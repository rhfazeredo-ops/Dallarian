# Ferramentas de sprites e animação 2D (GitHub, tópico sprite-animation)

Fonte: https://github.com/topics/sprite-animation — lista guardada em 2026-12-03, em ordem de estrelas.
O dono aceita pixel art ou não: o que importa é ficar muito bem feito.

## Já trazidas para o repositório (skills em `.claude/skills/`)
- **ai-game-art-pipeline** (ybuild-ai, MIT): plano completo de arte de jogo feita com IA — itens, folhas de
  personagem, sprites de combate em GRADE 2D (não em tira), fundos com paralaxe, efeitos, empacotamento e testes
  no celular. Scripts: `chroma_key_magenta.py` (tira o fundo magenta), `sheet_contact.py` (folha numerada para
  escolher quadros), `extract_video_frames.py` (vídeo → quadros, precisa de ffmpeg).
- **2dimg2motion** (WU-HAOTIAN34, MIT): de UMA imagem do personagem para uma animação (andar, atacar, levar dano,
  morrer, magia) em 14 quadros transparentes. Regras de ouro: travar a identidade (rosto, cores, proporção), a arma
  fica sempre na mesma mão, fundo de chroma longe das cores do personagem, espaço largo entre as células.
  Scripts: `standardize_baseline.py` (padroniza a imagem base), `validate_14frame_pattern.py`, `fullframes_to_gif.py`.

## Como usamos (o dono só tem celular e gera imagem no ChatGPT)
O Claude não gera imagem. Então a parte "image_gen" dessas skills vira PROMPT PRONTO para o ChatGPT:
1. Folha base do personagem (já temos o padrão: adesivo chibi, 4 vistas, fundo magenta #FF00FF).
2. Prompt de poses-chave em grade 2×2 (quadros 02/05/08/11 da 2dimg2motion), com a imagem base anexada,
   arma travada na mesma mão, espaço largo entre células.
3. Prompt dos intermediários em grade (ex. 3×4), mesma trava de identidade.
4. O Claude recorta (chroma), alinha pelos pés, monta a folha/atlas, gera GIF de prévia e folha numerada
   para o dono escolher; quadro ruim = refazer o prompt daquele quadro, nunca "consertar" desenhando por código.
5. No jogo: efeitos de impacto (tremor, pausa, partículas) ficam no código, não no desenho.

## Outras da lista que valem a pena
- **Pixelorama** (10k★, MIT): editor de pixel art e animação feito no Godot; tem versão que roda no navegador.
  Bom para o dono retocar quadros no celular (com tela, não pelo Claude).
- **godot-4-importality** (MIT): importa arquivos do Aseprite, Krita, Pixelorama etc. direto como animação no Godot 4.
- **bitmapflow**: gera quadros intermediários entre dois quadros (Rust, app com tela; serve de ideia).
- **Spritesheet-Maker** (GPL-3): junta quadros em folha — o Claude já faz isso com Python/Pillow.
- Específicas de outras engines (React, Unity, Rust/Bevy, Ebitengine, SpriteKit): não servem para nós.

## Plugins conectados (dez/2026)
- **Pixelwright** (MCP): estúdio de pixel art com rig e biblioteca de esqueletos/movimentos (humano, quadrúpede…).
  No ambiente remoto o link do `export_build` é bloqueado pelo proxy: use `render_preview` com zoom 1 e fundo `none`
  e monte as folhas com Pillow (tira: células de 48 px, 1 px entre colunas, faixa de rótulo de 21 px por linha).
  Script pronto do TOCA: `/home/claude/toca/tools/build_sheets.py`. Não dá para duplicar personagem: variações de cor
  saem por troca de paleta no script.
- **SpriteCook** (MCP): geração e animação por IA, cobra créditos (grátis = 40; personagem 12, animação 14–20).
- **Canva** `generate-image` para arte base; **CellCog** para modelos 3D GLB.
