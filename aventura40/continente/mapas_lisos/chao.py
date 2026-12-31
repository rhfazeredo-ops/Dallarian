"""Chão de um mapa: n3_<m>_d.png (distâncias: R estrada/terra, G água, B laje) e n3_<m>_c.webp (cores em 4 quadros: base, estrada, água, laje)."""
import pickle,sys,json,numpy as np; from PIL import Image; from scipy import ndimage as N
SE=.6427876
def chao(m,D='/home/claude/mundo40/'):
    d=pickle.load(open(f'{D}n3/bruto/{m}.pkl','rb')); C,K,Zc,w,h=d['chao']; W,H,CY=d['IW'],d['IH'],d['CY']; ny,nx=K.shape[0]-1,K.shape[1]-1
    sx,sy=w/nx*54,h/ny*54*SE   # px do mapa por casa da grade
    def gx(px): return ((px-W/2)/54/w+.5)*nx
    def gy(py): return ((H/2-py)/54/SE/h+.5)*ny

    if m in('porto','cidade','campos','ribeira'): r_,g_,b_=[N.gaussian_filter(C[...,k],2) for k in range(3)]; K=np.where((K==6)&(g_>r_*1.04)&(g_>b_*1.12),1,K); K=np.where((K==6)&(r_-b_>46)&((r_>g_*1.12)|(r_>195)&(m=='porto')),4,K); K=np.where(K==6,4,K) if m=='campos' else K   # grama pintada à mão veio como piso
    else:   # no mapa de receita não há calçada: o que sobrou é o próprio chão (se for muito) ou areia de margem; terra amarelada é estrada
        if m=='caldeira': K=np.where((K==6)&(N.gaussian_filter(C[...,0]-C[...,2],2)>40),4,K)
        K=np.where(K==6,({'caldeira':3,'garganta':3}.get(m,2 if (K==2).sum()>(K==3).sum() else 3)) if (K==6).sum()>.25*K.size else 4,K)
    K0=K; K=K.copy(); K[Zc<-.27]=5
    def dist(M):
        if not M.any(): return np.full(M.shape,-999.,np.float32)
        s=N.gaussian_filter(M.astype(np.float32),1.1); M=s>.5
        if not M.any(): return np.full(M.shape,-999.,np.float32)
        return N.gaussian_filter((N.distance_transform_edt(M,sampling=(sy,sx))-N.distance_transform_edt(~M,sampling=(sy,sx))).astype(np.float32),1.2)
    P=6; X=gx(np.arange(W//P)*P+P/2); Y=gy(np.arange(H//P)*P+P/2); YY,XX=np.meshgrid(Y,X,indexing='ij'); am=lambda A:N.map_coordinates(A,[YY,XX],order=1,mode='nearest')
    G=[(K==4)|(K==7),K==5,K==6]; out=[np.clip(128+am(dist(g))*.7,0,255) for g in G]
    Image.fromarray(np.dstack(out).round().astype(np.uint8)).save(f'{D}n3_{m}_d.png',optimize=True)
    Q=16; X=gx(np.arange(-(-W//Q))*Q+Q/2); Y=gy(np.arange(-(-H//Q))*Q+Q/2); YY,XX=np.meshgrid(Y,X,indexing='ij'); q=[]
    for g,sg in((np.isin(K,(1,2,3)),5),((K==4)|(K==7),3),(K0==5 if (K0==5).any() else K==5,8),(K==6,4)):
        if not g.any(): q.append(np.zeros((*XX.shape,3))+128); continue
        a=N.gaussian_filter(g.astype(np.float32),sg)+1e-5; B=np.stack([N.gaussian_filter(C[...,k]*g,sg)/a for k in range(3)],-1); f=a>.04; iy,ix=N.distance_transform_edt(~f,return_distances=False,return_indices=True); B=B[iy,ix]; q.append(np.stack([am2(B[...,k],YY,XX) for k in range(3)],-1))
    Image.fromarray(np.vstack([np.hstack(q[:2]),np.hstack(q[2:])]).clip(0,255).astype(np.uint8)).save(f'{D}n3_{m}_c.webp',quality=92,method=6)
    bc=3 if m in('caldeira','garganta') else int(np.bincount(K[np.isin(K,(1,2,3))]).argmax()) if np.isin(K,(1,2,3)).any() else 1; return dict(w=W,h=H,base=bc,agua=bool(G[1].any()),laje=bool(G[2].any()),q=[q[0].shape[1],q[0].shape[0]])
am2=lambda A,YY,XX:N.map_coordinates(A,[YY,XX],order=1,mode='nearest')
if __name__=='__main__':
    for m in sys.argv[1:]: print(m,chao(m))
