"""Mapa-múndi pintado (sem quadrados): junta as miniaturas das regiões (img/world/mini) num continente só, com litoral orgânico,
mar com ondas, espuma na costa, sombra e rosa dos ventos -> dist/img/world/mundo.webp. Nomes, níveis e ícones são HTML por cima (game.js openMap).
Rodar de novo sempre que mudar uma miniatura ou o grid. Uso: python3 gpt/mapa_mundo.py"""
import json, math, numpy as np, cv2
from PIL import Image, ImageDraw, ImageFilter
w = json.load(open('dist/data/world.json')); C = w['continents']['aldren']; G = C['grid']; COLS, ROWS = C['cols'], C['rows']
CW, CH, M = 200, 120, 60   # célula 5:3 e margem de mar em volta
W, H = COLS * CW + 2 * M, ROWS * CH + 2 * M
rng = np.random.default_rng(7)
def ruido(esc, sem):
    r = np.random.default_rng(sem); n = r.random((H // esc + 3, W // esc + 3)).astype(np.float32)
    return cv2.resize(n, (W + 3 * esc, H + 3 * esc), interpolation=cv2.INTER_CUBIC)[:H, :W]
# ---- máscara de terra orgânica
mask = np.zeros((H, W), np.float32)
for k in G:
    x, y = map(int, k.split(',')); cv2.rectangle(mask, (M + x * CW - 6, M + y * CH - 6), (M + (x + 1) * CW + 6, M + (y + 1) * CH + 6), 1, -1)
mask = cv2.GaussianBlur(mask, (0, 0), 14); nz = (ruido(40, 1) - .5) * .5 + (ruido(12, 2) - .5) * .18
terra = ((mask + nz) > .5).astype(np.float32); terra = cv2.GaussianBlur(terra, (0, 0), 1.2)
# ---- mar
yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
dist = cv2.distanceTransform((terra < .5).astype(np.uint8), cv2.DIST_L2, 5)
raso = np.clip(1 - dist / 70, 0, 1)
mar = np.zeros((H, W, 3), np.float32)
fundo = np.array([28, 70, 120], np.float32); claro = np.array([60, 150, 185], np.float32)
mar[:] = fundo; mar += (claro - fundo) * (raso[..., None] ** 1.6)
mar += ((ruido(60, 3) - .5) * 18)[..., None]
onda = (np.sin(yy * .22 + np.sin(xx * .035) * 2.5 + ruido(90, 4) * 5) > .96) & (ruido(26, 8) > .72) & (dist > 25)
mar[onda] += 34
espuma = (dist > 2) & (dist < 7) & (np.sin(dist * 1.3 + ruido(20, 5) * 4) > .2)
mar[espuma] = mar[espuma] * .3 + np.array([220, 240, 240]) * .7
# ---- terra: miniaturas com borda suave e sobreposição
land = np.zeros((H, W, 3), np.float32); peso = np.zeros((H, W), np.float32)
pena = np.ones((CH + 40, CW + 48), np.float32); pena = cv2.copyMakeBorder(pena[20:-20, 20:-20], 20, 20, 20, 20, cv2.BORDER_CONSTANT, value=0); pena = cv2.GaussianBlur(pena, (0, 0), 16) + 1e-3
for k, rid in G.items():
    x, y = map(int, k.split(',')); im = Image.open(f'dist/img/world/mini/{rid}.png').convert('RGB').resize((CW + 48, CH + 40), Image.LANCZOS)
    a = np.array(im).astype(np.float32); x0, y0 = M + x * CW - 24, M + y * CH - 20
    land[y0:y0 + CH + 40, x0:x0 + CW + 48] += a * pena[..., None]; peso[y0:y0 + CH + 40, x0:x0 + CW + 48] += pena
land = land / np.maximum(peso, 1e-3)[..., None]
# terra fora das miniaturas (litoral que cresceu): cor média vizinha borrada
media = cv2.GaussianBlur(land, (0, 0), 25) / np.maximum(cv2.GaussianBlur((peso > .05).astype(np.float32), (0, 0), 25), 1e-3)[..., None]
land = np.where((peso > .3)[..., None], land, media)
areia = (dist == 0) & (cv2.distanceTransform((terra >= .5).astype(np.uint8), cv2.DIST_L2, 5) < 5)
land[areia] = land[areia] * .4 + np.array([226, 204, 150]) * .6
# tom pintado: pouco de sépia
land = land * .88 + np.array([30, 22, 8]) * 1.0
img = mar * (1 - terra[..., None]) + land * terra[..., None]
# sombra da terra no mar
sombra = cv2.GaussianBlur(terra, (0, 0), 6); sombra = np.roll(np.roll(sombra, 5, 0), 4, 1)
img = img * (1 - .35 * np.clip(sombra - terra, 0, 1)[..., None])
# vinheta
v = 1 - .35 * (((xx / W - .5) ** 2 + (yy / H - .5) ** 2) * 2.2)
img = np.clip(img * v[..., None], 0, 255).astype(np.uint8)
out = Image.fromarray(img)
# rosa dos ventos num canto de mar (procura a célula vazia mais embaixo à direita)
d = ImageDraw.Draw(out); cx, cy, R = W - M - 150, H - M - 100, 70
for kq in range(8):
    an = kq * math.pi / 4 - math.pi / 2; L = R if kq % 2 == 0 else R * .55; s = .18 * R
    p = [(cx + math.cos(an) * L, cy + math.sin(an) * L), (cx + math.cos(an + 1.57) * s, cy + math.sin(an + 1.57) * s), (cx, cy)]
    q = [(cx + math.cos(an) * L, cy + math.sin(an) * L), (cx + math.cos(an - 1.57) * s, cy + math.sin(an - 1.57) * s), (cx, cy)]
    d.polygon(p, fill=(236, 214, 150), outline=(60, 40, 20)); d.polygon(q, fill=(170, 130, 60), outline=(60, 40, 20))
d.ellipse([cx - R * .22, cy - R * .22, cx + R * .22, cy + R * .22], outline=(60, 40, 20), width=3)
d.ellipse([cx - R * 1.05, cy - R * 1.05, cx + R * 1.05, cy + R * 1.05], outline=(236, 214, 150), width=2)
out.save('dist/img/world/mundo.webp', quality=86)
json.dump({'W': W, 'H': H, 'CW': CW, 'CH': CH, 'M': M}, open('dist/data/mundo.json', 'w')); print('ok', W, H)
