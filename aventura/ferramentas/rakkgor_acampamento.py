"""Rakk'Gor refeito como acampamento orc de verdade (dez/2026) com as peças do dono (ref_ui/orc_camp_cima.png, vista de cima, fundo verde).
- limpa uma clareira grande (elipse) no chão e na camada de cima (árvores e cabanas velhas saem), chão de terra pintado no estilo do mapa;
- paliçada de estacas em volta, com aberturas onde as estradas entram e torres de vigia dos dois lados de cada abertura;
- salão do chefe, cabanas grandes e pequenas, tendas, fogueira do clã no centro, arena, totem, estandarte, tambor, ossos e armas;
- telhados/torres/totem vão para a camada de cima (quem passa por baixo aparece em transparência); o resto vai no chão;
- refaz a máscara de colisão (mask) e a de telhado (top) e regrava world.json + os ladrilhos (tiles.top/one só desta região).
Uso: python3 gpt/rakkgor_acampamento.py   (parte sempre de px/world/rakkgor_orig.png e rakkgor_top_orig.png)"""
import json, math, sys, numpy as np, cv2
from PIL import Image, ImageDraw, ImageFilter
from scipy import ndimage
import base64
class NM:   # mesmo formato de plantas/novos_mapas.py (unpack/pack)
    unpack = staticmethod(lambda G: np.unpackbits(np.frombuffer(base64.b64decode(G['data']), np.uint8))[:G['w'] * G['h']].reshape(G['h'], G['w']).astype(bool))
    pack = staticmethod(lambda G: base64.b64encode(np.packbits(G.astype(np.uint8).ravel()).tobytes()).decode())
sys.argv = ['x']; exec(open('gpt/baus_entradas.py').read().split('def reduz')[0])   # recortes()
rng = np.random.default_rng(11)
W_, H_ = 4800, 2880; CX, CY, RX, RY = 2640, 1400, 780, 560
base = Image.open('px/world/rakkgor_orig.png').convert('RGB'); top = Image.open('px/world/rakkgor_top_orig.png').convert('RGBA')
wj = json.load(open('px/world/world.json')); R = wj['regions']['rakkgor']
road = NM.unpack(R['road']); mask = NM.unpack(R['mask']); CELL = 16
# ---------- peças
P = sorted(recortes('ref_ui/orc_camp_cima.png', 1500), key=lambda t: (t[1] // 250, t[0]))
NOMES = ['cabana', 'cabaninha', 'tenda', 'salao', 'torre', 'canto', 'portao', 'muro', 'arena', 'totem', 'fogueira', 'estandarte', 'ossos', 'armas', 'tambor']
peca = {n: Image.fromarray(s) for n, (x, y, s) in zip(NOMES, P)}
def esc(im, f): return im.resize((max(1, round(im.width * f)), max(1, round(im.height * f))), Image.LANCZOS)
poste = peca['muro'].crop((0, 0, 25, peca['muro'].height))
# ---------- chão de terra
yy, xx = np.mgrid[0:H_, 0:W_].astype(np.float32)
d = np.sqrt(((xx - CX) / RX) ** 2 + ((yy - CY) / RY) ** 2)
def ruido(esc_, sem):
    r = np.random.default_rng(sem); n = r.random((H_ // esc_ + 3, W_ // esc_ + 3)).astype(np.float32)
    return cv2.resize(n, (W_ + 3 * esc_, H_ + 3 * esc_), interpolation=cv2.INTER_CUBIC)[:H_, :W_]
borda = d + (ruido(60, 1) - .5) * .12
dentro = borda < 1.0
b = np.array(base).astype(np.float32)
amostra = b[(d < .45) & (np.abs(xx - CX) > 120)]   # terra da clareira antiga
lum = amostra.mean(1); tons = [np.median(amostra[(lum >= np.quantile(lum, a)) & (lum <= np.quantile(lum, c))], 0) for a, c in [(.1, .35), (.35, .65), (.65, .9)]]
n1 = ruido(36, 2) + .5 * ruido(12, 3); px4 = lambda a: cv2.resize(cv2.resize(a, (W_ // 4, H_ // 4), interpolation=cv2.INTER_AREA), (W_, H_), interpolation=cv2.INTER_NEAREST)
n1 = px4(n1); q1, q2 = np.quantile(n1, [.33, .7])
terra = np.where((n1 < q1)[..., None], tons[0], np.where((n1 < q2)[..., None], tons[1], tons[2])).astype(np.float32)
pedras = px4((rng.random((H_, W_)) > .9985).astype(np.float32)) > .5
terra[pedras] = np.array([196, 190, 176])
b[dentro] = terra[dentro]
# sombra fina na borda da clareira (terra pisada mais escura)
anel = (borda > .93) & (borda < 1.0); b[anel] *= .9
base = Image.fromarray(b.clip(0, 255).astype(np.uint8))
t = np.array(top); t[(d + (ruido(60, 1) - .5) * .12) < 1.05, 3] = 0; top = Image.fromarray(t)
mask[(np.sqrt(((np.arange(mask.shape[1])[None] * CELL + 8 - CX) / RX) ** 2 + ((np.arange(mask.shape[0])[:, None] * CELL + 8 - CY) / RY) ** 2)) < 1.03] = False
# ---------- colocar peças
bd = ImageDraw.Draw(base, 'RGBA'); ocup = []
def bloquear(im, x0, y0, fator=1.0, so_anel=False):
    a = np.array(im)[..., 3] > 100
    if fator < 1: a = ndimage.binary_erosion(a, iterations=max(1, int(min(a.shape) * (1 - fator) / 2)))
    ys, xs = np.nonzero(a)
    for y, x in zip(ys[::3], xs[::3]):
        cx_, cy_ = (x0 + x) // CELL, (y0 + y) // CELL
        if 0 <= cy_ < mask.shape[0] and 0 <= cx_ < mask.shape[1]: mask[cy_, cx_] = True
def sombra(x, y, w, h):
    s = Image.new('RGBA', (int(w) + 40, int(h) + 40)); ImageDraw.Draw(s).ellipse([20, 20, 20 + w, 20 + h], fill=(20, 12, 6, 110))
    s = s.filter(ImageFilter.GaussianBlur(9)); base.alpha_composite(s, (int(x - w / 2 - 20 + 10), int(y - h / 2 - 20 + 12))) if base.mode == 'RGBA' else None
base = base.convert('RGBA')
def por(nome, x, y, f, camada='top', col=.8):
    im = esc(peca[nome], f); x0, y0 = int(x - im.width / 2), int(y - im.height / 2)
    sombra(x, y, im.width * .95, im.height * .95)
    (top if camada == 'top' else base).alpha_composite(im, (x0, y0))
    if col: bloquear(im, x0, y0, col)
    ocup.append((nome, x, y, im.width, im.height))
# paliçada: estacas em volta da elipse, abrindo onde passa estrada
aberturas = []
n = int(2 * math.pi * math.sqrt((RX ** 2 + RY ** 2) / 2) / 23); post = esc(poste, 1.0)
for k in range(n):
    a = 2 * math.pi * k / n; x = CX + RX * 1.0 * math.cos(a); y = CY + RY * 1.0 * math.sin(a)
    cy_, cx_ = int(y // CELL), int(x // CELL)
    perto = road[max(0, cy_ - 4):cy_ + 5, max(0, cx_ - 4):cx_ + 5].any()
    if perto: aberturas.append(a); continue
    base.alpha_composite(post, (int(x - post.width / 2), int(y - post.height / 2)))
    mask[cy_, cx_] = True; mask[min(mask.shape[0] - 1, cy_ + 1), cx_] = True
# torres dos dois lados de cada abertura
grupos = []
for a in sorted(aberturas):
    if grupos and a - grupos[-1][-1] < 3 * 2 * math.pi / n: grupos[-1].append(a)
    else: grupos.append([a])
for g in grupos:
    for a in (g[0] - 2.5 * 2 * math.pi / n, g[-1] + 2.5 * 2 * math.pi / n):
        x = CX + RX * .93 * math.cos(a); y = CY + RY * .93 * math.sin(a); por('torre', x, y, .62, 'top', .7)
# construções (posições escolhidas longe das estradas)
L = [('salao', 2880, 1010, 1.05), ('totem', 2370, 1080, .78), ('estandarte', 3120, 1090, .8),
     ('cabana', 2170, 1170, .82), ('cabana', 3240, 1280, .82), ('cabana', 2190, 1640, .82), ('cabana', 3120, 1760, .82),
     ('cabaninha', 2830, 1880, .8),
     ('tenda', 2400, 1600, .78), ('tenda', 3000, 1300, .78)]
for nome, x, y, f in L: por(nome, x, y, f, 'top', .78)
por('fogueira', CX, CY, .68, 'base', .7)
por('arena', 2930, 1600, 1.05, 'base', 0)
# arena: só o anel de estacas bloqueia, com entrada virada para a fogueira
ar = [o for o in ocup if o[0] == 'arena'][0]
for k in range(120):
    a = 2 * math.pi * k / 120
    if abs(((a - math.atan2(CY - ar[2], CX - ar[1])) + math.pi) % (2 * math.pi) - math.pi) < .35: continue
    x = ar[1] + ar[3] * .47 * math.cos(a); y = ar[2] + ar[4] * .47 * math.sin(a); mask[int(y // CELL), int(x // CELL)] = True
for nome, x, y, f in [('tambor', 2520, 1250, .8), ('ossos', 2770, 1500, .8), ('armas', 2470, 1460, .8), ('ossos', 3060, 1450, .7), ('armas', 3050, 1150, .8), ('tambor', 2760, 1290, .7)]:
    por(nome, x, y, f, 'base', .6)
# avisos: peça em cima de estrada
for o in ocup:
    nome, x, y, w, h = o
    if nome in ('arena',): continue
    sub = road[int((y - h / 2) // CELL):int((y + h / 2) // CELL) + 1, int((x - w / 2) // CELL):int((x + w / 2) // CELL) + 1]
    if sub.any(): print('estrada sob', nome, x, y, int(sub.sum()))
# ---------- gravar
top_mask = np.array(top)[..., 3] > 100
tm = cv2.resize(top_mask.astype(np.uint8), (mask.shape[1], mask.shape[0]), interpolation=cv2.INTER_AREA) > 0
base.convert('RGB').save('px/world/rakkgor.png'); top.save('px/world/rakkgor_top.png')
R['mask']['data'] = NM.pack(mask); R['top']['data'] = NM.pack(tm)
R['labels'] = [{'k': 'label', 'x': CX, 'y': CY - 110, 't': 'Fogueira do Clã'}]
R['statue'] = [CX, CY + 160]
json.dump(wj, open('px/world/world.json', 'w'), ensure_ascii=False)
print('ok', len(ocup), 'peças;', len(grupos), 'aberturas')
