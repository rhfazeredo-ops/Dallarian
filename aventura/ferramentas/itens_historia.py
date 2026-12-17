"""Ícones dos itens da história principal (folha 4x4 do dono, fundo verde) -> img/hsi.png (tira de 96 px, fundo transparente) + chave 'hsi' em hab_listas.js.
Uso: python3 gpt/itens_historia.py ref_ui/historia_itens.png"""
import sys, json, numpy as np
from PIL import Image
from scipy import ndimage
IDS = ['hsi_escama', 'hsi_ordem', 'hsi_po', 'hsi_vento', 'hsi_osso', 'hsi_bussola', 'hsi_lanca', 'hsi_coroa_velmor',
       'hsi_ovo', 'hsi_selo', 'hsi_sangue', 'hsi_pena', 'hsi_coroa_eclipse', 'hsi_garra', 'hsi_coracao', 'hsi_olho']
a = np.array(Image.open(sys.argv[1]).convert('RGB')).astype(int); r, g, b = a[..., 0], a[..., 1], a[..., 2]
verde = (g > 150) & (g > r + 60) & (g > b + 60); fig = ~verde
lab, n = ndimage.label(fig); t = ndimage.sum(fig, lab, range(1, n + 1)); cm = ndimage.center_of_mass(fig, lab, range(1, n + 1)); H, W = fig.shape
cel = {}
for i in range(n):
    if t[i] < 30: continue
    k = int(cm[i][0] // (H / 4)) * 4 + int(cm[i][1] // (W / 4)); cel.setdefault(k, []).append(i + 1)
gfix = np.where(ndimage.binary_dilation(verde, iterations=2) & fig, np.minimum(g, np.maximum(r, b)), g)
RGBA = np.dstack([r, gfix, b, fig * 255]).astype(np.uint8); S = 96; tira = Image.new('RGBA', (S * 16, S))
for k in range(16):
    m = np.isin(lab, cel[k]); ys, xs = np.nonzero(m); sub = RGBA[ys.min():ys.max() + 1, xs.min():xs.max() + 1].copy(); sub[~m[ys.min():ys.max() + 1, xs.min():xs.max() + 1], 3] = 0
    im = Image.fromarray(sub); f = (S - 8) / max(im.size); im = im.resize((max(1, round(im.width * f)), max(1, round(im.height * f))), Image.LANCZOS)
    q = np.array(im); q[..., 3] = np.where(q[..., 3] > 100, 255, 0); im = Image.fromarray(q)
    tira.alpha_composite(im, (k * S + (S - im.width) // 2, (S - im.height) // 2))
tira.save('dist/img/hsi.png')
p = 'dist/hab_listas.js'; s = open(p).read(); Hh = json.loads(s[s.index('{'):s.rindex('}') + 1]); Hh['hsi'] = IDS
open(p, 'w').write('window.HAB_TIRAS = ' + json.dumps(Hh, ensure_ascii=False) + ';\n'); print('ok')
