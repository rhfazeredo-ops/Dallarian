"""Confere se o mapa novo ficou com o mesmo andar, portas e entradas do antigo (v1/)."""
import json,sys,numpy as np
for n in sys.argv[1:]:
    try: a=json.load(open('v1/'+n+'.json')); b=json.load(open(n+'.json'))
    except Exception as e: print(n,'ERRO',e); continue
    x=np.array(list(a['mask'])); y=np.array(list(b['mask'])); d=(x!=y).sum() if len(x)==len(y) else -1; pa=sorted(p[7] for p in a['pecas']); pb=sorted(p[7] for p in b['pecas'])
    from collections import Counter as C; q=C(pb); q.subtract(C(pa)); q={k:v for k,v in q.items() if v}
    print(n,'mascara',int(d),'portas',a['portas']==b['portas'],'entradas',a.get('entradas')==b.get('entradas'),'inicio',a['inicio']==b['inicio'],q or '')
