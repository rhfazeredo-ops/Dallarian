"""solta.py [skins]: procura pecas presas ao osso errado (longe da junta dele no descanso)"""
import sys,os,json,struct,importlib,numpy as np
import scipy.sparse as sp; from scipy.sparse.csgraph import connected_components as cc
M='modelos/'; 
DE=dict(thr='thrakar',pal='dallarian',kaz='kazhra',lun='lunara',ela='elarion',lya='lyandra',vae='vaelor',ign='ignara',syl='sylveth',fen='fenric',bru='murgash')
def hd(f): b=open(f,'rb').read(); n=struct.unpack('<I',b[4:8])[0]; return b,json.loads(b[8:8+n]),8+n
LIM=dict(pelvis=.42,head=.55,hand_l=.35,hand_r=.35,foot_l=.4,foot_r=.4,neck_01=.4,lowerarm_l=.45,lowerarm_r=.45,upperarm_l=.5,upperarm_r=.5,calf_l=.6,calf_r=.6,thigh_l=.62,thigh_r=.62)
for k in sys.argv[1:] or sorted(f[:-3] for f in os.listdir(M) if f.endswith('.h3')):
    h=DE['aur' if 0 else k[:3]] if k[:2]!='au' else 'aurelia'
    if not os.path.exists(M+h+'.p3'): print(k,'SEM POSES'); continue
    J=hd(M+h+'.p3')[1]['j']; b,q,o=hd(M+k+'.h3')
    def L(t,n):
        global o
        s=np.dtype(t).itemsize; a=np.frombuffer(b[o:o+n*s],t); o+=(n*s+3)&~3; return a
    V=L('<i2',q['v']*3).reshape(-1,3)/8000; B=L('u1',q['v']*4).reshape(-1,4); W=L('u1',q['v']*4).reshape(-1,4); T=L('<u2',q['t']*3).reshape(-1,3)
    ky=np.unique((V*2000).round().astype(int),axis=0,return_inverse=True)[1].ravel(); t=ky[T]; m=ky.max()+1
    c=cc(sp.coo_matrix((np.ones(len(t)*2),(np.r_[t[:,0],t[:,1]],np.r_[t[:,1],t[:,2]])),(m,m)),False)[1][ky]
    R=[]
    for i in np.unique(c):
        r=c==i; u=q['o'][B[r][0][W[r][0].argmax()]]
        if u in LIM and u in J:
            d=np.abs(V[r].mean(0)-J[u]); d[2]*=(.6 if u=='pelvis' else 1)
            if np.linalg.norm(d)>LIM[u]: R.append((u,V[r].mean(0).round(2).tolist(),int(r.sum())))
    print(k,q['t'],R[:6] if R else '')
