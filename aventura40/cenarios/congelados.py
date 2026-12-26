"""Gente congelada da missão 'A Geada Eterna' na tundra: moradores tingidos de gelo, somados à folha do mapa. Rodar depois de gera.py tundra (pode repetir)."""
import json,numpy as np
from PIL import Image
G='/home/claude/gente/'; j=json.load(open('tundra.json')); F=Image.open('tundra_frente.png').convert('RGBA')
if any(p[7]=='congelado' for p in j['pecas']): print('já está'); raise SystemExit
T=np.array([(38,58,104),(66,108,168),(110,164,214),(160,208,240),(208,236,252),(246,252,255)]); W,H=j['w'],j['h']
def gelo(n,d,cel,pe):
    a=np.array(Image.open(G+n+'.png').convert('RGBA').crop((0,d*cel,cel,d*cel+cel))); y=(a[...,:3]@np.array([.3,.55,.15])); k=np.clip((y/256*6.4).astype(int),0,5); b=np.dstack([T[k],a[...,3]]).astype(np.uint8)
    yy,xx=np.where((b[...,3]>0)); top=[(x,yy[xx==x].min()) for x in set(xx)]
    for x,t in top: b[t+1:t+4,x][b[t+1:t+4,x,3]>0]=(246,252,255,255)   # neve na cabeça e nos ombros
    return Image.fromarray(b),pe
X=0; novas=[]; y0=F.height
L=[('dimas',1,84,64,.272,.437),('rosalva',7,84,64,.289,.437),('zeca',0,84,64,.306,.442),('juvencio',0,84,64,.655,.285)]
N=Image.new('RGBA',(F.width,F.height+86)); N.paste(F,(0,0))
for n,d,c,pe,fx,fy in L:
    im,pe=gelo(n,d,c,pe); bb=im.getbbox(); im=im.crop(bb); N.paste(im,(X,y0)); x,y=round(fx*W),round(fy*H); j['pecas'].append([X,y0,x-c//2+bb[0],y-pe+bb[1],im.width,im.height,y,'congelado']); X+=im.width+2
    g=j['g']; m=list(j['mask'])
    for a in range(int((x-14)/g),int((x+14)/g)+1):
        for b in range(int((y-8)/g),int((y+4)/g)+1): m[b*j['gw']+a]='0'
    j['mask']=''.join(m)
N.save('tundra_frente.png'); json.dump(j,open('tundra.json','w'),separators=(',',':')); print('OK',len(j['pecas']))
