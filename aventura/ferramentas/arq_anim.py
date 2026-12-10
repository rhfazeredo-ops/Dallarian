"""Animações do arqueiro élfico a partir das 4 vistas de cima do dono (arco já armado): parado respira, andando aparecem os pés
e o corpo balança, atirando puxa a corda para trás e dá o tranco para a frente. Âncora = centro do cabelo, não do arco."""
from PIL import Image, ImageDraw
import numpy as np, sys
sys.path.insert(0, 'gpt'); import build
F = 0.132; C = 128; ROTA = [0, -90, 90, 180]; FW = [(0, 1), (-1, 0), (1, 0), (0, -1)]
SM, ANC = [], []
for k in ('down', 'left', 'right', 'up'):
    im = Image.open(f'ref_ui/arq_{k}.png').convert('RGBA'); a = np.array(im).astype(int)
    hair = (a[..., 3] > 0) & (a[..., 0] > 150) & (a[..., 1] < 90) & (a[..., 2] < 80)
    ys, xs = np.nonzero(hair); cy, cx = ys.mean(), xs.mean()
    sp = build.shrink(im, F); SM.append(sp); ANC.append((cx * sp.width / im.width, cy * sp.height / im.height))
# pés: bota marrom com punho dourado (como na arte de corpo inteiro do dono); passo para a frente sai do corpo,
# o de trás aparece atrás. O alcance vem da silhueta do corpo (sem o arco fino) em cada direção.
from scipy import ndimage
INK = (34, 18, 20, 255); CAL = (78, 28, 34, 255); OURO = (226, 176, 58, 255); OUR2 = (160, 110, 40, 255)
BOT = (104, 54, 32, 255); BOT2 = (140, 78, 44, 255); BOT0 = (70, 36, 24, 255)
def pe():
    im = Image.new('RGBA', (8, 13)); d = ImageDraw.Draw(im)
    d.rounded_rectangle([0, 0, 7, 12], 3, fill=INK)
    d.rectangle([1, 1, 6, 3], fill=CAL); d.rectangle([1, 4, 6, 5], fill=OURO); d.point((2, 4), fill=(255, 230, 140, 255)); d.line([(1, 5), (6, 5)], fill=OUR2)
    d.rounded_rectangle([1, 6, 6, 11], 2, fill=BOT); d.line([(2, 7), (2, 10)], fill=BOT2); d.line([(5, 8), (5, 11)], fill=BOT0)
    return im
PE = pe().resize((10, 16), Image.NEAREST)
def corpo_mask(i):
    c = Image.new('RGBA', (C, C)); sp = SM[i]; ax, ay = ANC[i]; c.alpha_composite(sp, (int(round(C / 2 - ax)), int(round(C / 2 - ay))))
    return ndimage.binary_erosion(np.array(c)[..., 3] > 0, iterations=2)
def alcance(i, lat, sinal):
    m = corpo_mask(i); fx, fy = FW[i]; px, py = -fy, fx; best = 0
    for t in range(1, 50):
        x = round(C / 2 + px * lat + fx * t * sinal); y = round(C / 2 + py * lat + fy * t * sinal)
        if 0 <= x < C and 0 <= y < C and m[y, x]: best = t
    return best
REACH = [[(alcance(i, l, 1), alcance(i, l, -1)) for l in (-5, 5)] for i in range(4)]
def legs(i, step):
    L = Image.new('RGBA', (C, C)); s = [0, 1, 0, -1][step % 4]
    if s == 0: return L
    fx, fy = FW[i]; px, py = -fy, fx; p = PE.rotate(ROTA[i], resample=Image.NEAREST, expand=True)
    for k, lat in enumerate((-5, 5)):
        fr, bk = REACH[i][k]; frente = (s > 0) == (k == 0)
        t = fr + 4 if frente else -(bk + 3)
        x = C / 2 + px * lat + fx * t; y = C / 2 + py * lat + fy * t
        L.alpha_composite(p, (int(round(x - p.width / 2)), int(round(y - p.height / 2))))
    return L
sys.path.insert(0, 'gpt'); import pes
def _rest(i):
    c = Image.new('RGBA', (C, C)); sp = SM[i]; ax, ay = ANC[i]; c.alpha_composite(sp, (int(round(C / 2 - ax)), int(round(C / 2 - ay)))); return c
legs = pes.fazer([_rest(i) for i in range(4)], C, lat=5, frente=-4, tras=-4, so_tras=True)   # só a ponta das botas sai de baixo do corpo (o arco fica por cima)
def cell(i, dx=0, dy=0, step=None):
    c = Image.new('RGBA', (C, C))
    if step is not None: c.alpha_composite(legs(i, step))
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
