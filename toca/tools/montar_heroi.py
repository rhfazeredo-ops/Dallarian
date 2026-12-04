# Monta art/heroi.png + heroi.json a partir das poses recortadas (art/heroi_poses/pN.png).
# Animação feita só com as poses-chave desenhadas (troca de pose + balanço de 1 px); a morte gira a pose de dano.
import json,numpy as np
from PIL import Image
FW,FH,PX,PY=156,112,96,108
P={k:Image.open(f'art/heroi_poses/p{k}.png') for k in range(1,7)}
C={k:Image.open(f'art/heroi_corrida/p{k}.png') for k in range(1,9)}  # ciclo de corrida de 8 poses
Q={k:Image.open(f'art/heroi_poses2/p{k}.png') for k in range(1,7)}  # 2ª folha: passo B, passagem, corrida A/B, caído, recarregando
def ancora(im,cab=True):
    # x pelo centro da CABEÇA (o corpo não pula de lado entre quadros); y pela sola do pé
    a=np.asarray(im)[...,3]>0;ys,xs=np.where(a);b=ys.max();t=ys.min()
    if cab:
        h=b-t;sel=(ys>=t+h*.08)&(ys<=t+h*.24);c=xs[sel]
        # descarta a antena (coluna fina à esquerda): pega o maior bloco contínuo
        if len(c):
            v=np.bincount(c-c.min());cols=np.where(v>=3)[0]+c.min()
            if len(cols):return int((cols.min()+cols.max())/2),b
    pe=xs[ys>=b-12];return int(np.median(pe)),b
def quadro(im,dy=0,rot=0,dx=0,pe=False):
    c=Image.new('RGBA',(FW,FH),(0,0,0,0))
    if rot:
        big=Image.new('RGBA',(200,200),(0,0,0,0));ax,ay=ancora(im,False);big.paste(im,(100-ax,100-ay),im)
        big=big.rotate(rot,resample=Image.NEAREST,center=(100,100));a=np.asarray(big)[...,3]>0;ys,xs=np.where(a)
        big=big.crop((0,0,200,ys.max()+1));c.paste(big,(PX-100+dx,PY-big.height+1),big);return c
    ax,ay=ancora(im,not pe);c.paste(im,(PX-ax+dx,PY-ay+dy),im);return c
def qtopo(im,bob=0):
    # corrida: alinha pela cabeça (x) e pelo TOPO (y), para o corpo não pular quando os pés saem do chão
    c=Image.new('RGBA',(FW,FH),(0,0,0,0));a=np.asarray(im)[...,3]>0;ys,xs=np.where(a);ax,_=ancora(im);t=ys.min()
    c.paste(im,(PX-ax,PY-96+5-t+bob),im);return c
def respira(im):  # tronco desce 1 px (a partir da cintura), pés parados
    a=im.copy();h=a.height;cut=int(h*.62);top=a.crop((0,0,a.width,cut));n=Image.new('RGBA',a.size,(0,0,0,0))
    n.paste(a.crop((0,cut,a.width,h)),(0,cut));n.paste(top,(0,1),top);return n
A={
 'idle':[(quadro(P[1]),420),(quadro(respira(P[1])),420)],
 'costas':[(quadro(P[3]),420),(quadro(respira(P[3])),420)],
 'walk':[(quadro(P[4]),140),(quadro(Q[2],dy=-1),120),(quadro(Q[1]),140),(quadro(P[2],dy=-1),120)],
 'run':[(qtopo(C[k],[0,1,0,-1,0,1,0,-1][k-1]),85) for k in range(1,9)],
 'shoot':[(quadro(P[5]),70),(quadro(P[5],dx=-1),60),(quadro(P[2]),90)],
 'hurt':[(quadro(P[6],pe=True),90),(quadro(P[6],dx=-1,pe=True),90),(quadro(P[6],pe=True),120)],
 'death':[(quadro(P[6],pe=True),140),(quadro(P[6],rot=20,dx=6),120),(quadro(P[6],rot=50,dx=14),120),(quadro(Q[5],dx=-10,pe=True),900)],
 'reload':[(quadro(Q[6]),300),(quadro(Q[6],dy=1),300)],
}
n=max(len(v) for v in A.values());sheet=Image.new('RGBA',(FW*n,FH*len(A)),(0,0,0,0));J={'image':'heroi.png','frameW':FW,'frameH':FH,'pivo':[PX,PY],'facing':'right','contorno':False,'anims':{}}
for r,(nm,fr) in enumerate(A.items()):
    for i,(im,_) in enumerate(fr):sheet.paste(im,(i*FW,r*FH))
    J['anims'][nm]={'row':r,'frames':[[i*FW,r*FH,FW,FH] for i in range(len(fr))],'durations_ms':[d for _,d in fr],'loop':nm in('idle','costas','walk','run','reload')}
sheet.save('art/heroi.png',optimize=True);json.dump(J,open('art/heroi.json','w'))
import os;os.makedirs('art/preview',exist_ok=True)
for nm,fr in A.items():
    ims=[Image.alpha_composite(Image.new('RGBA',(FW,FH),(90,140,100,255)),im).resize((FW*3,FH*3),Image.NEAREST) for im,_ in fr]
    ims[0].save(f'art/preview/heroi_{nm}.gif',save_all=True,append_images=ims[1:],duration=[d for _,d in fr],loop=0)
print(sheet.size)
