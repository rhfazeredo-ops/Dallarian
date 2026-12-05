import numpy as np,colorsys
from PIL import Image
from scipy import ndimage
exec(open('pix.py').read().split('H=60')[0])   # reaproveita vista() e V
H=62
RAMP={ # escuro -> claro
 'ouro':['#7a4a12','#b8781e','#e8b23a','#ffe27a'],
 'prata':['#3e3e52','#6e7088','#a3a7ba','#dfe2ec'],
 'azul':['#14204e','#22398a','#3557b8','#5a80dc'],
 'pele':['#8a4a2e','#c47a52','#eab08a'],
 'couro':['#3a2014','#6a3c22','#94603a'],
 'gema':['#1a3a9a','#3f8cff','#a8e0ff'],
}
LINHA=(0x24,0x16,0x12)
def classe(rgb):
    r,g,b=[c/255 for c in rgb];h,l,s=colorsys.rgb_to_hls(r,g,b);h*=360
    if l<.17: return 'linha'
    if 195<=h<=250 and s>.35: return 'gema' if (l>.45 and s>.6 and b>.75) else 'azul'
    if 35<=h<=62 and s>.42 and l>.35: return 'ouro'
    if s<.2 and l>.3: return 'prata'
    if 15<=h<35 and s>.3 and l>.45: return 'pele'
    if h<45 and l<.42: return 'couro'
    if 30<=h<=60 and s>.3: return 'ouro'
    return 'prata' if l>.35 else 'linha'
NOMES=['linha','ouro','prata','azul','pele','couro','gema']
def pixel(im,h=H):
    f=h/im.height;w=round(im.width*f)
    a=np.asarray(im).astype(float);al=a[...,3:]/255;pre=np.concatenate([a[...,:3]*al,a[...,3:]],-1)
    sm=np.asarray(Image.fromarray(pre.astype(np.uint8),'RGBA').resize((w,h),Image.BOX)).astype(float)
    Aa=sm[...,3];rgb=np.where(Aa[...,None]>0,sm[...,:3]/np.maximum(Aa[...,None],1)*255,0)
    m=Aa>110
    # classe por pixel, em alta resolução votada: usa a imagem reduzida
    C=np.zeros((h,w),int);L=np.zeros((h,w))
    for y in range(h):
        for x in range(w):
            if m[y,x]:C[y,x]=NOMES.index(classe(rgb[y,x]));L[y,x]=colorsys.rgb_to_hls(*(rgb[y,x]/255))[1]
    # limpa ruído: maioria 3x3 (só onde o pixel é isolado)
    C2=C.copy()
    for y in range(h):
        for x in range(w):
            if not m[y,x]:continue
            win=C[max(0,y-1):y+2,max(0,x-1):x+2][m[max(0,y-1):y+2,max(0,x-1):x+2]]
            vals,cnt=np.unique(win,return_counts=True)
            if (win==C[y,x]).sum()<=1: C2[y,x]=vals[np.argmax(cnt)]
    Ls=ndimage.median_filter(L,3)
    out=np.zeros((h,w,4),np.uint8)
    for y in range(h):
        for x in range(w):
            if not m[y,x]:continue
            k=NOMES[C2[y,x]]
            if k=='linha':out[y,x]=[*LINHA,255];continue
            rp=RAMP[k];lo,hi={'ouro':(.3,.75),'prata':(.3,.85),'azul':(.15,.55),'pele':(.35,.75),'couro':(.12,.4),'gema':(.3,.8)}[k]
            t=(Ls[y,x]-lo)/(hi-lo);i=int(np.clip(t*len(rp),0,len(rp)-1))
            hx=rp[i];out[y,x]=[int(hx[1:3],16),int(hx[3:5],16),int(hx[5:7],16),255]
    # contorno externo
    b=np.zeros((h+2,w+2,4),np.uint8);b[1:-1,1:-1]=out;mm=b[...,3]>0;ring=ndimage.binary_dilation(mm)&~mm;b[ring]=[*LINHA,255]
    return Image.fromarray(b,'RGBA')
F=[pixel(v) for v in V]
for i,f in enumerate(F):f.save(f'q{i}.png')
W=sum(f.width for f in F)+30;s=Image.new('RGBA',(W,64),(90,60,40,255));x=0
for f in F:s.alpha_composite(f,(x,0));x+=f.width+10
s.resize((W*6,64*6),Image.NEAREST).save('prev2.png');print([f.size for f in F])
