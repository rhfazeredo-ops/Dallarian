"""Xamã Gor (garras): UMA vista de cima do dono -> xam_idle/walk/attack (garra direita)/garra (esquerda)/raio (magia: braços à frente com faísca).
Os braços dobram no ombro e no cotovelo como pele em esqueleto, na resolução cheia da arte, e só então cada quadro é reduzido (todos iguais ao
parado: nada borrado), sempre com a mesma paleta de 48 cores. Uso: python3 gpt/xama.py [F]"""
import sys, math, numpy as np
from PIL import Image, ImageDraw
from scipy import ndimage
sys.path.insert(0, 'gpt'); import pes
INK = pes.INK
F = float(sys.argv[1]) if len(sys.argv) > 1 else .052; C = 176; PRE = 'xam'; REF = 'ref/herois/xama_cima.png'
a = np.array(Image.open(REF).convert('RGB')).astype(int); r, g, b = a[..., 0], a[..., 1], a[..., 2]; H, W = r.shape
fundo = (g > 170) & (r < 100) & (b < 100) & (g - r > 100); fig = ~fundo
lf, nf = ndimage.label(fig); tf = ndimage.sum(fig, lf, range(1, nf + 1)); fig = np.isin(lf, 1 + np.nonzero(tf > 2000)[0])
bd = ndimage.binary_dilation(~fig, iterations=3) & fig; g = np.where(bd, np.minimum(g, np.maximum(r, b)), g)
RGB = np.dstack([r, g, b]).astype(np.uint8)
# polígonos dos braços (o que fica embaixo da ombreira) e as juntas
def poli(p): m = Image.new('L', (W, H)); ImageDraw.Draw(m).polygon(p, fill=1); return np.array(m) > 0
ESQ = dict(m=poli([(0, 1023), (0, 600), (290, 530), (372, 500), (420, 548), (470, 598), (520, 606), (500, 660), (470, 1023)]) & fig, o=(475, 545), c=(350, 665), pontas=[(188, 975), (236, 1000)], mao=(300, 830))
DIR = dict(m=poli([(1040, 300), (1535, 300), (1535, 1023), (1030, 1023), (1030, 470)]) & fig, o=(1000, 390), c=(1120, 430), pontas=[(1300, 722), (1340, 694)], mao=(1270, 520))
CORPO = fig & ~ESQ['m'] & ~DIR['m']
CX, CY = 742, 470; S = 2000   # quadro quadrado com o corpo no centro
def gira(x, y, c, ang): t = np.radians(ang); dx, dy = x - c[0], y - c[1]; return c[0] + dx * np.cos(t) - dy * np.sin(t), c[1] + dx * np.sin(t) + dy * np.cos(t)
def ss(e0, e1, x): x = np.clip((x - e0) / (e1 - e0), 0, 1); return x * x * (3 - 2 * x)
def dobra(x, y, B, ao, ac):
    d = np.hypot(x - B['o'][0], y - B['o'][1]); L = math.hypot(B['c'][0] - B['o'][0], B['c'][1] - B['o'][1])
    x, y = gira(x, y, B['c'], ac * ss(L * .8, L * 1.3, d)); return gira(x, y, B['o'], ao * ss(0, 60, d))
PT = {k: np.nonzero(m)[::-1] for k, m in (('e', ESQ['m']), ('d', DIR['m']), ('c', CORPO))}
def pose(eo=0, ec=0, do=0, dc=0, giro=0, sc=1.0):
    out = np.zeros((S, S, 4), np.uint8)
    for k in ('e', 'd', 'c'):   # braços por baixo da ombreira
        x, y = PT[k]; cor = RGB[y, x]; X, Y = x.astype(float), y.astype(float)
        if k == 'e': X, Y = dobra(X, Y, ESQ, eo, ec)
        if k == 'd': X, Y = dobra(X, Y, DIR, do, dc)
        X, Y = gira(X, Y, (CX, CY), giro); X, Y = (X - CX) * sc + S / 2, (Y - CY) * sc + S / 2
        cam = np.zeros((S, S, 4), np.uint8)
        for ox, oy in ((0, 0), (1, 0), (0, 1), (1, 1)):
            ix, iy = (X + ox).astype(int), (Y + oy).astype(int); ok = (ix >= 0) & (iy >= 0) & (ix < S) & (iy < S); cam[iy[ok], ix[ok], :3] = cor[ok]; cam[iy[ok], ix[ok], 3] = 255
        m = cam[..., 3] > 0; out[m] = cam[m]
    return out
def ponto(B, p, eo, ec, giro, lado):
    x, y = dobra(np.array([float(p[0])]), np.array([float(p[1])]), B, eo, ec); x, y = gira(x, y, (CX, CY), giro); return (float(x[0]) - CX) * F, (float(y[0]) - CY) * F
KS = (0, 3, 1, 2); FW = [(0, 1), (-1, 0), (1, 0), (0, -1)]
def virar(x, y, ri): return [(x, y), (-y, x), (y, -x), (-x, -y)][ri]   # mesmo giro do np.rot90(KS)
def cor_fixa():
    p = pose(); n = round(S * F); A = np.array(Image.fromarray(p[..., :3]).resize((n, n), Image.BOX)); k = np.array(Image.fromarray(p[..., 3]).resize((n, n), Image.BOX)) > 250
    return Image.fromarray(A[k][None]).quantize(56, method=Image.Quantize.MEDIANCUT)
PAL = cor_fixa()
def reduz(arr, ri):
    sp = Image.fromarray(np.rot90(arr, KS[ri]).copy()); n = round(S * F / 2) * 2; al = np.array(sp.resize((n, n), Image.BOX, box=(0, 0, S, S)))
    A = np.array(sp).astype(float); k = A[..., 3:] / 255; pre = np.array(Image.fromarray((A[..., :3] * k).astype(np.uint8)).resize((n, n), Image.BOX)).astype(float); sa = al[..., 3] / 255.
    rgb = np.clip(pre / np.maximum(sa[..., None], 1e-3), 0, 255).astype(np.uint8); op = sa > .5
    q = np.array(Image.fromarray(rgb).quantize(palette=PAL, dither=0).convert('RGB')); out = np.zeros((n, n, 4), np.uint8); out[op, :3] = q[op]; out[op, 3] = 255
    p = np.pad(op, 1); e = ~op & (p[:-2, 1:-1] | p[2:, 1:-1] | p[1:-1, :-2] | p[1:-1, 2:]); out[e, :3] = INK[:3]; out[e, 3] = 255
    return Image.fromarray(out)
def cel(sp, dx=0, dy=0): c = Image.new('RGBA', (C, C)); c.paste(sp, (C // 2 - sp.width // 2 + round(dx), C // 2 - sp.height // 2 + round(dy))); return c
# ---- pés
BOT = pes.pe(cal=(92, 56, 34), bot=(120, 74, 42)); base = [cel(reduz(pose(), i)) for i in range(4)]
def alcance(i):
    m = ndimage.binary_erosion(np.array(base[i])[..., 3] > 0, iterations=2); fx, fy = FW[i]; rr = []
    for l in (-5, 5):
        par = []
        for sg in (1, -1):
            best = 0
            for t in range(1, 60):
                x, y = round(C / 2 - fy * l + fx * t * sg), round(C / 2 + fx * l + fy * t * sg)
                if m[y, x]: best = t
            par.append(min(best, 20))
        rr.append(par)
    return rr
RE = [alcance(i) for i in range(4)]
def pes_em(i, fa):
    L = Image.new('RGBA', (C, C)); fx, fy = FW[i]; p = BOT.rotate(pes.ROTA[i], resample=Image.NEAREST, expand=True)
    for k, l in enumerate((-5, 5)):
        s = math.sin(fa + k * math.pi); fr, bk = RE[i][k]; t = s * (fr + 1) if s > 0 else s * max(0, bk - 4); x, y = C / 2 - fy * l + fx * t, C / 2 + fx * l + fy * t
        L.alpha_composite(p, (round(x - p.width / 2), round(y - p.height / 2)))
    return L
def folha(n): return Image.new('RGBA', (C * n, C * 4))
def poe(f_, c, f, i): f_.alpha_composite(c, (f * C, i * C))
idle, walk = folha(6), folha(12)
for f in range(6):
    s = math.sin(f / 6 * 2 * math.pi); P_ = pose(-2.5 * s, -2 * s, 2.5 * s, 2 * s, 0, 1 + .006 * s)
    for i in range(4): poe(idle, cel(reduz(P_, i)), f, i)
for f in range(12):
    fa = f / 12 * 2 * math.pi; s = math.sin(fa); P_ = pose(-9 * s, -6 * s, -9 * s, -6 * s, -3 * s, 1 + .012 * math.cos(2 * fa))
    for i in range(4):
        c = pes_em(i, fa); fx, fy = FW[i]; c.alpha_composite(cel(reduz(P_, i), -fy * 1.2 * s, fx * 1.2 * s)); poe(walk, c, f, i)
# ---- garras: preparo (abre o braço e torce), talho para dentro com 3 riscos das pontas, volta
OM = [0, -14, -30, -36, 46, 68, 34, 9]; CO = [0, -6, -14, -18, 24, 34, 16, 4]; TO = [0, -4, -9, -10, 10, 14, 6, 1]; AV = [0, -1, -3, -3, 8, 9, 5, 2]; OU = [0, 3, 6, 8, -12, -14, -7, -2]
def garra(lado):
    out = folha(8); sg = 1 if lado == 'd' else -1; B = DIR if lado == 'd' else ESQ
    # o braço esquerdo da arte já está mais à frente: o talho dele abre mais no preparo
    for f in range(8):
        o, c_, t = OM[f] * sg, CO[f] * sg, TO[f] * sg; u = OU[f] * sg
        P_ = pose(o, c_, -u * 0 + u, 0, t) if lado == 'e' else pose(u, 0, o, c_, t)
        for i in range(4):
            fx, fy = FW[i]; cl = Image.new('RGBA', (C, C))
            cl.alpha_composite(cel(reduz(P_, i), fx * AV[f], fy * AV[f]))
            if f in (4, 5, 6):
                K = 4; T = Image.new('RGBA', (C * K, C * K)); dd = ImageDraw.Draw(T); al = {4: 1, 5: .75, 6: .35}[f]; p0, p1 = B['pontas']; mid = ((p0[0] + p1[0]) / 2, (p0[1] + p1[1]) / 2)
                for q, p in enumerate((p0, mid, p1)):
                    ant = None; N = 30
                    for j in range(N + 1):
                        v = j / N; w = lambda L: (L[3] + (L[f] - L[3]) * v) * sg
                        x, y = ponto(B, p0, w(OM), w(CO), w(TO), lado); x, y = x * (.72, .89, 1.06)[q], y * (.72, .89, 1.06)[q]; x, y = virar(x, y, i); x, y = (C / 2 + fx * AV[f] + x) * K, (C / 2 + fy * AV[f] + y) * K
                        if ant: cor = (235, 255, 255, int(245 * al)) if v > .62 else (70, 220, 235, int(200 * al * v)); dd.line([ant, (x, y)], fill=cor, width=max(2, round((1 + 2.2 * v) * K * .75)))
                        ant = (x, y)
                cl.alpha_composite(T.resize((C, C), Image.BOX))
            poe(out, cl, f, i)
    return out
# ---- magia: abre os braços, junta faíscas nas garras e joga as mãos à frente
def raio():
    out = folha(8); E = [0, 8, 18, 22, -34, -30, -14, -3]; D = [0, -8, -16, -20, 34, 30, 14, 3]; AVr = [0, -1, -2, -2, 4, 4, 2, 0]; LZ = [0, .4, .8, 1.1, 1.3, .9, .4, 0]; rs = np.random.RandomState(5)
    for f in range(8):
        P_ = pose(E[f], E[f] * .4, D[f], D[f] * .4, 0, [1, 1, .99, .98, 1.03, 1.02, 1.01, 1][f]); raios = [[rs.uniform(0, 6.28), rs.uniform(6, 11), rs.uniform(-3, 3)] for _ in range(10)]
        for i in range(4):
            fx, fy = FW[i]; cl = cel(reduz(P_, i), fx * AVr[f], fy * AVr[f]); dd = ImageDraw.Draw(cl)
            if LZ[f]:
                for h, (B, o) in enumerate(((ESQ, E[f]), (DIR, D[f]))):
                    x, y = ponto(B, B['pontas'][0], o, o * .4, 0, ''); x, y = virar(x, y, i); x, y = C / 2 + x + fx * AVr[f], C / 2 + y + fy * AVr[f]; R_ = 5 * LZ[f] * F / .068
                    br = Image.new('RGBA', (C, C)); bd_ = ImageDraw.Draw(br); bd_.ellipse([x - R_ * 1.8, y - R_ * 1.8, x + R_ * 1.8, y + R_ * 1.8], fill=(30, 190, 235, 80)); bd_.ellipse([x - R_, y - R_, x + R_, y + R_], fill=(110, 235, 255, 190)); bd_.ellipse([x - R_ * .45, y - R_ * .45, x + R_ * .45, y + R_ * .45], fill=(245, 255, 255, 255)); cl.alpha_composite(br); dd = ImageDraw.Draw(cl)
                    for an, L, q in raios[h * 5:h * 5 + 5]:
                        L *= LZ[f]; mx, my = x + math.cos(an) * L * .5 - math.sin(an) * q, y + math.sin(an) * L * .5 + math.cos(an) * q; dd.line([(x, y), (mx, my), (x + math.cos(an) * L, y + math.sin(an) * L)], fill=(190, 250, 255, 255), width=1)
            poe(out, cl, f, i)
    return out
for n, im in (('idle', idle), ('walk', walk), ('attack', garra('d')), ('garra', garra('e')), ('raio', raio())): im.save(f'dist/img/{PRE}_{n}.png')
print('ok', F, base[0].getbbox())
