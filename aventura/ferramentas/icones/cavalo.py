# Cavalo de montaria visto de cima (cabeça para baixo = olhando para 'down'), 40x64, 3 quadros: parado, passo A, passo B
import json
from ico2 import Ico, W, H
A = lambda n, a, b: [f'{n}.{i}' for i in range(a, b + 1)]
PELO = A('pelo', 0, 4); CRINA = A('crina', 0, 2)
def cavalo(passo=0):
    c = Ico(); d = 2 * passo
    # pernas: só aparecem um pouco andando (de cima o corpo cobre)
    if passo:
        for (x, y, s) in [(11, 14, -1), (29, 14, 1), (12, 40, 1), (28, 40, -1)]:
            yy = y + d * s * 2
            c.shape(c.mask_ell(x - 2, yy - 2, x + 2, yy + 3), ['pelo.1', 'pelo.2'])
    # cauda solta
    c.shape(c.mask_poly([(18, 12), (22, 12), (22 + passo, 6), (21 + 2 * passo, 0), (18 + 2 * passo, 1), (18 + passo, 6)]), CRINA)
    # corpo comprido: anca, barril e peito
    c.shape(c.mask_ell(11, 7, 29, 30) | c.mask_ell(11, 22, 29, 44) | c.mask_poly([(11, 18), (29, 18), (29, 34), (11, 34)]), PELO)
    # pescoço e cabeça estreita e comprida
    c.shape(c.mask_poly([(14, 38), (26, 38), (24, 50), (16, 50)]), PELO)
    c.shape(c.mask_poly([(16, 47), (24, 47), (23, 60), (21, 63), (19, 63), (17, 60)]), PELO)
    c.shape(c.mask_poly([(17, 56), (23, 56), (22, 62), (18, 62)]), A('pelo', 2, 4))   # focinho mais claro
    c.pts([(19, 62), (21, 62)], 'crina.0')
    c.shape(c.mask_poly([(15, 49), (16, 45), (18, 48)]) | c.mask_poly([(25, 49), (24, 45), (22, 48)]), ['pelo.1', 'pelo.2'], 'flat', False)   # orelhas
    c.shape(c.mask_line([(20, 37), (20, 50)], 2), CRINA, 'flat', False)   # crina
    c.pts([(17, 52), (23, 52)], 'crina.0')                                # olhos
    # manta com friso dourado e sela
    manta = c.mask_poly([(11, 17), (29, 17), (30, 32), (10, 32)])
    c.shape(manta, A('azul', 1, 3))
    c.shape(manta & ~c.mask_poly([(13, 19), (27, 19), (28, 30), (12, 30)]), ['ouro.2', 'ouro.3'], 'flat', False)
    c.shape(c.mask_ell(14, 18, 26, 31), A('couro', 0, 2))
    c.shape(c.mask_ell(16, 20, 24, 27), ['couro.2'], 'flat', False)
    return c.finish()
if __name__ == '__main__':
    from PIL import Image
    import sys; sys.path.insert(0, '.'); import pal
    pal.P.update({'pelo.0': '#2a1a10', 'pelo.1': '#4a2c18', 'pelo.2': '#6e4224', 'pelo.3': '#94603a', 'pelo.4': '#b8845a', 'crina.0': '#140c08', 'crina.1': '#2a1a12', 'crina.2': '#43291c'})
    out = {}; sh = Image.new('RGB', (W * 3 + 8, H), (90, 130, 70))
    for i, p in enumerate((0, 1, -1)):
        d = cavalo(p); out[i] = d
        for y, row in enumerate(d['rows']):
            for x, ch in enumerate(row.replace('|', '')):
                if ch != '.': sh.putpixel((i * (W + 4) + x, y), pal.rgb(pal.P[d['keys'][ch]]))
    json.dump(out, open('cavalo.json', 'w')); sh.resize((sh.width * 5, sh.height * 5), Image.NEAREST).save('/tmp/cavalo.png')
