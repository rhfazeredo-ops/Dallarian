cd /home/claude/mobs5
um(){ n=${1%%|*}; s=$(date +%s); bash uma.sh $n ${1#*|}; echo "$n $(( $(date +%s)-s ))s"; }
export -f um
( python3 -c "
import json;s=open('/home/claude/mundo40/cores.js').read();C,_=json.JSONDecoder().raw_decode(s[s.index('CEL=')+4:])
for t in 'bandido bandida bruto arqueiro feiticeiro cultista cavaleiro capitao esqueleto mumia espantalho kobold draconato lobisomem rei rainha'.split():
  [print('B '+n) for n in(t,t+'_g') if n in C]"; cat fila.txt ) | xargs -P2 -d '\n' -I{} bash -c 'a="{}"; if [ "${a%% *}" = B ]; then AM=12 QUEM=${a#B } python3 bando5.py 2>&1 | grep "^OK\|Error"; else um "$a"; fi'
touch /tmp/fila.ok
