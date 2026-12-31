# bash n3/tudo.sh : todos os mapas da lista, 2 por vez, retoma de onde parou
cd /home/claude/mundo40; export EXTRAI=3 AM=4 DEN=1
cat > /tmp/um3.sh <<'U'
m=$1; [ -f n3/ped/$m.json ] && [ n3/ped/$m.json -nt modelos5.py ] && exit 0
bash n3/ext.sh $m > /dev/null; grep -a "^N3" /tmp/run/n3_$m.log || echo "FALHOU $m $(grep -a Error /tmp/run/n3_$m.log | tail -1)"
U
(echo floresta; echo lunaria; cat n3/mapas.txt) | xargs -P2 -I{} sh /tmp/um3.sh {}
touch /tmp/n3.ok
