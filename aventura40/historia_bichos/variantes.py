from pix import *
import numpy as np
from PIL import Image
def troca(de,para,mp):
    a=np.array(Image.open(de+'.png')); o=a.copy()
    for x,y in mp:
        A,B=np.rint(rampa(x)).astype(int),np.rint(rampa(y)).astype(int)
        for u,v in zip(A,B): m=(np.abs(a[...,:3].astype(int)-u).max(-1)<=1)&(a[...,3]>0); o[m,:3]=v
    Image.fromarray(o).save(para+'.png'); print(para,int((o!=a).any(-1).sum()))
troca('rosalva','v1',[((70,120,84),(150,92,150)),((196,84,48),(92,62,46))])
troca('zeca','v2',[((178,70,62),(92,120,150)),((240,226,196),(150,112,74)),((58,42,44),(150,96,52))])
troca('rosalva','v3',[((70,120,84),(196,130,66)),((196,84,48),(236,200,110))])
