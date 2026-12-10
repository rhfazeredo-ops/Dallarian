# Ícones do Arqueiro Élfico (28x28)
import json, math, numpy as np
from ico import Ico, N
from icons import A
AR = {}
def reg(n):
    def d(f): AR[n] = f; return f
    return d
VERDE = ['leaf.0', 'leaf.1', 'leaf.2']

@reg('flecha')
def _():
    c = Ico()
    c.shape(c.mask_line([(4, 24), (22, 6)], 1.4), ['couro.1', 'couro.2'], 'flat', False)
    c.shape(c.mask_poly([(19, 5), (26, 2), (23, 9)]), A('aco', 3, 5))
    for k in (0, 3): c.shape(c.mask_poly([(3 + k, 19 + k), (7 + k, 23 + k), (2 + k, 26 + k)]) | c.mask_poly([(7 + k, 17 + k), (9 + k, 21 + k), (5 + k, 22 + k)]), A('rubi', 2, 4), 'flat')
    return c.finish()

@reg('rede_magica')
def _():
    c = Ico(); m = np.zeros((N, N), bool); circ = c.mask_ell(2, 2, 26, 26)
    for k in range(-3, 8):
        m |= c.mask_line([(k * 5, 0), (k * 5 + 14, 28)], 1) | c.mask_line([(k * 5 + 14, 0), (k * 5, 28)], 1)
    c.shape(circ & ~c.mask_ell(4, 4, 24, 24), ['leaf.1', 'leaf.2'], 'flat', False)
    c.shape(m & circ, ['leaf.2', 'sky.2'], 'flat', False)
    for (x, y) in [(5, 5), (22, 5), (5, 22), (22, 22), (14, 2)]: c.shape(c.mask_ell(x - 1.5, y - 1.5, x + 1.5, y + 1.5), ['ouro.3', 'ouro.4'], 'flat', False)
    return c.finish(glow='leaf.0')

@reg('disparo_dourado')
def _():
    c = Ico()
    c.shape(c.mask_line([(2, 26), (24, 4)], 5), ['ouro.1', 'ouro.2'], 'flat', False)
    c.shape(c.mask_line([(4, 24), (24, 4)], 3), ['ouro.3', 'ouro.4'], 'flat', False)
    c.shape(c.mask_line([(6, 22), (24, 4)], 1.2), ['eye'], 'flat', False)
    c.shape(c.mask_poly([(18, 4), (27, 1), (24, 10)]), ['ouro.3', 'ouro.4', 'eye'])
    for (x, y) in [(6, 14), (12, 22), (16, 8), (20, 18)]: c.pts([(x, y)], 'ouro.4')
    return c.finish(glow='ouro.1')

@reg('aljava')
def _():
    c = Ico()
    c.shape(c.mask_poly([(6, 12), (16, 6), (24, 22), (14, 27)]), A('couro', 0, 2))
    for k in range(3): c.shape(c.mask_line([(9 + k * 3, 10 - k), (4 + k * 3, 1 + k)], 1), ['couro.1'], 'flat', False); c.shape(c.mask_poly([(2 + k * 3, 0 + k), (7 + k * 3, 2 + k), (4 + k * 3, 5 + k)]), ['aco.4', 'aco.5'], 'flat')
    c.shape(c.mask_line([(9, 15), (19, 23)], 1.4), ['ouro.2', 'ouro.3'], 'flat', False)
    return c.finish()

@reg('olho_aguia')
def _():
    c = Ico()
    c.shape(c.mask_ell(1, 7, 27, 21), ['aco.3', 'aco.4', 'aco.5'])
    c.shape(c.mask_ell(8, 7, 20, 21), VERDE + ['sky.2'])
    c.shape(c.mask_ell(12, 11, 16, 17), ['fundo.0'], 'flat', False); c.pts([(11, 10)], 'eye')
    c.shape(c.mask_line([(1, 6), (10, 3), (20, 3), (27, 7)], 1.3), ['couro.1'], 'flat', False)
    return c.finish(glow='leaf.0')

@reg('folha_elfica')
def _():
    c = Ico()
    c.shape(c.mask_poly([(4, 24), (6, 12), (14, 4), (24, 2), (22, 12), (14, 20)]), VERDE + ['ouro.3'])
    c.shape(c.mask_line([(4, 24), (20, 6)], 1), ['ouro.2'], 'flat', False)
    for t in (.3, .5, .7): x, y = 4 + 16 * t, 24 - 18 * t; c.shape(c.mask_line([(x, y), (x + 4, y + 2)], 1) | c.mask_line([(x, y), (x - 2, y - 4)], 1), ['leaf.0'], 'flat', False)
    return c.finish()

ORDEM = list(AR)
if __name__ == '__main__':
    from PIL import Image
    import pal
    pal.P.update({'fundo.0': '#0c0a12'})
    out = {}; sheet = Image.new('RGB', (6 * 32, 32), (23, 19, 31))
    for i, n in enumerate(ORDEM):
        d = AR[n](); out[n] = d
        for y, row in enumerate(d['rows']):
            for x, ch in enumerate(row.replace('|', '')):
                if ch != '.': sheet.putpixel((i * 32 + 2 + x, 2 + y), pal.rgb(pal.P[d['keys'][ch]]))
    json.dump(out, open('arq_ic.json', 'w')); sheet.resize((6 * 32 * 4, 128), Image.NEAREST).save('/tmp/arq_ic.png')
