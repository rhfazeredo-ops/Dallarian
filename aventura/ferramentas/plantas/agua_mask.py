"""Máscara de água (células de 16) para os mapas que não vieram do planta.py: lê a cor da imagem do mapa.
Grava R.water {cell,w,h,data,kind} no world.json (o jogo anima brilho, ondas e peixes nela)."""
import json, base64, numpy as np
from PIL import Image
Image.MAX_IMAGE_PIXELS = None
w = json.load(open('px/world/world.json'))
for rid, R in w['regions'].items():
    if 'water' in R and not R.get('_water_auto'): continue
    try: a = np.array(Image.open(f'px/world/{rid}.png').convert('RGB')).astype(int)
    except FileNotFoundError: continue
    r, g, b = a[..., 0], a[..., 1], a[..., 2]
    lava = rid in ('cinzas',)
    if rid in ('cristal', 'lunaria'): R.pop('water', None); continue
    m = ((r > 190) & (g > 50) & (g < 170) & (b < 70)) if lava else ((b > r + 28) & (g > r + 30) & (g > .55 * b) & (b > 80))
    gh, gw = R['h'] // 16, R['w'] // 16; m = m[:gh * 16, :gw * 16].reshape(gh, 16, gw, 16).mean((1, 3)) > .6
    if m.sum() < 4: R.pop('water', None); continue
    R['water'] = {'cell': 16, 'w': gw, 'h': gh, 'data': base64.b64encode(np.packbits(m.astype(np.uint8).ravel()).tobytes()).decode(), 'kind': 'lava' if lava else 'gelo' if rid == 'picos' else 'agua'}
    R['_water_auto'] = True; print(rid, int(m.sum()))
json.dump(w, open('px/world/world.json', 'w'))
