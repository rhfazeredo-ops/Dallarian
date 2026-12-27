"""O que atrapalha a estrada: python3 verestr.py <mapa>... (precisa de estr/<mapa>.npy ou .png)"""
import json,sys,os,numpy as np
from PIL import Image
from scipy import ndimage as nd
def rua(n,lim=1.0):
    if os.path.exists(f'estr/{n}.npy'): return np.load(f'estr/{n}.npy')<lim
    return np.array(Image.open(f'estr/{n}.png'))>127
def ver(n,O=''):
    j=json.load(open(O+n+'.json')); A=np.array(list(j['mask'])).reshape(-1,j['gw'])=='1'; R=rua(n); h,w=min(A.shape[0],R.shape[0]),min(A.shape[1],R.shape[1]); B=~A[:h,:w]&R[:h,:w]; L,c=nd.label(B); o=[]
    for i,s in enumerate(nd.find_objects(L)):
        k=int((L[s]==i+1).sum()); y0,y1,x0,x1=s[0].start*8,s[0].stop*8,s[1].start*8,s[1].stop*8
        if k<3: continue
        P=[p for p in j['pecas'] if p[2]<x1 and p[2]+p[4]>x0 and y0-30<p[6]<y1+34 and p[3]<y1]; o.append((k,x0,y0,x1,y1,sorted({(p[7] if len(p)>7 else '?') for p in P})))
    return j,o
if __name__=='__main__':
    for n in sys.argv[1:]:
        for q in ver(n)[1]: print(n,q)
