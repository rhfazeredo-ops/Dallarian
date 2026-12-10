"""Plantas geradas (grade 600x360 de classes) para os mapas novos sem planta do dono: rio, lago, matas, clareiras,
penhascos, lavouras e trilhas ligando as saídas pelo meio. Mesmo formato do classes.py."""
import math, numpy as np
from scipy import ndimage
from classes import GRAMA, TRILHA, LAVOURA, AGUA, ARVORE, ROCHA, AREIA, TRIGO, PEDRA, GW, GH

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

def gerar(tipo, exits, seed, protege=()):
    rng = np.random.default_rng(seed); L = np.full((GH, GW), GRAMA)
    lados = [e['side'] for e in exits]
    centro = (GW // 2 + int(rng.integers(-60, 60)), GH // 2 + int(rng.integers(-40, 40)))
    if tipo == 'lago':          # lago grande no meio com prainhas, matas em volta e uma ilha
        n = ruido(seed, 40); yy, xx = np.mgrid[0:GH, 0:GW]
        e = ((xx - GW * .55) / 150) ** 2 + ((yy - GH * .52) / 95) ** 2 + (n - .5) * .9
        L[e < 1] = AGUA; L[(e >= 1) & (e < 1.25)] = AREIA
        L[((xx - GW * .58) / 30) ** 2 + ((yy - GH * .5) / 21) ** 2 < 1] = GRAMA
        ilha = (int(GW * .58), int(GH * .5))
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
    elif tipo == 'campo':       # pradaria: campos abertos, bosquetes, um lago e algumas lavouras
        L[(ruido(seed, 34) > .7)] = ARVORE
        yy, xx = np.mgrid[0:GH, 0:GW]; L[(((xx - GW * .7) / 60) ** 2 + ((yy - GH * .3) / 40) ** 2 + (ruido(seed + 3, 20) - .5) * .6) < 1] = AGUA
        L[(ruido(seed + 2, 26) > .74) & (L == GRAMA)] = LAVOURA
    elif tipo == 'savana':      # capim seco, árvores esparsas, pedras e um bebedouro
        L[(ruido(seed, 20) > .82)] = ARVORE
        L[(ruido(seed + 1, 30) > .8) & (L == GRAMA)] = ROCHA
        L[(ruido(seed + 2, 40) > .66) & (L == GRAMA)] = AREIA
        yy, xx = np.mgrid[0:GH, 0:GW]; L[(((xx - GW * .35) / 45) ** 2 + ((yy - GH * .7) / 30) ** 2 + (ruido(seed + 3, 16) - .5) * .5) < 1] = AGUA
    elif tipo == 'desfiladeiro':  # chão de areia entre paredões de rocha
        L[:] = AREIA; L[(ruido(seed, 36) > .58)] = ROCHA
        L[(ruido(seed + 1, 20) > .76) & (L == AREIA)] = GRAMA
        pts = curva((0, GH * .5), (GW, GH * .45), seed, 40); linha(L, pts, 30, AREIA)
        pts = curva((GW * .5, 0), (GW * .5, GH), seed + 1, 40); linha(L, pts, 30, AREIA)
    elif tipo == 'ruinas':      # campo com muros quebrados de pedra, colunas e mato
        L[(ruido(seed, 26) > .66)] = ARVORE
        for k in range(14):
            x0, y0 = int(rng.integers(40, GW - 120)), int(rng.integers(40, GH - 100)); w_, h_ = int(rng.integers(40, 110)), int(rng.integers(30, 80))
            L[y0:y0 + h_, x0:x0 + w_][np.isin(L[y0:y0 + h_, x0:x0 + w_], [ARVORE])] = GRAMA
            for (a, b, c, d) in ((y0, y0 + 4, x0, x0 + w_), (y0 + h_ - 4, y0 + h_, x0, x0 + w_), (y0, y0 + h_, x0, x0 + 4), (y0, y0 + h_, x0 + w_ - 4, x0 + w_)):
                L[a:b, c:d] = PEDRA
            # buracos nos muros (portas e partes caídas)
            for _ in range(4):
                gx, gy = int(rng.integers(x0, x0 + w_)), int(rng.integers(y0, y0 + h_)); L[max(0, gy - 8):gy + 8, max(0, gx - 8):gx + 8][L[max(0, gy - 8):gy + 8, max(0, gx - 8):gx + 8] == PEDRA] = GRAMA
        L[(ruido(seed + 1, 30) > .8) & (L == GRAMA)] = ROCHA
    elif tipo == 'outono':      # bosque dourado: matas de outono com clareiras e um riacho
        L[(ruido(seed, 26) > .5)] = ARVORE
        pts = curva((GW * .15, 0), (GW * .85, GH), seed, 70); linha(L, pts, 6, AGUA); linha(L, pts, 12, GRAMA, lambda L: L == ARVORE)
    elif tipo == 'praia':       # mar no lado sem saída (de preferência leste/sul), areia larga, coqueiros e pedras
        yy, xx = np.mgrid[0:GH, 0:GW]; mar = next(l for l in ('E', 'S', 'N', 'W') if l not in lados)
        prof = {'E': xx, 'W': GW - 1 - xx, 'S': (yy * GW / GH), 'N': ((GH - 1 - yy) * GW / GH)}[mar]
        costa = GW * .66 + (ruido(seed, 40) - .5) * 120
        L[prof > costa] = AGUA; L[(prof > costa - 70) & (prof <= costa)] = AREIA
        L[(ruido(seed + 1, 22) > .7) & (L == GRAMA)] = ARVORE
        L[(ruido(seed + 2, 18) > .84) & (L == AREIA)] = ROCHA
    agua_antes = (L == AGUA).copy()
    # centro de encontro das trilhas fora da água
    if agua_antes[centro[1], centro[0]]:
        ys, xs = np.nonzero(~ndimage.binary_dilation(agua_antes, iterations=20)); d = (xs - GW / 2) ** 2 + (ys - GH / 2) ** 2; j = d.argmin(); centro = (int(xs[j]), int(ys[j]))
    # clareira em volta de NPCs, chefes e pontos importantes (protege = [(x, y) na grade])
    if protege:
        yy, xx = np.mgrid[0:GH, 0:GW]
        for px_, py_ in protege:
            m = (xx - px_) ** 2 + (yy - py_) ** 2 < 16 ** 2; L[m & np.isin(L, [ARVORE, ROCHA, AGUA])] = GRAMA
    # trilhas: cada saída até o centro (curvas suaves)
    for i, e in enumerate(exits):
        linha(L, curva(MID[e['side']], centro, seed + 10 + i, 26), 5 if tipo not in ('canion',) else 6, TRILHA,
              (lambda L: L != AGUA) if tipo in ('praia',) else None)
    if tipo == 'lago':    # ponte de tábuas da trilha mais perto até a ilha
        yy, xx = np.mgrid[0:GH, 0:GW]; tri = (L == TRILHA) & ~agua_antes & (np.hypot(xx - ilha[0], yy - ilha[1]) > 40)
        ys, xs = np.nonzero(tri); j = np.argmin(np.hypot(xs - ilha[0], ys - ilha[1])); linha(L, [(xs[j], ys[j]), ilha], 4, TRILHA)
    if len(exits) == 1:   # mapa de ponta: uma trilha em volta para explorar
        a = curva(centro, (GW * .8 if centro[0] < GW / 2 else GW * .2, GH * .3), seed + 30, 30); linha(L, a, 4, TRILHA)
    # clareira no centro
    yy, xx = np.mgrid[0:GH, 0:GW]; L[((xx - centro[0]) ** 2 + (yy - centro[1]) ** 2 < 30 ** 2) & np.isin(L, [ARVORE, ROCHA])] = GRAMA
    return L, {'agua': agua_antes}
