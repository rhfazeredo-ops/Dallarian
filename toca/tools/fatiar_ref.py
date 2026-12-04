# Recorta itens/armas/robôs/personagens da folha de conceito do dono (fundo cinza liso) em PNGs transparentes.
import numpy as np
from PIL import Image
from scipy import ndimage
im=Image.open('ref/folha_conceito.png').convert('RGB');a=np.asarray(im).astype(int)
bg=np.array([81,82,97]);d=np.abs(a-bg).sum(2)
fg=d>28
fg[:600,910:]=False   # cenários (não recortar)
bl,_=ndimage.label(d<=26);fundo=bl==bl[2,2]
lab,n=ndimage.label(ndimage.binary_closing(fg,iterations=2))
sl=ndimage.find_objects(lab);out=[]
import os;os.makedirs('art/ref',exist_ok=True)
for i,s in enumerate(sl):
    h=s[0].stop-s[0].start;w=s[1].stop-s[1].start
    if h*w<900:continue
    rgba=np.dstack([a[s],np.where(lab[s]==i+1,255,0)]).astype('uint8')
    # suaviza: tira pixels quase-fundo dentro
    rgba[...,3]=np.where((lab[s]==i+1)&~fundo[s],255,0)
    out.append((s[0].start,s[1].start,w,h,Image.fromarray(rgba,'RGBA')))
out.sort(key=lambda t:(t[0]//60,t[1]))
NOMES=['heroi','heroina','veterano','rifle_plasma','escopeta','pistola_plasma','robo_tripe','drone','sniper','canhao_arco','besta','escavadeira','cao_robo','mochila','rastreador','celula_energia','granada_fogo','granada','comunicador','capacete','kit_medico']
for k,(y,x,w,h,img) in enumerate(out):img.save(f'art/ref/{NOMES[k]}.png')
print(len(out));[print(k,x,y,w,h) for k,(y,x,w,h,_) in enumerate(out)]
