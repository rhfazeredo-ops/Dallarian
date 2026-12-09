"""Abre passagens na colisão (máscara) das cidades onde uma praça ficou fechada por galerias. Roda depois do build_city/roadgrid."""
import json, base64, numpy as np
PASS = {'valsanthar': [(1470, 1130, 1730, 1190)]}   # Círculo Arcano: arcada da galeria leste vira passagem (o herói passa por baixo do telhado)
def dec(M): return np.unpackbits(np.frombuffer(base64.b64decode(M['data']), np.uint8))[:M['w'] * M['h']].reshape(M['h'], M['w'])
def enc(G): return base64.b64encode(np.packbits(G.astype(np.uint8).ravel()).tobytes()).decode()
for f in ('px/world/world.json', 'dist/data/world.json'):
    w = json.load(open(f))
    for rid, boxes in PASS.items():
        M = w['regions'][rid]['mask']; G = dec(M); C = M['cell']
        for x0, y0, x1, y1 in boxes: G[y0 // C:y1 // C + 1, x0 // C:x1 // C + 1] = 0
        M['data'] = enc(G)
    json.dump(w, open(f, 'w'))
print('ok')
