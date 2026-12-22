"""Confere sprites parados, objetos e ícones. Uso: python3 medir_arte.py [--celula N] [--icone] <a.png> [b.png ...]   (--celula 0 = folha de herói: usa altura/4, direção de baixo)
Mede: tamanho, corpo (raiz da área sem a arma, em px; heróis = 30 a 32), nº de cores, pixels meio transparentes, resto de fundo verde/magenta, pedaços soltos, arte cortada na borda.
Junta tudo em /tmp/arte.png (zoom sem suavizar, na mesma escala, ao lado da Kazhra) para olhar."""
import argparse, os, numpy as np
from PIL import Image, ImageDraw
from scipy import ndimage as N
a = argparse.ArgumentParser(); a.add_argument('arq', nargs='+'); a.add_argument('--celula', type=int); a.add_argument('--icone', action='store_true'); a.add_argument('--saida', default='/tmp/arte.png'); A = a.parse_args()
IMG = os.path.join(os.path.dirname(os.path.realpath(__file__)), '../../jogo/img/xam_idle.png')
def abre(p, c):
    i = Image.open(p).convert('RGBA'); c = i.height // 4 if c == 0 else c; return i.crop((0, 0, c, c)) if c else i
def corpo(m, r=5):
    m = np.pad(m, r + 1); d = N.distance_transform_edt(m) > r
    if not d.any(): return m.sum() ** .5
    o = N.distance_transform_edt(~d) <= r; l, n = N.label(o); return max(N.sum(o, l, range(1, n + 1))) ** .5
L = [('Kazhra', abre(IMG, 0))]
for p in A.arq:
    i = abre(p, A.celula); q = np.array(i).astype(int); al = q[..., 3]; m = al > 127; r, g, b = q[..., 0], q[..., 1], q[..., 2]; av = []; L.append((os.path.basename(p), i))
    if not m.any(): print(p, 'FALHA vazio'); continue
    v = m & (((g > 170) & (r < 110) & (b < 110)) | ((r > 200) & (b > 200) & (g < 70))); semi = int(((al > 0) & (al < 255)).sum()); l, n = N.label(m, np.ones((3, 3))); s = N.sum(m, l, range(1, n + 1)); sol = int((s < s.max() * .02).sum())
    if v.sum(): av.append(f'{int(v.sum())} px verde/magenta vivo (resto de fundo? conferir se é brilho)')
    if semi > m.sum() * .02: av.append(f'{semi} px meio transparentes (borda borrada)')
    if sol: av.append(f'{sol} pedacinhos soltos')
    if A.celula is not None and (m[0].sum() + m[-1].sum() + m[:, 0].sum() + m[:, -1].sum()) > .25 * sum(m.shape): av.append('encosta na borda (cortada?)')
    x0, y0, x1, y1 = i.getchannel('A').getbbox(); print(f'{os.path.basename(p)}: arte {x1 - x0}x{y1 - y0} | corpo {corpo(m):.1f} | {len(np.unique(q[m][:, :3], axis=0))} cores | ' + ('; '.join(av) or 'sem alerta'))
T = min(200, max(max(i.size) for _, i in L)); z = max(1, 320 // T); W = Image.new('RGBA', (len(L) * T * z, T * z + 14), (104, 124, 78, 255)); d = ImageDraw.Draw(W)
for k, (nm, i) in enumerate(L):
    if max(i.size) > T: i = i.crop(((i.width - T) // 2, (i.height - T) // 2, (i.width + T) // 2, (i.height + T) // 2))
    W.alpha_composite(i.resize((i.width * z, i.height * z), 0), (k * T * z + (T - i.width) * z // 2, 14 + (T - i.height) * z // 2)); d.text((k * T * z + 3, 1), nm, fill='white')
W.convert('RGB').save(A.saida); print('prévia', A.saida)
