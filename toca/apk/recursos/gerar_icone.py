# Gera o ícone do TOCA (fundo coral, TOCA em creme com contorno escuro).
# Uso: python3 toca/apk/recursos/gerar_icone.py toca/apk/recursos
from PIL import Image, ImageDraw, ImageFont
import sys, os
S=512
im=Image.new("RGBA",(S,S),(0,0,0,0)); d=ImageDraw.Draw(im)
d.rectangle([0,0,S,S],fill="#ff9f7a")
f=ImageFont.truetype("/usr/share/fonts/truetype/google-fonts/Poppins-Bold.ttf",128)
t="TOCA"; b=d.textbbox((0,0),t,font=f,stroke_width=11)
x=(S-(b[2]-b[0]))/2-b[0]; y=(S-(b[3]-b[1]))/2-b[1]
d.text((x,y),t,font=f,fill="#fff3dc",stroke_width=11,stroke_fill="#3a1f1a")
out=sys.argv[1]; os.makedirs(out,exist_ok=True)
im.save(os.path.join(out,"icone-512.png"))
for nome,px in [("mdpi",48),("hdpi",72),("xhdpi",96),("xxhdpi",144),("xxxhdpi",192)]:
    im.resize((px,px),Image.LANCZOS).save(os.path.join(out,f"icone-{nome}.png"))
