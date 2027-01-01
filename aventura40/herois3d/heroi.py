"""python3 heroi.py thrakar [skins...] : gera modelos/<skin>.h3 e modelos/<heroi>.p3 (se existir anim_<heroi>.py) ; prova em /tmp/v_<skin>.png"""
import sys,os,time,importlib; from anim import *; import leva,ve
EXTRA=['arma','arma_l','saiaF','saiaT','saiaE','saiaD','tab1','tab2','tbt1','tbt2','capa1','capa2','capa3','cab1','cab2','cab3','tra_l','tra_r','sol1','sol2','asa_l','asa_r']
OSSOS=ORD+EXTRA; M_='/home/claude/her6/modelos/'
def parado_T(B):
    r=Rig(B); d={b:np.eye(4) for b in OSSOS}; 
    for l,n in(('r','arma'),('l','arma_l')): r.pose('A_TPose',0); r.T={b:(np.eye(3),np.zeros(3)) for b in ORD}; r.arma(n,l); d[n]=r.mat()[n]
    return d
# pele com um pouco de luz propria: na camera do jogo o cabelo faz sombra no rosto e a pele saia cinza
CLARA=dict(dallarian=.8,lyandra=.9,lunara=.8,elarion=.9,vaelor=.9,ignara=1.15,sylveth=.8,fenric=.5)
def prega(g):
    """aplique solto na barra de pano (peca inteira presa ao quadril ou a coxa, longe da junta): copia os pesos do pano mais perto"""
    import scipy.sparse as sp; from scipy.sparse.csgraph import connected_components as cc; from scipy.spatial import cKDTree
    V=g.V; ky=np.unique((V*2000).round().astype(int),axis=0,return_inverse=True)[1].ravel(); a=[];b=[]
    for f in g.F: q=ky[list(f)]; a+=list(q); b+=list(np.roll(q,1))
    m=ky.max()+1; c=cc(sp.coo_matrix((np.ones(len(a)),(a,b)),(m,m)),False)[1][ky]; n=np.bincount(c); J=g.J; ruim=[]
    for o,lim in(('pelvis',.42),('thigh_l',.62),('thigh_r',.62)):
        if o not in g.ossos: continue
        w=g.M[:,g.ossos.index(o)]
        for i in np.unique(c[w>.97]):
            r=np.where(c==i)[0]
            if n[i]<=130 and w[r].min()>.97:
                d=np.abs(V[r].mean(0)-J[o])*A(1,1,.6 if o=='pelvis' else 1)
                if np.linalg.norm(d)>lim: ruim.append(r)
    if not ruim: return 0
    fora=np.concatenate(ruim); ok=np.setdiff1d(np.arange(len(V)),fora); t=cKDTree(V[ok])
    for r in ruim:
        d,i=t.query(V[r].mean(0),4)
        if d[0]<.12: g.M[r]=g.M[ok[i]].mean(0)
    return len(ruim)
def gera(md,k):
    g,co,me,br=md.SKINS[k](); q=CLARA.get(md.__name__,0); br={**({c:v*q for c,v in dict(pele=.24,pele2=.18,pele3=.18,iris=.30,labio=.18,sobra=.12,sobr=.12,brancoo=.35,olho=.35).items() if c in co and c not in br and not me.get(c)} if q else {}),**br}; g.fecha(); p=prega(g); p and print(k,p,'apliques presos no pano'); g.sombra(26); return leva.malha(g,co,[b for b in OSSOS if b in g.ossos],M_+k+'.h3',br,me)
def prova(md,k,saida=None,linhas=None,tam=420):
    """frente, 3/4, lado, costas de perto + no jogo"""
    B=getattr(md,'RACAS',{}).get(k,md.RACA); T=[parado_T(B)]; leva.poses(dict(parado=(T,1,0)),OSSOS,f'/tmp/T_{k}.p3'); a=M_+md.__name__+'.p3'; an=os.path.exists(a); al=dict(el=8,k=tam*.43,ay=.93)
    L=[[dict(sp='a',cl='parado',g=q,**al) for q in(0,40,90,180,-40)]]
    u=ve.folha({'a':M_+k+'.h3'},a if an else f'/tmp/T_{k}.p3',linhas or L+([[dict(sp='a',cl='parado',g=45*d,k=tam*.36) for d in(0,1,2,3,4)]] if an else []),saida or f'/tmp/v_{k}.png',tam)
if __name__=='__main__':
    os.makedirs(M_,exist_ok=True); md=importlib.import_module(sys.argv[1])
    for k in sys.argv[2:] or md.SKINS: t=time.time(); print(k,gera(md,k),round(time.time()-t,1),'s',flush=True); prova(md,k)
