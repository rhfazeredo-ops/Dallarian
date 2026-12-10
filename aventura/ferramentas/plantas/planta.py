"""Desenha um mapa selvagem (ou a aldeia) em pixel art a partir de uma grade de classes (classes.py ou gerar.py).
Resolução nativa = metade do mapa (1 pixel = 2 unidades do jogo), ampliada 2x sem suavizar, como as cidades.
Saída: px/world/<rid>.png, <rid>_top.png (copas e telhados por cima do herói) e o dicionário da região
(cols das árvores, máscara de colisão em células de 16, camada de cima, máscara de água para a animação, lugares livres)."""
import sys, math, random, base64
import numpy as np
from PIL import Image
from scipy import ndimage
sys.path.insert(0, '../city')
import pixelart as px
from classes import GRAMA, TRILHA, LAVOURA, AGUA, ARVORE, ROCHA, TELHADO, PEDRA, AREIA, TRIGO, NADA
C = px.C
W, H = 4800, 2880; NW, NH = W // 2, H // 2; CELL = 16; GAP = 110

BIOMAS = {
    'campo': dict(grama=[C(56, 108, 44), C(70, 130, 52), C(88, 150, 62), C(108, 170, 74), C(140, 194, 92)],
                  copas=[[C(26, 62, 30), C(40, 92, 40), C(62, 124, 50), C(94, 156, 64), C(146, 196, 92)],
                         [C(30, 66, 28), C(48, 98, 36), C(76, 132, 46), C(112, 164, 62), C(164, 204, 96)],
                         [C(36, 58, 30), C(56, 84, 40), C(84, 116, 52), C(120, 150, 70), C(170, 190, 104)]],
                  borda='arvore', agua=None, flores=[(236, 96, 140), (250, 216, 84), (244, 244, 236), (170, 116, 224)]),
    'floresta': dict(grama=[C(40, 80, 38), C(50, 98, 44), C(62, 116, 50), C(78, 134, 58), C(104, 158, 72)],
                     copas=[[C(20, 50, 28), C(30, 76, 36), C(48, 104, 44), C(76, 136, 56), C(126, 180, 82)],
                            [C(22, 56, 24), C(36, 84, 30), C(58, 114, 40), C(92, 148, 54), C(144, 190, 86)],
                            [C(30, 48, 26), C(46, 72, 36), C(70, 102, 46), C(104, 136, 62), C(150, 176, 92)]],
                     borda='arvore', agua=None, flores=[(244, 244, 236), (250, 216, 84), (200, 110, 230)]),
    'sombrio': dict(grama=[C(30, 40, 40), C(38, 52, 48), C(46, 62, 54), C(58, 74, 62), C(76, 92, 76)],
                    copas=[[C(22, 20, 36), C(36, 32, 58), C(56, 48, 84), C(84, 72, 116), C(126, 108, 160)],
                           [C(16, 30, 34), C(26, 46, 50), C(40, 66, 68), C(62, 94, 92), C(100, 132, 124)]],
                    borda='arvore', agua=[C(16, 40, 56), C(22, 58, 76), C(34, 80, 96), C(110, 170, 180)], flores=[(150, 240, 220), (190, 140, 255)]),
    'charco': dict(grama=[C(48, 62, 40), C(58, 76, 46), C(70, 88, 52), C(84, 100, 58), C(104, 116, 70)],
                   copas=[[C(30, 44, 28), C(46, 62, 36), C(66, 84, 46), C(94, 110, 62), C(132, 144, 86)],
                          [C(36, 40, 24), C(54, 58, 32), C(78, 82, 44), C(108, 108, 60), C(146, 140, 84)]],
                   borda='arvore', agua=[C(30, 56, 44), C(42, 74, 56), C(56, 92, 66), C(130, 170, 120)], flores=[(170, 230, 120), (240, 236, 200)]),
    'neve': dict(grama=[C(186, 198, 214), C(204, 214, 228), C(218, 226, 238), C(232, 238, 246), C(248, 250, 255)],
                 copas=[[C(20, 44, 50), C(30, 64, 66), C(46, 90, 84), C(150, 186, 196), C(240, 246, 252)],
                        [C(24, 50, 44), C(36, 72, 58), C(56, 98, 74), C(170, 200, 206), C(248, 250, 255)]],
                 borda='rocha', rocha=[C(80, 98, 124), C(118, 140, 166), C(160, 182, 204), C(206, 222, 238)],
                 agua=[C(120, 160, 196), C(150, 190, 218), C(178, 212, 232), C(236, 246, 252)], flores=[(150, 200, 240)], trilha=(176, 186, 204)),
    'cinza': dict(grama=[C(40, 34, 36), C(54, 44, 44), C(70, 56, 52), C(88, 70, 62), C(110, 88, 74)],
                  copas=[[C(30, 22, 20), C(48, 34, 30), C(70, 50, 42), C(96, 70, 56), C(130, 96, 72)]],
                  borda='rocha', rocha=[C(24, 18, 28), C(46, 36, 56), C(72, 58, 84), C(108, 90, 122)],
                  agua=[C(150, 30, 16), C(210, 70, 20), C(246, 140, 30), C(255, 230, 120)], flores=[(255, 140, 40)], trilha=(104, 86, 78)),
    'savana': dict(grama=[C(120, 100, 46), C(146, 124, 56), C(172, 148, 68), C(196, 170, 84), C(220, 196, 110)],
                   copas=[[C(40, 60, 26), C(62, 86, 34), C(90, 114, 44), C(124, 142, 60), C(170, 180, 90)]],
                   borda='arvore', agua=[C(40, 96, 120), C(56, 124, 146), C(80, 152, 166), C(180, 222, 226)], flores=[(240, 200, 80), (230, 120, 60)]),
    'seco': dict(grama=[C(110, 104, 52), C(134, 124, 62), C(156, 142, 74), C(178, 162, 90), C(204, 186, 112)],
                 copas=[[C(44, 58, 30), C(66, 82, 38), C(94, 108, 50), C(128, 136, 66), C(170, 172, 96)]],
                 borda='rocha', rocha=[C(90, 52, 40), C(132, 80, 56), C(170, 112, 76), C(206, 150, 106)], flores=[(240, 200, 80)]),
    'outono': dict(grama=[C(70, 112, 44), C(86, 132, 50), C(104, 150, 58), C(126, 168, 70), C(160, 192, 90)],
                   copas=[[C(120, 56, 14), C(176, 92, 20), C(220, 140, 36), C(244, 186, 64), C(255, 226, 120)],
                          [C(110, 30, 18), C(160, 46, 26), C(206, 72, 36), C(236, 112, 52), C(250, 168, 90)],
                          [C(120, 80, 10), C(180, 130, 20), C(226, 180, 40), C(248, 214, 80), C(255, 240, 150)],
                          [C(34, 62, 30), C(52, 92, 40), C(80, 124, 52), C(116, 156, 70), C(160, 194, 96)]],
                   borda='arvore', fundo=(40, 58, 28), agua=[C(16, 110, 120), C(24, 146, 152), C(50, 184, 180), C(180, 240, 230)],
                   flores=[(236, 96, 160), (250, 216, 84), (200, 100, 230), (255, 255, 240)]),
    'praia': dict(grama=[C(70, 128, 58), C(86, 146, 64), C(104, 164, 74), C(124, 180, 86), C(150, 200, 100)],
                  copas=[[C(30, 80, 34), C(46, 110, 42), C(70, 144, 52), C(104, 176, 66), C(160, 214, 100)]],
                  borda='rocha', agua=[C(20, 84, 130), C(30, 118, 166), C(50, 156, 190), C(170, 232, 236)], flores=[(250, 216, 84), (244, 120, 120)]),
    'canion': dict(grama=[C(60, 112, 46), C(76, 134, 54), C(94, 154, 64), C(116, 172, 76), C(148, 194, 92)],
                   copas=[[C(24, 64, 32), C(38, 94, 40), C(60, 126, 50), C(92, 158, 64), C(140, 198, 92)]],
                   borda='rocha', rocha=[C(70, 68, 72), C(104, 100, 104), C(140, 136, 136), C(184, 178, 172)], flores=[(250, 216, 84), (244, 244, 236)]),
}
ROCHA_PAD = [C(62, 58, 60), C(96, 90, 92), C(130, 124, 122), C(170, 164, 158)]

def ampliar(L):
    """grade 600x360 -> nativa 2400x1440 com bordas arredondadas (borra cada classe e escolhe a maior)"""
    k = NW // L.shape[1]; best = np.zeros((NH, NW), np.float32); out = np.zeros((NH, NW), np.uint8)
    for c in np.unique(L):
        p = ndimage.zoom(ndimage.uniform_filter((L == c).astype(np.float32), 3), k, order=1)[:NH, :NW]
        p = ndimage.uniform_filter(p, 5); m = p > best; best[m] = p[m]; out[m] = c
    return out

def caminho_reto(N, a, b, larg, cls=TRILHA, seed=0):
    """trilha levemente torta de a até b (nativo)"""
    rng = np.random.default_rng(seed); (x0, y0), (x1, y1) = a, b; L = max(1, int(math.hypot(x1 - x0, y1 - y0)))
    off = 0; yy, xx = np.mgrid[-larg:larg + 1, -larg:larg + 1]; disco = xx * xx + yy * yy <= larg * larg
    nx_, ny_ = -(y1 - y0) / L, (x1 - x0) / L
    for i in range(0, L + 1, 2):
        t = i / L; off = off * .97 + rng.normal(0, .9); off = max(-30, min(30, off)) * (1 - abs(2 * t - 1) ** 6)
        x = int(x0 + (x1 - x0) * t + nx_ * off); y = int(y0 + (y1 - y0) * t + ny_ * off)
        ys, xs = np.nonzero(disco); ys = ys + y - larg; xs = xs + x - larg; ok = (ys >= 0) & (ys < N.shape[0]) & (xs >= 0) & (xs < N.shape[1])
        N[ys[ok], xs[ok]] = cls

def render(rid, L, bioma, exits, extras=None, aldeia=False, seed=1):
    extras = {} if extras is None else extras; B = BIOMAS[bioma]; px._nat.BIOMA = bioma; rnd = random.Random(seed); rng = np.random.default_rng(seed)
    N = ampliar(L)
    # limpeza da planta: poças e manchas de terra soltas viram grama, trilha com borda lisa
    def tira_pequenos(cls, minimo, para=GRAMA):
        lab_, n_ = ndimage.label(N == cls)
        if n_:
            tam_ = ndimage.sum(np.ones_like(lab_), lab_, range(1, n_ + 1)); N[np.isin(lab_, 1 + np.nonzero(tam_ < minimo)[0])] = para
    t_ = N == TRILHA
    if t_.sum() > 4000 and 'agua' not in extras and not extras.get('sem_esqueleto'):
        # estradas da planta refeitas com largura constante: esqueleto da trilha, sem pontas curtas, redesenhado liso
        from skimage.morphology import skeletonize
        elfo_ = extras.get('estilo') == 'elfo'
        base_ = ndimage.binary_opening(t_, iterations=2 if elfo_ else 6 if aldeia else 2)
        lb_, nb_ = ndimage.label(~base_); tb_ = ndimage.sum(np.ones_like(lb_), lb_, range(1, nb_ + 1))
        base_ |= np.isin(lb_, 1 + np.nonzero(tb_ < (2500 if elfo_ else 40000))[0])   # tapa buracos: mancha vira uma estrada só, sem teia
        sk = skeletonize(base_)
        for _ in range(8 if elfo_ else 70 if aldeia else 30):   # corta pontinhas (galhos curtos do esqueleto)
            viz = ndimage.convolve(sk.astype(np.uint8), np.ones((3, 3), np.uint8), mode='constant') - sk
            sk &= ~((viz <= 1) & sk & ~ndimage.binary_dilation(np.pad(np.zeros((NH - 2, NW - 2), bool), 1, constant_values=True), iterations=40))
        larg = 9 if extras.get('estilo') == 'elfo' else 12 if aldeia else 11
        t2 = ndimage.distance_transform_edt(~sk) <= larg
        t2 = ndimage.binary_closing(t2, iterations=3)
        N[t_ & ~t2] = GRAMA; N[t2 & np.isin(N, [GRAMA, LAVOURA, TRIGO, ARVORE])] = TRILHA
        tira_pequenos(TRILHA, 15000)   # pedaço solto de estrada que não leva a lugar nenhum
        if aldeia:   # praça no meio das casas
            ys_, xs_ = np.nonzero(N == TELHADO)
            if len(ys_):
                cy_, cx_ = int(np.median(ys_)), int(np.median(xs_)); yy_, xx_ = np.mgrid[0:NH, 0:NW]
                pr = (xx_ - cx_) ** 2 / 1.4 + (yy_ - cy_) ** 2 < 75 ** 2; N[pr & (N == GRAMA)] = TRILHA
    else:
        t2 = ndimage.binary_closing(ndimage.binary_opening(t_, iterations=4), iterations=4)
        N[t_ & ~t2] = GRAMA; N[t2 & (N == GRAMA)] = TRILHA
    tira_pequenos(TRILHA, 2500); tira_pequenos(AGUA, 4000 if aldeia else 600)
    agua_limpa = N == AGUA
    if 'moinho' in extras:   # as pás desenhadas na planta não são trilha: vira grama em volta do moinho
        fx, fy = extras['moinho']; yy, xx = np.mgrid[0:NH, 0:NW]; perto = (xx - fx * NW) ** 2 + (yy - fy * NH) ** 2 < 120 ** 2
        N[perto & (N != ARVORE)] = GRAMA
    # lavouras grandes são cortadas em talhões com faixas de grama (como na planta)
    lab0, n0 = ndimage.label(np.isin(N, [LAVOURA, TRIGO]))
    for j, sl in enumerate(ndimage.find_objects(lab0)):
        m = lab0[sl] == j + 1
        if m.sum() < 60000: continue
        h_, w_ = m.shape; cut = np.zeros_like(m)
        for x in range(int(rng.integers(260, 380)), w_, int(rng.integers(300, 440))): cut[:, max(0, x - 4):x + 4] = True
        for y in range(int(rng.integers(200, 300)), h_, int(rng.integers(240, 340))): cut[max(0, y - 4):y + 4, :] = True
        reg = N[sl]; reg[m & cut] = GRAMA
    # ---------- borda fechada com vãos nas saídas e trilha de cada saída até a trilha mais próxima
    bw = 34; ring = np.zeros((NH, NW), bool); ring[:bw] = ring[-bw:] = True; ring[:, :bw] = ring[:, -bw:] = True
    G = GAP // 2 + 6; mids = {'W': (0, NH // 2), 'E': (NW - 1, NH // 2), 'N': (NW // 2, 0), 'S': (NW // 2, NH - 1)}
    vao = np.zeros_like(ring)
    for e in exits:
        x, y = mids[e['side']]
        if e['side'] in 'WE': vao[NH // 2 - G:NH // 2 + G, max(0, x - 120):x + 120] = True
        else: vao[max(0, y - 120):y + 120, NW // 2 - G:NW // 2 + G] = True
    N[ring & ~vao] = ARVORE if B['borda'] == 'arvore' else ROCHA
    labT, nT = ndimage.label(np.isin(N, [TRILHA, AREIA]) if extras.get('areia_terra') else N == TRILHA)
    if nT:
        tam = ndimage.sum(np.ones_like(labT), labT, range(1, nT + 1)); principal = labT == (1 + int(np.argmax(tam)))
        if principal.sum() < 3000: principal = np.isin(N, [TRILHA, AREIA])
    else: principal = np.isin(N, [TRILHA, AREIA])
    andavel = principal
    for i, e in enumerate(exits):
        x, y = mids[e['side']]
        alvo = andavel.copy(); alvo[:120, :] = alvo[-120:, :] = False; alvo[:, :120] = alvo[:, -120:] = False
        if alvo.any():
            ys, xs = np.nonzero(alvo); d = (xs - x) ** 2 + (ys - y) ** 2; j = d.argmin(); tx, ty = xs[j], ys[j]
        else: tx, ty = NW // 2, NH // 2
        caminho_reto(N, (x, y), (tx, ty), 13, TRILHA, seed + i)
    # trilha que cruza a água vira ponte (fica marcada para desenhar tábuas)
    agua0 = (ampliar(extras['agua'].astype(np.uint8) * AGUA) == AGUA) if 'agua' in extras else (ampliar(L) == AGUA)
    agua0 &= agua_limpa | np.isin(N, [TRILHA, AREIA])   # poça removida na limpeza não volta
    ponte = agua0 & np.isin(N, [TRILHA, AREIA])
    N[agua0 & ~ponte & (N != ARVORE) & (N != ROCHA)] = AGUA
    # ---------- chão
    img = px.neve2(NH, NW, B['grama'], seed) if bioma == 'neve' else px.grama2(NH, NW, B['grama'], seed)
    def put(m, tex): img[m] = tex[m]
    tri = (N == TRILHA) | ponte
    trc = px.trilha2(NH, NW, seed + 3, B.get('trilha', (206, 156, 98)))
    put(N == AREIA, px.trilha2(NH, NW, seed + 11, (196, 146, 92)) if extras.get('areia_terra') else trc if bioma == 'neve' else px.cinza2(NH, NW, seed) if bioma == 'cinza' else px.areia(NH, NW, seed + 4))
    lab, nl = ndimage.label(N == LAVOURA); texs = [px.horta2(NH, NW, seed), px.sulcos(NH, NW, seed + 1), px.trigo2(NH, NW, seed), px.sulcos(NH, NW, seed + 2, True), canteiro_flor(NH, NW)]
    for j in range(1, nl + 1):
        m = lab == j; put(m, texs[(j * 7 + seed) % len(texs)])
    if nl: px.borda(img, N == LAVOURA, 1, (110, 76, 44), (70, 48, 28))
    put(N == TRIGO, px.trigo2(NH, NW, seed + 1))
    put(tri, trc)
    if 'pavimento' in extras:   # ruas da vila élfica: pedra creme com rejunte e meio-fio
        pav = tri & (ampliar(extras['pavimento'].astype(np.uint8) * TRILHA) == TRILHA)
        rua = px.pedras(pav, [C(232, 220, 190), C(240, 230, 204), C(224, 210, 178), C(246, 238, 216)], (176, 156, 118), (252, 246, 230), sp=6, seed=seed)
        img[pav] = rua[pav]; px.borda(img, pav, 2, (236, 224, 196), (120, 104, 80))
    borda_tri = tri & ~ndimage.binary_erosion(tri, iterations=1); img[borda_tri] = np.clip(img[borda_tri].astype(int) - 26, 0, 255)
    # água: margem de areia/pedrinha, contorno escuro e o desenho da água
    ag = (N == AGUA)
    if ag.any():
        pal = B.get('agua') or None; img[ag] = px.agua(ag, pal, seed + 5)[ag]
        marg = ndimage.binary_dilation(ag, iterations=3) & ~ag & ~ponte
        img[marg] = (px.areia2(NH, NW, seed + 8, (204, 180, 128))[marg] if bioma not in ('cinza', 'neve') else (60, 40, 36) if bioma == 'cinza' else px.neve2(NH, NW, B['grama'], seed + 3)[marg])
        img[ndimage.binary_dilation(ag, iterations=1) & ~ag & ~ponte] = (60, 50, 40) if bioma != 'cinza' else (30, 16, 12)
    # ponte de tábuas
    if ponte.any():
        lp, npn = ndimage.label(ndimage.binary_dilation(ponte, iterations=3))
        for j, sl in enumerate(ndimage.find_objects(lp)):
            m = lp[sl] == j + 1; h_, w_ = m.shape; tb = px.tabuas(h_, w_, horizontal=h_ > w_)
            reg = img[sl]; reg[m] = tb[m]; e = m & ~ndimage.binary_erosion(m, iterations=1); reg[e] = (60, 38, 20)
        N[ndimage.binary_dilation(ponte, iterations=3) & (N == AGUA)] = TRILHA; ponte = ndimage.binary_dilation(ponte, iterations=3)
    # rochas / penhascos: textura de pedra, contorno, luz em cima e sombra projetada embaixo
    ro = (N == ROCHA)
    if ro.any():   # penhasco: topo de pedras grandes, face vertical virada para o sul, sombra no chão
        rp = B.get('rocha') or ROCHA_PAD
        sh = np.roll(ro, 12, 0) & ~ro; img[sh] = (img[sh] * .6).astype(np.uint8)
        face = ro & ~np.roll(ro, -10, 0)
        topo_m = ro & ~face
        tex = px.pedras(topo_m, [rp[2], rp[3], rp[2]], tuple(int(v) for v in rp[1]), tuple(min(255, int(v) + 24) for v in rp[3]), sp=15, seed=seed + 6)
        img[topo_m] = tex[topo_m]
        yy, xx = np.nonzero(face); fc = np.where(((xx // 3 + yy // 7) % 3 == 0)[:, None], np.array(rp[0]), np.array(rp[1])); img[yy, xx] = fc
        borda_topo = topo_m & ~np.roll(topo_m, 2, 0); img[borda_topo] = np.clip(np.array(rp[3]).astype(int) + 30, 0, 255)
        e = ro & ~ndimage.binary_erosion(ro, iterations=1); img[e] = (24, 20, 24)
        img[face & ~np.roll(face, -1, 0)] = (24, 20, 24)
        mus = topo_m & (px.smooth_noise(NH, NW, 22, seed + 7) > .68) & ndimage.binary_erosion(topo_m, iterations=4)
        img[mus] = B['grama'][2] if bioma != 'cinza' else (70, 34, 22)
        tuf = mus & (rng.random((NH, NW)) < .08); img[tuf] = B['grama'][4] if bioma != 'cinza' else (110, 50, 30)
    # pedra trabalhada (muros de ruína)
    pe = (N == PEDRA)
    if pe.any():
        t = px.lajotas2(NH, NW, 8, 5, (186, 180, 168), (120, 112, 100), seed, musgo=None if bioma in ('cinza', 'neve') else tuple(int(v) for v in B['grama'][1])); img[pe] = t[pe]
        e = pe & ~ndimage.binary_erosion(pe, iterations=1); img[e] = (50, 44, 40)
    chao_caprichado(img, N, tri, ag, ponte, B, bioma, rng)
    top = np.zeros((NH, NW, 4), np.uint8)
    cols, bloq = [], (ag & ~ponte) | ro | pe
    # ---------- aldeia: casas pelo formato dos telhados da planta (aumentadas), com sombra
    casas = []
    if aldeia:
        tel = ndimage.binary_dilation(N == TELHADO, iterations=2); lab, nl = ndimage.label(tel)
        telpal = [C(18, 54, 70), C(28, 82, 100), C(42, 112, 130), C(74, 150, 166)]
        usado = np.zeros((NH, NW), bool)
        proib = ndimage.binary_dilation(tri | ponte, iterations=7) | ndimage.binary_dilation(ag, iterations=8)
        for j, sl in enumerate(ndimage.find_objects(lab)):
            m0 = lab[sl] == j + 1
            if m0.sum() < 60: continue
            h0, w0 = m0.shape
            if extras.get('estilo') == 'elfo':   # casa élfica: retângulo ou oval limpo no tamanho da planta
                hh, ww = m0.shape
                if m0.sum() < 200: continue
                if m0.mean() >= .84: m = np.ones((hh, ww), bool)
                else:
                    yy_, xx_ = np.mgrid[0:hh, 0:ww]; m = ((yy_ - (hh - 1) / 2) / (hh / 2)) ** 2 + ((xx_ - (ww - 1) / 2) / (ww / 2)) ** 2 <= 1
            else:
                hh, ww = int(max(34, h0 * 1.7)), int(max(40, w0 * 1.7))   # casa retangular ~1,7x a da planta
                m = np.ones((hh, ww), bool)
                if hh > 60 and ww > 60 and j % 2: m[: hh // 2, ww // 2:] = False                      # algumas em L
            cy, cx = (sl[0].start + sl[0].stop) / 2, (sl[1].start + sl[1].stop) / 2
            # NUNCA casa em cima de estrada, ponte ou água: procura a posição livre mais perto; se não houver, encolhe a casa
            def cabe(m_, Y_, X_):
                if Y_ < 40 or X_ < 40 or Y_ + m_.shape[0] > NH - 40 or X_ + m_.shape[1] > NW - 40: return False
                return not (proib[Y_:Y_ + m_.shape[0], X_:X_ + m_.shape[1]] & m_).any()
            achou = None
            for esc in (1, .85, .72, .6):
                m2 = m if esc == 1 else ndimage.zoom(m.astype(np.uint8), esc, order=0).astype(bool)
                if m2.shape[0] < 24 or m2.shape[1] < 28: break
                Y0, X0 = int(cy - m2.shape[0] / 2), int(cx - m2.shape[1] / 2)
                for r_ in range(0, 90, 3):
                    for dy_, dx_ in ([(0, 0)] if r_ == 0 else [(a_, b_) for a_ in range(-r_, r_ + 1, 3) for b_ in (-r_, r_)] + [(a_, b_) for b_ in range(-r_ + 3, r_, 3) for a_ in (-r_, r_)]):
                        if cabe(m2, Y0 + dy_, X0 + dx_): achou = (m2, Y0 + dy_, X0 + dx_); break
                    if achou: break
                if achou: break
            if not achou: continue
            m, Y, X = achou
            if extras.get('estilo') == 'elfo':
                spr = px.telhado(m, [C(70, 12, 22), C(112, 22, 34), C(156, 34, 44), C(204, 64, 64)], [C(222, 172, 52), C(255, 226, 120)], (40, 8, 14), seed=j, chamine=False, curvo=m.mean() < .9)
                if m.sum() > 900:   # gema verde no meio do telhado
                    gy_, gx_ = [int(v) for v in ndimage.center_of_mass(m)]
                    for dy_ in range(-3, 4):
                        for dx_ in range(-3 + abs(dy_), 4 - abs(dy_)):
                            if 0 <= gy_ + dy_ < m.shape[0] and 0 <= gx_ + dx_ < m.shape[1]: spr[gy_ + dy_, gx_ + dx_, :3] = (40, 200, 110) if dx_ + dy_ < 0 else (20, 130, 70)
            else:
                spr = px.palha(m, seed=j)   # vila de interior: telhado de palha
            px.sombra(img, X, Y, spr[..., 3] > 0, .38, 6, 9); px.paste(img, spr, X, Y); px.paste(top, spr, X, Y)
            core = np.zeros((NH, NW), bool); core[Y:Y + m.shape[0], X:X + m.shape[1]] = ndimage.binary_erosion(m, iterations=5); bloq |= core
            usado[max(0, Y - 6):Y + m.shape[0] + 6, max(0, X - 6):X + m.shape[1] + 6] = True; proib |= usado
            casas.append((int((X + m.shape[1] / 2) * 2), int((Y + m.shape[0]) * 2 + 18)))
        tel = usado
        # quintal: horta ou cerquinha e barris/caixotes ao lado de cada casa; feira e poço perto do centro
        for k_, (hx, hy) in enumerate(casas):
            x, y = hx // 2, hy // 2
            if k_ % 3 == 0:
                gw_, gh_ = 34, 22; gx_, gy_ = x + 30, y - 6
                if 0 < gx_ < NW - gw_ and 0 < gy_ < NH - gh_ and not usado[gy_:gy_ + gh_, gx_:gx_ + gw_].any() and not proib[gy_:gy_ + gh_, gx_:gx_ + gw_].any():
                    t = px.horta2(gh_, gw_); img[gy_:gy_ + gh_, gx_:gx_ + gw_] = t
                    img[gy_, gx_:gx_ + gw_] = img[gy_ + gh_ - 1, gx_:gx_ + gw_] = (120, 80, 44); img[gy_:gy_ + gh_, gx_] = img[gy_:gy_ + gh_, gx_ + gw_ - 1] = (120, 80, 44)
                    usado[gy_:gy_ + gh_, gx_:gx_ + gw_] = True
            for q in range(2):
                spr = px.barril(5) if q == 0 else px.caixote(10); bx_, by_ = x - 30 + q * 13, y - 4
                if 0 < bx_ < NW - 12 and 0 < by_ < NH - 12 and not usado[by_:by_ + 11, bx_:bx_ + 11].any() and not tri[by_ - 3:by_ + 14, bx_ - 3:bx_ + 14].any():
                    px.sombra(img, bx_, by_, spr[..., 3] > 0, .3, 2, 3); px.paste(img, spr, bx_, by_); cols.append([bx_ * 2 + 10, by_ * 2 + 10, 10])
        if casas:
            cx_ = int(np.median([c[0] for c in casas]) // 2); cy_ = int(np.median([c[1] for c in casas]) // 2)
            for k_ in range(4):
                for t_ in range(800):
                    bx_, by_ = cx_ + int(rng.integers(-160, 160)), cy_ + int(rng.integers(-100, 100))
                    if not tri[by_ - 4:by_ + 26, bx_ - 4:bx_ + 34].any() and tri[by_ + 26:by_ + 40, bx_:bx_ + 30].any() and not usado[by_ - 6:by_ + 28, bx_ - 6:bx_ + 36].any(): break
                else: continue
                spr = px.barraca(30, 22, [(196, 52, 52), (60, 120, 196), (226, 170, 40), (70, 150, 80)][k_])
                px.sombra(img, bx_, by_, spr[..., 3] > 0, .32, 3, 5); px.paste(img, spr, bx_, by_); px.paste(top, spr, bx_, by_)
                usado[by_ - 4:by_ + 26, bx_ - 4:bx_ + 34] = True; bloq[by_ + 4:by_ + 18, bx_ + 4:bx_ + 26] = True
            if 'fonte' in extras: wx_, wy_ = extras['fonte']
            for t_ in range(0 if 'fonte' in extras else 3000):
                wx_, wy_ = cx_ + int(rng.integers(-200, 200)), cy_ + int(rng.integers(-140, 140))
                if not tri[wy_ - 18:wy_ + 18, wx_ - 18:wx_ + 18].any() and tri[wy_ - 34:wy_ + 34, wx_ - 34:wx_ + 34].any() and not usado[wy_ - 20:wy_ + 20, wx_ - 20:wx_ + 20].any(): break
            Rf = 26 if 'fonte' in extras else 12
            spr = px.fonte(Rf); px.sombra(img, wx_ - Rf - 1, wy_ - Rf - 1, spr[..., 3] > 0, .3, 3, 4); px.paste(img, spr, wx_ - Rf - 1, wy_ - Rf - 1)
            if 'fonte' in extras:   # cristal verde no meio da fonte élfica
                for dy_ in range(-7, 5):
                    hw = max(0, 3 - abs(dy_ + 1) // 2); img[wy_ + dy_, wx_ - hw:wx_ + hw + 1] = (60, 220, 150) if dy_ < -1 else (30, 150, 100)
            bloq[wy_ - Rf + 2:wy_ + Rf - 2, wx_ - Rf + 2:wx_ + Rf - 2] = True; extras['poco'] = (wx_ * 2, wy_ * 2)
        N[tel] = GRAMA
    # ---------- acampamento de salteadores: fogueira, barracas em roda, torres de vigia, estacas, caixotes e barris
    if 'acampamento' in extras:
        proib_c = ndimage.binary_dilation(tri | ponte, iterations=6) | ndimage.binary_dilation(ag, iterations=6)
        ocup = np.zeros((NH, NW), bool)
        def livre_em(X, Y, h_, w_, folga=2):
            if X < 30 or Y < 30 or X + w_ > NW - 30 or Y + h_ > NH - 30: return False
            return not (proib_c[Y:Y + h_, X:X + w_].any() or ocup[max(0, Y - folga):Y + h_ + folga, max(0, X - folga):X + w_ + folga].any())
        def poe(spr, X, Y, cima=True, nucleo=3, sombra_=.34):
            X, Y = int(X), int(Y); h_, w_ = spr.shape[:2]
            px.sombra(img, X, Y, spr[..., 3] > 0, sombra_, 4, 6); px.paste(img, spr, X, Y)
            if cima: px.paste(top, spr, X, Y)
            mm = np.zeros((NH, NW), bool); mm[Y:Y + h_, X:X + w_] = spr[..., 3] > 0
            ocup[Y:Y + h_, X:X + w_] |= spr[..., 3] > 0; bloq[:] |= ndimage.binary_erosion(mm, iterations=nucleo) if nucleo else mm
        LONA = [[C(96, 56, 28), C(150, 98, 52), C(196, 140, 80)], [C(110, 70, 36), C(170, 116, 64), C(214, 164, 100)], [C(84, 60, 40), C(132, 100, 70), C(180, 146, 104)]]
        def barraca_c(R, k):
            spr = px.conico(R, LONA[k % 3], [C(70, 44, 24), C(110, 74, 40)], (40, 24, 12), anel=None, raios=6)
            rr = np.random.default_rng(k)
            for _ in range(4):   # remendos
                py_, px_ = rr.integers(R // 2, R + R // 2, 2); a_ = spr[py_:py_ + 6, px_:px_ + 7]
                mk_ = a_[..., 3] > 0; a_[mk_, :3] = np.clip(a_[mk_, :3].astype(int) + rr.integers(-30, 30), 0, 255)
                a_[0, :, :3][mk_[0]] = (60, 38, 20); a_[:, 0, :3][mk_[:, 0]] = (60, 38, 20)
            return spr
        def torre(S=38):
            o = np.zeros((S, S, 4), np.uint8); o[..., 3] = 255; o[..., :3] = px.tabuas(S, S, True)
            o[S // 3:2 * S // 3, S // 3:2 * S // 3, :3] = (30, 22, 14)                     # alçapão
            for t in range(4):   # moldura de troncos
                o[t, :, :3] = o[-1 - t, :, :3] = o[:, t, :3] = o[:, -1 - t, :3] = (120, 78, 40) if t in (1, 2) else (50, 30, 14)
            for (a_, b_) in ((0, 0), (0, S - 8), (S - 8, 0), (S - 8, S - 8)):           # postes
                o[a_:a_ + 8, b_:b_ + 8, :3] = (90, 56, 28); o[a_ + 1:a_ + 4, b_ + 1:b_ + 4, :3] = (150, 104, 58)
                o[a_, b_:b_ + 8, :3] = o[a_ + 7, b_:b_ + 8, :3] = o[a_:a_ + 8, b_, :3] = o[a_:a_ + 8, b_ + 7, :3] = (40, 24, 12)
            return o
        def estacas(n, vertical=False):
            L_ = n * 7 + 1; o = np.zeros((9, L_, 4), np.uint8); o[3:6, :, 3] = 255; o[3:6, :, :3] = (70, 44, 22)   # corda amarrando
            for i in range(n):
                x0 = i * 7; yy_, xx_ = np.mgrid[0:9, 0:8]; r_ = np.hypot(xx_ - 3.5, yy_ - 4); m_ = r_ <= 3.8
                reg = o[:, x0:x0 + 8]; reg[m_, 3] = 255; reg[m_, :3] = (132, 86, 46)
                reg[m_ & (xx_ + yy_ < 7), :3] = (178, 124, 70); reg[m_ & (r_ < 1.3), :3] = (220, 176, 120)   # ponta afiada clara
                reg[m_ & (r_ > 3.0), :3] = (46, 28, 14)
            return np.rot90(o).copy() if vertical else o
        camps = extras['acampamento']
        for ci, (cx, cy, rx, ry, nb, torres) in enumerate(camps):
            X0, Y0, RX, RY = cx * 4, cy * 4, rx * 4, ry * 4
            Rf = 16 if ci == 0 else 11; fo = px.fogueira(Rf); poe(fo, X0 - Rf - 1, Y0 - Rf - 1, False, 1)
            # barracas em roda, fugindo das bocas das trilhas
            ang0 = rng.uniform(0, 6.28); feitas = 0
            for k in range(nb * 6):
                if feitas >= nb: break
                a_ = ang0 + k * 6.283 / (nb * 1.0) + (k // nb) * .37
                R_ = 30 if ci == 0 else 26; spr = barraca_c(R_, k + ci)
                x_, y_ = X0 + math.cos(a_) * RX * .66 - R_, Y0 + math.sin(a_) * RY * .66 - R_
                if livre_em(int(x_), int(y_), spr.shape[0], spr.shape[1], 10): poe(spr, x_, y_); feitas += 1
                    
            # caixotes e barris perto das barracas
            for k in range(nb * 3):
                a_ = rng.uniform(0, 6.28); d_ = rng.uniform(.3, .85)
                spr = px.barril(5) if k % 2 else px.caixote(10); x_, y_ = int(X0 + math.cos(a_) * RX * d_), int(Y0 + math.sin(a_) * RY * d_)
                if livre_em(x_, y_, spr.shape[0], spr.shape[1], 4): poe(spr, x_, y_, False, 0, .3); cols.append([x_ * 2 + spr.shape[1], y_ * 2 + spr.shape[0], 10])
            # estacas pontudas em arcos do lado de fora da clareira (abertas nas trilhas)
            for k in range(22):
                a_ = k * 6.283 / 22; x_, y_ = X0 + math.cos(a_) * (RX + 10), Y0 + math.sin(a_) * (RY + 10)
                vert = abs(math.cos(a_)) > .7; n_ = 9 if ci == 0 else 5; spr = estacas(n_, vert)
                if livre_em(int(x_ - spr.shape[1] / 2), int(y_ - spr.shape[0] / 2), spr.shape[0], spr.shape[1], 3): poe(spr, x_ - spr.shape[1] / 2, y_ - spr.shape[0] / 2, False, 0, .28)
            if torres:   # torres de vigia nos quatro cantos
                for a_ in (.785, 2.356, 3.927, 5.498):
                    spr = torre(40)
                    for f_ in (1.08, 1.2, .95, 1.32):
                        x_, y_ = X0 + math.cos(a_) * RX * f_ - 20, Y0 + math.sin(a_) * RY * f_ - 20
                        if livre_em(int(x_), int(y_), 40, 40, 6): poe(spr, x_, y_, True, 4, .4); break
        extras['fogueiras'] = [(c[0] * 8, c[1] * 8) for c in camps]
    # ---------- árvores: copas grandes onde a planta tem mata, poucas soltas no campo
    arv = (N == ARVORE)
    d = ndimage.distance_transform_edt(arv)
    occ = np.zeros((NH, NW), bool); arvs = []
    cand = np.argwhere((d > 6) & (rng.random((NH, NW)) < .02)); cand = cand[np.argsort(-d[cand[:, 0], cand[:, 1]] + rng.random(len(cand)) * 8)]
    for y, x in cand:
        if occ[y, x]: continue
        R = int(min(26, max(10, d[y, x] * 1.1 + rng.integers(-2, 4))))
        arvs.append((x, y, R)); yy0, yy1, xx0, xx1 = max(0, y - int(R * .9)), y + int(R * .9), max(0, x - int(R * .9)), x + int(R * .9); occ[yy0:yy1, xx0:xx1] = True
    livre = np.isin(N, [GRAMA]) & ~ndimage.binary_dilation(np.isin(N, [TRILHA, AGUA, ROCHA, PEDRA, LAVOURA, TRIGO]) | ponte | bloq, iterations=14)
    sol = np.argwhere(livre & ~(ndimage.binary_dilation(bloq, iterations=40) if aldeia else False) & (rng.random((NH, NW)) < (.00008 if aldeia else .00022 if bioma not in ('floresta', 'sombrio', 'charco') else .0006)))
    for y, x in sol:
        if not occ[y, x]: R = int(rng.integers(11, 20)); arvs.append((x, y, R)); occ[max(0, y - R):y + R, max(0, x - R):x + R] = True
    # um fundo de mata escura por baixo para não aparecer buraco entre as copas
    fundo = arv & ndimage.binary_erosion(arv, iterations=4); img[fundo] = B.get('fundo', (np.array(B['copas'][0][0]) * .9).astype(np.uint8))
    dtri = ndimage.distance_transform_edt(~(tri | (N == TRILHA)))
    arvs = [(x, y, R) for x, y, R in arvs if dtri[min(NH - 1, y), min(NW - 1, x)] > R * .95 + 3]
    arvs.sort(key=lambda a: a[1])
    cache = {}
    for i, (x, y, R) in enumerate(arvs):
        key = (R, i % 5, i % len(B['copas']))
        if key not in cache:
            fr = (200, 40, 50) if bioma == 'campo' and i % 7 == 0 else None
            cache[key] = px.copa(R, B['copas'][key[2]], seed=R * 13 + key[1], frutas=fr, contorno=tuple(int(v * .6) for v in B['copas'][key[2]][0]))
        spr = cache[key]; X, Y = x - spr.shape[1] // 2, y - spr.shape[0] // 2
        px.sombra(img, X, Y, spr[..., 3] > 0, .34, 5, 7)
        # tronco aparecendo embaixo da copa
        img[min(NH - 1, y + R - 2):min(NH, y + R + 3), max(0, x - 2):x + 2] = (70, 46, 28)
        px.paste(img, spr, X, Y); px.paste(top, spr, X, Y)
        if 0 < x < NW and 0 < y < NH: cols.append([int(x * 2), int(y * 2 + R * .6), int(max(9, R * .55))])
    # ---------- enfeites no chão: flores, tufos, pedrinhas e pedras soltas (com colisão)
    gr = (N == GRAMA) & ~occ
    r = rng.random((NH, NW))
    for i, cor in enumerate(B['flores']):
        m = gr & (r > .9975 - i * .0004) & (r < .9979 - i * .0004); m = ndimage.binary_dilation(m, iterations=1) & (rng.random((NH, NW)) < .6); img[m] = cor
    for k in range(int(30 * (1.6 if bioma in ('canion', 'neve', 'cinza') else 1))):
        ys, xs = np.nonzero(gr | (N == AREIA));
        if not len(ys): break
        j = rng.integers(len(ys)); y, x = ys[j], xs[j]; R = int(rng.integers(5, 11))
        if occ[max(0, y - R):y + R, max(0, x - R):x + R].any() or tri[max(0, y - 30):y + 30, max(0, x - 30):x + 30].any(): continue
        spr = px.rocha(R, seed=k); px.sombra(img, x - R, y - R, spr[..., 3] > 0, .3, 3, 4); px.paste(img, spr, x - R - 1, y - R - 1)
        occ[max(0, y - R):y + R, max(0, x - R):x + R] = True; cols.append([int(x * 2), int(y * 2), int(R * 2 * .8)])
    # ---------- natureza solta: arbustos, capim, samambaias, flores, cogumelos, tocos, troncos e taboas (nunca na trilha)
    import natureza as NAT
    DEC = {'campo': [0, 0, 1, 2, 3, 13, 13, 10, 11, 4], 'praia': [0, 3, 3, 13, 10], 'canion': [0, 3, 13, 10], 'outono': [0, 1, 2, 13, 12, 10, 11, 4],
           'floresta': [0, 0, 4, 4, 12, 10, 11, 3], 'sombrio': [0, 4, 12, 12, 10, 11], 'charco': [3, 3, 4, 12, 10, 11], 'neve': [7, 10, 7],
           'cinza': [7, 10], 'savana': [3, 3, 0, 10], 'seco': [3, 0, 7]}[bioma]
    TAM = {0: 16, 1: 16, 2: 16, 3: 14, 4: 15, 7: 13, 10: 14, 11: 24, 12: 11, 13: 12, 14: 13}
    rm_ = NAT.tipo_arvore(B['copas'][0], 0)[1]
    longe = ~ndimage.binary_dilation(tri | ponte | ag | bloq | (N == ROCHA) | (N == PEDRA), iterations=10)
    cand = np.argwhere((N == GRAMA) & ~occ & longe)
    if len(cand):
        for k in range(int(300 * (.5 if bioma in ('neve', 'cinza') else 1))):
            y, x = cand[rng.integers(len(cand))]; t_ = DEC[k % len(DEC)]
            spr = NAT.peca('prop', t_, TAM[t_] + int(rng.integers(-2, 3)), rm_ if t_ in (0, 1, 2, 3, 4) else None)
            h_, w_ = spr.shape[:2]; X, Y = int(x - w_ // 2), int(y - h_ // 2)
            if X < 20 or Y < 20 or X + w_ > NW - 20 or Y + h_ > NH - 20 or occ[Y:Y + h_, X:X + w_].any() or not longe[Y:Y + h_, X:X + w_].all(): continue
            px.sombra(img, X, Y, spr[..., 3] > 0, .26, 2, 3); px.paste(img, spr, X, Y); occ[Y:Y + h_, X:X + w_] = True
            if t_ in (10, 11): cols.append([int(x * 2), int(y * 2), int(max(h_, w_) * .7)])
    if ag.any() and bioma not in ('cinza', 'neve'):   # taboas na beira da água
        beira = np.argwhere(ndimage.binary_dilation(ag & ~ponte, iterations=6) & ~ndimage.binary_dilation(ag, iterations=2) & ~ndimage.binary_dilation(tri | ponte, iterations=8) & ~occ)
        for k in range(min(40, len(beira) // 200)):
            y, x = beira[rng.integers(len(beira))]; spr = NAT.peca('prop', 14, 13 + int(rng.integers(-2, 3)))
            h_, w_ = spr.shape[:2]; X, Y = int(x - w_ // 2), int(y - h_ // 2)
            if X < 20 or Y < 20 or X + w_ > NW - 20 or Y + h_ > NH - 20 or occ[Y:Y + h_, X:X + w_].any(): continue
            px.paste(img, spr, X, Y); occ[Y:Y + h_, X:X + w_] = True
    # ---------- moinho (fazenda)
    if 'moinho' in extras:
        fx, fy = extras['moinho']; mx, my = int(fx * NW), int(fy * NH)
        dd = ndimage.distance_transform_edt(~(tri | ponte | bloq))   # moinho nunca em cima da estrada
        if dd[my, mx] < 44:
            ok = np.argwhere((dd > 44) & (N == GRAMA)); 
            if len(ok): j = np.argmin((ok[:, 0] - my) ** 2 + (ok[:, 1] - mx) ** 2); my, mx = int(ok[j, 0]), int(ok[j, 1])
        base = px.conico(30, [C(120, 80, 50), C(150, 104, 64), C(176, 128, 80)], [C(90, 60, 36), C(210, 170, 110)], (40, 26, 16), anel=(150, 140, 130), raios=10)
        px.sombra(img, mx - 31, my - 31, base[..., 3] > 0, .36, 7, 9); px.paste(img, base, mx - 31, my - 31); px.paste(top, base, mx - 31, my - 31)
        pa = pas_moinho(58); px.paste(top, pa, mx - pa.shape[1] // 2, my - pa.shape[0] // 2)
        bloq[my - 26:my + 26, mx - 26:mx + 26] = True
        for k in range(6):   # fardos de feno e caixotes em volta
            a = k * 1.05 + .3; hx, hy = int(mx + math.cos(a) * 66), int(my + math.sin(a) * 58)
            if tri[max(0, hy - 4):hy + 16, max(0, hx - 4):hx + 20].any(): continue
            spr = fardo() if k % 2 == 0 else px.caixote(10); px.sombra(img, hx, hy, spr[..., 3] > 0, .3, 2, 3); px.paste(img, spr, hx, hy)
            cols.append([hx * 2 + spr.shape[1], hy * 2 + spr.shape[0], 10])
    # ---------- máscara de colisão (células de 16) e água
    gw, gh = W // CELL, H // CELL; k = CELL // 2
    def cel(m): return m[:gh * k, :gw * k].reshape(gh, k, gw, k).mean((1, 3))
    M = cel(bloq.astype(np.float32)) > .4
    WT = cel((ag & ~ponte).astype(np.float32)) > .5
    # células livres para monstros e recursos (longe das bordas, fora de trilha, água e árvores)
    livre_c = cel((np.isin(N, [GRAMA, AREIA, LAVOURA, TRIGO]) & ~occ & ~bloq).astype(np.float32)) > .9
    livre_c[:10] = livre_c[-10:] = False; livre_c[:, :10] = livre_c[:, -10:] = False
    trilha_c = cel((tri & ~bloq & ~(top[..., 3] > 0)).astype(np.float32)) > .5   # rua de verdade: fora de telhado, copa e obstáculo
    # ---------- grava
    big = Image.fromarray(img).resize((W, H), Image.NEAREST); big.save(f'../px/world/{rid}.png', optimize=True)
    tb = top[..., 3] > 0
    Image.fromarray(top).resize((W, H), Image.NEAREST).save(f'../px/world/{rid}_top.png', optimize=True)
    tg = cel(tb.astype(np.float32)) > .3
    pack = lambda G: base64.b64encode(np.packbits(G.astype(np.uint8).ravel()).tobytes()).decode()
    reg = {'cols': cols, 'mask': {'cell': CELL, 'w': gw, 'h': gh, 'data': pack(M)},
           'top': {'cell': CELL, 'w': gw, 'h': gh, 'data': pack(tg)},
           'water': {'cell': CELL, 'w': gw, 'h': gh, 'data': pack(WT), 'kind': 'lava' if bioma == 'cinza' else 'gelo' if bioma == 'neve' else 'agua'}}
    return reg, livre_c, trilha_c, casas

def chao_caprichado(img, N, tri, ag, ponte, B, bioma, rng):
    """Detalhes do chão: manchas grandes de grama mais clara/escura, tufos, trevos, folhas, sulcos de roda nas estradas,
    grama invadindo a beira da trilha, espuma na margem e água mais funda no meio."""
    h, w = N.shape; gr = (N == GRAMA)
    big = px.smooth_noise(h, w, 90, 41) - .5; mid = px.smooth_noise(h, w, 30, 42) - .5
    v = (big * 22).astype(int)[..., None]   # só variação larga de luz (a grama2 já tem as manchas)
    img[gr] = np.clip(img[gr].astype(int) + v[gr], 0, 255)
    r = rng.random((h, w))
    G = [np.array(c) for c in B['grama']]
    # tufos em "v" (2 tons) e trevos
    t = gr & (r < .0)
    for dy, dx, c in ((0, 0, G[0]), (-1, -1, G[1]), (-1, 1, G[1]), (-2, -1, G[3]), (-2, 1, G[3])):
        img[np.roll(np.roll(t, dy, 0), dx, 1) & gr] = c
    tr_ = gr & (r > 1.0)
    for dy, dx in ((0, 0), (0, 1), (1, 0), (1, 1)): img[np.roll(np.roll(tr_, dy, 0), dx, 1) & gr] = G[4] if dy == dx else G[2]
    # folhas caídas perto das matas
    if bioma in ('floresta', 'sombrio', 'campo', 'charco'):
        perto = ndimage.binary_dilation(N == ARVORE, iterations=24) & gr & (rng.random((h, w)) < .006)
        img[perto] = (150, 110, 46) if bioma != 'sombrio' else (90, 70, 110)
    # trilha: borda irregular com grama invadindo, sulcos de roda nas estradas largas, pedrinhas
    tt = tri & ~ponte
    dT = ndimage.distance_transform_edt(tt)
    inv = tt & (dT < 2.2) & (px.smooth_noise(h, w, 4, 43) > .55); img[inv] = G[2]
    largo = ndimage.binary_dilation(dT >= 9, iterations=9) & tt
    sulco = largo & (np.abs(dT - 5) < .7); img[sulco] = np.clip(img[sulco].astype(int) - 22, 0, 255)
    meio = tt & (dT >= 8) & (r < .004); img[meio] = (150, 110, 70) if bioma != 'neve' else (150, 160, 178)
    # água: espuma na margem e fundo mais escuro no meio
    if ag.any():
        dA = ndimage.distance_transform_edt(ag & ~ponte)
        esp = (dA > 0) & (dA < 2.2) & (px.smooth_noise(h, w, 5, 44) > .45); img[esp] = np.clip(img[esp].astype(int) + 40, 0, 255)

def arado(h, w, seed):
    """terra arada em sulcos (linhas), direção alterna"""
    out = px.terra(h, w, seed + 40); y, x = np.mgrid[0:h, 0:w]; t = (x if seed % 2 else y)
    out[t % 6 == 0] = (110, 78, 46); out[t % 6 == 1] = (122, 88, 54); out[t % 6 == 3] = (168, 128, 86); return out

def cinza_chao(h, w, seed):
    out = np.zeros((h, w, 3), np.uint8); out[:] = (86, 74, 72); n = px.smooth_noise(h, w, 12, seed)
    out[n > .6] = (96, 84, 80); out[n < .3] = (74, 62, 60); r = np.random.default_rng(seed).random((h, w)); out[r < .01] = (140, 60, 30); out[r > .99] = (120, 108, 104); return out

def canteiro_flor(h, w):
    out = px.terra(h, w, 77); y, x = np.mgrid[0:h, 0:w]; f = (y % 7 < 3) & ((x + (y // 7) * 2) % 5 < 3)
    out[f] = (80, 150, 60); out[f & ((x + y) % 4 == 0)] = (236, 200, 70); out[f & ((x * 3 + y) % 9 == 0)] = (230, 110, 120); return out

def fardo():
    s = 12; out = np.zeros((s, s + 4, 4), np.uint8); out[..., 3] = 255; out[..., :3] = (226, 190, 92)
    out[::3, :, :3] = (196, 158, 64); out[0, :, :3] = out[-1, :, :3] = (110, 80, 30); out[:, 0, :3] = out[:, -1, :3] = (110, 80, 30)
    out[:, s // 2:s // 2 + 1, :3] = (140, 100, 40); return out

def pas_moinho(L):
    s = 2 * L + 1; out = np.zeros((s, s, 4), np.uint8); c = L
    for k in range(4):
        a = k * math.pi / 2 + math.pi / 4; ca, sa = math.cos(a), math.sin(a)
        for t in range(10, L):
            for w_ in range(-5, 6):
                x = int(round(c + ca * t - sa * w_)); y = int(round(c + sa * t + ca * w_))
                if 0 <= x < s and 0 <= y < s:
                    out[y, x, 3] = 255
                    out[y, x, :3] = (60, 40, 24) if abs(w_) == 5 or t == L - 1 else ((236, 228, 210) if w_ > -3 else (190, 180, 160))
        for t in range(0, L):
            x = int(round(c + ca * t)); y = int(round(c + sa * t)); out[y - 1:y + 2, x - 1:x + 2, :3] = (90, 60, 36); out[y - 1:y + 2, x - 1:x + 2, 3] = 255
    out[c - 4:c + 5, c - 4:c + 5, :3] = (70, 50, 30); out[c - 4:c + 5, c - 4:c + 5, 3] = 255; out[c - 2:c + 3, c - 2:c + 3, :3] = (200, 160, 80)
    return out
