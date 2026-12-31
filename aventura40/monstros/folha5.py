"""Contato de um monstro já junto: python3 folha5.py nome[,nome] [colunas ex 0-20] [direções ex 0,1,2,4] -> /tmp/F5_<nome>.png. Colunas: 0-5 andar, 6-9 golpe (8 = acerto), 10 caído, 11-14 parado, 15-20 habilidade de chefe."""
import sys,json,base64,glob,numpy as np; from PIL import Image,ImageDraw
M='/home/claude/mundo40/pv_m_'
for b in sys.argv[1].split(','):
    t=json.load(open(f'/home/claude/mobs5/t/{b}.json')); a=np.concatenate([np.array(Image.open(f'{M}{b}{"~%d"%i if i else ""}.webp'))[...,0] for i in range(t.get('g',1))]); P=np.frombuffer(base64.b64decode(t['p']),np.uint8).reshape(-1,5).astype(float); c=np.array(t['c']); R=np.concatenate([np.clip(c[P[:,4].astype(int)]*P[:,:3]/195,0,255),P[:,3:4]],1).astype(np.uint8); R[0]=0
    A=(sys.argv[2:3] or ['0-14'])[0].split('-'); C=range(int(A[0]),int(A[-1])+1); D=[int(x) for x in (sys.argv[3:4] or ['0,1,2,4'])[0].split(',')]; q=np.array(t['q']).reshape(-1,6); u=q[[k*8+d for k in C for d in D if (k*8+d)<len(q)]]; u=u[u[:,2]>0]; x0,y0=u[:,4].min(),u[:,5].min(); w=(u[:,4]+u[:,2]).max()-x0; h=(u[:,5]+u[:,3]).max()-y0; z=min(1,2400/(len(C)*w)); W=Image.new('RGB',(int(len(C)*w*z),int(len(D)*h*z)),(122,150,107))
    for j,k in enumerate(C):
        for i,d in enumerate(D):
            if k*8+d>=len(q) or not q[k*8+d][2]: continue
            x,y,ww,hh,ox,oy=q[k*8+d]; im=Image.fromarray(R[a[y:y+hh,x:x+ww]]).resize((max(1,int(ww*z)),max(1,int(hh*z))),1); W.paste(im,(int((j*w+ox-x0)*z),int((i*h+oy-y0)*z)),im); ImageDraw.Draw(W).line([(int((j*w-x0)*z)-6,int((i*h-y0)*z)),(int((j*w-x0)*z)+6,int((i*h-y0)*z))],fill=(255,255,0))
    W.save(f'/tmp/F5_{b}.png'); print(f'/tmp/F5_{b}.png',W.size)
