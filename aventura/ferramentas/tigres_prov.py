"""Tigres-dente-de-sabre PROVISÓRIOS (até a arte do dono chegar): a pantera do jogo repintada em 4 pelagens, aumentada para o
tamanho dos cavalos, entra em img/montarias.png como mt 4..7 (linhas 16..31; coluna 0 parado, 1-8 passos da pantera).
Ícones das rédeas: 4 células novas no fim de img/ico2.png."""
import numpy as np
from PIL import Image
D = 'dist/img/'; C = 128
PEL = {'neve': [(70, 66, 72), (196, 192, 196), (250, 250, 252)], 'cinza': [(40, 42, 50), (112, 116, 128), (190, 194, 204)],
       'negro': [(10, 10, 14), (40, 38, 48), (98, 92, 110)], 'dourado': [(96, 52, 14), (214, 140, 50), (250, 214, 140)]}
pan = np.array(Image.open(D + 'mob_pantera.png').convert('RGBA')).astype(float)
def pinta(a, ramp):
    al = a[..., 3] > 0; L = a[..., :3] @ [.3, .59, .11]; lo, hi = np.percentile(L[al], 4), np.percentile(L[al], 97)
    t = np.clip((L - lo) / (hi - lo + 1e-6), 0, 1)[..., None]; r = np.array(ramp, float)
    c = np.where(t < .5, r[0] + (r[1] - r[0]) * t / .5, r[1] + (r[2] - r[1]) * (t - .5) / .5); c[L < 26] = (16, 12, 12)
    b = a.copy(); b[..., :3] = np.where(al[..., None], c, a[..., :3]); return Image.fromarray(b.astype(np.uint8))
mont = Image.open(D + 'montarias.png').convert('RGBA'); out = Image.new('RGBA', (C * 9, C * 32)); out.alpha_composite(mont.crop((0, 0, C * 9, C * 16)))
ico = Image.open(D + 'ico2.png').convert('RGBA'); n0 = ico.width // 32; ico2 = Image.new('RGBA', (ico.width + 4 * 32, 32)); ico2.alpha_composite(ico)
moldura = ico.crop((0, 0, 32, 32)); m = np.array(moldura); m[3:29, 3:29] = (23, 19, 31, 255); moldura = Image.fromarray(m)
for k, (nome, ramp) in enumerate(PEL.items()):
    sh = pinta(pan, ramp); mt = 4 + k
    for d in range(4):
        cel = [sh.crop((0, d * 112, 112, d * 112 + 112))] + [sh.crop((f * 112, (4 + d) * 112, f * 112 + 112, (5 + d) * 112)) for f in range(8)]
        for fi, c in enumerate(cel):
            out.alpha_composite(c, (fi * C + 8, (mt * 4 + d) * C + 8))   # mesmo tamanho da pantera (o jogo desenha a montaria 1,5x)
    ic = moldura.copy(); f = sh.crop((0, 0, 112, 112)); bb = f.getbbox(); f = f.crop(bb); s = 24 / max(f.size); f = f.resize((max(1, round(f.width * s)), max(1, round(f.height * s))), Image.NEAREST)
    ic.alpha_composite(f, (16 - f.width // 2, 16 - f.height // 2)); ico2.alpha_composite(ic, ((n0 + k) * 32, 0))
out.save(D + 'montarias.png', optimize=True); ico2.save(D + 'ico2.png', optimize=True); print('ok', out.size, ico2.size, n0)
