"""Montaria dos elfos do sol (4 cores: marfim, rubra, turquesa, violeta; arte do dono vista de cima, cabeça para baixo, fundo verde)
-> linhas mt 8..11 de img/montarias.png (9 quadros: parado + 8 de passada; 4 direções por giro) e tira de ícones img/mtv.png (chave 'mtv' em hab_listas.js).
Uso: python3 gpt/aves_sol.py   (pode rodar de novo: reescreve só as linhas 32+ da folha)"""
import json, math, numpy as np
from PIL import Image
from scipy import ndimage
src = np.array(Image.open('ref_ui/aves_sol.png').convert('RGB')).astype(int); r, g, b = src[..., 0], src[..., 1], src[..., 2]
verde = (g > 170) & (r < 130) & (b < 130) & (g - r > 80) & (g - b > 80)
borda = ndimage.binary_dilation(verde, iterations=2) & ~verde
gfix = np.where(borda, np.minimum(g, np.maximum(r, b)), g); rgba = np.dstack([r, gfix, b, (~verde) * 255]).astype(np.uint8)
lab, n = ndimage.label(~verde); tam = ndimage.sum(~verde, lab, range(1, n + 1)); comp = []
for i in np.nonzero(tam > 20000)[0] + 1:
    ys, xs = np.nonzero(lab == i); sub = rgba[ys.min():ys.max() + 1, xs.min():xs.max() + 1].copy(); sub[lab[ys.min():ys.max() + 1, xs.min():xs.max() + 1] != i, 3] = 0
    comp.append((xs.min(), sub))
comp = [s for _, s in sorted(comp, key=lambda t: t[0])]; assert len(comp) == 4, len(comp)
C, L = 128, 66   # comprimento do corpo = o do cavalo
def corpo(sub):
    im = Image.fromarray(sub); f = L / im.height; im = im.resize((max(1, round(im.width * f)), L), Image.LANCZOS)
    a = np.array(im); a[..., 3] = np.where(a[..., 3] > 120, 255, 0); im = Image.fromarray(a)
    cel = Image.new('RGBA', (C, C)); sy = round(L * .40)   # sela a 40% do comprimento (de cima)
    cel.alpha_composite(im, (C // 2 - im.width // 2, 60 - sy)); return cel
def transf(im, ang=0, sx=1, sy=1, dx=0, dy=0):
    K = 4; big = im.resize((C * K, C * K), Image.NEAREST)
    if sx != 1 or sy != 1:
        nw, nh = round(C * K * sx), round(C * K * sy); z = big.resize((nw, nh), Image.BICUBIC); big = Image.new('RGBA', (C * K, C * K)); big.alpha_composite(z, ((C * K - nw) // 2, (C * K - nh) // 2))
    big = big.rotate(ang, resample=Image.BICUBIC, center=(C * K / 2, C * K / 2), translate=(dx * K, dy * K))
    a = np.array(big.resize((C, C), Image.BOX)); a[..., 3] = np.where(a[..., 3] > 127, 255, 0); return Image.fromarray(a)
ROT = [0, -90, 90, 180]   # baixo, esquerda, direita, cima (cabeça da arte aponta para baixo)
sheet = Image.open('dist/img/montarias.png').convert('RGBA'); base = sheet.crop((0, 0, sheet.width, 32 * C))
novo = Image.new('RGBA', (sheet.width, 48 * C)); novo.paste(base, (0, 0)); icons = Image.new('RGBA', (96 * 4, 96))
for k, sub in enumerate(comp):
    cel = corpo(sub)
    for ri, rot in enumerate(ROT):
        d = cel.rotate(rot, resample=Image.NEAREST, center=(C / 2, C / 2))
        fx, fy = [(0, 1), (-1, 0), (1, 0), (0, -1)][ri]
        novo.alpha_composite(d, (0, ((8 + k) * 4 + ri) * C))
        for f in range(8):   # passada: corpo ginga, sobe e desce, asas abrem e fecham um pouco
            fa = f / 8 * 2 * math.pi; s = math.sin(fa)
            asa = 1 + .035 * math.cos(2 * fa); comp_ = 1 - .015 * math.cos(2 * fa)
            sx, sy = (asa, comp_) if ri in (0, 3) else (comp_, asa)
            q = transf(d, 3.5 * s, sx, sy, fx * 1.2 * math.cos(2 * fa) - fy * .8 * s, fy * 1.2 * math.cos(2 * fa) + fx * .8 * s)
            novo.alpha_composite(q, ((1 + f) * C, ((8 + k) * 4 + ri) * C))
    ic = Image.fromarray(sub); ic.thumbnail((92, 92), Image.LANCZOS); icons.alpha_composite(ic, (k * 96 + (96 - ic.width) // 2, (96 - ic.height) // 2))
novo.save('dist/img/montarias.png'); icons.save('dist/img/mtv.png')
p = 'dist/hab_listas.js'; s = open(p).read(); H = json.loads(s[s.index('{'):s.rindex('}') + 1]); H['mtv'] = ['ave_marfim', 'ave_rubra', 'ave_turquesa', 'ave_violeta']
open(p, 'w').write('window.HAB_TIRAS = ' + json.dumps(H, ensure_ascii=False) + ';\n'); print('ok', novo.size)
