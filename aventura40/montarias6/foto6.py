"""Fotos no formato do liso.py: <SAI>/<n>.png (cinza), <n>_m.png (classe), <n>_f.png (so com FRE: o que passa na frente do cavaleiro) e cl.json. n = quadro*8+direcao.
SAI=<pasta> FRE=-.24 KR=2.5 [SO=1,2] python3 foto6.py cavalo [quadros de galope = 8]"""
import sys,os; os.environ.setdefault('AM','40'); from cena6 import *
import importlib
B=importlib.import_module(sys.argv[1]+'6'); NQ=int(sys.argv[2]) if len(sys.argv)>2 else 8; p=B.monta(); p.sombra(); C=Cena(p,B.CORES); M=C.M; CR=B.CORES; R=C.R; ESP=sys.argv[1]; os.makedirs(liso.SAI,exist_ok=True); liso.E_['alto']=1.45   # degrade igual em todo quadro
if liso.SO is None:
    for q in dict.fromkeys(p.C): liso.classe(q)
for q in B.lista(NQ):
    V,_,_=B.quadro(p,*q); C.poe(V)
    for d in range(8): C.gira(45*d); liso.leve5(C.sc,C.PX)
PE=round(C.PX/2+C.Z0*C.PP*math.cos(math.radians(40))); print('OK',len(p.F),'faces PE',PE,'SELA',round((B.SELA-.02)*C.K0*C.PP*math.cos(math.radians(40))-23),flush=True); os._exit(0)
