# Recorta a folha de peças da superfície (grade 4x3, fundo cinza liso) em PNGs transparentes: art/sup/<nome>.png
import numpy as np,os
from PIL import Image
from scipy import ndimage
im=Image.open('ref/sup_folha.png').convert('RGB');a=np.asarray(im).astype(int)
H,W=a.shape[:2];bg=np.median(a[:8,:].reshape(-1,3),0);d=np.abs(a-bg).sum(2)
NOMES=['casa_tijolo','casa_madeira','galpao','carro','caminhonete','barris','armario','bau_militar','arvore_seca','moita','poste_caido','elevador']
os.makedirs('art/sup',exist_ok=True)
for k,nm in enumerate(NOMES):
    r,c=divmod(k,4);y0,y1=r*H//3,(r+1)*H//3;x0,x1=c*W//4,(c+1)*W//4
    dd=d[y0:y1,x0:x1];bl,_=ndimage.label(dd<=30);
    bordas=set(np.unique(np.concatenate([bl[0],bl[-1],bl[:,0],bl[:,-1]])))-{0}
    fundo=np.isin(bl,list(bordas))
    fg=~fundo;lab,n=ndimage.label(fg);tam=ndimage.sum(fg,lab,range(1,n+1))
    topo=set(np.unique(lab[0]))-{0}
    keep=np.isin(lab,[i+1 for i,t in enumerate(tam) if t>=40 and i+1 not in topo])
    keep=ndimage.binary_fill_holes(keep)&~(fundo&False)|keep
    ys,xs=np.where(keep);Y0,Y1,X0,X1=ys.min(),ys.max()+1,xs.min(),xs.max()+1
    rgba=np.dstack([a[y0:y1,x0:x1],np.where(keep&~fundo,255,0)]).astype('uint8')[Y0:Y1,X0:X1]
    Image.fromarray(rgba,'RGBA').save(f'art/sup/{nm}.png');print(nm,X1-X0,Y1-Y0)
