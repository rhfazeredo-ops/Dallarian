# Robôs em pixel art (recortes da folha de conceito do dono) → art/<tipo>.png/json no formato do jogo.
# Cada robô é UMA imagem desenhada; o movimento é mecânico (balanço, avanço, recuo, piscar), feito por deslocamento.
import json,numpy as np
from PIL import Image
def nativo(src,alt):
    im=Image.open(src).convert('RGBA');k=alt/im.height;w,h=max(1,round(im.width*k)),alt
    pm=np.asarray(im).astype(float);al=pm[...,3:]/255;pre=Image.fromarray(np.dstack([pm[...,:3]*al,pm[...,3]]).astype('uint8'),'RGBA')
    sm=np.asarray(pre.resize((w,h),Image.BOX)).astype(float);A=sm[...,3]/255
    rgb=np.where(A[...,None]>0,sm[...,:3]/np.maximum(A,1e-3)[...,None],0).clip(0,255)
    return Image.fromarray(np.dstack([rgb,np.where(A>.45,255,0)]).astype('uint8'),'RGBA')
def tinta(im,r=1.35,g=.8,b=.8):
    a=np.asarray(im).astype(float);a[...,0]*=r;a[...,1]*=g;a[...,2]*=b;return Image.fromarray(a.clip(0,255).astype('uint8'),'RGBA')
def montar(nome,src,alt,anims,voa=False):
    base=nativo(src,alt);W=base.width+12;H=alt+(14 if voa else 8);PX=W//2;PY=H-3
    def q(im,dx=0,dy=0):
        c=Image.new('RGBA',(W,H),(0,0,0,0));c.paste(im,(PX-im.width//2+dx,PY-im.height+dy),im);return c
    n=max(len(v[0]) for v in anims.values());sheet=Image.new('RGBA',(W*n,H*len(anims)),(0,0,0,0))
    J={'image':nome+'.png','frameW':W,'frameH':H,'pivo':[PX,PY],'facing':'direita (E); vire horizontalmente para a esquerda','contorno':False,'anims':{}}
    for r,(an,(fr,dur,loop)) in enumerate(anims.items()):
        for i,(dx,dy,t) in enumerate(fr):sheet.paste(q(tinta(base) if t else base,dx,dy),(i*W,r*H))
        J['anims'][an]={'row':r,'frames':[[i*W,r*H,W,H] for i in range(len(fr))],'durations_ms':[dur]*len(fr),'loop':loop}
    sheet.save(f'art/{nome}.png',optimize=True);json.dump(J,open(f'art/{nome}.json','w'));print(nome,W,H)
montar('cao','art/ref/cao_robo.png',40,{
 'idle':([(0,0,0),(0,1,0)],380,True),
 'run':([(0,0,0),(1,-2,0),(0,-1,0),(-1,0,0)],90,True),
 'bite':([(-2,1,0),(3,-1,1),(5,-1,1),(2,0,0)],80,False)})
montar('vigia','art/ref/drone.png',30,{
 'idle':([(0,-6,0),(0,-7,0),(0,-8,0),(0,-7,0)],160,True),
 'alarm':([(0,-6,1),(0,-7,0),(0,-8,1),(0,-7,0)],110,True)},voa=True)
montar('atirador','art/ref/robo_tripe.png',96,{
 'idle':([(0,0,0),(0,1,0)],420,True),
 'walk':([(0,0,0),(1,-2,0),(0,-1,0),(-1,-2,0)],150,True),
 'shoot':([(-3,0,1),(-2,0,0),(-1,0,0),(0,0,0)],70,False)})
