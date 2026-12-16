"""Galope do cavalo em cutout: das 3 poses que já existem (parado, passo, passo espelhado) monta 9 quadros por direção
(0 = parado, 1-8 = galope). Na vista de baixo (cabeça para baixo) o cavalo é cortado em rabo, corpo e cabeça:
cabeça e pescoço balançam para a frente e para trás, rabo abana, corpo estica e encolhe um pouco no ritmo das patas.
Entrada: ref_ui/montarias_3q.png (gpt/cavalos.py) -> dist/img/montarias.png (9 x 16 células de 128)."""
import math, numpy as np
from PIL import Image
C = 128; src = Image.open('ref_ui/montarias_3q.png').convert('RGBA')
ROTA = {0: 0, 1: -90, 2: 90, 3: 180}
PERNAS = [1, 1, 0, 2, 2, 0, 1, 2]   # que pose de pata usa em cada quadro do galope (0 parado, 1 passo, 2 passo espelhado)
out = Image.new('RGBA', (C * 9, C * 16))
def partes(im):
    a = np.array(im); ys = np.nonzero(a[..., 3].any(1))[0]; y0, y1 = ys.min(), ys.max(); L = y1 - y0
    rabo, cab = y0 + int(L * .2), y0 + int(L * .72)
    def faixa(a0, a1): b = a.copy(); b[:a0] = 0; b[a1:] = 0; return Image.fromarray(b)
    return faixa(0, rabo + 5), faixa(rabo, cab), faixa(cab - 5, C), (rabo, cab)   # rabo e cabeça entram 5 px no corpo: sem fresta
for mt in range(4):
    poses = [src.crop((f * C, mt * 4 * C, f * C + C, mt * 4 * C + C)) for f in range(3)]
    quadros = [poses[0]]
    for f in range(8):
        ph = f / 8 * 2 * math.pi
        rb, co, ca, (yr, yc) = partes(poses[PERNAS[f]])
        q = Image.new('RGBA', (C, C))
        est = 1 + .03 * math.sin(ph * 2)          # corpo estica / encolhe 2x por ciclo
        cw, ch = co.size; co2 = co.resize((cw, round(ch * est)), Image.NEAREST); dy = -round((ch * est - ch) * (yr + yc) / 2 / ch)
        q.alpha_composite(rb.rotate(9 * math.sin(ph), resample=Image.NEAREST, center=(C // 2, yr)), (0, dy - round(1.2 * math.sin(ph * 2))))
        q.alpha_composite(ca, (0, round(dy + (ch * est - ch) + 2 * math.sin(ph * 2 + .8))))
        q.alpha_composite(co2, (0, dy))   # corpo por cima das emendas
        quadros.append(q)
    for d in range(4):
        for fi, q in enumerate(quadros):
            cell = q.rotate(ROTA[d], resample=Image.NEAREST) if ROTA[d] else q
            out.alpha_composite(cell, (fi * C, (mt * 4 + d) * C))
out.save('dist/img/montarias.png', optimize=True)
prev = Image.new('RGBA', (C * 9, C * 2), (90, 140, 60, 255)); prev.alpha_composite(out.crop((0, 0, C * 9, C)), (0, 0)); prev.alpha_composite(out.crop((0, C, C * 9, C * 2)), (0, C))
prev.resize((C * 9 * 2 // 2 * 2 // 2 * 2 // 2, C * 2)).save('/tmp/galope.png'); print('ok', out.size)
