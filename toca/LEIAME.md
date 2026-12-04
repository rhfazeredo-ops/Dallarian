# TOCA

- `jogo/` — o jogo (página única com Three.js + `art/`, e `rede.js` se existir). Atualize com `toca/sincronizar.sh`
  (copia de /home/claude/toca e troca o Three.js do CDN pela cópia local). Enviou ao `main`: o workflow
  "TOCA no Supabase" chama a função `publicar-toca`, que copia esta pasta para o bucket público `toca` e grava `versao.json`.
- `apk/` — lançador Android (Capacitor, `com.rhfazeredo.toca`, sempre deitado). Ao abrir, confere o `versao.json`
  no Supabase, baixa o `index.html` novo (arte e scripts vêm direto do bucket) e roda. Sem internet, abre a cópia
  que veio dentro do APK. Ícone em `apk/recursos/` (gerado por `gerar_icone.py`).
  APK: https://github.com/rhfazeredo-ops/Dallarian/releases/download/apk-toca/toca.apk
- Só precisa instalar APK novo quando mudar `apk/` (ícone, nome, permissões, lançador).
