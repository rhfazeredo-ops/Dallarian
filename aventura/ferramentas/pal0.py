"""Paladino — VISUAL INICIAL (colete de couro, túnica azul, marreta). Uma vista de cima do dono (fundo verde, de frente para baixo,
martelo atravessado na frente) -> pal0_idle/walk/attack. Direções por giro da mesma vista (como a druida); ataque = martelada
(corpo gira e avança, estrela de impacto), pés de pes.py. Uso: python3 gpt/pal0.py [F]"""
import sys, math, numpy as np
from PIL import Image, ImageDraw
from scipy import ndimage
sys.path.insert(0, 'gpt'); import build, pes
C = 128; F = float(sys.argv[1]) if len(sys.argv) > 1 else 0.056
a = np.array(Image.open('ref_ui/paladino_ini_cima.png').convert('RGB')).astype(int); r, g, b = a[..., 0], a[..., 1], a[..., 2]
verde = (g > 190) & (r < 90) & (b < 90) & (g - r > 120)
lab, n = ndimage.label(verde); bid = np.unique(np.concatenate([lab[0], lab[-1], lab[:, 0], lab[:, -1]]))
t = ndimage.sum(verde, lab, range(1, n + 1)); fundo = np.isin(lab, [i for i in bid if i] + list(1 + np.nonzero(t > 5000)[0]))
fig = ~fundo; borda = ndimage.binary_dilation(fundo, iterations=2) & fig
gfix = np.where(borda, np.minimum(g, np.maximum(r, b)), g); RGBA = np.dstack([r, gfix, b, fig * 255]).astype(np.uint8)
lf, nf = ndimage.label(fig); tf = ndimage.sum(fig, lf, range(1, nf + 1)); m = np.isin(lf, 1 + np.nonzero(tf > 2000)[0])
ys, xs = np.nonzero(m); sub = RGBA[ys.min():ys.max() + 1, xs.min():xs.max() + 1].copy(); sub[~m[ys.min():ys.max() + 1, xs.min():xs.max() + 1], 3] = 0
mm = sub[..., 3] > 0; d = ndimage.distance_transform_edt(mm); cy, cx = np.unravel_index(np.argmax(ndimage.gaussian_filter(d, 8)), d.shape)
h, w = sub.shape[:2]; S = int(max(cx, w - cx, cy, h - cy) * 2 + 40); q = np.zeros((S, S, 4), np.uint8); q[S // 2 - cy:S // 2 - cy + h, S // 2 - cx:S // 2 - cx + w] = sub
BASE = Image.fromarray(q)
KS = (0, 3, 1, 2); FW = [(0, 1), (-1, 0), (1, 0), (0, -1)]
SP = [build.shrink(Image.fromarray(np.rot90(q, k).copy()), F) for k in KS]
def cel(sp, dx=0, dy=0, ang=0):
    c = Image.new('RGBA', (C, C))
    if ang: sp = sp.rotate(ang, resample=Image.NEAREST, expand=True)
    c.alpha_composite(sp, (C // 2 - sp.width // 2 + int(dx), C // 2 - sp.height // 2 + int(dy))); return c
corpos = [cel(s) for s in SP]
legs = pes.fazer(corpos, C, lat=5, frente=-2, tras=-4, so_tras=False, cal=(96, 54, 28), bot=(140, 84, 44))
idle = Image.new('RGBA', (C * 6, C * 4)); walk = Image.new('RGBA', (C * 12, C * 4)); atk = Image.new('RGBA', (C * 8, C * 4))
for ri in range(4):
    fx, fy = FW[ri]
    for f in range(6): idle.alpha_composite(cel(SP[ri], 0, -1 if f in (2, 3) else 0), (f * C, ri * C))
    for f in range(12):
        c = Image.new('RGBA', (C, C)); c.alpha_composite(legs(ri, f)); c.alpha_composite(cel(SP[ri], 0, -1 if f % 3 == 1 else 0)); walk.alpha_composite(c, (f * C, ri * C))
    gi = [0, -14, -24, -8, 20, 14, 6, 0]; av = [0, -2, -3, 3, 7, 5, 2, 0]
    for f in range(8):
        c = cel(SP[ri], fx * av[f], fy * av[f], gi[f] * (1 if ri in (0, 1) else -1))
        if f == 4:
            dd = ImageDraw.Draw(c); x0, y0 = C // 2 + fx * 30 + fy * 14, C // 2 + fy * 30 - fx * 14
            for k in range(8):
                an = k * math.pi / 4; L = 11 if k % 2 == 0 else 6
                dd.line([(x0, y0), (x0 + math.cos(an) * L, y0 + math.sin(an) * L)], fill=(255, 236, 150, 255), width=2)
            dd.ellipse([x0 - 3, y0 - 3, x0 + 3, y0 + 3], fill=(255, 255, 255, 255))
        atk.alpha_composite(c, (f * C, ri * C))
idle.save('dist/img/pal0_idle.png', optimize=True); walk.save('dist/img/pal0_walk.png', optimize=True); atk.save('dist/img/pal0_attack.png', optimize=True)
print('ok', [s.size for s in SP])
