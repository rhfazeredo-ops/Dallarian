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

## Cidades em camadas (dez/2026)
- A Vila de Aldren é criada do zero por `ferramentas/montar2.py`: a planta do dono (`ref/`) só diz ONDE fica cada coisa; nada dela vai para o jogo.
- Camada 0 = chão (texturas do dono + meio-fio, borda de canal e cercas desenhados); camada 1 = coisas baixas (muralha, fonte, arbustos, mesas,
  lápides, caixotes) que ficam embaixo do herói; camada 2 = coisas altas (telhados, copas, torres, toldos, lampiões, bandeiras) em
  `img/world/vila_top/`, desenhadas por cima do herói (quem está embaixo aparece em silhueta).
- Colisão: casas pelo miolo (entra sob o beiral), árvores pelo tronco, arbustos e itens inteiros, muralha e água inteiras.
- `arte/cidade_humana/cena_vila.json` lista cada peça colocada (peça, posição, tamanho, giro, camada) — base para um editor de mapa.
