"""Grifo com a ARTE DO DONO: 6 poses de voo vistas de cima (cabeça para baixo) numa faixa com fundo verde →
img/grifo2.png (6 células de 320 px). Quadros: 0 asas fechadas (parado / pouso), 1 asas descendo à frente, 2 asas em cima,
3 asas abertas, 4 asas embaixo, 5 planando. O jogo bate as asas com [2,3,4,1] e plana com o 5.
Âncora: ponta da cauda no topo e centro do corpo pelos amarelos (bico e patas, simétricos).
Uso: python3 gpt/grifo_voo.py gpt/in/grifo_voo.png"""
import sys, numpy as np, cv2
from PIL import Image
CEL, S = 320, .5
a = np.array(Image.open(sys.argv[1]).convert('RGB')).astype(int); r, g, b = a[..., 0], a[..., 1], a[..., 2]
m = ~((g > 140) & (g > r + 60) & (g > b + 60))
m = cv2.morphologyEx(m.astype(np.uint8), cv2.MORPH_OPEN, np.ones((3, 3), np.uint8))
n, lab, st, cen = cv2.connectedComponentsWithStats(m, 8)
big = [i for i in range(1, n) if st[i, cv2.CC_STAT_AREA] > 5000]; big.sort(key=lambda i: st[i, cv2.CC_STAT_LEFT])
assert len(big) == 6, len(big)
out = Image.new('RGBA', (CEL * 6, CEL))
for k, i in enumerate(big):
    x, y, w, h = st[i, :4]; mk = lab[y:y + h, x:x + w] == i
    sub = a[y:y + h, x:x + w].copy(); sp = mk & (sub[..., 1] > (sub[..., 0] + sub[..., 2]) / 2 + 20); sub[..., 1][sp] = ((sub[..., 0] + sub[..., 2]) // 2)[sp]
    amar = mk & (sub[..., 0] > 200) & (sub[..., 1] > 140) & (sub[..., 2] < 90); amar[: int(h * .6)] = False
    cxs = np.nonzero(amar)[1].mean() if amar.any() else w / 2
    im = Image.fromarray(np.dstack([np.clip(sub, 0, 255), mk * 255]).astype(np.uint8))
    im = im.resize((round(w * S), round(h * S)), Image.LANCZOS); q = np.array(im); q[..., 3] = np.where(q[..., 3] > 110, 255, 0); im = Image.fromarray(q)
    out.alpha_composite(im, (k * CEL + int(CEL / 2 - cxs * S), 62))   # cauda em y=62 → corpo (cauda→bico ~200 px) centrado na célula
out.save('dist/img/grifo2.png', optimize=True)
p = Image.new('RGBA', out.size, (70, 100, 140, 255)); p.alpha_composite(out); p.resize((CEL * 3, CEL // 2)).save('/tmp/grifo_prev.png')
print('ok', out.size)
