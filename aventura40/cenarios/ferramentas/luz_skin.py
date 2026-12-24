"""Regra do dono: nas Carmesim o arco de luz do golpe é vermelho vivo; nas Estelar, azul-marinho vivo. Rodar depois de folha.py (troca as cores chapadas da luz nas folhas de mundo40)."""
from PIL import Image; import numpy as np
AZ=((72,112,255),(48,80,226)); VM=((255,58,62),(222,26,42))
for n,cl,(a_,b_) in(('pal2',((255,255,225),(255,240,196)),VM),('pal3',((255,255,198),(255,244,170)),AZ),('lyae',((255,255,235),(255,250,206)),AZ)):
    p=f'/home/claude/mundo40/{n}.png'; a=np.array(Image.open(p).convert('RGBA')); z=0
    for d in range(8):
        for q in range(12,28):
            c=a[(d*2+q//14)*138:(d*2+q//14)*138+138,q%14*138:q%14*138+138]
            for de,pa in zip(cl,(a_,b_)): m=(c[...,:3]==de).all(-1)&(c[...,3]>0); c[m,:3]=pa; z+=m.sum()
    Image.fromarray(a).save(p); print(n,z)
# fogo das mãos da Ignara Carmesim: vermelho vivo (cores chapadas do material de fogo)
FG={(255,92,22):(236,20,38),(255,178,40):(255,74,74),(255,246,190):(255,206,196),(255,251,118):(255,120,112),(255,255,219):(255,228,222)}
for s in('','_hab','_sela'):
    p=f'/home/claude/mundo40/ignc{s}.png'; a=np.array(Image.open(p).convert('RGBA')); z=0
    for de,pa in FG.items(): m=(a[...,:3]==de).all(-1)&(a[...,3]>0); a[m,:3]=pa; z+=m.sum()
    Image.fromarray(a).save(p); print('ignc'+s,z)
