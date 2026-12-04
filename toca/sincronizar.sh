#!/usr/bin/env bash
# Copia o jogo TOCA da pasta de trabalho (/home/claude/toca) para toca/jogo, que é o que vai para o Supabase.
# Troca o Three.js do CDN pela cópia local (three.min.js): assim o APK funciona sem internet
# e a versão online carrega o Three.js direto do bucket "toca".
set -euo pipefail
ORIGEM="${1:-/home/claude/toca}"
DESTINO="$(cd "$(dirname "$0")" && pwd)/jogo"
mkdir -p "$DESTINO"
cp "$ORIGEM/index.html" "$DESTINO/index.html"
cp "$ORIGEM/three.min.js" "$DESTINO/three.min.js"
[ -f "$ORIGEM/rede.js" ] && cp "$ORIGEM/rede.js" "$DESTINO/rede.js" || rm -f "$DESTINO/rede.js"
if [ -d "$ORIGEM/lib" ]; then
  rm -rf "$DESTINO/lib" && cp -r "$ORIGEM/lib" "$DESTINO/lib"
fi
if [ -d "$ORIGEM/art" ]; then
  rm -rf "$DESTINO/art" && cp -r "$ORIGEM/art" "$DESTINO/art"
fi
sed -i -E 's#<script src="https://[^"]*/three(\.min)?\.js"></script>#<script src="three.min.js"></script>#' "$DESTINO/index.html"
echo "TOCA sincronizado em $DESTINO:"; (cd "$DESTINO" && find . -type f | sort | head -50)
