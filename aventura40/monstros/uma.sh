# uma.sh nome comando...  (SO, KR, AM no ambiente; T5=idle para o parado)
n=$1; shift; cd /home/claude/mobs5/src; SAI=/home/claude/mobs5/${RAIZ:-q}/$n PYTHONPATH=/home/claude/mobs5 timeout 900 python3 "$@" > /tmp/l_$n.log 2>&1; tail -1 /tmp/l_$n.log | cut -c1-200
