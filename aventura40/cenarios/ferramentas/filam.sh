cd /home/claude/gente; ls montaria.py >/dev/null
printf '%s\n' cavalo tigre lobog raposag ave grifo hipogrifo manticora grifo_v hipogrifo_v manticora_v | xargs -P2 -I{} sh -c 'python3 montaria.py {} > /tmp/lm_{} 2>&1 && touch okm3_{}'
