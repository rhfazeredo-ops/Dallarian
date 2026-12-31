# Continente novo (30/dez/2026): plano aguardando o ok do dono

Um continente só, contínuo, de 70.000 x 58.000 px do jogo (terra: 2,66 bi px², 4,4x a soma dos mapas antigos do continente). 31 zonas, níveis 1 a 60, 19 vilas e cidades.
`plano.py` é a fonte única (zonas, níveis, vilas, rios, estradas, costa). `gera.py` faz o dado (`mundo.npz`: altura, zona, água, serra). `pinta.py` e `rotulos.py` fazem a imagem.

Regras: as 4 vilas iniciais ficam nos cantos; duas zonas vizinhas com salto grande de nível ganham serra no meio; toda vila liga por estrada.

Pedido do dono: refazer mapa, chão, natureza, casas **por fora**, cenário e monstros no estilo low poly liso. **Não mexer** em dungeons nem no interior das casas. História fica para depois.

Técnica decidida: o chão deixa de ser uma foto gigante por mapa e passa a ser montado pelo jogo em pedaços, em volta do herói, a partir do dado e de peças. É o que permite este tamanho no celular.

Ordem: 1) dono aprova o mapa; 2) natureza e chão + motor de pedaços, provados na Floresta de Aldren; 3) monstros; 4) casas por fora e vilas; 5) demais biomas; 6) religar missões, voos, portais das dungeons e salvar a posição de quem já joga; 7) só então trocar no jogo que está no ar.

## Etapa 1 pronta para o dono ver (30/dez): natureza e chão da Floresta de Aldren
Fontes em `natureza/`. `pecas.py` modela (cada peça é uma função), `foto.py` tira a foto da peça e da sombra (2,5x, 40°, mesma luz dos heróis), `atlas.py` junta, `chao.py` faz os ladrilhos, `dados.py` recorta o continente (estrada, água e serra por distância), `pagina/mundo.js` é o motor (WebGL): chão num shader, peças em lote por profundidade, sombra mais forte vence (não soma), árvore na frente do herói fica transparente e ele aparece por cima.
Página "Floresta de Aldren (teste)": slug `b3426bc4-00e5-413e-8a33-b8683d12fa2e`. Testes: `testa.py`, `testa2.py`.
Regra de plantio: nada de copa cobrindo estrada (olha 95 e 190 px acima do tronco). Falta: casas da Vila da Lenha, monstros.

**Desempenho (30/dez, dono disse que travava):** `mundo.js` v2 custa ~1/3 da v1. Miolo opaco das peças desenhado primeiro, da frente para trás, com profundidade (`atlas.py` recorta em células `c` = opaca e `b` = borda); malha fixa na placa; chão, sombras, ponte e ninfeias guardados numa folha com folga de 56 un e refeitos só quando a câmera anda (`guarda`); a cada quadro só a água é recalculada (`F3`). Se cair abaixo de ~48 quadros a resolução desce sozinha até 70%.
**Câmera aprovada pelo dono: a mais próxima** (fator 1,12, ou 2,8 px por unidade em 1080 linhas). Por isso as peças saem em 2,8x. Os heróis ainda estão em 2,5x: refazer em 2,8x quando entrarem no mundo novo.

## Árvores e arbustos v2 (30/dez, `natureza/copas.py`)
O dono recusou a v1 (folhas grandes soltas e copa de brócolis) e mandou referências (que **não** entram no repo). Receita aprovada para seguir:
- copa = 4 a 8 **nuvens de folha separadas**, com lobos menores para quebrar a silhueta; dá para ver os galhos entre elas;
- folhas pequenas, pontudas e **caídas em telha**; cor clara no alto e escura/fria embaixo; miolo com luz macia;
- tronco grosso, **torto e bifurcado**, raiz aberta e pinceladas compridas na casca;
- espécies: carvalho (4), pinheiro (3), bétula (2), anciã, e destaques `am_outono`, `am_ouro`, `am_rosa` e `am_teal` (este fora do atlas, para outra região).
- `foto.py` junta `PECAS_V2` por cima de `PECAS`; o atlas usa `rectpack` e **não pode passar de 4096**. A distância no mapa é por espécie, para a mata não tapar o herói.
