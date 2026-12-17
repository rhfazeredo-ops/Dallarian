"""Lunária muda de lugar (pedido do dono, dez/2026): as vilas iniciais de cada raça ficam longe umas das outras.
- Lunária (elfos noturnos) vai para a grade (3,0), ao lado da Orla Esmeralda (saída L), e ganha mapas novos de começo:
  Clareira da Lua Nova (2,0) níveis 1-4 -> S Bosque dos Vagalumes (2,1) 4-8 -> S Bosque dos Cervos (5-8, ganha saída N).
- Onde era Lunária (9,0) fica a Ruínas da Vigia Lunar (5-9), que liga Floresta de Cristal (O) e Bosque do Outono (S) como antes.
Uso: python3 lunaria_nova.py  (depois: refazer_antigos.py orla_esmeralda cervos, city/roadgrid.py, audit/passagens.py, tiles das regiões, mapa_mundo.py)"""
import json, sys, numpy as np
sys.path.insert(0, '.')
import novos_mapas as NM, gerar, classes
G = classes
w = json.load(open('../px/world/world.json')); C = w['continents']['aldren']
def vilarejo(L, seed):   # mesmo vilarejo do refazer_alem.py (estilo elfo)
    rng = np.random.default_rng(seed); GH, GW = L.shape; cy, cx = GH // 2, GW // 2; yy, xx = np.mgrid[0:GH, 0:GW]
    clar = ((xx - cx) / 96) ** 2 + ((yy - cy) / 66) ** 2 <= 1; L[clar & ~(L == G.TRILHA)] = G.GRAMA
    L[np.abs(np.hypot((xx - cx) / 1.35, yy - cy) - 20) <= 2.2] = G.TRILHA; L[np.hypot((xx - cx) / 1.35, yy - cy) <= 9] = G.TRILHA
    for a in (0, np.pi / 2, np.pi, 3 * np.pi / 2):
        for t in np.linspace(9, 62, 120):
            x, y = int(cx + np.cos(a) * t * 1.35), int(cy + np.sin(a) * t); L[max(0, y - 2):y + 3, max(0, x - 2):x + 3] = G.TRILHA
    for anel_r, qtd in ((34, 9), (50, 13)):
        for k in range(qtd):
            a = (k + .5) / qtd * 2 * np.pi + rng.uniform(-.1, .1); r = anel_r + rng.uniform(-2, 2); x, y = int(cx + np.cos(a) * r * 1.35), int(cy + np.sin(a) * r)
            hw, hh = 9, 6
            if y - hh < 4 or (L[max(0, y - hh - 2):y + hh + 2, max(0, x - hw - 2):x + hw + 2] == G.TRILHA).any(): continue
            L[y - hh:y + hh, x - hw:x + hw] = G.TELHADO
    return L
velho = w['regions']['lunaria']; quem = [n['id'] for n in velho['npcs'] if not n.get('gryph')]; grifo = next(n['id'] for n in velho['npcs'] if n.get('gryph'))
# quem apontava para a Lunária velha agora aponta para a Vigia Lunar
for rid in ('cristal', 'outono'):
    for e in w['regions'][rid]['exits']:
        if e['to'] == 'lunaria': e['to'] = 'vigia_lunar'
del C['grid']['9,0']
LIGA = [('lunaria', 'W', 'clareira_lua'), ('lunaria', 'E', 'orla_esmeralda'), ('clareira_lua', 'S', 'vagalumes'), ('vagalumes', 'S', 'cervos'),
        ('vigia_lunar', 'W', 'cristal'), ('vigia_lunar', 'S', 'outono')]
NM.LIGA = LIGA
def plano_lun(exits=None):
    ex_ = [{'side': s, 'to': t} for a, s, t in LIGA if a == 'lunaria']
    L, ex = gerar.gerar('sombrio', ex_, sum(map(ord, 'lunaria')) + 23); L = vilarejo(L, 99); ex['estilo'] = 'elfo'; ex['poco'] = (2400, 1440); return L, ex
G.PLANOS['vil_lunaria2'] = plano_lun
NM.NOVOS = {
    'lunaria': ('Lunária', None, (3, 0), 'sombrio', 'vil_lunaria2', [], []),
    'clareira_lua': ('Clareira da Lua Nova', '1-4', (2, 0), 'sombrio', 'g:sombrio', [('lobo', 7), ('elemental', 6)], [('erva', 6)]),
    'vagalumes': ('Bosque dos Vagalumes', '4-8', (2, 1), 'sombrio', 'g:sombrio', [('aranha', 7), ('cogumelo_cristal', 6)], [('cogumelo', 6)]),
    'vigia_lunar': ('Ruínas da Vigia Lunar', '5-9', (9, 0), 'sombrio', 'g:ruinas', [('lobo_sombrio', 7), ('elemental_cristal', 6)], [('cristal', 5)]),
}
NM.VILAS['lunaria'] = dict(quem=quem, grifo=grifo, praca='Praça de Lunária')
for rid in NM.NOVOS:
    print('==', rid); R = NM.construir(rid, w); R['zona'] = 'alem'; w['regions'][rid] = R; C['grid'][f'{NM.NOVOS[rid][2][0]},{NM.NOVOS[rid][2][1]}'] = rid
for a, s, t in LIGA:   # saídas nos mapas antigos (orla e cervos: refazer_antigos.py redesenha com a saída nova)
    for x, side, y in ((a, s, t), (t, NM.OPOSTO[s], a)):
        if x in NM.NOVOS: continue
        ex = w['regions'][x]['exits']
        if not any(e['side'] == side and e['to'] == y for e in ex): ex.append({'side': side, 'to': y})
json.dump(w, open('../px/world/world.json', 'w')); print('ok')
