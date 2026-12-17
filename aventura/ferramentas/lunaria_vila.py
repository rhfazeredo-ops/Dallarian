"""Lunária refeita como vila dos elfos noturnos (dez/2026) com as peças do dono (ref_ui/lunaria_construcoes.png 3x2 e ref_ui/lunaria_decoracao.png 4x3,
vista de cima, fundo verde). Parte de px/world/lunaria_orig.png / _top_orig.png / lunaria_orig.json (o vilarejo gerado pelo lunaria_nova.py):
- clareira grande em volta do Poço da Lua (centro da vila), chão de musgo noturno; as trilhas dentro da vila viram calçada de pedra prateada;
- Poço da Lua no centro, Templo da Lua, casa-árvore (Salão do Luar), casas em folha, tendas, torres de sentinela nas entradas, arcos nas estradas;
- árvores lunares, lanternas azuis nas ruas, estátua da sacerdotisa, bancos, pedra-lua, flores e cogumelos que brilham, poleiro do hipogrifo;
- telhados/copas/arcos na camada de cima; refaz mask/top/statue/labels/NPCs no world.json.
Uso: python3 gpt/lunaria_vila.py   (depois: tiles só da lunaria (top + one), lights.py, mapa_mundo.py)"""
import json, math, sys, base64, numpy as np, cv2
from PIL import Image, ImageDraw, ImageFilter
from scipy import ndimage
unpack = lambda G: np.unpackbits(np.frombuffer(base64.b64decode(G['data']), np.uint8))[:G['w'] * G['h']].reshape(G['h'], G['w']).astype(bool)
pack = lambda G: base64.b64encode(np.packbits(G.astype(np.uint8).ravel()).tobytes()).decode()
def pecas(src, cols, rows):
    a = np.array(Image.open(src).convert('RGB')).astype(int); r, g, b = a[..., 0], a[..., 1], a[..., 2]
    verde = (g > 170) & (r < 130) & (b < 130) & (g - r > 80) & (g - b > 80)
    gfix = np.where(ndimage.binary_dilation(verde, iterations=2) & ~verde, np.minimum(g, np.maximum(r, b)), g)
    rgba = np.dstack([r, gfix, b, (~verde) * 255]).astype(np.uint8); fig = ~verde
    lab, n = ndimage.label(fig); t = ndimage.sum(fig, lab, range(1, n + 1)); cm = ndimage.center_of_mass(fig, lab, range(1, n + 1)); H, W = fig.shape; cel = {}
    for i in range(n):
        if t[i] < 25: continue
        k = int(cm[i][0] // (H / rows)) * cols + int(cm[i][1] // (W / cols)); cel.setdefault(k, []).append(i + 1)
    out = []
    for k in range(cols * rows):
        m = np.isin(lab, cel[k]); ys, xs = np.nonzero(m); s = rgba[ys.min():ys.max() + 1, xs.min():xs.max() + 1].copy(); s[~m[ys.min():ys.max() + 1, xs.min():xs.max() + 1], 3] = 0
        out.append(Image.fromarray(s))
    return out
P = dict(zip(['casa_arvore', 'casa', 'templo', 'poco', 'tenda', 'torre'], pecas('ref_ui/lunaria_construcoes.png', 3, 2)))
P.update(zip(['arvore', 'arvorezinha', 'flores', 'cogumelos', 'lanterna', 'estatua', 'arco', 'ponte', 'banco', 'pedra_lua', 'poleiro', 'rocha'], pecas('ref_ui/lunaria_decoracao.png', 4, 3)))
def esc(im, larg): return im.resize((larg, max(1, round(im.height * larg / im.width))), Image.LANCZOS)
rng = np.random.default_rng(7)
W_, H_ = 4800, 2880; CX, CY, RX, RY = 2400, 1440, 800, 560; CELL = 16
base = Image.open('px/world/lunaria_orig.png').convert('RGB'); top = Image.open('px/world/lunaria_top_orig.png').convert('RGBA')
wj = json.load(open('px/world/world.json')); orig = json.load(open('px/world/lunaria_orig.json')); R = wj['regions']['lunaria']
for k in ('mask', 'top', 'road', 'npcs', 'statue', 'labels'): R[k] = json.loads(json.dumps(orig[k]))
road = unpack(R['road']); mask = unpack(R['mask'])
yy, xx = np.mgrid[0:H_, 0:W_].astype(np.float32)
def ruido(e, s):
    n = np.random.default_rng(s).random((H_ // e + 3, W_ // e + 3)).astype(np.float32); return cv2.resize(n, (W_ + 3 * e, H_ + 3 * e), interpolation=cv2.INTER_CUBIC)[:H_, :W_]
d = np.sqrt(((xx - CX) / RX) ** 2 + ((yy - CY) / RY) ** 2) + (ruido(60, 1) - .5) * .1
dentro = d < 1.0
b = np.array(base).astype(np.float32)
roadpx = cv2.GaussianBlur(cv2.resize(road.astype(np.float32), (W_, H_), interpolation=cv2.INTER_LINEAR), (0, 0), 6) > .5   # beira da calçada arredondada
px4 = lambda a: cv2.resize(cv2.resize(a, (W_ // 4, H_ // 4), interpolation=cv2.INTER_AREA), (W_, H_), interpolation=cv2.INTER_NEAREST)
# chão de musgo noturno (3 tons) com florzinhas azuis
n1 = px4(ruido(30, 2) + .5 * ruido(10, 3)); q1, q2 = np.quantile(n1, [.33, .7])
tons = np.array([[34, 52, 54], [42, 64, 62], [52, 76, 70]], np.float32)
musgo = np.where((n1 < q1)[..., None], tons[0], np.where((n1 < q2)[..., None], tons[1], tons[2]))
flor = px4((rng.random((H_, W_)) > .9982).astype(np.float32)) > .5
musgo[flor] = (120, 200, 255)
sel = dentro & ~roadpx; b[sel] = musgo[sel]
# calçada de pedra prateada nas ruas da vila (lajotas com junta escura)
lj = ((xx // 16 + (yy // 16) % 2 * .5).astype(int) % 2 == 0)
juntas = ((xx % 16) < 1.2) | ((yy % 16) < 1.2)
pedra = np.where(lj[..., None], np.array([150, 156, 176], np.float32), np.array([132, 138, 160], np.float32)) + (px4(ruido(8, 5)) - .5)[..., None] * 18
pedra[juntas] = (70, 72, 92)
sel = dentro & roadpx; b[sel] = pedra[sel]
borda = dentro & ~ndimage.binary_erosion(dentro, iterations=4) & ~roadpx; b[borda] *= .8
base = Image.fromarray(b.clip(0, 255).astype(np.uint8)).convert('RGBA')
t = np.array(top); t[d < 1.04, 3] = 0; top = Image.fromarray(t)
gy_, gx_ = np.mgrid[0:mask.shape[0], 0:mask.shape[1]]
dm = np.sqrt(((gx_ * CELL + 8 - CX) / RX) ** 2 + ((gy_ * CELL + 8 - CY) / RY) ** 2); mask[dm < 1.03] = False
ocup = []
def livre(x, y, w, h, perm_estrada=False):
    if not perm_estrada:
        sub = road[int((y - h / 2) // CELL):int((y + h / 2) // CELL) + 1, int((x - w / 2) // CELL):int((x + w / 2) // CELL) + 1]
        if sub.any(): return False
    return all(abs(x - ox) * 2 > (w + ow) * .86 or abs(y - oy) * 2 > (h + oh) * .86 for _, ox, oy, ow, oh in ocup)
def sombra(x, y, w, h, a=110):
    s = Image.new('RGBA', (int(w) + 40, int(h) + 40)); ImageDraw.Draw(s).ellipse([20, 20, 20 + w, 20 + h], fill=(6, 4, 14, a))
    s = s.filter(ImageFilter.GaussianBlur(9)); base.alpha_composite(s, (int(x - w / 2 - 20 + 10), int(y - h / 2 - 20 + 12)))
def bloquear(im, x0, y0, fator):
    a = np.array(im)[..., 3] > 100
    if fator < 1: a = ndimage.binary_erosion(a, iterations=max(1, int(min(a.shape) * (1 - fator) / 2)))
    ys, xs = np.nonzero(a)
    for y, x in zip(ys[::3], xs[::3]):
        cx_, cy_ = (x0 + x) // CELL, (y0 + y) // CELL
        if 0 <= cy_ < mask.shape[0] and 0 <= cx_ < mask.shape[1]: mask[cy_, cx_] = True
def por(nome, x, y, larg, camada='top', col=.75, estrada=False, tenta=True):
    im = esc(P[nome], larg)
    if tenta and not livre(x, y, im.width, im.height, estrada):   # procura lugar livre perto (espiral)
        ok = False
        for r in range(20, 640, 20):
            for a in np.linspace(0, 2 * math.pi, 16, endpoint=False):
                x2, y2 = x + r * math.cos(a), y + r * .75 * math.sin(a)
                if math.hypot((x2 - CX) / RX, (y2 - CY) / RY) < .97 and livre(x2, y2, im.width, im.height, estrada): x, y, ok = x2, y2, True; break
            if ok: break
        if not ok: print('sem lugar', nome); return None
    x0, y0 = int(x - im.width / 2), int(y - im.height / 2)
    if camada != 'chao': sombra(x, y, im.width * .9, im.height * .9)
    (top if camada == 'top' else base).alpha_composite(im, (x0, y0))
    if col: bloquear(im, x0, y0, col)
    ocup.append((nome, x, y, im.width, im.height)); return (x, y, im.width, im.height)
# ---------- centro e construções
pc = por('poco', CX, CY, 250, 'chao', .62, estrada=True, tenta=False)
templo = por('templo', CX + 360, CY - 300, 300, 'top', .8)
salao = por('casa_arvore', CX - 380, CY - 320, 340, 'top', .78)
casas = [por('casa', x, y, 230, 'top', .78) for x, y in [(CX - 560, CY + 260), (CX + 560, CY + 270), (CX - 160, CY + 380), (CX + 190, CY + 390), (CX + 650, CY - 120), (CX - 660, CY - 90)]]
tendas = [por('tenda', x, y, 200, 'top', .75) for x, y in [(CX - 330, CY + 170), (CX + 330, CY + 170)]]
torres = []
for lado in (-1, 1):   # torres de vigia nas duas entradas da estrada principal
    torres.append(por('torre', CX + lado * (RX - 110), CY - 170, 170, 'top', .7))
# arcos sobre a estrada principal nas entradas (só desenho em cima, não bloqueia)
for lado in (-1, 1):
    ys_ = np.nonzero(road[:, int((CX + lado * (RX - 30)) // CELL)])[0]
    if len(ys_): por('arco', CX + lado * (RX - 30), (ys_.mean() * CELL + 8) - 10, 230, 'top', 0, estrada=True, tenta=False)
por('estatua', CX - 200, CY - 190, 150, 'top', .6)
for x, y in [(CX - 150, CY + 200), (CX + 150, CY + 200)]: por('banco', x, y, 150, 'chao', .5)
por('pedra_lua', CX + 120, CY - 220, 140, 'chao', .55)
# lanternas ao longo das ruas
ys, xs = np.nonzero(road); pts = sorted(set((int(x * CELL), int(y * CELL)) for y, x in zip(ys, xs) if math.hypot((x * CELL - CX) / RX, (y * CELL - CY) / RY) < .9))
n_l = 0
for i, (x, y) in enumerate(pts[::40]):
    for oy in ((-56, 56) if i % 2 else (56, -56)):
        if por('lanterna', x, y + oy, 70, 'top', .35, tenta=False if livre(x, y + oy, 70, 60) else True): n_l += 1; break
# árvores lunares em volta da clareira (copas em cima, tronco bloqueia), flores, cogumelos, rochas
for k in range(26):
    a = 2 * math.pi * k / 26 + rng.uniform(-.08, .08); r = rng.uniform(.84, .97)
    por('arvore' if k % 3 else 'arvorezinha', CX + RX * r * math.cos(a), CY + RY * r * math.sin(a), int(rng.uniform(190, 260) if k % 3 else 150), 'top', .25)
for nome, larg, qt in (('flores', 120, 12), ('cogumelos', 110, 9), ('rocha', 130, 4)):
    for _ in range(qt):
        a = rng.uniform(0, 2 * math.pi); r = rng.uniform(.35, .85)
        por(nome, CX + RX * r * math.cos(a), CY + RY * r * math.sin(a), larg, 'chao', .45 if nome == 'rocha' else 0)
# ---------- NPCs perto das casas certas
def frente(o, dy=None): x, y, w, h = o; return [int(x), int(y + (h / 2 + 34 if dy is None else dy))]
pos = {'lirien': frente(salao), 'aelyra': frente(templo), 'thalion': frente(casas[5]), 'selene': frente(casas[4])}
for npc in R['npcs']:
    if npc['id'] in pos: npc['x'], npc['y'] = pos[npc['id']]
    if npc.get('gryph'):   # mestre do hipogrifo ao lado do poleiro, no leste da vila
        gx, gy = CX + 620, CY + 440
        pl = por('poleiro', gx + 60, gy - 14, 190, 'chao', 0)
        if pl: npc['gryph'] = [int(pl[0]), int(pl[1])]; npc['x'], npc['y'] = int(pl[0] - 95), int(pl[1] + 14)
R['statue'] = [CX - 60, CY + 210]
R['labels'] = [{'k': 'label', 'x': CX, 'y': CY - 150, 't': 'Poço da Lua'}]
# ---------- gravar
top_mask = np.array(top)[..., 3] > 100
R['mask']['data'] = pack(mask); R['top']['data'] = pack(cv2.resize(top_mask.astype(np.uint8), (mask.shape[1], mask.shape[0]), interpolation=cv2.INTER_AREA) > 0)
base.convert('RGB').save('px/world/lunaria.png'); top.save('px/world/lunaria_top.png')
json.dump(wj, open('px/world/world.json', 'w'))
print('ok', len(ocup), 'peças; lanternas', n_l, {k: v for k, v in pos.items()}, 'sylvara ->', frente(tendas[1]))
