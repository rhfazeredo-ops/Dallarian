"""Logotipo em pixel exato (nome provisório: trocar TXT). python3 logo.py -> logo.png (ampliar sem suavizar)"""
import sys,numpy as np
from PIL import Image,ImageDraw,ImageFont
from fontTools.ttLib import TTFont
from scipy.ndimage import binary_dilation as dil
D='/tmp/fo/node_modules/@fontsource/'
def fonte(p,s):
    f=TTFont(D+p); f.flavor=None; f.save('/tmp/_f.ttf'); return ImageFont.truetype('/tmp/_f.ttf',s)
OURO=[(255,250,214),(255,236,150),(255,214,92),(247,184,56),(220,144,34),(178,104,22),(132,70,18)]
def logo(txt,p,s,esp=2):
    f=fonte(p,s*4); xs=0; W=s*len(txt)+40; im=Image.new('L',(W*4,s*8)); d=ImageDraw.Draw(im); x=80
    for c in txt: d.text((x,s*5.2),c,font=f,fill=255,anchor='ls'); x+=d.textlength(c,font=f)+esp*4
    a=np.array(im.resize((W,s*2),Image.BOX))>118; ys,xs=np.where(a); a=np.pad(a[ys.min():ys.max()+1,xs.min():xs.max()+1],6); h,w=a.shape
    o=np.zeros((h,w,4),np.uint8); ys=np.where(a.sum(1)>w*.02)[0]; y0,y1=ys.min(),int(np.percentile(np.where(a)[0],97))
    cont=dil(a,np.ones((3,3))); somb=np.zeros_like(a)
    for k in(1,2,3): somb|=np.roll(cont,k,0)
    fora=dil(cont|somb,np.ones((3,3))); o[fora]=(22,10,34,255); o[somb]=(92,34,22,255); o[cont]=(58,20,28,255)
    for y in range(h):
        t=np.clip((y-y0)/(y1-y0),0,1); k=t*(len(OURO)-1.6)
        for x in np.where(a[y])[0]:
            q=k+(.5 if (x+y)%2 else 0); o[y,x]=(*OURO[int(min(q,len(OURO)-1))],255)
    up=a&~np.roll(a,1,0); o[up]=(255,255,240,255); lo=a&~np.roll(a,-1,0); o[lo]=(150,82,20,255)
    return Image.fromarray(o)
if __name__=='__main__':
    if len(sys.argv)>1:
        L=[('cinzel/files/cinzel-latin-900-normal.woff',34),('grenze-gotisch/files/grenze-gotisch-latin-700-normal.woff',44),('jacquard-24/files/jacquard-24-latin-400-normal.woff',46),('pirata-one/files/pirata-one-latin-400-normal.woff',42),('metamorphous/files/metamorphous-latin-400-normal.woff',32),('almendra/files/almendra-latin-700-normal.woff',42)]
        V=Image.new('RGBA',(1500,1200),(150,60,110,255))
        for i,(p,s) in enumerate(L):
            for j,t in enumerate(('Pequena','Aventura')): q=logo(t,p,s); q=q.resize((q.width*3,q.height*3),0); V.alpha_composite(q,(20+j*700,10+i*195))
        V.save('/tmp/logos.png')
