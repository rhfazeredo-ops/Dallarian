"""Tira da estrada o que ficou plantado nela (árvore, arbusto, poste, placa, pedra) e remenda o chão com um trecho limpo da própria estrada. python3 desobstrui.py <mapa>... (trabalha em big/)"""
import json,sys,os,numpy as np
from PIL import Image,ImageDraw,ImageFilter
from obst import obst
PULA={'pira','fogueira','poste','arco','degraus','estacas','mureta'}
def tira(n,extra=()):
    O='big/'; j,L=obst(n,O); H,W=j['h'],j['w']; L=[q for q in L if q[1] not in PULA and q[3][4]>45]+[(i,p[7],0,p[2:7]) for i,p in enumerate(j['pecas']) if len(p)>7 and any(abs(p[2]+p[4]/2-a)<30 and abs(p[6]-b)<30 for a,b in extra)]
    if not L: print(n,'limpo'); return 0
    F=np.array(Image.open(O+n+'_fundo.png').convert('RGB')); R=Image.open(O+n+'_frente.png').convert('RGBA'); S=np.zeros((H,W),bool); T=np.zeros((H,W),bool); tirar={q[0] for q in L}
    def sil(p): return np.array(R.crop((p[0],p[1],p[0]+p[4],p[1]+p[5])).getchannel('A'))>90
    for i,p in enumerate(j['pecas']):
        if i in tirar: continue
        m=sil(p); y,x=max(0,p[3]),max(0,p[2]); m=m[y-p[3]:,x-p[2]:]; m=m[:H-y,:W-x]; S[y:y+m.shape[0],x:x+m.shape[1]]|=m
    S=np.array(Image.fromarray((S*255).astype(np.uint8)).filter(ImageFilter.MaxFilter(5)))>0; Mk=[]
    for i,k,_,(x,y,w,h,b) in L:
        I=Image.new('L',(W,H)); m=Image.fromarray((sil(j['pecas'][i])*255).astype(np.uint8)); I.paste(255,(x,y),m); g=ImageDraw.Draw(I); c=x+w/2
        if k in('arv','palmeira'): g.polygon([(c-30,b-10),(c+30,b+8),(c+w*.95,b+h*.16),(c+w*1.28,b-h*.10),(c+w*.95,b-h*.42),(c+20,b-h*.3)],fill=255); g.ellipse([c+w*.25,b-h*.46,c+w*1.32,b+h*.2],fill=255)
        else: g.ellipse([c-w*.6,b-14,c+w*.75+h*.5,b+8],fill=255)
        q=np.array(I.filter(ImageFilter.MaxFilter(9)))>0; T|=q; Mk.append(q&~S)
    for m,(i,k,_,r) in zip(Mk,L):
        ys,xs=np.where(m); x0,x1,y0,y1=max(0,xs.min()-10),min(W,xs.max()+11),max(0,ys.min()-10),min(H,ys.max()+11); mm=m[y0:y1,x0:x1]; hh,ww=mm.shape
        an=np.array(Image.fromarray((mm*255).astype(np.uint8)).filter(ImageFilter.MaxFilter(17)))>0; an&=~T[y0:y1,x0:x1]&~S[y0:y1,x0:x1]; al=F[y0:y1,x0:x1].astype(int); be=None; suj=S|T
        for dy in range(-600,601,12):
            for dx in range(-1500,1501,12):
                a,b=x0+dx,y0+dy
                if a<0 or b<0 or a+ww>W or b+hh>H: continue
                su=(suj[b:b+hh:3,a:a+ww:3]&mm[::3,::3]).sum()*9
                if su>mm.sum()*.01: continue
                e=np.abs(F[b:b+hh:2,a:a+ww:2].astype(int)[an[::2,::2]]-al[::2,::2][an[::2,::2]]).mean()+(abs(dx)+abs(dy))*.002+su*.02
                if be is None or e<be[0]: be=(e,a,b)
        if be is None: print('   sem trecho',n,k,r); tirar.discard(i); continue
        _,a,b=be; F[y0:y1,x0:x1][mm]=F[b:b+hh,a:a+ww][mm].copy(); print(n,k,r,'erro',round(be[0],1))
    # a cor das peças de trás que ficavam atrás da tirada continua certa: elas não foram tocadas
    g=j['g']; A=np.array(list(j['mask'])).reshape(-1,j['gw']); 
    for i in tirar:
        p=j['pecas'][i]; c=p[2]+p[4]/2; l=34 if p[7] in('arv','palmeira') else p[4]/2+6; A[max(0,int((p[6]-34)//g)):int((p[6]+18)//g)+1,max(0,int((c-l)//g)):int((c+l)//g)+1]='1'
    j['luz']=[l for l in j['luz'] if not any(j['pecas'][i][2]-6<l[0]<j['pecas'][i][2]+j['pecas'][i][4]+6 and j['pecas'][i][3]-20<l[1]<j['pecas'][i][6]+6 for i in tirar)]
    j['mask']=''.join(A.ravel()); j['pecas']=[p for i,p in enumerate(j['pecas']) if i not in tirar]; Image.fromarray(F).save(O+n+'_fundo.png'); json.dump(j,open(O+n+'.json','w')); return len(tirar)
if __name__=='__main__':
    for n in sys.argv[1:]: tira(n)
