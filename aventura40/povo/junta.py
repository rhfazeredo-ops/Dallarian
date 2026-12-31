# junta os quadros em folhas de índice (1 byte por ponto): pv_<tipo>.png + povo_t.js (paleta com a classe de cada cor e o lugar de cada quadro)
import sys; sys.path.insert(0,'/home/claude/povo5'); from pinta import *; import os,base64,json,imagequant
M='/home/claude/mundo40/'; Q='/home/claude/povo5/q/'; CLP=dict(parado=4,andar=8,falar=6); K=2.5; T={}; tot=0
TIP=[t for t in sorted(os.listdir(Q)) if len(sys.argv)<2 or t in sys.argv[1:]]
for t in TIP:
    F=[]
    for n,q in CLP.items():
        for i in range(q):
            for d in range(8):
                f=f'{Q}{t}/{n}_{i}_{d}'
                if not os.path.exists(f+'_m.png'): assert n=='falar' and 'guarda' in t,f; continue
                a=np.array(Image.open(f+'.png').convert('RGBA')); a[a[...,3]<10]=0; k,ok=classe(f+'_m.png'); k=enche(k,ok); ys,xs=np.where(a[...,3]>0); x0,x1,y0,y1=xs.min(),xs.max()+1,ys.min(),ys.max()+1; C=a.shape[0]; assert x0>0 and y0>0 and x1<C and y1<C,('cortado',f); F.append((n[0]+f'{i}_{d}',a[y0:y1,x0:x1],k[y0:y1,x0:x1],int(x0-C/2),int(y0-round(C*.66))))
    F.sort(key=lambda f:-f[1].shape[0]); ar=sum((f[1].shape[1]+1)*(f[1].shape[0]+1) for f in F); W=int(max(700,min(2048,(ar*1.05)**.5))); x=y=al=0; pos=[]
    for f in F:
        h,w=f[2].shape
        if x+w>W: x=0; y+=al+1; al=0
        pos.append((x,y)); x+=w+1; al=max(al,h)
    H=y+al; cor=np.zeros((H,W,4),np.uint8); cl=np.zeros((H,W),int); qd={}
    for f,(X,Y) in zip(F,pos): h,w=f[2].shape; cor[Y:Y+h,X:X+w]=f[1]; cl[Y:Y+h,X:X+w]=f[2]; qd[f[0]]=[X,Y,w,h,f[3],f[4]]
    v=cor[...,3]>0; us=[c for c in range(20) if (v&(cl==c)).sum()>0]; n=np.array([(v&(cl==c)).sum() for c in us],float)**.45; n=np.maximum(4,np.floor(n/n.sum()*(250-4*len(us)))+3).astype(int); ix=np.zeros((H,W),np.uint8); P=[[0,0,0,0,0]]
    while 1+n.sum()>255: n[n.argmax()]-=1
    for c,m in zip(us,n):
        s=v&(cl==c); px=cor[s]; L=int(math.ceil(len(px)**.5)) if False else 1024; p2=np.zeros((L*((len(px)+L-1)//L),4),np.uint8); p2[:len(px)]=px; p2[len(px):]=px[0]; im=Image.fromarray(p2.reshape(-1,L,4)); q=imagequant.quantize_pil_image(im,dithering_level=0,max_colors=int(max(2,m)),max_quality=100); a=np.array(q).ravel()[:len(px)]; pal=np.array(q.convert('RGBA')).reshape(-1,4)[:len(px)]; u=np.unique(a); mp={w:len(P)+i for i,w in enumerate(u)}
        for w in u: P.append([*map(int,pal[np.argmax(a==w)]),c])
        ix[s]=np.vectorize(mp.get)(a)
    assert len(P)<=256; Image.fromarray(ix,'L').convert('RGB').save(M+f'pv_{t}.webp',lossless=True,quality=100,method=6); sz=os.path.getsize(M+f'pv_{t}.webp'); tot+=sz; T[t]=dict(q=qd,p=base64.b64encode(np.array(P,np.uint8).tobytes()).decode(),f=int('f0_0' in qd)); print(t,W,H,len(P),sz//1000,'KB',flush=True)
if len(sys.argv)<2: open(M+'povo_t.js','w').write('// Feito por povo5/junta.py: quadros e paleta de cada morador low poly. Folha pv_<tipo>.png guarda o número da cor, não a cor.\nconst PVT='+json.dumps(T,separators=(',',':'))+';\n'); print('total',tot//1000,'KB')
