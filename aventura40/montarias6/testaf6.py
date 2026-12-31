"""Testes dos felinos: FEL=<chave> python3 testaf6.py"""
from felino6 import *; import felino6 as B
p=B.monta(); ok=True; F0=list(p.F)
def diz(n,v,b): global ok; ok&=bool(b); print(('ok   ' if b else 'FALHA'),n,v)
print('==',CHAVE); N=96; q=[B.quadro(p,i/N,'corre') for i in range(N)]; V=[a[0][:p.nb] for a in q]
diz('mesma malha',(p.nb,len(p.F)),p.F==F0 and all(np.isfinite(v).all() for v in V)); a,b=B.quadro(p,0,'corre')[0],B.quadro(p,1,'corre')[0]; diz('ciclo fecha',float(abs(a-b).max()),abs(a-b).max()<1e-6)
passo=np.array([np.linalg.norm(V[(i+1)%N]-V[i],axis=1).max() for i in range(N)]); diz('maior salto em 1/96 do ciclo',round(float(passo.max()),3),passo.max()<.12)
for L in('TE','TD','FE','FD'):
    n='t' if L[0]=='T' else 'f'; j=p.ossos.index('dedo'+n+L[1]); m=p.M[:p.nb,j]>.99; m2=p.M[:p.nb,p.ossos.index('pata'+n+L[1])]>.5; de=[];zz=[];jo=[];fa=[]; fv=[]
    for i in range(N):
        inf=q[i][2][L]; n2=q[(i+1)%N][2][L]; P=inf['p']; c=lambda a,b,d:(b[0]-a[0])*(d[1]-b[1])-(b[1]-a[1])*(d[0]-b[0]); zz.append(min(V[i][m][:,2].min(),V[i][m2][:,2].min())); jo.append((c(*P[:3])*(1 if n=='t' else -1),c(*P[1:4])*(-1 if n=='t' else 1))); fa.append(inf['falta'])
        if inf['ap'] and n2['ap'] and n2['fase']>inf['fase']: de.append(np.abs((V[(i+1)%N][m]-V[i][m])-A(0,B.VEL/N,0)).max())
    jo=np.array(jo); s=np.sign(jo[0]); diz(L+' deslize no apoio (px)',round(max(de)*67,3),max(de)*67<.25); diz(L+' fura o chao',round(min(zz),4),min(zz)>-.006); diz(L+' juntas para o lado certo',jo.min(0).round(5),(np.sign(jo)==s).all()); diz(L+' perna alcanca (falta)',round(max(fa),4),max(fa)<.012)
ap=[sum(q[i][2][L]['ap'] for L in('TE','TD','FE','FD')) for i in range(N)]; sus=sum(1 for i in range(N) if ap[i]==0 and ap[i-1]>0); diz('suspensoes no ciclo',sus,sus==2); ing=lambda i:(q[i][2]['TE']['p'][3][0],q[i][2]['FE']['p'][3][0]); k=int(.55*N); diz('recolhido: traseira passa a frente da dianteira',np.round(ing(k),3),ing(k)[0]<ing(k)[1])
cb=[(M@np.r_[0,HC,1])[1:3] for M in(q[i][1]['cabeca'] for i in range(N))]; cb=np.array(cb); print('     cabeca oscila y,z',np.ptp(cb,0).round(3),' anca',np.ptp(np.array([yz(q[i][1]['garupa'],TR['qua']) for i in range(N)]),0).round(3))
for mo,fs in(('corre',[(i+.25)/8 for i in range(8)]),('para',(0,.25,.75))):
    e=max(abs((B.pose(f,mo)[0]['peito']@np.array([0,B.YS,B.SELA,1]))[2]-B.SELA-B.altura(f,mo)) for f in fs); diz('assento segue o cavaleiro ('+mo+')',float(e),e<1e-9)
R=np.vstack([B.quadro(p,*k)[0] for k in B.lista()]); print('caixa',R.min(0).round(3),R.max(0).round(3)); diz('classes ate 24',len(set(p.C)),len(set(p.C))<=24); print('triangulos do modelo',sum(len(f)-2 for f in p.base[1]),'| com o recorte das cores',sum(len(f)-2 for f in p.F),'TUDO OK' if ok else 'TEM FALHA')
