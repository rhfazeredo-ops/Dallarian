"""Onde é estrada em cada mapa (pela cor do chão nas saídas) e o que está em cima dela. python3 estrada.py <mapa> [...] escreve estr/<mapa>.png (célula de 8 px)"""
import json,sys,os,numpy as np
from PIL import Image
from scipy import ndimage as nd
def chao(n):
    j=json.load(open(n+'.json')); 
    if os.path.exists('big/'+n+'_fundo.png'): return j,np.array(Image.open('big/'+n+'_fundo.png').convert('RGB'))
    return j,np.array(Image.open(n+'_fundo.png').convert('RGB'))
def estrada(n):
    j,F=chao(n); H,W=F.shape[:2]; k=(F[...,0].astype(np.int32)>>3<<10)|(F[...,1].astype(np.int32)>>3<<5)|(F[...,2]>>3); T=np.bincount(k.ravel(),minlength=32768)/k.size; S=np.zeros(32768); m=0
    for x,y,*_ in j['entradas'].values():
        x,y=int(min(max(x,45),W-45)),int(min(max(y,45),H-45)); q=k[y-30:y+30,x-30:x+30]; S+=np.bincount(q.ravel(),minlength=32768)/3600; m+=1
    S/=max(1,m); LR=np.log((S+1e-4)/(T+1e-4)); v=LR[k]; v=nd.uniform_filter(v.astype(np.float32),25)[4::8,4::8]; M=v>.35
    M=nd.binary_opening(M,iterations=2); M=nd.binary_closing(M,iterations=9); L,c=nd.label(M); T_=np.bincount(L.ravel()); keep=T_>500; keep[0]=False; return j,F,keep[L]
if __name__=='__main__':
    os.makedirs('estr',exist_ok=True)
    for n in sys.argv[1:]:
        j,F,M=estrada(n); Image.fromarray((M*255).astype(np.uint8)).save(f'estr/{n}.png'); print(n,round(M.mean(),3))
