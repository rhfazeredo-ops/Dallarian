"""Revisa as colisões de todas as regiões: o que fica preso ou inalcançável a pé a partir das entradas."""
import json, base64, sys, numpy as np
from scipy import ndimage
w = json.load(open(sys.argv[1] if len(sys.argv) > 1 else '/home/claude/pal/dist/data/world.json'))
G = 8; RP = 10
def dec(M): return np.unpackbits(np.frombuffer(base64.b64decode(M['data']), np.uint8))[:M['w'] * M['h']].reshape(M['h'], M['w']).astype(bool)
def grid(R):
    W, H = R['w'], R['h']; gw, gh = W // G + 1, H // G + 1
    yy, xx = (np.mgrid[0:gh, 0:gw] + .5) * G
    b = np.zeros((gh, gw), bool)
    if R.get('mask'):
        M = dec(R['mask']); C = R['mask']['cell']
        mi = np.clip((yy // C).astype(int), 0, M.shape[0] - 1), np.clip((xx // C).astype(int), 0, M.shape[1] - 1)
        mb = M[mi]; b |= ndimage.binary_dilation(mb, iterations=max(1, RP // G))
    for c in R['cols']:
        if c[0] == 'r':
            big = c[3] < 200 and c[4] < 200; x0 = c[1] - (12 if big else 0) - RP; y0 = c[2] - (24 if big else 0) - RP; x1 = c[1] + c[3] + (12 if big else 0) + RP; y1 = c[2] + c[4] + RP
            b[max(0, int(y0 // G)):int(y1 // G) + 1, max(0, int(x0 // G)):int(x1 // G) + 1] = True
        else:
            x, y, r = c; rr = r + RP; i0, i1 = max(0, int((y - rr) // G)), int((y + rr) // G) + 1; j0, j1 = max(0, int((x - rr) // G)), int((x + rr) // G) + 1
            sub = (xx[i0:i1, j0:j1] - x) ** 2 + (yy[i0:i1, j0:j1] - y) ** 2 < rr * rr; b[i0:i1, j0:j1] |= sub
    b[:, :1] = b[:, -1:] = True; b[:1, :] = b[-1:, :] = True
    return b
def entradas(R, rid):
    W, H = R['w'], R['h']; pts = []
    for ex in R['exits']:
        s = ex['side']; pts.append({'W': (26, H / 2), 'E': (W - 26, H / 2), 'N': (W / 2, 26), 'S': (W / 2, H - 26)}[s])
    if R.get('statue'): pts.append(tuple(R['statue']))
    return pts
def perto(free, lab, x, y, rad, ok):
    i, j = int(y // G), int(x // G); k = int(rad // G) + 1
    sub = lab[max(0, i - k):i + k + 1, max(0, j - k):j + k + 1]
    return np.isin(sub, ok).any()
rel = {}
for rid, R in w['regions'].items():
    b = grid(R); free = ~b; lab, n = ndimage.label(free)
    ent = entradas(R, rid); ok = set()
    for (x, y) in ent:
        i, j = int(y // G), int(x // G); k = 6
        sub = lab[max(0, i - k):i + k + 1, max(0, j - k):j + k + 1]; ok |= set(np.unique(sub[sub > 0]).tolist())
    ok = list(ok); prob = []
    for (x, y), s in zip(ent, [e['side'] for e in R['exits']] + ['estátua']):
        if not perto(free, lab, x, y, 20, ok): prob.append(f'entrada {s} bloqueada')
    for nd in R.get('npcs', []):
        if not perto(free, lab, nd['x'], nd['y'], 44, ok): prob.append(f"npc {nd['id']} inalcançável ({nd['x']},{nd['y']})")
        if nd.get('gryph'):
            gx, gy = nd['gryph']
            if not perto(free, lab, gx - 46, gy + 18, 20, ok): prob.append(f"pouso do grifo de {nd['id']} bloqueado")
    for nd in R.get('nodes', []):
        if not perto(free, lab, nd['x'], nd['y'], 30, ok): prob.append(f"coleta {nd['item']} inalcançável ({nd['x']},{nd['y']})")
    presos = sum(1 for s in R.get('spawns', []) if not perto(free, lab, s['x'], s['y'], 30, ok))
    if presos: prob.append(f'{presos} de {len(R.get("spawns", []))} monstros nascem em lugar sem acesso')
    area = free.sum(); alc = np.isin(lab, ok).sum()
    rel[rid] = prob
    print(rid, f'livre alcançável {alc / max(1, area):.0%}', '|', '; '.join(prob[:12]) + (f' ... (+{len(prob) - 12})' if len(prob) > 12 else ''))
json.dump(rel, open('/tmp/colisao.json', 'w'), ensure_ascii=False, indent=1)
