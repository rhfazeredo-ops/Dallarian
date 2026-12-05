import numpy as np
from PIL import Image
from scipy import ndimage
SRC='/mnt/user-data/uploads/3b49b62c-image.png'
im=Image.open(SRC).convert('RGBA');A=np.asarray(im).astype(int)
def verde(a):r,g,b=a[...,0],a[...,1],a[...,2];return (g>r+40)&(g>b+30)
def vista(x0,x1,y0=15,y1=385):
    a=A[y0:y1,x0:x1].copy();m=~verde(a);m=ndimage.binary_opening(m,iterations=1)
    lab,n=ndimage.label(m);sz=ndimage.sum(m,lab,range(1,n+1));k=np.argmax(sz)+1;m=lab==k;m=ndimage.binary_fill_holes(m)
    ys,xs=np.where(m);a=a[ys.min():ys.max()+1,xs.min():xs.max()+1];m=m[ys.min():ys.max()+1,xs.min():xs.max()+1]
    a[...,3]=m*255;return Image.fromarray(a.astype(np.uint8),'RGBA')
V=[vista(760,950),vista(950,1080),vista(1100,1290),vista(1350,1500)]
H=60
def reduz(im,h=H):
    f=h/im.height;w=round(im.width*f)
    a=np.asarray(im).astype(float);al=a[...,3:]/255;pre=np.concatenate([a[...,:3]*al,a[...,3:]],-1)
    sm=np.asarray(Image.fromarray(pre.astype(np.uint8),'RGBA').resize((w,h),Image.LANCZOS)).astype(float)
    Aa=sm[...,3];rgb=np.where(Aa[...,None]>0,sm[...,:3]/np.maximum(Aa[...,None],1)*255,0)
    o=np.zeros((h,w,4),np.uint8);o[...,:3]=np.clip(rgb,0,255);o[...,3]=np.where(Aa>120,255,0);return Image.fromarray(o,'RGBA')
R=[reduz(v) for v in V]
# paleta única
px=np.concatenate([np.asarray(r)[np.asarray(r)[...,3]>0][:,:3] for r in R])
pal=Image.fromarray(px.reshape(1,-1,3).astype(np.uint8),'RGB').quantize(30,method=Image.MEDIANCUT,kmeans=2)
OUT='#1e1410'
def fecha(r):
    a=np.asarray(r).copy();q=np.asarray(r.convert('RGB').quantize(palette=pal,dither=Image.NONE).convert('RGB'));a[...,:3]=q
    al=a[...,3]>0;H2,W2=al.shape
    b=np.zeros((H2+2,W2+2,4),np.uint8);b[1:-1,1:-1]=a;m=b[...,3]>0
    ring=ndimage.binary_dilation(m)&~m
    b[ring]=[0x1e,0x14,0x10,255]
    return Image.fromarray(b,'RGBA')
F=[fecha(r) for r in R]
for i,f in enumerate(F):f.save(f'p{i}.png')
W=sum(f.width for f in F)+30;s=Image.new('RGBA',(W,64),(90,60,40,255));x=0
for f in F:s.alpha_composite(f,(x,0));x+=f.width+10
s.resize((W*6,64*6),Image.NEAREST).save('prev.png');print([f.size for f in F])
