"""Paladino com a mesma passada curta do arqueiro e do mesmo tamanho dos outros heróis:
aumenta 15% cada quadro (a partir de ref_ui/pal_antigo) e refaz o andar = corpo parado balançando + só a pontinha da bota de trás."""
import sys, numpy as np
from PIL import Image
sys.path.insert(0, 'gpt'); import pes
C = 128; K = 0.88
def escala(sheet):
    W, H = sheet.size; out = Image.new('RGBA', (W, H))
    for y in range(0, H, C):
        for x in range(0, W, C):
            c = sheet.crop((x, y, x + C, y + C)); s = int(round(C * K))
            if K >= 1: c = c.resize((s, s), Image.NEAREST); o = (s - C) // 2; out.alpha_composite(c.crop((o, o, o + C, o + C)), (x, y))
            else:   # menor: reduz com média (BOX) e volta a ter pixels firmes
                sys.path.insert(0, 'gpt'); import build
                sm = build.shrink(c, K); out.alpha_composite(sm, (x + (C - sm.width) // 2, y + (C - sm.height) // 2))
    return out
idle = escala(Image.open('ref_ui/pal_antigo/paladino_idle.png').convert('RGBA'))
atk = escala(Image.open('ref_ui/pal_antigo/paladino_attack.png').convert('RGBA'))
corpo = [idle.crop((0, r * C, C, r * C + C)) for r in range(4)]
legs = pes.fazer(corpo, C, lat=5, frente=-4, tras=-4, so_tras=True, cal=(40, 44, 96), bot=(96, 70, 44))
walk = Image.new('RGBA', (C * 12, C * 4))
for r in range(4):
    for f in range(12):
        c = Image.new('RGBA', (C, C)); c.alpha_composite(legs(r, f)); bob = -1 if f % 4 in (1, 2) else 0
        c.alpha_composite(corpo[r], (0, bob)); walk.alpha_composite(c, (f * C, r * C))
idle.save('dist/img/paladino_idle.png', optimize=True); walk.save('dist/img/paladino_walk.png', optimize=True); atk.save('dist/img/paladino_attack.png', optimize=True)
print('ok')
