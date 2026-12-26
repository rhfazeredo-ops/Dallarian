# quadros cortados na borda da célula (python3 corte18.py nomes)
import sys,numpy as np; from PIL import Image
for n in sys.argv[1:]:
    for s,P in(('',138),('_hab',160),('_sela',138)):
        try: a=np.asarray(Image.open(n+s+'.png').convert('RGBA'))[...,3]>40
        except Exception: continue
        r=[]
        for y in range(0,a.shape[0],P):
            for x in range(0,a.shape[1],P):
                c=a[y:y+P,x:x+P]; k=int(c[0].sum()+c[-1].sum()+c[:,0].sum()+c[:,-1].sum())
                if k: r.append((y//P,x//P,k))
        print(n+s,len(r),r[:6])
