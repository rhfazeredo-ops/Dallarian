# Clareira das aranhas: 2.5D a 40° (22/dez/2026, pedido do dono)
- **Estilo "pixel leve"** (`ferramentas/pix.py`): 40 px = 1 unidade. Três fotos (cor chapada, luz e objeto); cada pixel fica com a cor mais frequente do bloco, luz em 4 degraus, sombra violeta e contorno na própria cor escurecida. O dono recusou a textura anterior (60 px/unidade, granulada).
- **Herói** (`pala41.py`): Dallarian em 3D por código sobre o esqueleto da Quaternius (`biblioteca/animacoes-humanoides`). 8 direções x 28 quadros: parado 4, correr 8, golpe DE LADO 8, pancada no chão 8 (terra santa). Martelo sempre com as DUAS mãos, na frente do corpo. Folha `paladino.png`: célula 184, 14 por linha, 2 linhas por direção, pé em (92,121).
  `python3 pala41.py t` = poses de teste em /tmp/pa_t.png; `c` = refaz só a corrida; sem nada = tudo (~7 min).
  Na corrida, `firma()` segura o tronco e a cabeça: a Sprint_Loop gira tanto que ele mostrava as costas correndo de lado.
  O esqueleto importado fica girado 180° (usar `ler`/`delta`, nunca `pb.matrix` direto).
- **Aranhas** (`aranha41.py comum|chefe`): células 108 e 192; andar 6, bater 4, morta 1.
- **Cenário** (`cena41.py`): foto única 852x576 (`fundo.png`) + peças altas (`frente.png`, `cena.json`). `limpa.py` refaz só a pintura, a partir de /tmp/ce.npz, sem fotografar de novo.
- **Tela deitada nativa** (`index.html`): com o celular em pé, o `#app` gira 90° e o toque é convertido por `loc()`; no primeiro toque tenta tela cheia + trava deitada. A lógica usa medidas de 60/unidade e o desenho multiplica por `Q` = 2/3.
- Testes: `teste.py` (até a rainha) e `toque.py` (toque com o celular em pé + quadros cortados).
- **Recusado pelo dono:** `heroi40.py`, a arte 2D cortada em peças (parecia boneco de papel). Não repetir.
- Rodar as ferramentas numa pasta com esses arquivos; precisa de `pip install bpy`.
- `../2d-skill/`: teste anterior com o cavaleiro CC0 da skill nb3.
