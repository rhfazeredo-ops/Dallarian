"""Dallarian continent generator: 3x3 regions of top-down pixel-art maps + world.json (exits, colliders, spawns, npcs, nodes)."""
import math, random, json, os
import numpy as np
from PIL import Image, ImageDraw
import props
from props import INK, house, statue, well, stall, barrel, crate, fence, tree, STONE, WOOD

W, H = 4800, 2880
AREA = 9.0
def n(x): return int(x * AREA)
GAP = 110          # half-width of the openings between regions
os.makedirs('px/world', exist_ok=True)

# ----------------------------------------------------------------- noise helpers
def vnoise(cell, seed):
    rng = np.random.RandomState(seed)
    gw, gh = W // cell + 2, H // cell + 2
    g = rng.rand(gh, gw)
    ys, xs = np.mgrid[0:H, 0:W] / cell
    x0, y0 = xs.astype(int), ys.astype(int)
    fx, fy = xs - x0, ys - y0
    fx = fx * fx * (3 - 2 * fx); fy = fy * fy * (3 - 2 * fy)
    a = g[y0, x0]; b = g[y0, x0 + 1]; c = g[y0 + 1, x0]; d = g[y0 + 1, x0 + 1]
    return (a * (1 - fx) + b * fx) * (1 - fy) + (c * (1 - fx) + d * fx) * fy

def fbm(seed):
    return vnoise(110, seed) * .55 + vnoise(44, seed + 1) * .3 + vnoise(15, seed + 2) * .15

BAYER = np.array([[0, 8, 2, 10], [12, 4, 14, 6], [3, 11, 1, 9], [15, 7, 13, 5]]) / 16.0
TH = np.tile(BAYER, (H // 4 + 1, W // 4 + 1))[:H, :W]

def ground(pal, seed, speck=.012):
    n = fbm(seed)
    lv = np.clip(((n - .25) / .5) * 4 + (TH - .5) * .9, 0, 4).round().astype(int)
    lv = np.clip(lv, 1, 4)
    img = np.array(pal, np.uint8)[lv]
    sp = np.random.RandomState(seed).rand(H, W)
    img[sp < speck] = pal[0]; img[sp > 1 - speck] = pal[4]
    return Image.fromarray(img).convert('RGBA')

# ----------------------------------------------------------------- decorations
def tuft(dr, x, y, s, pal):
    r = int(5 * s) + random.randint(0, 2)
    for b in range(random.randint(6, 10)):
        a = random.uniform(0, 2 * math.pi); l = r * random.uniform(.6, 1.1)
        dr.line([(x, y), (x + math.cos(a) * l, y + math.sin(a) * l * .9)], fill=pal[0], width=2)
    for b in range(6):
        a = random.uniform(0, 2 * math.pi); l = r * random.uniform(.4, .9)
        ex, ey = x + math.cos(a) * l, y + math.sin(a) * l * .9
        dr.line([(x, y), (ex, ey)], fill=pal[1], width=1); dr.point((round(ex), round(ey)), fill=pal[2])

def flower(dr, x, y, col):
    for dx, dy in ((0, -1), (1, 0), (0, 1), (-1, 0)): dr.point((x + dx, y + dy), fill=col)
    dr.point((x, y), fill=(250, 230, 120))

def pebbles(dr, x, y, cols):
    for _ in range(random.randint(2, 5)):
        px, py = x + random.randint(-8, 8), y + random.randint(-6, 6); s = random.choice([1, 2])
        dr.rectangle([px, py + 1, px + s + 1, py + s + 1], fill=(0, 0, 0, 60))
        dr.rectangle([px, py, px + s, py + s], fill=random.choice(cols))

def rock(dr, x, y, r, pal, cols=None, shadow=(0, 0, 0, 70)):
    k = random.randint(7, 10); sq = random.uniform(.72, 1.0); pts = []
    for i in range(k):
        a = 2 * math.pi * i / k + random.uniform(-.2, .2); rr = r * random.uniform(.8, 1.08)
        pts.append((x + math.cos(a) * rr, y + math.sin(a) * rr * sq))
    dr.polygon([(px + r * .3, py + r * .38) for px, py in pts], fill=shadow)
    dr.polygon(pts, fill=pal[1], outline=INK)
    dr.polygon([(x + (px - x) * .72 - r * .1, y + (py - y) * .72 - r * .12) for px, py in pts], fill=pal[2])
    dr.polygon([(x + (px - x) * .4 - r * .22, y + (py - y) * .4 - r * .25) for px, py in pts], fill=pal[3])
    for i in range(k):
        p0, p1 = pts[i], pts[(i + 1) % k]
        ma = math.atan2((p0[1] + p1[1]) / 2 - y, (p0[0] + p1[0]) / 2 - x)
        if 0.1 < ma < 2.9: dr.line([p0, p1], fill=pal[0], width=2)
    dr.polygon(pts, outline=INK)
    dr.point((x - r * .35, y - r * .4), fill=pal[4] if len(pal) > 4 else pal[3])
    if cols is not None: cols.append([round(x), round(y), round(r * .85)])

def shrub(dr, x, y, r, pal, shadow=(0, 0, 0, 70)):
    dr.ellipse([x - r + 3, y - r + 4, x + r + 3, y + r + 4], fill=shadow)
    dr.ellipse([x - r - 1, y - r - 1, x + r + 1, y + r + 1], fill=INK); dr.ellipse([x - r, y - r, x + r, y + r], fill=pal[0])
    for _ in range(int(r * 1.6)):
        a = random.uniform(0, 2 * math.pi); d = random.uniform(0, r * .7); rr = random.randint(2, max(3, r // 3))
        cx, cy = x + math.cos(a) * d, y + math.sin(a) * d; dr.ellipse([cx - rr, cy - rr, cx + rr, cy + rr], fill=pal[1])
    for _ in range(int(r * .9)):
        a = random.uniform(math.pi, 1.9 * math.pi); d = random.uniform(0, r * .7); rr = random.randint(1, max(2, r // 4))
        cx, cy = x + math.cos(a) * d - 1, y + math.sin(a) * d - 1; dr.ellipse([cx - rr, cy - rr, cx + rr, cy + rr], fill=pal[2])

def pine(dr, x, y, r, snow=False):
    """top-down conifer: star of layered branches"""
    dr.ellipse([x - r + 5, y - r + 7, x + r + 7, y + r + 9], fill=(0, 0, 0, 70))
    greens = [(28, 58, 50), (40, 82, 64), (60, 110, 80), (90, 140, 100)]
    for layer, (rr, col) in enumerate(((r, greens[0]), (r * .72, greens[1]), (r * .45, greens[2]))):
        pts = []
        n = 9
        for i in range(n * 2):
            a = math.pi * i / n + layer * .3
            d = rr if i % 2 == 0 else rr * .62
            pts.append((x + math.cos(a) * d, y + math.sin(a) * d))
        dr.polygon(pts, fill=col, outline=INK if layer == 0 else None)
        if snow:
            for i in range(0, n * 2, 2):
                a = math.pi * i / n + layer * .3
                if math.pi * 1.0 < (a % (2 * math.pi)) < math.pi * 1.9 or layer == 2:
                    dr.ellipse([x + math.cos(a) * rr * .7 - 2, y + math.sin(a) * rr * .7 - 2, x + math.cos(a) * rr * .7 + 2, y + math.sin(a) * rr * .7 + 2], fill=(240, 246, 252))
    dr.ellipse([x - 3, y - 3, x + 3, y + 3], fill=(250, 252, 255) if snow else greens[3])

def dead_tree(dr, x, y, r, col=(70, 52, 40), col2=(100, 78, 58)):
    dr.ellipse([x - 6, y - 6, x + 6, y + 6], fill=INK); dr.ellipse([x - 5, y - 5, x + 5, y + 5], fill=col2)
    for k in range(5):
        a = k / 5 * 2 * math.pi + random.uniform(-.3, .3)
        ex, ey = x + math.cos(a) * r, y + math.sin(a) * r
        dr.line([(x, y), (ex, ey)], fill=INK, width=5); dr.line([(x, y), (ex, ey)], fill=col, width=3)
        b = a + random.choice([-.6, .6]); mx, my = (x + ex) / 2, (y + ey) / 2
        dr.line([(mx, my), (mx + math.cos(b) * r * .4, my + math.sin(b) * r * .4)], fill=col, width=2)

def mushroom(dr, x, y, cap, dot=(250, 240, 220), glow=False):
    if glow:
        for rr, al in ((9, 40), (6, 70)): dr.ellipse([x - rr, y - rr, x + rr, y + rr], fill=cap[:3] + (al,))
    dr.ellipse([x - 4, y - 4, x + 4, y + 4], fill=INK); dr.ellipse([x - 3, y - 3, x + 3, y + 3], fill=cap)
    dr.point((x - 1, y - 1), fill=dot)

def pool(dr, x, y, rx, ry, cols, lily=False, cols_out=None):
    pts = []
    k = 16
    for i in range(k):
        a = 2 * math.pi * i / k; rr = random.uniform(.85, 1.1)
        pts.append((x + math.cos(a) * rx * rr, y + math.sin(a) * ry * rr))
    dr.polygon([(px, py + 2) for px, py in pts], fill=(30, 40, 30))
    dr.polygon(pts, fill=cols[0], outline=INK)
    dr.polygon([(x + (px - x) * .8, y + (py - y) * .8 + 2) for px, py in pts], fill=cols[1])
    for _ in range(int(rx / 6)):
        a = random.uniform(0, 2 * math.pi); d = random.uniform(.1, .6)
        cx, cy = x + math.cos(a) * rx * d, y + math.sin(a) * ry * d
        dr.line([(cx - 4, cy), (cx + 4, cy)], fill=cols[2])
    if lily:
        for _ in range(int(rx / 10)):
            a = random.uniform(0, 2 * math.pi); d = random.uniform(.2, .7)
            cx, cy = x + math.cos(a) * rx * d, y + math.sin(a) * ry * d
            dr.ellipse([cx - 4, cy - 3, cx + 4, cy + 3], fill=(60, 120, 60)); dr.line([(cx, cy), (cx + 4, cy - 1)], fill=cols[1])
            if random.random() < .3: dr.point((cx - 1, cy - 1), fill=(240, 180, 220))
    if cols_out is not None:
        # several circles approximating the ellipse
        n = max(1, int(rx / ry))
        for i in range(n):
            cx = x - rx + rx * (2 * i + 1) / n
            cols_out.append([round(cx), round(y), round(min(ry, rx / n) * 1.05)])

def reeds(dr, x, y):
    for _ in range(random.randint(4, 7)):
        dx, dy = random.randint(-6, 6), random.randint(-5, 5)
        dr.line([(x + dx, y + dy), (x + dx + random.randint(-2, 2), y + dy - 6)], fill=(90, 110, 50))
        dr.rectangle([x + dx - 1, y + dy - 8, x + dx + 1, y + dy - 6], fill=(110, 70, 40))

def log(dr, x, y, l, ang):
    dx, dy = math.cos(ang) * l / 2, math.sin(ang) * l / 2
    dr.line([(x - dx, y - dy), (x + dx, y + dy)], fill=INK, width=13); dr.line([(x - dx, y - dy), (x + dx, y + dy)], fill=WOOD[1], width=10)
    dr.line([(x - dx, y - dy - 2), (x + dx, y + dy - 2)], fill=WOOD[2], width=3)
    for ex, ey in ((x - dx, y - dy), (x + dx, y + dy)):
        dr.ellipse([ex - 5, ey - 5, ex + 5, ey + 5], fill=INK); dr.ellipse([ex - 4, ey - 4, ex + 4, ey + 4], fill=WOOD[3]); dr.point((ex, ey), fill=WOOD[0])

def bones(dr, x, y):
    c = (232, 222, 196)
    for _ in range(n(3)):
        a = random.uniform(0, math.pi); l = random.randint(5, 9)
        ex, ey = x + math.cos(a) * l, y + math.sin(a) * l
        dr.line([(x, y), (ex, ey)], fill=INK, width=4); dr.line([(x, y), (ex, ey)], fill=c, width=2)
    dr.ellipse([x - 4, y - 3, x + 4, y + 4], fill=INK); dr.ellipse([x - 3, y - 2, x + 3, y + 3], fill=c)
    dr.point((x - 1, y), fill=INK); dr.point((x + 1, y), fill=INK)

def cactus(dr, x, y):
    g = [(40, 90, 50), (60, 124, 64), (100, 160, 90)]
    dr.ellipse([x - 8, y - 6, x + 12, y + 12], fill=(0, 0, 0, 60))
    dr.ellipse([x - 8, y - 8, x + 8, y + 8], fill=INK); dr.ellipse([x - 7, y - 7, x + 7, y + 7], fill=g[1])
    for k in range(8):
        a = k / 8 * 2 * math.pi; dr.line([(x, y), (x + math.cos(a) * 6, y + math.sin(a) * 6)], fill=g[0])
    dr.point((x - 2, y - 3), fill=g[2]); dr.point((x, y), fill=(240, 120, 160))

def ruin_wall(dr, x, y, w, h, cols=None):
    """broken stone wall seen from above (blocks)"""
    dr.rectangle([x + 4, y + 5, x + w + 4, y + h + 5], fill=(0, 0, 0, 70))
    dr.rectangle([x - 1, y - 1, x + w + 1, y + h + 1], fill=INK)
    bs = 12
    for by in range(y, y + h, bs // 2 + 2):
        off = 0 if ((by - y) // (bs // 2 + 2)) % 2 == 0 else bs // 2
        for bx in range(x - off, x + w, bs):
            x0, x1 = max(x, bx), min(x + w, bx + bs - 1); y1 = min(y + h, by + bs // 2 + 1)
            if x1 > x0:
                dr.rectangle([x0, by, x1, y1], fill=random.choice(STONE[1:3]))
                dr.line([(x0, by), (x1, by)], fill=STONE[3])
    for _ in range(int(w * h / 300)):
        mx, my = x + random.randint(0, w), y + random.randint(0, h)
        dr.ellipse([mx - 3, my - 2, mx + 3, my + 2], fill=(76, 110, 58))
    if cols is not None: cols.append(['r', x, y, w, h])

def pillar(dr, x, y, r, broken=False, cols=None):
    dr.ellipse([x - r + 4, y - r + 5, x + r + 4, y + r + 5], fill=(0, 0, 0, 70))
    dr.ellipse([x - r - 1, y - r - 1, x + r + 1, y + r + 1], fill=INK); dr.ellipse([x - r, y - r, x + r, y + r], fill=STONE[2])
    dr.ellipse([x - r * .7, y - r * .7, x + r * .7, y + r * .7], fill=STONE[3] if not broken else STONE[1])
    for k in range(8):
        a = k / 8 * 2 * math.pi; dr.point((x + math.cos(a) * r * .85, y + math.sin(a) * r * .85), fill=STONE[1])
    if broken:
        for _ in range(n(3)): rock(dr, x + random.randint(-r * 2, r * 2), y + random.randint(-r, r * 2), random.randint(3, 6), [STONE[0]] + STONE[:3] + [STONE[3]])
    if cols is not None: cols.append([x, y, r])

def tent(dr, x, y):
    c = [(120, 60, 40), (164, 90, 60), (200, 130, 90)]
    dr.polygon([(x - 26 + 4, y - 20 + 6), (x + 26 + 4, y - 20 + 6), (x + 30 + 4, y + 22 + 6), (x - 30 + 4, y + 22 + 6)], fill=(0, 0, 0, 70))
    dr.polygon([(x - 26, y - 20), (x + 26, y - 20), (x + 30, y + 22), (x - 30, y + 22)], fill=INK)
    dr.polygon([(x - 25, y - 19), (x, y - 19), (x, y + 21), (x - 29, y + 21)], fill=c[2])
    dr.polygon([(x, y - 19), (x + 25, y - 19), (x + 29, y + 21), (x, y + 21)], fill=c[1])
    dr.line([(x, y - 20), (x, y + 22)], fill=INK, width=2)
    dr.polygon([(x - 6, y + 22), (x + 6, y + 22), (x, y + 10)], fill=(40, 26, 20))

def campfire(dr, x, y):
    for k in range(7):
        a = k / 7 * 2 * math.pi
        dr.ellipse([x + math.cos(a) * 9 - 3, y + math.sin(a) * 9 - 3, x + math.cos(a) * 9 + 3, y + math.sin(a) * 9 + 3], fill=STONE[1], outline=INK)
    dr.line([(x - 6, y - 3), (x + 6, y + 3)], fill=WOOD[0], width=3); dr.line([(x - 6, y + 3), (x + 6, y - 3)], fill=WOOD[0], width=3)

def hut_stilts(dr, x, y):
    """lodoso swamp hut: round reed roof on stilts over mud"""
    for dx, dy in ((-16, -12), (16, -12), (-16, 14), (16, 14)):
        dr.rectangle([x + dx - 2, y + dy - 2, x + dx + 2, y + dy + 2], fill=WOOD[0])
    dr.ellipse([x - 24 + 4, y - 20 + 6, x + 24 + 4, y + 20 + 6], fill=(0, 0, 0, 70))
    dr.ellipse([x - 25, y - 21, x + 25, y + 21], fill=INK); dr.ellipse([x - 24, y - 20, x + 24, y + 20], fill=(120, 104, 60))
    for k in range(16):
        a = k / 16 * 2 * math.pi; dr.line([(x, y), (x + math.cos(a) * 22, y + math.sin(a) * 18)], fill=(90, 76, 44))
    dr.ellipse([x - 8, y - 7, x + 8, y + 7], fill=(150, 130, 76)); dr.ellipse([x - 3, y - 3, x + 3, y + 3], fill=(70, 56, 34))

def fish_rack(dr, x, y):
    dr.line([(x - 18, y), (x + 18, y)], fill=INK, width=4); dr.line([(x - 18, y), (x + 18, y)], fill=WOOD[2], width=2)
    for k in range(5):
        fx = x - 14 + k * 7
        dr.ellipse([fx - 2, y + 1, fx + 2, y + 9], fill=INK); dr.ellipse([fx - 1, y + 2, fx + 1, y + 8], fill=(150, 170, 170))

def crop_field(dr, x, y, w, h):
    dr.rectangle([x - 1, y - 1, x + w + 1, y + h + 1], fill=INK); dr.rectangle([x, y, x + w, y + h], fill=(112, 76, 48))
    for ry in range(y + 4, y + h - 2, 8):
        dr.line([(x + 2, ry), (x + w - 2, ry)], fill=(84, 56, 36), width=2)
        for rx in range(x + 4, x + w - 2, 7):
            dr.point((rx, ry - 2), fill=(90, 150, 60)); dr.point((rx + 1, ry - 3), fill=(130, 190, 80)); dr.point((rx - 1, ry - 3), fill=(90, 150, 60))

def palm(dr, x, y):
    dr.ellipse([x - 22 + 6, y - 22 + 8, x + 22 + 6, y + 22 + 8], fill=(0, 0, 0, 60))
    for k in range(7):
        a = k / 7 * 2 * math.pi + .2
        ex, ey = x + math.cos(a) * 24, y + math.sin(a) * 22
        dr.line([(x, y), (ex, ey)], fill=INK, width=9); dr.line([(x, y), (ex, ey)], fill=(50, 120, 60), width=6)
        dr.line([(x, y), (ex, ey)], fill=(110, 170, 80), width=2)
    dr.ellipse([x - 5, y - 5, x + 5, y + 5], fill=INK); dr.ellipse([x - 4, y - 4, x + 4, y + 4], fill=(130, 90, 50))

def boat(dr, x, y):
    dr.polygon([(x - 30, y), (x - 20, y - 12), (x + 22, y - 12), (x + 34, y), (x + 22, y + 12), (x - 20, y + 12)], fill=INK)
    dr.polygon([(x - 27, y), (x - 19, y - 10), (x + 21, y - 10), (x + 31, y), (x + 21, y + 10), (x - 19, y + 10)], fill=WOOD[2])
    dr.polygon([(x - 22, y), (x - 16, y - 6), (x + 18, y - 6), (x + 25, y), (x + 18, y + 6), (x - 16, y + 6)], fill=WOOD[1])
    for k in (-8, 6): dr.line([(x + k, y - 9), (x + k, y + 9)], fill=WOOD[3], width=2)

def ship(dr, x, y):
    """big sailing ship moored, seen from above: hull, deck planks, two masts with furled/spread sails"""
    L, Wd = 120, 34
    hull = [(x - L, y), (x - L + 20, y - Wd), (x + L - 40, y - Wd), (x + L, y), (x + L - 40, y + Wd), (x - L + 20, y + Wd)]
    dr.polygon([(px + 8, py + 10) for px, py in hull], fill=(10, 30, 50, 120))
    dr.polygon(hull, fill=INK)
    dr.polygon([(x - L + 4, y), (x - L + 22, y - Wd + 3), (x + L - 42, y - Wd + 3), (x + L - 5, y), (x + L - 42, y + Wd - 3), (x - L + 22, y + Wd - 3)], fill=WOOD[1])
    dr.polygon([(x - L + 14, y), (x - L + 28, y - Wd + 9), (x + L - 46, y - Wd + 9), (x + L - 16, y), (x + L - 46, y + Wd - 9), (x - L + 28, y + Wd - 9)], fill=WOOD[2])
    for yy in range(y - Wd + 11, y + Wd - 9, 5): dr.line([(x - L + 30, yy), (x + L - 46, yy)], fill=WOOD[3])
    for mx in (x - 40, x + 30):
        dr.rectangle([mx - 3, y - 56, mx + 3, y + 56], fill=INK); dr.rectangle([mx - 2, y - 55, mx + 2, y + 55], fill=WOOD[0])
        dr.polygon([(mx - 18, y - 50), (mx + 18, y - 50), (mx + 24, y + 50), (mx - 24, y + 50)], fill=INK)
        dr.polygon([(mx - 16, y - 48), (mx + 16, y - 48), (mx + 22, y + 48), (mx - 22, y + 48)], fill=(236, 232, 218))
        dr.polygon([(mx - 16, y - 48), (mx, y - 48), (mx, y + 48), (mx - 22, y + 48)], fill=(214, 208, 192))
        dr.rectangle([mx - 2, y - 16, mx + 2, y + 16], fill=(46, 66, 140)); dr.rectangle([mx - 12, y - 2, mx + 12, y + 2], fill=(46, 66, 140))
        dr.ellipse([mx - 4, y - 4, mx + 4, y + 4], fill=INK); dr.ellipse([mx - 3, y - 3, mx + 3, y + 3], fill=(244, 184, 64))
    dr.line([(x + L, y), (x + L + 30, y)], fill=WOOD[0], width=3)
    dr.line([(x - L + 10, y + 6), (x - L - 18, y + 40)], fill=(140, 120, 90), width=1)


def anvil(dr, x, y):
    dr.rectangle([x - 12 + 3, y - 6 + 4, x + 12 + 3, y + 6 + 4], fill=(0, 0, 0, 70))
    dr.polygon([(x - 14, y - 6), (x + 8, y - 6), (x + 16, y), (x + 8, y + 6), (x - 14, y + 6)], fill=INK)
    dr.polygon([(x - 13, y - 5), (x + 8, y - 5), (x + 14, y), (x + 8, y + 5), (x - 13, y + 5)], fill=(80, 84, 96))
    dr.line([(x - 12, y - 3), (x + 8, y - 3)], fill=(150, 154, 166))

def path(dr, pts, w, col, col2):
    dr.line(pts, fill=col2, width=w + 6, joint='curve')
    dr.line(pts, fill=col, width=w, joint='curve')
    for p in pts:
        dr.ellipse([p[0] - w / 2 - 3, p[1] - w / 2 - 3, p[0] + w / 2 + 3, p[1] + w / 2 + 3], fill=col2)
    for p in pts:
        dr.ellipse([p[0] - w / 2, p[1] - w / 2, p[0] + w / 2, p[1] + w / 2], fill=col)

def road_noise(dr, pts, w, col_dark, n=300):
    for _ in range(n):
        i = random.randrange(len(pts) - 1); t = random.random()
        x = pts[i][0] + (pts[i + 1][0] - pts[i][0]) * t + random.uniform(-w / 2.5, w / 2.5)
        y = pts[i][1] + (pts[i + 1][1] - pts[i][1]) * t + random.uniform(-w / 2.5, w / 2.5)
        dr.point((x, y), fill=col_dark)

# ----------------------------------------------------------------- world definition
GRID = {
    (0, 0): 'picos', (1, 0): 'floresta', (2, 0): 'bosque', (3, 0): 'cinzas',
    (0, 1): 'pantano', (1, 1): 'vila', (2, 1): 'pradaria', (3, 1): 'savana',
    (0, 2): 'ruinas', (1, 2): 'desfiladeiro', (2, 2): 'porto', (3, 2): 'costa',
}
POS = {v: k for k, v in GRID.items()}
META = {
    'vila': ('Vila de Aldren', None), 'pradaria': ('Pradaria dos Lobos', '1-4'), 'floresta': ('Floresta de Aldren', '4-8'),
    'desfiladeiro': ('Desfiladeiro Seco', '8-11'), 'savana': ('Savana Dourada', '11-14'), 'pantano': ('Pântano dos Lodosos', '14-17'),
    'costa': ('Costa dos Naufrágios', '17-20'), 'bosque': ('Bosque Sombrio', '20-23'), 'porto': ('Porto de Brumamar', None),
    'ruinas': ('Ruínas de Velmor', '23-26'), 'picos': ('Picos Gelados', '26-28'), 'cinzas': ('Cumes de Cinza', '28-30'),
}

def openings(rid):
    gx, gy = POS[rid]; out = []
    if (gx - 1, gy) in GRID: out.append(('W', GRID[(gx - 1, gy)]))
    if (gx + 1, gy) in GRID: out.append(('E', GRID[(gx + 1, gy)]))
    if (gx, gy - 1) in GRID: out.append(('N', GRID[(gx, gy - 1)]))
    if (gx, gy + 1) in GRID: out.append(('S', GRID[(gx, gy + 1)]))
    return out + EXTRA_OPS.get(rid, [])
# saídas para os mapas novos de 2026-12 (fora da grade antiga; ver plantas/novos_mapas.py)
EXTRA_OPS = {'picos': [('W', 'geleira'), ('N', 'cume')], 'pantano': [('W', 'charco')], 'floresta': [('N', 'cervos')], 'bosque': [('N', 'mata')],
             'cinzas': [('N', 'caldeira')], 'desfiladeiro': [('S', 'trigais')], 'costa': [('E', 'praia')]}

def in_gap(x, y, ops, pad=0):
    for side, _ in ops:
        if side in 'WE' and abs(y - H / 2) < GAP + pad and ((side == 'W' and x < 200) or (side == 'E' and x > W - 200)): return True
        if side in 'NS' and abs(x - W / 2) < GAP + pad and ((side == 'N' and y < 200) or (side == 'S' and y > H - 200)): return True
    return False

def gap_points(ops):
    pts = []
    for side, _ in ops:
        pts.append({'W': (0, H / 2), 'E': (W, H / 2), 'N': (W / 2, 0), 'S': (W / 2, H)}[side])
    return pts

def border(dr, ops, kind, cols, rnd):
    """ring of obstacles along the region edge, leaving the openings free"""
    def put(x, y):
        if in_gap(x, y, ops, 10): return
        if kind == 'trees':
            r = rnd.randint(24, 38); tree(dr, x, y, r, rnd.choice(TREEPALS['forest'])); cols.append([x, y, int(r * .8)])
        elif kind == 'dark':
            r = rnd.randint(24, 38); tree(dr, x, y, r, rnd.choice(TREEPALS['dark'])); cols.append([x, y, int(r * .8)])
        elif kind == 'pines':
            r = rnd.randint(22, 34); pine(dr, x, y, r, snow=True); cols.append([x, y, int(r * .75)])
        elif kind == 'rocks':
            rock(dr, x, y, rnd.randint(16, 30), ROCKP, cols)
        elif kind == 'redrocks':
            rock(dr, x, y, rnd.randint(18, 32), REDROCK, cols)
        elif kind == 'swamp':
            if rnd.random() < .5: tree(dr, x, y, rnd.randint(22, 32), rnd.choice(TREEPALS['swamp'])); cols.append([x, y, 22])
            else: dead_tree(dr, x, y, 18); reeds(dr, x + 10, y + 8); cols.append([x, y, 16])
        elif kind == 'savana':
            if rnd.random() < .5: acacia(dr, x, y, rnd.randint(26, 36)); cols.append([x, y, 14])
            else: rock(dr, x, y, rnd.randint(14, 24), REDROCK, cols)
        elif kind == 'ash':
            rock(dr, x, y, rnd.randint(16, 30), OBSID, cols)
        elif kind == 'ruins':
            if rnd.random() < .5: rock(dr, x, y, rnd.randint(14, 24), ROCKP, cols)
            else: tree(dr, x, y, rnd.randint(20, 30), rnd.choice(TREEPALS['forest'])); cols.append([x, y, 22])
    step = 46
    for x in range(10, W, step):
        put(x + rnd.randint(-8, 8), rnd.randint(6, 30)); put(x + rnd.randint(-8, 8), H - rnd.randint(6, 30))
    for y in range(30, H - 20, step):
        put(rnd.randint(6, 30), y + rnd.randint(-8, 8)); put(W - rnd.randint(6, 30), y + rnd.randint(-8, 8))

TREEPALS = {
    'forest': [[(30, 70, 40), (46, 104, 52), (76, 140, 64), (130, 186, 90)], [(36, 76, 36), (56, 112, 46), (94, 150, 60), (150, 196, 90)], [(40, 64, 34), (64, 96, 44), (100, 132, 58), (150, 172, 84)]],
    'dark': [[(34, 30, 50), (52, 46, 74), (78, 66, 104), (120, 104, 150)], [(26, 38, 44), (38, 56, 62), (56, 80, 84), (96, 124, 120)]],
    'swamp': [[(40, 56, 34), (58, 78, 42), (84, 104, 54), (124, 140, 80)]],
}
ROCKP = [(62, 60, 72), (96, 96, 108), (128, 130, 140), (164, 166, 174), (198, 200, 206)]
REDROCK = [(84, 46, 36), (130, 72, 50), (166, 100, 68), (198, 136, 92), (226, 176, 130)]
OBSID = [(20, 14, 26), (44, 34, 56), (70, 56, 84), (104, 86, 120), (150, 130, 170)]
ICEROCK = [(90, 110, 140), (140, 168, 196), (180, 206, 228), (220, 236, 248), (250, 252, 255)]

# ----------------------------------------------------------------- spawn helpers
def free_spot(rnd, cols, ops, margin=90, avoid=(), mind=40, tries=400, area=None):
    for _ in range(tries):
        if area: x = rnd.uniform(area[0], area[2]); y = rnd.uniform(area[1], area[3])
        else: x = rnd.uniform(margin, W - margin); y = rnd.uniform(margin, H - margin)
        if in_gap(x, y, ops, 40) and (x < 160 or x > W - 160 or y < 160 or y > H - 160): continue
        ok = True
        for c in cols:
            if c[0] == 'r':
                if c[1] - 20 < x < c[1] + c[3] + 20 and c[2] - 20 < y < c[2] + c[4] + 20: ok = False; break
            elif math.hypot(x - c[0], y - c[1]) < c[2] + 20: ok = False; break
        if ok and all(math.hypot(x - a[0], y - a[1]) > mind for a in avoid):
            return round(x), round(y)
    return round(W / 2), round(H / 2)

# ----------------------------------------------------------------- region builders
def build_region(rid):
    rnd = random.Random(sum(map(ord, rid)) * 7); random.seed(sum(map(ord, rid)) * 7)
    ops = openings(rid)
    cols, spawns, npcs, nodes, props_ = [], [], [], [], []
    name, lvl = META[rid]
    gp = gap_points(ops)

    if rid in ('vila', 'porto'):
        im, extra = build_town(rid, ops, cols, npcs, rnd)
        props_ = extra
    else:
        spec = BIOMES[rid]
        im = ground(spec['ground'], seed=sum(map(ord, rid)) % 997)
        dr = ImageDraw.Draw(im, 'RGBA')
        # trail from each opening toward the middle
        for (px, py) in gp:
            mx, my = W / 2 + rnd.randint(-160, 160), H / 2 + rnd.randint(-120, 120)
            pts = [(px, py), ((px + mx) / 2 + rnd.randint(-80, 80), (py + my) / 2 + rnd.randint(-60, 60)), (mx, my)]
            path(dr, pts, 22, spec['trail'][0], spec['trail'][1])
            road_noise(dr, pts, 22, spec['trail'][1], 400)
        spec['decor'](dr, rnd, ops, cols, nodes, props_)
        border(dr, ops, spec['border'], cols, rnd)
        avoid = []
        for k, cnt in spec['mobs']:
            for _ in range(int(cnt * 5.6)):
                x, y = free_spot(rnd, cols, ops, avoid=avoid, mind=70, area=spec.get('area', {}).get(k))
                avoid.append((x, y)); spawns.append({'k': k, 'x': x, 'y': y})
        for i, sp in enumerate(spawns):
            if i % 5 == 2: sp['elite'] = True
        for b in spec.get('boss', []):
            spawns.append(b)
        if spec.get('rare'):
            x, y = free_spot(rnd, cols, ops, avoid=avoid, mind=200)
            spawns.append({'k': spec['rare'], 'x': x, 'y': y, 'rare': True})
        for npc in spec.get('npcs', []):
            npcs.append(npc)
        for nd in spec.get('nodes', []):
            k, cnt, area = nd
            for _ in range(cnt * 2 if k == "rede" else int(cnt * 4.5)):
                x, y = free_spot(rnd, cols, ops, avoid=avoid, mind=60, area=area)
                avoid.append((x, y)); nodes.append({'item': k, 'x': x, 'y': y})
    im.save(f'px/world/{rid}.png', optimize=True)
    exits = [{'side': s, 'to': t} for s, t in ops]
    labels = [p for p in props_ if p['k'] == 'label']
    props_ = [p for p in props_ if p['k'] != 'label']
    return {'labels': labels, 'id': rid, 'name': name, 'lvl': lvl, 'img': f'img/world/{rid}.png', 'w': W, 'h': H, 'grid': POS[rid],
            'exits': exits, 'cols': cols, 'spawns': spawns, 'npcs': npcs, 'nodes': nodes, 'props': props_,
            'safe': rid in ('vila', 'porto'), 'statue': (props_[0]['x'], props_[0]['y']) if props_ and props_[0]['k'] == 'statue' else None}

# ---- biome decor functions ------------------------------------------------
def decor_meadow(dr, rnd, ops, cols, nodes, props_):
    GR = [(38, 74, 40), (58, 112, 52), (92, 150, 62)]
    g = fbm(70)
    for _ in range(n(4200)):
        x, y = rnd.randrange(8, W - 8), rnd.randrange(8, H - 8)
        if g[y, x] > .5: tuft(dr, x, y, rnd.uniform(.7, 1.2), GR)
    for _ in range(n(900)):
        x, y = rnd.randrange(8, W - 8), rnd.randrange(8, H - 8)
        flower(dr, x, y, rnd.choice([(250, 250, 250), (240, 220, 90), (190, 140, 230), (240, 140, 140)]))
    for _ in range(n(26)):
        x, y = rnd.randrange(80, W - 80), rnd.randrange(80, H - 80)
        if not in_gap(x, y, ops, 60): r = rnd.randint(10, 16); shrub(dr, x, y, r, [(38, 74, 40), (58, 112, 52), (92, 150, 62)]); cols.append([x, y, r])
    for _ in range(n(10)):
        x, y = rnd.randrange(120, W - 300), rnd.randrange(120, H - 120)
        for _ in range(rnd.randint(2, 4)): rock(dr, x + rnd.randint(-30, 30), y + rnd.randint(-20, 20), rnd.randint(8, 18), ROCKP, cols)
    # Covil do Lobo Rei (east): ring of rocks + bones
    cx, cy = W - 230, H / 2 - 220
    for k in range(14):
        a = k / 14 * 2 * math.pi
        if not (-0.5 < a - math.pi < 0.5): rock(dr, cx + math.cos(a) * 120, cy + math.sin(a) * 95, rnd.randint(16, 26), ROCKP, cols)
    for _ in range(n(14)): bones(dr, cx + rnd.randint(-80, 80), cy + rnd.randint(-60, 60))
    for _ in range(n(300)): pebbles(dr, rnd.randrange(W), rnd.randrange(H), ROCKP[2:4])

def decor_forest(dr, rnd, ops, cols, nodes, props_):
    for _ in range(n(3000)):
        x, y = rnd.randrange(W), rnd.randrange(H)
        dr.point((x, y), fill=rnd.choice([(120, 90, 40), (150, 110, 50), (90, 70, 40), (60, 100, 46)]))
    for _ in range(n(1500)): tuft(dr, rnd.randrange(W), rnd.randrange(H), .8, [(30, 64, 34), (46, 96, 46), (80, 130, 60)])
    placed = 0
    for _ in range(n(900)):
        x, y = rnd.randrange(60, W - 60), rnd.randrange(60, H - 60)
        if in_gap(x, y, ops, 60) or math.hypot(x - W / 2, y - H / 2) < 90: continue
        r = rnd.randint(22, 40)
        if any(math.hypot(x - c[0], y - c[1]) < c[2] + r * .7 for c in cols if c[0] != 'r'): continue
        tree(dr, x, y, r, rnd.choice(TREEPALS['forest'])); cols.append([x, y, int(r * .78)]); placed += 1
        if placed > n(70): break
    for _ in range(n(12)):
        x, y = rnd.randrange(100, W - 100), rnd.randrange(100, H - 100)
        log(dr, x, y, rnd.randint(40, 70), rnd.uniform(0, math.pi)); cols.append([x, y, 14])
    for _ in range(n(90)): mushroom(dr, rnd.randrange(W), rnd.randrange(H), rnd.choice([(200, 60, 50), (220, 160, 80), (230, 220, 200)]))
    for _ in range(n(20)):
        x, y = rnd.randrange(W), rnd.randrange(H)
        for k in range(6):  # spider web patches
            a = k / 6 * math.pi * 2; dr.line([(x, y), (x + math.cos(a) * 12, y + math.sin(a) * 12)], fill=(230, 230, 230, 160))
        dr.ellipse([x - 6, y - 6, x + 6, y + 6], outline=(230, 230, 230, 140))

def decor_canyon(dr, rnd, ops, cols, nodes, props_):
    for _ in range(n(140)):
        x, y = rnd.randrange(80, W - 80), rnd.randrange(80, H - 80)
        if not in_gap(x, y, ops, 60) and math.hypot(x - W / 2, y - H / 2) > 120 and rnd.random() < .5:
            rock(dr, x, y, rnd.randint(10, 30), REDROCK, cols)
    for _ in range(n(50)): cactus(dr, rnd.randrange(40, W - 40), rnd.randrange(40, H - 40))
    for _ in range(n(40)): bones(dr, rnd.randrange(W), rnd.randrange(H))
    for _ in range(n(500)): tuft(dr, rnd.randrange(W), rnd.randrange(H), .7, [(96, 70, 40), (132, 98, 54), (170, 132, 74)])
    for _ in range(n(700)): pebbles(dr, rnd.randrange(W), rnd.randrange(H), REDROCK[2:4])
    # cracks
    for _ in range(n(160)):
        x, y = rnd.randrange(W), rnd.randrange(H); pts = [(x, y)]
        for k in range(rnd.randint(3, 6)): x += rnd.choice([-3, -2, 2, 3]); y += rnd.choice([-2, -1, 1, 2]); pts.append((x, y))
        dr.line(pts, fill=(130, 80, 48))

def decor_swamp(dr, rnd, ops, cols, nodes, props_):
    WATER = [(28, 54, 56), (40, 74, 72), (70, 110, 100)]
    for _ in range(n(26)):
        x, y = rnd.randrange(150, W - 150), rnd.randrange(150, H - 150)
        if in_gap(x, y, ops, 120) or math.hypot(x - W / 2, y - H / 2) < 130: continue
        if any(math.hypot(x - c[0], y - c[1]) < c[2] + 80 for c in cols if c[0] != 'r'): continue
        pool(dr, x, y, rnd.randint(40, 90), rnd.randint(28, 50), WATER, lily=True, cols_out=cols)
    for _ in range(n(160)): reeds(dr, rnd.randrange(W), rnd.randrange(H))
    for _ in range(n(18)):
        x, y = rnd.randrange(80, W - 80), rnd.randrange(80, H - 80)
        if not in_gap(x, y, ops, 60): dead_tree(dr, x, y, rnd.randint(14, 22)); cols.append([x, y, 10])
    for _ in range(n(60)): mushroom(dr, rnd.randrange(W), rnd.randrange(H), (120, 200, 150), glow=True)
    # lodoso camp (south-west)
    cx, cy = 360, H - 260
    for k, (dx, dy) in enumerate(((-60, -40), (50, -50), (0, 50), (-90, 50))):
        hut_stilts(dr, cx + dx, cy + dy); cols.append([cx + dx, cy + dy, 22])
    for k in range(3): fish_rack(dr, cx - 30 + k * 40, cy - 100)
    for _ in range(n(600)): tuft(dr, rnd.randrange(W), rnd.randrange(H), .8, [(50, 70, 40), (70, 96, 50), (100, 126, 66)])

def decor_dark(dr, rnd, ops, cols, nodes, props_):
    placed = 0
    for _ in range(n(900)):
        x, y = rnd.randrange(60, W - 60), rnd.randrange(60, H - 60)
        if in_gap(x, y, ops, 60) or math.hypot(x - W / 2, y - H / 2) < 100: continue
        r = rnd.randint(24, 42)
        if any(math.hypot(x - c[0], y - c[1]) < c[2] + r * .7 for c in cols if c[0] != 'r'): continue
        if rnd.random() < .2: dead_tree(dr, x, y, r * .6, (50, 40, 54), (70, 60, 76)); cols.append([x, y, 10])
        else: tree(dr, x, y, r, rnd.choice(TREEPALS['dark'])); cols.append([x, y, int(r * .78)])
        placed += 1
        if placed > n(80): break
    for _ in range(n(140)): mushroom(dr, rnd.randrange(W), rnd.randrange(H), (90, 170, 240), (220, 250, 255), glow=True)
    for _ in range(n(50)):
        x, y = rnd.randrange(W), rnd.randrange(H); rr = rnd.randint(10, 22)
        for k in range(8):
            a = k / 8 * math.pi * 2; dr.line([(x, y), (x + math.cos(a) * rr, y + math.sin(a) * rr)], fill=(220, 220, 240, 150))
        for q in (.4, .75): dr.ellipse([x - rr * q, y - rr * q, x + rr * q, y + rr * q], outline=(220, 220, 240, 120))
    for _ in range(n(1200)): tuft(dr, rnd.randrange(W), rnd.randrange(H), .8, [(30, 40, 44), (44, 60, 60), (70, 90, 84)])

def decor_snow(dr, rnd, ops, cols, nodes, props_):
    placed = 0
    for _ in range(n(600)):
        x, y = rnd.randrange(60, W - 60), rnd.randrange(60, H - 60)
        if in_gap(x, y, ops, 60) or math.hypot(x - W / 2, y - H / 2) < 110: continue
        r = rnd.randint(20, 34)
        if any(math.hypot(x - c[0], y - c[1]) < c[2] + r * .8 for c in cols if c[0] != 'r'): continue
        pine(dr, x, y, r, snow=True); cols.append([x, y, int(r * .7)]); placed += 1
        if placed > n(50): break
    for _ in range(n(40)):
        x, y = rnd.randrange(80, W - 80), rnd.randrange(80, H - 80)
        if not in_gap(x, y, ops, 60): rock(dr, x, y, rnd.randint(10, 24), ICEROCK, cols)
    for _ in range(n(5)):
        x, y = rnd.randrange(200, W - 200), rnd.randrange(200, H - 200)
        if math.hypot(x - W / 2, y - H / 2) > 200: pool(dr, x, y, rnd.randint(50, 90), rnd.randint(30, 50), [(150, 190, 220), (190, 222, 242), (240, 250, 255)], cols_out=cols)
    for _ in range(n(900)):
        x, y = rnd.randrange(W), rnd.randrange(H); dr.point((x, y), fill=(255, 255, 255))
    for _ in range(n(400)): tuft(dr, rnd.randrange(W), rnd.randrange(H), .6, [(150, 160, 150), (180, 190, 180), (220, 226, 220)])
    # Sigrid's camp (center-north)
    cx, cy = W / 2 + 40, H / 2 - 40
    tent(dr, cx - 60, cy - 10); cols.append([cx - 60, cy - 10, 26]); campfire(dr, cx, cy + 20)
    crate(dr, cx + 40, cy - 30); barrel(dr, cx + 66, cy - 18)

def decor_ruins(dr, rnd, ops, cols, nodes, props_):
    for _ in range(n(40)):
        x, y = rnd.randrange(80, W - 160), rnd.randrange(80, H - 120)
        if in_gap(x, y, ops, 80) or math.hypot(x - W / 2, y - H / 2) < 130: continue
        if rnd.random() < .5: ruin_wall(dr, x, y, rnd.choice([12, 14]), rnd.randint(40, 110), cols)
        else: ruin_wall(dr, x, y, rnd.randint(40, 110), rnd.choice([12, 14]), cols)
    # cobble plaza patches
    for _ in range(n(14)):
        x, y = rnd.randrange(100, W - 100), rnd.randrange(100, H - 100)
        for k in range(rnd.randint(30, 70)):
            bx, by = x + rnd.randint(-50, 50), y + rnd.randint(-36, 36)
            dr.rectangle([bx, by, bx + 7, by + 5], fill=rnd.choice(STONE[1:3]), outline=STONE[0])
    for _ in range(n(30)):
        x, y = rnd.randrange(80, W - 80), rnd.randrange(80, H - 80)
        if not in_gap(x, y, ops, 60): pillar(dr, x, y, rnd.randint(8, 12), broken=rnd.random() < .5, cols=cols)
    # elder golem arena (north-west): circle of pillars
    cx, cy = 320, 300
    for k in range(10):
        a = k / 10 * 2 * math.pi
        if not (0.2 < a < 1.2): pillar(dr, cx + math.cos(a) * 150, cy + math.sin(a) * 115, 11, broken=k % 3 == 0, cols=cols)
    for k in range(120):
        bx, by = cx + rnd.randint(-120, 120), cy + rnd.randint(-90, 90)
        if ((bx - cx) / 130) ** 2 + ((by - cy) / 100) ** 2 < 1: dr.rectangle([bx, by, bx + 8, by + 6], fill=rnd.choice(STONE[1:3]), outline=STONE[0])
    for _ in range(n(2000)): tuft(dr, rnd.randrange(W), rnd.randrange(H), .8, [(60, 84, 50), (84, 112, 60), (120, 146, 80)])

BIOMES = {
    'pradaria': dict(rare='cervo_trovao', ground=[(64, 100, 48), (82, 124, 56), (100, 142, 64), (122, 160, 76), (150, 182, 92)], trail=[(150, 124, 80), (120, 96, 62)],
                     decor=decor_meadow, border='rocks', mobs=[('lobo', 12), ('lagarto', 3)],
                     boss=[{'k': 'lobo_rei', 'x': W - 230, 'y': H // 2 - 220, 'boss': True}], nodes=[('erva', 6, None)]),
    'floresta': dict(rare='mae_musgo', ground=[(34, 60, 34), (46, 78, 42), (58, 94, 48), (72, 110, 56), (92, 128, 66)], trail=[(110, 86, 56), (86, 66, 44)],
                     decor=decor_forest, border='trees', mobs=[('aranha', 9), ('javali', 9)], nodes=[('erva', 6, None)]),
    'desfiladeiro': dict(rare='rasga_areia', ground=[(140, 88, 52), (168, 108, 62), (190, 128, 74), (208, 148, 90), (224, 172, 112)], trail=[(200, 160, 110), (170, 126, 84)],
                         decor=decor_canyon, border='redrocks', mobs=[('escorpiao', 10), ('lagarto', 7)]),
    'pantano': dict(rare='hidra_lodo', ground=[(50, 64, 42), (62, 78, 48), (74, 90, 54), (88, 102, 60), (106, 116, 70)], trail=[(98, 86, 58), (76, 66, 44)],
                    decor=decor_swamp, border='swamp', mobs=[('lodoso', 14)], nodes=[('cogumelo', 7, None), ('rede', 1, (300, H - 380, 440, H - 300))],
                    area={'lodoso': None}),
    'bosque': dict(rare='olho_vazio', ground=[(30, 40, 40), (38, 50, 48), (46, 60, 54), (56, 70, 60), (68, 82, 68)], trail=[(70, 66, 60), (54, 50, 46)],
                   decor=decor_dark, border='dark', mobs=[('aranha_sombria', 10), ('lobo_sombrio', 8)]),
    'picos': dict(rare='yeti', ground=[(196, 206, 220), (212, 220, 232), (224, 230, 240), (236, 240, 248), (248, 250, 255)], trail=[(170, 180, 196), (150, 160, 178)],
                  decor=decor_snow, border='pines', mobs=[('lobo_gelo', 10), ('golem_gelo', 5)],
                  npcs=[{'id': 'sigrid', 'x': W // 2 + 40, 'y': H // 2 + 50}, {'id': 'thorvald', 'x': W // 2 + 190, 'y': H // 2 - 20, 'gryph': [W // 2 + 244, H // 2 + 20]}], nodes=[('cristal', 6, None)]),
    'savana': dict(ground=[(150, 130, 60), (176, 154, 72), (196, 172, 86), (214, 190, 104), (230, 208, 128)], trail=[(206, 170, 110), (176, 140, 88)],
                   decor=lambda *a: decor_savana(*a), border='savana', mobs=[('hiena', 11), ('lagarto', 5)],
                   npcs=[{'id': 'kael', 'x': W // 2 - 30, 'y': H // 2 + 60}]),
    'costa': dict(ground=[(196, 176, 126), (212, 192, 140), (224, 206, 154), (234, 218, 170), (244, 232, 190)], trail=[(180, 160, 116), (156, 136, 98)],
                  decor=lambda *a: decor_coast(*a), border='rocks', mobs=[('caranguejo', 10), ('lodoso_mar', 8)],
                  npcs=[{'id': 'marisa', 'x': W // 2 - 100, 'y': H // 2 + 40}]),
    'cinzas': dict(ground=[(40, 34, 36), (56, 46, 46), (72, 58, 54), (90, 72, 64), (110, 88, 74)], trail=[(100, 84, 76), (78, 64, 58)],
                   decor=lambda *a: decor_ash(*a), border='ash', mobs=[('golem_magma', 6), ('salamandra', 10)],
                   npcs=[{'id': 'ysolda', 'x': W // 2 - 40, 'y': H // 2 + 50}]),
    'ruinas': dict(ground=[(84, 84, 66), (102, 100, 78), (120, 116, 90), (140, 134, 104), (160, 154, 120)], trail=[(150, 140, 112), (120, 112, 90)],
                   decor=decor_ruins, border='ruins', mobs=[('golem', 8), ('escorpiao_rubro', 8)],
                   boss=[{'k': 'golem_anciao', 'x': 320, 'y': 300, 'boss': True}]),
}

def acacia(dr, x, y, r):
    dr.ellipse([x - r + 6, y - r * .6 + 8, x + r + 8, y + r * .6 + 10], fill=(0, 0, 0, 70))
    dr.ellipse([x - r - 1, y - r * .62 - 1, x + r + 1, y + r * .62 + 1], fill=INK)
    dr.ellipse([x - r, y - r * .62, x + r, y + r * .62], fill=(84, 110, 44))
    for _ in range(int(r)):
        a = random.uniform(0, 6.28); d = random.uniform(0, .7); cx2, cy2 = x + math.cos(a) * r * d, y + math.sin(a) * r * .6 * d
        rr = random.randint(3, 7); dr.ellipse([cx2 - rr, cy2 - rr * .7, cx2 + rr, cy2 + rr * .7], fill=random.choice([(110, 140, 56), (134, 160, 70)]))
    dr.point((x - r * .3, y - r * .2), fill=(180, 200, 110))

def mound(dr, x, y):
    dr.ellipse([x - 10, y - 4, x + 14, y + 12], fill=(0, 0, 0, 60))
    dr.polygon([(x - 10, y + 8), (x - 4, y - 14), (x + 4, y - 18), (x + 10, y + 8)], fill=INK)
    dr.polygon([(x - 9, y + 7), (x - 3, y - 12), (x + 3, y - 16), (x + 9, y + 7)], fill=(170, 120, 70))
    dr.line([(x - 2, y - 8), (x - 4, y + 4)], fill=(130, 90, 50))

def lava(dr, x, y, rx, ry, cols):
    pts = [(x + math.cos(a / 14 * 6.28) * rx * random.uniform(.85, 1.1), y + math.sin(a / 14 * 6.28) * ry * random.uniform(.85, 1.1)) for a in range(14)]
    dr.polygon(pts, fill=INK)
    dr.polygon([(x + (px - x) * .92, y + (py - y) * .92) for px, py in pts], fill=(160, 40, 20))
    dr.polygon([(x + (px - x) * .75, y + (py - y) * .75) for px, py in pts], fill=(236, 100, 30))
    dr.polygon([(x + (px - x) * .45, y + (py - y) * .45) for px, py in pts], fill=(255, 190, 70))
    for _ in range(int(rx / 6)):
        a = random.uniform(0, 6.28); d = random.uniform(.1, .6); cx2, cy2 = x + math.cos(a) * rx * d, y + math.sin(a) * ry * d
        dr.ellipse([cx2 - 3, cy2 - 2, cx2 + 3, cy2 + 2], fill=(70, 30, 26))
    nn = max(1, int(rx / ry)); 
    for i in range(nn): cols.append([round(x - rx + rx * (2 * i + 1) / nn), round(y), round(min(ry, rx / nn) * 1.05)])

def wreck(dr, x, y, ang):
    L = 70
    pts = [(-L, 0), (-L + 14, -22), (L - 20, -22), (L, 0), (L - 20, 22), (-L + 14, 22)]
    c, s2 = math.cos(ang), math.sin(ang)
    P2 = lambda px, py: (x + px * c - py * s2, y + px * s2 + py * c)
    dr.polygon([P2(px + 6, py + 8) for px, py in pts], fill=(0, 0, 0, 60))
    dr.polygon([P2(*p) for p in pts], fill=INK)
    dr.polygon([P2(px * .92, py * .85) for px, py in pts], fill=WOOD[1])
    for k in range(-L + 20, L - 20, 10): dr.line([P2(k, -18), P2(k, 18)], fill=WOOD[0], width=2)
    dr.polygon([P2(10, -6), P2(40, -10), P2(30, 12)], fill=(60, 50, 40))
    dr.line([P2(-20, 0), P2(-20 + 50, 30)], fill=WOOD[3], width=4)

def decor_savana(dr, rnd, ops, cols, nodes, props_):
    for _ in range(n(1800)): tuft(dr, rnd.randrange(W), rnd.randrange(H), rnd.uniform(.8, 1.3), [(150, 120, 50), (190, 160, 70), (230, 200, 110)])
    for _ in range(n(26)):
        x, y = rnd.randrange(80, W - 80), rnd.randrange(80, H - 80)
        if not in_gap(x, y, ops, 60) and math.hypot(x - W / 2, y - H / 2) > 160: r = rnd.randint(26, 40); acacia(dr, x, y, r); cols.append([x, y, 12])
    for _ in range(n(24)):
        x, y = rnd.randrange(80, W - 80), rnd.randrange(80, H - 80)
        if not in_gap(x, y, ops, 60): mound(dr, x, y); cols.append([x, y, 9])
    for _ in range(n(20)): rock(dr, rnd.randrange(100, W - 100), rnd.randrange(100, H - 100), rnd.randint(10, 20), REDROCK, cols)
    for _ in range(n(30)): bones(dr, rnd.randrange(W), rnd.randrange(H))
    cx, cy = W / 2 + 30, H / 2 - 20
    tent(dr, cx - 60, cy - 20); cols.append([cx - 60, cy - 20, 26]); campfire(dr, cx + 10, cy + 10)

def decor_coast(dr, rnd, ops, cols, nodes, props_):
    sea = [(36, 90, 130), (50, 116, 156), (90, 160, 196), (200, 230, 240)]
    left = W - 300
    pts = [(left + 16 * math.sin(y / 80) + rnd.randint(-4, 4), y) for y in range(0, H + 40, 40)]
    dr.polygon([(px - 8, py) for px, py in pts] + [(W, H), (W, 0)], fill=(230, 214, 168))
    dr.polygon(pts + [(W, H), (W, 0)], fill=sea[0])
    for _ in range(n(400)):
        x, y = rnd.randrange(left + 20, W), rnd.randrange(H); dr.line([(x, y), (x + rnd.randint(3, 8), y)], fill=rnd.choice(sea[1:3]))
    for (px, py), (qx, qy) in zip(pts, pts[1:]): dr.line([(px + 3, py), (qx + 3, qy)], fill=sea[3], width=2)
    for y in range(0, H, 80): cols.append(['r', left + 16, y, W - left, 80])
    for k in range(5):
        x, y = rnd.randrange(300, left - 120), rnd.randrange(200, H - 200)
        if not in_gap(x, y, ops, 120): wreck(dr, x, y, rnd.uniform(0, 3.14)); cols.append([x, y, 30])
    for _ in range(n(16)):
        x, y = rnd.randrange(80, left - 60), rnd.randrange(80, H - 80)
        if not in_gap(x, y, ops, 60): palm(dr, x, y); cols.append([x, y, 10])
    for _ in range(n(14)): log(dr, rnd.randrange(100, left - 60), rnd.randrange(100, H - 100), rnd.randint(30, 60), rnd.uniform(0, 3.14))
    for _ in range(n(10)):
        x, y = rnd.randrange(100, left - 100), rnd.randrange(100, H - 100)
        pool(dr, x, y, rnd.randint(16, 28), rnd.randint(10, 18), [(60, 120, 150), (90, 160, 190), (200, 230, 240)], cols_out=cols)
    for _ in range(n(300)): tuft(dr, rnd.randrange(W - 300), rnd.randrange(H), .7, [(110, 130, 70), (140, 160, 84), (180, 190, 110)])
    cx, cy = W / 2 - 60, H / 2 - 30
    tent(dr, cx - 50, cy - 10); cols.append([cx - 50, cy - 10, 26]); campfire(dr, cx + 20, cy + 20); boat(dr, cx + 120, cy - 30)

def decor_ash(dr, rnd, ops, cols, nodes, props_):
    for _ in range(n(14)):
        x, y = rnd.randrange(200, W - 200), rnd.randrange(200, H - 200)
        if in_gap(x, y, ops, 140) or math.hypot(x - W / 2, y - H / 2) < 200: continue
        if any(math.hypot(x - c[0], y - c[1]) < c[2] + 90 for c in cols if c[0] != 'r'): continue
        lava(dr, x, y, rnd.randint(40, 90), rnd.randint(26, 50), cols)
    for _ in range(n(40)):
        x, y = rnd.randrange(80, W - 80), rnd.randrange(80, H - 80)
        if not in_gap(x, y, ops, 60): rock(dr, x, y, rnd.randint(10, 26), OBSID, cols)
    for _ in range(n(24)):
        x, y = rnd.randrange(80, W - 80), rnd.randrange(80, H - 80)
        if not in_gap(x, y, ops, 60): dead_tree(dr, x, y, rnd.randint(12, 20), (30, 24, 26), (50, 40, 40)); cols.append([x, y, 8])
    for _ in range(n(1500)):
        x, y = rnd.randrange(W), rnd.randrange(H); dr.point((x, y), fill=rnd.choice([(120, 110, 110), (150, 140, 136), (255, 140, 60)]))
    cx, cy = W / 2, H / 2 - 30
    tent(dr, cx - 80, cy - 10); cols.append([cx - 80, cy - 10, 26]); campfire(dr, cx, cy + 20); anvil(dr, cx + 60, cy)


# ----------------------------------------------------------------- towns
def build_town(rid, ops, cols, npcs, rnd):
    if rid == 'vila':
        im = ground([(74, 112, 52), (90, 132, 60), (106, 148, 68), (124, 164, 80), (150, 186, 96)], seed=11)
    else:
        im = ground([(196, 170, 120), (212, 186, 132), (222, 198, 144), (232, 210, 158), (242, 224, 176)], seed=12)
    dr = ImageDraw.Draw(im, 'RGBA')
    props_ = []
    cx, cy = W // 2, H // 2
    ROAD = [(176, 150, 106), (140, 116, 80)] if rid == 'vila' else [(176, 150, 110), (150, 124, 90)]
    for (px, py) in gap_points(ops):
        path(dr, [(px, py), (cx, cy)], 46, ROAD[0], ROAD[1]); road_noise(dr, [(px, py), (cx, cy)], 46, ROAD[1], 1200)
    # plaza
    dr.ellipse([cx - 120, cy - 90, cx + 120, cy + 90], fill=ROAD[1])
    dr.ellipse([cx - 116, cy - 86, cx + 116, cy + 86], fill=(150, 146, 140))
    for k in range(900):
        a = rnd.uniform(0, 2 * math.pi); d = math.sqrt(rnd.random())
        bx, by = cx + math.cos(a) * 110 * d, cy + math.sin(a) * 80 * d
        dr.rectangle([bx, by, bx + 6, by + 4], fill=rnd.choice([(160, 156, 150), (136, 132, 128), (176, 172, 166)]), outline=(110, 106, 104))
    statue(dr, cx, cy); cols.append([cx, cy, 30])
    props_.append({'k': 'statue', 'x': cx, 'y': cy})
    if rid == 'vila':
        houses = [(cx - 420, cy - 300, 150, 100), (cx - 220, cy - 330, 130, 90), (cx + 170, cy - 320, 150, 100), (cx + 400, cy - 300, 140, 96),
                  (cx - 440, cy + 150, 150, 100), (cx + 180, cy + 170, 140, 96), (cx + 420, cy + 150, 150, 100), (cx - 240, cy + 190, 120, 90)]
        for (x, y, w, h) in houses:
            house(dr, x, y, w, h); cols.append(['r', x, y, w, h + 8])
        well(dr, cx - 170, cy - 40); cols.append([cx - 170, cy - 40, 20])
        stall(dr, cx + 150, cy - 10, (200, 60, 60), (240, 230, 210)); cols.append(['r', cx + 150, cy - 10, 60, 46])     # Elena
        anvil(dr, cx - 150, cy + 90); cols.append([cx - 150, cy + 90, 12])   # forge
        dr.rectangle([cx - 200, cy + 70, cx - 176, cy + 110], fill=INK); dr.rectangle([cx - 199, cy + 71, cx - 177, cy + 109], fill=(90, 40, 30))
        dr.rectangle([cx - 195, cy + 80, cx - 181, cy + 100], fill=(240, 120, 40)); cols.append(['r', cx - 200, cy + 70, 24, 40])
        crop_field(dr, cx - 700, cy - 120, 150, 110); crop_field(dr, cx - 700, cy + 30, 150, 110)
        fence(dr, cx - 712, cy - 132, cx - 538, cy - 132); fence(dr, cx - 712, cy + 152, cx - 538, cy + 152)
        cols.append(['r', cx - 712, cy - 135, 176, 6]); cols.append(['r', cx - 712, cy + 149, 176, 6])
        for k in range(8): barrel(dr, cx + 260 + (k % 4) * 20, cy + 300 + (k // 4) * 20)
        cols.append(['r', cx + 250, cy + 290, 80, 40])
        for k in range(5): crate(dr, cx - 330 + k * 20, cy - 160)
        for _ in range(n(60)):
            x, y = rnd.randrange(60, W - 60), rnd.randrange(60, H - 60)
            if math.hypot(x - cx, y - cy) > 520 and not in_gap(x, y, ops, 80):
                r = rnd.randint(24, 36); tree(dr, x, y, r, rnd.choice(TREEPALS['forest'])); cols.append([x, y, int(r * .78)])
        for _ in range(n(1500)): tuft(dr, rnd.randrange(W), rnd.randrange(H), .8, [(40, 80, 40), (60, 116, 52), (96, 156, 66)])
        for _ in range(n(600)): flower(dr, rnd.randrange(W), rnd.randrange(H), rnd.choice([(250, 250, 250), (240, 220, 90), (240, 140, 160)]))
        props_.append({'k': 'label', 'x': cx - 420 + 75, 'y': cy - 300 + 40, 't': 'Taverna do Javali Dourado'})
        npcs += [{'id': 'hilda', 'x': cx - 420 + 110, 'y': cy - 300 + 128}, {'id': 'garrik', 'x': cx + 260, 'y': cy + 120, 'gryph': [cx + 312, cy + 132]}]
        npcs += [{'id': 'mirena', 'x': cx + 60, 'y': cy - 110}, {'id': 'tobias', 'x': cx - 620, 'y': cy + 10},
                 {'id': 'brann', 'x': cx - 140, 'y': cy + 120}, {'id': 'elena', 'x': cx + 180, 'y': cy + 54},
                 {'id': 'yorik', 'x': cx + 300, 'y': cy - 150}]
    else:
        # sea along the south (impassable) + docks
        sea = [(36, 90, 130), (50, 116, 156), (90, 160, 196), (200, 230, 240)]
        top = H - 230
        pts = [(0, top)]
        for x in range(0, W + 40, 40): pts.append((x, top + 14 * math.sin(x / 90) + rnd.randint(-4, 4)))
        pts += [(W, H), (0, H)]
        dr.polygon([(p[0], p[1] - 8) for p in pts[1:-2]] + [(W, H), (0, H)], fill=(230, 214, 168))
        dr.polygon(pts, fill=sea[0])
        for _ in range(n(500)):
            x, y = rnd.randrange(W), rnd.randrange(top + 20, H)
            dr.line([(x, y), (x + rnd.randint(3, 8), y)], fill=rnd.choice(sea[1:3]))
        for x in range(0, W, 40):
            dr.line([(x, top + 14 * math.sin(x / 90) + 3), (x + 40, top + 14 * math.sin((x + 40) / 90) + 3)], fill=sea[3], width=2)
        for x in range(0, W, 80): cols.append(['r', x, top + 16, 80, H - top])
        for dxk in (-380, 260):
            x0 = cx + dxk
            dr.rectangle([x0 - 1, top - 10, x0 + 41, top + 150], fill=INK)
            for yy in range(top - 9, top + 150, 7):
                dr.rectangle([x0, yy, x0 + 40, yy + 5], fill=WOOD[2]); dr.line([(x0, yy), (x0 + 40, yy)], fill=WOOD[3])
            boat(dr, x0 + 80, top + 110)
        houses = [(cx - 430, cy - 280, 150, 100), (cx - 200, cy - 320, 130, 90), (cx + 190, cy - 300, 150, 96), (cx + 430, cy - 260, 140, 96), (cx - 470, cy + 40, 130, 90)]
        for (x, y, w, h) in houses: house(dr, x, y, w, h); cols.append(['r', x, y, w, h + 8])
        stall(dr, cx + 200, cy + 30, (40, 110, 170), (240, 236, 220)); cols.append(['r', cx + 200, cy + 30, 60, 46])
        for k in range(6): barrel(dr, cx + 420 + (k % 3) * 20, cy + 60 + (k // 3) * 20)
        for k in range(4): crate(dr, cx - 200 + k * 20, cy + 120)
        for _ in range(n(16)):
            x, y = rnd.randrange(80, W - 80), rnd.randrange(60, top - 60)
            if math.hypot(x - cx, y - cy) > 300 and not in_gap(x, y, ops, 80): palm(dr, x, y); cols.append([x, y, 10])
        for _ in range(n(400)): tuft(dr, rnd.randrange(W), rnd.randrange(top), .7, [(110, 130, 70), (140, 160, 84), (180, 190, 110)])
        ship(dr, cx + 420, top + 120)
        props_.append({'k': 'label', 'x': cx - 430 + 75, 'y': cy - 280 + 40, 't': 'Taverna da Âncora'})
        props_.append({'k': 'label', 'x': cx + 420, 'y': top + 70, 't': 'Navio Estrela-do-Mar'})
        npcs += [{'id': 'nilo', 'x': cx + 230, 'y': cy + 100}, {'id': 'doran', 'x': cx - 90, 'y': cy - 120},
                 {'id': 'bento', 'x': cx - 430 + 110, 'y': cy - 280 + 128}, {'id': 'ivo', 'x': cx + 300, 'y': top - 20},
                 {'id': 'lysa', 'x': cx - 240, 'y': cy + 40, 'gryph': [cx - 290, cy + 130]}]
    # town border (trees / rocks) leaves openings
    border(dr, ops, 'trees' if rid == 'vila' else 'rocks', cols, rnd)
    return im, props_


if __name__ == '__main__':
    world = {'regions': {}, 'grid': {f'{k[0]},{k[1]}': v for k, v in GRID.items()}, 'W': W, 'H': H, 'gap': GAP, 'cols': 4, 'rows': 3,
             'start': {'region': 'vila', 'x': W // 2 + 20, 'y': H // 2 - 70}}
    for rid in GRID.values():
        world['regions'][rid] = build_region(rid)
        r = world['regions'][rid]
        print(rid, len(r['cols']), len(r['spawns']), len(r['nodes']), len(r['npcs']))
    json.dump(world, open('px/world/world.json', 'w'))
