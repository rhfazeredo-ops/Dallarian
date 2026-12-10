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
    'orc': dict(telha=[px.C(56, 14, 12), px.C(98, 24, 22), px.C(138, 36, 34), px.C(178, 58, 50)], ouro=[px.C(86, 86, 94), px.C(150, 150, 160)],
                contorno=(28, 10, 8), rua=[px.C(150, 104, 70), px.C(164, 116, 80), px.C(140, 96, 64), px.C(172, 124, 88)],
                junta=(100, 66, 44), rua_hi=(190, 142, 104), meiofio=(204, 136, 80), pedra=(150, 100, 56),
                folha=[px.C(56, 50, 14), px.C(86, 76, 22), px.C(116, 104, 34), px.C(146, 132, 48), px.C(180, 166, 70)],
                flores=[(230, 200, 80), (200, 120, 60), (240, 230, 200), (180, 90, 60)]),
}
OSSO = [px.C(220, 206, 170), px.C(246, 238, 214)]

def ret_max(b):
    """maior retângulo todo verdadeiro numa grade booleana -> (y0, x0, y1, x1, área)"""
    h, w = b.shape; alt = np.zeros(w, int); best = (0, 0, 0, 0, 0)
    for y in range(h):
        alt = np.where(b[y], alt + 1, 0); pil = []
        for x in range(w + 1):
            a = alt[x] if x < w else 0; ini = x
            while pil and pil[-1][1] >= a:
                ini, aa = pil.pop(); ar = aa * (x - ini)
                if ar > best[4]: best = (y - aa + 1, ini, y + 1, x, ar)
            pil.append((ini, a))
    return best
def casa_simples(blk):
    y0, x0, y1, x1, a1 = ret_max(blk); out = np.zeros_like(blk)
    if a1 == 0: return out
    out[y0:y1, x0:x1] = True; resto = blk & ~out
    y0, x0, y1, x1, a2 = ret_max(resto)
    if a2 >= max(4, a1 * .25):   # ala da casa (vira L ou T), encostada no corpo principal
        ala = np.zeros_like(blk); ala[y0:y1, x0:x1] = True
        if (ndimage.binary_dilation(ala) & out).any(): out |= ala
    return out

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
    elif kind == 'orc':
        from PIL import ImageDraw as _D
        mm = Image.new('L', (S, S), 0); _D.Draw(mm).polygon([MK.orc_p(*p) for p in MK.ORC_LINHAS[0]], fill=255); dentro = np.array(mm) > 0
        castelo = np.zeros((S, S), bool)
        roof = (r_ > 70) & (r_ > 2.4 * g_) & (b_ > .75 * g_) & (b_ < r_ * .6) & ndimage.binary_dilation(dentro, iterations=12)
        stone = (r_ > 215) & (g_ > 130) & (g_ < 185) & (b_ > 60) & (b_ < 130)
        tenda_px = (r_ > 200) & (g_ > 70) & (g_ < 125) & (b_ < 85) & (r_ - g_ > 90) & ndimage.binary_erosion(dentro, iterations=20)
    else:
        dentro = np.zeros((S, S), bool); dentro[20:-20, 20:-20] = True; castelo = np.zeros((S, S), bool)
        templo = np.zeros((S, S), bool); templo[40:290, 930:1150] = True
        roof = ((r_ > 85) & (g_ < 75) & (b_ < 85) & (r_ > 1.9 * g_)) | (((r_ > 200) & (g_ > 140) & (g_ < 200) & (b_ < 90) & (sat > 120)) & templo)
        stone = (s_ > 520) & (sat < 75) & ~((g_ > r_ + 10) & (g_ > b_))
    ouro_px = (r_ > 170) & (g_ > 130) & (b_ < 110) & (r_ - b_ > 80) if kind != 'orc' else (((sat < 45) & (s_ < 460) & (s_ > 150)) | ((r_ > 215) & (g_ > 190) & (b_ > 120) & (b_ < 175)))   # Gor: cintas de ferro e costelas de osso
    if kind == 'orc': roof = roof | (ouro_px & ndimage.binary_dilation(roof, iterations=2))   # cintas de ferro e costelas de osso das yurts
    else: roof = roof | ((ouro_px | dark) & ndimage.binary_dilation(roof, iterations=3))   # frisos dourados e contornos fazem parte do telhado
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
    if kind == 'orc': aguac = (g_ > r_ + 50) & (b_ > r_ + 40) & (g_ > 80)
    agua = comp_min(limpa(uf(aguac, 7) > (.45 if kind != 'orc' else .3), 2, 200), 250)
    road = comp_min(limpa((uf(stone & ~W, 11) > .38) & ~agua & ~ndimage.binary_dilation(W, iterations=2), 3, 900), 400)
    patio = road & castelo & ~ndimage.binary_dilation(agua, iterations=3); road &= ~patio
    if kind == 'orc':
        pp = (r_ > 115) & (r_ < 175) & (g_ > 75) & (g_ < 115) & (b_ > 45) & (b_ < 90)
        patio = comp_min(limpa(uf(pp, 15) > .35, 3, 600), 1500) & dentro & ~road & ~agua
    flores = ((r_ > 180) & (b_ > 120) & (g_ < 160)) | ((r_ > 150) & (b_ > 150) & (g_ < 120))
    cant = comp_min(limpa(uf(flores, 9) > .12, 2, 200) & ~road & ~agua & dentro & ~roofc, 900)
    areia = retangulos(comp_min(ndimage.binary_closing((r_ > 200) & (g_ > 160) & (g_ < 215) & (b_ > 95) & (b_ < 170) & (r_ - b_ > 55), iterations=3), 900) & ~road, 900) if kind == 'human' else np.zeros((S, S), bool)
    trigo = retangulos(comp_min(ndimage.binary_closing((r_ > 140) & (g_ > 110) & (b_ < 80) & (r_ - b_ > 90), iterations=4), 1200) & ~dentro, 1200) if kind == 'human' else np.zeros((S, S), bool)
    horta = (retangulos(comp_min(ndimage.binary_closing((g_ > 100) & (r_ < 120) & (b_ < 80) & (g_ - r_ > 30) & ~dentro, iterations=2), 1500) & ~trigo, 1500) & ~trigo) if kind == 'human' else np.zeros((S, S), bool)
    if kind == 'human':   # plantação nunca entra na muralha (o retângulo cortava o canto do octógono)
        fora_m = ~ndimage.binary_dilation(dentro | W, iterations=10); trigo &= fora_m; horta &= fora_m
    if kind == 'orc':
        cant = np.zeros((S, S), bool)
        horta = retangulos(comp_min(ndimage.binary_closing((g_ > r_ + 5) & (g_ > b_ + 30) & ~dentro, iterations=3), 400), 400)
        rochas_m = comp_min(ndimage.binary_opening((sat < 40) & (s_ > 180) & (s_ < 520) & ~dentro, iterations=1), 30)
    Lm = a.mean(2); mu = ndimage.uniform_filter(Lm, 7); va = np.sqrt(np.maximum(ndimage.uniform_filter(Lm * Lm, 7) - mu * mu, 0))
    verde = ndimage.binary_closing(ndimage.binary_opening((g_ > r_ + 12) & (g_ > b_ + 20) & (va > 18), iterations=1), iterations=2)
    arv = (verde & dentro) & ~ndimage.binary_dilation(roofc, iterations=2) & ~road & ~agua & ~ndimage.binary_dilation(W, iterations=3) & ~cant
    if kind == 'orc':
        oliva = (r_ > 70) & (g_ > 55) & (b_ < 70) & (g_ >= .6 * r_) & (r_ - b_ > 40) & (s_ < 400)
        arv = ndimage.binary_closing(ndimage.binary_opening(oliva, iterations=1), iterations=2) & ~ndimage.binary_dilation(roofc, iterations=2) & ~road & ~agua & ~ndimage.binary_dilation(W, iterations=3) & ~horta
    if kind == 'elf':
        ouro_chao = comp_min(ndimage.binary_closing((r_ > 200) & (g_ > 150) & (b_ < 110) & (sat > 110), iterations=2) & ~roofc, 300)
    # ---------------- camada base: chão ----------------
    def up(m):
        z = ndimage.zoom(m.astype(np.float32), K, order=1) > .5; g = np.zeros((NH, NW), bool); g[oy:oy + z.shape[0], ox:ox + z.shape[1]] = z[:NH - oy, :NW - ox]; return g
    if kind == 'orc':
        img = px.deserto(NH, NW, seed); dn = up(dentro); img[dn] = px.chao_orc(NH, NW)[dn]
    else:
        img = px.grama(NH, NW, None if kind == 'human' else [px.C(70, 118, 48), px.C(88, 140, 56), px.C(108, 160, 66), px.C(130, 180, 78), px.C(168, 204, 98)], seed)
    b0 = np.array(base.convert('RGB').resize((NW, NH), Image.NEAREST)).astype(int)
    terra_f = np.zeros((NH, NW), bool)
    for c in ((222, 206, 172), (190, 166, 126)): terra_f |= np.abs(b0 - np.array(c)).sum(2) < (60 if kind == 'human' else 18)
    terra_f &= ~up(dentro); terra_f = ndimage.binary_opening(terra_f, iterations=1)
    img[terra_f] = (px.trilha(NH, NW) if kind == 'orc' else px.terra(NH, NW))[terra_f]; px.borda(img, terra_f, 1, (120, 88, 56), (96, 70, 44))
    M = {k: up(v) for k, v in dict(horta=horta, trigo=trigo, areia=areia, cant=cant, patio=patio, road=road, agua=agua).items()}
    img[M['horta']] = px.horta(NH, NW)[M['horta']]; img[M['trigo']] = px.trigo(NH, NW)[M['trigo']]; img[M['areia']] = px.areia(NH, NW)[M['areia']]
    img[M['cant']] = px.canteiro(NH, NW, E['flores'])[M['cant']]
    img[M['patio']] = px.lajotas(NH, NW, 12, 8, tuple(int(v) for v in E['rua'][1]), E['junta'])[M['patio']]
    if kind == 'orc': img[M['road']] = px.trilha(NH, NW)[M['road']]
    else: rua = px.pedras(M['road'], E['rua'], E['junta'], E['rua_hi']); img[M['road']] = rua[M['road']]
    if kind == 'elf':
        oc = up(ouro_chao); y, x = np.mgrid[0:NH, 0:NW]; mos = np.where(((x // 4 + y // 4) % 2 == 0), 0, 1)
        g2 = np.stack([px.C(226, 178, 64), px.C(246, 208, 98)])[mos]; g2[(x % 4 == 0) | (y % 4 == 0)] = (176, 128, 40); img[oc] = g2[oc]
    img[M['agua']] = px.agua(M['agua'])[M['agua']]
    if kind == 'orc':   # pontes de tábua onde a trilha cruza o rio
        ponte = up(agua & ndimage.binary_closing(road, iterations=8) & ~road)
        img[ponte] = px.tabuas(NH, NW, horizontal=False)[ponte]; px.borda(img, ponte, 1, (110, 70, 36), (50, 30, 16))
        px.borda(img, M['road'], 1, (214, 150, 92), (176, 110, 66))
    else:
        px.borda(img, M['road'] | M['patio'], 3, E['meiofio'], (96, 84, 70))
    px.borda(img, M['agua'], 4, E['pedra'], (70, 60, 52), fora=True)
    px.borda(img, M['cant'], 2, E['pedra'], (80, 68, 56))
    cercas = np.zeros((NH, NW), bool)
    TEX = {k: (getattr(px, k)(NH, NW)) for k in ('trigo', 'horta', 'areia')}
    for k in ('trigo', 'horta', 'areia'):
        f = px.borda(img, M[k], 2, (138, 94, 52), (64, 40, 22))
        y, x = np.nonzero(f); post = ((x + y) % 10 == 0); img[y[post], x[post]] = (90, 58, 30)
        if f is not None:
            fm = np.zeros((NH, NW), bool); fm[f] = True
            lf, nf = ndimage.label(M[k])
            for sl in ndimage.find_objects(lf):   # porteira no meio de cada lado: dá para entrar
                cy, cx = (sl[0].start + sl[0].stop) // 2, (sl[1].start + sl[1].stop) // 2
                gate = np.zeros((NH, NW), bool); gate[cy - 7:cy + 7, sl[1].start - 4:sl[1].stop + 4] = True; gate[sl[0].start - 4:sl[0].stop + 4, cx - 7:cx + 7] = True
                abre = ndimage.binary_dilation(fm & gate, iterations=1) & gate & M[k]; img[abre] = TEX[k][abre]
                fm &= ~gate
            cercas |= fm
    block = M['agua'] | up(W) | ndimage.binary_dilation(cercas, iterations=1)
    if kind == 'orc': block &= ~ponte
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
        segs = MK.HUM_SEGS; torres = MK.HUM_TORRES
        portao = ((540, 1218), (712, 1218)); RT = 30
    elif kind == 'orc':
        segs = [[MK.orc_p(*p) for p in L] for L in MK.ORC_LINHAS]
        torres = [MK.orc_p(*p) for p in MK.ORC_TORRES]; portao = tuple(MK.orc_p(*p) for p in MK.ORC_PORTAO); RT = 24
    else:
        segs = [[(13, 13), (1241, 13), (1241, 1241), (662, 1241)], [(592, 1241), (13, 1241), (13, 13)]]
        torres = [(13, 13), (1241, 13), (1241, 1241), (13, 1241), (627, 13), (13, 627), (1241, 627), (320, 13), (934, 13), (13, 320), (13, 934), (1241, 320), (1241, 934), (320, 1241), (934, 1241)]
        portao = ((548, 1222), (706, 1222)); RT = 24
    T = 26 * K
    for line in segs:
        for (x0, y0), (x1, y1) in zip(line, line[1:]):
            X0, Y0, X1, Y1 = nx(x0), ny(y0), nx(x1), ny(y1); L = np.hypot(X1 - X0, Y1 - Y0); ang = np.degrees(np.arctan2(-(Y1 - Y0), X1 - X0))
            band = px.trecho_muralha(L + T * .6, T, E['pedra']) if kind != 'orc' else px.trecho_palicada(L + T * .6, T * .8, seed=int(L))
            im = Image.fromarray(band, 'RGBA').rotate(ang, expand=True, resample=Image.NEAREST); spr = np.array(im)
            cx, cy = (X0 + X1) / 2, (Y0 + Y1) / 2; put(spr, cx - spr.shape[1] / 2, cy - spr.shape[0] / 2, 1, 0, 'muralha')
    for (x, y) in torres:
        R0 = RT * K; anel = px.conico(R0, E['telha'][1:], OSSO if kind == 'orc' else E['ouro'], E['contorno'], anel=E['pedra'])
        put(anel, nx(x) - R0 - 1, ny(y) - R0 - 1, 2, 2, 'torre')
        if kind == 'orc':   # espinhos de osso em volta da torre
            for k_ in range(8):
                an = k_ * np.pi / 4 + np.pi / 8; es = px.espinho(7); put(es, nx(x) + np.cos(an) * (R0 + 3) - 3, ny(y) + np.sin(an) * (R0 + 3) - 3, 2, None, 'espinho')
    for (x, y) in portao:
        R0 = (40 if kind != 'orc' else 30) * K; put(px.conico(R0, E['telha'][1:], OSSO if kind == 'orc' else E['ouro'], E['contorno'], anel=E['pedra'], raios=12), nx(x) - R0 - 1, ny(y) - R0 - 1, 2, 2, 'torre_portao')
    (gx0, gy0), (gx1, _) = portao; arco = np.zeros((int(24 * K), int((gx1 - gx0 - 60) * K)), bool); arco[:] = True
    put(px.telhado(arco, E['telha'], E['ouro'], E['contorno'], chamine=False), nx(gx0 + 30), ny(gy0) - arco.shape[0] / 2, 2, None, 'arco_portao')
    # ---------------- construções: telhado desenhado no formato exato ----------------
    lab, n = ndimage.label(roofc); sz = ndimage.sum(roofc, lab, range(1, n + 1)); objs = ndimage.find_objects(lab)
    for i in range(n):
        if sz[i] < (320 if kind == 'human' else 100): continue   # pedacinho solto de telhado não vira casa
        sl = objs[i]; mk = lab[sl] == i + 1; h, w = mk.shape
        m2 = ndimage.zoom(np.pad(mk, 2).astype(np.float32), K, order=1) > .5
        circ = mk.mean() > (.6 if kind == 'orc' else .7) and abs(np.log(w / h)) < .15 and mk.mean() < .84
        if kind == 'orc':   # tira as presas finas do contorno antes de decidir o formato
            mk2 = ndimage.binary_opening(mk, iterations=3)
            if mk2.sum() > 30: mk = mk2
            circ = mk.mean() > .6 and abs(np.log(w / h)) < .15 and mk.mean() < .84
            if not circ and mk.mean() > .35: mk = np.ones_like(mk)   # casas dos Gor são retangulares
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
            if kind == 'human':   # casa humana de verdade: no máximo 2 retângulos (retângulo ou L), sem remendos nem dentinhos
                blk = casa_simples(blk)
                if blk.sum() == 0: continue
            mk = np.kron(blk, np.ones((B, B), bool))[:h, :w]
            if mk.mean() > (.68 if kind == 'orc' else .82): mk[:] = True
            m2 = ndimage.zoom(np.pad(mk, 2).astype(np.float32), K, order=0) > .5
        y0, x0 = sl[0].start - 2, sl[1].start - 2
        if kind == 'elf' and ((r_[sl] > 200) & (g_[sl] > 140) & (b_[sl] < 90))[mk].mean() > .4:
            pal, ouro = [px.C(150, 104, 24), px.C(196, 144, 36), px.C(232, 184, 60), px.C(255, 226, 120)], [px.C(255, 240, 170), px.C(255, 255, 220)]
        else:
            k_ = rng.uniform(.9, 1.1); pal = [px.C(*np.clip(np.array(c) * k_, 0, 255).astype(int)) for c in E['telha']]; ouro = E['ouro']
        if circ:
            R0 = int(min(m2.shape) / 2) - 1; spr = px.conico(R0, pal[1:], OSSO if kind == 'orc' else ouro, E['contorno'], anel=None, raios=8)
        else:
            spr = px.telhado(m2, pal, ouro, E['contorno'], seed=i, curvo=curvo, chamine=not curvo)
        put(spr, nx(x0), ny(y0), 2, 6, 'telhado', sombra=.25)
        if kind == 'orc' and not circ and m2.sum() > 300: px.presas(img, m2, nx(x0), ny(y0)); px.presas(top, m2, nx(x0), ny(y0))
    # ---------------- estábulo do Rolan (vila): celeiro de madeira + cercado, na frente do castelo ----------------
    if kind == 'human':
        EX0, EY0, EX1, EY1 = 524, 490, 574, 524          # celeiro (coordenadas da planta)
        PX0, PX1 = 576, 606                               # cercado à direita
        arv[EY0 - 6:EY1 + 6, EX0 - 6:PX1 + 6] = False     # sem árvore em cima
        mk = np.zeros(((EY1 - EY0) * K, (EX1 - EX0) * K), bool); mk[:] = True
        madeira = [px.C(70, 34, 22), px.C(110, 52, 30), px.C(150, 74, 40), px.C(186, 102, 56)]
        celeiro = px.telhado(mk, madeira, [px.C(214, 170, 90), px.C(240, 214, 150)], E['contorno'], seed=77, chamine=False)
        chao = np.zeros((NH, NW), bool); chao[ny(EY0 - 2):ny(EY1 + 3), nx(PX0):nx(PX1)] = True
        img[chao] = px.terra(NH, NW)[chao]
        cerca = chao & ~ndimage.binary_erosion(chao, iterations=2)
        gate = np.zeros_like(chao); gate[ny(EY0 - 2):ny(EY0 + 1), nx(PX0 + 8):nx(PX0 + 22)] = True   # porteira virada para a rua
        cerca &= ~gate; img[cerca] = (138, 94, 52); yy_, xx_ = np.nonzero(cerca); post = ((xx_ + yy_) % 10 == 0); img[yy_[post], xx_[post]] = (90, 58, 30)
        put(celeiro, nx(EX0), ny(EY0), 2, 1, 'estabulo', sombra=.3)
        porta = np.zeros((6, 14, 4), np.uint8); porta[..., 3] = 255; porta[..., :3] = (60, 34, 20); porta[1:-1, 1:-1, :3] = (96, 58, 32); porta[:, 6:8, :3] = (60, 34, 20)
        put(porta, nx((EX0 + EX1) / 2) - 7, ny(EY0) - 5, 1, None, 'porta')
        block[ndimage.binary_dilation(cerca, iterations=1)] = True
        cena_extra = True
    # ---------------- árvores (copa por cima, tronco bloqueia) e arbustos ----------------
    dt = ndimage.distance_transform_edt(arv); left = arv.copy(); it = 0; yy, xx = np.ogrid[:S, :S]
    folhas = [E['folha'], [px.C(28, 60, 30), px.C(40, 88, 40), px.C(60, 116, 48), px.C(88, 146, 58), px.C(130, 182, 78)]] if kind != 'orc' else \
             [E['folha'], [px.C(70, 58, 16), px.C(104, 88, 26), px.C(136, 118, 40), px.C(166, 150, 56), px.C(200, 186, 84)]]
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
                put(px.barraca(w * K + 6, h * K + 6, tinta), nx(sl[1].start) - 3, ny(sl[0].start) - 3, 2, 1, 'barraca', sombra=.25)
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
    elif kind == 'orc':
        op = lambda x, y: MK.orc_p(x, y)
        # tendas do mercado (lona laranja ou vermelha, telhado de pirâmide)
        lt, nt = ndimage.label(ndimage.binary_closing(tenda_px & ~roofc, iterations=2))
        lonas = [[px.C(120, 50, 20), px.C(160, 70, 30), px.C(204, 100, 44), px.C(236, 144, 80)], [px.C(100, 24, 24), px.C(150, 40, 38), px.C(196, 66, 58), px.C(226, 104, 92)]]
        madeira = [px.C(110, 70, 36), px.C(160, 110, 60)]
        for j, slt in enumerate(ndimage.find_objects(lt)):
            mk_ = lt[slt] == j + 1; h_, w_ = mk_.shape
            if mk_.sum() < 120 or h_ > 90 or w_ > 90: continue
            rect = np.ones((h_ * K + 4, w_ * K + 4), bool)
            put(px.telhado(rect, lonas[j % 2], madeira, (50, 20, 10), seed=j, chamine=False), nx(slt[1].start) - 2, ny(slt[0].start) - 2, 2, 4, 'tenda', sombra=.25)
            for _ in range(2):
                p = na_rua((slt[1].start + slt[1].stop) / 2, slt[0].stop + 10, 30)
                if p is not None: put(px.caixote() if rnd.random() < .5 else px.barril(), nx(p[1]), ny(p[0]), 1, 0, 'caixa')
        ax, ay = op(610, 600); R0 = int(118 * MK.ORC_K * K); put(px.arena(R0), nx(ax) - R0 - 1, ny(ay) - R0 - 1, 1, None, 'arena')
        cy_, cx_ = int(ny(ay)), int(nx(ax)); fr = int(R0 * .2); block[cy_ - fr:cy_ + fr, cx_ - fr:cx_ + fr] = True
        for k_ in range(8):
            an = k_ * np.pi / 4; es = px.espinho(11); X_, Y_ = nx(ax) + np.cos(an) * (R0 + 4) - 5, ny(ay) + np.sin(an) * (R0 + 4) - 5
            put(es, X_, Y_, 1, 0, 'espinho')
        mx, my = op(300, 330)      # círculo de pedras do xamã
        put(px.arena(int(26 * MK.ORC_K * K)), nx(mx) - int(26 * MK.ORC_K * K) - 1, ny(my) - int(26 * MK.ORC_K * K) - 1, 1, None, 'altar')
        for k_ in range(10):
            an = k_ * 2 * np.pi / 10; me = px.menir(8); put(me, nx(mx) + np.cos(an) * 46 * MK.ORC_K * K - 6, ny(my) + np.sin(an) * 46 * MK.ORC_K * K - 6, 1, 0, 'menir')
        for (fx, fy, fr_) in ((605, 283, 9), (918, 305, 7), (975, 378, 7)):      # fogueiras do salão e da forja
            X_, Y_ = op(fx, fy); fo = px.fogueira(fr_); put(fo, nx(X_) - fr_ - 1, ny(Y_) - fr_ - 1, 1, 0, 'fogueira')
        lr_, nr_ = ndimage.label(rochas_m)
        for j, slr in enumerate(ndimage.find_objects(lr_)):
            ar = (lr_[slr] == j + 1).sum(); R_ = max(3, int(np.sqrt(ar / np.pi) * K)); cy2, cx2 = (slr[0].start + slr[0].stop) / 2, (slr[1].start + slr[1].stop) / 2
            put(px.rocha(R_, seed=j), nx(cx2) - R_ - 1, ny(cy2) - R_ - 1, 1, 1, 'rocha', sombra=.25)
    else:
        pass   # a Fonte do Sol já faz parte do mosaico dourado da praça
    # lampiões nas ruas largas
    dist = ndimage.distance_transform_edt(road); borda_r = [tuple(p) for p in np.argwhere((dist > 3) & (dist < 5) & dentro & ~castelo)]
    rnd.shuffle(borda_r); pos = []
    for (y, x) in borda_r:
        if dist[max(0, y - 12):y + 12, max(0, x - 12):x + 12].max() < 10: continue
        if all(abs(y - py) + abs(x - px_) > 90 for py, px_ in pos): pos.append((y, x))
        if len(pos) >= 28: break
    for (y, x) in pos:
        if kind == 'orc': put(px.fogueira(4), nx(x) - 5, ny(y) - 5, 2, 0, 'tocha')
        else: put(px.lampiao(), nx(x) - 4, ny(y) - 4, 2, 0, 'lampiao', sombra=.3)
    # ---------------- saída no tamanho do mundo ----------------
    up2 = lambda arr: np.repeat(np.repeat(arr, 2, 0), 2, 1)
    baseim = Image.fromarray(up2(img)); topim = Image.fromarray(up2(top), 'RGBA')
    gh, gw = CH // CELL, CW // CELL; k = CELL // 2
    G = block[:gh * k, :gw * k].reshape(gh, k, gw, k).mean((1, 3)) > .35
    ta = top[..., 3] > 0; TG = ta[:gh * k, :gw * k].reshape(gh, k, gw, k).mean((1, 3)) > .5
    return baseim, topim, TG, G, cena
