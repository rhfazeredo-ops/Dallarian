# recorta as folhas vindas do ChatGPT: grade com faixa verde e fundo azul-noite -> chat/<nome>.png (transparente)
import sys,json
import numpy as np
from PIL import Image
from scipy import ndimage as N
def faixas(m):   # trechos seguidos de True
    d=np.diff(np.r_[0,m.astype(int),0]); return [(a,b) for a,b in zip(np.where(d==1)[0],np.where(d==-1)[0]) if b-a>60]
def celas(im):
    a=np.asarray(im.convert('RGB')).astype(int); v=(a[...,1]>200)&(a[...,0]<90)&(a[...,2]<90)
    return a,[(x0,y0,x1,y1) for y0,y1 in faixas(v.mean(1)<.8) for x0,x1 in faixas(v.mean(0)<.8)]
def solta(a):
    a=a[3:-3,3:-3]; h,w=a.shape[:2]; bor=np.r_[a[:4].reshape(-1,3),a[-4:].reshape(-1,3),a[:,:4].reshape(-1,3),a[:,-4:].reshape(-1,3)]; f=np.median(bor,0)
    d=np.sqrt(((a-f)**2).sum(2)); like=d<15                          # fundo liso; o contorno do desenho é quase preto, sem azul
    L,n=N.label(like); keep=np.zeros(n+1,bool); bd=np.unique(np.r_[L[0],L[-1],L[:,0],L[:,-1]]); keep[bd]=True
    s=N.sum(like,L,range(n+1)); keep|=s>70; keep[0]=False; bg=keep[L]
    fg=~bg; L,n=N.label(fg); s=N.sum(fg,L,range(n+1)); fg=fg&(s>60)[L]
    al=np.clip(N.gaussian_filter(fg.astype(float),.7)*1.5-.35,0,1)
    return Image.fromarray(np.dstack([a,al*255]).astype(np.uint8),'RGBA')
if __name__=='__main__':
    im=Image.open(sys.argv[1]); nomes=sys.argv[2].split(); a,C=celas(im); print(len(C),'quadros'); assert len(C)==len(nomes)
    for (x0,y0,x1,y1),n in zip(C,nomes): solta(a[y0:y1,x0:x1]).save(f'chat/{n}.png')
