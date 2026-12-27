"""Deixa o mapa leve: o recorte das peças vira só uma máscara (a cor sai do próprio chão) e o mapa grande é cortado em ladrilhos.
fatia(n,origem,destino) -> lista de arquivos escritos (sem o .json) e o json novo; None se as peças não forem recorte exato do chão."""
import json,os,sys,numpy as np
from PIL import Image
PG=2000; TW,TH=1134,1080
def salva(a,f):   # até 256 cores: paleta exata
    im=Image.fromarray(a); c=im.getcolors(256)
    if c:
        u=(a[...,0].astype(np.uint32)<<16)|(a[...,1].astype(np.uint32)<<8)|a[...,2]; k,i=np.unique(u,return_inverse=True); q=Image.fromarray(i.reshape(u.shape).astype(np.uint8),'P'); q.putpalette(np.stack([k>>16,k>>8&255,k&255],1).astype(np.uint8).tobytes()); q.save(f,optimize=True)
    else: im.save(f,optimize=True)
def fatia(n,O,J):
    j=json.load(open(O+n+'.json')); F=np.array(Image.open(O+n+'_fundo.png').convert('RGB')); R=np.array(Image.open(O+n+'_frente.png').convert('RGBA')); H,W=F.shape[:2]; P=[p for p in j['pecas'] if len(p)<9]; erro=tot=0; ms=[]
    for p in P:
        sx,sy,x,y,w,h=map(int,p[:6]); a=R[sy:sy+h,sx:sx+w]; m=a[...,3]>127; f=F[y:y+h,x:x+w]
        if f.shape[:2]!=m.shape: return None
        e=int((np.abs(a[...,:3].astype(int)-f).max(-1)[m]>0).sum()); ms.append(m)
        if e<m.sum()*.6 or j.get('off') is None: erro+=e; tot+=int(m.sum())   # prédio que o jogo tira (templo novo no lugar): o chão já foi remendado, o recorte não importa
    if erro>tot*(.0005 if j.get("off") is None else .003): print("erro",n,erro,tot); return None
    # arruma as máscaras em folhas de 2000x2000, sem cortar nenhuma no meio
    od=sorted(range(len(P)),key=lambda i:-ms[i].shape[0]); x=y=lh=pg=0; fo=[]
    for i in od:
        h,w=ms[i].shape
        if w>PG or h>PG: return None
        if x+w>PG: x=0; y+=lh; lh=0
        if y+h>PG: pg+=1; x=y=lh=0
        while len(fo)<=pg: fo.append(np.zeros((PG,PG),bool))
        fo[pg][y:y+h,x:x+w]=ms[i]; P[i][0],P[i][1]=x,y+pg*PG; x+=w; lh=max(lh,h)
    L=[]; alt=[]
    for k,m in enumerate(fo):
        u=np.where(m.any(1))[0]; m=m[:int(u[-1])+1] if len(u) else m[:1]; alt.append(m.shape[0]); q=Image.fromarray(m.astype(np.uint8),'P'); q.putpalette([0]*6); nm=f'{n}_m{k}.png'; q.save(J+nm,transparency=bytes([0,255]),optimize=True,bits=1); L.append(nm)
    j['mk']=alt
    if j.get('anjo') and not any(p[7]=='anjo' for p in j['pecas']): a,b=j['anjo']; j['pecas'].append([0,0,a-105,b-132,210,156,b+20,'anjo'])
    if W>3000 or H>3000:
        c,l=-(-W//TW),-(-H//TH); j['tl']=[c,l,TW,TH]
        for b in range(l):
            for a in range(c): nm=f'{n}_f{b}{a}.png'; salva(F[b*TH:(b+1)*TH,a*TW:(a+1)*TW],J+nm); L.append(nm)
    else: salva(F,J+n+'_fundo.png'); L.append(n+'_fundo.png')
    return L,j
if __name__=='__main__':   # python3 fatia.py <mapa> [...] : de big/ para cá
    for n in sys.argv[1:]:
        r=fatia(n,'big/',''); assert r,n; L,j=r; from anjolivre import anjolivre; print('anjo',anjolivre(j,n)); json.dump(j,open(n+'.json','w'))
        for f in(n+'_fundo.png',n+'_frente.png'):
            if j.get('tl') and os.path.exists(f): os.remove(f)
        print(n,len(L),'arquivos',round(sum(os.path.getsize(f) for f in L)/1e6,2),'MB',j['mk'],j.get('tl'))
