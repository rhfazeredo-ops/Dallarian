"""Objetos de cenário da história principal (folha 3x2 do dono, vista de cima, fundo verde) -> img/hsp_<nome>.png (fundo transparente, largura no mundo).
Uso: python3 gpt/props_historia.py ref_ui/historia_props.png"""
import sys, numpy as np
from PIL import Image
from scipy import ndimage
P = [('altar', 150), ('esqueleto', 270), ('celeiro', 210), ('tumulo', 150), ('portao', 190), ('ninho', 170)]
a = np.array(Image.open(sys.argv[1]).convert('RGB')).astype(int); r, g, b = a[..., 0], a[..., 1], a[..., 2]
verde = (g > 150) & (g > r + 60) & (g > b + 60)
lab, n = ndimage.label(verde); bid = set(np.unique(np.concatenate([lab[0], lab[-1], lab[:, 0], lab[:, -1]]))) - {0}; t = ndimage.sum(verde, lab, range(1, n + 1))
fundo = np.isin(lab, list(bid) + list(1 + np.nonzero(t > 300)[0])); fig = ~fundo
lf, nf = ndimage.label(fig); tf = ndimage.sum(fig, lf, range(1, nf + 1)); cm = ndimage.center_of_mass(fig, lf, range(1, nf + 1)); H, W = fig.shape
cel = {}
for i in range(nf):
    if tf[i] < 40: continue
    k = int(cm[i][0] // (H / 2)) * 3 + int(cm[i][1] // (W / 3)); cel.setdefault(k, []).append(i + 1)
gfix = np.where(ndimage.binary_dilation(fundo, iterations=2) & fig, np.minimum(g, np.maximum(r, b)), g)
RGBA = np.dstack([r, gfix, b, fig * 255]).astype(np.uint8)
for k, (nome, larg) in enumerate(P):
    m = np.isin(lf, cel[k]); ys, xs = np.nonzero(m); sub = RGBA[ys.min():ys.max() + 1, xs.min():xs.max() + 1].copy(); sub[~m[ys.min():ys.max() + 1, xs.min():xs.max() + 1], 3] = 0
    im = Image.fromarray(sub); f = larg / im.width; im = im.resize((larg, round(im.height * f)), Image.LANCZOS)
    q = np.array(im); q[..., 3] = np.where(q[..., 3] > 110, 255, 0); Image.fromarray(q).save(f'dist/img/hsp_{nome}.png'); print(nome, im.size)
