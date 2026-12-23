cd /home/claude/mundo40; [ -f okdg_minas ] || bash filad.sh minas
cd /home/claude/gente; rm -f okc_*
for k in grosk aracna najtess morvane ignaroth inverno sahrek mare esporo guardia vorgath tirano nyxaros maelor syrith ignarok; do echo $k; done | xargs -P2 -I{} sh -c 'python3 chefes.py {} > /tmp/lc_{} 2>&1 && touch okc_{}'
