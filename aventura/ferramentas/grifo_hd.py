"""Grifo maior e limpo: aumenta img/grifo2.png 2x com Scale2x (algoritmo de pixel art que arredonda as quinas em vez de
criar escadinhas) e limpa a franja escura/verde do recorte. Saída: dist/img/grifo2.png com células de 320 (o jogo desenha a 240)."""
import numpy as np
from PIL import Image
src = Image.open('dist/img/grifo2.png').convert('RGBA'); a = np.array(src)
# limpa pixels quase transparentes e a franja esverdeada do recorte antigo
al = a[..., 3]; a[al < 128] = 0; a[..., 3] = np.where(al >= 128, 255, 0)
g = a[..., 1].astype(int); verde = (g > a[..., 0] + 30) & (g > a[..., 2] + 30) & (a[..., 3] > 0); a[verde, 1] = np.maximum(a[verde, 0], a[verde, 2])
def scale2x(p):
    H, W, _ = p.shape; P = p.view(np.uint32).reshape(H, W) if p.dtype == np.uint8 else p
    pad = np.pad(P, 1, mode='edge'); A = pad[:-2, 1:-1]; B = pad[1:-1, 2:]; C = pad[1:-1, :-2]; D = pad[2:, 1:-1]; E = P
    o = np.zeros((H * 2, W * 2), P.dtype)
    o[0::2, 0::2] = np.where((C == A) & (C != D) & (A != B), A, E)
    o[0::2, 1::2] = np.where((A == B) & (A != C) & (B != D), B, E)
    o[1::2, 0::2] = np.where((D == C) & (D != B) & (C != A), C, E)
    o[1::2, 1::2] = np.where((B == D) & (B != A) & (D != C), D, E)
    return o.view(np.uint8).reshape(H * 2, W * 2, 4)
b = scale2x(np.ascontiguousarray(a))
Image.fromarray(b).save('dist/img/grifo2.png', optimize=True); print(Image.fromarray(b).size)
