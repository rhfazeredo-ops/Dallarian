"""Arte provisória da raid Covil de Nyxaros e dos inimigos da história principal (data16.js):
recolore a folha inteira de um mob que já existe (mantém as animações). Uso: python3 gpt/raid_provisorio.py"""
import numpy as np
from PIL import Image
L = [  # nova imagem, base, matiz (graus), saturação, brilho
    ('mob_rd_cultista', 'mob_dg_cultista', 80, 1.1, .75),
    ('mob_rd_sacerdote', 'mob_dg_conjurador', 100, 1.3, .85),
    ('mob_rd_draconato', 'mob_dg_draco_raio', 110, 1.3, .95),
    ('mob_rd_filhote', 'mob_dg_draco_ossos', 140, 1.4, .7),
    ('mob_rd_guardiao', 'mob_dg_golem_brasa', 0, .35, .5),
    ('mob_rdb_maelor', 'mob_dgb_abadia', 0, .8, .7),
    ('mob_rdb_vorgun', 'mob_bd_capitao', 300, 1.2, .8),
    ('mob_rdb_kragmor', 'mob_dgb_forja', 0, .45, .5),
    ('mob_rdb_nyxaros', 'boss_tyrvax', 70, 1.2, .7),
]
for novo, base, hue, sat, val in L:
    im = Image.open(f'dist/img/{base}.png').convert('RGBA'); a = np.array(im)
    hsv = np.array(im.convert('RGB').convert('HSV')).astype(float)
    hsv[..., 0] = (hsv[..., 0] + hue / 360 * 255) % 256; hsv[..., 1] = np.clip(hsv[..., 1] * sat, 0, 255); hsv[..., 2] = np.clip(hsv[..., 2] * val, 0, 255)
    rgb = np.array(Image.fromarray(hsv.astype(np.uint8), 'HSV').convert('RGB'))
    Image.fromarray(np.dstack([rgb, a[..., 3]])).save(f'dist/img/{novo}.png')
    print(novo, im.size)
