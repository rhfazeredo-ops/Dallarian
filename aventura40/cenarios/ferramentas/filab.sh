cd /home/claude/gente
for n in taverneiro guarda elfo elfa orc orca mago dama nobre marujo guardaelfo guardaorc; do [ -f okn2_$n ] || { python3 bando.py npc $n > n_$n.log 2>&1; [ -f $n.png ] && touch okn2_$n; }; done
for n in bandido bandida esqueleto cultista bruto arqueiro kobold cavaleiro feiticeiro draconato mumia capitao lobisomem espantalho; do [ -f okm2_$n ] || { python3 bando.py mob $n > m_$n.log 2>&1; [ -f $n.png ] && touch okm2_$n; }; done
for n in rei rainha capitao feiticeiro cavaleiro draconato lobisomem bruto kobold espantalho esqueleto; do [ -f okg2_$n ] || { python3 bando.py mob $n g > g_$n.log 2>&1; [ -f ${n}_g.png ] && touch okg2_$n; }; done
echo F > fim_bando
