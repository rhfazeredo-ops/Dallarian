# Monstros em low poly liso (31/dez/2026)
175 folhas novas para os 554 monstros. O jogo pinta cada um na hora com as cores de `MOBS[k].c` (uma folha serve para todas as variações).
- **Bichos, criaturas de Morgélia e chefes:** a receita continua sendo `gente/fera.py` e `gente/chefes.py`; `prepara.py` copia para `mobs5/src` trocando esfera/cone lisos por facetados, `liso.py` troca os "volumes fundidos" por blocos facetados e a foto pixelada por duas fotos: cinza com luz e classe de cor.
- **Humanoides (16):** `bando5.py`, com o corpo dos moradores (`povo5/povo.py`): roupas em `TIPOS`, cabeças especiais em `Mob.cabeca`, armas em `Mob.extras`, poses em `pose()`. Saia longa segue o osso `sai_l/r` (linha quadril-pé).
- **Refazer um:** apagar `q/<nome>` (e `q/<nome>_i`), `bash uma.sh <nome> fera.py lobo` (ver `fila.txt`) ou `QUEM=bandido python3 bando5.py`, depois `python3 junta5.py <nome>` e `python3 junta5.py tabela`. Encostou no alto da célula: `MAIS=90` antes do comando (só chefes.py).
- **Todos:** `bash fila.sh` (~2h30 em 2 núcleos) e `bash pacote.sh`.
- **No jogo:** `feras.js` + `feras_t.js` + `pv_m_<nome>.webp` (folhas grandes em pedaços `~1`, `~2`..., abertas uma por vez). Quadros: 0-5 andar, 6-9 golpe (8 acerta), 10 caído, 11-14 parado, 15-20 habilidade de chefe.
- **Conferir:** `folha5.py nome 0-14 0,1,2,4`; `t/mob5.py mapa tipos` (dentro do jogo); `t/todos5.py 0/2` (entra em todos os mapas e lista quem ainda está no estilo velho); `t/mede5.py`.

As receitas em `src/` já têm os consertos do fiscal (31/dez): NÃO rodar `prepara.py` de novo por cima delas.

## Montarias e bichos de voo (31/dez/2026)
61 montarias (`src/montarias.py`), grifo, hipogrifo e mantícora voando e no chão (`src/montaria.py`). `bash filam.sh` renderiza tudo (`filam.txt`), depois `pacote.sh`. A variável `FRE` gera `_f.png`: o que passa na frente do cavaleiro (cabeça, pescoço, patas da frente); no jogo vira a folha `<nome>_f` (colunas 11-21, linhas 0, 1 e 2 = direções 0, 1 e 7). Altura da sela continua em `mts.js`. Listra e mancha são pintadas uma vez por bicho (`pintado` em `liso.py`, guardado em `pint/`), senão mudam de lugar a cada quadro. Conferir montado: `monta5.py heroi chave,chave,grifo`.

## Manchas que pulavam (31/dez/2026)
Causas: a pintura era refeita a cada quadro e o bloco do membro girava 90° no próprio eixo. Agora `pint/<nome>.json` guarda a pintura,
`pint/<nome>_g.json` a referência de giro e `pint/<nome>_v.json` o pano. Em montaria usar `SEMPERNA=1` (manta só no tronco).
`SO=<quadros>` refaz só alguns; depois `touch q/<nome>` e `pacote.sh` (ele olha a data da pasta).
