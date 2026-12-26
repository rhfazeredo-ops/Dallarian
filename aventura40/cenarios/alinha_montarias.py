# Coleção, Montarias: todas com o mesmo tamanho de corpo no palco e nos botões. Mede a área pintada de cada arte e escreve mtal.js (largura e altura em unidades do corpo). Montaria nova: rodar de novo.
import glob,json,os,numpy as np
from PIL import Image
U='/home/claude/dallarian/aventura/jogo/img/ui/'; o={}
for f in sorted(glob.glob(U+'mt_*.webp')):
    if f.endswith('_m.webp'): continue
    k=os.path.basename(f)[3:-5]; a=np.asarray(Image.open(f).convert('RGBA'))[...,3]>90; s=a.sum()**.5; o[k]=[round(a.shape[1]/s,3),round(a.shape[0]/s,3)]
W=max(v[0] for k,v in o.items() if 'vassoura' not in k); H=max(v[1] for v in o.values())
for k,v in o.items():
    if v[0]>W: o[k]=[round(W,3),round(v[1]*W/v[0],3)]
open('mtal.js','w').write('const MTAL='+json.dumps(o,separators=(',',':'))+',MTAL_M=[%s,%s];'%(round(W,3),round(H,3))); print(len(o),W,H); print(sorted(((v,k) for k,v in o.items()))[::6])
