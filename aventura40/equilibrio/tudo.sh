cd /home/claude/equil; N=${2:-3,8,14,20,30,40,50,60,70,80}
(timeout 590 python3 roda.py /tmp/a.json paladino,xama,druida,orc,arqueiro,paladina 8811 $N >/tmp/a.log 2>&1 & timeout 590 python3 roda.py /tmp/b.json arcano,sacerdotisa,maga,gelo,feral,bruxo 8812 $N >/tmp/b.log 2>&1; wait)
grep -v "None\|ERROS \[\]" /tmp/a.log /tmp/b.log; python3 -c "import json;a=json.load(open('/tmp/a.json'));a.update(json.load(open('/tmp/b.json')));json.dump(a,open('$1','w'))"
