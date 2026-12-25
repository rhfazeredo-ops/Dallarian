import numpy as np,os
from PIL import Image
H='/home/claude/heroi30/';M='/home/claude/mundo40/';p=138; op=lambda f:np.array(Image.open(f).convert('RGBA'))
for h in open('/tmp/run/lista').read().split():
    h={'pal':'paladino'}.get(h,h)
    for s in('','_hab'):
        n=h+s+'.png'
        if not all(os.path.exists(d+n) for d in(H,M,'/tmp/bk/')): print('FALTA',n,[os.path.exists(d+n) for d in(H,M,'/tmp/bk/')]); continue
        N,A,B=op(H+n),op(M+n),op('/tmp/bk/'+n)
        if not N.shape==A.shape==B.shape: print('TAM',n,N.shape,A.shape,B.shape); continue
        k=0;fora=0
        for y in range(N.shape[0]//p):
            for x in range(N.shape[1]//p):
                c=np.s_[y*p:y*p+p,x*p:x*p+p]; corr=not s and y%2==0 and 4<=x<12; mu=(N[c]!=B[c]).any()
                if corr or mu:
                    if not N[c][...,3].any() and A[c][...,3].any(): print('VAZIA',n,y,x); continue
                    if not s and not corr: fora+=1
                    A[c]=N[c]; k+=1
        Image.fromarray(A).save(M+n); print(n,k,'fora',fora)
