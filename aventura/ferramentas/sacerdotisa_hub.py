# Arte do salão da sacerdotisa: folha do dono (corpo inteiro à esquerda + busto à direita, fundo verde) -> img/ui/sacerdotisa_corpo.png e _busto.png
import sys, numpy as np
from PIL import Image
from scipy import ndimage
src = sys.argv[1] if len(sys.argv) > 1 else 'ref_ui/sacerdotisa_arte.png'
a = np.array(Image.open(src).convert('RGB')).astype(int); r, g, b = a[..., 0], a[..., 1], a[..., 2]
verde = (g > 140) & (g - r > 50) & (g - b > 50)
lab, n = ndimage.label(verde); tam = ndimage.sum(verde, lab, range(1, n + 1))
verde = np.isin(lab, 1 + np.nonzero(tam > 40)[0])   # só o fundo grande; brilho verde dos olhos e gemas ficam
alpha = np.where(verde, 0, 255)
borda = ndimage.binary_dilation(verde, iterations=2) & ~verde      # tira o reflexo verde da borda
gfix = np.where(borda, np.minimum(g, np.maximum(r, b)), g)
rgba = Image.fromarray(np.dstack([r, gfix, b, alpha]).astype(np.uint8))
def bbox(x0, x1):
    m = alpha[:, x0:x1] > 0; ys, xs = np.nonzero(m); return x0 + xs.min(), ys.min(), x0 + xs.max() + 1, ys.max() + 1
x0, y0, x1, y1 = bbox(0, 655)
corpo = rgba.crop((x0, y0, x1, y1)); h = 640; w = round(corpo.width * h / corpo.height)
corpo.resize((w, h), Image.LANCZOS).save('dist/img/ui/sacerdotisa_corpo.png', optimize=True)
busto = rgba.crop((730, 20, 1470, 760)).resize((192, 192), Image.LANCZOS)
busto.save('dist/img/ui/sacerdotisa_busto.png', optimize=True)
print('corpo', (w, h))
