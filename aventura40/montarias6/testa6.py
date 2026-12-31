"""Testes: casco apoiado nao desliza nem fura o chao, juntas para o lado certo, malha unica, ciclo fecha, assento e tamanho."""
import sys,importlib; from base6 import *
B=importlib.import_module((sys.argv[1] if len(sys.argv)>1 else 'cavalo')+'6'); p=B.monta(); F0=list(p.F); ok=True
def diz(n,v,b): global ok; ok&=bool(b); print(('ok   ' if b else 'FALHA'),n,v)
N=96; q=[B.quadro(p,i/N,'corre') for i in range(N)]; V=[a[0] for a in q]
diz('mesma malha em todo quadro',(p.n,len(p.F)),len({v.shape for v in V})==1 and p.F==F0 and all(np.isfinite(v).all() for v in V))
a,b=B.quadro(p,0,'corre')[0],B.quadro(p,1,'corre')[0]; diz('ciclo fecha (maior erro)',float(abs(a-b).max()),abs(a-b).max()<1e-6)
passo=np.array([np.linalg.norm(V[(i+1)%N]-V[i],axis=1).max() for i in range(N)]); diz('maior salto entre 1/96 do ciclo',round(float(passo.max()),3),passo.max()<.12)
for L in('TE','TD','FE','FD'):
    os_=('cascot' if L[0]=='T' else 'cascof')+L[1]; j=p.ossos.index(os_); m=p.M[:,j]>.99; zs=p.V[m][:,2]; sola=np.where(m)[0][zs<.002]; pin=sola[p.V[sola][:,1]<p.V[sola][:,1].min()+.004]; de=[];zz=[];jo=[];fa=[];ap=0
    for i in range(N):
        inf=q[i][2][L]; n2=q[(i+1)%N][2][L]; P=inf['p']; c=lambda a,b,d:(b[0]-a[0])*(d[1]-b[1])-(b[1]-a[1])*(d[0]-b[0]); zz.append(V[i][m][:,2].min())
        if L[0]=='F': jo.append(c(P[1],P[2],P[3])); k2=c(P[0],P[1],P[2])
        else: jo.append(-c(P[1],P[2],P[3])); k2=c(P[0],P[1],P[2])
        jo.append(-k2 if L[0]=='F' else k2); fa.append(inf['falta'] if inf['ap'] else 0)
        if inf['ap'] and n2['ap'] and n2['fase']>inf['fase']: ap+=1; de.append(np.abs((V[(i+1)%N][pin]-V[i][pin])[:,1]-B.VEL/N).max())
    s=np.sign(jo); diz(L+' deslize do casco no apoio (px do jogo)',round(max(de)*67,3),max(de)*67<.25); diz(L+' casco fura o chao',round(min(zz),4),min(zz)>-.006); diz(L+' juntas para o lado certo',(min(np.array(jo)*s[0]),),(s==s[0]).all()); diz(L+' perna alcanca o chao (falta)',round(max(fa),4),max(fa)<.012)
sel=[i for i in range(p.n) if p.M[i,p.ossos.index('peito')]>.999 and p.C]; 
for mo,fs in(('corre',[(i+.25)/8 for i in range(8)]),('para',(0,.25,.75))):
    e=[]
    for f in fs: M=B.pose(f,mo)[0]['peito']; e.append(abs((M@np.array([0,B.YS,B.SELA,1]))[2]-B.SELA-B.altura(f,mo)))
    diz('assento segue o cavaleiro ('+mo+')',float(max(e)),max(e)<1e-9)
if getattr(p,'pan',None):   # pano longo: algum vertice do corpo ou da pata passa para fora do tecido?
    from scipy.interpolate import LinearNDInterpolator as LI
    pior=0.;fu=0;tot=0
    for k in B.lista():
        W=B.quadro(p,*k)[0]; b=W[:len(p.V0)]
        for d in p.pan: g=W[d['a']:d['b']]; h=b[b[:,0]*d['s']>0]; x=LI(g[:,1:3],np.abs(g[:,0]))(h[:,1:3]); m=np.isfinite(x); e=np.abs(h[m,0])-x[m]; tot+=m.sum(); fu+=(e>.004).sum(); pior=max(pior,e.max(initial=0))
    diz('pano furado pelo corpo (vertices, pior em unidades)',(int(fu),int(tot),round(float(pior),4)),fu/max(tot,1)<.01)
R=np.vstack([B.quadro(p,*k)[0] for k in B.lista()]); print('caixa total x,y,z',R.min(0).round(3),R.max(0).round(3)); print('triangulos',sum(len(f)-2 for f in p.F),'classes',len(set(p.C)),'TUDO OK' if ok else 'TEM FALHA')
