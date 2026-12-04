# Recorta a folha de poses do herói (grade 3x2, fundo cinza) e reduz para pixel nativo: art/heroi_poses/pN.png
import numpy as np,os,sys
from PIL import Image
from scipy import ndimage
src=sys.argv[1] if len(sys.argv)>1 else 'ref/heroi_poses.png';out=sys.argv[2] if len(sys.argv)>2 else 'art/heroi_poses'
ALVO=int(sys.argv[3]) if len(sys.argv)>3 else 96   # altura nativa (px) da pose 1
im=Image.open(src).convert('RGB');a=np.asarray(im).astype(int);H,W=a.shape[:2]
bg=np.median(a[:6].reshape(-1,3),0);d=np.abs(a-bg).sum(2);os.makedirs(out,exist_ok=True)
COLS=int(sys.argv[5]) if len(sys.argv)>5 else 3;ROWS=int(sys.argv[6]) if len(sys.argv)>6 else 2
cells=[];esc=None
for k in range(COLS*ROWS):
    r,c=divmod(k,COLS);y0,y1=r*H//ROWS,(r+1)*H//ROWS;x0,x1=c*W//COLS,(c+1)*W//COLS
    dd=d[y0:y1,x0:x1];bl,_=ndimage.label(dd<=34);bo=set(np.unique(np.concatenate([bl[0],bl[-1],bl[:,0],bl[:,-1]])))-{0}
    fg=~np.isin(bl,list(bo));lab,n=ndimage.label(fg);tam=ndimage.sum(fg,lab,range(1,n+1))
    keep=np.isin(lab,[i+1 for i,t in enumerate(tam) if t>=30])
    ys,xs=np.where(keep);Y0,Y1,X0,X1=ys.min(),ys.max()+1,xs.min(),xs.max()+1
    rgba=np.dstack([a[y0:y1,x0:x1],np.where(keep,255,0)]).astype('uint8')[Y0:Y1,X0:X1]
    cells.append(Image.fromarray(rgba,'RGBA'))
REF=int(sys.argv[4]) if len(sys.argv)>4 else 0
esc=ALVO/cells[REF].height
for k,im in enumerate(cells):
    w,h=max(1,round(im.width*esc)),max(1,round(im.height*esc))
    # média de cor só dos pixels opacos (evita borda cinza), alfa por limiar
    pm=np.asarray(im).astype(float);al=pm[...,3:]/255;pre=Image.fromarray(np.dstack([pm[...,:3]*al,pm[...,3]]).astype('uint8'),'RGBA')
    sm=np.asarray(pre.resize((w,h),Image.BOX)).astype(float);A=sm[...,3]/255
    rgb=np.where(A[...,None]>0,sm[...,:3]/np.maximum(A,1e-3)[...,None],0).clip(0,255)
    o=np.dstack([rgb,np.where(A>.45,255,0)]).astype('uint8');Image.fromarray(o,'RGBA').save(f'{out}/p{k+1}.png');print(k+1,w,h)
