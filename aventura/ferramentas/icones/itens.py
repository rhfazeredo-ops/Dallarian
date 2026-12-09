# Comida, bebida, materiais e itens especiais (28x28, mesma luz de cima-esquerda dos outros ícones)
import json, math, numpy as np
from ico import Ico, N
from icons import A
IT = {}
def reg(n):
    def d(f): IT[n] = f; return f
    return d

@reg('pao')
def _():
    c = Ico()
    c.shape(c.mask_ell(2, 8, 26, 23), A('loiro', 0, 3))
    c.shape(c.mask_ell(4, 8, 24, 19), A('loiro', 1, 4))
    for x in (8, 13, 18): c.shape(c.mask_line([(x, 15), (x + 4, 11)], 1.2), ['loiro.1'], 'flat', False)
    return c.finish()

@reg('queijo')
def _():
    c = Ico()
    c.shape(c.mask_poly([(2, 20), (24, 6), (26, 20)]), A('ouro', 2, 4))
    c.shape(c.mask_poly([(2, 20), (26, 20), (26, 25), (2, 25)]), A('ouro', 1, 3))
    for (x, y, r) in [(14, 16, 2), (21, 14, 1.5), (8, 22, 1.5), (19, 22, 1.8)]: c.shape(c.mask_ell(x - r, y - r, x + r, y + r), ['ouro.1'], 'flat', False)
    return c.finish()

@reg('peixe')
def _():
    c = Ico()
    c.shape(c.mask_poly([(20, 14), (27, 7), (26, 14), (27, 21)]), A('sky', 0, 2))
    c.shape(c.mask_ell(1, 8, 22, 20), A('sky', 0, 2) + ['aco.4'])
    c.shape(c.mask_poly([(7, 8), (13, 4), (15, 9)]), ['sky.0', 'sky.1'])
    for x in (9, 13, 17): c.shape(c.mask_line([(x, 9), (x - 2, 19)], 1), ['couro.1'], 'flat', False)
    c.pts([(5, 12)], 'outline'); c.pts([(4, 11)], 'eye')
    return c.finish()

@reg('carne')
def _():
    c = Ico()
    c.shape(c.mask_line([(15, 15), (23, 23)], 3), A('aco', 3, 5))
    c.shape(c.mask_ell(20, 20, 26, 26) | c.mask_ell(22, 18, 27, 23), A('aco', 3, 5))
    c.shape(c.mask_ell(2, 2, 19, 19), A('pelo', 1, 4) if False else A('couro', 0, 2) + ['loiro.1'])
    c.shape(c.mask_ell(5, 4, 14, 11), ['loiro.1', 'loiro.2'], 'flat', False)
    return c.finish()

@reg('torta')
def _():
    c = Ico()
    c.shape(c.mask_ell(2, 9, 26, 25), A('loiro', 0, 2))
    c.shape(c.mask_ell(4, 9, 24, 21), A('rubi', 1, 3))
    m = c.mask_ell(4, 9, 24, 21)
    for k in range(-2, 4): c.shape(c.mask_line([(4 + k * 5, 22), (14 + k * 5, 8)], 1.3) & m, ['loiro.3'], 'flat', False)
    c.shape(c.mask_line([(5, 15), (23, 15)], 1.3) & m, ['loiro.3'], 'flat', False)
    return c.finish()

@reg('agua')
def _():
    c = Ico()
    c.shape(c.mask_poly([(6, 10), (20, 10), (24, 20), (19, 27), (7, 27), (2, 20)]), A('couro', 0, 2))
    c.shape(c.mask_poly([(10, 3), (16, 3), (16, 10), (10, 10)]), A('couro', 0, 1))
    c.shape(c.mask_ell(9, 1, 17, 5), A('aco', 2, 4))
    c.shape(c.mask_line([(4, 14), (22, 14)], 1.2), ['couro.0'], 'flat', False)
    c.shape(c.mask_poly([(22, 5), (25, 10), (24, 13), (21, 13), (20, 10)]), A('sky', 0, 2))
    return c.finish()

@reg('leite')
def _():
    c = Ico()
    c.shape(c.mask_poly([(10, 2), (18, 2), (18, 7), (22, 11), (22, 26), (6, 26), (6, 11), (10, 7)]), A('aco', 3, 5))
    c.shape(c.mask_poly([(9, 1), (19, 1), (19, 4), (9, 4)]), A('rubi', 1, 3))
    c.shape(c.mask_poly([(8, 15), (20, 15), (20, 21), (8, 21)]), A('sky', 1, 2), 'flat')
    return c.finish()

@reg('suco')
def _():
    c = Ico()
    c.shape(c.mask_poly([(5, 5), (21, 5), (19, 26), (7, 26)]), A('aco', 3, 5))
    c.shape(c.mask_poly([(7, 9), (19, 9), (18, 24), (8, 24)]), A('ouro', 2, 4))
    c.shape(c.mask_ell(16, 1, 27, 12), A('ouro', 2, 4))
    c.shape(c.mask_ell(18, 3, 25, 10), ['loiro.4'], 'flat', False)
    c.shape(c.mask_line([(21.5, 3), (21.5, 10)], 1) | c.mask_line([(18, 6.5), (25, 6.5)], 1), ['ouro.2'], 'flat', False)
    return c.finish()

@reg('cha')
def _():
    c = Ico()
    c.shape(c.mask_ell(1, 20, 27, 27), A('aco', 2, 4))
    c.shape(c.mask_poly([(4, 11), (22, 11), (20, 22), (6, 22)]), A('aco', 3, 5))
    c.shape(c.mask_ell(19, 12, 27, 20) & ~c.mask_ell(21, 14, 25, 18), A('aco', 3, 4))
    c.shape(c.mask_ell(5, 10, 21, 14), ['leaf.0', 'leaf.1'], 'flat')
    for x in (9, 15): c.shape(c.mask_line([(x, 8), (x + 2, 5), (x, 2)], 1), ['aco.4'], 'flat', False)
    return c.finish()

@reg('bilhete')
def _():
    c = Ico()
    c.shape(c.mask_poly([(3, 6), (24, 3), (25, 21), (4, 24)]), A('loiro', 2, 4))
    c.shape(c.mask_ell(1, 4, 7, 26), A('loiro', 1, 3))
    c.shape(c.mask_ell(22, 1, 27, 23), A('loiro', 1, 3))
    for y in (9, 13, 17): c.shape(c.mask_line([(8, y), (20, y - 1)], 1), ['couro.1'], 'flat', False)
    c.shape(c.mask_ell(10, 18, 16, 24), A('rubi', 1, 3))
    return c.finish()

@reg('pele')
def _():
    c = Ico()
    c.shape(c.mask_poly([(4, 3), (10, 6), (18, 5), (24, 2), (23, 10), (26, 15), (22, 20), (24, 26), (16, 23), (10, 25), (4, 26), (6, 18), (2, 13), (6, 9)]), A('couro', 0, 2) + ['loiro.0'])
    c.shape(c.mask_ell(8, 9, 20, 20), ['couro.2', 'loiro.0'], 'flat')
    return c.finish()

@reg('presa')
def _():
    c = Ico()
    c.shape(c.mask_poly([(6, 24), (12, 26), (16, 18), (21, 9), (24, 2), (18, 8), (11, 15)]), A('aco', 3, 5))
    c.shape(c.mask_ell(4, 21, 13, 27), A('loiro', 1, 2))
    return c.finish()

@reg('escama')
def _():
    c = Ico()
    for (x, y) in [(4, 4), (13, 7), (6, 14)]:
        c.shape(c.mask_poly([(x, y + 3), (x + 5, y), (x + 10, y + 3), (x + 10, y + 9), (x + 5, y + 13), (x, y + 9)]), A('leaf', 0, 2) + ['sky.2'])
    return c.finish()

@reg('teia')
def _():
    c = Ico(); m = np.zeros((N, N), bool)
    for a in range(0, 360, 45):
        r = math.radians(a); m |= c.mask_line([(14, 14), (14 + math.cos(r) * 13, 14 + math.sin(r) * 13)], 1)
    for R in (4, 8, 12):
        pts = [(14 + math.cos(math.radians(a)) * R, 14 + math.sin(math.radians(a)) * R) for a in range(0, 361, 45)]
        m |= c.mask_line(pts, 1)
    c.shape(m, ['aco.4', 'aco.5'], 'flat', False)
    return c.finish()

@reg('cristal')
def _():
    c = Ico()
    c.shape(c.mask_poly([(9, 26), (5, 14), (10, 4), (14, 14), (14, 26)]), A('roxo', 1, 4))
    c.shape(c.mask_poly([(14, 26), (14, 12), (19, 2), (24, 12), (21, 26)]), A('roxo', 1, 4))
    c.shape(c.mask_poly([(3, 26), (2, 19), (6, 16), (9, 26)]), A('roxo', 1, 3))
    c.pts([(10, 7), (19, 5), (20, 6)], 'eye')
    return c.finish(glow='roxo.1')

@reg('lodo')
def _():
    c = Ico()
    c.shape(c.mask_poly([(2, 25), (4, 16), (9, 9), (14, 5), (20, 9), (24, 16), (26, 25)]) | c.mask_ell(1, 21, 27, 27), A('leaf', 0, 2))
    c.shape(c.mask_ell(8, 9, 13, 14), ['leaf.2'], 'flat', False); c.pts([(9, 10)], 'eye')
    c.shape(c.mask_ell(17, 17, 21, 21), ['leaf.0'], 'flat', False)
    return c.finish()

@reg('carapaca')
def _():
    c = Ico()
    c.shape(c.mask_ell(2, 5, 26, 25), A('rubi', 0, 3))
    for y in (11, 16, 21): c.shape(c.mask_line([(3, y), (25, y)], 1) & c.mask_ell(2, 5, 26, 25), ['rubi.0'], 'flat', False)
    c.shape(c.mask_line([(14, 6), (14, 24)], 1), ['rubi.0'], 'flat', False)
    c.pts([(8, 8), (9, 8)], 'rubi.4')
    return c.finish()

@reg('ferrao')
def _():
    c = Ico()
    c.shape(c.mask_poly([(4, 26), (8, 18), (12, 10), (17, 4), (24, 2), (20, 6), (15, 12), (11, 20), (9, 27)]), A('rubi', 0, 3))
    c.shape(c.mask_poly([(24, 2), (27, 1), (22, 7)]), A('aco', 3, 5))
    for t in (.3, .55, .8): c.pts([(int(9 + 10 * t), int(24 - 18 * t))], 'rubi.0')
    return c.finish()

@reg('erva')
def _():
    c = Ico()
    c.shape(c.mask_line([(14, 26), (14, 8)], 1.4), ['leaf.0'], 'flat', False)
    for (x, y, s) in [(14, 8, 0), (14, 14, -1), (14, 14, 1), (14, 20, -1), (14, 20, 1)]:
        if s == 0: c.shape(c.mask_ell(10, 1, 18, 11), A('leaf', 0, 2) + ['aco.4'])
        else: c.shape(c.mask_poly([(x, y), (x + s * 6, y - 6), (x + s * 12, y - 4), (x + s * 7, y + 2)]), A('leaf', 0, 2) + ['aco.4'])
    return c.finish()

@reg('fragmento')
def _():
    c = Ico()
    c.shape(c.mask_poly([(4, 8), (16, 2), (26, 10), (22, 24), (8, 26), (2, 18)]), A('aco', 0, 3))
    c.shape(c.mask_line([(12, 8), (12, 20), (18, 14)], 1.6), ['sky.1', 'sky.2'], 'flat', False)
    return c.finish(glow='sky.0')

@reg('pedra')
def _():
    c = Ico()
    c.shape(c.mask_poly([(3, 20), (6, 9), (14, 3), (22, 6), (26, 16), (21, 25), (9, 26)]), ['roxo.0', 'metal.0', 'metal.1', 'metal.2'])
    c.shape(c.mask_line([(8, 10), (14, 5)], 1), ['metal.3'], 'flat', False)
    c.shape(c.mask_line([(14, 13), (21, 21)], 1), ['roxo.0'], 'flat', False)
    return c.finish()

@reg('gelo')
def _():
    c = Ico()
    c.shape(c.mask_poly([(14, 1), (20, 8), (18, 26), (10, 26), (8, 8)]), A('sky', 0, 2) + ['aco.5'])
    c.shape(c.mask_poly([(4, 14), (8, 10), (10, 26), (5, 25)]) | c.mask_poly([(24, 12), (20, 10), (19, 26), (25, 24)]), A('sky', 0, 2))
    c.pts([(12, 6), (13, 5)], 'eye')
    return c.finish(glow='sky.0')

@reg('coracao')
def _():
    c = Ico()
    c.shape(c.mask_ell(3, 3, 25, 25), A('rubi', 0, 3) + ['ouro.3'])
    m = c.mask_line([(6, 10), (12, 14), (10, 20)], 1) | c.mask_line([(12, 14), (20, 11), (23, 17)], 1) | c.mask_line([(20, 11), (18, 5)], 1)
    c.shape(m & c.mask_ell(3, 3, 25, 25), ['ouro.3', 'ouro.4'], 'flat', False)
    return c.finish(glow='rubi.1')

@reg('juba')
def _():
    c = Ico()
    for k in range(5):
        c.shape(c.mask_poly([(4 + k * 4, 26), (8 + k * 4, 26), (12 + k * 3, 4 + (k % 2) * 3), (9 + k * 3, 2 + (k % 2) * 3)]), A('aco', 2, 5))
    c.shape(c.mask_line([(3, 23), (24, 23)], 2), A('couro', 0, 2), 'flat', False)
    return c.finish()

@reg('cogumelo')
def _():
    c = Ico()
    c.shape(c.mask_poly([(11, 14), (17, 14), (18, 26), (10, 26)]), A('aco', 3, 5))
    c.shape(c.mask_ell(2, 3, 26, 18) & c.mask_poly([(0, 0), (28, 0), (28, 15), (0, 15)]), A('sky', 0, 2))
    for (x, y) in [(8, 7), (15, 5), (19, 10), (11, 11)]: c.shape(c.mask_ell(x - 1.5, y - 1.5, x + 1.5, y + 1.5), ['aco.5'], 'flat', False)
    return c.finish(glow='sky.0')

@reg('rede')
def _():
    c = Ico(); m = np.zeros((N, N), bool)
    for k in range(-2, 7):
        m |= c.mask_line([(k * 5, 2), (k * 5 + 14, 26)], 1) | c.mask_line([(k * 5 + 14, 2), (k * 5, 26)], 1)
    blob = c.mask_ell(2, 3, 26, 26)
    c.shape(m & blob, ['couro.1', 'couro.2'], 'flat', False)
    c.shape(c.mask_line([(4, 8), (24, 6)], 2), A('loiro', 0, 2), 'flat', False)
    return c.finish()

@reg('punho_brasa')
def _():
    c = Ico()
    for x in (5, 12, 19): c.shape(c.mask_poly([(x, 12), (x + 3, 2), (x + 7, 12)]) | c.mask_poly([(x + 2, 12), (x + 5, 5), (x + 7, 12)]), ['rubi.2', 'rubi.3', 'ouro.3'], 'flat')
    c.shape(c.mask_poly([(4, 12), (24, 12), (25, 22), (21, 26), (7, 26), (3, 21)]), A('aco', 1, 4))
    for x in (8, 13, 18): c.shape(c.mask_line([(x, 13), (x, 18)], 1), ['aco.1'], 'flat', False)
    return c.finish(glow='rubi.1')

@reg('glandula_duna')
def _():
    c = Ico()
    c.shape(c.mask_ell(3, 6, 25, 25), A('ouro', 0, 3))
    c.shape(c.mask_line([(8, 12), (14, 16), (19, 11)], 1) | c.mask_line([(14, 16), (13, 22)], 1), ['rubi.2'], 'flat', False)
    c.shape(c.mask_poly([(12, 6), (14, 1), (16, 6)]), ['ouro.1', 'ouro.2'])
    return c.finish()

@reg('olho_vazio_wb')
def _():
    c = Ico()
    c.shape(c.mask_ell(1, 6, 27, 22), A('roxo', 0, 2))
    c.shape(c.mask_ell(5, 8, 23, 20), ['aco.4', 'aco.5'])
    c.shape(c.mask_ell(9, 9, 19, 19), A('roxo', 2, 4))
    c.shape(c.mask_ell(12, 11, 16, 17), ['fundo.0'], 'flat', False); c.pts([(11, 11)], 'eye')
    return c.finish(glow='roxo.1')

@reg('brasa')
def _():
    c = Ico()
    c.shape(c.mask_poly([(4, 18), (9, 9), (18, 7), (24, 14), (22, 24), (10, 26)]), ['roxo.0', 'rubi.1', 'rubi.2', 'rubi.3'])
    m = c.mask_line([(8, 17), (13, 13), (18, 15), (21, 12)], 1.2) | c.mask_line([(13, 13), (14, 22)], 1.2)
    c.shape(m, ['ouro.3', 'ouro.4'], 'flat', False)
    return c.finish(glow='rubi.1')

@reg('presa_duna')
def _():
    c = Ico()
    c.shape(c.mask_poly([(3, 26), (9, 27), (15, 19), (21, 12), (26, 2), (20, 6), (12, 13), (6, 19)]), A('loiro', 2, 4))
    c.shape(c.mask_ell(1, 22, 10, 28), A('couro', 0, 2))
    c.shape(c.mask_line([(9, 19), (14, 15)], 1) | c.mask_line([(14, 13), (19, 9)], 1), ['loiro.1'], 'flat', False)
    return c.finish()

@reg('tinta')
def _():
    c = Ico()
    c.shape(c.mask_poly([(9, 8), (19, 8), (24, 15), (22, 26), (6, 26), (4, 15)]), ['fundo.0', 'roxo.0', 'roxo.1'])
    c.shape(c.mask_poly([(11, 3), (17, 3), (17, 8), (11, 8)]), A('aco', 2, 4))
    c.shape(c.mask_line([(18, 1), (24, 7), (27, 12)], 1.2), A('aco', 3, 5), 'flat', False)
    c.pts([(8, 15), (9, 14)], 'roxo.3')
    return c.finish(glow='roxo.1')

ORDEM = list(IT)
if __name__ == '__main__':
    from PIL import Image
    import pal
    pal.P.update({'fundo.0': '#0c0a12'})
    out = {}; sheet = Image.new('RGB', (6 * 32, 6 * 32), (23, 19, 31))
    for i, n in enumerate(ORDEM):
        d = IT[n](); out[n] = d; j = i + 4
        for y, row in enumerate(d['rows']):
            for x, ch in enumerate(row.replace('|', '')):
                if ch != '.': sheet.putpixel(((j % 6) * 32 + 2 + x, (j // 6) * 32 + 2 + y), pal.rgb(pal.P[d['keys'][ch]]))
    json.dump(out, open('itens.json', 'w')); sheet.resize((768, 768), Image.NEAREST).save('/tmp/itens.png'); print(len(ORDEM))
