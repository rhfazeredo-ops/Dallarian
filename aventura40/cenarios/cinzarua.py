"""caldeira: a estrada do anel sai cor de areia; pinta da cor da estrada do miolo. Rodar uma vez depois do anelg.sh caldeira"""
import numpy as np,json
from PIL import Image
O='/home/claude/mundo40/big/caldeira'; F=np.array(Image.open(O+'_fundo.png').convert('RGB')); H,W=F.shape[:2]; d=np.load('/home/claude/mundo40/estr/caldeira.npy').astype(float); d=np.kron(d,np.ones((8,8)))[:H,:W]; d=np.pad(d,((0,H-d.shape[0]),(0,W-d.shape[1])),constant_values=99)
j=json.load(open(O+'.json')); RI=np.array(Image.open(O+'_frente.png').convert('RGBA')); S=np.zeros((H,W),bool)
for p in j['pecas']:
    m=RI[p[1]:p[1]+p[5],p[0]:p[0]+p[4],3]>90; y,x=max(0,p[3]),max(0,p[2]); m=m[y-p[3]:,x-p[2]:][:H-y,:W-x]; S[y:y+m.shape[0],x:x+m.shape[1]]|=m
r,g,b=[F[...,i].astype(int) for i in range(3)]; K=np.array([.3,.59,.11])
core=F[int(H*.56):int(H*.68),int(W*.475):int(W*.505)].reshape(-1,3); u,c=np.unique(core,axis=0,return_counts=True); pal=u[np.argsort(-c)][:9]; pl=pal@K
sand=(d<3.6)&~S&(r-b>40)&(g-b>17)&(r<222)&(r-g<48); L=F@K; ls=np.percentile(L[sand],[4,50,96]); lu=np.percentile(core@K,[4,60,97])
ox,oy=j['off']; sand[oy:oy+H//2,ox:ox+W//2]=False
t=np.interp(L[sand],ls,np.maximum.accumulate(lu)); F[sand]=pal[np.abs(t[:,None]-pl[None]).argmin(1)]; Image.fromarray(F).save(O+'_fundo.png')
