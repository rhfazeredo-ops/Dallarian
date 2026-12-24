import numpy as np
from PIL import Image
U='/home/claude/dallarian/aventura/jogo/img/ui/'
def limpa(p):
    a=np.array(Image.open(p).convert('RGB')).astype(np.float32); r,g,b=a[...,0],a[...,1],a[...,2]; m=np.maximum(r,b); d=g-m
    al=np.clip(1-(d-24)/60,0,1); g2=np.minimum(g,m+ (np.maximum(r,b)*.0)+np.where(d>0,0,999)); g2=np.where(d>12,m,g); o=np.dstack([r,g2,b,al*255]).clip(0,255).astype(np.uint8); o[al<.35]=0; return Image.fromarray(o)
for f,n,corte,bu in(('1655a1a8','maga_ini',(0,0,650,1024),(750,96,1394,740)),):
    a=limpa(f'/mnt/user-data/uploads/{f}-image.png'); c=a.crop(corte); c=c.crop(c.getbbox()); c=c.resize((round(c.width*960/c.height),960),Image.LANCZOS); c.save(U+n+'_corpo.png',optimize=True); b=a.crop(bu).resize((256,256),Image.LANCZOS); b.save(U+n+'_busto.png',optimize=True); print(n,c.size)
W=Image.new('RGB',(1500,960),(150,60,150)); x=0
for n in('maga_ini','maga'):
    for k in('_corpo','_busto'): a=Image.open(U+n+k+'.png'); W.paste(a,(x,0),a); x+=a.width+5
W.save('/tmp/aa.png')
