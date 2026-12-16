"""Reformula TODOS os mapas das antigas Terras de Além-Mar no desenhador novo (planta.py), pedido do dono (dez/2026):
- mapas selvagens: refazer_antigos.py (mantém monstros, chefes, raros, recursos e NPCs) com tipo/bioma de cada um;
- Porto do Amanhecer, Oásis de Sahrim e Lunária viram VILAREJOS (mapa gerado + vilarejo carimbado no meio: praça, anel de rua, casas);
- estradas novas ligando ao continente antigo: Passo das Brasas <-> Porto do Amanhecer e Caldeira de Brasa <-> Deserto de Vidro.
Uso: python3 refazer_alem.py   (depois: tiles só desses mapas, lights.py)"""
import json, sys, subprocess, numpy as np
sys.path.insert(0, '.')
import novos_mapas as NM, gerar, classes
G = classes
OP = {'W': 'E', 'E': 'W', 'N': 'S', 'S': 'N'}
w = json.load(open('../px/world/world.json'))
def liga(a, s, b):
    for x, sd, y in ((a, s, b), (b, OP[s], a)):
        ex = w['regions'][x]['exits']
        if not any(e['side'] == sd for e in ex): ex.append({'side': sd, 'to': y})
liga('passo_brasas', 'E', 'amanhecer'); liga('caldeira', 'E', 'vidro')
VILAS = {   # rid: (nome, tipo do gerar, bioma, estilo, oasis, quem, grifo)
    'amanhecer': ('Porto do Amanhecer', 'campo', 'campo', None, False, ['maeva', 'rosa', 'kaya', 'tavi', 'cassiano'], 'corvin'),
    'sahrim': ('Oásis de Sahrim', 'savana', 'seco', None, True, ['jamal', 'sahir', 'ormund'], 'nadira'),
    'lunaria': ('Lunária', 'sombrio', 'sombrio', 'elfo', False, ['lirien', 'aelyra', 'thalion', 'selene'], 'elandor'),
}
def vilarejo(L, seed, estilo, oasis):
    """Carimba um vilarejo no meio da grade da planta (600x360): clareira, praça, anel de rua, 9 casas e (no deserto) um oásis."""
    rng = np.random.default_rng(seed); GH, GW = L.shape; cy, cx = GH // 2, GW // 2
    yy, xx = np.mgrid[0:GH, 0:GW]
    clar = ((xx - cx) / 92) ** 2 + ((yy - cy) / 64) ** 2 <= 1
    L[clar & ~(L == G.TRILHA)] = G.GRAMA
    anel = np.abs(np.hypot((xx - cx) / 1.35, yy - cy) - 20) <= 2.2
    L[anel] = G.TRILHA; L[np.hypot((xx - cx) / 1.35, yy - cy) <= 9] = G.TRILHA
    for a in (0, np.pi / 2, np.pi, 3 * np.pi / 2):   # 4 ruas saindo da praça até a beira da clareira
        for t in np.linspace(9, 60, 120):
            x, y = int(cx + np.cos(a) * t * 1.35), int(cy + np.sin(a) * t)
            L[max(0, y - 2):y + 3, max(0, x - 2):x + 3] = G.TRILHA
    if oasis:   # lago do oásis dentro do anel, ao norte da praça
        L[((xx - cx) / 8.5) ** 2 + ((yy - (cy - 13)) / 4.5) ** 2 <= 1] = G.AGUA
    n = 0
    for anel_r, qtd in ((34, 9), (50, 13)):   # dois anéis de casas
        for k in range(qtd):
            a = (k + .5) / qtd * 2 * np.pi + rng.uniform(-.1, .1); r = anel_r + rng.uniform(-2, 2)
            x, y = int(cx + np.cos(a) * r * 1.35), int(cy + np.sin(a) * r)
            hw, hh = (9, 6) if estilo == 'elfo' else (8, 6)
            box = (slice(y - hh, y + hh), slice(x - hw, x + hw))
            if y - hh < 4 or (L[max(0, y - hh - 2):y + hh + 2, max(0, x - hw - 2):x + hw + 2] == G.TRILHA).any(): continue
            L[box] = G.TELHADO; n += 1
    return L
for rid, (nome, tipo, bio, est, oasis, quem, grifo) in VILAS.items():
    R = w['regions'][rid]; seed = sum(map(ord, rid)) + 11
    exits = R['exits']
    def plano(exits=exits, tipo=tipo, est=est, oasis=oasis, seed=seed):
        L, ex = gerar.gerar(tipo, exits, seed); L = vilarejo(L, seed, est, oasis)
        if est: ex['estilo'] = est
        ex['poco'] = (2400, 1440); return L, ex
    G.PLANOS['vil_' + rid] = plano
    NM.NOVOS[rid] = (nome, None, tuple(R['grid']), bio, 'vil_' + rid, [], [])
    NM.VILAS[rid] = dict(quem=quem, grifo=grifo, praca='Praça de ' + nome.split(' de ')[-1].split(' do ')[-1])
NM.NOVOS['passo_brasas'] = ('Passo das Brasas', '29-31', (4, 1), 'seco', 'g:desfiladeiro', [('golem_magma', 7), ('salamandra', 8)], [('cristal', 5)])
NM.LIGA = []
for rid in list(VILAS) + ['passo_brasas']:
    for e in w['regions'][rid]['exits']: NM.LIGA.append((rid, e['side'], e['to']))
for rid in list(VILAS) + ([] if 'vilas' in sys.argv else ['passo_brasas']):
    print('==', rid); old = w['regions'][rid]; R = NM.construir(rid, w)
    for k in ('zona', 'faction'):
        if old.get(k): R[k] = old[k]
    if rid in VILAS: R['zona'] = 'alem'
    w['regions'][rid] = R
json.dump(w, open('../px/world/world.json', 'w'))
SELV = ['mangue', 'fungos', 'cristal', 'recife', 'partidas', 'outono', 'vidro', 'ossos', 'abismo', 'trono', 'cemiterio', 'caldeira']
if 'vilas' not in sys.argv: subprocess.run([sys.executable, 'refazer_antigos.py'] + SELV, check=True)
