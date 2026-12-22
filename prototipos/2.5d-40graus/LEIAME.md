# Clareira das aranhas: 2.5D a 40° (22/dez/2026, pedido do dono)
- **Herói:** a arte de corpo inteiro do dono (`ferramentas/arte.png`) cortada em peças e animada em 2D por `heroi40.py` (parado 4, andar 8, golpe 8; frente e costas; esquerda = espelho). Costas (capa e cabelo) desenhadas por código, porque a arte só tem a frente. Célula 192x160, pé em (97,125).
- **Aranhas:** modeladas por código no Blender sem tela (`aranha40.py comum|chefe`), 8 direções: andar 6, bater 4, morta 1.
- **Cenário:** cena 3D montada por código (`cena40.py`, 60 px = 1 unidade), foto única a 40° em pixel art (`fundo.png`) + peças altas recortadas da mesma foto (`frente.png`, posições em `cena.json`) para o herói passar por trás. `cores.py` refaz a paleta sem perder fogo e cogumelos.
- Rodar as ferramentas numa pasta com esses arquivos; precisa de `pip install bpy`.
- `../2d-skill/`: teste anterior, cavaleiro CC0 da skill nb3 transformado no Dallarian (parou antes do jogo).
