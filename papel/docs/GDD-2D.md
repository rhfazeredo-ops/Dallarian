**DALLARIAN**

Game Design Document • Versão 0.1

Um mundo de papel, uma aventura épica. (Slogan proposto.)

Documento mestre de concepção \| RPG mobile 2D de ação e fantasia
medieval. Consolidação das decisões e propostas discutidas até 28 de
novembro de 2026.

<img src="docs/gdd-img/media/image1.png"
style="width:6.77in;height:3.04469in" />

Referência visual aprovada da HUD. Imagem conceitual, não captura da
implementação final.

## Visão do produto

Um RPG inicialmente offline, com heróis selecionáveis, exploração de
regiões conectadas, combate em tempo real e progressão por artefatos. A
experiência deve transmitir a sensação de uma página de livro ilustrado,
com figurinhas que ganharam vida.

## Pilares de design

Exploração e puzzles (Zelda: A Link to the Past); classes, masmorras e
progressão (World of Warcraft); heróis distintos e builds por artefatos
(Drakantos); atividades curtas no mundo (Diablo IV). São referências de
design, não reprodução de seus conteúdos.

Status: decisões já acordadas são registradas como diretrizes; números,
mecânicas detalhadas e propostas de expansão permanecem sujeitos à
validação.

# 02 / Mundo e exploração

O continente será organizado em mapas médios instanciados, conectados
entre si, para favorecer o desempenho no celular. Não se trata de um
mundo contínuo totalmente aberto. NPCs, missões, segredos, coleta,
puzzles, minimasmorras e arenas de chefes compõem as regiões.

## Mapa continental — 25 áreas planejadas

| **Faixa** | **Oeste → leste (ordem conceitual)**                                                                                         |
|-----------|------------------------------------------------------------------------------------------------------------------------------|
| Norte     | Planalto com toca de lobo; ruínas de colunas; clareira com pedras em anel; bosque de pinheiros; passagem de montanha e mina. |
| Segunda   | Pradaria com lago; colinas com ovelhas; floresta com vila, igreja e moinho; cidade murada e castelo; estrada real.           |
| Central   | Fazenda com espantalho; pomar de macieiras; lago com ponte; fazendas e moinho; porto na costa leste.                         |
| Quarta    | Brejo; aldeia sobre palafitas; rio com pontes; bosque sombrio; praia com conchas.                                            |
| Sul       | Toca de aranhas; vale de cogumelos gigantes; vilarejo de pedra e fonte; moinho velho e trigo; cabo com farol.                |

Floresta de Aldren é a região presente no protótipo visual. Os demais
nomes oficiais, conexões e requisitos de acesso ainda serão definidos.
No menu, o mapa será uma ilha orgânica em pergaminho sépia, sem
quadrículas visíveis.

## Ciclo de jogo

Selecionar herói → explorar uma região → cumprir missões, enfrentar
monstros ou chefes → ganhar experiência e artefatos → ajustar a build →
avançar para desafios mais difíceis.

## Direção dos assets

Tilesets de costa, pântano, montanha e bosque sombrio; cenários
medievais com casas, árvores, pontes, ruínas, portos; móveis de
interiores, taverna, igreja e ferraria. Sprites em 2D com recorte
branco, contorno marrom e cores chapadas. Perspectiva superior fixa, sem
efeito de diorama 3D.

# 03 / Heróis e progressão

Heróis predefinidos, com identidade própria, arma e estilo de combate. A
seleção de heróis terá referência na apresentação de World of Warcraft,
adaptada à linguagem papercraft e sem copiar sua interface. Os nomes não
definidos continuam provisórios.

| **Herói**    | **Arma / estilo**                                           | **Papel sugerido** |
|--------------|-------------------------------------------------------------|--------------------|
| Dallarian    | Paladino humano; martelo e impactos de Luz Sagrada.         | Tanque             |
| Lâmina Solar | Paladina elfa sangrenta; montante e cortes precisos de luz. | DPS corpo a corpo  |
| Sacerdotisa  | Humana; cura, bênçãos e proteção.                           | Suporte / cura     |
| Ladino       | Humano; furtividade, ataques rápidos e precisão.            | DPS corpo a corpo  |
| Maga de Fogo | Humana; ataques à distância e magia de fogo.                | DPS à distância    |

## Três camadas de progressão

Nível do herói: evolução individual por experiência obtida ao jogar,
completar missões e enfrentar desafios. Nível da conta: evolução
coletiva derivada dos níveis conquistados por todos os heróis. Item
Level (iLvl): indicador sugerido do poder dos artefatos.

Fórmula inicial sugerida, não aprovada: nível da conta = 1 + parte
inteira da soma dos níveis ganhos pelos heróis dividida por cinco. Um
herói recém-desbloqueado no nível 1 não concede progresso por si só. A
fórmula deverá ser ajustada após testes.

## Combate e identidade

Cada herói deverá oferecer experiência de combate própria mesmo quando
compartilha uma classe. Dallarian usa a luz de maneira contundente;
Lâmina Solar a utiliza como energia cortante. Juízo Solar é uma
habilidade já concebida para a elfa: onda de luz dourada em forma de
lâmina.

Árvores de talentos, habilidades supremas, recursos específicos de
classe, número de espaços de artefatos e limite de níveis ainda precisam
ser definidos.

# 04 / Bestiário e chefes

## Monstros já concebidos

| **Monstro**         | **Identidade visual / equipamento**                              |
|---------------------|------------------------------------------------------------------|
| Lodoso Atirador     | Anfíbio verde-musgo com barbatana, zarabatana e dardos.          |
| Sapo-Bomba          | Sapo redondo vermelho-alaranjado, bochechas infladas e pavio.    |
| Lodoso Guardião     | Anfíbio corpulento com casco, escudo de concha e clava de coral. |
| Aranha Cuspideira   | Aranha roxa com listras verde-limão e veneno brilhante.          |
| Esqueleto Guerreiro | Elmo amassado, escudo rachado, espada enferrujada e capa azul.   |
| Fungoide            | Cogumelo vivo vermelho com pernas de raiz e esporos amarelos.    |
| Harpia              | Mulher-pássaro com penas azul-acinzentadas e garras amarelas.    |
| Goblin Saqueador    | Goblin verde com capuz remendado, saco de ouro e adaga.          |
| Caranguejo Gigante  | Caranguejo vermelho com cracas, algas e pinças assimétricas.     |

## Bosses já concebidos

| **Chefe**        | **Identidade visual**                                                            |
|------------------|----------------------------------------------------------------------------------|
| Lobo Rei         | Lobo branco e prateado, olhos azul-gelo, coroa de ferro e correntes quebradas.   |
| Grão-Lodoso      | Anfíbio gigante com coroa de conchas, manto de rede e cajado de crânio de peixe. |
| Aranha Rainha    | Aranha roxa gigante, coroa de cristais rosados, teias e ovos.                    |
| Javali Ancestral | Javali colossal coberto de musgo, presas rachadas e pedras rúnicas laranjas.     |

Sprites: quatro vistas por criatura (frente, esquerda, direita e
costas). Mecânicas, atributos, fases e tabelas de loot específicas ainda
serão projetados. Os chefes regionais reaparecem após um intervalo e
possuem lista fixa de artefatos possíveis.

# 05 / Masmorras e artefatos

## Atividades e recompensas

| **Atividade**          | **Funcionamento**                                                                                                                                                         |
|------------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Chefes regionais       | Arenas no mundo, reaparecimento periódico, tabela fixa de drops; iLvl e dificuldade variam conforme a progressão.                                                         |
| Minimasmorras          | Entradas no mundo, monstros menores, puzzles e desafios rápidos.                                                                                                          |
| Masmorras por contrato | Painel da cidade → aceitar contrato → teleporte → objetivos e boss. Recompensa aleatória ao cumprir contrato e outra ao derrotar o boss; é possível sair após o contrato. |

Objetivos possíveis: eliminar uma quantidade de inimigos, recolher itens
de drops ou do cenário, reparar objetos, destruir estruturas ou derrotar
o chefe. Exemplo proposto: Caverna Infestada, destruir oito casulos e
eliminar quinze criaturas; Aranha Rainha como objetivo adicional. Se o
contrato for matar o próprio chefe, a regra de dupla recompensa precisa
ser definida.

## Artefatos e construção de builds

Diretriz acordada: artefatos do mundo concedem apenas atributos; os
melhores, obtidos em masmorras avançadas, concedem poderes especiais.
Raridades propostas: comum, incomum, raro, épico e lendário. A raridade
exata que libera poderes não está fechada.

| **Artefato especial**     | **Efeito conceitual**                                       |
|---------------------------|-------------------------------------------------------------|
| Coração do Lobo Rei       | Invoca um lobo espectral aliado.                            |
| Olho da Aranha Rainha     | Cria área de veneno com dano contínuo.                      |
| Pedra do Javali Ancestral | Oferece proteção temporária contra danos.                   |
| Ampulheta Arcana          | Reduz a recarga das habilidades.                            |
| Cristal da Fênix          | Evita um golpe fatal e recupera parte da vida, com recarga. |

Artefatos ativos terão atalhos na HUD; efeitos passivos permanecem no
inventário. Atributos, raridades, duração, recargas, chances de drop e
regras de equipar ainda não foram balanceados. Nomes não implicam uma
fonte de drop já definida.

# 06 / HUD, menus e desenvolvimento

<img src="docs/gdd-img/media/image1.png"
style="width:6.77in;height:3.04469in" />

Mockup aprovado: exemplo de composição, com valores ilustrativos.

HUD: retrato com símbolo da classe, nome, nível, vida e mana; título da
região centralizado no topo; minimapa circular e engrenagem no canto
superior direito; pergaminho (missões), mochila (inventário) e livro
(habilidades) à esquerda do minimapa; objetivos abaixo. Joystick
discreto no canto inferior esquerdo; poção circular com contador à
esquerda dos botões de combate; artefatos ativos em fileira acima. Toque
no retrato abre a ficha; no minimapa, o mapa completo. Sem atalhos
redundantes abaixo do retrato.

## Menus e multiplayer

Seleção de heróis com apresentação inspirada no WoW, adaptada ao
papercraft. Menus com camadas de papel, madeira e pergaminho; mapa
continental em sépia. Os três conceitos de menus mencionados na conversa
não estavam disponíveis para inclusão nesta versão. Multiplayer opcional
futuro: cooperativo para até três jogadores, principalmente em masmorras
difíceis; foco inicial offline.

## Próximas definições

Lore, reinos e facções; desbloqueio de heróis; combate e atributos;
talentos; economia e profissões; inventário e upgrades; dificuldade,
drops e endgame. Validar performance mobile, escala dos botões e
legibilidade antes de fixar valores.

Sequência de produção sugerida: protótipo de Aldren e HUD → combate de
um herói → progressão e drops → primeira masmorra por contrato →
expansão de conteúdo → avaliar cooperativo. As prioridades são uma
proposta, não um cronograma aprovado.

## Versão de missões (dez/2026)
- Sem mundo aberto e sem PvP por enquanto. A Cidade de Dallarian é a única vila: taverna (Capitão Ulric, missões),
  igreja (Irmã Clara, poções), ferraria (Duran: cria artefatos com materiais e aprimora), Contador Ábaco (lore).
- Rank da conta por região (1 a 5). Missão cumprida na dificuldade do rank atual dá pontos (caçada 1, demais 2);
  3 pontos sobem o rank. A região seguinte abre com Rank 2 na anterior.
- 3 heróis iniciais (Paladino, Sacerdotisa, Maga de Fogo), troca no painel de missões; Ladino libera no Rank 3 e
  Lâmina Solar no Rank 4. Ouro, artefatos, materiais e poções são da conta; nível e artefatos equipados, de cada herói.
- Especial: tocar = normal; segurar ~0,6 s e soltar = versão carregada (gasta 1,6x de mana).
- Região 1: Pradaria dos Lobos (detalhes em `bioma01-pradaria-dos-lobos.md`). 5 missões sorteadas (3 por visita,
  mudam a cada volta): Controle da Matilha, Presas para a Ferreira (R2), Couro para o Curtidor, O Alfa de Caça (R3),
  Uivo do Rei (R3). Matilha por rank: R1 só Lobo Cinzento; R2 entra Lobo de Presa Grande; R3 entra Loba Alfa
  (uiva e chama 2 lobos). Rank 5: chefe com chance de Coração do Lobo Rei.
