"""Mapa grande (S4): se uma árvore cobre a estátua do anjo (é onde o herói nasce), muda a estátua para a clareira livre mais perto. python3 anjolivre.py <mapa> [...]"""
import json,sys,os,numpy as np
from scipy.ndimage import label
def rua(j,n):   # estrada em células de 32 px, para o jogo não pôr nada em cima
    f=f'estr/{n}.npy'
    if not os.path.exists(f): return None
    d=np.load(f).astype(float); h,w=d.shape[0]//4,d.shape[1]//4; q=d[:h*4,:w*4].reshape(h,4,w,4).min((1,3))<1.25; j['rua']=''.join('1' if v else '0' for v in q.ravel()); j['ruaw']=w; return d
def anjolivre(j,n=''):
    if not j.get('anjo') or j.get('off'): rua(j,n); return 0
    a,b=j['anjo']; g=j['g']; gw=j['gw']; A=np.array(list(j['mask'])).reshape(-1,gw)=='1'; P=[p for p in j['pecas'] if len(p)<8 or p[7]!='anjo']
    def cobre(a,b,x=90): return sum(max(0,min(p[2]+p[4],a+x)-max(p[2],a-x))*max(0,min(p[3]+p[5],b+95)-max(p[3],b-120)) for p in P if p[6]>b+10)/(2*x*215)
    dr=rua(j,n); narua=lambda x,y:dr is not None and dr[max(0,int(y-40)//8):int(y+40)//8+1,max(0,int(x-64)//8):int(x+64)//8+1].min()<1.2
    if cobre(a,b)<.06 and not narua(a,b): return 0
    A[int((b-36)//g):int((b+36)//g)+1,int((a-42)//g):int((a+42)//g)+1]=True
    L,_=label(A); i=j['inicio']; k=L[int(i[1]//g),int(i[0]//g)]; best=None; lim=[v[:2] for v in j['entradas'].values()]+[p[:2] for p in j['portas']]
    for y in range(300,j['h']-300,24):
        for x in range(300,j['w']-300,24):
            d=(x-a)**2+(y-b)**2
            if best and d>=best[0]: continue
            r=L[(y-60)//g:(y+90)//g,(x-110)//g:(x+110)//g]
            if (r!=k).any() or cobre(x,y,110)>0 or narua(x,y) or any(abs(p[2]+p[4]/2-x)<p[4]/2+80 and p[3]+p[5]>y-60 and p[3]<y+60 for p in P) or any((x-u)**2+(y-v)**2<230**2 for u,v in lim): continue
            best=(d,x,y)
    if not best: return -1
    _,x,y=best; A[int((y-36)//g):int((y+30)//g)+1,int((x-40)//g):int((x+40)//g)+1]=False
    j['mask']=''.join('1' if v else '0' for v in A.ravel()); j['luz']=[[l[0]+x-a,l[1]+y-b,l[2]] if abs(l[0]-a)<20 and abs(l[1]-b)<90 else l for l in j['luz']]
    for p in j['pecas']:
        if len(p)>7 and p[7]=='anjo': p[2]+=x-a; p[3]+=y-b; p[6]+=y-b
    j['anjo']=[x,y]; j['inicio']=[x,y+45]; return [round(_**.5),x,y]
if __name__=='__main__':
    for n in sys.argv[1:]:
        j=json.load(open(n+'.json')); r=anjolivre(j,n); print(n,r)
        rua(j,n); json.dump(j,open(n+'.json','w'))
