"""Uma única cidade grande (Cidade Real de Aldren) — decisão do dono, dez/2026:
- Valsanthar (cidade élfica) vira mapa de aventura: Floresta de Valsanthar (outono, níveis 6-10). Os NPCs Sanvari mudam para Folháurea.
- Rakk'Gor (cidade Gor) vira um acampamento pequeno (planta 'acampamento', bioma savana) com os mesmos NPCs.
Usa o mesmo caminho dos mapas novos (planta.py / novos_mapas.construir). Depois: city/roadgrid.py, tiles.py, lights.py, audit/passagens.py.
Uso: python3 cidades_viram_mapas.py"""
import json, math, sys, numpy as np
sys.path.insert(0, '.')
import novos_mapas as NM
NM.NOVOS['valsanthar'] = ('Floresta de Valsanthar', '6-10', (5, 2), 'outono', 'g:outono', [('elemental', 8), ('aranha', 7), ('enguia', 5)], [('erva', 7)])
NM.NOVOS['rakkgor'] = ("Rakk'Gor", None, (5, 1), 'savana', 'acampamento', [], [])
NM.LIGA += [('valsanthar', 'W', 'savana'), ('rakkgor', 'W', 'outono')]
NM.VILAS['rakkgor'] = dict(quem=['thrakka', 'grok', 'borga', 'moktal', 'uzra'], grifo=None, praca='Fogueira do Clã')
w = json.load(open('../px/world/world.json'))
FOLHA_NOVOS = ['velanis', 'sylvaris', 'lorien', 'saelis', 'tarel', 'ithren', 'faelan']   # caelan (grifo) sai: Folháurea já tem a Ilya
for rid in ('valsanthar', 'rakkgor'):
    print('==', rid)
    V = NM.VILAS.get(rid)
    if V and V['grifo'] is None: V['grifo'] = '__sem_grifo'
    R = NM.construir(rid, w)
    R['npcs'] = [n for n in R['npcs'] if n['id'] != '__sem_grifo']
    if rid == 'rakkgor':
        R['cont'] = 'alem'; R['faction'] = 'gor'
        R['exits'] = [{'side': 'W', 'to': 'outono'}]
    w['regions'][rid] = R
# Folháurea recebe os Sanvari de Valsanthar + 2 guardas élficos na entrada sul; vira a casa da facção
F = w['regions']['folhaurea']; F['faction'] = 'sanvari'
Rd = NM.unpack(F['road']); M = NM.unpack(F['mask']); sx, sy = F['statue']
ocup = [(n['x'], n['y']) for n in F['npcs']]
ys, xs = np.nonzero(Rd & ~M); ordem = np.argsort(np.hypot(xs * 16 + 8 - sx, ys * 16 + 8 - sy))
F['npcs'] = [n for n in F['npcs'] if n['id'] not in FOLHA_NOVOS and not n['id'].startswith('gd_e')]
for q in FOLHA_NOVOS:
    for j in ordem:
        x, y = int(xs[j] * 16 + 8), int(ys[j] * 16 + 8)
        if math.hypot(x - sx, y - sy) < 260 or M[max(0, ys[j] - 2):ys[j] + 3, max(0, xs[j] - 2):xs[j] + 3].any(): continue
        if all(math.hypot(x - a, y - b) > 170 for a, b in ocup): ocup.append((x, y)); F['npcs'].append({'id': q, 'x': x, 'y': y}); break
# guardas na saída sul (a estrada que desce para o Bosque Dourado)
sul = [(int(xs[j] * 16 + 8), int(ys[j] * 16 + 8)) for j in range(len(xs)) if ys[j] * 16 > F['h'] - 420]
if sul:
    cx = sorted(sul, key=lambda p: abs(p[0] - F['w'] / 2))[0]
    F['npcs'] += [{'id': 'gd_e1', 'x': cx[0] - 60, 'y': cx[1], 'guard': 'down'}, {'id': 'gd_e2', 'x': cx[0] + 60, 'y': cx[1], 'guard': 'down'}]
json.dump(w, open('../px/world/world.json', 'w'))
print('folhaurea', [(n['id'], n['x'], n['y']) for n in F['npcs']])
