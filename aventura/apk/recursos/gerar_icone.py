"""Ícone do APK da Pequena Aventura: o castelo do título ao pôr do sol (desfocado e escurecido), o Paladino Dallarian
em primeiro plano (arte da tela de heróis), brilho dourado atrás dele, moldura dourada com cantos arredondados.
Gera icone-512.png e as densidades do Android (mdpi 48 ... xxxhdpi 192). Uso: python3 gerar_icone.py <pasta img/ui do jogo>"""
import sys, numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageEnhance
UI = sys.argv[1] if len(sys.argv) > 1 else '../../jogo/img/ui'
S = 1024
fundo = Image.open(f'{UI}/titulo.jpg').convert('RGB'); w, h = fundo.size
fundo = fundo.crop(((w - h) // 2, 0, (w - h) // 2 + h, h)).resize((S, S), Image.LANCZOS)
fundo = ImageEnhance.Brightness(fundo.filter(ImageFilter.GaussianBlur(5))).enhance(.72)
ic = fundo.convert('RGBA')
# brilho dourado atrás do herói
yy, xx = np.mgrid[0:S, 0:S]; d = np.hypot(xx - S * .5, yy - S * .52) / (S * .42)
glow = np.clip(1 - d, 0, 1) ** 1.6
g = np.zeros((S, S, 4), np.uint8); g[..., 0], g[..., 1], g[..., 2] = 255, 200, 90; g[..., 3] = (glow * 170).astype(np.uint8)
ic.alpha_composite(Image.fromarray(g))
# herói: corpo da tela de heróis, da cabeça até a cintura, grande
corpo = Image.open(f'{UI}/paladino_corpo.png').convert('RGBA'); cw, ch = corpo.size
heroi = corpo.crop((0, 0, cw, int(ch * .62))); esc = S * .9 / heroi.height; heroi = heroi.resize((int(heroi.width * esc), int(heroi.height * esc)), Image.LANCZOS)
sombra = Image.new('RGBA', heroi.size, (0, 0, 0, 0)); sombra.putalpha(heroi.split()[3].point(lambda a: int(a * .55)))
sombra = sombra.filter(ImageFilter.GaussianBlur(14)); x0 = (S - heroi.width) // 2; y0 = S - heroi.height - int(S * .02)
ic.alpha_composite(sombra, (x0 + 10, y0 + 16)); ic.alpha_composite(heroi, (x0, y0))
# vinheta escura nas bordas
v = np.clip((np.hypot(xx - S / 2, yy - S / 2) / (S * .72)) ** 2.2, 0, 1)
vg = np.zeros((S, S, 4), np.uint8); vg[..., 3] = (v * 200).astype(np.uint8); ic.alpha_composite(Image.fromarray(vg))
# moldura dourada (3 anéis) e cantos arredondados
R = int(S * .2); mask = Image.new('L', (S, S), 0); ImageDraw.Draw(mask).rounded_rectangle((0, 0, S - 1, S - 1), R, fill=255)
dr = ImageDraw.Draw(ic)
for k, (cor, lw) in enumerate([((60, 36, 10), 34), ((214, 160, 50), 24), ((255, 226, 130), 8)]):
    o = 8 + k * 6; dr.rounded_rectangle((o, o, S - 1 - o, S - 1 - o), R - o, outline=cor, width=lw)
out = Image.new('RGBA', (S, S), (0, 0, 0, 0)); out.paste(ic, (0, 0), mask)
out.resize((512, 512), Image.LANCZOS).save('icone-512.png', optimize=True)
for nome, t in [('mdpi', 48), ('hdpi', 72), ('xhdpi', 96), ('xxhdpi', 144), ('xxxhdpi', 192)]:
    out.resize((t, t), Image.LANCZOS).save(f'icone-{nome}.png', optimize=True)
print('ok')
