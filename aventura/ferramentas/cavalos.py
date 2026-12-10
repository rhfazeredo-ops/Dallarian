# Cavalos do dono (folha ChatGPT 3x4 com fundo verde) -> img/montarias.png (4 pelagens x 4 direções x 3 quadros, célula 128)
# e retratos -> ícones das rédeas em img/ico2.png (células 0..3, dentro da moldura de pedra)
import sys, numpy as np
from PIL import Image
from scipy import ndimage
SRC = sys.argv[1] if len(sys.argv) > 1 else '../ref_ui/cavalos.png'
DIST = '../dist/img/'
g = np.array(Image.open(SRC).convert('RGB')).astype(int)
r, gg, b = g[..., 0], g[..., 1], g[..., 2]
verde = (gg > 150) & (gg - r > 60) & (gg - b > 60)
rgba = np.dstack([g, np.where(verde, 0, 255)]).astype(np.uint8)
# despill: borda esverdeada vira o vizinho
lab, n = ndimage.label(~verde)
objs = [(s, i + 1) for i, s in enumerate(ndimage.find_objects(lab)) if (s[0].stop - s[0].start) * (s[1].stop - s[1].start) > 2000]
objs.sort(key=lambda o: (round(o[0][0].start / 300), o[0][1].start))
rows = [objs[i * 3:i * 3 + 3] for i in range(4)]   # linhas: branco, negro, alazão, caramelo
ORDEM = [3, 2, 1, 0]   # mt0 caramelo, mt1 alazão, mt2 negro, mt3 branco
def recorte(s, k, cx, top, w, h):
    m = (lab == k)
    im = Image.fromarray(np.where(m[..., None], rgba, 0).astype(np.uint8))
    return im.crop((cx - w // 2, top, cx + w // 2, top + h))
def reduz(im, f):
    w, h = im.size; a = np.array(im).astype(float); al = a[..., 3:] / 255
    pm = Image.fromarray(np.dstack([a[..., :3] * al, al * 255]).astype(np.uint8))
    sm = np.array(pm.resize((round(w * f), round(h * f)), Image.BOX)).astype(float)
    al2 = sm[..., 3:] / 255; rgb = np.where(al2 > 0, sm[..., :3] / np.maximum(al2, 1e-3), 0)
    return Image.fromarray(np.dstack([np.clip(rgb, 0, 255), np.where(al2[..., 0] > .5, 255, 0)]).astype(np.uint8))
C = 128; F = 0.197
sheet = Image.new('RGBA', (C * 3, C * 16))
ROTA = {0: 0, 1: -90, 2: 90, 3: 180}   # down, left, right, up
port = []
for mt, ri in enumerate(ORDEM):
    (s0, k0), (s1, k1), (s2, k2) = rows[ri]
    top = s0[0].start - 6; H = 345; W = 170
    cx0 = (s0[1].start + s0[1].stop) // 2
    cx1 = cx0 + (s1[1].start - s0[1].start)          # corpo do passo alinhado pela borda esquerda
    parado = reduz(recorte(s0, k0, cx0, top, W, H), F)
    passo = reduz(recorte(s1, k1, cx1, top, W, H), F)
    frs = [parado, passo, passo.transpose(Image.FLIP_LEFT_RIGHT)]
    for d in range(4):
        for fi, im in enumerate(frs):
            cell = Image.new('RGBA', (C, C)); w, h = im.size
            cell.alpha_composite(im, (C // 2 - w // 2, 62 - round(.44 * h)))
            if ROTA[d]: cell = cell.rotate(ROTA[d], resample=Image.NEAREST)
            sheet.alpha_composite(cell, (fi * C, (mt * 4 + d) * C))
    port.append(Image.fromarray(rgba).crop((s2[1].start, s2[0].start, s2[1].stop, s2[0].stop)))
sheet.save(DIST + 'montarias.png', optimize=True)
# ícones das rédeas: retrato dentro da moldura (interior 3..28)
ico = Image.open(DIST + 'ico2.png').convert('RGBA'); a = np.array(ico)
fundo = a[:, 128:160].copy()
ok = np.isin(fundo[..., 0], [23, 35, 29, 12])
fundo[3:29, 3:29][~ok[3:29, 3:29]] = (23, 19, 31, 255)
for i, p in enumerate(port):
    w, h = p.size; f = 27 / w; q = reduz(p, f)
    cel = Image.fromarray(fundo.copy()); interior = Image.new('RGBA', (26, 26))
    interior.alpha_composite(q, (0, 26 - q.size[1]) if q.size[1] <= 26 else (0, 0)) if q.size[1] <= 26 else interior.alpha_composite(q.crop((0, 0, 26, 26)))
    cel.alpha_composite(interior.crop((0, 0, 26, 26)), (3, 3))
    ico.paste(cel, (i * 32, 0))
ico.save(DIST + 'ico2.png', optimize=True)
print('ok', sheet.size)
