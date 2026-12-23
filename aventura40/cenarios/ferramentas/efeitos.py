"""Efeitos de luz em pixel exato (sem borrado): fx_pal.png + fx_pal.json. Poucos tons de ouro, borda dura."""
import numpy as np,json,math
from PIL import Image
P=[(176,92,24),(236,150,40),(255,202,76),(255,236,150),(255,255,236)]; TAU=2*math.pi; O={}; IM=[]
def salva(n,fr,ax,ay): O[n]=[len(fr),fr[0].shape[1],fr[0].shape[0],ax,ay]; IM.append((n,np.concatenate(fr,1)))
def pinta(v,a=None):   # v: 0 = vazio, 1..5 = tom
    h,w=v.shape; o=np.zeros((h,w,4),np.uint8); k=np.clip(v.astype(int),0,5)
    for i in range(1,6): o[k==i]=(*P[i-1],255 if a is None else a[i-1])
    return o
def grade(w,h,cx,cy,ry=1.0): y,x=np.mgrid[0:h,0:w].astype(float); return x-cx,(y-cy)/ry
# círculo da Terra Santa: anéis, estrela de 8 pontas e runas girando
for R,nm in((72,'terra0'),(83,'terra1'),(94,'terra2')):
    fr=[]; W,H=2*R+6,int(2*R*.66)+6
    for f in range(12):
        x,y=grade(W,H,W/2-.5,H/2-.5,.66); r=np.hypot(x,y); a=np.arctan2(y,x); g=f/12*TAU/8; v=np.zeros((H,W))
        v[r<R-1]=1; v[(r<R-1)&((np.hypot(x,y)*.13+a*2.2+f*.52)%1.7<.5)]=2
        for r0,e,t in((R-1.6,1.7,4),(R-9,1.0,3),(R*.62,1.4,4),(R*.3,1.2,4)): v[np.abs(r-r0)<e]=t
        for k in(0,1):   # dois quadrados cruzados = estrela
            b=a+g*(1 if k else -1)+k*TAU/8; d=np.maximum(np.abs(r*np.cos(b)),np.abs(r*np.sin(b))); v[np.abs(d-R*.44)<1.1]=4
        b=((a-g)*16/TAU)%1; v[(np.abs(r-(R-5.3))<2.1)&(b>.3)&(b<.62)]=5; b=((a+g*2)*8/TAU)%1; v[(np.abs(r-R*.53)<3)&(np.abs(b-.5)<.08)]=5
        cz=(np.abs(x)<2)&(np.abs(y)<R*.22)|(np.abs(y+R*.05)<2)&(np.abs(x)<R*.14); v[cz]=5; fr.append(pinta(v,(70,110,235,250,255)))
    salva(nm,fr,W//2,H//2)
# escudo: bolha facetada com brilho correndo
fr=[]
for f in range(8):
    W,H=78,92; x,y=grade(W,H,38.5,45.5); r=np.hypot(x/36.5,y/43.5); v=np.zeros((H,W)); q=y+x*.55; hx=(np.abs((x+ (np.floor(y/9)%2)*6)%12-6)<.7)&(np.abs((y%9)-4.5)<3)|(np.abs(y%9)<.8)&(np.abs((x+3)%12-6)<3.6)
    v[r<1]=1; v[(r<1)&hx]=2; v[(r<1)&(np.abs((q-f*18+40)%144-72)<7)]=3; v[(r<1)&(r>.86)]=2; v[(r<1.0)&(r>.945)]=4; v[(np.abs(np.hypot((x+15)/6,(y+27)/3.2)-0)<1)]=5; fr.append(pinta(v,(22,58,100,235,250)))
salva('escudo',fr,39,84)
# anel de impacto no chão
fr=[]
for f in range(7):
    W,H=200,134; x,y=grade(W,H,99.5,66.5,.66); r=np.hypot(x,y); a=np.arctan2(y,x); u=(f+1)/7; R0=16+76*u**.7; e=11*(1-u)+1.2; v=np.zeros((H,W)); d=r-R0-3*np.sin(a*11+f)
    v[np.abs(d)<e]=3; v[np.abs(d)<e*.55]=4; v[np.abs(d)<e*.25]=5
    ra=(np.abs(((a*12/TAU)+.21*f*0)%1-.5)<.09*(1-u)+.012)&(r<R0+14*(1-u))&(r>R0*u*.95); v[ra]=5 if f<3 else 4; f<2 and v.__setitem__(r<26-6*f,5); fr.append(pinta(v))
salva('anel',fr,100,67)
# raio de luz do Julgamento
fr=[]
for f in range(6):
    W,H=46,304; x,y=grade(W,H,22.5,0); w=[3,11,9,6,3,1][f]; z=np.sin(y*.09+f*2)*2.2+np.sin(y*.31+f)*1.0; d=np.abs(x-z*(f>0)); v=np.zeros((H,W)); v[d<w+3]=2; v[d<w+1]=3; v[d<w*.7]=4; v[d<w*.42]=5; b=np.hypot(x/(w*1.9+3),(y-292)/(w*.55+2)); v[(b<1)]=np.maximum(v,4)[b<1]; v[b<.6]=5; v[(y>294)&(b>1)]=0; fr.append(pinta(v))
salva('raio',fr,23,292)
# coluna de luz da cura, com cruzes subindo
fr=[]
for f in range(10):
    W,H=66,110; x,y=grade(W,H,32.5,0); v=np.zeros((H,W)); u=f/9; w=20*min(1,(f+1)/2)*(1-max(0,u-.6)/.45); top=8+6*np.sin(x*.7+f)
    m=(np.abs(x)<w)&(y>top)&(y<98); v[m&(((x*1.7+f*5)%9)<3.2)]=1; v[m&(((x*2.3-f*3)%13)<1.8)]=3; b=np.hypot(x/27,(y-95)/9); v[np.abs(b-(.55+.45*((f%5)/5)))<.09]=4
    for k in range(6): X=[-20,12,-6,21,2,-14][k]; Y=96-((f*9+k*23)%90); s=4 if k%2 else 3; c=((np.abs(x-X)<1.1)&(np.abs(y-Y)<s))|((np.abs(y-Y)<1.1)&(np.abs(x-X)<s)); u<.95 and v.__setitem__(c,5)
    fr.append(pinta(v,(90,150,190,240,255)))
salva('cura',fr,33,96)
# faísca de acerto e estrela de atordoado
fr=[]
for f in range(5):
    W=H=44; x,y=grade(W,H,21.5,21.5); r=np.hypot(x,y); a=np.arctan2(y,x); u=(f+1)/5; v=np.zeros((H,W)); p=np.abs(((a*4/TAU+.12)%1)-.5)*2; L=21*u**.5*(.45+.55*(p**3)); m=(r<L)&(r>L*(u**2)*.95); v[m]=4; v[m&(r<L*.7)]=5; v[m&(r>L*.88)]=3; fr.append(pinta(v))
salva('faisca',fr,22,22)
x,y=grade(9,9,4,4); r=np.hypot(x,y); a=np.arctan2(y,x)+TAU/4; b=np.abs(((a*5/TAU)%1)-.5)*2; v=np.where(r<1.9+2.7*b**1.3,4,0); v[r<1.3]=5; salva('estrela',[pinta(v)],4,4)
W=max(i.shape[1] for _,i in IM); H=sum(i.shape[0]+2 for _,i in IM); A=np.zeros((H,W,4),np.uint8); y=0
for n,i in IM: A[y:y+i.shape[0],:i.shape[1]]=i; O[n].append(y); y+=i.shape[0]+2
Image.fromarray(A).save('fx_pal.png'); json.dump(O,open('fx_pal.json','w')); print(A.shape,O)
