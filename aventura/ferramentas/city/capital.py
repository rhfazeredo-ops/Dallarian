# Cidade Real de Aldren — a capital, montada do zero com as peças do dono (assets/pecas) e as texturas (tex/).
# Traçado próprio (não vem de planta): praça da fonte no centro, 4 avenidas até os portões, anel de ruas,
# castelo no nordeste (fosso e ponte levadiça), catedral no noroeste, grande mercado no sudoeste, rio ao sul
# com pontes, bairro arcano a leste, quartel e campo de treino no sudeste, casas preenchendo as quadras.
# Saída: px/world/vila.png (chão + coisas baixas), vila_top.png (telhados/copas), vila_cena.json e /tmp/capital.json
# (máscaras, NPCs, vida da cidade) que o integrar_capital.py grava no world.json.
import numpy as np, cv2, random, json, math, base64
from PIL import Image
from montar import peca, orient
W, H, C = 7040, 6400, 16
rnd = random.Random(11)
PC = (3520, 3150)

def spline(pts, step=14):
    pts = [pts[0]] + list(pts) + [pts[-1]]; out = []
    for i in range(1, len(pts) - 2):
        p0, p1, p2, p3 = [np.array(p, float) for p in pts[i - 1:i + 3]]
        n = max(2, int(np.hypot(*(p2 - p1)) / step))
        for t in np.linspace(0, 1, n, endpoint=False):
            out.append(.5 * ((2 * p1) + (-p0 + p2) * t + (2 * p0 - 5 * p1 + 4 * p2 - p3) * t * t + (-p0 + 3 * p1 - 3 * p2 + p3) * t ** 3))
    out.append(np.array(pts[-1], float)); return np.array(out)
def blank(): return np.zeros((H, W), np.uint8)
def line(m, pts, w, closed=False):
    sp = spline(pts) if not closed else spline(list(pts) + [pts[0], pts[1]])
    cv2.polylines(m, [np.int32(sp)], closed, 255, int(w), cv2.LINE_8)
    for p in (sp[0], sp[-1]): cv2.circle(m, (int(p[0]), int(p[1])), int(w // 2), 255, -1)
    return sp
def rrect(m, cx, cy, w, h, r=120):
    x0, y0, x1, y1 = int(cx - w / 2), int(cy - h / 2), int(cx + w / 2), int(cy + h / 2)
    cv2.rectangle(m, (x0 + r, y0), (x1 - r, y1), 255, -1); cv2.rectangle(m, (x0, y0 + r), (x1, y1 - r), 255, -1)
    for x, y in ((x0 + r, y0 + r), (x1 - r, y0 + r), (x0 + r, y1 - r), (x1 - r, y1 - r)): cv2.circle(m, (x, y), r, 255, -1)
def disk(m, cx, cy, r): cv2.circle(m, (int(cx), int(cy)), int(r), 255, -1)
def ell(cx, cy, rx, ry, n=24, wob=0, seed=0):
    rr = random.Random(seed); ph = [rr.random() * 6.28 for _ in range(3)]
    return [(cx + rx * math.cos(a) * (1 + wob * math.sin(3 * a + ph[0]) * .6 + wob * .4 * math.sin(5 * a + ph[1])),
             cy + ry * math.sin(a) * (1 + wob * math.sin(2 * a + ph[2]) * .7)) for a in np.linspace(0, 2 * math.pi, n, endpoint=False)]

# ------------------------------------------------------------------ traçado
city = blank(); cv2.fillPoly(city, [np.int32(ell(PC[0], PC[1] + 80, 3050, 2700, 48, .07, 3))], 255)
aven, lane, sq, court, terra, water, moat, field, horta, cemit, flor = (blank() for _ in range(11))
A_W = [(0, 3200), (700, 3215), (1500, 3185), (2400, 3165), PC]
A_E = [PC, (4600, 3165), (5500, 3190), (6340, 3215), (W, 3200)]
A_N = [PC, (3520, 2400), (3500, 1500), (3520, 500), (3520, 0)]
A_S = [PC, (3520, 3900), (3540, 4800), (3520, 5900), (3520, H)]
for a in (A_W, A_E, A_N, A_S): line(aven, a, 130)
RING = ell(PC[0], PC[1], 1520, 1260, 20, .03, 5); line(lane, RING, 100, closed=True)
disk(sq, *PC, 330)                                                   # Praça da Fonte
river = [(0, 4820), (900, 4700), (1900, 4790), (2800, 4660), (3520, 4700), (4400, 4820), (5300, 4680), (6200, 4760), (W, 4700)]
rsp = line(water, river, 170)
# bairros e quadras
CAT = (1650, 1250); rrect(sq, 1700, 2150, 900, 400, 120)          # Catedral e o adro
line(lane, [(2140, 2150), (2470, 2280)], 90)
rrect(cemit, 700, 1350, 700, 850, 140)
MK = (2300, 3980); rrect(sq, *MK, 1250, 640, 120)                  # Grande Mercado
line(lane, [(2300, 3660), (2300, 3260)], 90); line(lane, [(2930, 3980), (3420, 3980)], 90)
GR = (4250, 2650); disk(sq, *GR, 170)                              # Pouso dos Grifos
line(lane, [PC, (3900, 2880), GR, (4600, 2250)], 90)
line(lane, [PC, (3100, 2850), (2620, 2380)], 90)
line(lane, [PC, (3950, 3500), (4560, 3950), (5000, 4350)], 90)
CAS = (5350, 1250); CW_, CH_ = 1250, 950                           # Castelo: pátio, muralha e fosso
rrect(moat, CAS[0], CAS[1], CW_ + 380, CH_ + 380, 260); m2 = blank(); rrect(m2, CAS[0], CAS[1], CW_ + 80, CH_ + 80, 120); moat[m2 > 0] = 0
rrect(court, CAS[0], CAS[1], CW_ - 60, CH_ - 60, 90)
line(aven, [(CAS[0], CAS[1] + CH_ / 2 + 360), (CAS[0], CAS[1] + CH_ / 2 - 100)], 150)        # ponte levadiça
line(aven, [(4600, 2250), (5000, 2100), (CAS[0], CAS[1] + CH_ / 2 + 330)], 120)
ARC = (5700, 2650); disk(sq, *ARC, 200)                             # Círculo Arcano
line(lane, [(5000, 2100), (5450, 2400), ARC, (5900, 3110)], 85)
TR = (5250, 5450); rrect(terra, *TR, 1000, 600, 80)                # Campo de Treino
line(lane, [(3540, 5400), (4600, 5450)], 85)
line(lane, [(1050, 5450), (3540, 5400)], 85)
line(lane, [(1500, 3300), (1450, 4100), (1400, 4760), (1350, 5450)], 80)                    # rua da ponte oeste
line(lane, [(5650, 3300), (5700, 4000), (5650, 4720), (5600, 5100)], 80)                    # rua da ponte leste
line(lane, [(800, 4380), (1450, 4350), (1700, 4380)], 70); line(lane, [(4700, 4400), (5650, 4380), (6300, 4420)], 70)
line(lane, [(2200, 5450), (2300, 6000), (2250, 6300)], 70); line(lane, [(4500, 5450), (4600, 6050)], 70)
line(lane, [(1000, 2250), (1100, 2800), (1500, 3200)], 70); line(lane, [(6000, 3220), (6100, 2600), (6050, 2000)], 70)
line(lane, [(2620, 2380), (2500, 1600), (2700, 900), (3500, 800)], 70)
line(lane, [(4400, 3220), (4500, 3700), (4000, 4000)], 65)
line(lane, [(1500, 3200), (1550, 2300), (1700, 1980)], 70)
# campos fora da cidade
for (x, y, w, h, m) in ((800, 600, 1100, 700, field), (6300, 5700, 1100, 800, field), (1000, 5950, 1300, 500, horta), (6250, 650, 900, 600, horta), (550, 5300, 600, 500, field)):
    rrect(m, x, y, w, h, 40)
for m in (field, horta): m[city > 0] = 0
# canteiros de flores
for (x, y) in ((PC[0] - 330, PC[1] - 330), (PC[0] + 330, PC[1] - 330), (PC[0] - 330, PC[1] + 330), (PC[0] + 330, PC[1] + 330)): pass
paved = cv2.bitwise_or(cv2.bitwise_or(aven, lane), cv2.bitwise_or(sq, court))
bridge = cv2.bitwise_and(paved, cv2.dilate(water, np.ones((5, 5), np.uint8)))
water[paved > 0] = 0; moat[paved > 0] = 0

# ------------------------------------------------------------------ chão
def tex(nm):
    t = np.array(Image.open(f'tex/t_{nm}.png').convert('RGB')); return np.tile(t, (-(-H // t.shape[0]), -(-W // t.shape[1]), 1))[:H, :W]
import pixelart as px
K3 = 3; gg = px.grama(-(-H // K3), -(-W // K3), [px.C(74, 133, 22), px.C(97, 152, 24), px.C(118, 168, 28), px.C(140, 186, 32), px.C(176, 212, 44)], 7)
fl = np.random.default_rng(9).random(gg.shape[:2]); fz = px.smooth_noise(gg.shape[0], gg.shape[1], 40, 3) > .62
for cor, lo, hi in (((236, 120, 160), 0, .006), ((246, 222, 90), .006, .012), ((240, 240, 236), .012, .016)): gg[fz & (fl >= lo) & (fl < hi)] = cor
img = np.ascontiguousarray(np.repeat(np.repeat(gg, K3, 0), K3, 1)[:H, :W])
yy, xx = np.mgrid[0:H:8, 0:W:8]
nz = (np.sin(xx / 410.) + np.sin(yy / 330. + xx / 700.) + np.sin((xx + yy) / 260.)).astype(np.float32)
nz = cv2.resize(nz, (W, H), interpolation=cv2.INTER_LINEAR)
def lay(nm, m):
    if m.any(): t = tex(nm); img[m] = t[m]
lay('grama_cemit', cemit > 0); lay('trigo', field > 0); lay('horta', horta > 0); lay('terra', terra > 0)
lay('agua', water > 0); lay('fosso', moat > 0)
lay('rua_gasta', lane > 0); lay('rua', aven > 0); lay('lajota', sq > 0); lay('piso_castelo', court > 0)
def band(m, k, out=False):
    kk = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (2 * k + 1, 2 * k + 1))
    return (cv2.dilate(m, kk) > 0) & (m == 0) if out else (m > 0) & (cv2.erode(m, kk) == 0)
laj = tex('lajota')
def curb(m, k, out=False, cor=(120, 104, 86)):
    f = band(m, k, out); img[f] = np.clip(laj[f].astype(int) + 14, 0, 255)
    e = f & band(f.astype(np.uint8) * 255, 2); img[e] = cor
paved_all = paved.copy()
curb(paved_all, 9); curb(cv2.bitwise_or(water, moat), 16, out=True); curb(terra, 8)
bm = bridge.copy(); bm[cv2.dilate(water, np.ones((3, 3), np.uint8)) == 0] = 0
for m in (field, horta):
    f = band(m, 6); img[f] = (138, 94, 52); img[f & band(f.astype(np.uint8) * 255, 2)] = (70, 44, 24)
# sombra suave na margem da água
sh = band(cv2.bitwise_or(water, moat), 6); img[sh] = (img[sh] * .7).astype(np.uint8)
# parapeito das pontes
pb = band(cv2.dilate(bridge, np.ones((25, 25), np.uint8)), 12) & (cv2.dilate(water, np.ones((60, 60), np.uint8)) > 0) & (paved > 0)
img[pb] = (196, 180, 150); img[pb & band(pb.astype(np.uint8) * 255, 3)] = (98, 82, 66)

base = Image.fromarray(img).convert('RGBA'); top = Image.new('RGBA', (W, H))
block = np.zeros((H, W), bool); cena = []
block |= (water > 0) | (moat > 0)
block |= pb
# ------------------------------------------------------------------ peças
S8 = 8; gh8, gw8 = H // S8, W // S8
occ = np.zeros((gh8, gw8), bool)
def small(m): return cv2.resize(m.astype(np.uint8) * 255, (gw8, gh8), interpolation=cv2.INTER_AREA) > 40
def pim(nm, k, w=None, h=None, sc=None):
    o = orient(peca(nm), k)
    if sc: w, h = o.width * sc, o.height * sc
    return o, int(w), int(h)
TINT = {'terracota': (6, .9, 1.0), 'marrom': (13, .55, .85), 'verde': (62, .45, .85), 'roxo': (138, .7, 1.0), 'ardosia': (110, .12, .9), 'vinho': (176, .7, .85)}
def tinge(a, t):
    hue, sm, vm = TINT[t]; rgb = a[..., :3].astype(int); r, g, b = rgb[..., 0], rgb[..., 1], rgb[..., 2]
    m = (b > r + 35) & (b > g + 15) & (a[..., 3] > 0)
    if not m.any(): return a
    hsv = cv2.cvtColor(a[..., :3].copy(), cv2.COLOR_RGB2HSV); hh = hsv[..., 0].astype(int)
    hsv[..., 0] = np.where(m, (hue + (hh - 118) * .5) % 180, hsv[..., 0]).astype(np.uint8)
    hsv[..., 1] = np.where(m, np.clip(hsv[..., 1] * sm, 0, 255), hsv[..., 1]).astype(np.uint8)
    hsv[..., 2] = np.where(m, np.clip(hsv[..., 2] * vm, 0, 255), hsv[..., 2]).astype(np.uint8)
    a = a.copy(); a[..., :3] = cv2.cvtColor(hsv, cv2.COLOR_HSV2RGB); return a
def put(nm, cx, cy, sc=None, k=0, camada=2, bloq='cheio', ero=10, w=None, h=None, reg=True, tint=None, casa=False):
    o, w, h = pim(nm, k, w, h, sc); X, Y = int(cx - w / 2), int(cy - h / 2)
    big = w > o.width * 1.4 or h > o.height * 1.4
    p = o.resize((max(1, w), max(1, h)), Image.NEAREST if big else Image.LANCZOS); a = np.array(p); a[..., 3] = np.where(a[..., 3] > 110, 255, 0)
    if tint: a = tinge(a, tint)
    p = Image.fromarray(a, 'RGBA'); base.alpha_composite(p, (X, Y)) if X >= 0 and Y >= 0 else base.paste(p, (X, Y), p)
    if camada == 2: (top.alpha_composite(p, (X, Y)) if X >= 0 and Y >= 0 else top.paste(p, (X, Y), p))
    cena.append({'p': nm, 'x': X, 'y': Y, 'w': w, 'h': h, 'k': k, 'camada': camada, **({'tint': tint} if tint else {})})
    pm = a[..., 3] > 0
    if bloq == 'cheio': bmk = cv2.erode(pm.astype(np.uint8), np.ones((2 * ero + 1, 2 * ero + 1), np.uint8)) > 0
    elif bloq == 'tronco':
        bmk = np.zeros_like(pm); cv2.circle(bmk.view(np.uint8), (w // 2, int(h * .55)), int(max(12, min(w, h) * .12)), 1, -1)
    elif bloq == 'postes':
        bmk = pm.copy(); bmk[:, int(w * .27):int(w * .73)] = False; bmk = cv2.erode(bmk.astype(np.uint8), np.ones((9, 9), np.uint8)) > 0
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
NPC = []; VIDA = {'vend': [], 'conv': [], 'pontos': [], 'casas': []}; LAB = []
def lab(x, y, t): LAB.append({'k': 'label', 'x': int(x), 'y': int(y), 't': t})

# Praça da Fonte
put('fonte', PC[0], PC[1], sc=1.3, camada=1, bloq=None)
cv2.circle(block.view(np.uint8), PC, 145, 1, -1)
for a in range(8):
    ang = a * math.pi / 4 + math.pi / 8; x, y = PC[0] + 285 * math.cos(ang), PC[1] + 285 * math.sin(ang)
    put('lampiao', x, y, sc=.4, camada=2, ero=10)
for (dx, dy) in ((-150, -100), (150, -100), (-150, 100), (150, 100)):
    put('banco', PC[0] + dx * 1.45, PC[1] + dy * 1.6, sc=.24, k=0, camada=1, ero=6)
lab(PC[0], PC[1] - 380, 'Praça da Fonte')
# Castelo
cx, cy = CAS
put('torre_menagem', cx - 80, cy - 140, sc=1.55, camada=2, ero=12)
put('salao_trono', cx + 400, cy - 230, sc=.95, k=1, camada=2, ero=12)
put('torre_castelo', cx - 450, cy - 250, sc=1.05, camada=2, ero=10)
put('ala_castelo', cx - 470, cy + 110, sc=.95, k=1, camada=2, ero=10)
put('jardim_mago', cx + 380, cy + 230, sc=.7, camada=1, bloq='cheio', ero=24)
mh, mv = peca('muralha_h'), peca('muralha_v')
x0, x1, y0, y1 = cx - CW_ / 2, cx + CW_ / 2, cy - CH_ / 2, cy + CH_ / 2
def wall_h(xa, xb, y):
    n = max(1, round((xb - xa) / 240)); L = (xb - xa) / n
    for i in range(n): put('muralha_h', xa + L * (i + .5), y, w=L + 8, h=78, camada=2, ero=5)
def wall_v(x, ya, yb):
    n = max(1, round((yb - ya) / 255)); L = (yb - ya) / n
    for i in range(n): put('muralha_v', x, ya + L * (i + .5), w=80, h=L + 8, camada=2, ero=5)
wall_h(x0, x1, y0); wall_v(x0, y0, y1); wall_v(x1, y0, y1)
wall_h(x0, cx - 150, y1); wall_h(cx + 150, x1, y1)
for (x, y) in ((x0, y0), (x1, y0), (x0, y1), (x1, y1)): put('torre_esquina', x, y, sc=.62, camada=2, ero=8)
put('portao_castelo', cx, y1 - 10, sc=.8, camada=2, bloq='postes')
put('ponte_levadica', cx, y1 + 190, sc=.62, k=1, camada=1, bloq=None)
for bx in (cx - 200, cx + 200): put('bandeira', bx, y1 + 110, sc=.3, camada=2, bloq=None)
lab(cx, y0 - 280, 'Castelo Real de Aldren')
for (dx, dy) in ((-430, 400), (430, 400), (-160, 300), (160, 300)): put('lampiao', cx + dx, cy + dy, sc=.4, camada=2, ero=8, reg=False)
put('barris', cx + 560, cy - 380, sc=.2, camada=1, ero=4, reg=False); put('caixotes', cx + 500, cy - 330, sc=.2, camada=1, ero=4, reg=False)
put('carroca', cx - 300, cy + 390, sc=.26, camada=1, ero=6, reg=False); put('poco', cx + 120, cy + 420, sc=.34, camada=1, ero=8, reg=False)
for bx in (cx - 380, cx + 220): put('bandeira', bx, cy - 410, sc=.3, camada=2, bloq=None, reg=False)
occ[int((cy - CH_ / 2 - 260) / S8):int((cy + CH_ / 2 + 260) / S8), int((cx - CW_ / 2 - 260) / S8):int((cx + CW_ / 2 + 260) / S8)] = True
# Catedral, capela e cemitério
put('catedral', CAT[0], CAT[1] + 150, sc=1.55, camada=2, ero=12); lab(CAT[0], CAT[1] - 260, 'Catedral da Luz')
put('capela', 2250, 1450, sc=.85, camada=2, ero=10)
for gy in range(1040, 1700, 80):
    for gx in range(440, 980, 90): put('lapides', gx, gy, sc=.2, camada=1, ero=6)
lab(700, 870, 'Cemitério')
for (x, y) in ((1400, 2150), (2000, 2150)): put('canteiro_redondo', x, y, sc=.45, camada=1, ero=10)
put('poco', 1700, 2190, sc=.38, camada=1, ero=8)
# Grande Mercado: barracas em fileiras, vendedores (só conversam) e fregueses negociando
TIPOS = ['frutas', 'peixe', 'tecidos', 'especiarias', 'joias', 'pao', 'flores', 'tapetes', 'ervas', 'queijos', 'ceramica', 'brinquedos']
cores = ['barraca_vermelha', 'barraca_amarela', 'barraca_verde']; ti = 0
for r_, yb in enumerate((3770, 3975, 4180)):
    for c_, xb in enumerate(range(1810, 2850, 200)):
        nm = cores[(r_ + c_) % 3]; put(nm, xb, yb, sc=.5, camada=2, ero=10)
        vx, vy = xb - 18, yb + 58; VIDA['vend'].append({'x': vx, 'y': vy, 't': TIPOS[ti % len(TIPOS)], 'c': [vx + 34, vy + 22] if (r_ * 3 + c_) % 3 != 2 else None}); ti += 1
        if c_ % 2 == 0: put(rnd.choice(['barris', 'caixotes', 'sacos_feno']), xb + 82, yb + 20, sc=.17, camada=1, ero=4)
lab(MK[0], MK[1] - 360, 'Grande Mercado')
# barracas soltas na Praça e no Pouso
for (x, y, k) in ((PC[0] - 560, PC[1] - 360, 0), (PC[0] + 560, PC[1] + 320, 0), (PC[0] - 590, PC[1] + 300, 0)):
    pass
# Pouso dos Grifos
lab(GR[0], GR[1] - 260, 'Pouso dos Grifos')
# Círculo Arcano
put('torre_mago', ARC[0], ARC[1] - 340, sc=.95, camada=2, ero=12, tint='roxo')
put('jardim_mago', ARC[0], ARC[1], sc=.6, camada=1, bloq='cheio', ero=28)
lab(ARC[0], ARC[1] - 820, 'Círculo Arcano')
# Campo de treino e quartel
for (dx, dy) in ((-320, -120), (-160, -120), (0, -120), (-320, 120), (-160, 120), (0, 120)): put('bonecos_treino', TR[0] + dx, TR[1] + dy, sc=.26, camada=1, ero=8)
put('guarita', TR[0] + 360, TR[1] - 150, sc=.85, camada=2, ero=8); put('guarita', TR[0] + 360, TR[1] + 130, sc=.85, camada=2, ero=8)
lab(TR[0], TR[1] - 380, 'Campo de Treino')
occ[small(terra > 0) | small(sq > 0) | small(court > 0)] = True
# Portões da cidade (arco + torres + trechos de muralha)
GSC = .95   # portões maiores (dono, dez/2026): passagem mais larga, torres encostadas na muralha
def topo_sem_passagem(nm, cx, cy, sc, k):   # na camada de cima só torres e o telhado azul do arco: a passagem fica embaixo do herói
    o, w, h = pim(nm, k, sc=sc); X, Y = int(cx - w / 2), int(cy - h / 2)
    a = np.array(o.resize((w, h), Image.LANCZOS)); a[..., 3] = np.where(a[..., 3] > 110, 255, 0)
    azul = (a[..., 2].astype(int) > a[..., 0].astype(int) + 40) & (a[..., 2] > 110)
    if k == 0: faixa = np.zeros((h, w), bool); faixa[:, int(w * .27):int(w * .73)] = True; linha = azul[:, int(w * .35):int(w * .65)].mean(1) > .5; telhado = np.repeat(linha[:, None], w, 1)
    else: faixa = np.zeros((h, w), bool); faixa[int(h * .27):int(h * .73), :] = True; col = azul[int(h * .35):int(h * .65), :].mean(0) > .5; telhado = np.repeat(col[None, :], h, 0)
    telhado = cv2.dilate(telhado.astype(np.uint8), np.ones((5, 5), np.uint8)) > 0
    a[faixa & ~telhado, 3] = 0; top.alpha_composite(Image.fromarray(a), (X, Y))
def redesenha_portao(cx, cy, k):   # o muro entra por baixo das torres: o portão é desenhado de novo por cima dele (chão e camada de cima)
    o, w, h = pim('portao_principal', k, sc=GSC); X, Y = int(cx - w / 2), int(cy - h / 2)
    a = np.array(o.resize((w, h), Image.LANCZOS)); a[..., 3] = np.where(a[..., 3] > 110, 255, 0); base.alpha_composite(Image.fromarray(a), (X, Y))
    ys, xs = np.nonzero(a[..., 3] > 0); tm = top.crop((X, Y, X + w, Y + h)); ta = np.array(tm); ta[ys, xs, 3] = 0; top.paste(Image.fromarray(ta), (X, Y))   # tira o muro da camada de cima onde o portão está
    topo_sem_passagem('portao_principal', cx, cy, GSC, k)
def gate(cx, cy, vert):
    if vert:   # estrada passa na vertical (portão norte/sul)
        _, gw, gh = pim('portao_principal', 0, sc=GSC)
        put('portao_principal', cx, cy, sc=GSC, camada=1, bloq='postes', reg=True); topo_sem_passagem('portao_principal', cx, cy, GSC, 0)
        for s in (-1, 1):
            xa = cx + s * gw * .38; xb = cx + s * 700
            wall_h(min(xa, xb), max(xa, xb), cy); put('torre_muralha', xb, cy, sc=.65, camada=2, ero=8)
        redesenha_portao(cx, cy, 0)
        dentro = 1 if cy < H / 2 else -1   # lado da cidade
        occ[int(min(cy, cy + dentro * (gh / 2 + 120)) / S8):int(max(cy, cy + dentro * (gh / 2 + 120)) / S8) + 1, int((cx - gw * .62) / S8):int((cx + gw * .62) / S8) + 1] = True
    else:
        _, gw, gh = pim('portao_principal', 1, sc=GSC)
        put('portao_principal', cx, cy, sc=GSC, k=1, camada=1, bloq='postes'); topo_sem_passagem('portao_principal', cx, cy, GSC, 1)
        for s in (-1, 1):
            ya = cy + s * gh * .38; yb = cy + s * 650
            wall_v(cx, min(ya, yb), max(ya, yb)); put('torre_muralha', cx, yb, sc=.65, camada=2, ero=8)
        redesenha_portao(cx, cy, 1)
        dentro = 1 if cx < W / 2 else -1
        occ[int((cy - gh * .62) / S8):int((cy + gh * .62) / S8) + 1, int(min(cx, cx + dentro * (gw / 2 + 120)) / S8):int(max(cx, cx + dentro * (gw / 2 + 120)) / S8) + 1] = True
gate(3520, 470, True); gate(3528, 5900, True); gate(640, 3214, False); gate(6400, 3214, False)
for t, x, y in (('Portão Norte', 3520, 180), ('Portão Sul', 3528, 6160), ('Portão Oeste', 330, 2950), ('Portão Leste', 6720, 2950)): lab(x, y, t)
lab(3200, 4930, 'Rio Prata')

# ------------------------------------------------------------------ marcos com NPCs
def marco(nm, x, y, sc, k=0, tint=None):
    return put(nm, x, y, sc=sc * .58, k=k, camada=2, ero=10, tint=tint, casa=True)
X, Y, w, h = marco('taverna', 1220, 3960, 1.75, tint='terracota'); lab(1220, Y - 60, 'Taverna do Javali'); NPC.append(['hilda', 1220, Y + h + 22, {'porta': 1}])
X, Y, w, h = marco('ferraria', 1050, 2720, 1.8, tint='ardosia'); lab(1050, Y - 60, 'Forja Real'); NPC.append(['brann', 1050, Y + h + 22, {'porta': 1}])
X, Y, w, h = marco('estabulo', 5900, 3720, 1.75); lab(5900, Y - 60, 'Estábulo Real'); STAB = (5900, Y + h + 60)
X, Y, w, h = marco('biblioteca', 6150, 2450, 1.6); lab(6150, Y - 60, 'Biblioteca'); NPC.append(['orivaldo', 6150, Y + h + 22, {'porta': 1}])
X, Y, w, h = marco('alquimista', 2900, 2050, 1.6, tint='verde'); lab(2900, Y - 60, 'Botica da Irmã Elena'); NPC.append(['elena', 2900, Y + h + 22, {'porta': 1}])
X, Y, w, h = marco('celeiro', 2300, 5900, 1.5); NPC.append(['tobias', 2300 + w / 2 + 70, 5900])
marco('moinho', 1000, 5300, 1.5); marco('celeiro', 6250, 5000, 1.4); marco('armazem', 4700, 5000, 1.6)
X, Y, w, h = marco('armazem', 4250, 3820, 1.55); lab(4250, Y - 60, 'Casa de Câmbio')
X, Y, w, h = marco('loja_toldo', 2900, 3650, 1.6); lab(2900, Y - 60, 'Joalheria da Coroa'); NPC.append(['valerian', 2900, Y + h + 22, {'porta': 1}])
X, Y, w, h = marco('padaria', 1650, 3550, 1.55, tint='terracota'); lab(1650, Y - 60, 'Padaria do Tomé'); NPC.append(['tome', 1650, Y + h + 22, {'porta': 1}])

# ------------------------------------------------------------------ casas: enchem as quadras ao longo das ruas
pav8 = small(paved > 0); wat8 = small((water > 0) | (moat > 0)); city8 = small(city > 0)
d8 = cv2.distanceTransform((~pav8).astype(np.uint8), cv2.DIST_L2, 5)
dw = cv2.distanceTransform((~wat8).astype(np.uint8), cv2.DIST_L2, 5)
res8 = small((field | horta | cemit | terra) > 0)
allow = city8 & (d8 > 1.6) & (dw > 3) & ~res8
gy_, gx_ = np.gradient(cv2.GaussianBlur(d8, (0, 0), 3))
def bairro(x, y):
    if x < 2600 and y < 2600: return 'templo'
    if y < 2600: return 'nobre'
    if x > 4700 and y < 4500: return 'arcano'
    if x < 3500 and y < 4500: return 'mercado'
    if y > 4500 and x > 4300: return 'quartel'
    if y > 4500: return 'resid'
    return 'nobre'
LISTA = {
    'templo': ['casa_4aguas', 'casa_2tel', 'casa_peq', 'casa_ret', 'sobrado_chamine', 'capela', 'casa_L'],
    'nobre': ['casa_grande', 'sobrado_chamine', 'casa_4aguas', 'casa_3tel', 'casa_T', 'casa_esquina_L', 'casa_geminada'],
    'arcano': ['alquimista', 'casa_4aguas', 'sobrado_chamine', 'casa_2tel', 'casa_peq', 'biblioteca'],
    'mercado': ['loja_toldo', 'padaria', 'armazem', 'casa_geminada', 'casa_esquina_L', 'casa_3tel', 'lavanderia', 'casa_ret'],
    'resid': ['casa_peq', 'casa_ret', 'casa_L', 'casa_T', 'casa_2tel', 'casa_geminada', 'casa_quintal', 'casa_esquina_L', 'sobrado_chamine', 'casa_4aguas'],
    'quartel': ['armazem', 'casa_ret', 'casa_geminada', 'estabulo', 'celeiro', 'casa_quintal'],
}
CORES = {'templo': [None, None, 'ardosia'], 'nobre': [None, None, 'vinho', 'ardosia'], 'arcano': ['roxo', 'roxo', None, 'ardosia'], 'mercado': ['terracota', 'terracota', 'marrom', None],
         'resid': ['terracota', 'marrom', 'terracota', 'verde', 'ardosia', None], 'quartel': ['ardosia', 'ardosia', 'marrom']}
cnt = 0
for passo in range(3):
  cand = np.argwhere(allow & (d8 > 2.2) & (d8 < 4.5)); rnd.shuffle(cand := [tuple(c) for c in cand])
  for (gy, gx) in cand:
      if occ[gy, gx] or not allow[gy, gx]: continue
      nx, ny = gx_[gy, gx], gy_[gy, gx]; nn = math.hypot(nx, ny)
      if nn < 1e-3: continue
      nx, ny = nx / nn, ny / nn; px, py = gx * S8, gy * S8
      lst = LISTA[bairro(px, py)]
      for tt in range(12):
          nm = rnd.choice(lst) if tt < 8 else rnd.choice(['casa_peq', 'casa_ret', 'casa_2tel', 'casa_4aguas'])
          sc = (rnd.uniform(.68, .86) if nm not in ('biblioteca', 'estabulo', 'celeiro', 'armazem') else .75) * (1 if tt < 8 else .88)
          o = peca(nm); longo_h = o.width >= o.height
          ks = ([0, 4] if abs(ny) > abs(nx) else [1, 3]) if longo_h else ([1, 3] if abs(ny) > abs(nx) else [0, 4])
          if rnd.random() < .25: ks = [0, 4]
          k = rnd.choice(ks); oo, w, h = pim(nm, k, sc=sc)
          half = abs(nx) * w / 2 + abs(ny) * h / 2
          cx, cy = px + nx * (half + 10), py + ny * (half + 10)
          if fits(nm, cx, cy, sc, k, allow, gap=1):
              put(nm, cx, cy, sc=sc, k=k, camada=2, ero=8, tint=rnd.choice(CORES[bairro(px, py)]), casa=True); cnt += 1; break
print('casas', cnt)
# segunda passada: casas menores no miolo das quadras
cand = np.argwhere(allow & (d8 >= 4.5)); rnd.shuffle(cand := [tuple(c) for c in cand])
for (gy, gx) in cand[:40000]:
    if occ[gy, gx]: continue
    nm = rnd.choice(['casa_peq', 'casa_ret', 'casa_2tel', 'casa_quintal', 'casa_4aguas', 'casa_L', 'casa_geminada']); k = rnd.choice([0, 4]); sc = rnd.uniform(.62, .8)
    if fits(nm, gx * S8, gy * S8, sc, k, allow, gap=2): put(nm, gx * S8, gy * S8, sc=sc, k=k, camada=2, ero=8, tint=rnd.choice(CORES[bairro(gx * S8, gy * S8)]), casa=True); cnt += 1
print('casas+miolo', cnt)

# ------------------------------------------------------------------ árvores, arbustos e jardins nos espaços livres
freeG = ~occ & ~pav8 & ~wat8 & ~small(field | horta | terra) & (dw > 2) & (d8 > 1.5)
freeG &= ~small(cemit > 0) | True
edge = np.zeros_like(freeG); edge[:, :] = False
left = freeG.copy(); dt = cv2.distanceTransform(left.astype(np.uint8), cv2.DIST_L2, 5); it = 0
exits_ok = lambda x, y: not ((abs(y - 3200) < 420 and (x < 200 or x > W - 200)) or (abs(x - 3520) < 420 and (y < 200 or y > H - 200)))
nt = 0
while True:
    if it % 25 == 0: dt = cv2.distanceTransform(left.astype(np.uint8), cv2.DIST_L2, 5)
    it += 1; y, x = np.unravel_index(np.argmax(dt), dt.shape); r = dt[y, x]
    if r < 3.5: break
    rr = min(r, 13); cv2.circle(left.view(np.uint8), (x, y), int(rr * 1.25), 0, -1); cv2.circle(dt, (x, y), int(rr * 1.25), 0, -1)
    X, Y = x * S8, y * S8; inside = city8[y, x]
    if rr >= 9:
        nm = rnd.choice(['arvore_grande', 'arvore_media', 'macieira', 'arvore_media'] + ([] if inside else ['pinheiro', 'pinheiro'])) if rr >= 12 else rnd.choice(['arvore_media', 'arvore_pequena', 'macieira'])
        D = 2 * rr * S8 * 1.25; put(nm, X, Y, w=D, h=D, k=rnd.randrange(4), camada=2, bloq='tronco', reg=False); nt += 1
    elif inside:
        D = min(110, 2 * rr * S8 * 1.2); put(rnd.choice(['arbusto_grande', 'arbusto_pequeno', 'roseira', 'arbusto_grande'] + (['canteiro_redondo'] if rr < 6 else [])), X, Y, w=D, h=D, k=rnd.randrange(4), camada=1, ero=8, reg=False)
    else:
        D = min(120, 2 * rr * S8 * 1.2); put(rnd.choice(['arbusto_grande', 'arvore_pequena', 'arbusto_pequeno', 'pedras', 'arbusto_grande', 'toco' if rnd.random() < .3 else 'arbusto_pequeno']), X, Y, w=D, h=D, k=rnd.randrange(4), camada=1, bloq='tronco', reg=False)
print('árvores', nt)
# lampiões nas avenidas
dist_av = cv2.distanceTransform((aven == 0).astype(np.uint8), cv2.DIST_L2, 5)
inav = cv2.distanceTransform(aven, cv2.DIST_L2, 5)
pos = []
borda = np.argwhere((inav > 10) & (inav < 13) & (city > 0) & (court == 0))
for i in rnd.sample(range(len(borda)), min(len(borda), 20000)):
    y, x = borda[i]
    if all(abs(y - py) + abs(x - px) > 300 for py, px in pos) and not block[y - 30:y + 30, x - 30:x + 30].any() and all(abs(x - gx) + abs(y - gy) > 330 for gx, gy in ((3520, 470), (3528, 5900), (640, 3214), (6400, 3214))): pos.append((y, x))   # nada de lampião em cima das torres do portão
for (y, x) in pos: put('lampiao', x, y, sc=.4, camada=2, ero=8, reg=False)
print('lampiões', len(pos))
# carroças e caixotes perto do mercado e dos portões
for (x, y) in ((1650, 4450), (2950, 4420), (3700, 5700), (900, 3420), (6150, 3420)):
    put(rnd.choice(['carroca', 'caixotes', 'barris']), x, y, sc=.26, camada=1, ero=6, reg=False)

# ------------------------------------------------------------------ NPCs
# lojas novas: o vendedor fica na porta da casa mais perto do ponto escolhido (e a casa ganha o nome no mapa)
_usadas = set()
def loja(vid, x, y, nome):
    best = min((i for i in range(len(VIDA['casas'])) if i not in _usadas), key=lambda i: (VIDA['casas'][i][0] - x) ** 2 + (VIDA['casas'][i][1] - y) ** 2)
    _usadas.add(best); dx, dy = VIDA['casas'][best]; NPC.append([vid, dx, dy + 8, {'porta': 1}]); lab(dx, dy - 130, nome)
for vid, x, y, nome in (('gunnar', 4300, 3330, 'Armaria da Guarda'), ('ysabel', 5350, 2950, 'Torre da Arcanista'), ('mirabel', 4650, 2000, 'Antiquário de Lady Mirabel'),
                        ('fenwick', 2000, 3420, 'Botica do Fenwick'), ('lina', 2700, 4420, 'Costureira Lina')): loja(vid, x, y, nome)
NPC.append(['mirena', CAS[0] - 140, CAS[1] + CH_ / 2 + 470])
NPC.append(['garrik', GR[0] - 60, GR[1] + 20, {'gryph': [GR[0], GR[1] - 10]}])
NPC.append(['rolan', STAB[0], STAB[1], {'horses': [[STAB[0] + 170, STAB[1] + 60, 0, 1], [STAB[0] + 170, STAB[1] + 116, 1, 2]]}])
NPC.append(['yorik', 900, 3420])
# guardas parados: portões, castelo, catedral, praça
GD = ['gd_h1', 'gd_h2', 'gd_h3', 'gd_h4']; g = 0
def guarda(x, y, d):
    global g; NPC.append([GD[g % 4], x, y, {'guard': d}]); g += 1
_, GW_, GH_ = pim('portao_principal', 0, sc=GSC)   # guardas no pé de cada torre do portão, do lado de dentro da cidade
for (x, y) in ((3520, 470), (3528, 5900)):
    d = 1 if y < H / 2 else -1
    for s_ in (-1, 1): guarda(x + s_ * GW_ * .34, y + d * (GH_ * .42 + 26), 'down' if d > 0 else 'up')
for (x, y) in ((640, 3214), (6400, 3214)):
    d = 1 if x < W / 2 else -1
    for s_ in (-1, 1): guarda(x + d * (GH_ * .42 + 26), y + s_ * GW_ * .34, 'down' if s_ < 0 else 'up')
guarda(CAS[0] - 150, CAS[1] + CH_ / 2 + 120, 'down'); guarda(CAS[0] + 150, CAS[1] + CH_ / 2 + 120, 'down')
guarda(CAS[0] - 150, CAS[1] + 330, 'down'); guarda(CAS[0] + 150, CAS[1] + 330, 'down')
guarda(CAT[0] - 200, 2080, 'down'); guarda(CAT[0] + 200, 2080, 'down')
guarda(PC[0] - 100, PC[1] - 290, 'down'); guarda(PC[0] + 100, PC[1] + 290, 'up')
# patrulhas: avenidas, anel, mercado, rio
PAT = [
    ('mt_h1', [(3520, 5850), (3520, 4700), (3520, 3700), (3900, 2880), (4600, 2250), (5000, 2100), (5350, 2250)]),
    ('mt_h3', [(800, 3214), (2400, 3165), (3000, 3165), (4600, 3165), (6200, 3214)]),
    ('mt_h2', [(3520, 600), (3520, 2400), (3100, 2850), (2470, 2280), (1700, 2250)]),
    ('mt_h1', [(RING[i][0], RING[i][1]) for i in range(0, 20, 2)] + [RING[0]]),
    ('mt_h3', [(1600, 3700), (2300, 3700), (2950, 3980), (2300, 4300), (1600, 4300)]),
    ('mt_h2', [(1350, 5450), (3540, 5400), (4600, 5450), (5600, 5100), (5650, 4720), (5700, 4000)]),
]
for i, (sid, pts) in enumerate(PAT): NPC.append([sid, pts[0][0], pts[0][1], {'patrol': [[int(a), int(b)] for a, b in pts]}])
# pontos de passeio (os moradores escolhem um e vão andando pelas ruas)
VIDA['pontos'] = [[int(x), int(y)] for x, y in ((PC[0], PC[1] + 380), (MK[0], MK[1]), GR, (1700, 2250), (CAS[0], CAS[1] + CH_ / 2 + 450), ARC, (3520, 4700),
                  (1400, 4760), (5650, 4720), (3520, 5700), (900, 3214), (6100, 3214), (3520, 900), (TR[0] - 650, TR[1]), (2300, 5450), (4250, 4100), (1220, 4400))]
# pares conversando (bancos da praça, adro, margem do rio)
VIDA['conv'] = [[int(x), int(y)] for x, y in ((PC[0] - 300, PC[1] - 420), (PC[0] + 300, PC[1] + 420), (1500, 2300), (1950, 2200), (MK[0] - 520, MK[1]), (MK[0] + 520, MK[1] - 260),
                 (3520, 4540), (GR[0] + 120, GR[1] + 120), (CAS[0], CAS[1] + CH_ / 2 + 600), (2900, 3420), (4300, 3420), (5650, 2900))]

# ------------------------------------------------------------------ grades
gh, gw = H // C, W // C
G = block.reshape(gh, C, gw, C).mean((1, 3)) > .35
ta = np.array(top)[..., 3] > 0; TG = ta.reshape(gh, C, gw, C).mean((1, 3)) > .5
pv = (paved > 0).reshape(gh, C, gw, C).mean((1, 3)) > .5
Gd = cv2.dilate(G.astype(np.uint8), np.ones((3, 3), np.uint8)) > 0
RD = pv & ~Gd & ~TG
n, labl, st, _ = cv2.connectedComponentsWithStats(RD.astype(np.uint8), 4)
big = 1 + np.argmax(st[1:, cv2.CC_STAT_AREA]); RD = labl == big
WT = ((water > 0) | (moat > 0)).reshape(gh, C, gw, C).mean((1, 3)) > .5
enc = lambda M: base64.b64encode(np.packbits(M.astype(np.uint8).ravel()).tobytes()).decode()
out = {'mask': {'cell': C, 'w': gw, 'h': gh, 'data': enc(G)}, 'top': {'cell': C, 'w': gw, 'h': gh, 'data': enc(TG)},
       'road': {'cell': C, 'w': gw, 'h': gh, 'data': enc(RD)}, 'water': {'kind': 'agua', 'cell': C, 'w': gw, 'h': gh, 'data': enc(WT)},
       'npcs': NPC, 'labels': LAB, 'vida': VIDA, 'statue': [PC[0], PC[1] + 330], 'w': W, 'h': H, 'cas': [CAS[0], CAS[1], CW_, CH_]}
json.dump(out, open('/tmp/capital.json', 'w'))
json.dump(cena, open('../px/world/vila_cena.json', 'w'))
base.convert('RGB').save('../px/world/vila.png'); top.save('../px/world/vila_top.png')
base.convert('RGB').resize((W // 7, H // 7), Image.BOX).save('/tmp/cap_small.png')
dbg = np.array(base.convert('RGB').resize((gw, gh), Image.BOX)); dbg[G] = (dbg[G] * .4 + np.array([255, 0, 0]) * .6).astype(np.uint8); dbg[RD] = (dbg[RD] * .5 + np.array([0, 80, 255]) * .5).astype(np.uint8)
Image.fromarray(dbg).save('/tmp/cap_grid.png')
print('ok', len(cena))
dbg2 = np.zeros((gh8, gw8, 3), np.uint8); dbg2[allow] = (0, 120, 0); dbg2[occ] = (200, 0, 0); dbg2[allow & occ] = (200, 200, 0)
Image.fromarray(dbg2).resize((gw8 // 1, gh8 // 1)).save('/tmp/cap_allow.png')
