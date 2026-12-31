# onda "mensagem": confere, monta a pasta do jogo, abre como se fosse o aplicativo e só então publica
cd /home/claude/mundo40; set -eo pipefail
python3 fechag.py | tail -6; node confere.cjs | grep "problemas 0"; for f in *.js; do node --check $f || exit 1; done
bash publica.sh > /tmp/pb.log 2>&1 || { tail -5 /tmp/pb.log; exit 1; }
tail -1 /tmp/pb.log
# trava: 5 heróis/mapas têm de abrir no modo aplicativo sem erro nenhum (31/dez: uma folha sem crossOrigin travou a entrada no celular)
N=$(timeout 300 python3 /home/claude/dallarian/aventura40/cenarios/ferramentas/testa_apk.py 2>/dev/null | tee /tmp/apk.log | grep -c "False.*\] \[\]$" || true)
[ "$N" = 5 ] || { echo "NÃO PUBLICADO: o aplicativo não abriu ($N de 5)"; cat /tmp/apk.log; exit 1; }
bash /home/claude/pub.sh "$1" 2>&1 | tail -2
