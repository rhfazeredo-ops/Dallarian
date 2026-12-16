"""Druida (elfa noturna de cajado de raízes; base: paladina.py). Vista de cima do dono (fundo verde, cabeça para baixo) -> dru_idle/walk/attack.
Braço do cajado e mão livre em camadas próprias: no passo o cajado balança; no ataque ela ergue o cajado e empurra para a frente
com um brilho verde na ponta (desenhado na ponta girada); a mão livre abre com folhinhas brilhando. Pés animados de pes.py."""
import sys, math, numpy as np
from PIL import Image, ImageDraw
from scipy import ndimage
sys.path.insert(0, 'gpt'); import build, pes
C = 128; F = float(sys.argv[1]) if len(sys.argv) > 1 else 0.054   # 0.054 = tamanho dos NPCs
INI = len(sys.argv) > 2 and sys.argv[2] == 'ini'   # visual inicial (roupa simples); sem isto = visual de nível 30
SRC, PRE = ('ref_ui/druida_ini_cima2.png', 'dru0') if INI else ('ref_ui/druida_cima.png', 'dru')   # dez/2026: sprite nova do dono (cajado atravessado na frente)
a = np.array(Image.open(SRC).convert('RGB')).astype(int); r, g, b = a[..., 0], a[..., 1], a[..., 2]
verde = (g > 190) & (r < 90) & (b < 90) & (g - r > 120)
lab, n = ndimage.label(verde); bid = np.unique(np.concatenate([lab[0], lab[-1], lab[:, 0], lab[:, -1]]))
t = ndimage.sum(verde, lab, range(1, n + 1)); fundo = np.isin(lab, [i for i in bid if i] + list(1 + np.nonzero(t > 5000)[0]))
fig = ~fundo; borda = ndimage.binary_dilation(fundo, iterations=2) & fig
gfix = np.where(borda, np.minimum(g, np.maximum(r, b)), g); RGBA = np.dstack([r, gfix, b, fig * 255]).astype(np.uint8)
lf, nf = ndimage.label(fig); tf = ndimage.sum(fig, lf, range(1, nf + 1)); m = np.isin(lf, 1 + np.nonzero(tf > 2000)[0])
ys, xs = np.nonzero(m); sub = RGBA[ys.min():ys.max() + 1, xs.min():xs.max() + 1].copy(); sub[~m[ys.min():ys.max() + 1, xs.min():xs.max() + 1], 3] = 0
X0, Y0 = xs.min(), ys.min()
yy, xx = np.mgrid[0:sub.shape[0], 0:sub.shape[1]]; ox_, oy_ = xx + X0, yy + Y0
if INI:   # sprite nova: o cajado atravessa por baixo do corpo, da mão esquerda (670,720) até a ponta com folhas (1330,470)
    linha = 860 - (ox_ - 190) * .342
    braco_m = (((oy_ > linha - 42) & (ox_ > 150)) | ((ox_ < 735) & (oy_ > 575))) & (sub[..., 3] > 0)
    mao_m = (ox_ > 1000) & (oy_ > 380) & (oy_ < linha - 42) & (sub[..., 3] > 0)
else:
    braco_m = (ox_ < 470) & (oy_ > 440) & (sub[..., 3] > 0)          # braço do cajado (esquerda da imagem)
    mao_m = (ox_ > 1010) & (oy_ > 470) & (sub[..., 3] > 0)           # mão livre com as folhinhas (direita)
braco = sub.copy(); braco[~braco_m, 3] = 0; mao = sub.copy(); mao[~mao_m, 3] = 0; sub = sub.copy(); sub[braco_m | mao_m, 3] = 0
def centro_corpo(s):
    mm = s[..., 3] > 0; d = ndimage.distance_transform_edt(mm); y, x = np.unravel_index(np.argmax(ndimage.gaussian_filter(d, 8)), d.shape); return x, y
cx, cy = centro_corpo(sub); h, w = sub.shape[:2]; S = int(max(cx, w - cx, cy, h - cy) * 2 + 60)
oy, ox = S // 2 - cy, S // 2 - cx
def pad(arr): q = np.zeros((S, S, 4), np.uint8); q[oy:oy + h, ox:ox + w] = arr; return Image.fromarray(q)
CORPO, BRACO, MAO = pad(sub), pad(braco), pad(mao)
if INI: PV = (560 - X0 + ox, 560 - Y0 + oy); PM = (1020 - X0 + ox, 430 - Y0 + oy); PONTA = (1320 - X0 + ox, 470 - Y0 + oy); PALMA = (1085 - X0 + ox, 520 - Y0 + oy)
else: PV = (470 - X0 + ox, 470 - Y0 + oy); PM = (1010 - X0 + ox, 520 - Y0 + oy); PONTA = (232 - X0 + ox, 800 - Y0 + oy); PALMA = (1150 - X0 + ox, 640 - Y0 + oy)
def gira_pt(p, c, ang):   # PIL.rotate gira no sentido anti-horário (y para baixo)
    a_ = math.radians(ang); dx, dy = p[0] - c[0], p[1] - c[1]; return (c[0] + dx * math.cos(a_) + dy * math.sin(a_), c[1] - dx * math.sin(a_) + dy * math.cos(a_))
def brilho(im, p, R, forca):
    if forca <= 0: return
    d = ImageDraw.Draw(im); x, y = p
    for k, (cor, f) in enumerate([((60, 220, 60, 90), 1.0), ((120, 255, 110, 150), .65), ((220, 255, 200, 230), .32)]):
        rr = R * f * forca; d.ellipse([x - rr, y - rr, x + rr, y + rr], fill=cor)
_cache = {}
def pose(k, ang, ang_mao=0, ponta=0, palma=0):
    key = (k, round(ang, 1), round(ang_mao, 1), round(ponta, 2), round(palma, 2))
    if key not in _cache:
        im = CORPO.copy(); im.alpha_composite(MAO.rotate(ang_mao, resample=Image.BICUBIC, center=PM)); im.alpha_composite(BRACO.rotate(ang, resample=Image.BICUBIC, center=PV))
        brilho(im, gira_pt(PONTA, PV, ang), 70, ponta); brilho(im, gira_pt(PALMA, PM, ang_mao), 45, palma)
        _cache[key] = build.shrink(Image.fromarray(np.rot90(np.array(im), k).copy()), F)
    return _cache[key]
KS = (0, 3, 1, 2); SP = [pose(k, 0) for k in KS]; FW = [(0, 1), (-1, 0), (1, 0), (0, -1)]
def cel(sp, dx=0, dy=0):
    c = Image.new('RGBA', (C, C)); c.alpha_composite(sp, (C // 2 - sp.width // 2 + int(dx), C // 2 - sp.height // 2 + int(dy))); return c
corpos = [cel(s) for s in SP]
legs = pes.fazer(corpos, C, lat=5, frente=-2, tras=-4, so_tras=False, cal=(70, 46, 30), bot=(120, 76, 42))
idle = Image.new('RGBA', (C * 6, C * 4)); walk = Image.new('RGBA', (C * 12, C * 4)); atk = Image.new('RGBA', (C * 8, C * 4))
for ri in range(4):
    fx, fy = FW[ri]; k = KS[ri]
    for f in range(6):   # respira, o cajado balança de leve e a mão livre pulsa verde
        s_ = math.sin(f / 6 * 6.283); idle.alpha_composite(cel(pose(k, 2.5 * s_, -2 * s_, 0, .45 + .25 * s_), 0, -1 if f in (2, 3) else 0), (f * C, ri * C))
    for f in range(12):
        s_ = math.sin(f * math.pi / 3); c = Image.new('RGBA', (C, C)); c.alpha_composite(legs(ri, f))
        c.alpha_composite(cel(pose(k, 6 * s_, 4 * s_, 0, .3), 0, -1 if f % 3 == 1 else 0)); walk.alpha_composite(c, (f * C, ri * C))
    braco_a = [0, -10, -20, -6, 12, 14, 8, 0]; mao_a = [0, 6, 12, 14, 8, 4, 2, 0]; luz = [0, .3, .6, 1, 1.2, .7, .3, 0]; av = [0, -1, -2, 1, 3, 2, 1, 0]
    for f in range(8): atk.alpha_composite(cel(pose(k, braco_a[f], mao_a[f], luz[f], .5 + luz[f] * .4), fx * av[f], fy * av[f]), (f * C, ri * C))
idle.save(f'dist/img/{PRE}_idle.png', optimize=True); walk.save(f'dist/img/{PRE}_walk.png', optimize=True); atk.save(f'dist/img/{PRE}_attack.png', optimize=True)
print('ok', [s.size for s in SP])
