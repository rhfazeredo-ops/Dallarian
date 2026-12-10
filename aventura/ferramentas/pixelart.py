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

# ------------------------------------------------------------------ Rakk'Gor (orcs Gor): terra, paliçada, ossos e fogo
def deserto(h, w, seed=21):
    pal = [C(170, 64, 36), C(196, 80, 44), C(214, 96, 54), C(228, 116, 66), C(240, 140, 84)]
    n = smooth_noise(h, w, 40, seed) * .6 + smooth_noise(h, w, 9, seed + 1) * .4
    idx = np.clip((n * 3.6).astype(int) + 1, 1, 4); out = np.stack(pal)[idx]
    r = np.random.default_rng(seed).random((h, w)); out[r < .02] = pal[0]; out[r > .985] = pal[4]
    rach = (smooth_noise(h, w, 12, seed + 5) > .5) & (smooth_noise(h, w, 12, seed + 6) > .5)
    out[rach & ~ndimage.binary_erosion(rach, iterations=1)] = (150, 56, 32)     # rachaduras
    return out

def chao_orc(h, w, seed=22):
    pal = [C(168, 96, 48), C(190, 114, 58), C(204, 128, 66), C(216, 142, 78)]
    n = smooth_noise(h, w, 20, seed); idx = np.clip((n * 3).astype(int) + 1, 1, 3); out = np.stack(pal)[idx]
    r = np.random.default_rng(seed).random((h, w)); out[r < .03] = pal[0]; out[r > .975] = (226, 160, 98); return out

def trilha(h, w, seed=23):
    out = np.zeros((h, w, 3), np.uint8); out[:] = (230, 168, 106)
    n = smooth_noise(h, w, 10, seed); out[n > .62] = (222, 156, 96); out[n < .3] = (236, 180, 120)
    r = np.random.default_rng(seed).random((h, w)); pd = r < .012
    for dy, dx in ((0, 0), (0, 1), (1, 0)): out[np.roll(np.roll(pd, dy, 0), dx, 1)] = (176, 120, 78)   # pedrinhas
    out[r > .992] = (248, 206, 150); return out

def tabuas(h, w, horizontal=True):
    y, x = np.mgrid[0:h, 0:w]; t = (y if horizontal else x)
    out = np.zeros((h, w, 3), np.uint8); out[:] = (150, 100, 56); out[t % 5 == 0] = (96, 62, 32); out[t % 5 == 1] = (176, 124, 72)
    pre = ((x if horizontal else y) % 13 == (t // 5 * 5) % 13) & (t % 5 == 3); out[pre] = (70, 44, 24); return out

def trecho_palicada(L, T, seed=0):
    """Paliçada de troncos vista de cima: fileira de troncos (pontas redondas) com passarela de tábuas atrás."""
    L, T = int(L), int(T); out = np.zeros((T, L, 4), np.uint8); out[..., 3] = 255
    out[..., :3] = tabuas(T, L, True)
    rng = np.random.default_rng(seed); tr = max(5, T // 3); x = np.arange(L)
    for side, ys in ((0, slice(0, tr)), (1, slice(T - tr, T))):
        blk = np.zeros((tr, L, 3), np.uint8); yy, xx = np.mgrid[0:tr, 0:L]; cx = (xx % 6) - 2.5; cy = yy - (tr - 1) / 2
        rr = np.hypot(cx / 3, cy / (tr / 2)); tone = np.where(cx + cy * .5 < -0.5, 2, np.where(cx > 1.2, 0, 1))
        P = np.stack([C(92, 56, 30), C(132, 84, 44), C(170, 116, 64)]); blk[:] = P[tone]
        blk[rr > .95] = (50, 30, 16); blk[(xx % 6) == 5] = (50, 30, 16)
        anel = (np.abs(rr - .45) < .12) & (xx % 12 < 6); blk[anel] = (110, 70, 36)
        out[ys, :, :3] = blk
    out[0, :, :3] = out[-1, :, :3] = (40, 24, 12)
    return out

def presas(img, mask, X, Y, cor=(236, 226, 196), sombra=(150, 136, 110), n=6, comp=7):
    """Presas de osso saindo dos cantos convexos do telhado (marca dos Gor)."""
    h, w = mask.shape; ys, xs = np.nonzero(mask)
    if len(ys) == 0: return
    cy, cx = ys.mean(), xs.mean(); pts = []
    for (py, pxx) in ((ys.min(), xs[ys == ys.min()].min()), (ys.min(), xs[ys == ys.min()].max()), (ys.max(), xs[ys == ys.max()].min()), (ys.max(), xs[ys == ys.max()].max())):
        pts.append((py, pxx))
    for (py, pxx) in pts[:n]:
        vy, vx = py - cy, pxx - cx; L = np.hypot(vy, vx) + 1e-6; vy, vx = vy / L, vx / L
        for k in range(comp):
            yy, xx = int(Y + py + vy * k), int(X + pxx + vx * k); t = 1 if k < comp - 2 else 0
            if 0 <= yy < img.shape[0] - 1 and 0 <= xx < img.shape[1] - 1:
                img[yy, xx, :3] = cor
                if t: img[yy + 1, xx, :3] = sombra
                if img.shape[2] == 4: img[yy, xx, 3] = 255; img[yy + 1, xx, 3] = 255 if t else img[yy + 1, xx, 3]

def rocha(R, seed=0):
    rng = np.random.default_rng(seed); s = 2 * R + 3; y, x = np.mgrid[0:s, 0:s] - R - 1
    ang = np.arctan2(y, x); rr = R * (1 + .18 * np.sin(ang * 3 + rng.uniform(0, 6)) + .1 * np.sin(ang * 5 + rng.uniform(0, 6)))
    m = np.hypot(x, y) <= rr; lit = (x * LX + y * LY) / (R + 1)
    tone = np.digitize(lit + rng.random((s, s)) * .25 - .12, [-.35, .05, .4])
    out = np.zeros((s, s, 4), np.uint8); out[..., :3] = np.stack([C(84, 76, 78), C(112, 102, 104), C(142, 132, 132), C(176, 168, 166)])[tone]
    out[..., 3] = m * 255; e = m & ~ndimage.binary_erosion(m, iterations=1); out[e, :3] = (44, 38, 40); return out

def fogueira(R):
    s = 2 * R + 3; y, x = np.mgrid[0:s, 0:s] - R - 1; r = np.hypot(x, y); out = np.zeros((s, s, 4), np.uint8)
    m = r <= R; out[m, 3] = 255; out[m, :3] = (90, 84, 84)
    pedras = m & (r > R - 4) & ((np.arctan2(y, x) * R / 4).astype(int) % 2 == 0); out[pedras, :3] = (130, 122, 120)
    brasa = r <= R - 4; out[brasa, :3] = (60, 30, 20)
    rng = np.random.default_rng(R); f = r <= (R - 5) * .9
    out[f, :3] = (230, 90, 30); out[f & (r < R * .45), :3] = (250, 170, 50); out[f & (r < R * .2), :3] = (255, 236, 150)
    out[f & (rng.random((s, s)) < .12), :3] = (255, 210, 90)
    out[m & (np.abs(r - R) < .8), :3] = (40, 34, 34); return out

def menir(R):
    s = 2 * R + 3; out = np.zeros((s, s + 2, 4), np.uint8); y, x = np.mgrid[0:s, 0:s + 2]
    m = ((x - R - 1) / (R * .7)) ** 2 + ((y - R - 1) / R) ** 2 <= 1; out[m, 3] = 255; out[m, :3] = (120, 116, 122)
    out[m & (x < R), :3] = (150, 146, 152); out[m & (y > R * 1.4), :3] = (96, 92, 98)
    e = m & ~ndimage.binary_erosion(m, iterations=1); out[e, :3] = (48, 44, 50); return out

def arena(R):
    """Arena do clã: piso de pedra em anéis, desenho vermelho, fogueira no centro."""
    s = 2 * R + 3; y, x = np.mgrid[0:s, 0:s] - R - 1; r = np.hypot(x, y); ang = np.arctan2(y, x)
    out = np.zeros((s, s, 4), np.uint8); m = r <= R; out[m, 3] = 255
    out[m, :3] = (112, 100, 96)
    blocos = ((r // 7).astype(int) + ((ang + np.pi) / (2 * np.pi) * (r / 3.5)).astype(int)) % 2 == 0; out[m & blocos, :3] = (126, 114, 108)
    out[m & ((r % 7) < 1), :3] = (76, 66, 64)
    tri = m & (r > R * .35) & (r < R * .8) & (np.abs(((ang + np.pi) / (2 * np.pi) * 8) % 1 - .5) < (1 - (r - R * .35) / (R * .45)) * .35); out[tri, :3] = (150, 40, 38)
    out[m & (np.abs(r - R * .85) < 1.5), :3] = (150, 40, 38)
    out[m & (r > R - 5), :3] = (92, 84, 82); out[m & (r > R - 1), :3] = (40, 34, 34)
    fo = fogueira(int(R * .18)); c = R + 1 - fo.shape[0] // 2; mm = fo[..., 3] > 0; out[c:c + fo.shape[0], c:c + fo.shape[1]][mm] = fo[mm]
    return out

def espinho(n=7, cor=(236, 226, 196)):
    out = np.zeros((n, n, 4), np.uint8)
    for k in range(n):
        w = max(0, (n - k) // 3); out[k, n // 2 - w:n // 2 + w + 1, :3] = cor; out[k, n // 2 - w:n // 2 + w + 1, 3] = 255
        out[k, n // 2 + w, :3] = (150, 136, 110)
    return out

def palha(mask, seed=0):
    """Telhado de palha (sapê): volume arredondado com luz de cima-esquerda, fios de palha descendo pela água,
    cumeeira de palha amarrada e beiral grosso e desfiado. Formato livre (retângulo, L...)."""
    h, w = mask.shape; rng = np.random.default_rng(seed + 9)
    pal = np.array([(84, 56, 24), (126, 88, 38), (166, 122, 54), (204, 160, 78), (234, 198, 110)])
    d = ndimage.distance_transform_edt(np.pad(mask, 1))[1:-1, 1:-1]
    gy, gx = np.gradient(ndimage.gaussian_filter(d, 1.2)); nrm = np.hypot(gx, gy) + 1e-6; nx, ny = -gx / nrm, -gy / nrm
    lit = nx * LX + ny * LY
    alt = np.minimum(d / 6, 1)                                           # beirada mais baixa = mais escura
    v = lit * .8 + alt * .5
    r = rng.random((h, w)).astype(np.float32); vert = np.abs(ny) >= np.abs(nx)
    f = np.where(vert, ndimage.gaussian_filter(r, (3.5, .5)), ndimage.gaussian_filter(r, (.5, 3.5))); f = (f - f.mean()) / (f.std() + 1e-6)
    v = v + f * .3
    tone = np.clip(np.digitize(v, [-.35, .05, .4, .75]), 0, 4)
    out = np.zeros((h, w, 4), np.uint8); out[..., :3] = pal[tone]; out[..., 3] = mask * 255
    # cumeeira/espigões: onde as águas se encontram, palha mais escura amarrada
    face = np.where(np.abs(nx) > np.abs(ny), np.where(nx > 0, 1, 2), np.where(ny > 0, 3, 4)); face[~mask] = 0
    med = np.zeros_like(mask); med[:, 1:] |= (face[:, 1:] != face[:, :-1]); med[1:] |= (face[1:] != face[:-1]); med &= mask & (d >= 3)
    med = ndimage.binary_dilation(med, iterations=1) & mask & (d >= 2)
    out[med, :3] = (112, 78, 32); y, x = np.mgrid[0:h, 0:w]; out[med & ((x + y) % 4 == 0), :3] = (70, 46, 20)
    # beiral grosso e desfiado + contorno
    e = mask & ~ndimage.binary_erosion(mask, iterations=2); out[e, :3] = np.where((r[e] > .5)[:, None], (140, 98, 42), (118, 80, 34))
    e1 = mask & ~ndimage.binary_erosion(mask, iterations=1); out[e1, :3] = (54, 34, 14)
    fr = ndimage.binary_dilation(mask, iterations=1) & ~mask & (rng.random((h, w)) < .3); out[fr, :3] = (90, 60, 24); out[fr, 3] = 255
    return out

def grama2(h, w, pal=None, seed=1):
    """Grama de tileset caprichado: manchas grandes em 3 tons com borda pontilhada (dither), tufos desenhados
    (folhinhas em V com luz e sombra), trevos e brilhos raros — sem chuvisco de pixel solto."""
    pal = pal or [C(52, 104, 44), C(66, 126, 52), C(84, 148, 62), C(104, 168, 74), C(134, 192, 90)]
    P = np.stack(pal); rng = np.random.default_rng(seed)
    n = smooth_noise(h, w, 46, seed) * .62 + smooth_noise(h, w, 14, seed + 1) * .38
    r_ = np.argsort(np.argsort(n.ravel())).reshape(h, w) / (h * w)   # equaliza: as 3 cores aparecem por igual
    y, x = np.mgrid[0:h, 0:w]; chk = ((x + y) % 2 == 0)
    lim = np.array([.2, .62])                            # pouco tom escuro, muito tom médio, manchas claras
    idx = 1 + (r_ > lim[0]).astype(int) + (r_ > lim[1]).astype(int)
    perto = (np.abs(r_ - lim[0]) < .018) | (np.abs(r_ - lim[1]) < .018)
    idx = np.where(perto & chk, idx - (r_ > lim[0]) * 0, idx)
    idx = np.where(perto & chk & (np.abs(r_ - lim[0]) < .018), 1, idx)
    idx = np.where(perto & chk & (np.abs(r_ - lim[1]) < .018), 3, idx)   # borda das manchas em xadrez (dither)
    out = P[idx]
    # tufos: folhinhas em V (3 px de altura) com ponta clara e base escura
    t = rng.random((h, w))
    tuf = (t < .007) & (idx >= 2)
    moita = (t > .4) & (t < .4012)                       # moitinhas: 3 tufos juntos
    tuf |= moita | np.roll(moita, 3, 1) | np.roll(np.roll(moita, 2, 0), 1, 1)
    for dy, dx, k in ((0, 0, 0), (-1, -1, 1), (-1, 1, 1), (-2, -1, 3), (-2, 1, 3), (-1, 0, 1), (-3, 0, 4)):
        m = np.roll(np.roll(tuf, dy, 0), dx, 1); out[m] = P[k]
    tuf2 = (t > .9955) & (idx <= 2)                      # tufos escuros nas partes mais fundas
    for dy, dx, k in ((0, 0, 0), (-1, -1, 0), (-1, 1, 0), (-2, 0, 2)):
        m = np.roll(np.roll(tuf2, dy, 0), dx, 1); out[m] = P[k]
    # trevinhos e brilho
    tr = (t > .9935) & (t < .9942)
    for dy, dx in ((0, 0), (0, 1), (1, 0), (1, 1)): out[np.roll(np.roll(tr, dy, 0), dx, 1)] = P[3]
    out[(t > .9990)] = P[4]
    return out

def trilha2(h, w, seed=23, base=(206, 156, 98)):
    """Terra batida de tileset: 3 tons em manchas com borda pontilhada, pedrinhas com luz e sombra, rachadinhas."""
    b = np.array(base); P = np.stack([b - 26, b - 12, b, b + 14]).clip(0, 255).astype(np.uint8)
    n = smooth_noise(h, w, 22, seed) * .7 + smooth_noise(h, w, 7, seed + 1) * .3
    r_ = np.argsort(np.argsort(n.ravel())).reshape(h, w) / (h * w)
    y, x = np.mgrid[0:h, 0:w]; chk = (x + y) % 2 == 0
    idx = 1 + (r_ > .3).astype(int) + (r_ > .8).astype(int)
    idx = np.where(chk & (np.abs(r_ - .3) < .02), 1, idx); idx = np.where(chk & (np.abs(r_ - .8) < .02), 3, idx)
    out = P[idx]
    t = np.random.default_rng(seed).random((h, w))
    pd = t < .004                                         # pedrinha 2x2: luz em cima-esquerda, sombra embaixo
    for dy, dx, c in ((0, 0, (236, 220, 196)), (0, 1, (190, 172, 150)), (1, 0, (170, 150, 128)), (1, 1, (130, 110, 90)), (2, 1, tuple(P[0]))):
        out[np.roll(np.roll(pd, dy, 0), dx, 1)] = c
    rach = (t > .9975)                                    # rachadinha
    for dx in range(3): out[np.roll(rach, dx, 1) & (np.roll(rach, dx, 1))] = P[0]
    return out

# ================================================================== tileset caprichado v2 (dez/2026)
# Regra: poucos tons por material, transições com pontilhado ordenado (Bayer) só na borda das manchas,
# detalhes desenhados (não chuvisco), luz de cima-esquerda.
_B4 = np.array([[0, 8, 2, 10], [12, 4, 14, 6], [3, 11, 1, 9], [15, 7, 13, 5]], np.float32) / 16 - .47
def bayer(h, w):
    return np.tile(_B4, (h // 4 + 1, w // 4 + 1))[:h, :w]
def quant(v, n, amp=.45):
    """v em 0..1 -> índice 0..n-1, com pontilhado só perto das fronteiras."""
    h, w = v.shape; return np.clip(np.floor(v * n + bayer(h, w) * amp), 0, n - 1).astype(int)
def eq(n):
    h, w = n.shape; return (np.argsort(np.argsort(n.ravel())).reshape(h, w) / (h * w)).astype(np.float32)
def carimbo(out, m, pts):
    """desenha um carimbo de pixels (dy, dx, cor) em cada ponto da máscara m"""
    for dy, dx, c in pts: out[np.roll(np.roll(m, dy, 0), dx, 1)] = c

def agua2(mask, pal=None, seed=5):
    pal = pal or [C(24, 88, 128), C(34, 118, 156), C(50, 150, 176), C(150, 222, 226)]
    P = np.stack(pal).astype(int); h, w = mask.shape
    d = ndimage.distance_transform_edt(mask)
    fundo = np.clip(d / 16, 0, 1) * .75 + smooth_noise(h, w, 30, seed) * .25     # mais fundo = mais escuro
    idx = 2 - quant(fundo, 3, .6)                                                 # 2 raso, 1 médio, 0 fundo
    meio = np.clip((P[0] + P[1]) // 2, 0, 255)
    T = np.stack([meio, P[1], P[2]]).astype(np.uint8); out = T[idx]
    t = np.random.default_rng(seed).random((h, w))
    # ondinhas: tracinho claro de 4 px com 1 px de sombra embaixo (arco ︶)
    on = (t < .0025) & (d > 4)
    carimbo(out, on, [(0, 0, P[3]), (0, 1, P[3]), (0, 2, P[3]), (-1, -1, P[2]), (-1, 3, P[2]), (1, 0, P[1]), (1, 1, P[1]), (1, 2, P[1])])
    on2 = (t > .9965) & (d > 3)
    carimbo(out, on2, [(0, 0, P[2]), (0, 1, P[2]), (-1, 2, P[2])])
    out[(t > .99955) & (d > 6)] = (255, 255, 255)                                  # brilho
    out[~mask] = 0
    return out

def areia2(h, w, seed=6, base=(222, 192, 134)):
    b = np.array(base); P = np.stack([b - 34, b - 16, b, b + 14]).clip(0, 255).astype(np.uint8)
    n = smooth_noise(h, w, 40, seed) * .7 + smooth_noise(h, w, 12, seed + 1) * .3
    v2 = np.interp(eq(n), [0, .25, .85, 1], [0, 1 / 3, 2 / 3, 1]); out = P[quant(v2, 3, .5) + 1]
    y, x = np.mgrid[0:h, 0:w]
    ond = smooth_noise(h, w, 60, seed + 3) * 12
    lin = ((y + 3 * np.sin(x / 9 + ond) + ond).astype(int) % 11)                  # ondulações de vento
    mk = smooth_noise(h, w, 50, seed + 4) > .45
    out[(lin == 0) & mk] = P[0]; out[(lin == 1) & mk] = P[3]
    t = np.random.default_rng(seed).random((h, w))
    carimbo(out, t < .0012, [(0, 0, (250, 238, 220)), (0, 1, (230, 200, 190)), (1, 0, (200, 160, 150))])  # conchinha
    carimbo(out, t > .998, [(0, 0, (150, 136, 120)), (0, 1, (186, 172, 152)), (1, 1, (120, 104, 88))])     # pedrinha
    return out

def neve2(h, w, pal, seed=1):
    P = np.stack(pal)
    n = smooth_noise(h, w, 70, seed) * .65 + smooth_noise(h, w, 22, seed + 1) * .35
    gy, gx = np.gradient(ndimage.gaussian_filter(n, 2) * 60)
    lit = -(gx * LX + gy * LY)                                                   # montinhos de neve com luz e sombra
    v = np.clip(.55 + lit * .9 + (n - .5) * .3, 0, 1)
    out = P[quant(v, 4, .55) + 1]
    t = np.random.default_rng(seed + 2).random((h, w))
    out[t > .9985] = (255, 255, 255)                                             # cristais brilhando
    carimbo(out, (t > .9975) & (t < .9985) & (v > .5), [(0, 0, (255, 255, 255)), (-1, 0, P[4]), (1, 0, P[4]), (0, -1, P[4]), (0, 1, P[4])])
    cap = (t < .0009)                                                            # capim seco saindo da neve
    carimbo(out, cap, [(0, 0, (96, 92, 70)), (-1, -1, (120, 112, 80)), (-1, 1, (120, 112, 80)), (-2, 1, (150, 140, 100)), (1, 0, P[1])])
    return out

def trigo2(h, w, seed=8):
    """trigal visto de cima: tufos de espigas inclinadas pelo vento, faixas de luz que o vento faz, sem linhas retas"""
    P = np.array([(118, 80, 18), (164, 120, 30), (200, 156, 46), (228, 190, 74), (250, 226, 132)], np.uint8)
    n = smooth_noise(h, w, 38, seed) * .75 + smooth_noise(h, w, 12, seed + 1) * .25
    out = P[quant(eq(n), 2, .6) + 1]
    t = np.random.default_rng(seed).random((h, w))
    som = (t < .05); carimbo(out, som, [(0, 0, P[0]), (1, 1, P[0])])               # fundo entre os pés
    esp = (t > .93)                                                               # espiga inclinada: ponta, grãos, haste
    carimbo(out, esp, [(2, 2, P[1]), (1, 1, P[2]), (0, 0, P[3]), (-1, 0, P[3]), (-1, -1, P[4])])
    esp2 = (t > .88) & (t < .91)
    carimbo(out, esp2, [(1, 1, P[1]), (0, 0, P[2]), (-1, -1, P[3])])
    return out

def terra2(h, w, seed=7, base=(146, 108, 70)):
    return trilha2(h, w, seed, base)

def sulcos(h, w, seed=40, vertical=False, base=(146, 108, 70)):
    """terra arada: leiras com luz em cima e sombra embaixo, torrões"""
    out = terra2(h, w, seed, base); y, x = np.mgrid[0:h, 0:w]; t = (x if vertical else y)
    b = np.array(base); ph = t % 8
    out[ph == 0] = np.clip(b + 30, 0, 255); out[ph == 1] = np.clip(b + 14, 0, 255)
    out[ph == 5] = np.clip(b - 30, 0, 255); out[ph >= 6] = np.clip(b - 46, 0, 255)
    r = np.random.default_rng(seed).random((h, w)); tor = (r < .01) & (ph >= 2) & (ph <= 4)
    carimbo(out, tor, [(0, 0, np.clip(b + 26, 0, 255)), (0, 1, b), (1, 0, np.clip(b - 24, 0, 255)), (1, 1, np.clip(b - 36, 0, 255))])
    return out

def horta2(h, w, seed=9):
    """canteiros: leiras de terra com pés de verdura (folhas com luz/sombra) e, às vezes, couve, cenoura ou abóbora"""
    out = sulcos(h, w, seed, False); y, x = np.mgrid[0:h, 0:w]
    rng = np.random.default_rng(seed); r = rng.random((h, w))
    G = [(34, 84, 34), (52, 116, 44), (82, 150, 58), (130, 190, 84)]
    pe = (y % 8 == 3) & ((x + (y // 8) * 3) % 7 == 0)
    tipo = rng.integers(0, 4, ((h // 8 + 2), (w // 7 + 2)))[y // 8, x // 7]
    folha = pe & (tipo < 2)            # pé de alface: losango
    carimbo(out, folha, [(dy, dx, G[0]) for dy, dx in ((-2, 0), (2, 0), (0, -3), (0, 3), (1, -2), (1, 2), (-1, -2), (-1, 2))] +
            [(dy, dx, G[1]) for dy, dx in ((-1, -1), (-1, 0), (-1, 1), (0, -2), (0, -1), (0, 1), (0, 2), (1, -1), (1, 0), (1, 1))] +
            [(-1, -1, G[3]), (0, -1, G[2]), (-1, 0, G[2]), (0, 0, G[1])])
    cen = pe & (tipo == 2)             # cenoura: rama em leque e pontinha laranja
    carimbo(out, cen, [(-2, -1, G[2]), (-2, 1, G[2]), (-1, 0, G[1]), (-2, 0, G[3]), (0, 0, (230, 120, 30)), (0, 1, (190, 86, 20))])
    abo = pe & (tipo == 3)             # abóbora com folha
    carimbo(out, abo, [(dy, dx, (220, 120, 30)) for dy in (-1, 0, 1) for dx in (-1, 0, 1)] + [(-1, -1, (250, 170, 70)), (1, 1, (160, 76, 18)), (1, 0, (180, 90, 20)),
            (-2, 0, (90, 70, 30)), (-2, 2, G[1]), (-2, 3, G[2]), (-1, 3, G[1])])
    return out

def lajotas2(h, w, a=10, b=7, cor=(200, 192, 176), mortar=(150, 140, 124), seed=4, musgo=None):
    """lajes com chanfro (luz em cima/esquerda, sombra embaixo/direita), tom por laje, lascas e rachaduras"""
    y, x = np.mgrid[0:h, 0:w]; row = y // b; off = (row % 2) * (a // 2); col = (x + off) // a
    rng = np.random.default_rng(seed); v = rng.integers(-14, 12, (h // b + 2, w // a + 3))
    t = v[row, col][..., None]; c = np.array(cor)
    out = np.clip(c[None, None] + t, 0, 255).astype(np.int32)
    lx, ly = (x + off) % a, y % b
    out[(lx == 1) | (ly == 1)] += 18
    out[(lx == a - 1) | (ly == b - 1)] -= 22
    m = (lx == 0) | (ly == 0)
    out = np.clip(out, 0, 255).astype(np.uint8); out[m] = mortar
    r = rng.random((h, w))
    rach = (v[row, col] > 10) & (rng.random(v.shape)[row, col] < .35) & (np.abs(lx - 1 - ly * (a - 2) / b) < .5) & (lx > 1) & ~m                 # rachadura diagonal em algumas lajes
    out[rach] = np.clip(np.array(mortar) + 10, 0, 255)
    lasca = (r < .004) & ~m; out[lasca] = np.clip(c - 34, 0, 255)
    if musgo is not None:
        mm = m & (smooth_noise(h, w, 14, seed + 2) > .66) & (r < .6); out[mm] = musgo
        mm2 = ndimage.binary_dilation(mm) & ~m & (r < .25); out[mm2] = np.clip(np.array(musgo) + 20, 0, 255)
    return out

def pedras2(mask, pal, mortar, hi, sp=5, seed=3):
    """calçamento: pedras de formato irregular com tom próprio, luz em cima-esquerda, sombra embaixo-direita e rejunte"""
    h, w = mask.shape; rng = np.random.default_rng(seed)
    gy, gx = np.mgrid[0:h + sp:sp, 0:w + sp:sp]; pts = np.stack([gy.ravel() + rng.uniform(-sp * .4, sp * .4, gy.size), gx.ravel() + rng.uniform(-sp * .4, sp * .4, gx.size)], 1)
    ys, xs = np.nonzero(mask)
    out = np.zeros((h, w, 3), np.uint8)
    if not len(ys): return out
    _, lab = cKDTree(pts).query(np.stack([ys, xs], 1))
    L = -np.ones((h, w), np.int64); L[ys, xs] = lab
    base = np.stack(pal).astype(int)[rng.integers(0, len(pal), len(pts))] + rng.integers(-8, 8, (len(pts), 1))
    out[ys, xs] = np.clip(base[lab], 0, 255)
    edge = np.zeros((h, w), bool)
    edge[:, :-1] |= (L[:, :-1] != L[:, 1:]); edge[:-1] |= (L[:-1] != L[1:]); edge &= mask
    o = out.astype(np.int32)
    luz = mask & ~edge & (np.roll(edge, 1, 0) | np.roll(edge, 1, 1))
    luz2 = mask & ~edge & ~luz & (np.roll(edge, 2, 0)) & (sp >= 8)
    somb = mask & ~edge & (np.roll(edge, -1, 0) | np.roll(edge, -1, 1))
    o[luz] = np.array(hi); o[luz2] += 10; o[somb] -= 26
    if sp >= 8:
        somb2 = mask & ~edge & ~somb & np.roll(edge, -2, 0); o[somb2] -= 12
    out = np.clip(o, 0, 255).astype(np.uint8); out[edge] = mortar
    r = rng.random((h, w)); pint = mask & ~edge & ~luz & ~somb & (r < .006); out[pint] = np.clip(base[L[pint]] - 20, 0, 255)
    return out

def cinza2(h, w, seed=0):
    P = np.array([(64, 54, 54), (76, 64, 62), (88, 76, 72), (102, 90, 84)], np.uint8)
    n = smooth_noise(h, w, 26, seed) * .7 + smooth_noise(h, w, 8, seed + 1) * .3
    out = P[quant(eq(n), 4, .5)]
    t = np.random.default_rng(seed).random((h, w))
    carimbo(out, t < .0015, [(0, 0, (255, 150, 50)), (0, 1, (190, 70, 26)), (1, 0, (140, 50, 22))])     # brasinha
    carimbo(out, t > .997, [(0, 0, (130, 118, 112)), (0, 1, (100, 90, 86)), (1, 1, (52, 44, 44))])       # pedrinha
    return out

# os nomes antigos passam a usar o tileset v2 (cidades, vilas e mapas usam tudo daqui)
grama, agua, areia, terra, trigo, horta, lajotas = grama2, agua2, areia2, terra2, trigo2, horta2, lajotas2
def pedras(mask, pal, mortar, hi, sp=5, seed=3, ret=False): return pedras2(mask, pal, mortar, hi, sp, seed)

# natureza desenhada pelo dono (árvores e pedras vistas de cima) no lugar das feitas por código
import natureza as _nat
copa_codigo, rocha_codigo = copa, rocha
copa, rocha = _nat.copa, _nat.rocha
