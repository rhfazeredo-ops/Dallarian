"""fera.py: leva QUALQUER bicho/objeto (esqueleto proprio) para o her3.js.
 malha(nome,g,cores,brilho,metal)  g tem V (n,3) metros, F (faces), C (classe por face), T (tom por face), M (n,nossos) pesos, ossos (lista)
 poses(nome,J,PAI,clipes)          J osso->junta no descanso; PAI osso->pai (raiz: None); clipes nome->([quadros: dict osso->4x4 (matriz de pele: leva o ponto do descanso ao posado)],fps,laco)
 testa(nome,skins)                 confere arquivos, clipes e folgas
 folha(skins,nome,celulas,saida)   prova: celulas=[[dict(sp=,cl=,f=,g=graus,k=px por metro,ay=.64)]]"""
import os,json,struct,sys,numpy as np
import leva,ve
AQ=os.path.dirname(os.path.abspath(__file__))+'/modelos/'
def malha(nome,g,cores,brilho={},metal={}):
    g.M=np.asarray(g.M,float); r=leva.malha(g,cores,list(g.ossos),AQ+nome+'.h3',brilho,metal); print(nome,'v,t,bytes',r); return r
def poses(nome,J,PAI,clipes):
    o=list(J); ordem=[]
    def poe(b):
        if b in ordem: return
        if PAI.get(b): poe(PAI[b])
        ordem.append(b)
    for b in o: poe(b)
    assert len(o)<=60,'maximo 60 ossos'
    r=leva.poses(clipes,o,AQ+nome+'.p3',dict(j={b:[round(float(x),4) for x in J[b]] for b in o},pa=[[o.index(b),o.index(PAI[b]) if PAI.get(b) else -1] for b in ordem])); print(nome,'quadros,bytes',r); return r
def abre(f): b=open(f,'rb').read(); n=struct.unpack('<I',b[4:8])[0]; return json.loads(b[8:8+n]),b[8+n:]
def testa(nome,skins,clipes=()):
    R=[]; h,D=abre(AQ+nome+'.p3'); nb=len(h['o']); N=sum(v[1] for v in h['c'].values()); A=np.frombuffer(D,'<i2')[:N*nb*7].reshape(N,nb,7)/8000.; 
    for c in clipes:
        if c not in h['c']: R.append('falta clipe '+c)
    for c,(a,n,fps,la) in h['c'].items():
        if la and n>2 and np.abs(A[a,:,4:]-A[a+n-1,:,4:]).max()>np.abs(np.diff(A[a:a+n,:,4:],axis=0)).max()*1.8+.02: R.append(c+': ciclo nao fecha')
    for k in skins:
        q,_=abre(AQ+k+'.h3'); q['t']>26000 and R.append(f"{k}: {q['t']} triangulos"); f=[b for b in q['o'] if b not in h['o']]; f and R.append(f'{k}: osso sem pose {f}')
    print('TUDO OK' if not R else 'FALHAS:\n '+'\n '.join(R))
def folha(skins,nome,cel,saida,w=300): ve.folha({k:AQ+k+'.h3' for k in skins},AQ+nome+'.p3',cel,saida,w)
