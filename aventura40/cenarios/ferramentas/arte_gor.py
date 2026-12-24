import numpy as np
from scipy import ndimage as N
from PIL import Image
U='/home/claude/dallarian/aventura/jogo/img/ui/'
def limpa(p):
    a=np.array(Image.open(p).convert('RGB')).astype(np.float32); r,g,b=a[...,0],a[...,1],a[...,2]; m=np.maximum(r,b); d=g-m
    al=np.clip(1-(d-24)/60,0,1); g2=np.minimum(g,m+ (np.maximum(r,b)*.0)+np.where(d>0,0,999)); g2=np.where(d>12,m,g); 
    from scipy import ndimage as N   # só é fundo a mancha verde que encosta em verde puro de verdade; olho verde fica
    L,n=N.label(d>12,np.ones((3,3))); puro=(g>225)&(r<60)&(b<60); q=N.sum(puro,L,range(1,n+1)); ok=np.zeros(n+1,bool); ok[1:]=q>=40; cx_=np.zeros_like(ok[L]); [cx_.__setitem__((slice(y0,y1),slice(x0,x1)),True) for x0,y0,x1,y1 in(((200,470,300,600),) if 'cecb' in p else ())]; olho=(L>0)&~ok[L]&cx_; al=np.where(olho,1,al); g2=np.where(olho,g,g2); print('manchas mantidas',int((~ok[1:]).sum()),int(olho.sum()))
    if 'cecb' in p:   # ervas da bolsa: verde de verdade, só sai o fundo puro
        z=np.zeros_like(al,bool); z[455:530,205:300]=1; f_=N.binary_dilation((g>170)&(r<110)&(b<110)&(d>95)); v=z&~f_; al=np.where(v,1,al); g2=np.where(v,g,g2)
    o=np.dstack([r,g2,b,al*255]).clip(0,255).astype(np.uint8); o[al<.35]=0; return Image.fromarray(o)
for f,n,corte,bu in (('e8a6072f','orc_ossos',(0,0,752,1024),(780,0,1480,700)),('cecb5972','bruxo_ini',(0,0,625,1024),(740,40,1400,700)),('2c89d0dd','bruxo',(0,0,674,1024),(740,40,1400,700)),('14b5f0b6','bruxo_negro',(0,0,690,1024),(740,60,1410,730))):
    a=limpa(f'/mnt/user-data/uploads/{f}-image.png'); c=a.crop(corte); o_=np.array(c); L_,n_=N.label(o_[...,3]>0,np.ones((3,3))); big=np.argmax(np.bincount(L_.ravel())[1:])+1; bad=set(L_[:,-1])-{0,big}; o_[np.isin(L_,list(bad))]=0; c=Image.fromarray(o_); c=c.crop(c.getbbox()); c=c.resize((round(c.width*960/c.height),960),Image.LANCZOS); c.save(U+n+'_corpo.png',optimize=True); b=a.crop(bu).resize((256,256),Image.LANCZOS); b.save(U+n+'_busto.png',optimize=True); print(n,c.size)
W=Image.new('RGB',(3600,960),(150,60,150)); x=0
for n in('orc_ossos','bruxo_ini','bruxo','bruxo_negro'):
    for k in('_corpo','_busto'): a=Image.open(U+n+k+'.png'); W.paste(a,(x,0),a); x+=a.width+5
W.save('/tmp/aa.png')
