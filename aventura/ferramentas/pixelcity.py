# Cidades desenhadas do zero em pixel art (pixelart.py). A planta do dono só diz ONDE fica cada coisa (mesmo traçado);
# o visual é todo desenhado aqui. Resolução nativa = metade (1 pixel = 2 unidades), ampliada 2x sem suavizar.
# Camadas: base (chão + coisas baixas) e topo (telhados, copas, torres, toldos, lampiões) que fica por cima do herói.
import numpy as np, random
from PIL import Image
from scipy import ndimage
import pixelart as px
import retex, mask as MK

ESTILO = {
    'human': dict(telha=[px.C(22, 30, 84), px.C(34, 50, 128), px.C(50, 76, 172), px.C(82, 116, 214)], ouro=[px.C(214, 170, 56), px.C(252, 220, 112)],
                  contorno=(14, 16, 44), rua=[px.C(206, 192, 168), px.C(218, 204, 180), px.C(228, 216, 192), px.C(196, 180, 156)],
                  junta=(140, 124, 104), rua_hi=(242, 234, 214), meiofio=(214, 204, 184), pedra=(196, 186, 168),
                  folha=[px.C(30, 66, 34), px.C(46, 100, 44), px.C(70, 132, 54), px.C(102, 164, 66), px.C(150, 200, 90)],
                  flores=[(232, 92, 140), (250, 214, 80), (240, 240, 236), (170, 110, 220)]),
    'elf': dict(telha=[px.C(70, 12, 22), px.C(112, 22, 34), px.C(156, 34, 44), px.C(204, 64, 64)], ouro=[px.C(222, 172, 52), px.C(255, 226, 120)],
                contorno=(40, 8, 14), rua=[px.C(232, 220, 190), px.C(240, 230, 204), px.C(224, 210, 178), px.C(246, 238, 216)],
                junta=(176, 156, 118), rua_hi=(252, 246, 230), meiofio=(236, 224, 196), pedra=(230, 216, 184),
                folha=[px.C(30, 70, 36), px.C(44, 104, 46), px.C(66, 138, 56), px.C(104, 170, 70), px.C(160, 206, 96)],
                flores=[(200, 90, 220), (236, 100, 160), (250, 214, 80), (150, 80, 200)]),
}

def run(base, plan, OX, OY, SC, CW, CH, CELL=16, seed=7, cols=(), kind='human'):
    E = ESTILO[kind]; rnd = random.Random(seed); rng = np.random.default_rng(seed); cena = []
    NW, NH, ox, oy = CW // 2, CH // 2, OX // 2, OY // 2; K = SC // 2          # plano -> nativo: x*K
    a = np.array(Image.open(plan).convert('RGB')).astype(int); S = a.shape[0]; r_, g_, b_ = a[..., 0], a[..., 1], a[..., 2]
    s_ = r_ + g_ + b_; sat = a.max(2) - a.min(2); dark = s_ < 170
    def comp_min(m, k):
        l, n = ndimage.label(m); s = ndimage.sum(m, l, range(1, n + 1)); return np.isin(l, 1 + np.where(s >= k)[0])
    uf = lambda m, k: ndimage.uniform_filter(m.astype(np.float32), k)
    def limpa(m, k=2, buraco=400):
        m = ndimage.binary_opening(ndimage.binary_closing(m, iterations=k), iterations=k)
        l, n = ndimage.label(~m); s = ndimage.sum(~m, l, range(1, n + 1)); return m | np.isin(l, 1 + np.where(s < buraco)[0])
    def retangulos(m, k):
        l, n = ndimage.label(m); out = np.zeros_like(m)
        for j, sl in enumerate(ndimage.find_objects(l)):
            if (l[sl] == j + 1).sum() >= k: out[sl] = True
        return out
    # ---------------- leitura da planta (só o traçado) ----------------
    W = MK.walls(kind)
    if kind == 'human':
        from build_city import octagon_inside
        dentro = octagon_inside(); castelo = np.zeros((S, S), bool); castelo[30:300, 270:990] = True
        roof = (b_ > 110) & (b_ > r_ + 45) & (b_ > g_ + 25)
        stone = (s_ > 430) & (sat < 70) & ~((g_ > r_ + 10) & (g_ > b_))
    else:
        dentro = np.zeros((S, S), bool); dentro[20:-20, 20:-20] = True; castelo = np.zeros((S, S), bool)
        templo = np.zeros((S, S), bool); templo[40:290, 930:1150] = True
        roof = ((r_ > 85) & (g_ < 75) & (b_ < 85) & (r_ > 1.9 * g_)) | (((r_ > 200) & (g_ > 140) & (g_ < 200) & (b_ < 90) & (sat > 120)) & templo)
        stone = (s_ > 520) & (sat < 75) & ~((g_ > r_ + 10) & (g_ > b_))
    ouro_px = (r_ > 170) & (g_ > 130) & (b_ < 110) & (r_ - b_ > 80)
    roof = roof | ((ouro_px | dark) & ndimage.binary_dilation(roof, iterations=3) & ~ndimage.binary_dilation(~roof & ~ouro_px & ~dark, iterations=0))   # frisos dourados e contornos fazem parte do telhado
    if kind == 'elf':   # cúpulas douradas cercadas de telhado vermelho também são telhado
        lg, ng = ndimage.label(ndimage.binary_closing(ouro_px, iterations=2))
        for j, slg in enumerate(ndimage.find_objects(lg)):
            cm_ = lg == j + 1
            if cm_.sum() < 60: continue
            anel_ = ndimage.binary_dilation(cm_, iterations=3) & ~cm_
            if roof[anel_].mean() > .45: roof |= cm_
    rc0 = ndimage.binary_closing(roof, iterations=3); lh, nh = ndimage.label(~rc0); sh = ndimage.sum(~rc0, lh, range(1, nh + 1))
    roofc = (rc0 | np.isin(lh, 1 + np.where(sh < 250)[0])) & ~ndimage.binary_dilation(W, iterations=6)   # só tapa buraco pequeno (praça cercada de prédios continua praça)
    roofc = ndimage.binary_opening(roofc, iterations=2)
    aguac = (np.abs(g_ - b_) < 50) & ((g_ + b_) / 2 - r_ > 45) & (s_ > 200) & ~((b_ > r_ + 45) & (b_ > g_ + 25) & (np.abs(g_ - b_) > 30))
    agua = comp_min(limpa(uf(aguac, 7) > .45, 2, 200), 250)
    road = comp_min(limpa((uf(stone & ~W, 11) > .38) & ~agua & ~ndimage.binary_dilation(W, iterations=2), 3, 900), 400)
    patio = road & castelo & ~ndimage.binary_dilation(agua, iterations=3); road &= ~patio
    flores = ((r_ > 180) & (b_ > 120) & (g_ < 160)) | ((r_ > 150) & (b_ > 150) & (g_ < 120))
    cant = comp_min(limpa(uf(flores, 9) > .12, 2, 200) & ~road & ~agua & dentro & ~roofc, 900)
    areia = retangulos(comp_min(ndimage.binary_closing((r_ > 200) & (g_ > 160) & (g_ < 215) & (b_ > 95) & (b_ < 170) & (r_ - b_ > 55), iterations=3), 900) & ~road, 900) if kind == 'human' else np.zeros((S, S), bool)
    trigo = retangulos(comp_min(ndimage.binary_closing((r_ > 140) & (g_ > 110) & (b_ < 80) & (r_ - b_ > 90), iterations=4), 1200) & ~dentro, 1200) if kind == 'human' else np.zeros((S, S), bool)
    horta = (retangulos(comp_min(ndimage.binary_closing((g_ > 100) & (r_ < 120) & (b_ < 80) & (g_ - r_ > 30) & ~dentro, iterations=2), 1500) & ~trigo, 1500) & ~trigo) if kind == 'human' else np.zeros((S, S), bool)
    Lm = a.mean(2); mu = ndimage.uniform_filter(Lm, 7); va = np.sqrt(np.maximum(ndimage.uniform_filter(Lm * Lm, 7) - mu * mu, 0))
    verde = ndimage.binary_closing(ndimage.binary_opening((g_ > r_ + 12) & (g_ > b_ + 20) & (va > 18), iterations=1), iterations=2)
    arv = (verde & dentro) & ~ndimage.binary_dilation(roofc, iterations=2) & ~road & ~agua & ~ndimage.binary_dilation(W, iterations=3) & ~cant
    if kind == 'elf':
        ouro_chao = comp_min(ndimage.binary_closing((r_ > 200) & (g_ > 150) & (b_ < 110) & (sat > 110), iterations=2) & ~roofc, 300)
    # ---------------- camada base: chão ----------------
    def up(m):
        z = ndimage.zoom(m.astype(np.float32), K, order=1) > .5; g = np.zeros((NH, NW), bool); g[oy:oy + z.shape[0], ox:ox + z.shape[1]] = z[:NH - oy, :NW - ox]; return g
    img = px.grama(NH, NW, None if kind == 'human' else [px.C(70, 118, 48), px.C(88, 140, 56), px.C(108, 160, 66), px.C(130, 180, 78), px.C(168, 204, 98)], seed)
    b0 = np.array(base.convert('RGB').resize((NW, NH), Image.NEAREST)).astype(int)
    terra_f = np.zeros((NH, NW), bool)
    for c in ((222, 206, 172), (190, 166, 126)): terra_f |= np.abs(b0 - np.array(c)).sum(2) < (60 if kind == 'human' else 18)
    terra_f &= ~up(dentro); terra_f = ndimage.binary_opening(terra_f, iterations=1)
    img[terra_f] = px.terra(NH, NW)[terra_f]; px.borda(img, terra_f, 1, (120, 88, 56), (96, 70, 44))
    M = {k: up(v) for k, v in dict(horta=horta, trigo=trigo, areia=areia, cant=cant, patio=patio, road=road, agua=agua).items()}
    img[M['horta']] = px.horta(NH, NW)[M['horta']]; img[M['trigo']] = px.trigo(NH, NW)[M['trigo']]; img[M['areia']] = px.areia(NH, NW)[M['areia']]
    img[M['cant']] = px.canteiro(NH, NW, E['flores'])[M['cant']]
    img[M['patio']] = px.lajotas(NH, NW, 12, 8, tuple(int(v) for v in E['rua'][1]), E['junta'])[M['patio']]
    rua = px.pedras(M['road'], E['rua'], E['junta'], E['rua_hi']); img[M['road']] = rua[M['road']]
    if kind == 'elf':
        oc = up(ouro_chao); y, x = np.mgrid[0:NH, 0:NW]; mos = np.where(((x // 4 + y // 4) % 2 == 0), 0, 1)
        g2 = np.stack([px.C(226, 178, 64), px.C(246, 208, 98)])[mos]; g2[(x % 4 == 0) | (y % 4 == 0)] = (176, 128, 40); img[oc] = g2[oc]
    img[M['agua']] = px.agua(M['agua'])[M['agua']]
    px.borda(img, M['road'] | M['patio'], 3, E['meiofio'], (96, 84, 70))
    px.borda(img, M['agua'], 4, E['pedra'], (70, 60, 52), fora=True)
    px.borda(img, M['cant'], 2, E['pedra'], (80, 68, 56))
    for k in ('trigo', 'horta', 'areia'):
        f = px.borda(img, M[k], 2, (138, 94, 52), (64, 40, 22))
        y, x = np.nonzero(f); post = ((x + y) % 10 == 0); img[y[post], x[post]] = (90, 58, 30)
    block = M['agua'] | up(W)
    top = np.zeros((NH, NW, 4), np.uint8)
    def bloqueia(sl, m, ero):
        if sl is None: return
        bm = ndimage.binary_erosion(m, iterations=ero) if ero else m; block[sl[0], sl[1]] |= bm
    def put(spr, X, Y, camada, ero=None, nome='', sombra=0):
        if sombra: px.sombra(img, X, Y, spr[..., 3] > 0, alfa=sombra)
        sl = px.paste(img, spr, X, Y)
        if camada == 2: px.paste(top, spr, X, Y)
        if ero is not None and sl is not None: bloqueia((sl[0], sl[1]), sl[2], ero)
        cena.append({'p': nome, 'x': int(X) * 2, 'y': int(Y) * 2, 'w': spr.shape[1] * 2, 'h': spr.shape[0] * 2, 'camada': camada})
    nx = lambda x: ox + x * K; ny = lambda y: oy + y * K
    # ---------------- muralha, torres, portão ----------------
    if kind == 'human':
        segs = [[(380, 24), (872, 24), (1226, 350), (1226, 895), (905, 1226), (712, 1226)], [(545, 1226), (350, 1226), (28, 895), (28, 350), (380, 24)]]
        torres = [(380, 24), (872, 24), (1226, 350), (1226, 895), (905, 1226), (350, 1226), (28, 895), (28, 350), (200, 155), (1055, 155), (1225, 640), (28, 640), (200, 1080), (1055, 1080)]
        portao = ((540, 1218), (712, 1218)); RT = 30
    else:
        segs = [[(13, 13), (1241, 13), (1241, 1241), (662, 1241)], [(592, 1241), (13, 1241), (13, 13)]]
        torres = [(13, 13), (1241, 13), (1241, 1241), (13, 1241), (627, 13), (13, 627), (1241, 627), (320, 13), (934, 13), (13, 320), (13, 934), (1241, 320), (1241, 934), (320, 1241), (934, 1241)]
        portao = ((548, 1222), (706, 1222)); RT = 24
    T = 26 * K
    for line in segs:
        for (x0, y0), (x1, y1) in zip(line, line[1:]):
            X0, Y0, X1, Y1 = nx(x0), ny(y0), nx(x1), ny(y1); L = np.hypot(X1 - X0, Y1 - Y0); ang = np.degrees(np.arctan2(-(Y1 - Y0), X1 - X0))
            band = px.trecho_muralha(L + T * .6, T, E['pedra'])
            im = Image.fromarray(band, 'RGBA').rotate(ang, expand=True, resample=Image.NEAREST); spr = np.array(im)
            cx, cy = (X0 + X1) / 2, (Y0 + Y1) / 2; put(spr, cx - spr.shape[1] / 2, cy - spr.shape[0] / 2, 1, 0, 'muralha')
    for (x, y) in torres:
        R0 = RT * K; anel = px.conico(R0, E['telha'][1:], E['ouro'], E['contorno'], anel=E['pedra'])
        put(anel, nx(x) - R0 - 1, ny(y) - R0 - 1, 2, 2, 'torre')
    for (x, y) in portao:
        R0 = 40 * K; put(px.conico(R0, E['telha'][1:], E['ouro'], E['contorno'], anel=E['pedra'], raios=12), nx(x) - R0 - 1, ny(y) - R0 - 1, 2, 2, 'torre_portao')
    (gx0, gy0), (gx1, _) = portao; arco = np.zeros((int(24 * K), int((gx1 - gx0 - 60) * K)), bool); arco[:] = True
    put(px.telhado(arco, E['telha'], E['ouro'], E['contorno'], chamine=False), nx(gx0 + 30), ny(gy0) - arco.shape[0] / 2, 2, None, 'arco_portao')
    # ---------------- construções: telhado desenhado no formato exato ----------------
    lab, n = ndimage.label(roofc); sz = ndimage.sum(roofc, lab, range(1, n + 1)); objs = ndimage.find_objects(lab)
    for i in range(n):
        if sz[i] < 100: continue
        sl = objs[i]; mk = lab[sl] == i + 1; h, w = mk.shape
        m2 = ndimage.zoom(np.pad(mk, 2).astype(np.float32), K, order=1) > .5
        circ = mk.mean() > .7 and abs(np.log(w / h)) < .15 and mk.mean() < .84
        curvo = kind == 'elf' and min(h, w) > 40 and mk.mean() < .8
        if curvo:      # palácio e salões élficos: cúpulas redondas ligadas por galerias curvas
            sub_y, sub_x = sl[0].start, sl[1].start; dtm = ndimage.distance_transform_edt(mk)
            pk = (ndimage.maximum_filter(dtm, size=9) == dtm) & (dtm >= 9); yy0, xx0 = np.mgrid[0:h, 0:w]; domos = []
            for (py, pxx) in sorted(map(tuple, np.argwhere(pk)), key=lambda p: -dtm[p]):
                rr = dtm[py, pxx]
                if any(np.hypot(py - qy, pxx - qx) < (rr + qr) * .85 for qy, qx, qr in domos): continue
                dd = np.hypot(yy0 - py, xx0 - pxx); ann = (dd > rr * 1.05) & (dd < rr * 1.4)
                if ann.any() and mk[ann].mean() < .5: domos.append((py, pxx, rr * 1.08))
            go = ndimage.binary_opening(ndimage.binary_closing(ouro_px[sl], iterations=1) & mk, iterations=3); lgo, ngo = ndimage.label(ndimage.binary_closing(go, iterations=2))
            for j, slo in enumerate(ndimage.find_objects(lgo)):   # cúpulas douradas no meio do telhado (palácio)
                cm_ = lgo[slo] == j + 1; hh_, ww_ = cm_.shape
                if cm_.sum() < 80 or abs(np.log((ww_ + 1) / (hh_ + 1))) > .35 or cm_.mean() < .55: continue
                cy_, cx_ = (slo[0].start + slo[0].stop) / 2, (slo[1].start + slo[1].stop) / 2; rr_ = max(hh_, ww_) / 2
                if not any(np.hypot(cy_ - qy, cx_ - qx) < (rr_ + qr) * .7 for qy, qx, qr in domos): domos.append((cy_, cx_, rr_))
            resto = mk.copy()
            for (py, pxx, rr) in domos: resto &= np.hypot(yy0 - py, xx0 - pxx) > rr - 1
            lr, nr = ndimage.label(resto)
            for j, sl2 in enumerate(ndimage.find_objects(lr)):
                pm = lr[sl2] == j + 1
                if pm.sum() < 40: continue
                m3 = ndimage.gaussian_filter(ndimage.zoom(np.pad(pm, 2).astype(np.float32), K, order=1), 2) > .5
                reto = pm.mean() > .78
                ys_, xs_ = np.nonzero(pm); ys_ += sub_y + sl2[0].start; xs_ += sub_x + sl2[1].start
                dour = ((r_[ys_, xs_] > 200) & (g_[ys_, xs_] > 150) & (b_[ys_, xs_] < 110)).mean() > .5
                pal = [px.C(150, 104, 24), px.C(196, 144, 36), px.C(232, 184, 60), px.C(255, 226, 120)] if dour else [px.C(*c) for c in E['telha']]
                put(px.telhado(m3, pal, ouro, E['contorno'], seed=i * 31 + j, curvo=not reto, chamine=False), nx(sub_x + sl2[1].start - 2), ny(sub_y + sl2[0].start - 2), 2, 6, 'galeria', sombra=.25)
            for (py, pxx, rr) in domos:
                Y0, X0 = sub_y + py, sub_x + pxx; disco = np.hypot(yy - Y0, xx - X0) < rr if False else None
                y_a, y_b, x_a, x_b = int(max(0, Y0 - rr)), int(Y0 + rr), int(max(0, X0 - rr)), int(X0 + rr)
                dourado = ((r_[y_a:y_b, x_a:x_b] > 200) & (g_[y_a:y_b, x_a:x_b] > 150) & (b_[y_a:y_b, x_a:x_b] < 110)).mean() > .3
                dp = [px.C(150, 104, 24), px.C(196, 144, 36), px.C(232, 184, 60), px.C(255, 226, 120)] if dourado else pal
                R0 = int(rr * K); put(px.conico(R0, dp[1:], ouro, E['contorno'], anel=(236, 200, 90), raios=10), nx(X0) - R0 - 1, ny(Y0) - R0 - 1, 2, 4, 'cupula', sombra=.25)
            continue
        elif not circ:   # planta à mão tem borda torta: vira blocos retos (casas de verdade)
            B = 8 if min(h, w) > 60 else (4 if min(h, w) > 16 else 2); hh, ww = -(-h // B) * B, -(-w // B) * B; pm = np.zeros((hh, ww), np.float32); pm[:h, :w] = mk
            blk = pm.reshape(hh // B, B, ww // B, B).mean((1, 3)) > .5
            blk = ndimage.binary_opening(blk, iterations=1) if blk.sum() > 12 else blk
            if blk.sum() == 0: continue
            mk = np.kron(blk, np.ones((B, B), bool))[:h, :w]
            if mk.mean() > .82: mk[:] = True
            m2 = ndimage.zoom(np.pad(mk, 2).astype(np.float32), K, order=0) > .5
        y0, x0 = sl[0].start - 2, sl[1].start - 2
        if kind == 'elf' and ((r_[sl] > 200) & (g_[sl] > 140) & (b_[sl] < 90))[mk].mean() > .4:
            pal, ouro = [px.C(150, 104, 24), px.C(196, 144, 36), px.C(232, 184, 60), px.C(255, 226, 120)], [px.C(255, 240, 170), px.C(255, 255, 220)]
        else:
            k_ = rng.uniform(.9, 1.1); pal = [px.C(*np.clip(np.array(c) * k_, 0, 255).astype(int)) for c in E['telha']]; ouro = E['ouro']
        if circ:
            R0 = int(min(m2.shape) / 2) - 1; spr = px.conico(R0, pal[1:], ouro, E['contorno'], anel=None, raios=8)
        else:
            spr = px.telhado(m2, pal, ouro, E['contorno'], seed=i, curvo=curvo, chamine=not curvo)
        put(spr, nx(x0), ny(y0), 2, 6, 'telhado', sombra=.25)
    # ---------------- árvores (copa por cima, tronco bloqueia) e arbustos ----------------
    dt = ndimage.distance_transform_edt(arv); left = arv.copy(); it = 0; yy, xx = np.ogrid[:S, :S]
    folhas = [E['folha'], [px.C(28, 60, 30), px.C(40, 88, 40), px.C(60, 116, 48), px.C(88, 146, 58), px.C(130, 182, 78)]]
    if kind == 'elf': folhas.append([px.C(120, 60, 16), px.C(170, 96, 24), px.C(214, 140, 40), px.C(240, 186, 70), px.C(255, 222, 120)])
    while True:
        if it % 6 == 0: dt = ndimage.distance_transform_edt(left)
        it += 1; y, x = np.unravel_index(np.argmax(dt), dt.shape); r = dt[y, x]
        if r < 4.5: break
        d2 = (yy - y) ** 2 + (xx - x) ** 2 <= (r * 1.35) ** 2; left &= ~d2; dt[d2] = 0
        R0 = int(r * K * 1.2); pal = folhas[rnd.randrange(len(folhas))]
        spr = px.copa(R0, pal, seed=it, frutas=(196, 40, 40) if rnd.random() < .15 else None)
        X, Y = nx(x) - spr.shape[1] / 2, ny(y) - spr.shape[0] / 2
        if r >= 9:
            put(spr, X, Y, 2, None, 'arvore', sombra=.3); tr = max(3, R0 // 5)
            cy, cx = int(ny(y)), int(nx(x)); block[cy - tr:cy + tr, cx - tr:cx + tr] = True
        else: put(spr, X, Y, 1, 2, 'arbusto', sombra=.25)
    for (x, y, rr) in cols:      # árvores em volta da cidade
        R0 = int(rr * 1.35 / 2 * 2); spr = px.copa(R0, folhas[rnd.randrange(2)], seed=int(x * 7 + y))
        put(spr, x / 2 - spr.shape[1] / 2, y / 2 - spr.shape[0] / 2, 2, None, 'arvore', sombra=.3)
    # ---------------- itens ----------------
    def na_rua(cx, cy, raio, sep=None):
        c = np.argwhere(road & ~ndimage.binary_dilation(~road, iterations=5)); d = np.abs(c[:, 1] - cx) + np.abs(c[:, 0] - cy); c = c[d < raio]
        return c[rnd.randrange(len(c))] if len(c) else None
    if kind == 'human':
        branco = (r_ > 215) & (g_ > 205) & (b_ > 190)
        for cor, tinta in (((r_ > 170) & (g_ < 100) & (b_ < 110), (196, 40, 40)), ((r_ > 200) & (g_ > 160) & (b_ < 90), (230, 180, 40))):
            m = ndimage.binary_dilation(cor, iterations=2) & (cor | branco); m = ndimage.binary_closing(m, iterations=4); m[:, 380:] = False; m[:, :110] = False; m[:805] = False; m[950:] = False
            l2, _ = ndimage.label(m)
            for j, sl in enumerate(ndimage.find_objects(l2)):
                h, w = sl[0].stop - sl[0].start, sl[1].stop - sl[1].start
                if h * w < 400 or h * w > 6000 or (l2[sl] == j + 1).sum() < 200 or branco[sl][l2[sl] == j + 1].mean() < .25: continue
                put(px.barraca(w * K + 6, h * K + 6, tinta), nx(sl[1].start) - 3, ny(sl[0].start) - 3, 2, 3, 'barraca', sombra=.25)
                for _ in range(3):
                    p = na_rua((sl[1].start + sl[1].stop) / 2, sl[0].stop + 12, 26)
                    if p is not None: put(px.caixote() if rnd.random() < .5 else px.barril(), nx(p[1]), ny(p[0]), 1, 0, 'caixa')
        R0 = 50 * K; put(px.fonte(R0), nx(627) - R0, ny(655) - R0, 1, 4, 'fonte')
        for _ in range(4):      # mesas da taverna
            p = na_rua(345, 1040, 70)
            if p is not None:
                t = px.barril(7); t[..., :3][t[..., 3] > 0] = np.clip(t[..., :3][t[..., 3] > 0].astype(int) + 10, 0, 255); put(t, nx(p[1]), ny(p[0]), 1, 0, 'mesa')
        for gy in range(380, 480, 26):      # cemitério
            for gx in range(95, 185, 22):
                if dentro[gy, gx] and not road[gy, gx] and not roofc[gy, gx]:
                    lap = np.zeros((10, 8, 4), np.uint8); lap[..., 3] = 255; lap[..., :3] = (170, 170, 176); lap[0, :, :3] = lap[:, 0, :3] = lap[-1, :, :3] = lap[:, -1, :3] = (60, 60, 70); lap[1:3, 1:-1, :3] = (200, 200, 206)
                    put(lap, nx(gx), ny(gy), 1, 0, 'lapide')
        c = np.argwhere(areia)
        for _ in range(4 if len(c) else 0):      # bonecos de treino
            p = c[rnd.randrange(len(c))]; bo = px.barril(6); bo[..., :3][bo[..., 3] > 0] = (206, 170, 80); bo[6, :, :3] = (110, 74, 38); bo[6, :, 3] = 255
            put(bo, nx(p[1]), ny(p[0]), 1, 0, 'boneco')
    else:
        pass   # a Fonte do Sol já faz parte do mosaico dourado da praça
    # lampiões nas ruas largas
    dist = ndimage.distance_transform_edt(road); borda_r = [tuple(p) for p in np.argwhere((dist > 3) & (dist < 5) & dentro & ~castelo)]
    rnd.shuffle(borda_r); pos = []
    for (y, x) in borda_r:
        if dist[max(0, y - 12):y + 12, max(0, x - 12):x + 12].max() < 10: continue
        if all(abs(y - py) + abs(x - px_) > 90 for py, px_ in pos): pos.append((y, x))
        if len(pos) >= 28: break
    for (y, x) in pos: put(px.lampiao(), nx(x) - 4, ny(y) - 4, 2, 0, 'lampiao', sombra=.3)
    # ---------------- saída no tamanho do mundo ----------------
    up2 = lambda arr: np.repeat(np.repeat(arr, 2, 0), 2, 1)
    baseim = Image.fromarray(up2(img)); topim = Image.fromarray(up2(top), 'RGBA')
    gh, gw = CH // CELL, CW // CELL; k = CELL // 2
    G = block[:gh * k, :gw * k].reshape(gh, k, gw, k).mean((1, 3)) > .35
    ta = top[..., 3] > 0; TG = ta[:gh * k, :gw * k].reshape(gh, k, gw, k).mean((1, 3)) > .5
    return baseim, topim, TG, G, cena
