"""Apaga um pedaço do chão (sombra órfã, resto de objeto) com um trecho limpo e parecido do mesmo mapa. patch(F,S,poligono) em pixels do mapa."""
import json,numpy as np
from PIL import Image,ImageDraw,ImageFilter
O='/home/claude/mundo40/big/'
def abre(n):
    j=json.load(open(O+n+'.json')); F=np.array(Image.open(O+n+'_fundo.png').convert('RGB')); R=Image.open(O+n+'_frente.png').convert('RGBA'); H,W=F.shape[:2]; S=np.zeros((H,W),bool)
    for p in j['pecas']:
        m=np.array(R.crop((p[0],p[1],p[0]+p[4],p[1]+p[5])).getchannel('A'))>90; x,y=max(0,p[2]),max(0,p[3]); m=m[y-p[3]:,x-p[2]:][:H-y,:W-x]; S[y:y+m.shape[0],x:x+m.shape[1]]|=m
    return j,F,np.array(Image.fromarray((S*255).astype(np.uint8)).filter(ImageFilter.MaxFilter(5)))>0
def patch(F,S,P,sat=26,alc=(1500,600)):
    H,W=S.shape; I=Image.new('L',(W,H)); ImageDraw.Draw(I).polygon(P,fill=255); m=np.array(I)>0; ys,xs=np.where(m); y0,y1,x0,x1=ys.min()-14,ys.max()+15,xs.min()-14,xs.max()+15
    Y,X=np.mgrid[y0:y1,x0:x1]; mm=m[np.clip(Y+(3*np.sin(X*.31)+2*np.sin(X*.13)).astype(int),0,H-1),np.clip(X+(3*np.sin(Y*.37)+2*np.sin(Y*.11)).astype(int),0,W-1)]&~S[y0:y1,x0:x1]; hh,ww=mm.shape
    an=(np.array(Image.fromarray((mm*255).astype(np.uint8)).filter(ImageFilter.MaxFilter(21)))>0)&~mm&~S[y0:y1,x0:x1]; al=F[y0:y1,x0:x1].astype(int); be=None; sa=an[::2,::2]; ref=np.median(al[an],0)
    for dy in range(-alc[1],alc[1]+1,14):
        for dx in range(-alc[0],alc[0]+1,14):
            a,b=x0+dx,y0+dy
            if a<0 or b<0 or a+ww>W or b+hh>H or (abs(dx)<ww and abs(dy)<hh): continue
            if (S[b:b+hh:3,a:a+ww:3]&mm[::3,::3]).any(): continue
            c=F[b:b+hh:2,a:a+ww:2].astype(int); d=c[mm[::2,::2]]; e=np.abs(c[sa]-al[::2,::2][sa]).mean()+(np.abs(d-ref).max(1)>sat*2).mean()*90+(np.abs(d-ref).max(1)>sat).mean()*30
            if be is None or e<be[0]: be=(e,a,b)
    e,a,b=be; F[y0:y1,x0:x1][mm]=F[b:b+hh,a:a+ww][mm].copy(); print('remendo erro',round(e,1)); return m
def grava(n,j,F): Image.fromarray(F).save(O+n+'_fundo.png'); json.dump(j,open(O+n+'.json','w'))
