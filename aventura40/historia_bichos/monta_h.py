"""Da folha de índices (igual à que o jogo lê) monta: PNG em célula, PNG _i, cel.json, feras_hist.js e a prova."""
import json,base64,shutil,numpy as np; from PIL import Image,ImageDraw
B='/home/claude/hist_art/'; CEL={'loba3':[132,11,81],'guaxinim':[132,11,81],'dentecego':[208,11,131],'loba3_i':[80,4,65],'guaxinim_i':[70,4,53],'dentecego_i':[168,4,130]}; FR={}
def quadros(b):
    t=json.load(open(f'{B}t/{b}.json')); a=np.array(Image.open(f'{B}saida/pv_m_{b}.webp'))[...,0]; P=np.frombuffer(base64.b64decode(t['p']),np.uint8).reshape(-1,5).astype(float); c=np.array(t['c']); R=np.round(np.concatenate([np.clip(c[P[:,4].astype(int)]*P[:,:3]/195,0,255),P[:,3:4]],1)).astype(np.uint8); R[0]=0; q=np.array(t['q']).reshape(-1,6)
    return t,lambda col,d:(lambda x,y,w,h,ox,oy:(R[a[y:y+h,x:x+w]],ox,oy))(*map(int,q[col*8+d]))
def folha(b,nome,ini):
    t,Q=quadros(b); S,n,pe=CEL[nome]; k=t['k']; W=Image.new('RGBA',(S*n,S*8)); cort=[]
    for c in range(n):
        for d in range(8):
            r,ox,oy=Q(ini+c,d); g=round(S*k/.5)/2; L=round(S*k); big=np.zeros((L,L,4),np.uint8); x=round(L/2+ox); y=round(pe*k+oy); h,w=r.shape[:2]
            if x<0 or y<0 or x+w>L or y+h>L: cort.append((c,d,x,y,x+w-L,y+h-L))
            sx,sy=max(0,-x),max(0,-y); r=r[sy:sy+max(0,L-max(0,y)),sx:sx+max(0,L-max(0,x))]; big[max(0,y):max(0,y)+r.shape[0],max(0,x):max(0,x)+r.shape[1]]=r
            f=big.astype(np.float32); f[...,:3]*=f[...,3:]/255; im=np.stack([np.array(Image.fromarray(f[...,i]).resize((S,S),3)) for i in range(4)],-1); al=np.clip(im[...,3:],0,255); rgb=np.where(al>0,im[...,:3]*255/np.maximum(al,1),0); al=np.where(al<20,0,al); o=np.concatenate([np.clip(rgb,0,255),al],-1).round().astype(np.uint8); o[o[...,3]==0]=0; W.paste(Image.fromarray(o),(c*S,d*S))
    W.save(f'{B}{nome}.png',optimize=True); print(nome,W.size,'CORTE',cort[:4] if cort else 0)
for b in('loba3','guaxinim','dentecego'):
    folha(b,b,0); folha(b,b+'_i',11); FR[b]=json.load(open(f'{B}t/{b}.json')); shutil.copy(f'{B}saida/pv_m_{b}.webp',B)
json.dump(CEL,open(B+'cel.json','w'),separators=(',',':'))
CO={b:dict(zip(FR[b]['n'],FR[b]['c'])) for b in FR}
open(B+'feras_hist.js','w').write('// Bichos da história em low poly liso (mesmo formato do feras_t.js). Carregar logo depois do feras_t.js.\nObject.assign(FRT,'+json.dumps(FR,separators=(',',':'))+');\nObject.assign(CEL,'+json.dumps(CEL,separators=(',',':'))+');\nObject.assign(CORES,'+json.dumps(CO,separators=(',',':'))+');\n')
# prova: ampliado, 5 direções x quadros
for b in FR:
    t,Q=quadros(b); cs=[0,1,2,3,4,5,7,8,10,11]; ds=[0,1,2,4,6,7]; I=[[Q(c,d) for c in cs] for d in ds]; A=[i for l in I for i in l]; x0=min(i[1] for i in A); w=max(i[1]+i[0].shape[1] for i in A)-x0+4; y0=min(i[2] for i in A); h=max(i[2]+i[0].shape[0] for i in A)-y0+4; W=Image.new('RGB',(w*len(cs),h*len(ds)),(122,150,107))
    for j,l in enumerate(I):
        for i,(r,ox,oy) in enumerate(l): im=Image.fromarray(r); W.paste(im,(i*w+ox-x0,j*h+oy-y0),im)
    W.thumbnail((2500,2500),1); W.save(f'{B}prova_{b}.png')
# no tamanho do jogo, lado a lado com os bichos que já existem (2x)
L=[('loba3',None),('guaxinim',None),('dentecego',None)]; Z=Image.new('RGBA',(1500,620),(122,150,107,255)); X=10
M='/home/claude/mobs5/t/'
def vel(b):
    global B; o=B; t=json.load(open(M+b+'.json')); return t
for j,(c,d) in enumerate(((11,2),(2,1))):
    X=130
    for b in('lobo','loba3','raposa','guaxinim','lobo_g','ursop','dentecego'):
        n=b in FR; 
        if not n: shutil.copy(M+b+'.json','/tmp/_t.json')
        t=json.load(open((B+'t/' if n else M)+b+'.json')); a=np.array(Image.open((B if n else '/home/claude/mundo40/')+f'pv_m_{b}.webp'))[...,0]; P=np.frombuffer(base64.b64decode(t['p']),np.uint8).reshape(-1,5).astype(float); R=np.concatenate([np.clip(np.array(t['c'])[P[:,4].astype(int)]*P[:,:3]/195,0,255),P[:,3:4]],1).astype(np.uint8); R[0]=0; x,y,w,h,ox,oy=t['q'][(c*8+d)*6:(c*8+d)*6+6]; z=1.7/t['k']; im=Image.fromarray(R[a[y:y+h,x:x+w]]).resize((int(w*z),int(h*z)),1); Z.alpha_composite(im,(int(X+ox*z),int(230+j*290+oy*z))); X+=205
Z.save(B+'prova_escala.png')
