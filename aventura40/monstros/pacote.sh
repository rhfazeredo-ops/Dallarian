cd /home/claude/mobs5   # junta tudo que ainda não foi juntado (duas de cada vez) e escreve a tabela
python3 - > /tmp/jt.txt <<'P'
import os
for f in sorted(os.listdir('q')):
    if f.endswith('_i') or not os.path.exists(f'q/{f}/40_m.png'): continue
    t=f't/{f}.json'
    if not os.path.exists(t) or os.path.getmtime(t)<max(os.path.getmtime(f'q/{x}') for x in(f,f+'_i') if os.path.exists(f'q/{x}')): print(f)
P
xargs -P2 -n3 python3 junta5.py < /tmp/jt.txt; python3 junta5.py tabela
