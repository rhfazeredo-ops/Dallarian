"""Move monstros e coletas que nascem em lugar sem acesso para o ponto livre alcançável mais perto."""
import json, sys, numpy as np
from scipy import ndimage
sys.argv = ['x', 'dist/data/world.json']
exec(open('audit/colisao.py').read().split('rel = {}')[0])
for f in ('px/world/world.json', 'dist/data/world.json'):
    w2 = json.load(open(f)); n = 0
    for rid, R in w2['regions'].items():
        if R.get('plan'): continue
        b = grid(R); free = ~b; lab, _ = ndimage.label(free); ok = set()
        for (x, y) in entradas(R, rid):
            i, j = int(y // G), int(x // G); sub = lab[max(0, i - 6):i + 7, max(0, j - 6):j + 7]; ok |= set(np.unique(sub[sub > 0]).tolist())
        alc = np.isin(lab, list(ok)); dist, (ii, jj) = ndimage.distance_transform_edt(~alc, return_indices=True)
        for lst in (R.get('spawns', []), R.get('nodes', [])):
            for s in lst:
                if s.get('boss'): continue
                i, j = int(s['y'] // G), int(s['x'] // G)
                if not perto(free, lab, s['x'], s['y'], 30, list(ok)): s['x'], s['y'] = int(jj[i, j] * G + G / 2), int(ii[i, j] * G + G / 2); n += 1
    json.dump(w2, open(f, 'w')); print(f, 'movidos', n)
