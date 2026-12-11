"""Arte provisória da raid Covil de Nyxaros e dos inimigos da história principal (data16.js):
# ATENÇÃO (dez/2026): a arte de verdade da raid chegou (mobs_cima.py raid / chefes_raid). NÃO rode isto de novo, senão apaga a arte do dono.
recolore a folha inteira de um mob que já existe (mantém as animações). Uso: python3 gpt/raid_provisorio.py"""
import numpy as np
from PIL import Image
L = [  # nova imagem, base, matiz (graus), saturação, brilho — crias e seguidores de Nyxaros
    ('mob_rd_cultista', 'mob_dg_cultista', 80, 1.1, .75),          # Seguidor da Asa (humano do culto)
    ('mob_rd_dragonete', 'mob_draco', 300, 1.1, .7),               # Dragonete do Eclipse (filhote voador)
    ('mob_rd_cuspidor', 'mob_draco_tempestade', 170, 1.4, 1.0),    # Cuspidor de Brasa (filhote que cospe fogo)
    ('mob_rd_draconato', 'mob_lagarto_vela', 300, 1.3, .7),        # Draconato (homem-lagarto da ninhada)
    ('mob_rd_guardiao', 'mob_draco_abissal', 90, 1.0, .55),        # Guardião de Escamas (draco grande)
    ('mob_rd_ovo', 'mob_cogumelo', 290, 1.2, .55),                 # Ovo do Eclipse (choca dragonetes)
    ('mob_rd_oraculo', 'mob_dg_naga_feiticeira', 230, 1.3, .9),    # Oráculo Escamado (serpente que lança fogo)
    ('mob_rd_serpe', 'mob_dg_naga', 260, 1.2, .8),                 # Serpe da Ninhada
    ('mob_rdb_maelor', 'mob_dgb_abadia', 0, .8, .7),               # Maelor, o Escamado
    ('mob_rdb_syrith', 'mob_serpe_ancia', 330, 1.3, .75),            # Syrith, a Mãe da Ninhada
    ('mob_rdb_ignarok', 'mob_dgb_necropole', 330, 1.3, .75),       # Ignarok, o Campeão Escamado
    ('mob_rdb_nyxaros', 'boss_tyrvax', 70, 1.2, .7),               # Nyxaros
]
for novo, base, hue, sat, val in L:
    im = Image.open(f'dist/img/{base}.png').convert('RGBA'); a = np.array(im)
    hsv = np.array(im.convert('RGB').convert('HSV')).astype(float)
    hsv[..., 0] = (hsv[..., 0] + hue / 360 * 255) % 256; hsv[..., 1] = np.clip(hsv[..., 1] * sat, 0, 255); hsv[..., 2] = np.clip(hsv[..., 2] * val, 0, 255)
    rgb = np.array(Image.fromarray(hsv.astype(np.uint8), 'HSV').convert('RGB'))
    Image.fromarray(np.dstack([rgb, a[..., 3]])).save(f'dist/img/{novo}.png')
    print(novo, im.size)
