"""Monstros do bosque dourado dos elfos, desenhados por código em pixel art (vista de cima):
- mob_enguia: Enguia Arcana (serpente de mana flutuando, corpo em onda, brilho roxo/azul)
- mob_elemental: Faísca de Mana (núcleo de cristal com estilhaços girando)
- mob_serpe_ancia: Serpe Arcana Anciã (chefe: enguia gigante dourada com coroa de chifres)
Folhas no formato dos monstros do jogo: 8 colunas x 12 linhas (parado 4 quadros, andando 8, atacando 6; 4 direções cada)."""
import math, numpy as np
from PIL import Image
INK = (24, 10, 40)
ROWS = ['down', 'left', 'right', 'up']; ANG = {'down': math.pi / 2, 'left': math.pi, 'right': 0, 'up': -math.pi / 2}
A = {'idle': (0, 4), 'walk': (4, 8), 'attack': (8, 6)}

def disco(c, x, y, r, cor):
    h, w = c.shape[:2]; y0, y1, x0, x1 = max(0, int(y - r - 1)), min(h, int(y + r + 2)), max(0, int(x - r - 1)), min(w, int(x + r + 2))
    if y1 <= y0 or x1 <= x0: return
    yy, xx = np.mgrid[y0:y1, x0:x1]; m = (xx - x + .5) ** 2 + (yy - y + .5) ** 2 <= r * r
    c[y0:y1, x0:x1][m] = cor + (255,)

def contorno(c):
    a = c[..., 3] > 0; p = np.pad(a, 1); nb = p[:-2, 1:-1] | p[2:, 1:-1] | p[1:-1, :-2] | p[1:-1, 2:]
    e = nb & ~a; c[e] = INK + (255,)

def enguia(S, ang, fase, ataque=0.0, cores=None, escala=1.0, coroa=False):
    """corpo em gomos que segue uma onda; cabeça na frente (ang), cauda atrás"""
    cores = cores or [(70, 30, 140), (120, 60, 210), (170, 110, 255), (220, 190, 255)]
    c = np.zeros((S, S, 4), np.uint8); cx = cy = S / 2
    n = 16; L = S * .25 * min(escala, 1.0); ca, sa = math.cos(ang), math.sin(ang)
    pts = []
    for i in range(n):
        t = i / (n - 1); dist = (.5 - t) * 2 * L + ataque * L * .3 * (1 - t)
        lat = math.sin(t * 6.5 - fase) * S * .09 * t ** .8 * (1 - ataque * .6)
        x = cx + ca * dist - sa * lat; y = cy + sa * dist + ca * lat
        r = (S * .075 * escala) * (1 - t * .75) + .8; pts.append((x, y, r))
    # barbatanas: faixas finas brilhantes dos dois lados de cada gomo
    for i, (x, y, r) in enumerate(pts[2:-2:2]):
        for sg in (-1, 1):
            disco(c, x - sa * sg * r * 1.1, y + ca * sg * r * 1.1, r * .55, cores[2])
    for i, (x, y, r) in enumerate(reversed(pts)):
        disco(c, x, y, r, cores[1])
    for i, (x, y, r) in enumerate(reversed(pts)):
        disco(c, x - r * .25, y - r * .3, r * .55, cores[2])
        if i % 2: disco(c, x - r * .35, y - r * .4, max(1, r * .22), cores[3])
    hx, hy, hr = pts[0]
    disco(c, hx, hy, hr * 1.15, cores[1]); disco(c, hx - hr * .3, hy - hr * .35, hr * .6, cores[2])
    for sg in (-1, 1):   # olhos brilhando
        ex, ey = hx + ca * hr * .45 - sa * sg * hr * .5, hy + sa * hr * .45 + ca * sg * hr * .5
        disco(c, ex, ey, max(1.2, hr * .28), (120, 255, 240))
    if ataque > .5:   # boca aberta soltando faísca
        disco(c, hx + ca * hr * 1.4, hy + sa * hr * 1.4, hr * .7, (255, 240, 255)); disco(c, hx + ca * hr * 1.4, hy + sa * hr * 1.4, hr * .4, (190, 120, 255))
    if coroa:
        for k in (-1, 1):
            for j in range(4):
                bx = hx - ca * hr * (.2 + j * .35) - sa * k * hr * (1 + j * .25); by = hy - sa * hr * (.2 + j * .35) + ca * k * hr * (1 + j * .25)
                disco(c, bx, by, max(1, hr * (.32 - j * .05)), (250, 210, 90))
    contorno(c)
    return c

def faisca(S, ang, fase, ataque=0.0):
    c = np.zeros((S, S, 4), np.uint8); cx = cy = S / 2 + math.sin(fase) * 1.5
    R = S * .15 * (1 + ataque * .25)
    for k in range(3):   # estilhaços de cristal girando
        a = fase + k * 2 * math.pi / 3; ox, oy = cx + math.cos(a) * R * 1.8, cy + math.sin(a) * R * 1.25
        for d in range(4):
            disco(c, ox + math.cos(a) * d * .8, oy + math.sin(a) * d * .8, 3 - d * .6, (90, 230, 170) if d < 2 else (190, 255, 220))
    disco(c, cx, cy, R * 1.25, (40, 120, 110)); disco(c, cx, cy, R, (60, 200, 170)); disco(c, cx - R * .3, cy - R * .3, R * .55, (150, 255, 220))
    disco(c, cx - R * .4, cy - R * .45, R * .25, (240, 255, 250))
    ca, sa = math.cos(ang), math.sin(ang)
    for sg in (-1, 1): disco(c, cx + ca * R * .5 - sa * sg * R * .35, cy + sa * R * .5 + ca * sg * R * .35, max(1, R * .18), (20, 60, 50))
    if ataque > .5:
        for k in range(8):
            a = k * math.pi / 4; disco(c, cx + math.cos(a) * R * 2.1, cy + math.sin(a) * R * 2.1, 1.6, (200, 255, 230))
    contorno(c)
    return c

def folha(nome, cell, fn, **kw):
    N = cell // 2; sh = Image.new('RGBA', (cell * 8, cell * 12))
    for anim, (row0, nq) in A.items():
        for ri, d in enumerate(ROWS):
            for f in range(nq):
                if anim == 'idle': fase, at = f / nq * 2 * math.pi, 0
                elif anim == 'walk': fase, at = f / nq * 2 * math.pi * 1.5, 0
                else: fase, at = f * .7, [0, .4, .8, 1, .6, .2][f]
                c = fn(N, ANG[d], fase, at, **kw)
                sh.alpha_composite(Image.fromarray(c).resize((cell, cell), Image.NEAREST), (f * cell, (row0 + ri) * cell))
    sh.save(f'dist/img/{nome}.png'); print(nome, sh.size)

if __name__ == '__main__':
    folha('mob_enguia', 112, lambda N, a, f, at: enguia(N, a, f, at))
    folha('mob_elemental', 112, lambda N, a, f, at: faisca(N, a, f, at))
    folha('mob_serpe_ancia', 160, lambda N, a, f, at: enguia(N, a, f, at, cores=[(110, 50, 20), (200, 110, 40), (250, 180, 80), (255, 236, 170)], escala=1.15, coroa=True))
    # prévia
    pv = Image.new('RGBA', (112 * 4 + 160, 160), (60, 100, 50, 255))
    pv.alpha_composite(Image.open('dist/img/mob_enguia.png').crop((0, 4 * 112, 112, 5 * 112)), (0, 20))
    pv.alpha_composite(Image.open('dist/img/mob_enguia.png').crop((3 * 112, 9 * 112, 4 * 112, 10 * 112)), (112, 20))
    pv.alpha_composite(Image.open('dist/img/mob_elemental.png').crop((0, 0, 112, 112)), (224, 20))
    pv.alpha_composite(Image.open('dist/img/mob_elemental.png').crop((3 * 112, 8 * 112, 4 * 112, 9 * 112)), (336, 20))
    pv.alpha_composite(Image.open('dist/img/mob_serpe_ancia.png').crop((0, 6 * 160, 160, 7 * 160)), (448, 0))
    pv.resize((pv.width * 2, pv.height * 2), Image.NEAREST).save('/tmp/mobs_arcanos.png')
