"""Pés que aparecem andando, para heróis vistos de cima: bota com punho dourado. O pé da frente sai da silhueta do corpo
e o de trás aparece atrás; o alcance é medido na silhueta (sem partes finas como arco/corda) em cada direção."""
import numpy as np
from PIL import Image, ImageDraw
from scipy import ndimage
INK = (34, 18, 20, 255)
def pe(cal=(78, 28, 34), bot=(104, 54, 32)):
    sh = lambda c, k: tuple(min(255, int(v * k)) for v in c) + (255,)
    im = Image.new('RGBA', (8, 13)); d = ImageDraw.Draw(im)
    d.rounded_rectangle([0, 0, 7, 12], 3, fill=INK)
    d.rectangle([1, 1, 6, 3], fill=sh(cal, 1)); d.rectangle([1, 4, 6, 5], fill=(226, 176, 58, 255)); d.point((2, 4), fill=(255, 230, 140, 255))
    d.line([(1, 5), (6, 5)], fill=(160, 110, 40, 255))
    d.rounded_rectangle([1, 6, 6, 11], 2, fill=sh(bot, 1)); d.line([(2, 7), (2, 10)], fill=sh(bot, 1.35)); d.line([(5, 8), (5, 11)], fill=sh(bot, .68))
    return im.resize((10, 16), Image.NEAREST)
FW = [(0, 1), (-1, 0), (1, 0), (0, -1)]; ROTA = [0, -90, 90, 180]
def fazer(corpos, C=128, lat=5, frente=4, tras=3, so_tras=False, **cor):
    """corpos: 4 imagens CxC do corpo parado (baixo, esquerda, direita, cima). Devolve legs(i, passo) -> camada CxC."""
    P = pe(**cor); reach = []
    for i, c in enumerate(corpos):
        m = ndimage.binary_erosion(np.array(c)[..., 3] > 0, iterations=2); fx, fy = FW[i]; px, py = -fy, fx; rr = []
        for l in (-lat, lat):
            par = []
            for sg in (1, -1):
                best = 0
                for t in range(1, 60):
                    x = round(C / 2 + px * l + fx * t * sg); y = round(C / 2 + py * l + fy * t * sg)
                    if 0 <= x < C and 0 <= y < C and m[y, x]: best = t
                par.append(best)
            rr.append(par)
        reach.append(rr)
    def legs(i, step):
        L = Image.new('RGBA', (C, C)); s = [0, 1, 0, -1][step % 4]
        if s == 0: return L
        fx, fy = FW[i]; px, py = -fy, fx; p = P.rotate(ROTA[i], resample=Image.NEAREST, expand=True)
        for k, l in enumerate((-lat, lat)):
            fr, bk = reach[i][k]; adiante = (s > 0) == (k == 0)
            if so_tras and adiante: continue   # pé da frente fica escondido (arco e braços na frente do corpo)
            t = fr + frente if adiante else -(bk + tras)
            x = C / 2 + px * l + fx * t; y = C / 2 + py * l + fy * t
            L.alpha_composite(p, (int(round(x - p.width / 2)), int(round(y - p.height / 2))))
        return L
    return legs
