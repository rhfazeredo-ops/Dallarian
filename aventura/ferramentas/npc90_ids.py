"""Aponta os moradores (cid_*) para os NPCs 90° novos do dono (slots n90_* no fim de img/npcs.png). NPCs com nome continuam com o sprite deles."""
import json, re
S = json.loads(open('dist/npcsheet.js').read().split('=', 1)[1].strip().rstrip(';')); I = S['ids']
H = ['n90_h1', 'n90_h2', 'n90_h3', 'n90_h4', 'n90_h5', 'n90_h6']; E = ['n90_e1', 'n90_e2', 'n90_e3', 'n90_e4']; G = ['n90_g1', 'n90_g2']
for k in list(I):
    m = re.fullmatch(r'cid_([hdslg])(\d+)', k)
    if not m: continue
    t, n = m.group(1), int(m.group(2)) - 1
    I[k] = I[{'h': H[n % 6], 'd': ['n90_h3', 'n90_h2'][n % 2], 's': E[n % 4], 'l': E[2 + n % 2], 'g': G[n % 2]}[t]]
open('dist/npcsheet.js', 'w').write('window.NPC_SHEET = ' + json.dumps(S) + ';\n'); print('ok')
# (dez/2026) depois de refazer a folha: npcsheet.js ganha 'sc' {slot: escala} — Gor 1.12, aventureiros Gor 1.06, ferreiro Gor .95; o resto 1 (tamanho do herói).
