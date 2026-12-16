"""Junta os dois continentes num só (decisão do dono, dez/2026). Além-Mar fica ao NORTE-LESTE de Aldren:
Aldren desce 2 linhas; Além vai 5 colunas para a direita. Dois mapas novos fazem a ponte por terra:
Caldeira de Brasa (28-30) -> N Passo das Brasas (29-31) -> N Orla Esmeralda (30-32) -> L Selva Esmeralda (30-33).
O barco do Ivo agora vai (no futuro) para uma ilha perdida. Uso: python3 juntar_continentes.py
Depois: python3 refazer_antigos.py selva caldeira ; tiles só dos mapas mudados ; lights.py"""
import json, sys
sys.path.insert(0, '.')
import novos_mapas as NM
w = json.load(open('../px/world/world.json'))
if 'alem' in w['continents']:
    for r in w['regions'].values():
        if not isinstance(r.get('grid'), list): continue
        if r.get('cont') == 'aldren': r['grid'] = [r['grid'][0], r['grid'][1] + 2]
        elif r.get('cont') == 'alem': r['grid'] = [r['grid'][0] + 5, r['grid'][1]]; r['cont'] = 'aldren'; r['zona'] = 'alem'
    del w['continents']['alem']
NM.NOVOS['passo_brasas'] = ('Passo das Brasas', '29-31', (4, 1), 'seco', 'g:desfiladeiro', [('golem_magma', 7), ('salamandra', 8)], [('cristal', 5)])
NM.NOVOS['orla_esmeralda'] = ('Orla Esmeralda', '30-32', (4, 0), 'floresta', 'g:cervos', [('pantera', 8), ('planta', 6)], [('erva', 6)])
NM.LIGA += [('passo_brasas', 'S', 'caldeira'), ('passo_brasas', 'N', 'orla_esmeralda'), ('orla_esmeralda', 'E', 'selva')]
for rid in ('passo_brasas', 'orla_esmeralda'):
    print('==', rid); w['regions'][rid] = NM.construir(rid, w); w['regions'][rid]['zona'] = 'alem' if rid == 'orla_esmeralda' else None
for a, s, t in (('caldeira', 'N', 'passo_brasas'), ('selva', 'W', 'orla_esmeralda')):
    ex = w['regions'][a]['exits']
    if not any(e['side'] == s for e in ex): ex.append({'side': s, 'to': t})
C = w['continents']['aldren']; C['n'] = 'Continente de Aldren'; C['lv'] = '1–60'
C['grid'] = {f"{r['grid'][0]},{r['grid'][1]}": rid for rid, r in w['regions'].items() if r.get('cont') == 'aldren' and isinstance(r.get('grid'), list)}
C['cols'] = 1 + max(int(k.split(',')[0]) for k in C['grid']); C['rows'] = 1 + max(int(k.split(',')[1]) for k in C['grid'])
json.dump(w, open('../px/world/world.json', 'w'))
for y in range(C['rows']): print(' | '.join(f"{(C['grid'].get(f'{x},{y}') or '-')[:10]:10}" for x in range(C['cols'])))
