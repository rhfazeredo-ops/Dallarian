# Heróis em 3D de verdade (jan/2027)
Cada skin é UMA malha com ossos (~250 KB, 12 a 24 mil triângulos) desenhada na hora pela placa de vídeo (`her3.js`), em vez de folhas de fotos. Cada herói tem UM arquivo de poses, valendo para todas as skins dele.

| Arquivo | O que é |
|---|---|
| `corpo.py` | raças (HOMEM MULHER ELFO ELFA ORC ORCA = medidas), músculos, malha facetada, `Gente`: `nu`, `casca`, `poe` |
| `cabeca.py` | `Cara` (rosto, olhos, sobrancelha, orelhas, presas, `fio` = bloco de cabelo, `calota`), `mao(g,l,'punho'/'aberta'/'solta')` |
| `roupa.py` | cintos, correias, `saia`, `tabardo`, `capa`, `ombreira`, `casco`, `cano` (braçadeira/greva), `bota`, `pelego` (pelo), `corrente`, `caveira`, `tranca`, `bolsa`, `livro`, `cabo`, `lamina`, `friso`; e de `bicho6`: `placa bloco joia espinho folha flor botao galho escama leque` |
| `anim.py`, `acao.py` | `Rig` (captura de movimento CC0 no esqueleto do herói, `mao`, `arma`, `quadril`, `tronco`, `perna`), ossos moles (`molas`, `moles`), `Acao` (clipes em segundos) |
| `thrakar.py`, `anim_thrakar.py` | **exemplo completo**: copie a estrutura |
| `heroi.py <modulo> [skins]` | gera `modelos/<skin>.h3` e prova `/tmp/v_<skin>.png` (2 a 5 s) |
| `folhacl.py <skin> <heroi> [clipes] [graus] [n] [tam]` | folha dos movimentos em `/tmp/fc.png` |
| `testa.py <heroi>` | tem de dar TUDO OK |
| `instala.sh` | leva para o jogo (só quem coordena roda) |

## Convenções
Frente = -y, esquerda do herói = +x (`_l`), z para cima, metros, descanso em T. Mão em punho segura o cabo com o polegar para -y; a arma é modelada com a pegada na ORIGEM e o cabo/lâmina em +z, no osso `arma` (direita) ou `arma_l` (esquerda, escudo ou segunda garra); `r.arma('arma','r')` cola na mão.
Ossos moles prontos: `saiaF/T/E/D` (saia), `tab1 tab2` (tabardo da frente), `tbt1 tbt2` (de trás), `capa1..3`, `cab1` (rabo de cavalo no alto), `cab2 cab3` (cabelo comprido nas costas), `tra_l tra_r` (tranças), `sol1 sol2` (solto nas costas). Só esses (lista EXTRA em heroi.py).
Cores: classe -> RGB por skin; `brilho` acende (0..1); `metal` reflete (0..1). Cor em blocos lisos, sem textura.

## Clipes que o jogo pede (segundos; tabela `ANH` no .js do herói: h: [_,_,duração,instante do efeito])
`parado` 2,4 (laço) · `correr` .62 (laço) · `g1 g2 g3` golpe comum .64, acerto em .33 · `m1` 1ª habilidade se for de longe ou diferente, .64 · `h2..h6` · `rola` .44 · `cai` 1,5 · `sela` 2,4 (laço) · `senta` 2,4 (laço). Habilidade que dura enquanto canaliza = laço. O jogo mistura um clipe com o outro e troca as pernas quando anda atacando: não precisa de quadros de volta.
Captura disponível (30 por segundo): Idle_Loop, Jog_Fwd_Loop, Sprint_Loop, Walk_Loop, Sword_Idle, Sword_Attack, Sword_Regular_A/B/C, Sword_Heavy_Combo, Sword_Dash, Sword_Block, Shield_Dash, Shield_OneShot, Idle_Shield_Loop, Melee_Hook, Punch_Cross, Punch_Jab, Spell_Simple_Enter/Idle_Loop/Shoot/Exit, OverhandThrow, Roll, Death01, Hit_Chest, NinjaJump_Start/Idle_Loop/Land, Jump_*, Crouch_*, Slide_*, Push_Loop, Sitting_Idle_Loop, Zombie_Scratch, Idle_Torch_Loop, Idle_Lantern_Loop, TreeChopping_Loop, Yes, Dance_Loop.

## Regras para quem modela um herói
1. A arte de cada skin é a guia: `/home/claude/dallarian/aventura/jogo/img/ui/<art>_corpo.png` (nomes em `dados.js`, `sp` ↔ `art`, na mesma ordem). Abra cada uma em tamanho cheio ANTES de modelar e copie silhueta, peças, cores e arma dela. Não copie personagem de outro jogo nem invente outra roupa.
2. Arquivos: `/home/claude/her6/<heroi>.py` (RACA, uma função por skin com o nome da skin, `SKINS`, `RACAS` se uma skin tiver corpo diferente) e `anim_<heroi>.py`. Peças que só você usa ficam no seu arquivo. NÃO altere os arquivos comuns (corpo, cabeca, roupa, anim, acao, heroi, leva, ve, her3.js, testa, thrakar): há outros modeladores trabalhando ao mesmo tempo. Se achar defeito neles, contorne no seu arquivo e relate.
3. Aproveite: rosto, cabelo e corpo são os mesmos em todas as skins do herói (função comum); skin nova = roupa e arma.
4. Estilo: liso, facetado, cor em blocos foscos, sem textura, sem contorno, nada borrado. Forma grande lida a 60 px de altura: exagere um pouco ombreira, arma, joia e cabelo; detalhe menor que 1 cm não aparece, não gaste triângulo. 12 a 24 mil triângulos.
5. Cabelo: blocos grandes sobre a calota, nunca espetos finos nem calota lisa com cara de touca: cubra com mechas largas que seguem o penteado da arte. Mulher: rosto delicado, busto sem exagero, roupa como na arte.
6. Ponta solta é defeito: peça tem de encostar na de baixo. Veja de frente, lado, costas e 3/4, parado, correndo, golpeando e montado (`sela`): pano não atravessa perna de modo visível, arma não atravessa o corpo, mão no cabo, escudo no braço, capa não entra nas pernas, cabelo não fura elmo nem capuz.
7. Animação com peso: corpo inteiro trabalha (quadril, tronco, pés), captura de movimento como base, antecipação curta, impacto no instante do jogo, arma apontando para a frente (-y) no acerto. Cada herói com jeito próprio de parar, correr e lutar. Cabeça levantada uns 9 graus (câmera de cima).
8. Abra TODA imagem de prova e compare com a arte, skin por skin, peça por peça, e refaça o que estiver pior. A régua é `/tmp/v_thrc.png`. `python3 testa.py <heroi>` tem de dar TUDO OK.
9. Máquina de 2 núcleos dividida: um comando por vez, nunca deixe processo em segundo plano. Provas em `/tmp/<heroi>_*.png` (as `/tmp/v_<skin>.png` já são suas). Não rode instala.sh, não mexa em mundo40, não faça commit nem publique.
10. Relatório curto: arquivos, triângulos por skin, caminho de uma folha com TODAS as skins lado a lado (3/4 de frente e de costas) e da folha de movimentos, testes, e com honestidade o que não ficou bom.

## Lições dos 4 primeiros (Thrakar, Dallarian, Kazhra, Lyandra)
- O motor agora interpola cada osso PRESO AO PAI (`junta.py` grava pai e junta no .p3; `Acao.grava` já chama). 30 quadros por segundo bastam; use 60 só se um golpe girar mais de 90 graus em 1/30 s.
- **Corrida com a arma do jeito certo (o dono cobra):** martelo ou arma de duas mãos curta = as duas mãos no cabo, uma perto da cabeça e outra na ponta; espadão = apoiado no ombro com uma mão só; cajado = uma mão no meio do cabo, quase na horizontal ao lado do corpo, ou as duas na diagonal; arco = na mão esquerda ao lado do corpo. A outra mão balança. Use a captura `Jog_Fwd_Loop`.
- `roupa.volta` no pescoço: o raio escapa pelo braço em T e a gola vira barra até o ombro; limite o raio (ver `colar()` em lyandra_base.py).
- Saia: sem forro (o motor desenha os dois lados; o forro fura o pano). Saia comprida: pesos que acompanham a canela (ver `_pesos_longa` em lyandra_base.py / lyandra.py e a versão de dallarian.py), senão a perna fura na corrida.
- `ombreira`: inc -12 e peso .62/.38 (lyandra) ou osso próprio `asa_l/asa_r` com `ombros()` (thrakar): assim não empina nem mostra o avesso quando o braço desce.
- `g.sombra`: afaste arma e escudo antes de sombrear (classe `GL` em lyandra_base.py), senão escurecem as pernas.
- `Rig.mao` muitas vezes seguidas acumula erro: reortogonalize (`limpa()` em anim_dallarian.py).
- Cabelo: modelos bons = Dallarian (ondas em blocos), Kazhra (rabo de cavalo), Thrakar (mechas puxadas).
- Pelo de manto: mechas de tamanhos e ângulos variados, em 2 ou 3 tons; fileiras iguais parecem escama.

## Situação (1/jan/2027): os 12 heróis prontos, 92 skins
- `prontos.txt` = heróis liberados para o jogo; `instala.sh` só leva esses.
- `junta.py` (roda dentro do instala.sh) grava no .p3 a junta e o pai de cada osso; o her3.js interpola cada osso preso ao pai, então 30 quadros por segundo bastam.
- `solta.py [skins]` acha peça presa ao osso errado. `heroi.py` já prega na barra do pano o aplique solto (`prega`) e dá um pouco de luz própria à pele (`CLARA`), senão o cabelo sombreia o rosto na câmera do jogo.
- Erro que já aconteceu: mexer em `g.W[-3:]` contando com 3 peças; guarde `n0=len(g.W)` antes e use a partir dele.
- Gere a animação (`anim_<heroi>.py`) antes da prova do `heroi.py` quando o herói ainda não tem .p3.
- Espadão do Thrakar: corre com uma mão, lâmina apoiada no ombro. Martelo do Dallarian: corre com as duas mãos, uma na haste e outra perto da ponta do cabo. (pedido do dono)

## Feras, totens e invocações (fera.py)
Mesmo motor dos heróis, esqueleto livre (até 60 ossos). `fera.py` explica `malha`, `poses`, `testa` e `folha`. Frente = -y, metros, pé no chão z=0, meio do corpo em x=0,y=0. Um arquivo de poses por espécie; uma malha por skin (mesmo esqueleto). Corpos prontos de alta qualidade para partir deles: `/home/claude/mont6` (felino6 tigre, urso6, canino6 lobo, cervo6; passada, pelo em mechas, cabeça, patas) e `/home/claude/mobs5`. Copie para o seu arquivo; nunca altere os originais nem os comuns do her6. Quando a pose de um osso do mont6 vier em outro formato, converta para a matriz de pele 4x4.
Nada de sela, arreio ou cilha: são feras, não montarias. Animação com peso de bicho de verdade: antecipação, impacto, coluna que dobra, cauda com atraso.

## Efeitos lisos e feras dentro do jogo (jan/2027)
- `mundo40/efl.js`: efeitos das magias dos 10 heróis fora Dallarian/Lyandra (esses no `lp.js`), um bloco por herói com `chao()` e `ar()`. Peças prontas: dardo, cauda, chama, orbe, espigao, folha, estouro, circulo, caveira, sol, garras, nuvem, fita. O rastro de arma (`EFL.rastro`) passa por uma curva pelos quadros do golpe; sem ela sai com quinas.
- `mundo40/feras3.js`: formas do Fenric, totem/lobos da Kazhra, cervo/planta da Lunara, elemental da Sylveth. Invocações usam quadros guardados (72, giro de 15 em 15 graus): cada desenho 3D extra por quadro custa caro no celular. A forma do Fenric é desenhada na hora.
- Cor das skins conquistadas: `COR_SK` no `corskin.js`. Facetas grandes pedem cor mais clara que efeito de pixel.
- Testes: `fxt.py classe roupa mapa [forma]` (todas as magias), `asas.py` (asas nas 8 direções), `lento.py classe roupa` (ms por quadro).
