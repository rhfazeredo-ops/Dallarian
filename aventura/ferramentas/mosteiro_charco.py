"""Mosteiro do Leão (missão pessoal 2 do Dallarian): abre um pátio de lajes no Charco das Brumas — pinta o chão nos tiles, tira as copas da camada de
cima e limpa colisões, água, máscara e monstros dentro do retângulo. As peças (muro, portão, camas, túmulos) são do data25.js (PD_CENA)."""
import json, base64, numpy as np
from PIL import Image
from scipy import ndimage
CX, CY, RX, RY = 2310, 1515, 256, 222; TX, TY = 1, 0; rs = np.random.RandomState(7)
w, h = RX + 22, RY + 22   # em pixels de arte (2 px do mapa)
yy, xx = np.mgrid[0:h, 0:w]; pts = []
for j in range(-1, h // 17 + 2):
    for i in range(-1, w // 21 + 2): pts.append((j * 17 + rs.uniform(-3, 3), i * 21 + (j % 2) * 10 + rs.uniform(-4, 4)))
P = np.array(pts); d = np.sqrt((yy[..., None] - P[:, 0]) ** 2 * 1.35 + (xx[..., None] - P[:, 1]) ** 2); o = np.argsort(d, axis=2)[..., :2]; d1 = np.take_along_axis(d, o, 2); junta = (d1[..., 1] - d1[..., 0]) < 1.7
tom = rs.randint(0, 4, len(P))[o[..., 0]]; COR = np.array([(104, 100, 98), (116, 111, 106), (94, 91, 92), (124, 118, 110)]); img = COR[tom].astype(int)
luz = (np.roll(junta, 1, 0) | np.roll(junta, 1, 1)) & ~junta; img[luz] += 16; sombra = (np.roll(junta, -1, 0)) & ~junta; img[sombra] -= 12; img[junta] = (54, 52, 54)
gr = ndimage.gaussian_filter(rs.rand(h, w), 5); gr = (gr - gr.min()) / np.ptp(gr); fino = rs.rand(h, w)
musgo = (gr > .66) & (fino > .25); img[musgo] = np.where((fino[musgo] > .7)[:, None], (92, 100, 52), (72, 82, 46))
g2 = ndimage.gaussian_filter(rs.rand(h, w), 7); g2 = (g2 - g2.min()) / np.ptp(g2); q = (g2 > .68) & ~musgo; img[q] = (img[q] * .62).astype(int)   # chão queimado
q = (fino > .985) & ~junta; img[q] -= 22
bd = np.minimum(np.minimum(xx, w - 1 - xx), np.minimum(yy, h - 1 - yy)) + (gr - .5) * 16; dentro = bd > 5; beira = dentro & ~ndimage.binary_erosion(dentro, iterations=1); img[beira] = (44, 42, 40)
A = np.kron(np.clip(img, 0, 255).astype(np.uint8), np.ones((2, 2, 1), np.uint8)); M = np.kron(dentro, np.ones((2, 2), bool)); X0, Y0 = CX - w, CY - h
p = f'dist/img/world/charco/{TX}_{TY}.png'; t = np.array(Image.open(p).convert('RGB')); ox, oy = X0 - TX * 2048, Y0 - TY * 2048; ox0 = max(0, -ox); s = t[oy:oy + 2 * h, max(0, ox):ox + 2 * w]; s[M[:, ox0:]] = A[:, ox0:][M[:, ox0:]]
im = Image.fromarray(t); n = len(im.getcolors(1 << 24)); im.quantize(256, method=Image.Quantize.MEDIANCUT, dither=0).save(p, optimize=True); print('cores', n, 'erro', np.abs(np.array(Image.open(p).convert('RGB')).astype(int) - t).mean())
p = f'dist/img/world/charco_top/{TX}_{TY}.png'; T = Image.open(p).convert('RGBA'); a = np.array(T); a[CY - RY - 4:CY + RY + 4, max(0, CX - RX - 4 - 2048):CX + RX + 4 - 2048] = 0
Image.fromarray(a).quantize(256, method=Image.Quantize.FASTOCTREE, dither=0).save(p, optimize=True)
f = 'dist/data/world.json'; raw = open(f).read(); W = json.loads(raw); r = W['regions']['charco']; den = lambda x, y, m=0: abs(x - CX) < RX + m and abs(y - CY) < RY + m
r['cols'] = [c for c in r['cols'] if not den(c[0], c[1], 4)]; k = len(r['spawns']); r['spawns'] = [s for s in r['spawns'] if not den(s['x'], s['y'], 60)]; print('monstros tirados', k - len(r['spawns']))
for c in ('mask', 'top', 'water'):
    m = r[c]; b = np.unpackbits(np.frombuffer(base64.b64decode(m['data']), np.uint8)); g = b[:m['w'] * m['h']].reshape(m['h'], m['w']); C = m['cell']
    if c == 'mask': print('mask antes', g[(CY - RY) // C:(CY + RY) // C, (CX - RX) // C:(CX + RX) // C].mean())
    g[(CY - RY) // C:(CY + RY) // C + 1, (CX - RX) // C:(CX + RX) // C + 1] = 0; b[:g.size] = g.ravel(); m['data'] = base64.b64encode(np.packbits(b).tobytes()).decode()
sep = (',', ':') if '": ' not in raw[:400] else (', ', ': '); open(f, 'w').write(json.dumps(W, ensure_ascii='\\u' in raw, separators=sep)); print(len(raw), sep)
