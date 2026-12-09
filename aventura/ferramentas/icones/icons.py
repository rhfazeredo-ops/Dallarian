import json, math, numpy as np
from ico import Ico, N
from scipy import ndimage
A = lambda n, a, b: [f'{n}.{i}' for i in range(a, b + 1)]
IC = {}
def reg(nome):
    def d(f): IC[nome] = f; return f
    return d

@reg('golpe')
def _():
    c = Ico()
    c.shape(c.mask_line([(4, 25), (15, 14)], 3), A('couro', 0, 2))
    c.shape(c.mask_line([(6.5, 22.5), (8.5, 20.5)], 3.6), A('ouro', 1, 3))
    head = c.mask_poly([(9, 11), (18, 2), (27, 11), (18, 20)]); c.shape(head, A('aco', 1, 5))
    c.shape(c.mask_poly([(14, 11), (18, 7), (22, 11), (18, 15)]), A('azul', 1, 4))
    c.shape(c.mask_line([(10, 10), (18, 2)], 1.3) & head, ['ouro.3'], 'flat', False)
    c.shape(c.mask_line([(18, 20), (27, 11)], 1.3) & head, ['ouro.1'], 'flat', False)
    for (x, y) in [(22, 21), (24, 22), (25, 24), (20, 24), (23, 25)]: c.pts([(x, y)], 'ouro.4')
    c.pts([(4, 5), (3, 7), (6, 3)], 'aco.4')
    return c.finish()

@reg('martelo_luz')
def _():
    c = Ico(); yy, xx = np.mgrid[0:N, 0:N]
    # raios de luz atrás
    for a in range(0, 360, 30):
        r = math.radians(a); c.shape(c.mask_line([(14, 11), (14 + math.cos(r) * 13, 11 + math.sin(r) * 13)], 1) & ~c.mask_ell(8, 5, 20, 17), ['ouro.2'], 'flat', False)
    c.shape(c.mask_ell(7, 4, 21, 18), A('ouro', 2, 4), 'round', False)
    c.shape(c.mask_line([(14, 13), (14, 26)], 3), A('couro', 0, 2))
    c.shape(c.mask_poly([(7, 6), (21, 6), (21, 14), (7, 14)]), A('ouro', 1, 4))
    c.shape(c.mask_poly([(11, 8), (17, 8), (17, 12), (11, 12)]), A('loiro', 2, 4))
    c.pts([(9, 7), (10, 7), (8, 8)], 'ouro.4')
    return c.finish()

@reg('terra_santa')
def _():
    c = Ico()
    c.shape(c.mask_ell(1, 13, 27, 26), A('ouro', 0, 2), 'flat')
    c.shape(c.mask_ell(3, 15, 25, 24), A('ouro', 1, 3))
    c.shape(c.mask_ell(7, 17, 21, 22), A('ouro', 3, 4), 'round', False)
    for x in (5, 9, 14, 19, 23):                                                     # pilares de luz
        top = 4 + (x * 7) % 6; c.shape(c.mask_line([(x, top), (x, 19)], 1.6), ['ouro.3', 'ouro.4'], 'flat', False)
    c.pts([(4, 19), (24, 19), (13, 23), (8, 21), (20, 21)], 'eye')
    return c.finish()

@reg('escudo_luz')
def _():
    c = Ico(); yy, xx = np.mgrid[0:N, 0:N]; r = np.hypot(xx - 13.5, yy - 13.5)
    c.shape((r <= 13) & (r > 11.5), ['ouro.3', 'ouro.4'], 'flat', False)
    c.shape((r <= 11.5) & (((xx + yy) % 3) == 0), ['ouro.1'], 'flat', False)
    shield = c.mask_poly([(8, 7), (20, 7), (20, 14), (14, 21), (8, 14)]); c.shape(shield, A('azul', 1, 4))
    c.shape(c.mask_line([(14, 9), (14, 18)], 1.4) | c.mask_line([(10, 12), (18, 12)], 1.4), ['ouro.3', 'ouro.4'], 'flat', False)
    c.pts([(6, 6), (7, 5), (5, 8)], 'eye')
    return c.finish()

@reg('critico')
def _():
    c = Ico()
    star = []
    for i in range(16):
        a = math.radians(i * 22.5 - 90); rr = 13 if i % 2 == 0 else 5
        if i % 4 == 2: rr = 8
        star.append((14 + math.cos(a) * rr, 14 + math.sin(a) * rr))
    c.shape(c.mask_poly(star), A('rubi', 1, 4))
    c.shape(c.mask_ell(10, 10, 18, 18), ['rubi.4', 'eye'], 'round', False)
    c.shape(c.mask_line([(4, 24), (23, 5)], 2), A('aco', 3, 5), 'flat', False)        # lâmina cortando
    c.shape(c.mask_line([(3, 25), (6, 22)], 3), A('ouro', 1, 3))
    return c.finish()

@reg('vigor')
def _():
    c = Ico(); yy, xx = np.mgrid[0:N, 0:N]
    heart = c.mask_ell(3, 5, 15, 17) | c.mask_ell(13, 5, 25, 17) | c.mask_poly([(4, 13), (24, 13), (14, 25)])
    c.shape(heart, A('rubi', 0, 4))
    c.shape(c.mask_ell(6, 8, 10, 12), ['rubi.4', 'eye'], 'flat', False)
    c.pts([(14, 9), (14, 10)], 'rubi.1')
    return c.finish(glow='rubi.1')

@reg('sabedoria')
def _():
    c = Ico()
    drop = c.mask_ell(6, 10, 22, 26) | c.mask_poly([(7, 15), (14, 2), (21, 15)])
    c.shape(drop, A('azul', 0, 4))
    c.shape(c.mask_line([(10, 14), (9, 19)], 1.6), ['azul.4', 'eye'], 'flat', False)
    c.pts([(13, 6), (12, 8)], 'azul.4')
    return c.finish(glow='azul.1')

@reg('velocidade')
def _():
    c = Ico()
    c.shape(c.mask_poly([(4, 6), (12, 6), (12, 17), (21, 18), (24, 21), (24, 25), (4, 25)]), A('couro', 0, 2))   # bota
    c.shape(c.mask_poly([(4, 22), (24, 22), (24, 25), (4, 25)]), A('couro', 0, 1), 'flat')
    c.shape(c.mask_poly([(4, 6), (12, 6), (12, 9), (4, 9)]), A('ouro', 1, 3))
    wing = c.mask_poly([(12, 11), (25, 3), (23, 7), (26, 7), (22, 11), (25, 12), (13, 16)])
    c.shape(wing, ['aco.3', 'aco.4', 'aco.5'])
    c.pts([(16, 10), (19, 8), (18, 12)], 'aco.3')
    return c.finish()

@reg('resistencia')
def _():
    c = Ico()
    sh = c.mask_poly([(4, 3), (24, 3), (24, 14), (14, 26), (4, 14)]); c.shape(sh, A('aco', 1, 4))
    c.shape(c.mask_poly([(7, 6), (21, 6), (21, 14), (14, 22), (7, 14)]), A('azul', 1, 3))
    lion = c.mask_ell(10, 8, 18, 16) | c.mask_poly([(12, 15), (16, 15), (17, 19), (11, 19)])   # cabeça de leão
    c.shape(lion, A('ouro', 1, 4))
    c.pts([(12, 11), (16, 11)], 'outline'); c.pts([(14, 13)], 'ouro.0')
    return c.finish()

@reg('poder')
def _():
    c = Ico()
    for a in range(0, 360, 45):
        r = math.radians(a + 22.5); c.shape(c.mask_poly([(14 + math.cos(r - .3) * 6, 14 + math.sin(r - .3) * 6), (14 + math.cos(r) * 14, 14 + math.sin(r) * 14), (14 + math.cos(r + .3) * 6, 14 + math.sin(r + .3) * 6)]), A('ouro', 1, 3), 'flat', False)
    c.shape(c.mask_ell(5, 5, 23, 23), A('ouro', 2, 4), 'round', False)
    cross = c.mask_poly([(12, 3), (16, 3), (16, 9), (23, 9), (23, 13), (16, 13), (16, 25), (12, 25), (12, 13), (5, 13), (5, 9), (12, 9)])
    c.shape(cross, ['aco.3', 'aco.4', 'aco.5'])
    c.pts([(14, 11)], 'ouro.3')
    return c.finish()

@reg('elemental')
def _():
    c = Ico()
    c.shape(c.mask_poly([(7, 0), (12, 7), (12, 12), (2, 12), (2, 7), (5, 5)]), A('rubi', 1, 4))
    c.shape(c.mask_poly([(7, 5), (10, 9), (9, 12), (5, 12), (4, 9)]), ['ouro.3', 'ouro.4'], 'flat', False)
    c.shape(c.mask_ell(15, 5, 25, 13) | c.mask_poly([(15, 9), (20, 0), (25, 9)]), A('azul', 1, 4))
    c.shape(c.mask_ell(2, 15, 12, 25), A('leaf', 0, 2)); c.pts([(4, 18), (8, 17), (7, 21), (10, 20)], 'leaf.2')
    c.shape(c.mask_poly([(22, 14), (16, 21), (20, 21), (16, 27), (25, 19), (21, 19), (25, 14)]), A('roxo', 2, 4))
    return c.finish()

@reg('bencao')
def _():
    c = Ico(); yy, xx = np.mgrid[0:N, 0:N]; r = np.hypot((xx - 13) / 2.0, yy - 3)
    c.shape((np.abs(r - 3) < .8), ['ouro.3', 'ouro.4'], 'flat', False)
    c.shape(c.mask_poly([(11, 15), (6, 5), (10, 8), (12, 6), (15, 11), (16, 15)]), ['aco.3', 'aco.4', 'aco.5'])   # asa de cima
    body = c.mask_ell(6, 13, 20, 21) | c.mask_ell(17, 10, 24, 16)
    c.shape(body, ['aco.3', 'aco.4', 'aco.5'])
    c.shape(c.mask_poly([(8, 17), (1, 15), (3, 19), (1, 22), (8, 20)]), ['aco.3', 'aco.4'])   # cauda
    c.shape(c.mask_poly([(14, 16), (5, 23), (17, 20)]), ['aco.2', 'aco.3', 'aco.4'])   # asa de baixo
    c.shape(c.mask_poly([(24, 12), (27, 13), (24, 14)]), ['ouro.2', 'ouro.3'], 'flat', False)
    c.pts([(21, 12)], 'outline')
    return c.finish(glow='ouro.1')

def pocao(ramp):
    c = Ico()
    c.shape(c.mask_ell(4, 9, 24, 27), ['aco.2', 'aco.3'], 'flat')                       # vidro
    c.shape(c.mask_ell(6, 13, 22, 26), ramp)                                             # líquido
    c.shape(c.mask_poly([(11, 4), (17, 4), (17, 11), (11, 11)]), ['aco.2', 'aco.3', 'aco.4'])   # gargalo
    c.shape(c.mask_poly([(10, 1), (18, 1), (18, 5), (10, 5)]), A('couro', 0, 2))         # rolha
    c.shape(c.mask_line([(8, 16), (8, 21)], 1.5), ['eye'], 'flat', False); c.pts([(10, 14)], 'eye')
    return c.finish()
reg('pocao_vida')(lambda: pocao(A('rubi', 0, 4)))
reg('pocao_mana')(lambda: pocao(A('azul', 0, 4)))

@reg('regresso')
def _():
    c = Ico()
    c.shape(c.mask_ell(3, 5, 25, 25), ['sky.0', 'sky.1', 'azul.3', 'sky.2', 'azul.4'])
    rune = c.mask_line([(14, 9), (14, 21)], 1.6) | c.mask_line([(10, 13), (14, 9), (18, 13)], 1.6) | c.mask_line([(10, 18), (18, 18)], 1.6)
    c.shape(rune & c.mask_ell(4, 6, 24, 24), ['ouro.3', 'ouro.4'], 'flat', False)
    c.pts([(7, 9), (8, 8)], 'eye')
    return c.finish(glow='azul.2')

@reg('grifo')
def _():
    c = Ico()
    c.shape(c.mask_poly([(3, 27), (6, 14), (12, 6), (19, 4), (24, 8), (25, 13), (20, 16), (17, 27)]), ['aco.3', 'aco.4', 'aco.5'])   # cabeça branca
    c.shape(c.mask_poly([(3, 27), (6, 18), (10, 22), (13, 18), (17, 27)]), A('ouro', 1, 3))   # penas do pescoço
    c.shape(c.mask_poly([(22, 9), (27, 12), (25, 17), (21, 14)]), A('ouro', 2, 4))     # bico
    c.pts([(25, 15), (24, 16)], 'ouro.1')
    c.shape(c.mask_ell(16, 8, 20, 11), ['ouro.3'], 'flat', False); c.pts([(18, 9)], 'outline')
    c.shape(c.mask_poly([(12, 6), (8, 1), (15, 5)]), ['aco.4', 'aco.5'], 'flat', False)   # tufo
    return c.finish()

ORDEM = ['golpe', 'martelo_luz', 'terra_santa', 'escudo_luz', 'critico', 'vigor', 'sabedoria', 'velocidade',
         'resistencia', 'poder', 'elemental', 'bencao', 'pocao_vida', 'pocao_mana', 'regresso', 'grifo']
if __name__ == '__main__':
    from PIL import Image
    import pal
    out = {}; sheet = Image.new('RGB', (4 * 32, 4 * 32), (23, 19, 31))
    for i, n in enumerate(ORDEM):
        d = IC[n](); out[n] = d
        for y, row in enumerate(d['rows']):
            for x, ch in enumerate(row.replace('|', '')):
                if ch != '.': sheet.putpixel(((i % 4) * 32 + 2 + x, (i // 4) * 32 + 2 + y), pal.rgb(pal.P[d['keys'][ch]]))
    json.dump(out, open('icons.json', 'w')); sheet.resize((512, 512), Image.NEAREST).save('/tmp/ic.png')
