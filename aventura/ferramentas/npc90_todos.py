"""Tira TODOS os NPCs antigos (3/4) de img/npcs.png: a folha passa a ter só os slots n90_* (vista de cima do dono) e cada id antigo
aponta para um deles pela raça e pela função (lojistas -> vendedores, guardas/batedores -> aventureiros armados)."""
import json, zlib
from PIL import Image
S = json.loads(open('dist/npcsheet.js').read().split('=', 1)[1].strip().rstrip(';')); I = S['ids']; C = S['cell']
novos = sorted([k for k in I if k.startswith('n90_')], key=lambda k: I[k])
GOR = {'thrakka', 'uzra', 'moktal', 'borga', 'grok'}
ELF = {'aelyra', 'thalion', 'lirien', 'selene', 'sylvaris', 'lorien', 'ithren', 'tarel', 'saelis', 'velanis', 'caelan', 'liriel', 'elowen', 'thalor', 'nym', 'sael',
       'vaela', 'kaelis', 'orien', 'ilya', 'faelwen', 'morwen', 'nema', 'faelan', 'nyssa', 'gd_e1', 'gd_e2', 'gd_e3', 'gd_e4'}
FIXO = {'tobias': 'n90_h1', 'hilda': 'n90_h2', 'garrik': 'n90_a_arq_h', 'cassiano': 'n90_v_escriba', 'thorvald': 'n90_a_anao_mach', 'lysa': 'n90_a_arq_h',
        'gd_h1': 'n90_a_cav_h', 'gd_h2': 'n90_a_cav2_h', 'gd_h3': 'n90_a_cav_h', 'gd_h4': 'n90_a_cav2_h', 'gd_e1': 'n90_a_pal_e', 'gd_e2': 'n90_a_pal_e', 'gd_e3': 'n90_a_pal_e', 'gd_e4': 'n90_a_pal_e',
        'mirena': 'n90_a_cav_h', 'kaya': 'n90_a_arq_h', 'varek': 'n90_a_cav2_h', 'faelan': 'n90_a_pal_e', 'vaela': 'n90_a_arq_e1', 'kaelis': 'n90_a_arq2_e', 'sigrid': 'n90_a_arq_h',
        'kael': 'n90_a_cav2_h', 'iara': 'n90_a_arq_h', 'dgn_tora': 'n90_a_cav_h', 'sahir': 'n90_v_escriba', 'tavi': 'n90_h4', 'rosa': 'n90_v_capitao', 'jamal': 'n90_v_cervejeiro',
        'maeva': 'n90_h2', 'zahir': 'n90_h4', 'ysolda': 'n90_v_ferreiro', 'tonho': 'n90_v_ferreiro', 'grok': 'n90_v_gor_saco', 'thrakka': 'n90_a_guer_g', 'uzra': 'n90_a_mach_g',
        'moktal': 'n90_a_xama_g', 'borga': 'n90_v_ferreiro_gor', 'doran': 'n90_v_mago_livro', 'ormund': 'n90_v_mago_livro', 'corvin': 'n90_v_mago_livro', 'nadira': 'n90_v_irma',
        'thalion': 'n90_a_pal_e', 'lirien': 'n90_v_elfa_bolsa', 'sylvaris': 'n90_v_elfa_orbe', 'tarel': 'n90_a_arq_e1', 'saelis': 'n90_v_elfa_lua', 'ithren': 'n90_a_mag_e', 'lorien': 'n90_e2'}
POOL = {'h': [k for k in novos if k.startswith(('n90_h', 'n90_v_maca', 'n90_v_escriba', 'n90_v_irma', 'n90_v_cacador', 'n90_v_florista', 'n90_v_padeiro'))],
        'e': [k for k in novos if k.startswith(('n90_e', 'n90_v_elfa', 'n90_v_costureira'))], 'g': [k for k in novos if k.startswith(('n90_g', 'n90_v_gor'))]}
idx = {k: j for j, k in enumerate(novos)}
for k in list(I):
    if k.startswith('n90_'): continue
    if k.startswith('cid_'): alvo = novos[[*novos].index(next(n for n in novos if I[n] == I[k]))]   # moradores já apontam para um n90
    elif k in FIXO: alvo = FIXO[k]
    else:
        r = 'g' if k in GOR else 'e' if k in ELF else 'h'; p = POOL[r]; alvo = p[zlib.crc32(k.encode()) % len(p)]
    I[k] = alvo
im = Image.open('dist/img/npcs.png').convert('RGBA'); linhas = -(-len(novos) // 6); out = Image.new('RGBA', (C * 36, C * 4 * linhas))
for j, k in enumerate(novos):
    o = I[k]; out.alpha_composite(im.crop(((o % 6) * C * 6, (o // 6) * C * 4, (o % 6) * C * 6 + C * 6, (o // 6) * C * 4 + C * 4)), ((j % 6) * C * 6, (j // 6) * C * 4))
for k in list(I): I[k] = idx[I[k]] if isinstance(I[k], str) else idx[k]
out.save('dist/img/npcs.png', optimize=True); open('dist/npcsheet.js', 'w').write('window.NPC_SHEET = ' + json.dumps(S) + ';\n'); print('ok', len(novos), out.size)
