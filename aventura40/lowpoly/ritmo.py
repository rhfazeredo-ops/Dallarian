from cena_lp import *
P,h=monta()
for ac,n in(('GolpeLado',35),('GolpeCima',35),('Jog_Fwd_Loop',25)):
    X=[]; Y=[]
    for f in range(n): h.quadro(ac,f); A,t=h.T['MART']; X.append(h.tr.T@(A@V(0,0,.68)+t-h.p('spine_03',h.J['spine_03'][0])))
    d=np.linalg.norm(np.diff(X,axis=0),axis=1); print(ac,'martelo em relacao ao peito',d.round(2))
