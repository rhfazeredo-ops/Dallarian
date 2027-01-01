# Ícones em 3D (jan/2027)
Pedido do dono: ícones com a arte do Albion (low poly liso, metal grosso, luz quente) e UX misturando WoW (molduras de ouro, joias, cores de raridade) com Zelda (tela limpa).
- `estudio.js`: luz, materiais (`M`) e peças (`K`). Cada ícone é uma função `IC.nome=()=>grupo` num arquivo `ic_<grupo>.js`; a foto soma 36 luzes para sombra macia.
- `python3 foto.py <grupo> [nomes]` -> `out/<nome>.png` e folha `/tmp/ic_<grupo>.png`. Antes: `npm i three` na pasta de trabalho `/home/claude/icones`.
- `python3 leva.py` leva tudo ao jogo: `img/ic/*.webp`, botões redondos `img/tela/hud_*.png`, brasões, moedas e a lista `mundo40/ic3.js`.
- Trocar um ícone antigo: dar ao novo o nome `<folha>_<posição>` (ex.: `hab2_18` = poção de vida). O `ic3E` usa o novo sozinho; o que ainda não tem novo continua na folha antiga.
- Cuidado: couro e fundos precisam ser claros, senão o ícone some nos botões de 44 px.
- Feito: HUD, menu, brasões, moedas, poções (30). Falta: habilidades, talentos, itens, comidas, artefatos, materiais.
