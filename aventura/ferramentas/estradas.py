"""Refaz SÓ a imagem e as colisões (cols) das regiões selvagens sem nenhum enfeite em cima das trilhas.
Mantém spawns, nós, NPCs, props e saídas do world.json. Uso: python3 estradas.py 1|2 [teste]"""
import sys, json, math, inspect, random
import numpy as np
from PIL import Image
import worldgen as WG
cont = sys.argv[1]; teste = len(sys.argv) > 2
ROADS = []
def seg_d(px, py, a, b):
    ax, ay = a; bx, by = b; dx, dy = bx - ax, by - ay; L = dx * dx + dy * dy or 1
    t = max(0, min(1, ((px - ax) * dx + (py - ay) * dy) / L)); return math.hypot(px - ax - t * dx, py - ay - t * dy)
def perto(x, y, r):
    for pts, w in ROADS:
        for i in range(len(pts) - 1):
            if seg_d(x, y, pts[i], pts[i + 1]) < w / 2 + r + 6: return True
        for p in pts:
            if math.hypot(x - p[0], y - p[1]) < w / 2 + r + 6: return True
    return False
_path = WG.path
def path_rec(dr, pts, w, col, col2): ROADS.append((list(pts), w)); return _path(dr, pts, w, col, col2)
def wrap(f):
    def g(dr, x, y, *a, **k):
        if not teste:
            nums = [v for v in a if isinstance(v, (int, float))]
            r = max(nums[:2]) if nums else 26
            r = min(max(r, 10), 140)
            if perto(x, y, r): return None
        return f(dr, x, y, *a, **k)
    return g
SKIP = {'path', 'road_noise', 'ground', 'border', 'border2', 'free_spot', 'openings', 'in_gap', 'gap_points', 'build_region', 'build_region2',
        'build_town', 'town', 'vnoise', 'fbm', 'n', 'house', 'statue', 'well', 'stall', 'scatter_trees', 'camp', 'roofs'}
def patch(mod):
    for nm, f in list(vars(mod).items()):
        if nm in SKIP or not inspect.isfunction(f) or nm.startswith('d_') or nm.startswith('decor_'): continue
        ps = list(inspect.signature(f).parameters)
        if len(ps) >= 3 and ps[0] == 'dr' and ps[1] == 'x' and ps[2] == 'y': setattr(mod, nm, wrap(f))
    if hasattr(mod, 'path'): mod.path = path_rec
import props; patch(props); patch(WG)
if cont == '2':
    import worldgen2 as M; patch(M); M.WG.GRID = M.GRID; M.WG.POS = M.POS2
    # worldgen2 importou as funções por nome: reaponta para as versões com filtro
    for nm in dir(WG):
        if hasattr(M, nm) and inspect.isfunction(getattr(WG, nm)) and nm not in ('build_region',): setattr(M, nm, getattr(WG, nm))
    for nm in dir(props):
        if hasattr(M, nm) and inspect.isfunction(getattr(props, nm)): setattr(M, nm, getattr(props, nm))
    regs = [r for r in M.GRID.values() if r not in M.TOWNS]; build = M.build_region2
else:
    M = WG; regs = [r for r in WG.GRID.values() if r not in ('vila', 'porto')]; build = WG.build_region
    import worldgen  # BIOMES do continente 1 já apontam para as funções do próprio módulo
w = json.load(open('px/world/world.json'))
only = sys.argv[3:] if teste else None
for rid in regs:
    if only and rid not in only: continue
    old = np.array(Image.open(f'px/world/{rid}.png').convert('RGB')) if teste else None
    ROADS.clear(); r = build(rid)
    if teste:
        new = np.array(Image.open(f'px/world/{rid}.png').convert('RGB')); print(rid, 'diferença', (old != new).any(2).mean()); continue
    R = w['regions'][rid]; antes = len(R['cols'])
    R['cols'] = [c for c in r['cols'] if not (perto(c[1] + c[3] / 2, c[2] + c[4] / 2, max(c[3], c[4]) / 2) if c[0] == 'r' else perto(c[0], c[1], max(4, c[2] - 6)))]
    print(rid, 'cols', antes, '->', len(R['cols']), 'trilhas', len(ROADS))
if not teste: json.dump(w, open('px/world/world.json', 'w'))
