# Artefatos (gema = rampa 'azul' = safira; o jogo troca a cor por código para as outras gemas)
import json, math, numpy as np
from ico import Ico, N
from icons import A
AR = {}
def reg(n):
    def d(f): AR[n] = f; return f
    return d
G = A('azul', 1, 4)          # safira
def gema(c, x0, y0, x1, y1):
    c.shape(c.mask_ell(x0, y0, x1, y1), G)
    c.pts([(int(x0 + (x1 - x0) * .3), int(y0 + (y1 - y0) * .3))], 'eye')

@reg('anel')
def _():
    c = Ico(); yy, xx = np.mgrid[0:N, 0:N]; r = np.hypot((xx - 13.5) / 1.0, (yy - 17) / .8)
    c.shape((r <= 10) & (r >= 6.5), A('ouro', 1, 4))
    c.shape(c.mask_poly([(9, 7), (18, 7), (16, 11), (11, 11)]), A('ouro', 1, 3))
    gema(c, 8, 1, 19, 10)
    return c.finish()

@reg('amuleto')
def _():
    c = Ico()
    c.shape(c.mask_line([(4, 1), (8, 10), (14, 13), (20, 10), (24, 1)], 1.3) & ~c.mask_ell(7, 10, 21, 27), ['ouro.2', 'ouro.3'], 'flat', False)
    c.shape(c.mask_poly([(14, 10), (22, 17), (14, 27), (6, 17)]), A('ouro', 1, 4))
    gema(c, 9, 13, 19, 23)
    return c.finish()

@reg('talisma')
def _():
    c = Ico()
    c.shape(c.mask_line([(14, 1), (14, 6)], 1.5), ['couro.2'], 'flat', False)
    c.shape(c.mask_poly([(14, 4), (24, 9), (22, 20), (14, 27), (6, 20), (4, 9)]), A('aco', 1, 4))
    c.shape(c.mask_poly([(14, 7), (21, 11), (19, 19), (14, 24), (9, 19), (7, 11)]), A('couro', 0, 2))
    gema(c, 10, 11, 18, 19)
    for p in [(8, 22), (20, 22), (5, 13), (23, 13)]: c.pts([p], 'ouro.3')
    return c.finish()

@reg('tomo')
def _():
    c = Ico()
    c.shape(c.mask_poly([(5, 5), (22, 2), (25, 22), (8, 26)]), A('roxo', 0, 2))
    c.shape(c.mask_poly([(8, 26), (25, 22), (25, 24), (9, 28)]), ['aco.4', 'aco.5'], 'flat', False)
    c.shape(c.mask_poly([(5, 5), (8, 5), (10, 26), (8, 26)]), ['ouro.2'], 'flat', False)
    for x, y in [(19, 3), (23, 18)]: c.shape(c.mask_poly([(x, y), (x + 3, y), (x + 3, y + 4), (x, y + 4)]), A('ouro', 2, 4))
    gema(c, 11, 9, 20, 18)
    c.shape(c.mask_ell(10, 8, 21, 19) & ~c.mask_ell(11, 9, 20, 18), ['ouro.3'], 'flat', False)
    return c.finish()

@reg('broche')
def _():
    c = Ico()
    for a in range(0, 360, 45):
        r = math.radians(a + 22.5); c.shape(c.mask_ell(13.5 + math.cos(r) * 8 - 3, 13.5 + math.sin(r) * 8 - 3, 13.5 + math.cos(r) * 8 + 3, 13.5 + math.sin(r) * 8 + 3), A('ouro', 1, 4))
    c.shape(c.mask_ell(5, 5, 22, 22), A('ouro', 1, 3))
    gema(c, 8, 8, 19, 19)
    return c.finish()

@reg('sinete')
def _():
    c = Ico()
    c.shape(c.mask_ell(3, 9, 25, 27), A('ouro', 0, 3))
    c.shape(c.mask_ell(6, 11, 22, 25), A('ouro', 0, 1), 'flat')
    c.shape(c.mask_poly([(8, 1), (20, 1), (22, 12), (6, 12)]), A('ouro', 1, 4))
    gema(c, 9, 2, 19, 11)
    c.shape(c.mask_line([(10, 18), (18, 18)], 1.2) | c.mask_line([(14, 14), (14, 22)], 1.2), ['ouro.2'], 'flat', False)
    return c.finish()

@reg('orbe')
def _():
    c = Ico()
    c.shape(c.mask_poly([(6, 27), (22, 27), (18, 20), (10, 20)]), A('ouro', 1, 3))
    c.shape(c.mask_ell(4, 1, 24, 21), G)
    c.shape(c.mask_ell(8, 5, 14, 10), ['azul.4'], 'flat', False); c.pts([(9, 6), (10, 6)], 'eye')
    c.pts([(17, 14), (19, 11), (15, 16)], 'azul.4')
    return c.finish(glow='azul.1')

@reg('totem')
def _():
    c = Ico()
    c.shape(c.mask_poly([(8, 3), (20, 3), (21, 27), (7, 27)]), A('couro', 0, 2))
    for y in (9, 17): c.shape(c.mask_line([(7, y), (21, y)], 1.2), ['couro.0'], 'flat', False)
    c.pts([(11, 6), (17, 6), (11, 13), (17, 13)], 'ouro.3'); c.shape(c.mask_line([(11, 22), (17, 22)], 1.2), ['ouro.3'], 'flat', False)
    c.shape(c.mask_poly([(2, 4), (8, 2), (8, 7)]) | c.mask_poly([(26, 4), (20, 2), (20, 7)]), A('aco', 3, 5))
    gema(c, 11, 0, 17, 6)
    return c.finish()

@reg('pena')
def _():
    c = Ico()
    c.shape(c.mask_poly([(6, 24), (7, 15), (12, 7), (19, 2), (26, 1), (25, 8), (20, 15), (13, 21)]), A('aco', 2, 5))
    c.shape(c.mask_line([(3, 27), (24, 3)], 1.1), ['aco.1'], 'flat', False)
    for (x, y) in [(10, 13), (15, 8), (19, 13), (14, 18)]: c.pts([(x, y), (x + 1, y)], 'aco.2')
    gema(c, 1, 20, 9, 27)
    return c.finish()

@reg('calice')
def _():
    c = Ico()
    c.shape(c.mask_poly([(4, 3), (24, 3), (21, 12), (16, 15), (12, 15), (7, 12)]), A('ouro', 1, 4))
    c.shape(c.mask_ell(4, 1, 24, 6), A('ouro', 0, 1), 'flat')
    c.shape(c.mask_poly([(12, 15), (16, 15), (15, 22), (13, 22)]), A('ouro', 1, 3))
    c.shape(c.mask_ell(6, 21, 22, 27), A('ouro', 1, 3))
    gema(c, 10, 6, 18, 13)
    return c.finish()

@reg('coroa')
def _():
    c = Ico()
    c.shape(c.mask_poly([(3, 24), (3, 8), (8, 15), (14, 4), (20, 15), (25, 8), (25, 24)]), A('ouro', 1, 4))
    c.shape(c.mask_poly([(3, 20), (25, 20), (25, 25), (3, 25)]), A('ouro', 0, 2))
    gema(c, 10, 13, 18, 21)
    for x, y in ((3, 7), (14, 3), (25, 7)): c.shape(c.mask_ell(x - 2, y - 2, x + 2, y + 2), ['azul.3', 'azul.4'])
    return c.finish()

@reg('runa')
def _():
    c = Ico()
    c.shape(c.mask_poly([(6, 4), (21, 2), (25, 14), (21, 26), (6, 25), (3, 14)]), A('aco', 0, 2))
    m = c.mask_line([(14, 6), (14, 22)], 2) | c.mask_line([(14, 9), (19, 13)], 2) | c.mask_line([(14, 15), (9, 19)], 2)
    c.shape(m, ['azul.3', 'azul.4'], 'flat', False)
    return c.finish(glow='azul.1')

@reg('idolo')
def _():
    c = Ico()
    c.shape(c.mask_poly([(7, 27), (21, 27), (19, 20), (9, 20)]), A('aco', 0, 2))
    c.shape(c.mask_ell(8, 9, 20, 23), A('ouro', 1, 3))
    c.shape(c.mask_ell(9, 1, 19, 12), A('ouro', 1, 4))
    c.pts([(11, 6), (16, 6)], 'outline'); c.pts([(12, 9), (13, 9), (14, 9), (15, 9)], 'ouro.0')
    gema(c, 11, 13, 17, 19)
    return c.finish()

@reg('garra')
def _():
    c = Ico()
    for x in (5, 12, 19):
        c.shape(c.mask_poly([(x, 15), (x + 5, 15), (x + 6, 6), (x + 3, 0)]), A('aco', 3, 5))
    c.shape(c.mask_poly([(4, 14), (25, 14), (23, 27), (6, 27)]), A('couro', 0, 2))
    c.shape(c.mask_line([(4, 17), (25, 17)], 1.4), ['ouro.2'], 'flat', False)
    gema(c, 10, 18, 18, 26)
    return c.finish()

@reg('bolsa')
def _():
    c = Ico()
    c.shape(c.mask_ell(3, 9, 25, 27), A('couro', 0, 2))
    c.shape(c.mask_poly([(9, 3), (19, 3), (17, 10), (11, 10)]), A('couro', 1, 2))
    c.shape(c.mask_line([(8, 10), (20, 10)], 1.6), ['ouro.2', 'ouro.3'], 'flat', False)
    c.pts([(14, 13)], 'ouro.3')
    return c.finish()

@reg('moeda')
def _():
    c = Ico()
    for i, (x, y) in enumerate([(3, 15), (12, 11), (8, 3)]):
        c.shape(c.mask_ell(x, y, x + 14, y + 13), A('ouro', 1, 4))
        c.shape(c.mask_ell(x + 3, y + 3, x + 11, y + 10) & ~c.mask_ell(x + 4, y + 4, x + 10, y + 9), ['ouro.1'], 'flat', False)
    return c.finish()

ORDEM = ['anel', 'amuleto', 'talisma', 'tomo', 'broche', 'sinete', 'orbe', 'totem', 'pena', 'calice', 'coroa', 'runa', 'idolo', 'garra', 'bolsa', 'moeda']
if __name__ == '__main__':
    from PIL import Image
    import pal
    out = {}; sheet = Image.new('RGB', (128, 128), (23, 19, 31))
    for i, n in enumerate(ORDEM):
        d = AR[n](); out[n] = d
        for y, row in enumerate(d['rows']):
            for x, ch in enumerate(row.replace('|', '')):
                if ch != '.': sheet.putpixel(((i % 4) * 32 + 2 + x, (i // 4) * 32 + 2 + y), pal.rgb(pal.P[d['keys'][ch]]))
    json.dump(out, open('arts.json', 'w')); sheet.resize((512, 512), Image.NEAREST).save('/tmp/arts.png')
