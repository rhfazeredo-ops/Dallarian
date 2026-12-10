"""Plantas geradas (grade 600x360 de classes) para os mapas novos sem planta do dono: rio, lago, matas, clareiras,
penhascos, lavouras e trilhas ligando as saídas pelo meio. Mesmo formato do classes.py."""
import math, numpy as np
from scipy import ndimage
from classes import GRAMA, TRILHA, LAVOURA, AGUA, ARVORE, ROCHA, AREIA, TRIGO, GW, GH

def ruido(seed, esc):
    r = np.random.default_rng(seed).random((GH // esc + 3, GW // esc + 3)).astype(np.float32)
    z = ndimage.zoom(r, esc, order=3)[:GH, :GW]; z -= z.min(); return z / (z.max() + 1e-6)

def linha(L, pts, larg, cls, so_em=None):
    yy, xx = np.mgrid[0:GH, 0:GW]
    for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
        dx, dy = x1 - x0, y1 - y0; l2 = dx * dx + dy * dy or 1
        t = np.clip(((xx - x0) * dx + (yy - y0) * dy) / l2, 0, 1); d = np.hypot(xx - x0 - t * dx, yy - y0 - t * dy)
        m = d <= larg
        if so_em is not None: m &= so_em(L)
        L[m] = cls

def curva(a, b, seed, amp=40, n=8):
    """curva suave de a até b: poucos desvios sorteados, interpolados e suavizados"""
    rng = np.random.default_rng(seed); (x0, y0), (x1, y1) = a, b; nx, ny = -(y1 - y0), x1 - x0; l = math.hypot(nx, ny) or 1; nx, ny = nx / l, ny / l
    k = 4; ctrl = np.r_[0, rng.normal(0, amp * .7, k - 1), 0]
    t = np.linspace(0, 1, 60); off = np.interp(t, np.linspace(0, 1, k + 1), ctrl)
    off = ndimage.uniform_filter1d(off, 15, mode='nearest') * np.sin(np.pi * t) ** .5
    return [(x0 + (x1 - x0) * ti + nx * o, y0 + (y1 - y0) * ti + ny * o) for ti, o in zip(t, off)]

MID = {'W': (0, GH // 2), 'E': (GW - 1, GH // 2), 'N': (GW // 2, 0), 'S': (GW // 2, GH - 1)}

def gerar(tipo, exits, seed):
    rng = np.random.default_rng(seed); L = np.full((GH, GW), GRAMA)
    centro = (GW // 2 + int(rng.integers(-60, 60)), GH // 2 + int(rng.integers(-40, 40)))
    if tipo == 'lago':          # lago grande no meio com prainhas, matas em volta e uma ilha
        n = ruido(seed, 40); yy, xx = np.mgrid[0:GH, 0:GW]
        e = ((xx - GW * .55) / 150) ** 2 + ((yy - GH * .52) / 95) ** 2 + (n - .5) * .9
        L[e < 1] = AGUA; L[(e >= 1) & (e < 1.25)] = AREIA
        L[((xx - GW * .58) / 26) ** 2 + ((yy - GH * .5) / 18) ** 2 < 1] = GRAMA
        L[(ruido(seed + 1, 30) > .62) & (L == GRAMA)] = ARVORE
        L[(ruido(seed + 2, 24) > .78) & (L == GRAMA)] = LAVOURA
    elif tipo == 'charco':      # muitas poças, mata baixa e ilhas de lama
        L[(ruido(seed, 22) > .7)] = AGUA
        L[(ruido(seed + 1, 18) > .64) & (L == GRAMA)] = ARVORE
        L[(ruido(seed + 2, 30) > .7) & (L == GRAMA)] = AREIA
    elif tipo == 'neve':        # penhascos de gelo, lago congelado e pinheiros
        L[(ruido(seed, 34) > .64)] = ROCHA
        L[(ruido(seed + 1, 26) > .7) & (L == GRAMA)] = ARVORE
        yy, xx = np.mgrid[0:GH, 0:GW]; L[(((xx - GW * .3) / 70) ** 2 + ((yy - GH * .62) / 44) ** 2 + (ruido(seed + 3, 20) - .5) * .6) < 1] = AGUA
    elif tipo == 'cervos':      # floresta fechada com clareiras e um riacho cortando
        L[(ruido(seed, 26) > .42)] = ARVORE
        pts = curva((0, GH * .25), (GW, GH * .8), seed, 30); linha(L, pts, 7, AGUA)
        linha(L, pts, 14, GRAMA, lambda L: L == ARVORE)
    elif tipo == 'sombrio':     # mata escura densa, pedras e poças escuras
        L[(ruido(seed, 22) > .4)] = ARVORE
        L[(ruido(seed + 1, 30) > .76)] = ROCHA
        L[(ruido(seed + 2, 20) > .82) & (L == GRAMA)] = AGUA
    elif tipo == 'cinza':       # rios de lava, rochas de obsidiana e chão de cinza
        pts = curva((GW * .2, 0), (GW * .75, GH), seed, 40); linha(L, pts, 9, AGUA)
        L[(ruido(seed, 26) > .66) & (L == GRAMA)] = ROCHA
        L[(ruido(seed + 1, 16) > .86) & (L == GRAMA)] = AGUA
        L[(ruido(seed + 2, 30) > .6) & (L == GRAMA)] = AREIA
    elif tipo == 'praia':       # mar no leste, areia larga, coqueiros e pedras
        yy, xx = np.mgrid[0:GH, 0:GW]; costa = GW * .66 + (ruido(seed, 40) - .5) * 120
        L[xx > costa] = AGUA; L[(xx > costa - 70) & (xx <= costa)] = AREIA
        L[(ruido(seed + 1, 22) > .7) & (L == GRAMA)] = ARVORE
        L[(ruido(seed + 2, 18) > .84) & (L == AREIA)] = ROCHA
    agua_antes = (L == AGUA).copy()
    # centro de encontro das trilhas fora da água
    if agua_antes[centro[1], centro[0]]:
        ys, xs = np.nonzero(~ndimage.binary_dilation(agua_antes, iterations=20)); d = (xs - GW / 2) ** 2 + (ys - GH / 2) ** 2; j = d.argmin(); centro = (int(xs[j]), int(ys[j]))
    # trilhas: cada saída até o centro (curvas suaves)
    for i, e in enumerate(exits):
        linha(L, curva(MID[e['side']], centro, seed + 10 + i, 26), 5 if tipo not in ('canion',) else 6, TRILHA,
              (lambda L: L != AGUA) if tipo in ('praia',) else None)
    if len(exits) == 1:   # mapa de ponta: uma trilha em volta para explorar
        a = curva(centro, (GW * .8 if centro[0] < GW / 2 else GW * .2, GH * .3), seed + 30, 30); linha(L, a, 4, TRILHA)
    # clareira no centro
    yy, xx = np.mgrid[0:GH, 0:GW]; L[((xx - centro[0]) ** 2 + (yy - centro[1]) ** 2 < 30 ** 2) & np.isin(L, [ARVORE, ROCHA])] = GRAMA
    return L, {'agua': agua_antes}
