"""Paladino novo do dono (4 vistas de cima: baixo, cima, esquerda, direita; fundo verde) -> paladino_idle/walk/attack.
Mesmo tamanho dos outros heróis, mesma passada curta (pes.py so_tras), ataque = martelada (corpo gira e avança, estrela de impacto)."""
import sys, math, numpy as np
from PIL import Image, ImageDraw
from scipy import ndimage
sys.path.insert(0, 'gpt'); import build, pes
C = 128; F = float(sys.argv[1]) if len(sys.argv) > 1 else 0.075
a = np.array(Image.open('ref_ui/paladino_cima.png').convert('RGB')).astype(int); r, g, b = a[..., 0], a[..., 1], a[..., 2]
verde = (g > 190) & (r < 90) & (b < 90) & (g - r > 120)
lab, n = ndimage.label(verde); bid = np.unique(np.concatenate([lab[0], lab[-1], lab[:, 0], lab[:, -1]]))
t = ndimage.sum(verde, lab, range(1, n + 1)); fundo = np.isin(lab, [i for i in bid if i] + list(1 + np.nonzero(t > 5000)[0]))
fig = ~fundo; borda = ndimage.binary_dilation(fundo, iterations=2) & fig
gfix = np.where(borda, np.minimum(g, np.maximum(r, b)), g); RGBA = np.dstack([r, gfix, b, fig * 255]).astype(np.uint8)
lf, nf = ndimage.label(fig); tf = ndimage.sum(fig, lf, range(1, nf + 1))
grandes = sorted([i + 1 for i in np.nonzero(tf > 20000)[0]], key=lambda k: np.nonzero(lf == k)[1].mean())
vistas = []
for k in grandes[:4]:
    m = lf == k; ys, xs = np.nonzero(m); sub = RGBA[ys.min():ys.max() + 1, xs.min():xs.max() + 1].copy(); sub[~m[ys.min():ys.max() + 1, xs.min():xs.max() + 1], 3] = 0
    vistas.append(sub)
ORD = [0, 2, 3, 1]   # imagem: baixo, cima, esquerda, direita -> jogo: baixo, esquerda, direita, cima
# centro de cada vista = centro do CORPO (sem o martelo): pega o maior "miolo" da figura
def centro_corpo(sub):
    m = sub[..., 3] > 0; d = ndimage.distance_transform_edt(m); y, x = np.unravel_index(np.argmax(ndimage.gaussian_filter(d, 8)), d.shape); return x, y
SP = []
for i in ORD:
    sub = vistas[i]; cx, cy = centro_corpo(sub); h, w = sub.shape[:2]; S = int(max(cx, w - cx, cy, h - cy) * 2 + 20)
    sq = np.zeros((S, S, 4), np.uint8); oy, ox = S // 2 - cy, S // 2 - cx; sq[oy:oy + h, ox:ox + w] = sub
    SP.append(build.shrink(Image.fromarray(sq), F))
FW = [(0, 1), (-1, 0), (1, 0), (0, -1)]
def cel(sp, dx=0, dy=0, ang=0):
    c = Image.new('RGBA', (C, C))
    if ang: sp = sp.rotate(ang, resample=Image.NEAREST, expand=True)
    c.alpha_composite(sp, (C // 2 - sp.width // 2 + int(dx), C // 2 - sp.height // 2 + int(dy))); return c
corpos = [cel(s) for s in SP]
legs = pes.fazer(corpos, C, lat=5, frente=-4, tras=-4, so_tras=True, cal=(40, 50, 110), bot=(110, 80, 40))
idle = Image.new('RGBA', (C * 6, C * 4)); walk = Image.new('RGBA', (C * 12, C * 4)); atk = Image.new('RGBA', (C * 8, C * 4))
for ri in range(4):
    fx, fy = FW[ri]
    for f in range(6): idle.alpha_composite(cel(SP[ri], 0, -1 if f in (2, 3) else 0), (f * C, ri * C))
    for f in range(12):
        c = Image.new('RGBA', (C, C)); c.alpha_composite(legs(ri, f)); c.alpha_composite(cel(SP[ri], 0, -1 if f % 4 in (1, 2) else 0)); walk.alpha_composite(c, (f * C, ri * C))
    gi = [0, -14, -24, -8, 20, 14, 6, 0]; av = [0, -2, -3, 3, 7, 5, 2, 0]
    for f in range(8):
        c = cel(SP[ri], fx * av[f], fy * av[f], gi[f] * (1 if ri in (0, 1) else -1))
        if f == 4:   # estrela de impacto da martelada
            d = ImageDraw.Draw(c); x0, y0 = C // 2 + fx * 30, C // 2 + fy * 30
            for k in range(8):
                an = k * math.pi / 4; L = 11 if k % 2 == 0 else 6
                d.line([(x0, y0), (x0 + math.cos(an) * L, y0 + math.sin(an) * L)], fill=(255, 236, 150, 255), width=2)
            d.ellipse([x0 - 3, y0 - 3, x0 + 3, y0 + 3], fill=(255, 255, 255, 255))
        atk.alpha_composite(c, (f * C, ri * C))
idle.save('dist/img/paladino_idle.png', optimize=True); walk.save('dist/img/paladino_walk.png', optimize=True); atk.save('dist/img/paladino_attack.png', optimize=True)
m = np.array(walk)[:C, :C, 3] > 0; ys, xs = np.nonzero(m); print('ok', ys.max() - ys.min() + 1, xs.max() - xs.min() + 1, int(m.sum()), [s.size for s in SP])
