"""python3 heroi.py thrakar [skins...] : gera modelos/<skin>.h3 e modelos/<heroi>.p3 (se existir anim_<heroi>.py) ; prova em /tmp/v_<skin>.png"""
import sys,os,time,importlib; from anim import *; import leva,ve
EXTRA=['arma','arma_l','saiaF','saiaT','saiaE','saiaD','tab1','tab2','tbt1','tbt2','capa1','capa2','capa3','cab1','cab2','cab3','tra_l','tra_r','sol1','sol2','asa_l','asa_r']
OSSOS=ORD+EXTRA; M_='/home/claude/her6/modelos/'
def parado_T(B):
    r=Rig(B); d={b:np.eye(4) for b in OSSOS}; 
    for l,n in(('r','arma'),('l','arma_l')): r.pose('A_TPose',0); r.T={b:(np.eye(3),np.zeros(3)) for b in ORD}; r.arma(n,l); d[n]=r.mat()[n]
    return d
def gera(md,k):
    g,co,me,br=md.SKINS[k](); g.fecha(); g.sombra(26); return leva.malha(g,co,[b for b in OSSOS if b in g.ossos],M_+k+'.h3',br,me)
def prova(md,k,saida=None,linhas=None,tam=420):
    """frente, 3/4, lado, costas de perto + no jogo"""
    B=getattr(md,'RACAS',{}).get(k,md.RACA); T=[parado_T(B)]; leva.poses(dict(parado=(T,1,0)),OSSOS,f'/tmp/T_{k}.p3'); a=M_+md.__name__+'.p3'; an=os.path.exists(a); al=dict(el=8,k=tam*.43,ay=.93)
    L=[[dict(sp='a',cl='parado',g=q,**al) for q in(0,40,90,180,-40)]]
    u=ve.folha({'a':M_+k+'.h3'},a if an else f'/tmp/T_{k}.p3',linhas or L+([[dict(sp='a',cl='parado',g=45*d,k=tam*.36) for d in(0,1,2,3,4)]] if an else []),saida or f'/tmp/v_{k}.png',tam)
if __name__=='__main__':
    os.makedirs(M_,exist_ok=True); md=importlib.import_module(sys.argv[1])
    for k in sys.argv[2:] or md.SKINS: t=time.time(); print(k,gera(md,k),round(time.time()-t,1),'s',flush=True); prova(md,k)
