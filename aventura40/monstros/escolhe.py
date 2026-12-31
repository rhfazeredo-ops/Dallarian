"""Escolhe a referência de giro de cada bloco (a posição mais comum) e diz que quadros precisam ser refeitos. Lê /tmp/gi4 (modo GIRA) -> pint/<nome>_g.json e /tmp/refaz.json"""
import json,os,numpy as np
D='/tmp/gi4/'; out={}
def velho(d): o=np.cross(d,(0,0,1.) if abs(d[2])<.9 else (0,1.,0)); return o/np.linalg.norm(o)
def leva(a,X,d):
    c=a@d; v=np.cross(a,d); X=X+np.cross(v,X)+np.cross(v,np.cross(v,X))/(1+c) if c>-.999 else X; X=X-d*(X@d); return X/np.linalg.norm(X)
for f in sorted(os.listdir(D)):
    if f.endswith('.tot') or f.endswith('_i'): continue
    L=[]; src=[]
    for g in(f,f+'_i'):
        if os.path.exists(D+g):
            for n,l in enumerate(open(D+g)): L.append(json.loads(l)); src.append((g,n))
    ps=[]; idx=[]   # poses distintas
    for l in L:
        if not ps or l!=ps[-1]: ps.append(l)
        idx.append(len(ps)-1)
    ks=sorted({k for p in ps for k in p}); B={}
    for k in ks:
        ds=[(i,np.array(p[k])) for i,p in enumerate(ps) if k in p]; o={i:velho(d) for i,d in ds}
        B[k]=[(frozenset(i for i,d in ds if o[i]@leva(a,o[j],d)<.9),a,o[j]) for j,a in ds]
    esc={k:min(B[k],key=lambda t:len(t[0])) for k in ks}
    for _ in range(4):
        for k in ks:
            U=frozenset().union(*[esc[q][0] for q in ks if q!=k]); esc[k]=min(B[k],key=lambda t:(len(t[0]|U),len(t[0])))
    U=frozenset().union(*[esc[k][0] for k in ks]) if ks else frozenset()
    G=json.load(open(f'/tmp/pd4/{f}_g.json')) if os.path.exists(f'/tmp/pd4/{f}_g.json') else {}
    for k in ks: G[k]=[list(esc[k][1]),list(esc[k][2])]
    json.dump(G,open(f'/tmp/ref/{f}_g.json','w'))
    for (g,n),i in zip(src,idx):
        out.setdefault(g,[[],0]); out[g][1]+=1; i in U and out[g][0].append(n)
json.dump(out,open('/tmp/refaz.json','w')); print(' '.join(f'{k}:{len(v[0])}/{v[1]}' for k,v in out.items())); print(sum(len(v[0]) for v in out.values()),sum(v[1] for v in out.values()))
