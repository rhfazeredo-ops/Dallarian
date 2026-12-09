# Pequena Aventura

Mini World of Warcraft de celular em pixel art, câmera de cima (90°). Herói: Dallarian, o paladino.

- **Jogar no Android:** instale o APK de https://github.com/rhfazeredo-ops/Dallarian/releases/download/apk-aventura/aventura.apk
  (uma vez só — depois o jogo se atualiza sozinho pelo Supabase ao abrir).
- `jogo/` — o jogo (HTML5 canvas): `index.html`, `front.js` (telas de início/heróis), `game.js` (motor), `data*.js` (itens, missões,
  facções, histórias), `img/world/<região>/<x>_<y>.png` (mapas em blocos de 2048 px) e `music/`.
- `apk/` — lançador Capacitor. Ao abrir confere `versao.json` no bucket público `aventura` do Supabase
  (projeto `vopbcslkjwumphjqmlbl`); se mudou, baixa o jogo novo. Sem internet abre a cópia que vem dentro do APK.
- Publicação automática: envio ao `main` que mexe em `aventura/jogo` → workflow `aventura-jogo.yml` chama a edge function
  `publicar-aventura`, que copia só os arquivos que mudaram (em lotes) e grava `versao.json`.
  Mexeu em `aventura/apk` → workflow `aventura-apk.yml` gera o APK novo no release `apk-aventura`.
- `sincronizar.sh` copia a pasta de trabalho do jogo para `aventura/jogo`.
- Teste rápido de eventos dinâmicos: abrir com `?ev=1` (o primeiro evento aparece em 2 s).

## Cidades desenhadas do zero (dez/2026)
- Vila de Aldren e Valsanthar são desenhadas POR CÓDIGO em pixel art (`ferramentas/pixelart.py` + `pixelcity.py`), sem nenhuma imagem pronta:
  a planta do dono (`ref/`) só dá o traçado (onde fica rua, canal, casa, árvore, muralha); o visual é do jogo.
- Resolução nativa = metade (1 pixel = 2 unidades), ampliada 2x sem suavizar. Telhados de quatro águas para qualquer formato
  (águas pela distância à borda, espigões dourados), torres cônicas, copas com volume, paralelepípedo voronoi, água com ondas, meio-fio.
- Camadas: base (chão + coisas baixas) e topo `img/world/<cidade>_top/` (telhados, copas, torres, toldos, lampiões) por cima do herói.
- NPCs: só os sprites novos do dono (humanos de função e povo, elfos, soldados); NPCs sem sprite próprio usam um novo por `ALIAS` em `npcs_build.py`.
