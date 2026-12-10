"""Animações do Mago Arcano (elfo sangrento; recorte do gpt/arcano_cortar.py). Base: as da Ignara (Maga de Fogo) a partir das 4 vistas de cima do dono: as mãos de fogo são recortadas e movidas
(balanço ao andar, empurrão para a frente ao conjurar), o corpo balança e os pés aparecem andando. Saída: dist/img/maga_*.png"""
from PIL import Image, ImageDraw
import numpy as np, sys
from scipy import ndimage
sys.path.insert(0, 'gpt'); import build
F = 0.056; S = 1 / F; C = 128; ROTA = [0, -90, 90, 180]
FW = [(0, 1), (-1, 0), (1, 0), (0, -1)]
# recorte e mãos vêm do gpt/maga_cortar.py (folha nova do dono, vista de cima a 90°)
Z = np.load('ref_ui/arcano_recorte.npz'); figs = [(Z[f'fig{i}'], np.zeros_like(Z[f'mao{i}'])) for i in range(4)]   # mãos presas ao corpo (mover separado deixava as mãos soltas)
PAD = 170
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
import pes
REF = [small(i) for i in range(4)]
def _rest(i):
    c = Image.new('RGBA', (C, C)); sp = REF[i]; c.alpha_composite(sp, (C // 2 - sp.width // 2, C // 2 - sp.height // 2)); return c
legs = pes.fazer([_rest(i) for i in range(4)], C, lat=5, frente=-4, tras=-4, so_tras=True, cal=(70, 30, 60), bot=(90, 52, 36))   # só a pontinha das botas aparece sob o vestido
def cell(i, sp, step=None, extra=None):
    c = Image.new('RGBA', (C, C))
    if step is not None:
        c.alpha_composite(legs(i, step))
    ref = REF[i]; dx = (sp.width - ref.width) // 2; dy = (sp.height - ref.height) // 2   # centraliza pelo tamanho do quadro parado
    c.alpha_composite(sp, (C // 2 - sp.width // 2, C // 2 - sp.height // 2))
    if extra: extra(c, i)
    return c
def bola(k):   # bola de fogo crescendo à frente das mãos (quadros de conjuração)
    def f(c, i):
        if k <= 0: return
        d = ImageDraw.Draw(c); fx, fy = FW[i]; x = C // 2 + fx * 22; y = C // 2 + fy * 22; r = 1 + k
        for col, rr in (((70, 20, 120), r + 2), ((150, 60, 230), r + 1), ((200, 130, 255), r), ((245, 225, 255), max(0, r - 2))):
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
idle.save('dist/img/arc_idle.png', optimize=True); walkS.save('dist/img/arc_walk.png', optimize=True); atkS.save('dist/img/arc_attack.png', optimize=True)
pv = Image.new('RGBA', (C * 8, C * 3), (70, 110, 60, 255))
for f in range(8): pv.alpha_composite(walkS.crop((f * C, 0, f * C + C, C)), (f * C, 0)); pv.alpha_composite(atkS.crop((f * C, 0, f * C + C, C)), (f * C, C)); pv.alpha_composite(atkS.crop((f * C, 2 * C, f * C + C, 3 * C)), (f * C, 2 * C))
pv.crop((0, 0, C * 8, C * 3)).resize((C * 8 * 2 // 2, C * 3 * 2 // 2)).save('/tmp/arc_anim.png')
print('ok')
