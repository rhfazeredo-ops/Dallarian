cd /home/claude/gente
while read o c; do echo "$o|$c"; done < /tmp/fila.txt | xargs -P2 -d '\n' -I{} sh -c 'o=$(echo "{}"|cut -d"|" -f1); c=$(echo "{}"|cut -d"|" -f2); [ -f $o.png ] || python3 $c > /tmp/i_$o.log 2>&1'
touch /tmp/fila_ok
