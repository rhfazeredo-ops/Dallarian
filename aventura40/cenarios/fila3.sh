cd /home/claude/mundo40
for m in trigais riacho desfiladeiro lago campos ribeira pradaria floresta lunaria folhaurea rakkgor amanhecer sahrim cidade porto garganta caldeira clareira_lua cervos vagalumes vigia_lunar bosque_dourado valsanthar outono savana salteadores cemiterio planicie oasis pantano charco costa praia ruinas bosque mata geleira picos cume passo_brasas cinzas orla_esmeralda selva mangue vidro recife fungos cristal abismo partidas trono ossos; do
 [ -f ok_$m ] && continue
 case $m in campos|ribeira) python3 $m.py > $m.log 2>&1;; cidade|porto|garganta|caldeira) LEVE=1 python3 $m.py > $m.log 2>&1;; *) python3 gera.py $m > $m.log 2>&1;; esac
 grep -q "^OK $m" $m.log && touch ok_$m
done; echo F > fim_mapas.log
