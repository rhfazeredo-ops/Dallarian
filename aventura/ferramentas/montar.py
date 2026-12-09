# Monta a Vila de Aldren com as PEÇAS do dono (assets/pecas) seguindo a planta (human.png):
# cada telhado da planta vira a casa/prédio que melhor encaixa no formato (IoU), cada árvore vira árvore/arbusto,
# muralha e torres com as peças de muralha, barracas da feira e fonte com as peças de itens; chãos com as texturas.
# Saída: imagem do chão (base), camada de cima RGBA (telhados, copas, torres, toldos) e grade de colisão (células de 16).
import numpy as np, random
from PIL import Image
from scipy import ndimage
import retex, mask as MK
PE = 'assets/pecas/'
CASAS = ['casa_peq', 'casa_ret', 'casa_L', 'casa_T', 'casa_2tel', 'sobrado_chamine', 'casa_4aguas', 'casa_geminada', 'casa_esquina_L', 'casa_quintal',
         'casa_3tel', 'casa_grande', 'taverna', 'ferraria', 'estabulo', 'armazem', 'padaria', 'loja_toldo', 'guarita', 'lavanderia', 'alquimista',
         'biblioteca', 'celeiro', 'capela', 'catedral']
CASTELO = ['torre_menagem', 'ala_castelo', 'ala_castelo_canto', 'salao_trono', 'portao_castelo', 'torre_castelo']
REDONDAS = ['torre_castelo', 'torre_mago']
N = 48
_cache = {}
def peca(n):
    if n not in _cache: _cache[n] = Image.open(PE + n + '.png').convert('RGBA')
    return _cache[n]
def orient(im, k):   # 8 orientações: 4 giros x espelho
    if k >= 4: im = im.transpose(Image.FLIP_LEFT_RIGHT)
    return im.rotate(90 * (k % 4), expand=True)
def pmask(n, k):
    key = (n, k)
    if key not in _cache: _cache[key] = np.array(orient(peca(n), k).split()[3].resize((N, N), Image.BILINEAR)) > 128
    return _cache[key]
def paste(dst, im, x, y, w, h):   # cola a peça (RGBA) no retângulo de mundo; devolve a máscara colada
    big = w > im.width * 1.4 or h > im.height * 1.4                      # ampliando muito: pixel nítido
    p = im.resize((max(1, int(w)), max(1, int(h))), Image.NEAREST if big else Image.LANCZOS); a = np.array(p); a[..., 3] = np.where(a[..., 3] > 110, 255, 0)
    p = Image.fromarray(a, 'RGBA'); dst.alpha_composite(p, (int(x), int(y)))
    return a[..., 3] > 0
def run(base, plan, OX, OY, SC, CW, CH, CELL=16, seed=7, cols=()):
    rnd = random.Random(seed)
    a, water, tree, roof, stone, dark, lawn = retex.classes(plan)
    S = a.shape[0]; up = lambda m: np.kron(m, np.ones((SC, SC), bool))
    def place(m): g = np.zeros((CH, CW), bool); g[OY:OY + S * SC, OX:OX + S * SC] = up(m)[:CH - OY, :CW - OX]; return g
    W = MK.walls('human')                                               # faixa da muralha (colisão e não vira rua)
    roofc = ndimage.binary_fill_holes(ndimage.binary_closing(roof, iterations=2)) & ~ndimage.binary_dilation(W, iterations=6)
    lab, n = ndimage.label(roofc); sz = ndimage.sum(roofc, lab, range(1, n + 1)); objs = ndimage.find_objects(lab)
    trees = ndimage.binary_opening(tree, iterations=1) & ~ndimage.binary_dilation(roofc, iterations=2)
    tl, tn = ndimage.label(trees); ts = ndimage.sum(trees, tl, range(1, tn + 1)); trees = np.isin(tl, 1 + np.where(ts >= 40)[0])
    # 1) limpa a planta onde vão as peças: cada pixel coberto copia o vizinho livre mais próximo
    cover = ndimage.binary_dilation((lab > 0) & np.isin(lab, 1 + np.where(sz >= 120)[0]) | trees, iterations=2)
    _, (iy, ix) = ndimage.distance_transform_edt(cover, return_indices=True)
    clean = a[iy, ix]
    cls = np.zeros(a.shape[:2], np.uint8); cls[stone & ~W] = 1; cls[water] = 2; cls[lawn] = 3
    cls = cls[iy, ix]                                                     # o que fica debaixo da casa/árvore segue o chão em volta
    img = np.array(base.convert('RGB')); img[OY:OY + S * SC, OX:OX + S * SC] = np.kron(clean, np.ones((SC, SC, 1), int))[:CH - OY, :CW - OX].astype(np.uint8)
    # 2) chãos com as texturas do dono
    rua = place(ndimage.binary_erosion(cls == 1, iterations=2) & ~W); agua = place(ndimage.binary_erosion(cls == 2, iterations=1))
    gram = place(ndimage.binary_erosion(ndimage.binary_opening(cls == 3, iterations=1), iterations=1) | (cover & (cls == 0)))
    fora = np.ones((CH, CW), bool); fora[OY:OY + S * SC, OX:OX + S * SC] = False
    fora &= (img[..., 1].astype(int) > img[..., 0] + 10) & (img[..., 1].astype(int) > img[..., 2].astype(int) + 10)   # gramado gerado fora da planta
    for m, nm in ((rua, 'rua'), (agua, 'agua'), (gram | fora, 'grama')): img[m] = np.array(retex.tiled(nm, CW, CH))[m]
    baseim = Image.fromarray(img).convert('RGBA'); top = Image.new('RGBA', (CW, CH))
    block = np.zeros((CH, CW), bool); block |= place(water) | place(W)
    wx = lambda x: OX + x * SC; wy = lambda y: OY + y * SC
    # 3) muralha: trechos com a peça de muralha girada no ângulo exato; torres nos cantos e no meio dos lados
    segs = [[(380, 24), (872, 24), (1226, 350), (1226, 895), (905, 1226), (712, 1226)], [(545, 1226), (350, 1226), (28, 895), (28, 350), (380, 24)]]
    mh = peca('muralha_h'); th = 30 * SC * 1.25; lh = mh.width * th / mh.height
    for line in segs:
        for (x0, y0), (x1, y1) in zip(line, line[1:]):
            X0, Y0, X1, Y1 = wx(x0), wy(y0), wx(x1), wy(y1); L = np.hypot(X1 - X0, Y1 - Y0); ang = np.degrees(np.arctan2(-(Y1 - Y0), X1 - X0))
            k = max(1, int(np.ceil(L / lh))); seg = mh.resize((int(L / k) + 6, int(th)), Image.LANCZOS)
            for i in range(k):
                t = (i + .5) / k; cx, cy = X0 + (X1 - X0) * t, Y0 + (Y1 - Y0) * t; r = seg.rotate(ang, expand=True, resample=Image.NEAREST)
                baseim.alpha_composite(r, (int(cx - r.width / 2), int(cy - r.height / 2)))
    for (x, y, rr) in ((380, 24, 34), (872, 24, 34), (1226, 350, 34), (1226, 895, 34), (905, 1226, 34), (350, 1226, 34), (28, 895, 34), (28, 350, 34),
                       (200, 155, 34), (1055, 155, 34), (1225, 640, 34), (28, 640, 34), (200, 1080, 34), (1055, 1080, 34)):
        d = rr * 2 * SC * 1.15; tw = peca('torre_muralha'); paste(top, tw, wx(x) - d / 2, wy(y) - d / 2, d, d); paste(baseim, tw, wx(x) - d / 2, wy(y) - d / 2, d, d)
    pg = peca('portao_principal'); gw = (712 - 540 + 90) * SC; gh = gw * pg.height / pg.width
    paste(top, pg, wx(626) - gw / 2, wy(1222) - gh / 2, gw, gh); paste(baseim, pg, wx(626) - gw / 2, wy(1222) - gh / 2, gw, gh)
    # 4) construções: a peça que melhor encaixa no formato de cada telhado
    uses = {}
    for i in np.argsort(-sz):
        if sz[i] < 120: continue
        sl = objs[i]; y0, y1, x0, x1 = sl[0].start, sl[0].stop, sl[1].start, sl[1].stop; h, w = y1 - y0, x1 - x0
        cm = np.array(Image.fromarray(((lab[sl] == i + 1) * 255).astype(np.uint8)).resize((N, N), Image.BILINEAR)) > 128
        cx, cy = (x0 + x1) / 2, (y0 + y1) / 2; castelo = 260 < cx < 1000 and cy < 300
        fill = cm.mean(); cand = (CASTELO if castelo else CASAS) + (REDONDAS if fill < .82 and abs(np.log(w / h)) < .2 else [])
        best = None
        for nm in cand:
            for k in range(8):
                pm = pmask(nm, k); o = orient(peca(nm), k); pa = o.width / o.height
                iou = (pm & cm).sum() / max(1, (pm | cm).sum())
                sc = iou - .35 * abs(np.log(pa / (w / h))) - .03 * uses.get(nm, 0) + rnd.random() * .02
                if best is None or sc > best[0]: best = (sc, nm, k)
        _, nm, k = best; uses[nm] = uses.get(nm, 0) + 1
        o = orient(peca(nm), k); m = 2 * SC
        X, Y, Wd, Hd = wx(x0) - m, wy(y0) - m, w * SC + 2 * m, h * SC + 2 * m
        pm = paste(top, o, X, Y, Wd, Hd); paste(baseim, o, X, Y, Wd, Hd)
        bm = ndimage.binary_erosion(pm, iterations=16)                     # dá para entrar um pouco sob o beiral
        hh, ww = bm.shape; block[int(Y):int(Y) + hh, int(X):int(X) + ww] |= bm[:CH - int(Y), :CW - int(X)]
    # 5) árvores e arbustos: círculos tirados da mancha verde da planta
    dt = ndimage.distance_transform_edt(trees); left = trees.copy(); it = 0
    while True:
        if it % 6 == 0: dt = ndimage.distance_transform_edt(left)
        it += 1; yx = np.unravel_index(np.argmax(dt), dt.shape); r = dt[yx]
        if r < 4.5: break
        y, x = yx; yy, xx = np.ogrid[:S, :S]; left &= (yy - y) ** 2 + (xx - x) ** 2 > (r * 1.35) ** 2; dt[(yy - y) ** 2 + (xx - x) ** 2 <= (r * 1.35) ** 2] = 0
        dentro = MK.walls('human') is not None and 30 < x < 1220 and 30 < y < 1220
        if r >= 11: nm = rnd.choice(['arvore_grande', 'arvore_media', 'macieira', 'arvore_media'] + ([] if dentro else ['pinheiro'])) if r >= 15 else rnd.choice(['arvore_media', 'arvore_pequena', 'macieira'])
        else: nm = rnd.choice(['arbusto_grande', 'arbusto_pequeno', 'roseira'] if r < 8 else ['arbusto_grande', 'arvore_pequena'])
        D = 2 * r * SC * 1.25; X, Y = wx(x) - D / 2, wy(y) - D / 2; o = orient(peca(nm), rnd.randrange(4))
        if nm.startswith('arbusto') or nm == 'roseira':                # baixo: fica no chão e bloqueia inteiro
            pm = paste(baseim, o, X, Y, D, D); bm = ndimage.binary_erosion(pm, iterations=6)
        else:                                                           # alto: copa por cima do herói, só o tronco bloqueia
            pm = paste(top, o, X, Y, D, D); paste(baseim, o, X, Y, D, D); bm = np.zeros_like(pm); c = pm.shape[0] // 2; rt = max(10, int(D * .13))
            yy2, xx2 = np.ogrid[:pm.shape[0], :pm.shape[1]]; bm = (yy2 - c) ** 2 + (xx2 - c) ** 2 <= rt * rt
        hh, ww = bm.shape; block[int(Y):int(Y) + hh, int(X):int(X) + ww] |= bm[:CH - int(Y), :CW - int(X)]
    # árvores da borda e do campo fora dos muros (as posições já têm colisão própria em cols)
    for (x, y, rr) in cols:
        D = rr * 2.9; o = orient(peca(rnd.choice(['arvore_grande', 'arvore_media', 'pinheiro', 'arvore_media'])), rnd.randrange(4))
        paste(top, o, x - D / 2, y - D / 2, D, D); paste(baseim, o, x - D / 2, y - D / 2, D, D)
    # 6) barracas da feira (vermelhas e amarelas da planta) e a fonte da praça
    r_, g_, b_ = a[..., 0], a[..., 1], a[..., 2]
    branco = (r_ > 215) & (g_ > 205) & (b_ > 190)
    for cor, nm in (((r_ > 170) & (g_ < 100) & (b_ < 110), 'barraca_vermelha'), ((r_ > 200) & (g_ > 160) & (b_ < 90), 'barraca_amarela')):
        m = ndimage.binary_dilation(cor, iterations=2) & (cor | branco); m = ndimage.binary_closing(m, iterations=4); m[:, 380:] = False; m[:, :110] = False; m[:805] = False; m[950:] = False
        l2, n2 = ndimage.label(m)
        for j, sl in enumerate(ndimage.find_objects(l2)):
            h, w = sl[0].stop - sl[0].start, sl[1].stop - sl[1].start
            cxs, cys = (sl[1].start + sl[1].stop) / 2, (sl[0].start + sl[0].stop) / 2
            if not (110 < cxs < 380 and 805 < cys < 930): continue     # só a feira do Mercado
            if h * w < 400 or h * w > 6000 or (l2[sl] == j + 1).sum() < 200 or not (.3 < h / w < 3) or branco[sl][l2[sl] == j + 1].mean() < .25: continue
            o = peca(nm) if w >= h else peca(nm).rotate(90, expand=True); X, Y = wx(sl[1].start) - 12, wy(sl[0].start) - 12
            pm = paste(top, o, X, Y, w * SC + 24, h * SC + 24); paste(baseim, o, X, Y, w * SC + 24, h * SC + 24)
            bm = ndimage.binary_erosion(pm, iterations=14); hh, ww = bm.shape; block[int(Y):int(Y) + hh, int(X):int(X) + ww] |= bm
    fo = peca('fonte'); D = 104 * SC; paste(baseim, fo, wx(627) - D / 2, wy(655) - D / 2, D, D)
    yy, xx = np.ogrid[:CH, :CW]; block |= (yy - wy(655)) ** 2 + (xx - wx(627)) ** 2 <= (D * .42) ** 2
    # fora do octógono nada da planta bloqueia além do que colocamos (campos e grama)
    gh, gw = CH // CELL, CW // CELL
    G = block[:gh * CELL, :gw * CELL].reshape(gh, CELL, gw, CELL).mean((1, 3)) > .35
    ta = np.array(top)[..., 3] > 0; TG = ta[:gh * CELL, :gw * CELL].reshape(gh, CELL, gw, CELL).mean((1, 3)) > .5
    return baseim.convert('RGB'), top, TG, G
