import numpy as np
from PIL import Image
C={'#':'241612','1':'7a4a12','2':'b8781e','3':'e8b23a','4':'ffe27a','a':'8a4a2e','b':'c47a52','c':'eab08a','u':'22398a','k':'3a2014','w':'f4f0e0'}
def put(f,x0,rows):
    im=Image.open(f).convert('RGBA');a=np.asarray(im).copy()
    for y,r in enumerate(rows):
        for x,ch in enumerate(r):
            if ch=='.':continue
            if ch==' ':a[y,x0+x]=[0,0,0,0];continue
            h=C[ch];a[y,x0+x]=[int(h[0:2],16),int(h[2:4],16),int(h[4:6],16),255]
    Image.fromarray(a).save(f)
L=["      ##","    ##44","   #3444","  #34433","  #343cc"," #23c22c"," #23cucc"," #2bcccc"," #12cccb"," #12bc2a","..#12b22","..#1#222"]
rows=[]
for r in L:
    rr=r[::-1].replace('.','.')
    rows.append(r+rr)
rows[1]=rows[1][:8]+"43##    "[:8]  # brilho do cabelo assimétrico
put('q0.png',8,rows)
# perfis: olho, sobrancelha, barba
def pts(f,lst):
    im=Image.open(f).convert('RGBA');a=np.asarray(im).copy()
    for x,y,ch in lst:h=C[ch];a[y,x]=[int(h[0:2],16),int(h[2:4],16),int(h[4:6],16),255]
    Image.fromarray(a).save(f)
pts('q1.png',[(12,5,'2'),(13,5,'2'),(13,6,'u'),(14,7,'c'),(13,9,'2'),(14,9,'2'),(15,8,'c')])
pts('q3.png',[(7,5,'2'),(8,5,'2'),(7,6,'u'),(6,7,'c'),(7,9,'2'),(8,9,'2')])
F=[Image.open(f'q{i}.png') for i in range(4)]
W=sum(f.width for f in F)+30;s=Image.new('RGBA',(W,64),(90,60,40,255));x=0
for f in F:s.alpha_composite(f,(x,0));x+=f.width+10
s.resize((W*6,64*6),Image.NEAREST).save('prev3.png')
s.crop((0,0,90,24)).resize((900,240),Image.NEAREST).save('cabeca.png')
