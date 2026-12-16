"""Ícones do dono (grade de quadros em fundo verde) -> tiras de ícones 96x96 em dist/img/<tira>.png (+ <tira>.json),
e dist/hab_listas.js (window.HAB_TIRAS = {tira: [nomes...]}) que o game.js lê para achar cada ícone.
Uso: python3 gpt/icones_hab.py <folha.png> nome1,nome2,... [tira=hab2]   (ordem: linha a linha; quadros vazios no fim ficam de fora)"""
import sys, os, json, glob, numpy as np
from PIL import Image
from scipy import ndimage
src, nomes = sys.argv[1], sys.argv[2].split(','); tira = sys.argv[3] if len(sys.argv) > 3 else 'hab2'
a = np.array(Image.open(src).convert('RGB')).astype(int); r, g, b = a[..., 0], a[..., 1], a[..., 2]
verde = (g > 150) & (g - r > 70) & (g - b > 70)
lab, n = ndimage.label(~verde); tam = ndimage.sum(~verde, lab, range(1, n + 1))
quadros = [i + 1 for i in range(n) if tam[i] > tam.max() * .3]   # todos os quadros (inclusive vazios)
caixas = []
for i in quadros: ys, xs = np.nonzero(lab == i); caixas.append((ys.min(), xs.min(), ys.max() + 1, xs.max() + 1, i))
alt = np.median([c[2] - c[0] for c in caixas]); caixas.sort(key=lambda c: (round(c[0] / (alt * .6)), c[1]))
T = 96; lista = f'dist/img/{tira}.json'; L = json.load(open(lista)) if os.path.exists(lista) else []
arq = f'dist/img/{tira}.png'; tr = Image.open(arq) if os.path.exists(arq) else Image.new('RGBA', (0, T))
ims = [tr.crop((k * T, 0, k * T + T, T)) for k in range(len(L))]
for (y0, x0, y1, x1, i), nome in zip(caixas, nomes):
    rgba = np.dstack([a[y0:y1, x0:x1], np.where(ndimage.binary_fill_holes(lab[y0:y1, x0:x1] == i), 255, 0)]).astype(np.uint8)
    ic = Image.fromarray(rgba).resize((T, T), Image.LANCZOS)
    if nome in L: ims[L.index(nome)] = ic
    else: L.append(nome); ims.append(ic)
out = Image.new('RGBA', (T * len(L), T))
for k, ic in enumerate(ims): out.alpha_composite(ic, (k * T, 0))
out.save(arq, optimize=True); json.dump(L, open(lista, 'w'))
tiras = {os.path.basename(f)[:-5]: json.load(open(f)) for f in sorted(glob.glob('dist/img/hab*.json')) if 'habx' not in f}
open('dist/hab_listas.js', 'w').write('window.HAB_TIRAS = ' + json.dumps(tiras, ensure_ascii=False) + ';\n')
print(tira, len(L))
