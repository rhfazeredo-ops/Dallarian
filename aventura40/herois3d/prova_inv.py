"""provas das invocacoes (cervo, planta, elemental). f = numero do quadro."""
import fera
def nq(po): return {k:v for k,v in fera.abre(fera.AQ+po+'.p3')[0]['c'].items()}
def vistas(po,sks,cl,f,k,ay,out,w=380,el=40): fera.folha(sks,po,[[dict(sp=s,cl=cl,f=f,g=g,k=k,ay=ay,el=el) for g in(0,45,90,180)] for s in sks],out,w)
def filme(po,linhas,k,ay,out,n=8,w=300,el=40):
    """linhas=[(skin,clipe,giro[,el])]"""
    c=nq(po); q=lambda cl,i:i*c[cl][1]/n if c[cl][3] else i*(c[cl][1]-1)/(n-1); fera.folha(sorted({l[0] for l in linhas}),po,[[dict(sp=l[0],cl=l[1],f=q(l[1],i),g=l[2],k=k,ay=ay,el=l[3] if len(l)>3 else el) for i in range(n)] for l in linhas],out,w)
def chao(po,sk):
    """menor z da malha em cada quadro (cm): negativo = entrou na terra"""
    import numpy as np
    h,D=fera.abre(fera.AQ+po+'.p3'); m,d=fera.abre(fera.AQ+sk+'.h3'); n=m['v']; V=np.frombuffer(d,'<i2')[:n*3].reshape(n,3)/8000.; o=(n*6+3)&~3; B=np.frombuffer(d,np.uint8)[o:o+4*n].reshape(n,4); W=np.frombuffer(d,np.uint8)[o+4*n:o+8*n].reshape(n,4)/255.; nb=len(h['o']); N=sum(v[1] for v in h['c'].values()); P=np.frombuffer(D,'<i2')[:N*nb*7].reshape(N,nb,7).astype(float); B=np.array([h['o'].index(x) for x in m['o']])[B]; R={}
    for c,(a,k,_,_) in h['c'].items():
        r=[]
        for i in range(a,a+k):
            q=P[i,:,:4]/np.linalg.norm(P[i,:,:4],axis=1,keepdims=True); t=P[i,:,4:]/8000; x,y,z,w=q.T; L=np.stack([2*(x*z-y*w),2*(y*z+x*w),1-2*(x*x+y*y)],1); Z=(W*((L[B]*V[:,None]).sum(2)+t[B][:,:,2])).sum(1); r.append(round(100*Z.min(),1))
        R[c]=r; print(c,r)
    return R
