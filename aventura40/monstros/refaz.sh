cd /home/claude/mobs5; um(){ n=${1%%|*}; bash uma.sh $n ${1#*|}; }; export -f um
cat "$@" | xargs -P2 -d '\n' -I{} bash -c 'a="{}"; if [ "${a%% *}" = B ]; then AM=12 QUEM=${a#B } python3 bando5.py 2>&1 | grep "^OK\|Error"; else um "$a"; fi'
bash pacote.sh; touch /tmp/ref.ok
