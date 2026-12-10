"""Natureza desenhada pelo dono (ChatGPT, vista de cima, fundo verde): natureza/arvores.png (4x2) e natureza/props.png (5x3).
Recorta uma vez (cache natureza/cortes.npz) e entrega cada peça reduzida para a resolução nativa dos mapas, com contorno.
ARVORES: 0 carvalho, 1 frutífera, 2 escura, 3 jovem, 4 dourada (elfos), 5 outono, 6 pinheiro com neve, 7 sombria.
PROPS: 0 arbusto, 1 arbusto florido, 2 arbusto de frutinhas, 3 capim alto, 4 samambaia, 5 pedra grande, 6 pedra com musgo,
7 pedrinhas, 8 pedra de cristal, 9 pedra vermelha, 10 toco, 11 tronco caído, 12 cogumelos, 13 flores, 14 taboas."""
import os, numpy as np
from PIL import Image
from scipy import ndimage
B = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'natureza')
INK = (26, 20, 30)

def _cortar(nome, cols, rows):
    a = np.array(Image.open(os.path.join(B, nome)).convert('RGB')).astype(int); r, g, b = a[..., 0], a[..., 1], a[..., 2]
    verde = (g > 190) & (r < 90) & (b < 90) & (g - r > 120)              # só o verde puro do fundo (folhas verde-limão ficam)
    lab, n = ndimage.label(verde); borda_ids = np.unique(np.concatenate([lab[0], lab[-1], lab[:, 0], lab[:, -1]]))
    t = ndimage.sum(verde, lab, range(1, n + 1)); fundo = np.isin(lab, [i for i in borda_ids if i] + list(1 + np.nonzero(t > 6000)[0]))
    fig = ~fundo; borda = ndimage.binary_dilation(fundo, iterations=2) & fig
    gfix = np.where(borda, np.minimum(g, np.maximum(r, b)), g)
    H, W = fig.shape; out = []
    for k in range(cols * rows):
        rr, cc = divmod(k, cols); y0, y1, x0, x1 = int(rr * H / rows), int((rr + 1) * H / rows), int(cc * W / cols), int((cc + 1) * W / cols)
        f = fig[y0:y1, x0:x1]; lf, nf = ndimage.label(f); tf = ndimage.sum(f, lf, range(1, nf + 1)); f = np.isin(lf, 1 + np.nonzero(tf > 30)[0])
        ys, xs = np.nonzero(f); sub = np.dstack([r[y0:y1, x0:x1], gfix[y0:y1, x0:x1], b[y0:y1, x0:x1], f * 255]).astype(np.uint8)
        out.append(sub[ys.min():ys.max() + 1, xs.min():xs.max() + 1])
    return out
_C = {}
def pecas(qual):
    if qual not in _C:
        _C['arv'] = _cortar('arvores.png', 4, 2); _C['prop'] = _cortar('props.png', 5, 3)
    return _C[qual]

_cache = {}
def peca(qual, i, larg, remap=None):
    """peça i reduzida para 'larg' px de largura (resolução nativa), contorno escuro de 1 px; remap = paleta (5 tons) opcional"""
    key = (qual, i, int(larg), None if remap is None else tuple(map(tuple, remap)))
    if key in _cache: return _cache[key].copy()
    src = pecas(qual)[i]; h, w = src.shape[:2]; F = max(4, larg) / w; nw, nh = max(3, round(w * F)), max(3, round(h * F))
    al = src[..., 3:4].astype(float) / 255; pre = (src[..., :3] * al).astype(np.uint8)
    rgb = np.array(Image.fromarray(pre).resize((nw, nh), Image.BOX)).astype(float)
    sa = np.array(Image.fromarray(src[..., 3]).resize((nw, nh), Image.BOX)).astype(float) / 255
    rgb = np.clip(rgb / np.maximum(sa[..., None], 1e-3), 0, 255)
    op = sa > .45
    if remap is not None:   # mesma forma, cores da paleta do bioma (pela luminosidade)
        P = np.array(remap, float); lum = rgb @ [.3, .59, .11]; v = lum[op]
        q = np.clip(np.searchsorted(np.quantile(v, [.15, .4, .7, .9]), lum), 0, 4); rgb = P[q]
    # contraste leve (pixel art lê melhor pequeno)
    m = rgb[op].mean(0) if op.any() else 0; rgb = np.clip((rgb - m) * 1.12 + m, 0, 255)
    out = np.zeros((nh + 2, nw + 2, 4), np.uint8); out[1:-1, 1:-1, :3] = rgb.astype(np.uint8); out[1:-1, 1:-1, 3] = op * 255
    a = out[..., 3] > 0; p = np.pad(a, 1); nb = p[:-2, 1:-1] | p[2:, 1:-1] | p[1:-1, :-2] | p[1:-1, 2:]
    e = nb & ~a; out[e, :3] = INK; out[e, 3] = 255
    _cache[key] = out; return out.copy()

def tipo_arvore(pal, seed, frutas=False):
    """escolhe a árvore pela paleta de copa do bioma; devolve (índice, remap ou None)"""
    P = np.array(pal, int); c = P[2]; r, g, b = c; claro = P[-1]
    if claro.min() > 225 and P[0][2] >= P[0][0]: return 6, None                     # neve
    if b > g and b > r - 10: return 7, None                                          # sombrio (roxo/azulado)
    if r > 180 and g > r * .75 and r >= g and b < 90: return 4, None                 # dourado
    if r > g * 1.25 and r > 140: return 5, None                                      # outono (laranja/vermelho)
    if g > r + 25 and g > b + 25:                                                    # verde de verdade
        if frutas: return 1, None
        return [0, 0, 2, 3, 0, 2][seed % 6], None
    return [0, 2][seed % 2], [tuple(x) for x in pal]                                 # oliva/marrom: mesma forma, cor do bioma

BIOMA = None   # o planta.py marca o bioma do mapa que está desenhando (pedras do deserto, cristais na neve)
def _quadrado(spr, R):
    s = 2 * R + 3; out = np.zeros((s, s, 4), np.uint8); h, w = spr.shape[:2]
    oy, ox = (s - h) // 2, (s - w) // 2; ys, xs = max(0, -oy), max(0, -ox)
    sub = spr[ys:ys + min(h, s), xs:xs + min(w, s)]; out[max(0, oy):max(0, oy) + sub.shape[0], max(0, ox):max(0, ox) + sub.shape[1]] = sub; return out
def copa(R, pal, seed=0, frutas=None, contorno=None):
    i, rm = tipo_arvore(pal, seed, frutas is not None)
    return _quadrado(peca('arv', i, 2 * R + 2, rm), R + 2)
def rocha(R, seed=0):
    if BIOMA in ('canion', 'savana', 'seco', 'deserto'): i = 9
    elif BIOMA in ('neve',) and seed % 4 == 0: i = 8
    else: i = [5, 6, 7, 5, 7][seed % 5]
    return _quadrado(peca('prop', i, 2 * R + 1), R)
