# Arte do salão da druida (VISUAL INICIAL): corpo inteiro à esquerda + busto à direita, fundo verde -> img/ui/druida_ini_corpo.png e _busto.png
import sys, numpy as np
from PIL import Image
from scipy import ndimage
src = sys.argv[1] if len(sys.argv) > 1 else 'ref_ui/druida_arte.png'; OUT = sys.argv[2] if len(sys.argv) > 2 else 'druida_ini'
a = np.array(Image.open(src).convert('RGB')).astype(int); r, g, b = a[..., 0], a[..., 1], a[..., 2]
verde = (g > 200) & (r < 90) & (b < 90) & (g - r > 120)
lab, n = ndimage.label(verde); tam = ndimage.sum(verde, lab, range(1, n + 1))
verde = np.isin(lab, 1 + np.nonzero(tam > int(__import__('os').environ.get('VMIN', 40)))[0])   # só o fundo grande; brilho verde dos olhos e gemas ficam
alpha = np.where(verde, 0, 255)
borda = ndimage.binary_dilation(verde, iterations=2) & ~verde      # tira o reflexo verde da borda
gfix = np.where(borda, np.minimum(g, np.maximum(r, b)), g)
rgba = Image.fromarray(np.dstack([r, gfix, b, alpha]).astype(np.uint8))
def bbox(x0, x1):
    m = alpha[:, x0:x1] > 0; ys, xs = np.nonzero(m); return x0 + xs.min(), ys.min(), x0 + xs.max() + 1, ys.max() + 1
LBL, NL = ndimage.label(alpha > 0); CM = ndimage.center_of_mass(alpha > 0, LBL, range(1, NL + 1)); MEIO = alpha.shape[1] / 2
lado_esq = np.isin(LBL, [i + 1 for i in range(NL) if CM[i][1] < MEIO])   # cada peça vai para o lado do seu centro (o martelo pode passar da metade)
ys_, xs_ = np.nonzero(lado_esq); x0, y0, x1, y1 = xs_.min(), ys_.min(), xs_.max() + 1, ys_.max() + 1
alpha_dir = np.where(lado_esq, 0, alpha); rgba.putalpha(Image.fromarray(np.where(lado_esq, alpha, 0).astype(np.uint8)))
corpo = rgba.crop((x0, y0, x1, y1)); _a = np.array(corpo); _l, _n = ndimage.label(_a[..., 3] > 0); _t = ndimage.sum(_a[..., 3] > 0, _l, range(1, _n + 1)); _a[..., 3] = np.where(np.isin(_l, 1 + np.nonzero(_t > _t.max() * .02)[0]), _a[..., 3], 0); corpo = Image.fromarray(_a); h = 640; w = round(corpo.width * h / corpo.height)
corpo.resize((w, h), Image.LANCZOS).save(f'dist/img/ui/{OUT}_corpo.png', optimize=True)
rgba.putalpha(Image.fromarray(alpha_dir.astype(np.uint8))); _yb, _xb = np.nonzero(alpha_dir > 0); _c = (_xb.min() + _xb.max()) // 2; _lado = max(_xb.max() - _xb.min(), _yb.max() - _yb.min()) + 20
busto = rgba.crop((_c - _lado // 2, _yb.min() - 10, _c + _lado // 2, _yb.min() - 10 + _lado)).resize((192, 192), Image.LANCZOS)
busto.save(f'dist/img/ui/{OUT}_busto.png', optimize=True)
print('corpo', (w, h))
