"""Bandidos humanos do dono (12 vistos de cima, olhando para baixo, fundo verde, grade 4x3) -> folhas de monstro
(8 colunas x 12 linhas, célula 112): parado (respira), andando (passada curta igual à dos heróis) e atacando
(investida com giro do corpo e um corte branco; armas de impacto fazem uma estrelinha de pancada; arco e besta recuam).
As 4 direções saem girando a vista de cima (câmera 90°)."""
import sys, math, numpy as np
from PIL import Image, ImageDraw
from scipy import ndimage
sys.path.insert(0, 'gpt'); import build, pes
C = 112; F = 0.112
NOMES = [('bd_encapuzado', 'corte'), ('bd_gemeo', 'corte'), ('bd_brutamontes', 'pancada'), ('bd_arqueiro', 'tiro'),
         ('bd_ruiva', 'corte'), ('bd_veterano', 'pancada'), ('bd_ladrao', 'corte'), ('bd_besteiro', 'tiro'),
         ('bd_lenhador', 'corte'), ('bd_assassina', 'corte'), ('bd_lanceiro', 'estocada'), ('bd_capitao', 'corte')]
a = np.array(Image.open('ref_ui/bandidos_cima.png').convert('RGB')).astype(int); r, g, b = a[..., 0], a[..., 1], a[..., 2]
verde = (g > 150) & (g - r > 70) & (g - b > 70)
lab, n = ndimage.label(verde); tam = ndimage.sum(verde, lab, range(1, n + 1)); fundo = np.isin(lab, 1 + np.nonzero(tam > 2000)[0])
fig = ~fundo; borda = ndimage.binary_dilation(fundo, iterations=2) & fig
gfix = np.where(borda, np.minimum(g, np.maximum(r, b)), g)
RGBA = np.dstack([r, gfix, b, fig * 255]).astype(np.uint8)
H, W = fig.shape; cw, ch = W / 4, H / 3
ROTK = [0, 3, 1, 2]   # baixo, esquerda, direita, cima (np.rot90 anti-horário)
FW = [(0, 1), (-1, 0), (1, 0), (0, -1)]
def figura(i):
    row, col = divmod(i, 4); y0, y1, x0, x1 = int(row * ch), int((row + 1) * ch), int(col * cw), int((col + 1) * cw)
    f = fig[y0:y1, x0:x1]; lf, nf = ndimage.label(f); t = ndimage.sum(f, lf, range(1, nf + 1)); f = np.isin(lf, 1 + np.nonzero(t > 40)[0])
    ys, xs = np.nonzero(f); sub = RGBA[y0:y1, x0:x1].copy(); sub[~f, 3] = 0
    cy, cx = (ys.min() + ys.max()) // 2, (xs.min() + xs.max()) // 2; S = max(ys.ptp() if hasattr(ys, 'ptp') else ys.max() - ys.min(), xs.max() - xs.min()) + 40
    sq = np.zeros((S, S, 4), np.uint8); oy, ox = S // 2 - cy, S // 2 - cx
    for yy in range(sub.shape[0]):
        ty = yy + oy
        if 0 <= ty < S:
            xs0 = max(0, -ox); xs1 = min(sub.shape[1], S - ox); sq[ty, xs0 + ox:xs1 + ox] = sub[yy, xs0:xs1]
    return [build.shrink(Image.fromarray(np.rot90(sq, k).copy()), F) for k in ROTK]
def centro(sp, dx=0, dy=0, ang=0):
    c = Image.new('RGBA', (C, C))
    if ang: sp = sp.rotate(ang, resample=Image.NEAREST, expand=True)
    c.alpha_composite(sp, (C // 2 - sp.width // 2 + int(dx), C // 2 - sp.height // 2 + int(dy))); return c
def efeito(c, i, tipo, f):
    d = ImageDraw.Draw(c); fx, fy = FW[i]; cx, cy = C // 2 + fx * 20, C // 2 + fy * 20
    if tipo in ('corte', 'estocada') and f in (2, 3):
        base = math.atan2(fy, fx); R = 17 if tipo == 'corte' else 12
        a0, a1 = (base - 1.1, base + 1.1) if tipo == 'corte' else (base - .25, base + .25)
        for k in range(14):   # arco do golpe, ponta mais clara
            t = k / 13; an = a0 + (a1 - a0) * (t if f == 2 else 1 - t * .3)
            x, y = C // 2 + math.cos(an) * R + fx * 4, C // 2 + math.sin(an) * R + fy * 4
            col = (255, 255, 255, 230) if k > 6 else (200, 214, 236, 170)
            d.rectangle([x - 1, y - 1, x + 1, y + 1], fill=col)
    if tipo == 'pancada' and f == 3:   # estrela de impacto
        for k in range(8):
            an = k * math.pi / 4; L = 7 if k % 2 == 0 else 4
            d.line([(cx, cy), (cx + math.cos(an) * L, cy + math.sin(an) * L)], fill=(255, 236, 150, 255), width=2)
        d.ellipse([cx - 2, cy - 2, cx + 2, cy + 2], fill=(255, 255, 255, 255))
for i, (nome, tipo) in enumerate(NOMES):
    dirs = figura(i); corpos = [centro(s) for s in dirs]
    legs = pes.fazer(corpos, C, lat=5, frente=-3, tras=-3, so_tras=False, cal=(70, 50, 36), bot=(90, 60, 36))
    sh = Image.new('RGBA', (C * 8, C * 12))
    for ri in range(4):
        fx, fy = FW[ri]
        for f in range(4): sh.alpha_composite(centro(dirs[ri], 0, -1 if f in (1, 2) else 0), (f * C, ri * C))
        for f in range(8):
            c = Image.new('RGBA', (C, C)); c.alpha_composite(legs(ri, f)); c.alpha_composite(centro(dirs[ri], 0, -1 if f % 4 in (1, 2) else 0)); sh.alpha_composite(c, (f * C, (4 + ri) * C))
        if tipo == 'tiro': av, gi = [0, -1, -3, -2, -1, 0], [0] * 6
        elif tipo == 'estocada': av, gi = [0, -3, 6, 8, 4, 1], [0] * 6
        else: av, gi = [0, -2, 5, 7, 3, 0], [0, -14, 10, 18, 8, 0]
        for f in range(6):
            c = centro(dirs[ri], fx * av[f], fy * av[f], gi[f]); efeito(c, ri, tipo, f); sh.alpha_composite(c, (f * C, (8 + ri) * C))
    sh.save(f'dist/img/mob_{nome}.png', optimize=True)
    m = np.array(sh)[:C, :C, 3] > 0; ys, xs = np.nonzero(m); print(nome, ys.max() - ys.min() + 1, xs.max() - xs.min() + 1, int(m.sum()))
