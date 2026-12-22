import json
from pix import *
IW=852
def pintar(A,LZ,I,n=40):
    a=A[...,:3]; PL=Image.fromarray(a[::3,::3]).quantize(n,method=Image.Quantize.MEDIANCUT,kmeans=2); pal=np.array(PL.getpalette()[:n*3]).reshape(-1,3); vivas=np.array([(255,150,50),(90,220,230),(226,232,246),(255,214,110)]); pal=np.concatenate([pal,vivas]).astype(np.uint8); PP_=Image.new('P',(1,1)); PP_.putpalette(pal.ravel().tolist()+[0]*(768-pal.size)); ix=np.array(Image.fromarray(a).quantize(palette=PP_,dither=0)); ix=np.minimum(ix,len(pal)-1)
    B=blocos(ix,IW,4)[...,0]; cont=np.stack([(B==k).sum(-1) for k in range(len(pal))],-1); from scipy import ndimage as N
    cont=np.stack([N.uniform_filter(cont[...,k].astype(float),3)+cont[...,k]*.55 for k in range(len(pal))],-1); id_=cont.argmax(-1); lu=N.gaussian_filter(N.median_filter(blocos(LZ[...,:3].astype(float),IW,4).mean((2,3))/255,3),.6); t=(lu>.30).astype(int)+(lu>.52)+(lu>.86); J=I[2::4,2::4].astype(int); d=np.zeros(t.shape,bool)
    for ax in (0,1): e=np.abs(J-np.roll(J,1,ax))[...,:3].sum(-1)>60; d|=e
    d[0]=d[:,0]=False; br=np.isin(id_,range(len(pal)-4,len(pal))); t=np.where(br,2+(lu>.5),t); R=np.stack([rampa(c) for c in pal]); o=R[id_,t]; o[d]=R[id_[d],0]*.62+np.array((20,14,40))*.38; return o.clip(0,255).astype(np.uint8)
def red(im,k):
    a=np.array(im).astype(float); h,w=a.shape[0]//k,a.shape[1]//k; b=a.reshape(h,k,w,k,4).transpose(0,2,1,3,4).reshape(h,w,k*k,4); return b.mean(2)

z=np.load('/tmp/ce.npz'); q=pintar(z['A'],z['L'],z['I']); Image.fromarray(q).save('fundo.png'); f=np.array(Image.open('frente.png').convert('RGBA')); j=json.load(open('cena.json'))
for x,y,X,Y,W,H,*_ in j['pecas']: f[y:y+H,x:x+W,:3]=q[Y:Y+H,X:X+W]
f[f[...,3]==0]=0; Image.fromarray(f).save('frente.png'); print('OK limpa',len(np.unique(q.reshape(-1,3),axis=0)))
Image.fromarray(q[120:420,220:700]).resize((1440,900),0).save('/tmp/z.png')
