# Grava a capital (saída do capital.py em /tmp/capital.json) na região 'vila' do world.json e corta os tiles.
import json, shutil, os, sys
from PIL import Image
c = json.load(open('/tmp/capital.json'))
for f in ('../px/world/world.json',):
    w = json.load(open(f)); R = w['regions']['vila']
    for k in ('mask', 'top', 'road', 'water', 'labels', 'statue', 'w', 'h', 'vida'): R[k] = c[k]
    R.pop('_water_auto', None); R['cols'] = []; R['name'] = 'Cidade Real de Aldren'; R['capital'] = True; R['plan'] = True; R['ext'] = 'webp'; R['flat'] = True
    npcs = []
    for e in c['npcs']:
        d = {'id': e[0], 'x': int(e[1]), 'y': int(e[2])}
        if len(e) > 3: d.update(e[3])
        npcs.append(d)
    R['npcs'] = npcs
    json.dump(w, open(f, 'w'))
shutil.copy('../px/world/world.json', '../dist/data/world.json')
T = 2048
import numpy as np
im = Image.open('../px/world/vila.png').convert('RGB'); tp = Image.open('../px/world/vila_top.png').convert('RGBA')
full = im.convert('RGBA'); full.alpha_composite(tp); full = full.convert('RGB')
ab = np.array(im); ab[np.array(tp)[..., 3] > 0] = (40, 60, 30); im = Image.fromarray(ab)   # o que fica embaixo dos telhados nunca aparece: cor lisa (arquivo menor)
d = '../dist/img/world/vila'; shutil.rmtree(d, ignore_errors=True); os.makedirs(d)
for ty in range((im.height + T - 1) // T):
    for tx in range((im.width + T - 1) // T):
        im.crop((tx * T, ty * T, min(im.width, tx * T + T), min(im.height, ty * T + T))).save(f'{d}/{tx}_{ty}.webp', quality=72, method=5)
full.resize((im.width // 8, im.height // 8), Image.BOX).quantize(96, method=Image.Quantize.MEDIANCUT).save('../dist/img/world/mini/vila.png', optimize=True)
t = Image.open('../px/world/vila_top.png').convert('RGBA'); d = '../dist/img/world/vila_top'; shutil.rmtree(d, ignore_errors=True); os.makedirs(d)
for ty in range((t.height + T - 1) // T):
    for tx in range((t.width + T - 1) // T):
        p = t.crop((tx * T, ty * T, min(t.width, tx * T + T), min(t.height, ty * T + T)))
        if p.getbbox(): p.save(f'{d}/{tx}_{ty}.webp', quality=72, alpha_quality=85, method=5)
print('ok', len(npcs), sum(os.path.getsize(f'../dist/img/world/vila/{x}') for x in os.listdir('../dist/img/world/vila')) / 1e6, 'MB')
