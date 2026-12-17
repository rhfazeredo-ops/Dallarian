"""Montarias em alta (pedido do dono: estavam com qualidade ruim). O jogo desenhava a folha de 128 px ampliada 1,5x; agora cada montaria
tem a sua folha img/mt/mt<N>.png com células de 192 (desenhada 1:1), feita direto das artes do dono em alta.
Mesmo lugar e mesmo tamanho na tela que a folha antiga (posição medida no img/montarias.png). 4 direções = a vista de cima girada.
Coluna 0 parado, 1-8 passada (poses do dono quando há, + ginga/sobe-desce). Uso: python3 gpt/montarias_hd.py"""
import math, numpy as np
from PIL import Image
from scipy import ndimage
C0, C, K = 128, 192, 1.5
OLD = np.array(Image.open('dist/img/montarias.png').convert('RGBA'))
def chave(a):
    r, g, b = a[..., 0].astype(int), a[..., 1].astype(int), a[..., 2].astype(int); return (g > 140) & (g > r + 60) & (g > b + 60)
def limpa(sub, m):
    a = sub.copy(); sp = m & ~ndimage.binary_erosion(m, iterations=2) & (a[..., 1].astype(int) > (a[..., 0].astype(int) + a[..., 2]) // 2 + 15)
    a[..., 1][sp] = ((a[..., 0].astype(int) + a[..., 2]) // 2)[sp]; return np.dstack([a[..., :3], m * 255]).astype(np.uint8)
def pecas(path, minimo=15000):
    a = np.array(Image.open(path).convert('RGB')); m = ndimage.binary_opening(~chave(a), iterations=2); lab, n = ndimage.label(m)
    t = ndimage.sum(m, lab, range(1, n + 1)); out = []
    for i in np.nonzero(t > minimo)[0] + 1:
        sl = ndimage.find_objects((lab == i).astype(int))[0]
        out.append((sl[0].start, sl[1].start, Image.fromarray(limpa(a[sl], lab[sl] == i))))
    return out
def grade(path, rows, cols):
    a = np.array(Image.open(path).convert('RGB')); H, W = a.shape[:2]; g = []
    for r in range(rows):
        lin = []
        for c in range(cols):
            sub = a[int(r * H / rows):int((r + 1) * H / rows), int(c * W / cols):int((c + 1) * W / cols)]; m = ndimage.binary_opening(~chave(sub), iterations=2)
            lab, n = ndimage.label(m); k = 1 + np.argmax(ndimage.sum(m, lab, range(1, n + 1))); m = lab == k; ys, xs = np.nonzero(m)
            lin.append(Image.fromarray(limpa(sub[ys.min():ys.max() + 1, xs.min():xs.max() + 1], m[ys.min():ys.max() + 1, xs.min():xs.max() + 1])))
        g.append(lin)
    return g
def velho(mt):   # caixa do corpo na folha antiga (direção baixo, parado), em px da célula de 128
    c = OLD[mt * 4 * C0:(mt * 4 + 1) * C0, 0:C0, 3] > 0; ys, xs = np.nonzero(c); return xs.min(), ys.min(), xs.max() + 1, ys.max() + 1
def poe(im, box):   # mesma caixa da folha antiga, 1,5x
    x0, y0, x1, y1 = [v * K for v in box]; h = y1 - y0; f = h / im.height; w = round(im.width * f)
    q = np.array(im.resize((max(1, w), max(1, round(h))), Image.LANCZOS)); q[..., 3] = np.where(q[..., 3] > 110, 255, 0)
    cel = Image.new('RGBA', (C, C)); cel.alpha_composite(Image.fromarray(q), (round((x0 + x1) / 2 - w / 2), round(y0))); return cel
def mexe(cel, ri, f):   # ginga só com deslocamento de pixel inteiro (sem girar/reamostrar: girar borrava a passada)
    fa = f / 8 * 2 * math.pi; s = math.sin(fa); fx, fy = [(0, 1), (-1, 0), (1, 0), (0, -1)][ri]
    dx = round(fx * 1.4 * math.cos(2 * fa) - fy * 1.0 * s); dy = round(fy * 1.4 * math.cos(2 * fa) + fx * 1.0 * s) - round(abs(s))
    out = Image.new('RGBA', (C, C)); out.alpha_composite(cel, (dx, dy)) if dx >= 0 and dy >= 0 else out.paste(cel, (dx, dy), cel); return out
ROT = [0, -90, 90, 180]; PASSO = [1, 1, 0, 0, 2, 2, 0, 0]
def folha(mt, poses):
    box = velho(mt); cels = [poe(p, box) for p in poses]; out = Image.new('RGBA', (C * 9, C * 4))
    for ri, rot in enumerate(ROT):
        R = [c.rotate(rot, resample=Image.BICUBIC, center=(C / 2, C / 2)) if rot else c for c in cels]
        R = [Image.fromarray(np.dstack([np.array(r)[..., :3], np.where(np.array(r)[..., 3] > 120, 255, 0)]).astype(np.uint8)) for r in R]
        out.alpha_composite(R[0], (0, ri * C))
        for f in range(8): out.alpha_composite(mexe(R[PASSO[f]] if len(R) == 3 else R[0], ri, f), ((1 + f) * C, ri * C))
    out.save(f'dist/img/mt/mt{mt}.png'); print('mt', mt, box)
# cavalos: folha 3x4 (linhas branco, negro, alazão, caramelo; colunas parado, passo, retrato) -> mt0 caramelo, mt1 alazão, mt2 negro, mt3 branco
cv = sorted(pecas('ref_ui/cavalos.png', 2000), key=lambda t: (round(t[0] / 300), t[1])); rows = [cv[i * 3:i * 3 + 3] for i in range(4)]
for mt, ri in enumerate([3, 2, 1, 0]):
    p0, p1 = rows[ri][0][2], rows[ri][1][2]; folha(mt, [p0, p1, p1.transpose(Image.FLIP_LEFT_RIGHT)])
tg = grade('../dallarian/aventura/ref/montarias/tigres_dono.png', 4, 4)
for k in range(4): folha(4 + k, tg[k][:3])
for base, ref in ((8, 'ref_ui/aves_sol.png'), (12, 'ref_ui/lobos_gor.png')):
    ps = [p for _, _, p in sorted(pecas(ref, 20000), key=lambda t: t[1])]
    for k in range(4): folha(base + k, [ps[k]])
