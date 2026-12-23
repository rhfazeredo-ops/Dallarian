h=$1; for s in folha hab sela; do [ -e ok_${h}_$s ] || { HEROI=$h python3 $s.py > /tmp/l_${h}_$s 2>&1 && grep -q "^OK" /tmp/l_${h}_$s && touch ok_${h}_$s; }; done
