"""14 formatos de artefato (gema branca, tira habx) -> 70 ícones <formato>_<gema> na tira hab3 (recolore só a gema/parte mágica:
pixels claros e sem cor). Talismã e runa: só os detalhes bem brancos (a pedra cinza fica). Garra: o dente marfim fica."""
import json, colorsys, numpy as np
from PIL import Image
T = 96; L = json.load(open('dist/img/habx.json')); tira = np.array(Image.open('dist/img/habx.png').convert('RGBA')).astype(float)
GEMAS = {'safira': (40, 100, 235), 'rubi': (220, 36, 56), 'esmeralda': (30, 190, 90), 'ametista': (160, 70, 225), 'topazio': (255, 140, 10)}
ordem = ['safira', 'rubi', 'esmeralda', 'ametista', 'topazio']; nomes = []; ims = []
for gema in ordem:
    cor = np.array(GEMAS[gema], float)
    for k, f in enumerate(L):
        ic = tira[:, k * T:(k + 1) * T].copy(); rgb = ic[..., :3] / 255; mx, mn = rgb.max(2), rgb.min(2); sat = (mx - mn) / np.maximum(mx, 1e-3)
        lim_s, lim_v = (.07, .8) if f == 'garra' else (.2, .82) if f in ('talisma', 'runa') else (.2, .55)
        m = (sat < lim_s) & (mx > lim_v) & (ic[..., 3] > 0)
        if f == 'garra': m &= np.arange(T)[:, None] < T * .45   # só a gema de cima, não o dente
        v = mx[m][:, None]; novo = np.clip(cor * (.15 + 1.0 * v) + 255 * np.clip(v - .96, 0, 1) * 8, 0, 255)
        ic[m, :3] = novo; ims.append(ic.astype(np.uint8)); nomes.append(f + '_' + gema)
out = np.concatenate(ims, 1); Image.fromarray(out).save('dist/img/hab3.png', optimize=True); json.dump(nomes, open('dist/img/hab3.json', 'w'))
import glob, os
tiras = {os.path.basename(p)[:-5]: json.load(open(p)) for p in sorted(glob.glob('dist/img/hab*.json')) if 'habx' not in p}
open('dist/hab_listas.js', 'w').write('window.HAB_TIRAS = ' + json.dumps(tiras, ensure_ascii=False) + ';\n'); print(len(nomes))
