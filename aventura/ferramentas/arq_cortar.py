"""Folha 2x2 do dono (arqueiro visto de cima a 90°, fundo verde): baixo, esquerda / direita, cima -> ref_ui/arq_<dir>.png recortados."""
import sys, numpy as np
from PIL import Image
from scipy import ndimage
src = sys.argv[1] if len(sys.argv) > 1 else 'ref_ui/arq_topo_v2.png'
a = np.array(Image.open(src).convert('RGB')).astype(int); r, g, b = a[..., 0], a[..., 1], a[..., 2]
verde = (g > 140) & (g - r > 50) & (g - b > 50)
lab, n = ndimage.label(verde); tam = ndimage.sum(verde, lab, range(1, n + 1)); fundo = np.isin(lab, 1 + np.nonzero(tam > 2500)[0])
puro = (g > 215) & (r < 70) & (b < 70)                     # verde chapado do fundo (as gemas são verde escuro com brilho)
lp, npu = ndimage.label(verde); fundo |= np.isin(lp, np.unique(lp[puro & verde]))
borda = ndimage.binary_dilation(fundo, iterations=2) & ~fundo
g2 = np.where(borda, np.minimum(g, np.maximum(r, b)), g)
rgba = np.dstack([r, g2, b, np.where(fundo, 0, 255)]).astype(np.uint8)
corpo = ~fundo; lb, nb = ndimage.label(ndimage.binary_dilation(corpo, iterations=6))
objs = sorted([s for s in ndimage.find_objects(lb) if (s[0].stop - s[0].start) * (s[1].stop - s[1].start) > 20000], key=lambda s: (s[0].start // 300, s[1].start))
for nome, s in zip(('down', 'left', 'right', 'up'), objs):
    Image.fromarray(rgba[s]).save(f'ref_ui/arq_{nome}.png'); print(nome, rgba[s].shape)
