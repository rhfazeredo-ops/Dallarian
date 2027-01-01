cd /home/claude/mont6; while [ ! -f /tmp/fila3.ok ]; do sleep 5; done
(python3 todasa6.py ave > /tmp/f_ave.log 2>&1; python3 todasa6.py vassoura vassoura_noite vassoura_asa > /tmp/f_vas2.log 2>&1)& (python3 todasa6.py vassoura vassoura_palha vassoura_mata > /tmp/f_vas1.log 2>&1; python3 todasa6.py aranha > /tmp/f_ara.log 2>&1)& wait; touch /tmp/fila4.ok
