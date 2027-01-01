"""pano furado? quantos vertices do corpo passam para fora do saiote, por quadro"""
import sys,importlib; from quad6 import *; from scipy.interpolate import LinearNDInterpolator as LI
B=importlib.import_module(sys.argv[1]+'6'); p=B.monta(); tot=0
for k in B.lista():
    W=B.quadro(p,*k)[0]; o=[]
    for d in p.panos: g=W[d['a']:d['b']]; h=W[:p.nm]; h=h[h[:,0]*d['s']>0]; x=LI(g[:,1:3],np.abs(g[:,0]))(h[:,1:3]); m=np.isfinite(x); e=np.abs(h[m,0])-x[m]; o.append((int((e>.002).sum()),round(float(e.max(initial=0)),3)))
    print(k,o)
