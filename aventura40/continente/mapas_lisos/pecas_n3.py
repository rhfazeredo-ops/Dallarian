"""Dentro do Blender, com o mapa montado (EXTRAI=3): casa cada peça do json do jogo com o objeto 3D, acha ou fotografa a arte lisa dela e grava n3/ped/<mapa>.json. Biblioteca em n3/lib/ (uma arte serve a vários mapas)."""
import os,json,math,glob,hashlib,random,numpy as np,cv2,time,sys
import folhao,cen,bpy; from extrai import malha
from PIL import Image
sys.path.append('/home/claude/mundo40/n3')
D='/home/claude/mundo40/n3/'; U=folhao.U; PP=54; SE,CO=cen.SE,cen.CO
NAT={'arv','moita','tronco','rocha'}                       # vêm do nat5.py
VAR=dict(mesa=(.24,5),cristal=(.4,6),espinho=(.4,4),cacto=(.35,4),palmeira=(.35,4),gcogu=(.35,5),junco=(.5,4),coral=(.4,5),tumulo=(.3,4),menir=(.30,5),costelas=(.3,2),caveira=(.3,2),coluna=(.14,4),trigo=(.08,5),feno=(.25,3),tralha=(.2,4),fogueira=(.12,2),romeiro=(.12,8),velar=(.4,2),muro=(.12,4),barraca=(.06,3),basalto=(.3,3),espadaf=(.3,3))
NEV=lambda m:m in {'geleira','picos','cume','geada','serpes','tundra','ultima_chama','skarn','costa_ossos','aurora','vidrofrio','lagofundo','velmor','joelhos','tronob'}
def sombra(P,F,px=1.0/3*1.0):
    """máscara de sombra do sol em 1 px por unidade de mapa; P em unidades de jogo (54 px)"""
    L=np.array((-.428,-.643,.635)); z=np.maximum(0,P[:,2]); X=(P[:,0]-L[0]/L[2]*z)*PP; Y=-(P[:,1]-L[1]/L[2]*z)*SE*PP; x0,y0=math.floor(X.min())-6,math.floor(Y.min())-6; w,h=int(X.max()-x0)+8,int(Y.max()-y0)+8; M=np.zeros((h,w),np.uint8); I=np.stack([(X-x0)*16,(Y-y0)*16],1).round().astype(np.int32); B=np.zeros_like(M)
    for f in F:
        q=I[f]; cv2.fillConvexPoly(M,q,255,lineType=8,shift=4)
        if P[f,2].max()<.32: cv2.fillConvexPoly(B,q,255,lineType=8,shift=4)
    B=cv2.GaussianBlur(cv2.dilate(B,np.ones((5,5),np.uint8)),(0,0),3); return np.maximum(cv2.GaussianBlur(M,(0,0),1),(B*.8).astype(np.uint8)),x0,y0
def cor_(csm,ms): 
    L=[]
    for m,c in ms:
        if c: k=m.split('~')[0]; t=csm.get(k); L.append((k.split('.')[0],*[int(v)//6 for v in t[1]]) if t else (k.split('.')[0],))
    return sorted(set(L))
def sai(nm,L):
    fo=D+f'orig/{nm}.json'; J=json.load(open(fo if os.path.exists(fo) else f'/home/claude/mundo40/{nm}.json')); fora=set(json.load(open(D+'tirados.json')).get(nm,{}).get('fora',[])); IW,IH,CY=cen.IW,cen.IH,cen.CY; py=lambda y:round(IH/2-(y-CY)*PP*SE); csm=cen.CSM; R=random.Random(nm)
    com=[p for p in L if p['y'] is not None]; cl=lambda r:(max(0,r[0]),max(0,r[1]),min(IW,r[2]),min(IH,r[3])); usados=set(); par=[]
    for i,q in enumerate(J['pecas']):
        c=[(abs((cl(p['r'])[0]+cl(p['r'])[2])/2-q[2]-q[4]/2)+abs(py(p['y'])-q[6])*3,k) for k,p in enumerate(com) if p['n']==q[7] and k not in usados]; m=min(c) if c else (999,0)
        if m[0]<(26 if q[7] not in NAT else 46): usados.add(m[1]); par.append((i,com[m[1]]))
        elif i not in fora: par.append((i,None))
    lib={}
    for f in glob.glob(D+'lib/*.json'):
        try: v=json.load(open(f))
        except Exception: continue
        lib.setdefault(v['k'],[]).append(v)
    ped={}; faz=[]; falta=[]
    def acha(n,k,w,h,b):
        tol,mx=VAR.get(n,(.012,1)); C=[]
        for v in lib.get(k,[])+[f for f in faz if f['k']==k]:
            s=math.sqrt(w*h/(v['w']*v['h'])); a=abs(math.log((w/h)/(v['w']/v['h'])))
            if a<tol*.8 and abs(math.log(s))<tol: C.append((a+abs(math.log(s)),v,s))
        if C and (len(C)>=mx or min(C,key=lambda t:t[0])[0]<tol*.12 and mx==1): t=R.choice(C) if mx>1 else min(C,key=lambda t:t[0]); return t[1],(t[2] if mx>1 else 1)
        return None
    def pede(p,ch=0):
        o=bpy.data.objects[p['o']]; r=p['r']; w,h=r[2]-r[0],r[3]-r[1]; n=p['n']; ms=cor_(csm,p['m']); k=n+'|'+hashlib.md5(json.dumps(ms).encode()).hexdigest()[:10]; q=acha(n,k,w,h,p['b'])
        if q: return dict(lib=q[0]['id'],s=round(q[1],3))
        v=malha(o); X=v[:,0]; Y=v[:,1]*SE+v[:,2]*CO; ident=f"{n}_{k.split('|')[1][:5]}_{hashlib.md5((nm+p['o']).encode()).hexdigest()[:5]}"; f=dict(k=k,id=ident,w=w,h=h,mapa=nm); faz.append(f); f_=(ident,o,(float(X.min()),float(Y.min()),float(X.max()),float(Y.max())),v,r); falta.append((f,f_)); return dict(lib=ident,s=1)
    for i,p in par:
        q=J['pecas'][i]
        if i in fora: continue
        if p is None: ped[i]=dict(velho=1); continue
        if p['n'] in NAT: 
            ms=[m.split('~')[0].split('.')[0] for m,c in p['m'] if c]; ped[i]=dict(nat=p['n'],m=sorted(set(ms)),x=(p['b'][0]+p['b'][3])/2*PP+IW/2,w=p['r'][2]-p['r'][0]); continue
        ped[i]=dict(pede(p),r=p['r'])
    CH=[]
    for p in L:
        if p['y'] is None and p['n'] not in('flores','miudezas','tufos','cogu') and p['r'][2]-p['r'][0]<1700: CH.append(dict(pede(p,1),r=p['r'],n=p['n']))
    t=time.time(); os.makedirs(D+'lib',exist_ok=True)
    LO=[f_[:3] for f,f_ in falta]
    for a in range(0,len(LO),40):
        S=folhao.faz(LO[a:a+40],f'/tmp/fo_{nm}.png',2000,1500)
        for f,(ident,o,bb,v,r) in falta[a:a+40]:
            im,ox,oy=S[ident]; me=o.data; F=[list(q.vertices) for q in me.polygons]; M,sx,sy=sombra(v,F); X0=(v[:,0].min()+v[:,0].max())/2*PP; Y0=-(bb[1])*PP   # âncora: meio embaixo do recorte, em px a partir da origem
            Image.fromarray(im).save(D+f'lib/{ident}.png'); Image.fromarray(M).save(D+f'lib/{ident}_s.png'); f.update(dx=round(float(ox/2.5-X0),2),dy=round(float(oy/2.5-Y0),2),sx=round(float(sx-X0),1),sy=round(float(sy-Y0),1),pw=im.shape[1],ph=im.shape[0]); json.dump(f,open(D+f'lib/{ident}.json','w'))
    ex={k:J[k] for k in('w','h')}; json.dump(dict(ped=ped,ch=CH,csm={k.split('.')[0]:v for k,v in csm.items() if '~' not in k},**ex),open(D+f'ped/{nm}.json','w')); print('N3',nm,'pecas',len(ped),'novas',len(falta),'sem par',[J['pecas'][int(i)][7] for i,q in ped.items() if 'velho' in q],round(time.time()-t),'s',flush=True)
