# Grade de ESTRADAS das cidades-planta (vila, valsanthar): célula de 16 unidades, igual à máscara de colisão.
# NPCs, cidadãos e soldados só ficam e andam nessas células. Grava R.road {cell,w,h,data} no world.json.
import json, base64, shutil, numpy as np
from PIL import Image
from scipy import ndimage
def dec(M): return np.unpackbits(np.frombuffer(base64.b64decode(M['data']), np.uint8))[:M['w'] * M['h']].reshape(M['h'], M['w']).astype(bool)
def enc(G): return base64.b64encode(np.packbits(G.astype(np.uint8).ravel()).tobytes()).decode()
def grid(rid, R, C=16):
    a = np.array(Image.open(f'../px/world/{rid}.png').convert('RGB')).astype(int)
    r, g, b = a[..., 0], a[..., 1], a[..., 2]; s = r + g + b; sat = a.max(2) - a.min(2)
    inplan = np.zeros(a.shape[:2], bool); inplan[304:304 + 5016, 496:496 + 5016] = True
    if rid == 'rakkgor':
        stone = inplan & (r > 205) & (g > 140) & (g < 195) & (b > 80) & (b < 135)
    else: stone = inplan & (s > 430) & (sat < (70 if rid == 'vila' else 95)) & ~((g > r + 10) & (g > b))
    dirt = np.zeros_like(stone)
    for c in ((222, 206, 172), (190, 166, 126)): dirt |= (np.abs(a - np.array(c)).sum(2) < 40)   # estrada de terra fora dos muros
    road = stone | dirt
    gh, gw = R['h'] // C, R['w'] // C
    G = road[:gh * C, :gw * C].reshape(gh, C, gw, C).mean((1, 3)) > (.5 if rid == 'vila' else .4)
    M = dec(R['mask']); G &= ~(ndimage.binary_dilation(M[:gh, :gw], iterations=1) if rid == 'vila' else M[:gh, :gw])
    if rid == 'vila': G = ndimage.binary_opening(G, iterations=1)
    lab, k = ndimage.label(G); sz = ndimage.sum(G, lab, range(1, k + 1)); G = np.isin(lab, 1 + np.where(sz >= 80)[0])
    return G
if __name__ == '__main__':
    w = json.load(open('../px/world/world.json'))
    for rid in ('vila',):   # valsanthar virou mapa selvagem e rakkgor acampamento (cidades_viram_mapas.py), dez/2026
        R = w['regions'][rid]; G = grid(rid, R)
        R['road'] = {'cell': 16, 'w': G.shape[1], 'h': G.shape[0], 'data': enc(G)}
        im = Image.open(f'../px/world/{rid}.png').convert('RGBA').resize((G.shape[1] * 2, G.shape[0] * 2))
        ov = Image.new('RGBA', im.size, (0, 90, 255, 0)); ov.putalpha(Image.fromarray((np.kron(G, np.ones((2, 2))) * 150).astype(np.uint8)))
        im.alpha_composite(ov); im.save(f'/tmp/rg_{rid}.png'); print(rid, G.shape, G.mean())
    json.dump(w, open('../px/world/world.json', 'w')); shutil.copy('../px/world/world.json', '../dist/data/world.json')
