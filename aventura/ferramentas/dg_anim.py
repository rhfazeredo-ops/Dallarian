"""Refaz as folhas provisórias das 11 dungeons com a animação de mobs_cima.folha (andar + ataque marcado por tipo,
pés nos humanoides), usando o quadro parado (de frente para baixo) da folha recolorida como fonte.
Uso: python3 gpt/dg_anim.py   (rodar depois de dg_provisorio.py)"""
import sys, numpy as np
from PIL import Image
sys.path.insert(0, 'gpt'); import mobs_cima as MC
T = {  # nome: (tipo, pernas)
  'dg_aranha_tecela': ('bote', 0), 'dg_aranha_cuspidora': ('tiro', 0), 'dg_aranha_filhote': ('bote', 0), 'dg_escorpiao_caverna': ('estocada', 0), 'dgb_tecela': ('bote', 0),
  'dg_lodo_templo': ('pancada', 0), 'dg_serpente_templo': ('bote', 0), 'dg_sacerdote_lodo': ('magia', 0), 'dg_enguia_templo': ('bote', 0), 'dgb_templo': ('bote', 0),
  'dg_cultista': ('corte', 1), 'dg_conjurador': ('tiro', 1), 'dg_monge_esqueleto': ('pancada', 1), 'dg_espectro_abadia': ('corte', 0), 'dgb_abadia': ('pancada', 1),
  'dg_elemental_gelo': ('pancada', 0), 'dg_golem_inverno': ('pancada', 1), 'dg_lobo_inverno': ('bote', 0), 'dg_espirito_gelo': ('magia', 0), 'dgb_inverno': ('pancada', 1),
  'dg_ferreiro': ('pancada', 1), 'dg_golem_brasa': ('pancada', 1), 'dg_salamandra_forja': ('bote', 0), 'dg_atirador_brasa': ('tiro', 1), 'dgb_forja': ('pancada', 1),
  'dg_naga': ('corte', 0), 'dg_naga_feiticeira': ('magia', 0), 'dg_caranguejo_abissal': ('estocada', 0), 'dg_enguia_coral': ('bote', 0), 'dgb_coral': ('corte', 0),
  'dg_fungoide': ('pancada', 0), 'dg_fungoide_cristal': ('pancada', 0), 'dg_planta_esporo': ('tiro', 0), 'dg_lodo_esporo': ('pancada', 0), 'dgb_colmeia': ('pancada', 0),
  'dg_mumia': ('pancada', 1), 'dg_escaravelho_tumba': ('estocada', 0), 'dg_guardiao_areia': ('pancada', 0), 'dg_sacerdote_tumba': ('magia', 0), 'dgb_tumba': ('corte', 1),
  'dg_golem_cristal': ('pancada', 1), 'dg_elemental_prisma': ('magia', 0), 'dg_cogumelo_prisma': ('pancada', 0), 'dg_escaravelho_prisma': ('estocada', 0), 'dgb_santuario': ('magia', 0),
  'dg_esqueleto_guerreiro': ('corte', 1), 'dg_esqueleto_arqueiro': ('tiro', 1), 'dg_draco_ossos': ('bote', 0), 'dg_espectro_osso': ('corte', 0), 'dgb_necropole': ('magia', 0),
  'dg_elemental_raio': ('pancada', 0), 'dg_draco_raio': ('bote', 0), 'dg_fragmento_raio': ('pancada', 0), 'dg_espectro_raio': ('magia', 0), 'dgb_cidadela': ('magia', 0),
}
for nome, (tipo, pernas) in T.items():
    arq = f'dist/img/mob_{nome}.png'; im = Image.open(arq).convert('RGBA'); C = im.width // 8
    sq = np.array(im.crop((0, 0, C, C))); al = sq[..., 3] > 0; ys, xs = np.nonzero(al); tam = max(ys.max() - ys.min(), xs.max() - xs.min()) + 1
    MC.tam_src[0] = tam
    MC.folha(sq, tam, tipo, C, bool(pernas)).save(arq, optimize=True)
print('ok', len(T))
