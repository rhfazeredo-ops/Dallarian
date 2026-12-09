# Pixel art desenhado por código para as cidades (nada de imagem pronta): chãos, bordas, telhados, torres, árvores,
# muralha, barracas, fonte e lampiões. Tudo em resolução nativa (1 pixel = 2 unidades do jogo), contorno escuro,
# sombreado em 3-4 tons com luz vindo de cima-esquerda.
import numpy as np
from scipy import ndimage
from scipy.spatial import cKDTree

RNG = np.random.default_rng(11)
LX, LY = -.62, -.78                      # direção da luz (de cima-esquerda)

def C(*c): return np.array(c, np.uint8)
def smooth_noise(h, w, s, seed=0):
    r = np.random.default_rng(seed).random((h // s + 3, w // s + 3)).astype(np.float32)
    z = ndimage.zoom(r, s, order=3)[:h, :w]; z -= z.min(); return z / (z.max() + 1e-6)

# ------------------------------------------------------------------ chãos
def grama(h, w, pal=None, seed=1):
    pal = pal or [C(52, 104, 44), C(66, 126, 52), C(84, 148, 62), C(104, 168, 74), C(134, 192, 90)]
    n = smooth_noise(h, w, 24, seed) * .7 + smooth_noise(h, w, 6, seed + 1) * .3
    idx = np.clip((n * 3.2).astype(int) + 1, 1, 3)
    r = np.random.default_rng(seed + 2).random((h, w))
    idx[r < .025] = 0; idx[(r > .975)] = 4
    tufo = (r > .965) & (r < .975); idx[np.roll(tufo, 1, 0) & (idx > 1)] = 0     # tufinhos
    return np.stack(pal)[idx]

def pedras(mask, pal, mortar, hi, sp=5, seed=3, ret=False):
    """Paralelepípedo irregular (voronoi) só dentro da máscara."""
    h, w = mask.shape; rng = np.random.default_rng(seed)
    gy, gx = np.mgrid[0:h + sp:sp, 0:w + sp:sp]; pts = np.stack([gy.ravel() + rng.uniform(-sp * .4, sp * .4, gy.size), gx.ravel() + rng.uniform(-sp * .4, sp * .4, gx.size)], 1)
    ys, xs = np.nonzero(mask); _, lab = cKDTree(pts).query(np.stack([ys, xs], 1))
    L = -np.ones((h, w), np.int64); L[ys, xs] = lab
    col = np.stack(pal)[rng.integers(0, len(pal), len(pts))]
    out = np.zeros((h, w, 3), np.uint8); out[ys, xs] = col[lab]
    edge = np.zeros((h, w), bool)
    edge[:, :-1] |= (L[:, :-1] != L[:, 1:]); edge[:-1] |= (L[:-1] != L[1:])
    edge &= mask; out[edge] = mortar
    top = mask & ~edge & (np.roll(edge, 1, 0) | np.roll(edge, 1, 1)); out[top] = hi
    return out

def lajotas(h, w, a=10, b=7, cor=(200, 192, 176), mortar=(150, 140, 124), seed=4):
    y, x = np.mgrid[0:h, 0:w]; off = (y // b % 2) * (a // 2)
    rng = np.random.default_rng(seed); v = rng.integers(-10, 10, ((h // b + 2), (w // a + 3)))
    t = v[y // b, (x + off) // a][..., None]
    out = np.clip(np.array(cor)[None, None] + t, 0, 255).astype(np.uint8)
    m = ((x + off) % a == 0) | (y % b == 0); out[m] = mortar
    hi = ((x + off) % a == 1) | (y % b == 1); out[hi & ~m] = np.clip(out[hi & ~m].astype(int) + 14, 0, 255)
    return out

def agua(mask, pal=None, seed=5):
    pal = pal or [C(24, 88, 128), C(34, 118, 156), C(50, 150, 176), C(150, 222, 226)]
    h, w = mask.shape; d = ndimage.distance_transform_edt(mask)
    out = np.zeros((h, w, 3), np.uint8); out[:] = pal[2]; out[d < 5] = pal[1]; out[d < 2.5] = pal[0]
    r = np.random.default_rng(seed).random((h, w)); n = smooth_noise(h, w, 16, seed)
    out[(n > .62) & (d >= 5)] = pal[1]
    onda = (r < .006) & (d > 4)
    for k in range(3): out[np.roll(onda, k, 1) & mask] = pal[3]
    return out

def areia(h, w, seed=6):
    base = np.zeros((h, w, 3), np.uint8); base[:] = (222, 192, 134)
    r = np.random.default_rng(seed).random((h, w)); n = smooth_noise(h, w, 14, seed)
    base[n > .6] = (214, 182, 124); base[r < .05] = (198, 164, 108); base[r > .97] = (238, 214, 166); return base

def terra(h, w, seed=7):
    base = np.zeros((h, w, 3), np.uint8); base[:] = (146, 108, 70)
    r = np.random.default_rng(seed).random((h, w)); base[r < .06] = (120, 86, 54); base[r > .965] = (176, 140, 98); return base

def trigo(h, w):
    y, x = np.mgrid[0:h, 0:w]; s = ((x + y) // 3) % 2
    out = np.where(s[..., None] == 0, C(214, 172, 52), C(178, 136, 34)).astype(np.uint8)
    r = np.random.default_rng(8).random((h, w)); out[(r < .05)] = (240, 206, 96); out[((x - y) % 9 == 0) & (s == 1)] = (150, 110, 26); return out

def horta(h, w):
    out = terra(h, w, 9); y, x = np.mgrid[0:h, 0:w]
    folha = (y % 8 < 4) & ((x + (y // 8) * 3) % 6 < 4); out[folha] = (70, 140, 58); out[folha & (y % 8 == 0)] = (110, 176, 80); return out

def canteiro(h, w, flores, seed=10):
    out = grama(h, w, [C(44, 92, 40), C(56, 110, 46), C(70, 128, 54), C(86, 146, 62), C(104, 160, 72)], seed)
    rng = np.random.default_rng(seed); r = rng.random((h, w))
    for i, c in enumerate(flores):
        m = (r > .86 + i * .03) & (r < .88 + i * .03); m = ndimage.binary_dilation(m, iterations=1) & (rng.random((h, w)) < .7); out[m] = c
    return out

# ------------------------------------------------------------------ bordas
def borda(img, m, larg, cor, escuro, fora=False):
    f = (ndimage.binary_dilation(m, iterations=larg) & ~m) if fora else (m & ~ndimage.binary_erosion(m, iterations=larg))
    img[f] = cor
    hi = f & np.roll(~f, 1, 0); img[hi] = np.clip(np.array(cor).astype(int) + 22, 0, 255)
    ext = f & ~ndimage.binary_erosion(f | (m if fora else ~m), iterations=1) if not fora else (ndimage.binary_dilation(f, iterations=1) & ~f & ~m)
    img[ext] = escuro
    inn = (ndimage.binary_dilation(f, iterations=1) & ~f & (m if fora else ~m)) if fora else (ndimage.binary_dilation(f, iterations=1) & ~f & m)
    img[inn] = np.clip(np.array(cor).astype(int) - 60, 0, 255)
    return f

# ------------------------------------------------------------------ telhados
def telhado(mask, pal, ouro, contorno, seed=0, chamine=True, curvo=False):
    """Telhado de quatro águas para QUALQUER formato (L, T, cruz...): águas pela direção da distância à borda,
    cumeeiras e espigões dourados onde as águas se encontram, fiadas de telha, contorno escuro e beiral dourado."""
    rng = np.random.default_rng(seed)
    h, w = mask.shape; d = ndimage.distance_transform_edt(np.pad(mask, 1))[1:-1, 1:-1]
    gy, gx = np.gradient(ndimage.gaussian_filter(d, 2.5 if curvo else .8)); nrm = np.hypot(gx, gy) + 1e-6; nx, ny = -gx / nrm, -gy / nrm
    lit = nx * LX + ny * LY
    k0 = len(pal) - 3                                                         # paleta de 4 tons: o mais escuro é só para fiadas
    tone = np.where(lit > .45, 2, np.where(lit > -.35, 1, 0)) + k0
    curso = (np.floor(d).astype(int) % 3 == 2); tone = np.where(curso & (tone > 0), tone - 1, tone)
    out = np.zeros((h, w, 4), np.uint8); P = np.stack(pal)
    out[..., :3] = P[tone]; out[..., 3] = mask * 255
    # juntas das telhas ao longo de cada fiada
    y, x = np.mgrid[0:h, 0:w]; vert = np.abs(ny) > np.abs(nx)
    junta = np.where(vert, (x + (np.floor(d).astype(int) // 3) * 2) % 5 == 0, (y + (np.floor(d).astype(int) // 3) * 2) % 5 == 0) & ~curso
    out[junta & mask & (tone > 0), :3] = P[np.maximum(tone - 1, 0)][junta & mask & (tone > 0)]
    # águas (cima/baixo/esquerda/direita) e as linhas onde elas se encontram = espigões e cumeeira dourados
    if curvo:   # prédio curvo: telhado arredondado, só a cumeeira (eixo do formato) em dourado, telhas seguindo a curva
        from skimage.morphology import skeletonize, remove_small_objects
        sk = skeletonize(ndimage.binary_erosion(ndimage.gaussian_filter(mask.astype(float), 3) > .5, iterations=2))
        med = remove_small_objects(sk, 12) & (d >= 4)
    else:
        face = np.where(np.abs(nx) > np.abs(ny), np.where(nx > 0, 1, 2), np.where(ny > 0, 3, 4)); face[~mask] = 0
        med = np.zeros_like(mask)
        med[:, 1:] |= (face[:, 1:] != face[:, :-1]); med[1:] |= (face[1:] != face[:-1])
        med &= mask & (d >= 2.5)
    out[med, :3] = ouro[0]
    out[med & (np.roll(med, 1, 1) == False), :3] = ouro[1]
    # beiral dourado + contorno
    e1 = mask & ~ndimage.binary_erosion(mask, iterations=1); e2 = mask & ~ndimage.binary_erosion(mask, iterations=2) & ~e1
    out[e2, :3] = ouro[0]; out[e1, :3] = contorno
    # chaminé
    if chamine and mask.sum() > 900:
        cand = np.argwhere(mask & (d > 6) & (d < 10) & (tone == 2 + k0))
        if len(cand):
            cy, cx = cand[rng.integers(len(cand))]
            out[cy - 3:cy + 4, cx - 3:cx + 4, :3] = (190, 180, 166); out[cy - 3:cy + 4, cx - 3:cx + 4, 3] = 255
            out[cy - 1:cy + 2, cx - 1:cx + 2, :3] = (40, 34, 34)
            out[cy - 3, cx - 3:cx + 4, :3] = (220, 212, 200); out[cy + 3, cx - 3:cx + 4, :3] = contorno; out[cy - 3:cy + 4, cx + 3, :3] = contorno
    return out

def conico(R, pal, ouro, contorno, anel=None, raios=8):
    """Telhado cônico de torre: fatias claras/escuras pela luz, raios dourados, anel na borda e pináculo."""
    s = 2 * R + 3; y, x = np.mgrid[0:s, 0:s] - R - 1; r = np.hypot(x, y); m = r <= R
    ang = np.arctan2(y, x); lit = (np.cos(ang) * LX + np.sin(ang) * LY) * -1
    tone = np.where(lit > .35, 2, np.where(lit > -.4, 1, 0)); tone = np.where((r.astype(int) % 4 == 3) & (tone > 0), tone - 1, tone)
    out = np.zeros((s, s, 4), np.uint8); out[..., :3] = np.stack(pal)[tone]; out[..., 3] = m * 255
    rr = (np.abs(((ang + np.pi) / (2 * np.pi) * raios) % 1 - .5) > .46) & (r > R * .2) & m; out[rr, :3] = ouro[0]
    if anel is not None: a2 = m & (r > R - 4); out[a2, :3] = anel; out[m & (r > R - 4) & ((ang * R).astype(int) % 6 < 3), :3] = np.clip(np.array(anel).astype(int) + 20, 0, 255)
    out[m & (r > R - 1.2), :3] = contorno
    p = r < max(2, R * .12); out[p, :3] = ouro[1]; out[p & (r > max(2, R * .12) - 1.2), :3] = ouro[0]
    return out

# ------------------------------------------------------------------ árvores e arbustos
def copa(R, pal, seed=0, frutas=None, contorno=(22, 40, 22)):
    rng = np.random.default_rng(seed); s = 2 * R + 4; c = s / 2
    y, x = np.mgrid[0:s, 0:s].astype(np.float32); H = np.zeros((s, s), np.float32); NX = np.zeros_like(H); NY = np.zeros_like(H)
    k = 8 + R // 3
    for i in range(k):
        a = rng.uniform(0, 6.283); dd = rng.uniform(R * .15, R * .58) if i else 0; rb = rng.uniform(R * .3, R * .46) if i else R * .55
        bx, by = c + np.cos(a) * dd, c + np.sin(a) * dd; q = rb * rb - (x - bx) ** 2 - (y - by) ** 2; hz = np.sqrt(np.maximum(q, 0)) + (rb if q.max() > 0 else 0) * .2
        upd = (q > 0) & (hz > H); H[upd] = hz[upd]; NX[upd] = ((x - bx) / rb)[upd]; NY[upd] = ((y - by) / rb)[upd]
    m = H > 0; lit = NX * LX + NY * LY
    n = rng.random((s, s)); lit = lit + (n - .5) * .45
    tone = np.clip(np.digitize(lit, [-.7, -.3, .1, .55]), 0, 4)
    out = np.zeros((s, s, 4), np.uint8); out[..., :3] = np.stack(pal)[tone]; out[..., 3] = m * 255
    # bordas internas entre bolotas (dá volume)
    gy, gx = np.gradient(H); salto = (np.hypot(gx, gy) > 1.6) & m; out[salto, :3] = pal[1]
    folha = (rng.random((s, s)) < .07) & m & (lit > .1); out[folha, :3] = pal[4]          # folhinhas claras do lado da luz
    folha2 = (rng.random((s, s)) < .05) & m & (lit < -.1); out[folha2, :3] = pal[0]
    if frutas is not None:
        f = (rng.random((s, s)) < .012) & ndimage.binary_erosion(m, iterations=3)
        for dy in (0, 1):
            for dx in (0, 1): out[np.roll(np.roll(f, dy, 0), dx, 1), :3] = frutas
    e = m & ~ndimage.binary_erosion(m, iterations=1); out[e, :3] = contorno
    return out

def sombra(img, X, Y, mask, alfa=.32, dx=4, dy=6):
    h, w = mask.shape; Y0, X0 = int(Y + dy), int(X + dx)
    y0, x0 = max(0, Y0), max(0, X0); y1, x1 = min(img.shape[0], Y0 + h), min(img.shape[1], X0 + w)
    if y1 <= y0 or x1 <= x0: return
    m = mask[y0 - Y0:y1 - Y0, x0 - X0:x1 - X0]; reg = img[y0:y1, x0:x1].astype(np.float32)
    reg[m] = reg[m] * (1 - alfa) + np.array([20, 30, 40]) * alfa; img[y0:y1, x0:x1] = reg.astype(np.uint8)

# ------------------------------------------------------------------ muralha
def trecho_muralha(L, T, pedra=(196, 186, 168), escuro=(60, 52, 48)):
    """Faixa reta de muralha vista de cima: caminho de ronda no meio, ameias nos dois lados."""
    L, T = int(L), int(T); out = np.zeros((T, L, 4), np.uint8); out[..., 3] = 255
    out[..., :3] = lajotas(T, L, 8, 6, (pedra[0] - 16, pedra[1] - 16, pedra[2] - 16), (pedra[0] - 50, pedra[1] - 50, pedra[2] - 50))
    b = max(5, T // 6); x = np.arange(L)
    for side in (0, 1):
        ys = slice(0, b) if side == 0 else slice(T - b, T)
        out[ys, :, :3] = pedra
        mer = (x % 12) < 7
        blk = out[ys]; blk[:, mer, :3] = np.clip(np.array(pedra) + 18, 0, 255); blk[:, ~mer, :3] = np.array(pedra) - 30
        yl = b if side == 0 else T - b - 1; out[yl, :, :3] = escuro
    out[0, :, :3] = escuro; out[-1, :, :3] = escuro
    return out

# ------------------------------------------------------------------ itens
def barraca(w, h, cor, branco=(236, 230, 214), escuro=(40, 24, 20)):
    w, h = int(w), int(h); out = np.zeros((h, w, 4), np.uint8); out[..., 3] = 255
    x = np.arange(w); faixa = (x // 5) % 2 == 0
    out[:, faixa, :3] = cor; out[:, ~faixa, :3] = branco
    out[: h // 2, :, :3] = np.clip(out[: h // 2, :, :3].astype(int) + 14, 0, 255)
    bot = h - 3; sc = ((x % 6) < 3); out[bot:, ~sc, 3] = 0
    out[0, :, :3] = escuro; out[:, 0, :3] = escuro; out[:, -1, :3] = escuro; out[bot - 1, :, :3] = np.clip(np.array(cor) - 50, 0, 255)
    for px in (1, w - 4):
        for py in (1, bot - 4): out[py:py + 3, px:px + 3, :3] = (110, 70, 36); out[py:py + 3, px:px + 3, 3] = 255
    return out

def fonte(R):
    s = 2 * R + 3; y, x = np.mgrid[0:s, 0:s] - R - 1; r = np.hypot(x, y); out = np.zeros((s, s, 4), np.uint8)
    m = r <= R; out[m, 3] = 255; out[m, :3] = (206, 196, 176)
    blocos = m & (r > R - 7) & (((np.arctan2(y, x) * R / 6).astype(int) % 2) == 0); out[blocos, :3] = (220, 212, 194)
    w = r <= R - 7; out[w, :3] = (50, 150, 176); out[w & (r > R - 9), :3] = (30, 100, 140)
    out[w & (np.abs(r - R * .62) < .7), :3] = (110, 200, 214); onda = w & (np.random.default_rng(3).random(r.shape) < .02); out[onda, :3] = (170, 230, 234)
    inn = r <= R * .3; out[inn, :3] = (206, 196, 176); out[r <= R * .2, :3] = (90, 190, 210); out[r <= R * .1, :3] = (220, 250, 250)
    for rr in (R, R - 7, R * .3):
        out[m & (np.abs(r - rr) < .8), :3] = (70, 60, 52)
    return out

def lampiao(s=9):
    out = np.zeros((s, s, 4), np.uint8); out[..., 3] = 255; out[..., :3] = (52, 44, 40)
    out[2:-2, 2:-2, :3] = (250, 206, 90); out[3:-3, 3:-3, :3] = (255, 240, 170); out[0, :, :3] = (24, 20, 20); out[-1, :, :3] = (24, 20, 20); out[:, 0, :3] = (24, 20, 20); out[:, -1, :3] = (24, 20, 20)
    return out

def caixote(s=10):
    out = np.zeros((s, s, 4), np.uint8); out[..., 3] = 255; out[..., :3] = (150, 104, 56)
    i = np.arange(s); out[i, i, :3] = (110, 74, 38); out[i, s - 1 - i, :3] = (110, 74, 38)
    out[0, :, :3] = out[:, 0, :3] = (60, 38, 20); out[-1, :, :3] = out[:, -1, :3] = (60, 38, 20); out[1, 1:-1, :3] = (184, 136, 80); return out

def barril(R=5):
    s = 2 * R + 1; y, x = np.mgrid[0:s, 0:s] - R; r = np.hypot(x, y); out = np.zeros((s, s, 4), np.uint8); m = r <= R
    out[m, 3] = 255; out[m, :3] = (140, 96, 52); out[m & (np.abs(r - R * .6) < .7), :3] = (90, 90, 96); out[m & (r > R - 1), :3] = (50, 34, 22); out[m & (x + y < -R * .6) & (r < R - 1), :3] = (176, 128, 74); return out

def paste(dst, spr, X, Y):
    """Cola RGBA (h,w,4) em dst (RGB ou RGBA) na posição; devolve a máscara colada em coordenadas de dst."""
    h, w = spr.shape[:2]; X, Y = int(round(X)), int(round(Y))
    y0, x0 = max(0, Y), max(0, X); y1, x1 = min(dst.shape[0], Y + h), min(dst.shape[1], X + w)
    if y1 <= y0 or x1 <= x0: return None
    s = spr[y0 - Y:y1 - Y, x0 - X:x1 - X]; m = s[..., 3] > 0
    reg = dst[y0:y1, x0:x1]; reg[m, :3] = s[m, :3]
    if dst.shape[2] == 4: reg[m, 3] = 255
    return (slice(y0, y1), slice(x0, x1), m)
