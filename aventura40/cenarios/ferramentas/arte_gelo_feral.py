"""Recorte do fundo verde: Sylveth (maga de gelo) e Fenric (druida feral) -> img/ui/<n>_corpo.png e _busto.png"""
import numpy as np
from scipy import ndimage as N
from PIL import Image
U='/home/claude/dallarian/aventura/jogo/img/ui/'
def limpa(p):   # personagem com verde na roupa: só mexe na beirada do fundo puro
    a=np.array(Image.open(p).convert('RGB')).astype(np.float32); r,g,b=a[...,0],a[...,1],a[...,2]; m=np.maximum(r,b); d=g-m
    nuc=(g>215)&(d>150)|(d>135); L,n=N.label(nuc); t=N.sum(nuc,L,range(1,n+1)); nuc=np.isin(L,1+np.where(t>=3)[0]); perto=N.distance_transform_edt(~nuc)
    al=np.where(nuc,0,np.where(perto<=3.5,np.clip(1-(d-30)/150,0,1),1)); bri=(perto<=26)&(r>150)&(g>170)&(b<140)&(d>-10); g2=np.where((perto<=4.5)&(d>0),m,g); g2=np.where(bri,np.minimum(g,r*.93),g2); o=np.dstack([r,g2,b,al*255]).clip(0,255).astype(np.uint8); o[al<.35]=0
    L,n=N.label(o[...,3]>0,np.ones((3,3))); t=N.sum(o[...,3]>0,L,range(1,n+1)); o[np.isin(L,1+np.where(t<60)[0])]=0; return Image.fromarray(o)
LS=(('c28f818b','gelo_ini',(0,0,640,1024),(790,60,1420,690)),('c56d4a49','gelo',(0,0,640,1024),(770,80,1400,710)),('cd0de159','feral_ini',(0,0,570,1024),(730,50,1400,720)),('003c8ffc','feral',(0,0,575,1024),(740,90,1400,750)))
W=Image.new('RGB',(3600,960),(150,60,150)); x=0
for f,n,corte,bu in LS:
    a=limpa(f'/mnt/user-data/uploads/{f}-image.png'); o=np.array(a.crop(corte)); L,k=N.label(o[...,3]>0,np.ones((3,3))); big=np.argmax(np.bincount(L.ravel())[1:])+1; o[(L!=big)&(L>0)&np.isin(L,L[:,-120:])]=0; c=Image.fromarray(o); c=c.crop(c.getbbox()); c=c.resize((round(c.width*960/c.height),960),Image.LANCZOS); c.save(U+n+'_corpo.png'); b=a.crop(bu).resize((256,256),Image.LANCZOS); b.save(U+n+'_busto.png'); print(n,c.size)
    for i in(c,b): W.paste(i,(x,0),i); x+=i.width+5
W.save('/tmp/aa.png')
