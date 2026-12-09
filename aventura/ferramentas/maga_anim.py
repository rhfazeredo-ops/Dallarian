"""Animações da Ignara (Maga de Fogo) a partir das 4 vistas de cima do dono: as mãos de fogo são recortadas e movidas
(balanço ao andar, empurrão para a frente ao conjurar), o corpo balança e os pés aparecem andando. Saída: dist/img/maga_*.png"""
from PIL import Image, ImageDraw
import numpy as np, sys
from scipy import ndimage
sys.path.insert(0, 'gpt'); import build
a = np.array(Image.open('ref_ui/maga_cima.png').convert('RGB')).astype(int)
bg = np.array([203, 203, 202]); m = np.abs(a - bg).sum(2) > 30; m = ndimage.binary_opening(m, iterations=1)
segs = [(111, 504), (644, 1014), (1149, 1521), (1660, 2052)]   # baixo, esquerda, direita, cima
F = 0.118; S = 1 / F; C = 128; ROTA = [0, -90, 90, 180]
FW = [(0, 1), (-1, 0), (1, 0), (0, -1)]
figs = []
for i, (x0, x1) in enumerate(segs):
    sub = a[:, x0:x1 + 1]; mm = m[:, x0:x1 + 1]; ys = np.where(mm.any(1))[0]
    rgba = np.zeros(sub.shape[:2] + (4,), np.uint8); rgba[..., :3] = sub; rgba[..., 3] = mm * 255
    rgba = rgba[ys[0]:ys[-1] + 1]; hl = np.load(f'/tmp/hand{i}.npy')
    figs.append((rgba, hl))
PAD = 60
def compose(i, off1, off2, body=(0, 0)):
    rgba, hl = figs[i]; h, w = hl.shape
    out = np.zeros((h + 2 * PAD, w + 2 * PAD, 4), np.uint8)
    base = rgba.copy(); base[hl > 0, 3] = 0
    by, bx = int(round(body[1] * S)), int(round(body[0] * S))
    out[PAD + by:PAD + by + h, PAD + bx:PAD + bx + w][base[..., 3] > 0] = base[base[..., 3] > 0]
    for k, off in ((1, off1), (2, off2)):
        oy, ox = int(round(off[1] * S)), int(round(off[0] * S)); msk = hl == k
        ys, xs = np.nonzero(msk); out[ys + PAD + oy, xs + PAD + ox] = rgba[ys, xs]
    return Image.fromarray(out)
def small(i, off1=(0, 0), off2=(0, 0), body=(0, 0)):
    return build.shrink(compose(i, off1, off2, body), F)
pants = (120, 40, 44); boots = (74, 44, 30)
def legs(step):
    L = Image.new('RGBA', (C, C)); d = ImageDraw.Draw(L); s = [0, 1, 0, -1][step % 4]
    for sd, ext in ((-1, 3 * s), (1, -3 * s)): build.leg_p(d, C // 2 + sd * 4, C // 2 + 10, 6 + ext, pants, boots)
    return L
REF = [small(i) for i in range(4)]
def cell(i, sp, step=None, extra=None):
    c = Image.new('RGBA', (C, C))
    if step is not None:
        lg = legs(step); c.alpha_composite(lg.rotate(ROTA[i], resample=Image.NEAREST) if ROTA[i] else lg)
    ref = REF[i]; dx = (sp.width - ref.width) // 2; dy = (sp.height - ref.height) // 2   # centraliza pelo tamanho do quadro parado
    c.alpha_composite(sp, (C // 2 - sp.width // 2, C // 2 - sp.height // 2))
    if extra: extra(c, i)
    return c
def bola(k):   # bola de fogo crescendo à frente das mãos (quadros de conjuração)
    def f(c, i):
        if k <= 0: return
        d = ImageDraw.Draw(c); fx, fy = FW[i]; x = C // 2 + fx * 22; y = C // 2 + fy * 22; r = 1 + k
        for col, rr in (((196, 40, 58), r + 2), ((255, 122, 26), r + 1), ((255, 208, 64), r), ((255, 244, 192), max(0, r - 2))):
            d.ellipse([x - rr, y - rr, x + rr, y + rr], fill=col + (255,))
    return f
def lat(i, v):   # deslocamento lateral (para dentro) de cada mão, em px do sprite pequeno
    fx, fy = FW[i]; return (-fy * v, fx * v) if True else (0, 0)
def sheet(n, fn):
    sh = Image.new('RGBA', (C * n, C * 4))
    for r in range(4):
        for f in range(n): sh.alpha_composite(fn(r, f), (f * C, r * C))
    return sh
# parado: as mãos sobem e descem 1 px fora de fase (chama "respirando")
idle = sheet(6, lambda r, f: cell(r, small(r, (0, [0, 0, 1, 1, 0, 0][f] * (1 if r in (0, 3) else 0)), (0, [1, 0, 0, 0, 1, 1][f] * (1 if r in (0, 3) else 0)), (0, 0))))
# andando: mãos balançam para a frente e para trás (contrárias), corpo sobe 1 px a cada passo
def walk(r, f):
    s = [0, 1.5, 3, 1.5, 0, -1.5, -3, -1.5][f % 8]; fx, fy = FW[r]
    return cell(r, small(r, (fx * s, fy * s), (-fx * s, -fy * s), (0, -1 if f % 4 in (1, 2) else 0)), step=f)
walkS = sheet(12, walk)
# conjurando: as duas mãos vão à frente, se juntam, a bola de fogo cresce e sai
def atk(r, f):
    k = [0, 2, 4, 5, 6, 4, 2, 0][f]; fx, fy = FW[r]; inn = [0, 1, 2, 3, 3, 2, 1, 0][f]
    a1 = (fx * k + (-fy) * inn, fy * k + fx * inn); a2 = (fx * k - (-fy) * inn, fy * k - fx * inn)
    return cell(r, small(r, a1, a2, (fx * (k // 2), fy * (k // 2))), extra=bola([0, 0, 1, 2, 3, 0, 0, 0][f]))
atkS = sheet(8, atk)
idle.save('dist/img/maga_idle.png', optimize=True); walkS.save('dist/img/maga_walk.png', optimize=True); atkS.save('dist/img/maga_attack.png', optimize=True)
pv = Image.new('RGBA', (C * 8, C * 3), (70, 110, 60, 255))
for f in range(8): pv.alpha_composite(walkS.crop((f * C, 0, f * C + C, C)), (f * C, 0)); pv.alpha_composite(atkS.crop((f * C, 0, f * C + C, C)), (f * C, C)); pv.alpha_composite(atkS.crop((f * C, 2 * C, f * C + C, 3 * C)), (f * C, 2 * C))
pv.crop((0, 0, C * 8, C * 3)).resize((C * 8 * 2 // 2, C * 3 * 2 // 2)).save('/tmp/maga_anim.png')
print('ok')
