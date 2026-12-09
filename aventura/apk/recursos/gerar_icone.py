# Gera o ícone da Pequena Aventura: o paladino Dallarian (sprite do jogo) num escudo roxo com borda dourada.
# Uso: python3 aventura/apk/recursos/gerar_icone.py aventura/apk/recursos aventura/jogo/img/paladino_idle.png
from PIL import Image, ImageDraw
import sys, os
out, spr = sys.argv[1], sys.argv[2]
sh = Image.open(spr).convert('RGBA'); fh = sh.height // 4 if sh.height >= sh.width // 8 else sh.height
fr = sh.crop((0, 0, fh, fh)); bb = fr.getbbox(); fr = fr.crop(bb)
S = 512; im = Image.new('RGBA', (S, S), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
d.rounded_rectangle([0, 0, S - 1, S - 1], 96, fill='#2a1c3c'); d.rounded_rectangle([18, 18, S - 19, S - 19], 82, outline='#f4c84a', width=14)
d.ellipse([96, 330, 416, 430], fill='#1a1226')
k = 330 / max(fr.size); fr = fr.resize((int(fr.width * k), int(fr.height * k)), Image.NEAREST)
im.alpha_composite(fr, ((S - fr.width) // 2, (S - fr.height) // 2 + 6))
os.makedirs(out, exist_ok=True); im.save(os.path.join(out, 'icone-512.png'))
for nome, px in [('mdpi', 48), ('hdpi', 72), ('xhdpi', 96), ('xxhdpi', 144), ('xxxhdpi', 192)]:
    im.resize((px, px), Image.LANCZOS).save(os.path.join(out, f'icone-{nome}.png'))
