# põe a Pedra de Retorno no quadro azul-marinho e dourado dos outros ícones (rodar depois de pedra_ic.py)
import numpy as np
from PIL import Image,ImageFilter
D='/home/claude/dallarian/aventura/jogo/img/'; h=Image.open(D+'hab2.png').convert('RGBA'); a=np.array(h.crop((18*96,0,19*96,96)).resize((144,144),Image.LANCZOS)).astype(float); s=Image.open(D+'pedras.png').convert('RGBA'); s=s.crop(s.getbbox()); s=s.resize((112,round(112*s.height/s.width)),Image.LANCZOS)
f=a.copy(); y,x=np.mgrid[0:144,0:144]; r=np.hypot(x-71.5,y-74); k=np.clip(1-r/74,0,1)[...,None]**1.3; m=(x>7)&(x<136)&(y>7)&(y<136); bg=np.array([4,14,40])+(np.array([40,130,170])-[4,14,40])*k*.75; f[m,:3]=bg[m]; f[m,3]=255
W=Image.fromarray(f.astype('uint8')); P=((144-112)//2,(144-s.height)//2+2); g=Image.new('RGBA',W.size); g.paste(s,P,s); q=np.array(g).astype(float); lz=(q[...,2]>190)&(q[...,2]-q[...,0]>70)&(q[...,3]>0); q[...,:3]=np.where((q[...,3:]>0)&~lz[...,None],q[...,:3]*np.array([.62,.66,.8]),q[...,:3]); g=Image.fromarray(q.astype('uint8'))
L=np.zeros((144,144,4)); L[lz]=(110,226,255,255); L=Image.fromarray(L.astype('uint8')).filter(ImageFilter.GaussianBlur(5)); W.alpha_composite(g); W=Image.alpha_composite(W,L); W.alpha_composite(Image.fromarray(np.where(lz[...,None],q,0).astype('uint8'))); W.save(D+'pedras.png'); W.save('/tmp/z.png')
