"""Recorta folhas do ChatGPT (fundo magenta) e transforma cada peça em pixel art de verdade:
reduz para a grade do jogo (PPT pixels por quadrado), trava uma paleta por folha e amplia 4x sem borrar.
Uso: python3 pixelar.py  (caminhos e nomes definidos em FOLHAS no fim)"""
import json,sys,numpy as np
from PIL import Image
from scipy import ndimage
PPT=20; UP=4
def chave(a):
    r,g,b=a[...,0].astype(int),a[...,1].astype(int),a[...,2].astype(int)
    mag=(r>150)&(b>150)&(g<120)&(abs(r-b)<90)
    return ~mag
def recortes(src,cols,rows):
    a=np.asarray(Image.open(src).convert('RGBA'));m=chave(a)
    m=ndimage.binary_opening(m,iterations=2)
    lab,n=ndimage.label(m);sl=ndimage.find_objects(lab);sz=ndimage.sum(m,lab,range(1,n+1))
    H,W=m.shape;cw,ch=W/cols,H/rows;cel={}
    for i,s in enumerate(sl):
        if sz[i]<150: continue
        cy=(s[0].start+s[0].stop)/2;cx=(s[1].start+s[1].stop)/2
        cel.setdefault((int(cy//ch),int(cx//cw)),[]).append(i+1)
    out={}
    for (r,c),ids in cel.items():
        mm=np.isin(lab,ids);ys,xs=np.where(mm);y0,y1,x0,x1=ys.min(),ys.max()+1,xs.min(),xs.max()+1
        rgba=a[y0:y1,x0:x1].copy();al=mm[y0:y1,x0:x1]
        # tira o rosa que vaza na borda
        rr,gg,bb=rgba[...,0].astype(int),rgba[...,1].astype(int),rgba[...,2].astype(int)
        rosa=(rr>gg+60)&(bb>gg+60)
        al=al&~(rosa&~ndimage.binary_erosion(al,iterations=3))
        rgba[...,3]=al*255
        out[(r,c)]=Image.fromarray(rgba,'RGBA')
    return out
def pixelar(im,f):
    w,h=max(1,round(im.width*f)),max(1,round(im.height*f))
    a=np.asarray(im).astype(float);al=a[...,3:]/255
    pre=np.concatenate([a[...,:3]*al,a[...,3:]],-1)
    sm=np.asarray(Image.fromarray(pre.astype(np.uint8),'RGBA').resize((w,h),Image.BOX)).astype(float)
    A=sm[...,3];rgb=np.where(A[...,None]>0,sm[...,:3]/np.maximum(A[...,None],1)*255,0)
    out=np.zeros((h,w,4),np.uint8);out[...,:3]=np.clip(rgb,0,255);out[...,3]=np.where(A>110,255,0)
    return Image.fromarray(out,'RGBA')
def paleta(ims,n=48):
    px=np.concatenate([np.asarray(i)[np.asarray(i)[...,3]>0][:,:3] for i in ims])
    pal=Image.fromarray(px.reshape(1,-1,3).astype(np.uint8),'RGB').quantize(n,method=Image.MEDIANCUT)
    res=[]
    for i in ims:
        q=i.convert('RGB').quantize(palette=pal,dither=Image.NONE).convert('RGB')
        o=np.asarray(i).copy();o[...,:3]=np.asarray(q);res.append(Image.fromarray(o,'RGBA'))
    return res
def contorno(im):
    """contorno escuro de 1 pixel onde falta (deixa a peça legível sobre o chão)"""
    a=np.asarray(im).copy();al=a[...,3]>0
    return Image.fromarray(a,'RGBA')
