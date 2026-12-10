"""Mago Arcano (elfo sangrento) visto de cima: UMA vista do dono (olhando para baixo, fundo verde) -> 4 direções por rotação
(é câmera 90°, então girar a figura dá a vista certa). Salva ref_ui/arcano_recorte.npz com figuras e máscaras das mãos (1 = mão da
esquerda com faíscas, 2 = mão com o orbe), no mesmo formato do maga_recorte.npz."""
import numpy as np
from PIL import Image
from scipy import ndimage
a = np.array(Image.open('ref_ui/arcano_cima.png').convert('RGB')).astype(int); r, g, b = a[..., 0], a[..., 1], a[..., 2]
verde = (g > 150) & (g - r > 70) & (g - b > 70)
lab, n = ndimage.label(verde); tam = ndimage.sum(verde, lab, range(1, n + 1)); fundo = np.isin(lab, 1 + np.nonzero(tam > 3000)[0])
fig = ~fundo
lf, nf = ndimage.label(fig); tf = ndimage.sum(fig, lf, range(1, nf + 1)); fig = np.isin(lf, 1 + np.nonzero(tf > 25)[0])   # faíscas soltas ficam
borda = ndimage.binary_dilation(fundo, iterations=2) & fig
gfix = np.where(borda, np.minimum(g, np.maximum(r, b)), g)
ys, xs = np.nonzero(fig); y0, y1, x0, x1 = ys.min() - 6, ys.max() + 7, xs.min() - 6, xs.max() + 7
S = max(y1 - y0, x1 - x0); cy, cx = (y0 + y1) // 2, (x0 + x1) // 2
rgba = np.dstack([r, gfix, b, fig * 255]).astype(np.uint8)
sq = np.zeros((S, S, 4), np.uint8); oy, ox = S // 2 - (cy - y0), S // 2 - (cx - x0)
sq[oy:oy + (y1 - y0), ox:ox + (x1 - x0)] = rgba[y0:y1, x0:x1]
yy, xx = np.mgrid[0:S, 0:S]
corpo_lim = oy + (640 - y0)                          # abaixo das mangas = mãos, faíscas e orbe
mao = np.zeros((S, S), np.uint8); baixo = (sq[..., 3] > 0) & (yy > corpo_lim)
mao[baixo & (xx < S // 2)] = 1; mao[baixo & (xx >= S // 2)] = 2
out = {}
for i, ang in enumerate([0, -90, 90, 180]):        # baixo, esquerda, direita, cima
    k = {0: 0, -90: 3, 90: 1, 180: 2}[ang]          # np.rot90 gira anti-horário
    f = np.rot90(sq, k).copy(); m = np.rot90(mao, k).copy()
    ys, xs = np.nonzero(f[..., 3] > 0); a0, a1, b0, b1 = ys.min() - 3, ys.max() + 4, xs.min() - 3, xs.max() + 4
    out[f'fig{i}'] = f[a0:a1, b0:b1]; out[f'mao{i}'] = m[a0:a1, b0:b1]
np.savez_compressed('ref_ui/arcano_recorte.npz', **out); print({k: v.shape for k, v in out.items() if k.startswith('fig')})
