# Apaga do chão as árvores que saíram para dar lugar aos estábulos (o chão é copiado de um trecho limpo ao lado, espelhado)
import json,numpy as np
from PIL import Image,ImageFilter
L=dict(ribeira=((766,983),(470,930,640,1015)),folhaurea=((1736,1587),(1455,1215,1610,1390)),lunaria=((368,1577),(300,1205,620,1325)))
import sys
for m,((ax,ay),(a,b,c,d)) in L.items():
    if sys.argv[1:] and m not in sys.argv[1:]: continue
    q=np.array(Image.open('antes_estabulo/'+m+'_fundo.png').convert('RGB')); F=Image.open(m+'_frente.png').convert('RGBA'); j=json.load(open(m+'.json')); p=[p for p in j['pecas'] if p[7]=='arv' and abs(p[2]+p[4]/2-ax)<4 and abs(p[6]-ay)<4][0]
    A=Image.new('L',(q.shape[1],q.shape[0])); A.paste(F.crop((p[0],p[1],p[0]+p[4],p[1]+p[5])).getchannel('A'),(int(p[2]),int(p[3]))); A=np.array(A.filter(ImageFilter.MaxFilter(7)))>0
    if m=='ribeira': A[820:985,650:884]=True   # sobras da copa junto da ferraria (a casa é redesenhada por cima)
    y,x=np.where(A); w,h=c-a,d-b; u=(x-a)%(2*w); v=(y-b)%(2*h); u=np.where(u<w,u,2*w-1-u); v=np.where(v<h,v,2*h-1-v); s=q[b:d,a:c].copy(); q[y,x]=s[v,u]; Image.fromarray(q).save(m+'_fundo.png'); print(m,len(y))
