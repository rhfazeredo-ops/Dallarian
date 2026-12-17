"""Montaria da conquista dos pergaminhos (dez/2026): Lobo Espectral do Saber = Lobo da Neve (mt15) repintado num degradê azul-noite -> ciano -> branco
(fantasma de luz). Linhas mt16 no montarias.png, img/mt/mt16.png (HD) e ícone na tira 'mtp' (hab_listas.js). Uso: python3 gpt/montaria_saber.py"""
import json, numpy as np
from PIL import Image
G = np.array([[14, 20, 60], [40, 70, 170], [70, 170, 240], [170, 235, 255], [255, 255, 255]], np.float32)
def pinta(im):
    a = np.array(im.convert('RGBA')).astype(np.float32); L = (a[..., 0] * .3 + a[..., 1] * .59 + a[..., 2] * .11) / 255
    t = np.clip(L * 1.15, 0, 1) * (len(G) - 1); i = np.floor(t).astype(int).clip(0, len(G) - 2); f = (t - i)[..., None]
    rgb = G[i] * (1 - f) + G[i + 1] * f
    sela = (a[..., 0] > a[..., 2] + 30) & (a[..., 0] > 90)   # sela vermelha fica dourada
    rgb[sela] = np.stack([a[..., 0], a[..., 0] * .78, a[..., 0] * .25], -1)[sela]
    return Image.fromarray(np.dstack([rgb.clip(0, 255), a[..., 3]]).astype(np.uint8))
m = Image.open('dist/img/montarias.png').convert('RGBA'); C = 128; H = 17 * 4 * C
if m.height < H: n = Image.new('RGBA', (m.width, H)); n.paste(m, (0, 0)); m = n
m.paste(pinta(m.crop((0, 15 * 4 * C, m.width, 16 * 4 * C))), (0, 16 * 4 * C)); m.save('dist/img/montarias.png')
pinta(Image.open('dist/img/mt/mt15.png')).save('dist/img/mt/mt16.png')
tl = Image.open('dist/img/mtl.png').convert('RGBA'); s = tl.height; pinta(tl.crop((3 * s, 0, 4 * s, s))).save('dist/img/mtp.png')
p = 'dist/hab_listas.js'; t = open(p).read(); Hh = json.loads(t[t.index('{'):t.rindex('}') + 1]); Hh['mtp'] = ['lobo_saber']
open(p, 'w').write('window.HAB_TIRAS = ' + json.dumps(Hh, ensure_ascii=False) + ';\n'); print('ok', m.size)
