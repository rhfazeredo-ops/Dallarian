"""Animações do arqueiro élfico a partir das 4 vistas de cima do dono (arco já armado): parado respira, andando aparecem os pés
e o corpo balança, atirando puxa a corda para trás e dá o tranco para a frente. Âncora = centro do cabelo, não do arco."""
from PIL import Image, ImageDraw
import numpy as np, sys
sys.path.insert(0, 'gpt'); import build
F = 0.118; C = 128; ROTA = [0, -90, 90, 180]; FW = [(0, 1), (-1, 0), (1, 0), (0, -1)]
SM, ANC = [], []
for k in ('down', 'left', 'right', 'up'):
    im = Image.open(f'ref_ui/arq_{k}.png').convert('RGBA'); a = np.array(im).astype(int)
    hair = (a[..., 3] > 0) & (a[..., 0] > 150) & (a[..., 1] < 90) & (a[..., 2] < 80)
    ys, xs = np.nonzero(hair); cy, cx = ys.mean(), xs.mean()
    sp = build.shrink(im, F); SM.append(sp); ANC.append((cx * sp.width / im.width, cy * sp.height / im.height))
pants = (70, 30, 28); boots = (84, 50, 30)
def legs(step):
    L = Image.new('RGBA', (C, C)); d = ImageDraw.Draw(L); s = [0, 1, 0, -1][step % 4]
    for sd, ext in ((-1, 3 * s), (1, -3 * s)): build.leg_p(d, C // 2 + sd * 4, C // 2 + 10, 6 + ext, pants, boots)
    return L
def cell(i, dx=0, dy=0, step=None):
    c = Image.new('RGBA', (C, C))
    if step is not None: lg = legs(step); c.alpha_composite(lg.rotate(ROTA[i], resample=Image.NEAREST) if ROTA[i] else lg)
    sp = SM[i]; ax, ay = ANC[i]; c.alpha_composite(sp, (int(round(C / 2 - ax + dx)), int(round(C / 2 - ay + dy))))
    return c
def sheet(n, fn):
    sh = Image.new('RGBA', (C * n, C * 4))
    for r in range(4):
        for f in range(n): sh.alpha_composite(fn(r, f), (f * C, r * C))
    return sh
idle = sheet(6, lambda r, f: cell(r, 0, [0, 0, 1, 1, 1, 0][f]))
walk = sheet(12, lambda r, f: cell(r, [0, 1, 0, -1][f % 4] if r in (0, 3) else 0, [0, 1, 0, 1][f % 4] if r in (1, 2) else [0, -1, 0, -1][f % 4] * 0, step=f))
def atk(r, f):
    k = [0, -1, -2, -3, 2, 1, 0, 0][f]; fx, fy = FW[r]; return cell(r, fx * k, fy * k)
attack = sheet(8, atk)
idle.save('dist/img/arq_idle.png', optimize=True); walk.save('dist/img/arq_walk.png', optimize=True); attack.save('dist/img/arq_attack.png', optimize=True)
pv = Image.new('RGBA', (C * 4, C), (70, 110, 60, 255))
for r in range(4): pv.alpha_composite(idle.crop((0, r * C, C, r * C + C)), (r * C, 0))
pv.resize((C * 8, C * 2), Image.NEAREST).save('/tmp/arq.png'); print([s.size for s in SM])
