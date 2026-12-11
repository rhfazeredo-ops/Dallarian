"""Arte provisória das 11 dungeons novas: recolore folhas de monstros que já existem (matiz/saturação/brilho)
e, para os chefes, aumenta 1,5x (célula 168). Some quando chegar a arte do dono (mobs_cima.py troca o arquivo).
Uso: python3 gpt/dg_provisorio.py"""
import numpy as np
from PIL import Image
L = [  # saída, base, matiz (graus), saturação, brilho, escala
  ('dg_aranha_tecela', 'aranha_sombria', 40, 1.2, 1.0, 1), ('dg_aranha_cuspidora', 'aranha', 120, 1.3, 1.0, 1), ('dg_aranha_filhote', 'aranha', 300, 1.1, 1.15, .8),
  ('dg_escorpiao_caverna', 'escorpiao', 220, .9, .85, 1), ('dgb_tecela', 'aranha_sombria', 300, 1.4, 1.1, 1.5),
  ('dg_lodo_templo', 'lodoso', 160, 1.1, 1.0, 1), ('dg_serpente_templo', 'serpente', 140, 1.1, .9, 1), ('dg_sacerdote_lodo', 'lodoso_mar', 200, 1.2, 1.05, 1),
  ('dg_enguia_templo', 'enguia', 90, 1.1, .9, 1), ('dgb_templo', 'serpente', 180, 1.4, 1.0, 1.5),
  ('dg_cultista', 'salteador', 260, 1.2, .85, 1), ('dg_conjurador', 'salteadora', 280, 1.4, .9, 1), ('dg_monge_esqueleto', 'esqueleto', 30, .7, .95, 1),
  ('dg_espectro_abadia', 'espectro', 260, 1.2, 1.0, 1), ('dgb_abadia', 'bd_veterano', 270, 1.5, .8, 1.5),
  ('dg_elemental_gelo', 'elemental', 180, 1.0, 1.25, 1), ('dg_golem_inverno', 'golem_gelo', 20, 1.2, 1.1, 1), ('dg_lobo_inverno', 'lobo_gelo', 200, .8, 1.15, 1),
  ('dg_espirito_gelo', 'espectro', 170, 1.0, 1.3, 1), ('dgb_inverno', 'golem_gelo', 220, 1.3, 1.25, 1.5),
  ('dg_ferreiro', 'brutamontes', 0, 1.4, .85, 1), ('dg_golem_brasa', 'golem_magma', 20, 1.3, 1.1, 1), ('dg_salamandra_forja', 'salamandra', 340, 1.3, 1.0, 1),
  ('dg_atirador_brasa', 'bd_besteiro', 10, 1.5, .85, 1), ('dgb_forja', 'golem_magma', 340, 1.5, 1.0, 1.5),
  ('dg_naga', 'serpente', 200, 1.3, 1.0, 1), ('dg_naga_feiticeira', 'serpente', 270, 1.3, 1.05, 1), ('dg_caranguejo_abissal', 'caranguejo_coral', 220, 1.2, .8, 1),
  ('dg_enguia_coral', 'enguia', 320, 1.3, 1.1, 1), ('dgb_coral', 'serpente', 230, 1.5, .7, 1.5),
  ('dg_fungoide', 'cogumelo', 280, 1.2, 1.0, 1), ('dg_fungoide_cristal', 'cogumelo_cristal', 90, 1.2, 1.0, 1), ('dg_planta_esporo', 'planta', 260, 1.3, 1.0, 1),
  ('dg_lodo_esporo', 'lodoso', 300, 1.2, 1.0, 1), ('dgb_colmeia', 'cogumelo', 320, 1.5, 1.1, 1.5),
  ('dg_mumia', 'esqueleto', 40, 1.6, 1.0, 1), ('dg_escaravelho_tumba', 'escaravelho_vidro', 40, 1.4, 1.0, 1), ('dg_guardiao_areia', 'elemental_areia', 15, 1.2, 1.05, 1),
  ('dg_sacerdote_tumba', 'espectro', 50, 1.5, 1.2, 1), ('dgb_tumba', 'esqueleto', 45, 2.0, 1.15, 1.5),
  ('dg_golem_cristal', 'golem', 270, 1.8, 1.15, 1), ('dg_elemental_prisma', 'elemental_cristal', 60, 1.3, 1.1, 1), ('dg_cogumelo_prisma', 'cogumelo_cristal', 200, 1.3, 1.1, 1),
  ('dg_escaravelho_prisma', 'escaravelho_ambar', 260, 1.4, 1.1, 1), ('dgb_santuario', 'elemental_cristal', 300, 1.5, 1.2, 1.5),
  ('dg_esqueleto_guerreiro', 'esqueleto', 0, .5, .8, 1), ('dg_esqueleto_arqueiro', 'esqueleto_afogado', 100, .8, .9, 1), ('dg_draco_ossos', 'draco_osso', 90, 1.1, .9, 1),
  ('dg_espectro_osso', 'espectro_vazio', 100, 1.3, 1.0, 1), ('dgb_necropole', 'espectro_vazio', 110, 1.6, 1.1, 1.5),
  ('dg_elemental_raio', 'tempestade', 30, 1.3, 1.15, 1), ('dg_draco_raio', 'draco_tempestade', 40, 1.2, 1.1, 1), ('dg_fragmento_raio', 'fragmento_abismo', 180, 1.3, 1.2, 1),
  ('dg_espectro_raio', 'elemental', 40, 1.4, 1.25, 1), ('dgb_cidadela', 'tempestade', 50, 1.5, 1.25, 1.5),
]
BASE_IMG = {'salteador': 'bd_encapuzado', 'salteadora': 'bd_assassina', 'brutamontes': 'bd_brutamontes', 'bd_besteiro': 'bd_besteiro', 'bd_veterano': 'bd_veterano'}
for out, base, hue, sat, bri, esc in L:
    im = Image.open(f'dist/img/mob_{BASE_IMG.get(base, base)}.png').convert('RGBA'); a = np.array(im)
    hsv = np.array(im.convert('RGB').convert('HSV')).astype(float)
    hsv[..., 0] = (hsv[..., 0] + hue / 360 * 255) % 256; hsv[..., 1] = np.clip(hsv[..., 1] * sat, 0, 255); hsv[..., 2] = np.clip(hsv[..., 2] * bri, 0, 255)
    rgb = np.array(Image.fromarray(hsv.astype(np.uint8), 'HSV').convert('RGB'))
    o = Image.fromarray(np.dstack([rgb, a[..., 3]]))
    if esc != 1:
        C0 = im.width // 8; C1 = max(C0, round(C0 * esc)); big = Image.new('RGBA', (C1 * 8, C1 * 12))
        for r in range(12):
            for c in range(8):
                cel = o.crop((c * C0, r * C0, c * C0 + C0, r * C0 + C0)); w = round(C0 * esc); cel = cel.resize((w, w), Image.NEAREST)
                big.alpha_composite(cel, (c * C1 + (C1 - w) // 2, r * C1 + (C1 - w) // 2))
        o = big
    o.save(f'dist/img/mob_{out}.png', optimize=True)
print('ok', len(L))
