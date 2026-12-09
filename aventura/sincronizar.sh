#!/usr/bin/env bash
# Copia a Pequena Aventura da pasta de trabalho (dist) para aventura/jogo, que é o que vai para o Supabase e para o APK.
set -euo pipefail
ORIGEM="${1:-/home/claude/pal/dist}"
DESTINO="$(cd "$(dirname "$0")" && pwd)/jogo"
rm -rf "$DESTINO" && cp -r "$ORIGEM" "$DESTINO"
echo "Pequena Aventura sincronizada em $DESTINO: $(find "$DESTINO" -type f | wc -l) arquivos, $(du -sh "$DESTINO" | cut -f1)"
