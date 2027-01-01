"""python3 testa.py <heroi> : confere malhas e clipes. Tem de dar TUDO OK."""
import sys,json,struct,importlib,re,os,numpy as np
M='/home/claude/her6/modelos/'; h=sys.argv[1]; R=[]
def abre(f): b=open(f,'rb').read(); n=struct.unpack('<I',b[4:8])[0]; return json.loads(b[8:8+n]),b[8+n:]
JS=dict(thrakar='thrakar',dallarian='habil',kazhra='kazhra',lunara='lunara',elarion='elarion',lyandra='lyandra',vaelor='vaelor',aurelia='aurelia',ignara='ignara',sylveth='gelo',fenric='feral',murgash='bruxo')[h]
s=open('/home/claude/mundo40/'+JS+'.js').read(); m=re.search(r'ANH=(\{2:.*?\]\})',s); ANH={}
if m: 
    for k,c,t,d,e in re.findall(r'(\d):\[(\d+),\[([^\]]*)\],([\d.]+),([\d.]+)\]',m[1]): ANH[int(k)]=(float(d),float(e))
j,D=abre(M+h+'.p3'); C=j['c']; O=j['o']; nb=len(O); N=sum(v[1] for v in C.values()); A=np.frombuffer(D,'<i2')[:N*nb*7].reshape(N,nb,7).astype(float); T=A[...,4:]/8000; Q=A[...,:4]/32000
for c in 'parado correr g1 g2 h2 h3 h4 h5 h6 rola cai sela senta'.split(): 
    if c not in C: R.append('falta clipe '+c)
for k,(d,e) in ANH.items():
    c=C.get(f'h{k}'); 
    if c and not c[3] and abs((c[1]-1)/c[2]-d)>.05 and d<5: R.append(f'h{k}: dura {(c[1]-1)/c[2]:.2f} e o jogo usa {d}')
rot=lambda q,p:(lambda u,w:p+2*np.cross(u,np.cross(u,p)+w*p))(q[:3]/np.linalg.norm(q),q[3]/np.linalg.norm(q))
from corpo import *
md=importlib.import_module(h); J=juntas(md.RACA); ix=O.index
def pt(f,b,p): return rot(Q[f,ix(b)],np.asarray(p,float))+T[f,ix(b)]
for c,(a,n,fps,la) in C.items():
    P=np.array([[pt(a+i,b,J[b] if b in J else (0,0,0)) for b in('pelvis','head','hand_l','hand_r','ball_l','ball_r')] for i in range(n)])
    if la: d=np.abs(P[0]-P[-1]).max(); lim=np.abs(np.diff(P,axis=0)).max()*1.6+.02; d>lim and R.append(f'{c}: o ciclo nao fecha ({d:.3f} > {lim:.3f})')
    s_=np.abs(np.diff(P,axis=0)).max(); s_*fps>32 and R.append(f'{c}: salto de {s_*fps:.1f} m/s')
    if c not in('cai','rola','h3','sela','senta'):
        z=min(P[:,4:,2].min(),9); z<-.045 and R.append(f'{c}: pe {z:.3f} abaixo do chao')
    if c not in('cai','rola'): np.abs(P[:,0,:2]).max()>.45 and R.append(f'{c}: o quadril sai {np.abs(P[:,0,:2]).max():.2f} m do lugar')
inv=[k for k in md.SKINS if not os.path.exists(M+k+'.h3')]; inv and R.append('sem malha: '+' '.join(inv))
for k in md.SKINS:
    if k in inv: continue
    q,_=abre(M+k+'.h3'); q['t']>26000 and R.append(f"{k}: {q['t']} triangulos (max 26000)"); f=[b for b in q['o'] if b not in O]; f and R.append(f'{k}: osso sem pose {f}'); print(k,q['v'],'v',q['t'],'t')
print('TUDO OK' if not R else 'FALHAS:\n '+'\n '.join(R))
