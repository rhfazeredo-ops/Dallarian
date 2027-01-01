"""Junta os quadros de cada monstro numa folha de índices: pv_m_<nome>.webp + t/<nome>.json. python3 junta5.py <nome> [...]; 'tabela' escreve feras_t.js e acerta CEL."""
import sys,os,json,math,base64,numpy as np; from PIL import Image; import imagequant
from scipy.ndimage import distance_transform_edt as Ed,median_filter,binary_dilation,minimum_filter,maximum_filter
B='/home/claude/mobs5/'; Q=B+'q/'; M='/home/claude/mundo40/'; os.makedirs(B+'t',exist_ok=True); os.chdir(B)
NIV=(0,.5,1.); IDC=np.array([(NIV[a],NIV[b],NIV[c]) for a in range(3) for b in range(3) for c in range(3)][1:])*255
s=open(M+'cores.js').read(); CO,_=json.JSONDecoder().raw_decode(s[s.index('{'):]); CEL,_=json.JSONDecoder().raw_decode(s[s.index('CEL=')+4:])
FIX=dict(couro=(124,78,50),aco=(176,184,208),ouro=(224,172,66),palha=(232,200,112),olho=(40,34,48),branco=(240,238,232),madeira=(126,84,52),boca=(170,90,80),escuro=(42,36,48),osso=(238,228,202),dente=(248,238,214))
BICHO=('aracna','mare','tirano','nyxaros','vyrmira','morsa','lobop','mamute','urgoth','cervov','fiandeira','corvorei','ursop','lanterneiro','lanternao','carangelo','serpeo','filhote','caoret','medusa','medusona','verme','couraca','ovado','cavalosem','espadas','mastim','cochicho','seringa','leito','coroa_')
def le(p,i,ay):
    f=f'{p}/{i}'; a=np.array(Image.open(f+'.png').convert('RGBA')); m=np.array(Image.open(f+'_m.png').convert('RGBA')).astype(np.float32); a[a[...,3]<10]=0; ys,xs=np.where(a[...,3]>0)
    if not len(ys): return None
    C=a.shape[0]; x0,x1,y0,y1=xs.min(),xs.max()+1,ys.min(),ys.max()+1; e=[n for n,v in zip('EDCB',(x0==0,x1==C,y0==0,y1==C)) if v]; a=a[y0:y1,x0:x1]; m=m[y0:y1,x0:x1]; return a,m,x0-C/2,y0-ay,e
def classe(m,n):
    k=((m[...,None,:3]-IDC[None,None,:n])**2).sum(-1).argmin(-1); ok=m[...,3]>100; return k[tuple(Ed(~ok,return_distances=False,return_indices=True))] if ok.any() else k
def limpa(a,k):   # tira o granulado da foto (mediana), sem mexer em contorno nem em troca de cor
    liso=(minimum_filter(k,3)==maximum_filter(k,3))&(minimum_filter(a[...,3],3)==255); a=a.copy()
    for _ in range(2):
        for c in range(3): b=median_filter(a[...,c],size=3); a[...,c]=np.where(liso,b,a[...,c])
    return a
def junta(b):
    chefe=b.startswith('ch_'); r=b[3:] if chefe else b; fera=os.path.exists(f'/home/claude/mobs5/ehfera/{b}'); F={}; nomes=[]; cor={}; cort=set(); K=None
    for p,base in((Q+b,0),(Q+b+'_i',11)):
        if not os.path.exists(p+'/cl.json'): continue
        J=json.load(open(p+'/cl.json')); K=K or J['KR']; assert K==J['KR']; g=J.get('gente'); ay=(J['ay'] if g else pe(b,J['PX'])+(max(0,J['PX']-CEL[b][0])/2 if b in CEL else 0))*K
        for c in J['cl']:
            if c not in nomes: nomes.append(c); cor[c]=list((FIX|CO.get(b.replace('_g',''),{})).get(c,(200,200,200)) if g else J['cor'].get(c) or (200,200,200))
        mp=np.array([nomes.index(c) for c in J['cl']])
        for f in os.listdir(p):
            if not f.endswith('_m.png'): continue
            n=int(f.split('_')[0]); q,d=divmod(n,8); q=q+base if base else q if q<11 else q+4 if not g else q
            v=le(p,n,ay)
            if v: a,m,ox,oy,e=v; cort|={(q,x) for x in e}; k=classe(m,len(J['cl'])); a=limpa(a,k); F[q*8+d]=(a,mp[k],int(round(ox)),int(round(oy)))
            if v and G[b]=='m' and any(os.path.exists(f'{p}/{n}_{s}.png') for s in 'fw'):   # cópia só com o que passa na frente do cavaleiro
                Z_=[np.array(Image.open(f'{p}/{n}_{s}.png').convert('RGBA')) for s in 'fw' if os.path.exists(f'{p}/{n}_{s}.png')]; z=Z_[0]; z[(Z_[-1][...,0]>127)&(Z_[-1][...,3]>40)]=255; C=z.shape[0]; x0,y0=int(round(ox+C/2)),int(round(oy+ay)); z=z[y0:y0+a.shape[0],x0:x0+a.shape[1]]; w_=(z[...,0]>127)&(z[...,3]>40); w_=binary_dilation(w_)&(a[...,3]>0)
                if w_.any(): b_=a.copy(); b_[~w_]=0; ys,xs=np.where(w_); s_=np.s_[ys.min():ys.max()+1,xs.min():xs.max()+1]; F[(11+q)*8+(0,1,7,2,3,5,6).index(d)]=(b_[s_],mp[k][s_],int(round(ox))+int(xs.min()),int(round(oy))+int(ys.min()))
    # caído: as mesmas trocas de direção da receita (de lado parecia em pé)
    if G[b]=='c':
        if r not in BICHO or r in('cervov','caoret','couraca','cavalosem','mastim'):
            for d,o in((6,7),(2,3),(5,7))[:3 if r in('cavalosem','mastim') else 2]: F[80+d]=F[80+o]
        if r in('lanterneiro','lanternao','filhote','ovado'):
            for d,o in((6,2),(5,3),(7,1)): a,k,x,y=F[80+o]; F[80+d]=(a[:,::-1],k[:,::-1],-x-a.shape[1],y)
    uni={}
    for n,f in F.items(): uni.setdefault(id(f[0]),f)
    L=sorted(uni.values(),key=lambda f:-f[0].shape[0]); ar=sum((f[0].shape[1]+1)*(f[0].shape[0]+1) for f in L); W=int(max(max(f[0].shape[1] for f in L)+1,min(4096,(ar*1.04)**.5))); x=y=al=0; pos={}
    for f in L:
        h,w=f[1].shape
        if x+w>W: x=0; y+=al+1; al=0
        pos[id(f[0])]=(x,y); x+=w+1; al=max(al,h)
    H=y+al; c4=np.zeros((H,W,4),np.uint8); cl=np.zeros((H,W),np.int16)
    for f in L: X,Y=pos[id(f[0])]; h,w=f[1].shape; c4[Y:Y+h,X:X+w]=f[0]; cl[Y:Y+h,X:X+w]=f[1]
    v=c4[...,3]>0; us=[c for c in range(len(nomes)) if (v&(cl==c)).any()]; n=np.array([(v&(cl==c)).sum() for c in us],float)**.45; n=np.maximum(4,np.floor(n/n.sum()*(120-4*len(us)))+3).astype(int); ix=np.zeros((H,W),np.uint8); P=[[0]*5]
    while 1+n.sum()>200: n[n.argmax()]-=1
    for c,m in zip(us,n):
        s_=v&(cl==c); px=c4[s_]; p2=np.zeros((1024*((len(px)+1023)//1024),4),np.uint8); p2[:len(px)]=px; p2[len(px):]=px[0]; im=imagequant.quantize_pil_image(Image.fromarray(p2.reshape(-1,1024,4)),dithering_level=0,max_colors=int(max(2,m)),max_quality=100); a=np.array(im).ravel()[:len(px)]; pal=np.array(im.convert('RGBA')).reshape(-1,4)[:len(px)]; u,fi=np.unique(a,return_index=True); T=np.zeros(256,np.uint8)
        for w_,i in zip(u,fi): T[w_]=len(P); P.append([*map(int,pal[i]),c])
        ix[s_]=T[a]
    assert len(P)<=256; im=Image.fromarray(ix,'L').convert('RGB'); npg=math.ceil(W*H/7e6); hp=math.ceil(H/npg); tam=0; [os.remove(M+f) for f in os.listdir(M) if f.startswith(f'pv_m_{b}~')]   # folha grande sai em pedaços: o celular abre um por vez
    for i in range(npg): f=M+f'pv_m_{b}'+(f'~{i}' if i else '')+'.webp'; im.crop((0,i*hp,W,min(H,i*hp+hp))).save(f,lossless=True,quality=60,method=4); tam+=os.path.getsize(f)
    col=(22 if G[b]=='m' else 21) if any(k>=15*8 for k in F) or G[b]=='m' else 15; q=[]
    for k in range(col*8): f=F.get(k); q+=[*pos[id(f[0])],f[1].shape[1],f[1].shape[0],f[2],f[3]] if f else [0]*6
    t=dict(k=K,n=nomes,c=[cor[c] for c in nomes],p=base64.b64encode(np.array(P,np.uint8).tobytes()).decode(),q=q)
    if col==21: t['h']=1
    if col==22: t['m']=1
    if npg>1: t['g']=npg
    json.dump(t,open(f'{B}t/{b}.json','w'),separators=(',',':')); falta=[] if G[b]=='m' else [k for k in range((11 if not os.path.exists(Q+b+'_i') and G[b]!='g' else 15)*8) if k not in F]; print(b,W,H,len(P),tam//1000,'KB',npg,'fl','CORTADO %s'%sorted(cort) if cort else '','FALTA %s'%falta[:5] if falta else '',flush=True)
def pe(b,PX):   # linha do pé na célula original
    if b.startswith('mt_'): return 135
    k=b if b in PES else b.replace('_g',''); return CEL[b][2] if b in CEL else PES[k]
PES={}
G={}
for l in open(B+'filam.txt'): n,c=l.strip().split('|'); G[n]='m' if 'monta' in c else 'f'
for l in open(B+'fila.txt'):
    n,c=l.strip().split('|'); G[n]='c' if c.startswith('chefes') else 'f'
for n in 'bandido bandida bruto arqueiro feiticeiro cultista cavaleiro capitao esqueleto mumia espantalho kobold draconato lobisomem rei rainha'.split(): G[n]=G[n+'_g']='g'
if __name__=='__main__':
    if sys.argv[1]=='tabela':
        T={f[:-5]:json.load(open(B+'t/'+f)) for f in sorted(os.listdir(B+'t'))}; ce={}
        for b in T:
            if G[b]=='g': J=json.load(open(Q+b+'/cl.json')); c=round(J['PX']); ce[b]=[c,11,round(J['ay'])]; ce[b+'_i']=[c,4,round(J['ay'])]
            elif b+'_i' not in CEL and os.path.exists(Q+b+'_i/cl.json'): ce[b+'_i']=[CEL[b][0],4,CEL[b][2]]
        open(M+'feras_t.js','w').write('// Feito por mobs5/junta5.py: quadros, classes e paleta de cada monstro low poly.\nconst FRT='+json.dumps(T,separators=(',',':'))+';\nObject.assign(CEL,'+json.dumps(ce,separators=(',',':'))+');\n'); print(len(T),'monstros',os.path.getsize(M+'feras_t.js')//1000,'KB')
    else: [junta(b) for b in sys.argv[1:]]
