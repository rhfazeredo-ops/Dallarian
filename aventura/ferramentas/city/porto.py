# Porto de Brumamar refeito do zero (dez/2026), com as peças do dono e as texturas, inspirado em ref/cidades/porto_planta_ref1.jpg:
# baía em ferradura aberta para o sul, cais redondo no meio da água ligado ao norte por um passadiço, píeres com navios,
# praça do mercado com barracas na orla norte, Taverna da Âncora, casas subindo o morro, braço oeste dos pescadores,
# braço leste com o farol. É a vila onde se encontram humanos, elfos e Gor.
# Saída: px/world/porto.png, porto_top.png, porto_cena.json e /tmp/porto.json (o integrar_capital.py porto grava no world.json).
import numpy as np, cv2, random, json, math, base64
from PIL import Image
from montar import peca, orient
import pixelart as px
W, H, C = 6400, 4000, 16
rnd = random.Random(23)

def spline(pts, step=14):
    pts = [pts[0]] + list(pts) + [pts[-1]]; out = []
    for i in range(1, len(pts) - 2):
        p0, p1, p2, p3 = [np.array(p, float) for p in pts[i - 1:i + 3]]
        n = max(2, int(np.hypot(*(p2 - p1)) / step))
        for t in np.linspace(0, 1, n, endpoint=False):
            out.append(.5 * ((2 * p1) + (-p0 + p2) * t + (2 * p0 - 5 * p1 + 4 * p2 - p3) * t * t + (-p0 + 3 * p1 - 3 * p2 + p3) * t ** 3))
    out.append(np.array(pts[-1], float)); return np.array(out)
def blank(): return np.zeros((H, W), np.uint8)
def line(m, pts, w):
    sp = spline(pts); cv2.polylines(m, [np.int32(sp)], False, 255, int(w), cv2.LINE_8)
    for p in (sp[0], sp[-1]): cv2.circle(m, (int(p[0]), int(p[1])), int(w // 2), 255, -1)
    return sp
def rrect(m, cx, cy, w, h, r=120):
    x0, y0, x1, y1 = int(cx - w / 2), int(cy - h / 2), int(cx + w / 2), int(cy + h / 2)
    cv2.rectangle(m, (x0 + r, y0), (x1 - r, y1), 255, -1); cv2.rectangle(m, (x0, y0 + r), (x1, y1 - r), 255, -1)
    for x, y in ((x0 + r, y0 + r), (x1 - r, y0 + r), (x0 + r, y1 - r), (x1 - r, y1 - r)): cv2.circle(m, (x, y), r, 255, -1)
def disk(m, cx, cy, r): cv2.circle(m, (int(cx), int(cy)), int(r), 255, -1)
def ell(cx, cy, rx, ry, n=48, wob=0, seed=0, a0=0, a1=2 * math.pi):
    rr = random.Random(seed); ph = [rr.random() * 6.28 for _ in range(3)]
    return [(cx + rx * math.cos(a) * (1 + wob * math.sin(3 * a + ph[0]) * .6 + wob * .4 * math.sin(5 * a + ph[1])),
             cy + ry * math.sin(a) * (1 + wob * math.sin(2 * a + ph[2]) * .7)) for a in np.linspace(a0, a1, n)]

# ------------------------------------------------------------------ traçado: mar, baía em ferradura, orla, cais redondo
BAY = (3300, 2800); BRX, BRY = 1750, 1150
water = blank(); cv2.fillPoly(water, [np.int32(ell(*BAY, BRX, BRY, 64, .05, 4))], 255)
mar = ell(W / 2, H + 600, W * .62, 900, 64, .04, 9); cv2.fillPoly(water, [np.int32(mar)], 255)   # mar aberto ao sul
aven, lane, sq, deck = blank(), blank(), blank(), blank()
ORLA = ell(*BAY, BRX + 230, BRY + 230, 40, .03, 4, math.pi * .93, math.pi * 2.07)            # rua da orla, por cima da baía
line(aven, ORLA, 130)
line(aven, [(3200, 0), (3250, 700), (3300, 1250), (3300, 1460)], 130)                         # estrada do norte (Pradaria)
line(aven, [(0, 2000), (700, 2050), ORLA[0]], 120)                                             # estrada do oeste (Desfiladeiro)
line(aven, [(W, 2000), (5700, 2050), ORLA[-1]], 120)                                           # estrada do leste (Costa)
line(lane, [ORLA[0], (1250, 3100), (1050, 3450)], 100)                                         # braço oeste dos pescadores
line(lane, [ORLA[-1], (5350, 3100), (5600, 3450)], 100)                                        # braço leste, até o farol
MK = (2450, 1380); rrect(sq, *MK, 1000, 430, 120)                                              # Praça do Mercado
PZ = (3300, 1470); disk(sq, *PZ, 230)                                                          # Largo do Cais
GR = (4150, 1330); disk(sq, *GR, 170)                                                          # Pouso dos Grifos
for pts in ([(2000, 1180), (1700, 700), (1500, 300)], [(2800, 1170), (2900, 700), (3250, 700)], [(3250, 700), (3900, 650), (4500, 400)],
            [(3900, 1300), (4300, 900), (4900, 800)], [(4900, 800), (5400, 1300), (5650, 2050)], [(1500, 300), (900, 900), (700, 2050)],
            [(4500, 400), (5300, 300), (6000, 700)], [(1700, 700), (2400, 600), (2900, 700)]):
    line(lane, pts, 85)
# passadiço de madeira até o cais redondo, os píeres e os trapiches dos pescadores
CR = (3300, 2620); disk(deck, *CR, 240)
line(deck, [(3300, 1560), (3300, 2400)], 110)
for (a, b) in (((3530, 2620), (3980, 2620)), ((3070, 2620), (2620, 2620)), ((3300, 2850), (3300, 3250)), ((3470, 2790), (3760, 3060))): line(deck, [a, b], 80)
for y in (2350, 2800): line(deck, [(1500, y), (1900, y)], 70)
for y in (2350, 2800): line(deck, [(5100, y), (4700, y)], 70)
paved = cv2.bitwise_or(cv2.bitwise_or(aven, lane), sq)
water[paved > 0] = 0
terra_ = cv2.bitwise_and(cv2.bitwise_not(water), cv2.bitwise_not(deck))
dist_w = cv2.distanceTransform((water == 0).astype(np.uint8), cv2.DIST_L2, 5)
areia = ((dist_w > 0) & (dist_w < 110) & (paved == 0) & (deck == 0)).astype(np.uint8) * 255

# ------------------------------------------------------------------ chão
def tex(nm):
    t = np.array(Image.open(f'tex/t_{nm}.png').convert('RGB')); return np.tile(t, (-(-H // t.shape[0]), -(-W // t.shape[1]), 1))[:H, :W]
K3 = 3; gg = px.grama(-(-H // K3), -(-W // K3), [px.C(74, 133, 22), px.C(97, 152, 24), px.C(118, 168, 28), px.C(140, 186, 32), px.C(176, 212, 44)], 7)
fl = np.random.default_rng(9).random(gg.shape[:2]); fz = px.smooth_noise(gg.shape[0], gg.shape[1], 40, 3) > .62
for cor, lo, hi in (((236, 120, 160), 0, .006), ((246, 222, 90), .006, .012), ((240, 240, 236), .012, .016)): gg[fz & (fl >= lo) & (fl < hi)] = cor
img = np.ascontiguousarray(np.repeat(np.repeat(gg, K3, 0), K3, 1)[:H, :W])
def lay(nm, m):
    m = m > 0
    if m.any(): t = tex(nm); img[m] = t[m]
lay('areia', areia)
# água: mais escura longe da margem (fundo do mar)
lay('agua', water)
fundo = (cv2.distanceTransform(water, cv2.DIST_L2, 5) > 260); img[fundo] = (img[fundo] * .78).astype(np.uint8)
lay('rua_gasta', lane); lay('rua', aven); lay('lajota', sq); lay('tabua', deck)
def band(m, k, out=False):
    kk = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (2 * k + 1, 2 * k + 1))
    return (cv2.dilate(m, kk) > 0) & (m == 0) if out else (m > 0) & (cv2.erode(m, kk) == 0)
laj = tex('lajota')
def curb(m, k, out=False, cor=(120, 104, 86)):
    f = band(m, k, out); img[f] = np.clip(laj[f].astype(int) + 14, 0, 255)
    e = f & band(f.astype(np.uint8) * 255, 2); img[e] = cor
curb(paved, 9)
espuma = band(water, 10) & (deck == 0); img[espuma] = np.clip(img[espuma].astype(int) + 70, 0, 255)      # espuma branca na beira
bd = band(deck, 5); img[bd] = (92, 58, 30)                                                                # borda escura das tábuas
# anel vermelho do cais redondo (rosa dos ventos)
anel = blank(); cv2.circle(anel, CR, 236, 255, 26); img[anel > 0] = (176, 48, 40)
rosa = blank(); cv2.circle(rosa, CR, 150, 255, 6)
for k in range(8):
    a = k * math.pi / 4; L = 150 if k % 2 == 0 else 90
    cv2.line(rosa, CR, (int(CR[0] + math.cos(a) * L), int(CR[1] + math.sin(a) * L)), 255, 10 if k % 2 == 0 else 6)
img[rosa > 0] = (232, 214, 170)
base = Image.fromarray(img).convert('RGBA'); top = Image.new('RGBA', (W, H))
block = np.zeros((H, W), bool); solid = np.zeros((H, W), bool); cena = []
block |= (water > 0) & (deck == 0)

# ------------------------------------------------------------------ peças
S8 = 8; gh8, gw8 = H // S8, W // S8
occ = np.zeros((gh8, gw8), bool)
def small(m): return cv2.resize(m.astype(np.uint8) * 255, (gw8, gh8), interpolation=cv2.INTER_AREA) > 40
def pim(nm, k, w=None, h=None, sc=None):
    o = orient(peca(nm), k)
    if sc: w, h = o.width * sc, o.height * sc
    return o, int(w), int(h)
TINT = {'terracota': (6, .9, 1.0), 'marrom': (13, .55, .85), 'verde': (62, .45, .85), 'roxo': (138, .7, 1.0), 'ardosia': (110, .12, .9), 'vinho': (176, .7, .85), 'mar': (100, .8, .95)}
def tinge(a, t):
    hue, sm, vm = TINT[t]; rgb = a[..., :3].astype(int); r, g, b = rgb[..., 0], rgb[..., 1], rgb[..., 2]
    m = (b > r + 35) & (b > g + 15) & (a[..., 3] > 0)
    if not m.any(): return a
    hsv = cv2.cvtColor(a[..., :3].copy(), cv2.COLOR_RGB2HSV); hh = hsv[..., 0].astype(int)
    hsv[..., 0] = np.where(m, (hue + (hh - 118) * .5) % 180, hsv[..., 0]).astype(np.uint8)
    hsv[..., 1] = np.where(m, np.clip(hsv[..., 1] * sm, 0, 255), hsv[..., 1]).astype(np.uint8)
    hsv[..., 2] = np.where(m, np.clip(hsv[..., 2] * vm, 0, 255), hsv[..., 2]).astype(np.uint8)
    a = a.copy(); a[..., :3] = cv2.cvtColor(hsv, cv2.COLOR_HSV2RGB); return a
NPC = []; VIDA = {'vend': [], 'conv': [], 'pontos': [], 'casas': []}; LAB = []
def put(nm, cx, cy, sc=None, k=0, camada=2, bloq='cheio', ero=10, w=None, h=None, reg=True, tint=None, casa=False, ang=0):
    o, w, h = pim(nm, k, w, h, sc); X, Y = int(cx - w / 2), int(cy - h / 2)
    big = w > o.width * 1.4 or h > o.height * 1.4
    p = o.resize((max(1, w), max(1, h)), Image.NEAREST if big else Image.LANCZOS)
    if ang: p = p.rotate(ang, resample=Image.NEAREST, expand=True); w, h = p.size; X, Y = int(cx - w / 2), int(cy - h / 2)
    a = np.array(p); a[..., 3] = np.where(a[..., 3] > 110, 255, 0)
    if tint: a = tinge(a, tint)
    p = Image.fromarray(a, 'RGBA'); base.alpha_composite(p, (X, Y)) if X >= 0 and Y >= 0 else base.paste(p, (X, Y), p)
    if camada == 2: (top.alpha_composite(p, (X, Y)) if X >= 0 and Y >= 0 else top.paste(p, (X, Y), p))
    cena.append({'p': nm, 'x': X, 'y': Y, 'w': w, 'h': h, 'k': k, 'camada': camada, **({'tint': tint} if tint else {})})
    pm = a[..., 3] > 0
    if bloq == 'cheio': bmk = cv2.erode(pm.astype(np.uint8), np.ones((2 * ero + 1, 2 * ero + 1), np.uint8)) > 0
    elif bloq == 'pe':   # peça pequena (arbusto, pedra, lampião): um disco sólido na base, que o herói não atravessa
        bmk = None; cv2.circle(solid.view(np.uint8), (int(cx), int(cy + h * .1)), int(max(8, min(w, h) * .36)), 1, -1)
    elif bloq == 'tronco':
        bmk = np.zeros_like(pm); cv2.circle(bmk.view(np.uint8), (w // 2, int(h * .55)), int(max(12, min(w, h) * .12)), 1, -1)
    else: bmk = None
    if bmk is not None:
        y0, x0 = max(0, Y), max(0, X); y1, x1 = min(H, Y + h), min(W, X + w)
        if y1 > y0 and x1 > x0: block[y0:y1, x0:x1] |= bmk[y0 - Y:y1 - Y, x0 - X:x1 - X]
    if reg:
        y0, x0 = max(0, Y // S8), max(0, X // S8); y1, x1 = min(gh8, (Y + h) // S8 + 1), min(gw8, (X + w) // S8 + 1)
        occ[y0:y1, x0:x1] |= True
    if casa: VIDA['casas'].append([int(X + w / 2), int(Y + h + 14)])
    return (X, Y, w, h)
def fits(nm, cx, cy, sc, k, allow, gap=3):
    o, w, h = pim(nm, k, sc=sc); X, Y = int(cx - w / 2), int(cy - h / 2)
    x0, y0, x1, y1 = (X // S8) - gap, (Y // S8) - gap, (X + w) // S8 + gap, (Y + h) // S8 + gap
    if x0 < 0 or y0 < 0 or x1 >= gw8 or y1 >= gh8: return False
    return allow[y0:y1, x0:x1].all() and not occ[y0:y1, x0:x1].any()
def lab(x, y, t): LAB.append({'k': 'label', 'x': int(x), 'y': int(y), 't': t})

# navios atracados (casco sólido; ninguém anda na água)
for (x, y, ang, sc) in ((3770, 2452, 0, 2.0), (2830, 2452, 180, 2.0), (3468, 3060, 90, 2.0), (4060, 3060, 45, 1.3), (1720, 2475, 0, .8), (4880, 2475, 180, .8), (1720, 2925, 0, .8), (4880, 2925, 180, .8), (2300, 3500, 20, 1.1)):
    put('navio', x, y, sc=sc, camada=1, ero=6, ang=ang)
lab(3470, 3360, 'Navio Estrela-do-Mar'); lab(*CR[:1], CR[1] - 300, 'Cais Redondo') if False else lab(CR[0], CR[1] - 290, 'Cais Redondo')
# barris e caixotes nos píeres
for (x, y) in ((3200, 2500), (3400, 2740), (3960, 2660), (2640, 2580), (1850, 2380), (4760, 2380)): put(rnd.choice(['barris', 'caixotes']), x, y, sc=.28, camada=1, bloq='pe', reg=False)
# Praça do Mercado: barracas (guarda-sóis) com vendedores que só conversam
TIPOS = ['peixe', 'especiarias', 'tecidos', 'frutas', 'joias', 'tapetes', 'ervas', 'ceramica', 'queijos', 'peixe']
cores = ['barraca_vermelha', 'barraca_amarela', 'barraca_vermelha', 'barraca_verde']; ti = 0
for r_, yb in enumerate((1300, 1480)):
    for c_, xb in enumerate(range(2080, 2850, 190)):
        put(cores[(r_ + c_) % 4], xb, yb, sc=.5, camada=2, ero=10)
        vx, vy = xb - 18, yb + 58; VIDA['vend'].append({'x': vx, 'y': vy, 't': TIPOS[ti % len(TIPOS)], 'c': None}); ti += 1
lab(MK[0], MK[1] - 300, 'Praça do Mercado')
put('fonte', PZ[0], PZ[1] - 40, sc=.9, camada=1, bloq=None); cv2.circle(block.view(np.uint8), (PZ[0], PZ[1] - 40), 100, 1, -1)
lab(PZ[0], PZ[1] - 230, 'Largo do Cais'); lab(GR[0], GR[1] - 220, 'Pouso dos Grifos')
# farol no braço leste, capela no morro
X, Y, w, h = put('torre_mago', 5650, 3520, sc=1.0, camada=2, ero=12, tint='vinho'); lab(5650, Y - 50, 'Farol de Brumamar')
put('capela', 3250, 520, sc=.9, camada=2, ero=10, tint='mar'); lab(3250, 300, 'Capela dos Marinheiros')

# ------------------------------------------------------------------ marcos com NPCs (na porta)
def marco(nm, x, y, sc, k=0, tint=None): return put(nm, x, y, sc=sc * .58, k=k, camada=2, ero=10, tint=tint, casa=True)
X, Y, w, h = marco('taverna', 1880, 1050, 1.6, tint='mar'); lab(1880, Y - 60, 'Taverna da Âncora'); NPC.append(['bento', 1880, Y + h + 22, {'porta': 1}])
X, Y, w, h = marco('armazem', 3720, 1180, 1.4, tint='marrom'); lab(3720, Y - 60, 'Armazém do Nilo'); NPC.append(['nilo', 3720, Y + h + 22, {'porta': 1}])
X, Y, w, h = marco('biblioteca', 4500, 1000, 1.3, tint='ardosia'); lab(4500, Y - 60, 'Casa do Arqueólogo'); NPC.append(['doran', 4500, Y + h + 22, {'porta': 1}])
X, Y, w, h = marco('loja_toldo', 1500, 2900, 1.3, tint='terracota'); lab(1500, Y - 60, 'Peixaria da Corina'); NPC.append(['corina', 1500, Y + h + 22, {'porta': 1}])
X, Y, w, h = marco('armazem', 5250, 1650, 1.3, tint='terracota'); lab(5250, Y - 60, 'Entreposto Gor'); NPC.append(['grukk', 5250, Y + h + 22, {'porta': 1}])
X, Y, w, h = marco('alquimista', 2900, 1050, 1.3, tint='roxo'); lab(2900, Y - 60, 'Tenda Élfica de Elandra'); NPC.append(['elandra', 2900, Y + h + 22, {'porta': 1}])

porta = np.zeros((H, W), bool)
# frente das portas livre (nada de casa tampando a entrada da taverna ou das lojas)
for e in NPC:
    gx, gy = int(e[1]) // S8, int(e[2]) // S8; occ[max(0, gy - 2):gy + 20, max(0, gx - 12):gx + 12] = True
    x0, y0 = int(e[1]) - 55, int(e[2]) - 12; t = tex('rua_gasta')[y0:y0 + 170, x0:x0 + 110]
    a = np.array(base.crop((x0, y0, x0 + 110, y0 + 170))); m = ~block[y0:y0 + 170, x0:x0 + 110]; a[..., :3][m] = t[m]
    base.paste(Image.fromarray(a), (x0, y0)); porta[y0:y0 + 170, x0:x0 + 110] = m
# ------------------------------------------------------------------ casas no morro e nos braços
pav8 = small(paved > 0); wat8 = small(water > 0); dk8 = small(deck > 0)
d8 = cv2.distanceTransform((~pav8).astype(np.uint8), cv2.DIST_L2, 5)
dw = cv2.distanceTransform((~wat8).astype(np.uint8), cv2.DIST_L2, 5)
borda8 = np.zeros((gh8, gw8), bool); borda8[:20, :] = borda8[-20:, :] = borda8[:, :20] = borda8[:, -20:] = True
allow = (d8 > 1.6) & (dw > 10) & ~dk8 & ~borda8
gy_, gx_ = np.gradient(cv2.GaussianBlur(d8, (0, 0), 3))
LISTA = ['casa_peq', 'casa_ret', 'casa_L', 'casa_T', 'casa_2tel', 'casa_geminada', 'casa_quintal', 'casa_esquina_L', 'sobrado_chamine', 'casa_4aguas', 'armazem', 'casa_3tel']
CORES = ['mar', 'mar', None, 'terracota', 'ardosia', 'mar', 'vinho']
cnt = 0
for passo in range(3):
    cand = np.argwhere(allow & (d8 > 2.2) & (d8 < 4.5)); rnd.shuffle(cand := [tuple(c) for c in cand])
    for (gy, gx) in cand:
        if occ[gy, gx] or not allow[gy, gx]: continue
        nx, ny = gx_[gy, gx], gy_[gy, gx]; nn = math.hypot(nx, ny)
        if nn < 1e-3: continue
        nx, ny = nx / nn, ny / nn; pxx, pyy = gx * S8, gy * S8
        for tt in range(10):
            nm = rnd.choice(LISTA); sc = rnd.uniform(.66, .84) if nm != 'armazem' else .72
            o = peca(nm); longo_h = o.width >= o.height
            ks = ([0, 4] if abs(ny) > abs(nx) else [1, 3]) if longo_h else ([1, 3] if abs(ny) > abs(nx) else [0, 4])
            if rnd.random() < .25: ks = [0, 4]
            k = rnd.choice(ks); oo, w, h = pim(nm, k, sc=sc)
            half = abs(nx) * w / 2 + abs(ny) * h / 2; cx, cy = pxx + nx * (half + 10), pyy + ny * (half + 10)
            if fits(nm, cx, cy, sc, k, allow, gap=1): put(nm, cx, cy, sc=sc, k=k, camada=2, ero=8, tint=rnd.choice(CORES), casa=True); cnt += 1; break
print('casas', cnt)

# ------------------------------------------------------------------ árvores, arbustos, pedras na costa
PEQ = {'arbusto_grande': .27, 'arbusto_pequeno': .4, 'roseira': .22, 'pedras': .27}   # escala de cada peça pequena (≈ 40–55 px)
freeG = ~occ & ~pav8 & ~wat8 & ~dk8 & (dw > 4) & (d8 > 1.5)
left = freeG.copy(); dt = cv2.distanceTransform(left.astype(np.uint8), cv2.DIST_L2, 5); it = 0; nt = 0
while True:
    if it % 25 == 0: dt = cv2.distanceTransform(left.astype(np.uint8), cv2.DIST_L2, 5)
    it += 1; y, x = np.unravel_index(np.argmax(dt), dt.shape); r = dt[y, x]
    if r < 3.5: break
    rr = min(r, 13); cv2.circle(left.view(np.uint8), (x, y), int(rr * 1.25), 0, -1); cv2.circle(dt, (x, y), int(rr * 1.25), 0, -1)
    X, Y = x * S8, y * S8
    if rr >= 9:
        nm = rnd.choice(['arvore_grande', 'arvore_media', 'pinheiro', 'arvore_media', 'macieira'])
        D = 2 * rr * S8 * 1.25; put(nm, X, Y, w=D, h=D, k=rnd.randrange(4), camada=2, bloq='tronco', reg=False); nt += 1
    else:
        for j in range(rnd.randint(1, 3)):   # moitinhas no tamanho natural da peça (pequenas, sem esticar)
            nm = rnd.choice(['arbusto_grande', 'arbusto_pequeno', 'roseira', 'pedras', 'arbusto_grande'])
            sc = PEQ[nm] * rnd.uniform(.9, 1.1); ox, oy = (0, 0) if j == 0 else (rnd.uniform(-rr, rr) * S8 * .8, rnd.uniform(-rr, rr) * S8 * .8)
            put(nm, X + ox, Y + oy, sc=sc, k=rnd.randrange(4) if nm == 'pedras' else 0, camada=1, bloq='pe', reg=False)
print('árvores', nt)
# pedras ao longo da costa (na areia, sem tampar as ruas)
cost = np.argwhere((areia > 0)[::8, ::8]); pos = []
for i in rnd.sample(range(len(cost)), min(len(cost), 4000)):
    y, x = cost[i] * 8
    if dist_w[y, x] > 60 or block[y, x] or any(abs(y - a) + abs(x - b) < 160 for a, b in pos): continue
    pos.append((y, x))
for (y, x) in pos[:90]: put('pedras', x, y, sc=rnd.uniform(.2, .3), k=rnd.randrange(4), camada=1, bloq='pe', reg=False)
# lampiões na orla
inav = cv2.distanceTransform(aven, cv2.DIST_L2, 5); pos = []
borda = np.argwhere((inav > 10) & (inav < 13))
for i in rnd.sample(range(len(borda)), min(len(borda), 20000)):
    y, x = borda[i]
    if all(abs(y - a) + abs(x - b) > 300 for a, b in pos) and not block[max(0, y - 30):y + 30, max(0, x - 30):x + 30].any(): pos.append((y, x))
for (y, x) in pos: put('lampiao', x, y, sc=.27, camada=2, bloq='pe', reg=False)

# ------------------------------------------------------------------ NPCs
NPC.append(['lysa', GR[0] - 95, GR[1] + 14, {'gryph': [GR[0], GR[1] - 10]}])
NPC.append(['ivo', 3300, 3180])
GD = ['gd_h1', 'gd_h2', 'gd_h3', 'gd_h4']; g = 0
def guarda(x, y, d):
    global g; NPC.append([GD[g % 4], x, y, {'guard': d}]); g += 1
guarda(3170, 1600, 'down'); guarda(3430, 1600, 'down'); guarda(400, 1940, 'right'); guarda(400, 2120, 'right')
guarda(6000, 1940, 'left'); guarda(6000, 2120, 'left'); guarda(3150, 300, 'down'); guarda(3350, 300, 'down')
PAT = [('mt_h1', [(500, 2040), (1300, 2300), (2200, 1650), (3300, 1460), (4400, 1650), (5300, 2300), (5900, 2040)]),
       ('mt_h2', [(3250, 200), (3300, 1250), (2450, 1650), (2000, 1200), (1500, 300)])]
for sid, pts in PAT: NPC.append([sid, pts[0][0], pts[0][1], {'patrol': [[int(a), int(b)] for a, b in pts]}])
VIDA['pontos'] = [[int(x), int(y)] for x, y in (PZ, MK, GR, (CR[0], CR[1] - 120), (1880, 1200), (1250, 3100), (5350, 3100), (3250, 650), (900, 900), (4900, 800), (3800, 2620), (2700, 2620), (5650, 3700), (700, 2050), (5700, 2050))]
VIDA['conv'] = []

# ------------------------------------------------------------------ grades
gh, gw = H // C, W // C
G = (block.reshape(gh, C, gw, C).mean((1, 3)) > .35) | (solid.reshape(gh, C, gw, C).mean((1, 3)) > .2)
ta = np.array(top)[..., 3] > 0; TG = ta.reshape(gh, C, gw, C).mean((1, 3)) > .5
pv = ((cv2.bitwise_or(paved, deck) > 0) | porta).reshape(gh, C, gw, C).mean((1, 3)) > .5
Gd = cv2.dilate(G.astype(np.uint8), np.ones((3, 3), np.uint8)) > 0
RD = pv & ~Gd & ~TG
n, labl, st, _ = cv2.connectedComponentsWithStats(RD.astype(np.uint8), 4)
big = 1 + np.argmax(st[1:, cv2.CC_STAT_AREA]); RD = labl == big
WT = ((water > 0) & (deck == 0)).reshape(gh, C, gw, C).mean((1, 3)) > .5
enc = lambda M: base64.b64encode(np.packbits(M.astype(np.uint8).ravel()).tobytes()).decode()
out = {'mask': {'cell': C, 'w': gw, 'h': gh, 'data': enc(G)}, 'top': {'cell': C, 'w': gw, 'h': gh, 'data': enc(TG)},
       'road': {'cell': C, 'w': gw, 'h': gh, 'data': enc(RD)}, 'water': {'kind': 'agua', 'cell': C, 'w': gw, 'h': gh, 'data': enc(WT)},
       'npcs': NPC, 'labels': LAB, 'vida': VIDA, 'statue': [PZ[0], PZ[1] + 120], 'w': W, 'h': H}
json.dump(out, open('/tmp/porto.json', 'w'))
json.dump(cena, open('../px/world/porto_cena.json', 'w'))
base.convert('RGB').save('../px/world/porto.png'); top.save('../px/world/porto_top.png')
base.convert('RGB').resize((W // 6, H // 6), Image.BOX).save('/tmp/porto_small.png')
print('ok', len(cena), len(VIDA['casas']))
