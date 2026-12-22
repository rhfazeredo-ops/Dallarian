import numpy as np,json
from PIL import Image
a=np.array(Image.open('/tmp/bg.png').convert('RGB')).astype(float); h,w=a.shape[0]//2,a.shape[1]//2; a=a.reshape(h,2,w,2,3).mean((1,3)); b=np.array(Image.open('/tmp/id.png').convert('RGB')).astype(int)[::2,::2]; d=np.zeros((h,w),bool)
for ax in (0,1): d|=np.abs(b-np.roll(b,1,ax)).sum(2)>70
d[0]=d[:,0]=False; a[d]=a[d]*.5+np.array((14,10,30))*.5; u=a.clip(0,255).astype(np.uint8); s=u.max(2).astype(int)-u.min(2); raro=((u[...,2]>150)&(u[...,0]<170))|((u[...,0]>225)&(s>90))|(u.min(2)>150)
print(raro.sum()); am=np.concatenate([u.reshape(-1,3)[::3]]+[u[raro]]*12); P=Image.fromarray(am[:len(am)//500*500].reshape(-1,500,3)).quantize(160,method=Image.Quantize.MEDIANCUT,kmeans=2); q=np.array(Image.fromarray(u).quantize(palette=P,dither=0).convert('RGB')); Image.fromarray(q).save('fundo.png')
f=np.array(Image.open('frente.png').convert('RGBA')); j=json.load(open('cena.json'))
for x,y,X,Y,W,H,*_ in j['pecas']: f[y:y+H,x:x+W,:3]=q[Y:Y+H,X:X+W]
f[f[...,3]==0]=0; Image.fromarray(f).save('frente.png'); Image.fromarray(q[220:470,400:1120]).resize((1440,500),0).save('/tmp/z.png'); print(j['toca'],j['braseiros'],[(p[6:],) for p in j['pecas']][:30])
