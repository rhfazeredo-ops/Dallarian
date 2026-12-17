"""Animações novas de andar e bater para qualquer herói visto de cima (dez/2026).
Uso: python3 gpt/heroi_anim2.py <prefixo> <espada|martelo|magia|arco>
Lê o corpo parado do quadro 0 de img/<prefixo>_idle.png (4 direções: baixo, esquerda, direita, cima) e refaz:
- walk (12 quadros = uma passada inteira, 2 passos): pés alternando de forma contínua por baixo do corpo, ombros girando
  ao contrário do pé (dá a ideia do braço balançando), ginga de lado e leve sobe-desce (escala).
- attack (8 quadros, acerto no 4): espada/martelo = preparo (gira para trás e recua), golpe rápido (gira e avança) com rastro
  da ponta da arma, acompanhamento e volta. Martelo ganha estrela de impacto. magia/arco = usa o ataque antigo (com o brilho
  da mão/orbe) guardado em gpt/base_atk/ e acrescenta corpo: inclina, encolhe no preparo e dá o tranco no disparo.
Os giros são feitos 4x maiores (suave) e reduzidos de volta com alfa duro, para não tremer os pixels."""
import sys, os, math, shutil, numpy as np, cv2
from PIL import Image, ImageDraw
from scipy import ndimage
sys.path.insert(0, 'gpt'); import pes
PRE, MODO = sys.argv[1], sys.argv[2]; IMG = 'dist/img'
idle = Image.open(f'{IMG}/{PRE}_idle.png').convert('RGBA'); C = idle.height // 4
FW = [(0, 1), (-1, 0), (1, 0), (0, -1)]
corpo = [idle.crop((0, r * C, C, r * C + C)) for r in range(4)]
os.makedirs('gpt/base_atk', exist_ok=True)
if MODO in ('magia', 'arco'):
    base = f'gpt/base_atk/{PRE}_attack.png'
    if not os.path.exists(base): shutil.copy(f'{IMG}/{PRE}_attack.png', base)
    atk_old = Image.open(base).convert('RGBA')

def nitido(out, K):   # reduz uma grade Kx para 1x escolhendo, em cada bloco, a amostra opaca mais perto do centro (sem misturar cores)
    H = out.shape[0] // K; b = out.reshape(H, K, H, K, 4).transpose(0, 2, 1, 3, 4).reshape(H, H, K * K, 4)
    d = [((i // K) - (K - 1) / 2) ** 2 + ((i % K) - (K - 1) / 2) ** 2 for i in range(K * K)]; ordem = np.argsort(d, kind='stable'); b = b[:, :, ordem]
    op = b[..., 3] > 127; pri = np.argmax(op, axis=2); res = np.take_along_axis(b, pri[..., None, None], axis=2)[:, :, 0].copy()
    res[..., 3] = np.where(op.mean(axis=2) > .45, 255, 0); return res.astype(np.uint8)
def transf(im, ang=0.0, sc=1.0, dx=0.0, dy=0.0):
    """Gira (graus, anti-horário), escala e desloca uma célula CxC em volta do centro. Tudo em vizinho mais próximo (amostra o centro de
    cada pixel numa grade 4x): o pixel art fica nítido, sem as cores borradas que a mistura bicúbica deixava (pedido do dono, dez/2026)."""
    if not ang and sc == 1 and not dx and not dy: return im.copy()
    K = 4; big = im.resize((C * K, C * K), Image.NEAREST)
    if ang or dx or dy: big = big.rotate(ang, resample=Image.NEAREST, center=(C * K / 2, C * K / 2), translate=(round(dx * K), round(dy * K)))
    if sc != 1:
        n = round(C * K * sc); z = big.resize((n, n), Image.NEAREST); big = Image.new('RGBA', (C * K, C * K)); big.paste(z, ((C * K - n) // 2, (C * K - n) // 2))
    a = np.array(big)[K // 2::K, K // 2::K].copy(); a[..., 3] = np.where(a[..., 3] > 127, 255, 0); return Image.fromarray(a, 'RGBA')

# ---------- pés contínuos ----------
P = pes.pe(cal=(96, 54, 28), bot=(140, 84, 44)); LAT = 5
def alcance(i):
    m = ndimage.binary_erosion(np.array(corpo[i])[..., 3] > 0, iterations=2); fx, fy = FW[i]; px, py = -fy, fx; rr = []
    for l in (-LAT, LAT):
        par = []
        for sg in (1, -1):
            best = 0
            for t in range(1, 60):
                x = round(C / 2 + px * l + fx * t * sg); y = round(C / 2 + py * l + fy * t * sg)
                if 0 <= x < C and 0 <= y < C and m[y, x]: best = t
            par.append(min(best, 20))
        rr.append(par)
    return rr
REACH = [alcance(i) for i in range(4)]
def pes_em(i, fase):
    L = Image.new('RGBA', (C, C)); fx, fy = FW[i]; px, py = -fy, fx; p = P.rotate(pes.ROTA[i], resample=Image.NEAREST, expand=True)
    for k, l in enumerate((-LAT, LAT)):
        s = math.sin(fase + (0 if k == 0 else math.pi)); fr, bk = REACH[i][k]
        t = s * (fr - 1) if s > 0 else s * max(0, bk - 4)   # frente: só a ponta sai; trás: o calcanhar fica quase todo escondido
        x = C / 2 + px * l + fx * t; y = C / 2 + py * l + fy * t
        L.alpha_composite(p, (int(round(x - p.width / 2)), int(round(y - p.height / 2))))
    return L

walk = Image.new('RGBA', (C * 12, C * 4))
for i in range(4):
    fx, fy = FW[i]; px, py = -fy, fx
    for f in range(12):
        fa = f / 12 * 2 * math.pi; s = math.sin(fa)
        gir = 4.0 * s * (1 if i in (0, 3) else 1)          # ombros girando com o passo
        ging = 1.2 * s                                     # peso indo para o pé de apoio
        sc = 1 + .018 * math.cos(2 * fa)                   # sobe no meio do passo, desce no apoio
        c = Image.new('RGBA', (C, C)); c.alpha_composite(pes_em(i, fa))
        c.alpha_composite(transf(corpo[i], gir, sc, px * ging + fx * .6 * math.cos(2 * fa), py * ging + fy * .6 * math.cos(2 * fa)))
        walk.alpha_composite(c, (f * C, i * C))

# ---------- ataque ----------
def ponta(im, i):
    """Ponto da arma mais longe do centro (raio e ângulo na tela)."""
    al = np.array(im)[..., 3] > 0; ys, xs = np.nonzero(al); d = np.hypot(xs - C / 2, ys - C / 2); k = np.argmax(d)
    return d[k], math.atan2(ys[k] - C / 2, xs[k] - C / 2)
def wrap(a): return (a + math.pi) % (2 * math.pi) - math.pi
atk = Image.new('RGBA', (C * 8, C * 4))
if MODO == 'pisao':   # Pisão: ergue o pé da frente (fica maior, perto da câmera), o corpo sobe e desce com tudo; a espada fica parada
    SC_ = [1, 1.03, 1.07, 1.09, .92, .95, .98, 1]; DY_ = [0, -1, -3, -4, 1, 1, 0, 0]; PE_ = [0, 1.15, 1.35, 1.45, 1.0, 1.0, .95, 0]
    def bota(k, ang):   # bota vista de cima: sola escura, couro, biqueira clara, contorno grosso
        w, h = 13 * k, 19 * k; B = Image.new('RGBA', (64, 64)); d_ = ImageDraw.Draw(B); cx_, cy_ = 32, 32
        d_.ellipse([cx_ - w / 2 - 1.5, cy_ - h / 2 - 1.5, cx_ + w / 2 + 1.5, cy_ + h / 2 + 1.5], fill=(26, 14, 8, 255))
        d_.ellipse([cx_ - w / 2, cy_ - h / 2, cx_ + w / 2, cy_ + h / 2], fill=(88, 54, 30, 255))
        d_.ellipse([cx_ - w * .32, cy_ + h * .05, cx_ + w * .32, cy_ + h * .45], fill=(132, 92, 56, 255))   # biqueira (frente = +y)
        d_.rectangle([cx_ - w / 2 + 1, cy_ - h * .2, cx_ + w / 2 - 1, cy_ - h * .1], fill=(60, 36, 20, 255))   # tira
        return B.rotate(ang, resample=Image.NEAREST)
    for i in range(4):
        fx, fy = FW[i]; ang = {0: 0, 1: -90, 2: 90, 3: 180}[i]
        for f in range(8):
            c = Image.new('RGBA', (C, C)); k = PE_[f]; dist = C * (.15 if f in (4, 5, 6) else .19); x = C / 2 + fx * dist; y = C / 2 + fy * dist
            if k and f not in (1, 2, 3): b_ = bota(k, ang); c.alpha_composite(b_, (int(x - 32), int(y - 32)))
            if k and f in (1, 2, 3):
                sh = Image.new('RGBA', (C, C)); ImageDraw.Draw(sh).ellipse([x - 8, y - 5, x + 8, y + 5], fill=(0, 0, 0, 80)); c.alpha_composite(sh)
            c.alpha_composite(transf(corpo[i], 0, SC_[f], 0, DY_[f]))
            if k and f in (1, 2, 3): b_ = bota(k, ang); c.alpha_composite(b_, (int(x - 32), int(y - 32 + DY_[f] - 3 * f)))
            atk.alpha_composite(c, (f * C, i * C))
    atk.save(f'{IMG}/{PRE}_pisao.png'); print('ok pisao', PRE); sys.exit()
for i in range(4):
    fx, fy = FW[i]; frente = math.atan2(fy, fx)
    if MODO in ('espadao', 'golpe'):   # espadão: separa a lâmina do corpo e gira só a arma em volta da mão (corte largo), corpo torce pouco
        a0_ = np.array(corpo[i]).astype(int); al = a0_[..., 3] > 0; sat = a0_[..., :3].max(2) - a0_[..., :3].min(2); val = a0_[..., :3].max(2)
        yy_, xx_ = np.mgrid[0:C, 0:C]; cand = al & (sat < 40) & (val > 50) & (np.hypot(xx_ - C / 2, yy_ - C / 2) > C * .14)   # lâmina = aço cinza longe do centro
        lab, n_ = ndimage.label(ndimage.binary_closing(cand, iterations=2)); melhor, ms = 1, -1
        for q in range(1, n_ + 1):   # a lâmina é a peça mais comprida e fina (o escudo também tem aro de metal)
            yq, xq = np.nonzero(lab == q)
            if len(xq) < 25: continue
            sc_ = np.hypot(xq - C / 2, yq - C / 2).max() if os.environ.get('LAMINA') == 'longe' else (np.ptp(xq) ** 2 + np.ptp(yq) ** 2) / len(xq)   # LAMINA=longe: a peça que vai mais longe (espada, não o aro do escudo)
            if sc_ > ms: ms, melhor = sc_, q
        esp = ndimage.binary_dilation(lab == melhor, iterations=2) & al
        ys, xs = np.nonzero(esp); dd = np.hypot(xs - C / 2, ys - C / 2)
        gx, gy = float(xs[np.argmin(dd)]), float(ys[np.argmin(dd)])          # empunhadura (ponta da lâmina mais perto do corpo)
        tx, ty = float(xs[np.argmax(dd)]), float(ys[np.argmax(dd)]); Ls = math.hypot(tx - gx, ty - gy); th = math.atan2(ty - gy, tx - gx)
        d = wrap(th - frente); sg = (1 if d > 0 else -1) if abs(d) > .25 else (1 if i in (0, 2) else -1)
        # braço articulado: ombro → cotovelo → punho (corrente: o ombro puxa, o cotovelo segue e o punho estala no fim, como um chicote)
        vx_, vy_ = gx - C / 2, gy - C / 2; Lv = math.hypot(vx_, vy_) or 1
        tt = ((xx_ - C / 2) * vx_ + (yy_ - C / 2) * vy_) / Lv ** 2; pp = np.abs((xx_ - C / 2) * vy_ - (yy_ - C / 2) * vx_) / Lv
        braco = al & ~esp & (tt > .4) & (pp < .6 * Lv)
        a_ = np.array(corpo[i])
        def camada(m):
            o = a_.copy(); o[~m] = 0; return o
        L_esp, L_ante, L_sup = camada(esp), camada(braco & (tt > .68)), camada(braco & (tt <= .78))   # pedaço repetido no cotovelo: não abre buraco
        L_corpo = a_.copy(); L_corpo[esp | (braco & (tt > .6))] = 0   # o começo do braço fica no corpo para não abrir buraco no ombro
        OMB = (C / 2 + vx_ * .4, C / 2 + vy_ * .4); COT = (C / 2 + vx_ * .72, C / 2 + vy_ * .72); PUN = (gx, gy)
        AS_ = [0, -16, -30, -34, 18, 36, 24, 7]; AE_ = [0, -8, -15, -18, 9, 15, 8, 2]; AW_ = [0, -8, -14, -18, 16, 24, 12, 2]
        TW = [0, -3, -6, -6, 6, 8, 4, 1]; AV = [0, -1, -2, -2, 7, 8, 4, 1]; K = 4
        def rp(pt, c_, a):   # gira um ponto como o PIL (anti-horário na tela, graus)
            r_ = math.radians(a); x, y = pt[0] - c_[0], pt[1] - c_[1]
            return (c_[0] + x * math.cos(r_) + y * math.sin(r_), c_[1] - x * math.sin(r_) + y * math.cos(r_))
        def big(arr): return Image.fromarray(arr).resize((C * K, C * K), Image.NEAREST)
        BE, BA, BS, BC = big(L_esp), big(L_ante), big(L_sup), big(L_corpo)
        def rot(im, a, c_): return im.rotate(a, resample=Image.NEAREST, center=(c_[0] * K, c_[1] * K)) if a else im
        # dobra suave (como pele num esqueleto): cada ponto do braço gira um pouco em cada junta conforme a distância dela;
        # o braço curva no cotovelo e no ombro em vez de se partir em pedaços. A espada fica rígida (peso total).
        def ss(e0, e1, x): x = np.clip((x - e0) / (e1 - e0), 0, 1); return x * x * (3 - 2 * x)
        def Fw(x, y, aS, aE, aW, kb=1.0):
            t_ = ((x - C / 2) * vx_ + (y - C / 2) * vy_) / Lv ** 2; p_ = np.abs((x - C / 2) * vy_ - (y - C / 2) * vx_) / Lv
            if kb != 1: lam = t_ > 1.0; x = np.where(lam, gx + (x - gx) * kb, x); y = np.where(lam, gy + (y - gy) * kb, y)   # espada erguida: vista de cima fica mais curta
            fall = np.where(t_ > 1.0, 1.0, 1 - ss(.5 * Lv, .85 * Lv, p_))
            ws, we, ww = ss(.3, .5, t_) * fall, ss(.58, .8, t_) * fall, ss(.86, 1.0, t_) * fall
            for (cx_, cy_), a, w in ((PUN, aW, ww), (COT, aE, we), (OMB, aS, ws)):
                r_ = np.radians(a) * w; dx, dy = x - cx_, y - cy_; c_, s_ = np.cos(r_), np.sin(r_)
                x, y = cx_ + dx * c_ + dy * s_, cy_ - dx * s_ + dy * c_
            return x, y
        S8 = 8; src8 = np.array(Image.fromarray(a_).resize((C * S8, C * S8), Image.NEAREST)); ys8, xs8 = np.nonzero(src8[..., 3] > 0)
        cor8 = src8[ys8, xs8]; PX, PY = (xs8 + .5) / S8, (ys8 + .5) / S8
        t8 = ((PX - C / 2) * vx_ + (PY - C / 2) * vy_) / Lv ** 2; ordem = np.argsort(t8, kind='stable')   # braço por cima do corpo
        PX, PY, cor8 = PX[ordem], PY[ordem], cor8[ordem]
        def dobrar(aS, aE, aW, kb=1.0):   # espalha cada pixel para onde a dobra leva (8 amostras por pixel: não fura)
            qx, qy = Fw(PX, PY, aS, aE, aW, kb); ix, iy = (qx * K).astype(int), (qy * K).astype(int)
            ok = (ix >= 0) & (iy >= 0) & (ix < C * K) & (iy < C * K); out = np.zeros((C * K, C * K, 4), np.uint8); out[iy[ok], ix[ok]] = cor8[ok]
            return nitido(out, K)
        def cadeia(q, aS, aE, aW): return rp(rp(rp(q, PUN, aW), COT, aE), OMB, aS)
        MEIO = (gx + (tx - gx) * .62, gy + (ty - gy) * .62)
        def braco_em(aS, aE, aW):
            e = rot(BE, aW, PUN); fa = BA.copy(); fa.alpha_composite(e); fa = rot(fa, aE, COT); ar = BS.copy(); ar.alpha_composite(fa); return rot(ar, aS, OMB)
        if MODO == 'golpe':   # golpe vertical: ergue a espada por cima da cabeça (para trás), junta luz e desce cortando à frente
            def dg(T): return -math.degrees(wrap(T - th))
            tras, fren = dg(frente + math.pi * .92 * (1 if sg > 0 else -1) * 0 + math.pi), dg(frente)
            PR = [(0, 0), (tras, .4), (tras, .9), (tras, 1), (fren, .9), (fren, 1.05), (fren, .5), (fren, .15)]; KB = [1, .85, .55, .5, 1, 1, 1, 1]
            for f in range(8):
                A, k_ = PR[f]; aS, aE, aW = A * .6 * k_, A * .25 * k_, A * .15 * k_
                a2 = dobrar(aS, aE, aW, KB[f]); luz = Image.new('RGBA', (C * K, C * K)); de = ImageDraw.Draw(luz)
                tip = cadeia((gx + (tx - gx) * KB[f], gy + (ty - gy) * KB[f]), aS, aE, aW); pun = cadeia((gx, gy), aS, aE, aW)
                if f in (2, 3):   # luz juntando na ponta da espada erguida
                    for rr, al_ in ((22, 50), (14, 110), (8, 200), (4, 255)):
                        rr = rr * (1.25 if f == 3 else 1); de.ellipse([(tip[0] - rr) * K, (tip[1] - rr) * K, (tip[0] + rr) * K, (tip[1] + rr) * K], fill=(255, 226, 120, al_))
                if f in (4, 5, 6):   # lâmina de energia divina descendo à frente
                    al_ = {4: 1, 5: .75, 6: .35}[f]; ex, ey = pun[0] + fx * Ls * 1.6, pun[1] + fy * Ls * 1.6
                    for w_, cor in ((16, (255, 200, 80, int(90 * al_))), (9, (255, 230, 140, int(170 * al_))), (4, (255, 252, 230, int(255 * al_)))):
                        de.line([(pun[0] * K, pun[1] * K), (ex * K, ey * K)], fill=cor, width=w_ * K)
                cel = Image.new('RGBA', (C, C)); AVg = [0, -2, -3, -3, 6, 7, 3, 1][f]
                cel.alpha_composite(transf(Image.fromarray(a2), 0, 1, fx * AVg, fy * AVg)); cel.alpha_composite(luz.resize((C, C), Image.BOX), (int(round(fx * AVg)), int(round(fy * AVg))))
                atk.alpha_composite(cel, (f * C, i * C))
            continue
        for f in range(8):
            sgn = sg; ang = lambda L, u=1.0: (L[3] + (L[f] - L[3]) * u) * sgn
            rastro = Image.new('RGBA', (C * K, C * K))
            if f in (4, 5, 6):   # rastro: segue o caminho de verdade da ponta, do preparo até agora
                de = ImageDraw.Draw(rastro); alfa = {4: 1, 5: .7, 6: .3}[f]; nn = 40; prev = None
                for jj in range(nn + 1):
                    u = jj / nn; aS, aE, aW = ang(AS_, u), ang(AE_, u), ang(AW_, u)
                    pt, pm = cadeia((tx, ty), aS, aE, aW), cadeia(MEIO, aS, aE, aW)
                    if prev:
                        cor = (255, 250, 235, int(235 * alfa * u)) if u > .6 else (255, 190, 110, int(170 * alfa * u))
                        de.polygon([(prev[0][0] * K, prev[0][1] * K), (pt[0] * K, pt[1] * K), (pm[0] * K, pm[1] * K), (prev[1][0] * K, prev[1][1] * K)], fill=cor)
                    prev = (pt, pm)
            a2 = dobrar(AS_[f] * sgn, AE_[f] * sgn, AW_[f] * sgn)
            ra = rastro.rotate(TW[f] * sgn, resample=Image.BICUBIC, center=(C * K / 2, C * K / 2), translate=(fx * AV[f] * K, fy * AV[f] * K)).resize((C, C), Image.BOX)
            cel = Image.new('RGBA', (C, C)); cel.alpha_composite(ra); cel.alpha_composite(transf(Image.fromarray(a2), TW[f] * sgn, 1, fx * AV[f], fy * AV[f]))
            atk.alpha_composite(cel, (f * C, i * C))
        continue
    if MODO in ('espada', 'martelo'):
        r, th = ponta(corpo[i], i); d = wrap(th - frente)
        sg = (1 if d > 0 else -1) if abs(d) > .35 else (1 if i in (0, 2) else -1)
        GI = [0, -14, -30, -34, 30, 40, 18, 5]; AV = [0, -2, -4, -4, 8, 9, 5, 2]; SC = [1, 1, .985, .97, 1.05, 1.035, 1.01, 1]
        lim = max(.25, min(1, (C / 2 - 3 - r) / 9)); AV = [v * lim for v in AV]   # arma comprida: avança menos para não sair da célula
        quad = []
        for f in range(8):
            quad.append(transf(corpo[i], GI[f] * sg, SC[f], fx * AV[f], fy * AV[f]))
        for f in range(8):
            c = Image.new('RGBA', (C, C))
            if f in (4, 5, 6):   # rastro da ponta da arma, do preparo até aqui
                a0 = th - math.radians(GI[3] * sg); a1 = th - math.radians(GI[f] * sg)
                cx, cy = C / 2 + fx * AV[f], C / 2 + fy * AV[f]; n = 24; alfa = {4: 1, 5: .65, 6: .3}[f]
                K = 4; t = Image.new('RGBA', (C * K, C * K)); dd = ImageDraw.Draw(t)
                for j in range(n):
                    u = j / (n - 1); a = a0 + (a1 - a0) * u; w = 2 * K
                    rr0, rr1 = r * (.92 - .22 * u), min(r * .98, C / 2 - 2)
                    x0, y0 = (cx + math.cos(a) * rr0) * K, (cy + math.sin(a) * rr0) * K; x1, y1 = (cx + math.cos(a) * rr1) * K, (cy + math.sin(a) * rr1) * K
                    cor = (255, 250, 225, int(200 * alfa * u)) if u > .6 else (255, 214, 120, int(160 * alfa * u))
                    dd.line([(x0, y0), (x1, y1)], fill=cor, width=int(w))
                c.alpha_composite(t.resize((C, C), Image.BOX))
            c.alpha_composite(quad[f])
            if MODO == 'martelo' and f == 4:   # estrela de impacto na ponta do martelo
                a = th - math.radians(GI[4] * sg); x0, y0 = C / 2 + fx * AV[4] + math.cos(a) * r * .9, C / 2 + fy * AV[4] + math.sin(a) * r * .9
                dd = ImageDraw.Draw(c)
                for k in range(8):
                    an = k * math.pi / 4; L = 10 if k % 2 == 0 else 5
                    dd.line([(x0, y0), (x0 + math.cos(an) * L, y0 + math.sin(an) * L)], fill=(255, 236, 150, 255), width=2)
                dd.ellipse([x0 - 3, y0 - 3, x0 + 3, y0 + 3], fill=(255, 255, 255, 255))
            atk.alpha_composite(c, (f * C, i * C))
    else:   # magia / arco: corpo por cima do ataque antigo
        if MODO == 'magia': GI = [0, -3, -6, -7, 6, 5, 2, 0]; AV = [0, -1, -2, -2, 2, 2, 1, 0]; SC = [1, 1, .985, .97, 1.05, 1.03, 1.01, 1]
        else: GI = [0, -2, -4, -5, 3, 2, 1, 0]; AV = [0, -1, -2, -3, 2, 1, 0, 0]; SC = [1, 1, .99, .985, 1.02, 1.01, 1, 1]
        sg = 1 if i in (0, 2) else -1
        for f in range(8):
            q = atk_old.crop((f * C, i * C, f * C + C, i * C + C))
            atk.alpha_composite(transf(q, GI[f] * sg, SC[f], fx * AV[f], fy * AV[f]), (f * C, i * C))
if MODO == 'golpe': atk.save(f'{IMG}/{PRE}_golpe.png')
else: walk.save(f'{IMG}/{PRE}_walk.png'); atk.save(f'{IMG}/{PRE}_attack.png'); print('ok', PRE, MODO, C)
