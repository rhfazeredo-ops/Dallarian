cd /home/claude/gente
f(){ [ -f okf_$1$2 ] || { python3 fera.py $1 $2 > f_$1$2.log 2>&1 && touch okf_$1$2; }; }
for n in cavalo grifo hipogrifo manticora ave tigre lobog grifo_v hipogrifo_v manticora_v lobo javali aranha lagarto caranguejo lodo escorpiao hiena besouro elemental espectro fungo raposa coelho cervo pantera draco planta golem yeti serpente enguia hidra naga olhao ovo; do f $n; done
for n in dragao lobo aranha golem elemental espectro naga serpente besouro planta escorpiao lodo olhao fungo yeti draco caranguejo pantera cervo hidra lagarto javali enguia; do f $n g; done
echo F > fim_feras
