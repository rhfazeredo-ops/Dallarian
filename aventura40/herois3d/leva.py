"""Exporta para o jogo. malha -> <nome>.h3 ; poses -> <nome>.p3"""
import json,struct,numpy as np
def quat(R):
    m=R; t=np.trace(m)
    if t>0: s=np.sqrt(t+1)*2; q=[(m[2,1]-m[1,2])/s,(m[0,2]-m[2,0])/s,(m[1,0]-m[0,1])/s,.25*s]
    else:
        i=int(np.argmax(np.diag(m))); j,k=(i+1)%3,(i+2)%3; s=np.sqrt(max(1+m[i,i]-m[j,j]-m[k,k],1e-12))*2; q=[0,0,0,0]; q[i]=.25*s; q[j]=(m[j,i]+m[i,j])/s; q[k]=(m[k,i]+m[i,k])/s; q[3]=(m[k,j]-m[j,k])/s
    q=np.array(q); return q/np.linalg.norm(q)
def bloco(h,*bs):
    j=json.dumps(h,separators=(',',':')).encode(); j+=b' '*(-len(j)%4); o=struct.pack('<4sI',b'HER3',len(j))+j
    for b in bs: o+=b+b'\0'*(-len(b)%4)
    return o
def malha(g,cores,ossos,arq,brilho={},metal={}):
    """cores classe->(r,g,b); brilho classe->0..1 (acende); metal classe->0..1"""
    V=g.V; M=g.M; nb=len(ossos); ix=[ossos.index(k) for k in g.ossos]; o=np.argsort(-M,1)[:,:4]; w=np.take_along_axis(M,o,1); w/=w.sum(1,keepdims=True); W=np.round(w*255).astype(int); W[:,0]+=255-W.sum(1); B=np.array(ix)[o]; B[W==0]=0
    T=[]; C=[]
    for f,c,t in zip(g.F,g.C,g.T):
        r=np.clip(np.array(cores[c],float)*t,0,255) if not brilho.get(c) else np.array(cores[c],float); e=int(round(metal.get(c,0)*100)) or (128+int(brilho.get(c,0)*100) if brilho.get(c) else 0)
        for i in range(1,len(f)-1): T.append((f[0],f[i],f[i+1])); C.append((*r.round().astype(int),e))
    T=np.array(T,np.uint16); C=np.array(C,np.uint8); assert len(V)<65536; assert np.abs(V).max()<4,np.abs(V).max()
    b=bloco(dict(v=len(V),t=len(T),o=ossos),np.round(V*8000).astype('<i2').tobytes(),B.astype(np.uint8).tobytes(),W.astype(np.uint8).tobytes(),T.astype('<u2').tobytes(),C.tobytes()); open(arq,'wb').write(b); return len(V),len(T),len(b)
def poses(clipes,ossos,arq,info={}):
    """clipes nome->(lista de dict osso->4x4, fps, laco)"""
    h={}; D=[]; n=0
    for k,(L,fps,la) in clipes.items():
        h[k]=[n,len(L),fps,int(la)]; n+=len(L); ant=None
        for m in L:
            l=[]
            for i,b in enumerate(ossos):
                q=quat(m[b][:3,:3]); q=-q if ant is not None and q@ant[i]<0 else q; l.append(q); D.append(np.r_[np.round(q*32000),np.round(m[b][:3,3]*8000)])
            ant=l
    D=np.array(D); assert np.abs(D).max()<32767,np.abs(D).max(); b=bloco(dict(o=ossos,c=h,**info),D.astype('<i2').tobytes()); open(arq,'wb').write(b); return n,len(b)
