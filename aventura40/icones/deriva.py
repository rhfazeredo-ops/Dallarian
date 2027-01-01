# variações feitas a partir da folha 36: poções da outra cor e moeda de bronze
import numpy as np
from PIL import Image
import colorsys
def hsv(im): a=np.asarray(im.convert('RGBA')); h=np.asarray(Image.fromarray(a[...,:3]).convert('HSV')).astype(int); return a,h
def volta(h,al): return Image.merge('RGBA',Image.fromarray(h.astype(np.uint8),'HSV').convert('RGB').split()+(Image.fromarray(al),))
a,h=hsv(Image.open('chat/hab2_19.png')); m=((h[...,0]<13)|(h[...,0]>238))&(h[...,1]>110); h[...,0][m]=(h[...,0][m]+156)%256; volta(h,a[...,3]).save('chat/hab2_22.png')
a,h=hsv(Image.open('chat/hab2_23.png')); m=(h[...,0]>135)&(h[...,0]<185)&(h[...,1]>90); h[...,0][m]=(h[...,0][m]-156)%256; volta(h,a[...,3]).save('chat/hab2_20.png')
for p,n in((19,18),(22,21)): Image.open(f'chat/hab2_{p}.png').save(f'chat/hab2_{n}.png')
a,h=hsv(Image.open('chat/moeda_ouro.png')); m=h[...,1]>40; h[...,0][m]=(h[...,0][m]*.45+3); h[...,2][m]=(h[...,2][m]*.86); h[...,1][m]=np.clip(h[...,1][m]*.92,0,255); volta(h,a[...,3]).save('chat/moeda_cobre.png')
