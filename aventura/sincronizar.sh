#!/usr/bin/env bash
# Copia a Pequena Aventura da pasta de trabalho (dist) para aventura/jogo, que é o que vai para o Supabase e para o APK.
set -euo pipefail
echo 'APOSENTADO: use aventura40/cenarios/publica.sh'; exit 1
ORIGEM="${1:-/home/claude/pal/dist}"
DESTINO="$(cd "$(dirname "$0")" && pwd)/jogo"
rm -rf "$DESTINO" && cp -r "$ORIGEM" "$DESTINO"
M40="$(cd "$(dirname "$0")/.." && pwd)/aventura40/cenarios"   # mundo novo 2.5D entra no app em jogo/mundo40
mkdir -p "$DESTINO/mundo40" && cp "$M40"/*.{html,js,json,png} "$DESTINO/mundo40/"
echo "Pequena Aventura sincronizada em $DESTINO: $(find "$DESTINO" -type f | wc -l) arquivos, $(du -sh "$DESTINO" | cut -f1)"
