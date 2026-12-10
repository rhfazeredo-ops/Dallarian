"""Dobra o continente de Aldren: 12 mapas novos (a Vila de Ribeira, onde o jogo começa, e 11 mapas selvagens).
Desenha cada um (planta.py), põe monstros, recursos e NPCs, liga as saídas e grava no world.json.
A grade antiga vai uma coluna e uma linha para a direita/baixo (o oeste e o norte ganham mapas).
Uso: python3 novos_mapas.py [só estes ids]"""
import sys, json, random, math, base64
import numpy as np
sys.path.insert(0, '.')
import classes, gerar, planta
AGUA_ = classes.AGUA

W, H = planta.W, planta.H
# id: (nome, níveis, posição na grade nova, bioma, planta, monstros, recursos)
NOVOS = {
    'aldeia':   ('Vila de Ribeira', None, (0, 4), 'campo', 'aldeia', [], []),
    'campos':   ('Campos do Moinho', '1-3', (1, 4), 'campo', 'fazenda', [('javali', 8), ('lobo', 6)], [('erva', 6)]),
    'riacho':   ('Ruínas do Riacho', '2-5', (0, 3), 'floresta', 'ruinas_rio', [('aranha', 8), ('lobo', 6)], [('erva', 7)]),
    'trigais':  ('Trigais da Encruzilhada', '4-7', (2, 4), 'campo', 'encruzilhada', [('javali', 8), ('lagarto', 6)], [('erva', 6)]),
    'lago':     ('Lago Espelhado', '3-6', (1, 5), 'campo', 'g:lago', [('caranguejo', 8), ('lodoso', 6)], [('erva', 6)]),
    'cervos':   ('Bosque dos Cervos', '5-8', (2, 0), 'floresta', 'g:cervos', [('javali', 8), ('aranha', 7)], [('erva', 7)]),
    'charco':   ('Charco das Brumas', '15-18', (0, 2), 'charco', 'g:charco', [('lodoso', 10), ('aranha_sombria', 6)], [('cogumelo', 7)]),
    'praia':    ('Praia das Conchas', '17-20', (5, 3), 'praia', 'g:praia', [('caranguejo', 9), ('lodoso_mar', 8)], [('erva', 5)]),
    'mata':     ('Mata Sombria', '20-23', (3, 0), 'sombrio', 'g:sombrio', [('lobo_sombrio', 9), ('aranha_sombria', 8)], [('cogumelo', 6)]),
    'cume':     ('Cume dos Ventos', '24-27', (1, 0), 'canion', 'canion', [('golem', 8), ('escorpiao_rubro', 7)], [('cristal', 5)]),
    'geleira':  ('Geleira Funda', '26-29', (0, 1), 'neve', 'g:neve', [('lobo_gelo', 9), ('golem_gelo', 6)], [('cristal', 6)]),
    'caldeira': ('Caldeira de Brasa', '28-30', (4, 0), 'cinza', 'g:cinza', [('salamandra', 9), ('golem_magma', 6)], [('cristal', 5)]),
    'folhaurea': ('Folháurea', None, (6, 1), 'outono', 'elfa', [], []),
    'bosque_dourado': ('Bosque Dourado', '1-5', (6, 2), 'outono', 'g:outono', [('enguia', 9), ('elemental', 7)], [('erva', 6)]),
    'salteadores': ('Acampamento dos Salteadores', '5-9', (6, 3), 'campo', 'acampamento', [('salteador', 3), ('salteadora', 2), ('brutamontes', 2), ('bd_gemeo', 2), ('bd_arqueiro', 2), ('bd_ruiva', 2), ('bd_veterano', 2), ('bd_ladrao', 2), ('bd_besteiro', 2), ('bd_lenhador', 2), ('bd_lanceiro', 2)], [('erva', 5)]),
}
VILAS = {'aldeia': dict(quem=['odilon', 'rosalva', 'tonho', 'lia', 'zeca', 'dimas', 'juvencio', 'iara', 'nara'], grifo='bia', praca='Praça do Poço'),
         'folhaurea': dict(quem=['liriel', 'elowen', 'thalor', 'nym', 'sael', 'vaela', 'kaelis', 'orien'], grifo='ilya', praca='Fonte do Cristal')}
CHEFES = {'bosque_dourado': [('serpe_ancia', W - 520, H - 420)], 'salteadores': [('bd_capitao', 2640, 1500)]}
# saídas novas (os dois lados); mapas vizinhos sem ligação ficam fechados para não pular faixa de nível
LIGA = [('folhaurea', 'S', 'bosque_dourado'), ('salteadores', 'N', 'bosque_dourado'), ('salteadores', 'W', 'praia'), ('bosque_dourado', 'W', 'valsanthar'), ('aldeia', 'E', 'campos'), ('aldeia', 'N', 'riacho'), ('campos', 'E', 'trigais'), ('campos', 'S', 'lago'), ('trigais', 'N', 'desfiladeiro'),
        ('charco', 'E', 'pantano'), ('geleira', 'E', 'picos'), ('geleira', 'S', 'charco'), ('cume', 'S', 'picos'), ('cervos', 'S', 'floresta'),
        ('mata', 'S', 'bosque'), ('mata', 'E', 'caldeira'), ('caldeira', 'S', 'cinzas'), ('praia', 'W', 'costa')]
OPOSTO = {'W': 'E', 'E': 'W', 'N': 'S', 'S': 'N'}

def unpack(G):
    return np.unpackbits(np.frombuffer(base64.b64decode(G['data']), np.uint8))[:G['w'] * G['h']].reshape(G['h'], G['w']).astype(bool)
def pack(G): return base64.b64encode(np.packbits(G.astype(np.uint8).ravel()).tobytes()).decode()

def pontos(livre, n, rnd, dist=70, evitar=()):
    ys, xs = np.nonzero(livre); out = list(evitar); res = []
    for _ in range(n * 40):
        if len(res) >= n or not len(ys): break
        j = rnd.randrange(len(ys)); x, y = int(xs[j] * 16 + 8), int(ys[j] * 16 + 8)
        if all(math.hypot(x - a, y - b) > dist for a, b in out): out.append((x, y)); res.append((x, y))
    return res

def construir(rid, w):
    nome, lvl, pos, bioma, plano, mobs, nos = NOVOS[rid]
    exits = [{'side': s, 'to': t} for a, s, t in LIGA if a == rid] + [{'side': OPOSTO[s], 'to': a} for a, s, t in LIGA if t == rid]
    seed = sum(map(ord, rid))
    chefes = CHEFES.get(rid, [])
    if plano == 'elfa':   # vila élfica: planta do dono menor, no meio de um bosque de outono
        T_ = 300; L, ex = gerar.gerar('outono', exits, seed); E, dentro = classes.vila_elfica(T_); y0, x0 = (360 - T_) // 2, (600 - T_) // 2
        L[L == AGUA_] = classes.GRAMA   # o riacho é o da vila
        sub = L[y0:y0 + T_, x0:x0 + T_]; sub[dentro] = E[dentro]; sub[~dentro & (E == AGUA_)] = AGUA_
        pav = np.zeros_like(L, bool); pav[y0:y0 + T_, x0:x0 + T_] = dentro
        ex = {'estilo': 'elfo', 'sem_esqueleto': True, 'pavimento': pav, 'fonte': ((x0 + T_ // 2) * 4, (y0 + T_ // 2) * 4)}
    elif plano.startswith('g:'): L, ex = gerar.gerar(plano[2:], exits, seed, protege=[(x / 8, y / 8) for _, x, y in chefes])
    else: L, ex = classes.PLANOS[plano]()
    reg, livre, tri, casas = planta.render(rid, L, bioma, exits, ex, aldeia=(rid in VILAS), seed=seed)
    rnd = random.Random(seed); spawns, nodes, npcs = [], [], []
    # nada nasce perto das saídas
    for e in exits:
        cx, cy = {'W': (0, H // 32), 'E': (W // 16 - 1, H // 32), 'N': (W // 32, 0), 'S': (W // 32, H // 16 - 1)}[e['side']]
        livre[max(0, cy - 22):cy + 22, max(0, cx - 22):cx + 22] = False
    usados = []
    for k, cnt in mobs:
        for x, y in pontos(livre, int(cnt * 5.6), rnd, 70, usados): usados.append((x, y)); spawns.append({'k': k, 'x': x, 'y': y})
    for i, sp in enumerate(spawns):
        if i % 5 == 2: sp['elite'] = True
    for k, x, y in chefes:   # chefe no canto: célula livre mais perto do ponto pedido
        ys_, xs_ = np.nonzero(livre); j = np.argmin((xs_ * 16 - x) ** 2 + (ys_ * 16 - y) ** 2); spawns.append({'k': k, 'x': int(xs_[j] * 16 + 8), 'y': int(ys_[j] * 16 + 8), 'boss': True})
    for k, cnt in nos:
        for x, y in pontos(livre, int(cnt * 4.5), rnd, 60, usados): usados.append((x, y)); nodes.append({'item': k, 'x': x, 'y': y})
    R = {'labels': [], 'id': rid, 'name': nome, 'lvl': lvl, 'img': f'img/world/{rid}.png', 'w': W, 'h': H, 'grid': list(pos), 'exits': exits,
         'spawns': spawns, 'npcs': npcs, 'nodes': nodes, 'props': [], 'safe': rid == 'aldeia', 'statue': None, 'cont': 'aldren', **reg}
    if rid in VILAS:
        V = VILAS[rid]
        poco = ex.get('poco', (W // 2, H // 2)); R['statue'] = list(poco); R['plan'] = True
        R['road'] = {'cell': 16, 'w': W // 16, 'h': H // 16, 'data': pack(tri)}
        casas.sort(key=lambda c: math.hypot(c[0] - poco[0], c[1] - poco[1]))
        quem = V['quem']
        M = unpack(reg['mask'])
        def solto(x, y):
            gx, gy = int(x // 16), int(y // 16); return 0 <= gx < M.shape[1] and 0 <= gy < M.shape[0] and not M[max(0, gy - 2):gy + 3, max(0, gx - 2):gx + 3].any()
        for i, q in enumerate(quem):
            if i < len(casas):
                x, y = casas[i]
                for dy in range(36, 200, 8):
                    if solto(x, y + dy): y += dy; break
            else: x, y = poco[0] + 120 * math.cos(i), poco[1] + 90 * math.sin(i)
            npcs.append({'id': q, 'x': int(x), 'y': int(y)})
        # mestra dos grifos num gramado aberto perto da vila
        livre_g = livre.copy(); best = None
        ys, xs = np.nonzero(livre_g)
        for j in np.argsort((xs * 16 - poco[0]) ** 2 + (ys * 16 - poco[1] - 500) ** 2)[:4000]:
            x, y = int(xs[j] * 16), int(ys[j] * 16)
            if solto(x, y) and solto(x + 60, y - 14) and solto(x + 30, y - 40) and math.hypot(x - poco[0], y - poco[1]) > 360: best = (x, y); break
        best = best or (poco[0] + 400, poco[1] + 300)
        npcs.append({'id': V['grifo'], 'x': best[0], 'y': best[1], 'gryph': [best[0] + 60, best[1] - 14]})
        R['labels'] = [{'k': 'label', 'x': poco[0], 'y': poco[1] - 90, 't': V['praca']}]
        print('casas', len(casas), 'npcs', [(n['id'], n['x'], n['y']) for n in npcs])
    return R

if __name__ == '__main__':
    w = json.load(open('../px/world/world.json'))
    so = sys.argv[1:]
    C = w['continents']['aldren']
    if 'campos' not in w['regions'] and not C.get('v2'):
        # grade antiga +1,+1
        for rid, r in w['regions'].items():
            if r.get('cont') == 'aldren' and isinstance(r.get('grid'), list): r['grid'] = [r['grid'][0] + 1, r['grid'][1] + 1]
        C['grid'] = {f'{int(k.split(",")[0]) + 1},{int(k.split(",")[1]) + 1}': v for k, v in C['grid'].items()}
        C['cols'], C['rows'], C['v2'] = 6, 6, True
        w['grid'] = {f'{int(k.split(",")[0]) + 1},{int(k.split(",")[1]) + 1}': v for k, v in w['grid'].items()}
    C['cols'] = max(C['cols'], 7)
    for rid in NOVOS:
        if so and rid not in so: continue
        print('==', rid); w['regions'][rid] = construir(rid, w)
        C['grid'][f'{NOVOS[rid][2][0]},{NOVOS[rid][2][1]}'] = rid
    # saídas novas nos mapas antigos
    for a, s, t in LIGA:
        for (x, side, y) in ((a, s, t), (t, OPOSTO[s], a)):
            if x in NOVOS: continue
            ex = w['regions'][x]['exits']
            if not any(e['side'] == side for e in ex): ex.append({'side': side, 'to': y})
    A = w['regions']['aldeia']; M = unpack(A['mask']); px_, py_ = A['statue']; st = (px_, py_ + 90)
    for r_ in range(60, 600, 16):
        for a_ in range(0, 360, 20):
            x_, y_ = px_ + r_ * math.cos(math.radians(a_)), py_ + r_ * math.sin(math.radians(a_)); gx, gy = int(x_ // 16), int(y_ // 16)
            if not M[gy - 2:gy + 3, gx - 2:gx + 3].any(): st = (int(x_), int(y_)); break
        else: continue
        break
    w['start'] = {'region': 'aldeia', 'x': st[0], 'y': st[1]}; C['start'] = dict(w['start'])
    if 'folhaurea' in w['regions']:
        Fv = w['regions']['folhaurea']; Mf = unpack(Fv['mask']); fx, fy = Fv['statue']; stf = (fx, fy + 140)
        for r_ in range(120, 700, 16):
            ok_ = False
            for a_ in range(90, 450, 20):
                x_, y_ = fx + r_ * math.cos(math.radians(a_)), fy + r_ * math.sin(math.radians(a_)); gx, gy = int(x_ // 16), int(y_ // 16)
                if not Mf[gy - 2:gy + 3, gx - 2:gx + 3].any(): stf = (int(x_), int(y_)); ok_ = True; break
            if ok_: break
        w['startElfo'] = {'region': 'folhaurea', 'x': stf[0], 'y': stf[1]}
    json.dump(w, open('../px/world/world.json', 'w'))
    print('ok', len(w['regions']))
