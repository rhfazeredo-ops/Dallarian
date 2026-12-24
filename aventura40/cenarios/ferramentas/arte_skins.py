import numpy as np
from PIL import Image
U='/home/claude/dallarian/aventura/jogo/img/ui/'
def limpa(p):
    a=np.array(Image.open(p).convert('RGB')).astype(np.float32); r,g,b=a[...,0],a[...,1],a[...,2]; m=np.maximum(r,b); d=g-m
    al=np.clip(1-(d-24)/60,0,1); g2=np.minimum(g,m+ (np.maximum(r,b)*.0)+np.where(d>0,0,999)); g2=np.where(d>12,m,g); 
    from scipy import ndimage as N   # só é fundo a mancha verde que encosta em verde puro de verdade; olho verde fica
    L,n=N.label(d>12,np.ones((3,3))); puro=(g>225)&(r<60)&(b<60); q=N.sum(puro,L,range(1,n+1)); ok=np.zeros(n+1,bool); ok[1:]=q>=40; cx_=np.zeros_like(ok[L]); [cx_.__setitem__((slice(y0,y1),slice(x0,x1)),True) for x0,y0,x1,y1 in(((330,48,381,73) if 'bf40' in p else (330,48,412,98)),(1050,255,1200,312))]; olho=(L>0)&~ok[L]&cx_; al=np.where(olho,1,al); g2=np.where(olho,g,g2); print('manchas mantidas',int((~ok[1:]).sum()),int(olho.sum()))
    o=np.dstack([r,g2,b,al*255]).clip(0,255).astype(np.uint8); o[al<.35]=0; return Image.fromarray(o)
for f,n,corte,bu in (('bf4013af','arcano_sangue',(0,0,600,1024),(730,96,1420,786)),('aa5ba412','paladina_estrela',(0,0,660,1024),(790,120,1430,760)),('3648aa97','paladino_leao',(0,0,650,1024),(780,140,1420,780))):
    a=limpa(f'/mnt/user-data/uploads/{f}-image.png'); c=a.crop(corte); c=c.crop(c.getbbox()); c=c.resize((round(c.width*960/c.height),960),Image.LANCZOS); c.save(U+n+'_corpo.png',optimize=True); b=a.crop(bu).resize((256,256),Image.LANCZOS); b.save(U+n+'_busto.png',optimize=True); print(n,c.size)
W=Image.new('RGB',(2500,960),(150,60,150)); x=0
for n in('arcano_sangue','paladina_estrela','paladino_leao'):
    for k in('_corpo','_busto'): a=Image.open(U+n+k+'.png'); W.paste(a,(x,0),a); x+=a.width+5
W.save('/tmp/aa.png')
