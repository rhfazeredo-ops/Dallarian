# Deixa as texturas do dono sem emenda (mistura com a cópia deslocada perto das bordas) e na escala do jogo.
import numpy as np, glob, os
from PIL import Image
T = 320   # tamanho do bloco de chão em unidades do jogo
def seamless(a):
    h, w = a.shape[:2]; r = np.roll(np.roll(a, h // 2, 0), w // 2, 1)
    y = np.abs(np.linspace(-1, 1, h))[:, None]; x = np.abs(np.linspace(-1, 1, w))[None, :]
    m = np.clip((1 - np.maximum(x, y)) / .3, 0, 1)[..., None]          # 1 no meio, 0 nas bordas (faixa de 15%)
    return a * m + r * (1 - m)
for f in sorted(glob.glob('raw_*.png')):
    a = np.array(Image.open(f).convert('RGB')).astype(float)
    out = Image.fromarray(np.clip(seamless(a), 0, 255).astype(np.uint8)).resize((T, T), Image.LANCZOS)
    out.save(f.replace('raw_', 't_'))
pv = Image.new('RGB', (T * 2 * 4, T * 2))
for i, n in enumerate(['rua', 'grama', 'agua', 'lajota']):
    t = Image.open(f't_{n}.png')
    for k in range(4): pv.paste(t, (i * T * 2 + (k % 2) * T, (k // 2) * T))
pv.resize((pv.width // 2, pv.height // 2)).save('/tmp/seam.png')
