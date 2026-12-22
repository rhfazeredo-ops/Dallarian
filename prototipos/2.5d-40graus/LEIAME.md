# Clareira das aranhas: 2.5D a 40° (22/dez/2026, pedido do dono)
- **Herói (versão atual):** `ferramentas/pala40.py` modela o Dallarian em 3D por código seguindo a arte do dono, sobre o esqueleto da Quaternius (`biblioteca/animacoes-humanoides`), e fotografa em pixel art: 8 direções x 20 quadros (parado 4, CORRER 8 = Sprint_Loop, golpe 8). `python3 pala40.py t` = poses de teste em /tmp/pa_t.png. Folha `paladino.png`: célula 256, 10 por linha, 2 linhas por direção, pé em (128,172).
  O esqueleto importado fica girado 180° (usar `ler`/`delta`, nunca `pb.matrix` direto). O dono quer ele correndo, não andando.
- **Versão recusada pelo dono:** `heroi40.py`, a arte 2D cortada em peças (parecia boneco de papel). Não repetir esse caminho.
- **Aranhas:** modeladas por código no Blender sem tela (`aranha40.py comum|chefe`), 8 direções: andar 6, bater 4, morta 1.
- **Cenário:** cena 3D montada por código (`cena40.py`, 60 px = 1 unidade), foto única a 40° em pixel art (`fundo.png`) + peças altas recortadas da mesma foto (`frente.png`, posições em `cena.json`) para o herói passar por trás. `cores.py` refaz a paleta sem perder fogo e cogumelos.
- Rodar as ferramentas numa pasta com esses arquivos; precisa de `pip install bpy`.
- `../2d-skill/`: teste anterior, cavaleiro CC0 da skill nb3 transformado no Dallarian (parou antes do jogo).
