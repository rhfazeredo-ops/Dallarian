"""Interiores das dungeons (referências do dono: cavernas sinuosas sobre o escuro, salões ligados por túneis).
Gera px/world/dg_<id>.png (+ _top) e a região no world.json (cont da dungeon, sem grade, sem saídas de borda):
chão de terra/pedra, paredes de rocha com borda e sombra, o resto é breu. Minas: trilhos, escoras de madeira, lanternas,
vagonetes, caixotes, minério brilhando, acampamentos kobold e o salão do chefe no fundo.
Uso: python3 dungeon.py minas"""
import sys, os, json, math, random, base64
import numpy as np
from PIL import Image
from scipy import ndimage
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'city'))
import pixelart as px
C = px.C
W, H = 4800, 2880; NW, NH = W // 2, H // 2; CELL = 16

DG = {
  'minas': dict(nome='Minas Esquecidas', lvl='6-9', cont='aldren', seed=61,
    # salões (x, y em células de 4 px nativos = 8 do mundo; rx, ry; tipo)
    saloes=[(70, 290, 42, 32, 'entrada'), (175, 255, 52, 38, 'mina'), (120, 125, 46, 34, 'acamp'), (255, 95, 44, 32, 'mina'),
            (300, 225, 60, 44, 'acamp'), (420, 300, 50, 36, 'mina'), (440, 150, 48, 36, 'mina'), (540, 170, 50, 80, 'chefe')],
    caminho=[0, 1, 2, 3, 4, 5, 6, 7], extras=[(1, 4), (2, 3)],   # túneis do caminho principal + atalhos
    becos=[(5, 470, 345), (3, 300, 30), (0, 30, 200)],              # becos sem saída com minério (do salão i até x, y)
    chao=(100, 84, 66), rocha=[C(70, 62, 58), C(98, 88, 80), C(126, 114, 102), C(150, 138, 124)],
    mobs=[('dg_kobold', 30), ('dg_kobold_cavador', 22), ('dg_kobold_furtivo', 16), ('dg_kobold_xama', 12), ('dg_besouro', 10)],
    chefe='dgb_minas'),
}

import dg_temas
for _k, _v in dg_temas.DUNGEONS_NOVAS.items(): DG[_k] = _v

def ruido(h, w, esc, seed):
    r = np.random.default_rng(seed).random((h // esc + 3, w // esc + 3)); return ndimage.zoom(r, esc, order=3)[:h, :w]

def planta_dg(D):
    gh, gw = NH // 4, NW // 4; yy, xx = np.mgrid[0:gh, 0:gw]; rng = np.random.default_rng(D['seed'])
    chao = np.zeros((gh, gw), bool); n1 = ruido(gh, gw, 14, D['seed']) - .5
    S = D['saloes']
    for (x, y, rx, ry, t) in S:
        chao |= ((xx - x) / rx) ** 2 + ((yy - y) / ry) ** 2 <= 1 + n1 * .6
    trilho = []
    def tunel(a, b, w_):
        (x0, y0), (x1, y1) = a, b; mx, my = (x0 + x1) / 2 + rng.uniform(-30, 30), (y0 + y1) / 2 + rng.uniform(-30, 30)
        pts = []
        for t in np.linspace(0, 1, 140):
            x = (1 - t) ** 2 * x0 + 2 * (1 - t) * t * mx + t * t * x1; y = (1 - t) ** 2 * y0 + 2 * (1 - t) * t * my + t * t * y1; pts.append((x, y))
            ww = w_ * (1 + .35 * math.sin(t * 9 + x0))
            chao[max(0, int(y - ww)):int(y + ww + 1), max(0, int(x - ww)):int(x + ww + 1)] |= ((xx[max(0, int(y - ww)):int(y + ww + 1), max(0, int(x - ww)):int(x + ww + 1)] - x) ** 2 + (yy[max(0, int(y - ww)):int(y + ww + 1), max(0, int(x - ww)):int(x + ww + 1)] - y) ** 2) <= ww * ww
        return pts
    cam = D['caminho']
    for i, j in zip(cam, cam[1:]): trilho += tunel(S[i][:2], S[j][:2], 11)
    for i, j in D['extras']: tunel(S[i][:2], S[j][:2], 8)
    for i, x, y in D['becos']: tunel(S[i][:2], (x, y), 9); chao |= ((xx - x) / 18) ** 2 + ((yy - y) / 14) ** 2 <= 1
    chao = ndimage.binary_opening(chao, iterations=2); chao[:6] = chao[-6:] = False; chao[:, :6] = chao[:, -6:] = False
    lab, n = ndimage.label(chao); chao = lab == lab[S[0][1], S[0][0]]   # tudo ligado à entrada
    return chao, trilho

def render(rid, D):
    rng = np.random.default_rng(D['seed']); chao_c, trilho = planta_dg(D)
    chao = np.kron(chao_c, np.ones((4, 4), bool)).astype(bool)
    chao = ndimage.binary_closing(ndimage.gaussian_filter(chao.astype(float), 2.2) > .5, iterations=2)
    # breu com um granulado bem escuro
    img = np.zeros((NH, NW, 3), np.uint8); img[:] = D.get('breu', (13, 11, 17))
    gr = np.random.default_rng(3).random((NH, NW)); img[gr < .03] = (20, 18, 25)
    # chão: terra batida com manchas e pedregulhos
    t = px.trilha2(NH, NW, D['seed'], D['chao']); img[chao] = t[chao]
    man = chao & (px.smooth_noise(NH, NW, 40, D['seed'] + 1) > .62); img[man] = (img[man] * .86).astype(np.uint8)
    if D.get('tema', 'minas') != 'minas':
        import dg_temas; dg_temas.piso(D, img, chao, NH, NW)
    # parede: faixa de rocha em volta do chão, com topo de pedras, borda clara virada para o chão e contorno
    borda = ndimage.binary_dilation(chao, iterations=14) & ~chao
    rp = D['rocha']; tex = px.pedras2(borda, [rp[1], rp[2], rp[1]], tuple(int(v) for v in rp[0]), tuple(int(v) for v in rp[3]), sp=7, seed=D['seed'] + 2)
    img[borda] = tex[borda]
    beira = borda & ndimage.binary_dilation(chao, iterations=2); img[beira] = np.clip(np.array(rp[3]).astype(int) + 22, 0, 255)
    fora = ndimage.binary_dilation(chao, iterations=14) & ~ndimage.binary_dilation(chao, iterations=13); img[fora] = (24, 20, 24)
    # parede vista de cima: quanto mais longe do chão, mais escura (some no breu)
    dpar = ndimage.distance_transform_edt(~chao); f_ = np.clip(1.15 - dpar / 16, .35, 1.0); img[borda] = (img[borda] * f_[borda][:, None]).astype(np.uint8)
    # sombra da parede no chão (luz de cima): faixa abaixo da parede
    som = chao & np.roll(ndimage.binary_dilation(borda, iterations=1), 6, 0) & ~ndimage.binary_dilation(borda, iterations=0)
    img[som] = (img[som] * .62).astype(np.uint8)
    top = np.zeros((NH, NW, 4), np.uint8); bloq = ~chao.copy(); cols = []; luzes = []; occ = np.zeros((NH, NW), bool)
    longe_parede = ndimage.distance_transform_edt(chao)
    # trilhos pelo caminho principal (dormentes de madeira + 2 trilhos de ferro) — só nas minas
    tp = [(x * 4, y * 4) for x, y in trilho] if D.get('tema', 'minas') == 'minas' else []
    for k in range(0, len(tp) - 1):
        (x0, y0), (x1, y1) = tp[k], tp[k + 1]; dx, dy = x1 - x0, y1 - y0; L = math.hypot(dx, dy) or 1; ux, uy = dx / L, dy / L; nx_, ny_ = -uy, ux
        for s in np.arange(0, L, 1):
            x, y = x0 + ux * s, y0 + uy * s
            if not (0 < x < NW - 1 and 0 < y < NH - 1) or not chao[int(y), int(x)] or longe_parede[int(y), int(x)] < 10: continue
            for o in (-5, 5):
                X, Y = int(round(x + nx_ * o)), int(round(y + ny_ * o)); img[Y, X] = (150, 150, 160); img[min(NH - 1, Y + 1), X] = (70, 70, 80)
        for s in np.arange(0, L, 7):
            x, y = x0 + ux * s, y0 + uy * s
            if not (0 < x < NW - 1 and 0 < y < NH - 1) or not chao[int(y), int(x)] or longe_parede[int(y), int(x)] < 10: continue
            for o in range(-8, 9):
                X, Y = int(round(x + nx_ * o)), int(round(y + ny_ * o))
                for e in (0, 1): img[Y + e * int(round(uy)), X + e * int(round(ux))] = (96, 62, 34) if abs(o) not in (5,) else (150, 150, 160)
    occ |= (img.astype(int).sum(2) == 150 * 2 + 160)
    def livre(x, y, h_, w_, folga=3):
        if x < 4 or y < 4 or x + w_ > NW - 4 or y + h_ > NH - 4: return False
        return chao[max(0, y - folga):y + h_ + folga, max(0, x - folga):x + w_ + folga].all() and not occ[max(0, y - folga):y + h_ + folga, max(0, x - folga):x + w_ + folga].any()
    def poe(spr, x, y, colide=True, cima=False, sombra=.34):
        h_, w_ = spr.shape[:2]; px.sombra(img, x, y, spr[..., 3] > 0, sombra, 3, 4); px.paste(img, spr, x, y)
        if cima: px.paste(top, spr, x, y)
        occ[y:y + h_, x:x + w_] |= spr[..., 3] > 0
        if colide: bloq[y:y + h_, x:x + w_] |= ndimage.binary_erosion(spr[..., 3] > 0, iterations=1)
    # escoras de madeira nos túneis (dois postes nas paredes + viga por cima) com lanterna
    for k in (range(20, len(trilho) - 10, 34) if D.get('tema', 'minas') == 'minas' else []):
        x, y = trilho[k][0] * 4, trilho[k][1] * 4; x2, y2 = trilho[k + 3][0] * 4, trilho[k + 3][1] * 4
        ux, uy = x2 - x, y2 - y; L = math.hypot(ux, uy) or 1; nx_, ny_ = -uy / L, ux / L
        ends = []
        for sgn in (-1, 1):
            d = 0
            while d < 60 and chao[int(y + ny_ * sgn * (d + 1)), int(x + nx_ * sgn * (d + 1))]: d += 1
            ends.append((x + nx_ * sgn * (d - 4), y + ny_ * sgn * (d - 4)))
        if math.hypot(ends[0][0] - ends[1][0], ends[0][1] - ends[1][1]) > 90: continue
        for (ex, ey) in ends:
            X, Y = int(ex) - 4, int(ey) - 4; post = np.zeros((9, 9, 4), np.uint8); post[..., 3] = 255; post[..., :3] = (120, 80, 44); post[0] = post[-1] = post[:, 0] = post[:, -1] = (40, 24, 12, 255); post[2:4, 2:6, :3] = (160, 112, 64)
            poe(post, X, Y, True)
        (ax, ay), (bx, by) = ends; n_ = int(math.hypot(bx - ax, by - ay))
        for s in range(n_ + 1):   # viga (camada de cima: o herói passa por baixo)
            X, Y = int(ax + (bx - ax) * s / max(1, n_)), int(ay + (by - ay) * s / max(1, n_))
            top[Y - 2:Y + 3, X - 2:X + 3] = (110, 72, 40, 255); top[Y - 3, X - 2:X + 3] = (40, 24, 12, 255); top[Y + 3, X - 2:X + 3] = (40, 24, 12, 255); top[Y - 1, X - 2:X + 3] = (150, 104, 58, 255)
        lx, ly = int(ends[0][0]), int(ends[0][1]) - 6
        img[ly - 2:ly + 2, lx - 1:lx + 2] = (255, 214, 120); img[ly - 1, lx] = (255, 255, 210); luzes.append([lx * 2, ly * 2, 120, [255, 190, 90], 1])
    # cada salão: caixotes, barris, vagonetes, minério brilhando, acampamento kobold, e o do chefe
    def caixa(): return px.caixote(int(rng.integers(9, 12)))
    def vagonete():
        o = np.zeros((14, 20, 4), np.uint8); o[..., 3] = 255; o[..., :3] = (70, 70, 80); o[0] = o[-1] = o[:, 0] = o[:, -1] = (24, 20, 24, 255)
        o[3:11, 3:17, :3] = (120, 90, 50); o[4:7, 5:15, :3] = (200, 150, 60); o[5, 7:12, :3] = (255, 220, 120); return o
    def minerio(cor):
        o = np.zeros((14, 14, 4), np.uint8); cx_, cy_ = 7, 8
        for k in range(4):
            a = k * 1.6 + rng.uniform(0, .6); bx, by = cx_ + math.cos(a) * 3, cy_ + math.sin(a) * 2
            for yy_ in range(14):
                for xx_ in range(14):
                    if abs(xx_ - bx) + abs(yy_ - by) * .6 < 2.6 and yy_ < by + 2: o[yy_, xx_] = (*cor, 255)
        m = o[..., 3] > 0; e = m & ~ndimage.binary_erosion(m); o[e, :3] = (30, 22, 20); hi = m & ~e & (np.roll(m, 1, 0) & ~np.roll(m, 2, 0)); o[hi, :3] = (255, 250, 200); return o
    saloes = [(x * 4, y * 4, rx * 4, ry * 4, t) for (x, y, rx, ry, t) in D['saloes']]
    if D.get('tema', 'minas') != 'minas':
        import dg_temas; dg_temas.decorar(D, dict(img=img, top=top, chao=chao, occ=occ, bloq=bloq, cols=cols, luzes=luzes, livre=livre, poe=poe, rng=rng, saloes=saloes, longe=longe_parede, NW=NW, NH=NH))
    for (x, y, rx, ry, t) in (saloes if D.get('tema', 'minas') == 'minas' else []):
        if t in ('acamp', 'chefe'):   # fogueira e barraquinhas kobold
            Rf = 12 if t == 'acamp' else 18; fo = px.fogueira(Rf); X, Y = x - Rf, y - Rf
            if t == 'chefe': Y += ry // 3
            poe(fo, X, Y, True); luzes.append([(X + Rf) * 2, (Y + Rf) * 2, 220 if t == 'chefe' else 170, [255, 150, 60], 1])
            for k in range(3 if t == 'acamp' else 4):
                a = k * 2.1 + .4; R_ = 15; spr = px.conico(R_, [C(90, 70, 50), C(130, 100, 70), C(170, 136, 96)], [C(70, 44, 24), C(110, 74, 40)], (30, 20, 12), anel=None, raios=5)
                X2, Y2 = int(x + math.cos(a) * rx * .55 - R_), int(y + math.sin(a) * ry * .55 - R_)
                if livre(X2, Y2, spr.shape[0], spr.shape[1]): poe(spr, X2, Y2, True, True)
        for k in range(10 if t != 'entrada' else 4):   # caixotes, barris, vagonetes
            a = rng.uniform(0, 6.28); d = rng.uniform(.55, .9); spr = [caixa, lambda: px.barril(5), vagonete][k % 3]()
            X2, Y2 = int(x + math.cos(a) * rx * d), int(y + math.sin(a) * ry * d)
            if livre(X2, Y2, spr.shape[0], spr.shape[1]): poe(spr, X2, Y2, True); cols.append([X2 * 2 + spr.shape[1], Y2 * 2 + spr.shape[0], 10])
        for k in range(8):   # minério brilhando encostado na parede
            a = rng.uniform(0, 6.28); X2, Y2 = int(x + math.cos(a) * rx * .97), int(y + math.sin(a) * ry * .97)
            cor = [(255, 196, 60), (110, 200, 255), (255, 120, 60)][k % 3]; spr = minerio(cor)
            if 4 < X2 < NW - 18 and 4 < Y2 < NH - 18 and chao[Y2 + 7, X2 + 7] and not occ[Y2:Y2 + 14, X2:X2 + 14].any():
                poe(spr, X2, Y2, True, False, .2); luzes.append([(X2 + 7) * 2, (Y2 + 7) * 2, 70, list(cor), 0])
    # pedregulhos e ossinhos soltos pelo chão
    for k in range(260):
        y, x = np.argwhere(chao)[rng.integers(chao.sum())]
        if occ[y, x] or longe_parede[y, x] < 3: continue
        spr = px._nat.peca('prop', 7, int(rng.integers(8, 12)))
        if livre(x, y, spr.shape[0], spr.shape[1], 1): poe(spr, x, y, False, False, .22)
    # máscara e saída
    gw, gh = W // CELL, H // CELL; k = CELL // 2
    def cel(m): return m[:gh * k, :gw * k].reshape(gh, k, gw, k).mean((1, 3))
    M = cel(bloq.astype(np.float32)) > .4
    livre_c = cel((chao & ~occ & ~bloq).astype(np.float32)) > .95
    pack = lambda G: base64.b64encode(np.packbits(G.astype(np.uint8).ravel()).tobytes()).decode()
    Image.fromarray(img).resize((W, H), Image.NEAREST).save(f'../px/world/{rid}.png', optimize=True)
    Image.fromarray(top).resize((W, H), Image.NEAREST).save(f'../px/world/{rid}_top.png', optimize=True)
    tg = cel((top[..., 3] > 0).astype(np.float32)) > .3
    reg = {'cols': cols, 'mask': {'cell': CELL, 'w': gw, 'h': gh, 'data': pack(M)}, 'top': {'cell': CELL, 'w': gw, 'h': gh, 'data': pack(tg)},
           'water': {'cell': CELL, 'w': gw, 'h': gh, 'data': pack(np.zeros((gh, gw), bool)), 'kind': 'agua'}}
    return reg, livre_c, saloes, luzes

def construir(dg):
    global W, H, NW, NH
    D = DG[dg]; W, H = D.get('tam', (4800, 2880)); NW, NH = W // 2, H // 2; rid = 'dg_' + dg; reg, livre, saloes, luzes = render(rid, D); rnd = random.Random(D['seed'])
    ex, ey, erx, ery, _ = saloes[0]; saida = (ex * 2 - erx, ey * 2)
    # nada nasce no salão de entrada
    ys, xs = np.nonzero(livre); ok = [(x, y) for x, y in zip(xs, ys) if math.hypot(x * 16 - ex * 2, y * 16 - ey * 2) > erx * 2 + 120]
    rnd.shuffle(ok); spawns, usados = [], []
    for kk, cnt in D['mobs']:
        n = 0
        for x, y in ok:
            X, Y = x * 16 + 8, y * 16 + 8
            if n >= cnt: break
            if all(math.hypot(X - a, Y - b) > 90 for a, b in usados): usados.append((X, Y)); spawns.append({'k': kk, 'x': X, 'y': Y}); n += 1
    for i, sp in enumerate(spawns):
        if i % 6 == 3: sp['elite'] = True
    for si, mk in D.get('minis', []):   # mini-chefes da raid no meio dos salões
        sx_, sy_ = saloes[si][0], saloes[si][1]; spawns = [s for s in spawns if math.hypot(s['x'] - sx_ * 2, s['y'] - sy_ * 2) > 140]; spawns.append({'k': mk, 'x': sx_ * 2, 'y': sy_ * 2, 'boss': True})
    bx, by, brx, bry, _ = saloes[-1]; spawns.append({'k': D['chefe'], 'x': bx * 2, 'y': by * 2 - bry, 'boss': True})
    R = {'labels': [], 'id': rid, 'name': D['nome'], 'lvl': D['lvl'], 'img': f'img/world/{rid}.png', 'w': W, 'h': H, 'grid': None, 'exits': [],
         'spawns': spawns, 'npcs': [], 'nodes': [], 'props': [], 'safe': False, 'statue': None, 'cont': D['cont'], 'dg': dg,
         'saida': list(saida), 'luzes': luzes, **reg}
    return R

if __name__ == '__main__':
    os.chdir(os.path.dirname(os.path.abspath(__file__)))
    w = json.load(open('../px/world/world.json'))
    for dg in (sys.argv[1:] or DG):
        R = construir(dg); w['regions'][R['id']] = R; print(dg, 'mobs', len(R['spawns']), 'luzes', len(R['luzes']), 'saída', R['saida'])
    txt = json.dumps(w, default=lambda o: o.item() if hasattr(o, 'item') else str(o))   # grava inteiro de uma vez (nunca deixa o arquivo pela metade)
    open('../px/world/world.json', 'w').write(txt)
