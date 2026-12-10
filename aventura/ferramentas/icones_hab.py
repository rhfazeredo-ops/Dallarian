"""Ícones de habilidade do dono (grade de quadros em fundo verde) -> img/hab2.png (tira de ícones 96x96, nomes em HAB2 no game.js).
Uso: python3 gpt/icones_hab.py ref_ui/icones_herois1.png nome1,nome2,...  (ordem: linha a linha). Acrescenta/atualiza na tira."""
import sys, os, json, numpy as np
from PIL import Image
from scipy import ndimage
src, nomes = sys.argv[1], sys.argv[2].split(',')
a = np.array(Image.open(src).convert('RGB')).astype(int); r, g, b = a[..., 0], a[..., 1], a[..., 2]
verde = (g > 150) & (g - r > 70) & (g - b > 70)
lab, n = ndimage.label(~verde); tam = ndimage.sum(~verde, lab, range(1, n + 1)); big = [i + 1 for i in np.argsort(-tam)[:len(nomes)]]
caixas = []
for i in big: ys, xs = np.nonzero(lab == i); caixas.append((ys.min(), xs.min(), ys.max() + 1, xs.max() + 1, i))
caixas.sort(key=lambda c: (round(c[0] / 150), c[1]))   # linha a linha, da esquerda para a direita
T = 96; lista = 'dist/img/hab2.json'; L = json.load(open(lista)) if os.path.exists(lista) else []
tira = Image.open('dist/img/hab2.png') if os.path.exists('dist/img/hab2.png') else Image.new('RGBA', (0, T))
ims = [tira.crop((k * T, 0, k * T + T, T)) for k in range(len(L))]
for (y0, x0, y1, x1, i), nome in zip(caixas, nomes):
    rgba = np.dstack([a[y0:y1, x0:x1], np.where(lab[y0:y1, x0:x1] == i, 255, 0)]).astype(np.uint8)
    ic = Image.fromarray(rgba).resize((T, T), Image.LANCZOS)
    if nome in L: ims[L.index(nome)] = ic
    else: L.append(nome); ims.append(ic)
out = Image.new('RGBA', (T * len(L), T))
for k, ic in enumerate(ims): out.alpha_composite(ic, (k * T, 0))
out.save('dist/img/hab2.png', optimize=True); json.dump(L, open(lista, 'w')); print(L)
