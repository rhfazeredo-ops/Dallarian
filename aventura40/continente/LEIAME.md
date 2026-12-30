# Continente novo (30/dez/2026): plano aguardando o ok do dono

Um continente só, contínuo, de 70.000 x 58.000 px do jogo (terra: 2,66 bi px², 4,4x a soma dos mapas antigos do continente). 31 zonas, níveis 1 a 60, 19 vilas e cidades.
`plano.py` é a fonte única (zonas, níveis, vilas, rios, estradas, costa). `gera.py` faz o dado (`mundo.npz`: altura, zona, água, serra). `pinta.py` e `rotulos.py` fazem a imagem.

Regras: as 4 vilas iniciais ficam nos cantos; duas zonas vizinhas com salto grande de nível ganham serra no meio; toda vila liga por estrada.

Pedido do dono: refazer mapa, chão, natureza, casas **por fora**, cenário e monstros no estilo low poly liso. **Não mexer** em dungeons nem no interior das casas. História fica para depois.

Técnica decidida: o chão deixa de ser uma foto gigante por mapa e passa a ser montado pelo jogo em pedaços, em volta do herói, a partir do dado e de peças. É o que permite este tamanho no celular.

Ordem: 1) dono aprova o mapa; 2) natureza e chão + motor de pedaços, provados na Floresta de Aldren; 3) monstros; 4) casas por fora e vilas; 5) demais biomas; 6) religar missões, voos, portais das dungeons e salvar a posição de quem já joga; 7) só então trocar no jogo que está no ar.
