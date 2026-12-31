cd /home/claude/mobs5   # montarias e bichos de voo; FRE = corte do que passa na frente do cavaleiro
FRE=-.24 KR=2.5 xargs -P2 -d '\n' -a filam.txt -I{} bash -c 'a="{}"; bash uma.sh ${a%%|*} ${a#*|}; date +%T'
touch /tmp/fm.ok
