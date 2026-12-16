"""Tigres-dente-de-sabre com a ARTE DO DONO (folha 4x4 do ChatGPT, fundo verde): linhas = neve, cinza, noite, dourado;
colunas 0-2 = passos vistos de cima (cabeça para baixo), coluna 3 = cabeça (ícone da rédea).
Entra em img/montarias.png como mt 4..7 (linhas 16..31): direção 0 baixo, 1 esquerda, 2 direita, 3 cima = a mesma arte girada
(vista de cima). Coluna 0 parado, 1-8 passos [1,1,0,0,2,2,0,0]. Ícones: células 54..57 de img/ico2.png.
Uso: python3 gpt/tigres_arte.py gpt/in/tigres.png"""
import sys, numpy as np, cv2
from PIL import Image
D = 'dist/img/'; C = 128; L = 92   # comprimento do tigre na célula (cavalo ~66; o jogo desenha 1,5x)
src = np.array(Image.open(sys.argv[1]).convert('RGB')).astype(int)
def recorta(a):
    r, g, b = a[..., 0], a[..., 1], a[..., 2]
    verde = (g > 140) & (g > r + 60) & (g > b + 60)
    m = (~verde).astype(np.uint8); n, lab, st, _ = cv2.connectedComponentsWithStats(m, 8)
    k = 1 + np.argmax(st[1:, cv2.CC_STAT_AREA]); m = lab == k
    m = cv2.morphologyEx(m.astype(np.uint8), cv2.MORPH_CLOSE, np.ones((3, 3), np.uint8)) > 0
    a = a.copy(); sp = m & (a[..., 1] > (a[..., 0] + a[..., 2]) / 2 + 20)   # tira o verde que vazou na borda
    a[..., 1][sp] = ((a[..., 0] + a[..., 2]) // 2)[sp]
    rgba = np.dstack([np.clip(a, 0, 255), m * 255]).astype(np.uint8); ys, xs = np.nonzero(m)
    return Image.fromarray(rgba[ys.min():ys.max() + 1, xs.min():xs.max() + 1])
H, W = src.shape[:2]; ch, cw = H / 4, W / 4
cel = [[recorta(src[int(r * ch):int((r + 1) * ch), int(c * cw):int((c + 1) * cw)]) for c in range(4)] for r in range(4)]
def reduz(im, s):
    a = np.array(im.resize((max(1, round(im.width * s)), max(1, round(im.height * s))), Image.LANCZOS))
    a[..., 3] = np.where(a[..., 3] > 120, 255, 0); return Image.fromarray(a)
mont = Image.open(D + 'montarias.png').convert('RGBA'); out = mont.copy()
out.paste((0, 0, 0, 0), (0, 16 * C, 9 * C, 32 * C))
PASSO = [1, 1, 0, 0, 2, 2, 0, 0]
for k in range(4):
    s = L / max(c.height for c in cel[k][:3]); fr = [reduz(c, s) for c in cel[k][:3]]
    for d, ang in enumerate((0, -90, 90, 180)):
        for col, fi in enumerate([0] + PASSO):
            f = fr[fi].rotate(ang, expand=True, resample=Image.NEAREST) if ang else fr[fi]
            # ancora: a cabeça (fundo do quadro antes de girar) fica sempre no mesmo lugar
            hx, hy = 64, 64 + L // 2
            if d == 0: x, y = hx - f.width // 2, hy - f.height
            elif d == 3: x, y = hx - f.width // 2, 128 - hy
            elif d == 1: x, y = 128 - hy, 64 - f.height // 2
            else: x, y = hy - f.width, 64 - f.height // 2
            out.alpha_composite(f, (col * C + x, ((4 + k) * 4 + d) * C + y))
out.save(D + 'montarias.png', optimize=True)
ico = Image.open(D + 'ico2.png').convert('RGBA'); n0 = 54
moldura = ico.crop((0, 0, 32, 32)); m = np.array(moldura); m[3:29, 3:29] = (23, 19, 31, 255); moldura = Image.fromarray(m)
for k in range(4):
    ic = moldura.copy(); h = cel[k][3]; f = reduz(h, 26 / max(h.size)); ic.alpha_composite(f, (16 - f.width // 2, 16 - f.height // 2))
    ico.paste(ic, ((n0 + k) * 32, 0))
ico.save(D + 'ico2.png', optimize=True)
prev = Image.new('RGBA', (9 * C, 16 * C), (60, 90, 60, 255)); prev.alpha_composite(out.crop((0, 16 * C, 9 * C, 32 * C))); prev.save('/tmp/tigres_prev.png')
Image.new('RGBA', (128, 32), (60, 90, 60, 255)).save('/tmp/ic.png'); a = ico.crop((n0 * 32, 0, (n0 + 4) * 32, 32)).resize((512, 128), Image.NEAREST); a.save('/tmp/ic.png')
print('ok', [c.size for c in cel[0]])
