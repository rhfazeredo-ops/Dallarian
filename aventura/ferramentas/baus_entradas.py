"""Baús (3x2: comum, amaldiçoado, dourado; fechados em cima, abertos embaixo) e entradas de DG (masmorra, raide, saída) do dono, fundo verde.
-> img/bau_<tipo>_<fechado|aberto>.png e img/dg_entrada.png, dg_raide.png, dg_saida.png + dist/props_dg.js (tamanho e porta escura de cada entrada).
Uso: python3 gpt/baus_entradas.py"""
import json, numpy as np
from PIL import Image
from scipy import ndimage
def recortes(src, minimo=20000):
    a = np.array(Image.open(src).convert('RGB')).astype(int); r, g, b = a[..., 0], a[..., 1], a[..., 2]
    verde = (g > 170) & (r < 130) & (b < 130) & (g - r > 80) & (g - b > 80)
    borda = ndimage.binary_dilation(verde, iterations=2) & ~verde
    gfix = np.where(borda, np.minimum(g, np.maximum(r, b)), g); rgba = np.dstack([r, gfix, b, (~verde) * 255]).astype(np.uint8)
    lab, n = ndimage.label(~verde); tam = ndimage.sum(~verde, lab, range(1, n + 1)); out = []
    for i in np.nonzero(tam > minimo)[0] + 1:
        ys, xs = np.nonzero(lab == i); sub = rgba[ys.min():ys.max() + 1, xs.min():xs.max() + 1].copy(); sub[lab[ys.min():ys.max() + 1, xs.min():xs.max() + 1] != i, 3] = 0
        out.append((xs.min(), ys.min(), sub))
    return out
def reduz(sub, w):
    im = Image.fromarray(sub); h = round(im.height * w / im.width); return im.resize((w, h), Image.LANCZOS)
B = sorted(recortes('ref_ui/baus.png'), key=lambda t: (t[1] > 400, t[0])); assert len(B) == 6, len(B)
for k, (x, y, sub) in enumerate(B):
    tipo = ['comum', 'maldito', 'dourado'][k % 3]; est = 'fechado' if k < 3 else 'aberto'
    reduz(sub, 96).save(f'dist/img/bau_{tipo}_{est}.png')
E2 = sorted(recortes('ref_ui/dg_entradas.png'), key=lambda t: t[0]); assert len(E2) == 3, len(E2)
info = {}
for nome, (x, y, sub), W in zip(['entrada', 'raide', 'saida'], E2, [150, 200, 120]):
    im = reduz(sub, W); a = np.array(im).astype(int)
    esc = (a[..., :3].max(2) < 28) & (a[..., 3] > 0)   # porta escura (a saída é a luz)
    if nome == 'saida': esc = (a[..., :3].min(2) > 225) & (a[..., 3] > 0)
    lab, n = ndimage.label(esc); t = ndimage.sum(esc, lab, range(1, n + 1)); m = lab == (1 + int(np.argmax(t)))
    ys, xs = np.nonzero(m); im.save(f'dist/img/dg_{nome}.png')
    info[nome] = {'w': im.width, 'h': im.height, 'porta': [int(xs.mean()), int(ys.mean()), int(xs.max() - xs.min()), int(ys.max() - ys.min())]}
open('dist/props_dg.js', 'w').write('window.DG_PORTA = ' + json.dumps(info) + ';   // gerado por gpt/baus_entradas.py\n'); print(info)
import glob   # tira o resto de verde da sombra
for f in glob.glob('dist/img/bau_*.png') + ['dist/img/dg_entrada.png', 'dist/img/dg_raide.png', 'dist/img/dg_saida.png']:
    a = np.array(Image.open(f)).astype(int); m = (a[..., 1] > a[..., 0] + 25) & (a[..., 1] > a[..., 2] + 25) & (a[..., 1] > 90); a[m, 3] = 0; Image.fromarray(a.astype(np.uint8)).save(f)
