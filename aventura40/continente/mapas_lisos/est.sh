cd /home/claude/mundo40; export EXTRAI=2 AM=5 DEN=1 NV=9 SO='*'; python3 estatuas.py > /tmp/run/n3_est.log 2>&1; grep -a "Error\|pecas" /tmp/run/n3_est.log
