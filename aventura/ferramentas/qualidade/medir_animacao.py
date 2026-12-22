"""Mede uma folha de animação (4 linhas = baixo, esquerda, direita, cima; células quadradas) e faz prévias.
Uso: python3 medir_animacao.py <jogo/img/xxx_walk.png> [--parado jogo/img/xxx_idle.png] [--laco] [--saida /tmp/anim]
Mede por direção: arte cortada na borda da célula, quadros vazios, quadros repetidos, tranco (salto do centro do corpo entre quadros), emenda do laço,
mudança de tamanho, cores que não existem no parado (= borrado) e pixels meio transparentes. Grava <saida>_folha.png e <saida>.gif."""
import argparse, numpy as np
from PIL import Image
from scipy import ndimage as N
a = argparse.ArgumentParser(); a.add_argument('folha'); a.add_argument('--parado'); a.add_argument('--laco', action='store_true'); a.add_argument('--saida', default='/tmp/anim'); a.add_argument('--fps', type=float, default=12); A = a.parse_args()
im = Image.open(A.folha).convert('RGBA'); C = im.height // 4; n = im.width // C; a0 = np.array(im); al = []
if im.width % C: al.append(f'FALHA largura {im.width} não é múltiplo da célula {C}')
pal = None
if A.parado: q = np.array(Image.open(A.parado).convert('RGBA')); pal = set(map(tuple, q[q[..., 3] > 0][:, :3]))
def corpo(m, r=4):   # corpo sem arma/rastro fino: abre a silhueta
    m = np.pad(m, r + 1); d = N.distance_transform_edt(m) > r; o = (N.distance_transform_edt(~d) <= r) if d.any() else m; o = o[r + 1:-r - 1, r + 1:-r - 1]; return o if o.any() else m[r + 1:-r - 1, r + 1:-r - 1]
for r, nome in enumerate(('baixo', 'esquerda', 'direita', 'cima')):
    F = [a0[r * C:(r + 1) * C, f * C:(f + 1) * C] for f in range(n)]; M = [f[..., 3] > 127 for f in F]; cen, tam = [], []
    for f, m in enumerate(M):
        if not m.any(): al.append(f'FALHA {nome} q{f}: vazio'); cen.append((C / 2, C / 2)); tam.append(1); continue
        if m[0].any() or m[-1].any() or m[:, 0].any() or m[:, -1].any(): al.append(f'FALHA {nome} q{f}: arte encosta na borda da célula (cortada)')
        k = corpo(m); ys, xs = np.nonzero(k); cen.append((xs.mean(), ys.mean())); tam.append(k.sum() ** .5)
        if f and np.array_equal(F[f], F[f - 1]): al.append(f'AVISO {nome} q{f}: igual ao anterior (animação para)')
    cen = np.array(cen); d = np.hypot(*np.diff(cen, axis=0).T) if n > 1 else np.zeros(1); em = float(np.hypot(*(cen[0] - cen[-1]))); tam = np.array(tam); v = tam.max() / tam.min() - 1
    if A.laco and em > max(2.0, 2 * d.mean() + .5): al.append(f'AVISO {nome}: emenda do laço salta {em:.1f} px (média {d.mean():.1f})')
    if A.laco and d.max() > 4: al.append(f'AVISO {nome}: tranco de {d.max():.1f} px no q{int(d.argmax()) + 1}')
    if A.laco and v > .12: al.append(f'AVISO {nome}: tamanho do corpo varia {v:.0%}')
    extra = ''
    if pal:
        px = np.concatenate([f[m][:, :3] for f, m in zip(F, M)]); u, c = np.unique(px, axis=0, return_counts=True); ig = sum(int(k) for t, k in zip(map(tuple, u), c) if t in pal) / max(1, len(px)); extra = f' | cores do parado {ig:.0%}'
        if A.laco and ig < .85: al.append(f'AVISO {nome}: só {ig:.0%} das cores são do parado (borrado?)')
    semi = sum(int(((f[..., 3] > 0) & (f[..., 3] < 255)).sum()) for f in F)
    print(f'{nome:9} salto médio {d.mean():.1f} máx {d.max():.1f} | emenda {em:.1f} | tamanho ±{v:.0%} | meio transparentes {semi}{extra}')
print(f'{n} quadros de {C}px'); print('\n'.join(al) or 'nenhum alerta')
z = 2; W = Image.new('RGBA', (n * C, 4 * C), (104, 124, 78, 255)); W.alpha_composite(im.crop((0, 0, n * C, 4 * C))); W = W.convert('RGB')
[W.paste((60, 60, 60), (f * C, 0, f * C + 1, 4 * C)) for f in range(n)]; W.save(A.saida + '_folha.png')
g = []
for f in range(n):
    t = Image.new('RGBA', (4 * C, C), (104, 124, 78, 255)); [t.alpha_composite(im.crop((f * C, r * C, f * C + C, r * C + C)), (r * C, 0)) for r in range(4)]; g.append(t.convert('RGB').resize((4 * C * z, C * z), 0))
g[0].save(A.saida + '.gif', save_all=True, append_images=g[1:], duration=int(1000 / A.fps), loop=0)
