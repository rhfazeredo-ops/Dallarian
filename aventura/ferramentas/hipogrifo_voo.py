"""Hipogrifo de viagem (2 folhas do dono: a 2ª tem as asas descendo na 5ª pose). Baseado na mantícora.
Uso: python3 gpt/hipogrifo_voo.py ref/montarias/hipogrifo_voo1.png ref/montarias/hipogrifo_voo2.png
Mantícora de viagem (arte do dono: 5 poses vistas de cima, cabeça para baixo, fundo verde) -> img/mantic.png no mesmo formato do grifo2
(6 células de 320 px): 0 parada de sela (asas fechadas), 1 asas descendo à frente, 2 asas subindo, 3 asas abertas, 4 asas descendo, 5 planando.
Âncora: sela no centro da célula (o herói senta no meio). Uso: python3 gpt/manticora_voo.py ref_ui/manticora_voo.png"""
import sys, numpy as np
from PIL import Image
from scipy import ndimage
CEL, S = 320, .5
poses = []
for ARQ in sys.argv[1:3]:
    a = np.array(Image.open(ARQ).convert('RGB')).astype(int); r, g, b = a[..., 0], a[..., 1], a[..., 2]
    verde = (g > 150) & (g > r + 60) & (g > b + 60); m = ndimage.binary_opening(~verde, iterations=2)
    lab, n = ndimage.label(m); tam = ndimage.sum(m, lab, range(1, n + 1)); ids = [i + 1 for i in np.argsort(-tam)[:5]]
    comps = sorted([(np.nonzero(lab == i)[1].min(), i) for i in ids])
    for _, i in comps:
        ys, xs = np.nonzero(lab == i); y0, y1, x0, x1 = ys.min(), ys.max(), xs.min(), xs.max()
        mk = (lab == i)[y0:y1 + 1, x0:x1 + 1]; sub = a[y0:y1 + 1, x0:x1 + 1].copy()
        sp = mk & ~ndimage.binary_erosion(mk, iterations=3) & (sub[..., 1] > (sub[..., 0] + sub[..., 2]) / 2 + 20)   # só na borda (a sela é verde de verdade); sub[..., 1][sp] = ((sub[..., 0] + sub[..., 2]) // 2)[sp]   # tira o verde da borda
        cx = (x1 - x0) / 2; banda = mk[:, int(cx - 40):int(cx + 40)]; nariz = np.nonzero(banda.any(1))[0].max()
        sela_y = nariz * .49   # sela a meio caminho da cauda ao focinho
        im = Image.fromarray(np.dstack([np.clip(sub, 0, 255), mk * 255]).astype(np.uint8))
        im = im.resize((round(im.width * S), round(im.height * S)), Image.LANCZOS); q = np.array(im); q[..., 3] = np.where(q[..., 3] > 110, 255, 0)
        poses.append((Image.fromarray(q), cx * S, sela_y * S))
ORD = [1, 9, 2, 3, 4, 3]   # 0 parado em pé, 1 asas descendo (folha 2), 2 subindo, 3 abertas, 4 meio, 5 planando   # parada de sela, asas à frente, subindo, abertas, descendo, planando
out = Image.new('RGBA', (CEL * 6, CEL))
for k, p in enumerate(ORD):
    im, cx, sy = poses[p]; out.alpha_composite(im, (int(k * CEL + CEL / 2 - cx), int(CEL / 2 - sy)))
out.save('dist/img/hipo.png'); print('ok', [p[0].size for p in poses])
