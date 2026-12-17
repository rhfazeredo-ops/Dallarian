"""Redesenha os mapas selvagens antigos de Aldren com o desenhador novo (planta.py), mantendo saídas, monstros (tipos, chefes,
elites), recursos e NPCs: cada coisa que cair em lugar bloqueado vai para a célula livre mais perto; NPCs e chefes ganham clareira.
Depois disso o estradas.py NÃO deve mais ser usado para estes mapas (ele refaria a arte antiga)."""
import sys, json, math, numpy as np
sys.path.insert(0, '.')
import gerar, planta
from novos_mapas import unpack
from scipy import ndimage
TIPO = {'picos': ('neve', 'neve'), 'floresta': ('cervos', 'floresta'), 'bosque': ('sombrio', 'sombrio'), 'cinzas': ('cinza', 'cinza'),
        'pantano': ('charco', 'charco'), 'pradaria': ('campo', 'campo'), 'savana': ('savana', 'savana'), 'ruinas': ('ruinas', 'campo'),
        'desfiladeiro': ('desfiladeiro', 'seco'), 'costa': ('praia', 'praia'),
        'selva': ('cervos', 'floresta'), 'caldeira': ('cinza', 'cinza'),
        # antigas Terras de Além-Mar (refazer_alem.py, dez/2026)
        'mangue': ('charco', 'charco'), 'fungos': ('cervos', 'sombrio'), 'cristal': ('sombrio', 'neve'), 'recife': ('lago', 'praia'),
        'partidas': ('desfiladeiro', 'canion'), 'outono': ('outono', 'outono'), 'vidro': ('savana', 'seco'), 'ossos': ('ruinas', 'seco'),
        'abismo': ('sombrio', 'cinza'), 'trono': ('ruinas', 'canion'), 'cemiterio': ('charco', 'sombrio'),
        'orla_esmeralda': ('cervos', 'floresta'), 'cervos': ('cervos', 'floresta')}   # ganharam saída para a Lunária nova (lunaria_nova.py)   # selva/caldeira: refeitos ao juntar os continentes (dez/2026)
w = json.load(open('../px/world/world.json'))
for rid in (sys.argv[1:] or TIPO):
    R = w['regions'][rid]; tipo, bio = TIPO[rid]; seed = sum(map(ord, rid)) + 7
    pts = [(n['x'], n['y']) for n in R['npcs']] + [tuple(n['gryph']) for n in R['npcs'] if n.get('gryph')] + [(s['x'], s['y']) for s in R['spawns'] if s.get('boss') or s.get('rare')]
    L, ex = gerar.gerar(tipo, R['exits'], seed, protege=[(x / 8, y / 8) for x, y in pts])
    reg, livre, tri, _ = planta.render(rid, L, bio, R['exits'], ex, seed=seed)
    M = unpack(reg['mask']); gh, gw = M.shape
    cols = reg['cols']
    def ocupado(x, y, r=12):
        gx, gy = int(x // 16), int(y // 16)
        if not (2 <= gx < gw - 2 and 2 <= gy < gh - 2) or M[gy - 1:gy + 2, gx - 1:gx + 2].any(): return True
        return any((x - c[0]) ** 2 + (y - c[1]) ** 2 < (c[2] + r) ** 2 for c in cols if abs(x - c[0]) < 80 and abs(y - c[1]) < 80)
    # tira árvores/pedras em cima de NPC e chefe
    for x, y in pts: cols[:] = [c for c in cols if math.hypot(c[0] - x, c[1] - y) > c[2] + 60]
    ys, xs = np.nonzero(livre); cand = np.stack([xs * 16 + 8, ys * 16 + 8], 1)
    def mover(o):
        if not ocupado(o['x'], o['y']): return
        d = (cand[:, 0] - o['x']) ** 2 + (cand[:, 1] - o['y']) ** 2
        for j in np.argsort(d)[:400]:
            if not ocupado(*cand[j]): o['x'], o['y'] = int(cand[j][0]), int(cand[j][1]); return
    for o in R['spawns'] + R['nodes']: mover(o)
    R.update(reg); R.pop('_water_auto', None)
    print(rid, len(cols), 'spawns', len(R['spawns']))
json.dump(w, open('../px/world/world.json', 'w'))
