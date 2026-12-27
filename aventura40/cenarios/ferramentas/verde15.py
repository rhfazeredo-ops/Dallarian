"""Sobras do fundo verde dentro das artes das 15 skins (rodar depois de arte_skins15.py)."""
import numpy as np; from PIL import Image
U='/home/claude/dallarian/aventura/jogo/img/ui/'
def f(n,box,fn):
    p=U+n+'_corpo.png'; a=np.array(Image.open(p).convert('RGBA')); x0,y0,x1,y1=box; w=a[y0:y1,x0:x1]; r,g,b,_=[w[...,i].astype(int) for i in range(4)]; m=fn(w,r,g,b)&(w[...,3]>0); print(n,int(m.sum())); Image.fromarray(a).save(p)
def pinta(c,cond):
    def k(w,r,g,b): m=cond(r,g,b); l=np.clip(np.maximum(r,g)/150,.35,1.15)[...,None]; w[...,:3][m]=np.clip(np.array(c)*l,0,255).astype(np.uint8)[m]; return m
    return k
def some(cond):
    def k(w,r,g,b): m=cond(r,g,b)&(w[...,3]>0); w[m]=0; return m
    return k
vd=lambda t:(lambda r,g,b:(g>r+t)&(g>b+t))
f('sacerdotisa_leal',(170,325,240,412),pinta((40,62,140),vd(4)))
def halo(w,r,g,b):
    yy,xx=np.mgrid[:w.shape[0],:w.shape[1]]; m=((xx-46)**2+(yy-60)**2<48**2)&(b<np.minimum(r,g)*.72)&(g>r*.74); w[...,:3][m]=(255,220,110); return m
f('sacerdotisa_coroa',(50,40,165,165),halo)
f('arcano_asa',(395,72,546,205),some(lambda r,g,b:(g>r*1.18)&(b<g*.3)))
f('bruxo_alcateia',(0,60,660,420),some(vd(8)))
f('maga_leal',(0,40,215,265),some(vd(5))); f('maga_leal',(385,40,600,265),some(vd(5)))
f('gelo_luarh',(105,130,145,175),pinta((60,56,74),lambda r,g,b:(g>r+25)&(g>b+25)))

from scipy import ndimage as N
for n in('arcano_asa','maga_leal','bruxo_alcateia'):   # farelos soltos
    p=U+n+'_corpo.png'; a=np.array(Image.open(p)); l,k=N.label(a[...,3]>0,np.ones((3,3))); q=np.bincount(l.ravel()); a[np.isin(l,np.where(q<40)[0])]=0; Image.fromarray(a).save(p)
