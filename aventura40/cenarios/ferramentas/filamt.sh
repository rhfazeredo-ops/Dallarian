cd /home/claude/gente; python3 - <<'P' | xargs -P2 -I{} sh -c '[ -f mts/{}.json ] || python3 montarias.py {} > /tmp/lt_{} 2>&1'
import re; s=open('montarias.py').read(); s=s[s.index('VAR=dict('):s.index('ESP,CV=')]
print('\n'.join(re.findall(r"^ (\w+)=v_\(",s,re.M)))
P
touch /tmp/run/mts
