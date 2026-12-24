"""Recorte do fundo verde: Ignara (chamas azuis e Carmesim), Thrakar Carmesim e Kazhra do Rinoceronte -> img/ui/<n>_corpo.png e _busto.png"""
import numpy as np
from scipy import ndimage as N
from PIL import Image
U='/home/claude/dallarian/aventura/jogo/img/ui/'
def limpa(p):
    a=np.array(Image.open(p).convert('RGB')).astype(np.float32); r,g,b=a[...,0],a[...,1],a[...,2]; m=np.maximum(r,b); d=g-m
    # fundo = mancha que encosta em verde puro; pedra turquesa e arco-íris ficam
    L,n=N.label(d>12,np.ones((3,3))); puro=(g>225)&(r<60)&(b<60); q=N.sum(puro,L,range(1,n+1)); ok=np.zeros(n+1,bool); mg=N.mean(g,L,range(1,n+1)); gema=np.zeros(g.shape,bool); 'f36a' in p and gema.__setitem__((slice(425,745),slice(340,410)),True); ok[1:]=(q>=12)|((mg>150)&(N.mean(b,L,range(1,n+1))<130)); f=ok[L]&~gema
    al=np.where(f,np.clip(1-(d-24)/60,0,1),1); g2=np.where((f&(d>0))|((d>8)&(b<g*.8)&~gema),m,g); o=np.dstack([r,g2,b,al*255]).clip(0,255).astype(np.uint8); o[al<.35]=0
    L,n=N.label(o[...,3]>0,np.ones((3,3))); t=N.sum(o[...,3]>0,L,range(1,n+1)); o[np.isin(L,1+np.where(t<60)[0])]=0; return Image.fromarray(o)
LS=(('f36a33b3','maga_azul',(0,0,660,1024),(800,100,1400,700)),('7c5139f5','maga_carmesim',(0,0,645,1024),(790,90,1450,750)),('ed470364','orc_carmesim',(0,0,662,1024),(790,10,1470,690)),('96753b03','xama_rino',(0,0,640,1024),(820,0,1460,640)))
W=Image.new('RGB',(3400,960),(150,60,150)); x=0
for f,n,corte,bu in LS:
    a=limpa(f'/mnt/user-data/uploads/{f}-image.png'); o=np.array(a.crop(corte)); L,k=N.label(o[...,3]>0,np.ones((3,3))); big=np.argmax(np.bincount(L.ravel())[1:])+1; o[np.isin(L,list(set(L[:,-1])-{0,big}))]=0; c=Image.fromarray(o); c=c.crop(c.getbbox()); c=c.resize((round(c.width*960/c.height),960),Image.LANCZOS); c.save(U+n+'_corpo.png'); b=a.crop(bu).resize((256,256),Image.LANCZOS); b.save(U+n+'_busto.png'); print(n,c.size)
    for i in(c,b): W.paste(i,(x,0),i); x+=i.width+5
W.save('/tmp/aa.png')
