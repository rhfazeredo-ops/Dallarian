"""Plantas do dono -> grade de classes (o que é grama, trilha, lavoura, água, árvore, rocha, telhado, pedra/ruína, areia, trigo).
A planta só diz ONDE fica cada coisa; o desenho é todo refeito em pixel art pelo planta.py."""
import numpy as np
from PIL import Image
from scipy import ndimage
GRAMA, TRILHA, LAVOURA, AGUA, ARVORE, ROCHA, TELHADO, PEDRA, AREIA, TRIGO, NADA = range(11)
NOMES = ['grama', 'trilha', 'lavoura', 'agua', 'arvore', 'rocha', 'telhado', 'pedra', 'areia', 'trigo', 'nada']
CORES = np.array([(80, 150, 60), (220, 180, 120), (130, 90, 50), (40, 120, 200), (20, 70, 30), (120, 120, 130), (40, 80, 200), (220, 220, 210), (230, 210, 150), (240, 210, 60), (255, 0, 255)], np.uint8)
GW, GH = 600, 360          # grade de trabalho (1 célula = 8 unidades do jogo num mapa 4800x2880)

def moda(L, k=5, n=11):
    oh = np.stack([ndimage.uniform_filter((L == c).astype(np.float32), k) for c in range(n)]); return oh.argmax(0)

def preencher(L, ruim):
    L = L.copy(); L[ruim] = GRAMA; return L   # marca d'água fica na borda: vira grama (a borda do mapa cobre)
def _preencher_velho(L, ruim):
    """troca as células 'ruim' (marca d'água etc.) pela classe vizinha mais próxima"""
    idx = ndimage.distance_transform_edt(ruim, return_distances=False, return_indices=True); return L[tuple(idx)]

def carregar(f, girar=False, tam=(GW, GH)):
    im = Image.open(f).convert('RGB')
    if girar: im = im.rotate(90, expand=True)
    return np.array(im.resize(tam, Image.BOX)).astype(int)

def fazenda():
    a = carregar('fazenda.jpg', girar=True); r, g, b = a[..., 0], a[..., 1], a[..., 2]; s = r + g + b
    L = np.full((GH, GW), LAVOURA)
    L[(g >= r - 6) & (g > b + 30)] = GRAMA
    L[(r > 196) & (s > 500)] = TRILHA
    L = moda(L, 7)
    # marca d'água "Patreon/MezoxMaps" fica no canto inferior esquerdo do original -> depois de girar 90° vai para o canto inferior direito
    ruim = np.zeros_like(L, bool); ruim[GH - 70:, GW - 120:] = True; L = preencher(L, ruim)
    extras = {'moinho': (0.58, 0.245)}   # posição relativa (x, y) do moinho no mapa girado
    return L, extras

def encruzilhada():
    a = carregar('encruzilhada.jpg'); r, g, b = a[..., 0], a[..., 1], a[..., 2]; s = r + g + b
    L = np.full((GH, GW), GRAMA)
    L[(r > 200) & (g > 170) & (b < 150) & (r - g < 40)] = TRIGO
    L[(r > g + 18) & (g > 120) & (b < 150) & ~((r > 200) & (g > 170))] = TRILHA
    L[(s < 270) | ((g < 115) & (r < 120))] = ARVORE
    L[(np.abs(r - g) < 14) & (np.abs(g - b) < 18) & (s > 330) & (s < 600)] = ROCHA
    L = moda(L, 5)
    ruim = np.zeros_like(L, bool); ruim[GH - 30:, :170] = True; L = preencher(L, ruim)
    return L, {}

def ruinas_rio():
    a = carregar('ruinas_rio.jpg', tam=(GW, GH)); r, g, b = a[..., 0], a[..., 1], a[..., 2]; s = r + g + b
    L = np.full((GH, GW), GRAMA)
    L[(r > g - 5) & (r > 110) & (b < r)] = TRILHA
    L[(s < 210) | ((g > r + 20) & (g < 115) & (b < 95))] = ARVORE
    L[(b > r + 40) & (b > 110)] = AGUA
    L[(np.abs(r - g) < 16) & (np.abs(g - b) < 22) & (s > 200) & (s < 420)] = ROCHA
    L[(s > 540) & (np.abs(r - b) < 50)] = PEDRA
    L = moda(L, 5)
    ruim = np.zeros_like(L, bool); ruim[GH - 44:, GW - 130:] = True; L = moda(preencher(L, ruim), 5)
    return L, {}

def canion():
    a = carregar('canion.jpg'); r, g, b = a[..., 0], a[..., 1], a[..., 2]; s = r + g + b; sat = a.max(2) - a.min(2)
    L = np.full((GH, GW), GRAMA)
    L[(r > g) & (r > 160) & (sat > 50)] = AREIA
    pedra = (sat < 40) & (s > 230)
    sombra = (s < 210)
    L[pedra] = ROCHA
    L[sombra & ndimage.binary_dilation(pedra, iterations=6)] = ROCHA
    L = moda(L, 7)
    ruim = np.zeros_like(L, bool); ruim[GH - 44:, :190] = True; L = preencher(L, ruim)
    return L, {}

def aldeia():
    a = carregar('aldeia.jpg', girar=True); r, g, b = a[..., 0], a[..., 1], a[..., 2]; s = r + g + b
    L = np.full((GH, GW), GRAMA)
    L[(r > 165) & (g > 140) & (b < 120) & (r > g)] = TRILHA
    L[(g < 100) & (b < 40)] = ARVORE
    L[(b > r + 10) & (b > 80) & (g > b - 30) & (s < 400)] = TELHADO
    L[(b > r + 20) & (s >= 400) | ((g > 180) & (b > 120) & (r < 190))] = AGUA
    L[(np.abs(r - g) < 18) & (np.abs(g - b) < 22) & (s > 330)] = ROCHA
    L = moda(L, 3)
    ruim = np.zeros_like(L, bool); ruim[:40, GW - 90:] = True; ruim[GH - 50:, :50] = True; L = moda(preencher(L, ruim), 5)
    return L, {}

def elfica(tam=220):
    """Planta da vila élfica (quadrada) -> grade tam x tam: ruas de pedra creme, telhados vinho, água turquesa, árvores de outono.
    Os murinhos creme viram pedra (bloqueiam), não rua."""
    a = carregar('elfica.png', tam=(tam, tam)); r, g, b = a[..., 0], a[..., 1], a[..., 2]; s = r + g + b
    L = np.full((tam, tam), GRAMA)
    creme = (r > 200) & (g > 185) & (b > 140) & (r - b < 80)
    L[creme] = TRILHA
    L[(g > 140) & (b > 130) & (r < 140) & (g > r + 40)] = AGUA
    copa = ((r > 200) & (g > 120) & (b < 90) & (r - g < 110)) | ((r > 180) & (g < 110) & (b < 80) & (r > 190))
    L[copa & ~creme] = ARVORE
    telha = (r > 95) & (r < 190) & (g < 70) & (b < 80) & (r > 2 * g)
    tl = ndimage.binary_fill_holes(ndimage.binary_closing(telha, iterations=2))
    lab, n = ndimage.label(tl); yy, xx = np.mgrid[0:tam, 0:tam]
    for j in range(1, n + 1):   # só casas de verdade: tamanho mínimo e dentro do círculo da vila (árvore vermelha não vira casa)
        m = lab == j; cy, cx = yy[m].mean(), xx[m].mean()
        if m.sum() >= 50 and np.hypot(cy - tam / 2, cx - tam / 2) < tam * .43: L[m] = TELHADO
    agua = L == AGUA; la, na = ndimage.label(agua)
    for j in range(1, na + 1):
        m = la == j
        if m.sum() < 25: L[m] = GRAMA
    L = moda(L, 3)
    return L
PLANOS = {'fazenda': fazenda, 'encruzilhada': encruzilhada, 'ruinas_rio': ruinas_rio, 'canion': canion, 'aldeia': aldeia}
if __name__ == '__main__':
    import sys
    for k in (sys.argv[1:] or PLANOS):
        L, ex = PLANOS[k](); np.save(f'{k}.npy', L)
        Image.fromarray(CORES[L]).save(f'/tmp/c_{k}.png'); print(k, np.bincount(L.ravel(), minlength=11))

def vila_elfica(T=290, seed=3):
    """Vila élfica desenhada por regra (inspirada na planta do dono): praça redonda com fonte de cristal, anel de rua,
    6 avenidas, casas vinho em volta (retângulo ou oval) cada uma ligada à rua, palácio ao norte, lago em lua crescente,
    círculo arcano e um riacho a leste com ponte. Devolve a grade TxT e a máscara de 'dentro da vila'."""
    rng = np.random.default_rng(seed); L = np.full((T, T), GRAMA); c = T / 2
    yy, xx = np.mgrid[0:T, 0:T]; r = np.hypot(yy - c, xx - c); ang = np.arctan2(yy - c, xx - c)
    def seg(x0, y0, x1, y1, w, cls=TRILHA):
        dx, dy = x1 - x0, y1 - y0; l2 = dx * dx + dy * dy or 1
        t = np.clip(((xx - x0) * dx + (yy - y0) * dy) / l2, 0, 1); d = np.hypot(xx - x0 - t * dx, yy - y0 - t * dy); L[d <= w] = cls
    dentro = r < T * .47
    # riacho a leste
    cx_r = c + T * .36 + 6 * np.sin(yy / 14.0); L[(np.abs(xx - cx_r) < 3.2) & (yy > 8) & (yy < T - 8)] = AGUA
    # praça, anel e avenidas
    L[r < 17] = TRILHA
    L[np.abs(r - 58) < 2.6] = TRILHA
    for a in (90, 30, 150, 210, 270, 330):
        rad = np.radians(a); ext = T * .5 if a == 90 else 58
        seg(c + np.cos(rad) * 14, c + np.sin(rad) * 14, c + np.cos(rad) * ext, c + np.sin(rad) * ext, 2.4)
    seg(c + 58, c, c + T * .5, c, 2.4)                    # rua leste atravessa o riacho (vira ponte)
    seg(c - 58, c, c - T * .44, c, 2.2)                   # rua oeste
    # palácio ao norte
    L[(np.abs(xx - c) < 22) & (yy > c - 112) & (yy < c - 82)] = TELHADO; seg(c, c - 58, c, c - 82, 2.6)
    # lago em lua crescente (noroeste) e círculo arcano (nordeste)
    lx, ly = c - 82, c - 70; L[(np.hypot(xx - lx, yy - ly) < 16) & (np.hypot(xx - lx - 7, yy - ly + 5) > 12)] = AGUA
    ax, ay = c + 80, c - 72; L[np.hypot(xx - ax, yy - ay) < 11] = TRILHA; seg(ax, ay, c + 58 * np.cos(np.radians(330)), c + 58 * np.sin(np.radians(330)), 1.8)
    # casas: um anel de dentro (r 38) e um de fora (r 84), entre as avenidas
    ocup = (L != GRAMA)
    for raio, n_, base in ((38, 6, 0), (84, 10, 18)):
        for k in range(n_):
            a = np.radians(base + k * 360 / n_ + rng.uniform(-6, 6))
            hx, hy = c + np.cos(a) * raio, c + np.sin(a) * raio
            hw, hh = int(rng.integers(8, 13)), int(rng.integers(7, 11))
            m = (np.abs(xx - hx) < hw) & (np.abs(yy - hy) < hh) if k % 2 == 0 else (((xx - hx) / hw) ** 2 + ((yy - hy) / hh) ** 2 < 1)
            if (m & ocup).sum() > m.sum() * .05 or (m & (L == AGUA)).any(): continue
            L[m] = TELHADO; ocup |= ndimage.binary_dilation(m, iterations=4)
            # caminho da porta até a rua mais perto (na direção da praça)
            d = np.hypot(hx - c, hy - c); ux, uy = (c - hx) / d, (c - hy) / d; sx, sy = hx + ux * (hh + 1), hy + uy * (hh + 1)
            for t in range(1, 60):
                px_, py_ = int(sx + ux * t), int(sy + uy * t)
                if not (0 <= px_ < T and 0 <= py_ < T) or L[py_, px_] == TRILHA: break
            seg(sx, sy, sx + ux * t, sy + uy * t, 1.3)
    # canteiros de flores e arvoredo de outono dentro da vila
    for _ in range(26):
        x0, y0 = rng.integers(10, T - 10, 2)
        if dentro[y0, x0] and not ocup[y0 - 4:y0 + 5, x0 - 4:x0 + 5].any() and L[y0, x0] == GRAMA:
            L[(np.hypot(xx - x0, yy - y0) < rng.integers(3, 6)) & (L == GRAMA)] = ARVORE
    return L, dentro

def acampamento(seed=5):
    """Acampamento dos Salteadores (referência do dono: clareira de terra com fogueira no meio, barracas em roda, torres de vigia
    nos cantos, estacas pontudas e trilhas em cruz). Um acampamento grande no meio e dois postos menores; matas em volta."""
    rng = np.random.default_rng(seed)
    L = np.full((GH, GW), GRAMA)
    yy, xx = np.mgrid[0:GH, 0:GW]
    campos = [(330, 172, 64, 48, 6, True), (150, 286, 34, 26, 2, False), (505, 268, 30, 24, 2, False)]
    clar = np.zeros((GH, GW), bool)
    for cx, cy, rx, ry, *_ in campos:
        ruido = ndimage.zoom(rng.random((GH // 12 + 2, GW // 12 + 2)), 12, order=1)[:GH, :GW] * .18
        clar |= ((xx - cx) / rx) ** 2 + ((yy - cy) / ry) ** 2 <= 1 + ruido - .09
    tr = np.zeros((GH, GW), bool)
    def trilha(pts, w=5):
        for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
            n = int(max(abs(x1 - x0), abs(y1 - y0))) + 1
            for t in np.linspace(0, 1, n):
                x, y = x0 + (x1 - x0) * t, y0 + (y1 - y0) * t
                tr[max(0, int(y - w)):int(y + w + 1), max(0, int(x - w)):int(x + w + 1)] |= ((xx[max(0, int(y - w)):int(y + w + 1), max(0, int(x - w)):int(x + w + 1)] - x) ** 2 + (yy[max(0, int(y - w)):int(y + w + 1), max(0, int(x - w)):int(x + w + 1)] - y) ** 2) <= w * w
    trilha([(300, 0), (304, 40), (322, 80), (328, 124)])                     # norte -> acampamento
    trilha([(0, 180), (60, 186), (140, 176), (200, 168), (266, 172)])        # oeste -> acampamento
    trilha([(318, 220), (296, 250), (230, 270), (184, 282)])                 # acampamento -> posto do sudoeste
    trilha([(394, 178), (440, 200), (470, 236), (478, 258)])                 # acampamento -> posto do sudeste
    L[tr] = TRILHA; L[clar] = AREIA
    # matas: manchas grandes longe das clareiras e trilhas
    n = ndimage.zoom(rng.random((GH // 30 + 2, GW // 30 + 2)), 30, order=3)[:GH, :GW]
    longe = ndimage.distance_transform_edt(~(clar | tr)) > 16
    L[(n > .56) & longe] = ARVORE
    L = moda(L, 5)
    L[tr & ~clar] = TRILHA; L[clar] = AREIA
    return L, {'acampamento': campos, 'sem_esqueleto': True, 'areia_terra': True}
PLANOS['acampamento'] = acampamento
