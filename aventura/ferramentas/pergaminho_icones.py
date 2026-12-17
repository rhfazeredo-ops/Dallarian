"""Ícones dos pergaminhos (arte do dono, fundo verde): img/pgi.png = tira de 2 células de 96 px: pg_item (enrolado, bolsa) e pg_aberto (aberto, aba Lendas)."""
import json, numpy as np
from PIL import Image
from scipy import ndimage
a = np.array(Image.open('../dallarian/aventura/ref/pergaminhos_dono.png').convert('RGBA')).astype(int)
r, g, b = a[..., 0], a[..., 1], a[..., 2]; verde = (g > 150) & (g > r + 60) & (g > b + 60)
m = ~verde; m = ndimage.binary_opening(m, iterations=1); lab, n = ndimage.label(m); tam = ndimage.sum(m, lab, range(1, n + 1))
grandes = sorted([i + 1 for i in np.argsort(tam)[-2:]], key=lambda k: ndimage.find_objects(lab)[k - 1][1].start)
o = a.copy(); o[..., 3] = 0
for k in grandes: o[ndimage.binary_fill_holes(lab == k) & ~verde, 3] = 255
gg = np.minimum(o[..., 1], np.maximum(o[..., 0], o[..., 2]) + 10); o[..., 1] = np.where(o[..., 3] > 0, gg, o[..., 1])   # tira o reflexo verde da borda
im = Image.fromarray(o.astype(np.uint8)); tira = Image.new('RGBA', (192, 96))
for i, k in enumerate(grandes):
    sl = ndimage.find_objects(lab)[k - 1]; c = im.crop((sl[1].start, sl[0].start, sl[1].stop, sl[0].stop)); s = 92 / max(c.size)
    c = c.resize((max(1, round(c.width * s)), max(1, round(c.height * s))), Image.BOX); q = np.array(c); q[..., 3] = np.where(q[..., 3] > 128, 255, 0)
    c = Image.fromarray(q); tira.alpha_composite(c, (i * 96 + (96 - c.width) // 2, (96 - c.height) // 2))
tira.save('dist/img/pgi.png')
p = 'dist/hab_listas.js'; t = open(p).read(); H = json.loads(t[t.index('{'):t.rindex('}') + 1]); H['pgi'] = ['pg_item', 'pg_aberto']
open(p, 'w').write('window.HAB_TIRAS = ' + json.dumps(H, ensure_ascii=False) + ';\n'); print('ok')
