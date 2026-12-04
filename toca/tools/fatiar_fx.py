# Recorta a folha de efeitos (grade 4x3, fundo preto) em art/fx/<nome>.png.
# Efeitos de luz ficam com fundo preto (o jogo soma a luz: blending aditivo); fumaça, peças e óleo ganham transparência.
import numpy as np,os
from PIL import Image
from scipy import ndimage
a=np.asarray(Image.open('ref/fx_folha.png').convert('RGB')).astype(int);H,W=a.shape[:2]
NOMES=['clarao_tiro','clarao_plasma','projetil','faiscas','explosao','fumaca','raio','onda','escudo','pecas','oleo','brilho']
ALFA={'fumaca','pecas','oleo','escudo'};os.makedirs('art/fx',exist_ok=True)
for k,nm in enumerate(NOMES):
    r,c=divmod(k,4);y0,y1=r*H//3,(r+1)*H//3;x0,x1=c*W//4,(c+1)*W//4;q=a[y0:y1,x0:x1];m=q.max(2)>(7 if nm=='oleo' else 22)
    lab,n=ndimage.label(ndimage.binary_dilation(m,iterations=3));tam=ndimage.sum(m,lab,range(1,n+1));
    topo=set(np.unique(lab[0]))|set(np.unique(lab[-1]))-{0};keep=np.isin(lab,[i+1 for i,t in enumerate(tam) if t>=25 and (i+1) not in topo])&m
    ys,xs=np.where(keep);p=4;Y0,Y1,X0,X1=max(0,ys.min()-p),min(q.shape[0],ys.max()+p),max(0,xs.min()-p),min(q.shape[1],xs.max()+p)
    q=q[Y0:Y1,X0:X1];kp=keep[Y0:Y1,X0:X1]
    if nm in ALFA:
        al=np.where(kp,255,0)
        if nm=='escudo':al=np.where(kp,np.clip(q.max(2)*1.6,90,235),0)
        img=Image.fromarray(np.dstack([q,al]).astype('uint8'),'RGBA')
    else:img=Image.fromarray(np.where(kp[...,None],q,0).astype('uint8'),'RGB')
    img.save(f'art/fx/{nm}.png');print(nm,img.size)
