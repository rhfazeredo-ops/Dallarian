"""Temas das 11 dungeons novas (estilo WoW: cada uma um bioma). Usado por dungeon.py.
Cada tema: cores do chão, da rocha e do breu, desenho extra no piso (lajotas, lava, gelo, teias...) e enfeites dos salões
(sprites feitos aqui em código, vista de cima, com luzes). Os salões são gerados pela semente (caminho da entrada até o chefe)."""
import math
import numpy as np
from scipy import ndimage
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'city'))
import pixelart as px
C = px.C


def gerar_saloes(seed, n=8):
    """Salões em fila da esquerda (entrada) para a direita (chefe), subindo e descendo; 2 atalhos e 3 becos."""
    rng = np.random.default_rng(seed); xs = np.linspace(70, 470, n - 1); S = []
    y = 290
    for i, x in enumerate(xs):
        if i: y = int(np.clip(y + rng.choice([-1, 1]) * rng.integers(70, 140), 70, 290))
        S.append((int(x + rng.integers(-15, 15)), y, int(rng.integers(40, 54)), int(rng.integers(30, 42)), 'entrada' if i == 0 else ('acamp' if i % 3 == 2 else 'sala')))
    S.append((545, int(np.clip(y + rng.integers(-40, 40), 110, 250)), 50, 70, 'chefe'))
    extras = [(1, 3), (3, 5)] if n >= 7 else []
    def bec(i):   # beco curto saindo do salão i para cima ou para baixo (onde houver espaço)
        x, y = S[i][0], S[i][1]; d = 1 if y < 180 else -1; return (i, int(x + rng.integers(-30, 30)), int(np.clip(y + d * rng.integers(75, 100), 30, 330)))
    becos = [bec(2), bec(4), bec(5)]
    return S, list(range(n)), extras, becos


def _cfg(nome, lvl, cont, seed, tema, chao, rocha, breu, mobs, chefe, luz):
    S, cam, ex, bc = gerar_saloes(seed)
    return dict(nome=nome, lvl=lvl, cont=cont, seed=seed, tema=tema, saloes=S, caminho=cam, extras=ex, becos=bc, chao=chao,
                rocha=[C(*rocha[0]), C(*rocha[1]), C(*rocha[2]), C(*rocha[3])], breu=breu, mobs=mobs, chefe=chefe, luz=luz)


DUNGEONS_NOVAS = {
  'tecela': _cfg('Ninho da Tecelã', '11-14', 'aldren', 71, 'tecela', (78, 66, 70), [(44, 36, 46), (66, 56, 68), (88, 76, 90), (112, 100, 114)], (10, 8, 14),
                 [('dg_aranha_tecela', 26), ('dg_aranha_cuspidora', 16), ('dg_aranha_filhote', 26), ('dg_escorpiao_caverna', 14)], 'dgb_tecela', (170, 120, 255)),
  'templo': _cfg('Templo Afundado', '16-19', 'aldren', 72, 'templo', (78, 96, 80), [(40, 58, 52), (60, 82, 72), (84, 108, 94), (110, 136, 118)], (8, 16, 18),
                 [('dg_lodo_templo', 24), ('dg_serpente_templo', 22), ('dg_sacerdote_lodo', 14), ('dg_enguia_templo', 16)], 'dgb_templo', (90, 230, 210)),
  'abadia': _cfg('Abadia Profanada', '21-24', 'aldren', 73, 'abadia', (120, 112, 108), [(52, 48, 56), (76, 70, 80), (100, 94, 104), (128, 120, 130)], (12, 8, 16),
                 [('dg_cultista', 24), ('dg_conjurador', 14), ('dg_monge_esqueleto', 22), ('dg_espectro_abadia', 16)], 'dgb_abadia', (255, 170, 80)),
  'inverno': _cfg('Salões do Inverno', '26-29', 'aldren', 74, 'inverno', (196, 214, 228), [(90, 110, 140), (120, 144, 176), (156, 180, 208), (196, 216, 236)], (10, 16, 28),
                 [('dg_elemental_gelo', 22), ('dg_golem_inverno', 14), ('dg_lobo_inverno', 24), ('dg_espirito_gelo', 14)], 'dgb_inverno', (150, 220, 255)),
  'forja': _cfg('Forja de Brasa', '28-31', 'aldren', 75, 'forja', (70, 58, 56), [(40, 32, 32), (62, 50, 48), (86, 70, 66), (112, 92, 86)], (16, 8, 6),
                 [('dg_ferreiro', 22), ('dg_golem_brasa', 14), ('dg_salamandra_forja', 22), ('dg_atirador_brasa', 14)], 'dgb_forja', (255, 120, 40)),
  'coral': _cfg('Grutas de Coral', '33-36', 'aldren', 76, 'coral', (176, 160, 126), [(60, 84, 96), (84, 112, 124), (110, 140, 150), (140, 172, 178)], (6, 14, 24),
                 [('dg_naga', 24), ('dg_naga_feiticeira', 14), ('dg_caranguejo_abissal', 20), ('dg_enguia_coral', 16)], 'dgb_coral', (80, 220, 230)),
  'colmeia': _cfg('Colmeia dos Esporos', '38-41', 'aldren', 77, 'colmeia', (92, 74, 92), [(50, 40, 56), (72, 58, 80), (96, 78, 104), (122, 100, 130)], (12, 8, 14),
                 [('dg_fungoide', 26), ('dg_fungoide_cristal', 16), ('dg_planta_esporo', 16), ('dg_lodo_esporo', 18)], 'dgb_colmeia', (150, 255, 120)),
  'tumba': _cfg('Tumba de Vidro', '42-45', 'aldren', 78, 'tumba', (196, 170, 120), [(110, 86, 56), (140, 112, 74), (170, 140, 96), (204, 176, 126)], (16, 12, 8),
                 [('dg_mumia', 26), ('dg_escaravelho_tumba', 20), ('dg_guardiao_areia', 14), ('dg_sacerdote_tumba', 14)], 'dgb_tumba', (255, 200, 90)),
  'santuario': _cfg('Santuário de Cristal', '46-49', 'aldren', 79, 'santuario', (150, 136, 176), [(70, 60, 100), (98, 86, 136), (130, 116, 170), (170, 156, 206)], (10, 8, 20),
                 [('dg_golem_cristal', 16), ('dg_elemental_prisma', 22), ('dg_cogumelo_prisma', 20), ('dg_escaravelho_prisma', 18)], 'dgb_santuario', (200, 150, 255)),
  'necropole': _cfg('Necrópole dos Ossos', '52-55', 'aldren', 80, 'necropole', (86, 86, 82), [(42, 44, 42), (62, 64, 60), (86, 88, 82), (112, 114, 106)], (8, 10, 8),
                 [('dg_esqueleto_guerreiro', 26), ('dg_esqueleto_arqueiro', 16), ('dg_draco_ossos', 12), ('dg_espectro_osso', 18)], 'dgb_necropole', (120, 255, 140)),
  'cidadela': _cfg('Cidadela da Tempestade', '58-60', 'aldren', 81, 'cidadela', (120, 128, 150), [(54, 60, 84), (76, 84, 112), (100, 110, 140), (132, 142, 172)], (14, 18, 40),
                 [('dg_elemental_raio', 22), ('dg_draco_raio', 12), ('dg_fragmento_raio', 22), ('dg_espectro_raio', 16)], 'dgb_cidadela', (255, 240, 120)),
}


# ------------------------------------------------------------------ piso (desenho extra no chão)
def piso(D, img, chao, NH, NW):
    t = D['tema']; rng = np.random.default_rng(D['seed'] + 9); yy, xx = np.mgrid[0:NH, 0:NW]
    if t in ('abadia', 'tumba', 'cidadela'):   # lajotas
        a, b = (12, 9) if t != 'cidadela' else (16, 16)
        jun = ((xx % a) == 0) | ((yy % b) == 0) if t == 'cidadela' else (((xx + (yy // b) * (a // 2)) % a) == 0) | ((yy % b) == 0)
        m = chao & jun; img[m] = (img[m] * .7).astype(np.uint8)
        if t == 'cidadela':   # runa central azul em cada laje grande
            r = chao & ((xx % a) == a // 2) & ((yy % b) == b // 2); img[r] = (140, 190, 255)
    if t == 'inverno':   # placas de gelo brilhante
        n = px.smooth_noise(NH, NW, 30, D['seed']) ; m = chao & (n > .58); img[m] = np.clip(img[m].astype(int) + (-20, 0, 20), 0, 255).astype(np.uint8)
        m2 = chao & (np.abs(n - .58) < .006); img[m2] = (240, 250, 255)
    if t in ('forja', 'covil'):   # rachaduras de lava
        n = px.smooth_noise(NH, NW, 22, D['seed']); m = chao & (np.abs(n - .5) < .012); img[m] = (255, 120, 30)
        m2 = chao & (np.abs(n - .5) < .024) & ~m; img[m2] = (150, 50, 20)
    if t == 'templo' or t == 'coral':   # poças rasas
        n = px.smooth_noise(NH, NW, 36, D['seed'] + 3); m = chao & (n > .66)
        cor = np.array((40, 110, 120) if t == 'templo' else (50, 130, 150)); img[m] = ((img[m] * .45) + cor * .55).astype(np.uint8)
        b = m & ~ndimage.binary_erosion(m, iterations=1); img[b] = (150, 220, 220)
    if t == 'tecela':   # fios de teia pelo chão
        for _ in range(260):
            y, x = np.argwhere(chao)[rng.integers(chao.sum())]; a = rng.uniform(0, 6.28); L = rng.integers(10, 30)
            for s in range(L):
                X, Y = int(x + math.cos(a) * s), int(y + math.sin(a) * s)
                if 0 <= X < NW and 0 <= Y < NH and chao[Y, X]: img[Y, X] = np.clip(img[Y, X].astype(int) + 60, 0, 255)
    if t == 'colmeia':   # manchas de musgo luminoso
        n = px.smooth_noise(NH, NW, 18, D['seed'] + 5); m = chao & (n > .68); img[m] = np.clip(img[m].astype(int) + (0, 40, 10), 0, 255).astype(np.uint8)
    if t == 'necropole':   # terra de cova
        n = px.smooth_noise(NH, NW, 26, D['seed'] + 6); m = chao & (n > .64); img[m] = (img[m] * .75).astype(np.uint8)
    if t == 'santuario':   # veios de cristal
        n = px.smooth_noise(NH, NW, 20, D['seed'] + 7); m = chao & (np.abs(n - .52) < .01); img[m] = (220, 190, 255)


# ------------------------------------------------------------------ sprites (vista de cima, contorno escuro)
def _contorno(o, cor=(24, 18, 24)):
    m = o[..., 3] > 0; e = m & ~ndimage.binary_erosion(m, iterations=1); o[e, :3] = cor; return o

def blob(w, h, cor, luz=None, seed=0, sombra=.7):
    o = np.zeros((h, w, 4), np.uint8); y, x = np.mgrid[0:h, 0:w]; cx, cy = (w - 1) / 2, (h - 1) / 2
    m = ((x - cx) / (w / 2)) ** 2 + ((y - cy) / (h / 2)) ** 2 <= 1; o[m, 3] = 255; o[m, :3] = cor
    lit = m & ((x - cx) + (y - cy) < -(w + h) * .12); o[lit, :3] = luz if luz is not None else np.clip(np.array(cor) + 40, 0, 255)
    dk = m & ((x - cx) + (y - cy) > (w + h) * .2); o[dk, :3] = (np.array(cor) * sombra).astype(np.uint8)
    return _contorno(o)

def pilar(R, cor, quebrado=False, seed=0):
    o = blob(2 * R + 1, 2 * R + 1, cor); y, x = np.mgrid[0:2 * R + 1, 0:2 * R + 1] - R; r = np.hypot(x, y)
    o[(np.abs(r - R * .6) < .7) & (o[..., 3] > 0), :3] = (np.array(cor) * .75).astype(np.uint8)
    if quebrado:
        rng = np.random.default_rng(seed); cr = (np.abs(x * math.sin(rng.uniform(0, 3)) - y * math.cos(rng.uniform(0, 3))) < .8) & (r < R - 1); o[cr, :3] = (40, 34, 36)
    return o

def cristal(h, cor, seed=0):
    rng = np.random.default_rng(seed); w = h; o = np.zeros((h, w, 4), np.uint8)
    for k in range(rng.integers(3, 6)):
        a = rng.uniform(0, 6.28); L = rng.uniform(.35, .5) * h; cx, cy = w / 2, h / 2
        for s in np.linspace(0, L, 30):
            wd = max(.6, (1 - s / L) * h * .12); X, Y = cx + math.cos(a) * s, cy + math.sin(a) * s
            y0, y1, x0, x1 = int(max(0, Y - wd)), int(min(h, Y + wd + 1)), int(max(0, X - wd)), int(min(w, X + wd + 1))
            o[y0:y1, x0:x1, :3] = cor; o[y0:y1, x0:x1, 3] = 255
            o[int(min(h - 1, max(0, Y))), int(min(w - 1, max(0, X))), :3] = np.clip(np.array(cor) + 90, 0, 255)
    return _contorno(o)

def teia(R):
    s = 2 * R + 1; o = np.zeros((s, s, 4), np.uint8); y, x = np.mgrid[0:s, 0:s] - R; r = np.hypot(x, y); a = np.arctan2(y, x)
    m = (r <= R) & ((np.abs(((a / (2 * np.pi) * 10) % 1) - .5) > .45) | (np.abs((r % 6) - 3) < .5))
    o[m, :3] = (220, 220, 230); o[m, 3] = 170; return o

def casulo(w=9, h=13): o = blob(w, h, (226, 222, 214)); o[2:-2:3, 2:-2, :3] = (180, 176, 170); return _contorno(o)

def tumulo(): o = np.zeros((12, 14, 4), np.uint8); o[2:, :, 3] = 255; o[2:, :, :3] = (120, 120, 126); o[:3, 2:-2, 3] = 255; o[:3, 2:-2, :3] = (140, 140, 146); o[4:6, 6:8, :3] = (70, 70, 76); o[3:9, 6:8, :3] = (80, 80, 86); o[5:7, 4:10, :3] = (80, 80, 86); return _contorno(o)

def caixao(cor=(110, 72, 40), ouro=None):
    o = np.zeros((26, 12, 4), np.uint8); y, x = np.mgrid[0:26, 0:12]; m = (np.abs(x - 5.5) <= 3 + np.minimum(y, 25 - y) * .25); o[m, 3] = 255; o[m, :3] = cor
    if ouro: o[m & ((y == 6) | (y == 19)), :3] = ouro; o[m & (np.abs(x - 5.5) < 1) & (y > 6) & (y < 19), :3] = ouro
    return _contorno(o)

def banco(): o = np.zeros((8, 30, 4), np.uint8); o[..., 3] = 255; o[..., :3] = (110, 72, 42); o[2, 1:-1, :3] = (140, 96, 56); o[5, 1:-1, :3] = (90, 58, 32); return _contorno(o)

def bigorna(): o = np.zeros((9, 16, 4), np.uint8); o[1:8, 2:14, 3] = 255; o[1:8, 2:14, :3] = (70, 70, 80); o[3:6, 0:16, 3] = 255; o[3:6, 0:16, :3] = (90, 90, 100); o[2, 3:13, :3] = (130, 130, 140); return _contorno(o)

def cogumelo(R, cor, pinta=(240, 236, 220)):
    o = blob(2 * R + 1, 2 * R + 1, cor); rng = np.random.default_rng(R); y, x = np.mgrid[0:2 * R + 1, 0:2 * R + 1]
    for _ in range(max(3, R // 2)):
        cx, cy, rr = rng.integers(2, 2 * R - 1), rng.integers(2, 2 * R - 1), rng.uniform(1, R * .25)
        m = (np.hypot(x - cx, y - cy) <= rr) & (o[..., 3] > 0); o[m, :3] = pinta
    return _contorno(o)

def coral(cor, seed):
    rng = np.random.default_rng(seed); o = np.zeros((18, 18, 4), np.uint8)
    for k in range(5):
        a = rng.uniform(0, 6.28); L = rng.uniform(5, 8)
        for s in np.linspace(0, L, 14):
            X, Y = int(9 + math.cos(a) * s + math.sin(s) * 1.2), int(9 + math.sin(a) * s)
            o[max(0, Y - 1):Y + 2, max(0, X - 1):X + 2, :3] = cor; o[max(0, Y - 1):Y + 2, max(0, X - 1):X + 2, 3] = 255
        o[min(17, int(9 + math.sin(a) * L)), min(17, int(9 + math.cos(a) * L)), :3] = np.clip(np.array(cor) + 70, 0, 255)
    return _contorno(o)

def ossos(seed):
    rng = np.random.default_rng(seed); o = np.zeros((14, 14, 4), np.uint8)
    for _ in range(4):
        a = rng.uniform(0, 3.14); cx, cy = rng.integers(4, 10, 2)
        for s in range(-4, 5):
            X, Y = int(cx + math.cos(a) * s), int(cy + math.sin(a) * s)
            if 0 <= X < 14 and 0 <= Y < 14: o[Y, X] = (226, 220, 200, 255)
    if rng.random() < .5: o[5:9, 5:9] = (232, 226, 206, 255); o[6, 6] = o[6, 8] = (30, 26, 24, 255)
    return _contorno(o, (70, 62, 52))

def urna(cor=(176, 120, 60)): o = blob(9, 9, cor); o[3:6, 3:6, :3] = (40, 28, 20); return o

def vela(): o = np.zeros((5, 5, 4), np.uint8); o[1:4, 1:4] = (236, 226, 200, 255); o[2, 2] = (255, 210, 90, 255); return o

def braseiro(R=7): return px.fogueira(R)

def poste_raio():
    o = pilar(5, (110, 116, 130)); o[4:7, 4:7, :3] = (255, 240, 140); return o


# ------------------------------------------------------------------ enfeites dos salões
def decorar(D, g):
    t = D['tema']; rng = g['rng']; poe, livre, luzes, cols, chao, occ = g['poe'], g['livre'], g['luzes'], g['cols'], g['chao'], g['occ']
    luz = list(D['luz'])
    def espalhar(gerar, n, x, y, rx, ry, dmin=.15, dmax=.85, colide=True, luzr=0, luzc=None, cima=False, borda=False):
        for _ in range(n):
            a = rng.uniform(0, 6.28); d = rng.uniform(.9, .98) if borda else rng.uniform(dmin, dmax); spr = gerar()
            X2, Y2 = int(x + math.cos(a) * rx * d - spr.shape[1] / 2), int(y + math.sin(a) * ry * d - spr.shape[0] / 2)
            if livre(X2, Y2, spr.shape[0], spr.shape[1], 2):
                poe(spr, X2, Y2, colide, cima, .3)
                if colide: cols.append([X2 * 2 + spr.shape[1], Y2 * 2 + spr.shape[0], 10])
                if luzr: luzes.append([(X2 + spr.shape[1] // 2) * 2, (Y2 + spr.shape[0] // 2) * 2, luzr, list(luzc or luz), 1])
    k = [0]
    def sd(): k[0] += 1; return int(D['seed'] * 100 + k[0])
    for (x, y, rx, ry, tp) in g['saloes']:
        big = tp == 'chefe'
        # luz central de cada salão (a dungeon é escura) — no chefe, braseiros/fonte maior
        if t in ('abadia', 'necropole', 'tumba'): espalhar(vela, 10, x, y, rx, ry, colide=False, luzr=80, luzc=luz, borda=True)
        if t == 'tecela':
            espalhar(lambda: teia(int(rng.integers(10, 18))), 4, x, y, rx, ry, colide=False, borda=True)
            espalhar(casulo, 6, x, y, rx, ry, .6, .9); espalhar(lambda: ossos(sd()), 6, x, y, rx, ry, colide=False)
            espalhar(lambda: cogumelo(4, (120, 80, 170), (200, 160, 255)), 4, x, y, rx, ry, .7, .95, luzr=70)
        elif t == 'templo':
            espalhar(lambda: pilar(9, (120, 140, 120), rng.random() < .5, sd()), 4 if not big else 6, x, y, rx, ry, .5, .8)
            espalhar(lambda: blob(14, 10, (60, 100, 70)), 4, x, y, rx, ry, .7, .95, colide=False)
            espalhar(lambda: cristal(10, (80, 220, 200), sd()), 3, x, y, rx, ry, .8, .95, luzr=90)
        elif t == 'abadia':
            if tp != 'entrada':
                for r_ in range(3):
                    for lado in (-1, 1):
                        spr = banco(); X2, Y2 = int(x + lado * rx * .3 - 15), int(y - ry * .4 + r_ * ry * .35)
                        if livre(X2, Y2, 8, 30, 1): poe(spr, X2, Y2, True, False, .3)
            espalhar(lambda: tumulo(), 4, x, y, rx, ry, .7, .95); espalhar(lambda: caixao(), 2, x, y, rx, ry, .6, .9)
        elif t == 'inverno':
            espalhar(lambda: cristal(int(rng.integers(12, 20)), (170, 220, 255), sd()), 6, x, y, rx, ry, .55, .95, luzr=90)
            espalhar(lambda: pilar(8, (190, 214, 236)), 3 if not big else 6, x, y, rx, ry, .4, .8)
        elif t == 'forja':
            espalhar(bigorna, 4, x, y, rx, ry, .3, .8); espalhar(lambda: braseiro(7), 3 if not big else 6, x, y, rx, ry, .4, .85, luzr=150, luzc=[255, 120, 40])
            espalhar(lambda: blob(12, 12, (60, 56, 60)), 3, x, y, rx, ry, .6, .9)
        elif t == 'coral':
            espalhar(lambda: coral([(255, 120, 150), (255, 170, 80), (180, 110, 255)][int(rng.integers(3))], sd()), 8, x, y, rx, ry, .5, .97, luzr=60)
            espalhar(lambda: blob(8, 7, (230, 210, 180)), 6, x, y, rx, ry, colide=False)
        elif t == 'colmeia':
            espalhar(lambda: cogumelo(int(rng.integers(8, 14)), [(170, 60, 120), (110, 70, 170), (90, 150, 60)][int(rng.integers(3))]), 5, x, y, rx, ry, .45, .9, cima=False)
            espalhar(lambda: blob(7, 7, (150, 255, 120)), 6, x, y, rx, ry, .2, .9, colide=False, luzr=70)
        elif t == 'tumba':
            espalhar(lambda: caixao((196, 160, 80), (255, 220, 120)), 3 if not big else 5, x, y, rx, ry, .5, .85)
            espalhar(lambda: urna(), 6, x, y, rx, ry, .7, .97); espalhar(lambda: blob(10, 8, (240, 200, 70)), 3, x, y, rx, ry, .6, .95, luzr=60, luzc=[255, 210, 90])
            espalhar(lambda: pilar(8, (210, 184, 130)), 4, x, y, rx, ry, .4, .7)
        elif t == 'santuario':
            espalhar(lambda: cristal(int(rng.integers(12, 22)), [(200, 150, 255), (140, 220, 255), (255, 160, 230)][int(rng.integers(3))], sd()), 8, x, y, rx, ry, .4, .97, luzr=100)
        elif t == 'necropole':
            espalhar(tumulo, 6, x, y, rx, ry, .4, .95); espalhar(lambda: ossos(sd()), 10, x, y, rx, ry, colide=False)
            espalhar(lambda: caixao((70, 60, 56)), 2, x, y, rx, ry, .5, .8); espalhar(lambda: blob(6, 6, (120, 255, 140)), 4, x, y, rx, ry, .6, .9, colide=False, luzr=80)
        elif t == 'covil':   # covil do dragão: ossos enormes, ouro amontoado, braseiros do culto, cristais roxos
            espalhar(lambda: ossos(sd()), 14 if big else 8, x, y, rx, ry, colide=False)
            espalhar(lambda: blob(int(rng.integers(10, 18)), int(rng.integers(8, 12)), (230, 180, 60)), 6 if big else 2, x, y, rx, ry, .5, .95, luzr=70, luzc=[255, 200, 80])
            espalhar(lambda: braseiro(7), 6 if big else 3, x, y, rx, ry, .5, .9, luzr=150, luzc=[255, 90, 140])
            espalhar(lambda: cristal(int(rng.integers(12, 20)), (190, 80, 255), sd()), 5, x, y, rx, ry, .7, .97, luzr=90)
            espalhar(lambda: pilar(9, (70, 56, 70), rng.random() < .5, sd()), 4 if big else 2, x, y, rx, ry, .35, .7)
        elif t == 'cidadela':
            espalhar(poste_raio, 4 if not big else 6, x, y, rx, ry, .6, .9, luzr=130, luzc=[255, 240, 140])
            espalhar(lambda: pilar(9, (100, 110, 140), rng.random() < .3, sd()), 3, x, y, rx, ry, .3, .6)
        # luz ambiente no meio do salão
        luzes.append([x * 2, y * 2, 200 if big else 150, luz, 0])


# ------------------------------------------------------------------ RAID: Covil de Nyxaros (mapa maior: 7200 x 4320, grade 900 x 540)
_cov_S = [(80, 450, 50, 38, 'entrada'), (200, 400, 56, 40, 'sala'), (170, 250, 52, 40, 'acamp'), (300, 140, 62, 46, 'sala'),
          (440, 110, 52, 40, 'sala'), (470, 280, 58, 44, 'acamp'), (380, 430, 64, 46, 'sala'), (540, 460, 52, 40, 'sala'),
          (650, 380, 56, 42, 'acamp'), (620, 210, 64, 48, 'sala'), (720, 90, 48, 36, 'sala'), (800, 300, 78, 115, 'chefe')]
DUNGEONS_NOVAS['covil'] = dict(nome='Covil de Nyxaros', lvl='30-32', cont='aldren', seed=91, tema='covil', tam=(7200, 4320),
    saloes=_cov_S, caminho=list(range(12)), extras=[(1, 6), (5, 9)], becos=[(2, 60, 170), (4, 560, 40), (8, 760, 500)],
    chao=(70, 50, 54), rocha=[C(30, 20, 26), C(52, 36, 44), C(76, 54, 62), C(104, 76, 86)], breu=(10, 4, 8),
    mobs=[('rd_cultista', 22), ('rd_dragonete', 30), ('rd_cuspidor', 18), ('rd_draconato', 24), ('rd_guardiao', 10), ('rd_ovo', 10), ('rd_oraculo', 16), ('rd_serpe', 16)],
    minis=[(3, 'rdb_maelor'), (6, 'rdb_syrith'), (9, 'rdb_ignarok')], chefe='rdb_nyxaros', luz=(255, 90, 140))
