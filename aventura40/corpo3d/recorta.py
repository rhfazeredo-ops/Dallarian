# separa as 8 vistas de cada folha: mascara + caixa
import numpy as np, json
from PIL import Image, ImageDraw
from scipy import ndimage as nd
J={}
import sys
for r in(sys.argv[1:] or('humano','elfo','orc')):
    a=np.array(Image.open(f'ref/{r}.png').convert('RGB')).astype(int); print(r,a.shape)
    bg=nd.median_filter(a[::8,::8],size=(1,1,1)); cinza=a.mean(2); sat=a.max(2)-a.min(2)
    fundo=(sat<10)&(cinza>192); m=~fundo; m=nd.binary_opening(m,iterations=1); m=nd.binary_closing(m,iterations=2); m=nd.binary_fill_holes(m)
    lb,n=nd.label(m); ob=nd.find_objects(lb); L=[]
    for i,s in enumerate(ob):
        ar=(lb[s]==i+1).sum()
        if ar>8000: L.append((s[0].start,s[0].stop,s[1].start,s[1].stop,i+1))
    L.sort(key=lambda t:(t[0]>a.shape[0]*.4,t[2])); print(len(L),[t[:4] for t in L])
    for (y0,y1,x0,x1,i),k in zip(L,[f'{g}_{v}' for g in('mf' if len(L)==8 else 'm') for v in('frente','esq','costas','dir')]):
        M=lb==i; o=np.dstack([a,M*255]).astype(np.uint8)[y0:y1,x0:x1]; Image.fromarray(o).save(f'ref/{r}_{k}.png'); J[f'{r}_{k}']=[x0,y0,x1,y1]
