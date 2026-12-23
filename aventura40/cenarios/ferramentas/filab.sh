cd /home/claude/gente
while pgrep -f filaf.sh >/dev/null; do sleep 2; done
for n in taverneiro guarda elfo elfa orc orca mago dama nobre marujo guardaelfo guardaorc; do [ -f okn_$n ] || { python3 bando.py npc $n > n_$n.log 2>&1; [ -f $n.png ] && touch okn_$n; }; done
for n in bandido bandida esqueleto cultista bruto arqueiro kobold cavaleiro feiticeiro draconato mumia capitao lobisomem espantalho; do [ -f okm_$n ] || { python3 bando.py mob $n > m_$n.log 2>&1; [ -f $n.png ] && touch okm_$n; }; done
for n in rei rainha capitao feiticeiro cavaleiro draconato lobisomem bruto kobold espantalho esqueleto; do [ -f okg_$n ] || { python3 bando.py mob $n g > g_$n.log 2>&1; [ -f ${n}_g.png ] && touch okg_$n; }; done
echo F > fim_bando
