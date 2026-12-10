"""Plantas do dono -> grade de classes (o que é grama, trilha, lavoura, água, árvore, rocha, telhado, pedra/ruína, areia, trigo).
A planta só diz ONDE fica cada coisa; o desenho é todo refeito em pixel art pelo planta.py."""
import numpy as np
from PIL import Image
from scipy import ndimage
GRAMA, TRILHA, LAVOURA, AGUA, ARVORE, ROCHA, TELHADO, PEDRA, AREIA, TRIGO, NADA = range(11)
NOMES = ['grama', 'trilha', 'lavoura', 'agua', 'arvore', 'rocha', 'telhado', 'pedra', 'areia', 'trigo', 'nada']
CORES = np.array([(80, 150, 60), (220, 180, 120), (130, 90, 50), (40, 120, 200), (20, 70, 30), (120, 120, 130), (40, 80, 200), (220, 220, 210), (230, 210, 150), (240, 210, 60), (255, 0, 255)], np.uint8)
GW, GH = 600, 360          # grade de trabalho (1 célula = 8 unidades do jogo num mapa 4800x2880)

def moda(L, k=5, n=11):
    oh = np.stack([ndimage.uniform_filter((L == c).astype(np.float32), k) for c in range(n)]); return oh.argmax(0)

def preencher(L, ruim):
    L = L.copy(); L[ruim] = GRAMA; return L   # marca d'água fica na borda: vira grama (a borda do mapa cobre)
def _preencher_velho(L, ruim):
    """troca as células 'ruim' (marca d'água etc.) pela classe vizinha mais próxima"""
    idx = ndimage.distance_transform_edt(ruim, return_distances=False, return_indices=True); return L[tuple(idx)]

def carregar(f, girar=False, tam=(GW, GH)):
    im = Image.open(f).convert('RGB')
    if girar: im = im.rotate(90, expand=True)
    return np.array(im.resize(tam, Image.BOX)).astype(int)

def fazenda():
    a = carregar('fazenda.jpg', girar=True); r, g, b = a[..., 0], a[..., 1], a[..., 2]; s = r + g + b
    L = np.full((GH, GW), LAVOURA)
    L[(g >= r - 6) & (g > b + 30)] = GRAMA
    L[(r > 196) & (s > 500)] = TRILHA
    L = moda(L, 7)
    # marca d'água "Patreon/MezoxMaps" fica no canto inferior esquerdo do original -> depois de girar 90° vai para o canto inferior direito
    ruim = np.zeros_like(L, bool); ruim[GH - 70:, GW - 120:] = True; L = preencher(L, ruim)
    extras = {'moinho': (0.58, 0.245)}   # posição relativa (x, y) do moinho no mapa girado
    return L, extras

def encruzilhada():
    a = carregar('encruzilhada.jpg'); r, g, b = a[..., 0], a[..., 1], a[..., 2]; s = r + g + b
    L = np.full((GH, GW), GRAMA)
    L[(r > 200) & (g > 170) & (b < 150) & (r - g < 40)] = TRIGO
    L[(r > g + 18) & (g > 120) & (b < 150) & ~((r > 200) & (g > 170))] = TRILHA
    L[(s < 270) | ((g < 115) & (r < 120))] = ARVORE
    L[(np.abs(r - g) < 14) & (np.abs(g - b) < 18) & (s > 330) & (s < 600)] = ROCHA
    L = moda(L, 5)
    ruim = np.zeros_like(L, bool); ruim[GH - 30:, :170] = True; L = preencher(L, ruim)
    return L, {}

def ruinas_rio():
    a = carregar('ruinas_rio.jpg', tam=(GW, GH)); r, g, b = a[..., 0], a[..., 1], a[..., 2]; s = r + g + b
    L = np.full((GH, GW), GRAMA)
    L[(r > g - 5) & (r > 110) & (b < r)] = TRILHA
    L[(s < 210) | ((g > r + 20) & (g < 115) & (b < 95))] = ARVORE
    L[(b > r + 40) & (b > 110)] = AGUA
    L[(np.abs(r - g) < 16) & (np.abs(g - b) < 22) & (s > 200) & (s < 420)] = ROCHA
    L[(s > 540) & (np.abs(r - b) < 50)] = PEDRA
    L = moda(L, 5)
    ruim = np.zeros_like(L, bool); ruim[GH - 44:, GW - 130:] = True; L = moda(preencher(L, ruim), 5)
    return L, {}

def canion():
    a = carregar('canion.jpg'); r, g, b = a[..., 0], a[..., 1], a[..., 2]; s = r + g + b; sat = a.max(2) - a.min(2)
    L = np.full((GH, GW), GRAMA)
    L[(r > g) & (r > 160) & (sat > 50)] = AREIA
    pedra = (sat < 40) & (s > 230)
    sombra = (s < 210)
    L[pedra] = ROCHA
    L[sombra & ndimage.binary_dilation(pedra, iterations=6)] = ROCHA
    L = moda(L, 7)
    ruim = np.zeros_like(L, bool); ruim[GH - 44:, :190] = True; L = preencher(L, ruim)
    return L, {}

def aldeia():
    a = carregar('aldeia.jpg', girar=True); r, g, b = a[..., 0], a[..., 1], a[..., 2]; s = r + g + b
    L = np.full((GH, GW), GRAMA)
    L[(r > 165) & (g > 140) & (b < 120) & (r > g)] = TRILHA
    L[(g < 100) & (b < 40)] = ARVORE
    L[(b > r + 10) & (b > 80) & (g > b - 30) & (s < 400)] = TELHADO
    L[(b > r + 20) & (s >= 400) | ((g > 180) & (b > 120) & (r < 190))] = AGUA
    L[(np.abs(r - g) < 18) & (np.abs(g - b) < 22) & (s > 330)] = ROCHA
    L = moda(L, 3)
    ruim = np.zeros_like(L, bool); ruim[:40, GW - 90:] = True; ruim[GH - 50:, :50] = True; L = moda(preencher(L, ruim), 5)
    return L, {}

PLANOS = {'fazenda': fazenda, 'encruzilhada': encruzilhada, 'ruinas_rio': ruinas_rio, 'canion': canion, 'aldeia': aldeia}
if __name__ == '__main__':
    import sys
    for k in (sys.argv[1:] or PLANOS):
        L, ex = PLANOS[k](); np.save(f'{k}.npy', L)
        Image.fromarray(CORES[L]).save(f'/tmp/c_{k}.png'); print(k, np.bincount(L.ravel(), minlength=11))
