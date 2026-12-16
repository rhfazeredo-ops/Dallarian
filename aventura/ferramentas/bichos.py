# Cachorros e gatos da capital: folhas tiradas do lobo (cachorro) e da pantera (gato), repintadas por luminância numa rampa de 3 cores.
# Saída: dist/img/pet_cao<n>.png e pet_gato<n>.png (só as linhas de parado e andando: 8 linhas x 8 quadros, célula 112).
import numpy as np
from PIL import Image
D = '/home/claude/pal/dist/img/'
CAES = {'cao1': [(70, 38, 16), (186, 118, 58), (242, 204, 140)], 'cao2': [(40, 26, 18), (110, 70, 42), (180, 140, 100)],
        'cao3': [(14, 14, 18), (52, 50, 56), (150, 140, 130)], 'cao4': [(90, 84, 80), (206, 200, 192), (252, 250, 244)]}
GATOS = {'gato1': [(110, 46, 10), (226, 128, 44), (252, 206, 140)], 'gato2': [(46, 48, 56), (120, 124, 134), (200, 202, 210)],
         'gato3': [(10, 10, 14), (40, 38, 46), (110, 104, 120)], 'gato4': [(120, 112, 104), (226, 222, 214), (255, 253, 248)]}
def pinta(src, ramp, out):
    a = np.array(Image.open(D + src + '.png').convert('RGBA'))[:112 * 8].astype(float)
    al = a[..., 3] > 0; L = a[..., :3] @ [.3, .59, .11]
    lo, hi = np.percentile(L[al], 4), np.percentile(L[al], 97); t = np.clip((L - lo) / (hi - lo + 1e-6), 0, 1)
    r = np.array(ramp, float); c = np.where(t[..., None] < .5, r[0] + (r[1] - r[0]) * (t[..., None] / .5), r[1] + (r[2] - r[1]) * ((t[..., None] - .5) / .5))
    c[L < 28] = (18, 12, 10)   # contorno continua escuro
    a[..., :3] = np.where(al[..., None], c, a[..., :3]); Image.fromarray(a.astype(np.uint8)).save(D + 'pet_' + out + '.png', optimize=True)
for k, v in CAES.items(): pinta('mob_lobo', v, k)
for k, v in GATOS.items(): pinta('mob_pantera', v, k)
prev = Image.new('RGBA', (8 * 112, 2 * 112), (90, 140, 60, 255))
for i, k in enumerate(list(CAES) + list(GATOS)): prev.alpha_composite(Image.open(D + 'pet_' + k + '.png').crop((0, 4 * 112, 112, 5 * 112)), (i * 112, 0)); prev.alpha_composite(Image.open(D + 'pet_' + k + '.png').crop((112, 5 * 112, 224, 6 * 112)), (i * 112, 112))
prev.resize((8 * 224, 4 * 112 * 1), Image.NEAREST).save('/tmp/bichos.png'); print('ok')
