# Personagem 3D a partir da folha do dono (30/dez/2026, teste, ainda fora do jogo)
Trabalho em `/home/claude/corpo50`. Malha e deformações: dados CC0 do MakeHuman (repositório oficial `makehumancommunity/mpfb2`, em `/home/claude/fora`, só os dados; o programa deles não roda). Movimentos: `biblioteca/animacoes-humanoides` (CC0).
1. `recorta.py <folha>`: separa as 4 vistas (frente, esquerda, costas, direita).
2. `ajusta.py <nome>_m`: juntas lidas no desenho (`JU`, altura = 700) e malha esticada fatia por fatia até casar com a silhueta de frente e de lado.
3. `pinta.py`: cor por vértice projetada das 4 vistas. `move.py`: leva os movimentos UAL ao nosso esqueleto (mesmos nomes de osso).
4. `dall.py`: Dallarian base = corpo + peças (cabelo, cachecol, saia, cinto, botas, ombreiras, joelheiras, bolsa, martelo). `prova_dall.py`: imagens de prova.
- `camera()` zera o tamanho da foto: acertar `resolution_x/y` depois.
- Coxa debaixo da saia: não ajustar pela silhueta (`hem`), senão infla. Cocuruto: amostrar a vista de costas, é o que a câmera de 40° mais mostra.
- As folhas do dono NÃO vão para o repositório (público).
- `alinha.py`: sobrepõe o contorno do desenho ao modelo nas 4 vistas. Rodar SEMPRE antes de mostrar ao dono (ele percebeu peças desalinhadas).
- `porte()` em `dall.py`: porte heroico por osso (ombros, braços, mãos, botas), vale para corpo e roupa juntos.
- O dono escolheu o estilo **liso, tipo Albion** (30/dez/2026) e pediu para seguir no olho, sem gerar outra folha no ChatGPT.
