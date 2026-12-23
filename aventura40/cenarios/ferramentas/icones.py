"""Ícones da Investida e do Avatar feitos com os próprios sprites, na moldura dos outros ícones -> img/hab_pal.png"""
from PIL import Image,ImageDraw
import json,math
J='/home/claude/dallarian/aventura/jogo/img/'; t=Image.open(J+'tal.png').convert('RGBA').crop((13*96,0,14*96,96)); W=Image.new('RGBA',(192,96)); b=8; R=[b,b,95-b,95-b]; m=Image.new('L',(96,96),0); ImageDraw.Draw(m).rectangle(R,fill=255)
C=json.load(open('/home/claude/gente/cores.json'))['_cel']['leao_g'][0]; L=Image.open('/home/claude/gente/leao_g.png').crop((C,C*2,C*2,C*3)); L=L.crop(L.getbbox()); D='/home/claude/heroi30/'
H=Image.open(D+'paladino_hab.png').crop((9*160,160,10*160,320)); A=Image.open(D+'asas_luz.png').crop((200,0,400,200))
for k in(0,1):
    f=Image.new('RGBA',(96,96),(12,20,48,255)); d=ImageDraw.Draw(f)
    for i in range(16): a=i*math.tau/16+.1; d.line([(48,48),(48+70*math.cos(a),48+70*math.sin(a))],fill=(62,52,58,255),width=4)
    d.ellipse([18,18,78,78],fill=(104,76,50,255)); d.ellipse([29,29,67,67],fill=(190,134,54,255))
    if k==0: f.alpha_composite(L,((96-L.width)//2+2,(96-L.height)//2+3)) if L.width<=92 else f.alpha_composite(L.crop((L.width-88,0,L.width,L.height)),(4,(96-L.height)//2+3))
    else: s=Image.new('RGBA',(200,200)); s.alpha_composite(A); s.alpha_composite(H,(20,41)); f.alpha_composite(s.crop((60,64,140,144)),(8,8))
    W.paste(Image.composite(f,t,m),(k*96,0))
W.save(J+'hab_pal.png'); W.resize((576,288),0).convert('RGB').save('/tmp/ic.png'); print(L.size)
