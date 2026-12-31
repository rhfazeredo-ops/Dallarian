cd /home/claude/mobs5   # /tmp/f4.txt: nome|receita|quadros;... (sem quadros = todos)
um(){ IFS=';' read -ra P <<< "$1"; for a in "${P[@]}"; do IFS='|' read -r n c q <<< "$a"; ( [ -n "$q" ] && export SO=$q; case $n in ch_urgoth*) export MAIS=90 KR=2.2;; mt_*|manticora|grifo|hipogrifo) export SEMPERNA=1 FRE=-.24 KR=2.5;; esac; bash uma.sh $n $c ); echo "$n $(date +%T)"; done; }
export -f um; xargs -P2 -d '\n' -a /tmp/f4.txt -I{} bash -c 'um "{}"'; touch /tmp/rm.ok
