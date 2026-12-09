# Recorta as peças de uma folha do ChatGPT: fundo liso (cor tirada da borda), peças agrupadas por proximidade.
import numpy as np, sys
from PIL import Image
from scipy import ndimage
def cortar(fn, gap=10, minarea=3000):
    a = np.array(Image.open(fn).convert('RGB')).astype(int)
    brd = np.concatenate([a[0], a[-1], a[:, 0], a[:, -1]]); bg = np.median(brd, 0)
    near = np.abs(a - bg).sum(-1) < 24
    lab, n = ndimage.label(near); border = set(np.unique(np.concatenate([lab[0], lab[-1], lab[:, 0], lab[:, -1]]))) - {0}
    fg = ~np.isin(lab, list(border)); fg = ndimage.binary_opening(fg, iterations=1)
    grp, k = ndimage.label(ndimage.binary_dilation(fg, iterations=gap))
    out = []
    for i, sl in enumerate(ndimage.find_objects(grp)):
        m = (grp[sl] == i + 1) & fg[sl]
        if m.sum() < minarea: continue
        sub = np.zeros(m.shape + (4,), np.uint8); sub[..., :3] = a[sl]; sub[..., 3] = m * 255
        ys, xs = np.where(m); sub = sub[ys.min():ys.max() + 1, xs.min():xs.max() + 1]
        out.append(((sl[0].start + sl[0].stop) / 2, (sl[1].start + sl[1].stop) / 2, Image.fromarray(sub, 'RGBA')))
    out.sort(key=lambda t: t[0]); rows = []
    for t in out:
        if rows and abs(rows[-1][0][0] - t[0]) < 140: rows[-1].append(t)
        else: rows.append([t])
    return [t[2] for r in rows for t in sorted(r, key=lambda t: t[1])]
if __name__ == '__main__':
    for f in sys.argv[1:]:
        s = cortar(f); print(f, len(s), [x.size for x in s])
