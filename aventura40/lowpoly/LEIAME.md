# Personagem low poly liso, pintado sobre a peça (dez/2026)

Estilo escolhido pelo dono: MMO low poly **liso** (linha visual do Albion, personagem original), sem Tripo e sem pixel.
Herói piloto: Dallarian, skin base (~7,5 mil triângulos, um atlas de 2048).

| Arquivo | O que faz |
|---|---|
| `malha.py` | peças em código: `loft`, `membro`, `caixa` chanfrada, `tubo`, `anel`, espelho; já saem com UV e peso de osso |
| `pinta_lp.py` | pintura em código: pinceladas, volume, desgaste, borda clara, relevo |
| `dallarian.py` | o corpo e a armadura (`monta`) e a pintura das 16 células (`atlas`) |
| `cena_lp.py` | poses com os movimentos CC0 (UAL), braços presos ao cabo do martelo, cena do Blender |
| `ver.py at` | folha de prova (`at` repinta o atlas) |
| `saia.py` | prova da saia na corrida |
| `exporta.py` | `modelo.json` do visualizador e o mapa UV em branco |
| `pagina/` | visualizador three.js (girar com o dedo, animações, malha) |

Lições: cor do pano fica em blocos simples e o volume vai pintado; mechas de cabelo são poucas e grandes;
saia precisa de peso alto na coxa **só na frente** (`bs`), senão a perna atravessa; ombreira pesa mais na clavícula que no braço;
posição em int16 usa fator 16000 (altura até 2,04), com 20000 a cabeça estoura.
Precisa de `mov.pkl` (movimentos convertidos por `aventura40/corpo3d/`).

**Cabeça (`cabeca.py`)**: facetada, vértice a vértice, medida na folha do dono (frente dá x e z, lado dá profundidade e z).
Cada plano do cabelo recebe o tom na mão (`c m e x`, claro a escuro) e sombreamento reto. Tubos e mechas onduladas ele recusou.
Quando houver folha de referência dele, medir em pixels e modelar em cima dela; `cabver.py` compara os dois lado a lado.
**Corpo**: proporção robusta de MMO aprovada como direção: ombro e peito largos, cintura fina, antebraço, mão, panturrilha e bota grandes, pernas abertas.
Poucas curvas: membros de 6 lados, tronco de 8, sombreado reto, quase sem dobras pintadas (~3,9 mil triângulos).
Cabelo: só os blocos da folha, sem fios nem lascas soltas (ele achou estranho); `VOL` em `cabeca.py` controla o volume.
Martelo de duas mãos: uma mão perto da cabeça do martelo, outra na ponta do cabo (`ABERTO`), nunca juntas como espada; golpes próprios em `GOLPES` (cena_lp.py).
Ataque básico tem 2 golpes sorteados: `GolpeLado` e `GolpeCima`, nunca o mesmo mais de 2 vezes seguidas; começam e terminam na pose de parado.
`desvia.py` calcula o desvio das mãos que tira o martelo de dentro do corpo (grava `ajuste_maos.json`; rodar de novo sempre que mudar corpo, golpe ou pegada, ~3 min).
`golpes.py` é a prova: mostra as poses e conta quadros com o cabo dentro do corpo (tem que dar 0). `ritmo.py` mede tremidas.
`GolpeCima` (42 quadros, impacto no 22): junta força, arqueia com o martelo atrás da cabeça, passo à frente e queda reta. `pernas.py` prova as pernas.
Quem modela é o agente `modelador-3d` (`.claude/agents/`).

## Lyandra (`lyandra/`, dez/2026)
Feita pelo agente `modelador-3d` a partir da arte do dono. 4,8 mil triângulos. `lyandra.py` (corpo, armas, pintura), `cabeca_lya.py`, `cena_lya.py` (guarda com escudo, corrida, 2 golpes), `golpes_lya.py` (detector), `confere_lya.py`, `prova_lya.py`, `exporta_lya.py`, `testa_pagina.py`.
Espada na mão direita e escudo no antebraço esquerdo, cada um com matriz própria. Cabelo comprido: 5 blocos largos atrás, coroa inteiriça, parte baixa presa ao peito; tiras finas ficam com cara de "cacho de banana".
Trabalha em `/home/claude/lyandra_lp`, com `malha.py` e `pinta_lp.py` de `/home/claude/lowpoly`.
