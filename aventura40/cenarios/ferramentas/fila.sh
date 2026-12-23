cd /home/claude/mundo40
for q in casa taverna capela; do python3 dentro.py $q > i_$q.log 2>&1; done
python3 campos.py > campos.log 2>&1; python3 ribeira.py > ribeira.log 2>&1; echo F > fim.log
