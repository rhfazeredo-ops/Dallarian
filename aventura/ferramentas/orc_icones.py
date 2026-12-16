# Ícones provisórios do Guerreiro Gor (até o dono mandar os dele): golpe (espada), pisão (punho e rachaduras), golpe sedento (espada + cura)
import json, glob, os, numpy as np
from PIL import Image, ImageDraw, ImageFilter
from scipy import ndimage
A = np.array(Image.open('ref_ui/orc_cima_orig.png').convert('RGBA')); lf, _ = ndimage.label(A[..., 3] > 128)
def comp(i, box):
    B = A.copy(); B[~(ndimage.binary_dilation(lf == i, iterations=2) & (A[..., 3] > 0))] = 0; return Image.fromarray(B).crop(box)
espada = comp(2, (774, 355, 1731, 615)); punho = comp(1, (400, 600, 640, 812))
T = 96
def fundo(c1, c2):
    im = Image.new('RGBA', (T, T)); d = ImageDraw.Draw(im)
    for r in range(46, 0, -1): t = r / 46; d.ellipse([48 - r, 48 - r, 48 + r, 48 + r], fill=tuple(int(c1[k] * t + c2[k] * (1 - t)) for k in range(3)) + (255,))
    return im
def moldura(im):
    d = ImageDraw.Draw(im); d.rounded_rectangle([1, 1, T - 2, T - 2], 14, outline=(40, 22, 14, 255), width=4); d.rounded_rectangle([5, 5, T - 6, T - 6], 11, outline=(196, 140, 70, 255), width=2)
    m = Image.new('L', (T, T), 0); ImageDraw.Draw(m).rounded_rectangle([1, 1, T - 2, T - 2], 14, fill=255); im.putalpha(m); return im
def cola(im, sp, ang, w, cx, cy):
    s = sp.rotate(ang, resample=Image.BICUBIC, expand=True); s = s.resize((w, round(s.height * w / s.width)), Image.LANCZOS); im.alpha_composite(s, (cx - s.width // 2, cy - s.height // 2))
g = moldura(cola_ := fundo((120, 40, 30), (40, 14, 10))); cola(g, espada, 45, 84, 48, 48); moldura(g)
p = fundo((230, 120, 40), (70, 26, 10)); d = ImageDraw.Draw(p)
for k in range(7):
    a = k / 7 * 6.283 + .3; x, y = 48, 66
    pts = [(x, y)]; 
    for j in range(1, 4): pts.append((x + np.cos(a) * j * 13 + (j % 2) * 4, y + np.sin(a) * j * 7))
    d.line(pts, fill=(255, 220, 120, 255), width=3)
cola(p, punho, 0, 64, 48, 44); moldura(p)
s = fundo((150, 20, 30), (30, 6, 8)); cola(s, espada, 135, 80, 48, 48)
d = ImageDraw.Draw(s); d.rectangle([64, 18, 72, 42], fill=(90, 230, 100, 255)); d.rectangle([56, 26, 80, 34], fill=(90, 230, 100, 255)); moldura(s)
L = json.load(open('dist/img/hab2.json')); tr = Image.open('dist/img/hab2.png'); ims = [tr.crop((k * T, 0, k * T + T, T)) for k in range(len(L))]
for nome, ic in (('orc_golpe', g), ('orc_pisao', p), ('orc_sede', s)):
    if nome in L: ims[L.index(nome)] = ic
    else: L.append(nome); ims.append(ic)
out = Image.new('RGBA', (T * len(L), T))
for k, ic in enumerate(ims): out.alpha_composite(ic, (k * T, 0))
out.save('dist/img/hab2.png', optimize=True); json.dump(L, open('dist/img/hab2.json', 'w'))
tiras = {os.path.basename(f)[:-5]: json.load(open(f)) for f in sorted(glob.glob('dist/img/hab*.json')) if 'habx' not in f}
open('dist/hab_listas.js', 'w').write('window.HAB_TIRAS = ' + json.dumps(tiras, ensure_ascii=False) + ';\n')
Image.fromarray(np.hstack([np.array(x) for x in (g, p, s)])).resize((576, 192)).save('/tmp/orc_ic.png'); print(len(L))
