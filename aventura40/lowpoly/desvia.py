# acha, quadro a quadro, o menor desvio das maos/cabo que tira o martelo de dentro do corpo; suaviza entre quadros -> ajuste_maos.json
# uso: python3 desvia.py [GolpeCima ...]  (sem nome = todos)
import os,sys,json
VELHO=json.load(open('ajuste_maos.json')) if os.path.exists('ajuste_maos.json') else {}
SO=sys.argv[1:]; VELHO={k:v for k,v in VELHO.items() if SO and k not in SO}; json.dump(VELHO,open('ajuste_maos.json','w'))
from cena_lp import *; from mathutils.bvhtree import BVHTree; from scipy.optimize import minimize; from scipy.ndimage import gaussian_filter1d as gf
sc=cena(); P,h=monta(); R,O=blender(P); CO=[n for n in P if n.split('_')[0] in('tronco','saia','cabeca','cabelo','perna','cachecol','cinto','joelheira')]
FA={n:[p.vertices[:] for p in O[n].data.polygons] for n in CO}
cabo=np.array([(0,0,z) for z in np.arange(-.44,.60,.05)]); cb=np.array([(x,y,.68+z) for x in(-.2,0,.2) for y in(-.11,.11) for z in(-.12,.12)])
def corpo(T):
    B=[]
    for n in CO:
        m=P[n]; N=np.zeros((len(m.P),3))
        for i,(p,b) in enumerate(zip(m.P,m.B)):
            for bb,w in b: A,t=T[bb]; N[i]+=w*(A@p+t)
        B.append(BVHTree.FromPolygons([Vector(q) for q in N],FA[n]))
    return B
def pen(B,W,marg):
    e=0
    for w in W:
        for b in B:
            c,nn,_,d=b.find_nearest(Vector(w),.30)
            if c is None: continue
            sd=d if (Vector(w)-c).dot(nn)>=0 else -d
            if sd<marg: e+=(marg-sd)**2
    return e
def resolve(ac,F,ini=None,cola=.10):
    rs=[]; ini=np.zeros((len(F),6)) if ini is None else ini; mx=0
    for i,f in enumerate(F):
        h.aj=np.zeros(6); h.quadro(ac,f); B=corpo(h.T); prev=rs[-1] if rs else ini[i]
        def custo(x):
            h.aj=x; h.quadro(ac,f); A,t=h.T['MART']; W=cabo@A.T+t; C=cb@A.T+t; g=h.peg('l')[0]; sol=(A.T@(g-t))[:2]; return 140*pen(B,W,.036)+60*pen(B,C,.015)+250*np.sum(np.minimum(C[:,2]-.02,0)**2)+30*np.sum(sol**2)+.10*np.sum(x[:3]**2)+.03*np.sum(x[3:]**2)+cola*np.sum((x-ini[i])**2)
        a=ini[i]; r=minimize(custo,a,method='Powell',options=dict(maxfev=170,xtol=.004,ftol=1e-4),bounds=[(-.22,.22)]*3+[(-.7,.7)]*3); rs.append(r.x if r.fun<custo(a) else a)
    return np.array(rs)
OUT={k:np.array(v) for k,v in VELHO.items()}
for ac,n in(('Idle_Loop',61),('Jog_Fwd_Loop',24),('GolpeLado',FIM['GolpeLado']+1),('GolpeCima',FIM['GolpeCima']+1)):
    if ac in OUT: continue
    lp='Loop' in ac; st=6 if n==61 else 1; F=list(range(0,n-(1 if n==61 else 0),st)); x=None
    for k,sg in enumerate((1.4,1.0,.7)): x=resolve(ac,F,x); x=gf(x,sg,axis=0,mode='wrap' if lp else 'nearest')
    x=resolve(ac,F,x,1.2)
    x=gf(x,1.5 if ac=='Jog_Fwd_Loop' else .7,axis=0,mode='wrap' if lp else 'nearest')
    if st>1: g=np.arange(0,n-1)/st; x=np.array([x[int(j)%len(x)]*(1-j%1)+x[(int(j)+1)%len(x)]*(j%1) for j in g])
    OUT[ac]=x; print(ac,'desvio max',np.abs(x).max(0).round(2),flush=True)
i0=OUT['Idle_Loop'][0]
for ac in[g for g in GOLPES if g not in VELHO]:   # comeca e termina na pose de parado
    x=OUT[ac]; n=len(x)
    for i in range(4): w=1-i/4; x[i]=x[i]*(1-w)+i0*w; x[n-1-i]=x[n-1-i]*(1-w)+i0*w
json.dump({k:np.round(v,4).tolist() for k,v in OUT.items()},open('ajuste_maos.json','w'))
