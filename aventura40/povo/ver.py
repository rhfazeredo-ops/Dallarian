# folha de prova: python3 ver.py tipo1,tipo2 [zoom] -> /tmp/povo.png (frente, 3/4, lado, costas + andando) já pintada
import sys; sys.path.insert(0,'/home/claude/povo5'); import os; os.environ.setdefault('AM','12'); from gera import *; import json
from pinta import pinta; L=sys.argv[1].split(','); EL=int(sys.argv[2]) if len(sys.argv)>2 else 40; cel=300; F=[]
for t in L:
    G,h,sc,mt,mi,R,O,tri=prepara(t); lin=Image.new('RGB',(cel*6,cel+40),(120,150,105)); H=2.0*G.k['alt']; cam(sc,H,(0,0,.90*G.k['alt']),cel,EL)
    for j,(n,i,d) in enumerate((('parado',0,0),('parado',0,1),('parado',0,3),('parado',0,5),('andar',2,2),('andar',5,0))): aplica(G.PC,O,clip(h,G,n,i)); R.rotation_euler=(0,0,math.radians(45*d)); foto2(sc,mi,'/tmp/pv',12); im=pinta('/tmp/pv',t); lin.paste(im,(j*cel,20),im)
    print(t,tri); F.append(lin)
W_=Image.new('RGB',(cel*6*(1 if len(L)<5 else 2),(cel+40)*(len(L) if len(L)<5 else (len(L)+1)//2)))
for i,l in enumerate(F): W_.paste(l,(0,i*(cel+40)) if len(L)<5 else (i%2*cel*6,i//2*(cel+40)))
W_.save('/tmp/povo.png')
