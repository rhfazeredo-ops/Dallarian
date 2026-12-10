"""Folha da Ignara vista de cima (4 vistas lado a lado em fundo cinza claro: baixo, esquerda, direita, cima)
-> ref_ui/maga_recorte.npz: máscara de cada figura (recorte limpo pela cor do fundo, só o fundo ligado à borda)
e a máscara das duas mãos de fogo (1 e 2), que o maga_anim.py move para animar."""
import numpy as np
from PIL import Image
from scipy import ndimage
a = np.array(Image.open('ref_ui/maga_cima.png').convert('RGB')).astype(int)
bg = np.median(np.concatenate([a[:6].reshape(-1, 3), a[-6:].reshape(-1, 3)]), 0)
dif = np.abs(a - bg).sum(2); sat = a.max(2) - a.min(2)
fundo0 = (dif < 34) & (sat < 22)
lab, n = ndimage.label(fundo0); tam = ndimage.sum(fundo0, lab, range(1, n + 1))
fundo = np.isin(lab, 1 + np.nonzero(tam > 3000)[0])          # fundo grande (o cinza de dentro da roupa fica)
fig = ndimage.binary_opening(~fundo, iterations=1)
fig = ndimage.binary_fill_holes(fig)
cols = np.where(fig.any(0))[0]; grupos = np.split(cols, np.where(np.diff(cols) > 20)[0] + 1)
grupos = [g for g in grupos if len(g) > 100][:4]
out = {}
for i, g in enumerate(grupos):
    x0, x1 = g[0] - 4, g[-1] + 5; f = fig[:, x0:x1]; ys = np.where(f.any(1))[0]; y0, y1 = ys[0] - 4, ys[-1] + 5
    f = f[y0:y1]; sub = a[y0:y1, x0:x1]
    r, gg, b = sub[..., 0], sub[..., 1], sub[..., 2]
    fogo = f & (r > 225) & (gg > 110) & (b < 120) & (gg < 235) & ((r - b) > 120)
    cy, cx = np.array(np.nonzero(f)).mean(1); yy, xx = np.mgrid[0:f.shape[0], 0:f.shape[1]]
    dist = np.hypot(yy - cy, xx - cx); R = dist[f].max()
    lf, nf = ndimage.label(ndimage.binary_dilation(fogo & (dist > R * .55), iterations=8))
    comps = sorted(range(1, nf + 1), key=lambda k: -(lf == k).sum())[:2]
    mao = np.zeros(f.shape, np.uint8)
    for k, c in enumerate(comps, 1):
        m = ndimage.binary_dilation(lf == c, iterations=12) & f & (dist > R * .66)
        mao[m & (mao == 0)] = k
    out[f'fig{i}'] = np.dstack([sub, f * 255]).astype(np.uint8); out[f'mao{i}'] = mao
    print(i, f.shape, [(mao == k).sum() for k in (1, 2)])
np.savez_compressed('ref_ui/maga_recorte.npz', **out)
prev = Image.new('RGBA', (sum(out[f'fig{i}'].shape[1] for i in range(4)) + 40, max(out[f'fig{i}'].shape[0] for i in range(4))), (60, 110, 60, 255)); x = 0
for i in range(4):
    im = out[f'fig{i}'].copy(); m = out[f'mao{i}']; im[m == 1, :3] = (im[m == 1, :3] * .5 + (0, 0, 255) * np.array(.5)).astype(np.uint8); im[m == 2, :3] = (im[m == 2, :3] * .5 + (255, 0, 255) * np.array(.5)).astype(np.uint8)
    prev.alpha_composite(Image.fromarray(im), (x, 0)); x += im.shape[1] + 10
prev.save('/tmp/maga_recorte.png')
