"""Lobo Espectral do Saber com a arte do dono (vista de cima, cabeça para baixo). Faz img/mt/mt16.png (HD), as linhas mt16 do montarias.png
(128, reduzido do HD) e o ícone img/mtp.png (cabeça). Uso: python3 gpt/montaria_saber_arte.py"""
import numpy as np
from PIL import Image
exec(open('gpt/montarias_hd.py').read().split('# cavalos:')[0])
_v = velho; velho = lambda mt: _v(15)   # mesmo tamanho dos lobos (mt15)
REF = '../dallarian/aventura/ref/montarias/lobo_saber_dono.png'
p = pecas(REF, 20000); im = max(p, key=lambda t: t[2].width * t[2].height)[2]
y0, x0, _ = max(p, key=lambda t: t[2].width * t[2].height)
full = Image.new('RGBA', (1024, 1536)); full.alpha_composite(im, (x0, y0))
def pose(lado, rabo):   # patas alternadas (diagonais) + rabo balançando; lado = +1/-1
    a = full.copy(); out = Image.new('RGBA', a.size)
    pats = {'te': (240, 690, 340, 820), 'td': (690, 690, 790, 820), 'fe': (280, 1230, 385, 1350), 'fd': (635, 1230, 740, 1350)}
    sh = {'te': 22 * lado, 'fd': 22 * lado, 'td': -22 * lado, 'fe': -22 * lado}
    corpo = a.copy(); d = ImageDraw.Draw(corpo)
    for k, b in pats.items(): d.rectangle(b, fill=(0, 0, 0, 0))
    rab = a.crop((0, 0, 1024, 500)); corpo.paste(Image.new('RGBA', (1024, 470)), (0, 0))
    out.alpha_composite(rab.rotate(rabo, resample=Image.BICUBIC, center=(512, 500)), (0, 0)); out.alpha_composite(corpo)
    for k, b in pats.items(): out.alpha_composite(a.crop(b), (b[0], b[1] + sh[k]))
    q = np.array(out); q[..., 3] = np.where(q[..., 3] > 110, 255, 0); bb = Image.fromarray(q).getbbox(); return Image.fromarray(q).crop(bb)
from PIL import ImageDraw
folha(16, [pose(0, 0), pose(1, 7), pose(-1, -7)])
hd = Image.open('dist/img/mt/mt16.png'); m = Image.open('dist/img/montarias.png').convert('RGBA')
lo = hd.resize((C0 * 9, C0 * 4), Image.LANCZOS); a = np.array(lo); a[..., 3] = np.where(a[..., 3] > 120, 255, 0)
m.paste(Image.new('RGBA', (m.width, 4 * C0)), (0, 16 * 4 * C0)); m.paste(Image.fromarray(a), (0, 16 * 4 * C0)); m.save('dist/img/montarias.png')
w, h = im.size; cab = im.crop((int(w * .18), int(h * .66), int(w * .82), int(h * .66) + int(w * .64)))
ic = Image.new('RGBA', cab.size, (0, 0, 0, 0)); ic.alpha_composite(cab); ic.resize((96, 96), Image.LANCZOS).save('dist/img/mtp.png'); print('ok', im.size)
