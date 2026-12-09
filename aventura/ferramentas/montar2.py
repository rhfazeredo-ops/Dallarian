# Vila de Aldren criada DO ZERO em camadas, com a planta (human.png) só como guia de onde fica cada coisa.
# Camadas: 0 chão (texturas: grama, rua, água, canteiro, areia, trigo, pátio) + bordas desenhadas (meio-fio, borda do canal)
#          1 coisas baixas (fonte, mesas, lápides, bonecos, caixotes, arbustos, muralha) — ficam embaixo do herói
#          2 coisas altas (telhados, copas, torres, toldos, lampiões, bandeiras) — ficam por cima do herói
# Nenhum pixel da planta vai para o jogo. Saída: base (0+1), topo (2), grade da camada alta, colisão e a cena (lista de peças).
import numpy as np, random, json
from PIL import Image
from scipy import ndimage
import retex, mask as MK
from montar import peca, orient, pmask, paste, CASAS, CASTELO, REDONDAS, N
def tex(nm, W, H):
    t = np.array(Image.open(f'tex/t_{nm}.png').convert('RGB')); ty, tx = -(-H // t.shape[0]), -(-W // t.shape[1])
    return np.tile(t, (ty, tx, 1))[:H, :W]
def run(base, plan, OX, OY, SC, CW, CH, CELL=16, seed=7, cols=()):
    rnd = random.Random(seed); cena = []
    a, water, tree, roof, stone, dark, lawn = retex.classes(plan); S = a.shape[0]
    r_, g_, b_ = a[..., 0], a[..., 1], a[..., 2]; sat = a.max(2) - a.min(2)
    W = MK.walls('human'); ins = np.array(Image.fromarray(np.zeros((S, S), np.uint8)))
    from build_city import octagon_inside
    octo = octagon_inside()
    big = lambda m: m.size and m.sum() > 0
    def comp_min(m, k):
        l, n = ndimage.label(m); s = ndimage.sum(m, l, range(1, n + 1)); return np.isin(l, 1 + np.where(s >= k)[0])
    # ---------- classes do chão a partir da planta (só como guia) ----------
    roofc = ndimage.binary_fill_holes(ndimage.binary_closing(roof, iterations=2)) & ~ndimage.binary_dilation(W, iterations=6)
    castelo = np.zeros((S, S), bool); castelo[30:300, 270:990] = True
    uf = lambda m, k: ndimage.uniform_filter(m.astype(np.float32), k)
    def limpa(m, k=2, buraco=400):   # suaviza bordas e tapa buracos pequenos (itens e detalhes da planta)
        m = ndimage.binary_opening(ndimage.binary_closing(m, iterations=k), iterations=k)
        l, n = ndimage.label(~m); s_ = ndimage.sum(~m, l, range(1, n + 1)); return m | np.isin(l, 1 + np.where(s_ < buraco)[0])
    def retangulos(m, k):            # campos e pátio: cada mancha vira o retângulo que a contém
        l, n = ndimage.label(m); out = np.zeros_like(m)
        for j, sl in enumerate(ndimage.find_objects(l)):
            if (l[sl] == j + 1).sum() >= k: out[sl] = True
        return out
    aguac = (np.abs(g_ - b_) < 50) & ((g_ + b_) / 2 - r_ > 45) & ((r_ + g_ + b_) > 200) & ~roof
    agua = comp_min(limpa(uf(aguac, 7) > .45, 2, 200), 250)
    road = comp_min(limpa((uf(stone & ~W, 11) > .38) & ~agua & ~ndimage.binary_dilation(W, iterations=2), 3, 900), 400)
    patio = road & castelo & ~ndimage.binary_dilation(agua, iterations=3); road &= ~patio
    flores = ((r_ > 180) & (b_ > 120) & (g_ < 160)) | ((r_ > 150) & (b_ > 150) & (g_ < 120))
    canteiro = comp_min(limpa(uf(flores, 9) > .12, 2, 200) & ~road & ~agua & octo, 900)
    areia = retangulos(comp_min(ndimage.binary_closing((r_ > 200) & (g_ > 160) & (g_ < 215) & (b_ > 95) & (b_ < 170) & (r_ - b_ > 55), iterations=3), 900) & ~road, 900)
    trigo = retangulos(comp_min(ndimage.binary_closing((r_ > 140) & (g_ > 110) & (b_ < 80) & (r_ - b_ > 90), iterations=4), 1200) & ~octo, 1200)
    horta = retangulos(comp_min(ndimage.binary_closing((g_ > 100) & (r_ < 120) & (b_ < 80) & (g_ - r_ > 30) & ~octo & ~ndimage.binary_dilation(tree, iterations=1), iterations=2), 1500) & ~trigo, 1500) & ~trigo
    # ---------- camada 0: chão ----------
    def up(m):   # amplia a máscara com borda suave (curvas em vez de degraus)
        z = ndimage.zoom(m.astype(np.float32), SC, order=1) > .5; g = np.zeros((CH, CW), bool); g[OY:OY + z.shape[0], OX:OX + z.shape[1]] = z[:CH - OY, :CW - OX]; return g
    img = tex('grama', CW, CH).copy()
    b0 = np.array(base.convert('RGB')).astype(int)            # estradas de terra geradas fora da planta
    terra_fora = np.zeros((CH, CW), bool)
    for c in ((222, 206, 172), (190, 166, 126)): terra_fora |= np.abs(b0 - np.array(c)).sum(2) < 60
    terra_fora &= ~up(octo)
    img[terra_fora] = tex('terra', CW, CH)[terra_fora]
    M = {}
    for nm, m, t in (('horta', horta, 'horta'), ('trigo', trigo, 'trigo'), ('areia', areia, 'areia'), ('canteiro', canteiro, 'grama_flor'), ('patio', patio, 'piso_castelo'), ('rua', road, 'rua'), ('agua', agua, 'agua')):
        M[nm] = up(m); img[M[nm]] = tex(t, CW, CH)[M[nm]]
    # bordas desenhadas: meio-fio da rua, borda de pedra do canal, borda dos canteiros, cerca dos campos
    laj = tex('lajota', CW, CH)
    def faixa(m, larg, fora=False):
        return (ndimage.binary_dilation(m, iterations=larg) & ~m) if fora else (m & ~ndimage.binary_erosion(m, iterations=larg))
    def contorno(m, cor):
        e = m & ~ndimage.binary_erosion(m, iterations=2); img[e] = cor
    for m, larg, fora in ((M['rua'] | M['patio'], 10, False), (M['agua'], 14, True), (M['canteiro'], 7, False)):
        f = faixa(m, larg, fora); img[f] = np.clip(laj[f].astype(int) + 18, 0, 255); contorno(f, (120, 104, 86))
        inner = (ndimage.binary_dilation(f, iterations=2) & ~f) & (m if not fora else ~m); img[inner & ~f] = np.clip(img[inner & ~f].astype(int) - 35, 0, 255)
    for k in ('trigo', 'horta', 'areia'):    # cerca de madeira
        f = faixa(M[k], 6); img[f] = (138, 94, 52); contorno(f, (70, 44, 24))
    baseim = Image.fromarray(img.astype(np.uint8)).convert('RGBA'); top = Image.new('RGBA', (CW, CH))
    block = up(agua) | up(W)
    wx = lambda x: OX + x * SC; wy = lambda y: OY + y * SC
    def put(nm, X, Y, Wd, Hd, k=0, camada=1, bloqueio='cheio', ero=8):
        o = orient(peca(nm), k); pm = paste(baseim, o, X, Y, Wd, Hd)
        if camada == 2: paste(top, o, X, Y, Wd, Hd)
        cena.append({'p': nm, 'x': int(X), 'y': int(Y), 'w': int(Wd), 'h': int(Hd), 'k': k, 'camada': camada})
        if bloqueio == 'cheio': bm = ndimage.binary_erosion(pm, iterations=ero)
        elif bloqueio == 'tronco':
            yy, xx = np.ogrid[:pm.shape[0], :pm.shape[1]]; c0, c1 = pm.shape[0] / 2, pm.shape[1] / 2; rt = max(10, min(pm.shape) * .13); bm = (yy - c0) ** 2 + (xx - c1) ** 2 <= rt * rt
        else: return
        y0, x0 = max(0, int(Y)), max(0, int(X)); hh, ww = bm.shape
        block[y0:y0 + hh, x0:x0 + ww] |= bm[y0 - int(Y):, x0 - int(X):][:CH - y0, :CW - x0]
    # ---------- camada 1/2: muralha, torres e portão ----------
    segs = [[(380, 24), (872, 24), (1226, 350), (1226, 895), (905, 1226), (712, 1226)], [(545, 1226), (350, 1226), (28, 895), (28, 350), (380, 24)]]
    mh = peca('muralha_h'); th = 30 * SC * 1.25; lh = mh.width * th / mh.height
    for line in segs:
        for (x0, y0), (x1, y1) in zip(line, line[1:]):
            X0, Y0, X1, Y1 = wx(x0), wy(y0), wx(x1), wy(y1); L = np.hypot(X1 - X0, Y1 - Y0); ang = np.degrees(np.arctan2(-(Y1 - Y0), X1 - X0))
            k = max(1, int(np.ceil(L / lh))); seg = mh.resize((int(L / k) + 6, int(th)), Image.LANCZOS)
            for i in range(k):
                t = (i + .5) / k; cx, cy = X0 + (X1 - X0) * t, Y0 + (Y1 - Y0) * t; r = seg.rotate(ang, expand=True, resample=Image.NEAREST)
                baseim.alpha_composite(r, (int(cx - r.width / 2), int(cy - r.height / 2)))
            cena.append({'p': 'muralha_h', 'de': [int(X0), int(Y0)], 'ate': [int(X1), int(Y1)], 'camada': 1})
    for (x, y) in ((380, 24), (872, 24), (1226, 350), (1226, 895), (905, 1226), (350, 1226), (28, 895), (28, 350), (200, 155), (1055, 155), (1225, 640), (28, 640), (200, 1080), (1055, 1080)):
        d = 68 * SC * 1.15; put('torre_muralha', wx(x) - d / 2, wy(y) - d / 2, d, d, camada=2, bloqueio='cheio', ero=4)
    pg = peca('portao_principal'); gw = (712 - 545) * SC * 1.15; gh = gw * pg.height / pg.width
    put('portao_principal', wx(626) - gw / 2, wy(1222) - gh / 2, gw, gh, camada=2, bloqueio=None)
    # ---------- camada 2: construções (a peça que melhor encaixa no formato de cada telhado da planta) ----------
    lab, n = ndimage.label(roofc); sz = ndimage.sum(roofc, lab, range(1, n + 1)); objs = ndimage.find_objects(lab); uses = {}
    for i in np.argsort(-sz):
        if sz[i] < 120: continue
        sl = objs[i]; y0, y1, x0, x1 = sl[0].start, sl[0].stop, sl[1].start, sl[1].stop; h, w = y1 - y0, x1 - x0
        cm = np.array(Image.fromarray(((lab[sl] == i + 1) * 255).astype(np.uint8)).resize((N, N), Image.BILINEAR)) > 128
        cx, cy = (x0 + x1) / 2, (y0 + y1) / 2; noc = castelo[int(cy), int(cx)]
        cand = (CASTELO if noc else CASAS) + (REDONDAS if cm.mean() < .82 and abs(np.log(w / h)) < .2 else [])
        best = None
        for nm in cand:
            for k in range(8):
                pm = pmask(nm, k); o = orient(peca(nm), k)
                sc = (pm & cm).sum() / max(1, (pm | cm).sum()) - .35 * abs(np.log((o.width / o.height) / (w / h))) - .03 * uses.get(nm, 0) + rnd.random() * .02
                if best is None or sc > best[0]: best = (sc, nm, k)
        _, nm, k = best; uses[nm] = uses.get(nm, 0) + 1; m = 2 * SC
        put(nm, wx(x0) - m, wy(y0) - m, w * SC + 2 * m, h * SC + 2 * m, k, camada=2, bloqueio='cheio', ero=16)
    # ---------- árvores (alta, só o tronco bloqueia) e arbustos (baixa, bloqueia) ----------
    Lm = a.mean(2); mu = ndimage.uniform_filter(Lm, 7); va = np.sqrt(np.maximum(ndimage.uniform_filter(Lm * Lm, 7) - mu * mu, 0))
    verde = ndimage.binary_closing(ndimage.binary_opening((g_ > r_ + 12) & (g_ > b_ + 20) & (va > 18), iterations=1), iterations=2)   # folhagem (textura forte)
    trees = ((verde & octo) | (tree & ~octo)) & ~ndimage.binary_dilation(roofc, iterations=2) & ~road & ~agua & ~trigo & ~horta & ~ndimage.binary_dilation(W, iterations=3)
    trees = comp_min(trees, 40); dt = ndimage.distance_transform_edt(trees); left = trees.copy(); it = 0; yy, xx = np.ogrid[:S, :S]
    while True:
        if it % 6 == 0: dt = ndimage.distance_transform_edt(left)
        it += 1; y, x = np.unravel_index(np.argmax(dt), dt.shape); r = dt[y, x]
        if r < 4.5: break
        d2 = (yy - y) ** 2 + (xx - x) ** 2 <= (r * 1.35) ** 2; left &= ~d2; dt[d2] = 0
        D = 2 * r * SC * 1.25; X, Y = wx(x) - D / 2, wy(y) - D / 2
        if r >= 11:
            nm = rnd.choice(['arvore_grande', 'arvore_media', 'macieira', 'arvore_media'] + ([] if octo[y, x] else ['pinheiro'])) if r >= 15 else rnd.choice(['arvore_media', 'arvore_pequena', 'macieira'])
            put(nm, X, Y, D, D, rnd.randrange(4), camada=2, bloqueio='tronco')
        else:
            put(rnd.choice(['arbusto_grande', 'arbusto_pequeno', 'roseira'] if r < 8 else ['arbusto_grande', 'arvore_pequena']), X, Y, D, D, rnd.randrange(4), camada=1, bloqueio='cheio', ero=6)
    for (x, y, rr) in cols:   # árvores da borda e do campo
        D = rr * 2.9; put(rnd.choice(['arvore_grande', 'arvore_media', 'pinheiro', 'arvore_media']), x - D / 2, y - D / 2, D, D, rnd.randrange(4), camada=2, bloqueio=None)
    # ---------- itens (camada 1 e 2) ----------
    rua_c = np.argwhere(road & ~ndimage.binary_dilation(~road, iterations=6))       # células bem no meio da rua (plano)
    def na_rua(cx, cy, raio):
        d = np.abs(rua_c[:, 1] - cx) + np.abs(rua_c[:, 0] - cy); c = rua_c[d < raio]
        return c[rnd.randrange(len(c))] if len(c) else None
    branco = (r_ > 215) & (g_ > 205) & (b_ > 190)
    for cor, nm in (((r_ > 170) & (g_ < 100) & (b_ < 110), 'barraca_vermelha'), ((r_ > 200) & (g_ > 160) & (b_ < 90), 'barraca_amarela')):
        m = ndimage.binary_dilation(cor, iterations=2) & (cor | branco); m = ndimage.binary_closing(m, iterations=4); m[:, 380:] = False; m[:, :110] = False; m[:805] = False; m[950:] = False
        l2, _ = ndimage.label(m)
        for j, sl in enumerate(ndimage.find_objects(l2)):
            h, w = sl[0].stop - sl[0].start, sl[1].stop - sl[1].start
            if h * w < 400 or h * w > 6000 or (l2[sl] == j + 1).sum() < 200 or not (.3 < h / w < 3) or branco[sl][l2[sl] == j + 1].mean() < .25: continue
            put(nm, wx(sl[1].start) - 12, wy(sl[0].start) - 12, w * SC + 24, h * SC + 24, 0 if w >= h else 1, camada=2, bloqueio='cheio', ero=14)
            for it2 in ('caixotes', 'barris', 'sacos_feno'):
                p = na_rua((sl[1].start + sl[1].stop) / 2, sl[0].stop + 14, 30)
                if p is not None: put(it2, wx(p[1]) - 40, wy(p[0]) - 40, 80, 80, rnd.randrange(4), camada=1, bloqueio='cheio', ero=10)
    D = 104 * SC; put('fonte', wx(627) - D / 2, wy(655) - D / 2, D, D, camada=1, bloqueio=None)
    yy2, xx2 = np.ogrid[:CH, :CW]; block |= (yy2 - wy(655)) ** 2 + (xx2 - wx(627)) ** 2 <= (D * .42) ** 2
    for (lx, ly), it2, n2, sz2 in (((345, 1010), 'mesa_taverna', 4, 120), ((1060, 560), 'bigorna_forja', 1, 150), ((855, 1000), 'bonecos_treino', 3, 130), ((300, 840), 'poco', 1, 120)):
        for _ in range(n2):
            p = na_rua(lx, ly + 30, 70) if it2 != 'bonecos_treino' else None
            if it2 == 'bonecos_treino':
                c = np.argwhere(areia); p = c[rnd.randrange(len(c))] if len(c) else None
            if p is not None: put(it2, wx(p[1]) - sz2 / 2, wy(p[0]) - sz2 / 2, sz2, sz2, 0, camada=1, bloqueio='cheio', ero=10)
    # cemitério: lápides em fileiras onde a planta tem pedras cinza sobre grama escura (canto noroeste)
    for gy in range(380, 480, 30):
        for gx in range(95, 185, 30):
            if octo[gy, gx] and not road[gy, gx] and not roofc[gy, gx]: put('lapides', wx(gx) - 50, wy(gy) - 40, 100, 80, 0, camada=1, bloqueio='cheio', ero=12)
    # lampiões na beira das ruas largas (alto: por cima do herói), a cada ~90 px da planta
    dist = ndimage.distance_transform_edt(road); borda = np.argwhere((dist > 3) & (dist < 5) & octo & ~castelo)
    rnd.shuffle(borda := [tuple(p) for p in borda]); pos = []
    for (y, x) in borda:
        if dist[max(0, y - 12):y + 12, max(0, x - 12):x + 12].max() < 10: continue   # só rua larga
        if all(abs(y - py) + abs(x - px) > 90 for py, px in pos): pos.append((y, x))
        if len(pos) >= 28: break
    for (y, x) in pos: put('lampiao', wx(x) - 26, wy(y) - 28, 52, 58, 0, camada=2, bloqueio='cheio', ero=12)
    for (x, y) in ((560, 318), (694, 318), (560, 1160), (694, 1160)): put('bandeira', wx(x) - 60, wy(y) - 28, 120, 56, 0, camada=2, bloqueio=None)
    gh_, gw_ = CH // CELL, CW // CELL
    G = block[:gh_ * CELL, :gw_ * CELL].reshape(gh_, CELL, gw_, CELL).mean((1, 3)) > .35
    ta = np.array(top)[..., 3] > 0; TG = ta[:gh_ * CELL, :gw_ * CELL].reshape(gh_, CELL, gw_, CELL).mean((1, 3)) > .5
    return baseim.convert('RGB'), top, TG, G, cena
