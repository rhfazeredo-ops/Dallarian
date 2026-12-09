# ícone: cabeça de cavalo de perfil (olhando para a esquerda), 28x28, rampa 'pelo' recolorida por código
from ico import Ico
A = lambda n, a, b: [f'{n}.{i}' for i in range(a, b + 1)]
def cabeca():
    c = Ico()
    c.shape(c.mask_poly([(20, 27), (12, 27), (13, 18), (16, 9), (21, 5), (25, 8), (26, 18), (27, 27)]), A('pelo', 0, 4))   # pescoço
    c.shape(c.mask_poly([(16, 8), (8, 13), (2, 19), (2, 23), (6, 24), (12, 21), (17, 17), (21, 10)]), A('pelo', 0, 4))      # cabeça e focinho
    c.shape(c.mask_ell(1, 19, 7, 25), A('pelo', 1, 3))
    c.shape(c.mask_poly([(17, 7), (19, 1), (21, 7)]), ['pelo.1', 'pelo.2'])                                                   # orelha
    c.shape(c.mask_poly([(21, 5), (25, 6), (28, 14), (28, 27), (25, 27), (25, 16), (22, 9)]), A('crina', 0, 2))             # crina
    c.pts([(12, 13), (13, 13)], 'outline'); c.pts([(12, 12)], 'eye')                                                          # olho
    c.pts([(3, 21)], 'crina.0')                                                                                               # narina
    c.shape(c.mask_line([(5, 20), (16, 12)], 1.1) | c.mask_line([(14, 14), (15, 21)], 1.1), ['couro.0', 'couro.1'], 'flat', False)  # cabresto
    c.pts([(15, 13)], 'ouro.3'); c.pts([(5, 20)], 'ouro.3')
    return c.finish()
