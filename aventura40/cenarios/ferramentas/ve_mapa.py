import sys,json
from PIL import Image,ImageDraw,ImageFont
n=sys.argv[1]; j=json.load(open(f'/home/claude/mundo40/{n}.json')); F=Image.open(f'/home/claude/mundo40/{n}_fundo.png').convert('RGB'); R=Image.open(f'/home/claude/mundo40/{n}_frente.png').convert('RGBA')
for p in sorted(j['pecas'],key=lambda p:p[6]): F.paste(R.crop((p[0],p[1],p[0]+p[4],p[1]+p[5])),(p[2],p[3]),R.crop((p[0],p[1],p[0]+p[4],p[1]+p[5])))
g=ImageDraw.Draw(F); f=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',26); W,H=F.size
for i in range(1,10): x,y=W*i//10,H*i//10; g.line((x,0,x,H),fill=(255,0,90)); g.line((0,y,W,y),fill=(255,0,90)); g.text((x+3,2),f'.{i}',fill=(200,0,60),font=f); g.text((3,y+2),f'.{i}',fill=(200,0,60),font=f)
for s in j['saidas']: g.rectangle(s['r'],outline=(255,120,0),width=4); g.text((max(10,min(W-240,s['r'][0]))+4,max(40,min(H-60,s['r'][1]))),str(s['para']),fill=(0,0,0),font=f)
F.resize((W*3//4,H*3//4),Image.LANCZOS).save(f'/tmp/vm_{n}.png'); print(W,H,j.get('portas'))
