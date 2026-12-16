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
    """Sem recorte: o corpo avança (SURGE) e ginga (SWAY) inteiro; o rabo entorta aos poucos (cada linha desloca um pouco mais
    para o lado contrário, do começo do rabo até a ponta) e a cabeça estica um pouco (NOD) — nada se separa do corpo."""
    al = a[..., 3] > 0
    if not al.any(): return a
    ys = np.nonzero(al.any(1))[0]; y0, y1 = ys.min(), ys.max() + 1; h = y1 - y0
    out = np.zeros_like(a)
    t0 = y0 + int(h * .3)   # começo do rabo (topo = rabo, cabeça embaixo)
    for y in range(y0, y1):
        lin = a[y]
        if not lin[:, 3].any(): continue
        dx = SWAY[f]
        if y < t0: dx += int(round(-SWAY[f] * 3 * (t0 - y) / max(1, t0 - y0)))   # rabo entorta para o lado contrário
        yd = y + SURGE[f] + (NOD[f] if y > y1 - h * .22 else 0)
        if 0 <= yd < a.shape[0]:
            sh = np.roll(lin, dx, 0); k = sh[:, 3] > 0; out[yd][k] = sh[k]
            if NOD[f] and y > y1 - h * .22 - 1 and y <= y1 - h * .22 + 1 and yd - 1 >= 0: out[yd - 1][k] = sh[k]   # sem buraco no pescoço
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
