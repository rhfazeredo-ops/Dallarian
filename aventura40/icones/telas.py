# telas de início, salão, estábulo, logo e ícone do aplicativo (folhas 30 a 35)
from PIL import Image,ImageDraw
import sys
U='/mnt/user-data/uploads/';D='/home/claude/dallarian/aventura/';J=D+'jogo/img/'
ab=lambda f:Image.open(U+f+'-image.png').convert('RGB'); sv=lambda i,n:i.save(J+f'ui/{n}.jpg',quality=91,subsampling=0,optimize=True,progressive=True)
sv(ab('2332ea48'),'titulo_aldren'); sv(ab('2975e9fe'),'titulo_dragao'); sv(ab('71b35c64'),'titulo_gelido')
s=ab('020b5f60')
# tira o leão do palco: ficava atrás do pé do herói e parecia sujeira
import numpy as np
from PIL import ImageFilter
X0,Y0,X1,Y1=548,562,700,632; rem=s.crop((X0+165,Y0,X1+165,Y1)); mk=Image.new('L',rem.size,0); ImageDraw.Draw(mk).rounded_rectangle((7,5,rem.width-8,rem.height-6),14,fill=255); s.paste(rem,(X0,Y0),mk.filter(ImageFilter.GaussianBlur(4)))
o=s.resize((1914,822),Image.LANCZOS) if 0 else Image.new('RGB',(1914,822)); o.paste(s,(1,0)); o.paste(s,(0,0)); sv(o,'salao_dia')
e=ab('29fffb54'); h=round(866*1914/1817); e=e.resize((1914,h),Image.LANCZOS).crop((0,55,1914,877)); sv(e,'estabulo')
l=Image.open('chat/logo.png'); l.resize((640,round(640*l.height/l.width)),Image.LANCZOS).save(J+'tela/logo.png',optimize=True)
a=Image.open('chat/app.png'); m=min(a.size); q=Image.new('RGBA',(max(a.size),)*2); q.alpha_composite(a,((q.width-a.width)//2,(q.height-a.height)//2))
b=24; cheio=a.convert('RGB').crop((b,b,a.width-b,a.height-b)); k=min(cheio.size); x=(cheio.width-k)//2; cheio=cheio.crop((x,0,x+k,k))
cheio.resize((512,512),Image.LANCZOS).save(J+'icone-512.png',optimize=True); cheio.resize((192,192),Image.LANCZOS).save(J+'icone-192.png',optimize=True); cheio.resize((1024,1024),Image.LANCZOS).save(D+'ios/recursos/icone-1024.png',optimize=True)
q.resize((512,512),Image.LANCZOS).save(D+'apk/recursos/icone-512.png',optimize=True)
for n,t in(('mdpi',48),('hdpi',72),('xhdpi',96),('xxhdpi',144),('xxxhdpi',192)): q.resize((t,t),Image.LANCZOS).save(D+f'apk/recursos/icone-{n}.png',optimize=True)
