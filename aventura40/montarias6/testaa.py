"""Testes dos alados, aves, aranhas e vassouras: <ENV> python3 testaa.py modulo"""
import sys,importlib; from bichoa6 import *
B=importlib.import_module(sys.argv[1]+'6'); G=B.G; p=B.monta(); ok=True; F0=list(p.F); nb=getattr(p,'nb',p.n); K0=getattr(B,'K0',1.2); PXU=K0*54
def diz(n,v,b): global ok; ok&=bool(b); print(('ok   ' if b else 'FALHA'),n,v)
MO=B.lista()[0][1]; N=72; VEL=getattr(B,'VEL',1.64); print('==',B.CHAVE,MO); q=[B.quadro(p,i/N,MO) for i in range(N)]; V=[a[0][:nb] for a in q]
diz('mesma malha',(nb,len(p.F)),p.F==F0 and all(np.isfinite(v).all() for v in V)); a,b=B.quadro(p,0,MO)[0],B.quadro(p,1,MO)[0]; diz('ciclo fecha',float(abs(a-b).max()),abs(a-b).max()<1e-6)
pa=np.array([np.linalg.norm(V[(i+1)%N]-V[i],axis=1).max() for i in range(N)]); diz('maior salto em 1/72 do ciclo',round(float(pa.max()),3),pa.max()<(.30 if MO=='voa' else .16)); print('     ritmo: maior/mediana',round(float(pa.max()/np.median(pa)),2))
for L in q[0][2]:
    if MO!='corre' or 'v' not in getattr(B,'PES',{}).get(L,{'v':1}): continue
    m=B.ponta(p,L) if hasattr(B,'ponta') else None; de=[];zz=[];jo=[];fa=[]
    for i in range(N):
        inf=q[i][2][L]; n2=q[(i+1)%N][2][L]; zz.append(V[i][m[1]][:,2].min()); fa.append(inf['falta']); jo.append(B.junta(inf,L))
        if inf['ap'] and n2['ap'] and n2['fase']>inf['fase']: de.append(np.abs(V[(i+1)%N][m[0]]-V[i][m[0]]-A(0,VEL/N,0)).max())
    jo=np.array(jo); diz(L+' deslize no apoio (px)',round(max(de)*PXU,3),max(de)*PXU<.25); diz(L+' fura o chao',round(min(zz),4),min(zz)>-.006); diz(L+' juntas para o lado certo',jo.min(0).round(4),(jo>0).all()); diz(L+' perna alcanca (falta)',round(max(fa),4),max(fa)<.012)
e=max(abs((B.quadro(p,f,m)[1]['peito']@np.array([0,B.YS,B.SELA,1]))[2]-B.SELA-B.altura(f,m)) for f,m in B.lista()); diz('assento segue o cavaleiro',float(e),e<1e-9)
R=np.vstack([B.quadro(p,*k)[0] for k in B.lista()]); PX,Z0=B.FOTO; R*=K0; h=PX/108; r=np.hypot(R[:,0],R[:,1]); c,s_=math.cos(rad(40)),math.sin(rad(40)); cima=bai=la=0
for d in range(8): a=rad(45*d); X=R[:,0]*math.cos(a)-R[:,1]*math.sin(a); Y=R[:,0]*math.sin(a)+R[:,1]*math.cos(a); v=(R[:,2]-Z0)*c+Y*s_; cima=max(cima,v.max()); bai=min(bai,v.min()); la=max(la,abs(X).max())
diz('cabe na foto (lado, cima, baixo) de %.2f'%h,(round(float(la),2),round(float(cima),2),round(float(bai),2)),max(la,cima,-bai)<h-.02)
diz('classes ate 24',len(set(p.C)),len(set(p.C))<=24 and set(p.C)<=set(B.CORES)); print('sela px',round((B.SELA-.02)*K0*54*math.cos(rad(40))-23,1),'triangulos',sum(len(f)-2 for f in getattr(p,'base',(0,p.F))[1]),'TUDO OK' if ok else 'TEM FALHA')
