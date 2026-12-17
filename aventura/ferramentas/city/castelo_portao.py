# Capital: portão do castelo maior (sc .8 -> 1.0, mesma base, passagem mais larga) e sem as bandeiras boiando no fosso (dono, dez/2026).
# Mexe direto em px/world/vila.png / vila_top.png / world.json (máscara e topo da região do portão) e recorta os tiles webp da capital.
import json, base64, os, shutil, numpy as np, cv2
from PIL import Image
os.chdir(os.path.dirname(os.path.abspath(__file__)))
from montar import peca, orient
base = Image.open('../px/world/vila.png').convert('RGBA'); top = Image.open('../px/world/vila_top.png').convert('RGBA')
wj = json.load(open('../px/world/world.json')); R = wj['regions']['vila']; C = 16
un = lambda G: np.unpackbits(np.frombuffer(base64.b64decode(G['data']), np.uint8))[:G['w'] * G['h']].reshape(G['h'], G['w']).astype(bool)
pk = lambda M: base64.b64encode(np.packbits(M.astype(np.uint8).ravel()).tobytes()).decode()
mask = un(R['mask']); tmask = un(R['top'])
# 1) bandeiras no fosso: água copiada do lado (mesma textura) e topo limpo
b = np.array(base); t = np.array(top)
for (x, y, w, h, d) in ((5113, 1819, 73, 32, -100), (5513, 1819, 73, 32, 110)):   # d: de onde vem a água (longe da borda do fosso)
    x0, y0, x1, y1 = x - 6, y - 6, x + w + 6, y + h + 6
    b[y0:y1, x0:x1] = b[y0:y1, x0 + d:x1 + d]; t[y0:y1, x0:x1, 3] = 0
base = Image.fromarray(b); top = Image.fromarray(t)
# 2) portão maior, com a base no mesmo lugar (a ponte e o fosso não mudam)
OX, OY, OW, OH = 5201, 1618, 297, 193; cx, fundo = OX + OW / 2, OY + OH
o = orient(peca('portao_castelo'), 0); w, h = round(o.width * 1.0), round(o.height * 1.0); X, Y = int(cx - w / 2), int(fundo - h + 26)   # desce um pouco: as torres novas cobrem as antigas por inteiro
p = o.resize((w, h), Image.LANCZOS); a = np.array(p); a[..., 3] = np.where(a[..., 3] > 110, 255, 0); p = Image.fromarray(a)
base.alpha_composite(p, (X, Y)); top.alpha_composite(p, (X, Y))
# máscara: limpa a área do portão (velho e novo) e bloqueia só os postes/torres (o meio fica livre)
pm = a[..., 3] > 0; bmk = pm.copy(); bmk[:, int(w * .27):int(w * .73)] = False; bmk = cv2.erode(bmk.astype(np.uint8), np.ones((9, 9), np.uint8)) > 0
gx0, gy0, gx1, gy1 = min(X, OX) // C, min(Y, OY) // C, (max(X + w, OX + OW)) // C + 1, (max(Y + h, OY + OH)) // C + 1
mask[gy0:gy1, gx0:gx1] = False
for gy in range(gy0, gy1):
    for gx in range(gx0, gx1):
        sub = bmk[max(0, gy * C - Y):max(0, gy * C - Y + C), max(0, gx * C - X):max(0, gx * C - X + C)]
        if sub.size and sub.mean() > .35: mask[gy, gx] = True
ta = np.array(top)[..., 3] > 100
for gy in range(gy0, gy1):
    for gx in range(gx0, gx1): tmask[gy, gx] = ta[gy * C:gy * C + C, gx * C:gx * C + C].any()
R['mask']['data'] = pk(mask); R['top']['data'] = pk(tmask)
base.convert('RGB').save('../px/world/vila.png'); top.save('../px/world/vila_top.png')
json.dump(wj, open('../px/world/world.json', 'w')); shutil.copy('../px/world/world.json', '../dist/data/world.json')
cena = json.load(open('../px/world/vila_cena.json'))
cena = [e for e in cena if not (e['p'] == 'bandeira' and e['y'] == 1819 and e['x'] in (5113, 5513))]
for e in cena:
    if e['p'] == 'portao_castelo' and e['x'] == OX: e.update(x=X, y=Y, w=w, h=h)
json.dump(cena, open('../px/world/vila_cena.json', 'w'))
from PIL import Image; REG = 'vila'; src = open('integrar_capital.py').read(); exec(src[src.index('T = 2048'):].replace("print('ok', len(npcs),", "print('ok', 0,"))
print('portão', (X, Y, w, h))
