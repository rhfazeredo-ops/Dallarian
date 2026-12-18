"""Ícones definitivos da Xamã (folha 3x1 do dono, fundo verde) -> troca xam_garras, xam_raio e xam_totem na tira img/hab8.png. Uso: python3 gpt/xama_icones.py"""
import json, numpy as np
from PIL import Image
from scipy import ndimage
a = np.array(Image.open('ref/herois/xama_icones.png').convert('RGB')).astype(int); r, g, b = a[..., 0], a[..., 1], a[..., 2]
v = (g > 190) & (r < 90) & (b < 90) & (g - r > 120); lab, n = ndimage.label(v); t = ndimage.sum(v, lab, range(1, n + 1)); fundo = lab == 1 + int(np.argmax(t)); fig = ndimage.binary_erosion(~fundo, iterations=2)   # só o fundo de fora; o verde da aura do totem fica
lf, nf = ndimage.label(fig); tf = ndimage.sum(fig, lf, range(1, nf + 1)); Q = sorted((ndimage.find_objects(lf)[i] for i in range(nf) if tf[i] > tf.max() * .4), key=lambda s: s[1].start); assert len(Q) == 3, len(Q)
L = json.load(open('dist/img/hab8.json')); tira = np.array(Image.open('dist/img/hab8.png').convert('RGBA'))
for s, nome in zip(Q, ('xam_garras', 'xam_raio', 'xam_totem')):
    A = np.dstack([a[s], np.where(fig[s], 255, 0)]).astype(np.uint8); k = L.index(nome) * 96; tira[:, k:k + 96] = np.array(Image.fromarray(A).resize((96, 96), Image.LANCZOS)); print(nome, A.shape)
Image.fromarray(tira).save('dist/img/hab8.png')
