# Ícones da Maga de Fogo (28x28): ataque, bola de fogo, escudo de fogo e talentos
import json, math, numpy as np
from ico import Ico, N
from icons import A
MG = {}
def reg(n):
    def d(f): MG[n] = f; return f
    return d
FOGO = ['rubi.1', 'rubi.2', 'rubi.3', 'ouro.3', 'ouro.4']

def chama(c, cx, base, w, h, ramp=FOGO, k=0):
    pts = [(cx - w / 2, base), (cx - w / 2 - 1, base - h * .45), (cx - w * .2, base - h * .7), (cx - w * .05, base - h * .55),
           (cx + w * .05, base - h), (cx + w * .3, base - h * .6), (cx + w / 2 + 1, base - h * .45), (cx + w / 2, base)]
    c.shape(c.mask_poly(pts) | c.mask_ell(cx - w / 2, base - w * .7, cx + w / 2, base + w * .3), ramp)

@reg('seta_fogo')
def _():
    c = Ico()
    c.shape(c.mask_poly([(2, 26), (12, 16), (16, 18), (6, 27)]) | c.mask_poly([(3, 23), (10, 13), (13, 15), (5, 26)]), ['rubi.1', 'rubi.2', 'rubi.3'], 'flat')
    c.shape(c.mask_poly([(10, 18), (21, 7), (27, 1), (25, 8), (14, 21)]), ['rubi.3', 'ouro.3', 'ouro.4'])
    c.shape(c.mask_line([(14, 16), (24, 5)], 1.4), ['eye'], 'flat', False)
    return c.finish(glow='rubi.1')

@reg('bola_fogo')
def _():
    c = Ico()
    c.shape(c.mask_poly([(2, 26), (8, 14), (14, 18), (12, 24)]) | c.mask_poly([(4, 18), (9, 10), (12, 14)]) | c.mask_poly([(10, 27), (14, 19), (18, 23)]), ['rubi.1', 'rubi.2', 'rubi.3'], 'flat')
    c.shape(c.mask_ell(9, 3, 26, 20), FOGO)
    c.shape(c.mask_ell(14, 6, 22, 14), ['ouro.3', 'ouro.4', 'eye'])
    return c.finish(glow='rubi.1')

@reg('escudo_fogo')
def _():
    c = Ico(); yy, xx = np.mgrid[0:N, 0:N]; r = np.hypot(xx - 13.5, yy - 14)
    for a in range(0, 360, 40):
        t = math.radians(a); x, y = 13.5 + math.cos(t) * 10, 14 + math.sin(t) * 10
        chama(c, x, y + 3, 5, 8)
    c.shape((r <= 9) & (r > 7), ['rubi.2', 'rubi.3', 'ouro.3'], 'flat', False)
    c.shape(r <= 7, ['rubi.0', 'rubi.1'], 'flat')
    chama(c, 13.5, 19, 8, 12, ['ouro.2', 'ouro.3', 'ouro.4', 'eye'])
    return c.finish(glow='rubi.1')

@reg('fenix')
def _():
    c = Ico()
    for s in (-1, 1):
        c.shape(c.mask_poly([(14, 15), (14 + s * 6, 7), (14 + s * 13, 3), (14 + s * 11, 11), (14 + s * 13, 13), (14 + s * 8, 17)]), FOGO)
    c.shape(c.mask_ell(11, 9, 17, 21), ['rubi.2', 'rubi.3', 'ouro.3'])
    c.shape(c.mask_ell(11, 5, 17, 11), ['rubi.2', 'ouro.3', 'ouro.4'])
    c.shape(c.mask_poly([(11, 20), (17, 20), (19, 27), (14, 24), (9, 27)]), FOGO, 'flat')
    c.pts([(15, 7)], 'outline'); c.pts([(12, 8), (11, 8)], 'ouro.2')
    return c.finish(glow='rubi.1')

@reg('combustao')
def _():
    c = Ico()
    for a in range(0, 360, 30):
        t = math.radians(a); c.shape(c.mask_line([(14, 14), (14 + math.cos(t) * 13, 14 + math.sin(t) * 13)], 2 if a % 60 == 0 else 1.2), ['rubi.2', 'rubi.3', 'ouro.3'], 'flat', False)
    c.shape(c.mask_ell(6, 6, 22, 22), FOGO)
    c.shape(c.mask_ell(10, 10, 18, 18), ['ouro.4', 'eye'])
    return c.finish(glow='rubi.1')

@reg('mente_arcana')
def _():
    c = Ico()
    c.shape(c.mask_poly([(4, 8), (13, 6), (14, 24), (5, 25)]), A('roxo', 1, 3))
    c.shape(c.mask_poly([(24, 8), (15, 6), (14, 24), (23, 25)]), A('roxo', 1, 3))
    c.shape(c.mask_line([(14, 6), (14, 24)], 1.2), ['ouro.2'], 'flat', False)
    for y in (11, 15, 19): c.shape(c.mask_line([(7, y), (11, y - 1)], 1) | c.mask_line([(17, y - 1), (21, y)], 1), ['roxo.4'], 'flat', False)
    chama(c, 14, 7, 6, 7)
    return c.finish(glow='roxo.1')

ORDEM = list(MG)
if __name__ == '__main__':
    from PIL import Image
    import pal
    out = {}; sheet = Image.new('RGB', (6 * 32, 32), (23, 19, 31))
    for i, n in enumerate(ORDEM):
        d = MG[n](); out[n] = d
        for y, row in enumerate(d['rows']):
            for x, ch in enumerate(row.replace('|', '')):
                if ch != '.': sheet.putpixel((i * 32 + 2 + x, 2 + y), pal.rgb(pal.P[d['keys'][ch]]))
    json.dump(out, open('maga.json', 'w')); sheet.resize((6 * 32 * 4, 128), Image.NEAREST).save('/tmp/maga_ic.png')
