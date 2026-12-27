"""Peça colada depois do render (enfeites, congelados): pinta também no chão, porque no mapa grande a cor da peça sai do chão. python3 queima.py <mapa> (em big/)"""
import json,sys
from PIL import Image
n=sys.argv[1]; j=json.load(open(n+'.json')); F=Image.open(n+'_fundo.png').convert('RGB'); R=Image.open(n+'_frente.png').convert('RGBA'); k=0
for p in j['pecas']:
    if len(p)>7 and p[7] in('enfeite','congelado'):
        a=R.crop((p[0],p[1],p[0]+p[4],p[1]+p[5])); a.putalpha(a.getchannel('A').point(lambda v:255 if v>127 else 0)); F.paste(a,(p[2],p[3]),a); R.paste(a,(p[0],p[1])); k+=1
F.save(n+'_fundo.png'); R.save(n+'_frente.png'); print('queima',n,k)
