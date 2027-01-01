"""Fotos dos alados, aves, aranhas e vassouras no formato do liso.py: SAI FRE KR no ambiente; python3 fotoa6.py modulo. PX/altura da foto vem do modulo (FOTO, K0)."""
import sys,os; os.environ.setdefault('AM','40'); from cena6 import *
import importlib
B=importlib.import_module(sys.argv[1]+'6'); PX,Z0=B.FOTO; K0=getattr(B,'K0',1.24); p=B.monta(); p.sombra(); C=Cena(p,B.CORES,PX=PX,K0=K0,Z0=Z0); M=C.M; CR={k:v for k,v in B.CORES.items() if k in set(p.C)}; R=C.R; os.makedirs(liso.SAI,exist_ok=True); liso.E_['alto']=1.45
if liso.SO is None:
    for q in dict.fromkeys(p.C): liso.classe(q)
for q in B.lista():
    V,_,_=B.quadro(p,*q); C.poe(V)
    for d in range(8): C.gira(45*d); liso.leve5(C.sc,PX)
print('OK',len(p.F),'faces PE',round(PX/2+Z0*54*math.cos(math.radians(40))),'SELA',round((B.SELA-.02)*K0*54*math.cos(math.radians(40))-23),flush=True); os._exit(0)
