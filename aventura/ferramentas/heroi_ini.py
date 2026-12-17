"""Visual inicial de herói a partir de UMA vista de cima do dono. Uso: python3 gpt/heroi_ini.py <ref> <prefixo> <F> [martelo|arco|magia x y|fogo x1 y1 x2 y2]
(magia: brilho roxo pulsando no ponto x,y da imagem — a mão com o orbe — e o ataque empurra para a frente acendendo o orbe).
Base: Paladino — VISUAL INICIAL (colete de couro, túnica azul, marreta). Uma vista de cima do dono (fundo verde, de frente para baixo,
martelo atravessado na frente) -> pal0_idle/walk/attack. Direções por giro da mesma vista (como a druida); ataque = martelada
(corpo gira e avança, estrela de impacto), pés de pes.py. Uso: python3 gpt/pal0.py [F]"""
import sys, math, numpy as np
from PIL import Image, ImageDraw
from scipy import ndimage
sys.path.insert(0, 'gpt'); import build, pes
import os; C = int(os.environ.get('CELULA', 128)); REF, PRE, F = sys.argv[1], sys.argv[2], float(sys.argv[3]); MODO = sys.argv[4] if len(sys.argv) > 4 else 'martelo'
ORB = [(int(sys.argv[i]), int(sys.argv[i + 1])) for i in range(5, len(sys.argv) - 1, 2)] if MODO in ('magia', 'fogo', 'luz', 'carmesim', 'natureza') else None
CORES = [(60, 200, 60, 70), (120, 240, 110, 140), (225, 255, 210, 230)] if MODO == 'natureza' else [(200, 10, 40, 80), (240, 40, 60, 150), (255, 200, 210, 230)] if MODO == 'carmesim' else [(255, 120, 20, 80), (255, 180, 60, 150), (255, 245, 200, 230)] if MODO == 'fogo' else [(255, 200, 60, 70), (255, 225, 120, 140), (255, 250, 220, 230)] if MODO == 'luz' else [(150, 60, 255, 80), (200, 120, 255, 150), (250, 220, 255, 230)]
a = np.array(Image.open(REF).convert('RGB')).astype(int); r, g, b = a[..., 0], a[..., 1], a[..., 2]
verde = (g > 190) & (r < 90) & (b < 90) & (g - r > 120)
lab, n = ndimage.label(verde); bid = np.unique(np.concatenate([lab[0], lab[-1], lab[:, 0], lab[:, -1]]))
t = ndimage.sum(verde, lab, range(1, n + 1)); fundo = np.isin(lab, [i for i in bid if i] + list(1 + np.nonzero(t > int(os.environ.get('VMIN', 5000)))[0]))   # VMIN=20: tira também os buracos verdes fechados (vãos de cajado, aro)
fig = ~fundo; borda = ndimage.binary_dilation(fundo, iterations=2) & fig
gfix = np.where(borda, np.minimum(g, np.maximum(r, b)), g); RGBA = np.dstack([r, gfix, b, fig * 255]).astype(np.uint8)
lf, nf = ndimage.label(fig); tf = ndimage.sum(fig, lf, range(1, nf + 1)); m = np.isin(lf, 1 + np.nonzero(tf > 2000)[0])
ys, xs = np.nonzero(m); sub = RGBA[ys.min():ys.max() + 1, xs.min():xs.max() + 1].copy(); sub[~m[ys.min():ys.max() + 1, xs.min():xs.max() + 1], 3] = 0
mm = sub[..., 3] > 0; d = ndimage.distance_transform_edt(mm); cy, cx = np.unravel_index(np.argmax(ndimage.gaussian_filter(d, 8)), d.shape)
h, w = sub.shape[:2]; S = int(max(cx, w - cx, cy, h - cy) * 2 + 40); q = np.zeros((S, S, 4), np.uint8); q[S // 2 - cy:S // 2 - cy + h, S // 2 - cx:S // 2 - cx + w] = sub
OX, OY = S // 2 - cx - xs.min(), S // 2 - cy - ys.min()
def brilho(arr, f):
    im = Image.fromarray(arr.copy())
    if ORB and f > 0:
        dd = ImageDraw.Draw(im)
        for (px_, py_) in ORB:
            x, y = px_ + OX, py_ + OY
            for cor, k in zip(CORES, (1.0, .62, .3)): rr = 150 * k * f; dd.ellipse([x - rr, y - rr, x + rr, y + rr], fill=cor)
        im = Image.alpha_composite(Image.fromarray(arr), im)
    return np.array(im)
_c = {}
def vista(ri, f=0):
    key = (ri, round(f, 2))
    if key not in _c: _c[key] = build.shrink(Image.fromarray(np.rot90(brilho(q, f), KS[ri]).copy()), F)
    return _c[key]
KS = (0, 3, 1, 2); FW = [(0, 1), (-1, 0), (1, 0), (0, -1)]
SP = [vista(ri) for ri in range(4)]
def cel(sp, dx=0, dy=0, ang=0):
    c = Image.new('RGBA', (C, C))
    if ang: sp = sp.rotate(ang, resample=Image.NEAREST, expand=True)
    c.alpha_composite(sp, (C // 2 - sp.width // 2 + int(dx), C // 2 - sp.height // 2 + int(dy))); return c
corpos = [cel(s) for s in SP]
legs = pes.fazer(corpos, C, lat=5, frente=-2, tras=-4, so_tras=False, cal=(96, 54, 28), bot=(140, 84, 44))
idle = Image.new('RGBA', (C * 6, C * 4)); walk = Image.new('RGBA', (C * 12, C * 4)); atk = Image.new('RGBA', (C * 8, C * 4))
for ri in range(4):
    fx, fy = FW[ri]
    for f in range(6): idle.alpha_composite(cel(vista(ri, (.4 + .2 * math.sin(f / 6 * 6.283)) if ORB else 0), 0, -1 if f in (2, 3) else 0), (f * C, ri * C))
    if ORB:   # magia: empurra para a frente e acende o orbe
        luz = [0, .3, .6, 1, 1.25, .8, .4, 0]; av = [0, -1, -2, 1, 3, 2, 1, 0]
        for f in range(12):
            c = Image.new('RGBA', (C, C)); c.alpha_composite(legs(ri, f)); c.alpha_composite(cel(vista(ri, .4), 0, -1 if f % 3 == 1 else 0)); walk.alpha_composite(c, (f * C, ri * C))
        for f in range(8): atk.alpha_composite(cel(vista(ri, luz[f]), fx * av[f], fy * av[f]), (f * C, ri * C))
        continue
    for f in range(12):
        c = Image.new('RGBA', (C, C)); c.alpha_composite(legs(ri, f)); c.alpha_composite(cel(SP[ri], 0, -1 if f % 3 == 1 else 0)); walk.alpha_composite(c, (f * C, ri * C))
    if MODO == 'arco':   # arqueiro: puxa a corda (recua um pouco) e solta (tranco para a frente), sem girar
        for f in range(8): atk.alpha_composite(cel(SP[ri], fx * [0, -1, -2, -3, 2, 1, 0, 0][f], fy * [0, -1, -2, -3, 2, 1, 0, 0][f]), (f * C, ri * C))
        continue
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
idle.save(f'dist/img/{PRE}_idle.png', optimize=True); walk.save(f'dist/img/{PRE}_walk.png', optimize=True); atk.save(f'dist/img/{PRE}_attack.png', optimize=True)
print('ok', [s.size for s in SP])
