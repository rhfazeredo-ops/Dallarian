# poe.sh chave chave ...: leva as fotos novas (mont6/q) para o jogo; guarda as antigas em mobs5/velho_mt
cd /home/claude/mobs5; mkdir -p velho_mt/q; N=()
for k in "$@"; do n=$k; [ -d /home/claude/mont6/q/$n ] || { echo falta $n; continue; }; [ $(ls /home/claude/mont6/q/$n/*_m.png | wc -l) = $(ls q/$n/*_m.png | wc -l) ] || { echo incompleta $n; continue; }
  [ -d velho_mt/q/$n ] && { mkdir -p velho_mt/lixo; mv q/$n velho_mt/lixo/$n.$(date +%s); } || mv q/$n velho_mt/q/; cp -r /home/claude/mont6/q/$n q/; N+=($n); done
printf '%s\n' "${N[@]}" | xargs -P2 -n3 python3 junta5.py; python3 junta5.py tabela
