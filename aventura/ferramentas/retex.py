# Cidade humana com os chãos do dono: troca rua e água da planta pelas texturas (tex/t_*.png) e separa a camada de CIMA
# (telhados e copas de árvore), que no jogo é desenhada por cima dos personagens.
import numpy as np
from PIL import Image
from scipy import ndimage
T = 320
def tiled(name, W, H):
    t = Image.open(f'tex/t_{name}.png').convert('RGB'); out = Image.new('RGB', (W, H))
    for y in range(0, H, T):
        for x in range(0, W, T): out.paste(t, (x, y))
    return out
def classes(plan):
    a = np.array(Image.open(plan).convert('RGB')).astype(int); r, g, b = a[..., 0], a[..., 1], a[..., 2]
    s = r + g + b; sat = a.max(2) - a.min(2); dark = s < 170
    water = (g > 140) & (b > 140) & ((g + b) - 2 * r > 110)
    tree = (g > r + 15) & (g > b + 10) & (g < 155) & ~dark
    roof = (b > 110) & (b > r + 45) & (b > g + 25)
    lawn = (g > r + 25) & (g > b + 40) & (g >= 150) & ~dark
    stone = (s > 430) & (sat < 70) & ~((g > r + 10) & (g > b))
    return a, water, tree, roof, stone, dark, lawn
def apply(im, plan, OX, OY, SC, CW, CH, CELL=16):
    a, water, tree, roof, stone, dark, lawn = classes(plan)
    tree = ndimage.binary_opening(tree, iterations=1); roof = ndimage.binary_opening(roof, iterations=1)
    up = lambda m: np.kron(m, np.ones((SC, SC), bool))
    big = np.zeros((CH, CW), bool)
    def place(m): g = big.copy(); h, w = m.shape; g[OY:OY + h, OX:OX + w] = m; return g
    rua = place(up(ndimage.binary_erosion(stone, iterations=2)))        # miolo da rua (o meio-fio da planta continua)
    agua = place(up(ndimage.binary_erosion(water, iterations=1)))
    gram = place(up(ndimage.binary_erosion(ndimage.binary_opening(lawn, iterations=1), iterations=1)))
    fora = np.ones((CH, CW), bool); fora[OY:OY + a.shape[0] * SC, OX:OX + a.shape[1] * SC] = False   # chão fora da planta
    a0 = np.array(im).astype(int); fora &= (a0[..., 1] > a0[..., 0] + 10) & (a0[..., 1] > a0[..., 2] + 10) & (a0.sum(2) > 200)   # só o gramado gerado (não a estrada nem as árvores)
    arr = np.array(im)
    for m, n in ((rua, 'rua'), (agua, 'agua'), (gram, 'grama'), (fora, 'grama')):
        arr[m] = np.array(tiled(n, CW, CH))[m]
    im = Image.fromarray(arr)
    # camada de cima: telhado e copa + o contorno escuro colado neles
    top = ndimage.binary_dilation(roof | tree, iterations=1) & (roof | tree | dark)
    top = ndimage.binary_closing(top, iterations=1)
    T4 = place(up(top)); rgba = np.zeros((CH, CW, 4), np.uint8); rgba[..., :3] = arr; rgba[T4, 3] = 255
    topim = Image.fromarray(rgba, 'RGBA')
    gh, gw = CH // CELL, CW // CELL
    grid = T4[:gh * CELL, :gw * CELL].reshape(gh, CELL, gw, CELL).mean((1, 3)) > .5
    return im, topim, grid
