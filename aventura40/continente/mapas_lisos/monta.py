"""Junta tudo de um mapa: folhas de peças, sombra, chão, flores e o json do jogo. python3 n3/monta.py lista (só grava a lista da natureza) | python3 n3/monta.py <mapa>..."""
import json,sys,os,random,math,glob,numpy as np,rectpack; from PIL import Image
D='/home/claude/mundo40/'; N=D+'n3/'; sys.path.append(N); Image.MAX_IMAGE_PIXELS=None
NEV={'geleira','picos','cume','geada','serpes','tundra','ultima_chama','skarn','costa_ossos','aurora','vidrofrio','lagofundo','velmor','joelhos','tronob'}
TIR=json.load(open(N+'tirados.json')); IGN=('tro','cap','fl0','fl1','fl2','fl3','pre','mad','mae','ped2')
BASE={'caldeira':3,'garganta':3}
def nat(q,m,i):
    """peça de natureza -> chave da arte nova"""
    R=random.Random(f'{m}{i}'); P=[p for p in q['m'] if not p.startswith(IGN)]; t=q['nat']
    if t=='arv':
        if 'pin' in P: return f'pin:pin:{R.choice((0,0,1,2))}'+('*n' if 'neve' in P or m in NEV else '')
        p=[x for x in P if x not in('neve','musgo2')][0]
        if p in('f1','f2') and m not in('mata','bosque') and R.random()<.09: return f'betula:x:{R.randrange(2)}'
        if p=='f1' and R.random()<.45: p='f2'
        return f'arv:{p}:{R.choice((0,0,1,1,2,2,3,4,4))}'
    if t=='moita': p=[x for x in P if x!='musgo2'][0]; return f'moita:{p}:{R.choice((0,0,1,2) if p in("f1","f2") else (0,0,1,3))}'
    if t=='tronco': p=[x for x in P if x in('seca','cin','quei')] or ['seca']; return f'tronco:{p[0]}:{R.randrange(3)}'
    if t=='rocha': p=[x for x in P if x!='musgo2'] or ['ped']; w=q['w']; pp='@'+m if p[0]=='ped' and BASE.get(m)==3 else p[0]; return f'rocha:{pp}:{0 if w<105 else 1 if w<150 else 2}'+('*n' if m in NEV and p[0]=='ped' else '')
def deco(m,b): return ['capim:%s:%d'%(m,k) for k in range(4)]+['flor:%s:%d'%(m,k) for k in range(4)]+['cogu:x:0','cogu:x:1','pedrinha:%s:0'%m,'pedrinha:%s:1'%m] if b==1 else ['pedrinha:%s:%d'%(m,k) for k in range(3)]+(['capim:%s:0'%m,'capim:%s:1'%m] if b==3 else [])
def base(m):
    import chao; c=chao.chao(m); I=np.array(Image.open(D+f'n3_{m}_c.webp').convert('RGB')).astype(float); a,b=c['q']; q=I[:b,:a].reshape(-1,3); r=I[:b,a:].reshape(-1,3); return c,np.median(q,0),np.median(r,0)
def lista():
    K=set(); T={}
    for f in sorted(glob.glob(N+'ped/*.json')):
        m=os.path.basename(f)[:-5]; d=json.load(open(f)); conserta(m,d,json.load(open(N+f'orig/{m}.json'))); T.update({k:v for k,v in d['csm'].items() if k not in T}); c,co,cr=base(m); BASE[m]=c['base']; json.dump(dict(c=c,co=co.tolist(),cr=cr.tolist()),open(N+f'chao/{m}.json','w')); T['@'+m]=[co.tolist(),cr.tolist(),co.tolist()]
        for i,q in d['ped'].items():
            if 'nat' in q: K.add(nat(q,m,i))
        K|=set(deco(m,c['base']))
    json.dump(dict(tons=T,chaves=sorted(K)),open(N+'nat/lista.json','w')); print(len(K),'artes de natureza')
def carrega(k,ME):
    f=N+'nat/'+k.replace(':','_').replace('*','_n'); return Image.open(f+'.png').convert('RGBA'),Image.open(f+'_s.png'),ME[k]
def folhas(L,W0=2048,H0=2048):   # L={chave:imagem} -> [(folha,...)], posição {chave:(folha,x,y,w,h)}
    out=[]; pos={}; rest=dict(L)
    while rest:
        W=max(W0,max(i.width for i in rest.values())+4); H=max(H0,max(i.height for i in rest.values())+4); pk=rectpack.newPacker(rotation=False,pack_algo=rectpack.MaxRectsBssf,sort_algo=rectpack.SORT_AREA); pk.add_bin(W,H); ks=list(rest)
        for n,k in enumerate(ks): pk.add_rect(rest[k].width+4,rest[k].height+4,n)
        pk.pack(); R=pk.rect_list(); Y=max(r[2]+r[4] for r in R); X=max(r[1]+r[3] for r in R); F=Image.new('RGBA',(X,Y))
        for _,x,y,w,h,n in R: F.paste(rest[ks[n]],(x+2,y+2)); pos[ks[n]]=(len(out),x+2,y+2,w-4,h-4)
        out.append(F); [rest.pop(ks[r[5]]) for r in R]
    return out,pos
def limpa(im): a=np.array(im); a[a[...,3]<6]=0; a[a[...,3]>249,3]=255; return Image.fromarray(a)
def conserta(m,d,J):   # peça do json sem par na receita (o sorteio mudou): natureza e coisas repetidas ganham arte pela medida do recorte antigo
    V=[i for i,q in d['ped'].items() if 'velho' in q]
    if not V: return
    import pickle; B=pickle.load(open(N+f'bruto/{m}.pkl','rb'))['pecas']; R=random.Random(m+'c'); L=None
    for i in V:
        p=J['pecas'][int(i)]; n=p[7]; C=[q for q in B if q['n']==n]
        if n in('arv','moita','tronco','rocha') and C: ms=[x.split('~')[0].split('.')[0] for x,c in R.choice(C)['m'] if c]; c_=p[2]+p[4]/2; c_=p[2]+p[4]-120 if p[2]==0 and n=='arv' and p[4]<200 else p[2]+120 if p[2]+p[4]>=J['w'] and n=='arv' and p[4]<200 else c_; d['ped'][i]=dict(nat=n,m=sorted(set(ms)),x=c_,w=p[4] if p[4]>150 or n!='arv' else 240)
        else:
            L=L or [json.load(open(f)) for f in glob.glob(N+'lib/*.json')]; Q=[v for v in L if v['id'].split('_')[0]==n]
            if Q and n not in('enfeite','congelado','casa'): v=min(Q,key=lambda v:abs(math.log(p[4]*p[5]/v['w']/v['h']))+abs(math.log(p[4]/p[5]*v['h']/v['w']))+.3*R.random()); d['ped'][i]=dict(lib=v['id'],s=round(max(.7,min(1.3,p[4]/v['w'])),3),r=[p[2],p[3],p[2]+p[4],p[3]+p[5]])
def monta(m):
    d=json.load(open(N+f'ped/{m}.json')); J=json.load(open(N+f'orig/{m}.json')); C=json.load(open(N+f'chao/{m}.json')); c=C['c']; BASE[m]=c['base']; ME={}
    for f in glob.glob(N+'nat/medida*.json'): ME.update(json.load(open(f)))
    W,H=J['w'],J['h']; SO=np.zeros((-(-H//3),-(-W//3)),np.uint8); IM={}; col=[]; fora=set(TIR[m]['fora']); LI={}
    def estampa(M,x,y,s=1):   # sombra M (1 px = 1 un) com canto em x,y
        w,h=max(1,round(M.width*s/3)),max(1,round(M.height*s/3)); a=np.array(M.resize((w,h),Image.BILINEAR)); X,Y=round(x/3),round(y/3); x0,y0=max(0,-X),max(0,-Y); a=a[y0:max(0,SO.shape[0]-Y),x0:max(0,SO.shape[1]-X)]
        if a.size and Y<SO.shape[0] and X<SO.shape[1]: q=SO[max(0,Y):max(0,Y)+a.shape[0],max(0,X):max(0,X)+a.shape[1]]; np.maximum(q,a,out=q)
    def libq(k):
        if k not in LI: LI[k]=json.load(open(N+f'lib/{k}.json')); IM[k]=limpa(Image.open(N+f'lib/{k}.png'))
        return LI[k]
    R=random.Random(m); P=[]; VEL=None
    conserta(m,d,J)
    for i,p in enumerate(J['pecas']):
        q=d['ped'].get(str(i))
        if i in fora or q is None: P.append(('fora',p)); continue
        if 'nat' in q:
            k=nat(q,m,i); im,sh,me=carrega(k,ME) if k not in IM else (IM[k],carrega(k,ME)[1],ME[k]); IM[k]=IM.get(k) or limpa(im); w=me[0]/2.5; s=max(.80,min(1.20,q['w']/w)) if q['nat']!='rocha' else max(.85,min(1.25,q['w']/w)); s=round(s*(.97+.06*R.random()),2); x=q['x']-me[2]/2.5*s; y=p[6]-me[3]/2.5*s; estampa(sh,q['x']+me[4]*s,p[6]+me[5]*s,s); P.append((k,x,y,s,p)); continue
        if 'velho' in q:
            if VEL is None: o=N+f'velho/{m}'; VEL=Image.open(D+f'{m}_f00.png')
            j=J; T=j['tl']; cr=Image.new('RGB',(p[4],p[5]))
            for b in range(T[1]):
                for a in range(T[0]):
                    if a*T[2]<p[2]+p[4] and (a+1)*T[2]>p[2] and b*T[3]<p[3]+p[5] and (b+1)*T[3]>p[3]: cr.paste(Image.open(D+f'{m}_f{b}{a}.png').convert('RGB'),(a*T[2]-p[2],b*T[3]-p[3]))
            pg=p[1]//2000; mk=Image.open(D+f'{m}_m{pg}.png').convert('RGBA').getchannel('A').crop((p[0],p[1]-pg*2000,p[0]+p[4],p[1]-pg*2000+p[5])); cr.putalpha(mk); k=f'velho{i}'; IM[k]=cr.resize((round(p[4]*2.5),round(p[5]*2.5)),Image.NEAREST); P.append((k,p[2],p[3],1,p)); continue
        v=libq(q['lib']); s=q['s']; r=q['r']; X0,Y0=(r[0]+r[2])/2,r[3]; dx,dy=0,0
        if p[7]=='anjo': pass
        estampa(Image.open(N+f"lib/{q['lib']}_s.png"),X0+v['sx']*s,Y0+v['sy']*s,s); P.append((q['lib'],X0+v['dx']*s,Y0+v['dy']*s,s,p))
    FO,pos=folhas(IM); n3=[]
    for q in P:
        if q[0]=='fora': p=q[1]; n3.append(p[:8]); continue
        k,x,y,s,p=q; f,a,b,w,h=pos[k]; w2,h2=w/2.5*s,h/2.5*s; e=[round(a/2.5,1),round(b/2.5,1),round(x,1),round(y,1),round(w2,2),round(h2,2),p[6],p[7],f'n3_{m}_{f}']; s!=1 and e.append(s); n3.append(e)
    for f in glob.glob(D+f'n3_{m}_[0-9].webp'): os.remove(f)
    for i,F in enumerate(FO): F.save(D+f'n3_{m}_{i}.webp',quality=88,method=5,alpha_quality=95)
    # peças que o jogo põe por cima (templo, estátua): sombra própria, se houver
    for p in TIR[m]['novas']:
        f=N+f"soltas/{p[8]}_{p[0]}.png"
        if os.path.exists(f): e=json.load(open(f[:-4]+'.json')); estampa(Image.open(f),p[2]+e[0],p[3]+e[1])
    Image.fromarray(np.array(Image.fromarray(SO))).save(D+f'n3_{m}_s.webp',quality=70,method=6)
    # flores, capim, pedrinhas e o que fica deitado no chão
    dd=np.array(Image.open(D+f'n3_{m}_d.png')).astype(float); di=(dd-128)/.7; Z={}; K=deco(m,c['base']); [Z.__setitem__(k,limpa(carrega(k,ME)[0])) for k in K]; ch=[]
    for q in d['ch']: v=libq(q['lib']); Z[q['lib']]=IM[q['lib']] if q['lib'] in IM else limpa(Image.open(N+f"lib/{q['lib']}.png")); s=q['s']; r=q['r']; ch.append((q['lib'],(r[0]+r[2])/2+v['dx']*s,r[3]+v['dy']*s,s))
    ZF,zp=folhas(Z,1024,4096); ZF,zp=(ZF,zp) if len(ZF)==1 else folhas(Z,2600,4096); assert len(ZF)==1,[f.size for f in ZF]; ZF[0].save(D+f'n3_{m}_z.webp',quality=90,method=6,alpha_quality=95); ix={k:i for i,k in enumerate(zp)}; dz=[[*zp[k][1:],*( [round(ME[k][2]/2.5,1),round(ME[k][3]/2.5,1)] if k in ME else [0,0])] for k in zp]
    from scipy.ndimage import gaussian_filter as G; rg=np.random.default_rng(sum(map(ord,m))); h6,w6=di.shape[:2]; no=[(lambda a:(a-a.min())/(np.ptp(a)+1e-6))(G(rg.random((h6,w6)),s)) for s in(22,9,12)]; de=[]; B=c['base']; ps=30 if B==1 else 44; rua=J.get('ruaw')
    pos_=lambda n,L:L[min(len(L)-1,int(n*len(L)))]
    for y in range(12,H-8,ps):
        for x in range(8,W-8,ps):
            X=x+(rg.random()-.5)*ps*.95; Y=y+(rg.random()-.5)*ps*.95; j,i=min(h6-1,max(0,int(Y/6))),min(w6-1,max(0,int(X/6))); a=di[j,i]; u,v,t=rg.random(3)
            if a[1]>-26 or a[2]>-12: continue
            if a[0]>-14:
                if u<.018 and a[0]>8: de+=[ix[pos_(v,[k for k in K if k[:3]=='ped'])],round(X),round(Y)]
                continue
            if B==1: k=pos_(v,K[4:8]) if no[1][j,i]>.54 and u<.46 else None; k=k and (K[4:8][int(no[2][j,i]*7.9)%4] if t<.75 else k); k=k or (K[8+(v<.4)] if no[0][j,i]>.6 and u<.02 else pos_(v,K[:4]) if u<.26+.36*no[0][j,i] else pos_(v,K[10:12]) if u>.985 else None)
            else: k=pos_(v,[q for q in K if q[:3]=='ped']) if u<.06 else pos_(v,[q for q in K if q[:3]=='cap']) if B==3 and u<.06+.12*no[0][j,i]**2 else None
            if k: de+=[ix[k],round(X),round(Y)]
    out={k:v for k,v in J.items() if k not in('mk','pecas')}   # o 'tl' fica: o jogo usa para saber que o mapa é grande (monstros, estábulo, mapa local); out['pecas']=n3; m=='caldeira' and out.__setitem__('tipoagua','lava'); out['n3']=dict(b=B,q=c['q'],fo=list(range(len(FO))),z=1,dz=dz,de=de,ch=[[ix[k],round(x,1),round(y,1),s] for k,x,y,s in ch]); json.dump(out,open(D+m+'.json','w'),separators=(',',':'),ensure_ascii=False)
    t=sum(os.path.getsize(f) for f in glob.glob(D+f'n3_{m}_*')); print(m,'folhas',[f.size for f in FO],'flores',len(de)//3,'peso',round(t/1e6,2),'MB',round(sum(f.width*f.height for f in FO)*4/1e6),'MB na memória',flush=True)
if __name__=='__main__':
    os.makedirs(N+'chao',exist_ok=True); os.makedirs(N+'soltas',exist_ok=True)
    if sys.argv[1]=='lista': lista()
    else: [monta(m) for m in sys.argv[1:]]
