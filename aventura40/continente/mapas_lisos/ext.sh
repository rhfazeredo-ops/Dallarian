# receita de um mapa com EXTRAI ligado: bash n3/ext.sh <mapa>
cd /home/claude/mundo40; m=$1; export LEVE=1 SAIDA=big/ EXTRAI=${EXTRAI:-1}
if [ $m != cidade ] && [ -f oka_$m ]; then A=1; case $m in porto|amanhecer|ultima_chama) A=sul;; esac; export ANEL=$A ANEL_N=$m; else export S4=1; fi
case $m in ribeira) TAM=2160x1458 CENTRO=.75 RAIO=.27 python3 ribeira.py;; campos|cidade|porto|garganta|caldeira) python3 $m.py;; *) python3 gera.py $m;; esac > /tmp/run/n3_$m.log 2>&1; tail -1 /tmp/run/n3_$m.log
