"""Folha de ícones feita pelo dono (fundo magenta) -> células das tiras do jogo. python3 icones_dono.py folha.png linhas colunas tira:celula ...
Corta por dentro da moldura da folha e põe na moldura das outras tiras. Se a tira não existe, cria com as células na ordem."""
import sys; from PIL import Image,ImageDraw,ImageFilter; import numpy as np; from scipy import ndimage as nd
J='/home/claude/dallarian/aventura/jogo/img/'; TAL=Image.open(J+'tal.png').convert('RGBA'); MOLD=TAL.crop((13*96,0,14*96,96)); B=8
def corta(arq,nl,nc,borda=21):
    a=Image.open(arq).convert('RGB'); v=np.array(a).astype(int); fundo=(v[...,0]>200)&(v[...,1]<70)&(v[...,2]>200); l,_=nd.label(nd.binary_opening(~fundo,iterations=3)); cx=[o for o in nd.find_objects(l) if (o[0].stop-o[0].start)>v.shape[0]/nl*.5]
    assert len(cx)==nl*nc,len(cx); cx.sort(key=lambda o:(round((o[0].start+o[0].stop)/2/(v.shape[0]/nl)-.5),o[1].start))
    return[a.crop((o[1].start+borda,o[0].start+borda,o[1].stop-borda,o[0].stop-borda)) for o in cx]
def poe(q):
    n=96-2*B; q=q.resize((n,n),Image.LANCZOS).filter(ImageFilter.UnsharpMask(.7,60,2)); f=MOLD.copy(); f.paste(q,(B,B)); return f
if __name__=='__main__':
    C=corta(sys.argv[1],int(sys.argv[2]),int(sys.argv[3])); T={}
    for q,d in zip(C,sys.argv[4:]):
        t,i=d.split(':'); T.setdefault(t,Image.open(J+t+'.png').convert('RGBA')).paste(poe(q),(int(i)*96,0))
    for t in T: T[t].save(J+t+'.png')
