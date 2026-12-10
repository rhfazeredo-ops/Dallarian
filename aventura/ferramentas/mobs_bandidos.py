"""Salteadores humanos (acampamento de bandidos): folhas de monstro feitas a partir dos sprites de NPC (6 quadros x 4 direções),
com roupa recolorida para couro escuro/vermelho e arma desenhada (adaga, espada curta ou porrete) que balança no ataque.
Saída: dist/img/mob_salteador.png, mob_salteadora.png, mob_brutamontes.png (8 colunas x 12 linhas, célula 112)."""
import json, math, colorsys, numpy as np
from PIL import Image
D = '/home/claude/pal/dist/'
s = open(D + 'npcsheet.js').read(); SH = json.loads(s[s.index('{'):s.rindex('}') + 1]); NC = SH['cell']
NPC = np.array(Image.open(D + 'img/npcs.png').convert('RGBA'))
ROWS = ['down', 'left', 'right', 'up']; DIRV = {'down': (0, 1), 'left': (-1, 0), 'right': (1, 0), 'up': (0, -1)}
CELL = 112

def quadro(nid, row, f):
    k = SH['ids'][nid]; x0 = (k % SH['per']) * NC * 6 + f * NC; y0 = (k // SH['per']) * NC * 4 + row * NC
    return NPC[y0:y0 + NC, x0:x0 + NC].copy()

def recolor(c, hue, sat=.75, val=.78):
    out = c.copy(); a = c[..., 3] > 0
    for y, x in zip(*np.nonzero(a)):
        r, g, b = c[y, x, :3] / 255; h, s_, v = colorsys.rgb_to_hsv(r, g, b)
        pele = .02 < h < .11 and .2 < s_ < .62 and v > .55
        if s_ > .28 and not pele and v > .12:
            r, g, b = colorsys.hsv_to_rgb(hue, min(1, s_ * sat + .1), v * val); out[y, x, :3] = (int(r * 255), int(g * 255), int(b * 255))
    return out

def linha(c, x0, y0, x1, y1, cor, larg=1):
    n = int(max(abs(x1 - x0), abs(y1 - y0)) * 2) + 1
    for i in range(n + 1):
        t = i / n; x, y = x0 + (x1 - x0) * t, y0 + (y1 - y0) * t
        for dy in range(-larg + 1, larg):
            for dx in range(-larg + 1, larg):
                yy, xx = int(round(y + dy)), int(round(x + dx))
                if 0 <= yy < c.shape[0] and 0 <= xx < c.shape[1]: c[yy, xx] = cor + (255,)

def arma(c, cx, cy, ang, tipo, k):
    ca, sa = math.cos(ang), math.sin(ang)
    if tipo == 'porrete':
        L = 22 * k; x1, y1 = cx + ca * L, cy + sa * L
        linha(c, cx, cy, x1, y1, (40, 24, 12), 3); linha(c, cx, cy, x1, y1, (120, 76, 40), 2)
        linha(c, cx + ca * L * .6, cy + sa * L * .6, x1, y1, (150, 100, 56), 3)
        for t in (.7, .9): c[int(cy + sa * L * t), int(cx + ca * L * t)] = (210, 210, 220, 255)
    else:
        L = (20 if tipo == 'espada' else 13) * k; x1, y1 = cx + ca * L, cy + sa * L
        linha(c, cx, cy, cx + ca * 4, cy + sa * 4, (60, 36, 20), 2)                      # cabo
        linha(c, cx - sa * 3, cy + ca * 3, cx + sa * 3, cy - ca * 3, (150, 120, 60), 1)    # guarda
        linha(c, cx + ca * 4, cy + sa * 4, x1, y1, (40, 40, 52), 2)
        linha(c, cx + ca * 4, cy + sa * 4, x1, y1, (214, 220, 232), 1)

def contorno_leve(c):
    a = c[..., 3] > 0; p = np.pad(a, 1); nb = p[:-2, 1:-1] | p[2:, 1:-1] | p[1:-1, :-2] | p[1:-1, 2:]; return nb & ~a

def folha(nid, hue, tipo, escala=1.0, sat=.75, val=.78):
    out = np.zeros((CELL * 12, CELL * 8, 4), np.uint8)
    for ri, d in enumerate(ROWS):
        base = [recolor(quadro(nid, ri, f), hue, sat, val) for f in range(6)]
        dx, dy = DIRV[d]; lado = {'down': (-1, 0), 'up': (1, 0), 'left': (0, 1), 'right': (0, 1)}[d]   # mão da arma
        def monta(fig, ang, off=(0, 0), atras=False, ataque=False):
            S = int(NC * escala); im = np.array(Image.fromarray(fig).resize((S, S), Image.NEAREST))
            P_ = 30; B_ = CELL + 2 * P_; c = np.zeros((B_, B_, 4), np.uint8); o = (B_ - S) // 2
            hx, hy = B_ / 2 + lado[0] * 12 * escala + off[0], B_ / 2 + 2 + lado[1] * 8 * escala + off[1]
            tmp = np.zeros_like(c); arma(tmp, hx, hy, ang, tipo, escala)
            if atras: c[tmp[..., 3] > 0] = tmp[tmp[..., 3] > 0]
            ys, xs = slice(o + off[1], o + off[1] + S), slice(o + off[0], o + off[0] + S)
            reg = c[ys, xs]; m = im[..., 3] > 0; reg[m] = im[m]
            if not atras: c[tmp[..., 3] > 0] = tmp[tmp[..., 3] > 0]
            return c[P_:P_ + CELL, P_:P_ + CELL]
        base_ang = math.atan2(dy, dx); desc = base_ang + (1.1 if d != 'left' else -1.1) if d in ('down', 'up') else base_ang + .9 * (1 if d == 'right' else -1)
        repouso = math.atan2(dy * .3 + .9, dx * .6 + lado[0] * .5)          # arma baixa, ao lado do corpo
        atras = d == 'up'
        for f in range(4): out[(0 + ri) * CELL:(1 + ri) * CELL, f * CELL:(f + 1) * CELL] = monta(base[f % 2], repouso, atras=atras)
        for f in range(8):
            bob = (0, -1 if f % 4 in (1, 3) else 0)
            out[(4 + ri) * CELL:(5 + ri) * CELL, f * CELL:(f + 1) * CELL] = monta(base[2 + f % 4], repouso + math.sin(f / 8 * 6.28) * .25, bob, atras)
        # ataque: ergue (0-1), golpe atravessando a frente (2-3), volta (4-5); avança o corpo no golpe
        sw = [-1.5, -1.9, -.3, 1.2, .9, .2]; av = [0, -2, 5, 7, 4, 1]
        for f in range(6):
            off = (int(dx * av[f]), int(dy * av[f]))
            a = base_ang + sw[f] * (1 if d in ('down', 'left') else -1)
            out[(8 + ri) * CELL:(9 + ri) * CELL, f * CELL:(f + 1) * CELL] = monta(base[0], a, off, atras and f < 2)
    return out

for nome, nid, hue, tipo, esc, sat, val in [('salteador', 'cid_d2', .98, 'espada', 1.0, .9, .62),
                                            ('salteadora', 'cid_h14', .07, 'adaga', 1.0, .7, .75),
                                            ('brutamontes', 'yorik', .06, 'porrete', 1.22, .55, .6)]:
    Image.fromarray(folha(nid, hue, tipo, esc, sat, val)).save(D + f'img/mob_{nome}.png'); print(nome)
