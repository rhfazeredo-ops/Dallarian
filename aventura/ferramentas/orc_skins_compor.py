import numpy as np, sys; from PIL import Image; from scipy import ndimage
a=np.array(Image.open('cima.png').convert('RGBA')); al=a[...,3]
fig=al>110; lf,nf=ndimage.label(fig); s=ndimage.sum(fig,lf,range(1,nf+1)); objs=ndimage.find_objects(lf)
big=[i+1 for i in np.argsort(-s)[:12] if s[i]>20000]
def peca(y0,y1,x0,x1):
    ids=[i for i in big if objs[i-1][0].start>=y0-5 and objs[i-1][0].stop<=y1+5 and objs[i-1][1].start>=x0-5 and objs[i-1][1].stop<=x1+5]
    m=np.isin(lf,ids)
    # tapar furinhos pequenos (não os vãos grandes entre braço e corpo)
    h=ndimage.binary_fill_holes(m)&~m; lh,nh=ndimage.label(h); th=ndimage.sum(h,lh,range(1,nh+1)); m|=np.isin(lh,1+np.nonzero(th<400)[0])
    o=a.copy(); o[...,3]=np.where(m,255,0); ys,xs=np.nonzero(m)
    return Image.fromarray(o[ys.min():ys.max()+1,xs.min():xs.max()+1]), (xs.min(),ys.min())
for nome,(by0,by1),(sy0,sy1) in [('ferro',(0,516),(150,430)),('ouro',(516,1024),(600,960))]:
    corpo,(cx0,cy0)=peca(by0,by1,0,670); esp,(ex0,ey0)=peca(sy0,sy1,670,1536)
    # empunhadura: meio do cabo (entre o pomo e a guarda) — coluna onde o cabo é fino
    ea=np.array(esp)[...,3]>0; larg=ea.sum(0); W=len(larg)
    gd=int(np.argmax(larg[:int(W*.45)])); x0=int(np.nonzero(larg)[0][0]); gx=int(x0+(gd-x0)*.62); ys=np.nonzero(ea[:,gx])[0]; gy=(ys.min()+ys.max())/2
    print(nome,'corpo',corpo.size,'espada',esp.size,'cabo',gx,gy)
    k=1.05*corpo.width/esp.width; es=esp.resize((round(esp.width*k),round(esp.height*k)),Image.LANCZOS); gx*=k; gy*=k
    ANG=-106; r=es.rotate(ANG,resample=Image.BICUBIC,expand=True)
    import math; t=math.radians(-ANG); cxs,cys=es.width/2,es.height/2; dx,dy=gx-cxs,gy-cys
    rx=cxs+dx*math.cos(t)-dy*math.sin(t); ry=cys+dx*math.sin(t)+dy*math.cos(t); rx+= (r.width-es.width)/2; ry+=(r.height-es.height)/2
    # punho esquerdo (tela): o mais baixo à esquerda do corpo
    ca=np.array(corpo)[...,3]>0; H,Wc=ca.shape; sub=ca[int(H*.7):, :Wc//2]; yy,xx=np.nonzero(sub); fx=xx.mean(); fy=int(H*.7)+yy.mean()
    S=1600; can=Image.new('RGBA',(S,S),(0,255,0,255)); ox,oy=(S-Wc)//2, 300
    can.alpha_composite(r,(int(ox+fx-rx),int(oy+fy-ry+10))); can.alpha_composite(corpo,(ox,oy))
    m=np.array(can.convert('RGB')); can.convert('RGB').save(f'orc_{nome}_cima.png'); can.convert('RGB').resize((400,400)).save(f'v_{nome}.png')
