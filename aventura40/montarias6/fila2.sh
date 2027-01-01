cd /home/claude/mont6; while [ ! -f /tmp/fila1.ok ]; do sleep 5; done
(python3 todasa6.py alado grifo hipogrifo manticora > /tmp/f_ala1.log 2>&1)& (python3 todasa6.py alado grifo_v hipogrifo_v manticora_v > /tmp/f_ala2.log 2>&1)& wait; touch /tmp/fila2.ok
