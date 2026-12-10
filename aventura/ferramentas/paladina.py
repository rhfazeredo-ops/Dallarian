"""Paladina (elfa de espada e escudo, 1 vista de cima olhando para baixo, fundo verde) -> pld_idle/walk/attack; as 4 direções saem girando a vista.
Mesmo tamanho dos outros heróis, mesma passada curta (pes.py so_tras), ataque = martelada (corpo gira e avança, estrela de impacto)."""
import sys, math, numpy as np
from PIL import Image, ImageDraw
from scipy import ndimage
sys.path.insert(0, 'gpt'); import build, pes
C = 128; F = float(sys.argv[1]) if len(sys.argv) > 1 else 0.075
a = np.array(Image.open('ref_ui/paladina_cima.png').convert('RGB')).astype(int); r, g, b = a[..., 0], a[..., 1], a[..., 2]
verde = (g > 190) & (r < 90) & (b < 90) & (g - r > 120)
lab, n = ndimage.label(verde); bid = np.unique(np.concatenate([lab[0], lab[-1], lab[:, 0], lab[:, -1]]))
t = ndimage.sum(verde, lab, range(1, n + 1)); fundo = np.isin(lab, [i for i in bid if i] + list(1 + np.nonzero(t > 5000)[0]))
fig = ~fundo; borda = ndimage.binary_dilation(fundo, iterations=2) & fig
gfix = np.where(borda, np.minimum(g, np.maximum(r, b)), g); RGBA = np.dstack([r, gfix, b, fig * 255]).astype(np.uint8)
lf, nf = ndimage.label(fig); tf = ndimage.sum(fig, lf, range(1, nf + 1)); m = np.isin(lf, 1 + np.nonzero(tf > 2000)[0])
ys, xs = np.nonzero(m); sub = RGBA[ys.min():ys.max() + 1, xs.min():xs.max() + 1].copy(); sub[~m[ys.min():ys.max() + 1, xs.min():xs.max() + 1], 3] = 0
X0, Y0 = xs.min(), ys.min()   # canto do recorte na imagem original
# v2 (10/12): tira as placas das pernas (ficavam paradas, pareciam pés) — os pés animados de pes.py fazem a passada
for (x0, y0, x1, y1) in [(620, 575, 715, 700), (795, 575, 882, 700)]: sub[max(0, y0 - Y0):y1 - Y0, max(0, x0 - X0):x1 - X0, 3] = 0
# braço da espada em camada própria (balança no passo): tudo à esquerda de x 585 e abaixo de y 415 na imagem original
yy, xx = np.mgrid[0:sub.shape[0], 0:sub.shape[1]]; braco_m = ((xx + X0) < 585) & ((yy + Y0) > 415) & (sub[..., 3] > 0)
braco = sub.copy(); braco[~braco_m, 3] = 0; sub = sub.copy(); sub[braco_m, 3] = 0
PIV = (545 - X0, 430 - Y0)
def centro_corpo(sub):
    mm = sub[..., 3] > 0; d = ndimage.distance_transform_edt(mm); y, x = np.unravel_index(np.argmax(ndimage.gaussian_filter(d, 8)), d.shape); return x, y
cx, cy = centro_corpo(np.maximum(sub, braco)); h, w = sub.shape[:2]; S = int(max(cx, w - cx, cy, h - cy) * 2 + 20)
sq = np.zeros((S, S, 4), np.uint8); oy, ox = S // 2 - cy, S // 2 - cx; sq[oy:oy + h, ox:ox + w] = sub
sqb = np.zeros((S, S, 4), np.uint8); sqb[oy:oy + h, ox:ox + w] = braco; PV = (PIV[0] + ox, PIV[1] + oy)
CORPO = Image.fromarray(sq); BRACO = Image.fromarray(sqb)
_cache = {}
def pose(k, ang):   # corpo + braço girado 'ang' graus no ombro, depois girado para a direção k e reduzido
    key = (k, round(ang, 1))
    if key not in _cache:
        im = CORPO.copy(); im.alpha_composite(BRACO.rotate(ang, resample=Image.BICUBIC, center=PV))
        _cache[key] = build.shrink(Image.fromarray(np.rot90(np.array(im), k).copy()), F)
    return _cache[key]
KS = (0, 3, 1, 2); SP = [pose(k, 0) for k in KS]   # baixo, esquerda, direita, cima
FW = [(0, 1), (-1, 0), (1, 0), (0, -1)]
def cel(sp, dx=0, dy=0, ang=0):
    c = Image.new('RGBA', (C, C))
    if ang: sp = sp.rotate(ang, resample=Image.NEAREST, expand=True)
    c.alpha_composite(sp, (C // 2 - sp.width // 2 + int(dx), C // 2 - sp.height // 2 + int(dy))); return c
corpos = [cel(s) for s in SP]
legs = pes.fazer(corpos, C, lat=5, frente=-1, tras=-4, so_tras=False, cal=(120, 28, 34), bot=(170, 120, 44))   # passada: um pé sai à frente e o outro atrás
idle = Image.new('RGBA', (C * 6, C * 4)); walk = Image.new('RGBA', (C * 12, C * 4)); atk = Image.new('RGBA', (C * 8, C * 4))
for ri in range(4):
    fx, fy = FW[ri]
    for f in range(6): idle.alpha_composite(cel(pose(KS[ri], 2 * math.sin(f / 6 * 6.283)), 0, -1 if f in (2, 3) else 0), (f * C, ri * C))   # respira e mexe de leve a espada
    for f in range(12):
        c = Image.new('RGBA', (C, C)); c.alpha_composite(legs(ri, f)); c.alpha_composite(cel(pose(KS[ri], 7 * math.sin(f * math.pi / 2)), 0, -1 if f % 4 in (1, 2) else 0)); walk.alpha_composite(c, (f * C, ri * C))   # braço balança junto com o passo
    gi = [0, -10, -18, 6, 18, 12, 5, 0]; av = [0, -1, -2, 4, 7, 4, 2, 0]
    for f in range(8):
        c = cel(SP[ri], fx * av[f], fy * av[f], gi[f] * (1 if ri in (0, 1) else -1))
        if f in (3, 4):   # arco branco do corte
            d = ImageDraw.Draw(c); base = math.atan2(fy, fx); R0 = 30
            for k in range(16):
                an = base - 1.2 + 2.4 * k / 15 * (1 if f == 3 else .6) + (0 if f == 3 else .9)
                x0, y0 = C // 2 + math.cos(an) * R0 + fx * 4, C // 2 + math.sin(an) * R0 + fy * 4
                d.rectangle([x0 - 1, y0 - 1, x0 + 1, y0 + 1], fill=(255, 255, 255, 235) if k > 7 else (210, 225, 245, 170))
        atk.alpha_composite(c, (f * C, ri * C))
idle.save('dist/img/pld_idle.png', optimize=True); walk.save('dist/img/pld_walk.png', optimize=True); atk.save('dist/img/pld_attack.png', optimize=True)
m = np.array(walk)[:C, :C, 3] > 0; ys, xs = np.nonzero(m); print('ok', ys.max() - ys.min() + 1, xs.max() - xs.min() + 1, int(m.sum()), [s.size for s in SP])
