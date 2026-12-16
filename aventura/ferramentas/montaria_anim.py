"""Passada mais viva para cavalos e tigres (pedido do dono, dez/2026), sobre as poses que já estão em img/montarias.png.
Usa a vista de baixo (cabeça embaixo) de cada montaria: em cada um dos 8 quadros do andar o corpo avança e volta (surge),
a cabeça balança um pouco mais (aceno), o corpo ginga de lado e o rabo balança para o lado contrário. As outras 3 direções
são a mesma vista girada (é vista de cima), como já era. Rodar DEPOIS do tigres_arte.py (ele refaz os tigres do zero).
Uso: python3 gpt/montaria_anim.py   (NÃO rodar duas vezes seguidas: soma os balanços; refazer a partir do montarias.png anterior)"""
import numpy as np
from PIL import Image
C = 128; D = 'dist/img/montarias.png'
m = np.array(Image.open(D).convert('RGBA')); MTS = m.shape[0] // (C * 4)
SURGE = [0, 1, 2, 1, 0, 1, 2, 1]      # corpo para a frente (px, na direção da cabeça)
SWAY = [0, 1, 1, 0, 0, -1, -1, 0]      # ginga de lado
NOD = [0, 1, 1, 0, 0, 1, 1, 0]         # cabeça acena mais que o corpo
def anda(a, f):
    al = a[..., 3] > 0
    if not al.any(): return a
    ys = np.nonzero(al.any(1))[0]; y0, y1 = ys.min(), ys.max() + 1; h = y1 - y0
    rabo = np.zeros_like(al); rabo[y0:y0 + int(h * .24)] = True        # topo = rabo (cabeça embaixo)
    cab = np.zeros_like(al); cab[y1 - int(h * .26):y1] = True            # fundo = cabeça
    out = np.zeros_like(a)
    def cola(mask, dx, dy):
        src = a.copy(); src[~mask] = 0
        sh = np.roll(np.roll(src, dy, 0), dx, 1); k = sh[..., 3] > 0; out[k] = sh[k]
    cola(~rabo & ~cab, SWAY[f], SURGE[f] + NOD[f])   # corpo esticado até a cabeça (sem buraco no pescoço)
    cola(~rabo & ~cab, SWAY[f], SURGE[f])
    cola(rabo, -SWAY[f] * 2, SURGE[f] - 1)
    cola(cab, SWAY[f], SURGE[f] + NOD[f])
    return out
K = {1: -1, 2: 1, 3: 2}   # esquerda, direita, cima = vista de baixo girada
for mt in range(MTS):
    base = m[mt * 4 * C:(mt * 4 + 1) * C]
    if not base[..., 3].any(): continue
    for f in range(8):
        cel = anda(base[:, (1 + f) * C:(2 + f) * C].copy(), f)
        m[mt * 4 * C:(mt * 4 + 1) * C, (1 + f) * C:(2 + f) * C] = cel
        for d, k in K.items():
            m[(mt * 4 + d) * C:(mt * 4 + d + 1) * C, (1 + f) * C:(2 + f) * C] = np.rot90(cel, k)
Image.fromarray(m).save(D, optimize=True)
print('ok', MTS)
