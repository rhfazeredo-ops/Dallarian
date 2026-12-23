"""Folha do dono em fundo verde (corpo inteiro à esquerda, busto à direita) -> img/ui/<nome>_corpo.png (640 de altura) e _busto.png (192).
python3 recorta.py <imagem> <nome> <x que separa corpo e busto>"""
import sys,numpy as np
from PIL import Image
from scipy.ndimage import label
f,n,cx=sys.argv[1],sys.argv[2],int(sys.argv[3]); O='/home/claude/dallarian/aventura/jogo/img/ui/'
a=np.array(Image.open(f).convert('RGB')).astype(float); r,g,b=a[...,0],a[...,1],a[...,2]
VERDE=len(sys.argv)>4   # 4º argumento: personagem de roupa verde (só tira o verde puro do fundo)
sobra=g-np.maximum(r,b); al=1-np.clip((sobra-(105 if VERDE else 28))/(130 if VERDE else 120),0,1)            # quanto de verde puro sobra em cada ponto
import os
for q in filter(None,os.environ.get('OLHOS','').split(';')): x0,y0,x1,y1=map(int,q.split(',')); al[y0:y1,x0:x1]=1   # olhos verdes não são fundo
g2=np.where(al<1,np.minimum(g,np.maximum(r,b)),g); rgb=np.stack([r,g2,b],-1)
esc=np.clip(al,.02,1)[...,None]; rgb=np.where((al<1)[...,None],np.clip(rgb/esc,0,255),rgb)   # tira o verde misturado na borda
im=np.dstack([rgb,al*255]).astype(np.uint8); lb,_=label(im[...,3]>90)
def pega(x0,x1):
    s=lb[:,x0:x1]; k=np.bincount(s[s>0]).argmax(); m=lb==k; ys,xs=np.where(m); c=im.copy(); from scipy.ndimage import binary_dilation as d; c[~d(m,iterations=2)]=0; return Image.fromarray(c[max(0,ys.min()-2):ys.max()+3,max(0,xs.min()-2):xs.max()+3])
def reduz(i,w,h): 
    p=np.array(i).astype(np.float32); p[...,:3]*=p[...,3:]/255; q=np.dstack([np.array(Image.fromarray(p[...,c]).resize((w,h),Image.LANCZOS)) for c in range(4)]); A=np.clip(q[...,3:],1e-3,255); q[...,:3]=q[...,:3]/A*255; return Image.fromarray(np.clip(q,0,255).astype(np.uint8))
c=pega(0,cx); H=960; c2=reduz(c,round(c.width*H/c.height),H); c2.save(O+n+'_corpo.png')
u=pega(cx,a.shape[1]); L=u.width; q=Image.new('RGBA',(L,L)); q.paste(u,(0,L-u.height) if u.height<=L else (0,0)); reduz(q,256,256).save(O+n+'_busto.png'); print(n,c2.size,u.size)
